from papercut import Collage
P = dict(pot='#cc736e', rim='#b85f5a', stem='#2b6a5c', leaf='#347f70', leaf2='#6fb58a', dry='#b59a6a', dry2='#96794f', drystem='#7d6544', petal='#e0675f', petal2='#f2a58f', center='#f2c14e', can='#4d86a8', can2='#3a6b88', drop='#4d9ed0')
def lienzo(): return Collage(CW, CH, seed=3)
def F(c, p, k): c.piece(p, colour=P[k], texture={'pot': 'kraft', 'leaf2': 'crayon', 'petal2': 'crayon', 'dry': 'newsprint'}.get(k, 'paper'), torn=.35, rim=.6, shadow=.35)
def L(c, p, w, k): c.crayon(p, w * .8 if k != 'vein' else 4, '#e9f3e8' if k == 'vein' else P[k], .95)
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.background('#a9d3dc', texture='paper'); c.stage('cielo')
    x, y = px(190, 560)
    for a in np.linspace(0, 2 * np.pi, 12, endpoint=False): c.crayon([(x + np.cos(a) * 118, y + np.sin(a) * 118), (x + np.cos(a) * 160, y + np.sin(a) * 160)], 8, '#f0a23c', .9)
    c.piece(mask=c.circle_mask(x, y, 92), colour='#f5cd5d', texture='crayon', torn=.4); c.face(x, y + 5, 78, mood='smile')
    c.piece(mask=c.cloud_mask(*px(960, 720), 300, 110, puffs=4, seed=5), colour='#fbf8ef', texture='notebook', torn=.7)
    c.stage('sol')
    c.piece(pts([(-80, 1130), (200, 1050), (520, 1110), (850, 1030), (1180, 1100), (1180, 2050), (-80, 2050)]), '#a8cf8c', texture='paper', torn=.8)
    for hx, col, ro in [(120, '#f6e7c8', '#cc736e'), (950, '#fff3df', '#347f70')]:
        c.piece(pts([(hx - 75, 1180), (hx + 75, 1180), (hx + 75, 1060), (hx - 75, 1060)]), col, torn=.2); c.piece(pts([(hx - 95, 1066), (hx + 95, 1066), (hx, 970)]), ro, torn=.25)
        c.piece(pts([(hx - 17, 1180), (hx + 17, 1180), (hx + 17, 1115), (hx - 17, 1115)]), '#6b4a3a', torn=.1)
    c.stage('pueblo')
    c.piece(pts([(-80, 1290), (540, 1255), (1180, 1290), (1180, 2050), (-80, 2050)]), '#e9dcc4', texture='paper', torn=.6)
armar(e)
