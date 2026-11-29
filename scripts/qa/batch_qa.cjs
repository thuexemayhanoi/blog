#!/usr/bin/env node
/* Batch browser QA of every real page of the built site (Chromium, resumable).
 * Usage: node batch_qa.cjs <urls.txt> <results.jsonl> [--base http://127.0.0.1:4100] [--workers 2]
 * Per page: load at 1440x900, then resize to 820x1180 and 390x844 (no reload); record horizontal overflow per width,
 * console errors, page errors, failed same-origin requests, h1 count, broken images, CLS during load, DOM size, timings.
 */
const fs = require('fs');
const { chromium } = require('playwright');

const args = process.argv.slice(2);
const urlsFile = args[0];
const outFile = args[1];
const opt = (k, d) => (args.includes(k) ? args[args.indexOf(k) + 1] : d);
const BASE = opt('--base', 'http://127.0.0.1:4100');
const WORKERS = parseInt(opt('--workers', '2'), 10);
const PROD = 'https://blog.thuexemaynguyentu.com';
const WIDTHS = [[1440, 900], [820, 1180], [390, 844]];

const all = fs.readFileSync(urlsFile, 'utf8').split('\n').map((s) => s.trim()).filter(Boolean);
const done = new Set();
if (fs.existsSync(outFile)) {
  for (const l of fs.readFileSync(outFile, 'utf8').split('\n')) {
    if (!l.trim()) continue;
    try { done.add(JSON.parse(l).url); } catch (e) { /* torn line */ }
  }
}
const queue = all.filter((u) => !done.has(u));
console.log(`total ${all.length}, done ${done.size}, todo ${queue.length}, workers ${WORKERS}`);
const out = fs.createWriteStream(outFile, { flags: 'a' });

async function measure(page) {
  return page.evaluate(() => {
    const de = document.documentElement;
    const vw = window.innerWidth;
    const over = de.scrollWidth - vw;
    const offenders = [];
    if (over > 1) {
      for (const el of document.querySelectorAll('body *')) {
        const r = el.getBoundingClientRect();
        if (r.width === 0 || r.height === 0) continue;
        if (r.right > vw + 1) {
          const cs = getComputedStyle(el);
          if (cs.position === 'fixed') continue;
          offenders.push({ el: el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : ''), right: Math.round(r.right), w: Math.round(r.width) });
        }
      }
      offenders.sort((a, b) => b.right - a.right);
    }
    return { vw, over, offenders: offenders.slice(0, 3) };
  });
}

async function worker(browser, id) {
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
  await ctx.addInitScript(() => {
    window.__cls = 0;
    try {
      new PerformanceObserver((list) => {
        for (const e of list.getEntries()) if (!e.hadRecentInput) window.__cls += e.value;
      }).observe({ type: 'layout-shift', buffered: true });
    } catch (e) { /* unsupported */ }
  });
  await ctx.route('**/*', (route) => {
    const u = route.request().url();
    if (u.startsWith(BASE)) return route.continue();
    if (u.startsWith(PROD)) return route.continue({ url: BASE + u.slice(PROD.length) });
    if (u.startsWith('data:') || u.startsWith('blob:')) return route.continue();
    return route.abort();
  });
  let page = await ctx.newPage();
  while (queue.length) {
    const url = queue.shift();
    const rec = { url, console: [], pageerror: [], failed: [], ext: [] };
    const onConsole = (m) => { if (m.type() === 'error') rec.console.push(m.text().slice(0, 200)); };
    const onErr = (e) => rec.pageerror.push(String(e).slice(0, 200));
    const onResp = (r) => { const u = r.url(); if (u.startsWith(BASE) && r.status() >= 400) rec.failed.push(r.status() + ' ' + u.slice(BASE.length).slice(0, 150)); };
    const onReqFail = (r) => { const u = r.url(); if (u.startsWith(BASE)) rec.failed.push('FAILED ' + u.slice(BASE.length).slice(0, 150)); else { try { rec.ext.push(new URL(u).host); } catch (e) { /* ignore */ } } };
    page.on('console', onConsole); page.on('pageerror', onErr); page.on('response', onResp); page.on('requestfailed', onReqFail);
    try {
      await page.setViewportSize({ width: 1440, height: 900 });
      const resp = await page.goto(BASE + encodeURI(url), { waitUntil: 'load', timeout: 30000 });
      rec.status = resp ? resp.status() : 0;
      await page.waitForTimeout(150);
      rec.base = await page.evaluate(() => ({
        h1: document.querySelectorAll('h1').length,
        main: document.querySelectorAll('main, [role=main]').length,
        title: (document.title || '').length,
        dom: document.getElementsByTagName('*').length,
        brokenImg: Array.from(document.images).filter((i) => i.complete && i.naturalWidth === 0 && i.loading !== 'lazy').map((i) => i.currentSrc || i.src).slice(0, 5),
        cls: Math.round((window.__cls || 0) * 1000) / 1000,
        dcl: Math.round(performance.timing.domContentLoadedEventEnd - performance.timing.navigationStart),
        load: Math.round(performance.timing.loadEventEnd - performance.timing.navigationStart),
        theme: document.documentElement.getAttribute('data-theme') || '',
      }));
      rec.w = {};
      for (const [w, h] of WIDTHS) {
        await page.setViewportSize({ width: w, height: h });
        await page.waitForTimeout(60);
        rec.w[w] = await measure(page);
      }
      rec.mobile = await page.evaluate(() => {
        const c = document.querySelector('.post-content, main');
        if (!c) return {};
        let small = 0; let wideTbl = 0; let wideImg = 0;
        const vw = window.innerWidth;
        for (const el of c.querySelectorAll('p, li, td, th, a, span')) {
          if (!el.textContent.trim()) continue;
          if (parseFloat(getComputedStyle(el).fontSize) < 12) small++;
        }
        for (const t of c.querySelectorAll('table')) { if (t.getBoundingClientRect().right > vw + 1 && getComputedStyle(t.parentElement).overflowX === 'visible') wideTbl++; }
        for (const i of c.querySelectorAll('img')) { if (i.getBoundingClientRect().width > vw + 1) wideImg++; }
        return { small, wideTbl, wideImg };
      });
    } catch (e) {
      rec.error = String(e).slice(0, 200);
      try { await page.close(); } catch (e2) { /* ignore */ }
      page = await ctx.newPage();
    }
    page.off('console', onConsole); page.off('pageerror', onErr); page.off('response', onResp); page.off('requestfailed', onReqFail);
    rec.ext = Array.from(new Set(rec.ext));
    out.write(JSON.stringify(rec) + '\n');
  }
  await ctx.close();
}

(async () => {
  const browser = await chromium.launch();
  await Promise.all(Array.from({ length: WORKERS }, (_, i) => worker(browser, i)));
  await browser.close();
  out.end();
  console.log('DONE');
})();
