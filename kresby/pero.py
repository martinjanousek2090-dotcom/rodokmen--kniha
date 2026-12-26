import math, random, json
R=random.Random(7)
INK='#2e2418'
PAPER='#f4ecdb'
class S:
    def __init__(s,w=640,h=170): s.w,s.h=w,h; s.p=[]
    def _wob(s,pts,j=0.6):
        return [(x+R.uniform(-j,j),y+R.uniform(-j,j)) for x,y in pts]
    def path(s,pts,closed=False,w=1.1,j=0.5,fill=None):
        pts=s._wob(pts,j)
        d='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+(' Z' if closed else '')
        s.p.append(f'<path d="{d}" fill="{fill or "none"}" stroke="{INK}" stroke-width="{w}"/>')
    def line(s,x1,y1,x2,y2,w=1.1,seg=None):
        L=math.hypot(x2-x1,y2-y1); n=seg or max(2,int(L/14))
        s.path([(x1+(x2-x1)*i/n,y1+(y2-y1)*i/n) for i in range(n+1)],w=w)
    def rect(s,x,y,w,h,lw=1.1,fill=PAPER):
        s.path([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],True,lw,fill=fill)
    def circ(s,cx,cy,r,lw=1.1,n=None,a0=0,a1=360,fill=None):
        n=n or max(10,int(r*1.2))
        s.path([(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)],w=lw,j=0.25,fill=fill)
    def hatch(s,x,y,w,h,step=4,ang=1,lw=0.6):
        # diagonal hatch inside rect
        for k in range(int(-h),int(w),step):
            x1,y1=x+k,y+h; x2,y2=x+k+h*ang,y
            # clip
            if x1<x: y1-= (x-x1)/ang; x1=x
            if x2>x+w: y2+= (x2-x-w)/ang; x2=x+w
            if y1>=y2 and x2>x1: s.line(x1,y1,x2,y2,lw,seg=2)
    def ground(s,y,x0=0,x1=None,amp=2):
        x1=x1 or s.w; pts=[(x,y+amp*math.sin(x/37)+R.uniform(-.6,.6)) for x in range(int(x0),int(x1)+1,10)]
        s.path(pts,w=1.2)
    def grass(s,x0,x1,y,n=30):
        for i in range(n):
            x=R.uniform(x0,x1); h=R.uniform(2,5); s.line(x,y,x+R.uniform(-1.5,1.5),y-h,0.6,seg=1)
    def furrows(s,x0,x1,y0,y1,n=8,vx=None):
        vx=vx if vx is not None else (x0+x1)/2
        for i in range(n+1):
            xb=x0+(x1-x0)*i/n; s.line(vx+(xb-vx)*0.35,y0,xb,y1,0.6)
    def tree(s,x,base,h=40,kind='leaf'):
        if kind=='leaf':
            s.line(x,base,x,base-h*0.45,1.3); s.line(x,base-h*0.3,x-6,base-h*0.5,0.9); s.line(x,base-h*0.33,x+5,base-h*0.55,0.9)
            r=h*0.32
            for (dx,dy,rr) in [(0,-h*0.68,r),(-r*0.7,-h*0.55,r*0.75),(r*0.7,-h*0.56,r*0.75),(0,-h*0.45,r*0.7)]:
                n=14; pts=[]
                for i in range(n+1):
                    a=2*math.pi*i/n; q=rr*(1+0.18*math.sin(5*a)) ; pts.append((x+dx+q*math.cos(a),base+dy+q*math.sin(a)))
                s.path(pts,w=0.9,j=0.8,fill=PAPER)
        else:
            s.line(x,base,x,base-h,1.1)
            for i in range(6):
                yy=base-h*0.15-i*h*0.15; ww=h*0.32*(1-i/7)
                s.path([(x-ww,yy),(x,yy-h*0.2),(x+ww,yy)],w=0.9)
    def house(s,x,base,w,h,rh,roof='tile',win=2,door=True,chim=True):
        top=(x+w/2,base-h-rh)
        if chim:
            cx=x+w*0.68; s.rect(cx,base-h-rh*0.75,6,rh*0.4)
        s.rect(x,base-h,w,h)
        s.path([(x-5,base-h),top,(x+w+5,base-h)],True,w=1.2,fill=PAPER)
        if roof=='thatch':
            for i in range(1,18):
                t=i/18; xa=x-5+(w/2+5)*t*2 if t<.5 else None
            for k in range(1,14):
                t=k/14; xl=x-5+t*(w+10)
                yt=base-h-rh*(1-abs(xl-top[0])/(w/2+5))
                s.line(xl,base-h,xl+(top[0]-xl)*0.25,yt+(base-h-yt)*0.25,0.6,seg=2)
        elif roof=='tile':
            for k in range(1,5):
                t=k/5; y=base-h-rh*t; half=(w/2+5)*(1-t)
                s.line(top[0]-half,y,top[0]+half,y,0.5)
        for i in range(win):
            wx=x+w*(i+1)/(win+1.6)-5; s.rect(wx,base-h*0.62,10,11,0.9); s.line(wx+5,base-h*0.62,wx+5,base-h*0.62+11,0.5); s.line(wx,base-h*0.62+5.5,wx+10,base-h*0.62+5.5,0.5)
        if door: s.rect(x+w-16,base-h*0.55,9,h*0.55,0.9)
    def church(s,x,base,onion=True):
        s.rect(x,base-34,46,34); s.path([(x-3,base-34),(x+23,base-50),(x+49,base-34)],True,w=1.2,fill=PAPER)
        tx=x+46; s.rect(tx,base-62,16,62)
        if onion:
            s.path([(tx-1,base-62),(tx+3,base-70),(tx+1,base-76),(tx+8,base-84),(tx+15,base-76),(tx+13,base-70),(tx+17,base-62)],w=1.1)
            s.line(tx+8,base-84,tx+8,base-92,0.9); s.line(tx+5,base-89,tx+11,base-89,0.9)
        else:
            s.path([(tx-1,base-62),(tx+8,base-86),(tx+17,base-62)],w=1.1); s.line(tx+8,base-86,tx+8,base-93,0.9)
        s.path([(tx+5,base-40),(tx+5,base-48),(tx+8,base-51),(tx+11,base-48),(tx+11,base-40)],w=0.8)
        s.rect(x+8,base-22,7,12,0.8); s.rect(x+26,base-22,7,12,0.8)
    def wheel(s,cx,cy,r,sp=8,lw=1.0):
        s.circ(cx,cy,r,lw); s.circ(cx,cy,r*0.18,0.7)
        for i in range(sp):
            a=2*math.pi*i/sp; s.line(cx,cy,cx+r*math.cos(a),cy+r*math.sin(a),0.6,seg=1)
    def smoke(s,x,y,n=4,dx=10):
        for i in range(n):
            s.circ(x+i*dx,y-i*7,4+i*1.6,0.7,a0=200,a1=520)
    def person(s,x,base,h=26,tool=None,skirt=False):
        hd=h*0.12; s.circ(x,base-h+hd,hd,0.9)
        nk=base-h+2*hd; hip=base-h*0.45
        if skirt:
            s.path([(x-2,nk+2),(x-h*0.2,base-2),(x+h*0.2,base-2),(x+2,nk+2)],w=0.9)
        else:
            s.line(x,nk,x,hip,1.0); s.line(x,hip,x-4,base,1.0); s.line(x,hip,x+4,base,1.0)
        s.line(x,nk+3,x+6,hip-1,0.9); s.line(x,nk+3,x-5,hip,0.9)
        if tool=='scythe':
            s.line(x+6,hip-1,x+3,base-h-6,1.0); s.circ(x+16,base-h-4,13,0.9,a0=190,a1=260)
        if tool=='rake':
            s.line(x+6,hip-1,x+12,base-h-4,1.0); s.line(x+7,base-h-6,x+17,base-h-2,0.9)
    def svg(s):
        return f'<svg viewBox="0 0 {s.w} {s.h}" xmlns="http://www.w3.org/2000/svg" stroke-linecap="round" stroke-linejoin="round">'+''.join(s.p)+'</svg>'
