#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check-pages-sync.py — giám sát CHỈ ĐỌC: production (GitHub Pages) có đang chạy đúng commit của `main` không (ISS-16).

Vì sao: Pages dùng cơ chế built-in "Deploy from a branch"; mỗi push mới hủy lượt build đang chạy, nên `main` có thể xanh
mà production vẫn đứng ở commit cũ (Issue #20). Không thành phần nào khác trong repo so commit đã deploy với `main`.

Cách làm (không ghi gì, không gọi dịch vụ ngoài GitHub, không tốn phí):
  1. commit đang deploy: GET /repos/{repo}/pages/builds/latest (trường `commit`, `status`); nếu không đọc được thì
     GET /repos/{repo}/deployments?environment=github-pages&per_page=1 (trường `sha`).
  2. commit đầu `main`: GET /repos/{repo}/commits/main (`sha`, `commit.committer.date`).
  3. Phán quyết (hàm `decide`, thuần, có test):
       SYNC     lượt build/deploy mới nhất THÀNH CÔNG và đúng đầu main (build lỗi trên đầu main không tính là SYNC).
       PENDING  khác commit nhưng còn trong thời gian ân hạn (đầu main mới hơn GRACE phút) hoặc Pages đang build.
       STALE    khác commit và đầu main đã cũ hơn GRACE phút: production tụt sau main -> thoát 1 (run đỏ = cảnh báo).
       UNKNOWN  không đọc được API -> thoát 0 kèm ::warning (không báo động giả khi API lỗi tạm thời).

Dùng:
  GITHUB_TOKEN=... GITHUB_REPOSITORY=owner/repo python3 scripts/factory/check-pages-sync.py [--grace-minutes 60]
  python3 scripts/factory/check-pages-sync.py --fixture fixture.json [--now 2026-11-30T00:00:00Z]   # test, không mạng
"""
import argparse
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request

GRACE_MINUTES = 60
BUILDING = ('building', 'queued', 'in_progress', 'pending')
FAILED = ('errored', 'error', 'failure', 'failed', 'inactive')   # build/deployment không thành công: commit đó KHÔNG đang chạy


def parse_time(s):
    if not s:
        return None
    return dt.datetime.fromisoformat(s.replace('Z', '+00:00'))


def decide(deployed_sha, build_status, main_sha, main_date, now, grace_minutes=GRACE_MINUTES):
    """Trả về (verdict, message). Thuần: không mạng, không đồng hồ hệ thống."""
    if not deployed_sha or not main_sha:
        return 'UNKNOWN', 'không đọc được commit đã deploy hoặc đầu main'
    status = (build_status or '').lower()
    if status in BUILDING:
        return 'PENDING', 'Pages đang build (%s); lượt build nhắm %s, main %s' % (build_status, deployed_sha[:8], main_sha[:8])
    failed = status in FAILED
    if deployed_sha == main_sha and not failed:
        return 'SYNC', 'production chạy đúng đầu main %s' % main_sha[:8]
    if main_date is None:
        return 'UNKNOWN', 'không đọc được thời điểm commit đầu main'
    age = (now - main_date).total_seconds() / 60.0
    if age < grace_minutes:
        return 'PENDING', 'main %s mới %.0f phút (< %d); production còn ở %s' % (main_sha[:8], age, grace_minutes, deployed_sha[:8])
    if failed:
        return 'STALE', ('lượt build Pages mới nhất (%s) THẤT BẠI (%s); đầu main %s đã %.0f phút (> %d) mà chưa được deploy'
                         % (deployed_sha[:8], build_status, main_sha[:8], age, grace_minutes))
    return 'STALE', ('production tụt sau main: đang chạy %s, đầu main %s đã %.0f phút (> %d) mà chưa được deploy'
                     % (deployed_sha[:8], main_sha[:8], age, grace_minutes))


def api(path, token, base):
    req = urllib.request.Request(base.rstrip('/') + path, headers={
        'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28',
        'Authorization': 'Bearer %s' % token, 'User-Agent': 'blog-pages-sync-check'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))


def fetch_live(repo, token, base):
    out = {'deployed_sha': None, 'build_status': None, 'source': None, 'main_sha': None, 'main_date': None, 'errors': []}
    try:
        b = api('/repos/%s/pages/builds/latest' % repo, token, base)
        out.update(deployed_sha=b.get('commit'), build_status=b.get('status'), source='pages/builds/latest')
    except (urllib.error.URLError, ValueError, OSError) as e:
        out['errors'].append('pages/builds/latest: %s' % e)
    if not out['deployed_sha']:
        try:
            d = api('/repos/%s/deployments?environment=github-pages&per_page=1' % repo, token, base)
            if d:
                st = api('/repos/%s/deployments/%s/statuses?per_page=1' % (repo, d[0].get('id')), token, base)
                state = (st[0].get('state') if st else None) or 'pending'
                out.update(deployed_sha=d[0].get('sha'), build_status='built' if state == 'success' else state,
                           source='deployments(github-pages)')
        except (urllib.error.URLError, ValueError, OSError) as e:
            out['errors'].append('deployments: %s' % e)
    try:
        c = api('/repos/%s/commits/main' % repo, token, base)
        out.update(main_sha=c.get('sha'), main_date=((c.get('commit') or {}).get('committer') or {}).get('date'))
    except (urllib.error.URLError, ValueError, OSError) as e:
        out['errors'].append('commits/main: %s' % e)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--grace-minutes', type=int, default=GRACE_MINUTES)
    ap.add_argument('--fixture', help='JSON {deployed_sha, build_status, main_sha, main_date} thay cho gọi API (test)')
    ap.add_argument('--now', help='thời điểm hiện tại ISO-8601 (test)')
    a = ap.parse_args(argv)
    if a.fixture:
        with open(a.fixture, encoding='utf-8') as f:
            info = json.load(f)
        info.setdefault('errors', [])
    else:
        repo, token = os.environ.get('GITHUB_REPOSITORY'), os.environ.get('GITHUB_TOKEN')
        if not repo or not token:
            print('::warning::check-pages-sync: thiếu GITHUB_REPOSITORY/GITHUB_TOKEN — bỏ qua')
            return 0
        info = fetch_live(repo, token, os.environ.get('GITHUB_API_URL', 'https://api.github.com'))
    now = parse_time(a.now) if a.now else dt.datetime.now(dt.timezone.utc)
    verdict, msg = decide(info.get('deployed_sha'), info.get('build_status'), info.get('main_sha'),
                          parse_time(info.get('main_date')), now, a.grace_minutes)
    print(json.dumps({'verdict': verdict, 'message': msg, 'deployed_sha': info.get('deployed_sha'),
                      'build_status': info.get('build_status'), 'source': info.get('source'),
                      'main_sha': info.get('main_sha'), 'main_date': info.get('main_date'),
                      'errors': info.get('errors')}, ensure_ascii=False))
    summary = os.environ.get('GITHUB_STEP_SUMMARY')
    if summary:
        with open(summary, 'a', encoding='utf-8') as f:
            f.write('\n## Pages sync: %s\n\n- %s\n' % (verdict, msg))
    if verdict == 'STALE':
        print('::error::check-pages-sync: %s' % msg)
        return 1
    if verdict == 'UNKNOWN':
        print('::warning::check-pages-sync: %s; %s' % (msg, '; '.join(info.get('errors') or [])))
    return 0


if __name__ == '__main__':
    sys.exit(main())
