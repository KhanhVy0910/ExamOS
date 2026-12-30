import json,sys
from PIL import Image,ImageDraw
SC='C:/Users/trieu/AppData/Local/Temp/claude/9519414f725d5b3e/e5eace8c-2f46-4d2b-9d9e-8c57ebc5cd55/scratchpad/'
A={a['id']:a['path'] for a in json.load(open('../../knowledge-base/data/assets.json',encoding='utf8'))}
def sheet(out,ids,w=420,h=330,n=5):
    s=Image.new('RGB',(w*n,h*((len(ids)+n-1)//n)),'white');d=ImageDraw.Draw(s)
    for k,i in enumerate(ids):
        im=Image.open('../../knowledge-base/'+A['img-ktpm-'+i]).convert('RGB');r=min((w-8)/im.width,(h-18)/im.height,2);im=im.resize((int(im.width*r),int(im.height*r)));s.paste(im,(k%n*w,k//n*h+14));d.text((k%n*w,k//n*h),i,fill='red')
    s.save(SC+out)

a=sys.argv[1:]; kw={}
while a and '=' in a[0]: k,v=a.pop(0).split('='); kw[k]=int(v)
sheet(a[0],a[1:],**kw)
