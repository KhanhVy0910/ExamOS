"""Kiểm 33 bài luyện code của Antigravity: chạy lời giải độc lập (vét cạn khi được) trên từng test đã cho."""
import json,itertools as X,heapq,collections as C
from build_lessons import SRC
I=lambda s:list(map(int,s.split()));J=lambda a,s=' ':s.join(map(str,a))
S={}
def sol(k):
    def d(f):S['TTUD-'+k]=f;return f
    return d
S['TTUD-CH01-01']=lambda t:sum(I(t))
@sol('CH01-02')
def f(t):
    s=t.strip()
    while 1:
        z=s.replace('()','').replace('[]','').replace('{}','')
        if z==s:break
        s=z
    return 'NO' if s else 'YES'
@sol('CH01-03')
def f(t):v=t.split();k=int(v[1]);return J((f'{w} {c}' for w,c in sorted(C.Counter(v[2:]).items(),key=lambda x:(-x[1],x[0]))[:k]),'\n')
@sol('CH02-01')
def f(t):v=I(t);n=v[0];a=v[1:n+1];z=v[n+2:];return J((sum(a[l-1:r]) for l,r in zip(z[::2],z[1::2])),'\n')
@sol('CH02-02')
def f(t):
    L=[I(l) for l in t.split('\n')];n=L[0][0];return J((sum(sum(r[b-1:d]) for r in L[a:c+1]) for a,b,c,d in L[n+2:]),'\n')
@sol('CH02-03')
def f(t):v=I(t);return sum(x+y==v[1] for x,y in X.combinations(v[2:],2))
@sol('CH02-04')
def f(t):v=I(t);a=v[2:];return max([j-i for i in range(len(a)) for j in range(i+1,len(a)+1) if sum(a[i:j])<=v[1]],default=0)
@sol('CH02-05')
def f(t):v=I(t);n=v[0];a=v[1:n+1];z=v[n+2:];return J((min(range(l,r+1),key=lambda k:(a[k],k)) for l,r in zip(z[::2],z[1::2])),'\n')
@sol('CH02-06')
def f(t):
    L=t.split('\n');a=[0]+I(L[1]);o=[]
    for l in L[3:]:
        c,i,j=l.split();i=int(i);j=int(j)
        if c=='update':a[i]=j
        else:o.append(max(a[i:j+1]))
    return J(o,'\n')
@sol('CH03-01')
def f(t):
    n=int(t);o=[J(p) for p in X.permutations(range(1,n+1)) if all(abs(a-b)!=1 for a,b in zip(p,p[1:]))];return J(o,'\n') or 'NONE'
@sol('CH03-02')
def f(t):
    n=int(t)
    def g(r,c,a,b):return 1 if r==n else sum(g(r+1,c|1<<i,a|1<<(r+i),b|1<<(r-i+n)) for i in range(n) if not(c>>i&1 or a>>(r+i)&1 or b>>(r-i+n)&1))
    return g(0,0,0,0)
@sol('CH03-03')
def f(t):
    v=I(t);n=v[0];c=[v[1+i*n:1+i*n+n] for i in range(n)];return min(sum(c[a][b] for a,b in zip((0,)+p,p+(0,))) for p in X.permutations(range(1,n)))
@sol('CH04A-01')
def f(t):
    v=I(t);E=sorted((b,a) for a,b in zip(v[1::2],v[2::2]));c=0;l=-1
    for b,a in E:
        if a>=l:c+=1;l=b
    return c
@sol('CH04A-02')
def f(t):
    v=I(t);h=[]
    for d,p in sorted(zip(v[1::2],v[2::2])):
        heapq.heappush(h,p)
        if len(h)>d:heapq.heappop(h)
    return sum(h)
@sol('CH04A-03')
def f(t):
    h=I(t)[1:];heapq.heapify(h);c=0
    while len(h)>1:x=heapq.heappop(h)+heapq.heappop(h);c+=x;heapq.heappush(h,x)
    return c
S['TTUD-CH04B-01']=lambda t:pow(*I(t))
@sol('CH04B-02')
def f(t):a=I(t)[1:];return sum(x>y for x,y in X.combinations(a,2))
@sol('CH04B-03')
def f(t):a=I(t)[1:];return max(sum(a[i:j]) for i in range(len(a)) for j in range(i+1,len(a)+1))
@sol('CH04C-01')
def f(t):
    v=I(t);n,W=v[:2];d={0:0}
    for w,c in zip(v[2::2],v[3::2]):
        for a,b in list(d.items()):
            if a+w<=W:d[a+w]=max(d.get(a+w,0),b+c)
    return max(d.values())
@sol('CH04C-02')
def f(t):
    a=I(t)[1:];L=[]
    for i,x in enumerate(a):L.append(1+max([L[j] for j in range(i) if a[j]<x],default=0))
    return max(L)
@sol('CH04C-03')
def f(t):
    x,y=t.split();p=[0]*(len(y)+1)
    for a in x:
        q=[0]
        for j,b in enumerate(y):q.append(p[j]+1 if a==b else max(p[j+1],q[-1]))
        p=q
    return p[-1]
@sol('CH04C-04')
def f(t):
    v=I(t);x=v[1];D=v[2:];s={0};k=0;seen={0}
    while s:
        if x in s:return k
        s={a+d for a in s for d in D if a+d<=x}-seen;seen|=s;k+=1
    return -1
@sol('CH05A-01')
def f(t):
    g=t.split('\n')[1:];P={(i,j):c for i,r in enumerate(g) for j,c in enumerate(r.strip())};s=next(k for k,c in P.items() if c=='S');d={s:0};q=[s]
    for a,b in q:
        if P[a,b]=='T':return d[a,b]
        for z in((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
            if P.get(z,'#')!='#' and z not in d:d[z]=d[a,b]+1;q.append(z)
    return -1
def uf(n):
    p=list(range(n+1))
    def f(x):
        while p[x]!=x:x=p[x]
        return x
    return p,f
@sol('CH05A-02')
def f(t):
    v=I(t);n,m=v[:2];p,f=uf(n);c=n
    for a,b in zip(v[2::2],v[3::2]):
        if f(a)!=f(b):p[f(a)]=f(b);c-=1
    return f"{c} {'YES' if m>n-c else 'NO'}"
@sol('CH05A-03')
def f(t):
    v=I(t);n,m,s=v[:3];d=[10**18]*(n+1);d[s]=0
    for _ in range(n):
        for i in range(m):a,b,w=v[3+3*i:6+3*i];d[b]=min(d[b],d[a]+w)
    return J(x if x<10**17 else -1 for x in d[1:])
@sol('CH05A-04')
def f(t):
    v=I(t);n,m=v[:2];p,f=uf(n);c=n;s=0
    for w,a,b in sorted((v[4+3*i],v[2+3*i],v[3+3*i]) for i in range(m)):
        if f(a)!=f(b):p[f(a)]=f(b);c-=1;s+=w
    return s if c==1 else -1
@sol('CH05B-01')
def f(t):
    v=I(t);n,m,s,e=v[:4];E=[v[4+3*i:7+3*i] for i in range(m)];o=[x for x in range(1,n+1) if x not in(s,e)];return min(sum(w for a,b,w in E if a in Z and b not in Z) for k in range(1<<len(o)) for Z in [{s}|{x for i,x in enumerate(o) if k>>i&1}])
@sol('CH05B-02')
def f(t):
    v=I(t);n=v[0];E=C.defaultdict(set)
    for a,b in zip(v[3::2],v[4::2]):E[a].add(b)
    def g(i,u):return 0 if i>n else max([g(i+1,u)]+[1+g(i+1,u|{b}) for b in E[i] if b not in u])
    return g(1,frozenset())
cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
@sol('CH06-01')
def f(t):
    v=I(t);p=sorted(set(zip(v[1::2],v[2::2])));h=[]
    for q in(p,p[::-1]):
        k=[]
        for x in q:
            while len(k)>1 and cr(k[-2],k[-1],x)<=0:k.pop()
            k.append(x)
        h+=k[:-1]
    i=min(range(len(h)),key=lambda i:(h[i][1],h[i][0]));h=h[i:]+h[:i];return J([len(h),sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(h,h[1:]+h[:1]))]+[J(x) for x in h],'\n')
@sol('CH06-02')
def f(t):
    v=I(t);n=v[0];p=list(zip(v[1:1+2*n:2],v[2:2+2*n:2]));q=v[2+2*n:];o=[]
    for x in zip(q[::2],q[1::2]):m=min(cr(a,b,x) for a,b in zip(p,p[1:]+p[:1]));o.append('INSIDE' if m>0 else 'BOUNDARY' if m==0 else 'OUTSIDE')
    return J(o,'\n')
@sol('CH07-01')
def f(t):a,b=t.split();return J(i+1 for i in range(len(a)) if a[i:].startswith(b)) or -1
@sol('CH07-02')
def f(t):v=t.split();n=int(v[0]);return J((sum(w.startswith(p) for w in v[1:n+1]) for p in v[n+2:]),'\n')
@sol('CH07-03')
def f(t):s=t.strip();return next(k for k in range(1,len(s)+1) if (s[:k]*len(s))[:len(s)]==s)
nz=lambda s:'\n'.join(' '.join(l.split()) for l in str(s).strip().splitlines())
D=json.load(open(SRC+'/luyen-code/problems-index.json',encoding='utf8'));D=D if isinstance(D,list) else D['problems'];ok=0
if __name__=='__main__':
    for p in D:
        for x in p['tests']:
            if p['id'] not in S:continue
            y=nz(S[p['id']](x['input']))
            if y==nz(x['output']):ok+=1
            else:print('LỆCH',p['id'],x,'→',y)
    print('khớp',ok,'chưa kiểm:',[p['id'] for p in D if p['id'] not in S])
