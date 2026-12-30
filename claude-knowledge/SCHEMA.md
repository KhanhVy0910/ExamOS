# Quy ước dữ liệu của claude-knowledge

## ID

| Loại | Dạng | Ví dụ |
|---|---|---|
| Tài liệu | `<môn>-<loại>-<tên>` | `cn-lec-ch02`, `os-exam-gk20242` |
| Câu hỏi | `<tài liệu>:<mã câu>` | `cn-bank-a-fixed:006` |
| Bài học | `lesson-<môn>-chNN` | `lesson-cn-ch02` |
| Thuật ngữ, công thức | `concept-<môn>-chNN-MM`, `formula-…` | `formula-cn-ch01-02` |
| Thẻ | `fc-<môn>-chNN-` + `q` hỏi đáp, `t` thuật ngữ, `f` công thức + số | `fc-cn-ch01-q02` |

Câu trùng chỉ lưu một lần, mang ID của nguồn được chọn làm gốc.

## Tham chiếu nguồn

- `refs` và `lecture_refs`: `[{"doc": "cn-lec-ch02", "pages": [26]}]`.
- Số trang là số trang của tệp PDF, trùng `## Trang N` trong `sources/`, không phải số in trên slide.
- Slide dựng dần được gộp thành `## Trang 201–204`; trang bất kỳ trong dải đều trỏ về mục đó.

## `questions/<doc>.json`

Tệp là đối tượng `{doc, source, questions, shared_question_refs}`; riêng `cn-exam-k53` và `cn-ol-tonghop` là mảng câu hỏi. Nên nạp qua `_pipeline/kbload.py` để có đủ nơi xuất hiện.

| Trường | Ý nghĩa |
|---|---|
| `chapter` | số chương; `0` là ngoài chương trình (đề K53) |
| `chapter_source` | `auto` nếu gán chương bằng từ khóa |
| `type` | `single`, `multiple`, `short`, `essay` |
| `stem`, `context`, `options[{key,text}]` | đề bài, dữ kiện chung, phương án |
| `answer` | đáp án theo nguồn: danh sách khóa hoặc chuỗi |
| `answer_source` | `key` đáp án in, `graded` hệ thống chấm, `marked` đánh dấu trong tài liệu, `solution` lời giải, `student` bài làm sinh viên, `derived` Claude suy luận |
| `occurrences[{doc,pages,no}]` | mọi nơi câu xuất hiện |
| `alt_answers`, `note`, `images` | đáp án khác trong nguồn khác, ghi chú, ảnh |

## `explanations.json`

Khóa là ID câu hỏi.

| Trường | Ý nghĩa |
|---|---|
| `answer` | đáp án sau khi giải thích; rỗng nếu không phương án nào đúng (`ans=-` trong bản soạn) |
| `why_correct`, `why_wrong{khóa: lý do}` | giải thích |
| `lecture_refs`, `ref_note` | trang bài giảng, hoặc lý do không có |
| `conflict_with_source` | đáp án khác đáp án nguồn |
| `answer_added` | nguồn không có đáp án |

## Phân biệt nguồn gốc (`origin`)

`extracted` trích tự động; `transcribed` đọc từ ảnh; `curated_from_source` biên soạn từ bài giảng, có trang; `derived` suy ra từ dữ liệu có trong KB; `claude` Claude viết. Mục "Claude bổ sung" trong `theory/` không trích từ bài giảng.

## Thuật toán ứng dụng

`applied-algorithms/` không theo cấu trúc 4 môn trên vì chỉ gồm phần hiệu đính và phần soạn mới; xem `applied-algorithms/README.md`.
