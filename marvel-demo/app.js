/* Marvel Contracting – Operations Hub (interactive demo). Vanilla JS, no backend: state lives in localStorage. */
(function () {
  const KEY = 'marvelDemo_v1';
  const clone = (o) => JSON.parse(JSON.stringify(o));
  let S;
  try { S = JSON.parse(localStorage.getItem(KEY)); } catch (e) { S = null; }
  if (!S || S.seedDate !== DEMO_SEED.today) { S = clone(DEMO_SEED); S.seedDate = DEMO_SEED.today; S.role = 'owner'; S.notifsRead = false; }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { toast('⚠️ Browser storage is full. Try "Reset demo".'); } };

  // UI-only state
  const UI = { jobsMode: 'board', jobFilter: 'All', jobSearch: '', weekOffset: 0, conv: 'M1', convFilter: 'All', crewFilter: 'All', crewSearch: '', folder: null, finTab: 'invoices', phoneWorker: null, phoneTab: 'today', translate: true, tsFilter: 'Pending' };

  // ---------- helpers ----------
  const $ = (s, r = document) => r.querySelector(s);
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const money = (n) => '$' + Math.round(n || 0).toLocaleString('en-US');
  const moneyK = (n) => n >= 1000 ? '$' + (n / 1000).toFixed(n >= 100000 ? 0 : 1) + 'k' : money(n);
  const fmt = (iso) => iso ? new Date(iso + 'T12:00:00').toLocaleDateString('en-US', { month: 'short', day: 'numeric' }) : '—';
  const todayISO = () => S.today;
  const addDays = (iso, n) => { const x = new Date(iso + 'T12:00:00'); x.setDate(x.getDate() + n); return x.toISOString().slice(0, 10); };
  const initials = (n) => n.split(/\s+/).map((p) => p[0]).filter(Boolean).slice(0, 2).join('').toUpperCase();
  const nowTime = () => new Date().toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' });
  const cust = (id) => S.customers.find((c) => c.id === id) || { name: '—' };
  const crew = (id) => S.crews.find((c) => c.id === id);
  const worker = (id) => S.workers.find((w) => w.id === id);
  const job = (id) => S.jobs.find((j) => j.id === id);
  const crewName = (id) => (crew(id) ? crew(id).name : 'Unassigned');
  const isField = () => S.role === 'field';
  const isOwner = () => S.role === 'owner';

  const STATUSES = ['Lead', 'Estimate Sent', 'Scheduled', 'In Progress', 'Inspection', 'Completed', 'Invoiced'];
  const statusColor = { Lead: '', 'Estimate Sent': 'purple', Scheduled: 'blue', 'In Progress': 'amber', Inspection: 'teal', Completed: 'green', Invoiced: 'green', Paid: 'green', Sent: 'blue', Overdue: 'red', 'Partially paid': 'amber', Draft: '', Approved: 'green', Declined: 'red', Valid: 'green', 'Expiring soon': 'amber', Expired: 'red', Pending: 'amber', 'Clocked in': 'blue', 'On site': 'green', Traveling: 'amber', 'Off today': '' };
  const chip = (s) => `<span class="chip ${statusColor[s] || ''}">${esc(s)}</span>`;
  const appBadge = (key, lg) => {
    const k = key.toLowerCase().replace(/[^a-z]/g, '').replace('wecom', '').replace('business', '');
    const map = { dropbox: 'D', quickbooks: 'Q', whatsapp: 'W', wechat: '微', lark: 'L', trellis: 'T' };
    return `<span class="app-badge ${lg ? 'lg' : ''} ab-${k}" title="${esc(key)}">${map[k] || '?'}</span>`;
  };
  const progress = (p) => `<div class="progress"><i style="width:${p}%"></i></div>`;
  const photoHTML = (p) => p.img
    ? `<div style="position:relative"><img class="photo" src="${p.img}" alt="${esc(p.label)}"><div class="small faint">${esc(p.label)}</div></div>`
    : `<div class="ph" style="background:${p.color}">${esc(p.label)}<small>${esc(p.by)} · ${fmt(p.date)}</small></div>`;

  function toast(msg, ms = 2800) {
    const t = document.createElement('div');
    t.className = 'toast'; t.innerHTML = msg;
    $('#toastRoot').appendChild(t);
    setTimeout(() => { t.style.opacity = '0'; t.style.transition = '.3s'; setTimeout(() => t.remove(), 300); }, ms);
  }
  function syncToast(app, msg) {
    toast(`<span class="spin"></span> Syncing with ${app}…`, 1100);
    setTimeout(() => toast('✅ ' + msg), 1150);
  }

  // ---------- derived ----------
  const invRemaining = (i) => i.status === 'Paid' ? 0 : i.amount - (i.paid || 0);
  const unpaidTotal = () => S.invoices.reduce((a, i) => a + invRemaining(i), 0);
  const overdue = () => S.invoices.filter((i) => i.status === 'Overdue');
  const unreadCount = () => S.conversations.reduce((a, c) => a + (c.unread || 0), 0);
  const activeJobs = () => S.jobs.filter((j) => ['Scheduled', 'In Progress', 'Inspection'].includes(j.status));
  const onSite = () => S.workers.filter((w) => w.status === 'On site').length;
  const pendingTS = () => S.timesheets.filter((t) => t.status === 'Pending');

  function alerts() {
    const a = [];
    overdue().forEach((i) => a.push({ lvl: 'red', icon: '💵', t: `${i.id} overdue · ${money(invRemaining(i))}`, s: `${cust(i.customer).name}, due ${fmt(i.due)}`, go: () => { UI.finTab = 'invoices'; go('finance'); } }));
    S.compliance.filter((c) => c.status !== 'Valid').forEach((c) => a.push({ lvl: c.status === 'Expired' ? 'red' : 'amber', icon: '🛡️', t: `${c.item}`, s: `${c.status} · ${fmt(c.expires)}`, go: () => go('compliance') }));
    S.conversations.filter((c) => c.unread).forEach((c) => a.push({ lvl: 'blue', icon: '💬', t: `New ${c.channel} message: ${c.name}`, s: (c.msgs[c.msgs.length - 1].tr || c.msgs[c.msgs.length - 1].text || 'Photo').slice(0, 70), go: () => { UI.conv = c.id; go('messages'); } }));
    if (pendingTS().length) a.push({ lvl: 'amber', icon: '⏱️', t: `${pendingTS().length} timesheets waiting for approval`, s: 'Approve and send to QuickBooks payroll', go: () => go('timesheets') });
    return a;
  }

  // ---------- navigation ----------
  const NAV = [
    { sec: 'Overview' },
    { id: 'dashboard', icon: '▦', label: 'Dashboard' },
    { id: 'jobs', icon: '🏗️', label: 'Jobs & Projects' },
    { id: 'schedule', icon: '📅', label: 'Schedule & Dispatch' },
    { id: 'crew', icon: '👷', label: 'Crew & Staff' },
    { sec: 'Communication' },
    { id: 'messages', icon: '💬', label: 'Unified Inbox', count: unreadCount },
    { id: 'files', icon: '📁', label: 'Files & Photos' },
    { sec: 'Money' },
    { id: 'finance', icon: '💵', label: 'Estimates & Invoices', owner: true },
    { id: 'timesheets', icon: '⏱️', label: 'Timesheets & Payroll', count: () => pendingTS().length },
    { id: 'reports', icon: '📈', label: 'Reports', owner: true },
    { sec: 'Admin' },
    { id: 'compliance', icon: '🛡️', label: 'Compliance & Permits' },
    { id: 'integrations', icon: '🔌', label: 'Connected Apps' },
    { id: 'field', icon: '📱', label: 'Field Worker App' },
    { id: 'settings', icon: '⚙️', label: 'Users & Settings', owner: true },
  ];
  const allowed = (id) => {
    if (isField()) return id === 'field';
    if (S.role === 'office') return !['reports', 'settings'].includes(id);
    return true;
  };
  function renderNav() {
    const cur = currentView();
    let h = ''; let lastSec = '';
    NAV.forEach((n) => {
      if (n.sec) { lastSec = n.sec; return; }
      if (!allowed(n.id)) return;
      if (lastSec) { h += `<div class="nav-sec">${lastSec}</div>`; lastSec = ''; }
      const c = n.count ? n.count() : 0;
      h += `<button class="nav-item ${cur === n.id ? 'active' : ''}" data-action="nav" data-view="${n.id}"><span class="ni">${n.icon}</span>${n.label}${c ? `<span class="count">${c}</span>` : ''}</button>`;
    });
    $('#nav').innerHTML = h;
    const nc = alerts().length;
    $('#notifCount').textContent = S.notifsRead ? '' : nc;
    const on = S.integrations.filter((i) => i.on).length;
    $('.sync-pill').innerHTML = `<span class="dot ${on === S.integrations.length ? 'green' : 'amber'}"></span> ${on} of ${S.integrations.length} apps connected`;
  }
  const currentView = () => { const v = (location.hash.replace('#/', '') || 'dashboard').split('?')[0]; return allowed(v) ? v : (isField() ? 'field' : 'dashboard'); };
  function go(v) { if (location.hash === '#/' + v) render(); else location.hash = '#/' + v; }
  window.addEventListener('hashchange', render);

  function render() {
    const v = currentView();
    renderNav();
    const fn = VIEWS[v] || VIEWS.dashboard;
    $('#view').innerHTML = fn();
    if (AFTER[v]) AFTER[v]();
    $('#sidebar').classList.remove('open');
    $('#roleSelect').value = S.role;
    window.scrollTo(0, 0);
  }
  function rerender() { const y = window.scrollY; const v = currentView(); renderNav(); $('#view').innerHTML = VIEWS[v](); if (AFTER[v]) AFTER[v](); window.scrollTo(0, y); }

  // ---------- views ----------
  const VIEWS = {};
  const AFTER = {};

  VIEWS.dashboard = () => {
    const al = alerts();
    const inprog = S.jobs.filter((j) => j.status === 'In Progress');
    const pipeline = STATUSES.map((s) => ({ s, n: S.jobs.filter((j) => j.status === s).length, v: S.jobs.filter((j) => j.status === s).reduce((a, j) => a + j.value, 0) }));
    const maxRev = Math.max(...S.revenue.map((r) => r.billed));
    const hour = new Date().getHours();
    return `
    <div class="page-head">
      <div><h1>Good ${hour < 12 ? 'morning' : hour < 17 ? 'afternoon' : 'evening'}, Tiffany 👋</h1>
      <p>${new Date(S.today + 'T12:00:00').toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric' })} · Everything from Dropbox, Lark, WeChat, WhatsApp, QuickBooks and Trellis in one place.</p></div>
      <div class="btn-row"><button class="btn" data-action="sync-all">⟳ Sync all apps</button><button class="btn primary" data-action="new-job">+ New job</button></div>
    </div>
    <div class="grid kpis">
      <div class="card kpi" data-action="nav" data-view="jobs"><div class="lbl">Active jobs</div><div class="val">${activeJobs().length}</div><div class="sub">${money(activeJobs().reduce((a, j) => a + j.value, 0))} in contract value</div></div>
      <div class="card kpi" data-action="nav" data-view="crew"><div class="lbl">Field workers on site</div><div class="val">${onSite()}<span class="faint" style="font-size:16px"> / ${S.workers.length}</span></div><div class="sub">GPS-verified clock-ins today</div></div>
      ${isOwner() || S.role === 'office' ? `<div class="card kpi" data-action="nav" data-view="finance"><div class="lbl">Unpaid invoices</div><div class="val">${moneyK(unpaidTotal())}</div><div class="sub ${overdue().length ? 'down' : ''}">${overdue().length} overdue · ${money(overdue().reduce((a, i) => a + invRemaining(i), 0))}</div></div>` : ''}
      <div class="card kpi" data-action="nav" data-view="messages"><div class="lbl">Unread messages</div><div class="val">${unreadCount()}</div><div class="sub">WhatsApp · WeChat · Lark</div></div>
    </div>
    <div class="grid g2" style="margin-top:16px">
      <div class="card">
        <h3>Jobs in progress <button class="btn sm" data-action="nav" data-view="jobs">View all</button></h3>
        <div class="table-wrap"><table>
          <tr><th>Job</th><th>Crew</th><th>Progress</th><th>Due</th><th></th></tr>
          ${inprog.map((j) => `<tr class="click" data-action="open-job" data-id="${j.id}">
            <td><b>${esc(j.title)}</b><div class="small faint">${j.id} · ${esc(cust(j.customer).name)}</div></td>
            <td class="small">${esc(crewName(j.crew))}</td>
            <td style="min-width:110px">${progress(j.progress)}<div class="small faint">${j.progress}%</div></td>
            <td class="small">${fmt(j.end)}</td>
            <td>${j.priority === 'High' ? '<span class="chip red">High</span>' : ''}</td></tr>`).join('')}
        </table></div>
      </div>
      <div class="card">
        <h3>Needs attention <span class="chip red">${al.length}</span></h3>
        ${al.slice(0, 6).map((a, i) => `<div class="alert ${a.lvl}" data-action="alert-go" data-i="${i}"><div>${a.icon}</div><div><b>${esc(a.t)}</b><span>${esc(a.s)}</span></div></div>`).join('') || '<div class="empty">All clear 🎉</div>'}
      </div>
    </div>
    <div class="grid g3" style="margin-top:16px">
      ${isOwner() ? `<div class="card">
        <h3>Billed vs collected <span class="legend"><span><i style="background:var(--brand2)"></i>Billed</span><span><i style="background:#93c5fd"></i>Collected</span></span></h3>
        <div class="bars">${S.revenue.map((r) => `<div class="bar-col"><div style="display:flex;gap:3px;align-items:flex-end;height:100%;width:100%;justify-content:center">
          <div class="bar" style="height:${(r.billed / maxRev) * 100}%" title="Billed ${money(r.billed)}"></div>
          <div class="bar alt" style="height:${(r.collected / maxRev) * 100}%" title="Collected ${money(r.collected)}"></div></div>
          <div class="bar-lbl">${r.m}</div></div>`).join('')}</div>
      </div>` : ''}
      <div class="card">
        <h3>Crews today</h3>
        ${S.crews.map((c) => { const ws = S.workers.filter((w) => w.crew === c.id); const on = ws.filter((w) => w.status === 'On site').length; const j = S.jobs.find((x) => x.crew === c.id && x.status === 'In Progress'); return `<div class="list-row"><span class="dot" style="background:${c.color}"></span><div class="grow"><div class="trunc"><b>${esc(c.name)}</b></div><div class="small faint trunc">${j ? esc(j.title) : 'No active job today'}</div></div><span class="small">${on}/${ws.length}</span></div>`; }).join('')}
      </div>
      <div class="card">
        <h3>Live activity</h3>
        ${S.activity.slice(0, 7).map((a) => `<div class="feed-item"><div>${a.icon}</div><div style="flex:1">${esc(a.text)}</div><div class="when">${esc(a.at)}</div></div>`).join('')}
      </div>
    </div>
    <div class="card" style="margin-top:16px">
      <h3>Sales pipeline</h3>
      <div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(130px,1fr))">
        ${pipeline.map((p) => `<div data-action="filter-jobs" data-status="${p.s}" style="cursor:pointer;padding:10px;border-radius:10px;background:#f8fafc"><div class="small muted">${p.s}</div><div style="font-size:20px;font-weight:700">${p.n}</div><div class="small faint">${isField() ? '' : moneyK(p.v)}</div></div>`).join('')}
      </div>
    </div>`;
  };

  // Jobs
  VIEWS.jobs = () => {
    const q = UI.jobSearch.toLowerCase();
    const list = S.jobs.filter((j) => (UI.jobFilter === 'All' || j.status === UI.jobFilter) && (!q || (j.title + j.id + cust(j.customer).name + j.address).toLowerCase().includes(q)));
    const head = `<div class="page-head"><div><h1>Jobs & Projects</h1><p>${S.jobs.length} jobs · drag cards between columns to update status</p></div>
      <div class="btn-row"><div class="tabs"><button class="tab ${UI.jobsMode === 'board' ? 'active' : ''}" data-action="jobs-mode" data-mode="board">Board</button><button class="tab ${UI.jobsMode === 'list' ? 'active' : ''}" data-action="jobs-mode" data-mode="list">List</button></div>
      <button class="btn" data-action="export-jobs">⬇ Export CSV</button><button class="btn primary" data-action="new-job">+ New job</button></div></div>
      <div class="toolbar"><input class="input" id="jobSearch" placeholder="Search jobs…" value="${esc(UI.jobSearch)}" style="width:240px">
      <select class="select" id="jobFilter"><option>All</option>${STATUSES.map((s) => `<option ${UI.jobFilter === s ? 'selected' : ''}>${s}</option>`).join('')}</select>
      <span class="small faint">${list.length} shown</span></div>`;
    if (UI.jobsMode === 'board') {
      const cols = ['Lead', 'Estimate Sent', 'Scheduled', 'In Progress', 'Inspection', 'Completed'];
      return head + `<div class="kanban">${cols.map((s) => {
        const cards = list.filter((j) => j.status === s || (s === 'Completed' && j.status === 'Invoiced'));
        return `<div class="kcol" data-drop="${s}"><h4><span>${s}</span><span>${cards.length}</span></h4>
        ${cards.map((j) => `<div class="kcard" draggable="true" data-drag="${j.id}" data-action="open-job" data-id="${j.id}">
          <div class="t">${esc(j.title)}</div><div class="small faint">${j.id} · ${esc(cust(j.customer).name)}</div>
          <div style="display:flex;justify-content:space-between;align-items:center;margin-top:8px;gap:6px">
          <span class="small">${isField() ? '' : moneyK(j.value)}</span>${j.status === 'Invoiced' ? chip('Invoiced') : `<span class="small faint">${fmt(j.start)}</span>`}</div>
          ${j.progress > 0 && j.progress < 100 ? `<div style="margin-top:7px">${progress(j.progress)}</div>` : ''}
          <div class="small faint" style="margin-top:6px">${j.crew ? '👷 ' + esc(crewName(j.crew)) : '⚠️ No crew assigned'}</div></div>`).join('')}
        </div>`; }).join('')}</div>`;
    }
    return head + `<div class="card table-wrap"><table>
      <tr><th>Job</th><th>Customer</th><th>Status</th><th>Crew</th><th>Dates</th><th>Progress</th>${isOwner() ? '<th>Value</th><th>Margin</th>' : ''}</tr>
      ${list.map((j) => `<tr class="click" data-action="open-job" data-id="${j.id}">
        <td><b>${esc(j.title)}</b><div class="small faint">${j.id} · ${esc(j.type)}</div></td>
        <td>${esc(cust(j.customer).name)}<div class="small faint">${esc(j.address.split(',')[1] || '')}</div></td>
        <td>${chip(j.status)}</td><td class="small">${esc(crewName(j.crew))}</td>
        <td class="small">${fmt(j.start)} → ${fmt(j.end)}</td>
        <td style="min-width:100px">${progress(j.progress)}</td>
        ${isOwner() ? `<td>${money(j.value)}</td><td class="${(j.value - j.cost) / j.value > 0.35 ? 'up' : ''}">${Math.round((j.value - j.cost) / j.value * 100)}%</td>` : ''}</tr>`).join('') || '<tr><td colspan="8" class="empty">No jobs match.</td></tr>'}
    </table></div>`;
  };
  AFTER.jobs = () => {
    const s = $('#jobSearch'); if (s) s.addEventListener('input', (e) => { UI.jobSearch = e.target.value; const pos = e.target.selectionStart; rerender(); const n = $('#jobSearch'); n.focus(); n.setSelectionRange(pos, pos); });
    const f = $('#jobFilter'); if (f) f.addEventListener('change', (e) => { UI.jobFilter = e.target.value; rerender(); });
    document.querySelectorAll('[data-drag]').forEach((el) => el.addEventListener('dragstart', (e) => { e.dataTransfer.setData('text/plain', el.dataset.drag); }));
    document.querySelectorAll('[data-drop]').forEach((col) => {
      col.addEventListener('dragover', (e) => { e.preventDefault(); col.classList.add('drop'); });
      col.addEventListener('dragleave', () => col.classList.remove('drop'));
      col.addEventListener('drop', (e) => { e.preventDefault(); col.classList.remove('drop'); const j = job(e.dataTransfer.getData('text/plain')); if (j) setStatus(j, col.dataset.drop); });
    });
  };

  function setStatus(j, s) {
    if (j.status === s) return;
    j.status = s;
    if (s === 'In Progress' && j.progress === 0) j.progress = 5;
    if (s === 'Completed') { j.progress = 100; j.tasks.forEach((t) => (t.done = true)); }
    S.activity.unshift({ at: nowTime(), icon: '🔄', text: `${j.id} moved to "${s}"` });
    save(); rerender();
    if (s === 'Completed') toast(`✅ ${j.id} completed. <a href="#" data-action="invoice-job" data-id="${j.id}" style="color:#93c5fd">Create invoice →</a>`, 5000);
    else if (s === 'Scheduled' && j.crew) toast(`📲 Crew notified on WhatsApp/WeChat: ${esc(j.title)} starts ${fmt(j.start)}`);
    else toast(`Status updated: ${j.id} → ${s}`);
  }

  // Job drawer
  function openJob(id) {
    const j = job(id); if (!j) return;
    const members = S.workers.filter((w) => w.crew === j.crew);
    const invs = S.invoices.filter((i) => i.job === j.id);
    const invoiced = invs.reduce((a, i) => a + i.amount, 0);
    const paid = invs.reduce((a, i) => a + (i.status === 'Paid' ? i.amount : (i.paid || 0)), 0);
    const files = S.files.filter((f) => f.job === j.id);
    const done = j.tasks.filter((t) => t.done).length;
    $('#drawerRoot').innerHTML = `<div class="drawer-ov" data-action="close-drawer"></div><div class="drawer">
      <div class="drawer-head">
        <div style="display:flex;justify-content:space-between;gap:10px;align-items:flex-start">
          <div><div class="small faint">${j.id} · ${esc(j.type)}</div><h2 style="margin:2px 0 6px;font-size:19px">${esc(j.title)}</h2>
          <div class="small muted">${esc(cust(j.customer).name)} · <a href="https://maps.google.com/?q=${encodeURIComponent(j.address)}" target="_blank" rel="noopener">${esc(j.address)}</a></div></div>
          <button class="x" data-action="close-drawer">✕</button>
        </div>
        <div class="btn-row" style="margin-top:12px">
          <select class="select" data-change="job-status" data-id="${j.id}">${STATUSES.map((s) => `<option ${s === j.status ? 'selected' : ''}>${s}</option>`).join('')}</select>
          <button class="btn sm" data-action="message-crew" data-id="${j.id}">💬 Message crew</button>
          <label class="btn sm">📷 Add photo<input type="file" accept="image/*" hidden data-change="upload-photo" data-id="${j.id}"></label>
          ${isField() ? '' : `<button class="btn sm" data-action="invoice-job" data-id="${j.id}">💵 Create invoice</button>`}
        </div>
      </div>
      <div class="drawer-body">
        <div class="section"><h4>Overview</h4><dl class="kv">
          <dt>Status</dt><dd>${chip(j.status)} ${j.priority === 'High' ? '<span class="chip red">High priority</span>' : ''}</dd>
          <dt>Project manager</dt><dd>${esc(j.pm)}</dd>
          <dt>Crew</dt><dd><select class="select" data-change="job-crew" data-id="${j.id}" style="padding:4px 8px"><option value="">Unassigned</option>${S.crews.map((c) => `<option value="${c.id}" ${c.id === j.crew ? 'selected' : ''}>${esc(c.name)}</option>`).join('')}</select></dd>
          <dt>Dates</dt><dd>${fmt(j.start)} → ${fmt(j.end)}</dd>
          <dt>Client contact</dt><dd>${esc(cust(j.customer).contact)} · ${esc(cust(j.customer).phone)}</dd>
        </dl></div>
        ${isField() ? '' : `<div class="section"><h4>Financials ${appBadge('QuickBooks')}</h4>
          <div class="grid" style="grid-template-columns:repeat(4,1fr);gap:8px">
            ${[['Contract', j.value], ['Est. cost', j.cost], ['Invoiced', invoiced], ['Paid', paid]].map(([l, v]) => `<div style="background:#f8fafc;border-radius:10px;padding:10px"><div class="small faint">${l}</div><b>${money(v)}</b></div>`).join('')}
          </div>
          ${isOwner() ? `<div class="small muted" style="margin-top:6px">Projected profit: <b class="up">${money(j.value - j.cost)} (${Math.round((j.value - j.cost) / j.value * 100)}%)</b></div>` : ''}
        </div>`}
        <div class="section"><h4>Checklist · ${done}/${j.tasks.length} done</h4>${progress(j.progress)}
          <div style="margin-top:8px">${j.tasks.map((t) => `<label class="task ${t.done ? 'done' : ''}"><input type="checkbox" ${t.done ? 'checked' : ''} data-change="toggle-task" data-job="${j.id}" data-task="${t.id}"><span>${esc(t.text)}</span></label>`).join('')}</div>
          <div style="display:flex;gap:6px;margin-top:6px"><input class="input" id="newTask" placeholder="Add a task…" style="flex:1"><button class="btn sm" data-action="add-task" data-id="${j.id}">Add</button></div>
        </div>
        <div class="section"><h4>Crew on this job (${members.length})</h4>
          ${members.length ? members.map((w) => `<div class="list-row"><div class="avatar sm">${initials(w.name)}</div><div class="grow"><b>${esc(w.name)}</b> <span class="small faint">${esc(w.role)}</span></div>${chip(w.status)} ${appBadge(w.app)}</div>`).join('') : '<div class="small faint">No crew assigned yet. Pick one above.</div>'}
        </div>
        <div class="section"><h4>Photos from the field (${j.photos.length}) ${appBadge('Dropbox')}</h4>
          <div class="photo-grid">${j.photos.map(photoHTML).join('') || '<div class="small faint">No photos yet.</div>'}</div></div>
        <div class="section"><h4>Documents (${files.length}) ${appBadge('Dropbox')}</h4>
          ${files.map((f) => `<div class="list-row"><span>${f.kind === 'pdf' ? '📄' : f.kind === 'xls' ? '📊' : '📐'}</span><div class="grow trunc">${esc(f.name)}</div><span class="small faint">${f.size}</span></div>`).join('') || '<div class="small faint">No documents.</div>'}
          <label class="btn sm" style="margin-top:6px;display:inline-block">⬆ Upload document<input type="file" hidden data-change="upload-file" data-id="${j.id}"></label></div>
        <div class="section"><h4>Notes & updates</h4>
          ${j.notes.map((n) => `<div class="list-row" style="align-items:flex-start"><div class="avatar sm">${initials(n.by)}</div><div class="grow"><b class="small">${esc(n.by)}</b> <span class="small faint">${fmt(n.at)}</span><div>${esc(n.text)}</div></div></div>`).join('')}
          <div style="display:flex;gap:6px;margin-top:8px"><input class="input" id="newNote" placeholder="Write an update… (visible to the team)" style="flex:1"><button class="btn sm primary" data-action="add-note" data-id="${j.id}">Post</button></div>
        </div>
      </div></div>`;
  }
  const closeDrawer = () => { $('#drawerRoot').innerHTML = ''; };
  const refreshDrawer = (id) => { if ($('#drawerRoot').innerHTML) { const y = $('.drawer') ? $('.drawer').scrollTop : 0; openJob(id); $('.drawer').scrollTop = y; $('.drawer').style.animation = 'none'; } };

  // Schedule
  function weekDays() {
    const t = new Date(S.today + 'T12:00:00'); const dow = (t.getDay() + 6) % 7;
    const mon = addDays(S.today, -dow + UI.weekOffset * 7);
    return [0, 1, 2, 3, 4, 5].map((i) => addDays(mon, i));
  }
  VIEWS.schedule = () => {
    const days = weekDays();
    const unassigned = S.jobs.filter((j) => !j.crew && j.status !== 'Completed');
    return `<div class="page-head"><div><h1>Schedule & Dispatch</h1><p>Week of ${fmt(days[0])} · click an empty slot to assign a job</p></div>
      <div class="btn-row"><button class="btn" data-action="week" data-d="-1">← Prev</button><button class="btn" data-action="week" data-d="0">This week</button><button class="btn" data-action="week" data-d="1">Next →</button>
      <button class="btn primary" data-action="send-schedule">📲 Send schedule to all crews</button></div></div>
      <div class="table-wrap"><div class="sched">
        <div class="sh">Crew</div>${days.map((d) => `<div class="sh ${d === S.today ? 'today' : ''}">${new Date(d + 'T12:00:00').toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' })}</div>`).join('')}
        ${S.crews.map((c) => `<div class="crew-cell"><b style="font-size:12.5px">${esc(c.name)}</b><div class="small faint">${S.workers.filter((w) => w.crew === c.id).length} workers</div></div>
          ${days.map((d) => { const js = S.jobs.filter((j) => j.crew === c.id && j.start <= d && j.end >= d && ['Scheduled', 'In Progress', 'Inspection'].includes(j.status));
            return `<div>${js.map((j) => `<div class="slot" style="background:${c.color}14;border-color:${c.color}" data-action="open-job" data-id="${j.id}"><b>${esc(j.title)}</b><div class="faint">${esc(j.address.split(',')[1] || '')}</div></div>`).join('')}
            ${js.length ? '' : `<div class="empty-slot" data-action="assign-slot" data-crew="${c.id}" data-day="${d}">+ Assign</div>`}</div>`; }).join('')}`).join('')}
      </div></div>
      <div class="card" style="margin-top:16px"><h3>Jobs waiting for a crew <span class="chip amber">${unassigned.length}</span></h3>
        ${unassigned.map((j) => `<div class="list-row"><div class="grow"><b>${esc(j.title)}</b> <span class="small faint">${j.id} · ${esc(cust(j.customer).name)} · starts ${fmt(j.start)}</span></div>${chip(j.status)}<button class="btn sm" data-action="open-job" data-id="${j.id}">Assign</button></div>`).join('') || '<div class="small faint">Every job has a crew.</div>'}
      </div>`;
  };

  // Crew
  VIEWS.crew = () => {
    const q = UI.crewSearch.toLowerCase();
    const ws = S.workers.filter((w) => (UI.crewFilter === 'All' || w.crew === UI.crewFilter) && (!q || (w.name + w.role).toLowerCase().includes(q)));
    return `<div class="page-head"><div><h1>Crew & Staff</h1><p>${S.workers.length} field workers in ${S.crews.length} crews · ${S.office.length} office staff</p></div>
      <div class="btn-row"><button class="btn" data-action="broadcast">📣 Broadcast message</button><button class="btn primary" data-action="add-worker">+ Add worker</button></div></div>
      <div class="grid kpis" style="margin-bottom:16px">
        ${['On site', 'Traveling', 'Off today'].map((s) => `<div class="card"><div class="small muted">${s}</div><div style="font-size:24px;font-weight:700">${S.workers.filter((w) => w.status === s).length}</div></div>`).join('')}
        <div class="card"><div class="small muted">Reach by app</div><div style="margin-top:6px;display:flex;gap:12px">${appBadge('WhatsApp')} ${S.workers.filter((w) => w.app === 'WhatsApp').length} &nbsp; ${appBadge('WeChat')} ${S.workers.filter((w) => w.app === 'WeChat').length}</div></div>
      </div>
      <div class="card">
        <div class="toolbar"><input class="input" id="crewSearch" placeholder="Search name or trade…" value="${esc(UI.crewSearch)}" style="width:220px">
          <div class="tabs"><button class="tab ${UI.crewFilter === 'All' ? 'active' : ''}" data-action="crew-filter" data-c="All">All</button>${S.crews.map((c) => `<button class="tab ${UI.crewFilter === c.id ? 'active' : ''}" data-action="crew-filter" data-c="${c.id}">${esc(c.name.split(' · ')[0])}</button>`).join('')}<button class="tab ${UI.crewFilter === 'office' ? 'active' : ''}" data-action="crew-filter" data-c="office">Office</button></div></div>
        <div class="table-wrap">${UI.crewFilter === 'office' ? `<table><tr><th>Name</th><th>Title</th><th>Access</th><th></th></tr>
          ${S.office.map((u) => `<tr><td><div style="display:flex;gap:9px;align-items:center"><div class="avatar sm">${initials(u.name)}</div><b>${esc(u.name)}</b></div></td><td>${esc(u.title)}</td><td>${chip(u.role)}</td><td>${appBadge('Lark')}</td></tr>`).join('')}</table>`
          : `<table><tr><th>Worker</th><th>Crew</th><th>Trade</th><th>Status</th><th>App</th><th>Language</th><th>Hours (wk)</th><th></th></tr>
          ${ws.map((w) => `<tr><td><div style="display:flex;gap:9px;align-items:center"><div class="avatar sm">${initials(w.name)}</div><div><b>${esc(w.name)}</b><div class="small faint">${w.phone}</div></div></div></td>
            <td class="small">${esc(crewName(w.crew))}</td><td>${esc(w.role)}</td>
            <td><select class="select" data-change="worker-status" data-id="${w.id}" style="padding:3px 6px;font-size:12px">${['On site', 'Traveling', 'Off today'].map((s) => `<option ${s === w.status ? 'selected' : ''}>${s}</option>`).join('')}</select></td>
            <td>${appBadge(w.app)}</td><td class="small">${w.lang}</td><td>${w.hours}h</td>
            <td><button class="btn sm" data-action="msg-worker" data-id="${w.id}">Message</button></td></tr>`).join('')}</table>`}</div>
      </div>`;
  };
  AFTER.crew = () => { const s = $('#crewSearch'); if (s) s.addEventListener('input', (e) => { UI.crewSearch = e.target.value; const p = e.target.selectionStart; rerender(); const n = $('#crewSearch'); n.focus(); n.setSelectionRange(p, p); }); };

  // Messages
  VIEWS.messages = () => {
    const convs = S.conversations.filter((c) => UI.convFilter === 'All' || c.channel === UI.convFilter);
    const c = S.conversations.find((x) => x.id === UI.conv) || convs[0];
    if (c && c.unread) { c.unread = 0; save(); setTimeout(renderNav, 0); }
    const isCN = c && c.channel === 'WeChat';
    return `<div class="page-head"><div><h1>Unified Inbox</h1><p>WhatsApp, WeChat and Lark in one inbox. Reply from here; the message goes out through the right app.</p></div>
      <div class="btn-row"><button class="btn" data-action="broadcast">📣 Broadcast</button><button class="btn primary" data-action="new-conv">+ New message</button></div></div>
      <div class="toolbar"><div class="tabs">${['All', 'WhatsApp', 'WeChat', 'Lark'].map((f) => `<button class="tab ${UI.convFilter === f ? 'active' : ''}" data-action="conv-filter" data-f="${f}">${f === 'All' ? 'All' : appBadge(f) + ' ' + f}</button>`).join('')}</div></div>
      <div class="card inbox">
        <div class="conv-list">${convs.map((x) => { const last = x.msgs[x.msgs.length - 1]; return `<div class="conv ${c && x.id === c.id ? 'active' : ''}" data-action="open-conv" data-id="${x.id}">
          ${appBadge(x.channel)}<div style="flex:1;min-width:0"><div style="display:flex;justify-content:space-between;gap:6px"><span class="nm trunc">${esc(x.name)}</span><span class="small faint">${esc(last.at)}</span></div>
          <div class="pv trunc">${last.me ? 'You: ' : ''}${esc(last.photo ? '📷 Photo' : (UI.translate && last.tr && !last.me ? last.tr : last.text))}</div>
          ${x.job ? `<div class="small faint">${x.job}</div>` : ''}</div>${x.unread ? '<span class="unread-dot"></span>' : ''}</div>`; }).join('')}</div>
        ${c ? `<div class="thread">
          <div class="thread-head">${appBadge(c.channel)}<div style="flex:1"><b>${esc(c.name)}</b><div class="small faint">${c.channel}${c.job ? ' · linked to <a href="#" data-action="open-job" data-id="' + c.job + '">' + c.job + ' ' + esc(job(c.job).title) + '</a>' : ''}</div></div>
            ${isCN ? `<label class="small" style="display:flex;gap:6px;align-items:center"><button class="switch ${UI.translate ? 'on' : ''}" data-action="toggle-translate"></button> Auto-translate 中文 ↔ English</label>` : ''}
            <button class="btn sm" data-action="msg-to-task" data-id="${c.id}">➕ Turn into task</button></div>
          <div class="msgs" id="msgs">${c.msgs.map((m) => `<div class="bubble ${m.me ? 'me' : ''}">
            ${m.from ? `<div class="small" style="font-weight:700">${esc(m.from)}</div>` : ''}
            ${m.photo ? (m.img ? `<img src="${m.img}" style="max-width:220px">` : `<div class="ph" style="background:${m.photo};width:220px">${esc(m.label)}</div>`) + (m.photo && !m.img ? '<div class="small" style="margin-top:4px">📁 Auto-saved to Dropbox</div>' : '') : esc(m.text)}
            ${m.tr && UI.translate ? `<div class="tr">🌐 ${esc(m.tr)}</div>` : ''}
            <div class="meta">${esc(m.at)}${m.me ? ' · ✓✓ Delivered' : ''}</div></div>`).join('')}</div>
          <div style="padding:8px 12px 0;display:flex;gap:6px;flex-wrap:wrap">${['On my way 🚗', 'Please send photos 📷', 'Approved ✅', 'Call me when free 📞'].map((q) => `<button class="btn sm" data-action="quick-reply" data-t="${esc(q)}">${q}</button>`).join('')}</div>
          <div class="composer"><label class="btn sm" title="Send photo">📎<input type="file" accept="image/*" hidden data-change="msg-photo"></label><input class="input" id="msgInput" placeholder="Reply via ${c.channel}${isCN && UI.translate ? ' (auto-translated to Chinese)' : ''}…"><button class="btn primary" data-action="send-msg">Send</button></div>
        </div>` : '<div class="empty">No conversations</div>'}
      </div>`;
  };
  AFTER.messages = () => { const m = $('#msgs'); if (m) m.scrollTop = m.scrollHeight; const i = $('#msgInput'); if (i) i.addEventListener('keydown', (e) => { if (e.key === 'Enter') ACTIONS['send-msg'](); }); };

  function sendMsg(text, extra) {
    const c = S.conversations.find((x) => x.id === UI.conv); if (!c || (!text && !extra)) return;
    const m = Object.assign({ me: true, text, at: nowTime() }, extra || {});
    if (c.channel === 'WeChat' && UI.translate && text) m.tr = '已自动翻译成中文 (auto-translated to Chinese)';
    c.msgs.push(m); save(); rerender();
    if (c.who !== 'group' && !String(c.who).startsWith('U')) {
      setTimeout(() => {
        const reply = c.channel === 'WeChat' ? { me: false, text: '收到，谢谢！', tr: 'Got it, thank you!', at: nowTime() } : { me: false, text: '👍 Got it, thanks!', at: nowTime() };
        c.msgs.push(reply); save();
        if (currentView() === 'messages' && UI.conv === c.id) rerender(); else { c.unread = (c.unread || 0) + 1; save(); renderNav(); }
        toast(`💬 New ${c.channel} reply from ${esc(c.name)}`);
      }, 2600);
    }
  }

  // Files
  VIEWS.files = () => {
    const jobsWithStuff = S.jobs.filter((j) => j.photos.length || S.files.some((f) => f.job === j.id));
    if (UI.folder) {
      const j = job(UI.folder); const fs = S.files.filter((f) => f.job === j.id);
      return `<div class="page-head"><div><div class="small"><a href="#" data-action="folder" data-id="">📁 All job folders</a> / ${j.id}</div><h1>${esc(j.title)}</h1><p>Dropbox: /Marvel Contracting/Jobs/${j.id} – ${esc(cust(j.customer).name)}/</p></div>
        <div class="btn-row"><label class="btn">📷 Upload photo<input type="file" accept="image/*" hidden data-change="upload-photo" data-id="${j.id}"></label><label class="btn primary">⬆ Upload file<input type="file" hidden data-change="upload-file" data-id="${j.id}"></label></div></div>
        <div class="grid g2e"><div class="card"><h3>Documents <span class="muted small">${fs.length}</span></h3>
          ${fs.map((f) => `<div class="list-row"><span style="font-size:20px">${f.kind === 'pdf' ? '📄' : f.kind === 'xls' ? '📊' : f.kind === 'img' ? '🖼️' : '📐'}</span><div class="grow"><div class="trunc"><b>${esc(f.name)}</b></div><div class="small faint">${esc(f.by)} · ${fmt(f.date)} · ${f.size}</div></div><button class="btn sm" data-action="share-file" data-name="${esc(f.name)}">Share</button></div>`).join('') || '<div class="small faint">No documents yet.</div>'}
        </div><div class="card"><h3>Field photos <span class="muted small">${j.photos.length}</span></h3><div class="photo-grid">${j.photos.map(photoHTML).join('') || '<div class="small faint">No photos yet.</div>'}</div></div></div>`;
    }
    return `<div class="page-head"><div><h1>Files & Photos</h1><p>Every job has its own Dropbox folder. Photos sent by field workers on WhatsApp/WeChat are saved here automatically.</p></div>
      <div class="btn-row"><button class="btn" data-action="sync" data-app="dropbox">⟳ Sync Dropbox</button></div></div>
      <div class="card" style="margin-bottom:16px"><h3>Recent uploads</h3>${S.files.slice().sort((a, b) => b.date.localeCompare(a.date)).slice(0, 5).map((f) => `<div class="list-row"><span>📄</span><div class="grow trunc"><b>${esc(f.name)}</b> <span class="small faint">· ${f.job} · ${esc(f.by)}</span></div><span class="small faint">${fmt(f.date)}</span></div>`).join('')}</div>
      <div class="folder-grid">${jobsWithStuff.map((j) => `<div class="folder" data-action="folder" data-id="${j.id}"><div class="fi">📁</div><b class="trunc" style="display:block">${j.id} · ${esc(j.title)}</b><div class="small faint">${S.files.filter((f) => f.job === j.id).length} files · ${j.photos.length} photos</div></div>`).join('')}</div>`;
  };

  // Finance
  VIEWS.finance = () => {
    const t = UI.finTab;
    const paidMonth = S.invoices.filter((i) => i.status === 'Paid').reduce((a, i) => a + i.amount, 0);
    return `<div class="page-head"><div><h1>Estimates & Invoices</h1><p>${appBadge('QuickBooks')} Synced both ways with QuickBooks. Create here, and it shows up in QuickBooks automatically.</p></div>
      <div class="btn-row"><button class="btn" data-action="sync" data-app="quickbooks">⟳ Sync QuickBooks</button><button class="btn" data-action="new-estimate">+ New estimate</button><button class="btn primary" data-action="new-invoice">+ New invoice</button></div></div>
      <div class="grid kpis" style="margin-bottom:16px">
        <div class="card"><div class="small muted">Outstanding</div><div style="font-size:22px;font-weight:700">${money(unpaidTotal())}</div></div>
        <div class="card"><div class="small muted">Overdue</div><div style="font-size:22px;font-weight:700" class="down">${money(overdue().reduce((a, i) => a + invRemaining(i), 0))}</div></div>
        <div class="card"><div class="small muted">Paid (last 30 days)</div><div style="font-size:22px;font-weight:700" class="up">${money(paidMonth)}</div></div>
        <div class="card"><div class="small muted">Open estimates</div><div style="font-size:22px;font-weight:700">${money(S.estimates.filter((e) => e.status === 'Sent' || e.status === 'Draft').reduce((a, e) => a + e.amount, 0))}</div></div>
      </div>
      <div class="card"><div class="toolbar"><div class="tabs"><button class="tab ${t === 'invoices' ? 'active' : ''}" data-action="fin-tab" data-t="invoices">Invoices (${S.invoices.length})</button><button class="tab ${t === 'estimates' ? 'active' : ''}" data-action="fin-tab" data-t="estimates">Estimates (${S.estimates.length})</button></div></div>
      <div class="table-wrap">${t === 'invoices' ? `<table><tr><th>Invoice</th><th>Customer / Job</th><th>Issued</th><th>Due</th><th>Amount</th><th>Balance</th><th>Status</th><th></th></tr>
        ${S.invoices.map((i) => `<tr><td><b>${i.id}</b> ${i.qb ? appBadge('QuickBooks') : ''}</td><td>${esc(cust(i.customer).name)}<div class="small faint">${i.job} · ${esc((job(i.job) || {}).title || '')}</div></td>
          <td class="small">${fmt(i.issued)}</td><td class="small ${i.status === 'Overdue' ? 'down' : ''}">${fmt(i.due)}</td><td>${money(i.amount)}</td><td>${money(invRemaining(i))}</td><td>${chip(i.status)}</td>
          <td><div class="btn-row" style="flex-wrap:nowrap"><button class="btn sm" data-action="view-invoice" data-id="${i.id}">View</button>${i.status !== 'Paid' ? `<button class="btn sm" data-action="remind" data-id="${i.id}">Remind</button><button class="btn sm green" data-action="mark-paid" data-id="${i.id}">Paid</button>` : ''}</div></td></tr>`).join('')}</table>`
      : `<table><tr><th>Estimate</th><th>Customer / Job</th><th>Sent</th><th>Client viewed</th><th>Amount</th><th>Status</th><th></th></tr>
        ${S.estimates.map((e) => `<tr><td><b>${e.id}</b></td><td>${esc(cust(e.customer).name)}<div class="small faint">${e.job} · ${esc((job(e.job) || {}).title || '')}</div></td><td class="small">${fmt(e.sent)}</td><td class="small">${e.views ? '👁 ' + e.views + 'x' : '—'}</td><td>${money(e.amount)}</td><td>${chip(e.status)}</td>
          <td><div class="btn-row" style="flex-wrap:nowrap">${e.status === 'Draft' ? `<button class="btn sm primary" data-action="send-est" data-id="${e.id}">Send</button>` : ''}${e.status === 'Sent' ? `<button class="btn sm green" data-action="approve-est" data-id="${e.id}">Mark approved</button>` : ''}${e.status === 'Approved' ? `<button class="btn sm" data-action="est-to-inv" data-id="${e.id}">Deposit invoice</button>` : ''}</div></td></tr>`).join('')}</table>`}</div></div>`;
  };

  // Timesheets
  VIEWS.timesheets = () => {
    const f = UI.tsFilter;
    const list = S.timesheets.filter((t) => f === 'All' || t.status === f).slice(0, 80);
    const today = S.timesheets.filter((t) => t.date === S.today);
    const pend = pendingTS();
    const cost = pend.reduce((a, t) => a + t.hours * (worker(t.worker).rate), 0);
    return `<div class="page-head"><div><h1>Timesheets & Payroll</h1><p>Field workers clock in and out from their phone with GPS check. Approved hours go to QuickBooks payroll.</p></div>
      <div class="btn-row"><button class="btn" data-action="export-ts">⬇ Export CSV</button><button class="btn primary" data-action="approve-all">✓ Approve all pending (${pend.length})</button></div></div>
      <div class="grid kpis" style="margin-bottom:16px">
        <div class="card"><div class="small muted">Clocked in now</div><div style="font-size:22px;font-weight:700">${today.filter((t) => t.status === 'Clocked in').length}</div></div>
        <div class="card"><div class="small muted">Pending approval</div><div style="font-size:22px;font-weight:700">${pend.length}</div></div>
        <div class="card"><div class="small muted">Pending hours</div><div style="font-size:22px;font-weight:700">${pend.reduce((a, t) => a + t.hours, 0)}h</div></div>
        ${isOwner() ? `<div class="card"><div class="small muted">Pending labor cost</div><div style="font-size:22px;font-weight:700">${money(cost)}</div></div>` : ''}
      </div>
      <div class="card"><div class="toolbar"><div class="tabs">${['Pending', 'Clocked in', 'Approved', 'All'].map((x) => `<button class="tab ${f === x ? 'active' : ''}" data-action="ts-filter" data-f="${x}">${x}</button>`).join('')}</div></div>
      <div class="table-wrap"><table><tr><th>Worker</th><th>Job</th><th>Date</th><th>In</th><th>Out</th><th>Hours</th><th>Location</th><th>Status</th><th></th></tr>
        ${list.map((t) => { const w = worker(t.worker); return `<tr><td><b>${esc(w.name)}</b><div class="small faint">${esc(crewName(w.crew))}</div></td><td class="small">${t.job}</td><td class="small">${fmt(t.date)}</td><td class="small">${t.clockIn}</td><td class="small">${t.clockOut || '—'}</td><td>${t.hours != null ? t.hours + 'h' : '—'}</td><td class="small">📍 ${t.gps}</td><td>${chip(t.status)}</td>
          <td>${t.status === 'Pending' ? `<button class="btn sm green" data-action="approve-ts" data-id="${t.id}">Approve</button>` : ''}</td></tr>`; }).join('') || '<tr><td colspan="9" class="empty">Nothing here.</td></tr>'}
      </table></div></div>`;
  };

  // Reports
  VIEWS.reports = () => {
    const maxRev = Math.max(...S.revenue.map((r) => r.billed));
    const byType = {}; S.jobs.forEach((j) => { byType[j.type] = byType[j.type] || { v: 0, c: 0, n: 0 }; byType[j.type].v += j.value; byType[j.type].c += j.cost; byType[j.type].n++; });
    const types = Object.entries(byType).sort((a, b) => b[1].v - a[1].v);
    const maxT = types[0][1].v;
    return `<div class="page-head"><div><h1>Reports</h1><p>Live numbers from jobs, QuickBooks and timesheets. No spreadsheets needed.</p></div>
      <div class="btn-row"><button class="btn" data-action="export-report">⬇ Download report (CSV)</button><button class="btn" data-action="email-report">✉ Email weekly to owner</button></div></div>
      <div class="grid g2e">
        <div class="card"><h3>Billed vs collected (6 months)<span class="legend"><span><i style="background:var(--brand2)"></i>Billed</span><span><i style="background:#93c5fd"></i>Collected</span></span></h3>
          <div class="bars" style="height:220px">${S.revenue.map((r) => `<div class="bar-col"><div class="bar-val">${moneyK(r.billed)}</div><div style="display:flex;gap:4px;align-items:flex-end;height:100%;width:100%;justify-content:center"><div class="bar" style="height:${(r.billed / maxRev) * 100}%"></div><div class="bar alt" style="height:${(r.collected / maxRev) * 100}%"></div></div><div class="bar-lbl">${r.m}</div></div>`).join('')}</div></div>
        <div class="card"><h3>Contract value & margin by job type</h3>
          ${types.map(([t, x]) => `<div style="margin-bottom:10px"><div style="display:flex;justify-content:space-between" class="small"><b>${esc(t)}</b><span>${money(x.v)} · <span class="up">${Math.round((x.v - x.c) / x.v * 100)}% margin</span></span></div><div class="progress" style="height:10px;margin-top:4px"><i style="width:${(x.v / maxT) * 100}%"></i></div></div>`).join('')}</div>
        <div class="card"><h3>Crew utilization (this week)</h3>
          ${S.crews.map((c) => { const ws = S.workers.filter((w) => w.crew === c.id); const h = ws.reduce((a, w) => a + w.hours, 0); const pct = Math.min(100, Math.round(h / (ws.length * 40) * 100)); return `<div style="margin-bottom:10px"><div style="display:flex;justify-content:space-between" class="small"><b>${esc(c.name)}</b><span>${h}h · ${pct}%</span></div><div class="progress" style="height:10px;margin-top:4px"><i style="width:${pct}%;background:${c.color}"></i></div></div>`; }).join('')}</div>
        <div class="card"><h3>Job profitability (top 8)</h3><div class="table-wrap"><table><tr><th>Job</th><th>Value</th><th>Cost</th><th>Profit</th></tr>
          ${S.jobs.slice().sort((a, b) => (b.value - b.cost) - (a.value - a.cost)).slice(0, 8).map((j) => `<tr class="click" data-action="open-job" data-id="${j.id}"><td><b class="small">${esc(j.title)}</b><div class="small faint">${j.id}</div></td><td class="small">${moneyK(j.value)}</td><td class="small">${moneyK(j.cost)}</td><td class="small up">${moneyK(j.value - j.cost)}</td></tr>`).join('')}</table></div></div>
      </div>`;
  };

  // Compliance
  VIEWS.compliance = () => `<div class="page-head"><div><h1>Compliance & Permits</h1><p>${appBadge('Trellis')} Licenses, insurance, worker certifications and permits, with alerts before anything expires.</p></div>
    <div class="btn-row"><button class="btn primary" data-action="add-compliance">+ Add document</button></div></div>
    <div class="grid kpis" style="margin-bottom:16px">${['Valid', 'Expiring soon', 'Expired'].map((s) => `<div class="card"><div class="small muted">${s}</div><div style="font-size:24px;font-weight:700" class="${s === 'Expired' ? 'down' : ''}">${S.compliance.filter((c) => c.status === s).length}</div></div>`).join('')}<div class="card"><div class="small muted">Workers missing SST/OSHA</div><div style="font-size:24px;font-weight:700">3</div></div></div>
    <div class="card table-wrap"><table><tr><th>Document</th><th>Belongs to</th><th>Expires</th><th>Status</th><th>Source</th><th></th></tr>
      ${S.compliance.map((c) => `<tr><td><b>${esc(c.item)}</b></td><td class="small">${esc(c.owner)}</td><td class="small">${fmt(c.expires)}</td><td>${chip(c.status)}</td><td>${appBadge(c.source)}</td>
        <td><div class="btn-row" style="flex-wrap:nowrap">${c.status !== 'Valid' ? `<button class="btn sm" data-action="request-renewal" data-id="${c.id}">Request renewal</button>` : ''}<label class="btn sm">Upload new<input type="file" hidden data-change="renew-upload" data-id="${c.id}"></label></div></td></tr>`).join('')}
    </table></div>`;

  // Integrations
  VIEWS.integrations = () => `<div class="page-head"><div><h1>Connected Apps</h1><p>Your team keeps using the apps they know. The hub connects them so information is entered once and shows up everywhere.</p></div>
    <div class="btn-row"><button class="btn primary" data-action="sync-all">⟳ Sync all now</button></div></div>
    <div class="grid g3">${S.integrations.map((i) => `<div class="card int-card">
      <div class="int-top">${appBadge(i.name, true)}<div style="flex:1"><b>${esc(i.name)}</b><div class="small ${i.on ? 'up' : 'faint'}">${i.on ? '● Connected' : '○ Not connected'}</div></div><button class="switch ${i.on ? 'on' : ''}" data-action="toggle-int" data-k="${i.key}" aria-label="Toggle ${esc(i.name)}"></button></div>
      <div class="small muted">${esc(i.desc)}</div>
      <div class="small faint">Last sync: ${esc(i.last)} · ${esc(i.stats)}</div>
      <div class="btn-row">${i.on ? `<button class="btn sm" data-action="sync" data-app="${i.key}">⟳ Sync now</button><button class="btn sm" data-action="int-settings" data-k="${i.key}">Settings</button>` : `<button class="btn sm primary" data-action="toggle-int" data-k="${i.key}">Connect</button>`}</div>
    </div>`).join('')}</div>
    <div class="card" style="margin-top:16px"><h3>How information flows</h3>
      <div class="grid g3 small">
        <div>📲 <b>Field → Office:</b> A worker sends a photo on WhatsApp or WeChat. It's saved to the job's Dropbox folder and appears on the job.</div>
        <div>💵 <b>Office → Accounting:</b> An approved estimate becomes a job. A finished job becomes a QuickBooks invoice in one click.</div>
        <div>⏱️ <b>Hours → Payroll:</b> GPS clock-ins become timesheets. Approved hours go to QuickBooks payroll.</div>
        <div>📅 <b>Schedule → Crews:</b> Dispatch changes are sent to each worker on WhatsApp or WeChat, in their language.</div>
        <div>💬 <b>Team chat:</b> Lark channels get automatic updates: new jobs, approvals, overdue invoices.</div>
        <div>🛡️ <b>Compliance:</b> Trellis documents are tracked with expiry alerts, so crews never work with lapsed insurance.</div>
      </div></div>`;

  // Field app
  VIEWS.field = () => {
    const fieldWorkers = S.workers.filter((w) => w.role === 'Foreman').concat(S.workers.filter((w) => w.role !== 'Foreman').slice(0, 10));
    if (!UI.phoneWorker) UI.phoneWorker = fieldWorkers[0].id;
    const w = worker(UI.phoneWorker);
    const cn = w.app === 'WeChat';
    const L = (en, zh) => (cn ? zh : en);
    const j = S.jobs.find((x) => x.crew === w.crew && x.status === 'In Progress') || S.jobs.find((x) => x.crew === w.crew && x.status === 'Scheduled');
    const ts = S.timesheets.find((t) => t.worker === w.id && t.date === S.today);
    const clocked = ts && ts.status === 'Clocked in';
    const tab = UI.phoneTab;
    let body = '';
    if (tab === 'today') {
      body = `<div class="pcard"><div class="small faint">${L('Today', '今天')} · ${new Date(S.today + 'T12:00:00').toLocaleDateString(cn ? 'zh-CN' : 'en-US', { weekday: 'long', month: 'short', day: 'numeric' })}</div>
        ${j ? `<div style="font-weight:700;font-size:16px;margin:4px 0">${esc(j.title)}</div><div class="small muted">📍 ${esc(j.address)}</div>
        <div class="btn-row" style="margin-top:10px"><a class="btn sm" href="https://maps.google.com/?q=${encodeURIComponent(j.address)}" target="_blank" rel="noopener">🧭 ${L('Directions', '导航')}</a><button class="btn sm" data-action="phone-tab" data-t="chat">💬 ${L('Office', '办公室')}</button></div>` : `<div class="muted">${L('No job today', '今天没有工作')}</div>`}</div>
        <div class="pcard">${clocked ? `<div class="small muted">${L('Clocked in at', '上班打卡')} ${ts.clockIn} · 📍 GPS ✓</div><button class="big-btn red" style="margin-top:8px" data-action="clock-out">${L('Clock out', '下班打卡')}</button>` : (ts && ts.clockOut ? `<div class="small muted">${L('Worked today', '今日工时')}: <b>${ts.hours}h</b> ✓</div>` : `<button class="big-btn" data-action="clock-in">${L('Clock in', '上班打卡')}</button><div class="small faint" style="margin-top:6px;text-align:center">📍 ${L('Location will be verified', '将验证位置')}</div>`)}</div>
        ${j ? `<div class="pcard"><b>${L("Today's checklist", '今日任务')}</b> <span class="small faint">${j.tasks.filter((t) => t.done).length}/${j.tasks.length}</span>
          ${j.tasks.map((t) => `<label class="task ${t.done ? 'done' : ''}"><input type="checkbox" ${t.done ? 'checked' : ''} data-change="toggle-task" data-job="${j.id}" data-task="${t.id}"><span>${esc(t.text)}</span></label>`).join('')}</div>
        <div class="pcard"><b>${L('Safety check', '安全检查')}</b><div class="small muted" style="margin:4px 0 8px">${L('Hard hat, vest, harness checked?', '安全帽、背心、安全带已检查？')}</div><button class="btn sm" data-action="safety-ok">✅ ${L('All good', '全部完成')}</button> <button class="btn sm danger" data-action="report-issue">⚠️ ${L('Report problem', '报告问题')}</button></div>` : ''}`;
    } else if (tab === 'photos') {
      body = j ? `<div class="pcard"><b>${L('Job photos', '工地照片')}</b><div class="small faint">${L('Saved to Dropbox automatically', '自动保存到 Dropbox')}</div>
        <label class="big-btn" style="display:block;text-align:center;margin:10px 0;background:var(--brand2)">📷 ${L('Take / upload photo', '拍照 / 上传')}<input type="file" accept="image/*" capture="environment" hidden data-change="upload-photo" data-id="${j.id}"></label>
        <div class="photo-grid" style="grid-template-columns:1fr 1fr">${j.photos.slice().reverse().map(photoHTML).join('')}</div></div>` : '<div class="empty">No job</div>';
    } else if (tab === 'chat') {
      const conv = convForWorker(w, false);
      body = `<div class="pcard" style="display:flex;flex-direction:column;gap:6px">${appBadge(w.app)} <span class="small faint">${L('Messages with office (via ' + w.app + ')', '与办公室的消息（通过微信）')}</span>
        ${(conv ? conv.msgs : []).slice(-6).map((m) => `<div class="bubble ${m.me ? '' : 'me'}" style="max-width:90%;${m.me ? '' : 'align-self:flex-end'}">${m.photo ? '📷 ' + esc(m.label || 'Photo') : esc(m.text)}${m.me && m.tr && cn ? `<div class="tr">${esc(m.tr)}</div>` : ''}</div>`).join('') || `<div class="small faint">${L('No messages yet', '暂无消息')}</div>`}
        <div style="display:flex;gap:6px;margin-top:6px"><input class="input" id="phoneMsg" placeholder="${L('Message office…', '发消息给办公室…')}" style="flex:1"><button class="btn sm primary" data-action="phone-send">${L('Send', '发送')}</button></div></div>`;
    } else if (tab === 'signoff') {
      body = j ? `<div class="pcard"><b>${L('Client sign-off', '客户签字')}</b><div class="small muted" style="margin:4px 0 8px">${esc(j.title)} · ${esc(cust(j.customer).contact)}</div>
        <canvas class="sig-pad" id="sigPad" width="320" height="110"></canvas><div class="small faint">${L('Client signs here with finger', '客户用手指在此签名')}</div>
        <div class="btn-row" style="margin-top:8px"><button class="btn sm" data-action="sig-clear">${L('Clear', '清除')}</button><button class="btn sm green" data-action="sig-save" data-id="${j.id}">${L('Submit sign-off', '提交签字')}</button></div></div>` : '';
    }
    return `<div class="page-head"><div><h1>Field Worker App</h1><p>What your 50+ field workers see on their phone. Simple, big buttons, in English or Chinese. Try it: clock in, tick tasks, upload a photo.</p></div></div>
    <div class="phone-wrap">
      <div class="phone"><div class="phone-notch"></div>
        <div class="phone-head"><div class="small" style="opacity:.8">Marvel Contracting</div><div style="font-weight:700">${L('Hi', '你好')}, ${esc(w.name.split(' ')[0])} 👋</div><div class="small" style="opacity:.8">${esc(crewName(w.crew))} · ${esc(w.role)}</div></div>
        <div class="phone-body">${body}</div>
        <div class="phone-tabs">${[['today', '🏠', L('Today', '今天')], ['photos', '📷', L('Photos', '照片')], ['chat', '💬', L('Chat', '聊天')], ['signoff', '✍️', L('Sign-off', '签字')]].map(([k, i, l]) => `<button class="${tab === k ? 'active' : ''}" data-action="phone-tab" data-t="${k}"><span class="ti">${i}</span>${l}</button>`).join('')}</div>
      </div>
      <div class="card" style="flex:1;min-width:260px;max-width:460px">
        <h3>Preview as a worker</h3>
        <select class="select" id="phoneWorker" style="width:100%">${fieldWorkers.map((x) => `<option value="${x.id}" ${x.id === w.id ? 'selected' : ''}>${esc(x.name)} · ${esc(x.role)} · ${x.app === 'WeChat' ? '中文' : 'English'}</option>`).join('')}</select>
        <div class="small muted" style="margin-top:12px;line-height:1.7">
          ✅ No new app to learn: workers can also get everything by WhatsApp / WeChat<br>
          ✅ GPS-verified clock in/out → timesheets → QuickBooks payroll<br>
          ✅ Photos go straight to the job's Dropbox folder<br>
          ✅ Daily checklist and safety check<br>
          ✅ Client signature on the phone at job completion<br>
          ✅ Chinese / English (Spanish can be added)
        </div>
        <div class="small faint" style="margin-top:12px">Everything you do here updates the office dashboard live. Check <a href="#/timesheets">Timesheets</a> or <a href="#/files">Files</a>.</div>
      </div>
    </div>`;
  };
  AFTER.field = () => {
    const s = $('#phoneWorker'); if (s) s.addEventListener('change', (e) => { UI.phoneWorker = e.target.value; rerender(); });
    const p = $('#phoneMsg'); if (p) p.addEventListener('keydown', (e) => { if (e.key === 'Enter') ACTIONS['phone-send'](); });
    const c = $('#sigPad');
    if (c) {
      const ctx = c.getContext('2d'); ctx.lineWidth = 2.2; ctx.lineCap = 'round'; ctx.strokeStyle = '#0f172a';
      let drawing = false; c._signed = false;
      const pos = (e) => { const r = c.getBoundingClientRect(); return [(e.clientX - r.left) * (c.width / r.width), (e.clientY - r.top) * (c.height / r.height)]; };
      c.addEventListener('pointerdown', (e) => { drawing = true; c.setPointerCapture(e.pointerId); const [x, y] = pos(e); ctx.beginPath(); ctx.moveTo(x, y); });
      c.addEventListener('pointermove', (e) => { if (!drawing) return; const [x, y] = pos(e); ctx.lineTo(x, y); ctx.stroke(); c._signed = true; });
      c.addEventListener('pointerup', () => { drawing = false; });
    }
  };

  function convForWorker(w, create = true) {
    let c = S.conversations.find((x) => x.who === w.id);
    if (!c && create) {
      c = { id: 'M' + Date.now(), channel: w.app, name: w.name + (w.role === 'Foreman' ? ' (Foreman)' : ''), who: w.id, job: (S.jobs.find((j) => j.crew === w.crew && j.status === 'In Progress') || {}).id || null, unread: 0, msgs: [] };
      S.conversations.unshift(c); save();
    }
    return c;
  }

  // Settings
  VIEWS.settings = () => {
    const perms = [['View dashboard', 1, 1, 0], ['Create & edit jobs', 1, 1, 0], ['See money (invoices, margins)', 1, 0, 0], ['Approve timesheets', 1, 1, 0], ['Send messages to crews', 1, 1, 1], ['Upload photos & files', 1, 1, 1], ['Manage users & connected apps', 1, 0, 0]];
    return `<div class="page-head"><div><h1>Users & Settings</h1><p>Control who sees what. Field workers only see their own jobs.</p></div><div class="btn-row"><button class="btn primary" data-action="invite-user">+ Invite user</button></div></div>
    <div class="grid g2e">
      <div class="card"><h3>Roles & permissions</h3><div class="table-wrap"><table><tr><th>Permission</th><th>Owner</th><th>Office</th><th>Field</th></tr>
        ${perms.map((p, r) => `<tr><td class="small">${p[0]}</td>${[1, 2, 3].map((k) => `<td><input type="checkbox" ${p[k] ? 'checked' : ''} ${k === 1 ? 'disabled' : ''} data-change="perm" style="accent-color:var(--brand2);width:16px;height:16px"></td>`).join('')}</tr>`).join('')}</table></div>
        <div class="small faint" style="margin-top:8px">Tip: use the role switcher under your name (top right) to preview each view.</div></div>
      <div class="card"><h3>Company</h3><dl class="kv"><dt>Name</dt><dd>Marvel Contracting Service Inc.</dd><dt>Address</dt><dd>58-19 230th Street, Oakland Gardens, NY 11364</dd><dt>Office</dt><dd>(718) 225-2316</dd><dt>Users</dt><dd>${S.office.length} office · ${S.workers.length} field</dd><dt>Languages</dt><dd>English, 中文 (Spanish optional)</dd><dt>Time zone</dt><dd>America/New_York</dd></dl>
        <h3 style="margin-top:18px">Automations</h3>
        ${[['Text crew their schedule every evening at 6 PM', true], ['Remind clients 3 days before invoice due date', true], ['Alert office when a worker hasn’t clocked in by 8 AM', true], ['Weekly owner report every Monday 7 AM', false], ['Auto-create invoice when job is marked Completed', false]].map(([t, on], i) => `<div class="list-row"><div class="grow small">${t}</div><button class="switch ${on ? 'on' : ''}" data-action="toggle-switch"></button></div>`).join('')}
      </div>
    </div>`;
  };

  // ---------- modals ----------
  function modal(title, body, foot, wide) {
    $('#modalRoot').innerHTML = `<div class="overlay" data-action="modal-bg"><div class="modal ${wide ? 'wide' : ''}" role="dialog"><div class="modal-head"><h2>${title}</h2><button class="x" data-action="close-modal">✕</button></div><div class="modal-body">${body}</div>${foot ? `<div class="modal-foot">${foot}</div>` : ''}</div></div>`;
    const f = $('#modalRoot input, #modalRoot select, #modalRoot textarea'); if (f) f.focus();
  }
  const closeModal = () => { $('#modalRoot').innerHTML = ''; };
  const val = (id) => ($('#' + id) || {}).value;
  const custOptions = (sel) => S.customers.map((c) => `<option value="${c.id}" ${c.id === sel ? 'selected' : ''}>${esc(c.name)}</option>`).join('');
  const jobOptions = (filter, sel) => S.jobs.filter(filter || (() => true)).map((j) => `<option value="${j.id}" ${j.id === sel ? 'selected' : ''}>${j.id} · ${esc(j.title)}</option>`).join('');

  function newJobModal() {
    modal('New job', `<div class="form">
      <label class="full">Job title<input class="input" id="nj-title" placeholder="e.g. Bathroom remodel"></label>
      <label>Customer<select class="select" id="nj-cust">${custOptions()}<option value="new">+ New customer…</option></select></label>
      <label>Job type<select class="select" id="nj-type">${['Renovation', 'Roofing', 'Commercial', 'Electrical', 'Plumbing', 'Masonry', 'Waterproofing', 'New construction', 'Exterior'].map((t) => `<option>${t}</option>`).join('')}</select></label>
      <label class="full">Job address<input class="input" id="nj-addr" placeholder="Street, City, NY"></label>
      <label>Start date<input class="input" type="date" id="nj-start" value="${addDays(S.today, 3)}"></label>
      <label>End date<input class="input" type="date" id="nj-end" value="${addDays(S.today, 17)}"></label>
      <label>Contract value ($)<input class="input" type="number" id="nj-val" placeholder="25000"></label>
      <label>Assign crew<select class="select" id="nj-crew"><option value="">Decide later</option>${S.crews.map((c) => `<option value="${c.id}">${esc(c.name)}</option>`).join('')}</select></label>
      <label class="full" style="flex-direction:row;align-items:center;gap:8px;font-weight:500"><input type="checkbox" id="nj-notify" checked> Notify the crew on WhatsApp / WeChat and create a Dropbox folder</label>
    </div>`, `<button class="btn" data-action="close-modal">Cancel</button><button class="btn primary" data-action="save-job">Create job</button>`);
  }

  function invoiceModal(jobId) {
    const j = jobId ? job(jobId) : null;
    const already = j ? S.invoices.filter((i) => i.job === j.id).reduce((a, i) => a + i.amount, 0) : 0;
    modal('New invoice', `<div class="form">
      <label class="full">Job<select class="select" id="ni-job">${jobOptions((x) => x.status !== 'Lead', jobId)}</select></label>
      <label>Amount ($)<input class="input" type="number" id="ni-amt" value="${j ? Math.max(0, j.value - already) : ''}"></label>
      <label>Due in<select class="select" id="ni-due"><option value="15">15 days</option><option value="30" selected>30 days</option><option value="0">On receipt</option></select></label>
      <label class="full">Description<input class="input" id="ni-desc" value="${j ? 'Progress billing: ' + esc(j.title) : ''}"></label>
      <label class="full" style="flex-direction:row;gap:8px;font-weight:500"><input type="checkbox" id="ni-send" checked> Email invoice to client with "Pay online" link</label>
      <div class="full small muted">${appBadge('QuickBooks')} This invoice is created in QuickBooks automatically.</div>
    </div>`, `<button class="btn" data-action="close-modal">Cancel</button><button class="btn primary" data-action="save-invoice">Create invoice</button>`);
  }

  // ---------- actions ----------
  const ACTIONS = {
    nav: (el) => go(el.dataset.view),
    'toggle-sidebar': () => $('#sidebar').classList.toggle('open'),
    'reset-demo': () => { if (confirm('Reset the demo to the original sample data?')) { localStorage.removeItem(KEY); location.hash = '#/dashboard'; location.reload(); } },
    'new-job': () => newJobModal(),
    'save-job': () => {
      const title = (val('nj-title') || '').trim(); if (!title) { toast('⚠️ Please enter a job title'); return; }
      let custId = val('nj-cust');
      if (custId === 'new') { custId = 'K' + (S.customers.length + 1); S.customers.push({ id: custId, name: 'New customer', contact: '—', phone: '—', email: '', type: 'Residential' }); }
      const n = 1041 + S.jobs.length; const id = 'J-' + n;
      const type = val('nj-type'); const crewId = val('nj-crew') || null; const value = +val('nj-val') || 25000;
      const tasks = ({ Renovation: ['Site protection & demo', 'Rough-in', 'Inspection', 'Finishes', 'Final walkthrough'], Roofing: ['Tear-off', 'Underlayment', 'Install roofing', 'Clean-up'] }[type] || ['Kick-off', 'Main work', 'Inspection', 'Punch list', 'Final walkthrough']).map((t, k) => ({ id: id + '-t' + k, text: t, done: false }));
      S.jobs.unshift({ id, title, customer: custId, address: val('nj-addr') || 'Queens, NY', type, status: crewId ? 'Scheduled' : 'Lead', crew: crewId, start: val('nj-start'), end: val('nj-end'), value, cost: Math.round(value * 0.62), progress: 0, pm: 'Grace Lin', tasks, notes: [{ by: 'Tiffany Yeung', at: S.today, text: 'Job created.' }], photos: [], priority: 'Normal' });
      S.activity.unshift({ at: nowTime(), icon: '🆕', text: `New job ${id}: ${title}` });
      save(); closeModal(); go('jobs');
      toast(`✅ Job ${id} created`);
      if ($('#nj-notify') === null) { /* modal closed */ }
      setTimeout(() => toast(`📁 Dropbox folder created: /Jobs/${id}`), 900);
      if (crewId) setTimeout(() => toast(`📲 ${S.workers.filter((w) => w.crew === crewId).length} workers in ${esc(crewName(crewId))} notified`), 1800);
      setTimeout(() => openJob(id), 300);
    },
    'open-job': (el, e) => { e.preventDefault(); closeModal(); openJob(el.dataset.id); },
    'close-drawer': () => closeDrawer(),
    'close-modal': () => closeModal(),
    'modal-bg': (el, e) => { if (e.target === el) closeModal(); },
    'alert-go': (el) => { const a = alerts()[+el.dataset.i]; if (a) a.go(); },
    'filter-jobs': (el) => { UI.jobFilter = el.dataset.status; UI.jobsMode = 'list'; go('jobs'); },
    'jobs-mode': (el) => { UI.jobsMode = el.dataset.mode; rerender(); },
    'add-task': (el) => { const j = job(el.dataset.id); const t = val('newTask'); if (!t) return; j.tasks.push({ id: j.id + '-t' + Date.now(), text: t, done: false }); recalc(j); save(); refreshDrawer(j.id); toast('Task added'); },
    'add-note': (el) => { const j = job(el.dataset.id); const t = val('newNote'); if (!t) return; j.notes.push({ by: 'Tiffany Yeung', at: S.today, text: t }); save(); refreshDrawer(j.id); toast('📝 Update posted, and the team was notified in Lark'); },
    'message-crew': (el) => {
      const j = job(el.dataset.id); if (!j.crew) { toast('⚠️ Assign a crew first'); return; }
      const fm = S.workers.find((w) => w.crew === j.crew && w.role === 'Foreman');
      const c = convForWorker(fm); UI.conv = c.id; UI.convFilter = 'All'; closeDrawer(); go('messages');
    },
    'invoice-job': (el, e) => { e.preventDefault(); closeDrawer(); invoiceModal(el.dataset.id); },
    'new-invoice': () => invoiceModal(null),
    'save-invoice': () => {
      const j = job(val('ni-job')); const amt = +val('ni-amt'); if (!amt) { toast('⚠️ Enter an amount'); return; }
      const id = 'INV-' + (2208 + S.invoices.length - 7);
      S.invoices.unshift({ id, job: j.id, customer: j.customer, amount: amt, issued: S.today, due: addDays(S.today, +val('ni-due')), status: 'Sent', qb: true });
      if (j.status === 'Completed') j.status = 'Invoiced';
      S.activity.unshift({ at: nowTime(), icon: '💵', text: `Invoice ${id} (${money(amt)}) sent to ${cust(j.customer).name}` });
      save(); closeModal(); UI.finTab = 'invoices';
      if (allowed('finance')) go('finance'); else rerender();
      syncToast('QuickBooks', `${id} created in QuickBooks and emailed to client`);
    },
    'mark-paid': (el) => { const i = S.invoices.find((x) => x.id === el.dataset.id); i.status = 'Paid'; i.paid = i.amount; S.activity.unshift({ at: nowTime(), icon: '💵', text: `Payment received for ${i.id}` }); save(); rerender(); syncToast('QuickBooks', `${i.id} marked paid in QuickBooks`); },
    remind: (el) => { const i = S.invoices.find((x) => x.id === el.dataset.id); toast(`📨 Reminder sent to ${esc(cust(i.customer).contact)} by email + WhatsApp`); },
    'view-invoice': (el) => {
      const i = S.invoices.find((x) => x.id === el.dataset.id); const j = job(i.job); const c = cust(i.customer);
      modal(`Invoice ${i.id}`, `<div id="invDoc" style="font-size:13px">
        <div style="display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap"><div><div class="brand-logo" style="display:inline-grid">M</div><div style="font-weight:700;margin-top:6px">Marvel Contracting Service Inc.</div><div class="small muted">58-19 230th Street, Oakland Gardens, NY 11364<br>(718) 225-2316</div></div>
        <div style="text-align:right"><div style="font-size:22px;font-weight:800">INVOICE</div><div class="small">${i.id}</div><div class="small muted">Issued ${fmt(i.issued)} · Due ${fmt(i.due)}</div>${chip(i.status)}</div></div>
        <div style="margin:18px 0"><div class="small faint">Bill to</div><b>${esc(c.name)}</b><div class="small muted">${esc(c.contact)} · ${esc(c.email)}</div></div>
        <table><tr><th>Description</th><th style="text-align:right">Amount</th></tr><tr><td>${esc(j.title)} (${j.id})<div class="small faint">${esc(j.address)}</div></td><td style="text-align:right">${money(i.amount)}</td></tr>
        <tr><td style="text-align:right"><b>Total</b></td><td style="text-align:right"><b>${money(i.amount)}</b></td></tr>${i.paid && i.status !== 'Paid' ? `<tr><td style="text-align:right">Paid</td><td style="text-align:right">−${money(i.paid)}</td></tr>` : ''}<tr><td style="text-align:right"><b>Balance due</b></td><td style="text-align:right"><b>${money(invRemaining(i))}</b></td></tr></table>
        <div class="small faint" style="margin-top:14px">${appBadge('QuickBooks')} Synced with QuickBooks · client can pay online by card or ACH</div></div>`,
        `<button class="btn" data-action="print-invoice">🖨 Print / PDF</button>${i.status !== 'Paid' ? `<button class="btn" data-action="remind" data-id="${i.id}">Send reminder</button>` : ''}<button class="btn primary" data-action="close-modal">Done</button>`, true);
    },
    'print-invoice': () => { const w = window.open('', '_blank'); if (!w) { toast('Allow pop-ups to print'); return; } w.document.write(`<html><head><title>Invoice</title><link rel="stylesheet" href="${location.origin}${location.pathname.replace(/[^/]*$/, '')}styles.css"></head><body style="padding:30px;background:#fff">${$('#invDoc').outerHTML}<script>setTimeout(()=>print(),400)<\/script></body></html>`); w.document.close(); },
    'fin-tab': (el) => { UI.finTab = el.dataset.t; rerender(); },
    'new-estimate': () => modal('New estimate', `<div class="form">
        <label>Customer<select class="select" id="ne-cust">${custOptions()}</select></label>
        <label>Job type<select class="select" id="ne-type">${['Renovation', 'Roofing', 'Commercial', 'Electrical', 'Plumbing', 'Masonry'].map((t) => `<option>${t}</option>`).join('')}</select></label>
        <label class="full">Project<input class="input" id="ne-title" placeholder="e.g. Kitchen renovation"></label>
        <div class="full"><table id="ne-lines"><tr><th>Item</th><th>Qty</th><th>Price</th></tr>
          ${[['Labor', 1, 8000], ['Materials', 1, 6500], ['Permits & disposal', 1, 900]].map(([a, q, p]) => `<tr><td><input class="input" value="${a}" style="width:100%"></td><td><input class="input ne-q" type="number" value="${q}" style="width:70px"></td><td><input class="input ne-p" type="number" value="${p}" style="width:110px"></td></tr>`).join('')}</table>
          <div style="text-align:right;margin-top:8px">Total: <b id="ne-total">$15,400</b></div></div>
      </div>`, `<button class="btn" data-action="close-modal">Cancel</button><button class="btn" data-action="save-estimate" data-send="0">Save draft</button><button class="btn primary" data-action="save-estimate" data-send="1">Send to client</button>`),
    'save-estimate': (el) => {
      const title = val('ne-title') || 'New project'; const total = neTotal(); const custId = val('ne-cust');
      const jid = 'J-' + (1041 + S.jobs.length);
      S.jobs.unshift({ id: jid, title, customer: custId, address: 'Queens, NY', type: val('ne-type'), status: el.dataset.send === '1' ? 'Estimate Sent' : 'Lead', crew: null, start: addDays(S.today, 14), end: addDays(S.today, 30), value: total, cost: Math.round(total * 0.6), progress: 0, pm: 'Jason Park', tasks: [{ id: jid + '-t0', text: 'Kick-off', done: false }], notes: [], photos: [], priority: 'Normal' });
      const eid = 'EST-0' + (319 + S.estimates.length - 5);
      S.estimates.unshift({ id: eid, job: jid, customer: custId, amount: total, sent: el.dataset.send === '1' ? S.today : null, status: el.dataset.send === '1' ? 'Sent' : 'Draft', views: 0 });
      save(); closeModal(); UI.finTab = 'estimates'; rerender();
      if (el.dataset.send === '1') syncToast('QuickBooks', `${eid} sent to ${esc(cust(custId).name)}. You'll see when they open it.`); else toast('Draft saved');
    },
    'send-est': (el) => { const e = S.estimates.find((x) => x.id === el.dataset.id); e.status = 'Sent'; e.sent = S.today; const j = job(e.job); if (j && j.status === 'Lead') j.status = 'Estimate Sent'; save(); rerender(); syncToast('QuickBooks', `${e.id} emailed to client`); },
    'approve-est': (el) => { const e = S.estimates.find((x) => x.id === el.dataset.id); e.status = 'Approved'; const j = job(e.job); if (j) j.status = 'Scheduled'; S.activity.unshift({ at: nowTime(), icon: '✅', text: `${e.id} approved, and ${e.job} is ready to schedule` }); save(); rerender(); toast(`🎉 ${e.id} approved. Job ${e.job} moved to Scheduled. <a href="#/schedule" style="color:#93c5fd">Assign crew →</a>`, 4500); },
    'est-to-inv': (el) => { const e = S.estimates.find((x) => x.id === el.dataset.id); invoiceModal(e.job); setTimeout(() => { $('#ni-amt').value = Math.round(e.amount * 0.3); $('#ni-desc').value = '30% deposit: ' + job(e.job).title; }, 10); },
    week: (el) => { const d = +el.dataset.d; UI.weekOffset = d === 0 ? 0 : UI.weekOffset + d; rerender(); },
    'send-schedule': () => { toast('<span class="spin"></span> Sending schedules…', 1200); setTimeout(() => toast(`📲 Schedule sent to ${S.workers.filter((w) => w.app === 'WhatsApp').length} workers on WhatsApp and ${S.workers.filter((w) => w.app === 'WeChat').length} on WeChat (in Chinese)`, 4000), 1250); },
    'assign-slot': (el) => {
      const c = crew(el.dataset.crew); const day = el.dataset.day;
      modal(`Assign ${esc(c.name)} · ${fmt(day)}`, `<label class="small" style="font-weight:600">Pick a job<select class="select" id="as-job" style="width:100%;margin-top:6px">${jobOptions((j) => !['Completed', 'Invoiced'].includes(j.status))}</select></label>
        <label class="small" style="font-weight:600;display:block;margin-top:12px">For how many days<input class="input" type="number" id="as-days" value="1" min="1" style="width:100%;margin-top:6px"></label>
        <label class="small" style="display:flex;gap:8px;margin-top:12px"><input type="checkbox" checked> Notify crew on WhatsApp / WeChat</label>`,
        `<button class="btn" data-action="close-modal">Cancel</button><button class="btn primary" data-action="save-assign" data-crew="${c.id}" data-day="${day}">Assign</button>`);
    },
    'save-assign': (el) => {
      const j = job(val('as-job')); const days = Math.max(1, +val('as-days') || 1);
      j.crew = el.dataset.crew; j.start = el.dataset.day; j.end = addDays(el.dataset.day, days - 1);
      if (['Lead', 'Estimate Sent'].includes(j.status)) j.status = 'Scheduled';
      save(); closeModal(); rerender(); toast(`✅ ${esc(crewName(j.crew))} assigned to ${esc(j.title)}. Crew notified.`);
    },
    'crew-filter': (el) => { UI.crewFilter = el.dataset.c; rerender(); },
    'msg-worker': (el) => { const w = worker(el.dataset.id); const c = convForWorker(w); UI.conv = c.id; UI.convFilter = 'All'; go('messages'); },
    'add-worker': () => modal('Add field worker', `<div class="form"><label class="full">Full name<input class="input" id="aw-name"></label><label>Phone<input class="input" id="aw-phone" placeholder="(347) 555-0000"></label><label>Trade<select class="select" id="aw-role">${['Carpenter', 'Laborer', 'Roofer', 'Electrician', 'Plumber', 'Mason', 'Painter', 'Helper'].map((t) => `<option>${t}</option>`).join('')}</select></label>
        <label>Crew<select class="select" id="aw-crew">${S.crews.map((c) => `<option value="${c.id}">${esc(c.name)}</option>`).join('')}</select></label><label>Contact via<select class="select" id="aw-app"><option>WhatsApp</option><option>WeChat</option></select></label>
        <div class="full small muted">They'll get a welcome message with a link to the field app. No password needed.</div></div>`,
      `<button class="btn" data-action="close-modal">Cancel</button><button class="btn primary" data-action="save-worker">Add & send invite</button>`),
    'save-worker': () => { const n = (val('aw-name') || '').trim(); if (!n) { toast('⚠️ Enter a name'); return; } const app = val('aw-app'); S.workers.push({ id: 'W' + String(S.workers.length + 1).padStart(3, '0'), name: n, crew: val('aw-crew'), role: val('aw-role'), phone: val('aw-phone') || '—', app, lang: app === 'WeChat' ? '中文' : 'English', status: 'Off today', rate: 30, hours: 0 }); save(); closeModal(); rerender(); toast(`📲 ${esc(n)} added. Invite sent on ${app}.`); },
    broadcast: () => modal('Broadcast message', `<label class="small" style="font-weight:600">Send to<select class="select" id="bc-to" style="width:100%;margin-top:6px"><option value="all">All field workers (${S.workers.length})</option>${S.crews.map((c) => `<option value="${c.id}">${esc(c.name)}</option>`).join('')}</select></label>
      <label class="small" style="font-weight:600;display:block;margin-top:12px">Message<textarea class="input" id="bc-msg" rows="3" style="width:100%;margin-top:6px">Reminder: Safety meeting tomorrow 7:00 AM at the office. Hard hats required.</textarea></label>
      <div class="small muted" style="margin-top:8px">Goes out on WhatsApp or WeChat (whichever each worker uses), auto-translated to Chinese for WeChat users.</div>`,
      `<button class="btn" data-action="close-modal">Cancel</button><button class="btn primary" data-action="send-broadcast">Send</button>`),
    'send-broadcast': () => { const to = val('bc-to'); const ws = to === 'all' ? S.workers : S.workers.filter((w) => w.crew === to); closeModal(); toast('<span class="spin"></span> Sending…', 1000); setTimeout(() => toast(`📣 Sent to ${ws.length} workers · ${ws.filter((w) => w.app === 'WhatsApp').length} WhatsApp, ${ws.filter((w) => w.app === 'WeChat').length} WeChat`, 4000), 1050); },
    'conv-filter': (el) => { UI.convFilter = el.dataset.f; const f = S.conversations.find((c) => UI.convFilter === 'All' || c.channel === UI.convFilter); if (f) UI.conv = f.id; rerender(); },
    'open-conv': (el) => { UI.conv = el.dataset.id; rerender(); },
    'send-msg': () => { const i = $('#msgInput'); const t = i && i.value.trim(); if (t) sendMsg(t); },
    'quick-reply': (el) => sendMsg(el.dataset.t),
    'toggle-translate': () => { UI.translate = !UI.translate; rerender(); },
    'msg-to-task': (el) => {
      const c = S.conversations.find((x) => x.id === el.dataset.id); const last = c.msgs.filter((m) => !m.me).pop() || c.msgs[c.msgs.length - 1];
      const txt = (last.tr || last.text || last.label || 'Follow up').slice(0, 90);
      modal('Turn message into task', `<label class="small" style="font-weight:600">Task<input class="input" id="mt-text" value="${esc('Follow up: ' + txt)}" style="width:100%;margin-top:6px"></label><label class="small" style="font-weight:600;display:block;margin-top:12px">Add to job<select class="select" id="mt-job" style="width:100%;margin-top:6px">${jobOptions(null, c.job)}</select></label>`,
        `<button class="btn" data-action="close-modal">Cancel</button><button class="btn primary" data-action="save-msg-task">Add task</button>`);
    },
    'save-msg-task': () => { const j = job(val('mt-job')); j.tasks.push({ id: j.id + '-t' + Date.now(), text: val('mt-text'), done: false }); recalc(j); save(); closeModal(); toast(`✅ Task added to ${j.id}. <a href="#" data-action="open-job" data-id="${j.id}" style="color:#93c5fd">Open job</a>`, 4000); },
    'new-conv': () => modal('New message', `<label class="small" style="font-weight:600">To<select class="select" id="nc-to" style="width:100%;margin-top:6px">${S.workers.map((w) => `<option value="${w.id}">${esc(w.name)} · ${esc(crewName(w.crew))} · ${w.app}</option>`).join('')}</select></label>`, `<button class="btn" data-action="close-modal">Cancel</button><button class="btn primary" data-action="start-conv">Start chat</button>`),
    'start-conv': () => { const w = worker(val('nc-to')); const c = convForWorker(w); UI.conv = c.id; UI.convFilter = 'All'; closeModal(); rerender(); },
    folder: (el, e) => { e.preventDefault(); UI.folder = el.dataset.id || null; rerender(); },
    'share-file': (el) => { toast(`🔗 Dropbox share link for "${esc(el.dataset.name)}" copied`); },
    'approve-ts': (el) => { const t = S.timesheets.find((x) => x.id === el.dataset.id); t.status = 'Approved'; save(); rerender(); toast('✓ Approved'); },
    'approve-all': () => { const p = pendingTS(); if (!p.length) { toast('Nothing pending'); return; } p.forEach((t) => (t.status = 'Approved')); save(); rerender(); syncToast('QuickBooks', `${p.length} timesheets approved and sent to QuickBooks payroll`); },
    'ts-filter': (el) => { UI.tsFilter = el.dataset.f; rerender(); },
    'export-ts': () => download('timesheets.csv', [['Worker', 'Crew', 'Job', 'Date', 'In', 'Out', 'Hours', 'Status']].concat(S.timesheets.map((t) => { const w = worker(t.worker); return [w.name, crewName(w.crew), t.job, t.date, t.clockIn, t.clockOut || '', t.hours || '', t.status]; }))),
    'export-jobs': () => download('jobs.csv', [['Job ID', 'Title', 'Customer', 'Address', 'Type', 'Status', 'Crew', 'Start', 'End', 'Value', 'Progress %']].concat(S.jobs.map((j) => [j.id, j.title, cust(j.customer).name, j.address, j.type, j.status, crewName(j.crew), j.start, j.end, j.value, j.progress]))),
    'export-report': () => download('marvel-report.csv', [['Month', 'Billed', 'Collected']].concat(S.revenue.map((r) => [r.m, r.billed, r.collected])).concat([[], ['Job', 'Value', 'Cost', 'Profit']]).concat(S.jobs.map((j) => [j.title, j.value, j.cost, j.value - j.cost]))),
    'email-report': () => toast('✉️ Weekly report scheduled: every Monday 7:00 AM to the owner'),
    'request-renewal': (el) => { const c = S.compliance.find((x) => x.id === el.dataset.id); toast(`📨 Renewal request sent for "${esc(c.item)}"`); },
    'add-compliance': () => modal('Add compliance document', `<div class="form"><label class="full">Document<input class="input" id="ac-item" placeholder="e.g. OSHA 10 – John Smith"></label><label>Belongs to<input class="input" id="ac-owner" placeholder="Company / worker / job"></label><label>Expires<input class="input" type="date" id="ac-exp" value="${addDays(S.today, 365)}"></label><label class="full">File<input type="file" class="input"></label></div>`, `<button class="btn" data-action="close-modal">Cancel</button><button class="btn primary" data-action="save-compliance">Save</button>`),
    'save-compliance': () => { const it = val('ac-item'); if (!it) { toast('⚠️ Enter a document name'); return; } const exp = val('ac-exp'); const days = (new Date(exp) - new Date(S.today)) / 86400000; S.compliance.unshift({ id: 'CP' + Date.now(), item: it, owner: val('ac-owner') || 'Company', expires: exp, status: days < 0 ? 'Expired' : days < 30 ? 'Expiring soon' : 'Valid', source: 'Trellis' }); save(); closeModal(); rerender(); toast('🛡️ Document saved. You will get an alert 30 days before it expires.'); },
    'toggle-int': (el) => {
      const i = S.integrations.find((x) => x.key === el.dataset.k);
      if (!i.on) { toast(`<span class="spin"></span> Connecting to ${i.name}…`, 1300); setTimeout(() => { i.on = true; i.last = 'Just now'; if (i.key === 'trellis') i.stats = '7 documents imported'; save(); rerender(); toast(`✅ ${i.name} connected`); }, 1350); }
      else if (confirm(`Disconnect ${i.name}?`)) { i.on = false; i.last = 'Disconnected'; save(); rerender(); toast(`${i.name} disconnected`); }
    },
    sync: (el) => { const i = S.integrations.find((x) => x.key === el.dataset.app); if (i) { i.last = 'Just now'; save(); } syncToast(i ? i.name : el.dataset.app, `${i ? i.name : ''} is up to date`); setTimeout(rerender, 1200); },
    'sync-all': () => { toast('<span class="spin"></span> Syncing Dropbox, QuickBooks, WhatsApp, WeChat, Lark…', 1500); setTimeout(() => { S.integrations.forEach((i) => { if (i.on) i.last = 'Just now'; }); save(); rerender(); toast('✅ All connected apps are up to date'); }, 1550); },
    'int-settings': (el) => {
      const i = S.integrations.find((x) => x.key === el.dataset.k);
      const opts = { dropbox: ['Create a folder for every new job', 'Save WhatsApp/WeChat photos to job folder', 'Organize photos by date'], quickbooks: ['Sync customers', 'Sync estimates & invoices', 'Send approved timesheets to payroll', 'Track job costing by class'], whatsapp: ['Send daily schedule at 6 PM', 'Forward photos to job', 'Client notifications (arrival, completion)'], wechat: ['Auto-translate Chinese ↔ English', 'Send daily schedule at 6 PM', 'Forward photos to job'], lark: ['Post new jobs to #office-ops', 'Approvals in Lark', 'Sync calendar'], trellis: ['Import licenses & insurance', 'Expiry alerts 30 days before'] }[i.key] || [];
      modal(`${i.name} settings`, opts.map((o) => `<div class="list-row"><div class="grow">${o}</div><button class="switch on" data-action="toggle-switch"></button></div>`).join(''), `<button class="btn primary" data-action="close-modal">Save</button>`);
    },
    'toggle-switch': (el) => { el.classList.toggle('on'); toast(el.classList.contains('on') ? 'Turned on' : 'Turned off', 1200); },
    'invite-user': () => modal('Invite office user', `<div class="form"><label class="full">Name<input class="input" id="iu-name"></label><label>Email<input class="input" id="iu-email" placeholder="name@company.com"></label><label>Role<select class="select"><option>Office</option><option>Manager</option><option>Accounting</option><option>Admin</option></select></label></div>`, `<button class="btn" data-action="close-modal">Cancel</button><button class="btn primary" data-action="save-user">Send invite</button>`),
    'save-user': () => { const n = val('iu-name'); if (!n) { toast('⚠️ Enter a name'); return; } S.office.push({ id: 'U' + Date.now(), name: n, title: 'Office', role: 'Office' }); save(); closeModal(); toast(`✉️ Invite sent to ${esc(n)}`); },
    // field app
    'phone-tab': (el) => { UI.phoneTab = el.dataset.t; rerender(); },
    'clock-in': () => {
      const w = worker(UI.phoneWorker); const j = S.jobs.find((x) => x.crew === w.crew && x.status === 'In Progress') || S.jobs[0];
      toast('<span class="spin"></span> Checking GPS location…', 1000);
      setTimeout(() => { S.timesheets = S.timesheets.filter((t) => !(t.worker === w.id && t.date === S.today)); S.timesheets.unshift({ id: 'T' + Date.now(), worker: w.id, job: j.id, date: S.today, clockIn: nowTime(), clockOut: null, hours: null, gps: 'Verified at job site', status: 'Clocked in' }); w.status = 'On site'; S.activity.unshift({ at: nowTime(), icon: '⏱️', text: `${w.name} clocked in at ${j.id}` }); save(); rerender(); toast('✅ Clocked in · location verified'); }, 1050);
    },
    'clock-out': () => { const w = worker(UI.phoneWorker); const t = S.timesheets.find((x) => x.worker === w.id && x.date === S.today); t.clockOut = nowTime(); t.hours = 8; t.status = 'Pending'; w.status = 'Off today'; save(); rerender(); toast('👋 Clocked out · 8h sent to office for approval'); },
    'safety-ok': () => { toast('✅ Safety check logged'); },
    'report-issue': () => modal('Report a problem', `<textarea class="input" id="ri-text" rows="3" style="width:100%" placeholder="What happened?"></textarea><label class="btn sm" style="margin-top:8px;display:inline-block">📷 Add photo<input type="file" accept="image/*" hidden></label>`, `<button class="btn" data-action="close-modal">Cancel</button><button class="btn primary" data-action="send-issue">Send to office</button>`),
    'send-issue': () => { const w = worker(UI.phoneWorker); const t = val('ri-text') || 'Problem reported'; const c = convForWorker(w); c.msgs.push({ me: false, text: '⚠️ ' + t, at: nowTime() }); c.unread = (c.unread || 0) + 1; save(); closeModal(); renderNav(); toast('⚠️ Sent. The office was alerted.'); },
    'phone-send': () => { const i = $('#phoneMsg'); const t = i && i.value.trim(); if (!t) return; const w = worker(UI.phoneWorker); const c = convForWorker(w); c.msgs.push({ me: false, text: t, tr: w.app === 'WeChat' ? '(Auto-translated in office inbox)' : undefined, at: nowTime() }); c.unread = (c.unread || 0) + 1; save(); rerender(); toast(`💬 Sent to office inbox via ${w.app}`); },
    'sig-clear': () => { const c = $('#sigPad'); c.getContext('2d').clearRect(0, 0, c.width, c.height); c._signed = false; },
    'sig-save': (el) => { const c = $('#sigPad'); if (!c._signed) { toast('⚠️ Please sign first'); return; } const j = job(el.dataset.id); j.photos.push({ id: j.id + '-sig' + Date.now(), label: 'Client signature', by: worker(UI.phoneWorker).name, date: S.today, img: c.toDataURL('image/png') }); j.notes.push({ by: worker(UI.phoneWorker).name, at: S.today, text: 'Client signed off on completed work.' }); save(); ACTIONS['sig-clear'](); toast('✍️ Signature saved to job and Dropbox'); },
    'toggle-notifs': (e) => {
      const p = $('#notifPanel'); const open = !p.classList.contains('open');
      if (open) { const al = alerts(); p.innerHTML = `<div style="padding:12px 14px;border-bottom:1px solid var(--line);font-weight:700">Notifications</div><div style="max-height:380px;overflow:auto;padding:8px">${al.map((a, i) => `<div class="alert ${a.lvl}" data-action="alert-go" data-i="${i}"><div>${a.icon}</div><div><b>${esc(a.t)}</b><span>${esc(a.s)}</span></div></div>`).join('') || '<div class="empty">No notifications</div>'}</div>`; S.notifsRead = true; save(); renderNav(); }
      p.classList.toggle('open', open);
    },
  };

  function recalc(j) { j.progress = j.tasks.length ? Math.round(j.tasks.filter((t) => t.done).length / j.tasks.length * 100) : 0; }
  function neTotal() { const qs = [...document.querySelectorAll('.ne-q')], ps = [...document.querySelectorAll('.ne-p')]; return qs.reduce((a, q, i) => a + (+q.value || 0) * (+ps[i].value || 0), 0); }
  function download(name, rows) {
    const csv = rows.map((r) => r.map((c) => `"${String(c == null ? '' : c).replace(/"/g, '""')}"`).join(',')).join('\n');
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([csv], { type: 'text/csv' })); a.download = name; document.body.appendChild(a); a.click(); a.remove();
    toast(`⬇ ${name} downloaded`);
  }
  function shrinkImage(file, cb) {
    const r = new FileReader();
    r.onload = () => { const img = new Image(); img.onload = () => { const max = 480; const sc = Math.min(1, max / Math.max(img.width, img.height)); const c = document.createElement('canvas'); c.width = img.width * sc; c.height = img.height * sc; c.getContext('2d').drawImage(img, 0, 0, c.width, c.height); cb(c.toDataURL('image/jpeg', 0.72)); }; img.onerror = () => toast('⚠️ Could not read that image'); img.src = r.result; };
    r.readAsDataURL(file);
  }

  // change handlers
  const CHANGES = {
    'job-status': (el) => { const j = job(el.dataset.id); setStatus(j, el.value); refreshDrawer(j.id); },
    'job-crew': (el) => { const j = job(el.dataset.id); j.crew = el.value || null; save(); refreshDrawer(j.id); rerender(); toast(j.crew ? `👷 ${esc(crewName(j.crew))} assigned and notified` : 'Crew removed'); },
    'toggle-task': (el) => { const j = job(el.dataset.job); const t = j.tasks.find((x) => x.id === el.dataset.task); t.done = el.checked; recalc(j); save(); if ($('#drawerRoot').innerHTML) refreshDrawer(j.id); rerender(); if (t.done) toast(`✓ "${esc(t.text)}" done · ${j.id} is ${j.progress}% complete`, 1800); },
    'upload-photo': (el) => {
      const f = el.files[0]; if (!f) return; const j = job(el.dataset.id);
      shrinkImage(f, (url) => { j.photos.push({ id: j.id + '-p' + Date.now(), label: f.name.replace(/\.[^.]+$/, '').slice(0, 24) || 'Photo', by: isField() || currentView() === 'field' ? worker(UI.phoneWorker || S.workers[0].id).name : 'Tiffany Yeung', date: S.today, img: url }); S.activity.unshift({ at: nowTime(), icon: '📷', text: `Photo uploaded to ${j.id}, saved to Dropbox` }); save(); if ($('#drawerRoot').innerHTML) refreshDrawer(j.id); rerender(); syncToast('Dropbox', `Photo saved to /Jobs/${j.id}/Photos`); });
    },
    'upload-file': (el) => { const f = el.files[0]; if (!f) return; const j = job(el.dataset.id); const ext = (f.name.split('.').pop() || '').toLowerCase(); S.files.unshift({ id: 'F' + Date.now(), job: j.id, name: f.name, size: f.size > 1e6 ? (f.size / 1e6).toFixed(1) + ' MB' : Math.max(1, Math.round(f.size / 1e3)) + ' KB', by: 'Tiffany Yeung', date: S.today, kind: ext === 'pdf' ? 'pdf' : ['xls', 'xlsx', 'csv'].includes(ext) ? 'xls' : ['jpg', 'jpeg', 'png', 'heic'].includes(ext) ? 'img' : 'doc' }); save(); if ($('#drawerRoot').innerHTML) refreshDrawer(j.id); rerender(); syncToast('Dropbox', `"${esc(f.name)}" uploaded to /Jobs/${j.id}`); },
    'msg-photo': (el) => { const f = el.files[0]; if (!f) return; shrinkImage(f, (url) => sendMsg('', { photo: '#64748b', img: url, label: f.name })); },
    'worker-status': (el) => { const w = worker(el.dataset.id); w.status = el.value; save(); rerender(); toast(`${esc(w.name)}: ${el.value}`, 1500); },
    'renew-upload': (el) => { const c = S.compliance.find((x) => x.id === el.dataset.id); if (!el.files[0]) return; c.status = 'Valid'; c.expires = addDays(S.today, 365); save(); rerender(); toast('🛡️ New document uploaded. Valid for 12 months.'); },
    perm: () => toast('Permission updated', 1200),
  };

  document.addEventListener('click', (e) => {
    const el = e.target.closest('[data-action]');
    if (!e.target.closest('.bell-wrap')) $('#notifPanel').classList.remove('open');
    if (!e.target.closest('.search')) $('#searchResults').classList.remove('open');
    if (!el) return;
    const a = el.dataset.action;
    if (el.tagName === 'A' || a === 'nav') e.preventDefault();
    if (a === 'open-job' && e.target.closest('input,select,label')) return;
    if (ACTIONS[a]) { if (a !== 'toggle-notifs' && el.closest('#notifPanel')) $('#notifPanel').classList.remove('open'); ACTIONS[a](el, e); }
  });
  document.addEventListener('change', (e) => { const el = e.target.closest('[data-change]'); if (el && CHANGES[el.dataset.change]) CHANGES[el.dataset.change](el, e); });
  document.addEventListener('input', (e) => { if (e.target.matches('.ne-q,.ne-p')) $('#ne-total').textContent = money(neTotal()); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') { closeModal(); closeDrawer(); } });

  // role switcher
  $('#roleSelect').addEventListener('change', (e) => {
    S.role = e.target.value; save();
    toast(S.role === 'field' ? '📱 Field worker view: only their own jobs, no money' : S.role === 'office' ? '🧑‍💼 Office view: no profit margins or settings' : '👑 Owner view: everything', 2500);
    go(S.role === 'field' ? 'field' : 'dashboard');
  });

  // global search
  const gs = $('#globalSearch');
  gs.addEventListener('input', () => {
    const q = gs.value.trim().toLowerCase(); const box = $('#searchResults');
    if (q.length < 2) { box.classList.remove('open'); return; }
    const res = [];
    S.jobs.forEach((j) => { if ((j.id + j.title + j.address + cust(j.customer).name).toLowerCase().includes(q)) res.push(`<div class="sr-item" data-action="open-job" data-id="${j.id}"><span class="sr-type">Job</span><div><b>${esc(j.title)}</b><div class="small faint">${j.id} · ${esc(cust(j.customer).name)}</div></div></div>`); });
    S.workers.forEach((w) => { if ((w.name + w.role).toLowerCase().includes(q)) res.push(`<div class="sr-item" data-action="msg-worker" data-id="${w.id}"><span class="sr-type">Worker</span><div><b>${esc(w.name)}</b><div class="small faint">${esc(w.role)} · ${esc(crewName(w.crew))}</div></div></div>`); });
    if (allowed('finance')) S.invoices.forEach((i) => { if ((i.id + cust(i.customer).name).toLowerCase().includes(q)) res.push(`<div class="sr-item" data-action="view-invoice" data-id="${i.id}"><span class="sr-type">Invoice</span><div><b>${i.id}</b> · ${money(i.amount)}<div class="small faint">${esc(cust(i.customer).name)}</div></div></div>`); });
    S.files.forEach((f) => { if (f.name.toLowerCase().includes(q)) res.push(`<div class="sr-item" data-action="folder-open" data-id="${f.job}"><span class="sr-type">File</span><div><b>${esc(f.name)}</b><div class="small faint">${f.job}</div></div></div>`); });
    box.innerHTML = res.slice(0, 12).join('') || '<div class="empty">No results</div>';
    box.classList.add('open');
  });
  ACTIONS['folder-open'] = (el) => { UI.folder = el.dataset.id; go('files'); };

  render();
})();
