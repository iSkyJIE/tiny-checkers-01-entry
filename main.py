import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q//4;f=(q%4)*2+r%2
 for d,(a,e) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+e
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+(y//2)
  x,y=r+2*a,f+2*e
  if 0<=x<8 and 0<=y<8:J[q][d]=x*4+(y//2)
B=12000
M=100000
N=[0];T={}
MP=[0,0,2,4,7,11,16,0]
def nm(q):
 r=q//4;f=(q%4)*2+r%2;return F[f]+str(r+1)
def dr(p):return range(4) if abs(p)==2 else (range(2) if p>0 else range(2,4))
def cr(p,q):return (p>0 and q>=28) or (p<0 and q<4)
def cp(b,q,p,pa,ta,o):
 a=False
 for d in dr(p):
  l=J[q][d]
  if l<0 or b[l]:continue
  m=S[q][d];v=b[m]
  if not v or (v>0)==(p>0):continue
  a=True;b[m]=0;pa.append(l);ta.append(m)
  if abs(p)==1 and cr(p,l):o.append((tuple(pa),tuple(ta),1))
  else:cp(b,l,p,pa,ta,o)
  pa.pop();ta.pop();b[m]=v
 if not a and ta:o.append((tuple(pa),tuple(ta),0))
def gn(b,s):
 c=[]
 for q in range(32):
  p=b[q]
  if p and (p>0)==(s>0):b[q]=0;cp(b,q,p,[q],[],c);b[q]=p
 if c:return c
 o=[]
 for q in range(32):
  p=b[q]
  if p and (p>0)==(s>0):
   for d in dr(p):
    t=S[q][d]
    if t>=0 and not b[t]:o.append(((q,t),(),1 if abs(p)==1 and cr(p,t) else 0))
 return o
PM=[0]*32;PK=[0]*32
for q in range(32):
 r=q//4;f=(q%4)*2+r%2;v=MP[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(1 if f in(0,7) else 0)
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 PM[q]=v;PK[q]=3*(min(f,7-f)+min(r,7-r))-6
def ev(b,s):
 m=0;p=0;n=0
 for q,v in enumerate(b):
  if v==1:m+=100;p+=PM[q];n+=1
  elif v==2:m+=130;p+=PK[q];n+=1
  elif v==-1:m-=100;p-=PM[31-q];n+=1
  elif v==-2:m-=130;p-=PK[31-q];n+=1
 z=m+p+int(m*(24-n)/96)
 return z if s>0 else -z
def sr(b,s,q,d,a,be,pl):
 N[0]+=1
 if N[0]>=B:return 0
 if q>=40:return 0
 mv=gn(b,s)
 if not mv:return -M+pl
 cp_=len(mv[0][1])>0
 if d<=0 and not cp_:return ev(b,s)
 if d<0:d=0
 k=(tuple(b),s,q);e=T.get(k);tm=None
 if e and e[0]>=d:
  sc,fl,_=e[1],e[2],e[3]
  if fl==0 or fl==1 and sc>=be or fl==2 and sc<=a:return sc
  tm=e[3]
 mv.sort(key=lambda m:(3,0) if m==tm else (2,sum(130 if abs(b[c])==2 else 100 for c in m[1])) if m[1] else (1,0) if m[2] else (0,0),reverse=True)
 bs=-M-1;bm=mv[0];a0=a
 for m in mv:
  pa,ta,cn=m;fr=pa[0];to=pa[-1];pc=b[fr];sv=[b[c] for c in ta]
  b[fr]=0
  for c in ta:b[c]=0
  b[to]=2 if pc==1 and cn else -2 if pc==-1 and cn else pc
  sc=-sr(b,-s,0 if ta else q+1,d-1,-be,-a,pl+1)
  b[to]=0;b[fr]=pc
  for c,v in zip(ta,sv):b[c]=v
  if N[0]>=B:return 0
  if sc>bs:bs=sc;bm=m
  if sc>a:a=sc
  if a>=be:break
 T[k]=(d,bs,2 if bs<=a0 else 1 if bs>=be else 0,bm)
 return bs
def rt(b,s,q):
 mv=gn(b,s)
 if len(mv)==1:return mv[0]
 N[0]=0;bs=mv[0]
 for d in range(1,13):
  a=-M-1;sc=[];ab=False
  for m in mv:
   pa,ta,cn=m;fr=pa[0];to=pa[-1];pc=b[fr];sv=[b[c] for c in ta]
   b[fr]=0
   for c in ta:b[c]=0
   b[to]=2 if pc==1 and cn else -2 if pc==-1 and cn else pc
   v=-sr(b,-s,0 if ta else q+1,d-1,-M-1,-a,1)
   b[to]=0;b[fr]=pc
   for c,v2 in zip(ta,sv):b[c]=v2
   if N[0]>=B:ab=True;break
   sc.append((v,m))
   if v>a:a=v
  if ab:break
  sc.sort(key=lambda x:-x[0]);bs=sc[0][1];mv=[m for _,m in sc]
  if sc[0][0]>=M-100:break
 return bs
def ps(p,bo):
 q=urllib.request.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code} {e.read().decode(errors='replace')}")
def bd(po):
 b=[0]*32
 for i,ch in enumerate(po.split()[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
 return b
def ch(po):
 b=bd(po);s=1 if po.split()[1]=='b' else -1;qu=int(po.split()[2])
 m=rt(b,s,qu);return ''.join(nm(x) for x in m[0])
while True:
 g=ps("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=ps("/move",{"game":g["game"],"move":ch(g["position"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
