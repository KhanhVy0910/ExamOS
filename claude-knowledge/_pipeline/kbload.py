"""Nạp câu hỏi đã chuẩn hoá: gộp mọi questions/*.json của môn, áp _text_refs + shared_question_refs vào occurrences, khử lặp nơi xuất hiện."""
import json,glob,os,re
H=os.path.dirname(os.path.abspath(__file__)).replace('\\','/');O=os.path.dirname(H)
SUB={'communication-engineering':'ce','computer-networks':'cn','information-security':'is','operating-systems':'os'}
VN={'communication-engineering':'Kỹ thuật truyền thông','computer-networks':'Mạng máy tính','information-security':'An toàn thông tin','operating-systems':'Nguyên lý hệ điều hành'}
_n=lambda s:re.sub(r'[\W_]+',' ',s.lower()).strip()
def J(p): return json.load(open(p,encoding='utf8'))
def load(s):
    Q=[];shared=[]
    for f in sorted(glob.glob(f'{O}/{s}/questions/*.json')):
        d=J(f);Q+=d if isinstance(d,list) else d['questions']
        if isinstance(d,dict): shared+=[(d['doc'],r) for r in d.get('shared_question_refs',[])]
    I={q['id']:q for q in Q};assert len(I)==len(Q),'trùng id'
    N=[(_n(q['stem']),q) for q in Q];bad=[]
    for t in J(H+'/transcripts/_text_refs.json'):
        if t['subject']!=s: continue
        h=[I[t['stem'][1:]]] if t['stem'][0]=='@' and t['stem'][1:] in I else [q for a,q in N if t['stem'][0]!='@' and a.startswith(_n(t['stem']))]
        if len(h)!=1: bad.append(t);continue
        h[0].setdefault('occurrences',[]).append(t['occ'])
    for doc,r in shared:
        k=r if isinstance(r,str) else r.get('id') or r.get('question');q=I.get(k)
        if not q: bad.append((doc,r));continue
        n=r.get('no') if isinstance(r,dict) else None
        if not any(o['doc']==doc and (n is None or o.get('no') in(None,n)) for o in q['occurrences']): q['occurrences'].append({'doc':doc,'pages':r.get('pages',[]) if isinstance(r,dict) else [],'no':r.get('no') if isinstance(r,dict) else None})
    for q in Q:
        S=set();L=[]
        for o in q['occurrences']:
            k=(o['doc'],tuple(o.get('pages') or []),str(o.get('no')))
            if k not in S: S.add(k);L.append(o)
        q['occurrences']=L
    return Q,bad
if __name__=='__main__':
    for s in SUB:
        Q,b=load(s);print(s,len(Q),'nơi xuất hiện',sum(len(q['occurrences']) for q in Q),'tham chiếu hỏng',len(b),b[:2])
