# -*- coding: utf-8 -*-
"""Sinh giải thích cho phần số liệu của os-bank-326 (câu 227-326) bằng tính toán."""
import json,re
from gen_sched import sim,stats,gantt
D=json.load(open('../operating-systems/questions/os-bank-326.json',encoding='utf8'));L=D if isinstance(D,list) else D['questions']
out=[];bad=[]
for x in L:
    no=int(x['id'].split(':')[1]);s=x['stem']
    if no<227 or not x.get('options'):continue
    O=[(o['key'],o['text'].strip()) for o in x['options']];key=set(x['answer']);good=set();W={}
    if 'Burst Time' in s:
        m=re.search(r'lần lượt (\d+), (\d+), (\d+)',s) or re.search(r'P1=(\d+), P2=(\d+), P3=(\d+)',s)
        ps=[(f'P{i+1}',0,int(m[i+1]),0) for i in range(3)]
        alg='RR' if 'Round Robin' in s else 'SJF' if 'SJF' in s else 'FCFS';q=int(re.search(r'q=(\d+)',s)[1]) if alg=='RR' else 0
        tg=re.search(r'chờ của (P\d)',s)[1];seg=sim(ps,alg,q);f,t,w=stats(ps,seg);ans=w[tg];b=dict((p[0],p[2]) for p in ps)
        ref={'RR':'os-lec-ch02:149','SJF':'os-lec-ch02:147','FCFS':'os-lec-ch02:146'}[alg]
        why=f'Thứ tự chạy: {gantt(seg)}. {tg} đến lúc 0, xong lúc {f[tg]}, dùng CPU {b[tg]} nên chờ {f[tg]} - {b[tg]} = {ans}.'
        alt={t[tg]:f'thời gian hoàn thành của {tg}, chưa trừ {b[tg]} đơn vị chạy CPU'}
        alt.setdefault(b[tg],f'thời gian dùng CPU của {tg}, không phải thời gian chờ')
        for a in w:
            if a!=tg: alt.setdefault(w[a],f'thời gian chờ của {a}')
        for a in t:
            if a!=tg: alt.setdefault(t[a],f'thời gian hoàn thành của {a}')
        al='FCFS' if alg!='FCFS' else 'SJF';alt.setdefault(stats(ps,sim(ps,al))[2][tg],f'thời gian chờ của {tg} theo {al}')
        tot=sum(b.values())
        for k,v in O:
            v=int(v)
            if v==ans: good.add(k)
            elif v in alt: W[k]=f'{v} là {alt[v]}.'
            elif v>tot: W[k]=f'{v} lớn hơn cả tổng thời gian CPU của ba tiến trình ({tot}).'
            else: W[k]=f'{v} lệch {abs(v-ans)} so với kết quả đúng {ans}, không ứng với mốc nào trong lịch chạy.'
    elif 'Banker' in s:
        av=int(re.search(r'Available=(\d+)',s)[1]);g=lambda n:list(map(int,re.search(n+r'\(P1,P2,P3\)=\[(.*?)\]',s)[1].split(',')))
        al,nd=g('Allocation'),g('Need');w=av;fin=[];st=[]
        while True:
            c=[i for i in range(3) if i not in fin and nd[i]<=w]
            if not c:break
            i=c[0];st.append(f'P{i+1} (cần {nd[i]} ≤ {w}, xong còn {w+al[i]})');w+=al[i];fin.append(i)
        safe=len(fin)==3;ref='os-lec-ch03:201-215;os-lec-ch03:236-250'
        if safe: why=f'Có dãy an toàn: '+' → '.join(st)+'.'
        else: why=(' → '.join(st)+'; sau đó ' if st else '')+('còn' if st else 'Còn')+f' {w} nhưng '+', '.join(f'P{i+1} cần {nd[i]}' for i in range(3) if i not in fin)+', không ai chạy tiếp được nên không có dãy an toàn.'
        for k,v in O:
            if v==('An toàn' if safe else 'Không an toàn'): good.add(k)
            elif v=='An toàn': W[k]='Không tìm được thứ tự nào cho cả ba tiến trình hoàn thành.'
            elif v=='Không an toàn': W[k]='Đã chỉ ra được một dãy an toàn cho cả ba tiến trình.'
            elif v.startswith('Deadlock'): W[k]='Trạng thái an toàn thì không có bế tắc.' if safe else 'Không an toàn chỉ là có nguy cơ; tiến trình có thể không xin tới mức tối đa nên chưa chắc bế tắc.'
            else: W[k]='Available, Allocation và Need đã đủ để chạy thuật toán kiểm tra an toàn.'
    else:
        N,c=map(int,re.search(r'N=(\d+) ô và đang chứa (\d+)',s).groups());e='empty' in s;ans=N-c if e else c;ref='os-lec-ch03:75-97'
        why=f'empty đếm số ô trống: {N} - {c} = {ans}.' if e else f'full đếm số sản phẩm đang có trong bộ đệm: {c}.'
        for k,v in O:
            v=int(v)
            if v==ans: good.add(k)
            elif v==(c if e else N-c): W[k]=f'{v} là giá trị của '+('full (số sản phẩm).' if e else 'empty (số ô trống).')
            elif v==N: W[k]=f'{v} là tổng số ô của bộ đệm.'
            elif v==N+c: W[k]=f'{v} là {N} + {c}, vượt quá số ô của bộ đệm.'
            elif v>N: W[k]=f'{v} vượt quá số ô của bộ đệm ({N}).'
            else: W[k]=f'{v} không khớp: bộ đệm có {c} sản phẩm và {N-c} ô trống.'
    if good!=key: bad.append((x['id'],key,good))
    out.append(f"@q {x['id']}\n"+(f"ans={','.join(sorted(good))}\n" if good!=key else '')+f"ref={ref}\nwhy={why}\n"+''.join(f'{k}={v}\n' for k,v in W.items()))
open('explanations/os-326-calc.txt','w',encoding='utf8').write(''.join(out));print(len(out),'khác khóa:',bad)
