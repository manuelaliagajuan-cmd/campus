(() => {
  const form = document.querySelector('#pre-form');
  const template = document.querySelector('#pre-slot');
  const list = document.querySelector('#pre-slots');
  const add = document.querySelector('#pre-add');
  const status = document.querySelector('#pre-status');
  const submit = form.querySelector('button[type="submit"]');
  const request = Array.from(crypto.getRandomValues(new Uint8Array(16)), x => x.toString(16).padStart(2, '0')).join('');
  const params = new URLSearchParams(location.search);
  const course = params.get('curso');
  const stage = params.get('etapa');
  const program = params.get('programa');
  const selectedRate = params.get('tarifa');
  const programs = {
    profesional:['Español profesional','Presencial',['mes','trimestre']],
    'refuerzo-espanol':['Refuerzo de español','Presencial',['mes','trimestre']],
    dele:['Preparación DELE','Presencial',['mes','trimestre']],
    intensivo:['Español intensivo','Presencial',['mes']],
    'particulares-presencial':['Clases particulares de español','Presencial',['clase','5','8','12']],
    'particulares-online':['Clases particulares de español','Online',['clase','5','8','12']]
  };
  const validProgram = course === 'espanol' && Object.hasOwn(programs,program);
  const optionNames = {mes:'Mensual',trimestre:'Trimestral',clase:'Clase suelta',5:'Bono de 5 clases',8:'Bono de 8 clases',12:'Bono de 12 clases'};
  const validRate = validProgram && programs[program][2].includes(selectedRate);
  const stages = {primaria: 'Primaria', eso: 'ESO', bachillerato: 'Bachillerato'};
  if (course === 'refuerzo' && Object.hasOwn(stages, stage)) {
    const select = form.elements.course;
    // Keep every year available, but show the requested stage first. Never choose a year for the family.
    const options = Array.from(select.options).filter(option => option.value);
    const matches = option => option.value.endsWith(' ' + stages[stage]);
    for (const option of [...options.filter(matches), ...options.filter(option => !matches(option))]) {
      select.append(option);
    }
    select.selectedIndex = 0;
  }
  if (course === 'refuerzo') {
    form.elements.type.value = 'Refuerzo escolar';
    form.elements.mode.value = 'Presencial';
  } else if (course === 'espanol') {
    form.elements.type.value = 'Español';
    if (validProgram) {
      form.elements.mode.value = programs[program][1];
      form.elements.notes.value = programs[program][0] + ' · ' + programs[program][1] + (validRate ? ' · ' + optionNames[selectedRate] : '');
    }
  }

  const utmKeys = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_id', 'utm_term',
    'utm_content', 'utm_source_platform', 'utm_creative_format', 'utm_marketing_tactic'];
  const encoder = new TextEncoder();
  const utm = {};
  for (const key of utmKeys) {
    const value = params.get(key)?.trim();
    if (value && encoder.encode(value).length <= 256) utm[key] = value;
  }

  for (const link of document.querySelectorAll('.language-options a[data-language]')) {
    const destination = new URL(link.href);
    if (!/^\/inscripciones\/(?:[a-z-]+\/)?$/.test(destination.pathname)) continue;
    if (course === 'refuerzo' || course === 'espanol') destination.searchParams.set('curso', course);
    if (course === 'refuerzo' && Object.hasOwn(stages, stage)) destination.searchParams.set('etapa', stage);
    if (validProgram) destination.searchParams.set('programa', program);
    if (validRate) destination.searchParams.set('tarifa', selectedRate);
    for (const [key, value] of Object.entries(utm)) destination.searchParams.set(key, value);
    link.href = destination.href;
  }

  function updateRows() {
    add.disabled = list.children.length >= 21;
    for (const button of list.querySelectorAll('[data-remove]')) button.hidden = list.children.length === 1;
  }
  function newRow(focus) {
    list.append(template.content.cloneNode(true));
    updateRows();
    if (focus) list.lastElementChild.querySelector('select').focus();
  }
  newRow(false);
  add.addEventListener('click', () => newRow(true));
  list.addEventListener('click', event => {
    const button = event.target.closest('[data-remove]');
    if (!button || list.children.length === 1) return;
    button.closest('.pre-slot').remove();
    updateRows();
    add.focus();
  });
  function updateTraining() {
    for (const section of form.querySelectorAll('[data-training]')) {
      section.hidden = section.disabled = section.dataset.training !== form.elements.type.value;
    }
  }
  updateTraining();
  form.addEventListener('change', event => {
    if (event.target.name === 'type') updateTraining();
  });
  submit.disabled = false;
  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (submit.disabled) return;
    const data = Object.fromEntries(new FormData(form));
    for (const name of ['day', 'start', 'end']) delete data[name];
    data.slots = Array.from(list.children, row => Object.fromEntries(
      Array.from(row.querySelectorAll('input,select'), field => [field.name, field.value])
    ));
    const display = text => {
      status.textContent = text;
      status.hidden = false;
      status.focus();
    };
    if (data.slots.some(slot => slot.start >= slot.end)) {
      display(form.dataset.invalid);
      return;
    }
    data.privacy = form.elements.privacy.checked;
    data.request = request;
    if (Object.keys(utm).length) data.utm = utm;
    submit.disabled = true;
    try {
      const result = await fetch('https://gestion.cecalicante.es/preinscripciones-api.php', {
        method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(data),
        credentials: 'omit', signal: AbortSignal.timeout(15000)
      });
      if (result.status !== 201) {
        display(result.status === 422 ? form.dataset.invalid : result.status === 429 ? form.dataset.limit : form.dataset.error);
        submit.disabled = false;
        return;
      }
      for (const field of form.querySelectorAll('input,select,textarea,button')) field.disabled = true;
      display(form.dataset.success);
    } catch {
      display(form.dataset.error);
      submit.disabled = false;
    }
  });
})();

