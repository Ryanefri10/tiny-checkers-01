import json,os
from urllib.request import Request,urlopen
U=os.environ['MAKEFUN_ENV_URL']
S=[];J=[];M=[];K=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b;S.append(x*4+(y>>1) if 0<=x<8 and 0<=y<8 else -1)
  x,y=r+2*a,f+2*b;J.append(x*4+(y>>1) if 0<=x<8 and 0<=y<8 else -1)
 v=[0,1,3,6,10,15,22,0][r]+(2<=r<=5 and 2<=f<=5)*3-(f in(0,7))*2
 if r==0:v+=(f in(2,6))*6+(f==4)*3
 M.append(v);K.append(3*(min(f,7-f)+min(r,7-r))-6)
A=100000;N=[0];L=[0];B=[0];T={};C=[0]*256;H=[0]*2048;X=4294967295;DR=[(0,1),(2,3),(0,1,2,3),(0,1,2,3)]
def P(p,b):
 with urlopen(Request(U+p,data=json.dumps(b).encode())) as r:return json.load(r)
def W(a,s,k,o,t,n,x,z,y):
 j=0
 for q in y:
  l=J[a*4+q]
  if l<0 or(o>>l)&1:continue
  m=S[a*4+q]
  if not(t>>m)&1:continue
  j=1;v=n|(1<<m);c=not k and((s==0 and l>=28)or(s==1 and l<4))
  if c:x.append(z|(l<<5)|(v<<10)|(1<<42))
  else:W(l,s,k,o&~(1<<m),t&~(1<<m),v,x,z,y)
 if not j and n:x.append(z|(a<<5)|(n<<10))
def G(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;x=[]
 m=u
 while m:
  q=m&-m;a=q.bit_length()-1;m^=q;W(a,s,(k>>a)&1,o^(1<<a),t,0,x,a,DR[((k>>a)&1)*2+s])
 if x:return list(dict.fromkeys(x))
 m=u
 while m:
  q=m&-m;a=q.bit_length()-1;m^=q
  for d in DR[((k>>a)&1)*2+s]:
   v=S[a*4+d]
   if v>=0 and not(o>>v)&1:x.append(a|(v<<5)|(1<<42) if not(k>>a)&1 and((s==0 and v>=28)or(s==1 and v<4))else a|(v<<5))
 return x
def V(b,w,k,s,m,q):
 f=m&31;t=(m>>5)&31;c=(m>>10)&X;r=(m>>42)&1
 if s==0:w&=~c;b=b&~(1<<f)|(1<<t)
 else:b&=~c;w=w&~(1<<f)|(1<<t)
 k&=~c
 if(k>>f)&1:k=k&~(1<<f)|(1<<t)
 elif r:k|=1<<t
 return b,w,k,s^1,0 if c else q+1
def E(b,w,k,s):
 v=0;a=0;m=b|w
 while m:
  q=m&-m;p=q.bit_length()-1;m^=q;z=1 if(b>>p)&1 else-1
  if(k>>p)&1:a+=300*z;v+=z*(300+K[p if z>0 else 31-p])
  else:a+=100*z;v+=z*(100+M[p if z>0 else 31-p])
 v+=int(a*(24-(b|w).bit_count())/96)
 return v if s==0 else-v
def F(b,w,k,s,q,d,a,e,p,g):
 N[0]+=1
 if L[0] and N[0]>=L[0]:B[0]=1;return 0
 if q>=40:return 0
 y=G(b,w,k,s)
 if not y:return-A+p
 if g>=400:return 0
 if p>=128 or(d<=0 and not((y[0]>>10)&X)):return E(b,w,k,s)
 z=b|(w<<32)|(k<<64)|(s<<96)|(q<<97);o=T.get(z);t=-1
 if o and o[1]>=d:
  v=o[0]
  if o[2]==1 or(o[2]==2 and v>=e)or(o[2]==3 and v<=a):return v
  t=o[3]
 def n(m):
  if m==t:return 1<<40
  c=(m>>10)&X
  if c:return(1<<30)+c.bit_count()*16+(c&k).bit_count()*32+((m>>42)&1)
  if m>>42:return 1<<29
  if m==C[p*2] or m==C[p*2+1]:return 1<<28
  return H[s*1024+(m&1023)]
 y.sort(key=n,reverse=True);a0=a;h=-A-1;j=y[0];i=-e
 for m in y:
  v=-F(*V(b,w,k,s,m,q),d-1,i,-a,p+1,g+1)
  if i!=-e and v>a and v<e:v=-F(*V(b,w,k,s,m,q),d-1,-e,-a,p+1,g+1)
  i=-a-1
  if B[0]:return 0
  if v>h:h=v;j=m
  if v>a:a=v
  if a>=e:
   if m<1024:
    if C[p*2]!=m:C[p*2+1]=C[p*2];C[p*2]=m
    H[s*1024+(m&1023)]+=d*d+1
   break
 T[z]=(h,d,1 if h>a0 and h<e else 2 if h>=e else 3,j)
 return h
def R(b,w,k,s,q,g):
 y=G(b,w,k,s)
 if len(y)==1:return y[0]
 n=(b|w).bit_count();u=(12000,6000,3000)[(n>=12)+(n>=18)]
 o=[(m,0) for m in y];j=y[0]
 for d in range(1,13):
  N[0]=0;L[0]=0 if d==1 else u;B[0]=0;a=-A-1
  for i,(m,_) in enumerate(o):
   v=-F(*V(b,w,k,s,m,q),d-1,-A-1,-a,1,g+1)
   if B[0]:break
   o[i]=(m,v)
   if v>a:a=v
  if B[0]:break
  o.sort(key=lambda x:-x[1]);j,c=o[0]
  if c>=A-200:break
 return j
def Y(x):
 b=w=k=0
 for i,c in enumerate(x):
  v='bBwW'.find(c)
  if v>=0:
   if v<2:b|=1<<i
   else:w|=1<<i
   if v&1:k|=1<<i
 return b,w,k
def Q(m):
 p=[(ord(m[i+1])-49)*4+((ord(m[i])-97)>>1) for i in range(0,len(m),2)];c=0
 for a,b in zip(p,p[1:]):
  if abs((a>>2)-(b>>2))==2:
   for d in range(4):
    if J[a*4+d]==b:c|=1<<S[a*4+d]
 return p[0]|(p[-1]<<5)|(c<<10)
while True:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  if not g['legal_moves']:break
  t=g['position'].split();b,w,k=Y(t[0]);m=R(b,w,k,0 if t[1]=='b' else 1,int(t[2]),g['plies'])
  z=None
  for v in g['legal_moves']:
   if Q(v)==m&(1<<42)-1:z=v;break
  g=P('/move',{'game':g['game'],'move':z or g['legal_moves'][0]})
