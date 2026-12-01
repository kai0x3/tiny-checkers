import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 r=u.Request(U+p,json.dumps(b).encode(),{"Content-Type":"application/json"})
 try:
  with u.urlopen(r)as x:return json.load(x)
 except Exception:return{"e":1}
JA,JB,JW,SA,SB,SW=[[[]for _ in range(32)]for _ in range(6)]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   t=x*4+(y>>1);(SB if d<2 else SW)[q].append(t);SA[q].append(t)
   x,y=r+2*a,f+2*b
   if 0<=x<8 and 0<=y<8:
    z=(x*4+(y>>1),t);(JB if d<2 else JW)[q].append(z);JA[q].append(z)
AD=[0,0,2,4,7,11,16,0]
MP=[0]*32;KP=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 v=AD[r]+3*(2<=r<=5)*(2<=f<=5)-(f in(0,7))
 if r==0:v+=[0,0,8,0,4,0,8,0][f]
 MP[q]=v;KP[q]=3*(min(f,7-f)+min(r,7-r))-6
TT={};KL={};HI={}
N=0;BUD=12000
class X(Exception):pass
def gen(B,W,K,s):
 us=B if s==0 else W;th=W if s==0 else B;oc=B|W
 cr=15<<28 if s==0 else 15
 JD=JB if s==0 else JW
 out=[]
 def jp(st,q,kg,oc2,th2,tk,pa):
  an=0
  for ld,md in JA[q] if kg else JD[q]:
   if oc2>>ld&1:continue
   if not th2>>md&1:continue
   an=1;t2=tk|1<<md
   if not kg and cr>>ld&1:out.append((pa+(ld,),t2,1))
   else:jp(st,ld,kg,oc2&~(1<<md),th2&~(1<<md),t2,pa+(ld,))
  if not an and tk:out.append((pa,tk,0))
 m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  jp(q,q,K>>q&1,oc&~l,th,0,(q,))
 if out:return out
 m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  kg=K>>q&1
  for t in SA[q] if kg else SB[q] if s==0 else SW[q]:
   if not oc>>t&1:out.append(((q,t),0,1 if not kg and cr>>t&1 else 0))
 return out
def do(B,W,K,s,mv):
 pa,tk,cr=mv;f=pa[0];t=pa[-1];kg=K>>f&1
 if s==0:B^=(1<<f)|(1<<t);W&=~tk
 else:W^=(1<<f)|(1<<t);B&=~tk
 K&=~(1<<f|tk)
 if kg or cr:K|=1<<t
 return B,W,K
def ev(B,W,K,s):
 oc=B|W;sc=0;mt=0;mb=0
 for A,sg in ((B,1),(W,-1)):
  m=A
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;kg=K>>q&1
   if kg:v=190;sc+=sg*(v+KP[q]);ds=SA[q]
   else:v=100;sc+=sg*(v+MP[q if sg>0 else 31-q]);ds=(SB,SW)[sg<0][q]
   mt+=sg*v
   for t in ds:
    if not oc>>t&1:mb+=sg*2
 sc+=mb+mt*(24-B.bit_count()-W.bit_count())//96
 return (sc if s==0 else -sc)+3
def sr(B,W,K,s,d,a,b,pl):
 global N
 N+=1
 if N>BUD:raise X
 k=B|W<<32|K<<64|s<<96;e=TT.get(k);bm=None
 if e and e[0]>=d:
  if e[1]==0 or e[1]==1 and e[2]>=b or e[1]==2 and e[2]<=a:return e[2]
  bm=e[3]
 ms=gen(B,W,K,s)
 if not ms:return -99999+pl
 if d<=0 and not ms[0][1]:return ev(B,W,K,s)
 def ky(mv):
  pa,tk,cr=mv;v=0
  if bm and pa[0]==bm[0]and pa[-1]==bm[-1]:v+=10000
  if tk:v+=100*tk.bit_count()+200*(tk&K).bit_count()
  if cr:v+=40
  if mv in KL.get(pl,()):v+=500
  return -(v+HI.get((pa[0],pa[-1]),0))
 ms.sort(key=ky)
 a0=a;bv=-10**9;bb=None
 for mv in ms:
  B2,W2,K2=do(B,W,K,s,mv)
  v=-sr(B2,W2,K2,1-s,d-1 if d>0 else 0,-b,-a,pl+1)
  if v>bv:bv=v;bb=mv
  if bv>a:a=bv
  if a>=b:
   if not mv[1]:
    KL[pl]=[mv]+KL.get(pl,[])[:1]
    k2=(mv[0][0],mv[0][-1]);HI[k2]=HI.get(k2,0)+d*d
   break
 fl=2 if bv<=a0 else 1 if bv>=b else 0
 TT[k]=(d,fl,bv,bb)
 return bv
def best(B,W,K,s):
 global N
 ms=gen(B,W,K,s)
 if len(ms)==1:return ms
 N=0;od=ms
 for d in range(1,13):
  try:
   sc=[]
   for mv in od:
    B2,W2,K2=do(B,W,K,s,mv)
    sc.append((-sr(B2,W2,K2,1-s,d-1,-10**9,10**9,1),mv))
   sc.sort(key=lambda t:-t[0])
   od=[mv for _,mv in sc]
  except X:break
 return od
def parse(p):
 B=W=K=0;sq,sd,_=p.split()
 for i,ch in enumerate(sq):
  if ch=='.':continue
  bit=1<<i
  if ch in 'bB':B|=bit
  else:W|=bit
  if ch.isupper():K|=bit
 return B,W,K,0 if sd=='b' else 1
def txt(mv):return ''.join("abcdefgh"[(q&3)*2+(q>>2&1)]+str(1+q//4)for q in mv[0])
if __name__=="__main__":
 while True:
  g=P("/game",{})
  if g.get("status")=="done"or"e"in g:break
  while g.get("status")=="your_move":
   B,W,K,s=parse(g["position"])
   ms=best(B,W,K,s)
   for mv in ms:
    h=P("/move",{"game":g["game"],"move":txt(mv)})
    if"e"not in h:g=h;break
   else:break
