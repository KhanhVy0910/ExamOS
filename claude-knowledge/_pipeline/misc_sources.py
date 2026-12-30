"""Lớp nguồn cho .txt/.md/.html/.zip/.jpg và dọn email cá nhân khỏi văn bản trích."""
import json,os,re,glob
from PIL import Image,ImageOps
H=os.path.dirname(os.path.abspath(__file__));OUT=os.path.dirname(H)
M=json.load(open(H+'/manifest.json',encoding='utf8'));n=0
for d in M:
    e=os.path.splitext(d['source'])[1].lower();i=d['id'];b=f"{OUT}/{d['subject']}";p=f'{b}/sources/{i}.md'
    if e in('.pdf','.doc','.docx'): continue
    h=f"# {os.path.basename(d['source'])}\n\n- doc_id: `{i}`\n- nguồn: `{d['source']}`\n- loại: {d['kind']}\n- origin: extracted (nguyên văn)\n\n";pg=[]
    if e in('.txt','.md'):
        t=open(d['local'],encoding='utf8',errors='replace').read();body='<a id="p1"></a>\n\n'+(t if e=='.md' else '```text\n'+t.replace('\r','').rstrip()+'\n```\n')
    elif e in('.jpg','.jpeg','.png'):
        os.makedirs(f'{b}/assets/{i}',exist_ok=True);im=ImageOps.exif_transpose(Image.open(d['local'])).convert('RGB');im.thumbnail((2000,2000));im.save(f'{b}/assets/{i}/p0001.webp',quality=82)
        body=f'## Trang 1\n<a id="p1"></a>\n\n![{i} trang 1](../assets/{i}/p0001.webp)\n'
    elif e=='.zip': body='Kho nén; từng tài liệu bên trong đã được tách thành các doc_id riêng (xem `manifest.json`).\n'
    elif i=='cn-link-quiz':
        t=open(d['local'],encoding='utf8').read();body='Tệp dấu trang (bookmark), không chứa nội dung học. Liên kết:\n\n'+'\n'.join(f'- [{b_}]({a})' for a,b_ in re.findall(r'<A HREF="([^"]+)"[^>]*>(.*?)</A>',t,re.I|re.S))+'\n'
    else: body=f'Toàn bộ câu hỏi đã được nhập vào `questions/{i}.json`.\n'
    open(p,'w',encoding='utf8').write(h+body);n+=1
c=0
for f in glob.glob(OUT+'/*/sources/*.md'):
    s=open(f,encoding='utf8').read()
    t=re.sub(r'^Downloaded by .*$\n?','',s,flags=re.M);t=re.sub(r'^.*lOMoARcPSD.*$\n?','',t,flags=re.M);t=re.sub(r'[\w.]+@sis\.hust\.edu\.vn','[email đã ẩn]',t);t=re.sub(r'[\w.]+@gmail\.com','[email đã ẩn]',t)
    if t!=s: open(f,'w',encoding='utf8').write(t);c+=1
print(n,'tệp nguồn phụ;',c,'tệp được ẩn email')
