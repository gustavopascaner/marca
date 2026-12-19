from crayon import Crayon, COLOURS as K
P = dict(pot=K['orange'], rim=K['scarlet'], stem=K['darkgreen'], leaf=K['green'], leaf2=K['yellowgreen'], dry=K['tan'], dry2=K['brown'], drystem=K['brown'], petal=K['red'], petal2=K['pink'], center=K['yellow'], can=K['blue'], can2=K['navy'], drop=K['sky'])
def lienzo(): return Crayon(CW, CH, seed=11)
def F(c, p, k):
    m = c.mask(p); big = k in ('pot', 'rim', 'can')
    c.scribble(m, P[k], angle=30, width=18 if big else 13, density=.95, pressure=.95, mess=.25); c.line(p, P[k] if big else (K['darkgreen'] if 'leaf' in k else P[k]), width=8, closed=True, pressure=1)
def L(c, p, w, k): k != 'vein' and c.line(p, P[k], width=w * 1.1, pressure=1)
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.paper(); c.stage('papel')
    c.scribble(c.mask(pts([(-80, -100), (1180, -100), (1180, 165), (-80, 165)])), K['sky'], angle=4, width=24, density=.6, pressure=.6)
    for i, col in enumerate(['red', 'orange', 'yellow', 'green', 'blue']): c.follow(pts([(960 + (250 - i * 26) * np.cos(a), 1000 - (330 - i * 28) * np.sin(a)) for a in np.linspace(0.05, 3.1, 30)]), K[col], width=24, passes=2)
    x, y = px(130, 560); s = c.circle(x, y, 80); c.loops(c.mask(s), K['yellow'], density=.9); c.line(s, K['orange'], closed=True)
    for a in np.linspace(0, 2 * np.pi, 11, endpoint=False): c.line([(x + np.cos(a) * 100, y + np.sin(a) * 100), (x + np.cos(a) * 145, y + np.sin(a) * 145)], K['orange'], width=9)
    c.stage('cielo')
    h = pts([(40, 1090), (250, 1090), (250, 1310), (40, 1310)]); c.scribble(c.mask(h), K['peach'], angle=80, density=.7); c.line(h, K['brown'], closed=True)
    r = pts([(15, 1092), (275, 1092), (145, 960)]); c.scribble(c.mask(r), K['red'], angle=10, density=.85); c.line(r, K['carmine'], closed=True)
    d = pts([(115, 1310), (175, 1310), (175, 1205), (115, 1205)]); c.scribble(c.mask(d), K['brown'], density=.8); c.line(d, K['brown'], closed=True); c.stage('casa')
    c.scribble(c.mask(pts([(-80, 1318), (1180, 1318), (1180, 1500), (-80, 1500)])), K['green'], angle=80, width=22, density=.75)
    for k in range(24): q = -20 + k * 46; c.line(pts([(q, 1345), (q + 12, 1300), (q + 22, 1345)]), K['darkgreen'], width=7)
armar(e, um=(.05, .14))
