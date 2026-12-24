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
"es": ("Refuerzo escolar en Alicante", "Clases de apoyo para Primaria, ESO y Bachillerato. Refuerza conocimientos, gana confianza y mejora tus hábitos de estudio en nuestro centro de Campoamor.", "Ver clases de español", "Ver refuerzo escolar"),
"en": ("Learn Spanish in Alicante", "Spanish courses for international students. Build confidence for everyday life, work or study, and prepare for the DELE exam, including A2 for Spanish citizenship where required.", "Explore Spanish courses", "DELE for Spanish citizenship"),
"fr": ("Apprendre l’espagnol à Alicante", "Cours d’espagnol pour les étrangers. Gagnez en aisance au quotidien, au travail ou dans vos études et préparez le DELE, notamment le niveau A2 pour la nationalité espagnole si nécessaire.", "Voir les cours d’espagnol", "DELE pour la nationalité"),
"ru": ("Изучайте испанский в Аликанте", "Курсы испанского для иностранцев: общение в повседневной жизни, работа и учёба. Подготовка к экзамену DELE, в том числе A2 для получения гражданства Испании, если он необходим.", "Курсы испанского", "DELE для гражданства"),
"uk": ("Вивчайте іспанську в Аліканте", "Курси іспанської для іноземців: спілкування в повсякденному житті, робота та навчання. Підготовка до іспиту DELE, зокрема A2 для отримання громадянства Іспанії, якщо він потрібен.", "Курси іспанської", "DELE для громадянства"),
"zh-CN": ("在阿利坎特学习西班牙语", "面向外国学员的西班牙语课程，帮助您在日常生活、工作和学习中自信交流，并为 DELE 考试做好准备，包括申请西班牙国籍时可能需要的 A2 级别。", "查看西班牙语课程", "西班牙国籍 DELE 备考"),
"ar": ("تعلّم الإسبانية في أليكانتي", "دورات اللغة الإسبانية للأجانب للتواصل بثقة في الحياة اليومية والعمل والدراسة، والتحضير لامتحان DELE، بما في ذلك مستوى A2 عند الحاجة إليه لطلب الجنسية الإسبانية.", "استكشف دورات الإسبانية", "DELE للجنسية الإسبانية"),
"hi": ("अलिकांते में स्पेनिश सीखें", "विदेशी विद्यार्थियों के लिए स्पेनिश पाठ्यक्रम। रोज़मर्रा के जीवन, काम और पढ़ाई के लिए आत्मविश्वास बढ़ाएँ और DELE परीक्षा की तैयारी करें, जिसमें आवश्यकता होने पर स्पेनिश नागरिकता के लिए A2 स्तर भी शामिल है।", "स्पेनिश पाठ्यक्रम देखें", "नागरिकता के लिए DELE"),
}

SPANISH_HOME_CARD = {
"en": ("Spanish for international students", "Learn Spanish for daily life in Alicante, work or study. Explore our courses and DELE exam preparation."),
"fr": ("Espagnol pour les étrangers", "Apprenez l’espagnol pour la vie quotidienne à Alicante, le travail ou les études. Découvrez nos cours et la préparation au DELE."),
"ru": ("Испанский для иностранцев", "Изучайте испанский для жизни в Аликанте, работы и учёбы. Выберите курс или подготовку к экзамену DELE."),
"uk": ("Іспанська для іноземців", "Вивчайте іспанську для життя в Аліканте, роботи та навчання. Оберіть курс або підготовку до DELE."),
"zh-CN": ("外国学员西班牙语课程", "学习在阿利坎特生活、工作和学习所需的西班牙语。了解我们的课程和 DELE 备考。"),
"ar": ("الإسبانية للأجانب", "تعلّم الإسبانية للحياة اليومية في أليكانتي والعمل والدراسة. اكتشف دوراتنا والتحضير لامتحان DELE."),
"hi": ("विदेशी विद्यार्थियों के लिए स्पेनिश", "अलिकांते में रोज़मर्रा के जीवन, काम और पढ़ाई के लिए स्पेनिश सीखें। हमारे पाठ्यक्रम और DELE परीक्षा की तैयारी देखें।"),
}

HOME_VISUALS = {
    "es": ("Nuestras instalaciones", "Ver las aulas", "Profesora acompañando a un alumno mientras realiza ejercicios"),
    "en": ("Our facilities", "Explore our classrooms", "Two students practising Spanish conversation together"),
    "fr": ("Nos installations", "Découvrir nos salles", "Deux étudiantes pratiquant la conversation en espagnol"),
    "ru": ("Наш центр", "Посмотреть аудитории", "Две ученицы практикуют разговорный испанский"),
    "uk": ("Наші приміщення", "Переглянути аудиторії", "Дві студентки практикують розмовну іспанську"),
    "zh-CN": ("我们的教学设施", "查看教室", "两名学生一起练习西班牙语会话"),
    "ar": ("مرافقنا", "تعرّف على قاعاتنا", "طالبتان تتدربان على المحادثة باللغة الإسبانية"),
    "hi": ("हमारी सुविधाएँ", "हमारी कक्षाएँ देखें", "दो छात्राएँ मिलकर स्पेनिश बातचीत का अभ्यास कर रही हैं"),
}

def hero_image(lang):
    name, size = ('refuerzo-cec', 1536) if lang == 'es' else ('espanol-paneles', 1800)
    alt = HOME_VISUALS[lang][2]
    return f'<img src="/cec-assets/{name}-{size}.webp" srcset="/cec-assets/{name}-768.webp 768w, /cec-assets/{name}-{size}.webp {size}w" sizes="(max-width: 760px) 100vw, 78vw" alt="{escape(alt)}" fetchpriority="high" decoding="async">'

def facilities(lang, text, service_route):
    title, cta, _ = HOME_VISUALS[lang]
    route = service_route('alquiler-de-aulas', lang)
    return f'''<section class="spaces section cec-home-facilities" id="aulas"><div class="wrap cec-facilities-grid">
    <div class="cec-facilities-copy"><h2>{escape(title)}</h2><p>{escape(text['spaces_intro'])}</p>
    <a class="button" href="{route}#espacios-alquiler">{escape(cta)}</a></div>
    <figure class="cec-facilities-image"><img src="/cec-assets/recepcion-iluminada-800.webp" alt="{escape(text['hero_alt'])}" srcset="/cec-assets/recepcion-iluminada-480.webp 480w, /cec-assets/recepcion-iluminada-800.webp 800w, /cec-assets/recepcion-iluminada-1152.webp 1152w" sizes="(max-width: 760px) 100vw, 50vw" loading="lazy" decoding="async"></figure>
  </div></section>'''

def hero(lang, service_route, course_route):
    headline, lead, spanish_cta, secondary_cta = HERO[lang]
    if lang == 'es':
        primary, secondary = (secondary_cta, service_route('refuerzo-academico', lang)), (spanish_cta, service_route('idiomas', lang))
    else:
        primary, secondary = (spanish_cta, service_route('idiomas', lang)), (secondary_cta, course_route('dele', lang))
    return f'''<section class="hero cec-home-hero" aria-labelledby="page-title">
    <div class="hero-copy"><p class="eyebrow">Campoamor · Alicante</p>
      <h1 id="page-title" tabindex="-1">{headline}</h1>
      <p>{lead}</p>
      <div class="actions"><a class="button button-cut" href="{primary[1]}">{primary[0]}</a>
      <a class="button outline" href="{secondary[1]}">{secondary[0]}</a></div>
    </div><figure class="hero-image">{hero_image(lang)}</figure></section>'''

def faq(lang, text, service_route):
    suffix = '' if lang == 'es' else '.' + lang
    sections=[]
    for slug, label in [('idiomas', SPANISH[lang]),('refuerzo-academico', COPY[lang][1]),('alquiler-de-aulas',text['nav'][2])]:
        html = (Path(__file__).parent / (slug + suffix + '.html')).read_text()
        match = re.search(r'<section class="[^"]*\b(?:idi|ref|rent)-faq"[^>]*>.*?</section>',html,re.S)
        rows = re.findall(r'<details\b.*?</details>',match[0],re.S)
        rows = [r.replace('href="#',f'href="{service_route(slug,lang)}#') for r in rows]
        # The homepage already contains the full location guide, so jump to it directly.
        rows = [re.sub(r'href="[^"]*/contacto/#como-llegar"', 'href="#como-llegar"', r) for r in rows]
        sections.append((label,rows))
    # Pull the real pre-enrolment answer from the school support FAQ rather than invent policy.
    registration = sections[1][1].pop(1)
    sections.append((COPY[lang][8],[registration]))
    if lang == 'es':
        sections[0], sections[1] = sections[1], sections[0]
    tabs=''.join(f'<button type="button" data-faq-tab="{i}" aria-pressed="{str(i==0).lower()}" aria-controls="cec-faq-{i}">{escape(label)}</button>' for i,(label,_) in enumerate(sections))
    panels=''.join(f'<div class="cec-faq-panel" id="cec-faq-{i}" data-faq-panel="{i}">{"".join(rows)}</div>' for i,(_,rows) in enumerate(sections))
    return f'<section class="section cec-faq-section" id="faqs"><div class="wrap"><h2>{COPY[lang][7]}</h2><div class="cec-faq-tabs" hidden>{tabs}</div>{panels}</div></section>'
