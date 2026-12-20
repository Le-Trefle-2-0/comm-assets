HEAD='''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Barlow;src:url(BarlowCondensed-Bold.ttf);font-weight:700}
@font-face{font-family:Barlow;src:url(BarlowCondensed-SemiBold.ttf);font-weight:600}
@font-face{font-family:Jost;src:url(Jost.ttf);font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
body{width:%dpx;height:%dpx;overflow:hidden;font-family:Jost;position:relative}
.foot{position:absolute;left:70px;right:70px;bottom:50px;display:flex;justify-content:space-between;align-items:center;font-size:28px}
.pill{display:inline-block;padding:14px 30px;border-radius:999px;font-weight:600}
.bar{font-family:Barlow;font-weight:700;line-height:.98}
.row{display:flex;gap:22px;align-items:stretch;margin-bottom:34px}
.no{flex:1;background:#FFFFFF;border-radius:28px;padding:26px 30px;font-size:36px;display:flex;align-items:center;color:#8a8a8a;position:relative}
.no s{text-decoration-color:#C96B5C;text-decoration-thickness:4px}
.yes{flex:1.15;background:#2F5233;border-radius:28px;padding:26px 30px;font-size:38px;display:flex;align-items:center;color:#F6F6F6;font-weight:500}
.lab{font-family:Barlow;font-weight:600;font-size:32px;letter-spacing:2px;text-transform:uppercase;margin-bottom:8px}
.lvl{display:flex;align-items:center;gap:26px;margin-bottom:22px}
.chk{width:62px;height:62px;border-radius:50%%;background:#8CC088;color:#202020;display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:700;flex:none}
</style></head><body>%s</body></html>'''
def page(name,w,h,body): open(name+'.html','w').write(HEAD%(w,h,body))
WM='<img src="logo.png" style="position:absolute;right:-140px;top:-120px;width:560px;opacity:.07;transform:rotate(18deg)">'

# ---- 18/01 slide 1
page('s1',1080,1080,f'''<div style="position:absolute;inset:0;background:#EAF5E8"></div>{WM}
<div style="position:absolute;left:70px;top:70px"><span class="pill" style="background:#2F5233;color:#F6F6F6;font-size:28px">3 phrases à changer</span></div>
<div class="bar" style="position:absolute;left:70px;top:190px;font-size:128px;color:#202020">Un proche<br>va mal.</div>
<div class="bar" style="position:absolute;left:70px;top:460px;font-size:128px;color:#4E9A52">Que lui dire ?</div>
<div style="position:absolute;left:70px;top:625px;width:560px;font-size:36px;color:#2F5233;line-height:1.35">Pas besoin de la phrase parfaite. Juste d'éviter quelques réflexes.</div>
<img src="p4.png" style="position:absolute;right:60px;bottom:120px;height:400px">
<div class="foot" style="color:#2F5233"><span>letrefle.org</span><span style="font-family:Barlow;font-weight:600;font-size:32px">Faites défiler →</span></div>''')

# ---- 18/01 slide 2
rows=[("« Tu devrais faire ci, faire ça. »","« Je t'écoute. Prends ton temps. »","Écouter avant de conseiller"),
      ("« Ça va passer, il y a pire. »","« Ça a l'air vraiment lourd. »","Ne pas minimiser"),
      ("« Va voir un psy. »","« Tu veux qu'on cherche de l'aide ensemble ? »","Proposer, sans imposer")]
rows=[tuple(x.replace('« ','«&nbsp;').replace(' »','&nbsp;»') for x in r) for r in rows]
R=''.join(f'''<div class="lab" style="color:#2F5233">{i+1}. {t}</div><div class="row"><div class="no"><s>{a}</s></div><div class="yes">{b}</div></div>''' for i,(a,b,t) in enumerate(rows))
page('s2',1080,1080,f'''<div style="position:absolute;inset:0;background:#F6F6F6"></div>
<div style="position:absolute;left:70px;right:70px;top:70px;display:flex;justify-content:space-between" class="bar"><span style="font-size:64px;color:#9a9a9a">Plutôt que…</span><span style="font-size:64px;color:#2F5233">Essayez :</span></div>
<div style="position:absolute;left:70px;right:70px;top:175px">{R}</div>
<div class="foot" style="color:#777"><span>letrefle.org</span><span>2 / 3</span></div>''')

# ---- 18/01 slide 3
page('s3',1080,1080,f'''<div style="position:absolute;inset:0;background:#202020"></div>{WM.replace('.07','.06')}
<div class="bar" style="position:absolute;left:70px;top:120px;font-size:112px;color:#F6F6F6">Et vous,<br>qui vous écoute ?</div>
<div style="position:absolute;left:70px;top:390px;width:600px;font-size:38px;color:#CFCFCF;line-height:1.4">Accompagner quelqu'un, ça pèse aussi. Nos bénévoles écoutent les proches qui s'inquiètent.</div>
<div style="position:absolute;left:70px;top:640px;font-family:Barlow;font-weight:600;font-size:44px;color:#8CC088">Chaque soir, 20h-23h<br><span style="color:#F6F6F6;font-weight:600">Gratuit · anonyme · sans jugement</span></div>
<div style="position:absolute;left:70px;top:830px"><span class="pill" style="background:#8CC088;color:#202020;font-size:40px">discord.gg/letrefle</span></div>
<img src="p1.png" style="position:absolute;right:50px;bottom:110px;height:430px">
<div class="foot" style="color:#9a9a9a"><span>letrefle.org</span><span>3 / 3</span></div>''')

# ---- 21/01 single
lv=["Une fatigue qui ne passe pas","Une dispute qui tourne en boucle","Une inquiétude qu'on n'ose pas dire","Tout qui s'écroule"]
L=''.join(f'<div class="lvl"><div class="chk">✓</div><div style="font-size:40px;color:#F6F6F6;font-weight:500">{x}</div></div>' for x in lv)
def p21(w,h,top):
    return f'''<div style="position:absolute;inset:0;background:#202020"></div>{WM.replace('.07','.06')}
<div style="position:absolute;left:70px;top:{top}px"><span class="pill" style="background:#2F5233;color:#F6F6F6;font-size:28px">Le Trèfle 2.0</span></div>
<div class="bar" style="position:absolute;left:70px;top:{top+100}px;font-size:96px;color:#F6F6F6">C'est assez grave<br>pour en parler ?</div>
<div style="position:absolute;left:70px;right:70px;top:{top+330}px">{L}</div>
<div style="position:absolute;left:70px;right:70px;top:{top+680}px;border-top:3px solid #4E9A52;padding-top:30px" class="bar"><span style="font-size:76px;color:#8CC088">Il n'y a pas de seuil.</span></div>
<div class="foot" style="color:#9a9a9a;{'bottom:'+str(h-top-930)+'px' if h>1100 else ''}"><span style="color:#8CC088;font-weight:600">discord.gg/letrefle</span><span>Chaque soir, 20h-23h</span></div>'''
page('p21',1080,1080,p21(1080,1080,70))
page('p21_story',1080,1920,p21(1080,1920,430))
# story 18
import re
b=open("s1.html").read().split("<body>")[1].split("</body>")[0]
for a,c in [("top:70px\"><span","top:440px\"><span"),("top:190px","top:560px"),("top:460px","top:830px"),("top:625px","top:995px"),("bottom:120px;height:400px","bottom:440px;height:420px"),("Faites défiler →","Le carrousel sur notre fil"),('class="foot" style="','class="foot" style="bottom:300px;')]: b=b.replace(a,c)
page("s1_story",1080,1920,b)
