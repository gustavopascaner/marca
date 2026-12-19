from chalk import Chalkboard, WHITE, YELLOW, PINK, BLUE, RED, ORANGE, GREEN
P = dict(pot=ORANGE, rim=ORANGE, stem=GREEN, leaf=GREEN, leaf2=GREEN, dry=ORANGE, dry2=YELLOW, drystem=ORANGE, petal=PINK, petal2=PINK, center=YELLOW, can=BLUE, can2=BLUE, drop=BLUE)
def lienzo(): return Chalkboard(CW, CH, seed=11)
def F(c, p, k):
    from core import polygon_mask
    c.shade(polygon_mask(CH, CW, p, ss=1), P[k], angle=40, stick=30, pressure=.5); c.stroke(list(p) + [p[0]], WHITE if k in ('pot', 'rim', 'can', 'can2') else P[k], 6, .95, smooth=False)
def L(c, p, w, k): c.stroke(p, WHITE if k == 'vein' else P[k], 4 if k == 'vein' else 10, .95)
e = escena('m', 0, cam=CAM, tono='dark')
@e.fondo
def _(c):
    c.slate()
    c.swipe(pts([(-40, 500), (500, 560), (1120, 480)]), 180, .5); c.smudge(*px(250, 900), 260, 120, rot=12); c.dust(); c.stage('pizarron')
    c.line(*px(60, 1334), *px(1020, 1330), WHITE, 6)
    x, y = px(150, 620); c.circle(x, y, 62, YELLOW, 6)
    for a in np.linspace(0, 2 * np.pi, 10, endpoint=False): c.line(x + np.cos(a) * 82, y + np.sin(a) * 82, x + np.cos(a) * 118, y + np.sin(a) * 118, YELLOW, 5)
    c.stage('sol')
    c.line(*px(860, 1010), *px(860, 1325), WHITE, 4); 
    for k in range(6): c.line(*px(845, 1325 - k * 60), *px(875, 1325 - k * 60), WHITE, 4)
armar(e, um=(.05, .14), col=('light', '#f0a24a', '#f3a3b5'))
