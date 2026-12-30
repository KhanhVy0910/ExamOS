"""python lec.py <ký tự/trang> <trang>...: in rút gọn các trang ce-lec"""
import re,sys
t=open('../communication-engineering/sources/ce-lec.md',encoding='utf8').read()
P=re.split(r'^## (?:Trang|Slide) (\d+).*$',t,flags=re.M)
D={int(P[i]):P[i+1] for i in range(1,len(P),2)}
a=int(sys.argv[1])
for r in sys.argv[2:]:
    n=int(r);x=' '.join(l.strip() for l in D[n].split('\n')[4:] if len(l.strip())>9 and not l.startswith(('<a','![')))
    print(f'[{n}]',x[:a])
