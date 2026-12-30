"""Khôi phục số mũ mất dấu trong sources: lấy các đoạn chữ nằm cao (superscript) từ PDF gốc rồi chèn ^ hoặc ^(…) vào đúng chỗ của trang tương ứng."""
import re,glob,json,os,sys
from concurrent.futures import ProcessPoolExecutor
import pymupdf
H=os.path.dirname(os.path.abspath(__file__)).replace('\\','/');O=H+'/..'
SUP=re.compile(r'^[0-9A-Za-z+\-−*/()]{1,8}$')
def job(a):
    f,p,dry=a;pymupdf.TOOLS.mupdf_display_errors(False)
    t=open(f,encoding='utf8').read();D=pymupdf.open(p);P=re.split(r'(?m)^(?=## Trang \d+)',t);n=miss=0;ex=[]
    for i,x in enumerate(P):
        m=re.match(r'## Trang (\d+)',x)
        if not m or int(m[1])>len(D): continue
        L=[]
        for b in D[int(m[1])-1].get_text('dict',flags=pymupdf.TEXT_PRESERVE_WHITESPACE|pymupdf.TEXT_PRESERVE_LIGATURES)['blocks']:
            for l in b.get('lines',[]):
                S=[s for s in l['spans'] if s['text'].strip()]
                Z=S[:1]  # gộp các mảnh số mũ liền nhau (2^{n+1})
                for z in S[1:]:
                    if z['flags']&1 and Z[-1]['flags']&1 and abs(z['origin'][1]-Z[-1]['origin'][1])<.5 and abs(z['size']-Z[-1]['size'])<.5 and z['bbox'][0]-Z[-1]['bbox'][2]<2: Z[-1]=dict(Z[-1],text=Z[-1]['text'].strip()+z['text'].strip(),bbox=z['bbox'])
                    else: Z.append(z)
                S=Z
                for k in range(1,len(S)):
                    s=S[k];q=s['text'].strip();a0=S[k-1]
                    if not s['flags']&1 or not SUP.match(q) or q.lower() in('th','st','nd','rd'): continue
                    if s['size']>.85*a0['size'] or not re.search(r'[\w)\]]$',a0['text']): continue
                    if abs(l['dir'][0]-1)>.01 or not a0['origin'][1]-s['origin'][1]>.18*a0['size']: continue
                    if q=='1' or re.search(r'[^\W\d_]{3,}\)?$',a0['text']) and q.isdigit(): continue
                    pre=re.sub(r'^[^\w(]+','',''.join(z['text'] for z in S[:k])[-8:]);nx=''.join(z['text'] for z in S[k+1:])[:5]
                    L.append((pre,q,nx))
        pos=0
        for pre,q,nx in L:
            pat=r'[\s^()]*'.join(re.escape(c) for c in re.sub(r'\s','',pre))
            r=re.compile('('+pat+r')\s?('+re.escape(q)+r')(?=\s*'+r'\s*'.join(re.escape(c) for c in re.sub(r'\s','',nx))+')')
            m2=r.search(x,pos) or r.search(x)
            if not m2: miss+=1;continue
            w='^'+(q if len(q)==1 or q.isdigit() else f'({q})')
            x=x[:m2.end(1)]+w+x[m2.end(2):];pos=m2.end(1);n+=1
            if len(ex)<7: ex.append(x[max(0,pos-14):pos+12].replace('\n','⏎'))
        P[i]=x
    if n and not dry: open(f,'w',encoding='utf8',newline='\n').write(''.join(P))
    return os.path.basename(f)[:-3],n,miss,ex
if __name__=='__main__':
    M=json.load(open(H+'/manifest.json',encoding='utf8'));M=M if isinstance(M,list) else M.get('documents',M);M=list(M.values()) if isinstance(M,dict) else M;M={m['id']:m for m in M}
    K=H+'/_fix_sup.json';done=set(json.load(open(K))) if os.path.exists(K) else set()  # tệp đã xử lý
    J=[]
    for f in glob.glob(O+'/*/sources/*.md'):
        d=os.path.basename(f)[:-3]
        if d not in M or d in done or 'textbook' in d or d.startswith('ce-quiz'): continue
        s=M[d].get('local') or M[d]['source'];p=s if os.path.exists(s) else 'E:/ExamOS/input-materials/'+s
        if p.lower().endswith('.pdf') and os.path.exists(p): J.append((f,p,'--dry' in sys.argv))
    with ProcessPoolExecutor(6) as E:
        for r in E.map(job,J):
            if r[1] or r[2]: print(*r)
    if '--dry' not in sys.argv: json.dump(sorted(done|{os.path.basename(j[0])[:-3] for j in J}),open(K,'w'))
