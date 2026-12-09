// Resources page: live search and section highlighting in the sidebar.
(() => {
  const main = document.querySelector('.hub-main');
  const input = document.getElementById('hub-search');
  const status = document.getElementById('search-status');
  const empty = document.getElementById('no-results');
  if (!main || !input) return;

  const units = [...main.querySelectorAll('[data-s]')];
  const blocks = [...main.querySelectorAll('.block')];
  const sections = [...main.querySelectorAll('.hub-section')];

  function filter() {
    const terms = input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    const searching = terms.length > 0;
    main.classList.toggle('searching', searching);
    let shown = 0;
    for (const u of units) {
      const hit = !searching || terms.every(t => u.dataset.s.includes(t));
      u.hidden = !hit;
      if (hit) shown++;
    }
    for (const b of blocks) {
      const own = b.querySelectorAll('[data-s]');
      b.hidden = searching && own.length > 0 && ![...own].some(u => !u.hidden);
    }
    for (const s of sections) s.hidden = searching && !s.querySelector('.block:not([hidden])');
    empty.hidden = !searching || shown > 0;
    status.textContent = searching ? (shown ? `${shown} match${shown === 1 ? '' : 'es'}` : 'No matches') : '';
    if (searching && main.getBoundingClientRect().top < 0) {
      window.scrollTo({ top: window.scrollY + main.getBoundingClientRect().top - 100 });
    }
  }
  // Searches are shareable: resources.html?q=plasma
  function syncUrl() {
    const url = new URL(location.href);
    input.value.trim() ? url.searchParams.set('q', input.value.trim()) : url.searchParams.delete('q');
    history.replaceState(null, '', url);
  }
  input.addEventListener('input', () => { filter(); syncUrl(); });
  input.addEventListener('keydown', e => { if (e.key === 'Escape') { input.value = ''; filter(); syncUrl(); } });
  document.addEventListener('keydown', e => {
    if (e.key === '/' && document.activeElement !== input && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) {
      e.preventDefault(); input.focus();
    }
  });
  const q = new URLSearchParams(location.search).get('q');
  if (q) input.value = q;
  if (input.value) filter();   // from ?q= or a field restored on back navigation

  // Sidebar: mark the section currently on screen.
  const links = new Map([...document.querySelectorAll('.toc a')].map(a => [a.hash.slice(1), a]));
  const visible = new Set();
  const spy = new IntersectionObserver(entries => {
    for (const e of entries) e.isIntersecting ? visible.add(e.target.id) : visible.delete(e.target.id);
    const current = sections.find(s => visible.has(s.id));
    for (const [id, a] of links) a.toggleAttribute('aria-current', current?.id === id);
  }, { rootMargin: '-90px 0px -60% 0px' });
  sections.forEach(s => spy.observe(s));

})();
