(() => {
  const form = document.querySelector('#pre-form');
  const template = document.querySelector('#pre-slot');
  const list = document.querySelector('#pre-slots');
  const add = document.querySelector('#pre-add');
  const status = document.querySelector('#pre-status');
  const submit = form.querySelector('button[type="submit"]');
  const request = Array.from(crypto.getRandomValues(new Uint8Array(16)), x => x.toString(16).padStart(2, '0')).join('');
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
  form.addEventListener('change', event => {
    if (event.target.name !== 'type') return;
    for (const section of form.querySelectorAll('[data-training]')) {
      section.hidden = section.disabled = section.dataset.training !== form.elements.type.value;
    }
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
