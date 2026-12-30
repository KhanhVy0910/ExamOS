"""python lp.py <môn> <doc> <ký tự> <trang>...: in rút gọn trang bài giảng"""
import re,sys
t=open(f'../{sys.argv[1]}/sources/{sys.argv[2]}.md',encoding='utf8').read()
P=re.split(r'^## (?:Trang|Slide) (\d+)',t,flags=re.M);D={int(P[i]):P[i+1] for i in range(1,len(P),2)}
for r in sys.argv[4:]:
    a,_,b=r.partition('-')
    for n in range(int(a),int(b or a)+1): print(f'[{n}]',re.sub(r'\s+',' ',re.sub(r'<a id.*?</a>|!\[.*?\)','',D.get(n,'')))[:int(sys.argv[3])])
