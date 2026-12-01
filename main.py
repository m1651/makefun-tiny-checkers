import os,json,urllib.request as u
A=[];B=[]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1);a=[];b=[]
 for d,e in((-1,-1),(-1,1),(1,-1),(1,1)):
  n=r+d;m=f+e
  if 0<=n<8 and 0<=m<8:
   a.append(n*4+m//2);x=r+2*d;y=f+2*e;b.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
  else:a.append(-1);b.append(-1)
 A.append(tuple(a));B.append(tuple(b))
def C(b,c,s,p,t,o):
 q=b[c];d=(0,1,2,3) if abs(q)==2 else (2,3) if s>0 else (0,1);k=0
 for j in d:
  m=A[c][j];l=B[c][j]
  if m>=0 and l>=0 and b[m]*s<0 and b[l]==0:
   k=1;v=b[m];b[m]=0;b[c]=0;b[l]=q
   if(q==1 and l>=28)or(q==-1 and l<4):o.append((tuple(p+[l]),tuple(t+[m])))
   else:C(b,l,s,p+[l],t+[m],o)
   b[l]=0;b[c]=q;b[m]=v
 if not k and len(p)>1:o.append((tuple(p),tuple(t)))
def F(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:C(b,i,s,[i],[],o)
 return o
def G(b,s):
 o=F(b,s)
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   for j in((0,1,2,3) if abs(p)==2 else (2,3) if s>0 else (0,1)):
    k=A[i][j]
    if k>=0 and b[k]==0:o.append(((i,k),()))
 return o
def P(b,m,s):
 p=m[0];q=b[p[0]];b[p[0]]=0;r=[]
 for c in m[1]:r.append((c,b[c]));b[c]=0
 w=abs(q)==1 and((s>0 and p[-1]>=28)or(s<0 and p[-1]<4))
 b[p[-1]]=2*s if w else q
 return p[0],q,r,w
def U(b,m,z):
 p=m[0];b[p[-1]]=0;b[z[0]]=z[1]
 for c,v in z[2]:b[c]=v
def E(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   r=i//4;f=2*(i%4)+(r&1)
   if abs(p)==1:
    a=r if p>0 else 7-r;v=100+5*a+(3 if 2<=f<=5 else -1)
   else:v=178+2*(7-(abs(2*f-7)+abs(2*r-7))//2)
   t+=v if p>0 else -v
 return t*s
N=[0];T={};K=30000
def Q(b,s,a,e,n):
 N[0]+=1;v=E(b,s)
 if v>=e:return e
 a=max(a,v)
 if n>24:return a
 for m in F(b,s):
  z=P(b,m,s);v=-Q(b,-s,-e,-a,n+1);U(b,m,z)
  if v>=e:return e
  if v>a:a=v
 return a
def S(b,s,d,a,e,n):
 N[0]+=1
 if d<=0:return Q(b,s,a,e,n)
 m=G(b,s)
 if not m:return -10000+n
 k=(tuple(b),s,d);t=T.get(k)
 if t and t in m:m=[t]+[x for x in m if x!=t]
 else:m.sort(key=lambda x:(-len(x[1]),x[0][-1]>=28 if s>0 else x[0][-1]<4),reverse=True)
 w=-100000;y=m[0]
 for x in m:
  z=P(b,x,s);v=-S(b,-s,d-1,-e,-a,n+1);U(b,x,z)
  if v>w:w=v;y=x
  if v>a:a=v
  if a>=e:break
 T[k]=y
 return w
def R(b,s):
 m=G(b,s)
 if len(m)==1:return m[0]
 T.clear();N[0]=0;y=m[0]
 for d in range(1,13):
  a=-100000
  for x in m:
   z=P(b,x,s);v=-S(b,-s,d-1,-100000,-a,1);U(b,x,z)
   if v>a:a=v;y=x
  m=[y]+[x for x in m if x!=y]
  if N[0]>K:break
 return y
def J(o,p):
 q=u.Request(V+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with u.urlopen(q) as r:return json.load(r)
V=os.environ.get('MAKEFUN_ENV_URL','')
if V:
 while 1:
  g=J({},'/game')
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   z=g['position'].split();b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c] for c in z[0]];s=1 if z[1]=='b' else -1
   m=R(b,s);n=''.join(chr(97+2*(i%4)+(i//4&1))+str(i//4+1) for i in m[0]) if m else g['legal_moves'][0]
   if n not in g.get('legal_moves',[n]):n=g['legal_moves'][0]
   g=J({'game':g['game'],'move':n},'/move')
