from constructivism import Constructivism
PL = dict(pot='red', rim='black', stem='black', leaf='black', leaf2='black', dry=.35, dry2=.5, drystem='black', petal='red', petal2='red', center='paper', can='black', can2='black', drop='red', vein='paper')
def lienzo(): return Constructivism(CW, CH, seed=26, misreg=2)
def _ink(c, m, k):
    c.knock(m); v = PL[k]
    if isinstance(v, float): c.tint(m, 'black', v, cell=9)
    elif v != 'paper': c.ink(m, v)
def F(c, p, k):
    from core import polygon_mask
    q = np.asarray(p); z = q.mean(0); c.knock(c.poly(list(map(tuple, z + (q - z) * 1.09)))); _ink(c, c.poly(p), k)
    if k == 'pot': c.tint(c.poly(p) * (c.XX > z[0] + 30) if hasattr(c, 'XX') else c.poly(p), 'black', .45, cell=9)
def L(c, p, w, k):
    m = np.maximum.reduce([c.bar(*a, *b, w) for a, b in zip(p[:-1:2] if len(p) > 4 else p[:-1], (p[2::2] if len(p) > 4 else p[1:]))]); _ink(c, m, k)
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.paper(); c.stage('papel')
    c.ink(c.circle(*px(690, 720), 330), 'red'); c.stage('sol')
    c.ink(c.bar(*px(-200, 1560), *px(1300, 1180), 150), 'black', knock=c.bar(*px(-200, 1560), *px(1300, 1180), 150)) if False else None
    c.ink(c.poly(pts([(-90, 1334), (1190, 1334), (1190, 1400), (-90, 1400)])), 'black'); c.ink(c.poly(pts([(-90, 1412), (1190, 1412), (1190, 1430), (-90, 1430)])), 'red')
    c.ink(c.wedge(px(60, 480), -58, 5, 900), 'black'); c.stage('cuñas')
    for k in range(4): c.ink(c.bar(*px(760 + k * 60, 1330), *px(1180, 1000 + k * 95), 18), 'black')
    c.age(folds=(1, 1), pins=False)
armar(e, um=(.06, .16), col=('dark', 'dark', '#c8342c'))
