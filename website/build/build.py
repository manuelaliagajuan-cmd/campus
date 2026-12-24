"""Generate every language from the shared public layout."""
from html import escape
from pathlib import Path
from urllib.parse import quote
import json
import re
from xml.etree import ElementTree as ET

from localize import LANGUAGES, route
from visit import ASSETS as VISIT_ASSETS, travel_guide
from preinscripciones import CTA, HOME_ACTIONS, pre_route, render_pre, extra
from catalog import COURSES, catalogue, course_route, detail
from footer_copy import FOOTER
from home_redesign import hero as film_hero, faq as home_faq, CONTACT_COPY, HERO, SPANISH_HOME_CARD
from services import COPY as SERVICE_COPY, render as render_services
from legal_copy import LEGAL_SLUGS, legal_route, render_legal

PUBLIC = Path(__file__).resolve().parents[1]
ASSETS = PUBLIC / 'cec-assets'
DOMAIN = 'https://cecalicante.es'
TEXT = json.loads((PUBLIC / 'build/content.json').read_text())
SECTIONS = ['cursos', 'aulas', 'alquiler', 'nosotros', 'contacto']
ROOMS = [
    ('small', ['small-actual', 'small', 'small-door', 'small-board', 'small-coffee', 'small-wide']),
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
SCRIPT_VERSION = 'cec-header-3'
CHROME_ASSETS = '\n'.join((
    '<link rel="stylesheet" href="/cec-assets/site.css?v=cec-header-3">',
    '<script src="/cec-assets/language.js?v=cec-header-2"></script>',
    f'<script src="/cec-assets/site.js?v={SCRIPT_VERSION}" defer></script>',
))
SERVICES = ('idiomas', 'refuerzo-academico', 'alquiler-de-aulas', 'sobre-nosotros', 'ingles', 'servicios', 'asesoramiento-legal')
TEACHING_LINKS = {
    'es': ('Español', 'Inglés', 'Refuerzo escolar'),
    'en': ('Spanish', 'English', 'Academic support'),
    'fr': ('Espagnol', 'Anglais', 'Soutien scolaire'),
    'ru': ('Испанский', 'Английский', 'Поддержка в учёбе'),
    'uk': ('Іспанська', 'Англійська', 'Навчальна підтримка'),
    'zh-CN': ('西班牙语', '英语', '学业辅导'),
    'ar': ('الإسبانية', 'الإنجليزية', 'الدعم الدراسي'),
    'hi': ('स्पेनिश', 'अंग्रेज़ी', 'शैक्षणिक सहायता'),
}

def service_route(slug, lang):
    return route(lang) + slug + '/'

def contact_route(lang):
    return route(lang) + 'contacto/'

ABOUT_BUTTONS = {'es': 'Conócenos', 'en': 'Get to know us', 'fr': 'Découvrez-nous', 'ru': 'Познакомьтесь с нами', 'uk': 'Дізнайтеся про нас', 'zh-CN': '了解我们', 'ar': 'تعرّف علينا', 'hi': 'हमारे बारे में जानें'}
SERVICE_BUTTONS = {
    'es': ('Ver idiomas', 'Ver refuerzo académico', 'Ver alquiler de aulas'),
    'en': ('Explore languages', 'Explore academic support', 'Explore room hire'),
    'fr': ('Découvrir les langues', 'Découvrir le soutien scolaire', 'Découvrir la location'),
    'ru': ('Языки', 'Учебная поддержка', 'Аренда аудиторий'),
    'uk': ('Мови', 'Навчальна підтримка', 'Оренда аудиторій'),
    'zh-CN': ('查看语言课程', '查看学业辅导', '查看教室租赁'),
    'ar': ('استكشف اللغات', 'استكشف الدعم الدراسي', 'استكشف تأجير القاعات'),
    'hi': ('भाषाएँ देखें', 'शैक्षणिक सहायता देखें', 'कक्षा किराया देखें'),
}
MAP_EMBED = (
    'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!'
    '1d3128.78517432987!2d-0.4872215!3d38.3539498!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1'
    f'!3m3!1m2!1s{MAP_FEATURE_ID}!2s{MAP_NAME}!5e0!3m2!1ses!2ses!4v1791133835151!5m2!1ses!2ses'
)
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
        sources = ', '.join(f'{asset(f"{name}-{size}.webp")} {size}w' for size in (480, 800, 1152))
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


def card(t, idx, lang):
    name, body, cta, alt = t['cards'][idx]
    image, css = (('idiomas-paneles', ''), ('refuerzo-card-onda', ''), ('small-actual', 'room-crop'))[idx]
    status = ''
    slug = SERVICES[idx]
    label = SERVICE_BUTTONS[lang][idx]
    if idx == 0 and lang != 'es':
        name, body = SPANISH_HOME_CARD[lang]
        label = HERO[lang][2]
    if idx == 2:
        name, _, body = SERVICE_COPY[lang][:3]
        image, css, alt, label, slug = 'servicios', '', '', {'es':'Ver servicios','en':'Explore services','fr':'Voir les services','ru':'Все услуги','uk':'Усі послуги','zh-CN':'查看服务','ar':'استكشف الخدمات','hi':'सेवाएँ देखें'}[lang], 'servicios'
    return f'''<a class="card service-card" href="{service_route(slug, lang)}" hreflang="{lang}" data-reveal>
    <div class="image-frame">{photo(image, alt, css)}</div><div class="card-copy">{status}
    <h3>{name}</h3><p>{body}</p><span class="button">{label}</span></div></a>'''


def room(t, idx, renting=False):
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
        media = '' if renting else f'<div class="room-placeholder"><p>{t["missing_images"]}</p></div>'
    href = '#enquiry' if renting else '/alquiler-de-aulas/'
    action = extra(next(code for code, data in TEXT.items() if data is t), 'Check availability', 'Consultar disponibilidad') if renting else t['info']
    layout = " reverse" if media and idx else ""
    if not media:
        layout = " room-text-only"
    return f'''<article class="room{layout}" id="{key}" data-reveal>
    {f'<div class="room-media">{media}</div>' if media else ''}
    <div class="room-info"><p class="eyebrow">{capacity}</p><h3>{name}</h3><p>{description}</p>
    {line_list(features, 'facts')}{button(action, href, "button")}</div>
    </article>'''


def form(t, lang, *, english_waitlist=False, rental=False, refuerzo=False):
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
    if refuerzo:
        stage = extra(lang, 'School stage', 'Etapa educativa')
        choose_stage = extra(lang, 'Choose your school stage', 'Selecciona tu etapa educativa')
        topic = f'<label class="field">{stage}<select name="Motivo" id="topic" required><option value="" selected disabled>{choose_stage}</option>{waitlist_options}</select></label>'
        submit = extra(lang, 'Join the waiting list', 'Apuntarme a la lista de espera')
    if rental:
        topic = '<input type="hidden" name="Motivo" value="Alquiler de aulas">'
        rental_label = extra(lang, 'Date, time and number of attendees', 'Fecha, horario y número de asistentes')
        message = f'<label class="field">{rental_label}<textarea name="Mensaje" rows="4" maxlength="3000" required></textarea></label>'
        submit = extra(lang, 'Check availability', 'Consultar disponibilidad') 
    if english_waitlist:
        topic = '<input type="hidden" name="Motivo" value="waitlist-english">'
        message = f'<label class="field">{escape(optional_message)}<textarea name="Mensaje" rows="3" maxlength="3000"></textarea></label>'
        submit = extra(lang, 'Join the waiting list', 'Apuntarme a la lista de espera')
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


def header(lang, current=''):
    t = TEXT[lang]
    home = route(lang)

    current_page = ' aria-current="page"'
    def nav_link(page, href, label):
        active = current == page or (page == "idiomas" and current.startswith("idiomas/cursos/"))
        return f'<a href="{href}" hreflang="{lang}"{current_page if active else ""}>{escape(label)}</a>'
    nav = ''.join(nav_link(page, service_route(page,lang), label) for page,label in zip(('idiomas','ingles','refuerzo-academico'), TEACHING_LINKS[lang]))
    service_label, legal_label = SERVICE_COPY[lang][:2]
    items = ''.join(nav_link(page, service_route(page,lang), label) for page,label in (
        ('servicios',service_label), ('alquiler-de-aulas', t['nav'][2]), ('asesoramiento-legal', legal_label)))
    active = ' current-service' if current in ('servicios','alquiler-de-aulas','asesoramiento-legal') else ''
    nav += f'<details class="cec-services-menu{active}"><summary>{escape(service_label)}</summary><div class="cec-services-options">{items}</div></details>'
    nav += nav_link('sobre-nosotros',service_route('sobre-nosotros',lang),t['nav'][3])
    nav += nav_link('contacto',contact_route(lang),t['nav'][4])
    selected_language = ' aria-current="page"'
    langs = ''.join(
        f'<a href="{contact_route(locale) if current == "contacto" else pre_route(locale) if current == "inscripciones" else service_route(current, locale) if current in SERVICES else course_route(current.split("/")[-1], locale) if current.startswith("idiomas/cursos/") else legal_route(current, locale) if current in LEGAL_SLUGS else (current_url(current) if locale == lang and current else route(locale))}"'
        f' data-language="{locale}" hreflang="{locale}" lang="{locale}"'
        f'{selected_language if locale == lang else ""}>'
        f'<span class="cec-lang-flag" data-flag="{locale}" aria-hidden="true"></span><bdi>{name}</bdi></a>'
        for locale, (name, _, _) in LANGUAGES.items()
    )
    return f'''<header class="header cec-header">
  <div class="wrap header-inner">
    {logo(False, home)}
    <button class="menu-toggle" type="button" aria-controls="nav" aria-expanded="false">{t['menu']} <span aria-hidden="true">☰</span></button>
    <nav class="nav" id="nav" aria-label="{t['menu']}">{nav}</nav>
    <details class="language" translate="no">
      <summary aria-label="{t['language']}"><span class="cec-lang-flag" data-flag="{lang}" aria-hidden="true"></span><span aria-hidden="true">{lang.split('-')[0].upper()} ⌄</span></summary>
      <div class="language-options">{langs}</div>
    </details>
  </div>
</header>'''


def current_url(page):
    if page in SERVICES:
        return f'/{page}/'
    return {'comprar': '/comprar.html', 'aviso-legal': '/aviso-legal', 'privacidad': '/privacidad',
            'cookies': '/cookies', 'gracias': '/gracias'}.get(page, '/')


def body(lang):
    t = TEXT[lang]
    founder = t['founder']
    return f'''
<a class="skip" href="#main">{t['skip']}</a>
{header(lang)}
<main id="main">
  {film_hero(lang, service_route, course_route, photo('recepcion-iluminada', t['hero_alt'], hero=True))}
  <section class="wrap section" id="cursos">
    <div class="section-head"><h2>{t['areas']}</h2></div>
    <div class="cards">{''.join(card(t, i, lang) for i in ((1, 0, 2) if lang == 'es' else (0, 1, 2)))}</div>
  </section>
  <section class="spaces section" id="aulas"><div class="wrap">
    <div class="section-head"><h2>{t['nav'][1]}</h2><p>{t['spaces_intro']}</p></div>
    {button(SERVICE_BUTTONS[lang][2], service_route('alquiler-de-aulas', lang), 'button')}
  </div></section>
  <section class="dark section band-cut" id="alquiler"><span id="actividades"></span><div class="wrap cowork" data-reveal>
    <div><p class="eyebrow">{t['nav'][2]}</p><h2>{t['cowork_title']}</h2><p>{t['cowork_intro']}</p>
    <div class="actions">{button(SERVICE_BUTTONS[lang][2], service_route('alquiler-de-aulas', lang), 'button button-cut')}</div></div>
    {line_list(t['audience'])}
  </div></section>
  <section class="section wrap about" id="nosotros" data-reveal>
    <div class="about-grid"><div><p class="eyebrow">{t['nav'][3]}</p><h2>{t['about_title']}</h2><p>{t['about_copy']}</p><div class="actions"><a class="button" href="{service_route('sobre-nosotros', lang)}" hreflang="{lang}">{ABOUT_BUTTONS[lang]}</a></div></div>
    <figure class="founder"><div class="image-frame">{photo('languages', founder)}</div><figcaption>{founder}</figcaption></figure></div>
  </section>
  {home_faq(lang, t, service_route)}
  {contact_section(lang)}
</main>
{footer(lang)}
{controls(lang)}
{gallery(t)}
'''


def map_iframe(t):
    return f'<iframe class="location-map" title="{escape(t["visit"])} · Centro de Estudios Campoamor" src="{escape(MAP_EMBED)}" width="360" height="250" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>'

def location_section(lang, map_in_contact=False):
    t = TEXT[lang]
    guide = travel_guide(lang, MAP_PLACE_ID).replace('<h4>', '<h3>').replace('</h4>', '</h3>')
    return f'''<section class="section contact-location" aria-labelledby="como-llegar"><div class="wrap">
  <div class="contact-location-intro{' contact-location-text' if map_in_contact else ''}"><div><h2 id="como-llegar">{t['visit']}</h2><address>{ADDRESS}<br>03009 Alicante, España</address><p>{t['location']}</p>{'' if map_in_contact else button(t['map'], escape(MAP), 'button', 'target="_blank" rel="noopener"')}</div>
  {'' if map_in_contact else map_iframe(t)}</div>
  {guide}
</div></section>'''


def contact_section(lang, standalone=False):
    t = TEXT[lang]
    wa = 'https://wa.me/' + PHONE[1:] + '?text=' + quote(t['whatsapp_text'])
    title_tag = 'h1' if standalone else 'h2'
    title_attrs = ' id="page-title" tabindex="-1"' if standalone else ''
    return f'''<section class="section contact contact-main" id="contacto"><div class="wrap contact-grid">
    <div class="cec-contact-panel"><p class="eyebrow">{t['nav'][4]}</p><{title_tag}{title_attrs}>{t['contact_title']}</{title_tag}><p>{CONTACT_COPY[lang]}</p>
      <div class="contact-tools"><p><a href="tel:{PHONE}">+34 966 22 15 16</a><a href="mailto:{CONTACT}">{CONTACT}</a></p>{button(t['whatsapp'],wa,'button cec-contact-wa', 'target="_blank" rel="noopener"')}</div>
      <div class="cec-contact-map">{map_iframe(t)}{button(t['visit'],escape(MAP),'cec-contact-directions', 'target="_blank" rel="noopener"')}</div><address>{ADDRESS}<br>03009 Alicante, España</address>
    </div>
    {form(t, lang)}
  </div></section>
{location_section(lang, map_in_contact=True)}'''


def contact_document(lang):
    t = TEXT[lang]
    alternates = ''.join(f'<link rel="alternate" hreflang="{locale}" href="{DOMAIN}{contact_route(locale)}">'
                         for locale in LANGUAGES)
    return f'''<!doctype html>
<html lang="{lang}" dir="{LANGUAGES[lang][2]}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t['nav'][4])} | CEC Alicante</title>
<meta name="description" content="{escape(t['contact_title'])} · CEC Alicante, {ADDRESS}">
<link rel="canonical" href="{DOMAIN}{contact_route(lang)}">
{alternates}<link rel="alternate" hreflang="x-default" href="{DOMAIN}/contacto/">
<link rel="icon" href="/cec-assets/favicon.png">
{CHROME_ASSETS}
{VISIT_ASSETS}
<link rel="stylesheet" href="/cec-assets/contact-layout.css?v=3">
</head><body id="top">
<a class="skip" href="#main">{t['skip']}</a>
{header(lang, 'contacto')}
<main id="main">{contact_section(lang, standalone=True)}</main>
{footer(lang)}
{controls(lang)}
</body></html>'''


def footer(lang):
    t = TEXT[lang]
    home = route(lang)
    hours, weekdays, saturday, find, information, phone, whatsapp, email, rights = FOOTER[lang]
    legal = ''.join(f'<li><a href="{link}">{label}</a></li>' for link, label in zip(
        ['/aviso-legal', '/privacidad', '/cookies'], t['legal']))
    return f'''<footer class="footer cec-footer"><div class="wrap">
    <div class="cec-footer-grid">
      <div class="cec-footer-brand">{logo(False, home)}
        <h2>{hours}</h2><p>{weekdays}<br>{saturday}</p>
        <div class="cec-footer-socials"><a href="https://www.instagram.com/cecalicante/" target="_blank" rel="noopener noreferrer">Instagram ↗</a><a href="https://campus.cecalicante.es" target="_blank" rel="noopener noreferrer">{t['legal'][4]} ↗</a></div>
      </div>
      <div class="cec-footer-contact"><h2>{find}</h2>
        <address><a href="{contact_route(lang)}#como-llegar">{ADDRESS}<br>03009 Alicante, España</a></address>
        <dl><div><dt>{phone}</dt><dd><a href="tel:{PHONE}" dir="ltr">+34 966 22 15 16</a></dd></div>
        <div><dt>{whatsapp}</dt><dd><a href="https://wa.me/{PHONE[1:]}" target="_blank" rel="noopener noreferrer" dir="ltr">+34 966 22 15 16</a></dd></div>
        <div><dt>{email}</dt><dd><a href="mailto:{CONTACT}" dir="ltr">{CONTACT}</a></dd></div></dl>
      </div>
      <div class="cec-footer-info"><h2>{information}</h2><ul>{legal}
        <li><button type="button" class="footer-cookie" data-cookies-open>{t['legal'][3]}</button></li>
        <li><a href="https://speakyu.com/" target="_blank" rel="noopener noreferrer">Speakyu ↗</a></li></ul>
      </div>
    </div><div class="cec-footer-bottom"><p>© 2026 Centro de Estudios Campoamor · CEC Alicante</p><p>{rights}</p></div>
    </div></footer>'''


def controls(lang):
    t = TEXT[lang]
    wa = 'https://wa.me/' + PHONE[1:] + '?text=' + quote(t['whatsapp_text'])
    to_top, help_text, top_text = t['controls']
    return f'''<aside class="cookie" id="cookies-panel" aria-label="{t['cookie'][0]}" hidden>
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
'''


def gallery(t):
    gallery = t['gallery']
    return f'''<dialog id="gallery" aria-label="{gallery[0]}" data-of="{gallery[4]}">
  <div class="gallery-tools"><strong id="gallery-caption"></strong><button type="button" data-gallery-close aria-label="{gallery[1]}">✕</button></div>
  <img class="gallery-image" src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" alt="">
  <div class="gallery-tools"><button type="button" data-step="-1" aria-label="{gallery[2]}">←</button><span id="gallery-count" aria-live="polite"></span><button type="button" data-step="1" aria-label="{gallery[3]}">→</button></div>
</dialog>'''


def head(lang):
    t = dict(TEXT[lang], title=HERO[lang][0]+' | CEC Alicante', description=HERO[lang][1])
    page = route(lang)
    alternate = '\n'.join(f'<link rel="alternate" hreflang="{code}" href="{url}">' for code, url in VERSIONS.items())
    share_photo = DOMAIN + asset('recepcion-iluminada-1152.webp')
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
    return f'''<!doctype html>
<html lang="{lang}" dir="{LANGUAGES[lang][2]}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{head(lang)}
<link rel="icon" href="{asset('favicon.png')}">
{CHROME_ASSETS}
{VISIT_ASSETS}
<link rel="stylesheet" href="/cec-assets/contact-layout.css?v=3">
</head><body id="top">{body(lang)}</body></html>'''


def render_service(slug, lang='es'):
    t = TEXT[lang]
    if slug in ('servicios','asesoramiento-legal'):
        return render_services(slug, lang, header(lang,slug), footer(lang), controls(lang), CHROME_ASSETS, DOMAIN, service_route, t)
    suffix = '.' + lang if lang != 'es' else ''
    template = (PUBLIC / f'build/{slug}{suffix}.html').read_text()
    alternates = ''.join(f'<link rel="alternate" hreflang="{code}" href="{DOMAIN}{service_route(slug, 'es' if code == 'x-default' else code)}">' for code in (*LANGUAGES, 'x-default'))
    template = template.replace('</head>', alternates + '\n</head>', 1)
    overrides = {
        'CEC_CHROME_ASSETS': CHROME_ASSETS + ('\n' + VISIT_ASSETS + '\n<link rel="stylesheet" href="/cec-assets/contact-layout.css?v=2">' if slug == 'alquiler-de-aulas' else ''), 'CEC_HEADER': header(lang, slug),
        'CEC_FOOTER': footer(lang), 'CEC_CONTROLS': controls(lang), 'CEC_CATALOG': catalogue(lang),
        'ENGLISH_WAITLIST_FORM': form(t, lang, english_waitlist=True),
        'RENTAL_FORM': form(t, lang, rental=True), 'REFUERZO_FORM': form(t, lang, refuerzo=True), 'CEC_GALLERY': gallery(t),
        'RENTAL_ROOMS': room(t, 1, renting=True) + room(t, 0, renting=True),
        'RENTAL_LOCATION': location_section(lang),
    }
    for key, value in overrides.items():
        template = template.replace(f'<!-- {key} -->', value)
    return template


def update_legacy(path):
    source = path.read_text()
    # Existing legal and shop content stays in these documents, with shared outer chrome.
    source = re.sub(r'<!-- CEC_CHROME_START -->.*?<!-- CEC_CHROME_END -->\n?', '', source, count=1, flags=re.S)
    source = re.sub(r'\n?<!-- CEC_CONTROLS_START -->.*?<!-- CEC_CONTROLS_END -->', '', source, flags=re.S)
    source = source.replace('</head>', f'<!-- CEC_CHROME_START -->{CHROME_ASSETS}<!-- CEC_CHROME_END -->\n</head>', 1)
    if path.stem == 'aviso-legal' and 'rel="canonical"' not in source:
        source = source.replace('</head>', f'<link rel="canonical" href="{DOMAIN}/aviso-legal">\n</head>', 1)
    if path.stem == 'gracias' and 'name="robots"' not in source:
        source = source.replace('</head>', '<meta name="robots" content="noindex,follow">\n</head>', 1)
    head = header('es', path.stem)
    if '<header class="header cec-header">' in source:
        source = re.sub(r'<header class="header cec-header">.*?</header>', lambda _: head, source, count=1, flags=re.S)
    elif '<nav class=' in source and source.index('<nav class=') < source.index('<main'):
        source = re.sub(r'<nav class=.*?</nav>', lambda _: head, source, count=1, flags=re.S)
    else:
        source = re.sub(r'(<body[^>]*>)', lambda match: match[0] + head, source, count=1)
    source = re.sub(r'<footer\b.*?</footer>',
                    lambda _: footer('es') + '<!-- CEC_CONTROLS_START -->' +
                    ('' if path.stem == 'comprar' else controls('es')) + '<!-- CEC_CONTROLS_END -->',
                    source, count=1, flags=re.S)
    path.write_text(source)


def build():
    for lang in LANGUAGES:
        target = PUBLIC / route(lang).strip('/')
        target.mkdir(exist_ok=True)
        (target / 'index.html').write_text(document(lang))
        contact = target / 'contacto'
        contact.mkdir(exist_ok=True)
        (contact / 'index.html').write_text(contact_document(lang))
        if lang == 'es':
            continue
        (target / 'thanks').mkdir(exist_ok=True)
        title, description, back = TEXT[lang]['thanks']
        (target / 'thanks/index.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{LANGUAGES[lang][2]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,follow"><title>{title} · CEC</title>{CHROME_ASSETS}</head><body id="top">{header(lang)}<main class="wrap section"><h1>{title}</h1><p>{description}</p><div class="actions">{button(back, route(lang))}</div></main>{footer(lang)}{controls(lang)}</body></html>''')

    for slug in SERVICES:
        for lang in LANGUAGES:
            target = PUBLIC / service_route(slug, lang).strip('/')
            target.mkdir(parents=True, exist_ok=True)
            (target / 'index.html').write_text(render_service(slug, lang))

    for i, course in enumerate(COURSES):
        for lang in LANGUAGES:
            slug = course[0]
            target = PUBLIC / course_route(slug, lang).strip('/')
            target.mkdir(parents=True, exist_ok=True)
            (target / 'index.html').write_text(detail(i, lang, header(lang, 'idiomas/cursos/'+slug), footer(lang), controls(lang), CHROME_ASSETS, DOMAIN))

    for lang in LANGUAGES:
        target = PUBLIC / pre_route(lang).strip('/')
        target.mkdir(parents=True, exist_ok=True)
        (target / 'index.html').write_text(render_pre(
            lang, header(lang, 'inscripciones'), footer(lang), controls(lang), CHROME_ASSETS
        ))

    for name in ('comprar', 'gracias'):
        update_legacy(PUBLIC / f'{name}.html')

    for slug in LEGAL_SLUGS:
        for lang in LANGUAGES:
            target = PUBLIC / (f'{slug}.html' if lang == 'es' else legal_route(slug, lang).strip('/') + '/index.html')
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(render_legal(slug, lang, header(lang, slug), footer(lang), controls(lang), CHROME_ASSETS, DOMAIN, LANGUAGES))

    xhtml = 'http://www.w3.org/1999/xhtml'
    ET.register_namespace('xhtml', xhtml)
    sitemap = ET.Element('urlset', xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
    for lang in LANGUAGES:
        entry = ET.SubElement(sitemap, 'url')
        ET.SubElement(entry, 'loc').text = VERSIONS[lang]
        for code, url in VERSIONS.items():
            ET.SubElement(entry, f'{{{xhtml}}}link', rel='alternate', hreflang=code, href=url)
    for lang in LANGUAGES:
        entry = ET.SubElement(sitemap, 'url')
        ET.SubElement(entry, 'loc').text = DOMAIN + contact_route(lang)
        for locale in (*LANGUAGES, 'x-default'):
            url = DOMAIN + contact_route('es' if locale == 'x-default' else locale)
            ET.SubElement(entry, f'{{{xhtml}}}link', rel='alternate', hreflang=locale, href=url)
    ET.SubElement(ET.SubElement(sitemap, 'url'), 'loc').text = DOMAIN + '/comprar.html'
    for slug in SERVICES:
        for lang in LANGUAGES:
            entry = ET.SubElement(sitemap, 'url')
            ET.SubElement(entry, 'loc').text = DOMAIN + service_route(slug, lang)
            for code in (*LANGUAGES, 'x-default'):
                ET.SubElement(entry, f'{{{xhtml}}}link', rel='alternate', hreflang=code, href=DOMAIN + service_route(slug, 'es' if code == 'x-default' else code))
    for lang in LANGUAGES:
        entry = ET.SubElement(sitemap, 'url')
        ET.SubElement(entry, 'loc').text = DOMAIN + pre_route(lang)
        for alternate in (*LANGUAGES, 'x-default'):
            url = DOMAIN + pre_route('es' if alternate == 'x-default' else alternate)
            ET.SubElement(entry, f'{{{xhtml}}}link', rel='alternate', hreflang=alternate, href=url)
    for course in COURSES:
        for lang in LANGUAGES:
            entry = ET.SubElement(sitemap, 'url')
            ET.SubElement(entry, 'loc').text = DOMAIN + course_route(course[0], lang)
            for code in (*LANGUAGES, 'x-default'):
                ET.SubElement(entry, f'{{{xhtml}}}link', rel='alternate', hreflang=code, href=DOMAIN+course_route(course[0], 'es' if code == 'x-default' else code))
    ET.indent(sitemap)
    ET.ElementTree(sitemap).write(PUBLIC / 'sitemap.xml', encoding='utf-8', xml_declaration=True)


if __name__ == '__main__':
    build()


