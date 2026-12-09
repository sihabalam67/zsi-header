import { list } from '@vercel/blob';

// Returns the latest snapshot of every response. Protected by the ADMIN_KEY environment variable.
export default async function handler(req, res) {
  const key = String(req.query.key || '');
  if (!process.env.ADMIN_KEY || key !== process.env.ADMIN_KEY) return res.status(401).json({ error: 'Unauthorized' });
  try {
    const blobs = [];
    let cursor;
    do {
      const page = await list({ prefix: 'responses/', cursor, limit: 1000 });
      blobs.push(...page.blobs);
      cursor = page.hasMore ? page.cursor : undefined;
    } while (cursor);
    const latest = {};
    const counts = {};
    for (const b of blobs) {
      const id = b.pathname.split('/')[1];
      counts[id] = (counts[id] || 0) + 1;
      if (id.startsWith("livetest")) continue;
      if (!latest[id] || new Date(b.uploadedAt) > new Date(latest[id].uploadedAt)) latest[id] = b;
    }
    const records = await Promise.all(Object.values(latest).map(async (b) => {
      try { const r = await fetch(b.url, { cache: 'no-store' }); const j = await r.json(); j.saves = counts[j.id] || 1; return j; } catch { return null; }
    }));
    const out = records.filter(Boolean).sort((a, b) => b.savedAt.localeCompare(a.savedAt));
    return res.status(200).json({ responses: out });
  } catch (e) {
    console.error(e);
    return res.status(500).json({ error: 'Could not load responses' });
  }
}
