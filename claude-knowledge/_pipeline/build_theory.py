"""Biên dịch theory/<mã>*.txt → <môn>/theory/chNN.md, glossary.json, formulas.json, flashcards.json. Kiểm: trang tồn tại, hình tồn tại, $ và ngoặc LaTeX cân, đủ cột."""
import re,json,glob,os,sys
from kbload import SUB,VN,O,H,J
CH={}
E=[]
def main():
    PG={}
    for s,c in SUB.items():
        for x in J(f'{O}/{s}/inventory.json'): PG[x['id']]=x['pages'] or 9999
    for s,c in SUB.items():
        F=sorted(glob.glob(f'{H}/theory/{c}-*.txt'))
        if not F: continue
        T='\n'.join(open(f,encoding='utf8').read() for f in F);os.makedirs(f'{O}/{s}/theory',exist_ok=True)
        G,FO,FC,L=[],[],[],[]
        def pages(t,src,w):
            R=[]
            for p in re.split(r'\s*[;,]\s*',t.strip()):
                m=re.fullmatch(r'(?:([a-z][\w-]*):)?(\d+)(?:[-–](\d+))?',p)
                if not m: E.append((w,'trang',p));continue
                d=m[1] or src
                if d not in PG or int(m[3] or m[2])>PG[d]: E.append((w,'ngoài tài liệu',d,p))
                src2=d;R.append({'doc':d,'pages':[int(m[2])]+([int(m[3])] if m[3] else [])})
            return R
        def tex(t,w):
            if t.count('{')!=t.count('}'): E.append((w,'ngoặc',t[:60]))
        for blk in re.split(r'(?m)^@@ch ',T)[1:]:
            h,b=blk.split('\n',1);n,title=h.split(' ',1);n=int(n);cid=f'{c}-ch{n:02d}';P=re.split(r'(?m)^@@(\w+) ?(.*)\n',b);S={}
            for i in range(1,len(P),3): S[P[i]]=(P[i+1],P[i+2])
            src=S['src'][0].strip();md=S['src'][1].strip()
            def fig(m):
                a=m[1].split(':');d,p=(a if len(a)==2 else (src,a[0]));f=f'{O}/{s}/assets/{d}/p{int(p):04d}.webp'
                if not os.path.exists(f): E.append((cid,'thiếu hình',d,p))
                return f'![{m[2]} ({d} tr. {p})](../assets/{d}/p{int(p):04d}.webp)'
            md=re.sub(r'\{fig:([^|}]+)\|([^}]+)\}',fig,md)
            for l in md.split('\n'):
                if l.count('$')%2 : E.append((cid,'$ lẻ',l[:70]))
            for m in re.finditer(r'\(tr\. ([^)]+)\)',md):
                pages(re.sub(r'\s+','',m[1]).replace('tr.',''),src,cid)
            def rows(k,nc):
                R=[]
                for l in S.get(k,('',''))[1].strip().split('\n'):
                    if not l.strip(): continue
                    a=[z.strip() for z in l.split(' :: ')]
                    if len(a) not in nc: E.append((cid,k,len(a),l[:70]));continue
                    R.append(a)
                return R
            for i,a in enumerate(rows('terms',(3,)),1): G.append(dict(id=f'concept-{cid}-{i:02d}',subject=s,chapter=n,term=a[0],definition=a[1],refs=pages(a[2],src,a[0]),origin='curated_from_source'))
            for i,a in enumerate(rows('formulas',(5,6)),1):
                tex(a[1],a[0]);FO.append(dict(id=f'formula-{cid}-{i:02d}',subject=s,chapter=n,name=a[0],latex=a[1],conditions=a[2],variables=[z.strip() for z in a[3].split(';') if z.strip() and z.strip()!='-'],example=a[5] if len(a)>5 else None,refs=pages(a[4],src,a[0]),origin='curated_from_source'))
            for i,a in enumerate(rows('cards',(3,)),1): FC.append(dict(id=f'fc-{cid}-q{i:02d}',subject=s,chapter=n,front=a[0],back=a[1],refs=pages(a[2],src,a[0]),kind='question',origin='curated_from_source'))
            tips=S.get('tips',('',''))[1].strip()
            out=f'# Chương {n}. {title}\n\n- Môn: {VN[s]} · ID: `lesson-{cid}`\n- Nguồn chính: `{src}`; số trang trong ngoặc là trang tệp PDF, trùng `## Trang N` trong `sources/{src}.md`.\n\n{md}\n'
            if tips: out+=f'\n## Lưu ý khi làm bài (Claude bổ sung, không trích từ bài giảng)\n{tips}\n'
            open(f'{O}/{s}/theory/ch{n:02d}.md','w',encoding='utf8',newline='\n').write(out);L.append(dict(id=f'lesson-{cid}',chapter=n,title=title,file=f'theory/ch{n:02d}.md',source=src))
        for g in G: FC.append(dict(id=g['id'].replace('concept','fc')+'t',subject=s,chapter=g['chapter'],front=f"{g['term']} là gì?",back=g['definition'],refs=g['refs'],kind='term',origin='derived'))
        for g in FO: FC.append(dict(id=g['id'].replace('formula','fc')+'f',subject=s,chapter=g['chapter'],front=f"Công thức: {g['name']}",back=f"$${g['latex']}$$\n\nĐiều kiện: {g['conditions']}",refs=g['refs'],kind='formula',origin='derived'))
        FC.sort(key=lambda x:x['chapter'])
        for nme,d in(('glossary',G),('formulas',FO),('flashcards',FC),('lessons',L)):
            assert len({x['id'] for x in d})==len(d);json.dump(d,open(f'{O}/{s}/{nme}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
        print(s,'chương',len(L),'thuật ngữ',len(G),'công thức',len(FO),'thẻ',len(FC))
    print('LỖI:',*(E or ['không']),sep='\n')
if __name__=='__main__': main()
