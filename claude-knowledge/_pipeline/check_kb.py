"""Kiểm tra toàn vẹn knowledge-base/data."""
import json,os,re,collections as C
KB=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/knowledge-base';T={f[:-5]:json.load(open(f'{KB}/data/{f}',encoding='utf8')) for f in os.listdir(KB+'/data') if f.endswith('.json')}
I={t:{x['id'] for x in v} for t,v in T.items() if isinstance(v,list) and v and 'id' in v[0]};bad=C.defaultdict(list);B=lambda k,i:bad[k].append(i)
al=C.Counter(x['id'] for t in I for x in T[t]);[B('id trùng',k) for k,n in al.items() if n>1]
S=I['subjects']|{'lichthi'};SR=I['sources']
for t in('chapters','lessons','concepts','formulas','flashcards','questions','exams','assets','sources'):
    ks=C.Counter(k for x in T[t] for k in x)
    for k,n in ks.items():
        if n<len(T[t]) and k not in('merge_notes','accept_any'): B('cột không đều',f'{t}.{k} {n}/{len(T[t])}')
    for x in T[t]:
        if x['subject_id'] not in S: B('subject',x['id'])
        for k,u in(('chapter_id','chapters'),('lesson_id','lessons'),('exam_id','exams')):
            if x.get(k) and x[k] not in I[u]: B(k,x['id']+'→'+x[k])
        for r in x.get('source_refs') or []:
            if isinstance(r,dict) and r.get('source_id') and r['source_id'] not in SR: B('source_refs',x['id']+'→'+str(r)[:60])
        for a in (x.get('diagrams') or [])+(x.get('source_images') or []):
            if a not in I['assets']: B('asset',x['id']+'→'+str(a))
for q in T['questions']:
    i=q['id'];c=[o['key'] for o in q['options'] if o['is_correct']];a=q['correct_answer'];a=a if isinstance(a,list) else [a] if a else []
    if q['options'] and sorted(c)!=sorted(a): B('đáp án lệch is_correct',i)
    if len({o['key'] for o in q['options']})!=len(q['options']): B('trùng khoá phương án',i)
    if q['type'] in('mcq','true_false','multi_select') and len(q['options'])<2 and q['answer_status']!='no_correct_option': B('thiếu phương án',i)
    if q['type']=='mcq' and len(c)>1 and not q.get('accept_any'): B('mcq nhiều đáp án',i)
    if q['options'] and q['answer_status'] in('verified_from_source','inferred','generated_key') and not c: B('có trạng thái nhưng thiếu đáp án',i)
    if not q['options'] and q['answer_status'] in('verified_from_source','inferred') and not q['correct_answer_text'] : B('tự luận thiếu đáp án',i)
    if not q['question_text'].strip(): B('đề rỗng',i)
    if (q['content_origin']=='generated')!=(q['answer_status'] in('generated_key','test_cases_only')): B('nguồn gốc lệch trạng thái',i)
    if q['answer_status']=='test_cases_only':
        p=q['practice'] or {}
        if len(p.get('tests') or [])!=5 or any(not t['input'].strip() or not t['output'].strip() for t in p['tests']) or len({t['input'] for t in p['tests']})!=5: B('bài code không đủ 5 test khác nhau',i)
        if not all(p.get(k) for k in('title','input_format','output_format','constraints')): B('bài code thiếu phần đề',i)
    if q['answer_status']=='generated_key' and (not q['explanation'] or set(q['option_explanations'])!={o['key'] for o in q['options']}-{q['correct_answer']} or not q['lecture_refs']): B('câu tự soạn thiếu giải thích',i)
    for r in q['lecture_refs']+q['occurrences']+[q['provenance']]:
        if r['source_id'] not in SR: B('nguồn câu hỏi',i+'→'+r['source_id'])
for e in T['exams']:
    for k in e['question_ids']:
        if k not in I['questions']: B('đề→câu',e['id']+k)
    if len(set(e['question_ids']))!=len(e['question_ids']): B('đề lặp câu',e['id'])
for a in T['assets']:
    if not os.path.isfile(f"{KB}/{a['path']}"): B('thiếu tệp',a['path'])
P={a['path'] for a in T['assets']}
for l in T['lessons']:
    for m in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',l['content_md']):
        if m not in P: B('ảnh bài học',l['id']+m)
rx=re.compile(r'[\w.+-]+@[\w-]+\.\w[\w.]+')
for t,v in T.items():
    h=C.Counter(rx.findall(json.dumps(v,ensure_ascii=False)));h={k:n for k,n in h.items() if t!='schedule' and not re.search(r'asset\+block|example|^user@|tinyray',k)}
    if h: B('nghi thông tin cá nhân',(t,list(h.items())[:15]))
for s in T['subjects']: print(s['id'],{k:v for k,v in s.items() if k.endswith('count')})
print(C.Counter((q['subject_id'],q['answer_status']) for q in T['questions']))
print('LỖI:' if bad else 'KHÔNG CÓ LỖI')
for k,v in bad.items(): print(' ',k,len(v),v[:6])
