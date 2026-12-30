# Chương 7: Thiết kế phần mềm & Thiết kế giao diện

- **ID bài học**: `les-ktpm-ch07`
- **Nguồn**: `input-materials/ky-thuat-phan-mem/lecture-note/03.-Tai-Lieu-Doc-IT3180.pdf` (tr. 187–250)
- **Phương pháp trích xuất**: `direct_text`

---

## 1. Tổng quan & Chất lượng thiết kế (tr. 187–204)

- **2 giai đoạn (ISO/IEC/IEEE 12207)**:
  - **Thiết kế kiến trúc (*Architectural / Top-level design*)**: cấu trúc tổng thể, giao diện giữa các thành phần, thiết kế CSDL mức cao.
  - **Thiết kế chi tiết (*Detailed / Component-level design*)**: chi tiết lớp/mô-đun, thuật toán, cấu trúc dữ liệu, giao diện đủ để lập trình và kiểm thử.
- **3 khía cạnh thiết kế tốt (Mitch Kapor)**: *Firmness* (ổn định), *Commodity* (tiện nghi), *Delight* (hài lòng).
- **3 đặc điểm thiết kế xấu cần tránh**: *Rigidity* (cứng nhắc), *Fragility* (bất ổn định), *Immobility* (kém linh hoạt/khó tái sử dụng).
- **Các khái niệm cốt lõi**: Trừu tượng hóa (*procedural / data*), Kiến trúc, Mẫu thiết kế (*Design patterns*), Phân tách mối quan tâm (*Separation of concerns*), Mô-đun hóa (*Modularity* — cân bằng số lượng mô-đun để tối ưu chi phí tích hợp), Che giấu thông tin (*Information hiding*), Tái cấu trúc (*Refactoring*), Độc lập chức năng (**High Cohesion & Low Coupling**!).
- **3 lớp phân tích (ECB)**: **Entity** (→ Persistent class) — **Boundary** (→ Interface/UI) — **Control** (logic điều khiển).

---

## 2. Kiểu kiến trúc phần mềm (tr. 207–212)

| Kiểu kiến trúc | Đặc trưng | Ưu / Nhược điểm |
| --- | --- | --- |
| **Data-Centered** | Mọi thành phần chỉ giao tiếp qua 1 kho dữ liệu trung tâm | Độc lập thành phần; *nhược*: kho trung tâm là điểm yếu duy nhất (single point of failure) |
| **Data-Flow (Pipe & Filter)** | Chuỗi các *filter* độc lập biến đổi định dạng dữ liệu | Dễ thêm/thay/tái sử dụng filter; *nhược*: cần định dạng chung giữa các filter kề nhau |
| **Call and Return** | Cây phân cấp hàm/mô-đun chính gọi mô-đun con | Dễ sửa đổi, mở rộng |
| **Layered (Phân lớp)** | Các tầng chồng nhau; tầng dưới phục vụ tầng ngay trên | Dễ thay đổi nội bộ tầng khi giữ nguyên interface; *nhược*: khó gọi vượt tầng, giảm hiệu năng qua nhiều tầng |
| **MVC** (bài tập tr. 216–223) | **Model** (dữ liệu) — **View** (hiển thị) — **Controller** (điều khiển tương tác) | Tách bạch giao diện và nghiệp vụ |

---

## 3. Nguyên lý thiết kế chi tiết — SOLID & Component Cohesion (tr. 213–215)

### SOLID
- **S — Single Responsibility (SRP)**: mỗi lớp chỉ có **một lý do duy nhất** để thay đổi.
- **O — Open/Closed (OCP)**: mở cho **mở rộng**, đóng cho **sửa đổi**.
- **L — Liskov Substitution (LSP)**: đối tượng lớp con có thể thay thế lớp cha mà không gây lỗi.
- **I — Interface Segregation (ISP)**: tách giao diện lớn thành nhiều giao diện nhỏ chuyên biệt.
- **D — Dependency Inversion (DIP)**: mô-đun cấp cao & thấp cùng phụ thuộc vào **abstraction** (trừu tượng), không phụ thuộc trực tiếp vào chi tiết.

### 3 nguyên lý gắn kết Component
- **REP** (*Reuse/Release Equivalence*): tái sử dụng đi cùng phát hành.
- **CCP** (*Common Closure*): các lớp thay đổi cùng lý do/thời điểm nên đặt chung 1 component (SRP ở mức component).
- **CRP** (*Common Reuse*): các lớp thường tái sử dụng cùng nhau nên đặt chung.

## 4. Thiết kế giao diện người dùng (tr. 223–250)
- Quy trình: nghiên cứu người dùng → phác thảo bố cục (*wireframe/sketch*) → bản đơn sắc → bản phối màu (*mockup*) → bản đồ trang (*sitemap*) & luồng người dùng (*user flow*).
- **Quy tắc UI hay thi**: Đặt người dùng làm trung tâm; nhất quán giao diện; giảm tải bộ nhớ cho người dùng; thiết kế luồng duyệt tin bằng mắt và bằng tay (Hình 7-26).
