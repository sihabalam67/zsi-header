/* DashCam web app — runs from the iPhone home screen. No server: everything stays on the phone. */
'use strict';

const VERSION = '1.0.0';
const $ = (s) => document.querySelector(s);

// ---------------------------------------------------------------- settings
const DEFAULTS = {
  camera: 'environment', quality: '1080', segment: 3, audio: true, overlay: true, label: '', resume: true,
  limit: 5, crash: 'medium', unit: (navigator.language || 'en-US').includes('US') ? 'mph' : 'kmh', limitSpeed: 0, sos: '',
};
const S = (() => {
  try { return { ...DEFAULTS, ...JSON.parse(localStorage.getItem('dashcam.settings') || '{}') }; } catch { return { ...DEFAULTS }; }
})();
const saveSettings = () => { try { localStorage.setItem('dashcam.settings', JSON.stringify(S)); } catch {} };
const CRASH_G = { off: null, low: 3.5, medium: 2.5, high: 1.8 };

// ---------------------------------------------------------------- storage (IndexedDB)
let dbp;
function db() {
  dbp = dbp || new Promise((resolve, reject) => {
    const req = indexedDB.open('dashcam', 1);
    req.onupgradeneeded = () => {
      req.result.createObjectStore('clips', { keyPath: 'id' });
      req.result.createObjectStore('blobs');
    };
    req.onsuccess = () => resolve(req.result);
    req.onerror = () => reject(req.error);
  });
  return dbp;
}
async function tx(store, mode, fn) {
  const d = await db();
  return new Promise((resolve, reject) => {
    const t = d.transaction(store, mode);
    const r = fn(t.objectStore(store));
    t.oncomplete = () => resolve(r && 'result' in r ? r.result : undefined);
    t.onerror = () => reject(t.error);
    t.onabort = () => reject(t.error);
  });
}
const putClip = (c) => tx('clips', 'readwrite', (s) => s.put(c));
const putBlob = (id, b) => tx('blobs', 'readwrite', (s) => s.put(b, id));
const getBlob = (id) => tx('blobs', 'readonly', (s) => s.get(id));
const allClips = async () => ((await tx('clips', 'readonly', (s) => s.getAll())) || []).sort((a, b) => b.start - a.start);
async function deleteClip(id) {
  await tx('clips', 'readwrite', (s) => s.delete(id));
  await tx('blobs', 'readwrite', (s) => s.delete(id));
}

// ---------------------------------------------------------------- state
let state = 'stopped';           // stopped | recording | paused
let stream = null;               // camera + mic
let recStream = null;            // what MediaRecorder records (canvas with overlay, or raw camera)
let recorder = null;
let segTimer = null;
let drawing = false;
let lastPos = null;
let watchId = null;
let wakeLock = null;
let audioCtx = null;
let eventWindows = [];           // [startMs, endMs] ranges to protect
let lastImpact = 0;
let lastSpeedWarn = 0;
let recStartedAt = 0;
let trip = null;                 // { id, start, points: [] }
let mime = '';
let restarting = false;

const video = $('#preview');
const canvas = $('#rec');
const ctx = canvas.getContext('2d');

// ---------------------------------------------------------------- UI helpers
function banner(text, warn = false, ms = 4000) {
  const el = document.createElement('div');
  el.className = 'banner' + (warn ? ' warn' : '');
  el.textContent = text;
  $('#banners').appendChild(el);
  setTimeout(() => el.remove(), ms);
}
const fmtTime = (s) => {
  s = Math.max(0, Math.round(s));
  const h = Math.floor(s / 3600), m = Math.floor(s / 60) % 60, sec = s % 60;
  return (h ? h + ':' + String(m).padStart(2, '0') : String(m).padStart(2, '0')) + ':' + String(sec).padStart(2, '0');
};
const fmtBytes = (b) => b > 1e9 ? (b / 1e9).toFixed(2) + ' GB' : b > 1e6 ? (b / 1e6).toFixed(0) + ' MB' : Math.ceil(b / 1e3) + ' KB';
const speedConv = (mps) => S.unit === 'mph' ? mps * 2.23694 : mps * 3.6;
const unitLabel = () => S.unit === 'mph' ? 'mph' : 'km/h';
const stamp = (d) => {
  const p = (n) => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}_${p(d.getHours())}-${p(d.getMinutes())}-${p(d.getSeconds())}`;
};

function render() {
  const rec = state === 'recording';
  $('#dot').className = 'dot' + (rec ? ' rec' : state === 'paused' ? ' paused' : '');
  $('#status').textContent = rec ? 'REC ' + fmtTime((Date.now() - recStartedAt) / 1000) : state === 'paused' ? 'PAUSED' : 'READY';
  $('#recBtn').classList.toggle('on', rec);
  $('#recBtn').setAttribute('aria-label', rec ? 'Stop recording' : 'Start recording');
  $('#saveBtn').classList.toggle('hidden', !rec);
  $('#pauseBtn').classList.toggle('hidden', !rec);
  $('#resumeBtn').classList.toggle('hidden', state !== 'paused');
  $('#camLabel').textContent = S.camera === 'user' ? 'CABIN CAM' : 'ROAD CAM';
  $('#unit').textContent = unitLabel();
  video.classList.toggle('mirror', S.camera === 'user');
}

// ---------------------------------------------------------------- camera
function pickMime() {
  if (!window.MediaRecorder) return '';
  for (const m of ['video/mp4;codecs=avc1', 'video/mp4', 'video/webm;codecs=vp9,opus', 'video/webm']) {
    if (MediaRecorder.isTypeSupported(m)) return m;
  }
  return '';
}

async function openCamera() {
  closeCamera();
  const h = S.quality === '1080' ? 1080 : 720;
  const w = h === 1080 ? 1920 : 1280;
  const constraints = {
    video: { facingMode: { ideal: S.camera }, width: { ideal: w }, height: { ideal: h }, frameRate: { ideal: 30 } },
    audio: S.audio ? { echoCancellation: false, noiseSuppression: false, autoGainControl: true } : false,
  };
  try {
    stream = await navigator.mediaDevices.getUserMedia(constraints);
  } catch (e) {
    if (S.audio) { // try again without the microphone
      stream = await navigator.mediaDevices.getUserMedia({ video: constraints.video, audio: false });
      banner('Microphone not allowed — recording video only', true);
    } else throw e;
  }
  video.srcObject = stream;
  await video.play().catch(() => {});
  stream.getVideoTracks().forEach((t) => {
    t.onended = () => { if (state === 'recording' && !document.hidden) recover('Camera stopped — restarting'); };
  });
  await waitForVideoSize();
  recStream = buildRecordStream();
}

function closeCamera() {
  drawing = false;
  if (recStream && recStream !== stream) recStream.getVideoTracks().forEach((t) => t.stop());
  if (stream) stream.getTracks().forEach((t) => t.stop());
  stream = null;
  recStream = null;
}

function waitForVideoSize() {
  return new Promise((resolve) => {
    if (video.videoWidth) return resolve();
    const t = setTimeout(resolve, 3000);
    video.onloadedmetadata = () => { clearTimeout(t); resolve(); };
  });
}

function buildRecordStream() {
  if (!S.overlay || !canvas.captureStream) return stream;
  canvas.width = video.videoWidth || 1280;
  canvas.height = video.videoHeight || 720;
  const out = canvas.captureStream(30);
  stream.getAudioTracks().forEach((t) => out.addTrack(t));
  drawing = true;
  requestAnimationFrame(drawFrame);
  return out;
}

function drawFrame() {
  if (!drawing) return;
  const w = video.videoWidth, h = video.videoHeight;
  if (w && h) {
    if (w !== canvas.width || h !== canvas.height) {
      // Phone rotated: start a new clip at the new size.
      canvas.width = w; canvas.height = h;
      if (state === 'recording') rollSegment();
    }
    ctx.drawImage(video, 0, 0, w, h);
    drawOverlay(w, h);
  }
  requestAnimationFrame(drawFrame);
}

let overlayLines = [];
function updateOverlayText() {
  const d = new Date();
  const p = (n) => String(n).padStart(2, '0');
  let l1 = `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}  ${p(d.getHours())}:${p(d.getMinutes())}:${p(d.getSeconds())}`;
  if (S.label) l1 += '  ' + S.label;
  const lines = [l1];
  if (lastPos) {
    let l2 = '';
    if (lastPos.coords.speed != null && lastPos.coords.speed >= 0) l2 += Math.round(speedConv(lastPos.coords.speed)) + ' ' + unitLabel() + '   ';
    l2 += lastPos.coords.latitude.toFixed(5) + ', ' + lastPos.coords.longitude.toFixed(5);
    lines.push(l2);
  }
  overlayLines = lines;
}

function drawOverlay(w, h) {
  if (!overlayLines.length) return;
  const fs = Math.max(14, Math.round(Math.min(w, h) * 0.032));
  ctx.font = `600 ${fs}px -apple-system, Helvetica, Arial, sans-serif`;
  const pad = fs * 0.4, lh = fs * 1.25;
  const tw = Math.max(...overlayLines.map((l) => ctx.measureText(l).width));
  const bh = lh * overlayLines.length + pad * 2;
  const x = Math.min(w, h) * 0.025, y = h - bh - x;
  ctx.fillStyle = 'rgba(0,0,0,0.4)';
  ctx.fillRect(x, y, tw + pad * 2, bh);
  ctx.fillStyle = '#fff';
  ctx.textBaseline = 'top';
  overlayLines.forEach((l, i) => ctx.fillText(l, x + pad, y + pad + i * lh + fs * 0.1));
}

// ---------------------------------------------------------------- recording segments
function startSegment() {
  if (!recStream) return;
  mime = mime || pickMime();
  const opts = { videoBitsPerSecond: S.quality === '1080' ? 6_000_000 : 3_000_000 };
  if (mime) opts.mimeType = mime;
  let r;
  try { r = new MediaRecorder(recStream, opts); } catch (e) { banner('This browser cannot record video: ' + e.message, true, 8000); return; }
  const chunks = [];
  const start = Date.now();
  r.ondataavailable = (e) => { if (e.data && e.data.size) chunks.push(e.data); };
  r.onstop = () => {
    if (chunks.length) saveVideo(new Blob(chunks, { type: r.mimeType || mime || 'video/mp4' }), start, Date.now() - start);
  };
  r.onerror = () => { if (state === 'recording') recover('Recording error — restarting'); };
  r.start(1000);
  recorder = r;
  clearTimeout(segTimer);
  segTimer = setTimeout(rollSegment, S.segment * 60_000);
}

function stopSegment() {
  clearTimeout(segTimer);
  if (recorder && recorder.state !== 'inactive') {
    try { recorder.requestData(); } catch {}
    try { recorder.stop(); } catch {}
  }
  recorder = null;
}

function rollSegment() {
  stopSegment();
  if (state === 'recording') startSegment();
}

async function saveVideo(blob, start, duration) {
  const id = 'v_' + start + '_' + Math.random().toString(36).slice(2, 6);
  const ext = blob.type.includes('mp4') ? 'mp4' : 'webm';
  const locked = eventWindows.some(([a, b]) => start <= b && start + duration >= a);
  const clip = { id, kind: 'video', camera: S.camera, start, duration: duration / 1000, size: blob.size, locked,
    name: `${stamp(new Date(start))}_${S.camera === 'user' ? 'cabin' : 'road'}.${ext}`, type: blob.type };
  try {
    await putBlob(id, blob);
    await putClip(clip);
  } catch (e) {
    banner('Phone storage is full — deleting old clips', true);
    await enforceLimit(true);
    try { await putBlob(id, blob); await putClip(clip); } catch { banner('Could not save clip: storage full', true, 8000); }
  }
  enforceLimit();
}

async function enforceLimit(aggressive = false) {
  const clips = await allClips();
  let total = clips.reduce((t, c) => t + c.size, 0);
  const max = S.limit * 1e9;
  const old = clips.filter((c) => !c.locked && c.kind === 'video').sort((a, b) => a.start - b.start);
  let removed = 0;
  for (const c of old) {
    if (total <= max && !(aggressive && removed < 3)) break;
    await deleteClip(c.id);
    total -= c.size;
    removed++;
  }
}

// ---------------------------------------------------------------- start / pause / stop
async function start() {
  if (state === 'recording') return;
  unlockAudio();
  enableMotion();
  startGPS();
  try {
    if (!stream || !stream.active) await openCamera();
  } catch (e) {
    banner('Camera access is needed. Allow it in Settings › Safari › Camera (or for this app).', true, 9000);
    return;
  }
  state = 'recording';
  recStartedAt = Date.now();
  localStorage.setItem('dashcam.want', '1');
  if (!trip) trip = { id: 't_' + Date.now(), start: Date.now(), points: [] };
  updateOverlayText();
  startSegment();
  requestWake();
  render();
}

function pause() {
  if (state !== 'recording') return;
  state = 'paused';
  stopSegment();
  localStorage.removeItem('dashcam.want');
  releaseWake();
  render();
}

async function stop() {
  if (state === 'stopped') return;
  state = 'stopped';
  stopSegment();
  localStorage.removeItem('dashcam.want');
  releaseWake();
  await saveTrip(true);
  trip = null;
  render();
}

async function recover(message) {
  if (restarting) return;
  restarting = true;
  banner(message, true);
  stopSegment();
  try { await openCamera(); if (state === 'recording') startSegment(); }
  catch { banner('Could not restart the camera. Tap record again.', true, 8000); }
  restarting = false;
}

// iPhone stops the camera for web apps when hidden. Save what we have, and resume on return.
document.addEventListener('visibilitychange', async () => {
  if (document.hidden) {
    if (state === 'recording') { stopSegment(); saveTrip(false); }
    return;
  }
  if (state === 'recording' || (localStorage.getItem('dashcam.want') && S.resume && state !== 'paused')) {
    state = 'recording';
    if (!recStartedAt) recStartedAt = Date.now();
    restarting = true;
    try {
      const live = stream && stream.getVideoTracks().some((t) => t.readyState === 'live' && !t.muted);
      if (!live) await openCamera();
      startSegment();
      requestWake();
      banner('Recording resumed');
    } catch { banner('Tap record to restart the camera', true); state = 'paused'; }
    restarting = false;
    render();
  }
});
window.addEventListener('pagehide', () => { if (state === 'recording') stopSegment(); });

// ---------------------------------------------------------------- keep screen awake
async function requestWake() {
  try { if ('wakeLock' in navigator && !wakeLock) { wakeLock = await navigator.wakeLock.request('screen'); wakeLock.onrelease = () => { wakeLock = null; }; } } catch {}
}
function releaseWake() { try { wakeLock && wakeLock.release(); } catch {} wakeLock = null; }

// ---------------------------------------------------------------- GPS & route log
function startGPS() {
  if (watchId != null || !navigator.geolocation) return;
  watchId = navigator.geolocation.watchPosition((pos) => {
    lastPos = pos;
    $('#gpsPill').classList.remove('hidden');
    const sp = pos.coords.speed;
    if (sp != null && sp >= 0) {
      const v = speedConv(sp);
      $('#speed').textContent = Math.round(v);
      if (S.limitSpeed > 0 && v > S.limitSpeed && Date.now() - lastSpeedWarn > 15000) {
        lastSpeedWarn = Date.now();
        beep(880, 0.25); setTimeout(() => beep(880, 0.25), 350);
        banner(`Over ${S.limitSpeed} ${unitLabel()}`, true);
      }
    } else {
      $('#speed').textContent = '--';
    }
    if (trip && state !== 'stopped') trip.points.push([pos.coords.latitude, pos.coords.longitude, Math.max(0, sp || 0), pos.timestamp]);
  }, () => {}, { enableHighAccuracy: true, maximumAge: 0, timeout: 20000 });
}

function tripStats(points) {
  let dist = 0, top = 0;
  for (let i = 0; i < points.length; i++) {
    top = Math.max(top, points[i][2]);
    if (i) dist += haversine(points[i - 1], points[i]);
  }
  return { dist, top };
}
function haversine(a, b) {
  const R = 6371000, r = Math.PI / 180;
  const dLat = (b[0] - a[0]) * r, dLon = (b[1] - a[1]) * r;
  const x = Math.sin(dLat / 2) ** 2 + Math.cos(a[0] * r) * Math.cos(b[0] * r) * Math.sin(dLon / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(x));
}

async function saveTrip(final) {
  if (!trip || trip.points.length < 2) return;
  const gpx = '<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.0" creator="DashCam" xmlns="http://www.topografix.com/GPX/1/0"><trk><trkseg>\n' +
    trip.points.map((p) => `<trkpt lat="${p[0].toFixed(6)}" lon="${p[1].toFixed(6)}"><time>${new Date(p[3]).toISOString()}</time><speed>${p[2].toFixed(2)}</speed></trkpt>`).join('\n') +
    '\n</trkseg></trk></gpx>\n';
  const blob = new Blob([gpx], { type: 'application/gpx+xml' });
  const stats = tripStats(trip.points);
  const last = trip.points[trip.points.length - 1];
  await putBlob(trip.id, blob);
  await putClip({ id: trip.id, kind: 'trip', start: trip.start, duration: (last[3] - trip.start) / 1000, size: blob.size, locked: true,
    name: `${stamp(new Date(trip.start))}_route.gpx`, type: blob.type, dist: stats.dist, top: stats.top, final });
}

// ---------------------------------------------------------------- crash detection
let motionOn = false;
function enableMotion() {
  if (motionOn || !window.DeviceMotionEvent) return;
  const attach = () => { motionOn = true; window.addEventListener('devicemotion', onMotion); };
  if (typeof DeviceMotionEvent.requestPermission === 'function') {
    DeviceMotionEvent.requestPermission().then((r) => { if (r === 'granted') attach(); }).catch(() => {});
  } else attach();
}
function onMotion(e) {
  const limit = CRASH_G[S.crash];
  if (!limit || state !== 'recording') return;
  const a = e.acceleration;
  if (!a || a.x == null) return;
  const g = Math.hypot(a.x, a.y, a.z) / 9.81;
  if (g >= limit && Date.now() - lastImpact > 10000) {
    lastImpact = Date.now();
    saveEvent(`Impact ${g.toFixed(1)}g detected`);
    if (g >= Math.max(3, limit * 1.5)) showCrash(g);
  }
}

async function saveEvent(reason) {
  const now = Date.now();
  const win = [now - 60_000, now + 30_000];
  eventWindows.push(win);
  eventWindows = eventWindows.filter(([, b]) => b > now - 900_000);
  for (const c of await allClips()) {
    if (c.kind === 'video' && !c.locked && c.start <= win[1] && c.start + c.duration * 1000 >= win[0]) {
      c.locked = true;
      await putClip(c);
    }
  }
  if (navigator.vibrate) navigator.vibrate(200);
  beep(660, 0.15);
  banner(reason + ' — last 60s + next 30s saved');
}

let crashTimer = null;
function showCrash(g) {
  $('#crashText').textContent = `Impact of ${g.toFixed(1)}g. The recording has been saved.`;
  $('#crash').classList.remove('hidden');
  beep(1000, 0.4);
  const hasSOS = !!S.sos.trim();
  $('#sosBtn').classList.toggle('hidden', !hasSOS);
  let left = 30;
  clearInterval(crashTimer);
  const tick = () => {
    $('#crashCount').textContent = hasSOS ? `Opening an SOS text in ${left}s` : 'Add an emergency contact in Settings to enable SOS texts.';
    if (hasSOS && left <= 0) { clearInterval(crashTimer); sendSOS(); }
    left--;
  };
  tick();
  crashTimer = setInterval(tick, 1000);
}
function sendSOS() {
  let text = 'SOS: My DashCam detected a possible car crash.';
  if (lastPos) text += ` My location: https://maps.apple.com/?ll=${lastPos.coords.latitude.toFixed(6)},${lastPos.coords.longitude.toFixed(6)}`;
  location.href = `sms:${encodeURIComponent(S.sos.trim())}&body=${encodeURIComponent(text)}`;
}
$('#okBtn').onclick = () => { clearInterval(crashTimer); $('#crash').classList.add('hidden'); };
$('#sosBtn').onclick = () => { clearInterval(crashTimer); sendSOS(); };

// ---------------------------------------------------------------- sounds
function unlockAudio() {
  try { audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)(); audioCtx.resume(); } catch {}
}
function beep(freq, secs) {
  if (!audioCtx) return;
  const o = audioCtx.createOscillator(), g = audioCtx.createGain();
  o.frequency.value = freq; g.gain.value = 0.2;
  o.connect(g); g.connect(audioCtx.destination);
  o.start(); o.stop(audioCtx.currentTime + secs);
}

// ---------------------------------------------------------------- controls
$('#recBtn').onclick = () => {
  if (state === 'recording') {
    if (confirm('Stop recording?\n\nDashCam keeps recording until you stop it. (Tip: use Pause for a short break.)')) stop();
  } else start();
};
$('#pauseBtn').onclick = pause;
$('#resumeBtn').onclick = start;
$('#saveBtn').onclick = () => saveEvent('Clip saved');
$('#flipBtn').onclick = async () => {
  S.camera = S.camera === 'user' ? 'environment' : 'user';
  saveSettings();
  const wasRec = state === 'recording';
  stopSegment();
  try { await openCamera(); if (wasRec) startSegment(); } catch { banner('Could not switch camera', true); }
  render();
};
$('#dimBtn').onclick = () => $('#dim').classList.remove('hidden');
$('#dim').onclick = () => $('#dim').classList.add('hidden');

document.querySelectorAll('[data-close]').forEach((b) => (b.onclick = () => b.closest('.sheet').classList.add('hidden')));
document.querySelectorAll('.sheet').forEach((s) => s.addEventListener('click', (e) => { if (e.target === s) s.classList.add('hidden'); }));

// ---------------------------------------------------------------- recordings sheet
let filter = 'all';
$('#clipsBtn').onclick = () => { $('#clipsSheet').classList.remove('hidden'); renderClips(); };
$('#filter').onclick = (e) => {
  const f = e.target.dataset.f; if (!f) return;
  filter = f;
  document.querySelectorAll('#filter button').forEach((b) => b.classList.toggle('on', b.dataset.f === f));
  renderClips();
};

async function renderClips() {
  const clips = await allClips();
  const total = clips.reduce((t, c) => t + c.size, 0);
  const saved = clips.filter((c) => c.locked && c.kind === 'video');
  let quota = '';
  try { const est = await navigator.storage.estimate(); if (est.quota) quota = fmtBytes(est.quota - est.usage) + ' free for DashCam'; } catch {}
  $('#storageInfo').innerHTML = `<div><span>Used</span><b>${fmtBytes(total)}</b></div>
    <div><span>Saved clips (kept)</span><b>${saved.length}</b></div>
    <div><span>Loop limit</span><b>${S.limit} GB</b></div>` + (quota ? `<div><span>Space</span><b>${quota}</b></div>` : '');
  const list = clips.filter((c) => filter === 'all' || (filter === 'saved' ? c.locked && c.kind === 'video' : c.kind === 'trip'));
  const el = $('#clipList');
  el.innerHTML = '';
  if (!list.length) { el.innerHTML = '<p class="note" style="text-align:center;margin-top:30px">No recordings yet.</p>'; return; }
  let day = '';
  let group = null;
  for (const c of list) {
    const d = new Date(c.start);
    const label = d.toLocaleDateString(undefined, { weekday: 'long', month: 'short', day: 'numeric' });
    if (label !== day) {
      day = label;
      const t = document.createElement('div'); t.className = 'gtitle'; t.textContent = label; el.appendChild(t);
      group = document.createElement('div'); group.className = 'group'; el.appendChild(group);
    }
    const row = document.createElement('button');
    row.className = 'clip';
    const icon = c.kind === 'trip' ? '🗺️' : c.camera === 'user' ? '🧑' : '🚗';
    const sub = c.kind === 'trip'
      ? `Route · ${(S.unit === 'mph' ? c.dist / 1609.34 : c.dist / 1000).toFixed(1)} ${S.unit === 'mph' ? 'mi' : 'km'} · top ${Math.round(speedConv(c.top))} ${unitLabel()}`
      : `${c.camera === 'user' ? 'Cabin' : 'Road'} · ${fmtTime(c.duration)} · ${fmtBytes(c.size)}`;
    row.innerHTML = `<span class="ico">${icon}</span><span class="meta" style="text-align:left"><div>${d.toLocaleTimeString()}</div><div>${sub}</div></span>
      ${c.locked && c.kind === 'video' ? '<span class="tag">🔒</span>' : ''}`;
    row.onclick = () => openClip(c.id);
    group.appendChild(row);
  }
}

let playerURL = null;
async function openClip(id) {
  const c = (await allClips()).find((x) => x.id === id);
  if (!c) return;
  const blob = await getBlob(id);
  if (playerURL) URL.revokeObjectURL(playerURL);
  playerURL = blob ? URL.createObjectURL(blob) : null;
  $('#clipTitle').textContent = new Date(c.start).toLocaleString();
  const body = $('#clipBody');
  body.innerHTML = '';
  if (c.kind === 'video' && playerURL) {
    const v = document.createElement('video');
    v.className = 'player'; v.controls = true; v.playsInline = true; v.src = playerURL;
    body.appendChild(v);
  } else if (c.kind === 'trip') {
    const p = document.createElement('p');
    p.className = 'note';
    p.textContent = `Distance ${(S.unit === 'mph' ? c.dist / 1609.34 : c.dist / 1000).toFixed(1)} ${S.unit === 'mph' ? 'mi' : 'km'}, top speed ${Math.round(speedConv(c.top))} ${unitLabel()}, ${fmtTime(c.duration)} long. Share the GPX file to open the route in Google Earth or a maps app.`;
    body.appendChild(p);
  }
  const add = (label, cls, fn) => { const b = document.createElement('button'); b.className = 'btn ' + cls; b.textContent = label; b.onclick = fn; body.appendChild(b); };
  add('Share · Save to Photos / Files / Drive / OneDrive', 'blue', () => shareClips([c]));
  if (c.kind === 'video') {
    add(c.locked ? 'Allow auto-delete' : 'Save (never auto-delete)', '', async () => { c.locked = !c.locked; await putClip(c); openClip(c.id); renderClips(); });
  }
  add('Delete', 'red', async () => {
    if (!confirm('Delete this recording?')) return;
    await deleteClip(c.id);
    $('#clipSheet').classList.add('hidden');
    renderClips();
  });
  $('#clipSheet').classList.remove('hidden');
}

async function shareClips(clips) {
  const files = [];
  for (const c of clips) {
    const b = await getBlob(c.id);
    if (b) files.push(new File([b], c.name, { type: c.type || b.type }));
  }
  if (!files.length) return banner('Nothing to share');
  if (navigator.canShare && navigator.canShare({ files })) {
    try { await navigator.share({ files, title: 'DashCam' }); } catch (e) { if (e.name !== 'AbortError') banner('Share failed: ' + e.message, true); }
  } else {
    for (const f of files) { // fallback: download
      const a = document.createElement('a'); a.href = URL.createObjectURL(f); a.download = f.name; a.click();
    }
  }
}
$('#backupBtn').onclick = async () => {
  const clips = (await allClips()).filter((c) => c.locked);
  if (!clips.length) return banner('No saved clips yet. Tap the 🔒 button while recording to save one.');
  shareClips(clips);
};

// ---------------------------------------------------------------- settings sheet
const fields = { quality: 's_quality', segment: 's_segment', audio: 's_audio', overlay: 's_overlay', label: 's_label', resume: 's_resume',
  limit: 's_limit', crash: 's_crash', unit: 's_unit', limitSpeed: 's_limitSpeed', sos: 's_sos' };
$('#setBtn').onclick = () => {
  for (const [k, id] of Object.entries(fields)) {
    const el = document.getElementById(id);
    if (el.type === 'checkbox') el.checked = !!S[k]; else el.value = S[k];
  }
  $('#setSheet').classList.remove('hidden');
};
for (const [k, id] of Object.entries(fields)) {
  const el = document.getElementById(id);
  el.addEventListener('change', async () => {
    const v = el.type === 'checkbox' ? el.checked : el.type === 'number' || ['segment', 'limit'].includes(k) ? Number(el.value) : el.value;
    S[k] = v;
    saveSettings();
    render();
    if (['quality', 'audio', 'overlay'].includes(k) && stream) {
      const wasRec = state === 'recording';
      stopSegment();
      try { await openCamera(); if (wasRec) startSegment(); } catch {}
    }
    if (k === 'segment' && state === 'recording') rollSegment();
    if (k === 'limit') enforceLimit();
  });
}
$('#version').textContent = 'DashCam web ' + VERSION;

// ---------------------------------------------------------------- every second
setInterval(() => {
  updateOverlayText();
  if (state === 'recording') {
    render();
    // Watchdog: recorder or camera died while on screen → restart.
    if (!document.hidden && !restarting) {
      const dead = !recorder || recorder.state === 'inactive' || !stream || stream.getVideoTracks().every((t) => t.readyState === 'ended');
      if (dead) recover('Recording stalled — restarting');
    }
  }
}, 1000);
setInterval(() => { if (state === 'recording') saveTrip(false); }, 30_000);

// ---------------------------------------------------------------- boot
const standalone = window.matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
async function boot() {
  render();
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});
  try { navigator.storage && navigator.storage.persist && navigator.storage.persist(); } catch {}
  const isIOS = /iPhone|iPad|iPod/.test(navigator.userAgent);
  if (!standalone && isIOS) {
    $('#install').classList.remove('hidden');
    $('#enterBtn').textContent = 'Use it in Safari for now';
  } else if (!localStorage.getItem('dashcam.welcomed')) {
    $('#install').classList.remove('hidden');
    $('#installSteps').classList.add('hidden');
    $('#permNote').textContent = 'DashCam will ask for Camera, Microphone, Location and Motion. Everything stays on this phone.';
  } else {
    afterEnter();
  }
}
$('#enterBtn').onclick = () => {
  localStorage.setItem('dashcam.welcomed', '1');
  $('#install').classList.add('hidden');
  afterEnter(true);
};
async function afterEnter(fromTap) {
  if (localStorage.getItem('dashcam.want') && S.resume) {
    // The app was closed while recording. Resume right away (motion sensor needs a tap on iPhone).
    await start();
    banner('Recording resumed automatically');
  } else {
    try { await openCamera(); } catch { if (fromTap) banner('Allow camera access to use DashCam', true, 8000); }
  }
}
boot();
