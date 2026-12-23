"""CEC homepage content and FAQs reused from localized service pages."""
from html import escape
from pathlib import Path
import re

COPY = {
'es': ('Aprender español en Alicante','Clases de refuerzo escolar','Ver cursos de español','Descubrir el refuerzo escolar','Servicios','Pausar vídeo','Reproducir vídeo','Preguntas frecuentes','Inscripción'),
'en': ('Learn Spanish in Alicante','School support classes','Explore Spanish courses','Explore school support','Services','Pause video','Play video','Frequently asked questions','Enrolment'),
'fr': ('Apprendre l’espagnol à Alicante','Cours de soutien scolaire','Voir les cours d’espagnol','Découvrir le soutien scolaire','Services','Mettre la vidéo en pause','Lire la vidéo','Questions fréquentes','Inscription'),
'ru': ('Изучайте испанский в Аликанте','Школьные дополнительные занятия','Курсы испанского','Школьные занятия','Услуги','Пауза видео','Воспроизвести видео','Частые вопросы','Запись'),
'uk': ('Вивчайте іспанську в Аліканте','Заняття зі шкільної підтримки','Курси іспанської','Шкільні заняття','Послуги','Призупинити відео','Відтворити відео','Часті запитання','Реєстрація'),
'zh-CN': ('在阿利坎特学习西班牙语','课业辅导课程','查看西班牙语课程','了解课业辅导','服务','暂停视频','播放视频','常见问题','报名'),
'ar': ('تعلّم الإسبانية في أليكانتي','دروس الدعم المدرسي','اكتشف دورات الإسبانية','اكتشف الدعم المدرسي','الخدمات','إيقاف الفيديو مؤقتًا','تشغيل الفيديو','الأسئلة الشائعة','التسجيل'),
'hi': ('अलिकांते में स्पेनिश सीखें','स्कूल सहायता कक्षाएं','स्पेनिश पाठ्यक्रम देखें','स्कूल सहायता देखें','सेवाएँ','वीडियो रोकें','वीडियो चलाएँ','अक्सर पूछे जाने वाले प्रश्न','पंजीकरण'),
}

CONTACT_COPY = {
'es': 'Cuéntanos qué curso o servicio te interesa y te orientaremos.',
'en': 'Tell us which course or service interests you and we will help you.',
'fr': 'Dites-nous quel cours ou service vous intéresse et nous vous orienterons.',
'ru': 'Расскажите, какой курс или услуга вас интересует, и мы поможем.',
'uk': 'Розкажіть, який курс чи послуга вас цікавить, і ми допоможемо.',
'zh-CN': '告诉我们您感兴趣的课程或服务，我们将为您提供帮助。',
'ar': 'أخبرنا بالدورة أو الخدمة التي تهمك وسنساعدك.',
'hi': 'बताएँ कि आप किस पाठ्यक्रम या सेवा में रुचि रखते हैं, हम आपकी मदद करेंगे।',
}
SPANISH = {'es':'Español','en':'Spanish','fr':'Espagnol','ru':'Испанский','uk':'Іспанська','zh-CN':'西班牙语','ar':'الإسبانية','hi':'स्पेनिश'}

def hero(lang, service_route):
    headline, support, spanish_cta, support_cta, _, pause, play, *_ = COPY[lang]
    return f'''<section class="cec-film-hero" aria-labelledby="page-title">
    <video class="cec-hero-film" data-src="/cec-assets/alicante-centro.mp4" poster="/cec-assets/alicante-centro.webp" muted loop playsinline preload="none" aria-hidden="true"></video>
    <div class="cec-hero-shade"></div>
    <div class="wrap cec-film-content"><div class="cec-film-copy">
      <p class="eyebrow">CEC · Campoamor, Alicante</p>
      <h1 id="page-title" tabindex="-1">{headline}</h1>
      <a class="button cec-film-primary" href="{service_route('idiomas',lang)}">{spanish_cta} <span aria-hidden="true">→</span></a>
      <a class="cec-film-secondary" href="{service_route('refuerzo-academico',lang)}"><span>{support}</span><small>{support_cta} <span aria-hidden="true">→</span></small></a>
    </div></div>
    <button class="cec-film-toggle" type="button" aria-label="{pause}" data-pause="{pause}" data-play="{play}" hidden><span aria-hidden="true">Ⅱ</span></button>
    </section>'''

def faq(lang, text, service_route):
    suffix = '' if lang == 'es' else '.' + lang
    sections=[]
    for slug, label in [('idiomas', SPANISH[lang]),('refuerzo-academico', COPY[lang][1]),('alquiler-de-aulas',text['nav'][2])]:
        html = (Path(__file__).parent / (slug + suffix + '.html')).read_text()
        match = re.search(r'<section class="[^"]*\b(?:idi|ref|rent)-faq"[^>]*>.*?</section>',html,re.S)
        rows = re.findall(r'<details\b.*?</details>',match[0],re.S)
        rows = [r.replace('href="#',f'href="{service_route(slug,lang)}#') for r in rows]
        sections.append((label,rows))
    # Pull the real pre-enrolment answer from the school support FAQ rather than invent policy.
    registration = sections[1][1].pop(1)
    sections.append((COPY[lang][8],[registration]))
    tabs=''.join(f'<button type="button" data-faq-tab="{i}" aria-pressed="{str(i==0).lower()}" aria-controls="cec-faq-{i}">{escape(label)}</button>' for i,(label,_) in enumerate(sections))
    panels=''.join(f'<div class="cec-faq-panel" id="cec-faq-{i}" data-faq-panel="{i}">{"".join(rows)}</div>' for i,(_,rows) in enumerate(sections))
    return f'<section class="section cec-faq-section" id="faqs"><div class="wrap"><h2>{COPY[lang][7]}</h2><div class="cec-faq-tabs" hidden>{tabs}</div>{panels}</div></section>'
