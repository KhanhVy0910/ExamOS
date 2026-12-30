"""Lớp 1: trích xuất trung thực từng trang -> <môn>/sources/<doc>.md + pages.json, ảnh trang -> <môn>/assets/<doc>/pNNN.webp
Dùng: python extract.py <thư mục docx->pdf> [doc-id ...]"""
import sys,os,json,re,subprocess,shutil,unicodedata,tempfile,io,time
from concurrent.futures import ProcessPoolExecutor
import pymupdf,numpy as np
from PIL import Image
pymupdf.TOOLS.mupdf_display_errors(False)
pymupdf._get_layout=None  # tắt mô hình ONNX trong find_tables (rất chậm)
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(H); CONV=sys.argv[1]
PDFTOTEXT=shutil.which('pdftotext')
def norm(s): return unicodedata.normalize('NFC',s).replace('ƣ','ư').replace('Ƣ','Ư').replace('\xad','').replace('\uf0b7','•').replace('\uf0a7','▪').replace('\uf0d8','➢').replace('\uf0e0','→').replace('\uf0fc','✓')
def pdfpath(d):
    return d['local'] if d['local'].lower().endswith('.pdf') else f"{CONV}/{d['id']}.pdf"
def text_pages(a,f,l):
    n=l-f+1
    r=subprocess.run([PDFTOTEXT,'-f',str(f),'-l',str(l),'-raw','-enc','UTF-8','-eol','unix',a,'-'],capture_output=True).stdout.decode('utf8','replace')
    L=norm(r).split('\f'); L=(L+['']*n)[:n]
    return [reflow(x) for x in L]
def reflow(t):
    """Nối dòng bị ngắt giữa câu, chuẩn hoá gạch đầu dòng; giữ nguyên dòng code."""
    o=[]
    for l in t.split('\n'):
        l=l.rstrip()
        if re.fullmatch(r'Downloaded by .*|lOMoARcPSD.*',l.strip()): continue
        m=re.match(r'^\s*[•▪➢❑❖⮚◼○■●✓–]\s*(.*)',l)
        if m: o.append('- '+m[1]); continue
        if o and re.fullmatch(r'-\s*',o[-1]): o[-1]='- '+l.strip(); continue
        if o and len(o[-1])>38 and l and l[0].islower() and not re.match(r'^[a-e][.)]',l) and not re.search(r'[{};=]\s*$|[.:?!]$',o[-1]) and not re.search(r'[{};]\s*$|\(\);',l): o[-1]+=' '+l.strip(); continue
        o.append(l)
    return re.sub(r'\n{3,}','\n\n','\n'.join(o)).strip()
def small(pg):
    x=pg.get_pixmap(dpi=40,colorspace=pymupdf.csGRAY); return np.frombuffer(x.samples,np.uint8).reshape(x.height,x.stride)[:,:x.width].astype(int)
def chunk(a):
    did,path,kind,s,e,out=a; d=pymupdf.open(path); R=[]; slide=kind in('slides','exercise-slides'); scan='scan' in kind or kind=='photo-exam'
    ims=[small(d[i]) for i in range(s,min(e+1,len(d)))] if slide else None
    for i in range(s,e):
        pg=d[i]; r=dict(page=i+1)
        try: raw=pg.get_text('dict',flags=pymupdf.TEXTFLAGS_DICT&~pymupdf.TEXT_PRESERVE_IMAGES)['blocks']; raw+=[dict(type=1,bbox=x['bbox']) for x in pg.get_image_info()]
        except Exception: raw=[]
        r['nimg']=len(pg.get_images()); 
        if slide:
            k=i-s
            if i+1<len(d) and k+1<len(ims) and ims[k].shape==ims[k+1].shape:
                A,B=ims[k],ims[k+1]; bg=np.median(A); ch=np.abs(A-B)>40; ink=np.abs(A-bg)>40
                # số trang ở góc dưới thay đổi được bỏ qua
                h=int(A.shape[0]*.93); r['overlay_of_next']=bool((ch&ink)[:h].sum()<=max(2,ink[:h].sum()*.004) and ink[:h].sum()>0)
            sp=[(x['size'],l['bbox'][1],''.join(q['text'] for q in l['spans'])) for b in raw for l in b.get('lines',[]) for x in l['spans'][:1] if l['bbox'][1]<pg.rect.height*.4]
            sp=[x for x in sp if len(x[2].strip())>2]
            if sp:
                m=max(x[0] for x in sp); r['title']=norm(' '.join(x[2].strip() for x in sorted(sp,key=lambda q:q[1]) if x[0]>m-.6))[:160]
        nd=0
        if not slide and not scan:
            try: dr=pg.get_drawings(); nd=sum(len(x['items']) for x in dr)
            except Exception: nd=0
        big=any(b['type']==1 and (b['bbox'][2]-b['bbox'][0])*(b['bbox'][3]-b['bbox'][1])>.01*abs(pg.rect) for b in raw)
        math=kind in('lecture-notes','textbook') and re.search(r'[∫∑√∞≤≥∈⊕]|\\frac',pg.get_text() or '')
        r['figure']=bool(slide or scan or big or nd>25 or math)
        if not slide and not scan and 4<=nd<=300 and did!='os-textbook':
            try:
                T=[t.extract() for t in pg.find_tables().tables]
                r['tables']=[[[norm(c or '').replace('\n',' ').strip() for c in row] for row in t] for t in T if len(t)>1 and len(t[0])>1 and sum(bool(c) for row in t for c in row)>=.5*len(t)*len(t[0])]
            except Exception: pass
        R.append(r)
    # ảnh trang
    for k,r in enumerate(R):
        if not r['figure'] or r.get('overlay_of_next'): continue
        pg=d[r['page']-1]; W=1300 if scan else 1000
        x=pg.get_pixmap(matrix=pymupdf.Matrix(W/pg.rect.width,W/pg.rect.width),alpha=False)
        Image.frombytes('RGB',(x.width,x.height),x.samples).save(f"{out}/p{r['page']:04d}.webp",quality=68 if scan else 60,method=3); r['image']=1
    return R
def tablemd(t):
    f=lambda r:'| '+' | '.join(c.replace('|','\\|') for c in r)+' |'
    return '\n'.join([f(t[0]),'|'+'---|'*len(t[0])]+[f(r) for r in t[1:]])
if __name__=='__main__':
    M=json.load(open(H+'/manifest.json',encoding='utf8')); want=set(sys.argv[2:]); t0=time.time(); LIM=float(os.environ.get('LIMIT','1e9'))
    with ProcessPoolExecutor(int(os.environ.get('W','5'))) as ex:
        for d in sorted(M,key=lambda d:d['id'] in('ce-lec','os-textbook')):  # tài liệu nặng để cuối
            i=d['id']
            if want and i not in want and d['subject'] not in want: continue
            if not d['local'].lower().endswith(('.pdf','.doc','.docx')): continue
            b=f"{OUT}/{d['subject']}/sources/{i}"
            if os.path.exists(b+'.pages.json') and i not in want: continue
            if time.time()-t0>LIM: print('HẾT GIỜ, còn',i); break
            p=pdfpath(d); n=len(pymupdf.open(p)); out=f"{OUT}/{d['subject']}/assets/{i}"; os.makedirs(out,exist_ok=True); os.makedirs(os.path.dirname(b),exist_ok=True)
            step=12; t=tempfile.mkdtemp(); a=t+'/a.pdf'; shutil.copy(p,a)
            tf=[ex.submit(text_pages,a,s+1,min(n,s+step)) for s in range(0,n,step)]
            fs=[ex.submit(chunk,(i,p,d['kind'],s,min(n,s+step),out)) for s in range(0,n,step)]
            T=[x for f in tf for x in f.result()]; shutil.rmtree(t); pages=[r for f in fs for r in f.result()]
            o=[f"# {d['source'].split('/')[-1]}\n",f"- doc_id: `{i}`\n- nguồn: `{d['source']}`\n- loại: {d['kind']}\n- số trang: {n}\n- origin: extracted (tự động, nguyên văn)\n"]; start=None
            for r in pages:
                if start is None: start=r['page']
                if r.pop('overlay_of_next',False): r['merged_into_next']=True; continue
                rng=f"{start}–{r['page']}" if start!=r['page'] else str(start); r['span']=[start,r['page']]; start=None
                t=T[r['page']-1]; r['chars']=len(t)
                ti=r.get('title','')
                if ti:
                    k=re.sub(r'\s','',ti)
                    for a in range(6):
                        ls=[x for x in t.split('\n') if x.strip()]
                        c=next((x for x in (' '.join(ls[a:a+w]) for w in(1,2,3)) if re.sub(r'\s','',x)==k),None)
                        if c: ti=r['title']=c;break
                o.append(f"\n## Trang {rng}{' — '+ti if ti else ''}\n<a id=\"p{r['page']}\"></a>\n")
                if t: o.append(t+'\n')
                for tb in r.get('tables',[]): o.append('\n**Bảng (nhận dạng tự động):**\n\n'+tablemd(tb)+'\n')
                r['tables']=len(r.get('tables',[]))
                if r.get('image'): o.append(f"\n![{i} trang {r['page']}](../assets/{i}/p{r['page']:04d}.webp)\n")
            open(b+'.md','w',encoding='utf8').write('\n'.join(o)); json.dump(dict(doc=i,pages=pages,n=n),open(b+'.pages.json','w',encoding='utf8'),ensure_ascii=False)
            print(i,n,'trang; giữ',sum('span' in r for r in pages),'; ảnh',sum('image' in r for r in pages),round(time.time()-t0),'s',flush=True)
