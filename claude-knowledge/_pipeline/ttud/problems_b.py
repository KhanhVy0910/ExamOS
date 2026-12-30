"""Bài luyện code mới, chương 5-8."""
from problems_a import P,B,J,I,ab
from itertools import permutations,combinations
import sys;sys.setrecursionlimit(10000)
def graph(r,n,m,multi=False,extra=''):
    E=[]
    while len(E)<m:
        a,b=r.randint(1,n),r.randint(1,n)
        if a==b or (not multi and ((a,b) in E)):
            if n==1 or len(E)>=n*(n-1):break
            continue
        E.append((a,b))
    return E
def und(r,n,m,multi):
    S=[(a,b) for a in range(1,n+1) for b in range(a+1,n+1)]
    return [r.choice(S) for _ in range(m)] if multi and S else r.sample(S,min(m,len(S)))
def comps(n,E,skipv=0):
    p=list(range(n+1))
    def f(x):
        while p[x]!=x:x=p[x]
        return x
    for a,b in E:
        if skipv not in(a,b):p[f(a)]=f(b)
    return len({f(i) for i in range(1,n+1) if i!=skipv})
def rd(t):
    v=I(t);n,m=v[:2];return n,[(v[2+2*i],v[3+2*i]) for i in range(m)]
fmt=lambda n,E:J([f'{n} {len(E)}']+[J(e) for e in E],'\n')

# ---------- Chương 5a
def s(t):
    n,E=rd(t);g=[[] for _ in range(n+1)]
    for a,b in E:g[a].append(b)
    for x in g:x.sort()
    tin=[0]*(n+1);out=[0]*(n+1);T=0;c=[0]*4
    def d(u):
        nonlocal T
        T+=1;tin[u]=T
        for v in g[u]:
            if not tin[v]:c[0]+=1;d(v)
            elif not out[v]:c[1]+=1
            elif tin[u]<tin[v]:c[2]+=1
            else:c[3]+=1
        T+=1;out[u]=T
    for i in range(1,n+1):
        if not tin[i]:d(i)
    return J(c)
P('CH05A-05','Đếm bốn loại cạnh DFS','DFS – phân loại cạnh','Trung bình','W10 s34–35','''
Cho đồ thị có hướng không có khuyên, không có cung lặp. Chạy DFS đệ quy, xét đỉnh xuất phát theo thứ tự `1, 2, ..., n` (bỏ qua đỉnh đã thăm) và xét các đỉnh kề theo thứ tự **tăng dần**.

Đếm số cạnh cây, cạnh ngược, cạnh xuôi, cạnh vòng.''','- Dòng 1: hai số nguyên `n` và `m`.\n- `m` dòng tiếp theo: cung `u v`.','Một dòng gồm bốn số: số cạnh cây, cạnh ngược, cạnh xuôi, cạnh vòng.','- `1 ≤ n ≤ 10^4`, `0 ≤ m ≤ 10^5`\n- `1 ≤ u, v ≤ n`, `u ≠ v`',
['5 6\n1 2\n1 4\n2 3\n1 3\n4 5\n5 1','3 3\n1 2\n1 3\n3 2','3 0'],lambda r,b:(lambda n:fmt(n,graph(r,n,min(n*(n-1),r.randint(14,20) if b else r.randint(0,8)))))(9 if b else r.randint(1,5)),s)

def s(t):
    n,E=rd(t);c=comps(n,E);o=sorted(tuple(sorted(e)) for i,e in enumerate(E) if comps(n,E[:i]+E[i+1:])>c);return J([len(o)]+[J(e) for e in o],'\n')
P('CH05A-06','Tìm cạnh cầu','DFS – cạnh cầu (Num, Low)','Khó','W10 s39–42','''
Cho đồ thị vô hướng, có thể không liên thông và có thể có **nhiều cạnh song song** giữa hai đỉnh. Tìm mọi cạnh cầu, tức là cạnh mà khi bỏ đi thì số thành phần liên thông tăng lên.''','- Dòng 1: hai số nguyên `n` và `m`.\n- `m` dòng tiếp theo: cạnh `u v`.','- Dòng 1: số cạnh cầu.\n- Mỗi dòng tiếp theo: một cầu `u v` với `u < v`, sắp tăng theo `u` rồi theo `v`.','- `1 ≤ n ≤ 10^5`, `0 ≤ m ≤ 2 × 10^5`\n- `1 ≤ u, v ≤ n`, `u ≠ v`',
['7 8\n1 2\n2 3\n3 1\n2 4\n4 5\n5 6\n6 4\n4 7','4 3\n1 2\n2 1\n3 4','5 5\n1 2\n2 3\n3 4\n4 5\n5 1'],lambda r,b:(lambda n:fmt(n,und(r,n,r.randint(12,15) if b else r.randint(0,7),True)))(12 if b else r.randint(2,6)),s)

def s(t):
    n,E=rd(t);c=comps(n,E);deg={x for e in E for x in e};o=[v for v in range(1,n+1) if v in deg and comps(n,E,v)>c];return f"{len(o)}\n{J(o)}" if o else '0'
P('CH05A-07','Tìm đỉnh khớp','DFS – đỉnh khớp (Num, Low)','Khó','W10 s43–45','''
Cho đồ thị vô hướng đơn, có thể không liên thông. Tìm mọi đỉnh khớp, tức là đỉnh mà khi bỏ đỉnh đó cùng các cạnh kề với nó thì số thành phần liên thông tăng lên.''','- Dòng 1: hai số nguyên `n` và `m`.\n- `m` dòng tiếp theo: cạnh `u v`.','- Dòng 1: số đỉnh khớp.\n- Dòng 2: các đỉnh khớp theo thứ tự tăng dần (không in dòng này nếu không có đỉnh khớp).','- `1 ≤ n ≤ 10^5`, `0 ≤ m ≤ 2 × 10^5`\n- `1 ≤ u, v ≤ n`, `u ≠ v`',
['7 8\n1 2\n2 3\n3 1\n2 4\n4 5\n5 6\n6 4\n4 7','4 4\n1 2\n2 3\n3 4\n4 1','6 4\n1 2\n1 3\n4 5\n5 6'],lambda r,b:(lambda n:fmt(n,und(r,n,r.randint(12,15) if b else r.randint(0,7),False)))(12 if b else r.randint(1,6)),s)

def s(t):
    n,E=rd(t);R=[[i==j for j in range(n+1)] for i in range(n+1)]
    for a,b in E:R[a][b]=True
    for k in range(1,n+1):
        for i in range(1,n+1):
            if R[i][k]:
                for j in range(1,n+1):R[i][j]=R[i][j] or R[k][j]
    S=sorted({tuple(j for j in range(1,n+1) if R[i][j] and R[j][i]) for i in range(1,n+1)});return J([len(S)]+[J(x) for x in S],'\n')
P('CH05A-08','Thành phần liên thông mạnh','Tarjan – SCC','Khó','W10 s46–49','''
Cho đồ thị có hướng. Tìm tất cả thành phần liên thông mạnh.''','- Dòng 1: hai số nguyên `n` và `m`.\n- `m` dòng tiếp theo: cung `u v`.','- Dòng 1: số thành phần liên thông mạnh.\n- Mỗi dòng tiếp theo: các đỉnh của một thành phần theo thứ tự tăng dần. Các thành phần in theo thứ tự tăng của đỉnh nhỏ nhất.','- `1 ≤ n ≤ 10^5`, `0 ≤ m ≤ 2 × 10^5`\n- `1 ≤ u, v ≤ n`, `u ≠ v`',
['11 14\n1 2\n2 3\n3 1\n3 4\n4 6\n6 7\n6 5\n6 9\n7 9\n7 10\n9 4\n5 8\n8 11\n11 5','3 3\n1 2\n1 3\n3 2','2 2\n1 2\n2 1'],lambda r,b:(lambda n:fmt(n,graph(r,n,min(n*(n-1),r.randint(14,18) if b else r.randint(0,8)))))(11 if b else r.randint(1,6)),s)

def tree(r,n,W):
    p=list(range(2,n+1));r.shuffle(p);p=[1]+p;return J([n]+[f'{p[i]} {p[r.randrange(max(0,i-3),i)]} {r.randint(0 if W<9 else 1,W)}' for i in range(1,n)],'\n')
def allp(t):
    v=I(t);n=v[0];D=[[0 if i==j else 10**15 for j in range(n+1)] for i in range(n+1)]
    for i in range(n-1):a,b,w=v[1+3*i:4+3*i];D[a][b]=D[b][a]=w
    for k in range(1,n+1):
        for i in range(1,n+1):
            for j in range(1,n+1):D[i][j]=min(D[i][j],D[i][k]+D[k][j])
    return n,D
def s(t):
    n,D=allp(t);return str(max(D[i][j] for i in range(1,n+1) for j in range(1,n+1)))
P('CH05A-09','Đường đi dài nhất trên cây','Cây – hai lần DFS','Trung bình','W11 s5–7','''
Cho cây `n` đỉnh, mỗi cạnh có trọng số không âm. Tìm độ dài của đường đi có tổng trọng số lớn nhất trên cây.''','- Dòng 1: số nguyên `n`.\n- `n - 1` dòng tiếp theo: ba số nguyên `u v w`.','Một số nguyên là độ dài lớn nhất.','- `1 ≤ n ≤ 10^5`\n- `0 ≤ w ≤ 10^9`',
['5\n1 2 3\n1 3 2\n2 4 4\n2 5 1','1','4\n1 2 1000000000\n2 3 1000000000\n3 4 1000000000'],lambda r,b:tree(r,r.randint(14,18) if b else r.randint(1,7),50 if b else 5),s)

def s(t):
    n,D=allp(t);return J(sum(D[i][1:]) for i in range(1,n+1))
P('CH05A-10','Tổng đường đi trên cây','Cây – DFS1 và DFS2 (đổi gốc)','Khó','W11 s8–13','''
Cho cây `n` đỉnh có trọng số cạnh. Gọi `f(u)` là tổng độ dài đường đi từ mọi đỉnh khác đến `u`. Tính `f(u)` với mọi đỉnh `u`.

Gợi ý mục tiêu: O(n).''','- Dòng 1: số nguyên `n`.\n- `n - 1` dòng tiếp theo: ba số nguyên `u v w`.','Một dòng gồm `f(1), f(2), ..., f(n)`.','- `1 ≤ n ≤ 10^5`\n- `0 ≤ w ≤ 10^4`',
['4\n1 2 3\n1 3 2\n2 4 4','1','6\n1 2 1\n1 3 1\n1 4 1\n1 5 1\n1 6 1'],lambda r,b:tree(r,r.randint(12,16) if b else r.randint(1,7),50 if b else 5),s)

def s(t):
    L=t.split('\n');n=int(L[0].split()[0]);G=[{i} for i in range(n+1)];o=[]
    for l in L[1:]:
        w=l.split();a=int(w[1])
        if w[0]=='union':
            b=int(w[2])
            if G[a] is not G[b]:
                x=G[a]|G[b]
                for i in x:G[i]=x
        elif w[0]=='same':o.append('YES' if G[a] is G[int(w[2])] else 'NO')
        else:o.append(len(G[a]))
    return J(o,'\n')
def g(r,big):
    n=r.randint(10,14) if big else r.randint(1,6);K=[]
    for _ in range(r.randint(16,22) if big else 6):
        a,b=r.randint(1,n),r.randint(1,n);K.append(r.choice([f'union {a} {b}',f'union {a} {b}',f'same {a} {b}',f'size {a}']))
    K.append(f'size {r.randint(1,n)}');return J([f'{n} {len(K)}']+K,'\n')
P('CH05A-11','Nhóm bạn','Các tập rời nhau (DSU)','Trung bình','Bổ trợ (W1 s6 nêu tên)','''
Có `n` người, ban đầu mỗi người là một nhóm. Thực hiện `Q` thao tác:
- `union a b`: gộp nhóm chứa `a` với nhóm chứa `b`;
- `same a b`: in `YES` nếu `a` và `b` cùng nhóm, ngược lại in `NO`;
- `size a`: in số người trong nhóm chứa `a`.''','- Dòng 1: hai số nguyên `n` và `Q`.\n- `Q` dòng tiếp theo: mỗi dòng một thao tác.','Với mỗi thao tác `same` hoặc `size`, in kết quả trên một dòng.','- `1 ≤ n, Q ≤ 2 × 10^5`',
['5 7\nunion 1 2\nunion 3 4\nsame 1 3\nunion 2 3\nsame 1 4\nsize 4\nsize 5','1 2\nsame 1 1\nsize 1','3 4\nunion 1 2\nunion 2 1\nunion 1 1\nsize 2'],g,s)

# ---------- Chương 5b
def flow(r,n,m,s_,t_):
    E=[]
    for _ in range(m):
        a=r.randint(1,n);b=r.randint(1,n)
        if a!=b:E.append((a,b,r.randint(1,12)))
    return J([f'{n} {len(E)} {s_} {t_}']+[J(e) for e in E],'\n')
def s(t):
    v=I(t);n,m,a,b=v[:4];E=[v[4+3*i:7+3*i] for i in range(m)];o=[x for x in range(1,n+1) if x not in(a,b)];best=None
    for M in range(1<<len(o)):
        S={a}|{x for i,x in enumerate(o) if M>>i&1};c=sum(w for x,y,w in E if x in S and y not in S)
        if best is None or c<best[0]:best=(c,[S])
        elif c==best[0]:best[1].append(S)
    S=set.intersection(*best[1]);return f'{best[0]}\n{J(sorted(S))}'
P('CH05B-03','Lát cắt cực tiểu','Luồng cực đại – lát cắt cực tiểu','Khó','W12 s9–16','''
Cho mạng có hướng với đỉnh phát `s`, đỉnh thu `t`. Tìm khả năng thông qua nhỏ nhất của một lát cắt `(S, T)` với `s` thuộc `S`, `t` thuộc `T`.

Trong các lát cắt cực tiểu, in tập `S` có **ít đỉnh nhất** (tập này là duy nhất, chính là tập các đỉnh tới được từ `s` trên đồ thị tăng luồng sau khi luồng đã cực đại).''','- Dòng 1: bốn số nguyên `n`, `m`, `s`, `t`.\n- `m` dòng tiếp theo: cung `u v c`.','- Dòng 1: giá trị lát cắt cực tiểu.\n- Dòng 2: các đỉnh của `S` theo thứ tự tăng dần.','- `2 ≤ n ≤ 300`, `0 ≤ m ≤ 5000`, `s ≠ t`\n- `u ≠ v`, `0 ≤ c ≤ 10^9`; có thể có cung song song.',
['5 7 1 5\n1 2 10\n1 3 10\n2 3 2\n2 5 4\n2 4 6\n3 4 9\n4 5 10','3 1 1 3\n1 2 5','4 5 1 4\n1 2 10\n1 3 10\n2 3 10\n2 4 10\n3 4 10'],lambda r,b:flow(r,7 if b else r.randint(2,5),16 if b else r.randint(0,8),1,2),s)

def s(t):
    v=I(t);n=v[0];c=[v[1+i*n:1+i*n+n] for i in range(n)];return str(max(sum(c[i][p[i]] for i in range(n)) for p in permutations(range(n))))
P('CH05B-04','Ghép cặp có tổng trọng số lớn nhất','Thuật toán Hungary','Khó','W12 s22–36','''
Cho đồ thị hai phía đầy đủ, mỗi phía `n` đỉnh, cạnh `(i, j)` có trọng số `w[i][j]`. Chọn `n` cạnh sao cho mỗi đỉnh thuộc đúng một cạnh và tổng trọng số **lớn nhất**.''','- Dòng 1: số nguyên `n`.\n- `n` dòng tiếp theo: dòng `i` gồm `n` số nguyên `w[i][1..n]`.','Một số nguyên là tổng trọng số lớn nhất.','- `1 ≤ n ≤ 300`\n- `-10^6 ≤ w[i][j] ≤ 10^6`',
['3\n4 1 3\n2 0 5\n3 2 2','1\n-5','2\n10 9\n9 1'],lambda r,b:(lambda n:f"{n}\n"+J((J(r.randint(-20,99) for _ in range(n)) for _ in range(n)),'\n'))(7 if b else r.randint(1,5)),s)

# ---------- Chương 6
sg=lambda x:(x>0)-(x<0)
cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def pts(v):return list(zip(v[::2],v[1::2]))
def s(t):
    v=I(t);o=[]
    for k in range(v[0]):
        O,A,C=pts(v[1+6*k:7+6*k]);d=(A[0]-O[0])*(C[0]-O[0])+(A[1]-O[1])*(C[1]-O[1]);o.append(f"{['STRAIGHT','LEFT','RIGHT'][sg(cr(O,A,C))]} {['RIGHT_ANGLE','ACUTE','OBTUSE'][sg(d)]}")
    return J(o,'\n')
def g(r,big):
    L=[];q=9 if big else 3;m=50 if big else 3
    while len(L)<q:
        v=[r.randint(-m,m) for _ in range(6)]
        if v[:2]!=v[2:4] and v[:2]!=v[4:]:L.append(J(v))
    return J([q]+L,'\n')
P('CH06-03','Hướng quay và loại góc','Tích có hướng, tích vô hướng','Dễ','W13 s7–12','''
Cho `Q` bộ ba điểm `O, A, B` (`A` và `B` khác `O`). Với mỗi bộ:
- in `LEFT` nếu tia `OB` ở bên trái tia `OA` (quay ngược chiều kim đồng hồ), `RIGHT` nếu ở bên phải, `STRAIGHT` nếu ba điểm thẳng hàng;
- in `ACUTE`, `RIGHT_ANGLE` hoặc `OBTUSE` nếu tích vô hướng của `OA` và `OB` lần lượt dương, bằng 0, âm.''','- Dòng 1: số nguyên `Q`.\n- `Q` dòng tiếp theo: sáu số nguyên `xO yO xA yA xB yB`.','`Q` dòng, mỗi dòng gồm hai từ như trên, cách nhau một dấu cách.','- `1 ≤ Q ≤ 10^5`\n- Tọa độ có trị tuyệt đối không quá `10^9`.',
['3\n2 5 5 6 6 2\n2 5 5 6 1 1\n2 5 5 6 0 6','2\n0 0 1 1 2 2\n0 0 1 1 -2 -2','2\n0 0 1000000000 0 0 1000000000\n-1000000000 -1000000000 1000000000 1000000000 1000000000 -1000000000'],g,s)

def s(t):
    v=I(t);o=[]
    on=lambda a,b,p:cr(a,b,p)==0 and min(a[0],b[0])<=p[0]<=max(a[0],b[0]) and min(a[1],b[1])<=p[1]<=max(a[1],b[1])
    for k in range(v[0]):
        A,B_,C,D=pts(v[1+8*k:9+8*k]);bb=max(min(A[0],B_[0]),min(C[0],D[0]))<=min(max(A[0],B_[0]),max(C[0],D[0])) and max(min(A[1],B_[1]),min(C[1],D[1]))<=min(max(A[1],B_[1]),max(C[1],D[1]))
        o.append('YES' if bb and sg(cr(A,B_,C))*sg(cr(A,B_,D))<=0 and sg(cr(C,D,A))*sg(cr(C,D,B_))<=0 else 'NO')
    return J(o,'\n')
P('CH06-04','Hai đoạn thẳng có cắt nhau?','Giao hai đoạn thẳng','Trung bình','W13 s16','''
Cho `Q` cặp đoạn thẳng `AB` và `CD`. Với mỗi cặp, in `YES` nếu hai đoạn có ít nhất một điểm chung (kể cả chạm ở đầu mút hoặc chồng lên nhau), ngược lại in `NO`.''','- Dòng 1: số nguyên `Q`.\n- `Q` dòng tiếp theo: tám số nguyên `xA yA xB yB xC yC xD yD`.','`Q` dòng, mỗi dòng `YES` hoặc `NO`.','- `1 ≤ Q ≤ 10^5`\n- Tọa độ có trị tuyệt đối không quá `10^8`; hai đầu mút của mỗi đoạn khác nhau.',
['3\n3 1 6 4 2 5 7 0\n0 0 2 2 3 0 5 1\n0 0 4 0 2 0 2 3','2\n0 0 1 0 2 0 3 0\n0 0 2 0 1 0 3 0','2\n0 0 1 1 1 1 2 0\n0 0 0 5 1 0 1 5'],lambda r,b:(lambda q,m:J([q]+[J(x[0]+x[1]) for x in [[sum(r.sample([[i,j] for i in range(m) for j in range(m)],2),[]) for _ in range(2)] for _ in range(q)]],'\n'))(*((10,8) if b else (3,4))),s)

def s(t):
    v=I(t);p=pts(v[1:]);return str(abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1]))))
def star(r,big):
    import math   # đa giác hình sao quanh gốc -> không tự cắt, có thể lõm
    n=r.randint(9,12) if big else r.randint(3,7);S={}
    while len(S)<n:
        x,y=r.randint(-30,30),r.randint(-30,30)
        if x or y:
            k=math.gcd(x,y);S.setdefault((x//k,y//k),(x,y))
    p=sorted(S.values(),key=lambda q:math.atan2(q[1],q[0]))
    A=[math.atan2(y,x) for x,y in p]
    if max((b-a)%(2*math.pi) for a,b in zip(A,A[1:]+A[:1]))>=math.pi-1e-9:return star(r,big)
    if r.random()<.5:p.reverse()
    return J([n]+[J(q) for q in p],'\n')
P('CH06-05','Diện tích đa giác','Diện tích đa giác','Dễ','W13 s18','''
Cho đa giác đơn (không tự cắt, có thể **lõm**) gồm `n` đỉnh có tọa độ nguyên, liệt kê theo một chiều nhất định (thuận hoặc ngược chiều kim đồng hồ). In **hai lần** diện tích của đa giác, là một số nguyên.''','- Dòng 1: số nguyên `n`.\n- `n` dòng tiếp theo: hai số nguyên `x y`.','Một số nguyên là `2 × S`.','- `3 ≤ n ≤ 10^5`\n- Tọa độ có trị tuyệt đối không quá `10^8`.',
['4\n0 0\n4 0\n4 3\n0 3','5\n0 0\n4 0\n4 4\n2 1\n0 4','3\n-100000000 -100000000\n100000000 -100000000\n100000000 100000000'],star,s)

def s(t):
    from fractions import Fraction as F
    v=I(t);o=[]
    for k in range(v[0]):
        A,C,D,E=pts(v[1+8*k:9+8*k]);u=(C[0]-A[0],C[1]-A[1]);w=(E[0]-D[0],E[1]-D[1]);d=u[0]*w[1]-u[1]*w[0]
        if d==0:o.append('SAME' if cr(A,C,D)==0 else 'PARALLEL');continue
        q=F((D[0]-A[0])*w[1]-(D[1]-A[1])*w[0],d)
        def f(x):
            z=round(x*1000);z=(abs(x)*1000+F(1,2)).__floor__()*(1 if x>=0 else -1);return ('-' if z<0 else '')+f'{abs(z)//1000}.{abs(z)%1000:03d}'
        o.append(f(A[0]+q*u[0])+' '+f(A[1]+q*u[1]))
    return J(o,'\n')
def g(r,big):
    L=[];q=8 if big else 3;m=20 if big else 5
    while len(L)<q:
        v=[r.randint(-m,m) for _ in range(8)];u=(v[2]-v[0],v[3]-v[1]);w=(v[6]-v[4],v[7]-v[5]);d=u[0]*w[1]-u[1]*w[0]
        if v[:2]==v[2:4] or v[4:6]==v[6:]:continue
        if d and any((2000*((v[4+0]-v[0])*w[1]-(v[5]-v[1])*w[0])*u[i]+2000*v[i]*d)%d==0 and ((2000*((v[4]-v[0])*w[1]-(v[5]-v[1])*w[0])*u[i]+2000*v[i]*d)//d)%2 for i in(0,1)):continue # tránh ca làm tròn .5
        L.append(J(v))
    return J([q]+L,'\n')
P('CH06-06','Giao điểm hai đường thẳng','Phương trình đường thẳng','Trung bình','W13 s13–17','''
Cho `Q` cặp **đường thẳng**: đường thứ nhất đi qua `A, B`, đường thứ hai đi qua `C, D`. Với mỗi cặp in:
- `SAME` nếu hai đường trùng nhau;
- `PARALLEL` nếu song song và không trùng nhau;
- ngược lại, tọa độ giao điểm `x y` làm tròn 3 chữ số thập phân (in `0.000`, không in `-0.000`).''','- Dòng 1: số nguyên `Q`.\n- `Q` dòng tiếp theo: tám số nguyên `xA yA xB yB xC yC xD yD`.','`Q` dòng theo yêu cầu trên.','- `1 ≤ Q ≤ 10^5`\n- Tọa độ có trị tuyệt đối không quá `1000`; `A ≠ B`, `C ≠ D`.',
['2\n3 1 6 4 2 5 7 0\n0 0 1 1 0 1 1 0','2\n0 0 2 2 1 1 5 5\n0 0 2 2 0 1 2 3','2\n0 0 0 5 -3 2 4 2\n1 0 0 3 0 -1 2 0'],g,s)

# ---------- Chương 7
def s(t):
    T,Q=t.split('\n');n,m=len(T),len(Q);S=[];c=0;i=0
    while i<=n-m:
        S.append(i);j=m-1
        while j>=0 and T[i+j]==Q[j]:j-=1
        if j<0:c+=1;i+=1
        else:i+=max(1,j-Q.rfind(T[i+j]))
    return f'{c}\n{J(S)}'
P('CH07-04','Mô phỏng Boyer–Moore','Boyer–Moore','Trung bình','W14 s5–15','''
Cho văn bản `T` và mẫu `P`. Mô phỏng thuật toán Boyer–Moore với quy tắc **ký tự tồi** (chỉ số từ `0`):
- bắt đầu với `s = 0`; tại mỗi vị trí trượt `s`, so khớp từ **phải sang trái**;
- nếu lệch ở vị trí `j` của mẫu, dịch `s` thêm `max(j - Last[T[s + j]], 1)`, với `Last[x]` là vị trí phải nhất của `x` trong `P`, hoặc `-1` nếu `x` không có trong `P`;
- nếu khớp hoàn toàn, tăng biến đếm và dịch `s` thêm `1`;
- dừng khi `s > |T| - |P|`.''','- Dòng 1: xâu `T`.\n- Dòng 2: xâu `P`.','- Dòng 1: số lần `P` xuất hiện.\n- Dòng 2: các giá trị `s` đã xét, theo thứ tự.','- `1 ≤ |P| ≤ |T| ≤ 1000`\n- Các xâu chỉ gồm chữ cái thường.',
['abacbacacbac\nacba','aaaaa\naa','xyzxyzxyz\nabc'],lambda r,b:(lambda T,m:T+'\n'+(lambda i:T[i:i+m])(r.randrange(len(T)-m+1)))(ab(r,r.randint(24,34) if b else r.randint(4,10)),3),s)

def s(t):
    L=t.split('\n');m=int(L[0].split()[1]);T=L[1];return str(len({T[i:i+m] for i in range(len(T)-m+1)}))
P('CH07-05','Số xâu con khác nhau có độ dài M','Rabin–Karp – băm cửa sổ trượt','Trung bình','W14 s16–18 (vận dụng)','''
Cho xâu `T` độ dài `N` và số `M`. Đếm số xâu con liên tiếp **khác nhau** có độ dài đúng bằng `M`.

Gợi ý mục tiêu: tính mã băm của mọi cửa sổ trong O(N) và xử lý trường hợp trùng mã.''','- Dòng 1: hai số nguyên `N` và `M`.\n- Dòng 2: xâu `T`.','Một số nguyên là số xâu con khác nhau.','- `1 ≤ M ≤ N ≤ 10^5`\n- `T` chỉ gồm chữ cái thường.',
['7 2\nabababa','5 5\nhello','6 1\nzzzzzz'],lambda r,b:(lambda n:f"{n} {r.randint(1,min(n,5))}\n{ab(r,n)}")(r.randint(30,45) if b else r.randint(1,9)),s)

def s(t):
    X=t.strip();o=[]
    for q in range(1,len(X)+1):
        Y=X[:q];o.append(max(k for k in range(q) if Y[:k]==Y[q-k:]))
    return J(o)
P('CH07-06','Tính hàm tiền tố','KMP – hàm π','Dễ','W14 s21–22','''
Cho xâu `P[1..M]`. Với mỗi `q = 1..M`, tính `π[q]` là độ dài của tiền tố dài nhất đồng thời là **hậu tố ngặt** của `P[1..q]`.''','Một dòng chứa xâu `P`.','Một dòng gồm `π[1], π[2], ..., π[M]`.','- `1 ≤ M ≤ 10^6`\n- `P` chỉ gồm chữ cái thường.',
['abababca','a','aaaaa'],lambda r,b:ab(r,r.randint(20,30) if b else r.randint(1,9),'ab'),s)

def s(t):
    L=t.split('\n');d,Q=I(L[0]);T,X=L[1:];n,m=len(T),len(X);h=lambda x:int(x)%Q
    k=[i for i in range(n-m+1) if h(T[i:i+m])==h(X)];return f"{sum(T[i:i+m]==X for i in k)} {sum(T[i:i+m]!=X for i in k)}"
P('CH07-07','Đếm va chạm băm','Rabin–Karp – va chạm','Trung bình','W14 s16–18','''
Cho văn bản `T` và mẫu `P` gồm các **chữ số**. Mã của một xâu là giá trị của số tạo bởi xâu đó trong cơ số `d = 10`, lấy phần dư khi chia cho `Q`.

Trượt cửa sổ độ dài `|P|` trên `T` và đếm:
1. số vị trí `P` thực sự xuất hiện;
2. số **va chạm giả**: vị trí có mã trùng mã của `P` nhưng nội dung khác `P`.''','- Dòng 1: hai số nguyên `d` và `Q` (`d` luôn bằng `10`).\n- Dòng 2: xâu chữ số `T`.\n- Dòng 3: xâu chữ số `P`.','Một dòng gồm hai số theo thứ tự trên.','- `1 ≤ |P| ≤ |T| ≤ 10^5`\n- `2 ≤ Q ≤ 10^9 + 7`',
['10 13\n31415926535\n26','10 2\n1111\n1','10 7\n7070707\n0'],lambda r,b:f"10 {r.choice([3,5,7,11,13])}\n{ab(r,r.randint(30,40) if b else r.randint(3,9),'0123456789' if b else '012')}\n{ab(r,2,'0123456789' if b else '012')}",s)

# ---------- Chương 8
def s(t):
    v=I(t);n,k=v[:2];c=[v[2+i*n:2+i*n+n] for i in range(n)];p=v[2+n*n:];ok=sorted(p)==list(range(1,n+1)) and sum(c[a-1][b-1] for a,b in zip(p,p[1:]+p[:1]))<=k;return 'YES' if ok else 'NO'
def g(r,big):
    n=6 if big else r.randint(3,5);M=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i):M[i][j]=M[j][i]=r.randint(1,9)
    p=list(range(1,n+1));r.shuffle(p)
    if r.random()<.25:p[0]=p[1]
    return J([f'{n} {r.randint(4*n,6*n)}']+[J(x) for x in M]+[J(p)],'\n')
P('CH08-01','Bộ kiểm chứng TSP','Lớp NP – kiểm chứng','Dễ','W15 s8, s31','''
Bài toán quyết định TSP: có chu trình đi qua mọi đỉnh, mỗi đỉnh đúng một lần, với tổng độ dài **không quá** `k` hay không? Bài toán này thuộc NP vì một lời giải ứng viên kiểm tra được trong thời gian đa thức.

Hãy viết bộ kiểm chứng: cho đồ thị đầy đủ `n` đỉnh, số `k` và dãy ứng viên `v[1..n]`, in `YES` nếu dãy là chu trình hợp lệ (nối `v[n]` về `v[1]`) có tổng độ dài không quá `k`, ngược lại in `NO`.''','- Dòng 1: hai số nguyên `n` và `k`.\n- `n` dòng tiếp theo: ma trận độ dài.\n- Dòng cuối: `n` số nguyên `v[1..n]`, mỗi số từ `1` đến `n`.','`YES` hoặc `NO`.','- `3 ≤ n ≤ 1000`\n- `0 ≤ k ≤ 10^9`, `0 ≤ c[i][j] ≤ 10^6`, ma trận đối xứng.',
['4 10\n0 2 9 3\n2 0 3 9\n9 3 0 2\n3 9 2 0\n1 2 3 4','4 100\n0 2 9 3\n2 0 3 9\n9 3 0 2\n3 9 2 0\n1 2 3 1','3 5\n0 1 2\n1 0 3\n2 3 0\n3 1 2'],g,s)

def s(t):
    v=I(t);n,m=v[:2];E={frozenset(v[2+2*i:4+2*i]) for i in range(m)};L=[J(0 if i==j or frozenset((i,j)) in E else 1 for j in range(1,n+1)) for i in range(1,n+1)]
    ok=any(all(frozenset(e) in E for e in zip((1,)+p,p+(1,))) for p in permutations(range(2,n+1)));return J(L+['YES' if ok else 'NO'],'\n')
P('CH08-02','Quy dẫn HAM-CYCLE về TSP','Phép quy dẫn đa thức','Trung bình','W15 s31–32','''
Cho đồ thị vô hướng đơn `G = (V, E)` có `n` đỉnh. Xây dựng bộ dữ liệu của bài toán quyết định TSP với ngưỡng `k = 0`:
- `c(u, v) = 0` nếu `(u, v)` là cạnh của `G`;
- `c(u, v) = 1` nếu `(u, v)` không là cạnh của `G`;
- `c(u, u) = 0`.

In ma trận `c`, sau đó in `YES` nếu bộ dữ liệu TSP này có chu trình tổng độ dài không quá `0` (tức là `G` có chu trình Hamilton), ngược lại in `NO`.''','- Dòng 1: hai số nguyên `n` và `m`.\n- `m` dòng tiếp theo: cạnh `u v`.','- `n` dòng đầu: ma trận `c`.\n- Dòng cuối: `YES` hoặc `NO`.','- `3 ≤ n ≤ 15`\n- `0 ≤ m ≤ n(n - 1)/2`',
['4 5\n1 2\n2 3\n3 4\n4 1\n1 3','4 3\n1 2\n1 3\n1 4','3 3\n1 2\n2 3\n1 3'],lambda r,b:(lambda n:fmt(n,und(r,n,r.randint(9,12) if b else r.randint(2,9),False)))(7 if b else r.randint(3,5)),s)

def s(t):
    a=I(t)[1:];S=sum(a)
    if S%2:return 'NO'
    R={0}
    for x in a:R|={y+x for y in R}
    return 'YES' if S//2 in R else 'NO'
P('CH08-03','Chia đôi tập hợp (PARTITION)','Bài toán NP-đầy đủ – QHĐ giả đa thức','Trung bình','W15 s12','''
Cho `n` số nguyên dương. Hỏi có thể chia chúng thành hai nhóm rời nhau (mỗi số thuộc đúng một nhóm) có tổng bằng nhau hay không?

Đây là bài toán NP-đầy đủ, nhưng với tổng nhỏ vẫn giải được bằng quy hoạch động O(n · S).''','- Dòng 1: số nguyên `n`.\n- Dòng 2: `n` số nguyên dương.','`YES` hoặc `NO`.','- `1 ≤ n ≤ 200`\n- Tổng các số không quá `10^5`.',
['4\n1 5 11 5','3\n1 2 5','1\n4'],lambda r,b:(lambda n:f"{n}\n{J(r.randint(1,60 if b else 9) for _ in range(n))}")(r.randint(9,12) if b else r.randint(1,6)),s)

def s(t):
    n,E=rd(t);b=0
    for M in range(1<<n):
        k=bin(M).count('1')
        if k>b and not any(M>>(x-1)&1 and M>>(y-1)&1 for x,y in E):b=k
    return str(b)
P('CH08-04','Tập độc lập cực đại','Bài toán NP-khó – quay lui','Khó','W15 s18','''
Tập độc lập của đồ thị vô hướng là tập đỉnh mà hai đỉnh bất kỳ trong đó không kề nhau. Tìm số đỉnh lớn nhất của một tập độc lập.

Kích thước nhỏ nên có thể giải chính xác bằng quay lui hoặc duyệt tập con.''','- Dòng 1: hai số nguyên `n` và `m`.\n- `m` dòng tiếp theo: cạnh `u v`.','Một số nguyên là kích thước lớn nhất.','- `1 ≤ n ≤ 22`\n- `0 ≤ m ≤ n(n - 1)/2`; đồ thị đơn.',
['5 5\n1 2\n2 3\n3 4\n4 5\n5 1','3 0','4 6\n1 2\n1 3\n1 4\n2 3\n2 4\n3 4'],lambda r,b:(lambda n:fmt(n,und(r,n,r.randint(14,20) if b else r.randint(0,8),False)))(10 if b else r.randint(1,6)),s)
