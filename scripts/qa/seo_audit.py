#!/usr/bin/env python3
"""TOTAL SEO AUDIT over a built Jekyll site, driven by the shared page index (pages.jsonl).

Usage: seo_audit.py <site_dir> <pages.jsonl> <out_dir> [--repo <repo root>]
Writes: issues.csv (url,type,area,issue,priority,detail), summary.json, url-status.csv
Read-only on site and repo.
"""
import collections
import csv
from datetime import date, datetime, timezone
import json
import os
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET

SITE, INDEX, OUT = sys.argv[1].rstrip('/'), sys.argv[2], sys.argv[3]
REPO = sys.argv[sys.argv.index('--repo') + 1] if '--repo' in sys.argv else os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HOST = 'https://blog.thuexemaynguyentu.com'
AUDIT_NOW_UTC = datetime.now(timezone.utc)
os.makedirs(OUT, exist_ok=True)

pages = [json.loads(l) for l in open(INDEX, encoding='utf-8')]
by_url = {p['url']: p for p in pages}
issues = []  # (url, type, area, issue, priority, detail)


def add(p, area, issue, prio, detail=''):
    issues.append((p['url'] if isinstance(p, dict) else p, ptype.get(p['url'] if isinstance(p, dict) else p, '?'), area, issue, prio, str(detail)[:300]))


def classify(p):
    u = p['url']
    if p.get('meta_refresh'):
        return 'stub'
    if u == '/':
        return 'home'
    if u == '/404.html':
        return '404'
    if re.search(r'/\d{4}/\d{2}/\d{2}/[^/]+/$', u) or re.search(r'/\d{4}-\d{2}-\d{2}[-/][^/]+/$', u):
        return 'article'
    seg = [s for s in u.strip('/').split('/') if s]
    if re.search(r'/page/?\d+/$', u) or re.search(r'/trang-\d+/$', u) or (seg and re.fullmatch(r'(page)?\d+', seg[-1])):
        return 'listing'
    if len(seg) == 1:
        return 'pillar_or_static'
    if len(seg) == 2:
        return 'hub'
    return 'listing'


ptype = {}
for p in pages:
    ptype[p['url']] = classify(p)
# refine: pillar vs static by known pillar roots
PILLARS = {'/thue-xe/', '/xe-may/', '/an-toan-phap-ly/', '/du-lich/', '/cung-duong/', '/ky-nang/', '/hoi-dap/'}
for u, t in list(ptype.items()):
    if t == 'pillar_or_static':
        ptype[u] = 'pillar' if u in PILLARS else 'static'
type_counts = collections.Counter(ptype.values())

real = [p for p in pages if ptype[p['url']] != 'stub']
stubs = [p for p in pages if ptype[p['url']] == 'stub']


def is_noindex(p):
    return bool(p.get('meta_robots') and 'noindex' in p['meta_robots'].lower())


def norm_internal(href, base_url):
    """Resolve href to a site path ('/a/b/') or None when external/non-http."""
    if not href:
        return None
    h = href.strip()
    if h.startswith(('mailto:', 'tel:', 'javascript:', 'sms:', 'zalo:', 'data:')):
        return None
    if h.startswith('#'):
        return None
    if h.startswith('//'):
        h = 'https:' + h
    if h.startswith('http://') or h.startswith('https://'):
        pr = urllib.parse.urlsplit(h)
        if pr.netloc.lower() != 'blog.thuexemaynguyentu.com':
            return None
        path = pr.path or '/'
    else:
        path = urllib.parse.urlsplit(urllib.parse.urljoin(HOST + base_url, h)).path
    path = urllib.parse.unquote(path)
    return path


def exists(path):
    if path in by_url:
        return path
    if not path.endswith('/') and (path + '/') in by_url:
        return path + '/'
    fs = os.path.join(SITE, path.lstrip('/'))
    if os.path.isfile(fs):
        return path
    if os.path.isdir(fs) and os.path.isfile(os.path.join(fs, 'index.html')):
        return path.rstrip('/') + '/'
    return None


# ---------- 1. HEAD / META ----------
titles = collections.defaultdict(list)
descs = collections.defaultdict(list)
h1s = collections.defaultdict(list)
for p in real:
    u, t = p['url'], ptype[p['url']]
    noidx = is_noindex(p)
    ti = (p.get('title') or '').strip()
    if not ti:
        add(p, 'meta', 'TITLE_MISSING', 'P1')
    else:
        if not noidx:
            titles[ti].append(u)
        if len(ti) > 70:
            add(p, 'meta', 'TITLE_TOO_LONG', 'P3', '%d ký tự: %s' % (len(ti), ti))
        if len(ti) < 20:
            add(p, 'meta', 'TITLE_TOO_SHORT', 'P3', ti)
    if p.get('title_count', 1) != 1:
        add(p, 'meta', 'TITLE_COUNT', 'P1', p.get('title_count'))
    d = (p.get('meta_description') or '').strip()
    if not d:
        add(p, 'meta', 'DESC_MISSING', 'P2')
    else:
        if not noidx:
            descs[d].append(u)
        if len(d) > 165:
            add(p, 'meta', 'DESC_TOO_LONG', 'P3', len(d))
        if len(d) < 70:
            add(p, 'meta', 'DESC_TOO_SHORT', 'P3', '%d: %s' % (len(d), d))
    if p.get('meta_description_count', 1) > 1:
        add(p, 'meta', 'DESC_MULTIPLE', 'P2', p['meta_description_count'])
    n1 = len(p.get('h1') or [])
    if n1 == 0:
        add(p, 'meta', 'H1_MISSING', 'P1')
    elif n1 > 1:
        add(p, 'meta', 'H1_MULTIPLE', 'P2', ' | '.join(p['h1'])[:200])
    else:
        if not noidx:
            h1s[p['h1'][0]].append(u)
        if not p['h1'][0].strip():
            add(p, 'meta', 'H1_EMPTY', 'P1')
    lv = p.get('heading_levels') or []
    for a, b in zip(lv, lv[1:]):
        if b - a > 1:
            add(p, 'meta', 'HEADING_LEVEL_SKIP', 'P3', 'h%d -> h%d' % (a, b))
            break
    c = p.get('canonical')
    if p.get('canonical_count', 0) > 1:
        add(p, 'canonical', 'CANONICAL_MULTIPLE', 'P1', p['canonical_count'])
    if not c:
        if not noidx:
            add(p, 'canonical', 'CANONICAL_MISSING', 'P1')
    else:
        if not c.startswith(HOST + '/'):
            add(p, 'canonical', 'CANONICAL_NOT_ABSOLUTE_OR_WRONG_HOST', 'P1', c)
        else:
            cpath = urllib.parse.unquote(urllib.parse.urlsplit(c).path)
            if cpath != u and not noidx:
                add(p, 'canonical', 'CANONICAL_NOT_SELF', 'P2', c)
            tgt = exists(cpath)
            if not tgt:
                add(p, 'canonical', 'CANONICAL_TARGET_MISSING', 'P0', c)
            elif ptype.get(tgt) == 'stub':
                add(p, 'canonical', 'CANONICAL_TO_STUB', 'P0', c)
            if re.search(r'[^\x00-\x7f]| ', cpath):
                add(p, 'canonical', 'CANONICAL_NON_ASCII_PATH', 'P2', cpath)
    if p.get('lang') != 'vi':
        add(p, 'meta', 'LANG_NOT_VI', 'P2', p.get('lang'))
    if not p.get('viewport'):
        add(p, 'meta', 'VIEWPORT_MISSING', 'P1')
    og = p.get('og') or {}
    if not noidx and t != '404':
        for k in ('og:title', 'og:description', 'og:url', 'og:image', 'og:type'):
            if not og.get(k):
                add(p, 'social', 'OG_MISSING_' + k.split(':')[1].upper(), 'P3')
        if og.get('og:url') and c and og['og:url'] != c:
            add(p, 'social', 'OG_URL_NE_CANONICAL', 'P3', og['og:url'])
        im = og.get('og:image')
        if im:
            ip = norm_internal(im, u)
            if ip and not exists(ip):
                add(p, 'social', 'OG_IMAGE_MISSING_FILE', 'P2', im)
        if not (p.get('twitter') or {}).get('twitter:card'):
            add(p, 'social', 'TWITTER_CARD_MISSING', 'P3')
    if noidx and t not in ('404',):
        add(p, 'index', 'NOINDEX_PAGE', 'P3', p.get('meta_robots'))
    if re.search(r'[^\x00-\x7f]| ', u):
        add(p, 'url', 'URL_NON_ASCII_OR_SPACE', 'P2', u)

for label, groups, prio in (('TITLE_DUPLICATE', titles, 'P2'), ('DESC_DUPLICATE', descs, 'P3'), ('H1_DUPLICATE', h1s, 'P2')):
    for key, urls in groups.items():
        if len(urls) > 1:
            for u in urls:
                issues.append((u, ptype[u], 'duplicate', label, prio, '%d URL cùng: %s | ví dụ khác: %s' % (len(urls), key[:90], [x for x in urls if x != u][0])))

# ---------- 2. LINK GRAPH ----------
inbound_all = collections.Counter()
inbound_editorial = collections.Counter()
EDITORIAL = {'content', 'related', 'postnav', 'article', 'main', 'toc', 'breadcrumb', 'other', 'aside'}
link_to_stub = collections.Counter()
ext_hosts = collections.Counter()
graph = collections.defaultdict(set)
for p in real:
    u = p['url']
    seen = set()
    for a in p.get('links') or []:
        href = a.get('href') or ''
        if href.startswith('http') and 'blog.thuexemaynguyentu.com' not in href:
            ext_hosts[urllib.parse.urlsplit(href).netloc.lower()] += 1
            if a.get('target') == '_blank' and 'noopener' not in (a.get('rel') or '') and 'noreferrer' not in (a.get('rel') or ''):
                add(p, 'links', 'EXTERNAL_BLANK_WITHOUT_NOOPENER', 'P3', href)
            if href.startswith('http://'):
                add(p, 'links', 'EXTERNAL_HTTP_LINK', 'P3', href)
            continue
        path = norm_internal(href, u)
        if path is None:
            continue
        if path.startswith('/assets/') or re.search(r'\.(png|jpe?g|webp|svg|pdf|xml|txt|json|css|js|ico)$', path, re.I):
            if not exists(path):
                add(p, 'links', 'BROKEN_ASSET_LINK', 'P1', href)
            continue
        tgt = exists(path)
        if not tgt:
            add(p, 'links', 'BROKEN_INTERNAL_LINK', 'P0' if a.get('area') in ('menu', 'header', 'footer', 'nav') else 'P1', '%s [%s] "%s"' % (href, a.get('area'), a.get('text', '')[:60]))
            continue
        if ptype.get(tgt) == 'stub':
            link_to_stub[u] += 1
            add(p, 'links', 'LINK_TO_REDIRECT_STUB', 'P2', '%s [%s]' % (href, a.get('area')))
        if tgt != path and not path.endswith('/'):
            pass  # missing trailing slash resolves via GitHub Pages 301; count below
        if tgt == u:
            continue
        graph[u].add(tgt)
        if (tgt, a.get('area')) in seen:
            continue
        seen.add((tgt, a.get('area')))
        inbound_all[tgt] += 1
        if a.get('area') in EDITORIAL:
            inbound_editorial[tgt] += 1
        if not (a.get('text') or '').strip() and not a.get('aria') and a.get('area') in ('content',):
            add(p, 'links', 'EMPTY_ANCHOR_IN_CONTENT', 'P3', href)

for p in real:
    u, t = p['url'], ptype[p['url']]
    if t in ('404',) or is_noindex(p):
        continue
    if u != '/' and inbound_all[u] == 0:
        add(p, 'links', 'ORPHAN_NO_INBOUND_LINK', 'P1')
    elif u != '/' and inbound_editorial[u] == 0:
        add(p, 'links', 'NO_EDITORIAL_INBOUND_LINK', 'P2', 'chỉ có liên kết từ menu/header/footer')
# click depth BFS
depth = {'/': 0}
dq = collections.deque(['/'])
while dq:
    x = dq.popleft()
    for y in graph.get(x, ()):
        if y not in depth and ptype.get(y) != 'stub':
            depth[y] = depth[x] + 1
            dq.append(y)
for p in real:
    u = p['url']
    if ptype[u] in ('404',) or is_noindex(p):
        continue
    if u not in depth:
        add(p, 'links', 'UNREACHABLE_FROM_HOME', 'P1')
    elif depth[u] > 5:
        add(p, 'links', 'CLICK_DEPTH_GT_5', 'P3', depth[u])
depth_dist = collections.Counter(depth.values())

# breadcrumbs
for p in real:
    u, t = p['url'], ptype[p['url']]
    if t in ('home', '404'):
        continue
    if not any(a.get('area') == 'breadcrumb' for a in p.get('links') or []):
        add(p, 'links', 'BREADCRUMB_MISSING', 'P3')

# ---------- 3. SITEMAP / ROBOTS / STUBS ----------
sm_urls = []
for name in ('sitemap.xml', 'sitemap-core.xml'):
    f = os.path.join(SITE, name)
    if not os.path.isfile(f):
        issues.append(('/' + name, 'file', 'sitemap', 'SITEMAP_FILE_MISSING', 'P1', ''))
        continue
    try:
        root = ET.parse(f).getroot()
    except ET.ParseError as e:
        issues.append(('/' + name, 'file', 'sitemap', 'SITEMAP_XML_INVALID', 'P0', str(e)))
        continue
    locs = [(e.text or '').strip() for e in root.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    lastmods = [(e.text or '').strip() for e in root.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}lastmod')]
    for l in locs:
        sm_urls.append((name, l))
    def is_future_lastmod(value):
        try:
            if len(value) == 10:
                return date.fromisoformat(value) > AUDIT_NOW_UTC.date()
            stamp = datetime.fromisoformat(value.replace('Z', '+00:00'))
            if stamp.tzinfo is None:
                stamp = stamp.replace(tzinfo=timezone.utc)
            return stamp > AUDIT_NOW_UTC
        except ValueError:
            return False

    fut = [x for x in lastmods if is_future_lastmod(x)]
    if fut:
        issues.append(('/' + name, 'file', 'sitemap', 'SITEMAP_LASTMOD_FUTURE', 'P3', '%d mục, vd %s' % (len(fut), fut[0])))
sm_main = set()
for name, l in sm_urls:
    if not l.startswith(HOST + '/'):
        issues.append((l, 'file', 'sitemap', 'SITEMAP_URL_WRONG_HOST', 'P1', name))
        continue
    path = urllib.parse.unquote(urllib.parse.urlsplit(l).path)
    tgt = exists(path)
    if name == 'sitemap.xml':
        sm_main.add(path)
    if not tgt:
        issues.append((path, '?', 'sitemap', 'SITEMAP_URL_NOT_IN_BUILD', 'P0', name))
        continue
    pg = by_url.get(tgt)
    if pg is None:
        continue
    if ptype[tgt] == 'stub':
        issues.append((path, 'stub', 'sitemap', 'SITEMAP_CONTAINS_REDIRECT_STUB', 'P1', name))
    elif is_noindex(pg):
        issues.append((path, ptype[tgt], 'sitemap', 'SITEMAP_CONTAINS_NOINDEX', 'P1', name))
    elif pg.get('canonical') and urllib.parse.unquote(urllib.parse.urlsplit(pg['canonical']).path) != tgt:
        issues.append((path, ptype[tgt], 'sitemap', 'SITEMAP_URL_CANONICALISED_ELSEWHERE', 'P1', pg['canonical']))
for p in real:
    u = p['url']
    if ptype[u] == '404' or is_noindex(p):
        continue
    if u not in sm_main:
        add(p, 'sitemap', 'INDEXABLE_PAGE_NOT_IN_SITEMAP', 'P1')
robots = open(os.path.join(SITE, 'robots.txt'), encoding='utf-8').read() if os.path.isfile(os.path.join(SITE, 'robots.txt')) else ''
if 'sitemap' not in robots.lower():
    issues.append(('/robots.txt', 'file', 'robots', 'ROBOTS_NO_SITEMAP_REFERENCE', 'P2', ''))
for line in robots.splitlines():
    if re.match(r'(?i)\s*disallow:\s*/(assets|$)', line):
        issues.append(('/robots.txt', 'file', 'robots', 'ROBOTS_BLOCKS_ASSETS_OR_ALL', 'P0', line))

# stubs vs registry
reg = {}
regp = os.path.join(REPO, 'reports/factory/seo-master/slug-redirect-registry.csv')
if os.path.isfile(regp):
    for r in csv.DictReader(open(regp, encoding='utf-8')):
        reg[r['old_url']] = r
stub_by_url = {p['url']: p for p in stubs}
for old, r in reg.items():
    sp = stub_by_url.get(old)
    if r.get('status') != 'MIGRATED':
        continue
    if not sp:
        issues.append((old, 'stub', 'redirect', 'REGISTRY_ROW_WITHOUT_BUILT_STUB', 'P0', r['article_id']))
        continue
    m = re.search(r'url=(.+)$', sp.get('meta_refresh') or '', re.I)
    dest = urllib.parse.unquote(urllib.parse.urlsplit(m.group(1).strip()).path) if m else None
    if not (sp.get('meta_refresh') or '').strip().startswith('0'):
        issues.append((old, 'stub', 'redirect', 'STUB_REFRESH_NOT_ZERO', 'P2', sp.get('meta_refresh')))
    if dest != r['new_url']:
        issues.append((old, 'stub', 'redirect', 'STUB_DEST_NE_REGISTRY', 'P0', '%s != %s' % (dest, r['new_url'])))
    cpath = urllib.parse.unquote(urllib.parse.urlsplit(sp.get('canonical') or '').path)
    if cpath != r['new_url']:
        issues.append((old, 'stub', 'redirect', 'STUB_CANONICAL_NE_NEW_URL', 'P1', sp.get('canonical')))
    tgt = exists(r['new_url'])
    if not tgt:
        issues.append((old, 'stub', 'redirect', 'STUB_TARGET_MISSING', 'P0', r['new_url']))
    elif ptype.get(tgt) == 'stub':
        issues.append((old, 'stub', 'redirect', 'REDIRECT_CHAIN', 'P0', r['new_url']))
    elif is_noindex(by_url[tgt]):
        issues.append((old, 'stub', 'redirect', 'STUB_TARGET_NOINDEX', 'P1', r['new_url']))
for u in stub_by_url:
    if u not in reg:
        issues.append((u, 'stub', 'redirect', 'STUB_NOT_IN_REGISTRY', 'P2', stub_by_url[u].get('meta_refresh')))

# ---------- 4. SCHEMA ----------
ld_types = collections.Counter()
for p in real:
    u, t = p['url'], ptype[p['url']]
    nodes = []
    for b in p.get('jsonld') or []:
        if not b.get('ok'):
            add(p, 'schema', 'JSONLD_PARSE_ERROR', 'P1', b.get('error'))
            continue
        d = b['data']
        stack = [d]
        while stack:
            x = stack.pop()
            if isinstance(x, list):
                stack.extend(x)
            elif isinstance(x, dict):
                if '@graph' in x:
                    stack.extend(x['@graph'])
                if '@type' in x:
                    nodes.append(x)
    types = collections.Counter()
    for n in nodes:
        ty = n['@type'] if isinstance(n['@type'], list) else [n['@type']]
        for x in ty:
            types[x] += 1
            ld_types[(t, x)] += 1
    if not nodes and t not in ('404',):
        add(p, 'schema', 'NO_JSONLD', 'P2')
    if t == 'article':
        arts = [n for n in nodes if (n['@type'] if isinstance(n['@type'], str) else n['@type'][0]) in ('Article', 'BlogPosting', 'NewsArticle')]
        if not arts:
            add(p, 'schema', 'ARTICLE_SCHEMA_MISSING', 'P1')
        elif len(arts) > 1:
            add(p, 'schema', 'ARTICLE_SCHEMA_DUPLICATE', 'P2', len(arts))
        else:
            a = arts[0]
            for k in ('headline', 'datePublished', 'author', 'image', 'publisher', 'mainEntityOfPage'):
                if not a.get(k):
                    add(p, 'schema', 'ARTICLE_MISSING_' + k.upper(), 'P2' if k in ('headline', 'datePublished', 'author', 'image') else 'P3')
            if a.get('headline') and len(a['headline']) > 110:
                add(p, 'schema', 'ARTICLE_HEADLINE_GT_110', 'P3', len(a['headline']))
            dp, dm = str(a.get('datePublished') or ''), str(a.get('dateModified') or '')
            if dp and not re.match(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}', dp):
                add(p, 'schema', 'ARTICLE_DATE_NOT_ISO_DATETIME', 'P3', dp)
            if dp and dm and dm[:10] < dp[:10]:
                add(p, 'schema', 'ARTICLE_MODIFIED_BEFORE_PUBLISHED', 'P2', '%s < %s' % (dm, dp))
            if dp[:10] > '2026-11-30':
                add(p, 'schema', 'ARTICLE_DATE_FUTURE', 'P2', dp)
            me = a.get('mainEntityOfPage')
            me = me.get('@id') if isinstance(me, dict) else me
            if me and p.get('canonical') and me != p['canonical']:
                add(p, 'schema', 'ARTICLE_MAINENTITY_NE_CANONICAL', 'P3', me)
            img = a.get('image')
            img = img[0] if isinstance(img, list) and img else img
            img = img.get('url') if isinstance(img, dict) else img
            if isinstance(img, str):
                ip = norm_internal(img, u)
                if ip and not exists(ip):
                    add(p, 'schema', 'ARTICLE_IMAGE_FILE_MISSING', 'P2', img)
    if t not in ('home', '404'):
        bcs = [n for n in nodes if 'BreadcrumbList' in (n['@type'] if isinstance(n['@type'], list) else [n['@type']])]
        if not bcs:
            add(p, 'schema', 'BREADCRUMB_SCHEMA_MISSING', 'P3')
        for bc in bcs:
            items = bc.get('itemListElement') or []
            pos = [i.get('position') for i in items]
            if pos != list(range(1, len(items) + 1)):
                add(p, 'schema', 'BREADCRUMB_POSITIONS_WRONG', 'P2', pos)
            for i in items[:-1]:
                it = i.get('item')
                it = it.get('@id') if isinstance(it, dict) else it
                if it:
                    ip = norm_internal(it, u)
                    if ip and not exists(ip):
                        add(p, 'schema', 'BREADCRUMB_ITEM_URL_MISSING', 'P1', it)
    for n in nodes:
        ty = n['@type'] if isinstance(n['@type'], list) else [n['@type']]
        if 'FAQPage' in ty and p.get('details_count', 0) == 0 and 'faq' not in json.dumps(p.get('h2') or [], ensure_ascii=False).lower() and 'hỏi' not in json.dumps(p.get('h2') or [], ensure_ascii=False).lower():
            add(p, 'schema', 'FAQPAGE_WITHOUT_VISIBLE_FAQ', 'P2')
        if 'AggregateRating' in ty or 'Review' in ty or n.get('aggregateRating') or n.get('review'):
            add(p, 'schema', 'RATING_MARKUP_PRESENT', 'P1', ty)

# ---------- 5. IMAGES ----------
for p in real:
    u = p['url']
    for im in p.get('images') or []:
        src = im.get('src') or ''
        if not src:
            add(p, 'images', 'IMG_NO_SRC', 'P2')
            continue
        ip = norm_internal(src, u)
        if ip and not exists(ip):
            add(p, 'images', 'IMG_BROKEN_SRC', 'P1', src)
        if im.get('alt') is None:
            add(p, 'images', 'IMG_ALT_ATTRIBUTE_MISSING', 'P2', src)
        elif not im['alt'].strip() and im.get('area') in ('content', 'article'):
            add(p, 'images', 'IMG_ALT_EMPTY_IN_CONTENT', 'P3', src)
        if not (im.get('width') and im.get('height')):
            add(p, 'images', 'IMG_NO_DIMENSIONS', 'P3', src)

# ---------- 6. CONTENT ----------
wc = [(p.get('word_count') or 0) for p in real if ptype[p['url']] == 'article']
for p in real:
    u, t = p['url'], ptype[p['url']]
    if t == 'article':
        w = p.get('word_count') or 0
        if w < 300:
            add(p, 'content', 'THIN_CONTENT_LT_300', 'P1', w)
        elif w < 600:
            add(p, 'content', 'SHORT_CONTENT_300_600', 'P3', w)
        if (p.get('content_internal_links') or 0) == 0:
            add(p, 'content', 'ARTICLE_NO_INTERNAL_LINK_IN_BODY', 'P2')
        if not (p.get('features') or {}).get('cta'):
            add(p, 'content', 'ARTICLE_NO_CTA_BLOCK', 'P3')
        if len(p.get('h2') or []) < 2:
            add(p, 'content', 'ARTICLE_LT_2_H2', 'P3', len(p.get('h2') or []))

# ---------- OUTPUT ----------
with open(os.path.join(OUT, 'issues.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['url', 'page_type', 'area', 'issue', 'priority', 'detail'])
    w.writerows(issues)
cnt = collections.Counter((i[2], i[3], i[4]) for i in issues)
urls_with = collections.defaultdict(set)
for i in issues:
    urls_with[(i[2], i[3], i[4])].add(i[0])
prio = collections.Counter(i[4] for i in issues)
url_prio = collections.defaultdict(set)
for i in issues:
    url_prio[i[4]].add(i[0])
summary = {
    'site': SITE, 'pages_html_total': len(pages), 'real_pages': len(real), 'redirect_stubs': len(stubs),
    'page_types': dict(type_counts), 'sitemap_urls': len(sm_main), 'registry_rows': len(reg),
    'issue_rows_by_priority': dict(prio), 'urls_with_issue_by_priority': {k: len(v) for k, v in url_prio.items()},
    'click_depth_distribution': dict(sorted(depth_dist.items())),
    'article_word_count': {'n': len(wc), 'min': min(wc) if wc else 0, 'median': sorted(wc)[len(wc) // 2] if wc else 0, 'max': max(wc) if wc else 0},
    'external_hosts_top': ext_hosts.most_common(15),
    'issues': [{'area': a, 'issue': i, 'priority': pr, 'rows': n, 'urls': len(urls_with[(a, i, pr)])} for (a, i, pr), n in sorted(cnt.items(), key=lambda x: (x[0][2], -x[1]))],
    'jsonld_types_by_page_type': {'%s|%s' % k: v for k, v in sorted(ld_types.items())},
}
json.dump(summary, open(os.path.join(OUT, 'summary.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(os.path.join(OUT, 'url-status.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['url', 'page_type', 'indexable', 'in_sitemap', 'canonical', 'title_len', 'desc_len', 'h1_count', 'word_count', 'inbound_all', 'inbound_editorial', 'click_depth', 'jsonld_blocks'])
    for p in pages:
        u = p['url']
        w.writerow([u, ptype[u], int(ptype[u] != 'stub' and not is_noindex(p)), int(u in sm_main), p.get('canonical') or '', len(p.get('title') or ''), len(p.get('meta_description') or ''), len(p.get('h1') or []), p.get('word_count') or 0, inbound_all[u], inbound_editorial[u], depth.get(u, ''), len(p.get('jsonld') or [])])
print(json.dumps({k: v for k, v in summary.items() if k not in ('issues', 'jsonld_types_by_page_type')}, ensure_ascii=False, indent=1))
print('\nISSUES (area | issue | priority | rows | urls):')
for it in summary['issues']:
    print('  %-10s %-38s %s %7d %6d' % (it['area'], it['issue'], it['priority'], it['rows'], it['urls']))
