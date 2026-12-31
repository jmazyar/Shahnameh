# tales.py — paintings of the later stories, drawn as in more.py but richer: rocks like coral, tufts of grass, folds in the clothes,
# tasselled horses, people who look out from behind the hills.
from more import *

# used by most of them
CORAL=[("#f6dfe6","#d99ab0","#8a4a6b","#f3c9a8"),("#e9e0f3","#a992cc","#5f4a8c","#e7b3c4"),("#dce9f2","#86acd0","#3f6393","#c9b8e2"),("#e3f0df","#8fbf9f","#467a5f","#f0dda0"),("#faeac4","#dfb566","#9a6a30","#e9a58f"),("#f8dccb","#e0937f","#9c4a4c","#f3cf8f")]
def finger(x,y,a,l,w,pal,curl=.5):
    """one crag of a painted mountain: root, direction in degrees, length, width; it leans over like a wave"""
    t=math.radians(a);u=(math.cos(t),math.sin(t));v=(-u[1],u[0]);T=lambda k,c:(x+u[0]*l*k+v[0]*l*c,y+u[1]*l*k+v[1]*l*c)
    q=sample([T(-.3,0),T(.25,-.05*curl),T(.65,.02*curl),T(1,.3*curl)],22);N=normals(q);ph=R.uniform(0,6);kn=R.uniform(3.2,5);ws=[w*.34,w*.52,w*.6,w*.5,w*.3]
    def side(s,m):
        r=[]
        for i,(a_,b_) in enumerate(q):
            z=lerpw(ws,i/22)*m*(1+.17*abs(math.sin(i/22*math.pi*kn+ph+(1.5 if s<0 else 0)))-.08);r.append((a_+N[i][0]*z*s,b_+N[i][1]*z*s))
        return r
    e=q[-1];n=(math.cos(t+curl),math.sin(t+curl));tip=[(e[0]+n[0]*w*.26,e[1]+n[1]*w*.26)]
    d=cr(side(1,1)+tip+side(-1,1)[::-1],True);o=P(d,lg(pal[0],pal[1],x2=.5),INK,1.5);s=1 if R.random()<.75 else -1
    m=P(cr(side(s,1.1)+side(s,.42)[::-1],True),pal[3],"none",0,.8)+P(cr(side(-s,1.1)+side(-s,.62)[::-1],True),pal[2],"none",0,.42)
    for k in(.78,.42,.1,-.24,-.6):m+=P(cr(side(s,k)[3:-1]),"none",pal[2],1.1,.75)
    m+=P(cr(side(-s,.8)[6:]),"none","#fff",2.4,.6)
    for i in range(5,21,3):
        a_,b_=side(-s,1)[i],side(-s,.72)[i];m+=P(f"M{f(a_[0])} {f(a_[1])}L{f(b_[0])} {f(b_[1])}","none",pal[2],1,.7)
    return o+clip(d,m)+P(d,"none",INK,1.5)
def crest(line,size=90,rows=3,pals=None,lean=-70,down=.42,sway=26,curl=.55):
    """crags along a line, like the edge of a hill in an old painting; colours drift slowly along it"""
    pals=pals or CORAL;L=sum(math.dist(line[i],line[i+1]) for i in range(len(line)-1));o="";ph=R.uniform(0,6);n=max(3,int(L/(size*.3)))
    for r in range(rows):
        it=[]
        for i,(x,y) in enumerate(sample(line,n)):
            u=i/n;z=size*R.uniform(.72,1.3)*(1-.13*r);it.append((R.random(),x+R.uniform(-9,9),y+r*size*down+R.uniform(-9,9),lean+sway*math.sin(u*9+ph+r)+R.uniform(-9,9),z,pals[int(u*len(pals)*1.7+r*.8+R.uniform(0,.7))%len(pals)]))
        it.sort()
        for _,x,y,a,z,p_ in it:o+=finger(x,y,a,z*1.15,z*R.uniform(.42,.66),p_,curl*(1 if math.sin(x/95+ph)>-.35 else -1)*R.uniform(.7,1.5))
    q=sample(line,int(L/(size*.3)))
    return o+"".join(lump(x+R.uniform(-8,8),y+size*(rows*down+.02)+R.uniform(-8,8),size*R.uniform(.3,.55),size*R.uniform(.2,.36),pals[int(i/len(q)*len(pals)*1.7+rows*.8)%len(pals)][:3]) for i,(x,y) in enumerate(q))
def grass(x0,y0,x1,y1,c="#7f9a6a",c2="#5f7f55",step=44,big=8,avoid=lambda x,y:False,cols=("#d8432f","#f3efe2","#e58aa0","#3d62ad","#f0b43c")):
    """the small even tufts that cover the plain in the old paintings, with a few larger flowering plants"""
    o="";y=y0;r=0
    while y<y1:
        x=x0+(step/2 if r%2 else 0)
        while x<x1:
            X,Y=x+R.uniform(-5,5),y+R.uniform(-4,4)
            if not avoid(X,Y):o+=P(f"M{f(X)} {f(Y)}q-2 -8 -9 -11M{f(X)} {f(Y)}q-1 -9 -2 -15M{f(X)} {f(Y)}q2 -8 8 -11","none",c2 if (r+int(x/step))%3 else c,1.7)
            x+=step
        y+=step*.62;r+=1
    for _ in range(big):
        for _ in range(30):
            X,Y=R.uniform(x0+20,x1-20),R.uniform(y0+40,y1)
            if not avoid(X,Y):o+=iris(X,Y,R.uniform(.8,1.15),R.choice(cols));break
    return o
def iris(x,y,s=1,c="#d8432f"):
    o="".join(P(rib([(0,0),(a*.5,-b*.6),(a,-b)],[3.2,4,0],10),"#4f8a5a","#24502f",.8) for a,b in((-30,24),(-20,42),(26,28),(18,44)))
    for a,b in((-15,-50),(4,-64),(20,-44)):o+=P(f"M0 0Q{a*.3} {b*.6} {a} {b}","none","#2f6239",1.6)+flower(a,b,8,c)
    return at(o,x,y,s)
def folds(top,seated):
    """the folds of a robe, laid over its pattern"""
    dk=lambda d,w=2.4,o=.42:P(d,"none","#1b1020",w,o);lt=lambda d:P(d,"none","#fff",1.8,.38)
    if seated:L=[[(-22,top+104),(-34,-34),(-54,-10)],[(-12,top+106),(-14,-30),(-30,-4)],[(4,top+106),(8,-30),(-2,2)],[(16,top+106),(28,-34),(30,-4)],[(26,top+102),(46,-34),(60,-12)]]
    else:L=[[(-22,top+103),(-27,-52),(-38,-6)],[(-10,top+106),(-12,-46),(-23,0)],[(3,top+108),(6,-42),(-3,2)],[(12,top+106),(19,-48),(20,2)],[(23,top+103),(30,-54),(40,-6)]]
    o="".join(dk(cr(q))+lt(cr([(a+3.4,b) for a,b in q])) for q in L)
    o+="".join(dk(f"M{a} {top+84}q{a*.12} -14 {a*.1+b} -26",1.8,.4) for a,b in((-20,-3),(-8,2),(10,-2),(21,3)))
    return o+dk(f"M-27 {top+34}q8 8 20 10M26 {top+36}q-7 7 -18 9",1.6,.36)
def arm2(sx,sy,hx,hy,fill,skin,bend):
    o=arm(sx,sy,hx,hy,fill,16,skin,bend);mx,my=(sx+hx)/2,(sy+hy)/2;dx,dy=hx-sx,hy-sy;l=math.hypot(dx,dy) or 1;b=max(6,(92-l)*.45)*bend;ex,ey=mx-dy/l*b,my+dx/l*b
    return o+"".join(P(f"M{f(ex-dy/l*k*bend-dx/l*4)} {f(ey+dx/l*k*bend-dy/l*4)}q{f(dx/l*7)} {f(dy/l*7+2)} {f(dx/l*12+dy/l*4*bend)} {f(dy/l*12)}","none","#1b1020",1.5,.45) for k in(9,2,-5))
def fig(x,y,robe,coat=None,hat="turban",s=1.0,f=1,beard=None,hands=((44,-120),(-30,-96)),seated=False,fem=False,hc="#c4382f",tilt=0,turn=1,lean=0,motif=GOLD,skin="#f6d9bd",sash="#1f6f78",step=16,hair="#241914",bend=(1,-1),fs=1.12,extra="",part="all",collar=False):
    """like p, with folds in the clothes; tilt bends the head, turn=-1 makes it look back, lean bends the whole figure"""
    top=-142 if seated else -190;dy=top+190;H=[(a,b+(dy if b<-60 else 0)) for a,b in hands] if seated else hands
    fr=arm2(24,top+26,*H[0],coat or robe,skin,bend[0]) if H[0] else ""
    if part=="arm":return G(G(fr,f"rotate({lean})"),f"translate({x} {y}) scale({s*f} {s})")
    b=(arm2(-24,top+26,*H[1],coat or robe,skin,bend[1]) if H[1] else "")+body(robe,coat,seated,motif,skin,sash,step)+folds(top,seated)
    if collar:b+=P(cr([(-30,top+12),(-16,top+4),(0,top+7),(16,top+4),(30,top+12),(20,top+30),(8,top+26),(0,top+42),(-8,top+26),(-20,top+30)],True),GOLD,INK,1)+flower(0,top+24,4,"#c4382f")
    ey=G("".join(P(d,"none","#241914",1.4) for d in("M-6 0Q-2 -3.6 3 0","M7.5 0Q11 -3.2 14 -.2"))+C(-1,-.4,1.5,"#241914")+C(11,-.4,1.4,"#241914"),f"translate(2 {top-36}) scale({fs})") if hair=="#f7f3ea" else ""
    b+=G(bust(top,hat,beard,fem,skin,hc,fs,hair)+ey,f"translate(2 {top-8}) rotate({tilt}) scale({turn} 1) translate(-2 {8-top})")+extra
    return G(("" if seated else shoe(-14)+shoe(18))+G(b+(fr if part=="all" else ""),f"rotate({lean})"),f"translate({x} {y}) scale({s*f} {s})")
def peek(xs,y,s=.6,start=0,hats=("helmet","turban"),f=None,line=None):
    """people who look out from behind a hill: draw them before its crest"""
    o=""
    for i,x in enumerate(xs):
        c,d=COL[(i+start)%8];k=i%3;Y=line(x) if line else y
        o+=fig(x,Y+(0,14,5)[k]+150*s,c,d if i%2 else None,hats[i%len(hats)],s,(f or (1 if x<500 else -1)),("#241914",None,"#8d8478","#7a3a1c")[(i+start)%4],((40,-196),(-30,-96)) if i%3==1 else ((30,-120),(-30,-96)),hc=COL[(i+start+3)%8][0],tilt=(0,7,-5)[k])
    return o
def steed(col,cl,mane="#0f0c14",spots=None):
    """a horse that stands still, on its four legs; its feet are at y=206"""
    leg=lambda x,w,back:rib([(x,30),(x+(14 if back else 3),96),(x-(14 if back else -1),142),(x-(8 if back else 0),194)],[w,w*.56,w*.27,w*.25],24)
    hoof=lambda x:P(f"M{x-9} 190h18l6 16h-28Z",GOLD,INK,1.3);dk=mix(col,"#2a2233",.2)
    o=P(leg(-92,38,1),dk,INK,2)+hoof(-99)+P(leg(98,26,0),dk,INK,2)+hoof(98)
    o+=feather([(-160,-24),(-208,10),(-204,90),(-226,168)],[9,22,20,1],mane,mane,8,"#6b5f78")
    o+=P(leg(-128,42,1),col,INK,2)+hoof(-135)+P(leg(132,29,0),col,INK,2)+hoof(132)
    b=horse(0,0,1,col,1,cl,mane,legs=False)[0];o+=b
    if spots:o+="".join(C(X+R.uniform(-9,9),Y+R.uniform(-7,7),R.uniform(4,7),*spots,1.1) for X,Y in((-150,0),(-130,34),(-112,56),(-96,-34),(-108,14),(112,-34),(126,18),(106,34),(140,-20),(158,-70),(176,-100),(150,-42),(-140,-28)))
    return o
def chenar(x,y,h,seed=3,lean=0,cols=("#5f9a5a","#8fb05a","#d9a23a","#c9702f")):
    """a plane tree with a pale spotted trunk and broad leaves"""
    r=random.Random(seed);br=[];lf=[]
    def go(x,y,a,l,w,d):
        x2,y2=x+math.cos(a)*l,y+math.sin(a)*l;br.append(rib([(x,y),((x+x2)/2+r.uniform(-.12,.12)*l,(y+y2)/2),(x2,y2)],[w,w*.84,w*.64],10))
        if d<3:
            for k in range(7):lf.append((x2+r.uniform(-34,34)*h/400,y2+r.uniform(-30,30)*h/400))
        if d:
            for s in(-1,1):go(x2,y2,a+s*r.uniform(.3,.62),l*r.uniform(.68,.82),w*.62,d-1)
    go(x,y,-math.pi/2+lean,h*.36,h*.045,4);w=h*.045;br.append(cr([(x-w*2,y+12),(x-w*1.05,y-w*.6),(x-w*.8,y-w*2.4),(x+w*.8,y-w*2.4),(x+w*1.1,y-w*.6),(x+w*2.2,y+10),(x+w*.5,y+3),(x-w*.3,y+13)],True));o=union(br,"#d9d2b8",1.2)
    for k in range(9):X,Y=x+r.uniform(-.03,.03)*h+math.sin(lean)*k*h*.035,y-k*h*.035-8;o+=C(X,Y,r.uniform(3,7),r.choice(["#a9b58f","#b99f7a"]),x_='opacity=".8"')
    for a,b in lf:
        z=r.uniform(9,14)*h/400;t=r.uniform(0,360);c=r.choice(cols[:2]*2+cols)
        o+=G(P("M0 10L-3 3L-12 5L-7 -2L-11 -9L-3 -7L0 -15L3 -7L11 -9L7 -2L12 5L3 3Z",c,INK,.8)+P("M0 9V-10M0 2L-8 -5M0 2L8 -5","none","#f3e2a0",.7,.8),f"translate({f(a)} {f(b)}) rotate({f(t)}) scale({z/11:.2f})")
    return o
def brook(pts,w=26):
    """silver water between stones and flowers"""
    q=sample(pts,40);o=P(rib(pts,[w]*len(pts),50),"#b9c6d3","#4b5f74",2)
    for k in(-.62,-.3,0,.3,.62):o+=P(cr([(a,b+k*w+2.6*math.sin(i*1.3+k*5)) for i,(a,b) in enumerate(q)]),"none","#6f87a0" if k else "#eef4f9",1.3)
    N=normals(q)
    for i in range(0,41,2):
        for s in(1,-1):
            a,b=q[i][0]+N[i][0]*s*(w+3),q[i][1]+N[i][1]*s*(w+3)
            o+=lump(a+R.uniform(-6,6),b+7,R.uniform(20,34),R.uniform(12,20),R.choice(ROCK)) if (i//2+(s>0))%4 else iris(a,b+3,R.uniform(.55,.75),R.choice(["#d8432f","#e58aa0","#3d62ad","#f0b43c"]))
    return o
NCORAL=[("#d3cdee","#8580c0","#45406f","#b59ac8"),("#bcd3ea","#6488b8","#2f4f80","#9aa4d8"),("#e3c9dc","#a377a4","#5f3f6b","#8f95cc"),("#bfdcd6","#62988f","#2f5f5c","#a9b8dc")]
def sb_iwan(x,w,top,floor):
    """a palace front: white painted walls inside a lapis arch, brick at the sides, a frieze and battlements above"""
    o=tiles(x,top,w,floor-top,"#1f6f78","#c4382f","#e9b98f",22)+rect(x,top,w,50,"#1f3a8a",GOLD,2.4)+vine(x+6,top+25,x+w-6,top+25,18,GOLD,70,"#e6c36a")+merlons(x,top,w,TE,28)
    a,b_=x+44,w-88;o+=rect(a,top+66,b_,floor-top-66,"#1f3a8a",GOLD,3)
    for X,q in((a+34,1),(a+b_-34,-1)):o+=vine(X,top+92,X+q*120,top+92,17,GOLD,60,"#f0d078")+vine(X,top+124,X+q*70,top+124,13,GOLD,60,"#f0d078",sw=1.5)+vine(X-q*12,top+110,X-q*12,top+250,13,GOLD,48,"#f0d078")
    d=archp(a+12,floor,b_-24,floor-top-84);t=lambda X,Y,q:P(f"M{X} {Y}q{q*10} -46 {q*4} -88","none","#4a78b8",2.6)+"".join(P(f"M{X+q*6} {Y-k}q{e*12} -13 {e*25} -8q{-e*10} 12 {-e*25} 8Z","#7fa6d6","#3b65a4",.9) for k,e in((20,1),(34,-1),(50,1),(66,-1)))+"".join(flower(X+q*u,Y-v,7,c,"#4a78b8") for u,v,c in((4,92,"#7fa6d6"),(28,34,"#b9cfe9"),(-20,50,"#b9cfe9"),(27,64,"#7fa6d6")))
    i=rect(x,top,w,floor-top,"#fbf6ea")
    for k in range(9):
        X=a+34+k*(b_-68)/8;i+=t(X,floor-130,1 if k%2 else -1)+t(X+24,floor-262,-1 if k%2 else 1)+(t(X,floor-392,1) if 1<k<7 else "")
    return o+P(d,GOLD,INK,2)+clip(archp(a+20,floor,b_-40,floor-top-96),i)+P(archp(a+20,floor,b_-40,floor-top-96),"none",RD,4)

# wide rocks and mounted people
VG=(("#f3c9cf","#d98f9c","#b9d3e6","#7f9fc4","#f3e6cb"),("#cfe0ea","#8fb3d6","#e8c6d8","#a884b4","#fbedc4"),("#f6e0b4","#dfae62","#e7a58c","#b8685f","#d8e6d2"),("#dbe9d5","#93bd9d","#f0d9a4","#cf9a6a","#dfeaf3"),("#dccbe6","#a488c2","#f3cdbd","#cf8a86","#d3e4ee"))
def vg_crag(x,y,w,h,c,lean=0,face_=0):
    """one rock as the old masters painted them: layers of colour one inside the other; face_ hides a sleeping face in it"""
    n=17;ph=R.uniform(0,6);k=R.uniform(2.4,3.6);pt=[]
    for i in range(n):
        t=math.pi*(1-i/(n-1));q=.86+.15*math.sin(t*k*2+ph)+R.uniform(-.04,.04);pt.append((x+math.cos(t)*w*.5*q+lean*math.sin(t)*h*.6,y-math.sin(t)**.75*h*q))
    o="";cx,cy=x-lean*w*.25,y+h*.16;dk=mix(c[1],INK,.45)
    def lay(s,g=0):return cr([(cx+(a-cx)*(s+g*math.sin(i*1.9+ph)),cy+(b-cy)*(s+g*math.cos(i*1.4+ph))) for i,(a,b) in enumerate(pt)]+[(x+w*.4*s,y+h*.25),(x-w*.4*s,y+h*.25)],True)
    o=P(lay(1),lg(c[0],c[1]),INK,1.4)+P(lay(.76,.035),lg(c[2],c[3]),dk,1)+P(lay(.46,.05),lg(c[4],c[0]),dk,1)
    for s_ in(.94,.88,.82,.69,.62,.55,.38,.3):o+=P(cr([(cx+(a-cx)*s_,cy+(b-cy)*s_) for a,b in pt]),"none",dk,.7,.5)
    o+=P(cr([(cx+(a-cx)*.95,cy+(b-cy)*.95) for a,b in pt[4:11]]),"none","#fff",2,.55)
    if face_:
        z=w/78;o+=G(P("M-13 -4q6 5 12 0M6 -4q5 4 10 -1M3 -4q7 11 -1 14M-7 18q7 -4 13 0M-15 -11q7 -5 14 -1M5 -12q6 -4 11 0","none",mix(c[3],INK,.7),1.7),f"translate({f(cx)} {f(y-h*.36)}) scale({f(z)})")
    return o
def vg_ridge(q,size=74,rows=2,pals=VG,lean=.25,faces=()):
    """rocks along the edge of a hill; paint them before the hill, which hides their feet"""
    o="";i=0
    for r in range(rows):
        L=sample(q,max(3,int((q[-1][0]-q[0][0])/(size*.5))));L=[(R.random(),i_,a,b) for i_,(a,b) in enumerate(L)];L.sort()
        for _,k,a,b in L:
            z=size*R.uniform(.8,1.3);o+=vg_crag(a+R.uniform(-8,8),b+14-(rows-1-r)*size*.42,z,z*R.uniform(.75,1.15),pals[(k//2+r*2)%len(pals)],R.uniform(-.1,lean*2),1 if r==rows-1 and k in faces else 0)
    return o
def vg_hill(q,c1,c2,step=84,s=.9,avoid=lambda x,y:False,to=1420):
    """a smooth hill in one tone with loose flowers and grass"""
    d=cr([(q[0][0]-60,to)]+[(q[0][0]-60,q[0][1])]+list(q)+[(q[-1][0]+60,q[-1][1]),(q[-1][0]+60,to)],True);y0=min(b for _,b in q);g=""
    for k in range(int((to-y0)*1.0)):
        a,b=R.uniform(96,904),R.uniform(y0,1304);g+=P(f"M{f(a-3)} {f(b)}l1.5 -5M{f(a)} {f(b)}v-6M{f(a+3)} {f(b)}l-1 -5","none",mix(c2,"#24502f",.45),.9,.7)
    return P(d,lg(c1,c2),INK,1.6)+clip(d,g+field(110,y0+40,900,1310,step,s,avoid))
def vg_folds(robe,seated):
    """the folds of a long robe"""
    k=mix(robe,INK,.55)
    if seated:L=[[(-12,-46),(-34,-34),(-52,-8)],[(-4,-44),(-20,-24),(-30,-2)],[(10,-46),(34,-36),(56,-10)],[(8,-40),(24,-22),(32,-2)],[(2,-38),(4,-20),(0,2)],[(-20,-128),(-16,-108),(-22,-78)],[(20,-128),(14,-108),(20,-78)]]
    else:L=[[(-20,-90),(-24,-50),(-34,-2)],[(-12,-92),(-12,-50),(-22,2)],[(14,-92),(18,-50),(28,2)],[(22,-90),(28,-50),(40,-2)],[(2,-62),(0,-30),(-4,4)],[(-24,-172),(-18,-140),(-24,-112)],[(24,-172),(16,-140),(24,-112)]]
    return "".join(P(rib([(a,b) for a,b in l],[.4,2.2,.5],8),k,"none",0,.55) for l in L)
def vg_p(x,y,robe,coat=None,hat="turban",s=1.0,f=1,beard=None,hands=((44,-120),(-30,-96)),seated=False,fem=False,hc="#c4382f",skin="#f6d9bd",motif=GOLD,sash="#1f6f78",hair="#241914",step=16,bend=(1,-1),lean=0):
    """p() of more.py with folds in the robe; lean bows the upper body forward (degrees)"""
    top=-142 if seated else -190;dy=top+190;H=[(a,b+(dy if b<-60 else 0)) for a,b in hands] if seated else hands;c=coat or robe
    bd=body(robe,coat,seated,WH if fem else motif,skin,sash,14 if fem else step)+vg_folds(c,seated);sh="" if seated else shoe(-14)+shoe(18)
    far=arm(-24,top+26,*H[1],c,16,skin,bend[1]);up=bust(top,hat,beard,fem,skin,hc,1.12,hair);near=arm(24,top+26,*H[0],c,16,skin,bend[0])
    if not lean:return at(sh+far+bd+up+near,x,y,s,f)
    w=top+94;i=uid("c");j=uid("c");defs.append(f'<clipPath id="{i}"><path d="M-200 {w}H200V60H-200Z"/></clipPath><clipPath id="{j}"><path d="M-200 -400H200V{w+12}H-200Z"/></clipPath>')
    return at(sh+f'<g clip-path="url(#{i})">{bd}</g>'+G(far+f'<g clip-path="url(#{j})">{bd}</g>'+up+near,f"rotate({lean} 0 {w})"),x,y,s,f)
def vg_stand(col,cl,mane,rider_="",hoof_=GOLD,saddle=True):
    """a horse standing on four legs, in its own units; rider_ is what mounted() draws on top of horse()"""
    leg=lambda a,b,c_:rib([(a,40),(a+b,120),(a+c_,170),(a+c_,216)],[30,16,10,9]);hf=lambda a:P(f"M{a-10} 212L{a+10} 212L{a+16} 232L{a-13} 232Z",hoof_,INK,1.2)
    o=feather([(-160,-22),(-206,10),(-214,90),(-196,170)],[10,22,20,2],mane,mane,8,"#6b5f78")+union([leg(104,6,0),leg(-98,-8,0)],mix(col,"#8a86a0",.2),1.5)+hf(104)+hf(-98)+union([leg(140,8,6),leg(-136,-10,-4)],col,1.5)+hf(146)+hf(-140)
    return o+horse(0,0,1,col,1,cl,mane,False)[0]+rider_
def vg_on(robe,trous,hat,**k):return mounted(robe,trous,hat=hat,**k)[len(horse(0,0,1,"#2b2630",1,"#c4382f",k.get("mane","#0f0c14"))[0]):]
def vg_plane(x,y,h,cs=("#4f8a5a","#7fb07a","#e6bf73","#d9762b"),lean=.12,seed=5):
    """a plane tree with a crooked trunk and hand-shaped leaves"""
    r=random.Random(seed);br=[];lv=[]
    def go(x,y,a,l,w,d):
        x2,y2=x+math.cos(a)*l,y+math.sin(a)*l;br.append(rib([(x,y),((x+x2)/2+r.uniform(-.2,.2)*l,(y+y2)/2),(x2,y2)],[w,w*.8,w*.62],10))
        if d<3:lv.extend((x+(x2-x)*t+r.uniform(-20,20),y+(y2-y)*t+r.uniform(-20,20)) for t in (.3,.6,.9,1,1.1,1.2))
        if d:
            for s in(-1,1):go(x2,y2,a+s*r.uniform(.3,.7),l*r.uniform(.64,.84),w*.62,d-1)
    go(x,y,-math.pi/2+lean,h*.36,h*.045,4);o=union(br,"#b08a6a",1.3)
    for a,b in lv:
        t=r.uniform(0,360);z=h/330*r.uniform(.8,1.2);o+=G(P("M0 9L-3 2L-13 3L-7 -3L-10 -12L-3 -8L0 -17L3 -8L10 -12L7 -3L13 3L3 2Z",r.choice(cs),"#24502f",.9)+P("M0 6V-10","none","#24502f",.6),f"translate({f(a)} {f(b)}) rotate({f(t)}) scale({f(z)})")
    return o

# seated and riding people
def jz_man(robe,trous,legs,hands,lean=0,mail=None,hat="none",beard=None,hair="#241914",skin="#f6d9bd",bend=(1,-1),tilt=0,motif=GOLD,sash=TE,step=19,hc=RD,open_=False,extra=""):
    """a man in a short coat, boots and trousers, about 340 tall, feet near y=130; legs: (knee,foot,turn of the boot) twice, back leg first;
    lean bends him at the hip, hands are where they shall be. Returns (body, front arm)"""
    t=math.radians(lean);q=lambda a,c:(a*math.cos(t)-(c+60)*math.sin(t),a*math.sin(t)+(c+60)*math.cos(t)-60)
    o=""
    for X,(k,ft,r) in zip((-22,22),legs):
        o+=P(rib([(X,-54),k,ft],[34,27,15]),trous,INK,1.6)+"".join(P(f"M{f(k[0]-12)} {k[1]+j}q12 7 23 -3","none","#1b1020",1.6,.4) for j in(-14,2,16))
        o+=G(P(cr([(-18,-30),(16,-30),(17,6),(46,16),(56,26),(40,34),(-16,32)],True),"#7a3b22",INK,1.5)+P("M-18 -30H16V-20H-18Z",GOLD,INK,1),f"translate({f(ft[0])} {f(ft[1])}) rotate({r})")
    u=cloth(cr([(-50,-214),(-20,-224),(20,-224),(50,-212),(54,-150),(44,-88),(84,4),(34,16),(-26,18),(-82,2),(-42,-88),(-54,-150)],True),robe,motif,step)
    u+="".join(P(cr(l),"none","#1b1020",2.6,.42)+P(cr([(a+4,b) for a,b in l]),"none","#fff",1.8,.36) for l in([(-32,-78),(-44,-40),(-60,2)],[(-14,-76),(-18,-38),(-26,12)],[(6,-76),(10,-36),(4,14)],[(24,-78),(36,-40),(50,10)]))
    if mail:u+=cloth(cr([(-50,-214),(-20,-224),(20,-224),(50,-212),(55,-150),(46,-90),(0,-84),(-44,-90),(-55,-150)],True),mail,"#f3efe2",11,1.5,"mail")+P(cr([(-44,-216),(0,-208),(44,-214),(38,-196),(0,-188),(-38,-198)],True),GOLD,INK,1.3)+C(0,-150,15,GOLD,INK,1.5)+flower(0,-150,10,RD)
    else:
        u+=P(cr([(-16,-222),(-6,-160),(4,-96)]),"none",GOLD,4)+"".join(P(cr(l),"none","#1b1020",2,.4) for l in([(-40,-150),(-26,-136),(-12,-134)],[(42,-150),(30,-132),(16,-128)],[(-30,-112),(-16,-104),(0,-104)]))
        if open_:u+=P(cr([(-22,-222),(22,-222),(2,-164)],True),skin,INK,1.3)
    u+=P("M-46 -100C-16 -90 20 -90 48 -100L50 -80C20 -70 -16 -70 -46 -82Z",sash,INK,1.4)+C(2,-85,8,GOLD,INK,1.2)+P(rib([(6,-78),(16,-46),(8,-12)],[7,9,3],10),sash,INK,1.2)
    u+=P(rib([(0,-216),(3,-238)],[13,12],4),skin,INK,1.2)+G(face(6,-256,1.45,skin=skin,beard=beard,hair=hair)+jz_hat(hat,hair,hc),f"rotate({tilt} 4 -232)")+extra
    a=lambda sh,h,b:arm(*q(*sh),*h,robe,22,skin,b)
    return a((-36,-190),hands[1],bend[1])+o+G(u,f"rotate({lean} 0 -60)"),a((36,-190),hands[0],bend[0])
def jz_hat(hat,hair,hc):
    hr=P(cr([(-24,-262),(-31,-250),(-29,-286),(-14,-304),(10,-307),(33,-292),(37,-266),(28,-281),(8,-288),(-12,-281),(-20,-268)],True),hair,INK,1.1)+"".join(P(f"M{f(4+j*2)} -306Q{f(4+j*12)} -302 {f(4+j*13)} {-286+abs(j)*4}","none","#8a7a80",1.1,.7) for j in(-2,-1,0,1,2))+P(rib([(-26,-272),(-36,-250),(-28,-232)],[7,6,2],8),hair,INK,1)
    if hat=="helmet":return helmet(6,-274,1.42)
    if hat=="cap":return P(cr([(-24,-272),(-18,-300),(8,-314),(30,-298),(34,-272),(6,-280)],True),hc,INK,1.3)+P(cr([(-27,-270),(6,-278),(38,-270),(37,-281),(6,-290),(-27,-281)],True),"#5a3620",INK,1.1)
    if hat=="cloth":return P(cr([(-25,-268),(-24,-296),(4,-310),(32,-296),(35,-268),(6,-278)],True),hc,INK,1.2)+P(cr([(-26,-276),(6,-286),(35,-277)]),"none","#9c8a78",2.4)+P(rib([(-24,-274),(-42,-264),(-48,-244)],[6,7,2],8),hc,INK,1.1)
    return hr+(P(cr([(-25,-276),(6,-290),(34,-277)]),"none",GOLD,5) if hat=="band" else "")
def jz_at(o,x,y,s,f=1,rot=0):return at(o[0]+o[1],x,y,s,f,rot) if isinstance(o,tuple) else at(o,x,y,s,f,rot)
def jz_ride(robe,trous,hat,beard=None,front=(108,-104),back=None,motif=GOLD,skin="#f6d9bd",hc=RD,hair="#241914",tilt=0):
    """a rider without his horse, in the horse's units"""
    r=arm(-30,-172,*back,robe,17,skin,-1) if back else ""
    r+=rider(robe,trous,motif=motif)+"".join(P(cr(l),"none","#1b1020",2.2,.4)+P(cr([(a+4,b) for a,b in l]),"none","#fff",1.6,.34) for l in([(-26,-72),(-30,-34),(-24,4)],[(-6,-72),(-2,-30),(6,14)],[(20,-74),(32,-40),(48,-4)],[(-30,-130),(-16,-120),(-4,-120)]))
    return r+P(rib([(2,-196),(3,-216)],[10,9],4),skin,INK,1.1)+G(bust(-200,hat,beard,False,skin,hc,1.22,hair),f"rotate({tilt} 2 -214)")+arm(32,-172,*front,robe,17,skin,1)
def jz_bare(o):
    """the same horse without saddle and bridle (steed or horse)"""
    k=P(cr([(282,-104),(262,-138),(232,-186)]),"none",GOLD,4);return o.split(k)[0]
def jz_plain(top,c1,c2,step=46,big=10,avoid=lambda x,y:False,g=("#7f9a6a","#5f7f55"),sw=26):
    """the wide plain with its high horizon"""
    return P(cr([(20,top+sw),(200,top-6),(420,top+sw*.7),(640,top-4),(830,top+sw*.6),(990,top),(990,1420),(10,1420)],True),lg(c1,c2),INK,1.6)+grass(100,top+sw+30,920,1304,*g,step,big,avoid)
def jz_thorn(x,y,s=1,c="#a8895a"):
    """a dry bush of the desert"""
    r=random.Random(int(x*7+y));o=""
    for a in range(-80,81,20):
        t=math.radians(a-90+r.uniform(-6,6));l=r.uniform(36,54);e=(math.cos(t)*l,math.sin(t)*l);o+=P(f"M0 0Q{f(e[0]*.3)} {f(e[1]*.7)} {f(e[0])} {f(e[1])}","none",INK,3)+P(f"M0 0Q{f(e[0]*.3)} {f(e[1]*.7)} {f(e[0])} {f(e[1])}","none",c,1.8)
        for k in(.5,.7,.88):o+=P(f"M{f(e[0]*k)} {f(e[1]*k)}l{f(8*math.cos(t-.9))} {f(8*math.sin(t-.9))}M{f(e[0]*k)} {f(e[1]*k)}l{f(8*math.cos(t+.9))} {f(8*math.sin(t+.9))}","none",c,1.6)
    return at(o,x,y,s)

# riders and armies
def kr_mail(d,c="#a9b4c6",k="#5a667c"):return P(d,c,INK,1.6)+clip(d,"".join(P("".join(f"M{x+(r%2)*6} {y}q6 9 12 0" for x in range(-72,84,12)),"none",k,1.5) for r,y in enumerate(range(-210,40,8))))+P(d,"none",INK,1.6)
KR_T=[(-46,-190),(0,-202),(44,-186),(48,-130),(40,-78),(-32,-78),(-46,-130)]
KR_S=[(-20,-100),(28,-96),(44,-40),(62,10),(20,30),(-36,6),(-44,-40)]
def kr_line(q,w=2.4):return P(cr(q),"none","#1b1020",w,.42)+P(cr([(a+3.4,b) for a,b in q]),"none","#fff",1.8,.36)
def kr_quiver(x,y,r=24,c=NV):return G("".join(P(f"M{a} -40L{a*1.5} -84","none","#7a4a2a",2.6)+P(f"M{a*1.5-5} -78L{a*1.5} -96L{a*1.5+5} -78Z",k,INK,1) for a,k in((-10,WH),(-3,RD),(4,WH),(11,YE)))+cloth("M-17 -46H17L13 46Q0 56 -13 46Z",c,GOLD,14)+P("M-18 -46H18V-34H-18Z",GOLD,INK,1.3),f"translate({x} {y}) rotate({r})")
def kr_roman(x,y,s=1):
    """a Roman helmet with a red crest"""
    o=P(cr([(-28,2),(-40,-24),(-26,-54),(4,-66),(32,-54),(40,-34),(30,-36),(6,-44),(-16,-34),(-22,-14)],True),RD,INK,1.6)+"".join(P(f"M{math.cos(a)*27+2:.1f} {-14+math.sin(a)*27:.1f}L{math.cos(a)*42+2:.1f} {-16+math.sin(a)*46:.1f}","none","#7d1f14",1.4) for a in [math.pi*(1.0+k*.083) for k in range(11)])
    o+=P("M-22 4C-28 -22 -14 -40 4 -40C22 -40 30 -20 24 0Q2 -10 -22 4Z",lg("#f3e3a0","#c98f28",x2=.6),INK,1.6)+P("M-24 5Q2 -10 26 0L36 6Q4 -2 -24 13Z",GOLD,INK,1.4)+P(cr([(-22,6),(-10,4),(-9,22),(-4,36),(-14,34),(-21,20)],True),GOLD,INK,1.3)+C(2,-18,5,RD,INK,1)
    return G(o,f"translate({x} {y}) scale({s})")
def kr_head(hat,beard,tilt=0,hc=RD,skin="#f6d9bd",hair="#241914",brow=0,turn=1):
    h=bust(-200,hat if hat in("turban","crown","diadem","helmet","cap") else None,beard,False,skin,hc,1.22,hair)
    if hat=="roman":h+=kr_roman(4,-251,1.2)
    if hat=="crownhelm":h+=helmet(5,-250,1.2)+crown(5,-250,1.18)
    if brow:h+=P("M-6 -243L8 -236","none",hair,3)+P("M13 -236L23 -243","none",hair,3)
    return G(h,f"translate(4 -210) rotate({tilt}) scale({turn} 1) translate(-4 210)")
def kr_top(robe,hat,beard,front,back,motif=GOLD,mail=False,sash=TE,skin="#f6d9bd",bend=(1,-1),part=2,over="",**h):
    """body above the belt with head and arms"""
    t=cr(KR_T,True);o=arm2(-30,-172,*back,robe,skin,bend[1]) if back else ""
    o+=kr_mail(t) if mail else cloth(t,robe,motif,20)
    if not mail:o+=kr_line([(-26,-172),(-18,-140),(-28,-108)])+kr_line([(24,-170),(18,-136),(26,-100)])+kr_line([(-6,-120),(-8,-100),(-14,-88)],1.8)
    o+=over+P("M-36 -92C-10 -82 20 -82 42 -90L41 -76C20 -67 -10 -67 -34 -78Z",sash,INK,1.3)+C(4,-78,7,GOLD,INK,1)
    o+=P(rib([(2,-196),(3,-216)],[10,9],4),skin,INK,1.1)+P(cr([(-22,-196),(0,-190),(24,-194),(12,-180),(0,-168),(-12,-182)],True),GOLD,INK,1.1)+kr_head(hat,beard,skin=skin,**h)
    return o+(arm2(32,-172,*front,robe,skin,bend[0]) if front and part==2 else "")
def kr_ride(robe,trous,col,cl,hat="helmet",beard=None,front=(108,-104),back=None,mane="#0f0c14",run=False,spots=None,patches=None,dap=None,quiver=None,motif=GOLD,mail=False,behind="",**k):
    """a rider; the feet of the standing horse are at y=206"""
    o=horse(0,0,1,col,1,cl,mane)[0] if run else steed(col,cl,mane)
    body_=cr([(-168,-20),(-120,-62),(-30,-52),(70,-62),(150,-46),(182,10),(150,66),(60,72),(-40,62),(-120,80),(-172,38)],True)
    if dap:o+="".join(C(X,Y,r_,"none",dap,1.6) for X,Y,r_ in((-150,-8,6),(-134,18,7),(-150,40,6),(-114,44,7),(-100,-36,6),(-92,14,6),(112,-36,6),(124,-4,7),(108,28,6),(136,30,7),(158,8,6),(146,-52,6),(170,-66,5),(182,-96,5),(154,-24,5)))
    if patches:
        c=patches;o+=clip(body_,"".join(P(cr([(X-a,Y),(X-a*.2,Y-e),(X+a,Y-e*.5),(X+a*.6,Y+e*.8),(X-a*.4,Y+e)],True),c,"none",0) for X,Y,a,e in((-140,-26,34,26),(-116,42,26,24),(118,36,30,26),(134,-34,26,22),(-90,-50,20,12))))+P(cr([(176,-62),(190,-92),(200,-84),(196,-60),(180,-44)],True),c,"none",0)+P(cr([(256,-172),(272,-158),(284,-138),(272,-140),(262,-150)],True),c,"none",0)
        o+=P(body_,"none",INK,1.2,.35)
    o+=P(rib([(178,-34),(184,0),(178,40)],[3,13,0],12),"#fffdf6" if mane!="#fff" else RD,INK,1.4)+P(cr([(168,-42),(188,-42),(187,-22),(170,-22)],True),GOLD,INK,1.3)
    b=behind
    sk=cr(KR_S,True);b+=(cloth(sk,robe,motif,20) if not mail else kr_mail(sk))+kr_line([(-6,-74),(-16,-40),(-24,0)])+kr_line([(12,-74),(6,-30),(4,14)])
    b+=P(rib([(6,-52),(52,-18),(66,34),(62,84)],[34,28,19,13]),trous,INK,1.5)+kr_line([(24,-34),(50,-4),(58,34)],2)+P(cr([(48,78),(76,78),(80,100),(108,110),(104,120),(54,116)],True),"#7a3b22",INK,1.5)
    b+=kr_top(robe,hat,beard,front,back,motif,mail,**k)
    if quiver:b+=kr_quiver(-34,-30,-24,quiver)
    return o+b
def kr_foot(robe,trous,hat,beard,front,back,near=((14,-60),(62,-40),(54,30)),far=((-10,-60),(-22,-4),(-58,60)),boots=(0,30),motif=GOLD,mail=False,part=2,**k):
    """a man on foot in a short coat: near and far give hip, knee and ankle"""
    boot=lambda q,r:G(P(cr([(-15,-34),(13,-34),(15,-4),(42,8),(41,19),(-14,19)],True),"#7a3b22",INK,1.6)+P("M-15 -26Q0 -20 14 -26","none",GOLD,3),f"translate({q[0]} {q[1]}) rotate({r})")
    o=P(rib(far,[26,21,13]),mix(trous,INK,.18),INK,1.6)+boot(far[-1],boots[1])+P(rib(near,[29,24,14]),trous,INK,1.6)+kr_line([(a+4,b-4) for a,b in near],2)+boot(near[-1],boots[0])
    d=cr([(-32,-90),(38,-90),(56,-44),(64,-10),(28,0),(0,-8),(-34,2),(-62,-8),(-48,-46)],True)
    o+=cloth(d,robe,motif,20)+"".join(kr_line(q) for q in([(-20,-76),(-34,-42),(-44,-8)],[(-2,-76),(-6,-40),(-12,-8)],[(18,-76),(26,-42),(28,-4)]))
    return o+kr_top(robe,hat,beard,front,back,motif,mail,part=part,**k)
def kr_sheet(q,cs,to=1420):
    """the smooth plain below a line of hills"""
    s=sample(q,40);return P("M"+"L".join(f"{f(a)} {f(b)}" for a,b in [(s[0][0],to)]+s+[(s[-1][0],to)])+"Z",lg(*cs),INK,1.6)
def kr_horn(x,y,r,l=250,s=1):
    """a long war horn, blown from its narrow end at x y"""
    return G(P(f"M0 -4L{l-50} -8Q{l-14} -10 {l} -34Q{l+10} 0 {l} 34Q{l-14} 10 {l-50} 8L0 4Z",lg("#f6dc8b","#c98f28"),INK,1.6)+"".join(rect(k,-10,7,20,RD,INK,1) for k in range(30,l-60,56))+C(-2,0,6,GOLD,INK,1.2)+P(cr([(l+1,-30),(l+7,0),(l+1,30)]),"none","#7d5312",2),f"translate({x} {y}) rotate({r}) scale({s})")
def kr_dust(x,y,s=1,f=1,c="#ecd2a0",k="#a97b45"):return G(cloud(0,0,1,1,c,k).replace("#27406f","#7a5630"),f"translate({x} {y}) scale({s*f} {s})")
def kr_crossflag(x,y,h,c,f=1):return banner(x,y,h,c,f,84)+G(P("M-5 -20H5V-6H18V4H5V26H-5V4H-18V-6H-5Z",WH,INK,1.2),f"translate({x+f*50} {y-h+34}) scale(.9)")
def kr_mace(x,y,r,s=1):return G(P("M-7 70V-110H7V70Z","#c98f28",INK,2)+"".join(P(f"M0 -190L{a} -150L0 -106Z",lg("#f6dc8b","#c98f28"),INK,1.6) for a in(-42,42,-22,22))+P("M0 -192V-106","none","#7d5312",2)+C(0,-196,7,GOLD,INK,1.4),f"translate({x} {y}) rotate({r}) scale({s})")
def kr_rope(q,w=6):return P(cr(q),"none",INK,w+3.4)+P(cr(q),"none","#e6bf73",w)+"".join(P(f"M{f(a-2.4)} {f(c-2)}l5 4","none","#7a4a2a",1.4) for a,c in sample(q,int(sum(math.dist(q[i],q[i+1]) for i in range(len(q)-1))/11))[1:-1])

def kq_throne(x,y,s=1):
    """a golden throne with a lapis back, on a platform with little legs"""
    g=lg("#f3d675","#d9a93a","#b98222",x2=.3);o=P("M-112 -30V-214C-112 -262 -60 -262 -44 -300C-30 -330 -12 -330 0 -356C12 -330 30 -330 44 -300C60 -262 112 -262 112 -214V-30Z",g,INK,2)
    o+=P("M-92 -40V-206C-92 -240 -52 -244 -34 -278C-22 -300 -8 -302 0 -320C8 -302 22 -300 34 -278C52 -244 92 -240 92 -206V-40Z","#1f3a8a",INK,1.6)+vine(-72,-60,-72,-206,17,GOLD,56,"#e6c36a")+vine(72,-60,72,-206,17,GOLD,56,"#e6c36a")+shamseh(0,-262,18,12)
    for X in(-112,112):o+=C(X,-226,10,g,INK,1.5)+P(f"M{X-6} -236L{X} -262L{X+6} -236Z",g,INK,1.3)
    o+=P("M-150 -44H150L166 4H-166Z",g,INK,2)+P("M-142 -36H142L150 -4H-150Z","#7c1f2c",INK,1.3)+vine(-138,-20,138,-20,13,"#f0d078",46,"#f0d078")
    for X in(-150,-76,0,76,150):o+=P(f"M{X-7} 4h14l4 26h-22Z",g,INK,1.4)
    for X,q in((-150,1),(150,-1)):o+=P(f"M{X} -44V-92C{X} -108 {X+q*24} -108 {X+q*40} -96V-44Z",g,INK,1.6)+flower(X+q*20,-70,9,RD)
    return at(o,x,y,s)
def kq_awning(x,y,w,h,c=RD,c2="#1f6f78"):
    """a canopy on two poles, with a fringe"""
    d=f"M{x-w/2+24} {y}H{x+w/2-24}L{x+w/2} {y+h}H{x-w/2}Z";o="".join(rect(X-4,y+10,8,480,"#c98f28",INK,1.4)+C(X,y+2,9,GOLD,INK,1.4) for X in(x-w/2+20,x+w/2-20))
    o+=P(d,c2,INK,2)+cloth(f"M{x-w/2+38} {y+10}H{x+w/2-38}L{x+w/2-20} {y+h-12}H{x-w/2+20}Z",c,GOLD,22)+shamseh(x,y+h/2,h*.26,14)
    for X in(-1,1):o+=vine(x+X*46,y+h/2,x+X*(w/2-44),y+h/2,h*.2,"#f0d078",50,"#f0d078")
    n=int(w/22)
    return o+"".join(P(f"M{f(x-w/2+i*w/n)} {y+h}h{f(w/n)}q0 24 {f(-w/n/2)} 26q{f(-w/n/2)} -2 {f(-w/n/2)} -26Z",(YE,c,BL)[i%3],INK,1.2) for i in range(n))
def kq_letter(x,y,s=1,rot=0):
    """the letter, painted in many colours"""
    o=P("M-46 -78H46V78H-46Z","#1f3a8a",INK,2)+rect(-40,-72,80,144,"none",GOLD,2.4)+rect(-33,-65,66,130,"#fff6de",INK,1)+vine(-27,-46,27,-46,13,"#2f7a56",27,"#2f7a56")
    for k,c in enumerate((RD,BL,"#d9762b",GR,PU,PR)):o+=rect(-27,-26+k*11,54-(k%2)*8,6,c)
    o+=shamseh(0,50,9,10)
    for Y in(-84,84):o+=rect(-54,Y-7,108,14,GOLD,INK,1.6)+C(-56,Y,8,RD,INK,1.3)+C(56,Y,8,RD,INK,1.3)
    return G(o,f"translate({x} {y}) rotate({rot}) scale({s})")
def kq_mace(x,y,rot,s=1):
    """the ox-headed mace"""
    o=P("M-6 60V-104H6V60Z","#7a4a2a",INK,1.6)+"".join(rect(-7,k,14,8,GOLD,INK,1) for k in(40,10,-60,-96))
    o+=P(cr([(-22,-108),(-32,-140),(-24,-168),(0,-176),(24,-168),(32,-140),(22,-108),(0,-98)],True),"#8f9bab",INK,2)+P(cr([(-14,-112),(0,-120),(14,-112),(10,-98),(-10,-98)],True),"#c3cbd6",INK,1.3)
    for X in(-1,1):o+=P(rib([(X*20,-164),(X*48,-174),(X*46,-204)],[9,8,0],12),GOLD,INK,1.4)+C(X*13,-144,4.6,"#fff",INK,1)+C(X*13,-144,2,"#111")+C(X*5,-106,1.8,"#111")+P(rib([(X*27,-154),(X*42,-150)],[6,2],5),"#8f9bab",INK,1.2)
    return G(o,f"translate({x} {y}) rotate({rot}) scale({s})")
@scene("kay-qobad","#1a3277")
def _():
    b=goldsky(W0,620)+cloud(270,170,.95)+cloud(700,150,.8,-1)
    hill=[(60,420),(200,376),(360,404),(520,350),(680,392),(820,340),(950,372)]
    b+="".join(banner(x,440,h,c,q,78) for x,h,c,q in((170,270,RD,1),(842,280,PU,-1),(660,230,BL,1)))
    b+=peek((285,352,430,610,740,870),310,.56,1)
    b+=P(cr([(40,430),(200,392),(360,420),(520,366),(680,408),(820,356),(980,388),(990,1420),(10,1420)],True),lg("#e9dcea","#d3dfe6","#c5dcc0"),INK,1.6)
    b+=grass(100,470,920,1300,"#8f9f86","#6f8a6c",42,14,lambda x,y:y>880 and 150<x<850 or x>740 and 780<y<960)
    b+=crest(hill,84,2)+chenar(166,820,440,5,.08)+blossom(842,800,330,seed=21,lean=-.1)
    b+=kq_awning(520,440,440,96)+flower_rug(900,300,"#7c1f2c","#1f3a8a",112,776)+G(shamseh(0,0,84,16),'translate(560 1112) scale(1 .62)')+kq_throne(530,930,1.12)
    b+=fig(530,884,OR,TE,"crown",1.3,-1,"#241914",((66,-112),(26,-78)),True,collar=True,motif="#f0d078",sash=RD)
    b+=kq_letter(432,744,.92,-7)+at(arm2(24,-116,66,-64,TE,"#f6d9bd",1),530,884,1.3,-1)
    b+=rect(130,962,150,26,GOLD,INK,1.6)+fig(204,960,WH,GR,"diadem",1.16,1,"#fffdf6",((40,-104),(-46,-66)),True,hair="#f7f3ea")
    b+=fig(318,1244,PU,YE,"turban",1.4,1,"#4a3626",((74,-94),(58,-72)),True,tilt=-9,hc=BL)
    b+=box(446,1226,120,62)+"".join(C(400+k*13,1196-(k%3)*6,7,(RD,"#fbf6ea",TE,GOLD)[k%4],INK,1) for k in range(8))+P(rib([(392,1186),(406,1180),(420,1184)],[8,9,4],8),"#f6d9bd",INK,1.4)
    b+=""
    x,y,s=716,1236,1.42;b+=kq_mace(x+64,y-186,12,1.12)
    b+=rostam(x,y,s,-1,(-44,-150),(-52,-100),beard=None)+at(folds(-190,False)+P("M-9 -238L4 -231","none","#241914",3)+P("M9 -231L18 -238","none","#241914",3)+P("M4 -210q4 -3 8 0","none","#7d1f14",2),x,y,s,-1)
    b+=fruit(560,1108,1.2)+ewer(640,1120,1.05)
    return b+brook([(970,1300),(760,1290),(520,1304),(300,1290),(40,1300)],16)

def sb_throne(x,y,w=360):
    """a wide golden seat for two under a small dome"""
    g=lg("#f3d675","#d9a93a","#b98222",x2=.3);h=w/2;o="".join(rect(X-6,-330,12,330,g,INK,1.6) for X in(-h+10,h-10))+P(f"M{-h-14} -322C{-h+20} -372 -70 -372 -40 -412C-24 -432 -10 -436 0 -462C10 -436 24 -432 40 -412C70 -372 {h-20} -372 {h+14} -322Z","#1f3a8a",GOLD,3.4)+vine(-h+30,-340,h-30,-340,15,GOLD,60,"#f0d078")+shamseh(0,-392,17,12)+rect(-h-18,-326,2*h+36,18,g,INK,1.6)+C(0,-466,9,g,INK,1.4)
    o+=P(f"M{-h+16} -40V-170C{-h+16} -226 -60 -226 0 -262C60 -226 {h-16} -226 {h-16} -170V-40Z","#7c1f2c",GOLD,4)+vine(-h+40,-170,h-40,-170,20,GOLD,70,"#e6c36a")
    o+=P(f"M{-h-26} -44H{h+26}L{h+40} 8H{-h-40}Z",g,INK,2)+P(f"M{-h-16} -36H{h+16}L{h+24} 0H{-h-24}Z","#1f6f78",INK,1.3)+vine(-h-10,-18,h+10,-18,14,"#f0d078",50,"#f0d078")
    for X in(-h-26,-h/2,0,h/2,h+26):o+=P(f"M{X-8} 8h16l4 24h-24Z",g,INK,1.4)
    return at(o,x,y)
def sb_pave(x,y,w,h):
    """a courtyard of six-sided turquoise tiles"""
    o=rect(x,y,w,h,"#6fb3ae");r=0;Y=y
    while Y<y+h+30:
        X=x+(27 if r%2 else 0)
        while X<x+w+40:
            o+=P("M"+"L".join(f"{f(X+16*math.sin(k*math.pi/3))} {f(Y+16*math.cos(k*math.pi/3))}" for k in range(6))+"Z",("#8fcac2","#7dbdb8","#a5d6cb")[(r+int(X/54))%3],"#3f7f80",1)+C(X,Y,3,"#f6dc8b")+P(f"M{X+27} {Y-9}l5 9l-5 9l-5 -9Z","#1f3a8a","#e9f3ee",.8);X+=54
        Y+=31;r+=1
    return o
@scene("siavash-birth","#1f5a6a")
def _():
    b=nightsky(620)+moon(778,180)+cloud(780,286,.5,1,"#cfd9ee","#5d7dc0")
    b+=P(cr([(560,470),(700,430),(820,470),(980,420),(990,960),(560,960)],True),lg("#6f8f9f","#5f8f7a"),INK,1.6)+grass(650,530,920,900,"#3f6a5a","#a9c9a0",38,3)+crest([(600,470),(720,432),(830,470),(960,424)],70,3,NCORAL)
    b+=cypress(720,900,330)+blossom(800,905,330,seed=14,lean=.02)
    b+="".join(rect(660+k*28,800,7,110,"#b23a2c",INK,1) for k in range(10))+rect(650,806,270,9,"#b23a2c",INK,1)+rect(650,866,270,9,"#b23a2c",INK,1)
    b+=sb_iwan(70,590,196,880)+sb_pave(80,880,850,440)+rect(80,872,850,16,"#1f3a8a",GOLD,2)
    b+=sb_throne(364,850)
    b+=fig(274,812,TE,OR,"crown",1.22,1,"#4a3626",((62,-112),(-44,-70)),True,collar=True,motif="#f0d078",sash=RD)+fig(448,812,YE,"#f6d778","diadem",1.18,-1,None,((-30,-116),(40,-72)),True,True,motif="#c4382f",sash=TE,tilt=6)
    b+=flower_rug(936,330,"#7c1f2c","#1f3a8a",170,560)+G(shamseh(0,0,96,16),'translate(450 1090) scale(1 .7)')
    b+=fig(792,1238,"#5d6fb0","#2b3570","turban",1.38,-1,"#f7f3ea",((56,-170),(-34,-96)),tilt=-24,hc=GOLD,motif="#f0d078")
    b+=G(C(0,0,25,GOLD,INK,1.8)+C(0,0,17,"#1f3a8a",INK,1)+"".join(P(f"M0 0L{f(math.cos(a)*16)} {f(math.sin(a)*16)}","none",GOLD,1.6) for a in(.4,1.6,2.7,3.9,5.2))+C(0,-31,6,"none",INK,2)+P("M-14 9L14 -9","none","#f6dc8b",3),"translate(704 978) scale(1.2)")
    x,y,s=462,1262,1.46
    b+=rostam(x,y,s,-1,(40,-116),(-34,-116))+at(folds(-190,False),x,y,s,-1)
    b+=at(arm2(24,-164,42,-92,GR,SK2,1),x,y,s,-1)+at(arm2(-24,-164,-46,-98,GR,SK2,-1),x,y,s,-1)
    b+=baby(446,1092,1.5,-14).replace(RD,BL)
    for X,Y,q in((404,1116,1),(516,1096,-1)):b+=P(rib([(X-q*8,Y+26),(X-q*2,Y+12)],[13,12],4),GOLD,INK,1.3)+P(rib([(X-q*2,Y+12),(X+q*6,Y-2),(X+q*18,Y-10)],[9,11,5],8),SK2,INK,1.4)
    b+=fig(204,1240,PK,"#fbf0dc","veil",1.16,1,None,((62,-128),(48,-108)),fem=True,hc=WH,motif="#a8396b",step=14)
    return b+fruit(292,1060,1.15)+fruit(612,1246,1.2)+ewer(560,1262,1.1,"#c98f28")

def hm_banner(x,y,h):
    """Rostam's banner: a dragon on it, and a golden lion's head on the pole"""
    g=[(26,58),(66,24),(104,62),(142,34),(176,56)];w=cr([(3,-4),(70,-18),(150,0),(222,-14),(206,40),(228,96),(150,90),(76,106),(3,92)],True)
    o=P(f"M0 {h}V-10","none",INK,8)+P(f"M0 {h}V-10","none","#a8743f",5)+P(w,"#7a2a4a",INK,2)+clip(w,vine(8,8,222,2,9,GOLD,44,"#f0d078")+vine(8,86,222,84,9,GOLD,44,"#f0d078"))+P(w,"none",GOLD,3)
    o+=dragon_body([(24,64),(52,24),(86,66),(120,28),(150,46)],11,"#5fae72","#e8efb0")+G(dragon_head("#5fae72"),"translate(160 44) scale(.42)")
    l="".join(P(rib([(math.cos(a)*15,math.sin(a)*15),(math.cos(a+.2)*31,math.sin(a+.2)*31)],[8,0],6),"#c98f28",INK,1) for a in[k*.524 for k in range(12)])+C(0,0,18,GOLD,INK,1.6)+C(-11,-15,5,GOLD,INK,1.2)+C(11,-15,5,GOLD,INK,1.2)+C(-6,-4,2.4,"#111")+C(7,-4,2.4,"#111")+P("M-4 3h9l-4 5Z","#5a3620",INK,.8)+P("M-8 10Q0 16 9 10","none",INK,1.6)
    return G(o+G(l,"translate(0 -34) scale(1.15)"),f"translate({x} {y})")
def hm_tent(x,y,s,c,c2):
    o=P("M-170 0L-150 -150C-90 -170 -50 -200 0 -290C50 -200 90 -170 150 -150L170 0Z",c,INK,7)+"".join(P(f"M{a*1.12} -4L{a} -140","none",GOLD,5) for a in(-122,-84,84,122))+P("M-158 -146C-90 -170 -50 -200 0 -290C50 -200 90 -170 158 -146L148 -112L118 -138L88 -114L58 -140L28 -116L0 -142L-28 -116L-58 -140L-88 -114L-118 -138L-148 -112Z",c2,INK,6)
    o+="".join(C(a,b,8,"#fff6de") for a,b in((-96,-156),(-52,-172),(0,-190),(52,-172),(96,-156),(-26,-222),(26,-222)))+P("M0 -120C-26 -86 -52 -40 -60 0H60C52 -40 26 -86 0 -120Z",DK,GOLD,8)
    return at(o+P("M0 -288V-344","none",INK,8)+P("M0 -344L52 -328L0 -310Z",c2,INK,4),x,y,s)
def hm_tents(y0,y1):
    o="";c=[RD,YE,"#8a5aa8","#4a78c8",GR,OR];y=y0;r=0
    while y<y1:
        s=.13+.2*(y-y0)/(y1-y0);x=130+(r%2)*s*180;k=r
        while x<900:
            o+=hm_tent(x,y+R.uniform(-4,4),s*R.uniform(.92,1.08),c[k%6],c[(k+2+r)%6]);k+=1;x+=s*395
        y+=58*(s/.2);r+=1
    return o
@scene("hamavan","#5b4a1f")
def _():
    b=nightsky(500)+moon(770,180)+cloud(330,180,.85,1,"#cfd9ee","#5d7dc0")
    b+=P(cr([(40,330),(260,300),(520,322),(760,296),(980,326),(990,900),(10,900)],True),lg("#5f7f95","#4f7d7a"),INK,1.6)+crest([(60,330),(260,300),(520,322),(760,296),(950,326)],46,2,NCORAL)+hm_tents(410,700)
    b+=peek((150,232),330,.62,1,line=lambda x:330+(x-100)*.5)+crest([(70,420),(170,440),(270,520),(300,640),(250,740)],100,4,NCORAL,-62)
    b+=peek((800,),440,.66,5)+crest([(740,730),(760,630),(820,540),(950,470)],100,4,NCORAL,-112,curl=-.5)
    b+=P(cr([(40,830),(200,770),(380,790),(560,760),(760,790),(980,750),(990,1420),(10,1420)],True),lg("#a9b4d6","#8f9cc4","#7f8fb0"),INK,1.8)+crest([(60,790),(240,760),(400,776),(560,752),(740,772),(950,742)],66,2,NCORAL)
    b+=grass(100,900,920,1300,"#4f6a7f","#3f5a6f",44,16)
    b+=fig(186,1090,OR,BL,"helmet",1.16,1,"#1b1420",((30,-138),(26,-104)),tilt=-6)+hm_banner(222,630,470)+at(arm2(24,-164,30,-138,BL,"#f6d9bd",1),186,1090,1.16)
    b+=at(steed("#d9833f",GR,"#7a2f1c",("#f6c27a","#c4382f")),722,1090,.8,-1)
    # the embrace
    x1,x2,y,s=296,418,1262,1.46
    b+=fig(x2,y,RD,WH,"helmet",s,-1,"#fffdf6",(None,None),hair="#f7f3ea",motif="#c98f28",tilt=5,lean=4)
    b+=at(rostam(0,0,1,1,(20,-120),(-30,-120)).replace(arm(24,-164,20,-120,GR,16,SK2,1),"").replace(arm(-24,-164,-30,-120,GR,16,SK2,-1),"")+folds(-190,False),x1,y,s,1)
    b+=at(arm(26,-158,112,-118,WH,17,"#f6d9bd",1),x2,y,s,-1)+at(arm(26,-160,112,-146,GR,17,SK2,1),x1,y,s,1)
    return b+crest([(560,1330),(700,1334),(840,1328),(950,1310)],40,1,NCORAL)

def ride(x,y,s,f,horse_,robe,trous,hat="crown",beard=None,front=(108,-104),back=None,turn=1,tilt=0,motif=GOLD,skin="#f6d9bd"):
    r=(arm(-30,-172,*back,robe,17,skin,-1) if back else "")+rider(robe,trous,motif=motif)
    r+="".join(P(d,"none","#1b1020",2.2,.4) for d in("M-24 -76Q-30 -30 -22 0","M0 -74Q0 -40 -6 14","M24 -76Q36 -40 44 4","M-22 -96q-3 -16 3 -28","M20 -96q5 -16 0 -30"))+P(rib([(2,-196),(3,-216)],[10,9],4),skin,INK,1.1)
    h=face(4,-236,1.22,skin=skin,beard=beard)
    if hat=="crown":h+=P(cr([(-18,-246),(-14,-262),(5,-269),(26,-260),(26,-246),(6,-253)],True),"#241914",INK,1)+crown(6,-254,1.2)
    else:h+=(helmet if hat=="helmet" else turban)(5,-250,1.2)
    r+=G(h,f"translate(3 -212) rotate({tilt}) scale({turn} 1) translate(-3 212)")+arm(32,-172,*front,robe,17,skin,1)
    return at(horse_+r,x,y,s,f)
def pv_demon():
    """Puladvand on his back in the air, his head to the left; origin at the middle of his back"""
    sk="#7288b8";dk="#33406e";o=""
    claw=lambda x,y,a:"".join(P(rib([(x,y),(x+math.cos(math.radians(a+k))*20,y+math.sin(math.radians(a+k))*20),(x+math.cos(math.radians(a+k+14))*34,y+math.sin(math.radians(a+k+14))*34)],[8,6,0],8),"#f3e2c2",INK,1.2) for k in(-34,-4,26))
    o+=P(rib([(96,-40),(128,-104),(86,-134),(112,-176)],[13,11,8,5]),sk,INK,1.8)+flame([(111,-172),(122,-192),(114,-210),(128,-228)],13)
    a1=rib([(-96,-26),(-110,-110),(-60,-176)],[32,25,17]);a2=rib([(-104,6),(-176,60),(-168,128)],[32,25,17])
    l1=rib([(120,-22),(206,-96),(290,-66)],[46,36,19]);l2=rib([(124,8),(216,2),(286,8)],[46,36,19])
    b=cr([(-150,-30),(-110,-66),(-20,-60),(70,-54),(140,-52),(160,-6),(130,38),(40,40),(-60,44),(-126,40),(-154,8)],True)
    o+=claw(-58,-178,-60)+claw(-168,130,90)+claw(292,-66,-10)+claw(288,8,8)+union([a1,a2,l1,l2,b],sk,2)
    o+="".join(C(-124+k*21+(k%2)*5,(-46,20,-30,32,-6)[k%5],(5,7,4,6)[k%4],dk,INK,.6) for k in range(9))+"".join(C(x,y,r,dk,INK,.6) for x,y,r in((-106,-92,6),(-84,-134,5),(-150,44,6),(-172,92,5),(190,-88,7),(236,-84,5),(200,-4,6),(244,8,5)))
    o+=cloth("M60 -62C110 -70 150 -64 172 -78L236 -70C214 -30 222 10 206 34L150 54C120 40 90 50 66 46C80 10 76 -30 60 -62Z",OR,YE,20)+P("M56 -62C70 -30 72 10 60 46L74 48C88 10 86 -30 72 -64Z",GOLD,INK,1.4)
    for x,y,x2,y2 in((-92,-138,-62,-124),(-190,82,-154,92),(252,-94,248,-54),(256,-14,257,28)):o+=P(rib([(x,y),(x2,y2)],[8,8],4),GOLD,INK,1.4)
    h="".join(G(P(rib([(22,-34),(58,-58),(60,-104),(34,-128)],[14,12,8,0],16),YE,INK,1.6)+"".join(P(f"M{38+k*7} {-52-k*15}l14 -4","none",INK,1.1) for k in range(3)),f"scale({X} 1)") for X in(-1,1))
    h+="".join(P(rib([(math.cos(a)*44,math.sin(a)*42),(math.cos(a)*66,math.sin(a)*62),(math.cos(a+.4)*84,math.sin(a+.4)*78)],[14,11,0],8),"#d8532f",INK,1.2) for a in[math.radians(k) for k in range(20,170,22)])
    for X in(-1,1):h+=P(rib([(X*46,-6),(X*70,-20),(X*82,-8)],[12,10,0],8),sk,INK,1.5)
    h+=P(cr([(-54,-14),(-36,-46),(0,-52),(36,-46),(54,-14),(42,32),(0,50),(-42,32)],True),sk,INK,2)
    for X in(-21,21):h+=C(X,-12,14,"#f9d35c",INK,1.4)+C(X,-10,5.4,RD)+C(X,-10,2.4,"#111")
    h+=P("M-40 -34L-10 -24M40 -34L10 -24","none",dk,5)+P(cr([(-9,4),(0,-4),(9,4),(0,12)],True),dk,INK,1.2)+P("M-32 20Q0 12 32 20Q24 44 0 44Q-24 44 -32 20Z",RD,"#fff",1.6)+"".join(P(f"M{X-5} 19l5 15l5 -15Z","#fff",INK,.9) for X in(-20,20))
    return o+G(P(rib([(0,20),(30,40)],[24,30],5),sk,INK,1.6),"translate(-176 -30)")+G(h,"translate(-206 -44) rotate(-24)")
@scene("puladvand","#7c1f2c")
def _():
    b=rect(0,0,W0,620,lg("#3a2560","#7a4a92","#d99ab0"))+"".join(flower(R.uniform(110,890),R.uniform(110,360),R.uniform(3.4,5.4),"#f6dc8b","#fff",5) for _ in range(34))+"".join(C(R.uniform(100,900),R.uniform(100,400),1.6,"#fff3c4") for _ in range(70))+cloud(250,170,.7,1,"#efe6f3","#8a6fb0")
    hill=[(60,440),(200,400),(340,440),(500,452),(660,430),(800,384),(950,420)]
    b+=banner(205,460,240,GR,1,80)+banner(765,440,230,"#33304a",-1,80)+peek((150,262,345),338,.6,0)+peek((640,715,868),322,.6,3)
    b+=P(cr([(40,450),(200,416),(340,452),(500,464),(660,444),(800,398),(980,434),(990,1420),(10,1420)],True),lg("#f6e3c0","#ecd2a8","#dcbf8e"),INK,1.6)
    b+=grass(100,520,920,1300,"#a59a5f","#86894f",46,14,lambda x,y:y<900)+crest(hill,80,2)
    b+=at(steed("#d9833f",GR,"#7a2f1c",("#f6c27a","#c4382f")),222,1104,.6)
    b+=ride(820,872,.54,-1,steed("#8a5a3c",RD,"#3b2016"),YE,BL,"helmet",None,turn=-1,front=(100,-120),back=(-40,-120))
    b+=ride(762,1100,.68,-1,steed("#e9e2d6","#7c1f2c","#b9ada0"),"#33304a","#5a1f2b","crown","#1b1420",front=(46,-206),back=(-96,-196),tilt=-10,motif="#d9a93a")
    b+=at(P("M7 -221q4 -5 8 0q-1 8 -4 8q-4 0 -4 -8Z","#7d1f14",INK,1),762,1100,.68,-1)+P(cr([(300,1284),(450,1256),(610,1282),(450,1300)],True),"#a5834f","none",0,.45)
    x,y,s=462,1146,1.2;boot=lambda a,c:P(cr([(a-18,c-8),(a+14,c-8),(a+18,c+14),(a+50,c+26),(a+46,c+38),(a-16,c+36)],True),"#7a3b22",INK,1.5)
    o=P(rib([(-20,-50),(-70,14),(-96,86)],[33,25,15]),BL,INK,1.6)+boot(-96,90)+P(rib([(22,-50),(70,10),(64,86)],[34,26,15]),BL,INK,1.6)+boot(64,90)
    o+=tiger(cr([(-52,-216),(0,-226),(52,-214),(56,-150),(48,-86),(78,-10),(20,4),(-30,0),(-78,-10),(-46,-86),(-56,-150)],True))+P("M-48 -100C-16 -88 20 -88 50 -100L50 -82C20 -70 -16 -70 -47 -82Z",TE,GOLD,2)+C(2,-84,8,GOLD,INK,1.2)
    o+="".join(P(d,"none","#1b1020",2.4,.4) for d in("M-24 -76Q-32 -40 -44 -8","M4 -74Q2 -40 -6 0","M26 -76Q34 -40 46 -8"))
    o+=P(rib([(0,-218),(4,-240)],[13,12],4),SK2,INK,1.2)+face(6,-256,1.45,skin=SK2,beard="#7a3a1c")+leopard(7,-277,1.4)
    b+=at(o,x,y,s)+at(pv_demon(),x+2,y-440,.98)
    for q in(-1,1):b+=at(P(rib([(q*42,-196),(q*98,-236),(q*84,-352)],[25,21,13]),GR,INK,1.7)+P(rib([(q*85,-340),(q*84,-354)],[15,14],4),GOLD,INK,1.4)+P(rib([(q*84,-354),(q*80,-372),(q*62,-382)],[10,12,5],8),SK2,INK,1.4),x,y,s)
    return b

@scene("shideh","#7a2a4a")
def _():
    b=rect(0,0,W0,560,lg("#1c2f7c","#3c66b8","#bcd3ec"))+cloud(270,170,.9)+cloud(690,205,.75,-1)
    far=[(40,392),(190,376),(330,404),(500,430),(660,404),(820,372),(960,384)]
    b+="".join(spear(x,400,h,q) for x,h,q in((130,214,-3),(176,226,2),(300,196,3),(340,176,-2),(664,176,-3),(712,196,2),(822,226,-2),(868,206,3)))
    b+=banner(222,400,262,RD,1,66)+banner(276,410,206,YE,1,56)+banner(778,400,262,DK,-1,66)+banner(724,410,206,PU,-1,56)
    b+=crowd((122,166,210,254,298,342),382,.56,1,("helmet","turban"),0,8)+crowd((660,704,748,792,836,880),382,.56,-1,("helmet","cap"),3,8)
    b+=P("M60 440V390L500 440L940 390V520H60Z","#ecd0a2","none",0)+crest(far,64,2)+jz_plain(446,"#f7e6c4","#e2c288",62,0,g=("#b99a62","#a9905a"))
    for x,y,s in((500,530,1),(140,980,1.2),(872,1010,1.1)):b+=jz_thorn(x,y,s)
    # Rohham with Behzad and the crown; the other man with Shideh's thirsty horse
    b+=at(steed("#26222c",RD),312,690,.62)+at(steed("#b8683a",PU,"#4a1f14"),694,690,.62,-1)
    b+=fig(176,838,GR,None,"helmet",1.12,1,"#4a3626",((66,-138),(56,-112)),sash=RD,step=22)+G(P("M-34 0H34L28 14H-28Z",RD,INK,1.4)+crown(0,-2,1.5),"translate(262 676)")
    b+=fig(826,838,PU,None,"cap",1.12,-1,"#8d8478",((14,-208),(40,-104)),hc=DK,tilt=8,step=22)
    # the fight
    b+=P(cr([(210,1236),(380,1200),(600,1196),(800,1232),(620,1266),(380,1268)],True),"#b98f55","none",0,.4)
    A=jz_man("#f3efe2",BL,(((-84,14),(-150,94),0),((66,0),(74,98),0)),((206,-206),(150,-92)),18,"#d9a93a","band","#241914",motif="#c4382f",bend=(1,-1),sash=RD)
    B=jz_man(OR,"#7a559c",(((-62,-4),(-116,86),-16),((40,20),(16,102),20)),((150,-96),(-128,-190)),-25,"#8793a3","helmet","#1b1420",bend=(1,1),motif="#f6dc8b",sash=GR)
    s=1.22;xa,ya,xb,yb=372,1100,600,1092
    b+=at(B[0],xb,yb,s,-1)+at(A[0],xa,ya,s)+at(A[1],xa,ya,s)+at(B[1],xb,yb,s,-1)
    # broken lances, a shield and a mace left in the sand
    b+=G(P("M0 0V-150l7 -10l-5 -8","none",INK,6)+P("M0 0V-150","none","#a8743f",3.6),"translate(300 1296) rotate(80)")+G(C(0,0,40,"#8a2433",INK,2)+C(0,0,31,"none",GOLD,3)+shamseh(0,0,15,10),"translate(846 1180) scale(1 .72)")+sword(690,1262,-82,.9)
    return b+crest([(700,1318),(800,1290),(930,1262)],54,1)+crest([(60,1262),(140,1294),(230,1322)],54,1,lean=-110)

def ec_chain(p,n,s=1,c="#7f8b9c"):
    """a chain of n links along a line"""
    q=sample(p,n*4);o=""
    for i in range(n):
        a,b=q[i*4+2],q[min(len(q)-1,i*4+3)];r=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
        l=P("M-12 0a12 8 0 1 0 24 0a12 8 0 1 0 -24 0Z","none",INK,8)+P("M-12 0a12 8 0 1 0 24 0a12 8 0 1 0 -24 0Z","none",c,4.6) if i%2 else P("M-11 0H11","none",INK,9)+P("M-11 0H11","none",c,5.6)
        o+=G(l,f"translate({f(a[0])} {f(a[1])}) rotate({f(r)}) scale({s})")
    return o
def ec_pillar(x,y,h,w=34):
    """an iron pillar that stands deep in the ground"""
    g=lg("#59637a","#a9b4c4","#4b5468",1,0);o=rect(x-w/2,y-h,w,h,g,INK,2)
    for k in range(int(h/70)+1):Y=y-h+18+k*70;o+=rect(x-w/2-5,Y,w+10,15,"#8793a3",INK,1.5)+"".join(C(x+a,Y+7.5,3,GOLD,INK,.8) for a in(-w*.36,0,w*.36))
    o+=P(f"M{x-w/2-14} {y-h}L{x-w/2-4} {y-h-22}H{x+w/2+4}L{x+w/2+14} {y-h}Z","#6f7a8e",INK,1.8)+P(f"M{x-w/2-14} {y}L{x-w/2} {y-26}H{x+w/2}L{x+w/2+14} {y}V{y+12}H{x-w/2-14}Z","#6f7a8e",INK,1.8)
    return o+C(x,y-h*.52,13,"none",INK,8)+C(x,y-h*.52,13,"none","#a9b4c4",4.4)
def ec_hammer(x,y,rot,s=1):return G(P("M-5 40V-86H5V40Z","#a8743f",INK,1.4)+P("M-34 -118H26L36 -106V-92L26 -82H-34Z","#6f7a8e",INK,1.8)+P("M-30 -112H24","none","#dfe7ee",2.4),f"translate({x} {y}) rotate({rot}) scale({s})")
def ec_court(x,y,w,h):
    """paving of eight-sided stones with little dark squares between"""
    o=rect(x,y,w,h,"#d9c3d6")
    for r in range(int(h/44)+1):
        for c in range(int(w/44)+2):
            X,Y=x+c*44,y+r*44+20;o+=P(f"M{X-20} {Y-9}L{X-9} {Y-20}H{X+9}L{X+20} {Y-9}V{Y+9}L{X+9} {Y+20}H{X-9}L{X-20} {Y+9}Z",("#ecdcea","#e2cde0","#f1e4e6")[(r*2+c)%3],"#a98aa6",1)+flower(X,Y,5,"#b98fb4","#f6dc8b",6)+P(f"M{X+22} {Y+12}l10 10l-10 10l-10 -10Z","#1f6f78","#f3efe2",1)
    return clip(f"M{x} {y}h{w}v{h}h{-w}Z",o)+rect(x,y,w,14,"#1f3a8a",GOLD,2)
@scene("esfandiar-chains","#1c2350")
def _():
    b=SKY["dusk"](560)+cloud(300,160,.85)+cloud(700,185,.7,-1)
    b+=crest([(50,430),(200,330),(350,300),(520,268),(690,300),(820,336),(960,430)],96,4)
    # the wall of the fortress, with Nushazar on it
    top=470;b+=fig(268,560,BL,YE,"helmet",.74,1,None,((40,-196),(-30,-96)),step=20)+spear(212,560,210,-4)+spear(766,560,210,4)+fig(726,560,GR,None,"helmet",.74,-1,"#241914",((36,-120),(-30,-96)),step=20)
    b+=tiles(90,top,820,400,"#1f6f78","#c4382f","#e9b98f",24)+rect(90,top,820,48,"#1f3a8a",GOLD,2.4)+vine(96,top+24,904,top+24,17,GOLD,72,"#e6c36a")+merlons(90,top,840,TE,30)
    d=archp(392,820,216,300);b+=rect(376,top+62,248,340,"#1f3a8a",GOLD,3)+vine(396,top+84,604,top+84,13,GOLD,52,"#f0d078")+P(d,GOLD,INK,2)+P(archp(404,820,192,280),"#5a1f2b",INK,1.4)+P("M500 545V820","none",GOLD,4)+"".join(vine(X,810,X,650,17,GOLD,54,"#e6c36a") for X in(456,544))
    for X in(140,776):
        d=archp(X,700,84,150);b+=P(d,GOLD,INK,2)+P(archp(X+9,700,66,134),NV,INK,1.2)+"".join(P(f"M{X+j} 566V700","none","#a9b4c4",3) for j in(26,42,58))
    b+=ec_court(90,790,820,540)
    for x in(322,678):b+=ec_pillar(x,880,430,28)
    # Jamasp in the hat with two feathers
    hat=P(rib([(-8,-268),(-26,-306),(-18,-340)],[4,8,1],12),"#fbf6ea",INK,1.2)+P(rib([(12,-268),(28,-306),(44,-332)],[4,8,1],12),RD,INK,1.2)
    b+=fig(772,1000,OR,"#2f6f6a","cap",1.2,-1,"#f7f3ea",((52,-150),(46,-118)),hc=DK,step=24,extra=hat,hair="#8d8478",sash=RD,tilt=6)
    for x in(148,852):b+=ec_pillar(x,1050,520,38)
    # Esfandiar
    s=1.26;x,y=496,1000;K="#c3cbd6"
    E=jz_man("#dba93a","#8a2433",(((-78,10),(-104,92),6),((84,6),(108,92),-6)),((146,-264),(-146,-260)),0,None,"none","#241914",motif="#8a2433",bend=(1,-1),open_=True,sash=RD,tilt=-7,step=24)
    b+=P(cr([(330,1176),(500,1158),(670,1176),(500,1196)],True),"#7a5f7a","none",0,.35)
    b+=jz_at(E,x,y,s)
    for X,Y in((-146,-250),(146,-254),(-105,57),(108,57)):b+=rect(x+X*s-21,y+Y*s-9,42,18,"#8793a3",INK,1.8)+C(x+X*s,y+Y*s,3,GOLD,INK,.8)
    # the chains: pieces hang from wrists, ankles and pillars, broken links fly about
    for p_,n in(([(306,692),(262,726),(236,810)],4),([(686,690),(730,650),(716,570)],4),([(148,790),(182,830),(180,900),(206,950)],6),([(852,790),(884,830),(880,900)],5),([(350,1080),(320,1130),(250,1140)],4),([(648,1080),(676,1130),(730,1150)],4)):b+=ec_chain(p_,n,1.25,K)
    for X,Y,r in((330,560,30),(690,540,-40),(372,640,80),(624,612,10),(250,620,200),(440,560,120),(570,566,250)):b+=G(P("M-12 0a12 8 0 1 0 24 0","none",INK,8.6)+P("M-12 0a12 8 0 1 0 24 0","none",K,4.8),f"translate({X} {Y}) rotate({r}) scale(1.15)")
    # the smiths step back
    L=(((-60,12),(-92,96),0),((44,2),(56,96),0));q=dict(lean=-14,skin=SK2,step=26,sash="#5a3620")
    A=jz_man("#a8743f",DK,L,((68,-186),(66,-130)),hat="cloth",beard="#4a3626",hc="#fbf6ea",motif="#8a5a3c",**q)
    B=jz_man("#6b7f8f","#5a3620",L,((68,-186),(66,-130)),hat="cloth",beard="#1b1420",hc=RD,motif="#4f6070",**q)
    for M,x,y,f_ in((A,218,1146,1),(B,786,1156,-1)):b+=jz_at((M[0],ec_hammer(70,-180,-7)+M[1]),x,y,.94,f_)
    return b+crest([(50,1300),(200,1316),(400,1322),(600,1322),(800,1318),(960,1300)],44,1)

def br_bow(x,y,robe,coat,hat,s=1.0,f=1,beard=None,hands=((60,-120),(40,-100)),lean=30,hair="#8d8478",hc="#fbf6ea",motif=GOLD,sash=TE,step=18,tilt=0,skin="#f6d9bd"):
    """a figure that bows from the waist; hands are where they shall be"""
    w=-98;i,j=uid("c"),uid("c");defs.append(f'<clipPath id="{i}"><path d="M-200 {w}H200V60H-200Z"/></clipPath><clipPath id="{j}"><path d="M-200 -400H200V{w+10}H-200Z"/></clipPath>')
    t=math.radians(lean);q=lambda a,c:(a*math.cos(t)-(c-w)*math.sin(t),a*math.sin(t)+(c-w)*math.cos(t)+w);c=coat or robe
    bd=body(robe,coat,False,motif,skin,sash,step)+folds(-190,False)
    return at(arm2(*q(-22,-164),*hands[1],c,skin,-1)+shoe(-14)+shoe(18)+f'<g clip-path="url(#{i})">{bd}</g>'+G(f'<g clip-path="url(#{j})">{bd}</g>'+G(P(cr([(-20,-250),(-32,-226),(-34,-196),(-22,-168),(-8,-180),(-6,-240)],True),"#fffdf6",INK,1.1)+"".join(P(f"M{-22+k*5} -240Q{-32+k*6} -210 {-24+k*5} -180","none","#b9ada0",1.1) for k in(0,1,2))+bust(-190,hat,beard,False,skin,hc,1.12,hair),f"rotate({tilt} 2 -200)"),f"rotate({lean} 0 {w})")+arm2(*q(24,-164),*hands[0],c,skin,1),x,y,s,f)
def br_gate(x,top,w,floor):
    """a palace gate: brick walls, a lapis frieze, a high arch and a balcony above it"""
    o=tiles(x,top,w,floor-top,TE,"#a8396b","#f0c9a4",22)+rect(x,top,w,46,"#1f3a8a",GOLD,2.4)+vine(x+6,top+23,x+w-6,top+23,16,GOLD,66,"#e6c36a")+merlons(x,top,w,BL,28)
    a,c=x+30,w-60;o+=rect(a,top+250,c,floor-top-250,"#1f3a8a",GOLD,3)+vine(a+10,top+272,a+c-10,top+272,14,GOLD,54,"#f0d078")
    d=archp(a+16,floor,c-32,floor-top-296);e=archp(a+28,floor,c-56,floor-top-314);o+=P(d,GOLD,INK,2)
    o+=clip(e,rect(a,top+200,c,900,"#cfe0ea")+rect(a,floor-120,c,130,"#a9cb95")+cypress(a+62,floor-60,230)+blossom(a+c-80,floor-50,250,seed=6)+field(a,floor-96,a+c,floor-20,44,.7))+P(e,"none",INK,1.6)
    return o
@scene("bahman-revenge","#2f5a3a")
def _():
    b=goldsky(W0,520)+cloud(300,165,.95)+cloud(650,190,.6,-1)
    # riders of the king behind the hill
    b+="".join(spear(x,470,h,q) for x,h,q in((128,240,-3),(300,250,2),(392,230,-2),(560,220,3)))+banner(180,470,300,RD,1,76)+banner(352,470,280,PU,1,70)+banner(500,470,260,BL,1,66)
    for i,x in enumerate((170,310,450,570)):c=AR[i];b+=at(steed(c[2],c[3])+jz_ride(c[0],c[1],"helmet",("#241914",None,"#4a3626","#241914")[i],(98,-160)),x,470,.5)
    b+=P("M60 560H700V760H60Z","#c9b6d6","none",0)+crest([(40,560),(180,520),(330,560),(480,530),(620,560),(700,590)],82,2)
    b+=jz_plain(640,"#e3ecd6","#b9d0b4",40,14)+blossom(168,900,430,seed=9,lean=.06)
    b+=br_gate(596,300,330,840)
    # Rudabeh and a maid on the balcony
    d=archp(676,548,170,206);b+=P(d,GOLD,INK,2)+clip(archp(686,548,150,194),rect(670,330,190,230,NV)+fig(732,664,PR,YE,"veil",.86,-1,None,((40,-196),(30,-120)),fem=True,hc=WH,motif=WH,step=16,hair="#8d8478",tilt=5)+fig(800,670,TE,PK,"veil",.8,-1,None,((36,-130),(30,-110)),fem=True,hc=RD,motif=WH,step=16))+P(archp(686,548,150,194),"none",INK,1.4)
    b+=rect(660,536,202,34,RD,INK,1.6)+vine(666,553,856,553,12,GOLD,48,"#f0d078")
    b+=rect(580,836,340,20,"#f3e2c2",INK,1.6)
    # Zal's two men
    b+=fig(846,1010,GR,None,"turban",1.02,-1,"#241914",((22,-140),(10,-128)),step=20,tilt=7,sash=RD)+fig(738,932,"#5d6fb0",None,"turban",.98,-1,None,((22,-140),(10,-128)),step=20,tilt=7,hc=TE)
    # King Bahman
    s=.92;b+=at(steed("#8a5a3c",RD,"#3b1d10")+jz_ride(PU,"#7a1f2a","crown","#1b1420",(118,-190),(84,-104),motif="#f0d078",tilt=5),318,962,s)
    # Zal bows
    x,y,s=752,1236,1.4;b+=P("M602 1240L630 988","none",INK,11)+P("M602 1240L630 988","none","#a8743f",7)
    b+=br_bow(x,y,WH,"#c98f28","turban",s,-1,"#fffdf6",((90,-150),(84,-112)),32,motif="#8a5a1c",sash=RD,tilt=-14)
    return b+brook([(970,1306),(760,1300),(520,1312),(300,1300),(40,1308)],14)

def ab_foal(col="#fbf8f2",mane="#cfc6d6"):
    """a young horse: short legs, a broad chest, a big head; its feet are at y=196"""
    leg=lambda x,w,b:rib([(x,30),(x+(12 if b else 3),92),(x-(10 if b else -1),136),(x-(6 if b else 0),184)],[w,w*.58,w*.34,w*.3],24);hf=lambda x:P(f"M{x-11} 180h22l6 16h-32Z","#6b5f78",INK,1.6)
    d=mix(col,"#8f88b5",.3);o=P(leg(-84,36,1),d,INK,2.4)+hf(-90)+P(leg(96,28,0),d,INK,2.4)+hf(96)
    o+=feather([(-158,-24),(-196,0),(-200,60),(-214,104)],[9,18,16,1],mane,mane,8,"#8f88b5")+P(leg(-122,40,1),col,INK,2.4)+hf(-128)+P(leg(132,31,0),col,INK,2.4)+hf(132)
    return o+jz_bare(horse(0,0,1,col,1,RD,mane,False)[0])+P(cr([(-150,20),(-110,46),(-40,52)]),"none","#cfc6d6",3)+P(cr([(130,-30),(152,4),(140,44)]),"none","#cfc6d6",3)
def ab_pave(x,y,w,h):
    """a courtyard of six-sided turquoise and white tiles"""
    o=rect(x,y,w,h,"#8fc7c0");r=0;Y=y+10
    while Y<y+h+30:
        X=x+(30 if r%2 else 0)
        while X<x+w+40:
            o+=P("M"+"L".join(f"{f(X+19*math.cos(k*math.pi/3))} {f(Y+19*math.sin(k*math.pi/3))}" for k in range(6))+"Z",("#c9e6dd","#b4dcd4","#d8efe6")[(r+int(X/60))%3],"#5f9f9a",1)+flower(X,Y,5.4,"#3b7fa8","#f6dc8b",6);X+=60
        Y+=19;r+=1
    return clip(f"M{x} {y}h{w}v{h}h{-w}Z",o)
def ab_fence(x,y,w,h=86,c="#b23a2c"):
    """a low red garden fence"""
    return "".join(rect(x+k*26,y-h,7,h,c,INK,1) for k in range(int(w/26)+1))+"".join(rect(x-4,y-q,w+8,9,c,INK,1.1) for q in(h-10,18))+"".join(P(f"M{x+k*26-2} {y-h}l5.5 -12l5.5 12Z",GOLD,INK,1) for k in range(0,int(w/26)+1,3))
@scene("alexander-birth","#5b4a1f")
def _():
    b=rect(0,0,W0,620,lg("#5fb0b4","#bfe3d6","#f8e2c0"))+cloud(270,180,1)+cloud(560,140,.55,-1)
    b+=P("M60 420H620V700H60Z","#b9d6a8","none",0)+crest([(40,440),(150,392),(280,420),(410,372),(560,420)],84,2)+jz_plain(490,"#dcebc6","#a9cb95",36,6)
    b+=cypress(150,800,390)+chenar(300,800,420,8,-.05)+blossom(462,806,340,seed=17,lean=.05)+ab_fence(92,812,470)
    b+=sb_iwan(552,360,230,820)+ab_pave(80,808,850,520)+rect(80,800,850,14,"#1f3a8a",GOLD,2)
    b+=clip("M620 420H850V800H620Z",G(cloth(cr([(620,410),(690,410),(684,520),(640,600),(646,790),(600,790),(600,410)],True),RD,GOLD,22)+cloth(cr([(850,410),(776,410),(784,520),(826,600),(820,790),(870,790),(870,410)],True),RD,GOLD,22)))
    # the tall mare and her groom
    b+=fig(168,1010,TE,None,"cap",1.12,1,"#8d8478",((54,-150),(-30,-96)),hc="#d9a93a",step=22,sash=RD)
    b+=at(steed("#c98a4a",BL,"#4a2a1c"),350,956,.96)
    # Nahid with her child
    b+=fig(686,834,GR,PK,"veil",.94,1,None,((44,-120),(30,-104)),fem=True,hc=WH,motif=WH,step=18)
    x,y,s=808,1030,1.36;b+=fig(x,y,PR,YE,"diadem",s,-1,None,((40,-116),(-34,-116)),fem=True,motif="#c4382f",step=20,sash=TE,tilt=9)
    b+=at(baby(0,0),x+6,y-134*s,1.0,-1,8)+at(arm2(24,-164,40,-100,YE,"#f6d9bd",1),x,y,s,-1)
    # Philip strokes the foal
    b+=at(ab_foal(),352,1158,.59)
    b+=fig(652,1270,"#7a1f2a",PU,"crown",1.42,-1,"#8d8478",((138,-112),(60,-100)),step=20,motif="#f0d078",sash=GOLD,tilt=5,hair="#4a3626",collar=True)
    return b

def fo_iron(col,spots,robe,s_,x,y,k=0):
    """an iron horse and an iron rider on a cart with wheels, fire bursting out of them"""
    dk="#2b3038";hs=vg_stand(col,"#5a6270",dk,hoof_=dk);o=G(hs)
    o+="".join(P(cr([(a-r,b),(a,b-r*.7),(a+r,b),(a,b+r*.7)],True),spots,"none",0,.9) for a,b,r in((-130,-14,17),(-96,30,15),(-138,34,11),(112,-20,15),(134,26,13),(100,44,9),(186,-76,10),(206,-126,8),(-84,-36,9))) if spots else ""
    for q in([(-172,-10),(-120,8),(-70,2)],[(78,2),(130,-4),(180,8)],[(-84,-58),(-90,10),(-78,72)],[(92,-62),(102,0),(92,68)],[(146,-46),(178,-20),(188,8)],[(178,-104),(206,-96),(226,-126)]):
        o+=P(cr(q),"none","#20242b",1.6)+"".join(C(a,b,3,"#e08a4a","#20242b",.8) for a,b in sample(q,7))
    r=rider(robe,"#6f7788",motif="#aeb8c6")+P(rib([(2,-196),(3,-216)],[10,9],4),"#8793a3",INK,1.1)+face(4,-236,1.22,skin="#a9b3c0",hair="#20242b")+helmet(5,-250,1.2).replace(GOLD,"#8793a3")
    o+=r+arm(32,-172,120,-190,robe,17,"#a9b3c0",1)+G(P("M-90 0H150","none",INK,9)+P("M-90 0H150","none","#8793a3",5.5)+P("M148 -10L190 0L148 10Z","#dfe7ee",INK,1.4),"translate(122 -194) rotate(-8)")
    o+=rect(-200,230,420,20,"#7a4a2a",INK,2)+"".join(C(a,241,4,GOLD,INK,.8) for a in range(-184,216,28))
    for a in(-140,-10,150):o+=C(a,266,34,"#5a3620",INK,2.2)+C(a,266,25,"#c98f5a",INK,1.2)+"".join(P(f"M{a} 266l{math.cos(t+k)*25:.1f} {math.sin(t+k)*25:.1f}","none","#5a3620",4) for t in [j*math.pi/4 for j in range(8)])+C(a,266,7,GOLD,INK,1.2)
    F=lambda a,b,w,L,wx:flame([(a,b),(a-L*.12+wx*.3,b-L*.35),(a+wx*.6,b-L*.7),(a-L*.1+wx,b-L)],w)
    o+="".join(F(a,b,w,L,wx) for a,b,w,L,wx in((-150,-30,25,120,-34),(-112,-44,28,170,-40),(-74,-50,22,120,-30),(-168,30,18,84,-40),(196,-160,14,84,-46),(174,-104,16,84,-50),(150,-50,18,90,-40)))
    o+="".join(flame([(286,-108),(318,-112+a),(352,-122+a*2),(392,-112+a*3.2)],20) for a in(-14,3,19))
    return at(o,x,y,s_)
def fo_man(robe,hc,hands,f=-1,beard="#1b1420",hat="turban"):
    """an Indian on an elephant, seen from the waist up"""
    w=-104;i=uid("c");defs.append(f'<clipPath id="{i}"><path d="M-200 -400H200V{w}H-200Z"/></clipPath>');sk="#c98f62"
    return G(arm(-24,-164,*hands[1],robe,16,sk,-1)+f'<g clip-path="url(#{i})">{body(robe,None,False,GOLD,sk)}</g>'+bust(-190,hat,beard,False,sk,hc)+arm(24,-164,*hands[0],robe,16,sk,1),f"translate(0 104) scale({f} 1)")
def fo_elephant(x,y,s,cl,a,b_):
    """an elephant running away to the right, its trunk thrown up, with a driver and a fighter who look back"""
    c="#aeb4c6";d="#969db3";L=lambda p,w,k:rib(p,w)
    o=P(rib([(-150,-150),(-190,-168),(-206,-206),(-226,-214)],[7,5,4,2]),c,INK,1.4)+P(cr([(-222,-206),(-250,-226),(-240,-200),(-256,-196),(-226,-204)],True),"#4b4a5c",INK,1)
    far=[rib([(100,-96),(150,-56),(168,-14)],[30,23,19]),rib([(-84,-90),(-46,-50),(-54,-4)],[32,24,20])];o+=union(far,d,1.6)
    near=[rib([(64,-92),(60,-46),(24,-12)],[33,25,20]),rib([(-112,-92),(-146,-50),(-178,-14)],[35,26,20])]
    o+=union(near+[cr([(-156,-130),(-122,-196),(0,-214),(110,-202),(152,-140),(112,-74),(0,-60),(-122,-68)],True),C2(172,-196,54),rib([(200,-186),(242,-160),(258,-204),(238,-258),(258,-296)],[32,23,16,11,7],30)],c,1.7)
    for X,Y,q in((168,-4,0),(-54,4,0),(18,-2,20),(-184,-4,24)):o+=G(P("M-20 -6Q0 -14 20 -6L17 6H-17Z",GOLD,INK,1.2)+"".join(P(f"M{j} 8a5 5 0 0 1 9 0","#f3ead8",INK,.8) for j in(-15,-5,5)),f"translate({X} {Y-12}) rotate({q})")
    o+="".join(P(f"M{a_} {b}q8 5 15 -1","none","#6f7690",1.4) for a_,b in((234,-172),(240,-186),(244,-200),(238,-216),(234,-232),(232,-246)))+"".join(P(cr(q),"none","#7d849c",1.4,.8) for q in([(-140,-120),(-128,-90),(-134,-74)],[(120,-110),(132,-90),(124,-76)],[(-96,-80),(-112,-60),(-128,-48)],[(74,-76),(74,-54),(62,-36)]))
    o+=P(cr([(134,-238),(96,-222),(84,-158),(114,-116),(150,-140),(156,-190)],True),"#c3a9b6",INK,1.6)+P(cr([(128,-222),(106,-206),(100,-160),(118,-134)]),"none","#8a7a94",1.6)
    o+=P(rib([(204,-150),(236,-134),(268,-150)],[9,8,0]),"#fffaf0",INK,1.4)+rect(216,-148,8,18,GOLD,INK,1,'transform="rotate(20 220 -139)"')+C(190,-206,7.5,"#fff",INK,1.2)+C(187,-206,3.6,"#111")+P("M180 -218q10 -8 20 2","none",INK,2)+P(cr([(206,-140),(220,-124),(232,-124)]),"none",INK,1.6)
    o+=P("M150 -240Q178 -258 208 -230L202 -212Q176 -234 150 -220Z",cl,GOLD,2.4)+"".join(C(a_,b,4,GOLD,INK,.8) for a_,b in((158,-216),(174,-222),(190,-216)))
    o+=cloth("M-108 -202C-40 -224 40 -224 88 -206L98 -96C40 -78 -50 -78 -112 -96Z",cl)+P("M-109 -110C-50 -92 40 -92 96 -110M-107 -122C-50 -104 40 -104 95 -122","none",GOLD,3)+"".join(P(f"M{a_} {b}v14l-5 8h10l-5 -8","none",GOLD,2.4) for a_,b in((-96,-94),(-64,-88),(-32,-84),(0,-82),(32,-84),(64,-90)))
    # the seat with its fighter, and the driver on the neck
    o+=at(fo_man(*b_),-20,-262,.86)+cloth("M-96 -266L-84 -206C-40 -222 20 -222 56 -208L66 -266C20 -254 -50 -254 -96 -266Z",b_[1],GOLD,14)+P(cr([(-98,-266),(-16,-254),(68,-266)]),"none",GOLD,6)
    return at(o+at(fo_man(*a),112,-206,.72),x,y,s)
@scene("foor","#1f5a6a")
def _():
    b=rect(0,0,W0,620,lg("#1c2f7c","#3a62b8","#9dbbe2"))+cloud(330,170,.95)+cloud(640,150,.8,-1)
    far=[(60,350),(200,300),(340,340),(480,400),(620,390),(760,330),(950,290)]
    b+="".join(spear(x,350,150+(i%3)*14,(-4,3,0)[i%3]) for i,x in enumerate(range(600,900,34)))+banner(690,360,190,PU,-1,70)+banner(850,330,170,OR,-1,70)
    b+=crowd((610,665,720,775,830,880),400,.62,-1,("helmet","turban"),2)
    b+=vg_ridge(far,76,2,faces=(4,))+vg_hill([(a,c+22) for a,c in far],"#f0dcb0","#dcbf86",92)
    # Alexander on his height
    b+=banner(150,520,210,RD,1,80)+crowd((140,205),620,.6,1,("helmet",),0)
    b+=at(vg_stand("#26222c",YE,"#0f0c14",vg_on(RD,"#dfe7ee","crown",front=(110,-196))),330,498,.6)
    mid=[(60,650),(200,640),(340,664),(500,690),(660,640),(800,600),(950,610)]
    b+=fo_elephant(720,632,.5,PU,(OR,RD,((40,-214),(-52,-206))),(TE,YE,((52,-216),(-44,-150))))
    b+=vg_ridge(mid,62,2,faces=(3,))+vg_hill([(a,c+18) for a,c in mid],"#cfdfe0","#9fbcc0",92)
    b+=fo_iron("#e6e1d8","#6f7788","#5b6472",.5,238,748)
    b+=fo_elephant(672,930,.74,TE,(RD,WH,((44,-216),(-56,-204))),(YE,BL,((56,-214),(-44,-150))))
    b+=fo_iron("#a8562a",None,"#4f5a78",.67,292,1080,.3)
    b+=fo_elephant(640,1266,.92,RD,(GR,YE,((44,-216),(-56,-204))),("#c98f28",PU,((56,-214),(-44,-150))))
    return b

def sc_arab(x,y,w,h,bg,seed=3):
    """a panel of tiles with scrolls and flowers"""
    r=random.Random(seed);o=rect(x,y,w,h,bg);k=0
    for Y in range(int(y)+20,int(y+h)+20,40):o+=vine(x-20+(k%2)*22,Y,x+w+22,Y,17,GOLD,64,"#8fb3e6",("#d8432f","#f3efe2","#e58aa0","#8fd0b8"),1.6);k+=1
    return clip(f"M{x} {y}h{w}v{h}h{-w}Z",o)
def sc_hex(x,y,w,h,a,b_,s=17):
    """six-sided floor tiles"""
    o=rect(x,y,w,h,a);j=0;Y=y
    while Y<y+h+s:
        X=x+(s*.87 if j%2 else 0)
        while X<x+w+s:
            o+=P("M"+"L".join(f"{X+math.sin(t*math.pi/3)*s:.1f} {Y+math.cos(t*math.pi/3)*s:.1f}" for t in range(6))+"Z","none",b_,1.2)+(flower(X,Y,4.4,b_,GOLD,6) if (j+int((X-x)/(s*1.74)))%3==0 else "");X+=s*1.74
        Y+=s*1.5;j+=1
    return clip(f"M{x} {y}h{w}v{h}h{-w}Z",o)
def sc_lattice(x,y,w,h):
    d=archp(x,y,w,h);return P(d,"#4b5f8a",GOLD,4)+clip(d,"".join(P(f"M{x+k*11-60} {y}l{h} {-h}M{x+k*11+60} {y}l{-h} {-h}","none","#dfe7ee",1.6) for k in range(-6,14)))+P(d,"none",INK,1.2)
def sc_chair(x,y,s,f):
    o=P("M-66 -52L-78 -178C-78 -206 -56 -206 -54 -232C-46 -206 -30 -206 -28 -178L-34 -52Z",GOLD,INK,1.8)+P(cr([(-56,-66),(-62,-168),(-54,-196),(-44,-168),(-44,-66)],True),"#8a2433","#7d5312",1.6)+rect(-72,-54,140,24,GOLD,INK,1.7)+vine(-66,-42,62,-42,9,"#7d1f14",40,"#7d1f14")
    for a in(-66,52):o+=P(f"M{a} -30L{a-4} 26H{a+18}L{a+13} -30Z",GOLD,INK,1.5)
    return at(o+P("M-52 0H52","none",GOLD,7)+rect(-30,16,78,14,"#8a2433",GOLD,2),x,y,s,f)
def sc_gems(p,n,w=16,s=1):
    """jewels and coins falling along a curve"""
    o=""
    for i,(a,c) in enumerate(sample(p,n)):
        a+=R.uniform(-w,w);c+=R.uniform(-w,w);k=R.choice((RD,GR,BL,"#fff6da",GOLD,GOLD,PR));z=R.uniform(6,9)*s
        o+=C(a,c,z*.8,GOLD,INK,1.3)+C(a,c,z*.4,"none","#7d5312",1) if k==GOLD else P(f"M{a:.1f} {c-z:.1f}l{z*.8:.1f} {z:.1f}l{-z*.8:.1f} {z:.1f}l{-z*.8:.1f} {-z:.1f}Z",k,INK,1.2)
    return o
def sc_tray(x,y,s=1):return G(sc_gems([(-34,-10),(0,-20),(34,-10)],9,7,.9)+P("M-50 -8H50Q38 14 0 14Q-38 14 -50 -8Z",GOLD,INK,1.8)+P("M-40 -1Q0 9 40 -1","none","#7d5312",1.6),f"translate({x} {y}) scale({s})")
def sc_babe(x,y,s):
    """a baby bound in silk from neck to feet, lying on its back, its face to us"""
    d=cr([(-104,4),(-84,-20),(-30,-34),(26,-36),(48,-22),(52,6),(44,30),(0,34),(-60,26),(-98,20)],True)
    o=cloth(d,"#fff3dc",RD,17)+clip(d,"".join(P(cr([(k,-44),(k+18,-4),(k-2,40)]),"none",INK,12)+P(cr([(k,-44),(k+18,-4),(k-2,40)]),"none",GOLD,9)+P(cr([(k,-44),(k+18,-4),(k-2,40)]),"none",RD,2) for k in(-88,-58,-28,2)))+P(d,"none",INK,1.8)
    o+=C(76,-4,31,"#fff3dc",INK,1.7)+C(78,-4,24,"#f6d9bd",INK,1.3)
    f_="".join(C(a,3,3.6,"#eb9a86",x_='opacity=".6"') for a in(-13,13))+P("M-14 -5q5 -4 9 0q-4 3 -9 0ZM5 -5q5 -4 9 0q-4 3 -9 0Z","#fff",INK,1.1)+C(-9,-5,2.2,"#111")+C(10,-5,2.2,"#111")+P("M-15 -11q5 -4 10 -1M5 -12q5 -3 10 1","none",INK,1.4)+P("M0 -2q3 4 -1 5","none",INK,1.1)+P("M-5 9q5 5 10 0","none","#c4382f",2.2)+P("M-3 -23q7 3 4 9q-3 3 -5 0","none",INK,1.6)
    return G(o+G(f_,"translate(78 -4) rotate(8)"),f"translate({x} {y}) scale({s})")
def sc_robe(x,y,robe,coat,s,f,lean,hc,beard,hands,hat="turban",m_=GOLD):return vg_p(x,y,robe,coat,hat,s,f,beard,hands,hc=hc,lean=lean,sash=GOLD,motif=m_)
@scene("shapur-child","#7c1f2c")
def _():
    X,Y=640,800
    # the garden behind the court
    b=rect(X,90,270,400,lg("#1c2f7c","#4a72c4"))+cloud(800,170,.55,-1)
    b+=vg_p(842,358,PU,YE,"turban",.7,-1,"#241914",hc=GR)+vg_p(786,374,OR,None,"turban",.7,-1,None,hc=BL)
    hl=[(640,390),(720,330),(800,300),(880,272),(930,260)];b+=vg_ridge(hl,62,2,faces=(4,))+vg_hill([(a,c+20) for a,c in hl],"#e2bd62","#c99a3e",70,.8)
    b+=cypress(690,730,430,66)+cypress(752,730,360,58)+blossom(850,740,390,seed=21,lean=-.12)+blossom(724,750,250,seed=5,c="#fff3f0")
    b+=vg_p(706,748,GR,None,"turban",.92,-1,"#4a3626",((30,-206),(-30,-96)),hc=RD)+vg_p(796,748,BL,WH,"veil",.92,-1,None,((40,-130),(-30,-96)),fem=True,hc=OR)+vg_p(866,752,RD,TE,"turban",.92,-1,None,((44,-120),(-30,-96)),hc=YE)
    b+=rect(640,652,270,10,RD,INK,1.4)+rect(640,770,270,14,RD,INK,1.4)+"".join(rect(k,640,9,140,RD,INK,1.3) for k in range(648,910,43))+"".join(P(f"M{k+9} 662L{k+43} 770M{k+43} 662L{k+9} 770","none","#7d1f14",3) for k in range(648,900,43))
    # the palace
    b+=tiles(90,90,556,Y-90,"#c4382f","#1f6f78","#f3cdb8",20)+rect(90,90,556,66,NV,GOLD,2.4)+vine(96,123,640,123,21,GOLD,74,"#e6c36a")+rect(626,90,20,Y-90,NV,GOLD,2)+vine(636,160,636,Y,8,GOLD,46,"#e6c36a")
    b+=sc_arab(140,180,446,620,NV)+rect(140,180,446,622,"none",GOLD,5)+rect(134,174,458,630,"none",INK,1.6)
    e=archp(162,Y,402,590);b+=P(e,GOLD,INK,2)
    e=archp(174,Y,378,572);wl=rect(170,200,390,620,"#fbf4e4")
    for q,fx in(((180,470),1),((546,470),-1)):wl+=G(P(rib([(0,120),(20,60),(6,10),(34,-50)],[3,3,2,1]),"#8fb3d6","none",0)+"".join(P(f"M{a} {c}q8 -10 16 0q-8 8 -16 0Z","#8fb3d6","#5d8bc4",.8) for a,c in((20,70),(-2,40),(10,8),(26,-26),(4,90),(34,-56),(20,28)))+flower(34,-56,11,"#e58aa0")+flower(4,20,10,"#5d8bc4")+flower(28,50,9,"#e58aa0"),f"translate({q[0]} {q[1]}) scale({fx*1.2} 1.2)")
    wl+=sc_lattice(222,452,56,96)+sc_lattice(448,452,56,96)+rect(170,690,390,130,"#14504f")+sc_hex(170,694,390,110,"#1f6f78","#8fd0b8",14)+rect(170,684,390,10,GOLD,INK,1.2)
    b+=clip(e,wl)+P(e,"none",INK,1.6)
    # the floor
    b+=sc_hex(90,Y,820,520,"#a9cfcb","#5f9f9f",19)+P(f"M90 {Y}H910","none",INK,2.4)+rect(90,Y-14,820,16,"#7c1f2c",GOLD,2)
    b+=flower_rug(1000,296,"#7c1f2c","#1a3277",150,700)
    # his father's throne under the hanging crown
    tx,ty=363,930
    b+=at(P("M-150 -120L-164 -238C-164 -270 -128 -262 -120 -292C-104 -270 -70 -272 -54 -300C-40 -318 -14 -318 0 -348C14 -318 40 -318 54 -300C70 -272 104 -270 120 -292C128 -262 164 -270 164 -238L150 -120Z",GOLD,INK,2.2)+P("M-134 -124L-146 -232C-112 -240 -96 -252 -60 -260C-36 -276 -16 -284 0 -304C16 -284 36 -276 60 -260C96 -252 112 -240 146 -232L134 -124Z",BL,"#7d5312",2)+vine(-134,-222,134,-222,15,GOLD,54,"#e6c36a")+vine(-60,-256,60,-256,10,GOLD,40,"#e6c36a")+rect(-176,-126,352,96,GOLD,INK,2.2)+sc_arab(-164,-104,328,62,"#8a2433")+rect(-164,-104,328,62,"none",INK,1.4)+"".join(P(f"M{a} -30L{a-6} 4H{a+22}L{a+16} -30Z",GOLD,INK,1.6) for a in(-170,154)),tx,ty,1.06)
    b+=cloth(cr([(tx-160,ty-150),(tx-60,ty-164),(tx+90,ty-166),(tx+166,ty-152),(tx+170,ty-124),(tx,ty-116),(tx-166,ty-122)],True),RD,GOLD,18)+P(cr([(tx+44,ty-186),(tx+100,ty-206),(tx+156,ty-184),(tx+158,ty-150),(tx+100,ty-138),(tx+46,ty-150)],True),TE,INK,1.7)+P(cr([(tx+54,ty-180),(tx+100,ty-196),(tx+148,ty-178)]),"none",GOLD,3)
    b+=sc_babe(tx-14,ty-178,1.4)
    b+="".join(P(cr([(tx,236),(tx+k,430),(tx+k*2.4,500)]),"none",INK,4)+P(cr([(tx,236),(tx+k,430),(tx+k*2.4,500)]),"none",GOLD,2.4) for k in(-20,20))+G(P("M-40 6Q0 18 40 6V22Q0 34 -40 22Z",GOLD,INK,1.6)+"".join(C(a,28,4,"#fff6da",INK,.8)+P(f"M{a} 33v7","none",GOLD,2)+C(a,43,3.4,RD,INK,.8) for a in(-30,-10,10,30)),f"translate({tx} 500)")+at(crown(0,0,2.3),tx,508)
    # Shahru on his golden chair, and the nobles
    b+=sc_chair(664,1050,1.24,-1)+vg_p(650,1012,WH,TE,"turban",1.32,-1,"#f7f3ea",((70,-112),(-34,-62)),True,hc=GOLD,motif=GOLD,sash=GOLD)
    b+=sc_robe(176,1100,BL,OR,1.18,1,14,RD,"#241914",((74,-176),(44,-128)))+sc_gems([(276,900),(318,880),(352,930),(376,985)],15,13)
    b+=sc_robe(846,1130,GR,RD,1.18,-1,12,YE,"#4a3626",((42,-122),(36,-104)))+sc_tray(790,994,.8)
    b+=sc_robe(300,1268,PU,YE,1.32,1,40,GR,"#8d8478",((64,-128),(44,-104)))+sc_robe(700,1268,"#c98f28",BL,1.32,-1,40,OR,"#1b1420",((62,-120),(44,-98)))
    return b+sc_gems([(430,1076),(490,1050),(560,1080)],12,20)+sc_gems([(440,1180),(500,1200),(560,1180)],12,26)

def ys_saddle(x,y,s=1,r=0):
    o=cloth(cr([(-62,-6),(0,8),(66,-8),(74,40),(66,74),(0,82),(-60,72),(-70,34)],True),RD,GOLD,18)+P(cr([(-54,2),(0,16),(56,0),(64,38),(56,64),(0,72),(-52,62),(-60,34)],True),"none",GOLD,3)
    o+=P(cr([(-56,4),(-60,-30),(-44,-38),(-24,-10),(18,-12),(38,-44),(54,-40),(52,2),(0,12)],True),"#7a3b22",INK,2)+P(cr([(-52,-26),(-42,-32),(-22,-4),(18,-6),(40,-38),(48,-36)]),"none",GOLD,3)
    return G(o+P("M-6 70V104","none",INK,5)+P("M-6 70V104","none","#c47a35",3)+P("M-18 122L-6 102L6 122Z","none",INK,6)+P("M-18 122L-6 102L6 122Z","none",GOLD,3.4),f"translate({x} {y}) rotate({r}) scale({s})")
def ys_horse():
    """the bare white water horse: black hooves, long trailing tail, water running off it"""
    c="#fdfaf4";mn="#c9d3e6";leg=lambda a,b,c_:rib([(a,40),(a+b,112),(a+c_,160),(a+c_,190)],[32,18,12,11]);hf=lambda a:P(f"M{a-12} 184L{a+12} 184L{a+18} 206L{a-15} 206Z","#1b1722",INK,1.2)
    o=feather([(-156,-22),(-214,4),(-236,90),(-222,170),(-270,206)],[12,26,28,20,2],mn,"#e9eef6",10,"#7f8fb4")+union([leg(100,6,0),leg(-96,-8,0)],"#dbe0ea",1.6)+hf(100)+hf(-96)+union([leg(140,8,6),leg(-138,-10,-4)],c,1.6)+hf(146)+hf(-142)
    bd=cr([(-172,-20),(-120,-70),(-30,-54),(70,-62),(150,-46),(182,10),(150,68),(60,76),(-40,68),(-120,84),(-178,38)],True);nk=rib([(120,-6),(178,-70),(196,-138),(228,-168)],[50,43,29,23]);hd=cr([(206,-186),(236,-192),(262,-168),(296,-128),(300,-108),(282,-100),(262,-112),(232,-130),(208,-150)],True)
    o+=union([bd,nk,hd,cr([(214,-182),(212,-214),(230,-190)],True),cr([(228,-186),(232,-216),(242,-186)],True)],c,1.8)
    for l in([(-150,-34),(-124,8),(-132,60)],[(118,-34),(98,8),(112,54)],[(168,-52),(186,-92),(204,-132)],[(-60,60),(0,56),(50,66)]):o+=P(rib(l,[.5,3,.5],8),"#a9b6cf","none",0,.8)
    for i in range(10):
        t=i/9;a=(202-80*t,-194+134*t);o+=P(rib([(a[0]+16*(1-t),a[1]),(a[0]-24,a[1]+6),(a[0]-34,a[1]+38),(a[0]-62,a[1]+48)],[8,10,7,0],10),mn if i%2 else "#e9eef6","#7f8fb4",1)
    o+="".join(C(a,b,r,"none","#b9c6dd",1.6) for a,b,r in((-128,-26,9),(-104,-4,7),(-142,6,7),(-112,26,9),(-84,-30,6),(-136,40,6),(-82,40,6),(134,-14,7),(148,14,8),(128,34,6),(150,-40,6),(-96,60,5)))
    o+=C(256,-156,7,"#fff",INK,1)+C(257,-155,5,"#111")+C(289,-117,3,"#7d5a6a")+P("M276 -104q8 -4 14 0","none",INK,1.6)
    o+=P(cr([(282,-104),(262,-138),(232,-186)]),"none",GOLD,5)+P(cr([(250,-116),(268,-128),(286,-138)]),"none",GOLD,5)
    return o+"".join(P(f"M{a} {b}q-5 9 0 13q5 -4 0 -13Z","#7fb0dc","#3b6a9c",1) for a,b in((-100,92),(-60,84),(-20,90),(30,88),(72,92),(-168,120),(286,-88),(272,-76),(-256,150)))
def ys_litter(x,y,s):
    """a golden litter with curtains, carried by two mules"""
    o=at(horse(0,0,.5,"#8a5a3c",1,GR,"#3b2016",True)[0],-200,-70,.5)+at(horse(0,0,.5,"#5c6a80",1,OR,"#2b3344",True)[0],210,-70,.5)
    o+=P("M-260 -96H280","none",INK,9)+P("M-260 -96H280","none",GOLD,5)+cloth("M-80 -90V-170H80V-90Z",PU,GOLD,18)+P("M-92 -168C-70 -210 -30 -214 0 -246C30 -214 70 -210 92 -168Z",RD,INK,2)+P("M-92 -168H92",'none',GOLD,6)+C(0,-250,8,GOLD,INK,1.4)
    return at(o+P(archp(-28,-92,56,72),NV,GOLD,3),x,y,s)
def ys_lasso(x,y,s=1):return G("".join(P(cr([(math.cos(t*.7)*(26+k*5),math.sin(t*.7)*(38+k*6)) for t in range(9)],True),"none",c,w) for k in range(3) for c,w in((INK,6),("#e6bf73",3.6))),f"translate({x} {y}) scale({s})")
@scene("yazdegerd-spring","#3a2a5a")
def _():
    b=goldsky(W0,700)+cloud(250,165,.8)+cloud(740,150,.7,-1)
    far=[(60,420),(190,330),(330,300),(480,350),(620,300),(780,240),(950,300)]
    b+=vg_plane(500,350,240,seed=11,lean=.05)
    for x,y,i in((236,474,0),(318,452,1),(402,470,2)):b+=vg_p(x,y,*COL[i+2],"turban",.72,1,"#241914" if i!=1 else None,((30,-206),(-30,-96)) if i==1 else ((44,-120),(-30,-96)),hc=COL[i][0])
    b+=vg_ridge(far,84,3,faces=(3,9))+vg_hill([(a,c+22) for a,c in far],"#d9cbe6","#b5a5cf",96)
    b+=ys_litter(500,540,.62)
    mid=[(60,640),(200,600),(340,632),(520,650),(700,610),(840,560),(950,590)]
    b+=blossom(150,640,250,seed=12,lean=.2)+vg_ridge(mid,72,2,faces=(4,))+vg_hill([(a,c+20) for a,c in mid],"#cfe3cf","#9cc4a4",86)
    # the nobles and the herdsman
    b+=vg_p(166,884,OR,TE,"turban",1.02,1,"#4a3626",((26,-208),(-30,-96)),hc=RD)+vg_p(254,850,GR,WH,"turban",1.02,1,None,((50,-150),(-30,-96)),hc=BL,motif=GOLD)
    b+=vg_p(806,716,"#8a5a3c",YE,"cap",1.1,-1,"#241914",((56,-120),(-40,-90)),hc=RD)+ys_lasso(738,606,.8)
    # the spring
    w=cr([(40,1206),(200,1184),(400,1206),(560,1222),(760,1180),(960,1130),(980,1420),(30,1420)],True)
    b+="".join(vg_crag(x,y,z,z*.7,VG[i%5],.1,1 if i==9 else 0) for i,(x,y,z) in enumerate(((100,1204,90),(180,1194,70),(250,1200,84),(330,1212,64),(410,1220,60),(500,1226,60),(590,1226,60),(670,1214,64),(745,1196,74),(815,1176,90),(885,1156,96))))
    b+=P(w,lg("#3f7fc0","#1f4f94"),INK,2)+clip(w,"".join(P(cr([(60+k*36,1180+r*22+9*math.sin(k*1.1+r*1.4)-(k-12)*2.2 if k>12 else 1180+r*22+9*math.sin(k*1.1+r*1.4)) for k in range(26)]),"none","#dfeaf3" if r%3 else "#8fc0e6",1.7) for r in range(1,9))+"".join(P(cr([(300+math.cos(t*.5)*q*2.4,1250+math.sin(t*.5)*q*.5) for t in range(13)],True),"none","#f3f8fc",2.4) for q in(26,46,68)))
    b+=at(ys_horse(),548,940,1.12)
    b+=vg_p(540,1180,"#8a2433","#c98f28","crown",1.5,1,"#3b2f2a",((84,-200),(66,-220)))
    return b+ys_saddle(672,850,.98,4)+at(arm(24,-164,84,-196,"#c98f28",16),540,1180,1.5)

def fv_sheep(x,y,s,f=1,c="#fbf6ea",hd="#5a4636",graze=False):
    o="".join(P(rib([(a,-22),(a+1,-8),(a,2)],[5,4,4]),hd,INK,1) for a in(-24,-14,16,26))
    n=15;o+=P(cr([(math.cos(i*2*math.pi/n)*42*(1.07 if i%2 else .95),-38+math.sin(i*2*math.pi/n)*23*(1.1 if i%2 else .93)) for i in range(n)],True),c,INK,1.4)+"".join(P(f"M{a} {b}q5 -6 10 0q-2 5 -6 3","none","#a8987f",1.1) for a,b in((-30,-38),(-14,-46),(4,-48),(18,-40),(-20,-28),(-2,-32),(14,-26)))+P(cr([(-38,-48),(-54,-40),(-52,-22),(-40,-22)],True),c,INK,1.2)
    h=P(cr([(-8,-12),(8,-14),(24,2),(22,10),(8,8),(-8,4)],True),hd,INK,1.2)+P(cr([(-4,-10),(-16,-6),(-12,0)],True),hd,INK,1)+C(8,-4,2,"#fff")+P(rib([(0,-12),(-10,-20),(-18,-8),(-8,-2)],[4,4,3,0]),"#c9a27a",INK,1)
    return at(o+G(h,"translate(48 -22) rotate(50)" if graze else "translate(44 -52)"),x,y,s,f)
def fv_thorns(x,y,s=1,c="#8a7a3a"):
    r=random.Random(int(x*3+y));o=""
    for k in range(9):
        a=-math.pi*(.12+.76*k/8)+r.uniform(-.08,.08);l=r.uniform(46,70);p_=[(0,0),(math.cos(a+.2)*l*.5,math.sin(a+.2)*l*.5),(math.cos(a)*l,math.sin(a)*l)];o+=P(rib(p_,[3.4,2.4,.4],8),c,INK,.8)
        for u,v in sample(p_,7)[2:]:
            for q in(-1,1):o+=P(f"M{f(u)} {f(v)}l{f(math.cos(a+q*.9)*10)} {f(math.sin(a+q*.9)*10)}","none","#3f6a35",2)
    return G(o,f"translate({x} {y}) scale({s})")
def fv_ruin():
    """the high broken gate of Farshidvard's house: tiles have fallen from the bricks, grass grows on top"""
    x,y=96,1120;d="M90 1120V452L128 430L150 462L196 440L214 476L262 466L276 500L330 494L346 540L392 548L398 596L440 612L432 690L452 720L444 1120Z"
    br="".join(P(f"M{84+(r%2)*17+c*34} {430+r*17}h34v17","none","#b07f52",1.1) for r in range(41) for c in range(12))
    o=P(d,"#e0b485",INK,2.2)+clip(d,br+clip("M90 420H300L280 520L320 560L262 600L286 660L200 640L170 700L120 690L90 740Z",tiles(80,420,300,330,TE,RD,"#f3e2c2",24))+clip("M400 1120V880L424 850L452 870V1120Z",tiles(380,840,80,290,TE,RD,"#f3e2c2",24))+"".join(P(q,"none",INK,2) for q in("M330 500l-14 40l20 30l-18 44","M432 700l-22 34l14 30l-20 40","M110 760l20 40l-14 40")))+P(d,"none",INK,2.2)
    a=archp(146,1120,226,480);o+=P(archp(132,1120,254,512),"#1a3277",INK,2)+P(archp(140,1120,238,494),"none",GOLD,3)+P(a,lg("#3a2a3a","#6b4a3f"),INK,2)
    i="M146 1040H372V1130H146Z";o+=clip(a,P("M146 1030L372 1030V1130H146Z","#9a7454",INK,1.4)+P(archp(214,1034,90,190),"#241a2a","#8a6a4a",3)+"".join(C(a_,b,3.6,"#3b2618") for a_,b in [(R.uniform(156,364),R.uniform(1046,1112)) for _ in range(34)])+"".join(P(f"M146 {k}H372","none","#5a3f3a",.8,.5) for k in range(700,1030,24)))
    o+="".join(P(rib([(a_,b),(a_+q*.4,b-h*.6),(a_+q,b-h)],[2.6,2,0],6),"#6f9a5a","#2f6239",.7) for a_,b in((140,446),(204,452),(268,480),(338,520),(396,574),(440,640)) for q,h in((-14,26),(-5,36),(6,32),(16,22)))
    for a_,b,z in((420,1136,44),(462,1130,30),(112,1140,40)):o+=P(cr([(a_-z*.5,b),(a_-z*.45,b-z*.5),(a_+z*.1,b-z*.62),(a_+z*.55,b-z*.3),(a_+z*.5,b+2)],True),"#d0a070",INK,1.6)+P(f"M{a_-z*.3} {b-z*.2}h{z*.6}","none","#9a6a44",1.2)
    return o
def fv_beggar(x,y,s):
    """Farshidvard: white hair, a torn patched shirt, bare arms, legs and feet, both hands open and empty"""
    sk="#ecc7a2";r="#a89a84";o=""
    for a in(-17,17):o+=P(rib([(a,-62),(a+1,-30),(a,8)],[12,9,7]),sk,INK,1.4)+P(cr([(a-9,4),(a+7,2),(a+24,14),(a+20,20),(a-8,18)],True),sk,INK,1.2)
    d=cr([(-36,-54),(-28,-104),(-34,-158),(-24,-184),(0,-190),(24,-184),(34,-158),(28,-104),(40,-54)],True)[:-1]+"L30 -34L22 -50L12 -26L2 -46L-8 -24L-18 -48L-28 -32Z"
    o+=P(d,r,INK,1.7)+clip(d,"".join(P(f"M{a} {b}h9M{a+4.5} {b-4}v8","none","#8a7c68",1) for a in range(-40,44,15) for b in range(-184,-24,15))+rect(6,-90,24,26,"#8a5a3c",INK,1,'transform="rotate(8 18 -77)"')+rect(-32,-146,20,22,"#5f7a86",INK,1,'transform="rotate(-9 -22 -135)"')+"".join(P(q,"none","#fbf0dc",1.4) for q in("M7 -92l3 5M14 -92l3 5M21 -91l3 5M8 -62l3 -5M18 -61l3 -5","M-31 -146l3 4M-22 -148l3 4M-30 -124l3 -4M-20 -126l3 -4")))+P(d,"none",INK,1.7)
    o+=P(cr([(-30,-106),(0,-98),(30,-106)]),"none",INK,6)+P(cr([(-30,-106),(0,-98),(30,-106)]),"none","#c9a86a",3.4)+P("M4 -98l8 26M0 -98l-3 22","none","#c9a86a",3)
    def hand(a,b,q):return G(P("M-7 6C-9 -4 -6 -10 0 -11L5 -10C10 -6 9 4 6 8Z",sk,INK,1.2)+"".join(P(rib([(c,-9),(c*1.7,-18),(c*2.1,-26)],[2.7,2.4,1.4],5),sk,INK,1) for c in(-5,-1.6,2,5.4))+P(rib([(7,0),(14,-5),(17,-13)],[3,2.6,1.6],5),sk,INK,1),f"translate({a} {b}) rotate({q}) scale(1.15)")
    def lm(a,b,hx,hy,bend):
        z=arm(a,b,hx,hy,sk,10,sk,bend,False);ex,ey=a+(hx-a)*.42,b+(hy-b)*.42+13
        return z+P(rib([(a,b),((a+ex)/2,(b+ey)/2+3),(ex,ey)],[17,16,15],8),r,INK,1.5)
    o=lm(-24,-164,-84,-138,-1)+hand(-92,-143,-50)+o+P(rib([(1,-184),(2,-204)],[8,8],4),sk,INK,1.1)
    o+="".join(P(rib([(a,-240),(a+q,-228),(a+q*.7,-212)],[2,5,1],8),"#e6e0d6",INK,1.1) for a,q in((-14,-4),(18,3)))+face(2,-226,1.12,skin=sk,beard="#f1ece2",hair="#8d8478")+P("M6 -238q6 -4 12 2M-8 -238q5 -5 9 -1","none","#8d8478",2)
    return at(o+lm(24,-164,86,-140,1)+hand(94,-145,50),x,y,s)
def fv_cutter(x,y,s):
    """the man of the thorns with his axe raised"""
    o=arm(-24,-164,52,-222,"#7d6a50",16,"#ecc7a2",-1)+G(P("M-5 44V-66H5V44Z","#a8743f",INK,1.5)+P(cr([(-6,-68),(26,-78),(40,-60),(36,-34),(8,-46),(-6,-46)],True),"#c5cfd8",INK,1.7),"translate(60 -230) rotate(28)")
    o+=shoe(-14)+shoe(18)+body("#b58a4a",None,False,"#7d5a2a","#ecc7a2",RD)+vg_folds("#b58a4a",False)+bust(-190,"cap","#241914",False,"#ecc7a2",GR)
    return at(o+arm(24,-164,66,-212,"#b58a4a",16,"#ecc7a2",1),x,y,s)
@scene("farshidvard","#2f5a3a")
def _():
    b=rect(0,0,W0,640,lg("#3b3f86","#c07f9a","#f4cf94"))+cloud(300,170,.9)+cloud(690,150,.75,-1)
    far=[(60,330),(220,300),(400,330),(560,300),(720,250),(840,270),(950,240)]
    b+=vg_plane(480,330,210,seed=8,lean=.1)+vg_ridge(far,80,3,faces=(5,10))+vg_hill([(a,c+22) for a,c in far],"#ecd3a4","#d6b377",100)
    for i,(x,y) in enumerate(((330,420),(420,396),(420,450),(510,424),(850,320),(790,352),(846,396),(520,484),(450,520))):b+=fv_sheep(x,y,.62 if y<440 else .72,-1 if i%2 else 1,"#fbf6ea" if i%4 else "#8a6a4e","#5a4636" if i%4 else "#3b2a20",i%3==1)
    b+=fv_thorns(790,526,1.35)+fv_cutter(652,540,.92)+fv_thorns(562,552,1)+fv_thorns(738,570,1.1)+fv_thorns(850,566,1.2)
    mid=[(60,700),(260,640),(440,600),(600,606),(760,590),(880,560),(950,580)]
    b+=vg_ridge(mid,66,2,faces=(7,))+vg_hill([(a,c+20) for a,c in mid],"#d3e2bd","#a3c08c",88,avoid=lambda x,y:x<460 and y<1150)
    b+=blossom(856,850,290,seed=31,lean=-.1)+fv_ruin()
    r=vg_on(RD,BL,"crown",beard="#241914",front=(104,-150),back=(-70,-120),mane="#3b2016")
    r+=G(P("M-6 -14L-10 -128Q0 -136 10 -128L6 -14Z",GOLD,INK,1.6)+vine(0,-20,0,-122,5,"#7d1f14",30,"#7d1f14")+P("M-18 -14H18V-4H-18Z",GOLD,INK,1.4)+rect(-5,-4,10,28,"#8a2433",INK,1.3)+C(0,26,7,GOLD,INK,1.2),"translate(-10 -78) rotate(236)")+P("M66 78L56 108H88Z","none",INK,7)+P("M66 78L56 108H88Z","none",GOLD,4.4)
    b+=at(vg_stand("#a8562a",TE,"#3b2016",r),664,1046,.96,-1)
    return b+fv_beggar(268,1250,1.5)+"".join(tuft(x,y,1.5) for x,y in((460,1270),(560,1292),(850,1290)))+vg_crag(150,1296,80,56,VG[2],.1)+vg_crag(860,1300,90,40,VG[1],-.1)

bk_sun=sunny
def bk_khaqan(x,y,s,f):
    """the Khaqan, just out of sleep, half up from his cushions with both hands thrown up"""
    o=P(rib([(-10,-40),(-84,-34),(-150,-14)],[34,28,15]),GR,INK,1.6)+P(cr([(-146,-30),(-138,2),(-172,8),(-196,-4),(-184,-18)],True),WH,INK,1.5)+P(rib([(14,-44),(-20,-78),(-66,-10)],[33,27,15]),mix(GR,"#ffffff",.12),INK,1.6)+P(cr([(-52,-24),(-54,8),(-82,14),(-104,4),(-90,-12)],True),WH,INK,1.5)
    d=cr([(-34,-96),(34,-94),(56,-40),(66,0),(0,10),(-30,-4),(-54,-40)],True);o+=cloth(d,PU,YE,20)+kr_line([(14,-70),(22,-40),(28,-4)])+kr_line([(-8,-70),(-14,-40),(-10,-2)])
    t=kr_top(PU,"cap","#241914",(92,-222),(-96,-214),YE,sash=OR,bend=(-1,1),hc=OR,tilt=-10,turn=-1)
    t+=G(P("M4 -286V-306","none",INK,4)+C(4,-306,6,RD,INK,1.2),"rotate(-10 4 -210)")
    return at(o+G(t,"rotate(10 0 -80)"),x,y,s,f)
def bk_sleeper(x,y,s,f):
    """a watchman asleep on the ground, his cheek in his hand"""
    lid=P("M-8 -5H16V4H-8Z","#f6d9bd","none",0)+P("M-6 0Q-2 4 3 0M7 0Q11 3.6 14.5 -.4","none","#241914",1.8)
    return fig(x,y,OR,TE,"cap",s,f,None,((58,-84),(-40,-60)),True,hc=RD,tilt=24)+at(G(G(lid,"translate(2 -178) scale(1.12)"),"rotate(24 2 -150)"),x,y,s,f)+at(arm2(24,-116,34,-140,TE,"#f6d9bd",1),x,y,s,f)
def bk_cushion(x,y,w,h,c,r=0):return G(cloth(cr([(-w/2,-h*.42),(0,-h*.52),(w/2,-h*.42),(w*.46,0),(w/2,h*.42),(0,h*.5),(-w/2,h*.42),(-w*.46,0)],True),c,GOLD,18)+"".join(C(a*w*.51,e*h*.44,5,GOLD,INK,1.1) for a in(-1,1) for e in(-1,1)),f"translate({x} {y}) rotate({r})")
@scene("bahram-khaqan","#1f4a7a")
def _():
    b=rect(0,0,W0,760,lg("#7f86c4","#f0a98c","#fbe3a0"))+bk_sun(664,312,64)+cloud(560,160,.75,1,"#fdeee0","#c9708a")
    ridge=[(40,560),(180,500),(330,470),(500,500),(640,470),(780,430),(960,410)]
    b+=banner(876,470,250,TE,-1,84)
    for x,y,c,d in((146,644,GR,YE),(256,664,PU,None)):b+=kr_horn(x+20,y-190,-66,236,1)+fig(x,y,c,d,"helmet",.86,1,"#241914" if d else None,((44,-236),(30,-196)),tilt=-14)
    b+=crest(ridge[3:],78,2)
    b+=kr_sheet([(30,560),(180,520),(330,540),(560,590),(760,540),(970,500)],("#f3dfb0","#e6c98f"))
    b+=at(kr_ride(RD,BL,"#f3ece0",BL,"crownhelm","#1b1420",(112,-216),(40,-120),mane="#c9bfb4",run=True,dap="#c3bccb",quiver=PU,tilt=4),380,650,.86)
    b+=at(sword(0,0,0),478,466,.8,1,38)
    b+=crest([(20,880),(180,850),(330,836),(480,850),(640,800),(800,740),(980,700)],84,2)
    b+=kr_sheet([(20,930),(180,890),(330,884),(480,900),(640,850),(800,800),(980,760)],("#d5e3ce","#bcd3b4"))+grass(100,900,920,1300,big=9,avoid=lambda x,y:y<930 and x<650)
    b+=tent(768,1010,.76,RD,YE)+flower_rug(1050,230,"#1f3a8a","#7c1f2c",120,560)
    b+=bk_cushion(210,1100,130,90,OR,-8)+bk_cushion(236,1170,150,84,TE,6)
    b+=bk_khaqan(400,1226,1.5,-1)
    b+=spear(650,1262,230,8)+bk_sleeper(800,1220,1.1,-1)+at(ewer(0,0,1.1,RD),716,1290,1,1,82)+P(cr([(640,1296),(660,1284),(690,1288),(676,1302)],True),"#8a2433",INK,1)+fruit(600,1130,.9)
    return b

def pz_pillar(x,y,h,w=104):
    """the boundary pillar of cut stone with a tiled band and a little dome"""
    o=P(f"M{x-w*.9} {y}L{x-w*.72} {y-34}H{x+w*.72}L{x+w*.9} {y}Z","#c9b394",INK,2)+P(f"M{x-w*.66} {y-34}V{y-62}H{x+w*.66}V{y-34}Z","#e2cfae",INK,1.8)
    d=f"M{x-w/2} {y-62}L{x-w*.42} {y-h}H{x+w*.42}L{x+w/2} {y-62}Z";o+=P(d,lg("#f3e6cb","#d8bf97",x2=1,y2=0),INK,2)
    o+=clip(d,"".join(P(f"M{x-w+(r%2)*22+k*44} {y-62-r*26}h44v-26","none","#a98a5f",1.3) for r in range(int(h/26)+1) for k in range(6))+rect(x-w,y-h*.62,w*2,h*.2,"#1f3a8a",GOLD,3)+vine(x-w,y-h*.52,x+w,y-h*.52,24,GOLD,70,"#e6c36a"))+P(d,"none",INK,2)
    o+=tiles(x-w*.52,y-h-30,w*1.04,30,TE,RD,"#f3e2c2",22)+P(f"M{x-w*.6} {y-h-30}H{x+w*.6}V{y-h-42}H{x-w*.6}Z",GOLD,INK,1.6)
    return o+P(cr([(x-w*.42,y-h-42),(x-w*.44,y-h-76),(x,y-h-124),(x+w*.44,y-h-76),(x+w*.42,y-h-42)]),"#1f8a94",INK,2)+"".join(P(cr([(x+k*w*.2,y-h-42),(x+k*w*.22,y-h-76),(x,y-h-122)]),"none","#dff0ea",1.4) for k in(-1,0,1))+P(f"M{x} {y-h-122}V{y-h-150}","none",GOLD,4)+C(x,y-h-140,6,GOLD,INK,1.2)
def pz_treaty(x,y,s=1,r=0):
    """the old treaty, spread out on the point of a spear, shining like the sun"""
    o=C(0,0,118,"#fff3c0",x_='opacity=".35"')+"".join(P(rib([(math.cos(a)*72,math.sin(a)*72),(math.cos(a)*(118 if i%2 else 98),math.sin(a)*(118 if i%2 else 98))],[5,0],4),GOLD,"none",0,.9) for i,a in enumerate([k*math.pi/12 for k in range(24)]))
    o+=P(cr([(-44,-50),(0,-56),(44,-48),(40,0),(46,52),(0,46),(-44,54),(-38,0)],True),"#fff8e4",INK,2)+"".join(P(f"M-28 {-32+k*12}q7 -6 14 0t14 0t14 0t12 0","none","#3b2016",2.2) for k in range(5))+C(0,38,7,RD,INK,1.2)
    for Y in(-54,54):o+=rect(-54,Y-6,108,12,GOLD,INK,1.6)+C(-56,Y,7,RD,INK,1.2)+C(56,Y,7,RD,INK,1.2)
    return G(o+P("M-9 -58L0 -104L9 -58Z","#dfe7ee",INK,1.6),f"translate({x} {y}) rotate({r}) scale({s})")
def pz_river(q,w):
    o=P(rib(q,w,50),lg("#cfdde8","#8fa9c4"),"#4b5f74",2);s=sample(q,44);N=normals(s)
    for k in(-.8,-.55,-.3,-.05,.2,.45,.7):o+=P(cr([(a+N[i][0]*lerpw(w,i/44)*k+3*math.sin(i*1.4+k*9),b+N[i][1]*lerpw(w,i/44)*k+3*math.cos(i*1.7+k*5)) for i,(a,b) in enumerate(s)]),"none","#5d7da3" if k!=-.05 else "#f4f9fc",1.5)
    for i in range(0,45,1):
        for e in(1,-1):
            W=lerpw(w,i/44)+6;z=14+W*.32;o+=lump(s[i][0]+N[i][0]*e*W+R.uniform(-5,5),s[i][1]+N[i][1]*e*W+8,z*R.uniform(.8,1.3),z*R.uniform(.5,.9),R.choice(CORAL)[:3])
    return o
@scene("piruz","#2f5a3a")
def _():
    b=rect(0,0,W0,700,lg("#1f3a8a","#5b8bc9","#cfe3ee"))+cloud(250,170,.7,1)
    top=[(40,440),(180,400),(340,420),(500,380),(660,400),(820,350),(970,380)]
    for x,h,c,q in((690,240,OR,-1),(740,250,RD,1),(888,250,YE,-1)):b+=banner(x,420,h,c,q,78)
    b+=peek((640,712,790,868),292,.56,1,("cap","turban","cap"),-1)
    b+=crest(top,82,2)+kr_sheet([(30,520),(200,470),(400,490),(600,450),(800,440),(980,470)],("#f0dcc0","#e3d3a8","#cfd6a2"))+grass(100,540,920,1300,"#8f9a5a","#6f7f45",46,9)
    b+=pz_river([(1000,560),(760,600),(600,700),(420,780),(300,900),(120,960),(-20,1000)],[26,30,36,44,54,60,64])
    b+=blossom(850,600,250,seed=8)
    b+=at(P("M150 -216L206 -430","none",INK,8)+P("M150 -216L206 -430","none","#c98f28",5)+kr_ride(TE,OR,"#8a5a3c",YE,"cap","#241914",(150,-226),(60,-120),mane="#3b2016",hc=RD,quiver=RD),300,582,.8)+pz_treaty(466,226,.84,6)
    b+=pz_pillar(206,1226,306,112)
    b+=at(kr_mace(140,-216,58)+kr_ride(PU,RD,"#26222d",RD,"crown","#241914",(140,-216),(66,-110),mane="#0f0c14",motif="#f6dc8b",quiver=TE,brow=1),646,1086,.98,-1)
    return b

@scene("nushzad","#14504f")
def _():
    b=rect(0,0,W0,700,lg("#5a4a6a","#b98a6a","#ecd2a0"))
    top=[(40,470),(170,430),(330,452),(480,520),(620,500),(800,410),(970,430)]
    b+="".join(kr_dust(x,y,s,f) for x,y,s,f in((470,330,1.15,1),(700,250,.8,-1),(330,210,.8,1)))
    b+="".join(kr_crossflag(x,470,h,c) for x,h,c in((120,290,BL),(270,250,RD)))+"".join(banner(x,440,h,c,-1,84) for x,h,c in((880,270,GR),(760,230,PU)))
    b+="".join(spear(x,460,l,r) for x,l,r in((210,190,-4),(350,170,4),(820,170,3)))
    for x,y in((170,356),(250,372),(340,392)):b+=at(kr_top((BL,PR,GR)[x%3],"roman",None,(60,-110),None),x,y+80,.6)
    b+=peek((738,806,876),346,.58,2,("helmet",),-1)
    b+=crest(top,80,2,CORAL[4:]+CORAL[:2]+CORAL[4:5])+kr_sheet([(30,550),(200,520),(480,590),(700,570),(980,500)],("#f0dcb4","#e6c998","#dcbb86"))+grass(100,620,920,1300,"#b0935a","#94794a",50,6)
    b+="".join(kr_dust(x,y,s,f) for x,y,s,f in((180,700,.7,1),(800,1010,.8,-1)))
    b+=at(kr_ride("#a9b4c6","#5a3a2a","#a8673f",TE,"helmet","#f7f3ea",(118,-232),(70,-112),mane="#4a2a1a",mail=True,quiver=None,hair="#6b6258",tilt=-4),684,700,.86,-1)
    b+=at(kr_mace(-92,-120,-24,.95)+kr_ride(BL,RD,"#fbf7ef",RD,"roman",None,(100,-110),(-92,-124),mane="#c3cbdc",dap="#cfd4e2",motif=WH,sash=GOLD),356,1094,.98)
    b+=crest([(690,1262),(810,1220),(980,1150)],80,2,CORAL[4:]+CORAL[:2])+iris(640,1284,1.2,RD)+iris(800,1090,.9,"#f0b43c")
    return b

def kh_dragonflag(x,y,h):
    """the blue banner with the dragon"""
    return banner(x,y,h,"#1f3a8a",-1,120)+at(P(rib([(-46,14),(-30,-8),(-10,10),(10,-10),(28,4)],[0,6,8,8,6],24),"#e6bf73",INK,1.2)+P(cr([(24,-6),(44,-10),(58,0),(44,4),(56,12),(38,14),(24,10)],True),"#e6bf73",INK,1.2)+C(38,-3,2.4,RD)+flame([(58,4),(70,2),(80,6)],4),x-70,y-h+36,.9,-1)
@scene("khosrow-hormozd","#7a2a4a")
def _():
    b=rect(0,0,W0,700,lg("#3f8f9a","#8fcac4","#e3f0df"))+cloud(480,170,.9,1)
    top=[(40,400),(180,370),(340,396),(500,430),(660,396),(820,350),(970,380)]
    b+="".join(banner(x,390,h,c,q,84) for x,h,c,q in((112,250,RD,1),(236,220,YE,1)))+kh_dragonflag(884,370,250)+banner(700,380,210,PU,1,78)
    b+=peek((136,220,310),288,.56,1,("helmet","turban"),1)+peek((700,790,880),268,.56,4,("helmet","cap"),-1)
    b+=crest(top,72,2)+kr_sheet([(30,470),(200,440),(400,470),(600,470),(800,430),(980,440)],("#f3e3c4","#e6d0a0"))+cypress(530,640,190)+blossom(610,660,170,seed=12)
    q=[(420,420),(330,470)]
    b+=at(kr_top(TE,"helmet","#241914",None,(-84,-120),YE,hc=RD),196,712,.98)
    b+=at(kr_top(OR,"cap","#241914",(116,-210),(-70,-130),YE,hc=GR,sash=RD),776,700,.92,-1)
    b+="".join(P(cr([(846+math.cos(t*.8)*(20+k*6),606+math.sin(t*.8)*(32+k*7)) for t in range(8)],True),"none",c,w) for k in range(3) for c,w in((INK,7),("#e6bf73",4)))
    b+=crest([(20,740),(150,720),(320,748),(500,760),(680,748),(840,720),(980,736)],80,2)
    b+=kr_sheet([(20,800),(180,776),(340,800),(500,812),(660,800),(830,776),(980,790)],("#dcd6ea","#d3e0e0","#bcd3b4"))+grass(100,830,920,1190,"#8f9f86","#6f8a6c",44,6)
    b+=brook([(980,1262),(760,1250),(500,1268),(260,1250),(20,1264)],38)
    b+=at(kr_ride("#e8b84a",PU,"#f8f1de",RD,"crown",None,(112,-132),(66,-112),mane="#d9cba8",motif=RD,sash=TE),272,1044,.73)
    ba=P(rib([(-34,-190),(4,-140),(44,-94)],[7,8,7],12),"#1b1720",INK,1.2)
    b+=at(sword(118,-206,26,1.1)+kr_ride("#fbf7ef",RD,"#fbf8f2",GR,"helmet","#1b1420",(118,-210),(70,-112),mane="#17131d",patches="#1f1a26",motif="#c9c3d6",sash="#1b1720",over=ba,brow=1),728,1044,.73,-1)
    b+=kr_rope([(669,508),(600,452),(510,470),(420,560),(330,710),(284,842)])+kr_rope([(250,844),(263,854),(284,856),(307,844)],5)
    b+=at(arm2(32,-172,122,-150,TE,"#f6d9bd",1),196,712,.98)+sword(326,564,72,1.1)
    return b

def ks_wing(x,y,a0,a1,l,s=1):
    """a wing of many colours, spread upwards; angles in degrees"""
    n=9;o="";cs=[("#2b4fa0","#8fb3e6"),("#3f8a5a","#cfe39a"),("#c4382f","#f3a98f"),("#5b8bc9","#dfeaf3"),("#d9a93a","#fbedc4")]
    for k in range(n):
        u=k/(n-1);a=math.radians(a0+(a1-a0)*u);L=l*(1-.5*u);c,d=cs[k%5];T=lambda r,t:(x+math.cos(a+t*s)*r,y+math.sin(a+t*s)*r)
        q=[T(10,0),T(L*.45,-.1),T(L*.8,.02),T(L,.16)];o+=P(rib(q,[7,15,13,0],20),c,INK,1.4)+P(rib(q,[2,8,6,0],20),d,"none",0,.85)+P(cr(sample(q,12)),"none","#fff6da",1.3)
    for rr,c in((.52,"#f0c25a"),(.38,"#e58aa0"),(.24,"#8fb3e6")):
        for k in range(n):
            u=k/(n-1);a=math.radians(a0+(a1-a0)*u);L=l*rr*(1-.3*u);o+=G(P("M-20 -11C0 -15 18 -10 24 0C18 10 0 15 -20 11Z",c,INK,1.1)+P("M-12 0H16","none",INK,.8,.6),f"translate({f(x+math.cos(a)*L)} {f(y+math.sin(a)*L)}) rotate({f(math.degrees(a))}) scale({l/260:.2f})")
    return o
@scene("khosrow-rome","#5a2a52")
def _():
    b=goldsky(W0,520)+cloud(620,150,.8,-1)
    b+=blossom(150,330,220,seed=5)
    b+=crest([(30,330),(200,300),(360,330),(520,330),(700,280),(860,230),(980,220)],104,3)
    b+=kr_sheet([(20,470),(200,430),(420,460),(640,430),(980,360)],("#e3dccb","#d9d3c4","#cdd3bd"))+grass(120,500,900,1300,"#a59d84","#8a8a6c",50,3)
    b+=crest([(968,330),(930,480),(916,620),(940,780),(960,900)],96,2,CORAL[2:]+CORAL[:2],-118)
    b+=crest([(40,470),(76,600),(70,720)],84,2,None,-50)
    w=ks_wing(-26,-176,-112,-186,262,-1)+ks_wing(18,-180,-68,6,240,1)
    b+=at(kr_ride(GR,"#a9cf8f","#fdfbf5",GR,"diadem",None,None,(64,-112),mane="#c3cbdc",dap="#bcd0ea",behind=w,motif="#f6dc8b",sash=GOLD,turn=-1,tilt=-6),408,560,.96,-1)
    b+=at(kr_foot("#e8b84a",PU,"crown",None,(108,-258),(-70,-150),((14,-60),(70,-64),(58,10)),((-10,-60),(-20,0),(-46,66)),(0,20),motif=RD,tilt=-14),604,700,.96,-1)
    b+=at(arm2(32,-172,-86,-128,GR,"#f6d9bd",-1),408,560,.96,-1)
    b+=peek((846,),800,.74,3,("helmet",),-1)
    b+=crest([(60,900),(200,850),(360,812),(520,800),(640,830),(760,900),(980,960)],92,2,CORAL[3:]+CORAL[:3])
    b+=kr_sheet([(20,1000),(200,930),(360,890),(520,880),(660,910),(780,970),(980,1040)],("#cddbc0","#a9c49a"))+grass(100,960,920,1300,big=8)
    b+=at(steed("#a8532f",TE,"#3b1a10")+P(cr([(-52,-66),(-44,-92),(0,-76),(50,-84),(66,-104),(80,-72)],True),"#7a3b22",INK,1.6),314,1110,.86)
    b+=crest([(60,1270),(200,1240),(330,1270)],70,2)
    ba=P(rib([(-34,-190),(4,-140),(44,-94)],[7,8,7],12),"#1b1720",INK,1.2)
    b+=at(sword(-88,-112,-24,1.05)+kr_foot("#fbf7ef",RD,"helmet","#1b1420",(24,-216),(-88,-116),motif="#c9c3d6",sash="#1b1720",over=ba,tilt=-14),690,1140,1.3,-1)
    return b
