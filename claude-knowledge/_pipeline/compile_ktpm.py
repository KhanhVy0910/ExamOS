"""Biên dịch ktpm/a*.txt -> ktpm/explanations.json.
Dòng: `N KHOA|trang|vì sao đúng|X: vì sao sai|...`  trang '-gt' = giáo trình không có mục này.
Số N ánh xạ qua ktpm/groups.json; câu trùng trong nhóm khớp phương án theo nội dung."""
import json,re,glob,sys,difflib,unicodedata
G=json.load(open('ktpm/groups.json',encoding='utf8'))
Q={q['id']:q for q in json.load(open('../../knowledge-base/data/questions.json',encoding='utf8'))}
def nz(s): return re.sub(r'\W+','',unicodedata.normalize('NFC',s or '').lower())
def grp(n): return G[str(n)] if isinstance(G,dict) else G[n-1]
def pages(s):
    r=[]
    for a in s.split(','):
        x=[int(v) for v in a.split('-')]; r+=range(x[0],x[-1]+1)
    return r
E={};err=[];seen=set();NOTE='Giáo trình IT3180 không có mục riêng cho nội dung này; lời giải dựa trên kiến thức chuẩn của môn.'
raw={}
for f in sorted(glob.glob('ktpm/a*.txt')):
    for ln in open(f,encoding='utf8'):
        ln=ln.rstrip('\n')
        if not ln.strip() or ln[0]=='#': continue
        c=ln.split('|'); m=re.match(r'(\d+) (!?[A-Z]+/?|0)$',c[0])
        if not m or len(c)<3: err.append(f'{f}: sai cú pháp: {ln[:70]}'); continue
        n=int(m[1])
        if n in raw: err.append(f'#{n} lặp')
        op={}
        for x in c[3:]:
            k=re.match(r'([A-Z]): (.+)',x)
            if not k: err.append(f'#{n} phương án sai cú pháp: {x[:50]}'); continue
            op[k[1]]=k[2]
        raw[n]=(m[2],c[1].strip(),c[2].strip(),op)
def emit(q,key,pg,why,op,tag):
    ks=[o['key'] for o in q['options']]
    ov=key[0]=='!';one='/' in key;key=key.strip('!/').replace('0','')
    if key=='' and not op: op={}
    if any(k not in ks for k in list(key)+list(op)): err.append(f'{tag} khoá/phương án ngoài đề {key} {list(op)} {ks}');return
    miss=[k for k in ks if k not in key and k not in op]
    if miss and key: err.append(f'{tag} thiếu lý do {miss}')
    if any(k in key for k in op): err.append(f'{tag} phương án đúng bị ghi là sai: {[k for k in op if k in key]}')
    if q['answer_status']=='verified_from_source':
        src=''.join(k for k in ks if any(o['key']==k and o['is_correct'] for o in q['options']))
        if ''.join(sorted(key))!=''.join(sorted(src)) and not ov: err.append(f'{tag} khoá soạn {key} != nguồn {src}')
    cur=q['source_answer'] if q['conflict_with_source'] else q['correct_answer']
    if ov and ''.join(sorted(cur or ''))==''.join(sorted(key)):  # câu cùng nhóm nhưng khoá nguồn vốn đúng
        ov=False;why=re.split(r' Đây cũng là đáp án| Khóa LMS',why)[0];op={k:re.sub(r'^Khóa LMS chọn, nhưng (.)',lambda m:m[1].upper(),v) for k,v in op.items()}
    ps=[] if pg=='-gt' else pages(pg)
    if any(not 11<=p<=305 for p in ps): err.append(f'{tag} trang ngoài khoảng {pg}')
    E[q['id']]={'conflict':ov,'any':one,'key':''.join(k for k in ks if k in key),'why':why,'options':{k:op[k] for k in ks if k in op},'pages':ps,'note':NOTE if pg=='-gt' else None}
for n,(key,pg,why,op) in raw.items():
    ids=grp(n); q0=Q[ids[0]]; emit(q0,key,pg,why,op,f'#{n}')
    t0={o['key']:nz(o['text']) for o in q0['options']}
    for i in ids[1:]:
        q=Q[i]; mp={}
        for o in q['options']:
            b=max(t0,key=lambda k:difflib.SequenceMatcher(None,t0[k],nz(o['text'])).ratio()) if t0 else None
            r=difflib.SequenceMatcher(None,t0[b],nz(o['text'])).ratio() if b else 0
            if r<.8 or b in mp.values(): err.append(f'#{n} {i} không khớp {o["key"]} r={r:.2f}'); continue
            mp[o['key']]=b
        if len(mp)==len(q['options']):
            emit(q,('!' if key[0]=='!' else '')+(''.join(k for k,b in mp.items() if b in key.strip('!/')) or '0')+('/' if '/' in key else ''),pg,why,{k:op[b] for k,b in mp.items() if b in op},f'#{n}/{i}')
# câu gần trùng (≈m): lấy từ câu m nếu chưa soạn riêng
D={}
for ln in open('ktpm/dump.txt',encoding='utf8'):
    m=re.match(r'#(\d+) .*≈(\d+)',ln)
    if m: D[int(m[1])]=int(m[2])
def root(n):
    while n in D and n not in raw: n=D[n]
    return n
for n in D:
    m=root(n)
    if n in raw or m not in raw: continue
    key,pg,why,op=raw[m]; q0=Q[grp(m)[0]]; t0={o['key']:nz(o['text']) for o in q0['options']}
    for i in grp(n):
        q=Q[i];mp={}
        for o in q['options']:
            b=max(t0,key=lambda k:difflib.SequenceMatcher(None,t0[k],nz(o['text'])).ratio()) if t0 else None
            r=difflib.SequenceMatcher(None,t0[b],nz(o['text'])).ratio() if b else 0
            if r<.75 or b in mp.values(): err.append(f'#{n}≈{m} {i} không khớp {o["key"]} "{o["text"][:40]}" r={r:.2f}');continue
            mp[o['key']]=b
        if len(mp)==len(q['options']):
            # thư từ phương án trong lời giải (A, B…) chỉ đúng với câu gốc
            emit(q,('!' if key[0]=='!' else '')+(''.join(k for k,b in mp.items() if b in key.strip('!/')) or '0')+('/' if '/' in key else ''),pg,why,{k:op[b] for k,b in mp.items() if b in op},f'#{n}≈{m}/{i}')
# lời giải nhắc chữ cái phương án sẽ sai ở câu bị đảo thứ tự
for n,(key,pg,why,op) in raw.items():
    kin=len(grp(n))>1 or n in D.values()
    for t in [why,*op.values()]:
        if re.search(r'\b(Đã có|phương án|Phương án|cả) [A-F]\b|\b[A-F] (và|đúng|sai)\b [A-F]?\s*(sai|đúng)?',t) and kin: err.append(f'#{n} nhắc chữ cái: {t[:60]}')
json.dump(E,open('ktpm/explanations.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
mcq=[q for q in Q.values() if q['subject_id']=='ktpm' and q['options']]
N=len(G); last=max(raw)
print('dòng',len(raw),'→ câu',len(E),'/',len(mcq),'| số thiếu ≤',last,':',[n for n in range(1,last+1) if n not in raw and root(n) not in raw])
print('LỖI',len(err));print('\n'.join(err[:60]))
