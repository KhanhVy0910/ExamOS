"""Che tên, chữ ký, MSSV, thẻ, ảnh người học trên ảnh trang theo toạ độ tương đối. Chạy lại được nhiều lần."""
import os,re,glob
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__));O=H+'/../operating-systems'
hai={1:[(.22,.186,.5,.208),(.55,.19,.9,.206)],3:[(.22,.137,.62,.163),(.32,.178,.8,.222),(.42,.298,.8,.34)],5:[(.1,.02,.24,.06)],16:[(.05,0,1,.105)],18:[(.74,.115,1,.185)]}
for p in range(19,39): hai.setdefault(p,[]).extend([(.83,.71,.985,.87),(.87,.1,.93,.145)])
B={('os-exam-gk-hai',p):b for p,b in hai.items()}
for p,b in hai.items():
    if p>=5: B[('os-exam-gk-hai-studocu',p-3)]=list(b)
for f in glob.glob(O+'/assets/os-exam-gk-hai-studocu/p*.webp'):
    p=int(f[-9:-5]);w,h=Image.open(f).size
    B.setdefault(('os-exam-gk-hai-studocu',p),[]).append((.3,.94,1,1) if p==1 else (.55,.965,1,1) if h>w else (.5,.87,1,1))
B[('os-exam-gk-huy',7)]=[(.02,.15,.18,.31)];B[('os-exam-gk-huy',8)]=[(.15,.13,.25,.23)];B[('os-exam-gk-huy',6)]=[(.01,.15,.13,.27)]
B[('os-exam-thu20232',1)]=[(.2,.225,.34,.275)]
for p in range(1,9): B[('os-quiz-hai',p)]=[(0,.725,1,.88),(0,.66,.17,.74)]
for (d,p),bs in B.items():
    f=f'{O}/assets/{d}/p{p:04d}.webp';i=Image.open(f).convert('RGB');g=ImageDraw.Draw(i)
    for a,b,c,e in bs:g.rectangle([a*i.width,b*i.height,c*i.width,e*i.height],fill=(190,190,190))
    i.save(f,quality=85)
f=O+'/sources/os-exam-gk-hai-studocu.md';t=open(f,encoding='utf8').read();n=re.sub(r'(?i)(Downloaded by|Gedownload door)[^\n]*','[dòng người tải đã ẩn]',t);n=re.sub(r'[\w.+-]+@[\w.-]+\.\w+','[đã ẩn]',n)
open(f,'w',encoding='utf8',newline='\n').write(n);print(len(B),'trang')
