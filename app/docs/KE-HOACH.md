# Kế hoạch xây web ExamOS

Môn thi có dữ liệu gần nhất là Kỹ thuật truyền thông (06/01), nên phần học, luyện và thi thử làm trước.

## Dữ liệu thực tế
- 7 môn, 61 bài học, 4.198 câu hỏi, 195 bộ đề/bài tập, 1.103 flashcard, 181 công thức, 52 MB ảnh, lịch 11 buổi thi.
- 3.929 câu chưa có độ khó: ước lượng từ lịch sử làm bài của bạn, ghi rõ là "ước lượng"; không tự gán vào Knowledge Base.
- Gần như mọi đề thiếu thời lượng: bạn tự đặt giờ, mặc định theo số câu.
- 1.251 câu có đáp án suy luận, 58 câu chưa có đáp án: hiện nhãn độ tin cậy; câu chưa có đáp án không tính điểm.
- 3 môn chỉ có lịch thi (Nhật 5, Nhật ngành, Quản trị học): vẫn vào lịch và nhiệm vụ, không có bài học.

## Kiến trúc
- Mã nằm trong `app/` (đang trống): React, TypeScript, Vite, Tailwind, shadcn/ui, React Router, Motion, KaTeX, Dexie, Recharts, Lucide. Thêm Mermaid (3 bài có sơ đồ), FullCalendar cho lịch kéo thả, Vitest và Playwright để kiểm thử.
- Chỉ chạy trên máy tính này: bấm đúp một tệp `.bat` là mở web trong trình duyệt. Không đưa lên mạng, không cần Internet khi học.
- Script chỉ đọc `knowledge-base/`, kiểm lược đồ rồi tách câu hỏi theo môn (nặng nhất khoảng 260 KB nén). Ảnh đọc thẳng từ ổ đĩa, chỉ tải khi cần.
- Dữ liệu cá nhân ở IndexedDB, chỉ nối bằng `id`: lượt làm bài, phiên thi, tiến độ, thẻ ôn, ghi chú, kế hoạch, cài đặt. Cập nhật kiến thức không làm mất tiến độ.
- Backup/restore bằng tệp JSON có phiên bản; xem trước rồi mới ghi đè.

## Các bước
1. **Nền:** tài liệu kiến trúc `app/docs/`, script dữ liệu, design system sáng/tối, sidebar, bộ hiển thị Markdown + LaTeX + bảng + code.
2. **Learning Center và Practice Center:** bài học, bộ lọc, chấm từng loại câu, giải thích từng phương án, trang bài giảng, ghi chú. Tự luận tự chấm; bài code hiện 5 test, bạn chạy trên máy.
3. **Exam Mode:** đề thật hoặc đề trộn, đồng hồ, tự lưu khi tải lại trang, chấm điểm, phân tích theo chương.
4. **Revision Center:** flashcard lặp lại ngắt quãng, công thức, trọng tâm, câu từng sai.
5. **Study Planner và Settings:** lịch tháng/tuần/ngày do bạn tự xếp.
   - Bấm vào ô giờ để tạo buổi học; kéo để dời, kéo mép để đổi thời lượng; gắn môn, chương, loại việc, màu; lặp lại theo tuần.
   - 11 buổi thi có sẵn trên lịch; kế hoạch ôn từng ngày trong tệp Excel hiện dạng ghi chú của ngày, vì tệp không ghi giờ cho mọi việc.
   - Cột "Gợi ý" bên cạnh liệt kê chương nên học theo ngày thi và điểm yếu; bạn kéo vào lịch nếu muốn. Ứng dụng không tự xếp giờ.
   - Buổi bị bỏ lỡ quay về cột chờ để bạn xếp lại.
6. **Dashboard và Progress Tracking:** đếm ngược, việc hôm nay, môn ưu tiên, biểu đồ từ dữ liệu làm bài thật.
7. **Hoàn thiện:** backup, co giãn theo cỡ cửa sổ, hiệu năng, tệp `.bat` khởi động, giảm chuyển động khi máy yêu cầu.

Sau bước 3 đã dùng để ôn được. Tôi ước tính cả 7 bước mất khoảng 1–2 giờ làm việc của tôi, phần lớn là kiểm thử.

## Kiểm tra
- Kiểm thử tự động cho chấm điểm, lịch, lặp lại ngắt quãng, backup/restore; chạy thật trên trình duyệt ở nhiều cỡ cửa sổ máy tính, cả giao diện sáng và tối.
- Quét toàn bộ câu hỏi và bài học để tìm công thức hoặc ảnh không hiển thị được.
- Không sửa `knowledge-base/` và tài liệu gốc. Chỉ commit hoặc push khi bạn yêu cầu.

## Đã chốt theo ý bạn
- Bạn tự xếp giờ trên lịch, ứng dụng không hỏi giờ rảnh.
- Chỉ chạy local trên máy tính.
- Tôi làm đúng theo tệp này sau khi bạn duyệt; bản kế hoạch được chép vào `app/docs/KE-HOACH.md` ở bước 1.
