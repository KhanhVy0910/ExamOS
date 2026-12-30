"""Che họ tên cá nhân trên ảnh trang (assets) dựa vào lớp chữ của PDF gốc. python mask_names.py doc 'chuỗi 1' 'chuỗi 2' …"""
import sys,json,os,pymupdf
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__));M={d['id']:d for d in json.load(open(H+'/manifest.json',encoding='utf8'))}
i=sys.argv[1];d=pymupdf.open(M[i]['local']);n=0
for p in d:
    f=f"{H}/../{M[i]['subject']}/assets/{i}/p{p.number+1:04d}.webp"
    if not os.path.exists(f): continue
    R=[r for s in sys.argv[2:] for r in p.search_for(s)]
    if not R: continue
    im=Image.open(f).convert('RGB');k=im.width/p.rect.width;D=ImageDraw.Draw(im)
    for r in R: D.rectangle([r.x0*k-3,r.y0*k-2,r.x1*k+3,r.y1*k+2],fill=(200,200,200));n+=1
    im.save(f,quality=85)
print(i,'đã che',n)
