# Quiz LMS Chương 6 — Kỹ nghệ yêu cầu phần mềm & UML

- **Mã bộ đề:** `exam-ktpm-lms-ch06`
- **Số lượng câu hỏi:** **65 câu**
- **Phân bổ nguồn đáp án:** 57 câu chính thức từ LMS Moodle · 8 câu lời giải AI (gốc không kèm đáp án)
- **Môn học:** Nhập môn Công nghệ phần mềm (IT3180 — HUST)

Tổng hợp 65 câu hỏi trắc nghiệm (bài học 6.1–6.9 và Quiz Kết thúc chương 6). Đã tái tạo bộ **19 sơ đồ SVG UML Use Case** dùng chung (tái sử dụng giữa các câu lặp) và giải chi tiết **8 câu chưa có đáp án gốc**. Lưu ý một số lỗi key/OCR từ Moodle (`ch06-end-008`, `ch06-end-016`, `0608-004`) được phân tích cẩn thận.

---

### Câu 1 (`q-ktpm-lms-0601-001`)

Lựa chọn nào dưới đây để chỉ một yêu cầu chức năng của hệ thống?

- **A.** Khả năng bảo trì được
- **B.** Tính khả chuyển của hệ thống
- **C.** Tính đúng đắn của hệ thống
- **D.** Không lựa chọn nào đúng

- **Đáp án:** **D.** Không lựa chọn nào đúng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Khả năng bảo trì, tính khả chuyển và tính đúng đắn đều là các **yêu cầu phi chức năng (thuộc tính chất lượng)**. Do đó **không có lựa chọn nào** là yêu cầu chức năng.

---

### Câu 2 (`q-ktpm-lms-0601-002`)

Yêu cầu phi chức năng nào phù hợp với quan điểm của đội phát triển về một sản phẩm phần mềm?

- **A.** Tính sẵn có
- **B.** Tính sử dụng được
- **C.** Tính kiểm thử được
- **D.** Tính linh hoạt

- **Đáp án:** **C.** Tính kiểm thử được
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo phân loại góc nhìn chất lượng: người dùng quan tâm tính sử dụng được/sẵn có/linh hoạt; **đội phát triển & kiểm thử** quan tâm trực tiếp nhất đến **tính kiểm thử được (testability)**.

---

### Câu 3 (`q-ktpm-lms-0601-003`)

Xác định yêu cầu phần mềm rõ ràng đóng vai trò quan trọng trong quá trình phát triển phần mềm. Phát biểu nào sau đây là đúng nhất?

- **A.** Vì khách hàng hay thay đổi yêu cầu
- **B.** Vì xác định yêu cầu phần mềm phụ thuộc vào khách hàng
- **C.** Vì hiểu rõ yêu cầu của phần mềm giúp đội dự án dễ dàng xây dựng giao diện
- **D.** Vì đáp ứng yêu cầu phần mềm quyết định sự thành công của dự án

- **Đáp án:** **D.** Vì đáp ứng yêu cầu phần mềm quyết định sự thành công của dự án
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Lý do cốt lõi khiến kỹ nghệ yêu cầu mang tính sống còn là vì **mức độ đáp ứng đúng yêu cầu phần mềm quyết định sự thành công hay thất bại của toàn dự án**.

---

### Câu 4 (`q-ktpm-lms-0601-004`)

Thế nào là yêu cầu chức năng?

- **A.** Là yêu cầu về các tính năng của hệ thống tương tác với người dùng và các tác nhân trong hệ thống
- **B.** Là yêu cầu về hiệu năng và độ tin cậy của một hệ thống
- **C.** Là yêu cầu về giao diện và trải nghiệm người dùng
- **D.** Là yêu cầu về khả năng mã nguồn phải dễ đọc dễ hiểu

- **Đáp án:** **A.** Là yêu cầu về các tính năng của hệ thống tương tác với người dùng và các tác nhân trong hệ thống
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Yêu cầu chức năng (Functional Requirements)** mô tả những **tính năng, dịch vụ, hành vi** mà hệ thống cung cấp khi tương tác với người dùng và các tác nhân bên ngoài (B, C, D là phi chức năng).

---

### Câu 5 (`q-ktpm-lms-0601-005`)

Yêu cầu phi chức năng nào sau đây là đúng?

- **A.** Tính kiểm thử được
- **B.** Tính tái sử dụng
- **C.** Tính bảo trì được
- **D.** Tính dễ sử dụng được

- **Đáp án:** **D.** Tính dễ sử dụng được
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo đáp án gốc trên LMS, **tính dễ sử dụng được (usability)** là yêu cầu phi chức năng tiêu biểu thuộc nhóm sản phẩm/người dùng (thực tế A, B, C cũng là các thuộc tính phi chức năng hướng kỹ thuật/bảo trì — câu LMS nhấn mạnh góc nhìn người dùng).

---

### Câu 6 (`q-ktpm-lms-0602-001`)

Việc tìm hiểu yêu cầu của phần mềm thông qua khảo sát các hệ thống đang tồn tại nhằm:

- **A.** Tận dụng các yêu cầu của các hệ thống đó
- **B.** Phân tích các yêu cầu dư thừa mà các hệ thống đó thực hiện
- **C.** Hiểu rõ nghiệp vụ của các yêu cầu chung và tái sử dụng các thành phần sẵn có nếu có thể
- **D.** Tìm hiểu các yêu cầu của khách hàng

- **Đáp án:** **C.** Hiểu rõ nghiệp vụ của các yêu cầu chung và tái sử dụng các thành phần sẵn có nếu có thể
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Khảo sát hệ thống hiện có giúp đội phân tích **nắm chắc nghiệp vụ chung**, học hỏi ưu/nhược điểm và **tái sử dụng các thành phần/mô hình sẵn có** nếu phù hợp.

---

### Câu 7 (`q-ktpm-lms-0602-002`)

Mục đích của việc phỏng vấn khách hàng khi phân tích yêu cầu phần mềm?

- **A.** Để làm rõ các mong đợi của khách hàng đối với dự án phần mềm
- **B.** Để chưng cầu ý kiến của khách hàng về giao diện của hệ thống
- **C.** Để hiểu khách hàng muốn phát triển hệ thống dựa trên nền tảng kỹ thuật nào
- **D.** Để yêu cầu khách hàng lựa chọn những yêu cầu cụ thể do đội dự án đưa ra

- **Đáp án:** **A.** Để làm rõ các mong đợi của khách hàng đối với dự án phần mềm
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Phỏng vấn khách hàng là kỹ thuật khám phá yêu cầu (elicitation) nhằm **làm rõ mục tiêu, bài toán và mong đợi thực sự của khách hàng** đối với hệ thống.

---

### Câu 8 (`q-ktpm-lms-0602-003`)

Lựa chọn nào sau đây không phải là một nội dung của kỹ nghệ yêu cầu phần mềm?

- **A.** Đánh giá (Validation)
- **B.** Đặc tả (Specification)
- **C.** Khám phá (Elicitation)
- **D.** Thiết kế (Design)

- **Đáp án:** **D.** Thiết kế (Design)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Kỹ nghệ yêu cầu gồm: Khám phá (*Elicitation*), Phân tích (*Analysis*), Đặc tả (*Specification*), Đánh giá (*Validation*) và Quản lý (*Management*). **Thiết kế (Design)** thuộc pha sau.

---

### Câu 9 (`q-ktpm-lms-0602-004`)

Một trong các đầu ra của bước phát hiện yêu cầu phần mềm?

- **A.** Bảng kê (statement) các đòi hỏi và chức năng khả thi của phần mềm
- **B.** Hướng dẫn triển khai cài đặt của phần mềm
- **C.** Thiết kế chi tiết của phần mềm
- **D.** Kế hoạch thực hiện dự án phần mềm

- **Đáp án:** **A.** Bảng kê (statement) các đòi hỏi và chức năng khả thi của phần mềm
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Kết thúc bước phát hiện/khám phá yêu cầu thu được **bảng kê (statement) các đòi hỏi và chức năng khả thi** của hệ thống (không phải thiết kế chi tiết hay hướng dẫn cài đặt).

---

### Câu 10 (`q-ktpm-lms-0602-005`)

Tiêu chí đánh giá chất lượng của hồ sơ đặc tả yêu cầu phần mềm?

- **A.** Tất cả các đáp án
- **B.** Tính phù hợp
- **C.** Tính rõ ràng, chính xác
- **D.** Tính đầy đủ, hoàn thiện

- **Đáp án:** **A.** Tất cả các đáp án
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Một hồ sơ đặc tả yêu cầu (SRS) chất lượng tốt phải đồng thời **đầy đủ/hoàn thiện**, **rõ ràng/chính xác (không mơ hồ)** và **phù hợp/nhất quán**.

---

### Câu 11 (`q-ktpm-lms-0603-001`)

Mô hình hoá các hệ thống phức tạp là gì?

- **A.** Là trực quan hoá một hệ thống theo các chiều không gian
- **B.** Là việc thể hiện các yêu cầu của một hệ thống bằng các biểu đồ
- **C.** Là việc đơn giản hoá một hệ thống phức tạp bằng nhiều mô hình khác nhau, mỗi mô hình thể hiện một khía cạnh của hệ thống
- **D.** Xây dựng bản thiết kế của hệ thống

- **Đáp án:** **C.** Là việc đơn giản hoá một hệ thống phức tạp bằng nhiều mô hình khác nhau, mỗi mô hình thể hiện một khía cạnh của hệ thống
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Mô hình hóa là kỹ thuật **đơn giản hóa một hệ thống phức tạp thông qua nhiều góc nhìn/mô hình khác nhau** (tĩnh, động, nghiệp vụ, triển khai…), mỗi mô hình tập trung vào một khía cạnh.

---

### Câu 12 (`q-ktpm-lms-0603-002`)

Mục đích của việc sử dụng ngôn ngữ mô hình hoá UML trong quá trình mô hình hoá hệ thống phần mềm là gì?

- **A.** Giúp tương tác giữa các đối tượng tham gia dự án
- **B.** Giúp xây dựng tài liệu hệ thống
- **C.** Tất cả các đáp án
- **D.** Giúp mô hình hoá yêu cầu phần mềm và các thành phần của hệ thống bằng một hệ thống các biểu đồ trực quan ở nhiều mức độ chi tiết khác nhau

- **Đáp án:** **C.** Tất cả các đáp án
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** UML vừa cung cấp ngôn ngữ trực quan ở nhiều mức trừu tượng, vừa giúp **giao tiếp thống nhất giữa các bên** và **xây dựng tài liệu hệ thống** chuẩn.

---

### Câu 13 (`q-ktpm-lms-0603-003`)

Các biểu đồ nào của UML thể hiện góc nhìn động của hệ thống?

- **A.** Biểu đồ gói
- **B.** Biểu đồ lớp
- **C.** Biểu đồ cộng tác
- **D.** Biểu đồ thành phần và biểu đồ triển khai

- **Đáp án:** **C.** Biểu đồ cộng tác
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Biểu đồ cộng tác (Collaboration/Communication Diagram)** mô tả luồng thông điệp tương tác giữa các đối tượng theo thời gian nên thể hiện **góc nhìn động (dynamic view)**. (Class, Package, Component, Deployment là góc nhìn tĩnh.)

---

### Câu 14 (`q-ktpm-lms-0603-004`)

Biểu đồ nào giúp mô hình hoá nghiệp vụ của hệ thống?

- **A.** Biểu đồ hoạt động
- **B.** Biểu đồ tuần tự
- **C.** Biểu đồ ca sử dụng
- **D.** Biểu đồ máy trạng thái

- **Đáp án:** **C.** Biểu đồ ca sử dụng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Đáp án gốc trên LMS chọn **C. Biểu đồ ca sử dụng (Use Case)**; lưu ý trường đáp án tổng hợp của LMS liệt kê cả *Biểu đồ ca sử dụng, Biểu đồ hoạt động, Biểu đồ máy trạng thái* (xem thêm `pr06-003`).

---

### Câu 15 (`q-ktpm-lms-0603-005`)

Các biểu đồ nào của UML thể hiện góc nhìn tĩnh (static view) của hệ thống?

- **A.** Biểu đồ máy hữu hạn
- **B.** Biểu đồ lớp và biểu đồ triển khai
- **C.** Biểu đồ ca sử dụng
- **D.** Biểu đồ cộng tác

- **Đáp án:** **B.** Biểu đồ lớp và biểu đồ triển khai
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Biểu đồ lớp (Class)** và **biểu đồ triển khai (Deployment)** đều biểu diễn cấu trúc không phụ thuộc thời gian nên thuộc **góc nhìn tĩnh (static view)**. *(Ghi chú: ảnh `img-ktpm-lms-0603-p003-01.png` trong nguồn gốc chỉ là biểu tượng trang trí hình giọt nước, không chứa sơ đồ câu hỏi.)*

---

### Câu 16 (`q-ktpm-lms-0604-001`)

Trong lược đồ DFDs, các tương tác giữa người dùng với hệ thống được biểu thị bằng:

- **A.** Hình chữ nhật
- **B.** Mũi tên
- **C.** Khoanh tròn
- **D.** Tam giác

- **Đáp án:** **C.** Khoanh tròn
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong lược đồ luồng dữ liệu **DFD**, **hình tròn** biểu diễn **tiến trình xử lý (Process)** — nơi thực hiện tương tác/chuyển đổi dữ liệu của hệ thống (hình chữ nhật là thực thể ngoài, mũi tên là luồng dữ liệu).

---

### Câu 17 (`q-ktpm-lms-0604-002`)

Biểu đồ máy hữu hạn trạng thái mô hình hoá khía cạnh nào của hệ thống phần mềm?

- **A.** Mô hình hoá các sự kiện dẫn tới một chức năng nào đó được thực hiện
- **B.** Mô hình hoá các ràng buộc và điều kiện dẫn tới sự chuyển trạng thái của một đối tượng dữ liệu cụ thể
- **C.** Mô hình hoá các trạng thái khác nhau của một đối tượng dữ liệu cụ thể trong hệ thống và các sự kiện/bộ kích hoạt dẫn tới sự chuyển trạng thái đó
- **D.** Mô hình hoá sự chuyển trạng thái của các đối tượng khác nhau trong hệ thống

- **Đáp án:** **C.** Mô hình hoá các trạng thái khác nhau của một đối tượng dữ liệu cụ thể trong hệ thống và các sự kiện/bộ kích hoạt dẫn tới sự chuyển trạng thái đó
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Máy trạng thái hữu hạn (FSM / State Machine)** mô hình hóa **các trạng thái hợp lệ của một đối tượng cụ thể** và **sự kiện/bộ kích hoạt** dẫn đến chuyển đổi giữa các trạng thái đó.

---

### Câu 18 (`q-ktpm-lms-0604-003`)

Trong các lựa chọn dưới đây, đâu là các phần trong báo cáo khả thi?

- **A.** Khả năng triển khai được
- **B.** Tất cả các đáp án đều đúng
- **C.** Tính khả thi về mặt kỹ thuật
- **D.** Tính khả thi về mặt ngân sách

- **Đáp án:** **B.** Tất cả các đáp án đều đúng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Báo cáo nghiên cứu khả thi đánh giá toàn diện cả **tính khả thi kỹ thuật**, **ngân sách/kinh tế** và **khả năng triển khai vận hành**.

---

### Câu 19 (`q-ktpm-lms-0604-004`)

Chọn phát biểu đúng nhất của Kho dữ liệu trong mô hình hướng luồng dữ liệu DFD

- **A.** Là nơi lưu trữ dữ liệu cho Hệ thống
- **B.** Là tiền đề để xây dựng các thực thể dữ liệu khi PT Hệ thống về dữ liệu
- **C.** Là 1 trong 5 thành phần của mô hình DFD
- **D.** Là nơi lưu trữ dữ liệu cần thiết, lâu dài cho các tiến trình xử lý của hệ thống

- **Đáp án:** **D.** Là nơi lưu trữ dữ liệu cần thiết, lâu dài cho các tiến trình xử lý của hệ thống
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong DFD, **kho dữ liệu (Data Store)** là nơi **lưu trữ dữ liệu lâu dài** phục vụ các tiến trình xử lý của hệ thống (không phải giao tiếp tức thời).

---

### Câu 20 (`q-ktpm-lms-0604-005`)

Công cụ đặc tả hình thức các yêu cầu chức năng của phần mềm theo tiếp cận cấu trúc. Chọn phát biểu đúng nhất.

- **A.** Đặc tả bằng ngôn ngữ tự nhiên có cấu trúc
- **B.** Biểu đồ luồng dữ liệu DFD, Máy trạng thái hữu hạn FSM, Mạng Petri
- **C.** Tất cả các mục trên
- **D.** Biểu đồ luồng dữ liệu DFD, Máy trạng thái hữu hạn FSM, Mạng Petri, ngôn ngữ đặc tả Z

- **Đáp án:** **B.** Biểu đồ luồng dữ liệu DFD, Máy trạng thái hữu hạn FSM, Mạng Petri
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo cách tiếp cận cấu trúc trong giáo trình IT3180, bộ 3 công cụ đặc tả hình thức gồm **DFD, FSM và Mạng Petri**. (Ngôn ngữ **Z** là đặc tả hình thức toán học/đại số riêng, không nằm trong nhóm cơ bản của bài giảng.)

---

### Câu 21 (`q-ktpm-lms-0605-001`)

Trong hình vẽ dưới đây, đâu là phát biểu đúng?

![](../diagrams/svg-ktpm-lms-ch06-uc-gen-ab.svg)

- **A.** B kế thừa mọi quan hệ từ A
- **B.** A không được là abstract
- **C.** B được gọi là base-use-case
- **D.** A kế thừa mọi quan hệ từ B

- **Đáp án:** **A.** B kế thừa mọi quan hệ từ A
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Mũi tên liền đầu tam giác rỗng đi từ **B → A** biểu diễn quan hệ **tổng quát hóa/kế thừa**: `B` là trường hợp đặc biệt (con) của `A` nên **`B` kế thừa mọi quan hệ, thuộc tính hành vi từ `A`**.

---

### Câu 22 (`q-ktpm-lms-0605-002`)

Trong hình vẽ dưới đây, đâu là phát biểu đúng?

![](../diagrams/svg-ktpm-lms-ch06-uc-extend-xab.svg)

- **A.** B mở rộng A
- **B.** B luôn luôn gọi tới A
- **C.** A không thể thực hiện mà không có
- **D.** Khi thực hiện B có thể hoặc không gọi tới A

- **Đáp án:** **D.** Khi thực hiện B có thể hoặc không gọi tới A
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Quan hệ **`A` ..> `«extend»` `B`** nghĩa là `A` là ca sử dụng **mở rộng (tùy chọn)** cho ca sử dụng gốc `B`. Vì vậy **khi thực hiện `B`, hệ thống có thể hoặc không gọi tới `A`** (tùy điều kiện mở rộng).

---

### Câu 23 (`q-ktpm-lms-0605-003`)

Đâu là phát biểu đúng về quan hệ association giữa một actor và usecase trong biểu đồ UML?

- **A.** Đôi khi được biểu diễn bằng một đường nét đứt
- **B.** Quan hệ này có thể có chiều, thể hiện chiều phụ thuộc của actor vào usecase
- **C.** Quan hệ này có thể có định lượng (cardinalities) thể hiện số lượng actor có thể tham gia vào usecase - định lượng này được ghi chú ở phía đầu của actor

- **Đáp án:** **C.** Quan hệ này có thể có định lượng (cardinalities) thể hiện số lượng actor có thể tham gia vào usecase - định lượng này được ghi chú ở phía đầu của actor
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong biểu đồ Use Case UML, quan hệ **association** giữa Actor và Use Case là đường **nét liền không mũi tên** và có thể ghi **bội số (multiplicity/cardinality)** ở đầu actor để chỉ số lượng actor cùng tham gia use case.

---

### Câu 24 (`q-ktpm-lms-0605-004`)

Hãy mô hình hoá tình huống sau đây bằng biểu đồ UML usecase (2.0): *The director or his secretary are allowed to make an appointment, but nobydy else - Chỉ giám đốc và thư ký của anh ta là có thể được phép đặt hẹn ngoài ra không có người nào khác có thể*.

**Các phương án biểu đồ UML:**

- **Hình (1):** `director` kế thừa từ `secretary`, cả hai nối với `make appointment`
  ![](../diagrams/svg-ktpm-lms-ch06-dir-sec-opt-1.svg)
- **Hình (2):** Actor `staff` (cụ thể, không abstract) nối với `make appointment`; `secretary`, `director` kế thừa từ `staff`
  ![](../diagrams/svg-ktpm-lms-ch06-dir-sec-opt-2.svg)
- **Hình (3):** Actor `{abstract} staff` nối với `make appointment`; `secretary`, `director` kế thừa từ `staff`
  ![](../diagrams/svg-ktpm-lms-ch06-dir-sec-opt-3.svg)
- **Hình (4):** `secretary` và `director` nối trực tiếp với `make appointment`
  ![](../diagrams/svg-ktpm-lms-ch06-dir-sec-opt-4.svg)

- **Đáp án:** Hình (3) — `{abstract} staff` với `secretary` và `director` kế thừa từ `staff`
- **Nguồn đáp án:** Lời giải AI (tài liệu gốc không kèm đáp án)
- **Giải thích chi tiết:** Đề yêu cầu **chỉ giám đốc (`director`) HOẶC thư ký (`secretary`)** được phép đặt hẹn, **không ai khác** (*nobody else*).
  - Hình (1) **sai**: `director` kế thừa từ `secretary` không đúng ngữ nghĩa nghiệp vụ.
  - Hình (2) **sai**: `staff` không được đánh dấu `{abstract}`, nên một `staff` chung chung khác cũng có thể đặt hẹn.
  - Hình (3) **đúng chuẩn UML 2.0** (khớp đáp án chính thức ở câu trùng `ch06-end-014`): đánh dấu **`{abstract} staff`** để chỉ cho phép hai lớp con cụ thể `secretary` và `director` thực hiện `make appointment`.
  - Hình (4) về mặt tập tác nhân cũng chỉ gồm 2 vai trò, nhưng không tổng quát hóa bằng actor trừu tượng như đáp án chuẩn LMS.

---

### Câu 25 (`q-ktpm-lms-0605-005`)

Lựa chọn các kết hợp có thể có của các actor có thể thực hiện use case B. Lưu ý: ký hiệu `∨` thể hiện toán tử logic **OR** và `∧` thể hiện toán tử logic **AND**.

![](../diagrams/svg-ktpm-lms-ch06-uc-gen-xyab.svg)

- **A.** X
- **B.** Y
- **C.** X ∨ Y
- **D.** X ∧ Y

- **Đáp án:** X ∨ Y
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong sơ đồ, `Y` kế thừa từ `X` (`Y --|> X`), đồng thời `B` kế thừa từ `A` (`B --|> A`). Do `X` nối với `A`, **`X` có thể thực hiện `A` và các chuyên biệt hóa của `A` là `B`**. `Y` nối trực tiếp với `B`. Do đó actor thực hiện `B` có thể là **`X` hoặc `Y` (`X ∨ Y`)** — lưu ý văn bản cào từ PDF bị rơi mất ký hiệu `∨` và `Y` ở một số phương án.

---

### Câu 26 (`q-ktpm-lms-0606-001`)

Đâu là phát biểu đúng về biểu đồ hoạt động trong UML? (1) Nút chia của sơ đồ hoạt động UML2 được sử dụng để mô hình hóa các luồng song song và tạo mã thông báo cho tất cả các cạnh đi ra. (2) Nút chia là một nút thay thế cho nút quyết định và chỉ hợp lệ khi được kết hợp với nút nối. (3) Một nút ghép giúp đồng bộ hóa nhiều luồng thay thế. (4) Nút ghép hợp nhất các mã thông báo ngay khi chúng có sẵn trên tất cả các cạnh đến (5) Nút cuối cùng của hoạt động chỉ có thể được mô hình hóa một lần trong mỗi mô hình (6) Các phân vùng không được có độ sâu phân cấp nhiều hơn một.

- **A.** 5 và 6
- **B.** 1, 3 và 4
- **C.** 2 và 3
- **D.** 1 và 4
- **E.** 1 và 2

- **Đáp án:** **D.** 1 và 4
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong UML 2 Activity Diagram:
  - **(1) Đúng:** Fork node (nút chia) tách 1 luồng thành nhiều luồng song song (sinh token trên tất cả cạnh ra).
  - **(2) Sai:** Fork khác hoàn toàn Decision node (Decision là rẽ nhánh điều kiện, Fork là song song).
  - **(3) Sai:** Merge node gộp các luồng thay thế; Join node mới dùng để đồng bộ.
  - **(4) Đúng:** Join node (nút ghép/nối đồng bộ) đợi khi **tất cả** cạnh đến đều có token mới phát tiếp.
  - **(5) Sai:** Một biểu đồ hoạt động có thể có nhiều nút kết thúc.
  - **(6) Sai:** Swimlane/partition có thể lồng nhau nhiều cấp.
  → Đúng là **1 và 4**.

---

### Câu 27 (`q-ktpm-lms-0606-002`)

Mục đích của biểu đồ hoạt động trong mô hình hoá phần mềm?

- **A.** Mô hình hoá thuật toán
- **B.** Biểu diễn các tương tác giữa các thành phần khác nhau trong hệ thống
- **C.** Biểu diễn khía cạnh động trong đó tác nhân tương tác với nhau và tương tác với hệ thống phần mềm
- **D.** Mô hình hoá nghiệp vụ của hệ thống phần mềm và giúp đặc tả trực quan luồng sự kiện của các ca sử dụng

- **Đáp án:** **D.** Mô hình hoá nghiệp vụ của hệ thống phần mềm và giúp đặc tả trực quan luồng sự kiện của các ca sử dụng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Mục đích chính của **Activity Diagram** là **mô hình hóa quy trình nghiệp vụ và trực quan hóa luồng sự kiện** (luồng chính, rẽ nhánh, song song) của các ca sử dụng.

---

### Câu 28 (`q-ktpm-lms-0606-003`)

Đâu là phát biểu đúng về nút quyết định trong biểu đồ hoạt động UML2?

- **A.** Giúp phân nhánh các luồng sự kiện tuỳ theo một giá trị cụ thể của các ràng buộc tại nút quyết định
- **B.** Một nút quyết định cũng chính là một nút hoạt động của biểu đồ hoạt động tại đó có điều kiện cần phải kiểm chứng
- **C.** Giúp biểu diễn các luồng khác nhau của 1 sự kiện cụ thể
- **D.** Mỗi nút quyết định chỉ có thể biểu diễn với 1 ràng buộc hoặc điều kiện để kiểm chứng

- **Đáp án:** **A.** Giúp phân nhánh các luồng sự kiện tuỳ theo một giá trị cụ thể của các ràng buộc tại nút quyết định
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong Activity Diagram UML 2, **Decision node (hình thoi)** dùng để **phân nhánh luồng điều khiển** dựa trên giá trị điều kiện/ràng buộc (guard condition `[...]`). *(Lưu ý: đáp án tổng hợp LMS cũng nhắc thêm ý diễn đạt tương đương ở B; đáp án chính chọn A.)*

---

### Câu 29 (`q-ktpm-lms-0606-004`)

Mục đích của sự phân làn trong biểu đồ hoạt động là gì

- **A.** Giúp phân biệt một cách cụ thể sự tham gia của từng thành phần khác nhau của hệ thống
- **B.** Giúp trực quan hoá từng đối tượng cụ thể với các hoạt động riêng biệt
- **C.** Giúp phân định một cách rõ ràng giữa hệ thống và các tác nhân
- **D.** Giúp cấu trúc hoá biểu đồ hoạt động thành các thành phần khác nhau

- **Đáp án:** **B.** Giúp trực quan hoá từng đối tượng cụ thể với các hoạt động riêng biệt
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Phân làn (Swimlane / Activity Partition)** nhóm các hành động theo từng **tác nhân, vai trò hoặc đối tượng chịu trách nhiệm** để dễ theo dõi ai làm việc gì.

---

### Câu 30 (`q-ktpm-lms-0606-005`)

Một biểu đồ hoạt động chỉ có thể có 1 nút bắt đầu và 1 nút kết thúc

- **A.** Đúng
- **B.** Sai

- **Đáp án:** B (Sai)
- **Nguồn đáp án:** Lời giải AI (tài liệu gốc không kèm đáp án)
- **Giải thích chi tiết:** **Sai.** Theo đặc tả **UML 2.0**, một biểu đồ hoạt động (Activity Diagram) **có thể có nhiều nút bắt đầu (Initial Node)** và **nhiều nút kết thúc** (gồm cả *Activity Final Node* kết thúc toàn hoạt động và *Flow Final Node* chỉ kết thúc 1 luồng con).

---

### Câu 31 (`q-ktpm-lms-0607-001`)

Đâu không phải là quan hệ đúng giữa các ca sử dụng trong biểu đồ ca sử dụng UML2?

- **A.** Quan hệ bao gồm giữa các ca sử dụng
- **B.** Quan hệ kế thừa giữa các ca sử dụng
- **C.** Quan hệ liên kết giữa ca sử dụng và ca sử dụng
- **D.** Quan hệ mở rộng giữa các ca sử dụng

- **Đáp án:** **C.** Quan hệ liên kết giữa ca sử dụng và ca sử dụng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong UML 2 Use Case Diagram, giữa hai **Use Case** chỉ có 3 loại quan hệ: `«include»`, `«extend»` và **Generalization (kế thừa)**. **Không có quan hệ liên kết (association)** giữa hai Use Case.

---

### Câu 32 (`q-ktpm-lms-0607-002`)

Đâu là quan hệ đúng trong biểu đồ ca sử dụng của UML2?

- **A.** Quan hệ liên kết giữa các ca sử dụng
- **B.** Quan hệ bao gồm giữa tác nhân và ca sử dụng
- **C.** Quan hệ liên kết giữa một hoặc nhiều tác nhân với ca sử dụng
- **D.** Quan hệ kế thừa giữa tác nhân và ca sử dụng

- **Đáp án:** **C.** Quan hệ liên kết giữa một hoặc nhiều tác nhân với ca sử dụng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Quan hệ hợp lệ với **Actor** là **association** (giữa Actor và Use Case) và generalization (giữa hai Actor). Không có `«include»` hay kế thừa giữa Actor và Use Case.

---

### Câu 33 (`q-ktpm-lms-0607-003`)

Mỗi ca sử dụng được đặt tên bằng một danh từ

- **A.** Đúng
- **B.** Sai

- **Đáp án:** B (Sai)
- **Nguồn đáp án:** Lời giải AI (tài liệu gốc không kèm đáp án)
- **Giải thích chi tiết:** **Sai.** Mỗi ca sử dụng (Use Case) biểu diễn một hành động/mục tiêu nghiệp vụ nên phải đặt tên bằng **động từ hoặc cụm động từ** (vd. *Đăng nhập, Lập hóa đơn, Mượn sách*). **Danh từ** dùng để đặt tên cho **Actor** hoặc **Lớp (Class)**.

---

### Câu 34 (`q-ktpm-lms-0607-004`)

Mỗi tác nhân thể hiện một vai trò cụ thể đối với hệ thống phần mềm.

- **A.** Đúng
- **B.** Sai

- **Đáp án:** A (Đúng)
- **Nguồn đáp án:** Lời giải AI (tài liệu gốc không kèm đáp án)
- **Giải thích chi tiết:** **Đúng.** Một **tác nhân (Actor)** đại diện cho một **vai trò cụ thể** mà người dùng, thiết bị hoặc hệ thống bên ngoài đảm nhận khi tương tác với hệ thống phần mềm (một người thật có thể đóng nhiều actor khác nhau).

---

### Câu 35 (`q-ktpm-lms-0607-005`)

Mỗi ca sử dụng trong biểu đồ ca sử dụng được đặc tả chi tiết bằng nhiều luồng sự kiện chính?

- **A.** Đúng
- **B.** Sai

- **Đáp án:** B (Sai)
- **Nguồn đáp án:** Lời giải AI (tài liệu gốc không kèm đáp án)
- **Giải thích chi tiết:** **Sai.** Mỗi ca sử dụng chỉ được đặc tả bằng **một luồng sự kiện chính (Basic / Main Flow)** mô tả kịch bản thành công phổ biến nhất; các tình huống rẽ nhánh và lỗi được viết ở **luồng thay thế (Alternative Flows)** và **luồng ngoại lệ (Exception Flows)**.

---

### Câu 36 (`q-ktpm-lms-0608-001`)

Hãy lựa chọn phát biểu đúng cho biểu đồ sau đây.

![](../diagrams/svg-ktpm-lms-ch06-uc-abstract-x-yz.svg)

- **A.** Z kế thừa từ Y, do đó kế thừa cả quan hệ của Y và được coi là một trường hợp đặc biệt của Y, do vậy có thể được thực thi bởi bất kỳ một hậu duệ (con) của . A và B là hậu duệ của X, cho nên có thể thay thế X và thực hiện .
- **B.** A và B có thể thực hiện Y một cách riêng biệt nhưng không thể thực hiện Z
- **C.** A và B có thể thực hiện Z cùng nhau
- **D.** A và B cùng thực hiện Y cùng nhau

- **Đáp án:** **A.** Z kế thừa từ Y, do đó kế thừa cả quan hệ của Y và được coi là một trường hợp đặc biệt của Y, do vậy có thể được thực thi bởi bất kỳ một hậu duệ (con) của . A và B là hậu duệ của X, cho nên có thể thay thế X và thực hiện .
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** `Z` kế thừa từ `Y` nên `Z` là trường hợp đặc biệt của `Y` và kế thừa quan hệ với `{abstract} X`. Vì `A` và `B` đều kế thừa từ `X`, **cả `A` và `B` đều có thể thay thế `X` để thực hiện `Y` và `Z`**. *(Bản cào bị rớt chữ `X` và `Z` ở cuối câu A.)*

---

### Câu 37 (`q-ktpm-lms-0608-002`)

Hãy lựa chọn phát biểu đúng cho biểu đồ sau đây.

![](../diagrams/svg-ktpm-lms-ch06-uc-gen-ab-yz.svg)

- **A.** A và B có thể thực hiện Z một cách riêng biệt
- **B.** A và B cùng thực hiện Y cùng nhau
- **C.** A và B thực hiện Z đồng thời
- **D.** A và B có thể thực hiện Y nhưng chỉ có A thực hiện được Z

- **Đáp án:** **A.** A và B có thể thực hiện Z một cách riêng biệt
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** `B` kế thừa từ `A` (nên `B` thực hiện được mọi thứ `A` làm). `Z` kế thừa từ `Y` (nên `Z` kế thừa liên kết với `A`). Suy ra **cả `A` và `B` đều có thể thực hiện `Z` (và `Y`) một cách riêng biệt**.

---

### Câu 38 (`q-ktpm-lms-0608-003`)

Hãy mô hình hoá tình huống sau đây bằng biểu đồ UML usecase (2.0): *A mother cooks dinner together with her daughter. In the course of that, the mother always has to mix the cocktail - Một người mẹ nấu bữa tối cùng với con gái, trong quá trình thực hiện điều đó, người mẹ luôn luôn là người thực hiện việc pha chế cốc-tai*.

**Các phương án biểu đồ UML:**

- **Hình (1):** `{abstract} both` nối với `mix cocktails`; `mother` & `daughter` nối với `cook dinner`; `cook dinner` «include» `mix cocktails`
  ![](../diagrams/svg-ktpm-lms-ch06-mom-dau-opt-1.svg)
- **Hình (2):** `daughter` nối với `cook dinner`; `mother` nối với cả `cook dinner` và `mix cocktails`; `cook dinner` «include» `mix cocktails`
  ![](../diagrams/svg-ktpm-lms-ch06-mom-dau-opt-2.svg)
- **Hình (3):** `daughter` & `mother` nối với `cook dinner`; `cook dinner` «include» `mix cocktails` (không nối trực tiếp `mother` với `mix cocktails`)
  ![](../diagrams/svg-ktpm-lms-ch06-mom-dau-opt-3.svg)
- **Hình (4):** `{abstract} both` với bội số **`2`** nối với `cook dinner`; `cook dinner` «include» `mix cocktails`
  ![](../diagrams/svg-ktpm-lms-ch06-mom-dau-opt-4.svg)

- **Đáp án:** Hình (4) theo đáp án chính thức LMS (`ch06-end-010`) — lưu ý phân tích Hình (2)
- **Nguồn đáp án:** Lời giải AI (đối chiếu đáp án gốc câu trùng ch06-end-010)
- **Giải thích chi tiết:** Tình huống: *"A mother cooks dinner together with her daughter. In the course of that, the mother always has to mix the cocktail."*
  - Ở câu trùng **`ch06-end-010`** trên LMS, đáp án chính thức đánh dấu **Hình (4)** (chứa **`{abstract} both` với bội số `2`** nối với `cook dinner`, thể hiện **cả 2 người cùng nấu bữa tối**, và `cook dinner` **«include»** `mix cocktails` vì luôn phải pha chế).
  - *Lưu ý học thuật:* **Hình (2)** diễn đạt sát ràng buộc *"chỉ người mẹ phải pha cocktail"* hơn vì có cạnh nối riêng `mother — mix cocktails`, còn Hình (4) nhấn mạnh bội số **`2`** cùng tham gia `cook dinner` nhưng không phân tách rõ ai pha cocktail. Sinh viên nên nắm cả hai ý này!

---

### Câu 39 (`q-ktpm-lms-0608-004`)

Hãy mô hình hoá tình huống sau đây bằng biểu đồ UML usecase (2.0): Một giáo viên thực hiện cuộc phỏng vấn cùng với sinh viên của mình, trong quá trình thực hiện điều đó, người giáo viên luôn luôn là người phải cho điểm sinh viên.

**Các phương án biểu đồ UML:**

- **Hình (1):** `grade` kế thừa (`--|>`) từ `conduct interview`
  ![](../diagrams/svg-ktpm-lms-ch06-tea-stu-opt-gen.svg)
- **Hình (2):** `conduct interview` «extend» `grade`
  ![](../diagrams/svg-ktpm-lms-ch06-tea-stu-opt-ext.svg)
- **Hình (3):** `conduct interview` mũi tên liền (`-->`) `grade` *(ảnh đề gốc bị thiếu nhãn stereotype)*
  ![](../diagrams/svg-ktpm-lms-ch06-tea-stu-opt-arrow.svg)

- **Đáp án:** C (Hình 3 trong đề gốc — thực chất phải là «include» như ở câu ch06-end-011)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Tình huống: *"Giáo viên phỏng vấn sinh viên, trong quá trình đó giáo viên **luôn luôn** phải cho điểm."*
  - Từ khóa *"always"* (luôn luôn) → quan hệ bắt buộc **`«include»`** đi từ `conduct interview` đến `grade` (KHÔNG phải `«extend»` hay kế thừa).
  - Trong bộ ảnh câu `0608-004` trên LMS, ảnh **Hình (3)** bị mất chữ `«include»` và nét đứt (chỉ còn mũi tên `-->`), còn ở câu trùng **`ch06-end-011`** có đầy đủ ảnh nét đứt **`«include»`** chuẩn UML 2.0!

---

### Câu 40 (`q-ktpm-lms-0608-005`)

Trong các lựa chọn dưới đây, đâu là một ví dụ cụ thể về ca sử dụng trong hệ thống quản lý thư viện ?

- **A.** Trả sách
- **B.** Lựa chọn một quyển sách để xem thông tin chi tiết
- **C.** Xác nhận mượn sách
- **D.** Mượn sách

- **Đáp án:** **D.** Mượn sách
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Ca sử dụng (Use Case) phải đại diện cho **một mục tiêu nghiệp vụ hoàn chỉnh có giá trị với tác nhân**, ở mức phù hợp — ví dụ **Mượn sách** (hoặc *Trả sách*; cả hai đều nằm trong `ANS_TEXT` của LMS, nhưng LMS chấm key chính là **D. Mượn sách**). B và C chỉ là bước nhỏ bên trong một ca sử dụng.

---

### Câu 41 (`q-ktpm-lms-0609-001`)

Đâu là phát biểu đúng về biểu đồ hoạt động trong UML? (1) Nút chia của sơ đồ hoạt động UML2 được sử dụng để mô hình hóa các luồng song song và tạo mã thông báo cho tất cả các cạnh đi ra. (2) Nút chia là một nút thay thế cho nút quyết định và chỉ hợp lệ khi được kết hợp với nút nối. (3) Một nút ghép giúp đồng bộ hóa nhiều luồng thay thế. (4) Nút ghép hợp nhất các mã thông báo ngay khi chúng có sẵn trên tất cả các cạnh đến (5) Nút cuối cùng của hoạt động chỉ có thể được mô hình hóa một lần trong mỗi mô hình (6) Các phân vùng không được có độ sâu phân cấp nhiều hơn một.

- **A.** 5 và 6
- **B.** 1 và 4
- **C.** 2 và 3
- **D.** 1, 3 và 4
- **E.** 1 và 2

- **Đáp án:** **B.** 1 và 4
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0606-001`: trong UML 2 Activity Diagram, phát biểu đúng là **(1) Fork tạo token cho tất cả cạnh song song đi ra** và **(4) Join đợi/hợp nhất token khi tất cả cạnh đến đều sẵn sàng** → chọn **B. 1 và 4**.

---

### Câu 42 (`q-ktpm-lms-0609-002`)

Mục đích của biểu đồ hoạt động trong mô hình hoá phần mềm?

- **A.** Mô hình hoá thuật toán
- **B.** Biểu diễn các tương tác giữa các thành phần khác nhau trong hệ thống
- **C.** Mô hình hoá nghiệp vụ của hệ thống phần mềm và giúp đặc tả trực quan luồng sự kiện của các ca sử dụng
- **D.** Biểu diễn khía cạnh động trong đó tác nhân tương tác với nhau và tương tác với hệ thống phần mềm

- **Đáp án:** **C.** Mô hình hoá nghiệp vụ của hệ thống phần mềm và giúp đặc tả trực quan luồng sự kiện của các ca sử dụng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0606-002`: **Activity Diagram** dùng để mô hình hóa quy trình nghiệp vụ và trực quan hóa luồng sự kiện của các ca sử dụng.

---

### Câu 43 (`q-ktpm-lms-0609-003`)

Đâu là phát biểu đúng về nút quyết định trong biểu đồ hoạt động UML2?

- **A.** Giúp phân nhánh các luồng sự kiện tuỳ theo một giá trị cụ thể của các ràng buộc tại nút quyết định
- **B.** Mỗi nút quyết định chỉ có thể biểu diễn với 1 ràng buộc hoặc điều kiện để kiểm chứng
- **C.** Một nút quyết định cũng chính là một nút hoạt động của biểu đồ hoạt động tại đó có điều kiện cần phải kiểm chứng
- **D.** Giúp biểu diễn các luồng khác nhau của 1 sự kiện cụ thể

- **Đáp án:** **A.** Giúp phân nhánh các luồng sự kiện tuỳ theo một giá trị cụ thể của các ràng buộc tại nút quyết định
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0606-003`: nút quyết định (**Decision node**) phân nhánh luồng dựa vào giá trị các điều kiện ràng buộc (guard conditions).

---

### Câu 44 (`q-ktpm-lms-0609-004`)

Mục đích của sự phân làn trong biểu đồ hoạt động là gì

- **A.** Giúp phân biệt một cách cụ thể sự tham gia của từng thành phần khác nhau của hệ thống
- **B.** Giúp phân định một cách rõ ràng giữa hệ thống và các tác nhân
- **C.** Giúp cấu trúc hoá biểu đồ hoạt động thành các thành phần khác nhau
- **D.** Giúp trực quan hoá từng đối tượng cụ thể với các hoạt động riêng biệt

- **Đáp án:** **D.** Giúp trực quan hoá từng đối tượng cụ thể với các hoạt động riêng biệt
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0606-004`: phân làn (**Swimlane**) giúp trực quan hóa từng đối tượng/vai trò cụ thể với các hoạt động riêng biệt của chúng.

---

### Câu 45 (`q-ktpm-lms-0609-005`)

Một biểu đồ hoạt động chỉ có thể có 1 nút bắt đầu và 1 nút kết thúc

- **A.** Đúng
- **B.** Sai

- **Đáp án:** B (Sai)
- **Nguồn đáp án:** Lời giải AI (tài liệu gốc không kèm đáp án)
- **Giải thích chi tiết:** **Sai.** Trong **UML 2.0**, một biểu đồ hoạt động được phép có **nhiều hơn 1 nút bắt đầu (Initial Node)** và **nhiều hơn 1 nút kết thúc** (Activity Final / Flow Final Node).

---

### Câu 46 (`q-ktpm-lms-ch06-end-001`)

Trong lược đồ DFDs, các tương tác giữa người dùng với hệ thống được biểu thị bằng:

- **A.** Tam giác
- **B.** Hình chữ nhật
- **C.** Khoanh tròn
- **D.** Mũi tên

- **Đáp án:** **C.** Khoanh tròn
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0604-001`: trong **DFD**, **hình tròn** (Process) biểu diễn tiến trình/tương tác xử lý giữa người dùng với hệ thống.

---

### Câu 47 (`q-ktpm-lms-ch06-end-002`)

Trong các lựa chọn dưới đây, đâu là các phần trong báo cáo khả thi?

- **A.** Tất cả các đáp án đều đúng
- **B.** Tính khả thi về mặt ngân sách
- **C.** Khả năng triển khai được
- **D.** Tính khả thi về mặt kỹ thuật

- **Đáp án:** **A.** Tất cả các đáp án đều đúng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0604-003`: báo cáo khả thi bao gồm khả thi về **ngân sách, kỹ thuật và khả năng triển khai**.

---

### Câu 48 (`q-ktpm-lms-ch06-end-003`)

Lựa chọn nào dưới đây để chỉ một yêu cầu chức năng của hệ thống?

- **A.** Không lựa chọn nào đúng
- **B.** Tính khả chuyển của hệ thống
- **C.** Tính đúng đắn của hệ thống
- **D.** Khả năng bảo trì được

- **Đáp án:** **A.** Không lựa chọn nào đúng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0601-001`: cả khả năng bảo trì, khả chuyển, đúng đắn đều là yêu cầu **phi chức năng** → **Không lựa chọn nào đúng**.

---

### Câu 49 (`q-ktpm-lms-ch06-end-004`)

Yêu cầu phi chức năng nào phù hợp với quan điểm của đội phát triển về một sản phẩm phần mềm?

- **A.** Tính sử dụng được
- **B.** Tính linh hoạt
- **C.** Tính kiểm thử được
- **D.** Tính sẵn có

- **Đáp án:** **C.** Tính kiểm thử được
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0601-002`: **tính kiểm thử được (testability)** là yêu cầu phi chức năng gắn trực tiếp với góc nhìn đội phát triển.

---

### Câu 50 (`q-ktpm-lms-ch06-end-005`)

Đâu là bước đầu tiên trong quá trình phân tích yêu cầu phần mềm?

- **A.** Xác định các bên liên quan trong hệ thống
- **B.** Liệt kê các yêu cầu
- **C.** Tất cả các lựa chọn trên đều đúng
- **D.** Thu thập các yêu cầu

- **Đáp án:** **A.** Xác định các bên liên quan trong hệ thống
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Bước khởi đầu bắt buộc trong phân tích yêu cầu là **xác định các bên liên quan (stakeholders)** — để biết đúng người cần thu thập yêu cầu trước khi phỏng vấn hay liệt kê.

---

### Câu 51 (`q-ktpm-lms-ch06-end-006`)

Một trong các đầu ra của bước phát hiện yêu cầu phần mềm?

- **A.** Thiết kế chi tiết của phần mềm
- **B.** Bảng kê (statement) các đòi hỏi và chức năng khả thi của phần mềm
- **C.** Kế hoạch thực hiện dự án phần mềm
- **D.** Hướng dẫn triển khai cài đặt của phần mềm

- **Đáp án:** **B.** Bảng kê (statement) các đòi hỏi và chức năng khả thi của phần mềm
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0602-004`: đầu ra của bước phát hiện yêu cầu là **bảng kê (statement) các đòi hỏi và chức năng khả thi** của phần mềm.

---

### Câu 52 (`q-ktpm-lms-ch06-end-007`)

Công cụ đặc tả hình thức các yêu cầu chức năng của phần mềm theo tiếp cận cấu trúc. Chọn phát biểu đúng nhất.

- **A.** Biểu đồ luồng dữ liệu DFD, Máy trạng thái hữu hạn FSM, Mạng Petri
- **B.** Biểu đồ luồng dữ liệu DFD, Máy trạng thái hữu hạn FSM, Mạng Petri, ngôn ngữ đặc tả Z
- **C.** Tất cả các mục trên
- **D.** Đặc tả bằng ngôn ngữ tự nhiên có cấu trúc

- **Đáp án:** **A.** Biểu đồ luồng dữ liệu DFD, Máy trạng thái hữu hạn FSM, Mạng Petri
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0604-005`: theo cách tiếp cận cấu trúc trong IT3180, công cụ đặc tả gồm **DFD, FSM và Mạng Petri**.

---

### Câu 53 (`q-ktpm-lms-ch06-end-008`)

Trong sơ đồ use-case của UML, một usecase A bao gồm (includes) một usecase B có nghĩa là:

- **A.** B không thể được thực hiện mà không có A
- **B.** Hành vi của A luôn phải được chèn vào hành vi của B
- **C.** B được thực hiện đầu tiên sau đó A sẽ được thực hiện
- **D.** Hành vi của B luôn phải được chèn vào hành vi của A

- **Đáp án:** **A.** B không thể được thực hiện mà không có A
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Đáp án gốc trên LMS chọn **A. "B không thể được thực hiện mà không có A"**. *(Cảnh báo quan trọng: xét đúng chuẩn UML 2.0, khi `A` **«include»** `B`, mỗi lần thực hiện `A` bắt buộc phải gọi `B` — tức **D. Hành vi của B luôn phải được chèn vào hành vi của A** mới là định nghĩa chuẩn UML! Rất có thể LMS bị nhầm key giữa A và D — sinh viên cần nắm rõ định nghĩa chuẩn khi thi tự luận/cuối kỳ!)*

---

### Câu 54 (`q-ktpm-lms-ch06-end-009`)

Trong sơ đồ use-case của UML, mối quan hệ tổng quát hoá (generalization relationship) giữa usecase A và usecase B (được hiểu là B là một trường hợp đặc biệt của A) có nghĩa là:

- **A.** A kế thừa tất cả các mối quan hệ từ B
- **B.** B có thể được thực thi thay vì A
- **C.** A không được trừu tượng
- **D.** B kế thừa tất cả các mối quan hệ từ A

- **Đáp án:** **D.** B kế thừa tất cả các mối quan hệ từ A
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong quan hệ tổng quát hóa **`B --|> A`** (`B` là trường hợp đặc biệt của `A`), **`B` kế thừa tất cả các mối quan hệ** (và ngữ nghĩa) từ `A`.

---

### Câu 55 (`q-ktpm-lms-ch06-end-010`)

Hãy mô hình hoá tình huống sau đây bằng biểu đồ UML usecase (2.0): *A mother cooks dinner together with her daughter. In the course of that, the mother always has to mix the cocktail - Một người mẹ nấu bữa tối cùng với con gái, trong quá trình thực hiện điều đó, người mẹ luôn luôn là người thực hiện việc pha chế cốc-tai*.

**Các phương án biểu đồ UML:**

- **Hình (1):** `{abstract} both` nối với `mix cocktails`; `mother` & `daughter` nối với `cook dinner`; `cook dinner` «include» `mix cocktails`
  ![](../diagrams/svg-ktpm-lms-ch06-mom-dau-opt-1.svg)
- **Hình (2):** `daughter` nối với `cook dinner`; `mother` nối với cả `cook dinner` và `mix cocktails`; `cook dinner` «include» `mix cocktails`
  ![](../diagrams/svg-ktpm-lms-ch06-mom-dau-opt-2.svg)
- **Hình (3):** `daughter` & `mother` nối với `cook dinner`; `cook dinner` «include» `mix cocktails` (không nối trực tiếp `mother` với `mix cocktails`)
  ![](../diagrams/svg-ktpm-lms-ch06-mom-dau-opt-3.svg)
- **Hình (4):** `{abstract} both` với bội số **`2`** nối với `cook dinner`; `cook dinner` «include» `mix cocktails`
  ![](../diagrams/svg-ktpm-lms-ch06-mom-dau-opt-4.svg)

- **Đáp án:** **A** *(tương ứng Hình (4): `{abstract} both` với bội số `2` nối `cook dinner` «include» `mix cocktails`)*
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Đáp án chính thức của LMS (`A`) là **Hình (4)**: `{abstract} both` với bội số **`2`** nối với `cook dinner`, `cook dinner` «include» `mix cocktails`. *(Lưu ý học thuật: **Hình (2)** thể hiện sát hơn việc **chỉ mẹ** pha cocktail bằng đường nối trực tiếp `mother — mix cocktails`, còn Hình (4) nhấn mạnh hai người cùng nấu ăn bằng bội số `2`.)*

---

### Câu 56 (`q-ktpm-lms-ch06-end-011`)

Hãy mô hình hoá tình huống sau đây bằng biểu đồ UML usecase (2.0): *A teacher is conducting the interview with her student, in the course of that the teacher always has to grade the student - Một giáo viên thực hiện cuộc phỏng vấn cùng với sinh viên của mình, trong quá trình thực hiện điều đó, người giáo viên luôn luôn là người phải cho điểm sinh viên*.

**Các phương án biểu đồ UML:**

- **Hình (1):** `conduct interview` «extend» `grade`
  ![](../diagrams/svg-ktpm-lms-ch06-tea-stu-opt-ext.svg)
- **Hình (2):** `conduct interview` mũi tên liền (`-->`) `grade`
  ![](../diagrams/svg-ktpm-lms-ch06-tea-stu-opt-arrow.svg)
- **Hình (3):** `conduct interview` «include» `grade` (**chuẩn UML 2.0**)
  ![](../diagrams/svg-ktpm-lms-ch06-tea-stu-opt-inc.svg)
- **Hình (4):** `grade` kế thừa (`--|>`) từ `conduct interview`
  ![](../diagrams/svg-ktpm-lms-ch06-tea-stu-opt-gen.svg)

- **Đáp án:** Hình (3) — `conduct interview` ..> «include» `grade`
- **Nguồn đáp án:** Lời giải AI (tài liệu gốc không kèm đáp án)
- **Giải thích chi tiết:** **Hình (3)** đúng chuẩn UML 2.0:
  - Vì giáo viên **luôn luôn** (*always*) phải cho điểm khi thực hiện phỏng vấn → bắt buộc dùng quan hệ phụ thuộc nét đứt **`«include»`** hướng từ `conduct interview` đến `grade`.
  - Hình (1) sai vì `«extend»` chỉ là hành vi tùy chọn; Hình (2) sai cú pháp (thiếu nét đứt và nhãn `«include»`); Hình (4) sai vì `grade` không phải là một dạng con của `conduct interview`.

---

### Câu 57 (`q-ktpm-lms-ch06-end-012`)

Hãy lựa chọn phát biểu đúng cho biểu đồ sau đây.

![](../diagrams/svg-ktpm-lms-ch06-uc-gen-ab-yz.svg)

- **A.** A và B cùng thực hiện Y cùng nhau
- **B.** A và B thực hiện Z đồng thời
- **C.** A và B có thể thực hiện Y nhưng chỉ có A thực hiện được Z
- **D.** A và B có thể thực hiện Z một cách riêng biệt

- **Đáp án:** **D.** A và B có thể thực hiện Z một cách riêng biệt
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0608-002`: vì `B` kế thừa `A` và `Z` kế thừa `Y`, nên **cả `A` và `B` đều thực hiện được `Z` một cách riêng biệt**.

---

### Câu 58 (`q-ktpm-lms-ch06-end-013`)

Hãy lựa chọn phát biểu đúng cho biểu đồ sau đây.

![](../diagrams/svg-ktpm-lms-ch06-uc-abstract-x-yz.svg)

- **A.** Z kế thừa từ Y, do đó kế thừa cả quan hệ của Y và được coi là một trường hợp đặc biệt của Y, do vậy có thể được thực thi bởi bất kỳ một hậu duệ (con) của . A và B là hậu duệ của X, cho nên có thể thay thế X và thực hiện .
- **B.** A và B có thể thực hiện Z cùng nhau
- **C.** A và B cùng thực hiện Y cùng nhau
- **D.** A và B có thể thực hiện Y một cách riêng biệt nhưng không thể thực hiện Z

- **Đáp án:** **A.** Z kế thừa từ Y, do đó kế thừa cả quan hệ của Y và được coi là một trường hợp đặc biệt của Y, do vậy có thể được thực thi bởi bất kỳ một hậu duệ (con) của . A và B là hậu duệ của X, cho nên có thể thay thế X và thực hiện .
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0608-001`: `Z` kế thừa quan hệ của `Y` (với `{abstract} X`), còn `A` và `B` là hậu duệ của `X` nên cả `A` và `B` đều thay thế `X` để thực hiện `Y` và `Z`.

---

### Câu 59 (`q-ktpm-lms-ch06-end-014`)

Hãy mô hình hoá tình huống sau đây bằng biểu đồ UML usecase (2.0): *The director or his secretary are allowed to make an appointment, but nobydy else - Chỉ giám đốc và thư ký của anh ta là có thể được phép đặt hẹn ngoài ra không có người nào khác có thể*.

**Các phương án biểu đồ UML:**

- **Hình (1):** `director` kế thừa từ `secretary`, cả hai nối với `make appointment`
  ![](../diagrams/svg-ktpm-lms-ch06-dir-sec-opt-1.svg)
- **Hình (2):** Actor `staff` (cụ thể, không abstract) nối với `make appointment`; `secretary`, `director` kế thừa từ `staff`
  ![](../diagrams/svg-ktpm-lms-ch06-dir-sec-opt-2.svg)
- **Hình (3):** Actor `{abstract} staff` nối với `make appointment`; `secretary`, `director` kế thừa từ `staff`
  ![](../diagrams/svg-ktpm-lms-ch06-dir-sec-opt-3.svg)
- **Hình (4):** `secretary` và `director` nối trực tiếp với `make appointment`
  ![](../diagrams/svg-ktpm-lms-ch06-dir-sec-opt-4.svg)

- **Đáp án:** **A** *(tương ứng Hình (3): `{abstract} staff` nối `make appointment`; `secretary` và `director` kế thừa từ `staff`)*
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Đáp án chính thức của LMS (`A`) là **Hình (3)**: dùng actor **`{abstract} staff`** để chỉ duy nhất hai actor con `secretary` và `director` được phép thực hiện `make appointment` (chặn các `staff` khác).

---

### Câu 60 (`q-ktpm-lms-ch06-end-015`)

Lựa chọn các kết hợp có thể có của các actor có thể thực hiện use case B. Lưu ý: ký hiệu `∨` thể hiện toán tử logic **OR** và `∧` thể hiện toán tử logic **AND**.

![](../diagrams/svg-ktpm-lms-ch06-uc-gen-xyab.svg)

- **A.** X
- **B.** Y
- **C.** X ∧ Y
- **D.** X ∨ Y *(bản cào PDF ghi nhầm `∧`)*

- **Đáp án:** D (X ∨ Y)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo sơ đồ: `Y --|> X`, `B --|> A`, `X — A`, `Y — B`. `X` kế thừa xuống `B` (qua `A`), còn `Y` nối trực tiếp với `B`. Vậy actor có thể thực hiện `B` là **`X` hoặc `Y` (`X ∨ Y`)** *(bản cào PDF đánh nhầm ký hiệu `∧` thay cho `∨` ở phương án D; trong `ANS_TEXT` ghi `X Y`)*!

---

### Câu 61 (`q-ktpm-lms-ch06-end-016`)

Lựa chọn các kết hợp có thể có của các actor có thể thực hiện use case B. Lưu ý: ký hiệu `∨` thể hiện toán tử logic **OR** và `∧` thể hiện toán tử logic **AND**.

![](../diagrams/svg-ktpm-lms-ch06-uc-gen-xy-ab.svg)

- **A.** X ∨ Y *(bản cào PDF rơi ký hiệu `∨`)*
- **B.** Y
- **C.** X ∨ Y *(trùng nội dung do OCR)*
- **D.** X

- **Đáp án:** A. X Y; C. X Y
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Sơ đồ **không có** mũi tên kế thừa giữa `X` và `Y`, chỉ có `X — A`, `Y — B`, và `B --|> A`. Đáp án gốc trên LMS đánh dấu **A và C (`X ∨ Y`)** vì văn bản PDF bị lỗi font công thức toán. *(Xét nghiêm ngặt theo UML: `Y` thực hiện được `B` và kế thừa `A`; `X` chỉ nối với `A` nên không tự thực hiện `B` — do đó câu gốc trên LMS có khả năng nhầm key hoặc nhầm chữ `A`/`B`!)*

---

### Câu 62 (`q-ktpm-lms-ch06-end-017`)

Actor T có thể thực hiện use-case nào?

![](../diagrams/svg-ktpm-lms-ch06-uc-actors-srjctu.svg)

- **A.** J
- **B.** C
- **C.** B

- **Đáp án:** **A.** J
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Quan sát đường nối trực tiếp và chiều mũi tên kế thừa: actor **`T`** chỉ nối với **`J`**. Chú ý **`U --|> T`** nghĩa là `U` kế thừa từ `T` (KHÔNG phải chiều ngược lại), nên `T` không kế thừa `C` hay `B` từ `U`! Do đó `T` chỉ thực hiện được **`J`**.

---

### Câu 63 (`q-ktpm-lms-ch06-end-018`)

Đâu là phát biểu đúng?

![](../diagrams/svg-ktpm-lms-ch06-uc-gen-ab.svg)

- **A.** B kế thừa mọi quan hệ từ A
- **B.** B được gọi là base-use-case
- **C.** A không được là abstract
- **D.** A kế thừa mọi quan hệ từ B

- **Đáp án:** **A.** B kế thừa mọi quan hệ từ A
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0605-001`: mũi tên kế thừa từ `B` trỏ về `A` có nghĩa **`B` kế thừa mọi quan hệ từ `A`**.

---

### Câu 64 (`q-ktpm-lms-ch06-end-019`)

Đâu là phát biểu đúng?

![](../diagrams/svg-ktpm-lms-ch06-uc-extend-xab.svg)

- **A.** B mở rộng A
- **B.** Khi thực hiện B có thể hoặc không gọi tới A
- **C.** B luôn luôn gọi tới A
- **D.** A không thể thực hiện mà không có

- **Đáp án:** **B.** Khi thực hiện B có thể hoặc không gọi tới A
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0605-002`: `A` `«extend»` `B` nghĩa là hành vi mở rộng `A` mang tính tùy chọn — **khi thực hiện `B` có thể hoặc không gọi tới `A`**.

---

### Câu 65 (`q-ktpm-lms-ch06-end-020`)

Đâu là phát biểu đúng về quan hệ association giữa một actor và usecase trong biểu đồ UML?

- **A.** Đôi khi được biểu diễn bằng một đường nét đứt
- **B.** Quan hệ này có thể có chiều, thể hiện chiều phụ thuộc của actor vào usecase
- **C.** Quan hệ này có thể có định lượng (cardinalities) thể hiện số lượng actor có thể tham gia vào usecase - định lượng này được ghi chú ở phía đầu của actor

- **Đáp án:** **C.** Quan hệ này có thể có định lượng (cardinalities) thể hiện số lượng actor có thể tham gia vào usecase - định lượng này được ghi chú ở phía đầu của actor
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Câu trùng với `0605-003`: quan hệ association giữa Actor và Use Case luôn là nét liền và có thể gắn bội số (cardinality) ở đầu actor.

---
