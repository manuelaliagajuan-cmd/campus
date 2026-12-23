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

HERO = {
'es': ('Español y refuerzo escolar en Alicante','Clases de español para comunicarte con confianza y apoyo escolar para Primaria, ESO y Bachillerato. Aprende a tu ritmo en nuestro centro de Campoamor.','Ver clases de español','Ver refuerzo escolar'),
'en': ('Spanish and school support in Alicante','Build confidence in Spanish and get academic support for primary and secondary school, at our centre in Campoamor.','Spanish classes','School support'),
'fr': ('Espagnol et soutien scolaire à Alicante','Apprenez à communiquer en espagnol et bénéficiez d’un soutien scolaire du primaire au lycée, dans notre centre de Campoamor.','Cours d’espagnol','Soutien scolaire'),
'ru': ('Испанский язык и школьная поддержка в Аликанте','Изучайте испанский для общения и получайте поддержку в учёбе в начальной и средней школе в нашем центре в Кампоаморе.','Курсы испанского','Школьная поддержка'),
'uk': ('Іспанська мова та шкільна підтримка в Аліканте','Вивчайте іспанську для спілкування й отримуйте підтримку у навчанні в початковій та середній школі в нашому центрі в Кампоаморі.','Курси іспанської','Шкільна підтримка'),
'zh-CN': ('阿利坎特西班牙语与课业辅导','在坎波阿莫尔中心学习实用西班牙语，并为小学、初中和高中学生提供课业辅导。','西班牙语课程','课业辅导'),
'ar': ('اللغة الإسبانية والدعم المدرسي في أليكانتي','تعلّم التواصل بالإسبانية واحصل على دعم دراسي للمرحلتين الابتدائية والثانوية في مركزنا في كامبوامور.','دروس الإسبانية','الدعم المدرسي'),
'hi': ('अलिकांते में स्पेनिश और स्कूल सहायता','कैम्पोआमोर के हमारे केंद्र में आत्मविश्वास के साथ स्पेनिश सीखें और प्राथमिक व माध्यमिक स्तर की पढ़ाई में सहायता पाएँ।','स्पेनिश कक्षाएँ','स्कूल सहायता'),
}

def hero(lang, service_route, image):
    headline, lead, spanish_cta, support_cta = HERO[lang]
    return f'''<section class="hero cec-home-hero" aria-labelledby="page-title">
    <div class="hero-copy"><p class="eyebrow">Campoamor · Alicante</p>
      <h1 id="page-title" tabindex="-1">{headline}</h1>
      <p>{lead}</p>
      <div class="actions"><a class="button button-cut" href="{service_route('idiomas',lang)}">{spanish_cta}</a>
      <a class="button outline" href="{service_route('refuerzo-academico',lang)}">{support_cta}</a></div>
    </div><figure class="hero-image">{image}</figure></section>'''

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
