# align.py — finds which English lines translate which Persian couplets, by the names and words they share. Then run export.py.
import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
import numpy as np,json,re,math,collections
S=json.load(open("src/persian.json"));W=json.load(open("src/english.json"));T=open("src/titles_en.txt").read().strip().split("\n")
fa={};en={};k=0
for f,wt in(("src/names.txt",1),("src/words.txt",0)):
    for l in open(f).read().strip().split("\n"):
        a,b=l.split("=")
        if a=="-":continue
        for x in a.split(","):fa[x.replace("ژ","ژ")]=k
        for y in(b.split() if wt==0 else [b]):en[y.lower()]=k
        k+=1
F=[];FS=[]
for si,s in enumerate(S):
    for c in s["v"]:F.append(c[:2]);FS.append(si)
EL=[];ES=[]
for wi,w in enumerate(W):
    for li,l in enumerate(w["l"]):
        if l:EL.append(l);ES.append((wi,li))
A,B=2,4
nf,ne=math.ceil(len(F)/A),math.ceil(len(EL)/B)
def toksf(t):
    r=[]
    for w in re.findall(r"[\w\u200c]+",t):
        for c in(w,re.sub(r"\u200c?(ها|های|ان|ی|ش|م|ت|ست|را)$","",w),re.sub(r"^(ب|به|ز|ک)(?=\w{3})","",w)):
            if c in fa:r.append(fa[c]);break
    return r
Mf=np.zeros((nf,k),np.float32);Me=np.zeros((ne,k),np.float32)
for i,(a,b) in enumerate(F):
    for t in toksf(a+" "+b):Mf[i//A,t]=1
for j,l in enumerate(EL):
    for w in re.findall(r"[A-Za-z’]+",l):
        w=w.lower()
        if w in en:Me[j//B,en[w]]=1
df=Mf.sum(0)+1;de=Me.sum(0)+1
idf=np.clip(np.log(np.sqrt((nf/df)*(ne/de))),0,5)
def sm(M):
    X=M.copy();X[1:]=np.maximum(X[1:],M[:-1]*.5);X[:-1]=np.maximum(X[:-1],M[1:]*.5);return X
Ms=sm(Me)*idf*.35
# title bonus
def key(t):
    t=t.lower().replace("’","'")
    for a,b in(("kay khosrow","khusrau"),("khosrow","khusrau"),("kavus","kaus"),("esfandiar","asfandiyar"),("goshtasp","gushtasp"),("lohrasp","luhrasp"),("fereydun","faridun"),("rostam","rustam"),("sohrab","suhrab"),("siavash","siyawush"),("garsivaz","garsiwaz"),("goudarz","gudarz"),("tus","tus"),("bahram chubin","bahram chubina"),("anushirvan","nushirwan"),("bozorgmehr","buzurjmihr"),("alexander","sikandar"),("yazdegerd","yazdagird"),("hormozd","hurmuzd"),("sudabeh","sudaba"),("rudabeh","rudaba"),("sindokht","sindukht"),("manizheh","manizha"),("houman","human"),("gordieh","gurdya"),("parviz","parwiz"),("qobad","kubad"),("shiruyeh","shirwi"),("yemen","yaman"),("afrasiab","afrasiyab"),("haftvad","haftwad"),("homay","humai"),("nowzar","naudar"),("mahuy","mahwi"),("manuchehr","minuchihr"),("bandui","bandwi"),("reign of","ascended throne")):t=t.replace(a,b)
    return set(re.findall(r"[a-z]{3,}",t))-set("the how and his him her was with from for son that had went came who king shah made".split())
fst={};p=0
for si,s in enumerate(S):
    if s["v"]:fst[si]=p
    p+=len(s["v"])
wst={};
for j,(wi,li) in enumerate(ES):wst.setdefault(wi,j)
wt={wi:key(W[wi]["t"]) for wi in wst};cn=collections.Counter(x for v in wt.values() for x in v)
bonus={}
for si,i in fst.items():
    ks=key(T[si])
    for wi,j in wst.items():
        if abs(i/len(F)-j/len(EL))>.05:continue
        sc=sum(math.log(900/cn[x]) for x in ks&wt[wi]);
        if sc>3:bonus.setdefault(i//A,[]).append((j//B,min(sc,12)*.55))
Bd=1100;NEG=-1e9
steps=[(0,.45),(1,0),(2,.45),(3,.9),(4,1.3),(5,1.7),(6,2.1),(8,2.8),(12,3.8),(20,5.5),(40,8)]
cur=np.full(ne,NEG,np.float32);cur[:400]=-np.arange(400)*.4
bp=np.zeros((nf,2*Bd+1),np.uint8)
for i in range(nf):
    c=int(i*ne/nf);lo,hi=max(0,c-Bd),min(ne,c+Bd+1)
    best=np.full(hi-lo,NEG,np.float32);bi=np.zeros(hi-lo,np.uint8)
    for si,(st,pen) in enumerate(steps):
        a=np.full(hi-lo,NEG,np.float32);x0=lo-st
        s0=max(0,x0);a[s0-x0:]=cur[s0:hi-st]-pen if i or st==0 else a[s0-x0:]
        m=a>best;best[m]=a[m];bi[m]=si
    nz=np.nonzero(Mf[i])[0]
    sim=Ms[lo:hi][:,nz].sum(1) if len(nz) else 0
    best=best+np.minimum(sim,5)
    for j,b in bonus.get(i,()):
        if lo<=j<hi:best[j-lo]+=b
    cur=np.full(ne,NEG,np.float32);cur[lo:hi]=best;bp[i,:hi-lo]=bi
j=int(cur.argmax());path=np.zeros(nf,int)
for i in range(nf-1,-1,-1):
    path[i]=j;c=int(i*ne/nf);lo=max(0,c-Bd);j=max(0,j-steps[bp[i,j-lo]][0])
json.dump(dict(path=path.tolist(),A=A,B=B,ES=ES),open("src/align.json","w"))
print(nf,ne,path[:5],path[-5:]);dev=path-np.arange(nf)*ne/nf;print("max dev",dev.min(),dev.max())
for si in list(range(1,48))+list(range(108,125))+list(range(141,170,3))+list(range(200,680,19)):
    if si in fst:
        j=path[fst[si]//A]*B;wi,li=ES[min(j,len(ES)-1)];n=len(W[wi]["l"]);print(si,T[si],"->",W[wi]["v"],W[wi]["t"][:70],f"{li}/{n}")
