"""Public, verified walking routes and local transport information."""
from html import escape
from urllib.parse import urlencode

ASSETS = '<link rel="stylesheet" href="/cec-assets/visit.css?v=1">'
# Distances and times are the primary pedestrian routes shown by Google Maps.
PARKING = (
    ('Parking ADDA', 'Aparcamiento del ADDA, Paseo de Campoamor 10, Alicante', 'ChIJw9P_HKs3Yg0R8UCb4Aj2mEM', 300, 4),
    ('Parking La Lonja', 'Parking La Lonja, Alicante', '', 450, 7),
    ('Parking Plaza América', 'Parking Plaza América, Alicante', '', 800, 11),
    ('Parking López Osaba', 'Parking López Osaba, Alicante', '', 1100, 16),
)
STATIONS = (
    ('Mercado', 'Mercado TRAM, Alicante', '', 750, 11),
    ('MARQ–Castillo', 'MARQ-Castillo TRAM, Alicante', '', 1200, 17),
)
STOPS = (
    ('Alcoy-Auditorio (2904)', 'Alcoy-Auditorio 2904, Alicante', '', 210, 3,
     '08 · Virgen del Remedio / 16 · Mercadillo Teulada / 24 · Universitat, Sant Vicent / 24N · Sant Vicent'),
    ('Jijona-Auditorio (3916)', 'Jijona-Auditorio 3916, Alicante', '', 300, 5,
     '01 · Ciudad Elegida / 03 · Colonia Requena / 04 · Tómbola / 09 · Playa de San Juan / 13, 13N · Villafranqueza'),
)
TRAM_DESTINATIONS = 'L1 · Benidorm / L2 · Universitat, Sant Vicent / L3 · El Campello / L4 · Plaza La Coruña / ↔ Luceros · Sangueta (L5) · Benidorm (L9)'
# Headings, fares, actions, and the calendar status in each site language.
COPY = {
    'es': ('Aparcamiento', 'Autobús urbano', 'Gratis', 'De pago', 'Ver ruta a pie', 'Horarios oficiales',
           'Planifica tu visita',
           'El aparcamiento situado frente al Auditorio suele ofrecer buenas posibilidades de estacionamiento durante las mañanas. No obstante, la celebración de conciertos y otros eventos puede incrementar la afluencia de vehículos.'),
    'en': ('Parking', 'City buses', 'Free', 'Paid', 'Walking directions', 'Official timetables',
           'Plan your visit',
           'Parking opposite the auditorium is usually easier in the mornings. Concerts and other events can increase traffic nearby.'),
    'fr': ('Stationnement', 'Bus urbains', 'Gratuit', 'Payant', 'Itinéraire à pied', 'Horaires officiels',
           'Préparez votre visite',
           'Il est généralement plus facile de se garer en face de l’auditorium le matin. Les concerts et autres événements peuvent accroître la circulation.'),
    'ru': ('Парковка', 'Городские автобусы', 'Бесплатно', 'Платно', 'Пеший маршрут', 'Официальное расписание',
           'Спланируйте визит',
           'Утром обычно проще припарковаться напротив концертного зала. Концерты и другие мероприятия могут увеличить поток машин.'),
    'uk': ('Паркування', 'Міські автобуси', 'Безкоштовно', 'Платно', 'Пішохідний маршрут', 'Офіційний розклад',
           'Сплануйте візит',
           'Уранці зазвичай легше припаркуватися навпроти концертної зали. Концерти та інші події можуть збільшити рух транспорту.'),
    'zh-CN': ('停车', '市内公交', '免费', '收费', '查看步行路线', '官方时刻表',
              '规划来访',
              '上午通常较容易在音乐厅对面停车。音乐会等活动可能导致周边车流增加。'),
    'ar': ('مواقف السيارات', 'حافلات المدينة', 'مجاني', 'مدفوع', 'مسار المشي', 'المواعيد الرسمية',
           'خطط لزيارتك',
           'عادةً ما يكون العثور على موقف أمام القاعة أسهل صباحًا. قد تزيد الحفلات والفعاليات من حركة المركبات.'),
    'hi': ('पार्किंग', 'शहरी बसें', 'निःशुल्क', 'सशुल्क', 'पैदल मार्ग देखें', 'आधिकारिक समय-सारणी',
           'अपनी यात्रा की योजना बनाएँ',
           'सुबह सभागार के सामने पार्किंग मिलना आमतौर पर आसान रहता है। संगीत समारोह और अन्य कार्यक्रम आसपास वाहनों की आवाजाही बढ़ा सकते हैं।'),
}

ICONS = {
    'car': 'M4 16h16v-5l-2-5H6l-2 5v5Zm0-5h16M6 16v2m12-2v2M7 13h1m8 0h1',
    'tram': 'M9 2h6m-3 0v3M5 11h14M8 19l-2 3m10-3 2 3M8 15h1m6 0h1M5 5h14v14H5Z',
    'bus': 'M5 18V4h14v14H5Zm0-7h14M7 18v2m10-2v2M8 15h1m6 0h1',
    'walk': 'M13 4h.01M7 10l4-3 3 3 3 1m-6-4-1 6 4 3v4m-4-7-2 5-4 2',
    'calendar': 'M4 6h16v14H4ZM4 10h16M8 4v4m8-4v4m-8 6h.01m4 0h.01m4 0h.01',
}


def icon(kind):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="{ICONS[kind]}"/></svg>'


def external(url, label, walking=False):
    return f'<a href="{escape(url)}" target="_blank" rel="noopener">{icon("walk") if walking else ""}{escape(label)}</a>'


def directions(origin, origin_id, dest_id):
    query = {'api': 1, 'origin': origin, 'destination': 'Centro de Estudios Campoamor, Alicante',
             'destination_place_id': dest_id, 'travelmode': 'walking'}
    if origin_id:
        query['origin_place_id'] = origin_id
    return 'https://www.google.com/maps/dir/?' + urlencode(query)


def travel_guide(lang, dest_id):
    parking, bus, free, paid, walk, timetables, plan, warning = COPY[lang]

    def row(place, extra):
        name, origin, origin_id, metres, minutes = place
        return (f'<li><strong>{escape(name)}</strong><span>≈ {metres} m · {minutes} min'
                f'{extra}</span>{external(directions(origin, origin_id, dest_id), walk, walking=True)}</li>')

    def group(kind, title, rows, info=''):
        return f'<div><h4>{icon(kind)}{escape(title)}</h4><ul class="cec-travel-rows">{rows}</ul>{info}</div>'

    park_rows = ''.join(row(place, ' · ' + escape(free if i == 0 else paid)) for i, place in enumerate(PARKING))
    tram_rows = ''.join(row(place, '') for place in STATIONS)
    bus_rows = ''.join(row(place[:5], f'<small>{escape(place[5])}</small>') for place in STOPS)
    tram_info = f'<p>{TRAM_DESTINATIONS}</p><p>{external("https://www.tramalacant.es/es/horarios/", timetables)}</p>'
    bus_info = f'<p>{external("https://alicante.vectalia.es/", timetables)}</p>'
    return f'''<div class="cec-travel">
{group('car', parking, park_rows)}
{group('tram', 'TRAM', tram_rows, tram_info)}
{group('bus', bus, bus_rows, bus_info)}
<div class="cec-visit">
<h4>{icon('calendar')}{escape(plan)}</h4>
<p>{escape(warning)}</p>
</div></div>'''
