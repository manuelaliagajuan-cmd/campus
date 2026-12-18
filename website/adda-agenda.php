<?php
declare(strict_types=1);

const CEC_ADDA_SOURCE = 'https://addaalicante.es/wp-json/tribe/events/v1/events';
const CEC_ADDA_CACHE = __DIR__ . '/../.cec-adda-agenda.json';
const CEC_ADDA_TIMEZONE = 'Europe/Madrid';

function cec_adda_events(DateTimeImmutable $from, DateTimeImmutable $until): array
{
    $events = [];
    $page = 1;
    do {
        $url = CEC_ADDA_SOURCE . '?' . http_build_query([
            'start_date' => $from->format('Y-m-d H:i:s'),
            'end_date' => $until->format('Y-m-d H:i:s'),
            'per_page' => 50,
            'page' => $page,
        ]);
        $request = curl_init($url);
        curl_setopt_array($request, [
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_CONNECTTIMEOUT => 5,
            CURLOPT_TIMEOUT => 15,
            CURLOPT_USERAGENT => 'CEC Alicante (https://cecalicante.es/contacto/)',
            CURLOPT_HTTPHEADER => ['Accept: application/json'],
        ]);
        $body = curl_exec($request);
        $status = curl_getinfo($request, CURLINFO_RESPONSE_CODE);
        if (!is_string($body) || $status !== 200 || strlen($body) > 4000000) {
            throw new RuntimeException('Agenda no disponible.');
        }
        $response = json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        $pages = $response['total_pages'] ?? null;
        if (!is_int($pages) || $pages < 0 || $pages > 10 || !is_array($response['events'] ?? null)) {
            throw new RuntimeException('Formato de agenda inesperado.');
        }
        foreach ($response['events'] as $entry) {
            if (($entry['status'] ?? '') !== 'publish' || ($entry['venue']['id'] ?? 18050) !== 18050) {
                continue;
            }
            $utcStart = $entry['utc_start_date'] ?? '';
            if (!preg_match('/^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$/D', $utcStart)) {
                throw new RuntimeException('Fecha de evento no válida.');
            }
            $start = (new DateTimeImmutable($utcStart, new DateTimeZone('UTC')))->setTimezone($from->getTimezone());
            if ($start < $from || $start >= $until) {
                continue;
            }
            $title = html_entity_decode($entry['title'] ?? '', ENT_QUOTES | ENT_HTML5, 'UTF-8');
            $title = trim(preg_replace('/\s+/u', ' ', strip_tags(preg_replace('/<br\s*\/?>/i', ' ', $title))));
            if ($title === '') {
                throw new RuntimeException('Evento sin título.');
            }
            $events[$start->format(DATE_ATOM) . '|' . $title] = [
                'date' => $start->format('Y-m-d'),
                'time' => empty($entry['all_day']) ? $start->format('H:i') : null,
                'trafficFrom' => empty($entry['all_day']) ? $start->sub(new DateInterval('PT1H'))->format('H:i') : null,
                'previousDay' => $start->sub(new DateInterval('PT1H'))->format('Y-m-d') !== $start->format('Y-m-d'),
                'title' => $title,
            ];
        }
    } while (++$page <= $pages);
    ksort($events);
    return array_values($events);
}

function cec_adda_store(array $cache): void
{
    $temp = tempnam(dirname(CEC_ADDA_CACHE), '.cec-adda-');
    if ($temp === false) {
        throw new RuntimeException('Caché no disponible.');
    }
    try {
        $json = json_encode($cache, JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR);
        if (file_put_contents($temp, $json) !== strlen($json) || !rename($temp, CEC_ADDA_CACHE)) {
            throw new RuntimeException('No se pudo guardar la caché.');
        }
    } finally {
        if (is_file($temp)) {
            unlink($temp);
        }
    }
}

$now = new DateTimeImmutable('now', new DateTimeZone(CEC_ADDA_TIMEZONE));
$today = $now->setTime(0, 0);
$start = $today->format('Y-m-d');
if (PHP_SAPI === 'cli') {
    $lock = fopen(CEC_ADDA_CACHE . '.lock', 'c');
    if ($lock === false || !flock($lock, LOCK_EX | LOCK_NB)) {
        exit(1);
    }
    try {
        $until = $today->modify('+8 days');
        cec_adda_store([
            'ok' => true,
            'updated' => $now->format(DATE_ATOM),
            'start' => $start,
            'until' => $until->format('Y-m-d'),
            'events' => cec_adda_events($today, $until),
        ]);
        echo "Agenda del ADDA actualizada.\n";
    } catch (Throwable) {
        cec_adda_store(['ok' => false]);
        fwrite(STDERR, "No se pudo actualizar la agenda del ADDA.\n");
        exit(1);
    }
    exit;
}

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
if (!in_array($_SERVER['REQUEST_METHOD'] ?? '', ['GET', 'HEAD'], true)) {
    http_response_code(405);
    header('Allow: GET, HEAD');
    exit;
}
$cache = is_file(CEC_ADDA_CACHE) ? json_decode((string) file_get_contents(CEC_ADDA_CACHE), true) : null;
$until = $today->modify('+7 days')->format('Y-m-d');
$updated = strtotime($cache['updated'] ?? '');
if (($cache['ok'] ?? false) !== true || $updated === false || $now->getTimestamp() - $updated > 7 * 3600
    || $cache['start'] > $start || $cache['until'] < $until) {
    http_response_code(503);
    echo '{"ok":false}';
    exit;
}
echo json_encode([
    'ok' => true,
    'updated' => $cache['updated'],
    'today' => $start,
    'events' => array_values(array_filter($cache['events'], static fn($event) => $event['date'] >= $start && $event['date'] < $until)),
], JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR);
