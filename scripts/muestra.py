#!/usr/bin/env python3
"""Presentación de marca en video: locución y música fijas (assets/locucion, assets/musica). Por cliente cambian la marca y
los textos. Si la marca tiene un estilo elegido (brand.json → motion, dibujo o bang) sale en ESE estilo (presentacion.py);
si no, con las placas de siempre (assets/scenes.js y assets/story.js).
uso: python3 -I muestra.py <work> <slug> [--tono=calido] [--estilo=auto|<slug de motion>] [--formato=9:16] [--out=<mp4>] [--solo-hoja] [--cambiar-voz]
Si la marca tiene la voz del cliente clonada (brand.json → voice.clone), la locución se genera con esa voz (mismo texto);
si no, se usa el audio ya grabado de la voz de la marca (assets/locucion/voces/<voz de ElevenLabs>; mujer = Agustina,
hombre = Manuel). Una voz sin audio grabado se genera. --placas: no usar el estilo elegido. --cambiar-voz: regenerar la locución si el work ya tenía otra voz (p. ej. tras --reemplazar).
<work>/textos.json (lo escribe Claude con textos del cliente, cortos):
  {"rubro":"psicóloga", "nombre":["Jorgelina","Ientilezza"], "frase":["línea 1","línea 2","línea 3"],
   "titulo":"frase corta para la tipografía de títulos", "cuerpo":"párrafo de 1–2 líneas para la de lectura",
   "pilares":["pilar 1","pilar 2","pilar 3"]}
No guarda el look en el historial de la marca (la presentación no cuenta como video publicado).
"""
import json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import presentacion

MK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
AS = os.path.join(MK, 'assets')
MSK = os.path.expanduser('~/.claude/skills/motion')
PY = os.path.join(MSK, '.venv', 'bin', 'python')
PY = PY if os.path.exists(PY) else sys.executable
arg = lambda k, d=None: next((a.split('=', 1)[1] for a in sys.argv if a.startswith(f'--{k}=')), d)
jload = lambda p: json.load(open(p, encoding='utf-8'))


def run(cmd, ok_fail=False):
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    if out:
        print(out)
    if r.returncode and not ok_fail:
        sys.exit(f'✗ falló: {" ".join(cmd[:3])}…')


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    wd, slug = os.path.abspath(sys.argv[1]), sys.argv[2]
    tf = os.path.join(wd, 'textos.json')
    if not os.path.exists(tf):
        sys.exit(f'✗ falta {tf} (ver uso)')
    marca = jload(os.path.join(os.path.expanduser('~/.config/motion/brands'), slug, 'brand.json'))
    voz = marca.get('voice') or {}
    vid = {'mujer': 'TZvhlMgMw2P4gPSuD8v7', 'hombre': 'L7pBVwjueW3IPcQt4Ej9'}.get(voz.get('id'), voz.get('id'))
    grabada = os.path.join(AS, 'locucion', 'voces', str(vid))
    trato = 'vos'
    if not voz.get('clone') and os.path.exists(os.path.join(grabada, 'voice.mp3')):   # ya grabada: no gasta
        run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(grabada, 'voice.mp3'), '-ar', '48000', '-ac', '1', os.path.join(wd, 'voice.wav')])
        shutil.copy(os.path.join(grabada, 'words.json'), os.path.join(wd, 'words.json'))
        info = jload(os.path.join(grabada, 'voz.json')); trato = info['trato']
        print(f"locución ya grabada: {info['name']} ({info['pais']})")
    elif voz.get('engine') == 'eleven':   # el clon del cliente (la presentación es la prueba) u otra voz propia: gasta ≈ 700 caracteres
        sc = jload(os.path.join(AS, 'locucion', 'script.json'))
        sc['voice'] = {k: v for k, v in voz.items() if k != 'clone'}
        json.dump(sc, open(os.path.join(wd, 'script.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f"locución con la voz de la marca: {voz.get('name')}")
        run([PY, '-I', f'{MSK}/scripts/tts.py', wd] + (['--cambiar-voz'] if '--cambiar-voz' in sys.argv else []))
    else:   # sin voz definida: Agustina
        for f in ('voice.wav', 'words.json'):
            shutil.copy(os.path.join(AS, 'locucion', f), os.path.join(wd, f))
    for f in ('story.js', 'scenes.js'):
        shutil.copy(os.path.join(AS, f), os.path.join(wd, f))
    md = os.path.join(AS, 'musica')
    mus = sorted(x for x in os.listdir(md) if x.endswith(('.wav', '.mp3'))) if os.path.isdir(md) else []
    if not mus:
        print('⚠️  sin música en assets/musica: la presentación sale solo con voz')
    cfg = {'name': f'PRESENTACION_{slug.upper().replace("-", "_")}', 'out_dir': wd, 'edit_dir': wd,
           'format': arg('formato', '9:16'), 'fps': 30, 'brand': slug, 'tail': 1.6, 'keywords': [], 'sfx_max': 4,
           'music': {'path': os.path.join(AS, 'musica', mus[0]), 'offset': 0} if mus else {}, 'textos': {**jload(tf), 'trato': trato}}
    json.dump(cfg, open(os.path.join(wd, 'config.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if mus:
        run([PY, '-I', f'{MSK}/scripts/beats.py', wd], ok_fail=True)
    m = marca.get('motion') or {}
    if '--placas' not in sys.argv and presentacion.plantilla(m.get('modo'), m.get('estilo')):
        print(f"estilo elegido: {m['modo']} · {m['estilo']}")
        presentacion.hacer(wd, m['modo'], m['estilo'], marca, run, MSK, PY, '--solo-hoja' in sys.argv)
        if '--solo-hoja' not in sys.argv:
            entregar(wd, slug, cfg)
        return
    run(['node', f'{MSK}/scripts/look.js', 'new', wd, f'--tono={arg("tono", "calido")}', f'--estilo={arg("estilo", "auto")}', '--force'])
    lf = os.path.join(wd, 'look.json')
    look = jload(lf)
    if look.get('kickFont') == 'accent':   # sin tipografía de acento
        look['kickFont'] = 'mono'
        json.dump(look, open(lf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    run(['node', f'{MSK}/scripts/render.js', wd, '--check', '--at=mid,end'], ok_fail=True)   # la regla de "concept" de motion no aplica acá
    if '--solo-hoja' in sys.argv:
        return
    run(['node', f'{MSK}/scripts/render.js', wd, '--force'])
    entregar(wd, slug, cfg)


def entregar(wd, slug, cfg):
    run([PY, '-I', f'{MSK}/scripts/mix.py', wd])
    out = arg('out', os.path.join(wd, f'presentacion_{slug}.mp4'))
    shutil.copy(os.path.join(cfg['out_dir'], cfg['name'] + '.mp4'), out)
    sheet = os.path.join(os.path.dirname(out), f'hoja_{slug}.jpg')
    shutil.copy(os.path.join(wd, 'sheet.jpg'), sheet)
    print('✓ video:', out, '\n✓ hoja:', sheet)


main()
