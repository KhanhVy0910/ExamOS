# claude-knowledge

Tài liệu đã xử lý của 4 môn: Kỹ thuật truyền thông (`ce`), Mạng máy tính (`cn`), An toàn thông tin (`is`), Hệ điều hành (`os`). Thêm phần hiệu đính và luyện tập môn Thuật toán ứng dụng (`ttud`) ở [`applied-algorithms/`](applied-algorithms/README.md). Bản hợp nhất 7 môn để dùng cho ứng dụng nằm ở `../knowledge-base/`. Quy ước dữ liệu: [SCHEMA.md](SCHEMA.md). Tiến độ: [PROGRESS.md](PROGRESS.md). Kiểm kê từng tài liệu: `<môn>/INVENTORY.md`.

## Phương pháp

1. **Trích xuất.** PDF có lớp chữ: lấy chữ theo trang bằng PyMuPDF. PDF quét và ảnh chụp: dựng ảnh trang rồi đọc bằng mắt, chép lại dạng Markdown và LaTeX. DOCX, HTML: đọc trực tiếp.
2. **Hình.** Sơ đồ và đề có hình được giữ dạng ảnh WebP/PNG, che tên, email và mã số sinh viên khi có.
3. **Câu hỏi.** Tách từng câu, gộp câu trùng giữa các nguồn, ghi mọi nơi xuất hiện, gán chương và chủ đề.
4. **Giải thích.** Mọi câu trắc nghiệm có lý do đáp án đúng, lý do các phương án sai và trang bài giảng. Phần này do Claude viết và tách khỏi nội dung trích.
5. **Lý thuyết.** Tóm tắt theo chương từ bài giảng chính, có số trang; kèm thuật ngữ, công thức và điều kiện áp dụng, thẻ ghi nhớ.

Công cụ: Python 3.12, PyMuPDF, OpenCV, Pillow, NumPy, python-docx, openpyxl.

## Cấu trúc

```text
<môn>/
├── INVENTORY.md, inventory.json   kiểm kê, trang chưa xử lý
├── sources/<doc>.md               bản trích theo trang
├── questions/<doc>.json           câu hỏi, đáp án như trong nguồn
├── explanations.json              giải thích trắc nghiệm
├── theory/chNN.md                 lý thuyết theo chương
├── lessons.json, glossary.json, formulas.json, flashcards.json
└── assets/                        ảnh trang và ảnh câu hỏi
_pipeline/                         script và bản chép trung gian
```

## Chạy lại

Trong `_pipeline/`, dùng `python -X utf8 <script>`:

| Script | Việc |
|---|---|
| `build_theory.py`, `check_theory_refs.py` | dựng và rà lý thuyết từ `theory/*.txt` |
| `compile_explanations.py`, `check_refs.py` | dựng và kiểm giải thích |
| `build_inventory.py`, `build_progress.py` | kiểm kê, tiến độ |
| `merge_kb.py`, `check_kb.py` | hợp nhất vào `../knowledge-base/` và kiểm toàn vẹn |
| `is_final/build.py` | nhập đề cuối kỳ An toàn thông tin từ `is_final/*.txt`, tính lại các câu có số; sau đó chạy `compile_explanations.py`, `build_inventory.py`, `build_progress.py`, `merge_kb.py`, `check_kb.py` |
| `ktpm/a*.txt`, `compile_ktpm.py` | lời giải câu trắc nghiệm KTPM, biên dịch thành `ktpm/explanations.json` |
| `ttud/build_lessons.py`, `check_lessons.py`, `check_lesson_run.py` | dựng bài học `ttud` đã hiệu đính, biên dịch và chạy thử mã C++ |
| `ttud/build_problems.py`, `check_ag_tests.py` | sinh và kiểm test của bài luyện code (cần `g++`) |
| `ttud/build_quiz.py` | dựng câu trắc nghiệm và bài luyện code thành JSON, Markdown |
| `ag_patches.py`, `audit_ag.py` | hiệu đính câu KTPM khi hợp nhất, rà đáp án của phần này |

## Hạn chế đã biết

- `cn-link-quiz` chỉ là liên kết Google Drive ngoài nên chưa xử lý. `os-exam-gk-hai` còn trang 33–34.
- Số trang, công thức và hình đã được kiểm tự động; chỉ một phần trang được đối chiếu bằng mắt với bản gốc.
- Câu kém chắc: `os-bank-ontap` 036, 180, 181, 199, 235; `os-bank-tn` 042, 161; `cn-bank-crypto` 057, 063, 072; `ce-lec` 1.8, 6.14; `ce-ontap` I.5, I.8; `is-exam-ck20222` 22; `is-exam-ck20241` 11, 32.
