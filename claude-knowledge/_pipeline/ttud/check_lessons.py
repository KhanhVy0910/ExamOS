"""Trích mọi khối ```cpp trong bài học và biên dịch thử (song song). Dùng: python check_lessons.py <thư mục tạm>"""
import re,glob,os,sys,subprocess
from concurrent.futures import ThreadPoolExecutor
from build_lessons import OUT
T=sys.argv[1];os.makedirs(T,exist_ok=True);L=[]
for f in sorted(glob.glob(OUT+'/*.md')):
    n=os.path.basename(f)[:-3]
    for k,b in enumerate(re.findall(r'^```cpp\n(.*?)^```',open(f,encoding='utf8').read(),re.S|re.M)):
        p=f'{T}/{n.split("-")[0]}_{k}.cpp';h='' if '#include' in b else '#include <bits/stdc++.h>\nusing namespace std;\n'
        open(p,'w',encoding='utf8').write(h+b);L.append((p,b))
def go(x):
    p,b=x;r=subprocess.run(['g++','-std=c++17','-Wall','-fsyntax-only',p],capture_output=True,text=True,encoding='utf8')
    return os.path.basename(p),len(b.splitlines()),'main' if 'int main' in b else '','LỖI' if r.returncode else 'OK',[l[-110:] for l in r.stderr.splitlines() if 'error' in l][:4]
with ThreadPoolExecutor(6) as ex:
    for r in ex.map(go,L): print(*r)
