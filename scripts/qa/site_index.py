#!/usr/bin/env python3
"""Build a shared page index (JSONL) from a built Jekyll _site directory.

Usage: site_index.py <site_dir> <out_jsonl> [--jobs N]

One JSON object per HTML file. Read-only on the site dir.
"""
import json
import os
import re
import sys
from multiprocessing import Pool

import lxml.html

WS = re.compile(r"\s+")


def text_of(el):
    return WS.sub(" ", el.text_content() or "").strip()


def area_of(el):
    """Nearest structural ancestor: header / footer / nav / aside / main."""
    cur = el.getparent()
    hits = []
    while cur is not None:
        tag = cur.tag if isinstance(cur.tag, str) else ""
        if tag in ("header", "footer", "nav", "aside", "main", "article"):
            hits.append(tag)
        cls = cur.get("class") or ""
        if "breadcrumb" in cls:
            hits.append("breadcrumb")
        if "related" in cls:
            hits.append("related")
        if "post-content" in cls or "article-body" in cls:
            hits.append("content")
        if "toc" in cls.split() or "post-toc" in cls or "table-of-contents" in cls:
            hits.append("toc")
        if "assistant" in cls:
            hits.append("assistant")
        if "post-navigation" in cls:
            hits.append("postnav")
        if "mega-menu" in cls or "mobile-nav" in cls or "mobile-submenu" in cls:
            hits.append("menu")
        cur = cur.getparent()
    # precedence: most specific first
    for k in ("breadcrumb", "toc", "related", "postnav", "assistant", "menu", "content"):
        if k in hits:
            return k
    for k in ("nav", "header", "footer", "aside", "article", "main"):
        if k in hits:
            return k
    return "other"


def parse(args):
    site, path = args
    rel = os.path.relpath(path, site)
    if rel.endswith("index.html"):
        url = "/" + rel[: -len("index.html")]
    else:
        url = "/" + rel
    rec = {"file": rel, "url": url, "bytes": os.path.getsize(path)}
    try:
        raw = open(path, "rb").read()
        doc = lxml.html.document_fromstring(raw.decode("utf-8", "replace"))
    except Exception as e:  # noqa: BLE001
        rec["error"] = repr(e)
        return rec
    html = doc if doc.tag == "html" else doc.getroottree().getroot()
    rec["lang"] = html.get("lang")
    head = doc.find(".//head")
    titles = doc.xpath("//head/title")
    rec["title"] = text_of(titles[0]) if titles else None
    rec["title_count"] = len(titles)
    metas = {}
    for m in doc.xpath("//meta"):
        k = m.get("name") or m.get("property") or m.get("http-equiv")
        if k:
            metas.setdefault(k.lower(), []).append(m.get("content"))
    rec["meta_description"] = (metas.get("description") or [None])[0]
    rec["meta_description_count"] = len(metas.get("description") or [])
    rec["meta_robots"] = (metas.get("robots") or [None])[0]
    rec["meta_refresh"] = (metas.get("refresh") or [None])[0]
    rec["og"] = {k: v[0] for k, v in metas.items() if k.startswith("og:") or k.startswith("article:")}
    rec["twitter"] = {k: v[0] for k, v in metas.items() if k.startswith("twitter:")}
    rec["viewport"] = (metas.get("viewport") or [None])[0]
    canon = doc.xpath("//link[@rel='canonical']/@href")
    rec["canonical"] = canon[0] if canon else None
    rec["canonical_count"] = len(canon)
    rec["alternates"] = [
        {"hreflang": l.get("hreflang"), "type": l.get("type"), "href": l.get("href")}
        for l in doc.xpath("//link[@rel='alternate']")
    ]
    rec["h1"] = [text_of(h) for h in doc.xpath("//h1")]
    rec["h2"] = [text_of(h) for h in doc.xpath("//h2")]
    rec["h3_count"] = len(doc.xpath("//h3"))
    # heading order
    order = []
    for h in doc.iter("h1", "h2", "h3", "h4", "h5", "h6"):
        order.append(int(h.tag[1]))
    rec["heading_levels"] = order
    links = []
    for a in doc.xpath("//a[@href]"):
        links.append({
            "href": a.get("href"),
            "text": text_of(a)[:120],
            "rel": a.get("rel"),
            "target": a.get("target"),
            "area": area_of(a),
            "aria": a.get("aria-label"),
        })
    rec["links"] = links
    imgs = []
    for im in doc.xpath("//img"):
        imgs.append({
            "src": im.get("src"),
            "alt": im.get("alt"),
            "width": im.get("width"),
            "height": im.get("height"),
            "loading": im.get("loading"),
            "srcset": bool(im.get("srcset")),
            "area": area_of(im),
        })
    rec["images"] = imgs
    ld = []
    for s in doc.xpath("//script[@type='application/ld+json']"):
        txt = s.text or ""
        try:
            ld.append({"ok": True, "data": json.loads(txt)})
        except Exception as e:  # noqa: BLE001
            ld.append({"ok": False, "error": str(e)[:200], "raw": txt[:300]})
    rec["jsonld"] = ld
    rec["scripts"] = [s.get("src") for s in doc.xpath("//script[@src]")]
    rec["inline_script_bytes"] = sum(len(s.text or "") for s in doc.xpath("//script[not(@src)]") if (s.get("type") or "") != "application/ld+json")
    rec["stylesheets"] = [l.get("href") for l in doc.xpath("//link[@rel='stylesheet']")]
    rec["inline_style_bytes"] = sum(len(s.text or "") for s in doc.xpath("//style"))
    main = doc.xpath("//*[contains(concat(' ', normalize-space(@class), ' '), ' post-content ')]")
    scope = "post-content"
    if not main:
        main = doc.xpath("//main")
        scope = "main"
    if not main:
        main = doc.xpath("//body")
        scope = "body"
    if main:
        m = main[0]
        txt = text_of(m)
        rec["content_scope"] = scope
        rec["word_count"] = len(txt.split())
        rec["content_text_head"] = txt[:400]
        rec["content_p_count"] = len(m.xpath(".//p"))
        rec["content_internal_links"] = sum(1 for a in m.xpath(".//a[@href]") if (a.get("href") or "").startswith("/") or "blog.thuexemaynguyentu.com" in (a.get("href") or ""))
        rec["content_tel_links"] = sum(1 for a in m.xpath(".//a[@href]") if (a.get("href") or "").startswith("tel:"))
    body = doc.find(".//body")
    rec["body_class"] = body.get("class") if body is not None else None
    cls_all = set()
    for el in doc.iter():
        c = el.get("class") if isinstance(el.tag, str) else None
        if c:
            cls_all.update(c.split())
    feat = {}
    for name, keys in {
        "toc": ("post-toc", "toc", "table-of-contents", "pds-toc"),
        "faq": ("faq", "faq-item", "faq-accordion", "pds-faq", "faq-list"),
        "related": ("related-articles", "related-posts", "related", "related-ring"),
        "breadcrumb": ("breadcrumb", "breadcrumbs"),
        "cta": ("post-cta", "cta", "cta-box"),
        "pagination": ("pagination", "pager"),
        "calculator": ("calculator", "price-calculator", "rental-calculator"),
        "pricing_table": ("pricing-table", "price-table"),
        "assistant": ("assistant", "assistant-panel", "assistant-widget"),
        "phone_launcher": ("phone-launcher",),
        "theme_toggle": ("theme-toggle",),
        "legal_notice": ("legal-notice",),
        "price_notice": ("price-notice",),
    }.items():
        feat[name] = any(k in cls_all for k in keys)
    rec["features"] = feat
    rec["details_count"] = len(doc.xpath("//details"))
    rec["table_count"] = len(doc.xpath("//table"))
    rec["form_count"] = len(doc.xpath("//form"))
    rec["iframe_src"] = [i.get("src") for i in doc.xpath("//iframe")]
    rec["time_datetime"] = [t.get("datetime") for t in doc.xpath("//time[@datetime]")][:4]
    return rec


def main():
    site = sys.argv[1].rstrip("/")
    out = sys.argv[2]
    jobs = 3
    if "--jobs" in sys.argv:
        jobs = int(sys.argv[sys.argv.index("--jobs") + 1])
    files = []
    for root, _dirs, names in os.walk(site):
        for n in names:
            if n.endswith(".html"):
                files.append(os.path.join(root, n))
    files.sort()
    with Pool(jobs) as p, open(out, "w", encoding="utf-8") as fh:
        for i, rec in enumerate(p.imap(parse, [(site, f) for f in files], chunksize=50)):
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print("pages", len(files), "->", out)


if __name__ == "__main__":
    main()
