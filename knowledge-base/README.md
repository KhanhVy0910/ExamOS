# ExamOS knowledge-base

Bản hợp nhất của `claude-knowledge/` (4 môn) và `antigravity-knowledge/` (3 môn và lịch thi), dùng cho ứng dụng. Thư mục này được sinh tự động: hãy sửa ở nguồn rồi chạy lại `merge_kb.py` và `check_kb.py` trong `claude-knowledge/_pipeline/`.

| Môn | `id` | Chương | Câu hỏi | Có đáp án |
|---|---|---|---|---|
| Nhập môn kỹ thuật truyền thông | `ce` | 12 | 504 | 470 |
| Mạng máy tính | `cn` | 6 | 899 | 882 |
| Nhập môn an toàn thông tin | `is` | 9 | 369 | 365 |
| Nguyên lý hệ điều hành | `os` | 6 | 1269 | 1267 |
| Nhập môn Kỹ thuật phần mềm | `ktpm` | 9 | 861 | 854 |
| Thuật toán ứng dụng | `ttud` | 11 | 285 | 205 |
| Tư tưởng Hồ Chí Minh | `tthcm` | 5 | 11 | 11 |

- `data/*.json`: các bảng dữ liệu, mô tả trong [SCHEMA.md](SCHEMA.md).
- `assets/<môn>/`: mọi ảnh được bài học hoặc câu hỏi dùng tới.
- [PHAN-BO-CAU-HOI.md](PHAN-BO-CAU-HOI.md): số câu theo chương và chủ đề.

## Độ tin cậy của đáp án

Hãy hiển thị `answer_status` cho người học:

- `verified_from_source`: nguồn có đáp án, lời giải hoặc hệ thống đã chấm.
- `inferred`: suy luận, hoặc nguồn chỉ là bài làm của sinh viên.
- `not_provided`: chưa có đáp án.
- `generated_key`: câu và đáp án do Claude soạn dựa trên slide, không phải đề của giảng viên.
- `test_cases_only`: bài luyện code, chỉ có 5 test, không có lời giải.
- `no_correct_option`: không phương án nào trong đề đúng, hoặc đề bị thiếu phương án.

`conflict_with_source: true` nghĩa là đáp án dùng ở đây khác đáp án trong tài liệu; đáp án gốc giữ ở `source_answer`.

## Hiệu đính phần của Antigravity

Chỉ áp dụng trong bản hợp nhất, `antigravity-knowledge/` giữ nguyên. Nhật ký từng câu: `data/ag_corrections.json` và trường `merge_notes`.

- 23 câu có phương án dài bị tách đôi do xuống dòng.
- 15 câu LMS sót hoặc sai đáp án so với dòng "The correct answer(s)" trong PDF.
- 15 câu Đúng/Sai thiếu phương án và đáp án.
- 96 câu ở phần 2 của bộ 100 câu ghi là không có đáp án, thực ra đọc được trên ảnh trang; thêm 4 câu bị sót.
- 32 câu lấy đáp án từ câu trùng nguyên văn (`inferred`).
- 6 câu LMS có khóa mâu thuẫn với chính giáo trình hoặc câu khác trong bộ; dùng đáp án khác và giữ khóa cũ ở `source_answer`.
- 6 câu có phương án là hình được dựng lại đủ 4 hình; bỏ chân trang LMS dính vào phương án.
- 5 câu tự luận cuối đề 20231 bị dính vào phương án của câu 100, đã tách ra.
- 4 ảnh chụp đề 20211 lộ họ tên, mã số sinh viên, đã che trong `assets/`. Bản trong `antigravity-knowledge/` chưa che.
- 1 lời giải suy luận về use case được sửa cho khớp đáp án đã chấm của cùng biểu đồ.

## Giải thích câu trắc nghiệm

Câu trắc nghiệm của 5 môn `ce`, `cn`, `is`, `os`, `ktpm` có `explanation` và `option_explanations` do Claude viết (`explanation_origin: "claude"`), kèm `lecture_refs`. Với `ktpm`, `lecture_refs` là số trang của giáo trình IT3180; 12 câu giáo trình không có mục tương ứng thì `lecture_refs` rỗng và `ref_note` ghi rõ. 174 câu trắc nghiệm `ktpm` có đáp án `inferred`, cần giảng viên hoặc người học đối chiếu.

## Đề cuối kỳ An toàn thông tin

- Đáp án của đề 20211 (hệ thống chấm) và 20212 (giảng viên) lấy từ nguồn. Đề 20222 và 20241 chỉ có lựa chọn của người làm bài; đề 20221, đề thi thử 20211 và bộ ôn tập thầy Đức không có đáp án, nên đáp án là `inferred`.
- Các câu có tính toán đã được tính lại bằng máy. Ba câu của đề 20211 (08, 23, 24) dùng đáp án khác hệ thống chấm; lý do ở `provenance.notes`.
- Hai câu của đề 20212 (04, 20) có `accept_any: true`: chọn một trong hai đáp án đều được.

## Thuật toán ứng dụng

- Bài học: bản chi tiết của Antigravity đã được đối chiếu với slide và sửa; mỗi bài có mục "Ghi chú hiệu đính".
- 189 câu trắc nghiệm tự soạn (`content_origin: "generated"`).
- 80 bài luyện code: 33 bài của Antigravity, 47 bài của Claude. Đề, ràng buộc và test ở trường `practice`.
- Khái niệm và thẻ khái niệm được viết lại; bản cũ có nhiều mục bị cắt cụt hoặc tiêu đề không rõ.

## Còn thiếu

- `ktpm`: câu `q-ktpm-q100-p1-059` không chọn được đáp án vì tệp nguồn không in bốn hình; 6 câu tự luận dạng thiết kế (đề 20191, 20211, giữa kỳ 20231) chưa có lời giải.
- Khái niệm, công thức và thẻ của `ktpm`, `tthcm` và công thức của `ttud` không có số trang riêng (`source_refs` rỗng); số trang nằm trong nội dung bài học.
