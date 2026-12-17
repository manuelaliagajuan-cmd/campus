"""Generate every language from the shared public layout."""
from html import escape
from pathlib import Path
from urllib.parse import quote
import json
from xml.etree import ElementTree as ET

from localize import LANGUAGES, route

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
MAP_NAME = quote('Centro de Estudios Campoamor | CEC Alicante')
MAP_PLACE_ID = 'ChIJQ-NWUb83Yg0RD2GPT5xDOxM'
MAP_FEATURE_ID = quote('0xd6237bf5156e343:0x133b439c4f8f610f', safe='')
MAP = f'https://www.google.com/maps/search/?api=1&query={MAP_NAME}&query_place_id={MAP_PLACE_ID}'
LOGO_VERSION = 'cec-45'
STYLE_VERSION = 'cec-como-llegar'
SCRIPT_VERSION = 'cec-lista-espera'
SPANISH_PRICES_PATH = '/pdf/precios-espanol-cec-2026-2027.pdf'
MAP_EMBED = (
    'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!'
    '1d3128.78517432987!2d-0.4872215!3d38.3539498!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1'
    f'!3m3!1m2!1s{MAP_FEATURE_ID}!2s{MAP_NAME}!5e0!3m2!1ses!2ses!4v1791133835151!5m2!1ses!2ses'
)
DOWNLOAD_ICON = '<svg aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/></svg>'
TRAM_ICON = '<svg aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="5" width="14" height="14" rx="3"/><path d="M9 2h6m-3 0v3M5 12h14M8 19l-2 3m10-3 2 3M9 16h.01m6 0h.01"/></svg>'
WAITLIST_LEVELS = ('waitlist-primary', 'waitlist-secondary', 'waitlist-baccalaureate')
VERSIONS = {lang: DOMAIN + route(lang) for lang in LANGUAGES} | {'x-default': DOMAIN + route('es')}

WHATSAPP_ICON = 'M12.031 0C5.385 0 0 5.388 0 12.042c0 2.124.553 4.195 1.604 6.012L.263 24l6.104-1.603a11.95 11.95 0 005.664 1.425h.005c6.645 0 12.03-5.388 12.03-12.042S18.677 0 12.031 0zm0 21.84c-1.796 0-3.553-.483-5.097-1.398l-.365-.216-3.784.992.999-3.69-.236-.376A9.972 9.972 0 012.047 12.04C2.047 6.536 6.53 2.05 12.036 2.05s9.984 4.486 9.984 9.99-4.478 9.98-9.989 9.98zm5.485-7.493c-.301-.151-1.782-.88-2.059-.98-.277-.1-.479-.151-.68.151-.201.302-.78 1.025-.956 1.226-.176.202-.352.227-.653.076-1.558-.785-2.673-1.464-3.72-3.235-.176-.301-.019-.464.132-.614.135-.135.301-.352.452-.529.151-.176.201-.301.301-.502.1-.202.05-.378-.025-.529-.076-.151-.68-1.637-.932-2.242-.245-.589-.494-.509-.68-.518-.176-.009-.377-.009-.578-.009-.201 0-.528.075-.804.377-.277.302-1.055 1.03-1.055 2.515s1.08 2.916 1.231 3.117c.151.201 2.126 3.245 5.148 4.549.719.31 1.28.495 1.718.633.721.228 1.378.196 1.895.119.58-.086 1.782-.729 2.033-1.433.251-.704.251-1.307.176-1.433-.076-.126-.277-.202-.578-.352z'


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
    return f'<a class="{classes}" href="{href}" {attrs}>{escape(label)}</a>'


def logo(white, path):
    file = 'logo-white.svg' if white else 'logo.svg'
    return f'<a class="logo" href="{path}"><img src="{asset(file)}?v={LOGO_VERSION}" width="936" height="254" alt="CEC · Centro de Estudios Campoamor"></a>'


def line_list(items, css=''):
    return f'<ul class="{css}">' + ''.join(f'<li>{escape(item)}</li>' for item in items) + '</ul>'


def travel_options(t):
    icons = ('P', 'P', TRAM_ICON)
    rows = ''.join(
        f'<li><span class="travel-icon" aria-hidden="true">{icon}</span>'
        f'<div><strong>{escape(label)}</strong><br>{escape(description)}</div></li>'
        for icon, (label, description) in zip(icons, t['travel_options'], strict=True)
    )
    return f'<h4 class="travel-title">{escape(t["travel_title"])}</h4><ul class="travel-options">{rows}</ul>'


def waitlist(t):
    title, action, _, levels = t['waitlist']
    choices = ''.join(
        f'<label><input type="radio" name="waitlist-level" value="{key}" required><span>{escape(label)}</span></label>'
        for key, label in zip(WAITLIST_LEVELS, levels, strict=True)
    )
    return f'''<div class="waitlist">
      <fieldset><legend>{escape(title)}</legend><div class="waitlist-levels">{choices}</div></fieldset>
      {button(action, '#enquiry', 'button', 'data-waitlist')}
    </div>'''


def card(t, idx, lang):
    name, body, cta, alt = t['cards'][idx]
    photos = [('languages', 'portrait'), ('study', ''), ('small', 'room-crop')]
    image, css = photos[idx]
    status = ''
    actions = ''
    if idx == 0:
        prices, download = t['spanish_prices']
        view = button(prices, SPANISH_PRICES_PATH, 'button card-primary', 'target="_blank" rel="noopener" hreflang="es"')
        online = button(cta, 'https://speakyu.com', 'text-link card-online', 'target="_blank" rel="noopener noreferrer"')
        landing = button('Ver idiomas', '/idiomas/', 'text-link') if lang == 'es' else ''
        actions = (
            f'<div class="card-actions">{landing}{view}{online}'
            f'<a class="pdf-download" href="{SPANISH_PRICES_PATH}" hreflang="es" download>{DOWNLOAD_ICON}{escape(download)}</a></div>'
        )
    elif idx == 1:
        status = f'<span class="status">{escape(cta)}</span>'
        actions = (button('Conocer el refuerzo académico', '/refuerzo-academico/', 'text-link') if lang == 'es' else '') + waitlist(t)
    else:
        actions = button(cta, '#contacto', 'text-link card-rental', 'data-topic="rental"')
    return f'<article class="card" data-reveal><div class="image-frame">{photo(image, alt, css)}</div><div class="card-copy">{status}<h3>{name}</h3><p>{body}</p>{actions}</div></article>'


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
    {line_list(features, 'facts')}{button(t["info"], "#contacto", "button", 'data-topic="rental"')}</div>
    </article>'''


def form(t, lang, *, english_waitlist=False):
    fields = t['form']
    sending, error, email_link = t['form_status']
    waitlist_title, _, optional_message, levels = t['waitlist']
    options = ''.join(f'<option value="{escape(label)}" data-key="{key}">{escape(label)}</option>'
                      for key, label in zip(('general','languages','rental'), t['topics'], strict=True))
    waitlist_options = ''.join(
        f'<option value="{key}" data-waitlist-option>{escape(label)}</option>'
        for key, label in zip(WAITLIST_LEVELS, levels, strict=True)
    )
    topic = f'<label class="field">{fields[3]}<select name="Motivo" id="topic">{options}<optgroup label="{escape(waitlist_title)}">{waitlist_options}</optgroup></select></label>'
    message = f'<label class="field"><span data-message-label>{fields[4]}</span><span data-message-optional hidden>{escape(optional_message)}</span><textarea name="Mensaje" rows="4" maxlength="3000" required></textarea></label>'
    submit = fields[8]
    if english_waitlist:
        topic = '<input type="hidden" name="Motivo" value="waitlist-english">'
        message = f'<label class="field">{escape(optional_message)}<textarea name="Mensaje" rows="3" maxlength="3000"></textarea></label>'
        submit = 'Apuntarme a la lista de espera'
    return f'''<form id="enquiry" action="/contacto.php" method="post">
      <input type="hidden" name="_lang" value="{lang}">
      <p class="form-result" role="status" hidden>{sending}</p>
      <p class="form-result" data-form-error role="alert" hidden>{error} <a href="mailto:{CONTACT}">{email_link}</a>.</p>
      <div hidden><input name="_honey" tabindex="-1" autocomplete="off"></div>
      <label class="field">{fields[0]}<input name="Nombre" maxlength="120" autocomplete="name" required></label>
      <div class="form-row">
        <label class="field">{fields[1]}<input name="email" type="email" maxlength="254" autocomplete="email" required></label>
        <label class="field">{fields[2]}<input name="Telefono" type="tel" maxlength="35" autocomplete="tel"></label>
      </div>
      {topic}
      {message}
      <label class="consent"><input type="checkbox" name="Acepta_Privacidad" value="Sí" required><span>{fields[5]} <a href="/privacidad" target="_blank" rel="noopener">{fields[6]}</a> {fields[7]}</span></label>
      <button class="button" type="submit">{submit}</button>
    </form>'''


def body(lang):
    t = TEXT[lang]
    home = route(lang)
    nav = ''.join(f'<a href="#{section}">{label}</a>' for section, label in zip(SECTIONS, t['nav']))
    if lang == 'es':
        nav = nav.replace('<a href="#cursos">Formación</a>', '<details class="formation-menu"><summary>Formación</summary><div class="formation-links"><a href="#cursos">Toda la formación</a><a href="/idiomas/">Idiomas</a><a href="/refuerzo-academico/">Refuerzo académico</a></div></details>', 1)
    langs = ''.join(
        f'''<a href="{route(locale)}?lang={locale}" data-language="{locale}" hreflang="{locale}" lang="{locale}"{' aria-current="page"' if lang == locale else ''}><bdi>{name}</bdi></a>'''
        for locale, (name, _, _) in LANGUAGES.items()
    )
    wa = 'https://wa.me/' + PHONE[1:] + '?text=' + quote(t['whatsapp_text'])
    legal_paths = ['/aviso-legal', '/privacidad', '/cookies']
    legal = ''.join(f'<a href="{link}">{label}</a>' for link, label in zip(legal_paths, t['legal']))
    gallery = t['gallery']
    founder = t['founder']
    to_top, help_text, top_text = t['controls']
    return f'''
<a class="skip" href="#main">{t['skip']}</a>
<header class="header">
  <div class="wrap header-inner">
    {logo(False, home)}
    <button class="menu-toggle" type="button" aria-controls="nav" aria-expanded="false">{t['menu']} <span aria-hidden="true">☰</span></button>
    <nav class="nav" id="nav" aria-label="{t['menu']}">{nav}</nav>
    <details class="language" translate="no">
      <summary aria-label="{t['language']}"><span aria-hidden="true">{lang.split('-')[0].upper()} ⌄</span></summary>
      <div class="language-options">{langs}</div>
    </details>
  </div>
</header>
<main id="main">
  <section class="hero">
    <div class="hero-copy"><p class="eyebrow">Campoamor · Alicante</p><h1 id="page-title" tabindex="-1">{t['hero']}</h1><p>{t['intro']}</p>
      <div class="actions">{button(t['hero_actions'][0], '#cursos', 'button button-cut')}{button(t['hero_actions'][1], '#alquiler', 'button outline')}</div>
    </div>
    <figure class="hero-image">{photo('hero', t['hero_alt'], hero=True)}<figcaption>{t['hero_caption']}</figcaption></figure>
  </section>
  <section class="wrap section" id="cursos">
    <div class="section-head"><h2>{t['areas']}</h2></div>
    <div class="cards">{''.join(card(t, i, lang) for i in range(3))}</div>
  </section>
  <section class="spaces section" id="aulas"><div class="wrap">
    <div class="section-head"><h2>{t['nav'][1]}</h2><p>{t['spaces_intro']}</p></div>
    {room(t, 0)}{room(t, 1)}
  </div></section>
  <section class="dark section band-cut" id="alquiler"><span id="actividades"></span><div class="wrap cowork" data-reveal>
    <div><p class="eyebrow">{t['nav'][2]}</p><h2>{t['cowork_title']}</h2><p>{t['cowork_intro']}</p>
    <div class="actions">{button(t['cards'][2][2], '#contacto', 'button button-cut', 'data-topic="rental"')}</div></div>
    {line_list(t['audience'])}
  </div></section>
  <section class="section wrap about" id="nosotros" data-reveal>
    <div class="about-grid"><div><p class="eyebrow">{t['nav'][3]}</p><h2>{t['about_title']}</h2><p>{t['about_copy']}</p></div>
    <figure class="founder"><div class="image-frame">{photo('languages', founder)}</div><figcaption>{founder}</figcaption></figure></div>
  </section>
  <section class="section contact" id="contacto"><span id="faqs"></span><div class="wrap contact-grid">
    <div><p class="eyebrow">{t['nav'][4]}</p><h2>{t['contact_title']}</h2><p>{t['contact_copy']}</p>
      <div class="contact-tools">{button(t['whatsapp'],wa,'text-link')}<p><a href="tel:{PHONE}">966 22 15 16</a><a href="mailto:{CONTACT}">{CONTACT}</a></p></div>
      <div class="location">
        <h3>{t['visit']}</h3><address>{ADDRESS}<br>03009 Alicante, España</address>
        <iframe class="location-map" title="{escape(t['visit'])} · Centro de Estudios Campoamor" src="{escape(MAP_EMBED)}" width="360" height="250" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
        <p>{t['location']}</p>
        {travel_options(t)}
        {button(t['map'], escape(MAP), 'text-link', 'target="_blank" rel="noopener"')}
      </div>
    </div>
    {form(t, lang)}
  </div></section>
</main>
<footer class="dark footer"><div class="wrap">
  <div class="footer-inner">{logo(True, home)}<div class="footer-links">
    <a href="https://www.instagram.com/cecalicante/">Instagram</a><a href="https://campus.cecalicante.es">{t['legal'][4]}</a>{legal}
    <button type="button" data-cookies-open>{t['legal'][3]}</button>
  </div></div><p class="footer-legal">Centro de Estudios Campoamor · CEC Alicante</p>
</div></footer>
<aside class="cookie" id="cookies-panel" aria-label="{t['cookie'][0]}" hidden>
  <p>{t['cookie'][1]} <a href="/cookies">{t['legal'][2]}</a></p>
  <div class="actions"><button type="button" class="button" data-cookie="si">{t['cookie'][2]}</button><button type="button" class="button" data-cookie="no">{t['cookie'][3]}</button></div>
</aside>
<div class="floating-actions">
  <a id="btn-arriba" class="floating-button" href="#top" aria-label="{to_top}">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.4" aria-hidden="true"><path d="M5 10l7-7m0 0l7 7m-7-7v18"/></svg>
    <span class="visually-hidden">{top_text}</span>
  </a>
  <a id="btn-whatsapp" class="floating-button" href="{wa}" aria-label="{t['whatsapp']}" target="_blank" rel="noopener noreferrer">
    <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WHATSAPP_ICON}"/></svg>
    <span class="wa-tooltip" aria-hidden="true">{help_text}</span>
  </a>
</div>
<dialog id="gallery" aria-label="{gallery[0]}" data-of="{gallery[4]}">
  <div class="gallery-tools"><strong id="gallery-caption"></strong><button type="button" data-gallery-close aria-label="{gallery[1]}">✕</button></div>
  <img class="gallery-image" src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" alt="">
  <div class="gallery-tools"><button type="button" data-step="-1" aria-label="{gallery[2]}">←</button><span id="gallery-count" aria-live="polite"></span><button type="button" data-step="1" aria-label="{gallery[3]}">→</button></div>
</dialog>'''


def head(lang):
    t = TEXT[lang]
    page = route(lang)
    alternate = '\n'.join(f'<link rel="alternate" hreflang="{code}" href="{url}">' for code, url in VERSIONS.items())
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
{alternate}
<meta property="og:type" content="website"><meta property="og:site_name" content="CEC Alicante">
<meta property="og:title" content="{t['title']}"><meta property="og:description" content="{escape(t['description'])}">
<meta property="og:url" content="{DOMAIN+page}"><meta property="og:image" content="{share_photo}">
<meta property="og:locale" content="{LANGUAGES[lang][1]}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(org, ensure_ascii=False)}</script>'''


def document(lang):
    extra_styles = '<link rel="stylesheet" href="/cec-assets/refuerzo.css?v=1">\n' if lang == 'es' else ''
    script_version = 'cec-refuerzo' if lang == 'es' else SCRIPT_VERSION
    return f'''<!doctype html>
<html lang="{lang}" dir="{LANGUAGES[lang][2]}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{head(lang)}
<link rel="icon" href="{asset('favicon.png')}">
<script src="{asset('language.js')}?v=cec-es"></script>
<link rel="stylesheet" href="{asset('site.css')}?v={STYLE_VERSION}">
{extra_styles}<script src="{asset('site.js')}?v={script_version}" defer></script>
</head><body id="top">{body(lang)}</body></html>'''


def build():
    for lang in LANGUAGES:
        target = PUBLIC / route(lang).strip('/')
        target.mkdir(exist_ok=True)
        (target / 'index.html').write_text(document(lang))
        if lang == 'es':
            continue
        (target / 'thanks').mkdir(exist_ok=True)
        title, description, back = TEXT[lang]['thanks']
        (target / 'thanks/index.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{LANGUAGES[lang][2]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,follow"><title>{title} · CEC</title><link rel="stylesheet" href="{asset('site.css')}?v={STYLE_VERSION}"></head><body><main class="wrap section"><h1>{title}</h1><p>{description}</p><div class="actions">{button(back, route(lang))}</div></main></body></html>''')

    idiomas = PUBLIC / 'idiomas'
    idiomas.mkdir(exist_ok=True)
    template = (PUBLIC / 'build/idiomas.html').read_text()
    (idiomas / 'index.html').write_text(template.replace(
        '<!-- ENGLISH_WAITLIST_FORM -->', form(TEXT['es'], 'es', english_waitlist=True)
    ))

    xhtml = 'http://www.w3.org/1999/xhtml'
    ET.register_namespace('xhtml', xhtml)
    sitemap = ET.Element('urlset', xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
    for lang in LANGUAGES:
        entry = ET.SubElement(sitemap, 'url')
        ET.SubElement(entry, 'loc').text = VERSIONS[lang]
        for code, url in VERSIONS.items():
            ET.SubElement(entry, f'{{{xhtml}}}link', rel='alternate', hreflang=code, href=url)
    ET.SubElement(ET.SubElement(sitemap, 'url'), 'loc').text = DOMAIN + '/comprar.html'
    ET.SubElement(ET.SubElement(sitemap, 'url'), 'loc').text = DOMAIN + '/refuerzo-academico/'
    ET.SubElement(ET.SubElement(sitemap, 'url'), 'loc').text = DOMAIN + '/idiomas/'
    ET.indent(sitemap)
    ET.ElementTree(sitemap).write(PUBLIC / 'sitemap.xml', encoding='utf-8', xml_declaration=True)


if __name__ == '__main__':
    build()
