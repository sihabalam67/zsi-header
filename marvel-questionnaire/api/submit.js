import { put } from '@vercel/blob';

// Saves one snapshot of a questionnaire response. Every save is a new, uniquely named blob,
// so the results page always reads the latest version without CDN caching issues.
export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ error: 'POST only' });
  try {
    const body = typeof req.body === 'string' ? JSON.parse(req.body) : req.body || {};
    const id = String(body.id || '').replace(/[^a-zA-Z0-9_-]/g, '').slice(0, 40);
    if (!id) return res.status(400).json({ error: 'Missing id' });
    const answers = body.answers && typeof body.answers === 'object' ? body.answers : {};
    const raw = JSON.stringify(answers);
    if (raw.length > 200000) return res.status(413).json({ error: 'Too large' });
    const record = {
      id,
      status: body.status === 'submitted' ? 'submitted' : 'in_progress',
      step: Number(body.step) || 0,
      answers,
      savedAt: new Date().toISOString(),
      userAgent: String(req.headers['user-agent'] || '').slice(0, 200),
    };
    await put(`responses/${id}/${Date.now()}.json`, JSON.stringify(record), {
      access: 'public',
      addRandomSuffix: true,
      contentType: 'application/json',
    });
    return res.status(200).json({ ok: true, savedAt: record.savedAt });
  } catch (e) {
    console.error(e);
    return res.status(500).json({ error: 'Could not save' });
  }
}
