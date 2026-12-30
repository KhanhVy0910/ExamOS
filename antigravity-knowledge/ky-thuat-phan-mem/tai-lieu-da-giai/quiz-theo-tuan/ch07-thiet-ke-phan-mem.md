# Quiz LMS Chương 7 — Thiết kế phần mềm & Giao diện người dùng (UI/UX)

- **Mã bộ đề:** `exam-ktpm-lms-ch07`
- **Số lượng câu hỏi:** **60 câu**
- **Phân bổ nguồn đáp án:** 60 câu chính thức từ LMS Moodle · 0 câu lời giải AI (gốc không kèm đáp án)
- **Môn học:** Nhập môn Công nghệ phần mềm (IT3180 — HUST)

Tổng hợp 60 câu hỏi trắc nghiệm (bài học 7.1–7.8 và Quiz Kết thúc chương 7). Đã tái tạo **10 sơ đồ SVG** (kiến trúc Cloud phân tầng, UML class, lưới 9 vùng màn hình, Pipes & Filters, mockup thiếu nhất quán, và 4 phương án Composite Pattern), chép lại mã giả câu `ch07-end-003`, và liên kết ảnh chụp màn hình gốc (`dantri.com.vn`, Google).

---

### Câu 1 (`q-ktpm-lms-0701-001`)

Sự quan trọng của thiết kế phần mềm được thể hiển qua sự ảnh hưởng của thiết kế đối với?

- **A.** Độ phức tạp (Complexity) của phần mềm
- **B.** Chất lượng (Quality) của phần mềm
- **C.** Hiệu quả (Efficiency) của phần mềm
- **D.** Sự chính xác (Accuracy) của phần mềm

- **Đáp án:** **B.** Chất lượng (Quality) của phần mềm
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Thiết kế phần mềm là giai đoạn chuyển hóa yêu cầu thành bản vẽ kỹ thuật và có **ảnh hưởng trực tiếp, quyết định nhất đến chất lượng (Quality)** của toàn bộ sản phẩm.

---

### Câu 2 (`q-ktpm-lms-0701-002`)

Thiết kế nên cung cấp một bức tranh hoàn chỉnh của phần mềm. Các mô hình thiết kế thể hiện các nội dung nào của phần mềm?

- **A.** Dữ liệu
- **B.** Tất cả các phương án còn lại
- **C.** Kiến trúc
- **D.** Giao diện

- **Đáp án:** **B.** Tất cả các phương án còn lại
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo Pressman, mô hình thiết kế cung cấp bức tranh toàn diện gồm 4 thành phần: **kiến trúc, dữ liệu, giao diện và thiết kế mức thành phần**.

---

### Câu 3 (`q-ktpm-lms-0701-003`)

Một đặc trưng của thiết kế tốt là?

- **A.** Bao gồm đầy đủ các testcase cho tất cả thành phần phần mềm
- **B.** Cho thấy sự liên kết mạnh giữa các mô-đun
- **C.** Thiết kế được biểu diễn bằng mã nguồn nhằm mục đích mô tả
- **D.** Thực hiện tất cả các yêu cầu rõ ràng chứa trong mô hình phân tích

- **Đáp án:** **D.** Thực hiện tất cả các yêu cầu rõ ràng chứa trong mô hình phân tích
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Một thiết kế tốt trước hết phải **hiện thực đầy đủ tất cả các yêu cầu rõ ràng** trong mô hình phân tích (và đáp ứng cả các yêu cầu ngầm cần thiết). B sai (liên kết phải lỏng), C sai (thiết kế không phải mã nguồn).

---

### Câu 4 (`q-ktpm-lms-0701-004`)

Lựa chọn nào không phải là một nguyên tắc của thiết kế phần mềm?

- **A.** Thiết kế nên được cấu trúc để thích ứng với thay đổi
- **B.** Thiết kế không nên ”phát minh lại bánh xe”
- **C.** Thiết kế chính là lập trình, kết quả thiết kế được biểu diễn bằng mã nguồn
- **D.** Thiết kế nên có thể truy ngược về mô hình phân tích

- **Đáp án:** **C.** Thiết kế chính là lập trình, kết quả thiết kế được biểu diễn bằng mã nguồn
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Thiết kế **không phải là lập trình**. Kết quả thiết kế được biểu diễn bằng mô hình, sơ đồ, đặc tả chứ không phải viết trực tiếp bằng mã nguồn.

---

### Câu 5 (`q-ktpm-lms-0701-005`)

Lựa chọn nào không phải là đặc trưng của một thiết kế tốt?

- **A.** Thiết kế nên cung cấp một bức tranh hoàn chỉnh của phần mềm
- **B.** Thiết kế không nên mô-đun hóa, phần mềm nên được xem xét như một khối tổng thể để đảm bảo nhất quán
- **C.** Thiết kế phải thực hiện tất cả các yêu cầu rõ ràng chứa trong mô hình phân tích
- **D.** Thiết kế phải là một hướng dẫn dễ hiểu, dễ đọc cho lập trình viên, người kiểm thử và người triển khai, vận hành phần mềm

- **Đáp án:** **B.** Thiết kế không nên mô-đun hóa, phần mềm nên được xem xét như một khối tổng thể để đảm bảo nhất quán
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Thiết kế tốt bắt buộc phải **mô-đun hóa (modularization)** để dễ hiểu, dễ kiểm thử, dễ bảo trì và tái sử dụng — không được gom thành một khối nguyên khối (monolith) khó kiểm soát.

---

### Câu 6 (`q-ktpm-lms-0702-001`)

Lựa chọn nào không phải là một phần của các yếu tố thiết kế giao diện (Interface design elements)

- **A.** Đặc tả giao thức bên ngoài đến các hệ thống khác
- **B.** Thông tin về miền ứng dụng của phần mềm được xây dựng
- **C.** Đặc tả tương tác nội bộ giữa các thành phần
- **D.** Các màn hình tương tác của người dùng

- **Đáp án:** **B.** Thông tin về miền ứng dụng của phần mềm được xây dựng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Thiết kế giao diện (Interface Design) gồm 3 khía cạnh: giao diện người dùng (UI), giao diện với hệ thống ngoài (protocol/API), và giao diện nội bộ giữa các thành phần. **Thông tin miền ứng dụng** thuộc phân tích yêu cầu.

---

### Câu 7 (`q-ktpm-lms-0702-002`)

Phát biểu sau phù hợp với lựa chọn nào: ”Cấu trúc hoặc tổ chức của các thành phần phần mềm (mô-đun), cách thức mà các thành phần này tương tác và cấu trúc dữ liệu được các thành phần sử dụng”

- **A.** Che giấu thông tin (Information hiding)
- **B.** Tái cấu trúc (Refactoring)
- **C.** Kiến trúc (Architecture)
- **D.** Mẫu thiết kế (Design patterns)

- **Đáp án:** **C.** Kiến trúc (Architecture)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Đây là định nghĩa chuẩn của **Kiến trúc phần mềm (Software Architecture)** theo Bass/Pressman: cấu trúc các thành phần, cách tương tác và dữ liệu chúng dùng.

---

### Câu 8 (`q-ktpm-lms-0702-003`)

Nhận xét nào là không phù hợp liên quan đến việc phân hoạch mô-đun trong giai đoạn thiết kế chương trình?

- **A.** Trong thiết kế cấu trúc phân tầng, một mô-đun gọi đến mô-đun khác, cần chú ý tới độ sâu ở một giới hạn xác định
- **B.** Số lượng mô-đun không giới hạn, kích thước một mô-đun càng nhỏ càng tốt
- **C.** Số các mô-đun thành phần mà một mô-đun có thể gọi đến phải giới hạn
- **D.** Giao diện giữa các mô-đun phải được đơn giản hóa

- **Đáp án:** **B.** Số lượng mô-đun không giới hạn, kích thước một mô-đun càng nhỏ càng tốt
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Phân hoạch mô-đun quá nhỏ với **số lượng không giới hạn** sẽ làm tăng chi phí giao tiếp, khó quản lý và tăng liên kết (coupling) giữa các mô-đun.

---

### Câu 9 (`q-ktpm-lms-0702-004`)

Thiết kế hướng đối tượng dẫn đến sự liên kết lỏng (low coupling) giữa các đối tượng vì một đối tượng không cần thiết phải biết bất cứ điều gì về cách thức mà một đối tượng khác sẽ cung cấp dịch vụ.

- **A.** Đúng
- **B.** Sai

- **Đáp án:** **A.** Đúng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Đúng.** Trong thiết kế hướng đối tượng (OOP), nhờ **đóng gói (encapsulation)** và trừu tượng hóa, các đối tượng chỉ giao tiếp qua giao diện công khai nên giảm tối đa liên kết (low coupling).

---

### Câu 10 (`q-ktpm-lms-0702-005`)

Thuật ngữ nào mô tả một vấn đề xảy ra hết lần này đến lần khác trong môi trường của chúng ta và sau đó mô tả cốt lõi của giải pháp cho vấn đề đó theo một cách mà bạn có thể sử dụng nó hàng triệu lần mà không bao giờ phải làm lại một việc lần thứ hai?

- **A.** Trừu tượng hóa (Abstraction)
- **B.** Phân tách mối quan tâm (Separation of concerns)
- **C.** Mẫu thiết kế (Design patterns)
- **D.** Mô đun hoá (Modularity)

- **Đáp án:** **C.** Mẫu thiết kế (Design patterns)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Đây là định nghĩa kinh điển của Christopher Alexander về **Mẫu thiết kế (Design Patterns)** — giải pháp tái sử dụng cho những vấn đề thiết kế lặp lại nhiều lần.

---

### Câu 11 (`q-ktpm-lms-0703-001`)

Phát biểu ”Phụ thuộc vào trừu tượng hóa, không phụ thuộc vào thực thi” phù hợp với nguyên lý thiết kế cơ bản nào?

- **A.** Nguyên lý tách biệt giao diện (ISP)
- **B.** Nguyên lý thay thế Liskov (LSP)
- **C.** Nguyên lý mở-đóng (OCP)
- **D.** Nguyên lý tráo đổi phụ thuộc (DIP)

- **Đáp án:** **D.** Nguyên lý tráo đổi phụ thuộc (DIP)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **DIP (Dependency Inversion Principle — Nguyên lý tráo đổi/đảo ngược phụ thuộc)**: mô-đun cấp cao và cấp thấp đều nên **phụ thuộc vào abstraction (interface/abstract class)**, không phụ thuộc trực tiếp vào lớp cài đặt cụ thể.

---

### Câu 12 (`q-ktpm-lms-0703-002`)

Kiểu kiến trúc nào hỗ trợ tốt nhất cho sự thay đổi trong thuật toán (cách thực hiện tính toán)?

- **A.** Data abstraction
- **B.** Data store or repository
- **C.** Call and return
- **D.** Pipes & filters

- **Đáp án:** **D.** Pipes & filters
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Kiến trúc **Pipes & Filters** chia xử lý thành các bộ lọc độc lập nối qua đường ống dữ liệu; có thể dễ dàng **thay thế, sắp xếp lại hoặc thêm bước thuật toán mới** mà không ảnh hưởng bộ lọc khác.

---

### Câu 13 (`q-ktpm-lms-0703-003`)

Mỗi kiểu kiến trúc hay phong cách kiến trúc bao gồm?

- **A.** Một tập hợp các thành phần
- **B.** Các ràng buộc và các mô hình ngữ nghĩa
- **C.** Tất cả các phương án còn lại
- **D.** Một tập hợp các kết nối

- **Đáp án:** **C.** Tất cả các phương án còn lại
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Một phong cách kiến trúc (Architectural Style) gồm đủ: tập thành phần (**components**), tập kết nối (**connectors**), các **ràng buộc** và mô hình **ngữ nghĩa**.

---

### Câu 14 (`q-ktpm-lms-0703-004`)

Mô tả về việc chỉ ra chi tiết và đầy đủ về thành phần, tạo điều kiện xây dựng phần mềm trong pha sau, được gọi là?

- **A.** Thiết kế hệ thống
- **B.** Thiết kế mức thành phần
- **C.** Thiết kế kiến trúc
- **D.** Thiết kế hướng đối tượng

- **Đáp án:** **B.** Thiết kế mức thành phần
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Thiết kế mức thành phần (Component-level Design)** mô tả chi tiết cấu trúc dữ liệu nội bộ, thuật toán và giao diện của từng thành phần để lập trình viên cài đặt trực tiếp.

---

### Câu 15 (`q-ktpm-lms-0703-005`)

Hình sau minh họa các thành phần của một hệ thống phần mềm được phát triển và triển khai trên nền tảng điện toán đám mây (cloud computing). Hãy xác định kiểu kiến trúc phù hợp?

![](../diagrams/svg-ktpm-lms-ch07-cloud-layers.svg)

- **A.** Data-Centered Architecture
- **B.** Data-Flow Architecture
- **C.** Layered Architecture
- **D.** Call and Return Architecture

- **Đáp án:** **C.** Layered Architecture
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Bốn tầng xếp chồng theo thứ tự trừu tượng từ dưới lên (`IaaS → PaaS → SaaS → Business process`), mỗi tầng cung cấp dịch vụ cho tầng ngay trên nó. Đây là **Kiến trúc phân tầng (Layered Architecture)**.

---

### Câu 16 (`q-ktpm-lms-0704-001`)

Lựa chọn nào không được ngụ ý bởi sơ đồ lớp minh họa dưới đây?

![](../diagrams/svg-ktpm-lms-ch07-class-teacher-course.svg)

- **A.** Một số giáo viên có thể dạy ba khóa học
- **B.** Một giáo viên chỉ dạy hai khóa học
- **C.** Một số giáo viên có thể không dạy bất kỳ khóa học nào
- **D.** Mỗi khóa học được giảng dạy bởi chính xác hai giáo viên

- **Đáp án:** **B.** Một giáo viên chỉ dạy hai khóa học
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Đọc bội số trên sơ đồ UML:
  - `2` đặt phía **`Teacher`** → mỗi `Course` do **chính xác 2 `Teacher`** dạy (D đúng).
  - `0..3` đặt phía **`Course`** → mỗi `Teacher` dạy từ **0 đến 3 `Course`** (A và C đều đúng).
  - Do đó phát biểu **B ("Một giáo viên chỉ dạy hai khóa học")** là **SAI / không được ngụ ý**!

---

### Câu 17 (`q-ktpm-lms-0704-002`)

Trong thiết kế dữ liệu theo mô hình dữ liệu quan hệ khi gặp quan hệ nhiều - nhiều, giải pháp thường thực hiện là?

- **A.** Tách thành hai quan hệ một - nhiều và nhiều - một
- **B.** Giữ nguyên không cần thay đổi
- **C.** Xoá đi một quan hệ
- **D.** Gộp hai tập thực thể thành một tập thực thể

- **Đáp án:** **A.** Tách thành hai quan hệ một - nhiều và nhiều - một
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong mô hình dữ liệu quan hệ (RDBMS), không thể cài đặt trực tiếp quan hệ nhiều–nhiều ($N:M$); ta **tách thành 1 bảng trung gian (associative table)** tạo ra **2 quan hệ $1:N$ và $N:1$**.

---

### Câu 18 (`q-ktpm-lms-0704-003`)

Để biểu diễn các quan hệ vật lý giữa phần mềm và các thành phần phần cứng trong một hệ thống bạn sẽ dụng sơ đồ nào của UML?

- **A.** Sơ đồ trạng thái (State Diagram)
- **B.** Sơ đồ lớp (Class Diagram)
- **C.** Sơ đồ hoạt động (Activity Diagram)
- **D.** Sơ đồ triển khai (Deployment Diagram)

- **Đáp án:** **D.** Sơ đồ triển khai (Deployment Diagram)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Sơ đồ triển khai (Deployment Diagram)** biểu diễn ánh xạ vật lý giữa các thành phần phần mềm (artifacts) và các nút phần cứng (nodes, servers, devices).

---

### Câu 19 (`q-ktpm-lms-0704-004`)

Liên kết (Coupling) là một chỉ báo chất lượng cho biết mức độ một mô-đun ...?

- **A.** Tập trung vào một nhiệm vụ duy nhất
- **B.** Có thể được xây dựng một cách vững chắc
- **C.** Kết nối với mô-đun khác và môi trường bên ngoài
- **D.** Có thể hoàn thành chức năng của nó trong một cách thức phù hợp về thời gian

- **Đáp án:** **C.** Kết nối với mô-đun khác và môi trường bên ngoài
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Coupling (liên kết)** đo mức độ **phụ thuộc/kết nối giữa một mô-đun với các mô-đun khác và môi trường ngoài** (A là định nghĩa của *Cohesion*). Thiết kế tốt luôn hướng tới **Low Coupling, High Cohesion**.

---

### Câu 20 (`q-ktpm-lms-0704-005`)

Hai lớp B và C có quan hệ như trong hình minh họa. Phát biểu nào là đúng về mối quan hệ giữa hai lớp này?

![](../diagrams/svg-ktpm-lms-ch07-class-agg-bc.svg)

- **A.** Khi lớp B bị hủy, lớp C được tham chiếu cũng bị hủy
- **B.** Khi một đối tượng của lớp B bị hủy, các đối tượng được tham chiếu của lớp C cũng bị hủy
- **C.** Một đối tượng của lớp B chứa các tham chiếu đến hai đối tượng của lớp C
- **D.** Lớp B chứa một tham chiếu đến hai lớp kiểu C

- **Đáp án:** **C.** Một đối tượng của lớp B chứa các tham chiếu đến hai đối tượng của lớp C
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Hình thoi **rỗng (`◇`)** phía `B` là quan hệ **kết tập (Aggregation)** — quan hệ chứa lỏng lẻo (*has-a*), nên khi `B` bị hủy, `C` **không nhất thiết bị hủy theo** (A, B sai). Bội số **`2`** ở phía `C` nghĩa là **mỗi đối tượng `B` chứa tham chiếu tới 2 đối tượng `C`**.

---

### Câu 21 (`q-ktpm-lms-0705-001`)

Tìm cụm từ điền vào chỗ trống: ”..... có thể có nhiều dạng nhưng luôn hoàn thành hai nhiệm vụ cơ bản : truyền đạt thông tin từ hệ tương tác tới người dùng, và truyền đạt thông tin từ người dùng đến hệ tương tác.”

- **A.** Quy trình thiết kế giao diện
- **B.** Nguyên tắc thiết kế giao diện
- **C.** Công cụ hỗ trợ thiết kế giao diện
- **D.** Giao diện người dùng

- **Đáp án:** **D.** Giao diện người dùng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Giao diện người dùng (UI)** có 2 nhiệm vụ cơ bản nhất: hiển thị/truyền thông tin từ hệ thống tới người dùng và tiếp nhận thao tác/dữ liệu từ người dùng gửi vào hệ thống.

---

### Câu 22 (`q-ktpm-lms-0705-002`)

Mệnh đề nào sau đây không đúng với quy trình thiết kế giao diện ?

- **A.** Tạo mẫu thử là một bước của quy trình thiết kế giao diện
- **B.** Hệ tương tác là trung tâm trong các hoạt động của quy trình thiết kế giao diện
- **C.** Quy trình thiết kế giao diện là quy trình lặp
- **D.** Xác định bối cảnh và yêu cầu sử dụng là một bước của quy trình thiết kế giao diện

- **Đáp án:** **B.** Hệ tương tác là trung tâm trong các hoạt động của quy trình thiết kế giao diện
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Quy trình thiết kế UI hiện đại lấy **người dùng làm trung tâm (User-Centered Design)**, **không phải** lấy "hệ tương tác" (máy móc/phần mềm) làm trung tâm.

---

### Câu 23 (`q-ktpm-lms-0705-003`)

Đâu không phải là một đặc tính mong muốn của giao diện ?

- **A.** Trải nghiệm người dùng
- **B.** Tính dùng được
- **C.** Tính bí mật
- **D.** Tính dễ truy cập

- **Đáp án:** **C.** Tính bí mật
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Các đặc tính mong muốn của UI là **tính dùng được (usability)**, **trải nghiệm người dùng (UX)** và **tính dễ tiếp cận (accessibility)**. **Tính bí mật (confidentiality)** là thuộc tính bảo mật hệ thống.

---

### Câu 24 (`q-ktpm-lms-0705-004`)

Đâu không phải là một thành phần của đặc tả giao diện người dùng ?

- **A.** Đặc tính, hành vi, mối quan hệ giữa các nhiệm vụ và hệ thống
- **B.** Phần tử giao diện biểu diễn nhiệm vụ và hệ thống
- **C.** Mục tiêu khả năng sử dụng chi tiết theo nhiệm vụ cụ thể
- **D.** Phương thức biểu diễn các phần tử giao diện

- **Đáp án:** **C.** Mục tiêu khả năng sử dụng chi tiết theo nhiệm vụ cụ thể
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Mục tiêu khả năng sử dụng chi tiết theo nhiệm vụ** thuộc về **đặc tả tương tác người dùng** / yêu cầu tính dùng được, không phải thành phần cấu trúc của đặc tả giao diện người dùng (UI widgets/layout).

---

### Câu 25 (`q-ktpm-lms-0705-005`)

Đâu không phải là một thành phần của đặc tả tương tác người dùng ?

- **A.** Kiến trúc thông tin
- **B.** Phần tử giao diện biểu diễn nhiệm vụ và hệ thống
- **C.** Thiết kế quy trình làm việc của người dùng
- **D.** Mục tiêu khả năng sử dụng chi tiết theo nhiệm vụ cụ thể

- **Đáp án:** **B.** Phần tử giao diện biểu diễn nhiệm vụ và hệ thống
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Ngược lại với câu trên: **phần tử giao diện biểu diễn nhiệm vụ và hệ thống** (nút bấm, form…) thuộc về **đặc tả giao diện người dùng**, không thuộc đặc tả tương tác (IA, user flow, usability goals).

---

### Câu 26 (`q-ktpm-lms-0706-001`)

Đâu không phải là một thành phần của bản mô tả bối cảnh sử dụng ?

- **A.** Môi trường kỹ thuật (phần cứng, phần mềm và thiết bị)
- **B.** Mục tiêu và đặc điểm của nhiệm vụ
- **C.** Tiêu chuẩn, hướng dẫn, kiến thức về công thái học và giao diện người dùng
- **D.** Đặc điểm của người dùng

- **Đáp án:** **C.** Tiêu chuẩn, hướng dẫn, kiến thức về công thái học và giao diện người dùng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Bản mô tả **bối cảnh sử dụng (Context of Use)** gồm: đặc điểm người dùng, mục tiêu/đặc điểm nhiệm vụ và môi trường kỹ thuật/vật lý/xã hội. **Tiêu chuẩn và kiến thức công thái học** là một loại *yêu cầu/nguồn ràng buộc riêng*.

---

### Câu 27 (`q-ktpm-lms-0706-002`)

Đâu không phải là yêu cầu người dùng về giao diện?

- **A.** Yêu cầu và mục tiêu về tính dùng được
- **B.** Yêu cầu xuất phát từ nhu cầu của người dùng và bối cảnh sử dụng
- **C.** Yêu cầu về an toàn thông tin
- **D.** Yêu cầu của tổ chức / cộng đồng, có ảnh hưởng trực tiếp đến người dùng

- **Đáp án:** **C.** Yêu cầu về an toàn thông tin
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Yêu cầu an toàn thông tin (security)** thuộc nhóm yêu cầu phi chức năng hệ thống/bảo mật, không nằm trong phân loại 4 nhóm yêu cầu người dùng về giao diện (theo bài giảng UI IT3180).

---

### Câu 28 (`q-ktpm-lms-0706-003`)

Yêu cầu sau đây thuộc loại nào: Nhân viên quản lý có thể xuất báo cáo thống kê theo tháng một cách nhanh chóng theo các tiêu chí sau: Về thời gian: Trung bình, thời gian cần thiết để xuất báo cáo không được vượt quá 1 phút. Về số hành động tương tác cần thực hiện: Quá trình xuất báo cáo sẽ được hoàn thành trong vòng 3 lần nhấp chuột.

- **A.** Yêu cầu và mục tiêu về tính dùng được
- **B.** Yêu cầu xuất phát từ nhu cầu của người dùng và bối cảnh sử dụng
- **C.** Yêu cầu phát sinh từ các tiêu chuẩn, hướng dẫn, kiến thức về công thái học và giao diện người dùng
- **D.** Yêu cầu của tổ chức / cộng đồng, có ảnh hưởng trực tiếp đến người dùng

- **Đáp án:** **A.** Yêu cầu và mục tiêu về tính dùng được
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Các chỉ số **định lượng** như *"thời gian ≤ 1 phút"* và *"tối đa 3 lần nhấp chuột"* chính là **yêu cầu và mục tiêu về tính dùng được (Usability Requirements & Goals)**.

---

### Câu 29 (`q-ktpm-lms-0706-004`)

Báo cáo về nhu cầu của từng nhóm người dùng liên quan đến các khía cạnh nhận thức, sinh lý, xã hội là một thành phần của:

- **A.** Bản mô tả bối cảnh sử dụng
- **B.** Báo cáo về nhu cầu người dùng
- **C.** Hồ sơ người dùng
- **D.** Bản mô tả yêu cầu xuất phát từ nhu cầu của người dùng và bối cảnh sử dụng

- **Đáp án:** **B.** Báo cáo về nhu cầu người dùng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Phân tích nhu cầu từng nhóm người dùng xét trên khía cạnh nhận thức, sinh lý và xã hội nằm trong **Báo cáo về nhu cầu người dùng (User Needs Report)**.

---

### Câu 30 (`q-ktpm-lms-0706-005`)

Mô tả sau đây thuộc loại nào: Sinh viên: Thông tin chung: - Độ tuổi: 18-22 - Trình độ văn hóa: tốt nghiệp trung học phổ thông - Hiện đang theo học tại các trường đại học tại Hà Nội, và có làm thêm (bán thời gian). Vai trò: - Người thực hiện công việc Mục đích / mục tiêu tương tác: - Được nhắc nhở thời hạn hoàn thành các bài tập, bài kiểm tra - Theo dõi lịch học - Tìm kiếm giải pháp hỗ trợ cân bằng trách nhiệm học tập với các hoạt động xã hội và lợi ích cá nhân.

- **A.** Báo cáo về nhu cầu người dùng
- **B.** Bản mô tả bối cảnh sử dụng
- **C.** Bản mô tả yêu cầu xuất phát từ nhu cầu của người dùng và bối cảnh sử dụng
- **D.** Hồ sơ người dùng

- **Đáp án:** **D.** Hồ sơ người dùng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Đoạn mô tả chi tiết nhân khẩu học (tuổi, học vấn, công việc), vai trò và mục tiêu tương tác của một nhóm người dùng ("Sinh viên") là một **Hồ sơ người dùng (User Profile / Persona)**.

---

### Câu 31 (`q-ktpm-lms-0707-001`)

Quan sát màn hình giao diện trang web dantri.com.vn dưới đây. Các nội dung được khoanh đỏ trong hình thuộc loại nào ?

![](../../assets/img-ktpm-lms-0707-p001-01.png)

- **A.** Nội dung một chiều
- **B.** Lưới thông tin
- **C.** Kiến trúc thông tin
- **D.** Nội dung tương tác

- **Đáp án:** **A.** Nội dung một chiều
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trên ảnh chụp màn hình `dantri.com.vn`, các vùng khoanh đỏ gồm **logo, đoạn text thông báo và ảnh/tiêu đề bài viết** — đây đều là các phần tử chỉ hiển thị để đọc, gọi là **Nội dung một chiều** (khác với *nội dung tương tác* như nút Đăng ký, thanh tìm kiếm).

---

### Câu 32 (`q-ktpm-lms-0707-002`)

Quan sát màn hình giao diện đăng ký tài khoản Google dưới đây. Các phần tử giao diện được khoanh đỏ trong hình thuộc loại nào ?

![](../../assets/img-ktpm-lms-0707-p002-01.png)

- **A.** Tiêu đề
- **B.** Nút bấm
- **C.** Ô nhập liệu
- **D.** Nhãn văn bản

- **Đáp án:** **C.** Ô nhập liệu
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Vùng khoanh đỏ trên màn hình tạo tài khoản Google bao gồm hai trường `First name` và `Surname (optional)` — là các **Ô nhập liệu (Text Input Fields)**.

---

### Câu 33 (`q-ktpm-lms-0707-003`)

Cô A. cần thiết kế một cửa sổ thông báo có kích thước tuân thủ tỉ lệ vàng. Tỉ lệ kích thước của cửa số đó là:

- **A.** (1:1.732)
- **B.** (1:2)
- **C.** (1:1.618)
- **D.** (1:1)

- **Đáp án:** **C.** (1:1.618)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Tỉ lệ vàng (Golden Ratio)** là $\varphi \approx 1.618$ → tỉ lệ kích thước chuẩn **`1 : 1.618`**.

---

### Câu 34 (`q-ktpm-lms-0707-004`)

Loại mẫu thử nào sau đây được tạo lập với mục đích định hình bố cục màn hình giao diện?

- **A.** Bản phác thảo
- **B.** Lưới thông tin
- **C.** Bản phối máu
- **D.** Bản đơn sắc

- **Đáp án:** **A.** Bản phác thảo
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong quy trình tạo mẫu thử UI, **bản phác thảo (sketch / low-fi wireframe)** được dựng sớm nhằm nhanh chóng **định hình bố cục màn hình** trước khi chi tiết hóa.

---

### Câu 35 (`q-ktpm-lms-0707-005`)

Loại mẫu thử nào sau đây được tạo lập với mục đích phối màu cho các thành phần đơn sắc?

- **A.** Bản phác thảo
- **B.** Bản đơn sắc
- **C.** Bản phối máu
- **D.** Lưới thông tin

- **Đáp án:** **C.** Bản phối máu
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Sau bản phác thảo và bản đơn sắc (greyscale wireframe), bước **bản phối màu (mock-up màu)** *(gõ sai thành "phối máu" trên LMS)* dùng để gán bảng màu, phông chữ và nhận diện thị giác.

---

### Câu 36 (`q-ktpm-lms-0708-001`)

Đâu là mô tả đúng nhất cho luồng người dùng (user flows)?

- **A.** Biểu diễn lộ trình của một cá nhân cụ thể thông qua thiết kế hiện có.
- **B.** Biểu diễn trình tự tương tác người dùng cần thực hiện để hoàn thành một nhiệm vụ hoặc mục tiêu cụ thể trong hệ thống
- **C.** Biểu diễn tất cả các điều hướng được phép thực hiện giữa các màn hình của ứng dụng
- **D.** Biểu diễn một nhóm các thông tin bị hiện thị trên vài màn hình khác nhau

- **Đáp án:** **A.** Biểu diễn lộ trình của một cá nhân cụ thể thông qua thiết kế hiện có.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo bài giảng thiết kế điều hướng IT3180, **luồng người dùng (user flow)** mô tả lộ trình di chuyển của một người dùng cụ thể đi qua thiết kế hiện có để hoàn tất tác vụ.

---

### Câu 37 (`q-ktpm-lms-0708-002`)

Đâu là mô tả đúng nhất cho cơ chế hỗ trợ định vị khi người dùng tương tác?

- **A.** Có cơ chế giúp người dùng xác định được vị trí màn hình hiện tại và quan hệ với các màn hình khác
- **B.** Có cơ chế để có thể thay đổi, hủy bỏ thao tác điều hướng trước đó
- **C.** Có dịch vụ tìm kiếm nội dung
- **D.** Có cơ chế liên kết đến các màn hình có liên quan theo quy trình nghiệp vụ

- **Đáp án:** **A.** Có cơ chế giúp người dùng xác định được vị trí màn hình hiện tại và quan hệ với các màn hình khác
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Hỗ trợ định vị (Orientation / Wayfinding)** giúp người dùng trả lời câu hỏi *"Tôi đang ở đâu?"* và *"Màn hình này liên hệ thế nào với các màn hình khác?"* (vd. breadcrumb, highlight menu đang chọn).

---

### Câu 38 (`q-ktpm-lms-0708-003`)

Phần bôi đỏ trong hình dưới đây tương ứng với hình thức hỗ trợ tương tác nào ?

![](../../assets/img-ktpm-lms-0708-p002-01.png)

- **A.** Chỉ dẫn
- **B.** Định vị
- **C.** Trợ giúp
- **D.** Liên kết thông tin

- **Đáp án:** **A.** Chỉ dẫn
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Dòng chữ mờ `Search Google or type a URL` (placeholder) trong thanh tìm kiếm là một **chỉ dẫn (cue / prompt / hint)** gợi ý người dùng cần nhập gì vào ô.

---

### Câu 39 (`q-ktpm-lms-0708-004`)

Cho bố cục màn hình như sau. Vùng nào trên màn hình dễ tìm thấy thông tin nhất và dễ truy cập nhất?

![](../diagrams/svg-ktpm-lms-ch07-screen-layout-grid.svg)

- **A.** 4, 5, 6
- **B.** 1, 2, 3
- **C.** 2, 5, 8
- **D.** 5

- **Đáp án:** **D.** 5
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong bố cục lưới 9 vùng trên màn hình, **vùng số `5` (khu vực trung tâm)** là nơi mắt người dùng hội tụ tự nhiên nhất, có diện tích lớn nhất và dễ tìm thấy thông tin chính nhất.

---

### Câu 40 (`q-ktpm-lms-0708-005`)

Đâu là mô tả đúng nhất cho thứ tự duyệt tin bằng mắt của con người ?

- **A.** Trái - phải, trên - dưới, ngược chiều kim đồng hồ
- **B.** Trên - dưới, trái - phải, theo chiều kim đồng hồ
- **C.** Trên - dưới, trái - phải, ngược chiều kim đồng hồ
- **D.** Trái - phải, trên - dưới, theo chiều kim đồng hồ

- **Đáp án:** **D.** Trái - phải, trên - dưới, theo chiều kim đồng hồ
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Đối với người dùng đọc ngôn ngữ phương Tây/tiếng Việt, thứ tự quét/duyệt tin tự nhiên bằng mắt là **từ trái sang phải, từ trên xuống dưới, theo chiều kim đồng hồ**.

---

### Câu 41 (`q-ktpm-lms-ch07-end-001`)

Khảo sát một hệ thống thương mại điện tử, trong đó chức năng đặt hàng mới được gửi đến xử lý dưới dạng một thông điệp. Các đơn hàng được mã hóa để ngăn chặn những kẻ nghe trộm theo dõi đơn đặt hàng của khách hàng. Đơn hàng cũng chứa thông tin xác thực dưới dạng chứng chỉ số để đảm bảo rằng các đơn hàng chỉ được đặt bởi những khách hàng đáng tin cậy. Ngoài ra các đơn hàng trùng lặp (có thể do khách hàng vô tình nhấp vào nút ’Đặt hàng ngay’ nhiều lần) cũng cần xử lý loại bỏ. Chức năng này được thiết kế như hình minh họa dưới đây. Hãy xác định kiểu kiến trúc phù hợp?

![](../diagrams/svg-ktpm-lms-ch07-pipe-filter-order.svg)

- **A.** Data-Centered Architecture
- **B.** Layered systems
- **C.** Call and Return
- **D.** Pipes and filters

- **Đáp án:** **D.** Pipes and filters
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Đơn hàng đi lần lượt qua chuỗi bộ xử lý độc lập `Decrypt → Authenticate → De-Dup` để trở thành `Clean Order`. Đây là mẫu kiến trúc kinh điển **Pipes and Filters** (Đường ống và Bộ lọc).

---

### Câu 42 (`q-ktpm-lms-ch07-end-002`)

Đâu không phải là yêu cầu người dùng về giao diện?

- **A.** Yêu cầu của tổ chức / cộng đồng, có ảnh hưởng trực tiếp đến người dùng
- **B.** Yêu cầu và mục tiêu về tính dùng được
- **C.** Yêu cầu xuất phát từ nhu cầu của người dùng và bối cảnh sử dụng
- **D.** Yêu cầu về an toàn thông tin

- **Đáp án:** **D.** Yêu cầu về an toàn thông tin
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0706-002`: **yêu cầu về an toàn thông tin** không thuộc nhóm yêu cầu người dùng về giao diện.

---

### Câu 43 (`q-ktpm-lms-ch07-end-003`)

Đây là một đoạn giả mã thiết kế thuật toán xử lý cấu hình hiển thị trên một trang web thương mại điện tử. Hãy lựa chọn phương án cải thiện thiết kế thuật toán mà không làm thay đổi hành vi của nó.

```text
Procedure setProductDisplayType(type)
    If type equals "compact" Then
        Set maxDescriptionLength to 140
        Set numSimilarProductsToShow to 2
        Set numReviewsToShow to 1
    Else If type equals "detailed" Then
        Set maxDescriptionLength to 500
        Set numSimilarProductsToShow to 5
        Set numReviewsToShow to 7
    End If
End Procedure
```

- **A.** Các giá trị hằng chuyển thành các giá trị tham số được truyền vào khi gọi phương thức
- **B.** Thay thế các chuỗi được mã hóa cứng ’compact’ và ’detailed’ bằng các hằng chuỗi hoặc dưới dạng enum
- **C.** Đóng gói 3 giá trị được truyền cho các thuộc tính maxDescriptionLength, numSimilarProductsToShow và numReviewsToShow thành lớp ProductDisplayType
- **D.** Sử dụng cấu trúc switch thay cho if else

- **Đáp án:** **C.** Đóng gói 3 giá trị được truyền cho các thuộc tính maxDescriptionLength, numSimilarProductsToShow và numReviewsToShow thành lớp ProductDisplayType
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Ba thuộc tính `maxDescriptionLength`, `numSimilarProductsToShow`, `numReviewsToShow` luôn đi cùng nhau thành một cấu hình cho mỗi chế độ hiển thị (`compact`/`detailed`). **Đóng gói 3 giá trị này thành một lớp/đối tượng cấu hình `ProductDisplayType`** giúp loại bỏ mã điều kiện lặp, dễ mở rộng kiểu hiển thị mới mà giữ nguyên hành vi (Data Clump / Replace Type Code with Class).

---

### Câu 44 (`q-ktpm-lms-ch07-end-004`)

Phương án mô tả phù hợp cho một thành phần phần mềm?

- **A.** Tất cả các lựa chọn còn lại đều đúng.
- **B.** Theo góc nhìn hướng đối tượng, một thành phần bao gồm logic xử lý, cấu trúc dữ liệu bên trong cần thiết để triển khai logic đó và một giao diện cho phép thành phần được gọi và dữ liệu được truyền đến nó.
- **C.** Một phần có tính mô-đun, có thể triển khai và thay thế của một hệ thống. Nó đóng gói việc thực thi và đưa ra một tập các giao diện.
- **D.** Theo góc nhìn quy ước, một thành phần bao gồm một tập các lớp cộng tác.

- **Đáp án:** **C.** Một phần có tính mô-đun, có thể triển khai và thay thế của một hệ thống. Nó đóng gói việc thực thi và đưa ra một tập các giao diện.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo định nghĩa UML, một **thành phần phần mềm (Software Component)** là một phần **có tính mô-đun, có thể triển khai và thay thế độc lập**, đóng gói cài đặt bên trong và công khai tập giao diện.

---

### Câu 45 (`q-ktpm-lms-ch07-end-005`)

Phát biểu ”Một mô đun (thành phần) nên được mở cho sự mở rộng nhưng nên đóng cho các thay đổi” phù hợp với nguyên lý thiết kế nào?

- **A.** Nguyên lý mở-đóng (OCP)
- **B.** Nguyên lý tráo đổi phụ thuộc (DIP)
- **C.** Nguyên lý đóng chung (CCP)
- **D.** Nguyên lý tái sử dụng chung (CRP)

- **Đáp án:** **A.** Nguyên lý mở-đóng (OCP)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Phát biểu *"open for extension, closed for modification"* chính là **Nguyên lý Mở–Đóng (OCP — Open/Closed Principle)** trong bộ nguyên lý SOLID.

---

### Câu 46 (`q-ktpm-lms-ch07-end-006`)

Trong thiết kế dữ liệu, kết quả thiết kế có thể được biểu diễn ở mức trừu tượng nào?

- **A.** Tất cả các lựa chọn còn lại đều đúng
- **B.** Mô hình dữ liệu logic
- **C.** Mô hình dữ liệu vật lý
- **D.** Mô hình dữ liệu quan niệm

- **Đáp án:** **A.** Tất cả các lựa chọn còn lại đều đúng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Thiết kế dữ liệu luôn được biểu diễn ở **3 mức trừu tượng**: **quan niệm (Conceptual / ERD)** → **logic (Logical / Relational Schema)** → **vật lý (Physical / SQL, Index, Storage)**.

---

### Câu 47 (`q-ktpm-lms-ch07-end-007`)

Giả sử bạn cần thiết kế một hệ thống quản lý tệp tin đơn giản. Hai thành phần chính cần quản lý trong thiết kế là các tập tin và thư mục. Thư mục có thể chứa 0 hoặc nhiều tập tin hoặc thư mục con khác. Các thư mục và tệp tin cần được xử lý một cách thống nhất, ví dụ: cả hai đều có tên và cung cấp các thao tác để truyền nội dung vào (streamIn) và ra (streamOut) cũng như liệt kê các phần tử con (listChildren). Lựa chọn nào là thiết kế phù hơp với mô tả trên?

**Các phương án sơ đồ lớp UML:**

- **Hình (1):** Chỉ `File` kế thừa `Node`; `Directory` kết tập `File`
  ![](../diagrams/svg-ktpm-lms-ch07-file-opt-1.svg)
- **Hình (2):** **Composite Pattern:** cả `Directory` và `File` đều kế thừa `Node`; `Directory` (`0..1`) chứa hợp thành (composition `◆—— *`) `Node`
  ![](../diagrams/svg-ktpm-lms-ch07-file-opt-2.svg)
- **Hình (3):** Không có lớp cha `Node`; `Directory` kết tập `File`
  ![](../diagrams/svg-ktpm-lms-ch07-file-opt-3.svg)
- **Hình (4):** `Directory` kế thừa `Node` và `File` kế thừa `Directory`
  ![](../diagrams/svg-ktpm-lms-ch07-file-opt-4.svg)

- **Đáp án:** **A** *(tương ứng Hình (2) — mẫu thiết kế Composite: `Directory` & `File` kế thừa `Node`, `Directory` chứa `0..1 ◆—— * Node`)*
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Đáp án đúng là **Hình (2) — Mẫu thiết kế Composite (Composite Design Pattern)**:
  - Đề bài yêu cầu `Directory` chứa được **0 hoặc nhiều `File` hoặc `Directory` con**, và cả hai đều phải được **xử lý thống nhất** qua `streamIn()`, `streamOut()`, `listChildren()`.
  - Do đó phải có lớp trừu tượng chung **`Node`**, cả `Directory` và `File` cùng kế thừa `Node`, và `Directory` có quan hệ **composition** (`0..1 ◆—— *`) tới **`Node`** (để chứa cả file lẫn thư mục con đệ quy).

---

### Câu 48 (`q-ktpm-lms-ch07-end-008`)

Những nguyên lý thiết kế giao diện cho phép người dùng ít phải ghi nhớ?

- **A.** Tất cả các lựa chọn còn lại
- **B.** Xác định những lối tắt trực quan
- **C.** Biểu lộ thông tin theo cách diễn tiến (tăng dần)
- **D.** Thiết lập những trường hợp mặc định có ý nghĩa

- **Đáp án:** **A.** Tất cả các lựa chọn còn lại
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo Pressman/Shneiderman, để **giảm tải ghi nhớ (reduce memory load)** cho người dùng cần áp dụng đồng thời: thiết lập **mặc định hợp lý**, **lối tắt trực quan**, và **bộc lộ thông tin tăng dần** (progressive disclosure).

---

### Câu 49 (`q-ktpm-lms-ch07-end-009`)

Các minh họa (mockup) của 3 màn hình trong một ứng dụng sau mắc phải lỗi thiết kế giao diện nào?

![](../diagrams/svg-ktpm-lms-ch07-ui-mockups-inconsistent.svg)

- **A.** Quá nhiều ghi nhớ
- **B.** Không có hướng dẫn / giúp đỡ
- **C.** Đáp ứng kém
- **D.** Thiếu nhất quán

- **Đáp án:** **D.** Thiếu nhất quán
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trên 3 màn hình `Page 1, Page 2, Page 3`: màu nền thay đổi ngẫu nhiên (xanh lá – vàng – hồng), vị trí `Main Nav bar` nhảy từ trên → dưới → dọc bên trái, nút mũi tên lên/xuống cũng đổi chỗ liên tục. Đây là lỗi nghiêm trọng về **thiếu nhất quán (inconsistency)**.

---

### Câu 50 (`q-ktpm-lms-ch07-end-010`)

Đâu là mô tả đúng nhất cho thứ tự duyệt tin bằng mắt của con người ?

- **A.** Trái - phải, trên - dưới, theo chiều kim đồng hồ
- **B.** Trên - dưới, trái - phải, theo chiều kim đồng hồ
- **C.** Trái - phải, trên - dưới, ngược chiều kim đồng hồ
- **D.** Trên - dưới, trái - phải, ngược chiều kim đồng hồ

- **Đáp án:** **A.** Trái - phải, trên - dưới, theo chiều kim đồng hồ
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0708-005`: thứ tự duyệt tin bằng mắt chuẩn là **trái–phải, trên–dưới, theo chiều kim đồng hồ**.

---

### Câu 51 (`q-ktpm-lms-ch07-end-011`)

Quan sát màn hình giao diện đăng ký tài khoản Google dưới đây. Các phần tử giao diện được khoanh đỏ trong hình thuộc loại nào ?

![](../../assets/img-ktpm-lms-0707-p002-01.png)

- **A.** Nút bấm
- **B.** Ô nhập liệu
- **C.** Nhãn văn bản
- **D.** Tiêu đề

- **Đáp án:** **B.** Ô nhập liệu
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0707-002`: hai khung `First name` và `Surname (optional)` được khoanh đỏ là các **Ô nhập liệu**.

---

### Câu 52 (`q-ktpm-lms-ch07-end-012`)

Một số lớp được phát hiện trong giai đoạn phân tích có thể được lược bỏ trong giai đoạn thiết kế.

- **A.** Sai
- **B.** Đúng

- **Đáp án:** **B.** Đúng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Đúng.** Các lớp phân tích (analysis classes) có thể được tinh chỉnh, gộp lại hoặc **lược bỏ trong giai đoạn thiết kế** khi chuyển sang kiến trúc và tối ưu cài đặt.

---

### Câu 53 (`q-ktpm-lms-ch07-end-013`)

Trong phân tích và thiết kế hướng đối tượng, các lớp đối tượng được xác định bằng cách ...?

- **A.** Phân tích theo khía cạnh ngữ pháp mô tả hệ thống (lớp đối tượng và thuộc tính thường là các danh từ)
- **B.** Tất cả các lựa chọn còn lại
- **C.** Xem xét các đối tượng trong miền ứng dụng
- **D.** Phân tích các trường hợp sử dụng để xác định các lớp đối tượng

- **Đáp án:** **B.** Tất cả các lựa chọn còn lại
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong OOAD, ta kết hợp cả 3 kỹ thuật để tìm lớp ứng viên: **phân tích danh từ** trong mô tả ngữ pháp, **khảo sát miền ứng dụng** (domain concepts), và **phân tích các ca sử dụng** (BCE: Boundary–Control–Entity).

---

### Câu 54 (`q-ktpm-lms-ch07-end-014`)

Việc đo “độ mạnh” của sự kết nối giữa hai thành phần hệ thống được biết như là?

- **A.** Cohesion (gắn kết)
- **B.** Inheritance (kế thừa)
- **C.** Coupling (liên kết)
- **D.** Aggregation (kết tập)

- **Đáp án:** **C.** Coupling (liên kết)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Coupling (liên kết)** đo độ mạnh sự phụ thuộc giữa hai mô-đun; **Cohesion (gắn kết)** đo mức độ tập trung vào một nhiệm vụ duy nhất bên trong một mô-đun.

---

### Câu 55 (`q-ktpm-lms-ch07-end-015`)

Tính gắn kết (cohension) là một chỉ số chất lượng để đánh giá thiết kế một mô-đun ...?

- **A.** Tập trung vào một nhiệm vụ đơn nhất
- **B.** Được kết nối với các mô-đun khác và thế giới bên ngoài
- **C.** Có thể được viết gọn hơn
- **D.** Hoàn thành chức năng của nó một cách kịp thời

- **Đáp án:** **A.** Tập trung vào một nhiệm vụ đơn nhất
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Cohesion (tính gắn kết)** đánh giá mức độ các thành phần bên trong một mô-đun **tập trung phục vụ một nhiệm vụ đơn nhất, rõ ràng** (càng cao càng tốt).

---

### Câu 56 (`q-ktpm-lms-ch07-end-016`)

Các yếu tố thiết kế mức thành phần?

- **A.** Giao diện cho phép truy cập vào tất cả các hoạt động (hành vi) của thành phần
- **B.** Tất cả các lựa chọn còn lại
- **C.** Chi tiết thuật toán xử lý
- **D.** Cấu trúc dữ liệu

- **Đáp án:** **B.** Tất cả các lựa chọn còn lại
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Thiết kế mức thành phần (Component-level design) bao gồm đủ 3 yếu tố: **giao diện**, **cấu trúc dữ liệu nội bộ**, và **chi tiết thuật toán xử lý**.

---

### Câu 57 (`q-ktpm-lms-ch07-end-017`)

Những phần tử mô hình thiết kế nào được sử dụng để mô tả mô hình thông tin được trình bày từ góc nhìn của người dùng?

- **A.** Data design elements
- **B.** Interface design elements
- **C.** Architectural design elements
- **D.** Component-level design elements

- **Đáp án:** **A.** Data design elements
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Data design elements** biểu diễn mô hình thông tin/dữ liệu trừu tượng dưới góc nhìn người dùng (và sau đó chuyển hóa thành bảng CSDL/cấu trúc dữ liệu).

---

### Câu 58 (`q-ktpm-lms-ch07-end-018`)

Mệnh đề nào sau đây không đúng với quy trình thiết kế giao diện ?

- **A.** Tạo mẫu thử là một bước của quy trình thiết kế giao diện
- **B.** Xác định bối cảnh và yêu cầu sử dụng là một bước của quy trình thiết kế giao diện
- **C.** Hệ tương tác là trung tâm trong các hoạt động của quy trình thiết kế giao diện
- **D.** Quy trình thiết kế giao diện là quy trình lặp

- **Đáp án:** **C.** Hệ tương tác là trung tâm trong các hoạt động của quy trình thiết kế giao diện
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0705-002`: **người dùng** (không phải "hệ tương tác") mới là trung tâm của quy trình thiết kế giao diện.

---

### Câu 59 (`q-ktpm-lms-ch07-end-019`)

Đâu không phải là một đặc tính mong muốn của giao diện ?

- **A.** Tính dùng được
- **B.** Trải nghiệm người dùng
- **C.** Tính dễ truy cập
- **D.** Tính bí mật

- **Đáp án:** **D.** Tính bí mật
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0705-003`: **tính bí mật** là yêu cầu an toàn thông tin, không phải đặc tính UI mong muốn cốt lõi.

---

### Câu 60 (`q-ktpm-lms-ch07-end-020`)

Hoàn chỉnh phát biểu sau: ”... là cách biểu diễn tốt để mô tả hành vi của một số đối tượng. Nó rất tốt để mô tả hành vi liên quan đến một số đối tượng hợp tác với nhau không cần biểu diễn rõ trình tự thời gian”

- **A.** Biểu đồ trạng thái (state diagram)
- **B.** Biểu đồ giao tiếp (communication diagram)
- **C.** Biểu đồ trình tự (sequence diagram)
- **D.** Biểu đồ hoạt động (activity diagram)

- **Đáp án:** **B.** Biểu đồ giao tiếp (communication diagram)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Biểu đồ giao tiếp (Communication / Collaboration Diagram)** ưu tiên thể hiện **cấu trúc liên kết/hợp tác giữa các đối tượng** thay vì trục trình tự thời gian rõ ràng như Sequence Diagram.

---
