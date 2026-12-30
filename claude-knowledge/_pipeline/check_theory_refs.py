"""Rà gần đúng: mỗi mục lý thuyết có từ khoá nào xuất hiện ở trang được dẫn không. In mục đáng ngờ để xem lại bằng mắt."""
import re,os,sys,json,unicodedata
from kbload import SUB,O
def N(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('đ','d')) if not unicodedata.combining(c))
P={}
def page(s,d,p):
    if d not in P:
        T=re.split(r'(?m)^## Trang (\d+)(?:–(\d+))?',open(f'{O}/{s}/sources/{d}.md',encoding='utf8').read());P[d]={p:N(T[i+2]) for i in range(1,len(T),3) for p in range(int(T[i]),int(T[i+1] or T[i])+1)}
    return P[d].get(p,'')
STOP=set('la gi cua cac mot trong khi cho the nao va co khong duoc voi bao nhieu nhung hay neu tai theo tu den vi sao ve so hai ba thi ma do'.split())
for s,c in SUB.items():
    if sys.argv[1:] and c not in sys.argv[1:]: continue
    n=0
    if not os.path.exists(f'{O}/{s}/glossary.json'): continue
    for f,k in(('glossary','term'),('formulas','name'),('flashcards','front')):
        for x in json.load(open(f'{O}/{s}/{f}.json',encoding='utf8')):
            if x.get('origin')=='derived': continue
            t=''.join(page(s,r['doc'],p) for r in x['refs'] for p in range(r['pages'][0],r['pages'][-1]+1))
            w={z for z in re.findall(r'[a-z0-9]{2,}',N(x[k]+' '+(x.get('back') or x.get('definition') or ''))) if z not in STOP}
            h=sum(z in t for z in w)/max(1,len(w))
            if h<(.45 if f!='formulas' else .4): n+=1;print(x['id'],x[k][:60],[(r['doc'][-4:],r['pages']) for r in x['refs']],round(h,2),len(t))
    print(c,'đáng ngờ',n)
