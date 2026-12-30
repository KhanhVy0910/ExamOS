# python g.py <môn> <tiền tố doc> "regex"… : in trang chứa mẫu
import sys,re,glob
S,P=sys.argv[1:3]
for pat in sys.argv[3:]:
    r=re.compile(pat,re.I);print('##',pat)
    for f in sorted(glob.glob(f'../{S}/sources/{P}*.md')):
        cur=0;o={}
        for l in open(f,encoding='utf8'):
            m=re.match(r'## (?:Trang|Slide) (\d+)',l)
            if m:cur=int(m[1]);continue
            if r.search(l) and not l.startswith('!['):o.setdefault(cur,l.strip()[:110])
        for k,v in list(o.items())[:14]:print(f.split('/')[-1][:-3].split('\\')[-1],k,v)
