from grainbook import GrainBook
P = dict(pot='vermilion', rim='tomato', stem='pine_mid', leaf='pine_mid', leaf2='moss', dry='wood', dry2='kraft', drystem='wood_dark', petal='tomato', petal2='apricot', center='window', can='cobalt_bright', can2='cobalt', drop='ice')
def lienzo(): return GrainBook(CW, CH, seed=4)
def F(c, p, k): c.fill(c.poly(p), P[k], angle=70, streak=.3, dry=.15)
def L(c, p, w, k): c.crayon(p, w * 1.1 if k != 'vein' else 5, 'cream' if k == 'vein' else P[k], taper=(.02, .1))
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.paper(); c.stage('papel')
    c.bands(c.full(), ['sky_pale', 'dusty_light', 'apricot'], [700 + MY, 1000 + MY], angle=-10, streak=.3); c.moon(*px(170, 560), 80, 'window', halo=.3); c.stage('cielo')
    c.fill(c.below(*c.wavy(-40, CW + 40, 1130 + MY, 26, 800, seed=5)), 'sage', angle=-6)
    c.house(*px(800, 1245), 220, 190, wall='vermilion', roof='cream', snow=False); c.pine(*px(70, 1260), 330, snow=None); c.round_tree(*px(730, 1230), 150)
    c.stage('pueblo'); c.fill(c.below(*c.wavy(-40, CW + 40, 1262 + MY, 14, 900, seed=6)), 'apricot', angle=-4)
    c.shadow(c.ellipse(*px(570, 1340), 210, 22)); c.child(*px(195, 1420), 560, 1, 'stand', dict(coat='mustard', legs='cobalt', boots='brick', hair_style='bob', buttons='brick', mittens=None)); c.dog(*px(880, 1440), 200, facing=-1)
armar(e, um=(.05, .14), yt=240)
