from html import escape
from pathlib import Path
import re
import json
from localize import LANGUAGES

LABELS = 'title headline free intro cta skip language_link photo heading required name phone email type spanish support mode onsite online either level desired course subjects subjects_example availability timing day start end remove add notes consent privacy send commitment success error invalid limit noscript'.split()
ES = ('Preinscripciones|Encuentra tu grupo|Preinscripción gratuita y sin compromiso|Cuéntanos qué quieres estudiar, tu nivel o curso y qué horarios te vienen bien. Te ayudaremos a encontrar un grupo en Alicante u online.|Preinscríbete|Saltar al contenido|English|Aula de CEC Alicante|Formulario de preinscripción|Todos los campos son obligatorios salvo las observaciones.|Nombre y apellidos|Teléfono con WhatsApp|Correo electrónico|¿Qué te interesa?|Español|Refuerzo escolar|Modalidad|Presencial en Alicante|Online|Indistinta|Nivel actual|Nivel deseado|Curso escolar|Asignaturas|Por ejemplo: Matemáticas, Inglés|Disponibilidad por días y horas|Añade una o varias franjas en hora de Alicante.|Día|Desde|Hasta|Quitar|Añadir franja|Observaciones (opcionales)|He leído y acepto la|política de privacidad|Enviar preinscripción|La preinscripción no reserva plaza ni implica obligación de pago.|Hemos recibido tu preinscripción. Te contactaremos cuando haya una opción que encaje contigo.|No se ha podido confirmar el envío. Vuelve a intentarlo.|Revisa los datos, el prefijo del teléfono y que la hora de fin sea posterior al inicio.|Has alcanzado el límite temporal de envíos. Inténtalo más tarde.|Activa JavaScript para enviar el formulario o escríbenos a')
EN = ('Pre-enrolment|Find your group|Free pre-enrolment with no commitment|Tell us what you want to study, your level or school year and when you are available. We will help you find a group in Alicante or online.|Pre-enrol|Skip to content|Español|Classroom at CEC Alicante|Pre-enrolment form|All fields are required except additional notes.|Full name|WhatsApp phone number|Email address|What are you interested in?|Spanish|Academic support|Format|In person in Alicante|Online|Either|Current level|Target level|School year|Subjects|For example: Maths, English|Availability by day and time|Add one or more time slots in Alicante local time.|Day|From|Until|Remove|Add time slot|Additional notes (optional)|I have read and accept the|privacy policy|Submit pre-enrolment|Pre-enrolment does not reserve a place or require payment.|We received your pre-enrolment. We will contact you when a suitable option is available.|We could not confirm submission. Please try again.|Check your details, phone country code, and that each end time comes after its start time.|You have reached the temporary submission limit. Please try again later.|Enable JavaScript to send the form or email us at')
CTA = {
  "es": "Preinscripción gratuita",
  "en": "Free pre-enrolment",
  "fr": "Préinscription gratuite",
  "ru": "Бесплатная предварительная запись",
  "uk": "Безкоштовна попередня реєстрація",
  "zh-CN": "免费预报名",
  "ar": "تسجيل مسبق مجاني",
  "hi": "निःशुल्क पूर्व पंजीकरण"
}
HOME_ACTIONS = {
  "es": [
    "Encuentra tu curso",
    "Alquila un espacio"
  ],
  "en": [
    "Find your course",
    "Hire a space"
  ],
  "fr": [
    "Trouvez votre cours",
    "Louez un espace"
  ],
  "ru": [
    "Найдите свой курс",
    "Арендуйте помещение"
  ],
  "uk": [
    "Знайдіть свій курс",
    "Орендуйте приміщення"
  ],
  "zh-CN": [
    "查找适合你的课程",
    "租用空间"
  ],
  "ar": [
    "اعثر على دورتك",
    "استأجر مساحة"
  ],
  "hi": [
    "अपना पाठ्यक्रम खोजें",
    "जगह किराए पर लें"
  ]
}
COURSES = [f'{n}.º {stage}' for stage, count in [('Primaria',6),('ESO',4),('Bachillerato',2)] for n in range(1,count+1)]
LEVELS = ['Inicial','A1','A2','B1','B2','C1','C2','Por determinar']
DAYS = ['Lunes','Martes','Miércoles','Jueves','Viernes','Sábado','Domingo']

TRANSLATED = json.loads(Path(__file__).with_name('pre-translations.json').read_text())
def extra(lang, english, spanish):
    if lang == 'es': return spanish
    return TRANSLATED[lang][TRANSLATED['en'].index(english)]

def pre_route(lang):
    return '/inscripciones/' if lang == 'es' else '/inscripciones/' + lang.lower() + '/'

def choices(values, labels, prompt):
    return f'<option value="" selected disabled>{escape(prompt)}</option>' + ''.join(
        f'<option value="{escape(value)}">{escape(label)}</option>'
        for value, label in zip(values, labels, strict=True)
    )

def time_choices(lang, prompt):
    hours = [(f'{minutes // 60:02d}:{minutes % 60:02d}', minutes)
             for minutes in range(9 * 60, 21 * 60 + 1, 30)]
    groups = [
        (extra(lang, 'Evening options', 'Franja de tarde'),
         [hour for hour, minutes in hours if 17 * 60 <= minutes <= 20 * 60]),
        (extra(lang, 'Other times', 'Otros horarios'),
         [hour for hour, minutes in hours if not 17 * 60 <= minutes <= 20 * 60]),
    ]
    return f'<option value="" selected disabled>{escape(prompt)}</option>' + ''.join(
        f'<optgroup label="{escape(label)}">' + ''.join(
            f'<option value="{hour}">{hour}</option>' for hour in values
        ) + '</optgroup>'
        for label, values in groups
    )


def render_pre(lang, header, footer, controls, assets):
    spanish = lang == 'es'
    text = dict(zip(LABELS,ES.split('|') if spanish else TRANSLATED[lang][:len(LABELS)],strict=True))
    text.update(lang=lang,dir=LANGUAGES[lang][2],canonical='https://cecalicante.es'+pre_route(lang),other=pre_route('en' if spanish else 'es'))
    rendered = {key:escape(value) for key,value in text.items()}
    prompt = extra(lang, 'Choose', 'Selecciona')
    rendered['levels'] = choices(LEVELS, LEVELS if spanish else [extra(lang,'Beginner','Inicial'),*LEVELS[1:-1],extra(lang,'Not sure','Por determinar')],prompt)
    rendered['courses'] = choices(COURSES, COURSES if spanish else
        [f'{extra(lang, stage, stage)} {n}' for stage,count in [('Primary school',6),('Lower secondary school (ESO)',4),('Upper secondary school',2)] for n in range(1,count+1)],prompt)
    rendered['days'] = choices(DAYS,DAYS if spanish else [extra(lang, d, d) for d in 'Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split()],prompt)
    rendered['times'] = time_choices(lang, prompt)
    template = Path(__file__).with_name('inscripciones.html').read_text()
    content = re.sub(r'\{\{([a-z_]+)\}\}',lambda match:rendered[match[1]],template)
    alternates = ''.join(f'<link rel="alternate" hreflang="{code}" href="https://cecalicante.es{pre_route("es" if code == "x-default" else code)}">\n' for code in (*LANGUAGES, 'x-default'))
    content = content.replace('<!-- PRE_ALTERNATES -->', alternates)
    for name,value in [('HEADER',header),('FOOTER',footer),('CONTROLS',controls),('CHROME_ASSETS',assets)]:
        content = content.replace(f'<!-- CEC_{name} -->',value)
    return content
