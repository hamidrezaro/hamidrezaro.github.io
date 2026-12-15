(() => {
  const root = document.documentElement;
  const preference = window.matchMedia('(prefers-color-scheme: dark)');
  let override;
  try {
    override = localStorage.getItem('theme');
  } catch { /* System preferences still work without storage. */ }

  function sync() {
    const dark = override ? override === 'dark' : preference.matches;
    root.dataset.theme = dark ? 'dark' : 'light';
    const toggle = document.getElementById('theme');
    if (toggle) {
      toggle.setAttribute('aria-checked', String(dark));
      toggle.title = dark ? 'Switch to light mode' : 'Switch to dark mode';
    }
  }

  sync();
  preference.addEventListener('change', sync);
  document.addEventListener('DOMContentLoaded', () => {
    const menu = document.getElementById('menu');
    menu.hidden = false;
    menu.addEventListener('click', () => {
      menu.setAttribute('aria-expanded', String(menu.getAttribute('aria-expanded') !== 'true'));
    });
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
        menu.setAttribute('aria-expanded', 'false');
        menu.focus();
      }
    });

    const toggle = document.getElementById('theme');
    toggle.hidden = false;
    sync();
    toggle.addEventListener('click', () => {
      const dark = root.dataset.theme !== 'dark';
      // Switching back to the system color also restores automatic mode.
      override = dark === preference.matches ? null : (dark ? 'dark' : 'light');
      try {
        if (override) localStorage.setItem('theme', override);
        else localStorage.removeItem('theme');
      } catch { /* The in-memory choice still works in this tab. */ }
      sync();
    });

    // Double-clicking an HTML file should also open pages, not folder listings.
    if (location.protocol === 'file:') {
      for (const link of document.links) {
        if (link.protocol === 'file:' && link.pathname.endsWith('/')) link.href += 'index.html';
      }
    }
  });
})();
