#!/usr/bin/env python3
"""Compare scraped production pages against a local Jekyll build (read-only).

Each input file is a JSON object {"rawHtml": "<html…>", "metadata": {"url": "https://…", "statusCode": 200}} as saved by the
page-fetch connector used in the 2026-11-29 campaign (the agent container cannot reach production directly).

Usage: prod_compare.py <site_dir> <scrape.json> [...]   -> one JSON line per page.
Compared per page: HTTP status, canonical, <title>, H1 count, article body text (.post-content), related-article block
(.article-related), hub lead block ("Bài nên đọc trước", ordered), set of links inside <main>, legal-notice count, JSON-LD count.
"""
import json, re, sys, urllib.parse
import lxml.html
WS = re.compile(r'\s+')
PROD = 'https://blog.thuexemaynguyentu.com'
def norm(href):
    return urllib.parse.unquote((href or '').replace(PROD, ''))
def facts(h, page):
    doc = lxml.html.document_fromstring(h)
    pc = doc.xpath("//*[contains(concat(' ',normalize-space(@class),' '),' post-content ')]")
    body = WS.sub(' ', pc[0].text_content()).strip() if pc else None
    rel = [norm(a.get('href')) for a in doc.xpath("//*[contains(@class,'article-related')]//a[@href]")]
    lead = [norm(a.get('href')) for a in doc.xpath("//main//section[.//h2[contains(.,'Bài nên đọc trước')]]//a[@href]")]
    main_links = set()
    for a in doc.xpath('//main//a[@href]'):
        href = norm(a.get('href'))
        base = href.split('#', 1)[0]
        if not base or (base == page and '#' in href):   # liên kết neo trong trang: bộ cào tuyệt đối hóa, bản build thì không
            continue
        if base.startswith('/'):
            main_links.add(base)
    main_links = sorted(main_links)
    return dict(title=(doc.xpath('//head/title/text()') or [''])[0], canon=[norm(c) for c in doc.xpath("//link[@rel='canonical']/@href")],
                h1=len(doc.xpath('//h1')), body=body, rel=sorted(set(rel)), lead=lead, main_links=main_links,
                notices=len(doc.xpath("//*[contains(@class,'legal-notice')]")), jsonld=len(doc.xpath("//script[@type='application/ld+json']")))
if len(sys.argv) < 3:
    sys.exit(__doc__)
site = sys.argv[1].rstrip('/')
for f in sys.argv[2:]:
    d = json.load(open(f)); h = d['rawHtml']; m = d['metadata']
    url = m.get('url') or m.get('sourceURL'); path = norm(url)
    p = facts(h, path)
    try:
        l = facts(open(site + path + ('index.html' if path.endswith('/') else ''), encoding='utf-8').read(), path)
    except FileNotFoundError:
        print(json.dumps({'url': path, 'status': m.get('statusCode'), 'local': 'MISSING'}, ensure_ascii=False)); continue
    rec = {'url': path, 'status': m.get('statusCode'), 'canonical_self': p['canon'] == [path], 'h1': p['h1'],
           'title_same': p['title'] == l['title'], 'related_same': p['rel'] == l['rel'], 'related_n': len(p['rel']),
           'lead_same': p['lead'] == l['lead'], 'lead_n': len(p['lead']), 'main_links_same': p['main_links'] == l['main_links'],
           'main_links_n': len(p['main_links']), 'notices_same': p['notices'] == l['notices'], 'jsonld': p['jsonld']}
    if l['body'] is not None:
        rec['body_same'] = p['body'] == l['body']; rec['words'] = len((p['body'] or '').split())
    rec['pass'] = bool(rec['status'] == 200 and rec['canonical_self'] and rec['h1'] == 1 and rec['title_same'] and rec['related_same']
                       and rec['lead_same'] and rec['main_links_same'] and rec['notices_same'] and rec.get('body_same', True))
    print(json.dumps(rec, ensure_ascii=False))
