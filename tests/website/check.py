"""Check SEO markup and local resources used by the public CEC pages."""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[2] / 'website'
DOMAIN = 'https://cecalicante.es'
VERSIONS = {'es': DOMAIN + '/', 'en': DOMAIN + '/en/', 'x-default': DOMAIN + '/en/'}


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


for page_path, lang, url in [('index.html', 'es', VERSIONS['es']),
                             ('en/index.html', 'en', VERSIONS['en']),
                             ('comprar.html', 'es', DOMAIN + '/comprar.html')]:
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
        assert 'EducationalOrganization' in page.schema[0]['@type']
        form = page.attrs('form')[0]
        assert form['method'] == 'post' and form['action'] == 'https://formsubmit.co/info@cecalicante.es'
        assert all('alt' in image for image in page.attrs('img'))
    for tag, attrs in page.tags:
        value = attrs.get('href', '') if tag == 'link' else attrs.get('src', attrs.get('data-src', ''))
        if value.startswith(('/css/', '/js/', '/img/cec-', '/cec-assets/')):
            assert (ROOT / urlsplit(value).path.lstrip('/')).is_file(), value
        for source in attrs.get('srcset', '').split(','):
            if source.strip().startswith('/cec-assets/'):
                assert (ROOT / source.strip().split()[0].lstrip('/')).is_file(), source
sitemap = ET.parse(ROOT / 'sitemap.xml')
assert {e.text for e in sitemap.findall('.//{*}loc')} == {*VERSIONS.values(), DOMAIN + '/comprar.html'}
assert 'Sitemap: https://cecalicante.es/sitemap.xml' in (ROOT / 'robots.txt').read_text()
print('PASS: public URLs, language hints, canonicals, schema, form target, sitemap and assets.')
