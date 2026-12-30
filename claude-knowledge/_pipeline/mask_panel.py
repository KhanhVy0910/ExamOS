"""Che bảng thông tin người học (MSSV, email, ảnh chân dung) trên ảnh trang quiz MOOC; xoá MSSV/email khỏi sources."""
import json,re,os,pymupdf
from PIL import Image,ImageDraw
M={d['id']:d for d in json.load(open('manifest.json',encoding='utf8'))}
R=re.compile(r'[\w.+-]+@(?:sis\.)?hust\.edu\.vn|(?<!\d)20[12]\d{5,6}(?!\d)')
for i in ['cn-quiz-12','is-quiz-01']:
    S=M[i]['subject'];d=pymupdf.open(M[i]['local']);n=0
    for p in d:
        W=[w for w in p.get_text('words') if R.search(w[4])]
        if not W: continue
        f=f"../{S}/assets/{i}/p{p.number+1:04d}.webp";im=Image.open(f).convert('RGB');k=im.width/p.rect.width
        x0=min(w[0] for w in W);x1=max(w[2] for w in W);y0=min(w[1] for w in W);y1=max(w[3] for w in W)
        ImageDraw.Draw(im).rectangle([x0*k-12,y0*k-4,x1*k+12,(y1+145)*k],fill=(200,200,200));im.save(f,quality=85);n+=1
    f=f"../{S}/sources/{i}.md";t=open(f,encoding='utf8').read();t2=R.sub('[đã ẩn]',t);open(f,'w',encoding='utf8',newline='\n').write(t2)
    print(i,n,len(R.findall(t)))
