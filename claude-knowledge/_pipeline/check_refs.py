# kiểm các câu "~|": tiền tố phải khớp đề trong ngân hàng
import json,glob,os,re
H=os.path.dirname(os.path.abspath(__file__));n=lambda s:re.sub(r'[\W_]+',' ',s.lower()).strip();C={}
for t in json.load(open(H+'/transcripts/_text_refs.json',encoding='utf8')):
    s=t['subject']
    if s not in C:
        C[s]=[]
        for f in glob.glob(f'{H}/../{s}/questions/*.json'):
            d=json.load(open(f,encoding='utf8'));C[s]+=[q for q in (d.get('questions',[]) if isinstance(d,dict) else d) if isinstance(q,dict)]
    h=[q['id'] for q in C[s] if q['id']==t['stem'][1:]] if t['stem'][0]=='@' else [q['id'] for q in C[s] if n(q['stem']).startswith(n(t['stem']))]
    if len(h)!=1: print(len(h),t['where'],t['stem'][:70],h[:4])
