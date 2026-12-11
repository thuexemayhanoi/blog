#!/usr/bin/env python3
"""Ngân sách ngày cho .github/workflows/claude-backup.yml (quyết định chủ website 2026-12-11).

  guard   — cộng chi phí các run cùng ngày (giờ VN) của workflow, in `run_cap=<USD>` vào
            $GITHUB_OUTPUT; hết ngân sách => exit 1 (Claude không được chạy).
  record  — đọc execution file của claude-code-action, ghi cost.json (total_cost_usd;
            thiếu kết quả => tính bằng trần của lần chạy).

Mỗi run (kể cả bị chặn/thất bại) đều upload artifact `claude-cost` chứa cost.json.
Run đã xong mà KHÔNG có artifact (hủy/crash giữa chừng) bị tính BẢO THỦ bằng per_run_usd.
Chỉ dùng stdlib + gh CLI có sẵn trên runner GitHub. Không đọc/in khóa API.
"""
import datetime as dt
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(ROOT, 'data', 'factory', 'claude-api-budget.json')
WORKFLOW = 'claude-backup.yml'


def load_config(path=CONFIG):
    with open(path, encoding='utf-8') as f:
        cfg = json.load(f)
    for key in ('daily_usd', 'per_run_usd', 'min_run_usd'):
        if not isinstance(cfg.get(key), (int, float)) or cfg[key] < 0:
            raise SystemExit('claude-budget: cấu hình %s không hợp lệ' % key)
    return cfg


def day_window(now_utc, offset_hours):
    """(start_utc, end_utc) của ngày địa phương chứa now_utc."""
    tz = dt.timezone(dt.timedelta(hours=offset_hours))
    local = now_utc.astimezone(tz)
    start = local.replace(hour=0, minute=0, second=0, microsecond=0)
    return start.astimezone(dt.timezone.utc), (start + dt.timedelta(days=1)).astimezone(dt.timezone.utc)


def spent_today(runs, costs, current_run_id, per_run_usd):
    """runs: [{id, status, conclusion}], costs: {run_id: usd hoặc None}."""
    total = 0.0
    for run in runs:
        rid = run['id']
        if rid == current_run_id:
            continue
        if run.get('conclusion') == 'skipped':
            continue                      # job bị lọc bởi `if:` — không gọi API
        usd = costs.get(rid)
        if usd is None:
            # đang chạy, hoặc đã xong mà mất artifact: tính bảo thủ
            usd = per_run_usd
        total += max(0.0, float(usd))
    return round(total, 4)


def run_cap(cfg, spent):
    remaining = cfg['daily_usd'] - spent
    if remaining < cfg['min_run_usd']:
        return None
    return round(min(cfg['per_run_usd'], remaining), 2)


def _gh(*args):
    return subprocess.run(['gh', *args], check=True, capture_output=True, text=True).stdout


def _list_runs(repo, start, end):
    runs, page = [], 1
    while True:
        out = json.loads(_gh('api', 'repos/%s/actions/workflows/%s/runs?per_page=100&page=%d&created=%s..%s'
                             % (repo, WORKFLOW, page, start.strftime('%Y-%m-%dT%H:%M:%SZ'),
                                end.strftime('%Y-%m-%dT%H:%M:%SZ'))))
        batch = out.get('workflow_runs', [])
        runs += [{'id': r['id'], 'status': r['status'], 'conclusion': r['conclusion']} for r in batch]
        if len(batch) < 100:
            return runs
        page += 1


def _run_cost(repo, run_id):
    with tempfile.TemporaryDirectory() as d:
        try:
            _gh('run', 'download', str(run_id), '-R', repo, '-n', 'claude-cost', '-D', d)
            with open(os.path.join(d, 'cost.json'), encoding='utf-8') as f:
                return float(json.load(f)['cost_usd'])
        except (subprocess.CalledProcessError, OSError, ValueError, KeyError):
            return None


def cmd_guard():
    cfg = load_config()
    repo = os.environ['GITHUB_REPOSITORY']
    current = int(os.environ['GITHUB_RUN_ID'])
    start, end = day_window(dt.datetime.now(dt.timezone.utc), cfg.get('timezone_offset_hours', 7))
    runs = _list_runs(repo, start, end)
    costs = {r['id']: _run_cost(repo, r['id']) for r in runs
             if r['id'] != current and r.get('conclusion') != 'skipped'}
    spent = spent_today(runs, costs, current, cfg['per_run_usd'])
    cap = run_cap(cfg, spent)
    print('claude-budget: đã dùng hôm nay %.2f / %.2f USD' % (spent, cfg['daily_usd']))
    if cap is None:
        print('::error title=Claude budget::Hết ngân sách ngày (%.2f/%.2f USD). '
              'Chỉnh data/factory/claude-api-budget.json nếu cần.' % (spent, cfg['daily_usd']))
        return 1
    with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as f:
        f.write('run_cap=%s\nmodel=%s\n' % (cap, cfg.get('model', 'claude-opus-5-5')))
    print('::notice title=Claude budget::Trần lần chạy này %.2f USD (đã dùng %.2f/%.2f USD hôm nay)'
          % (cap, spent, cfg['daily_usd']))
    return 0


def cost_from_execution(path, fallback_usd):
    """total_cost_usd từ message `result` cuối cùng. Không đọc được (Claude dừng giữa
    chừng) => fallback_usd (trần của lần chạy nếu Claude đã chạy, 0 nếu chưa chạy)."""
    try:
        with open(path, encoding='utf-8') as f:
            messages = json.load(f)
    except (OSError, TypeError, ValueError):
        return fallback_usd
    for msg in reversed(messages if isinstance(messages, list) else []):
        if isinstance(msg, dict) and msg.get('type') == 'result' and 'total_cost_usd' in msg:
            return float(msg['total_cost_usd'])
    return fallback_usd


def cmd_record(execution_file, out_path, fallback_usd):
    usd = cost_from_execution(execution_file, fallback_usd)
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump({'run_id': os.environ.get('GITHUB_RUN_ID'), 'cost_usd': round(usd, 4)}, f)
    print('::notice title=Claude cost::Lần chạy này tốn %.4f USD' % usd)
    return 0


def main(argv):
    if argv[:1] == ['guard']:
        return cmd_guard()
    if argv[:1] == ['record'] and len(argv) == 4:
        return cmd_record(argv[1], argv[2], float(argv[3] or 0))
    print('usage: claude-budget.py guard | record <execution_file> <cost.json> <fallback_usd>',
          file=sys.stderr)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
