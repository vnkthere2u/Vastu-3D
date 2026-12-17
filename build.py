#!/usr/bin/env python3
"""Build index.html from src/template.html + src/plans.js + an encrypted vault.
The proprietary reference data is NOT kept in this repository. Pass its path:
    VARA_PASSWORD=... python3 build.py /path/to/proprietary.json
It is encrypted with AES-256-GCM (key = PBKDF2-SHA256 of the password) so only
ciphertext is ever written to index.html."""
import base64, json, os, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

ITER = 250000
root = os.path.dirname(os.path.abspath(__file__))
src, pw = sys.argv[1], os.environ['VARA_PASSWORD']
data = json.dumps(json.load(open(src, encoding='utf-8')), ensure_ascii=False, separators=(',', ':')).encode()
salt, iv = os.urandom(16), os.urandom(12)
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(pw.encode())
ct = AESGCM(key).encrypt(iv, data, None)
b = lambda x: base64.b64encode(x).decode()
vault = json.dumps({'s': b(salt), 'iv': b(iv), 'ct': b(ct), 'i': ITER})
plans = open(os.path.join(root, 'src/plans.js'), encoding='utf-8').read().split('if(typeof module')[0]
html = open(os.path.join(root, 'src/template.html'), encoding='utf-8').read()
html = html.replace('/*__PLANS__*/', plans).replace('/*__VAULT__*/null', vault)
open(os.path.join(root, 'index.html'), 'w', encoding='utf-8').write(html)
print('index.html written', len(html), 'bytes')
m = open(os.path.join(root, 'src/mapper.html'), encoding='utf-8').read().replace('/*__VAULT__*/null', vault)
open(os.path.join(root, 'mapper.html'), 'w', encoding='utf-8').write(m)
print('mapper.html written', len(m), 'bytes')
