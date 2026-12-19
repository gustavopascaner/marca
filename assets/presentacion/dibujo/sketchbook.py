from sketchbook import Sketchbook
P = dict(pot='#cc736e', rim='#cc736e', leaf='#347f70', leaf2='#7fb08d', dry='#c3a873', dry2='#a88c5c', petal='#d9605f', petal2='#ee9f8c', center='#e3ac3e', can='#6f9fba', can2='#6f9fba', drop='#5f9fc6')
def lienzo(): return Sketchbook(CW, CH, seed=11)
def F(c, p, k):
    m = c.poly(p); c.tint(m, P[k], angle=50, strength=.9, grain=.5, shift=(5, -4)); c.contour(p, smooth=False, width=3.2)
def L(c, p, w, k):
    if k == 'vein': c.ink(p, 2)
    else:
        c.ink([(x - w * .3, y) for x, y in p], 3); c.ink([(x + w * .3, y) for x, y in p], 3)
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.paper(); c.stage('papel')
    for a in ([(130, 480), (130, 1000)], [(130, 480), (390, 478)], [(130, 1000), (330, 1000)], [(118, 468), (118, 1012)], [(118, 468), (400, 466)], [(130, 740), (330, 742)], [(262, 480), (262, 1000)]): c.ink(pts(a), 2.6, smooth=False)
    c.tree(*px(195, 990), 300, colour='forest', width=2.2) if False else None
    c.ink(pts([(-40, 1332), (300, 1328), (800, 1334), (1120, 1328)]), 3)
    c.stage('cuarto')
    mx = pts([(850, 1225), (960, 1225), (950, 1328), (862, 1328)]); c.tint(c.poly(mx), '#e8b96a', angle=40); c.contour(mx, smooth=False, width=3)
    c.contour(pts(circ(972, 1272, 26, 30)), width=3); c.steam(*px(900, 1205), 120, width=2.4)
    for k in range(3):
        b = pts([(150 + k * 8, 1328 - k * 34), (345 - k * 14, 1328 - k * 34), (345 - k * 14, 1296 - k * 34), (150 + k * 8, 1296 - k * 34)]); c.tint(c.poly(b), ['#347f70', '#f0c9b8', '#cc736e'][k], angle=10); c.contour(b, smooth=False, width=2.8)
armar(e, um=(.04, .12))
