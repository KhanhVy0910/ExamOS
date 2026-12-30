"""Sinh ../PROGRESS.md từ dữ liệu thật (chạy lại sau mỗi đợt nhập/giải thích)."""
import json,glob,os,re,datetime
M=json.load(open('manifest.json',encoding='utf8'));ld=lambda f:json.load(open(f,encoding='utf8'))
N={'communication-engineering':'Kỹ thuật truyền thông','computer-networks':'Mạng máy tính','information-security':'An toàn thông tin','operating-systems':'Hệ điều hành'}
o=[f'# Tiến độ claude-knowledge','',f'Sinh tự động bởi `_pipeline/build_progress.py`, {datetime.date.today()}.','','## Giải thích trắc nghiệm (`<môn>/explanations.json`)','',
'| Môn | Câu đã nhập | Có phương án | Đã giải thích | Có trang bài giảng | Không có trang phù hợp | Khác đáp án nguồn | Nguồn thiếu, đã suy luận |','|---|---|---|---|---|---|---|---|']
todo=[]
for s,n in N.items():
    Q=[]
    done=set()
    for f in glob.glob(f'../{s}/questions/*.json'):
        d=ld(f);d=[q for q in (d.get('questions',[]) if isinstance(d,dict) else d) if isinstance(q,dict)];Q+=d
        done|={os.path.basename(f)[:-5]}|{c['doc'] for q in d for c in q.get('occurrences') or [] if isinstance(c,dict) and c.get('doc')}
    e=ld(f'../{s}/explanations.json');E=e.get('explanations',e);V=[x for x in E.values() if isinstance(x,dict)]
    r=sum(bool(x['lecture_refs']) for x in V);c=lambda k:sum(bool(x.get(k)) for x in V)
    o.append(f"| {n} | {len(Q)} | {sum(bool(q.get('options')) for q in Q)} | {len(V)} | {r} | {len(V)-r} | {c('conflict_with_source')} | {c('answer_added')} |")
    ids=[m['id'] for m in M if m['subject']==s and m['id'] not in done and not re.match(r'\w\w-(lec|textbook)|os-zip',m['id'])]
    todo+=['',f'### {n}','',', '.join(f'`{i}`' for i in ids)]
o+=['','- Giải thích do Claude viết (`origin: claude`), tách khỏi nội dung trích từ tài liệu; đáp án gốc trong `questions/` giữ nguyên.',
'- `conflict_with_source: true`: đáp án giải thích khác đáp án nguồn. `answer_added: true`: nguồn không có đáp án. `ref_note`: lý do không có trang bài giảng.',
'- Số trang là số trang của tệp PDF, trùng với `## Trang N` trong `sources/`.','',
'## Tài liệu ngoài bài giảng chưa có câu hỏi nào được nhập','','Đã trích nguyên văn hoặc ảnh trang vào `sources/`. Một số chỉ là đề cương, ghi chú hoặc bản trùng nên có thể không có câu hỏi riêng; cần soát từng tệp.']+todo
o+=['','## Lý thuyết','','| Môn | Chương | Thuật ngữ | Công thức | Thẻ |','|---|---|---|---|---|']
for s,n in N.items(): o.append(f"| {n} | "+' | '.join(str(len(ld(f'../{s}/{f}.json'))) for f in('lessons','glossary','formulas','flashcards'))+' |')
o+=['','## Tài liệu và trang chưa xử lý','']
for s in N:
    for x in ld(f'../{s}/inventory.json'):
        if x['status']!='PROCESSED' or x['unprocessed']: o.append(f"- `{x['id']}` ({x['status']}): {x['unprocessed'] or x['note']}")
o+=['','## Hợp nhất','','Đã hợp nhất với `antigravity-knowledge/` vào `../knowledge-base/` bằng `merge_kb.py`, kiểm bằng `check_kb.py`.','']
open('../PROGRESS.md','w',encoding='utf8').write('\n'.join(o))
