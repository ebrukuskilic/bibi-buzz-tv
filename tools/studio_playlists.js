// Puts the channel's videos into their playlists from the YouTube Studio content list (Videos tab, then the Shorts tab), with Studio's own
// bulk "Add to playlist".  Run it in the Studio tab: window.__bibiPL.run() (returns a promise; window.__bibiPL.log has what it did).
// Only the videos on the first page of each tab are looked at (the newest ones); a video already in its playlist stays as it is.
(() => {
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const log = [];
  const L = (s) => { log.push(new Date().toTimeString().slice(0, 8) + ' ' + s); };
  // playlist (the start of its title) -> which video titles go in it
  const RULES = [
    ['Long Videos for Kids', (t) => /Compilation|Minutes of Learning/.test(t)],
    ['Fairy Tales & Bedtime Stories', (t) => /Fairy Tale Story|Bedtime Story/.test(t)],
    ['Türkçe Masallar', (t) => /Türkçe Masal/.test(t)],
    ['Kids Songs & Nursery Rhymes', (t) => /Kids Song|Nursery Rhyme/.test(t) && !/Çocuk Şarkısı/.test(t)],
    ['Çocuk Şarkıları', (t) => /Çocuk Şarkısı/.test(t)],
    ['ABC Alphabet', (t) => lesson(t) && /ABC|Alphabet/.test(t)],
    ['Numbers, Colors & Shapes', (t) => lesson(t) && /Count|Number|Color|Shape/.test(t)],
    ['First Words for Kids', (t) => lesson(t) && /Fruit|Vegetable|Food|Clothes|Toys|At Home|School/.test(t)],
    ['Animals & Nature', (t) => lesson(t) && /Animal|Bird|Bug|Insect|Nature|Weather|Space/.test(t)],
    ['English Speaking for Kids', (t) => lesson(t) && /Speaking|Say It|Say Hello|Manners|Feelings/.test(t)],
    ['Learn English for Kids', (t) => lesson(t)],
  ];
  function lesson(t) {
    return !/Compilation|Minutes of Learning|Fairy Tale|Masal|Kids Song|Nursery Rhyme|Şarkı|#Shorts/.test(t);
  }
  const rows = () => [...document.querySelectorAll('ytcp-video-row')];
  const title = (r) => (r.querySelector('#video-title') || {}).textContent?.trim() || '';
  const box = (r) => r.querySelector('ytcp-checkbox-lit');
  const checked = (c) => c && (c.hasAttribute('checked') || c.getAttribute('aria-checked') === 'true' || !!c.querySelector('[aria-checked="true"]'));
  async function clearSel() {
    for (const r of rows()) { const c = box(r); if (checked(c)) { c.click(); await sleep(120); } }
    await sleep(300);
  }
  async function addTo(name, pick) {
    await clearSel();
    const sel = rows().filter((r) => pick(title(r)));
    if (!sel.length) { L(name + ': nothing'); return 0; }
    for (const r of sel) { box(r).click(); await sleep(150); }
    await sleep(600);
    const trig = document.querySelector('#add-to-playlist-button ytcp-dropdown-trigger');
    if (!trig) throw new Error('no add-to-playlist button');
    trig.click();
    await sleep(1500);
    const labels = [...document.querySelectorAll('ytcp-checkbox-lit')].filter((c) => c.offsetParent && !c.closest('ytcp-video-row'));
    const mine = labels.find((c) => (c.closest('label') || c.parentElement).innerText.trim().startsWith(name));
    if (!mine) { document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); throw new Error('no playlist ' + name); }
    if (!checked(mine)) { mine.click(); await sleep(400); }
    const save = [...document.querySelectorAll('ytcp-button, button')].find((b) => b.offsetParent && b.textContent.trim() === 'Kaydet');
    if (!save) throw new Error('no save button');
    save.click();
    await sleep(3500);
    L(name + ': ' + sel.length + ' video(s)');
    return sel.length;
  }
  async function tab(path) {
    const want = 'https://studio.youtube.com/channel/' + location.pathname.split('/')[2] + path;
    if (!location.href.startsWith(want)) {
      const a = [...document.querySelectorAll('tp-yt-paper-tab, a')].find((x) => x.offsetParent && (path.endsWith('short') ? /Shorts videoları/ : /^Videolar$/).test(x.textContent.trim()));
      if (a) { a.click(); await sleep(4000); }
    }
  }
  async function run() {
    if (document.visibilityState !== 'visible') throw new Error('bring the Studio tab to the front');
    await tab('/videos/upload');
    for (const [name, pick] of RULES) {
      try { await addTo(name, pick); } catch (e) { L('ERROR ' + name + ': ' + e.message); }
    }
    await clearSel();
    await tab('/videos/short');
    try { await addTo('Kids Shorts', () => true); } catch (e) { L('ERROR Kids Shorts: ' + e.message); }
    await clearSel();
    return log;
  }
  window.__bibiPL = { run, log, RULES };
  return 'bibi playlists ready';
})();
