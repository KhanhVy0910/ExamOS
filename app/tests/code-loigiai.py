"""Chạy thử mọi khối python trong lời giải và bài học: python -X utf8 tests/code-loigiai.py [lọc] """
import re,sys,glob,subprocess,concurrent.futures as F
flt=sys.argv[1] if len(sys.argv)>1 else ''
J=[]
for f in glob.glob('content/**/*.md',recursive=True):
    for sec in re.split(r'^(?=## )',open(f,encoding='utf8').read(),flags=re.M):
        for c in re.findall(r'```python\n(.*?)```',sec,re.S):
            n=sec.split('\n')[0]
            if flt in f+n: J.append((n,c))
def run(j):
    r=subprocess.run([sys.executable,'-X','utf8','-c',j[1]],capture_output=True,text=True,encoding='utf8',timeout=100);return j[0],r
with F.ThreadPoolExecutor(3) as ex:
    bad=0
    for n,r in ex.map(run,J):
        print('==',n,'OK' if r.returncode==0 else 'HỎNG');print((r.stdout+r.stderr[-800:]).strip());bad+=r.returncode!=0
sys.exit(bad>0)
