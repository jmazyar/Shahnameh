# scenes.py — the opening picture, the ornament between sections, the first paintings, and the parts all paintings share.
import math,os
import lib;from lib import *
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"out","")
def save(n,w,h,b,grain=True):
    open(OUT+n+".svg","w").write(svg(w,h,b,grain));defs.clear()
def horse(x,y,s,col="#2b2630",flip=1,cl="#c4382f",mane="#0f0c14",legs=True):
    """legs=False leaves out the legs and the tail, which the films move by themselves"""
    legs_b=[rib([(150,60),(200,85),(262,62),(290,98)],[26,17,9,8]),rib([(-128,45),(-170,100),(-228,118),(-262,150)],[34,20,9,8])]
    legs_f=[rib([(128,62),(172,122),(236,130),(250,170)],[28,18,9,8]),rib([(-108,48),(-120,122),(-186,152),(-206,196)],[40,22,10,8])]
    hoof=lambda a,b,r:G(P("M-10 -4L10 -4L15 12L-13 12Z",GOLD,INK,1.2),f"translate({a} {b}) rotate({r})")
    body=cr([(-168,-20),(-120,-62),(-30,-52),(70,-62),(150,-46),(182,10),(150,66),(60,72),(-40,62),(-120,80),(-172,38)],True)
    neck=rib([(128,2),(178,-70),(196,-138),(228,-168)],[62,42,27,22])
    head=cr([(206,-186),(236,-192),(262,-168),(296,-128),(300,-108),(282,-100),(262,-112),(232,-130),(208,-150)],True)
    ear=cr([(214,-182),(212,-214),(230,-190)],True);ear2=cr([(228,-186),(232,-216),(242,-186)],True)
    o=""
    if legs:
        o+=feather([(-160,-22),(-230,-60),(-286,-10),(-318,60),(-362,70)],[10,24,22,13,1],mane,mane,8,"#6b5f78")
        o+=union(legs_b,col,1.5)+hoof(296,106,-50)+hoof(-270,154,40)
    o+=union([body,neck,head,ear,ear2]+(legs_f if legs else []),col,1.6)+(hoof(254,176,-15)+hoof(-210,204,20) if legs else "")
    for i in range(9):
        t=i/8;a=(196-68*t+0,-190+122*t);o+=P(rib([(a[0]+18*(1-t),a[1]),(a[0]-22,a[1]+6),(a[0]-30,a[1]+34),(a[0]-52,a[1]+40)],[8,9,6,0],10),mane,"#6b5f78",.8)
    o+=C(256,-156,5,"#fff",INK,1)+C(257,-156,2.8,"#111")+C(290,-116,2.6,"#7d1f14")
    # tack
    o+=P(cr([(282,-104),(262,-138),(232,-186)]),"none",GOLD,4)+P(cr([(250,-116),(268,-128),(286,-138)]),"none",GOLD,4)+P(cr([(276,-112),(180,-60),(70,-78)]),"none","#c4382f",3.5)
    o+=P(cr([(176,-40),(158,8),(120,48)]),"none",GOLD,6)
    for a,b in((172,-24),(162,4),(146,28)):o+=P(f"M{a} {b}l12 20l-20 2Z","#c4382f",INK,1)
    o+=P(cr([(-70,-56),(-120,-10),(-165,10)]),"none",GOLD,5)
    o+=cloth("M-62 -64C-20 -52 50 -52 78 -72C96 -20 96 30 84 74C40 88 -30 84 -66 70C-80 20 -76 -30 -62 -64Z",cl)
    o+=P("M-56 -52C-20 -42 44 -42 70 -58C84 -14 84 26 74 62C36 74 -26 70 -56 58C-68 18 -66 -20 -56 -52Z","none",GOLD,3)
    return o,f"translate({x} {y}) scale({s*flip} {s})"
def rider(robe,trous,skin="#f6d9bd",beard=None,head=None,arm=None,motif=GOLD):
    o=cloth(cr([(-20,-100),(28,-96),(44,-40),(62,10),(20,30),(-36,6),(-44,-40)],True),robe,motif,20)
    o+=P(rib([(6,-52),(52,-18),(66,34),(62,84)],[34,28,19,13]),trous,INK,1.5)+P(cr([(48,78),(76,78),(80,100),(108,110),(104,120),(54,116)],True),"#7a3b22",INK,1.5)
    o+=cloth(cr([(-46,-190),(0,-202),(44,-186),(48,-130),(40,-78),(-32,-78),(-46,-130)],True),robe,motif,20)
    o+=P("M-36 -92C-10 -82 20 -82 42 -90L41 -78C20 -70 -10 -70 -34 -80Z",GOLD,INK,1.2)+C(4,-80,6,"#1f6f78",INK,1)
    return o
def simurgh(baby=True):return "".join(simurgh_parts(baby))
def simurgh_parts(baby=True):
    """[tail feathers…], far wing, body, near wing"""
    o="";parts=[]
    cols=[("#c4382f","#f0a03c"),("#1f6f78","#8fd0b8"),("#d9762b","#f6dc8b"),("#2b4fa0","#8fb3e6"),("#a8396b","#f3a9c0"),("#3f8a5a","#cfe39a")]
    tails=[[(-60,20),(-230,-60),(-380,60),(-560,-20),(-720,80)],[(-60,30),(-220,30),(-390,150),(-560,90),(-700,210)],[(-50,40),(-190,110),(-330,260),(-500,220),(-610,350)],[(-40,46),(-140,180),(-220,350),(-390,360),(-450,500)],[(-60,14),(-200,-130),(-370,-60),(-520,-150),(-690,-90)],[(-30,46),(-80,210),(-90,390),(-220,470),(-240,600)]]
    for (a,b),t in zip(cols,tails):parts.append(feather(t,[10,20,25,19,2],a,b,15))
    def wing(ox,oy,a0,a1,L,n,flip):
        w=""
        for k in range(n):
            u=k/(n-1);a=math.radians(a0+(a1-a0)*u);l=L*(1-.42*u);c,d=cols[(k)%4]
            p=[(ox,oy),(ox+math.cos(a-.16)*l*.5,oy+math.sin(a-.16)*l*.5),(ox+math.cos(a)*l,oy+math.sin(a)*l),(ox+math.cos(a+.13)*l*1.13,oy+math.sin(a+.13)*l*1.13)]
            q=sample(p,20);w+=P(rib(p,[9,21,19,0],20),c,INK,1.4)+P(rib(p,[4,11,9,0],20),d,"none",0,.85)+P(cr(q),"none","#fff6da",1.4)
        for ring,(rr,cc) in enumerate(((.56,"#f0c25a"),(.43,"#3f8a9a"),(.3,"#d8532f"),(.17,"#f3d9b0"))):
            for k in range(n+2):
                u=k/(n+1);a=math.radians(a0+(a1-a0)*u);l=L*rr*(1-.3*u);x,y=ox+math.cos(a)*l,oy+math.sin(a)*l
                w+=G(P("M-26 -13C0 -19 24 -14 32 0C24 14 0 19 -26 13Z",cc,INK,1.2)+P("M-18 0L24 0M-4 -9L10 0L-4 9","none",INK,.8,.6),f"translate({x} {y}) rotate({math.degrees(a)}) scale({L/420})")
        return w
    parts.append(wing(20,-10,-62,-8,430,11,1))
    body=cr([(-90,30),(-40,-34),(40,-50),(110,-30),(130,14),(90,62),(10,78),(-60,62)],True)
    neck=rib([(92,0),(160,-26),(196,-86),(248,-104)],[50,30,20,20]);head=cr([(232,-130),(262,-134),(290,-116),(292,-96),(268,-82),(238,-84)],True)
    crest=""
    for k,(a,b) in enumerate(((-150,70),(-128,84),(-106,74),(-172,58))):
        t=math.radians(a);crest+=flame([(248,-126),(248+math.cos(t)*b*.5,-126+math.sin(t)*b*.6),(248+math.cos(t-.4)*b,-126+math.sin(t-.4)*b),(248+math.cos(t-.7)*b*1.3,-126+math.sin(t-.7)*b*1.3)],11,(cols[k][0],cols[k][1],"#fff0c0"))
    m=""
    for r in range(16):
        for c in range(26):
            X,Y=-110+c*17+(8 if r%2 else 0),-150+r*15;m+=P(f"M{X-9} {Y}Q{X} {Y+15} {X+9} {Y}","none","#8c2a1c",1.3)
    legs=[rib([(60,55),(96,96),(120,130)],[17,11,6]),rib([(10,62),(40,110),(70,142)],[17,11,6])]
    o+=union(legs,"#e8a33b")
    for X,Y in((122,134),(72,146)):
        for a in(20,55,90):
            t=math.radians(a);o+=P(rib([(X,Y),(X+math.cos(t)*20,Y+math.sin(t)*16),(X+math.cos(t+.5)*34,Y+math.sin(t+.5)*30)],[5,4.5,0],10),"#e8a33b",INK,1.2)
    if baby:
        o+=G(P(cr([(-62,-14),(-10,-28),(48,-20),(66,6),(40,26),(-20,28),(-60,14)],True),"#c4382f",INK,1.6)+"".join(P(f"M{-42+i*22} {-20}q14 20 4 44","none",GOLD,2.6) for i in range(4))+C(74,-8,21,"#fffdf6",INK,1.3)+G(face(0,0,.82),"translate(78 -4) rotate(70)")+P("M62 -26C76 -40 98 -26 96 -10C88 -20 76 -22 62 -26Z","#fffdf6",INK,1.1),"translate(96 178) rotate(-6)")
    o+=union([body,neck,head],"#e8923a")
    o+=clip(body,m)+clip(neck,m)+P(cr([(60,64),(120,30),(168,-14),(212,-70)]),"none","#f9e2a0",9,.7)
    o+=crest+P("M280 -116C306 -122 326 -106 322 -78C314 -92 300 -94 284 -90Z","#f6dc8b",INK,1.4)+P("M284 -92C296 -92 304 -86 306 -76C296 -78 288 -82 280 -84Z","#d9a93a",INK,1.2)
    o+=P("M252 -112Q264 -122 276 -110Q264 -104 252 -112Z","#fff",INK,1.2)+C(265,-112,4,"#111")+P("M246 -120Q262 -132 280 -120","none",INK,2.2)
    o+=P(rib([(262,-84),(252,-62),(262,-44),(250,-26)],[7,8,5,0],12),"#c4382f",INK,1)
    return parts+[o,wing(30,0,-118,-168,400,11,1)]
W0,H0,X0,EDGE=1000,1400,96,50
def frame(W,H,m,ground,vc,vl):
    """the border: gold lines, a vine on every side and an ornament in the corners; m is its width"""
    o=rect(0,0,W,H,ground)+rect(6,6,W-12,H-12,"none",GOLD,1.8)
    c=(m-10)/2;a=c-9
    for p in((m,c,W-m,c),(m,H-c,W-m,H-c),(c,m,c,H-m),(W-c,m,W-c,H-m)):o+=vine(*p,a,vc,a*4.6,vl,sw=1.4)
    for X in(c,W-c):
        for Y in(c,H-c):o+=shamseh(X,Y,a*.9,8)
    return o
def framed(W,H,ground,vc,vl,inside,over=""):
    """A scene in its border. Scenes are drawn for a window that starts at X0; here they grow to fill the window inside the narrow border."""
    w,h=W-2*X0,H-2*X0;sx,sy=(W-2*EDGE)/w,(H-2*EDGE)/h
    grow=lambda o:G(o,f"translate({f(EDGE-X0*sx)} {f(EDGE-X0*sy)}) scale({sx:.4f} {sy:.4f})")
    return frame(W,H,EDGE,ground,vc,vl)+grow(inwin(X0,X0,w,h,inside))+jadval(EDGE,EDGE,W-2*EDGE,H-2*EDGE)+(grow(over) if over else "")
def nest(x,y,s):
    o=""
    for i in range(70):
        a=R.uniform(-1,1);o+=P(f"M{f(a*95-30)} {f(R.uniform(-8,26))}q30 {f(R.uniform(-16,16))} 62 {f(R.uniform(-14,6))}","none",R.choice(["#7a4a2a","#a8743f","#5a3620"]),3)
    ch=""
    for i,c in enumerate(("#e8923a","#3f8a9a","#d8532f")):
        X=-52+i*50;ch+=P(cr([(X-22,10),(X-20,-24),(X,-44),(X+20,-28),(X+22,10)],True),c,INK,1.4)+P(f"M{X+10} -38L{X+34} -52L{X+20} -28Z","#f6dc8b",INK,1.2)+P(f"M{X+14} -28L{X+32} -26L{X+16} -20Z","#d9a93a",INK,1)+C(X+4,-30,3.4,"#fff",INK,1)+C(X+5,-30,1.6,"#111")+flame([(X-4,-42),(X-10,-56),(X-22,-60)],5)
    return G(ch+o,f"translate({x} {y}) scale({s})")
def goldsky(w,h,y0=0):
    o=rect(0,y0,w,h,lg("#e9bf52","#f0d078","#f6e2a4"))
    for i in range(int(w*h/2600)):o+=C(R.uniform(0,w),R.uniform(y0,y0+h),R.uniform(.7,1.9),R.choice(["#fff3c4","#c98f28"]),x_='opacity=".55"')
    return o
def inwin(x,y,w,h,c):return clip(f"M{x} {y}h{w}v{h}h{-w}Z",c)
# 1 ─ Simurgh & Zal plate
def plate_zal():
    W,H,x=1000,1400,96;w,h=W-2*x,H-2*x
    b=goldsky(W,900)+rect(0,800,W,500,"#6d5590")+cloud(290,190,1.1)+cloud(560,330,.7,-1)+cloud(215,440,.7,-1)
    b+=rocks([(520,560),(640,470),(760,360),(860,420),(960,380)],640,120,[ROCK[0],ROCK[2],ROCK[1]],6)
    b+=rocks([(60,800),(200,760),(330,860),(480,800),(600,880)],380,110,[ROCK[2],ROCK[4],ROCK[0],ROCK[3]],4)
    b+=cypress(850,1075,300)+blossom(200,960,330,seed=5,lean=-.08)
    b+=P(cr([(40,1130),(200,1060),(420,1090),(640,1050),(960,1100),(980,1400),(20,1400)],True),lg("#cfe2b4","#9dc08c"),INK,1.6)+field(110,1105,930,1290,64,1.05)
    st=[(960,1180),(760,1210),(560,1190),(340,1250),(60,1240)];b+=P(rib(st,[24,28,20,30,24],40),"#c9d6de","#4b5f74",2)
    for k in(-14,-5,5,14):b+=P(cr([(a,c+k+3*math.sin(i*2+k)) for i,(a,c) in enumerate(sample(st,30))]),"none","#7f97ab",1.2)
    for a,c in sample(st,17):b+=lump(a+R.uniform(-10,10),c-20,34,18,R.choice(ROCK))+lump(a,c+38,38,20,R.choice(ROCK))
    b+=nest(800,372,1.0)
    o=framed(W,H,"#1a3277","#d9a93a","#e6c36a",b,G(simurgh(),"translate(512 735) scale(.67) rotate(-10)"))
    save("zal",W,H,o)
# hero
def hero():
    W,H=1900,820
    b=rect(0,0,W,H,lg("#15296a","#2a52a8","#5b8bc9"))
    for i in range(150):b+=flower(R.uniform(0,W),R.uniform(0,430),2.6,"#f0d078","#fff",5) if i%3==0 else C(R.uniform(0,W),R.uniform(0,470),1.3,"#f0d078")
    bg=b;b=''
    b+=sunny(1370, 150, 54)
    b+=cloud(760,120,1.1)+cloud(1120,250,.9,-1)+cloud(330,60,.6)
    b+=rocks([(520,690),(700,640),(860,600),(980,640),(1130,560),(1270,400),(1390,340),(1500,390),(1640,300)],430,118,[ROCK[0],ROCK[2],ROCK[1],ROCK[3]],5)
    b+=rocks([(-340,740),(-150,690),(20,740),(160,700),(380,750),(600,730),(800,760)],130,90,[ROCK[4],ROCK[2],ROCK[0]],2)
    b+=cypress(1130,740,230)+blossom(1500,760,330,seed=9,lean=-.12)
    b+=P(cr([(-350,765),(-40,770),(300,745),(700,765),(1100,735),(1660,750),(1680,900),(-360,900)],True),lg("#cfe2b4","#a4c691"),INK,1.6)+field(-290,775,1600,830,60,1)
    b+=nest(1385,362,1.05)+G(simurgh(),"translate(960 372) scale(.72) rotate(-8)")
    save("hero",W,H,bg+G(b,"translate(300 0)"))
# 2 ─ Siavash
def plate_fire():
    W,H,x=1000,1400,96;w,h=W-2*x,H-2*x
    b=rect(0,0,W,520,lg("#17306f","#3a68b5"))+cloud(300,170,.9)+cloud(200,310,.7,-1)
    b+=rocks([(60,440),(180,390),(300,440),(420,400),(560,450)],160,80,[ROCK[0],ROCK[3],ROCK[2]],2)
    b+=P(cr([(20,520),(260,480),(520,510),(980,480),(990,1420),(0,1420)],True),lg("#f3d9c4","#e8bfae"),INK,1.6)+field(110,560,900,1300,70,1.05)
    # palace
    X=600;b+=rect(X,150,340,520,"#f0dcc0",INK,2)
    st=""
    for r in range(13):
        for c in range(9):
            a,d=X+c*40+(20 if r%2 else 0),160+r*40;st+=G(P("M0 -18L5 -5L18 0L5 5L0 18L-5 5L-18 0L-5 -5Z","#1f6f9a" if (r+c)%2 else "#c4382f","#fff3d6",1)+C(0,0,3.4,GOLD),f"translate({a} {d})")
    b+=clip(f"M{X} 150h340v520h-340Z",st)+rect(X,150,340,520,"none",INK,2)
    b+=rect(X-14,250,370,14,GOLD,INK,1.4)+rect(X-14,470,370,48,"#1a3277",INK,1.6)+vine(X-8,494,X+352,494,17,GOLD,60)
    for k in range(9):b+=P(f"M{X-10+k*40} 150v-22l9 -14l9 14v22Z","#1f6f78",INK,1.3)
    # balcony windows
    for xx,ww in((X+26,120),(X+176,120)):
        b+=P(f"M{xx} 466V330C{xx} 300 {xx+ww*.3} 288 {xx+ww/2} 270C{xx+ww*.7} 288 {xx+ww} 300 {xx+ww} 330V466Z","#5a1f2b",GOLD,5)+P(f"M{xx} 466V330C{xx} 300 {xx+ww*.3} 288 {xx+ww/2} 270C{xx+ww*.7} 288 {xx+ww} 300 {xx+ww} 330V466Z","none",INK,1.2)
    b+=cloth(cr([(642,466),(646,400),(672,378),(704,380),(728,404),(732,466)],True),"#2f7a56")+face(686,352,1.05,-1,beard="#8d8478")+crown(686,336,1.05)
    b+=cloth(cr([(792,466),(796,404),(822,380),(852,382),(878,406),(882,466)],True),"#a8396b")+G(P("M-24 30C-32 -10 -24 -34 0 -34C24 -34 32 -10 24 30Z","#f7f3ea",INK,1.2),"translate(836 352)")+face(836,354,1.02,-1,female=False)+crown(836,328,.8)+P(rib([(864,410),(880,384),(858,366)],[10,8,5]),"#a8396b",INK,1.3)+C(854,364,7,"#f6d9bd",INK,1.2)
    b+=P(f"M{X+110} 670V590C{X+110} 560 {X+140} 550 {X+170} 530C{X+200} 550 {X+230} 560 {X+230} 590V670Z","#1f6f78",INK,1.6)+P(f"M{X+170} 540V670","none",GOLD,3)
    # onlookers
    for i,(a,c,rb,t) in enumerate(((170,560,"#2b4fa0","#c4382f"),(258,540,"#d9762b","#1f6f78"),(346,556,"#3f8a5a","#a8396b"),(436,540,"#8a5aa8","#c4382f"))):
        b+=cloth(cr([(a-36,c+130),(a-38,c+70),(a-26,c+34),(a,c+26),(a+26,c+34),(a+38,c+70),(a+36,c+130)],True),rb)+P(rib([(a+24,c+50),(a+38,c+28),(a+20,c+16)],[11,9,6]),rb,INK,1.3)+C(a+14,c+16,7,"#f6d9bd",INK,1.1)+face(a,c,1,beard="#241914" if i%2 else None)+turban(a+1,c-12,1,c2=t)
    # fire back
    def fire(n,y,hmin,hmax,x0=80,x1=930,wd=34):
        L=[]
        for i in range(n):
            a=x0+(x1-x0)*(i+R.uniform(-.3,.3))/n;hh=R.uniform(hmin,hmax);s=R.choice((-1,1))*R.uniform(16,34)
            L.append((hh,flame([(a,y),(a+s,y-hh*.35),(a-s*.8,y-hh*.68),(a+s*1.1,y-hh)],wd*R.uniform(.7,1.15))))
        L.sort(key=lambda t:-t[0]);return "".join(t for _,t in L)
    b+=fire(17,1250,360,560)+fire(17,1262,200,340)
    front=fire(20,1300,110,200)+fire(24,1312,60,110,wd=26)
    hs,tf=horse(490,1010,1.12)
    r=P(rib([(-10,-176),(-90,-196),(-150,-150),(-230,-170)],[12,34,26,0],20),"#f7f3ea",INK,1.4)
    r+=rider("#fbf8ef","#e8e2d2",motif="#d9b45e")
    r+=P(rib([(30,-172),(78,-138),(112,-104)],[17,14,8]),"#fbf8ef",INK,1.5)+C(116,-101,9,"#f6d9bd",INK,1.2)
    r+=P(rib([(-2,-206),(2,-222)],[10,10],4),"#f6d9bd",INK,1.2)+face(4,-238,1.25)
    r+=G(P("M-19 0C-23 -26 -8 -36 0 -56C8 -36 23 -26 19 0Q0 9 -19 0Z",GOLD,INK,1.4)+P("M-17 -7Q0 2 17 -7","none","#c4382f",3)+P(rib([(2,-50),(-8,-76),(-34,-80)],[4,7,0],10),"#f7f3ea",INK,1),"translate(5 -254) scale(1.2)")
    o=framed(W,H,"#7c1f2c","#e6bd5a","#f0d078",b,G(hs+r,tf)+inwin(x,x,w,h,front))
    save("siavash-fire",W,H,o)
# 3 ─ White Div
def plate_div():
    W,H,x=1000,1400,96;w,h=W-2*x,H-2*x
    b=goldsky(W,480)+cloud(260,180,1)+cloud(680,170,.85,-1)
    b+=rocks([(40,470),(180,350),(340,300),(520,260),(700,300),(840,370),(960,440)],760,118,None,7)
    cave=cr([(180,1130),(170,860),(230,640),(370,520),(540,490),(700,540),(820,680),(850,900),(830,1130),(500,1170)],True)
    b+=P(cave,lg("#0f0d1c","#2a2140"),INK,3)
    b+=P(cr([(40,1110),(300,1080),(560,1100),(980,1070),(980,1420),(20,1420)],True),lg("#d9d3a8","#a9bd84"),INK,1.6)+field(110,1130,920,1300,66,1.05)
    b+=cypress(150,640,210)+blossom(880,560,230,seed=12)
    # div
    sk="#e9e4ea"
    dv=""
    arm_b=rib([(70,-250),(150,-300),(170,-400),(120,-440)],[44,34,27,20])
    dv+=union([arm_b],sk,1.8)+P(rib([(140,-560),(118,-450),(100,-330)],[24,17,13],16),"#8a5a3c",INK,1.8)+"".join(C(118+R.uniform(-10,14),-540+k*22,4,"#5a3620",INK,.8) for k in range(5))
    leg1=rib([(-40,-60),(-86,20),(-50,100),(-80,160)],[62,46,30,24]);leg2=rib([(50,-60),(110,10),(90,100),(120,160)],[62,46,30,24])
    tors=cr([(-100,-270),(-30,-310),(50,-306),(108,-262),(112,-160),(84,-50),(0,-20),(-82,-50),(-108,-160)],True)
    arm_f=rib([(-80,-250),(-170,-220),(-230,-150),(-290,-170)],[44,34,26,18])
    dv+=union([leg1,leg2,tors,arm_f],sk,1.8)
    for X,Y in((-84,164),(124,164)):
        for k in(-24,-2,20):dv+=P(rib([(X+k,Y-6),(X+k-8,Y+14),(X+k-20,Y+22)],[11,9,0],8),"#b9a9bd",INK,1.2)
    for k in(-26,-6,14):dv+=P(rib([(-290,-170),(-316,-172+k),(-330,-160+k*1.3)],[9,7,0],8),"#b9a9bd",INK,1.2)
    for k in range(60):
        X,Y=R.uniform(-88,92),R.uniform(-290,-60);dv+=P(f"M{f(X)} {f(Y)}q4 8 -2 14","none","#8f7f9a",1.6)
    dv+=P(cr([(-60,-200),(-30,-180),(-6,-196)]),"none","#8f7f9a",2)+P(cr([(14,-196),(40,-180),(66,-200)]),"none","#8f7f9a",2)+C(4,-110,4,"#8f7f9a")
    dv+=cloth("M-94 -84C-40 -56 50 -56 98 -84L120 6C90 26 70 -4 46 26C20 0 -4 34 -30 8C-60 34 -90 14 -112 6Z","#d9762b","#7d1f14",24)+P("M-94 -88C-40 -60 50 -60 98 -88L98 -74C50 -46 -40 -46 -94 -74Z",GOLD,INK,1.3)
    for X in(-1,1):
        dv+=G(P(rib([(26,-50),(62,-84),(60,-130),(34,-150)],[14,12,8,0],16),"#d9a93a",INK,1.6)+"".join(P(f"M{34+k*8} {-58-k*16}l{16} {-4}","none",INK,1.1) for k in range(4)),f"translate(-14 -350) scale({X} 1)")
    mane=""
    for k in range(15):
        a=math.radians(-205+k*17);X,Y=-14+math.cos(a)*52,-350+math.sin(a)*52
        mane+=P(rib([(X,Y),(X+math.cos(a)*24,Y+math.sin(a)*22+4),(X+math.cos(a+.6)*46,Y+math.sin(a+.6)*42+8)],[15,12,0],8),"#ffffff",INK,1.3)
    dv+=mane+P(cr([(-68,-370),(-40,-404),(10,-406),(42,-372),(40,-326),(8,-294),(-38,-294),(-68,-328)],True),"#1d1826",INK,1.8)
    for X in(-38,8):dv+=C(X,-360,14,"#f9d35c",INK,1.4)+C(X-3,-358,6,"#c4382f")+C(X-3,-358,2.6,"#111")+P(f"M{X-20} {-380}q18 -12 36 2","none","#fff",5)
    dv+=P(cr([(-22,-350),(-34,-330),(-18,-322),(0,-332)]),"none","#8f7f9a",2.4)+P("M-54 -318C-36 -302 6 -302 26 -320C20 -296 -44 -292 -54 -318Z","#c4382f","#fff",1.4)
    for X in(-46,16):dv+=P(f"M{X-6} -314l6 -20l8 20Z","#fff",INK,1)
    for X in(-1,1):dv+=P(rib([(X*40-14,-352),(X*66-14,-366),(X*86-14,-358)],[12,10,0],8),"#1d1826",INK,1.4)
    for a,c in((-150,-232),(150,-300)):dv+=P(rib([(a-22,c-26),(a+22,c+30)],[8,8],4),"#8793a3",INK,1.4)
    dv+="".join(P(rib([(150,-436+k*17),(122,-440+k*17),(100,-430+k*17)],[10,10,7],8),sk,INK,1.4) for k in range(4))
    b+=G(dv,"translate(610 1000) scale(1.05)")
    # Rostam
    rs=P(rib([(-26,-50),(-70,20),(-100,96)],[30,23,15]),"#2b4fa0",INK,1.6)+P(cr([(-122,86),(-88,94),(-82,118),(-48,128),(-52,140),(-118,136)],True),"#7a3b22",INK,1.5)
    rs+=P(rib([(20,-50),(68,10),(62,96)],[32,24,15]),"#2b4fa0",INK,1.6)+P(cr([(44,88),(78,88),(82,110),(116,122),(112,134),(48,132)],True),"#7a3b22",INK,1.5)
    rs+=P(rib([(-40,-196),(-84,-160),(-66,-104),(-20,-96)],[24,19,15,10]),"#c4382f",INK,1.6)
    sh=cr([(-52,-216),(0,-226),(52,-214),(56,-150),(48,-86),(78,-14),(20,0),(-30,-4),(-78,-14),(-46,-86),(-56,-150)],True)
    tig=""
    for r in range(13):
        for c in range(7):
            X,Y=-76+c*26+(13 if r%2 else 0),-216+r*18;tig+=P(rib([(X-9,Y),(X,Y+5),(X+9,Y-1)],[0,3.4,0],6),"#3b1d10","none",0)
    rs+=P(sh,"#eda63c",INK,1.8)+clip(sh,tig)+P(sh,"none",INK,1.8)
    rs+=P("M-48 -100C-16 -88 20 -88 50 -100L50 -82C20 -70 -16 -70 -47 -82Z","#1f6f78",GOLD,2)+C(2,-84,8,GOLD,INK,1.2)
    rs+=P(rib([(-46,-92),(-90,-40),(-120,20)],[7,8,5],10),"#4a2433",GOLD,2)
    rs+=C(-18,-96,9,"#f0c9a4",INK,1.2)
    # sword arm
    rs+=G(P("M-6 0L-5 -170Q2 -196 14 -210Q14 -180 8 -160L7 0Z","#dfe7ee",INK,1.6)+P("M1 -8L4 -170","none","#8fa3b5",1.4)+P("M-20 -4H22V6H-20Z",GOLD,INK,1.3)+rect(-5,6,12,26,"#5a1f2b",INK,1.2),"translate(132 -262) rotate(28)")
    rs+=P(rib([(42,-196),(98,-196),(126,-244)],[25,20,12]),"#c4382f",INK,1.6)+P(rib([(117,-228),(125,-243)],[14,13],5),GOLD,INK,1.4)+C(130,-252,10,"#f0c9a4",INK,1.3)
    rs+=P(rib([(0,-218),(4,-240)],[13,12],4),"#f0c9a4",INK,1.2)+face(6,-258,1.45,skin="#f3cfa9",beard="#7a3a1c")
    # leopard-head helm
    rs+=P(cr([(-24,-268),(-26,-300),(-4,-322),(26,-318),(40,-292),(34,-274),(6,-282)],True),"#f3e3b8",INK,1.6)+"".join(C(a,c,3.2,"#6b3a1c",INK,.6) for a,c in((-14,-296),(-4,-308),(12,-310),(-16,-280),(4,-294),(26,-304)))
    rs+=P(cr([(-14,-314),(-24,-334),(-2,-322)],True),"#f3e3b8",INK,1.4)+P(cr([(16,-320),(24,-338),(32,-312)],True),"#f3e3b8",INK,1.4)+C(18,-296,3.6,"#fff",INK,1)+C(30,-294,3.2,"#fff",INK,1)+C(19,-296,1.5,"#111")+C(31,-294,1.4,"#111")
    b+=G(rs,"translate(290 1090) scale(1.02)")
    o=framed(W,H,"#14504f","#e0b450","#f0d078",b)
    save("seven-labours",W,H,o)
def extras():
    save("band",1400,56,rect(0,0,1400,56,"#1a3277")+vine(0,28,1400,28,22,GOLD,70,"#e6c36a",("#c4382f","#f3efe2","#e58aa0","#6fb0c9")),False)
# ───────── second set
def plate(name,ground,vc,vl,inside):
    save(name,W0,H0,framed(W0,H0,ground,vc,vl,inside))
def at(o,x,y,s=1,flip=1,rot=0):return G(o,f"translate({x} {y}) rotate({rot}) scale({s*flip} {s})")
def ground(y,c1="#cfe2b4",c2="#9dc08c",step=60):
    return P(cr([(40,y+30),(240,y-10),(470,y+14),(700,y-14),(980,y+20),(990,1420),(10,1420)],True),lg(c1,c2),INK,1.6)+field(110,y+44,930,1310,step,.98)
def nightsky(h):
    b=rect(0,0,W0,h,lg("#101f52","#2a52a8","#5b8bc9"))
    for i in range(150):b+=flower(R.uniform(90,910),R.uniform(96,h*.8),2.4,"#f0d078","#fff",5) if i%4==0 else C(R.uniform(90,910),R.uniform(96,h*.9),1.2,"#f0d078")
    return b
def room(floor=760,arch=True,a="#1f6f9a",b="#c4382f",bg="#f3e2c2"):
    o=tiles(90,90,820,floor-90,a,b,bg,30)
    o+=rect(90,96,820,54,"#1a3277",GOLD,2)+vine(96,123,904,123,19,GOLD,74,"#e6c36a")
    if arch:
        for x in(126,692):
            d=archp(x,floor-60,182,400);o+=P(d,GOLD,INK,2)
            d2=archp(x+11,floor-66,160,376);o+=clip(d2,rect(x,200,190,560,lg("#17306f","#6d9bd6"))+cloud(x+60,floor-330,.5)+rect(x,floor-160,190,130,"#a9cb95")+cypress(x+62,floor-80,210)+blossom(x+120,floor-70,230,seed=int(x)+2)+field(x,floor-112,x+190,floor-50,44,.7))+P(d2,"none",INK,1.5)
    o+=rect(90,floor-52,820,52,"#14504f",INK,1.6)+vine(96,floor-26,904,floor-26,18,GOLD,74,"#e6c36a")
    o+=rect(90,floor,820,650,"#e9d3b0")
    for r in range(22):
        for c in range(15):
            X=90+c*60+(30 if r%2 else 0);Y=floor+r*30;o+=P(f"M{X} {Y}l30 15l-30 15l-30 -15Z","#dcc095" if (r+c)%2 else "#f1e0c2","#b99762",.8)+C(X,Y+15,2.4,"#c4382f")
    return o
def mounted(robe,trous,col="#2b2630",cl="#c4382f",hat="crown",beard=None,front=None,motif=GOLD,back=None,mane="#0f0c14",skin="#f6d9bd",tig=False):
    """returns art in the horse's own units, facing right"""
    hs,_=horse(0,0,1,col,1,cl,mane)
    r=""
    if back:r+=arm(-30,-172,*back,robe,17,skin,-1)
    r+=rider(robe,trous,motif=motif)
    if tig:
        t=cr([(-46,-190),(0,-202),(44,-186),(48,-130),(40,-78),(-32,-78),(-46,-130)],True);r+=tiger(t)+P("M-36 -92C-10 -82 20 -82 42 -90L41 -78C20 -70 -10 -70 -34 -80Z","#1f6f78",GOLD,1.6)
    r+=P(rib([(2,-196),(3,-216)],[10,9],4),skin,INK,1.1)+face(4,-236,1.22,skin=skin,beard=beard)
    r+={"crown":lambda:P(cr([(-18,-246),(-14,-262),(5,-269),(26,-260),(26,-246),(6,-253)],True),"#241914",INK,1)+crown(6,-254,1.2),"helmet":lambda:helmet(5,-250,1.2),"leopard":lambda:leopard(5,-252,1.15),"turban":lambda:turban(5,-250,1.2)}[hat]()
    r+=arm(32,-172,*(front or (108,-104)),robe,17,skin,1)
    return hs+r
def bow(hx,hy,dx,dy,pull=70,L=78):
    """bow held at hx,hy, aiming to dx,dy"""
    a=math.degrees(math.atan2(dy,dx))
    return G(P(cr([(-24,-L),(-4,-L*.82),(16,-L*.42),(4,0),(16,L*.42),(-4,L*.82),(-24,L)]),"none",INK,8)+P(cr([(-24,-L),(-4,-L*.82),(16,-L*.42),(4,0),(16,L*.42),(-4,L*.82),(-24,L)]),"none","#c4382f",5)+P(cr([(-4,-L*.8),(16,-L*.42),(4,0),(16,L*.42),(-4,L*.8)]),"none",GOLD,1.6)+P(f"M-24 {-L}L{-pull} 0L-24 {L}","none",INK,1.3)+P(f"M{-pull} 0H58","none","#7a4a2a",3)+P("M54 -5L76 0L54 5Z","#dfe7ee",INK,1)+P(f"M{-pull} 0l-10 -7h16l8 7l-8 7h-16Z","#f7f3ea",INK,.9),f"translate({f(hx)} {f(hy)}) rotate({f(a)})")
def sword(x,y,rot,s=1):return G(P("M-6 0L-5 -120Q2 -146 14 -160Q14 -130 8 -110L7 0Z","#dfe7ee",INK,1.5)+P("M1 -8L4 -120","none","#8fa3b5",1.2)+P("M-18 -4H20V5H-18Z",GOLD,INK,1.2)+rect(-5,5,11,24,"#5a1f2b",INK,1.1),f"translate({x} {y}) rotate({rot}) scale({s})")
def candle(x,y,s=1):return G(P("M-16 0H16L8 -14H4V-70H-4V-14H-8Z",GOLD,INK,1.3)+rect(-4,-104,8,34,"#fbf6ea",INK,1)+flame([(0,-104),(3,-116),(-2,-128),(2,-140)],6),f"translate({x} {y}) scale({s})")
def ewer(x,y,s=1,c="#1f6f78"):return G(P(cr([(-14,0),(-20,-22),(-7,-44),(-8,-66),(8,-66),(7,-44),(20,-22),(14,0)],True),c,INK,1.3)+P(cr([(18,-24),(32,-38),(30,-58)]),"none",INK,4)+P(cr([(-16,-24),(-30,-40),(-8,-60)]),"none",INK,2.4)+vine(-15,-22,15,-22,8,GOLD,15),f"translate({x} {y}) scale({s})")
def fruit(x,y,s=1):return G(P("M-40 -10H40Q30 10 0 12Q-30 10 -40 -10Z",GOLD,INK,1.4)+"".join(C(a,c,9,k,INK,1.1)+P(f"M{a} {c-9}l3 -5","none","#2f6239",1.6) for a,c,k in((-24,-16,"#c4382f"),(-6,-19,"#e8a33b"),(13,-18,"#c4382f"),(28,-15,"#d9762b"),(4,-32,"#c4382f"),(-13,-31,"#a9bd44"))),f"translate({x} {y}) scale({s})")
def pool(x,y,w,h):
    o=P(f"M{x-w/2} {y}L{x-w/3} {y-h/2}H{x+w/3}L{x+w/2} {y}L{x+w/3} {y+h/2}H{x-w/3}Z","#f3e2c2",INK,1.8);w2,h2=w-34,h-24
    d=f"M{x-w2/2} {y}L{x-w2/3} {y-h2/2}H{x+w2/3}L{x+w2/2} {y}L{x+w2/3} {y+h2/2}H{x-w2/3}Z";return o+P(d,"#8fa9c4","#3b5578",1.6)+clip(d,"".join(P(cr([(x-w/2+k*22,y-h/2+r*13+4*math.sin(k*1.6+r)) for k in range(int(w/22)+2)]),"none","#5d7da3",1) for r in range(int(h/13))))+P(f"M{x-7} {y}V{y-40}H{x+7}V{y}Z",GOLD,INK,1.2)+"".join(P(cr([(x,y-40),(x+s*18,y-66),(x+s*34,y-14)]),"none","#eef5fb",2.6) for s in(-1,-.5,.5,1))+"".join(P(cr([(x+a-14,y+c),(x+a,y+c-6),(x+a+13,y+c),(x+a+20,y+c-5)]),"none","#d9762b",4) for a,c in((-w*.25,12),(w*.2,-10)))
def eagle(a,b,up=1):return G("".join(eagle_parts()),f"translate({a} {b})")
def eagle_parts():
    """An eagle in three pieces: right wing, left wing, body."""
    wings=[];cols=("#8a5a3c","#c98f4a","#5a3620")
    for side,(r0,r1) in((1,(-70,-5)),(-1,(-110,-175))):
        w=""
        for k in range(9):
            u=k/8;t=math.radians(r0+(r1-r0)*u);l=170*(1-.36*u);p=[(side*14,-8),(side*14+math.cos(t-.12*side)*l*.55,-8+math.sin(t-.12*side)*l*.55),(side*14+math.cos(t)*l,-8+math.sin(t)*l)];w+=P(rib(p,[6,12,0],14),cols[k%2],INK,1.1)+P(cr(sample(p,10)),"none","#f3d9b0",1)
        for ring,(rr,c) in enumerate(((.5,"#e6bf73"),(.32,"#3f8a9a"),(.18,"#c4382f"))):
            for k in range(8):
                u=k/7;t=math.radians(r0+(r1-r0)*u);l=170*rr*(1-.25*u);w+=G(P("M-12 -6C0 -9 11 -7 15 0C11 7 0 9 -12 6Z",c,INK,.9)+P("M-8 0H11","none",INK,.6),f"translate({f(side*14+math.cos(t)*l)} {f(-8+math.sin(t)*l)}) rotate({f(math.degrees(t))})")
        wings.append(w)
    o=""
    for k in(-26,-13,0,13,26):o+=P(rib([(0,30),(k*.7,62),(k*1.4,98)],[7,9,0],10),cols[abs(k)//13%2],INK,1)
    o+=P(cr([(-22,-14),(0,-26),(22,-14),(18,26),(0,44),(-18,26)],True),"#a8743f",INK,1.4)+"".join(P(f"M{f(-14+c*9+(r%2)*4)} {-8+r*9}q4 6 8 0","none","#5a3620",1) for r in range(5) for c in range(3))
    o+=P(cr([(-13,-22),(-12,-44),(4,-54),(18,-44),(14,-22)],True),"#f3e3b8",INK,1.3)+P(cr([(14,-46),(30,-42),(29,-30),(15,-34)],True),GOLD,INK,1.1)+C(8,-42,3.2,"#fff",INK,.9)+C(9,-42,1.5,"#111")
    return [*wings,o]
PR,TE,GR,OR,BL,PU,RD="#a8396b","#1f6f78","#2f7a56","#d9762b","#2b4fa0","#7a559c","#c4382f"
def plate_zahhak():
    b=room(720,True,"#7c1f2c","#1f6f9a","#efdcb8")+carpet(110,830,780,440,"#1a3277","#7c1f2c")
    b+=at(throne(230,236,"#5a1f2b"),500,860)
    k=person("#1f3b4f","#7a1f2a",hat="crown",beard="#1b1420",seated=True,hands=((70,-64),(-62,-64)),step=15)
    back=serpent([(-30,-128),(-74,-150),(-88,-206),(-46,-236),(-52,-282),(-92,-300)],10)+serpent([(30,-128),(80,-146),(96,-200),(56,-236),(66,-284),(108,-298)],10)
    b+=at(k+back,500,822,1.2)
    b+=at(person("#33304a","#5b6b3a",hat="cap",hatc="#2a2233",beard="#4a3a34",hands=((58,-136),(52,-118)),skin="#cbb9a0",step=15)+G(fruit(0,0,.7),"translate(74 -132)"),244,1090,1.12)
    for x,y,f_,c,d,t in((778,1066,-1,OR,TE,RD),(690,1110,-1,PU,"#e6bf73",GR)):b+=at(person(c,d,hat="turban",hatc=t,beard="#241914" if x>700 else None,hands=((38,-140),(16,-150))),x,y,1.0,f_)
    b+=candle(368,884,1.3)+candle(632,884,1.3)+fruit(430,1150,1.3)+ewer(530,1168,1.3)+fruit(620,1220,1.1)
    plate("zahhak","#3a1420","#d9a93a","#e6bd5a",b)
def plate_sohrab():
    b=goldsky(W0,560)+cloud(230,190,1.0)+cloud(650,240,.8,-1)
    b+=rocks([(60,560),(200,440),(340,520),(470,470),(620,540),(780,400),(940,460)],420,112,None,6)
    b+=ground(850,"#ead9b4","#c9c08e")+cypress(160,900,330)+blossom(850,890,300,c="#fff3f0",seed=8)
    hs,_=horse(0,0,1,"#c76a3a",1,TE,"#7a2f1c");b+=at(hs,330,800,.74)
    hs,_=horse(0,0,1,"#5c6a80",1,OR,"#2b3344");b+=at(hs,700,800,.72,-1)
    b+=P(cr([(210,1210),(360,1160),(640,1170),(810,1220),(640,1260),(330,1262)],True),"#b9b07a","none",0,.5)
    # Rostam sits, Sohrab lies across his lap
    ro=person(GR,None,hat="leopard",beard="#7a3a1c",seated=True,hands=((74,-62),(-66,-54)),skin="#f3cfa9",step=15)
    ro=ro.replace("","",0)
    b+=at(ro,440,1190,1.42)
    tun=cr([(-40,-140),(-20,-150),(20,-150),(42,-138),(46,-100),(38,-62),(-36,-62),(-46,-100)],True)
    b+=at(tiger(tun)+P(rib([(1,-140),(2,-158)],[9,8],4),"#f3cfa9",INK,1.1)+face(2,-178,1.12,skin="#f3cfa9",beard="#7a3a1c")+leopard(3,-194,1.12),440,1190,1.42)
    so=person(BL,RD,hat="none",hands=((38,-70),(-52,-120)),step=15)
    b+=at(so,770,1176,1.16,1,-83)
    b+=at(arm(0,0,92,24,GR,17,"#f3cfa9",1),482,1016,1.42)
    b+=at(helmet(0,0,1.1),276,1240,1.2,1,-24)+sword(690,1262,78,1.0)
    b+=G(C(0,0,46,"#8a2433",INK,2)+C(0,0,36,"none",GOLD,3)+shamseh(0,0,17,10),"translate(200 1160)")
    plate("sohrab","#14504f","#e0b450","#f0d078",b)
def plate_flight():
    b=nightsky(1400).replace("#101f52","#16307a").replace("#5b8bc9","#a9cdea")
    for x,y,s,q in((230,230,1,1),(720,200,.9,-1),(190,640,.8,1),(820,700,.85,-1),(300,900,1.1,1),(690,940,1.15,-1),(480,1010,.9,1)):b+=cloud(x,y,s,q)
    b+=rocks([(60,1190),(200,1090),(340,1170),(500,1070),(660,1160),(800,1080),(950,1170)],220,90,None,4)+P(cr([(20,1290),(300,1256),(640,1280),(980,1250),(980,1420),(20,1420)],True),"#a9cb95",INK,1.5)+field(110,1280,920,1310,46,.8)
    for x in(200,470,760):b+=cypress(x,1290,120)
    X,Y=500,800
    for a in(-190,190):b+=P(rib([(X+a*.84,Y-10),(X+a*.98,Y-260),(X+a*1.02,Y-470)],[5,5,3],10),GOLD,INK,1.3)
    b+=at(throne(236,220,"#8a2433"),X,Y)
    b+=at(person(TE,"#d9762b",hat="crown",beard="#4a3626",seated=True,hands=((70,-120),(-60,-70)),step=15),X,Y-38,1.18)
    for a in(-190,190):b+=G(P(cr([(-24,0),(-18,-24),(6,-30),(24,-10),(18,16),(-10,20)],True),"#c4544a",INK,1.4)+P(cr([(-12,-4),(2,-14),(14,-2)]),"none","#f3c9b8",3),f"translate({X+a*1.02} {Y-478})")
    for ex,ey in((-236,-250),(236,-250),(-262,10),(262,10)):b+=P(f"M{X+ex} {Y+ey+20}L{X+(100 if ex>0 else -100)*1.36} {Y-10}","none","#7a4a2a",3)+at(eagle(0,0),X+ex,Y+ey,1.16,1 if ex<0 else -1)
    plate("flying-throne","#1f4a7a","#e6bd5a","#f0d078",b)
def plate_bizhan():
    from gilded import C2,LOOK,lining,locks,mix,sleeve
    b=nightsky(600)+C(730,210,40,"#f6e7b0",GOLD,2)+cloud(290,210,.9,1,"#cfd9ee","#5d7dc0")
    b+=rocks([(60,560),(200,470),(360,540),(520,430),(700,520),(860,420),(960,470)],250,104,[("#c9c3e6","#7f78b8","#4d477f"),("#b9d3e6","#6a93bd","#3d648f"),("#e6c9d6","#a5799d","#6b4569")],5)
    b+=ground(690,"#7fa58c","#4f7d6c",58)
    pit=cr([(360,830),(500,806),(650,832),(690,930),(676,1100),(700,1240),(500,1300),(310,1240),(330,1090),(318,930)],True)
    b+=P(pit,"#8a6a4a",INK,2.4);pi2=cr([(394,846),(500,830),(620,848),(650,940),(636,1100),(654,1210),(500,1262),(354,1212),(372,1090),(360,940)],True);b+=P(pi2,lg("#33233f","#130d1c"),INK,2)
    for i in range(34):
        t=i/34*2*math.pi;x,y=505+math.cos(t)*168,1056+math.sin(t)*226
        if y>860:b+=lump(x,y+16,46,24,R.choice(ROCK[:4]))
    def rope(q,w=4):return P(cr(q),"none","#3b2016",w+3)+P(cr(q),"none","#e6bf73",w)
    links=lambda q:"".join(G(P(C2(0,0,5.4) if i%2 else "M-6 0H6","none",INK,4.6 if i%2 else 5.4)+P(C2(0,0,5.4) if i%2 else "M-6 0H6","none","#a9b6c4",2.4),f"translate({x:.1f} {y:.1f}) rotate({math.degrees(math.atan2(d-y,c-x)):.0f})") for i,((x,y),(c,d)) in enumerate(zip(sample(q,int(math.dist(q[0],q[-1])/8)+4),sample(q,int(math.dist(q[0],q[-1])/8)+4)[1:])))
    cloth_="#a8987c";d_=mix(cloth_,"#2a1a10",.4)
    yo=person(cloth_,None,hat="none",seated=True,hands=((52,-264),(-20,-60)),bend=(1,-1),hair="#1b1418",sash="#7d6a50")
    left=lambda hx,hy,bend:sleeve(-21,-120,hx,hy,cloth_,lining(cloth_),LOOK[1]["skin"],bend,1) # his left arm reaches across to the rope, so it is drawn last
    yo=yo.replace(left(-20,-60,-1),"").replace(GOLD,d_)
    yo=locks([([(-12,-190),(-23,-172),(-21,-152),(-31,-134),(-27,-122)],[7,8,7,5,.4]),([(12,-192),(22,-176),(21,-158),(28,-142)],[6,6.4,5,.4])],"#1b1418")+yo # his dark hair, grown long in the pit
    yo+=P(cr([(-17,-178),(-21,-192),(-14,-208),(2,-214),(18,-208),(24,-192),(20,-176),(15,-190),(5,-198),(-6,-196),(-13,-189)],True),"#1b1418","#0c080a",1.1)+"".join(P(q,"none","#6b5660",.8,.8) for q in("M3 -212Q-12 -206 -17 -188","M5 -212Q16 -206 20 -188","M2 -207Q-8 -202 -13 -192"))
    yo+=P("M-52 -34l22 -5l5 21l-23 5Z","#8a6f5a",INK,1)+P("M34 -38l20 7l-6 18l-20 -7Z","#7f8a86",INK,1)+"".join(P(q,"none","#f1e6cc",1.2) for q in("M-50 -30l5 -3M-49 -23l5 -3M-30 -35l5 4M-27 -24l5 1","M37 -35l1 6M46 -31l0 6M31 -21l5 4M42 -16l3 -5"))+P("M-14 -118l7 10l-3 9M16 -112l-6 8l5 8","none","#4a3a2a",1.4)+left(47,-150,1).replace(GOLD,d_)
    b+=rope([(318,690),(450,696),(552,780),(567,880),(566,960),(563,1030),(572,1066)])+at(yo,505,1218,1.18)
    # irons on his wrists, with chains to two rings in the ground
    b+=links([(548,1042),(500,1096),(436,1120),(414,1196)])+links([(566,982),(600,1040),(622,1110),(610,1196)])
    b+="".join(P(rib([(x-e*9,y-4),(x+e*9,y+4)],[6,6],4),"#8f9dac",INK,1.5) for x,y,e in((547,1040,.4),(566,981,1)))+"".join(P(C2(x,1204,9),"none",INK,6)+P(C2(x,1204,9),"none","#8f9dac",3) for x in(414,610))
    ro=person(TE,None,hat="leopard",beard="#7a3a1c",hands=((66,-108),(48,-96)),skin="#f3cfa9");b+=at(ro,250,840,1.16)
    b+=at(tiger(cr([(-34,-162),(-20,-184),(20,-184),(34,-162),(30,-104),(44,-48),(-40,-48),(-30,-104)],True))+P(cr([(-30,-106),(0,-100),(30,-106),(30,-94),(0,-88),(-30,-94)],True),TE,GOLD,1.4)+P(rib([(1,-184),(2,-202)],[9,8],4),"#f3cfa9",INK,1)+face(2,-226,1.12,skin="#f3cfa9",beard="#7a3a1c")+leopard(3,-242,1.12)+arm(24,-164,66,-108,TE,16,"#f3cfa9",1),250,840,1.16)
    b+=at(person(PR,"#f0c25a",hat="veil",hatc="#fbf0dc",female=True,hands=((52,-86),(-34,-92)),step=14,motif="#fbf0dc"),786,900,1.0,-1)
    b+=G("".join(P(rib([(740+a,1010),(790-a,1000)],[6,5],5),"#7a4a2a",INK,1.2) for a in(0,14,28))+flame([(742,1000),(728,950),(750,920),(736,870)],22)+flame([(768,1004),(784,950),(764,910),(780,850)],24)+flame([(796,1000),(806,960),(790,930),(806,890)],18),"translate(24 126)")
    plate("bizhan","#1c2350","#d9a93a","#e6c36a",b)
def plate_esfandiar():
    b=goldsky(W0,520)+cloud(300,190,1.05)+cloud(690,170,.8,-1)
    b+=rocks([(60,440),(220,330),(400,430),(560,360),(720,440),(940,330)],420,112,[ROCK[2],ROCK[0],ROCK[4],ROCK[3]],7)
    b+=ground(720,"#dbe6b6","#a9c48f")
    b+=G(simurgh(False),"translate(790 330) scale(.27) rotate(-8)")
    es=mounted("#c9a24a","#7c1f2c","#1d1a24","#7c1f2c","crown","#241914",front=(96,-116),back=(-86,-226),motif="#7c1f2c")
    b+=at(es,640,800,.86,-1)
    st=[(960,990),(760,1000),(560,975),(330,985),(60,960)];b+=P(rib(st,[22,26,20,26,22],40),"#b9cbd8","#4b5f74",2)
    for k in(-16,-5,6,16):b+=P(cr([(a,c+k+3*math.sin(i*2+k)) for i,(a,c) in enumerate(sample(st,30))]),"none","#7f97ab",1.2)
    for a,c in sample(st,15):b+=lump(a,c-24,34,18,R.choice(ROCK))+lump(a,c+42,38,20,R.choice(ROCK))
    rs=mounted("#2f7a56","#2b4fa0","#c76a3a",TE,"leopard","#b9ada0",front=(112,-166),back=(20,-160),mane="#7a2f1c",skin="#f3cfa9",tig=True)
    b+=at(rs+bow(120,-168,.93,-.32,84,84),350,1156,.74)
    b+=cypress(850,1290,230)+blossom(170,900,190,seed=4)
    plate("esfandiar","#7c1f2c","#e6bd5a","#f0d078",b)
def plate_bahram():
    b=goldsky(W0,470)+cloud(250,180,1.05)+cloud(560,230,.7,-1)
    b+=rocks([(60,460),(220,380),(380,440),(560,330),(740,250),(940,300)],640,122,[ROCK[4],ROCK[2],ROCK[0],ROCK[3]],8)
    b+=ground(960,"#cfe2b4","#94bb86")+blossom(170,940,300,seed=21)
    b+=dragon([(880,1240),(740,1180),(830,1060),(930,930),(800,800),(600,850),(480,760),(560,620),(700,560),(640,440)],46,"#2f7f86","#e6d79a",-1,.98)
    r=mounted("#c4382f","#2b4fa0","#e9e2d6",BL,"crown","#241914",front=(104,-196),back=(22,-178),mane="#b9ada0")
    b+=at(r+bow(112,-200,.7,-.72,80,82),330,1096,.88)
    b+=tuft(560,1270,1.4)+tuft(250,1296,1.3)
    plate("bahram-dragon","#1f5a6a","#e6bd5a","#f0d078",b)
def plate_chess():
    b=room(690,True,"#2b4fa0","#d9762b","#f6e7cc")+carpet(116,800,768,480,"#14504f","#7c1f2c")
    b+=at(throne(216,224,BL),500,760)+at(person("#8a2433","#c98f28",hat="crown",beard="#8d8478",seated=True,hands=((66,-80),(-58,-70)),step=15,motif="#fff0c0"),500,722,1.12)
    for x,f_,c,d,t in((230,1,PU,"#e6bf73",TE),(322,1,GR,None,RD),(690,-1,OR,TE,PU),(778,-1,PR,BL,GR)):b+=at(person(c,d,hat="turban",hatc=t,beard="#241914" if x in(230,690) else None,hands=((38,-112),(-30,-96))),x,890,.84,f_)
    b+=at(person("#f3efe2","#2f7a56",hat="turban",hatc=GOLD,beard="#f7f3ea",seated=True,hands=((94,-66),(-50,-66)),step=15,motif="#c98f28"),282,1200,1.32)
    b+=at(person("#d9762b","#7a559c",hat="turban",hatc=TE,beard="#1b1420",skin="#c98f62",seated=True,hands=((66,-116),(-50,-60)),step=15),738,1200,1.32,-1)
    # board
    bx,by=510,1124
    b+=P(f"M{bx-140} {by+30}L{bx-96} {by-62}H{bx+96}L{bx+140} {by+30}V{by+48}H{bx-140}Z","#7a4a2a",INK,1.8)
    for r in range(8):
        for c in range(8):
            def q(u,v):
                w=92+38*v/8;return bx+(u-4)/4*w,by-56+82*(v/8)**1.05
            p=[q(c,r),q(c+1,r),q(c+1,r+1),q(c,r+1)];b+=P("M"+"L".join(f"{f(a)} {f(e)}" for a,e in p)+"Z","#fbf0dc" if (r+c)%2 else "#8a2433",INK,.6)
    for r in range(8):
        for c in range(8):
            if (c<2 or c>5) and (r*3+c)%7!=0 or (r,c) in((3,3),(4,4),(2,4)):
                w=92+38*(r+.6)/8;x=bx+(c+.5-4)/4*w;y=by-56+82*((r+.75)/8)**1.05;k="#dfeaf3" if c<4 else "#d8432f";h=1.25 if c in(0,7) else .85
                b+=P(f"M{f(x-7)} {f(y)}Q{f(x-6)} {f(y-9*h)} {f(x-3)} {f(y-14*h)}H{f(x+3)}Q{f(x+6)} {f(y-9*h)} {f(x+7)} {f(y)}Z",k,INK,1)+C(x,y-18*h,4.6*h,k,INK,1)
    b+=fruit(500,1246,1.2)+ewer(404,1262,1.05)+ewer(604,1262,1.05,RD)
    plate("chess","#1a3277","#d9a93a","#e6c36a",b)
def plate_shirin():
    b=rect(0,0,W0,560,lg("#17306f","#6d9bd6"))+cloud(300,180,1.0)+cloud(220,330,.7,-1)
    b+=rocks([(60,520),(180,420),(310,500),(450,440),(600,520)],340,96,[ROCK[0],ROCK[2],ROCK[3]],5)
    b+=ground(730)+cypress(150,860,300)+blossom(470,820,360,seed=30)
    X=560;b+=tiles(X,210,350,620,TE,RD,"#f3e2c2",28)+merlons(X-10,212,372,BL)
    b+=rect(X-14,232,380,40,"#1a3277",GOLD,2)+vine(X-10,252,X+362,252,14,GOLD,60,"#e6c36a")
    d=archp(X+52,560,236,270);b+=P(d,GOLD,INK,2);d2=archp(X+64,560,212,252);b+=P(d2,"#5a1f2b",INK,1.4)+clip(d2,vine(X+70,340,X+276,340,18,GOLD,60)+P(cr([(X+64,300),(X+100,420),(X+70,560),(X+40,560),(X+40,300)],True),"#c4382f",INK,1.4)+P(cr([(X+276,300),(X+240,420),(X+270,560),(X+300,560),(X+300,300)],True),"#c4382f",INK,1.4))
    b+=clip(d2,at(person("#a8396b","#f0c25a",hat="diadem",female=True,hands=((66,-128),(34,-92)),step=14,motif="#fbf0dc",hair="#1b1118"),X+182,606,1.0,-1))
    b+=rect(X-18,520,392,54,"#14504f",INK,1.8)+vine(X-12,547,X+368,547,18,GOLD,64,"#e6c36a")+rect(X-22,572,400,12,GOLD,INK,1.4)
    d=archp(X+100,830,140,200);b+=P(d,TE,GOLD,5)+P(f"M{X+170} 640V830","none",GOLD,3)+C(X+160,740,4,GOLD,INK)+C(X+180,740,4,GOLD,INK)
    r=mounted("#2f7a56","#7c1f2c","#1b1822","#d9762b","crown",None,front=(92,-218),back=(-20,-120),motif="#f0d078")
    b+=at(r,430,1070,1.0)
    b+=G(flower(0,0,15,"#e58aa0")+flower(16,-10,12,"#c4382f")+P("M0 8q-4 20 -8 30","none","#2f6239",3),"translate(536 838)")
    b+=tuft(180,1290,1.4)+tuft(560,1292,1.3)
    plate("shirin","#7a2a4a","#e6bd5a","#f0d078",b)

