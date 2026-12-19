"""Presentación de la marca en el estilo de animación que eligió el cliente (brand.json → motion: dibujo o bang).
La arma muestra.py: no se corre sola. Plantillas en assets/presentacion/{dibujo,bang}/ (una por estilo) con lo común en
los archivos que empiezan con «_». La plantilla se tiñe con los colores del cliente (_tinte.py), usa sus tipografías y
sus textos, y sigue los tiempos de la locución. No gasta: no llama a ningún modelo."""
import json, os, shutil, sys

MK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
PR = os.path.join(MK, 'assets', 'presentacion')
sys.path.insert(0, PR)


# fotos de banco de imágenes que usa cada plantilla: tienen licencia y no van al repositorio
FOTOS = {'periodismo': ('sala.jpg', 'agenda.jpg', 'recep.jpg')}


def plantilla(modo, estilo):
    """la plantilla de ese estilo, o None si no hay (la presentación sale con las placas de siempre)"""
    f = os.path.join(PR, modo or '', f'{estilo}.{"py" if modo == "dibujo" else "html"}') if modo in ('dibujo', 'bang') and estilo else ''
    if not f or not os.path.exists(f) or str(estilo).startswith('_'): return None
    faltan = [x for x in FOTOS.get(estilo, ()) if not os.path.exists(os.path.join(PR, 'bang', 'img', x))]
    if faltan:
        print(f"⚠️  {estilo}: faltan fotos en assets/presentacion/bang/img ({', '.join(faltan)}; ver LEEME.md): salen las placas de siempre")
        return None
    return f


leer = lambda *p: open(os.path.join(PR, *p), encoding='utf-8').read()


def preparar_dibujo(wd, estilo, marca):
    from _tinte import tenir
    est = tenir(leer('dibujo', estilo + '.py'), marca['colors'])
    src = leer('dibujo', '_comun.py').split('def armar(')[0] + leer('dibujo', '_pres.py')
    # los colores de la marca entran después de que la plantilla arma los suyos y antes de declarar la escena
    corte = est.index("e = escena(")
    src += est[:corte] + '_marca(globals())\n' + est[corte:]
    src += "\ntratamiento(idea='presentación de marca', mundo='planta', estilo=%r, huella='presentación')\n" % estilo
    open(os.path.join(wd, 'escenas.py'), 'w', encoding='utf-8').write('CAM = None\n' + src)


def preparar_bang(wd, estilo, marca, run, MSK):
    from _tinte import tenir
    cfg = json.load(open(os.path.join(wd, 'config.json'), encoding='utf-8')); T = cfg['textos']
    run(['node', f'{MSK}/scripts/bang.js', 'init', wd])
    bd = os.path.join(wd, 'bang'); img = os.path.join(bd, 'img'); os.makedirs(img, exist_ok=True)
    html = tenir(leer('bang', estilo + '.html'), marca['colors'])
    for f in os.listdir(os.path.join(PR, 'bang', 'img')):
        if f in html: shutil.copy(os.path.join(PR, 'bang', 'img', f), img)
    if estilo == 'catalogo':                               # la planta 3D del catálogo, con los colores del cliente
        open(os.path.join(wd, 'planta3d.py'), 'w', encoding='utf-8').write(leer('bang', '_planta3d.py'))
        open(os.path.join(wd, 'isometric_marca.py'), 'w', encoding='utf-8').write(tenir(leer('dibujo', 'isometric.py'), marca['colors']))
        run([sys.executable if '.venv' in sys.executable else f'{MSK}/.venv/bin/python', '-I', os.path.join(wd, 'planta3d.py'), os.path.join(wd, 'isometric_marca.py'), img])
    cuerpo, js = html.split('<!--JS-->')
    n = [x for x in T['nombre'] if x]; n1, n2 = n[0], (n[1] if len(n) > 1 else T.get('rubro', ''))
    p = T['pilares']; esc = lambda s: json.dumps(s, ensure_ascii=False)[1:-1].replace("'", '’').replace('<', '')
    cambios = [('Tu consultorio|es una planta', f'{n1}|{n2}'), ('Tu|consultorio', f'{n1}|{n2}'), ("[['Tu consultorio']],[['es como una'],['planta',1]]", f"[['{esc(n1 + ' ' + n2)}']],[['{esc(T.get('rubro') or p[0])}',1]]"),
               ("[['Todas']],[['las semanas',1]]", f"[['{esc(p[0])}']],[['{esc(p[1])}',1]]"), ('Tu consultorio', f'{n1} {n2}'), ("tx('Tu'", f"tx('{esc(n1)}'"), ("tx('consultorio'", f"tx('{esc(n2)}'"), ("tx('es como una'", "tx(''"),
               ("tx('planta'", f"tx('{esc((T.get('rubro') or p[0]).split()[0])}'"), ("tx('todas las semanas',111,", f"tx({json.dumps(p, ensure_ascii=False)}[i%3],111,"), ('[...\'FLORECE\']', "[...'VIDEOS']"),
               ('Todas las semanas</', 'Todas las semanas</'), ('data-t="Todas las semanas"', f'data-t="{esc(p[1])}"'), ('data-t="todas las semanas"', f'data-t="{esc(p[1])}"'), ('>consultorio</div>', f'>{esc(n2)}</div>'),
               ('¡Florece!', 'Tus videos'), ('data-t="Florece"', 'data-t="Tus videos"'), ('data-t="florece"', 'data-t="Tus videos"'), ("['Florece',1]", "['Tus videos',1]"), ('riego: 4 veces', esc(p[2])), ('>todas las semanas</div>', f'>{esc(p[1])}</div>')]
    for a, b in cambios: cuerpo, js = cuerpo.replace(a, b), js.replace(a, b)
    js = js.replace('function TONE(', 'function TONE0(')
    datos = {'textos': T, 'fuentes': {k: marca['fonts'][k]['family'] for k in ('display', 'body')}, 'colores': marca['colors'], 'radio': marca.get('style', {}).get('radius', 28), 'estilo': estilo}
    open(os.path.join(bd, 'index.html'), 'w', encoding='utf-8').write(
        f'<!doctype html><html lang="es"><head><meta charset="utf-8"><link rel="stylesheet" href="fonts.css"><style>{leer("bang", "_pres.css")}</style></head><body class="pz-{estilo}">{cuerpo}'
        f'<script src="data.js"></script><script src="gsap.min.js"></script><script src="kit.js"></script><script>const PRES={json.dumps(datos, ensure_ascii=False).replace("<", "")};\n{tenir(leer("bang", "_planta.js"), marca["colors"])}\n{js}\n{leer("bang", "_pres.js")}\nGO();</script></body></html>')


def hacer(wd, modo, estilo, marca, run, MSK, PY, solo_hoja=False):
    """escribe la escena y deja <wd>/sheet.jpg y, si no es solo la hoja, <wd>/video.mp4"""
    cf = os.path.join(wd, 'config.json'); cfg = json.load(open(cf, encoding='utf-8')); cfg.update(modo=modo, estilo=estilo)
    json.dump(cfg, open(cf, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    vo = json.load(open(os.path.join(wd, 'words.json'), encoding='utf-8'))
    en = lambda p: next(x['s'] for x in vo['words'] if x['w'].lower().startswith(p))
    at = ','.join(f'{x:.2f}' for x in (3.5, en('transmitir') + .5, en('oscuro') + .6, en('leer') + .6, en('transiciones') + .5, en('subtítulos') + .5, vo['beats'][5]['s'] + 1.5, en('representa') + 1))
    if modo == 'dibujo':
        preparar_dibujo(wd, estilo, marca); D = [PY, '-I', f'{MSK}/scripts/dibujo.py']
        run(D + ['pintar', wd]); run(D + ['stills', wd, f'--at={at}'], ok_fail=True)
        if not solo_hoja: run(D + ['render', wd])
    else:
        preparar_bang(wd, estilo, marca, run, MSK); D = ['node', f'{MSK}/scripts/bang.js']
        run(D + ['stills', wd, f'--at={at}'], ok_fail=True)
        if not solo_hoja: run(D + ['render', wd])
