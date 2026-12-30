"""Hai nguồn dạng chữ của Mạng máy tính: đề cương 79 câu (cn-ol-tonghop + cn-ol-decuong) và đề K53 (đáp án in đậm)."""
import re,json,os,pymupdf
H=os.path.dirname(os.path.abspath(__file__));O=os.path.dirname(H)+'/computer-networks';M={d['id']:d for d in json.load(open(H+'/manifest.json',encoding='utf8'))}
def body(doc):
    t=open(f'{O}/sources/{doc}.md',encoding='utf8').read();L=[];p=0;tb=False
    for l in t.split('\n'):
        m=re.match(r'## Trang (\d+)',l)
        if m: p=int(m[1]);tb=False;continue
        if l.startswith('**Bảng (nhận dạng'): tb=True
        if tb and l.startswith('!['): tb=False
        if p and not tb and l.strip() and not re.match(r'<a id|!\[|Downloaded by|lOMoAR|CuuDuong',l): L.append((p,re.sub(r'[\ue000-\uf8ff\ufffd]','-',l).strip()))
    return L
def outline(doc):
    R={};k=0;L=body(doc);i=0
    while i<len(L):
        p,l=L[i];m=re.match(r'(?:- (?=(?:49|50)\. ))?(?:Câu ?)?(\d+) ?[.:)] ?(.*)',l)
        if m and k<int(m[1])<=k+4 and (int(m[1])==k+1 or '?' in l) and (k==0 or len(m[2])>15 or not m[2] or '?' in l or l.startswith('Câu')):
            k=int(m[1]);q=m[2]
            while q and '?' not in q and i+1<len(L) and '?' in L[i+1][1] and len(L[i+1][1])<110 and not re.match(r'(Câu ?)?\d+ ?[.:]|[-–+•]',L[i+1][1]) and len(q)>60: i+=1;q+=' '+L[i][1]
            j=q.find('?')
            rest=''
            R[k]=dict(q=q,a=[rest] if rest else [],p=[p])
        elif k:
            R[k]['a'].append(l)
            if p not in R[k]['p']: R[k]['p'].append(p)
        i+=1
    return R
CH={**{i:1 for i in range(1,27)},**{i:3 for i in range(27,53)},**{i:4 for i in range(53,73)},**{i:5 for i in range(73,79)},5:3,6:3,7:2,8:2,9:2,10:2,13:4,42:2,43:2,44:2,62:6,75:3,79:6}
TP={**{i:'Khái niệm cơ bản' for i in range(1,5)},**{i:'Tín hiệu và kênh truyền' for i in range(7,11)},11:'Chuyển mạch kênh và chuyển mạch gói',12:'Chuyển mạch kênh và chuyển mạch gói',13:'Tổng quan tầng mạng',14:'Tham số đường truyền',15:'Khái niệm cơ bản',16:'Lịch sử Internet',17:'Lịch sử Internet',**{i:'Kiến trúc phân tầng' for i in range(18,27)},
 **{i:'Chuyển mạch LAN' for i in (27,28,46,47,48,49,50,51,52)},**{i:'Điều khiển truy nhập đường truyền' for i in (5,6,*range(29,41),45)},41:'Mạng LAN: Ethernet, không dây, WAN',42:'Mã hóa đường truyền và điều chế',43:'Mã hóa đường truyền và điều chế',44:'Mã hóa đường truyền và điều chế',
 53:'Tổng quan tầng mạng',54:'Tổng quan tầng mạng',55:'Tổng quan tầng mạng',56:'Địa chỉ IP',57:'Địa chỉ IP',58:'Chia mạng con',59:'Chia mạng con',60:'Định tuyến',61:'ARP',62:'DNS',63:'NAT',64:'Phân mảnh IP',65:'Tổng quan tầng mạng',66:'ICMP',67:'ICMP',**{i:'Định tuyến' for i in range(68,73)},73:'Tổng quan tầng giao vận',74:'Tổng quan tầng giao vận',75:'Kiểm soát luồng và lỗi ARQ',76:'UDP',77:'TCP',78:'TCP',79:'Khái niệm tầng ứng dụng'}
A,B=outline('cn-ol-tonghop'),outline('cn-ol-decuong');Q=[];miss=[]
for n in range(1,80):
    a,b=A.get(n),B.get(n)
    if not a and not b: miss.append(n);continue
    s=(b or a)['q'] if len((b or a)['q'])>8 else (a or b)['q'];ta='\n'.join(a['a']) if a else '';tb='\n'.join(b['a']) if b else ''
    if n==50: ta=''   # cn-ol-tonghop chỉ ghi 'tra slide', dùng lời giải của cn-ol-decuong
    d=dict(id=f'cn-ol-tonghop:{n:02d}',subject='computer-networks',chapter=CH[n],topic=TP[n],type='essay',stem=re.sub(r'\s+',' ',s).strip(),options=[],answer=ta or tb or None,answer_source='solution' if ta or tb else None,origin='extracted',
     occurrences=[dict(doc=x,pages=r['p'],no=str(n)) for x,r in (('cn-ol-tonghop',a),('cn-ol-decuong',b)) if r])
    if ta and len(tb)>25: d['alt_answers']=[dict(doc='cn-ol-decuong',text=tb)]
    if a and len(ta)<60: d['images']=[f'assets/cn-ol-tonghop/p{p:04d}.webp' for p in a['p'] if os.path.exists(f'{O}/assets/cn-ol-tonghop/p{p:04d}.webp')]
    if not d['answer']: d['note']='Tài liệu nguồn không có câu trả lời bằng chữ'+(' (có thể nằm trong ảnh trang kèm theo).' if d.get('images') else '.')
    Q.append(d)
# Lời giải nằm trong ảnh trang của cn-ol-tonghop, chép tay sau khi xem ảnh
IMG={14:([8,9],"Ví dụ 1: T = n·m·(Tprop + Ttransp)\nVí dụ 2: T = m·(Tprop + Ttransp)\nVí dụ 3: T = (n + m − 1)·(Tprop + Ttransp)\nTrong đó Tprop = L/C (L: chiều dài đường truyền, C: tốc độ lan truyền), Ttransp = P/R (P: chiều dài gói, R: tốc độ truyền), n: số gói tin, m: số chặng."),
39:([17],"- Đa truy cập tĩnh (channel partitioning): Time Division, Frequency Division\n- Đa truy cập động (random access): ALOHA, S-ALOHA, CSMA, CSMA/CD. Carrier sensing dễ thực hiện với mạng có dây và khó thực hiện với mạng không dây. CSMA/CD dùng cho Ethernet, CSMA/CA dùng cho 802.11\n- Xếp hàng sử dụng thẻ bài: polling from central site, token passing; Bluetooth, FDDI, token ring"),
40:([18],"- Được cài đặt tại network interface card (NIC) hoặc trên một chip; có thể là Ethernet, WiFi card hoặc chip\n- Nếu đường truyền có hướng thì gắn với đường truyền có hướng\n- Bên gửi: đóng gói dữ liệu thành khung, thêm thông tin điều khiển, truy cập và giải quyết xung đột, điều khiển luồng\n- Bên nhận: kiểm tra lỗi, gửi ACK để báo nhận, bóc tách dữ liệu, chuyển lên lớp bên trên"),
41:([18],"- 1970: mạng ALOHA không dây được triển khai lần đầu tiên ở Hawaii\n- 1973: Metcalfe thiết kế cấu hình Ethernet đầu tiên với phương pháp truy cập ngẫu nhiên sử dụng mạng có dây\n- 1979: chuẩn DIX Ethernet II (Intel, Xerox và DEC)\n- 1985: chuẩn IEEE 802.3 LAN 10 Mbps\n- 1995: chuẩn Fast Ethernet 100 Mbps\n- 1998: chuẩn Gigabit Ethernet, sau đó 10 Gigabit Ethernet, 100 Gigabit Ethernet"),
43:([18],"- 10BaseT Ethernet, cáp đồng: mã Manchester. Chuyển bit 0, 1 thành các mức điện áp +V và −V. Bit 0: sườn âm (từ +V sang −V). Bit 1: sườn dương (từ −V sang +V)\n- 10BaseT, cáp đồng: DPSK. Tín hiệu là sóng mang tuần hoàn, góc pha thay đổi: 0→0 không đổi pha, 0→1 đổi pha, 1→0 không đổi pha, 1→1 đổi pha"),
44:([19],"Gigabit Ethernet, 40 Gbps, cáp đồng Twisted Pair, cáp quang: 8b/10b và 64b/66b"),
51:([20,21],"- Lọc gói: để tăng hiệu suất kênh truyền, learning bridge không gửi frame tới một trạm trong cùng segment sang các segment khác\n- Tự học: khi nhận một khung, bridge ghi nhớ vị trí máy gửi vào bảng chuyển tiếp {địa chỉ MAC của trạm, số cổng tương ứng, thời gian sống}\n- Cây bắc cầu (spanning tree): tạo một đồ hình cây logic trên đồ hình vật lý để tránh vòng lặp\n- STP: các bridge trao đổi bản tin cấu hình; chọn bridge gốc, tính khoảng cách ngắn nhất tới bridge gốc, với mỗi LAN chọn một bridge ủy quyền (designated bridge), chọn cổng gốc (root port) và các cổng nằm trong cây; mỗi bridge có số hiệu nhận dạng (bridge ID)")}
STEM={51:'Nguyên lý lọc gói, tự học và giao thức cây bắc cầu (STP) của bridge IEEE 802.1d?',79:'Các câu hỏi trong Lớp Ứng dụng (nguồn chỉ có ghi chú công thức)'}
for d in Q:
    n=int(d['id'][-2:])
    if n in STEM: d['original_ref']=d['stem'];d['stem']=STEM[n]
    if n==51: d['note']='Nguồn để trống đề câu 51; đề được đặt lại theo nội dung các slide đi kèm.'
    if n in IMG:
        d['answer']=IMG[n][1];d['answer_source']='solution';d['images']=[f'assets/cn-ol-tonghop/p{p:04d}.webp' for p in IMG[n][0]]
        if n!=51: d.pop('note',None)
        o=next((o for o in d['occurrences'] if o['doc']=='cn-ol-tonghop'),None)
        if o: o['pages']=sorted(set(o['pages'])|set(IMG[n][0]))
        else: d['occurrences'].insert(0,dict(doc='cn-ol-tonghop',pages=IMG[n][0],no=str(n)))
    if n==42:
        d['answer']='Giảm thành phần một chiều, giúp bên thu đồng bộ với bên phát và phát hiện mức tín hiệu chính xác hơn.';d['answer_source']='derived';d['note']='Nguồn không có câu trả lời; trả lời theo bài giảng cn-lec-ch02 (mã hóa đường truyền) và cn-ol-mmt trang 8.'
json.dump(Q,open(O+'/questions/cn-ol-tonghop.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('đề cương',len(Q),'thiếu',miss,'không đáp án',[q['id'][-2:] for q in Q if not q['answer']])
# K53
doc=pymupdf.open(M['cn-exam-k53']['local']);Q=[];q=None;part='a'
for pg in doc:
    if pg.number==2: part='tl'
    if pg.number==3: part='b';q=None
    for b in pg.get_text('dict',sort=False)['blocks']:
        for l in b.get('lines',[]):
            S=l['spans'];t=''.join(s['text'] for s in S);t2=re.sub(r'\s+',' ',t).strip();y=l['bbox'][1]
            if not t2 or re.fullmatch(r'\d',t2) or 'k53' in t2.lower() or re.match(r'TRƯỜNG ĐẠI|VIỆN ĐIỆN|ĐỀ THI|Ngày thi|Thời gian|Phần (?:trắc|tự)|Giữa Kì|Họ và tên',t2): continue
            bold=sum(len(s['text'].strip()) for s in S if s['flags']&16)>.5*len(re.sub(r'^[a-d]\s*\.\s*','',t2))
            m=re.match(r'(\d{1,2})\s*\.\s*(.*)',t2);o=re.match(r'([a-d])\s*\.\s*(.*)',t2)
            n=int(m[1]) if m else 0
            if m and n==(int(q['n'])+1 if q and q['part']==part else 1): q=dict(n=n,part=part,stem=m[2],o=[],b=[],p=[pg.number+1]);Q.append(q)
            elif q is None: continue
            elif o and part!='tl' and ord(o[1])-97==len(q['o']): q['o'].append(o[2]);q['b'].append(bold)
            elif q['o']:
                q['o'][-1]=(q['o'][-1]+' '+t2).strip();q['b'][-1]=q['b'][-1] or bold
            else: q['stem']+=('\n' if part=='tl' and o else ' ')+t2
            if q and pg.number+1 not in q['p']: q['p'].append(pg.number+1)
R=[]
for q in Q:
    a=[chr(65+i) for i,x in enumerate(q['b']) if x]
    R.append(dict(id=f"cn-exam-k53:{q['part']}{q['n']:02d}",subject='computer-networks',chapter=0,topic='Mạng viễn thông (đề Mạng thông tin, Viện ĐTVT – ngoài chương trình IT3080)',type='essay' if q['part']=='tl' else 'single',stem=q['stem'].strip(),options=[dict(key=chr(65+i),text=x) for i,x in enumerate(q['o'])],answer=a[0] if len(a)==1 else (a or None),answer_source='marked' if a else None,origin='extracted',occurrences=[dict(doc='cn-exam-k53',pages=q['p'],no=str(q['n']))]))
json.dump(R,open(O+'/questions/cn-exam-k53.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('k53',len(R),'bất thường',[(r['id'],r['answer'],len(r['options'])) for r in R if r['type']!='essay' and (not isinstance(r['answer'],str) or len(r['options'])<2)])
