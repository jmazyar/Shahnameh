"""pages.py — the paintings of older stories, drawn again in the richer way of tales.py."""
from tales import *
from episodes import camel, cow, hen

def jm_div(sk,c,legs,tilt=0,horn=YE):
    """a div in the air, holding something up with both hands (at y=-452); legs: hip, knee and foot twice"""
    dk=mix(sk,"#1b1020",.42);lt=mix(sk,"#ffffff",.34);o=P(rib([(-70,-40),(-128,-10),(-120,60),(-168,84)],[9,8,6,3],18),sk,INK,1.6)+flame([(-162,84),(-186,78),(-196,58),(-216,54)],13)
    for q in legs:
        e=q[-1];s=1 if e[0]>q[1][0] else -1;o+=P(rib(q,[48,34,17],22),sk,INK,1.8)+P(cr([(e[0]-13*s,e[1]-12),(e[0]+12*s,e[1]-10),(e[0]+40*s,e[1]+10),(e[0]+36*s,e[1]+20),(e[0]-12*s,e[1]+16)],True),sk,INK,1.6)
        o+="".join(P(f"M{f(e[0]+k*s)} {f(e[1]+10+(k-20)*.14)}l{9*s} 4l{-7*s} 6Z",YE,INK,1) for k in(20,29,38))+P(rib([(e[0]-15,e[1]-22),(e[0]+15,e[1]-22)],[6,6],4),GOLD,INK,1.3)
    tr=cr([(-88,-252),(0,-282),(88,-252),(92,-150),(58,-40),(-58,-40),(-92,-150)],True)
    o+=union([rib([(X*76,-232),(X*146,-306),(X*122,-446)],[38,29,17]) for X in(-1,1)]+[tr],sk,1.8)
    o+=clip(tr,"".join(P(cr(q),"none",dk,2.6,.75) for q in([(-70,-196),(-38,-172),(-3,-186)],[(70,-196),(38,-172),(3,-186)],[(0,-250),(-2,-180),(0,-90)],[(-46,-130),(-18,-122),(0,-130)],[(46,-130),(18,-122),(0,-130)],[(-40,-98),(-16,-92),(0,-98)],[(40,-98),(16,-92),(0,-98)]))+P(cr([(-80,-240),(-86,-150),(-54,-50)]),"none",lt,7,.7))
    o+="".join(P(f"M{f(a)} {f(b)}q-3 9 3 14q6 -5 3 -14Z",dk,"none",0,.75) for a,b in((-60,-228),(-34,-238),(34,-238),(60,-228),(-74,-160),(74,-160),(-60,-110),(60,-110),(-24,-212),(24,-212),(-24,-150),(24,-150),(-72,-196),(72,-196)))
    for X in(-1,1):o+=P(rib([(X*110,-398),(X*142,-396)],[6,6],4),GOLD,INK,1.3)+P(rib([(X*112,-292),(X*138,-268)],[6,6],4),GOLD,INK,1.3)+"".join(P(rib([(X*(110+k*9),-444),(X*(108+k*9),-462)],[6,3],5),sk,INK,1) for k in range(4))
    o+=cloth(cr([(-66,-84),(0,-66),(66,-84),(92,-10),(70,24),(38,-2),(4,34),(-34,0),(-66,26),(-92,-8)],True),c,GOLD,22)+"".join(kr_line(q) for q in([(-40,-66),(-54,-30),(-62,12)],[(-8,-58),(-6,-20),(0,20)],[(34,-66),(50,-30),(60,8)]))+P("M-68 -92C-30 -74 30 -74 68 -92L70 -74C30 -56 -30 -56 -70 -74Z",GOLD,INK,1.4)
    o+=P(cr([(-46,-272),(0,-236),(46,-272)]),"none",INK,8)+P(cr([(-46,-272),(0,-236),(46,-272)]),"none",GOLD,5)+C(0,-232,9,RD,INK,1.4)
    h="".join(P(rib([(X*24,-376),(X*56,-402),(X*62,-436),(X*44,-456)],[12,11,8,0],14),horn,INK,1.5)+P(cr([(X*46,-352),(X*78,-372),(X*72,-340),(X*46,-326)],True),sk,INK,1.4)+C(X*62,-338,6,"none",GOLD,3) for X in(-1,1))
    h+=P(cr([(-52,-346),(-38,-388),(0,-398),(38,-388),(52,-346),(38,-298),(0,-280),(-38,-298)],True),sk,INK,1.8)+"".join(flame([(k*15,-386),(k*18-4,-404),(k*20+5,-416),(k*22,-430)],9) for k in(-1,0,1))
    h+="".join(P(cr([(X*7,-362),(X*22,-374),(X*42,-364)]),"none",dk,6)+C(X*22,-348,11,"#fff3c4",INK,1.4)+C(X*22+2,-347,5,RD)+C(X*22+2,-347,2.2,"#111") for X in(-1,1))+P(cr([(-13,-326),(0,-342),(13,-326),(0,-318)],True),lt,INK,1.3)
    h+=P("M-32 -314Q0 -300 32 -314Q24 -284 0 -284Q-24 -284 -32 -314Z","#7d1f14",INK,1.4)+"".join(P(f"M{X} -310l4 -14l6 15Z","#fff",INK,.9) for X in(-24,16))+"".join(P(f"M{X} -307v8h8v-7Z","#fff",INK,.7) for X in(-10,-1,8))
    return o+G(h,f"rotate({tilt} 0 -290)")
def jm_throne(x,y,s):
    """the jewelled throne with its canopy"""
    g=lg("#f6dc8b","#d9a93a","#b98222",x2=.3);o="".join(P(f"M{X-7} -20V-372H{X+7}V-20Z",g,INK,1.7)+"".join(rect(X-9,k,18,7,(RD,TE)[i%2],INK,1) for i,k in enumerate(range(-350,-40,62))) for X in(-138,138))
    o+=P("M-170 -366C-150 -414 -66 -414 -30 -444C-14 -458 -8 -470 0 -486C8 -470 14 -458 30 -444C66 -414 150 -414 170 -366Z","#1f6f78",GOLD,4)+vine(-136,-386,-46,-402,14,GOLD,50,"#f0d078")+vine(46,-402,136,-386,14,GOLD,50,"#f0d078")+shamseh(0,-412,18,12)+rect(-172,-370,344,15,g,INK,1.6)
    o+="".join(P(f"M{-172+k*21.5} -355h21.5q0 20 -10.75 22q-10.75 -2 -10.75 -22Z",(RD,YE,BL,WH)[k%4],INK,1.1) for k in range(16))
    o+=P("M-108 -20V-232C-108 -276 -52 -280 0 -322C52 -280 108 -276 108 -232V-20Z",g,INK,2)+P("M-92 -24V-224C-92 -262 -46 -266 0 -300C46 -266 92 -262 92 -224V-24Z","#8a2433",INK,1.4)+vine(-74,-50,-74,-226,16,GOLD,56,"#e6c36a")+vine(74,-50,74,-226,16,GOLD,56,"#e6c36a")
    o+=P("M-158 -46H158L172 4H-172Z",g,INK,2)+P("M-148 -38H148L156 -4H-156Z","#1f3a8a",INK,1.3)+vine(-144,-21,144,-21,13,"#f0d078",46,"#f0d078")
    return at(o,x,y,s)
@scene("jamshid","#1a3277")
def _():
    b=rect(0,0,W0,1400,lg("#1f3f98","#4a7ac6","#a9cdec"))+sunny(826,164,38)
    b+=cloud(230,170,.9)+cloud(200,430,.6,-1)+cloud(812,390,.6)
    # the four carriers: two behind, two before
    A,B=((-34,-40),(-64,40),(-26,104)),((34,-40),(70,36),(112,96));c,d=((-34,-40),(-74,30),(-128,86)),((34,-40),(62,46),(34,120))
    b+=at(jm_div("#5f9a72",YE,(A,B),6),408,876,.62)+at(jm_div("#c98a45",TE,(A,B),6),592,876,.62,-1)+cloud(500,900,.9,1,"#dfe9f5")
    b+=at(jm_div("#8f74b4",RD,(c,d),8),252,890,.68)+at(jm_div("#c26a78",OR,(c,d),8),748,890,.68,-1)
    b+=cloud(206,968,.62,1,"#dfe9f5")+cloud(800,968,.62,-1,"#dfe9f5")
    g=lg("#f6dc8b","#d9a93a","#b98222",x2=.3)
    b+=P("M136 530H864L884 594H116Z",g,INK,2.2)+P("M148 539H852L867 585H133Z","#7c1f2c",INK,1.5)+vine(150,562,850,562,18,GOLD,70,"#f0d078")+"".join(C(134+k*48.8,590,7.5,(RD,BL,GR,"#fff6da")[k%4],INK,1.3) for k in range(16))
    b+=jm_throne(500,534,.87)+fig(500,496,WH,"#c98f28","crown",1.2,1,"#241914",((62,-116),(-52,-72)),True,motif="#c4382f",collar=True)
    b+=fig(222,528,GR,YE,"turban",1.04,1,None,((56,-150),(36,-104)),hc=RD)+P(rib([(286,378),(296,314),(282,266)],[5,20,3],14),WH,INK,1.4)+P("M284 384L277 406","none",GOLD,7)
    b+=fig(778,528,PU,YE,"turban",1.04,-1,"#8d8478",((48,-118),(30,-116)),hc=TE)+fruit(732,410,.8)
    # the people below
    H=[(50,1110),(190,1076),(340,1108),(500,1080),(660,1110),(810,1072),(950,1110)]
    b+=peek((330,664),1056,.6,2,("turban","cap"))+P(cr([(40,1130),(190,1090),(340,1122),(500,1094),(660,1124),(810,1086),(960,1130),(990,1400),(10,1400)],True),"#d3cbe2","none",0)+crest(H,48,2)+P(cr([(40,1160),(300,1140),(620,1156),(980,1136),(990,1420),(10,1420)],True),lg("#d6e8bd","#9dc08c"),INK,1.6)+grass(100,1176,910,1300,step=42,big=8)
    b+=sc_gems([(196,1060),(290,1010),(400,1044)],9,12,.9)+sc_gems([(600,1044),(710,1010),(806,1060)],9,12,.9)
    U=((60,-236),(-54,-222));q=lambda x,y,c,d,h,f_,k,**z:fig(x,y,c,d,h,.8,f_,k,U,tilt=-12,**z)
    b+=q(158,1268,GR,None,"turban",1,"#241914")+q(262,1282,PK,BL,"veil",1,None,fem=True,hc=RD,motif=WH)+q(368,1268,RD,BL,"cap",1,"#241914",hc=TE)
    b+=fig(500,1286,OR,GR,"turban",.98,1,None,((46,-84),(-28,-88)),True,tilt=-8,hc=PU)+lute(519,1222,48,.78)+at(arm2(24,-116,50,-52,GR,"#f6d9bd",1),500,1286,.98)
    return b+q(632,1268,BL,RD,"turban",-1,"#8d8478")+q(738,1282,YE,PU,"veil",-1,None,fem=True,hc=WH,motif=WH)+q(844,1268,OR,TE,"turban",-1,None,hc=GR)

def ye_wing(x,w,top,floor,a,s_):
    """a lower wing of the palace, with a balcony from which people look on"""
    o=tiles(x,top,w,floor-top,"#1f6f78","#a8396b","#f2d9b4",22)+rect(x,top,w,40,"#1f3a8a",GOLD,2.4)+vine(x+4,top+20,x+w-4,top+20,14,GOLD,58,"#e6c36a")+merlons(x,top,w,BL,26)
    d=archp(x+24,top+236,w-48,176);o+=P(d,"#2a2a55",GOLD,5)+clip(d,a)+P(d,"none",INK,1.3)+rect(x+12,top+208,w-24,34,"#b23a2c",INK,1.5)+"".join(P(f"M{f(x+18+k*(w-36)/8)} {top+242}l{f((w-36)/16)} -34l{f((w-36)/16)} 34","none",GOLD,1.8) for k in range(8))
    d=archp(x+34,floor,w-68,floor-top-262);return o+P(d,GOLD,INK,2)+clip(d,rect(x,top,w,floor-top,"#a9cdec")+rect(x,floor-70,w,80,"#a9cb95")+cypress(x+w/2-s_*18,floor-30,150)+blossom(x+w/2+s_*22,floor-22,150,seed=5))+P(d,"none",INK,1.5)
@scene("yemen","#5a2a52")
def _():
    b=rect(0,0,W0,560,lg("#2a52a8","#8fb3e6"))+cloud(230,150,.8)+cloud(770,160,.8,-1)
    b+=crest([(60,330),(150,276),(280,300),(420,250),(580,250),(720,300),(850,270),(950,330)],72,2)+P("M60 380H940V760H60Z",lg("#cfe2b4","#a9cb95"),"none",0)
    b+=cypress(268,420,220)+cypress(732,420,220)
    b+=ye_wing(90,190,330,770,peek((158,214),500,.62,3,("cap","turban")),1)+ye_wing(720,190,330,770,peek((790,846),500,.62,1,("turban","cap")),-1)
    b+=sb_iwan(278,444,176,770)+sc_hex(80,770,850,550,"#d9ead9","#5f9f8f",24)+rect(80,762,850,14,"#1f3a8a",GOLD,2)
    # the king
    b+=sb_throne(500,752,262)+fig(500,708,BL,"#8a2433","crown",1.24,1,"#9b8f82",((58,-116),(-46,-72)),True,collar=True,motif="#f0d078")
    b+=fig(306,808,GR,None,"turban",.98,1,None,((40,-104),(24,-96)),hc=PU)+fig(694,808,OR,None,"turban",.98,-1,None,((44,-122),(28,-104)),hc=TE)+fruit(650,684,.72)
    b+=flower_rug(830,304,"#8a2433","#1a3277",112,776)+G(shamseh(0,0,74,16),"translate(500 955) scale(1 .62)")
    for x,y,r,c,v,h,t in((168,1050,PR,"#f0c25a",WH,((40,-108),(-28,-92)),6),(396,1050,"#f0c25a",GR,"#dfeaf3",((44,-128),(-30,-94)),5),(282,1092,PK,BL,RD,((38,-108),(-32,-98)),7)):
        b+=fig(x,y,r,c,"veil",1.2,1,None,h,fem=True,hc=v,motif=WH,step=14,tilt=t)
    for x,y,r,c,h in((604,1050,TE,OR,((52,-142),(-30,-96))),(832,1050,PU,GR,((40,-104),(-30,-94))),(718,1092,RD,BL,((16,-138),(-34,-96)))):
        b+=fig(x,y,r,c,"diadem",1.22,-1,None,h,motif="#f0d078",step=15,tilt=4)
    b+=pool(500,1218,250,112)
    # music and fruit on the terrace
    b+=fig(186,1288,TE,YE,"turban",.98,1,None,((60,-66),(44,-108)),True,hc=RD)+harp(262,1246,.72).replace("#fff6da","#5a3620")+at(arm2(24,-116,62,-70,YE,"#f6d9bd",1),186,1288,.98)
    b+=fig(812,1288,OR,BL,"cap",.98,-1,"#4a3626",((46,-84),(-28,-88)),True,hc=GR)+lute(790,1224,-48,.8)+at(arm2(24,-116,50,-52,BL,"#f6d9bd",1),812,1288,.98,-1)
    return b+fruit(348,1282,1)+ewer(650,1288,1,"#c98f28")

def ij_tent(x,y,s=1):
    """a royal round tent: a latticed wall under an embroidered dome; the front stands open and shows the golden seat"""
    g=lg("#f6dc8b","#d9a93a","#b98222",x2=.3);w="M-250 0V-214H250V0Z";o=P(w,"#8a2433",INK,2)+clip(w,"".join(P(f"M{k} 0l214 -214M{k} 0l-214 -214","none",GOLD,2.6) for k in range(-460,470,24)))+P(w,"none",INK,2)
    for X in(-250,-150,130,230):o+=rect(X,-214,20,214,"#1f6f78",GOLD,2)+vine(X+10,-206,X+10,-8,8,GOLD,40,"#f0d078")
    d=archp(-128,0,256,250);o+=P(d,"#2a2348",GOLD,6)+clip(d,vine(-116,-196,116,-196,22,GOLD,66,"#6f5fa8")+vine(-116,-150,116,-150,22,GOLD,66,"#6f5fa8")+kq_throne(0,-8,.56))+P(d,"none",INK,1.4)
    for q in(1,-1):o+=G(cloth(cr([(0,-262),(128,-214),(112,-150),(132,-96),(150,0),(100,0),(104,-90),(70,-170),(0,-240)],True),"#1f6f78",GOLD,20)+kr_line([(70,-206),(116,-130),(122,-10)])+P(rib([(92,-98),(136,-104)],[8,8],4),GOLD,INK,1.3),f"scale({q} 1)")
    t="M-292 -206C-270 -330 -120 -400 0 -470C120 -400 270 -330 292 -206Z";o+=P(t,YE,INK,2)+clip(t,"".join(vine(math.cos(a)*300,-206+math.sin(a)*60,math.cos(a)*40,-440+math.sin(a)*6,17,"#a8396b",64,"#c4382f") for a in(3.02,2.72,2.3,1.9,1.57,1.24,.84,.42,.12))+"".join(P(f"M0 -480Q{X*.55} -390 {X} -200","none","#c98f28",3) for X in(-250,-180,-90,90,180,250)))+P(t,"none",INK,2)+shamseh(0,-318,52,16)
    o+=P("M-298 -222Q0 -178 298 -222L304 -190Q0 -146 -304 -190Z","#1f3a8a",GOLD,3)+vine(-292,-200,0,-174,12,GOLD,48,"#f0d078")+vine(0,-174,292,-200,12,GOLD,48,"#f0d078")
    o+="".join(P(f"M{f(a)} {f(c)}h24q-1 26 -12 30q-11 -4 -12 -30Z",(RD,WH,TE)[k%3],INK,1.2) for k in range(25) for a in(-300+k*24,) for c in(-191+40*(1-((a+12)/300)**2)+2,))
    return at(o+P("M0 -466V-524","none",INK,5)+C(0,-470,11,g,INK,1.6)+P("M0 -528L64 -514L0 -494Z",RD,INK,1.5),x,y,s)
@scene("iraj","#1f4a7a")
def _():
    b=rect(0,0,W0,700,lg("#2a52a8","#8fb3e6"))+cloud(270,150,.9)+cloud(750,140,.8,-1)
    H=[(50,400),(170,340),(330,372),(500,330),(660,372),(830,334),(950,400)]
    b+=banner(150,420,240,PU,1,76)+banner(262,420,216,BL,1,70)+banner(850,420,240,RD,-1,76)+banner(738,420,216,GR,-1,70)
    b+=peek((130,200,272,728,800,858),282,.6,1)+P(cr([(40,420),(200,372),(360,404),(520,366),(680,404),(830,364),(980,410),(990,700),(10,700)],True),"#d3cbe2","none",0)+crest(H,76,2)+jz_plain(446,"#dcebc6","#a3c892",44,8,lambda x,y:y>860 and 120<x<880)
    b+=chenar(128,760,330,8,.03)+blossom(874,780,300,seed=17,lean=-.04)
    b+=ij_tent(500,856,.98)
    # the men of the brothers, who praise Iraj
    b+=fig(166,900,GR,None,"turban",.95,1,"#241914",((44,-124),(-28,-96)),hc=RD)+fig(840,900,PU,None,"turban",.95,-1,"#241914",((16,-146),(-28,-96)),hc=TE)
    b+=flower_rug(880,340,"#14504f","#7c1f2c",104,792)+vine(150,1200,850,1200,17,GOLD,90,"#f0d078")
    b+=fig(268,1140,PU,"#33304a","crown",1.42,1,"#1b1420",((58,-146),(-34,-98)),collar=True,motif="#f0d078")
    b+=fig(742,1140,"#6f8a45","#7a1f2a","crown",1.42,-1,"#5a3320",((60,-166),(-40,-100)),collar=True,motif="#f0d078",tilt=5)+"".join(at(P("M-9 -240L4 -233M10 -233L19 -240","none","#1b1420",3),x_,1140,1.42,f_) for x_,f_ in((268,1),(742,-1)))
    b+=fig(508,1184,WH,GR,"diadem",1.46,-1,None,((54,-112),(-54,-112)),collar=True,tilt=-3,sash=RD)
    b+=fruit(376,1172,1.1)+ewer(636,1180,1.05,"#c98f28")
    return b+brook([(60,1284),(260,1272),(500,1286),(740,1270),(950,1284)],15)

def gf_fort(x,y):
    """the White Castle on its rock: three towers, an open gate, and people on the wall"""
    o="";t=lambda X,w,top,fl,c:tiles(X,top,w,fl-top,"#1f6f78",OR,"#f2d9b4",22)+rect(X-5,top+8,w+10,32,c,GOLD,2.2)+vine(X,top+24,X+w,top+24,12,GOLD,50,"#e6c36a")+merlons(X-4,top+2,w+8,TE,26)
    o+=fig(x+186,y-250,"#6f5fa8",YE,"turban",.72,-1,"#f7f3ea",((50,-150),(-30,-96)),hc=RD,hair="#f7f3ea")+fig(x+118,y-250,GR,None,"turban",.72,-1,None,((36,-190),(-34,-190)),hc=BL)+fig(x+254,y-250,BL,OR,"helmet",.72,-1,"#241914",((36,-120),(-30,-96)))
    o+=t(x+60,240,y-330,y,"#1f3a8a")
    d=archp(x+122,y,116,196);o+=P(d,"#1f3a8a",GOLD,6)+clip(d,rect(x+122,y-200,116,200,"#3a1f2c"))+P(d,"none",INK,1.4)+"".join(P(f"M{a} {y}V{y-120}Q{a} {y-150} {a+q*34} {y-164}V{y+14}Z","#2b4fa0",GOLD,3)+"".join(C(a+q*k,y-c,3,GOLD) for k in(10,24) for c in(20,50,80,110)) for a,q in((x+122,-1),(x+238,1)))
    for X in(x,x+276):
        o+=t(X,84,y-400,y+8,"#7c1f2c");d=archp(X+22,y-254,40,76);o+=P(d,"#2a2348",GOLD,4)
    return o
def gf_hair():
    """loose hair, streaming back from the head"""
    s=[([(2,-272),(-44,-300),(-96,-268),(-150,-296),(-214,-262)],[12,19,17,11,0]),([(-4,-262),(-52,-276),(-104,-240),(-160,-262),(-228,-222)],[14,22,19,12,0]),([(-8,-246),(-50,-250),(-96,-212),(-146,-226),(-196,-186)],[14,20,16,9,0]),([(-10,-232),(-40,-222),(-76,-186),(-120,-190),(-152,-158)],[10,14,11,6,0])]
    return union([rib(p_,w,26) for p_,w in s],"#17101a",1.4)+"".join(P(cr([(a,b+k) for a,b in p_[:-1]]),"none","#6b5870",1.5,.8) for p_,_ in s for k in(-7,0,7))
@scene("gordafarid","#7c1f2c")
def _():
    b=goldsky(W0,640)+cloud(250,160,.95)+cloud(560,140,.6,-1)
    H=[(50,430),(180,376),(330,410),(470,360),(620,420),(800,400),(950,430)]
    b+=banner(196,440,240,RD,1,76)+banner(318,440,214,TE,1,70)+peek((126,196,264,336,410),318,.6,0,("helmet","helmet","cap"),1)+P(cr([(40,420),(200,372),(360,404),(520,366),(680,404),(830,364),(980,420),(990,700),(10,700)],True),"#d3cbe2","none",0)+crest(H,80,2)
    b+=jz_plain(500,"#dcebc6","#a3c892",46,12,lambda x,y:420<x<890 and 910<y<1000 or x>530 and 1120<y<1290 or x<720 and y>1230)
    b+=gf_fort(536,574)+P(cr([(500,600),(640,570),(800,566),(960,580),(990,660),(760,650),(600,650)],True),"#dcebc6","none",0)+crest([(500,584),(560,566),(636,580)],42,2)+crest([(790,580),(860,566),(930,580)],42,2)
    b+=blossom(160,790,300,seed=17)
    # she rides for the gate, he is close behind
    b+=P("M430 962Q640 936 880 962Q640 990 430 962Z","#6f8a5f","none",0,.35)
    h=kr_ride(PR,BL,"#8a5a3c",YE,"none",None,(108,-112),(-20,-116),mane="#3b2016",run=True,behind=gf_hair(),motif="#f0d078",quiver=TE)
    h+=G(bust(-200,"none",None,False,fs=1.22)+P(cr([(-24,-232),(-32,-262),(-14,-288),(12,-290),(32,-270),(33,-250),(20,-268),(2,-272),(-12,-258),(-16,-236)],True),"#17101a",INK,1.2)+P(cr([(-26,-258),(0,-280),(31,-262)]),"none",GOLD,4)+C(4,-279,4,RD,INK,1),"rotate(3 2 -214)")
    b+=at(h,640,790,.84)
    b+=P("M120 1276Q400 1246 720 1276Q400 1302 120 1276Z","#6f8a5f","none",0,.35)
    b+=at(spear(-20,-60,290,-26)+kr_ride(BL,RD,"#c76a3a",TE,"helmet",None,(120,-214),(60,-112),mane="#7a2f1c",run=True,motif="#f0d078",quiver=RD)+G(helmet(0,0,1.36),"translate(128 -226) rotate(16)")+P(rib([(112,-212),(124,-222),(138,-220)],[6,7,4],8),"#f6d9bd",INK,1.2),414,1090,.88)
    return b+crest([(700,1290),(800,1236),(920,1210)],60,2)

def zr_flag(x,y,h,r=0,s=1):
    """the great banner of Iran: violet, with a golden sun and four coloured tails"""
    c=cloth(cr([(3,-h+6),(80,-h-6),(158,-h+12),(172,-h+66),(160,-h+122),(80,-h+134),(3,-h+124)],True),"#5b3a8a",GOLD,24)+shamseh(84,-h+63,36,14)
    t="".join(P(rib([(156-k*8,-h+22+k*28),(200,-h+14+k*30),(226,-h+30+k*30),(256,-h+18+k*31)],[8,10,8,0],16),q,INK,1.1) for k,q in enumerate((RD,YE,TE,PR)))
    return G(P(f"M0 0V{-h-8}","none",INK,8)+P(f"M0 0V{-h-8}","none","#a8743f",5)+t+c+P(f"M-9 {-h-6}L0 {-h-42}L9 {-h-6}Z",GOLD,INK,1.3),f"translate({x} {y}) rotate({r}) scale({-s} {s})")
def zr_dart(x,y,r,l=430):
    """the spear with two points"""
    o=P(f"M0 {l*.4}V{-l*.6}","none",INK,8)+P(f"M0 {l*.4}V{-l*.6}","none","#7a4a2a",5)+P(f"M-3 {-l*.6+4}C-26 {-l*.6-14} -24 {-l*.6-40} -16 {-l*.6-74}C-8 {-l*.6-40} -6 {-l*.6-24} 0 {-l*.6-18}C6 {-l*.6-24} 8 {-l*.6-40} 16 {-l*.6-74}C24 {-l*.6-40} 26 {-l*.6-14} 3 {-l*.6+4}Z","#dfe7ee",INK,1.6)
    return G(o+rect(-6,-l*.6+2,12,16,GOLD,INK,1.2),f"translate({x} {y}) rotate({r})")
@scene("zarir","#1f5a6a")
def _():
    b=goldsky(W0,620)+cloud(420,160,.85)+cloud(640,214,.55,-1)
    top=[(30,360),(170,330),(310,372),(470,430),(620,420),(780,366),(980,390)]
    # the king and wise Jamasp watch from their hill, the host of Turan stands behind the other
    b+=banner(124,330,170,GR,1,70)+fig(300,372,BL,WH,"turban",.72,1,"#f7f3ea",((40,-206),(-30,-96)),hc=TE,hair="#f7f3ea",tilt=5)+fig(206,340,"#7a1f2a",YE,"crown",.8,1,"#4a3626",((60,-160),(-30,-96)),tilt=5,collar=True)
    b+="".join(spear(x,430,h,q) for x,h,q in((640,190,-3),(716,220,2),(880,200,3)))+banner(690,430,250,DK,-1,74)+banner(850,420,262,OR,-1,74)
    b+=peek((632,704,790,868),282,.6,3,("helmet","cap"),-1)
    b+=crest(top,86,2)+kr_sheet([(20,440),(170,412),(320,450),(480,500),(640,488),(800,444),(980,460)],("#e6e3ee","#d3dfe6","#bcd3b4"))
    b+=grass(100,520,920,1300,"#8f9f86","#6f8a6c",44,12,lambda x,y:y>940 and x<600)
    b+=at(kr_ride(GR,OR,"#f3ece0",RD,"helmet",None,(96,-124),(-30,-112),mane="#b9ada0",run=True,turn=-1,quiver=BL,tilt=6),752,522,.49)
    b+=at(spear(118,-20,330,-34)+kr_ride(PU,GR,"#8a5a3c",TE,"helmet","#1b1420",(108,-126),(60,-112),mane="#3b2016"),760,1112,.56,-1)
    # Zarir in golden mail
    X,Y,s=468,750,1.0;R_="#e0ad3a"
    b+=zr_flag(X-84,Y-116,350,4)
    z=kr_ride(R_,"#7c1f2c","#b5532a",BL,"crownhelm","#5a3a22",None,(-84,-128),mane="#4a1f14",run=True,mail=True,sash=RD,brow=1,tilt=3).replace("#a9b4c6","#ecc04c").replace("#5a667c","#a06a18")
    b+=at(z+G(kr_mace(0,0,0,1.02),"translate(128 -232) rotate(14)")+arm2(32,-172,128,-232,R_,"#f6d9bd",1),X,Y,s)
    # the sorcerer waits behind the rocks
    x,y,q=250,1262,1.0
    k=kr_ride("#33304a","#5b6b3a","#6f7788",DK,"turban","#4a4a52",None,(-20,-96),mane="#2b3344",motif="#8f88b5",skin="#cbb9a0",brow=1,hc="#5b6b3a").replace("#fbf6ea","#3a3148")
    b+=at(k,x,y,q)+zr_dart(x+66,y-196*q,60,370)+at(arm2(32,-172,66,-196,"#33304a","#cbb9a0",1),x,y,q)
    b+=crest([(180,1290),(420,1296),(600,1290)],50,1)+crest([(60,1190),(170,1214),(310,1268),(430,1246),(560,1240),(680,1262)],96,2)
    return b+crest([(800,1290),(880,1240),(960,1200)],76,2,CORAL[3:]+CORAL[:3])

def dq_washing(x,y,w,cs):
    """washed clothes on a line between two poles"""
    o="".join(P(f"M{X} {y+118}V{y-14}","none",INK,9)+P(f"M{X} {y+118}V{y-14}","none","#8a5a3c",6) for X in(x,x+w))+P(f"M{x} {y}Q{x+w/2} {y+22} {x+w} {y}","none",INK,3)
    for i,(c,k) in enumerate(cs):
        X=x+w*(i+.55)/(len(cs)+.1);z=w/len(cs)*.36;Y=y+9
        o+=cloth(cr([(X-z,Y),(X+z,Y),(X+z*1.1,Y+58),(X+z*.5,Y+66),(X,Y+59),(X-z*.5,Y+67),(X-z*1.1,Y+58)],True),c,k,15)
    return o
def dq_chest(x,y,s,r=0):
    """the chest of the little prince, open, lined with silk, with jewels round him"""
    o=P(cr([(-128,30),(-60,44),(0,38),(66,46),(128,30)]),"none","#f4f9fc",4)+P("M-116 -96C-104 -164 104 -164 116 -96Z","#8a4322",INK,2)+P("M-100 -98C-88 -148 88 -148 100 -98Z","#1f3a8a",GOLD,3)+vine(-78,-114,78,-114,12,GOLD,52,"#f0d078")
    o+=cloth(cr([(-108,-72),(-90,-98),(0,-104),(90,-98),(108,-72),(92,-40),(-92,-40)],True),BL,GOLD,18)+sc_babe(-6,-78,.92)+C(-34,-84,8,RD,GOLD,3)
    o+=P("M-116 -62H116L100 34H-100Z","#a8562a",INK,2.2)+P("M-105 -52H105L92 25H-92Z","none",GOLD,3)+vine(-92,-14,92,-14,21,GOLD,62,"#e6c36a")+"".join(rect(X-7,-64,14,98,GOLD,INK,1.3) for X in(-66,66))+rect(-15,-70,30,30,GOLD,INK,1.6)+C(0,-56,5,INK)
    return at(o+sc_gems([(-94,-66),(-84,-72)],4,4,.9)+sc_gems([(86,-72),(98,-66)],4,4,.9),x,y,s,1,r)
@scene("darab","#1f4a7a")
def _():
    b=rect(0,0,W0,620,lg("#1f3f94","#5b8bd0","#cfe3ee"))+cloud(590,170,.9)+cloud(820,250,.5,-1)
    top=[(420,400),(540,372),(660,410),(790,352),(970,370)]
    b+=peek((640,726,850),280,.56,1,("turban","cap"),-1)+crest(top,86,3)+jz_plain(478,"#e4ecd0","#a9c99a",42,9,lambda x,y:770<y<1090 or x<460)
    # the palace of Homay above the river
    b+=cypress(476,740,320)+cypress(548,752,240)+chenar(800,800,420,8,-.06)+blossom(690,790,280,seed=31,lean=-.05)+ab_fence(420,756,480,70)
    b+=sb_iwan(70,330,330,752)+clip("M80 752H470V960H80Z",sb_pave(80,752,390,190))+rect(80,744,390,14,"#1f3a8a",GOLD,2)
    b+=clip("M130 420H346V744H130Z",G(cloth(cr([(120,400),(186,400),(180,500),(146,580),(150,750),(110,750)],True),RD,GOLD,22)+cloth(cr([(356,400),(290,400),(296,500),(330,580),(326,750),(366,750)],True),RD,GOLD,22)))
    # the river
    b+=pz_river([(1010,850),(840,868),(660,920),(500,985),(320,1022),(140,1016),(-20,1000)],[56,60,70,76,78,76,74])
    b+=fig(420,860,"#5d6fb0",None,"veil",.94,-1,None,((16,-206),(34,-116)),fem=True,hc=YE,motif=WH,step=18,tilt=12)+fig(146,872,TE,None,"veil",.94,1,None,((40,-136),(30,-112)),fem=True,hc=RD,motif=WH,step=18)
    b+=fig(254,902,PR,YE,"diadem",1.2,1,None,((78,-150),(56,-120)),fem=True,motif="#c4382f",step=20,sash=TE,tilt=8)
    # the washing-place
    b+=dq_washing(762,1106,128,((WH,BL),(YE,RD)))
    b+=dq_chest(520,985,1.0,-4)
    b+=fig(716,1262,GR,OR,"veil",1.32,-1,None,((78,-128),(66,-104)),fem=True,hc=WH,motif=WH,step=18,tilt=7,sash=RD)
    b+=at(cloth(cr([(-76,-14),(-40,-52),(4,-44),(40,-58),(78,-18),(60,14),(-60,16)],True),WH,BL,18)+P("M-84 -12Q0 10 84 -12L64 44H-64Z","#c98f4a",INK,2)+"".join(P(f"M{-70+k*20} -4L{-56+k*16} 42M{-56+k*20} -2L{-68+k*18} 42","none","#7a4a2a",1.5) for k in range(8))+P("M-84 -12Q0 10 84 -12","none","#7a4a2a",6),500,1236,1.05)
    b+=vg_p(286,1262,"#c98f28","#8a5a3c","cap",1.36,1,"#4a3626",((84,-150),(66,-118)),motif="#f0d078",sash=TE,hc=DK,lean=13,step=18)
    return b+iris(850,1290,1.1,"#d8432f")+iris(140,1286,1.1,"#3d62ad")+iris(620,1290,.8,"#f0b43c")

def qy_silk(x,y,s=1,r=0):
    """the portrait of Alexander on silk; it hangs from a golden rod"""
    d="M-66 -88H66L63 0L68 92Q34 84 0 93Q-34 84 -68 92L-63 0Z"
    o=P(d,"#1f6f78",INK,2)+P("M-57 -80H57L54 0L58 81Q30 75 0 83Q-30 75 -58 81L-54 0Z","none",GOLD,3)+vine(-46,-68,46,-68,8,GOLD,46,"#f0d078")
    o+=C(0,-10,46,"#f6dc8b","#c98f28",2)+clip("M-54 -90H54V74H-54Z",cloth(cr([(-50,90),(-44,46),(-18,28),(18,28),(44,46),(50,90)],True),RD,GOLD,15)+P(cr([(-22,30),(0,24),(22,30),(10,46),(-10,46)],True),GOLD,INK,1.2)+P(rib([(0,30),(1,12)],[10,9],4),"#f6d9bd",INK,1.1))
    o+=P(cr([(-22,-4),(-20,-34),(0,-42),(22,-32),(22,-4)],True),"#241914",INK,1)+face(1,-10,1.3)+crown(2,-29,1.3)
    return G(o+rect(-76,-97,152,12,GOLD,INK,1.6)+C(-78,-91,8,RD,INK,1.3)+C(78,-91,8,RD,INK,1.3)+"".join(P(f"M{k} 90v13","none",GOLD,2) for k in range(-64,66,8)),f"translate({x} {y}) rotate({r}) scale({s})")
def qy_pillar(x,y,h,c):
    """a pillar of coloured stone with golden rings"""
    o=rect(x-13,y-h,26,h,c,INK,1.8)+"".join(P(f"M{x-13} {y-k}l26 -16","none","#f0d078",2.4) for k in range(36,int(h)-30,34))
    return o+"".join(P(f"M{x-22} {Y}H{x+22}L{x+15} {Y-q*20}H{x-15}Z",GOLD,INK,1.6) for Y,q in((y,1),(y-h,-1)))
@scene("alexander-qaydafeh","#7a2a4a")
def _():
    # evening over the garden
    b=rect(0,0,W0,640,lg("#2b3f8a","#8a6fb0","#f3b9a0"))+cloud(280,176,.85,1,"#fdeee0","#8a6fb0")
    b+=peek((150,236,330),324,.58,1,("turban","cap"),1)+crest([(40,430),(160,392),(290,420),(420,380),(540,420)],80,3)+kr_sheet([(20,540),(200,510),(380,536),(560,510)],("#d9e6c6","#a9c99a"))+grass(100,570,470,790,"#7f9a6a","#5f7f55",40,3)
    b+=cypress(140,790,330)+blossom(262,800,350,seed=17,lean=.05)+cypress(404,790,300)
    b+=fig(190,836,GR,None,"turban",.92,1,"#241914",((44,-126),(-30,-96)),hc=RD,sash=RD)+fig(350,836,OR,TE,"turban",.92,-1,None,((40,-210),(-30,-96)),hc=YE)+ab_fence(92,806,372,66)
    # the queen's hall
    b+=tiles(462,190,450,620,GR,PR,"#f6e7cc",22)+rect(462,190,450,54,"#1f3a8a",GOLD,2.4)+vine(468,217,904,217,19,GOLD,70,"#e6c36a")+merlons(462,190,448,BL,28)
    b+=rect(498,262,376,540,"#1f3a8a",GOLD,3)+vine(520,290,640,290,15,GOLD,60,"#f0d078")+vine(852,290,732,290,15,GOLD,60,"#f0d078")
    b+=P(archp(512,802,348,508),GOLD,INK,2);e=archp(524,802,324,492);b+=clip(e,rect(510,280,360,540,"#fbf6ea")+"".join(vine(540+k*49,802,540+k*49,330,16,"#6f98cc",70,"#8fb3e0",("#4a78b8","#b9cfe9","#7fa6d6")) for k in range(7)))+P(e,"none",RD,4)
    b+=sc_hex(90,802,820,510,"#d6e8ee","#7fa9c4",20)+rect(90,792,820,14,"#8a4f2c",GOLD,2)+qy_pillar(480,802,540,"#1f8a94")+qy_pillar(890,802,540,"#8a3a4a")
    b+=pool(204,872,206,66)
    b+=flower_rug(960,320,"#7c1f2c","#1a3277",120,760)
    # the queen shows the portrait
    b+=fig(842,846,TE,None,"veil",1.0,-1,None,((58,-214),(30,-110)),fem=True,hc=YE,motif=WH,step=18)
    b+=kq_throne(664,900,1.2)
    x,y,s=664,850,1.42;b+=fig(x,y,PR,"#f0c25a","diadem",s,-1,None,((74,-186),(86,-110)),True,True,motif="#c4382f",sash=TE,step=18,tilt=5)
    b+=qy_silk(478,742,1.12,-3)+at(arm2(24,-116,74,-138,"#f0c25a","#f6d9bd",1),x,y,s,-1)
    # Alexander, dressed as a messenger, bites his lip
    x,y,s=350,1262,1.5;b+=fig(x,y,BL,None,"turban",s,1,None,((17,-208),(64,-124)),hc=RD,motif="#e6bf73",step=20,sash=GOLD,tilt=-8)
    # a girl plays the harp
    b+=fig(760,1252,GR,PK,"veil",1.22,-1,None,((58,-102),(40,-100)),True,True,hc=WH,motif=WH,step=18,tilt=6)+harp(676,1196,.84)+at(arm2(24,-116,58,-54,PK,"#f6d9bd",1),760,1252,1.22,-1)
    return b+fruit(530,1130,1.25)+ewer(600,1112,1.1,"#c98f28")

def aw_leaf(x,y,z,t,c):return G(P("M0 10L-3 3L-12 5L-7 -2L-11 -9L-3 -7L0 -15L3 -7L11 -9L7 -2L12 5L3 3Z",c,"#1c3b33",.9)+P("M0 9V-10","none","#e9e3b0",.8,.8),f"translate({f(x)} {f(y)}) rotate({f(t)}) scale({z:.2f})")
def aw_head(x,y,s,fem,f_=-1,a=0):
    """one of the heads that grow among the leaves"""
    o=C(0,0,52,"#6f9f88" if fem else "#24573f")+"".join(G(P("M0 -22Q17 -44 0 -68Q-17 -44 0 -22Z",("#dfeee0","#9cc7a6")[k%2] if fem else ("#8fb05a","#4f8a5a")[k%2],"#1c3b33",1)+P("M0 -28V-60","none","#1c3b33",.7),f"rotate({k*30+8})") for k in range(12))
    if fem:o+=P(cr([(-20,-8),(-18,-28),(0,-36),(19,-28),(20,-8),(26,16),(22,38),(8,30),(-10,30),(-25,38),(-27,14)],True),"#241914",INK,1.1)
    o+=face(0,0,1.15,beard=None if fem else ("#7a3a1c","#241914","#f7f3ea")[int(x)%3])+P(cr([(-19,0),(-21,-20),(-8,-33),(8,-33),(20,-20),(18,-3),(11,-15),(2,-20),(-8,-15)],True),"#241914" if fem or int(x)%3<2 else "#e9e3d6",INK,1.1)
    if fem:o+=P(cr([(-19,-16),(0,-25),(19,-16)]),"none",GOLD,3)+C(1,-25,3,RD,INK,.8)
    return at(o,x,y,s,f_,a)
def aw_tree(x,y):
    """the tree with two trunks wound round each other: men's heads on one, women's on the other"""
    M=[(-196,-560),(-110,-694),(-150,-410),(-56,-540)];W=[(66,-690),(156,-590),(76,-420),(166,-440)];r=random.Random(5);o=""
    q=lambda *p:[(x+a,y+b) for a,b in p]
    m=[rib(q((-34,16),(44,-120),(20,-240),(-70,-350),(-110,-470),(-110,-680)),[46,33,29,23,15,6])]+[rib(q(*p),w) for p,w in((((-66,-350),(-110,-380),(-150,-410)),[17,11,6]),(((-106,-450),(-160,-500),(-196,-560)),[13,9,5]),(((-84,-390),(-56,-460),(-60,-540)),[14,9,5]))]
    w=[rib(q((48,18),(-40,-130),(-8,-250),(74,-350),(84,-480),(66,-690)),[44,32,28,22,14,6])]+[rib(q(*p),w_) for p,w_ in((((70,-340),(130,-380),(166,-440)),[17,11,6]),(((84,-470),(130,-530),(156,-590)),[13,9,5]),(((60,-330),(84,-380),(80,-430)),[12,8,5]))]
    o+=union(m,"#8a5a3c",1.8)+union(w,"#cdbfa4",1.8)+clip(f"M{x-160} {y-170}h320v210h-320Z",union(m,"#8a5a3c",1.8))
    for a in(-14,0,13):o+=P(cr(q((-30+a,0),(42+a,-120),(20+a,-236),(-66+a,-340))[1:]),"none","#5a3620",1.5,.6)
    for k in range(9):o+=C(x+60+r.uniform(-14,14),y-300-k*16,r.uniform(3,6),"#9a9a7c")
    for L,cs in((M,("#2f6b4a","#4f8a5a","#b98a34","#3f7a4a")),(W,("#7fb79a","#5f9a86","#b9d8c0","#4f8f7a"))):
        for a,b in L:
            for k in range(34):
                t=r.uniform(0,6.3);d=r.uniform(40,96);o+=aw_leaf(x+a+math.cos(t)*d*1.05,y+b+math.sin(t)*d*.86,r.uniform(1.1,1.6),r.uniform(0,360),r.choice(cs))
    o+="".join(aw_head(x+a,y+b,1.0,False,(-1,-1,1,-1)[i],(-8,4,10,0)[i]) for i,(a,b) in enumerate(M))
    return o+"".join(aw_head(x+a,y+b,(1,1,1.22,1)[i],True,-1,(4,8,-6,10)[i]) for i,(a,b) in enumerate(W))
@scene("alexander-wonders","#3a4a7a")
def _():
    b=nightsky(620)+C(222,196,62,"#f6e7b0",x_='opacity=".18"')+moon(222,196)+cloud(330,250,.7,1,"#cfd9ee","#5d7dc0")+cloud(846,150,.5,-1,"#cfd9ee","#5d7dc0")
    top=[(40,470),(160,420),(300,440),(460,400),(620,430),(780,380),(960,430)]
    b+=peek((860,),360,.56,2,("turban",),-1)+crest(top,88,3,NCORAL)
    b+=kr_sheet([(20,560),(200,515),(420,530),(640,492),(980,510)],("#8fa3bf","#7fa3a0","#5f8f7a"))+grass(100,600,920,1300,"#3f6a5a","#c3d6b4",46,9,lambda x,y:abs(x-672)<90 and y<1060)
    # the men who came with him, behind the rocks
    b+=banner(236,660,300,RD,1,84)+spear(120,700,250,-3)
    b+=at(kr_ride(TE,OR,"#8a5a3c",YE,"helmet","#241914",(96,-150),(30,-110),mane="#3b2016"),164,666,.6)+at(kr_ride(PU,YE,"#2b2630",GR,"turban","#8d8478",(110,-196),(30,-110),hc=RD),272,694,.58)
    b+=crest([(40,800),(150,770),(300,790),(410,830)],70,2,NCORAL)
    b+=aw_tree(672,1040)+"".join(lump(a,c,w,h,NCORAL[k%4][:3]) for k,(a,c,w,h) in enumerate(((602,1056,60,34),(748,1054,70,40),(672,1070,54,26))))
    # Alexander, and the guide who understands the tree
    b+=at(kr_ride(RD,"#dfe7ee","#f1ebe0",BL,"crown",None,(104,-222),(40,-108),mane="#b9ada0",dap="#cfc6c0",tilt=-12,motif="#f0d078"),326,1078,.98)
    b+=fig(800,1262,"#c98f28",PU,"turban",1.32,-1,"#f7f3ea",((52,-216),(-26,-108)),tilt=-8,hc=TE,hair="#8d8478",step=20)
    return b+brook([(970,1306),(700,1296),(420,1310),(40,1300)],13)

def ad_golnar():
    """Golnar on the black horse, with veil and long hair"""
    o=kr_ride(PR,YE,"#26222c",YE,None,None,None,(-24,-104),run=True,motif=WH)
    return o+P(rib([(-26,-236),(-62,-216),(-96,-226),(-140,-206)],[15,20,17,3],16),WH,INK,1.4)+kr_line([(-40,-222),(-76,-216),(-116,-216)],1.6)+bust(-200,"veil",None,True,hatc=WH,fs=1.2)+arm2(32,-172,108,-104,PR,"#f6d9bd",1)
def ad_ram():
    """the great ram at full run"""
    c="#c48c50";w="#f3e3c4"
    o=union([rib([(56,-70),(104,-54),(150,-66)],[17,10,6]),rib([(-60,-70),(-104,-44),(-126,-14)],[22,11,6])],"#a87542",1.4)+P(cr([(-84,-104),(-106,-118),(-104,-94)],True),w,INK,1.2)
    o+=union([rib([(50,-66),(92,-32),(130,-16)],[20,12,6]),rib([(-62,-66),(-80,-28),(-108,4)],[26,13,6]),cr([(-90,-92),(-62,-122),(0,-118),(56,-126),(84,-94),(60,-58),(-10,-54),(-70,-56)],True),rib([(58,-94),(90,-122),(106,-150)],[34,27,20]),cr([(88,-164),(112,-178),(138,-156),(156,-130),(144,-120),(116,-132),(94,-140)],True)],c,1.6)
    for x,y,a in((152,-66,-10),(-130,-10,40),(134,-14,20),(-112,8,40)):o+=G(P("M-7 -5H8L12 7H-9Z","#3b2016",INK,1),f"translate({x} {y}) rotate({a})")
    o+=P(cr([(-66,-60),(-10,-56),(56,-62),(40,-48),(-20,-44)],True),w,INK,1)+P(rib([(78,-78),(98,-104),(112,-128)],[9,17,6]),w,INK,1)
    o+="".join(P(f"M{a} {c_}q-6 5 -13 4","none","#7d5126",1.5,.8) for a,c_ in((-60,-104),(-36,-108),(-10,-104),(16,-110),(-46,-88),(-20,-88),(8,-90),(34,-96),(-66,-80),(-2,-74),(26,-78)))+"".join(P(f"M{a} {c_}l-3 12","none","#8a6a4a",1.3) for a,c_ in((84,-84),(92,-96),(100,-108),(98,-84)))
    o+=C(66,-158,24,"#a87542");h=[(114,-168),(80,-206),(34,-182),(40,-132),(80,-118),(98,-146),(84,-160)];o+=P(rib(h,[17,17,15,12,8,4,1],34),lg("#c9a87a","#7a5a3c"),INK,1.8)
    q=sample(h,24);N=normals(q)
    for i in range(1,21):
        z=lerpw([17,17,15,12,8,4,1],i/24)*.9;a,d=q[i];n=N[i];o+=P(f"M{f(a+n[0]*z)} {f(d+n[1]*z)}L{f(a-n[0]*z)} {f(d-n[1]*z)}","none","#4a3424",1.7)
    return o+C(125,-152,4.6,"#fff",INK,1)+C(126,-152,2.5,"#111")+C(149,-128,2,INK)+P("M136 -121q9 2 14 -2","none",INK,1.3)
@scene("ardashir","#1c2350")
def _():
    b=rect(0,0,W0,700,lg("#4a4f9a","#d98a9f","#f9e2a0"))+"".join(C(x,y,2,"#fff6da") for x,y in((150,130),(420,120),(520,160),(200,190),(840,140)))
    b+=sunny(620,274,56)+cloud(470,170,.75,-1,"#fdeee0","#c9708a")+cloud(810,190,.5,1,"#fdeee0","#c9708a")
    b+=crest([(340,440),(480,400),(620,420),(760,360),(900,330),(980,350)],92,3)
    # the king's castle, still asleep
    b+=cypress(118,560,230)+castle(170,560,210,220,PU,OR,win=((236,470,74,96,vine(236,440,310,440,12,GOLD,38)),),top=NV)+cypress(436,566,190)
    b+=crest([(40,560),(150,540),(290,552),(420,560),(520,590)],54,1)
    b+=kr_sheet([(20,620),(200,590),(420,584),(660,530),(980,520)],("#f3e2b4","#dfd9a4","#b9c78f"))
    # country people look out from behind the hill
    b+=peek((760,836),520,.68,3,("cap","turban"),-1)+crest([(660,640),(760,596),(860,590),(970,560)],62,2)
    b+=chenar(852,960,340,9,-.1)+blossom(150,800,220,seed=15)
    b+=grass(100,650,920,1300,"#8f9a5a","#6f7f45",46,9,lambda x,y:y<730 and x>640)
    b+=at(ad_golnar(),418,840,.88)
    b+=at(kr_ride(BL,"#8a2433","#d3d6e2",RD,"helmet",None,(108,-104),(-66,-118),mane="#7d8496",run=True,dap="#aab0c4",motif="#f0d078",behind=G(cloth(cr([(-24,-26),(24,-26),(32,22),(0,36),(-32,22)],True),"#c98f28","#8a2433",13)+P("M-22 -28Q0 -16 22 -28","none",INK,4),"translate(-104 14)")),602,1092,.91)
    b+=at(ad_ram(),246,1268,1.02)
    return b+crest([(560,1326),(700,1312),(820,1300),(960,1270)],52,1)

def hv_spindle(x,y,s=1,top=60):
    """a spindle that hangs on its thread"""
    return P(f"M{x} {y-top}V{y-28*s}","none","#8a7a5a",1.6)+G(P("M0 -34V44","none",INK,5)+P("M0 -34V44","none","#a8743f",3)+P("M-12 4Q0 -26 12 4Q0 30 -12 4Z","#fffaf0",INK,1.3)+P("M-9 -3l18 5M-10 5l20 5M-7 13l13 4","none","#b8a88c",1)+C(0,34,7,GOLD,INK,1.2),f"translate({x} {y}) scale({s})")
def hv_girl(x,y,r,c,v,s,f_,h,t=0,sp=None):
    """a seated girl; sp: the hand (0 or 1) that lets the spindle hang"""
    o=fig(x,y,r,c,"veil",s,f_,None,h,True,True,hc=v,motif=WH,step=18,tilt=t,sash=(TE if r!=TE else RD))
    if sp is None:return o
    a,b=h[sp];return o+hv_spindle(x+a*s*f_+f_*8,y+(b+(48 if b<-60 else 0))*s+62*s,s*.9,60*s)
def hv_wool(x,y,s=1,c="#b98238"):
    """a basket of cotton"""
    o="".join(C(a,d,14,"#fffaf0",INK,1.2)+P(f"M{a-8} {d+2}q3 -10 11 -7q5 5 -3 8","none","#b8a88c",1.2) for a,d in((-26,-34),(0,-42),(26,-34),(-13,-28),(13,-28)))
    return G(o+P("M-46 -26H46L36 20H-36Z",c,INK,1.7)+"".join(P(f"M{-44+k*2.4} {-16+k*11}H{44-k*2.4}","none","#7a4a2a",1.4) for k in range(3))+"".join(P(f"M{a} -26L{a*.8} 20","none","#7a4a2a",1.2) for a in range(-36,40,12)),f"translate({x} {y}) scale({s})")
def hv_worm(x,y,s,r):
    q=[(-44,8),(-26,-12),(-4,8),(20,-14),(44,-6)];o=P(rib(q,[7,10,11,11,8],30),"#a9c94a",INK,1.7)+"".join(P(f"M{f(a)} {f(c-9)}q5 9 0 18","none","#4f7d2a",1.6) for a,c in sample(q,13)[1:-1])
    return G(o+C(50,-8,12,"#c9dd6a",INK,1.6)+C(54,-11,2.4,"#111")+P("M53 -3q5 2 8 -1M46 -19l-3 -9M54 -19l3 -9","none",INK,1.4),f"translate({x} {y}) rotate({r}) scale({s})")
@scene("haftvad","#2f5a3a")
def _():
    b=rect(0,0,W0,620,lg("#2f62b4","#a9cde6","#f3ead0"))+cloud(270,180,.9)+cloud(560,140,.55,-1)
    b+=crest([(40,440),(180,390),(320,420),(480,350),(640,370),(780,340),(960,330)],94,3)
    # the town gate, and two girls who come late
    b+=castle(664,372,200,150,TE,RD,top=BL)+crest([(610,402),(720,392),(840,400),(960,380)],56,1)
    b+=kr_sheet([(20,540),(200,500),(400,530),(620,470),(980,470)],("#e6e9bf","#c9ddae","#9cc08c"))
    b+=P(rib([(770,480),(700,530),(560,560),(480,640),(500,780),(520,960)],[10,14,17,22,30,40],30),"#efe0b4","#a98f5a",1.4,.9)
    b+=grass(100,560,920,1300,"#7f9a6a","#5f8f55",46,12,lambda x,y:440<x<800 and y<760 or 300<x<760 and y>880)
    b+=fig(706,608,PU,YE,"veil",.72,-1,None,((44,-112),(-30,-96)),fem=True,hc=WH,motif=WH,step=20)+hv_wool(676,534,.42)+fig(780,592,GR,None,"veil",.72,-1,None,((40,-196),(-30,-96)),fem=True,hc=OR,motif=WH,step=20)+hv_wool(752,452,.42)
    b+=cypress(862,740,250)
    # the apple tree
    b+=blossom(214,880,470,seed=14,lean=.08)+"".join(C(a,c,10,RD,INK,1.3)+C(a-3,c-3,2.6,"#f6b9a8") for a,c in((150,486),(206,526),(264,480),(334,504),(388,592),(244,572)))
    b+=crest([(700,820),(800,780),(960,760)],58,1)
    b+=flower_rug(940,300,"#7c1f2c","#1f3a8a",220,570)
    b+=hv_girl(420,884,GR,PK,WH,1.06,1,((66,-128),(30,-84)),4,0)+hv_girl(624,876,BL,YE,"#f3c9d6",1.06,-1,((20,-206),(-58,-120)),9,1)
    b+=hv_girl(816,1000,PU,OR,"#dfeaf3",1.16,-1,((64,-136),(24,-84)),4,0)+hv_girl(190,1060,TE,YE,"#e58aa0",1.16,1,((64,-136),(24,-84)),0,0)
    # their shared meal
    b+=fruit(330,1000,1.1)+G(P("M-46 -6H46Q36 14 0 14Q-36 14 -46 -6Z",GOLD,INK,1.6)+"".join(P(cr([(a-17,c),(a,c-9),(a+17,c),(a,c+6)],True),"#e6b872","#7a4a2a",1.4) for a,c in((-18,-8),(18,-8),(0,-18))),"translate(610 1000)")+ewer(640,1216,1.1)
    x,y,s=470,1240,1.62;b+=hv_girl(x,y,RD,YE,RD,s,1,((92,-142),(56,-84)),6)
    ax,ay=x+92*s+20,y-94*s-20;b+=P("M%d %dq3 -14 13 -18"%(ax-2,ay-30),"none","#5a3620",3.4)+C(ax,ay,35,RD,INK,2)+C(ax-12,ay-12,8,"#f0937f",x_='opacity=".8"')+P(f"M{ax+8} {ay-44}q20 -9 30 5q-18 9 -30 -5Z","#5f9a5a",INK,1.2)+P(cr([(ax+16,ay-20),(ax+34,ay-8),(ax+32,ay+14),(ax+18,ay+4)],True),"#fbeccb",INK,1.3)+hv_worm(ax+60,ay-14,1.15,-10)
    b+=at(P(cr([(80,-86),(92,-92),(100,-101),(94,-106)]),"none",INK,1),x,y,s)
    # the open spindle box of poplar wood
    b+=P("M706 1206H846L866 1160H726Z","#d9a35c",INK,1.7)+box(776,1276,140,66,"#b98238")+"".join(P(rib([(722+k*30,1212),(734+k*30,1186)],[9,7],5),"#fffaf0",INK,1.2)+P(f"M{733+k*30} 1188l5 -14","none","#7a4a2a",3) for k in range(4))
    b+=hv_wool(216,1210,1.2)
    return b+crest([(60,1322),(200,1316),(420,1326),(600,1326),(960,1318)],40,1)

def sr_hide(x,y,s):
    """the empty skin of the donkey, thrown on the floor"""
    c="#a69a8d";k="#6f655c";d=cr([(-190,0),(-170,22),(-176,50),(-206,72),(-176,82),(-136,62),(-60,56),(50,58),(130,62),(178,86),(226,82),(196,58),(178,20),(206,-28),(246,-46),(214,-58),(160,-40),(60,-50),(-60,-52),(-130,-44),(-176,-62),(-196,-52),(-172,-26)],True)
    o=P(rib([(170,12),(230,22),(270,0),(292,22)],[6,5,4,9],14),c,INK,1.4)+P(d,c,INK,2)+clip(d,"".join(P(f"M{R.uniform(-230,200):.0f} {R.uniform(-40,56):.0f}q4 7 -1 13","none",k,1.4,.7) for _ in range(90))+P(cr([(-120,6),(-40,-30),(80,-34),(156,0),(130,34),(20,42),(-70,36)],True),"#ecd3bd",k,2.4))+"".join(P(f"M{a} 36l5 12","none","#f3e2c2",2.4) for a in range(-64,130,18))
    h=P(rib([(-18,-52),(-6,-96),(18,-124)],[9,13,0]),c,INK,1.5)+P(rib([(10,-50),(40,-86),(74,-100)],[9,13,0]),c,INK,1.5)+P(rib([(13,-55),(40,-84),(62,-94)],[3,6,0]),"#e3b3a4","none",0)
    h+=P(cr([(20,-60),(38,-34),(26,-8),(-10,2),(-44,22),(-78,30),(-90,12),(-74,-10),(-40,-36),(-10,-58)],True),c,INK,1.9)+P(cr([(-78,30),(-90,12),(-74,-8),(-58,0),(-56,20)],True),"#ece4d8",INK,1.4)+C(-78,8,2.6,INK)+P("M-10 -33q-14 -3 -20 10q14 3 20 -10Z","#33233f",INK,1.4)+P(cr([(14,-60),(30,-34),(24,-10)]),"none","#5a4a40",7)
    return at(o+at(h,-196,14,1.12),x,y,s)
def sr_bowl(x,y,s):
    """a bowl of warm milk"""
    return G(P("M-34 -4C-32 26 -14 32 0 32C14 32 32 26 34 -4Z","#1f6f9a",INK,1.7)+vine(-26,10,26,10,8,"#f0d078",26,"#f0d078")+P("M-34 -4A34 9 0 0 1 34 -4A34 9 0 0 1 -34 -4Z","#fffdf6",INK,1.5)+"".join(P(f"M{a} -18q-7 -10 0 -20t0 -20","none","#fff",2.6,.85) for a in(-13,3,18)),f"translate({x} {y}) scale({s})")
@scene("shapur-rome","#1c2350")
def _():
    b=nightsky(460)+moon(760,166)+cloud(320,160,.7,1,"#cfd9ee","#5d7dc0")
    # the people of the town keep their feast in the fields, far away
    b+=peek((170,262,350,470,560,850),232,.5,1,("turban","cap"))+"".join(P(f"M{x} 330V204","none","#7a4a2a",4)+flame([(x,206),(x+3,192),(x-3,178),(x+2,162)],9) for x in(216,412,630))
    b+=crest([(40,350),(200,322),(400,340),(560,310),(720,350),(960,300)],74,2,NCORAL)
    # the palace
    b+=tiles(90,440,820,380,BL,OR,"#f6e7cc",24)+rect(90,418,820,50,"#1a3277",GOLD,2.4)+vine(96,443,904,443,18,GOLD,72,"#e6c36a")+merlons(90,418,840,TE,30)
    g=archp(126,820,440,336);b+=P(archp(112,820,468,352),GOLD,INK,2)
    i=nightsky(700)+rect(90,570,520,280,lg("#7fa58c","#5f8f7a"))+grass(110,610,590,820,"#3f6a5a","#b9d0a8",34,3)+blossom(180,650,210,seed=14)+cypress(520,650,170)+blossom(420,630,170,seed=6,c="#fff3f0")
    i+=at(steed("#8a5a3c",GR,"#3b2016"),372,670,.5)+at(steed("#2b2630",RD),288,706,.52)
    b+=clip(g,i)+P(g,"none",INK,1.7)
    # a niche with what she has packed for the ride
    n=archp(640,790,214,270);b+=rect(618,500,258,300,"#1f3a8a",GOLD,3)+P(n,"#fbf6ea",GOLD,5)+clip(n,vine(650,590,846,590,17,"#4a78b8",60,"#7fa6d6",("#7fa6d6","#e58aa0"))+rect(630,752,240,50,"#d9b98a",INK,1.4)+spear(806,790,170,6))
    b+=kr_mace(700,716,-16,.5)+box(732,776,130,58,"#8a2433")+sc_gems([(684,712),(732,700),(782,712)],13,5)
    # the room
    b+=sc_hex(90,820,820,490,"#e9d9bd","#b98f6a",20)+rect(90,812,820,16,"#7c1f2c",GOLD,2)
    b+=flower_rug(900,366,"#5a1f2b","#1a3277",116,768)
    b+=candle(150,930,1.5)+candle(850,930,1.5)
    b+=sr_hide(412,1204,1.0)
    x,y,s=400,1196,1.6;b+=fig(x,y,"#b3a695","#7d7268","none",s,1,"#241914",((70,-128),(40,-104)),True,motif="#5a4a40",sash="#5a3620",step=20,tilt=-5)
    X,Y,z=706,1244,1.52;b+=fig(X,Y,TE,YE,"veil",z,-1,None,((92,-140),(74,-122)),fem=True,hc=RD,motif=WH,step=18,tilt=8,lean=5)
    b+=sr_bowl(538,1040,1.02)
    return b+ewer(846,1250,1.2)

def mn_picture(x,y,s=1):
    """the painted garden in its golden frame; x y is the middle"""
    i="M-104 -146H104V146H-104Z";o=P("M-126 -168H126V168H-126Z",GOLD,INK,2.4)+"".join(vine(*q,6,"#7d1f14",36,"#7d1f14") for q in((-118,-157,118,-157),(-118,157,118,157),(-115,-146,-115,146),(115,-146,115,146)))
    g=rect(-104,-146,208,292,lg("#17306f","#8fb3e6"))+cloud(-30,-112,.36)+shamseh(74,-116,14,12)+crest([(-120,-20),(-50,-52),(20,-30),(120,-60)],34,2)
    g+=P(cr([(-130,20),(-40,6),(40,18),(130,2),(130,170),(-130,170)],True),"#b5d3a2",INK,1.2)+cypress(66,64,140)+blossom(-34,84,180,seed=3)+field(-96,60,110,144,30,.55)+P(rib([(120,84),(50,96),(6,118),(-20,160)],[7,9,12,17]),"#b9c6d3","#4b5f74",1.4)
    for X,Y,c,q in((26,-14,RD,1),(-58,112,BL,1)):g+=at(P(cr([(-16,0),(-4,-9),(10,-12),(17,-7),(9,2),(-4,5)],True),c,INK,1)+P(rib([(-14,0),(-34,5),(-52,14)],[4,4,0],8),YE,INK,.9)+C(11,-8,1.4,"#fff")+P("M17 -8l7 2l-7 2",GOLD,INK,.7),X,Y,1,q)
    return at(o+clip(i,g)+P(i,"none",INK,1.6),x,y,s)
@scene("mani","#14504f")
def _():
    b=goldsky(W0,560)+cloud(250,170,.85)
    # the garden, with people who would like to see too
    hill=[(40,440),(150,396),(270,424),(400,372),(520,410)]
    b+=peek((160,236,330),330,.6,3,("turban","cap","turban"),1)+crest(hill,78,2)+jz_plain(500,"#dcebc6","#a9cb95",36,6)
    b+=cypress(142,800,360)+chenar(300,800,430,8,-.05)+blossom(430,806,300,seed=17)+ab_fence(92,812,400)
    # the palace of Shapur
    b+=sb_iwan(470,434,250,826)+sc_hex(90,822,820,490,"#e6d6ea","#a98aa6",19)+rect(90,812,820,16,"#1f3a8a",GOLD,2)
    b+=clip("M514 330H862V812H514Z","".join(G(cloth(cr([(500,336),(606,336),(590,440),(530,520),(542,800),(490,800),(490,336)],True),RD,GOLD,22)+P(rib([(500,520),(534,526),(550,506)],[7,7,4]),GOLD,INK,1.2),q) for q in("","translate(1376 0) scale(-1 1)")))
    b+=kq_throne(688,850,1.12)+fig(688,806,BL,RD,"crown",1.28,-1,"#241914",((66,-134),(-52,-70)),True,collar=True,motif="#f0d078",sash=TE,tilt=6)
    b+=fig(154,944,"#5d6fb0",YE,"turban",1.02,1,None,((50,-122),(36,-106)),tilt=5,hc=RD)+fruit(212,828,.8)
    b+=flower_rug(940,340,"#1a3277","#14504f",130,740)+G(shamseh(0,0,84,16),"translate(620 1130) scale(1 .6)")
    # his helper holds up the picture
    b+=fig(462,1130,TE,None,"cap",1.2,1,"#241914",(None,None),hc=GR,sash=RD)+mn_picture(462,1090,.98)
    for q in(-1,1):b+=P(rib([(462+q*42,936),(462+q*66,922),(462+q*84,926)],[17,15,10],8),TE,INK,1.5)+P(rib([(462+q*84,926),(462+q*92,934),(462+q*92,948)],[7,7,4],6),"#f6d9bd",INK,1.2)
    b+=fig(238,1262,WH,OR,"turban",1.45,1,"#4a3626",((92,-146),(-46,-92)),collar=True,sash=TE)
    # the high priest objects, another wonders
    b+=fig(850,1112,PU,None,"turban",1.14,-1,"#241914",((20,-142),(8,-126)),hc=GOLD,step=20)+fig(716,1272,GR,None,"turban",1.38,-1,"#8d8478",((62,-160),(-34,-100)),hc="#c98f28",motif="#f0d078",hair="#8d8478",tilt=-4,sash=RD)
    # his colours and brushes
    for k,c in enumerate((RD,YE,BL,GR,WH)):X=346+k*46;b+=P(f"M{X-19} 1262q2 26 19 26q17 0 19 -26Z","#f3efe2",INK,1.5)+G(C(0,0,19,"#fbf6ea",INK,1.4)+C(0,0,14,c),f"translate({X} 1262) scale(1 .42)")
    return b+"".join(G(P("M-3 0L-2 -50H2L3 0Z","#a8743f",INK,1.2)+P("M-4 -50Q-5 -62 0 -72Q5 -62 4 -50Z",c,INK,1),f"translate({X} 1264) rotate({r}) scale(.8)") for X,r,c in((394,-16,RD),(484,18,BL)))

def lo_bricks(d,x,y,w,h,c="#e6c391",l="#b98f5a"):return P(d,c,INK,1.8)+clip(d,"".join(P(f"M{x-20+(r%2)*17+k*34} {y+r*17}h34v17","none",l,1) for r in range(int(h/17)+1) for k in range(int(w/34)+2)))
def lo_dome(x,y,w,h):
    """a small house with a round roof, for the village behind"""
    return P(f"M{x-6} {y-h}C{x+w*.15} {y-h-w*.5} {x+w*.85} {y-h-w*.5} {x+w+6} {y-h}Z","#d39a62",INK,1.6)+lo_bricks(f"M{x} {y}V{y-h}H{x+w}V{y}Z",x,y-h,w,h)+P(archp(x+w*.36,y,w*.28,h*.62),"#5a3620","#a8743f",3)
def lo_skin(x,y,s=1,r=0,c="#7a4a2a"):
    """a leather bag for water, tied at the neck"""
    return G(P("M-4 -92Q-34 -120 0 -132Q34 -120 4 -92","none",INK,6)+P("M-4 -92Q-34 -120 0 -132Q34 -120 4 -92","none","#c9a27a",3)+P(cr([(-24,0),(-38,-34),(-26,-66),(-8,-80),(-12,-96),(12,-96),(8,-80),(28,-64),(38,-32),(24,0)],True),c,INK,1.8)+P("M-12 -82H12","none","#e6bf73",4)+P("M-20 -12Q-30 -36 -14 -62M18 -10Q28 -34 16 -58","none",mix(c,"#ffffff",.3),2),f"translate({x} {y}) rotate({r}) scale({s})")
def lo_house():
    """the poor house of Lonbak: brick, one room, a lamp, a mat and jugs in it"""
    b=P("M88 500C130 400 372 400 414 500Z","#d39a62",INK,2)+"".join(P(f"M{118+k*14} {482-k*21}Q250 {452-k*34} {384-k*14} {482-k*21}","none","#a8743f",1.3) for k in range(3))
    b+=lo_bricks("M96 870V498H406V870Z",96,498,310,372)+"".join(C(118+k*46,512,10,"#a8743f",INK,1.5)+C(118+k*46,512,4,"#7a4a2a") for k in range(7))
    d=archp(196,870,150,300);b+=P(archp(184,870,174,322),"#a8743f",INK,2)
    b+=clip(d,rect(180,540,190,340,lg("#8a5a3c","#e2a860"))+rect(180,800,190,80,"#b98f5a",INK,1.2)+P(archp(226,700,90,90),"#6b4429","#e6c391",3)+at(ewer(0,0,.7),250,698)+at(candle(0,0,.62),294,698)+cloth("M196 826H346L360 866H186Z",RD,GOLD,16))+P(d,"none",INK,2)
    b+=P(archp(116,650,50,84),"#5a3620","#a8743f",4)+P("M141 572V650M118 612H164","none","#a8743f",3)
    return b+P("M362 576H398","none",INK,6)+lo_skin(380,672,.72)+rect(168,868,206,16,"#cdb18a",INK,1.6)
def lo_board(x,y,s=1):
    """the chessboard with its men"""
    o=P("M-62 -22H62L76 26H-76Z","#7a3b22",INK,1.8);T=lambda a,c:(-56+c*0+(a*112)-(c*12)*(1-2*a),-18+c*38)
    for r in range(6):
        for k in range(8):
            q=[T(u/8,v/6) for u,v in((k,r),(k+1,r),(k+1,r+1),(k,r+1))];o+=P("M"+"L".join(f"{f(a)} {f(c)}" for a,c in q)+"Z","#f3e2c2" if (r+k)%2 else "#a8743f","#7a4a2a",.5)
    for i,(a,c,w) in enumerate(((1,1,0),(3,2,0),(4,1,1),(6,3,1),(2,4,0),(5,5,1),(7,2,1),(4,4,0))):X,Y=T((a+.5)/8,(c+.6)/6);o+=P(f"M{f(X-5)} {f(Y)}h10l-3 -8v-4a3 3 0 1 0 -4 0v4Z",WH if w else "#2a2233",INK,1)
    return G(o,f"translate({x} {y}) scale({s})")
def lo_well(x,y):
    """a well with a wheel, a rope and a bucket"""
    o=P(f"M{x-54} {y-46}V{y}Q{x} {y+26} {x+54} {y}V{y-46}Z","#d8c6a4",INK,1.8)+"".join(P(f"M{x-54} {y-46+k*17}Q{x} {y-20+k*17} {x+54} {y-46+k*17}","none","#a08a66",1.2) for k in(1,2))+G(C(0,0,54,"#efe0c0",INK,1.8)+C(0,0,40,"#2a3a52",INK,1.4),f"translate({x} {y-46}) scale(1 .34)")
    for q in(-1,1):o+=P(f"M{x+q*48} {y-40}L{x+q*36} {y-170}","none",INK,10)+P(f"M{x+q*48} {y-40}L{x+q*36} {y-170}","none","#a8743f",6)
    return o+P(f"M{x-54} {y-160}H{x+54}","none",INK,11)+P(f"M{x-54} {y-160}H{x+54}","none","#c98f5a",7)+C(x,y-160,17,"#a8743f",INK,1.8)+P(f"M{x} {y-144}V{y-96}","none","#7a4a2a",3)+P(f"M{x-17} {y-96}H{x+17}L{x+12} {y-64}H{x-12}Z","#7a4a2a",INK,1.6)
@scene("lonbak","#2f5a3a")
def _():
    b=SKY["dusk"](560)+cloud(270,160,.9)+cloud(660,180,.75,-1)
    hill=[(40,440),(180,380),(340,400),(500,350),(660,384),(820,320),(960,350)]
    b+=peek((545,640,790),300,.56,2,("turban","cap","turban"),-1,lambda x:248 if x<700 else 208)+crest(hill,82,3)
    b+=jz_plain(510,"#dcebc6","#a3c48e",42,9,avoid=lambda x,y:x<420 and y<900 or 470<x<900 and y<590)
    b+=lo_dome(470,580,120,84)+lo_dome(618,566,100,74)+cypress(446,600,190)+cypress(872,640,300)+lo_house()
    # Bahram's horse under the tree
    b+=blossom(742,830,470,seed=27,lean=-.04)
    b+=at(steed("#e9e2d6",BL,"#b9ada0"),640,770,.74,-1)
    b+=lo_well(846,934)+lo_skin(150,944,.95,-6)+lo_skin(214,956,.95,5,"#8a5a3c")
    # the meal
    b+=flower_rug(1050,216,"#8a5a3c","#5a3620",130,740)
    b+=fig(286,1226,"#c98f28","#8a5a3c","cap",1.52,1,"#8d8478",((94,-128),(70,-98)),True,hair="#8d8478",tilt=5,sash="#5a3620",hc=RD)
    b+=fig(716,1226,GR,RD,"turban",1.52,-1,"#241914",((84,-120),(-44,-70)),True,tilt=5,motif="#f0d078",sash=TE)
    b+=P(cr([(420,1106),(436,1092),(462,1094),(478,1106),(450,1114)],True),"#e8b565",INK,1.4)+P("M436 1098l8 9M450 1097l8 9","none","#b0762f",1.4)
    b+=fruit(500,1196,1.25)+ewer(424,1216,1.05)+candle(556,1140,.84)+lo_board(500,1250,1)
    return b+iris(120,1296,1)+iris(880,1294,.95,"#f0b43c")+iris(816,1300,.8,"#3d62ad")

def co_lion():
    """a lion that walks to the right, its head turned a little to us; its feet are at y=170. The ears come apart, for the hands of the rider"""
    c="#e3a548";d="#c8853a";l="#f6dda6";q=lg("#eeb75c","#d9963c")
    paw=lambda x,y,k:P(cr([(x-17,y-16),(x+8,y-18),(x+30,y-6),(x+34,y+8),(x+20,y+13),(x-16,y+12)],True),k,INK,1.8)+"".join(P(f"M{x+t} {y-3}q5 6 3 15","none",INK,1.3) for t in(5,14,23))
    o=P(rib([(-168,-32),(-214,-30),(-246,-74),(-232,-128),(-262,-160)],[10,9,8,7,6],30),c,INK,1.8)+P(cr([(-250,-150),(-256,-178),(-280,-200),(-300,-196),(-296,-176),(-282,-156),(-264,-144)],True),"#9c4f26",INK,1.6)+"".join(P(q_,"none","#e0a060",1.3) for q_ in("M-258 -152q-10 -22 -34 -40","M-262 -150q-16 -10 -30 -30"))
    o+=paw(78,156,d)+P(rib([(104,20),(98,70),(80,110),(78,150)],[36,23,16,14]),d,INK,1.8)+paw(-94,156,d)+P(rib([(-118,16),(-96,60),(-116,104),(-94,150)],[44,28,16,14]),d,INK,1.8)
    B=cr([(-180,-34),(-150,-70),(-80,-66),(0,-56),(80,-74),(150,-70),(178,-20),(160,46),(110,66),(30,46),(-50,42),(-110,60),(-166,40)],True);o+=P(B,q,INK,2.2)+clip(B,P(cr([(-90,80),(-60,30),(20,32),(90,56),(160,30),(170,90)],True),l,"none",0,.75)+"".join(P(f"M{a} {b}q8 3 14 0","none",d,1.6) for a in range(-160,150,24) for b in(-44,-22,0,20)))
    o+=paw(172,156,c)+P(rib([(132,0),(150,60),(152,108),(172,150)],[42,28,18,15]),c,INK,2)+paw(-160,156,c)+P(rib([(-132,-6),(-118,54),(-162,104),(-164,150)],[52,34,17,15]),c,INK,2)
    o+=P(cr([(-176,-20),(-150,-62),(-104,-58),(-84,-10),(-96,48),(-124,64),(-160,44)],True),c,"none",0)+P(cr([(-84,-22),(-86,24),(-112,58)]),"none",d,2.6)+P(cr([(92,-30),(96,24),(122,54)]),"none",d,2.6)
    X,Y=196,-76
    for n,r0,r1,w,cs in((26,66,122,17,("#8a4220","#a8562a")),(22,52,96,15,("#b5632c","#c9793a")),(18,36,72,12,("#d08a45","#bf6f33"))):
        for i in range(n):
            a=i/n*2*math.pi+.1;e=1+.16*math.sin(a*3);g=1.12 if math.sin(a)>0 else .92
            o+=P(rib([(X+math.cos(a)*r0*.6,Y+math.sin(a)*r0*.6),(X+math.cos(a)*r0,Y+math.sin(a)*r0),(X+math.cos(a+.16)*r1*.86*g,Y+math.sin(a+.16)*r1*.86*g),(X+math.cos(a+.42)*r1*e*g,Y+math.sin(a+.42)*r1*e*g)],[w*.6,w,w*.7,0],12),cs[i%2],INK,1.2)
    ear="".join(P(cr([(x-17,y+16),(x-19,y-8),(x,y-22),(x+18,y-8),(x+16,y+16)],True),c,INK,1.7)+P(cr([(x-9,y+11),(x-10,y-4),(x,y-12),(x+9,y-4),(x+8,y+11)],True),"#a8562a",INK,1) for x,y in((X-40,Y-52),(X+42,Y-54)))
    h=P(cr([(X-46,Y-26),(X-24,Y-54),(X+6,Y-60),(X+36,Y-50),(X+52,Y-22),(X+48,Y+18),(X+32,Y+46),(X+8,Y+54),(X-18,Y+46),(X-42,Y+18)],True),q,INK,2)
    h+=P(cr([(X-24,Y+20),(X-6,Y+4),(X+22,Y+4),(X+40,Y+20),(X+34,Y+42),(X+8,Y+52),(X-16,Y+42)],True),l,INK,1.4)+P(cr([(X-8,Y+2),(X+9,Y-4),(X+25,Y+2),(X+18,Y+13),(X+8,Y+17),(X-2,Y+13)],True),"#6b3a26",INK,1.3)
    h+=P(f"M{X+8} {Y+17}v8q-12 14 -26 5M{X+8} {Y+25}q12 14 26 4","none",INK,2.2)+P(f"M{X-3} {Y+34}q11 9 22 0q-2 12 -11 12q-9 0 -11 -12Z","#c4382f",INK,1.2)+"".join(C(X+a,Y+e,1.5,"#6b3a26") for a,e in((-14,18),(-10,25),(28,18),(24,25)))
    for a,r in((-22,1),(36,-1)):h+=P(cr([(X+a-13,Y-12),(X+a,Y-20),(X+a+13,Y-13),(X+a+2,Y-6)],True),"#fff",INK,1.6)+C(X+a+2,Y-13,5,"#2a2233")+C(X+a+3.6,Y-15,1.4,"#fff")+P(f"M{X+a-15*r} {Y-25}q{12*r} -8 {25*r} 2","none","#7a3b1c",4)+P(f"M{X+a-r*4} {Y+4}q{r*10} 12 {-r*2} 22","none",d,1.8)
    return o,ear,h+"".join(P(f"M{X+7+a} {Y-54}q{a*.4} 12 {a*.2} 20","none","#a8562a",2.2) for a in(-12,0,12))
def co_boy():
    """the cobbler's boy astride, bent forward: his far arm, his body and his near arm, both hands at the lion's ears"""
    sk="#f6d9bd";o=jz_ride(GR,OR,"cap",None,hc=RD).removesuffix(arm(32,-172,108,-104,GR,17,sk,1))
    return arm(84,-152,220,-148,GR,17,sk,-1),G(o,"translate(22 0) rotate(15 0 -60)"),arm(92,-148,142,-140,GR,18,sk,1)
def co_shop():
    """the cobbler's workshop: a brick house, an awning, shoes on a cord, his mother in the door"""
    d="M96 800V430H330V800Z";o=P("M88 432C130 340 296 340 338 432Z","#d39a62",INK,2)+P("M116 410Q212 372 310 410M140 384Q212 356 286 384","none","#a8743f",1.3)
    o+=P(d,"#e6c391",INK,1.8)+clip(d,"".join(P(f"M{76+(r%2)*17+k*34} {430+r*17}h34v17","none","#b98f5a",1) for r in range(23) for k in range(8)))+"".join(C(118+k*38,446,8,"#a8743f",INK,1.4) for k in range(6))
    a=archp(212,800,96,230);o+=P(archp(202,800,116,248),"#a8743f",INK,1.8)+P(a,"#4a2f28",INK,1.5)
    o+=rect(110,560,84,104,"#4a2f28","#a8743f",5)+rect(110,610,84,6,"#c98f5a",INK,1)
    shoe_=lambda x,y,c,s=1:G(P(cr([(-14,-22),(4,-22),(8,-6),(28,2),(31,12),(-14,12)],True),c,INK,1.4)+P("M-14 -18H4","none",GOLD,3),f"translate({x} {y}) scale({s})")
    o+="".join(shoe_(x,y,c,.8) for x,y,c in((130,600,RD),(166,600,TE),(130,652,YE),(166,652,"#7a3b22")))
    o+=cloth("M100 500H204L216 552H90Z",RD,GOLD,18)+"".join(P(f"M{90+k*18} 552h18q0 14 -9 15q-9 -1 -9 -15Z",(YE,RD,TE)[k%3],INK,1) for k in range(7))
    return o+rect(98,664,108,12,"#a8743f",INK,1.5)
@scene("cobbler","#7a2a4a")
def _():
    b=SKY["day"](600)+cloud(290,160,.95)+cloud(600,200,.6,-1)
    hill=[(40,400),(180,350),(330,376),(460,330),(600,350),(720,320)]
    b+=peek((380,455,530),246,.6,1,("turban","cap","turban"))+crest(hill,80,3)
    b+=jz_plain(474,"#ecdfc0","#d9c596",46,9,avoid=lambda x,y:x<340 and y<830 or x>620 and y<830)
    b+=blossom(486,700,330,seed=9)+co_shop()+br_gate(644,250,270,790)
    d=archp(690,498,170,190);b+=P(d,GOLD,INK,2)+clip(archp(700,498,150,178),rect(690,290,190,230,NV)+fig(746,622,PR,YE,"veil",.86,1,None,((40,-196),(30,-120)),fem=True,hc=WH,motif=WH,tilt=6)+fig(812,628,TE,PK,"veil",.82,-1,None,((36,-130),(30,-110)),fem=True,hc=RD,motif=WH))+P(archp(700,498,150,178),"none",INK,1.4)+rect(676,488,198,32,RD,INK,1.6)+vine(682,504,868,504,11,GOLD,46,"#f0d078")
    # people press against the walls
    b+=fig(262,796,"#4f6f8a",None,"veil",.98,1,None,((14,-152),(-8,-146)),fem=True,hc="#e6bf73",motif=WH,step=18,hair="#b9ada0",tilt=5)
    b+=fig(676,800,"#c98f28",BL,"turban",1.0,-1,"#241914",((56,-168),(-30,-96)),hc=RD,step=20)+fig(764,790,TE,None,"veil",.98,-1,None,((20,-164),(-16,-160)),fem=True,hc="#8fbf9f",motif=WH,step=18)+fig(852,812,PR,YE,"turban",1.02,-1,"#8d8478",((60,-150),(-30,-96)),hc=TE,step=20,hair="#8d8478")
    # the keeper runs after his lion with chain and rope
    K=kr_foot("#8a5a3c",BL,"cap","#241914",(92,-196),(-70,-150),((14,-60),(58,-30),(74,40)),((-10,-60),(-22,0),(-84,30)),(-6,40),motif="#e6bf73",hc=BL,sash=RD)
    b+=at(K,196,1010,1.0)+kr_rope([(292,812),(318,760),(364,752),(372,800),(330,820),(292,812)],4)+kr_rope([(288,818),(262,872),(290,900)],4)+ec_chain([(116,858),(112,920),(136,972)],5,1.0,"#c3cbd6")
    # the boy on the lion
    (o,ear,h),(back,body_,near)=co_lion(),co_boy();b+=at(o+back+ear+h+body_+near,470,1070,1.24)
    return b+"".join(tuft(x,y,1.4) for x,y in((130,1200),(440,1294),(868,1290)))+lump(870,1220,60,34,ROCK[2])+lump(126,1296,56,30,ROCK[0])

def rz_house(x,y,w,h,seed,tile=True):
    """a house without its roof: broken walls, a black doorway, grass on top, bricks fallen before it"""
    r=random.Random(seed);n=9;pt=[(x+w*k/n+(r.uniform(-6,6) if 0<k<n else 0),y-h*(.76+.24*math.sin(k*.75+seed))+(k%2)*h*.07+r.uniform(-8,8)) for k in range(n+1)]
    d=f"M{x} {y}"+"".join(f"L{f(a)} {f(c)}" for a,c in pt)+f"L{x+w} {y}Z";br="".join(P(f"M{x-20+(k%2)*17+j*34} {y-h*1.1+k*17:.0f}h34v17","none","#b07f52",1) for k in range(int(h/15)) for j in range(int(w/34)+2))
    o=P(d,"#e0b485",INK,2)+clip(d,br+(clip(f"M{x} {y-h*1.1}H{x+w*.62}L{x+w*.5} {y-h*.72}L{x+w*.3} {y-h*.6}L{x+w*.2} {y-h*.44}L{x} {y-h*.36}Z",tiles(x,y-h*1.1,w*.7,h*.8,TE,RD,"#f3e2c2",22)) if tile else "")+"".join(P(f"M{f(x+w*a)} {f(y-h*c)}l-12 26l14 20l-16 34","none",INK,1.6) for a,c in((.78,.62),(.12,.32))))+P(d,"none",INK,2)
    o+=P(archp(x+w*.34,y,w*.34,h*.5),"#3a2a3a","#8a5a3c",5)+P(f"M{x+w*.36} {y-6}L{x+w*.62} {y-h*.4}l8 6L{x+w*.4} {y}Z","#8a5a3c",INK,1.3)
    for a,c in pt[1:-1:2]:o+="".join(P(rib([(a,c+3),(a+q*.4,c-g*.6),(a+q,c-g)],[2.2,1.8,0],6),"#9a9a5a","#5f6a35",.6) for q,g in((-10,20),(0,27),(10,18)))
    return o+"".join(G(rect(-13,-9,26,13,"#d79a5c",INK,1.3),f"translate({f(x+w*r.uniform(.02,.98))} {f(y+r.uniform(2,20))}) rotate({f(r.uniform(-30,30))})") for _ in range(7))
def rz_tree(x,y,h,seed=1,lean=0):
    """a dead plane tree"""
    r=random.Random(seed);br=[]
    def go(x,y,a,l,w,d):
        x2,y2=x+math.cos(a)*l,y+math.sin(a)*l;br.append(rib([(x,y),((x+x2)/2+r.uniform(-.16,.16)*l,(y+y2)/2),(x2,y2)],[w,w*.8,w*.5 if d else .6],10))
        if d:
            for s in(-1,1):go(x2,y2,a+s*r.uniform(.3,.72),l*r.uniform(.6,.8),w*.5,d-1)
    go(x,y,-math.pi/2+lean,h*.36,h*.05,4);w=h*.05;br.append(cr([(x-w*2.1,y+10),(x-w,y-w),(x+w,y-w),(x+w*2.2,y+9),(x,y+3)],True))
    return union(br,"#9a8470",1.3)+"".join(P(f"M{f(x-w*.4+k*w*.4)} {f(y-6)}q{f(w*.3)} {f(-h*.12)} 0 {f(-h*.26)}","none","#5f4a3c",1.3,.7) for k in range(3))
def rz_crow(x,y,s=1,q=1):return at(P(cr([(-34,10),(-14,-6),(8,-14),(20,-22),(30,-17),(28,-6),(12,6),(-10,9)],True),"#2a2233",INK,1.3)+P("M29 -17L42 -12L28 -9Z","#6d6478",INK,.9)+P("M-20 2Q-2 -2 10 -8","none","#6d6478",1.6)+C(23,-16,1.8,"#f0d078")+P("M0 8v10M7 7v11","none",INK,2),x,y,s,q)
@scene("ruzbeh","#5b4a1f")
def _():
    b=SKY["dusk"](560)+cloud(300,160,.85)+cloud(680,140,.7,-1)
    DRY=[CORAL[4],CORAL[5],CORAL[0],CORAL[1]]
    # the king's hunting party waits behind the hill
    b+=spear(520,370,190,-3)+spear(850,360,200,3)+banner(700,360,240,RD,-1,64)
    for i,x in enumerate((590,744)):c=AR[i+1];b+=at(steed(c[2],c[3])+jz_ride(c[0],c[1],"helmet",("#241914",None)[i],(98,-160)),x,322-i*14,.5)
    b+=crest([(40,400),(170,340),(320,372),(470,410),(620,400),(760,366),(960,390)],84,2,DRY)
    b+=jz_plain(500,"#efdfb8","#d3bd8c",48,0,g=("#b3a06a","#97854f"))
    b+=rz_tree(500,640,330,4,.05)+rz_house(420,650,190,170,2,False)+rz_tree(148,640,300,7)+rz_house(96,760,300,300,5)+rz_house(690,640,214,200,9)
    b+=rz_crow(212,488,.9)+rz_crow(846,482,.8,-1)
    # the bed of the brook has dried up
    q=[(990,730),(820,752),(640,800),(440,850),(260,880),(40,930)];b+=P(rib(q,[24]*6,50),"#c2a474","#7a5a30",2)+"".join(P(f"M{f(a-13)} {f(c-8)}l12 6l-4 10M{f(a-1)} {f(c-2)}l14 -7","none","#7a5a30",1.4) for a,c in sample(q,26))
    N=sample(q,20);b+="".join(lump(a+R.uniform(-6,6),c+s*30+6,R.uniform(20,32),R.uniform(12,18),ROCK[(i+(s>0))%5]) for i,(a,c) in enumerate(N) for s in(-1,1) if (i+s)%3)
    # his horse, and the groom who holds it
    b+=at(steed("#5c6a80",YE,"#23202b"),524,850,.8)
    b+=fig(844,1036,GR,None,"cap",1.14,-1,None,((66,-196),(40,-104)),hc=RD,step=20,sash=RD)
    b+=P("M756 766Q774 784 768 806","none",INK,4.6)+P("M756 766Q774 784 768 806","none",RD,2.6)
    b+=rz_tree(150,1070,290,12)
    # Ruzbeh has got down and sits with the old man
    b+=flower_rug(1120,150,"#7c1f2c","#1a3277",150,420)
    b+=fig(340,1244,"#33304a",None,"turban",1.6,1,"#f7f3ea",((78,-146),(16,-134)),True,sash="#7c1f2c",hair="#8d8478",tilt=5,motif=GOLD)
    b+=P("M576 1280L604 990","none",INK,10)+P("M576 1280L604 990","none","#a8743f",6)
    b+=fig(676,1262,"#a69a8d","#7d6a50","turban",1.5,-1,"#fffdf6",((54,-138),(-60,-140)),True,motif="#5a4a40",sash="#5a3620",hair="#8d8478",tilt=-7,hc="#8a7a5a")
    b+=goat(852,1262,.92,-1,"#c9a27a")
    return b+"".join(jz_thorn(*q) for q in((452,1050,.8),(130,1296,.8),(560,1300,.6)))

def ml_girl(x,y,robe,coat,hc,s,f,lean,tilt,hands):
    """a dancing daughter: a wreath of roses, a kerchief in each hand"""
    w="".join(flower(a,b,6.4,c,"#f6dc8b",6) for a,b,c in((-21,-250,RD),(-13,-261,PK),(-2,-266,WH),(10,-266,RD),(20,-259,PK),(27,-248,WH)))
    k="".join(P(rib([(a+q*2,b-10),(a+q*18,b-32),(a+q*38,b-18),(a+q*52,b-36),(a+q*68,b-20)],[3,9,8,9,1],22),c,INK,1.1) for (a,b),q,c in((hands[0],1,hc),(hands[1],-1,hc)))
    return fig(x,y,robe,coat,"veil",s,f,None,hands,fem=True,hc=hc,motif=WH,step=14,lean=lean,tilt=tilt,extra=k+G(w,f"translate(2 -198) rotate({tilt}) translate(-2 198)"))
def ml_play(x,y,robe,coat,hc,f,tool,hands):
    """a woman who sits and plays"""
    k=dict(hat="veil",s=1.02,f=f,hands=hands,seated=True,fem=True,hc=hc,motif=WH,step=14)
    return fig(x,y,robe,coat,part="body",**k)+at(tool,x,y,1.02,f)+fig(x,y,robe,coat,part="arm",**k)
def ml_wheel(x,y,r):
    o="".join(P(f"M{f(math.cos(a-.09)*r)} {f(math.sin(a-.09)*r)}L{f(math.cos(a-.09)*(r+17))} {f(math.sin(a-.09)*(r+17))}L{f(math.cos(a+.09)*(r+17))} {f(math.sin(a+.09)*(r+17))}L{f(math.cos(a+.09)*r)} {f(math.sin(a+.09)*r)}Z","#c98f4a",INK,1.2) for a in [k*math.pi/8 for k in range(16)])
    o+="".join(C(0,0,q,"none",c,w) for q in(r,r*.7) for c,w in((INK,12),("#a8743f",8)))
    o+="".join(P(f"M0 0L{f(math.cos(a)*r)} {f(math.sin(a)*r)}","none",c,w) for a in [k*math.pi/4 for k in range(8)] for c,w in((INK,8),("#a8743f",5)))
    return G(o+C(0,0,11,GOLD,INK,1.6),f"translate({x} {y})")
def ml_mill(x,y,w,h):
    """the brick mill with a dome, its lit door and the miller's wife in it"""
    o=house(0,0,w/1.4,h/1.4).split('<path d="M%s 0V'%(w/2.8-22))[0];o=G(o,f"translate({x} {y}) scale(1.4)")
    d=archp(x+36,y,104,196);o+=P(archp(x+26,y,124,214),"#1f6f78",GOLD,3)+P(d,lg("#f9d98a","#d98a45"),INK,1.6)+clip(d,fig(x+88,y+8,TE,PK,"veil",.7,-1,None,((40,-126),(-20,-118)),fem=True,hc=WH,motif=WH))
    X=x+w-66;return o+P(archp(X-26,y-h*.52,52,84),"#f6cf78",GOLD,4)+"".join(P(f"M{X+k} {y-h*.52}v-66","none","#7a4a2a",2.4) for k in(-12,0,12))+P(f"M{X-24} {y-h*.52-32}h48","none","#7a4a2a",2.4)
def ml_fire(x,y):
    """the great fire with its light on the grass"""
    i=uid("g");defs.append(f'<radialGradient id="{i}"><stop offset="0" stop-color="#ffd27a" stop-opacity=".95"/><stop offset=".45" stop-color="#f3a95a" stop-opacity=".5"/><stop offset="1" stop-color="#f3a95a" stop-opacity="0"/></radialGradient>')
    o=C(x,y-70,400,f"url(#{i})")+"".join(P(rib([(x-66+k*8,y+14-k*9),(x+58-k*14,y+(k%2)*22-6)],[9,8],5),"#7a4a2a",INK,1.4)+C(x-66+k*8,y+14-k*9,7,"#e0b485",INK,1) for k in range(4))
    for a,h,q,w in((-46,120,-1,22),(46,128,1,22),(-24,186,1,26),(26,196,-1,26),(0,236,1,30),(-34,84,1,17),(34,90,-1,17),(2,110,-1,20)):o+=flame([(x+a,y),(x+a*1.1-q*14,y-h*.34),(x+a*.7+q*12,y-h*.68),(x+a*.5-q*6,y-h)],w)
    return o+"".join(C(x+R.uniform(-90,90),y-R.uniform(190,330),R.uniform(1.6,3.2),"#f9d35c") for _ in range(22))
@scene("miller","#1c2350")
def _():
    b=nightsky(520)+moon(800,176)+cloud(480,176,.8,1,"#cfd9ee","#5d7dc0")
    hill=[(60,400),(200,372),(360,414),(520,384),(680,420),(820,372),(950,392)]
    b+=peek((140,452),0,.6,4,("turban","helmet"),line=lambda x:262 if x<200 else 282)+"".join(P(f"M{x} 420V{y}","none",INK,6)+P(f"M{x} 420V{y}","none","#a8743f",3.6)+flame([(x,y+4),(x+4,y-14),(x-3,y-32),(x+3,y-48)],9) for x,y in((168,250),(414,244)))
    b+=P(cr([(40,420),(200,392),(360,434),(520,404),(680,440),(820,392),(980,412),(990,1420),(10,1420)],True),lg("#6f8fa3","#5f8f86","#4f7d6c"),INK,1.6)
    b+=grass(100,480,920,1300,"#3f6a5a","#a9c9a0",42,14,lambda x,y:380<x<640 and y>960)+crest(hill,78,2,NCORAL)
    b+=cypress(872,560,190)+brook([(560,440),(556,560),(590,690),(570,800),(400,838),(200,828),(40,850)],24)
    b+=ml_mill(622,780,268,250)+ml_wheel(592,728,72)+lump(566,808,54,30,NCORAL[0][:3])+lump(620,812,60,34,NCORAL[1][:3])
    b+=at(kr_ride(RD,BL,"#e9e2d6",GR,"crown","#241914",(94,-204),(60,-112),mane="#b9ada0"),276,566,.72)
    b+=fig(832,886,"#a69a8d",OR,"cap",1.06,-1,"#fff",((52,-190),(-46,-104)),motif="#5a4a40",hair="#f7f3ea")
    b+=ml_fire(500,1070)
    b+=ml_girl(340,1040,GR,PK,RD,1.1,1,-5,6,((62,-196),(-60,-214)))+ml_girl(652,1040,OR,TE,YE,1.1,-1,-5,6,((62,-196),(-60,-214)))
    b+=ml_girl(236,1240,PR,YE,WH,1.3,1,6,-6,((66,-200),(-46,-226)))+ml_girl(764,1240,BL,"#f0c25a",PK,1.3,-1,6,-6,((66,-200),(-46,-226)))
    # the women who play
    b+=ml_play(414,1284,PU,WH,"#8fcac2",1,G(C(0,0,33,"#f3e2c2",INK,1.8)+C(0,0,37,"none",INK,8)+C(0,0,37,"none",RD,5.6)+"".join(C(math.cos(a)*37,math.sin(a)*37,4.4,GOLD,INK,1) for a in [k*.785 for k in range(8)]),"translate(54 -96)"),((30,-130),(66,-116)))
    return b+ml_play(594,1284,TE,OR,RD,-1,lute(8,-58,44,.86),((12,-104),(70,-162)))

def az_hall(x,w,top,floor):
    """the front of the jeweller's hall: a lapis arch, a painted room lit by a lamp, windows with women who listen"""
    o=tiles(x,top,w,floor-top,TE,RD,"#f0d2a8",24)+rect(x,top,w,48,"#1f3a8a",GOLD,2.4)+vine(x+6,top+24,x+w-6,top+24,17,GOLD,70,"#e6c36a")+merlons(x,top,w,TE,28)
    a,c=x+w*.27,w*.46;o+=rect(a-14,top+62,c+28,floor-top-62,"#1f3a8a",GOLD,3)
    for q,X in((1,a+4),(-1,a+c-4)):o+=vine(X,top+92,X+q*88,top+92,15,GOLD,48,"#f0d078")+vine(X-q*2,top+112,X-q*2,top+240,12,GOLD,46,"#f0d078")
    e=archp(a+12,floor,c-24,floor-top-82);i=rect(a,top,c,floor-top,lg("#f9e3b0","#f3c98a"))+"".join(flower(a+20+k*30+(j%2)*15,top+140+j*32,5,(PK,"#7fa6d6",GR)[(k+j)%3],"#fff6de") for j in range(12) for k in range(int(c/30)+1))
    i+=rect(a,floor-96,c,96,TE,GOLD,3)+vine(a,floor-48,a+c,floor-48,20,GOLD,56,"#e6c36a")
    X=a+c/2;i+=P(f"M{X} {top}V{top+178}","none",INK,3)+C(X,top+218,52,"#ffe9a0",x_='opacity=".55"')+P(f"M{X-26} {top+178}H{X+26}L{X+18} {top+222}Q{X} {top+240} {X-18} {top+222}Z",GOLD,INK,1.6)+flame([(X,top+180),(X+4,top+166),(X-3,top+152),(X+2,top+140)],9)
    for q in(1,-1):
        L=a+12 if q>0 else a+c-12;i+=cloth(cr([(L,top+100),(L+q*c*.42,top+110),(L+q*c*.3,top+230),(L+q*c*.1,top+300),(L+q*c*.16,floor),(L,floor)],True),RD,GOLD,22)+P(rib([(L,top+296),(L+q*c*.1,top+304),(L+q*c*.17,top+290)],[8,8,5]),GOLD,INK,1.2)
    o+=P(archp(a,floor,c,floor-top-68),GOLD,INK,2)+clip(e,i)+P(e,"none",INK,1.6)
    for k,X in enumerate((x+w*.045,x+w*.775)):
        W=w*.18;d=archp(X,top+258,W,170);o+=P(d,"#2b2350",GOLD,4)+clip(d,fig(X+W/2,top+364,*((PK,WH),(TE,YE))[k],"veil",.86,-1 if k else 1,None,((34,-150),(-28,-110)),fem=True,hc=(YE,RD)[k],motif=WH,step=14))+P(d,"none",INK,1.2)
        o+=rect(X-6,top+256,W+12,14,RD,INK,1.3)+P(archp(X,floor-40,W,130),"#1f3a8a",GOLD,3)+vine(X+W/2,floor-50,X+W/2,floor-142,W*.2,GOLD,46,"#f0d078")
    return o
def az_cup(x,y,s=1):return G(P("M-13 -14H13Q12 4 0 5Q-12 4 -13 -14ZM-3 5H3L8 15H-8Z",GOLD,INK,1.4)+P("M-13 -14A13 4 0 1 0 13 -14A13 4 0 1 0 -13 -14Z","#8a2433",INK,1),f"translate({x} {y}) scale({s})")
def az_table(x,y):
    """a low table with fruit, wine and cups"""
    o="".join(P(f"M{x+q} {y+18}l-5 34h16l-3 -34Z","#7a4a2a",INK,1.3) for q in(-92,82))+P(f"M{x-104} {y-12}H{x+104}L{x+122} {y+16}H{x-122}Z",lg("#f3d675","#c98f28"),INK,1.8)+rect(x-122,y+16,244,13,"#1f6f78",INK,1.4)+vine(x-116,y+22,x+116,y+22,5,GOLD,30)
    return o+ewer(x-68,y+2,1.05,RD)+fruit(x+8,y-4,1)+az_cup(x+68,y-8)+az_cup(x+94,y-1)
@scene("arezu","#5a2a52")
def _():
    b=nightsky(520)+moon(190,186)+cloud(268,262,.62,1,"#cfd9ee","#5d7dc0")
    hill=[(60,400),(160,372),(260,396),(380,376)]
    b+=P(cr([(40,420),(160,392),(280,414),(420,392),(430,800),(20,800)],True),lg("#7f9fb0","#5f8f86"),INK,1.6)+grass(100,470,400,760,"#3f6a5a","#a9c9a0",38,3)+crest(hill,72,2,NCORAL)
    # the king's horse with a groom at the garden gate
    b+=blossom(300,640,270,seed=14,lean=.02)+cypress(128,690,270)
    b+=at(steed("#c98a4a",GR,"#4a2a18"),214,668,.48)+fig(140,778,YE,BL,"cap",.86,1,None,((86,-146),(-30,-96)),hc=RD)
    b+=az_hall(378,540,176,790)+ab_pave(80,790,850,540)+ab_fence(98,806,262,70)+rect(80,790,850,14,"#1f3a8a",GOLD,2)
    # the feast on the terrace
    b+=candle(396,900,1.15)+flower_rug(882,330,"#7c1f2c","#1a3277",130,742)+G(shamseh(0,0,92,16),"translate(500 1044) scale(1 .62)")
    b+=fig(842,934,GR,WH,"veil",1.04,-1,None,((66,-128),(48,-112)),fem=True,hc=PK,motif=WH,step=14)+sc_tray(772,798,.8)+ewer(764,788,.7)
    b+=bk_cushion(480,948,190,64,OR)+fig(470,972,"#c98f28",GR,"turban",1.2,1,"#fff",((62,-128),(-46,-66)),True,hair="#f7f3ea",tilt=5)+az_cup(548,862,1.05)
    b+=bk_cushion(748,1096,230,84,"#1f6f78")+fig(706,1112,RD,BL,"diadem",1.4,-1,"#241914",((54,-146),(-50,-66)),True,collar=True,motif="#f0d078")+az_cup(624,960,1.2)
    b+=az_table(590,1236)
    k=dict(hat="veil",s=1.5,f=1,hands=((86,-124),(74,-168)),seated=True,fem=True,hc=WH,motif=WH,step=14,tilt=-4)
    b+=fig(282,1262,PR,YE,part="body",**k)+harp(392,1180,1.36)+fig(282,1262,PR,YE,part="arm",**k)
    return b+"".join(iris(x,y,.95,c) for x,y,c in((130,1292,RD),(866,1290,PK)))+candle(836,1250,1.25)

def mk_house(x,y,w,h):
    """a village house of brick: a tiled band, a porch on wooden posts with a vine, a door with a curtain, jars on the roof"""
    o=rect(x,y-h,w,h,"#e6c08a",INK,1.8)+"".join(P(f"M{x+(r%2)*15+c*30} {y-h+r*17}h30v17","none","#b98f5a",1) for r in range(int(h/17)) for c in range(int((w-15)/30)))
    o+=rect(x-10,y-h-24,w+20,26,"#c98f5a",INK,1.7)+"".join(C(x+6+k*25,y-h-11,7,"#7a4a2a",INK,1.2) for k in range(int(w/25)+1))+rect(x,y-h+8,w,24,TE,GOLD,2)+vine(x+4,y-h+20,x+w-4,y-h+20,9,GOLD,44,"#e6c36a")
    for X,c in((x+w-50,"#b5653a"),(x+w-94,"#4f77ad")):o+=P(cr([(X-10,y-h-24),(X-22,y-h-46),(X-11,y-h-66),(X-12,y-h-78),(X+12,y-h-78),(X+11,y-h-66),(X+22,y-h-46),(X+10,y-h-24)],True),c,INK,1.4)+P(f"M{X-20} {y-h-48}Q{X} {y-h-40} {X+20} {y-h-48}","none",GOLD,2)
    d=archp(x+w*.12,y,w*.36,h*.68);o+=P(d,"#5a3620",GOLD,4)+clip(d,cloth(cr([(x+w*.1,y-h*.7),(x+w*.36,y-h*.7),(x+w*.26,y-h*.3),(x+w*.17,y-h*.2),(x+w*.2,y),(x+w*.1,y)],True),RD,GOLD,20))
    d=archp(x+w*.63,y-h*.26,w*.25,h*.36);o+=P(d,"#3b2a3a",GOLD,3.4)+clip(d,"".join(P(f"M{x+w*.63+k*13} {y}V{y-h}M{x+w*.6} {y-h*.26-k*13}h{w*.4}","none","#c98f5a",3) for k in range(9)))
    return o
def mk_wall(x,y,w,h):
    """a low wall of the yard, with bricks and a coping"""
    return rect(x,y-h,w,h,"#e0b98a",INK,1.7)+"".join(P(f"M{x+(r%2)*15+c*30} {y-h+r*15}h30v15","none","#b98f5a",1) for r in range(int(h/15)) for c in range(int((w-15)/30)))+rect(x-4,y-h-11,w+8,13,"#c98f5a",INK,1.5)
def mk_pot(x,y):
    """the porridge in its pot over the fire, on three stones"""
    o="".join(P(rib([(x-46+k*26,y+6),(x+40-k*24,y-8)],[8,7],5),"#7a4a2a",INK,1.3) for k in range(4))+"".join(flame([(x-36+k*18,y),(x-42+k*18,y-24),(x-28+k*16,y-44),(x-32+k*16,y-66)],14) for k in range(5))+lump(x-56,y+4,34,40,ROCK[2])+lump(x+56,y+4,34,40,ROCK[3])
    o+=P(cr([(x-58,y-104),(x-66,y-70),(x-38,y-38),(x+38,y-38),(x+66,y-70),(x+58,y-104)],True),"#4b5160",INK,2)+P(cr([(x-50,y-84),(x-48,y-64),(x-32,y-50)]),"none","#9aa4b8",4,.8)+P(f"M{x-62} {y-104}A62 13 0 1 0 {x+62} {y-104}A62 13 0 1 0 {x-62} {y-104}Z","#f3e2c2",INK,1.8)
    return o+"".join(C(x+a,y-104+c,3.4,k) for a,c,k in((-30,2,"#c98f28"),(-10,-4,RD),(12,4,"#7fae5a"),(34,-1,"#c98f28")))+"".join(P(f"M{x+k} {y-120}q-12 -18 0 -36t0 -34","none","#fff",3.2,.85) for k in(-20,4,28))
@scene("milk","#7c1f2c")
def _():
    b=rect(0,0,W0,560,lg("#7fa9dc","#f3d3c4","#fbe9b8"))+cloud(300,176,.95)+cloud(690,220,.7,-1)
    hill=[(60,390),(200,350),(360,392),(520,356),(680,380),(820,334),(950,360)]
    b+=peek((560,),284,.6,6,("turban",),1)
    b+=P(cr([(40,410),(200,374),(360,412),(520,376),(680,400),(820,354),(980,380),(990,1420),(10,1420)],True),lg("#e3e6b8","#cfe0b0","#b3cc98"),INK,1.6)+crest(hill,78,2)
    b+=grass(100,470,920,680,"#8fae76","#6f9360",38,5)+"".join(fv_sheep(x,y,s,f,c,graze=g) for x,y,s,f,c,g in((470,560,.8,1,"#fbf6ea",True),(560,520,.7,-1,"#fbf6ea",False),(610,580,.8,-1,"#8a6a50",True)))
    # the neighbours at the wall, the guest's horse and the house
    b+=fig(488,774,PU,YE,"cap",.84,1,"#241914",((34,-150),(-30,-110)),hc=BL)+fig(570,776,TE,PK,"veil",.8,-1,None,((36,-196),(-30,-110)),fem=True,hc=WH,motif=WH,step=14)
    b+=chenar(856,760,430,8,-.1)+at(steed("#26222c",GR),728,620,.6,-1)+mk_wall(394,792,520,104)+mk_house(104,800,300,320)
    b+=P(cr([(40,800),(300,790),(620,796),(980,784),(990,1420),(10,1420)],True),lg("#d6e2b0","#b9d09a","#a3c48c"),INK,1.6)+grass(100,850,920,1300,"#7f9f68","#5f8a55",44,8)
    # the husband at the pot, the guest on a rug
    b+=mk_pot(446,980)+fig(262,1000,"#c98f28","#8a5a3c","cap",1.2,1,"#8d8478",((86,-150),(-46,-66)),True,hc=DK,tilt=4)
    b+=G(P("M-34 30L62 -34","none",INK,8)+P("M-34 30L62 -34","none","#a8743f",5),"translate(392 846)")
    b+=flower_rug(906,92,"#1a3277","#7c1f2c",552,320)+bk_cushion(778,916,150,62,OR)+fig(712,962,GR,RD,"turban",1.32,-1,"#241914",((50,-140),(-50,-66)),True,tilt=6)
    b+="".join(at(hen(c),x,y,s,f) for x,y,s,f,c in((578,868,.84,-1,"#fbf6ea"),(868,876,.8,-1,"#c98f28"),(168,858,.8,-1,"#a8562a")))
    # the cow, her hay, and the woman
    b+=at(cow(),566,1248,1.28)
    b+="".join(P(rib([(812+k*9,1290),(806+k*10+(k%3-1)*12,1262),(800+k*11,1232-(k%3)*12)],[3,4,0],8),("#7fae5a","#5f9a5a","#c9b85a")[k%3],"#2f6239",.8) for k in range(10))
    b+="".join(P(f"M{x} 1226L{x+d} 1262","none",INK,5)+P(f"M{x} 1226L{x+d} 1262","none","#fff",3.4) for x,d in((477,-4),(498,-4)))
    b+=G(P("M-52 -16H52Q44 24 18 28H-18Q-44 24 -52 -16Z",TE,INK,1.8)+P("M-52 -16A52 11 0 1 0 52 -16A52 11 0 1 0 -52 -16Z","#fffdf6",INK,1.6)+vine(-36,6,36,6,8,GOLD,24),"translate(486 1274)")
    return b+fig(264,1278,PR,YE,"veil",1.5,1,None,((136,-104),(-62,-206)),True,True,WH,motif=WH,step=14,tilt=4)

LU_S="#d9a87c"
def lu_play(x,y,robe,coat,hc,s,f,beard,tool,hands,seated=False,tilt=0,hat="turban"):
    """a musician of India: the instrument lies between the body and the near arm"""
    k=dict(s=s,f=f,beard=beard,hands=hands,seated=seated,hc=hc,skin=LU_S,hat=hat,tilt=tilt)
    return fig(x,y,robe,coat,part="body",**k)+at(tool,x,y,s,f)+fig(x,y,robe,coat,part="arm",**k)
def lu_drum():
    """a long drum of two skins on a red strap"""
    o=P(cr([(-52,-26),(0,-36),(52,-26),(52,26),(0,36),(-52,26)],True),"#a8562a",INK,1.8)+"".join(P(f"M{-44+k*22} -28L{-33+k*22} 30L{-22+k*22} -28","none","#f3e2c2",1.8) for k in range(4))
    return o+"".join(P(f"M{q*52} -27A9 27 0 1 0 {q*52} 27A9 27 0 1 0 {q*52} -27Z","#f3e2c2",INK,1.8)+C(q*52,0,6,DK) for q in(-1,1))
def lu_dancer(x,y,robe,coat,hc,s,f,lean,tilt,hands):
    """a dancing woman with a long scarf over both hands, bracelets and a frilled hem"""
    (a,b),(c,d)=hands;sc=P(rib([(a+q*w,b+h) for q,w,h in((1,20,72),(1,24,38),(1,12,4),(1,-14,-26))]+[(2,-316)]+[(c+w,d+h) for w,h in((14,-26),(-12,4),(-30,42),(-34,84))],[9,7,5,7,9],46),hc,INK,1.2)
    hem="".join(P(cr([(k*13-6,-12),(k*13+6,-12),(k*13+9,5),(k*13,9),(k*13-9,5)],True),(YE,hc)[k%2],INK,1) for k in range(-3,4))
    return at(sc,x,y,s,f)+fig(x,y,robe,coat,"veil",s,f,None,hands,fem=True,hc=hc,motif=WH,step=14,lean=lean,tilt=tilt,skin=LU_S,extra=hem+"".join(C(k,-181+abs(k)*-.5,3.2,GOLD,INK,.8) for k in(-14,-7,0,7,14)))
def lu_ass():
    """an ass with long ears and a load of wheat"""
    o=steed("#a69a8d",OR,"#5a4a40")+"".join(P(rib([(214+q,-186),(204+q,-226),(212+q,-262)],[9,13,2],10),"#a69a8d",INK,1.6) for q in(0,20))
    for X,Y in((-44,-104),(34,-108),(-4,-148)):o+=P(cr([(X-44,Y+34),(X-40,Y-20),(X-10,Y-32),(X+10,Y-32),(X+40,Y-20),(X+44,Y+34)],True),"#e3c590",INK,2)+P(f"M{X-14} {Y-30}Q{X} {Y-20} {X+14} {Y-30}","none",RD,4)
    return o
@scene("luri","#6b2a1c")
def _():
    b=rect(0,0,W0,560,lg("#2a52a8","#8fb3e6","#d5e3ee"))+cloud(280,170,.95)+cloud(720,206,.75,-1)
    hill=[(60,400),(200,356),(360,398),(520,366),(680,396),(820,344),(950,368)]
    b+=peek((330,398),290,.6,1,("turban","cap"),1)+peek((586,650),292,.6,4,("turban",),-1)
    b+=P(cr([(40,420),(200,376),(360,418),(520,386),(680,416),(820,364),(980,388),(990,1420),(10,1420)],True),lg("#f0e4bd","#d9dfae","#b7cd98"),INK,1.6)
    b+=grass(100,480,920,1300,"#8fae76","#6f9360",44,12,lambda x,y:y>900 and 260<x<740)+crest(hill,80,2)
    # the camp of the wanderers, with the ox and the ass from the king
    b+=tent(204,720,.86,RD,YE)+chenar(866,690,320,5,-.04)+blossom(486,600,190,seed=9)
    b+=at(cow().replace("#b5653a","#e6dccb").replace("#fbf0dc","#b9a48c"),724,772,.86,-1)+at(lu_ass(),366,664,.52)
    b+=fig(158,800,OR,TE,"veil",1,1,None,((50,-114),(40,-100)),fem=True,hc=RD,motif=WH,step=14,skin=LU_S)+at(baby(0,0,.62,-16),204,690)+at(arm2(24,-164,50,-108,TE,LU_S,1),158,800,1)
    # the players
    b+=at(P("M-24 -176Q10 -140 40 -92","none",RD,6),500,1000,1.14)+lu_play(500,1000,OR,PU,GR,1.14,1,"#241914",G(lu_drum(),"translate(4 -92)"),((66,-112),(-60,-112)))
    b+=flower_rug(946,92,"#7c1f2c","#1a3277",104,196)+flower_rug(946,92,"#1a3277","#7c1f2c",700,196)
    b+=lu_play(196,1016,OR,TE,RD,1.24,1,None,lute(8,-60,54,1.06),((12,-108),(88,-160)),True,4)
    b+=lu_play(804,1016,GR,RD,BL,1.24,-1,"#241914",lute(8,-60,54,1.06),((12,-108),(88,-160)),True,4)
    # the dancers on their carpet
    b+=flower_rug(1086,200,"#8a5a3c","#14504f",150,700)+G(shamseh(0,0,84,16),"translate(500 1186) scale(1 .6)")
    b+=lu_dancer(372,1262,PR,"#f0c25a",YE,1.32,1,-6,7,((66,-206),(-60,-216)))+lu_dancer(628,1262,TE,PK,RD,1.32,-1,-6,7,((66,-206),(-60,-216)))
    return b

def mz_tree(x,y,h,seed=3,lean=0):
    """a tree without a leaf"""
    r=random.Random(seed);br=[]
    def go(x,y,a,l,w):
        x2,y2=x+math.cos(a)*l,y+math.sin(a)*l;br.append(rib([(x,y),((x+x2)/2+r.uniform(-.12,.12)*l,(y+y2)/2),(x2,y2)],[w,w*.82,w*.6],10))
        if l>h*.075:
            for d in(-.5,.45):go(x2,y2,a+d+r.uniform(-.2,.2),l*r.uniform(.62,.78),w*.6)
    go(x,y,-math.pi/2+lean,h*.34,h*.036);return union(br,"#a07a5c",1.2)
def mz_sack(x,y,s=1,c="#d9b97c",open_=False):
    d=cr([(-36,0),(-46,-40),(-30,-82),(-16,-96),(16,-96),(30,-82),(46,-40),(36,0),(0,6)],True)
    o=P(d,c,INK,1.8)+clip(d,"".join(P(f"M{k-60} 10l70 -120M{k+60} 10l-70 -120","none","#a8803f",.9,.45) for k in range(-70,80,12)))+"".join(P(cr(q),"none","#1b1020",2,.35) for q in([(-14,-88),(-24,-50),(-18,-10)],[(14,-88),(26,-52),(20,-12)]))
    if open_:o+=P(cr([(-34,-92),(0,-110),(34,-92),(0,-80)],True),"#c99a55",INK,1.7)+P(cr([(-26,-94),(-10,-116),(8,-120),(26,-94),(0,-86)],True),YE,INK,1.3)+"".join(C(R.uniform(-15,15),R.uniform(-108,-92),2.3,"#a8743f") for _ in range(20))
    else:o+=P(cr([(-22,-94),(-28,-118),(-8,-110),(4,-122),(14,-110),(28,-116),(20,-94)],True),c,INK,1.6)+P(cr([(-19,-93),(0,-88),(19,-93)]),"none",RD,7)
    return at(o,x,y,s)
def mz_bowl(x,y,s=1):return at(P("M-24 -6H24Q18 16 0 16Q-18 16 -24 -6Z","#a8743f",INK,1.7)+P("M-24 -6Q0 -14 24 -6Q0 2 -24 -6Z","#5a3620",INK,1.2),x,y,s)
@scene("mazdak","#3a1420")
def _():
    dry=[("#f6e3c0","#dba86a","#98602f","#eec59a"),("#f3d9cc","#cf9280","#8a4a44","#eebf8f"),("#efe0d3","#c3a28f","#7a5a50","#e3b9a6"),("#f8ecc4","#dfbd6c","#9a7430","#e9a58f")]
    b=goldsky(W0,560)+sunny(440,190,44)
    b+=peek((330,396),300,.56,4,("cap","turban"),1)+crest([(40,410),(170,352),(300,396),(430,342),(600,400)],82,2,dry)
    b+=jz_plain(462,"#f0dab0","#dcb67e",46,0,g=("#b99762","#a8803f"))+mz_tree(190,712,340,5,.05)+mz_tree(424,706,290,12,-.08)+jz_thorn(306,650,.8)
    # hungry people at the palace wall
    b+=fig(152,850,"#a88a5a",None,"cap",.96,1,"#8d8478",((44,-176),(-30,-96)),hc="#8d8478",motif="#7a5a30",step=20)+fig(244,866,"#8f9b7a",None,"veil",.94,1,None,((40,-150),(24,-140)),fem=True,hc="#d9c3b0",motif="#5f6b4a",step=20)+fig(346,850,"#9c7a68",None,"turban",.96,1,None,((50,-186),(-30,-96)),hc="#7a5a30",motif="#6b4636",step=20)+fig(438,866,"#b09a78",None,"cap",.94,1,"#4a3626",((40,-150),(24,-140)),hc="#7a4a2a",motif="#7a5a30",step=20)
    b+=tiles(80,742,430,120,TE,RD,"#e9b98f",22)+rect(80,742,430,30,"#1f3a8a",GOLD,2.2)+vine(90,757,505,757,11,GOLD,52,"#e6c36a")
    b+=sb_iwan(500,412,190,868)
    b+=clip("M560 400H852V860H560Z",G(cloth(cr([(560,390),(650,390),(640,500),(588,590),(596,860),(540,860),(540,390)],True),RD,GOLD,22)+cloth(cr([(852,390),(762,390),(772,500),(824,590),(816,860),(872,860),(872,390)],True),RD,GOLD,22)))
    b+=ec_court(80,860,850,470)+flower_rug(958,318,"#14504f","#3a1420",124,752)
    b+=kq_throne(700,944,1.08)+fig(700,900,TE,"#c98f28","crown",1.26,-1,"#4a3626",((66,-92),(-48,-62)),True,collar=True,motif="#f0d078",sash=RD,tilt=5)
    # a guard and an old priest who wonders at the words
    b+=spear(122,1010,270,-2)+fig(150,1010,BL,None,"helmet",1.02,1,"#241914",((36,-120),(-28,-128)),step=20)+fig(256,1004,WH,GR,"turban",1.04,1,"#f7f3ea",((18,-196),(-30,-96)),step=20,hc=BL,tilt=4)
    b+=fig(376,1216,RD,"#7a1f2a","cap",1.5,1,"#8d8478",((88,-196),(-66,-104)),motif="#f0d078",step=20,hc=RD,sash=GOLD,tilt=-4)
    b+=mz_sack(566,1210,1.0)+mz_sack(500,1258,1.08)+mz_sack(612,1264,1.08,open_=True)
    b+=P(cr([(520,1284),(580,1268),(650,1264),(690,1280),(640,1294),(560,1296)],True),YE,INK,1.4)+"".join(C(R.uniform(545,665),R.uniform(1274,1290),2.4,"#a8743f") for _ in range(46))
    b+=fig(764,1196,TE,None,"cap",1.22,-1,"#4a3626",((62,-122),(46,-108)),step=20,hc=TE,tilt=6)+mz_bowl(685,1040,1.2)
    b+=fig(842,1274,PR,YE,"veil",1.2,-1,None,((52,-112),(-34,-96)),fem=True,hc=OR,motif=WH,step=16,tilt=5)+fig(738,1282,"#a88a5a",None,"cap",.8,-1,None,((58,-128),(44,-100)),motif="#7a5a30",step=20,hc="#7a4a2a")
    return b

def kl_jackal(x,y,c,s=1,f=1):
    """a jackal that sits and listens"""
    dk=mix(c,INK,.35);o=union([rib([(-30,-10),(-64,-4),(-88,-24),(-84,-56)],[7,10,12,1]),rib([(4,-46),(6,-22),(4,-2)],[9,6,6])],mix(c,INK,.15),1.4)
    o+=union([cr([(-46,-2),(-50,-32),(-30,-62),(-6,-90),(18,-92),(30,-62),(24,-30),(8,-6),(-16,2)],True),rib([(20,-54),(25,-24),(23,-1)],[11,7,6]),cr([(-6,-94),(2,-116),(22,-122),(40,-112),(64,-98),(62,-88),(38,-82),(10,-78)],True),cr([(-2,-108),(-8,-142),(14,-120)],True),cr([(16,-118),(24,-146),(32,-116)],True)],c,1.5)
    o+=P(cr([(30,-90),(62,-94),(60,-88),(38,-82),(24,-72),(28,-50),(18,-40),(12,-66)],True),"#fbf0dc","none",0)+P(cr([(-8,-6),(-36,-14),(-34,-40),(-14,-46),(4,-30)]),"none",dk,1.8)+"".join(P(f"M{a} {e}l-7 10","none",dk,1.3) for a,e in((-26,-58),(-16,-68),(-6,-78),(-34,-46),(-20,-50)))
    return at(o+C(34,-104,4,"#fff",INK,1)+C(35,-104,2.2,"#111")+C(63,-95,3.6,"#111")+P("M60 -90Q46 -88 40 -92","none",INK,1.3)+"".join(P(f"M{a} -3v5","none",INK,1.1) for a in(20,25,2,7)),x,y,s,f)
def kl_herb(x,y,s=1,c="#7fb04a",fl="#f3a9c0"):
    """the healing plant with broad leaves"""
    o=P(rib([(0,4),(4,-44),(0,-90)],[4,3.4,1.6]),"#4f8a3a",INK,1.1)+"".join(P(f"M{a} {e}q{d*20} -20 {d*42} -5q{-d*14} 15 {-d*42} 5Z",c,INK,1.1)+P(f"M{a} {e}q{d*18} -8 {d*32} -5","none","#3f7a3a",1) for a,e,d in((0,-10,-1),(2,-24,1),(3,-42,-1),(3,-56,1),(1,-72,-1)))
    return at(o+flower(0,-96,13,fl,"#fff6c0",6),x,y,s)
def kl_basket(x,y,s=1):
    d="M-34 -30H34L26 16H-26Z";return at("".join(kl_herb(a,-22,.42) for a in(-20,0,20))+P(d,"#d9a35a",INK,1.7)+clip(d,"".join(P(f"M-40 {k}H40","none","#8a5a2a",1.4) for k in range(-24,16,9))+"".join(P(f"M{k} -30V16","none","#8a5a2a",1.2) for k in range(-28,30,9)))+P("M-34 -30H34","none","#8a5a2a",5)+P("M-32 -30C-30 -78 30 -78 32 -30","none",INK,5.4)+P("M-32 -30C-30 -78 30 -78 32 -30","none","#c98f4a",3),x,y,s)
@scene("kalila","#2f5a3a")
def _():
    b=rect(0,0,W0,620,lg("#2a52a8","#8fb3e6"))+cloud(220,136,.62)+cloud(806,142,.5)
    hill=[(40,392),(180,300),(320,262),(470,340),(620,430),(770,424),(960,330)]
    b+=elephant(690,366,.56,-1,RD,at(person(YE,GR,hat="turban",beard="#241914",seated=True,skin="#c98f62",step=20),0,-196,.74))
    b+=crest(hill,100,3)+kr_sheet([(40,540),(180,436),(320,404),(480,470),(640,556),(780,548),(960,470)],("#e6d3e4","#cdb7d6"))+crest([(40,520),(130,500),(210,508)],58,2)+goat(330,500,.66)+goat(432,520,.5,-1,"#b98a5a")+vg_hill([(40,592),(220,540),(420,566),(640,528),(960,566)],"#dcebc6","#a9cb95",92,.8,lambda x,y:y>850 or 220<x<470 and 560<y<860)
    b+=cypress(144,800,400)+blossom(852,800,370,seed=14,lean=-.06)
    # the doctors of India go with him over the mountains
    b+=fig(600,800,PR,YE,"turban",1.0,-1,"#1b1420",((58,-190),(-30,-96)),skin="#c98f62",hc=GR,step=20)+fig(700,816,GR,None,"turban",1.0,-1,"#8d8478",((44,-124),(24,-116)),skin="#c98f62",hc=OR,step=20)+kl_herb(653,694,.5)
    # Borzuy gathers herbs
    b+=kl_herb(420,842,1.2)+kl_herb(462,858,1,"#8fb84a","#f0c25a")+kl_herb(384,862,.86,"#6fa85a","#fbf6ea")
    b+=vg_p(284,850,WH,BL,"turban",1.32,1,"#8d8478",((96,-108),(42,-84)),sash=RD,lean=28,step=20)+kl_basket(318,812,1.05)
    b+=brook([(980,890),(780,920),(560,906),(340,944),(20,914)],21)
    # he reads with the old sage beside the two jackals
    b+=P(cr([(20,1000),(260,976),(500,990),(740,968),(980,990),(990,1420),(10,1420)],True),lg("#cfe2b4","#a3c492"),INK,1.6)+grass(100,1010,920,1300,step=42,big=8,avoid=lambda x,y:150<x<850 and y<1290)
    b+=carpet(120,1130,760,160,"#7c1f2c","#1a3277")+bk_cushion(784,1206,120,76,GR)
    b+=kl_jackal(414,1128,"#d9833f",1.05)+kl_jackal(580,1128,"#c9a27a",1.05,-1)
    b+=fig(290,1248,WH,BL,"turban",1.45,1,"#8d8478",((78,-94),(52,-70)),True,tilt=7,sash=RD,step=20)
    b+=fig(694,1248,OR,PU,"turban",1.5,-1,"#f7f3ea",((80,-88),(38,-112)),True,skin="#c98f62",hair="#f7f3ea",step=20,tilt=5,hc=RD)
    return b+P("M462 1210L532 1262M532 1210L462 1262","none",INK,11)+P("M462 1210L532 1262M532 1210L462 1262","none","#a8562a",7)+book(497,1200,1.2)

def lb_pearl(x,y,r,k):
    """k: 0 whole, 1 half pierced, 2 pierced"""
    return C(x,y,r,"#fdf8ee",INK,1.7)+C(x-r*.35,y-r*.42,r*.26,"#fff")+P(f"M{x-r*.5} {y+r*.6}Q{x} {y+r*.95} {x+r*.62} {y+r*.4}","none","#cdb3c6",2)+(P(f"M{x-r} {y}H{x if k==1 else x+r}","none","#5a3620",4) if k else "")
def lb_blind(top):
    """closed eyelids, in the units of fig"""
    return G("".join(P(d,"#f6d9bd","none",0) for d in("M-8 .5Q-2 -5.5 5 .5Q-2 4 -8 .5Z","M6.6 .5Q11 -5 15 .3Q11 3.5 6.6 .5Z"))+"".join(P(d,"none","#241914",1.7) for d in("M-6.4 -.6Q-1.6 3.2 3.4 -.4","M7.6 -.4Q11 2.8 14.2 -.6")),f"translate(2 {top-36}) scale(1.12)")
def lb_key(x,y,s=1,r=0):
    d="M-10 0H-54M-46 0V14M-54 0V17";return G(P(d,"none",INK,9)+P(d,"none",GOLD,5.4)+C(4,0,14,"none",INK,9)+C(4,0,14,"none",GOLD,5.4),f"translate({x} {y}) rotate({r}) scale({s})")
def lb_garden(x,fl,seed):
    """a strip of garden beside the pavilion"""
    o=rect(x,90,170,560,lg("#2a52a8","#bcd4ee"))+cloud(x+70,200,.42,fl)+crest([(x-30,420),(x+50,380),(x+120,404),(x+200,372)],66,2)
    o+=P(cr([(x-60,460),(x+80,444),(x+240,462),(x+240,900),(x-60,900)],True),lg("#dcebc6","#a9cb95"),INK,1.5)+grass(x,480,x+175,800,step=36,big=3)
    return clip(f"M{x} 90h170v740h-170Z",o+cypress(x+(44 if fl>0 else 126),740,380,70)+blossom(x+(108 if fl>0 else 62),764,330,seed=seed)+ab_fence(x-6,800,190,84))
@scene("locked-box","#7c1f2c")
def _():
    b=rect(240,90,520,560,lg("#2a52a8","#bcd4ee"))+cloud(480,146,.5)+lb_garden(86,1,17)+lb_garden(744,-1,14)+sb_iwan(250,500,190,820)
    b+=clip("M326 380H674V806H326Z",G(cloth(cr([(320,370),(420,370),(408,470),(356,560),(364,840),(300,840),(300,370)],True),GR,GOLD,22)+cloth(cr([(680,370),(580,370),(592,470),(644,560),(636,840),(700,840),(700,370)],True),GR,GOLD,22)))
    b+=sc_hex(86,814,830,510,"#f0cda8","#c98a62",20)+rect(86,806,830,15,"#1f3a8a",GOLD,2)
    b+=sb_throne(500,920,280)+bk_cushion(500,770,150,120,OR)+fig(500,880,"#8a2433",TE,"crown",1.16,1,"#8d8478",((62,-100),(-48,-62)),True,collar=True,motif="#f0d078",sash=GOLD)
    b+=flower_rug(976,304,"#1a3277","#7c1f2c",124,752)
    # the wise men of Iran, who do not know the answer, and a guard of Rum
    b+=fig(212,900,GR,YE,"turban",1.02,1,"#241914",((18,-196),(-30,-96)),step=20,hc=RD,tilt=5)+fig(160,1064,PU,None,"turban",1.12,1,"#8d8478",((44,-124),(28,-112)),True,step=20,hc=TE)
    b+=fig(790,900,TE,WH,"turban",1.02,-1,"#4a3626",((18,-196),(-30,-96)),step=20,hc=OR,tilt=5)+spear(884,1062,300,2)
    b+=fig(846,1068,"#5d6fb0",None,None,1.06,-1,"#7a3a1c",((-34,-120),(38,-100)),step=20,sash=RD,extra=kr_roman(4,-240,1.05))
    # the locked box on its table, and the three pearls that the old man sees with his mind
    b+=P("M392 1226H620L636 1250H376Z",GOLD,INK,1.8)+"".join(P(f"M{a} 1250h16l3 24h-22Z",GOLD,INK,1.5) for a in(384,498,612))+box(506,1228,190,96)
    b+=P("M428 1030a84 56 0 1 0 168 0a84 56 0 1 0 -168 0Z","#f3dc92","none",0)+"".join(P(f"M{f(512+math.cos(a)*72)} {f(1030+math.sin(a)*42)}L{f(512+math.cos(a)*(94 if k%2 else 84))} {f(1030+math.sin(a)*(62 if k%2 else 53))}","none",GOLD,3) for k,a in enumerate([k*math.pi/12 for k in range(24)]))+P("M443 1030a69 38 0 1 0 138 0a69 38 0 1 0 -138 0Z","#7c5a8f",GOLD,3)
    b+="".join(lb_pearl(512+a,1030,17,k) for a,k in((-42,2),(0,1),(42,0)))
    b+=fig(294,1252,WH,GR,"turban",1.5,1,"#f7f3ea",((76,-134),(-40,-92)),step=20,hc=RD,extra=lb_blind(-190))
    b+=fig(728,1252,PU,"#dfe7ee","cap",1.46,-1,"#4a3626",((66,-112),(-36,-96)),step=20,hc=RD,motif="#c98f28")+lb_key(620,1086,1.15,-8)
    return b

def sm_shoe(x,y,c,s=1,f=1,r=0):
    return at(P("M-28 0C-30 -20 -22 -34 -20 -54H8L10 -20C24 -16 40 -14 44 -20C46 -8 42 0 34 0Z",c,INK,1.6)+P("M-21 -54H9V-45H-22Z",GOLD,INK,1.1)+P("M-28 -1H36","none","#3b2016",3.4)+flower(-6,-24,4.4,GOLD),x,y,s,f,r)
def sm_shop():
    """the open shop: an arch full of shoes, an awning and a room above"""
    x,w,top,fl=80,392,330,930;c=("#7a3b22",RD,TE,"#7a3b22",GR,BL)
    o=rect(x,top,w,fl-top,"#e8c896",INK,1.8)+clip(f"M{x} {top}h{w}v{fl-top}h{-w}Z","".join(P(f"M{x+(r%2)*15+k*30} {top+r*17}h30v17","none","#bf9560",1) for r in range(36) for k in range(13)))
    o+=rect(x,top,w,40,"#1f3a8a",GOLD,2.2)+vine(x+16,top+20,x+w-6,top+20,14,GOLD,60,"#e6c36a")+merlons(x,top,w,TE,28)
    d=archp(212,540,130,160);o+=P(d,GOLD,INK,2)+clip(archp(222,540,110,148),rect(200,360,160,200,NV)+fig(276,632,"#c98f28",None,"cap",.78,1,None,((34,-190),(26,-114)),motif=WH,step=20,hc=BL))+P(archp(222,540,110,148),"none",INK,1.4)+rect(202,534,150,18,RD,INK,1.5)+vine(210,543,346,543,6,GOLD,30,"#f0d078")
    for a in(112,374):o+=sc_lattice(a,536,66,110)
    o+=rect(112,600,336,fl-600,"#5a2a24",GOLD,4)
    for Y in(724,800):o+=rect(116,Y,328,9,"#a8743f",INK,1.4)+"".join(sm_shoe(148+k*62,Y,c[(k+Y//7)%6],.82) for k in range(5))
    n=8;z=400/n
    return o+"".join(P(f"M{f(96+i*z*.9+10)} 578h{f(z*.9)}L{f(84+(i+1)*z)} 636q{f(-z/2)} 26 {f(-z)} 0Z",RD if i%2 else "#fbf0dc",INK,1.6) for i in range(n))
def sm_scales(x,y):
    o=P(f"M{x-78} {y+18}Q{x} {y+8} {x+78} {y+18}","none",INK,8)+P(f"M{x-78} {y+18}Q{x} {y+8} {x+78} {y+18}","none",GOLD,5)+P(f"M{x} {y+13}V{y-6}","none",INK,4)+C(x,y+13,6,GOLD,INK,1.4)
    for a in(x-78,x+78):
        o+="".join(P(f"M{a} {y+18}L{a+k} {y+96}","none",INK,1.7) for k in(-36,0,36))
        o+=("".join(sm_coin(a+k,y+92-j*8) for j in range(3) for k in range(-20+j*8,21-j*8,10)) if a>x else rect(a-20,y+72,40,24,"#6f7788",INK,1.7)+rect(a-7,y+63,14,10,"#6f7788",INK,1.4))+P(f"M{a-42} {y+96}H{a+42}Q{a} {y+130} {a-42} {y+96}Z",GOLD,INK,1.8)
    return o
def sm_coin(x,y,r=7.5):return C(x,y,r,"#e6edf3",INK,1.1)+C(x,y,r*.55,"none","#8793a3",1.1)
@scene("shoemaker","#5b4a1f")
def _():
    b=goldsky(W0,560)+cloud(300,170,.95)+cloud(640,150,.7,-1)
    b+=castle(664,420,170,130,TE,OR,door=False)+peek((524,580),284,.54,3,("turban","cap"),-1)+crest([(440,440),(560,404),(700,430),(820,392),(960,420)],80,3)
    b+=jz_plain(520,"#e9efcf","#b9d0a0",44,9,lambda x,y:x<480 and y<960 or 200<x<820 and y>980)
    b+=blossom(868,690,270,seed=21,lean=-.08)+cypress(520,650,220)+sm_shop()
    # the king's camel waits for its load
    load="".join(P(cr([(a-40,58),(a-50,-6),(a-28,-44),(a+28,-44),(a+50,-6),(a+40,58)],True),"#d9b97c",INK,2.2)+P(cr([(a-36,-30),(a,-24),(a+36,-30)]),"none",RD,6) for a in(-88,46))
    b+=at(camel()+cloth("M-150 -70C-110 -100 -50 -104 0 -122C50 -104 90 -90 124 -66C128 -20 122 0 108 30C40 46 -70 44 -136 28C-150 0 -154 -30 -150 -70Z",BL,GOLD,22)+load,752,730,.62,-1)
    b+=P(cr([(554,668),(530,704),(506,752)]),"none",RD,3)+fig(490,906,GR,None,"cap",1.0,1,"#241914",((16,-154),(-32,-100)),step=20,hc=RD)
    # the bench
    b+=rect(110,966,190,18,"#a8743f",INK,1.8)+"".join(rect(a,984,14,74,"#8a5a30",INK,1.6) for a in(122,272))+sm_shoe(150,966,RD,.95)+sm_shoe(228,966,GR,.95)
    b+=fig(312,1240,"#c98f28","#5a4a40","cap",1.52,1,"#8d8478",((92,-172),(-38,-100)),step=20,hc=DK,sash=RD,tilt=4)+sm_scales(464,972)
    b+=fig(764,1240,BL,RD,"turban",1.48,-1,"#241914",((74,-116),(-34,-96)),step=20,hc=GR,sash=GOLD)
    # the silver
    w,x,y=150,560,1268;b+=P(f"M{x-75} {y-66}L{x-60} {y-140}H{x+60}L{x+75} {y-66}Z","#5a2a24",INK,1.8)+P(f"M{x-64} {y-70}L{x-51} {y-130}H{x+51}L{x+64} {y-70}Z","none",GOLD,2.4)
    b+="".join(sm_coin(x+k,y-66-j*9,9) for j in range(4) for k in range(-60+j*13,61-j*13,13))+rect(x-w/2,y-66,w,66,"#7a3b22",INK,1.8)+rect(x-w/2+7,y-59,w-14,52,"none",GOLD,2.4)+vine(x-60,y-33,x+60,y-33,13,GOLD,40,"#e6c36a")
    b+=brook([(980,1304),(700,1312),(480,1306),(260,1314),(20,1304)],14)
    return b+"".join(sm_coin(a,e,8) for a,e in((462,1262),(480,1272),(444,1276),(652,1274),(668,1264)))

def bn_stone(x,y,w,h):
    """a wall of pale stones, each a little different"""
    o=rect(x,y,w,h,"#e6cfa6");r=0;Y=y
    while Y<y+h:
        X=x-(r%2)*24
        while X<x+w:o+=P(f"M{X} {Y}h48v30h-48Z",R.choice(("#ecd8b2","#e6cfa6","#dcc096","#f0dfc0","#e3c8b0")),"#a98558",1);X+=48
        Y+=30;r+=1
    return clip(f"M{x} {y}h{w}v{h}h{-w}Z",o)+rect(x,y,w,h,"none",INK,1.8)
def bn_window(x,y,w,h,inside=""):
    d=archp(x,y,w,h);return P(archp(x-10,y+8,w+20,h+20),"#1f3a8a",GOLD,2.4)+P(d,"#4a1c2c",GOLD,3)+clip(d,inside)+P(d,"none",INK,1.3)
def bn_house():
    """the House of God: a stone front with an iron door, and a domed tower with a small cross"""
    o=bn_stone(772,470,130,540)+rect(764,452,146,26,"#1f3a8a",GOLD,2.4)+vine(768,465,906,465,9,GOLD,46,"#e6c36a")+merlons(766,452,142,TE,28)
    o+=P("M776 428C764 372 806 344 837 306C868 344 910 372 898 428Z",lg("#4fb0b0","#1f6f78"),INK,2)+"".join(P(cr([(837,308),(837+k*20,366),(837+k*17,428)]),"none","#a5e0d6",1.6) for k in(-2,-1,0,1,2))+rect(772,424,130,10,GOLD,INK,1.3)+P("M834 306V262H840V306ZM822 274H852V280H822Z",GOLD,INK,1.3)
    o+=bn_window(800,632,74,118,fig(838,704,"#3f3a5a","#e9e2d6","cap",.74,-1,"#f7f3ea",((26,-172),(-20,-172)),hc="#2a2233",motif="#8d86a8",tilt=8))
    o+=bn_stone(440,560,344,450)
    o+=rect(452,650,320,360,"#1f3a8a",GOLD,3)+vine(462,672,762,672,14,GOLD,60,"#f0d078")+"".join(vine(X,700,X,1000,11,GOLD,56,"#f0d078") for X in(474,750))+tiles(498,700,228,310,TE,RD,"#f3e2c2",24)
    d=archp(530,1010,164,250);o+=P(d,"#5c6472",GOLD,6)+P("M612 764V1010","none",INK,3)+clip(d,"".join(rect(530,Y,164,14,"#464d5c",INK,1) for Y in(836,900,964)))+"".join(C(612+a,Y,5,"#c3cad6",INK,1) for Y in(843,907,971) for a in(-68,-46,-22,22,46,68))+"".join(C(612+a,930,9,"none","#c3cad6",3) for a in(-14,14))
    return o+P("M480 1010H744L760 1034H464Z","#f0dfc0",INK,1.6)+P("M464 1034H760L772 1054H452Z","#dcc096",INK,1.6)
def bn_shield(x,y,c,s=1):return G(C(0,0,46,c,INK,2)+C(0,0,37,"none",GOLD,3)+shamseh(0,0,17,10),f"translate({x} {y}) scale({s})")
def bn_guard(x,y,robe,trous,s,f,beard,front,back,c=None,sp=0,**k):
    """a foot soldier with a spear, a shield or only his hands"""
    h=(x+f*s*front[0],y+s*front[1]);o=kr_foot(robe,trous,"helmet",beard,front,back,**k)
    if sp:o=at(o,x,y,s,f)+spear(h[0],y+s*50,sp,0)+at(arm2(32,-172,*front,robe,"#f6d9bd",1),x,y,s,f)
    else:o=at(o,x,y,s,f)
    return o+(bn_shield(x+f*s*back[0],y+s*back[1],c,s) if c else "")
@scene("bandui","#6b2a1c")
def _():
    b=goldsky(W0,640)+cloud(250,170,.9)+cloud(790,200,.5,-1)
    b+=crest([(40,420),(150,360),(290,384),(420,330),(560,360),(700,310),(960,360)],92,3)
    b+=kr_sheet([(20,490),(200,460),(400,480),(600,440),(980,470)],("#efd9c4","#e2c3a8"))
    # Khosrow, plainly dressed, looks back once more
    b+=kr_dust(420,590,.55,1)+at(kr_ride("#8a6a4a","#5a4a40","#5a3424",BL,"turban","#4a3626",(108,-108),(40,-116),mane="#2a1a16",run=True,motif="#7d6a50",hc="#8a6a4a",sash="#5a4a40"),312,500,.66,-1)
    b+=crest([(20,640),(130,590),(260,606),(390,584),(520,640)],70,2)
    b+=kr_sheet([(20,700),(160,650),(330,664),(480,640),(700,700),(980,680)],("#dfe8c6","#a9c99a"))+grass(100,720,920,1300,big=9,avoid=lambda x,y:(430<x<920 and y<1080) or y>1230 and x<760)
    b+=bn_house()
    # Bandui on the roof
    x,y,s=606,541,1.36;b+=fig(x,y,RD,"#e8733f","crown",s,-1,"#4a3626",((84,-168),(-78,-150)),motif="#f9e08a",sash=GOLD,collar=True)+"".join(C(x+a,y-s*217,4.4,GOLD,INK,1) for a in(-26,22))
    b+=rect(432,528,358,44,"#1f3a8a",GOLD,2.6)+vine(438,550,784,550,15,GOLD,60,"#e6c36a")+merlons(434,530,356,TE,32)
    # the soldiers who came for the king
    b+=banner(196,850,240,PU,1,80)
    b+=bn_guard(330,838,"#c98f28",PU,.72,1,None,(56,-150),(-46,-96),BL,sp=230)
    b+=bn_guard(152,858,OR,GR,.76,1,"#241914",(56,-150),(-30,-96),sp=240)+bn_guard(244,890,TE,RD,.8,1,"#8d8478",(70,-206),(-44,-96),RD,tilt=-10)
    b+=blossom(872,1090,230,seed=6,lean=-.05)
    b+=at(kr_ride(PU,"#5b6b3a","#2b2630",YE,"helmet",None,(76,-232),(60,-116),tilt=-10,quiver=TE),720,1124,.72,-1)
    b+=at(kr_ride(GR,BL,"#a8663c",OR,"helmet","#241914",(98,-226),(60,-116),mane="#3b2016",tilt=-10,sash=BL,motif="#f0d078",quiver=RD),272,1100,.72)
    return b+brook([(970,1296),(760,1286),(520,1298),(300,1286),(40,1294)],15)

def fz_glow(x,y,r):
    i=uid("g");defs.append(f'<radialGradient id="{i}"><stop offset="0" stop-color="#ffe89a" stop-opacity=".6"/><stop offset=".4" stop-color="#fbe08a" stop-opacity=".25"/><stop offset="1" stop-color="#fbe08a" stop-opacity="0"/></radialGradient>');return C(x,y,r,f"url(#{i})")
def fz_niche(x,y,w,h,things):
    d=archp(x,y,w,h);return P(archp(x-7,y+6,w+14,h+14),"#1f3a8a",GOLD,2.4)+P(d,"#7c5a4a",INK,1.4)+clip(d,rect(x,y-h*.46,w,5,"#e6c36a",INK,1)+things)
def fz_books(x,y,n,cs,h=44):
    """books in a row on their shelf"""
    o="";X=x
    for i in range(n):w=(13,10,15,12)[i%4];z=h-(i*7)%12;o+=rect(X,y-z,w,z,cs[i%len(cs)],INK,1.2)+rect(X+1,y-z+7,w-2,3,GOLD)+rect(X+1,y-11,w-2,3,GOLD);X+=w+1
    return o
def fz_house():
    """the poet's room: a white wall with shelves inside a tiled arch, a lapis frieze and battlements above it"""
    x,w,top,fl=80,530,250,860;o=tiles(x,top,w,fl-top,"#1f6f78","#3f6fa8","#e3d6c8",22)+rect(x,top,w+5,52,"#1f3a8a",GOLD,2.4)+vine(x+16,top+26,x+w+6,top+26,18,GOLD,70,"#e6c36a")+merlons(x+12,top,w,TE,30)
    o+=rect(120,top+72,452,fl-top-72,"#1f3a8a",GOLD,3)+"".join(vine(X,top+98,X+q*140,top+98,16,GOLD,60,"#f0d078")+vine(X-q*2,top+120,X-q*2,fl,9,GOLD,50,"#f0d078") for X,q in((136,1),(556,-1)))
    d=archp(156,fl,380,fl-top-96);r=rect(140,top,420,700,"#f4ead6")
    for X in(196,496):r+=P(cr([(X,560),(X+8,500),(X-6,450),(X,410)]),"none","#7fa6d6",2.6)+"".join(P(f"M{X} {Y}q{q*12} -14 {q*26} -8q{-q*10} 12 {-q*26} 8Z","#9fbfe0","#3b65a4",.9) for Y,q in((540,1),(520,-1),(490,1),(466,-1),(440,1)))+flower(X,406,11,"#7fa6d6")
    cs=(RD,TE,PU,"#c98f28",BL,GR)
    r+=fz_niche(286,570,120,170,fz_books(292,570,8,cs)+fz_books(300,492,6,cs[2:],38))
    r+=fz_niche(182,790,86,170,fz_books(188,790,6,cs[1:])+ewer(225,712,.72,"#5d8bc4"))+fz_niche(424,790,86,170,fz_books(430,712,5,cs[3:],36)+"".join(rect(434,790-k*14,64-k*6,13,c,INK,1.2) for k,c in enumerate((BL,RD,"#c98f28"))))
    r+=sc_lattice(308,792,76,160)
    r+=rect(140,806,420,60,"#14504f",GOLD,2)+vine(146,834,554,834,16,GOLD,60,"#e6c36a")
    return o+P(d,GOLD,INK,2)+clip(archp(166,fl,360,fl-top-110),r)+P(archp(166,fl,360,fl-top-110),"none",INK,1.6)
def fz_cushion(x,y,w,h,c):return cloth(cr([(x-w/2,y-h*.4),(x,y-h*.52),(x+w/2,y-h*.4),(x+w*.47,y),(x+w/2,y+h*.4),(x,y+h*.5),(x-w/2,y+h*.4),(x-w*.47,y)],True),c,GOLD,19)+"".join(P(f"M{x+a*w/2} {y+e*h*.4}l{a*12} {e*4}M{x+a*w/2} {y+e*h*.4}l{a*9} {e*11}","none",GOLD,3) for a in(-1,1) for e in(-1,1))
@scene("ferdowsi-son","#3a4a7a")
def _():
    b=nightsky(620)+moon(716,180)+cloud(330,176,.7,1,"#cfd9ee","#5d7dc0")
    b+=crest([(560,420),(680,370),(800,400),(960,350)],78,3,NCORAL)+kr_sheet([(560,520),(700,480),(820,500),(960,470)],("#7fa090","#5f8f7a"))+grass(600,540,920,880,"#3f6a5a","#a9c9a0",38,5)
    b+=cypress(672,800,330)+blossom(806,860,400,seed=14,lean=.02)
    # the old servant with a lamp
    b+=G(fz_glow(708,770,100))+fig(764,890,"#6b5f4a","#8a7a5a","turban",.96,-1,"#d8d2c4",((52,-140),(-28,-100)),tilt=12,hc=TE,sash=RD,hair="#8d8478")
    b+=P("M702 784L698 748H726L722 784Z","#fff0b0",INK,1.5)+flame([(712,780),(714,770),(711,762),(712,754)],5)+P("M696 748L712 730L728 748ZM699 784H725V791H699Z",GOLD,INK,1.4)
    b+=fz_house()+ab_fence(622,886,290,70)
    b+=sc_hex(90,880,820,440,"#8fb3ba","#4f7f8f",19)+rect(90,872,820,16,"#1f3a8a",GOLD,2)
    b+=flower_rug(940,330,"#1a3277","#5a2a52",112,776)+P("M212 968H788L838 1240H162Z","none",GOLD,2)+G(shamseh(0,0,84,16),"translate(560 1010) scale(1 .5)")
    b+=fz_glow(610,900,400)
    # his son's place
    b+=fz_cushion(766,1052,184,130,TE)+fz_cushion(764,1150,220,86,RD)
    b+=G(P(cr([(-34,10),(-36,-14),(-20,-34),(6,-38),(32,-26),(36,2),(20,16),(-14,18)],True),WH,INK,1.8)+"".join(P(cr(q),"none","#9c8a78",1.7) for q in([(-32,4),(-10,-20),(20,-34)],[(-22,14),(6,-8),(34,-18)],[(-2,17),(16,4),(36,-4)]))+P("M-8 -34L2 -66L12 -36Z",TE,INK,1.4)+C(2,-34,5,GOLD,INK,1),"translate(762 1108) scale(1.12)")
    # Ferdowsi at his desk
    x,y,s=322,1222,1.72
    b+=fz_cushion(196,1130,130,170,PU)
    b+=fig(x,y,WH,BL,"turban",s,1,"#fffdf6",((90,-90),(74,-54)),True,hc=GOLD,tilt=9,motif="#f0d078",hair="#8d8478",sash="#c98f28",step=18)
    b+=P("M466 1176H664L692 1262H440Z","#a8562a",INK,1.8)+P("M478 1186H652L672 1250H460Z","none",GOLD,2.4)+vine(480,1220,654,1220,16,GOLD,50,"#f0d078")+rect(456,1164,220,14,"#c47a35",INK,1.6)
    b+=book(560,1138,1.12)+at(arm2(24,-116,96,-84,BL,"#f6d9bd",1),x,y,s)+G(P("M0 0L30 -62","none",INK,7)+P("M0 0L30 -62","none","#c98f4a",4.4),"translate(494 1130)")
    b+=candle(610,1050,1.5)
    b+=G(P("M-20 0L-17 -26H17L20 0Z",BL,INK,1.6)+P("M-12 -26V-34H12V-26Z",GOLD,INK,1.3),"translate(740 1282)")+scroll(222,1264,.56,16)+scroll(330,1270,.56,-10)
    for k in range(16):X,Y=R.uniform(700,890),R.uniform(910,1290);b+=P(f"M{f(X)} {f(Y)}q6 -8 13 -2q-4 8 -13 2Z",R.choice(("#f3b6c2","#fff3f0")),INK,.8)
    return b

def gd_stride(col,cl,mane):
    """a horse in a long stride, all four hooves on the ground at y=206"""
    dk=mix(col,"#8a86a0",.22);hf=lambda x:P(f"M{x-10} 188h20l7 18h-30Z",GOLD,INK,1.4);L=lambda q,w,c:P(rib(q,[w,w*.56,w*.3,w*.27],24),c,INK,2)
    o=L([(-92,30),(-66,92),(-54,142),(-34,192)],38,dk)+hf(-32)+L([(104,30),(92,100),(76,142),(52,192)],27,dk)+hf(53)
    o+=feather([(-160,-24),(-212,-22),(-236,46),(-258,120)],[9,23,20,1],mane,mane,8,"#6b5f78")
    o+=L([(-128,30),(-140,96),(-186,140),(-200,192)],43,col)+hf(-199)+L([(134,30),(178,92),(196,140),(222,192)],30,col)+hf(224)
    return o+horse(0,0,1,col,1,cl,mane,False)[0]
def gd_cat(x,y,s,c="#c9a27a"):
    """the cat with a red collar and golden earrings"""
    o=P(rib([(-30,-8),(-60,-12),(-68,-44),(-52,-66)],[7,8,7,5]),c,INK,1.5)+P(cr([(-34,0),(-36,-34),(-14,-58),(12,-56),(26,-30),(28,0)],True),c,INK,1.6)+P("M10 0V-26M24 0V-22","none",INK,1.2)
    o+=P("M-14 -70L-14 -100L2 -88H18L34 -100L34 -68Q30 -48 10 -48Q-10 -48 -14 -70Z",c,INK,1.6)+"".join(P(f"M{X-6} -71Q{X} -80 {X+6} -71Q{X} -65 {X-6} -71Z","#c9dd6a",INK,1)+P(f"M{X} -76v8","none","#111",2.2) for X in(1,20))
    o+=P("M8 -62h6l-3 4Z","#e58aa0",INK,.8)+P("M11 -58q-4 5 -8 2M11 -58q4 5 8 2M-2 -60l-18 -3M-2 -57l-17 3M24 -60l18 -3M24 -57l17 3","none",INK,1)+"".join(P(q,"none","#7a4f2a",2.6) for q in("M-32 -30l12 4","M-34 -20l12 4","M-32 -40l12 5","M5 -88v8","M10 -89v9","M15 -88v8","M-56 -20l-10 4","M-62 -36l-12 0"))
    return at(o+P("M-8 -51Q10 -40 28 -51","none",INK,9)+P("M-8 -51Q10 -40 28 -51","none",RD,6.4)+C(10,-43,5.4,GOLD,INK,1)+"".join(C(X,-90,5,"none",GOLD,2.6) for X in(-15,35)),x,y,s)
def gd_palace(x,w,top,floor):
    """the palace: a balcony for the king and Shirin, below it a tiled gate"""
    c=x+w/2;o=tiles(x,top,w,floor-top,TE,"#a8396b","#f3dcc0",22)+rect(x-8,top,w+16,48,"#1f3a8a",GOLD,2.4)+vine(x,top+24,x+w,top+24,16,GOLD,64,"#e6c36a")+merlons(x-6,top,w+12,GR,30)
    a,q=x+34,w-68;d=archp(a+18,top+310,q-36,222);o+=rect(a,top+66,q,250,"#1f3a8a",GOLD,3)+"".join(vine(X,top+86,X,top+300,9,GOLD,48,"#f0d078") for X in(a+10,a+q-10))+"".join(shamseh(X,top+108,15,10) for X in(a+44,a+q-44))
    o+=P(archp(a+10,top+318,q-20,240),GOLD,INK,1.8)+clip(d,rect(a,top+60,q,260,"#7c1f2c")+vine(a,top+150,a+q,top+150,20,GOLD,60,"#e6c36a")
      +fig(c-46,top+400,"#c98f28",BL,"crown",.98,-1,"#4a3626",((64,-160),(-30,-120)),collar=True)+fig(c+54,top+400,PR,YE,"diadem",.94,-1,None,((36,-178),(-30,-120)),fem=True,motif=WH,tilt=6))+P(d,"none",INK,1.5)
    o+=cloth(f"M{a+6} {top+286}H{a+q-6}V{top+338}H{a+6}Z",RD,GOLD,18)+rect(a-10,top+280,q+20,12,GOLD,INK,1.4)+rect(a-10,top+334,q+20,12,GOLD,INK,1.4)
    e=archp(c-66,floor,132,floor-top-372);return o+P(archp(c-82,floor,164,floor-top-354),"#1f3a8a",GOLD,3)+P(e,"#1f5a3a",GOLD,4)+P(f"M{c} {floor-150}V{floor}","none",GOLD,3)+"".join(shamseh(c+k,floor-70,16,10) for k in(-34,34))
def gd_goblet(x,y,s=1):return G(P("M-20 -34H20Q20 -6 4 -2V14L16 22H-16L-4 14V-2Q-20 -6 -20 -34Z",GOLD,INK,1.6)+P("M-18 -34Q0 -26 18 -34Q0 -42 -18 -34Z","#8a1f2c",INK,1.1)+"".join(C(k,-20,3,RD,INK,.7) for k in(-10,0,10)),f"translate({x} {y}) scale({s})")
@scene("gordieh","#14504f")
def _():
    b=goldsky(W0,640)+cloud(300,176,1)+cloud(480,250,.5,-1)
    b+="".join(spear(x,430,220,q) for x,q in((150,-3),(262,2),(372,-2)))+banner(272,430,300,RD,1,72)
    b+=peek((150,232,316,398),304,.62,1,("helmet","turban"),1)+crest([(40,440),(180,400),(320,432),(450,390),(600,430)],88,3)
    b+=kr_sheet([(20,540),(200,500),(380,524),(600,490)],("#f0dcc0","#dfc09a"),800)
    b+=jz_plain(560,"#dcebc6","#a4c795",42,13,lambda x,y:x>540 and y<860)
    b+=cypress(500,800,360)+blossom(180,830,350,seed=9,lean=.04)+cypress(332,790,250)+ab_fence(100,812,470)
    b+=gd_palace(566,330,250,830)+rect(540,826,380,18,"#f3e2c2",INK,1.6)+rect(520,844,400,16,"#dcc096",INK,1.6)
    b+=brook([(970,960),(800,930),(560,950),(330,900),(40,920)],13)
    # two of the palace watch
    b+=fig(846,1080,OR,TE,"veil",1.1,-1,None,((44,-138),(28,-128)),fem=True,hc=RD,motif=WH)+gd_goblet(796,922,1)+fig(756,1010,RD,BL,"turban",1.0,-1,None,((30,-206),(-30,-96)),tilt=-6,hc=GR)
    # Gordieh
    x,y,s=404,1058,1.06
    hair=P(rib([(-12,-246),(-52,-236),(-96,-262),(-168,-232)],[13,18,15,0],24),"#17101a",INK,1.4)+"".join(P(cr([(-16,-246+k),(-54,-236+k),(-96,-260+k),(-140,-244+k)]),"none","#6b5f78",1.1) for k in(-6,1,8))
    b+=spear(x+s*112-253,y-s*222+162,520,57.4)
    r=jz_ride(PR,GR,"helmet",None,(112,-222),None,motif="#f0d078")
    b+=at(gd_stride("#2b2630",RD,"#0f0c14")+arm2(-30,-172,64,-112,PR,"#f6d9bd",-1)+hair+r,x,y,s)
    b+=at(arm2(32,-172,112,-222,PR,"#f6d9bd",1),x,y,s)
    return b+gd_cat(812,1284,1.36)

def bb_tree(x,y,h,w):
    """the great cypress, with an opening among its leaves where the minstrel sits"""
    o=cypress(x,y,h,w);X,Y,r=x-6,y-h*.46,124;leaf=("#1f5a40","#2c6d4b","#3f8a5a")
    o+=C(X,Y,r,"#0f2f28",INK,1.6)+C(X,Y,r*.86,"#e9d98a",x_='opacity=".16"')+P(rib([(X-84,Y+88),(X,Y+96),(X+86,Y+86)],[9,11,8]),"#7a4a2a",INK,1.6)
    s=.87;o+=fig(X+6,Y+92,GR,"#1f5a3a","turban",s,-1,None,((16,-114),(-48,-152)),True,hc="#a9c95a",motif="#a9c95a",sash="#5f9a4a",tilt=8).replace("#fbf6ea","#8fc06a")
    o+=lute(X-9,Y+30,52,.87)+at(arm2(-24,-116,-48,-104,"#1f5a3a","#f6d9bd",-1)+arm2(24,-116,16,-66,"#1f5a3a","#f6d9bd",1),X+6,Y+92,s,-1)
    for i in range(44):
        a=i*math.pi/22;q=lambda t,k:(X+math.cos(a+t)*r*k,Y+math.sin(a+t)*r*k);e=(1.16,.8)[i%2];o+=P(rib([q(-.06,1),q(.05,(1+e)/2),q(.22,e)],[2,8,0],10),leaf[i%3],INK,1)+P(cr([q(-.04,1),q(.05,(1+e)/2),q(.18,e)]),"none","#7fb07a",1)
    return o
def bb_lamp(x,y,s=1):
    """a lantern with its light"""
    return G("".join(C(0,-20,k,"#fbe08a",x_='opacity=".13"') for k in(84,58,38))+P("M-14 0L-17 -34H17L14 0Z","#fff0b0",INK,1.5)+flame([(0,-4),(3,-14),(-1,-22),(1,-30)],6)+P("M-19 -34L0 -54L19 -34ZM-17 0H17V7H-17Z",GOLD,INK,1.5)+C(0,-60,6,"none",GOLD,3),f"translate({x} {y}) scale({s})")
@scene("barbad","#1f5a6a")
def _():
    b=nightsky(700)+moon(224,176)+cloud(430,206,.8,1,"#cfd9ee","#5d7dc0")
    # the search has reached the hills
    b+=peek((330,846),300,.62,1,("turban",))+bb_lamp(284,284,.7)+bb_lamp(796,282,.7)
    b+=crest([(40,440),(180,380),(340,420),(480,380),(640,420),(800,390),(960,440)],84,3,NCORAL)
    b+=kr_sheet([(20,480),(260,450),(560,480),(980,460)],("#7f8fb0","#6a86a0"),800)
    b+=jz_plain(560,"#86ab9c","#4f8272",42,16,lambda x,y:x<540 and y<1070,("#2f6a54","#a9c9a0"))
    b+=blossom(136,790,330,seed=5,lean=.05,c="#fff3f0")+cypress(540,740,330)
    b+=bb_tree(692,960,800,384)
    # the king and Shirin
    b+=sb_throne(296,1010,310)
    b+=fig(226,972,BL,"#c98f28","crown",1.2,1,"#4a3626",((66,-140),(-44,-70)),True,collar=True,motif="#f0d078",tilt=-12)+fig(376,972,PR,YE,"diadem",1.14,-1,None,((-30,-112),(38,-72)),True,True,motif=WH,sash=TE,tilt=8,turn=-1)
    # the servants: one searches with a lamp, one brings wine
    b+=fig(848,1066,PU,YE,"turban",1.0,-1,"#241914",((56,-200),(-30,-96)),tilt=-14,hc=OR)+bb_lamp(790,926,.86)
    b+=flower_rug(1086,196,"#7c1f2c","#1a3277",130,740)
    b+=fig(530,1180,"#a8396b","#f3d9e6","cap",1.1,-1,None,((60,-136),(44,-112)),motif=RD,sash=GOLD,hc=TE)+ewer(462,1036,.9,GOLD)
    b+=candle(152,1150,1.2)+fruit(520,1238,1.2)+ewer(396,1176,1.1,"#c98f28")
    # Sarkash with his harp, and a drummer
    b+=fig(740,1254,"#5a2a52","#8a8f9d","turban",1.34,-1,"#241914",((56,-96),(40,-66)),True,hc="#8a2433",motif="#f0d078",tilt=6)+at(harp(0,0,1.1),676,1190,1,-1)
    b+=at(arm2(24,-116,66,-92,"#8a8f9d","#f6d9bd",1),740,1254,1.34,-1)
    return b+fig(222,1272,OR,WH,"turban",1.2,1,None,((60,-120),(52,-84)),True,hc=GR)+G(C(0,0,34,"#f3e2c2",INK,2)+C(0,0,26,"none",RD,2)+flower(0,0,10,RD),"translate(308 1130)")

def sy_dome(x,y,r):
    """a turquoise dome on a tiled drum; y is the foot of the drum"""
    d=cr([(x-r,y-60),(x-r*1.09,y-60-r*.42),(x-r*.8,y-60-r*.95),(x-r*.28,y-60-r*1.3),(x,y-60-r*1.62),(x+r*.28,y-60-r*1.3),(x+r*.8,y-60-r*.95),(x+r*1.09,y-60-r*.42),(x+r,y-60)],True)
    g="".join(P(cr([(x+k*r*.2,y-50),(x+k*r*.22,y-60-r*.45),(x+k*r*.13,y-60-r*1.05),(x,y-60-r*1.6)]),"none","#14504f",1.6,.7) for k in range(-5,6))+vine(x-r*1.1,y-60-r*.3,x+r*1.1,y-60-r*.3,17,GOLD,58,"#e6c36a")
    o=P(d,lg("#7fcac4","#2f8f94","#1f6f78",x2=.5),INK,2)+clip(d,g)+P(d,"none",INK,2)+tiles(x-r*.94,y-60,r*1.88,62,"#c4382f",TE,"#f3e2c2",20)+rect(x-r*1.02,y-68,r*2.04,14,GOLD,INK,1.5)
    return o+P(f"M{x} {y-56-r*1.6}v-44","none",GOLD,5)+C(x,y-62-r*1.62,8,GOLD,INK,1.3)+C(x,y-82-r*1.62,5.5,GOLD,INK,1.2)
def sy_lamp(x,y,l):
    """a glass lamp on chains"""
    o="".join(P(f"M{x} {y}L{x+k} {y+l}","none",GOLD,2) for k in(-20,0,20))+C(x,y+l+26,62,"#f9e08a",x_='opacity=".28"')
    return o+P(cr([(x-24,y+l),(x-12,y+l+18),(x-27,y+l+42),(x-10,y+l+62),(x+10,y+l+62),(x+27,y+l+42),(x+12,y+l+18),(x+24,y+l)],True),"#dff0ee",INK,1.6)+vine(x-22,y+l+42,x+22,y+l+42,9,"#1f3a8a",22,"#1f3a8a")+flame([(x,y+l+4),(x+3,y+l-8),(x,y+l-24)],8)
def sy_tomb(x,y,w,h):
    """a marble tomb under a cloth, with the king's crown on it; y is its foot"""
    o=P(f"M{x-22} {y}h{w+44}l-14 -20h{-w-16}Z","#e9dcc6",INK,1.8)+rect(x,y-h,w,h-18,lg("#fbfdff","#d3dfec"),INK,2)
    for k in range(4):q=w/4;o+=P(archp(x+k*q+12,y-28,q-24,h-46),"#c9dbe8","#5d7da3",1.4)+flower(x+(k+.5)*q,y-h*.52,11,("#5d8bc4","#e58aa0")[k%2])+P(f"M{x+(k+.5)*q} {y-h*.42}V{y-30}m0 -8q-14 0 -18 -14m18 14q14 0 18 -14","none","#2f7a56",1.8)
    o+=cloth(f"M{x+34} {y-h-54}H{x+w-34}L{x+w+12} {y-h}V{y-h+16}H{x-12}V{y-h}Z","#7c1f2c",GOLD,20)+P(f"M{x-12} {y-h}H{x+w+12}","none",GOLD,3)+"".join(P(f"M{x-8+k*16} {y-h+16}v9","none",GOLD,3) for k in range(int(w/16)+2))
    return o+P(cr([(x+w*.5-62,y-h-32),(x+w*.5,y-h-48),(x+w*.5+62,y-h-32),(x+w*.5+48,y-h-18),(x+w*.5-48,y-h-18)],True),TE,INK,1.6)+crown(x+w*.5,y-h-36,2.1)
def sy_posy(x,y,s=1,r=0):
    """a bunch of flowers"""
    q=((-26,-50,RD),(-6,-64,WH),(17,-58,"#e58aa0"),(31,-38,YE),(-34,-28,"#e58aa0"),(4,-40,RD),(-14,-30,YE),(18,-24,WH))
    return at("".join(P(f"M0 14Q{a*.3} {b*.5} {a} {b}","none","#2f6239",2.4)+P(f"M{a*.5} {b*.5}q9 -9 15 -3q-6 9 -15 3Z","#5f9a5a","#24502f",.8) for a,b,_ in q)+"".join(flower(a,b,11,c) for a,b,c in q),x,y,s,1,r)
@scene("shirin-end","#3a1420")
def _():
    b=rect(0,0,W0,700,lg("#4b4f8f","#b58ab0","#f3c9a8"))+cloud(230,180,.72,1,"#f3e6ee","#8a6fae")+cloud(790,215,.62,-1,"#f3e6ee","#8a6fae")
    b+=P("M60 420H940V820H60Z","#b9c9a8","none",0)+crest([(50,430),(160,380),(270,410),(420,390),(600,400),(740,404),(850,366),(960,410)],80,2)+jz_plain(520,"#d6dfc0","#a3bd94",38,6)
    b+=sy_dome(500,350,112)
    # the garden on both sides, and people of the court who mourn behind the fence
    b+=cypress(150,770,370,70)+cypress(850,770,370,70)+blossom(226,770,250,seed=9,c="#fff3f0")+blossom(776,770,250,seed=12,c="#fff3f0")
    b+=fig(136,830,"#5d6fb0","#2b3570","turban",.86,1,"#f7f3ea",((26,-128),(14,-112)),hair="#f7f3ea",tilt=9,hc=GOLD)+fig(866,830,"#6f7f55",None,"turban",.86,-1,"#241914",((24,-196),(-14,-100)),tilt=9,hc=TE)
    b+=ab_fence(92,812,140,70)+ab_fence(774,812,132,70)
    # the tomb house
    b+=sb_iwan(236,528,336,806)
    b+=clip(archp(300,806,400,374),G("".join(cloth(cr([(500-q*204,410),(500-q*70,410),(500-q*92,520),(500-q*168,640),(500-q*150,806),(500-q*230,806),(500-q*230,410)],True),"#8a2433",GOLD,22)+P(rib([(500-q*206,630),(500-q*180,646),(500-q*152,634)],[8,9,6]),GOLD,INK,1.3) for q in(1,-1))))+P(archp(300,806,400,374),"none",GOLD,4)+sy_lamp(500,440,96)
    b+=ab_pave(80,806,850,520).replace("#8fc7c0","#c9b8d6").replace("#c9e6dd","#e9dfee").replace("#b4dcd4","#d9cbe3").replace("#d8efe6","#f3ebf3").replace("#5f9f9a","#9a86b0")+rect(80,798,850,14,"#1f3a8a",GOLD,2)
    b+=flower_rug(948,330,"#1f3a8a","#3a1420",130,740)
    b+=candle(424,938,1.25)+candle(870,960,1.25)+sy_tomb(440,1062,390,122)
    # flowers at its foot
    b+="".join(flower(x,y,12,c)+P(f"M{x+10} {y+4}q14 8 26 4","none","#2f6239",2.4) for x,y,c in((470,1086,"#e58aa0"),(530,1096,WH),(596,1086,RD),(662,1098,YE)))
    # Shirin
    b+=fig(286,1256,PR,"#f3d9e6","veil",1.56,1,None,((70,-136),(56,-118)),fem=True,hc=WH,motif=WH,step=14,tilt=9)
    b+=sy_posy(394,1068,1.25,14)+at(arm2(24,-164,70,-136,"#f3d9e6","#f6d9bd",1),286,1256,1.56)
    # her maids
    b+=fig(806,1262,"#5d6fb0","#2b3570","veil",1.3,-1,None,((20,-198),(26,-108)),fem=True,hc="#e6e0ee",motif=WH,step=14,tilt=10)
    b+=fig(620,1262,TE,"#8fbf9f","veil",1.24,-1,None,((54,-98),(40,-82)),True,True,hc=WH,motif=WH,step=14,tilt=10)
    return b+sy_posy(538,1204,.62,-10)+candle(470,1272,1.1)

def rf_sign(q,s=1):
    """stars joined to a figure of the sky"""
    return P("M"+"L".join(f"{a} {b}" for a,b in q),"none","#f0d078",1.5,.75)+"".join(flower(a,b,8*s,"#f6dc8b","#fff",6) for a,b in q)
def rf_star(x,y,r):
    """a slender star with eight points in a soft glow"""
    q=[(x+math.sin(k*math.pi/8)*r*z,y-math.cos(k*math.pi/8)*r*z) for k in range(16) for z in [(1.7,.2,.85,.2)[k%4]]]
    return "".join(C(x,y,r*k,"#f6e2a4",x_='opacity=".1"') for k in(1.8,1.35,.95,.6))+P("M"+"L".join(f"{f(a)} {f(b)}" for a,b in q)+"Z","#fbeeb0","#d9a93a",1.2)
def rf_comet(x,y,r):
    return G("".join(P(rib([(0,0),(90,k*.4),(190,k)],[7,5,0],12),c,"none",0,.85) for k,c in((-34,"#f08a2c"),(30,"#f08a2c"),(-12,"#f9d35c"),(10,"#fbeeb0")))+flower(0,0,20,"#f9d35c","#d8402a",8),f"translate({x} {y}) rotate({r})")
def rf_astrolabe(x,y,s=1,sy=1):
    o=C(0,0,40,GOLD,INK,2)+C(0,0,30,"#1f3a8a",INK,1.2)+C(5,5,16,"none",GOLD,2.4)+"".join(P(f"M{math.cos(a)*32:.1f} {math.sin(a)*32:.1f}L{math.cos(a)*38:.1f} {math.sin(a)*38:.1f}","none","#7d5312",1.5) for a in[k*.3927 for k in range(16)])
    return G(o+P("M-28 -16L28 16","none","#f6dc8b",4)+C(0,0,4,RD,INK,1)+P("M-9 -39L0 -52L9 -39Z",GOLD,INK,1.4)+C(0,-58,7,"none",INK,2.4),f"translate({x} {y}) scale({s} {s*sy})")
def rf_camp(L,cs):
    return "".join(hm_tent(x,y,s,*cs[i%len(cs)]) for i,(x,y,s) in enumerate(L))
@scene("rostam-farrokhzad","#5a2a52")
def _():
    b=nightsky(620)
    b+="".join(rf_star(x,y,r) for x,y,r in((226,168,26),(500,180,38),(826,166,26)))
    b+=rf_comet(604,316,-24)+rf_sign([(300,196),(336,240),(392,230),(414,284),(356,310),(336,240)])+rf_sign([(604,150),(650,176),(694,146),(736,188)])
    # the two camps, a stream between them
    b+=peek((140,240,312),346,.54,1,("helmet",),1)+peek((700,768,866),340,.54,4,("turban",),-1)
    b+=banner(180,430,190,RD,1,56)+banner(824,430,190,"#fbf0dc",-1,56)
    b+=P(cr([(40,440),(230,420),(480,470),(730,424),(980,440),(990,1420),(10,1420)],True),lg("#929fd0","#7f9fb8","#86ae9a"),INK,1.6)+crest([(50,440),(220,414),(370,440),(500,470),(630,440),(790,412),(960,440)],72,2,NCORAL)
    b+=grass(100,560,920,1300,"#4f6f74","#3f5f64",44,16,lambda x,y:380<x<720 and y<900)
    b+=brook([(520,520),(470,610),(540,700),(480,790),(420,850),(250,880),(60,872)],15)
    b+=rf_camp([(166,616,.34),(290,610,.36),(396,640,.3),(180,742,.42),(332,742,.42)],((RD,YE),(BL,OR),(GR,YE)))
    b+=rf_camp([(610,616,.34),(728,606,.34),(840,622,.32),(790,722,.38)],(("#8a5a3c",WH),("#5a4636","#e6d2a8"),("#6f7f55",WH)))
    # the messenger's horse and groom
    b+=at(steed("#c76a3a",GR,"#5a2a1a"),778,852,.52,-1)+fig(566,972,BL,None,"cap",.92,1,None,((58,-172),(-30,-96)),hc=OR,sash=RD)
    # Rostam writes on his carpet
    b+=fig(162,1010,GR,None,"helmet",.98,1,"#241914",((34,-130),(-30,-96)),sash=RD)+spear(196,1010,230,0)
    b+=flower_rug(1010,250,"#1a3277","#5a2a52",112,580)
    b+=bk_cushion(196,1130,110,96,OR,-8)
    x,y,s=330,1212,1.62
    b+=fig(x,y,"#c9a24a",RD,"helmet",s,1,"#4a3626",((80,-116),(58,-62)),True,motif="#7c1f2c",tilt=8,collar=True)
    b+=scroll(466,1112,1.15,10)+at(arm2(24,-116,74,-82,RD,"#f6d9bd",1),x,y,s)+P("M452 1088L486 1022","none",INK,6)+P("M452 1088L486 1022","none","#c98f28",3.4)
    b+=candle(610,1130,1.25)+rf_astrolabe(560,1222,1.0,.8)+box(462,1240,74,30)
    # the messenger waits
    return b+fig(790,1262,WH,"#5b6b3a","turban",1.38,-1,"#241914",((36,-130),(26,-110)),tilt=9)

def yz_straw(pts,n,l=46,c=("#e6bf5a","#d9a93a","#f3d98a","#c98f28")):
    """a heap of straw inside an outline"""
    d=cr(pts,True);X=[a for a,_ in pts];Y=[b for _,b in pts];o=""
    for _ in range(n):
        a=R.uniform(-.7,.7)+math.pi*(R.random()<.5);x,y=R.uniform(min(X),max(X)),R.uniform(min(Y),max(Y));k=R.uniform(.5,1)*l
        o+=P(f"M{f(x)} {f(y)}q{f(math.cos(a)*k*.5)} {f(math.sin(a)*k*.5-7)} {f(math.cos(a)*k)} {f(math.sin(a)*k)}","none",R.choice(c),2.6)
    return P(d,"#c98f3a",INK,1.6)+clip(d,o)+P(d,"none",INK,1.6)
def yz_truss(x,y,s,r):
    """a bundle of green grass tied with a rope"""
    o="".join(P(rib([(a*.5,60),(a*.36,0),(a*1.1,-70-abs(a)*-.3)],[4,5,0],10),("#6f9a4a","#8fb05a","#4f8a4a","#b9c06a")[k%4],"#24502f",.9)+P(rib([(a*.36,0),(a*.9,74)],[5,0],8),("#8fb05a","#6f9a4a")[k%2],"#24502f",.9) for k,a in enumerate(range(-60,61,8)))
    return at(o+kr_rope([(-26,-4),(0,4),(26,-4)],7),x,y,s,1,r)
def yz_wheel(x,y,r):
    o=""
    for k in range(12):
        a=k*math.pi/6;o+=G(rect(-13,-r-12,26,24,"#c98f5a",INK,1.5)+P(f"M0 0V{-r}","none",INK,9)+P(f"M0 0V{-r}","none","#a8743f",5.4),f"translate({x} {y}) rotate({math.degrees(a):.0f})")
    for q in(r,r*.62):o+=C(x,y,q,"none",INK,13)+C(x,y,q,"none","#b9803f",8.6)
    return o+C(x,y,17,GOLD,INK,2)+C(x,y,6,"#5a3620",INK,1)
def yz_sack(x,y,s,c="#e6d2a8"):return at(P(cr([(-34,0),(-40,-40),(-22,-72),(-10,-80),(-18,-96),(0,-90),(18,-98),(10,-80),(24,-70),(40,-38),(34,0)],True),c,INK,1.7)+P("M-13 -80Q0 -74 13 -80","none","#7a4a2a",4)+P("M-22 -60Q-30 -36 -24 -8M0 -66Q4 -34 -2 -8M20 -58Q28 -34 22 -10","none","#a8895a",1.6),x,y,s)
@scene("yazdegerd","#1c2350")
def _():
    b=rect(0,60,W0,400,lg("#22306e","#b0789a","#f6cf8f"))+"".join(C(R.uniform(100,900),R.uniform(100,230),1.5,"#f6dc8b") for _ in range(40))+cloud(330,176,.8,1,"#f7e6e6","#8a6fae")
    b+=sunny(700,330,46)
    # the riders who look for him
    for i,(x,h) in enumerate(((180,"helmet"),(330,"helmet"),(470,"cap"))):c=AR[i];b+=at(steed(c[2],c[3])+jz_ride(c[0],c[1],h,(None,"#241914","#4a3626")[i],((150,-206),(98,-150),(98,-150))[i],hc=GR),x,384,.46)
    b+=banner(262,420,250,RD,1,62)+banner(560,420,230,PU,1,58)
    b+=P("M50 440H950V900H50Z","#d9c6b0","none",0)+crest([(50,450),(170,424),(320,452),(480,428),(640,440),(800,392),(960,420)],82,3)+jz_plain(610,"#e6e3c0","#a9c49a",42,10)
    b+=chenar(842,800,330,4,-.04)
    # his horse, left behind with its golden saddle
    b+=at(steed("#fbf8f2","#c98f28","#b9b4cc"),200,744,.42)
    # the mill
    k="#d9b288";x0,x1=336,744;d=f"M{x0} 1216V640H{x1}V1216Z"
    b+=P(f"M{x0+20} 640C{x0+30} 470 {x1-30} 470 {x1-20} 640Z",lg("#e6c49a","#c0906a"),INK,2)+"".join(P(cr([(x0+20+j*6,640-j*22),(540,610-j*25),(x1-20-j*6,640-j*22)]),"none","#a07b50",1.3) for j in range(1,5))
    b+=P(d,k,INK,2.2)+clip(d,"".join(rect(x0+(r%2)*-22+c*44,640+r*24,44,24,(k,"#e0bd94","#cfa478")[(r*5+c*3)%3],"#a07b50",1) for r in range(25) for c in range(11)))+P(d,"none",INK,2.2)
    b+=rect(x0-14,632,x1-x0+28,20,"#8a5a3c",INK,1.8)+tiles(x0+8,658,x1-x0-16,34,TE,RD,"#f3e2c2",20)
    e=archp(390,1206,300,470);b+=P(archp(378,1206,324,486),"#8a5a3c",INK,2)+P(e,"#3b2a48",GOLD,3)
    b+=clip(e,"".join(C(416,1064,k,"#f0b45c",x_='opacity=".07"') for k in range(40,200,18))+P("M380 850H700","none",INK,17)+P("M380 850H700","none","#8a5a3c",12)+P("M640 850V1090","none",INK,15)+P("M640 850V1090","none","#a8743f",10)
        +yz_sack(476,1120,1.1)+yz_straw([(370,1230),(384,1130),(450,1092),(540,1076),(640,1088),(700,1120),(716,1230)],230))
    b+=P("M612 1206v-32q0 -17 58 -17t58 17v32q0 16 -58 16t-58 -16Z","#a3aab8",INK,2)+P("M612 1174q0 17 58 17t58 -17q0 -17 -58 -17t-58 17Z","#d3d8e2",INK,1.8)+P("M656 1174q0 5 14 5t14 -5q0 -5 -14 -5t-14 5Z","#33233f",INK,1.2)
    b+=fig(552,1186,PU,"#c98f28","crown",1.5,-1,"#4a3626",((52,-108),(-44,-66)),True,tilt=6,collar=True)+candle(414,1204,.95)
    # the miller with his load of grass
    b+=yz_truss(142,1010,1.15,-24)
    b+=fig(226,1236,"#a69a8d","#7d6a50","cap",1.34,1,"#8d8478",((26,-196),(-34,-150)),motif="#5a4a40",hc=DK,sash="#a8743f")
    b+=yz_wheel(806,1164,78)+brook([(980,1272),(760,1264),(520,1276),(280,1270),(30,1276)],17)
    return b

def kd_cup(x,y,s):
    """the golden cup that never grows empty, on its little table"""
    o=rect(-92,0,184,22,"#8a2433",GOLD,2.6)+vine(-86,11,86,11,8,"#f0d078",40,"#f0d078")+"".join(P(f"M{a} 22h16l4 38h-24Z","#7a3b22",INK,1.5) for a in(-84,68))
    o+=P("M-60 -128C-58 -80 -34 -52 -10 -42V-24C-14 -10 -34 -8 -38 0H38C34 -8 14 -10 10 -24V-42C34 -52 58 -80 60 -128Z",lg("#f6dc8b","#d9a93a","#b98222",x2=.4),INK,2)+vine(-46,-92,46,-92,12,"#8a2433",31,"#8a2433")+C(0,-33,9,RD,GOLD,2)
    o+=P("M-60 -128A60 14 0 1 0 60 -128A60 14 0 1 0 -60 -128Z","#8fb3d6",INK,1.8)+"".join(P(cr([(0,-128),(k*15,-176-(3-abs(k))*9),(k*28,-128)]),"none",c,w) for k in(-1.6,-.8,.8,1.6) for c,w in(("#4a78b8",6),("#eef5fb",3)))
    return at(o,x,y,s)
def kd_astrolabe(x,y,s=1):return G(C(0,0,32,GOLD,INK,1.8)+C(0,0,24,"#1f3a8a",INK,1.2)+"".join(P(f"M0 0L{f(math.cos(a)*23)} {f(math.sin(a)*23)}","none",GOLD,1.6) for a in(.4,1.6,2.7,3.9,5.2))+C(0,3,13,"none",GOLD,2)+C(0,-39,7,"none",INK,2.4)+P("M-22 10L22 -10","none","#f6dc8b",4),f"translate({x} {y}) scale({s})")
def kd_flask(x,y,s=1):return G(P(cr([(-6,-40),(-6,-18),(-22,6),(-14,26),(14,26),(22,6),(6,-18),(6,-40)],True),"#dfeaf3",INK,1.6)+P(cr([(-18,4),(-14,24),(14,24),(18,4),(0,8)],True),"#e8a33b",INK,.8)+rect(-9,-46,18,8,RD,INK,1),f"translate({x} {y}) scale({s})")
def kd_curtain(f_):return G(cloth(cr([(90,160),(292,160),(268,300),(206,404),(150,470),(156,610),(90,610)],True),RD,GOLD,24)+"".join(P(cr([(a,166),(a-18,290),(a*.55+46,440)]),"none","#7d1f14",2.4,.5) for a in(140,190,240))+P(rib([(94,452),(130,474),(166,446)],[10,10,7]),GOLD,INK,1.3)+C(166,452,8,GOLD,INK,1.2)+P("M160 460l-6 34h24l-6 -34Z",GOLD,INK,1.2),f"translate({0 if f_>0 else 1000} 0) scale({f_} 1)")
@scene("kayd","#2f5a3a")
def _():
    IN="#d9a87c"
    # the back wall: two windows to the garden and the arch of the throne
    b=tiles(90,90,820,560,OR,TE,"#f6e7cc",24)+rect(90,96,820,58,"#1f3a8a",GOLD,2.4)+vine(96,125,904,125,20,GOLD,74,"#e6c36a")
    b+=rect(288,176,424,474,"#1f3a8a",GOLD,3)+"".join(vine(500+q*190,214,500+q*60,214,18,GOLD,64,"#f0d078") for q in(-1,1))
    e=archp(322,650,356,430);b+=P(archp(310,650,380,446),GOLD,INK,2)+clip(e,rect(300,180,400,480,"#fbf6ea")+"".join(vine(344+k*52,640,344+k*52,250,17,"#6f98cc",74,"#8fb3e0",("#4a78b8","#b9cfe9","#7fa6d6")) for k in range(7)))+P(e,"none",RD,4)
    for x,q in((116,1),(764,-1)):
        d=archp(x,570,120,250);b+=P(archp(x-10,576,140,270),"#1f3a8a",GOLD,4)+clip(d,rect(x,280,130,300,lg("#2f5fb0","#a9cbe6"))+rect(x,500,130,80,"#a9cb95")+blossom(x+60,566,190,seed=x)+fig(x+(94 if q>0 else 26),612,(GR,PU)[q<0],None,"turban",.72,q,None,((30,-130),(-30,-96)),skin=IN,hc=YE))+P(d,"none",INK,1.6)+rect(x-14,540,148,34,RD,INK,1.5)+vine(x-8,557,x+128,557,10,GOLD,44,"#f0d078")
    b+=kd_curtain(1)+kd_curtain(-1)
    b+=rect(90,606,820,44,"#14504f",GOLD,2)+vine(96,628,904,628,15,GOLD,70,"#e6c36a")
    b+=sc_hex(90,650,820,660,"#cfe3dc","#6fa8a2",19)+flower_rug(850,440,"#5a2a52","#14504f",122,756)
    # the king's daughter
    b+=kq_throne(500,742,1.16)+fig(500,694,PR,YE,"diadem",1.26,-1,None,((56,-88),(-40,-74)),True,True,motif="#c4382f",sash=TE,step=18)
    b+=fig(340,790,TE,None,"veil",.98,1,None,((52,-140),(40,-120)),fem=True,hc=YE,motif=WH,step=18,skin=IN)+sc_tray(396,642,.74)
    b+=fig(664,790,OR,None,"veil",.98,-1,None,((58,-214),(30,-110)),fem=True,hc=GR,motif=WH,step=18,skin=IN)
    b+=P("M610 706L600 560","none",INK,7)+P("M610 706L600 560","none",GOLD,4)+"".join(G(P("M0 0C-14 -34 -10 -66 0 -84C10 -66 14 -34 0 0Z",(TE,GR)[k%2],INK,1.2)+C(0,-62,6,BL,GOLD,2.4),f"translate(600 566) rotate({k*24-48})") for k in range(5))
    # nine old sages
    q=((BL,"#dfe7ee"),(TE,WH),("#5b6b3a",PK),(WH,NV),(GR,YE),("#dfe7ee",PU),(PU,WH),("#c98f28",BL),(WH,TE))
    hs=((None,(-28,-96)),((40,-206),(-30,-96)),((44,-130),(30,-110)))
    for i,(x,y) in enumerate(((146,850),(222,836),(298,868),(140,986),(216,972),(294,1004),(150,1122),(230,1108),(306,1140))):
        d,e=q[i];h=hs[i%3];b+=fig(x,y,d,e,"cap",.98,1,("#fff","#e6e0d6","#d5cdc2")[i%3],(h[0] or (44,-118),h[1]),hc=(RD,NV,GR,PR)[i%4],hair="#f7f3ea",step=19,tilt=(0,-6,5)[i%3],sash=(RD,TE,OR)[i%3])
    # the philosopher and the young physician
    b+=fig(824,1040,"#c98f28",NV,"turban",1.2,-1,"#fff",((62,-168),(-34,-100)),hc=RD,skin="#c98f62",hair="#f7f3ea",sash=RD)+kd_astrolabe(738,808,1.05)
    b+=fig(790,1280,GR,WH,"turban",1.3,-1,None,((64,-160),(46,-112)),hc=GR,skin=IN,sash=RD)+kd_flask(692,1050,1.15)
    # King Kayd shows them
    b+=fig(544,1262,RD,"#f0c25a","crown",1.48,-1,"#3b2016",((84,-134),(-74,-206)),skin=IN,motif="#8a2433",step=20,collar=True,sash=TE)
    return b+kd_cup(246,1226,1.02)

def mz_whitediv(x,y,s=1):
    """the White Div from the waist up: a black face in a white mane, golden horns, both hands on the ridge before him (at y=0)"""
    sk="#ece7ee";dk="#8f7f9a";o=union([rib([(q*84,-196),(q*150,-150),(q*176,-70),(q*150,-6)],[46,38,30,22],24) for q in(-1,1)]+[cr([(-112,-214),(-46,-250),(46,-250),(112,-214),(118,-110),(96,60),(-96,60),(-118,-110)],True)],sk,1.8)
    r=random.Random(4)
    for k in range(84):
        a,b=r.uniform(-104,104),r.uniform(-216,40);o+=P(f"M{f(a)} {f(b)}q{f(a*.05)} 9 {f(a*.03-2)} 16","none",dk,1.5,.8)
    for q in(-1,1):
        o+="".join(P(f"M{f(q*(104+k*11))} {f(-184+k*17)}q{q*7} 5 {q*5} 15","none",dk,1.5,.8) for k in range(6))+P(rib([(q*156,-86),(q*196,-78)],[8,8],4),GOLD,INK,1.4)
        for k in range(4):X=q*(126+k*15);o+=P(rib([(q*150,-8),(X,2),(X+q*2,18)],[12,10,7],10),sk,INK,1.3)+P(f"M{f(X-5)} 16L{f(X+q)} 34L{f(X+6)} 15Z","#b9a9bd",INK,1)
    o+=P(cr([(-70,-150),(-36,-128),(-4,-148),(36,-128),(70,-150)]),"none",dk,2.4)
    for q in(-1,1):o+=G(P(rib([(30,-286),(78,-312),(84,-366),(50,-396)],[17,14,10,0],18),YE,INK,1.6)+"".join(P(f"M{44+k*12} {-306-k*8}l{12-k*3} {10+k*2}","none",INK,1.1) for k in range(3)),f"scale({q} 1)")
    for k in range(23):
        a=math.radians(-232+k*13);X,Y=math.cos(a)*56,-252+math.sin(a)*54;o+=P(rib([(X,Y),(X+math.cos(a)*30,Y+math.sin(a)*28+4),(X+math.cos(a+.5)*56,Y+math.sin(a+.5)*50+12)],[18,14,0],9),"#ffffff",INK,1.3)
    o+=P(cr([(-56,-270),(-34,-312),(34,-312),(56,-270),(44,-212),(0,-184),(-44,-212)],True),"#1d1826",INK,1.8)
    for q in(-1,1):o+=C(q*24,-262,14,"#f9d35c",INK,1.4)+C(q*24+4,-258,6,"#c4382f")+C(q*24+4,-258,2.6,"#111")+P(f"M{q*6} -276q{q*18} -18 {q*42} -8","none","#fff",6)
    return at(o+P(cr([(-13,-236),(0,-250),(13,-236),(0,-228)],True),"#3a3048",INK,1)+P("M-32 -216Q0 -202 32 -216Q22 -190 0 -190Q-22 -190 -32 -216Z","#7d1f14","#fff",1.4)+"".join(P(f"M{X} -212l4 13l5 -13Z","#fff",INK,.8) for X in(-22,-6,12)),x,y,s)
@scene("mazandaran","#2f5a3a")
def _():
    from gilded import rosebush
    b=rect(0,0,W0,620,lg("#2a52a8","#8fb3e6","#e7efe6"))+cloud(610,300,.7,-1)
    # the White Div in his cloud behind the mountains
    N=("#4a4668","#1d1a34");b+=cloud(196,330,1.15,1,*N)+cloud(420,250,1.05,-1,*N)+cloud(250,190,1,1,*N)+mz_whitediv(300,414,.72)+cloud(180,404,.8,1,*N)+cloud(440,398,.72,-1,*N)
    hill=[(60,450),(180,428),(300,446),(430,424),(560,396),(700,350),(830,320),(950,350)]
    b+=P(cr([(40,470),(200,450),(400,460),(560,420),(700,376),(840,350),(980,380),(990,1420),(10,1420)],True),lg("#e0e8bc","#c5dca6","#a3c48c"),INK,1.6)+crest(hill,80,2)+P(cr([(40,574),(180,560),(360,588),(560,560),(760,540),(980,566),(990,1420),(10,1420)],True),lg("#dbe6b6","#bcd6a0","#a3c48c"),INK,1.6)
    b+=grass(100,610,920,1300,"#7f9f68","#5f8a55",46,9)
    b+=cypress(150,800,250)+cypress(236,770,200)+blossom(862,800,330,seed=5,lean=-.05)+rosebush(364,800,170,3)+rosebush(756,812,150,8)
    # the king on his golden throne with the crystal feet
    b+=flower_rug(822,90,"#1a3277","#7c1f2c",330,480)+kq_throne(570,832,1.16)
    b+="".join(P(f"M{f(570+X*1.16-13)} 837h26l5 32h-36Z",lg("#ffffff","#bfe3ee","#7fb4cc"),INK,1.5)+P(f"M{f(570+X*1.16-13)} 837l6 14l-11 18M{f(570+X*1.16+13)} 837l-6 14l11 18M{f(570+X*1.16-7)} 851h14","none","#3f7f9a",1.3) for X in(-150,-76,0,76,150))
    b+=fig(570,782,"#b8322c",OR,"crown",1.34,-1,"#3b2016",((52,-130),(-52,-66)),True,collar=True,motif="#f6dc8b",tilt=5)
    # his men; a girl brings him wine
    b+=fig(168,960,TE,YE,"turban",1.12,1,"#241914",((40,-112),(-30,-98)),hc=RD)+fig(286,934,PU,"#33304a","cap",1.08,1,None,((26,-104),(-30,-96)),hc=BL,tilt=5)
    b+=fig(880,936,PK,WH,"veil",1.08,-1,None,((56,-120),(34,-104)),fem=True,hc="#c6b3dd",motif=RD,step=14)+at(P("M-13 -20H13Q12 -2 3 0V10H9V15H-9V10H-3V0Q-12 -2 -13 -20Z",GOLD,INK,1.4),818,806,.95)
    # a brook with irises, the singer and Zal
    b+=pz_river([(1010,1010),(860,1020),(700,1060),(540,1052),(380,1012),(220,1030),(80,1092),(-20,1100)],[44,48,52,54,52,54,60,64])+"".join(iris(x,y,.9,c) for x,y,c in((610,1112,"#3d62ad"),(130,1002,"#e58aa0"),(900,1078,"#d8432f"),(490,1004,"#f0b43c")))
    b+=flower_rug(1146,130,"#7c1f2c","#14504f",132,420)
    b+=fig(312,1240,GR,YE,"turban",1.52,1,None,((16,-59),(2,-59)),True,hc=RD,sash=RD,tilt=-8)+lute(340,1146,62,1.3)+at(arm2(-22,-114,16,-62,YE,"#e9c096",-1)+arm2(22,-116,76,-98,YE,"#e9c096",1),312,1240,1.52)
    b+=fig(764,1274,BL,"#c98f28","diadem",1.56,-1,"#fffdf6",((58,-200),(-40,-100)),hair="#f7f3ea",sash=RD,collar=True,tilt=-7)
    return b+fruit(480,1262,1.1)+ewer(566,1284,1.1,"#c98f28")+rosebush(886,1300,100,12)+rosebush(118,1306,90,14)

def mw_rock(x,y,s=1):
    """the king of Mazandaran as a rock: layers and knobs of stone, in which his crown, his eyes and his beard can still be made out"""
    r=random.Random(6);pt=[];n=44
    for i in range(n):
        t=i*2*math.pi/n;q=1+.05*math.sin(t*5+1)+.035*math.sin(t*9)+r.uniform(-.02,.02);pt.append((math.cos(t)*190*q*(1.04 if math.sin(t)>0 else .93),-150+math.sin(t)*(142 if math.sin(t)>0 else 172)*q))
    d=cr(pt,True);dk="#4b5468";o=P(d,lg("#e3dccf","#a9a9b4","#6f7688"),INK,2.4);i=""
    for k,(q,c) in enumerate(((.93,"#8d8f9e"),(.86,"#c9a08c"),(.78,"#8d8f9e"),(.69,"#7f8a78"),(.6,"#8d8f9e"))):i+=P(cr([(a*q+4*math.sin(j*.9+k),(b+150)*q-150+5*math.cos(j*.7+k)) for j,(a,b) in enumerate(pt)],True),"none",c,2.2,.75)
    for a,b,w,h,p in((-150,-70,96,70,1),(-120,-10,110,60,0),(146,-60,100,74,2),(120,-6,108,54,1),(-158,-170,70,80,2),(160,-180,66,86,0)):i+=lump(a,b,w,h,(("#e6dccb","#a99a9c","#6d5c68"),("#e3cdbf","#b98f80","#7c5346"),("#dadfd6","#97a69c","#566a62"))[p])
    o+=clip(d,i)+P(d,"none",INK,2.4)
    # the crown has become five teeth of stone, the brows are ledges, the beard is water-worn
    cl="";k_=0
    for a,h,w,l in((-84,74,46,-9),(84,72,46,9),(-44,98,44,-4),(46,94,44,5),(0,116,48,0)):
        k_+=1;q=[(a-w*.5,-206),(a-w*.46+l*.3,-206-h*.45),(a-w*.2+l,-206-h*.9),(a+w*.05+l,-206-h),(a+w*.26+l,-206-h*.84),(a+w*.48+l*.3,-206-h*.4),(a+w*.5,-206)];cl+=P(cr(q,True),lg("#ddd2b4","#aaa08e","#7d7a7c"),INK,1.8)+"".join(P(cr([(a+u*w,-210),(a+u*w*.8+l*.5,-206-h*.45),(a+u*w*.4+l,-206-h*.8)]),"none","#6d6870",1.4,.8) for u in(-.28,0,.26))
    o+=cl+P(cr([(-112,-196),(-70,-216),(0,-226),(70,-216),(112,-196),(104,-180),(60,-194),(0,-202),(-60,-194),(-104,-180)],True),lg("#d6cab0","#97908c"),INK,1.7)+"".join(C(a,b,6,"#8e6a62",INK,1) for a,b in((-62,-204),(0,-213),(62,-204)))
    i=P(cr([(-96,-190),(0,-206),(96,-190),(92,-130),(64,-70),(0,-30),(-64,-70),(-92,-130)],True),lg("#d2c9c0","#a9a6ae","#838896"),"none",0,.8)
    for q in(-1,1):
        i+=P(cr([(q*8,-158),(q*30,-182),(q*74,-174),(q*98,-150),(q*74,-160),(q*40,-164),(q*14,-146)],True),lg("#b7b0b0","#7a7f8e"),INK,1.5)+P(f"M{q*20} -142Q{q*42} -156 {q*66} -141Q{q*42} -128 {q*20} -142Z","#cfc6b6",INK,1.4)+C(q*40,-142,6.6,"#4d4650",INK,.8)+C(q*40+2,-144,1.8,"#efe8da")+P(f"M{q*18} -143Q{q*42} -162 {q*70} -142M{q*24} -130Q{q*44} -121 {q*64} -131","none",dk,2)+P(f"M{q*76} -128q{q*-8} 22 {q*-26} 32","none",dk,1.6,.8)
    i+=P(cr([(-8,-152),(-12,-128),(-21,-108),(-10,-100),(0,-103),(10,-100),(21,-108),(12,-128),(8,-152)],True),lg("#d8cfc4","#9a98a2"),INK,1.5)
    i+="".join(P(cr([(k*15,-86),(k*19+5*math.sin(k*2),-56),(k*17+4*math.cos(k),-26),(k*14,8)]),"none",("#5f6678","#e0d8cc")[j],(3,1.6)[j]) for k in range(-6,7) for j in(0,1) if not j or k%2)
    o+=clip(d,i+P(cr([(-58,-78),(-34,-96),(-10,-94),(0,-90),(10,-94),(34,-96),(58,-78),(28,-82),(0,-80),(-28,-82)],True),lg("#a7a3a8","#6a6f80"),INK,1.4)+P("M-14 -74Q0 -80 14 -74Q0 -68 -14 -74Z","#4f424c",INK,1))+P(d,"none",INK,2.4)
    for a,b in((-140,-34),(-126,-222),(136,-226),(128,-30)):o+=P(cr([(a-18,b),(a-10,b-9),(a+2,b-6),(a+12,b-11),(a+20,b),(a+8,b+5),(a-6,b+4)],True),"#7f9a5a","#4a6a3a",1.1)
    return at(o+P("M-120 -196l14 24l-8 20l12 22M128 -214l-12 26l10 18l-8 24","none",dk,1.8),x,y,s)
@scene("mazandaran-war","#7c1f2c")
def _():
    b=rect(0,0,W0,600,lg("#7fa9dc","#f3d3c4","#fbe9b8"))+cloud(300,170,.95)+cloud(560,250,.6,-1)
    hill=[(60,400),(200,350),(340,380),(480,340),(640,372),(800,330),(950,372)]
    b+=banner(196,360,190,PU,1,70)+banner(560,350,170,GR,1,66)+banner(860,340,120,BL,-1,60)
    b+=peek((150,262,430,520,612,742,812),300,.62,2,("helmet","helmet","turban"))
    b+=P(cr([(40,420),(200,374),(340,404),(480,364),(640,396),(800,354),(980,400),(990,1420),(10,1420)],True),lg("#efe2bd","#dcd3a0","#b9c890"),INK,1.6)+crest(hill,76,2)+P(cr([(40,540),(200,522),(380,548),(560,524),(760,540),(980,516),(990,1420),(10,1420)],True),lg("#ece0b4","#d3cf98","#b4c68a"),INK,1.6)
    b+=hm_tent(118,640,.46,BL,YE)+hm_tent(476,606,.36,GR,WH)+grass(100,660,920,1300,"#a39a62","#6f8f55",44,9)+cypress(884,660,230)
    # the king before all, in his tent
    b+=ij_tent(676,948,.98)+fig(676,914,"#b8322c",OR,"crown",.96,-1,"#3b2016",((62,-150),(-46,-66)),True,collar=True,motif="#f6dc8b",tilt=4)
    b+=flower_rug(952,70,"#1a3277","#7c1f2c",540,274)
    # Rostam with the rock
    b+=mw_rock(300,846,1.02)+at(rostam(0,0,1,1,(74,-272),(-74,-272)),300,1272,1.56)
    # Tus, Giv and old Gudarz wonder; Olad stands by his king's horse
    b+=fig(532,1118,TE,YE,"helmet",1.08,-1,"#241914",((40,-196),(-32,-100)))+fig(886,1108,PU,GR,"helmet",1.08,-1,"#5a3320",((34,-130),(24,-108)))
    b+=fig(808,1146,BL,RD,"helmet",1.12,-1,"#fffdf6",((48,-176),(-34,-100)),hair="#f7f3ea",tilt=-5)
    b+=fig(590,1278,"#7a559c","#f0c25a","cap",1.22,-1,"#241914",((52,-140),(20,-112)),hc=RD,tilt=-8)+fig(718,1284,GR,OR,"turban",1.24,-1,None,((34,-128),(-46,-206)),hc=BL,tilt=-6)
    return b

@scene("queens","#7a2a4a")
def _():
    b=rect(0,0,W0,420,lg("#2a52a8","#8fb3e6","#f6e7cc"))+cloud(620,150,.9)+cloud(850,210,.55,-1)
    b+=crest([(60,300),(200,262),(360,290),(520,250),(680,284),(840,250),(950,290)],64,2)+blossom(150,400,190,seed=4)+blossom(850,400,190,seed=9,lean=-.05)
    b+=sb_iwan(90,400,268,800)+sb_iwan(510,400,268,800)+rect(484,300,32,500,"#1f3a8a",GOLD,2.4)+vine(500,310,500,794,9,GOLD,46,"#f0d078")
    b+=sc_hex(80,800,850,530,"#d9ead9","#5f9f8f",24)+rect(80,792,850,14,"#1f3a8a",GOLD,2)
    # Purandokht has come down from her throne to a poor woman and her child
    b+=kq_throne(276,776,.98)
    b+=fig(136,900,TE,PK,"veil",1.0,1,None,((40,-116),(-30,-96)),fem=True,hc=RD,motif=WH,step=14)
    b+=flower_rug(1000,190,"#1a3277","#7c1f2c",104,392)
    b+=fig(228,1148,PR,"#f0c25a","crown",1.62,1,None,((84,-122),(-40,-104)),fem=True,motif=RD,step=14,collar=True,tilt=5)
    # Azarmdokht on her throne
    b+=sb_throne(716,786,236)+fig(716,744,GR,"#c4382f","crown",1.28,-1,None,((58,-134),(-46,-66)),fem=True,seated=True,motif="#f6dc8b",collar=True)
    b+=fig(878,884,YE,BL,"veil",1.0,-1,None,((44,-112),(-30,-98)),fem=True,hc=WH,motif=WH,step=14)
    b+=flower_rug(960,330,"#7c1f2c","#14504f",524,380)
    b+=fig(590,1046,WH,NV,"turban",1.14,1,"#fffdf6",((40,-150),(-32,-98)),hc=WH,hair="#f7f3ea")+fig(850,1060,OR,GR,"turban",1.14,-1,"#8d8478",((44,-124),(-34,-100)),hc=YE,hair="#8d8478")
    b+=fig(640,1262,BL,"#8a5a3c","turban",1.24,1,"#241914",((56,-70),(40,-106)),True,hc=GR)+kq_letter(716,1196,.8)+fig(836,1280,PU,TE,"turban",1.24,-1,"#fffdf6",((54,-128),(-46,-66)),True,hc=WH,hair="#f7f3ea")
    # the poor woman, the child and the purse of gold
    b+=fig(470,1262,"#8a7458","#a08a6a","veil",1.3,-1,None,((58,-128),(46,-104)),fem=True,hc="#b9a88a",motif="#97815f",sash="#6f5f4a",step=14,tilt=6).replace("#f6dc8b","#97815f").replace(GOLD,"#7d6a4a")
    b+=fig(546,1290,"#7f8a6a",None,"none",.74,-1,None,((44,-120),(-30,-92)),motif="#77835f",sash="#6f5f4a")+at(P(cr([(-20,-234),(-19,-250),(-6,-261),(8,-260),(21,-250),(23,-234),(14,-242),(2,-240),(-10,-243)],True),"#2f1f17",INK,1),546,1290,.74,-1)
    # gold falls out of the queen's hand
    return b+"".join(C(402+7*math.sin(k*2.1)-k*1.5,988+k*12,7,GOLD,INK,1.1)+C(402+7*math.sin(k*2.1)-k*1.5,988+k*12,3.4,"none","#8a6414",1) for k in range(9))

def chosen(x,y,robe,looks,**k):
    """a person as fig() draws it, with looks chosen for the story: hair, brows, beard, face"""
    import gilded as g
    fem=k.get("fem");name="look" if fem else "manlook";old=getattr(g,name);q={**old(),**looks};setattr(g,name,lambda:q)
    try:return g.fig(x,y,robe,**k)
    finally:setattr(g,name,old)
def qs_hair(x,y,s,f_,c="#2a1a14"):
    """a young man's own hair, down to the collar, held by a plain band"""
    import gilded as g
    o=g.locks([([(-8,-250),(-19,-240),(-19,-222),(-23,-208),(-19,-198)],[5,6.4,5.4,4,.4]),([(-6,-248),(-16,-232),(-15,-216),(-18,-204)],[5,4.6,3.6,.4]),([(12,-250),(20,-240),(20.4,-230),(21.6,-222)],[3.4,3.4,2.4,.3])],c)
    q=[(-18,-226),(-23,-240),(-18,-257),(-2,-265),(14,-262),(24,-248),(23,-232),(18,-243),(8,-250),(-4,-249),(-13,-241)]
    o+=P(cr(q,True),c,mix(c,"#120a08",.6),1)+"".join(P(cr(e),"none",mix(c,"#a5785a",.55),.7,.8) for e in([(4,-262),(-10,-256),(-19,-240)],[(4,-258),(-8,-252),(-15,-243)],[(6,-262),(16,-256),(22,-242)]))
    return at(o+P(rib([(-21,-243),(-6,-255),(10,-256),(23,-244)],[2,2.4,2.4,2],14),"#b5563a",INK,.8),x,y,s,f_)
def qs_ring(x,y,s=1):
    """the ring with its dark red stone, and a little light about it"""
    return G("".join(C(0,0,r,"#fff3c4",x_='opacity=".16"') for r in(40,30,21))+C(0,5,11,"none",INK,6.4)+C(0,5,11,"none",GOLD,4)+P("M-8 -8L-5 -15H5L8 -8L0 0Z","#c4382f",INK,1.2)+P("M-4 -13H2","none","#fff",1.3)+"".join(P(f"M{f(math.cos(a)*21)} {f(math.sin(a)*21-5)}L{f(math.cos(a)*31)} {f(math.sin(a)*31-5)}","none","#c98f28",1.8) for a in(-2.5,-2,-1.57,-1.1,-.6)),f"translate({x} {y}) scale({s})")
@scene("qobad","#1f4a7a")
def _():
    b=rect(0,0,W0,620,lg("#6f9ad6","#c5d6ea","#f6e2c4"))+cloud(300,176,.95)+cloud(560,262,.5,-1)
    b+=crest([(40,430),(170,384),(330,420),(480,372),(640,400),(800,340),(960,372)],84,3)
    # the plain and the village
    b+=clip("M0 488H1000V1400H0Z",jz_plain(500,"#e6ebc4","#b3cd97",42,11,lambda x,y:940<y<1100 or x<430 and y<800 or 240<x<760 and y>1000))
    b+=cypress(424,716,250)+mk_house(110,760,286,250)+mk_wall(394,760,200,64)+at(hen("#fbf6ea"),346,830,.8)+at(hen("#a8562a"),408,866,.76,-1)
    # Zarmehr with the horses under the tree
    b+=blossom(812,846,640,seed=12,lean=.02)
    b+=at(steed("#8a4f2c","#5f7f55","#2a1a14"),802,734,.78,-1)+at(steed("#dcd7cf","#7a5a80","#8d8794"),746,774,.82,-1)
    b+=chosen(498,940,"#5b6b3a",{"brow":0,"beard":0,"face":2,"dark":"#3a2416"},coat="#8a7a5a",s=1.12,f=1,hat="turban",beard="#241914",hands=((64,-168),(-30,-96)),hc="#8a5a3c",sash="#a8743f",motif="#c9b98a")
    # the stream
    b+=pz_river([(1010,1000),(850,1010),(660,1000),(470,1012),(300,980),(130,960),(-20,968)],[40,44,46,46,46,44,42])
    # her father
    b+=chosen(196,1000,"#c9a56a",{"brow":1,"beard":1,"nose":1},coat="#7a5a3c",s=1.2,f=1,hat="cap",beard="#d5cdc2",hair="#f0ebe0",hands=((40,-126),(26,-112)),hc="#5b6b3a",sash="#b5563a",motif="#a07a48")
    # Qobad gives the ring
    b+=chosen(364,1268,"#9a8a6c",{"brow":0,"beard":4,"face":2,"nose":0,"eye":0,"lip":0,"skin":"#f3d0ae","dark":"#2a1a14"},coat="#5d6f8c",s=1.5,f=1,hat="none",beard="#2a1a14",hair="#2a1a14",hands=((92,-140),(-34,-96)),sash="#8a5a3c",motif="#8ea0b8",tilt=0)+qs_hair(364,1268,1.5,1)
    b+=chosen(664,1272,"#c8603f",{"style":2,"dress":1,"cut":3,"hair":"#17110f","sway":-13,"scarf":2,"face":2,"tilt":6,"brow_gem":3,"neck":"#e2b84a","turn":1,"skin":"#f3d0ae","iris":"#3a2416","gaze":0},coat="#f0c98a",hat="veil",s=1.46,f=-1,hands=((90,-134),(-34,-92)),fem=True,hc="#d8513f",motif="#f0d9a8",sash="#5f8a7a")
    b+=qs_ring(522,1044,1.2)
    return b+iris(150,1286,1.1,"#d8432f")+iris(872,1290,1.1,"#3d62ad")+iris(520,1296,.8,"#f0b43c")+__import__("gilded").rosebush(846,1236,120,5)

def kc_seat(x,y,w):
    """a long low throne of red lacquer with gold, wide enough for five"""
    o=P(f"M{x} {y-200}Q{x+w/2} {y-262} {x+w} {y-200}V{y}H{x}Z","#7c1f2c",INK,2)+P(f"M{x+12} {y-190}Q{x+w/2} {y-248} {x+w-12} {y-190}V{y}H{x+12}Z","none",GOLD,3)
    o+="".join(G(rect(-w*.082,-150,w*.164,150,"#1f3a5a",GOLD,2.4)+vine(0,-6,0,-146,13,GOLD,50,"#7fb0a0"),f"translate({f(x+w*(k+.5)/5)} {y-22})") for k in range(5))
    for X in(x,x+w):o+=rect(X-11,y-236,22,250,"#a8322a",INK,1.8)+"".join(rect(X-13,y-k,26,9,GOLD,INK,1.1) for k in(226,120,16))+C(X,y-250,14,GOLD,INK,1.6)
    o+=rect(x-18,y-14,w+36,44,"#a8322a",INK,2)+vine(x-10,y+8,x+w+10,y+8,13,"#f0d078",52,"#f0d078")+rect(x-18,y-14,w+36,7,GOLD,INK,1)
    n=6
    return o+"".join(P(f"M{f(x-10+k*(w+20)/n-12)} {y+30}h24q8 12 -2 24h-20q-10 -12 -2 -24Z",GOLD,INK,1.4) for k in range(n+1))
def kc_vase(x,y,s=1):
    """a white jar with blue flowers, and a branch of plum blossom in it"""
    return blossom(x,y-92*s,150*s,seed=4,lean=.06)+G(P(cr([(-14,-104),(-12,-90),(-34,-66),(-36,-34),(-20,0),(20,0),(36,-34),(34,-66),(12,-90),(14,-104)],True),"#fbf8f0",INK,1.7)+vine(-26,-46,26,-46,12,"#3f68a8",26,"#6f98cc",("#2b4fa0","#6f98cc","#2b4fa0"))+P("M-13 -92H13M-21 -5H21","none","#2b4fa0",2.4),f"translate({x} {y}) scale({s})")
def kc_lantern(x,y,s=1):return G(P("M0 -80V-34","none",INK,2)+P(cr([(-26,-24),(-34,0),(-26,24),(26,24),(34,0),(26,-24)],True),"#d8513f",INK,1.6)+"".join(P(f"M{k*.75} -25Q{k*1.4} 0 {k*.75} 25","none","#f0c25a",1.4) for k in(-24,-9,9,24))+rect(-20,-34,40,10,GOLD,INK,1.2)+rect(-20,24,40,9,GOLD,INK,1.2)+"".join(P(f"M{k} 33v22","none","#c4382f",2) for k in(-9,-3,3,9)),f"translate({x} {y}) scale({s})")
@scene("khaqan-daughter","#7c1f2c")
def _():
    # the women's rooms: a wall of tiles, a round window to the garden and two doors with curtains
    b=tiles(90,90,820,620,TE,"#c9824a","#f3e6cc",24)
    w=C2(560,372,196);b+=C(560,372,214,"#a8322a",INK,2)+C(560,372,204,"none",GOLD,4)
    b+=clip(w,rect(340,140,440,430,lg("#5f8fd0","#cfe0ea"))+cloud(600,226,.62)+crest([(340,400),(450,360),(560,392),(680,346),(790,380)],58,2)+P("M330 436Q560 408 790 436V580H330Z","#b3d09a",INK,1)+pz_river([(800,520),(640,500),(480,522),(330,510)],[20,22,24,24])+blossom(470,520,230,seed=8,lean=.04)+cypress(672,486,170)+cypress(716,492,130))+P(w,"none",INK,1.6)
    for x,q in((90,1),(910,-1)):b+=G(cloth(cr([(-8,110),(148,110),(130,300),(96,420),(58,500),(66,690),(-8,690)],True),"#a8396b",GOLD,24)+"".join(P(cr([(a,156),(a-10,300),(a*.55+20,470)]),"none","#5a1838",2.2,.45) for a in(40,78,116))+P(rib([(0,486),(34,506),(68,484)],[9,9,6]),GOLD,INK,1.3)+C(66,488,8,GOLD,INK,1.2),f"translate({x} 0) scale({q} 1)")
    b+=rect(90,96,820,54,"#7c1f2c",GOLD,2.4)+vine(96,123,904,123,18,GOLD,70,"#e6c36a")+kc_lantern(300,236,1)
    b+=sc_hex(90,700,820,610,"#e4e2cc","#9ab08f",22)+rect(90,692,820,14,"#1f3a8a",GOLD,2)
    b+=kc_seat(146,806,708)
    # five girls: four in splendour, and the Khatun's daughter
    crowned=dict(hat="diadem",fem=True,seated=True,s=1.02)
    G4=((214,RD,YE,((40,-96),(-34,-88)),1,dict(style=0,face=3,scarf=2,dress=0,tilt=5,cut=0,brow_gem=0,neck="#fffaf0",hair="#33211a")),(354,TE,PK,((26,-110),(-34,-84)),1,dict(style=4,face=1,scarf=2,tilt=-5,cut=2,brow_gem=1,neck="#d8513f",hair="#241914")),
        (646,BL,OR,((30,-150),(-34,-84)),-1,dict(style=3,face=6,scarf=2,tilt=4,cut=1,brow_gem=2,neck="#8fd0d6",hair="#4a2c1c")),(786,PU,"#f0c25a",((38,-92),(-34,-88)),-1,dict(style=5,face=4,scarf=2,tilt=-3,cut=3,brow_gem=0,neck="#fffaf0",hair="#241914")))
    for x,r,c,h,q,l in G4:b+=chosen(x,784,r,l,coat=c,f=q,hands=h,collar=True,motif="#f0d078",**crowned)
    sk="#f8e0c8"
    b+=chosen(500,784,"#c9bb9e",dict(style=0,dress=2,cut=1,face=5,scarf=2,hair="#120d12",brow_gem=5,neck="#e2c4a6",tilt=8,lip=("#cc6a62",.9,1),skin=sk,sash="#a08f72"),coat="#a99a7f",hat="veil",fem=True,seated=True,s=1.08,f=-1,hands=((40,-80),(22,-74)),hc="#120d12",motif="#b8a988")
    b+="".join(G(P("M-9 -8L8 -9L10 7L-8 9Z",c,INK,1)+P("M-9 -8l3 3M-1 -9l1 4M8 -9l-3 3M10 7l-4 -2M-8 9l2 -4","none","#5a4632",1),f"translate({x} {y}) rotate({t}) scale(1.5)") for x,y,t,c in((452,764,12,"#8f9a86"),(548,772,-9,"#b58f6a")))
    # treasure at the feet of the four
    b+="".join(at(box(0,0,92,44,c)+sc_gems([(-38,-74),(0,-84),(38,-74)],8,7,.9),x,y,.94) for x,y,c in((214,884,"#1f3a8a"),(344,890,"#7a3b22"),(658,890,"#14504f"),(790,884,"#7c1f2c")))
    b+=flower_rug(916,340,"#1f3a5a","#7c1f2c",128,744)
    # the Khatun, and a servant of the Khaqan with the key
    b+=chosen(748,1236,"#8a2433",dict(style=4,face=6,scarf=1,cut=1,hair="#241914",tilt=-4,brow_gem=0,neck="#fffaf0",sway=-13),coat="#e0a83a",hat="crown",fem=True,s=1.4,f=-1,hands=((70,-160),(34,-128)),collar=True,motif="#f0d078")
    b+=chosen(528,1176,GR,dict(brow=1,beard=5,nose=3),coat="#5d6fb0",hat="cap",s=1.1,f=-1,beard="#241914",hands=((44,-116),(30,-104)),hc=RD,sash=OR)
    b+=G(C(0,-22,11,"none",INK,7)+C(0,-22,11,"none",GOLD,4)+P("M0 -11V26M0 24h11M0 15h9","none",INK,7)+P("M0 -11V26M0 24h11M0 15h9","none",GOLD,4),"translate(474 1056) rotate(-14)")
    # Mehran Setad has made his choice
    b+=chosen(268,1268,"#2f5a6a",dict(brow=1,beard=2,nose=1,face=5),coat="#dfe3da",hat="turban",s=1.52,f=1,beard="#fbf8f0",hair="#f7f3ea",hands=((98,-218),(-36,-104)),hc=TE,sash="#8a5a3c",motif="#b9c4b4",tilt=-8)
    return b+kc_vase(850,1290,.82)+candle(588,1284,1.1)

def hz_bread(x,y,s=1):return G(C2D(0,0,34,13,"#e2b56c")+C2D(0,-7,31,12,"#eec684")+"".join(P(f"M{a} {b}q4 -3 8 0","none","#a8662c",1.4) for a,b in((-20,-8),(-8,-12),(4,-6),(14,-10),(-4,-3)))+P("M-31 -7Q0 9 31 -7","none","#b9783a",1.2),f"translate({x} {y}) scale({s})")
def C2D(x,y,a,b,c):return P(f"M{x-a} {y}A{a} {b} 0 1 0 {x+a} {y}A{a} {b} 0 1 0 {x-a} {y}Z",c,INK,1.5)
def hz_bowl(x,y,s=1):return G("".join(P(cr([(k,-22),(k+5,-34),(k-3,-46),(k+4,-60)]),"none","#fff",2.6,.55) for k in(-10,8))+P("M-32 -12H32Q26 14 10 18H-10Q-26 14 -32 -12Z","#3f7f8a",INK,1.7)+P("M-26 0Q0 8 26 0","none","#cfe3dc",2)+C2D(0,-12,32,8,"#b9622f")+"".join(C(a,b,3,c,INK,.7) for a,b,c in((-12,-12,"#e8b84a"),(3,-14,"#6f9a55"),(14,-10,"#e8b84a"))),f"translate({x} {y}) scale({s})")
def hz_lamp(x,y,l):
    """an oil lamp on a chain"""
    return fz_glow(x,y,330)+P(f"M{x} {y-l}V{y-30}","none",INK,3.4)+"".join(P(f"M{x} {y-34}L{x+k} {y-4}","none","#c98f28",2) for k in(-24,0,24))+P(f"M{x-30} {y-6}H{x+30}Q{x+24} {y+20} {x} {y+24}Q{x-24} {y+20} {x-30} {y-6}Z",GOLD,INK,1.6)+vine(x-22,y+5,x+22,y+5,5,"#8a5a14",22,"#8a5a14")+flame([(x+22,y-6),(x+26,y-18),(x+20,y-30),(x+24,y-44)],8)
def hz_wall(d,x,y,w,h):
    """the wall of the prison: large stones in warm greys, darker towards the corners"""
    cs=("#8a7a86","#94838a","#7f7280","#9c8b8e","#86798a");r=0;Y=y;o=rect(x,y,w,h,"#8a7a86")
    while Y<y+h:
        X=x-(r%2)*34
        while X<x+w:o+=P(f"M{X+2} {Y+2}h62q3 0 3 3v31q0 3 -3 3h-62q-3 0 -3 -3v-31q0 -3 3 -3Z",R.choice(cs),"#51424f",1.2)+P(f"M{X+6} {Y+7}h{R.uniform(20,48):.0f}","none","#c3b0ae",1.2,.6);X+=68
        Y+=40;r+=1
    return clip(d,o)
def hz_chest(x,y,s=1):
    """the plain black chest, open, and beside the clasp the broken seal"""
    o=P("M-78 -72L-66 -128Q0 -142 66 -128L78 -72Z","#3a3040",INK,2)+P("M-66 -78L-56 -120Q0 -130 56 -120L66 -78Z","#7c1f2c",INK,1.2)
    o+=rect(-80,-74,160,74,"#241d2a",INK,2)+rect(-72,-66,144,58,"none","#6f6478",1.6)+"".join(rect(a,-74,12,74,"#5d6472",INK,1.2)+"".join(C(a+6,b,2.4,"#c3cad6") for b in(-62,-38,-14)) for a in(-52,40))
    return at(o+P("M-24 -78H24L20 -98H-20Z",GOLD,INK,1.5)+rect(-26,-80,52,8,GOLD,INK,1.2)+rect(-11,-70,22,22,GOLD,INK,1.4)+C(0,-60,4,INK),x,y,s)
def hz_silk(q,w):
    """a strip of white silk with written lines, as it hangs from two hands"""
    p_=sample(q,24);N=normals(p_);o=P(rib(q,[w]*len(q),24),"#fffdf6",INK,1.8)
    for k in(-.5,0,.5):
        for i in range(2,22,3):o+=P(f"M{f(p_[i][0]+N[i][0]*w*k*.55)} {f(p_[i][1]+N[i][1]*w*k*.55)}L{f(p_[i+2][0]+N[i+2][0]*w*k*.55)} {f(p_[i+2][1]+N[i+2][1]*w*k*.55)}","none","#2a2348",2.2)
    return o
@scene("hormozd","#23495f")
def _():
    b=nightsky(620)+moon(166,176)+cloud(180,250,.7,1,"#cfd9ee","#5d7dc0")+cloud(800,330,.5,-1,"#cfd9ee","#5d7dc0")
    b+=crest([(40,440),(130,392),(230,420),(330,400)],84,3,NCORAL)+crest([(690,410),(790,372),(880,400),(970,360)],84,3,NCORAL)
    b+=kr_sheet([(20,540),(200,510),(500,530),(800,500),(980,520)],("#6f8f9f","#5f8f7a"),700)+grass(90,560,920,650,"#3f6a5a","#a9c9a0",38,3)
    b+=cypress(146,664,250)+blossom(196,668,200,seed=5)+cypress(872,664,270)+blossom(822,668,190,seed=9,lean=-.03)
    # the palace: the king has read what his father wrote
    b+=sb_iwan(238,524,176,664)+sc_hex(80,660,850,112,"#d9ead9","#5f9f8f",22)+rect(80,654,850,12,"#1f3a8a",GOLD,2)
    b+=sb_throne(500,690,250)
    b+=candle(338,726,1.1)
    x,y,s=500,652,1.12
    b+=fig(x,y,"#1f3f4a",PU,"crown",s,1,"#3b2016",((62,-128),(-40,-100)),True,collar=True,motif="#f0d078",sash=GOLD,tilt=7)
    q=[(452,592),(482,612),(530,606),(568,572),(586,604),(580,652)]
    b+=hz_silk(q,15)+at(P(cr([(-8,-5),(0,-8),(9,-4),(9,4),(0,7),(-8,4)],True),"#f6d9bd",INK,1.1),570,574)+at(P(cr([(-8,-5),(0,-8),(9,-4),(9,4),(0,7),(-8,4)],True),"#f6d9bd",INK,1.1),454,592)
    b+=hz_chest(700,752,.9)
    b+=fig(236,739,OR,TE,"turban",.98,1,"#241914",((54,-128),(26,-108)),hc=PU,tilt=6)+lb_key(292,609,.85,112)
    b+=nz_like(842,739,"#cdbf9f",.98,-1,"#4a3626",((52,-150),(-28,-92)),head=True)
    # the roof of the prison
    b+=rect(80,770,850,40,"#1f3a8a",GOLD,2.4)+vine(92,790,918,790,14,GOLD,64,"#e6c36a")
    b+=hz_wall("M80 812H940V1330H80Z",80,812,860,520)
    # the night outside, where the priest's horse and his cook wait
    d=archp(684,1330,240,440);g=nightsky_part()+crest([(640,1120),(730,1080),(820,1100),(960,1070)],56,2,NCORAL)+P(cr([(640,1170),(780,1156),(960,1170),(960,1400),(640,1400)],True),lg("#6f8f9f","#5f8f7a"),INK,1.4)+grass(680,1190,930,1330,"#3f6a5a","#a9c9a0",36,3)
    g+=blossom(888,1210,250,seed=12,lean=-.05)+at(steed("#f3ece0",GR,"#b9aca8"),806,1180,.5,-1)
    g+=fig(868,1284,YE,GR,"cap",.98,-1,"#241914",((56,-122),(34,-118)),hc=RD,sash=RD)+hz_bowl(812,1160,.85)
    b+=P(archp(672,1340,264,462),"#1f3a8a",GOLD,2.6)+clip(d,g)+P(d,"none",GOLD,4)
    # the cell
    e=archp(108,1330,540,500);i=hz_wall(e,100,820,560,520)+clip(e,rect(100,1216,560,120,"#7a5f4e")+"".join(P(f"M{100+k*47} 1216L{40+k*58} 1336","none","#5a4034",1.2) for k in range(13))+P("M100 1216H660","none",INK,2))
    # a spy listens at the barred window
    w=archp(330,1010,96,116);i+=at(P(archp(320,1016,116,136),"#6a5a66",INK,1.8)+clip(w,rect(320,880,120,140,"#16275c")+fig(388,1118,PU,None,"turban",.84,-1,"#1b1420",((34,-128),(-30,-96)),hc=NV,tilt=8))+"".join(P(f"M{X} 1012V{Y}","none",INK,6)+P(f"M{X} 1012V{Y}","none","#8793a3",3.4) for X,Y in((350,930),(378,898),(406,930)))+P("M330 962H426","none",INK,6)+P("M330 962H426","none","#8793a3",3.4)+P(w,"none",INK,2),-20,0,1)
    b+=P(archp(94,1340,568,522),"#5a4652",GOLD,2.6)+clip(e,i+hz_lamp(466,958,150))
    # a mat of straw, a cloth, bread and soup; the chain lies loose upon the ground
    b+=P("M136 1234H622L640 1312H116Z","#d9bd7a",INK,1.7)+"".join(P(f"M{136+k*27} 1236L{116+k*29} 1310","none","#a8843f",1.3) for k in range(1,18))+"".join(P(f"M{130-k*5} {1250+k*18}H{626+k*5}","none","#b9954f",1.2) for k in range(4))
    b+=P("M316 1246H444L462 1300H298Z","#f6eee0",INK,1.5)+P("M322 1251H438L453 1295H307Z","none",RD,1.8)
    b+=nz_like(222,1276,"#d3c6a6",1.42,1,"#f7f3ea",((70,-96),(38,-130)),True)
    b+=fig(544,1276,"#c98f28","#fbf6ea","turban",1.42,-1,"#f7f3ea",((78,-112),(56,-134)),True,hair="#f7f3ea",hc=WH,sash=RD,step=20,tilt=6)
    b+=ec_chain([(170,1282),(146,1288),(126,1272),(122,1244),(122,1226)],6,.6)+C(122,1218,12,"none",INK,7)+C(122,1218,12,"none","#8793a3",3.6)
    return b+hz_bowl(356,1272,.9)+hz_bread(412,1282,.8)
def nightsky_part():return rect(640,860,320,330,lg("#101f52","#2a52a8"))+"".join(flower(x,y,2.6,"#f0d078","#fff",5) for x,y in((716,980),(760,930),(800,960),(850,925),(886,985),(742,1030),(820,1030)))
def nz_like(x,y,robe,s,f_,beard,hands,seated=False,head=False):
    """a prisoner: undyed cloth without a pattern, no turban, bare feet"""
    o=fig(x,y,linen("#a8977a"),linen(robe),"none",s,f_,beard,hands,seated,hair=beard,motif="none",sash="#8f7f5f",step=20,tilt=5)
    from episodes import nz_hair
    if head:o+=nz_hair(x+f_*2,y+4,s*.98,f_,beard)
    return o.replace('fill="#7a3b22"','fill="#f6d9bd"',2).replace(GOLD,"#8a7656")

def jt_gild(c,ramp=("#6a4408","#a8761a","#d9a93a","#f0cb62","#fdeeb0"),ink="#5a3806"):
    """the same drawing, cast in gold: what was dark becomes deep gold, what was light shines"""
    import re
    def tone(m):
        v=m[2];v="".join(q*2 for q in v) if len(v)==3 else v;L=(.3*int(v[:2],16)+.59*int(v[2:4],16)+.11*int(v[4:],16))/255*(len(ramp)-1);i=min(len(ramp)-2,int(L));return f'{m[1]}="{mix(ramp[i],ramp[i+1],L-i)}"'
    c=re.sub(r' filter="url\(#pelt\)"',"",c)
    return re.sub(r'(fill|stop-color)="#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})"',tone,re.sub(r'stroke="#[0-9a-fA-F]{3,6}"',f'stroke="{ink}"',c))
def jt_gem(x,y,r,c,ring=True):
    """a stone in a golden setting"""
    return (C(x,y,r*1.4,"#f6dc8b","#6a4408",1.1) if ring else "")+C(x,y,r,lg(mix(c,"#ffffff",.45),c,mix(c,"#1b1020",.35)),"#4a2a10",.9)+C(x-r*.32,y-r*.36,r*.26,"#fff")
def jt_metal(d,w=1.8):return P(d,lg("#fbe9a4","#e6b844","#b9811f",x2=.35),"#5a3806",w)
def jt_buffalo(eye_="#d8283a"):
    """a buffalo of gold, facing right, its feet at y=0; in its hollow side lie pomegranates, apples and quinces with pearls for seeds"""
    K="#5a3806";dk="#c08a24";o=P(rib([(-150,-196),(-176,-160),(-172,-96),(-182,-60)],[6,5,4,3],20),"#d9a93a",K,1.3)+P(cr([(-182,-66),(-194,-40),(-184,-14),(-172,-40)],True),"#a8761a",K,1.2)
    hoof_=lambda x:P(f"M{x-15} -20H{x+15}L{x+20} 0H{x-19}Z","#8a5a14",K,1.4)+P(f"M{x} -18V0","none",K,1)
    leg=lambda q,c:P(rib(q,[30,19,14],20),c,K,1.5)
    for q in([(66,-96),(70,-56),(66,-12)],[(-84,-96),(-74,-56),(-84,-12)]):o+=leg(q,dk)+hoof_(q[-1][0])
    B=cr([(-156,-188),(-120,-222),(-50,-224),(20,-226),(84,-250),(128,-236),(146,-190),(130,-120),(84,-84),(0,-70),(-80,-76),(-134,-104),(-160,-146)],True)
    for q in([(104,-120),(112,-60),(104,-12)],[(-126,-126),(-138,-62),(-126,-12)]):o+=leg(q,"#e2b03e")+hoof_(q[-1][0])
    o+=jt_metal(B)+clip(B,P(cr([(-150,-120),(-80,-92),(10,-84),(96,-100),(140,-150)]),"none","#a8761a",16,.35)+P(cr([(-140,-196),(-60,-210),(30,-212),(96,-234)]),"none","#fff6cf",6,.7)+"".join(P(f"M{118-k*9} {-206+k*13}q-16 4 -26 -6","none","#a8761a",1.5) for k in range(7)))
    # the opening in its side
    X,Y=-32,-150;w=P(f"M{X-68} {Y}a68 52 0 1 0 136 0a68 52 0 1 0 -136 0Z","#f6dc8b",K,1.8);d=f"M{X-57} {Y}a57 42 0 1 0 114 0a57 42 0 1 0 -114 0Z"
    def pom(x,y,r):return C(x,y,r,lg("#e8604a","#b5232c"),"#4a1016",1.1)+P(f"M{x-4} {y-r+1}l-3 -8l5 4l2 -6l3 6l5 -4l-2 8Z","#d8483a","#4a1016",.9)+C(x-r*.35,y-r*.3,r*.2,"#ffd9c9")
    def quince(x,y,r):
        s=P(cr([(x-r,y+2),(x-r*.6,y-r*.8),(x,y-r*1.12),(x+r*.6,y-r*.8),(x+r,y+2),(x+r*.55,y+r*.86),(x-r*.55,y+r*.86)],True),lg("#ffe97a","#dfae22"),K,1.1)+P(cr([(x-r*.5,y),(x,y-r*.62),(x+r*.5,y),(x,y+r*.6)],True),"#7a4a12",K,.9)
        return s+"".join(C(x+a,y+b,3.1,"#fffdf6","#8a7a6a",.6) for a,b in((-4,0),(4,0),(0,-6),(0,6)))
    def apple(x,y,r):return C(x,y,r,lg("#cfe07a","#7fa53a"),"#2f4a1a",1.1)+P(f"M{x} {y-r+2}q1 -6 5 -8","none","#5a3620",1.6)+C(x-r*.35,y-r*.3,r*.2,"#fbffe0")
    i=rect(X-70,Y-60,140,120,"#4a2608")+"".join(g(X+a,Y+b,r) for g,a,b,r in((apple,-40,-2,13),(pom,-14,-8,14),(quince,14,-8,15),(apple,41,-2,13),(quince,-34,18,16),(pom,-4,20,15),(quince,27,20,16),(pom,50,14,11),(apple,-55,14,11)))
    o+=w+P(d,"#4a2608",K,1.2)+clip(d,i)+P(d,"none",K,1.6)+"".join(jt_gem(X+math.cos(a*.5236)*62.5,Y+math.sin(a*.5236)*47,3.4,(RD,GR)[a%2],False) for a in range(12))
    # a band about the shoulder, with the seal
    o+=P(rib([(66,-243),(70,-190),(56,-88)],[10,11,9],20),"#1f6f78",K,1.4)+"".join(jt_gem(a,b,4.2,c) for a,b,c in((67,-226,"#f6efe0"),(69,-200,RD),(68,-138,RD),(60,-108,"#f6efe0")))
    # head and neck, bowed to the manger
    nk=cr([(78,-240),(116,-262),(158,-240),(186,-214),(178,-176),(150,-160),(120,-150),(96,-170)],True);o+=jt_metal(nk)+"".join(P(f"M{104+k*13} {-246+k*5}q10 26 -2 {58-k*4}","none","#a8761a",1.4,.8) for k in range(4))
    horn=lambda q,c:P(rib(q,[12,11,8,0],24),c,K,1.5)+"".join(P(f"M{f(a-6)} {f(b-3)}l11 6","none",K,.9,.8) for a,b in sample(q,9)[1:7])
    o+=horn([(172,-250),(150,-292),(104,-300),(76,-276)],"#c9962c")
    hd=cr([(158,-240),(176,-258),(198,-252),(214,-222),(232,-176),(240,-154),(230,-138),(208,-138),(190,-156),(168,-186),(156,-212)],True)
    o+=P(cr([(160,-236),(128,-246),(120,-230),(136,-218),(160,-222)],True),"#d9a93a",K,1.3)+jt_metal(hd)+P(cr([(222,-164),(240,-156),(232,-138),(208,-138),(206,-152)],True),"#c08a24",K,1.1)+C(230,-150,2.6,K)+P("M210 -142Q222 -144 232 -141","none",K,1.2)
    o+=horn([(186,-254),(196,-296),(168,-326),(130,-322)],"#f0cb62")
    # worn with age: fine cracks upon brow and cheek
    o+="".join(P(q,"none","#7a5210",1,.85) for q in("M186 -244l4 9l-5 7l4 8","M196 -236l3 8l-3 6","M182 -186l7 8l1 9","M100 -224l8 10l-3 10l9 9","M-136 -186l10 8l-2 11l9 6"))
    return o+C(194,-212,10,"#f6dc8b",K,1.2)+C(194,-212,7,lg("#ff9a8a",eye_,"#8a0f1c"),K,.8)+C(191.6,-214.6,2,"#fff")
def jt_seal(x,y,s=1):
    """the seal of Jamshid: his name in a ring of stones"""
    return G(C(0,0,25,"#f6dc8b","#5a3806",1.6)+C(0,0,20,"#1f3a8a","#5a3806",1.1)+"".join(jt_gem(math.cos(k*.7854)*22.4,math.sin(k*.7854)*22.4,2,(RD,"#f6efe0")[k%2],False) for k in range(8))+'<text x="0" y="4.5" font-family="Panel" font-size="12.5" text-anchor="middle" direction="rtl" fill="#fbe9a4">جمشید</text>',f"translate({x} {y}) scale({s})")
def jt_onager(eye_="#7fd0ea"):
    """a wild ass of gold, striding to the right, feet at y=0"""
    K="#5a3806";a_="#e2b03e";b_="#b9811f";hf=lambda x,y:P(f"M{x-6} {y-9}h12l5 11h-20Z","#7a5210",K,1)
    o=P(rib([(-92,-122),(-116,-104),(-120,-72)],[5,4,3],14),a_,K,1.1)+P(cr([(-120,-78),(-132,-52),(-122,-30),(-112,-54)],True),"#8a5a14",K,1)
    for q in([(-70,-88),(-52,-52),(-62,-8)],[(56,-86),(84,-58),(82,-12)]):o+=P(rib(q,[17,7.6,5.6],18),b_,K,1.2)+hf(*q[-1])
    B=cr([(-98,-118),(-70,-134),(-14,-126),(42,-132),(74,-124),(80,-98),(58,-74),(6,-68),(-50,-72),(-88,-86)],True);nk=cr([(40,-130),(66,-160),(90,-190),(110,-182),(106,-150),(88,-110),(62,-96)],True);hd=cr([(88,-194),(108,-196),(128,-174),(148,-150),(144,-138),(128,-138),(104,-156),(90,-172)],True)
    o+=union([B,nk,hd]+[rib(q,[21,9,6],18) for q in([(-80,-92),(-98,-52),(-92,-8)],[(58,-90),(52,-50),(56,-8)])],"url(#%s)"%jt_grad(),1.4,K)+hf(-92,-6)+hf(56,-6)
    o+=P(cr([(-92,-118),(-40,-124),(20,-124),(56,-138),(88,-182)]),"none","#7a4a10",5)+"".join(P(f"M{f(a-5)} {f(b)}l-9 -9l12 3Z","#a8761a",K,.9) for a,b in sample([(56,-140),(74,-168),(92,-194)],7))
    o+=clip(B,P(cr([(-86,-82),(-20,-74),(50,-78)]),"none","#fff2c0",9,.8))+"".join(P(q,"#e2b03e",K,1.2) for q in("M92 -192Q78 -224 90 -236Q104 -218 104 -196Z","M102 -194Q100 -224 114 -232Q122 -214 112 -194Z"))
    return o+C(138,-146,2,K)+P("M130 -141Q138 -140 144 -141","none",K,1)+C(116,-170,6.4,"#f6dc8b",K,1)+C(116,-170,4.4,eye_,K,.8)+C(114.6,-171.6,1.4,"#fff")
def jt_grad():
    i=uid("g");defs.append(f'<linearGradient id="{i}" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#fbe9a4"/><stop offset=".5" stop-color="#e6b844"/><stop offset="1" stop-color="#b9811f"/></linearGradient>');return i
def jt_peacock(sweep=1):
    """a peacock of gold whose breast and eyes are jewels; it looks to the right, its train lies behind it"""
    K="#5a3806";o=""
    for k in range(9):
        a=math.radians(158+k*8.5);L=172-abs(k-3)*7;x,y=-14+math.cos(a)*L,-74-math.sin(a)*L*.62*sweep;q=[(-16,-72),((x-16)/2-6,(y-72)/2-14),(x,y)]
        o+=P(rib(q,[5,4,2.4],16),"#d9a93a",K,1)+"".join(P(f"M{f(u)} {f(v)}l-9 {(-7,7)[j]}","none","#a8761a",1.1) for u,v in sample(q,12)[3:11] for j in(0,1))+G(P("M-15 0Q-2 -13 13 0Q-2 13 -15 0Z","#f0cb62",K,1.1)+C(0,0,6.4,TE,K,.8)+C(1,0,3.2,"#1f3a8a"),f"translate({f(x)} {f(y)}) rotate({-math.degrees(a)+180:.0f})")
    o+="".join(P(f"M{x} -34L{x+4} -4M{x-6} 0L{x+4} -5L{x+15} 0","none",K,4.2)+P(f"M{x} -34L{x+4} -4M{x-6} 0L{x+4} -5L{x+15} 0","none","#e6b844",2.4) for x in(-6,12))
    B=cr([(-54,-78),(-26,-92),(10,-92),(26,-124),(28,-154),(40,-166),(54,-158),(52,-134),(50,-96),(36,-52),(6,-36),(-26,-46)],True);o+=jt_metal(B)+clip(B,"".join(P(f"M{-46+r*3+k*13} {-84+r*11}q6 9 13 0","none","#a8761a",1.3) for r in range(5) for k in range(6)))
    o+=P(cr([(-58,-76),(-30,-82),(4,-74),(-8,-56),(-34,-58)],True),"#c98f28",K,1.2)+"".join(P(f"M{-46+k*11} -74l-6 12","none",K,.9) for k in range(4))
    o+=P("M53 -158L68 -152L53 -148Z","#a8761a",K,1)+"".join(P(f"M42 -165l{a} {b}","none",K,1.2)+C(42+a,-165+b,3,c,K,.8) for a,b,c in((-8,-17,RD),(1,-21,"#f6efe0"),(10,-17,RD)))
    return o+"".join(jt_gem(a,b,r,c) for a,b,r,c in((34,-84,6.6,RD),(37,-108,4.6,"#2b6fc0"),(18,-68,4.6,"#2f9a6a"),(38,-62,4,"#f6efe0"),(39,-128,3.4,"#2f9a6a")))+C(46,-156,3.8,RD,K,.9)+C(45,-157.2,1.1,"#fff")
def jt_pheasant():
    """a pheasant of gold with a long straight tail"""
    K="#5a3806";o="".join(P(rib([(-20,-42),(-74,-40+k*7),(-138,-24+k*12)],[6,4.4,.6],14),("#d9a93a","#f0cb62","#c08a24")[k],K,1)+"".join(P(f"M{-58-j*16} {-42+k*7+j*(2+k)}l3 7","none",K,1) for j in range(4)) for k in(0,2,1))
    o+="".join(P(f"M{x} -20l3 16M{x-4} 0l7 -5l9 5","none",K,3.6)+P(f"M{x} -20l3 16M{x-4} 0l7 -5l9 5","none","#e6b844",2) for x in(-2,12))
    o+=jt_metal(cr([(-32,-46),(-8,-58),(16,-58),(28,-80),(40,-90),(52,-82),(48,-62),(38,-32),(14,-16),(-14,-22)],True))+P(cr([(-34,-44),(-4,-50),(12,-40),(-8,-28)],True),"#c98f28",K,1.1)+P("M51 -82l12 5l-12 4Z","#a8761a",K,1)
    return o+jt_gem(28,-40,5,RD)+jt_gem(14,-30,3.4,"#2b6fc0")+C(43,-80,4.4,RD,K,.8)+C(42,-81,1.2,"#fff")
def jt_manger(x,y,s=1):
    """the golden manger, heaped with rubies and green stones"""
    r=random.Random(5);o="";cs=("#d8283a","#2f9a6a","#d8283a","#4fb58a","#b5182c","#2f9a6a")
    heap=[(r.uniform(-1,1)*(92-row*17),-92-row*11+r.uniform(-3,3),r.uniform(6.6,9.4)) for row in range(5) for _ in range(15-row*2)]
    for i,(a,b,q) in enumerate(sorted(heap,key=lambda t:t[1])):
        c=cs[i%6];o+=C(a,b,q,lg(mix(c,"#ffffff",.5),c,mix(c,"#1b1020",.3)),"#3a1010",.9)+C(a-q*.3,b-q*.35,q*.24,"#fff") if i%3 else P(f"M{f(a-q)} {f(b)}l{f(q*.6)} {f(-q)}h{f(q*.8)}l{f(q*.6)} {f(q)}l{f(-q)} {f(q)}Z",lg(mix(c,"#ffffff",.55),c),"#3a1010",.9)+P(f"M{f(a-q)} {f(b)}h{f(q*2)}M{f(a-q*.4)} {f(b-q)}l{f(q*.4)} {f(q*2)}l{f(q*.4)} {f(-q*2)}","none","#fff",.7,.7)
    o+=jt_metal("M-118 -92H118L98 -32H-98Z",2)+P("M-106 -82H106L92 -41H-92Z","#7c1f2c","#5a3806",1.3)+vine(-92,-61,92,-61,13,GOLD,46,"#f0d078")+jt_metal("M-124 -98H124V-86H-124Z",1.6)+jt_metal("M-104 -34H104L112 -20H-112Z",1.6)+"".join(jt_metal(f"M{q*84-13} -20h26l7 20h-40Z",1.6) for q in(-1,1))
    return at(o+"".join(jt_gem(k*30,-92,3.6,(RD,"#2f9a6a")[k%2],False) for k in range(-3,4)),x,y,s)
def jt_spade(x,y,l=170,r=0):
    """a farmer's spade; its blade is below"""
    return G(P(f"M0 {-l}V0","none",INK,8.6)+P(f"M0 {-l}V0","none","#a8743f",6)+P(f"M-13 {-l}H13","none",INK,8)+P(f"M-13 {-l}H13","none","#a8743f",5.4)+P("M-17 -4H17L19 22Q14 44 0 52Q-14 44 -19 22Z",lg("#e6ebf0","#8f9bab"),INK,1.5)+P("M0 -2V38","none","#5f6b7c",1.4),f"translate({x} {y}) rotate({r})")
def jt_vault(L,R_,top,floor):
    """the hidden house: an arch of baked brick; gives its walls and the way inside"""
    m=(L+R_)/2;w=(R_-L)/2;arch=lambda k:f"M{L-k} {floor}V{top+190}C{L-k} {top+70-k*.6} {m-w*.42} {top+14-k} {m} {top-k*1.15}C{m+w*.42} {top+14-k} {R_+k} {top+70-k*.6} {R_+k} {top+190}V{floor}Z"
    o=P(arch(46),"#c98a62",INK,2.2);s=[];n=64
    pts=[(L,floor-(floor-top-190)*i/14) for i in range(14)]+sample([(L,top+190),(L+w*.13,top+92),(m-w*.45,top+34),(m,top),(m+w*.45,top+34),(R_-w*.13,top+92),(R_,top+190)],36)+[(R_,top+190+(floor-top-190)*i/14) for i in range(1,15)];N=normals(pts)
    out=[(-1 if (a-m)*c[0]+(b-(top+260))*c[1]<0 else 1) for (a,b),c in zip(pts,N)]
    for (a,b),c,e in zip(pts,N,out):o+=P(f"M{f(a+c[0]*e*1)} {f(b+c[1]*e*1)}L{f(a+c[0]*e*45)} {f(b+c[1]*e*45)}","none","#7a452c",1.3)
    for k in(15,30):o+=P(arch(k),"none","#8a5236",1.2)
    return o,arch(0)
@scene("jamshid-treasure","#17474d")
def _():
    from gilded import lump,ROCK,lion_parts,light,brook
    r=random.Random(12)
    # the field above: the king has come, the farmer shows him the hole in which his water vanished; men with spades are on their way
    b=rect(0,0,W0,460,lg("#2f62b0","#93b9e4","#f3e6cc"))+cloud(600,136,.72,-1)
    hill=[(60,300),(200,262),(360,290),(520,252),(680,282),(840,246),(950,270)]
    b+=peek((452,),216,.5,4,("turban",),1)+crest(hill,72,2)+P(cr([(20,372),(200,358),(420,376),(640,356),(860,372),(980,360),(990,640),(10,640)],True),lg("#d9e6b4","#aecb90"),INK,1.6)+grass(100,396,920,548,"#7f9f68","#5f8a55",38,3,lambda x,y:x<400 and y>420)
    b+=hm_tent(782,462,.5,RD,YE)+chenar(872,540,300,8,-.04)
    for x,y,c,h,f_,bd in((150,426,"#8a7a4a","#7a3b22",1,None),(236,416,"#6f7f8a","#5b6b3a",1,"#241914")):
        k=dict(hands=((24,-126),(-26,-96)),hc=h,motif=mix(c,"#2a1a10",.25),sash="#e0cfa8");o=(x,y,mix(c,"#fff3e0",.35),c,"cap",.56,f_,bd)
        b+=fig(*o,**k)+at(jt_spade(-62,-236,152,142),x,y,.56)+fig(*o,**k,part="arm")
    # earth, with stones in it, and the brick house
    edge=[(20,566),(150,556),(330,568),(520,558),(720,570),(880,558),(980,564)]
    b+=P(cr(edge+[(985,1420),(15,1420)],True),lg("#a5764c","#7d5234","#5f3c28"),INK,1.8)
    for y in range(600,1310,17):
        for x in range(96,950,34):
            X,Y=x+r.uniform(-14,14),y+r.uniform(-7,7)
            if r.random()<.3:b+=lump(X,Y,r.uniform(16,34),r.uniform(10,20),r.choice(ROCK))
            else:b+=P(f"M{f(X)} {f(Y)}q6 -5 13 -1t14 0","none",r.choice(("#5a3822","#c49a6a")),1.2,.7)
    b+="".join(P(f"M{x} {562+k%3}q{r.uniform(-8,8):.0f} 18 {r.uniform(-14,14):.0f} {r.uniform(26,44):.0f}","none","#5a3420",2) for k,x in enumerate(range(112,940,21)))
    b+=brook([(-20,452),(60,462),(150,470),(236,496),(300,520)],13)
    b+=P(cr([(268,524),(290,508),(326,506),(356,520),(350,538),(312,546),(278,540)],True),lg("#2a1a18","#120a12"),INK,1.6)+P(rib([(262,506),(296,512),(312,534)],[12,11,4],16),"#4f88a8","#1f3a5a",1)+"".join(P(cr([(270,503+k),(298,510+k),(311-k,530)]),"none","#eef5f4",1.2,.85) for k in(0,5,9))+"".join(lump(a,c,w,h,ROCK[q]) for a,c,w,h,q in((276,550,26,14,0),(306,556,30,16,3),(342,552,28,15,1),(364,536,22,14,2)))
    # Bahram on Shabdiz, his black horse, and the farmer
    b+=at(kr_ride("#b8322c",BL,"#2b2630",TE,"crown","#241914",(112,-150),(30,-112),mane="#0f0c14",motif="#f0d078",tilt=8),650,440,.52,-1)
    b+=at(jt_spade(0,0,196,4),462,502,.72)+fig(420,546,"#a8824e","#7d6238","cap",.86,1,"#5a3a22",((50,-150),(-62,-92)),hc="#8a4a2a",motif="#5f4828",sash="#e6d6b0",tilt=-8)
    wall,inside=jt_vault(160,880,628,1290)
    i=rect(90,560,860,760,lg("#241a38","#4a2a34","#7a4a2c"))
    # the brick wall within
    for row in range(29):
        for k in range(15):X=70+k*60+(row%2)*30;Y=636+row*17;i+=P(f"M{X} {Y}h58v15h-58Z",mix("#4a2c42","#8a5238",min(1,max(0,row/24+r.uniform(-.16,.16)))),"#2c1826",.8)
    i+=light(520,960,430,"#f0b050")+rect(90,1078,860,240,"#c9a878")+sc_hex(90,1078,860,240,"#dcc7a0","#a8855a",24)+rect(90,1072,860,10,"#8a5236",INK,1.3)
    # the door that the diggers found, daylight upon its steps, and the second man in it
    d=archp(466,826,108,170);i+=P(archp(452,830,136,196),"#c98a62",INK,1.8)+P(d,lg("#fff6d6","#dfe6c4"),GOLD,4)+light(520,770,190,"#ffe9a8")
    i+=clip(d,"".join(rect(466,826-(k+1)*15,108,15,mix("#a87a56","#f0dcae",k/6),"#7a4a2a",1) for k in range(7)))+fig(520,813,OR,GR,"cap",.56,1,"#8d8478",((28,-196),(-34,-186)),hc=BL,tilt=6)
    i+="".join(P(f"M{520-60-k*7} {828+k*17}H{520+60+k*7}v17H{520-60-k*7}Z",mix("#d9a878","#8a5a40",k/9),INK,1.2) for k in range(14))
    # pheasants on two ledges
    for x,f_ in((268,1),(772,-1)):i+=at(jt_pheasant(),x-f_*4,830,.84,f_)+P(f"M{x-100} 830H{x+74}L{x+60} 845H{x-86}Z" if f_>0 else f"M{x-74} 830H{x+100}L{x+86} 845H{x-60}Z","#c98a62",INK,1.6)
    i+=at(jt_buffalo(),304,1098,.84)+at(jt_buffalo(),736,1098,.84,-1)+jt_seal(361,953,.84)+jt_seal(679,953,.84)+jt_manger(520,1124,.84)
    # the lion, the wild ass, the peacock; the high priest lifts his lamp
    i+=at(jt_onager(),392,1222,.92)+at(jt_gild("".join(lion_parts())),716,1240,.9,-1)+jt_gem(612,1126,4.6,RD)+at(jt_peacock(),596,1282,1.0)
    i+=light(270,1000,150,"#ffe08a")+fig(214,1264,WH,NV,"turban",1.26,1,"#fffdf6",((44,-206),(-30,-104)),hc=WH,hair="#f7f3ea",sash=RD,tilt=-6)+bb_lamp(270,1002,.72)
    b+=wall+P(inside,"#241a38",INK,2)+clip(inside,i)+P(inside,"none",INK,2.4)+P(inside,"none",GOLD,1.2)
    return b

AN_LEAF="M0 11C-5 9 -13 7 -13 -1C-13 -9 -5 -10 0 -17C5 -10 13 -9 13 -1C13 7 5 9 0 11Z"
def an_mulberry(x,y,h,seed=4,lean=0,n=6,z=1,berries=40):
    """a mulberry tree: broad heart-shaped leaves and dark red berries among them"""
    import gilded
    r=random.Random(seed);br,tips=gilded.branches(x,y,-math.pi/2+lean,h,r,4 if h>300 else 3,(.3,.66));lf=[t for t in tips if t[1]<y-h*.34]
    o=gilded.trunk(br,"#8a6242")+gilded.leafy(lf,z,("#5f9a4a","#7fb04a","#4f8a4e","#9cc05a"),"#1f4a2a",r,n,h*.09,AN_LEAF)
    for _ in range(berries):
        a,b=r.choice(lf);a+=r.uniform(-.1,.1)*h;b+=r.uniform(-.1,.03)*h;c=r.choice(("#6a1f3a","#8a2440","#4a1a34"));o+=P(f"M{f(a)} {f(b-9*z)}v{f(6*z)}","none","#2f6239",1.3)+"".join(C(a+p*z,b+q*z,2.5*z,c,"#2a0f1c",.6) for p,q in((-2,-2),(2,-2),(-2.4,1.4),(2.4,1.4),(0,4.6),(0,0)))+C(a-.9*z,b-1*z,.9*z,"#e0a0b4")
    return gilded.over(o)
def an_dome(x,y,w,h,c=TE):
    """a house of the new city with a tiled dome"""
    k=mix(c,"#ffffff",.42);d=f"M{x+w*.08} {y-h}C{x+w*.02} {y-h-w*.34} {x+w*.3} {y-h-w*.5} {x+w*.5} {y-h-w*.68}C{x+w*.7} {y-h-w*.5} {x+w*.98} {y-h-w*.34} {x+w*.92} {y-h}Z"
    o=P(f"M{x+w*.5} {y-h-w*.66}V{y-h-w*.66-20}","none",INK,3)+C(x+w*.5,y-h-w*.66-22,5,GOLD,INK,1.1)+P(d,lg(k,c),INK,1.6)+clip(d,"".join(P(f"M{x+w*.5} {y-h-w*.68}Q{f(x+w*(.5+a))} {y-h-w*.4} {f(x+w*(.5+a*.9))} {y-h}","none",GOLD,1.5,.85) for a in(-.42,-.24,-.08,.08,.24,.42)))
    o+=rect(x,y-h,w,h,"#efdcb4",INK,1.7)+clip(f"M{x} {y-h}h{w}v{h}h{-w}Z","".join(P(f"M{f(x+(r%2)*13+j*26-20)} {f(y-h+r*14)}h26v14","none","#cba978",.8) for r in range(int(h/14)+1) for j in range(int(w/26)+3)))+rect(x-4,y-h-2,w+8,17,BL,GOLD,1.6)+vine(x+2,y-h+6.5,x+w-2,y-h+6.5,5,GOLD,28,"#e6c36a",sw=1.3)
    return o+P(archp(x+w*.34,y,w*.32,h*.6),"#4a2f28",GOLD,3)+"".join(P(archp(x+w*a,y-h*.32,w*.14,h*.3),NV,GOLD,2) for a in(.1,.76))
def an_house():
    """the new house that the king gave the cobbler: a tiled gate, an awning, and shoes on a cord"""
    x,w,top,fl=70,330,452,892;o=rect(x,top,w,fl-top,"#f0dcb2",INK,1.9)+clip(f"M{x} {top}h{w}v{fl-top}h{-w}Z","".join(P(f"M{x+(r%2)*16+k*32-20} {top+r*17}h32v17","none","#cfae7c",.9) for r in range(27) for k in range(12)))
    o+=rect(x-6,top-6,w+12,44,NV,GOLD,2.4)+vine(x+8,top+16,x+w-8,top+16,13,GOLD,54,"#e6c36a")+merlons(x,top-6,w,TE,30)
    o+=rect(206,530,176,fl-530,"#f3e2c2",INK,1.6)+clip("M206 530h176v362h-176Z",tiles(206,530,176,362,TE,RD,"#f3e2c2",22))+P(archp(222,fl,144,322),NV,GOLD,4)
    d=archp(234,fl,120,300);o+=P(d,"#5a3226",INK,1.8)+clip(d,rect(234,820,120,72,"#a8653f")+P("M234 820H354","none",INK,1.4)+candle(262,824,.6))
    # shoes on a cord, and a bench with his last
    o+=P(cr([(90,592),(140,606),(196,594)]),"none",INK,3)+"".join(P(f"M{a} {b}V{b+16}","none",INK,1.5)+sm_shoe(a,b+52,c,.62) for a,b,c in((112,599,RD),(146,605,TE),(178,599,YE)))
    o+=P("M84 486H210L222 556H76Z",RD,INK,1.7)+"".join(P(f"M{76+k*18.3:.1f} 556h18.3q0 15 -9.1 16q-9.1 -1 -9.2 -16Z",(YE,RD,TE)[k%3],INK,1) for k in range(8))+"".join(P(f"M{84+k*21} 486L{76+k*24.3:.1f} 556","none",GOLD,2) for k in range(1,6))
    return o+rect(84,810,112,14,"#a8743f",INK,1.7)+"".join(rect(a,824,11,64,"#8a5a30",INK,1.5) for a in(92,176))+sm_shoe(118,808,"#7a3b22",.8)+sm_shoe(166,808,GR,.8)
def an_spade(x,y,r,s=1):
    return G(P("M-5 -210H5V-20H-5Z","#a8743f",INK,1.6)+rect(-22,-222,44,13,"#a8743f",INK,1.6)+P("M-24 -24H24V14Q20 42 0 52Q-20 42 -24 14Z","#8d99ab",INK,1.9)+P("M0 -20V34","none","#5a667c",1.8)+P("M-24 -24H24V-15H-24Z","#c3cbd6",INK,1.2),f"translate({x} {y}) rotate({r}) scale({s})")
@scene("anushirvan","#5e3a16")
def _():
    b=SKY["day"](600)+cloud(290,176,.95)+cloud(640,214,.7,-1)
    b+=banner(560,430,270,PU,1,86)+banner(880,420,250,OR,-1,80)+peek((640,790),286,.6,3,("helmet","turban"),-1)
    b+=crest([(40,410),(190,372),(340,398),(500,382),(660,398),(820,350),(970,390)],80,2)
    b+=jz_plain(500,"#e4ecc4","#b4cc98",44,9,avoid=lambda x,y:x<420 and y<900 or x>400 and y<640)
    # the new city, and the house
    b+=an_dome(436,610,116,84,BL)+an_dome(572,592,96,70,OR)+an_dome(690,606,128,92,TE)+an_dome(840,590,100,74,PU)+cypress(562,622,170)+cypress(828,622,190)
    b+=an_house()+fig(296,888,PR,YE,"veil",1.0,1,None,((34,-150),(-26,-104)),fem=True,hc="#f3a9c0",motif=WH,step=16)
    # a tree that stands already, and the king
    b+=an_mulberry(880,850,380,9,-.04,5,1.15,26)
    b+=at(kr_ride("#2b4fa0","#7c1f2c","#fbf7ef",RD,"crown","#241914",(58,-96),(-62,-104),mane="#c3cbdc",motif=GOLD,sash=GOLD),700,836,1.02,-1)
    # the cobbler
    b+=sm_shoe(566,842,RD,1.0,1,-10)+fig(452,1120,"#8f7150","#5a4636","cap",1.3,1,"#8d8478",((84,-206),(-74,-128)),hc="#a8432f",sash="#7a5a3a",motif="#b99a6b",hair="#8d8478",tilt=-5)
    # the hole, the young tree, the gardener and his wife
    b+=brook([(1000,1130),(860,1160),(760,1230),(690,1320),(680,1400)],24)
    b+=P(cr([(232,1270),(290,1246),(380,1250),(420,1274),(370,1298),(280,1296)],True),"#7a5236",INK,1.7)+P(cr([(262,1272),(320,1258),(388,1272),(330,1284)],True),"#4a2f22",INK,1.2)
    b+=an_mulberry(322,1274,300,5,.03,5,.92,16)
    b+="".join(lump(a,c,w,h,("#a87a52","#8a5a3a","#5a3826") ) for a,c,w,h in((244,1296,46,20),(284,1306,50,20),(404,1294,44,20),(364,1306,46,18)))
    b+=fig(190,1284,GR,OR,"veil",1.36,1,None,((86,-112),(70,-70)),True,True,WH,motif=WH,step=14,tilt=4)
    b+=an_spade(486,1252,10,1.02)+fig(572,1296,"#b98a4a","#6f8a5a","turban",1.2,-1,"#241914",((60,-138),(52,-84)),hc="#d9b97c",sash=RD,motif="#e6d2a8",tilt=5)
    return b+iris(884,1300,1.1,RD)+iris(800,1310,.9,"#f0b43c")+iris(116,1310,.8,"#3d62ad")

def bg_wheel(x,y):
    """the turning sky: rings of gold with the twelve houses outside and the seven wandering lights within"""
    o="".join(C(x,y,r,c,"none",0,f'opacity="{q}"') for r,c,q in((372,"#8fb3e6",.13),(300,"#8fb3e6",.13),(228,"#cfe0f5",.13)))
    for r,w in((372,2.6),(364,1),(306,2.2),(299,.9),(246,1.3),(200,1.3),(154,1.3)):o+=C(x,y,r,"none",GOLD,w)
    p=lambda a,r:(x+math.cos(math.radians(a))*r,y-math.sin(math.radians(a))*r)
    for k in range(8):
        a=-6+k*28;(q,s),(t,u)=p(a,306),p(a,364);o+=P(f"M{f(q)} {f(s)}L{f(t)} {f(u)}","none",GOLD,1.6)
        m=[p(a+14+d,335+e) for d,e in(((-7,8),(-3,-10),(2,6),(7,-8)),((-7,-8),(-1,-12),(3,2),(8,12)),((-6,10),(-6,-9),(1,2),(7,-9)),((-7,0),(-1,12),(6,6),(5,-11)))[k%4]]
        o+=P("M"+"L".join(f"{f(b)} {f(c)}" for b,c in m),"none","#f0d078",1.4,.8)+"".join(flower(b,c,6.5,"#f6dc8b","#fff",6) for b,c in m)
    for a in range(-4,190,4):b,c=p(a,303);o+=C(b,c,1.5,"#f6dc8b")
    for a,r,z,c in((58,272,10,"#e07a4a"),(118,272,9,"#e8dcc0"),(86,222,11,"#f3c9cf"),(38,222,8,"#7fc4bd"),(134,177,9,"#c98f28")):b,c_=p(a,r);o+=C(b,c_,z*2,"#fbeeb0",x_='opacity=".16"')+C(b,c_,z,c,GOLD,1.6)+C(b-z*.3,c_-z*.3,z*.3,"#fff",x_='opacity=".6"')
    return o
def bg_crescent(x,y,r):
    return "".join(C(x,y,r*k,"#f6e2a4",x_='opacity=".1"') for k in(2.1,1.65,1.3))+P(f"M{x+r*.35} {y-r*.94}A{r} {r} 0 1 0 {x+r*.35} {y+r*.94}A{r*.82} {r*.82} 0 1 1 {x+r*.35} {y-r*.94}Z","#f6e7b0",GOLD,2)
def bg_tome(x,y,s=1,r=0,c="#7c1f2c"):
    """the old book, closed: worn leather with a golden sun and a flap"""
    o=P("M-62 -40H58L66 -34V46H-54L-62 40Z","#efe0bd",INK,1.6)+"".join(P(f"M-52 {43-k*1.9}H65","none","#b99762",.8) for k in range(4))+P("M-62 -40H58V38H-62Z",c,INK,1.9)+rect(-55,-33,106,64,"none",GOLD,2.4)+rect(-50,-28,96,54,"none","#e6c36a",.9)
    o+=shamseh(-2,-1,18,12)+"".join(P(f"M{a*46-2} {b*24-1}q{-a*16} 0 {-a*18} {-b*14}","none",GOLD,1.8) for a in(-1,1) for b in(-1,1))+P("M58 -14L78 0L58 14Z",c,INK,1.5)+C(66,0,3,GOLD,INK,.8)
    return at(o,x,y,s,1,r)
def bg_desk(x,y,s=1,f_=1):
    """a small writing desk with a leaf of paper and an inkwell"""
    o=P("M-66 -36H66L80 12H-80Z","#a8562a",INK,1.7)+P("M-58 -28H58L69 5H-69Z","none",GOLD,1.8)+vine(-58,-11,58,-11,9,GOLD,34,"#f0d078")+rect(-74,-46,148,11,"#c47a35",INK,1.5)
    o+=P("M-52 -50L-38 -84H34L46 -50Z","#fffaf0",INK,1.5)+"".join(P(f"M{-34+k*-3} {-77+k*8}q6 -4 12 0t12 0t12 0t12 0t12 0","none","#3b2016",1.3) for k in range(3))
    return at(o+P("M52 -46V-58H68V-46Z",BL,INK,1.3)+P("M55 -58V-63H65V-58Z",GOLD,INK,1),x,y,s,f_)
def bg_pen(x,y,s=1,f_=1):return at(P("M0 0L22 -52","none",INK,6)+P("M0 0L22 -52","none","#c98f4a",3.8),x,y,s,f_)
@scene("book-begins","#1f4a7a")
def _():
    from gilded import gazelle,goat,lion,rosebush,water
    b=rect(0,0,W0,640,lg("#12235e","#2f5aa8","#e9b99a"))+"".join(flower(R.uniform(90,910),R.uniform(96,430),2.4,"#f0d078","#fff",5) if i%4==0 else C(R.uniform(90,910),R.uniform(96,470),1.2,"#f0d078") for i in range(130))
    b+=bg_wheel(520,482)+sunny(214,400,34)+bg_crescent(862,262,30)+cloud(786,146,.5,-1,"#dfe7f5","#5d7dc0")
    # mountains, plants and animals, as they first came into the world
    b+=crest([(50,500),(170,452),(300,492),(430,450),(560,486),(700,446),(830,474),(960,440)],78,3)
    b+=P(cr([(40,604),(200,584),(380,606),(560,580),(760,596),(980,574),(990,1000),(10,1000)],True),lg("#dbe8c0","#b3cf9a"),INK,1.6)+grass(100,630,920,850,"#7f9f68","#5f8a55",42,8)
    b+=cypress(140,770,300)+cypress(196,790,230)+blossom(842,750,330,seed=6,lean=-.05)+rosebush(300,690,104,4)
    b+=at(gazelle(),404,662,.56,-1)+at(gazelle(False),528,722,.56,-1)+lion(712,706,.54,1)+goat(290,806,.62,1)
    b+=water([(1010,742),(880,764),(740,752),(600,780),(470,768),(380,806),(300,850),(60,872)],18)
    b+="".join(iris(x,y,.75,c) for x,y,c in((470,836,"#3d62ad"),(566,826,"#e58aa0"),(700,820,"#d8432f")))
    # the terrace of the poet's house
    b+=sc_hex(90,880,820,440,"#e8dccb","#a9875f",19)+rect(90,870,820,16,"#1f3a8a",GOLD,2)
    b+=flower_rug(938,330,"#7c1f2c","#1a3277",110,780)+G(shamseh(0,0,84,16),"translate(470 1210) scale(1 .5)")
    # an old priest remembers, a scribe writes it down
    b+=fig(486,1000,"#fbf6ea","#8fa7b5","cap",1.0,1,"#fffdf6",((62,-150),(-30,-66)),True,hc=RD,hair="#f7f3ea",sash=RD)
    b+=fig(812,1040,GR,OR,"turban",1.06,-1,"#4a3626",((66,-70),(48,-58)),True,hc=TE,sash=BL,tilt=9)+bg_desk(716,1062,.76,-1)+bg_pen(738,1006,.72)
    b+=fz_cushion(176,1128,120,166,PU)
    # the friend brings the old book
    x,y,s=306,1236,1.6
    b+=fig(x,y,WH,BL,"turban",s,1,"#3b2a20",((90,-136),(66,-86)),True,hc=GOLD,motif="#f0d078",sash="#c98f28",step=18,tilt=-4)
    b+=fig(646,1258,RD,"#f0c25a","cap",1.48,-1,"#6b4020",((94,-146),(66,-108)),hc=GR,sash=TE,tilt=8,hair="#4a2c18")
    b+=bg_tome(478,1066,1.0,-5)
    return b+candle(866,1186,1.1)+"".join(bg_tome(770-k*6,1262-k*40,.78,k*5-3,c) for k,c in enumerate((TE,"#c98f28")))
