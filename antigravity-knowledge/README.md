# Antigravity Knowledge Base — ExamOS

Phạm vi phụ trách:
1. `ky-thuat-phan-mem` (Mã: `ktpm`, IT3180) — 71 tài liệu gốc (69 PDF, 2 DOCX)
2. `thuat-toan-ung-dung` (Mã: `ttud`) — 14 tài liệu gốc (14 PDF slide)
3. `tu-tuong-ho-chi-minh` (Mã: `tthcm`) — 1 tài liệu gốc (1 PDF)
4. `lich-thi` (Mã: `lichthi`) — 1 tài liệu gốc (1 XLSX)

## Phương pháp xử lý & công cụ

- **Công cụ cục bộ**: Python 3.12 (`pymupdf`/fitz, `python-docx`, `openpyxl`, `Pillow`, `opencv-python`, `numpy`).
- **Tài liệu PDF có lớp văn bản (digital PDF)**: Trích xuất text theo trang, phát hiện bảng/công thức/ảnh, lọc bỏ ảnh trang trí lặp lại (logo/nền slide) bằng hash/kích thước/tần suất xref, giữ lại mọi sơ đồ/biểu đồ/hình ảnh câu hỏi có giá trị học thuật.
- **Tài liệu scan hoặc ít text (`quizktchuong4.pdf`, `phần-tự-luận-cuối-kì-20231.pdf`, `cuối-kì-20211.pdf`, `lms-ktpm(tuan-1-2).docx`, `giai_tluan_20232.docx`, các trang diagram của `ttud`)**: Render thành ảnh PNG độ phân giải cao (150–200 DPI) hoặc trích xuất media gốc, kiểm tra trực quan (multimodal visual reading), gắn rõ nhãn `extraction_method: "visual_read"` (hoặc `"inferred"` nếu phải suy luận khôi phục) và luôn giữ lại ảnh gốc.
- **Bảng tính Excel (`lich-thi`)**: Trích xuất toàn bộ 4 sheet bằng `openpyxl`, bảo toàn ngày, giờ, ghi chú, quy tắc, trạng thái và nguồn dòng/ô.
- **Định dạng đầu ra**:
  - Markdown (`.md`) cho bài học, tổng quan môn, phân tích đề thi, bài tập chi tiết.
  - LaTeX (`$...$`, `$$...$$`) cho công thức toán học và độ phức tạp.
  - JSON (`.json`, UTF-8) cho ngân hàng câu hỏi, lịch thi, metadata, kiểm kê và checkpoint.
  - PNG cho hình ảnh, sơ đồ gốc trích xuất từ tài liệu và trang scan giữ lại để đối chiếu.

## Cấu trúc thư mục

```text
antigravity-knowledge/
├── README.md
├── _meta/
│   ├── schema.json
│   ├── raw_inventory.json
│   ├── checkpoint.json
│   ├── processing_status.json
│   └── processing_status.md
├── lich-thi/
│   ├── schedule.json
│   ├── overview.md
│   └── inventory.json
├── tu-tuong-ho-chi-minh/
│   ├── metadata.json
│   ├── lessons/
│   ├── questions/question-bank.json
│   ├── assets/
│   └── inventory.json
├── thuat-toan-ung-dung/
│   ├── metadata.json
│   ├── lessons/
│   ├── questions/question-bank.json
│   ├── assets/
│   └── inventory.json
└── ky-thuat-phan-mem/
    ├── metadata.json
    ├── lessons/
    ├── exercises/
    ├── exams/
    ├── questions/
    │   ├── question-bank-index.json
    │   ├── lms-quizzes.json
    │   ├── quiz-collections.json
    │   ├── past-exams.json
    │   └── exercise-bank.json
    ├── assets/
    └── inventory.json
```

## Quy tắc đặt ID

| Loại | Định dạng | Ví dụ |
| --- | --- | --- |
| Tài liệu nguồn | `src-<subject>-<slug>` | `src-ktpm-it3180`, `src-ttud-w08-09-dp` |
| Bài học | `les-<subject>-<code_slug>` | `les-ttud-ch04-dp`, `les-ktpm-ch03` |
| Câu hỏi | `q-<subject>-<group>-<nnn>` | `q-ktpm-lms0301-001`, `q-ktpm-exam20221-004` |
| Tài nguyên ảnh | `img-<subject>-<slug>-p<PPP>-<NN>.png` | `img-ktpm-lms04-scan-p001.png` |
| Lịch thi | `exam-<YYYYMMDD>-<slug>` | `exam-20270113-ky-thuat-phan-mem` |

## Quy tắc metadata & truy xuất nguồn

Mỗi bản ghi câu hỏi/bài học/ảnh lưu đối tượng `source` / `provenance`:
- `subject`: mã môn (`ktpm`, `ttud`, `tthcm`, `lichthi`)
- `source_id`: ID tài liệu nguồn
- `source_path`: đường dẫn tương đối từ gốc repo (`input-materials/...`)
- `pages`: mảng số trang/slide gốc (1-based)
- `chapter`, `topic`: chương và chủ đề liên quan
- `extraction_method`: `direct_text` | `visual_read` | `mixed` | `inferred` | `external_supplement`
- `confidence`: `high` | `medium` | `low`
- `notes`: ghi chú đối chiếu hoặc suy luận (nếu có)

## Quy tắc hình ảnh

- Ảnh trích xuất giữ nguyên nội dung gốc, không thay thế bằng hình tự vẽ.
- Mỗi ảnh trong `questions/*.json` có trường `images`: mảng gồm `{ "id", "file", "repo_path", "source_path", "page", "role", "caption" }`.
- Trong Markdown, ảnh được liên kết bằng đường dẫn tương đối (`../assets/...`).
- Nếu có sơ đồ bổ sung tự tạo (Mermaid hoặc SVG), phải đánh dấu rõ `origin: "generated_supplement"`.

## Trạng thái xử lý

- `PROCESSED`: Đã trích xuất và kiểm tra đầu ra.
- `NOT_PROCESSED`: Chưa xử lý (hoặc chưa hoàn tất).
- Theo dõi theo từng file và từng trang/slide trong `<subject>/inventory.json`, `_meta/processing_status.json`, `_meta/checkpoint.json`.

## Hướng dẫn hợp nhất cho Claude Code

1. Đọc `_meta/schema.json` và `_meta/processing_status.json`.
2. Ánh xạ `subject` và giữ nguyên toàn bộ ID (`q-*`, `les-*`, `src-*`, `img-*`, `exam-*`).
3. Hợp nhất `assets/` bằng cách giữ nguyên tên file hoặc remap theo `repo_path`.
4. Kiểm tra các mục có `extraction_method` là `inferred` hoặc `external_supplement` để giữ cờ cảnh báo/truy xuất nguồn trong `knowledge-base/`.
5. Không có thay đổi nào được thực hiện trên `input-materials/` hoặc `claude-knowledge/`.
