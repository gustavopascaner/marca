from editorial import Editorial
INK = '#26332f'
P = dict(pot='#cc736e', rim='#cc736e', stem='#1f5a4d', leaf='#347f70', leaf2='#7dbb8f', dry='#b9a27a', dry2='#a38a60', drystem='#7a6748', petal='#e2665e', petal2='#f3a692', center='#f2c14e', can='#4d8fa6', can2='#3d788e', drop='#4d8fa6')
def lienzo(): return Editorial(CW, CH, seed=2027, stock='#f6ece4')
def F(c, p, k):
    m = c.poly(p); c.fill(m, '#f6ece4', density=0) if False else None
    c.fill(m, P[k], density=.97, grain=.2)
    xs = [q[0] for q in p]; x0, x1 = min(xs), max(xs)
    c.halftone(m * np.clip((c.XX - (x0 + x1) / 2) / max(1, (x1 - x0) / 2), 0, 1), INK, cell=9, angle=.8, amount=.55); c.line(p, INK, 4, closed=True)
def L(c, p, w, k): c.line(p, INK if k == 'vein' else P[k], 3 if k == 'vein' else w, wobble=.8)
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.stage('papel')
    a = np.maximum(c.rrect(*px(190, 560), *px(890, 1500), 20), c.circle(*px(540, 760), 350)) * (c.YY < PISO + MY)
    c.fill(a, '#f4c9b8'); c.halftone(a * np.clip((c.YY - 800 - MY) / 600, 0, 1), '#cc736e', cell=12, angle=.6, amount=.45); c.stage('arco')
    m = c.poly(pts([(-80, 1300), (1180, 1288), (1180, 2050), (-80, 2050)])); c.fill(m, '#347f70'); c.halftone(m * np.clip((c.YY - 1400) / 600, 0, 1), '#123b33', cell=11, angle=.3, amount=.5)
    c.stage('piso'); c.dashes(pts([(90, 700), (150, 560), (250, 470)]), INK, 3, dash=16, gap=12); c.stars([(*px(120, 900), 15), (*px(960, 800), 16), (*px(940, 1120), 12)], INK)
armar(e, um=(.04, .12), col=('dark', 'accent2', 'accent'))
e.tono = 'dark'
