import json as J,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
O=range(32)
B=30000
M=100000
R=[i//4 for i in O]
F=[(i%4)*2+R[i]%2 for i in O]
def X(r,f):return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 else -1
S=[[]for _ in O]
P=[[]for _ in O]
for i in O:
 r,f=R[i],F[i]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  j=X(r+a,f+b);k=X(r+2*a,f+2*b)
  if j>=0:S[i].append((j,a))
  if k>=0:P[i].append((j,k,a))
N=["abcdefgh"[F[i]]+str(R[i]+1)for i in O]
I={n:i for i,n in enumerate(N)}
A=[R[i]*6+(4 if 2<=F[i]<=5 else -2)+(4 if R[i]==0 else 0)for i in O]
C=[8-abs(R[i]-3)-abs(F[i]-3)for i in O]
E=[0]*160
for i in O:
 E[32+i]=100+A[i];E[64+i]=200+C[i];E[96+i]=-100-A[31-i];E[128+i]=-200-C[31-i]
def L(b):
 s=0
 for i,p in enumerate(b):
  if p:s+=E[p*32+i]
 return s
def q(p,d):
 r=u.Request(U+p,data=J.dumps(d).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as s:return J.load(s)
 except Exception:sys.exit(1)
def c(b,s,d,h,o,t):
 p=b[s];w=1 if d>0 else -1;a=0
 for v,l,g in P[s]:
  if(p==1 or p==3)and g!=w:continue
  y=b[v]
  if y and((y<3)!=(d>0))and b[l]==0:
   a=1;b[l]=p;b[s]=0;b[v]=0
   if(p==1 and R[l]==7)or(p==3 and R[l]==0):t.append((h+(l,),o+((v,y),)))
   else:c(b,l,d,h+(l,),o+((v,y),),t)
   b[s]=p;b[l]=0;b[v]=y
 if not a and o:t.append((h,o))
def g(b,d):
 w=[]
 for s in O:
  p=b[s]
  if p and((p<3)==(d>0)):w.append(s)
 t=[]
 for s in w:c(b,s,d,(s,),(),t)
 if t:return t,1
 y=1 if d>0 else -1
 for s in w:
  p=b[s]
  for j,a in S[s]:
   if b[j]==0 and(p==2 or p==4 or a==y):t.append(((s,j),()))
 return t,0
n=0
T={}
K=[[0,0]for _ in range(128)]
H=[[[0]*32 for _ in O]for _ in range(2)]
Y=0
class Z(Exception):pass
def k():
 global n;n+=1
 if(n&1023)==0 and n>B:raise Z
def D(b,m):
 h,o=m;p=b[h[0]];b[h[0]]=0
 for s,v in o:b[s]=0
 w=p
 if p==1 and R[h[-1]]==7:w=2
 elif p==3 and R[h[-1]]==0:w=4
 b[h[-1]]=w;return p
def Q(b,m,p):
 h,o=m;b[h[-1]]=0
 for s,v in o:b[s]=v
 b[h[0]]=p
def o(b,m,v,d,p):
 def z(x):
  if x==v:return-100000
  h,o=x
  if o:return-1000-sum(3 if y in(2,4)else 1 for _,y in o)*10-len(o)
  s=0;t=b[h[0]]
  if(t==1 and R[h[1]]==7)or(t==3 and R[h[1]]==0):s+=50
  if K[p][0]==x:s+=40
  elif K[p][1]==x:s+=30
  return-(s+H[0 if d>0 else 1][h[0]][h[1]]//64)
 m.sort(key=z);return m
def s(b,d,e,a,f,p,y):
 k()
 if y>=40 or p+Y>=400:return 0
 if e<=0:return w(b,d,a,f,p,y)
 z=(bytes(b),d);t=T.get(z);v=None
 if t and t[0]>=e:
  v=t[3]
  if t[1]==0:return t[2]
  if t[1]==1 and t[2]>=f:return t[2]
  if t[1]==2 and t[2]<=a:return t[2]
 m,j=g(b,d)
 if not m:return-(M-p)
 o(b,m,v,d,p);r=-M;W=None;F=2
 for x in m:
  q=D(b,x);t2=-s(b,-d,e-1,-f,-a,p+1,0 if x[1]else y+1);Q(b,x,q)
  if t2>r:r=t2;W=x
  if t2>a:a=t2;F=0
  if a>=f:
   F=1
   if not j:
    if K[p][0]!=x:K[p][1]=K[p][0];K[p][0]=x
    H[0 if d>0 else 1][x[0][0]][x[0][1]]+=e*e
   break
 if len(T)>200000:T.clear()
 T[z]=(e,F,r,W);return r
def w(b,d,a,f,p,y):
 k()
 if y>=40 or p+Y>=400:return 0
 t=d*L(b)
 if t>=f:return f
 if t>a:a=t
 if p>60:return a
 m,j=g(b,d)
 if not j:return a
 o(b,m,1,d,p)
 for x in m:
  q=D(b,x);t2=-w(b,-d,-f,-a,p+1,0);Q(b,x,q)
  if t2>=f:return f
  if t2>a:a=t2
 return a
def h(b,d,y,l):
 global n
 if len(l)==1:return l[0]
 r=[]
 for _s in l:
  h=tuple(I[_s[i:i+2]]for i in range(0,len(_s),2));o=[]
  for a,c2 in zip(h,h[1:]):
   if abs(R[c2]-R[a])==2:
    v=X((R[a]+R[c2])//2,(F[a]+F[c2])//2);o.append((v,b[v]))
  r.append(((h,tuple(o)),_s))
 z=l[0];n=0
 try:
  for e in range(1,17):
   a=-M;B2=None;C=-M
   for m,s2 in sorted(r,key=lambda x:0 if x[1]==z else 1):
    q=D(b,m);t2=-s(b,-d,e-1,-M,-a,1,0 if m[1]else y+1);Q(b,m,q)
    if t2>C:C=t2;B2=s2
    if t2>a:a=t2
   z=B2
   if C>M-1000:break
 except Z:pass
 return z
while True:
 G=q("/game",{})
 if G["status"]=="done":break
 while G["status"]=="your_move":
  f2=G["position"].split();b=bytearray(32)
  for i,ch in enumerate(f2[0]):b[i]=".bBwW".find(ch)
  Y=G.get("plies",0)
  G=q("/move",{"game":G["game"],"move":h(b,1 if f2[1]=="b" else -1,int(f2[2])if len(f2)>2 else 0,G["legal_moves"])})
