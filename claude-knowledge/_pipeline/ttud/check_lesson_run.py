"""Chạy các khối mã bài học chưa được refs.py dùng tới, trên test của 33 bài Antigravity. Dùng: python check_lesson_run.py <thư mục tạm>"""
import re,glob,os,sys,json,subprocess
from concurrent.futures import ThreadPoolExecutor
from build_lessons import OUT,SRC
T=sys.argv[1];os.makedirs(T,exist_ok=True);BL={}
for f in glob.glob(OUT+'/*.md'):
    for k,b in enumerate(re.findall(r'^```cpp\n(.*?)^```',open(f,encoding='utf8').read(),re.S|re.M)): BL[f"{os.path.basename(f).split('-')[0]}_{k}"]=re.sub(r'^#include.*$|^using namespace std;','',b,flags=re.M)
V='int n;cin>>n;vector<ll>v(n);for(auto&x:v)cin>>x;'
M=[('CH02-01','ch02_0','int n,q;cin>>n;vector<ll>a(n+1);for(int i=1;i<=n;i++)cin>>a[i];auto S=buildPrefix1D(a,n);cin>>q;while(q--){int i,j;cin>>i>>j;cout<<query1D(S,i,j)<<"\\n";}'),
('CH02-03','ch02_1','int n,Q;cin>>n>>Q;vector<int>a(n+1);for(int i=1;i<=n;i++)cin>>a[i];cout<<countPairs(a,n,Q);'),
('CH02-04','ch02_1','int n;ll Q;cin>>n>>Q;vector<ll>a(n+1);for(int i=1;i<=n;i++)cin>>a[i];cout<<longestSubarrayLeQ(a,n,Q);'),
('CH02-05','ch02_2','int n,q;cin>>n;for(int i=0;i<n;i++)cin>>a[i];preprocessing(n);cin>>q;while(q--){int i,j;cin>>i>>j;cout<<RMQ(i,j)<<"\\n";}'),
('CH02-06','ch02_3','cin>>N;for(int i=1;i<=N;i++)cin>>a[i];build(1,1,N);int q;cin>>q;while(q--){string c;ll i,j;cin>>c>>i>>j;if(c=="update")update(1,1,N,i,j);else cout<<getMax(1,1,N,i,j)<<"\\n";}'),
('CH03-01','ch03_0','cin>>nPerm;vector<vector<int>>r;TryPerm(1,r);bool any=0;for(auto&p:r){bool ok=1;for(size_t i=1;i<p.size();i++)ok&=abs(p[i]-p[i-1])!=1;if(ok){any=1;for(int x:p)cout<<x<<" ";cout<<"\\n";}}if(!any)cout<<"NONE";'),
('CH03-03','ch04c_5','cin>>n;for(int i=0;i<n;i++)for(int j=0;j<n;j++)cin>>C[i][j];memset(dpTSP,-1,sizeof dpTSP);cout<<TSP(0,1);'),
('CH04A-01','ch04a_0','int n;cin>>n;vector<Job>v(n);for(auto&x:v)cin>>x.s>>x.f;cout<<intervalScheduling(v);'),
('CH04B-01','ch04b_3','ll x,n,m;cin>>x>>n>>m;cout<<binPow(x,n,m);'),
('CH04B-02','ch04b_1',V+'for(int i=0;i<n;i++)A[i]=v[i];cout<<MergeSort(0,n-1);'),
('CH04B-03','ch04b_0',V+'for(int i=0;i<n;i++)a[i]=v[i];cout<<SubSeqMax(0,n-1);'),
('CH04C-02','ch04c_3',V+'cout<<lisFast(v);'),
('CH04C-02','ch04c_2',V+'memset(dpLIS,-1,sizeof dpLIS);int b=0;for(int i=1;i<=n;i++)arr[i]=v[i-1];for(int i=1;i<=n;i++)b=max(b,LIS(i));cout<<b;'),
('CH04C-04','ch04c_1','int n,x;cin>>n>>x;for(int i=1;i<=n;i++)cin>>D[i];memset(dpCoin,-1,sizeof dpCoin);int r=MinCoin(n,x);cout<<(r>=INF?-1:r);'),
('CH05A-03','ch05a_4','int n,m,s;cin>>n>>m>>s;vector<vector<pair<int,ll>>>g(n+1);while(m--){int a,b;ll w;cin>>a>>b>>w;g[a].push_back({b,w});}auto d=dijkstra(n,g,s);for(int i=1;i<=n;i++)cout<<(d[i]==LLONG_MAX?-1:d[i])<<" ";'),
('CH05A-04','ch05a_4','int n,m;cin>>n>>m;vector<array<ll,3>>e(m);for(auto&x:e)cin>>x[1]>>x[2]>>x[0];cout<<kruskal(n,e);'),
('CH05B-01','ch05b_0','int s,t;cin>>n>>m>>s>>t;while(m--){int a,b;ll c;cin>>a>>b>>c;addEdge(a,b,c);}cout<<edmondsKarp(s,t);'),
('CH05B-02','ch05b_2','int k;cin>>nL>>nR>>k;while(k--){int a,b;cin>>a>>b;adjL[a].push_back(b);}cout<<maxMatching();'),
('CH06-01','ch06_0 ch06_1','int n;cin>>n;vector<Point>p(n);for(auto&x:p)cin>>x.x>>x.y;auto h=convexHull(p);cout<<h.size()<<"\\n"<<polygonArea2(h)<<"\\n";for(auto&x:h)cout<<x.x<<" "<<x.y<<"\\n";'),
('CH06-02','ch06_0 ch06_1','int n,q;cin>>n;vector<Point>p(n);for(auto&x:p)cin>>x.x>>x.y;cin>>q;while(q--){Point t;cin>>t.x>>t.y;bool b=0;for(int i=0;i<n;i++)b|=onSegment(p[i],p[(i+1)%n],t);cout<<(pointInConvex(p,t)?(b?"BOUNDARY\\n":"INSIDE\\n"):"OUTSIDE\\n");}')]
for b,i in(('ch07_2','kmpSearch'),('ch07_0','boyerMoore'),('ch07_1','rabinKarp')): M.append(('CH07-01',b,f'string T,P;cin>>T>>P;auto r={i}(P,T);if(r.empty())cout<<-1;for(int x:r)cout<<x+{0 if i[0]=="k" else 1}<<" ";'))
D=json.load(open(SRC+'/luyen-code/problems-index.json',encoding='utf8'));D={p['id'][5:]:p['tests'] for p in (D if isinstance(D,list) else D['problems'])}
def go(x):
    i,u,m=x;p=f"{T}/{i}_{u.split()[-1]}";open(p+'.cpp','w',encoding='utf8').write('#include <bits/stdc++.h>\nusing namespace std;typedef long long ll;\n'+'\n'.join(BL[k] for k in u.split())+'\nint main(){'+m+'}\n')
    r=subprocess.run(['g++','-std=c++17','-O1','-Wl,--stack,268435456','-o',p+'.exe',p+'.cpp'],capture_output=True,text=True,encoding='utf8')
    if r.returncode:return x[:2],r.stderr[:400]
    return x[:2],[(t['input'],t['output'],o.stdout,o.returncode) for t in D[i] for o in [subprocess.run([p+'.exe'],input=t['input']+'\n',capture_output=True,text=True,timeout=10)] if o.stdout.split()!=t['output'].split()]
with ThreadPoolExecutor(6) as e:
    n=0
    for k,b in e.map(go,M):
        if b:print('LỖI',k,str(b)[:500])
        else:n+=1
print('đạt',n,'/',len(M))
