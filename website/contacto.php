<?php

declare(strict_types=1);

const CEC_MAILBOX = 'info@cecalicante.es';
const CEC_LANGUAGES = ['es', 'en', 'fr', 'ru', 'ar', 'hi', 'uk', 'zh-CN'];

function cec_response(int $status, string $redirect = ''): never
{
    header('Cache-Control: no-store');
    if ($status === 405) {
        header('Allow: POST');
    }

    $json = str_contains($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json');
    if ($status === 200 && !$json) {
        header('Location: ' . $redirect, true, 303);
        exit;
    }

    http_response_code($status);
    if ($json || $status === 405) {
        header('Content-Type: application/json; charset=utf-8');
        echo $status === 200
            ? json_encode(['ok' => true, 'redirect' => $redirect], JSON_THROW_ON_ERROR)
            : '{"ok":false}';
        exit;
    }

    header('Content-Type: text/html; charset=utf-8');
    echo '<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        . '<title>Consulta · CEC Alicante</title><h1>No se pudo enviar la consulta</h1>'
        . '<p>Vuelve a intentarlo o escríbenos a <a href="mailto:info@cecalicante.es">info@cecalicante.es</a>.</p>'
        . '<p><a href="/#contacto">Volver a contacto</a></p>';
    exit;
}

function cec_field(string $key): string
{
    $value = $_POST[$key] ?? '';
    return is_string($value) && preg_match('//u', $value) === 1 ? trim($value) : '';
}

function cec_reserve_attempt(): bool
{
    $directory = dirname(__DIR__) . '/.cec-contact';
    if (!is_dir($directory) && !@mkdir($directory, 0700) && !is_dir($directory)) {
        throw new RuntimeException('Contact rate limit directory is unavailable.');
    }

    $state = @fopen($directory . '/rate.json', 'c+');
    if ($state === false) {
        throw new RuntimeException('Contact rate limit state is unavailable.');
    }
    try {
        if (!flock($state, LOCK_EX)) {
            throw new RuntimeException('Contact rate limit lock is unavailable.');
        }

        $cutoff = time() - 600;
        $clients = json_decode(stream_get_contents($state), true) ?: [];
        $attempts = [];
        foreach ($clients as $client => $times) {
            $recent = array_values(array_filter($times, static fn (int $time): bool => $time > $cutoff));
            if ($recent !== []) {
                $attempts[$client] = $recent;
            }
        }

        $key = hash('sha256', __DIR__ . '|' . ($_SERVER['REMOTE_ADDR'] ?? ''));
        if (count($attempts[$key] ?? []) >= 6 || array_sum(array_map('count', $attempts)) >= 60) {
            return false;
        }
        $attempts[$key][] = time();
        $encoded = json_encode($attempts, JSON_THROW_ON_ERROR);
        if (!rewind($state) || !ftruncate($state, 0) || fwrite($state, $encoded) !== strlen($encoded)) {
            throw new RuntimeException('Contact rate limit state could not be saved.');
        }
        return true;
    } finally {
        fclose($state);
    }
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    cec_response(405);
}

$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
if ($origin !== '' && !in_array($origin, ['https://cecalicante.es', 'https://www.cecalicante.es'], true)) {
    cec_response(403);
}
if ((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 48 * 1024) {
    cec_response(413);
}

$name = cec_field('Nombre');
$email = cec_field('email');
$phone = cec_field('Telefono');
$topic = cec_field('Motivo');
$message = cec_field('Mensaje');
$lang = cec_field('_lang');
$englishWaitlist = $topic === 'waitlist-english';
$signupInterest = $topic === 'signup-interest';
$waitlistLevel = match ($topic) {
    'waitlist-primary' => 'Primaria',
    'waitlist-secondary' => 'ESO',
    'waitlist-baccalaureate' => 'Bachillerato',
    default => null,
};
if (($_POST['_honey'] ?? '') !== '' || cec_field('Acepta_Privacidad') !== 'Sí'
    || $name === '' || strlen($name) > 480 || strlen($email) > 254
    || strpbrk($email, "\r\n") !== false || !filter_var($email, FILTER_VALIDATE_EMAIL)
    || strlen($phone) > 140 || ($signupInterest && !preg_match('/^\+[0-9]{1,4} ?[0-9]{5,15}$/D', $phone)) || $topic === '' || strlen($topic) > 320
    || ($message === '' && $waitlistLevel === null && !$englishWaitlist && !$signupInterest) || strlen($message) > 12000
    || !in_array($lang, CEC_LANGUAGES, true)) {
    cec_response(422);
}

$mailTopic = $waitlistLevel === null ? $topic : 'Lista de espera · Refuerzo académico · ' . $waitlistLevel;
$subject = $waitlistLevel === null
    ? 'Nueva consulta web | CEC Alicante'
    : 'Lista de espera - ' . $waitlistLevel . ' | CEC Alicante';
if ($signupInterest) {
    $mailTopic = 'Solicitud de información · Inscríbete';
}
if ($englishWaitlist) {
    $mailTopic = 'Lista de espera · Inglés';
    $subject = '=?UTF-8?B?' . base64_encode('Lista de espera - Inglés | CEC Alicante') . '?=';
}
$body = implode("\r\n", [
    'Nombre: ' . $name,
    'Correo electrónico: ' . $email,
    'Teléfono: ' . $phone,
    'Motivo: ' . $mailTopic,
    'Idioma: ' . $lang,
    '',
    $message,
]);

try {
    if (!cec_reserve_attempt()) {
        header('Retry-After: 600');
        cec_response(429);
    }
    $headers = implode("\r\n", [
        'From: ' . CEC_MAILBOX,
        'Reply-To: ' . $email,
        'MIME-Version: 1.0',
        'Content-Type: text/plain; charset=UTF-8',
        'Content-Transfer-Encoding: quoted-printable',
    ]);
    $encoded = quoted_printable_encode($body);
    $accepted = mail(CEC_MAILBOX, $subject, $encoded, $headers, '-f' . CEC_MAILBOX);
    if (!$accepted) {
        $accepted = mail(CEC_MAILBOX, $subject, $encoded, $headers);
    }
} catch (Throwable $error) {
    error_log('CEC contact form: ' . get_class($error) . ' while processing enquiry.');
    $accepted = false;
}

if (!$accepted) {
    cec_response(503);
}

cec_response(200, $lang === 'es' ? '/gracias' : '/' . strtolower($lang) . '/thanks/');
