# more.py — one painting for each of the other stories: @scene(story id, colour of the border).
from scenes import *
SK2="#f3cfa9";WH="#fbf0dc";YE="#f0c25a";PK="#e39f8f";DK="#2a2233";NV="#22305e"
COL=[(GR,"#e6bf73"),(OR,TE),(BL,RD),(PU,YE),(RD,BL),(TE,OR),("#c98f28",PR),(PR,GR)]
def p(x,y,robe,coat=None,hat="turban",s=1.0,f=1,beard=None,hands=((44,-120),(-30,-96)),seated=False,fem=False,hc="#c4382f",**k):
    if fem:k.setdefault("motif",WH);k.setdefault("step",14)
    return at(person(robe,coat,hat=hat,beard=beard,hands=hands,seated=seated,female=fem,hatc=hc,**k),x,y,s,f)
def m(x,y,s,f,robe,trous,col="#2b2630",cl=RD,hat="helmet",**k):return at(mounted(robe,trous,col,cl,hat,**k),x,y,s,f)
def crowd(xs,y,s=.8,f=1,hats=("turban",),start=0,dy=14,hands=((38,-112),(-30,-96))):
    o=""
    for i,x in enumerate(xs):
        c,d=COL[(i+start)%8];h=hats[i%len(hats)];fem=h=="veil"
        o+=p(x,y+(i%2)*dy,c,None if i%3==0 else d,h,s,f,None if fem or i%2 else "#241914",hands,hc=COL[(i+start+3)%8][0],fem=fem)
    return o
def rostam(x,y,s,f=1,front=(60,-120),back=(-34,-96),seated=False,beard="#7a3a1c"):
    top=-142 if seated else -190
    o=person(GR,None,hat="leopard",beard=beard,seated=seated,hands=(front,back),skin=SK2,step=15)
    t=cr([(-36,top+20),(-20,top+6),(20,top+6),(36,top+20),(32,top+86),(44,top+138),(-42,top+138),(-32,top+86)],True)
    o+=tiger(t)+P(cr([(-32,top+84),(0,top+90),(32,top+84),(32,top+97),(0,top+103),(-32,top+97)],True),TE,GOLD,1.4)+P(rib([(1,top+6),(2,top-12)],[9,8],4),SK2,INK,1)+face(2,top-36,1.12,skin=SK2,beard=beard)+leopard(3,top-52,1.12)
    fr=(front[0],front[1]+(48 if seated and front[1]<-60 else 0));return at(o+arm(24,top+26,*fr,GR,16,SK2,1),x,y,s,f)
SKY={"gold":lambda h:goldsky(W0,h),"day":lambda h:rect(0,0,W0,h,lg("#2a52a8","#8fb3e6")),"dusk":lambda h:rect(0,0,W0,h,lg("#7a3f6f","#e39f6f","#f6e2a4")),"night":nightsky}
def land(sky="gold",ridge=((60,500),(220,400),(380,460),(540,370),(700,430),(840,340),(950,400)),g=760,gc=("#cfe2b4","#9dc08c"),pal=None,clouds=True,size=108,step=60,depth=None):
    b=SKY[sky](g)
    if clouds:b+=cloud(R.uniform(240,320),R.uniform(170,220),1)+cloud(R.uniform(620,720),R.uniform(160,240),.8,-1)
    d=depth or g+70-min(y for _,y in ridge);return b+rocks(list(ridge),d,size,pal,max(4,int(d/52)))+ground(g,*gc,step)
NIGHT=[("#c9c3e6","#7f78b8","#4d477f"),("#b9d3e6","#6a93bd","#3d648f"),("#e6c9d6","#a5799d","#6b4569")]
SNOW=[("#ffffff","#d5e2ef","#8ba6c2"),("#f6f3fb","#cfc9e4","#8f88b5"),("#fbfdff","#dfe9f2","#9db4c9")]
def hall(floor=700,kind="iwan",a=TE,b_=RD,bg="#f6e7cc",sky="day"):
    """a palace room with one wide arch open to a garden, or a curtained wall"""
    o=room(floor,False,a,b_,bg)
    if kind=="iwan":
        d=archp(200,floor-56,600,470);o=o.replace("","",0)+P(d,GOLD,INK,2);e=archp(214,floor-60,572,448)
        o+=clip(e,(nightsky(floor) if sky=="night" else rect(200,150,600,600,lg("#17306f","#8fb3e6"))+cloud(330,floor-350,.7)+cloud(600,floor-300,.6,-1))+rect(200,floor-170,600,130,"#a9cb95")+cypress(290,floor-90,230)+cypress(710,floor-90,230)+blossom(400,floor-80,230,seed=floor%7+3)+blossom(610,floor-80,220,seed=11,c="#fff3f0")+field(220,floor-120,790,floor-60,44,.7))+P(e,"none",INK,1.5)
    elif kind=="curtain":
        for x,f_ in((90,1),(910,-1)):
            o+=G(cloth(cr([(0,152),(210,152),(170,330),(90,470),(60,floor-60),(0,floor-60)],True),RD,GOLD,24)+P(rib([(64,470),(100,480),(120,440)],[9,9,6]),GOLD,INK,1.2),f"translate({x} 0) scale({f_} 1)")
        d=archp(380,floor-54,240,360);o+=P(d,GOLD,INK,2)+P(archp(392,floor-58,216,340),NV,INK,1.4)+vine(404,floor-190,596,floor-190,20,GOLD,64,"#e6c36a")
    return o
def king(x=500,y=742,robe="#8a2433",coat="#c98f28",c=TE,beard="#4a3626",s=1.1,fem=False,hands=((64,-96),(-54,-70))):
    return at(throne(208,216,c),x,y)+p(x,y-38,robe,coat,"crown" if not fem else "diadem",s,1,None if fem else beard,hands,True,fem)
def lion(x,y,s=1,f=1,open_=False):
    c="#e0a445";o=P(rib([(-120,-90),(-170,-120),(-190,-70),(-168,-40)],[7,6,6,9]),c,INK,1.4)+C(-166,-38,12,"#7a3b22",INK,1.2)
    o+=union([rib([(70,-70),(96,-30),(84,0)],[24,15,11]),rib([(-94,-70),(-70,-30),(-92,0)],[27,16,11]),cr([(-130,-80),(-100,-122),(0,-118),(80,-128),(104,-84),(60,-50),(-40,-54),(-110,-44)],True),rib([(50,-70),(56,-30),(40,2)],[24,15,11]),rib([(-110,-70),(-104,-28),(-126,2)],[27,16,11])],c,1.6)
    for X in(92,48,-84,-118):
        for k in(-6,2,10):o+=P(f"M{X+k} -2v8","none",INK,1.1)
    for i in range(22):
        a=i/22*2*math.pi;o+=P(rib([(100+math.cos(a)*24,-138+math.sin(a)*26),(100+math.cos(a)*48,-138+math.sin(a)*50),(100+math.cos(a+.25)*66,-138+math.sin(a+.25)*66)],[13,12,0],8),"#a8562a" if i%2 else "#c47a35",INK,1)
    o+=C(100,-138,40,c,INK,1.5)+C(76,-172,9,c,INK,1.2)+C(122,-174,9,c,INK,1.2)+P(cr([(104,-138),(140,-140),(152,-124),(138,-108),(106,-108)],True),"#f3d9a8",INK,1.3)+P("M138 -140l16 4l-8 10Z","#5a3620",INK,1)
    if open_:o+=P("M112 -118Q134 -112 148 -122Q142 -92 118 -96Z","#c4382f",INK,1.2)+P("M120 -117l4 9l4 -9M136 -119l3 9l4 -10","#fff",INK,.8)
    else:o+=P("M112 -116Q132 -108 146 -118","none",INK,1.4)
    for X in(98,122):o+=C(X,-148,6,"#fff",INK,1)+C(X+2,-148,2.8,"#111")
    return at(o,x,y,s,f)
def elephant(x,y,s=1,f=1,cl=RD,top=""):
    c="#b7bccb";o=P(rib([(-150,-150),(-172,-110),(-164,-70)],[5,4,3]),c,INK,1.3)
    o+=union([rib([(96,-90),(100,-40),(96,0)],[28,24,24]),rib([(-96,-90),(-86,-40),(-90,0)],[30,24,24]),cr([(-152,-130),(-120,-196),(0,-212),(110,-200),(150,-140),(110,-74),(0,-62),(-120,-70)],True),rib([(64,-90),(60,-40),(56,2)],[28,24,24]),rib([(-122,-90),(-126,-40),(-130,2)],[30,24,24]),C2(168,-190,54),rib([(196,-176),(232,-130),(226,-70),(256,-40),(272,-60)],[30,22,16,11,7])],c,1.6)
    for X in(96,56,-90,-130):o+="".join(P(f"M{X-14+k*10} -1a5 5 0 0 1 9 0","#f3ead8",INK,.8) for k in range(3))
    o+=P(cr([(130,-232),(96,-214),(92,-150),(124,-128),(148,-168)],True),"#a4aabc",INK,1.5)+P(rib([(196,-146),(224,-128),(256,-134)],[8,7,0]),"#fffaf0",INK,1.2)+C(184,-198,6,"#fff",INK,1)+C(186,-198,3,"#111")+P("M150 -238Q176 -254 204 -226L198 -210Q174 -230 150 -218Z",RD,GOLD,2)
    o+=cloth("M-100 -200C-40 -222 40 -222 84 -204L92 -100C40 -84 -50 -84 -106 -100Z",cl)+P("M-104 -112C-50 -96 40 -96 91 -112","none",GOLD,4)
    return at(o+top,x,y,s,f)
def C2(x,y,r):return f"M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z"
def castle(x,y,w,h,a=TE,b_=RD,win=(),door=True,top=BL):
    o=""
    for X in(x-18,x+w-44):o+=tiles(X,y-h-50,62,h+50,b_,a,"#ecd2a6",22)+merlons(X,y-h-50,62,top,20)
    o+=tiles(x,y-h,w,h,a,b_,"#f3e2c2",26)+merlons(x,y-h,w,top)+rect(x-6,y-h+22,w+12,30,"#1a3277",GOLD,2)+vine(x,y-h+37,x+w,y-h+37,11,GOLD,54,"#e6c36a")
    for X,Y,W_,H_,in_ in win:
        d=archp(X,Y,W_,H_);o+=P(d,"#5a1f2b",GOLD,5)+clip(d,in_)+P(d,"none",INK,1.2)
    if door:d=archp(x+w/2-44,y,88,130);o+=P(d,top,GOLD,5)+P(f"M{x+w/2} {y-122}V{y}","none",GOLD,3)
    return o
def tent(x,y,s=1,c=RD,c2=YE,open_=True):
    o=cloth("M-170 0L-150 -150C-90 -170 -50 -200 0 -290C50 -200 90 -170 150 -150L170 0Z",c,GOLD,24)+cloth("M-158 -146C-90 -170 -50 -200 0 -290C50 -200 90 -170 158 -146L148 -122L118 -140L88 -124L58 -142L28 -126L0 -144L-28 -126L-58 -142L-88 -124L-118 -140L-148 -122Z",c2,"#7d1f14",22)
    if open_:o+=P("M0 -132C-26 -90 -56 -40 -66 0H66C56 -40 26 -90 0 -132Z",DK,INK,1.5)+P("M0 -132C-26 -90 -56 -40 -66 0","none",GOLD,4)+P("M0 -132C26 -90 56 -40 66 0","none",GOLD,4)
    return at(o+P("M0 -288V-330","none",INK,4)+P("M0 -330L44 -318L0 -304Z",c2,INK,1.2)+C(0,-290,7,GOLD,INK,1.2),x,y,s)
def banner(x,y,h=260,c=RD,f=1,w=92):
    return G(P(f"M0 0V{-h}","none","#7a4a2a",5)+cloth(cr([(3,-h+8),(w*.5,-h-2),(w,-h+12),(w*1.35,-h+40),(w,-h+60),(w*.5,-h+72),(3,-h+66)],True),c,GOLD,18)+P(f"M-8 {-h}L0 {-h-30}L8 {-h}Z",GOLD,INK,1.2),f"translate({x} {y}) scale({f} 1)")
def spear(x,y,l,rot):return G(P(f"M0 0V{-l}","none",INK,6)+P(f"M0 0V{-l}","none","#a8743f",3.6)+P(f"M-8 {-l}L0 {-l-34}L8 {-l}Z","#dfe7ee",INK,1.2)+P(f"M-10 {-l+4}q10 12 20 0",RD,INK,1),f"translate({x} {y}) rotate({rot})")
def scroll(x,y,s=1,rot=0):return G(P("M-34 -44H34V44H-34Z","#fffaf0",INK,1.4)+"".join(P(f"M-24 {-30+k*11}q6 -5 12 0t12 0t12 0t10 0","none","#3b2016",1.5) for k in range(6))+P("M-40 -50H40V-40H-40ZM-40 40H40V50H-40Z",GOLD,INK,1.2),f"translate({x} {y}) rotate({rot}) scale({s})")
def book(x,y,s=1):return G(P("M0 -6C-20 -20 -50 -20 -70 -10L-78 30C-54 20 -24 22 0 34C24 22 54 20 78 30L70 -10C50 -20 20 -20 0 -6Z","#fffaf0",INK,1.6)+P("M0 -6V34","none",INK,1.2)+"".join(P(f"M{a} {-4+k*9}q8 -4 16 0t16 0t12 0","none","#3b2016",1.3) for a in(-60,14) for k in range(3))+P("M-82 34C-54 24 -24 26 0 40C24 26 54 24 82 34","none",RD,4),f"translate({x} {y}) scale({s})")
def lute(x,y,rot=-30,s=1):return G(P(cr([(0,46),(-28,34),(-32,4),(-12,-28),(0,-34),(12,-28),(32,4),(28,34)],True),"#c47a35",INK,1.6)+P("M-5 -34V-116H5V-34Z","#5a3620",INK,1.2)+P("M-5 -116L-20 -134L-12 -138L8 -118Z","#5a3620",INK,1.2)+C(0,2,9,"#3b2016",GOLD,1.6)+"".join(P(f"M{k} 34V-114","none","#fbf0dc",.9) for k in(-3,0,3))+P("M-13 34H13","none",INK,3),f"translate({x} {y}) rotate({rot}) scale({s})")
def harp(x,y,s=1):return G("".join(P(f"M{-38+k*9} 40L{-10+k*8} {-86+k*k*.7+(8-k)*-4}","none","#fff6da",1.2) for k in range(9))+P(rib([(-46,44),(-34,-40),(4,-124),(62,-150)],[7,12,13,5],20),"#c47a35",INK,1.6)+P(rib([(-52,44),(0,46),(54,40)],[6,6,5]),"#7a3b22",INK,1.4),f"translate({x} {y}) scale({s})")
def box(x,y,w,h,c="#7a3b22"):return rect(x-w/2,y-h,w,h,c,INK,1.8)+rect(x-w/2+7,y-h+7,w-14,h-14,"none",GOLD,2.4)+vine(x-w/2+14,y-h/2+6,x+w/2-14,y-h/2+6,h*.2,GOLD,40,"#e6c36a")+P(f"M{x-w/2-6} {y-h}L{x-w/2+12} {y-h-26}H{x+w/2-12}L{x+w/2+6} {y-h}Z",c,INK,1.6)+rect(x-10,y-h-6,20,24,GOLD,INK,1.3)+C(x,y-h+6,3.4,INK)
def river(y,w=40,a=18,c="#9dbcd2"):
    st=[(x,y+a*math.sin(x/130)) for x in range(980,20,-120)];o=P(rib(st,[w]*len(st),60),c,"#4b5f74",2)
    for k in range(-3,4):o+=P(cr([(q,r_+k*w*.26+3*math.sin(i*1.7+k)) for i,(q,r_) in enumerate(sample(st,34))]),"none","#6f8fab",1.2)
    return o
def bank(y,w,n=15,a=18):
    o=""
    for i in range(n+1):
        x=80+i*840/n;Y=y+a*math.sin(x/130);o+=lump(x,Y-w+14,36,20,R.choice(ROCK))+lump(x+20,Y+w+18,40,22,R.choice(ROCK))
    return o
def baby(x,y,s=1,rot=0):return G(P(cr([(-62,-14),(-10,-28),(48,-20),(66,6),(40,26),(-20,28),(-60,14)],True),RD,INK,1.6)+"".join(P(f"M{-42+i*22} {-20}q14 20 4 44","none",GOLD,2.6) for i in range(4))+C(74,-8,21,"#fffdf6",INK,1.3)+G(face(0,0,.82),"translate(78 -4) rotate(70)")+P("M62 -26C76 -40 98 -26 96 -10C88 -20 76 -22 62 -26Z","#fffdf6",INK,1.1),f"translate({x} {y}) rotate({rot}) scale({s})")
def house(x,y,w,h,ruin=False):
    o=rect(x,y-h,w,h,"#e2bf8c",INK,1.7)+"".join(P(f"M{x+((r%2)*14)+c*28} {y-h+r*16}h28v16","none","#b98f5a",.9) for r in range(int(h/16)) for c in range(int((w-14)/28)))
    if ruin:o=clip(f"M{x-4} {y}V{y-h*.5}L{x+w*.2} {y-h*.8}L{x+w*.36} {y-h*.55}L{x+w*.6} {y-h}L{x+w*.8} {y-h*.62}L{x+w+4} {y-h*.75}V{y}Z",o)
    else:o+=P(f"M{x-8} {y-h}C{x+w*.2} {y-h-w*.42} {x+w*.8} {y-h-w*.42} {x+w+8} {y-h}Z","#c98f5a",INK,1.7)+merlons(x-4,y-h+2,0)
    return o+P(archp(x+w/2-22,y,44,66),"#5a3620",GOLD if not ruin else INK,2)+rect(x+12,y-h*.62,20,20,"#5a3620",INK,1.2)
def goat(x,y,s=1,f=1,c="#fbf6ea"):return at(union([rib([(-34,-34),(-36,-14),(-32,0)],[9,5,4]),rib([(30,-34),(32,-14),(28,0)],[9,5,4]),cr([(-50,-40),(-40,-64),(0,-66),(38,-62),(46,-42),(20,-28),(-34,-26)],True),rib([(34,-54),(52,-74),(60,-86)],[14,11,10]),cr([(48,-92),(66,-98),(88,-80),(82,-72),(56,-76)],True)],c,1.3)+P(rib([(56,-94),(44,-112),(28,-110)],[4,3,0]),"#8a5a3c",INK,1)+C(68,-86,2.4,"#111"),x,y,s,f)
def donkey(x,y,s=1,f=1):return at(horse(0,0,.62,"#a69a8d",1,OR,"#5a4a40")[0],x,y,s,f)
def flower_rug(y=1010,h=250,c="#7c1f2c",c2="#1a3277",x=130,w=740):return carpet(x,y,w,h,c,c2)
def moon(x=740,y=200):return C(x,y,38,"#f6e7b0",GOLD,2)
def army(y,xs,f,cols,hat="helmet",s=.5,lift=0):
    o=""
    for i,x in enumerate(xs):
        c=cols[i%len(cols)];o+=m(x,y+(i%2)*18,s,f,c[0],c[1],c[2],c[3],hat,front=(98,-160),beard="#241914" if i%2 else None)
    return o
AR=[(RD,BL,"#8a5a3c",GR),(GR,OR,"#e9e2d6",RD),(BL,RD,"#2b2630",OR),(PU,GR,"#c76a3a",TE)]
D={}
def scene(k,g,vc="#e6bd5a",vl="#f0d078"):
    def w(fn):D[k]=lambda:plate(k,g,vc,vl,fn());return fn
    return w
def linen(c):
    """the same colour, in a shade that is woven without a pattern"""
    n=sum(int(c[i:i+2],16) for i in(1,3,5))%3;k=int(c[5:7],16);return c[:5]+f"{k-n if k>=n else k+3-n:02x}"
def simple(c,o,*w):
    """clothes without gold: their edges are of a darker cloth"""
    o=o.replace(GOLD,mix(c,"#2a1a10",.4));return at(o,*w) if w else o
def forge(x,y):
    """a smith's hearth of brick with burning coals under a hood, and bellows"""
    brick=lambda x,y,w,h:rect(x,y,w,h,"#c98a62",INK,1.8)+"".join(P(f"M{x+(r%2)*16+k*32:.0f} {y+r*14}v14","none","#8a4f34",1.1) for r in range(int(h/14)) for k in range(int(w/32)+1) if x<x+(r%2)*16+k*32<x+w-1)+"".join(P(f"M{x} {y+r*14}H{x+w}","none","#8a4f34",1.1) for r in range(1,int(h/14)+1))
    o=brick(-34,-330,68,70)+P(cr([(-34,-262),(34,-262)],False),"none",INK,1)+P("M-34 -262H34L78 -186H-78Z","#b0704a",INK,1.8)+P("M-78 -186H78V-172H-78Z","#7a4a34",INK,1.5)+rect(-66,-172,132,84,"#2a1614",INK,1.5)+rect(-76,-172,14,90,"#c98a62",INK,1.5)+rect(62,-172,14,90,"#c98a62",INK,1.5)
    o+="".join(flame([(a,-92),(a-5,-112),(a+4,-130),(a-2,-150+abs(a)*.4)],15) for a in(-38,-14,12,36))+"".join(lump(a,-80,26,18,("#ffb04a","#d8482a","#5a1c14") if i%2 else ("#6b5a58","#3a2a2c","#1b1214")) for i,a in enumerate(range(-52,60,15)))
    o+=brick(-80,-84,160,84)+rect(-86,-90,172,12,"#dfb48a",INK,1.6)
    be=P(cr([(0,-8),(26,-26),(66,-30),(84,-6),(66,16),(26,14)],True),"#8a4f34",INK,1.7)+"".join(P(f"M{24+k*13} {-22-k*1.5}q-5 18 0 34","none","#4a2618",1.5) for k in range(4))+P("M-26 -2H4V4H-26Z","#6f7788",INK,1.2)+P("M80 -8L118 -14L118 -7L82 0Z","#a8743f",INK,1.3)
    return at(o,x,y)
@scene("kaveh","#6b2a1c")
def _():
    b=land("gold",g=700)+castle(600,740,290,300)
    who=lambda x,y,z,q,c,d=None,hat="cap",beard=None,h=((38,-112),(-30,-96)),hc="#8a6a4e",hair="#241914",sash="#d8cdb2",tilt=0,fem=False:simple(c,person(linen(c),linen(d) if d else None,hat=None if fem else hat,beard=beard,hands=h,hatc=hc,hair=hair,sash=sash,female=fem),x,y,z,q)
    up=((44,-216),(-32,-100));two=((40,-214),(-38,-206));fist=((20,-150),(-30,-96));clasp=((14,-140),(-6,-136))
    # far row
    for q in((150,872,.82,1,"#9a7a5a",None,"cap","#4a3626",up),(224,880,.8,1,"#8f7f9a","#cdbb92",None,None,clasp),(298,868,.84,1,"#7f8f6a","#c9a868","turban","#241914"),(372,878,.8,1,"#b0705a","#d8c8a8",None,None,((36,-196),(-30,-96))),(444,866,.82,1,"#c2ab7c","#6f7f8f","cap",None,up),
        (766,868,.82,-1,"#6f8f88","#cdbb92",None,None,up),(838,880,.82,-1,"#b98a5a","#7a6a58","cap","#241914",up)):b+=who(*q,fem=q[6] is None,hc="#e9dfc6" if q[6]=="turban" else "#6b5a4a",hair="#8d8478" if q[7]=="#8d8478" else "#241914")
    # near row
    for q in((228,1046,.96,1,"#9a6078","#dcc894",None,None,((40,-190),(-30,-96))),(312,1062,.98,1,"#8a7a5a","#b7a88c","turban","#f1ece2",fist),(650,1000,.86,-1,"#a8886a",None,"turban","#8d8478",clasp),(732,1064,.98,-1,"#7f8f9a",None,"cap","#4a3626",two),(812,1050,.96,-1,"#a8604a","#d8c8a8",None,None,clasp)):b+=who(*q,fem=q[6] is None,hc="#e9dfc6",hair="#8d8478" if q[7]=="#f1ece2" else "#241914")
    b+=who(858,1238,1.1,-1,"#8f8a78","#5f6b5a","cap","#241914",up,hc="#7a3b22")+who(762,1250,1.08,-1,"#6f8a66","#c9a27a",None,None,((40,-150),(24,-120)),fem=True)+who(686,1262,.66,-1,"#b98a5a",None,"none",None,up)+at(P(cr([(-19,-228),(-20,-244),(-4,-258),(14,-252),(22,-236),(20,-226),(10,-238),(-8,-238)],True),"#2b1c18",INK,1.2),686,1262,.66,-1)
    b+=forge(168,1262)
    b+=simple("#8a5a3c",p(500,1180,linen("#8a5a3c"),linen("#5a4a40"),"cap",1.5,1,"#4a3626",((40,-212),(-54,-120)),hc=DK,skin=SK2,sash="#7a4a2a"))
    b+=spear(566,1180,620,0)+G(cloth(cr([(0,0),(120,-14),(170,40),(150,150),(80,120),(4,160)],True),"#a8743f","#5a3620",30)+shamseh(82,64,26,12)+"".join(P(rib([(150-k*24,146-k*4),(160-k*24,190),(150-k*24,230)],[8,7,0]),c,INK,1) for k,c in enumerate((RD,YE,PU,RD))),"translate(570 560)")
    b+=at(P(cr([(-44,96),(-40,56),(40,56),(44,96)],True),"#8a5a34",INK,1.8)+P("M-40 68H40M-42 84H42","none","#4a2c18",1.4)+P("M-74 0H56L46 24Q24 30 24 44L36 58H-36L-24 44Q-24 30 -44 24Q-84 22 -98 6Z","#4b5160",INK,2)+P("M-70 4H52","none","#aab4c4",2.4)+rect(-30,-9,58,9,"#8b95a6",INK,1.3),368,1186,.9)
    return b+at(P("M-7 0V-88H7V0Z","#a8743f",INK,1.3)+rect(-34,-116,68,34,"#6f7788",INK,1.6)+P("M-30 -110H30","none","#b9c2d0",2),586,1284,.8,1,74)
@scene("manuchehr","#7c1f2c")
def _():
    b=land("gold",g=690)+"".join(banner(x,720,250,c,f) for x,c,f in((150,RD,1),(270,GR,1),(640,PU,1),(760,BL,1)))
    b+=army(760,(190,330),1,AR,s=.5)+army(760,(690,830),-1,AR[2:]+AR[:2],s=.5)
    b+=m(300,1090,.92,1,GR,BL,"#e9e2d6",RD,"crown",front=(120,-190),mane="#b9ada0",beard="#4a3626")+spear(250,960,420,78)
    return b+m(730,1130,.78,-1,PU,"#7a1f2a","#2b2630",OR,"helmet",front=(60,-230),beard="#1b1420")+C(650,900,38,"#8a2433",INK,2)+shamseh(650,900,15,10)
def plait(q,w=15,c="#17101a"):
    """a long plait with a red ribbon at its end"""
    p_=sample(q,34);o=""
    for i in range(33):
        (a,b),(d,e)=p_[i],p_[i+1];t=math.degrees(math.atan2(e-b,d-a));z=w*(1-.42*i/33)*(1+.2*max(0,1-i/6));k=1 if i%2 else -1
        o+=G(P(f"M{f(-z*.9)} {f(-k*z*.5)}C{f(-z*.3)} {f(k*z*1.3)} {f(z*.7)} {f(k*z*1.2)} {f(z*1.2)} {f(k*z*.1)}C{f(z*.6)} {f(-k*z*.6)} {f(-z*.3)} {f(-k*z*.8)} {f(-z*.9)} {f(-k*z*.5)}Z",c,"#5d4a5a",1)+P(f"M{f(-z*.5)} {f(-k*z*.2)}Q{f(z*.2)} {f(k*z*.8)} {f(z*.9)} {f(k*z*.2)}","none","#7a6472",.9),f"translate({f(a)} {f(b)}) rotate({t:.0f})")
    a,b=p_[33];return o+"".join(P(rib([(a,b),(a+k,b+22),(a+k*.4,b+48)],[4,5,0],8),c,"#5d4a5a",.9) for k in(-12,0,11))+P(rib([(a-9,b),(a+9,b+3)],[4,4],4),RD,INK,1)
@scene("rudabeh","#5a2a52")
def _():
    b=land("night",g=760,gc=("#7fa58c","#4f7d6c"),pal=NIGHT)+moon(250,190)
    b+=castle(540,1010,350,640,TE,RD,door=True)+rect(516,560,396,46,"#14504f",INK,1.8)+vine(522,583,896,583,16,GOLD,64,"#e6c36a")
    lady=clip("M400 200H960V562H400Z",p(690,740,PR,YE,"diadem",1.25,-1,None,((60,-150),(30,-120)),fem=True,hair="#17101a"));b+=lady
    q=[(681,447),(669,454),(661,470),(657,498),(648,520)] # her loose hair is gathered beside the neck, and the plait begins there
    b+=P(rib(q,[4,9,13,15,15],24),"#17101a","#5d4a5a",1)+"".join(P(cr([(x+e*k,y) for (x,y),k in zip(q,(3,6,9,10,8))]),"none","#7a6472",.9) for e in(-.7,-.25,.2,.65))
    b+=plait([(653,506),(638,540),(600,566),(566,606),(538,690),(512,800),(498,870),(462,930)],16)
    b+=p(330,1190,WH,GR,"diadem",1.36,1,None,((74,-206),(60,-176)),motif=GOLD,hair="#f7f3ea")
    return b+cypress(170,1040,330)+blossom(780,1290,260,seed=5)+tuft(520,1270,1.5)
@scene("rostam-born","#14504f")
def _():
    b=hall(700,"iwan",BL,RD)+G(simurgh(False),"translate(560 330) scale(.42) rotate(-8)")
    b+=flower_rug(860,400,"#7c1f2c","#14504f")
    b+=P("M560 1130H880V1040C860 1000 840 1000 830 1040H560Z","#c98f28",INK,1.8)+cloth("M566 1040C640 1010 760 1010 826 1040L870 1128H566Z",BL)
    b+=p(700,1092,PR,YE,"veil",1.15,-1,None,((70,-60),(40,-40)),True,True,WH)
    b+=p(250,1090,GR,WH,"diadem",1.2,1,None,((56,-150),(40,-120)),hair="#f7f3ea")+feather([(320,910),(340,860),(330,810),(356,760)],[4,11,9,1],OR,YE,9)+flame([(356,762),(350,744),(360,728),(354,712)],8)
    b+=G(P("M-110 0C-100 60 100 60 110 0Z","#a8562a",INK,1.8)+vine(-90,22,90,22,12,GOLD,44)+P("M-90 52Q0 86 90 52","none","#7a3b22",8),"translate(450 1190)")+baby(440,1176,1.45,-8)
    return b+p(180,1270,OR,TE,"veil",.92,1,None,((58,-90),(40,-60)),True,True,PK)
@scene("rakhsh","#2f5a3a")
def _():
    b=land("day",g=640)+blossom(170,760,280,seed=8)+cypress(850,780,280)
    for x,y,s,f,c,mn in((320,760,.5,1,"#8a5a3c","#3b2016"),(610,740,.5,-1,"#e9e2d6","#b9ada0"),(800,850,.55,-1,"#5c6a80","#2b3344")):b+=at(horse(0,0,1,c,1,GR,mn)[0],x,y,s,f)
    hs=horse(0,0,1,"#d9833f",1,"#d9833f","#7a2f1c")[0]
    b+=at(hs,660,1080,.98,-1)+"".join(C(660+R.uniform(-130,130),1080+R.uniform(-40,50),R.uniform(4,8),"#f6c27a","#c4382f",1.2) for _ in range(26))
    b+=rostam(230,1230,1.42,1,(72,-140),(50,-120))
    a=P(cr([(330,1030),(390,960),(440,930)]),"none",INK,6)+P(cr([(330,1030),(390,960),(440,930)]),"none","#e6bf73",3.4);return b+a+P("M440 930C420 890 470 860 510 880C540 900 520 960 470 960Z","none",INK,6)+P("M440 930C420 890 470 860 510 880C540 900 520 960 470 960Z","none","#e6bf73",3.4)
@scene("sudabeh","#7a2a4a")
def _():
    b=hall(700,"curtain",OR,TE)+flower_rug(850,400,"#1a3277","#7a2a4a")
    b+=at(throne(330,226,"#5a1f2b"),500,800)+p(420,762,TE,OR,"crown",1.1,1,"#4a3626",((60,-96),(-50,-66)),True)+p(590,762,PR,YE,"diadem",1.1,-1,None,((60,-96),(-50,-66)),True,True)
    for x,f in((170,1),(830,-1)):b+=p(x,1010,"#5b6b3a",DK,"helmet",1.15,f,"#1b1420",((40,-120),(-34,-96)))+spear(x+f*48,1010,300,0)
    b+=p(330,1150,GR,None,"turban",1.05,1,None,((52,-126),(40,-110)))+fruit(400,1022,.95)+p(680,1150,RD,None,"veil",1.05,-1,None,((52,-126),(40,-110)),fem=True,hc=WH)+ewer(612,1026,1)
    return b+fruit(500,1210,1.3)+ewer(420,1226,1)+ewer(580,1226,1,GR)
@scene("siavash-turan","#1f5a6a")
def _():
    b=land("day",g=720)+castle(330,730,340,330,BL,OR,win=((370,590,70,100,vine(370,560,440,560,14,GOLD,40)),(560,590,70,100,vine(560,560,630,560,14,GOLD,40))),top=TE)+cypress(170,860,330)+cypress(840,860,330)+blossom(270,900,260,seed=9)+blossom(740,900,260,seed=19,c="#fff3f0")
    b+=pool(500,1010,300,120)+flower_rug(1090,170,"#7c1f2c","#1a3277",250,500)
    b+=p(400,1210,WH,TE,"crown",1.2,1,None,((62,-88),(-50,-66)),True,motif=GOLD)+p(610,1210,PR,YE,"diadem",1.2,-1,None,((62,-88),(-50,-66)),True,True)
    return b+crowd((160,),1120,.95,1,("veil",),2)+crowd((850,),1120,.95,-1,("turban",),5)
@scene("khosrow-child","#2f5a3a")
def _():
    b=land("gold",g=700)+blossom(760,840,330,seed=23)+cypress(160,860,300)
    b+=river(980,34)+bank(980,34)
    for x,y,s,f in((560,850,1,1),(660,890,.9,-1),(440,820,.85,1),(300,860,.9,-1)):b+=goat(x,y,s,f,"#fbf6ea" if x%3 else "#c9a27a")
    b+=at(horse(0,0,1,"#5c6a80",1,RD,"#2b3344")[0],270,1130,.62)
    b+=p(650,1210,BL,YE,"diadem",1.14,-1,None,((58,-128),(-30,-96)))+G(bow(0,0,1,0,26,70),"translate(560 1090) rotate(180)")
    return b+p(290,1240,"#8a5a3c",GR,"helmet",1.4,1,"#4a3626",((58,-110),(44,-92)))
@scene("forud","#1c2350")
def _():
    b=land("dusk",((60,560),(200,480),(340,520),(500,330),(660,330),(800,420),(950,520)),g=960,size=118)
    b+=castle(440,430,240,170,TE,RD)+rect(0,0,0,0,RD)
    b+=p(520,660,BL,RD,"diadem",.95,-1,None,((60,-150),(-30,-96)))+p(640,665,PR,YE,"veil",.95,-1,None,((44,-120),(-30,-96)),fem=True,hc=WH)+bow(462,508,-.8,.55,40,60)
    b+="".join(banner(x,980,230,c) for x,c in((140,RD),(300,YE),(620,GR),(760,PU)))+army(1050,(180,340,500,660,800),1,AR,s=.46)
    return b+m(420,1220,.62,1,"#c98f28","#7c1f2c","#e9e2d6",BL,"helmet",front=(110,-180),beard="#4a3626",mane="#b9ada0")
@scene("ashkabus","#7c1f2c")
def _():
    b=land("gold",g=700)+"".join(banner(x,740,240,c,f) for x,c,f in((130,GR,1),(250,YE,1),(700,PU,1),(800,BL,1)))+crowd((170,270),850,.72,1,("helmet",),0)+crowd((780,860),850,.72,-1,("helmet",),3)
    b+=m(700,1040,.86,-1,PU,"#5b6b3a","#2b2630",RD,"helmet",front=(40,-236),back=(-90,-220),beard="#1b1420")
    b+=P("M520 848L640 880","none","#7a4a2a",4)+P("M640 880l-16 -12l4 16l-10 4Z","#dfe7ee",INK,1)
    return b+rostam(270,1240,1.5,1,(76,-164),(26,-158))+bow(384,992,.92,-.36,96,110)
def lifting_div(sk="#b9803f",spots="#7a4a22",face_="#a86f33",c=TE,pose="lift"):
    """a div with both arms above the head; pose "sea": on long legs with feet; "bound": standing, his hands tied before him"""
    legs=[rib([(e*50,-60),(e*80,30),(e*50 if e<0 else 60,120)],[50,34,22]) for e in(-1,1)] if pose=="lift" else [d for e in(-1,1) for d in(rib([(e*48,-60),(e*78,20),(e*62,96),(e*66,176)],[50,36,23,18]),cr([(e*46,168),(e*52,196),(e*82,204),(e*122,202),(e*126,190),(e*100,178),(e*84,164)],True))]
    arms=[rib([(e*80,-230),(e*150,-310),(e*128,-452)],[36,28,20]) for e in(-1,1)] if pose!="bound" else [d for e in(-1,1) for d in(cr([(e*84+34*math.cos(t),-218+34*math.sin(t)) for t in(0,.785,1.571,2.356,3.142,3.927,4.712,5.498)],True),rib([(e*86,-216),(e*136,-150),(e*110,-92),(e*24,-116)],[33,26,20,15]),cr([(e*30,-134),(e*8,-138),(e*-6,-122),(e*0,-104),(e*22,-100),(e*36,-114)],True))]
    trunk_=cr([(-90,-250),(0,-280),(90,-250),(96,-130),(60,-40),(-60,-40),(-96,-130)],True);dv=union(legs+[trunk_]+(arms if pose!="bound" else []),sk,1.8)
    if pose!="lift":dv+="".join(P(cr([(e*(92+k*13),200),(e*(98+k*13),190),(e*(116+k*13-k*k*2),204-k),(e*(100+k*13),207)],True),"#f3ecdc",INK,1) for e in(-1,1) for k in(0,1,2))+"".join(P(q,"none","#3a2414",1.5,.6) for q in("M-88 24q10 10 24 4M88 24q-10 10 -24 4","M-20 -214q20 14 40 0M0 -200V-112"))
    dv+="".join(C(R.uniform(-76,76),R.uniform(-240,-70),R.uniform(4,8),spots,INK,.6) for _ in range(34))+cloth("M-84 -84C-40 -60 40 -60 84 -84L104 10C60 30 40 0 0 30C-40 0 -60 30 -104 10Z",c,YE,24)
    for X in(-1,1):dv+=G(P(rib([(20,-370),(50,-410),(44,-450)],[12,9,0]),YE,INK,1.4),f"scale({X} 1)")
    dv+=P(cr([(-52,-350),(-34,-392),(34,-392),(52,-350),(30,-290),(-30,-290)],True),face_,INK,1.8)+"".join(C(X,-350,12,"#f9d35c",INK,1.3)+C(X,-349,5,RD)+C(X,-349,2.2,"#111") for X in(-20,20))+P("M-30 -314Q0 -292 30 -314Q20 -290 0 -288Q-20 -290 -30 -314Z",RD,"#fff",1.4)+"".join(P(f"M{X} -312l4 -16l6 16Z","#fff",INK,.9) for X in(-20,12))
    if pose=="bound": # rope round the arms and the body, and round the wrists
        rope=lambda q,w=7:P(cr(q),"none",INK,w+2.4)+P(cr(q),"none","#e6bf73",w)+"".join(P(f"M{a-2:.1f} {b-3:.1f}l4 6","none","#8a5f2a",1.2) for a,b in sample(q,int(len(q)*6)))
        dv+="".join(rope(q) for q in([(-98,-208),(-40,-190),(40,-190),(98,-208)],[(-100,-190),(-40,-172),(40,-172),(100,-190)]))+union(arms,sk,1.8)+"".join(rope(q) for q in([(e*76,-176),(e*102,-170),(e*140,-192)] for e in(-1,1)))
        dv+="".join(P(f"M{e*(4+k*7)} -132v24","none",INK,1.1) for e in(-1,1) for k in(0,1,2))+"".join(rope([(-40,-128+k),(-34,-110+k),(-30,-96+k)],5)+rope([(40,-128+k),(34,-110+k),(30,-96+k)],5) for k in(0,))+rope([(-40,-118),(0,-90),(40,-118)],6)
    return dv
def fish(c):
    """a fish that swims to the right"""
    dk=mix(c,"#5a1c14",.4);return P(cr([(-34,0),(-58,-20),(-66,-16),(-56,0),(-66,16),(-58,20)],True),dk,INK,1.2)+P(cr([(-14,-13),(-2,-28),(16,-24),(14,-12)],True),dk,INK,1.1)+P(cr([(-6,12),(-10,25),(8,20),(10,12)],True),dk,INK,1.1)+P(cr([(-40,0),(-10,-16),(22,-15),(46,-1),(22,13),(-10,15)],True),c,INK,1.4)+"".join(P(f"M{a} -8q6 8 0 16","none",dk,1.3) for a in(-22,-12,-2,8))+P("M22 -13q-7 13 0 24","none",INK,1.2)+C(32,-4,3.4,"#fffaf0",INK,.9)+C(33,-4,1.6,"#111")
def gull(x,y,s,f_):
    """a white bird over the sea"""
    w=lambda q,c:P(cr(q,True),c,INK,1.1)
    return at(w([(-6,-4),(-30,-34),(-62,-40),(-50,-26),(-36,-12),(-14,4)],"#9fb6c9")+w([(-26,2),(-46,8),(-44,14),(-22,8)],"#5f7f9f")+w([(-28,4),(-8,-7),(14,-8),(26,-14),(36,-9),(28,-2),(10,8),(-12,10)],"#f8f4e8")+w([(8,-4),(2,-36),(-16,-60),(-24,-42),(-20,-18),(-8,2)],"#f8f4e8")+"".join(P(f"M{-18+k*6} {-46+k*9}l{8+k*2} {16+k*3}","none","#7f97ae",1) for k in range(3))+P("M35 -11L48 -8L35 -6Z","#e0a83a",INK,.8)+C(30,-9.6,1.5,"#111"),x,y,s,f_)
@scene("akvan","#14504f")
def _():
    b=SKY["day"](1400)+cloud(250,190,1)+cloud(720,280,.9,-1)+cloud(220,560,.8)+"".join(gull(*q) for q in((210,400,.95,1),(150,470,.7,1),(850,640,.8,-1),(856,384,.66,-1)))
    b+=rocks([(60,1000),(180,940),(300,1000)],240,100,None,4)+rocks([(770,1010),(860,930),(960,960)],240,92,None,7)+blossom(838,1022,200,seed=9,lean=.05)
    wave=lambda y,k,c,w,a=8,o=1:P(cr([(60+i*40,y+a*math.sin(i*1.3+k)) for i in range(24)]),"none",c,w,o)
    b+=P(cr([(60,1060),(400,1080),(700,1050),(960,1080),(960,1420),(40,1420)],True),lg("#5f97b8","#2f6690"),INK,1.8)+"".join(wave(1096+r*17,r,("#dfeaf3","#8fbad2","#28587f")[r%3],1.7 if r%3 else 1.9) for r in range(14))
    b+=at(lifting_div(pose="sea"),560,1000,1.1)
    b+="".join(P(cr([(560+x*1.1-26,1000+y*1.1),(560+x*1.1,1007+y*1.1),(560+x*1.1+26,1000+y*1.1)]),"none",INK,9)+P(cr([(560+x*1.1-26,1000+y*1.1),(560+x*1.1,1007+y*1.1),(560+x*1.1+26,1000+y*1.1)]),"none",GOLD,6) for x,y in((-68,64),(68,64)))
    # the sea again before his shins, and rings of foam round them
    b+=P(cr([(60,1128),(300,1140),(560,1126),(800,1140),(960,1130),(960,1420),(40,1420)],True),"#4f8fb4","none",0,.5)+"".join(wave(1146+r*22,r+2,("#eef5f8","#234f78")[r%2],1.8,7,.9) for r in range(8))
    for x in(490,632):b+="".join(P(f"M{x-w} {1134+d}A{w} {w*.24:.0f} 0 0 0 {x+w} {1134+d}","none","#f4f8f6",2.6-k*.5,.95) for k,(w,d) in enumerate(((34,0),(50,3),(68,7))))+P(f"M{x-32} 1134q8 -9 16 -1q8 -8 16 0q8 -8 16 0q8 -7 16 1","none","#f4f8f6",2.6)
    for x,y,s_,q,c in((230,1216,1,1,OR),(700,1262,1.05,1,OR),(420,1272,.9,-1,"#c9566a"),(830,1196,.8,-1,"#d9a93a"),(330,1160,.62,1,"#c9566a"),(850,1284,.7,1,"#c9566a"),(150,1280,.75,-1,"#d9a93a")):b+=at(fish(c),x,y,s_,q)
    b+=at(G(fish("#d9a93a"),"rotate(-38)"),250,1064,.95)+"".join(P(f"M{250+a} {1106-abs(a)*.2:.0f}q{a*.3:.0f} -14 {a*.5:.0f} -20","none","#f4f8f6",2.2) for a in(-34,-20,18,32))+"".join(C(250+a,1080-c_,3,"#f4f8f6",INK,.6) for a,c_ in((-52,14),(-44,28),(44,30),(56,12)))
    b+=G(P(cr([(330,540),(430,500),(700,500),(800,540),(740,610),(560,640),(390,610)],True),"#a8743f",INK,2)+P(cr([(326,540),(430,496),(700,496),(804,540),(700,556),(430,556)],True),"#9dc08c",INK,1.6)+field(360,536,790,552,50,.8)+rostam(760,524,1.0,1,(40,-80),(-40,-110)).replace("rotate(0)","rotate(-86)",1),"translate(0 -78)")
    return b
@scene("twelve","#1a3277")
def _():
    b=land("day",((60,430),(200,360),(360,470),(560,480),(740,360),(940,420)),g=680)+banner(230,440,190,RD)+banner(720,440,190,PU)
    b+=crowd((190,290),560,.5,1,("helmet",))+crowd((700,800),560,.5,-1,("helmet",),3)
    for y,s,i in((800,.44,0),(960,.52,1),(1190,.7,2)):
        a,c=AR[i],AR[(i+2)%4];k=s/.5;b+=m(320 if i%2 else 280,y,s,1,a[0],a[1],a[2],a[3],"helmet",front=(110,-196))+sword(400+i*14+(40 if i%2 else 0),y-170*s,38,.75*k)+m(700,y+10,s,-1,c[0],c[1],c[2],c[3],"helmet",front=(110,-180),beard="#1b1420")+spear(700,y-80*s,230*k,-70)
    return b
@scene("khosrow-snow","#3a4a7a")
def _():
    b=SKY["night"](900)+rocks([(60,520),(220,400),(400,440),(560,300),(720,380),(950,320)],620,124,SNOW,9)+P(cr([(40,940),(300,900),(600,930),(980,890),(990,1420),(10,1420)],True),"#eef3f8",INK,1.6)
    for r in(150,120,90):b+=C(560,560,r,"#fbe9a8",x_=f'opacity="{.16+(150-r)/300}"')
    b+="".join(P(f"M{560+math.cos(a)*158:.1f} {560+math.sin(a)*158:.1f}L{560+math.cos(a)*190:.1f} {560+math.sin(a)*190:.1f}","none",GOLD,2.4) for a in [i*math.pi/12 for i in range(24)])
    b+=p(560,680,WH,"#dfe7ee","crown",1.02,1,"#c9c2b8",((44,-150),(-30,-96)),motif=GOLD)
    b+=p(250,1080,RD,"#8a5a3c","helmet",1.1,1,"#8d8478",((50,-140),(-30,-96)))+p(420,1130,GR,"#5b6b3a","helmet",1.1,1,"#4a3626",((50,-110),(-30,-96)))+p(620,1110,BL,PU,"helmet",1.1,-1,"#241914",((50,-140),(-30,-96)))+p(790,1090,OR,TE,"cap",1.1,-1,"#fff",((50,-110),(-30,-96)))
    b+=P(cr([(100,1090),(300,1060),(500,1120),(700,1070),(900,1080),(900,1420),(90,1420)],True),"#ffffff","#9db4c9",1.6)
    return b+"".join(C(R.uniform(100,900),R.uniform(100,1290),R.uniform(2,5),"#fff",x_='opacity=".9"') for _ in range(230))
@scene("katayun","#5a2a52")
def _():
    b=hall(700,"iwan",RD,TE)+flower_rug(860,400,"#14504f","#5a2a52")+king(770,800,PU,"#c98f28",BL,"#8d8478",.98)
    b+=crowd((160,270),900,.86,1,("turban","cap"),0)+crowd((160,),1130,1,1,("diadem",),2)
    b+=p(390,1150,"#8a5a3c",GR,"diadem",1.26,1,None,((58,-120),(-30,-96)))+p(610,1160,PR,YE,"veil",1.2,-1,None,((64,-124),(50,-108)),fem=True,hc=WH)
    b+=G("".join(flower(math.cos(a)*18,math.sin(a)*15,12,c) for a,c in((0,"#e58aa0"),(1.3,RD),(2.5,YE),(3.8,"#e58aa0"),(5,WH)))+flower(0,0,12,RD)+P("M-4 18L-8 50M4 18L8 50","none","#2f6239",4),"translate(512 996)")
    return b+crowd((750,860),1120,.95,-1,("veil",),4)+fruit(500,1236,1.2)
@scene("esfandiar-labours","#6b2a1c")
def _():
    b=land("gold",g=740)+cypress(150,900,300)
    b+=dragon([(940,900),(840,820),(700,850),(600,760),(690,640),(600,520)],34,"#3f8a5a","#e6d79a",-1,.72)
    b+=m(330,1000,.86,1,"#c9a24a","#7c1f2c","#1d1a24",RD,"crown",front=(110,-210),beard="#241914",motif="#7c1f2c")+sword(430,816,46,1.1)
    b+=lion(720,1230,1.12,-1,True)+lion(790,1050,.86,-1,True)
    return b+P(rib([(420,800),(520,700)],[1,1]),"none","none",0)+tuft(330,1270,1.5)
@scene("shaghad","#3a1420")
def _():
    b=land("dusk",g=700)
    b+=p(800,1010,PU,DK,"turban",1.02,-1,"#1b1420",((38,-150),(-30,-120)))
    b+=union([rib([(700,1010),(690,840),(720,640),(700,470)],[74,56,46,34]),rib([(710,660),(620,560),(540,540)],[30,20,10]),rib([(715,600),(800,520),(860,500)],[28,18,9])],"#8a5a3c",2)
    for x,y,r in((560,480,86),(690,400,110),(830,430,84),(620,380,70),(770,340,76)):b+=P("M"+"".join(f"{'L' if i else ''}{x+math.cos(i*.3)*r*(1+.09*math.sin(i*2.1)):.1f} {y+math.sin(i*.3)*r*.8*(1+.09*math.sin(i*2.1)):.1f}" for i in range(21))+"Z","#4f8a5a",INK,1.6)+"".join(P(f"M{x+math.cos(a)*r*q:.1f} {y+math.sin(a)*r*.8*q:.1f}q6 -10 12 0q-6 8 -12 0Z","#8fc07a","#24502f",.7) for a in [k*.52 for k in range(12)] for q in(.35,.62,.86))
    b+="".join(P(f"M{664+k*14} 1000q6 -90 2 -190","none","#5a3620",1.4) for k in range(6))
    pit=cr([(130,1090),(300,1060),(480,1066),(620,1100),(590,1240),(480,1290),(260,1290),(150,1230)],True);b+=P(pit,"#8a6a4a",INK,2.4);pi=cr([(160,1104),(300,1080),(480,1086),(590,1110),(562,1230),(470,1272),(270,1272),(176,1220)],True);b+=P(pi,"#1b1222",INK,2)
    b+=clip(pi,"".join(spear(190+k*38,1290,80+(k%3)*16,(-6,4,0)[k%3]) for k in range(11)))
    b+=at(horse(0,0,1,"#c76a3a",1,TE,"#7a2f1c")[0],300,1150,.6)+rostam(400,1200,1.24,1,(74,-168),(20,-160),beard="#b9ada0")+bow(494,992,.96,-.22,86,92)
    return b+P("M600 966L668 950","none","#7a4a2a",4)
@scene("bahram-crown","#6b2a1c")
def _():
    b=land("gold",g=690)+tent(190,800,1.0,BL,YE)+tent(820,800,1.0,GR,PK)+"".join(banner(x,760,230,c) for x,c in((330,RD),(620,PU)))
    b+=at(throne(230,220,"#5a1f2b"),500,960)+rect(440,880,120,46,RD,INK,1.4)+rect(446,886,108,34,"none",GOLD,2)+at(crown(0,0,3),500,880)
    b+=lion(270,1010,1.08,1,True)+lion(730,1010,1.08,-1,True)
    b+=p(500,1270,RD,BL,"diadem",1.24,1,"#241914",((62,-150),(-40,-100)))+G(P("M-6 0V-120H6V0Z","#a8743f",INK,1.4)+C(0,-142,28,"#8793a3",INK,1.8)+"".join(P(f"M{math.cos(a)*24:.1f} {-142+math.sin(a)*24:.1f}L{math.cos(a)*42:.1f} {-142+math.sin(a)*42:.1f}","none",INK,5) for a in [k*.785 for k in range(8)]),"translate(586 1100) rotate(24)")
    return b+crowd((150,240),1240,.8,1,start=1)+crowd((770,860),1240,.8,-1,start=4)
@scene("bozorgmehr","#1a3277")
def _():
    b=hall(700,"iwan",TE,OR)+flower_rug(850,410,"#7c1f2c","#1a3277")+king(500,800,BL,"#c98f28","#14504f","#4a3626",1.12)
    b+=crowd((160,270),930,.9,1,start=1)+crowd((730,840),930,.9,-1,start=4)
    b+=p(430,1190,WH,TE,"cap",1.0,1,None,((56,-170),(44,-120)),hc=RD,motif=GOLD)+p(230,1200,PU,YE,"turban",1.2,1,"#fff",((44,-120),(-30,-96)))
    return b+book(640,1160,1.2)+p(790,1230,GR,OR,"turban",1.15,-1,"#8d8478",((60,-88),(-50,-60)),True)
@scene("gav-talhand","#1f5a6a")
def _():
    b=land("gold",g=700)+"".join(banner(x,740,240,c,f) for x,c,f in((130,RD,1),(260,YE,1),(700,BL,1),(810,GR,1)))+crowd((170,280,390),860,.7,1,("turban","helmet"),0)+crowd((640,740,850),860,.7,-1,("helmet","turban"),3)
    def how(c,d,b_):return rect(-70,-250,140,40,"#a8562a",GOLD,3)+at(person(c,d,hat="crown",beard=b_,seated=True,hands=((64,-120),(-50,-80)),skin="#d9a87c",step=15),0,-236,.86)
    return b+elephant(290,1080,.94,1,RD,how(OR,"#fbf0dc",None))+elephant(730,1230,.94,-1,BL,how(GR,"#7a1f2a","#241914"))+tuft(240,1270,1.5)
@scene("bahram-chubin","#1c2350")
def _():
    b=land("dusk",g=660)+tent(500,900,1.7,"#1a3277",YE)+"".join(banner(x,860,260,c,f) for x,c,f in((160,RD,1),(800,GR,-1)))
    b+=crowd((180,),1010,.95,1,("helmet",),0)+crowd((840,),1010,.95,-1,("helmet",),4)
    b+=p(470,1200,PR,RD,"helmet",1.5,1,"#1b1420",((60,-130),(-50,-130)),motif=YE)
    b+=P("M562 1020V1150","none","#7a4a2a",4)+P("M546 1080Q562 1050 578 1080Q562 1116 546 1080Z",WH,INK,1.3)+C(562,1140,8,GOLD,INK,1.2)
    return b+p(760,1220,OR,TE,"turban",1.2,-1,"#8d8478",((56,-120),(44,-100)))+box(660,1262,110,50,RD)+crowd((230,),1230,1.1,1,("helmet",),2)
# The first four kings, before Zahhak
@scene("keyumars","#5a3a1c")
def _():
    b=land("gold",((60,560),(220,420),(400,330),(560,300),(720,360),(860,460),(950,520)),g=880,size=120)
    b+=cypress(170,960,300)+blossom(860,960,330,seed=9)
    b+="".join(lump(500+x,850+y,w,h,ROCK[k]) for x,y,w,h,k in((-150,40,190,150,2),(150,44,200,150,0),(0,60,320,170,3)))
    b+=p(500,752,"#e9c98a","#f3e3b8","crown",1.3,1,"#4a3626",((66,-110),(-58,-92)),True,motif="#6b3a1c",skin=SK2)
    b+=p(270,985,"#f3e3b8",None,"diadem",1.05,1,None,((40,-120),(30,-100)),motif="#6b3a1c",skin=SK2)+p(745,985,"#e9c98a",None,"cap",1.05,-1,"#241914",((40,-120),(30,-100)),hc="#a8743f",motif="#6b3a1c",skin=SK2)
    b+=elephant(800,1140,.62,-1,"#c98f28")+lion(300,1130,.95,1)+goat(520,1120,1.2,-1)+goat(600,1160,1.1,1,"#c98a4a")
    return b+lion(690,1285,.95,-1)+goat(330,1260,1.3,1,"#a8743f")+goat(430,1290,1.2,1)+tuft(200,1270,1.5)
@scene("hushang","#1f3f5a")
def _():
    b=land("dusk",((60,520),(200,420),(360,470),(520,400),(700,330),(840,280),(950,300)),g=800,size=116)
    b+=p(170,960,TE,YE,"cap",1.0,1,None,((56,-150),(40,-120)),hc=OR)+p(270,990,PR,YE,"veil",1.0,1,None,((56,-150),(40,-120)),fem=True,hc=WH)+p(180,1230,OR,GR,"cap",1.05,1,"#f7f3ea",((56,-150),(40,-120)),hc=BL)
    x,y=700,960;b+="".join(lump(x+a,y+c,w,h,ROCK[k]) for a,c,w,h,k in((90,-20,230,270,2),(-60,60,230,170,0),(150,90,220,170,1)))
    for i in range(26):
        t=math.radians(-200+i*9.2);l=R.uniform(70,170);u=l*.45
        b+=P(f"M{f(632+math.cos(t)*u)} {f(880+math.sin(t)*u)}L{f(632+math.cos(t)*l)} {f(880+math.sin(t)*l)}","none",("#f9d35c","#f08a2c","#fff3c4")[i%3],3.4)
    b+=flame([(632,890),(612,850),(640,810),(626,760)],22)+flame([(650,896),(676,860),(664,826),(684,792)],14)+flame([(612,896),(586,868),(596,838),(578,810)],14)
    b+=dragon([(860,1190),(780,1230),(700,1190),(620,1230),(560,1180),(590,1110)],26,"#2a2233","#6b5f78",-1,.42)
    b+=p(390,1200,"#8a2433","#c98f28","crown",1.45,1,"#241914",((74,-262),(60,-150)),motif="#f0d078")
    return b+G(lump(0,8,44,34,ROCK[3]),"translate(500 818)")+tuft(300,1290,1.6)+tuft(860,1290,1.5)
@scene("tahmuras","#3a2a5a")
def _():
    b=land("day",g=700)+cypress(640,790,260)+blossom(830,840,330,seed=12)
    M=[]
    for x,y,c in((158,872,"#8a6fa8"),(284,852,"#5b8a6a"),(410,872,"#b9803f")):M.append((x,y));b+=at(lifting_div(c,"#4d3a5a",mix(c,"#2a2233",.25),OR,"bound"),x,y-102,.5)
    for (x,y),(X,Y) in zip(M,M[1:]):q=[(x+22,y-158),((x+X)/2,(y+Y)/2-128),(X-22,Y-158)];b+=P(cr(q),"none",INK,6)+P(cr(q),"none","#e6bf73",4)
    sk="#4d4766";hs=horse(0,0,1)[0]
    d=union([rib([(130,30),(190,110),(250,150),(276,214)],[46,34,22,17]),rib([(70,40),(96,130),(70,214)],[44,32,18]),rib([(-130,20),(-190,110),(-150,214)],[52,36,18]),rib([(-90,40),(-60,130),(-96,214)],[48,34,18]),cr([(-190,-20),(-120,-70),(0,-58),(120,-72),(190,-20),(170,50),(40,76),(-120,74),(-188,40)],True),rib([(-180,-10),(-250,-50),(-290,10),(-340,-20)],[16,11,8,4]),rib([(150,-20),(216,-70),(240,-110)],[52,44,36])],sk,1.8)
    d+="".join(C(R.uniform(-160,160),R.uniform(-40,60),R.uniform(4,9),"#2f2a44",INK,.6) for _ in range(44))+"".join(P(rib([(X+k,212),(X+k+8,226),(X+k+18,228)],[9,7,0],8),"#e9e4ea",INK,1) for X in(270,66,-152,-98) for k in(-10,4))
    for X in(-1,1):d+=G(P(rib([(24,-34),(62,-66),(66,-118),(40,-140)],[15,13,8,0],16),YE,INK,1.6),f"translate(256 -140) scale({X} 1)")
    d+=P(cr([(200,-164),(226,-198),(286,-198),(316,-160),(322,-116),(284,-88),(232,-92),(202,-122)],True),"#5d567a",INK,1.8)+"".join(C(X,-150,13,"#f9d35c",INK,1.3)+C(X+3,-149,5,RD)+C(X+3,-149,2.2,"#111") for X in(244,290))+P("M232 -120Q268 -100 308 -122Q296 -92 268 -92Q240 -92 232 -120Z",RD,"#fff",1.4)+"".join(P(f"M{X} -114l5 -15l6 15Z","#fff",INK,.9) for X in(242,288))+P(rib([(206,-150),(180,-172),(168,-160)],[10,8,0],8),"#5d567a",INK,1.4)
    d+=P(cr([(300,-104),(250,-76),(150,-60),(70,-78)]),"none",RD,5)+cloth("M-62 -64C-20 -52 50 -52 78 -72C96 -20 96 30 84 74C40 88 -30 84 -66 70C-80 20 -76 -30 -62 -64Z",RD)
    r=mounted("#2b4fa0","#7c1f2c","#2b2630","#c4382f","crown","#241914",front=(108,-104),back=(-40,-120),motif="#f0d078")[len(hs):]
    return b+at(d+r,480,1050,1.02)+tuft(180,1290,1.5)+tuft(860,1290,1.5)
