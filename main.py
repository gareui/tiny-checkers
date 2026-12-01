import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
F="abcdefgh"
NB=[]
for q in range(32):
 r,f=q//4,(q%4)*2+(q//4&1);w=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b;X,Y=r+2*a,f+2*b
  w.append(((x*4+(y>>1))if 0<=x<8 and 0<=y<8 else -1,(X*4+(Y>>1))if 0<=X<8 and 0<=Y<8 else -1))
 NB.append(w)
Z=[];h=9
for i in range(160):
 h=(h*1103515245+12345)&0xffffffff;Z.append(h)
N=[0];B=[4000];T={};H=[0];K=[None]*16
class A(Exception):pass
def S(n):return (int(n[1])-1)*4+((ord(n[0])-97)>>1)
def jp(b,i,p,s,ph,cp,out):
 ds=(0,1)if p==1 else(2,3)if p==-1 else(0,1,2,3);ex=0
 for d in ds:
  q,r=NB[i][d]
  if r>=0 and b[q]*s<0 and b[r]==0:
   ex=1;t=b[q];b[q]=0;b[i]=0;cr=(p==1 and r>=28)or(p==-1 and r<4);b[r]=p*2 if cr else p
   if cr:out.append((ph+(r,),cp+(q,)))
   else:jp(b,r,p,s,ph+(r,),cp+(q,),out)
   b[r]=0;b[q]=t;b[i]=p
 if not ex and cp:out.append((ph,cp))
def gen(b,s,q=1):
 cp=[];qu=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  ds=(0,1)if p==1 else(2,3)if p==-1 else(0,1,2,3);c=0
  for d in ds:
   m,r=NB[i][d]
   if m<0:continue
   if b[m]==0:
    if q:qu.append(((i,m),()))
   elif b[m]*s<0 and r>=0 and b[r]==0:c=1
  if c:jp(b,i,p,s,(i,),(),cp)
 return cp or qu
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p==1:s+=100+5*(i//4)+(6 if i<4 else 0)+(4 if i in(13,14,17,18)else 0);n+=1
  elif p==2:s+=175+(6 if i in(13,14,17,18)else 0);n+=1
  elif p==-1:s-=100+5*(7-i//4)+(6 if i>27 else 0)+(4 if i in(13,14,17,18)else 0);n+=1
  elif p==-2:s-=175+(6 if 31-i in(13,14,17,18)else 0);n+=1
 return s+s*(24-n)//64
def xh(mv,p,tk,cr):
 ph,cp=mv;H[0]^=Z[ph[0]*5+p+2]
 for c,t in zip(cp,tk):H[0]^=Z[c*5+t+2]
 H[0]^=Z[ph[-1]*5+(p*2 if cr else p)+2]
def mk(b,mv):
 ph,cp=mv;p=b[ph[0]];b[ph[0]]=0;tk=[]
 for c in cp:tk.append(b[c]);b[c]=0
 cr=(p==1 and ph[-1]>=28)or(p==-1 and ph[-1]<4);b[ph[-1]]=p*2 if cr else p
 xh(mv,p,tk,cr);return p,tk,cr
def un(b,mv,inf):
 ph,cp=mv;p,tk,cr=inf;b[ph[-1]]=0
 for c,t in zip(cp,tk):b[c]=t
 b[ph[0]]=p;xh(mv,p,tk,cr)
def sr(b,s,d,a,bb,nc):
 N[0]+=1
 if N[0]>B[0]:raise A
 if nc>=40:return 0
 k=(H[0],s,nc if nc<40 else 40);e=T.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  elif e[1]==2:bb=min(bb,e[2])
  if a>=bb:return e[2]
 ms=gen(b,s,d>0)
 if not ms:return ev(b)*s if d<=0 else -99999+12-d
 ao=a;bo=bb;v=-10**9;bm=ms[0]
 if len(ms)>1:ms.sort(key=lambda m:(0,-len(m[1]))if m[1] else(1 if d>=0 and m==K[d] else 2,0))
 for mv in ms:
  inf=mk(b,mv);sc=-sr(b,-s,d-1,-bb,-a,0 if mv[1] else nc+1);un(b,mv,inf)
  if sc>v:v=sc;bm=mv
  if v>a:a=v
  if a>=bb:
   if not mv[1] and d>=0:K[d]=mv
   break
 T[k]=(d,1 if v>=bo else 2 if v<=ao else 0,v,bm)
 return v
def parse(mv):
 ph=tuple(S(mv[i:i+2])for i in range(0,len(mv),2));cp=[]
 for x,y in zip(ph,ph[1:]):
  if abs(y//4-x//4)==2:cp.append(((x//4+y//4)//2)*4+((((x%4)*2+(x//4&1))+((y%4)*2+(y//4&1)))//2>>1))
 return ph,tuple(cp)
def choose(b,s,legal,nc,pl):
 if len(T)>2e5:T.clear()
 n=32-b.count(0);B[0]=(9000,6500,4500)[(n>9)+(n>15)]
 if pl>199 and B[0]>3000:B[0]=3000
 H[0]=0
 for i,p in enumerate(b):
  if p:H[0]^=Z[i*5+p+2]
 if len(legal)==1:return legal[0]
 best=legal[0]
 for D in range(1,13):
  N[0]=0
  try:
   cur=None;cs=-10**9;al=-10**9
   for mvstr in legal:
    mv=parse(mvstr);inf=mk(b,mv)
    sc=-sr(b,-s,D-1,-10**9,-al,0 if mv[1] else nc+1)
    un(b,mv,inf)
    if sc>cs:cs=sc;cur=mvstr
    if cs>al:al=cs
   best=cur
  except A:break
 return best
def post(path,body):
 req=u.Request(E+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(req)as r:return json.load(r)
 except Exception as e:sys.exit(e)
MP={".":0,"b":1,"B":2,"w":-1,"W":-2}
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  fl=g["position"].split();b=[MP[c]for c in fl[0]];s=1 if fl[1]=="b" else -1
  mv=choose(b,s,g["legal_moves"],int(fl[2]),g["plies"])
  g=post("/move",{"game":g["game"],"move":mv})
 print(g['game'],g['outcome'],g['reason'],file=sys.stderr)
print('done',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
