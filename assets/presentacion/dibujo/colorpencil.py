from colorpencil import ColorPencil
P = dict(pot='#cf7f70', rim='#c06a60', stem='#4b8a6c', leaf='#4a967e', leaf2='#7db592', dry='#c2a876', dry2='#a98d60', drystem='#957b58', petal='#e57373', petal2='#f0a08e', center='#eeb84c', can='#79a9c4', can2='#5f91b0', drop='#6fb0d8')
D_ = dict(pot='#9a4f48', rim='#9a4f48', leaf='#2c6252', leaf2='#3f7a62', dry='#7c6540', dry2='#7c6540', petal='#b0484c', petal2='#c8685c', center='#b9812a', can='#3f6b86', can2='#3f6b86', drop='#3a7ba0')
def lienzo(): return ColorPencil(CW, CH, seed=327)
def F(c, p, k):
    m = c.mask_poly(p); c.hatch(m, P[k], pressure=.85, angle=.8, spacing=4, edge_fade=3); c.shade(m, D_[k], pressure=.3, angle=2.2); c.outline(p, D_[k], 3, .75)
def L(c, p, w, k):
    if k == 'vein': c.line(p, '#2c6252', 2, .5)
    else:
        for d in (-.28, 0, .28): c.line([(x + d * w, y) for x, y in p], P[k], w * .42, .95)
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.paper(); c.stage('papel')
    c.hatch(c.mask_ellipse(*px(540, 760), 470, 560, feather=60), '#fbe3b0', pressure=.5, angle=.8, spacing=6, edge_fade=80)
    c.stage('luz')
    c.hatch(c.mask_poly(pts([(-80, 1285), (1180, 1270), (1180, 2050), (-80, 2050)]), feather=5), '#eebfae', pressure=.55, angle=.15, spacing=6, length=(60, 160), edge_fade=0)
    c.line(pts([(-80, 1287), (540, 1276), (1180, 1272)]), '#9a6a5a', 2.4, .5)
    c.hatch(c.mask_ellipse(*px(560, 1345), 220, 28, feather=10), '#a8786c', pressure=.6, angle=.1, spacing=5)
    c.hatch(c.mask_poly(pts([(845, 1180), (985, 1180), (970, 1330), (860, 1330)])), '#f3e1c6', pressure=.8, angle=.5, spacing=4); c.outline(pts([(845, 1180), (985, 1180), (970, 1330), (860, 1330)]), '#8a6a5a', 2.6, .7)
    c.outline(pts(circ(1000, 1245, 34, 42)), '#8a6a5a', 2.6, .7); c.line(pts([(890, 1150), (905, 1110), (885, 1070), (905, 1030)]), '#c9a99a', 3, .5); c.line(pts([(940, 1150), (955, 1110), (935, 1070)]), '#c9a99a', 3, .5)
armar(e, um=(.03, .09))
