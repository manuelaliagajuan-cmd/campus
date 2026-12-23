"""Services and educational/family legal advice pages, with shared localized chrome."""
from html import escape as e
from localize import LANGUAGES

# services, legal, card copy, legal title/intro, heading, CTA, prudent contact note, image alt, rental intro
COPY = {
'es': ('Servicios','Asesoramiento legal','Alquiler de aulas y orientación jurídica para familias y profesionales de la educación.','Asesoramiento legal educativo y familiar en Alicante','Cuando surge un conflicto educativo, contar con orientación jurídica puede ayudarte a entender tus opciones y proteger los derechos de tu familia. Solicita información para valorar una consulta con un profesional de la abogacía.','¿En qué podemos orientarte?','Solicitar información','La consulta, sus condiciones y la disponibilidad del profesional se confirmarán antes de contratar. Cada caso requiere una valoración individual. Para el primer contacto, no envíes documentación ni datos sensibles de menores.','Imagen ilustrativa de documentación jurídica y una figura de la Justicia','Espacios equipados para impartir clases, talleres y sesiones de formación.'),
'en': ('Services','Legal advice','Classroom hire and legal guidance for families and education professionals.','Education and family legal advice in Alicante','When an educational dispute arises, legal guidance can help you understand your options and protect your family’s rights. Enquire about a consultation with a legal professional.','How can we help?','Request information','Consultation terms and professional availability will be confirmed before engagement. Each case needs individual assessment. Please do not send documents or sensitive information about minors in your initial enquiry.','Illustrative image of legal documents and a figure of Justice','Equipped spaces for classes, workshops and training.'),
'fr': ('Services','Conseil juridique','Location de salles et accompagnement juridique des familles et des professionnels de l’éducation.','Conseil juridique en droit scolaire et familial à Alicante','Un accompagnement juridique peut vous aider à comprendre vos options et à protéger les droits de votre famille en cas de conflit scolaire. Renseignez-vous sur une consultation avec un professionnel du droit.','Dans quels domaines pouvons-nous vous orienter ?','Demander des informations','Les conditions et la disponibilité du professionnel seront confirmées avant tout engagement. Chaque situation nécessite une évaluation individuelle. Ne transmettez pas de documents ni de données sensibles concernant des mineurs lors du premier contact.','Image illustrative de documents juridiques et d’une statue de la Justice','Salles équipées pour les cours, ateliers et formations.'),
'ru': ('Услуги','Юридическая консультация','Аренда аудиторий и правовая помощь семьям и специалистам образования.','Юридические консультации по школьным и семейным вопросам в Аликанте','При конфликте в сфере образования юридическая консультация поможет понять возможные варианты и защитить права семьи. Узнайте о возможности консультации с адвокатом.','По каким вопросам можно обратиться?','Запросить информацию','Условия и доступность специалиста подтверждаются до заключения договора. Каждый случай оценивается индивидуально. При первом обращении не отправляйте документы и конфиденциальные данные несовершеннолетних.','Иллюстрация: юридические документы и статуэтка Фемиды','Оборудованные помещения для занятий, семинаров и обучения.'),
'uk': ('Послуги','Юридична консультація','Оренда аудиторій та правова підтримка родин і фахівців освіти.','Юридичні консультації з освітніх та сімейних питань в Аліканте','У разі освітнього конфлікту правова консультація допоможе зрозуміти можливі варіанти та захистити права родини. Дізнайтеся про консультацію з адвокатом.','З яких питань можна звернутися?','Запитати інформацію','Умови та доступність фахівця підтверджуються до укладення договору. Кожен випадок оцінюється індивідуально. Під час першого звернення не надсилайте документи й чутливі дані неповнолітніх.','Ілюстрація юридичних документів і статуетки Феміди','Обладнані приміщення для занять, майстер-класів і навчання.'),
'zh-CN': ('服务','法律咨询','为家庭与教育专业人士提供教室租赁及法律咨询。','阿利坎特教育与家庭法律咨询','遇到教育纠纷时，法律咨询可帮助您了解可行方案并保护家庭权益。欢迎咨询与法律专业人士预约的相关信息。','我们可以在哪些方面提供指导？','咨询详情','在正式委托前确认咨询条件及专业人士的可预约时间。每个案例均需单独评估。首次联系时请勿发送文件或未成年人的敏感个人信息。','法律文件与正义女神雕像的示意照片','适合授课、工作坊和培训活动的配套空间。'),
'ar': ('الخدمات','الاستشارة القانونية','تأجير قاعات دراسية وإرشاد قانوني للأسر والمتخصصين في التعليم.','استشارات قانونية تعليمية وأسرية في أليكانتي','عند حدوث نزاع تعليمي، يمكن للإرشاد القانوني مساعدتك على فهم الخيارات وحماية حقوق أسرتك. استفسر عن إمكانية التشاور مع محامٍ.','في أي مجالات يمكننا مساعدتك؟','طلب معلومات','يتم تأكيد شروط الاستشارة وتوافر المختص قبل التعاقد. تتطلب كل حالة تقييماً فردياً. يرجى عدم إرسال وثائق أو بيانات حساسة عن القاصرين عند التواصل الأول.','صورة توضيحية لوثائق قانونية وتمثال العدالة','قاعات مجهزة للدروس وورش العمل والتدريب.'),
'hi': ('सेवाएँ','कानूनी परामर्श','परिवारों और शिक्षा पेशेवरों के लिए कक्षा किराया और कानूनी मार्गदर्शन।','अलिकांते में शिक्षा और पारिवारिक कानूनी परामर्श','शिक्षा संबंधी विवाद में कानूनी मार्गदर्शन आपको विकल्प समझने और परिवार के अधिकारों की रक्षा करने में मदद कर सकता है। कानूनी पेशेवर के साथ परामर्श की जानकारी माँगें।','किन विषयों में मार्गदर्शन मिल सकता है?','जानकारी माँगें','सेवा लेने से पहले परामर्श की शर्तें और पेशेवर की उपलब्धता की पुष्टि होगी। हर मामले का अलग मूल्यांकन आवश्यक है। पहली बार संपर्क करते समय नाबालिगों के दस्तावेज़ या संवेदनशील जानकारी न भेजें।','कानूनी दस्तावेज़ और न्याय की प्रतिमा का उदाहरणात्मक चित्र','कक्षाओं, कार्यशालाओं और प्रशिक्षण के लिए सुसज्जित स्थान।'),
}

AREAS = {
'es': [
('Acoso escolar y ciberacoso','Orientación ante bullying y ciberbullying, preparación de escritos para solicitar la activación del protocolo aplicable y medidas de protección, y actuaciones ante la Inspección Educativa. En casos graves, valoración de posibles reclamaciones de responsabilidad civil o acciones penales, según los hechos y la edad del presunto responsable. Si tiene entre 14 y 17 años, se valorará la aplicación de la Ley Orgánica 5/2000.'),
('Admisión y escolarización','Alegaciones y recursos administrativos ante la denegación de plazas, errores en la baremación o discrepancias en los criterios de zonificación.'),
('Necesidades educativas especiales (ACNEE / NEAE)','Valoración de reclamaciones sobre apoyos educativos (pedagogía terapéutica, audición y lenguaje, personal auxiliar), adaptaciones curriculares y dictámenes de escolarización.'),
('Sanciones y expedientes disciplinarios','Defensa ante expulsiones, expedientes y medidas correctoras; revisión de la proporcionalidad y de las garantías de audiencia y defensa del alumnado.'),
('Evaluación y calificaciones','Orientación y reclamaciones formales en caso de discrepancias relevantes sobre calificaciones finales, criterios de evaluación, promoción o titulación.'),
('Conflictos familiares sobre educación','Valoración de vías de acuerdo, mediación cuando proceda y representación judicial en desacuerdos sobre decisiones de patria potestad: elección o cambio de centro, tipo de escolarización o enseñanza religiosa.'),
('Becas y ayudas al estudio','Alegaciones y recursos frente a denegaciones de becas o solicitudes de reintegro, atendiendo a los requisitos y plazos aplicables.'),
],
'en': [
('Bullying and cyberbullying','Guidance on school protection protocols, written requests, education inspectorate complaints and assessment of possible civil or criminal action where appropriate.'),
('Admissions and school placement','Administrative objections and appeals concerning rejected applications, allocation scores or school catchment areas.'),
('Special educational needs (ACNEE / NEAE)','Assessment of requests for educational support, curriculum adaptations and school placement decisions.'),
('Disciplinary measures','Defence concerning expulsions or disciplinary proceedings and review of proportionality and procedural safeguards.'),
('Assessment and grades','Guidance on formal challenges to final grades, assessment criteria, progression or qualifications.'),
('Family disputes over education','Assessment of agreement, appropriate mediation or court representation in disputes over school choice, change of school or religious education.'),
('Scholarships and study grants','Administrative challenges to refused grants or repayment demands, subject to applicable requirements and deadlines.'),
],
'fr': [
('Harcèlement scolaire et cyberharcèlement','Orientation sur les protocoles de protection, les courriers à l’établissement, les démarches auprès de l’inspection et les éventuelles actions civiles ou pénales.'),
('Admission et scolarisation','Réclamations et recours administratifs concernant les refus de place, les barèmes et les secteurs scolaires.'),
('Besoins éducatifs particuliers (ACNEE / NEAE)','Évaluation des demandes de soutien, d’adaptations pédagogiques et des décisions de scolarisation.'),
('Sanctions disciplinaires','Défense en cas d’exclusion ou de procédure disciplinaire, examen de la proportionnalité et des garanties procédurales.'),
('Évaluation et notes','Accompagnement pour les contestations de notes, de critères d’évaluation, de passage ou de diplômes.'),
('Conflits familiaux liés à l’éducation','Recherche d’accord, médiation lorsque possible ou représentation judiciaire en cas de désaccord sur le choix de l’école ou l’enseignement religieux.'),
('Bourses et aides aux études','Recours contre un refus ou une demande de remboursement, selon les conditions et délais applicables.'),
],
'ru': [
('Буллинг и кибербуллинг','Консультации по протоколам защиты, письменным обращениям в школу и образовательную инспекцию, оценка возможных гражданских или уголовных мер.'),
('Приём и зачисление','Административные жалобы по отказам в зачислении, начислению баллов и школьным зонам.'),
('Особые образовательные потребности (ACNEE / NEAE)','Оценка запросов по поддержке учащихся, адаптации программы и решениям о зачислении.'),
('Дисциплинарные меры','Защита при исключении и дисциплинарных процедурах, проверка соразмерности и процессуальных гарантий.'),
('Оценки и аттестация','Консультации по оспариванию итоговых оценок, критериев, перевода в следующий класс и квалификаций.'),
('Семейные споры об образовании','Оценка возможности соглашения, медиации или судебного представительства при разногласиях о выборе школы или религиозном обучении.'),
('Стипендии и пособия','Административное обжалование отказов или требований возврата с учётом сроков и условий.'),
],
'uk': [
('Булінг і кібербулінг','Консультації щодо протоколів захисту, письмових звернень до школи й освітньої інспекції та оцінка можливих цивільних або кримінальних заходів.'),
('Вступ і зарахування','Адміністративні скарги щодо відмов у зарахуванні, нарахування балів і шкільних зон.'),
('Особливі освітні потреби (ACNEE / NEAE)','Оцінка запитів щодо підтримки учнів, адаптації програми та рішень про зарахування.'),
('Дисциплінарні заходи','Захист у разі виключення або дисциплінарних проваджень, перевірка пропорційності та процесуальних гарантій.'),
('Оцінки й атестація','Консультації щодо оскарження підсумкових оцінок, критеріїв, переведення та кваліфікацій.'),
('Сімейні спори щодо освіти','Оцінка можливостей домовленості, медіації або судового представництва щодо вибору школи чи релігійного навчання.'),
('Стипендії та допомога','Адміністративне оскарження відмов або вимог повернення з урахуванням строків та умов.'),
],
'zh-CN': [
('校园欺凌与网络欺凌','就保护流程、书面申请、向教育监察机构反映情况及可能的民事或刑事途径提供评估。'),
('入学与学位分配','针对入学被拒、评分或学区划分问题的行政申诉。'),
('特殊教育需求（ACNEE / NEAE）','评估教育支持、课程调整及入学安置决定的相关申请。'),
('纪律处分','就停学、开除或纪律程序提供辩护指导，并审查比例原则和程序保障。'),
('评估与成绩','就最终成绩、评价标准、升学或资格认定的正式申诉提供指导。'),
('家庭教育纠纷','针对择校、转学或宗教教育的分歧，评估协商、适当调解或诉讼代理的途径。'),
('奖学金与学习资助','根据适用条件和期限，对资助拒绝或退还要求提出行政申诉。'),
],
'ar': [
('التنمر المدرسي والإلكتروني','إرشاد بشأن بروتوكولات الحماية والمراسلات مع المدرسة والتفتيش التعليمي وتقييم المسارات المدنية أو الجنائية المحتملة.'),
('القبول والتسجيل المدرسي','التظلمات الإدارية بشأن رفض القبول أو احتساب النقاط أو النطاقات المدرسية.'),
('الاحتياجات التعليمية الخاصة (ACNEE / NEAE)','تقييم طلبات الدعم والتكييفات المنهجية وقرارات الإلحاق المدرسي.'),
('العقوبات التأديبية','الدفاع في حالات الفصل أو الإجراءات التأديبية ومراجعة التناسب وضمانات الإجراءات.'),
('التقييم والدرجات','الإرشاد في الاعتراضات الرسمية على الدرجات النهائية ومعايير التقييم والترقية والشهادات.'),
('الخلافات الأسرية بشأن التعليم','تقييم الاتفاق أو الوساطة حيث تناسب أو التمثيل القضائي بشأن اختيار المدرسة أو تغييرها أو التعليم الديني.'),
('المنح والمساعدات الدراسية','التظلمات ضد رفض المنح أو طلبات استردادها وفق الشروط والمواعيد المعمول بها.'),
],
'hi': [
('स्कूल में बुलिंग और साइबरबुलिंग','सुरक्षा प्रोटोकॉल, स्कूल और शिक्षा निरीक्षण को लिखित अनुरोध तथा उचित नागरिक या आपराधिक विकल्पों का मूल्यांकन।'),
('प्रवेश और स्कूल आवंटन','प्रवेश अस्वीकृति, अंक निर्धारण और स्कूल क्षेत्र से संबंधित प्रशासनिक अपील।'),
('विशेष शैक्षणिक आवश्यकताएँ (ACNEE / NEAE)','शैक्षणिक सहायता, पाठ्यक्रम अनुकूलन और स्कूल आवंटन निर्णयों का मूल्यांकन।'),
('अनुशासनात्मक कार्रवाई','निष्कासन या अनुशासनात्मक प्रक्रिया में बचाव, आनुपातिकता और प्रक्रियागत अधिकारों की समीक्षा।'),
('मूल्यांकन और अंक','अंतिम अंकों, मूल्यांकन मानदंडों, प्रोन्नति या प्रमाणपत्र पर औपचारिक आपत्ति का मार्गदर्शन।'),
('शिक्षा संबंधी पारिवारिक विवाद','स्कूल चयन, परिवर्तन या धार्मिक शिक्षा पर असहमति में समझौता, उपयुक्त मध्यस्थता या न्यायिक प्रतिनिधित्व का मूल्यांकन।'),
('छात्रवृत्ति और सहायता','लागू शर्तों और समय-सीमा के अनुसार छात्रवृत्ति अस्वीकृति या राशि वापसी की मांग पर प्रशासनिक अपील।'),
],
}

def render(slug, lang, header, footer, controls, chrome, domain, service_route, t):
    services, legal, blurb, title, lead, heading, cta, note, alt, rent = COPY[lang]
    if slug == 'servicios':
        description = blurb
        pagetitle = services
        panels = [(t['nav'][2], rent, 'small-actual-960.webp', 'alquiler-de-aulas'), (legal, lead, 'legal-consulta.webp', 'asesoramiento-legal')]
        cards = ''.join(f'<a class="cec-service-choice" href="{service_route(url,lang)}"><img src="/cec-assets/{image}" alt="" loading="lazy"><div><h2>{e(label)}</h2><p>{e(copy)}</p><span class="button">{e(label)} <span aria-hidden="true">→</span></span></div></a>' for label,copy,image,url in panels)
        main = f'<section class="section wrap cec-services-intro"><p class="eyebrow">CEC · Campoamor, Alicante</p><h1>{e(services)}</h1><p>{e(blurb)}</p><div class="cec-service-choices">{cards}</div></section>'
    else:
        description = lead
        pagetitle = title
        cards = ''.join(f'<details><summary>{e(label)}</summary><p>{e(body)}</p></details>' for label,body in AREAS[lang])
        # Do not advertise a particular lawyer, fees, outcome or appointment until confirmed.
        target = service_route('contacto',lang) + '#enquiry'
        main = f'''<section class="cec-legal-hero"><div class="wrap cec-legal-grid"><div><p class="eyebrow">{e(legal)} · CEC</p><h1>{e(title)}</h1><p>{e(lead)}</p><a class="button" href="{target}">{e(cta)} <span aria-hidden="true">→</span></a></div><img src="/cec-assets/legal-consulta.webp" width="1200" height="800" alt="{e(alt)}" fetchpriority="high"></div></section>
        <section class="section wrap cec-legal-areas"><h2>{e(heading)}</h2><div class="cec-legal-list">{cards}</div></section>
        <section class="cec-legal-contact section"><div class="wrap"><h2>{e(cta)}</h2><p>{e(note)}</p><a class="button" href="{target}">{e(cta)} <span aria-hidden="true">→</span></a></div></section>'''
    alternates = ''.join(f'<link rel="alternate" hreflang="{code}" href="{domain}{service_route(slug, "es" if code=="x-default" else code)}">' for code in (*LANGUAGES, 'x-default'))
    return f'''<!doctype html><html lang="{lang}" dir="{LANGUAGES[lang][2]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(pagetitle)} | CEC Alicante</title><meta name="description" content="{e(description,quote=True)}"><link rel="canonical" href="{domain}{service_route(slug,lang)}">{alternates}<link rel="icon" href="/cec-assets/favicon.png">{chrome}</head><body id="top"><a class="skip" href="#main">{e(t['skip'])}</a>{header}<main id="main">{main}</main>{footer}{controls}</body></html>'''
