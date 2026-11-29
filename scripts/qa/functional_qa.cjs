#!/usr/bin/env node
/* Functional QA of site features at 390 / 820 / 1440 px (Chromium by default; --engine firefox|webkit).
 * Usage: node functional_qa.cjs <out.json> [--base http://127.0.0.1:4100] [--shots dir] [--engine chromium]
 * Each check is recorded PASS/FAIL with detail; nothing is skipped silently.
 */
const fs = require('fs');
const path = require('path');
const playwright = require('playwright');

const args = process.argv.slice(2);
const OUT = args[0];
const opt = (k, d) => (args.includes(k) ? args[args.indexOf(k) + 1] : d);
const BASE = opt('--base', 'http://127.0.0.1:4100');
const ENGINE = opt('--engine', 'chromium');
const SHOTS = opt('--shots', path.join(path.dirname(OUT), 'shots'));
const PROD = 'https://blog.thuexemaynguyentu.com';
fs.mkdirSync(SHOTS, { recursive: true });
const VIEWPORTS = [{ name: 'mobile-390', width: 390, height: 844, mobile: true }, { name: 'tablet-820', width: 820, height: 1180, mobile: true }, { name: 'desktop-1440', width: 1440, height: 900, mobile: false }];
const ARTICLE = opt('--article', '/hoi-dap/2026/09/29/xe-50cc-co-can-bang-lai-khong/');
const results = [];
const rec = (vp, name, ok, detail) => { results.push({ viewport: vp, test: name, result: ok ? 'PASS' : 'FAIL', detail: String(detail === undefined ? '' : detail).slice(0, 400) }); };

async function newCtx(browser, vp, extra = {}) {
  const ctx = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, hasTouch: vp.mobile, deviceScaleFactor: 1, ...extra });
  await ctx.route('**/*', (route) => {
    const u = route.request().url();
    if (u.startsWith(BASE) || u.startsWith('data:') || u.startsWith('blob:')) return route.continue();
    if (u.startsWith(PROD)) return route.continue({ url: BASE + u.slice(PROD.length) });
    return route.abort();
  });
  return ctx;
}
async function open(ctx, url, errs) {
  const page = await ctx.newPage();
  page.on('console', (m) => { if (m.type() === 'error' && !/ERR_FAILED|net::ERR/.test(m.text())) errs.push(url + ' :: ' + m.text().slice(0, 160)); });
  page.on('pageerror', (e) => errs.push(url + ' :: PAGEERROR ' + String(e).slice(0, 160)));
  await page.goto(BASE + encodeURI(url), { waitUntil: 'load', timeout: 30000 });
  await page.waitForTimeout(150);
  return page;
}
const overflow = (page) => page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
const focusInfo = (page) => page.evaluate(() => {
  const el = document.activeElement; if (!el) return null;
  const cs = getComputedStyle(el);
  return { tag: el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.split(/\s+/)[0] : ''), outline: cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0, shadow: cs.boxShadow !== 'none', text: (el.textContent || '').trim().slice(0, 30) };
});

async function run(browser, vp) {
  const V = vp.name;
  const errs = [];
  const ctx = await newCtx(browser, vp);
  try {
    // ---- homepage basics
    let page = await open(ctx, '/', errs);
    rec(V, 'home: no horizontal overflow', (await overflow(page)) <= 1, await overflow(page));
    rec(V, 'home: one h1 + main landmark', await page.evaluate(() => document.querySelectorAll('h1').length === 1 && document.querySelectorAll('main').length === 1));
    // skip link
    await page.keyboard.press('Tab');
    const f0 = await focusInfo(page);
    rec(V, 'skip link is first focus stop', f0 && /skip-link/.test(f0.tag), JSON.stringify(f0));
    // ---- theme toggle + persistence
    await page.evaluate(() => { if (document.activeElement) document.activeElement.blur(); }); // the focused skip link overlays the header corner
    await page.waitForTimeout(150);
    const t0 = await page.evaluate(() => document.documentElement.getAttribute('data-theme'));
    const toggles = page.locator('[data-theme-toggle]');
    let clicked = false;
    const usable = async (i) => (await toggles.nth(i).isVisible()) && !(await toggles.nth(i).evaluate((el) => !!el.closest('[inert]')));
    for (let i = 0; i < await toggles.count(); i++) { if (await usable(i)) { await toggles.nth(i).click(); clicked = true; break; } }
    if (!clicked) { // toggle lives inside the mobile menu
      await page.locator('[data-mobile-menu-open]').first().click(); await page.waitForTimeout(500);
      for (let i = 0; i < await toggles.count(); i++) { if (await usable(i)) { await toggles.nth(i).click(); clicked = true; break; } }
      await page.keyboard.press('Escape'); await page.waitForTimeout(300);
    }
    const t1 = await page.evaluate(() => document.documentElement.getAttribute('data-theme'));
    rec(V, 'theme toggle switches theme', clicked && t0 !== t1, `${t0} -> ${t1}`);
    await page.reload({ waitUntil: 'load' });
    const t2 = await page.evaluate(() => document.documentElement.getAttribute('data-theme'));
    rec(V, 'theme persists after reload', t2 === t1, t2);
    const fouc = await page.evaluate(() => { return Array.from(document.querySelectorAll('head script:not([src])')).some((s) => /nguyentu-theme/.test(s.textContent) && /dataset\.theme|data-theme/.test(s.textContent)); });
    rec(V, 'theme applied by inline head script (no flash)', fouc);
    rec(V, 'dark theme: no horizontal overflow', (await overflow(page)) <= 1, await overflow(page));
    await page.screenshot({ path: path.join(SHOTS, `${V}-home-${t2}.png`) });
    await page.evaluate(() => { try { localStorage.removeItem('nguyentu-theme'); } catch (e) { /* */ } });
    await page.reload({ waitUntil: 'load' });

    // ---- navigation
    if (!vp.mobile || vp.width >= 1024) {
      const dd = page.locator('.desktop-nav .dropdown-toggle').first();
      if (await dd.isVisible()) {
        await dd.click();
        rec(V, 'desktop dropdown stays open after hover+click (aria-expanded)', (await dd.getAttribute('aria-expanded')) === 'true');
        await page.waitForTimeout(450);
        const visible = await page.locator('.desktop-nav .dropdown-menu').first().isVisible();
        rec(V, 'desktop dropdown menu visible', visible);
        await dd.click();
        rec(V, 'desktop dropdown closes on second click', (await dd.getAttribute('aria-expanded')) === 'false');
        await dd.click();
        await page.keyboard.press('Escape');
        rec(V, 'desktop dropdown closes on Escape', (await dd.getAttribute('aria-expanded')) === 'false');
        await dd.focus(); await page.keyboard.press('Tab'); await page.keyboard.press('Shift+Tab');
        const fi = await focusInfo(page);
        rec(V, 'desktop dropdown toggle shows keyboard focus ring', fi && fi.outline, JSON.stringify(fi));
      } else rec(V, 'desktop nav visible', false, 'dropdown toggle not visible');
    }
    const burger = page.locator('[data-mobile-menu-open]').first();
    if (await burger.isVisible()) {
      await burger.click(); await page.waitForTimeout(600);
      rec(V, 'mobile menu opens (body class + aria-expanded)', await page.evaluate(() => document.body.classList.contains('mobile-menu-open')) && (await burger.getAttribute('aria-expanded')) === 'true');
      const inside = await page.evaluate(() => !!document.activeElement && !!document.activeElement.closest('#mobileMenu'));
      rec(V, 'mobile menu moves focus inside panel', inside);
      const sub = page.locator('.mobile-menu-inner .submenu-toggle, .mobile-nav .submenu-toggle').first();
      if (await sub.count()) { await sub.click(); rec(V, 'mobile submenu accordion expands', (await sub.getAttribute('aria-expanded')) === 'true'); }
      for (let i = 0; i < 40; i++) await page.keyboard.press('Tab');
      rec(V, 'mobile menu traps focus', await page.evaluate(() => !!document.activeElement.closest('#mobileMenu')));
      await page.screenshot({ path: path.join(SHOTS, `${V}-mobile-menu.png`) });
      await page.keyboard.press('Escape'); await page.waitForTimeout(250);
      rec(V, 'mobile menu closes on Escape and restores focus', await page.evaluate(() => !document.body.classList.contains('mobile-menu-open') && !!document.activeElement && document.activeElement.hasAttribute('data-mobile-menu-open')));
    } else if (vp.mobile) rec(V, 'hamburger visible on small viewport', false);

    // ---- footer links resolve
    const footLinks = await page.evaluate(() => Array.from(document.querySelectorAll('footer a[href^="/"]')).map((a) => a.getAttribute('href')));
    let bad = [];
    for (const h of Array.from(new Set(footLinks))) { const r = await ctx.request.get(BASE + encodeURI(h)); if (r.status() !== 200) bad.push(r.status() + ' ' + h); }
    rec(V, `footer: ${new Set(footLinks).size} internal links all return 200`, bad.length === 0, bad.join(', '));

    // ---- phone launcher
    const pl = page.locator('.phone-launcher__toggle').first();
    if (await pl.count() && await pl.isVisible()) {
      await pl.click(); await page.waitForTimeout(150);
      const hrefs = await page.evaluate(() => Array.from(document.querySelectorAll('#phoneActions a')).map((a) => a.getAttribute('href')));
      rec(V, 'quick call launcher opens with tel/Zalo/WhatsApp/Maps', (await pl.getAttribute('aria-expanded')) === 'true' && hrefs.some((h) => h === 'tel:+84942467674') && hrefs.some((h) => /zalo\.me\/0942467674/.test(h)) && hrefs.some((h) => /wa\.me\/84942467674/.test(h)), hrefs.join(' | '));
      await page.keyboard.press('Escape');
    } else {
      // Thiết kế hiện tại (CSS từ 2026-09-15): nút gọi nhanh nổi chỉ hiện dưới 768px. Ở tablet/desktop kiểm tra khối liên hệ của trang chủ còn dùng được.
      const hero = await page.evaluate(() => Array.from(document.querySelectorAll('main a[href^="tel:"], main a[href*="zalo.me"]')).filter((a) => a.getClientRects().length > 0).map((a) => a.getAttribute('href')));
      rec(V, 'quick call launcher is mobile-only by design; home shows tel + Zalo buttons at this width', hero.includes('tel:+84942467674') && hero.some((h) => /zalo\.me\/0942467674/.test(h)), hero.slice(0, 4).join(' | '));
    }
    // ---- assistant
    const at = page.locator('#assistant-toggle');
    if (await at.count() && await at.isVisible()) {
      await at.click(); await page.waitForTimeout(250);
      const panelVisible = await page.locator('#assistant-panel').isVisible();
      rec(V, 'assistant opens', panelVisible);
      const q = page.locator('.assistant-question-btn').first();
      const before = await page.locator('#assistant-messages > *').count();
      await q.click(); await page.waitForTimeout(600);
      const after = await page.locator('#assistant-messages > *').count();
      rec(V, 'assistant quick question appends an answer', after > before, `${before} -> ${after}`);
      const cover = await page.evaluate(() => { const p = document.querySelector('#assistant-panel').getBoundingClientRect(); return Math.round((p.width * p.height) / (window.innerWidth * window.innerHeight) * 100); });
      rec(V, 'assistant panel fits viewport', await page.evaluate(() => { const p = document.querySelector('#assistant-panel').getBoundingClientRect(); return p.left >= -1 && p.right <= window.innerWidth + 1 && p.top >= -1; }), `covers ${cover}% of viewport`);
      await page.screenshot({ path: path.join(SHOTS, `${V}-assistant.png`) });
      await page.keyboard.press('Escape'); await page.waitForTimeout(800);
      rec(V, 'assistant closes on Escape and returns focus to its toggle', await page.evaluate(() => !document.querySelector('#assistant-panel').classList.contains('active') && document.activeElement.id === 'assistant-toggle'));
    } else rec(V, 'assistant toggle present', false);
    await page.close();

    // ---- pricing + calculator
    page = await open(ctx, '/bang-gia/', errs);
    rec(V, 'pricing: no horizontal overflow', (await overflow(page)) <= 1, await overflow(page));
    const calc = await page.evaluate(() => !!document.querySelector('#rental-calculator'));
    const calcPage = calc ? page : await open(ctx, '/', errs);
    if (await calcPage.locator('#rental-calculator').count()) {
      const cases = await calcPage.evaluate(() => {
        const sel = document.querySelector('#vehicle-select'); const days = document.querySelector('#days-input');
        const out = [];
        const fire = (el, t) => el.dispatchEvent(new Event(t, { bubbles: true }));
        const opts = Array.from(sel.options).filter((o) => o.value);
        for (const o of opts) {
          for (const d of [1, 3, 7, 14, 30]) {
            sel.value = o.value; fire(sel, 'change'); days.value = String(d); fire(days, 'input'); fire(days, 'change');
            out.push({ v: o.dataset.name, d, dayMin: +o.dataset.dayMin, dayMax: +o.dataset.dayMax, weekMin: +o.dataset.weekMin, weekMax: +o.dataset.weekMax, monthMin: +o.dataset.monthMin, monthMax: +o.dataset.monthMax, price: document.querySelector('#estimated-price').textContent.trim(), deposit: document.querySelector('#estimated-deposit').textContent.trim() });
          }
        }
        for (const bad of ['0', '-5', '99999', 'abc', '']) { days.value = bad; fire(days, 'input'); fire(days, 'change'); out.push({ invalid: bad, price: document.querySelector('#estimated-price').textContent.trim() }); }
        return out;
      });
      const valid = cases.filter((c) => c.v);
      const noNaN = cases.every((c) => !/NaN|undefined|Infinity/.test(c.price));
      rec(V, `calculator: ${valid.length} vehicle×duration cases + 5 invalid inputs never show NaN/undefined`, noNaN, JSON.stringify(cases.filter((c) => /NaN|undefined|Infinity/.test(c.price)).slice(0, 3)));
      const oneDay = valid.filter((c) => c.d === 1 && c.dayMin > 0);
      const okDay = oneDay.every((c) => c.price.replace(/[^\d]/g, '').includes(String(c.dayMin)));
      rec(V, `calculator: 1-day price equals data-day-min for ${oneDay.length} priced vehicles`, okDay, JSON.stringify(oneDay.filter((c) => !c.price.replace(/[^\d]/g, '').includes(String(c.dayMin))).slice(0, 3)));
      fs.writeFileSync(path.join(path.dirname(OUT), `calculator-cases-${V}.json`), JSON.stringify(cases, null, 1));
      const dbtn = calcPage.locator('.day-btn').first(); await dbtn.focus(); await calcPage.keyboard.press('Tab'); await calcPage.keyboard.press('Shift+Tab');
      const fi = await focusInfo(calcPage);
      rec(V, 'calculator day button shows keyboard focus ring', fi && fi.outline, JSON.stringify(fi));
    } else rec(V, 'calculator present on /bang-gia/ or /', false);
    await page.close(); if (calcPage !== page) await calcPage.close().catch(() => {});

    // ---- search
    page = await open(ctx, '/tim-kiem/?q=thuê xe máy theo tháng', errs);
    await page.waitForFunction(() => document.querySelectorAll('#site-search-results li').length > 0 || /không|chưa|lỗi/i.test(document.querySelector('#site-search-status').textContent), null, { timeout: 15000 }).catch(() => {});
    const n1 = await page.locator('#site-search-results li').count();
    rec(V, 'search: ?q= prefill returns results', n1 > 0 && (await page.inputValue('#site-search-query')) === 'thuê xe máy theo tháng', `${n1} results`);
    const hrefs = await page.evaluate(() => Array.from(document.querySelectorAll('#site-search-results a')).slice(0, 8).map((a) => a.getAttribute('href')));
    bad = [];
    for (const h of hrefs) { const u = h.startsWith('http') ? h.replace(PROD, BASE) : BASE + h; const r = await ctx.request.get(encodeURI(decodeURI(u))); if (r.status() !== 200) bad.push(r.status() + ' ' + h); }
    rec(V, 'search: first results resolve 200', bad.length === 0 && hrefs.length > 0, bad.join(', '));
    for (const [label, q] of [['vision', 'vision'], ['giá thuê', 'giá thuê']]) {
      await page.fill('#site-search-query', q); await page.keyboard.press('Enter'); await page.waitForTimeout(700);
      rec(V, `search: query "${label}" returns results`, (await page.locator('#site-search-results li').count()) > 0, await page.locator('#site-search-status').textContent());
    }
    await page.fill('#site-search-query', 'zzqxwv khongcobainao'); await page.keyboard.press('Enter'); await page.waitForTimeout(700);
    rec(V, 'search: no-result query shows empty state', (await page.locator('#site-search-results li').count()) === 0, await page.locator('#site-search-status').textContent());
    let xss = false; page.on('dialog', async (d) => { xss = true; await d.dismiss(); });
    await page.fill('#site-search-query', '<img src=x onerror=alert(1)>'); await page.keyboard.press('Enter'); await page.waitForTimeout(700);
    const injected = await page.evaluate(() => !!document.querySelector('#site-search-output img[src="x"], main img[onerror]'));
    rec(V, 'search: HTML in query is not executed/injected (no XSS)', !xss && !injected);
    await page.fill('#site-search-query', 'thu tuc'); await page.focus('#site-search-query'); await page.keyboard.press('Tab');
    const fb = await focusInfo(page);
    rec(V, 'search button shows keyboard focus ring', fb && fb.outline, JSON.stringify(fb));
    rec(V, 'search: no horizontal overflow', (await overflow(page)) <= 1, await overflow(page));
    await page.close();

    // ---- article design system
    page = await open(ctx, ARTICLE, errs);
    rec(V, 'article: no horizontal overflow', (await overflow(page)) <= 1, await overflow(page));
    const art = await page.evaluate(() => ({
      h1: document.querySelectorAll('h1').length,
      breadcrumb: !!document.querySelector('[class*="breadcrumb"] a'),
      cta: !!document.querySelector('.post-cta a[href^="tel:"], .post-cta a[href*="zalo"], .post-cta a'),
      related: Array.from(document.querySelectorAll('[class*="related"] a[href]')).map((a) => a.getAttribute('href')),
      nav: !!document.querySelector('.post-navigation a'),
      progress: !!document.querySelector('.reading-progress-bar'),
      toc: document.querySelectorAll('[class*="toc"] a[href^="#"]').length,
      tocTargetsOk: Array.from(document.querySelectorAll('[class*="toc"] a[href^="#"]')).every((a) => { try { return !!document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1))); } catch (e) { return false; } }),
      details: document.querySelectorAll('.post-content details, .faq details, [class*="faq"] details').length,
      self: location.pathname,
    }));
    rec(V, 'article: h1, breadcrumb, CTA, post navigation present', art.h1 === 1 && art.breadcrumb && art.cta && art.nav, JSON.stringify({ h1: art.h1, breadcrumb: art.breadcrumb, cta: art.cta, nav: art.nav }));
    const relSet = Array.from(new Set(art.related));
    rec(V, `article: related block has >=2 unique cards, no self-link (${relSet.length})`, relSet.length >= 2 && !relSet.includes(decodeURI(art.self)) && !relSet.includes(art.self), relSet.slice(0, 6).join(' | '));
    bad = [];
    for (const h of relSet.slice(0, 8)) { const r = await ctx.request.get(BASE + encodeURI(decodeURI(h.replace(PROD, '')))); if (r.status() !== 200) bad.push(r.status() + ' ' + h); }
    rec(V, 'article: related card links return 200', bad.length === 0, bad.join(', '));
    if (art.toc) rec(V, `article: TOC links (${art.toc}) all target existing headings`, art.tocTargetsOk);
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight)); await page.waitForTimeout(250);
    const pw = await page.evaluate(() => { const b = document.querySelector('.reading-progress-bar'); if (!b) return null; const r = b.getBoundingClientRect(); return Math.round(r.width / window.innerWidth * 100); });
    rec(V, 'article: reading progress bar advances on scroll', pw === null ? false : pw > 50, pw + '% width at bottom');
    await page.screenshot({ path: path.join(SHOTS, `${V}-article.png`) });
    await page.close();

    // ---- listing pagination
    page = await open(ctx, '/thue-xe/thue-thang/', errs);
    const next = await page.evaluate(() => { const a = document.querySelector('a[rel="next"], .pagination a.next, [class*="pagination"] a[aria-label*="sau" i], [class*="pagination"] a[aria-label*="tiếp" i]'); return a ? a.getAttribute('href') : null; });
    if (next) {
      const r = await ctx.request.get(BASE + encodeURI(decodeURI(next.replace(PROD, ''))));
      rec(V, 'hub pagination: next page link resolves 200', r.status() === 200, next);
      const pages = await page.evaluate(() => Array.from(document.querySelectorAll('[class*="pagination"] a[href]')).map((a) => a.getAttribute('href')));
      bad = [];
      for (const h of Array.from(new Set(pages))) { const rr = await ctx.request.get(BASE + encodeURI(decodeURI(h.replace(PROD, '')))); if (rr.status() !== 200) bad.push(rr.status() + ' ' + h); }
      rec(V, `hub pagination: all ${new Set(pages).size} pagination links resolve`, bad.length === 0, bad.join(', '));
    } else rec(V, 'hub pagination: next link found', false, 'no rel=next/pagination link on /thue-xe/thue-thang/');
    rec(V, 'hub: no horizontal overflow', (await overflow(page)) <= 1, await overflow(page));
    await page.close();

    // ---- 404
    page = await open(ctx, '/404.html', errs);
    rec(V, '404: renders with h1 and link to topics', await page.evaluate(() => document.querySelectorAll('h1').length === 1 && !!document.querySelector('a[href="/chu-de/"]')));
    rec(V, '404: robots noindex', await page.evaluate(() => { const m = document.querySelector('meta[name=robots]'); return !!m && /noindex/.test(m.content); }));
    await page.close();
  } catch (e) {
    rec(V, 'RUNNER EXCEPTION', false, String(e).slice(0, 300));
  }
  rec(V, 'no console/page errors across tested pages', errs.length === 0, errs.slice(0, 4).join(' || '));
  await ctx.close();

  // ---- prefers-color-scheme on first visit + reduced motion
  const dctx = await newCtx(browser, vp, { colorScheme: 'dark' });
  const dp = await dctx.newPage(); await dp.goto(BASE + '/', { waitUntil: 'load' });
  rec(V, 'first visit respects prefers-color-scheme: dark', (await dp.evaluate(() => document.documentElement.getAttribute('data-theme'))) === 'dark');
  await dp.screenshot({ path: path.join(SHOTS, `${V}-home-prefers-dark.png`) });
  await dctx.close();
}

(async () => {
  const browser = await playwright[ENGINE].launch();
  for (const vp of VIEWPORTS) await run(browser, vp);
  // Touch device at desktop width (iPad landscape): a tap must open the dropdown (mouseenter fires right before click)
  {
    const tctx = await newCtx(browser, { name: 'touch-1366', width: 1366, height: 1024, mobile: true });
    const tp = await tctx.newPage(); await tp.goto(BASE + '/', { waitUntil: 'load' });
    const dd = tp.locator('.desktop-nav .dropdown-toggle').first();
    if (await dd.isVisible()) {
      await dd.tap(); await tp.waitForTimeout(200);
      rec('touch-1366', 'tap opens desktop dropdown on touch device', (await dd.getAttribute('aria-expanded')) === 'true');
      await dd.tap(); await tp.waitForTimeout(200);
      rec('touch-1366', 'second tap closes desktop dropdown', (await dd.getAttribute('aria-expanded')) === 'false');
    } else rec('touch-1366', 'desktop nav visible at 1366px', false);
    await tctx.close();
  }
  // WebMCP: script must not throw without navigator.modelContext, and must register a tool when a mock exists
  const ctx = await newCtx(browser, VIEWPORTS[2]);
  await ctx.addInitScript(() => { window.__tools = []; Object.defineProperty(navigator, 'modelContext', { value: { registerTool: (t) => { window.__tools.push(t && t.name); }, provideContext: (c) => { (c && c.tools || []).forEach((t) => window.__tools.push(t.name)); } }, configurable: true }); });
  const errs = [];
  const p = await open(ctx, '/', errs); await p.waitForTimeout(500);
  const tools = await p.evaluate(() => window.__tools);
  rec('desktop-1440', 'WebMCP: registers ask_site tool when navigator.modelContext exists', tools.includes('ask_site'), JSON.stringify(tools));
  rec('desktop-1440', 'WebMCP: no errors with mock modelContext', errs.length === 0, errs.join(' || '));
  await ctx.close();
  await browser.close();
  const sum = { PASS: results.filter((r) => r.result === 'PASS').length, FAIL: results.filter((r) => r.result === 'FAIL').length };
  fs.writeFileSync(OUT, JSON.stringify({ base: BASE, engine: ENGINE, summary: sum, results }, null, 1));
  console.log(JSON.stringify(sum));
  for (const r of results.filter((x) => x.result === 'FAIL')) console.log('FAIL', r.viewport, '|', r.test, '|', r.detail);
})();
