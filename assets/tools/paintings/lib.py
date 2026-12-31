import math,random
INK="#3b2016";GOLD="#d9a93a"
R=random.Random(7)
_id=[0]
defs=[]
def uid(p="u"):
    _id[0]+=1;return f"{p}{_id[0]}"
def f(v):return f"{v:.1f}"
def cr(p,closed=False,t=.5):
    n=len(p);g=(lambda i:p[i%n]) if closed else (lambda i:p[max(0,min(n-1,i))])
    d=f"M{f(p[0][0])} {f(p[0][1])}"
    for i in range(n if closed else n-1):
        a,b,c,e=g(i-1),g(i),g(i+1),g(i+2);k=t/3*2/1.0*.5*1
        d+=f"C{f(b[0]+(c[0]-a[0])/6)} {f(b[1]+(c[1]-a[1])/6)} {f(c[0]-(e[0]-b[0])/6)} {f(c[1]-(e[1]-b[1])/6)} {f(c[0])} {f(c[1])}"
    return d+("Z" if closed else "")
def P(d,fill="none",s=INK,w=1.5,o=1,x=""):
    w=w*.8 if s==INK else w
    return f'<path d="{d}" fill="{fill}" stroke="{s}" stroke-width="{w:.2f}" opacity="{o}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
def C(x,y,r,fill,s="none",w=0,x_=""):return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}" stroke="{s}" stroke-width="{w}" {x_}/>'
def G(c,tf="",x=""):return f'<g transform="{tf}" {x}>{c}</g>'
def rect(x,y,w,h,fill,s="none",sw=0,ex=""):return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{fill}" stroke="{s}" stroke-width="{sw}" {ex}/>'
def lg(a,b,c=None,x2=0,y2=1):
    i=uid("g");m=f'<stop offset=".5" stop-color="{b}"/>' if c else "";e=c or b
    defs.append(f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{a}"/>{m}<stop offset="1" stop-color="{e}"/></linearGradient>');return f"url(#{i})"
def clip(d,c):
    i=uid("c");defs.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>');return f'<g clip-path="url(#{i})">{c}</g>'
def sample(p,n):
    """n points along catmull-rom through p"""
    out=[];m=len(p)-1
    for k in range(n+1):
        u=k/n*m;i=min(int(u),m-1);t=u-i
        a,b,c,e=p[max(0,i-1)],p[i],p[i+1],p[min(m,i+2)]
        out.append(tuple(.5*((2*b[j])+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-e[j])*t*t+(3*b[j]-a[j]-3*c[j]+e[j])*t**3) for j in(0,1)))
    return out
def normals(q):
    r=[]
    for i in range(len(q)):
        a,b=q[max(0,i-1)],q[min(len(q)-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;r.append((-dy/l,dx/l))
    return r
def lerpw(ws,u):
    m=len(ws)-1;i=min(int(u*m),m-1);t=u*m-i;t=t*t*(3-2*t);return ws[i]*(1-t)+ws[i+1]*t
def rib(p,ws,n=24):
    q=sample(p,n);N=normals(q)
    L=[(q[i][0]+N[i][0]*lerpw(ws,i/n),q[i][1]+N[i][1]*lerpw(ws,i/n)) for i in range(n+1)]
    Rr=[(q[i][0]-N[i][0]*lerpw(ws,i/n),q[i][1]-N[i][1]*lerpw(ws,i/n)) for i in range(n+1)]
    return cr(L+Rr[::-1],True)
def union(ds,fill,w=1.6,s=INK):
    return "".join(P(d,fill,s,w*2) for d in ds)+"".join(P(d,fill,fill if fill[0]=="#" else "none",.4) for d in ds)
def flower(x,y,r,c,c2="#f4d35e",n=5,a=0):
    o=""
    for i in range(n):
        t=a+i*2*math.pi/n;o+=C(x+math.cos(t)*r*.62,y+math.sin(t)*r*.62,r*.48,c,INK,.5)
    return o+C(x,y,r*.32,c2,INK,.4)
def tuft(x,y,s=1,c=None):
    c=c or R.choice(["#d8432f","#f3efe2","#e58aa0","#3d62ad","#f0b43c"]);o=""
    for a in(-70,-40,-12,15,42,70):
        t=math.radians(a-90);l=(16 if abs(a)<50 else 11)*s
        ex,ey=x+math.cos(t)*l,y+math.sin(t)*l;o+=P(f"M{f(x-1)} {f(y)}Q{f((x+ex)/2-3)} {f((y+ey)/2)} {f(ex)} {f(ey)}Q{f((x+ex)/2+3)} {f((y+ey)/2)} {f(x+1)} {f(y)}Z","#3f7a4a","#24502f",.5)
    for dx,dy in((-10,-20),(0,-27),(10,-19)):
        o+=P(f"M{f(x)} {f(y)}L{f(x+dx*s)} {f(y+dy*s)}","none","#2f6239",.8)+flower(x+dx*s,y+dy*s,4.6*s,c)
    return o
def field(x0,y0,x1,y1,step=62,s=1,avoid=lambda x,y:False):
    o="";r=0;y=y0
    while y<y1:
        x=x0+(step/2 if r%2 else 0)
        while x<x1:
            X,Y=x+R.uniform(-9,9),y+R.uniform(-7,7)
            if not avoid(X,Y):o+=tuft(X,Y,s*R.uniform(.8,1.08))
            x+=step
        y+=step*.72;r+=1
    return o
ROCK=[("#f1d9e6","#b48cc0","#7d5a9c"),("#f8dccb","#e39f8f","#b3605f"),("#dfeaf3","#8fb3d6","#4f77ad"),("#fbedc4","#e6bf73","#b98238"),("#e2f0dc","#9cc7a6","#56906f")]
def lump(x,y,w,h,pal,lean=0):
    k=R.randint(4,6);pts=[];ph=R.uniform(0,3)
    n=26
    for i in range(n+1):
        t=math.pi*(1-i/n);kn=.84+.2*abs(math.sin(t*k/1.0+ph))
        pts.append((x+math.cos(t)*w/2*kn+lean*math.sin(t)*w*.35,y-math.sin(t)**.8*h*kn))
    base=[(x+w*.42,y+h*.25),(x-w*.42,y+h*.25)]
    d=cr(pts+base,True);o=P(d,lg(*pal),INK,1.3);inner=""
    for s in(.92,.84,.76,.68,.6,.52,.42):
        q=[(x+(a-x)*s,y+(b-y)*s+ (1-s)*3) for a,b in pts];inner+=P(cr(q),"none",pal[2],.75,.5)
    for i in range(2,n-1):
        a,b=pts[i];inner+=P(f"M{f(a)} {f(b)}L{f(x+(a-x)*.9)} {f(y+(b-y)*.9)}","none",pal[2],.6,.6)
    a,b=pts[n//2-3];inner+=P(cr([(x+(p-x)*.93,y+(q-y)*.94) for p,q in pts[5:14]]),"none","#fff",2.2,.6)
    return o+inner
def rocks(ridge,depth,size=90,pals=None,rows=4):
    """ridge: list of pts, rocks fill beneath to depth"""
    o="";pals=pals or ROCK
    for r in range(rows):
        q=sample(ridge,int((ridge[-1][0]-ridge[0][0])/(size*.55)));L=[]
        for i,(x,y) in enumerate(q):
            z=size*R.uniform(.75,1.35);L.append((R.random(),x+R.uniform(-12,12)+(size*.27 if r%2 else 0),y+depth*r/rows+R.uniform(-14,14),z,pals[(i//2+r)%len(pals)]))
        L.sort()
        for _,x,y,z,p in L:o+=lump(x,y+z*.5,z,z*R.uniform(1,1.5),p,R.uniform(-.5,.7))
    return o
def cloud(x,y,s=1,flip=1,c="#f7f3ea",c2="#5d8bc4"):
    cs=[(0,0,20),(26,-14,24),(58,-6,20),(84,-18,17),(-26,6,15),(40,12,15),(108,-6,12)]
    tail=rib([(110,-4),(150,8),(190,-8),(238,2)],[11,8,5,0]);tail2=rib([(-28,8),(-64,16),(-92,4),(-130,12)],[10,7,4,0])
    cd=[f"M{a-r} {b}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z" for a,b,r in cs]
    o=union([tail,tail2]+cd,c,1.5,"#27406f")
    for a,b,r in cs:
        sp=[(a+math.cos(t*.55)*r*(.82-t*.055),b+math.sin(t*.55)*r*(.82-t*.055)) for t in range(0,14)];o+=P(cr(sp),"none",c2,2.1,.9)
    o+=P(cr(sample([(112,-3),(150,8),(190,-8),(225,0)],12)),"none",c2,1.6,.8)+P(cr(sample([(-30,8),(-64,16),(-92,4),(-120,10)],12)),"none",c2,1.6,.8)
    return G(o,f"translate({x} {y}) scale({s*flip} {s})")
def cypress(x,y,h,w=None):
    w=w or h*.2;pts=[(x,y-h),(x+w*.22,y-h*.78),(x+w*.45,y-h*.5),(x+w*.5,y-h*.25),(x+w*.3,y-h*.06),(x,y-h*.02),(x-w*.3,y-h*.06),(x-w*.5,y-h*.25),(x-w*.45,y-h*.5),(x-w*.22,y-h*.78)]
    d=cr(pts,True);o=rect(x-w*.06,y-h*.05,w*.12,h*.09,"#7a4a2a",INK,1)+P(d,lg("#2f6b4a","#143d33"),INK,1.5);m=""
    yy=y-h
    while yy<y:
        xx=x-w*.6+(8 if int((yy)/11)%2 else 0)
        while xx<x+w*.6:
            m+=P(f"M{f(xx-5)} {f(yy)}q5 -11 10 0","none","#7fb07a",1.1,.75);xx+=13
        yy+=11
    return o+clip(d,m)
def blossom(x,y,h,c="#f3b6c2",seed=3,lean=0):
    r=random.Random(seed);br=[];fl=[]
    def go(x,y,a,l,w,d):
        x2,y2=x+math.cos(a)*l,y+math.sin(a)*l;mx,my=(x+x2)/2+r.uniform(-.14,.14)*l,(y+y2)/2+r.uniform(-.1,.1)*l
        br.append(rib([(x,y),(mx,my),(x2,y2)],[w,w*.85,w*.66],10))
        if d<3:
            for k in range(3):fl.append((mx+r.uniform(-15,15),my+r.uniform(-15,15)))
        if d==0:
            for k in range(5):fl.append((x2+r.uniform(-20,20),y2+r.uniform(-20,20)))
            return
        for s in((-1,1) if d<4 else (-1,1,.1)):go(x2,y2,a+s*r.uniform(.32,.68),l*r.uniform(.66,.82),w*.64,d-1)
    go(x,y,-math.pi/2+lean,h*.3,h*.03,4)
    o=union(br,"#8a5a3c",1.1)
    for a,b in fl:
        t=r.random()*6;o+=P(f"M{f(a)} {f(b)}q{f(math.cos(t)*7-4)} {f(math.sin(t)*7-4)} {f(math.cos(t)*13)} {f(math.sin(t)*13)}q{f(-math.cos(t)*7+4)} {f(-math.sin(t)*7+4)} {f(-math.cos(t)*13)} {f(-math.sin(t)*13)}","#5f9a5a","#2f6239",.5)
    for a,b in fl:o+=flower(a,b,r.uniform(6.5,9),r.choice([c,"#fff3f0",c]),a=r.random())
    return o
def feather(p,ws,c,c2,barb=9,rb=GOLD,w=1.3):
    q=sample(p,34);N=normals(q);o=""
    for i in range(3,33,2):
        W=lerpw(ws,i/34);
        for s in(1,-1):
            bx,by=q[i][0]+N[i][0]*W*s*.6,q[i][1]+N[i][1]*W*s*.6;tx,ty=q[min(34,i+1)][0]-q[i-1][0],q[min(34,i+1)][1]-q[i-1][1];l=math.hypot(tx,ty) or 1;tx/=l;ty/=l
            k=barb*(.5+W/max(ws));e=(bx+N[i][0]*s*k*.95+tx*k*1.3,by+N[i][1]*s*k*.95+ty*k*1.3)
            o+=P(f"M{f(bx-tx*k*.6)} {f(by-ty*k*.6)}Q{f(bx+N[i][0]*s*k)} {f(by+N[i][1]*s*k)} {f(e[0])} {f(e[1])}Q{f(bx+tx*k*.8)} {f(by+ty*k*.8)} {f(bx+tx*k*.5)} {f(by+ty*k*.5)}Z",c2,INK,.9)
    o+=P(rib(p,ws,30),c,INK,w)+P(cr(q),"none",rb,1.8)
    for i in range(4,32,3):
        W=lerpw(ws,i/34)*.72
        for s in(1,-1):
            tx,ty=q[i+1][0]-q[i-1][0],q[i+1][1]-q[i-1][1];o+=P(f"M{f(q[i][0])} {f(q[i][1])}l{f(N[i][0]*W*s+tx*.5)} {f(N[i][1]*W*s+ty*.5)}","none",rb,1,.85)
    return o
def flame(p,w,cs=("#d8402a","#f08a2c","#f9d35c")):
    return P(rib(p,[w*.5,w,w*.72,w*.4,0],22),cs[0],"#7d1f14",1.2)+P(rib([(a,b+w*.22) for a,b in p[:-1]]+[((p[-1][0]*2+p[-2][0])/3,(p[-1][1]*2+p[-2][1])/3)],[w*.3,w*.62,w*.44,w*.2,0],22),cs[1],"none",0)+P(rib([(a,b+w*.4) for a,b in p[:-1]],[w*.15,w*.32,w*.2,0],18),cs[2],"none",0)
def face(x,y,s=1,flip=1,skin="#f6d9bd",beard=None,hair="#241914",female=False):
    o=P("M-15 -8C-17 6 -11 21 1 22C12 21 17 8 15 -6C14 -20 -12 -21 -15 -8Z",skin,INK,1.2)
    if beard:o+=P("M-14 2C-15 22 -6 36 6 40C14 32 18 14 15 0C12 9 9 9 5 9C1 7 -8 12 -14 2Z",beard,INK,1)+"".join(P(f"M{-9+k*3.6} {8+abs(k-3)*-1.2+4}q{1+k*.3} 9 {4-k*.2} {19-abs(k-3)*2}","none","#fff",.5,.35) for k in range(7))
    o+=P("M-7 -5Q-2 -9 3 -5.5","none",hair,1.6)+P("M7 -5.8Q11 -8.5 14 -5","none",hair,1.5)
    o+=P("M-6 0Q-2 -3.6 3 0Q-2 2 -6 0Z","#fff",hair,.9)+P("M7.5 0Q11 -3.2 14 -.2Q11 1.6 7.5 0Z","#fff",hair,.9)+C(-1,-.6,1.5,hair)+C(11,-.6,1.4,hair)
    o+=P("M6 0Q8.6 6 5.6 7.4","none",INK,1)+P("M2.4 12.4Q5 10.6 8.4 12.2Q5 15 2.4 12.4Z","#c4382f","none",0)+C(-8,8,3,"#eb9a86",x_='opacity=".45"')
    if female:o+=P("M-15 -10C-24 8 -20 28 -25 40","none",hair,3)+P("M15 -10C20 6 15 20 19 32","none",hair,2.4)
    return G(o,f"translate({x} {y}) scale({s*flip} {s})")
def crown(x,y,s=1):
    return G(P("M-17 0L-21 -20L-11 -11L-7 -28L0 -13L7 -28L11 -11L21 -20L17 0Q0 6 -17 0Z",GOLD,INK,1.2)+C(0,-5,2.6,"#c4382f")+C(-9,-4,2,"#2b4fa0")+C(9,-4,2,"#2b4fa0"),f"translate({x} {y}) scale({s})")
def turban(x,y,s=1,c="#fbf6ea",c2="#c4382f"):
    o=P("M-3 -20L3 -46L7 -20Z",c2,INK,1)+P("M-20 0C-26 -16 -12 -28 2 -27C20 -27 26 -12 19 0C8 6 -10 6 -20 0Z",c,INK,1.2)
    for k in(-14,-5,5):o+=P(f"M{k-5} 2Q{k+2} -14 {k+16} -22","none","#9c8a78",1)
    return G(o,f"translate({x} {y}) scale({s})")
def cloth(d,fill,motif=GOLD,step=17,w=1.5,kind="flower"):
    xs=[float(v) for v in __import__("re").findall(r"-?\d+\.?\d*",d)];X=xs[0::2];Y=xs[1::2];m="";r=0;y=min(Y)
    if motif is None: # plain cloth, with a few folds
        a,b,c,e=min(X),max(X),min(Y),max(Y);h=e-c
        return P(d,fill,INK,w)+clip(d,"".join(P(cr([(a+(b-a)*(.5+(q-.5)*.5),c+h*.3),(a+(b-a)*(.5+(q-.5)*.8),c+h*.65),(a+(b-a)*q,e)]),"none",mix(fill,"#2a1a10",.35),1.3,.8) for q in(.2,.42,.64,.84)))+P(d,"none",INK,w)
    while y<max(Y)+step:
        x=min(X)+(step/2 if r%2 else 0)
        while x<max(X)+step:
            m+= "".join(C(x+math.cos(a*1.257)*step*.13,y+math.sin(a*1.257)*step*.13,step*.075,motif) for a in range(5))+C(x,y,step*.045,"#7d1f14")+P(f"M{f(x+step*.24)} {f(y+step*.2)}q{f(step*.12)} {f(-step*.02)} {f(step*.2)} {f(step*.12)}M{f(x+step*.24)} {f(y+step*.2)}q{f(step*.02)} {f(step*.1)} {f(step*.14)} {f(step*.16)}","none",motif,.9) if kind=="flower" else P(f"M{f(x-6)} {f(y)}q3 -5 6 0t6 0","none",motif,2.4)
            x+=step
        y+=step*.75;r+=1
    return P(d,fill,INK,w)+clip(d,m)+P(d,"none",INK,w)
def vine(x0,y0,x1,y1,amp,col,pitch=120,leaf=None,fl=("#d8432f","#f3efe2","#e58aa0"),sw=2):
    L=math.hypot(x1-x0,y1-y0);ux,uy=(x1-x0)/L,(y1-y0)/L;nx,ny=-uy,ux;k=max(1,round(L/pitch));pt=L/k;leaf=leaf or col;o=""
    def T(a,b):return(x0+ux*a+nx*b,y0+uy*a+ny*b)
    o+=P(cr([T(i*pt/8,math.sin(i/8*math.pi)*amp*.62) for i in range(8*k+1)]),"none",col,sw)
    for i in range(k):
        s=1 if i%2==0 else -1;cx,cy=(i+.5)*pt,-s*amp*.18
        sp=[]
        for t in range(17):
            a=-math.pi/2*s+ s*t*.5;r=amp*.78*(1-t/19);sp.append(T(cx+math.cos(a)*r*1.05,cy+math.sin(a)*r))
        o+=P(cr(sp),"none",col,sw*.8)
        for t in range(1,15,3):
            a,b=sp[t],sp[t+1];q=math.atan2(b[1]-a[1],b[0]-a[0])+.8*s;l=amp*.32
            o+=P(f"M{f(a[0])} {f(a[1])}q{f(math.cos(q-.6)*l*.6)} {f(math.sin(q-.6)*l*.6)} {f(math.cos(q)*l)} {f(math.sin(q)*l)}q{f(-math.cos(q-.6)*l*.6)} {f(-math.sin(q-.6)*l*.6)} {f(-math.cos(q)*l)} {f(-math.sin(q)*l)}",leaf,"none",0)
        c=T(cx,cy);col2=fl[i%len(fl)]
        for n,r,cc in((8,amp*.34,col2),(8,amp*.2,"#f6dc8b")):
            for j in range(n):o+=C(c[0]+math.cos(j*math.pi*2/n)*r*.7,c[1]+math.sin(j*math.pi*2/n)*r*.7,r*.36,cc,"#2a1a30",.4)
        o+=C(c[0],c[1],amp*.08,"#c4382f")
    b="".join([P(cr([T(i*pt/8,-math.sin(i/8*math.pi)*amp*.62) for i in range(8*k+1)]),"none",col,sw*.55,.75)])
    for i in range(k*2):
        a=(i+.5)*pt/2;s=1 if (i//2)%2 else -1
        for q in(-1,1):
            X,Y=T(a+q*pt*.13,s*amp*.72);b+=P(f"M{f(X)} {f(Y)}q{f(ux*8+nx*6)} {f(uy*8+ny*6)} {f(ux*16*q)} {f(uy*16*q)}q{f(-ux*8*q-nx*5)} {f(-uy*8*q-ny*5)} {f(-ux*16*q)} {f(-uy*16*q)}Z",leaf,"none",0,.9)
        X,Y=T(a,s*amp*.72);b+=flower(X,Y,amp*.12,fl[(i+1)%len(fl)],"#f6dc8b")
    return b+o
def sunny(x,y,r):
    """the sun in the sky: a golden disc with rays like flames"""
    a=lambda i,q,d=0:(x+math.cos(i*math.pi/14+d)*r*q,y+math.sin(i*math.pi/14+d)*r*q)
    o="".join(P(rib([a(i,.74),a(i,1.02,.05),a(i,1.42 if i%2 else 1.2)],[r*.085,r*.075,0],10),("#e8923a","#f6dc8b")[i%2],INK,r*.018+.3) for i in range(28))
    return o+C(x,y,r*.82,lg("#fbe9a0","#f0b43c"),INK,r*.025+.6)+C(x,y,r*.7,"none","#d9762b",r*.03+.3)
def shamseh(x,y,r,n=16):
    o=""
    for i in range(n*2):
        a=i*math.pi/n;o+=P(f"M{f(x+math.cos(a)*r*.9)} {f(y+math.sin(a)*r*.9)}L{f(x+math.cos(a)*r*(1.22 if i%2==0 else 1.1))} {f(y+math.sin(a)*r*(1.22 if i%2==0 else 1.1))}","none",GOLD,1.5)+C(x+math.cos(a)*r*(1.22 if i%2==0 else 1.1),y+math.sin(a)*r*(1.22 if i%2==0 else 1.1),1.8,GOLD)
    for R_,c1,c2 in((1,"#1d3b86",GOLD),(.78,GOLD,"#7d5312"),(.58,"#1f6f78",GOLD),(.36,"#c4382f",GOLD)):
        d=""
        for i in range(n):
            a,b,m=(i-.5)*2*math.pi/n,(i+.5)*2*math.pi/n,i*2*math.pi/n;q=r*R_
            d+=("M" if i==0 else "L")+f"{f(x+math.cos(a)*q*.88)} {f(y+math.sin(a)*q*.88)}Q{f(x+math.cos(m)*q*1.14)} {f(y+math.sin(m)*q*1.14)} {f(x+math.cos(b)*q*.88)} {f(y+math.sin(b)*q*.88)}"
        o+=P(d+"Z",c1,c2,1.6)
        for i in range(n):
            m=i*2*math.pi/n;o+=C(x+math.cos(m)*r*R_*.87,y+math.sin(m)*r*R_*.87,r*.035,"#f6dc8b" if c1!=GOLD else "#1d3b86")
    return o+flower(x,y,r*.22,"#f3efe2",GOLD,8)
def jadval(x,y,w,h):
    o=""
    for off,c,s in((13,"#1d3b86",5),(8.5,GOLD,4),(4.5,"#c4382f",1.6),(2,GOLD,3.4),(0,INK,1)):
        o+=rect(x-off,y-off,w+2*off,h+2*off,"none",c,s)
    return o
def svg(w,h,body,grain=True):
    n=f'<filter id="gr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .25  0 0 0 0 .15  0 0 0 0 .08  0 0 0 .55 -.2"/></filter>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{n}{"".join(defs)}</defs>{body}'+(f'<rect width="{w}" height="{h}" filter="url(#gr)" opacity=".5"/>' if grain else "")+'</svg>'

def arm(sx,sy,hx,hy,fill,w=17,skin="#f6d9bd",bend=1,cuff=True):
    mx,my=(sx+hx)/2,(sy+hy)/2;dx,dy=hx-sx,hy-sy;l=math.hypot(dx,dy) or 1;b=max(6,(92-l)*.45)*bend;ex,ey=mx-dy/l*b,my+dx/l*b
    ux,uy=hx-ex,hy-ey;q=math.hypot(ux,uy) or 1;ux/=q;uy/=q
    o=P(rib([(sx,sy),(ex,ey),(hx,hy)],[w,w*.82,w*.5],14),fill,INK,1.6)
    if cuff:o+=P(rib([(hx-ux*9,hy-uy*9),(hx,hy)],[w*.58,w*.56],4),GOLD,INK,1.1)
    return o+P(rib([(hx,hy),(hx+ux*7,hy+uy*7),(hx+ux*15,hy+uy*15)],[5,6.2,2.5],8),skin,INK,1.1)
def person(robe,coat=None,hat="turban",beard=None,female=False,hands=((48,-96),(-40,-92)),seated=False,motif=GOLD,skin="#f6d9bd",hatc="#c4382f",sash="#1f6f78",fs=1.12,bend=(1,-1),step=16,hair="#241914"):
    """origin = floor under the figure, faces right, about 250 tall"""
    top=-142 if seated else -190;dy=top+190
    H=[(a,b+(dy if b<-60 else 0)) for a,b in hands] if seated else hands
    shoes="" if seated else shoe(-14)+shoe(18)
    return shoes+arm(-24,top+26,*H[1],coat or robe,16,skin,bend[1])+body(robe,coat,seated,motif,skin,sash,step)+bust(top,hat,beard,female,skin,hatc,fs,hair)+arm(24,top+26,*H[0],coat or robe,16,skin,bend[0])
def shoe(X):return P(cr([(X-10,2),(X+10,2),(X+22,14),(X+20,20),(X-10,18)],True),"#7a3b22",INK,1.2)
def body(robe,coat=None,seated=False,motif=GOLD,skin="#f6d9bd",sash="#1f6f78",step=16):
    """a person's clothes and neck, without head, arms and shoes"""
    o=""
    if seated:
        d=cr([(-62,0),(-58,-34),(-34,-62),(-30,-128),(0,-142),(30,-128),(36,-62),(66,-36),(72,0),(30,6),(-30,6)],True);top=-142
    else:
        d=cr([(-44,0),(-36,-60),(-28,-104),(-34,-160),(-24,-184),(0,-190),(24,-184),(34,-160),(28,-104),(38,-60),(48,0),(0,8)],True);top=-190
    o+=cloth(d,robe,motif,step)
    if coat:
        w=1 if not seated else 1.25
        L=cr([(-46*w,2),(-38*w,-60),(-30,top+86),(-36,top+30),(-24,top+6),(-6,top+4),(-8,top+80),(-14,-40),(-16*w,4)],True);Rr=cr([(50*w,2),(40*w,-60),(30,top+86),(36,top+30),(24,top+6),(8,top+4),(10,top+80),(20,-40),(24*w,4)],True)
        o+=cloth(L,coat,motif,step+3)+cloth(Rr,coat,motif,step+3)
        o+=P(cr([(-6,top+4),(-8,top+80),(-14,-40),(-16*w,4)]),"none",GOLD if motif else mix(coat,"#2a1a10",.35),3)+P(cr([(8,top+4),(10,top+80),(20,-40),(24*w,4)]),"none",GOLD if motif else mix(coat,"#2a1a10",.35),3)
    o+=P(cr([(-30,top+84),(0,top+90),(30,top+84),(30,top+96),(0,top+102),(-30,top+96)],True),sash,INK,1.2)+C(2,top+93,5,GOLD if motif else sash,INK,1)+P(rib([(4,top+96),(10,top+120),(4,top+140)],[5,6,3],8),sash,INK,1)
    return o+P(rib([(1,top+4),(2,top-14)],[9,8],4),skin,INK,1.1)
def tresses(top,hair,fs=1.12,skin="#f6d9bd",style=0):
    """a woman's hair and her open neck with a necklace. style: 0 long waves, 1 two plaits, 2 one plait over the shoulder, 3 smooth and long, 4 curls to the shoulder"""
    a=lambda q:[(x*fs,top+y) for x,y in q];lt=mix(hair,"#a5785a" if int(hair[1:3],16)<150 else "#ffffff",.4)
    lock=lambda q,w:P(rib(a(q),w,26),hair,INK,1.1)
    line=lambda *l:"".join(P(cr(a(q)),"none",lt,1,.75) for q in l)
    def plait(q):
        """strand over strand, with a ribbon at its end"""
        o="";n=len(q)-1
        for i in range(n*3+1):
            k,t=divmod(i,3);x0,y0=q[min(k,n)];x1,y1=q[min(k+1,n)];x,y=a([(x0+(x1-x0)*t/3,y0+(y1-y0)*t/3)])[0];r=6.6-3*i/(n*3);e=1 if i%2 else -1
            o+=P(cr([(x-r,y-4),(x,y-6),(x+r,y-3),(x+r*.8,y+5),(x-r*.4,y+6)],True),hair,INK,.9)+P(cr([(x-e*r*.7,y-3),(x+e*r*.5,y+3)]),"none",lt,.9,.8)
        x,y=a([q[-1]])[0];return o+P(cr([(x-3,y+4),(x+3,y+4),(x+5,y+16),(x-1,y+13),(x-6,y+16)],True),hair,INK,.9)+P(cr([(x-4,y+3),(x+4,y+3)]),"none","#c4382f",4)
    cap=P(cr(a([(-21,-34),(-20,-62),(2,-77),(20,-62),(22,-34),(14,-20),(-13,-20)]),True),hair,INK,1.1)
    if style==0:
        o=lock([(-10,-60),(-26,-34),(-27,-10),(-41,6),(-42,24),(-58,34),(-60,50),(-74,56),(-80,48)],[8,11,11,10,9,7.5,5.5,3,.3])
        o+=lock([(-8,-56),(-22,-28),(-20,-4),(-33,14),(-31,36),(-46,52),(-45,70),(-60,82),(-67,75)],[8,11,11,10.5,9.5,8,6,3.4,.3])
        o+=lock([(-8,-50),(-17,-24),(-15,0),(-24,20),(-19,42),(-31,60),(-27,80),(-38,97),(-46,93)],[8,8,8,8.4,8,7,5.4,3,.3])
        o+=lock([(10,-60),(21,-38),(19,-16),(27,2),(21,20),(30,36),(25,52),(33,64),(39,59)],[8,7,5.6,5.6,5.2,4.6,3.6,2.2,.3])
        o+=cap+line([(-20,-44),(-28,-12),(-41,16),(-57,38),(-72,53)],[(-17,-34),(-21,-2),(-32,24),(-45,58),(-58,77)],[(-13,-24),(-15,4),(-22,28),(-28,62),(-36,92)],[(20,-40),(21,-12),(24,12),(26,40),(32,60)])
    elif style==1:o=cap+plait([(-19,-28),(-23,0),(-22,30),(-25,60),(-23,84)])+plait([(20,-28),(23,-4),(20,20),(22,46)])
    elif style==2:o=cap+plait([(-18,-28),(-23,-6),(-16,14),(-9,40),(-8,68),(-11,94)])
    elif style==3:
        o=P(cr(a([(-20,-40),(-20,-62),(2,-77),(20,-62),(21,-40),(22,-14),(24,18),(22,40),(15,42),(13,12),(12,-18),(-10,-18),(-12,14),(-14,56),(-17,86),(-34,88),(-33,50),(-29,8),(-24,-18)]),True),hair,INK,1.1)
        o+=line([(-19,-44),(-24,-6),(-28,40),(-28,82)],[(-15,-34),(-18,4),(-21,46),(-21,84)],[(19,-42),(19,-6),(20,34)])
    else:
        o="".join(lock(q,w) for q,w in(([(-10,-60),(-26,-42),(-24,-24),(-36,-12),(-29,2),(-39,12),(-32,20)],[9,11,10,9,7.5,5,.4]),([(-8,-54),(-20,-30),(-17,-10),(-27,4),(-19,16),(-26,24),(-19,27)],[8,10,9,8,6,4,.4]),([(10,-60),(23,-42),(20,-24),(29,-12),(22,2),(29,11),(23,16)],[8,8,7,6.4,5,3.4,.4])))
        o+=cap+line([(-21,-44),(-27,-22),(-31,-4),(-34,10)],[(21,-44),(23,-22),(24,-2)])
    o+=P(cr([(-6.5,top-20),(-6.5,top-4),(-15,top+4),(0,top+17),(16,top+4),(9.5,top-4),(9,top-20)],True),skin,INK,1)
    return o+"".join(C(x,top+y,1.7,c,INK,.4) for x,y,c in((-9,3,"#fffaf0"),(-4,6.4,"#fffaf0"),(1,7.6,"#d8513f"),(6,6.2,"#fffaf0"),(11,3,"#fffaf0")))
def headdress(top,c,hair,kind=0):
    """what a woman wears on her open hair: 0 a band with a feather, 1 flowers, 2 a small cap with pearls, 3 a thin gold band with a jewel, 4 a light cloth that lies loosely on the back of the head, 5 nothing"""
    if int(hair[1:3],16)>150 and kind<3:kind=4 # old women
    o=P(cr([(-22,top-42),(-20,top-62),(2,top-77),(23,top-62),(25,top-42),(18,top-55),(4,top-61),(-12,top-55)],True),hair,INK,1)
    hatv=c;band=[(-21,top-56),(-9,top-63),(4,top-65),(15,top-62),(24,top-54)];c="#c4382f" if min(int(c[i:i+2],16) for i in(1,3,5))>215 else c
    if kind==5:return o
    if kind==4:
        d=cr([(9,top-79),(-6,top-82),(-23,top-68),(-30,top-40),(-36,top-8),(-50,top+26),(-40,top+36),(-27,top+30),(-22,top+2),(-20,top-34),(-13,top-58),(1,top-69)],True);v=hatv
        return o+P(d,v,INK,1.1)+P(cr([(9,top-79),(1,top-69),(-13,top-58),(-20,top-34),(-22,top+2),(-27,top+30)]),"none",GOLD,1.8)+"".join(P(cr(q),"none",mix(v,"#5a3020",.35),.9) for q in([(-3,top-77),(-19,top-60),(-26,top-30),(-32,top+4),(-42,top+30)],[(3,top-74),(-14,top-61),(-22,top-34),(-27,top+4),(-34,top+30)]))
    if kind==1:return o+"".join(C(x,top+y,4.6,p,INK,.8)+C(x,top+y,1.6,"#f6dc8b") for x,y,p in((-20,-52,"#e58aa0"),(-14,-61,"#fbf0dc"),(-5,-67,c),(5,-68,"#fbf0dc"),(14,-64,"#e58aa0"),(21,-56,c)))
    if kind==2:return o+P(cr([(-19,top-59),(-13,top-74),(3,top-82),(17,top-73),(22,top-58),(4,top-67)],True),c,INK,1.1)+"".join(C(x,top+y,1.9,"#fffaf0",INK,.5) for x,y in((-18,-58),(-11,-62),(-3,-65),(5,-66),(13,-63),(20,-58)))
    if kind==0:o+=P(rib([(-12,top-62),(-20,top-82),(-34,top-92),(-44,top-86)],[2.4,5,5,.6],10),c,INK,.9)+P(cr([(-12,top-62),(-20,top-82),(-34,top-92)]),"none","#f6dc8b",1)
    return o+P(cr(band),"none",INK,5.4)+P(cr(band),"none",c if kind==0 else GOLD,3.8)+C(4,top-65,3.2,GOLD if kind==0 else c,INK,.8)
def bust(top,hat="turban",beard=None,female=False,skin="#f6d9bd",hatc="#c4382f",fs=1.12,hair="#241914",kind=0):
    """head, hair and hat of a person whose shoulders are at height top"""
    o=""
    if female:o+=tresses(top,hair,fs,skin,kind%5)
    o+=face(2,top-36,fs,1,skin,beard,hair,False)
    if female and hat=="veil":o+=headdress(top,hatc,hair,kind//5%6)
    elif hat=="turban":o+=turban(3,top-50,fs,c2=hatc)
    elif hat=="crown":o+=P(cr([(-20,top-46),(-16,top-62),(3,top-68),(22,top-60),(22,top-46),(4,top-52)],True),hair,INK,1)+crown(3,top-54,fs*1.05)
    elif hat=="diadem":o+=P(cr([(-22,top-44),(-18,top-64),(2,top-76),(22,top-62),(24,top-44),(4,top-58)],True),hair,INK,1)+crown(3,top-58,fs*.8)
    elif hat=="helmet":o+=helmet(3,top-50,fs)
    elif hat=="leopard":o+=leopard(3,top-52,fs)
    elif hat=="cap":o+=P(cr([(-20,top-48),(-14,top-72),(4,top-86),(20,top-70),(24,top-48),(2,top-54)],True),hatc,INK,1.2)+P(cr([(-22,top-46),(2,top-52),(26,top-46),(26,top-55),(2,top-62),(-22,top-55)],True),"#5a3620",INK,1.1)
    return o
def helmet(x,y,s):
    return G(P("M-20 0C-24 -26 -8 -36 0 -56C8 -36 24 -26 20 0Q0 9 -20 0Z",GOLD,INK,1.4)+P("M-18 -7Q0 2 18 -7","none","#c4382f",3)+P("M-14 -20Q0 -12 14 -20M-9 -31Q0 -25 9 -31","none","#7d5312",1.2)+P(rib([(2,-50),(-8,-76),(-34,-80)],[4,7,0],10),"#f7f3ea",INK,1),f"translate({x} {y}) scale({s})")
def leopard(x,y,s):
    o=P(cr([(-24,8),(-27,-20),(-6,-44),(25,-40),(40,-14),(32,4),(6,-4)],True),"#f3e3b8",INK,1.6)+"".join(C(a,c,2.6,"#6b3a1c",INK,.5) for a,c in((-15,-18),(-6,-31),(8,-33),(-18,-3),(1,-17),(23,-28),(-10,-10),(14,-22)))
    o+=P(cr([(-14,-36),(-24,-56),(-2,-44)],True),"#f3e3b8",INK,1.3)+P(cr([(16,-42),(24,-60),(32,-34)],True),"#f3e3b8",INK,1.3)
    for a in(17,29):o+=C(a,-17,3.4,"#fff",INK,.9)+C(a+1,-17,1.4,"#111")
    return G(o,f"translate({x} {y}) scale({s})")
def tiger(d):
    xs=[float(v) for v in __import__("re").findall(r"-?\d+\.?\d*",d)];X=xs[0::2];Y=xs[1::2];t="";r=0;y=min(Y)
    while y<max(Y)+14:
        x=min(X)+(10 if r%2 else 0)
        while x<max(X)+20:t+=P(rib([(x-8,y),(x,y+4.4),(x+8,y-1)],[0,2.8,0],6),"#3b1d10","none",0);x+=21
        y+=14;r+=1
    return P(d,"#eda63c",INK,1.7)+clip(d,t)+P(d,"none",INK,1.7)
def throne(w=170,h=190,c="#1f6f78"):
    """origin floor centre"""
    o=P(f"M{-w/2} {-h}C{-w/2} {-h-50} {-w*.2} {-h-62} 0 {-h-96}C{w*.2} {-h-62} {w/2} {-h-50} {w/2} {-h}V0H{-w/2}Z",c,INK,1.8)
    o+=P(f"M{-w/2+9} {-h+4}C{-w/2+9} {-h-40} {-w*.18} {-h-50} 0 {-h-80}C{w*.18} {-h-50} {w/2-9} {-h-40} {w/2-9} {-h+4}V-10H{-w/2+9}Z","none",GOLD,3)
    o+=vine(-w/2+22,-20,-w/2+22,-h+4,12,GOLD,56,"#e6c36a")+vine(w/2-22,-20,w/2-22,-h+4,12,GOLD,56,"#e6c36a")+shamseh(0,-h-30,17,10)
    o+=rect(-w/2-26,-34,w+52,34,GOLD,INK,1.6)+vine(-w/2-20,-17,w/2+20,-17,11,"#7d1f14",50,"#7d1f14")
    for x in(-w/2-18,w/2+10):o+=rect(x,0,9,20,"#7a4a2a",INK,1.2)
    return o
def tiles(x,y,w,h,a="#1f6f9a",b="#c4382f",bg="#f3e2c2",st=26):
    t="";r=0;yy=y
    while yy<y+h+st:
        xx=x+(st/2 if r%2 else 0)
        while xx<x+w+st:
            t+=G(P("M0 -11L3.4 -3.4L11 0L3.4 3.4L0 11L-3.4 3.4L-11 0L-3.4 -3.4Z",a if (r+int((xx-x)/st))%2 else b,"#fff3d6",.8)+C(0,0,2,GOLD),f"translate({f(xx)} {f(yy)}) scale({st/26})")+C(xx+st/2,yy,1.8,"#1f6f78");xx+=st
        yy+=st/2;r+=1
    return rect(x,y,w,h,bg)+clip(f"M{x} {y}h{w}v{h}h{-w}Z",t)+rect(x,y,w,h,"none",INK,1.8)
def archp(x,y,w,h):
    return f"M{x} {y}V{y-h*.62}C{x} {y-h*.8} {x+w*.3} {y-h*.88} {x+w/2} {y-h}C{x+w*.7} {y-h*.88} {x+w} {y-h*.8} {x+w} {y-h*.62}V{y}Z"
def merlons(x,y,w,c="#1f6f78",st=30):
    return "".join(P(f"M{f(x+k*st+3)} {y}v-16l{st/2-3} -12l{st/2-3} 12v16Z",c,INK,1.2)+C(x+k*st+st/2,y-12,2.6,GOLD) for k in range(int(w/st)))
def carpet(x,y,w,h,c="#7c1f2c",c2="#1a3277"):
    d=f"M{x+w*.08} {y}H{x+w*.92}L{x+w} {y+h}H{x}Z";return P(d,c2,INK,1.6)+cloth(f"M{x+w*.1} {y+9}L{x+w*.9} {y+9}L{x+w*.965} {y+h-10}L{x+w*.035} {y+h-10}Z",c,GOLD,18)+P(f"M{x+w*.09} {y+5}H{x+w*.91}L{x+w*.985} {y+h-5}H{x+w*.015}Z","none",GOLD,2)
def dragon(pts,w=44,c="#3f8a5a",c2="#cfe39a",headflip=1,hs=1):
    x,y=pts[-1];return dragon_body(pts,w,c,c2)+G(dragon_head(c)+dragon_breath(),f"translate({x} {y}) scale({hs*headflip} {hs})")
def dragon_breath():
    return "".join(flame([(96,8),(130,8+a),(166,4+a*1.8),(200,14+a*2.4)],12) for a in(-10,8,26))
def dragon_body(pts,w=44,c="#3f8a5a",c2="#cfe39a"):
    o="";q=sample(pts,70);N=normals(q);ws=[3,w*.45,w*.8,w,w*.9,w*.7,w*.52]
    for i in range(3,68,2):
        W=lerpw(ws,i/70);x,y=q[i][0]+N[i][0]*W*.85,q[i][1]+N[i][1]*W*.85;tx,ty=q[i+1][0]-q[i-1][0],q[i+1][1]-q[i-1][1];l=math.hypot(tx,ty) or 1;tx/=l;ty/=l
        o+=P(f"M{f(x-tx*9)} {f(y-ty*9)}Q{f(x+N[i][0]*16)} {f(y+N[i][1]*16)} {f(x+N[i][0]*22-tx*12)} {f(y+N[i][1]*22-ty*12)}Q{f(x+N[i][0]*9+tx*8)} {f(y+N[i][1]*9+ty*8)} {f(x+tx*9)} {f(y+ty*9)}Z","#d9762b",INK,1)
    d=rib(pts,ws,70);o+=P(d,c,INK,2)
    sc=""
    for i in range(1,70):
        W=lerpw(ws,i/70)
        for k in range(-3,4):
            a=q[i][0]+N[i][0]*W*k*.3,q[i][1]+N[i][1]*W*k*.3
            t=math.degrees(math.atan2(q[min(70,i+1)][1]-q[i-1][1],q[min(70,i+1)][0]-q[i-1][0]));sc+=G(P("M-5 -6Q7 0 -5 6","none","#1f5a3a",1.1,.8),f"translate({f(a[0])} {f(a[1])}) rotate({f(t)})")
    return o+clip(d,P(cr([(q[i][0]-N[i][0]*lerpw(ws,i/70)*.78,q[i][1]-N[i][1]*lerpw(ws,i/70)*.78) for i in range(2,69)]),"none",c2,w*.42)+sc)+P(d,"none",INK,2)
def dragon_head(c="#3f8a5a"):
    h=P(cr([(-40,-24),(-6,-40),(34,-34),(74,-16),(96,-20),(100,-6),(66,6),(30,8),(-6,20),(-36,22)],True),c,INK,2)
    h+=P(cr([(-6,14),(28,14),(60,26),(88,20),(84,34),(50,44),(10,40),(-22,24)],True),c,INK,2)+P(cr([(20,8),(60,8),(90,-2),(84,20),(56,24),(22,14)],True),"#c4382f",INK,1.2)
    for a in(34,50,66,82):h+=P(f"M{a} {4-a*.05}l4 11l5 -11Z","#fff",INK,.9)+P(f"M{a-4} {21+a*.03}l4 -10l5 10Z","#fff",INK,.9)
    h+=C(22,-18,9,"#f9d35c",INK,1.4)+C(24,-18,3.6,"#111")+P("M8 -30Q22 -40 40 -28","none",INK,3)
    h+=P(rib([(-10,-34),(-40,-62),(-34,-92)],[9,7,0],12),GOLD,INK,1.4)+P(rib([(6,-36),(-12,-70),(4,-98)],[8,6,0],12),GOLD,INK,1.4)
    for a,b in((-30,-14),(-34,6),(-26,24)):h+=flame([(-26,a+10),(-60,a+4),(-84,a-14),(-112,a-6)],14,("#d9762b","#f0a03c","#fbe08a"))
    return h+P(rib([(92,-14),(112,-34),(136,-26)],[3,3,0],10),"#d9762b",INK,1)
def serpent(p,w=11):
    o=P(rib(p,[w,w,w*.9,w*.8,w*.7],40),"#23202b",INK,1.5);q=sample(p,26)
    for a,b in q[1:-1]:o+=C(a,b,2.6,"#d9a93a")
    x,y=p[-1];a=math.degrees(math.atan2(p[-1][1]-p[-2][1],p[-1][0]-p[-2][0]))
    return o+G(P(cr([(-8,-9),(10,-12),(30,-4),(30,4),(10,12),(-8,9)],True),"#23202b",INK,1.4)+C(12,-5,3,"#f9d35c")+C(13,-5,1.3,"#111")+P("M30 0L44 0M44 0L51 -5M44 0L51 5","none","#c4382f",2),f"translate({x} {y}) rotate({a})")
def mix(a,b,t):
    """the colour between two #rrggbb colours"""
    return "#"+"".join(f"{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}" for i in(1,3,5))
