import json,os,urllib.request as u,urllib.error as ue
ST=[]
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1);a=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,f1=r+dr,f+df;a.append(r1*4+f1//2 if 0<=r1<8 and 0<=f1<8 else -1)
 ST.append(a)
JM=[[ST[ST[s][d]][d]if ST[s][d]>=0 else -1 for d in range(4)]for s in range(32)]
MP=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
KP=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
M=100000;TT={};ND=0;SP=0;CAP=0
class X(Exception):pass
def bits(x):
 while x:b=x&-x;yield b.bit_length()-1;x^=b
def J(st,sq,k,D,occ,th,t,sd,o):
 cw=(0xF0000000,15)[sd];an=0
 for d in D:
  if (md:=ST[sq][d])<0 or not th>>md&1 or (l:=JM[sq][d])<0 or occ>>l&1:continue
  an=1;t2=t|1<<md
  if not k and cw>>l&1:o.append((st,l,t2,1))
  else:J(st,l,k,D,occ&~(1<<md),th&~(1<<md),t2,sd,o)
 if not an and t:o.append((st,sq,t,0))
def G(B,W,K,s):
 us,th=(B,W)if s==0 else(W,B);occ=B|W;o=[];stp=[]
 for sq in bits(us):
  k=K>>sq&1;D=(0,1,2,3)if k else(0,1)if s==0 else(2,3)
  J(sq,sq,k,D,occ&~(1<<sq),th,0,s,o)
  for d in D:
   if (t:=ST[sq][d])>=0 and not occ>>t&1:stp.append((sq,t,0,0 if k else 1 if(s==0 and t>=28)or(s==1 and t<4)else 0))
 return o or stp
def MK(B,W,K,s,v):
 f,t,cp,cr=v;fb=1<<f;tb=1<<t;A=[B,W];A[s]=A[s]&~fb|tb;A[1-s]&=~cp;B,W=A
 K&=~cp
 if K&fb:K=K&~fb|tb
 elif cr:K|=tb
 return B,W,K
def EV(B,W,K):
 mt=0;ps=0
 for bb,sg in((B,1),(W,-1)):
  for i in bits(bb):
   if K>>i&1:mt+=sg*175;ps+=sg*KP[i]
   else:mt+=sg*100;ps+=sg*MP[i if sg>0 else 31-i]
 ps+=10*((K&W)>>31-(K&B&1))
 return mt+ps+int(mt*(24-(B|W).bit_count())/96)
def S(B,W,K,s,q,d,a,b,p):
 global ND
 ND+=1
 if ND>CAP:raise X
 if q>=40:return 0
 ms=G(B,W,K,s)
 if not ms:return -M+p
 if d<=0 and not ms[0][2]:
  e=EV(B,W,K);return e if s==0 else-e
 ky=B|W<<32|K<<64|s<<96|q<<97;en=TT.get(ky);tm=en[3]if en else None
 if en and en[0]>=d:
  v=en[1]
  if en[2]==0 or en[2]==1 and v>=b or en[2]==2 and v<=a:return v
 km=KL.get(p)
 ms.sort(key=lambda v:(1<<30)if v==tm else(1<<29)+v[2].bit_count()*4+(v[2]&K).bit_count()*16+v[3]if v[2]else 1<<28 if v[3]else 1<<27 if v==km else(1<<26)+HS[s*1024+v[0]*32+v[1]],reverse=True)
 a0=a;bs=-M-1;bm=ms[0];fi=1
 for v in ms:
  B2,W2,K2=MK(B,W,K,s,v);nq=0 if v[2]else q+1
  if fi:sc=-S(B2,W2,K2,s^1,nq,d-1,-b,-a,p+1);fi=0
  else:
   sc=-S(B2,W2,K2,s^1,nq,d-1,-a-1,-a,p+1)
   if a<sc<b:sc=-S(B2,W2,K2,s^1,nq,d-1,-b,-a,p+1)
  if sc>bs:bs=sc;bm=v
  if sc>a:a=sc
  if a>=b:
   if not v[2]and not v[3]:KL[p]=v;HS[s*1024+v[0]*32+v[1]]+=d*d
   break
 TT[ky]=(d,bs,2 if bs<=a0 else 1 if bs>=b else 0,bm)
 return bs
def C(B,W,K,s,q):
 ms=G(B,W,K,s)
 if len(ms)<=1:return ms[0]if ms else None
 global ND,CAP,SP,KL,HS
 pc=(B|W).bit_count();CAP=28000 if pc<=8 else 18000 if pc<=14 else 14000
 CAP//=2**((SP>11e6)+(SP>14e6))
 ND=0;KL={};HS=[0]*2048;bs=ms[0];d=1
 ky=B|W<<32|K<<64|s<<96|q<<97
 while d<=40:
  try:sc=S(B,W,K,s,q,d,-M-1,M+1,0)
  except X:break
  e=TT.get(ky)
  if e:bs=e[3]
  if sc>=M-1000:break
  d+=1
 SP+=ND
 return bs
def P(pos):
 f=pos.split();z=f[0]
 B=sum(1<<i for i,c in enumerate(z)if c in"bB")
 W=sum(1<<i for i,c in enumerate(z)if c in"wW")
 K=sum(1<<i for i,c in enumerate(z)if c in"BW")
 return B,W,K,0 if f[1]=="b"else 1,int(f[2])
def KY(tx):
 ix=[(int(tx[i+1])-1)*4+(ord(tx[i])-97)//2 for i in range(0,len(tx),2)];cp=0
 for x,y in zip(ix,ix[1:]):
  if abs(x//4-y//4)==2:
   fx=(x&3)*2+(x>>2&1);fy=(y&3)*2+(y>>2&1);cp|=1<<((x//4+y//4)//2*4+(fx+fy)//4)
 return ix[0],ix[-1],cp
def run():
 uu=os.environ["MAKEFUN_ENV_URL"]
 def post(pth,body):
  rq=u.Request(uu+pth,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
  with u.urlopen(rq)as rs:return json.load(rs)
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   B,W,K,s,q=P(g["position"]);v=C(B,W,K,s,q)
   tx=next((t for t in g["legal_moves"]if KY(t)==(v[0],v[1],v[2])),g["legal_moves"][0])
   try:g=post("/move",{"game":g["game"],"move":tx})
   except ue.HTTPError:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
if __name__=="__main__":run()
