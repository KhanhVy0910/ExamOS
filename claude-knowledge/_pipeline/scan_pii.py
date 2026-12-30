# tìm email/MSSV trong lớp chữ của mọi PDF gốc, in vị trí theo trang (không in giá trị)
import json,re,os,sys,pymupdf
H=os.path.dirname(os.path.abspath(__file__));M=json.load(open(H+'/manifest.json',encoding='utf8'))
R=re.compile(r'[\w.+-]+@[\w.-]+\.\w+|(?<!\d)20[12]\d{5,6}(?!\d)')
out={}
for d in M:
    p=d['local']
    if not p.lower().endswith('.pdf') or not os.path.exists(p):continue
    try:doc=pymupdf.open(p)
    except Exception as e:print('!',d['id'],e);continue
    for i,pg in enumerate(doc,1):
        for w in pg.get_text('words'):
            m=R.search(w[4])
            if m:out.setdefault(d['id'],{}).setdefault(i,[]).append((['mssv','email']['@' in m[0]],[round(x) for x in w[:4]]))
json.dump(out,open(H+'/pii_hits.json','w'),indent=0)
for k,v in out.items():print(k,{a:[x[0] for x in b][:3] for a,b in list(v.items())[:4]},len(v))
