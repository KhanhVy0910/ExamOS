import json,sys,re
T=json.load(open('ktpm/textbook.json',encoding='utf8'))
if sys.argv[1]=='-g':
    for r in sys.argv[2:]:
        print('##',r)
        for i,t in enumerate(T,1):
            if i>10:
                for m in list(re.finditer(r,t,re.I))[:1]: print(i,'…'+t[max(0,m.start()-60):m.end()+110])
else:
    for a in sys.argv[1:]:
        p,*n=a.split(':');print(f'[{p}]',T[int(p)-1][44:int(n[0]) if n else 1500])
