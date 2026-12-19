import sys,os; sys.path[:0]=[os.path.expanduser('~/.claude/skills/motion/vendor/claude-drawing/lib')]
import numpy as np, copy
from PIL import Image
from isometric import Isometric
src=open(sys.argv[1]).read(); OUT=sys.argv[2]   # plantilla isométrica (ya teñida) y carpeta de salida
ini=src.index("VD, VC"); fin=src.index("def regadera"); ns={'np':np}; exec(src[ini:fin],ns)
def nuevo():
    c=Isometric(1200,1500,seed=3,scale=165,look=(3.05,2.35,2.2),at=(.5,.45),bounds=(-2,-2,-1.6,8,8,8),floor=.32); c.backdrop('#ffffff','#ffffff','#ffffff'); return c
def im(fs):
    c=nuevo()
    for f in fs: ns[f](c)
    p=os.path.join(OUT,'_t.png'); c.save(p); a=np.asarray(Image.open(p).convert('RGB'),np.float32)/255; os.remove(p); return np.clip(a*255/(np.percentile(a[:40],5)*255-4),0,1)
for n,fs in dict(sana=['maceta','sana'],seca=['maceta','seca'],flor=['maceta','sana','flores']).items():
    Image.fromarray((im(fs)*255).astype(np.uint8)).save(os.path.join(OUT,f'p_{n}.jpg'),quality=93)
