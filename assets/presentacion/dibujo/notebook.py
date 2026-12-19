from notebook import Notebook, INK, SOFT, LEAD, RED
from core import polygon_mask
P = dict(pot='#b8574f', rim='#b8574f', stem='#2c6b5c', leaf='#347f70', leaf2='#5d9c78', dry='#9c8354', dry2='#84693e', drystem='#7a6240', petal='#d24b46', petal2='#e08272', center='#c8901f', can='#3f7296', can2='#3f7296', drop='#3f8fc0')
def lienzo(): return Notebook(CW, CH, seed=27)
def F(c, p, k):
    c.hatch(polygon_mask(CH, CW, p, ss=1), angle=45, spacing=7, pressure=.85, width=3.2, colour=P[k]); c.pencil(list(p) + [p[0]], 4, .9, smooth=False)
def L(c, p, w, k):
    if k == 'vein': c.pencil(p, 2.4, .6)
    else: c.pencil([(x - w * .4, y) for x, y in p], 4, .85, colour=P[k]); c.pencil([(x + w * .4, y) for x, y in p], 4, .85, colour=P[k])
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.desk(); c.stage('escritorio')
    c.notebook(*px(45, 130), *px(1030, 1800), margin=110, grid=30); c.binding(); c.stage('cuaderno')
    c.rule(*px(180, 1334), *px(990, 1334), 4, .8); c.stage('linea')
    c.axes(*px(820, 1040), *px(990, 1300), (0, 4), (0, 4), [1, 2, 3, 4], [], xlabels=['1', '2', '3', '4'], size=22)
@e.capa('curva', umbral=(.05, .14))
def _(c): c.pen(pts(_sp([(826, 1290), (870, 1262), (920, 1190), (980, 1060)])), 7, '#347f70')
armar(e, um=(.05, .14))
e.desde('curva', 8.3, .5)
