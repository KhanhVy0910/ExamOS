"""os_scan_src.txt (đề + dòng '!' giải thích) -> transcripts/os-exam-scan.txt, explanations/os-scan.txt; thêm tham chiếu câu trùng"""
import json,os
H=os.path.dirname(os.path.abspath(__file__));T=[];X=[];doc=qid=None;opened=False
for l in open(H+'/os_scan_src.txt',encoding='utf8').read().rstrip('\n').split('\n'):
    if l.startswith('!'):
        if not opened: X.append('@q '+qid);opened=True
        X.append(l[1:]);continue
    if l.startswith('@doc '): doc=l[5:]
    if l.startswith('Q|'): qid=doc+':'+l.split('|')[1];opened=False
    T.append(l)
def ref(t,p,no):
    pg=','.join(map(str,p)) if isinstance(p,(list,tuple)) else str(p)
    T.append((f'=|{t}|{pg}|{no}' if t.startswith(('os-exam-ck','os-exam-gk-hai:')) else f'~|@{t}|{pg}|{no}'))
def D(d): T.append('@doc '+d)
O='os-bank-ontap:';B='os-bank-300:';H1='os-exam-gk-hai:'
K={'cpusched':'os-exam-ck20241:cpusched','dead':'os-exam-ck20221:deadlock','busy':'os-exam-ck20221:busywait','thr':'os-exam-ck20221:thread','eff':'os-exam-ck20241:33e5ef','io':'os-exam-ck20241:555aed'}
def tgt(x): return K.get(x) or (O+x if x.isdigit() else H1+x)
b3=json.load(open(H+'/../operating-systems/questions/os-bank-300.json',encoding='utf8'))['questions']
def pages(d,no):
    if d=='os-exam-gk20242': n=int(no[1:]);return [1] if n<17 else [1,2] if n==17 else [2]
    if d=='os-exam-gk-bang':
        n=int(no[1:]);return [p for p,(a,z) in enumerate([(1,10),(10,20),(20,28),(28,39),(40,45)],1) if a<=n<=z]
    n=int(no[3:]);A=no[0]=='A';r=[(1,9),(9,24),(25,38),(38,40)] if A else [(1,10),(11,25),(25,38),(38,40)]
    p=[i for i,(a,z) in enumerate(r,1) if a<=n<=z];return p+[i+12 for i in p] if A else [i+4 for i in p]+[i+8 for i in p]
for d in('os-exam-gk20242','os-exam-gk-bang','os-exam-gk-huy'):
    D(d)
    for q in b3:
        for o in q['occurrences']:
            if o['doc']==d: ref(q['id'],pages(d,o['no']),o['no'])
    if d.endswith('bang'): ref(B+'137',4,'C30')
    if d.endswith('huy'):
        for no,t in(('B-C05','110'),('B-C08','137'),('B-C21','083')): ref(O+t,pages(d,no),no)
D('os-exam-thu20202')
for p,s in{1:'1=030 2=031',2:'4=011 5=017 6=040',3:'7=016 8=039 9=034',4:'10=010 11=037 12=009',5:'13=025 14=021 15=022',6:'16=027 17=001 18=018',7:'19=038 20=005'}.items():
    for x in s.split(): n,t=x.split('=');ref(O+t,p,n)
D('os-exam-thu20232')
for p,s in{(1,):'0373ee=044 282ae8=092 805ab8=184 8a7981=072',(2,):'09f8cd=194 c3ecd2=185 1a1852=089 e5ecb4=070',(2,3):'2c3b7f=074',(3,):'fefebd=086 0251b5=196'}.items():
    for x in s.split(): n,t=x.split('=');ref(O+t,p,n)
D('os-quiz-hai')
for p,n,t in((1,'02','036'),([5,6],'08','031'),([6,7],'09','029'),([7,8],'10','059')): ref(O+t,p,n)
D('os-exam-gk-hai')
def paper(pre,s,pg):
    for x in s.split():
        n,t=x.split('=');t=tgt(t)
        if t!=f'{H1}{pre}-{int(n):02d}': ref(t,pg(int(n)),f'{pre}-{int(n):02d}')
paper('D1','2=205 3=121 4=006 8=cpusched 9=eff 10=118 11=dead 15=busy 22=013 24=028 26=019 27=005 28=008 29=117 30=thr',lambda n:[1,7] if n<15 else [2,8])
paper('D2','1=205 2=D1-05 3=D1-13 4=D1-12 5=D1-16 6=D1-17 7=D1-25 8=D1-01 9=005 10=008 11=028 12=busy 13=D1-23 14=121 15=D1-20 16=D1-18 17=D1-19 19=dead 20=D1-14 21=eff 22=cpusched 23=019 24=013 25=thr 26=118 27=006 28=117 29=D1-06 30=D1-07',lambda n:5 if n<15 else 6)
paper('D3','1=D1-01 3=006 4=117 5=cpusched 6=T-26 8=D1-12 9=busy 10=thr 11=005 13=D1-14 14=118 16=D1-16 18=D1-25 19=T-45 20=io 21=009 22=121',lambda n:11 if n<7 else 12 if n<11 else 11 if n==11 else 13 if n in(13,18,19) else 14 if n<18 else 15)
ref(B+'089',14,'D3-17')
paper('D4','1=D1-01 2=205 3=121 4=006 5=D1-05 6=D1-06 7=D1-07 8=cpusched 9=021 10=118 11=dead 12=D1-14 13=002 14=D1-12 15=D1-13 16=192 17=D1-17 18=D1-18 19=D1-19 20=D1-20 21=D1-21 22=D2-18 23=D1-25 24=D1-23 25=005 27=117 28=013 30=thr',lambda n:17 if n<24 else 18)
tp={8:[19,20],9:20,10:20,12:21,13:[21,22],15:[22,23],16:[23,24],18:24,19:25,22:26,23:27,24:27,25:[27,28],27:[28,29],28:29,30:30,31:[30,31],32:31,33:32,34:[32,33],35:33,36:33,39:[34,35],40:[35,36],41:36,43:[37,38],44:38}
paper('T','8=D1-05 9=117 10=019 12=120 13=021 15=008 16=D1-07 18=022 19=D1-25 22=thr 23=cpusched 24=io 25=016 27=118 28=dead 30=015 31=D1-13 32=020 33=D1-12 34=005 35=121 36=006 39=D1-14 40=D1-06 41=119 43=D1-16 44=D1-01',lambda n:tp[n])
D('os-exam-gk-hai-studocu')
open(H+'/transcripts/os-exam-scan.txt','w',encoding='utf8',newline='\n').write('\n'.join(T)+'\n')
open(H+'/explanations/os-scan.txt','w',encoding='utf8',newline='\n').write('\n'.join(X)+'\n')
print(len(T),len(X))
# --- đề cương, ghi chú ---
S2=open(H+'/os_outline_src.txt',encoding='utf8').read().rstrip('\n').split('\n');T=[];X=[];opened=False
for l in S2:
    if l.startswith('!'):
        if not opened: X.append('@q '+qid);opened=True
        X.append(l[1:]);continue
    if l.startswith('@doc '): doc=l[5:]
    if l.startswith('Q|'): qid=doc+':'+l.split('|')[1];opened=False
    T.append(l)
D('os-note-hai')
fix={'5':'026','13':'008','32b':'017','33':'027','34':'035','37':'021','45':'D1-16','47':'T-29','49':'122','71':'os-quiz-hai:07','74':'os-quiz-hai:03','76':'os-quiz-hai:06','80':'D1-13','82':'008','85':'D1-05','89':'dead','91':'thr','92':'D1-07','94':'io'}
for no,p,t,s in json.load(open(H+'/transcripts/_note_hai_refs.json')):
    k='32b' if (no=='32' and p==13) else no
    if no in('20','46','68') or p>=35 or (no=='12' and p==9): continue
    x=fix.get(k,t);x=x if ':' in x else tgt(x)
    ref(x,p,k)
for no,p,t in(('SCAN',[9,10],'054'),('98b',36,'034'),('100',36,'040'),('101',36,'037'),('102',36,'038'),('util',26,'106'),('RR',18,'011'),('Job/CPU',15,None)):
    if t: ref(O+t,p,no)
T.append('=|os-exam-thu20202:21|15|TL-jobcpu')
T=[l.replace('~|@os-quiz-hai','=|os-quiz-hai') for l in T]
open(H+'/transcripts/os-outline.txt','w',encoding='utf8',newline='\n').write('\n'.join(T)+'\n')
open(H+'/explanations/os-outline.txt','w',encoding='utf8',newline='\n').write('\n'.join(X)+'\n')
print(len(T),len(X))
