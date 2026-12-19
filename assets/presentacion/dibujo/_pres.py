# ===== presentación de marca: la escena del estilo, con los tiempos de la locución y los datos de la marca encima =====
import kit as _K
from PIL import ImageDraw as _ID
T_ = _K.CFG['textos']
NOM, RUB, FRA = T_['nombre'], T_.get('rubro', ''), T_['frase']
B3, B4, B5, B6, B7 = (B(x).s for x in ('b03', 'b04', 'b05', 'b06', 'b07'))
tX = lambda p, d=0.: w(p, d)


def _mz(a, b, t):
    A, Bb = hexc(a), hexc(b)
    return '#' + ''.join(f'{int(round(float(v) * 255)):02x}' for v in A + (Bb - A) * t)


def _comic(h):
    r, g, b = (float(v) for v in hexc(h)); k = 1 - max(r, g, b); z = max(r, g, b) or 1
    return (round(1 - r / z, 2), round(1 - g / z, 2), round(1 - b / z, 2), round(k * .8, 2))


def _marca(G):
    """los estilos que nombran sus colores (en vez de escribirlos) toman los de la marca"""
    D, Li, A, A2, M = (COL[k] for k in ('dark', 'light', 'accent', 'accent2', 'mute'))
    roles = dict(pot=A2, rim=_mz(A2, D, .15), stem=_mz(A, D, .3), leaf=A, leaf2=_mz(A, Li, .35), petal=A2, petal2=_mz(A2, Li, .4))
    est = _K.CFG['estilo']; P = G.get('P')
    if est in ('spotillo', 'grainbook', 'crayon'): P.update(roles)
    elif est == 'comic':
        P.update({k: _comic(v) for k, v in roles.items()})
        G.update(YELLOW=_comic(_mz(A2, Li, .72)), GOLD=_comic(_mz(A2, Li, .5)), LIGHT_BLUE=_comic(_mz(A, Li, .7)))
    elif est == 'constructivism':
        C_ = G['Constructivism']; G['lienzo'] = lambda: C_(CW, CH, seed=26, misreg=2, red=A, black=D)
    elif est == 'chalk': P.update({k: _mz(v, '#ffffff', .55) for k, v in roles.items()})
    elif est == 'newscollage': P.update(petal=A, petal2="#f3ead8"); G["RED"] = A2
    elif est == 'popart':
        cl = lambda c: _mz(c, '#ffffff', .25)
        G['PAL'][:] = [dict(bg=A, pot=A2, leaf=Li, dry=M, petal=A2, can=D), dict(bg=A2, pot=A, leaf=Li, dry=Li, petal=A, can=D),
                       dict(bg=cl(A2), pot=D, leaf=A, dry=D, petal=Li, can=A), dict(bg=D, pot=A2, leaf=cl(A), dry=M, petal=A2, can=Li)]


class _Rec:
    """junta lo que declara la plantilla del estilo (fondo, capas propias, tono) sin ponerle los tiempos de la muestra"""
    def __init__(s, tono): s.__dict__.update(real=None, tono=tono, capas=[], fn=None)
    def __setattr__(s, n, v):                                # algunas plantillas fijan el tono después de armar
        s.__dict__[n] = v
        if n == 'tono' and s.real: s.real.tono = v
    def fondo(s, fn): s.fn = fn; return fn
    def capa(s, nombre, **k): return lambda fn: (s.capas.append((nombre, fn, k)), fn)[1]
    def __getattr__(s, n): return lambda *a, **k: None       # claves, desde, rotulo… de la muestra: no van


def escena(nombre, inicio, fin=None, cam=None, tono='light', **k):
    return _Rec(tono)


def armar(r, um=(.035, .11), bal=True, rot=True, col=('dark', 'accent2', 'accent'), yt=250, per=.16, extra=()):
    G = globals(); est = _K.CFG['estilo']
    cam = [(0, 1.0, 0, 0), (B3, 1.04, 0, 10), (B5, 1.0, 0, 0), (B6, 1.0, 0, 5), (B7, 1.04, 0, 10), (TOTAL, 1.07, 0, 18)]
    e = _K.escena('m', 0, cam=cam, tono=r.tono); r.real = e
    e.fondo(r.fn)
    prop = {n: (fn, k) for n, fn, k in r.capas if n not in ('splash', 'curva', 't1', 't2', 't3')}
    for n, (fn, k) in prop.items(): e.capa(n, **k)(fn)
    b = dict(pivote=(540, 1005)); hay = set(prop)
    sw = lambda g, p, f=0: (g, p, f) if bal else None
    if 'maceta' not in hay: e.capa('maceta', umbral=um)(lambda c: G['maceta'](c))
    e.capa('sana', umbral=um, balanceo=sw(.9, 3.2), **b)(lambda c: G['sana'](c))
    e.capa('seca', umbral=um, balanceo=sw(.25, 5), **b)(lambda c: G['seca'](c))
    e.capa('viva', umbral=um, balanceo=sw(.9, 3.2), **b)(lambda c: G['sana'](c))
    e.capa('flores', umbral=um, balanceo=sw(.9, 3.2), **b)(lambda c: G['flores'](c))
    if 'regadera' not in hay: e.capa('regadera', umbral=um, prof=1.1, pivote=(900, 430), balanceo=sw(2.2, 1.3))(lambda c: G['regadera'](c))
    if 'gotas0' not in hay:
        e.capa('gotas0', umbral=um)(lambda c: G['gotas'](c, 0)); e.capa('gotas1', umbral=um)(lambda c: G['gotas'](c, 1))
    # la planta crece con el saludo; durante «cómo se mueve todo» se riega; florece en «tus videos» y queda así
    e.pintando('fondo', 0, .8, .35)
    e.claves('maceta', [(.5, 'final')], .4)
    sec, riego = B4 + .3, B5 + .5                        # se seca detrás de las placas de color y tipografía
    e._c('sana').spec = ('pintando', 1.0, 3.2, .5, sec, .5)
    e.claves('seca', [(sec, 'final'), (B6 - .7, -1)], .6)
    e.claves('viva', [(B6 - .8, 'final')], .6)
    e.pintando('flores', B6 + .2, B6 + .9, .35)
    if est != 'spotillo': e.claves('regadera', [(riego - .4, 'final'), (B6 - .3, -1)], .35)
    e.ciclo(['gotas0', 'gotas1'], riego, per, B6 - .4)
    if 'quieta' in hay:
        e.claves('quieta', [(.6, 'final'), (riego - .45, -1), (B6 - .3, 'final')], .3); e.claves('riega', [(riego - .5, 'final'), (B6 - .25, -1)], .3)
    _textos(col[0])


# ---------------------------------------------------------------- lo que va encima: textos, paleta y tipografías
_OV = []          # [(desde, hasta, función(d, t, a, escala))]


def _ancho(d, s, kind, size, esc):
    f, up = _K.fuente(kind, size * esc); return d.textlength(s.upper() if up else s, font=f) / esc


def _t(d, s, x, y, kind, size, color, a, esc, mx=940, anchor='mm'):
    n = _ancho(d, s, kind, size, esc)
    if n > mx: size = size * mx / n
    f, up = _K.fuente(kind, size * esc)
    d.text((x * esc, y * esc), s.upper() if up else s, font=f, fill=_K._col(color) + (int(255 * a),), anchor=anchor)


def _lineas(d, s, kind, size, mx, esc):
    out, cur = [], ''
    for p in s.split():
        q = (cur + ' ' + p).strip()
        if cur and _ancho(d, q, kind, size, esc) > mx: out.append(cur); cur = p
        else: cur = q
    return out + [cur]


def _sobre(c):
    return 'dark' if _K.hexc(COL[c])[:3] @ np.array([.3, .59, .11]) > .5 else 'light'


def _textos(tinta):
    R = min(60, int((_K.BRAND.get('style') or {}).get('radius', 28) * 1.1))
    ent = lambda t, a, b, d=.45: ease((t - a) / d) * ease((b - t) / .3)

    z = .78 if _K.CFG['estilo'] == 'popart' else 1          # el pop art deja menos aire arriba

    def nombre(d, t, a, esc):
        n = [x for x in NOM if x]
        for i, s in enumerate(n): k = ease((t - .7 - i * .25) / .5) * a; _t(d, s, 540, 175 * (z + .04 * (z < 1)) + i * 106 * z + (1 - k) * 26, 'display', 108 * z, tinta if i == 0 else tinta, k, esc)
        if RUB: k = ease((t - tX('identidad')) / .5) * a; _t(d, RUB, 540, 175 * (z + .04 * (z < 1)) + len(n) * 106 * z - 14 * z, 'bold', 44 * (z + .1 * (z < 1)), tinta, k, esc)
    _OV.append((.6, B('b02').s - .1, nombre))

    def frase(d, t, a, esc):
        for i, s in enumerate(FRA):
            k = ease((t - B('b02').s - .2 - i * .9) / .5) * a; _t(d, s, 540, 170 * z + i * 88 * z + (1 - k) * 22, 'display', 80 * z, tinta, k, esc)
    _OV.append((B('b02').s, B3 - .1, frase))

    def paleta(d, t, a, esc):
        y = 250
        for c, nom, at, h in (('accent', 'Principal', tX('colores'), 400), ('accent2', 'Acento', tX('acento'), 290), ('light', 'Fondo claro', tX('claro'), 240), ('dark', 'Fondo oscuro', tX('oscuro'), 240)):
            k = eo((t - at + .1) / .45); vis = min(1, k * 2) * a
            if k > 0:
                w_ = 860 * (.75 + .25 * k); x0 = 110
                d.rounded_rectangle([x0 * esc, y * esc, (x0 + w_) * esc, (y + h) * esc], R * esc, fill=_K._col(c) + (int(255 * vis),), outline=_K._col(_sobre(c)) + (int(70 * vis),), width=max(1, int(3 * esc)))
                ink = _sobre(c); _t(d, nom, x0 + 44, y + h - 50, 'display', 64 if h > 300 else 54, ink, vis, esc, 480, 'lm'); _t(d, COL[c].upper(), x0 + w_ - 44, y + h - 48, 'mono', 34, ink, vis, esc, 300, 'rm')
            y += h + 22
    _OV.append((B3, B4 - .05, paleta))

    def tipos(d, t, a, esc):
        F_ = _K.BRAND['fonts']; k = eo((t - B4) / .5) * a; y0 = 250 + (1 - k) * 60
        d.rounded_rectangle([90 * esc, y0 * esc, 990 * esc, (y0 + 1230) * esc], R * esc, fill=_K._col('light') + (int(250 * k),))
        a0 = ease((t - B4 - .15) / .5) * a; a1 = ease((t - tX('títulos') + .2) / .5) * a; a2 = ease((t - tX('leer') + .7) / .5) * a
        _t(d, 'Títulos: ' + F_['display']['family'], 150, y0 + 84, 'mono', 32, 'mute', a0, esc, 780, 'lm')
        _t(d, 'Aa', 150, y0 + 255, 'display', 270, 'accent', a0, esc, 780, 'lm')
        for i, s in enumerate(_lineas(d, T_['titulo'], 'display', 82, 780, esc)[:3]): _t(d, s, 150, y0 + 450 + i * 88, 'display', 82, 'dark', a1, esc, 780, 'lm')
        d.line((150 * esc, (y0 + 730) * esc, (150 + 780 * a2) * esc, (y0 + 730) * esc), fill=_K._col('mute') + (int(120 * a2),), width=max(1, int(4 * esc)))
        _t(d, 'Lectura: ' + F_['body']['family'], 150, y0 + 800, 'mono', 32, 'mute', a2, esc, 780, 'lm')
        for i, s in enumerate(_lineas(d, T_['cuerpo'], 'body', 46, 780, esc)[:5]): _t(d, s, 150, y0 + 880 + i * 62, 'body', 46, 'dark', a2, esc, 780, 'lm')
    _OV.append((B4, B5 - .05, tipos))

    ps = [(T_['pilares'][i], tX(p)) for i, p in enumerate(('transiciones', 'resaltados', 'subtítulos'))]
    for i, (s, at) in enumerate(ps):
        fin = ps[i + 1][1] - .05 if i < 2 else B6 - .05
        _OV.append((at - .1, fin, lambda d, t, a, esc, s=s: [_t(d, x, 540 if est_c() else 60, 215 + j * 100, 'display', 92, tinta, a, esc, 620 if not est_c() else 900, 'mm' if est_c() else 'lm') for j, x in enumerate(_lineas(d, s, 'display', 92, 620 if not est_c() else 900, esc)[:3])]))
    _OV.append((B6 + .15, B7 - .1, lambda d, t, a, esc: _t(d, 'Tus videos', 540, 240, 'display', 150, tinta, a, esc)))

    def opina(d, t, a, esc):
        for i, (s, at) in enumerate((('¿Qué te gusta?', tX('gusta')), ('¿Qué cambiarías?', tX('cambiarías')), ('¿Te representa?', tX('representa')))):
            k = eo((t - at + .1) / .4); v = min(1, k * 2) * a
            if k <= 0: continue
            y = 1010 + i * 150 + (1 - k) * 40; c = ('accent', 'accent2', 'dark')[i]
            d.rounded_rectangle([150 * esc, y * esc, 930 * esc, (y + 126) * esc], min(63, R * 1.4) * esc, fill=_K._col(c) + (int(255 * v),)); _t(d, s, 540, y + 62, 'bold', 56, _sobre(c), v, esc, 700)
    _OV.append((tX('gusta') - .2, TOTAL + 1, opina))
    _OV.append((B7 + .1, TOTAL + 1, lambda d, t, a, esc: _t(d, '¿Qué te parece?', 540, 240, 'display', 112, tinta, a, esc)))

    def pintar(d, t, escala, info, _o=_K._rotulos):
        for a0, a1, fn in _OV:
            if a0 <= t < a1:
                a = ease((t - a0) / .3) * (ease((a1 - t) / .25) if a1 < TOTAL else 1)
                if a > 0: fn(d, t, a, escala)
    _K._rotulos = pintar

    def subs(d, t, escala, _o=_K._subtitulos):
        # la palabra que suena va en el color de acento: si casi no se ve sobre el fondo (principal u oscuro), se aclara
        if _K.tono_en(t) in ('dark', 'accent') and _contraste(COL['accent2'], COL['accent']) < 3:
            antes = COL['accent2']; COL['accent2'] = _mz(antes, COL['light'], .6); _o(d, t, escala); COL['accent2'] = antes
        else: _o(d, t, escala)
    _K._subtitulos = subs


def _contraste(a, b):
    L = []
    for h in (a, b):
        v = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in (float(c) for c in hexc(h))]; L.append(.2126 * v[0] + .7152 * v[1] + .0722 * v[2])
    return (max(L) + .05) / (min(L) + .05)


est_c = lambda: _K.CFG['estilo'] in ('spotillo', 'isometric')       # la regadera no ocupa la esquina del título
