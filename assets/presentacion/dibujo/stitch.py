from stitch import Stitch
P = dict(pot='#cc6f66', rim='#b4554f', stem='#2c6b5c', leaf='#347f70', leaf2='#79b08a', dry='#b99a62', dry2='#94774a', drystem='#7d6440', petal='#d9534f', petal2='#ee9d90', center='#e8b13c', can='#4c7fa8', can2='#37658c', drop='#5fa9d6')
def lienzo(): return Stitch(CW, CH, cell=11, seed=7, cloth='#f1e6d4')
def F(c, p, k): c.cross(c.cells(c.poly(p), .45), P[k])
def L(c, p, w, k):
    if k == 'vein': return
    for d in (-.45, .45): c.back([(x + d * w, y) for x, y in p], P[k], width=9, snap=False)
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.stage('tela'); gh, gw = c.gh, c.gw
    g = np.zeros((gh, gw), bool); a, b, u, v = 9, 12, gw - 9, gh - 12
    g[b:v, a:u] = 1; g[b + 1:v - 1, a + 1:u - 1] = 0; c.cross(g, '#347f70')
    R = ['.#.#.', '#####', '#####', '.###.', '..#..']
    for i, gx in enumerate(range(a + 4, u - 7, 9)):
        for gy in (b + 3, v - 8): c.chart(R, gx, gy, {'#': '#cc6f66' if i % 2 == 0 else '#e8b13c'})
    c.stage('borde'); c.half(c.cells(c.poly(pts([(95, 1320), (985, 1320), (985, 1400), (95, 1400)]))), '#8fb98a')
    for hx, r in ((175, '#cc6f66'), (905, '#347f70')):
        c.cross(c.cells(c.poly(pts([(hx - 60, 1325), (hx + 60, 1325), (hx + 60, 1225), (hx - 60, 1225)]))), '#f0d3a0'); c.cross(c.cells(c.poly(pts([(hx - 80, 1228), (hx + 80, 1228), (hx, 1145)]))), r); c.cross(c.cells(c.poly(pts([(hx - 16, 1325), (hx + 16, 1325), (hx + 16, 1265), (hx - 16, 1265)]))), '#7a4e33')
armar(e, um=(.07, .18), bal=False, yt=238)
