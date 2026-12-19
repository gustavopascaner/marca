from newscollage import NewsCollage, Photo, RED, INK, PAPER, MUSTARD
P = dict(stem='#2c6b5c', leaf='#347f70', leaf2='NEWS', dry='NEWS', dry2='#b59a68', drystem='#6d5636', petal=MUSTARD, petal2='#f3ead8', center='#222222', can='#3d6f93', can2='#3d6f93', drop='#4f96bd', rim='#222222')
def lienzo(): return NewsCollage(CW, CH, seed=42)
def F(c, p, k):
    q = np.asarray(p, float); a, b = q.min(0) - 8, q.max(0) + 8; w, h = map(int, np.ceil(b - a))
    s = c.newsprint(420, 420, columns=2, size=11, picture=False, ad=False) if P[k] == 'NEWS' else c.sheet(w, h, P[k])
    s.cut([tuple(v) for v in q - a]); W_, H_ = (420, 420) if P[k] == 'NEWS' else (w, h); c.paste(s, a[0] + W_ / 2, a[1] + H_ / 2)
def L(c, p, w, k):
    if k == 'vein': c.pen(p, 3, '#f3ead8'); return
    q = np.asarray(p, float); d = np.gradient(q, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1) / (np.hypot(*d.T)[:, None] + 1e-6)
    poly = np.vstack([q + n * w * .6, (q - n * w * .6)[::-1]]); F(c, poly, k)
def maceta(c):
    ph = Photo(420, 420, seed=5, backdrop=(.96, .84), lift=20)
    ph.poly([(45, 105), (375, 105), (325, 385), (95, 385)], height=60, bevel=50, albedo=.6, metal=.1, gloss=.4); ph.poly([(20, 35), (400, 35), (400, 115), (20, 115)], z=20, height=40, bevel=26, albedo=.7, metal=.1, gloss=.4)
    s = c.print_photo(ph, cell=7).cutout(10); c.paste(s, *px(540, 1165))
e = escena('m', 0, cam=CAM)
@e.fondo
def _(c):
    c.board(); c.stage('cartón')
    s = c.newsprint(560, 900, columns=3); s.tear('rblt'); c.paste(s, *px(250, 820), rot=-5); s = c.newsprint(480, 620, columns=2, picture=False); s.tear('rblt'); c.paste(s, *px(900, 1120), rot=4); c.stage('diarios')
    c.disc(*px(590, 740), 320, RED); s = c.sheet(1300, 560, '#efe4cf'); s.tear('t'); c.paste(s, *px(540, 1620), rot=-1); c.tape(*px(120, 420), 170, rot=-40)
for nom, txt, sz in [('t1', 'CONSULTORIO', 76), ('t2', 'SE SECA', 112), ('t3', 'FLORECE', 116)]:
    e.capa(nom, umbral=(.05, .13))(lambda c, txt=txt, sz=sz: c.ransom(txt, px(540, 0)[0] - len(txt) * sz * (.5 if ' ' not in txt else .47), px(0, 300)[1], sz))
armar(e, um=(.05, .13), rot=False)
e.claves('t1', [(.5, 'final'), (2.8, -1)], .25); e.claves('t2', [(4.65, 'final'), (6.0, -1)], .2); e.claves('t3', [(8.25, 'final')], .2)
