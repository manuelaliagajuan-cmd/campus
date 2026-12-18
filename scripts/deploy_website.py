"""Publish the CEC website overlay with a private backup and automatic rollback."""
import base64
import hashlib
import hmac
import json
import os
import posixpath
import re
import secrets
import shlex
import socket
import stat
import sys
import time
import urllib.request
from pathlib import Path

import paramiko


DOMAIN = 'https://cecalicante.es'
FINGERPRINT = 'SHA256:1gx2w8Rtv3wCgi7Jh8myf/KVd72cRQbow03UP8P095Q'
PRIVATE = '.cec-website-backups'
MANIFEST = PRIVATE + '/managed.json'
REMOTE = 'public'
ROOT = Path('website')
sys.path.insert(0, str(ROOT / 'build'))
from localize import LANGUAGES, route

LOCALE_DIRS = tuple(route(lang).strip('/') for lang in LANGUAGES if lang != 'es')
PUBLIC_DIRS = ('cec-assets', 'refuerzo-academico', 'idiomas', 'alquiler-de-aulas', 'sobre-nosotros', 'inscripciones', 'inscripciones/en', 'ingles', 'contacto',
               *(part for directory in LOCALE_DIRS for part in (directory, directory + '/thanks', directory + '/contacto')))
LEGACY_ORIGINAL = {
    'aviso-legal': '08dd9a6ab5447212708619454bd561338229b8c3626bd2dc2ecb99b32b76ddf4',
    'gracias': '782fa77e536ec308556b198a401b4d3a43bf19cbd4001ea168dbb73741314c21',
    'cookies': 'a9da21985e35d737dfd679b2c70f772acb54031f901b33a40983f320412217f0',
}
CONTACT_ENDPOINT = 'contacto.php'
ADDA_ENDPOINT = 'adda-agenda.php'
SPANISH_PRICES = 'pdf/precios-espanol-cec-2026-2027.pdf'
OVERWRITTEN = ('index.html', 'robots.txt', 'sitemap.xml', 'comprar.html', 'privacidad.html')
ORIGINAL = {
    'privacidad.html': 'ae6fc68953417fe2f8a46471ee7e24b5f9852a3954493dffd34f46c749496a87',
    'comprar.html': '9fb6338e98570f7ce828593bb2d3d955c05343e19c27506182ad7dc6facd9514',
    'index.html': '7bd8cbb357761a45a7ec07d09bc54d18cc8a1e06876ecadcf31b1539d785db15',
    'robots.txt': 'd933231c9fc76efcc2a5dbf72b5dedf1ea3e0221d258a9d0be89cc0c6edf0e09',
    'sitemap.xml': '208ae4628be55fb860ff02c766899aadc0952a4c3ebce1a84624f45ed32c17ea',
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def release_files():
    names = [CONTACT_ENDPOINT, ADDA_ENDPOINT, SPANISH_PRICES, *OVERWRITTEN]
    names += [f'{directory}/index.html' for directory in PUBLIC_DIRS[1:]]
    names += [p.as_posix() for p in (ROOT / 'cec-assets').iterdir()
              if p.suffix in {'.css', '.js', '.webp', '.svg', '.png', '.woff2', '.woff'}]
    names = [name.removeprefix('website/') for name in names]
    files = {name: (ROOT / name).read_bytes() for name in names}
    return dict(sorted(files.items(), key=lambda entry: (entry[0] not in {CONTACT_ENDPOINT, SPANISH_PRICES}, entry[0] == 'index.html', entry[0])))


def fetch(path, release='', status=200):
    url = f'{DOMAIN}/{path}' + (f'?cec-release={release}' if release else '')
    for attempt in range(3):
        try:
            request = urllib.request.Request(url, headers={'Cache-Control': 'no-cache'})
            with urllib.request.urlopen(request, timeout=18) as response:
                if response.status != status:
                    raise RuntimeError(f'Respuesta inesperada en {path}: {response.status}')
                return response.read(4 * 1024 * 1024 + 1)
        except urllib.error.HTTPError as error:
            if error.code == status:
                return error.read(4 * 1024 * 1024 + 1)
            if attempt == 2:
                raise
            time.sleep(2)
        except OSError:
            if attempt == 2:
                raise
            time.sleep(2)


class RemoteFiles:
    def __init__(self, ftp):
        self.ftp = ftp
        self.base = ftp.normalize('.')

    def at(self, name):
        return posixpath.join(self.base, name)

    def mode(self, name):
        try:
            return self.ftp.lstat(self.at(name)).st_mode
        except FileNotFoundError:
            return None

    def directory(self, name, permissions=0o755, create=False):
        mode = self.mode(name)
        if mode is None and create:
            self.ftp.mkdir(self.at(name), permissions)
        elif mode is None or not stat.S_ISDIR(mode):
            raise RuntimeError(f'Directorio inesperado: {name}')

    def read(self, name):
        mode = self.mode(name)
        if mode is None:
            return None
        if not stat.S_ISREG(mode):
            raise RuntimeError(f'Archivo inesperado: {name}')
        with self.ftp.open(self.at(name), 'rb') as stream:
            return stream.read(4 * 1024 * 1024 + 1)

    def remove(self, name):
        self.ftp.remove(self.at(name))

    def write(self, name, data, permissions=0o644):
        stage = name + '.cec-' + secrets.token_hex(8)
        try:
            with self.ftp.open(self.at(stage), 'wb') as stream:
                stream.write(data)
            self.ftp.chmod(self.at(stage), permissions)
            self.ftp.posix_rename(self.at(stage), self.at(name))
        finally:
            if self.mode(stage) is not None:
                self.remove(stage)


def publish(remote, release, files):
    remote.directory(REMOTE)
    remote.directory(REMOTE + '/pdf')
    for name in PUBLIC_DIRS:
        path = REMOTE + '/' + name
        if remote.mode(path) is not None:
            remote.directory(path)
    if remote.mode(PRIVATE) is not None:
        remote.directory(PRIVATE, 0o700)

    manifest_bytes = remote.read(MANIFEST)
    managed = json.loads(manifest_bytes) if manifest_bytes else {}
    # Keep both public aliases in sync when IONOS has separate physical files.
    legacy_documents = {}
    files = dict(files)
    for slug in LEGACY_ORIGINAL:
        content = (ROOT / f'{slug}.html').read_bytes()
        legacy_documents[slug] = content
        aliases = (slug, f'{slug}.html')
        existing = [name for name in aliases if remote.mode(REMOTE + '/' + name) is not None]
        if not existing:
            raise RuntimeError(f'No se encontró el archivo de {slug}.')
        for name in existing:
            files[name] = content
    prior = {name: remote.read(REMOTE + '/' + name) for name in files}
    live = fetch('', release)
    if not prior['index.html'] or digest(live) != digest(prior['index.html']):
        raise RuntimeError('El dominio principal no corresponde al index.html de /public.')
    for name, old in prior.items():
        original = LEGACY_ORIGINAL.get(name.removesuffix('.html'), ORIGINAL.get(name))
        allowed = {original, managed.get(name), digest(files[name])}
        if old is not None and digest(old) not in allowed:
            raise RuntimeError(f'Cambios sin revisar en {name}.')
        if old is None and name in OVERWRITTEN:
            raise RuntimeError(f'Falta el archivo anterior: {name}.')

    remote.directory(PRIVATE, 0o700, create=True)
    backup = PRIVATE + '/' + time.strftime('%Y%m%d-%H%M%SZ', time.gmtime()) + '-' + release[:12]
    remote.directory(backup, 0o700, create=True)
    for name, old in prior.items():
        if old is not None:
            remote.write(backup + '/' + name.replace('/', '__'), old, 0o600)
    remote.write(backup + '/restore.json', json.dumps({
        'release': release, 'prior_sha256': {k: digest(v) if v is not None else None
                                            for k, v in prior.items()},
    }, indent=2).encode(), 0o600)
    print(f'CEC_BACKUP={backup}', flush=True)

    for name in PUBLIC_DIRS:
        remote.directory(REMOTE + '/' + name, create=True)
    changed = []
    try:
        for name, data in files.items():
            path = REMOTE + '/' + name
            if data == prior[name]:
                continue
            if remote.read(path) != prior[name]:
                raise RuntimeError(f'Se detectó una modificación simultánea en {name}.')
            remote.write(path, data)
            changed.append(name)
        for name, expected in files.items():
            if name == ADDA_ENDPOINT:
                if remote.read(REMOTE + '/' + name) != expected:
                    raise RuntimeError('El script de agenda no coincide con la versión publicada.')
                continue
            if name == CONTACT_ENDPOINT:
                if remote.read(REMOTE + '/' + name) != expected or fetch(name, release, status=405) != b'{"ok":false}':
                    raise RuntimeError('El endpoint del formulario no está activo.')
                continue
            public_path = '' if name == 'index.html' else name.removesuffix('index.html')
            if fetch(public_path, release) != expected:
                raise RuntimeError(f'La respuesta pública difiere en {name}.')
        if fetch('privacidad', release) != files['privacidad.html']:
            raise RuntimeError('La versión pública de privacidad no coincide.')
        for slug, expected in legacy_documents.items():
            if fetch(slug, release) != expected:
                raise RuntimeError(f'La respuesta pública difiere en {slug}.')
        remote.write(MANIFEST, json.dumps({**managed, **{n: digest(v) for n, v in files.items()}}).encode(), 0o600)
    except Exception:
        for name in reversed(changed):
            path = REMOTE + '/' + name
            if remote.read(path) != files[name]:
                print(f'CEC_REVISAR_RESTAURACION={name}', flush=True)
                continue
            if prior[name] is None:
                remote.remove(path)
            else:
                remote.write(path, prior[name])
        raise
    print(f'CEC_WEB_PUBLICADA={DOMAIN} ARCHIVOS={len(files)}', flush=True)


def install_adda_cron(transport, remote_base):
    with transport.open_session(timeout=15) as channel:
        channel.settimeout(45)
        channel.set_combine_stderr(True)
        channel.exec_command('if [ ! -f public/adda-agenda.php ]; then cd ' + shlex.quote(remote_base) + ' || exit; fi; sh -s')
        channel.sendall(Path('scripts/install_adda_cron.sh').read_bytes())
        channel.shutdown_write()
        output = channel.makefile('r').read().decode(errors='replace')
        if channel.recv_exit_status() != 0:
            print(output.rstrip())
            raise RuntimeError('No se pudo instalar o ejecutar el cron de la agenda del ADDA.')
        print(output.rstrip())


def main():
    release = os.environ.get('GITHUB_SHA', '')
    if not re.fullmatch(r'[0-9a-f]{40}', release):
        raise SystemExit('Identificador de versión inválido.')
    host = os.environ['IONOS_HOST'].strip()
    with paramiko.Transport(socket.create_connection((host, 22), timeout=20)) as transport:
        transport.start_client(timeout=20)
        fingerprint = 'SHA256:' + base64.b64encode(
            hashlib.sha256(transport.get_remote_server_key().asbytes()).digest()
        ).decode().rstrip('=')
        if not hmac.compare_digest(fingerprint, FINGERPRINT):
            raise RuntimeError('Identidad del servidor SFTP distinta de la esperada.')
        transport.auth_password(os.environ['IONOS_USER'].strip(), os.environ['IONOS_PASSWORD'], fallback=False)
        with paramiko.SFTPClient.from_transport(transport) as ftp:
            remote = RemoteFiles(ftp)
            publish(remote, release, release_files())
        install_adda_cron(transport, remote.base)
        agenda = json.loads(fetch(ADDA_ENDPOINT, release))
        if agenda.get('ok') is not True:
            raise RuntimeError('La agenda publicada no tiene una caché válida.')


if __name__ == '__main__':
    main()
