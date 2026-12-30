"""Nhập đề cuối kỳ + tài liệu ôn tập An toàn thông tin (thư mục past-exams/cuối kì).
Đọc is_final/{1,2,3}.txt (đề chép tay từ ảnh trang) -> manifest, sources/, assets/, questions/, explanations/is-4.txt.
Chạy lại được nhiều lần. Trước khi ghi, tự tính lại mọi câu có số và dừng nếu lệch."""
import re,json,os,glob,hashlib,sys,unicodedata,io,zipfile
import pymupdf
from PIL import Image,ImageDraw
from concurrent.futures import ProcessPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)).replace('\\','/');PL=os.path.dirname(H);O=os.path.dirname(PL)+'/information-security'
IN='E:/ExamOS/input-materials/';D='information-security/past-exams/cuối kì/'
DOC={'is-exam-ck20211':('An toàn thông tin - cuối kì 20211.pdf','exam',['quiz_ATTT.pdf']),'is-exam-ck20212':('An toàn thông tin - cuối kì 20212.pdf','exam',[]),
'is-exam-ck20221':('An toàn thông tin - cuối kì 20221.pdf','exam',[]),'is-exam-ck20222':('An toàn thông tin - cuối kì 20222.pdf','exam',['exam_20222_cki.pdf']),
'is-exam-ck20241':('An toàn thông tin - cuối kì 20241.pdf','exam',[]),'is-exam-thu20211':('An toàn thông tin - thi thử kì 20211.pdf','exam',[]),
'is-bank-duc':('An toàn thông tin - ôn tập thầy Đức.pdf','question-bank',[]),'is-exam-gk20211':('De-thi_ATTT_2021.pdf','exam',[]),'is-note-ontap':('attt_gki_ontap_TS.docx','notes',[])}
# mép phải (px, theo bề rộng 900) của cột có MSSV/email trên ảnh chụp màn hình thi 20241
MASK=dict(zip(range(1,36),[208,142,155,225,130,147,135,160,140,146,158,145,145,145,158,152,196,152,155,150,155,145,145,150,138,150,140,135,152,138,210,130,140,145,100]))
G=[None,(5,1),(6,3),(10,6),(3,1),(9,16),(16,13),(0,6),(13,7),(7,6),(7,11),(13,10),(0,11),(16,4),(9,1),(3,16),(10,11),(6,14),(5,16)]
row=lambda a,b:'| k | '+' | '.join(map(str,range(a,b)))+' |\n|'+'---|'*(b-a+1)+'\n| k·G | '+' | '.join('O' if k==19 else f'({G[k][0]},{G[k][1]})' for k in range(a,b))+' |'
BKP='ABCDEFGHIJKLMNOPQRSTUVWXYZ';BKE='PKXCYWRSEJUDGOZATNMVFHLIBQ'
bk=lambda a,b:'| m | '+' | '.join(BKP[a:b])+' |\n|'+'---|'*(b-a+1)+'\n| $E_K(m)$ | '+' | '.join(BKE[a:b])+' |'
EC='Xét đường cong Elliptic $E: y^2 = x^3 + 2x + 2 \\bmod 17$. Để tiện cho việc tính toán, các điểm là bội của phần tử sinh (5,1) được liệt kê trong Bảng dưới đây.\n'+row(1,11)+'\n'+row(11,20)
PQ='Chú ý: Hãy viết đáp án dưới dạng (p,q), không có dấu cách ở giữa.'
MAC={'EC':EC,'PQ':PQ,'ALICE':'Alice và Bob sẽ thiết lập khoá chia sẻ dùng giao thức Diffie-Hellman trên đường cong $E$. Cụ thể, Alice sẽ thực hiện:\n- Chọn giá trị $a$ và tính điểm','BOB':'- Nhận được điểm $bP = (16,13)$ từ Bob.\nHãy tính khoá chia sẻ $abP$ giữa Alice và Bob.\n'+PQ,
'BK':'Xét hệ mã khối BkExam chuyên dùng cho việc thi học kỳ. BkExam sử dụng các chữ cái để mã hoá. Hàm mã hoá BkExam với khoá cụ thể $K$ được cho bởi bảng sau (A ứng với 0, …, Z ứng với 25):\n'+bk(0,13)+'\n'+bk(13,26),
'XOR':'Do phép toán $\\oplus$ không định nghĩa trên tập $\\{A,\\ldots,Z\\}$, ta thay thế nó với phép cộng theo modun 26 (ví dụ, $C \\oplus D = F$ và $Y \\oplus C = A$).',
'PROT':'''PRT_AU (thầy Lâm): 1) A→S: ID_A; 2) S→A: Password Request; 3) A→S: H(PW_A) || T
PROT_00 (An): 1) A→S: ID_A; 2) S→A: R; 3) A→S: H(PW_A || R)
PROT_10 (Bình): 1) A→S: ID_A; 2) S→A: R; 3) A→S: H(PW_A || R); 4) S→A: {ks} p_A
PROT_01 (Chi): A→S: ID_A || H(PW_A || T) || T
PROT_11 (Dũng): 1) A→S: ID_A; 2) S→A: R; 3) A→S: {R+1} p_A; 4) S→A: {ks} p_A, trong đó p_A = H(PW_A)
Ký hiệu: ID_A là danh tính của A; R là một số ngẫu nhiên; T là nhãn thời gian tại thời điểm hiện thời; PW_A là chuỗi ký tự mật khẩu của A; p_A là giá trị băm của mật khẩu của A, H là hàm băm xác định công bố trước.'''}
def ex(s):
    s=re.sub(r'\{SIG:(\d+)\}',r'Cho sơ đồ chữ ký RSA (không kết hợp với hàm băm) với khoá công khai $(n = 9797, e = \1)$, những chữ ký nào dưới đây là hợp lệ?',s)
    s=re.sub(r'\{EG:(\d+):(\d+)\}',r'Ta xem xét sơ đồ chữ ký ElGamal. Bạn có khoá bí mật của Bob $sk = d = (67)$ và khoá công khai tương ứng $pk = (p, g, g^d) = (97, 23, 15)$. Hãy tính chữ ký Elgamal $(r, s)$ cho thông điệp $m = \1$ và khoá tạm thời $k_E = \2$.\nChú ý: Hãy viết chữ ký dưới dạng (r,s) không có dấu cách ở giữa.',s)
    s=re.sub(r'\{OTP:(\w+)\}',r'Giả sử bạn biết mã hóa của thông điệp "gui duc 100d" dùng one time pad encryption là 6c73d5240a948c86981bc294 (bản rõ ở dạng mã ASCII 8-bit và bản mã được viết ở dạng hexa). Bản mã của thông điệp "gui duc \1" với cùng khóa OTP là gì?\nChú ý: bạn chỉ điền mã ASCII 8-bit của bản mã ở dạng hexa.',s)
    s=re.sub(r'\{(EC|PQ|ALICE|BOB|BK|XOR|PROT)\}',lambda m:MAC[m[1]],s)
    return s
def pgs(p):
    o=[]
    for x in p.split(','): a,_,b=x.partition('-');o+=range(int(a),int(b or a)+1)
    return o
def parse():
    R=[];doc=None;q=None;bad=[]
    for f in '123':
        for n,l in enumerate(open(f'{H}/{f}.txt',encoding='utf8').read().split('\n'),1):
            if l.startswith('@doc '): doc=l[5:].strip();q=None;continue
            if l.startswith('@dup '):
                a=l[5:].split('|');R.append(dict(k='dup',doc=doc,no=a[0],pages=pgs(a[1]),id=a[2],src=a[3]));q=None;continue
            if l.startswith('@q '):
                a=l[3:].split('|');assert len(a)==6,(f,n,l);q=dict(k='q',doc=doc,no=a[0],pages=pgs(a[1]),chapter=int(a[2]),type=a[3],topic=a[4],asrc=a[5],stem=[],opt=[],F={},X={});R.append(q);cur='stem';continue
            if q is None:
                if l.strip(): bad.append((f,n,l[:50]))
                continue
            m=re.match(r'([A-H])\) (.*)',l)
            if m and cur in('stem','opt'): q['opt'].append((m[1],m[2]));cur='opt';continue
            m=re.match(r'(ans|src|key|ref|why|exp|note|any|img)=(.*)',l)
            if m: q['F'][m[1]]=m[2];cur=m[1];continue
            m=re.match(r'([A-H])=(.*)',l)
            if m and q['opt'] and cur in('ans','key','ref','why','img','any','X'): q['X'][m[1]]=m[2];cur='X';continue
            if cur=='stem': q['stem'].append(l)
            elif cur=='ans': q['F']['ans']+='\n'+l
            elif l.strip(): bad.append((f,n,l[:50]))
    for q in R:
        if q['k']=='q': q['stem']=ex('\n'.join(q['stem'])).strip()
    assert not bad,bad
    return R
def verify(R):
    """Tính lại độc lập mọi câu có số; trả về số câu đã kiểm."""
    c=0;E=[]
    enc=dict(zip(BKP,BKE));dec=dict(zip(BKE,BKP));ch=lambda n:BKP[n%26];o=BKP.index
    for q in R:
        if q['k']=='dup': continue
        s=q['stem'];a=q['F'].get('ans','');w=None;I=q['doc']+':'+q['no']
        g=lambda p:(re.search(p,s) or [None]*9)
        if 'giải mã bản mã $y' in s:
            p,qq,e,y=[int(re.search(r'\b'+v+r' = (\d+)',s)[1]) for v in 'pqey'];w=str(pow(y,pow(e,-1,(p-1)*(qq-1)),p*qq));t=pow(int(w),e,p*qq)==y;assert t
        elif 'DH}_3' in s:
            x,y=map(int,re.search(r'DH\}_3\((\d+), (\d+)\)',s).groups());L=lambda v:next(k for k in range(18) if pow(3,k,19)==v);w=str(pow(3,L(x)*L(y),19))
        elif 'tính logarit rời rạc' in s:
            v,b,p=map(int,re.search(r'của (\d+) với cơ sở (\d+) trong \$\\mathbb\{Z\}_\{(\d+)\}',s).groups());w=str(next(k for k in range(1,p) if pow(b,k,p)==v))
        elif 'chữ ký Elgamal' in s:
            m,k=[int(re.search(v+r' = (\d+)',s)[1]) for v in('m','k_E')];p,gg,d=(29,2,12) if '(29, 2, 7)' in s else (97,23,67);assert pow(gg,d,p)==(7 if p==29 else 15);r=pow(gg,k,p);w=f'({r},{(m-d*r)*pow(k,-1,p-1)%(p-1)})'
        elif 'one time pad' in s and a:
            m1,c1=re.search(r'"([^"]+)" dùng one time pad encryption là (\w+)',s).groups();m2=re.search(r'Bản mã của thông điệp "([^"]+)"',s)[1];w=bytes(x^y^z for x,y,z in zip(bytes.fromhex(c1),m1.encode(),m2.encode())).hex()
        elif re.search(r'(\d+)\^\{-1\} \\bmod (\d+)',s) and q['type']=='short':
            x,y=map(int,re.search(r'(\d+)\^\{-1\} \\bmod (\d+)',s).groups());w=str(pow(x,-1,y))
        elif re.search(r'(\d+)\^\{(\d+)\} \\bmod (\d+)',s):
            w=str(pow(*map(int,re.search(r'(\d+)\^\{(\d+)\} \\bmod (\d+)',s).groups())))
        elif 'BkExam' in s:
            t=re.search(r'(?:thông điệp|bản mã) "(\w+)"',s)[1]
            if 'ECB' in s: w=''.join((dec if 'Bản rõ' in s else enc)[x] for x in t)
            elif 'Bản rõ' in s: w=''.join(ch(o(dec[t[i]])-o(t[i-1])) for i in range(1,len(t)))
            else:
                w=re.search(r'IV = (\w)',s)[1]
                for x in t: w+=enc[ch(o(x)+o(w[-1]))]
        elif 'phần tử sinh (5,1)' in s:
            inv={v:k for k,v in enumerate(G) if v};pt=lambda t:tuple(map(int,t.strip('()').split(',')))
            if 'P_1' in s: k=11+17
            elif '\\cdot P$' in s: k=int(re.search(r'Q = (\d+)',s)[1])*11
            else:
                A=pt(re.search(r'aP = (\([\d,]+\))',s)[1])
                if A not in inv: A=(16,13);assert I.endswith('ck20211:16')
                k=inv[A]*pow(11,-1,19)*6
            w='(%d,%d)'%G[k%19]
        elif 'n = 9797' in s:
            e=int(re.search(r'e = (\d+)',s)[1]);V=[]
            for k,t in q['opt']:
                m,z=map(int,re.findall(r'= (\d+)',t));r=pow(z,e,9797)
                if r==m: V.append(k)
                else:
                    x=q['X'].get(k,'')
                    if f'= {r} ≠ {m}' not in x: E.append((I,k,r,x))
            w=','.join(V)
        if w is None: continue
        c+=1
        if w!=a: E.append((I,'tính',w,'ghi',a))
    assert not E,E
    # bảng bội của G
    for k in range(1,18):
        (x,y),(u,v)=G[1],G[k];l=((3*x*x+2)*pow(2*y,-1,17) if k==1 else (v-y)*pow(u-x,-1,17))%17;r=(l*l-x-u)%17;assert (r,(l*(x-r)-y)%17)==G[k+1]
    return c
def img(a):
    f,doc,i=a;pymupdf.TOOLS.mupdf_display_errors(False);p=pymupdf.open(f)[i-1];z=1200/p.rect.width;x=p.get_pixmap(matrix=pymupdf.Matrix(z,z));m=Image.frombytes('RGB',(x.width,x.height),x.samples)
    if doc=='is-exam-ck20241' and i in MASK: ImageDraw.Draw(m).rectangle([0,0,(MASK[i]-7)*m.width/900,m.height],fill=(190,190,190))
    os.makedirs(f'{O}/assets/{doc}',exist_ok=True);m.save(f'{O}/assets/{doc}/p{i:04d}.webp',quality=80);return doc,i
AS={'graded':'hệ thống chấm','key':'đáp án của giảng viên','solution':'đáp án của giảng viên','student':'bài làm trong tài liệu','derived':None,'none':None}
def main():
    R=parse();n=verify(R);print('mục',len(R),'| câu mới',sum(q['k']=='q' for q in R),'| tham chiếu trùng',sum(q['k']=='dup' for q in R),'| tính lại khớp',n)
    if '--check' in sys.argv: return
    OLD={}
    for f in glob.glob(O+'/questions/*.json'):
        d=json.load(open(f,encoding='utf8'))
        for q in (d if isinstance(d,list) else d['questions']): OLD[q['id']]=q
    disk={unicodedata.normalize('NFC',x):x for x in os.listdir(IN+D)};M=json.load(open(PL+'/manifest.json',encoding='utf8'));M=[m for m in M if m['id'] not in DOC]
    for d,(f,k,dup) in DOC.items():
        F=lambda x:D+disk[unicodedata.normalize('NFC',x)];md=lambda x:hashlib.md5(open(IN+F(x),'rb').read()).hexdigest()
        e=dict(id=d,subject='information-security',kind=k,source=F(f),md5=md(f),local=IN+F(f))
        if dup: e['duplicates']=[F(x) for x in dup]
        M.append(e)
    json.dump(M,open(PL+'/manifest.json','w',encoding='utf8'),ensure_ascii=False,indent=1);I={m['id']:m for m in M};jobs=[];N={}
    for d in DOC:
        if d!='is-note-ontap': N[d]=len(pymupdf.open(I[d]['local']));jobs+=[(I[d]['local'],d,i) for i in range(1,N[d]+1)]
    N['is-note-ontap']=1
    if '--noimg' not in sys.argv:
        with ProcessPoolExecutor(6) as E: list(E.map(img,jobs,chunksize=4))
        z=zipfile.ZipFile(I['is-note-ontap']['local']);os.makedirs(O+'/assets/is-note-ontap',exist_ok=True)
        for x in z.namelist():
            m=re.match(r'word/media/image(\d+)\.\w+$',x)
            if m:
                i=Image.open(io.BytesIO(z.read(x))).convert('RGB')
                if i.width>1200: i=i.resize((1200,i.height*1200//i.width))
                i.save(f'{O}/assets/is-note-ontap/image{int(m[1]):02d}.webp',quality=80)
    X=['# Đề cuối kỳ và tài liệu ôn tập An toàn thông tin. Sinh bởi is_final/build.py, sửa ở is_final/*.txt'];NEW={}
    for q in R:
        if q['k']=='q': NEW[q['doc']+':'+q['no']]=q
    for d,(f,k,dup) in DOC.items():
        L=[q for q in R if q['doc']==d];Q=[];SH=[]
        for q in L:
            if q['k']=='dup':
                assert q['id'] in OLD or q['id'] in NEW,q['id'];SH.append(dict(id=q['id'],pages=q['pages'],no=q['no']));continue
            F=q['F'];i=d+':'+q['no'];y=dict(id=i,subject='information-security',chapter=q['chapter'],topic=q['topic'],type=q['type'],stem=q['stem'],options=[dict(key=a,text=b) for a,b in q['opt']])
            if q['opt']:
                y['answer']=(F.get('key') or F['ans']).split(',');X+=['',f'@q {i}']+([f"ans={F['ans']}"] if 'key' in F else [])+[f"ref={F['ref']}",f"why={F['why']}"]+[f'{a}={b}' for a,b in q['X'].items()]
            else: y['answer']=F.get('ans') or None
            y['answer_source']=None if q['asrc']=='none' else q['asrc'];y['origin']='transcribed';y['occurrences']=[dict(doc=d,pages=q['pages'],no=q['no'])]
            if F.get('exp'): y['explanation']=F['exp']
            if F.get('note'): y['note']=F['note']
            if F.get('any'): y['accept_any']=True
            if F.get('img'): y['images']=[F['img']]
            Q.append(y)
        json.dump(dict(doc=d,source=I[d]['source'],questions=Q,shared_question_refs=SH),open(f'{O}/questions/{d}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
        T=[f'# {f}','',f'- doc_id: `{d}`',f"- nguồn: `{I[d]['source']}`"]+([f"- tệp trùng nội dung: `{D}{x}`" for x in dup])+[f'- loại: {k}',f'- số trang: {N[d]}','- origin: transcribed (chép từ ảnh trang; ảnh trang đi kèm là bản đối chiếu)','']
        if d=='is-exam-ck20241': T+=['Cột trái của ảnh chụp chứa thông tin cá nhân nên đã được che.','']
        P=[]
        for p in range(1,N[d]+1):
            B=[]
            for q in L:
                if p not in q['pages']: continue
                if p!=q['pages'][0]: B+=[f"**Câu {q['no']}** (tiếp, xem trang {q['pages'][0]})",''];continue
                if q['k']=='dup':
                    o=OLD.get(q['id']);z=(o['stem'],[(v['key'],v['text']) for v in o['options']]) if o else (NEW[q['id']]['stem'],NEW[q['id']]['opt'])
                    B+=[f"**Câu {q['no']}** (cùng nội dung với `{q['id']}`)",'',z[0],'']+[f'- {a}. {b}' for a,b in z[1]]+(['',f"Đáp án ghi trong nguồn: {q['src']}"] if q['src'] else [])+[''];continue
                F=q['F'];s=F.get('src') or F.get('key') or F.get('ans') if q['asrc'] not in('derived','none') or F.get('src') else None
                B+=[f"**Câu {q['no']}**",'',q['stem'],'']+[f'- {a}. {b}' for a,b in q['opt']]+(['',f"Đáp án ghi trong nguồn ({AS[q['asrc']] or 'có thể sai, xem ghi chú của câu'}): {s}"] if s else [])+['']
            if d=='is-note-ontap':
                import docx
                dd=docx.Document(I[d]['local']);B=['Nguyên văn phần chữ của ghi chú (có thể có lỗi của người ghi):','']+[re.sub(r'\s+',' ',x.text).strip() for x in dd.paragraphs if x.text.strip()]+['','Bài tập trong ghi chú đã nhập vào kho câu hỏi:','']+B
                im=[f'![{d} ảnh {j}](../assets/{d}/image{j:02d}.webp)' for j in range(1,21)]
            else: im=[f'![{d} trang {p}](../assets/{d}/p{p:04d}.webp)']
            t='\n'.join(B).strip();T+=[f'## Trang {p}',f'<a id="p{p}"></a>','',t,'']+im+[''];P.append(dict(page=p,nimg=len(im),figure=True,span=[p,p],chars=len(t),tables=0,image=1))
        open(f'{O}/sources/{d}.md','w',encoding='utf8',newline='\n').write('\n'.join(T));json.dump(dict(doc=d,pages=P,n=N[d]),open(f'{O}/sources/{d}.pages.json','w',encoding='utf8'),ensure_ascii=False)
        print(d,'câu mới',len(Q),'trùng',len(SH),'trang',N[d],'trang không có câu',[p for p in range(1,N[d]+1) if not any(p in q['pages'] for q in L)])
    open(PL+'/explanations/is-4.txt','w',encoding='utf8',newline='\n').write('\n'.join(X)+'\n')
    # đáp án suy luận cũ nay có đáp án hệ thống chấm (đề cuối kỳ 20211)
    for i,no in(('is-exam-gk20192:06','09'),('is-exam-gk20222:07','39'),('is-exam-gk20222:06','35'),('is-exam-gk20222:12','27')):
        f=f"{O}/questions/{i.split(':')[0]}.json";d=json.load(open(f,encoding='utf8'));q=next(x for x in d['questions'] if x['id']==i);t=f'Đáp án khớp với hệ thống chấm của đề cuối kỳ 20211, câu {no}.'
        q['answer_source']='graded'
        if t not in(q.get('note') or ''): q['note']=((q.get('note') or '')+' '+t).strip()
        json.dump(d,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)
if __name__=='__main__': main()
