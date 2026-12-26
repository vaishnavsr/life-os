window.SP = (() => {
  const S = { phase: 'idle', done: 0, total: 0, failed: [], zips: [], error: null };
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const link = [...document.querySelectorAll('a[href*="/children/"][href$="/routines"]')]
    .map(a => a.getAttribute('href')).find(Boolean);
  const childId = link && link.split('/')[2];
  const KEY = 'sp_saved_' + childId;
  const saved = () => { try { return new Set(JSON.parse(localStorage.getItem(KEY) || '[]')); } catch { return new Set(); } };
  const getJSON = async u => {
    for (let i = 0; ; i++) {
      const r = await fetch(u, { credentials: 'same-origin' });
      if (r.ok) return r.json();
      if (r.status === 401 || i >= 3) throw new Error('HTTP ' + r.status + (r.status === 401 ? ' - signed out' : ''));
      await sleep(2000 * (i + 1));
    }
  };
  const isInd = s => /^individual/i.test(s.display_subtitle_prefix || '');
  const bg = f => { S.error = null; f().catch(e => { S.phase = 'error'; S.error = e.message; }); return 'started'; };
  let stories = [], queue = [], pending = [];

  const scan = childName => bg(async () => {
    if (!childId) throw new Error('No child id - open the child\'s Stories page first');
    S.phase = 'listing'; stories = []; let tok = null; const seen = new Set();
    do {
      const p = await getJSON(`/api/v3/children/${childId}/stories?sort_by=updated_at&story_type=all` + (tok ? '&page_token=' + tok : ''));
      const fresh = p.stories.filter(s => !seen.has(s.id));
      if (!fresh.length) break;
      fresh.forEach(s => { seen.add(s.id); stories.push(s); });
      tok = p.next_page_token; await sleep(300);
    } while (tok);
    S.phase = 'reading'; S.done = 0; S.total = stories.length;
    const re = new RegExp('(^|[^\\p{L}])' + childName.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '($|[^\\p{L}])', 'iu');
    for (const s of stories) {
      const d = await getJSON('/api/v3/stories/' + s.id);
      s.full = d.story || d;
      s.kind = isInd(s) ? 'individual' : re.test((s.full.title || '') + ' ' + (s.full.display_content || '')) ? 'named' : 'group';
      S.done++; await sleep(200);
    }
    S.phase = 'scanned';
  });

  const pick = (kinds, from, to) => {
    const have = saved();
    return stories.filter(s => kinds.includes(s.kind) && (!from || s.date >= from) && (!to || s.date <= to) && !have.has(s.id));
  };
  const plan = (kinds, from, to) => {
    const q = pick(kinds, from, to), m = q.flatMap(s => s.media || []);
    return { stories: q.length, files: m.length, approxMB: Math.round(m.reduce((a, x) => a + (x.file_size || 0), 0) / 1e6) };
  };

  const T = new Uint32Array(256).map((_, n) => { for (let k = 0; k < 8; k++) n = n & 1 ? 0xEDB88320 ^ (n >>> 1) : n >>> 1; return n; });
  const crc = b => { let c = ~0; for (let i = 0; i < b.length; i++) c = T[(c ^ b[i]) & 255] ^ (c >>> 8); return ~c >>> 0; };
  const zip = files => {
    const parts = [], cd = []; let off = 0;
    for (const f of files) {
      const n = new TextEncoder().encode(f.name), [y, m, d] = f.date.split('-').map(Number);
      const h = new DataView(new ArrayBuffer(26));
      h.setUint16(0, 20, true); h.setUint16(2, 0x800, true); h.setUint16(6, 12 << 11, true);
      h.setUint16(8, ((y - 1980) << 9) | (m << 5) | d, true); h.setUint32(10, f.crc, true);
      h.setUint32(14, f.size, true); h.setUint32(18, f.size, true); h.setUint16(22, n.length, true);
      const hb = new Uint8Array(h.buffer), tail = new DataView(new ArrayBuffer(14));
      tail.setUint32(10, off, true);
      parts.push(new Uint8Array([80, 75, 3, 4]), hb, n, f.data);
      cd.push(new Uint8Array([80, 75, 1, 2, 20, 0]), hb, new Uint8Array(tail.buffer), n);
      off += 30 + n.length + f.size;
    }
    const size = cd.reduce((a, x) => a + x.length, 0), e = new DataView(new ArrayBuffer(22));
    e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true); e.setUint16(10, files.length, true);
    e.setUint32(12, size, true); e.setUint32(16, off, true);
    return new Blob([...parts, ...cd, e.buffer], { type: 'application/zip' });
  };
  const entry = async (name, date, blob) => {
    const b = new Uint8Array(await blob.arrayBuffer());
    return { name, date, size: b.length, crc: crc(b), data: blob };
  };

  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const html = (s, names) => {
    const f = s.full;
    return `<!doctype html><meta charset="utf-8"><title>${esc(f.title)}</title><style>body{font:17px/1.6 system-ui;max-width:760px;margin:40px auto;padding:0 16px}img,video{max-width:100%;margin:8px 0}small{color:#666}</style>` +
      `<h1>${esc(f.title || 'Untitled')}</h1><small>${esc(s.date)} - ${esc(f.user?.display_name || f.user?.name || '')} ${esc(f.group_name || '')}</small>` +
      `<p style="white-space:pre-wrap">${esc(f.display_content)}</p>` +
      ((f.learning_tags || []).length ? `<h3>Learning tags</h3><ul>${f.learning_tags.map(t => `<li>${esc(t.name || t.title)}</li>`).join('')}</ul>` : '') +
      names.map(n => /\.(mp4|mov)$/i.test(n) ? `<video controls src="${esc(n)}"></video>` : `<img src="${esc(n)}">`).join('');
  };
  // Photos: original. Videos: only Storypark's converted MP4 (resized_url) is served.
  const grab = async m => {
    const vid = /^video/.test(m.content_type);
    let why = '';
    for (const u of vid ? [m.resized_url] : [m.original_url, m.resized_url]) {
      if (!u) continue;
      for (let i = 0; i < 3; i++) {
        try {
          const r = await fetch(u, { credentials: 'include' });
          const type = r.headers.get('content-type') || '';
          if (r.ok && /^(image|video)\//.test(type)) return { blob: await r.blob(), type };
          why = 'HTTP ' + r.status; if (r.status === 403 || r.status === 404) break;
        } catch (e) { why = e.message; }
        await sleep(1500 * (i + 1));
      }
    }
    throw new Error(why || 'no link');
  };
  const EXT = { 'image/jpeg': 'jpg', 'image/png': 'png', 'image/gif': 'gif', 'image/webp': 'webp', 'image/heic': 'heic', 'video/mp4': 'mp4', 'video/quicktime': 'mov' };
  const clean = t => [...(t || 'Untitled').replace(/[<>:"/\\|?*\x00-\x1f]/g, ' ').replace(/\s+/g, ' ').trim()].slice(0, 60).join('').replace(/[. ]+$/, '') || 'Untitled';

  const run = (label, kinds, from, to, { maxMB = 300, dry = false } = {}) => bg(async () => {
    queue = pick(kinds, from, to); pending = [];
    S.phase = 'downloading'; S.failed = []; S.zips = []; S.done = 0;
    S.total = queue.reduce((a, s) => a + (s.media || []).length, 0);
    let files = [], bytes = 0;
    const flush = async () => {
      if (!files.length) return;
      const b = zip(files), name = `Storypark-${clean(label)}-${new Date().toLocaleDateString('en-CA')}-part${S.zips.length + 1}.zip`;
      S.zips.push({ name, MB: +(b.size / 1e6).toFixed(1), files: files.length }); SP.last = b;
      if (!dry) { const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = name; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 120000); await sleep(3000); }
      files = []; bytes = 0;
    };
    for (const s of queue) {
      const dir = `${s.kind === 'individual' ? 'Individual stories' : s.kind === 'named' ? 'Group stories naming ' + clean(label) : 'Group stories to sort'}/${s.date.slice(0, 7)}/${s.date} ${clean(s.full.title)} (${s.id})/`;
      const f = await getJSON('/api/v3/stories/' + s.id); s.full = f.story || f; // fresh links
      const names = []; let retry = false, i = 0;
      for (const m of s.full.media || s.media || []) {
        i++;
        if (m.permissions && m.permissions.save === false) { S.failed.push([s.date, clean(s.full.title), i, 'saving not allowed']); S.done++; continue; }
        try {
          const g = await grab(m), n = `${s.date}_${s.id}_${String(i).padStart(2, '0')}.${EXT[g.type.split(';')[0]] || 'bin'}`;
          files.push(await entry(dir + n, s.date, g.blob)); names.push(n); bytes += g.blob.size;
        } catch (e) { S.failed.push([s.date, clean(s.full.title), i, e.message]); if (!/HTTP 40[34]/.test(e.message)) retry = true; }
        S.done++; await sleep(150);
      }
      files.push(await entry(dir + 'story.html', s.date, new Blob([html(s, names)])));
      if (!retry) pending.push(s.id);
      if (bytes > maxMB * 1e6) await flush();
    }
    await flush(); S.phase = 'finished';
  });
  // Call only once the zip files are confirmed to exist; until then a rerun fetches them again.
  const confirm = () => { const h = saved(); pending.forEach(i => h.add(i)); localStorage.setItem(KEY, JSON.stringify([...h])); const n = pending.length; pending = []; return n + ' stories marked saved'; };
  const reset = () => { localStorage.removeItem(KEY); return 'cleared'; };
  const status = () => JSON.stringify({ ...S, failed: S.failed.length });
  const failures = (o = 0) => JSON.stringify(S.failed.slice(o, o + 12));
  const counts = () => JSON.stringify(['individual', 'named', 'group'].map(k => [k, plan([k])]));
  return { scan, plan, run, confirm, reset, status, failures, counts };
})();
