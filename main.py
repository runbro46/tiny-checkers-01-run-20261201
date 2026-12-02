import json,os,urllib.request as u
E=os.getenv("MAKEFUN_ENV_URL")
def P(p,b):
 r=u.Request(E+p,json.dumps(b).encode(),{"Content-Type":"application/json"})
 with u.urlopen(r) as x:return json.load(x)
DR=(1,1,-1,-1);DF=(-1,1,-1,1);ST=[-1]*128;JU=[-1]*128
CR=(0xF0000000,15);AD=(0,0,2,4,7,11,16,0);MN=[0]*32;KG=[0]*32
for s in range(32):
 r=s>>2;f=s%4*2+r%2
 for d in range(4):
  a,b=r+DR[d],f+DF[d]
  if 0<=a<8 and 0<=b<8:ST[s*4+d]=a*4+b//2
  a,b=a+DR[d],b+DF[d]
  if 0<=a<8 and 0<=b<8:JU[s*4+d]=a*4+b//2
 m=AD[r]
 m+=3*(1<r<6 and 1<f<6)
 m-=f in(0,7)
 m+=(r==0)*(8*(f in(2,6))+4*(f==4))
 MN[s]=m;KG[s]=3*(min(f,7-f)+min(r,7-r))-6
MA=100000;TT=[0]*(1<<16);KI=[0]*256;HI=[0]*2048;ND=[0];LM=[0]
class Z(Exception):pass
def A(x,p):return x-p*(x>99872)+p*(x<-99872)
def J(s,q,kg,f,l,oc,th,tk,mv,cr):
 a=0
 for d in range(f,l+1):
  n=JU[q*4+d];m=ST[q*4+d]
  if n<0 or oc>>n&1 or not th>>m&1:continue
  a=1;t=tk|1<<m
  if not kg and cr>>n&1:mv.append((s,n,t,1))
  else:J(s,n,kg,f,l,oc^1<<m,th^1<<m,t,mv,cr)
 if not a and tk:mv.append((s,q,tk,0))
def G(b,w,k,sd):
 us,th=((b,w),(w,b))[sd];oc=b|w;cr=CR[sd];f=2*sd;mv=[]
 m=us
 while m:
  t=m&-m;q=t.bit_length()-1;m^=t;kg=k>>q&1
  J(q,q,kg,f*(not kg),(f+1)|2*kg,oc^t,th,0,mv,cr)
 if mv:return mv
 m=us
 while m:
  t=m&-m;q=t.bit_length()-1;m^=t;kg=k>>q&1
  for d in range(f*(not kg),max(f+2,4*kg)):
   n=ST[q*4+d]
   if n>=0 and not oc>>n&1:mv.append((q,n,0,(cr>>n&1)*(not kg)))
 return mv
def V(b,w,k,sd):
 a=p=0
 for x,s in((b,1),(w,-1)):
  m=x
  while m:
   t=m&-m;q=t.bit_length()-1;m^=t;z=q^31*(s<0)
   if k>>q&1:a+=130*s;p+=KG[z]*s
   else:a+=100*s;p+=MN[z]*s
 a+=p+int(a*(24-(b|w).bit_count())/96)
 return a*(1-2*sd)
def MK(b,w,k,sd,f,t,tk,cr):
 nb,nw=((b^1<<f)|1<<t,w&~tk)if sd==0 else(b&~tk,(w^1<<f)|1<<t)
 nk=(k&~tk)^((1<<t)*((k>>f&1)|cr)|(1<<f)*(k>>f&1))
 return nb,nw,nk
def S(b,w,k,sd,d,al,be,q,gp,pl):
 ND[0]+=1
 if ND[0]>=LM[0]>0:raise Z
 if q>=40 or gp>=400:return 0
 mv=G(b,w,k,sd)
 if not mv:return -MA+pl
 if pl>=128 or d<=0 and mv[0][2]==0:return V(b,w,k,sd)
 if d<0:d=0
 c=400-gp;ky=b|w<<32|k<<64|sd<<96|q<<97|c*(c<129)<<104
 i=ky&65535;e=TT[i];tm=None
 if e and e[0]==ky:
  if e[2]>=d:
   s=A(e[1],pl)
   if e[3]<2 or e[3]==2 and s>=be or e[3]==3 and s<=al:return s
  tm=(e[4],e[5])
 sc=[]
 for f,t,tk,cr in mv:
  m=f|t<<5|cr<<10
  if tm and m==tm[0] and tk==tm[1]:s=6000000
  elif tk:s=5000000+tk.bit_count()*100+(tk&k).bit_count()*50+10*cr
  elif cr:s=4000000
  elif m==KI[pl*2]:s=3000001
  elif m==KI[pl*2+1]:s=3000000
  else:s=HI[sd*1024+(m&1023)]
  sc.append((-s,f,t,tk,cr,m))
 sc.sort();a0=al;bs=-MA-1
 for _,f,t,tk,cr,m in sc:
  nb,nw,nk=MK(b,w,k,sd,f,t,tk,cr)
  v=-S(nb,nw,nk,1-sd,d-1,-be,-al,(q+1)*(not tk),gp+1,pl+1)
  if v>bs:bs=v;bm=m;bc=tk
  if v>al:al=v
  if al>=be:
   if not tk and not cr:
    if KI[pl*2]!=bm:KI[pl*2+1],KI[pl*2]=KI[pl*2],bm
    HI[sd*1024+(bm&1023)]+=d*d+1
   break
 fl=3 if bs<=a0 else 2 if bs>=be else 1
 TT[i]=(ky,A(bs,pl),d,fl,bm,bc)
 return bs
def R(b,w,k,sd,q,gp):
 mv=G(b,w,k,sd)
 if len(mv)==1:return mv[0]
 od=[(0,*m) for m in mv]
 for d in range(1,33):
  LM[0]=8000*(d>1);ND[0]=0;al=-MA-1;rc=[]
  try:
   for _,f,t,tk,cr in od:
    nb,nw,nk=MK(b,w,k,sd,f,t,tk,cr)
    v=-S(nb,nw,nk,1-sd,d-1,-MA-1,-al,(q+1)*(not tk),gp+1,1)
    rc.append((v,f,t,tk,cr))
    if v>al:al=v
  except Z:break
  rc.sort(key=lambda x:-x[0]);od=rc
  if rc[0][0]>=99872:break
 return od[0][1:]
def C(s):
 a=[]
 for x,y in zip(s[::2],s[1::2]):a.append((int(y)-1)*4+(ord(x)-97)//2)
 tk=0
 for u,v in zip(a,a[1:]):
  r1=u>>2;r2=v>>2
  if r2-r1 in(2,-2):
   f1=(u&3)*2+(r1&1);f2=(v&3)*2+(r2&1)
   tk|=1<<((r1+r2)//2*4+((f1+f2)//2>>1))
 return a[0],a[-1],tk
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  pos,side,qq=g["position"].split()
  b=w=k=0
  for i,ch in enumerate(pos):
   if ch in"bB":b|=1<<i
   elif ch in"wW":w|=1<<i
   if ch in"BW":k|=1<<i
  sd=side!="b"
  mv=R(b,w,k,sd,int(qq),int(g["plies"]))
  L=g["legal_moves"]
  best=next((s for s in L if C(s)==mv[:3]),L[0])
  g=P("/move",{"game":g["game"],"move":best})
