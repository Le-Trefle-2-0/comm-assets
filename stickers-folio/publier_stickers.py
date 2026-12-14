"""Publie les stickers Folio sur un serveur Discord via l'API (POST /guilds/{id}/stickers).

Variables d'environnement : DISCORD_BOT_TOKEN, GUILD_ID, FORMAT (apng | gif | lottie, défaut apng).
Le bot doit être sur le serveur avec la permission « Créer des expressions ».
Les stickers déjà présents sous le même nom sont ignorés (supprimez-les d'abord pour les remplacer).
"""
import json, os, sys, time, uuid, urllib.request, urllib.error

API = 'https://discord.com/api/v10'
TOKEN = os.environ['DISCORD_BOT_TOKEN'].strip()
GUILD = os.environ['GUILD_ID'].strip()
FMT = os.environ.get('FORMAT', 'apng').strip() or 'apng'
HERE = os.path.dirname(os.path.abspath(__file__))
EXT = {'apng': ('png', 'image/png'), 'gif': ('gif', 'image/gif'), 'lottie': ('json', 'application/json')}[FMT]

STICKERS = [  # (fichier, nom, emoji associé, description)
    ('bonjour', 'folio_bonjour', 'wave', 'Folio fait coucou'),
    ('clin_doeil', 'folio_clin_doeil', 'wink', "Folio fait un clin d'œil"),
    ('fete', 'folio_fete', 'tada', 'Folio fait la fête sous les confettis'),
    ('merci', 'folio_merci', 'green_heart', 'Folio dit merci avec un cœur'),
    ('soutien', 'folio_soutien', 'hugging', 'Folio tient un cœur pour soutenir'),
    ('pause', 'folio_pause', 'sleeping', 'Folio fait une pause'),
]
HEAD = {'Authorization': f'Bot {TOKEN}', 'User-Agent': 'DiscordBot (stickers-folio, 1.0)'}


def call(method, path, body=None, ctype=None):
    while True:
        req = urllib.request.Request(API + path, data=body, method=method, headers=dict(HEAD, **({'Content-Type': ctype} if ctype else {})))
        try:
            with urllib.request.urlopen(req) as r:
                return json.loads(r.read() or b'null')
        except urllib.error.HTTPError as e:
            txt = e.read().decode('utf-8', 'replace')
            if e.code == 429:
                time.sleep(float(json.loads(txt).get('retry_after', 2)) + 0.5); continue
            raise RuntimeError(f'{e.code} {txt}')


def multipart(fields, fname, data, ftype):
    b = uuid.uuid4().hex
    out = b''
    for k, v in fields.items():
        out += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    out += f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="{fname}"\r\nContent-Type: {ftype}\r\n\r\n'.encode() + data + b'\r\n'
    out += f'--{b}--\r\n'.encode()
    return out, f'multipart/form-data; boundary={b}'


existing = {s['name'] for s in call('GET', f'/guilds/{GUILD}/stickers')}
errors = 0
for key, name, emoji, desc in STICKERS:
    if name in existing:
        print(f'= {name} : déjà présent, ignoré'); continue
    fname = f'folio_{key}_sticker.{EXT[0]}'
    with open(os.path.join(HERE, FMT, fname), 'rb') as fh:
        data = fh.read()
    body, ctype = multipart({'name': name, 'description': desc, 'tags': emoji}, fname, data, EXT[1])
    try:
        s = call('POST', f'/guilds/{GUILD}/stickers', body, ctype)
        print(f'+ {name} : publié (id {s["id"]})')
    except RuntimeError as e:
        errors += 1; print(f'! {name} : échec {e}')
    time.sleep(1)
sys.exit(1 if errors else 0)
