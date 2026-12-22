(() => {
  const panel = document.querySelector('[data-catalog-filters]');
  if (panel) {
    const cards = [...document.querySelectorAll('[data-course-card]')];
    const count = document.querySelector('[data-catalog-count] span');
    const empty = document.querySelector('[data-catalog-empty]');
    function filter() {
      const mode = panel.querySelector('input[name="mode"]:checked').value;
      const kind = panel.querySelector('input[name="kind"]:checked').value;
      let visible = 0;
      for (const card of cards) {
        card.hidden = !((mode === 'all' || card.dataset.mode === mode) &&
          (kind === 'all' || card.dataset.kind === kind));
        if (!card.hidden) visible++;
      }
      count.textContent = visible;
      empty.hidden = visible !== 0;
    }
    panel.hidden = false;
    panel.addEventListener('change', filter);
    panel.querySelector('[data-catalog-reset]').addEventListener('click', () => {
      for (const input of panel.querySelectorAll('input[value="all"]')) input.checked = true;
      filter();
    });
    filter();
  }
  const link = document.querySelector('[data-course-enrol]');
  if (link) {
    const rate = document.querySelector('input[name="course-rate"]:checked');
    function update(input) {
      // Transfer the selected course and tariff, retaining campaign attribution.
      const url = new URL(input.value, location.origin);
      for (const [key,value] of new URLSearchParams(location.search)) {
        if (key.startsWith('utm_')) url.searchParams.set(key,value);
      }
      link.href = url.href;
    }
    for (const input of document.querySelectorAll('input[name="course-rate"]'))
      input.addEventListener('change', () => update(input));
    if (rate) update(rate);
  }
})();
