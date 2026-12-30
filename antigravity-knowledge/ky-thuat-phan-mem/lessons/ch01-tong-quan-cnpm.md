# Chương 1: Tổng quan về Công nghệ phần mềm

- **ID bài học**: `les-ktpm-ch01`
- **Nguồn**: `input-materials/ky-thuat-phan-mem/lecture-note/03.-Tai-Lieu-Doc-IT3180.pdf` (tr. 11–27)
- **Phương pháp trích xuất**: `direct_text`

---

## 1. Khái niệm và đặc trưng của phần mềm (tr. 11–14)

- **3 thành phần của phần mềm**:
  1. Các **lệnh** (chương trình máy tính) cung cấp chức năng và kết quả mong muốn.
  2. Các **cấu trúc dữ liệu** giúp chương trình thao tác với thông tin.
  3. Các **tài liệu** mô tả thao tác và cách sử dụng chương trình.
- **4 đặc trưng cốt lõi**:
  1. Là hàng hóa **vô hình**.
  2. **Không bị hao mòn** vật lý như phần cứng; chất lượng có xu hướng tốt hơn theo thời gian khi lỗi được phát hiện và vá (lỗi mới sau nâng cấp thường do tính năng mới).
  3. Luôn chứa **lỗi tiềm tàng** (quy mô càng lớn → khả năng chứa lỗi càng cao; người ngoài dễ phát hiện hơn nhà phát triển).
  4. Chức năng có xu hướng **thay đổi** theo nhu cầu thị trường/khách hàng.
- **Phân loại (góc nhìn nhà phát triển)**:
  - **Phần mềm ứng dụng** (*Application Software*): xử lý nghiệp vụ, đóng gói, phần mềm người dùng.
  - **Phần mềm hệ thống** (*System Software*): giao tiếp phần cứng, quản lý tài nguyên (HĐH, driver, trình dịch) — *phân biệt với "hệ thống phần mềm" (software system)*.

---

## 2. Công nghệ phần mềm (Software Engineering) — tr. 14–18

- **Định nghĩa IEEE [1993]**: (1) Áp dụng phương pháp tiếp cận có hệ thống, bài bản và lượng hóa trong phát triển, vận hành và bảo trì phần mềm; (2) Nghiên cứu các phương pháp tiếp cận đó.
- **Pressman [1995]**: Tích hợp các quy trình, phương pháp, công cụ để phát triển phần mềm máy tính.
- **3 lớp thành phần** (tất cả hướng đến **tập trung vào chất lượng — quality focus**):
  1. **Quy trình (*Process*)**: gắn kết các lớp, quản lý thời gian, cột mốc, kiểm soát chất lượng & thay đổi.
  2. **Phương pháp (*Method*)**: kỹ thuật giao tiếp, phân tích, thiết kế, lập trình, kiểm thử, hỗ trợ.
  3. **Công cụ (*Tool*)**: tự động / bán tự động hỗ trợ quy trình và phương pháp.
- **3 pha chính trong CNPM**:
  | Pha | Câu hỏi trọng tâm | Nội dung |
  | --- | --- | --- |
  | **Định nghĩa (*Definition*)** | *What?* (Cái gì?) | Thông tin xử lý, chức năng, hiệu quả, hành vi, giao diện, ràng buộc thiết kế, tiêu chí thẩm định |
  | **Phát triển (*Development*)** | *How?* (Như thế nào?) | Cấu trúc dữ liệu, kiến trúc PM, chi tiết thủ tục, đặc điểm giao diện, cài đặt & kiểm thử |
  | **Hỗ trợ (*Support*)** | Thay đổi sau triển khai | 4 loại: **Sửa chữa** (*Correction*), **Thích ứng** (*Adaptation*), **Cải tiến** (*Enhancement*), **Phòng ngừa** (*Prevention*) |

---

## 3. Đối tượng liên quan, cân bằng tam giác & giảm thiểu rủi ro (tr. 23–27)

- **3 đối tượng của phần mềm** (dễ nhầm trong trắc nghiệm!):
  - **Khách hàng (*Client*)**: đặt hàng, ký hợp đồng pháp lý, cung cấp tài nguyên (tiền/nhân lực/dữ liệu).
  - **Người mua (*Customer*)**: bỏ tiền mua/lựa chọn phần mềm cho tổ chức hoặc cá nhân.
  - **Người sử dụng (*User / End-user*)**: người trực tiếp vận hành phần mềm.
- **Cân bằng 3 yếu tố**: **Tính năng** (*hoạt động như mong đợi*) — **Chi phí** (*dưới ngân sách*) — **Thời gian** (*đúng/trước hạn*). Mọi tính năng thêm vào đều làm tăng chi phí và/hoặc kéo dài thời gian.
- **Kỹ thuật giảm thiểu rủi ro**: nghiên cứu tiền khả thi; tách biệt *yêu cầu* khỏi *thiết kế*; thiết lập mốc (*milestone*) và phát hành (*release*); kiểm thử người dùng & kiểm thử chấp nhận; bàn giao đầy đủ.
- **Phân biệt cấp bậc nghề nghiệp (tr. 21)**: *Programmer* (cài đặt giải thuật) → *Developer* (tạo ứng dụng dùng được, mang lại lợi nhuận) → *Software Engineer* (thiết kế giải pháp, xây dựng hệ thống mở rộng, nắm vững quy trình CNPM).
