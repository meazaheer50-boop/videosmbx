import glob,os,sys
from PIL import Image
name=sys.argv[1]
fs=sorted(glob.glob('/tmp/claude-tool-results/*/*.png'),key=os.path.getmtime)[-4:]
ims=[Image.open(f).convert('RGB') for f in fs]
W=ims[0].width+ims[1].width; H=ims[0].height+ims[2].height
out=Image.new('RGB',(W,H))
out.paste(ims[0],(0,0));out.paste(ims[1],(ims[0].width,0))
out.paste(ims[2],(0,ims[0].height));out.paste(ims[3],(ims[0].width,ims[0].height))
out.save(f'/home/claude/guide/shots/{name}.png');print(name,out.size)
