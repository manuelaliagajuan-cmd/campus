(() => {
  const preference = new URLSearchParams(location.search).get('lang');
  const key = 'cec-language';
  const supported = lang => lang === 'es' || lang === 'en';
  let saved;
  try {
    if (supported(preference)) localStorage.setItem(key, preference);
    saved = localStorage.getItem(key);
  } catch {}
  if (supported(preference)) {
    const clean = new URL(location.href);
    clean.searchParams.delete('lang');
    try { history.replaceState(null, '', clean); } catch {}
    return;
  }
  // An explicit deep link stays in the requested language.
  if (location.pathname !== '/' || location.hash) return;
  const preferred = supported(saved) ? saved : (navigator.languages || [navigator.language])
    .map(language => language?.toLowerCase().split('-')[0]).find(supported) || 'en';
  if (preferred === 'en') location.replace('/en/' + location.search);
})();
