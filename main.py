import os,json
from http.client import HTTPConnection as HC
def nb(s,d,k):
 r=s>>2;f=((s&3)<<1)|(r&1)
 r+=(1,1,-1,-1)[d]*k;f+=(-1,1,-1,1)[d]*k
 return r*4+(f>>1) if 0<=r<8 and 0<=f<8 else -1
ST=[[nb(s,d,1) for d in range(4)] for s in range(32)]
JP=[[nb(s,d,2) for d in range(4)] for s in range(32)]
NM=['abcdefgh'[((s&3)<<1)|((s>>2)&1)]+str((s>>2)+1) for s in range(32)]
def cr(sd,sq):
 return sq>=28 if sd==0 else sq<4
def gen(B,W,K,side):
 us=B if side==0 else W;them=W if side==0 else B;al=B|W
 caps=[];m=us
 while m:
  sq=(m&-m).bit_length()-1;m&=m-1
  king=(K>>sq)&1;occ=al^(1<<sq)
  def dfs(cur,th,oc,path,cm):
   ay=0
   for d in ((0,1,2,3) if king else (side*2,side*2+1)):
    mid=ST[cur][d];land=JP[cur][d]
    if land<0 or (oc>>land)&1 or not (th>>mid)&1:continue
    ay=1;nth=th^(1<<mid);noc=oc^(1<<mid)
    if not king and cr(side,land):caps.append((path+(land,),cm|(1<<mid),1))
    else:dfs(land,nth,noc,path+(land,),cm|(1<<mid))
   if not ay and cm:caps.append((path,cm,0))
  dfs(sq,them,occ,(sq,),0)
 if caps:return caps
 out=[];m=us
 while m:
  sq=(m&-m).bit_length()-1;m&=m-1
  king=(K>>sq)&1
  for d in ((0,1,2,3) if king else (side*2,side*2+1)):
   to=ST[sq][d]
   if to>=0 and not (al>>to)&1:out.append(((sq,to),0,not king and cr(side,to)))
 return out
def do(B,W,K,side,mv):
 path,cm,cr_=mv;frm,to=path[0],path[-1]
 if side==0:B=B^(1<<frm)^(1<<to);W&=~cm
 else:W=W^(1<<frm)^(1<<to);B&=~cm
 wk=(K>>frm)&1;K&=~cm&~(1<<frm)
 if wk or cr_:K|=1<<to
 return B,W,K,side^1
def ev(B,W,K,side):
 s=100*((B&~K).bit_count()-(W&~K).bit_count())+175*((B&K).bit_count()-(W&K).bit_count())
 s+=15*((W&K&(1|(1<<31))).bit_count()-(B&K&(1|(1<<31))).bit_count())
 for m,sg in((B&~K,1),(W&~K,-1)):
  while m:
   q=(m&-m).bit_length()-1;m&=m-1;r=q>>2
   s+=sg*(3*(r if sg>0 else 7-r)+(6 if r==7*(sg<0) else 0))
 return s if side==0 else -s
MATE=100000;TT={};KL={};ND=[0];BUD=[14000]
class Abort(Exception):pass
def neg(B,W,K,side,dp,a,b,ply,q):
 ND[0]+=1
 if ND[0]>BUD[0]:raise Abort
 if q>=40:return 0
 ms=gen(B,W,K,side)
 if not ms:return -MATE+ply
 cap=ms[0][1]!=0
 if dp<=0 and not cap:return ev(B,W,K,side)
 key=(B,W,K,side,q);hit=TT.get(key);ttm=None
 if hit:
  ttm=hit[3]
  if hit[0]>=dp:
   sc,fl=hit[1],hit[2]
   if fl==0 or (fl==1 and sc>=b) or (fl==2 and sc<=a):return sc
 ms.sort(key=lambda mv:(3,0,0) if ttm is not None and mv[0]==ttm else (2,(mv[1]&K).bit_count()*2+mv[1].bit_count(),len(mv[0])) if mv[1] else (1,0,0) if KL.get(ply)==mv[0] else (0,0,0),reverse=True)
 a0=a;best=-10**9;bm=ms[0][0]
 for mv in ms:
  nB,nW,nK,ns=do(B,W,K,side,mv)
  sc=-neg(nB,nW,nK,ns,dp-1,-b,-a,ply+1,0 if mv[1] else q+1)
  if sc>best:best,bm=sc,mv[0]
  if sc>a:a=sc
  if a>=b:
   if not mv[1]:KL[ply]=mv[0]
   break
 TT[key]=(dp,best,0 if a0<best<b else (1 if best>=b else 2),bm)
 return best
def choose(B,W,K,side,q):
 ms=gen(B,W,K,side)
 if len(ms)==1:return ms[0]
 pc=(B|W).bit_count()
 BUD[0]=14000 if pc>16 else 18000 if pc>8 else 28000
 TT.clear();KL.clear();ND[0]=0
 ms.sort(key=lambda m:(m[1].bit_count(),len(m[0])),reverse=True)
 best=ms[0];d=1
 while d<=32:
  try:
   a=-MATE-1;cur=None
   for mv in ms:
    nB,nW,nK,ns=do(B,W,K,side,mv)
    sc=-neg(nB,nW,nK,ns,d-1,-MATE-1,-a,1,0 if mv[1] else q+1)
    if sc>a:a,cur=sc,mv
   best=cur
   if a>=MATE-100:break
  except Abort:break
  d+=1
 return best
def main():
 hp=os.environ['MAKEFUN_ENV_URL'].split('://')[1].split(':')
 cn=HC(hp[0],int(hp[1]) if len(hp)>1 else 80)
 def post(path,obj):
  cn.request('POST',path,json.dumps(obj))
  r=cn.getresponse();return json.loads(r.read())
 ans=post('/game',{})
 while 1:
  st=ans.get('status')
  if st=='done':break
  if st!='your_move':ans=post('/game',{});continue
  p=ans['position'].split();B=W=K=0
  for i,ch in enumerate(p[0]):
   if ch=='b':B|=1<<i
   elif ch=='B':B|=1<<i;K|=1<<i
   elif ch=='w':W|=1<<i
   elif ch=='W':W|=1<<i;K|=1<<i
  mv=choose(B,W,K,0 if p[1]=='b' else 1,int(p[2]))
  t=''.join(NM[q] for q in mv[0])
  if t not in ans['legal_moves']:t=ans['legal_moves'][0]
  ans=post('/move',{'game':ans['game'],'move':t})
if os.environ.get('MAKEFUN_ENV_URL'):main()
