"""Phân tích PDF quiz MOOC daotao.ai -> câu hỏi JSON. Phát hiện ô được chọn & dấu đúng/sai theo màu điểm ảnh."""
import sys,os,re,json,unicodedata
import pymupdf,numpy as np
H=os.path.dirname(os.path.abspath(__file__));Z=2.0
HEAD=re.compile(r'^(Câu hỏi #\w+|Multiple Choices?|Checkboxes|Text Input|Numerical Input|Dropdown|Question|Problem|Blank.*|Trắc nghiệm.*|Lựa chọn.*|Nhiều lựa chọn.*|Hộp kiểm.*)$',re.I)
SCORE=re.compile(r'điểm.*(tích lũy|hiển thị|tiến trình|kết quả)|point.*(graded|ungraded|results)|^\(?đạt .*điểm|^\d+(\.\d+)?/\d+ point')
SKIP=re.compile(r'^(https?://|\d+:\d\d \d+/\d+/\d+|\d+/\d+$|Đã lưu|Bạn đã dùng|You have used|Hiện đáp án|Show answer|Save|Lưu$)|\| MOOC daotao')
def col(px,x0,y0,x1,y1):
    a=px[max(0,int(y0*Z)):int(y1*Z),max(0,int(x0*Z)):int(x1*Z)].reshape(-1,3).astype(int)
    if not len(a): return 0,0,0,0
    r,g,b=a.T; blue=((b-r>70)&(b>100)).mean(); green=((g-r>50)&(g-b>30)&(g>70)).mean(); red=((r-g>90)&(r-b>70)).mean(); dark=(a.sum(1)<500).mean()
    return blue,green,red,dark
def lig(t):
    """Font của trang quiz mã hoá chữ ghép fi/ff thành ký tự điều khiển."""
    if t.startswith('Câu hỏi #'): return re.sub(r'[\x00-\x08]','ff',t)
    return re.sub(r'[\x00-\x08]','fi',re.sub(r'bu[\x00-\x08]','buff',t))
def spans(S):
    """Ghép span, đánh dấu chỉ số trên/dưới theo cỡ chữ và đường cơ sở."""
    if len(S)<2: return ''.join(s['text'] for s in S)
    b=max(S,key=lambda s:(round(s['size'],1),len(s['text'])));o=''
    for s in S:
        t=s['text'];d=b['origin'][1]-s['origin'][1]
        if t.strip() and s['size']<b['size']*.86 and abs(d)>.8: o+=('^{' if d>0 else '_{')+t.strip()+'}'
        else: o+=t
    return o
def lines(path):
    d=pymupdf.open(path);o=[]
    for pn,p in enumerate(d,1):
        x=p.get_pixmap(matrix=pymupdf.Matrix(Z,Z),alpha=False); px=np.frombuffer(x.samples,np.uint8).reshape(x.height,x.width,3)
        L=[]
        for b in p.get_text('dict',flags=pymupdf.TEXTFLAGS_DICT&~pymupdf.TEXT_PRESERVE_IMAGES)['blocks']+[dict(type=1,bbox=x['bbox']) for x in p.get_image_info()]:
            if b['type']==1:
                w,h=b['bbox'][2]-b['bbox'][0],b['bbox'][3]-b['bbox'][1]
                if w>60 and h>25 and b['bbox'][1]>45: L.append(dict(t='[IMG]',x=b['bbox'][0],y=b['bbox'][1],bb=b['bbox'],page=pn))
                continue
            for l in b['lines']:
                t=unicodedata.normalize('NFC',lig(spans(l['spans']))).replace('\u200b','').strip()
                t=re.sub(r'[\ue000-\uf8ff]','',t).strip()
                if t: L.append(dict(t=t,x=l['bbox'][0],y=l['bbox'][1],bb=l['bbox'],page=pn))
        L.sort(key=lambda l:((l['bb'][1]+l['bb'][3])/2,l['x']))
        M=[]
        for l in L:  # gộp mảnh cùng hàng
            c=(l['bb'][1]+l['bb'][3])/2
            if M and l['t']!='[IMG]' and M[-1]['t']!='[IMG]' and abs((M[-1]['bb'][1]+M[-1]['bb'][3])/2-c)<3 and l['x']>=M[-1]['bb'][2]-2:
                M[-1]['t']+=(' ' if l['x']-M[-1]['bb'][2]>1.5 else '')+l['t']; M[-1]['bb']=(M[-1]['bb'][0],min(M[-1]['bb'][1],l['bb'][1]),l['bb'][2],max(M[-1]['bb'][3],l['bb'][3]))
            else: M.append(l)
        for l in M:
            y0,y1=l['bb'][1],l['bb'][3]; l['m']=col(px,l['x']-19,y0-1,l['x']-3,y1+1)
        o+=M
    return o
if __name__=='__main__':
    for l in lines(sys.argv[1]): print(l['page'],round(l['x']),round(l['y']),' '.join(f'{v:.2f}' for v in l['m']),l['t'][:110])
