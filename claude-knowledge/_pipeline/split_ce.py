"""ce_lec_src.txt, ce_bt_src.txt (đề + dòng '!' giải thích) -> transcripts/ce-*.txt, explanations/ce-lec-bt.txt; thêm tham chiếu ce-ex-ch1-3 và câu bài giảng trùng quiz MOOC"""
import os,json,re
H=os.path.dirname(os.path.abspath(__file__));X=[]
for src,out in(('ce_lec_src','ce-lec-mcq'),('ce_bt_src','ce-exercises')):
    T=[];doc=qid=None;opened=False
    for l in open(f'{H}/{src}.txt',encoding='utf8').read().rstrip('\n').split('\n'):
        if l.startswith('!'):
            if not opened: X.append('@q '+qid);opened=True
            X.append(l[1:]);continue
        if l.startswith('@doc '): doc=l[5:]
        if l.startswith('Q|'): qid=doc+':'+l.split('|')[1];opened=False
        T.append(l)
    if src=='ce_bt_src':
        T.append('@doc ce-ex-ch1-3')      # bản tiếng Anh của bài tập ch.1-3 trong bài giảng, số thứ tự lệch
        for c,n0,k,pg in((1,9,8,lambda i:1),(2,10,9,lambda i:2),(3,8,7,lambda i:4 if i>5 else 3)):
            for i in range(1,k+1): T.append(f'=|ce-lec:BT{c}.{i}|{pg(i) if (c,i)!=(3,5) else "3,4"}|{c}.{n0+i-1}')
    else:
        T.append('@doc ce-lec')
        for no,pg,q in json.load(open(H+'/transcripts/_ce_lec_quiz.json',encoding='utf8')): T.append(f'~|@{q}|{pg}|Câu {no}')
    open(f'{H}/transcripts/{out}.txt','w',encoding='utf8',newline='\n').write('\n'.join(T)+'\n')
open(H+'/explanations/ce-lec-bt.txt','w',encoding='utf8',newline='\n').write('\n'.join(X)+'\n')
