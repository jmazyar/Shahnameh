# export.py — writes the poem and the list of stories to web/data.
import json,re,os,collections;os.chdir(os.path.dirname(os.path.abspath(__file__)))
R="../../../web/data/";os.makedirs(R+"book",exist_ok=True)
S=json.load(open("src/persian.json"));W=json.load(open("src/english.json"));T=open("src/titles_en.txt").read().strip().split("\n");AL=json.load(open("src/align.json"));path,A,B,ES=AL["path"],AL["A"],AL["B"],AL["ES"]
fx={"کیومرس":"کیومرث","تهمورس":"تهمورث","زوتهماسپ":"زو تهماسپ","رستمزاد":"رستم‌زاد","قارو":"قارن","رسین":"رسیدن","رزمرستم":"رزم رستم","بزن خواستن":"به زنی خواستن","سلو و تور":"سلم و تور","دریاره":"درباره","سیاوس":"سیاوش","پبش":"پیش","ارمانیان":"ارمنیان","کلموس":"کاموس","سافتن":"یافتن","و و":"و","دورازده":"دوازده","آمدو":"آمدن","کیخسر.":"کیخسرو","ازدشیر":"اردشیر","برانگسختن":"برانگیختن","ار خاقان":"از خاقان","گزیدنکسری":"گزیدن کسری","جانشیتی":"جانشینی","نوشینروان":"نوشین‌روان","درم زدم":"درم زدن","نزدکیکاووس":"نزد کیکاووس","ایرانزمین":"ایران‌زمین","تورانزمین":"توران‌زمین","ایرانسپاه":"ایران‌سپاه","پهلوانانرا":"پهلوانان را","ایشانرا":"ایشان را","گهارگهانی":"گهار گهانی","تاق":"طاق","چهر آزاد":"چهرآزاد","گوهرفروش":"گوهرفروش","لشگرگاه":"لشکرگاه","سیاوشکرد":"سیاوش‌گرد"}
def ft(i):
    t=S[i]["t"]
    for a,b in fx.items():t=t.replace(a,b)
    if i==105:t="نخستین نبرد رستم با افراسیاب"
    t=re.sub(r"(\S)،(\S)",r"\1، \2",t);return t
# global english line list with para ends
E=[(wi,li) for wi,li in ES];N=len(E)
para=set() # j where a new paragraph/section begins
for j in range(1,N):
    if E[j][0]!=E[j-1][0] or E[j][1]-E[j-1][1]>1:para.add(j)
para.add(0);para.add(N)
secb={j for j in range(N) if j==0 or E[j][0]!=E[j-1][0]}|{N}
def line(j):return W[E[j][0]]["l"][E[j][1]]
pos=[0]
for s in S:pos.append(pos[-1]+len(s["v"]))
def f2e(i):
    k=min(i//A,len(path)-1);a=path[k];b=path[min(k+1,len(path)-1)];return min(N,int((a+(b-a)*(i%A)/A)*B))
def snap(j,cands,win):
    best=None
    for d in range(win+1):
        for q in(j-d,j+d):
            if q in cands:return q
    return None
ne=[i for i in range(len(S)) if S[i]["v"]];st={}
last=0;pn=0
for i in ne:
    j=0 if i==ne[0] else f2e(pos[i]);n=len(S[i]["v"])
    q=snap(j,secb,min(26,max(8,n//3)));q=q if q is not None else snap(j,para,14);q=j if q is None else q
    if q<last+.6*pn:
        q=snap(max(j,int(last+1.2*pn)),para,12) or int(last+1.2*pn)
    st[i]=max(q,last);last=st[i];pn=n
# openings set by hand: the first English line of these sections
PIN={29:"When Faridun attained his wish",162:"Now, O thou man of wit",114:"He donned the tiger-skin and stretched",121:"Thence radiant as the sun he went",180:"Then bade his good friend Zanga gird",193:"Blood-stained, his spirit seared",205:"At His command Giv girded",238:"In His name Who is Lord of moon",239:"The troops with Fariburz",274:"Be adoration as thy duty",580:"The Summer mocked",593:"If I become the monarch",606:"Whenas the pitch-hued, star",452:"She then dismissed her court and",501:"Great Shah Bahram Gur pitched",576:"A certain man, who made and vended",583:"The monarch of the world himself withdrew",635:"One day a man brought one such to",676:"How could the king of kings suspect Mahwi"}
for i,t in PIN.items():
    c=[j for j in range(N) if line(j).startswith(t)];assert c,t
    st[i]=min(c,key=lambda j:abs(j-st[i]))
    for k in ne:
        if k<i:st[k]=min(st[k],st[i])
        elif k>i:st[k]=max(st[k],st[i])
en_end={a:st[b] for a,b in zip(ne,ne[1:])};en_end[ne[-1]]=N
ch=[];cur=None;stat=collections.Counter();empt=[];only=[]
for i,s in enumerate(S):
    if s["lvl"]>=24:
        cur=dict(id=len(ch)+1,fa=ft(i),en=T[i],sections=[]);ch.append(cur)
    if not s["v"]:continue
    a,b=st[i],en_end[i];v=s["v"];n=len(v);rows=[];pi,pj=0,a
    if b>a:
        g=lambda k:f2e(pos[i]+k)
        # choose para breaks for every ~10 couplets
        k=0;prev=a;brk=[]
        while n-k>14:
            tgt=k+10;c=None
            for d in range(0,5):
                for q in(tgt+d,tgt-d):
                    j=snap(g(q),para,2)
                    if j and prev+4<=j<b-3:c=(q,j);break
                if c:break
            if not c:
                j=g(tgt)
                # sentence end near
                js=[x for d in range(0,5) for x in(j+d,j-d) if prev+4<=x<b-3 and re.search(r"[.?!”:]$",line(x-1))]
                if js:c=(tgt,js[0])
            if c:brk.append(c);k,prev=c
            else:k=tgt
        for k,j in brk+[(n,b)]:
            tx=lambda a,b:[line(x) if x not in para or x==a else "\n"+line(x) for x in range(a,b)]
            m=j;c_=k-pi
            if j-pj>5*c_+14: # English passage with no Persian counterpart: give it its own row
                m=snap(pj+int(2.2*c_),para,8) or pj+int(2.2*c_)
            rows.append([v[pi:k],tx(pj,m)])
            if m<j:rows.append([[],tx(m,j)]);only.append((i,T[i],j-m))
            pi,pj=k,j
    else:rows=[[v[x:x+10],[]] for x in range(0,n,10)];empt.append(T[i])
    vols=sorted({(W[E[j][0]]["v"],W[E[j][0]]["pg"]) for j in(a,)}) if b>a else []
    stat["rows"]+=len(rows);stat["blank"]+=sum(not r[1] for r in rows);r=(b-a)/max(1,n)
    if not .9<r<3.6:stat["odd"]+=1;empt.append((i,T[i],n,b-a))
    cur["sections"].append(dict(id=i,fa=ft(i),en=T[i],n=n,**({"ref":[W[E[a][0]]["v"],W[E[a][0]]["pg"]]} if b>a else {}),rows=rows))
idx=[]
for c in ch:
    json.dump(c,open(R+f"book/{c['id']}.json","w"),ensure_ascii=False,separators=(",",":"))
    idx.append(dict(id=c["id"],fa=c["fa"],en=c["en"],sections=[[s["id"],s["fa"],s["en"],s["n"],S[s["id"]]["page"]] for s in c["sections"]]))

# The stories: their place in the poem (index.json), and their texts in both languages (tales/LANGUAGE.json).
LANGS=["en","fa"]
def table(f):return [l.split("|") for l in open(f"src/{f}.txt").read().strip().split("\n")]
ART={k:rest for k,*rest in table("paintings")};LIST=table("stories")
def tales(lang,folder="tales"):
    return {b.split("\n")[0].strip():b.strip().split("\n")[1:] for b in re.split(r"^## ",open(f"src/{folder}/{lang}.txt").read(),flags=re.M)[1:]}
OLD={k:rest for k,*rest in table("miniatures")} # pages of an old book: number in the museum, width, height, place and years, what is seen in both languages
stories=[];about={"en":{},"fa":{}}
for k,a,b,te,tf,be,bf in LIST:
    a,b=int(a),int(b);assert all(x in st for x in range(a,b+1) if S[x]["v"]),k
    color,ae,af=ART[k];stories.append(dict(id=k,range=[a,b],color=color,en=te,fa=tf,**({"page":[OLD[k][0],int(OLD[k][1]),int(OLD[k][2]),*OLD[k][3].split(" ")]} if k in OLD else {})))
    about["en"][k]=(te,be,ae);about["fa"][k]=(tf,bf,af)
json.dump(dict(chapters=idx,stories=stories),open(R+"index.json","w"),ensure_ascii=False,separators=(",",":"))
chapters={"en":{c["id"]:c["en"] for c in idx},"fa":{c["id"]:c["fa"] for c in idx}}
for d in("tales","stories"):os.makedirs(R+d,exist_ok=True)
for lang in LANGS:
    text=tales(lang);full=tales(lang,"stories");ids=[s["id"] for s in stories]
    assert list(text)==list(full)==ids,lang
    json.dump(dict(chapters=chapters[lang],stories={k:dict(title=about[lang][k][0],blurb=about[lang][k][1],alt=about[lang][k][2],**({"old":OLD[k][4+LANGS.index(lang)]} if k in OLD else {}),text=text[k]) for k in ids}),open(R+f"tales/{lang}.json","w"),ensure_ascii=False,separators=(",",":"))
    json.dump(full,open(R+f"stories/{lang}.json","w"),ensure_ascii=False,separators=(",",":"))
# The couplets with Ferdowsi's advice under a story (wisdom.json): [section, row, first couplet in the row, couplets, their meaning, who speaks]. The verses must stand in the story.
place={s["id"]:s["rows"] for c in ch for s in c["sections"]};wisdom={}
for block in re.split(r"^## ",open("src/wisdom.txt").read(),flags=re.M)[1:]:
    k,n,*lines=block.strip().split("\n");n=int(n);said={l[:2]:l[4:] for l in lines if re.match(r"(en|fa|by): ",l)}
    verse=[l.split(" / ") for l in lines[:len(lines)-len(said)]];lo,hi=next(s["range"] for s in stories if s["id"]==k)
    flat=[(i,q,c[:2]) for i,(couplets,_) in enumerate(place[n]) for q,c in enumerate(couplets)]
    at=next(j for j in range(len(flat)) if [c for *_,c in flat[j:j+len(verse)]]==verse);assert lo<=n<=hi and list(said)[:2]==LANGS,k
    wisdom[k]=dict(section=n,row=flat[at][0],spot=flat[at][1],verse=verse,meaning={l:said[l] for l in LANGS},**({"by":dict(zip(LANGS,said["by"].split(" | ")))} if "by" in said else {}))
json.dump(wisdom,open(R+"wisdom.json","w"),ensure_ascii=False,separators=(",",":"))
print(len(ch),stat,len(stories),"couplets",sum(s[3] for c in idx for s in c["sections"]));print("unusual:",empt)
print("only English:",only)
