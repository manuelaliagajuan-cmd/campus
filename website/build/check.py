"""Check SEO markup and local resources used by the public CEC pages."""
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
DOMAIN = 'https://cecalicante.es'
sys.path.insert(0, str(ROOT / 'build'))
from localize import LANGUAGES, route
from legal_copy import LEGAL_SLUGS, legal_route
from build import MAP_FEATURE_ID, MAP_PLACE_ID, WAITLIST_LEVELS, contact_route, service_route, SERVICES, pre_route
from catalog import COURSES, course_route, options, price_pdf as localized_price_pdf, placement_test

VERSIONS = {lang: DOMAIN + route(lang) for lang in LANGUAGES} | {'x-default': DOMAIN + route('es')}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.schema = []
        self.in_schema = False
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if tag == 'script' and attrs.get('type') == 'application/ld+json':
            self.in_schema = True

    def handle_endtag(self, tag):
        if tag == 'script':
            self.in_schema = False

    def handle_data(self, data):
        if self.in_schema:
            self.schema.append(json.loads(data))

    def attrs(self, tag):
        return [attrs for name, attrs in self.tags if name == tag]


pages = [(route(lang).lstrip('/') + 'index.html', lang, VERSIONS[lang]) for lang in LANGUAGES]
pages.append(('comprar.html', 'es', DOMAIN + '/comprar.html'))
for page_path, lang, url in pages:
    page = Page(ROOT / page_path)
    assert page.attrs('html')[0]['lang'] == lang
    assert len(page.attrs('h1')) == 1
    assert [a['href'] for a in page.attrs('link') if a.get('rel') == 'canonical'] == [url]
    meta = {a.get('name'): a.get('content') for a in page.attrs('meta')}
    assert meta.get('description') and meta.get('robots')
    assert page.schema
    if page_path != 'comprar.html':
        links = {a['hreflang']: a['href'] for a in page.attrs('link') if a.get('rel') == 'alternate'}
        assert links == VERSIONS
        assert page.attrs('html')[0]['dir'] == LANGUAGES[lang][2]
        maps = [frame for frame in page.attrs('iframe') if frame.get('class') == 'location-map']
        assert len(maps) == 1
        assert maps[0]['src'].startswith('https://www.google.com/maps/embed?pb=')
        assert f'!1s{unquote(MAP_FEATURE_ID)}!2s' in unquote(maps[0]['src'])
        assert maps[0]['loading'] == 'lazy' and maps[0]['title']
        anchors = page.attrs('a')
        assert any(a.get('href') == '#como-llegar' for a in anchors), page_path
        assert any(attrs.get('id') == 'como-llegar' for _, attrs in page.tags), page_path
        map_links = [urlsplit(a['href']) for a in anchors if a['href'].startswith('https://www.google.com/maps/search/')]
        walk_links = [a for a in anchors if a['href'].startswith('https://www.google.com/maps/dir/')]
        assert len(walk_links) == 8
        for anchor in walk_links:
            query = parse_qs(urlsplit(anchor['href']).query)
            assert query['destination_place_id'] == [MAP_PLACE_ID] and query['travelmode'] == ['walking']
            assert anchor['target'] == '_blank' and query['origin']
        assert any(attrs.get('class') == 'cec-visit' for attrs in page.attrs('div'))
        assert not any('data-adda' in attrs for attrs in page.attrs('div'))
        assert len(map_links) == 1 and map_links[0].path == '/maps/search/'
        assert parse_qs(map_links[0].query)['query_place_id'] == [MAP_PLACE_ID]
        cards = [a for a in anchors if 'service-card' in a.get('class', '').split()]
        ordered_slugs = ('refuerzo-academico','idiomas','servicios') if lang == 'es' else ('idiomas','refuerzo-academico','servicios')
        assert [a['href'] for a in cards] == [service_route(slug, lang) for slug in ordered_slugs]
        hero_buttons = [a['href'] for a in anchors if a.get('class') in ('button button-cut','button outline')][:2]
        expected_hero = [service_route('refuerzo-academico',lang), service_route('idiomas',lang)] if lang == 'es' else [service_route('idiomas',lang), course_route('dele',lang)]
        assert hero_buttons == expected_hero, (lang, hero_buttons)
        hero_img = [a for a in page.attrs('img') if a.get('fetchpriority') == 'high']
        assert len(hero_img) == 1 and hero_img[0]['src'] == ('/cec-assets/refuerzo-cec-1536.webp' if lang == 'es' else '/cec-assets/espanol-paneles-1800.webp'), page_path
        assert any(a.get('src') == '/cec-assets/recepcion-iluminada-800.webp' and a.get('loading') == 'lazy' for a in page.attrs('img')), page_path
        assert any(a.get('href') == '/cec-assets/home.css?v=1' for a in page.attrs('link')), page_path
        assert any(a.get('href') == service_route('alquiler-de-aulas', lang) + '#espacios-alquiler' for a in anchors), page_path
        assert ('DELE' in meta['description']) == (lang != 'es')
        assert {a['data-language']: a['href'] for a in anchors if 'data-language' in a} == {
            locale: route(locale) for locale in LANGUAGES
        }
        assert any(a.get('id') == 'btn-arriba' and a['href'] == '#top' for a in anchors)
        assert any(a.get('id') == 'btn-whatsapp' and a['href'].startswith('https://wa.me/34966221516?') for a in anchors)
        assert 'EducationalOrganization' in page.schema[0]['@type']
        form = page.attrs('form')[0]
        assert form['method'] == 'post' and form['action'] == '/contacto.php'
        assert [a['value'] for a in page.attrs('option') if 'data-waitlist-option' in a] == list(WAITLIST_LEVELS)
        confirm = '/gracias' if lang == 'es' else route(lang) + 'thanks/'
        assert any(a.get('name') == '_lang' and a['value'] == lang for a in page.attrs('input'))
        if lang != 'es':
            translated_confirmation = Page(ROOT / confirm.lstrip('/') / 'index.html')
            assert translated_confirmation.attrs('html')[0]['lang'] == lang
        assert all('alt' in image for image in page.attrs('img'))
    for tag, attrs in page.tags:
        value = attrs.get('href', '') if tag == 'link' else attrs.get('src', attrs.get('data-src', ''))
        if value.startswith(('/css/', '/js/', '/img/cec-', '/cec-assets/')):
            assert (ROOT / urlsplit(value).path.lstrip('/')).is_file(), value
        for source in attrs.get('srcset', '').split(','):
            if source.strip().startswith('/cec-assets/'):
                assert (ROOT / source.strip().split()[0].lstrip('/')).is_file(), source
refuerzo = Page(ROOT / 'refuerzo-academico/index.html')
assert len(refuerzo.attrs('h1')) == 1
assert [a['href'] for a in refuerzo.attrs('link') if a.get('rel') == 'canonical'] == [DOMAIN + '/refuerzo-academico/']
assert refuerzo.schema
assert not refuerzo.attrs('form')
assert all('alt' in a and (ROOT / urlsplit(a['src']).path.lstrip('/')).is_file() for a in refuerzo.attrs('img'))
for lang in LANGUAGES:
    page = Page(ROOT / service_route('refuerzo-academico', lang).strip('/') / 'index.html')
    hero_images = [a for a in page.attrs('img') if a.get('fetchpriority') == 'high']
    assert len(hero_images) == 1 and hero_images[0]['src'] == '/cec-assets/refuerzo-vinilo-suave-1600.webp', lang
    links = [urlsplit(a['href']) for a in page.attrs('a') if 'curso=refuerzo' in a.get('href', '')]
    assert len(links) == 5 and all(link.path == pre_route(lang) for link in links)
    assert {q['etapa'][0] for link in links if 'etapa' in (q := parse_qs(link.query))} == {'primaria', 'eso', 'bachillerato'}
    assert len([a for a in page.attrs('div') if a.get('class') == 'ref-stage-pricing']) == 3
home = Page(ROOT / 'index.html')
assert sum(a.get('href') == '/refuerzo-academico/' for a in home.attrs('a')) >= 2
idiomas = Page(ROOT / 'idiomas/index.html')
assert len(idiomas.attrs('h1')) == 1
assert [a['href'] for a in idiomas.attrs('link') if a.get('rel') == 'canonical'] == [DOMAIN + '/idiomas/']
assert idiomas.schema
assert not any(a.get('name') == 'idioma' for a in idiomas.attrs('input'))
assert sum(a.get('href') == '/idiomas/' for a in home.attrs('a')) >= 2
assert len(idiomas.attrs('form')) == 0
assert all('alt' in a and (ROOT / urlsplit(a['src']).path.lstrip('/')).is_file() for a in idiomas.attrs('img'))
assert {'https://campus.cecalicante.es/prueba-espanol.html'} <= {
    a['href'] for a in idiomas.attrs('a')
}
price_pdf = '/pdf/precios-espanol-cec-2026-2027.pdf'
price_links = [a for a in idiomas.attrs('a') if a.get('href') == price_pdf]
assert price_links and sum('download' in a for a in price_links) >= 1
assert (ROOT / price_pdf.lstrip('/')).read_bytes().startswith(b'%PDF-')

rental = Page(ROOT / 'alquiler-de-aulas/index.html')
assert len(rental.attrs('h1')) == 1
assert [a['href'] for a in rental.attrs('link') if a.get('rel') == 'canonical'] == [DOMAIN + '/alquiler-de-aulas/']
assert rental.schema and [a['action'] for a in rental.attrs('form')] == ['/contacto.php']
assert any(a.get('name') == 'Motivo' and a.get('value') == 'Alquiler de aulas' for a in rental.attrs('input'))
gallery = [a for a in rental.attrs('button') if 'data-gallery' in a]
assert len(gallery) >= 5 and all((ROOT / a['data-full'].lstrip('/')).is_file() for a in gallery)
assert any(urlsplit(a['href']).hostname == 'www.google.com' for a in rental.attrs('a'))

about = Page(ROOT / 'sobre-nosotros/index.html')
assert len(about.attrs('h1')) == 1
assert [a['href'] for a in about.attrs('link') if a.get('rel') == 'canonical'] == [DOMAIN + '/sobre-nosotros/']
assert about.schema and any(a.get('href') == '/sobre-nosotros/' and a.get('aria-current') == 'page' for a in about.attrs('a'))
assert all('alt' in a and (ROOT / urlsplit(a['src']).path.lstrip('/')).is_file() for a in about.attrs('img'))
assert sum(a.get('href') == '/sobre-nosotros/' for a in home.attrs('a')) >= 2
assert (ROOT / 'cec-assets/about.css').is_file()

chrome_pages = [*ROOT.glob('*/index.html'), *ROOT.glob('*/thanks/index.html'),
                *ROOT.glob('*/contacto/index.html'), *(ROOT / service_route(slug, lang).strip('/') / 'index.html' for slug in SERVICES for lang in LANGUAGES if lang != 'es'), *(ROOT / pre_route(lang).strip('/') / 'index.html' for lang in LANGUAGES if lang != 'es'),
                *(ROOT / course_route(c[0],lang).strip('/') / 'index.html' for c in COURSES for lang in LANGUAGES),
                *(ROOT / f'{name}.html' for name in ('index', 'comprar', 'aviso-legal', 'privacidad', 'cookies', 'gracias'))]
for path in chrome_pages:
    page = Page(path)
    assert len([a for a in page.attrs('header') if 'cec-header' in a.get('class', '').split()]) == 1, path
    assert len([a for a in page.attrs('footer') if 'footer' in a.get('class', '').split()]) == 1, path
    assert {a['data-language'] for a in page.attrs('a') if 'data-language' in a} == set(LANGUAGES), path
    lang = page.attrs('html')[0]['lang']
    assert all(any(a.get('href') == service_route(slug, lang) for a in page.attrs('a'))
               for slug in ('idiomas', 'refuerzo-academico', 'alquiler-de-aulas', 'sobre-nosotros')), path
    nav = Page.__new__(Page)
    HTMLParser.__init__(nav)
    nav.tags, nav.schema, nav.in_schema = [], [], False
    nav.feed(path.read_text().split('id="nav"', 1)[1].split('>', 1)[1].split('</nav>', 1)[0])
    assert len(nav.attrs('details')) == 1 and nav.attrs('details')[0]['class'].startswith('cec-services-menu'), path
    assert len([a for a in page.attrs('span') if a.get('class') == 'cec-lang-flag']) == 9, path
    # Homepage assets use the new cache key; existing service pages retain their previous key.
    html = path.read_text()
    assert any(f'site.css?v={version}' in html and f'site.js?v={version}' in html for version in ('cec-header-2','cec-header-3')), path
    links = nav.attrs('a')
    # The Spanish-course navigation label must describe learning Spanish in every locale.
    learn_labels = {"es":"Aprender español","en":"Learn Spanish","fr":"Apprendre l’espagnol","ru":"Изучать испанский","uk":"Вивчати іспанську","zh-CN":"学习西班牙语","ar":"تعلّم الإسبانية","hi":"स्पेनिश सीखें"}
    spanish_link = next(a for a in links if a.get('href') == service_route('idiomas', lang))
    assert f'>{learn_labels[lang]}</a>' in path.read_text().split('id="nav"', 1)[1].split('</nav>', 1)[0], path
    teaching_order = ('refuerzo-academico', 'idiomas', 'ingles') if lang == 'es' else ('idiomas', 'ingles', 'refuerzo-academico')
    assert [a['href'] for a in links] == [
        *(service_route(slug, lang) for slug in (*teaching_order, 'servicios', 'alquiler-de-aulas', 'asesoramiento-legal', 'sobre-nosotros')), contact_route(lang)
    ], path
    assert not any('target' in a for a in links), path

for lang in LANGUAGES:
    url = contact_route(lang)
    contact = Page(ROOT / url.strip('/') / 'index.html')
    assert [a['href'] for a in contact.attrs('link') if a.get('rel') == 'canonical'] == [DOMAIN + url]
    assert [a['action'] for a in contact.attrs('form')] == ['/contacto.php']
    assert len([a for a in contact.attrs('iframe') if a.get('class') == 'location-map']) == 1
english = Page(ROOT / 'ingles/index.html')
assert [a['action'] for a in english.attrs('form')] == ['/contacto.php']
assert any(a.get('name') == 'Motivo' and a.get('value') == 'waitlist-english' for a in english.attrs('input'))


for slug in LEGAL_SLUGS:
    for lang in LANGUAGES:
        url = legal_route(slug, lang)
        path = ROOT / (f'{slug}.html' if lang == 'es' else url.strip('/') + '/index.html')
        page = Page(path)
        assert page.attrs('html')[0]['lang'] == lang
        assert len(page.attrs('h1')) == 1
        assert [a['href'] for a in page.attrs('link') if a.get('rel') == 'canonical'] == [DOMAIN + url]
        assert {a['hreflang']: a['href'] for a in page.attrs('link') if a.get('rel') == 'alternate'} == {locale: DOMAIN + legal_route(slug, 'es' if locale == 'x-default' else locale) for locale in (*LANGUAGES, 'x-default')}
        assert {a['data-language']: a['href'] for a in page.attrs('a') if 'data-language' in a} == {locale: legal_route(slug, locale) for locale in LANGUAGES}
        assert all(any(a.get('href') == legal_route(other,lang) for a in page.attrs('a')) for other in LEGAL_SLUGS)
        assert len([a for a in page.attrs('aside') if a.get('id') == 'cookies-panel']) == 1

for path in ('cookies', 'privacidad'):
    legal = Page(ROOT / f'{path}.html')
    assert [a['href'] for a in legal.attrs('link') if a.get('rel') == 'canonical'] == [f'{DOMAIN}/{path}']
for lang in LANGUAGES:
    route_path = pre_route(lang).lstrip('/')
    pre = Page(ROOT / route_path / 'index.html')
    assert pre.attrs('html')[0]['lang'] == lang
    assert [a['href'] for a in pre.attrs('link') if a.get('rel') == 'canonical'] == [DOMAIN + '/' + route_path]
    assert [a['id'] for a in pre.attrs('form')] == ['pre-form']
    assert {'name', 'phone', 'email', 'privacy'} <= {a.get('name') for a in pre.attrs('input')}
    assert any(urlsplit(a.get('src', '')).path == '/cec-assets/inscripciones.js' for a in pre.attrs('script'))

for lang in LANGUAGES:
    for slug in SERVICES:
        url = service_route(slug, lang)
        page = Page(ROOT / url.strip('/') / 'index.html')
        assert page.attrs('html')[0]['lang'] == lang
        assert [a['href'] for a in page.attrs('link') if a.get('rel') == 'canonical'] == [DOMAIN + url]
        assert {a['hreflang']: a['href'] for a in page.attrs('link') if a.get('rel') == 'alternate'} == {code: DOMAIN + service_route(slug, 'es' if code == 'x-default' else code) for code in (*LANGUAGES, 'x-default')}
        assert {a['data-language']: a['href'] for a in page.attrs('a') if 'data-language' in a} == {code: service_route(slug, code) for code in LANGUAGES}
        for form in page.attrs('form'):
            assert form['action'] == '/contacto.php'
            assert any(a.get('name') == '_lang' and a['value'] == lang for a in page.attrs('input'))
for lang in LANGUAGES:
    page = Page(ROOT / service_route('idiomas',lang).strip('/') / 'index.html')
    sections = page.attrs('section')
    assert sections[0].get('class') == 'idi-hero' and sections[1].get('id') == 'elige-idioma', lang
    assert any(a.get('href') == '/cec-assets/idiomas.css?v=9' for a in page.attrs('link')), lang
    # FAQs on the homepage and Spanish catalogue must link directly to the
    # localized English page and Spanish course section, not the legacy shop.
    for faq_path in (ROOT / route(lang).strip('/') / 'index.html', ROOT / service_route('idiomas',lang).strip('/') / 'index.html'):
        faq_blocks = [part.split('</details>', 1)[0] for part in faq_path.read_text().split('<details')[1:]]
        assert any('href="' + service_route('ingles', lang) + '"' in part for part in faq_blocks), faq_path
        price_blocks = [part for part in faq_blocks if localized_price_pdf(lang) in part]
        assert len(price_blocks) == 1 and 'href="' + service_route('idiomas', lang) + '#elige-idioma"' in price_blocks[0], faq_path
        assert 'href="/comprar.html"' not in price_blocks[0], faq_path
    cards = [a for a in page.attrs('a') if 'data-course-card' in a]
    assert len(cards) == 6 and {a['href'] for a in cards} == {course_route(c[0],lang) for c in COURSES}
    assert {a['value'] for a in page.attrs('input') if a.get('name') == 'mode'} == {'all','online','onsite'}
    assert {a['value'] for a in page.attrs('input') if a.get('name') == 'kind'} == {'all','group','private'}
    for idx, course in enumerate(COURSES):
        url = course_route(course[0],lang)
        detail = Page(ROOT / url.strip('/') / 'index.html')
        assert len(detail.attrs('h1')) == 1
        assert detail.attrs('html')[0]['lang'] == lang
        assert [a['href'] for a in detail.attrs('link') if a.get('rel') == 'canonical'] == [DOMAIN+url]
        assert {a['data-language']:a['href'] for a in detail.attrs('a') if 'data-language' in a} == {code:course_route(course[0],code) for code in LANGUAGES}
        rates = [a for a in detail.attrs('input') if a.get('name') == 'course-rate']
        assert [int(a['data-price']) for a in rates] == [opt[2] for opt in options(idx,lang)]
        for rate in rates:
            parsed=urlsplit(rate['value'])
            query=parse_qs(parsed.query)
            assert parsed.path==pre_route(lang) and query['curso']==['espanol'] and query['programa']==[course[0]]
        assert any('data-course-enrol' in a for a in detail.attrs('a'))
        assert all((ROOT / urlsplit(a['src']).path.lstrip('/')).is_file() for a in detail.attrs('img'))
        assert any('cec-footer' in a.get('class','').split() for a in detail.attrs('footer'))

sitemap = ET.parse(ROOT / 'sitemap.xml')
assert {e.text for e in sitemap.findall('.//{*}loc')} == {*VERSIONS.values(), DOMAIN + '/comprar.html', *(DOMAIN + service_route(slug, lang) for slug in SERVICES for lang in LANGUAGES), *(DOMAIN + pre_route(lang) for lang in LANGUAGES), *(DOMAIN + contact_route(lang) for lang in LANGUAGES), *(DOMAIN + course_route(c[0],lang) for lang in LANGUAGES for c in COURSES)}
assert 'Sitemap: https://cecalicante.es/sitemap.xml' in (ROOT / 'robots.txt').read_text()
print('PASS: public URLs, language hints, canonicals, schema, form target, sitemap and assets.')


# All translated public pages must omit the visible stock photo labels.
for lang in LANGUAGES:
    for url in (service_route('refuerzo-academico', lang), service_route('idiomas', lang), *(course_route(c[0], lang) for c in COURSES)):
        path = ROOT / url.strip('/') / 'index.html'
        html = path.read_text()
        assert 'class="catalog-photo-note"' not in html, path
        if 'refuerzo-academico' in url:
            assert '<figcaption>' not in html, path
    contact = ROOT / contact_route(lang).strip('/') / 'index.html'
    assert 'id="como-llegar"' in contact.read_text(), contact
    spanish = ROOT / service_route('idiomas', lang).strip('/') / 'index.html'
    assert f'href="{contact_route(lang)}#como-llegar"' in spanish.read_text(), spanish

# CTA buttons must stay text-only; retain directional controls for navigation.
for lang in LANGUAGES:
    for slug in ('servicios', 'asesoramiento-legal'):
        path = ROOT / service_route(slug, lang).strip('/') / 'index.html'
        assert '<span aria-hidden="true">→</span>' not in path.read_text(), path
assert '<span aria-hidden="true">→</span>' not in (ROOT / 'cec-assets/site.js').read_text()

# Verify localized price documents and placement-test links for every Spanish-course locale.
for lang in LANGUAGES:
    pdf = localized_price_pdf(lang)
    assert (ROOT / pdf.lstrip('/')).read_bytes().startswith(b'%PDF-'), lang
    for url in [service_route('idiomas', lang)] + [course_route(c[0], lang) for c in COURSES]:
        page = Page(ROOT / url.lstrip('/') / 'index.html')
        assert any(a.get('href') == pdf and 'download' in a for a in page.attrs('a')), url
        assert any(a.get('href') == placement_test(lang) for a in page.attrs('a')), url

# CEC public pages must not expose the separate brand while it is hidden.
for path in ROOT.rglob('*.html'):
    if 'build' not in path.relative_to(ROOT).parts:
        assert 'speakyu' not in path.read_text().casefold(), path
