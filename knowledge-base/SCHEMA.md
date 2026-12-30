# Lược đồ `data/`

Mỗi tệp là một mảng JSON, trừ `schedule.json` và `ag_corrections.json`. Mọi bảng dùng `id` duy nhất và `subject_id`: `ce`, `cn`, `is`, `os`, `ktpm`, `ttud`, `tthcm`.

| Tệp | Trường chính |
|---|---|
| `subjects` | `slug`, `name`, `data_origin`, các `*_count` |
| `chapters` | `order`, `title`, `summary`, `lesson_id`, các `*_count` |
| `lessons` | `chapter_id` (null nếu là bài tổng quan), `content_md`, `key_points`, `headings`, `mermaid_diagrams`, `diagrams`, `source_refs` |
| `concepts` | `term`, `definition`, `source_refs` |
| `formulas` | `name`, `latex` (không bọc `$`), `variables`, `conditions`, `example`, `source_refs` |
| `flashcards` | `front`, `back`, `kind`, `hint`, `difficulty`, `source_refs` |
| `questions` | xem dưới |
| `exams` | `kind`, `term`, `question_ids` theo thứ tự trong đề |
| `assets` | `path` (tính từ `knowledge-base/`), `mime_type`, `caption`, `repo_source` |
| `sources` | tài liệu gốc: `source_path`, `pages`, `status`, `unprocessed`, `transcript` |
| `question_stats` | số câu theo chương, loại và chủ đề |
| `schedule` | lịch thi; `exams[].kb_subject_id` nối sang `subjects` |

`source_refs`, `lecture_refs`, `occurrences`: `[{source_id, pages, …}]`, `source_id` trỏ tới `sources`. Số trang là trang của tệp PDF. Riêng `lessons.source_refs` của 3 môn Antigravity giữ nguyên dạng gốc.

## `questions`

| Trường | Ý nghĩa |
|---|---|
| `type` | `mcq`, `multi_select`, `true_false`, `short_answer`, `essay`, `coding_problem` |
| `chapter_id` | null nếu ngoài chương trình (thẻ `ngoai-chuong-trinh`) |
| `chapter_source`, `chapter_confidence` | cách gán chương và độ chắc |
| `question_text`, `options[{key,text,is_correct,image_id}]` | đề và phương án; `is_correct` null khi chưa có đáp án |
| `correct_answer` | khóa hoặc danh sách khóa; null với câu không có phương án |
| `correct_answer_text` | nội dung đáp án, gồm cả lời giải tự luận |
| `accept_any` | có nhiều đáp án được chấp nhận nhưng chỉ cần chọn một |
| `answer_status`, `conflict_with_source`, `source_answer`, `source_answer_kind` | độ tin cậy, xem README |
| `explanation`, `explanation_origin`, `option_explanations`, `lecture_refs`, `ref_note` | giải thích; `claude` là phần bổ sung, `source` là từ tài liệu |
| `content_origin` | `source`: lấy từ tài liệu; `generated`: do Claude hoặc Antigravity soạn để luyện tập |
| `difficulty` | `Dễ`, `Trung bình`, `Khó`; null nếu chưa gán |
| `practice` | với bài luyện code: `title`, `input_format`, `output_format`, `constraints`, `tests[{test,input,output}]`; so kết quả theo từng từ, bỏ qua khoảng trắng thừa |
| `source_explanation` | giải thích có trong bản câu hỏi trước khi bổ sung |
| `source_images`, `diagrams` | ID trong `assets` |
| `exam_id`, `occurrences` | đề chính và mọi nơi xuất hiện; một câu có thể thuộc nhiều đề |
| `provenance`, `merge_notes` | nguồn gốc, hiệu đính khi hợp nhất |
