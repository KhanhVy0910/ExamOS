"""Che MSSV viết tay trong bài giải GK 20211 (toạ độ tương đối). Chạy lại được."""
import os
from PIL import Image,ImageDraw
A=os.path.dirname(os.path.abspath(__file__))+'/../computer-networks/assets/cn-exam-gk20211-giai'
for p,b in {2:(.18,.56,.5,.615),3:(.12,.115,.52,.165),4:(.05,.12,.5,.165)}.items():
    f=f'{A}/p{p:04d}.webp';i=Image.open(f).convert('RGB');ImageDraw.Draw(i).rectangle([b[0]*i.width,b[1]*i.height,b[2]*i.width,b[3]*i.height],fill=(190,190,190));i.save(f,quality=85)
