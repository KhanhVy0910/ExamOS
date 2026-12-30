"""Dữ liệu Thuật toán ứng dụng do Claude hiệu đính hoặc soạn, để merge_kb.py nạp vào knowledge-base."""
import json,re,os
H=os.path.dirname(os.path.abspath(__file__));A=H+'/../../applied-algorithms/'
RD=lambda p:open(p,encoding='utf8').read()
def refs(s,w=None):
    a,_,b=s.partition(':');p=[]
    for x in b.split(','):
        c,_,d=x.partition('-');p+=range(int(c),int(d or c)+1)
    return [{'source_id':'src-ttud-w'+a,'pages':p}]
def lesson(x,md_images):
    """Thay nội dung bài học ngắn bằng bản chi tiết đã hiệu đính."""
    n=x['id'][len('lesson-ttud-'):];p=f'claude-knowledge/applied-algorithms/lessons/{n}.md';md=RD(A+f'lessons/{n}.md');mm=re.findall(r'```mermaid\n(.*?)```',md,re.S)
    md,im=md_images('ttud',md,'claude-knowledge/applied-algorithms/lessons')
    sec=lambda k:(re.search(r'\n## [^\n]*'+k+r'[^\n]*\n(.*?)(?=\n## |\Z)',md,re.S) or [0,''])[1]
    def top(s):   # gạch đầu dòng, hoặc từng hàng của bảng
        r=[re.sub(r'^(> )?- ','',l) for l in s.splitlines() if re.match(r'(> )?- ',l)]
        if r: return r
        t=[[c.strip() for c in re.split(r'(?<!\\)\|',l)[1:-1]] for l in s.splitlines() if l.startswith('|')][2:]
        return [c[0]+': '+'. Lưu ý: '.join(c[1:]) for c in t]
    x.update(content_md=md,diagrams=im,mermaid_diagrams=mm or x['mermaid_diagrams'],headings=[{'level':len(m[1]),'text':m[2]} for m in re.finditer(r'^(##+) (.+)$',md,re.M)],file_path=p)
    if not n.startswith('00'):
        s=next((l.strip() for l in sec('Tổng quan').splitlines() if l.strip() and l.strip()[0] not in '#|>-`!'),x['summary']);assert top(sec('Cheat')),n
        x.update(summary=s[:400],key_points=top(sec('Cheat')),slide_errata=top(sec('lỗi trong slide')))
        assert x['slide_errata'],n
    return x
def concepts(L):
    c=[];f=[];ch=None
    for l in RD(H+'/concepts.txt').splitlines():
        if l.startswith('# '):ch=l[2:].strip();continue
        if not l.strip():continue
        t,q,r=l.split(' | ',2);d,s=r.rsplit(' | ',1);k=len(c)+1;b=dict(subject_id='ttud',chapter_id='ttud-'+ch,lesson_id=L['ttud-'+ch],source_refs=refs(s),tags=['ttud','ttud-'+ch],origin='curated_from_source')
        c.append({'id':f'concept-ttud-{k:03d}','term':t,'definition':d.strip(),**b});f.append({'id':f'fc-ttud-c{k:03d}','front':f'{t}: {q}','back':d.strip(),'kind':'concept','hint':None,'difficulty':None,**b})
    return c,f
NEW=[('src-ttud-gen-quiz','claude-knowledge/applied-algorithms/quiz/questions.json','Câu trắc nghiệm do Claude soạn, không phải tài liệu của giảng viên'),
     ('src-ttud-gen-practice','claude-knowledge/applied-algorithms/practice/all-problems.json','Bài luyện code do Claude soạn, kèm 5 test, không có lời giải'),
     ('src-ttud-ag-practice','antigravity-knowledge/thuat-toan-ung-dung/luyen-code/problems-index.json','33 bài luyện code do Antigravity soạn; Claude đã kiểm lại 165 test')]
def sources(): return [{'id':i,'subject_id':'ttud','kind':'generated','source_path':p,'pages':None,'status':'completed','unprocessed':[],'note':n,'transcript':[]} for i,p,n in NEW]
def questions(L,T):
    """Trả về (câu hỏi, bộ đề). L: chương -> bài học, T: chương -> tên."""
    Q=[];E={}
    def add(src,kind,title,ch,q):
        e=f"exam-ttud-{kind}-{ch}";E.setdefault(e,{'id':e,'subject_id':'ttud','title':f"{title} {T['ttud-'+ch]}",'term':None,'kind':'question_bank' if kind=='quiz' else 'exercise_set','duration_minutes':None,'question_ids':[],'notes':dict((i,n) for i,p,n in NEW)[src] if kind=='quiz' else 'Bài luyện code, mỗi bài 5 test, không kèm lời giải'})
        n=len(E[e]['question_ids'])+1;E[e]['question_ids'].append(q['id']);p=dict((i,p) for i,p,_ in NEW)[src]
        Q.append({**dict(subject_id='ttud',chapter_id='ttud-'+ch,lesson_id=L['ttud-'+ch],chapter_source='manual',chapter_confidence='high',collection=f'ttud-{kind}',exam_id=e,question_number=n,options=[],correct_answer=None,correct_answer_text=None,explanation=None,explanation_origin=None,option_explanations={},diagrams=[],source_images=[],ref_note=None,source_explanation=None,source_answer=None,source_answer_kind=None,conflict_with_source=False,alt_answers=[],merge_notes=None,practice=None),**q,
          'tags':['ttud','ttud-'+ch,kind],'provenance':{'source_id':src,'source_path':p,'pages':[],'extraction_method':'generated','confidence':None,'notes':q.pop('note',None)},'occurrences':[{'source_id':src,'pages':[],'no':n}]});Q[-1].pop('note',None)
    CK={'run':'Đáp án được kiểm bằng cách biên dịch và chạy đoạn mã','compute':'Đáp án được kiểm bằng chương trình tính lại','review':None}
    for x in json.loads(RD(A+'quiz/questions.json')):
        o=[{'key':z['key'],'text':z['text'],'is_correct':z['key']==x['answer'],'image_id':None} for z in x['options']]
        add('src-ttud-gen-quiz','quiz','Trắc nghiệm',x['chapter'],dict(id=x['id'],topic=x['topic'],type='mcq',question_text=x['question_text'],options=o,correct_answer=x['answer'],correct_answer_text=next(z['text'] for z in o if z['is_correct']),answer_status='generated_key',explanation=x['why_correct'],explanation_origin='claude',option_explanations=x['why_wrong'],lecture_refs=x['lecture_refs'],content_origin='generated',difficulty=x['difficulty'],note=CK[x['checked_by']]))
    for p in json.loads(RD(A+'practice/all-problems.json')):
        c,n=p['id'].split('-');ag=p['author']=='antigravity'
        add('src-ttud-ag-practice' if ag else 'src-ttud-gen-practice','practice','Luyện code',c.lower(),dict(id=f'q-ttud-lc-{c.lower()}-{n}',topic=p['topic'],type='coding_problem',question_text=p['statement'],answer_status='test_cases_only',lecture_refs=p['lecture_refs'],content_origin='generated',difficulty=p['difficulty'],note=p['source'],
          practice={'title':p['title'],'input_format':p['input_format'],'output_format':p['output_format'],'constraints':p['constraints'],'tests':p['tests']}))
    return Q,list(E.values())
