"""Generate the Spanish and English pages from the same layout."""
from html import escape
from pathlib import Path
from urllib.parse import quote
import json

PUBLIC = Path(__file__).resolve().parents[1]
ASSETS = PUBLIC / 'cec-assets'
DOMAIN = 'https://cecalicante.es'
TEXT = json.loads((PUBLIC / 'build/content.json').read_text())
SECTIONS = ['cursos', 'aulas', 'alquiler', 'nosotros', 'contacto']
ROOMS = [
    ('small', ['small', 'small-door', 'small-board', 'small-coffee', 'small-wide']),
    ('large', [file.stem.removesuffix('-960') for file in sorted(ASSETS.glob('large*-960.webp'))]),
]
CONTACT = 'info@cecalicante.es'
PHONE = '+34966221516'
ADDRESS = 'Calle Teniente Llorca, 4'
MAP = 'https://www.google.com/maps/dir/?api=1&amp;destination=' + quote(ADDRESS + ', 03009 Alicante')
ARROW = '<span aria-hidden="true">→</span>'


def asset(name):
    return '/cec-assets/' + name


def photo(name, alt, classes='', hero=False, thumbnail=False):
    extension = '.webp'
    slug = name if name == 'study' else f'{name}-{"420" if thumbnail else "800" if hero else "960"}'
    spec = ''
    if hero:
        sources = ', '.join(f'{asset(f"hero-{size}.webp")} {size}w' for size in (480, 800, 1152))
        spec = f' srcset="{sources}" sizes="(max-width: 680px) 100vw, 50vw" fetchpriority="high"'
    elif name != 'study' and not thumbnail:
        spec = f' srcset="{asset(name+"-420.webp")} 420w, {asset(name+"-960.webp")} 960w" sizes="(max-width: 680px) 90vw, 46vw"'
    if not hero:
        spec += ' loading="lazy" decoding="async"'
    return f'<img src="{asset(slug + extension)}" alt="{escape(alt)}" class="{classes}"{spec}>'


def button(label, href, classes='button', attrs=''):
    return f'<a class="{classes}" href="{href}" {attrs}>{escape(label)}{ARROW}</a>'


def logo(white, path):
    file = 'logo-white.svg' if white else 'logo.svg'
    return f'<a class="logo" href="{path}"><img src="{asset(file)}" alt="CEC · Centro de Estudios Campoamor"></a>'


def line_list(items, css=''):
    return f'<ul class="{css}">' + ''.join(f'<li>{escape(item)}</li>' for item in items) + '</ul>'


def card(t, idx):
    name, body, cta, alt = t['cards'][idx]
    photos = [('languages', 'portrait'), ('study', ''), ('hero', 'room-crop')]
    image, css = photos[idx]
    if image == 'hero':
        image = 'small'
    link = {
        0: button(cta, 'https://speakyu.com', 'text-link'),
        1: f'<span class="status">{escape(cta)}</span>',
        2: button(cta, '#contacto', 'text-link', 'data-topic="rental"')
    }[idx]
    return f'<article class="card" data-reveal><div class="image-frame">{photo(image, alt, css)}</div><div class="card-copy"><h3>{name}</h3><p>{body}</p>{link}</div></article>'


def room(t, idx):
    key, images = ROOMS[idx]
    name, capacity, description, features = t['rooms'][idx]
    alts = t[f'{key}_alts']
    if images:
        assert len(images) == len(alts), f'Check photo captions in {key}'
        triggers = []
        for i, (image, alt) in enumerate(zip(images, alts)):
            view = escape(t['gallery'][0])
            caption = f'<span class="photo-label">{view} ({len(images)})</span>' if i == 0 else ''
            css = ' room-primary' if i == 0 else ''
            triggers.append(f'<button type="button" class="image-frame{css}" data-gallery="{key}" data-full="{asset(image+"-960.webp")}" data-alt="{escape(alt)}" aria-label="{view} · {escape(alt)}">{photo(image, "", thumbnail=i>0)}{caption}</button>')
        media = triggers[0] + '<div class="thumbs">' + ''.join(triggers[1:]) + '</div>'
    else:
        media = f'<div class="room-placeholder"><p>{t["missing_images"]}</p></div>'
    return f'''<article class="room{' reverse' if idx else ''}" id="{key}" data-reveal>
    <div class="room-media">{media}</div>
    <div class="room-info"><p class="eyebrow">{capacity}</p><h3>{name}</h3><p>{description}</p>
    {line_list(features, 'facts')}{button(t["info"], "#contacto", "button", f'data-topic="{key}"')}</div>
    </article>'''


def form(t, lang, preview):
    fields = t['form']
    thank_you = '/gracias' if lang == 'es' else '/en/thanks/'
    options = ''.join(f'<option value="{escape(label)}" data-key="{key}">{escape(label)}</option>'
                      for key, label in zip(('general','languages','rental','small','large'), t['topics']))
    action = '' if preview else f' action="https://formsubmit.co/{CONTACT}" method="post"'
    notice = f'<p class="form-result" role="status" hidden>{t["preview_result"]}</p>' if preview else ''
    legal = DOMAIN + '/privacidad' if preview else '/privacidad'
    return f'''<form id="enquiry"{action}>
      <input type="hidden" name="_subject" value="Nueva consulta · Centro de Estudios Campoamor">
      <input type="hidden" name="_template" value="table">
      <input type="hidden" name="_next" value="{DOMAIN}{thank_you}">
      <div hidden><input name="_honey" tabindex="-1" autocomplete="off"></div>
      <label class="field">{fields[0]}<input name="Nombre" maxlength="120" autocomplete="name" required></label>
      <div class="form-row">
        <label class="field">{fields[1]}<input name="email" type="email" maxlength="254" autocomplete="email" required></label>
        <label class="field">{fields[2]}<input name="Telefono" type="tel" maxlength="35" autocomplete="tel"></label>
      </div>
      <label class="field">{fields[3]}<select name="Motivo" id="topic">{options}</select></label>
      <label class="field">{fields[4]}<textarea name="Mensaje" rows="4" maxlength="3000" required></textarea></label>
      <label class="consent"><input type="checkbox" name="Acepta_Privacidad" value="Sí" required><span>{fields[5]} <a href="{legal}" target="_blank" rel="noopener">{fields[6]}</a> {fields[7]}</span></label>
      <button class="button" type="submit">{fields[8]}{ARROW}</button>{notice}
    </form>'''


def body(lang, preview=False):
    t = TEXT[lang]
    home = '#top' if preview else '/' if lang == 'es' else '/en/'
    legal_prefix = DOMAIN if preview else ''
    nav = ''.join(f'<a href="#{section}">{label}</a>' for section, label in zip(SECTIONS, t['nav']))
    locales = ('es', 'en')
    langs = ''.join(
        f'''<a href="{("#" + locale) if preview else ("/?lang=es" if locale == "es" else "/en/?lang=en")}" data-language="{locale}" hreflang="{locale}" lang="{locale}"{(' aria-current="page"' if lang == locale else '')}>{locale.upper()}</a>'''
        for locale in locales
    )
    wa = 'https://wa.me/' + PHONE[1:] + '?text=' + quote(t['whatsapp_text'])
    legal_paths = ['/aviso-legal', '/privacidad', '/cookies']
    legal = ''.join(f'<a href="{legal_prefix+link}">{label}</a>' for link, label in zip(legal_paths, t['legal']))
    gallery = t['gallery']
    founder = 'María · Profesora de español y cofundadora de CEC' if lang == 'es' else 'María · Spanish teacher and CEC co-founder'
    return f'''
<a class="skip" href="#main">{t['skip']}</a>
<header class="header" id="top">
  <div class="wrap header-inner">
    {logo(False, home)}
    <button class="menu-toggle" type="button" aria-controls="nav" aria-expanded="false">{t['menu']} <span aria-hidden="true">☰</span></button>
    <nav class="nav" id="nav" aria-label="{t['menu']}">{nav}<span class="language" aria-label="{t['language']}">{langs}</span></nav>
  </div>
</header>
<main id="main">
  <section class="hero">
    <div class="hero-copy"><p class="eyebrow">Campoamor · Alicante</p><h1>{t['hero']}</h1><p>{t['intro']}</p>
      <div class="actions">{button(t['hero_actions'][0], '#cursos')}{button(t['hero_actions'][1], '#alquiler', 'button outline')}</div>
    </div>
    <figure class="hero-image">{photo('hero', t['hero_alt'], hero=True)}<figcaption>{t['hero_caption']}</figcaption></figure>
  </section>
  <section class="wrap section" id="cursos">
    <div class="section-head"><h2>{t['areas']}</h2></div>
    <div class="cards">{''.join(card(t, i) for i in range(3))}</div>
  </section>
  <section class="spaces section" id="aulas"><div class="wrap">
    <div class="section-head"><h2>{t['nav'][1]}</h2><p>{t['spaces_intro']}</p></div>
    {room(t, 0)}{room(t, 1)}
  </div></section>
  <section class="dark section" id="alquiler"><span id="actividades"></span><div class="wrap cowork" data-reveal>
    <div><p class="eyebrow">{t['nav'][2]}</p><h2>{t['cowork_title']}</h2><p>{t['cowork_intro']}</p>
    <div class="actions">{button(t['cards'][2][2], '#contacto', 'button', 'data-topic="rental"')}</div></div>
    {line_list(t['audience'])}
  </div></section>
  <section class="section wrap about" id="nosotros" data-reveal>
    <div class="about-grid"><div><p class="eyebrow">{t['nav'][3]}</p><h2>{t['about_title']}</h2><p>{t['about_copy']}</p></div>
    <figure class="founder"><div class="image-frame">{photo('languages', founder)}</div><figcaption>{founder}</figcaption></figure></div>
  </section>
  <section class="section contact" id="contacto"><span id="faqs"></span><div class="wrap contact-grid">
    <div><p class="eyebrow">{t['nav'][4]}</p><h2>{t['contact_title']}</h2><p>{t['contact_copy']}</p>
      <div class="contact-tools">{button(t['whatsapp'],wa,'text-link')}<p><a href="tel:{PHONE}">966 22 15 16</a><a href="mailto:{CONTACT}">{CONTACT}</a></p></div>
      <div class="location"><h3>{t['visit']}</h3><address>{ADDRESS}<br>03009 Alicante, España</address><p>{t['location']}</p>{button(t['map'], MAP, 'text-link')}</div>
    </div>
    {form(t, lang, preview)}
  </div></section>
</main>
<footer class="dark footer"><div class="wrap">
  <div class="footer-inner">{logo(True, home)}<div class="footer-links">
    <a href="https://www.instagram.com/cecalicante/">Instagram</a><a href="https://campus.cecalicante.es">{t['legal'][4]}</a>{legal}
    <button type="button" data-cookies-open>{t['legal'][3]}</button>
  </div></div><p class="footer-legal">Centro de Estudios Campoamor · CEC Alicante</p>
</div></footer>
<aside class="cookie" id="cookies-panel" aria-label="{t['cookie'][0]}" hidden>
  <p>{t['cookie'][1]} <a href="{legal_prefix}/cookies">{t['legal'][2]}</a></p>
  <div class="actions"><button type="button" class="button" data-cookie="si">{t['cookie'][2]}</button><button type="button" class="button" data-cookie="no">{t['cookie'][3]}</button></div>
</aside>
<dialog id="gallery" aria-label="{gallery[0]}" data-of="{gallery[4]}">
  <div class="gallery-tools"><strong id="gallery-caption"></strong><button type="button" data-gallery-close aria-label="{gallery[1]}">✕</button></div>
  <img class="gallery-image" src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" alt="">
  <div class="gallery-tools"><button type="button" data-step="-1" aria-label="{gallery[2]}">←</button><span id="gallery-count" aria-live="polite"></span><button type="button" data-step="1" aria-label="{gallery[3]}">→</button></div>
</dialog>'''


def head(lang):
    t = TEXT[lang]
    page = '/' if lang == 'es' else '/en/'
    share_photo = DOMAIN + asset('hero-1152.webp')
    org = {
        '@context': 'https://schema.org', '@type': ['EducationalOrganization', 'LocalBusiness'],
        '@id': DOMAIN + '/#centro', 'name': 'Centro de Estudios Campoamor',
        'alternateName': 'CEC Alicante', 'url': DOMAIN + '/', 'logo': DOMAIN + asset('logo.svg'),
        'image': share_photo, 'email': CONTACT, 'telephone': PHONE,
        'address': {'@type': 'PostalAddress', 'streetAddress': ADDRESS, 'postalCode': '03009',
                    'addressLocality': 'Alicante', 'addressCountry': 'ES'},
        'sameAs': ['https://www.instagram.com/cecalicante/']
    }
    return f'''<title>{t["title"]}</title><meta name="description" content="{escape(t['description'])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{DOMAIN+page}">
<link rel="alternate" hreflang="es" href="{DOMAIN}/">
<link rel="alternate" hreflang="en" href="{DOMAIN}/en/">
<link rel="alternate" hreflang="x-default" href="{DOMAIN}/en/">
<meta property="og:type" content="website"><meta property="og:site_name" content="CEC Alicante">
<meta property="og:title" content="{t['title']}"><meta property="og:description" content="{escape(t['description'])}">
<meta property="og:url" content="{DOMAIN+page}"><meta property="og:image" content="{share_photo}">
<meta property="og:locale" content="{'es_ES' if lang=='es' else 'en_GB'}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(org, ensure_ascii=False)}</script>'''


def document(lang):
    return f'''<!doctype html>
<html lang="{lang}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{head(lang)}
<link rel="icon" href="{asset('favicon.png')}">
<script src="{asset('language.js')}"></script>
<link rel="stylesheet" href="{asset('site.css')}">
<script src="{asset('site.js')}" defer></script>
</head><body>{body(lang)}</body></html>'''


def build():
    (PUBLIC / 'en/thanks').mkdir(parents=True, exist_ok=True)
    (PUBLIC / 'index.html').write_text(document('es'))
    (PUBLIC / 'en/index.html').write_text(document('en'))
    title, description, back = TEXT['en']['thanks']
    (PUBLIC / 'en/thanks/index.html').write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,follow"><title>{title} · CEC</title><link rel="stylesheet" href="{asset('site.css')}"></head><body><main class="wrap section"><h1>{title}</h1><p>{description}</p><div class="actions">{button(back,'/en/')}</div></main></body></html>''')


if __name__ == '__main__':
    build()
