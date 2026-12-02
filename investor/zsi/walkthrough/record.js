// Drive the live calculator along build/timeline.json and capture every frame deterministically.
//   node record.js video 1,2,3,4          -> build/ch_1.mp4 ... (chapters in one browser session, state carries over)
//   node record.js stills 1,2 [per=6]     -> build/stills/ch1_012.0.jpg ... (a still every `per` seconds)
// Only inputs inside this browser session are changed; nothing is submitted or saved to the site
// (the calculator itself keeps edits in this throwaway browser profile's localStorage).
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path'); const { spawn } = require('child_process');
const URL = 'https://moosa-proposal-calculator.vercel.app/';
const BUILD = path.join(__dirname, 'build');
const TL = JSON.parse(fs.readFileSync(path.join(BUILD, 'timeline.json')));
const FPS = TL.fps;
const QR = fs.readFileSync(path.join(__dirname, '..', 'caps', 'qr_calculator.svg'), 'utf8').replace(/<\?xml[^>]*>/, '');

// ------------------------------------------------------------------ in-page driver ---
const DRIVER = (QR_SVG) => {
  const W = 1920, H = 1080;
  const ease = k => k <= 0 ? 0 : k >= 1 ? 1 : (k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2);
  const css = `
  #wt-scene{position:fixed;left:0;top:0;width:${W}px;height:${H}px;pointer-events:none;z-index:2147483000;transform-origin:0 0}
  #wt-ui{position:fixed;left:0;top:0;width:${W}px;height:${H}px;pointer-events:none;z-index:2147483600;font-family:'Public Sans',system-ui,sans-serif}
  .wt-hl{position:absolute;border:3px solid #E2B13C;border-radius:10px;box-shadow:0 0 0 5px rgba(226,177,60,.22),0 6px 26px rgba(168,130,42,.28);box-sizing:border-box}
  #wt-cur{position:absolute;width:30px;height:30px;margin:-3px 0 0 -4px;filter:drop-shadow(0 2px 3px rgba(0,0,0,.35))}
  #wt-ring{position:absolute;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;border:3px solid #E2B13C;opacity:0}
  #wt-cap{position:absolute;left:50%;bottom:38px;transform:translateX(-50%);max-width:1480px;padding:10px 24px;border-radius:14px;
    background:rgba(11,22,40,.84);color:#fff;font-weight:600;font-size:34px;line-height:1.28;text-align:center;letter-spacing:.005em;
    box-shadow:0 8px 30px rgba(0,0,0,.25);white-space:nowrap}
  #wt-cap:empty{display:none}
  #wt-lt{position:absolute;left:72px;bottom:150px;display:flex;align-items:stretch;background:rgba(11,22,40,.94);border-radius:12px;overflow:hidden;
    box-shadow:0 10px 34px rgba(0,0,0,.3);opacity:0}
  #wt-lt .bar{width:8px;background:#E2B13C}
  #wt-lt .in{padding:16px 30px 18px 22px}
  #wt-lt .k{font:600 17px 'Roboto Mono',monospace;letter-spacing:.18em;color:#E2B13C;text-transform:uppercase}
  #wt-lt .t{font:800 40px 'Archivo',sans-serif;color:#fff;margin-top:4px}
  #wt-end{position:absolute;inset:0;background:rgba(9,18,34,.9);opacity:0;display:flex;align-items:center;justify-content:center}
  #wt-end .card{display:flex;gap:70px;align-items:center;background:#0E1B30;border:1px solid rgba(226,177,60,.35);border-radius:28px;padding:56px 70px;
    box-shadow:0 30px 80px rgba(0,0,0,.45)}
  #wt-end .qr{width:330px;height:330px;background:#fff;border-radius:18px;padding:18px;box-sizing:border-box}
  #wt-end .qr svg{width:100%;height:100%}
  #wt-end .k{font:600 20px 'Roboto Mono',monospace;letter-spacing:.2em;color:#E2B13C;text-transform:uppercase}
  #wt-end h2{font:800 64px/1.05 'Archivo',sans-serif;color:#fff;margin:14px 0 18px}
  #wt-end .u{font:600 32px 'Roboto Mono',monospace;color:#F3D98B}
  #wt-end .s{font:500 25px 'Public Sans',sans-serif;color:#C9D3E3;margin-top:22px;max-width:760px;line-height:1.4}
  #wt-end .f{font:400 18px 'Public Sans',sans-serif;color:#8A97AD;margin-top:26px;max-width:760px;line-height:1.45}`;
  const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  const scene = document.createElement('div'); scene.id = 'wt-scene';
  scene.innerHTML = `<div id="wt-hls"></div><div id="wt-ring"></div><svg id="wt-cur" viewBox="0 0 24 24"><path d="M4 2.5l15.5 9.2-6.6 1.5 3.8 7.3-3 1.5-3.8-7.3-5 4.6z" fill="#fff" stroke="#111" stroke-width="1.4" stroke-linejoin="round"/></svg>`;
  const ui = document.createElement('div'); ui.id = 'wt-ui';
  ui.innerHTML = `<div id="wt-lt"><div class="bar"></div><div class="in"><div class="k"></div><div class="t"></div></div></div><div id="wt-cap"></div>
    <div id="wt-end"><div class="card"><div class="qr">${QR_SVG}</div><div><div class="k">ZSI.Ai · Live proposal calculator</div>
    <h2>Test the numbers<br>yourself</h2><div class="u">moosa-proposal-calculator.vercel.app</div>
    <div class="s">Open it, change any assumption, and every figure updates. Reset to proposal brings the defaults back.</div>
    <div class="f">Five-year projections from the calculator's default proposal assumptions, read from the live page. Not a guarantee of future results. The combined bottom line is a best case.</div></div></div></div>`;
  document.body.appendChild(scene); document.body.appendChild(ui);
  const cur = document.getElementById('wt-cur'), ring = document.getElementById('wt-ring'), hlsEl = document.getElementById('wt-hls');

  const S = { t: 0, cam: { s: 1, cx: W / 2, cy: H / 2 }, camA: null, cur: { x: 1500, y: 760 }, curA: null, ringT: -9,
              hls: [], scr: [], acts: [], endT: null, lastCap: null };
  const frameEl = f => document.querySelector(`iframe[src*="${f}/"]`);
  const docOf = f => f === 'top' ? document : (frameEl(f) && frameEl(f).contentDocument);
  function q(root, sel) {
    if (!root) return null;
    const m = sel.match(/^(.*?)>>(\d+)(.*)$/);
    const head = m ? m[1] : sel, idx = m ? +m[2] : 0, rest = m ? m[3].trim() : '';
    const [cssSel, txt] = head.split('@@');
    let els = [...root.querySelectorAll(cssSel.trim())];
    if (txt) els = els.filter(e => e.textContent.includes(txt.trim()));
    const e = els[idx]; if (!e) return null;
    return rest ? q(e, rest) : e;
  }
  const el = (f, sel) => q(docOf(f), sel);
  const inv = r => { const c = S.cam, s = c.s, tx = W / 2 - s * c.cx, ty = H / 2 - s * c.cy;
    return { x: (r.x - tx) / s, y: (r.y - ty) / s, w: r.width / s, h: r.height / s }; };
  function prect(f, e) {                      // element rect in page space (camera removed)
    if (!e) return null;
    const r = e.getBoundingClientRect();
    if (f === 'top') return inv(r);
    const fe = frameEl(f); if (!fe || fe.offsetParent === null) return null;
    const fr = inv(fe.getBoundingClientRect());
    return { x: fr.x + r.x, y: fr.y + r.y, w: r.width, h: r.height };
  }
  const rectOf = (f, sel) => { const r = prect(f, el(f, sel)); return r && r.w > 0 ? r : null; };
  function scroller(f) {
    if (f === 'top') return document.querySelector('#view-overview');
    const d = docOf(f); if (!d) return null;
    return f === 'saas' ? d.querySelector('main') : d.scrollingElement;
  }
  function camFor(r, maxs, pad) {
    let s = Math.max(1, Math.min(W / (r.w + 2 * pad), H / (r.h + 2 * pad), maxs));
    // aim the target a little above centre (clear of the captions); may overshoot the page bottom by 150px of screen
    let cx = r.x + r.w / 2, cy = r.y + r.h / 2 + 70 / s;
    cx = Math.min(Math.max(cx, W / 2 / s), W - W / 2 / s); cy = Math.min(Math.max(cy, H / 2 / s), H - H / 2 / s + 150 / s);
    return { s, cx, cy };
  }
  function pointOf(f, sel) {
    const r = rectOf(f, sel); if (!r) return null;
    // the arrow tip rests just under/after the target so it never covers the number being read
    if (r.w > 420) return { x: r.x + Math.min(r.w * 0.3, 280), y: r.y + r.h - 3 };
    return { x: r.x + r.w * 0.82, y: r.y + r.h * 0.8 };
  }
  function applyCam() {
    const c = S.cam, s = c.s, tx = W / 2 - s * c.cx, ty = H / 2 - s * c.cy;
    const tf = `translate(${tx}px,${ty}px) scale(${s})`;
    const hd = document.querySelector('body > header'), mn = document.querySelector('body > main');
    hd.style.transformOrigin = '0 0'; hd.style.transform = tf;
    mn.style.transformOrigin = `0 -${mn.offsetTop}px`; mn.style.transform = tf;
    scene.style.transform = tf;
  }
  function setVal(e, v) {
    const set = Object.getOwnPropertyDescriptor(e.ownerDocument.defaultView.HTMLInputElement.prototype, 'value').set;
    set.call(e, v); e.dispatchEvent(new e.ownerDocument.defaultView.Event('input', { bubbles: true }));
  }

  function start(ev) {
    const t0 = ev.t;
    if (ev.kind === 'move' || ev.kind === 'click' || ev.kind === 'type') {
      S.curA = { t0, dur: ev.kind === 'move' ? ev.dur : 0.7, from: { ...S.cur }, f: ev.f, sel: ev.sel };
    }
    if (ev.kind === 'click') S.acts.push({ at: t0 + 0.75, run: () => { const e = el(ev.f, ev.sel); S.ringT = S.t;
      if (e) { e.click(); if (ev.sel.startsWith('#tab-')) return { waitTab: ev.sel.slice(5) }; } } });
    if (ev.kind === 'type') {
      S.acts.push({ at: t0 + 0.75, run: () => { const e = el(ev.f, ev.sel); S.ringT = S.t; e.focus(); e.select(); } });
      [...ev.value].forEach((ch, i) => S.acts.push({ at: t0 + 1.0 + i * 0.14, run: () => setVal(el(ev.f, ev.sel), ev.value.slice(0, i + 1)) }));
      S.acts.push({ at: t0 + 1.0 + ev.value.length * 0.14 + 0.5, run: () => { const e = el(ev.f, ev.sel);
        e.dispatchEvent(new e.ownerDocument.defaultView.Event('change', { bubbles: true })); e.blur(); } });
    }
    if (ev.kind === 'hl') {
      S.hls.forEach(h => { if (h.dead == null) h.dead = t0; });
      if (ev.sels.length) S.hls.push({ f: ev.f, sels: ev.sels, born: t0, dead: null, nodes: [] });
    }
    if (ev.kind === 'zoom') {
      S.camA = { t0, dur: ev.dur, from: { ...S.cam }, f: ev.f, sel: ev.sel, maxs: ev.maxs, pad: ev.pad };
    }
    if (ev.kind === 'scroll') {
      const sc = scroller(ev.f); if (!sc) return;
      let y1 = ev.y;
      if (ev.sel) {
        const e = el(ev.f, ev.sel); const r = prect(ev.f, e);
        const sr = ev.f === 'top' ? prect('top', sc) : (ev.f === 'saas' ? sc.getBoundingClientRect() : { y: 0 });
        y1 = (ev.f === 'top' ? r.y - sr.y : e.getBoundingClientRect().y - sr.y) + sc.scrollTop - ev.off;
      }
      y1 = Math.max(0, Math.min(y1, sc.scrollHeight - sc.clientHeight));
      S.scr.push({ sc, t0, dur: ev.dur, y0: sc.scrollTop, y1 });
    }
    if (ev.kind === 'endcard') S.endT = t0;
  }

  window.__wt = {
    el, rectOf,
    setCursor(x, y) { S.cur = { x, y }; },
    setCursorTo(f, sel) { const p = pointOf(f, sel); if (p) S.cur = p; },
    reset() { S.hls = []; S.camA = null; S.curA = null; S.cam = { s: 1, cx: W / 2, cy: H / 2 }; S.scr = []; S.acts = []; S.endT = null; },
    frame(t, evs, cap, lt) {
      S.t = t; let out = {};
      for (const ev of evs) start(ev);
      S.acts.sort((a, b) => a.at - b.at);
      while (S.acts.length && S.acts[0].at <= t + 1e-6) { const r = S.acts.shift().run(); if (r) out = { ...out, ...r }; }
      for (const s of S.scr) { const k = ease((t - s.t0) / s.dur); s.sc.scrollTop = s.y0 + (s.y1 - s.y0) * k; }
      S.scr = S.scr.filter(s => t - s.t0 <= s.dur + 0.05);
      if (S.camA) { const a = S.camA, k = ease((t - a.t0) / a.dur);
        let to = { s: 1, cx: W / 2, cy: H / 2 };
        if (a.sel) { const r = rectOf(a.f, a.sel); if (r) to = camFor(r, a.maxs, a.pad); }
        S.cam = { s: a.from.s + (to.s - a.from.s) * k, cx: a.from.cx + (to.cx - a.from.cx) * k, cy: a.from.cy + (to.cy - a.from.cy) * k };
        if (k >= 1 && !a.sel) S.camA = null; }
      applyCam();
      if (S.curA) { const a = S.curA, k = ease((t - a.t0) / a.dur), p = pointOf(a.f, a.sel);
        if (p) { const arc = Math.sin(Math.PI * Math.min(1, Math.max(0, (t - a.t0) / a.dur))) * 18;
          S.cur = { x: a.from.x + (p.x - a.from.x) * k, y: a.from.y + (p.y - a.from.y) * k - arc }; } }
      cur.style.left = S.cur.x + 'px'; cur.style.top = S.cur.y + 'px';
      const rk = (t - S.ringT) / 0.45; ring.style.left = S.cur.x + 'px'; ring.style.top = S.cur.y + 'px';
      ring.style.opacity = rk >= 0 && rk < 1 ? (1 - rk) : 0; ring.style.transform = `scale(${0.5 + rk})`;
      // highlights follow their elements live
      S.hls = S.hls.filter(h => h.dead == null || t - h.dead < 0.3);
      const want = [];
      for (const h of S.hls) {
        const a = h.dead == null ? Math.min(1, (t - h.born) / 0.3) : Math.max(0, 1 - (t - h.dead) / 0.25);
        const grow = h.dead == null ? 1 + 0.05 * (1 - ease(Math.min(1, (t - h.born) / 0.35))) : 1;
        for (const s of h.sels) { const r = rectOf(h.f, s); if (r) want.push({ r, a, grow }); }
      }
      while (hlsEl.children.length < want.length) { const d = document.createElement('div'); d.className = 'wt-hl'; hlsEl.appendChild(d); }
      [...hlsEl.children].forEach((d, i) => { const w = want[i]; if (!w) { d.style.display = 'none'; return; }
        const p = 7, cx = w.r.x + w.r.w / 2, cy = w.r.y + w.r.h / 2, ww = (w.r.w + 2 * p) * w.grow, hh = (w.r.h + 2 * p) * w.grow;
        Object.assign(d.style, { display: 'block', left: (cx - ww / 2) + 'px', top: (cy - hh / 2) + 'px', width: ww + 'px', height: hh + 'px', opacity: w.a }); });
      // captions, lower third, end card (not scaled by the camera)
      if (cap !== S.lastCap) { document.getElementById('wt-cap').textContent = cap || ''; S.lastCap = cap; }
      const ltEl = document.getElementById('wt-lt');
      if (lt) { ltEl.querySelector('.k').textContent = lt.k; ltEl.querySelector('.t').textContent = lt.t;
        ltEl.style.opacity = lt.a; ltEl.style.transform = `translateX(${(1 - lt.a) * -40}px)`; } else ltEl.style.opacity = 0;
      document.getElementById('wt-end').style.opacity = S.endT == null ? 0 : Math.min(1, (t - S.endT) / 0.9);
      return out;
    },
  };
};

// ------------------------------------------------------------------ node side ---
const TABS = { top: 'overview', saas: 'saas', goldenmark: 'goldenmark', zsipay: 'zsipay', misc: 'misc' };

async function waitFrame(p, name) {
  if (name === 'overview') { await p.waitForTimeout(700); return; }
  for (let i = 0; i < 200; i++) {
    const ok = await p.evaluate(n => { const f = document.querySelector(`iframe[src*="${n}/"]`);
      const d = f && f.contentDocument; return !!(d && d.readyState === 'complete' && d.querySelector('#kpis .kpi') && d.fonts && d.fonts.status === 'loaded'); }, name);
    if (ok) break; await p.waitForTimeout(100);
  }
  await p.waitForTimeout(900);
}

async function checkLive(b) {          // the page must still show the numbers the voice was made from
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  for (const [f, vals] of Object.entries(TL.check)) {
    await p.goto(f === 'top' ? URL : `${URL}${f}/index.html`, { waitUntil: 'networkidle' }); await p.waitForTimeout(800);
    for (const [sel, want] of Object.entries(vals)) {
      const got = await p.evaluate(sel => { const [a, b] = sel.split('>>'); const [n, rest] = b.split(' ');
        const e = document.querySelectorAll(a)[+n].querySelector(rest); return e.innerText.trim(); }, sel);
      if (got !== want) throw new Error(`live page changed: ${f} ${sel} shows ${got}, voice says ${want}. Re-run scrape + voice.`);
    }
  }
  await p.close(); console.log('live numbers match numbers.json (captured', TL.numbers_captured_at + ')');
}

function captionAt(c, t) { for (const cp of c.captions) if (t >= cp.s - 0.05 && t < cp.e) return cp.text; return ''; }
function lowerThird(c, t) {
  if (c.ch === 1) return null;
  const a = Math.min(1, Math.max(0, (t - 0.4) / 0.5)) * Math.min(1, Math.max(0, (6.0 - t) / 0.5));
  return a > 0 ? { k: `Chapter ${c.ch} of ${TL.chapters.length}`, t: c.title, a } : null;
}

async function setup(p, c) {
  const s = c.setup;
  await p.evaluate(() => __wt.reset());
  await p.evaluate(n => document.querySelector('#tab-' + n).click(), s.tab); await waitFrame(p, s.tab);
  for (const [f, y] of Object.entries(s.scroll || {})) await p.evaluate(([f, y]) => {
    const sc = f === 'top' ? document.querySelector('#view-overview') : null; if (sc) sc.scrollTop = y; }, [f, y]);
  if (Array.isArray(s.cursor) && typeof s.cursor[0] === 'number') await p.evaluate(([x, y]) => __wt.setCursor(x, y), s.cursor);
  await p.evaluate(() => __wt.frame(0, [], '', null));
}

(async () => {
  const [mode, chs, per] = process.argv.slice(2);
  const list = chs.split(',').map(Number);
  const b = await chromium.launch();
  await checkLive(b);
  const ctx = await b.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage();
  await p.goto(URL, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(1000);
  await p.evaluate(DRIVER, QR);
  if (mode === 'stills') fs.mkdirSync(path.join(BUILD, 'stills'), { recursive: true });
  let firstInRun = true;
  for (const chN of list) {
    const c = TL.chapters.find(x => x.ch === chN);
    if (firstInRun) await setup(p, c); else await p.evaluate(() => __wt.reset && 0);
    firstInRun = false;
    const n = Math.round(c.dur * FPS);
    let ff = null;
    if (mode === 'video') {
      ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-', '-c:v', 'libx264',
        '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', String(FPS), path.join(BUILD, `ch_${chN}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] });
    }
    const stillEvery = +(per || 6);
    let ei = 0; const evs = c.events; const t0 = Date.now();
    for (let i = 0; i < n; i++) {
      const t = i / FPS; const now = [];
      while (ei < evs.length && evs[ei].t <= t + 1e-6) now.push(evs[ei++]);
      const res = await p.evaluate(([t, now, cap, lt]) => __wt.frame(t, now, cap, lt), [t, now, captionAt(c, t), lowerThird(c, t)]);
      if (res.waitTab) await waitFrame(p, res.waitTab);
      if (mode === 'video') {
        const buf = await p.screenshot({ type: 'jpeg', quality: 92 });
        if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      } else if (i % Math.round(stillEvery * FPS) === Math.round(stillEvery * FPS / 2)) {
        await p.screenshot({ path: path.join(BUILD, 'stills', `ch${chN}_${t.toFixed(1).padStart(6, '0')}.jpg`), type: 'jpeg', quality: 80 });
      }
      if (i % 900 === 0) console.log(`ch ${chN} frame ${i}/${n} (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
    }
    if (ff) { ff.stdin.end(); await new Promise(r => ff.on('close', r)); }
    console.log(`ch ${chN} done: ${n} frames`);
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
