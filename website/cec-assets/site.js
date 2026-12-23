// Shared contact strip and enquiry dialog, localized to the current page.
function initCecSignup(header) {
  if (!header || header.querySelector('.cec-contact-strip')) return;
  const lang = document.documentElement.lang || 'es';
  const copy = {
    es:['Inscríbete','Solicita información','Nombre completo','Correo electrónico','País / prefijo','Teléfono','Mensaje (opcional)','Cuéntanos qué curso o servicio te interesa…','Utilizaremos tus datos para responder a tu consulta.','He leído y acepto la','política de privacidad','Enviar consulta','Enviando…','¡Gracias! Hemos recibido tu consulta.','No se ha podido confirmar el envío. Inténtalo de nuevo o escríbenos por correo.','Cerrar','Otro prefijo','Prefijo internacional'],
    en:['Sign up','Request information','Full name','Email','Country / dialling code','Phone','Message (optional)','Tell us which course or service interests you…','We will use your data to respond to your enquiry.','I have read and accept the','privacy policy','Send enquiry','Sending…','Thank you! We have received your enquiry.','We could not confirm sending. Please try again or email us.','Close','Other dialling code','International dialling code'],
    fr:['Inscrivez-vous','Demander des informations','Nom complet','E-mail','Pays / indicatif','Téléphone','Message (facultatif)','Indiquez le cours ou service qui vous intéresse…','Nous utiliserons vos données pour répondre à votre demande.','J’ai lu et j’accepte la','politique de confidentialité','Envoyer la demande','Envoi…','Merci ! Nous avons reçu votre demande.','L’envoi n’a pas pu être confirmé. Réessayez ou écrivez-nous.','Fermer','Autre indicatif','Indicatif international'],
    ru:['Записаться','Запросить информацию','Полное имя','Электронная почта','Страна / код','Телефон','Сообщение (необязательно)','Расскажите, какой курс или услуга вас интересует…','Мы используем ваши данные для ответа на запрос.','Я прочитал(а) и принимаю','политику конфиденциальности','Отправить запрос','Отправка…','Спасибо! Мы получили ваш запрос.','Не удалось подтвердить отправку. Повторите попытку или напишите нам.','Закрыть','Другой код','Международный код'],
    ar:['سجّل الآن','طلب معلومات','الاسم الكامل','البريد الإلكتروني','الدولة / مفتاح الاتصال','الهاتف','الرسالة (اختياري)','أخبرنا بالدورة أو الخدمة التي تهمك…','سنستخدم بياناتك للرد على استفسارك.','قرأت وأوافق على','سياسة الخصوصية','إرسال الاستفسار','جارٍ الإرسال…','شكراً! لقد تلقينا استفسارك.','تعذر تأكيد الإرسال. حاول مجدداً أو راسلنا.','إغلاق','مفتاح آخر','مفتاح الاتصال الدولي'],
    hi:['नाम लिखाएँ','जानकारी का अनुरोध','पूरा नाम','ईमेल','देश / डायलिंग कोड','फ़ोन','संदेश (वैकल्पिक)','बताएँ कि आप किस पाठ्यक्रम या सेवा में रुचि रखते हैं…','हम आपके प्रश्न का उत्तर देने के लिए आपके डेटा का उपयोग करेंगे।','मैंने पढ़ी और स्वीकार की है','गोपनीयता नीति','अनुरोध भेजें','भेज रहे हैं…','धन्यवाद! आपका अनुरोध प्राप्त हुआ।','भेजने की पुष्टि नहीं हुई। फिर कोशिश करें या हमें ईमेल करें।','बंद करें','अन्य कोड','अंतरराष्ट्रीय डायलिंग कोड'],
    uk:['Записатися','Запитати інформацію','Повне ім’я','Електронна пошта','Країна / код','Телефон','Повідомлення (необов’язково)','Розкажіть, який курс або послуга вас цікавить…','Ми використаємо ваші дані для відповіді на запит.','Я прочитав(-ла) і приймаю','політику конфіденційності','Надіслати запит','Надсилання…','Дякуємо! Ми отримали ваш запит.','Не вдалося підтвердити надсилання. Спробуйте ще раз або напишіть нам.','Закрити','Інший код','Міжнародний код'],
    'zh-CN':['报名','咨询课程信息','姓名','电子邮箱','国家 / 区号','电话号码','留言（选填）','告诉我们您感兴趣的课程或服务…','我们将使用您的信息回复咨询。','我已阅读并同意','隐私政策','发送咨询','发送中…','谢谢！我们已收到您的咨询。','无法确认发送。请重试或发送电子邮件。','关闭','其他区号','国际区号']
  }[lang] || ['Sign up','Request information','Full name','Email','Country / dialling code','Phone','Message (optional)','Tell us which course or service interests you…','We will use your data to respond to your enquiry.','I have read and accept the','privacy policy','Send enquiry','Sending…','Thank you! We have received your enquiry.','Could not confirm sending. Please try again or email us.','Close','Other dialling code','International dialling code'];
  const [signup,title,name,email,country,phone,message,placeholder,privacy,consent,policy,send,sending,success,error,close,other,international] = copy;
  const strip = document.createElement('div');
  strip.className = 'cec-contact-strip';
  strip.innerHTML = '<div class="wrap cec-contact-strip-inner"><a class="cec-strip-phone" href="tel:+34966221516" dir="ltr">+34 966 22 15 16</a><a class="cec-strip-email" href="mailto:info@cecalicante.es" dir="ltr">info@cecalicante.es</a><button type="button" class="cec-signup-trigger" aria-haspopup="dialog" aria-controls="cec-signup-dialog"></button></div>';
  header.prepend(strip);
  const trigger = strip.querySelector('button');
  trigger.textContent = signup;
  const dialog = document.createElement('dialog');
  dialog.id = 'cec-signup-dialog';
  dialog.className = 'cec-signup-dialog';
  dialog.setAttribute('aria-labelledby','cec-signup-title');
  dialog.innerHTML = `
    <div class="cec-signup-heading"><h2 id="cec-signup-title"></h2><button type="button" class="cec-signup-close">×</button></div>
    <form class="cec-signup-form" action="/contacto.php" method="post">
      <input type="hidden" name="_lang"><input type="hidden" name="Motivo" value="signup-interest">
      <input type="hidden" name="Telefono"><div hidden><input name="_honey" tabindex="-1" autocomplete="off"></div>
      <div class="cec-signup-grid">
        <label><span data-copy="name"></span><input name="Nombre" autocomplete="name" maxlength="120" required></label>
        <label><span data-copy="email"></span><input name="email" type="email" autocomplete="email" maxlength="254" required dir="ltr"></label>
        <label><span data-copy="country"></span><select id="cec-signup-prefix" required autocomplete="tel-country-code"></select></label>
        <label><span data-copy="phone"></span><input id="cec-signup-phone" type="tel" autocomplete="tel-national" inputmode="tel" maxlength="30" required dir="ltr"></label>
        <label class="cec-other-prefix" hidden><span data-copy="international"></span><input id="cec-signup-other" type="tel" inputmode="tel" maxlength="5" pattern="\\+[0-9]{1,4}" placeholder="+34" dir="ltr"></label>
        <label class="cec-signup-wide"><span data-copy="message"></span><textarea name="Mensaje" rows="4" maxlength="3000"></textarea></label>
      </div>
      <p class="cec-signup-privacy"></p>
      <label class="cec-signup-consent"><input type="checkbox" name="Acepta_Privacidad" value="Sí" required><span><span data-copy="consent"></span> <a href="/privacidad" target="_blank" rel="noopener" data-copy="policy"></a> *</span></label>
      <p class="cec-signup-status" role="status" hidden></p><p class="cec-signup-error" role="alert" hidden></p>
      <div class="cec-signup-actions"><button type="submit" class="cec-signup-send"><span></span><span aria-hidden="true">→</span></button></div>
    </form>`;
  document.body.append(dialog);
  dialog.querySelector('h2').textContent=title;
  const dismiss = dialog.querySelector('.cec-signup-close');
  dismiss.setAttribute('aria-label',close);
  const form=dialog.querySelector('form');
  form.elements._lang.value=lang;
  const fields={name:name+' *',email:email+' *',country:country+' *',phone:phone+' *',message,international:international+' *',consent,policy};
  dialog.querySelectorAll('[data-copy]').forEach(node=>node.textContent=fields[node.dataset.copy]);
  form.elements.Mensaje.placeholder=placeholder;
  dialog.querySelector('.cec-signup-privacy').textContent=privacy;
  const submit=dialog.querySelector('.cec-signup-send');
  submit.firstElementChild.textContent=send;
  const status=dialog.querySelector('.cec-signup-status'), failure=dialog.querySelector('.cec-signup-error');
  failure.textContent=error;
  const prefix=dialog.querySelector('#cec-signup-prefix'), number=dialog.querySelector('#cec-signup-phone'), custom=dialog.querySelector('#cec-signup-other');
  const codes={ES:'34',GB:'44',FR:'33',DE:'49',IT:'39',PT:'351',NL:'31',BE:'32',CH:'41',AT:'43',IE:'353',PL:'48',RO:'40',UA:'380',RU:'7',BY:'375',CN:'86',IN:'91',PK:'92',US:'1',CA:'1',MX:'52',AR:'54',CO:'57',CL:'56',PE:'51',EC:'593',VE:'58',BR:'55',MA:'212',DZ:'213',TN:'216',EG:'20',SA:'966',AE:'971',QA:'974',TR:'90',IL:'972',JP:'81',KR:'82',AU:'61',NZ:'64',SE:'46',NO:'47',DK:'45',FI:'358',CZ:'420',HU:'36',GR:'30',BG:'359',SK:'421',HR:'385',LT:'370',LV:'371',EE:'372',IS:'354',LU:'352',ZA:'27',NG:'234',KE:'254',GH:'233',SN:'221',BD:'880',PH:'63',ID:'62',VN:'84',TH:'66',SG:'65',MY:'60',HK:'852',TW:'886'};
  let countries;
  try {countries=new Intl.DisplayNames([lang],{type:'region'});} catch {}
  const entries=Object.entries(codes).map(([region,code])=>[region,code,countries?.of(region)||region]).sort((a,b)=>a[2].localeCompare(b[2],lang));
  for (const [region,code,label] of entries) prefix.add(new Option(label+' (+'+code+')',region,false,region==='ES'));
  prefix.add(new Option(other,'other'));
  prefix.addEventListener('change',()=>{custom.parentElement.hidden=prefix.value!=='other';custom.required=prefix.value==='other';});
  const show=()=>{if(!dialog.open){dialog.showModal();form.querySelector('[name=Nombre]').focus();}};
  trigger.addEventListener('click',show);
  dismiss.addEventListener('click',()=>dialog.close());
  dialog.addEventListener('click',event=>{if(event.target===dialog){const rect=dialog.getBoundingClientRect();if(event.clientX<rect.left||event.clientX>rect.right||event.clientY<rect.top||event.clientY>rect.bottom)dialog.close();}});
  dialog.addEventListener('close',()=>trigger.focus({preventScroll:true}));
  form.addEventListener('submit',async event=>{
    event.preventDefault();
    if(submit.disabled)return;
    const raw=number.value.trim();
    const digits=raw.replace(/[^0-9]/g,'');
    if(digits.length<5 || digits.length>15 || !/^[+0-9 ()-]+$/.test(raw)){number.setCustomValidity(phone);number.reportValidity();return;}
    const dial=prefix.value==='other'?custom.value.trim():'+'+codes[prefix.value];
    form.elements.Telefono.value=raw.startsWith('+')?'+'+digits:dial+' '+digits;
    submit.disabled=true;failure.hidden=true;status.hidden=false;status.textContent=sending;
    const controller=new AbortController(), timer=setTimeout(()=>controller.abort(),15000);
    try {
      const response=await fetch(form.action,{method:'POST',headers:{Accept:'application/json'},body:new URLSearchParams(new FormData(form)),signal:controller.signal});
      const result=await response.json();
      if(!response.ok||result.ok!==true)throw Error();
      form.reset();custom.parentElement.hidden=true;custom.required=false;
      status.textContent=success;
    } catch {status.hidden=true;failure.hidden=false;}
    finally {clearTimeout(timer);submit.disabled=false;}
  });
  number.addEventListener('input',()=>number.setCustomValidity(''));
}

function initCec() {
  const root = document.documentElement;
  root.classList.add('js');
  const preview = document.body.hasAttribute('data-preview');
  const header = document.querySelector('.cec-header');
  if (!header) return;
  initCecSignup(header);
  // Let the contact strip scroll out naturally while the navigation stays sticky.
  const contactStrip = header.querySelector('.cec-contact-strip');
  if (contactStrip) {
    const syncStripHeight = () => header.style.setProperty('--cec-strip-height', contactStrip.getBoundingClientRect().height + 'px');
    syncStripHeight();
    if ('ResizeObserver' in window) new ResizeObserver(syncStripHeight).observe(contactStrip);
    else window.addEventListener('resize', syncStripHeight, {passive: true});
    // Keyboard users must be able to see the contact controls when focused.
    contactStrip.addEventListener('focusin', () => {
      if (contactStrip.getBoundingClientRect().top < -1) window.scrollTo({top: 0, behavior: 'instant'});
    });
  }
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

  // Every page now renders the same complete header before JavaScript runs.
  const services = nav.querySelector('.cec-services-menu');
  if (services) {
    const summary = services.querySelector('summary');
    services.addEventListener('toggle',()=>{if(services.open) languages.open=false;});
    languages.addEventListener('toggle',()=>{if(languages.open) services.open=false;});
    document.addEventListener('click',event=>{if(!services.contains(event.target)) services.open=false;});
    services.addEventListener('keydown',event=>{if(event.key==='Escape' && services.open){event.stopPropagation();services.open=false;summary.focus();}});
    services.querySelectorAll('a').forEach(link=>link.addEventListener('click',()=>{services.open=false;}));
  }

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
    let tipTimer;
    let hideTipTimer;
    function showTopButton() {
      toTop.hidden = window.scrollY < 320;
    }
    function scheduleHelpTip(delay = 45000) {
      clearTimeout(tipTimer);
      if (document.hidden) return;
      tipTimer = setTimeout(() => {
        if (document.hidden) return;
        // Do not distract while consent or an enquiry dialog is open.
        if (document.querySelector('#cookies-panel:not([hidden]), dialog[open]')) {
          scheduleHelpTip(10000);
          return;
        }
        whatsapp.classList.add('tip-open');
        hideTipTimer = setTimeout(() => {
          whatsapp.classList.remove('tip-open');
          scheduleHelpTip();
        }, 5000);
      }, delay);
    }
    showTopButton();
    window.addEventListener('scroll', showTopButton, {passive: true});
    toTop.addEventListener('click', event => {
      event.preventDefault();
      currentSection = '';
      document.querySelector('#page-title, main h1')?.focus({preventScroll: true});
      window.scrollTo({top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'});
    });
    document.addEventListener('visibilitychange', () => {
      clearTimeout(tipTimer);
      clearTimeout(hideTipTimer);
      whatsapp.classList.remove('tip-open');
      if (!document.hidden) scheduleHelpTip(12000);
    });
    scheduleHelpTip(12000);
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


