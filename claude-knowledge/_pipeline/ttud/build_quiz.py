"""Biên dịch mcq_*.txt + 80 bài luyện code -> applied-algorithms/{quiz,practice}/*.json, *.md. Dùng: python build_quiz.py <thư mục tạm>
Dòng R: chạy khối C++ trong đề và so với phương án đúng. Dòng V: tính biểu thức Python và so với phương án đúng."""
import re,glob,json,os,sys,random,subprocess,collections as C
from itertools import permutations,combinations
from math import ceil,log2
from concurrent.futures import ThreadPoolExecutor
from build_lessons import OUT,SRC
ROOT=OUT.replace('/lessons','');T=sys.argv[1];os.makedirs(T,exist_ok=True)
# ---- hàm kiểm chứng
def greedy(D,x):
    c=0
    for d in D:c+=x//d;x%=d
    return c if x==0 else -1
def mincoin(D,x):
    f=[0]
    for i in range(1,x+1):f.append(1+min(f[i-d] for d in D if d<=i))
    return f[x]
def tails(a,strict=True):
    t=[]
    for x in a:
        k=next((i for i,y in enumerate(t) if y>=x),len(t));t[k:k+1]=[x]
    return t
def lis(a): return max(k for k in range(1,len(a)+1) for c in combinations(a,k) if all(x<y for x,y in zip(c,c[1:])))
def lcs(a,b):
    sub=lambda s:{''.join(c) for k in range(len(s)+1) for c in combinations(s,k)}
    return max(map(len,sub(a)&sub(b)))
def fibs(n): return 'A' if n==1 else 'B' if n==2 else fibs(n-2)+fibs(n-1)
def reach(n,E):
    R={i:{i} for i in range(1,n+1)}
    for _ in range(n):
        for a,b in E:
            for i in R:
                if a in R[i]:R[i].add(b)
    return R
def scc(n,E): R=reach(n,E);return len({frozenset(j for j in R[i] if i in R[j]) for i in R})
def bridges(n,E):
    cc=lambda E:scc(n,E+[(b,a) for a,b in E]);return sum(cc([f for f in E if f!=e])>cc(E) for e in E)
def tarjan_nostack():
    g={1:[2,3],2:[],3:[2]};N={};L={};S=[];o=[]
    def d(u):
        N[u]=L[u]=len(N)+1;S.append(u)
        for v in g[u]:
            if v not in N:d(v);L[u]=min(L[u],L[v])
            else:L[u]=min(L[u],N[v])
        if N[u]==L[u]:
            c=[]
            while u not in c:c.append(S.pop())
            o.append(sorted(c))
    d(1);return 'Gộp nhầm 1 và 3 vào một thành phần' if o==[[2],[1,3]] else o
def diam(n,E):
    def f(u,p):return max([w+f(b if a==u else a,u) for a,b,w in E if u in(a,b) and p not in(a,b)] or [0])
    return max(f(u,0) for u in range(1,n+1))
def mincut(n,E): return min(sum(c for a,b,c in E if a in S and b not in S) for k in range(n-1) for q in combinations(range(1,n-1),k) for S in [{0,*q}])
def shoelace(P): return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(P,P[1:]+P[:1])))/2
def last(p,s): return ', '.join(str(p.rfind(c)) for c in s)
def pi(p): return ' '.join(str(max(k for k in range(q) if p[:k]==p[q-k:q])) for q in range(1,len(p)+1))
nz=lambda s:' '.join(str(s).replace('−','-').split())
def split(l):   # tách ở ' | ' nằm ngoài dấu `
    d=False
    for i,c in enumerate(l):
        if c=='`':d=not d
        elif not d and l[i:i+3]==' | ':return l[:i].strip(),l[i+3:].strip()
    raise ValueError(l)
def pages(s):
    r=[]
    for z in s.split(';'):
        w,p=z.split(':');q=[]
        for x in p.split(','):a,_,b=x.partition('-');q+=range(int(a),int(b or a)+1)
        r.append({'source_id':'src-ttud-w'+w.strip().lstrip('w'),'pages':q})
    return r
def parse():
    o=[];n=C.Counter();h=None
    for f in sorted(glob.glob('mcq_?.txt')):
        for b in open(f,encoding='utf8').read().split('\n%%'):
            b=b.strip('\n')
            m=re.match(r'# (\w+) \| (.+?) \| (.+)\n',b)
            if m:h=m.groups();b=b[m.end():]
            if not b.strip():continue
            m=re.match(r'Q\[(\w)\] ([\s\S]*?)\n(?=\+ )',b);assert m,b[:200];L=b[m.end():].split('\n');k=[(l[0],)+split(l[2:]) for l in L if l[:2] in('+ ','- ')];v=[l for l in L if l[:1] in 'VR' and l]
            assert len(k)==4 and [x[0] for x in k].count('+')==1 and len({x[1] for x in k})==4,b
            assert len(k)+len(v)==len([l for l in L if l]),b
            n[h[0]]+=1;i=f"q-ttud-quiz-{h[0]}-{n[h[0]]:02d}";o.append(dict(id=i,ch=h[0],topic=h[1],refs=pages(h[2]),level={'d':'Dễ','t':'Trung bình','k':'Khó'}[m[1]],q=m[2].strip(),k=k,v=v[0] if v else None))
    return o
def verify(x):
    ok=x['k'][0][1] if x['k'][0][0]=='+' else None
    if not x['v']:return None
    if x['v'][0]=='V':r=eval(x['v'][2:]);r=int(r) if isinstance(r,float) and r==int(r) else r
    else:
        p=f"{T}/{x['id']}";c=re.search(r'```cpp\n(.*?)```',x['q'],re.S)[1];open(p+'.cpp','w',encoding='utf8').write('#include <bits/stdc++.h>\nusing namespace std;\nint main(){\n'+c+'}\n')
        g=subprocess.run(['g++','-std=c++17','-o',p+'.exe',p+'.cpp'],capture_output=True,text=True,encoding='utf8');assert not g.returncode,(x['id'],g.stderr[:500]);r=subprocess.run([p+'.exe'],capture_output=True,text=True,timeout=10).stdout
    return nz(r)==nz(ok),nz(r),ok
P_SL={'P.01.01.01':'01:7-12','P.02.02.01':'02:5-6','P.02.02.02':'02:7-9','P.02.02.03':'02:10-12','P.02.02.04':'02:13-14','P.02.03.01':'03:5-10','P.02.03.02':'03:11-20','P.08.13.05':'13:19-25','P.08.13.06':'13:26-32','TSP':'08-09:54-63','W14':'14:5-47','biến thể không trọng số W12':'12:22-24'}
def slide(s):
    m=re.findall(r'W([\d–]+) s([\d–]+)',s)
    if m:return pages(';'.join(('08-09' if '–' in a or a=='8' else f'{int(a):02d}')+':'+b.replace('–','-') for a,b in m))
    m=re.search(r'\((.*?)\)',s);return pages(P_SL[m[1]]) if m and m[1] in P_SL else []
AGT={'CH01-01':'Tràn số và kiểu dữ liệu','CH01-02':'stack','CH01-03':'map, sắp xếp','CH02-01':'Mảng cộng dồn 1D','CH02-02':'Mảng cộng dồn 2D','CH02-03':'Hai con trỏ ngược chiều','CH02-04':'Hai con trỏ cùng chiều','CH02-05':'RMQ – Sparse Table','CH02-06':'Segment Tree','CH03-01':'Quay lui liệt kê','CH03-02':'Quay lui – N quân hậu','CH03-03':'Nhánh và cận – TSP','CH04A-01':'Tham lam – chọn công việc','CH04A-02':'Tham lam – lập lịch','CH04A-03':'Tham lam – priority_queue','CH04B-01':'Lũy thừa nhị phân','CH04B-02':'Merge Sort – nghịch thế','CH04B-03':'Đoạn con tổng lớn nhất','CH04C-01':'Quy hoạch động – cái túi','CH04C-02':'Quy hoạch động – LIS','CH04C-03':'Quy hoạch động – LCS','CH04C-04':'Quy hoạch động – đổi tiền','CH05A-01':'BFS (bổ trợ)','CH05A-02':'DFS – liên thông, chu trình','CH05A-03':'Dijkstra (bổ trợ)','CH05A-04':'Kruskal – DSU (bổ trợ)','CH05B-01':'Luồng cực đại – Edmonds–Karp','CH05B-02':'Cặp ghép hai phía – Kuhn','CH06-01':'Bao lồi','CH06-02':'Điểm trong đa giác lồi','CH07-01':'KMP – tìm mọi vị trí','CH07-02':'Tiền tố – Trie hoặc băm','CH07-03':'KMP – chu kỳ xâu'}
def practice():
    o=[]
    D=json.load(open(SRC+'/luyen-code/problems-index.json',encoding='utf8'));D=D if isinstance(D,list) else D['problems']
    for p in D:
        t=open(f"{SRC}/luyen-code/{p['file']}",encoding='utf8').read().replace('\r\n','\n');b=re.search(r'\n## '+re.escape(p['id'])+r':.*?(?=\n## TTUD|\Z)',t,re.S)[0]
        S=lambda h:re.search(r'\n### '+h+r'\s*\n(.*?)(?=\n### |\Z)',b,re.S)[1].strip();i=p['id'][5:]
        o.append(dict(id=i,title=p['title'],topic=AGT[i],difficulty=p['difficulty'],source=p['source'],author='antigravity',from_slide=p['source'].startswith('Từ slide'),statement=S('Đề bài'),input_format=S('Input'),output_format=S('Output'),constraints=S('Ràng buộc'),tests=p['tests']))
    for p in json.load(open(ROOT+'/practice/problems.json',encoding='utf8')): o.append({**p,'author':'claude','from_slide':False})
    o.sort(key=lambda p:p['id'])
    for p in o:p['lecture_refs']=slide(p['source']);assert len(p['tests'])==5,p['id']
    return o
TT={'ch01':'Chương 1','ch02':'Chương 2','ch03':'Chương 3','ch04a':'Chương 4a','ch04b':'Chương 4b','ch04c':'Chương 4c','ch05a':'Chương 5a','ch05b':'Chương 5b','ch06':'Chương 6','ch07':'Chương 7','ch08':'Chương 8'}
if __name__=='__main__':
    Q=parse();bad=0;nv=0
    with ThreadPoolExecutor(6) as e:
        for x,r in zip(Q,e.map(verify,Q)):
            if r:nv+=1
            if r and not r[0]:bad+=1;print('SAI',x['id'],r)
    out=[];pos=C.Counter()
    for j,x in enumerate(Q):
        r=random.Random(x['id']);c=[k for k in x['k'] if k[0]=='+'][0];w=[k for k in x['k'] if k[0]=='-'];r.shuffle(w)
        bl=j//4;q=[0,1,2,3];random.Random(bl).shuffle(q);p=q[j%4];w.insert(p,c);pos['ABCD'[p]]+=1
        out.append(dict(id=x['id'],chapter=x['ch'],topic=x['topic'],difficulty=x['level'],question_text=x['q'],options=[{'key':'ABCD'[n],'text':k[1]} for n,k in enumerate(w)],answer='ABCD'[p],why_correct=c[2],why_wrong={'ABCD'[n]:k[2] for n,k in enumerate(w) if n!=p},lecture_refs=x['refs'],checked_by={'R':'run','V':'compute'}.get((x['v'] or ' ')[0],'review')))
    print(len(Q),'câu; kiểm bằng máy',nv,'sai',bad,dict(pos));assert not bad
    pr=practice();os.makedirs(ROOT+'/quiz',exist_ok=True);W=lambda f,s:open(f'{ROOT}/{f}','w',encoding='utf8',newline='\n').write(s)
    W('quiz/questions.json',json.dumps(out,ensure_ascii=False,indent=1));W('practice/all-problems.json',json.dumps(pr,ensure_ascii=False,indent=1))
    def rng(p):
        o=[]
        for x in p:
            if o and o[-1][1]==x-1:o[-1][1]=x
            else:o.append([x,x])
        return ', '.join(f'{a}–{b}' if b>a else str(a) for a,b in o)
    rf=lambda R:'; '.join('W'+r['source_id'][10:].replace('08-09','8–9').lstrip('0')+' s'+rng(r['pages']) for r in R)
    for c,t in TT.items():
        o=[f'# {t}: câu trắc nghiệm','','Claude soạn dựa trên slide. Bấm "Đáp án" để xem giải thích.',''];g=None
        for n,x in enumerate([x for x in out if x['chapter']==c],1):
            if x['topic']!=g:g=x['topic'];o+=[f'## {g}','']
            o+=[f"**Câu {n}** ({x['difficulty']}). {x['question_text']}",'']+[f"- {k['key']}. {k['text']}" for k in x['options']]+['','<details><summary>Đáp án</summary>','',f"**{x['answer']}**. {x['why_correct']}",'']+[f"- {k}: {v}" for k,v in x['why_wrong'].items()]+['',f"Slide: {rf(x['lecture_refs'])}",'','</details>','']
        W(f'quiz/{c}.md','\n'.join(o))
        P=[p for p in pr if p['id'].split('-')[0].lower()==c];o=[f'# {t}: bài luyện code','','Mỗi bài có 5 test. Không kèm lời giải.','']
        for p in P:
            o+=[f"## {p['id']}: {p['title']}",'',f"Chủ đề: {p['topic']}. Độ khó: {p['difficulty']}. Nguồn: {p['source']}.",'',p['statement'],'','**Input**','',p['input_format'],'','**Output**','',p['output_format'],'','**Ràng buộc**','',p['constraints'],'']
            for z in p['tests']:o+=[f"**Test {z['test']}**",'','```text',z['input'],'```','','Kết quả:','','```text',z['output'],'```','']
        W(f'practice/{c}.md','\n'.join(o))
    print(len(pr),'bài;',C.Counter(p['id'].split('-')[0] for p in pr),'không có slide:',[p['id'] for p in pr if not p['lecture_refs']])
