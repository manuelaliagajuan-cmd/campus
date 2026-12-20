<?php
declare(strict_types=1);

const CEC_LOCALES = ['es','en','fr','ru','ar','hi','uk','zh-cn'];
const CEC_PAGES = ['idiomas','ingles','refuerzo-academico','alquiler-de-aulas','sobre-nosotros','contacto','inscripciones'];
const CEC_ALIASES = [
    'espanol'=>'idiomas','spanish'=>'idiomas','idioma'=>'idiomas','clases-de-espanol'=>'idiomas',
    'english'=>'ingles','refuerzo-escolar'=>'refuerzo-academico','refuerzo'=>'refuerzo-academico',
    'alquiler-aulas'=>'alquiler-de-aulas','alquiler-de-aula'=>'alquiler-de-aulas',
    'sobre-cec'=>'sobre-nosotros','quienes-somos'=>'sobre-nosotros','nosotros'=>'sobre-nosotros',
    'preinscripcion'=>'inscripciones','preinscripciones'=>'inscripciones','inscripcion'=>'inscripciones',
    'contact'=>'contacto'
];

function cec_destination(string $page, string $locale): string {
    $prefix = $locale === 'es' ? '' : '/' . $locale;
    if ($page === 'home') return $prefix . '/';
    if ($page === 'inscripciones') return '/inscripciones/' . ($locale === 'es' ? '' : $locale . '/');
    return $prefix . '/' . $page . '/';
}

function cec_normalize(string $value): string {
    $value = strtr($value, ['á'=>'a','é'=>'e','í'=>'i','ó'=>'o','ú'=>'u','ü'=>'u','ñ'=>'n',
        'Á'=>'a','É'=>'e','Í'=>'i','Ó'=>'o','Ú'=>'u','Ü'=>'u','Ñ'=>'n']);
    return strtolower(str_replace(['_', ' '], '-', $value));
}

// Adjacent transpositions count as one typo.
function cec_distance(string $a, string $b): int {
    $d = levenshtein($a, $b);
    if ($d === 2 && strlen($a) === strlen($b)) {
        for ($i=0; $i<strlen($a)-1; $i++) {
            if (substr($a,0,$i).$a[$i+1].$a[$i].substr($a,$i+2) === $b) return 1;
        }
    }
    return $d;
}

function cec_resolve(string $uri): array {
    $path = parse_url($uri, PHP_URL_PATH);
    $locale = 'es'; $explicit = false; $target = null;
    if (!is_string($path) || strlen($path)>220 || !str_starts_with($path,'/') ||
        str_contains($path,'//') || preg_match('/%2f|%5c/i',$path)) return [$locale,$explicit,$target];
    $parts = explode('/', trim(rawurldecode($path), '/'));
    if (in_array(strtolower($parts[0]),CEC_LOCALES,true)) {
        $locale = strtolower(array_shift($parts)); $explicit = true;
    }
    // Localized registration URLs use a suffix, rather than a prefix.
    if (!$explicit && count($parts)===2 && in_array(strtolower($parts[1]),CEC_LOCALES,true)) {
        $locale = strtolower(array_pop($parts)); $explicit = true;
        if (cec_normalize($parts[0]) !== 'inscripciones' && !in_array(cec_normalize($parts[0]),['preinscripcion','preinscripciones','inscripcion'],true)) return [$locale,$explicit,null];
    }
    if (count($parts)!==1 || !preg_match('/^[a-zA-ZáéíóúüñÁÉÍÓÚÜÑ0-9 _-]{4,45}$/u',$parts[0])) return [$locale,$explicit,null];
    $raw = $parts[0]; $slug = cec_normalize($raw);
    if (isset(CEC_ALIASES[$slug])) $page = CEC_ALIASES[$slug];
    elseif (in_array($slug,CEC_PAGES,true)) $page = $slug;
    else {
        $scores = [];
        foreach (array_merge(array_combine(CEC_PAGES,CEC_PAGES),CEC_ALIASES) as $candidate=>$page) {
            $distance = cec_distance($slug,$candidate);
            $scores[$page] = min($scores[$page] ?? PHP_INT_MAX,$distance);
        }
        asort($scores);
        $distances = array_values($scores);
        $max = strlen($slug)>=9 ? 2 : 1;
        if ($distances[0]>$max || $distances[1]-$distances[0]<2) return [$locale,$explicit,null];
        $page = array_key_first($scores);
    }
    $target = cec_destination($page,$locale);
    // Never redirect an unavailable canonical page back to itself.
    if ($target === $path || rtrim($target,'/') === rtrim($path,'/')) $target = null;
    return [$locale,$explicit,$target];
}

if (defined('CEC_404_TEST')) return;

$uri = $_SERVER['REDIRECT_URL'] ?? $_SERVER['REQUEST_URI'] ?? '/404.php';
[$locale,$explicit,$target] = cec_resolve($uri);
$query = $_SERVER['REDIRECT_QUERY_STRING'] ?? parse_url($_SERVER['REQUEST_URI'] ?? '',PHP_URL_QUERY) ?? '';
if (!is_string($query) || strlen($query)>2048 || preg_match('/[\r\n]/',$query)) $query='';
parse_str($query,$params);
if (!$explicit && isset($params['lang']) && is_string($params['lang']) && in_array($params['lang'],CEC_LOCALES,true)) {
    $locale = $params['lang']; $explicit=true;
    if ($target) {
        $parts = explode('/',trim($target,'/'));
        $target = cec_destination($parts[0],$locale);
    }
}
header('Cache-Control: no-store');
if ($target && in_array($_SERVER['REQUEST_METHOD'] ?? 'GET',['GET','HEAD'],true)) {
    header('Location: '.$target.($query!==''?'?'.$query:''),true,302);
    exit;
}
http_response_code(404);
header('X-Robots-Tag: noindex, follow');
header('Content-Type: text/html; charset=UTF-8');

$translations = [
'es'=>['Página no encontrada','Parece que la dirección que has escrito no existe o contiene un error.','Volver al inicio','Buscar en la web','¿Qué estás buscando?','También puedes visitar:','Inglés','Español','Refuerzo escolar','Alquiler de aulas','Sobre CEC','Contacto','Preinscripción','No encontramos resultados.'],
'en'=>['Page not found','The address you entered may not exist or may contain a typo.','Back to home','Search the website','What are you looking for?','You can also visit:','English','Spanish','School tutoring','Classroom rental','About CEC','Contact','Pre-registration','No results found.'],
'fr'=>['Page introuvable','L’adresse saisie n’existe peut-être pas ou contient une erreur.','Retour à l’accueil','Rechercher sur le site','Que recherchez-vous ?','Vous pouvez aussi visiter :','Anglais','Espagnol','Soutien scolaire','Location de salles','À propos de CEC','Contact','Préinscription','Aucun résultat.'],
'ru'=>['Страница не найдена','Возможно, введённый адрес не существует или содержит ошибку.','На главную','Поиск по сайту','Что вы ищете?','Также посетите:','Английский','Испанский','Школьные занятия','Аренда классов','О CEC','Контакты','Предварительная запись','Ничего не найдено.'],
'ar'=>['الصفحة غير موجودة','قد يكون العنوان الذي أدخلته غير موجود أو يحتوي على خطأ.','العودة إلى الرئيسية','البحث في الموقع','عمّ تبحث؟','يمكنك أيضًا زيارة:','الإنجليزية','الإسبانية','الدعم الدراسي','تأجير القاعات','عن CEC','اتصل بنا','التسجيل المسبق','لا توجد نتائج.'],
'hi'=>['पृष्ठ नहीं मिला','आपने जो पता लिखा है, वह मौजूद नहीं है या उसमें गलती है।','मुखपृष्ठ पर लौटें','वेबसाइट पर खोजें','आप क्या खोज रहे हैं?','आप यहाँ भी जा सकते हैं:','अंग्रेज़ी','स्पेनिश','स्कूली सहायता','कक्षा किराए पर','CEC के बारे में','संपर्क','पूर्व पंजीकरण','कोई परिणाम नहीं मिला।'],
'uk'=>['Сторінку не знайдено','Можливо, введена адреса не існує або містить помилку.','На головну','Пошук на сайті','Що ви шукаєте?','Також відвідайте:','Англійська','Іспанська','Шкільні заняття','Оренда класів','Про CEC','Контакти','Попередній запис','Нічого не знайдено.'],
'zh-cn'=>['找不到页面','您输入的网址可能不存在或有拼写错误。','返回首页','搜索网站','您在找什么？','您也可以访问：','英语','西班牙语','学业辅导','教室租赁','关于 CEC','联系我们','预报名','未找到结果。']
];
$words = $translations[$locale];
$pages = ['ingles','idiomas','refuerzo-academico','alquiler-de-aulas','sobre-nosotros','contacto','inscripciones'];
function esc(string $s): string {return htmlspecialchars($s,ENT_QUOTES|ENT_SUBSTITUTE,'UTF-8');}
?>
<!doctype html>
<html lang="<?=esc($locale)?>" dir="<?=$locale==='ar'?'rtl':'ltr'?>" data-cec-error="404" data-explicit="<?=$explicit?'yes':'no'?>">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,follow">
<title><?=esc($words[0])?> | CEC Alicante</title>
<link rel="stylesheet" href="/cec-assets/error.css">
<script id="cec-error-translations" type="application/json"><?=json_encode($translations,JSON_UNESCAPED_UNICODE|JSON_HEX_TAG|JSON_HEX_AMP)?></script>
<script defer src="/cec-assets/error.js"></script>
</head>
<body>
<header class="brand"><a href="<?=cec_destination('home',$locale)?>" data-page="home" aria-label="CEC Alicante"><img src="/cec-assets/logo.svg" alt="Centro de Estudios Campoamor" width="936" height="254"></a></header>
<main>
<div class="art" aria-hidden="true"><div class="art-plane"></div><div class="sign"><i></i><b></b></div><div class="number">404</div><div class="trail"></div><div class="pin"></div></div>
<h1 data-word="0"><?=esc($words[0])?></h1>
<p class="lead" data-word="1"><?=esc($words[1])?></p>
<div class="actions">
<a class="button primary" href="<?=cec_destination('home',$locale)?>" data-page="home" data-word="2"><?=esc($words[2])?></a>
<button class="button secondary" type="button" aria-controls="search" aria-expanded="false" id="search-open" data-word="3"><?=esc($words[3])?></button>
</div>
<section id="search" hidden>
<label for="search-input" data-word="4"><?=esc($words[4])?></label>
<input id="search-input" type="search" autocomplete="off">
<ul id="results"><?php foreach($pages as $i=>$page): ?><li><a href="<?=cec_destination($page,$locale)?>" data-page="<?=$page?>" data-word="<?=$i+6?>"><?=esc($words[$i+6])?></a></li><?php endforeach; ?></ul>
<p id="empty" hidden data-word="13"><?=esc($words[13])?></p>
</section>
<nav class="shortcuts" aria-labelledby="alternatives"><p id="alternatives" data-word="5"><?=esc($words[5])?></p>
<div><?php foreach(array_slice($pages,0,5) as $i=>$page): ?><a href="<?=cec_destination($page,$locale)?>" data-page="<?=$page?>" data-word="<?=$i+6?>"><?=esc($words[$i+6])?></a><?php endforeach; ?></div></nav>
</main>
</body></html>
