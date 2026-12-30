"""Bỏ slide dựng dần: chỉ in trang mà nội dung không nằm trong trang kế."""
import sys,re
L=[l.rstrip('\n') for l in open(sys.argv[1],encoding='utf8')]
P=[re.match(r'\[([^\]]+)\] ?(.*)',l) for l in L];P=[(m[1],m[2]) for m in P if m];last=''
for i,(p,t) in enumerate(P):
    w=set(t.split());n=set(P[i+1][1].split()) if i+1<len(P) else set()
    if len(t)<25 or (w and len(w&n)/len(w)>.9 and len(n)>=len(w)): continue
    h=t[:45];s=t
    if h[:25]==last[:25]: s='…'+t[25:]
    print(f'[{p}] {s}');last=h
