async function loadAddaCalendar(visit) {
  const status = visit.querySelector('[data-adda-status]');
  try {
    const response = await fetch('/adda-agenda.php', { cache: 'no-store' });
    if (!response.ok) return;
    const schedule = await response.json();
    if (!schedule.ok) return;

    const locale = document.documentElement.lang;
    const dayLabel = new Intl.DateTimeFormat(locale, { weekday: 'long', month: 'short', day: 'numeric', timeZone: 'UTC' });
    const updatedLabel = new Intl.DateTimeFormat(locale, { dateStyle: 'medium', timeStyle: 'short', timeZone: 'Europe/Madrid' });
    const days = document.createElement('ol');
    days.className = 'cec-visit-days';
    const day = new Date(schedule.today + 'T00:00:00Z');

    for (let offset = 0; offset < 7; offset += 1) {
      const date = day.toISOString().slice(0, 10);
      const item = document.createElement('li');
      const heading = document.createElement('strong');
      heading.textContent = (offset === 0 ? visit.dataset.today + ' · ' : '') + dayLabel.format(day);
      item.append(heading);
      if (offset === 0) item.setAttribute('aria-current', 'date');

      const events = schedule.events.filter(event => event.date === date);
      if (events.length) {
        item.setAttribute('data-has-events', '');
        const list = document.createElement('ul');
        for (const event of events) {
          const entry = document.createElement('li');
          entry.textContent = (event.time || visit.dataset.unknown) + ' · ' + event.title;
          if (event.trafficFrom) {
            const notice = document.createElement('small');
            const earlier = event.previousDay ? ' (' + visit.dataset.previousDay + ')' : '';
            notice.textContent = visit.dataset.traffic + ' ' + event.trafficFrom + earlier;
            entry.append(notice);
          }
          list.append(entry);
        }
        item.append(list);
      } else {
        const empty = document.createElement('span');
        empty.textContent = visit.dataset.empty;
        item.append(empty);
      }
      days.append(item);
      day.setUTCDate(day.getUTCDate() + 1);
    }

    status.textContent = visit.dataset.updated + ' · ' + updatedLabel.format(new Date(schedule.updated));
    status.before(days);
  } catch {
    // The static fallback and link to the official programme remain visible.
  }
}

document.querySelectorAll('[data-adda]').forEach(loadAddaCalendar);
