// node scrape.js [out.json]  ->  every number the narration uses, read from the live calculator (defaults + what-if demos)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const URL = 'https://moosa-proposal-calculator.vercel.app/';
const OUT = process.argv[2] || path.join(__dirname, 'numbers.json');

// grab KPIs, tables, inputs and a few text blocks from one document
const GRAB = () => {
  const T = e => (e ? e.innerText.trim().replace(/ /g, ' ') : null);
  const out = { kpi: {}, tables: {}, inputs: {}, text: {} };
  document.querySelectorAll('#kpis .kpi').forEach(k => {
    out.kpi[T(k.querySelector('.k'))] = { v: T(k.querySelector('.v')), s: T(k.querySelector('.s')) };
  });
  document.querySelectorAll('#biz .bcard').forEach(c => {
    const o = {}; c.querySelectorAll('.bstats > div').forEach(d => { o[T(d.querySelector('.k'))] = T(d.querySelector('.v')); });
    out.biz = out.biz || {}; out.biz[T(c.querySelector('h3'))] = o;
  });
  document.querySelectorAll('table').forEach((t, ti) => {
    const id = t.id || ('t' + ti); const rows = {}; let prev = '';
    t.querySelectorAll('tr').forEach(tr => {
      const cells = [...tr.children].map(c => T(c));
      if (cells.length > 1 && cells[0]) {
        let key = cells[0].split('\n')[0];
        if (key in rows) key += ' | ' + prev;  // repeated labels (e.g. "Share of combined revenue") keyed by the row above
        rows[key] = cells.slice(1); prev = cells[0].split('\n')[0];
      }
    });
    out.tables[id] = rows;
  });
  document.querySelectorAll('input').forEach(i => { if (i.id) out.inputs[i.id] = i.type === 'checkbox' ? i.checked : i.value; });
  for (const sel of ['#micr', '#der-rest', '#der-ecom', '.fee-per', '#feeLine', '#notes', '.notes', '.check .unit'])
    { const e = document.querySelector(sel); if (e) out.text[sel] = T(e); }
  const svg = document.querySelector('svg'); if (svg) out.text.chart = [...svg.querySelectorAll('text')].map(x => x.textContent.trim());
  return out;
};

async function setInput(p, id, value) {
  await p.evaluate(([id, value]) => {
    const e = document.getElementById(id); e.focus(); e.value = String(value);
    e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true })); e.blur();
  }, [id, value]);
  await p.waitForTimeout(500);
}

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1920, height: 1080 } });
  const p = await ctx.newPage();
  const N = { captured_at: new Date().toISOString(), url: URL };
  await p.goto(URL, { waitUntil: 'networkidle' }); await p.waitForTimeout(1500);
  N.ov = await p.evaluate(GRAB);
  N.ov.text.notes = await p.evaluate(() => document.querySelector('.notes') ? document.querySelector('.notes').innerText : '');
  const calcs = ['saas', 'goldenmark', 'zsipay', 'misc'];
  for (const c of calcs) {
    await p.goto(URL + c + '/index.html', { waitUntil: 'networkidle' }); await p.waitForTimeout(800);
    N[c] = await p.evaluate(GRAB);
  }
  // what-if demos (fresh state each, then confirm "Reset to proposal" restores the defaults)
  N.demo = {};
  const demo = async (c, name, fn) => {
    const q = await (await b.newContext({ viewport: { width: 1920, height: 1080 } })).newPage();
    await q.goto(URL + c + '/index.html', { waitUntil: 'networkidle' }); await q.waitForTimeout(800);
    await fn(q); N.demo[name] = await q.evaluate(GRAB);
    await q.click('#resetBtn'); await q.waitForTimeout(500);
    const back = await q.evaluate(GRAB);
    if (JSON.stringify(back.kpi) !== JSON.stringify(N[c].kpi)) throw new Error('reset did not restore ' + c);
    await q.context().close();
  };
  await demo('saas', 'saas_price100', async q => setInput(q, 'in-price', 100));
  await demo('saas', 'saas_conservative', async q => { await q.click('#scen-conservative'); await q.waitForTimeout(500); });
  await demo('saas', 'saas_growth', async q => { await q.click('#scen-growth'); await q.waitForTimeout(500); });
  await demo('goldenmark', 'gm_y5cust10000', async q => setInput(q, 'in-cust-4', 10000));
  await demo('zsipay', 'zsi_fee05', async q => setInput(q, 'rate', 0.5));
  fs.writeFileSync(OUT, JSON.stringify(N, null, 1));
  console.log('captured', N.captured_at, 'ov kpis', Object.keys(N.ov.kpi).length,
    'demos', Object.entries(N.demo).map(([k, v]) => k + ':' + Object.values(v.kpi)[0].v).join(' '));
  await b.close();
})();
