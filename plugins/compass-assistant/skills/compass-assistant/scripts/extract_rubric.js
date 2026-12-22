// Compass Assistant: read learning-task rubrics from a child's Compass profile page.
// Run in the page context of https://<school>.compass.education/Records/UserNew.aspx?userId=<id>#learningTasks
// (with the browser's JavaScript tool). Read-only: it only opens and closes task windows.
//
// Usage, in two calls:
//   1) Paste this file, then:   await compassGrabAll(<childUserId>, [<taskIdsToSkip>])
//      -> stores results in localStorage "__ca_res" and returns a one-line status.
//      Long runs may outlast the tool's time limit; call it again and it resumes.
//   2) compassDumpAsText()  -> replaces the page body with a plain-text dump to read with
//      the page-text tool (the JavaScript tool truncates long values). Reload afterwards.
//
// Dump format (read by scripts/make_rubric_pdfs.py):
//   @@TASK <id> :: <name>
//   @@LEVELS <level 1> ~ <level 2> ~ ...
//   @@COMMENT <teacher comments, if any>
//   @@CRIT <criterion text>
//   [X] <level> ~ <descriptor>     (X = the highlighted cell, the teacher's assessment)
//   [ ] <level> ~ <descriptor>

(() => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const waitFor = async (fn, ms = 8000) => { const t0 = Date.now(); while (Date.now() - t0 < ms) { const v = fn(); if (v) return v; await sleep(250); } return null; };
  const visible = e => e && e.offsetParent !== null;
  const norm = s => (s || '').replace(/\s+/g, ' ').trim();

  // The highlight colour Compass uses for the assessed cell. If Compass changes it,
  // detect the odd one out: the cell whose background differs from its row-mates.
  const KNOWN = 'rgb(54, 98, 10)'; // Compass's green, dark theme (tested Dec 2026)
  const isHighlighted = (cell, rowCells) => {
    const all = el => [el, ...el.querySelectorAll('*')].map(d => getComputedStyle(d).backgroundColor);
    if (rowCells.some(c => all(c).includes(KNOWN))) return all(cell).includes(KNOWN);
    const bg = el => all(el).find(b => b !== 'rgba(0, 0, 0, 0)') || '';
    const mine = bg(cell);
    if (!mine) return false;
    const others = rowCells.filter(c => c !== cell).map(bg);
    return others.every(o => o !== mine);
  };

  async function closeAll() {
    for (let k = 0; k < 4; k++) {
      document.querySelectorAll('[aria-label="close" i], .x-tool-close').forEach(b => { if (visible(b)) b.click(); });
      document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true }));
      await sleep(400);
    }
  }

  async function grab(name) {
    const link = [...document.querySelectorAll('a')].find(a => norm(a.textContent) === norm(name));
    if (!link) return { err: 'task link not found' };
    link.scrollIntoView(); link.click();
    const fb = await waitFor(() => [...document.querySelectorAll('a,span,button')].find(e => norm(e.textContent) === 'Feedback' && visible(e)));
    if (!fb) return { err: 'no Feedback tab' };
    fb.click(); await sleep(1500);
    const vr = await waitFor(() => [...document.querySelectorAll('a,span,button')].find(e => /^View rubric$/i.test(norm(e.textContent)) && visible(e)), 5000);
    if (!vr) return { err: 'no rubric' };
    vr.click();
    if (!await waitFor(() => document.querySelector('.MuiDataGrid-row'), 8000)) return { err: 'rubric grid did not load' };
    await sleep(1200);
    const headers = [...document.querySelectorAll('.MuiDataGrid-columnHeader')];
    const hdr = Object.fromEntries(headers.map(h => [h.getAttribute('data-field'), norm(h.innerText)]));
    const order = headers.map(h => norm(h.innerText));
    // The grid renders the pinned "Criteria" column as its own rows, then the level cells.
    const rows = [...document.querySelectorAll('.MuiDataGrid-row')].map(r => [...r.querySelectorAll('.MuiDataGrid-cell')]);
    const out = rows.map(cs => cs.map(c => ({ col: hdr[c.getAttribute('data-field')], txt: norm(c.innerText), sel: cs.length > 1 && isHighlighted(c, cs) })));
    return { order, rows: out };
  }

  window.compassGrabAll = async (userId, skipIds = []) => {
    const r = await fetch('/Services/LearningTasks.svc/GetAllLearningTasksByUserId', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ userId, page: 1, start: 0, limit: 200, showHiddenTasks: false })
    });
    const tasks = ((await r.json()).d || {}).data || [];
    const res = JSON.parse(localStorage.getItem('__ca_res') || '{}');
    await closeAll();
    let done = 0;
    for (const t of tasks) {
      if (res[t.id] || skipIds.includes(t.id)) continue;
      const g = await grab(t.name);
      res[t.id] = { name: norm(t.name), comments: (t.students[0]?.comments || []).map(c => `${c.comment} (${c.userNamePoster})`), ...g };
      localStorage.setItem('__ca_res', JSON.stringify(res));
      done++;
      await closeAll(); await sleep(600);
    }
    return `${tasks.length} tasks, ${Object.keys(res).length} read, ${done} new this call`;
  };

  window.compassDumpAsText = () => {
    const res = JSON.parse(localStorage.getItem('__ca_res') || '{}');
    const txt = Object.entries(res).map(([id, r]) => {
      if (r.err) return `@@TASK ${id} :: ${r.name}\n@@LEVELS \n@@COMMENT Could not read rubric: ${r.err}`;
      const n = r.rows.filter(x => x.length === 1).length;
      const crit = r.rows.slice(0, n), cells = r.rows.slice(n);
      return `@@TASK ${id} :: ${r.name}\n@@LEVELS ${r.order.slice(1).join(' ~ ')}\n@@COMMENT ${r.comments.join('; ')}\n` +
        crit.map((c, i) => `@@CRIT ${c[0].txt}\n` + (cells[i] || []).map(x => `${x.sel ? '[X]' : '[ ]'} ${x.col} ~ ${x.txt}`).join('\n')).join('\n');
    }).join('\n\n');
    document.body.innerHTML = '<article><pre id="ca-dump"></pre></article>';
    document.getElementById('ca-dump').textContent = txt;
    return txt.length;
  };

  window.compassClearCache = () => localStorage.removeItem('__ca_res');
  return 'Compass Assistant rubric reader loaded';
})();
