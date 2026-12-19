from comic import ComicCover, YELLOW, ORANGE, RED, PINK, BLUE, LIGHT_BLUE, WHITE, TAN, BROWN, GOLD, SKIN
GR, GL = (.75, 0, .9, 0), (.4, 0, .85, 0)
P = dict(pot=ORANGE, rim=RED, stem=GR, leaf=GR, leaf2=GL, dry=TAN, dry2=TAN, drystem=BROWN, petal=RED, petal2=PINK, center=YELLOW, can=BLUE, can2=BLUE, drop=LIGHT_BLUE)
def lienzo(): return ComicCover(CW, CH, seed=40, screen=10, misreg=3.5)
def F(c, p, k): c.part(p, P[k], width=7 if k in ('pot', 'rim', 'can') else 5)
def L(c, p, w, k):
    if k == 'vein': c.brush(p, 5)
    else: c.part(c.tube_pts(p, [w * 1.25] * len(p)), P[k], width=4)
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.paper(); c.stage('papel', plates='')
    c.flat(pts([(-90, -120), (1190, -120), (1190, 1310), (-90, 1310)]), YELLOW)
    cx, cy = px(540, 800)
    for k in range(18):
        a, b = k * np.pi / 9, k * np.pi / 9 + np.pi / 18; c.flat([(cx, cy), (cx + 1900 * np.cos(a), cy + 1900 * np.sin(a)), (cx + 1900 * np.cos(b), cy + 1900 * np.sin(b))], GOLD)
    c.flat(pts([(-90, 1300), (1190, 1300), (1190, 2060), (-90, 2060)]), LIGHT_BLUE); c.edge(pts([(-90, 1300), (1190, 1300)]), 7); c.stage('rayos')
    c.hatch(pts(circ(575, 1350, 240, 24)), angle=-20, spacing=10, width=4)
@e.capa('splash', umbral=(.06, .16))
def _(c): c.sfx('¡SPLASH!', *px(300, 560), size=150, colour=LIGHT_BLUE, shade=BLUE, rot=10, width=8)
armar(e, um=(.06, .16), col=('dark', 'dark', 'accent'))
e.claves('splash', [(6.75, 'final'), (8.1, -1)], .15)
