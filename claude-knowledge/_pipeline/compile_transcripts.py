"""transcripts/*.txt (DSL) -> <môn>/questions/<doc>.json ; hình: <môn>/assets/questions/<qid>.webp"""
import os,re,json,glob,io,sys
import pymupdf
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));OUT=os.path.dirname(H)
M={d['id']:d for d in json.load(open(H+'/manifest.json',encoding='utf8'))}
CONV=sys.argv[1] if len(sys.argv)>1 else ''
SRC={'marked','key','graded','student','solution','derived'}
CF=H+'/transcripts/_crops.json';CC=json.load(open(CF,encoding='utf8')) if os.path.exists(CF) else {}   # chỉ cắt lại khi toạ độ đổi hoặc ảnh mất
def crop(doc,spec,qid):
    p,b=spec.split(':');x0,y0,x1,y1=map(float,b.split(','));m=M[doc];o=f"{OUT}/{m['subject']}/assets/questions";os.makedirs(o,exist_ok=True);f=f"{o}/{qid.replace(':','_')}.webp"
    if CC.get(qid)==f'{doc} {spec}' and os.path.exists(f): return f"assets/questions/{qid.replace(':','_')}.webp"
    CC[qid]=f'{doc} {spec}'
    l=m['local'].lower()
    if l.endswith(('.pdf','.doc','.docx')):
        path=m['local'] if l.endswith('.pdf') else f'{CONV}/{doc}.pdf'
        pg=pymupdf.open(path)[int(p)-1];r=pg.rect;c=pymupdf.Rect(x0*r.width,y0*r.height,x1*r.width,y1*r.height);z=900/c.width;x=pg.get_pixmap(matrix=pymupdf.Matrix(z,z),clip=c,alpha=False);i=Image.frombytes('RGB',(x.width,x.height),x.samples)
    else:
        i=Image.open(m['local']).convert('RGB');i=i.crop((int(x0*i.width),int(y0*i.height),int(x1*i.width),int(y1*i.height)))
    i.save(f,quality=80);return f"assets/questions/{qid.replace(':','_')}.webp"
Q={};order=[];refs=[];err=[];trefs=[]
for f in sorted(glob.glob(H+'/transcripts/*.txt')):
    doc=None;q=None
    for ln,l in enumerate(open(f,encoding='utf8').read().split('\n'),1):
        if l.startswith('@doc '): doc=l[5:].strip(); assert doc in M,doc;order.append(doc);continue
        if l.startswith('=|'):
            _,t,p,n=(l.split('|')+[''])[:4];refs.append((t,dict(doc=doc,pages=[int(x) for x in p.split(',')],no=n or None),f'{f}:{ln}'));q=None;continue
        if l.startswith('~|'):   # câu trùng với câu trong ngân hàng, nhận theo phần đầu của đề
            _,t,p,n=(l.split('|')+[''])[:4];trefs.append(dict(subject=M[doc]['subject'],stem=t,where=f'{os.path.basename(f)}:{ln}',occ=dict(doc=doc,pages=[int(x) for x in p.split(',')],no=n or None)));q=None;continue
        if l.startswith('Q|'):
            _,c,p,ch,topic=l.split('|',4);qid=f'{doc}:{c}'
            if qid in Q: err.append(f'trùng {qid}')
            q=Q[qid]=dict(id=qid,subject=M[doc]['subject'],chapter=int(ch) if ch.isdigit() else ch,topic=topic,type='essay',stem=[],options=[],answer=None,answer_source=None,origin='transcribed',occurrences=[dict(doc=doc,pages=[int(x) for x in p.split(',')],no=c)]);continue
        if q is None:
            if l.strip(): err.append(f'{f}:{ln} lạc: {l[:50]}')
            continue
        if re.match(r'(ans|src|sel|exp|note|fig|partial)=',l):
            parts=re.split(r'\|(?=(?:ans|src|sel|partial)=)',l) if l[:3] in('ans','src') else [l]
            for x in parts:
                k,v=x.split('=',1)
                if k=='ans': q['answer']=v
                elif k=='src':
                    if v not in SRC: err.append(f'{f}:{ln} src {v}')
                    q['answer_source']=v
                elif k=='sel': q['student_selected']=v.split(',')
                elif k=='exp': q['explanation']=v
                elif k=='note': q['note']=v
                elif k=='partial': q['partial']=True
                elif k=='fig': q.setdefault('images',[]).append(crop(doc,v,q['id']+('' if 'images' not in q else f"-{len(q['images'])+1}")))
            continue
        m=re.match(r'([A-J])\) (.*)',l)
        if m: q['options'].append(dict(key=m[1],text=m[2]))
        elif l.strip():
            if q['options']: q['options'][-1]['text']+='\n'+l
            else: q['stem'].append(l)
for i,q in Q.items():
    q['stem']='\n'.join(q['stem']);ks=[o['key'] for o in q['options']]
    if ks:
        if ks!=[chr(65+k) for k in range(len(ks))]: err.append(f'{i} khoá {ks}')
        a=q['answer'].split(',') if q['answer'] else [];q['answer']=a or None;q['type']='multiple' if len(a)>1 else 'single'
        if not set(a)<=set(ks): err.append(f'{i} đáp án {a} ngoài {ks}')
        if q.get('student_selected') and not set(q['student_selected'])<=set(ks): err.append(f'{i} sel')
    elif q['answer']: q['type']='short'
    if q['answer'] and not q['answer_source']: err.append(f'{i} thiếu src')
    if not q['stem']: err.append(f'{i} thiếu đề')
for t,o,w in refs:
    if t not in Q: err.append(f'{w} ref lạ {t}')
    else: Q[t]['occurrences'].append(o)
by={}
for q in Q.values(): by.setdefault(q['id'].split(':')[0],[]).append(q)
R={}
for t,o,_ in refs: R.setdefault(o['doc'],[]).append(t)
for d in dict.fromkeys(order):
    p=f"{OUT}/{M[d]['subject']}/questions";os.makedirs(p,exist_ok=True)
    json.dump(dict(doc=d,source=M[d]['source'],questions=by.get(d,[]),shared_question_refs=R.get(d,[])),open(f'{p}/{d}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    print(d,len(by.get(d,[])),'câu mới,',len(R.get(d,[])),'tham chiếu')
json.dump(trefs,open(H+'/transcripts/_text_refs.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
json.dump(CC,open(CF,'w',encoding='utf8'),indent=0)
print('LỖI:',err or 'không')
