"""Tạo manifest.json: gán ID ổn định cho từng tài liệu nguồn. Dùng: python build_manifest.py <thư mục giải nén zip>"""
import os,sys,json,hashlib,re,unicodedata
ROOT='E:/ExamOS/input-materials/'; X=sys.argv[1]
SUB={'communication-engineering':'ce','computer-networks':'cn','information-security':'is','operating-systems':'os'}
def nfc(s): return unicodedata.normalize('NFC',s)
# (đường dẫn con chứa, mẫu regex tên file, id, kind)
R=[
('ce','(bổ sung) BT_KTTT','bt02b','exercise-slides'),('ce','(updated)_BT','bt02','exercise-slides'),('ce','BT01_','bt01','exercise-slides'),('ce','BT03_','bt03','exercise-slides'),('ce','BT04_','bt04','exercise-slides'),('ce','BT05_','bt05','exercise-slides'),
('ce','truyền thông - ôn tập','ontap','question-bank'),('ce','Exercise_Chap1','ex-ch1-3','exercise'),('ce','IT4593_Ngan_hang','bank-md','question-bank'),
('ce','Quiz 4 _','quiz-c4','mooc-quiz'),('ce','Quiz C2','quiz-c2','mooc-quiz'),('ce','Quiz C7','quiz-c7','mooc-quiz'),('ce','Quiz _ Quiz','quiz-c5','mooc-quiz'),('ce','Quiz-1-_','quiz-c1','mooc-quiz'),('ce','Quiz_w3','quiz-c3','mooc-quiz'),('ce','quiz-kì-20251','quiz-20251','mooc-quiz'),
('ce','LectureNotes','lec','lecture-notes'),('ce','chữa đề các kì','exam-chua-de','scan-exam'),
*[('ce',f'cuối kì {y}',f'exam-ck{y}','scan-exam') for y in(20211,20221,20231,20232,20241)],('ce','giữa kì 20221','exam-gk20221','scan-exam'),('ce','giữa kì 20231','exam-gk20231','scan-exam'),
*[('cn',f'Quiz {n}{s}',f'quiz-{n:02d}','mooc-quiz') for n in range(1,13) for s in('_',' -') if n!=8],('cn','Quiz _ Quiz 8','quiz-08','mooc-quiz'),
('cn','IT3080 - Quiz.html','link-quiz','bookmark'),('cn','Bank-đaz-sửa','bank-a-fixed','question-bank'),('cn','IT3080_MMT_Quiz_Bank.pdf','bank-a','question-bank'),('cn','mang_ma.pdf','bank-crypto','question-bank'),('cn','tài liệu thực hành','lab','lab'),
('cn','IT3080_Chap0','lec-ch0','slides'),
('cn','MMT_tonghop','ol-tonghop','outline'),('cn','le-dung','ol-ledung','outline'),('cn','Đề-cương-ôn-tập','ol-decuong','outline'),('cn','MMT.docx','ol-mmt','outline'),
('cn','20181-D1','exam-20181','exam'),('cn','Computer Network final','exam-final-scan','scan-exam'),('cn','DapAnDe1','exam-dapan1','exam'),('cn','DapAnDe2','exam-dapan2','exam'),('cn','De-thi_MMT_20212','exam-20212','exam'),('cn','De1_DapAn_Final.docx','exam-de1-final-docx','exam'),('cn','De1_DapAn_Final.pdf','exam-de1-final','exam'),('cn','Giải đề GK 20211','exam-gk20211-giai','scan-exam'),('cn','GK 20211','exam-gk20211','exam'),('cn','MTT k53','exam-k53','exam'),('cn','Midterm-20202','exam-gk20202','exam'),('cn','cuối kì 20221','exam-ck20221','scan-exam'),('cn','cki(2022.2)','exam-ck20222','exam'),('cn','cki(2024.1)','exam-ck20241','exam'),('cn','cki-2023.1','exam-ck20231','exam'),('cn','cki-tluan','exam-ck-tuluan','exam'),('cn','ngan-hang-cau-hoi','bank-b','question-bank'),('cn','trac-nghiem-tong-hop','bank-c','question-bank'),
('cn','Tai-Lieu-Doc-IT3180','textbook-it3180','textbook'),
*[('is',f'Quiz {n}{s}',f'quiz-{n:02d}','mooc-quiz') for n in range(1,15) for s in('.','-',' -')],('is','Quiz 15 - An','quiz-15a','mooc-quiz'),('is','Quiz 15 - Ph','quiz-15b','mooc-quiz'),
('is','Bai01.pdf','lec-b01x','slides'),('is','Bai0','lec-b0','slides'),
('is','An toàn thông tin - giữa kì 20221','exam-gk20221','exam'),*[('is',f'giữa-kì-{y}',f'exam-gk{y}','exam') for y in(20192,20212,20221,20222,20231)],*[('is',f'page-{p}-of-5',f'exam-gk20242-p{p}','exam') for p in(1,3,5)],('is','Giáo trình','textbook','textbook'),
('os','Ngan_hang_300','bank-300','question-bank'),('os','Nguyen_Ly_H','ol-3f','outline'),('os','326_cau','bank-326','question-bank'),('os','tonghopcauhoi','bank-tn','question-bank'),
*[('os',f'C{a}.{b} ',f'note-c{a}-{b}','notes') for a,b in((1,1),(1,2),(1,3),(1,4),(2,1),(2,2),(2,3),(2,4),(2,5))],
('os','thầy Đỗ Tuấn Anh','lec-dta','slides'),*[('os',f'IT3070-{w}',f'lec-ch0{i}','slides') for i,w in enumerate(('One','Two','Three','Four','Five'),1)],('os','OS_LectureNotes','lec-notes','lecture-notes'),
('os','712Z-1-001.zip','zip-lec','archive'),('os','743Z-1-001.zip','zip-exam','archive'),
*[('os',f'HDH_chuong {i}',f'lec19-ch0{i}','slides') for i in range(1,6)],
('os','cuối kì 20221','exam-ck20221','scan-exam'),('os','cuối kì 20241','exam-ck20241','scan-exam'),('os','giữa kì 20242','exam-gk20242','scan-exam'),('os','thầy Bằng','exam-gk-bang','scan-exam'),('os','thầy Huy','exam-gk-huy','scan-exam'),('os','[studocu','exam-gk-hai-studocu','scan-exam'),('os','giữa kì thầy Hải','exam-gk-hai','scan-exam'),('os','thầy Tuấn Anh','exam-gk-tanh','exam'),('os','note thầy Hải','note-hai','notes'),('os','quiz thầy Hải','quiz-hai','scan-exam'),('os','Đề-thi-thử','exam-thu20202','scan-exam'),('os','thi thử kì 20202','exam-thu20202','scan-exam'),('os','thi thử kì 20232','exam-thu20232','scan-exam'),('os','tracnghiem.pdf','bank-ontap','question-bank'),('os','ôn-tập-tự-luận','ol-tuluan','exercise'),
('os','a.docx','ref-a','reference'),('os','Silberschatz','textbook','textbook')]
fs=[]
for b in[ROOT+s for s in SUB]+[X+'/zip-lec',X+'/zip-exam']:
    for d,_,f in os.walk(b): fs+=[os.path.join(d,x).replace('\\','/') for x in sorted(f)]
docs=[];seen={};ids=set();bad=[]
for p in fs:
    inzip='/zip-' in p; sub='os' if inzip else SUB[p[len(ROOT):].split('/')[0]]
    n=nfc(p.split('/')[-1]); h=hashlib.md5(open(p,'rb').read()).hexdigest()
    if inzip:
        z='lectures/drive-download-20261229T133712Z-1-001.zip' if 'zip-lec' in p else 'past-exams/drive-download-20261229T133743Z-1-001.zip'
        src=f'operating-systems/{z}!/{n}'
    else: src=nfc(p[len(ROOT):])
    kind=i=None
    if 'đề chụp' in nfc(p):
        i='photo-'+re.sub(r'\W+','',n[:-4].replace('Hình rnh','r').replace('Hình ảnh','r')).lower();kind='photo-exam'
        if re.fullmatch(r'0\d',n[:-4]): i='photo-s'+n[:2]
        elif re.fullmatch(r'\d+',n[:-4]): i=f'photo-t{int(n[:-4]):02d}'
    else:
        for s,k,a,kd in R:
            if s==sub and nfc(k) in n:
                i=a+(re.search(r'(?:Chap|Bai)0(\d)',n)[1] if a in('lec-ch0','lec-b0') and s in('cn','is') else '');kind=kd;break
    if not i: bad.append(n);continue
    i=f'{sub}-{i}'
    if h in seen: seen[h].setdefault('duplicates',[]).append(src);continue
    if i in ids: bad.append('TRÙNG '+i+' '+n);continue
    ids.add(i);r=dict(id=i,subject=[k for k,v in SUB.items() if v==sub][0],kind=kind,source=src,md5=h,local=p);seen[h]=r;docs.append(r)
json.dump(docs,open(os.path.dirname(os.path.abspath(__file__))+'/manifest.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(len(fs),'file ->',len(docs),'tài liệu;','lỗi:',bad)
