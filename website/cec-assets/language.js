(() => {
  const versions = new Map(
    Array.from(document.querySelectorAll('link[rel=alternate][hreflang]'))
      .filter(link => link.hreflang !== 'x-default')
      .map(link => [link.hreflang.toLowerCase(), new URL(link.href).pathname])
  );
  const url = new URL(location.href);
  const preference = url.searchParams.get('lang')?.toLowerCase();
  const key = 'cec-language';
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

  function match(language) {
    const [base, ...qualifiers] = language.toLowerCase().split('-');
    if (base === 'zh') {
      return qualifiers.some(value => ['hant', 'tw', 'hk', 'mo'].includes(value)) ? undefined : 'zh-cn';
    }
    return base;
  }

  const preferred = versions.has(saved) ? saved : (navigator.languages || [navigator.language])
    .filter(Boolean).map(match).find(language => versions.has(language)) || 'en';
  const destination = versions.get(preferred);
  if (destination && destination !== '/') location.replace(destination + location.search);
})();
