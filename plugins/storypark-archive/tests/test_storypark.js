// Run: node plugins/storypark-archive/tests/test_storypark.js
// Runs the page script against a made-up Storypark. No network, no real data.
const fs = require('fs'), path = require('path'), assert = require('assert');
const media = (id, type, save = true) => ({ id, content_type: type, original_url: type.startsWith('image') ? 'o' + id : 'denied', resized_url: 'r' + id, file_size: 5, permissions: { save } });
const stories = [
  { id: '1', date: '2026-12-14', display_subtitle_prefix: 'Individual story for', title: 'Mia: a "party"?', media: [media(1, 'image/jpeg'), media(2, 'video/mp4'), media(9, 'image/jpeg', false)] },
  { id: '2', date: '2026-11-01', display_subtitle_prefix: 'Group story for', title: 'Painting 🥳 '.repeat(9), display_content: 'Mia and <b>friends</b>', media: [media(3, 'image/jpeg')] },
  { id: '3', date: '2026-10-01', display_subtitle_prefix: 'Group story for', title: 'Miami beach day', media: [] },
];
const store = {};
global.localStorage = { getItem: k => store[k] ?? null, setItem: (k, v) => { store[k] = v; }, removeItem: k => { delete store[k]; } };
global.window = global;
global.document = { querySelectorAll: () => [{ getAttribute: () => '/children/99/routines' }] };
const res = (body, type, status = 200) => new Response(body, { status, headers: { 'content-type': type } });
const json = o => res(JSON.stringify(o), 'application/json');
global.fetch = async u => {
  if (u.includes('page_token=B')) return json({ stories: stories.slice(2), next_page_token: null });
  if (u.includes('/stories?')) return json({ stories: stories.slice(0, 2), next_page_token: 'B' });
  if (u.startsWith('/api')) return json({ story: stories.find(s => u.endsWith('/' + s.id)) });
  if (['denied', 'o3', 'r3'].includes(u)) return res('no', 'application/xml', 403);
  return res('DATA' + u, u[0] === 'r' ? 'video/mp4' : 'image/jpeg');
};
(0, eval)(fs.readFileSync(path.join(__dirname, '../skills/storypark-archive/scripts/storypark.js'), 'utf8'));
const until = async phase => {
  for (let i = 0; i < 400; i++) {
    const s = JSON.parse(SP.status());
    if (s.error) throw new Error(s.error);
    if (s.phase === phase) return s;
    await new Promise(r => setTimeout(r, 50));
  }
  throw new Error('timed out waiting for ' + phase);
};
(async () => {
  SP.scan('Mia'); await until('scanned');
  for (const k of ['individual', 'named', 'group']) assert.equal(SP.plan([k]).stories, 1, k);
  SP.run('Mia', ['individual', 'named'], null, null, { dry: true });
  const s = await until('finished');
  assert.equal(s.failed, 2); // one not saveable, one broken upload
  const buf = Buffer.from(await SP.last.arrayBuffer()), txt = buf.toString('utf8');
  assert.equal(buf.readUInt32LE(0), 0x04034b50);
  assert.equal(buf.readUInt16LE(buf.length - 12), 4); // photo, video, two story pages
  assert(txt.includes('Individual stories/2026-12/2026-12-14 Mia a party (1)/2026-12-14_1_01.jpg'));
  assert(txt.includes('2026-12-14_1_02.mp4') && !txt.includes('2026-12-14_1_03'));
  assert(txt.includes('Mia and &lt;b&gt;friends') && !txt.includes('\ufffd('));
  assert.equal(SP.plan(['individual', 'named']).stories, 2, 'nothing marked before confirm');
  SP.confirm();
  assert.equal(SP.plan(['individual', 'named']).stories, 0, 'skipped after confirm');
  if (process.argv[2]) fs.writeFileSync(process.argv[2], buf);
  console.log('ok');
})().catch(e => { console.error(e); process.exit(1); });
