const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const errs=[]; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + __dirname + '/storyboard.html'); await p.evaluate(() => document.fonts.ready);
  for (let i = 0; i < 8; i++) { await p.evaluate(i => window.frame(i), i); await p.waitForTimeout(100); await p.screenshot({ path: `${__dirname}/sb_${i + 1}.jpg`, type: 'jpeg', quality: 80 }); }
  console.log('errors', errs.length ? errs.slice(0,3) : 'none'); await b.close(); })();
