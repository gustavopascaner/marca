from popart import PopSilkscreen, Panel, HOT_PINK, PINK, RED, ORANGE, LEMON, YELLOW, LIME, TURQUOISE, SKY, BLUE, ULTRA, WHITE
PAL = [dict(bg=HOT_PINK, pot=YELLOW, leaf=TURQUOISE, dry=ORANGE, petal=LEMON, can=BLUE), dict(bg=TURQUOISE, pot=RED, leaf=LEMON, dry=WHITE, petal=HOT_PINK, can=ULTRA),
       dict(bg=LEMON, pot=BLUE, leaf='#2ccf74', dry=ORANGE, petal=RED, can=HOT_PINK), dict(bg=ULTRA, pot=ORANGE, leaf=LIME, dry=SKY, petal=PINK, can=YELLOW)]
FAM = dict(pot='pot', rim='pot', stem='leaf', leaf='leaf', leaf2='leaf', dry='dry', dry2='dry', drystem='dry', petal='petal', petal2='petal', center='pot', can='can', can2='can', drop='can')
def lienzo():
    c = PopSilkscreen(CW, CH, seed=15); c.canvas(); X = [60, 548]; Y = [375, 975]
    c.panels = [Panel(c, j * 2 + i, *map(int, px(X[i], Y[j])), *map(int, px(X[i] + 472, Y[j] + 585)), 18, (.5, .53), .5) for j in range(2) for i in range(2)]; return c
BUF = []
def U_(p): return [((x - MX - 585) / 575, (y - MY - 800) / 575) for x, y in p]
def F(c, p, k): BUF.append((FAM[k], U_(p), None))
def L(c, p, w, k): BUF.append((None if k == 'vein' else FAM[k], U_(p), w / 575))
def st(c, n): pass
def _w(fn):
    def g(c):
        BUF.clear(); fn(c)
        for i, p in enumerate(c.panels):
            col, solid = {}, p.blank()
            for f, q, w in BUF:
                m = p.stroke(q, w) if w else p.shape(q, smooth=False)
                if f: col[f] = np.maximum(col.get(f, 0), m)
                solid = np.maximum(solid, p.stroke(q, .009, smooth=False) if w is None or f is None else 0)
                if w is None: solid = np.maximum(solid, p.stroke(q + [q[0]], .011, smooth=False))
            for f, m in col.items(): c.paint(p, m, PAL[i][f], drift=((-5, 4), (5, -4), (4, 5), (-4, -4))[i])
            c.key(p, np.clip(solid, 0, 1), shift=((3, -3), (-4, 3), (4, 3), (-3, -4))[i], flood=.1)
    return g
maceta, sana, seca, flores, regadera = map(_w, (maceta, sana, seca, flores, regadera))
_g = gotas
def gotas(c, k): _w(lambda c: _g(c, k))(c)
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.stage('tela')
    for i, p in enumerate(c.panels): c.ground(p, PAL[i]['bg'], direction=4 * i - 6)
armar(e, um=(.05, .14), bal=False, yt=235)
e.claves('sana', [(.75, 'final'), (4.65, -1), (7.35, 'final')], .4); e.claves('flores', [(8.2, 'final')], .3)
