# ===== geometría común de las muestras (coordenadas de cuadro 1080×1920) =====
from kit import *
import numpy as np
BX, BY = 540, 1005           # boca de la maceta
PISO = 1330


def _sp(P, n=14):
    from core import spline
    return [tuple(map(float, p)) for p in spline(P, n)]


def hoja_pts(x, y, ang, L, W, n=16):
    """hoja con punta: base en (x,y), apunta a `ang` (rad, pantalla)"""
    t = np.linspace(0, 1, n)
    a = np.sin(np.pi * t ** .8) * W / 2
    u = np.concatenate([t, t[::-1][1:-1]]) * L
    v = np.concatenate([a, -a[::-1][1:-1]])
    c, s = np.cos(ang), np.sin(ang)
    return [(x + p * c - q * s, y + p * s + q * c) for p, q in zip(u, v)]


def circ(x, y, r, ry=None, n=40):
    ry = ry or r
    return [(x + r * np.cos(a), y + ry * np.sin(a)) for a in np.linspace(0, 2 * np.pi, n, endpoint=False)]


POT = [(400, 1065), (680, 1065), (640, PISO), (440, PISO)]
RIM = [(375, 1000), (705, 1000), (705, 1072), (375, 1072)]
# tallos: control points desde la boca
TALLOS = [[(540, 1005), (530, 860), (545, 700), (540, 560)],
          [(528, 1005), (490, 900), (420, 800), (340, 720)],
          [(552, 1005), (590, 900), (660, 800), (740, 710)]]
SECOS = [[(540, 1005), (528, 900), (560, 800), (640, 770), (690, 850)],
         [(528, 1005), (480, 910), (400, 880), (330, 930), (300, 1010)],
         [(552, 1005), (600, 930), (680, 920), (750, 980), (775, 1060)]]
HOJAS = [(535, 850, -2.65, 150, 74), (540, 780, -.45, 150, 74), (543, 680, -2.6, 130, 64), (541, 610, -.6, 120, 60),
         (475, 880, -2.95, 130, 62), (430, 812, -1.7, 130, 62), (340, 720, -2.5, 130, 62),
         (605, 880, -.2, 130, 62), (655, 806, -1.45, 130, 62), (740, 710, -.65, 130, 62), (540, 560, -1.57, 130, 62)]
HSECAS = [(690, 850, 1.75, 115, 42), (560, 805, 1.2, 105, 38), (300, 1010, 1.8, 115, 42), (400, 882, 1.4, 105, 38),
          (775, 1060, 1.5, 115, 42), (680, 922, 1.9, 105, 38), (528, 900, 2.2, 95, 36)]
CAIDAS = [(250, 1318, .1, 100, 34), (790, 1322, 3.0, 100, 34)]
FLORES = [(540, 470, 92), (265, 640, 78), (815, 635, 78), (415, 590, 58), (672, 575, 58)]
# regadera (arriba a la derecha, pico hacia la planta)
CAN = [(800, 330), (1000, 330), (1015, 520), (785, 520)]
PICO = [(795, 480), (700, 400), (655, 385), (640, 420), (690, 440), (790, 515)]
ASA = [(850, 335), (860, 235), (960, 235), (985, 335)]
GOTAS = [[(640, 470), (600, 545), (660, 620), (560, 660), (625, 745)], [(620, 500), (665, 560), (585, 610), (640, 690), (560, 780)]]


def gota_pts(x, y, r=17):
    a = np.linspace(-.25 * np.pi, 1.25 * np.pi, 16)
    return [(x, y - 2.2 * r)] + [(x + r * np.cos(b), y + r * np.sin(b)) for b in a]


def petalos(x, y, r, n=6, rot=0.):
    return [hoja_pts(x, y, rot + k * 2 * np.pi / n, r, r * .62, 12) for k in range(n)]


def maceta(c):
    F(c, pts(POT), 'pot'); F(c, pts(RIM), 'rim')


def sana(c):
    for P in TALLOS: L(c, pts(_sp(P)), 13, 'stem')
    st(c, 'tallos')
    for i, h in enumerate(HOJAS):
        F(c, pts(hoja_pts(*h)), 'leaf' if i % 2 else 'leaf2')
        x, y, a, l, _ = h
        L(c, pts([(x + np.cos(a) * l * k, y + np.sin(a) * l * k) for k in (.08, .4, .82)]), 4, 'vein')
        if i in (3, 6): st(c, f'hojas{i}')


def seca(c):
    for P in SECOS: L(c, pts(_sp(P)), 10, 'drystem')
    for i, h in enumerate(HSECAS + CAIDAS):
        F(c, pts(hoja_pts(*h)), 'dry' if i % 2 else 'dry2')


def flores(c):
    for i, (x, y, r) in enumerate(FLORES):
        if i > 2: L(c, pts(_sp([(540, 800), ((540 + x) / 2, 730), (x, y)])), 9, 'stem')
        for p in petalos(x, y, r, 6, i * .4): F(c, pts(p), 'petal' if i % 2 == 0 else 'petal2')
        F(c, pts(circ(x, y, r * .3)), 'center')
        if i in (0, 2): st(c, f'f{i}')


def regadera(c):
    L(c, pts(_sp(ASA)), 20, 'can2')
    F(c, pts(PICO), 'can2'); F(c, pts(CAN), 'can')


def gotas(c, k):
    for x, y in GOTAS[k]: F(c, pts(gota_pts(x, y)), 'drop')


def st(c, n):
    c.stage(n)


def armar(e, um=(0.035, 0.11), extra=(), bal=True, rot=True, col=('dark', 'accent2', 'accent'), yt=250, per=.16):
    """capas y tiempos comunes a todas las muestras"""
    G = globals()
    if not any(c.nombre == 'maceta' for c in e.capas):
        e.capa('maceta', umbral=um)(lambda c: G['maceta'](c))
    b = dict(pivote=(540, 1005))
    have = [c.nombre for c in e.capas]
    if 'sana' not in have: e.capa('sana', umbral=um, balanceo=(.9, 3.2, 0) if bal else None, **b)(lambda c: G['sana'](c))
    if 'seca' not in have: e.capa('seca', umbral=um, balanceo=(.25, 5, 0) if bal else None, **b)(lambda c: G['seca'](c))
    if 'flores' not in have: e.capa('flores', umbral=um, balanceo=(.9, 3.2, 0) if bal else None, **b)(lambda c: G['flores'](c))
    if 'regadera' not in have: e.capa('regadera', umbral=um, prof=1.1, pivote=(900, 430), balanceo=(2.2, 1.3, 0) if bal else None)(lambda c: G['regadera'](c))
    if 'gotas0' not in have:
        e.capa('gotas0', umbral=um)(lambda c: G['gotas'](c, 0)); e.capa('gotas1', umbral=um)(lambda c: G['gotas'](c, 1))
    tiempos(e, rot, col, yt, per)


def tiempos(e, rot=True, col=('dark', 'accent2', 'accent'), yt=250, per=.16):
    e.pintando('fondo', 0, .6, .3)
    e.claves('maceta', [(.35, 'final')], .4)
    n = {c.nombre for c in e.capas}
    e.claves('sana', [(.75, 0), (1.2, 1), (1.6, 2), (2.0, 'final'), (4.65, -1), (7.35, 'final')], .5)
    e.claves('seca', [(4.6, 'final'), (7.4, -1)], .7)
    e.claves('flores', [(8.05, 0), (8.3, 1), (8.6, 'final')], .35)
    e.claves('regadera', [(6.2, 'final'), (8.2, -1)], .35)
    e.ciclo(['gotas0', 'gotas1'], 6.6, per, 8.1)
    if rot:
        e.rotulo('Tu consultorio', .5, 2.75, y=yt, size=104, fuente='display', col=col[0])
        e.rotulo('Se seca', 4.65, 6.0, y=yt, size=130, fuente='display', col=col[1])
        e.rotulo('Florece', 8.25, None, y=yt, size=150, fuente='display', col=col[2])


CAM = [(0, 1.0, 0, 0), (3.2, 1.03, 0, 10), (5.2, 1.07, 0, -10), (6.4, 1.0, 0, 5), (8.2, 1.0, 0, 5), (10.8, 1.05, 0, 15)]
