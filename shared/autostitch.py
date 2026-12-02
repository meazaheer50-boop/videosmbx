import glob,os,itertools,collections,sys
import numpy as np
from PIL import Image
R='/tmp/claude-tool-results/*/*.png'
g=collections.defaultdict(list)
for f in glob.glob(R):
    b=os.path.basename(f).split('-')
    ts=b[5][:11]
    im=Image.open(f)
    if im.size[0]>=900: g[ts].append(f)
def seam(a,b,axis):
    if axis==0: return np.abs(a[:,-1,:].astype(int)-b[:,0,:].astype(int)).mean()
    return np.abs(a[-1,:,:].astype(int)-b[0,:,:].astype(int)).mean()
def stitch(fs):
    ims=[np.array(Image.open(f).convert('RGB')) for f in fs]
    best=None
    for p in itertools.permutations(range(4)):
        tl,tr,bl,br=[ims[i] for i in p]
        h=min(tl.shape[0],tr.shape[0]);hh=min(bl.shape[0],br.shape[0])
        s=seam(tl[:h],tr[:h],0)+seam(bl[:hh],br[:hh],0)+seam(tl[:,:960],bl[:,:960],1)+seam(tr[:,:960],br[:,:960],1)
        if best is None or s<best[0]: best=(s,p)
    s,p=best
    tl,tr,bl,br=[ims[i] for i in p]
    w=tl.shape[1];h=tl.shape[0]
    o=Image.new('RGB',(tl.shape[1]+tr.shape[1],tl.shape[0]+bl.shape[0]))
    o.paste(Image.fromarray(tl),(0,0));o.paste(Image.fromarray(tr),(tl.shape[1],0))
    o.paste(Image.fromarray(bl),(0,tl.shape[0]));o.paste(Image.fromarray(br),(tl.shape[1],tl.shape[0]))
    return o.resize((1920,945)),s
os.makedirs('auto',exist_ok=True)
for ts in sorted(g):
    if len(g[ts])!=4: print(ts,len(g[ts]));continue
    o,s=stitch(g[ts]);o.save(f'auto/{ts}.png');print(ts,round(s,1),os.path.getmtime(g[ts][0]))
