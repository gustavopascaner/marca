from isometric import Isometric
def lienzo(): return Isometric(CW, CH, seed=11, scale=150, look=(2.5, 2.5, 1.15), at=(.5, .535), bounds=(-2, -2, -1.6, 8, 8, 8))
VD, VC, CO, RS = '#347f70', '#6fb596', '#d9776f', '#f3aa98'
Bp = np.array([3.05, 2.35, .32]); Z = 1.55
R_ = np.array([.7071, -.7071, 0.])          # derecha de la pantalla en el mundo
def W_(u, h, f=0): return tuple(Bp + Z * (R_ * u + np.array([.7071, .7071, 0]) * f + np.array([0, 0, h])))
def tallo(c, P, r, col):
    for a, b in zip(P[:-1], P[1:]): c.tube(W_(*a), W_(*b), r * Z, col)
def hoja(c, u, h, ang, L, col, f=0):
    """hoja: elipsoide alargado en el plano de la pantalla (ang en grados, 0 = derecha)"""
    a = np.deg2rad(ang); c.ellipsoid(W_(u + np.cos(a) * L / 2, h + np.sin(a) * L / 2, f), (L / 2 * Z, .055 * Z, L * .24 * Z), col, yaw=-45, pitch=-ang)
def maceta(c): c.cylinder(Bp[0], Bp[1], .32, .32 + .68 * Z, .34 * Z, CO, r1=.47 * Z); c.cylinder(Bp[0], Bp[1], .32 + .66 * Z, .32 + .86 * Z, .54 * Z, RS); c.cylinder(Bp[0], Bp[1], .32 + .86 * Z, .32 + .88 * Z, .46 * Z, '#7a5a48')
T1 = [[(0, .85), (-.03, 1.5), (0, 2.5)], [(0, .85), (-.3, 1.35), (-.75, 1.9)], [(0, .85), (.3, 1.35), (.75, 1.95)]]
def sana(c):
    for t in T1: tallo(c, t, .045, '#2c6b5c')
    c.stage('tallos')
    for i, (u, h, a, l) in enumerate([(0, 1.6, 150, .6), (0, 1.8, 30, .6), (0, 2.15, 145, .52), (0, 2.3, 40, .5), (0, 2.5, 90, .5), (-.4, 1.5, 180, .5), (-.75, 1.9, 130, .5), (-.5, 1.65, 80, .45), (.4, 1.5, 0, .5), (.75, 1.95, 50, .5), (.5, 1.65, 100, .45)]):
        hoja(c, u, h, a, l, VD if i % 2 else VC, .12 if i % 3 == 0 else 0)
        if i in (3, 6): c.stage('h%d' % i)
def seca(c):
    for t in [[(0, .85), (0, 1.3), (.2, 1.6), (.5, 1.55), (.6, 1.25)], [(0, .85), (-.2, 1.25), (-.55, 1.3), (-.75, 1.0)], [(0, .85), (-.05, 1.2), (-.2, 1.45)]]: tallo(c, t, .035, '#8c7350')
    for u, h, a in [(.6, 1.25, -85), (.35, 1.58, -70), (-.75, 1.0, -95), (-.4, 1.28, -80), (-.2, 1.45, 200)]: hoja(c, u, h, a, .38, '#b99c6c')
    for u, f in [(.8, .5), (-.5, .75), (.2, .85)]: c.ellipsoid(W_(u, .03, f), (.28, .14, .03), '#a98d60', yaw=30 + u * 60)
def flores(c):
    for i, (u, h, r) in enumerate([(0, 3.0, .3), (-1.05, 2.35, .26), (1.1, 2.4, .26), (-.5, 2.75, .2), (.55, 2.8, .2)]):
        if i > 2: tallo(c, [(0, 1.8), (u * .6, h - .5), (u, h)], .03, '#2c6b5c')
        for k in range(6): hoja(c, u, h, k * 60 + i * 12, r, CO if i % 2 == 0 else RS, .16)
        c.sphere(*W_(u, h, .24), r * .3 * Z, '#f6cf6a')
        if i in (0, 2): c.stage('f%d' % i)
def regadera(c):
    x, y, z = W_(1.35, 3.1); c.cylinder(x, y, z, z + .8, .46, '#7fa8dd'); c.cylinder(x, y, z + .8, z + .87, .49, '#a9c6ee'); c.tube(W_(1.1, 3.2), W_(.45, 3.6), .06, '#7fa8dd'); c.tube(W_(.45, 3.6), W_(.36, 3.6), .12, '#a9c6ee')
    c.tube(W_(1.15, 3.7), W_(1.2, 4.0), .035, '#5f88c0'); c.tube(W_(1.2, 4.0), W_(1.6, 4.0), .035, '#5f88c0'); c.tube(W_(1.6, 4.0), W_(1.65, 3.7), .035, '#5f88c0')
def gotas(c, k):
    for i in range(6): c.sphere(*W_(.32 - .06 * i + .05 * (i % 2), 3.35 - i * .27 - k * .13), .085, '#8fc4f0', cast=False)
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.backdrop('#dcebe6', '#f7e4da', '#fffaf4'); c.stage('cielo')
    c.slab(0, 0, 5, 5, z0=-.8, top='#e9d9cc', layers=(('#f3d9c6', .1), ('#e6b9a6', .3), ('#cf9284', .4)))
    c.tiles(np.full((5, 5), 2)); c.stage('isla')
    z = c.top_z(1, 1)
    c.building(.35, 2.75, 1.75, 4.2, z=z, h=.95, wall='#fbf7f1', roof='gable', axis='y', roof_colour=CO, windows=(1, 1, 2), door=('+x', 3.45)) ; c.tree(.6, .7, z, .9, kind='pine', colour=VD); c.tree(.7, 1.8, z, .8, colour=VC); c.tree(1.7, .6, z, .7, kind='pine', colour=VD); c.tree(4.5, 1.5, z, .6, kind='bush', colour=VC)
    c.fence([(.2, 4.8), (4.8, 4.8), (4.8, .2)], z=z, h=.22)
armar(e, um=(.03, .09), bal=False)
