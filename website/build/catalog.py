"""Public course catalogue, based solely on CEC's published Spanish tariffs."""
from html import escape as e
from urllib.parse import urlencode
from localize import route, LANGUAGES
from preinscripciones import pre_route, CTA

PDF='/pdf/precios-espanol-cec-2026-2027.pdf'
TEST='https://campus.cecalicante.es/prueba-espanol.html'

def price_pdf(lang):
    return PDF if lang == 'es' else PDF.replace('.pdf', '-' + lang.lower() + '.pdf')

def placement_test(lang):
    return TEST if lang == 'es' else TEST + '?' + urlencode({'lang': lang})
COURSES=[
    ('profesional','group','onsite','curso-profesional.webp',80,225,2),
    ('refuerzo-espanol','group','onsite','espanol-paneles-768.webp',75,195,2),
    ('dele','group','onsite','curso-dele.webp',75,195,2),
    ('intensivo','group','onsite','idiomas-paneles-960.webp',245,None,8),
    ('particulares-presencial','private','onsite','curso-particular.webp',30,None,None),
    ('particulares-online','private','online','curso-online.webp',25,None,None),
]
# The same course data is shared across every locale. All prices are per person.
FIELDS='title filters all mode kind onsite online group private reset found empty view level pdf month quarter session hours flexible from price options description related back choose availability image_note'.split()
UI={
'es':'Cursos de español|Filtrar cursos|Todos|Modalidad|Tipo de curso|Presencial|Online|En grupo|Particular|Quitar filtros|Cursos disponibles|No hay cursos que coincidan con estos filtros.|Ver curso|Prueba de nivel|Descargar tarifas (PDF)|mes|trimestre|clase|h/semana|Horario flexible|Desde|Tarifas por persona|Elige tu opción|Sobre el curso|Otros cursos de español|Volver a los cursos|Selecciona una tarifa|Horarios y plazas sujetos a confirmación. La preinscripción es gratuita y sin compromiso.|Fotografías ilustrativas.',
'en':'Spanish courses|Filter courses|All|Format|Course type|In person|Online|Group|Private|Clear filters|Available courses|No courses match these filters.|View course|Placement test|Download prices (PDF)|month|quarter|lesson|h/week|Flexible schedule|From|Prices per person|Choose your option|About the course|Other Spanish courses|Back to courses|Select a price option|Schedules and places are subject to confirmation. Pre-enrolment is free with no commitment.|Illustrative photographs.',
'fr':'Cours d’espagnol|Filtrer les cours|Tous|Modalité|Type de cours|En présentiel|En ligne|En groupe|Particulier|Effacer les filtres|Cours disponibles|Aucun cours ne correspond aux filtres.|Voir le cours|Test de niveau|Télécharger les tarifs (PDF)|mois|trimestre|cours|h/semaine|Horaires flexibles|À partir de|Tarifs par personne|Choisissez votre option|À propos du cours|Autres cours d’espagnol|Retour aux cours|Sélectionnez un tarif|Horaires et places sous réserve de confirmation. Préinscription gratuite et sans engagement.|Photographies à titre illustratif.',
'ru':'Курсы испанского|Фильтры курсов|Все|Формат|Тип курса|Очно|Онлайн|В группе|Индивидуально|Сбросить фильтры|Доступные курсы|Нет курсов по этим фильтрам.|Подробнее|Тест уровня|Скачать цены (PDF)|мес.|квартал|занятие|ч/нед.|Гибкое расписание|От|Цены за человека|Выберите вариант|О курсе|Другие курсы испанского|Назад к курсам|Выберите тариф|Расписание и наличие мест уточняются. Предварительная запись бесплатна и ни к чему не обязывает.|Иллюстративные фотографии.',
'uk':'Курси іспанської|Фільтри курсів|Усі|Формат|Тип курсу|Очно|Онлайн|У групі|Індивідуально|Скинути фільтри|Доступні курси|Немає курсів за цими фільтрами.|Докладніше|Тест рівня|Завантажити ціни (PDF)|міс.|квартал|заняття|год/тиж.|Гнучкий розклад|Від|Ціни за особу|Оберіть варіант|Про курс|Інші курси іспанської|Назад до курсів|Оберіть тариф|Розклад і місця потребують підтвердження. Попередня реєстрація безкоштовна та без зобов’язань.|Ілюстративні фотографії.',
'zh-CN':'西班牙语课程|筛选课程|全部|授课方式|课程类型|面授|线上|小组课|私人课|清除筛选|可选课程|没有符合筛选条件的课程。|查看课程|水平测试|下载价目表 (PDF)|月|季度|节课|小时/周|时间灵活|起价|每人价格|选择课程方案|课程介绍|其他西班牙语课程|返回课程|选择价格方案|上课时间和名额须经确认。免费预报名，无需承诺。|图片仅供参考。',
'ar':'دورات اللغة الإسبانية|تصفية الدورات|الكل|طريقة الدراسة|نوع الدورة|حضوري|عبر الإنترنت|مجموعة|خاص|إزالة التصفية|الدورات المتاحة|لا توجد دورات تطابق هذه الخيارات.|عرض الدورة|اختبار المستوى|تحميل الأسعار (PDF)|شهر|ثلاثة أشهر|درس|س/أسبوع|مواعيد مرنة|ابتداءً من|الأسعار للفرد|اختر خيارك|عن الدورة|دورات إسبانية أخرى|العودة إلى الدورات|اختر السعر|المواعيد والأماكن تخضع للتأكيد. التسجيل المسبق مجاني ودون التزام.|صور توضيحية.',
'hi':'स्पेनिश पाठ्यक्रम|पाठ्यक्रम फ़िल्टर करें|सभी|माध्यम|पाठ्यक्रम का प्रकार|केंद्र में|ऑनलाइन|समूह|निजी|फ़िल्टर हटाएँ|उपलब्ध पाठ्यक्रम|इन विकल्पों से कोई पाठ्यक्रम नहीं मिला।|पाठ्यक्रम देखें|स्तर परीक्षण|शुल्क डाउनलोड करें (PDF)|माह|तिमाही|कक्षा|घंटे/सप्ताह|लचीला समय|से|प्रति व्यक्ति शुल्क|अपना विकल्प चुनें|पाठ्यक्रम के बारे में|अन्य स्पेनिश पाठ्यक्रम|पाठ्यक्रमों पर लौटें|शुल्क विकल्प चुनें|समय और स्थान की पुष्टि आवश्यक है। पूर्व पंजीकरण निःशुल्क है और कोई बाध्यता नहीं है।|चित्र केवल उदाहरण हैं।',
}
NAMES={
'es':['Español profesional','Refuerzo de español','Preparación DELE','Español intensivo','Clases particulares de español','Clases particulares de español'],
'en':['Professional Spanish','Spanish reinforcement','DELE preparation','Intensive Spanish','Private Spanish lessons','Private Spanish lessons'],
'fr':['Espagnol professionnel','Renforcement en espagnol','Préparation au DELE','Espagnol intensif','Cours particuliers d’espagnol','Cours particuliers d’espagnol'],
'ru':['Испанский для работы','Дополнительный испанский','Подготовка к DELE','Интенсивный испанский','Индивидуальный испанский','Индивидуальный испанский'],
'uk':['Іспанська для роботи','Додаткові заняття з іспанської','Підготовка до DELE','Інтенсивна іспанська','Індивідуальна іспанська','Індивідуальна іспанська'],
'zh-CN':['职业西班牙语','西班牙语巩固','DELE 考试准备','强化西班牙语','西班牙语私人课','西班牙语私人课'],
'ar':['الإسبانية المهنية','تقوية الإسبانية','التحضير لاختبار DELE','الإسبانية المكثفة','دروس إسبانية خاصة','دروس إسبانية خاصة'],
'hi':['व्यावसायिक स्पेनिश','स्पेनिश में सुधार','DELE की तैयारी','गहन स्पेनिश','निजी स्पेनिश कक्षाएँ','निजी स्पेनिश कक्षाएँ'],
}
DESCS={
'es':['Practica el español que necesitas para comunicarte en el entorno laboral, con vocabulario y situaciones profesionales.','Refuerza lo que ya sabes de español, resuelve dudas y gana soltura en la conversación.','Familiarízate con las tareas habituales del examen DELE y desarrolla las destrezas lingüísticas necesarias para prepararlo.','Avanza con un ritmo de estudio más intensivo, combinando comprensión, expresión y práctica comunicativa.','Aprende a tu ritmo con clases adaptadas a tus objetivos y disponibilidad.','Aprende a tu ritmo con clases online adaptadas a tus objetivos y disponibilidad.'],
'en':['Practise the Spanish you need at work, with professional vocabulary and situations.','Consolidate your Spanish, clarify questions and become more confident in conversation.','Get familiar with typical DELE exam tasks and develop the language skills needed to prepare.','Make progress at a faster pace through comprehension, expression and communicative practice.','Learn at your own pace with lessons adapted to your goals and availability.','Learn at your own pace with online lessons adapted to your goals and availability.'],
'fr':['Pratiquez l’espagnol utile au travail, avec le vocabulaire et les situations professionnelles.','Consolidez votre espagnol, clarifiez vos doutes et gagnez en aisance à l’oral.','Familiarisez-vous avec les épreuves du DELE et développez vos compétences linguistiques.','Progressez à un rythme plus intensif grâce à la compréhension, à l’expression et à la pratique.','Apprenez à votre rythme avec des cours adaptés à vos objectifs et disponibilités.','Apprenez à votre rythme en ligne, selon vos objectifs et disponibilités.'],
'ru':['Практикуйте испанский для работы, профессиональную лексику и ситуации.','Закрепляйте знания, разбирайте вопросы и увереннее общайтесь на испанском.','Познакомьтесь с заданиями DELE и развивайте навыки для подготовки к экзамену.','Учитесь в интенсивном темпе, развивая понимание, речь и общение.','Учитесь в своём темпе с учётом целей и времени.','Учитесь онлайн в своём темпе с учётом целей и времени.'],
'uk':['Практикуйте іспанську для роботи, професійну лексику й ситуації.','Закріплюйте знання, з’ясовуйте питання й упевненіше спілкуйтеся іспанською.','Ознайомтеся із завданнями DELE та розвивайте навички для підготовки до іспиту.','Навчайтеся в інтенсивному темпі, розвиваючи розуміння, мовлення й спілкування.','Навчайтеся у своєму темпі відповідно до цілей і доступного часу.','Навчайтеся онлайн у своєму темпі відповідно до цілей і доступного часу.'],
'zh-CN':['练习职场所需的西班牙语词汇和沟通场景。','巩固已有知识，解答疑问，提升会话信心。','熟悉 DELE 考试常见题型，培养备考所需的语言能力。','通过理解、表达和交流练习，以更快的节奏学习。','根据个人目标和时间安排，以自己的节奏学习。','根据个人目标和时间安排，在线灵活学习。'],
'ar':['تدرّب على الإسبانية التي تحتاجها للعمل من خلال المفردات والمواقف المهنية.','عزّز معارفك باللغة الإسبانية وحلّ تساؤلاتك وزد ثقتك في المحادثة.','تعرّف على مهام امتحان DELE وطوّر المهارات اللازمة للتحضير له.','تقدّم بوتيرة مكثفة من خلال الفهم والتعبير والتدريب على التواصل.','تعلّم بالوتيرة المناسبة لك حسب أهدافك ووقتك.','تعلّم عبر الإنترنت بالوتيرة المناسبة لك حسب أهدافك ووقتك.'],
'hi':['कामकाजी परिस्थितियों और पेशेवर शब्दावली के साथ स्पेनिश का अभ्यास करें।','अपनी स्पेनिश मज़बूत करें, सवाल सुलझाएँ और बातचीत में आत्मविश्वास बढ़ाएँ।','DELE परीक्षा के सामान्य कार्यों से परिचित हों और ज़रूरी भाषा कौशल विकसित करें।','समझ, अभिव्यक्ति और संवाद का अभ्यास करते हुए तेज़ गति से आगे बढ़ें।','अपने लक्ष्यों और उपलब्ध समय के अनुसार सीखें।','अपने लक्ष्यों और उपलब्ध समय के अनुसार ऑनलाइन सीखें।'],
}
BONO={'es':'Bono de {n} clases','en':'Pack of {n} lessons','fr':'Forfait de {n} cours','ru':'Пакет из {n} занятий','uk':'Пакет із {n} занять','zh-CN':'{n} 节课套餐','ar':'باقة {n} دروس','hi':'{n} कक्षाओं का पैक'}
def ui(lang):
    values=UI[lang].split('|')
    assert len(values)==len(FIELDS), (lang,len(values),len(FIELDS))
    return dict(zip(FIELDS,values))
def course_route(slug,lang):
    return route(lang)+'idiomas/cursos/'+slug+'/'
def name(index,lang):
    return NAMES[lang][index]
def full_name(index,lang):
    t=ui(lang)
    return name(index,lang)+' · '+t[COURSES[index][2]]
def money(n): return f'{n} €'
def cover(index,lang):
    slug,kind,mode,img,price,quarter,hours=COURSES[index]
    t=ui(lang)
    return f'''<div class="course-cover cover-{slug}"><img class="course-photo" src="/cec-assets/{img}" alt="" loading="lazy" decoding="async" width="960" height="720"><div class="course-veil"></div><div class="course-cover-content"><span class="course-mode">{e(t[mode])}</span><strong>{e(name(index,lang))}</strong><img class="course-mark" src="/cec-assets/logo-white.svg?v=cec-45" alt="CEC" width="936" height="254" loading="lazy"></div></div>'''
def card(index,lang):
    slug,kind,mode,img,price,quarter,hours=COURSES[index]
    t=ui(lang)
    unit=t['month'] if kind=='group' else t['session']
    duration=f'{hours} {t["hours"]}' if hours else t['flexible']
    return f'''<a class="course-card" href="{course_route(slug,lang)}" data-course-card data-kind="{kind}" data-mode="{mode}">{cover(index,lang)}<div class="course-card-bottom"><p>{e(t[kind])} · {e(duration)}</p><div class="course-card-price"><span><b>{money(price)}</b><small> / {e(unit)}</small></span><span class="course-arrow" aria-hidden="true">↗</span></div></div></a>'''
def catalogue(lang):
    t=ui(lang)
    def filters(key,values):
        return f'<fieldset><legend>{e(t[key])}</legend><div class="catalog-pills">'+''.join(f'<label><input type="radio" name="{key}" value="{value}"'+(' checked' if value=='all' else '')+f'><span>{e(t[value])}</span></label>' for value in ('all',*values))+'</div></fieldset>'
    return f'''<section class="wrap idi-section catalog-section" id="elige-idioma" aria-labelledby="idiomas-titulo">
    <div class="catalog-heading"><h2 id="idiomas-titulo">{e(t['title'])}</h2><div class="catalog-tools"><a href="{placement_test(lang)}">{e(t['level'])} ↗</a><a href="{price_pdf(lang)}" download>{e(t['pdf'])} ↓</a></div></div>
    <div class="catalog-filters" data-catalog-filters hidden><div class="catalog-filter-title"><strong>{e(t['filters'])}</strong><button type="button" class="catalog-reset" data-catalog-reset>{e(t['reset'])}</button></div><div class="catalog-filter-row">{filters('mode',('onsite','online'))}{filters('kind',('group','private'))}</div></div>
    <p class="catalog-count" data-catalog-count aria-live="polite"><span>6</span> · {e(t['found'])}</p>
    <div class="catalog-grid">{''.join(card(i,lang) for i in range(len(COURSES)))}</div>
    <p class="catalog-empty" data-catalog-empty hidden>{e(t['empty'])}</p>
    </section>'''
def options(i,lang):
    c=COURSES[i]
    slug,kind,mode,img,price,quarter,hours=c
    t=ui(lang)
    if kind=='group':
        return [('mes',t['month'],price)]+([('trimestre',t['quarter'],quarter)] if quarter else [])
    prices=(135,195,270) if mode=='onsite' else (110,165,225)
    return [('clase','1 '+t['session'],price)]+[(str(n),BONO[lang].format(n=n),p) for n,p in zip((5,8,12),prices)]
def enrol_url(i,lang,option):
    slug,_,mode,*_=COURSES[i]
    return pre_route(lang)+'?'+urlencode({'curso':'espanol','programa':slug,'modalidad':'presencial' if mode=='onsite' else 'online','tarifa':option})
def detail(i,lang,header,footer,controls,chrome,domain):
    slug,kind,mode,img,price,quarter,hours=COURSES[i]
    t=ui(lang); title=full_name(i,lang); desc=DESCS[lang][i]
    opts=options(i,lang)
    price_rows=''.join(f'<label class="course-rate"><input type="radio" name="course-rate" value="{e(enrol_url(i,lang,key))}" data-price="{p}"'+(' checked' if idx==0 else '')+f'><span>{e(label)}</span><b>{money(p)}</b></label>' for idx,(key,label,p) in enumerate(opts))
    related=[j for j in range(len(COURSES)) if j!=i][:3]
    alternates=''.join(f'<link rel="alternate" hreflang="{code}" href="{domain+course_route(slug,lang2)}">' for code,lang2 in [(x,x) for x in LANGUAGES]+[('x-default','es')])
    return f'''<!doctype html>
<html lang="{lang}" dir="{LANGUAGES[lang][2]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)} | CEC Alicante</title><meta name="description" content="{e(desc)}"><meta name="robots" content="index,follow"><link rel="canonical" href="{domain+course_route(slug,lang)}">{alternates}<link rel="icon" href="/cec-assets/favicon.png">{chrome}<link rel="stylesheet" href="/cec-assets/catalog.css?v=1"><script src="/cec-assets/catalog.js?v=1" defer></script></head>
<body id="top">{header}<main class="wrap course-detail section" id="contenido"><a class="course-back" href="{route(lang)}idiomas/#elige-idioma">← {e(t['back'])}</a><div class="course-detail-grid">{cover(i,lang)}<div class="course-info"><p class="eyebrow">{e(t[kind])} · {e(t[mode])}</p><h1>{e(name(i,lang))}</h1><p class="course-duration">{e(str(hours)+' '+t['hours'] if hours else t['flexible'])} · {e(t['price'])}</p><p>{e(desc)}</p><div class="course-rates"><h2>{e(t['options'])}</h2><fieldset><legend class="visually-hidden">{e(t['choose'])}</legend>{price_rows}</fieldset></div><a class="button course-enrol" data-course-enrol href="{e(enrol_url(i,lang,opts[0][0]))}">{e(CTA[lang])}</a><p class="course-availability">{e(t['availability'])}</p><div class="catalog-tools"><a href="{placement_test(lang)}">{e(t['level'])} ↗</a><a href="{price_pdf(lang)}" download>{e(t['pdf'])} ↓</a></div></div></div>
<section class="course-related"><h2>{e(t['related'])}</h2><div class="catalog-grid">{''.join(card(j,lang) for j in related)}</div></section></main>{footer}{controls}</body></html>'''
