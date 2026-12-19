from clay import Clay
P = dict(pot='#cf7568', rim='#dd8a7c', stem='#2f7364', leaf='#3a8c7a', leaf2='#68ab8c', dry='#b89a66', dry2='#9c8054', drystem='#8a7048', petal='#ea6f64', petal2='#f5a890', center='#f6cb55', can='#5a94bd', can2='#477fa8', drop='#7cc4ea', vein='#2b6a5c')
def lienzo(): return Clay(CW, CH, seed=11, backdrop='#f3dccb')
def F(c, p, k): c.pad(c.poly(p), P[k], height={'pot': 34, 'rim': 46, 'can': 30}.get(k, 16), round={'pot': 22, 'rim': 14, 'can': 18}.get(k, 9))
def L(c, p, w, k): (c.groove(p, 4, 3) if k == 'vein' else c.snake(p, w * .75, P[k]))
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.backdrop('#bfe0e4'); c.stage('cielo')
    x, y = px(170, 600)
    for a in np.linspace(0, 2 * np.pi, 10, endpoint=False): c.snake([(x + np.cos(a) * 100, y + np.sin(a) * 100), (x + np.cos(a) * 142, y + np.sin(a) * 142)], 10, '#f5b23e', taper=(1, .6))
    c.pad(c.circle(x, y, 80), '#fbcb50', height=24, round=18)
    m = np.maximum.reduce([c.circle(*px(900, 740), 60), c.circle(*px(965, 715), 78), c.circle(*px(1035, 745), 58), c.rrect(*px(850, 740), *px(1085, 800), 28)]); c.pad(m, '#fbfaf5', height=26, round=16); c.stage('sol')
    c.pad(c.poly(pts(_sp([(-120, 1150), (200, 1060), (520, 1130), (860, 1050), (1200, 1120)]) + [(1200, 2100), (-120, 2100)])), '#8cc08a', height=14, round=10)
    c.pad(c.poly(pts(_sp([(-120, 1290), (300, 1262), (760, 1288), (1200, 1262)]) + [(1200, 2100), (-120, 2100)])), '#f0c9a2', height=18, round=10)
armar(e, um=(.04, .12))
