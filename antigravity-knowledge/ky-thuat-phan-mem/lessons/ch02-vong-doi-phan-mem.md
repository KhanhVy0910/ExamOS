# Chương 2: Vòng đời phần mềm & Các mô hình phát triển

- **ID bài học**: `les-ktpm-ch02`
- **Nguồn**: `input-materials/ky-thuat-phan-mem/lecture-note/03.-Tai-Lieu-Doc-IT3180.pdf` (tr. 28–42)
- **Phương pháp trích xuất**: `direct_text`

---

## 1. Vòng đời phần mềm vs. SDLC (tr. 28–31)

- **Vòng đời phần mềm (*Software Life Cycle*)**: từ lúc phần mềm được hình thành, vận hành, bảo dưỡng đến khi bị loại bỏ không còn sử dụng.
- **Vòng đời phát triển phần mềm (*SDLC*)**: quy trình về chi phí và thời gian mà nhóm phát triển dùng để thiết kế và xây dựng phần mềm; mục tiêu giảm thiểu rủi ro thông qua lập kế hoạch trước.
- **5 giai đoạn chính của SDLC**: Phân tích yêu cầu → Thiết kế → Phát triển / mã hóa → Kiểm thử → Bảo trì. *(Trong mô hình truyền thống hình 2-1 có thêm: Nghiên cứu tiền khả thi, Nghiệm thu & phát hành.)*
- **Chuẩn chất lượng ISO/IEC 9126** (được nhắc tại Hình 2-2, tr. 33).

---

## 2. So sánh các mô hình phát triển phần mềm phổ biến (tr. 36–42)

| Mô hình | Đặc trưng cốt lõi | Ưu điểm | Nhược điểm / Khi nào nên dùng |
| --- | --- | --- | --- |
| **Thác nước (*Waterfall*, Royce 1970)** | Tuần tự, tuyến tính từ trên xuống; đầu ra bước trước là đầu vào bước sau, **không quay lại** | Tách nhiệm vụ rõ, dễ theo dõi tiến độ/chi phí, kiểm soát chất lượng từng bước | Cứng nhắc, phụ thuộc yêu cầu cố định sớm; không hợp dự án thay đổi nhiều |
| **Thác nước cải tiến (*Modified Waterfall*)** | Cho phép **phản hồi/quay lại** giai đoạn trước để sửa đổi/sửa lỗi | Linh hoạt hơn bản gốc | Tốt khi yêu cầu hiểu rõ, thiết kế đơn giản hoặc nâng cấp phiên bản gần giống bản cũ |
| **Mẫu thử (*Prototyping*)** | Xây nhanh bản mẫu để khách hàng góp ý và lặp lại cho đến khi rõ yêu cầu | Làm rõ yêu cầu mơ hồ, phản hồi khách hàng sớm | Giải pháp kỹ thuật bản mẫu có thể chưa tối ưu |
| **Tăng trưởng (*Incremental*)** | Kết hợp tuần tự + lặp; bản cơ bản làm trước, chức năng khác **bồi đắp dần** qua các lần phát hành | Khách hàng có phần mềm dùng sớm, chia nhỏ rủi ro | Cần kiến trúc đủ tốt để tích hợp dần |
| **Phát triển nhanh (*RAD*)** | Bồi đắp từng bước với chu kỳ rất ngắn (**60–90 ngày**), hướng thành phần & tái sử dụng; 5 pha: *Business, Data, Process, App Generation, Test & Turnover* | Ra mắt sản phẩm nhanh, phản hồi sớm | Đòi hỏi nhiều nhóm làm song song & thư viện thành phần sẵn có |
| **Mô hình chữ V (*V-Model*)** | Biến thể của Waterfall: mỗi bước phát triển gắn với 1 bước **kiểm thử tương ứng** | Phát hiện/kiểm tra công việc ở mỗi giai đoạn | Phù hợp dự án yêu cầu ổn định, quy trình kiểm thử định rõ |
| **Xoắn ốc (*Spiral*)** *(bổ sung từ Ch.2/đề thi)* | Phát triển lặp theo vòng xoắn có **đánh giá rủi ro** trong mỗi vòng | Tốt khi rủi ro cao hoặc đội ít kinh nghiệm dự án tương tự | Phức tạp trong quản lý; bản **WINWIN Spiral** bổ sung bước đàm phán đầu mỗi vòng |
| **Agile** | Triết lý linh hoạt kết hợp *Iterative & Incremental*, thích nghi thay đổi | Phản hồi nhanh, tương tác khách hàng liên tục | Chi tiết ở [Chương 3](ch03-agile-va-scrum.md) |

> [!TIP]
> **Câu hỏi trắc nghiệm hay gặp**:
> - *Mô hình nào KHÔNG có khả năng quay lại pha trước?* → Waterfall cổ điển.
> - *Đội phát triển ít kinh nghiệm dự án tương tự / rủi ro cao nên chọn gì?* → **Spiral**.
> - *Chu trình 60–90 ngày, hướng thành phần (component-based)?* → **RAD**.
> - *Ưu điểm chính của V-Model?* → Công việc được **kiểm tra ở mỗi giai đoạn**.
