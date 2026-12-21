from PIL import Image, ImageDraw, ImageFont
import numpy as np, sys
J='/tmp/claude-0/-home-claude/b672cf7b-b49b-58c9-8b6e-58ad2d3f83c6/scratchpad/vis/Jost.ttf'
def font(sz,w):
    f=ImageFont.truetype(J,sz); f.set_variation_by_axes([w]); return f
def fit(old,inkw,w):
    best=None
    for s in range(16,60):
        f=font(s,w); b=f.getbbox(old)
        if best is None or abs((b[2]-b[0])-inkw)<best[0]: best=(abs((b[2]-b[0])-inkw),s)
    return best[1]
def pill(src,dst,old,new):
    im=Image.open(src).convert('RGB'); a=np.array(im).astype(int)
    bg=tuple(a[915,60]); col=tuple(a[915,100])
    s=fit(old,388-116+1,600); f=font(s,600)
    d=ImageDraw.Draw(im); d.rectangle((70,875,436,955),fill=bg)
    b=f.getbbox(new); tw=b[2]-b[0]; x0=80; pad=116-80
    d.rounded_rectangle((x0,880,x0+tw+2*pad,950),radius=35,fill=col)
    ob=f.getbbox(old)
    d.text((x0+pad-b[0],902-ob[1]),new,font=f,fill=(255,255,255))
    im.save(dst); print(dst,s)
def center(src,dst,old,new):
    im=Image.open(src).convert('RGB'); a=np.array(im).astype(int)
    bg=tuple(a[440,540]); y0,y1=453,483
    reg=a[y0:y1+1,293:787]; m=(abs(reg-np.array(bg)).sum(2)>80); col=tuple(reg[m].max(0)) 
    s=fit(old,786-293+1,400); f=font(s,400)
    sub=a[446:492,288:792]; mk=sub.sum(2)>sum(bg)+10; sub[mk]=bg; a[446:492,288:792]=sub; im=Image.fromarray(a.astype('uint8')); d=ImageDraw.Draw(im)
    b=f.getbbox(new); ob=f.getbbox(old); tw=b[2]-b[0]
    top=455 if 'post05' in src else 453
    d.text((540-tw/2-b[0],top-ob[1]),new,font=f,fill=col)
    im.save(dst); print(dst,s,col)
pill('v2/post04_0108.png','v3/post04_0108.png','Chaque soir · 20h-23h','Le soir · 20h-23h')
pill('v2/post07_0116.png','v3/post07_0116.png','Chaque soir · 20h-23h','Le soir · 20h-23h')
center('v2/post05_0112/slide3.png','v3/post05_0112_slide3.png','Nos bénévoles vous écoutent chaque soir.','Nos bénévoles vous écoutent le soir.')
center('v2/post11_0125/slide4.png','v3/post11_0125_slide4.png','Nos bénévoles vous écoutent chaque soir.','Nos bénévoles vous écoutent le soir.')
