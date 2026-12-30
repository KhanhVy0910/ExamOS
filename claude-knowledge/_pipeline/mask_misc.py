"""Che dấu tên người chụp trên ảnh cn-photo-t01…t07 (cả ảnh cắt) và email giảng viên trong sources + ảnh trang. Mỗi ảnh chỉ che một lần (ghi _mask_misc.json)."""
import re,glob,json,os,sys
import pymupdf
from PIL import Image,ImageDraw
pymupdf.TOOLS.mupdf_display_errors(False)
H=os.path.dirname(os.path.abspath(__file__)).replace('\\','/');O=H+'/..';J=H+'/_mask_misc.json'
done=set(json.load(open(J))) if os.path.exists(J) else set()
G='(190,190,190)'
def paint(f,boxes,key):
    if key in done: return
    i=Image.open(f).convert('RGB');g=ImageDraw.Draw(i)
    for a,b,c,d in boxes: g.rectangle([a*i.width,b*i.height,c*i.width,d*i.height],fill=(150,155,152))
    i.save(f,quality=85);done.add(key)
A=O+'/computer-networks/assets/'
B={1:(.055,.79,.255,.835),2:(.065,.69,.265,.735),3:(.65,.908,.805,.946),4:(.35,.73,.57,.772),5:(.315,.84,.53,.882),6:(.285,.855,.5,.896),7:(.385,.316,.602,.357)}
for k,b in B.items(): paint(A+f'cn-photo-t0{k}/p0001.webp',[b],f'cn-photo-t0{k}:1')
for f,b in {'cn-photo-t01_b2a-1':(.03,.24,.26,.49),'cn-photo-t02_b2c-1':(.015,.31,.245,.44)}.items():
    done.discard(f);paint(A+f'questions/{f}.webp',[b],f)  # ảnh cắt có thể được cắt lại nên luôn che
M=json.load(open(H+'/manifest.json',encoding='utf8'));M=M if isinstance(M,list) else M.get('documents',M);M=list(M.values()) if isinstance(M,dict) else M;M={m['id']:m for m in M}
R=re.compile(r'[\w.+-]+@(?:[\w-]+\.)*(?:hust|it-hut)\.edu\.vn')
for f in glob.glob(O+'/*/sources/*.md'):
    t=open(f,encoding='utf8').read()
    if not R.search(t): continue
    d=os.path.basename(f)[:-3];sub=f.replace('\\','/').split('/sources')[0]
    src=M[d].get('local') or M[d]['source'];p=src if os.path.exists(src) else 'E:/ExamOS/input-materials/'+src
    D=pymupdf.open(p) if p.lower().endswith('.pdf') else None
    for x in re.split(r'(?m)^(?=## Trang \d+)',t):
        m=re.match(r'## Trang (\d+)',x)
        for e in set(R.findall(x)) if m else ():
            n=int(m[1]);a=f'{sub}/assets/{d}/p{n:04d}.webp'
            if D and os.path.exists(a):
                g=D[n-1];W,Hh=g.rect.width,g.rect.height;q=[(r.x0/W,r.y0/Hh,r.x1/W,r.y1/Hh) for r in g.search_for(e)]
                print(d,n,len(q));paint(a,q,f'{d}:{n}:{len(e)}{e[0]}') if q else None
            else: print(d,n,'không có ảnh trang')
    open(f,'w',encoding='utf8',newline='\n').write(R.sub('[email đã ẩn]',t))
json.dump(sorted(done),open(J,'w'))
