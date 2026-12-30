"""Sinh <môn>/INVENTORY.md + inventory.json. PROCESSED chỉ khi mọi trang đều có chữ hoặc ảnh trang trong KB; trang chưa xử lý được liệt kê."""
import json,glob,os,re,hashlib
from kbload import load
import pymupdf
from concurrent.futures import ProcessPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)).replace('\\','/');O=os.path.dirname(H);IN='E:/ExamOS/input-materials/'
VN={'communication-engineering':'Kỹ thuật truyền thông','computer-networks':'Mạng máy tính','information-security':'An toàn thông tin','operating-systems':'Nguyên lý hệ điều hành'}
NOTE={'ce-bank-md':'Bản tổng hợp từ quiz MOOC và đề thi đã nhập; không có câu mới','ce-ex-ch1-3':'Bản tiếng Anh của bài tập chương 1–3, tham chiếu tới câu đã nhập','cn-exam-de1-final-docx':'Trùng cn-exam-de1-final','cn-exam-gk20211-giai':'Lời giải, đã gắn vào câu của cn-exam-gk20211','cn-ol-decuong':'79 câu trùng cn-ol-tonghop','cn-bank-a':'Bản cũ của cn-bank-a-fixed','cn-bank-b':'Trùng cn-bank-c','os-exam-gk-hai-studocu':'Bản sao trang 5–38 của os-exam-gk-hai','cn-textbook-it3180':'Giáo trình IT3180 (Công nghệ phần mềm), nằm nhầm thư mục; giữ nguyên văn để tra cứu','is-lec-b01x':'Bản khác của is-lec-b01',
'is-exam-ck20211':'Bản có kết quả chấm; quiz_ATTT.pdf là bản trùng','is-exam-ck20222':'Đáp án bút đỏ của người làm bài; exam_20222_cki.pdf là bản trùng','is-exam-ck20212':'Kèm đáp án vắn tắt của giảng viên','is-exam-ck20221':'Đề không kèm đáp án','is-exam-ck20241':'Ảnh chụp màn hình thi, đã che cột có thông tin cá nhân; lựa chọn trong ảnh là của người làm bài','is-exam-thu20211':'Đề thi thử, chưa có đáp án','is-exam-gk20211':'Đề giữa kỳ nằm trong thư mục cuối kì; 3 câu trùng is-exam-gk20221','is-bank-duc':'Câu hỏi ôn tập theo chủ đề, chưa có đáp án','is-note-ontap':'Ghi chú ôn giữa kỳ của sinh viên, có thể có lỗi'}
# Phần không lấy được
LEFT={'os-exam-gk-hai':[33,34],'cn-link-quiz':['liên kết Google Drive ngoài']}
def pages(a):
    m=a;s=m.get('local') or m['source'];p=s if os.path.exists(s) else IN+s
    pymupdf.TOOLS.mupdf_display_errors(False)
    if p.lower().endswith('.pdf') and os.path.exists(p): return m['id'],len(pymupdf.open(p))
    return m['id'],None
if __name__=='__main__':
    M=json.load(open(H+'/manifest.json',encoding='utf8'))
    with ProcessPoolExecutor(6) as E: N=dict(E.map(pages,M))
    src={m['source'].split('!/')[-1] for m in M}
    G={};C={}
    for s in VN:
        for q in load(s)[0]:
            for d in {o['doc'] for o in q['occurrences']}: C[d]=C.get(d,0)+1
    for m in M:
        s=m['subject'];d=m['id'];f=f'{O}/{s}/sources/{d}.md';t=open(f,encoding='utf8').read();P=re.split(r'(?m)^(?=## Trang \d+)',t)
        got=set();empty=[]
        for x in P[1:]:
            g=re.match(r'## Trang (\d+)(?:[–-](\d+))?',x);n=int(g[1]);got|=set(range(n,int(g[2] or n)+1));b=re.sub(r'<a id[^>]*></a>|!\[.*?\]\(.*?\)','',x.split('\n',1)[-1]).strip()
            im=[z for z in re.findall(r'\]\((\.\./assets/[^)]+)\)',x) if os.path.exists(f'{O}/{s}/sources/{z}')]
            if len(b)<3 and not im: empty.append(n)
        tot=N[d] or (max(got) if got else None)
        left=[p for p in range(1,(N[d] or 0)+1) if p not in got]+empty if m['kind']!='archive' else []
        # trang trắng trong PDF gốc không tính
        if left and N[d]:
            ss=m.get('local') or m['source'];D=pymupdf.open(ss if os.path.exists(ss) else IN+ss)
            left=[p for p in left if min(D[p-1].get_pixmap(dpi=20,colorspace='gray').samples)<200]
        left=sorted(left)+LEFT.get(d,[]);qf=f'{O}/{s}/questions/{d}.json';nq=C.get(d,0)
        if os.path.exists(qf):
            q=json.load(open(qf,encoding='utf8'));nq=C.get(d,0)
        G.setdefault(s,[]).append(dict(id=d,kind=m['kind'],source='input-materials/'+m['source'],status='NOT_PROCESSED' if d=='cn-link-quiz' else 'PROCESSED',pages=tot,unprocessed=left,questions=nq,note=NOTE.get(d,''),outputs=[f'sources/{d}.md']+([f'questions/{d}.json'] if os.path.exists(qf) else [])))
    for s,L in G.items():
        disk=[os.path.relpath(p,IN).replace('\\','/') for p in glob.glob(glob.escape(IN+s)+'/**/*',recursive=True) if os.path.isfile(p)]
        miss=[p for p in disk if not any(x['source'].endswith(p) for x in L)];same={p:m['id'] for m in M for p in m.get('duplicates',[])}
        md={m['md5']:m['id'] for m in M if m.get('md5')};dup={p:same.get(p) or md.get(hashlib.md5(open(IN+p,'rb').read()).hexdigest()) for p in miss};miss=[p for p in miss if not dup[p]];dup={p:v for p,v in dup.items() if v}
        json.dump(L,open(f'{O}/{s}/inventory.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
        T=[f'# Kiểm kê: {VN[s]}','',f'{len(L)} tài liệu (kể cả tệp trong zip), PROCESSED {sum(x["status"]=="PROCESSED" for x in L)}, NOT_PROCESSED {sum(x["status"]!="PROCESSED" for x in L)}. Tệp trong thư mục gốc chưa có trong bảng: {len(miss)}{" "+str(miss) if miss else ""}.','','| ID | Trạng thái | Trang | Chưa xử lý | Câu hỏi (kể cả câu dùng chung) | Tệp gốc | Ghi chú |','|---|---|---|---|---|---|---|']
        T+=[f"| `{x['id']}` | {x['status']} | {x['pages'] or '—'} | {', '.join(map(str,x['unprocessed'])) or '—'} | {x['questions'] or '—'} | {x['source'].split(s+'/',1)[1]} | {x['note']} |" for x in L]
        T+=['','## Tệp trùng nội dung, không xử lý lại','']+[f'- {p.split(s+chr(47),1)[1]} = `{v}`' for p,v in dup.items()] if dup else []
        open(f'{O}/{s}/INVENTORY.md','w',encoding='utf8',newline='\n').write('\n'.join(T)+'\n');print(s,len(L),'thiếu tệp',miss,'| trang sót',{x['id']:x['unprocessed'] for x in L if x['unprocessed']},'| 0 câu:',[x['id'] for x in L if not x['questions'] and x['kind'] not in('slides','textbook','archive')])
