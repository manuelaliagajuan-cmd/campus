function initCec() {
  const root = document.documentElement;
  root.classList.add('js');
  const preview = document.body.hasAttribute('data-preview');
  const header = document.querySelector('.cec-header');
  const menu = header.querySelector('.menu-toggle');
  const nav = header.querySelector('#nav');
  const languages = header.querySelector('.language');
  const setMenu = open => {
    menu.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('open', open);
  };
  menu.addEventListener('click', () => {
    languages.open = false;
    setMenu(menu.getAttribute('aria-expanded') !== 'true');
  });
  nav.addEventListener('click', event => {
    if (event.target.closest('a')) setMenu(false);
  });
  languages.addEventListener('toggle', () => {
    if (languages.open) setMenu(false);
  });
  languages.addEventListener('click', event => {
    if (event.target.closest('a')) languages.open = false;
  });
  header.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    if (languages.open) {
      languages.open = false;
      languages.querySelector('summary').focus();
    } else if (nav.classList.contains('open')) {
      setMenu(false);
      menu.focus();
    }
  });
  document.addEventListener('click', event => {
    if (!languages.contains(event.target)) languages.open = false;
    if (!header.contains(event.target) && nav.classList.contains('open')) setMenu(false);
  });

  // Preserve actual links and the existing locale routing; enhance every header.
  const locale = document.documentElement.lang;
  const serviceNames = {es:'Servicios',en:'Services',fr:'Services',ru:'Услуги',uk:'Послуги','zh-CN':'服务',ar:'الخدمات',hi:'सेवाएँ'};
  const rental = [...nav.querySelectorAll('a')].find(a => new URL(a.href).pathname.endsWith('/alquiler-de-aulas/'));
  if (rental) {
    const services = document.createElement('details');
    services.className = 'cec-services-menu';
    const summary = document.createElement('summary');
    summary.textContent = serviceNames[locale] || 'Services';
    if (rental.hasAttribute('aria-current')) services.classList.add('current-service');
    const panel = document.createElement('div');
    panel.className = 'cec-services-options';
    rental.before(services);
    panel.append(rental);
    services.append(summary,panel);
    services.addEventListener('toggle',()=>{if(services.open) languages.open=false;});
    languages.addEventListener('toggle',()=>{if(languages.open) services.open=false;});
    document.addEventListener('click',event=>{if(!services.contains(event.target)) services.open=false;});
    services.addEventListener('keydown',event=>{if(event.key==='Escape' && services.open){event.stopPropagation();services.open=false;summary.focus();}});
    rental.addEventListener('click',()=>{services.open=false;});
  }
  const flag = code => {
    const icon=document.createElement('span');
    icon.className='cec-lang-flag';
    icon.dataset.flag=code;
    icon.setAttribute('aria-hidden','true');
    return icon;
  };
  languages.querySelector('summary').prepend(flag(locale));
  for (const link of languages.querySelectorAll('[data-language]')) link.prepend(flag(link.dataset.language));

  const film = document.querySelector('.cec-hero-film');
  if (film) {
    const toggle=document.querySelector('.cec-film-toggle');
    const sync=()=>{toggle.setAttribute('aria-label',film.paused?toggle.dataset.play:toggle.dataset.pause);toggle.firstElementChild.textContent=film.paused?'▶':'Ⅱ';};
    const reduced=matchMedia('(prefers-reduced-motion: reduce)');
    const start=()=>{if(!film.src) film.src=film.dataset.src;film.play().catch(sync);};
    toggle.hidden=false;
    film.muted=true;
    film.addEventListener('play',sync);
    film.addEventListener('pause',sync);
    toggle.addEventListener('click',()=>film.paused?start():film.pause());
    if(!reduced.matches && !navigator.connection?.saveData) start();
    else sync();
    reduced.addEventListener?.('change',event=>{if(event.matches)film.pause();});
  }

  for(const faq of document.querySelectorAll('.cec-faq-section')) {
    const tabs=[...faq.querySelectorAll('[data-faq-tab]')];
    const panels=[...faq.querySelectorAll('[data-faq-panel]')];
    const select=tab=>{
      tabs.forEach(b=>b.setAttribute('aria-pressed',String(b===tab)));
      panels.forEach(panel=>{panel.hidden=panel.dataset.faqPanel!==tab.dataset.faqTab; if(panel.hidden)panel.querySelectorAll('details[open]').forEach(d=>d.open=false);});
    };
    if(tabs.length){faq.querySelector('.cec-faq-tabs').hidden=false;select(tabs[0]);tabs.forEach(tab=>tab.addEventListener('click',()=>select(tab)));}
  }
  for(const faq of document.querySelectorAll('.cec-faq-section,.idi-faq,.ref-faq,.rent-faq')){
    faq.addEventListener('toggle',event=>{
      const item=event.target;
      if(item.tagName==='DETAILS' && item.open) faq.querySelectorAll('details[open]').forEach(other=>{if(other!==item)other.open=false;});
    },true);
  }

  const address = new URL(location.href);
  let currentSection = address.searchParams.get('section') || location.hash.slice(1);
  function scrollToSection(section, behavior) {
    const target = document.getElementById(section);
    if (!target) return false;
    currentSection = section;
    target.setAttribute('tabindex', '-1');
    target.focus({preventScroll: true});
    target.scrollIntoView({behavior});
    return true;
  }
  if (currentSection && document.getElementById(currentSection)) {
    address.searchParams.delete('section');
    address.hash = '';
    history.replaceState(null, '', address);
    requestAnimationFrame(() => scrollToSection(currentSection, 'instant'));
  }
  for (const link of languages.querySelectorAll('[data-language]')) {
    link.addEventListener('click', () => {
      if (!currentSection || currentSection === 'top') return;
      const next = new URL(link.href);
      next.searchParams.set('section', currentSection);
      link.href = next.href;
    });
  }
  document.addEventListener('click', event => {
    const link = event.target.closest('a[href^="#"]');
    if (!link || link.id === 'btn-arriba' || event.defaultPrevented || event.button !== 0 ||
        event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    if (scrollToSection(link.hash.slice(1), 'auto')) event.preventDefault();
  });

  const toTop = document.querySelector('#btn-arriba.floating-button');
  const whatsapp = document.querySelector('#btn-whatsapp.floating-button');
  if (toTop && whatsapp) {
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
      currentSection = '';
      document.querySelector('#page-title, main h1')?.focus({preventScroll: true});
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
  }

  const form = document.querySelector('#enquiry');
  if (form) {
    const topic = document.querySelector('#topic');
    if (topic) {
      const message = form.elements.Mensaje;
      const messageLabel = form.querySelector('[data-message-label]');
      const optionalMessage = form.querySelector('[data-message-optional]');
      function updateMessageRequirement() {
        const waitlistSelected = topic.selectedOptions[0]?.hasAttribute('data-waitlist-option');
        message.required = !waitlistSelected;
        messageLabel.hidden = waitlistSelected;
        optionalMessage.hidden = !waitlistSelected;
      }
      // The refuerzo page links to this form instead of maintaining another copy.
      const educationStage = address.searchParams.get('etapa');
      const educationTopics = new Map([
        ['primaria', 'waitlist-primary'],
        ['eso', 'waitlist-secondary'],
        ['bachillerato', 'waitlist-baccalaureate'],
      ]);
      if (educationTopics.has(educationStage)) {
        topic.value = educationTopics.get(educationStage);
      } else if (educationStage === 'elegir' && !topic.querySelector('option[value=""]')) {
        const prompt = new Option('Selecciona tu etapa educativa', '', true, true);
        prompt.disabled = true;
        topic.prepend(prompt);
        topic.value = '';
        topic.required = true;
      }
      if (educationTopics.has(educationStage) || educationStage === 'elegir') {
        address.searchParams.delete('etapa');
        history.replaceState(null, '', address);
      }
      for (const link of document.querySelectorAll('a[href^="?section=enquiry"][href*="etapa="]')) {
        link.addEventListener('click', event => {
          if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
          const stage = new URL(link.href).searchParams.get('etapa');
          topic.value = educationTopics.get(stage) || '';
          updateMessageRequirement();
          if (scrollToSection('enquiry', 'auto')) event.preventDefault();
        });
      }
      topic.addEventListener('change', updateMessageRequirement);
      window.addEventListener('pageshow', updateMessageRequirement);
      updateMessageRequirement();
      for (const link of document.querySelectorAll('[data-topic]')) {
        link.addEventListener('click', () => {
          const option = [...topic.options].find(item => item.dataset.key === link.dataset.topic);
          if (option) {
            topic.value = option.value;
            updateMessageRequirement();
          }
        });
      }

    }
    const send = form.querySelector('button[type=submit]');
    const sending = form.querySelector('[role=status]');
    const sendError = form.querySelector('[data-form-error]');
    form.addEventListener('submit', async event => {
      event.preventDefault();
      if (send.disabled) return;
      send.disabled = true;
      sendError.hidden = true;
      sending.hidden = false;
      const controller = new AbortController();
      const timeout = setTimeout(() => controller.abort(), 15000);
      try {
        const response = await fetch(form.action, {
          method: 'POST',
          headers: {Accept: 'application/json'},
          body: new URLSearchParams(new FormData(form)),
          signal: controller.signal,
        });
        const result = await response.json();
        if (!response.ok || result.ok !== true || !result.redirect) throw Error();
        const confirmation = new URL(result.redirect, location.origin);
        if (confirmation.origin !== location.origin) throw Error();
        location.assign(confirmation.href);
      } catch {
        sendError.hidden = false;
      } finally {
        clearTimeout(timeout);
        sending.hidden = true;
        send.disabled = false;
      }
    });
  }

  const dialog = document.querySelector('#gallery');
  if (dialog) {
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
  }

  const cookies = document.querySelector('#cookies-panel');
  const settings = document.querySelector('[data-cookies-open]');
  if (!cookies) settings?.addEventListener('click', () => window.mostrarPreferencias?.());
  if (cookies && settings) {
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
    if (production && !['si', 'no'].includes(cookieChoice)) cookies.hidden = false;
    if ('ResizeObserver' in window) {
      new ResizeObserver(() => {
        if (!cookies.hidden) root.style.setProperty('--cookie-height', cookies.offsetHeight + 'px');
      }).observe(cookies);
    }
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
  }

  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        entry.target.classList.add('enter');
        observer.unobserve(entry.target);
      }
    }, {threshold: 0.12});
    // Keep existing reveal groups; add headings and selected content cards on
    // subsequent sections. Never animate a form, hidden content or nested groups.
    const original = [...document.querySelectorAll('[data-reveal]')];
    for (const item of original) observer.observe(item);
    const candidates = document.querySelectorAll(
      'main>section:not(:first-of-type) h2, main>section:not(:first-of-type) h2+p, ' +
      'main>section:not(:first-of-type) .ref-stage, ' +
      'main>section:not(:first-of-type) .idi-review-grid>*, ' +
      'main>section:not(:first-of-type) .about-purpose-grid>*, ' +
      'main>section:not(:first-of-type) .about-team-grid>*'
    );
    for (const item of candidates) {
      if (item.closest('form, [hidden], [data-reveal], .cec-scroll-reveal') ||
          item.querySelector('[data-reveal], .cec-scroll-reveal, form')) continue;
      item.classList.add('cec-scroll-reveal');
      observer.observe(item);
    }
  }
}

if (!document.body?.hasAttribute('data-preview')) initCec();

