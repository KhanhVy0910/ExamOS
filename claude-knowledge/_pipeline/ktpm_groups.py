"""Gom câu trắc nghiệm KTPM trùng nhau, đánh số ổn định -> ktpm/groups.json; in câu để soạn giải thích."""
import json,sys,collections as C,difflib
from ag_patches import nz
KB='../../knowledge-base/data/'
def build():
    Q=[q for q in json.load(open(KB+'questions.json',encoding='utf8')) if q['subject_id']=='ktpm' and q['options']];G=C.OrderedDict()
    for q in Q: G.setdefault((nz(q['question_text']),tuple(sorted(nz(o['text']) for o in q['options'])),q['id'] if q['source_images'] or q['diagrams'] else ''),[]).append(q)
    L=sorted(G.values(),key=lambda g:(g[0]['chapter_id'],nz(g[0]['question_text']),g[0]['id']))
    # đưa câu có đáp án lên làm đại diện
    return [sorted(g,key=lambda q:q['answer_status']!='verified_from_source') for g in L]
if __name__=='__main__':
    G=build();json.dump([[q['id'] for q in g] for g in G],open('ktpm/groups.json','w'),indent=0)
    prev=None
    for n,g in enumerate(G,1):
        q=g[0];s=nz(q['question_text']);dup=None
        for m in range(max(0,n-6),n-1):
            p=G[m][0]
            if difflib.SequenceMatcher(None,nz(p['question_text']),s).ratio()>.9 and sorted(nz(o['text'])[:25] for o in p['options'])==sorted(nz(o['text'])[:25] for o in q['options']): dup=m+1;break
        im=(' [HÌNH '+','.join(x.replace('img-ktpm-','') for x in (q['source_images']+q['diagrams'])[:2])+']') if q['source_images'] or q['diagrams'] else ''
        st={'verified_from_source':'','inferred':'~','not_provided':'?'}[q['answer_status']]
        print(f"#{n} {q['chapter_id'][-2:]} {q['id'][7:]}{im}{' ≈'+str(dup) if dup else ''} {st}{'/' if q.get('accept_any') else ''}")
        if dup: print('  ',''.join(o['key'] for o in q['options'] if o['is_correct']) or '-',' '.join(o['key']+'='+o['text'][:14] for o in q['options']));continue
        print(q['question_text'].replace('\n',' '))
        for o in q['options']: print(f"{'*' if o['is_correct'] else ' '}{o['key']} {o['text']}")
