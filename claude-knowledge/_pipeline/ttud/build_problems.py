"""Sinh 5 test cho mỗi bài luyện code mới và đối chiếu lời giải Python với lời giải tham chiếu C++ (dùng mã trong bài học).
Dùng: python build_problems.py <thư mục tạm>. Ghi claude-knowledge/applied-algorithms/practice/problems.json khi mọi bài khớp."""
import sys,os,re,glob,json,random,subprocess
from concurrent.futures import ThreadPoolExecutor
from problems_b import B
from refs import R,PRE
from build_lessons import OUT
T=sys.argv[1];os.makedirs(T,exist_ok=True)
BL={}
for f in glob.glob(OUT+'/*.md'):
    for k,b in enumerate(re.findall(r'^```cpp\n(.*?)^```',open(f,encoding='utf8').read(),re.S|re.M)): BL[f"{os.path.basename(f).split('-')[0]}_{k}"]=b
nz=lambda s:'\n'.join(' '.join(l.split()) for l in s.strip().splitlines()).strip()
def go(b):
    use,main=R[b['id']];p=f"{T}/{b['id']}"
    src='#include <bits/stdc++.h>\nusing namespace std;typedef long long ll;\n'+'\n'.join(PRE.get(u) or re.sub(r'^#include.*$|^using namespace std;','',BL[u],flags=re.M) for u in use)+'\nint main(){'+main+'}\n'
    if not (os.path.exists(p+'.cpp') and open(p+'.cpp',encoding='utf8').read()==src and os.path.exists(p+'.exe')):
        open(p+'.cpp','w',encoding='utf8').write(src);r=subprocess.run(['g++','-std=c++17','-O1','-Wl,--stack,268435456','-o',p+'.exe',p+'.cpp'],capture_output=True,text=True,encoding='utf8')
        if r.returncode: return b['id'],'BIÊN DỊCH LỖI '+r.stderr[:400],None
    rn=random.Random(b['id']);ins=list(b['tests']);tries=0
    while len(ins)<5:   # test 4-5 lớn hơn; ưu tiên đáp án khác các test đã có
        x=b['rnd'](rn,True);y=nz(b['sol'](x));tries+=1
        if x not in ins and (tries>30 or y not in {nz(b['sol'](i)) for i in ins}): ins.append(x)
    ex=[b['rnd'](rn,False) for _ in range(40)];bad=[];outs=[]
    for k,i in enumerate(ins+ex):
        want=b['sol'](i).strip();r=subprocess.run([p+'.exe'],input=i+'\n',capture_output=True,text=True,timeout=20)
        if r.returncode or nz(r.stdout)!=nz(want): bad.append((k,i,want,r.stdout[:200],r.returncode))
        if k<5: outs.append(nz(want))
    return b['id'],bad[:2],[{'test':k+1,'input':i,'output':o} for k,(i,o) in enumerate(zip(ins,outs))]
if __name__=='__main__':
    ok=[];n=0
    with ThreadPoolExecutor(6) as e:
        for (i,bad,t),b in zip(e.map(go,B),B):
            if bad: n+=1;print('SAI',i,bad)
            else: ok.append({**{k:v for k,v in b.items() if k not in('tests','rnd','sol')},'tests':t});print(i,'khớp 45',max(len(x['input']) for x in t))
    print('đạt',len(ok),'/',len(B))
    if not n:
        d=OUT.replace('/lessons','/practice');os.makedirs(d,exist_ok=True);json.dump(ok,open(d+'/problems.json','w',encoding='utf8',newline='\n'),ensure_ascii=False,indent=1)
