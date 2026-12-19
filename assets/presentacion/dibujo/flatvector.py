from flatvector import FlatVector, tone
P = dict(pot='#cc736e', rim='#dd8a80', stem='#2c6e60', leaf='#347f70', leaf2='#4f9c88', dry='#b79a68', dry2='#957a50', drystem='#86704d', petal='#e8736a', petal2='#f4ad97', center='#f6cf6a', can='#5b6bb0', can2='#46559a', drop='#a9d8ee')
def lienzo(): return FlatVector(CW, CH, seed=11)
def F(c, p, k):
    m = c.poly(p); c.fill(m, P[k], lift=6)
    xs = [q[0] for q in p]; ys = [q[1] for q in p]
    if k in ('pot', 'rim', 'can'): x = (min(xs) + max(xs)) / 2 + 30; c.face(m, (x, min(ys) - 5), (x, max(ys) + 5), tone(P[k], -.18))
    elif k in ('leaf', 'leaf2', 'dry', 'dry2'): a = p[0]; b = p[len(p) // 2]; c.face(m, a, b, tone(P[k], -.15))
def L(c, p, w, k):
    if k == 'vein': return
    for a, b in zip(p[:-1], p[1:]): c.fill(c.capsule(a, b, w / 2), P[k], texture=0)
e = escena('m', 0, cam=CAM, tono='light')
@e.fondo
def _(c):
    c.backdrop('#f6d9c8'); c.stage('cielo')
    c.glow(*px(800, 640), 330, 330, '#fff3dc', rings=4, alpha=.3); c.fill(c.circle(*px(800, 640), 120), '#f6cf6a', lift=4); c.cloud(*px(230, 640), 260, colour='#fff8f0', seed=1); c.stage('sol')
    c.mountain(px(200, 800), px(-160, 1160), px(600, 1160), '#8ab5a8', snow=.2, seed=4); c.mountain(px(900, 850), px(500, 1160), px(1280, 1160), '#6fa598', snow=.2, seed=5); c.stage('montes')
    c.land(pts([(-80, 1090), (300, 1050), (760, 1100), (1180, 1060)]), '#4b9384', lift=9)
    c.pine(*px(90, 1180), 190, '#2c6e60'); c.pine(*px(190, 1200), 130, '#2c6e60'); c.round_tree(*px(980, 1190), 66, '#3b8474', seed=2)
    c.land(pts([(-80, 1240), (400, 1215), (800, 1240), (1180, 1215)]), '#efc7a0', lift=10); c.fill(c.ellipse(*px(560, 1338), 190, 20), '#d8a982', texture=0)
armar(e, um=(.03, .08))
