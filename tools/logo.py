from PIL import Image, ImageFilter
import numpy as np, potrace, glob
f=glob.glob('/tmp/claude-tool-results/*/mcp-claude-artifacts-blob-*b4ft7p*.png')[0]
im=Image.open(f).convert('RGBA'); print(im.size)
a=im.split()[3]; pad=Image.new('L',(a.width+20,a.height+20),0); pad.paste(a,(10,10))
g=pad.resize((pad.width*6,pad.height*6),Image.LANCZOS).filter(ImageFilter.GaussianBlur(7))
m=np.array(g)>127
path=potrace.Bitmap(~m).trace(turdsize=200,alphamax=1.15,opticurve=True,opttolerance=1.2)
k=6;d=''
P=lambda p:f'{p.x/k:.1f} {p.y/k:.1f}'
for c in path:
    d+='M'+P(c.start_point)
    for s in c.segments: d+=('L'+P(s.c)+'L'+P(s.end_point)) if s.is_corner else ('C'+P(s.c1)+' '+P(s.c2)+' '+P(s.end_point))
    d+='Z'
ys,xs=np.where(m); x0,x1,y0,y1=xs.min()/k,xs.max()/k,ys.min()/k,ys.max()/k
# mountain only = rows above lettering
print(x0,x1,y0,y1,len(d))
vb=f'{x0:.1f} {y0:.1f} {x1-x0:.1f} {y1-y0:.1f}'
import os; os.makedirs('out',exist_ok=True)
for n,col in [('black','#000'),('white','#fff'),('brown','#4e4232')]:
    open(f'out/trailside-{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" fill="{col}" fill-rule="evenodd"><path d="{d}"/></svg>')
