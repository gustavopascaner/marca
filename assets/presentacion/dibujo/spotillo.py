from spotillo import SpotIllustration
P = dict(pot='red', rim='red_deep', stem='green', leaf='green', leaf2='olive', dry='wood', dry2='wood_light', drystem='wood', petal='red', petal2='pink', center='mustard', can='navy', can2='blue', drop='powder')
def lienzo(): return SpotIllustration(CW, CH, seed=9)
S, OX, OY = .62, 330, 505        # la planta, más chica y a la derecha: la riega una persona
def T(p): return [((x - MX) * S + OX + MX, (y - MY) * S + OY + MY) for x, y in p]
def F(c, p, k): c.shape(T(p), P[k], wobble=.8)
def L(c, p, w, k): c.line(T(p), w * S * (1 if k != 'vein' else .9), 'paper' if k == 'vein' else P[k], taper=.15)
def persona(c, pose, **kw):
    u = 118; x, y = px(285, 1330)
    c.person(x, y, u, 1, 'stand', dict(hair_style='bob', strands=2, top='mustard', bottom='navy', shoes='paper', hand_n=('grip', -10), hand_f=None), **kw)
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.paper(); c.stage('papel'); c.shadow(*px(700, 1338), 190, 14); c.shadow(*px(285, 1338), 120, 12)
    c.window(*px(110, 430), *px(330, 640), rain=False) if False else None
    c.cat_sit(*px(960, 1332), 130, facing=-1, colour='black')
@e.capa('quieta', umbral=(.03, .08))
def _(c): persona(c, 'stand', rel=dict(elbow_n=(.15, -3.2), wrist_n=(.45, -2.5), elbow_f=(.5, -3.2), wrist_f=(.7, -2.5), head=(.2, -5.2)))
@e.capa('riega', umbral=(.03, .08))
def _(c):
    def can():
        x, y = px(455, 905)
        c.shape([(x - 45, y - 30), (x + 60, y - 30), (x + 66, y + 70), (x - 50, y + 70)], 'red'); c.shape([(x + 55, y + 10), (x + 150, y - 52), (x + 172, y - 30), (x + 60, y + 48)], 'red'); c.line([(x - 44, y - 25), (x - 10, y - 75), (x + 52, y - 28)], 9, 'red', taper=0)
    persona(c, 'stand', hooks=dict(hand_near=can), rel=dict(elbow_n=(.6, -3.5), wrist_n=(1.28, -3.95), elbow_f=(.55, -3.3), wrist_f=(.8, -2.7), head=(.28, -5.2)))
@e.capa('regadera')
def _(c): c.dot(*px(5, 5), 2, 'paper')
def _g(c, k):
    for x, y in [(632, 900), (655, 950), (640, 1000), (668, 1050), (648, 1100)]: c.shape(pts(gota_pts(x + 8 * k, y + 24 * k, 10)), 'powder')
@e.capa('gotas0')
def _(c): _g(c, 0)
@e.capa('gotas1')
def _(c): _g(c, 1)
armar(e, um=(.03, .09), col=('dark', 'accent2', 'accent'))
e.claves('quieta', [(.4, 'final'), (6.15, -1), (8.15, 'final')], .3)
e.claves('riega', [(6.1, 'final'), (8.2, -1)], .3)
