(() => {
  const key = 'cec-language';
  const languages = new Set(['es','en','fr','ru','ar','hi','uk','zh-cn']);
  const services = new Set(['idiomas','ingles','refuerzo-academico','alquiler-de-aulas','sobre-nosotros','servicios','asesoramiento-legal']);
  const legal = new Set(['aviso-legal','privacidad','cookies']);
  const url = new URL(location.href);
  const normalise = value => String(value || '').toLowerCase();
  function routeInfo(path) {
    const parts = path.split('/').filter(Boolean);
    let lang = 'es';
    if (languages.has(parts[0]) && parts[0] !== 'es') lang = parts.shift();
    if (parts[0] === 'inscripciones' && languages.has(parts[1])) return {page:'inscripciones', lang:parts[1]};
    if (parts.length === 3 && parts[0] === 'idiomas' && parts[1] === 'cursos' &&
        ['profesional','refuerzo-espanol','dele','intensivo','particulares-presencial','particulares-online'].includes(parts[2])) {
      return {page:parts.join('/'),lang};
    }
    if (!parts.length) return {page:'home', lang};
    if (parts.length === 1 && legal.has(parts[0].replace(/\.html$/, ''))) return {page:parts[0].replace(/\.html$/, ''), lang};
    if (parts.length === 1 && (services.has(parts[0]) || ['contacto','inscripciones','thanks','gracias','gracias.html'].includes(parts[0]))) {
      return {page: ['gracias','gracias.html'].includes(parts[0]) ? 'thanks' : parts[0], lang};
    }
    return {page:null, lang: 'es'};
  }
  function destination(page, lang) {
    const prefix = lang === 'es' ? '' : '/' + lang;
    if (page === 'home') return prefix + '/';
    if (legal.has(page)) return prefix + '/' + page + (lang === 'es' ? '' : '/');
    if (page === 'contacto') return prefix + '/contacto/';
    if (page === 'thanks') return lang === 'es' ? '/gracias' : prefix + '/thanks/';
    if (page === 'inscripciones') return '/inscripciones/' + (lang === 'es' ? '' : lang + '/');
    if (page && page.startsWith('idiomas/cursos/')) return prefix + '/' + page + '/';
    if (services.has(page)) return prefix + '/' + page + '/';
    return null;
  }
  let saved = '';
  try { saved = normalise(localStorage.getItem(key)); } catch {}
  const explicit = normalise(url.searchParams.get('lang'));
  const current = routeInfo(url.pathname);
  const validExplicit = languages.has(explicit);
  function browserPreference() {
    // Match regional and script variants to the site's published languages.
    const candidates = [...(navigator.languages || []), navigator.language];
    for (const candidate of candidates) {
      const tag = normalise(candidate).trim().replace(/_/g, '-');
      if (languages.has(tag)) return tag;
      const base = tag.split('-')[0];
      if (base === 'zh') return 'zh-cn';
      if (languages.has(base)) return base;
    }
    return 'es';
  }
  // An explicit choice and a directly opened translated URL remain authoritative.
  // Otherwise remember the visitor's preference, or detect the browser on first visit.
  let preferred = validExplicit ? explicit :
    current.lang !== 'es' ? current.lang : languages.has(saved) ? saved : browserPreference();
  try { localStorage.setItem(key, preferred); } catch {}
  if (validExplicit) url.searchParams.delete('lang');
  const target = destination(current.page, preferred);
  if (target && target !== url.pathname &&
      (validExplicit || current.lang === 'es') &&
      !(current.page === 'thanks' && preferred === 'es')) {
    location.replace(target + url.search + url.hash);
    return;
  }
  if (validExplicit) {
    try { history.replaceState(null, '', url.pathname + url.search + url.hash); } catch {}
  }

  function prepareLinks() {
    // All internal navigation follows the preference, including links on pages
    // whose content is not yet available in that language.
    for (const link of document.querySelectorAll('a[href]')) {
      const raw = link.getAttribute('href');
      if (!raw || raw.startsWith('#') || link.hasAttribute('download')) continue;
      let next;
      try { next = new URL(raw, location.href); } catch { continue; }
      if (next.origin !== location.origin) continue;
      if (link.matches('[data-language]')) {
        const chosen = normalise(link.dataset.language);
        if (!languages.has(chosen)) continue;
        next = new URL(location.href);
        next.pathname = destination(current.page, chosen) || url.pathname;
        next.searchParams.set('lang', chosen);
        link.href = next.href;
        continue;
      }
      const info = routeInfo(next.pathname);
      const translated = destination(info.page, preferred);
      if (translated) {
        next.pathname = translated;
        link.href = next.href;
        link.setAttribute('hreflang', routeInfo(translated).lang);
      }
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', prepareLinks);
  else prepareLinks();
})();

