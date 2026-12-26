import sys,json,math; sys.path.insert(0,'.')
import pero
from pero import S,R,PAPER
from sceny import ox,cart,train
W,H,G=900,720,640
def T(s,x,y,t,sz=16,it=True):
    s.p.append(f'<text x="{x}" y="{y}" font-family="Georgia" font-size="{sz}" {"font-style=\"italic\"" if it else ""} fill="#2e2418" text-anchor="middle">{t}</text>')
def sky(s,clouds=3):
    for _ in range(clouds):
        cx,cy=R.uniform(80,820),R.uniform(70,260); 
        for k in range(4): s.circ(cx+k*18-27,cy-(8 if k in(1,2) else 0),14+(6 if k in(1,2) else 0),0.8,a0=180,a1=360)
        s.line(cx-45,cy,cx+45,cy,0.7)
    for _ in range(5):
        bx,by=R.uniform(100,800),R.uniform(60,300); s.path([(bx-7,by),(bx-3,by-4),(bx,by)],w=0.8,j=0.1); s.path([(bx,by),(bx+3,by-4),(bx+7,by)],w=0.8,j=0.1)
    s.mark=len(s.p)
def hills(s):
    pts=[(x,G-120-22*math.sin(x/110)-10*math.sin(x/41)) for x in range(0,W+1,12)]; s.path(pts,w=0.7,j=0.3)
def base(s,trees=True):
    sky(s); hills(s); s.ground(G,amp=3); s.grass(0,W,G+4,120)
    for _ in range(40):
        x=R.uniform(0,W); y=R.uniform(G+12,H-8); s.line(x,y,x+R.uniform(4,10),y,0.5,seg=1)
    if trees: s.tree(40,G,130); s.tree(860,G,120,'pine'); s.tree(810,G,90)
def fence(s,x0,x1,y=G):
    for x in range(int(x0),int(x1),18): s.line(x,y,x,y-26,0.9)
    s.line(x0,y-18,x1,y-18,0.8); s.line(x0,y-8,x1,y-8,0.8)
def big(s,f,*a,**k):  # draw with scale via transform group
    pass
def grp(s,tx,ty,sc,fn):
    n=len(s.p); fn(s); inner=''.join(s.p[n:]); del s.p[n:]
    s.p.append(f'<g transform="translate({tx} {ty}) scale({sc})">{inner}</g>')
SC={}
def SCX(s):
    m=getattr(s,'mark',0); inner=''.join(s.p[m:]); del s.p[m:]
    s.p.append(f'<g transform="translate(450 {G}) scale(1.4) translate(-450 -{G})">{inner}</g>')
# Války
s=S(W,H); base(s)
s.p.append('')
def tent(s):
    s.path([(0,0),(60,-80),(120,0)],True,1.3,fill=PAPER); s.line(60,-80,60,-96,1); s.path([(60,-96),(80,-90),(60,-84)],w=0.9); s.path([(48,0),(60,-40),(72,0)],w=1)
grp(s,120,G,1.4,tent)
def soldier(s):
    s.person(0,0,140)
    s.path([(-9,-140),(-12,-128),(12,-128),(9,-140)],True,1.1,fill=PAPER); s.line(-14,-128,14,-128,1.2)
    s.line(10,-95,24,-160,1.4); s.line(24,-160,25,-172,1)
    s.line(-6,-110,8,-70,0.8)
grp(s,420,G,1,soldier)
def cannon(s):
    s.wheel(0,-22,22,10,1.2); s.path([(-6,-30),(70,-48),(74,-38),(-2,-18)],True,1.3,fill=PAPER); s.line(-10,-18,-50,0,1.3)
grp(s,560,G,1.2,cannon)
def wagon(s):
    s.rect(0,-70,150,56,1.3); s.path([(-4,-70),(75,-86),(154,-70)],w=1.2); s.rect(55,-60,40,40,1); 
    for x in (22,128): s.wheel(x,-8,10,8)
    T(s,75,-26,'40 lidí · 8 koní',9)
grp(s,640,G-4,1.05,wagon)
s.line(0,G-6,W,G-6,0.6)
SCX(s);SC['valky']=s.svg()
# Spojení rodů
s=S(W,H); base(s)
s.house(70,G,150,70,55,'thatch',win=3); s.house(680,G,150,70,55,'tile',win=3)
grp(s,330,G,2.4,lambda s:s.church(0,0))
s.path([(220,G+40),(300,G+10),(380,G)],w=0.8); s.path([(680,G+40),(600,G+10),(520,G)],w=0.8)
s.person(420,G+30,90); s.person(445,G+30,88,skirt=True)
s.circ(430,150,26,1.6); s.circ(462,150,26,1.6)
SCX(s);SC['spojeni']=s.svg()
# Úmrtí
s=S(W,H); base(s,False)
grp(s,560,G,2.2,lambda s:s.church(0,0,onion=False))
s.line(60,G-40,850,G-40,0.8); s.line(60,G-20,850,G-20,0.8)
for x in range(60,850,22): s.line(x,G,x,G-48,0.8)
for i,x in enumerate([120,200,280,370,460]):
    yb=G+50+(i%2)*25
    if i%2: s.path([(x-16,yb),(x-16,yb-36),(x-10,yb-46),(x+10,yb-46),(x+16,yb-36),(x+16,yb)],True,1.1,fill=PAPER)
    else: s.line(x,yb,x,yb-60,1.4); s.line(x-16,yb-44,x+16,yb-44,1.4)
    s.path([(x-22,yb),(x+22,yb)],w=0.8)
grp(s,40,G-40,2.2,lambda s:s.tree(0,0,90,'pine'))
SCX(s);SC['umrti']=s.svg()
# Majetek
s=S(W,H); base(s)
s.house(90,G,200,90,70,'tile',win=4)
s.rect(330,G-130,230,130,1.4); s.path([(320,G-130),(445,G-210),(570,G-130)],True,1.4,fill=PAPER)
s.rect(400,G-100,90,100,1.1); s.line(445,G-100,445,G,0.8); s.line(400,G-100,490,G,0.6); s.line(490,G-100,400,G,0.6)
grp(s,600,G+40,1.8,lambda s:cart(s,0,0))
grp(s,180,G+70,2.2,lambda s:ox(s,0,0)); grp(s,280,G+66,2.0,lambda s:ox(s,0,0))
fence(s,580,780,G-4)
SCX(s);SC['majetek']=s.svg()
# Domy
s=S(W,H); base(s,False)
for i,(x,w,h,r,rf) in enumerate([(30,170,80,60,'thatch'),(230,150,74,56,'tile'),(410,180,84,64,'tile'),(620,170,78,58,'thatch')]):
    s.house(x,G,w,h,r,rf,win=3); s.rect(x+12,G-h+10,30,20,0.9); T(s,x+27,G-h+25,['č. 3','č. 20','č. 39','č. 88'][i],11,False)
s.tree(870,G,110); s.path([(0,G+60),(900,G+60)],w=0.6); s.path([(0,G+75),(900,G+72)],w=0.6)
SCX(s);SC['domy']=s.svg()
# Řemesla
s=S(W,H); base(s)
for r in range(8):
    y=G-r*16; off=0 if r%2 else 18
    for x in range(160+off,460,36): s.rect(x,y-16,36,16,0.8)
s.line(470,G,500,G-260,1.2); s.line(520,G,550,G-260,1.2)
for k in range(1,12): s.line(470+k*2.7,G-k*22,520+k*2.7,G-k*22,0.9)
s.person(330,G-128,110); s.path([(347,G-190),(362,G-196),(356,G-182)],True,1,fill=PAPER)
# anvil + mill wheel
s.path([(620,G-60),(720,G-60),(700,G-44),(690,G-44),(690,G-14),(710,G),(630,G),(650,G-14),(650,G-44),(640,G-44)],True,1.3,fill=PAPER)
s.line(740,G-80,700,G-70,1.2); s.rect(732,G-92,22,14,1)
s.wheel(110,G-50,60,12,1.3)
SCX(s);SC['remesla']=s.svg()
# Úřady
s=S(W,H); base(s)
s.rect(250,G-180,400,180,1.4); s.path([(240,G-180),(450,G-250),(660,G-180)],True,1.4,fill=PAPER)
s.rect(420,G-290,60,70,1.2); s.path([(414,G-290),(450,G-330),(486,G-290)],True,1.2,fill=PAPER); s.circ(450,G-262,14,1)
s.line(486,G-300,486,G-380,1.1); s.path([(486,G-380),(540,G-366),(486,G-352)],w=1.1)
for i in range(5): s.rect(275+i*72,G-150,32,42,1); s.rect(275+i*72,G-90,32,42,1) if i!=2 else None
s.rect(424,G-80,52,80,1.1); T(s,450,G-195,'OBECNÍ ÚŘAD',16,False)
s.person(720,G+20,110); s.line(735,G-40,742,G-120,1.5); s.circ(742,G-124,5,1)
SCX(s);SC['urady']=s.svg()
# Vzdělání
s=S(W,H); base(s)
s.rect(220,G-160,330,160,1.4); s.path([(210,G-160),(385,G-230),(560,G-160)],True,1.4,fill=PAPER)
s.rect(365,G-270,40,50,1.1); s.path([(360,G-270),(385,G-295),(410,G-270)],True,1.1,fill=PAPER); s.circ(385,G-246,9,0.9)
for i in range(4): s.rect(245+i*76,G-130,40,50,1)
s.rect(370,G-70,30,70,1); T(s,385,G-178,'ŠKOLA',16,False)
for i,x in enumerate([600,630,660]): s.person(x,G+20,60-i*4,skirt=i==1)
s.rect(640,G-60,120,60,1.2,fill=PAPER); s.path([(645,G-62),(700,G-52),(755,G-62)],w=1); s.line(700,G-52,700,G-4,0.8)
for k in range(5): s.line(650,G-50+k*9,694,G-46+k*9,0.5); s.line(706,G-46+k*9,750,G-50+k*9,0.5)
s.rect(70,G-110,110,80,1.3); s.rect(78,G-102,94,64,0.8,fill='#e8dcc3'); s.path([(90,G-80),(105,G-90),(120,G-75),(140,G-88)],w=0.8)
SCX(s);SC['vzdelani']=s.svg()
# Rodina
s=S(W,H); base(s)
s.house(520,G,240,100,80,'tile',win=4)
xs=[150,190,240,275,305,330]; hs=[120,112,80,64,50,40]
for i,(x,h) in enumerate(zip(xs,hs)): s.person(x,G+30,h,skirt=i in(1,3))
s.path([(380,G+10),(470,G+10)],w=1.2); s.circ(425,G-10,45,1.2,a0=0,a1=180); s.line(390,G+10,380,G+30,1); s.line(460,G+10,470,G+30,1)
s.line(90,G-140,500,G-160,0.8)
for x in range(120,480,50): s.path([(x,G-141),(x,G-110),(x+24,G-110),(x+24,G-142)],w=0.8)
SCX(s);SC['rodina']=s.svg()
# Jména
s=S(W,H); sky(s,2)
s.path([(120,520),(450,470),(780,520),(780,640),(450,600),(120,640)],True,1.6,fill=PAPER); s.line(450,470,450,600,1.2)
for k in range(8):
    y0=500+k*13
    pts=[(150+x,y0+k*0.5+3*math.sin(x/6)+ (x)*0.0) for x in range(0,270,6)]; s.path(pts,w=0.6,j=0.4)
    pts=[(475+x,y0-12+x*0.05+3*math.sin(x/6)) for x in range(0,270,6)]; s.path(pts,w=0.6,j=0.4)
T(s,280,495,'Liber natorum',15)
s.rect(780,560,50,40,1.3); s.line(800,560,860,340,1.4); s.path([(860,340),(850,380),(820,450),(810,470)],w=1)
s.path([(860,340),(870,385),(840,450)],w=0.9)
s.rect(60,520,26,110,1.2); s.path([(73,520),(66,500),(73,480),(80,500),(73,520)],w=1); s.path([(40,630),(106,630)],w=1.2)
s.line(0,650,900,650,1.4)
s.mark=len(s.p)
SCX(s);SC['jmena']=s.svg()
# Za prací do světa
s=S(W,H); base(s,False)
grp(s,80,G,2.2,lambda s:train(s,0,0))
s.path([(0,G),(900,G)],w=0.6)
s.line(640,G+40,640,G-240,1.6)
for i,(t,dir) in enumerate([('Vídeň',1),('Budapešť',1),('Paříž',-1),('Amerika',-1)]):
    y=G-220+i*42; x0=640
    pts=[(x0,y),(x0+dir*150,y),(x0+dir*168,y+15),(x0+dir*150,y+30),(x0,y+30)]; s.path(pts,True,1.2,fill=PAPER); T(s,x0+dir*80,y+21,t,15)
s.path([(700,G+70),(840,G+70),(820,G+92),(720,G+92)],True,1.2,fill=PAPER); s.line(770,G+70,770,G+10,1); s.path([(770,G+14),(810,G+60),(770,G+60)],w=0.9)
for x in range(680,880,20): s.path([(x,G+100),(x+10,G+96),(x+20,G+100)],w=0.6)
s.person(520,G+30,90); s.line(530,G-20,550,G-30,1); s.rect(548,G-46,30,22,1)
SCX(s);SC['svet']=s.svg()
# Neobvyklé osudy
s=S(W,H); base(s,False)
s.rect(60,G-330,330,330,1.4)
for r in range(14):
    off=0 if r%2 else 22
    for x in range(60+off,390,44): s.line(x,G-r*24,x,G-r*24-24,0.6)
    s.line(60,G-r*24,390,G-r*24,0.6)
s.rect(160,G-260,130,110,1.4,fill='#e8dcc3')
for k in range(1,6): s.line(160+k*21.6,G-260,160+k*21.6,G-150,2)
s.path([(470,H),(600,G),(640,G-100)],w=1); s.path([(860,H),(700,G),(660,G-100)],w=1)
s.person(650,G+20,70); s.line(660,G-25,672,G-50,1); s.circ(676,G-56,9,1)
s.tree(820,G,110); s.tree(500,G-40,70,'pine')
SCX(s);SC['osudy']=s.svg()
# Rekordy
s=S(W,H); base(s,False)
s.path([(420,G),(430,G-120),(410,G-200)],w=2.2); s.path([(480,G),(470,G-120),(492,G-200)],w=2.2)
s.path([(430,G-150),(360,G-230)],w=1.8); s.path([(470,G-150),(560,G-240)],w=1.8); s.path([(450,G-180),(450,G-280)],w=1.6)
for (cx,cy,r) in [(450,G-330,85),(360,G-290,70),(545,G-295,72),(300,G-230,55),(600,G-235,58),(400,G-240,60),(500,G-250,62),(450,G-410,55),(370,G-380,50),(530,G-385,52)]:
    pts=[]
    for i in range(61):
        a=2*math.pi*i/60; q=r*(1+0.09*math.sin(9*a+cx)); pts.append((cx+q*math.cos(a),cy+q*0.8*math.sin(a)))
    s.path(pts,True,1.0,j=0.4,fill=PAPER)
    for _ in range(int(r/6)):
        a=R.uniform(0,6.28); rr=R.uniform(0.2,0.85)*r; x,y=cx+rr*math.cos(a),cy+rr*0.8*math.sin(a); s.path([(x-4,y),(x,y-3),(x+4,y)],w=0.6,j=0.1)
s.rect(330,G-30,240,10,1.2); s.line(340,G-20,340,G,1.1); s.line(560,G-20,560,G,1.1); s.rect(330,G-62,240,8,1)
s.person(410,G-20,80); s.person(480,G-20,78,skirt=True); s.line(395,G-50,385,G,1.2)
s.path([(720,G-120),(780,G-120),(750,G-80),(780,G-40),(720,G-40),(750,G-80)],True,1.4,fill=PAPER); s.line(715,G-120,785,G-120,1.8); s.line(715,G-40,785,G-40,1.8)
s.path([(740,G-54),(760,G-54),(750,G-70)],True,0.8,fill='#e8dcc3')
SCX(s);SC['rekordy']=s.svg()
# Ostatní
s=S(W,H); base(s)
s.path([(180,G+40),(260,G+10),(520,G+5),(620,G+40),(520,G+70),(260,G+72)],True,1.2,fill=PAPER)
for _ in range(12): x=R.uniform(260,540); y=R.uniform(G+25,G+60); s.line(x,y,x+20,y,0.5,seg=2)
for x,y in [(300,G+40),(350,G+50),(420,G+36)]:
    s.path([(x,y),(x+26,y),(x+30,y-6),(x+22,y-4),(x+20,y-16),(x+24,y-24),(x+18,y-26),(x+14,y-14),(x+4,y-8)],True,1,fill=PAPER)
s.rect(680,G-50,50,50,1.2); s.line(705,G-50,705,G-200,1.5); s.line(620,G-150,820,G-230,1.3); s.line(820,G-230,815,G-60,0.8)
s.house(120,G-10,90,60,70,'tile',win=1,chim=False); s.line(165,G-140,165,G-160,1); s.line(158,G-153,172,G-153,1)
SCX(s);SC['ostatni']=s.svg()

def fin(v): return v
SC2={}
for k,v in SC.items(): SC2[k]=v
json.dump(SC,open('./okruhy.json','w'),ensure_ascii=False)
open('/tmp/ok.html','w').write('<html><body style="background:#f4ecdb">'+''.join(f'<div style="display:inline-block;width:440px;margin:4px"><b>{k}</b>{v}</div>' for k,v in SC.items())+'</body></html>')
print({k:len(v) for k,v in SC.items()})
