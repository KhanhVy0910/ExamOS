"""Hợp nhất claude-knowledge + antigravity-knowledge/web-data -> knowledge-base/. Chạy lại được; chỉ ghi trong knowledge-base/data và knowledge-base/assets."""
import json,re,os,shutil,collections as C,posixpath as pp
from kbload import load,SUB,O,J
from ag_patches import patch
import sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/ttud')
import merge_ttud as TU
R=os.path.dirname(O);AG=R+'/antigravity-knowledge';KB=R+'/knowledge-base'
NAME={'ce':('Nhập môn kỹ thuật truyền thông','Kỹ thuật truyền thông'),'cn':('Mạng máy tính','Mạng máy tính'),'is':('Nhập môn an toàn thông tin','An toàn thông tin'),'os':('Nguyên lý hệ điều hành','Hệ điều hành')}
T={'single':'mcq','multiple':'multi_select','short':'short_answer','essay':'essay'}
EXK={'exercise-slides':'exercise_set','exercise':'exercise_set','lecture-notes':'exercise_set','lab':'exercise_set','question-bank':'question_bank','outline':'question_bank','notes':'question_bank','mooc-quiz':'lms_quiz','scan-exam':'past_exam','exam':'past_exam','photo-exam':'photo_exam'}
CTX={'multi':0}
D=C.defaultdict(list);ASSET={}
def asset(sid,src,caption=''):
    """src: đường dẫn tương đối từ gốc repo; trả về id, chép tệp vào knowledge-base/assets/<môn>/"""
    if src in ASSET: return ASSET[src]['id']
    assert os.path.isfile(R+'/'+src),src
    tail=re.sub(r'^.*?/(assets|diagrams)/','',src);i='img-'+sid+'-'+re.sub(r'[^\w]+','-',tail.rsplit('.',1)[0]).strip('-').lower()
    if i in {a['id'] for a in ASSET.values()}: i+='-'+src.rsplit('.',1)[1]
    ASSET[src]={'id':i,'subject_id':sid,'kind':'source_figure','origin':'source_original','path':f'assets/{sid}/{tail}','mime_type':{'webp':'image/webp','png':'image/png','jpg':'image/jpeg','jpeg':'image/jpeg','svg':'image/svg+xml'}[src.rsplit('.',1)[1].lower()],'caption':caption,'repo_source':src,'replaces_or_illustrates':[]}
    return i
RF=lambda refs:[{'source_id':r['doc'],'pages':r['pages']} for r in refs or []]
def md_images(sid,md,base):
    ids=[]
    def f(m):
        src=pp.normpath(pp.join(base,m[2]));ids.append(asset(sid,src,m[1]));return f"![{m[1]}]({ASSET[src]['path']})"
    return re.sub(r'!\[([^\]]*)\]\(([^)\s]+)\)',f,md),ids
def mine(s,c):
    b=f'{O}/{s}';Q,bad=load(s);assert not bad
    E=J(b+'/explanations.json');E=E.get('explanations',E);INV={x['id']:x for x in J(b+'/inventory.json')}
    for x in INV.values():
        D['sources'].append({'id':x['id'],'subject_id':c,'kind':x['kind'],'source_path':x['source'],'pages':x['pages'],'status':x['status'],'unprocessed':x['unprocessed'],'note':x['note'] or None,'transcript':[f'claude-knowledge/{s}/{p}' for p in x['outputs'] if p.startswith('sources/')]})
    ch={}
    for l in J(b+'/lessons.json'):
        n=l['chapter'];cid=f'{c}-ch{n:02d}';ch[n]=(cid,l['id']);md=open(f"{b}/{l['file']}",encoding='utf8').read()
        md,im=md_images(c,md,f'claude-knowledge/{s}/theory')
        tips=re.search(r'\n## (?:Trọng tâm|Lưu ý|Ghi nhớ)[^\n]*\n([\s\S]*?)(?=\n## |\Z)',md)
        kp=[re.sub(r'^- ','',z) for z in (tips[1].splitlines() if tips else []) if z.startswith('- ')]
        first=next((z.strip() for z in md.split('\n## ')[1].splitlines()[1:] if z.strip() and z.strip()[0] not in '|!>'),'')
        D['chapters'].append({'id':cid,'subject_id':c,'chapter_code':f'ch{n:02d}','order':n,'title':f"Chương {n}: {l['title']}",'summary':first[:400],'lesson_id':l['id'],'diagrams':[]})
        D['lessons'].append({'id':l['id'],'subject_id':c,'chapter_id':cid,'order':n,'slug':f'ch{n:02d}','title':f"Chương {n}: {l['title']}",'is_overview':False,'summary':first[:400],'content_md':md,'key_points':kp,'headings':[{'level':len(m[1]),'text':m[2]} for m in re.finditer(r'^(##+) (.+)$',md,re.M)],'mermaid_diagrams':[],'diagrams':im,'slide_errata':[],'source_refs':[{'source_id':l['source'],'pages':[]}],'file_path':f"claude-knowledge/{s}/{l['file']}"})
    for f,t in (('glossary','concepts'),('formulas','formulas'),('flashcards','flashcards')):
        for x in J(f'{b}/{f}.json'):
            cid,lid=ch[x['chapter']];y={k:v for k,v in x.items() if k not in('subject','chapter','refs')}
            y={'id':y.pop('id'),'subject_id':c,'chapter_id':cid,'lesson_id':lid,**y,'source_refs':RF(x['refs']),'tags':[c,cid]}
            if t=='flashcards': y.update(hint=None,difficulty=None)
            D[t].append(y)
    ex=C.defaultdict(list)
    for q in Q:
        e=E.get(q['id']);o=q['options'];ids='q-'+q['id'].replace(':','-');src=q['answer'];ca=None;ct=None
        if o:
            ans=e['answer'];st='inferred' if e['conflict_with_source'] or e['answer_added'] or q['answer_source'] in('derived','student') else 'verified_from_source'
            if not src and ans: st='inferred'
            if not ans: st='no_correct_option'
            ca=(ans[0] if len(ans)==1 else ans) if ans else None;ct='; '.join(z['text'] for z in o if z['key'] in ans) or None
        else:
            ans=[];ct='\n'.join(map(str,src)) if isinstance(src,list) else src;ct=ct or None
            st='not_provided' if not ct else 'inferred' if q['answer_source'] in('derived','student',None) else 'verified_from_source'
        occ=q['occurrences'];p=occ[0]['doc'] if occ else q['id'].split(':')[0];n=q['chapter'];cid,lid=ch.get(n,(None,None))
        ty=T[q['type']]
        if ty=='mcq' and len(ans)>1 and not q.get('accept_any'): ty='multi_select'
        y={'id':ids,'subject_id':c,'chapter_id':cid,'lesson_id':lid,'chapter_source':'keyword_classified' if q.get('chapter_source')=='auto' else 'manual','chapter_confidence':'medium' if q.get('chapter_source')=='auto' else 'high','topic':q['topic'],'type':ty,'collection':p,'exam_id':f'exam-{p}','question_number':occ[0].get('no') if occ else None,'question_text':((q['context']+'\n\n') if q.get('context') else '')+q['stem'],
        'options':[{'key':z['key'],'text':z['text'],'is_correct':(z['key'] in ans) if ans else (False if st=='no_correct_option' else None),'image_id':None} for z in o],'correct_answer':ca,'correct_answer_text':ct,'answer_status':st,
        'explanation':e['why_correct'] if e else q.get('explanation'),'explanation_origin':'claude' if e else ('claude' if q.get('explanation') and q['answer_source'] in('derived',None) else 'source' if q.get('explanation') else None),
        'option_explanations':e['why_wrong'] if e else {},'lecture_refs':RF(e['lecture_refs']) if e else [],'ref_note':e.get('ref_note') if e else None,'source_explanation':q.get('explanation') if e else None,
        'source_answer':src if o else None,'source_answer_kind':q['answer_source'],'conflict_with_source':bool(e and e['conflict_with_source']),'alt_answers':q.get('alt_answers') or [],
        'diagrams':[],'source_images':[asset(c,f'claude-knowledge/{s}/{i}') for i in q.get('images') or []],'tags':[c,cid or 'ngoai-chuong-trinh',p],
        'provenance':{'source_id':p,'source_path':INV[p]['source'],'pages':(occ[0].get('pages') or []) if occ else [],'extraction_method':q['origin'],'confidence':None,'notes':q.get('note')},
        'occurrences':[{'source_id':z['doc'],'pages':z.get('pages') or [],'no':z.get('no')} for z in occ]}
        if q.get('accept_any'): y['accept_any']=True
        D['questions'].append(y)
        for z in occ: ex[z['doc']].append((ids,z))
    nat=lambda v:[int(t) if t.isdigit() else t for t in re.split(r'(\d+)',str(v)) if t]
    for d in INV:
        if d not in ex: continue
        seen=[];pr=sorted(ex[d],key=lambda z:(min(z[1].get('pages') or [9999]),[(0,v,'') if isinstance(v,int) else (1,0,v) for v in nat(z[1].get('no'))]))
        for i,_ in pr:
            if i not in seen: seen.append(i)
        k=INV[d]['kind'];t=re.search(r'(20\d\d\d)',d)
        D['exams'].append({'id':'exam-'+d,'subject_id':c,'title':os.path.splitext(os.path.basename(INV[d]['source']))[0],'term':t[1] if t else None,'kind':('giua_ky' if '-gk' in d else 'cuoi_ky' if '-ck' in d else EXK[k]) if EXK.get(k)=='past_exam' else EXK.get(k,'exercise_set'),'duration_minutes':None,'question_ids':seen,'notes':INV[d]['note'] or None})
    D['subjects'].append({'id':c,'code':None,'slug':s,'name':NAME[c][0],'short_name':NAME[c][1],'description':'','kind':'course','source_file_count':len(INV),'data_origin':'claude-knowledge'})
EXP=J(R+'/claude-knowledge/_pipeline/ktpm/explanations.json') if os.path.exists(R+'/claude-knowledge/_pipeline/ktpm/explanations.json') else {}
MASK={'p001':(60,238,300,282),'p008':(20,222,64,252),'p009':(20,196,238,232),'p012':(20,150,144,182)}
def explain(q,SP):
    """Nạp lời giải KTPM (ktpm/a*.txt -> explanations.json) vào câu hỏi."""
    g=next((v for k,v in SP.items() if '03.-Tai-Lieu-Doc-IT3180' in k),None);lp=q.pop('lecture_pages',None)
    if lp: q.update(lecture_refs=[{'source_id':g,'pages':lp}],explanation_origin='claude')
    e=EXP.get(q['id'])
    if not e: return
    old=q['explanation']
    if old and not re.match(r'Quiz .*Question',old): q['source_explanation']=old
    q.update(explanation=e['why'],explanation_origin='claude',option_explanations=e['options'],lecture_refs=[{'source_id':g,'pages':e['pages']}] if e['pages'] else [],ref_note=e['note'])
    if q['answer_status']=='verified_from_source' and not e['conflict'] or not e['key']: return
    if e['conflict']: q.update(source_answer=q['correct_answer'],source_answer_kind='key',conflict_with_source=True)
    elif q['correct_answer'] and list(q['correct_answer'])!=list(e['key']): print('ĐỔI đáp án suy luận',q['id'],q['correct_answer'],'→',e['key'])
    for o in q['options']: o['is_correct']=o['key'] in e['key']
    q.update(answer_status='inferred',correct_answer=e['key'] if len(e['key'])==1 else list(e['key']),correct_answer_text='; '.join(o['text'] for o in q['options'] if o['is_correct']))
    if len(e['key'])>1:
        if e['any']: q['accept_any']=True
        elif q['type']=='mcq': q['type']='multi_select'
def ag():
    W=lambda f:J(f'{AG}/web-data/{f}.json');slug={'ktpm':'ky-thuat-phan-mem','ttud':'thuat-toan-ung-dung','tthcm':'tu-tuong-ho-chi-minh','lichthi':'lich-thi'}
    A={}
    for a in W('assets'):
        old=a['id'];i=asset(a['subject_id'],a['repo_path'],a['caption'] if '/' not in (a['caption'] or '/') else '');z=ASSET[a['repo_path']];z.update(id=old,kind=a['kind'],origin=a['origin'],replaces_or_illustrates=a.get('replaces_or_illustrates') or []);A[old]=1
    junk=lambda t:re.match(r'\**(ID bài học|Nguồn|Mã môn)',t)
    for x in W('subjects'):
        if x['kind']=='course': D['subjects'].append({'id':x['id'],'code':x['code'],'slug':slug[x['id']],'name':x['name'],'short_name':x['short_name'],'description':x['description'],'kind':'course','source_file_count':x['source_file_count'],'data_origin':'antigravity-knowledge'})
    for x in W('chapters'): D['chapters'].append({k:v for k,v in x.items() if not k.endswith('_count')})
    for x in W('lessons'):
        if x['subject_id']=='ttud': x['source_refs']=x.get('source_refs') or [];D['lessons'].append(TU.lesson(x,md_images));continue
        x['key_points']=[k for k in x['key_points'] if not junk(k)];x['source_refs']=x.get('source_refs') or []
        x['content_md'],im=md_images(x['subject_id'],x['content_md'],f"antigravity-knowledge/{slug[x['subject_id']]}/lessons");x['diagrams']=list(dict.fromkeys((x['diagrams'] or [])+im));D['lessons'].append(x)
    D['concepts']+=[{**x,'source_refs':[]} for x in W('concepts') if x['term']!='ID bài học' and x['subject_id']!='ttud']
    D['formulas']+=[{**x,'source_refs':[],'tags':[x['subject_id'],x['chapter_id']]} for x in W('formulas')]
    D['flashcards']+=[{**x,'kind':None,'source_refs':[]} for x in W('flashcards') if x['subject_id']!='ttud' or x['front'].startswith('Công thức')]
    SP={}
    for s in slug.values():
        for x in J(f'{AG}/{s}/inventory.json')['items']:
            i=x['source_id']
            if i in SP.values(): i+='-'+(re.search(r'(20\d{3})',x['source_path']) or [0,str(len(SP))])[1]
            SP[x['source_path']]=i
    assert len(set(SP.values()))==len(SP)
    Q,log=patch(W('questions'))
    for q in Q:
        for z in q['options']:
            f=z.pop('image_file',None)
            if f: z['image_id']=asset(q['subject_id'],f,'Hình phương án, cắt từ trang nguồn')
        for z in q.pop('extra_images',[]): q['source_images'].append(asset(q['subject_id'],z,'Cắt từ trang nguồn'))
        q['provenance']['source_id']=SP[q['provenance']['source_path']]
        for k in('confidence','notes'): q['provenance'].setdefault(k,None)
        if not q['options'] and q['correct_answer'] and not q['correct_answer_text']: q['correct_answer_text']=q['correct_answer'] if isinstance(q['correct_answer'],str) else '\n'.join(map(str,q['correct_answer']))
        if not q['options']: q['correct_answer']=None
        q.update(explanation_origin='source' if q['explanation'] else None,option_explanations={},lecture_refs=[],ref_note=None,source_explanation=None,source_answer=None,source_answer_kind=None,conflict_with_source=False,alt_answers=[],occurrences=[{'source_id':q['provenance'].get('source_id'),'pages':q['provenance'].get('pages') or [],'no':q['question_number']}],merge_notes=log.get(q['id'][7:]) if q['id'].startswith('q-ktpm-') else None);D['questions'].append(q);explain(q,SP)
    qi={q['id'] for q in Q}
    for e in W('exams'):
        if e['id']=='exam-ktpm-q100-p2': e['question_ids']+=[f'q-ktpm-q100-p2-{n:03d}' for n in range(97,101)]
        if e['id']=='exam-ktpm-q100-p1': e['question_ids']+=[f'q-ktpm-q100-p1-{n}' for n in range(101,106)]
        D['exams'].append({k:e[k] for k in('id','subject_id','title','term','kind','duration_minutes','question_ids','notes')})
    for s in slug.values():
        for x in J(f'{AG}/{s}/inventory.json')['items']:
            D['sources'].append({'id':SP[x['source_path']],'subject_id':next(k for k,v in slug.items() if v==s),'kind':None,'source_path':x['source_path'],'pages':x.get('total_pages'),'status':x['status'],'unprocessed':x.get('unprocessed_pages') or [],'note':x.get('notes'),'transcript':['antigravity-knowledge/'+p for p in x.get('outputs',[])]})
    LT={l['chapter_id']:l['id'] for l in D['lessons'] if l['subject_id']=='ttud' and l['chapter_id']};c,f=TU.concepts(LT);D['concepts']+=c;D['flashcards']+=f
    q,e=TU.questions(LT,{z['id']:z['title'] for z in D['chapters']});D['questions']+=q;D['exams']+=e;D['sources']+=TU.sources()
    return log,W('schedule')
if __name__=='__main__':
    for s,c in SUB.items(): mine(s,c)
    log,sch=ag();D['assets']=list(ASSET.values())
    for q in D['questions']:
        for k,v in(('content_origin','source'),('difficulty',None),('practice',None)): q.setdefault(k,v)
    for x in D['exams']: x['question_count']=len(x['question_ids'])
    for f in('questions','concepts','formulas','flashcards'):
        n=C.Counter(x['chapter_id'] for x in D[f])
        for z in D['chapters']: z[f[:-1]+'_count']=n[z['id']]
    for l in D['lessons']: l['estimated_read_minutes']=max(1,round(len(l['content_md'].split())/200))
    for s in D['subjects']:
        for f in('chapters','lessons','questions','concepts','formulas','flashcards','exams'): s[f[:-1]+'_count']=sum(x['subject_id']==s['id'] for x in D[f])
        s['answered_question_count']=sum(q['subject_id']==s['id'] and q['answer_status'] in('verified_from_source','inferred','generated_key') for q in D['questions'])
        if not s['description']: s['description']=f"{s['chapter_count']} chương lý thuyết, {s['question_count']} câu hỏi từ {s['source_file_count']} tài liệu; mọi câu trắc nghiệm có giải thích."
    bys={s['slug']:s['id'] for s in D['subjects']}
    for e in sch['exams']: e['kb_subject_id']=bys.get(e['subject_slug'])
    # phân bố câu hỏi theo chương/chủ đề
    st=[]
    for z in D['chapters']:
        q=[x for x in D['questions'] if x['chapter_id']==z['id']];past={i for e in D['exams'] if e['kind'] in('giua_ky','cuoi_ky','past_exam','photo_exam') for i in e['question_ids']}
        st.append({'subject_id':z['subject_id'],'chapter_id':z['id'],'question_count':len(q),'in_past_exams':sum(x['id'] in past for x in q),'by_type':dict(C.Counter(x['type'] for x in q)),'topics':[{'topic':t,'count':n} for t,n in C.Counter(x['topic'] for x in q).most_common()]})
    D['question_stats']=st
    os.makedirs(KB+'/data',exist_ok=True)
    for f,v in list(D.items())+[('schedule',sch),('ag_corrections',log)]: json.dump(v,open(f'{KB}/data/{f}.json','w',encoding='utf8',newline='\n'),ensure_ascii=False,indent=1)
    n=0
    for src,a in ASSET.items():
        t=f"{KB}/{a['path']}"
        if not os.path.exists(t) or os.path.getsize(t)!=os.path.getsize(R+'/'+src): os.makedirs(os.path.dirname(t),exist_ok=True);shutil.copyfile(R+'/'+src,t);n+=1
    for f,b in MASK.items():   # che họ tên, mã số sinh viên lộ trên ảnh chụp đề
        from PIL import Image,ImageDraw
        s=next(k for k in ASSET if k.endswith(f'/img-ktpm-exam20211-scan-{f}.png'));im=Image.open(R+'/'+s).convert('RGB');ImageDraw.Draw(im).rectangle(b,fill=(90,90,90));im.save(f"{KB}/{ASSET[s]['path']}")
    print({k:len(v) for k,v in D.items()},'chép',n)
    o=['# Phân bố câu hỏi theo chương','','Sinh tự động bởi `claude-knowledge/_pipeline/merge_kb.py`. "Trong đề thi" là số câu có mặt trong ít nhất một đề giữa kỳ, cuối kỳ hoặc ảnh đề. Đầy đủ chủ đề ở `data/question_stats.json`.','']
    CH={z['id']:z for z in D['chapters']}
    for s in D['subjects']:
        o+=[f"## {s['name']}",'','| Chương | Số câu | Trong đề thi | Chủ đề nhiều câu nhất |','|---|---|---|---|']
        for x in st:
            if x['subject_id']==s['id']: o.append(f"| {CH[x['chapter_id']]['title']} | {x['question_count']} | {x['in_past_exams']} | {'; '.join(t['topic']+' ('+str(t['count'])+')' for t in x['topics'][:3]).replace('|','/')} |")
        n=sum(q['subject_id']==s['id'] and not q['chapter_id'] for q in D['questions']);o+=(['',f'Ngoài chương trình: {n} câu (đề K53 của ngành viễn thông).'] if n else [])+['']
    open(KB+'/PHAN-BO-CAU-HOI.md','w',encoding='utf8',newline='\n').write('\n'.join(o))
