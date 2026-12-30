"""Rà questions.json của Antigravity: phương án đúng có khớp correct_answer_text và phần 'The correct answer' trong PDF gốc không."""
import json,re,unicodedata,sys,os
R='E:/ExamOS/';Q=json.load(open(R+'antigravity-knowledge/web-data/questions.json',encoding='utf8'))
n=lambda s:re.sub(r'[\W_]+','',unicodedata.normalize('NFC',s or '').lower())
def audit():
    o=[]
    for q in Q:
        if not q['options']: continue
        t=n(q['correct_answer_text']) if q['correct_answer_text'] else ''
        mk={x['key'] for x in q['options'] if x['is_correct']};ca=q['correct_answer'];ca=set(ca) if isinstance(ca,list) else set(re.findall('[A-H]',ca or ''))
        inn={x['key'] for x in q['options'] if t and len(n(x['text']))>1 and n(x['text']) in t}
        r=[]
        if mk!=ca: r.append(f'is_correct {sorted(mk)} != correct_answer {sorted(ca)}')
        if t and inn!=mk: r.append(f'text khớp {sorted(inn)} != {sorted(mk)}')
        if q['type']=='mcq' and len(mk)>1: r.append('mcq nhiều đáp án')
        if q['type']!='true_false' and len(q['options'])<2: r.append('<2 phương án')
        if r: o.append((q,r))
    return o
if __name__=='__main__':
    A=audit();print(len(A))
    for q,r in A:
        print(q['id'],q['type'],q['answer_status'],r,'\n   Q:',q['question_text'][:160].replace('\n',' '),'\n   ',[(x['key'],x['text'][:70]) for x in q['options']],'\n    ĐA:',(q['correct_answer_text'] or '')[:260].replace('\n',' '),q['provenance'].get('source_path','')[-50:],q['provenance'].get('pages'))
