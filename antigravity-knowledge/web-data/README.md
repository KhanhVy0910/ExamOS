# `web-data/` — Dữ liệu chuẩn hóa sẵn sàng cho Website ExamOS

Thư mục này chứa phiên bản **chuẩn hóa dạng bảng phẳng/quan hệ (relational JSON)** được tổng hợp từ toàn bộ tài liệu trong `antigravity-knowledge/` (Kỹ thuật phần mềm `IT3180`, Thuật toán ứng dụng `IT3170`, Tư tưởng Hồ Chí Minh `SSH1151`, và Lịch thi 2026–2027).

> Lưu ý: Tầng dữ liệu gốc (`ky-thuat-phan-mem/`, `thuat-toan-ung-dung/`, `tu-tuong-ho-chi-minh/`, `lich-thi/`) vẫn được giữ nguyên vẹn để tra cứu và kiểm chứng nguồn gốc. `web-data/` là tầng tối ưu để import thẳng vào frontend (Next.js/React/Vue) hoặc backend (PostgreSQL/Supabase/SQLite/Prisma).

## 1. Sơ đồ quan hệ dữ liệu (ERD)

```mermaid
erDiagram
    SUBJECTS ||--o{ CHAPTERS : contains
    SUBJECTS ||--o{ LESSONS : contains
    CHAPTERS ||--o| LESSONS : links_to
    CHAPTERS ||--o{ CONCEPTS : defines
    CHAPTERS ||--o{ FORMULAS : uses
    CHAPTERS ||--o{ FLASHCARDS : drills
    CHAPTERS ||--o{ QUESTIONS : categorizes
    SUBJECTS ||--o{ EXAMS : groups
    EXAMS }o--o{ QUESTIONS : orders
    ASSETS }o--o{ LESSONS : illustrates
    ASSETS }o--o{ QUESTIONS : attaches
```

## 2. Danh sách các bảng JSON

| File | Vai trò | Khóa chính | Khóa ngoại chính |
|---|---|---|---|
| `subjects.json` | 4 mục: `ktpm`, `ttud`, `tthcm`, `lichthi` kèm thống kê đếm sẵn | `id` | — |
| `chapters.json` | 25 chương học có `order`, `title`, `summary`, số câu hỏi/khái niệm/flashcard | `id` | `subject_id`, `lesson_id` |
| `lessons.json` | 28 bài học Markdown đầy đủ (`content_md`), `key_points[]`, `headings[]`, `mermaid_diagrams[]`, `slide_errata[]`, `diagrams[]` | `id` | `subject_id`, `chapter_id` |
| `concepts.json` | Từ điển khái niệm & thuật ngữ tra cứu nhanh theo môn/chương | `id` | `subject_id`, `chapter_id`, `lesson_id` |
| `formulas.json` | 27 công thức LaTeX chuẩn (`latex`, `variables[]`, `conditions`, `example`) | `id` | `subject_id`, `chapter_id`, `lesson_id` |
| `flashcards.json` | Thẻ học lật 2 mặt (SRS) tổng hợp từ công thức, lỗi slide gốc, khái niệm, dàn ý tự luận & LMS đã xác minh | `id` | `subject_id`, `chapter_id`, `lesson_id` |
| `questions.json` | Toàn bộ câu hỏi **tách lẻ từng câu** (không còn page-bundle hay placeholder), gắn `chapter_id`, `topic`, `diagrams[]` (SVG) và `source_images[]` (PNG gốc) | `id` | `subject_id`, `chapter_id`, `lesson_id`, `exam_id` |
| `exams.json` | Bộ đề thi thử & quiz kèm `question_ids[]` theo đúng thứ tự đề | `id` | `subject_id`, `question_ids[]` |
| `schedule.json` | Lịch thi (11 sự kiện / 10 môn), kế hoạch ôn từng ngày, mục tiêu tuần, quy tắc và cảnh báo mâu thuẫn trong file nguồn | `id` | `subject_id` |
| `assets.json` | Danh mục thống nhất mọi tài nguyên ảnh: `origin: "recreated_vector"` (SVG) và `origin: "source_original"` (PNG/JPG gốc) | `id` | `subject_id` |
| `diagrams/*.svg` | 13 sơ đồ vector SVG độc lập (UML, V-Model, MVC, Segment Tree, DFS, Max-Flow, Convex Hull, P/NP...) | — | — |

## 3. Quy ước quan trọng về tính trung thực dữ liệu

- **`answer_status`**:
  - `"verified_from_source"`: Đáp án trích xuất trực tiếp từ nguồn có key chính thức (Moodle checkmark, radio xám MS Forms, file lời giải, đề cương gốc).
  - `"not_provided"`: Nguồn gốc không kèm đáp án chính thức (ví dụ đề `20211`, `20221`, `20221-mock`, `q100-p2`, `maianh-p2`). Các nét khoanh đỏ của sinh viên chỉ được ghi chú trong `explanation`/`notes`, **không** được đánh dấu là đáp án đúng.
  - `"inferred"`: Đáp án suy luận theo chuẩn lý thuyết khi nguồn không ghi đáp án rõ (được gắn nhãn minh bạch).
- **`chapter_source`**:
  - `"source_explicit"`: Chương được xác định trực tiếp từ file/thư mục nguồn.
  - `"keyword_classified"`: Được phân loại tự động vào `ktpm-ch01..ch09` dựa trên từ khóa học thuật (kèm `chapter_confidence`: `"high" | "medium" | "low"`).
- **Bảo toàn ảnh gốc song song vector**:
  - `questions[].diagrams[]` trỏ tới ID sơ đồ SVG vẽ lại sắc nét trong `web-data/diagrams/`.
  - `questions[].source_images[]` luôn giữ nguyên ID ảnh PNG/JPG gốc để đối chiếu.

## 4. Ví dụ sử dụng nhanh (TypeScript / JavaScript)

```ts
import subjects from "./subjects.json";
import chapters from "./chapters.json";
import questions from "./questions.json";
import assets from "./assets.json";

const assetById = new Map(assets.map((a) => [a.id, a]));

// Lọc toàn bộ câu hỏi Chương 7 KTPM đã có đáp án xác minh
const ch7Verified = questions.filter(
  (q) => q.chapter_id === "ktpm-ch07" && q.answer_status === "verified_from_source"
);

// Lấy đường dẫn SVG vẽ lại + PNG gốc đi kèm một câu hỏi
const getQuestionMedia = (q: (typeof questions)[number]) => ({
  svgs: q.diagrams.map((id) => assetById.get(id)?.repo_path).filter(Boolean),
  originals: q.source_images.map((id) => assetById.get(id)?.repo_path).filter(Boolean),
});
```

## 5. Lưu ý khi hợp nhất với `claude-knowledge/`

- Mọi `id` đều có tiền tố môn (`ktpm`, `ttud`, `tthcm`, `lichthi`) và loại bảng (`concept-`, `formula-`, `fc-`, `q-`, `exam-`, `lesson-`, `svg-`, `img-`), đảm bảo **không xung đột** khi hợp nhất vào `knowledge-base/`.
- Công thức toán học dùng LaTeX chuẩn không bao dấu `$` trong trường `formulas[].latex` (trình render phía web tự bọc `$$...$$` hoặc KaTeX).
