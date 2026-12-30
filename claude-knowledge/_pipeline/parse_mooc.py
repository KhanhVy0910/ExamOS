"""34 quiz MOOC -> questions/<doc>.json. Trạng thái chọn/đúng đọc từ ảnh trang.
answer_source: graded (hệ thống chấm đúng) | student (chỉ là lựa chọn của người làm, chưa được chấm)"""
import re,json,os,sys,unicodedata
from concurrent.futures import ProcessPoolExecutor
from quiz_mooc import lines,HEAD,SKIP
import pymupdf
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));OUT=os.path.dirname(H)
SCORE=re.compile(r'(\d+/\d+ điểm|\d+ điểm|\d+ points? possible|\d+/\d+ point)')
SUBMIT=re.compile(r'^(Gửi|Submit)$')
END=re.compile(r'^(Trả lời đúng|Trả lời sai|Câu trả lời|Answer submitted|Correct$|Incorrect$|Đúng một phần|Trả lời)',re.I)
ID=re.compile(r'@sis\.hust|^\d{8,9}$|^\d{1,2}( \d{1,2})*$')
def parse(d):
    A=lines(d['local']);side={l['page'] for l in A if '@sis' in l['t']}
    for l in A: l['t']=l['t'].replace('\\(\\)','').replace('Generating Speech Output','').strip()
    A=[l for l in A if l['t']]
    L=[l for l in A if not SKIP.search(l['t']) and not (l['page'] in side and 58<=l['x']<=125 and (ID.search(l['t']) or l['t']=='[IMG]'))]
    Q=[];q=None;st=None;base=46
    for l in L:
        t=l['t']
        if HEAD.match(t) and l['x']<200:
            q=dict(head=t,stem=[],opts=[],inputs=[],pages=[l['page']],score=None,status=None,extra=[],y0=l['y'],p0=l['page'],imgs=[]);Q.append(q);st='head';continue
        if q is None: continue
        if SCORE.search(t) and st=='head': q['score']=t;st='stem';base=l['x'];continue
        if l['page'] not in q['pages']: q['pages'].append(l['page'])
        q['p1']=l['page'];q['y1']=l['bb'][3]
        if SUBMIT.match(t): st='after';continue
        if END.match(t): q['status']=t;st='after';continue
        if st=='after': q['extra'].append(t);continue
        if st=='head': st='stem'
        b,g,r,k=map(float,l['m']);dx=l['x']-base
        if t=='[IMG]': q['imgs'].append((l['page'],[round(v) for v in l['bb']]))
        elif 21<=dx<=30:
            if k>.03 or b>.1 or not q['opts'] or (l['page'] in side and l['y']<335): q['opts'].append(dict(t=t,sel=b>.1 or r>.05 or k>.2,p=l['page'],y=round(l['y'])))
            else: q['opts'][-1]['t']+=' '+t
            st='opt'
        elif 7<=dx<=13 and (g>.05 or b>.05 or r>.05): q['inputs'].append(dict(t=t,ok=g>.05)); st='inp'
        elif st=='inp': q['extra'].append(t)
        elif st=='opt':
            if dx>30: q['opts'][-1]['t']+=' '+t
            else: q['extra'].append(t)
        else: q['stem'].append(t)
    return d['id'],Q
MATH=re.compile(r'[\U0001D400-\U0001D7FF]|[∫∑√∞]|\^\{|_\{')
def crop(d,q,name,last):
    doc=pymupdf.open(d['local'])
    for pg in doc:
        if pg.search_for('@sis.hust'): pg.draw_rect(pymupdf.Rect(33,33,173,322 if d['id']=='cn-quiz-12' else 300),color=(1,1,1),fill=(.93,.93,.93))
    I=[];o=f"{OUT}/{d['subject']}/assets/questions";os.makedirs(o,exist_ok=True)
    for p in range(q['p0'],q['p1']+1):
        pg=doc[p-1];y0=q['y0']-4 if p==q['p0'] else 28;y1=min(q['y1']+8,pg.rect.height-28) if p==q['p1'] else pg.rect.height-28
        if y1-y0<8: continue
        x=pg.get_pixmap(matrix=pymupdf.Matrix(1.7,1.7),clip=pymupdf.Rect(35,y0,pg.rect.width-30,y1),alpha=False);I.append(Image.frombytes('RGB',(x.width,x.height),x.samples))
    c=Image.new('RGB',(max(i.width for i in I),sum(i.height for i in I)),'white');y=0
    for i in I: c.paste(i,(0,y));y+=i.height
    c.save(f'{o}/{name}.webp',quality=78);return f'assets/questions/{name}.webp'
OV=json.load(open(H+'/mooc_overrides.json',encoding='utf8'))
def main():
    M=[d for d in json.load(open(H+'/manifest.json',encoding='utf8')) if d['kind']=='mooc-quiz'];chs=json.load(open(H+'/quiz_chapters.json',encoding='utf8'))
    with ProcessPoolExecutor(4) as ex: R=dict(ex.map(parse,M))
    for d in M:
        o=[]
        for n,q in enumerate(R[d['id']],1):
            sc=q['score'] or '';m=re.search(r'(\d+)/(\d+) điểm',sc);full=bool(m and m[1]==m[2] and m[1]!='0') or 'Trả lời đúng' in (q['status'] or '')
            stem=re.sub(r'^Câu \d+\s*[:.]\s*','',' '.join(q['stem']));opts=[dict(key=chr(65+k),text=re.sub(r'\s+',' ',x['t'])) for k,x in enumerate(q['opts'])]
            sel=[chr(65+k) for k,x in enumerate(q['opts']) if x['sel']]
            z=dict(id=f"{d['id']}:{n:02d}",subject=d['subject'],chapter=chs[d['id']][0],topic=chs[d['id']][1],type='',stem=stem,options=opts,answer=None,answer_source=None,origin='extracted',occurrences=[dict(doc=d['id'],pages=q['pages'],no=n,platform_id=q['head'].replace('Câu hỏi ','') if '#' in q['head'] else None)])
            if opts: z['type']='multiple' if len(sel)>1 or 'heckbox' in q['head'] else 'single';z['answer']=sel or None
            else:
                z['type']='short';z['answer']=q['inputs'][0]['t'] if q['inputs'] else None
            if z['answer']: z['answer_source']='graded' if full else 'student'
            if m and not full: z['note']=f'Bài làm trong nguồn đạt {m[0]}: lựa chọn ghi lại có thể sai.'
            if q['imgs'] or MATH.search(stem+' '.join(x['text'] for x in opts)): z['images']=[crop(d,q,z['id'].replace(':','_'),0)]
            if q['extra'] and any(len(e)>3 for e in q['extra']): z['source_feedback']=' '.join(q['extra'])
            o.append(z)
            for k,v in OV.get(z['id'],{}).items(): z[k]=v
        p=f"{OUT}/{d['subject']}/questions";os.makedirs(p,exist_ok=True);json.dump(dict(doc=d['id'],source=d['source'],questions=o),open(f"{p}/{d['id']}.json",'w',encoding='utf8'),ensure_ascii=False,indent=1)
        bad=[z['id'][-2:]+('đề' if not z['stem'] else '')+('pa' if len(z['options'])==1 else '')+('ko' if not z['answer'] else '') for z in o if not z['stem'] or len(z['options'])==1 or not z['answer']]
        print(d['id'],len(o),'|',''.join(str(len(z['answer'])) if z['options'] and z['answer'] else '-' if not z['answer'] else 'i' for z in o),'|',sum(z['answer_source']=='graded' for z in o),'graded | ảnh',sum('images' in z for z in o),'| xem lại',bad,'| fb',sum('source_feedback' in z for z in o))
if __name__=='__main__': main()
