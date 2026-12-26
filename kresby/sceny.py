import sys,json,math; sys.path.insert(0,'.')
from pero import S,R
def base(s,y=150):
    import math
    pts=[(x,y-38-14*math.sin(x/90)-6*math.sin(x/33)) for x in range(0,s.w+1,12)]
    s.path(pts,w=0.5,j=0.3)
    for (bx,by) in [(R.uniform(250,600),R.uniform(15,40)) for _ in range(3)]:
        s.path([(bx-5,by),(bx-2,by-3),(bx,by)],w=0.6,j=0.1); s.path([(bx,by),(bx+2,by-3),(bx+5,by)],w=0.6,j=0.1)
    s.ground(y); s.grass(0,s.w,y+3,60); return y
def ox(s,x,b):  # simple ox side
    s.path([(x,b-14),(x+4,b-22),(x+30,b-23),(x+36,b-20),(x+36,b-12),(x+30,b-10),(x+5,b-10)],True,1.0)
    s.path([(x+36,b-20),(x+44,b-21),(x+47,b-16),(x+43,b-13),(x+36,b-14)],w=1.0); s.line(x+42,b-21,x+46,b-26,0.8)
    for lx in (x+6,x+11,x+27,x+32): s.line(lx,b-10,lx,b,0.9)
    s.line(x,b-16,x-5,b-6,0.7)
def plough(s,x,b):
    s.line(x,b-3,x+22,b-3,1.0); s.line(x+4,b-3,x-4,b-18,1.0); s.line(x-4,b-18,x-8,b-18,1.0); s.path([(x+18,b-3),(x+24,b+1),(x+14,b-1)],w=1.0)
def cart(s,x,b,load='hay'):
    s.rect(x,b-24,60,8); s.wheel(x+10,b-9,9,8); s.wheel(x+50,b-9,9,8); s.line(x+60,b-20,x+80,b-14,1.0)
    if load=='hay':
        pts=[(x-2,b-24)]+[(x+i*6,b-44-4*math.sin(i/2)) for i in range(11)]+[(x+62,b-24)]; s.path(pts,w=0.9)
        for i in range(1,10): s.line(x+i*6,b-26,x+i*6+2,b-40,0.5,seg=2)
def train(s,x,b):
    s.rect(x,b-30,46,18); s.rect(x+46,b-42,20,30); s.rect(x+49,b-38,13,10,0.8)
    s.path([(x+8,b-30),(x+6,b-44),(x+16,b-44),(x+14,b-30)],w=1.0); s.smoke(x+10,b-50,5,-11)
    s.path([(x-6,b-12),(x+2,b-18)],w=1); s.wheel(x+12,b-8,8,8); s.wheel(x+32,b-8,8,8); s.wheel(x+56,b-9,9,8)
    for k in range(2):
        wx=x+72+k*62; s.rect(wx,b-36,56,24); s.path([(wx-2,b-36),(wx+28,b-42),(wx+58,b-36)],w=0.9)
        for i in range(3): s.rect(wx+5+i*17,b-32,11,9,0.7)
        s.wheel(wx+12,b-7,7,6); s.wheel(wx+44,b-7,7,6)
    s.line(x-20,b+1,x+220,b+1,1.2)
    for i in range(22): s.line(x-18+i*11,b+1,x-20+i*11,b+5,0.7,seg=1)
def bike(s,x,b):
    s.wheel(x,b-10,10,10,0.9); s.wheel(x+30,b-10,10,10,0.9)
    s.path([(x,b-10),(x+12,b-26),(x+28,b-26),(x+15,b-10),(x,b-10)],w=1.0); s.line(x+28,b-26,x+30,b-10,1.0); s.line(x+12,b-26,x+10,b-31,1); s.line(x+7,b-31,x+14,b-31,1.1); s.line(x+28,b-26,x+27,b-32,1); s.line(x+24,b-33,x+31,b-32,1)
def pole(s,x,b,h=60):
    s.line(x,b,x,b-h,1.2); s.line(x-9,b-h+6,x+9,b-h+6,1.0)
def wires(s,xs,b,h=60):
    for i in range(len(xs)-1):
        a,c=xs[i],xs[i+1]; pts=[(a+(c-a)*t/8,b-h+6+6*math.sin(math.pi*t/8)) for t in range(9)]; s.path(pts,w=0.5)
def tractor(s,x,b):
    s.wheel(x+48,b-17,17,10,1.1); s.circ(x+48,b-17,13,0.6); s.wheel(x+8,b-9,9,8)
    s.path([(x,b-20),(x,b-30),(x+30,b-30),(x+30,b-36),(x+52,b-36),(x+60,b-48),(x+64,b-48)],w=1.1); s.line(x+30,b-30,x+30,b-20,1.0); s.line(x,b-20,x+30,b-20,1)
    s.line(x+10,b-30,x+10,b-40,1.0); s.smoke(x+10,b-46,3,-8); s.path([(x+40,b-36),(x+40,b-44),(x+36,b-46)],w=0.9)
def car_old(s,x,b):  # 1930s bus
    s.path([(x,b-10),(x,b-34),(x+6,b-40),(x+86,b-40),(x+90,b-34),(x+90,b-10)],True,1.1)
    for i in range(6): s.rect(x+6+i*13,b-35,10,10,0.7)
    s.path([(x+90,b-24),(x+106,b-22),(x+108,b-10),(x+90,b-10)],w=1.0); s.wheel(x+18,b-8,8,6); s.wheel(x+92,b-8,8,6)
def car(s,x,b,kind='sedan'):
    if kind=='sedan':
        s.path([(x,b-8),(x,b-20),(x+14,b-22),(x+24,b-34),(x+58,b-34),(x+68,b-22),(x+90,b-20),(x+90,b-8)],True,1.1)
        s.line(x+40,b-34,x+40,b-22,0.8); s.line(x+24,b-22,x+68,b-22,0.6)
    else:
        s.path([(x,b-8),(x,b-22),(x+18,b-26),(x+32,b-38),(x+64,b-38),(x+80,b-26),(x+92,b-22),(x+94,b-8)],True,1.1)
        s.path([(x+34,b-36),(x+48,b-36),(x+48,b-27),(x+24,b-27)],w=0.7); s.path([(x+52,b-36),(x+64,b-36),(x+74,b-27),(x+52,b-27)],w=0.7)
    s.circ(x+20,b-8,8,1.0,fill='#fbf6ea'); s.circ(x+72,b-8,8,1.0,fill='#fbf6ea'); s.circ(x+20,b-8,3,0.6); s.circ(x+72,b-8,3,0.6)
def panel(s,x,b,w,h,cols,rows):
    s.rect(x,b-h,w,h)
    for r in range(rows):
        for c in range(cols): s.rect(x+4+c*(w-8)/cols,b-h+5+r*(h-10)/rows,(w-8)/cols-4,(h-10)/rows-5,0.5)
def tv_ant(s,x,y):
    s.line(x,y,x,y-14,0.9); 
    for i in range(3): s.line(x-6+i,y-12+i*3,x+6-i,y-12+i*3,0.7,seg=1)
def solar(s,x,y,w,ang=10):
    s.path([(x,y),(x+w,y),(x+w-6,y-ang),(x-6,y-ang)],True,0.8)
    for i in range(1,4): s.line(x+w*i/4,y,x+w*i/4-6,y-ang,0.5,seg=1)
def turbine(s,x,b,h=90):
    s.path([(x-2,b),(x-1,b-h),(x+1,b-h),(x+2,b)],w=1.0)
    for a in (90,210,330):
        r=math.radians(a); s.path([(x,b-h),(x+30*math.cos(r),b-h-30*math.sin(r))],w=1.1)
def phone_big(s,x,y,smart=False):
    if smart:
        s.rect(x,y,30,56,1.2); s.rect(x+3,y+6,24,42,0.7); s.circ(x+15,y+52,2,0.6)
        for i in range(3):
            for j in range(4): s.rect(x+5+i*7.5,y+9+j*9,5,5,0.5)
    else:
        s.rect(x,y,22,58,1.2); s.line(x+16,y,x+16,y-14,1.1); s.rect(x+4,y+6,14,12,0.7)
        for i in range(3):
            for j in range(4): s.circ(x+6+i*5,y+24+j*7,1.6,0.6)
def monitor(s,x,b):
    s.path([(x,b-52),(x+60,b-52),(x+56,b-14),(x+4,b-14)],True,1.1); s.rect(x+7,b-47,46,28,0.7)
    s.path([(x+20,b-14),(x+18,b-6),(x+42,b-6),(x+40,b-14)],w=1); s.path([(x-8,b),(x+68,b),(x+64,b-5),(x-4,b-5)],True,0.9)
def laptop(s,x,b):
    s.path([(x+6,b-6),(x+10,b-44),(x+70,b-44),(x+74,b-6)],w=1.1); s.rect(x+14,b-40,52,30,0.6); s.path([(x,b),(x+80,b),(x+74,b-6),(x+6,b-6)],True,1.0)

SC={}
s=S(); b=base(s)
s.church(470,b-6); s.tree(560,b,48); s.tree(600,b,40,'pine'); s.house(330,b-2,70,34,30,'thatch',win=2); s.house(230,b,52,26,24,'thatch',win=1,chim=False)
s.furrows(0,200,b-6,b+16,9,90); ox(s,40,b-8); ox(s,84,b-10); plough(s,140,b-6); s.person(170,b-4,30); SC['1680']=s.svg()

s=S(); b=base(s)
s.house(40,b,90,36,28,'thatch',win=3); s.house(150,b,70,34,26,'tile',win=2)
s.rect(300,b-46,80,46); s.path([(296,b-46),(340,b-66),(384,b-46)],w=1.2); s.rect(334,b-82,12,18); s.path([(332,b-82),(340,b-92),(348,b-82)],w=1); s.circ(340,b-74,3,0.6)
for i in range(4): s.rect(306+i*19,b-36,10,13,0.8)
s.rect(336,b-20,9,20,0.8)
for i in range(3): s.person(410+i*12,b,18+i*1.5)
s.person(470,b,30)
for i in range(6):
    x=520+i*18; s.line(x,b,x,b-8,0.8); s.circ(x,b-12,4.5,0.7); s.circ(x-4,b-8,3,0.6); s.circ(x+4,b-8,3,0.6)
s.tree(615,b,44); SC['1750']=s.svg()

s=S(); b=base(s)
s.rect(400,b-60,150,46); s.path([(394,b-60),(418,b-80),(532,b-80),(556,b-60)],w=1.2); s.rect(462,b-96,26,36); s.path([(460,b-96),(475,b-112),(490,b-96)],w=1.1)
for i in range(7): s.rect(408+i*20,b-52,10,14,0.7); s.rect(408+i*20,b-32,10,14,0.7)
s.line(390,b-14,560,b-14,0.8); s.tree(580,b-2,50); s.tree(372,b-2,40)
for i in range(4): s.person(60+i*42,b-2,28,'scythe')
s.person(250,b-2,26,'rake',skirt=True); s.person(285,b-2,26,'rake',skirt=True)
for i in range(5):
    x=40+i*55; s.path([(x,b+12),(x+6,b-6),(x+12,b+12)],w=0.8); s.line(x+6,b-6,x+6,b-10,0.8)
SC['1800']=s.svg()

s=S(); b=base(s,150)
s.house(20,b,70,32,26,'tile',win=2); s.house(110,b,56,28,22,'thatch',win=1)
s.path([(200,b),(230,b-24),(560,b-24),(600,b)],w=0.9); train(s,260,b-24); pole(s,610,b,66)
s.person(196,b,26); s.tree(630,b,44); SC['1850']=s.svg()

s=S(); b=base(s)
s.house(20,b,82,34,26,'tile',win=3); s.rect(130,b-40,40,40); s.path([(126,b-40),(150,b-58),(174,b-40)],w=1.2); s.rect(144,b-68,12,12); s.circ(150,b-62,2.5,0.6)
s.rect(138,b-30,24,30,0.9); s.line(150,b-30,150,b,0.6)
bike(s,210,b); pole(s,290,b,70); pole(s,420,b,70); pole(s,550,b,70); wires(s,[290,420,550],b,70)
s.rect(330,b-44,70,30); s.path([(326,b-44),(334,b-54),(396,b-54),(404,b-44)],w=1); s.wheel(345,b-10,10,8); s.wheel(388,b-10,10,8); s.line(330,b-30,300,b-26,1)
s.smoke(390,b-62,3,8); s.rect(384,b-56,8,12,0.8)
s.person(440,b,28); s.person(458,b,26,skirt=True); s.tree(500,b,50); s.tree(600,b,44); SC['1880']=s.svg()

s=S(); b=base(s)
s.house(20,b,84,36,26,'tile',win=3); pole(s,130,b,70); pole(s,300,b,70); wires(s,[130,300],b,70)
car_old(s,160,b); bike(s,300,b)
s.rect(390,b-60,44,60); s.path([(386,b-60),(412,b-78),(438,b-60)],w=1.2); s.rect(396,b-50,32,14,0.7); s.line(412,b-78,412,b-96,1); s.line(404,b-92,420,b-92,0.8)
s.rect(470,b-28,56,28); s.rect(480,b-22,28,16,0.7); s.circ(516,b-14,4,0.7); s.circ(516,b-22,2,0.5)
s.line(470,b-28,470,b-30,0.5); s.person(550,b,28); s.tree(610,b,50); SC['1915']=s.svg()

s=S(); b=base(s)
s.furrows(0,330,b-10,b+18,12,170); tractor(s,90,b-6)
s.rect(370,b-44,120,44); s.path([(366,b-44),(430,b-68),(494,b-44)],w=1.2); s.rect(410,b-30,40,30,0.9); s.line(430,b-30,430,b,0.6); s.circ(430,b-54,4,0.7)
s.house(520,b,74,34,24,'tile',win=2); tv_ant(s,570,b-58); pole(s,350,b,70); SC['1945']=s.svg()

s=S(); b=base(s)
panel(s,30,b,110,100,6,8); panel(s,150,b,90,80,5,6)
car(s,270,b,'sedan'); s.tree(390,b,46)
s.house(440,b,70,32,30,'tile',win=2,chim=True); s.rect(530,b-22,40,22); s.path([(526,b-22),(550,b-38),(574,b-22)],w=1.1); s.rect(544,b-14,10,14,0.7)
tv_ant(s,480,b-60); s.tree(610,b,40,'pine'); SC['1968']=s.svg()

s=S(); b=base(s)
monitor(s,40,b-4); phone_big(s,140,b-62)
s.rect(220,b-70,180,70); s.path([(214,b-70),(406,b-70)],w=1.4); s.rect(236,b-88,148,16,0.9)
for i in range(4): s.rect(232+i*42,b-60,34,34,0.7)
s.rect(296,b-22,28,22,0.8)
s.path([(440,b-34),(476,b-34),(470,b-14),(446,b-14)],True,1.0); s.line(440,b-34,434,b-40,0.9); s.circ(448,b-8,4,0.7); s.circ(468,b-8,4,0.7)
for i in range(1,4): s.line(440+i*9,b-34,442+i*7,b-14,0.4)
car(s,510,b,'h'); SC['1989']=s.svg()

s=S(); b=base(s)
laptop(s,30,b-6)
s.path([(140,b),(250,b-30),(640,b-30)],w=0.9); s.path([(160,b+4),(270,b-24),(640,b-24)],w=0.6)
car(s,300,b-26,'h'); car(s,450,b-26,'sedan')
for i in range(12):
    a=2*math.pi*i/12; x=590+16*math.cos(a); y=70+16*math.sin(a); s.path([(x,y-3),(x+1,y),(x+3,y),(x+1,y+2),(x+2,y+4),(x,y+3),(x-2,y+4),(x-1,y+2),(x-3,y),(x-1,y)],True,0.5)
s.line(612,b-30,612,52,0.9); s.rect(560,52,52,38,0.8)
phone_big(s,240,b-90); SC['2000']=s.svg()

s=S(); b=base(s)
phone_big(s,30,b-70,True)
s.house(100,b,110,46,34,'tile',win=3); solar(s,124,b-58,40,10); solar(s,170,b-60,30,8)
car(s,240,b,'h'); s.rect(340,b-34,8,34,0.9); s.path([(338,b-34),(350,b-34)],w=1); s.line(344,b-20,334,b-12,0.7); s.path([(334,b-12),(330,b-8),(320,b-10)],w=0.7)
turbine(s,480,b,100); turbine(s,560,b,80); s.tree(620,b,46); SC['2010']=s.svg()

json.dump(SC,open('./sceny.json','w'),ensure_ascii=False)
html='<html><body style="background:#f4ecdb">'+''.join(f'<h3>{k}</h3><div style="width:640px">{v}</div>' for k,v in SC.items())+'</body></html>'
open('/tmp/sc.html','w').write(html)
