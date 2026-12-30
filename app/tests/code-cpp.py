"""Biên dịch và chấm mọi khối cpp trong lời giải bài luyện code bằng bộ test của đề: python -X utf8 tests/code-cpp.py [lọc]
Khối cpp ngoài các bài có bộ test (bài học, câu lý thuyết) chỉ kiểm biên dịch."""
import re,sys,glob,json,subprocess,tempfile,os,time,hashlib,concurrent.futures as F
flt=sys.argv[1] if len(sys.argv)>1 else ''
Q={q['id']:q for q in json.load(open('.generated/kb/q-ttud.json',encoding='utf8'))}
J=[]
for f in glob.glob('content/**/*.md',recursive=True):
    for sec in re.split(r'^(?=## )',open(f,encoding='utf8').read(),flags=re.M):
        n=sec.split('\n')[0][3:].strip()
        for k,c in enumerate(re.findall(r'```cpp\n(.*?)```',sec,re.S)):
            if flt in f+n: J.append((n or f,k,c,(Q.get(n) or {}).get('practice')))
T=os.path.join(tempfile.gettempdir(),'examos-cpp');os.makedirs(T,exist_ok=True)
norm=lambda s:[l.split() for l in s.strip().split('\n')]
def run(j):
    n,k,c,p=j;full='main(' in c
    if '#include' not in c:c='#include <bits/stdc++.h>\nusing namespace std;\n'+c
    b=os.path.join(T,hashlib.md5(c.encode()).hexdigest());exe=b+'.exe'
    if not os.path.exists(exe) and not os.path.exists(b+'.o'):   # đã dịch rồi thì dùng lại
        open(b+'.cpp','w',encoding='utf8').write(c)
        r=subprocess.run(['g++','-std=c++17','-O2','-Wall','-Wno-unused-result',b+'.cpp']+(['-Wl,--stack=268435456','-o',exe] if full else ['-c','-o',b+'.o']),capture_output=True,text=True,encoding='utf8',errors='replace')
        if r.returncode:return n,'KHÔNG DỊCH ĐƯỢC\n'+r.stderr[:900]
        if 'warning' in r.stderr:print('  cảnh báo',n,r.stderr[:300])
    if not (full and p):return n,None
    for t in p['tests']:
        s=time.time()
        try:r=subprocess.run([exe],input=t['input'],capture_output=True,text=True,timeout=10)
        except subprocess.TimeoutExpired:return n,f"test {t['test']}: quá 10 giây"
        if r.returncode or norm(r.stdout)!=norm(t['output']):return n,f"test {t['test']}: mã {r.returncode}\nra  {r.stdout[:200]}\ncần {t['output'][:200]}"
    return n,None
s=time.time()
with F.ThreadPoolExecutor(5) as ex:R=list(ex.map(run,J))
bad=[r for r in R if r[1]]
for n,e in bad:print('HỎNG',n,e)
done={n for n,_,c,p in J if p and 'main(' in c}
print(f"{len(J)} khối cpp, {len(done)} bài chấm bằng test, hỏng {len(bad)}, {time.time()-s:.0f} giây")
sys.exit(bool(bad))
