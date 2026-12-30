"""Bước dọn chữ sau extract.py: đổi ký tự phông Symbol/Wingdings sang Unicode, chép lại công thức bị mất chữ (đã đối chiếu ảnh trang), khôi phục số mũ trong câu hỏi. Chạy lại được."""
import re,glob,json,os
H=os.path.dirname(os.path.abspath(__file__));O=os.path.dirname(H)
W={0x6c:'•',0x0c:'✓',0x105:'',0xc9:'☰',0x5a:'',0x76:'❖',0xe8:'→',0xae:'→',0x61:'α',0x62:'β',0xb4:'×',0xc5:'⊕',0xce:'∈',0xcf:'∉',0xde:'⇒',0xb1:'±',0x3d:'=',0x2d:'−',0xb0:'°',0x77:'ω',0xd7:'·',0xac:'←',0x46:'Φ',0xdf:'←',0x44:'Δ',0x4a:'☺',0x4c:'☹',0xf1:'',0x66:'φ',0xa3:'≤',0xb3:'≥',0xbb:'≈',0xe5:'∑',0xa2:'′',0xcd:'⊆',0xc4:'⊗',0x7b:'{',0x7d:'}',0x72:'ρ',0x4d:'Μ',0x40:'≅',0xb9:'≠',0x3e:'>',0x2b:'+',0xc8:'∪',0x24:'∃',0x22:'∀',0xcc:'⊂',0xb8:'÷',0xba:'≡',0xca:'⊇',0xf3:'',0x3c:'<'}
T={0xf000+k:v for k,v in W.items()};T.update({0xf105:'',0xf8f1:'⎧',0xf8f2:'⎨',0xf8f3:'⎩',0xf8f4:'⎪',0xf8fc:'⎫',0xf8fd:'⎬',0xf8fe:'⎭',0xf8fb:'⎦',1:' ',3:' '})
def clean(s): return re.sub('[\ue000-\uf8ff]','',s.translate(T))
# (doc, trang): các công thức chép từ ảnh trang; thay cho những dòng mất chữ
F={('ce-ontap',3):['a) $\\sum_nX(f-\\frac nT)=T$','b) $\\sum_nX(f-\\frac{2n}T)=T$','c) $\\sum_nX(f-\\frac nT)=0.5T$','d) $\\sum_nX(f-\\frac n{2T})=T$'],
('ce-quiz-c1',3):['$N_0=10^{-9}$ (Câu 9)'],
('ce-quiz-c1',6):['Câu 18: khoảng $[x_{min};x_{max}]$ với $B=x_{max}-x_{min}$. Phương án: $\\frac B{2^n}$; $\\frac B{2n}$; $\\frac B{n^2}$; $\\frac B{2^{n+1}}$'],
('cn-lec-ch01',13):['$BER=\\dfrac{\\text{Số bit lỗi}}{\\text{Số bit đã truyền}}$'],
('cn-lec-ch01',68):['Chuyển mạch kênh: $P(h=100\\%)=C_{10}^{10}\\times0.1^{10}\\times(1-0.1)^{10-10}=10^{-10}$ (slide in số mũ cuối là 10−1)','Chuyển mạch gói: $P(h=100\\%)=C_{30}^{10}\\times0.1^{10}\\times(1-0.1)^{30-10}$; slide in số mũ cuối là 30−1 và kết quả ≈ 0.0036, tính đúng là ≈ 0.00037'],
('cn-lec-ch01',84):['$H=\\dfrac{length(payload)}{length(header)+length(payload)}$'],
('cn-lec-ch05',27):['$performance=\\dfrac{L/R}{RTT+L/R}$'],
('cn-lec-ch05',29):['$performance=\\dfrac{n\\cdot L/R}{RTT+L/R}$'],
('is-lec-b02',19):['Khoảng cách unicity: $u=\\dfrac{l_KH(k)}{H(c)-H(m)}$; $l_K$: kích thước khóa; $H(k),H(m),H(c)$: entropy của ký tự','$H(m)=-\\sum p(m_i)\\times\\log_2(p(m_i))$: entropy của ký tự bản rõ; $p(m_i)$: xác suất xuất hiện của ký tự trong không gian bản rõ','Khóa và bản mật ngẫu nhiên, chung bảng chữ cái N ký tự: $u=\\dfrac{l_K\\log_2(N)}{\\log_2(N)-H(m)}$'],
('is-lec-b03',57):['$Q=\\dfrac{365\\times364\\times\\cdots\\times(365-(n-1))}{365^n}$'],
('is-lec-b03',63):['Kẻ tấn công chọn trước một số bản tin $m_1,m_2,\\ldots,m_q$ và có chữ ký của bản tin đó $sig_i\\leftarrow S(sk,m_i)$','Mục tiêu: tạo ra chữ ký cho bản tin $m\\notin\\{m_1,m_2,\\ldots,m_q\\}$'],
('is-lec-b05',6):['- Xác suất tấn công thành công: $P\\ge(T\\times G)/N$'],
('is-lec-b05',17):['- Tính $n=p\\times q$; chọn $s$ sao cho UCLN(s, n) = 1, $v$ sao cho $v=s^2\\bmod n$','(1) P → V: $x=r^2\\bmod n$, r: số ngẫu nhiên','(2) V chọn ngẫu nhiên $b\\in\\{0,1\\}$, V → P: b','(3) P → V: $y=r\\times s^b\\bmod n$','(4) V kiểm tra phương trình đồng dư $y^2\\equiv x\\times v^b\\ (\\bmod\\ n)$, hoặc viết dưới dạng khác $y^2\\bmod n=x\\times v^b\\bmod n$'],
('is-lec-b05',18):['- Đoán b = 0, Mallory gửi $x=r^2\\bmod n$ và $y=r\\bmod n$','- Đoán b = 1, Mallory chọn y trước và tính x sao cho $y^2\\equiv x\\times v\\ (\\bmod\\ n)$'],
('is-lec-b05',19):['(1) P → V: $x=r^e\\bmod n$, r: số ngẫu nhiên','(2) V chọn ngẫu nhiên $b\\in\\{0,1\\}$, V → P: b','(3) P → V: $y=r\\times m^b\\bmod n$','(4) V kiểm tra phương trình đồng dư $y^e\\equiv x\\times c^b\\ (\\bmod\\ n)$'],
('cn-ol-tonghop',15):['- Xác suất để 1 trạm truyền khung thành công trong 1 khe thời gian = $p(1-p)^{N-1}$','- Xác suất để any node truyền thành công là = $Np(1-p)^{N-1}$','- Hiệu suất truyền cao nhất: là giá trị p* để maximize giá trị $Np(1-p)^{N-1}$']}
B='\ufffd'
# (doc, trang): thay từng chuỗi mất chữ theo thứ tự xuất hiện
S={('cn-ol-mmt',1):['f_max','f_min'],('cn-ol-mmt',5):['d_all','d_proc','d_queue','d_tran','d_prop','d_tran','d_prop','d_proc','μ','d_queue','L','a','R','L','a','R','L','a','R','t','t'],('cn-ol-mmt',11):['x^','x'],('cn-ol-mmt',19):['n','X','^k'],
('cn-exam-de1-final',1):['µs','µs'],('cn-exam-de1-final-docx',1):['µs','µs'],
('is-exam-gk20221',1):['abcd','p','abcd','q','dcba','p','p','q','T','T','T','C','C'],
('is-lec-b00',8):['1'],('os-textbook',244):['n'],('os-textbook',781):['_crypt','_crypt','_mac'],('os-textbook',782):['_mac','_crypt','_mac','_crypt','_mac','_crypt','_mac','_crypt','_mac'],
('is-quiz-08',1):['fi'],('is-quiz-08',2):['fi'],('is-quiz-10',1):['f','fi','fi'],('is-quiz-14',1):['fi']}
log=[]
for f in glob.glob(O+'/*/sources/*.md'):
    raw=open(f,encoding='utf8').read();d=os.path.basename(f)[:-3];t=clean(raw)
    if B in t:
        P=re.split(r'(?m)^(?=## Trang \d+)',t)
        for i,x in enumerate(P):
            m=re.match(r'## Trang (\d+)',x)
            if not m or B not in x: continue
            k=(d,int(m[1]))
            if k in F:
                L=[];done=False
                for l in x.split('\n'):
                    if B in l:
                        if not done: L+=['*(công thức chép lại từ ảnh trang)*',*F[k]];done=True
                        continue
                    L.append(l)
                P[i]='\n'.join(L)
            elif k in S:
                r=iter(S[k]);n=len(re.findall(B+'+',x))
                if n!=len(S[k]): log.append((k,n,len(S[k])))
                P[i]=re.sub(B+'+',lambda _:next(r,B),x)
            elif d in('is-quiz-12','is-quiz-13'): P[i]=re.sub('bu'+B+'+','buff',re.sub(B+'+le','file',x))
            else: log.append((k,'chưa xử lý'))
        t=''.join(P)
    if t!=raw: open(f,'w',encoding='utf8',newline='\n').write(t)
# câu hỏi
X={'is-quiz-08:05':{'2-50':'$2^{-50}$','2-25':'$2^{-25}$'},'is-quiz-08:07':{'279':'$2^{79}$','280':'$2^{80}$','240':'$2^{40}$'},'is-quiz-13:10':{'231':'$2^{31}$','232':'$2^{32}$'}}
def tab(h,R): return '\n\n|'+'|'.join(h)+'|\n|'+'---|'*len(h)+'\n'+'\n'.join('|'+'|'.join(r.split())+'|' for r in R)+'\n\n'
H3=['Tiến trình','MAX A','MAX B','MAX C','Cấp A','Cấp B','Cấp C']
ST={'os-bank-ontap:008':'Cho hệ thống 5 tiến trình, 3 tài nguyên với số lượng (3, 14, 12). Nhu cầu cực đại (MAX) và lượng tài nguyên đã cấp (ALLOCATION) cho trong bảng sau.'+tab(H3,['P1 0 0 1 0 0 1','P2 1 7 5 1 0 0','P3 2 3 5 1 3 5','P4 0 6 5 0 6 3','P5 0 6 5 0 0 1'])+'Hãy chọn câu trả lời đúng nhất',
'os-bank-ontap:209':'Giả thiết hệ thống có 5 tiến trình và 3 tài nguyên với số lượng là (5, 14, 14). Nhu cầu cực đại (MAX) và lượng tài nguyên đã cấp cho từng tiến trình được cho trong bảng sau.'+tab(H3,['P0 1 1 2 0 1 2','P1 1 5 2 1 2 1','P2 3 6 6 1 4 3','P3 2 4 3 2 2 2','P4 3 5 6 1 1 4'])+'Hãy cho biết, hiện tại hệ thống trên đang:'}
for f in glob.glob(O+'/*/questions/*.json'):
    raw=open(f,encoding='utf8').read();D=json.loads(clean(raw));Q=D if isinstance(D,list) else D['questions']
    for q in Q:
        q['stem']=ST.get(q['id'],q['stem'])
        if q['id']=='os-bank-300:221' and 'os-bank-300:220' not in q['stem']: q['stem']=q['stem'].replace('của C41','của C41 (câu os-bank-300:220: '+next(z['stem'] for z in Q if z['id']=='os-bank-300:220').split('. P1 yêu cầu')[0].replace('Banker: ','')+')')
        for o in q.get('options') or []: o['text']=X.get(q['id'],{}).get(o['text'],o['text'])
    t=json.dumps(D,ensure_ascii=False,indent=1)
    if json.loads(raw)!=D: open(f,'w',encoding='utf8').write(t)
print('cần xem:',log or 'không');left=[f for f in glob.glob(O+'/*/sources/*.md')+glob.glob(O+'/*/questions/*.json') if re.search('[\ufffd\ue000-\uf8ff\x01-\x08]',open(f,encoding='utf8').read())];print('còn ký tự hỏng:',[os.path.basename(x) for x in left])
