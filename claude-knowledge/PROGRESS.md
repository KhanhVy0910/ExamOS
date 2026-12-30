# Tiến độ claude-knowledge

Sinh tự động bởi `_pipeline/build_progress.py`, 2026-12-30.

## Giải thích trắc nghiệm (`<môn>/explanations.json`)

| Môn | Câu đã nhập | Có phương án | Đã giải thích | Có trang bài giảng | Không có trang phù hợp | Khác đáp án nguồn | Nguồn thiếu, đã suy luận |
|---|---|---|---|---|---|---|---|
| Kỹ thuật truyền thông | 504 | 313 | 313 | 303 | 10 | 1 | 2 |
| Mạng máy tính | 899 | 650 | 650 | 585 | 65 | 43 | 30 |
| An toàn thông tin | 369 | 222 | 222 | 210 | 12 | 20 | 0 |
| Hệ điều hành | 1269 | 1157 | 1157 | 1152 | 5 | 31 | 35 |

- Giải thích do Claude viết (`origin: claude`), tách khỏi nội dung trích từ tài liệu; đáp án gốc trong `questions/` giữ nguyên.
- `conflict_with_source: true`: đáp án giải thích khác đáp án nguồn. `answer_added: true`: nguồn không có đáp án. `ref_note`: lý do không có trang bài giảng.
- Số trang là số trang của tệp PDF, trùng với `## Trang N` trong `sources/`.

## Tài liệu ngoài bài giảng chưa có câu hỏi nào được nhập

Đã trích nguyên văn hoặc ảnh trang vào `sources/`. Một số chỉ là đề cương, ghi chú hoặc bản trùng nên có thể không có câu hỏi riêng; cần soát từng tệp.

### Kỹ thuật truyền thông

`ce-bank-md`

### Mạng máy tính

`cn-link-quiz`, `cn-ol-mmt`, `cn-ol-ledung`, `cn-exam-de1-final-docx`, `cn-exam-gk20211-giai`

### An toàn thông tin



### Hệ điều hành

`os-note-c1-1`, `os-note-c1-2`, `os-note-c1-3`, `os-note-c1-4`, `os-note-c2-1`, `os-note-c2-2`, `os-note-c2-3`, `os-note-c2-4`, `os-note-c2-5`, `os-ref-a`

## Lý thuyết

| Môn | Chương | Thuật ngữ | Công thức | Thẻ |
|---|---|---|---|---|
| Kỹ thuật truyền thông | 12 | 79 | 58 | 187 |
| Mạng máy tính | 6 | 83 | 29 | 151 |
| An toàn thông tin | 9 | 124 | 39 | 224 |
| Hệ điều hành | 6 | 78 | 28 | 152 |

## Tài liệu và trang chưa xử lý

- `cn-link-quiz` (NOT_PROCESSED): ['liên kết Google Drive ngoài']
- `os-exam-gk-hai` (PROCESSED): [33, 34]

## Hợp nhất

Đã hợp nhất với `antigravity-knowledge/` vào `../knowledge-base/` bằng `merge_kb.py`, kiểm bằng `check_kb.py`.
