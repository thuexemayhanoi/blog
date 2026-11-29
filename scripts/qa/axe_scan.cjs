const fs = require('fs');
const { chromium } = require('playwright');
const BASE = 'http://127.0.0.1:4100';
const axeSrc = fs.readFileSync(process.argv[2], 'utf8');
const urls = fs.readFileSync(process.argv[3], 'utf8').split('\n').filter(Boolean);
(async () => {
  const browser = await chromium.launch();
  const agg = {}; let runs = 0;
  const add = (v, url, cfg) => { const k = v.id; agg[k] = agg[k] || { id: k, impact: v.impact, help: v.help, tags: v.tags.filter((t) => /wcag|best/.test(t)).join(','), pages: new Set(), nodes: 0, cfgs: new Set(), examples: [] }; agg[k].pages.add(url); agg[k].nodes += v.nodes.length; agg[k].cfgs.add(cfg); if (agg[k].examples.length < 5) agg[k].examples.push({ url, cfg, target: v.nodes[0].target.join(' '), html: v.nodes[0].html.slice(0, 160), summary: (v.nodes[0].failureSummary || '').slice(0, 220) }); };
  for (const theme of ['light', 'dark']) for (const [w, h] of [[390, 844], [1440, 900]]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h } });
    await ctx.addInitScript((t) => { try { localStorage.setItem('nguyentu-theme', t); } catch (e) {} }, theme);
    await ctx.route('**/*', (r) => (r.request().url().startsWith(BASE) ? r.continue() : r.abort()));
    const page = await ctx.newPage();
    const cfg = `${theme}-${w}`;
    const list = (theme === 'dark' && w === 1440) || (theme === 'light' && w === 390) ? urls : urls.slice(0, 45);
    for (const url of list) {
      try {
        await page.goto(BASE + encodeURI(url), { waitUntil: 'load', timeout: 30000 });
        await page.addScriptTag({ content: axeSrc });
        const res = await page.evaluate(async () => await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] } }));
        runs++;
        for (const v of res.violations) add(v, url, cfg);
      } catch (e) { console.log('ERR', url, String(e).slice(0, 100)); }
    }
    // component states on the homepage
    for (const state of ['mobile-menu', 'assistant']) {
      try {
        await page.goto(BASE + '/', { waitUntil: 'load' });
        if (state === 'mobile-menu') { const b = page.locator('[data-mobile-menu-open]').first(); if (!(await b.isVisible())) continue; await b.click(); }
        else await page.locator('#assistant-toggle').click();
        await page.waitForTimeout(700);
        await page.addScriptTag({ content: axeSrc });
        const res = await page.evaluate(async () => await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] } }));
        runs++;
        for (const v of res.violations) add(v, '/ [' + state + ' open]', cfg);
      } catch (e) { console.log('ERR state', state, String(e).slice(0, 100)); }
    }
    await ctx.close();
  }
  await browser.close();
  const out = Object.values(agg).map((a) => ({ ...a, pages: a.pages.size, cfgs: Array.from(a.cfgs) })).sort((a, b) => b.pages - a.pages);
  fs.writeFileSync(process.argv[4], JSON.stringify({ runs, urls: urls.length, violations: out }, null, 1));
  console.log('runs', runs, 'rules violated', out.length);
  for (const a of out) console.log(`${a.impact.padEnd(9)} ${a.id.padEnd(32)} pages=${a.pages} nodes=${a.nodes} cfgs=${a.cfgs.join('/')} | ${a.help}`);
})();
