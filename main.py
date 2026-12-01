import json,os,sys,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 try:
  with u.urlopen(U+p,json.dumps(b).encode()) as x:return json.load(x)
 except Exception as e:return{"_e":getattr(e,"code",0)}
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((r+1,f-1),(r+1,f+1),(r-1,f-1),(r-1,f+1))):
  if 0<=a<8 and 0<=b<8:S[q][d]=a*4+(b>>1)
  a,b=2*a-r,2*b-f
  if 0<=a<8 and 0<=b<8:J[q][d]=a*4+(b>>1)
MP=[0]*32;KP=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);v=[0,0,3,6,10,15,22,0][r]+3*(2<=r<=5)*(2<=f<=5)-(f in(0,7))+[0,0,8,0,4,0,8,0][f]*(r==0)
 MP[q]=v;KP[q]=2*(min(f,7-f)+min(r,7-r))-4
F="abcdefgh";NM=[F[(q&3)*2+(q>>2&1)]+chr(49+q//4) for q in range(32)]
TT={};N=0;BUD=0;KL=[0]*128;HI=[0]*1024
A=StopIteration
def gen(B,W,K,s):
 us=B if s==0 else W;th=W if s==0 else B;oc=B|W;cr=15<<28*(1-s);ms=[];sn=set();D0=range(s*2,s*2+2)
 def jp(st,q,kg,oc2,th2,tk,pa):
  an=0
  for d in range(4) if kg else D0:
   ld=J[q][d]
   if ld<0 or oc2>>ld&1:continue
   md=S[q][d]
   if not th2>>md&1:continue
   an=1;t2=tk|1<<md
   if not kg and cr>>ld&1:
    if (ld,t2) not in sn:sn.add((ld,t2));ms.append((pa+(ld,),t2))
   else:jp(st,ld,kg,oc2&~(1<<md),th2&~(1<<md),t2,pa+(ld,))
  if not an and tk and (q,tk) not in sn:sn.add((q,tk));ms.append((pa,tk))
 m=us;qm=[]
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;jp(q,q,(K>>q)&1,oc&~(1<<q),th,0,(q,))
  for d in range(4) if (K>>q)&1 else D0:
   t=S[q][d]
   if t>=0 and not oc>>t&1:qm.append(((q,t),0))
 return ms if ms else qm
def do(B,W,K,s,m):
 pa,tk=m;f=pa[0];t=pa[-1];kg=(K>>f)&1;cr=not kg and (15<<28*(1-s))>>t&1
 if s==0:B^=(1<<f)|(1<<t);W&=~tk
 else:W^=(1<<f)|(1<<t);B&=~tk
 K&=~tk
 if kg:K^=(1<<f)|(1<<t)
 elif cr:K|=1<<t
 return B,W,K
def ev(B,W,K,s):
 a=0;p=0;n=0;m=B
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;n+=1
  if K>>q&1:a+=175;p+=KP[q]
  else:a+=100;p+=MP[q]
 m=W
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;n+=1
  if K>>q&1:a-=175;p-=KP[31-q]
  else:a-=100;p-=MP[31-q]
 v=a+p+a*(24-n)//96
 return v if s==0 else -v
def ab(B,W,K,s,d,a,b,pl):
 global N
 N+=1
 if N>BUD:raise A
 ms=gen(B,W,K,s)
 if not ms:return -99900+pl
 cp=ms[0][1]!=0
 if d<=0 and not cp:return ev(B,W,K,s)
 key=(B,W,K,s);e=TT.get(key);bm=None
 if e and e[0]>=d:
  sc=e[1]
  if e[2]==0:return sc
  if e[2]==1 and sc>=b:return sc
  if e[2]==2 and sc<=a:return sc
  bm=e[3]
 ms.sort(key=lambda m:(m==bm)*999+m[1].bit_count()+(not m[1] and m[0][0]*32+m[0][-1]==KL[pl])*40+(not m[1])*HI[m[0][0]*32+m[0][-1]]//32,reverse=True)
 a0=a;be=-10**9;bb=ms[0]
 for m in ms:
  B2,W2,K2=do(B,W,K,s,m)
  v=-ab(B2,W2,K2,1-s,0 if d<=0 else d-1,-b,-a,pl+1)
  if v>be:be=v;bb=m
  if v>a:a=v
  if a>=b:
   if not m[1]:KL[pl]=m[0][0]*32+m[0][-1];HI[m[0][0]*32+m[0][-1]]+=d*d
   break
 TT[key]=(d,be,2 if be<=a0 else 1 if be>=b else 0,bb)
 return be
def rt(B,W,K,s,pn,qu):
 global BUD,N
 ms=gen(B,W,K,s)
 if len(ms)==1:return ms[0]
 BUD=6000 if pn>14 else 8500 if pn>10 else 12000 if pn>6 else 18000
 if qu>=30:BUD//=4
 be=ms[0]
 for d in range(1,11):
  N=0
  try:
   a=-10**9;bb=ms[0]
   for m in ms:
    B2,W2,K2=do(B,W,K,s,m)
    v=-ab(B2,W2,K2,1-s,d-1,-10**9,-a,1)
    if v>a:a=v;bb=m
   be=bb;ms.remove(be);ms.insert(0,be)
   if abs(a)>90000 or N*2>BUD:break
  except A:break
 return be
def bd(po):
 B=W=K=0
 for i,ch in enumerate(po.split()[0]):
  if ch=='b':B|=1<<i
  elif ch=='B':B|=1<<i;K|=1<<i
  elif ch=='w':W|=1<<i
  elif ch=='W':W|=1<<i;K|=1<<i
 return B,W,K
while 1:
 g=P("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  lg=g["legal_moves"]
  if len(lg)==1:mv=lg[0]
  else:
   try:
    po=g["position"];B,W,K=bd(po);s=po.split()[1]=="w"
    mv="".join(NM[q] for q in rt(B,W,K,s,(B|W).bit_count(),int(po.split()[2]))[0])
   except Exception:mv=lg[0]
  r=P("/move",{"game":g["game"],"move":mv})
  if "_e" in r:r=P("/move",{"game":g["game"],"move":lg[0]})
  g=r
 print("game",g["game"],g.get("outcome"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
