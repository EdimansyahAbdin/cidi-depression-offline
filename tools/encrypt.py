#!/usr/bin/env python3
"""Encrypt the CIDI depression app into a password-protected index.html.

Usage:  python3 tools/encrypt.py path/to/CIDI_Depression_Offline.html  [-o index.html]
The password is read from the CIDI_PAGE_PASSWORD environment variable, or prompted for.

Scheme: PBKDF2-HMAC-SHA256 (600,000 iterations, 16-byte salt) -> AES-256-GCM (12-byte IV).
The page decrypts in the browser with the Web Crypto API; nothing is sent to a server.
"""
import argparse, base64, getpass, json, os, pathlib, sys
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

ITER = 600_000
HERE = pathlib.Path(__file__).resolve().parent


def encrypt(plain: bytes, password: str) -> dict:
    salt, iv = os.urandom(16), os.urandom(12)
    key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(password.encode('utf-8'))
    ct = AESGCM(key).encrypt(iv, plain, None)
    b = lambda x: base64.b64encode(x).decode()
    return {'v': 1, 'kdf': 'PBKDF2-SHA256', 'it': ITER, 's': b(salt), 'i': b(iv), 'c': b(ct)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('app')
    ap.add_argument('-o', '--out', default=str(HERE.parent / 'index.html'))
    a = ap.parse_args()
    pw = os.environ.get('CIDI_PAGE_PASSWORD') or getpass.getpass('Page password: ')
    if len(pw) < 10:
        sys.exit('Use a password of at least 10 characters.')
    payload = encrypt(pathlib.Path(a.app).read_bytes(), pw)
    tpl = (HERE / 'gate_template.html').read_text(encoding='utf-8')
    out = tpl.replace('/*PAYLOAD*/null', json.dumps(payload))
    pathlib.Path(a.out).write_text(out, encoding='utf-8')
    print('Wrote', a.out, f'({len(out):,} bytes)')


if __name__ == '__main__':
    main()
