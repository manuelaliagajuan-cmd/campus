function initCec() {
  const root = document.documentElement;
  root.classList.add('js');
  const preview = document.body.hasAttribute('data-preview');
  const menu = document.querySelector('.menu-toggle');
  const nav = document.querySelector('#nav');
  const setMenu = open => {
    menu.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('open', open);
  };
  menu.addEventListener('click', () => setMenu(menu.getAttribute('aria-expanded') !== 'true'));
  nav.addEventListener('click', event => {
    if (event.target.closest('a')) setMenu(false);
  });
  document.querySelector('.header').addEventListener('keydown', event => {
    if (event.key === 'Escape' && nav.classList.contains('open')) {
      setMenu(false);
      menu.focus();
    }
  });

  const languages = document.querySelector('.language');
  const languageToggle = languages.querySelector('summary');
  languages.addEventListener('keydown', event => {
    if (event.key === 'Escape' && languages.open) {
      event.stopPropagation();
      languages.open = false;
      languageToggle.focus();
    }
  });
  document.addEventListener('click', event => {
    if (languages.open && !languages.contains(event.target)) languages.open = false;
  });
  for (const link of languages.querySelectorAll('[data-language]')) {
    link.addEventListener('click', () => {
      const section = location.hash.slice(1);
      if (section && document.getElementById(section)) link.hash = location.hash;
    });
  }

  const toTop = document.querySelector('#btn-arriba');
  const whatsapp = document.querySelector('#btn-whatsapp');
  let idleTimer;
  let hideTipTimer;
  function showTopButton() {
    toTop.hidden = window.scrollY < 320;
  }
  function waitForInactivity() {
    clearTimeout(idleTimer);
    if (document.hidden || whatsapp.classList.contains('tip-open')) return;
    idleTimer = setTimeout(() => {
      whatsapp.classList.add('tip-open');
      hideTipTimer = setTimeout(() => whatsapp.classList.remove('tip-open'), 4000);
    }, 10000);
  }
  showTopButton();
  window.addEventListener('scroll', showTopButton, {passive: true});
  toTop.addEventListener('click', event => {
    event.preventDefault();
    document.querySelector('#page-title').focus({preventScroll: true});
    if (location.hash) history.replaceState(null, '', location.pathname + location.search);
    window.scrollTo({top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'});
  });
  for (const event of ['pointermove', 'pointerdown', 'scroll', 'keydown']) {
    window.addEventListener(event, waitForInactivity, {passive: true});
  }
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
      clearTimeout(hideTipTimer);
      whatsapp.classList.remove('tip-open');
    }
    waitForInactivity();
  });
  waitForInactivity();

  const form = document.querySelector('#enquiry');
  const topic = document.querySelector('#topic');
  for (const link of document.querySelectorAll('[data-topic]')) {
    link.addEventListener('click', () => {
      const option = [...topic.options].find(item => item.dataset.key === link.dataset.topic);
      if (option) topic.value = option.value;
    });
  }
  if (preview || !['cecalicante.es', 'www.cecalicante.es'].includes(location.hostname)) {
    form.addEventListener('submit', event => {
      event.preventDefault();
      form.querySelector('[role=status]').hidden = false;
    });
  }

  const dialog = document.querySelector('#gallery');
  const galleryImage = dialog.querySelector('img');
  const galleryCaption = dialog.querySelector('#gallery-caption');
  const galleryCount = dialog.querySelector('#gallery-count');
  const galleryClose = dialog.querySelector('[data-gallery-close]');
  const galleryTriggers = Array.from(document.querySelectorAll('[data-gallery]'));
  let gallery = [];
  let activeImage = 0;
  let opener;
  function showImage(index) {
    activeImage = (index + gallery.length) % gallery.length;
    const {full, alt} = gallery[activeImage].dataset;
    galleryImage.src = full;
    galleryImage.alt = alt;
    galleryCaption.textContent = alt;
    galleryCount.textContent = (activeImage + 1) + ' ' + dialog.dataset.of + ' ' + gallery.length;
  }
  for (const trigger of galleryTriggers) {
    trigger.addEventListener('click', () => {
      opener = trigger;
      gallery = galleryTriggers.filter(item => item.dataset.gallery === trigger.dataset.gallery);
      showImage(gallery.indexOf(trigger));
      dialog.showModal();
      galleryClose.focus();
    });
  }
  galleryClose.addEventListener('click', () => dialog.close());
  for (const control of dialog.querySelectorAll('[data-step]')) {
    control.addEventListener('click', () => showImage(activeImage + Number(control.dataset.step)));
  }
  dialog.addEventListener('keydown', event => {
    if (!['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
    event.preventDefault();
    showImage(activeImage + (event.key === 'ArrowLeft' ? -1 : 1));
  });
  dialog.addEventListener('click', event => {
    if (event.target === dialog) {
      const box = dialog.getBoundingClientRect();
      if (event.clientX < box.left || event.clientX > box.right ||
          event.clientY < box.top || event.clientY > box.bottom) dialog.close();
    }
  });
  dialog.addEventListener('close', () => opener?.focus({preventScroll: true}));

  const cookies = document.querySelector('#cookies-panel');
  const settings = document.querySelector('[data-cookies-open]');
  const production = !preview && ['cecalicante.es', 'www.cecalicante.es'].includes(location.hostname);
  const storageKey = production ? 'cookiesAceptadas' : 'cec-preview-cookies';
  const analyticsId = 'G-9XBGVMDXZG';
  function loadAnalytics() {
    if (!production) return;
    window['ga-disable-' + analyticsId] = false;
    if (document.getElementById('cec-analytics')) return;
    window.dataLayer = window.dataLayer || [];
    function gtag() { window.dataLayer.push(arguments); }
    gtag('js', new Date());
    gtag('config', analyticsId);
    const script = document.createElement('script');
    script.id = 'cec-analytics';
    script.async = true;
    script.src = 'https://www.googletagmanager.com/gtag/js?id=' + analyticsId;
    document.head.append(script);
  }
  let cookieChoice;
  try { cookieChoice = localStorage.getItem(storageKey); } catch {}
  if (cookieChoice === 'si') loadAnalytics();
  if (!cookieChoice && production) cookies.hidden = false;
  settings.addEventListener('click', () => {
    cookies.hidden = false;
    cookies.querySelector('button').focus();
  });
  for (const choice of cookies.querySelectorAll('[data-cookie]')) {
    choice.addEventListener('click', () => {
      cookieChoice = choice.dataset.cookie;
      try { localStorage.setItem(storageKey, cookieChoice); } catch {}
      if (cookieChoice === 'si') loadAnalytics();
      else if (production) {
        window['ga-disable-' + analyticsId] = true;
        for (const entry of document.cookie.split(';')) {
          const key = entry.split('=')[0].trim();
          if (!/^_ga(?:_|$)/.test(key)) continue;
          document.cookie = key + '=; Max-Age=0; Path=/';
          document.cookie = key + '=; Max-Age=0; Path=/; Domain=cecalicante.es';
        }
      }
      cookies.hidden = true;
      if (settings.matches(':focus-within') || document.activeElement === choice) {
        settings.focus({preventScroll: true});
      }
    });
  }

  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        entry.target.classList.add('enter');
        observer.unobserve(entry.target);
      }
    }, {threshold: 0.12});
    for (const item of document.querySelectorAll('[data-reveal]')) observer.observe(item);
  }
}

if (!document.body?.hasAttribute('data-preview')) initCec();
