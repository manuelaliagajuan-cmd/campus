#!/bin/sh
set -eu
export LC_ALL=C
php_cli=/usr/bin/php8.4
if [ ! -x "$php_cli" ]; then
    php_cli=/usr/bin/php8.4-cli
fi
test -x "$php_cli"
"$php_cli" -r 'exit(extension_loaded("curl") ? 0 : 1);'
web_root=$(cd public && pwd -P)
script=$web_root/adda-agenda.php
test -f "$script"
case "$script" in *[!a-zA-Z0-9/_.-]*) exit 1 ;; esac

job="11 */6 * * * $php_cli $script >/dev/null # cec-adda-agenda"
current=$(mktemp)
errors=$(mktemp)
next=$(mktemp)
trap 'rm -f "$current" "$errors" "$next"' EXIT
if ! crontab -l >"$current" 2>"$errors"; then
    if ! grep -qi 'no crontab' "$errors"; then
        exit 1
    fi
fi
awk '!/ # cec-adda-agenda$/' "$current" >"$next"
printf '%s\n' "$job" >>"$next"
if ! cmp -s "$current" "$next"; then
    crontab "$next"
fi
crontab -l | grep -Fx "$job" >/dev/null
printf 'CEC_ADDA_CRON=%s\n' "$job"
"$php_cli" "$script"
