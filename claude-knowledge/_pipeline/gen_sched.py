# -*- coding: utf-8 -*-
"""Sinh giải thích cho câu điều phối CPU / Banker có bảng số liệu bằng mô phỏng (os-bank-300)."""
import json,re,sys
from fractions import Fraction as F
def sim(ps,alg,q=0):
    # ps: [(tên,đến,cpu,ưu tiên)]; trả về đoạn chạy [(tên,bắt đầu,kết thúc)]
    n=len(ps);rem=[p[2] for p in ps];t=0;seg=[];done=0
    def run(i,d):
        nonlocal t,done
        if seg and seg[-1][0]==ps[i][0] and seg[-1][2]==t: seg[-1]=(ps[i][0],seg[-1][1],t+d)
        else: seg.append((ps[i][0],t,t+d))
        t+=d;rem[i]-=d
        if rem[i]==0: done+=1
    if alg=='RR':
        Q=[];seen=set()
        def adm():
            for i in sorted(range(n),key=lambda i:(ps[i][1],i)):
                if i not in seen and ps[i][1]<=t: seen.add(i);Q.append(i)
        adm()
        while done<n:
            if not Q: t=min(ps[i][1] for i in range(n) if i not in seen);adm();continue
            i=Q.pop(0);run(i,min(q,rem[i]));adm()
            if rem[i]:Q.append(i)
        return seg
    while done<n:
        R=[i for i in range(n) if rem[i] and ps[i][1]<=t]
        if not R: t=min(ps[i][1] for i in range(n) if rem[i]);continue
        key={'FCFS':lambda i:(ps[i][1],i),'SJF':lambda i:(ps[i][2],ps[i][1],i),'SRTF':lambda i:(rem[i],ps[i][1],i),'PR':lambda i:(ps[i][3],ps[i][1],i)}[alg]
        i=min(R,key=key);run(i,1 if alg=='SRTF' else rem[i])
    return seg
def vn(x):
    x=F(x);s=f'{float(x):.4f}'.rstrip('0').rstrip('.');return s.replace('.',',')
def stats(ps,seg):
    fin={p[0]:max(e for a,s,e in seg if a==p[0]) for p in ps}
    tat={p[0]:fin[p[0]]-p[1] for p in ps};wt={p[0]:tat[p[0]]-p[2] for p in ps};return fin,tat,wt
def gantt(seg): return ', '.join(f'{a} {s}-{e}' for a,s,e in seg)
REF={'FCFS':'os-lec-ch02:146','SJF':'os-lec-ch02:147','SRTF':'os-lec-ch02:147','RR':'os-lec-ch02:149','PR':'os-lec-ch02:148'}
NAME={'FCFS':'FCFS','SJF':'SJF','SRTF':'SRTF','RR':'Round Robin','PR':'ưu tiên'}
def main():
    D=json.load(open('../operating-systems/questions/os-bank-300.json',encoding='utf8'));L=D if isinstance(D,list) else D['questions']
    out=[];bad=[]
    for x in L:
        s=x['stem'];no=int(x['id'].split(':')[1])
        if no<225 or no>265 or not x.get('options'):continue
        O=[(o['key'],o['text'].strip()) for o in x['options']];key=set(x['answer']);W={};good=set()
        if 'một Processor' in s:
            rows=re.findall(r'\| (P\d+) \| (\d+) \| (\d+) (?:\| (\d+) )?\|',s)
            ps=[(a,int(b),int(c),int(d or 0)) for a,b,c,d in rows]
            tail=s[s.rindex('|'):]
            alg='RR' if 'Round Robin' in tail else 'SRTF' if 'SRTF' in tail else 'SJF' if 'SJF' in tail else 'PR' if 'ưu tiên' in tail else 'FCFS'
            m=re.search(r'q = (\d+)',tail);q=int(m[1]) if m else 0
            seg=sim(ps,alg,q);fin,tat,wt=stats(ps,seg);n=len(ps)
            if 'trung bình' in tail:
                S=sum(wt.values());avg=F(S,n)
                why=f"Thứ tự chạy: {gantt(seg)}. Chờ: "+', '.join(f'{a} = {w}' for a,w in wt.items())+f". Trung bình {S}/{n} = {vn(avg)}."
                alt={}
                alt[F(sum(tat.values()),n)]='thời gian hoàn thành trung bình, chưa trừ thời gian dùng CPU'
                alt.setdefault(F(sum(fin[p[0]]-p[2] for p in ps),n),'tính thời gian chờ từ mốc 0, quên trừ thời điểm đến')
                for al in('FCFS','SJF','SRTF'):
                    if al!=alg: alt.setdefault(F(sum(stats(ps,sim(ps,al))[2].values()),n),f'thời gian chờ trung bình của {NAME[al]}')
                for k,t in O:
                    v=F(t)
                    if v==avg:good.add(k);continue
                    if v in alt: W[k]=f'{vn(v)} là {alt[v]}.' if not alt[v].startswith('tính') else f'{vn(v)} là do {alt[v]}.'
                    else:
                        tot=v*n
                        W[k]=f'{vn(v)} ứng với tổng chờ {vn(tot)}, trong khi tổng đúng là {S}.' if tot.denominator==1 else f'{vn(v)} x {n} = {vn(tot)} không phải số nguyên nên không thể là trung bình của {n} thời gian chờ nguyên.'
            else:
                why=f"Thứ tự chạy: {gantt(seg)}. Thời gian hoàn thành = lúc kết thúc - thời điểm đến; thời gian chờ = thời gian hoàn thành - thời gian CPU. "
                R=[]
                for k,t in O:
                    m=re.match(r'(P\d+) kết thúc trước (P\d+)$',t)
                    if m:
                        a,b=m[1],m[2];ok=fin[a]<fin[b];d=f'{a} kết thúc lúc {fin[a]}, {b} kết thúc lúc {fin[b]}'
                    else:
                        m=re.match(r'Thời gian (chờ đợi|hoàn thành) của (P\d+) bằng (\d+)$',t);a=m[2];v=int(m[3]);p=[p for p in ps if p[0]==a][0]
                        if m[1]=='chờ đợi': ok=wt[a]==v;d=f'{a} chờ {fin[a]} - {p[1]} - {p[2]} = {wt[a]}'
                        else: ok=tat[a]==v;d=f'{a} hoàn thành trong {fin[a]} - {p[1]} = {tat[a]}'
                    if ok: good.add(k);R.append(f'{k}: {d}')
                    else: W[k]=f'{d}.'
                why+='; '.join(R)+'.'
            ref=REF[alg]+(';os-lec-ch02:143-144' if 'trung bình' not in tail else '')
        else:
            rows=re.findall(r'(P\d) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+)',s)
            av=tuple(map(int,re.search(r'Available = \((\d+), (\d+), (\d+)\)',s).groups()))
            Al={r[0]:tuple(map(int,r[1:4])) for r in rows};N={r[0]:tuple(int(r[i+4])-int(r[i+1]) for i in range(3)) for r in rows}
            f3=lambda v:'('+','.join(map(str,v))+')'
            need='Cần thêm: '+', '.join(f'{p} {f3(v)}' for p,v in N.items())+'.'
            le=lambda a,b:all(i<=j for i,j in zip(a,b));ref='os-lec-ch03:233-250'
            if 'dãy an toàn' in s:
                R=[]
                for k,t in O:
                    w=av;tr=[];ok=True
                    for p in t.split(', '):
                        if not le(N[p],w):
                            ok=False;W[k]=(f'Sau {", ".join(tr)} còn {f3(w)}' if tr else f'Ban đầu còn {f3(w)}')+f', không đủ cho {p} cần {f3(N[p])}.';break
                        w=tuple(i+j for i,j in zip(w,Al[p]));tr.append(p)
                        ok and R.append((k,p,w))
                    if ok: good.add(k)
                why=need+f' Còn lại ban đầu {f3(av)}. '+' '.join(f'{k}: tài nguyên còn lại tăng dần '+' → '.join(f'{f3(w)} (sau {p})' for kk,p,w in R if kk==k)+', mọi tiến trình đều chạy được.' for k,_ in O if k in good)
            else:
                for k,t in O:
                    if le(N[t],av): good.add(k)
                    else: W[k]=f'{t} cần thêm {f3(N[t])}, vượt quá phần còn lại {f3(av)}.'
                why=need+f' Còn lại {f3(av)}, '+(', '.join(t for k,t in O if k in good)+' có nhu cầu không vượt quá phần này.' if good else 'không tiến trình nào đủ.')
        if good!=key: bad.append((x['id'],sorted(key),sorted(good)))
        out.append(f"@q {x['id']}\n"+(f"ans={','.join(sorted(good))}\n" if good!=key else '')+f"ref={ref}\nwhy={why}\n"+''.join(f'{k}={v}\n' for k,v in W.items()))
    open('explanations/os-300-sched.txt','w',encoding='utf8').write(''.join(out))
    print(len(out),'câu; khác khóa:',bad)
if __name__=="__main__": main()
