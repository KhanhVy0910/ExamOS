"""Hai ngân hàng câu hỏi HTML môn HĐH (dữ liệu JSON nhúng) -> questions/*.json"""
import re,json,os,html
H=os.path.dirname(os.path.abspath(__file__));OUT=os.path.dirname(H);D=OUT+'/operating-systems/questions';os.makedirs(D,exist_ok=True)
M={d['id']:d for d in json.load(open(H+'/manifest.json',encoding='utf8'))}
def cl(s):
    s=re.sub(r'<br\s*/?>','\n',s);s=re.sub(r'<sup>(.*?)</sup>',r'^{\1}',s);s=re.sub(r'<sub>(.*?)</sub>',r'_{\1}',s)
    s=re.sub(r'<pre[^>]*>(.*?)</pre>',r'\n```\n\1\n```\n',s,flags=re.S);s=re.sub(r'</?(?:b|i|em|strong|span|div|p|code)[^>]*>','',s);return html.unescape(s).strip()
def tbl(s):
    def f(m):
        R=[[cl(c) for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',r,re.S)] for r in re.findall(r'<tr[^>]*>(.*?)</tr>',m[0],re.S)]
        w=max(map(len,R));R=[r+['']*(w-len(r)) for r in R];l=lambda r:'| '+' | '.join(r)+' |'
        return '\n\n'+'\n'.join([l(R[0]),'|'+'---|'*w]+[l(r) for r in R[1:]])+'\n\n'
    return re.sub(r'<table.*?</table>',f,s,flags=re.S)
def ch300(q):
    s=q.lower()
    if re.search(r'semaphore|găng|critical|mutex|đồng bộ|synchron|deadlock|bế tắc|banker|race|wait\(|signal\(|dekker|peterson|test.?and.?set|monitor|producer|need|allocation|loại trừ|tài nguyên.*(p1|r1)|đói tài nguyên|triết gia|đọc.ghi|reader|\bp\(s|v\(s',s): return 3
    if re.search(r'tiến trình|process|luồng|thread|lập lịch|điều phối|schedul|fcfs|sjf|srtf|round|quantum|pcb|cpu|burst|fork|ipc|thông điệp|message|pipe|hàng đợi|ngữ cảnh|context',s): return 2
    if re.search(r'phân trang|page|bộ nhớ ảo|phân đoạn|tlb|frame',s): return 4
    return 1
if __name__=='__main__':
    t=open(M['os-bank-300']['local'],encoding='utf8').read();P,_=json.JSONDecoder().raw_decode(t[t.index('const D=')+8:]);o=[];n=0
    for p in P:
        for q in p['qs']:
            n+=1;sr=re.findall(r'class="src">\[(.*?)\]',q['q']);stem=cl(tbl(re.sub(r'\s*<span class="src">.*?</span>','',q['q'])));z=dict(id=f'os-bank-300:{n:03d}',subject='operating-systems',chapter=ch300(stem+' '+' '.join(q.get('o') or [])),topic=re.sub(r'PHẦN \w+ – ','',p['title']),type={'sc':'single','mc':'multiple','fl':'short'}[q['t']],stem=stem,options=[dict(key=chr(65+i),text=cl(x)) for i,x in enumerate(q.get('o') or [])],answer=[chr(65+i) for i in q['a']] if q['t']!='fl' else str(q['a']),answer_source='key',origin='extracted',occurrences=[dict(doc='os-bank-300',pages=[],no=n)])
            if sr:
                k,_,c=sr[0].partition('-');z['original_ref']=sr[0];z['occurrences'].append(dict(doc={'20242':'os-exam-gk20242','Bang':'os-exam-gk-bang','Huy':'os-exam-gk-huy','TuanAnh':'os-exam-gk-tanh'}[k],pages=[],no=c))
            if q.get('e'): z['explanation']=cl(q['e'])
            o.append(z)
    from classify import classify
    for z in o:
        z['chapter'],z['topic']=classify('operating-systems',z['stem'],' '.join(x['text'] for x in z['options']));z['chapter_source']='auto'
    json.dump(dict(doc='os-bank-300',source=M['os-bank-300']['source'],note='Đáp án lấy từ ngân hàng HTML (do người soạn), chưa phải đáp án chính thức của trường.',questions=o),open(D+'/os-bank-300.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    u=open(M['os-bank-326']['local'],encoding='utf8').read();S=json.loads(re.search(r'<script[^>]*id="?quizdata"?[^>]*>(.*?)</script>',u,re.S)[1]);r=[]
    for n,q in enumerate(S['questions'],1):
        r.append(dict(id=f'os-bank-326:{n:03d}',subject='operating-systems',chapter=3 if q['cat'] in('Đồng bộ','Bế tắc','Bài tập Banker','Bài tập Semaphore') else 2,topic=q['cat'],type='single',stem=cl(q['q']),options=[dict(key=chr(65+i),text=cl(x)) for i,x in enumerate(q['options'])],answer=[chr(65+q['correct'])],answer_source='key',explanation=cl(q['exp']),option_explanations=[cl(x) for x in q['reasons']],highlight=bool(q.get('highlight')),origin='extracted',occurrences=[dict(doc='os-bank-326',pages=[],no=n,slide_ref=f"HDH Chương 2 (341 slide), slide {q['page']}")]))
    json.dump(dict(doc='os-bank-326',source=M['os-bank-326']['source'],questions=r,slide_excerpts=S['excerpts']),open(D+'/os-bank-326.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
    import collections;print(len(o),collections.Counter(z['chapter'] for z in o),len(r));print([z['stem'][:80] for z in o if z['chapter'] in(1,4)][::6]);print([z['stem'] for z in o if '|' in z['stem']][:1])
