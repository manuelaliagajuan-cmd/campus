(() => {
  const versions = new Map(
    Array.from(document.querySelectorAll('link[rel=alternate][hreflang]'))
      .filter(link => link.hreflang !== 'x-default')
      .map(link => [link.hreflang.toLowerCase(), new URL(link.href).pathname])
  );
  const url = new URL(location.href);
  const preference = url.searchParams.get('lang')?.toLowerCase();
  const key = 'cec-language';
  document.addEventListener('click', event => {
    const link = event.target.closest('a[data-language]');
    if (!link || !link.closest('.language-options') || link.origin !== location.origin) return;
    try { localStorage.setItem(key, link.dataset.language); } catch {}
  });
  let saved;
  try {
    if (versions.has(preference)) localStorage.setItem(key, url.searchParams.get('lang'));
    saved = localStorage.getItem(key)?.toLowerCase();
  } catch {}
  if (versions.has(preference)) {
    url.searchParams.delete('lang');
    try { history.replaceState(null, '', url); } catch {}
    return;
  }
  if (location.pathname !== '/' || location.hash) return;

  const destination = versions.get(saved);
  if (destination && destination !== '/') location.replace(destination + location.search);
})();
