"""Đề IS giữa kỳ 20242 (Moodle in ra PDF): đọc câu, phương án và nút đang chọn (chấm xanh) -> questions/is-exam-gk20242-p*.json"""
import warnings;warnings.filterwarnings('ignore')
import pymupdf,json,re,os,glob
R='E:/ExamOS/input-materials/information-security/past-exams/'
OUT='../information-security/questions/'
fix=json.load(open('is_gk20242_meta.json',encoding='utf8')) if os.path.exists('is_gk20242_meta.json') else {}
for pg in (1,3,5):
    doc=f'is-exam-gk20242-p{pg}';f=glob.glob(R+f'*20242-page-{pg}-of*')[0];qs=[]
    for pn,p in enumerate(pymupdf.open(f),1):
        L=[]
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans']).replace('\u200b','').strip()
                if t and l['bbox'][1]<p.rect.height-40 and l['bbox'][1]>25: L.append((l['bbox'][1],l['bbox'][0],l['bbox'][3],t))
        L.sort(key=lambda z:(round(z[0]/4),z[1]))
        dots=[(d['rect'].y0+d['rect'].y1)/2 for d in p.get_drawings() if d.get('fill') and d['fill'][2]>.9 and d['fill'][0]<.1 and d['rect'].width<6]
        heads=[(y,int(re.match(r'Question (\d+)',t)[1])) for y,x,y1,t in L if re.fullmatch(r'Question \d+',t)]
        for i,(y0,n) in enumerate(heads):
            y2=heads[i+1][0]-2 if i+1<len(heads) else 1e4
            S=[l for l in L if y0<l[0]<y2 and not re.match(r'Question \d|Answer saved|Not yet|Marked out|Clear my|Time left|4/16/25|https?:',l[3])]
            stem='';O=[]
            for y,x,y1,t in S:
                m=re.match(r'([a-e])\.\s*(.*)',t)
                if m: O.append([m[1].upper(),m[2],(y+y1)/2])
                elif O: O[-1][1]+=' '+t
                else: stem+=' '+t
            sel=[]
            for d in dots:
                if y0<d<y2 and O: sel.append(min(O,key=lambda o:abs(o[2]-d))[0])
            q=dict(id=f'{doc}:{n:02d}',subject='information-security',chapter=None,topic=None,type='single' if O else 'essay',stem=stem.strip(),options=[{'key':k,'text':t.strip()} for k,t,_ in O],answer=sel,answer_source='student',origin='extracted',occurrences=[{'doc':doc,'pages':[pn],'no':n}],images=[])
            q.update(fix.get(str(n),{}));qs.append(q)
    json.dump({'doc':doc,'questions':qs},open(OUT+doc+'.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    for q in qs: print(q['id'][-2:],q['answer'],len(q['options']),q['stem'][:50],'|',[o['text'][:14] for o in q['options']])
