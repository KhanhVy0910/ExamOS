# rd.py môn doc a-b [min]: đọc gọn bài giảng để soạn lý thuyết (nối dòng, bỏ mẩu công thức vỡ)
import re,sys
s,d,r=sys.argv[1:4];mn=int(sys.argv[4]) if len(sys.argv)>4 else 0;a,b=map(int,r.split('-'))
t=open(f'E:/ExamOS/claude-knowledge/{s}/sources/{d}.md',encoding='utf8').read();seen={}
for x in re.split(r'(?m)^(?=## Trang \d+)',t)[1:]:
    n=int(re.match(r'## Trang (\d+)',x)[1])
    if not a<=n<=b: continue
    L=[]
    for l in x.split('\n')[1:]:
        l=l.strip()
        if not l or l.startswith(('<a id','![')) or len(l)<mn or re.fullmatch(r'\d+( / \d+)?',l) or seen.get(l,0)>4 and len(l)<90: continue
        seen[l]=seen.get(l,0)+1;L.append(l)
    z=re.sub(r'\s+',' ',' '.join(L));z=re.sub(r'^CHƯƠNG \d+\. [A-ZĐÀ-Ỹ ,]+ (?=\S)','',z);cap=int(sys.argv[5]) if len(sys.argv)>5 else 9999;print(f'[{n}]',z[:cap])
