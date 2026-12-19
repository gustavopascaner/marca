from watercolor import Watercolor, hexc as H
P = dict(pot='#cc736e', rim='#b85f5a', stem='#2f6b5c', leaf='#347f70', leaf2='#5a9c80', dry='#b59a6a', dry2='#a07f55', drystem='#8c7350', petal='#d9605f', petal2='#e79a86', center='#e0a83a', can='#4f8fa8', can2='#3f7a92', drop='#4f9cc0')
def lienzo(): return Watercolor(CW, CH, seed=5, paper_tone='#fbf6ee')
def F(c, p, k): c.glaze(c.shape(p, soft=2), H(P[k]), 1.0, edge=.7, gran=.3); (k in ('pot', 'rim', 'can') and c.glaze(c.shape(p, soft=3), H(P[k]), .55, edge=.5))
def L(c, p, w, k):
    if k == 'vein': c.line(p, 2, H('#1f4d42'), .5)
    else: c.stroke(p, w, H(P[k]), .95)
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.paper(); c.stage('papel')
    c.gradient_wash(0, 1300, top=H('#bcd8dd'), bottom=H('#f9e6d6'), strength=.75); c.stage('cielo')
    c.glaze(c.shape(pts([(-80, 1120), (200, 1000), (480, 1060), (800, 960), (1180, 1060), (1180, 1400), (-80, 1400)]), soft=12), H('#9dbfb2'), .6, edge=.4)
    for x, y, r in [(90, 960, 90), (200, 1000, 70), (930, 930, 95), (1030, 980, 80)]: c.glaze(c.blobs([(x + MX, y + MY, r, r * 1.1), (x + MX + 50, y + MY + 30, r * .7, r * .7)]), H('#7fae98'), .55, edge=.5)
    c.stage('lejos')
    c.glaze(c.shape(pts([(-80, 1290), (300, 1265), (760, 1290), (1180, 1260), (1180, 2050), (-80, 2050)]), soft=3), H('#e3c3a6'), .9, edge=.5)
    c.glaze(c.shape(pts(circ(560, 1345, 230, 30)), soft=12), H('#8c7a78'), .6, edge=.1)
armar(e, um=(.03, .09))
