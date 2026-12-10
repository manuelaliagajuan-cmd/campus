"""Language metadata shared by the public HTML generator and checks."""

LANGUAGES = {
    'es': ('Español', 'es_ES', 'ltr'),
    'en': ('English', 'en_GB', 'ltr'),
    'ru': ('Русский', 'ru_RU', 'ltr'),
    'fr': ('Français', 'fr_FR', 'ltr'),
    'ar': ('العربية', 'ar_AR', 'rtl'),
    'hi': ('हिन्दी', 'hi_IN', 'ltr'),
    'uk': ('Українська', 'uk_UA', 'ltr'),
    'zh-CN': ('简体中文', 'zh_CN', 'ltr'),
}


def route(lang):
    return '/' if lang == 'es' else f'/{lang.lower()}/'
