# Lịch thi & Kế hoạch ôn thi (HK 2026–2027)

- **Nguồn dữ liệu**: `input-materials/lich-thi/Ke_hoach_on_thi_2026_2027_NGHI_FULL_NGAY_TU_2_1.xlsx` (4 sheet, chỉ có 1 phiên bản)
- **Giai đoạn**: 14/12/2026 – 22/01/2027
- **Mốc nghỉ toàn thời gian để ôn thi**: Từ **02/01/2027** (tăng cường 3 ca/ngày: sáng 08:30–11:30, chiều 14:00–17:00, tối linh hoạt)
- **Dữ liệu có cấu trúc**: [schedule.json](schedule.json)

## 1. Bảng lịch thi tổng hợp (11 mốc thi / 10 môn học)

> Không có thông tin **giờ thi, địa điểm, hình thức thi, thời lượng thi** trong file nguồn; các trường này được giữ `null` trong `schedule.json` để tránh suy đoán.

| STT | Môn học | Kỳ thi | Ngày thi | Ưu tiên | Kế hoạch chuẩn bị | Ghi chú nguồn |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | Nhập môn kỹ thuật truyền thông | Giữa kỳ | **26/12/2026** (T7) | Cực cao | Hoàn thiện đề cương, tự luận 24–25/12; tối 25/12 dành trọn | Đã xác nhận (không còn dự kiến) |
| 2 | Nhật 5 | Cuối kỳ | **05/01/2027** (T3) | Vừa | Ôn nền cuối tháng 12; tăng cường 03–04/01; tối 04/01 | — |
| 3 | Nhập môn kỹ thuật truyền thông | Cuối kỳ | **06/01/2027** (T4) | Cực cao | Học từ 14/12; tiếp tục ôn cuối kỳ đến 05/01 | Lần thi thứ 2 |
| 4 | Mạng máy tính | Cuối kỳ | **07/01/2027** (T5) | Cao | Bắt đầu tuần 21/12; tăng cường 02–04/01; tối 06/01 | — |
| 5 | Thuật toán ứng dụng | Cuối kỳ | **08/01/2027** (T6) | Cực cao | Luyện code từ 14/12; tăng tốc 01–07/01; tối 07/01 | — |
| 6 | Tư tưởng Hồ Chí Minh | Cuối kỳ | **10/01/2027** (CN) | Thấp | Ôn đề cương nhẹ 09/01; tối 09/01 | Giữ ngày thi theo yêu cầu |
| 7 | Nhật ngành | Cuối kỳ | **12/01/2027** (T3) | Vừa | Ôn liên tục 10–11/01; tối 11/01 | Giữ ít nhất 2 ngày liên tục |
| 8 | Kỹ thuật phần mềm | Cuối kỳ | **13/01/2027** (T4) | Cần đánh giá | Xem đề cương cuối tháng 12; tăng cường 09–12/01; tối 12/01 | Môn mới trong lịch thi chính xác |
| 9 | Nguyên lý hệ điều hành | Cuối kỳ | **15/01/2027** (T6) | Cao | Ôn trước nếu có tài liệu; tập trung 14/01; tối 14/01 | — |
| 10 | Quản trị học đại cương | Cuối kỳ | **17/01/2027** (CN) | Thấp | Ôn nhẹ 16/01; tối 16/01 | Giữ ngày thi theo yêu cầu |
| 11 | Nhập môn an toàn thông tin | Cuối kỳ | **22/01/2027** (T6) | Cao | Học nền từ 14/01; tăng cường 18–21/01; tối 21/01 | — |

*(Đã loại: Kinh tế chính trị — theo Quy tắc 9.)*

## 2. Mục tiêu theo tuần

| Giai đoạn | Trọng tâm | Đầu ra cần đạt |
| --- | --- | --- |
| 14–20/12 | Project + khởi động Truyền thông và Thuật toán | Hoàn thành/bàn giao project; phân loại tài liệu Truyền thông; rà soát Thuật toán đến giữa kỳ. |
| 21–27/12 | Thi giữa kỳ Truyền thông + cuối kỳ + Thuật toán + Mạng | Thi giữa kỳ Truyền thông 26/12; luyện code đều; nắm chương đầu Mạng; xem trước Nhật 5. |
| 28/12–04/01 | Truyền thông + Nhật 5 + Mạng + Thuật toán | Từ 02/01 nghỉ full ngày học 3 ca; mỗi tối trước ngày thi dành trọn cho môn thi hôm sau. |
| 05–08/01 | Chuỗi thi Nhật 5, Truyền thông, Mạng, Thuật toán | Tận dụng ca ban ngày sau thi để ôn môn kế tiếp. |
| 09–13/01 | Tư tưởng HCM + Nhật ngành + Kỹ thuật phần mềm | Nhật ngành ôn liên tục 10–11/01; tối 12/01 cho KTPM. |
| 14–17/01 | Hệ điều hành + Quản trị học | Tối 14/01 cho HĐH, tối 16/01 cho Quản trị học. |
| 18–22/01 | An toàn thông tin | Học 3 ca/ngày cho ATTT; tối 21/01 dành trọn. |

## 3. Quy tắc ôn thi chính

1. Ngày mai thi môn nào → **toàn bộ buổi tối hôm nay** ưu tiên đúng môn đó.
2. Không xếp môn khác, project hoặc nhiệm vụ phụ vào buổi tối trước ngày thi.
3. Từ 02/01/2027 nghỉ full ngày: ca sáng 08:30–11:30, ca chiều 14:00–17:00, ca tối linh hoạt.
4. Nhật ngành cần tối thiểu **2 ngày ôn liên tục** (10–11/01).
5. Truyền thông có 2 lần thi: giữa kỳ **26/12/2026** và cuối kỳ **06/01/2027**.
6. Tối T3/T6 trước 02/01 có thể vướng lịch gia sư cũ; lịch lab T5 chỉ ảnh hưởng trước 02/01 nếu còn.
7. Đã loại Kinh tế chính trị; giữ Tư tưởng HCM (10/01) và Quản trị học đại cương (17/01).

## 4. Điểm không nhất quán & dữ liệu thiếu trong file gốc

- **28/12/2026 (R16)**: Vẫn ghi *"Truyền thông 14:00–17:00: luyện giữa kỳ"* dù giữa kỳ đã thi ngày 26/12.
- **Quy tắc 6 (R07)**: Còn nhắc mốc cũ *"30/12"* trong khi Quy tắc 5 khẳng định giữa kỳ 26/12 đã xác nhận.
- **15/12/2026 (R03)**: Cột Ca tối ghi *"project 8h-11h; AI Agent : 11h30-2h"* (có thể ghi nhầm cột).
- **02/01–21/01 (R21–R40)**: Cột Ca chiều ghép cả ca sáng (08:30–11:30) và ca chiều (14:00–17:00).
- **Thông tin thiếu**: Giờ thi, địa điểm/phòng thi, hình thức thi và thời lượng thi không có trong nguồn.
