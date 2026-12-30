# Tổng quan môn học: Kỹ thuật phần mềm (IT3180)

- **Mã môn trong KB**: `ktpm` (Mã học phần HUST: **IT3180** / LMS: **BL-IT4082**)
- **Ngày thi (theo lịch thi)**: **13/01/2027** (T4) — ưu tiên *Cần đánh giá* (tăng cường 09–12/01; tối 12/01 dành trọn).
- **Quy mô tài liệu đã xử lý**: **71 file gốc** (69 PDF + 2 DOCX):
  - **Giáo trình chính**: `03.-Tai-Lieu-Doc-IT3180.pdf` (308 trang, 9 chương, xuất bản 10/2023 — Khoa KHMT, Trường CNTT&TT, ĐHBK Hà Nội).
  - **Bộ bài tập**: `08. Bo Bai Tap.pdf` (111 trang, Chương 2–9, xuất bản 6/2023).
  - **Bài tập LMS theo chương**: `lms-ktpm(tuan-1-2).docx` (38 ảnh chụp màn hình) + **59 file PDF quiz LMS** (Chương 3–9 & Pr01–Pr12, gồm cả `quizktchuong4.pdf` dạng scan).
  - **Đề thi & quiz ôn tập các năm**: 9 file (20191 cuối kỳ, 20211 cuối kỳ, 20221 cuối kỳ kíp 3.1, 20221 thi thử, 20231 giữa kỳ, 20231/20232 tự luận cuối kỳ + lời giải DOCX, quiz 100 câu, quiz cô Mai Anh).

## 1. Sơ đồ chương & tài liệu học tập

```mermaid
flowchart LR
    C1["Ch.1: Tổng quan CNPM"] --> C2["Ch.2: Vòng đời & Mô hình"]
    C2 --> C3["Ch.3: Agile & Scrum"]
    C2 --> C4["Ch.4: Quản lý dự án"]
    C4 --> C5["Ch.5: Quản lý cấu hình & Git"]
    C2 --> C6["Ch.6: Kỹ nghệ yêu cầu (UML UC/AD, DFD, ERD)"]
    C6 --> C7["Ch.7: Thiết kế PM & UI/UX"]
    C7 --> C8["Ch.8: Xây dựng PM & Refactor"]
    C8 --> C9["Ch.9: Kiểm thử & Bảo trì"]
```

*(Ghi chú: Sơ đồ tổng hợp có `origin: "generated_supplement"`.)*

| Chương | Chủ đề chính | Trang giáo trình | Trang Bộ BT | Bài học |
| --- | --- | --- | --- | --- |
| Ch. 1 | Tổng quan về Công nghệ phần mềm | tr. 11–27 | — | [ch01-tong-quan-cnpm.md](ch01-tong-quan-cnpm.md) |
| Ch. 2 | Vòng đời phần mềm & các mô hình phát triển | tr. 28–42 | tr. 9–14 | [ch02-vong-doi-phan-mem.md](ch02-vong-doi-phan-mem.md) |
| Ch. 3 | Phương pháp Agile & Scrum | tr. 43–62 | tr. 15–19 | [ch03-agile-va-scrum.md](ch03-agile-va-scrum.md) |
| Ch. 4 | Quản lý dự án phần mềm & rủi ro | tr. 63–104 | tr. 20–27 | [ch04-quan-ly-du-an.md](ch04-quan-ly-du-an.md) |
| Ch. 5 | Quản lý cấu hình phần mềm & Git | tr. 105–141 | tr. 28–38 | [ch05-quan-ly-cau-hinh-git.md](ch05-quan-ly-cau-hinh-git.md) |
| Ch. 6 | Kỹ nghệ yêu cầu (DFD, State, ERD, UML UC & AD) | tr. 142–186 | tr. 39–48 | [ch06-ky-nghe-yeu-cau.md](ch06-ky-nghe-yeu-cau.md) |
| Ch. 7 | Thiết kế PM (Coupling/Cohesion, Kiến trúc, Class, UI) | tr. 187–250 | tr. 49–79 | [ch07-thiet-ke-phan-mem.md](ch07-thiet-ke-phan-mem.md) |
| Ch. 8 | Xây dựng PM, Phong cách lập trình & Refactoring | tr. 251–279 | tr. 80–89 | [ch08-xay-dung-phan-mem.md](ch08-xay-dung-phan-mem.md) |
| Ch. 9 | Đảm bảo chất lượng, Kiểm thử hộp trắng/đen & Bảo trì | tr. 280–306 | tr. 90–110 | [ch09-dam-bao-chat-luong-kiem-thu.md](ch09-dam-bao-chat-luong-kiem-thu.md) |

## 2. Ngân hàng câu hỏi & bài tập

- **LMS Quizzes (59 file PDF)**: [../questions/lms-quizzes.json](../questions/lms-quizzes.json)
- **Quiz tổng hợp (100 câu + cô Mai Anh)**: [../questions/quiz-collections.json](../questions/quiz-collections.json)
- **Đề thi các năm (20191–20232)**: [../questions/past-exams.json](../questions/past-exams.json)
- **Bộ bài tập thực hành**: [../exercises/bo-bai-tap.md](../exercises/bo-bai-tap.md) & [../questions/exercise-bank.json](../questions/exercise-bank.json)
- **Phân tích đề thi**: [../exams/past-exam-analysis.md](../exams/past-exam-analysis.md)
- **Chỉ mục tổng hợp**: [../questions/question-bank-index.json](../questions/question-bank-index.json)
