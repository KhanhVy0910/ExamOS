import json,glob,os,re,collections
H=os.path.dirname(os.path.abspath(__file__));O=os.path.dirname(H)
S={'communication-engineering':'ce','computer-networks':'cn','information-security':'is','operating-systems':'os'}
n=lambda s:re.sub(r'[\W_]+',' ',s.lower()).strip()
M={d['id']:d for d in json.load(open(H+'/manifest.json',encoding='utf8'))}
PG={}
def pages(d):
    if d not in PG:
        s=set()
        for a,b in re.findall(r'^## (?:Trang|Slide) (\d+)(?:–(\d+))?',open(f"{O}/{M[d]['subject']}/sources/{d}.md",encoding='utf8').read(),re.M): s|=set(range(int(a),int(b or a)+1))
        PG[d]=s
    return PG[d]
err=[]
for sub,pre in S.items():
    Q={}
    for f in glob.glob(f'{O}/{sub}/questions/*.json'):
        d=json.load(open(f,encoding='utf8'));d=d.get('questions',[]) if isinstance(d,dict) else d
        for q in d:
            if isinstance(q,dict) and q.get('options'): Q[q['id']]=q
    key=lambda q:(n(q['stem']),tuple(sorted(n(o['text']) for o in q['options'])),tuple(q.get('images') or []))
    G=collections.defaultdict(list)
    for q in Q.values(): G[key(q)].append(q)
    E={}
    for f in sorted(glob.glob(f'{H}/explanations/{pre}-*.txt')):
        cur=None
        for ln,l in enumerate(open(f,encoding='utf8').read().split('\n'),1):
            w=f'{os.path.basename(f)}:{ln}'
            if l.startswith('@q '):
                i=l[3:].strip()
                if i not in Q: err.append(f'{w} câu lạ {i}');cur=None;continue
                if i in E: err.append(f'{w} trùng {i}')
                cur=E[i]=dict(w=w,x={});continue
            m=re.match(r'(ans|ref|why|[A-J])=(.*)',l)
            if m and cur is not None:
                if len(m[1])==1: cur['x'][m[1]]=m[2]
                else: cur[m[1]]=m[2]
            elif l.strip() and not l.startswith('#'): err.append(f'{w} dòng lạ')
    out={}
    for i,e in E.items():
        q=Q[i];w=e['w'];ks=[o['key'] for o in q['options']];src=q.get('answer');a=[] if e.get('ans')=='-' else e['ans'].split(',') if e.get('ans') else src  # ans=- : không phương án nào đúng
        if not a and e.get('ans')!='-': err.append(f'{w} {i} chưa có đáp án');continue
        miss=[k for k in ks if k not in a and not e['x'].get(k)]
        if miss: err.append(f'{w} {i} thiếu giải thích {miss}')
        if set(a)-set(ks) or set(e['x'])-set(ks): err.append(f'{w} {i} khoá lạ')
        if set(a)&set(e['x']) and len(a)==1: err.append(f'{w} {i} giải thích sai cho đáp án đúng')
        if not e.get('why'): err.append(f'{w} {i} thiếu why')
        refs=[]
        r=e.get('ref','')
        if not r: err.append(f'{w} {i} thiếu ref')
        elif not r.startswith('none|'):
            for t in r.split(';'):
                d,_,p=t.partition(':');x=[int(v) for v in p.split('-')] if re.fullmatch(r'\d+(-\d+)?',p) else []
                if d not in M or not x or not set(range(x[0],x[-1]+1))<=pages(d): err.append(f'{w} {i} ref hỏng {t}')
                else: refs.append(dict(doc=d,pages=list(range(x[0],x[-1]+1))))
        T={o['key']:n(o['text']) for o in q['options']}
        for q2 in G[key(q)]:
            if q2['id']!=i and q2['id'] in E: continue
            K={}
            for o in q2['options']: K.setdefault(n(o['text']),o['key'])
            mp=(lambda k:k) if q2 is q else (lambda k:K[T[k]])
            out[q2['id']]=dict(answer=sorted(mp(k) for k in a),why_correct=e['why'],why_wrong={mp(k):v for k,v in e['x'].items()},lecture_refs=refs,ref_note=r[5:] if r.startswith('none|') else None,origin='claude',conflict_with_source=bool(q2.get('answer')) and set(q2['answer'])!=set(mp(k) for k in a),answer_added=not q2.get('answer'))
    json.dump(out,open(f'{O}/{sub}/explanations.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    print(sub,f'{len(out)}/{len(Q)} câu đã có giải thích')
print('LỖI:',err or 'không')
