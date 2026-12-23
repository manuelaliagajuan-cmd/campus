"""Translations of the existing CEC legal notices, not revised legal terms."""
from html import escape

LEGAL_SLUGS = ('aviso-legal', 'privacidad', 'cookies')

def legal_route(slug, lang):
    return '/' + slug if lang == 'es' else '/' + lang.lower() + '/' + slug + '/'

# headings and paragraphs are kept in the same order as the Spanish originals.
# The shared owner identity is included unchanged in every translation.
COPY = {
'es': (
('Aviso legal', 'En cumplimiento del artículo 10 de la Ley 34/2002, de 11 de julio, de Servicios de la Sociedad de la Información y Comercio Electrónico (LSSICE), a continuación se exponen los datos identificativos del titular del sitio web cecalicante.es.',
'Identidad del titular', ('Titular', 'NIF/CIF', 'Dirección', 'Teléfono', 'Correo electrónico'),
'Condiciones de uso', 'El acceso y uso de este sitio web atribuye la condición de Usuario, aceptando desde dicho acceso las presentes Condiciones de Uso. El Usuario se compromete a hacer un uso adecuado de los contenidos y servicios que Centro de Estudios Campoamor ofrece a través de su web y a no emplearlos para incurrir en actividades ilícitas o contrarias a la buena fe y al orden público.',
'Propiedad intelectual e industrial', 'El Centro de Estudios Campoamor por sí o como cesionario, es titular de todos los derechos de propiedad intelectual e industrial de su página web, así como de los elementos contenidos en la misma (imágenes, textos, logotipos, diseño). Todos los derechos reservados.'),
('Política de privacidad', 'En cumplimiento del Reglamento (UE) 2016/679 (RGPD) y la Ley Orgánica 3/2018 (LOPDGDD), te informamos de cómo tratamos tus datos personales en Centro de Estudios Campoamor.',
'Responsable del tratamiento', 'El responsable del tratamiento de los datos recabados en esta web es María Aliaga Juan, con NIF/CIF 48801584T y correo de contacto info@cecalicante.es.',
'Finalidad de los datos', 'Los datos personales (nombre, email y teléfono) recogidos a través del formulario de contacto serán utilizados exclusivamente para gestionar tu consulta, proporcionarte información sobre nuestros cursos de idiomas y contactar contigo para responder a tus dudas.',
'Envío del formulario', 'El formulario se envía por correo electrónico a info@cecalicante.es a través de nuestro proveedor de alojamiento, IONOS. Utilizamos los datos que nos facilitas para gestionar y responder tu consulta.',
'Uso de Google Analytics', 'Esta página web utiliza Google Analytics, un servicio de análisis web prestado por Google Ireland Limited. Google Analytics utiliza "cookies" para ayudarnos a analizar el uso que hacen los usuarios del sitio web. La información que genera la cookie acerca de tu uso del sitio web (incluyendo tu dirección IP de forma anonimizada) será directamente transmitida y archivada por Google en sus servidores. Utilizamos esta herramienta exclusivamente con fines estadísticos y para mejorar la experiencia de nuestros alumnos. La base legal para este tratamiento es tu consentimiento explícito, otorgado al aceptar nuestro banner de cookies. Puedes revocar este consentimiento en cualquier momento eliminando las cookies desde tu navegador.',
'Conservación y Derechos', 'Los datos se conservarán mientras se mantenga la relación comercial o durante los años necesarios para cumplir con las obligaciones legales. Como usuario, tienes derecho a acceder a tus datos, rectificarlos, solicitar su supresión, limitar su tratamiento y oponerte al mismo enviando un email a info@cecalicante.es.'),
('Política de cookies', 'Una cookie es un pequeño archivo de texto que se guarda en tu navegador cuando visitas casi cualquier página web. Su utilidad es que la web sea capaz de recordar tu visita cuando vuelvas a navegar por esa página.',
'Cookies que utilizamos en esta web', 'En el Centro de Estudios Campoamor hemos diseñado una web limpia y enfocada en la privacidad, por lo que no utilizamos cookies publicitarias invasivas. Sin embargo, utilizamos servicios de terceros que pueden instalar cookies técnicas o analíticas en tu navegador:',
'Utilizamos cookies analíticas de Google para medir de forma agregada las visitas a nuestra web, siempre y cuando hayas dado tu consentimiento previo en nuestro banner de inicio.',
'Utilizamos el widget de traducción de Google. Google puede instalar cookies para recordar el idioma que has seleccionado y garantizar el correcto funcionamiento del servicio de traducción.',
'El botón flotante enlaza con el servicio de WhatsApp, el cual puede instalar cookies técnicas de sesión en caso de que abras la aplicación en versión de escritorio (WhatsApp Web) a través de nuestro enlace.',
'¿Cómo gestionar o desactivar las cookies?', 'Puedes restringir, bloquear o borrar las cookies de este sitio web o cualquier otro utilizando tu navegador. En cada navegador la operativa es diferente, la función de “Ayuda” te mostrará cómo hacerlo:',
'Configuración > Privacidad y seguridad > Cookies y otros datos de sitios.', 'Preferencias > Privacidad.', 'Ajustes > Privacidad y Seguridad.')),
'en': (
('Legal notice', 'In accordance with Article 10 of Law 34/2002 of 11 July on Information Society Services and Electronic Commerce (LSSICE), the identifying details of the owner of the website cecalicante.es are set out below.',
'Owner’s identity', ('Owner', 'Tax identification number (NIF/CIF)', 'Address', 'Telephone', 'Email'),
'Terms of use', 'Accessing and using this website confers the status of User, who accepts these Terms of Use from the moment of access. The User undertakes to make appropriate use of the content and services offered by Centro de Estudios Campoamor through its website and not to use them for unlawful activities or activities contrary to good faith and public order.',
'Intellectual and industrial property', 'Centro de Estudios Campoamor, either in its own right or as an assignee, holds all intellectual and industrial property rights in its website and the elements it contains (images, texts, logos and design). All rights reserved.'),
('Privacy policy', 'In accordance with Regulation (EU) 2016/679 (GDPR) and Organic Law 3/2018 (LOPDGDD), we inform you how we process your personal data at Centro de Estudios Campoamor.',
'Data controller', 'The controller of the data collected on this website is María Aliaga Juan, with tax identification number (NIF/CIF) 48801584T and contact email info@cecalicante.es.',
'Purpose of data processing', 'Personal data (name, email and telephone number) collected through the contact form will be used exclusively to manage your enquiry, provide information about our language courses and contact you to answer your questions.',
'Form submission', 'The form is sent by email to info@cecalicante.es through our hosting provider, IONOS. We use the data you provide to manage and respond to your enquiry.',
'Use of Google Analytics', 'This website uses Google Analytics, a web analytics service provided by Google Ireland Limited. Google Analytics uses cookies to help us analyse how users use the website. Information generated by the cookie about your use of the website (including your IP address in anonymised form) will be transmitted directly to and stored by Google on its servers. We use this tool exclusively for statistical purposes and to improve our students’ experience. The legal basis for this processing is your explicit consent, given by accepting our cookie banner. You may withdraw this consent at any time by deleting cookies from your browser.',
'Retention and rights', 'Data will be retained for as long as the business relationship continues or for the number of years necessary to comply with legal obligations. As a user, you have the right to access and rectify your data, request its erasure, restrict its processing and object to processing by emailing info@cecalicante.es.'),
('Cookie policy', 'A cookie is a small text file stored in your browser when you visit almost any website. Its purpose is to allow the website to remember your visit when you browse it again.',
'Cookies used on this website', 'At Centro de Estudios Campoamor, we have designed a clean, privacy-focused website and therefore do not use intrusive advertising cookies. However, we use third-party services that may install technical or analytics cookies in your browser:',
'We use Google analytics cookies to measure visits to our website in aggregate, provided that you have given your prior consent through our initial banner.',
'We use Google’s translation widget. Google may install cookies to remember your selected language and ensure that the translation service functions correctly.',
'The floating button links to WhatsApp, which may install technical session cookies if you open the desktop version of the application (WhatsApp Web) through our link.',
'How can cookies be managed or disabled?', 'You can restrict, block or delete cookies from this website or any other using your browser. The procedure varies by browser; its Help function will show you how:',
'Settings > Privacy and security > Cookies and other site data.', 'Preferences > Privacy.', 'Settings > Privacy & Security.')),
'fr': (
('Mentions légales', 'Conformément à l’article 10 de la loi espagnole 34/2002 du 11 juillet relative aux services de la société de l’information et au commerce électronique (LSSICE), les données d’identification du titulaire du site cecalicante.es sont présentées ci-dessous.',
'Identité du titulaire', ('Titulaire', 'Numéro fiscal (NIF/CIF)', 'Adresse', 'Téléphone', 'E-mail'),
'Conditions d’utilisation', 'L’accès à ce site et son utilisation confèrent la qualité d’Utilisateur, qui accepte dès cet accès les présentes conditions d’utilisation. L’Utilisateur s’engage à utiliser correctement les contenus et services proposés par Centro de Estudios Campoamor sur son site et à ne pas les employer à des fins illicites ou contraires à la bonne foi et à l’ordre public.',
'Propriété intellectuelle et industrielle', 'Centro de Estudios Campoamor, en son nom propre ou en tant que cessionnaire, est titulaire de tous les droits de propriété intellectuelle et industrielle relatifs à son site et aux éléments qu’il contient (images, textes, logos, design). Tous droits réservés.'),
('Politique de confidentialité', 'Conformément au règlement (UE) 2016/679 (RGPD) et à la loi organique espagnole 3/2018 (LOPDGDD), nous vous informons de la manière dont Centro de Estudios Campoamor traite vos données personnelles.',
'Responsable du traitement', 'Le responsable du traitement des données recueillies sur ce site est María Aliaga Juan, numéro fiscal (NIF/CIF) 48801584T, e-mail de contact : info@cecalicante.es.',
'Finalité du traitement', 'Les données personnelles (nom, e-mail et téléphone) recueillies via le formulaire de contact sont utilisées exclusivement pour traiter votre demande, vous fournir des informations sur nos cours de langues et vous contacter afin de répondre à vos questions.',
'Envoi du formulaire', 'Le formulaire est envoyé par e-mail à info@cecalicante.es via notre hébergeur IONOS. Nous utilisons les données que vous nous fournissez pour traiter votre demande et y répondre.',
'Utilisation de Google Analytics', 'Ce site utilise Google Analytics, un service d’analyse web fourni par Google Ireland Limited. Google Analytics utilise des cookies pour nous aider à analyser l’utilisation du site par les visiteurs. Les informations générées par le cookie concernant votre utilisation du site (y compris votre adresse IP sous forme anonymisée) sont directement transmises à Google et conservées sur ses serveurs. Nous utilisons cet outil exclusivement à des fins statistiques et pour améliorer l’expérience de nos élèves. La base juridique de ce traitement est votre consentement explicite, donné en acceptant notre bannière de cookies. Vous pouvez retirer ce consentement à tout moment en supprimant les cookies de votre navigateur.',
'Conservation et droits', 'Les données sont conservées pendant la durée de la relation commerciale ou pendant les années nécessaires au respect des obligations légales. En tant qu’utilisateur, vous avez le droit d’accéder à vos données, de les rectifier, de demander leur effacement, de limiter leur traitement et de vous y opposer en envoyant un e-mail à info@cecalicante.es.'),
('Politique de cookies', 'Un cookie est un petit fichier texte enregistré dans votre navigateur lorsque vous visitez presque n’importe quel site web. Il permet au site de se souvenir de votre visite lorsque vous y revenez.',
'Cookies utilisés sur ce site', 'Centro de Estudios Campoamor a conçu un site simple et axé sur la confidentialité : nous n’utilisons donc pas de cookies publicitaires intrusifs. Nous utilisons toutefois des services tiers susceptibles d’installer des cookies techniques ou analytiques dans votre navigateur :',
'Nous utilisons les cookies analytiques de Google pour mesurer les visites du site de manière agrégée, à condition que vous ayez donné votre consentement préalable via notre bannière d’accueil.',
'Nous utilisons le widget de traduction de Google. Google peut installer des cookies pour mémoriser la langue sélectionnée et assurer le bon fonctionnement du service de traduction.',
'Le bouton flottant renvoie au service WhatsApp, qui peut installer des cookies techniques de session si vous ouvrez la version pour ordinateur de l’application (WhatsApp Web) depuis notre lien.',
'Comment gérer ou désactiver les cookies ?', 'Vous pouvez restreindre, bloquer ou supprimer les cookies de ce site ou de tout autre site à l’aide de votre navigateur. La procédure varie selon le navigateur ; sa fonction d’aide vous indique comment procéder :',
'Paramètres > Confidentialité et sécurité > Cookies et autres données des sites.', 'Préférences > Confidentialité.', 'Paramètres > Vie privée et sécurité.')),
'ru': (
('Правовая информация', 'В соответствии со статьёй 10 испанского Закона 34/2002 от 11 июля об услугах информационного общества и электронной коммерции (LSSICE) ниже приводятся идентификационные данные владельца сайта cecalicante.es.',
'Сведения о владельце', ('Владелец', 'Налоговый номер (NIF/CIF)', 'Адрес', 'Телефон', 'Электронная почта'),
'Условия использования', 'При доступе к данному сайту и его использовании лицо приобретает статус Пользователя и с момента доступа принимает настоящие условия использования. Пользователь обязуется надлежащим образом использовать материалы и услуги, предоставляемые Centro de Estudios Campoamor через сайт, и не использовать их для незаконной деятельности или действий, противоречащих добросовестности и общественному порядку.',
'Интеллектуальная и промышленная собственность', 'Centro de Estudios Campoamor самостоятельно или в качестве правопреемника обладает всеми правами интеллектуальной и промышленной собственности на свой сайт и содержащиеся на нём элементы (изображения, тексты, логотипы, дизайн). Все права защищены.'),
('Политика конфиденциальности', 'В соответствии с Регламентом (ЕС) 2016/679 (GDPR) и испанским Органическим законом 3/2018 (LOPDGDD) информируем вас о том, как Centro de Estudios Campoamor обрабатывает ваши персональные данные.',
'Ответственный за обработку данных', 'Ответственным за обработку данных, собранных на данном сайте, является María Aliaga Juan, налоговый номер (NIF/CIF) 48801584T, контактная электронная почта info@cecalicante.es.',
'Цели обработки данных', 'Персональные данные (имя, электронная почта и телефон), полученные через контактную форму, используются исключительно для обработки вашего запроса, предоставления информации о наших языковых курсах и связи с вами для ответов на ваши вопросы.',
'Отправка формы', 'Форма отправляется по электронной почте на info@cecalicante.es через нашего поставщика услуг хостинга IONOS. Мы используем предоставленные вами данные для обработки запроса и ответа на него.',
'Использование Google Analytics', 'На сайте используется Google Analytics — сервис веб-аналитики компании Google Ireland Limited. Google Analytics использует файлы cookie, чтобы помочь нам анализировать использование сайта посетителями. Информация, созданная cookie об использовании вами сайта (включая ваш IP-адрес в анонимизированном виде), непосредственно передаётся Google и хранится на её серверах. Мы используем этот инструмент исключительно для статистики и улучшения опыта наших учащихся. Правовым основанием обработки является ваше явное согласие, данное при принятии баннера cookie. Вы можете в любое время отозвать согласие, удалив cookie в своём браузере.',
'Хранение данных и права', 'Данные хранятся в течение срока деловых отношений или количества лет, необходимого для исполнения законных обязанностей. Как пользователь вы вправе получить доступ к данным, исправить их, запросить удаление, ограничить обработку или возразить против неё, написав на info@cecalicante.es.'),
('Политика использования cookie', 'Cookie — небольшой текстовый файл, сохраняемый в браузере при посещении практически любого сайта. Он позволяет сайту запомнить ваш визит при следующем посещении.',
'Cookie, используемые на сайте', 'В Centro de Estudios Campoamor мы создали простой сайт с особым вниманием к конфиденциальности, поэтому не используем навязчивые рекламные cookie. Однако мы пользуемся сторонними сервисами, которые могут устанавливать технические или аналитические cookie в вашем браузере:',
'Мы используем аналитические cookie Google для агрегированной оценки посещений сайта при условии, что вы предварительно дали согласие в приветственном баннере.',
'Мы используем виджет перевода Google. Google может устанавливать cookie для запоминания выбранного языка и правильной работы сервиса перевода.',
'Плавающая кнопка ведёт в WhatsApp, который может устанавливать технические cookie сеанса, если вы открываете настольную версию приложения (WhatsApp Web) по нашей ссылке.',
'Как управлять cookie или отключать их?', 'Вы можете ограничить, заблокировать или удалить cookie этого или любого другого сайта с помощью браузера. Действия различаются в разных браузерах; раздел «Справка» подскажет, как это сделать:',
'Настройки > Конфиденциальность и безопасность > Cookie и другие данные сайтов.', 'Настройки > Конфиденциальность.', 'Настройки > Приватность и защита.')),
'uk': (
('Правова інформація', 'Відповідно до статті 10 іспанського Закону 34/2002 від 11 липня про послуги інформаційного суспільства та електронну комерцію (LSSICE) нижче наведено ідентифікаційні дані власника сайту cecalicante.es.',
'Дані власника', ('Власник', 'Податковий номер (NIF/CIF)', 'Адреса', 'Телефон', 'Електронна пошта'),
'Умови використання', 'Доступ до цього сайту та його використання надають особі статус Користувача, який з моменту доступу приймає ці умови використання. Користувач зобов’язується належно використовувати матеріали й послуги, запропоновані Centro de Estudios Campoamor на сайті, та не використовувати їх для незаконної діяльності або дій, що суперечать добросовісності й громадському порядку.',
'Інтелектуальна та промислова власність', 'Centro de Estudios Campoamor самостійно або як правонаступник володіє всіма правами інтелектуальної та промислової власності на свій сайт і його складові (зображення, тексти, логотипи, дизайн). Усі права захищені.'),
('Політика конфіденційності', 'Відповідно до Регламенту (ЄС) 2016/679 (GDPR) та іспанського Органічного закону 3/2018 (LOPDGDD) повідомляємо, як Centro de Estudios Campoamor обробляє ваші персональні дані.',
'Відповідальний за обробку даних', 'Відповідальною за обробку даних, зібраних на цьому сайті, є María Aliaga Juan, податковий номер (NIF/CIF) 48801584T, контактна електронна пошта info@cecalicante.es.',
'Мета обробки даних', 'Персональні дані (ім’я, електронна пошта й телефон), зібрані через контактну форму, використовуються виключно для опрацювання вашого запиту, надання інформації про наші мовні курси та зв’язку з вами для відповідей на ваші запитання.',
'Надсилання форми', 'Форма надсилається електронною поштою на info@cecalicante.es через нашого постачальника хостингу IONOS. Ми використовуємо надані вами дані для опрацювання запиту й відповіді на нього.',
'Використання Google Analytics', 'Сайт використовує Google Analytics — сервіс вебаналітики від Google Ireland Limited. Google Analytics використовує файли cookie, щоб допомогти нам аналізувати використання сайту відвідувачами. Інформація, створена cookie про використання вами сайту (включно з вашою IP-адресою в анонімізованому вигляді), безпосередньо передається Google і зберігається на її серверах. Ми використовуємо цей інструмент виключно для статистичних цілей і покращення досвіду наших учнів. Правовою підставою обробки є ваша явна згода, надана шляхом прийняття банера cookie. Ви можете в будь-який час відкликати згоду, видаливши cookie у своєму браузері.',
'Зберігання даних і права', 'Дані зберігатимуться протягом ділових відносин або кількості років, необхідної для виконання законних обов’язків. Як користувач, ви маєте право на доступ до даних, їх виправлення, видалення, обмеження обробки й заперечення проти неї, надіславши електронний лист на info@cecalicante.es.'),
('Політика використання cookie', 'Cookie — невеликий текстовий файл, який зберігається в браузері під час відвідування майже будь-якого сайту. Він дозволяє сайту пам’ятати ваш візит, коли ви повертаєтесь.',
'Cookie, які використовуються на сайті', 'Centro de Estudios Campoamor створив простий сайт з акцентом на конфіденційність, тому ми не використовуємо нав’язливі рекламні cookie. Проте ми користуємося сторонніми сервісами, які можуть встановлювати технічні або аналітичні cookie у вашому браузері:',
'Ми використовуємо аналітичні cookie Google для узагальненого вимірювання відвідувань сайту за умови вашої попередньої згоди через початковий банер.',
'Ми використовуємо віджет перекладу Google. Google може встановлювати cookie для запам’ятовування обраної мови та забезпечення належної роботи сервісу перекладу.',
'Плавуча кнопка веде до WhatsApp, який може встановлювати технічні cookie сеансу, якщо ви відкриваєте настільну версію застосунку (WhatsApp Web) за нашим посиланням.',
'Як керувати cookie або вимикати їх?', 'Ви можете обмежувати, блокувати або видаляти cookie цього чи будь-якого іншого сайту за допомогою браузера. Дії відрізняються залежно від браузера; функція «Довідка» покаже, як це зробити:',
'Налаштування > Конфіденційність і безпека > Cookie та інші дані сайтів.', 'Налаштування > Конфіденційність.', 'Налаштування > Приватність і захист.')),
'ar': (
('الإشعار القانوني', 'عملاً بالمادة 10 من القانون الإسباني رقم 34/2002 المؤرخ في 11 يوليو بشأن خدمات مجتمع المعلومات والتجارة الإلكترونية (LSSICE)، نعرض فيما يلي بيانات التعريف بمالك الموقع cecalicante.es.',
'هوية المالك', ('المالك', 'الرقم الضريبي (NIF/CIF)', 'العنوان', 'الهاتف', 'البريد الإلكتروني'),
'شروط الاستخدام', 'يمنح الدخول إلى هذا الموقع واستخدامه صفة المستخدم، الذي يقبل شروط الاستخدام هذه منذ لحظة الدخول. ويتعهد المستخدم باستخدام المحتوى والخدمات التي يقدمها Centro de Estudios Campoamor عبر موقعه استخداماً مناسباً، وعدم استخدامها في أنشطة غير مشروعة أو مخالفة لحسن النية والنظام العام.',
'الملكية الفكرية والصناعية', 'يمتلك Centro de Estudios Campoamor، بصفته الأصلية أو بصفته متنازلاً له، جميع حقوق الملكية الفكرية والصناعية المتعلقة بموقعه وعناصره (الصور والنصوص والشعارات والتصميم). جميع الحقوق محفوظة.'),
('سياسة الخصوصية', 'عملاً باللائحة (الاتحاد الأوروبي) 2016/679 بشأن حماية البيانات (GDPR) والقانون الأساسي الإسباني 3/2018 (LOPDGDD)، نطلعكم على كيفية معالجة بياناتكم الشخصية في Centro de Estudios Campoamor.',
'المسؤول عن معالجة البيانات', 'المسؤولة عن معالجة البيانات التي يتم جمعها عبر هذا الموقع هي María Aliaga Juan، الرقم الضريبي (NIF/CIF) 48801584T، والبريد الإلكتروني للتواصل info@cecalicante.es.',
'الغرض من معالجة البيانات', 'تُستخدم البيانات الشخصية (الاسم والبريد الإلكتروني والهاتف) التي يتم جمعها عبر نموذج الاتصال حصراً لمعالجة استفساركم، وتزويدكم بمعلومات عن دورات اللغات لدينا، والتواصل معكم للإجابة عن أسئلتكم.',
'إرسال النموذج', 'يُرسل النموذج بالبريد الإلكتروني إلى info@cecalicante.es عبر مزود الاستضافة IONOS. نستخدم البيانات التي تقدمونها لمعالجة استفساركم والرد عليه.',
'استخدام Google Analytics', 'يستخدم هذا الموقع Google Analytics، وهي خدمة لتحليل الويب تقدمها Google Ireland Limited. تستخدم الخدمة ملفات تعريف الارتباط لمساعدتنا على تحليل كيفية استخدام الزوار للموقع. تُنقل المعلومات التي ينشئها ملف تعريف الارتباط بشأن استخدامكم للموقع (بما في ذلك عنوان IP بعد إخفاء هويته) مباشرة إلى Google وتُحفظ على خوادمها. نستخدم هذه الأداة حصراً للأغراض الإحصائية ولتحسين تجربة طلابنا. والأساس القانوني لهذه المعالجة هو موافقتكم الصريحة المقدمة عند قبول لافتة ملفات تعريف الارتباط. يمكنكم سحب هذه الموافقة في أي وقت بحذف ملفات تعريف الارتباط من متصفحكم.',
'الاحتفاظ بالبيانات والحقوق', 'يتم الاحتفاظ بالبيانات ما دامت العلاقة التجارية قائمة أو لعدد السنوات اللازمة للوفاء بالالتزامات القانونية. وبصفتكم مستخدمين، يحق لكم الوصول إلى بياناتكم وتصحيحها وطلب حذفها وتقييد معالجتها والاعتراض عليها بإرسال بريد إلكتروني إلى info@cecalicante.es.'),
('سياسة ملفات تعريف الارتباط', 'ملف تعريف الارتباط هو ملف نصي صغير يُحفظ في متصفحكم عند زيارة أي موقع إلكتروني تقريباً. وتتمثل فائدته في تمكين الموقع من تذكر زيارتكم عند العودة إليه.',
'ملفات تعريف الارتباط المستخدمة في هذا الموقع', 'صممنا في Centro de Estudios Campoamor موقعاً بسيطاً يركز على الخصوصية، ولذلك لا نستخدم ملفات تعريف ارتباط إعلانية متطفلة. ولكننا نستخدم خدمات تابعة لجهات خارجية قد تثبت ملفات تعريف ارتباط تقنية أو تحليلية في متصفحكم:',
'نستخدم ملفات تعريف الارتباط التحليلية من Google لقياس زيارات موقعنا بصورة مجمعة، شريطة أن تكونوا قد قدمتم موافقتكم المسبقة عبر لافتة البداية.',
'نستخدم أداة الترجمة من Google. وقد تثبت Google ملفات تعريف ارتباط لتذكر اللغة التي اخترتموها وضمان عمل خدمة الترجمة بشكل صحيح.',
'يرتبط الزر العائم بخدمة WhatsApp، التي قد تثبت ملفات تعريف ارتباط تقنية للجلسة إذا فتحتم نسخة سطح المكتب من التطبيق (WhatsApp Web) عبر رابطنا.',
'كيف يمكن إدارة ملفات تعريف الارتباط أو تعطيلها؟', 'يمكنكم تقييد ملفات تعريف الارتباط أو حظرها أو حذفها من هذا الموقع أو أي موقع آخر باستخدام المتصفح. تختلف الإجراءات حسب المتصفح؛ وستوضح لكم وظيفة المساعدة طريقة القيام بذلك:',
'الإعدادات > الخصوصية والأمان > ملفات تعريف الارتباط وبيانات المواقع الأخرى.', 'التفضيلات > الخصوصية.', 'الإعدادات > الخصوصية والأمان.')),
'hi': (
('कानूनी सूचना', 'सूचना समाज सेवाओं और इलेक्ट्रॉनिक वाणिज्य संबंधी स्पेनिश कानून 34/2002, दिनांक 11 जुलाई, की धारा 10 (LSSICE) के अनुसार वेबसाइट cecalicante.es के स्वामी की पहचान संबंधी जानकारी नीचे दी गई है।',
'स्वामी की पहचान', ('स्वामी', 'कर पहचान संख्या (NIF/CIF)', 'पता', 'टेलीफ़ोन', 'ईमेल'),
'उपयोग की शर्तें', 'इस वेबसाइट तक पहुँचने और इसका उपयोग करने वाला व्यक्ति उपयोगकर्ता का दर्जा प्राप्त करता है और पहुँचते ही इन उपयोग की शर्तों को स्वीकार करता है। उपयोगकर्ता Centro de Estudios Campoamor द्वारा वेबसाइट के माध्यम से प्रदान की गई सामग्री और सेवाओं का उचित उपयोग करने तथा उनका उपयोग गैरकानूनी गतिविधियों या सद्भावना और सार्वजनिक व्यवस्था के विरुद्ध गतिविधियों के लिए न करने का वचन देता है।',
'बौद्धिक एवं औद्योगिक संपदा', 'Centro de Estudios Campoamor स्वयं या अधिकार प्राप्तकर्ता के रूप में अपनी वेबसाइट और उसमें मौजूद तत्वों (चित्र, पाठ, लोगो, डिज़ाइन) के सभी बौद्धिक और औद्योगिक संपदा अधिकारों का स्वामी है। सर्वाधिकार सुरक्षित हैं।'),
('गोपनीयता नीति', 'विनियमन (EU) 2016/679 (GDPR) और स्पेनिश जैविक कानून 3/2018 (LOPDGDD) के अनुसार हम आपको बताते हैं कि Centro de Estudios Campoamor आपके व्यक्तिगत डेटा को कैसे संसाधित करता है।',
'डेटा नियंत्रक', 'इस वेबसाइट पर एकत्र किए गए डेटा के प्रसंस्करण की ज़िम्मेदार María Aliaga Juan हैं, जिनकी कर पहचान संख्या (NIF/CIF) 48801584T और संपर्क ईमेल info@cecalicante.es है।',
'डेटा का उद्देश्य', 'संपर्क फ़ॉर्म के माध्यम से एकत्र व्यक्तिगत डेटा (नाम, ईमेल और फ़ोन) का उपयोग केवल आपके अनुरोध का प्रबंधन करने, हमारे भाषा पाठ्यक्रमों के बारे में जानकारी देने और आपके प्रश्नों के उत्तर हेतु आपसे संपर्क करने के लिए किया जाएगा।',
'फ़ॉर्म भेजना', 'फ़ॉर्म हमारे होस्टिंग प्रदाता IONOS के माध्यम से ईमेल द्वारा info@cecalicante.es पर भेजा जाता है। हम आपके द्वारा उपलब्ध कराए गए डेटा का उपयोग आपके अनुरोध का प्रबंधन करने और उसका उत्तर देने के लिए करते हैं।',
'Google Analytics का उपयोग', 'इस वेबसाइट पर Google Ireland Limited द्वारा प्रदान की जाने वाली वेब विश्लेषण सेवा Google Analytics का उपयोग किया जाता है। Google Analytics उपयोगकर्ताओं द्वारा वेबसाइट के उपयोग का विश्लेषण करने में हमारी सहायता के लिए कुकीज़ का उपयोग करता है। वेबसाइट के आपके उपयोग के बारे में कुकी द्वारा उत्पन्न जानकारी (जिसमें आपका IP पता अनाम रूप में शामिल है) सीधे Google को भेजी जाती है और उसके सर्वर पर संग्रहीत होती है। हम इस उपकरण का उपयोग केवल सांख्यिकीय उद्देश्यों और अपने विद्यार्थियों के अनुभव में सुधार करने के लिए करते हैं। इस प्रसंस्करण का कानूनी आधार आपकी स्पष्ट सहमति है, जो हमारे कुकी बैनर को स्वीकार करने पर दी जाती है। आप अपने ब्राउज़र से कुकीज़ हटाकर किसी भी समय यह सहमति वापस ले सकते हैं।',
'डेटा का संरक्षण और अधिकार', 'डेटा तब तक रखा जाएगा जब तक व्यावसायिक संबंध बना रहता है या कानूनी दायित्वों को पूरा करने के लिए जितने वर्षों की आवश्यकता होती है। उपयोगकर्ता के रूप में आप info@cecalicante.es पर ईमेल भेजकर अपने डेटा तक पहुँचने, उसे ठीक कराने, हटाने का अनुरोध करने, उसके प्रसंस्करण को सीमित करने और उसका विरोध करने का अधिकार रखते हैं।'),
('कुकी नीति', 'कुकी एक छोटी टेक्स्ट फ़ाइल है जो लगभग किसी भी वेबसाइट पर जाने पर आपके ब्राउज़र में संग्रहीत होती है। इसका उद्देश्य वेबसाइट को आपकी पिछली यात्रा याद रखने में सक्षम बनाना है।',
'इस वेबसाइट पर इस्तेमाल होने वाली कुकीज़', 'Centro de Estudios Campoamor में हमने एक सरल और गोपनीयता-केंद्रित वेबसाइट बनाई है, इसलिए हम दखल देने वाली विज्ञापन कुकीज़ का उपयोग नहीं करते। हालांकि हम तृतीय-पक्ष सेवाओं का उपयोग करते हैं जो आपके ब्राउज़र में तकनीकी या विश्लेषणात्मक कुकीज़ स्थापित कर सकती हैं:',
'हम Google की विश्लेषणात्मक कुकीज़ का उपयोग वेबसाइट की यात्राओं को समग्र रूप से मापने के लिए करते हैं, बशर्ते आपने हमारे आरंभिक बैनर पर पहले से सहमति दी हो।',
'हम Google के अनुवाद विजेट का उपयोग करते हैं। Google आपके द्वारा चुनी गई भाषा याद रखने और अनुवाद सेवा का सही संचालन सुनिश्चित करने के लिए कुकीज़ स्थापित कर सकता है।',
'फ़्लोटिंग बटन WhatsApp सेवा से जोड़ता है, जो हमारे लिंक से ऐप का डेस्कटॉप संस्करण (WhatsApp Web) खोलने पर तकनीकी सत्र कुकीज़ स्थापित कर सकती है।',
'कुकीज़ को कैसे प्रबंधित या अक्षम करें?', 'आप अपने ब्राउज़र का उपयोग करके इस या किसी अन्य वेबसाइट की कुकीज़ को सीमित, ब्लॉक या हटा सकते हैं। हर ब्राउज़र में प्रक्रिया अलग होती है; उसका सहायता फ़ंक्शन बताएगा कि कैसे करें:',
'सेटिंग्स > गोपनीयता और सुरक्षा > कुकीज़ और अन्य साइट डेटा।', 'प्राथमिकताएँ > गोपनीयता।', 'सेटिंग्स > गोपनीयता और सुरक्षा।')),
'zh-CN': (
('法律声明', '根据西班牙2002年7月11日第34/2002号《信息社会服务和电子商务法》（LSSICE）第10条，现公布网站 cecalicante.es 所有者的身份信息如下。',
'所有者信息', ('所有者', '税务识别号（NIF/CIF）', '地址', '电话', '电子邮箱'),
'使用条款', '访问和使用本网站即取得用户身份，并自访问之时起接受本使用条款。用户承诺适当使用 Centro de Estudios Campoamor 通过网站提供的内容和服务，不将其用于非法活动或违反诚信和公共秩序的活动。',
'知识产权和工业产权', 'Centro de Estudios Campoamor 作为原始权利人或受让人，拥有其网站及其中所含元素（图像、文字、标志和设计）的全部知识产权及工业产权。保留所有权利。'),
('隐私政策', '根据欧盟第2016/679号条例（GDPR）和西班牙第3/2018号组织法（LOPDGDD），我们向您说明 Centro de Estudios Campoamor 如何处理您的个人数据。',
'数据控制者', '本网站所收集数据的处理责任人为 María Aliaga Juan，税务识别号（NIF/CIF）为 48801584T，联系邮箱为 info@cecalicante.es。',
'数据处理目的', '通过联系表单收集的个人数据（姓名、电子邮箱和电话）仅用于处理您的咨询、向您提供语言课程信息以及与您联系以回答您的问题。',
'表单提交', '表单通过我们的托管服务商 IONOS 以电子邮件方式发送至 info@cecalicante.es。我们使用您提供的数据处理并回复您的咨询。',
'Google Analytics 的使用', '本网站使用由 Google Ireland Limited 提供的网络分析服务 Google Analytics。该服务使用 Cookie 帮助我们分析用户如何使用网站。Cookie 生成的有关您使用网站的信息（包括经匿名化处理的 IP 地址）将直接传输给 Google 并存储在其服务器上。我们仅将此工具用于统计目的及改善学员体验。处理的法律依据是您接受 Cookie 横幅时给予的明确同意。您可以随时通过删除浏览器中的 Cookie 撤回同意。',
'数据保留和权利', '数据将在业务关系持续期间保留，或在履行法律义务所需的年限内保留。作为用户，您有权访问和更正个人数据、要求删除数据、限制或反对数据处理，您可发送电子邮件至 info@cecalicante.es 行使这些权利。'),
('Cookie 政策', 'Cookie 是您访问几乎任何网站时保存在浏览器中的小型文本文件。它用于让网站在您再次浏览时记住您的访问。',
'本网站使用的 Cookie', 'Centro de Estudios Campoamor 设计了一个简洁、注重隐私的网站，因此不使用侵扰性广告 Cookie。不过，我们使用的第三方服务可能会在您的浏览器中安装技术或分析类 Cookie：',
'在您通过初始横幅事先给予同意的前提下，我们使用 Google 的分析类 Cookie，以汇总方式衡量网站访问量。',
'我们使用 Google 翻译小组件。Google 可能安装 Cookie，以记住您选择的语言并确保翻译服务正常运行。',
'悬浮按钮链接至 WhatsApp 服务。如果您通过我们的链接打开桌面版应用（WhatsApp Web），该服务可能安装技术性会话 Cookie。',
'如何管理或禁用 Cookie？', '您可以通过浏览器限制、阻止或删除本网站或其他网站的 Cookie。各浏览器的操作方式有所不同，浏览器的帮助功能将向您说明具体方法：',
'设置 > 隐私和安全 > Cookie 及其他网站数据。', '偏好设置 > 隐私。', '设置 > 隐私与安全。')),
}

OWNER_VALUES = ('María Aliaga Juan', '48801584T', 'Calle Teniente Llorca, 4, 03009 Alicante, España.', '966 22 15 16', 'info@cecalicante.es')

def render_legal(slug, lang, header, footer, controls, assets, domain, languages):
    idx = LEGAL_SLUGS.index(slug)
    c = COPY[lang][idx]
    title, intro = c[:2]
    def section(n, heading, content):
        return f'<section><h2>{n}. {escape(heading)}</h2>{content}</section>'
    def paragraph(value):
        return f'<p>{escape(value)}</p>'
    def labeled_list(labels, values):
        return '<ul>' + ''.join(f'<li><strong>{escape(key)}:</strong> <bdi>{escape(value)}</bdi></li>' for key, value in zip(labels, values, strict=True)) + '</ul>'
    if idx == 0:
        body = section(1, c[2], labeled_list(c[3], OWNER_VALUES)) + section(2, c[4], paragraph(c[5])) + section(3, c[6], paragraph(c[7]))
    elif idx == 1:
        body = ''.join(section(i+1, c[2+i*2], paragraph(c[3+i*2])) for i in range(5))
    else:
        body = section(1, c[2], paragraph(c[3])+labeled_list(('Google Analytics','Google Translate','WhatsApp'), c[4:7])) + section(2, c[7], paragraph(c[8])+labeled_list(('Google Chrome','Safari','Firefox'),c[9:12]))
    # Keep foreign-language legal links usable even before the shared routing script runs.
    for target in LEGAL_SLUGS:
        footer=footer.replace(f'href="/{target}"',f'href="{legal_route(target,lang)}"')
        controls=controls.replace(f'href="/{target}"',f'href="{legal_route(target,lang)}"')
    alternates = '\n'.join(f'<link rel="alternate" hreflang="{locale}" href="{domain+legal_route(slug, "es" if locale=="x-default" else locale)}">' for locale in (*languages,'x-default'))
    return f'''<!doctype html>
<html lang="{lang}" dir="{languages[lang][2]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | CEC Alicante</title>
<meta name="description" content="{escape(title)} · Centro de Estudios Campoamor">
<link rel="canonical" href="{domain+legal_route(slug,lang)}">
{alternates}
<link rel="icon" href="/cec-assets/favicon.png">
{assets}
<style>
.cec-legal-document{{width:100%;max-width:980px;margin-inline:auto;padding-block:clamp(42px,6vw,88px);overflow-wrap:anywhere;line-height:1.75}}
.cec-legal-document h1{{max-width:none;font-size:clamp(2rem,4vw,3rem);margin-bottom:1.4rem;line-height:1.16}}
.cec-legal-document section{{margin-top:2rem}}
.cec-legal-document h2{{font-size:clamp(1.2rem,2vw,1.55rem);line-height:1.3;letter-spacing:-.02em;margin-bottom:.65rem}}
.cec-legal-document p,.cec-legal-document li{{color:#222;line-height:1.75}}
.cec-legal-document ul{{padding-inline-start:1.3rem;margin-block:.6rem 0}}
.cec-legal-document li+li{{margin-top:.5rem}}
</style></head>
<body id="top">{header}<main id="main" class="wrap cec-legal-document"><h1>{escape(title)}</h1>{paragraph(intro)}{body}</main>{footer}{controls}</body></html>'''
