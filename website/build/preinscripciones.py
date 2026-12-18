from html import escape
from pathlib import Path
import re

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

def pre_route(lang):
    return '/inscripciones/' if lang == 'es' else '/inscripciones/en/'

def choices(values, labels, prompt):
    return f'<option value="" selected disabled>{escape(prompt)}</option>' + ''.join(
        f'<option value="{escape(value)}">{escape(label)}</option>'
        for value, label in zip(values, labels, strict=True)
    )

def time_choices(spanish, prompt):
    hours = [(f'{minutes // 60:02d}:{minutes % 60:02d}', minutes)
             for minutes in range(9 * 60, 21 * 60 + 1, 30)]
    groups = [
        ('Franja de tarde' if spanish else 'Evening options',
         [hour for hour, minutes in hours if 17 * 60 <= minutes <= 20 * 60]),
        ('Otros horarios' if spanish else 'Other times',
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
    text = dict(zip(LABELS,(ES if spanish else EN).split('|'),strict=True))
    text.update(lang=lang,canonical='https://cecalicante.es'+pre_route(lang),other=pre_route('en' if spanish else 'es'))
    rendered = {key:escape(value) for key,value in text.items()}
    prompt = 'Selecciona' if spanish else 'Choose'
    rendered['levels'] = choices(LEVELS, LEVELS if spanish else ['Beginner',*LEVELS[1:-1],'Not sure'],prompt)
    rendered['courses'] = choices(COURSES, COURSES if spanish else
        [f'Primary {n}' for n in range(1,7)]+[f'ESO {n}' for n in range(1,5)]+['Bachillerato 1','Bachillerato 2'],prompt)
    rendered['days'] = choices(DAYS,DAYS if spanish else 'Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(),prompt)
    rendered['times'] = time_choices(spanish, prompt)
    template = Path(__file__).with_name('inscripciones.html').read_text()
    content = re.sub(r'\{\{([a-z_]+)\}\}',lambda match:rendered[match[1]],template)
    header = re.sub(r'href="[^"]+" data-language="(es|en)"',lambda m:f'href="{pre_route(m[1])}" data-language="{m[1]}"',header)
    for name,value in [('HEADER',header),('FOOTER',footer),('CONTROLS',controls),('CHROME_ASSETS',assets)]:
        content = content.replace(f'<!-- CEC_{name} -->',value)
    return content
