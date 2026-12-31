"""gilded.py — the look of the painted pages: tinted paper with flowers and birds in gold, thin rules about the picture, a verse in
a corner, and finer rocks, trees, horses and clothes. What over() marks may leave the picture and runs out over the paper.

use() puts these drawings in the place of the plainer ones in lib.py, scenes.py and the others. The films keep the plain ones.
"""
import json, math, random, re
from pathlib import Path
from xml.etree import ElementTree
import lib, scenes, more, episodes, tales, pages, icons
from lib import *
from scenes import *
from more import *
from episodes import *
from tales import *
from pages import *

FX,FY,FW,FH=100,84,840,1232  # the picture on its page; the wide margin is on the left, for some pages on the right
PAGE=[FX]
NOW=[""]
VERSES=json.loads((Path(__file__).resolve().parents[3]/"web/data/wisdom.json").read_text())
PANEL=json.loads((Path(__file__).resolve().parent/"panels.json").read_text())
def over(c):
    """c may leave the picture: where it reaches past the rules, it is painted over them and the paper"""
    return f'<g class="out">{c}</g>'
def P(d,fill="none",s=INK,w=1.5,o=1,x=""):
    w=w*.72 if s==INK else w # the fine brush line of the old masters
    return f'<path d="{d}" fill="{fill}" stroke="{s}" stroke-width="{w:.2f}" opacity="{o}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
ROCK=[("#eaded6","#b79aaa","#6d5167"),("#eedccb","#cb9780","#84503f"),("#dfe2de","#94a7b4","#52667a"),("#efe2c4","#c9a96f","#7f5e35"),("#e2e2d0","#a5ae90","#5f6f50")]
def lump(x,y,w,h,pal,lean=0):
    """a small stone: colour laid in rings from its edge inwards"""
    n=22;k=R.uniform(2.2,3.4);ph=R.uniform(0,3);pt=[]
    for i in range(n+1):
        t=math.pi*(1-i/n);q=.86+.16*abs(math.sin(t*k+ph));pt.append((x+math.cos(t)*w*.5*q+lean*math.sin(t)*w*.35,y-math.sin(t)**.8*h*q))
    d=cr(pt+[(x+w*.4,y+h*.22),(x,y+h*.3),(x-w*.4,y+h*.22)],True);o=P(d,lg(pal[0],pal[1]),INK,1.3)
    for s in(.8,.6,.4):o+=P(cr([(x+(a-x)*s,y+(b-y)*s+(1-s)*2) for a,b in pt[2:-2]]),"none",pal[2],.8,.7)
    return o
def cloud(x,y,s=1,flip=1,c="#fbf5e6",c2="#5d86b8"):
    """a cloud band after the Chinese manner: curling heads and long streaming tails"""
    cs=[(-34,8,15),(-8,-6,20),(20,-26,24),(52,-14,20),(80,-32,20),(104,-10,17),(128,4,12),(40,10,17),(74,10,14),(8,14,13)]
    tl=[[(118,2),(160,14),(204,-6),(250,8),(300,-6)],[(96,14),(140,30),(184,20),(222,32)],[(-36,14),(-78,24),(-112,4),(-160,16),(-204,4)],[(-14,20),(-50,38),(-92,30)]];ws=([12,9,7,4,0],[9,7,4,0],[11,9,6,4,0],[8,5,0])
    o=union([rib(q,w) for q,w in zip(tl,ws)]+[f"M{a-r} {b}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z" for a,b,r in cs],c,1.4,mix(c2,"#1b2a50",.45))
    for a,b,r in cs:
        for q,k,w in((.84,c2,1.7),(.66,mix(c2,c,.5),1.3)):
            o+=P(cr([(a+math.cos(t*.5+2.6)*r*(q-t*.045),b+math.sin(t*.5+2.6)*r*(q-t*.045)) for t in range(0,15 if q>.7 else 9)]),"none",k,w)
    for q in tl:o+=P(cr(sample(q,14)[1:12]),"none",c2,1.3,.9)+P(cr([(a,b+3) for a,b in sample(q,14)[1:8]]),"none",mix(c2,c,.5),1.1)
    return over(G(o,f"translate({x} {y}) scale({s*flip} {s})"))
def cypress(x,y,h,w=None):
    """a slender cypress, its dark green combed with fine light needles"""
    w=w or h*.2;r=random.Random(int(x+y+h));wd=lambda u:lerpw([.02,.2,.36,.46,.5,.44,.2],u)*w
    L=[(x-wd(k/16)*(1+.07*(k%2)),y-h+k/16*h*.97) for k in range(17)];Rr=[(2*x-a,b) for a,b in L[::-1]]
    d=cr(L+Rr[:-1],True);o=P(f"M{f(x-w*.07)} {f(y-h*.06)}V{f(y+h*.03)}Q{f(x)} {f(y+h*.045)} {f(x+w*.07)} {f(y+h*.03)}V{f(y-h*.06)}Z","#8a5a3c",INK,1.2)+P(d,"#1f4a38",INK,1.4);n=int(h/7)
    for i in range(1,n):
        u=i/n;b=wd(u)
        for j in range(-4,5):
            if h>170 and abs(j)<2:continue
            X=x+b*j/4.6+r.uniform(-1.5,1.5);Y=y-h+u*h*.95+abs(j)*1.6;z=h*.012+4
            o+=P(f"M{f(X)} {f(Y)}q{f(j*.5-1)} {f(-z)} {f(-j*.35)} {f(-z*1.9)}","none",("#3f7a55","#6f9f62","#a9bf72")[(i+j)%3] if abs(j)>1 else "#357050",1.05,.85)
    if h>170:o+=clip(d,vine(x,y-h*.05,x,y-h*.94,w*.3,"#d0a94e",w*.62,"#b9a04a",("#e6c25a","#f0dc9a","#d8a03c"),1.3))
    return over(o)
def blossom(x,y,h,c="#f3b6c2",seed=3,lean=0):
    """an almond tree: dark red boughs, flowers in rows along the twigs"""
    r=random.Random(seed);br,tips=branches(x,y,-math.pi/2+lean,h,r);z=h/330;o=trunk(br,"#7a3a2e");b=[]
    for a,e in tips:
        for _ in range(3):o+=P("M0 0Q-4 -8 0 -19Q4 -8 0 0Z",r.choice(["#5f8f55","#476f45","#8fa85a"]),"#22402a",.7,1,f'transform="translate({f(a+r.uniform(-20,20)*z)} {f(e+r.uniform(-18,18)*z)}) rotate({r.uniform(-120,120):.0f}) scale({z:.2f})"')
        for _ in range(4):b.append((a+r.uniform(-25,25)*z,e+r.uniform(-24,24)*z))
    return over(o+"".join(flower(a,e,r.uniform(5.4,8)*z,r.choice([mix(c,"#ffffff",.75),mix(c,"#ffffff",.5),c]),"#d8593a") for a,e in b))
def crown(x,y,s=1):
    """a high crown of gold leaves over a coloured cap"""
    o=P("M-16 -4Q-13 -30 0 -36Q13 -30 16 -4Z","#a8322a",INK,1)+P("M-18 0L-23 -17L-14 -13L-13 -27L-6 -17L0 -34L6 -17L13 -27L14 -13L23 -17L18 0Q0 6 -18 0Z",GOLD,INK,1.2)+P("M-18 -4Q0 2 18 -4M-14 -9Q0 -4 14 -9","none","#8a5a14",.8)
    return G(o+"".join(C(a,b,q,c,INK,.6) for a,b,q,c in((0,-8,2.6,"#c4382f"),(-9,-7,1.8,"#2b4fa0"),(9,-7,1.8,"#2b4fa0"),(0,-35,2,"#fbf6ea"),(-13,-28,1.6,"#fbf6ea"),(13,-28,1.6,"#fbf6ea"),(-23,-18,1.5,"#fbf6ea"),(23,-18,1.5,"#fbf6ea"))),f"translate({x} {y}) scale({s})")
def turban(x,y,s=1,c="#fdf9ee",c2="#c4382f"):
    """a white turban of many windings about a cap with its tall thin baton"""
    k=mix(c,"#4a4450",.6);o=P(rib([(3,-22),(6,-44),(10,-68)],[4.6,2.6,1.5],8),c2,INK,1)+P(rib([(-2,-26),(-12,-42),(-26,-46)],[1.2,3.6,.4],8),"#3a3a44",INK,.6)
    d=cr([(-21,3),(-29,-6),(-27,-20),(-14,-31),(4,-34),(20,-28),(28,-15),(24,0),(12,1),(0,-3),(-12,-1)],True);o+=P(d,c,INK,1.5)
    o+=clip(d,"".join(P(rib([(-32+q*3,4-q*8),(-6+q*2,-7-q*8),(30,3-q*8.5)],[3.6,5,3],10),c,k,.9)+P(cr([(-30+q*3,5-q*8),(-6+q*2,-5-q*8),(30,5-q*8.5)]),"none",k,.6,.7) for q in range(4,-1,-1))+P(rib([(-24,-2),(-10,-20),(10,-36)],[4,5.4,4],10),c,k,1)+P(cr([(-20,-2),(-7,-18),(12,-33)]),"none",k,.6))+P(d,"none",INK,1.4)
    return G(o,f"translate({x} {y}) scale({s})")
def cloth(d,fill,motif=GOLD,step=17,w=1.5,kind="flower"):
    step=step*.8;xs=[float(v) for v in __import__("re").findall(r"-?\d+\.?\d*",d)];X=xs[0::2];Y=xs[1::2];m="";r=0;y=min(Y)
    while y<max(Y)+step:
        x=min(X)+(step/2 if r%2 else 0)
        while x<max(X)+step:
            m+="".join(C(x+math.cos(a*1.257)*step*.105,y+math.sin(a*1.257)*step*.105,step*.062,motif) for a in range(5))+P(f"M{f(x+step*.2)} {f(y+step*.2)}q{f(step*.14)} {f(-step*.04)} {f(step*.2)} {f(step*.12)}","none",motif,.8) if kind=="flower" else P(f"M{f(x-6)} {f(y)}q3 -5 6 0t6 0","none",motif,2.4)
            x+=step
        y+=step*.75;r+=1
    return P(d,fill,INK,w)+clip(d,m)+P(d,"none",INK,w)
def svg(w,h,body,grain=True):
    n='<filter id="gr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .25  0 0 0 0 .15  0 0 0 0 .08  0 0 0 .55 -.2"/></filter>'
    n+='<filter id="age" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".006 .009" numOctaves="5" seed="11"/><feColorMatrix values="0 0 0 0 .48  0 0 0 0 .33  0 0 0 0 .14  0 0 0 1.5 -.62"/></filter>'
    n+='<filter id="pigment" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feColorMatrix values=".86 .10 .04 0 .012  .05 .88 .05 0 .004  .06 .13 .74 0 0  0 0 0 1 0"/></filter>' # earth and mineral colours, a little faded
    n+=shade("pelt",6,.55,.3)+shade("dress",4,.42,.26)
    n+="".join(f'<filter id="soft{k}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{v}"/></filter>' for k,v in((1,1.6),(3,5),(6,14)))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{n}{"".join(defs)}</defs><g filter="url(#pigment)">{body}</g>'+(f'<rect width="{w}" height="{h}" filter="url(#age)" opacity=".34"/><rect width="{w}" height="{h}" filter="url(#gr)" opacity=".45"/>' if grain else "")+'</svg>'
def arm(sx,sy,hx,hy,fill,w=17,skin="#f6d9bd",bend=1,cuff=True):
    mx,my=(sx+hx)/2,(sy+hy)/2;dx,dy=hx-sx,hy-sy;l=math.hypot(dx,dy) or 1;b=max(6,(92-l)*.45)*bend;ex,ey=mx-dy/l*b,my+dx/l*b
    ux,uy=hx-ex,hy-ey;q=math.hypot(ux,uy) or 1;ux/=q;uy/=q;vx,vy=-uy*bend,ux*bend;dk=mix(skin,"#6a3020",.62);T=lambda a,c:(hx+ux*a+vx*c,hy+uy*a+vy*c)
    o=union([rib([T(-3,0),T(5,0),T(11,0)],[4,4.8,4.2],6)]+[rib([T(8,c),T(14,c*1.1),T(21-abs(c)*.5,c*1.15+.6)],[1.7,1.5,.8],6) for c in(-3.1,-1,1.1,3.1)]+[rib([T(3,-3),T(8,-7),T(12.5,-7.6)],[2,1.7,.8],6)],skin,.95,dk)
    o+="".join(P("M{:.1f} {:.1f}L{:.1f} {:.1f}".format(*T(10,c),*T(18,c*1.1)),"none",dk,.6) for c in(-2,0,2))+P(rib([(sx,sy),(ex,ey),(hx,hy)],[w,w*.82,w*.52],14),fill,INK,1.6)
    return o+(P(rib([(hx-ux*8,hy-uy*8),(hx,hy)],[w*.58,w*.56],4),GOLD,INK,1.1) if cuff else "")
def tiles(x,y,w,h,a="#1f6f9a",b="#c4382f",bg="#f3e2c2",st=26):
    t="";r=0;yy=y;a=mix(a,"#8a8a86",.18);b=mix(b,"#a08a78",.28)
    while yy<y+h+st:
        xx=x+(st/2 if r%2 else 0)
        while xx<x+w+st:
            t+=G(P("M0 -11L3.4 -3.4L11 0L3.4 3.4L0 11L-3.4 3.4L-11 0L-3.4 -3.4Z",a if (r+int((xx-x)/st))%2 else b,"#fff3d6",.7)+C(0,0,1.7,"#f0d078"),f"translate({f(xx)} {f(yy)}) scale({st/26})");xx+=st
        yy+=st/2;r+=1
    return rect(x,y,w,h,mix(bg,"#cdb594",.2))+clip(f"M{x} {y}h{w}v{h}h{-w}Z",f'<g opacity=".72">{t}</g>')+rect(x,y,w,h,"none",INK,1)
def mix(a,b,t):
    """the colour between two #rgb or #rrggbb colours"""
    a,b=(c if len(c)>5 else "#"+"".join(q*2 for q in c[1:]) for c in(a,b));return "#"+"".join(f"{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}" for i in(1,3,5))
def F(name,c,tf=""):return f'<g transform="{tf}" filter="url(#{name})">{c}</g>'
def branches(x,y,a,h,r,deep=4,split=(.32,.68),thin=.62):
    """trunk and boughs of a tree: (shapes, the ends of the twigs)"""
    br=[];tips=[]
    def go(x,y,a,l,w,d):
        x2,y2=x+math.cos(a)*l,y+math.sin(a)*l;br.append(rib([(x,y),((x+x2)/2+r.uniform(-.14,.14)*l,(y+y2)/2+r.uniform(-.08,.08)*l),(x2,y2)],[w,w*.82,w*thin],10))
        if d<3:tips.append(((x+x2)/2,(y+y2)/2));tips.append((x2,y2))
        if d:
            for s in((-1,1) if d<deep else (-1,1,.1)):go(x2,y2,a+s*r.uniform(*split),l*r.uniform(.64,.82),w*thin,d-1)
    go(x,y,a,h*.3,h*.032,deep);return br,tips
def trunk(br,c="#8a5a3c"):return union(br,c,1.4)
PLANE="M0 9L-3 2L-13 3L-7 -3L-10 -12L-3 -8L0 -17L3 -8L10 -12L7 -3L13 3L3 2Z"
def leafy(tips,z,cols,ink,r,n,rad,shape=PLANE):
    """leaves set one by one, each with its outline and ribs; a cluster keeps to one colour"""
    L=[]
    for x,y in tips:
        c=r.choice(cols)
        for _ in range(n):a=r.uniform(0,6.283);d=rad*math.sqrt(r.random());L.append((x+math.cos(a)*d,y+math.sin(a)*d*.85,c if r.random()<.7 else r.choice(cols)))
    r.shuffle(L);o="";m=len(L)
    for i,(x,y,c) in enumerate(L):
        o+=G(P(shape,mix(c,"#1c2a1c",.3) if i<m*.35 else c,ink,1)+P("M0 9V-12M0 0L-8 -7M0 0L8 -7","none",ink,.6,.75),f"translate({f(x)} {f(y)}) rotate({r.uniform(-80,80)+(180 if r.random()<.3 else 0):.0f}) scale({z*r.uniform(.8,1.2):.2f})")
    return o
def rose(x,y,r,c="#d8596a"):
    """an open rose, petal by petal"""
    k=mix(c,"#4a1020",.6);o=""
    for n,q,z,a0,t in((6,.62,.42,0,0),(5,.36,.34,.5,.22),(3,.14,.24,1,.42)):
        for i in range(n):a=a0+i*6.283/n;o+=C(x+math.cos(a)*r*q,y+math.sin(a)*r*q,r*z,mix(c,"#ffffff",t),k,.7)
    return o+C(x,y,r*.13,"#f0c25a")
def rosebush(x,y,h,seed=1,c=("#c8374a","#e58a97","#f6e3dc")):
    """a bush full of roses: thin stems, small leaves each with its outline"""
    q=random.Random(seed);o="";tips=[]
    for k in range(13):
        a=-math.pi*(.1+.8*k/12);l=h*q.uniform(.6,1);e=(x+math.cos(a)*l*.8,y+math.sin(a)*l);o+=P(rib([(x+(k-6)*h*.012,y),(x+math.cos(a)*l*.3,y+math.sin(a)*l*.55),e],[h*.012,h*.01,1.2],10),"#7a4a34",INK,.8)
        tips+=[(x+(e[0]-x)*t,y+(e[1]-y)*t) for t in(.35,.55,.75,.95)]
    L=[(a+q.uniform(-.15,.15)*h,b+q.uniform(-.13,.13)*h) for a,b in tips for _ in range(9)];q.shuffle(L);z=h*.0042
    for i,(a,b) in enumerate(L):o+=P("M0 5Q-7 -2 0 -13Q7 -2 0 5ZM0 4V-9",mix(q.choice(("#4f8a5a","#6f9f55","#8fb05a")),"#163026",.35 if i<len(L)*.45 else 0),"#1f3f28",.8,1,f'transform="translate({f(a)} {f(b)}) rotate({q.uniform(0,360):.0f}) scale({z:.2f})"')
    return over(o+"".join(rose(a+q.uniform(-.05,.05)*h,b+q.uniform(-.04,.04)*h,q.uniform(.045,.062)*h,q.choice(c)) for a,b in tips if q.random()<.62))
def globe(x,y,h,r,c="#5f8f4e"):
    """a tree with round crowns, scale upon scale of leaves, as they stand among the rocks"""
    k=mix(c,"#0f2a1c",.62);w=h*.05;tops=[(0,-.72,.27),(-.3,-.47,.19),(.29,-.5,.2)] if h>40 else [(0,-.68,.3)];o=trunk([rib([(x,y),(x+a*h*.4+r.uniform(-.06,.06)*h,y+b*h*.45),(x+a*h,y+b*h)],[w,w*.8,w*.4],10) for a,b,_ in tops],"#7a3f30")
    for a,b,q in tops:
        X,Y,Q=x+a*h,y+b*h,q*h;st=max(3.4,Q*.2);d=cr([(X+math.cos(t*.3927)*Q*(1+.05*(t%2)),Y+math.sin(t*.3927)*Q*(.86+.05*(t%2))) for t in range(16)],True);m="";row=0;yy=Y-Q
        while yy<Y+Q:
            m+=P("".join(f"M{f(xx)} {f(yy)}q{f(st*.5)} {f(-st*.95)} {f(st)} 0" for xx in [X-Q+(st*.5 if row%2 else 0)+i*st for i in range(int(2*Q/st)+1)]),"none",k,.9);yy+=st*.62;row+=1
        o+=P(d,lg(mix(c,"#d9d96a",.28),mix(c,"#12382a",.3)),k,1.2)+clip(d,m)
    return o
def twig(x,y,h,r,c="#7a2f28"):
    """a bare red bush"""
    o=""
    def go(x,y,a,l,w,d):
        nonlocal o;x2,y2=x+math.cos(a)*l,y+math.sin(a)*l;o+=P(f"M{f(x)} {f(y)}Q{f((x+x2)/2+r.uniform(-.2,.2)*l)} {f((y+y2)/2)} {f(x2)} {f(y2)}","none",c,w)
        if d:
            for s in(-1,1,.2)[:2+(d>1)]:go(x2,y2,a+s*r.uniform(.3,.75),l*r.uniform(.55,.8),w*.66,d-1)
    go(x,y,-1.57+r.uniform(-.4,.4),h*.36,h*.035+.7,3);return o
def pattern(c):
    """how a cloth is woven: plain (0), small gold rosettes (1) or a wide lattice of flowers (2)"""
    return sum(int(c[i:i+2],16) for i in(1,3,5))%3 if c[0]=="#" and len(c)>6 else 0
def weave(d,c,motif,k=None):
    """clothes: many are of one colour, as in the old paintings"""
    k=pattern(c) if k is None else k
    if k==0:return P(d,c,INK,1.4)
    xs=[float(v) for v in __import__("re").findall(r"-?\d+\.?\d*",d)];X,Y=xs[0::2],xs[1::2];st=15 if k==1 else 23;m="";y=min(Y);r=0
    while y<max(Y)+st:
        x=min(X)+(st/2 if r%2 else 0)
        while x<max(X)+st:m+="".join(C(x+math.cos(a*1.257)*1.9,y+math.sin(a*1.257)*1.9,1.05,motif) for a in range(5)) if k==1 else "".join(P(f"M{f(x)} {f(y)}q{f(3*math.cos(t)-2*math.sin(t))} {f(3*math.sin(t)+2*math.cos(t))} {f(6*math.cos(t))} {f(6*math.sin(t))}q{f(-3*math.cos(t)-2*math.sin(t)*-1)} {f(-3*math.sin(t)-2*math.cos(t))} {f(-6*math.cos(t))} {f(-6*math.sin(t))}Z",motif,"none",0) for t in(0,1.571,3.142,4.712))+C(x+st/2,y,1,motif);x+=st
        y+=st*.55;r+=1
    return P(d,c,INK,1.4)+clip(d,f'<g opacity=".85">{m}</g>')+P(d,"none",INK,1.4)
LINING=("#d9593a","#2f5f9a","#e8dcc0","#3f7a5a","#e0a83a","#7a4a7a")
def lining(c):
    """the colour that shows at the neck, the sleeves and the open front"""
    n=sum(int(c[i:i+2],16)*(i+2) for i in(1,3,5)) if c[0]=="#" and len(c)>6 else 0
    q=[l for l in LINING if sum(abs(int(l[i:i+2],16)-int(c[i:i+2],16)) for i in(1,3,5))>150] if c[0]=="#" and len(c)>6 else LINING
    return q[n%len(q)]
def sleeve(sx,sy,hx,hy,main,under,skin,bend,to,motif=GOLD):
    """an arm in a short wide sleeve over a long narrow one; to: the way to the middle of the body, where the sleeve has no edge"""
    mx,my=(sx+hx)/2,(sy+hy)/2;dx,dy=hx-sx,hy-sy;l=math.hypot(dx,dy) or 1;b=max(7,(96-l)*.45)*bend;ex,ey=mx-dy/l*b,my+dx/l*b
    ux,uy=hx-ex,hy-ey;q=math.hypot(ux,uy) or 1;ux/=q;uy/=q;vx,vy=-uy*bend,ux*bend;dk=mix(skin,"#6a3020",.62);T=lambda a,c:(hx+ux*a*.86+vx*c*.86,hy+uy*a*.86+vy*c*.86)
    o=union([rib([T(-4,0),T(5,0),T(11,0)],[3.6,4.6,3.9],6)]+[rib([T(8,c),T(15,c*1.05),T(23-abs(c)*.6,c*1.05+.5)],[1.6,1.35,.7],6) for c in(-2.9,-.9,1.1,3)]+[rib([T(2,-3),T(7,-6.6),T(13,-7.6)],[1.9,1.5,.7],6)],skin,.8,dk)
    o+="".join(P("M{:.1f} {:.1f}L{:.1f} {:.1f}".format(*T(10,c),*T(19,c)),"none",dk,.55) for c in(-1.9,.1,2))
    fx,fy=ex+(hx-ex)*.2,ey+(hy-ey)*.2;o+=P(rib([(ex-(ex-sx)*.25,ey-(ey-sy)*.25),(fx,fy),(hx,hy)],[10,9.4,6.2],12),under,INK,1.2)+"".join(P(f"M{f(ex+(hx-ex)*k-uy*7*bend)} {f(ey+(hy-ey)*k+ux*7*bend)}q{f(uy*5*bend+ux*3)} {f(-ux*5*bend+uy*3)} {f(uy*9*bend)} {f(-ux*9*bend)}","none","#2a1420",.8,.5) for k in(.5,.64,.78))+P(rib([(hx-ux*4,hy-uy*4),(hx,hy)],[6.8,6.8],4),GOLD,INK,.8)
    gx,gy=ex+(hx-ex)*.12,ey+(hy-ey)*.12;s=rib([(sx,sy),(sx+(ex-sx)*.6-dy/l*b*.12,sy+(ey-sy)*.6),(gx,gy)],[15,14.5,15],14);o+=weave(s,main,motif)+P(rib([(gx-(gx-sx)*.05,gy-(gy-sy)*.05),(gx,gy)],[15.4,15.6],4),GOLD,INK,.8)
    o+="".join(P(f"M{f(sx+(gx-sx)*k-dy/l*10*bend)} {f(sy+(gy-sy)*k+dx/l*10*bend)}q{f(dy/l*7*bend)} {f(-dx/l*7*bend-2)} {f(dy/l*15*bend)} {f(-dx/l*15*bend)}","none","#2a1420",.9,.5) for k in(.55,.76))
    return o+f'<ellipse cx="{f(sx+to*7)}" cy="{f(sy+1)}" rx="12" ry="15.4" fill="{main}"/>'
def garb(top,seated,main,under,sash,motif):
    """a robe that opens over another one: the body of a person, without head and arms"""
    ln=lambda d,w=1,o=.6:P(d,"none","#2a1420",w,o);W="#f6efe0" if sash=="#1f6f78" else sash
    if seated:
        d=cr([(-64,1),(-66,-22),(-46,-50),(-27,-74),(-26,-116),(-29,-128),(-14,-140),(0,-143),(14,-140),(29,-128),(26,-116),(27,-74),(48,-58),(80,-34),(94,-8),(80,4),(24,6),(-30,6)],True)
        o=weave(d,main,motif)+P("M2 -50C10 -36 30 -22 60 4L26 6C14 -10 2 -28 -4 -50Z",under,INK,1)+P("M2 -50C10 -36 30 -22 60 4","none",GOLD,1.8)
        o+="".join(ln(q) for q in("M-22 -50C-30 -34 -46 -20 -60 -14","M-16 -48C-22 -26 -34 -8 -46 2","M-10 -46C-10 -24 -14 -8 -20 4","M14 -50C34 -46 60 -36 82 -16","M12 -44C32 -34 54 -22 72 -2","M-62 -8Q-40 -2 -26 4","M88 -14Q76 -4 60 -2"))
    else:
        d=cr([(-41,1),(-37,-46),(-25,-96),(-27,-160),(-29,-172),(-14,-186),(0,-190),(14,-186),(29,-172),(27,-160),(25,-96),(38,-46),(46,0),(20,7),(-16,7)],True)
        o=weave(d,main,motif)+P("M0 -100C2 -60 4 -30 2 6L31 5C28 -34 18 -74 8 -100Z",under,INK,1)+P("M0 -100C2 -60 4 -30 2 6M8 -100C18 -74 28 -34 31 5","none",GOLD,1.8)
        o+="".join(ln(q) for q in("M-17 -96C-22 -60 -30 -30 -32 -2","M-10 -96C-12 -60 -18 -26 -19 4","M-4 -94C-4 -56 -8 -26 -8 0","M15 -96C24 -66 36 -30 38 0","M10 -70Q16 -40 16 0","M-34 -16Q-30 -30 -30 -44"))+P(cr([(-41,-3),(-16,3),(1,2)]),"none",GOLD,1.6)
    t=top;o+=P(f"M-11 {t+4}Q-4 {t+30} 3 {t+44}Q9 {t+26} 12 {t+4}Z",under,INK,.9)+P(f"M-11 {t+4}Q-4 {t+30} 3 {t+44}Q9 {t+26} 12 {t+4}","none",GOLD,1.8)+P(f"M3 {t+44}V{t+86}","none",GOLD,1.2)+"".join(P(f"M-4 {t+k}h14","none",GOLD,1.3) for k in(54,64,74))
    o+="".join(ln(q,.9,.5) for q in(f"M-22 {t+46}Q-14 {t+54} -5 {t+52}",f"M-22 {t+78}Q-14 {t+68} -5 {t+70}",f"M23 {t+44}Q18 {t+54} 11 {t+56}",f"M22 {t+80}Q16 {t+72} 10 {t+74}"))
    k=mix(W,"#2a1420",.5);o+=P(cr([(-28,t+86),(0,t+90),(28,t+86),(29,t+99),(0,t+104),(-29,t+99)],True),W,INK,1.1)+P(f"M-28 {t+91}Q0 {t+95} 28 {t+91}M-28 {t+95}Q0 {t+100} 28 {t+95}","none",k,.7)
    o+=P(cr([(4,t+98),(12,t+116),(8,t+140),(20,t+138),(20,t+114),(12,t+96)],True),W,INK,1)+P(cr([(0,t+98),(0,t+112),(-6,t+128),(4,t+130),(9,t+112),(8,t+97)],True),W,INK,1)+P(f"M14 {t+116}l0 20M3 {t+110}l-3 16","none",k,.7)+C(5,t+96,4.6,W,INK,1)
    return o+P(rib([(1,t+7),(2,t-14)],[8,7],4),"#f6d9bd","none",0)+P(f"M-6 {t-8}L-7 {t+5}M9 {t-8}L9 {t+5}","none","#8a5040",.8)
def swirl(x,y,z,c="#f4f7f2",flip=1):
    """a curl of foam"""
    return G(P("M-15 5Q-13 -9 0 -9Q11 -8 10 1Q8 8 0 6Q-6 3 -2 -2Q1 -4 4 -1M-22 7Q-19 2 -15 5M10 3Q15 8 23 4","none",c,1.7),f"translate({f(x)} {f(y)}) scale({z*flip:.2f} {z:.2f})")
def dry_bed(q,w,c1,c2):
    """a river of sand"""
    dk=mix(c2,"#14161c",.6);lt="#8a6a3a";o=P(rib(q,[w]*len(q),60),c1,dk,1.6);p_=sample(q,90);N=normals(p_);k=int(w/3)
    for e in range(-k,k+1):o+=P(cr([(p_[j][0]+N[j][0]*(e*2.8+1.7*math.sin(j*.9+e*.7)),p_[j][1]+N[j][1]*(e*2.8+1.7*math.sin(j*.9+e*.7))) for j in range(0,91,2)]),"none",lt,.8,.8 if e%2 else .5)
    for j in range(8,86,11):
        a,b=p_[j];e=R.uniform(-.4,.4)*w;a+=N[j][0]*e;b+=N[j][1]*e;z=min(1.2,w/26);o+=G(P("M-13 3Q-9 -8 0 -7Q8 -6 7 0Q5 5 0 3Q-2 0 2 -2","none","#f3f4ee",1.6),f"translate({f(a)} {f(b)}) scale({z:.2f})")
    return over(o)
def water(q,w,c1="#4f88a8",c2="#2f5f88"):
    """running water: a blue stream with waves that follow its course, curls of foam and light along the banks; where it ends on the margin it widens into a small pool"""
    if c1=="#e0c896":return dry_bed(q,w,c1,c2)
    for _ in range(8):R.random() # so that the rest of a painting stays as it was
    r=random.Random(len(NOW[0])*31+int(w));dk=mix(c2,"#101c34",.55);lt="#d6e6e6";p_=sample(q,90);N=normals(p_);k=max(2,int(w/5.5));sh=[rib(q,[w]*len(q),60)];pools=[]
    for x,y in(q[0],q[-1]):
        if -20<x<X0-4 or W0-X0+4<x<1020:pools.append((x,y));sh.append(cr([(x+math.cos(t*.5236)*w*(1.7+.14*math.sin(t*2.1)),y+w*.12+math.sin(t*.5236)*w*(1.12+.1*math.cos(t*1.7))) for t in range(12)],True))
    at_=lambda j,e:(p_[j][0]+N[j][0]*e,p_[j][1]+N[j][1]*e);o=union(sh,c1,1.6,dk);flow=""
    for e in range(-k,k+1):
        z=e/(k+.35)*w;flow+=P(cr([at_(j,z+w*.05*math.sin(j*.55+e*1.7)+1.4*math.sin(j*1.3+e)) for j in range(0,91,2)]),"none",(lt,mix(c1,"#ffffff",.35),c2)[(e+k)%3],(1.2,1,1.7)[(e+k)%3],(.85,.7,.8)[(e+k)%3])
    for s_ in(1,-1):flow+=P(cr([at_(j,s_*(w-2.4-1.2*math.sin(j*.9))) for j in range(0,91,2)]),"none","#f4f7f2",1.5,.75)
    for n_,j in enumerate(range(5,88,9)):a,b=at_(j,r.uniform(-.5,.5)*w);flow+=swirl(a,b,min(1.25,w/24),flip=1 if n_%2 else -1)
    i=uid("c");defs.append(f'<clipPath id="{i}">'+"".join(f'<path d="{d}"/>' for d in sh)+"</clipPath>");o+=f'<g clip-path="url(#{i})">{flow}'
    for x,y in pools:o+="".join(P(C2(x,y+w*.12,w*r_),"none",lt,1.2,.8) for r_ in(.35,.7,1.05,1.4))+swirl(x,y,min(1.4,w/18))
    o+="</g>"
    for x,y in pools:
        for t in(.25,.75,1.3,1.9,2.5,3.0):a,b=x+math.cos(t)*w*1.75,y+w*.12+math.sin(t)*w*1.2;o+=lump(a,b+6,r.uniform(18,30),r.uniform(11,18),r.choice(ROCK)) if int(t*4)%3 else iris(a,b+8,r.uniform(.45,.6),r.choice(("#d8432f","#e58aa0","#3d62ad")))
    return over(o)
def crag(x,y,w,h,lean,pal,r):
    """a tongue of rock, as the masters of Herat and Tabriz painted them: a knobbed edge, pale at the rim, colour laid in waves within"""
    n=26;k=r.uniform(3.2,5);ph=r.uniform(0,3);pt=[]
    for i in range(n+1):
        t=math.pi*(1-i/n);q=.88+.14*abs(math.sin(t*k+ph))+.03*math.sin(t*11+ph);s=math.sin(t);pt.append((x+math.cos(t)*w*.5*q+lean*s**1.4*h*.55,y-s**.72*h*q))
    cx,cy=x-lean*w*.1,y+h*.1;L=lambda s,a=0,b=None:[(cx+(p-cx)*s+(1-s)*lean*h*.28,cy+(q_-cy)*s) for p,q_ in pt[a:b]];dk=mix(pal[2],INK,.4)
    o=P(cr(pt+[(x+w*.52,y+h*.7),(x,y+h*.85),(x-w*.52,y+h*.7)],True),lg(pal[0],pal[1],mix(pal[0],pal[1],.5)),"none",0)
    o+=P(cr(L(.82)+[(x+w*.3,y+h*.5),(x-w*.3,y+h*.5)],True),lg(mix(pal[1],pal[2],.3),pal[1],mix(pal[0],pal[1],.5)),"none",0,.85)
    # fingers that run down from the knobs, with a light edge each
    for i in range(4,n-3,3):
        a,b=pt[i];e=L(.34)[i];m_=(a+(e[0]-a)*.5+r.uniform(-4,4),b+(e[1]-b)*.5);o+=P(rib([(a,b+h*.03),m_,(e[0],e[1]+h*.2)],[w*.05,w*.035,0],10),pal[0],"none",0,.75)+P(cr([(a+w*.05,b+h*.05),(m_[0]+w*.05,m_[1]),(e[0]+w*.03,e[1]+h*.2)]),"none",pal[2],1,.8)
    for i in range(3,n-2):a,b=pt[i];e=L(.93)[i];o+=P(f"M{f(a)} {f(b)}L{f(e[0])} {f(e[1])}","none",dk,.6,.55)
    return o+P(cr(L(.9,3,-3)),"none",pal[2],.8,.6)+P(cr(pt),"none",dk,1.7)
def shrub(x,y,s,r):
    return globe(x,y,52*s,r,r.choice(["#5f8f4e","#6f9a50","#4f8458"])) if r.random()<.55 else twig(x,y,46*s,r)
def tresses(p,n,l,mane,r,side=1):
    """hair along a line, strand by strand"""
    q=sample(p,n);hi=mix(mane,"#c9b8a8",.4);o=""
    for i,(x,y) in enumerate(q):
        z=l*r.uniform(.75,1.15)*(.6+.4*math.sin(math.pi*min(1,.15+i/n)));o+=P(rib([(x,y),(x-z*.42,y+z*.18*side),(x-z*.52,y+z*.62),(x-z*.86+r.uniform(-4,4),y+z)],[2.2,4.2,2.8,0],12),mane if i%3 else mix(mane,hi,.35),hi,.6)
    return o
def horse_tail(p,mane,r):
    hi=mix(mane,"#c9b8a8",.4);o=P(rib(p,[5]+[13]*(len(p)-2)+[1],24),mane,INK,1)
    for k in range(-4,5):o+=P(cr([(a+k*2.4*math.sin(math.pi*i/(len(p)-1)),b+k*1.7*math.sin(math.pi*i/(len(p)-1))) for i,(a,b) in enumerate(p)]),"none",hi if k%2 else mix(mane,INK,.5),.8,.8)
    return o
def lotus(s,r):
    o="".join(P("M0 0Q-11 -13 0 -34Q11 -13 0 0Z","#d8b13c","#9a7418",1,.95,f'transform="rotate({a}) scale({1 if abs(a)<60 else .8})"') for a in(-84,84,-56,56,-28,28,0));return o+P("M-9 0Q0 9 9 0Q0 -6 -9 0Z","#d8b13c","#9a7418",1)+"".join(P(f"M{a} -20v-9","none","#9a7418",.8) for a in(-3,0,3))
def gilt_bird(s,r):
    return P(cr([(-34,6),(-10,-6),(4,-16),(16,-20),(24,-15),(18,-9),(14,2),(0,10),(-14,10)],True),"#d8b13c","#9a7418",1)+P("M24 -15l9 3l-10 2Z","#d8b13c","#9a7418",.8)+C(18,-15,1.3,"#6a4c10")+"".join(P(rib([(-12,6),(-40,14+k*5),(-72,10+k*11)],[3,2.6,.3],10),"#d8b13c","#9a7418",.8) for k in(-1,0,1))+"".join(P(f"M{-12+k*6} {-2+k}q6 5 1 10","none","#9a7418",.9) for k in range(4))+P("M0 10l-2 9M6 9l0 9","none","#9a7418",1)
def gilt(r):
    """the margin as the gilders left it: flowers, leaves and birds in gold on tinted paper"""
    o="";L=[]
    beasts=[(X,Y,46) for X,Y in((330,44),(676,1358),(50 if PAGE[0]==FX else 950,330),(50 if PAGE[0]==FX else 950,1090))] if PAGE[0]>0 else [];L+=beasts
    for _ in range(2600):
        x,y=r.uniform(20,980),r.uniform(20,1380);big=r.random();q=42 if big<.3 else 27
        if PAGE[0]+30<x<PAGE[0]+FW-30 and FY+30<y<FY+FH-30:continue
        if all(math.dist((x,y),(a,b))>q+w for a,b,w in L):L.append((x,y,q))
    for i,(x,y,q) in enumerate(L):
        near=sorted(L,key=lambda p_:math.dist((x,y),p_[:2]))[1:3];o+="".join(P(f"M{f(x)} {f(y)}Q{f((x+a)/2+(b-y)*.28)} {f((y+b)/2-(a-x)*.28)} {f(a)} {f(b)}","none","#b08a2a",1.1,.7) for a,b,_ in near)
    for i,(x,y,q) in enumerate(L):
        if i<len(beasts):k_=(i+int(r.random()*4))%4;o+=G(gilt_beast(k_),f"translate({f(x)} {f(y+(28 if k_%2==0 else 24))}) scale({(.4,.5,.3,.42)[k_]*(-1 if i%2 else 1)} {(.4,.5,.3,.42)[k_]})");continue
        a=r.uniform(0,360);leaf=lambda t,z:P("M0 0Q-9 -9 0 -25Q9 -9 0 0ZM0 0V-19","#d8b13c","#9a7418",.9,1,f'transform="rotate({t:.0f}) scale({z:.2f})"')
        m=(lotus(1,r) if i%3 else gilt_bird(1,r)) if q>30 else "".join(leaf(a+k*r.uniform(38,50),r.uniform(.7,1.1)) for k in range(-1,2)) if i%3 else "".join(C(math.cos(k*1.257)*7.4,math.sin(k*1.257)*7.4,5.6,"#d8b13c","#9a7418",.9) for k in range(5))+C(0,0,3,"#b08a2a")+leaf(60,.9)+leaf(200,.9)
        t=r.uniform(-20,20) if q>30 and i%3==0 else r.uniform(-60,60);o+=G(m,f"translate({f(x)} {f(y)}) rotate({t:.0f}) scale({(1.0 if q>30 else .92)*(-1 if i%2 else 1):.2f} {1.0 if q>30 else .92})")
    return f'<g opacity=".62">{o}</g>'
MIXED=(("#e9d6dc","#a98bb0","#573c68"),("#dbe5d6","#8fb3a2","#3a6054"),("#f3d9c3","#d8946f","#86432e"),("#efe0bd","#d0a864","#7a5226"),("#dfe4ea","#93a9c6","#43597f"))
DEEP=("#4a6b48","#2f4c38")
def leafplant(x,y,s,r,deep=False):
    """a low plant with broad outlined leaves"""
    ink="#22402a" if not deep else "#1a3020";o=""
    for a in(-72,72,-46,46,-20,20,0):o+=G(P("M0 0Q-9 -12 0 -34Q9 -12 0 0Z",r.choice(["#6f9a55","#88ab5c","#5c8a50"] if not deep else ["#8fb35c","#a8c46a","#79a254"]),ink,.9)+P("M0 -2V-28","none",ink,.6,.8),f"rotate({a}) scale({r.uniform(.8,1.1):.2f})")
    return over(G(o+"".join(P(f"M0 -8L{a} {b}","none",ink,1)+flower(a,b,5.6,c) for a,b,c in((-9,-44,r.choice(["#d8432f","#e58aa0"])),(9,-50,r.choice(["#f3efe2","#e2703a"])))[:r.randint(0,2)]),f"translate({f(x)} {f(y)}) scale({s:.2f})"))
def horse(x,y,s,col="#2b2630",flip=1,cl="#c4382f",mane="#0f0c14",legs=True):
    """a slender horse with a small head and an arched neck; legs=False leaves out the legs and the tail"""
    r=random.Random(5);light=int(col[1:3],16)>150;ln=mix(col,INK,.62) if light else mix(col,"#d9c3a8",.4)
    hoof=lambda a,b,t:G(P("M-7 -4L8 -4L13 11L-10 11Z","#5a4636",INK,1.2)+P("M-8 -4h17","none",GOLD,2.4),f"translate({a} {b}) rotate({t})")
    lb=[rib([(142,40),(196,66),(226,58),(258,64),(288,98)],[25,15,9,6.5,7],30),rib([(-124,20),(-168,78),(-196,100),(-236,118),(-264,150)],[38,20,10,6.5,7],30)]
    lf=[rib([(124,44),(168,98),(202,112),(236,134),(250,170)],[28,16,9.5,6.5,7],30),rib([(-108,16),(-112,86),(-150,122),(-190,150),(-207,196)],[43,24,11,7,7.4],30)]
    b=cr([(-168,-22),(-148,-54),(-100,-66),(-30,-50),(56,-54),(116,-66),(168,-34),(176,8),(150,48),(70,58),(-20,48),(-88,44),(-138,50),(-172,20)],True)
    nk=cr([(84,-50),(112,-106),(156,-162),(206,-192),(232,-160),(214,-126),(202,-84),(186,-24),(150,10),(104,0)],True)
    hd=cr([(206,-191),(230,-193),(252,-174),(280,-138),(297,-118),(293,-104),(276,-103),(254,-121),(234,-132),(214,-144)],True)
    er=cr([(212,-184),(212,-214),(228,-190)],True);er2=cr([(226,-188),(232,-216),(240,-184)],True);o=""
    if legs:o+=horse_tail([(-162,-30),(-214,-54),(-262,-24),(-292,34),(-344,58)],mane,r)+union(lb,mix(col,INK,.14),1.5)+hoof(289,102,-42)+hoof(-268,155,36)
    o+=union([b,nk,hd,er,er2]+(lf if legs else []),col,1.6)+(hoof(251,175,-12)+hoof(-209,201,18) if legs else "")
    if light:
        for X,Y,n in((-140,-14,16),(-112,26,12),(-92,-44,8),(146,-10,12),(168,-60,9),(126,30,8)):
            for _ in range(n):a,e=X+r.uniform(-24,24),Y+r.uniform(-20,20);o+=C(a,e,r.uniform(2.6,4.6),mix(col,"#7f8fa8",.5),x_='opacity=".7"')+C(a,e,1.3,col)
    o+="".join(P(q,"none",ln,1,.85) for q in ("M-150 -40Q-118 -10 -134 40","M-90 38Q-84 10 -98 -14","M124 -40Q160 -14 142 40","M112 34Q104 14 112 -8","M60 50Q10 42 -40 42","M196 -98Q180 -60 178 -30","M236 -140Q250 -146 252 -160","M276 -110q8 -3 14 0","M170 -128Q186 -110 190 -96"))
    if legs:o+="".join(P(q,"none",ln,.9,.8) for q in ("M206 104q8 4 6 14","M-158 116q-2 8 6 12","M-116 60Q-104 84 -120 100"))
    o+=tresses([(206,-190),(158,-160),(116,-106),(92,-58)],34,46,mane,r)+tresses([(224,-192),(236,-182)],4,22,mane,r,.3)
    o+=P("M250 -160Q258 -167 266 -156Q258 -152 250 -160Z","#fffaf0",INK,1)+C(258.6,-159,2.9,"#111")+P("M247 -163Q258 -172 268 -158","none",INK,1.2)+C(289,-114,2,"#7d1f14")
    # tack
    o+=P(cr([(284,-104),(266,-134),(240,-160),(226,-190)]),"none",GOLD,2.6)+P(cr([(250,-120),(264,-134),(279,-141)]),"none",GOLD,2.6)+P(cr([(236,-134),(240,-160),(246,-182)]),"none",GOLD,2)+C(265,-134,3.4,"#c4382f",INK,.8)
    o+=P(cr([(274,-108),(196,-66),(96,-84),(64,-92)]),"none","#a8322a",2.4)+P("M222 -128Q216 -112 220 -98","none",GOLD,1.6)+P("M216 -100h9l5 26q-9 5 -18 0Z","#c4382f",INK,1)+C(220.5,-101,4,GOLD,INK,.9)
    q=[(74,-6),(118,26),(160,18),(182,-14)];o+=P(cr(q),"none",INK,5)+P(cr(q),"none",GOLD,3.6)+"".join(P(f"M{f(a-2.6)} {f(e+2)}h5.2l2 13h-9Z","#c4382f",INK,.8) for a,e in sample(q,7)[1:7])
    q=[(-62,-26),(-120,2),(-168,-8)];o+=P(cr(q),"none",INK,5)+P(cr(q),"none",GOLD,3.6)+"".join(P(f"M{f(a-2.6)} {f(e+2)}h5.2l2 12h-9Z","#c4382f",INK,.8) for a,e in sample(q,6)[1:6])
    d="M-62 -62C-20 -52 50 -52 78 -68C92 -20 92 26 80 62C40 74 -30 70 -66 58C-78 20 -76 -30 -62 -62Z"
    o+=cloth(d,cl,step=14)+P("M-55 -51C-20 -42 44 -42 70 -56C80 -16 81 18 71 51C34 62 -24 59 -57 48C-66 18 -65 -20 -55 -51Z","none",GOLD,2.2)+P("M-50 -45C-18 -37 40 -37 65 -49C74 -14 75 14 66 45C32 55 -22 52 -52 42C-60 16 -59 -18 -50 -45Z","none",GOLD,.9)+"".join(P(f"M{f(a)} {f(e)}v8","none",GOLD,1.8) for a,e in sample([(-64,59),(-20,69),(30,70),(79,62)],16))
    return pelt(o),f"translate({x} {y}) scale({s*flip} {s})"
def rider(robe,trous,skin="#f6d9bd",beard=None,head=None,arm=None,motif=GOLD):
    o=P(rib([(14,-52),(50,-14),(60,34),(56,84)],[26,21,14,10]),trous,INK,1.5)+P("M34 -20Q50 6 50 60M60 0q4 20 0 40","none","#1b1020",1,.5)
    o+=P(cr([(42,58),(68,58),(68,88),(82,98),(98,97),(94,107),(48,107)],True),"#7a3b22",INK,1.4)+P("M42 66q13 5 26 0","none",GOLD,2)+P("M40 109h56M44 109Q48 66 64 20M92 109Q86 70 70 20","none",GOLD,2.2)
    d=cr([(-28,-100),(36,-98),(56,-50),(78,-6),(64,22),(30,16),(4,40),(-34,34),(-52,-10),(-44,-60)],True)
    o+=cloth(d,robe,motif,15)+P(cr([(76,-2),(62,17),(30,11),(3,34),(-33,28)]),"none",GOLD,2)+"".join(P(q,"none","#2a1420",1.1,.6) for q in ("M-18 -78Q-34 -30 -26 26","M-2 -78Q-8 -20 2 30","M12 -78Q24 -30 30 8","M24 -80Q46 -40 58 10"))
    o+=cloth(cr([(-42,-190),(0,-202),(40,-186),(40,-130),(34,-78),(-28,-78),(-40,-130)],True),robe,motif,15)+P("M-10 -198Q0 -182 14 -198M2 -186L4 -96","none",GOLD,2.4)+"".join(P(f"M4 {k}h{q}","none",GOLD,1.6) for k in(-172,-154,-136,-118) for q in(-9,9))+"".join(P(q,"none","#2a1420",1,.55) for q in ("M-34 -160Q-20 -150 -10 -154","M-30 -100Q-16 -112 -4 -108","M30 -102Q20 -114 10 -110"))
    return o+P("M-32 -90C-10 -82 18 -82 37 -88L36 -78C20 -71 -10 -71 -31 -80Z",GOLD,INK,1.2)+C(4,-80,5,"#1f6f78",INK,1)+P(rib([(-20,-80),(-30,-54),(-26,-28)],[4,6,5],8),"#1f6f78",INK,1)
def goldsky(w,h,y0=0):
    """a sky of leaf gold, rubbed and scratched by time"""
    r=random.Random(int(h));return rect(0,y0,w,h,lg("#d3a02c","#e0b446","#e8c468"))+"".join(P(f"M{f(x)} {f(y)}h{f(r.uniform(14,90))}","none",r.choice(["#f6dc86","#b5831c","#f0cf6a"]),r.uniform(.5,1.4),r.uniform(.15,.5)) for x,y in((r.uniform(-20,w),r.uniform(y0,y0+h)) for _ in range(int(h*.9))))
PR,TE,GR,OR,BL,PU,RD="#a8396b","#1f6f78","#2f7a56","#d9762b","#2b4fa0","#7a559c","#c4382f"
def river(y,w=40,a=18,c="#9dbcd2"):
    q=[(x,y+a*math.sin(x/130)) for x in range(1060,-60,-120)]
    return water(q,w,"#e0c896","#b0905f") if c=="#d9bb84" else water(q,w)
def bank(y,w,n=15,a=18):
    o=""
    for i in range(n+1):
        x=60+i*880/n+R.uniform(-16,16);Y=y+a*math.sin(x/130);o+=lump(x,Y-w+8,R.uniform(18,40),R.uniform(10,20),R.choice(ROCK))+lump(x+20,Y+w+10,R.uniform(20,48),R.uniform(12,26),R.choice(ROCK))
    return o
def crest(line,size=90,rows=3,pals=None,*a,**k):
    """rocky heights along a line: leaning tongues of rock in drifting colours. At the sides they run out over the frame."""
    pals=[p[:3] for p in pals] if pals else MIXED;free=line[-1][0]<900;r=random.Random(int(line[0][0]*3+line[-1][1]+size));o="";x0,x1=line[0][0]-(0 if free else 50),line[-1][0]+(0 if free else 50);ph=r.uniform(0,6)
    L=[(x0,line[0][1])]+list(line)+[(x1,line[-1][1])] if not free else list(line);low=max(b for _,b in line)+size*1.9
    if not free:o+=P(cr(L+[(x1,low),(x0,low)],True),mix(pals[0][0],pals[-1][1],.4),"none",0)
    n=max(3,int((x1-x0)/(size*.5)));m=rows+(0 if free else 1)
    for q in range(m):
        it=[]
        for i,(x,y) in enumerate(sample(L,n)):
            u=i/n;big=1+.42*math.sin(u*11+ph+q*2)+r.uniform(-.12,.2);it.append((r.random(),x+r.uniform(-.14,.14)*size,y+q*size*.52+size*.2+r.uniform(-.08,.08)*size,size*r.uniform(.72,1),size*1.08*big*max(.62,1-.12*q),.62*math.sin(u*7+ph+q*.7)+r.uniform(-.1,.1),pals[int(u*len(pals)*1.25+q*.9+r.uniform(0,.55)+ph)%len(pals)]))
        for _,x,y,w,h,l,p_ in sorted(it):o+=crag(x,y,w,h,l,p_,r)
        if q<m-1:
            for x,y in sample(L,max(2,n//4)):
                if r.random()<.55:o+=shrub(x+r.uniform(-20,20),y+q*size*.52-size*.1,size/90*r.uniform(.6,.9),r)
    if size>60:
        for x,y in sample(L,7)[1:7]:
            if r.random()<.75:o=(globe(x,y-size*.4,size*r.uniform(.8,1.15),r,r.choice(["#5f8f4e","#4f8458"])) if r.random()<.6 else twig(x,y-size*.34,size*.9,r))+o
    if free:
        for x,y in sample([(a,b+size*(rows*.52+.42)) for a,b in line],max(4,int(n*1.1))):o+=lump(x,y+r.uniform(-6,8),size*r.uniform(.34,.6),size*r.uniform(.22,.36),pals[r.randrange(len(pals))])
    i=uid("m");g=uid("g");a,b=min(b for _,b in line),max(b for _,b in line);defs.append(f'<linearGradient id="{g}" gradientUnits="userSpaceOnUse" x1="0" y1="{f(b+size*.25)}" x2="0" y2="{f(b+size*1.25)}"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="{i}" maskUnits="userSpaceOnUse" x="-100" y="-100" width="2300" height="1700"><rect x="-100" y="-100" width="2300" height="1700" fill="url(#{g})"/></mask>')
    return f'<g class="out" data-fade="{i}">{o}</g>' if size>60 else o
def grass(x0,y0,x1,y1,c="#7f9a6a",c2="#5f7f55",step=44,big=8,avoid=lambda x,y:False,cols=("#d8432f","#f3efe2","#e58aa0","#3d62ad","#f0b43c")):
    """the plain of the old paintings: fine tufts strewn over it, and flowering plants, each painted for itself"""
    o="";dry=c.startswith("#c3");y=y0;row=0
    while y<y1:
        x=x0+(step/2 if row%2 else 0);z=.62+.42*(y-y0)/max(1,y1-y0)
        while x<x1:
            X,Y=x+R.uniform(-.34,.34)*step,y+R.uniform(-.24,.24)*step;x+=step
            if avoid(X,Y) or R.random()<.1:continue
            q=c2 if R.random()<.6 else c;e=R.uniform(-1.5,1.5);v=z*R.uniform(.8,1.25);o+=P("".join(f"M{f(X+k*.5*v)} {f(Y)}q{f(k*.35*v)} {f(-7*v)} {f((k*1.5+e)*v)} {f(-(14-abs(k)*.7)*v)}" for k in(-6,-3.4,-.6,2.6,5.6)),"none",q,1.15)
            if not dry and R.random()<.13:w=R.choice(cols);o+="".join(P(f"M{f(X)} {f(Y)}L{f(X+a*v)} {f(Y-b*v)}","none",c2,.9)+flower(X+a*v,Y-b*v,2.7*v,w) for a,b in((-6,17),(1,22),(7,16)))
        y+=step*.66;row+=1
    for _ in range(big):
        for _ in range(30):
            X,Y=R.uniform(x0+20,x1-20),R.uniform(y0+(y1-y0)*.1,y1)
            if not avoid(X,Y):o+=iris(X,Y,R.uniform(.7,1.05),R.choice(cols)) if R.random()<.4 else leafplant(X,Y,R.uniform(.7,1.1),R,c=="#9dba68");break
    return o
def iris(x,y,s=1,c="#d8432f"):
    """a flowering plant with long leaves"""
    r=random.Random(int(x*5+y));o="".join(P(rib([(0,0),(a*.35,-b*.62),(a,-b)],[2.4,3.6,0],10),q,"#24502f",.8)+P(f"M0 0Q{a*.4} {-b*.6} {a*.9} {-b*.92}","none","#24502f",.5,.7) for a,b,q in((-30,24,"#4f8a5a"),(-19,42,"#6f9f5a"),(27,27,"#4f8a5a"),(17,45,"#6f9f5a")))
    for a,b,z in((-14,-50,7.4),(4,-66,8.4),(20,-46,7)):o+=P(f"M0 0Q{a*.3} {b*.6} {a} {b}","none","#2f6239",1.3)+flower(a,b,z,c)
    o+=P("M10 -32q8 -4 11 -13q-9 2 -11 13Z","#8fb05a","#24502f",.7)
    return over(G(o,f"translate({f(x)} {f(y)}) scale({s:.2f})"))
def folds(top,seated):
    """the folds of a robe: fine lines in a darker tone over its pattern"""
    dk=lambda d,w=1.25,o=.62:P(d,"none","#2a1420",w,o)
    if seated:L=[[(-22,top+104),(-34,-34),(-54,-10)],[(-12,top+106),(-14,-30),(-30,-4)],[(4,top+106),(8,-30),(-2,2)],[(16,top+106),(28,-34),(30,-4)],[(26,top+102),(46,-34),(60,-12)]]
    else:L=[[(-22,top+103),(-27,-52),(-38,-6)],[(-10,top+106),(-12,-46),(-23,0)],[(3,top+108),(6,-42),(-3,2)],[(12,top+106),(19,-48),(20,2)],[(23,top+103),(30,-54),(40,-6)]]
    o="".join(dk(cr(q))+dk(cr([(a+4,b+8) for a,b in q[:2]]+[(q[2][0]+5,q[2][1]-16)]),.8,.45) for q in L)
    return o+"".join(dk(f"M{a} {top+84}q{a*.12} -14 {a*.1+b} -26",1,.5) for a,b in((-20,-3),(-8,2),(10,-2),(21,3)))+dk(f"M-27 {top+34}q8 8 20 10M26 {top+36}q-7 7 -18 9M-25 {top+42}q8 7 16 8",1,.5)
def chenar(x,y,h,seed=3,lean=0,cols=("#4f8a4e","#7fa552","#e0a83a","#d9682f","#c8452c")):
    """a plane tree: a pale trunk with patches of bark, and large leaves turning gold and red"""
    r=random.Random(seed);br,tips=branches(x,y,-math.pi/2+lean,h,r,4,(.34,.74));z=h/400;w=h*.032
    br=br+[cr([(x-w*2.4,y+10),(x-w*1.05,y-w*1.2),(x-w*.8,y-w*3),(x+w*.8,y-w*3),(x+w*1.1,y-w*1.2),(x+w*2.6,y+9),(x+w*.6,y+3),(x-w*.4,y+12)],True)];o=trunk(br,"#bfcab4")
    for k in range(10):X,Y=x+r.uniform(-.018,.018)*h+math.sin(lean)*k*h*.028,y-k*h*.028-6;o+=f'<ellipse cx="{f(X)}" cy="{f(Y)}" rx="{f(r.uniform(2.4,5)*z)}" ry="{f(r.uniform(4,8)*z)}" fill="{r.choice(["#e3e2c8","#94a48e","#a5a98c"])}"/>'
    return over(o+leafy(tips,1.45*z,cols,"#33331c",r,2,46*z))
def brook(pts,w=26):
    """water between stones and flowers"""
    q=sample(pts,40);o=water(pts,w);N=normals(q)
    for i in range(0,41,2):
        for s in(1,-1):
            a,b=q[i][0]+N[i][0]*s*(w+3),q[i][1]+N[i][1]*s*(w+3)
            o+=lump(a+R.uniform(-6,6),b+6,R.uniform(16,36),R.uniform(9,20),R.choice(ROCK)) if (i//2+(s>0))%4 else iris(a,b+3,R.uniform(.5,.7),R.choice(["#d8432f","#e58aa0","#3d62ad","#f0b43c"]))
    return o
def vg_plane(x,y,h,cs=None,lean=.12,seed=5):return over(globe(x,y,h*.9,random.Random(seed)))
def jz_plain(top,c1,c2,step=46,big=10,avoid=lambda x,y:False,g=("#8aa05e","#5f7f4a"),sw=26):
    """the wide plain with its high horizon and a crusted edge"""
    deep=c1==DEEP[0];r=random.Random(int(top));L=[(20,top+sw),(200,top-6),(420,top+sw*.7),(640,top-4),(830,top+sw*.6),(990,top)]
    o=P(cr(L+[(990,1420),(10,1420)],True),lg(c1,c2),INK,1.1)
    if not deep and g[0]=="#8aa05e":
        for x,y in sample(L,60):o+=P(f"M{f(x-11)} {f(y+7)}q-1 -10 7 -10q3 -5 9 -1q8 1 6 11q-5 6 -11 3q-7 3 -11 -3Z",mix(c2,"#a08fb0",.6),mix(c2,"#3a2a50",.75),.9)
    if deep:g=("#9dba68","#7fa35a")
    return o+grass(84,top+sw+24,920,1306,*g,step,big,avoid)
f_=lambda v:f"{v:.1f}"
def mz_tree(x,y,h,seed=3,lean=0):
    """a tree without a leaf"""
    r=random.Random(seed);br,_=branches(x,y,-math.pi/2+lean,h,r,6,(.3,.62),.64);return over(trunk(br,"#a58468"))
def tree(x, y, h, colours, leaf, seed, lean=0):
    """A blossoming tree with other colours: the green of summer, the fire of autumn, the snow of winter."""
    o = blossom(0, 0, 300, colours[0], seed, lean).replace("#fff3f0", colours[1]).replace("#f4d35e", colours[2]).replace("#5f9a5a", leaf)
    return G(o, f"translate({x} {y}) scale({h / 300:.2f})")
def light(x, y, r, colour):
    i = uid("l")
    defs.append(f'<radialGradient id="{i}"><stop offset="0" stop-color="{colour}" stop-opacity=".75"/><stop offset="1" stop-color="{colour}" stop-opacity="0"/></radialGradient>')
    return C(x, y, r, f"url(#{i})")
MEN=[] # the looks of the man who is drawn next
def manlook():
    """how the next man looks, as look() for the women"""
    i=SEEN[1];SEEN[1]+=1;h=sum(map(ord,NOW[0]));n=lambda k,step,off:(i*step+h//off+h)%k
    return {"face":n(6,1,1),"brow":n(7,3,3),"eye":n(4,1,5),"nose":n(5,3,2),"beard":n(6,1,4),"lip":n(3,1,6),"skin":("#f6d9bd","#e9c096","#f3d0ae","#dcaa7c","#efc9a2")[n(5,2,1)],"iris":("#4a2f1c","#3a2416","#6a4a28","#4f5a3a")[n(4,3,3)],"dark":("#241914","#5a3620","#17120f","#7a5030","#3a2418")[n(5,2,7)]}
# men's faces: width of the jaw, chin's height, width of the brow; eyes: height, half width, droop of the outer corner; brows: arch, thickness, height of the inner end
MEN_FACE=((0,24,0),(1.6,22.6,.4),(-1.6,24.6,-.3),(2.2,24.4,1),(-.6,21.8,.8),(.8,25,-.8))
MEN_EYE=((3.3,7,0),(2.6,7.2,.8),(3.8,6.4,-.4),(2.8,6.2,-1))
# brows, low enough to be seen under a turban: the near one from its outer to its inner end, its thickness there, and the far one
MEN_BROW=((((-12.6,-5.2),(-6,-9.8),(3,-7)),(.3,1,.4),((6.8,-7.2),(11.4,-9.6),(16,-5.4))), # a fine arch
    (((-12.4,-7.4),(-5,-8.2),(3.6,-7.4)),(.7,2.3,1.5),((7,-7.4),(11.4,-8.2),(16,-7.2))), # thick and straight
    (((-14,-10),(-6,-8.8),(3.4,-5.4)),(.3,1.7,1.3),((6.6,-5.6),(11.6,-8.8),(17,-9.8))), # rising to the temples
    (((-13.4,-3.4),(-6,-7),(2.8,-9.6)),(.3,1.2,.8),((7.4,-9.6),(12,-7.2),(16.4,-3.8))), # falling to the temples
    (((-13,-5),(-6,-8.8),(5.2,-5.8)),(.4,1.4,1.3),((5,-5.8),(11,-8.8),(16.2,-5.2))), # grown together
    (((-9.6,-7.6),(-5,-8.8),(.6,-7.8)),(.6,2,.8),((8.4,-7.8),(11.6,-8.8),(14.8,-7.4))), # short and bushy
    (((-13.6,-4.6),(-9.4,-9.6),(3,-6.2)),(.3,1.4,.7),((6.8,-6.4),(13.6,-9.6),(16.8,-5)))) # with a corner far out
BEARDS=([(-16,13),(-11,26),(-2,37),(5,43),(10,35),(15.4,20)],[(-16.8,12),(-14.6,24),(-7,33),(3,36),(12,31),(16.4,19)],[(-16,13),(-12.6,28),(-8,42),(-2,54),(4,61),(8.6,50),(12,34),(15.6,18)],
    [(-16.4,13),(-14,27),(-10.6,39),(-6,47),(-.6,39),(3,32),(7,39),(12.6,45),(14.4,33),(16,18)],[(-15.8,8),(-11.4,18.6),(-3,26.6),(4,27.8),(10.4,23.6),(15,13)],None) # pointed, round, long, parted, cropped, on the chin only
def eyes(ink,iris,h_=3.3,w_=7,drop=0):
    """a man's two eyes in three-quarter view, with their lids"""
    o=""
    for x,y,w,h,far in((-4.6,-.6,w_,h_,0),(11.4,-1,min(4.1,w_*.6),h_*.91,1)):
        t=-h*1.1;a,b=x-w,x+w;l,r_=(.5+drop,-.2) if not far else (.5,-.2+drop*.7);up=f"M{f(a)} {f(y+l)}C{f(x-w*.5)} {f(y+t)} {f(x+w*.45)} {f(y+t)} {f(b)} {f(y+r_)}";d=up+f"C{f(x+w*.4)} {f(y+h*.62)} {f(x-w*.45)} {f(y+h*.66)} {f(a)} {f(y+l)}Z";q=x+(.4 if far else .7)
        o+=P(d,"#fffaf1","none",0)+clip(d,C(q,y-h*.16,max(h*.7,2.1),iris)+C(q,y-h*.16,h*.36,"#140c0a")+C(q+.8,y-h*.5,h*.15,"#fff"))
        o+=P(f"M{f(a+1)} {f(y+l+.5)}Q{f(x)} {f(y+h*.8)} {f(b-1)} {f(y+r_+.5)}","none",ink,.5,.7)+P(up,"none","#1c1210",1.2)+P(f"M{f(a+1.6)} {f(y+l-.5-h*.62)}C{f(x-w*.4)} {f(y+t*1.12)} {f(x+w*.4)} {f(y+t*1.12)} {f(b-.8)} {f(y-h*.5)}","none",ink,.6,.65)
    return o
def face(x,y,s=1,flip=1,skin="#f6d9bd",beard=None,hair="#241914",female=False):
    """a man's face in three-quarter view, by the looks in MEN or by the next ones: outline, brows, eyes, nose and beard differ"""
    if female:return G(ladyface(skin,hair,look()),f"translate({x} {y}) scale({s*flip} {s})")
    L=MEN.pop() if MEN else manlook();dk=mix(skin,"#6a3020",.62);old=int(hair[1:3],16)>150;grey=bool(beard) and int(beard[1:3],16)>130;red=beard=="#7a3a1c" # Rostam looks the same everywhere
    br=mix(hair,"#3b2a20",.4) if hair!="#241914" else mix(beard,"#3b2a20",.35) if grey else L["dark"];j,ch,tp=(1.6,24.6,.4) if red else MEN_FACE[L["face"]]
    o=P("M-14 -3C-19 -7 -20 1 -16 7C-15 9 -13 8 -13 5Z",skin,dk,.9)+P(cr([(1,-24),(-10,-21.4),(-15-tp*.6,-12),(-15.2-tp*.4,-2),(-13.8-j*.8,8),(-8.6-j,16.4),(-2.4-j*.5,ch-1.6),(3,ch),(8.4+j*.5,ch-3.4),(13+j*.5,12),(15.6+tp*.3,2),(16+tp*.4,-9),(11,-20.4)],True),skin,dk,1.05)
    o+=C(-7,8,4,"#e58a76",x_='opacity=".28"')+C(12,8,2.6,"#e58a76",x_='opacity=".28"')+eyes(dk,L["iris"],*(MEN_EYE[0] if red else MEN_EYE[L["eye"]]))
    p_,w_,q_=MEN_BROW[1 if red else L["brow"]];t_=1.15 if red else 1.35 if old or grey else .85 if not beard else 1
    o+="".join(P(rib(list(e),[k*t_ for k in(w_ if e is p_ else w_[::-1])],10),br,"none",0) for e in(p_,q_))
    o+={0:P("M6 -5.4Q7.4 2 9.6 6Q10.2 8.6 6.6 8.4","none",dk,1)+P("M3 7.4q.6 1.3 2 .8","none",dk,.7),1:P("M6 -5.4Q7 -2.4 7.5 .6Q8.6 4 10.8 6.8Q10.6 9.2 7 8.6","none",dk,1.05)+P("M3 7.6q.4 1.6 2.4 1","none",dk,.7), # straight; with a bridge
        2:P("M6.4 -4Q7 1.6 9.4 5Q11.4 8 8.4 9.2Q6.6 9.4 5.8 8.6","none",dk,1.05)+P("M2.6 6.4q-1.2 2.4 1.8 2.4","none",dk,.85),3:P("M7 -1Q7.6 3 9.2 5.4Q9.6 7.6 6.8 7.4","none",dk,.95)+P("M3.6 6.6q.5 1.1 1.6 .7","none",dk,.65), # broad; short
        4:P("M5.6 -5.6Q7 2.6 10.4 7.4Q10.2 9.6 6.6 9","none",dk,1)+P("M3 8q.6 1.3 2 .8","none",dk,.7)}[1 if red else L["nose"]] # long
    k=L["lip"];m=G(P("M1 13Q3.4 11.4 5.4 12.3Q7.4 11.4 9.4 12.8Q5.4 16.6 1 13Z",("#b8433c","#a8483e","#c25a4c")[k],"none",0),f"translate(5.4 13.4) scale({(1,1.16,.88)[k]} {(1,.86,1.12)[k]}) translate(-5.4 -13.4)")
    if old or grey:o+=P("M-13.4 1.6q-1.8 .2 -2.2 1.4M-12.8 2.8q-1.6 .8 -1.6 2M-7 -15.6Q0 -17.6 8 -15.4M-5 -18.6Q1 -20 6 -18.4","none",dk,.6,.6)
    if beard:
        if beard=="#241914":beard=L["dark"]
        w=3 if red else (1,2,0,2,1,2)[L["beard"]] if grey else L["beard"];lo=mix(beard,"#ffffff",.42) if beard<"#7" else mix(beard,"#3b2a30",.5);edge=mix(beard,INK,.6)
        if w==5:q=cr([(-1,17.4),(-4.6,22),(-3,30),(3,39),(7.4,33),(10.4,24),(9,18),(5,18.8)],True);y0,y1,sp=16,38,.9
        else:q=cr([(-15.4,0),*BEARDS[w],(16.4,2),(13.4,8),(7,9.8),(0,9.8),(-9,11)],True);y0,y1,sp=9,max(b for a,b in BEARDS[w]),1.95
        mid=3 if w==5 else 0
        o+=P(q,beard,edge,1)+clip(q,"".join(P(f"M{f(mid+(k-7.2)*sp)} {f(y0+(k%2))}Q{f(mid+(k-6.8)*sp*(1.1 if w==1 else .97))} {f((y0+y1)*.42)} {f(3+(k-7.5)*(1.3 if w in(1,3,4) else .45))} {f(y1-2-abs(k-8)*(.6 if w==4 else 1.5))}","none",lo,.6,.6) for k in range(16)))
        g=(0,1,2)[(L["brow"]+L["lip"])%3] if not red else 1;e_=(14,17.4,11)[g];z=(1,1.25,.95)[g]
        o+=m+P(rib([(-6-(g==2)*2,e_),(-1,9.9),(5.4,10.8)],[.3,1.5*z,.8*z],8)+rib([(5.4,10.8),(10,9.7),(14.4+(g==2)*1.4,e_-.6)],[.8*z,1.4*z,.3],8),beard,edge,.4)
    else:o+=m+P("M2 18q3 1.2 6 -.2","none",dk,.7,.7)
    return G(o,f"translate({x} {y}) scale({s*flip} {s})")
def pearls(q,n,r=1.35,c="#fffaf0"):return "".join(C(a,b,r,c,"#8a6a4a",.5) for a,b in sample(q,n))
def locks(L,hair):
    """long wavy hair: every lock is a ribbon with fine lines that follow it"""
    lt=mix(hair,"#a5785a" if hair<"#7" else "#8f8478",.55);o=union([rib(q,w,26) for q,w in L],hair,.9,mix(hair,"#120a08",.6))
    for q,w in L:
        p_=sample(q,26);N=normals(p_)
        for e in(-.55,-.15,.3,.65):o+=P(cr([(p_[i][0]+N[i][0]*lerpw(w,i/26)*e,p_[i][1]+N[i][1]*lerpw(w,i/26)*e) for i in range(1,25,2)]),"none",lt,.6,.75)
    return o
def plume(x,y,s,c,c2):
    """a soft feather that curls over"""
    q=[(0,0),(-5,-18),(-2,-36),(10,-46),(22,-42),(25,-31)];p_=sample(q,22);N=normals(p_);o=""
    for i in range(3,23):
        w=2+7*math.sin(i/22*math.pi*.85);a,b=p_[i]
        for e in(1,-1):o+=P(f"M{f(a)} {f(b)}q{f(N[i][0]*w*e*.6)} {f(N[i][1]*w*e*.6-1)} {f(N[i][0]*w*e+2)} {f(N[i][1]*w*e+2)}","none",(c,c2,mix(c,"#ffffff",.4))[i%3],1.7,.95)
    return G(o+P(cr(q),"none",mix(c,"#241914",.5),1),f"translate({f(x)} {f(y)}) scale({s})")
def scarf(q,w,c):
    """a light ribbon in the wind, with its folds"""
    p_=sample(q,30);N=normals(p_);o=P(rib(q,w,30),c,mix(c,"#2a1420",.6),1)
    for e in(-.4,.35):o+=P(cr([(p_[i][0]+N[i][0]*lerpw(w,i/30)*e,p_[i][1]+N[i][1]*lerpw(w,i/30)*e) for i in range(1,30,2)]),"none",mix(c,"#ffffff" if e<0 else "#2a1420",.45),.9,.7)
    return o
def slipper(X):return P(cr([(X-9,3),(X+4,3),(X+14,9),(X+21,7),(X+17,14),(X-8,14)],True),GOLD,INK,1)+P(f"M{X-4} 9q7 -3 14 1","none","#8a2f2a",1.2)
def ladysleeve(sx,sy,hx,hy,main,inner,skin,bend,to,motif=GOLD):
    """a woman's arm: a long, close, flowered sleeve gathered at the wrist, under a short one with a coloured lining"""
    mx,my=(sx+hx)/2,(sy+hy)/2;dx,dy=hx-sx,hy-sy;l=math.hypot(dx,dy) or 1;b=max(7,(96-l)*.45)*bend;ex,ey=mx-dy/l*b,my+dx/l*b
    ux,uy=hx-ex,hy-ey;q=math.hypot(ux,uy) or 1;ux/=q;uy/=q;vx,vy=-uy*bend,ux*bend;dk=mix(skin,"#6a3020",.62);T=lambda a,c:(hx+ux*a*.86+vx*c*.86,hy+uy*a*.86+vy*c*.86)
    o=union([rib([T(-4,0),T(4,0),T(10,.2)],[3,4.1,3.5],6)]+[rib([T(8,c),T(15,c*.95+.3),T(24-abs(c-.4)*1.2,c*.8+1.4)],[1.45,1.2,.5],6) for c in(-2.6,-.8,1,2.7)]+[rib([T(1,-2.6),T(7,-5.6),T(13,-6)],[1.8,1.3,.5],6)],skin,.75,dk)
    o+="".join(P("M{:.1f} {:.1f}L{:.1f} {:.1f}".format(*T(10,c),*T(18,c*.9+.6)),"none",dk,.5) for c in(-1.7,.1,1.9))
    at=lambda k:sample([(sx,sy),(ex,ey),(hx,hy)],41)[round(k*40)]
    o+=weave(rib([(sx,sy),(ex,ey),(ex+(hx-ex)*.55,ey+(hy-ey)*.55),(hx,hy)],[3,9.6,7.4,5],18),inner,mix(main,"#ffffff",.15),2)
    for k in(.8,.86,.92):x,y=at(k);w=8.6-k*3.4;o+=P(f"M{f(x-vx*w)} {f(y-vy*w)}Q{f(x+ux*3)} {f(y+uy*3)} {f(x+vx*w)} {f(y+vy*w)}","none","#2a1420",.8,.55)
    o+=P(rib([(hx-ux*3.4,hy-uy*3.4),(hx,hy)],[5.4,5.2],4),GOLD,INK,.8)
    p_=[at(k/20) for k in range(0,11)];o+=weave(rib([p_[0],p_[2],p_[5],p_[8]],[5,11.6,12.4,12],14),main,motif)
    o+=P(rib([at(.44),at(.475)],[11.6,11.4],4),"#c4382f" if main[1:3]<"b0" else "#2f6f78",INK,.8)+P(rib([at(.4),at(.44)],[12.3,12.3],3),GOLD,INK,.6)
    for k in(.24,.34):x,y=at(k);o+=P(f"M{f(x-vx*9)} {f(y-vy*9)}Q{f(x+ux*4)} {f(y+uy*4)} {f(x+vx*3)} {f(y+vy*3)}","none","#2a1420",.8,.5)
    e_=cr([(sx+to*7+math.cos(t*.785)*10.6,sy+1+math.sin(t*.785)*14) for t in range(8)],True)
    return o+clip(e_,weave(f"M{f(sx+to*7-24)} {f(sy-24)}H{f(sx+to*7+24)}V{f(sy+26)}H{f(sx+to*7-24)}Z",main,motif,pattern(main)))
LOOK=[None,None]
def fig(x,y,robe,coat=None,hat="turban",s=1.0,f=1,beard=None,hands=((44,-120),(-30,-96)),seated=False,fem=False,hc="#c4382f",tilt=0,turn=1,lean=0,motif=GOLD,skin="#f6d9bd",sash="#1f6f78",step=16,hair="#241914",bend=(1,-1),fs=1.12,extra="",part="all",collar=False,shadow=True):
    """a person: origin = floor under the figure, about 250 tall, faces right; tilt bends the head, turn=-1 makes it look back, lean bends the whole figure"""
    top=-142 if seated else -190;dy=top+190;H=[(a,b+(dy if b<-60 else 0)) for a,b in hands] if seated else hands;main=coat or robe;under=robe if coat else lining(robe) if robe!="#a89a84" else "#8f7f68"
    if not fem:
        if part!="arm":LOOK[1]=manlook();MEN[:]=[LOOK[1]]
        if skin=="#f6d9bd" and LOOK[1]:skin=LOOK[1]["skin"]
    if fem:
        if part!="arm":LOOK[0]=look()
        L=LOOK[0];jacket=coat or lining(robe);sk=mix(L["skin"] if skin=="#f6d9bd" else skin,"#fff3e6",.35);inner=mix(jacket,"#fff3e6",.62)
        fr=ladysleeve(17,top+22,*H[0],jacket,inner,sk,bend[0],-1,"#f6dc8b") if H[0] else ""
    else:fr=sleeve(21,top+22,*H[0],main,under,skin,bend[0],-1,motif) if H[0] else ""
    if part=="arm":return G(G(fr,f"rotate({lean})"),f"translate({x} {y}) scale({s*f} {s})")
    if fem:
        vc=hc if hat=="veil" else "#9db4dc";c=mix(vc,"#ffffff",.35)
        e_=-1 if L["sway"]>0 else 1;sweep=scarf([(e_*14,top+34),(e_*42,top+16),(e_*66,top+38),(e_*56,top+78),(e_*80,top+108),(e_*70,top+140),(e_*94,top+158)],[2,6,8.4,8.6,8,5,.5],c)+scarf([(-e_*14,top+44),(-e_*36,top+72),(-e_*32,top+106),(-e_*56,top+132),(-e_*50,top+156),(-e_*68,top+168)],[2,4.6,6,5.6,4,.5],mix(c,"#2a1420",.1))
        b=("" if L["scarf"]==2 else sweep if L["scarf"] and not seated else scarf([(-18,top+40),(-40,top+62),(-34,top+94),(-54,top+118),(-46,top+142),(-62,top+158)],[2,5,6,6,5,.6],c))+(ladysleeve(-17,top+22,*H[1],jacket,inner,sk,bend[1],1,"#f6dc8b") if H[1] else "")+gown(top,seated,robe,jacket,sash if sash!="#1f6f78" else L["sash"],motif,L["cut"],L["sway"])
    else:b=(sleeve(-21,top+22,*H[1],main,under,skin,bend[1],1,motif) if H[1] else "")+garb(top,seated,main,under,sash,motif)
    if collar:b+=P(cr([(-29,top+14),(-16,top+4),(0,top+7),(16,top+4),(29,top+14),(19,top+30),(9,top+26),(1,top+42),(-7,top+26),(-19,top+30)],True),GOLD,INK,1)+"".join(flower(a,top+c_,3.4,"#c4382f") for a,c_ in((0,24),(-16,18),(17,18)))
    b+=G(bust(top,hat,beard,fem,skin,hc,fs*.88,hair,L if fem else None),f"translate(2 {top-6}) rotate({tilt}) scale({turn} 1) translate(-2 {8-top})")+extra
    return G(("" if seated else slipper(-10+L["sway"]*.9)+slipper(20+L["sway"]*.9) if fem else shoe(-14)+shoe(18))+G(dress(b+(fr if part=="all" else "")),f"rotate({lean})"),f"translate({x} {y}) scale({s*f} {s})")
def person(robe,coat=None,hat="turban",beard=None,female=False,hands=((48,-96),(-40,-92)),seated=False,motif=GOLD,skin="#f6d9bd",hatc="#c4382f",sash="#1f6f78",fs=1.12,bend=(1,-1),step=16,hair="#241914"):
    """the same person as in fig(), at the origin"""
    return fig(0,0,robe,coat,hat,1,1,beard,hands,seated,female,hatc,motif=motif,skin=skin,sash=sash,hair=hair,bend=bend,fs=fs*1.05)
SEEN=[0,0]
WISH={("rudabeh",0):dict(style=3,open=True),("kaveh",0):dict(style=1,band="#c4634a"),("kaveh",1):dict(style=5,band="#5f8a7a",turn=1),("kaveh",2):dict(style=0,band="#d8a85a"),("kaveh",3):dict(style=3,band="#8a6ab0"),("kaveh",4):dict(style=2,band="#c4634a"),("kaveh",5):dict(style=5,band="#4f7f9a")}
def look():
    """how the next woman looks. In one painting they come out different in every respect"""
    i=SEEN[0];SEEN[0]+=1;h=sum(map(ord,NOW[0]));n=lambda k,step,off:(i*step+h//off+h)%k
    return {"hair":("#1b2230","#4a2c1c","#241914","#6b3a20","#33211a","#8a5228","#17110f")[n(7,2,3)],"style":n(6,1,5),"dress":n(6,1,7),"cut":n(4,1,2),"skin":("#f6d9bd","#edc6a0","#f8e0c8","#e6b98e","#f3d0ae")[n(5,2,4)],
        "iris":("#5a3a22","#4a6a42","#3a2416","#7a5424","#46607a")[n(5,3,6)],"sway":(16,-13,24,-4,-20)[n(5,2,7)],"gaze":(.7,-1.5,1.3,0)[n(4,3,5)],"lip":(("#c8383f",1,1),("#d86a6a",.84,1.1),("#a82c3c",1.08,.9),("#cc5a4a",.92,1.25))[n(4,1,9)],
        "face":n(7,2,1),"turn":(1,-1)[(i+h//3)%2],"brow_gem":n(4,1,6),"neck":("#8fd0d6","#fffaf0","#d8513f","#e2b84a","#5f8a5a")[n(5,1,3)],"tilt":(9,-6,3,15)[n(4,1,5)],"sash":("#e07a4a","#6f7fc0","#d98fa8","#6fa58a","#f3e6cf","#c9a03a","#9a6fb0")[n(7,3,2)],"scarf":n(3,1,3)}|WISH.get((NOW[0],i),{})
# the faces: outline (temple, cheek, jaw, chin's height and place), the two eyes (x, y, half width, height, slant), brows (height, arch, thickness,
# gap in the middle), nose (x, length, kind), mouth (x, y, width, height), the lid: 1 open … 0 lowered
FACES=(dict(o=(15.4,16,11.4,22.4,4),e=((-5,-.4,6.5,2.9,1.3),(11.7,-.8,3.9,2.6,.9)),b=(8.8,1.7,.62,0),n=(8,7.4,0),m=(5.8,12.8,.92,.95),lid=.94), # oval
    dict(o=(15.8,17.4,14,20.8,2.6),e=((-5.4,.6,5.6,2.7,1.8),(9.8,.4,4.2,2.6,1.3)),b=(7.6,2,.7,1),n=(5.6,7.6,1),m=(4,12.9,.76,.95),lid=.9), # round as the moon, with brows that meet
    dict(o=(15,15.4,11,21.9,4.4),e=((-4.8,-.8,6.3,2.7,.8),(11.2,-1.2,3.8,2.5,.5)),b=(9.2,1.3,.55,0),n=(8.2,7.4,0),m=(5.8,12.7,.84,.85),lid=.8), # slender
    dict(o=(16.6,16.6,9.6,21.8,3.4),e=((-5.8,.4,6.8,3.7,.9),(10.9,0,4.5,3.5,.6)),b=(10.4,1.9,.55,0),n=(7,6.8,2),m=(5,12.8,.78,.95),lid=.95), # a heart, with large eyes
    dict(o=(15.8,16.2,11.8,22.2,1),e=((-7,0,5.6,3,1.1),(8.6,0,5.6,3,1.1)),b=(9,1.8,.6,0),n=(.8,7.6,3),m=(.9,13.1,.92,.95),lid=.92), # seen from the front
    dict(o=(15.4,16,11.4,22.4,4.8),e=((-4.4,1,6.4,2.9,-.5),(11.6,1,3.8,2.6,-.3)),b=(8.8,2.2,.55,0),n=(8.4,7.8,0),m=(6.2,13.2,.9,.95),lid=0), # with lowered eyes
    dict(o=(15.6,16.4,13,22.2,3.8),e=((-5,-.4,6.4,2.8,.5),(11.3,-.8,3.9,2.6,.3)),b=(8,1.1,.86,0),n=(8.2,8,1),m=(5.4,13.4,.96,.95),lid=.86)) # strong
def ladyface(skin,hair,L):
    """a woman's face, by her looks L"""
    if skin=="#f6d9bd":skin=L["skin"]
    skin=mix(skin,"#fff3e6",.35);dk=mix(skin,"#6a3020",.62);old=int(hair[1:3],16)>150;br=mix(hair,"#241914",.35) if not old else mix(hair,"#6a5a50",.5);q=FACES[L["face"]];iris=L["iris"]
    t,c,j,ch,cx=q["o"];front=q["n"][2]==3
    o=P(cr([(.6,-24.6),(-t*.72,-20),(-t,-9),(-c,2),(-j-(.4 if front else 1.4),11.4),(cx-j*.56,ch-2.9),(cx,ch),(cx+j*.54,ch-2.9),(min(j+(1 if front else 3.2),16),10.6),(c+.6,1),(t+.4,-9),(t*.76,-20)],True),skin,dk,.95)
    ly=q["m"][1]-6.4;o+="".join(C(-8.4,ly,k,"#e8788a",x_='opacity=".07"')+C(9.6 if front else 12.6,ly,k*(1 if front else .55),"#e8788a",x_='opacity=".07"') for k in(1.6,2.6,3.6,4.4,5.2))
    for k,(x,y,w,h,z) in enumerate(q["e"]):
        a,b=x-w,x+w;e=-1 if k==0 else 1;out,inn=(a,b) if k==0 else (b,a);yo,yi=y-z*.6,y+.3
        if q["lid"]==0: # the lid is down: a soft curve with long lashes
            low=y+h*.62;o+=P(f"M{f(out)} {f(yo+.4)}C{f(x+e*w*.5)} {f(y-h*1.2)} {f(x-e*w*.4)} {f(y-h*1.2)} {f(inn)} {f(yi)}C{f(x-e*w*.4)} {f(low+.6)} {f(x+e*w*.5)} {f(low+.8)} {f(out)} {f(yo+.4)}Z",mix(skin,"#c98a8a",.3),dk,.6)
            o+=P(f"M{f(inn)} {f(yi)}C{f(x-e*w*.4)} {f(low+.6)} {f(x+e*w*.5)} {f(low+.8)} {f(out+e*.8)} {f(yo)}","none","#1c1210",1.5)+"".join(P(f"M{f(x+e*w*u)} {f(low-.1-u*u*1.3)}q{f(e*(.4+u))} 1.2 {f(e*(1+u*1.8))} 1.9","none","#1c1210",.65) for u in(-.2,.12,.42,.7,.92));continue
        h*=q["lid"];up=f"M{f(out)} {f(yo)}C{f(x+e*w*.45)} {f(y-h*1.42)} {f(x-e*w*.5)} {f(y-h*1.34)} {f(inn)} {f(yi)}";d=up+f"C{f(x-e*w*.4)} {f(y+h*.66)} {f(x+e*w*.45)} {f(y+h*.62)} {f(out)} {f(yo)}Z"
        gx=x+L["gaze"]*(1 if front or k==0 else .6)*(.8 if q["lid"]>.8 else .5);g_=max(h*.72,2)
        o+=P(d,"#fffaf1","none",0)+clip(d,C(gx,y-h*.16,g_,iris)+C(gx,y-h*.16,g_*.5,"#140c0a")+C(gx+.8,y-h*.5,g_*.22,"#fff"))
        o+=P(f"M{f(a+1)} {f(y+h*.4)}Q{f(x)} {f(y+h*.86)} {f(b-1)} {f(y+h*.4)}","none",dk,.5,.7)+P(up,"none","#1c1210",1.25)+P(f"M{f(out-e*1.2)} {f(yo-h*.66)}C{f(x+e*w*.4)} {f(y-h*1.8)} {f(x-e*w*.4)} {f(y-h*1.7)} {f(inn+e*1.4)} {f(yi-h*.6)}","none",dk,.6,.65)
        o+=P(rib([(out-e*2.4,yo-h*.42),(out,yo),(out+e*(2.8 if k==0 or front else 1.5),yo-2.2)],[.4,.8,.1],6),"#1c1210","none",0)
    bh,arch,th,meet=q["b"]
    for k,(x,y,w,h,z) in enumerate(q["e"]):
        e=-1 if k==0 else 1;w*=1.1;q_=[(x+e*(w+1.2),y-bh+arch+.8),(x+e*w*.45,y-bh-arch*.55),(x-e*w*.35,y-bh-arch*.2),(x-e*(w+(2.4 if meet else -.4)),y-bh+arch*(.55 if meet else .3))];o+=P(rib(q_,[.15,th*.8,th,th*.6],10),br,"none",0)
    nx,nl,kind=q["n"];o+={0:P(f"M{nx-1} -.6C{nx-.6} {nl*.3:.1f} {nx+.6} {nl*.55:.1f} {nx+1.5} {nl*.78:.1f}Q{nx+1.9} {nl} {nx-.4} {nl+.1:.1f}","none",dk,.75)+P(f"M{nx-3.8} {nl-.7:.1f}q.5 1 1.7 .7","none",dk,.6),
        1:P(f"M{nx} 1C{nx+.2} {nl*.4:.1f} {nx+2.4} {nl*.55:.1f} {nx+2.8} {nl*.86:.1f}Q{nx+2.4} {nl+1:.1f} {nx+.2} {nl:.1f}M{nx-2.6} {nl-.6:.1f}q-.8 1.4 1.4 1.2","none",dk,.8),2:P(f"M{nx+1.6} {nl*.5:.1f}Q{nx+2.4} {nl*.9:.1f} {nx+.6} {nl}M{nx-2} {nl-.4:.1f}q.5 .9 1.5 .6","none",dk,.75),
        3:P(f"M{nx-3} {nl-.8:.1f}q-.2 1.5 1.5 1.1Q{nx} {nl+1.4:.1f} {nx+1.4} {nl+.3:.1f}q1.7 .4 1.5 -1.1M{nx+2} 1q-.6 3 .2 {nl*.45:.1f}","none",dk,.75)}[kind]
    c,x,y=L["lip"];mx,my,mw,mh=q["m"];o+=G(P("M-4 -.4Q-1.8 -2.6 -.1 -1.5Q1.5 -2.8 4 -.8Q0 .6 -4 -.4Z",mix(c,"#5a1020",.25),"none",0)+P("M-4 -.4Q0 .6 4 -.8Q2.6 2.3 0 2.3Q-2.4 2.3 -4 -.4Z",c,"none",0)+P("M-4.4 -.6Q-1.8 0 -.1 -.3Q1.8 0 4.4 -1","none",mix(c,"#3a0810",.6),.6),f"translate({mx} {my}) scale({x*mw:.2f} {y*mh:.2f})")
    o+=P(f"M{mx-2} {(my+ch)/2+1:.1f}q2 .9 4 -.2","none",dk,.55,.6)+(P("M-9 13q3 2 4 5M-11 4q-2 1 -2.6 2.6M-9.4 -14.6q5 -1.6 10 0","none",dk,.6,.6) if old else "")
    return G(o,"translate(1.2 0) scale(-1 1)") if L["turn"]<0 else o
def braid(q,w,hair,tie):
    """a plait along a line, with a ribbon at its end"""
    p_=sample(q,17);N=normals(p_);dk=mix(hair,"#120a08",.6);lt=mix(hair,"#a5785a" if hair<"#7" else "#8f8478",.55);o=""
    for i in range(16):
        a,b=p_[i];c,d=p_[i+1];t=math.degrees(math.atan2(d-b,c-a));z=w*(1.05-.45*i/16);e=1 if i%2 else -1
        o+=G(P(f"M{f(-z*1.1)} {f(-e*z*.5)}C{f(-z*.4)} {f(e*z*1.25)} {f(z*.9)} {f(e*z*1.2)} {f(z*1.5)} {f(e*z*.1)}C{f(z*.7)} {f(-e*z*.5)} {f(-z*.4)} {f(-e*z*.7)} {f(-z*1.1)} {f(-e*z*.5)}Z",hair,dk,.8)+P(f"M{f(-z*.7)} {f(-e*z*.2)}Q{f(z*.2)} {f(e*z*.8)} {f(z*1.1)} {f(e*z*.25)}","none",lt,.6,.8),f"translate({f(a)} {f(b)}) rotate({t:.0f})")
    a,b=p_[16];return o+locks([([(a,b),(a-2,b+7),(a+1,b+13)],[w*.55,w*.6,.2])],hair)+P(rib([(a-w*.8,b),(a+w*.8,b+1)],[2,2],3),tie,INK,.7)+P(f"M{f(a)} {f(b)}q-7 1 -8 7M{f(a)} {f(b)}q6 2 6 8","none",tie,1.5)
def tress(style,hair,tie):
    """her hair behind the face: loose waves, one plait, two plaits, straight, pinned up, or short curls"""
    if style==1:return locks([([(-4,-20),(-19,-8),(-20,10),(-15,24)],[7,9,8,5]),([(10,-18),(18,-4),(17,12),(14,22)],[5,5,4,1])],hair)+braid([(-15,16),(-20,38),(-13,62),(-16,88),(-11,112)],7.4,hair,tie)
    if style==2:return locks([([(-4,-20),(-19,-8),(-20,8),(-17,20)],[7,8.6,7.6,4.6]),([(10,-18),(18,-4),(18.6,10),(18,20)],[5,5,4.4,3])],hair)+braid([(-18,14),(-26,36),(-22,60),(-28,86)],5.6,hair,tie)+braid([(18,16),(24,36),(21,58),(26,80)],4.8,hair,tie)
    if style==3:return locks([([(-6,-20),(-21,-4),(-23,26),(-26,58),(-24,92),(-27,112)],[6,8.4,8.6,8.8,8,6]),([(-6,-10),(-14,14),(-14,46),(-13,80),(-15,106)],[6,7.4,7.4,7,5]),([(10,-18),(18.6,-2),(20,26),(22,56),(21,78)],[5,5,4.8,4.6,3.4])],hair)
    if style==4:return locks([([(-4,-20),(-18,-8),(-19,6),(-14,16)],[7,8,7,3]),([(10,-18),(17.4,-4),(16.4,9),(13,15)],[5,4.6,3.4,.4]),([(-15,10),(-20,20),(-16,29),(-21,38)],[2.4,2.6,2,.2])],hair)+P(C2(-23,-3,10.4),hair,mix(hair,"#120a08",.6),1)+"".join(P(f"M{-30+k*3} {-9+k}q5 8 {9-k} 13","none",mix(hair,"#a5785a" if hair<"#7" else "#8f8478",.55),.7) for k in range(4))
    if style==5:return locks([([(-6,-20),(-23,-10),(-20,4),(-30,14),(-22,26),(-31,38),(-24,46),(-18,41)],[6,7.6,7.4,7,6.4,5,2.6,.2]),([(-8,-6),(-16,10),(-9,22),(-18,34),(-10,45),(-15,50)],[6,7,6.4,5.4,3,.2]),([(10,-18),(20,-8),(16,6),(25,17),(18,29),(27,38),(31,33)],[5,5.4,5,4.8,3.8,2,.2])],hair)
    return locks([([(-6,-20),(-22,-6),(-21,12),(-31,28),(-24,46),(-36,64),(-28,82),(-40,98),(-36,110),(-27,106),(-31,99)],[6,8,7.6,7.4,7.2,6.6,5.6,4,2.6,1.6,.2]),([(-6,-14),(-17,4),(-11,22),(-21,40),(-12,58),(-22,74),(-13,90),(-20,102),(-26,97)],[7,8,7.6,7.4,7,6,4.4,2.4,.2]),([(-8,0),(-9,18),(-4,34),(-13,50),(-5,66),(-12,80),(-6,84)],[5,6,5.6,5,4,2,.2]),([(10,-18),(19,-4),(17,10),(24,24),(18,38),(26,52),(20,64),(28,74),(33,69)],[5,4.8,4.4,4.4,4,3.4,2.4,1.4,.2])],hair)
def C2(x,y,r):return f"M{f(x-r)} {f(y)}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z"
def ladyhead(hat,skin,hc,hair,L):
    """about the middle of the face: veil, hair, face, headdress and jewels"""
    old=int(hair[1:3],16)>150
    if hair=="#241914":hair=L["hair"]
    if skin=="#f6d9bd":skin=L["skin"]
    st=(3,4)[L["style"]%2] if old else L["style"];d_=(0,3)[L["dress"]%2] if old else L["dress"]
    if hat in("crown","diadem"):d_=6
    elif hat!="veil":d_=5
    if "band" in L:d_=7
    vc=hc if hat=="veil" else ("#9fc3cf","#e3a9b6","#c6b3dd","#efe3c2")[L["dress"]%4];dkv=mix(vc,"#2a1420",.5);dk=mix(hair,"#120a08",.6);lt=mix(hair,"#a5785a" if hair<"#7" else "#8f8478",.55);o=""
    if d_ in(0,1,4,6) and "open" not in L: # a veil that falls behind her
        d=cr([(4,-31),(-15,-28),(-26,-10),(-31,22),(-42,58),(-60,92),(-52,99),(-34,92),(-22,100),(-10,84),(0,40),(20,34),(26,58),(33,52),(31,20),(25,-8),(17,-27)],True) if d_ in(0,6) else cr([(4,-30),(-14,-28),(-25,-12),(-29,14),(-36,42),(-34,64),(-22,58),(-10,66),(4,40),(18,36),(24,46),(32,40),(29,12),(24,-10),(17,-26)],True)
        o+=f'<g opacity=".8">{P(d,vc,INK,1.1)}</g>'+clip(d,"".join(P(cr(q),"none",dkv,.8,.5) for q in([(-14,-24),(-24,14),(-34,56),(-46,94)],[(-10,-20),(-20,24),(-26,62),(-32,96)],[(-6,-10),(-14,40),(-18,98)],[(20,-16),(27,18),(27,52)]))+"".join(C(-22-k*2.4+(k%2)*7,-4+k*7,1,"#f6dc8b") for k in range(12)))+P(d,"none",GOLD,.9)
    if d_==2:o+=scarf([(-14,-16),(-30,-12),(-40,0),(-54,-4),(-64,8)],[3,5,5,4.4,.6],vc)+scarf([(-14,-14),(-28,0),(-32,18),(-44,30),(-42,42)],[3,5,5,4,.5],mix(vc,"#2a1420",.12))
    o+=tress(st,hair,vc if vc[1] in "3456789abc" else "#c4382f")+P(rib([(1,18),(1.6,36)],[7,8.2],4),mix(skin,"#fff3e6",.35),mix(skin,"#6a3020",.62),.9)+ladyface(skin,hair,L)
    # hair parted over the brow; each style frames the cheeks in its own way
    a={3:[(5,-26),(-9,-26),(-18,-15),(-18,0),(-17,12),(-12,20),(-5,19),(-10,14),(-13.6,4),(-13.6,-6),(-7,-15),(5.6,-18)],4:[(5,-26),(-9,-26),(-18,-15),(-18.6,-2),(-15.6,3),(-14.4,-6),(-8,-14.6),(5.6,-17)]}.get(st,[(5,-26),(-9,-26),(-18,-15),(-18.6,2),(-15.6,13),(-11.4,16.4),(-10.8,12),(-13.4,8),(-13.4,-4),(-7,-14),(5.6,-18)])
    b=[(4,-26),(14,-23),(18.6,-11),(18.4,3),(15.6,11.6),(14.8,8),(15.6,-3),(12,-13),(5,-18)] if st!=4 else [(4,-26),(14,-23),(18.6,-11),(18.4,-3),(16.4,1),(15.4,-6),(11.4,-14),(5,-17.6)]
    for q in(a,b):o+=P(cr(q,True),hair,dk,.9)
    o+="".join(P(cr(q),"none",lt,.55,.8) for q in([(4,-24),(-8,-22),(-15.6,-11),(-16.4,-1)],[(4,-21.6),(-6,-19),(-14,-9)],[(5,-23),(13,-18),(17,-6)]))
    gem=lambda x,y,r,c:C(x,y,r,c,GOLD,1.1)+C(x-r*.3,y-r*.3,r*.28,"#fff")
    jew=("#1f8a8a","#c4382f","#3a5fb0","#7a4a9a")[(L["brow_gem"]+L["dress"])%4]
    if d_==6:o+=crown(3,-21,1.0 if hat=="crown" else .8)
    elif d_ in(0,5):
        c=vc if hat=="veil" else hc;o+=P(cr([(-17,-15),(-13,-27),(1,-33.4),(14,-28),(18.6,-14),(11,-20.6),(2,-23),(-8,-21.6)],True),c,INK,1)+"".join(C(x,y,1.1,"#fff7e0") for x,y in((-9,-25),(-3,-28),(4,-29),(10,-26)))+P(cr([(-17,-14.6),(-8,-21.4),(2,-22.8),(11,-20.4),(18.6,-13.6)]),"none",GOLD,2.1)
        if d_==5:o+=plume(-6,-28,.8,("#7a4a9a","#d8735a","#3f8fb0")[L["cut"]%3],("#3f8fb0","#f0d078","#e3a9b6")[L["cut"]%3])+gem(-6,-27,3.2,jew)
    elif d_==1:o+="".join(P("M0 0Q4 -5 9 -2Q5 3 0 0Z","#6f9a55","#2f5232",.6,1,f'transform="translate({x} {y}) rotate({t})"') for x,y,t in((-16,-16,200),(-8,-25,250),(3,-28,280),(13,-24,330),(18,-15,30)))+"".join(flower(x,y,q,c,"#f6dc8b",6) for x,y,q,c in((-15.6,-15,4.4,"#e58aa0"),(-9.6,-22.4,5,"#fbf0dc"),(-1,-26,5.2,"#d8513f"),(7.4,-25,4.8,"#fbf0dc"),(14,-19.6,4.6,"#e58aa0"),(18,-12.6,3.6,"#d8513f")))
    elif d_==2:o+=P(cr([(-18,-10),(-15,-22),(-4,-28.6),(8,-27.4),(17,-19),(18.8,-11),(11,-18),(1,-20.4),(-9,-18)],True),vc,INK,1)+P(cr([(-17,-13),(-8,-22),(4,-24),(16,-16)]),"none",dkv,.8,.7)+P(cr([(-16,-17),(-7,-25),(5,-26)]),"none","#fff",.8,.6)+P(C2(-16.4,-14,4),vc,INK,.9)
    elif d_==3: # the veil lies over her head and hangs down on both sides
        q=[(3,-32),(-13,-28.6),(-22,-13),(-25,14),(-36,50),(-46,84),(-30,80),(-16,86),(-13,56),(-16,28),(-17.4,4),(-14,-12),(-6,-21),(4,-22.6),(12,-19),(17,-8),(18,10),(19,30),(24,52),(36,48),(31,18),(25,-10),(16,-27)];d=cr(q,True);o+=f'<g opacity=".74">{P(d,vc,INK,1.1)}</g>'+clip(d,"".join(P(cr(e),"none",dkv,.8,.5) for e in([(-10,-27),(-20,2),(-24,40),(-32,82)],[(-8,-26),(-18,-4),(-20,34),(-22,84)],[(14,-24),(22,0),(25,34),(29,50)]))+"".join(C(x,y,1,"#f6dc8b") for x,y in((-18,-14),(-22,4),(-20,22),(-26,40),(-20,54),(-32,66),(-22,72),(21,-6),(25,12),(23,30),(28,42))))+P(cr(q[7:19]),"none",GOLD,1.9)
    elif d_==7: # a simple woman: only a ribbon round her hair
        q=[(-19,-8),(-15,-17),(-6,-22.4),(3,-24),(11,-21.4),(17,-15),(19.4,-8)];return o+P(cr(q),"none",INK,3.2)+P(cr(q),"none",L["band"],2.1)
    else:o+=P(cr([(-17,-13),(-9,-19.6),(3,-21.6),(12,-19),(18.6,-12),(16,-19),(11.6,-20),(9,-27),(5,-24),(2.6,-33),(0,-24.4),(-5,-28),(-7,-22.6),(-13,-22)],True),GOLD,INK,1)+"".join(C(x,y,1.3,"#fffaf0",INK,.5) for x,y in((2.6,-33),(9,-27),(-5,-28)))
    k=L["brow_gem"]
    if k==0:o+=pearls([(-15.6,-10),(-9,-13.6),(-3,-13.4),(3,-17)],9,1)+pearls([(3,-17),(8,-13.6),(12,-13.4),(16.4,-9.4)],7,1)+gem(3,-15.6,2.2,jew)
    elif k==1:o+=P("M3 -20v4","none",GOLD,1)+P("M3 -17q-3 4.4 0 5.6q3 -1.2 0 -5.6Z",jew,GOLD,.8)
    elif k==2:o+=P(cr([(-15.6,-10),(-7,-15.6),(3,-17.4),(11,-15),(16.6,-9.6)]),"none",GOLD,1.1)+"".join(C(x,y,1,jew,GOLD,.5) for x,y in((-9,-13.4),(-3,-15.6),(3,-16.2),(9,-14.6)))
    if st!=3 and d_!=3:o+=(pearls([(-15.8,12),(-17,17)],2,1.1)+gem(-17,19.6,1.9,jew)) if k%2==0 else P("M-15.4 10v5","none",GOLD,.9)+P("M-15.4 14q-3 5 0 7q3 -2 0 -7Z",GOLD,INK,.5)
    n=L["neck"];o+=pearls([(-6.8,30),(-3,36),(2,38),(7,35.6),(9.8,30)],12,1.2,n) if k!=3 else P(cr([(-6.8,30),(-3,35),(2,37),(7,34.6),(9.8,30)]),"none",GOLD,1.8)+gem(2,38.6,2.2,n)
    return o
def bust(top,hat="turban",beard=None,female=False,skin="#f6d9bd",hatc="#c4382f",fs=1.12,hair="#241914",L=None):
    """head, hair and hat of a person whose shoulders are at height top"""
    if female:L=L or look();k=fs*.8;return G(ladyhead(hat,skin,hatc,hair,L),f"translate(2 {top+2-34*k:.1f}) rotate({L['tilt']}) scale({k:.3f})")
    o=""
    if hat in("turban","helmet","cap","crown") and beard:o+=locks([([(-13,top-46),(-22,top-30),(-21,top-16),(-27,top-6)],[5,5.4,4.4,.4]),([(-12,top-44),(-17,top-26),(-15,top-12),(-20,top-3)],[4,4.6,3.6,.4])],hair)
    o+=face(2,top-36,fs,1,skin,beard,hair,False)
    if hat=="turban":o+=turban(3,top-50,fs,c2=hatc)
    elif hat=="crown":o+=P(cr([(-20,top-46),(-16,top-62),(3,top-68),(22,top-60),(22,top-46),(4,top-52)],True),hair,INK,1)+crown(3,top-54,fs*1.05)
    elif hat=="diadem":o+=P(cr([(-22,top-44),(-18,top-64),(2,top-76),(22,top-62),(24,top-44),(4,top-58)],True),hair,INK,1)+crown(3,top-58,fs*.8)
    elif hat=="helmet":o+=helmet(3,top-53,fs)
    elif hat=="leopard":o+=leopard(3,top-52,fs)
    elif hat=="cap":o+=P(cr([(-20,top-48),(-14,top-72),(4,top-86),(20,top-70),(24,top-48),(2,top-54)],True),hatc,INK,1.2)+P(cr([(-22,top-46),(2,top-52),(26,top-46),(26,top-55),(2,top-62),(-22,top-55)],True),"#5a3620",INK,1.1)
    return o
CURVE=cr
def gown(top,seated,robe,jacket,W,motif,cut_,sway=0):
    """a long robe that falls in folds, with a short jacket, a long open coat, a gold yoke, or a waistcoat and apron (cut_), and a sash; without head and arms"""
    ln=lambda q,w=.9,o=.55:P(cr(q),"none","#2a1420",w,o);t=top;y=t+86;cr=lambda q,c=False:CURVE([(a+(0 if seated else sway*max(0,(b+104)/100)**1.5),b) for a,b in q],c)
    if seated:
        d=cr([(-58,1),(-64,-16),(-47,-42),(-24,-62),(-15,-92),(-21,-118),(-13,-138),(0,-143),(13,-138),(21,-118),(15,-92),(25,-66),(56,-52),(86,-30),(104,-8),(130,2),(112,8),(82,4),(56,10),(24,5),(-8,10),(-36,4)],True)
        F=[[(-16,-70),(-34,-40),(-56,-8)],[(-10,-68),(-20,-36),(-36,2)],[(-2,-66),(0,-34),(-10,6)],[(6,-66),(26,-34),(34,4)],[(12,-68),(46,-42),(70,2)],[(18,-68),(62,-46),(96,-6),(116,4)]]
        hem=[(-60,-2),(-36,1),(-8,7),(24,2),(56,7),(82,1),(112,5)]
    else:
        d=cr([(-44,2),(-39,-40),(-28,-78),(-15.4,-106),(-21,-150),(-24,-170),(-13,-186),(0,-190),(13,-186),(24,-170),(21,-150),(15.4,-106),(28,-80),(40,-44),(54,-6),(66,4),(46,7),(30,3),(12,9),(-6,4),(-24,9)],True)
        F=[[(-12,-100),(-24,-56),(-34,0)],[(-7,-98),(-12,-50),(-20,5)],[(-1,-98),(2,-48),(-3,4)],[(5,-98),(14,-52),(14,6)],[(9,-98),(24,-54),(33,2)],[(12,-100),(32,-62),(52,0)]]
        hem=[(-43,-2),(-24,5),(-6,0),(12,5),(30,-1),(46,3),(62,2)]
    folds_=clip(d,"".join(P(rib([(a+(0 if seated else sway*max(0,(b+104)/100)**1.5),b) for a,b in q],[1,5,8],12),"#2a1420","none",0,.1) for q in F[::2]))+"".join(ln(q) for q in F)
    o=weave(d,robe,motif)+folds_+P(cr(hem),"none",GOLD,2);edge=lambda q,w=1.9:P(cr(q),"none",GOLD,w)
    if cut_==0: # short jacket with points on the hips
        for q in([(-1,t+2),(-13,t+5),(-24,t+20),(-21,t+44),(-17,y),(-30,y+26),(-41,y+46),(-22,y+38),(-12,y+42),(-6,y+4),(-3,t+40)],[(3,t+2),(13,t+5),(24,t+20),(21,t+44),(17,y),(30,y+24),(45,y+44),(26,y+38),(16,y+42),(10,y+4),(6,t+40)]):
            o+=weave(cr(q,True),jacket,"#f6dc8b")+edge(q[-3:]+[q[0]])+edge(q[5:9],1.7)+ln([(q[3][0]*.8,t+48),(q[4][0]*.8,y-8)],.8)+ln([(q[4][0]*.85,y+8),(q[5][0]*.95,y+32)],.8)
        o+=pearls([(1.6,t+30),(2,y-14)],6,1.2)
    elif cut_==1: # long coat, open over the robe
        low=((-52,-12),(-34,-4),(78,-14),(52,-3)) if seated else ((-46,-16),(-25,-9),(54,-14),(34,-8))
        for q in([(-1,t+2),(-13,t+5),(-24,t+20),(-21,t+44),(-17,y),(-31,y+34),low[0],low[1],(-14,y+42),(-6,y+4),(-3,t+40)],[(3,t+2),(13,t+5),(24,t+20),(21,t+44),(17,y),(34,y+32),low[2],low[3],(21,y+42),(10,y+4),(6,t+40)]):
            o+=weave(cr(q,True),jacket,"#f6dc8b")+edge(q[-4:]+[q[0]])+edge(q[6:8],1.7)+ln([(q[4][0]*.8,y+8),(q[5][0]*.9,y+40),(q[6][0]*.86+q[7][0]*.1,q[6][1]-2)],.8)
    elif cut_==2: # an embroidered yoke and a wide border
        q=[(-15,t+5),(-22,t+22),(-10,t+32),(2,t+40),(14,t+32),(22,t+22),(15,t+5),(2,t+10)];o+=P(cr(q,True),jacket,INK,1)+edge(q[1:6],1.8)+"".join(flower(a,t+b,3,"#f6dc8b","#c4382f") for a,b in((-13,20),(-4,27),(7,27),(16,20)))+clip(d,P(cr([(a*1.1,b-9) for a,b in hem]),"none",jacket,7)+P(cr([(a*1.1,b-14) for a,b in hem]),"none",GOLD,1.2))+P(d,"none",INK,1.4)
    else: # a waistcoat, and an apron with a fringe
        a=[(-7,y+8),(-15,y+42),(-19,y+72),(2,y+78),(24,y+72),(19,y+42),(10,y+8)] if not seated else [(-7,y+4),(-14,y+22),(-20,y+44),(4,y+52),(32,y+42),(22,y+20),(10,y+4)]
        o+=weave(cr(a,True),mix(jacket,"#fff3e0",.55),jacket)+edge(a[2:5],2.2)+"".join(P(f"M{a[2][0]+k*4.4:.1f} {a[2][1]+3+3*math.sin(k/9*math.pi):.1f}v6","none",GOLD,1.1) for k in range(10))
        for q in([(-3,t+3),(-13,t+5),(-24,t+20),(-21,t+44),(-18,y+2),(-6,y+3),(-10,t+50)],[(5,t+3),(13,t+5),(24,t+20),(21,t+44),(18,y+2),(9,y+3),(13,t+50)]):o+=weave(cr(q,True),jacket,"#f6dc8b")+edge(q[-2:]+[q[0]])
        o+="".join(P(f"M-5 {t+44+k*10}h12","none",GOLD,1.3) for k in range(4))
    # the sash: a knot with loose ends in front or at the side, or a belt of gold
    o+=P(cr([(-17.4,y-4),(0,y+2),(17.4,y-4),(18,y+8),(0,y+15),(-18.4,y+8)],True),W,INK,1)+ln([(-16,y),(0,y+6),(16,y)],.7)+ln([(-16,y+4),(0,y+10),(16,y+4)],.7)
    if cut_==2:return o+C(1,y+7,6.4,GOLD,INK,1)+C(1,y+7,3,"#c4382f",INK,.6)+"".join(C(k,y+6-abs(k)*.22,1.7,GOLD,INK,.5) for k in(-13,-9,11,15))
    K=scarf([(3,y+9),(11,y+22),(6,y+38),(17,y+52),(12,y+64),(20,y+69)],[2.6,5,5.4,5,3,.4],W)+scarf([(1,y+9),(-7,y+21),(0,y+34),(-10,y+46),(-7,y+53)],[2.6,4.6,4.8,3.4,.4],W)+P(cr([(-6,y+2),(2,y-3),(10,y+3),(8,y+13),(0,y+15),(-6,y+11)],True),W,INK,1)+ln([(-3,y+4),(2,y+8),(7,y+4)],.7)
    return o+(G(K,"translate(-11 -1) rotate(9 0 -100)") if cut_==1 else K)
OLD={k:getattr(m,k) for m,k in((episodes,"camel"),(episodes,"cow"),(episodes,"ram"),(more,"elephant"),(pages,"gd_cat"))}
def shade(i,dev,dark,light_):
    """a filter that lays soft shade along the lower edges of a figure and a little light on the upper ones"""
    k=lambda n,dy,col,o,v:f'<feGaussianBlur in="SourceAlpha" stdDeviation="{v}"/><feOffset dx="-2" dy="{dy}" result="b"/><feComposite in="SourceAlpha" in2="b" operator="out" result="e"/><feFlood flood-color="{col}" flood-opacity="{o}"/><feComposite in2="e" operator="in" result="{n}"/>'
    return f'<filter id="{i}" x="-15%" y="-15%" width="130%" height="130%" color-interpolation-filters="sRGB">{k("s",-dev-1,"#4a2410",dark,dev)}{k("l",dev,"#fff0c8",light_,dev-1)}<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="l"/><feMergeNode in="s"/></feMerge></filter>'
def pelt(c):return f'<g filter="url(#pelt)">{c}</g>'
def dress(c):return f'<g filter="url(#dress)">{c}</g>'
def limb(q,w,n=26):
    """a leg that grows softly out of the body"""
    (a,b),(c,d)=q[:2];return rib([(a-(c-a)*.3,b-(d-b)*.3)]+q,[w[0]*.3]+w,n)
def eye(x,y,s=1,c="#5a3a1c"):return at(P("M-7 1Q0 -6.4 8 .4Q1 4.4 -7 1Z","#f6ecd6",INK,1.2)+C(1,-.8,2.9,c)+C(1,-.8,1.5,"#160d08")+P("M-8 .6Q0 -7.6 9 0","none","#1d120c",1.7),x,y,s)
def hairs(q,c,w=.7,o=.7):
    """fine strokes of the brush: (x, y, angle, length)"""
    return "".join(P(f"M{f(x)} {f(y)}q{f(math.cos(a)*l*.5-math.sin(a)*l*.12)} {f(math.sin(a)*l*.5+math.cos(a)*l*.12)} {f(math.cos(a)*l)} {f(math.sin(a)*l)}","none",c,w,o) for x,y,a,l in q)
def lion_parts(open_=False,drop=9,dark=False):
    """a lion that walks to the right, seen from the side as in the old books: long and lean, with a deep chest, a soft mane that falls over
    the shoulder and a frowning face. Body and head apart; drop lowers the head"""
    r=random.Random(7);c="#d8a052";dk="#bd8340";lt="#f3dbaa";K="#4a2814";leg=limb
    paw=lambda X,Y=0:cr([(X-10,Y-1),(X-9,Y-10),(X,Y-14),(X+11,Y-12),(X+21,Y-6),(X+22,Y+1),(X+14,Y+4),(X-6,Y+4)],True)
    toes=lambda X,Y=0:"".join(P(f"M{X+k} {Y-6}q3.4 4 1.6 9.4","none",K,.9) for k in(7,13))+"".join(P(f"M{X+k} {Y+1}l4.6 3.2l-5.4 .4Z","#f7efdc",K,.5) for k in(9,15,20))
    o=P(rib([(-112,-108),(-142,-112),(-160,-84),(-156,-48),(-176,-26),(-200,-34)],[7,5,4,3.6,3.4,3],30),c,K,1.2)+locks([([(-196,-34),(-208,-44),(-216,-58),(-212,-72)],[4,7.6,5.6,.3]),([(-196,-34),(-212,-38),(-226,-46),(-232,-58)],[3.4,5.4,3.6,.2])],"#7a4222")
    far=[leg([(-80,-92),(-44,-66),(-50,-36),(-28,-5)],[25,13,6.2,6]),paw(-28),leg([(80,-92),(106,-62),(112,-34),(132,-6)],[21,11.4,7.2,6.4]),paw(132)]
    o+=union(far,dk,1,K)+toes(-28)+toes(132)
    body=cr([(-121,-92),(-117,-112),(-98,-125),(-68,-124),(-30,-113),(12,-114),(50,-126),(88,-138),(114,-128),(116,-100),(98,-72),(68,-58),(32,-62),(-8,-76),(-44,-88),(-76,-82),(-106,-76)],True)
    near=[leg([(-90,-95),(-72,-64),(-110,-38),(-108,-5)],[31,17,7,6.4]),paw(-108),leg([(64,-94),(52,-62),(62,-34),(48,-5)],[27,13.6,7.8,7]),paw(48)]
    o+=union([body]+near,c,1.15,K)+toes(-108)+toes(48)
    o+=clip(body,P(cr([(-56,-82),(-10,-70),(34,-55),(74,-53),(96,-68),(58,-70),(20,-75),(-20,-88)],True),lt,"none",0,.65))
    o+=P("M-56 -104Q-44 -84 -60 -66M-106 -92Q-98 -114 -76 -116M34 -110Q22 -88 36 -66M-22 -104q-5 9 0 20M-8 -104q-5 11 1 25M6 -104q-5 13 1 29","none",K,.8,.5)
    o+=hairs([(x,y,2.85+r.uniform(-.25,.25)+(x+60)*.0016,r.uniform(5,9)) for x,y in((r.uniform(-110,60),r.uniform(-112,-84)) for _ in range(130))],"#8a5426",.6,.6)
    o+=hairs([(r.uniform(-100,-80),r.uniform(-84,-60),1.9+r.uniform(-.2,.2),6) for _ in range(16)]+[(r.uniform(52,64),r.uniform(-74,-40),1.7+r.uniform(-.2,.2),6) for _ in range(14)],"#8a5426",.6,.55)
    # the mane: long flames in rows, swept back over the neck and down the breast
    m=P(cr([(100,-182),(78,-174),(60,-152),(54,-122),(62,-92),(80,-76),(100,-80),(114,-94),(124,-112),(130,-140),(120,-176)],True),"#94562a" if not dark else "#1a1620",K,.9);cs=("#874a22","#a05e2c","#b57236","#c78a48") if not dark else ("#1c1822","#262030","#302839","#3a3143")
    for k,(rx,ry,l) in enumerate(((54,58,44),(45,48,38),(36,38,32),(28,30,25))):
        n=21-k*3
        for i in range(n):
            t=1.5+i/(n-1)*2.9;X,Y=116+math.cos(t)*rx,-140+math.sin(t)*ry;a=1.62+(t-1.5)*.8+r.uniform(-.07,.07);L=l*(1.1-.36*abs(t-2.3)/2.1)*(1 if i%2 else .86);g=-.62 if t>2.1 else .5
            q=[(X-math.cos(a)*9,Y-math.sin(a)*9),(X+math.cos(a-g*.3)*L*.34,Y+math.sin(a-g*.3)*L*.34),(X+math.cos(a+g*.25)*L*.7,Y+math.sin(a+g*.25)*L*.7),(X+math.cos(a-g*.1)*L*.9,Y+math.sin(a-g*.1)*L*.9),(X+math.cos(a-g*.55)*L*1.05,Y+math.sin(a-g*.55)*L*1.05)]
            z=[.5,5.8,4.6,2.2,.1];m+=P(rib(q,z,14),cs[k] if i%2 else mix(cs[k],"#e0a860",.22),"#5a2f14",.6);p_=sample(q,12);N=normals(p_)
            for e in(-.4,.3):m+=P(cr([(p_[j][0]+N[j][0]*lerpw(z,j/12)*e,p_[j][1]+N[j][1]*lerpw(z,j/12)*e) for j in(2,5,8,10)]),"none","#5a2f14",.4,.6)
    # the head, turned a little towards us
    h=P(cr([(120,-176),(122,-192),(132,-196),(140,-186),(138,-174)],True),dk,K,1)
    if open_:h+=P(cr([(128,-126),(142,-116),(158,-108),(168,-111),(166,-120),(150,-134)],True),"#e6bd7c",K,1.1)+P(cr([(134,-131),(148,-122),(164,-114),(174,-134),(160,-142)],True),"#8f2a24",K,.9)+P(cr([(142,-128),(154,-119),(164,-118),(160,-128),(150,-133)],True),"#d8736a","#8f2a24",.6)+P("M160 -113l1.6 -9l4.4 8M150 -119l1 -6l4 5","#fffaf0",K,.6)
    h+=P(cr([(102,-160),(106,-176),(120,-186),(136,-185),(148,-175),(158,-165),(172,-158),(179,-150),(178,-140),(168,-134),(152,-133),(144,-126) if open_ else (150,-124),(130,-122),(112,-130),(102,-144)],True),"#dfab60",K,1.2)
    if not open_:h+=P(cr([(140,-134),(156,-131),(170,-134),(170,-126),(160,-120),(146,-121),(136,-126)],True),"#ecc98e",K,.9)
    h+=P(cr([(150,-152),(164,-153),(177,-148),(177,-140),(168,-135),(152,-134),(144,-141)],True),lt,"none",0,.9)
    h+=P(cr([(168,-156),(175,-156),(179,-151),(176,-147),(171,-149)],True),"#6b3226",K,.9)+P("M174 -146Q173 -140 168 -137Q156 -131 146 -137Q142 -140 140 -136","none",K,1.35)
    if open_:h+=P("M168 -137l1 10.6l-5.4 -8.4M154 -134l.4 7l-4 -6","#fffaf0",K,.6)
    h+=P("M147 -172Q150 -163 160 -160M112 -140Q116 -128 130 -126M122 -150Q132 -144 142 -148M126 -181q4 5 2 10M134 -182q3 5 1 9","none",K,.75,.65)
    h+=P("M132 -166Q139 -173 149 -166Q142 -160 132 -166Z","#f2c64a",K,.9)+C(142,-166.4,2.7,"#160d08")+C(142.9,-167.4,.7,"#fff")+P("M128 -168Q138 -178 151 -168","none",K,2)+P("M131 -163Q138 -157 147 -161","none",K,.7,.7)+P(rib([(126,-172),(136,-180),(148,-177)],[.3,1.9,.3],8),"#7a4420","none",0)
    h+=P("M157 -167Q162 -168 164 -163Q160 -161 157 -163Z","#f2c64a",K,.8)+C(161,-164.6,1.5,"#160d08")+P("M155 -169Q161 -172 166 -166","none",K,1.4)
    h+="".join(C(x,y,.85,K) for x,y in((156,-146),(161,-143),(154,-141),(159,-139),(165,-141)))+"".join(P(f"M{a} {b}q{-6} {g*.5} {-15} {g}","none","#fffaf0",.7,.9) for a,b,g in((156,-145,3),(155,-142,6),(158,-139,10)))
    h+=hairs([(x,y,2.8+r.uniform(-.3,.3),4.4) for x,y in((r.uniform(110,136),r.uniform(-172,-132)) for _ in range(34))],"#8a5426",.55,.6)
    h+=P(cr([(100,-173),(98,-187),(106,-196),(116,-191),(118,-178),(110,-171)],True),"#dfab60",K,1.1)+P(cr([(104,-176),(103,-186),(107,-191),(112,-187),(113,-179)],True),"#8f5228","none",0)+hairs([(105+k*1.7,-177,-1.5+k*.1,8) for k in range(5)],lt,.7,.9)
    h+="".join(P(rib([(x,y),(x-6,y+4),(x-13,y+13),(x-13,y+22)],[2.4,3,2,.1],8),q,"#5a2f14",.5) for x,y,q in((101,-170,"#b8763a"),(99,-160,"#c98f48"),(99,-150,"#b8763a"),(101,-141,"#c98f48"),(106,-133,"#b8763a"),(114,-128,"#c98f48"),(124,-124,"#b8763a")))
    return pelt(o),pelt(G(m+h,f"translate(0 {drop})"))
def lion(x,y,s=1,flip=1,open_=False):
    return G("".join(lion_parts(open_)),f"translate({x} {y}) scale({s*flip} {s})")
def lion_ape(x,y,s=1,f=1):
    """the beast that Bahram meets on the rock: a huge yellow lion with a black mouth, black ears and two long plaits like ropes"""
    b,h=lion_parts(True,4,True);h=h.replace("#f3dbaa","#332a3a").replace("#8f5228","#17131d").replace("#e6bd7c","#2a2230").replace("#7a4420","#120d14")
    ears="".join(P(cr(q,True),"#1f1a26","#0f0c14",1.2) for q in([(100,-169),(96,-186),(105,-196),(116,-190),(117,-175)],[(122,-171),(124,-188),(134,-193),(140,-183),(137,-171)]))
    z="".join(braid(q,w,"#241f2c","#c4382f") for q,w in(([(120,-174),(92,-172),(76,-140),(82,-96),(70,-52),(76,-14)],9),([(128,-174),(146,-188),(184,-180),(196,-140),(188,-96),(196,-52)],8)))
    return over(G(b+h+pelt(ears+z),f"translate({x} {y}) scale({s*1.62*f} {s*1.62})"))
def co_lion():
    """the lion that carries the cobbler's boy: body, and head with the mane he holds"""
    b,h=lion_parts(False,18);t="translate(-14 170) scale(1.9)";return G(b,t),"",G(h,t)
def kl_jackal(x,y,c,s=1,f_=1):
    """a jackal or fox that sits and listens: slim, with a sharp muzzle, tall ears and a full tail"""
    r=random.Random(int(x));K="#3a2214";dk=mix(c,"#5a2c14",.35);lt="#fbf0dc";o=P(rib([(-24,-8),(-52,2),(-82,-4),(-98,-28),(-88,-54)],[4,10,14,11,.4],26),c,K,1.1)+P(rib([(-93,-26),(-97,-38),(-88,-54)],[11,8,.4],12),lt,K,.8)
    o+=hairs([(x_,y_,3.2+r.uniform(-.4,.2),9) for x_,y_ in((r.uniform(-84,-40),r.uniform(-10,8)) for _ in range(26))]+[(r.uniform(-104,-88),r.uniform(-34,-12),4.4,9) for _ in range(10)],dk,.7)
    o+=union([rib([(8,-56),(14,-28),(11,-3)],[8,4.6,3.6]),cr([(6,-4),(12,-7),(22,-3),(23,2),(6,2)],True)],dk,1,K)
    B=cr([(-30,0),(-39,-18),(-37,-40),(-25,-62),(-11,-80),(-3,-98),(8,-108),(21,-101),(25,-84),(28,-66),(24,-48),(12,-32),(8,-12),(2,1)],True)
    o+=union([B,rib([(17,-62),(24,-32),(22,-3)],[9.6,5.2,3.9]),cr([(16,-4),(22,-8),(33,-3),(34,2),(16,2)],True),cr([(-18,-3),(-6,-9),(11,-7),(19,-1),(15,3),(-16,3)],True)],c,1.1,K)
    o+=clip(B,P(cr([(14,-104),(24,-100),(34,-64),(20,-46),(13,-62),(16,-84)],True),lt,"none",0))+P("M-4 -8Q-32 -12 -31 -32Q-25 -52 -4 -42Q6 -34 5 -18","none",K,.95,.8)
    o+=hairs([(x_,y_,2.1+r.uniform(-.2,.2),7) for x_,y_ in((r.uniform(-32,4),r.uniform(-74,-16)) for _ in range(60)) if x_>-34-(y_+30)*.6]+[(r.uniform(16,24),r.uniform(-90,-60),1.7,8) for _ in range(9)],dk,.65,.75)
    o+=P(cr([(10,-122),(10,-143),(20,-152),(25,-138),(23,-122)],True),dk,K,1)
    H=cr([(-6,-108),(-3,-122),(8,-131),(21,-130),(32,-120),(46,-111),(61,-104),(62,-99),(54,-96),(38,-94),(24,-91),(10,-93),(-1,-99)],True)
    o+=P(H,c,K,1.1)+clip(H,P(cr([(4,-99),(20,-107),(36,-106),(56,-101),(64,-96),(30,-86),(6,-90)],True),lt,"none",0))+hairs([(4+k*3,-97+k%2*2,2.5,7) for k in range(6)],lt,1.2,1)
    o+=P(cr([(-4,-119),(-9,-140),(-3,-156),(7,-145),(12,-126)],True),c,K,1.1)+P(cr([(-1,-122),(-4,-139),(-2,-148),(4,-140),(7,-126)],True),"#4a2a1c","none",0)+P(cr([(57,-107),(63,-106),(65,-101),(60,-99)],True),"#1d120c",K,.6)
    return at(pelt(o)+P("M22 -114Q28 -119 36 -112Q29 -109 22 -114Z","#f0c860",K,.9)+C(29.6,-113.6,2,"#160d08")+P("M36 -112L41 -108","none",K,1)+P("M60 -99Q48 -96 38 -99","none",K,1)+"".join(P(f"M50 {-101+k}q-7 {1+k} -14 {3+k*2}","none",K,.4,.7) for k in(0,2))+"".join(P(f"M{a} -3v4","none",K,.8) for a in(25,29,14,7,11)),x,y,s,f_)
def hoof(X,Y=0,w=5):return P(f"M{f(X-w*.8)} {f(Y-7)}h{f(w*1.7)}l{f(w*.6)} 8h{f(-w*2.6)}Z","#3b2016","#241408",.7)
def goat(x,y,s=1,f_=1,c="#fbf6ea"):
    """a mountain goat with ribbed horns, a beard and shaggy hair"""
    K="#4a2e1c";dk=mix(c,"#6a4426",.3);r=random.Random(int(x+y))
    o=union([limb(q,[7,3.6,2.8,2.6]) for q in([(-28,-40),(-24,-24),(-28,-12),(-24,-2)],[(24,-42),(28,-24),(25,-12),(28,-2)])],dk,.9,K)+hoof(-24,0,4)+hoof(28,0,4)+P(rib([(-46,-60),(-56,-66),(-58,-56)],[4,4,.3]),c,K,.9)
    B=cr([(-48,-50),(-46,-64),(-28,-70),(4,-67),(30,-72),(46,-62),(42,-44),(26,-34),(0,-33),(-26,-36),(-42,-36)],True)
    o+=union([B,limb([(-36,-46),(-31,-26),(-39,-13),(-36,-2)],[12,5.6,3,2.8]),limb([(34,-46),(35,-26),(33,-13),(36,-2)],[10,5,3,2.8]),rib([(34,-58),(48,-74),(56,-90)],[14,10,8]),cr([(47,-90),(54,-99),(66,-98),(76,-89),(85,-80),(83,-75),(72,-76),(58,-79)],True)],c,1,K)+hoof(-36,0,4)+hoof(36,0,4)
    o+=hairs([(r.uniform(-42,38),r.uniform(-66,-38),1.9+r.uniform(-.3,.3),8) for _ in range(46)]+[(-24+k*6,-35,1.7,8) for k in range(9)]+[(40+k*2,-62-k*3,2,8) for k in range(6)],mix(c,"#5a3418",.55),.7,.75)
    for a,q in((4,"#6b4a30"),(0,"#8a6240")):
        h=[(58+a,-96),(52+a,-114),(38+a,-124),(24+a,-118)];o+=P(rib(h,[4,3.8,2.8,.3],14),q,K,.9)+"".join(P(f"M{f(X-2.6)} {f(Y+1)}l5 -2","none",K,.6) for X,Y in sample(h,9)[1:7])
    o+=P(cr([(50,-90),(38,-92),(34,-85),(46,-83)],True),c,K,.8)+locks([([(74,-76),(75,-68),(71,-60)],[3,3,.3])],mix(c,"#6a4426",.18))
    return at(pelt(o)+P("M62 -92q4 -3 7 1q-4 2 -7 -1Z","#e8b84a",K,.8)+P("M64 -92h3","none","#160d08",1.4)+P("M83 -80l-3 1M83 -76q-6 1 -9 -2","none",K,.9),x,y,s,f_)
def gazelle(horns=True):
    """a gazelle in full flight, thin-legged, with a white belly"""
    K="#4a2814";c="#d79a58";dk="#b87a42";w="#fff6e6";r=random.Random(3)
    o=union([limb([(38,-64),(66,-58),(88,-72),(108,-80)],[9,4,2.6,2]),limb([(-44,-64),(-78,-52),(-98,-60),(-120,-52)],[12,5,2.8,2])],dk,.9,K)
    B=cr([(-66,-70),(-60,-84),(-40,-90),(-4,-84),(30,-88),(52,-86),(56,-68),(40,-54),(10,-53),(-20,-58),(-50,-54)],True)
    o+=union([B,limb([(38,-62),(64,-44),(88,-52),(106,-46)],[11,4.6,2.7,2.1]),limb([(-48,-66),(-70,-38),(-92,-34),(-116,-20)],[17,6.6,3,2.2]),rib([(42,-76),(58,-100),(67,-126)],[16,9,6.4]),cr([(57,-128),(63,-140),(74,-140),(86,-128),(100,-118),(101,-113),(92,-110),(76,-114),(64,-118)],True)],c,1,K)
    o+=clip(B,P(cr([(-60,-54),(-20,-64),(20,-62),(50,-64),(54,-46),(-20,-46)],True),w,"none",0)+P(cr([(-46,-62),(-18,-67),(20,-66),(46,-69)]),"none","#7a4a2a",3,.7))+P(cr([(-60,-74),(-74,-88),(-80,-80),(-70,-68)],True),w,K,.8)+P(rib([(47,-70),(60,-94),(68,-112)],[3,2.4,1],10),w,"none",0,.8)
    o+=hairs([(r.uniform(-56,44),r.uniform(-84,-70),2.95+r.uniform(-.2,.2),6) for _ in range(40)],"#8a5426",.6,.7)+P(cr([(60,-136),(44,-146),(36,-142),(50,-130)],True),c,K,.8)+"".join(P(f"M{X} {Y}l{a} {b}","none","#241408",3) for X,Y,a,b in((104,-79,6,-2),(-116,-53,-6,3),(102,-47,6,2),(-112,-22,-6,4)))
    if horns:o+="".join(P(rib(h,[3,2.8,2,.2],14),"#33241c","#1d120c",.7)+"".join(P(f"M{f(X-2)} {f(Y)}h4","none","#8a6a4a",.7) for X,Y in sample(h,10)[1:7]) for h in([(65,-139),(58,-160),(42,-174),(44,-196)],[(71,-140),(68,-162),(56,-178),(60,-200)]))
    return pelt(o)+P("M73 -130q5 -4 9 1q-5 3 -9 -1Z","#1d120c",K,.8)+C(78,-130.4,.8,"#fff")+P("M82 -128Q88 -122 92 -120","none",K,.8)+C(100,-115.6,1.8,"#1d120c")+P("M99 -112Q92 -111 88 -114","none",K,.8)
def camel(*a,**k):return pelt(OLD["camel"](*a,**k)+C(322,-114,6.8,a[0] if a else "#d3a467")+eye(322,-114,.95))
def cow(*a,**k):return pelt(OLD["cow"](*a,**k)+C(206,-174,6.8,"#b5653a")+eye(207,-174,.95))
def ram(*a,**k):return pelt(OLD["ram"](*a,**k))
def gd_cat(*a,**k):return pelt(OLD["gd_cat"](*a,**k))
def elephant(x,y,s=1,f_=1,cl=RD,top=""):
    """an elephant with folds in its skin"""
    fo=P("M206 -166q10 4 20 -2M212 -152q9 3 18 -3M216 -138q7 3 15 -3M217 -122q6 3 13 -2M217 -106q6 3 12 -2M217 -90q5 3 12 0M-150 -120q10 12 24 14M-148 -104q8 8 18 9M44 -28q12 6 24 0M43 -40q12 6 26 0M-142 -30q12 6 26 0M-143 -42q14 6 28 0M112 -212q-10 30 0 60","none","#5d6076",1.1,.7)+C(184,-198,7.4,"#b7bccb")+eye(184,-197,1.05)+P("M174 -190q9 6 20 1M172 -206q11 -6 22 0","none","#5d6076",1,.8)
    return at(pelt(OLD["elephant"](0,0,1,1,cl)+fo)+top,x,y,s,f_)
def golden(c):
    """the same drawing in gold, for the margin"""
    return re.sub(r' filter="[^"]*"',"",re.sub(r'stroke="#\w+"','stroke="#8f6a14"',re.sub(r'fill="#\w+"','fill="#d8b13c"',c)))
def gilt_beast(k):return golden((gazelle(),goat(0,30,1.2),"".join(lion_parts()),gazelle(False))[k%4])
def lapis(d,inner):
    """a panel of lapis blue with vines in gold"""
    return P(d,"none","#d8ad3c",9)+P(d,"none",INK,6)+P(d,"#1d3680","#e6c25a",3.4)+clip(d,inner)
def corners(sheet_=False):
    """the illuminated corners of a page, and half a medallion in the broad margin"""
    v=lambda *q:vine(*q,15,"#e6c25a",62,"#7fb0a0",("#d8432f","#f3efe2","#e58aa0"),1.5)
    h=[(228,-20),(214,18),(188,20),(178,42),(152,46),(142,68),(118,74),(108,96)];d=cr([(-30,-30)]+h+[(b,a) for a,b in h[::-1]],True)
    o="".join(G(lapis(d,v(0,34,240,34)+v(34,60,34,240)+shamseh(34,34,24,10)),f"translate({x} {y}) scale({a} {b})") for x,y,a,b in((0,0,1,1),(W0,0,-1,1),(0,H0,1,-1),(W0,H0,-1,-1)))
    wide=PAGE[0]==FX;m=cr([(-20,-150),(16,-128),(24,-96),(48,-82),(56,-50),(76,-32),(80,0),(76,32),(56,50),(48,82),(24,96),(16,128),(-20,150)],True)
    return o+G(lapis(m,v(24,-140,24,140)+shamseh(34,0,26,12)),f"translate({0 if wide else W0} {FY+FH/2}) scale({1 if wide else -1} 1)")

def rocks(ridge,depth,size=90,pals=None,rows=4):
    """a hillside of crags from the ridge down to the depth"""
    return crest(ridge,size*1.1,max(2,round(depth/(size*.6))),pals or MIXED)
def outside(inside):
    """only what may leave the picture, with the places it was drawn at; nothing that is seen through a window or an arch"""
    def keep(e):
        if e.get("class")=="out":
            if fade:=e.get("data-fade"):e.set("mask",f"url(#{fade})")
            return True
        if e.get("clip-path"):return False
        for c in list(e):
            if not keep(c):e.remove(c)
        return len(e)>0
    root=ElementTree.fromstring(f"<g>{inside}</g>")
    return ElementTree.tostring(root,"unicode") if keep(root) else ""
def paper(ground):
    r=random.Random(NOW[0]);x=PAGE[0]
    o=rect(0,0,W0,H0,lg("#e0c79e","#d2b182",x2=.35))+gilt(r)+"".join(C(r.uniform(0,W0),r.uniform(0,H0),r.uniform(.5,1.8),r.choice(["#c98f28","#e0b24a","#b98222"]),x_=f'opacity="{r.uniform(.3,.8):.2f}"') for _ in range(420))+corners()
    for k,c,w in((17,"#2f4a78",1.2),(11,INK,.7),(8.6,"#d8ad3c",4),(6.2,INK,.6),(4.8,mix(ground,"#2a2a30",.12),2.4),(3,"#b8412f",1.3),(1.3,"#e2bb4e",2.2)):o+=rect(x-k,FY-k,FW+2*k,FH+2*k,"none",c,w)
    return o
def paper_sheet():
    """an empty sheet of the gilded paper, for the photographs of old pages"""
    NOW[0]="paper";PAGE[0]=-5000
    save("paper",W0,H0,rect(0,0,W0,H0,lg("#e0c79e","#d2b182",x2=.35))+gilt(random.Random(5)))
def verse_panel(name):
    """two lines of the poem on paper flecked with gold; panels.json says in which corner they disturb nothing"""
    at_=PANEL.get(name)
    if not at_ or name not in VERSES:return ""
    v=[re.sub("[ً-ْ«»\u0670]","",t) for t in VERSES[name]["verse"][0]];w=max(200,min(330,60+max(map(len,v))*8.6));h=112
    x=PAGE[0]+(FW-w if at_[1]=="r" else 0);y=FY+(FH-h if at_[0]=="b" else 0);r=random.Random(len(v[0]))
    o=rect(x,y,w,h,"#efe0bd")+"".join(C(r.uniform(x+4,x+w-4),r.uniform(y+4,y+h-4),r.uniform(.5,1.6),"#d8ad3c") for _ in range(90))
    for k,c,z in((0,INK,.8),(-3,"#d8ad3c",4),(-5.6,INK,.6),(-8,"#b8412f",1)):o+=rect(x-k,y-k,w+2*k,h+2*k,"none",c,z)
    return o+"".join(f'<text x="{f(x+w/2)}" y="{f(y+q)}" font-family="Panel" font-size="{min(21,(w-34)/max(map(len,v))/.42):.1f}" text-anchor="middle" direction="rtl" fill="#1c1410">{t}</text>' for q,t in zip((42,86),v))
def framed(W,H,ground,vc,vl,inside,out=""):
    x=PAGE[0]=FX if sum(map(ord,NOW[0]))%2 else W-FX-FW
    t=f"translate({x} {FY}) scale({FW/(W-2*X0):.4f} {FH/(H-2*X0):.4f}) translate({-X0} {-X0})";i=uid("c")
    defs.append(f'<clipPath id="{i}"><path clip-rule="evenodd" d="M0 0H{W}V{H}H0ZM{x} {FY}v{FH}h{FW}v{-FH}Z"/></clipPath>')
    return paper(ground)+inwin(x,FY,FW,FH,G(inside+out,t))+rect(x,FY,FW,FH,"none",INK,1)+f'<g clip-path="url(#{i})">{G(outside(inside)+out,t)}</g>'+verse_panel(NOW[0])
def hero():
    """the first page: the Simurgh with little Zal above a garden; the left side stays calm, for the title"""
    W,H=1900,820
    o=rect(0,0,W,H,lg("#15296a","#2a52a8","#6d9bd0"))+"".join(flower(R.uniform(0,W),R.uniform(0,380),2.6,"#f0d078","#fff",5) if i%3==0 else C(R.uniform(0,W),R.uniform(0,420),1.3,"#f0d078") for i in range(140))
    o+=sunny(1670,120,52)+cloud(1040,96,1.05)+cloud(1440,250,.8,-1)+cloud(630,70,.6)
    o+=rocks([(-60,690),(180,640),(420,680),(640,610),(860,640),(1060,590),(1240,610),(1400,520),(1540,400),(1680,350),(1800,390),(1960,320)],330,96)
    o+=cypress(330,730,230)+cypress(1130,730,300)+cypress(1240,740,220)+cypress(1850,750,330)
    o+=P(cr([(-40,736),(300,712),(700,726),(1100,700),(1500,722),(1940,700),(1950,900),(-50,900)],True),lg("#cfe2b4","#94bb80"),INK,1.6)+grass(0,736,1900,820,step=46,big=14)
    o+=blossom(1590,770,300,seed=9,lean=-.12)+rosebush(1760,800,210,5)+rosebush(1370,800,150,8)+rosebush(700,806,120,3)
    save("hero",W,H,o+nest(1686,372,1.05)+G(simurgh(),"translate(1230 380) scale(.72) rotate(-8)"))
def use(name):
    """name: the painting that is drawn next"""
    NOW[0]=name;SEEN[:]=[0,0];MEN.clear()
    for m in(lib,scenes,more,episodes,tales,pages,icons):
        for k in NEW:
            if hasattr(m,k):setattr(m,k,globals()[k])
NEW=['C2', 'F', 'P', 'arm', 'bank', 'blossom', 'braid', 'branches', 'brook', 'bust', 'camel', 'chenar', 'cloth', 'cloud', 'co_lion', 'corners', 'cow', 'crag', 'crest', 'crown', 'cypress', 'dress', 'elephant', 'eye', 'eyes', 'face', 'fig', 'folds', 'framed', 'garb', 'gazelle', 'gd_cat', 'gilt', 'gilt_beast', 'gilt_bird', 'globe', 'goat', 'golden', 'goldsky', 'gown', 'grass', 'hairs', 'hero', 'hoof', 'horse', 'horse_tail', 'iris', 'jz_plain', 'kl_jackal', 'ladyface', 'ladyhead', 'ladysleeve', 'lapis', 'leafplant', 'leafy', 'light', 'limb', 'lining', 'lion', 'lion_ape', 'lion_parts', 'locks', 'look', 'lotus', 'lump', 'manlook', 'mix', 'mz_tree', 'over', 'pattern', 'pearls', 'pelt', 'person', 'plume', 'ram', 'rider', 'river', 'rocks', 'rose', 'rosebush', 'scarf', 'shade', 'shrub', 'sleeve', 'slipper', 'svg', 'tiles', 'tree', 'tress', 'tresses', 'trunk', 'turban', 'twig', 'vg_plane', 'water', 'weave']
