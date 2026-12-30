"""Áp bản chép LaTeX (ce_quiz_latex.txt) vào mooc_overrides.json và questions/ce-quiz-c*.json."""
import json,re,collections
Q='../communication-engineering/questions/'
ov=json.load(open('mooc_overrides.json',encoding='utf8'))
new={}
for b in re.split(r'^#',open('ce_quiz_latex.txt',encoding='utf8').read(),flags=re.M)[1:]:
    L=[x for x in b.split('\n') if x.strip()]
    i,a=L[0].split('|');a=a.split(',');c=i.split(':')[0]
    assert len(L)==6,(i,len(L))
    multi=i in('c2:08','c2:11') or len(a)>1
    new['ce-quiz-'+i]={'stem':L[1],'options':[{'key':k,'text':t} for k,t in zip('ABCD',L[2:])],'answer':a if multi else a[0],'type':'multiple' if multi else 'single'}
n=0
for c in ('c1','c2','c3','c4','c5','c7'):
    p=Q+f'ce-quiz-{c}.json';d=json.load(open(p,encoding='utf8'))
    for x in d['questions']:
        if x['id'] in new:
            f=new[x['id']]
            if isinstance(x['answer'],list) and not isinstance(f['answer'],list): f['answer']=[f['answer']]
            if x['answer']!=f['answer'] or x['type']!=f['type']: print('đổi',x['id'],x['type'],x['answer'],'->',f['type'],f['answer'])
            x.update(f);n+=1
    json.dump(d,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
ov.update(new);json.dump(ov,open('mooc_overrides.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(n,len(new))
