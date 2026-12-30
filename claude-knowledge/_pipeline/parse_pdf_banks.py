"""Ngân hàng trắc nghiệm PDF có lớp chữ -> questions/<doc>.json (dựa vào toạ độ + vùng highlight)."""
import re,json,os,sys,unicodedata,warnings,collections
import pymupdf
warnings.filterwarnings('ignore')
H=os.path.dirname(os.path.abspath(__file__));OUT=os.path.dirname(H)
M={d['id']:d for d in json.load(open(H+'/manifest.json',encoding='utf8'))}
OPT=re.compile(r'(?:(?<=\s)|^)([a-hA-H])\s*[.)]\s*(?=\S|$)')
JUNK=re.compile(r'^(-\d+-|Trang \d+ ?\(\d+\)|lOMoARcPSD.*|www\.haiphongit.*|Scan to open.*|Studocu is not.*|Downloaded by.*|\d{1,2})$')
CFG={'cn-bank-a-fixed':dict(q='bold'),'cn-bank-c':dict(q='bold',skip=1,last=31),'cn-bank-crypto':dict(q=r'^Câu\s*(\d+)\s*[.:]\s*',cols=2,yellow=1),
 'os-bank-tn':dict(q=r'^(\d+)\s*\.\s*',inline=1),'os-exam-gk-tanh':dict(q=r'^(\d+)\s*\)\s*',cols=2)}
def norm(s):
    s=unicodedata.normalize('NFC',s.replace('\ufffd',' ').replace('\xa0',' ').replace('\u25a1','').replace('ð','đ').replace('ñ','đ').replace('Ð','Đ'))
    return re.sub(r'\s+',' ',re.sub(r'[\uf000-\uf8ff□☐]','',s)).strip()
def plines(pg,cols):
    W=pg.rect.width;R=[]
    hl=[]
    for a in pg.annots() or []:
        if a.type[1]=='Highlight':
            c=a.colors.get('stroke') or ();v=a.vertices or [(a.rect.x0,a.rect.y0),(a.rect.x1,a.rect.y0),(a.rect.x0,a.rect.y1),(a.rect.x1,a.rect.y1)]
            for i in range(0,len(v),4):
                xs=[p[0] for p in v[i:i+4]];ys=[p[1] for p in v[i:i+4]];hl.append((min(xs),min(ys),max(xs),max(ys),'o' if len(c)==3 and c[1]<.88 else 'y'))
    sp=[]
    for b in pg.get_text('dict',flags=pymupdf.TEXT_PRESERVE_WHITESPACE)['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                if s['text'].strip(): sp.append((int(s['bbox'][0]>W/2-8) if cols==2 else 0,s))
    for c in range(cols):
        S=sorted([s for k,s in sp if k==c],key=lambda s:(s['origin'][1],s['bbox'][0]));rows=[]
        for s in S:
            if rows and abs(rows[-1][0]['origin'][1]-s['origin'][1])<3.2: rows[-1].append(s)
            else: rows.append([s])
        for r in rows:
            r.sort(key=lambda s:s['bbox'][0]);t='';pos=[]
            for s in r:
                if t and s['bbox'][0]-pos[-1][1]>1.2 and not t.endswith(' '): t+=' '
                a0=len(t);t+=s['text'];pos.append((a0,s['bbox'][2],s))
            y0=min(s['bbox'][1] for s in r);y1=max(s['bbox'][3] for s in r);m=(y0+y1)/2
            h=[(x0,x1,k) for x0,a,x1,b,k in hl if a-1<=m<=b+1 and x1>r[0]['bbox'][0]-14 and x0<r[-1]['bbox'][2]]
            n=sum(len(s['text']) for s in r);bd=sum(len(s['text']) for s in r if s['flags']&16 or 'Bold' in s['font'])/n
            red=any(s['color']==0xc00000 for s in r)
            def xat(i,pos=pos):
                p=[q for q in pos if q[0]<=i][-1];s=p[2];return s['bbox'][0]+(s['bbox'][2]-s['bbox'][0])*(i-p[0])/max(1,len(s['text']))
            R.append(dict(p=pg.number+1,t=t,bold=bd,h=h,x=r[0]['bbox'][0],y=(y0,y1),xat=xat,red=red,x1=r[-1]['bbox'][2]))
    return R
def parse(i):
    c=CFG[i];doc=pymupdf.open(M[i]['local']);Q=[];q=None;QR=None if c['q']=='bold' else re.compile(c['q'])
    fig=collections.defaultdict(list)
    for pg in doc:
        if pg.number<c.get('skip',0) or pg.number>=c.get('last',9999): continue
        for im in pg.get_image_info():
            b=im['bbox']
            if b[2]-b[0]>45 and (b[2]-b[0])/(b[3]-b[1])<6.5 and b[3]-b[1]>25 and b[3]-b[1]<pg.rect.height*.9: fig[pg.number+1].append(b)
        for l in plines(pg,c.get('cols',1)):
            t=norm(l['t'])
            if t=='ĐÁP ÁN' and i=='os-bank-tn': return doc,Q,fig
            if not t or JUNK.match(t) and l['bold']<.5: continue
            ms=[(m.start(),m[1].upper(),m.end()) for m in OPT.finditer(l['t'].replace('\ufffd',' ').replace('\xa0',' '))]
            first=bool(ms) and not norm(l['t'][:ms[0][0]])
            isq=False
            if QR:
                m=QR.match(t);isq=bool(m) and (q is None or int(m[1])==q['no']+1 or not isinstance(q['no'],int))
                if isq: no=int(m[1])
            else: isq=l['bold']>.6 and not first and (q is None or q['opts'] or q.get('gap',0) and 0);no=len(Q)+1
            if isq:
                q=dict(no=no,stem=[],opts=[],pages=[l['p']],box=[l['p'],l['y'][0],l['p'],l['y'][1]]);Q.append(q)
                if QR: t2=QR.sub('',t)
                else: t2=t
                ms2=[m for m in OPT.finditer(t2)] if c.get('inline') else []
                if ms2 and ms2[0][1].lower()=='a' and len(ms2)>1:
                    q['stem'].append(t2[:ms2[0].start()].strip());addopts(q,l,ms);continue
                q['stem'].append(t2);continue
            if q is None: continue
            if l['p'] not in q['pages']: q['pages'].append(l['p'])
            q['box'][2:]=[l['p'],l['y'][1]]
            exp=chr(65+len(q['opts']))
            if ms and (first or c.get('inline')) and (len(ms)>1 or ms[0][1]==exp or q['opts'] and first and ms[0][1]==chr(ord(q['opts'][-1]['k'])+2) or c.get('inline') and first):
                if not first and not q['opts']: q['stem'].append(norm(l['t'][:ms[0][0]]))
                elif not first: q['opts'][-1]['t']+=' '+norm(l['t'][:ms[0][0]])
                addopts(q,l,ms if (c.get('inline') or c.get('cols')) else ms[:1])
            elif q['opts']:
                o=q['opts'][-1];o['t']+=' '+t
            else: q['stem'].append(t)
    return doc,Q,fig
def addopts(q,l,ms):
    # loại nhãn giả (chữ cái đứng trước dấu chấm nằm giữa câu)
    keep=[];have={o['k'] for o in q['opts']}
    for m in ms:
        if m[1] in have or m[1] in {k[1] for k in keep}: continue
        if keep and l['t'][m[0]-1:m[0]].strip(): continue
        keep.append(m)
    for j,(s,k,e) in enumerate(keep):
        en=keep[j+1][0] if j+1<len(keep) else len(l['t']);x0=l['xat'](s)-14;x1=l['xat'](en-1) if j+1<len(keep) else l['x1']
        hs={kk for a,b,kk in l['h'] if min(b,x1)-max(a,x0)>3}
        q['opts'].append(dict(k=k,t=norm(l['t'][e:en]),h=hs))
def key_tn(doc):
    t=norm(' '.join(p.get_text() for p in list(doc)[-1:]));t=t[t.rindex('ĐÁP ÁN')+7:]
    return {int(a):b.upper() for a,b in re.findall(r'(?<!\d)(\d{1,3}) ([a-e])\b',t)}
def build(i):
    doc,Q,fig=parse(i);d=M[i];o=[];c=CFG[i];K=key_tn(doc) if i=='os-bank-tn' else {}
    for q in Q:
        q['opts'].sort(key=lambda x:x['k']);ys=[x['k'] for x in q['opts'] if 'y' in x['h']];os_=[x['k'] for x in q['opts'] if 'o' in x['h']]
        ans=ys if c.get('yellow') else sorted(set(ys+os_))
        z=dict(id=f"{i}:{q['no']:03d}",subject=d['subject'],chapter=None,topic=None,type='multiple' if len(ans)>1 or re.search('đánh dấu tất cả|chọn tất cả|những phát biểu',' '.join(q['stem']),re.I) else 'single' if q['opts'] else 'short',stem=' '.join(q['stem']).strip(),options=[dict(key=x['k'],text=x['t']) for x in q['opts']],answer=ans or None,answer_source='marked' if ans else None,origin='extracted',occurrences=[dict(doc=i,pages=q['pages'],no=q['no'])])
        if K.get(q['no']): z['answer']=[K[q['no']]];z['answer_source']='key'
        if c.get('yellow') and os_ and set(os_)!=set(ys): z['note']=f"Trong nguồn có lượt tô thứ hai (màu cam) ở {', '.join(os_)}."
        F=[(p,b) for p in q['pages'] for b in fig[p] if (p>q['box'][0] or b[3]>q['box'][1]-2) and (p<q['box'][2] or b[1]<q['box'][3]+2)]
        if F:
            z['images']=[];os.makedirs(f"{OUT}/{d['subject']}/assets/questions",exist_ok=True)
            for n,(p,b) in enumerate(F):
                pm=doc[p-1].get_pixmap(matrix=pymupdf.Matrix(2,2),clip=pymupdf.Rect(b),alpha=False);f=f"assets/questions/{i}_{q['no']:03d}_{n+1}.png";pm.save(f"{OUT}/{d['subject']}/{f}");z['images'].append(f)
        o.append(z)
    if i=='cn-bank-c': return o   # trùng từng câu với cn-bank-a-fixed: chỉ dùng để thêm nguồn và hình
    if i=='cn-bank-a-fixed':
        for a,b in zip(o,build('cn-bank-c')):
            assert a['stem']==b['stem'],a['id']
            a['occurrences']+=[dict(a['occurrences'][0],doc='cn-bank-a'),dict(a['occurrences'][0],doc='cn-bank-b'),b['occurrences'][0]]
            if b.get('images'): a['images']=b['images']
    json.dump(dict(doc=i,source=d['source'],questions=o),open(f"{OUT}/{d['subject']}/questions/{i}.json",'w',encoding='utf8'),ensure_ascii=False,indent=1);return o
def aiken(i='os-bank-ontap'):
    d=M[i];doc=pymupdf.open(d['local']);o=[];q=None
    for pg in doc:
        for l in plines(pg,1):
            t=norm(l['t']);m=re.match(r'^([A-H])\s*[).]\s*(.*)',t)
            if not t or JUNK.match(t) and not (q and q['stem'] and not q['options']): continue
            if q is None: q=dict(stem='',options=[],pages=[])
            if pg.number+1 not in q['pages']: q['pages'].append(pg.number+1)
            a=re.match(r'^ANSWER\s*:\s*([A-H](?:\s*,\s*[A-H])*)',t)
            if a:
                n=len(o)+1;A=re.findall('[A-H]',a[1]);o.append(dict(id=f'{i}:{n:03d}',subject=d['subject'],chapter=None,topic=None,type='multiple' if len(A)>1 else 'single',stem=q['stem'].strip(),options=q['options'],answer=A,answer_source='key',origin='extracted',occurrences=[dict(doc=i,pages=q['pages'],no=n)]));q=None
            elif m and m[1]==chr(65+len(q['options'])): q['options'].append(dict(key=m[1],text=m[2]))
            elif q['options']: q['options'][-1]['text']+=' '+t
            else: q['stem']+=('\n' if q['stem'] else '')+t
    json.dump(dict(doc=i,source=d['source'],questions=o),open(f"{OUT}/{d['subject']}/questions/{i}.json",'w',encoding='utf8'),ensure_ascii=False,indent=1);return o
def finish(i,o):
    from classify import classify
    OV=json.load(open(H+'/bank_overrides.json',encoding='utf8'));d=M[i]
    for z in o:
        v=dict(OV.get(z['id'],{}));f=v.pop('fig',None)
        if 'fix_last' in v: z['options'][-1]['text']=v.pop('fix_last')
        z.update(v)
        if f:
            pg=pymupdf.open(d['local'])[f[0]-1];r=pg.rect;n=f"assets/questions/{i}_p{f[0]:02d}_fig.png"
            pg.get_pixmap(matrix=pymupdf.Matrix(2,2),clip=pymupdf.Rect(f[1]*r.width,f[2]*r.height,f[3]*r.width,f[4]*r.height),alpha=False).save(f"{OUT}/{d['subject']}/{n}");z['images']=[n]
        z['chapter'],z['topic']=classify(d['subject'],z['stem']+' '+z.get('context',''),' '.join(x['text'] for x in z['options']));z['chapter_source']='auto'
    json.dump(dict(doc=i,source=d['source'],questions=o),open(f"{OUT}/{d['subject']}/questions/{i}.json",'w',encoding='utf8'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    for i in (sys.argv[1:] or list(CFG)+['os-bank-ontap']):
        o=aiken() if i=='os-bank-ontap' else build(i);finish(i,o) if i!='cn-bank-c' else 0;nos=[z['occurrences'][0]['no'] for z in o]
        print(i,len(o),'câu; phương án',dict(collections.Counter(len(z['options']) for z in o)),'| có đáp án',sum(bool(z['answer']) for z in o),'| nhiều đ/a',sum(len(z['answer'] or [])>1 for z in o),'| ảnh',sum('images' in z for z in o))
        print('   chương',sorted(collections.Counter(str(z['chapter']) for z in o).items()))
        print('   lệch nhãn:',[z['id'][-3:] for z in o if [x['key'] for x in z['options']]!=[chr(65+k) for k in range(len(z['options']))]][:30]);print('   ít p/a:',[z['id'][-3:] for z in o if len(z['options'])<2][:40])
