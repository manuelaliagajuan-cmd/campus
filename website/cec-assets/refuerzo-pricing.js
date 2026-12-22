(() => {
  const cards = Array.from(document.querySelectorAll('.ref-stage'));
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
    card.setAttribute('data-pricing-ready', '');
    card.addEventListener('pointerenter', event => {
      if (event.pointerType === 'mouse') open(card);
    });
    card.addEventListener('pointerleave', event => {
      if (event.pointerType === 'mouse') close(card);
    });
    trigger.addEventListener('pointerdown', event => { pointerType = event.pointerType; });
    trigger.addEventListener('click', event => {
      if (event.detail !== 0 && (event.pointerType || pointerType) === 'mouse') return;
      if (card.hasAttribute('data-price-open')) close(card);
      else open(card);
    });
    card.addEventListener('focusout', event => {
      if (!card.contains(event.relatedTarget) && !card.matches(':hover')) close(card);
    });
  });
  document.addEventListener('pointerdown', event => {
    cards.filter(card => !card.contains(event.target)).forEach(close);
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape') cards.forEach(close);
  });
  window.addEventListener('blur', () => cards.forEach(close));
})();
