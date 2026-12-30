"""Đối chiếu ce-bank-md với các câu CE đã nhập: mỗi câu đã nhập có xuất hiện trong md không; mỗi khối câu trong md khớp câu nào."""
import json,glob,re,difflib
n=lambda s:re.sub(r'\W+',' ',re.sub(r'\$[^$]*\$',' ',s or '').lower()).split()
t=open('communication-engineering/sources/ce-bank-md.md',encoding='utf8').read()
A,B=t.split('\n# Phần B',1)
Q=[q for f in glob.glob('communication-engineering/questions/*.json') for q in json.load(open(f,encoding='utf8'))['questions']]
bl=[b for b in re.split(r'\n(?=### |\*\*Câu|Câu \d+)',A) if len(b)>60]
S=[(set(n(q['stem']+' '+' '.join(o['text'] for o in q['options']))),q['id']) for q in Q]
low=[]
for b in bl:
    w=set(n(b));r=max((max(len(w&s)/max(1,len(s)),len(w&s)/max(1,len(w))) if len(s)>6 else 0,i) for s,i in S)
    if r[0]<.75: low.append((round(r[0],2),r[1],b[:230].replace('\n',' | ')))
print(len(bl),'khối phần A; khớp thấp:',len(low))
for x in low: print(x)
