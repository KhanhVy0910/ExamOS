"""Bài luyện code mới, chương 1-4. Mỗi bài: đề + 3 test viết tay + rnd(r,big) sinh test 4-5 và test ngẫu nhiên đối chiếu + sol (Python)."""
from itertools import permutations,combinations
import bisect,math
B=[]
def P(id,title,topic,diff,src,text,inp,out,cons,tests,rnd,sol): B.append(dict(id=id,title=title,topic=topic,difficulty=diff,source=src,statement=text.strip(),input_format=inp.strip(),output_format=out.strip(),constraints=cons.strip(),tests=tests,rnd=rnd,sol=sol))
J=lambda a,s=' ':s.join(map(str,a))
I=lambda s:list(map(int,s.split()))
ab=lambda r,n,c='abc':''.join(r.choice(c) for _ in range(n))

# ---------- Chương 1
def s(t):
    S=set();o=[]
    for l in t.split('\n')[1:]:
        c,x=l.split();x=int(x)
        if c=='+':S.add(x)
        elif c=='-':S.discard(x)
        else:
            v=[y for y in S if (y>=x if c=='>=' else y>x)];o.append(min(v) if v else 'NONE')
    return J(o,'\n')
def g(r,big):
    n=r.randint(20,30) if big else r.randint(3,9);m=60 if big else 8
    L=[f"{r.choice(['+','+','-','>=','>'])} {r.randint(1,m)}" for _ in range(n)]+[f'>= {r.randint(1,m)}',f'> {r.randint(1,m)}'];return J([len(L)]+L,'\n')
P('CH01-04','Tập số và phần tử kế tiếp','set: lower_bound, upper_bound','Dễ','W1 s20–24','''
Ban đầu có tập `S` rỗng. Thực hiện `Q` thao tác:
- `+ x`: thêm `x` vào `S` (nếu đã có thì giữ nguyên);
- `- x`: xóa `x` khỏi `S` (nếu không có thì bỏ qua);
- `>= x`: in phần tử nhỏ nhất của `S` có giá trị lớn hơn hoặc bằng `x`;
- `> x`: in phần tử nhỏ nhất của `S` có giá trị lớn hơn `x`.

Nếu không có phần tử thỏa mãn, in `NONE`.''','- Dòng 1: số nguyên `Q`.\n- `Q` dòng tiếp theo: mỗi dòng một thao tác.','Với mỗi thao tác `>=` hoặc `>`, in kết quả trên một dòng.','- `1 ≤ Q ≤ 10^5`\n- `-10^9 ≤ x ≤ 10^9`\n- Có ít nhất một thao tác hỏi.',
['10\n+ 2\n+ 4\n+ 6\n+ 8\n+ 10\n>= 3\n> 4\n>= 4\n> 10\n>= 11','1\n>= 5','7\n+ -5\n+ -5\n>= -5\n> -5\n- -5\n- 7\n>= -1000000000'],g,s)

def s(t):
    Q=[];o=[]
    for k,l in enumerate(t.split('\n')[1:]):
        w=l.split()
        if w[0]=='IN':Q.append((-int(w[2]),k,w[1]))
        elif not Q:o.append('EMPTY')
        else:
            x=min(Q);Q.remove(x);o.append(x[2])
    return J(o,'\n')
def g(r,big):
    n=r.randint(20,30) if big else r.randint(2,8)
    L=[r.choice([f'IN {ab(r,3)} {r.randint(1,5)}']*3+['OUT']*2) for _ in range(n)]+['OUT'];return J([len(L)]+L,'\n')
P('CH01-05','Phòng cấp cứu','priority_queue','Trung bình','W1 s26–28','''
Phòng cấp cứu nhận bệnh nhân theo mức ưu tiên. Có hai loại sự kiện:
- `IN name p`: bệnh nhân `name` đến với mức ưu tiên `p`;
- `OUT`: gọi vào khám bệnh nhân có mức ưu tiên **lớn nhất**; nếu bằng nhau thì gọi người **đến trước**.

In tên người được gọi ở mỗi sự kiện `OUT`, hoặc `EMPTY` nếu không còn ai chờ.''','- Dòng 1: số nguyên `Q`.\n- `Q` dòng tiếp theo: mỗi dòng một sự kiện. `name` gồm 1 đến 10 chữ cái thường.','Với mỗi `OUT`, in một dòng.','- `1 ≤ Q ≤ 10^5`\n- `1 ≤ p ≤ 10^9`\n- Có ít nhất một sự kiện `OUT`.',
['6\nIN an 3\nIN binh 5\nIN chi 5\nOUT\nOUT\nOUT','3\nOUT\nIN an 1\nOUT','8\nIN a 1\nIN b 1\nOUT\nIN c 1\nIN d 2\nOUT\nOUT\nOUT'],g,s)

def s(t):
    n,k=I(t);a=list(range(1,n+1));o=[];i=0
    while a: i=(i+k-1)%len(a);o.append(a.pop(i))
    return J(o)
P('CH01-06','Vòng tròn loại dần','queue','Dễ','W1 s19','''
Có `n` người đánh số `1..n` xếp thành hàng đợi. Lặp lại đến khi hết người: lần lượt đưa `k - 1` người ở đầu hàng xuống cuối hàng, rồi cho người đang ở đầu hàng rời đi. Hãy in thứ tự rời đi.''','Một dòng gồm hai số nguyên `n` và `k`.','Một dòng gồm `n` số là thứ tự rời đi, cách nhau một dấu cách.','- `1 ≤ n, k ≤ 2000`',
['7 3','1 5','5 1'],lambda r,b:f"{r.randint(15,25) if b else r.randint(1,8)} {r.randint(1,30)}",s)

def s(t):
    L=t.split('\n');x=list(L[0]);c=len(x)
    for l in L[2:]:
        if l=='L':c=max(0,c-1)
        elif l=='R':c=min(len(x),c+1)
        elif l=='D':
            if c:x.pop(c-1);c-=1
        else:x.insert(c,l[2]);c+=1
    return ''.join(x) or 'EMPTY'
def g(r,big):
    n=r.randint(18,28) if big else r.randint(1,8);return J([ab(r,r.randint(1,10 if big else 4)),n]+[r.choice(['L','L','R','D','I '+r.choice('xyz')]) for _ in range(n)],'\n')
P('CH01-07','Con trỏ soạn thảo','list: chèn, xóa tại iterator','Trung bình','W1 s15–16','''
Một dòng văn bản ban đầu là xâu `S`, con trỏ đứng ở **cuối** xâu. Thực hiện `Q` lệnh:
- `L`: con trỏ sang trái một ký tự (bỏ qua nếu đang ở đầu);
- `R`: con trỏ sang phải một ký tự (bỏ qua nếu đang ở cuối);
- `D`: xóa ký tự ngay **bên trái** con trỏ (bỏ qua nếu đang ở đầu);
- `I c`: chèn ký tự `c` vào ngay **bên trái** con trỏ.

In văn bản cuối cùng. Yêu cầu mỗi lệnh xử lý trong O(1).''','- Dòng 1: xâu `S`.\n- Dòng 2: số nguyên `Q`.\n- `Q` dòng tiếp theo: mỗi dòng một lệnh.','Văn bản cuối cùng, hoặc `EMPTY` nếu rỗng.','- `1 ≤ |S| ≤ 10^5`, `1 ≤ Q ≤ 5 × 10^5`\n- `S` và `c` chỉ gồm chữ cái thường.',
['abcd\n5\nL\nL\nI x\nD\nD','a\n3\nD\nD\nL','abc\n6\nL\nL\nL\nL\nI z\nR'],g,s)

def s(t):
    L=t.split('\n');x=L[0];o=[]
    for l in L[2:]:
        w=l.split();p,n=int(w[1]),int(w[2])
        if w[0]=='sub':o.append(x[p:p+n])
        else:x=x[:p]+w[3]+x[p+n:]
    return J(o,'\n')
def g(r,big):
    x=ab(r,r.randint(8,16) if big else 5,'abcdef');L=[];n=len(x);q=r.randint(8,12) if big else 4
    for k in range(q+1):
        p=r.randrange(n);m=r.randint(1,min(5,n-p))
        if k==q or r.random()<.5 or n-m<3:L.append(f'sub {p} {m}')
        else: w=ab(r,r.randint(1,4),'xyz');n+=len(w)-m;L.append(f'rep {p} {m} {w}')
    return J([x,len(L)]+L,'\n')
P('CH01-08','Cắt và thay xâu con','string: substr, replace','Dễ','W1 s17','''
Cho xâu `s` (chỉ số từ `0`). Thực hiện `Q` lệnh:
- `sub pos len`: in xâu con bắt đầu tại `pos` có độ dài `len`;
- `rep pos len w`: thay `len` ký tự kể từ `pos` bằng xâu `w`, sau đó `s` là xâu mới.''','- Dòng 1: xâu `s`.\n- Dòng 2: số nguyên `Q`.\n- `Q` dòng tiếp theo: mỗi dòng một lệnh.','Với mỗi lệnh `sub`, in xâu con trên một dòng.','- `1 ≤ |s| ≤ 1000` ở mọi thời điểm, `1 ≤ Q ≤ 1000`\n- `1 ≤ len`, `0 ≤ pos`, `pos + len ≤ |s|` tại thời điểm thực hiện\n- Các xâu chỉ gồm chữ cái thường, có ít nhất một lệnh `sub`.',
['helloworld\n4\nsub 2 6\nrep 5 5 abc\nsub 0 8\nsub 5 3','a\n2\nrep 0 1 xyz\nsub 0 3','aaaa\n3\nrep 1 2 b\nsub 0 3\nsub 1 1'],g,s)

def s(t):
    a=[];o=[]
    for l in t.split('\n')[1:]:
        w=l.split()
        if w[0]=='push':a.append(int(w[1]))
        elif w[0]=='pop':a and a.pop()
        elif w[0]=='erase':
            l,r=int(w[1]),int(w[2]);r=min(r,len(a))
            if l<r:del a[l:r]
        elif w[0]=='get':i=int(w[1]);o.append(a[i] if i<len(a) else 'ERROR')
        else:o.append(len(a))
    return J(o,'\n')
def g(r,big):
    L=[]
    for _ in range(r.randint(20,28) if big else 8):
        l=r.randint(0,5);L.append(r.choice([f'push {r.randint(-9,99)}']*5+['pop',f'erase {l} {l+r.randint(0,3)}',f'get {r.randint(0,6)}','size']))
    return J([len(L)+1]+L+['size'],'\n')
P('CH01-09','Mảng động','vector','Dễ','W1 s14','''
Có một mảng rỗng `V` (chỉ số từ `0`). Thực hiện `Q` lệnh:
- `push x`: thêm `x` vào cuối;
- `pop`: xóa phần tử cuối (bỏ qua nếu rỗng);
- `erase l r`: xóa các phần tử có chỉ số trong nửa khoảng `[l, r)`; phần vượt quá kích thước mảng được bỏ qua;
- `get i`: in `V[i]`, hoặc `ERROR` nếu `i` vượt quá mảng;
- `size`: in số phần tử.''','- Dòng 1: số nguyên `Q`.\n- `Q` dòng tiếp theo: mỗi dòng một lệnh.','Với mỗi lệnh `get` hoặc `size`, in kết quả trên một dòng.','- `1 ≤ Q ≤ 5000`\n- `0 ≤ l ≤ r ≤ 5000`, `0 ≤ i ≤ 5000`, `|x| ≤ 10^9`',
['8\npush 1\npush 2\npush 3\npush 4\nerase 0 3\nsize\nget 0\nget 1','3\npop\nsize\nget 0','7\npush 5\npush 6\npush 7\nerase 1 1\nerase 2 100\nsize\nget 1'],g,s)

# ---------- Chương 2
def s(t):
    v=I(t);n,q=v[:2];a=v[2:2+n]
    for k in range(q):
        l,r,x=v[2+n+3*k:5+n+3*k]
        for i in range(l-1,r):a[i]+=x
    return J(a)
def g(r,big):
    n=r.randint(12,16) if big else r.randint(1,6);q=r.randint(8,12) if big else r.randint(1,4);L=[f'{n} {q}',J(r.randint(-50,50) for _ in range(n))]
    for _ in range(q):a,b=sorted((r.randint(1,n),r.randint(1,n)));L.append(f'{a} {b} {r.randint(-1000,1000)}')
    return J(L,'\n')
P('CH02-07','Cộng đoạn hàng loạt','Mảng cộng dồn (mảng hiệu)','Trung bình','W2 s5–6 (mở rộng)','''
Cho dãy `a[1..n]` và `Q` thao tác, mỗi thao tác `l r x` cộng `x` vào mọi phần tử `a[l], ..., a[r]`. In dãy sau khi thực hiện tất cả thao tác.

Gợi ý mục tiêu: tổng thời gian O(n + Q).''','- Dòng 1: hai số nguyên `n` và `Q`.\n- Dòng 2: `n` số nguyên của dãy.\n- `Q` dòng tiếp theo: ba số nguyên `l r x`.','Một dòng gồm `n` số của dãy cuối cùng.','- `1 ≤ n, Q ≤ 10^5`\n- `1 ≤ l ≤ r ≤ n`, `|a[i]|, |x| ≤ 10^9`',
['5 3\n0 0 0 0 0\n1 3 2\n2 5 3\n4 4 -1','1 1\n7\n1 1 -7','4 2\n1000000000 1000000000 -1000000000 0\n1 4 1000000000\n1 2 1000000000'],g,s)

def s(t):
    v=I(t);n,S=v[:2];a=v[2:];b=0
    for i in range(n):
        c=0
        for j in range(i,n):
            c+=a[j]
            if c>=S:
                if not b or j-i+1<b:b=j-i+1
                break
    return str(b)
P('CH02-08','Đoạn ngắn nhất đủ tổng','Hai con trỏ cùng chiều','Trung bình','W2 s13–14 (biến thể)','''
Cho dãy số nguyên **dương** `a[1..n]` và số `S`. Tìm độ dài **nhỏ nhất** của một đoạn con liên tiếp có tổng **lớn hơn hoặc bằng** `S`. Nếu không có, in `0`.''','- Dòng 1: hai số nguyên `n` và `S`.\n- Dòng 2: `n` số nguyên dương.','Một số nguyên là độ dài nhỏ nhất.','- `1 ≤ n ≤ 10^5`, `1 ≤ S ≤ 10^14`\n- `1 ≤ a[i] ≤ 10^9`',
['6 7\n2 3 1 2 4 3','3 100\n1 2 3','4 3000000000\n1000000000 1000000000 1000000000 1000000000'],lambda r,b:(lambda n:f"{n} {r.randint(1,120 if b else 25)}\n{J(r.randint(1,20 if b else 9) for _ in range(n))}")(r.randint(20,28) if b else r.randint(1,7)),s)

def s(t):
    v=I(t);n,q=v[:2];a=v[2:2+n];o=[]
    for k in range(q):
        l,r=v[2+n+2*k:4+n+2*k];x=a[l-1:r];o.append(max(x)-min(x))
    return J(o,'\n')
def g(r,big):
    n=r.randint(18,24) if big else r.randint(1,8);q=10 if big else 3;L=[f'{n} {q}',J(r.randint(-99,99) for _ in range(n))]
    for _ in range(q):L.append(J(sorted((r.randint(1,n),r.randint(1,n)))))
    return J(L,'\n')
P('CH02-09','Biên độ trên đoạn','RMQ – Sparse Table','Trung bình','W3 s5–10 (mở rộng)','''
Cho dãy tĩnh `a[1..n]` và `Q` truy vấn `(l, r)`. Với mỗi truy vấn, in hiệu giữa phần tử lớn nhất và phần tử nhỏ nhất của đoạn `a[l..r]`.

Gợi ý mục tiêu: O(1) cho mỗi truy vấn sau bước tiền xử lý.''','- Dòng 1: hai số nguyên `n` và `Q`.\n- Dòng 2: `n` số nguyên.\n- `Q` dòng tiếp theo: hai số nguyên `l r`.','`Q` dòng, mỗi dòng một kết quả.','- `1 ≤ n ≤ 10^5`, `1 ≤ Q ≤ 5 × 10^5`\n- `1 ≤ l ≤ r ≤ n`, `|a[i]| ≤ 10^9`',
['8 4\n5 3 7 6 9 2 8 4\n1 8\n2 4\n3 3\n5 7','1 1\n-4\n1 1','3 2\n-1000000000 1000000000 0\n1 3\n2 3'],g,s)

def s(t):
    L=t.split('\n');a=[0]+I(L[1]);o=[]
    for l in L[3:]:
        c,i,j=l.split();i=int(i);j=int(j)
        if c=='set':a[i]=j
        else:o.append(sum(a[i:j+1]))
    return J(o,'\n')
def g(r,big):
    n=r.randint(12,18) if big else r.randint(1,7);L=[n,J(r.randint(-50,50) for _ in range(n))];q=r.randint(14,18) if big else 4;K=[]
    for k in range(q):
        if k==q-1 or r.random()<.5:K.append('sum '+J(sorted((r.randint(1,n),r.randint(1,n)))))
        else:K.append(f'set {r.randint(1,n)} {r.randint(-50,50)}')
    return J(L+[q]+K,'\n')
P('CH02-10','Gán điểm và tổng đoạn','Segment Tree','Trung bình','W3 s11–20 (đổi max thành tổng)','''
Cho dãy `a[1..n]` và `Q` thao tác:
- `set i v`: gán `a[i] = v`;
- `sum i j`: in tổng `a[i] + ... + a[j]`.

Gợi ý mục tiêu: O(log n) cho mỗi thao tác.''','- Dòng 1: số nguyên `n`.\n- Dòng 2: `n` số nguyên.\n- Dòng 3: số nguyên `Q`.\n- `Q` dòng tiếp theo: mỗi dòng một thao tác.','Với mỗi thao tác `sum`, in kết quả trên một dòng.','- `1 ≤ n, Q ≤ 10^5`\n- `1 ≤ i ≤ j ≤ n` với `sum`, `|a[i]|, |v| ≤ 10^9`',
['5\n1 2 3 4 5\n4\nsum 1 5\nset 3 -3\nsum 2 4\nsum 3 3','1\n9\n3\nsum 1 1\nset 1 0\nsum 1 1','3\n1000000000 1000000000 1000000000\n3\nsum 1 3\nset 2 -1000000000\nsum 1 2'],g,s)

# ---------- Chương 3
def s(t):
    v=I(t);n,S=v[:2];a=v[2:];o=[]
    for k in range(1,n+1):
        for c in combinations(range(n),k):
            if sum(a[i] for i in c)==S:o.append(c)
    o.sort();return J([len(o)]+[J(i+1 for i in c) for c in o],'\n')
P('CH03-04','Liệt kê tập con có tổng S','Quay lui liệt kê','Trung bình','W4 s5–6 (vận dụng)','''
Cho `n` số nguyên dương `a[1..n]` và số `S`. Liệt kê mọi tập chỉ số khác rỗng `i1 < i2 < ... < ik` sao cho `a[i1] + ... + a[ik] = S`.

Các tập được in theo thứ tự từ điển của dãy chỉ số (tập là tiền tố của tập khác thì đứng trước).''','- Dòng 1: hai số nguyên `n` và `S`.\n- Dòng 2: `n` số nguyên dương.','- Dòng 1: số tập tìm được.\n- Mỗi dòng tiếp theo: các chỉ số của một tập.','- `1 ≤ n ≤ 15`\n- `1 ≤ a[i], S ≤ 1000`\n- Số tập tìm được không quá 5000.',
['5 6\n1 2 3 4 5','3 10\n1 2 3','4 4\n2 2 2 2'],lambda r,b:(lambda n:f"{n} {r.randint(8,18)}\n{J(r.randint(1,9) for _ in range(n))}")(r.randint(7,8) if b else r.randint(1,5)),s)

def s(t):
    v=I(t);n,K=v[:2];m=2*n+1;d=[v[2+i*m:2+i*m+m] for i in range(m)];b=None
    for p in permutations(range(1,m)):
        c=l=0;u=set();ok=1;x=0
        for y in p:
            c+=d[x][y];x=y
            if y<=n:
                l+=1;u.add(y)
                if l>K:ok=0;break
            else:
                if y-n not in u:ok=0;break
                l-=1
        if ok:
            c+=d[x][0]
            if b is None or c<b:b=c
    return str(b)
mat=lambda r,m,hi:J((J(0 if i==j else r.randint(1,hi) for j in range(m)) for i in range(m)),'\n')
P('CH03-05','Xe buýt đón trả khách (CBUS)','Nhánh và cận – CBUS','Khó','W4 s9–12','''
Xe buýt có `K` chỗ xuất phát từ điểm `0`, phục vụ `n` khách rồi quay về điểm `0`. Khách `i` lên xe ở điểm `i` và xuống ở điểm `i + n`. Khoảng cách từ `i` đến `j` là `d[i][j]` (không nhất thiết đối xứng). Mỗi điểm `1..2n` được thăm đúng một lần, số khách trên xe không bao giờ vượt quá `K`.

Tìm tổng độ dài lộ trình nhỏ nhất.''','- Dòng 1: hai số nguyên `n` và `K`.\n- `2n + 1` dòng tiếp theo: dòng thứ `i` (từ `0`) gồm `2n + 1` số nguyên `d[i][0..2n]`.','Một số nguyên là độ dài nhỏ nhất.','- `1 ≤ n ≤ 6`, `1 ≤ K ≤ n`\n- `0 ≤ d[i][j] ≤ 1000`, `d[i][i] = 0`',
['2 1\n0 2 4 9 9\n9 0 9 1 4\n9 4 0 9 1\n3 9 2 0 9\n2 4 9 9 0','1 1\n0 5 9\n9 0 7\n4 9 0','2 2\n0 1 9 9 9\n9 0 1 9 9\n9 9 0 1 9\n9 9 9 0 1\n1 9 9 9 0'],lambda r,b:(lambda n:f"{n} {r.randint(1,n)}\n{mat(r,2*n+1,60)}")(3 if b else r.randint(1,3)),s)

def s(t):
    v=I(t);H,W,n=v[:3];p=sorted(((v[3+2*i],v[4+2*i]) for i in range(n)),key=lambda x:-x[0]*x[1])
    if sum(a*b for a,b in p)>H*W:return 'NO'
    def go(k,m):
        if k==n:return True
        for h,w in {p[k],p[k][::-1]}:
            row=(1<<w)-1
            for y in range(H-h+1):
                for x in range(W-w+1):
                    z=sum(row<<x<<((y+i)*W) for i in range(h))
                    if not m&z and go(k+1,m|z):return True
        return False
    return 'YES' if go(0,0) else 'NO'
P('CH03-06','Cắt vật liệu 2D','Quay lui – cắt vật liệu 2D','Khó','W4 s13–20','''
Một tấm phôi hình chữ nhật có `H` hàng, `W` cột ô đơn vị. Cần cắt ra `n` miếng chữ nhật, miếng `i` có kích thước `h[i] × w[i]`, được phép xoay 90 độ. Các cạnh miếng cắt song song với cạnh phôi và nằm trên đường lưới.

Hỏi có cách đặt tất cả `n` miếng lên phôi mà không chồng nhau hay không?''','- Dòng 1: ba số nguyên `H`, `W`, `n`.\n- `n` dòng tiếp theo: hai số nguyên `h[i] w[i]`.','`YES` nếu cắt được, ngược lại in `NO`.','- `1 ≤ H, W ≤ 6`\n- `1 ≤ n ≤ 6`\n- `1 ≤ h[i], w[i] ≤ 6`',
['4 4 3\n4 2\n1 2\n2 3','2 5 1\n5 2','3 3 2\n2 2\n2 2'],lambda r,b:(lambda H,W,n:f"{H} {W} {n}\n"+J((f'{r.randint(1,4)} {r.randint(1,3)}' for _ in range(n)),'\n'))(r.randint(3,6) if b else r.randint(1,4),r.randint(3,6) if b else r.randint(1,4),r.randint(3,5) if b else r.randint(1,3)),s)

def s(t):
    v=I(t);N,K,Q=v[:3];d=[0]+v[3:3+N];z=v[3+N:];m=N+1;c=[z[i*m:i*m+m] for i in range(m)];INF=10**9
    F=1<<N;one=[INF]*F
    for S in range(1,F):
        V=[i+1 for i in range(N) if S>>i&1]
        if sum(d[i] for i in V)<=Q:one[S]=min(c[0][p[0]]+sum(c[a][b] for a,b in zip(p,p[1:]))+c[p[-1]][0] for p in permutations(V))
    D=[0]+[INF]*(F-1)
    for _ in range(K):
        E=D[:]
        for S in range(F):
            T=S
            while T:E[S]=min(E[S],D[S^T]+one[T]);T=(T-1)&S
        D=E
    return str(D[-1] if D[-1]<INF else -1)
P('CH03-07','Lộ trình xe tải giao hàng (CVRP)','Nhánh và cận – CVRP','Khó','W5 s9–29','''
Có `K` xe tải giống nhau, tải trọng `Q`, xuất phát từ kho `0` đi giao hàng cho `N` điểm rồi quay về kho. Điểm `i` cần `d[i]` thùng và được giao bởi đúng một xe. Tổng hàng trên mỗi xe không quá `Q`; **có thể không dùng hết** `K` xe. Khoảng cách từ `i` đến `j` là `c[i][j]`.

Tìm tổng quãng đường nhỏ nhất, hoặc in `-1` nếu không có phương án.''','- Dòng 1: ba số nguyên `N`, `K`, `Q`.\n- Dòng 2: `N` số nguyên `d[1..N]`.\n- `N + 1` dòng tiếp theo: ma trận `c` (hàng và cột đánh số từ `0`).','Một số nguyên là tổng quãng đường nhỏ nhất, hoặc `-1`.','- `1 ≤ N ≤ 8`, `1 ≤ K ≤ 4`\n- `1 ≤ d[i], Q ≤ 100`, `0 ≤ c[i][j] ≤ 1000`, `c[i][i] = 0`',
['3 2 4\n3 2 1\n0 5 4 3\n5 0 2 6\n4 2 0 1\n3 6 1 0','2 1 3\n2 2\n0 1 1\n1 0 1\n1 1 0','3 2 10\n3 2 1\n0 10 10 10\n10 0 1 9\n10 9 0 1\n10 1 9 0'],lambda r,b:(lambda N:f"{N} {r.randint(1,3)} {r.randint(5,12)}\n{J(r.randint(1,5) for _ in range(N))}\n{mat(r,N+1,50)}")(5 if b else r.randint(1,4)),s)

# ---------- Chương 4a
def s(t):
    v=I(t);n,x=v[:2];D=sorted(v[2:],reverse=True);y=x;g=0
    for d in D:g+=y//d;y%=d
    f=[0]+[10**9]*x
    for i in range(1,x+1):
        for d in D:
            if d<=i:f[i]=min(f[i],f[i-d]+1)
    return f"{-1 if y else g} {f[x] if f[x]<10**9 else -1}"
P('CH04A-04','Người thu ngân có tối ưu không?','Tham lam – đổi tiền','Trung bình','W6 s14–20','''
Cho `n` mệnh giá phân biệt (mỗi loại không giới hạn số lượng) và số tiền `x`. Tính hai giá trị:
1. Số đồng tiền dùng theo thuật toán **Người Thu Ngân**: mỗi bước trả đồng có mệnh giá lớn nhất không vượt quá số tiền còn lại. Nếu bị kẹt (còn tiền nhưng không có đồng nào vừa) thì ghi `-1`.
2. Số đồng tiền **ít nhất** có thể, hoặc `-1` nếu không đổi được.''','- Dòng 1: hai số nguyên `n` và `x`.\n- Dòng 2: `n` mệnh giá.','Một dòng gồm hai số theo thứ tự trên.','- `1 ≤ n ≤ 20`\n- `1 ≤ x ≤ 10^5`, `1 ≤ mệnh giá ≤ 10^5`',
['9 140\n1 10 21 34 70 100 350 1225 1500','3 15\n7 8 9','5 289\n1 5 10 25 100'],lambda r,b:(lambda D:f"{len(D)} {r.randint(20,90) if b else r.randint(1,25)}\n{J(D)}")(r.sample(range(1 if r.random()<.5 else 3,30 if b else 12),r.randint(2,5))),s)

def s(t):
    from fractions import Fraction as F
    v=I(t);n,b=v[:2];W=v[2::2];C=v[3::2];R=[]
    for k in (lambda i:(-C[i],i),lambda i:(W[i],i),lambda i:(-F(C[i],W[i]),i)):
        u=x=0
        for i in sorted(range(n),key=k):
            if u+W[i]<=b:u+=W[i];x+=C[i]
        R.append(x)
    return J(R+[max(R)])
P('CH04A-05','Bốn chiến lược xếp túi','Tham lam – cái túi','Dễ','W6 s22–30','''
Có `n` đồ vật, vật `i` có trọng lượng `W[i]`, giá trị `C[i]`; túi có dung lượng `b`. Mỗi chiến lược xét lần lượt các vật theo một thứ tự và lấy vật nếu còn vừa:
- `Greedy1`: giá trị giảm dần;
- `Greedy2`: trọng lượng tăng dần;
- `Greedy3`: tỉ số `C[i] / W[i]` giảm dần;
- `Greedy4`: kết quả tốt nhất trong ba kết quả trên.

Khi khóa sắp xếp bằng nhau, vật có chỉ số nhỏ hơn được xét trước. In tổng giá trị của từng chiến lược.''','- Dòng 1: hai số nguyên `n` và `b`.\n- `n` dòng tiếp theo: hai số nguyên `W[i] C[i]`.','Một dòng gồm bốn số: kết quả của `Greedy1`, `Greedy2`, `Greedy3`, `Greedy4`.','- `1 ≤ n ≤ 10^5`\n- `1 ≤ b ≤ 10^9`, `1 ≤ W[i], C[i] ≤ 10^9`',
['4 11\n4 9\n5 10\n6 18\n10 27','3 19\n14 20\n6 16\n10 8','2 1\n5 9\n7 7'],lambda r,b:(lambda n:f"{n} {r.randint(20,40) if b else r.randint(3,15)}\n"+J((f'{r.randint(1,15)} {r.randint(1,30)}' for _ in range(n)),'\n'))(r.randint(9,12) if b else r.randint(1,5)),s)

# ---------- Chương 4b
def s(t):
    v=I(t);n,q=v[:2];a=v[2:2+n];return J((f'{a.index(x)+1} {a.count(x)}' if x in a else '-1 0' for x in v[2+n:]),'\n')
P('CH04B-04','Vị trí đầu tiên và số lần xuất hiện','Tìm kiếm nhị phân trên số nguyên','Dễ','W7 s22–26','''
Cho dãy `a[1..n]` đã sắp xếp không giảm (có thể có phần tử bằng nhau) và `Q` giá trị `x`. Với mỗi `x`, in vị trí xuất hiện **đầu tiên** (từ `1`) và **số lần** xuất hiện của `x`. Nếu không có, in `-1 0`.

Gợi ý mục tiêu: O(log n) cho mỗi truy vấn.''','- Dòng 1: hai số nguyên `n` và `Q`.\n- Dòng 2: `n` số nguyên không giảm.\n- Dòng 3: `Q` giá trị `x`.','`Q` dòng, mỗi dòng hai số.','- `1 ≤ n, Q ≤ 10^5`\n- `|a[i]|, |x| ≤ 10^9`',
['5 4\n2 4 4 7 9\n4 2 5 9','1 2\n3\n3 -3','6 2\n5 5 5 5 5 5\n5 6'],lambda r,b:(lambda n,q,m:f"{n} {q}\n{J(sorted(r.randint(1,m) for _ in range(n)))}\n{J(r.randint(0,m+1) for _ in range(q))}")(*((24,8,12) if b else (r.randint(1,7),3,5))),s)

def s(t):
    v=I(t);n,k=v[:2];a=v[2:];L=max(a)
    while L and sum(x//L for x in a)<k:L-=1
    return str(L)
P('CH04B-05','Cắt gỗ','Tìm kiếm nhị phân câu trả lời','Trung bình','W7 s30 (vận dụng)','''
Có `n` thanh gỗ dài `a[1..n]`. Cần cắt ra ít nhất `k` đoạn có **cùng độ dài nguyên** `L` (phần thừa bỏ đi, không được nối). Tìm `L` lớn nhất, hoặc in `0` nếu không cắt được với `L ≥ 1`.''','- Dòng 1: hai số nguyên `n` và `k`.\n- Dòng 2: `n` số nguyên dương.','Một số nguyên `L`.','- `1 ≤ n ≤ 10^5`, `1 ≤ k ≤ 10^14`\n- `1 ≤ a[i] ≤ 10^9`',
['4 11\n802 743 457 539','2 10\n3 4','3 3\n5 5 5'],lambda r,b:(lambda n:f"{n} {r.randint(1,60 if b else 15)}\n{J(r.randint(1,200 if b else 12) for _ in range(n))}")(r.randint(8,12) if b else r.randint(1,5)),s)

def s(t):
    a,b=I(t);x=1.0+b**(1/3)
    for _ in range(200):x-=(x**3+a*x-b)/(3*x*x+a)
    return f'{abs(x):.4f}'
P('CH04B-06','Nghiệm của phương trình bậc ba','Tìm kiếm nhị phân trên số thực','Trung bình','W7 s27–29 (vận dụng)','''
Cho hai số nguyên `a ≥ 0`, `b ≥ 1`. Phương trình `x^3 + a·x = b` có đúng một nghiệm thực dương. Hãy tìm nghiệm đó bằng phương pháp chia đôi.''','Một dòng gồm hai số nguyên `a` và `b`.','Nghiệm làm tròn đến đúng 4 chữ số thập phân.','- `0 ≤ a ≤ 1000`\n- `1 ≤ b ≤ 10^9`',
['0 8','1 1','1000 1'],lambda r,b:f"{r.randint(0,1000 if b else 20)} {r.randint(1,10**9 if b else 100)}",s)

def s(t):
    o=[];G=['','A','B']
    while len(G)<20:G.append(G[-2]+G[-1])
    F=[0,1,1]
    while len(F)<90:F.append(F[-1]+F[-2])
    for l in t.split('\n')[1:]:
        n,i=I(l)
        while n>=20:
            if i<=F[n-2]:n-=2
            else:i-=F[n-2];n-=1
        o.append(G[n][i-1])
    return J(o,'\n')
def g(r,big):
    F=[0,1,1]
    while len(F)<90:F.append(F[-1]+F[-2])
    N=[r.randint(20,80) if big else r.randint(1,14) for _ in range(6 if big else 3)];return J([len(N)]+[f'{n} {r.randint(1,F[n])}' for n in N],'\n')
P('CH04B-07','Ký tự thứ i của xâu Fibonacci','Giảm để trị – xâu Fibonacci','Trung bình','W7 s38–41','''
Dãy xâu được định nghĩa: `G(1) = A`, `G(2) = B`, `G(n) = G(n-2) + G(n-1)` (phép `+` là ghép xâu). Vài xâu đầu: `A, B, AB, BAB, ABBAB, ...`

Cho `T` truy vấn `(n, i)`, in ký tự thứ `i` (từ `1`) của `G(n)`.''','- Dòng 1: số nguyên `T`.\n- `T` dòng tiếp theo: hai số nguyên `n i`.','`T` dòng, mỗi dòng một ký tự `A` hoặc `B`.','- `1 ≤ T ≤ 10^4`\n- `1 ≤ n ≤ 80`, `1 ≤ i ≤ |G(n)|`',
['5\n1 1\n2 1\n5 1\n6 5\n6 8','2\n3 1\n3 2','2\n80 1\n80 23416728348467685'],g,s)

def s(t):
    M=10**9+7;n=int(t)
    def f(n):
        if n==0:return 0,1
        a,b=f(n//2);c=a*(2*b-a)%M;d=(a*a+b*b)%M
        return (d,(c+d)%M) if n&1 else (c,d)
    return str(f(n)[0])
P('CH04B-08','Fibonacci với n rất lớn','Nhị phân hàm mũ trên ma trận','Khó','W7 s37 (vận dụng)','''
Dãy Fibonacci: `F(1) = F(2) = 1`, `F(n) = F(n-1) + F(n-2)`. Cho `n`, tính `F(n) mod (10^9 + 7)`.

Gợi ý mục tiêu: O(log n) bằng lũy thừa ma trận 2 × 2.''','Một số nguyên `n`.','Một số nguyên là `F(n) mod (10^9 + 7)`.','- `1 ≤ n ≤ 10^18`',
['10','1','1000000000000000000'],lambda r,b:str(r.randint(10**9,10**17) if b else r.randint(1,200)),s)

# ---------- Chương 4c
def s(t):
    v=I(t);n,x=v[:2];from functools import lru_cache;D=v[2:]
    f=[1]+[0]*x
    for d in D:
        for i in range(d,x+1):f[i]+=f[i-d]
    return str(f[x]%(10**9+7))
P('CH04C-05','Đếm số cách đổi tiền','Quy hoạch động – đổi tiền','Trung bình','W8–9 s29–33 (biến thể)','''
Cho `n` mệnh giá phân biệt, mỗi loại không giới hạn số lượng. Đếm số cách đổi đúng số tiền `x`. Hai cách khác nhau nếu số lượng của ít nhất một mệnh giá khác nhau (**không** phân biệt thứ tự trả). In kết quả theo modulo `10^9 + 7`.''','- Dòng 1: hai số nguyên `n` và `x`.\n- Dòng 2: `n` mệnh giá.','Một số nguyên là số cách theo modulo.','- `1 ≤ n ≤ 100`, `0 ≤ x ≤ 10^5`\n- `1 ≤ mệnh giá ≤ 10^5`',
['3 5\n1 2 5','2 3\n2 4','3 0\n3 5 7'],lambda r,b:(lambda D:f"{len(D)} {r.randint(300,900) if b else r.randint(0,20)}\n{J(D)}")(r.sample(range(1,40 if b else 9),6 if b else r.randint(1,4))),s)

def s(t):
    a=I(t)[1:];n=len(a);b=None
    for r in range(n):
        c=0
        for l in range(r,-1,-1):
            c+=a[l]
            if b is None or c>b[0]:b=(c,l+1,r+1)
    return J(b)
P('CH04C-06','Đoạn con tổng lớn nhất kèm vị trí','Quy hoạch động – Kadane, truy vết','Trung bình','W8–9 s19–27','''
Cho dãy số nguyên `a[1..n]`. Tìm đoạn con liên tiếp **khác rỗng** có tổng lớn nhất và in vị trí của nó.

Nếu có nhiều đoạn cùng đạt tổng lớn nhất, chọn đoạn có đầu phải `R` nhỏ nhất; nếu vẫn còn nhiều, chọn đoạn ngắn nhất.''','- Dòng 1: số nguyên `n`.\n- Dòng 2: `n` số nguyên.','Một dòng gồm ba số: tổng lớn nhất, `L`, `R` (chỉ số từ `1`).','- `1 ≤ n ≤ 10^5`\n- `|a[i]| ≤ 10^4`',
['9\n-2 1 -3 4 -1 2 1 -5 4','3\n-5 -2 -8','5\n0 0 3 -3 3'],lambda r,b:(lambda n:f"{n}\n{J(r.randint(-20,20) if b else r.randint(-4,4) for _ in range(n))}")(r.randint(20,28) if b else r.randint(1,8)),s)

def s(t):
    v=I(t);n=v[0];c=[v[1+i*n:1+i*n+n] for i in range(n)];return str(min(sum(c[i][p[i]] for i in range(n)) for p in permutations(range(n))))
P('CH04C-07','Phân công công việc','Quy hoạch động bitmask','Khó','W8–9 s53–60 (vận dụng)','''
Có `n` người và `n` công việc. Người `i` làm việc `j` tốn chi phí `c[i][j]`. Mỗi người làm đúng một việc và mỗi việc do đúng một người làm. Tìm tổng chi phí nhỏ nhất.

Gợi ý mục tiêu: dùng trạng thái là tập việc đã giao, O(n · 2^n).''','- Dòng 1: số nguyên `n`.\n- `n` dòng tiếp theo: dòng `i` gồm `n` số nguyên `c[i][1..n]`.','Một số nguyên là tổng chi phí nhỏ nhất.','- `1 ≤ n ≤ 18`\n- `0 ≤ c[i][j] ≤ 10^6`',
['3\n4 1 3\n2 0 5\n3 2 2','1\n7','2\n1 2\n1 100'],lambda r,b:(lambda n:f"{n}\n"+J((J(r.randint(0,99) for _ in range(n)) for _ in range(n)),'\n'))(7 if b else r.randint(1,5)),s)

def s(t):
    a=I(t)[1:];n=len(a);L=[1]*n
    for i in range(n-1,-1,-1):
        for j in range(i+1,n):
            if a[j]>a[i]:L[i]=max(L[i],L[j]+1)
    k=max(L);o=[];p=-1
    while k:
        i=min((j for j in range(p+1,n) if L[j]>=k and (not o or a[j]>o[-1])),key=lambda j:(a[j],j));o.append(a[i]);p=i;k-=1
    return f'{len(o)}\n{J(o)}'
P('CH04C-08','In dãy con tăng dài nhất','Quy hoạch động – LIS, truy vết','Khó','W8–9 s35–44','''
Cho dãy số nguyên `a[1..n]`. In độ dài và một dãy con **tăng chặt** dài nhất. Nếu có nhiều dãy, in dãy có thứ tự từ điển nhỏ nhất (so sánh lần lượt theo giá trị).''','- Dòng 1: số nguyên `n`.\n- Dòng 2: `n` số nguyên.','- Dòng 1: độ dài dãy con.\n- Dòng 2: các giá trị của dãy con.','- `1 ≤ n ≤ 2000`\n- `|a[i]| ≤ 10^9`',
['6\n2 0 6 1 2 9','4\n5 4 3 3','6\n3 4 1 2 5 5'],lambda r,b:(lambda n:f"{n}\n{J(r.randint(1,60) if b else r.randint(1,7) for _ in range(n))}")(r.randint(20,26) if b else r.randint(1,7)),s)

def s(t):
    X,Y=t.split('\n');n,m=len(X),len(Y);f=[[i+j if not i*j else 0 for j in range(m+1)] for i in range(n+1)]
    for i in range(1,n+1):
        for j in range(1,m+1):f[i][j]=f[i-1][j-1] if X[i-1]==Y[j-1] else 1+min(f[i-1][j],f[i][j-1])
    return str(f[n][m])
P('CH04C-09','Biến đổi xâu bằng xóa và chèn','Quy hoạch động – LCS','Trung bình','W8–9 s45–49 (vận dụng)','''
Cho hai xâu `X` và `Y`. Mỗi bước được xóa một ký tự bất kỳ hoặc chèn một ký tự bất kỳ vào vị trí bất kỳ của `X`. Tìm số bước ít nhất để biến `X` thành `Y`.''','- Dòng 1: xâu `X`.\n- Dòng 2: xâu `Y`.','Một số nguyên là số bước ít nhất.','- `1 ≤ |X|, |Y| ≤ 1000`\n- Các xâu chỉ gồm chữ cái thường.',
['abcb\nbdcab','aaa\nbb','algorithm\nalgorithm'],lambda r,b:f"{ab(r,r.randint(15,25) if b else r.randint(1,7))}\n{ab(r,r.randint(15,25) if b else r.randint(1,7))}",s)
