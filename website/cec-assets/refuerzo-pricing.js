(() => {
  const cards = Array.from(document.querySelectorAll('.ref-stage'))
    .filter(card => card.querySelector('.ref-price-trigger'));
  const hover = window.matchMedia('(hover: hover) and (pointer: fine)');
  const close = card => {
    card.removeAttribute('data-price-open');
    card.querySelector('.ref-price-trigger').setAttribute('aria-expanded', 'false');
  };
  const open = card => {
    cards.filter(other => other !== card).forEach(close);
    card.setAttribute('data-price-open', '');
    card.querySelector('.ref-price-trigger').setAttribute('aria-expanded', 'true');
  };
  cards.forEach(card => {
    const trigger = card.querySelector('.ref-price-trigger');
    let pointerType = '';
    let keyboardOpen = false;
    card.setAttribute('data-pricing-ready', '');
    card.addEventListener('pointerenter', event => {
      if (hover.matches && event.pointerType === 'mouse') open(card);
    });
    card.addEventListener('pointerleave', event => {
      if (hover.matches && event.pointerType === 'mouse') close(card);
    });
    trigger.addEventListener('pointerdown', event => { pointerType = event.pointerType; });
    trigger.addEventListener('pointercancel', () => { pointerType = ''; });
    trigger.addEventListener('click', event => {
      const actualPointer = pointerType || event.pointerType;
      pointerType = '';
      keyboardOpen = event.detail === 0;
      // Only a confirmed mouse on a hover-capable device uses hover alone.
      // Touch and legacy/synthetic clicks must still toggle the price.
      if (!keyboardOpen && hover.matches && actualPointer === 'mouse' && card.matches(':hover')) return;
      if (card.hasAttribute('data-price-open')) close(card);
      else open(card);
    });
    card.addEventListener('focusout', event => {
      // Mobile browsers can blur a tapped button without moving focus.
      if (keyboardOpen && !card.contains(event.relatedTarget) && !(hover.matches && card.matches(':hover'))) close(card);
      keyboardOpen = false;
    });
  });
  const closeOutside = event => {
    cards.filter(card => !card.contains(event.target)).forEach(close);
  };
  document.addEventListener('pointerdown', closeOutside);
  document.addEventListener('click', closeOutside);
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape') cards.forEach(close);
  });
  window.addEventListener('blur', () => cards.forEach(close));
})();
