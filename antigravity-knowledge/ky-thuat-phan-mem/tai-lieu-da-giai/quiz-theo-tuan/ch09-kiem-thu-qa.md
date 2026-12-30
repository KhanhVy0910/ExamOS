# Quiz LMS Chương 9 — Đảm bảo chất lượng phần mềm, Kiểm thử & Bảo trì

- **Mã bộ đề:** `exam-ktpm-lms-ch09`
- **Số lượng câu hỏi:** **60 câu**
- **Phân bổ nguồn đáp án:** 60 câu chính thức từ LMS Moodle · 0 câu lời giải AI (gốc không kèm đáp án)
- **Môn học:** Nhập môn Công nghệ phần mềm (IT3180 — HUST)

Tổng hợp 60 câu hỏi trắc nghiệm (gồm câu chọn một và câu chọn nhiều đáp án từ bài 9.1–9.8 và Quiz Kết thúc chương 9). Đã tái tạo **2 sơ đồ SVG** (CFG xét kết quả `qt`/`ck` và miền phân lớp tương đương `Toán`–`Lý`) cùng khối mã C++ cho câu `0904-003`, `0904-005`.

---

### Câu 1 (`q-ktpm-lms-0901-001`)

Yếu tố nào sau đây không được xem là khó khăn trong kiểm thử phần mềm

- **A.** Khó đảm bảo được tính đầy đủ của kiểm thử.
- **B.** Việc lựa chọn kĩ thuật kiểm thử phù hợp.
- **C.** Dễ bị ảnh hưởng tâm lý của người kiểm thử.
- **D.** Phụ thuộc vào chất lượng của thiết kế.

- **Đáp án:** **B.** Việc lựa chọn kĩ thuật kiểm thử phù hợp.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Khó khăn bản chất của kiểm thử là: không thể kiểm thử vét cạn (đảm bảo đầy đủ tuyệt đối), tâm lý chủ quan của người kiểm thử/lập trình viên, và sự phụ thuộc vào chất lượng thiết kế/đặc tả. **Lựa chọn kỹ thuật kiểm thử** là nhiệm vụ chuyên môn bình thường có thể giải quyết bằng quy tắc/hướng dẫn.

---

### Câu 2 (`q-ktpm-lms-0901-002`)

Theo định nghĩa của IEEE thì chất lượng của sản phẩm phần mềm không bao gồm

- **A.** Đáp ứng được các yêu cầu của người phát triển.
- **B.** Đạt được mong đợi của khách hàng.
- **C.** Đạt được các yêu cầu đặt ra.
- **D.** Đạt được mong đợi của người dùng.

- **Đáp án:** **A.** Đáp ứng được các yêu cầu của người phát triển.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo định nghĩa chất lượng của **IEEE**, chất lượng phần mềm đo bằng mức độ đáp ứng **yêu cầu đặc tả** và **mong đợi của khách hàng/người dùng** — không phải "yêu cầu cá nhân của người phát triển".

---

### Câu 3 (`q-ktpm-lms-0901-003`)

Lỗi của một phần mềm

- **A.** Là không thõa mãn yêu cầu của khách hàng.
- **B.** Là không đáp ứng về mặt chức năng của sản phẩm.
- **C.** Được phát hiện trực tiếp bởi lập trình viên.
- **D.** Là sự khác biệt giữa sản phẩm với các yêu cầu đặt ra.

- **Đáp án:** **D.** Là sự khác biệt giữa sản phẩm với các yêu cầu đặt ra.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo góc nhìn CNPM, **lỗi phần mềm (defect/bug)** là bất kỳ **sự khác biệt nào giữa hành vi/kết quả thực tế của sản phẩm với các yêu cầu đã đặt ra**.

---

### Câu 4 (`q-ktpm-lms-0901-004`)

Phát biển nào sau đây không đúng đối với mô hình chữ V

- **A.** Validation là kiểm tra xem sản phẩn có thỏa mãn các yêu cầu người dùng hay không.
- **B.** Là mô hình đánh giá chất lượng sản phẩm dựa trên góc nhìn của người dùng cuối.
- **C.** Là mô hình cho hoạt động phát triển và đánh giá chất lượng phần mềm.
- **D.** Verification là xác minh xem hệ thống có được xây dựng đúng hay không.

- **Đáp án:** **B.** Là mô hình đánh giá chất lượng sản phẩm dựa trên góc nhìn của người dùng cuối.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Mô hình chữ V (*V-Model*) là mô hình **phát triển và kiểm thử đối xứng** xuyên suốt mọi pha kỹ thuật (unit, integration, system, acceptance) — **không phải** chỉ đánh giá dưới góc nhìn người dùng cuối.

---

### Câu 5 (`q-ktpm-lms-0901-005`)

Định nghĩa về chất lượng phần mềm được nhìn nhận dưới những góc độ nào?

- **A.** Người dùng, sản xuất, sản phẩm, kinh tế.
- **B.** Người dùng, nhà phát triển, kĩ năng, lợi nhuận.
- **C.** Nhà sản xuất, lợi ích, người phân tích, tiềm năng.
- **D.** Người sử dụng, người phát triển, nhà kinh doanh, người phân tích chiến lược.

- **Đáp án:** **A.** Người dùng, sản xuất, sản phẩm, kinh tế.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo IT3180 Ch.9 (và Garvin/Pressman), chất lượng phần mềm được xem xét từ 4 góc độ: **người dùng (user-based), sản xuất (manufacturing-based), sản phẩm (product-based) và kinh tế/giá trị (value-based)**.

---

### Câu 6 (`q-ktpm-lms-0902-001`)

Kiểm thử hộp trắng

- **A.** Tập trung vào kết quả đầu ra dựa trên dữ liệu đầu vào.
- **B.** Được thực hiện bởi kiểm thử viên.
- **C.** Kiểm thử hoạt động của chương trình dựa vào mô tả chức năng.
- **D.** Chiến lược kiểm thử dựa trên cấu trúc của chương trình.

- **Đáp án:** **D.** Chiến lược kiểm thử dựa trên cấu trúc của chương trình.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Kiểm thử hộp trắng (White-box testing)** là chiến lược thiết kế ca kiểm thử dựa trên **cấu trúc bên trong và mã nguồn** của chương trình.

---

### Câu 7 (`q-ktpm-lms-0902-002`)

Đồ thị luồng điều khiển

- **A.** Là sự liên kết giữa các module trong chương trình được biểu diễn ở dạng đồ thị.
- **B.** Biểu diễn cấu trúc dữ liệu của một đơn vị chương trình.
- **C.** Biểu diễn các đường đi từ điểm bắt đầu đến điểm kết thúc của chương trình.
- **D.** Thể hiện việc tương tác về mặt dữ liệu của chương trình.

- **Đáp án:** **C.** Biểu diễn các đường đi từ điểm bắt đầu đến điểm kết thúc của chương trình.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Đồ thị luồng điều khiển (CFG — Control Flow Graph)** biểu diễn các **đường thực thi có thể có** từ nút bắt đầu (`begin`) đến nút kết thúc (`end`) của một đơn vị chương trình.

---

### Câu 8 (`q-ktpm-lms-0902-003`)

Chọn phát biểu sai đối với kiểm thử luồng điều khiển

- **A.** Với mỗi dữ liệu đầu vào chương trình có thể thực hiện theo các đường dẫn khác nhau.
- **B.** Luồng điều khiển luôn có một điểm bắt đầu và một điểm kết thúc.
- **C.** Luôn kiểm thử được một đường đi (path) từ điểm bắt đầu đến điểm kết thúc của chương trình.
- **D.** Thiết kế các ca kiểm thử nhằm tìm ra các đường dẫn có lỗi.

- **Đáp án:** **C.** Luôn kiểm thử được một đường đi (path) từ điểm bắt đầu đến điểm kết thúc của chương trình.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Phát biểu C **sai**: trong chương trình thực tế có thể tồn tại **đường đi không khả thi (infeasible path)** do mâu thuẫn điều kiện, hoặc vô số đường đi do vòng lặp — nên không phải *mọi* đường đi đều kiểm thử được.

---

### Câu 9 (`q-ktpm-lms-0902-004`)

Phát biểu nào là sai đối với kiểm thử hộp trắng

- **A.** Có thể triển khai ở bước tích hợp các module.
- **B.** Người dùng hệ thống có thể tham gia thực hiện tùy từng giai đoạn cụ thể.
- **C.** Được thực hiện chủ yếu bởi lập trình viên hoặc kiểm thử viên
- **D.** Có thể áp dụng ở giai đoạn kiểm thử đơn vị.

- **Đáp án:** **B.** Người dùng hệ thống có thể tham gia thực hiện tùy từng giai đoạn cụ thể.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Người dùng hệ thống** không đọc mã nguồn để làm kiểm thử hộp trắng; họ chỉ tham gia **kiểm thử chấp nhận (Acceptance Testing / hộp đen)**.

---

### Câu 10 (`q-ktpm-lms-0902-005`)

Phát biểu nào là sai đối với các kĩ thuật thiết kế ca kiểm thử theo kiểm thử hộp trắng

- **A.** Bao phủ điểm sử dụng của biến.
- **B.** Bao phủ lệnh.
- **C.** Bao phủ điểm định nghĩa của biến.
- **D.** Phân vùng tương đương.

- **Đáp án:** **D.** Phân vùng tương đương.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Phân vùng tương đương (Equivalence Partitioning)** là kỹ thuật điển hình của **kiểm thử hộp đen (Black-box testing)**, không phải hộp trắng.

---

### Câu 11 (`q-ktpm-lms-0903-001`)

Kĩ thuật bao phủ lệnh không yêu cầu

- **A.** Mọi câu lệnh đều được thực thi ít nhất một lần.
- **B.** Tìm ra đường đi qua câu lệnh cần xem xét.
- **C.** Các đỉnh trên đồ thị luồng điều khiển phải xuất hiện ít nhất 1 lần trong đường thực thi của chương trình.
- **D.** Cần thực thi ít nhất một nhánh rẽ ở khối câu lệnh điều kiện.

- **Đáp án:** **D.** Cần thực thi ít nhất một nhánh rẽ ở khối câu lệnh điều kiện.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Bao phủ lệnh (Statement Coverage)** chỉ yêu cầu mỗi câu lệnh/đỉnh thực thi ít nhất 1 lần; nó **không bắt buộc** mọi nhánh rẽ true/false của điều kiện phải được đi qua (ví dụ khối `if` không có `else` chỉ cần đi nhánh `true`).

---

### Câu 12 (`q-ktpm-lms-0903-002`)

Sử dụng kĩ thuật bao phủ nhánh trong kiểm thử luồng điều khiển nhằm mục đích

- **A.** Kiểm tra giá trị điều kiện của điểm quyết định phải là true.
- **B.** Câu lệnh điều kiện bất kì luôn được thực hiện ít nhất một lần.
- **C.** Xác định giá trị đầu ra khi chương trình thực hiện câu lệnh điều kiện tương ứng.
- **D.** Đảm bảo các nhánh tại điểm quyết định ở trên đồ thị luồng điều khiển phải được xem xét.

- **Đáp án:** **D.** Đảm bảo các nhánh tại điểm quyết định ở trên đồ thị luồng điều khiển phải được xem xét.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Bao phủ nhánh (Branch / Decision Coverage)** đòi hỏi mỗi **nhánh kết quả (`true` và `false`) của từng điểm quyết định** trên CFG đều được thực thi ít nhất 1 lần.

---

### Câu 13 (`q-ktpm-lms-0903-003`)

Phát biểu nào là sai đối với kĩ thuật bao phủ nhánh

- **A.** Không đảm bảo tìm được giá trị của dữ liệu để tất cả các nhánh rẽ đều được xét.
- **B.** Luôn thiết kế được đường đi tương ứng với các nhánh rẽ.
- **C.** Các nhánh rẽ làm mọi câu lệnh đều được thực thi ít nhất một lần.
- **D.** Bao phủ nhánh đảm bảo bảo phủ lệnh.

- **Đáp án:** **B.** Luôn thiết kế được đường đi tương ứng với các nhánh rẽ.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Phát biểu B **sai**: vì có thể tồn tại nhánh **không khả thi (dead branch / unreachable code)** nên không thể khẳng định *luôn* thiết kế được đường đi cho mọi nhánh rẽ.

---

### Câu 14 (`q-ktpm-lms-0903-004`)

Các tiêu chí nào không dùng để lựa chọn đường dẫn chương trình trong kiểm thử luồng điều khiển

- **A.** Đảm bảo mọi miền dữ liệu đầu vào của hệ thống đều được xem xét.
- **B.** Đảm bảo mọi câu lệnh trong chương trình đều được thực thi.
- **C.** Đảm bảo mọi giá trị điều kiện true/false ở câu lệnh điều kiện đều được kiểm tra.
- **D.** Bao phủ các đường dẫn.

- **Đáp án:** **A.** Đảm bảo mọi miền dữ liệu đầu vào của hệ thống đều được xem xét.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Kiểm thử luồng điều khiển (hộp trắng) dựa vào câu lệnh, nhánh điều kiện và đường dẫn trong code; **bao phủ mọi miền dữ liệu đầu vào** là mục tiêu của **kiểm thử hộp đen**.

---

### Câu 15 (`q-ktpm-lms-0903-005`)

Trong kiểm thử hộp trắng với luồng điều khiển

- **A.** Bao phủ lệnh luôn được đảm bảo trong mọi trường hợp.
- **B.** Có thể xét bao phủ nhánh và bao phủ lệnh thay thế cho bao phủ đường dẫn.
- **C.** Tiêu chí mạnh nhất là bao phủ mọi đường dẫn.
- **D.** Tiêu chí bao phủ nhánh còn được gọi là bao phủ điểm quyết định.

- **Đáp án:** **C.** Tiêu chí mạnh nhất là bao phủ mọi đường dẫn.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong thứ bậc các tiêu chí bao phủ luồng điều khiển: `Statement Coverage ≤ Branch Coverage ≤ Path Coverage`. **Bao phủ mọi đường dẫn (Path Coverage)** là tiêu chí mạnh nhất.

---

### Câu 16 (`q-ktpm-lms-0905-001`)

Phát biểu nào là sai đối với phương pháp kiểm thử hộp đen

- **A.** Kiểm thử hộp đen dựa trên yêu cầu và chức năng của chương trình.
- **B.** Cấu trúc của đơn vị chương trình quyết định đến việc thiết kế các test case.
- **C.** Được thực hiện bởi kiểm thử viên.
- **D.** Không xác định được việc sẽ kiểm soát lỗi như thế nào.

- **Đáp án:** **B.** Cấu trúc của đơn vị chương trình quyết định đến việc thiết kế các test case.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Phát biểu B **sai**: kiểm thử hộp đen **không quan tâm đến cấu trúc bên trong của mã nguồn** mà chỉ dựa trên đặc tả yêu cầu đầu vào – đầu ra.

---

### Câu 17 (`q-ktpm-lms-0905-002`)

Kĩ thuật phân lớp tương đương trong phương pháp kiểm thử hộp đen

- **A.** Dựa vào miền dữ liệu đầu vào và đầu ra.
- **B.** Hệ thống sẽ hoạt động theo cách khác nhau tùy thuộc vào dữ liệu thuộc lớp nào.
- **C.** Luôn có thể xác định lớp dựa theo miền dữ liệu hợp lệ hoặc không hợp lệ.
- **D.** Hành vi của hệ thống là đối với mọi điểm thuộc lớp tương đương có thể khác nhau.

- **Đáp án:** **A.** Dựa vào miền dữ liệu đầu vào và đầu ra.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Phân lớp tương đương** chia **miền dữ liệu đầu vào và đầu ra** thành các lớp mà hệ thống được kỳ vọng xử lý đồng nhất.

---

### Câu 18 (`q-ktpm-lms-0905-003`)

Đâu không được xem là nhược điểm của kĩ thuật phân lớp tương đương trong phương pháp kiểm thử hộp đen là

- **A.** Phụ thuộc vào kiến trúc của đơn vị chương trình.
- **B.** Không quan tâm đến một số giá trị không hợp lệ.
- **C.** Phụ thuộc vào kinh nghiệm của người kiểm thử.
- **D.** Việc thiết kế các ca kiểm thử sẽ phức tạp nếu các dữ liệu không còn độc lập.

- **Đáp án:** **A.** Phụ thuộc vào kiến trúc của đơn vị chương trình.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Phân lớp tương đương là kỹ thuật hộp đen nên **hoàn toàn không phụ thuộc vào kiến trúc/cấu trúc mã nguồn** của chương trình.

---

### Câu 19 (`q-ktpm-lms-0905-004`)

Các phương pháp thiết kế ca kiểm thử đối với phương pháp kiểm thử hộp đen

- **A.** Phân tích giá trị của biến, sử dụng bảng quyết định, kiểm thử trạng thái hệ thống.
- **B.** Kiểm thử trạng thái, phân miền giá trị, sử dụng bảng quyết định, xác định giá trị biên.
- **C.** Xác định giá trị biên, kiểm thử hoạt động, phân chia miền tương đương, sử dụng bảng quyết định.
- **D.** Phân lớp tương đương, phân tích giá trị biên, sử dụng bảng quyết định, kiểm thử trạng thái.

- **Đáp án:** **D.** Phân lớp tương đương, phân tích giá trị biên, sử dụng bảng quyết định, kiểm thử trạng thái.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Bộ 4 kỹ thuật chuẩn của kiểm thử hộp đen gồm: **phân lớp tương đương (EP), phân tích giá trị biên (BVA), bảng quyết định (Decision Table), và kiểm thử chuyển trạng thái (State Transition)**.

---

### Câu 20 (`q-ktpm-lms-0905-005`)

Kĩ thuật phân lớp tương đương trong phương pháp kiểm thử hộp đen thực hiện những bước nào sau đây

- **A.** Lấy giá trị bất kì miền giá trị để xây dựng ca kiểm thử.
- **B.** Cần xác định tính hợp lệ của dữ liệu đầu vào.
- **C.** Xác định các lớp tương đương từ giá trị đầu vào và đầu ra.
- **D.** Xác định các giá trị nằm ở miền giao của mỗi lớp để đảm bảo tính chính xác của ca kiểm thử.

- **Đáp án:** **C.** Xác định các lớp tương đương từ giá trị đầu vào và đầu ra.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trọng tâm của phân lớp tương đương là **xác định các lớp tương đương từ miền giá trị đầu vào và đầu ra** (rồi chọn đại diện từng lớp để sinh test case).

---

### Câu 21 (`q-ktpm-lms-0907-001`) *(Chọn nhiều đáp án)*

Đâu được xem là các vấn đề mấu chốt trong đảm bảo chất lượng phần mềm

- **A.** Quan điểm về chất lượng của người dùng và đội phát triển là khác nhau.
- **B.** Việc phát triển phần mềm không tuân thủ theo một quy trình đầy đủ.
- **C.** Các tiêu chí để đảm bảo cho chương trình tái sử dụng và dễ bảo trì lại mâu thuẫn với tín.
- **D.** Đặc tả phần mềm không đầy đủ và nhất quán.

- **Đáp án:** A. Quan điểm về chất lượng của người dùng và đội phát triển là khác nhau.; D. Đặc tả phần mềm không đầy đủ và nhất quán.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Các vấn đề mấu chốt trong SQA gồm **sự khác biệt quan điểm chất lượng giữa người dùng và đội phát triển** (**A**), **đặc tả thiếu/mâu thuẫn** (**D**) và mâu thuẫn giữa các tiêu chí chất lượng *(lưu ý `ANS_TEXT` LMS liệt kê cả ý C bị cắt chữ, key chính chấm A và D)*.

---

### Câu 22 (`q-ktpm-lms-0907-002`) *(Chọn nhiều đáp án)*

Hoạt động quản lý dự án trong quy trình đảm bảo chất lượng phần mềm cần xác định

- **A.** Các kết quả cần đạt được của phần mềm.
- **B.** Các thủ tục kiểm thử và đảm bảo chất lượng.
- **C.** Các nguồn lực cần thiết cho đảm bảo chất lượng.
- **D.** Các mục tiêu và tiêu chí chất lượng.

- **Đáp án:** B. Các thủ tục kiểm thử và đảm bảo chất lượng.; C. Các nguồn lực cần thiết cho đảm bảo chất lượng.; D. Các mục tiêu và tiêu chí chất lượng.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Hoạt động quản lý dự án trong SQA cần xác định: **mục tiêu & tiêu chí chất lượng (D)**, **thủ tục kiểm thử/SQA (B)**, và **nguồn lực cần thiết (C)**.

---

### Câu 23 (`q-ktpm-lms-0907-003`) *(Chọn nhiều đáp án)*

Phát biểu nào sau đây là đúng với quy trình đảm bảo chất lượng phần mềm

- **A.** Phụ thuộc vào yêu cầu cụ thể của khách hàng.
- **B.** Xác định xem sản phẩm hoặc dịch vụ đang được phát triển có đạt được các yêu cầu theo đặc tả ban đầu hay không.
- **C.** Là việc phối hợp giữa đội ngũ phát triển và khách hàng.
- **D.** Quy trình đảm bảo chất lượng là một quy trình mang tính hệ thống.

- **Đáp án:** B. Xác định xem sản phẩm hoặc dịch vụ đang được phát triển có đạt được các yêu cầu theo đặc tả ban đầu hay không.; D. Quy trình đảm bảo chất lượng là một quy trình mang tính hệ thống.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** SQA là một **quy trình có tính hệ thống (D)** nhằm **xác định sản phẩm/dịch vụ có đạt yêu cầu theo đặc tả ban đầu hay không (B)**.

---

### Câu 24 (`q-ktpm-lms-0907-004`) *(Chọn nhiều đáp án)*

Quy trình kiểm thử trong đảm bảo chất lượng phần mềm gồm các hoạt động nào sau đây

- **A.** Thực thi kiểm thử.
- **B.** Chuẩn bị, lên kế hoạch kiểm thử.
- **C.** Đánh giá kết quả kiểm thử.
- **D.** Quản lý kiểm thử.

- **Đáp án:** A. Thực thi kiểm thử.; B. Chuẩn bị, lên kế hoạch kiểm thử.; D. Quản lý kiểm thử.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo sơ đồ LMS Ch.9, quy trình kiểm thử gồm **quản lý kiểm thử (D)**, **chuẩn bị/lên kế hoạch kiểm thử (B)** và **thực thi kiểm thử (A)** (đánh giá kết quả nằm bên trong bước thực thi).

---

### Câu 25 (`q-ktpm-lms-0907-005`) *(Chọn nhiều đáp án)*

Đảm bảo chất lượng phần mềm liên quan đến các quy trình nào trong vòng đời phát triển phần mềm

- **A.** Quản lý cấu hình.
- **B.** Quản lý dự án.
- **C.** Quản lý yêu cầu.
- **D.** Quản lý mã nguồn.

- **Đáp án:** A. Quản lý cấu hình.; B. Quản lý dự án.; C. Quản lý yêu cầu.; D. Quản lý mã nguồn.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** SQA là hoạt động bao trùm liên quan đến **tất cả** các quy trình: **quản lý dự án, quản lý yêu cầu, quản lý cấu hình và quản lý mã nguồn**.

---

### Câu 26 (`q-ktpm-lms-0908-001`) *(Chọn nhiều đáp án)*

Các hình thức của bảo trì

- **A.** Bảo trì để cải tiến.
- **B.** Bảo trì để phòng ngừa.
- **C.** Bảo trì để thích hợp.
- **D.** Bảo trì để tu sửa.

- **Đáp án:** C. Bảo trì để thích hợp.; D. Bảo trì để tu sửa.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo slide LMS bài 9.6, hai hình thức chính được chấm trong câu này là **Bảo trì tu sửa (Corrective — D)** và **Bảo trì thích hợp (Adaptive — C)**. *(Ghi chú: trong lý thuyết đầy đủ có 4 loại: Corrective, Adaptive, Perfective/cải tiến, Preventive/phòng ngừa.)*

---

### Câu 27 (`q-ktpm-lms-0908-002`) *(Chọn nhiều đáp án)*

Mục đích của bảo trì là

- **A.** Sửa đổi một phần mềm đã được phát triển .
- **B.** Cải thiện hiệu quả của sản phẩm.
- **C.** Thay đổi phần mềm theo yêu cầu mới của khách hàng .
- **D.** Hiệu chỉnh lỗi của phần mềm.

- **Đáp án:** A. Sửa đổi một phần mềm đã được phát triển .; B. Cải thiện hiệu quả của sản phẩm.; D. Hiệu chỉnh lỗi của phần mềm.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo đáp án gốc LMS, mục đích bảo trì gồm **sửa đổi phần mềm đã phát triển (A)**, **hiệu chỉnh lỗi (D)** và **cải thiện hiệu quả sản phẩm (B)** *(chú ý key LMS loại C)*.

---

### Câu 28 (`q-ktpm-lms-0908-003`) *(Chọn nhiều đáp án)*

Bảo trì để thích hợp nhằm mục đích tu chỉnh phần mềm theo các thay đổi đến từ các nguyên nhân

- **A.** Thay đổi yêu cầu của khách hàng
- **B.** Thay đổi phần mềm (môi trường, hệ thống)
- **C.** Thay đổi về cấu trúc hệ thống
- **D.** Thay đổi phần cứng

- **Đáp án:** B. Thay đổi phần mềm (môi trường, hệ thống); C. Thay đổi về cấu trúc hệ thống; D. Thay đổi phần cứng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Bảo trì thích hợp (Adaptive Maintenance)** điều chỉnh phần mềm theo các thay đổi của **phần cứng (D), phần mềm/hệ điều hành/môi trường (B) và cấu trúc hệ thống (C)** (không phải yêu cầu nghiệp vụ mới của khách hàng).

---

### Câu 29 (`q-ktpm-lms-0908-004`) *(Chọn nhiều đáp án)*

Bảo trì sửa lỗi là khắc phục các khiếm khuyết trong phần mềm đến từ các nguyên nhân

- **A.** Sơ ý của người lập trình hoặc kiểm thử viên
- **B.** Dự phòng các trường hợp có thể xảy ra
- **C.** Hiểu nhầm giữa khách hàng và kĩ sư phần mềm
- **D.** Thiết kế sai

- **Đáp án:** A. Sơ ý của người lập trình hoặc kiểm thử viên; C. Hiểu nhầm giữa khách hàng và kĩ sư phần mềm; D. Thiết kế sai
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Bảo trì sửa lỗi (Corrective Maintenance)** xử lý khiếm khuyết phát sinh từ **sơ ý khi code/test (A)**, **hiểu nhầm yêu cầu giữa khách hàng và kỹ sư (C)** và **thiết kế sai (D)**.

---

### Câu 30 (`q-ktpm-lms-0908-005`) *(Chọn nhiều đáp án)*

Bảo trì cải tiến nhằm mục đích thay đổi phần mềm ngày càng hoàn thiện, hợp lý và đầy đủ hơn theo các nguyên nhân

- **A.** Thay đổi môi trường
- **B.** Mở rộng chức năng
- **C.** Cải tiến nghiệp vụ
- **D.** Nâng cao hiệu suất

- **Đáp án:** B. Mở rộng chức năng; C. Cải tiến nghiệp vụ; D. Nâng cao hiệu suất
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Bảo trì cải tiến (Perfective Maintenance)** hướng tới **mở rộng chức năng (B)**, **cải tiến nghiệp vụ (C)** và **nâng cao hiệu suất (D)** (thay đổi môi trường thuộc *Adaptive*).

---

### Câu 31 (`q-ktpm-lms-ch09-end-001`) *(Chọn nhiều đáp án)*

Bài toán kiểm thử hộp đen với kĩ thuật phân lớp tương đương có

- **A.** Yêu cầu kết quả đầu ra
- **B.** Miền dữ liệu đầu vào
- **C.** Sơ đồ luồng điều khiển
- **D.** Mã nguồn của chương trình

- **Đáp án:** A. Yêu cầu kết quả đầu ra; B. Miền dữ liệu đầu vào
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Kiểm thử hộp đen bằng phân lớp tương đương chỉ cần **miền dữ liệu đầu vào (B)** và **yêu cầu kết quả đầu ra (A)** — không cần mã nguồn hay CFG.

---

### Câu 32 (`q-ktpm-lms-ch09-end-002`) *(Chọn nhiều đáp án)*

Việc kiểm thử trong đảm bảo chất lượng phần mềm

- **A.** Có thể thực hiện trong các pha riêng biệt hoặc lồng nhau
- **B.** Là nền tảng của quy trình đảm bảo chất lượng
- **C.** Ở nhiều mức độ khác nhau của sản phẩm
- **D.** Cho các khía cạnh như hiệu năng, độ ổn định, khả năng tương tác

- **Đáp án:** A. Có thể thực hiện trong các pha riêng biệt hoặc lồng nhau; B. Là nền tảng của quy trình đảm bảo chất lượng; C. Ở nhiều mức độ khác nhau của sản phẩm; D. Cho các khía cạnh như hiệu năng, độ ổn định, khả năng tương tác
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Cả 4 phát biểu A, B, C, D đều đúng về vai trò và đặc điểm của kiểm thử trong quy trình SQA.

---

### Câu 33 (`q-ktpm-lms-ch09-end-003`) *(Chọn nhiều đáp án)*

Quản lý mã nguồn làm tăng hiệu quả cho đảm bảo chất lượng phần mềm vì

- **A.** Mã nguồn thống nhất sẽ giúp cho việc bảo trì sản phẩm sẽ dễ dàng hơn
- **B.** Cải tiến được kĩ năng thành viên của đội dự án
- **C.** Các nhóm/thành viên có thể làm việc một cách độc lập
- **D.** Cho phép phát hiện lỗi sớm và giảm thiểu tác động của lỗi lên các thành phần phụ thuộc khác

- **Đáp án:** A. Mã nguồn thống nhất sẽ giúp cho việc bảo trì sản phẩm sẽ dễ dàng hơn; D. Cho phép phát hiện lỗi sớm và giảm thiểu tác động của lỗi lên các thành phần phụ thuộc khác
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Quản lý mã nguồn giúp SQA hiệu quả hơn nhờ **mã nguồn thống nhất dễ bảo trì (A)** và **phát hiện lỗi sớm, giảm tác động dây chuyền (D)**. *(Ghi chú: `ANS_TEXT` LMS liệt kê thêm cả ý B, nhưng key chấm A và D.)*

---

### Câu 34 (`q-ktpm-lms-ch09-end-004`) *(Chọn nhiều đáp án)*

Ưu điểm của kĩ thuật phân lớp tương đương trong phương pháp kiểm thử hộp đen là

- **A.** Có thể lấy giá trị bất kỳ trong miền dữ liệu đã được xác định
- **B.** Giảm số lượng ca kiểm thử cần thiết kế
- **C.** Không cần phải xét toàn bộ miền dữ liệu đầu vào
- **D.** Đảm bảo mỗi miền dữ liệu đều có thể được kiểm thử

- **Đáp án:** B. Giảm số lượng ca kiểm thử cần thiết kế; C. Không cần phải xét toàn bộ miền dữ liệu đầu vào; D. Đảm bảo mỗi miền dữ liệu đều có thể được kiểm thử
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Ưu điểm của phân lớp tương đương: **không cần vét cạn toàn bộ miền đầu vào (C)**, **giảm số lượng test case (B)** mà vẫn **đảm bảo đại diện cho mỗi miền dữ liệu (D)**.

---

### Câu 35 (`q-ktpm-lms-ch09-end-005`) *(Chọn nhiều đáp án)*

Quản lý cấu hình trong đảm bảo chất lượng phần mềm nhằm mục đích

- **A.** Đảm bảo cho các nhóm phát triển có thể làm việc trên cùng mã nguồn
- **B.** Xác định lỗi xuất hiện ở mã nguồn nào
- **C.** Tạo điều kiện cho việc kiểm thử tự động
- **D.** Các phiên bản không bị ảnh hưởng bởi lỗi cấu trúc

- **Đáp án:** A. Đảm bảo cho các nhóm phát triển có thể làm việc trên cùng mã nguồn; B. Xác định lỗi xuất hiện ở mã nguồn nào; C. Tạo điều kiện cho việc kiểm thử tự động
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo đáp án gốc LMS: quản lý cấu hình hỗ trợ SQA bằng cách cho phép **nhiều nhóm cùng làm việc trên chung mã nguồn (A)**, **truy vết lỗi nằm ở mã nguồn nào (B)** và **tạo điều kiện kiểm thử tự động (C)**. *(Lưu ý: `ANS_TEXT` gốc liệt kê cả D.)*

---

### Câu 36 (`q-ktpm-lms-ch09-end-006`) *(Chọn nhiều đáp án)*

Hiểu về phần mềm đã có để bảo trì phần mềm có nghĩa là

- **A.** Hiểu về mã nguồn của chương trình
- **B.** Hiểu về đối tượng người dùng
- **C.** Nắm bắt đặc tả và điều kiện kiểm thử
- **D.** Cần nắm vững các chức năng của hệ thống

- **Đáp án:** A. Hiểu về mã nguồn của chương trình; C. Nắm bắt đặc tả và điều kiện kiểm thử; D. Cần nắm vững các chức năng của hệ thống
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Để bảo trì phần mềm đã có, kỹ sư cần hiểu **mã nguồn (A)**, **đặc tả và điều kiện kiểm thử (C)** cùng **các chức năng hiện có của hệ thống (D)**.

---

### Câu 37 (`q-ktpm-lms-ch09-end-007`) *(Chọn nhiều đáp án)*

Hoạt động chính của chuẩn bị kiểm thử bao gồm

- **A.** Ghi nhật kí kiểm thử
- **B.** Thiết lập môi trường cần thiết
- **C.** Thiết kế các ca kiểm thử
- **D.** Phân tích yêu cầu chức năng

- **Đáp án:** B. Thiết lập môi trường cần thiết; C. Thiết kế các ca kiểm thử; D. Phân tích yêu cầu chức năng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo key LMS, chuẩn bị kiểm thử gồm **phân tích yêu cầu chức năng (D)**, **thiết kế ca kiểm thử (C)** và **thiết lập môi trường (B)**. (Ghi nhật ký kiểm thử thuộc lúc thực thi.)

---

### Câu 38 (`q-ktpm-lms-ch09-end-008`) *(Chọn nhiều đáp án)*

Phát biểu nào sau đây là đúng đối với bảo trì phòng ngừa

- **A.** Sửa dổi để thích hợp với các yêu cầu có thể có trong tương lai của người dùng
- **B.** Sửa lỗi của hệ thống
- **C.** Cần hiểu về thiết kế và lập trình lại
- **D.** Tính đến việc mở rộng hoặc thay đổi trong tương lai

- **Đáp án:** A. Sửa dổi để thích hợp với các yêu cầu có thể có trong tương lai của người dùng; C. Cần hiểu về thiết kế và lập trình lại; D. Tính đến việc mở rộng hoặc thay đổi trong tương lai
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Bảo trì phòng ngừa (Preventive Maintenance)** giúp hệ thống **thích nghi với yêu cầu/mở rộng có thể xảy ra trong tương lai (A, D)** và **cần hiểu rõ thiết kế/lập trình lại (C)** — không phải sửa lỗi hiện tại (B là *Corrective*).

---

### Câu 39 (`q-ktpm-lms-ch09-end-009`) *(Chọn nhiều đáp án)*

Thực hiện kiểm thử bao gồm

- **A.** Phân tích các kết quả thực thi
- **B.** Thực thi các ca kiểm thử
- **C.** Thiết kế ca kiểm thử theo yêu cầu
- **D.** Thu thập và ghi nhận lỗi

- **Đáp án:** A. Phân tích các kết quả thực thi; B. Thực thi các ca kiểm thử; D. Thu thập và ghi nhận lỗi
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Thực hiện kiểm thử gồm **thực thi test case (B)**, **phân tích kết quả (A)** và **thu thập/ghi nhận lỗi (D)** (thiết kế test case thuộc bước *chuẩn bị*).

---

### Câu 40 (`q-ktpm-lms-ch09-end-010`)

Quy trình bảo trì được tiến hành như thế nào

- **A.** Tập trung vào bước kiểm thử và sửa lỗi
- **B.** Chú ý đến thiết kế hệ thống và lập trình
- **C.** Tuân theo các pha như quá trình phát triển phần mềm
- **D.** Cần thiết kế lại trước khi lập trình

- **Đáp án:** **C.** Tuân theo các pha như quá trình phát triển phần mềm
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Mỗi yêu cầu bảo trì dù nhỏ hay lớn đều **tuân theo đầy đủ các pha tương tự quy trình phát triển phần mềm** (phân tích tác động → thiết kế → lập trình → kiểm thử → cập nhật tài liệu).

---

### Câu 41 (`q-ktpm-lms-ch09-end-011`)

Thứ tự các bước để giải quyết bài toán kiểm thử hộp trắng với luồng điều khiển là

- **A.** Vẽ đồ thị CFG tương ứng với đoạn chương trình đã cho. Xác định các đường đi (nhánh rẽ/câu lệnh) tương ứng theo yêu cầu. Xác định các giá trị đầu vào tương ứng theo các đường đi (nhánh rẽ/câu lệnh). Thực hiện các test case.
- **B.** Vẽ đồ thị CFG tương ứng với đoạn chương trình đã cho. Xác định các đường đi (nhánh rẽ/câu lệnh) tương ứng theo yêu cầu. Xác định các giá trị đầu vào tương ứng theo các đường đi (nhánh rẽ/câu lệnh). Xác định các test case.
- **C.** Thiết kế các test case. Vẽ đồ thị CFG tương ứng với đoạn chương trình đã cho. Xác định các đường đi (nhánh rẽ/câu lệnh) tương ứng theo yêu cầu. Xác định các giá trị đầu vào tương ứng theo các đường đi (nhánh rẽ/câu lệnh).
- **D.** Vẽ đồ thị CFG tương ứng với đoạn chương trình đã cho. Thiết kế các test case. Xác định các đường đi (nhánh rẽ/câu lệnh) tương ứng theo yêu cầu. Xác định các giá trị đầu vào tương ứng theo các đường đi (nhánh rẽ/câu lệnh).

- **Đáp án:** **B.** Vẽ đồ thị CFG tương ứng với đoạn chương trình đã cho. Xác định các đường đi (nhánh rẽ/câu lệnh) tương ứng theo yêu cầu. Xác định các giá trị đầu vào tương ứng theo các đường đi (nhánh rẽ/câu lệnh). Xác định các test case.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Quy trình thiết kế test case hộp trắng với CFG theo đúng thứ tự: **Vẽ CFG → Xác định đường đi/nhánh cần phủ → Tìm giá trị đầu vào cho từng đường đi → Xác định các test case (gồm đầu ra mong đợi)**.

---

### Câu 42 (`q-ktpm-lms-ch09-end-012`) *(Chọn nhiều đáp án)*

Quản lý yêu cầu trong quy trình đảm bảo chất lượng phần mềm cần thực hiện các hoạt động

- **A.** Nắm bắt các vấn đề của dự án
- **B.** Xác định các hạn chế và ngoại lệ từ yêu cầu
- **C.** Cung cấp cơ sở cho các ước tính dự án, phát triển mã nguồn và các quy trình kiểm chứng
- **D.** Xác định chức năng của hệ thống

- **Đáp án:** A. Nắm bắt các vấn đề của dự án; B. Xác định các hạn chế và ngoại lệ từ yêu cầu; C. Cung cấp cơ sở cho các ước tính dự án, phát triển mã nguồn và các quy trình kiểm chứng; D. Xác định chức năng của hệ thống
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Cả 4 hoạt động A, B, C, D đều thuộc quản lý yêu cầu trong quy trình đảm bảo chất lượng phần mềm.

---

### Câu 43 (`q-ktpm-lms-ch09-end-013`)

Chất lượng của sản phẩm phần mềm cần

- **A.** Thõa mãn tất cả các yêu cầu của khách hàng
- **B.** Mang lại lợi ích cho người phát triển .
- **C.** Phù hợp với các mục đích đặt ra
- **D.** Đáp ứng được các yêu cầu kĩ thuật của nó

- **Đáp án:** **D.** Đáp ứng được các yêu cầu kĩ thuật của nó
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo đáp án gốc trên LMS, chất lượng sản phẩm trước hết phải **đáp ứng được các yêu cầu kỹ thuật của nó (D)** (tương ứng định nghĩa *conformance to specifications*).

---

### Câu 44 (`q-ktpm-lms-ch09-end-014`) *(Chọn nhiều đáp án)*

Các mục đích chính của quản lý kiểm thử trong đảm bảo chất lượng phần mềm

- **A.** Lên kế hoạch kiểm thử và xác định rủi ro
- **B.** Đánh giá chất lượng và viết báo cáo
- **C.** Xác định các chiến lược kiểm thử
- **D.** Phân công công việc và đào tạo

- **Đáp án:** A. Lên kế hoạch kiểm thử và xác định rủi ro; B. Đánh giá chất lượng và viết báo cáo; C. Xác định các chiến lược kiểm thử; D. Phân công công việc và đào tạo
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Cả 4 hoạt động A, B, C, D đều là mục đích chính của công tác quản lý kiểm thử (Test Management).

---

### Câu 45 (`q-ktpm-lms-ch09-end-015`) *(Chọn nhiều đáp án)*

Thao tác kiểm thử cần chú ý đến

- **A.** Cấu trúc của chương trình
- **B.** Thiết kế kết quả đầu ra
- **C.** Môi trường phát triển
- **D.** Yếu tố hồi quy

- **Đáp án:** A. Cấu trúc của chương trình; D. Yếu tố hồi quy
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Key LMS chọn **cấu trúc chương trình (A)** và **yếu tố hồi quy (D)** *(ghi chú: `ANS_TEXT` gốc liệt kê thêm cả B — thiết kế kết quả đầu ra)*.

---

### Câu 46 (`q-ktpm-lms-ch09-end-016`)

Mô hình chữ V cho phép đánh giá chất lượng phần mềm qua

- **A.** Các hoạt động trong tiến trình xây dựng phần mềm
- **B.** Các hoạt động phân tích và kiểm thử
- **C.** Các hoạt động kiểm chứng và xác nhận
- **D.** Các pha phát triển bởi các hoạt động kiểm thử tương ứng

- **Đáp án:** **D.** Các pha phát triển bởi các hoạt động kiểm thử tương ứng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Mô hình chữ V** gắn kết trực tiếp **từng pha phát triển ở nhánh trái** (phân tích, thiết kế kiến trúc, thiết kế chi tiết, lập trình) với **hoạt động kiểm thử tương ứng ở nhánh phải** (chấp nhận, hệ thống, tích hợp, đơn vị).

---

### Câu 47 (`q-ktpm-lms-ch09-end-017`) *(Chọn nhiều đáp án)*

Đối với các loại hình bảo trì khác nhau

- **A.** Cần sử dụng và cập nhật các tài liệu đặc tả trong quá trình bảo trì
- **B.** Khi thêm chức năng trong bảo trì cần phải tiến hành các bước thiết kế, lập trình, kiểm thử
- **C.** Các thành phần của hệ thống có thể bảo trì một cách độc lập
- **D.** Để tu sửa phần mềm cần thực hiện thao tác lập trình và kiểm thử

- **Đáp án:** A. Cần sử dụng và cập nhật các tài liệu đặc tả trong quá trình bảo trì; B. Khi thêm chức năng trong bảo trì cần phải tiến hành các bước thiết kế, lập trình, kiểm thử; D. Để tu sửa phần mềm cần thực hiện thao tác lập trình và kiểm thử
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Mọi hình thức bảo trì đều đòi hỏi **cập nhật tài liệu đặc tả (A)**, **lập trình & kiểm thử khi tu sửa (D)**, và **thiết kế + lập trình + kiểm thử khi thêm chức năng (B)**.

---

### Câu 48 (`q-ktpm-lms-ch09-end-018`) *(Chọn nhiều đáp án)*

Quá trình bảo trì phần mềm cần

- **A.** Sử dụng môi trường cũ để thực hiện việc kiểm thử
- **B.** Cập nhật các tài liệu mô tả tương ứng với công tác bảo trì
- **C.** Kiểm thử tính nhất quán của các thành phần bằng kiểm thử tích hợp
- **D.** Sử dụng các ca kiểm thử và dữ liệu kiểm thử trước để kiểm thử lại hệ thống

- **Đáp án:** B. Cập nhật các tài liệu mô tả tương ứng với công tác bảo trì; C. Kiểm thử tính nhất quán của các thành phần bằng kiểm thử tích hợp; D. Sử dụng các ca kiểm thử và dữ liệu kiểm thử trước để kiểm thử lại hệ thống
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Bảo trì cần **cập nhật tài liệu (B)**, **kiểm thử tích hợp để đảm bảo nhất quán (C)** và **chạy lại test case/dữ liệu kiểm thử cũ — kiểm thử hồi quy (D)**.

---

### Câu 49 (`q-ktpm-lms-ch09-end-019`)

Phát biểu nào là sai về kiểm thử

- **A.** Một ca kiểm thử được gọi là đạt nếu nó trả về đúng kết quả như trong thiết kế
- **B.** Một kiểm thử có kết quả đạt không mang lại nhiều ý nghĩa trong việc phát hiện lỗi
- **C.** Tập các ca kiểm thử cho một chức năng hoặc một nhóm chức năng của phần mềm được gọi là một test suite
- **D.** Ca kiểm thử là một cặp giá trị đầu vào và giá trị đầu ra khi thực hiện kiểm thử

- **Đáp án:** **D.** Ca kiểm thử là một cặp giá trị đầu vào và giá trị đầu ra khi thực hiện kiểm thử
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Phát biểu D **sai** ở chỗ không chính xác khái niệm "đầu ra thực tế khi thực hiện": một **test case chuẩn** gồm bộ đầu vào, điều kiện tiền đề và **kết quả đầu ra *mong đợi*** (expected output), không chỉ là đầu ra thu được khi chạy.

---

### Câu 50 (`q-ktpm-lms-ch09-end-020`)

Phát biểu nào là sai cho hoạt động kiểm thử

- **A.** Có hai kĩ thuật kiểm thử cơ bản, đó là: kiểm thử hộp đen và kiểm thử hộp trắng
- **B.** Hoạt động kiểm thử cần được tiến hành trực tiếp trên chương trình
- **C.** Cần thiết kế các ca kiểm thử để phát hiện nhiều lỗi có thể nhất có thể
- **D.** Thực hiện thao tác kiểm thử có thể khẳng định được phần mềm không có lỗi

- **Đáp án:** **D.** Thực hiện thao tác kiểm thử có thể khẳng định được phần mềm không có lỗi
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo nguyên lý kinh điển của Edsger Dijkstra: *"Kiểm thử chỉ có thể chứng minh sự **tồn tại** của lỗi, **không bao giờ** chứng minh được phần mềm **hoàn toàn không có lỗi**."* → Phát biểu D sai.

---

### Câu 51 (`q-ktpm-lms-0904-001`) *(Chọn nhiều đáp án)*

Các node nào trên đồ thị tương ứng với các điều kiện cần kiểm tra

![](../diagrams/svg-ktpm-lms-ch09-cfg-qt-ck.svg)

- **A.** Node 1
- **B.** Node 3
- **C.** Node 2
- **D.** Node 4

- **Đáp án:** C. Node 2; D. Node 4
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trên đồ thị luồng điều khiển (CFG), các **hình thoi (decision nodes)** tương ứng với các điều kiện cần kiểm tra gồm **`Node 2`** (`(qt*0.3 + ck*0.7) < 4`) và **`Node 4`** (`qt < 3 || ck < 3`).

---

### Câu 52 (`q-ktpm-lms-0904-002`) *(Chọn nhiều đáp án)*

Test case tương ứng với đường đi qua các node 1-2-4-5 được thể hiện trên đồ thị là

![](../diagrams/svg-ktpm-lms-ch09-cfg-qt-ck.svg)

- **A.** <2, 8, false>
- **B.** không tồn tại
- **C.** <1, 5, false>
- **D.** <4, 8, true>

- **Đáp án:** A. <2, 8, false>
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Đường đi **`1 → 2(F) → 4(T) → 5`** yêu cầu:
  - `(qt*0.3 + ck*0.7) >= 4` (vào nhánh **F** của node 2)
  - `qt < 3 || ck < 3` (vào nhánh **T** của node 4 → `return false`)
  - Thử **`<2, 8, false>`**: $2\times 0.3 + 8\times 0.7 = 0.6 + 5.6 = 6.2 \ge 4$ (OK) và $qt = 2 < 3$ (OK) → trả về **`false`**! (C đi nhánh `1-2-3`, D đi nhánh `1-2-4-6`.)

---

### Câu 53 (`q-ktpm-lms-0904-003`) *(Chọn nhiều đáp án)*

Test case tương ứng với nhánh (qt * 0.3 + ck * 0.7) < 4 (đúng) trên đồ thị luồng điều khiển là

```cpp
bool kq(float qt, float ck) {
    if ((qt * 0.3 + ck * 0.7) < 4)
        return false; //1
    else
        if (qt < 3 || ck < 3)
            return false; //2
        else
            return true; //3
}
```

- **A.** không có đáp án nào đúng
- **B.** <1, 5, false>
- **C.** <4, 8, true>
- **D.** <2, 8, false>

- **Đáp án:** B. <1, 5, false>
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Nhánh `(qt * 0.3 + ck * 0.7) < 4` đúng sẽ chạy `return false; //1`. Thử **`<1, 5, false>`**: $1\times 0.3 + 5\times 0.7 = 0.3 + 3.5 = 3.8 < 4$ → trả về **`false`**. (C cho `6.8 >= 4`, D cho `6.2 >= 4`.)

---

### Câu 54 (`q-ktpm-lms-0904-004`) *(Chọn nhiều đáp án)*

Các node nào trên đồ thị tương ứng với các giá trị kết quả có thể trả về

![](../diagrams/svg-ktpm-lms-ch09-cfg-qt-ck.svg)

- **A.** Node 5
- **B.** Node 3
- **C.** Node 2
- **D.** Node 6

- **Đáp án:** A. Node 5; B. Node 3; D. Node 6
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Các nút kết quả trả về (`return`) trên đồ thị CFG là **`Node 3` (`return false`)**, **`Node 5` (`return false`)** và **`Node 6` (`return true`)**.

---

### Câu 55 (`q-ktpm-lms-0904-005`) *(Chọn nhiều đáp án)*

Test case tương ứng với câu lệnh trả về return true; của đoạn chương trình là

```cpp
bool kq(float qt, float ck) {
    if ((qt * 0.3 + ck * 0.7) < 4)
        return false; //1
    else
        if (qt < 3 || ck < 3)
            return false; //2
        else
            return true; //3
}
```

- **A.** <2, 8, false>
- **B.** không có đáp án nào đúng
- **C.** <4, 8, true>
- **D.** <1, 5, false>

- **Đáp án:** C. <4, 8, true>
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Để tới **`return true; //3`** cần thỏa đồng thời `(qt*0.3 + ck*0.7) >= 4`, `qt >= 3` và `ck >= 3`. Thử **`<4, 8, true>`**: $4\times 0.3 + 8\times 0.7 = 1.2 + 5.6 = 6.8 \ge 4$, $4 \ge 3$, $8 \ge 3$ → trả về **`true`**!

---

### Câu 56 (`q-ktpm-lms-0906-001`) *(Chọn nhiều đáp án)*

Với bài toán xét kết quả của sinh viên với hai điểm thi là toán và vật lý. Sinh viên chỉ vượt qua kì thi nếu: Cả điểm toán và điểm vật lý >= 70 (xét theo thang điểm 100) và điểm trung bình của toán và vật lý >= 80. Các test case nào sau đây được thiết kế đúng:

- **A.** <80, 50, false>
- **B.** <75, 75, false>
- **C.** <86, 86, true>
- **D.** <96, 66, false>

- **Đáp án:** A. <80, 50, false>; B. <75, 75, false>; C. <86, 86, true>; D. <96, 66, false>
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Kiểm tra từng cặp `(Toán, Lý, Kết quả)` với điều kiện đạt `Toán ≥ 70`, `Lý ≥ 70`, `(Toán + Lý)/2 ≥ 80`:
  - A `<80, 50, false>`: Lý = 50 < 70 → `false` (Đúng)
  - B `<75, 75, false>`: TB = 75 < 80 → `false` (Đúng)
  - C `<86, 86, true>`: Toán ≥ 70, Lý ≥ 70, TB = 86 ≥ 80 → `true` (Đúng)
  - D `<96, 66, false>`: Lý = 66 < 70 → `false` (Đúng)
  → **Tất cả 4 test case A, B, C, D đều đúng!**

---

### Câu 57 (`q-ktpm-lms-0906-002`)

Với bài toán xét kết quả của sinh viên với hai điểm thi là toán và vật lý. Sinh viên chỉ vượt qua kì thi nếu: Cả điểm toán và điểm vật lý >= 70 (xét theo thang điểm 100) và điểm trung bình của toán và vật lý >= 80. Các miền tương ứng với trường hợp “Đạt” là:

![](../diagrams/svg-ktpm-lms-ch09-eq-toan-ly.svg)

- **A.** 3, 4
- **B.** 3
- **C.** 2, 3, 7
- **D.** Không có đáp án nào đúng

- **Đáp án:** **B.** 3
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Quan sát hình vẽ phân vùng: chỉ duy nhất **miền `(3)` (màu xanh dương)** nằm đồng thời trong `Toán ∈ [70, 100]`, `Lý ∈ [70, 100]` và phía trên đường `Toán + Lý = 160` (TB ≥ 80). Do đó miền **"Đạt"** là **`3`**.

---

### Câu 58 (`q-ktpm-lms-0906-003`)

Với bài toán xét kết quả của sinh viên với hai điểm thi là toán và vật lý. Sinh viên chỉ vượt qua kì thi nếu: Cả điểm toán và điểm vật lý >= 70 (xét theo thang điểm 100) và điểm trung bình của toán và vật lý >= 80. Các miền tương ứng với trường hợp “Không đạt” là:

![](../diagrams/svg-ktpm-lms-ch09-eq-toan-ly.svg)

- **A.** 1, 2, 4, 5, 6, 7
- **B.** 1, 2, 4, 5, 6
- **C.** 1, 5, 6
- **D.** 1, 4, 5, 6

- **Đáp án:** **A.** 1, 2, 4, 5, 6, 7
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Tất cả 6 miền màu vàng xung quanh vùng đạt `(3)` đều vi phạm ít nhất một trong 3 điều kiện (`Toán ≥ 70`, `Lý ≥ 70`, hoặc `TB ≥ 80`). Do đó các miền **"Không đạt"** là **`1, 2, 4, 5, 6, 7`**.

---

### Câu 59 (`q-ktpm-lms-0906-004`)

Với bài toán xét kết quả của sinh viên với hai điểm thi là toán và vật lý. Sinh viên chỉ vượt qua kì thi nếu: Cả điểm toán và điểm vật lý >= 70 (xét theo thang điểm 100) và điểm trung bình của toán và vật lý >= 80. Các miền tương đương được xác định bởi giới hạn của các đường

- **A.** Toán = 100; Toán = 70
- **B.** Không có đáp án nào đúng
- **C.** (Toán + Lý)/2 = 80
- **D.** Lý = 100; Lý = 70

- **Đáp án:** **C.** (Toán + Lý)/2 = 80
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Ba đường biên phân chia toàn bộ 7 miền tương đương trên đồ thị gồm: **`Toán = 70; Toán = 100`**, **`Lý = 70; Lý = 100`**, và **`(Toán + Lý)/2 = 80`**. *(Ghi chú: LMS key chỉ tích sẵn C, nhưng `ANS_TEXT` ghi đầy đủ cả 3 đáp án A, C, D.)*

---

### Câu 60 (`q-ktpm-lms-0906-005`)

Thứ tự các bước để giải quyết bài toán kiểm thử hộp đen với lớp tương đương là

- **A.** Xác định các dữ liệu đầu vào và miền giá trị tương ứng. Thiết kế các test case. Lấy giá trị thích hợp cho các dữ liệu đầu ra. Xác định các test case.
- **B.** Xác định các dữ liệu đầu vào và miền giá trị tương ứng. Phân các lớp cho miền giá trị của dữ liệu. Lấy giá trị thích hợp cho các dữ liệu đầu ra. Xác định các test case.
- **C.** Phân các lớp cho miền giá trị của dữ liệu. Xác định các dữ liệu đầu vào và miền giá trị tương ứng. Lấy giá trị thích hợp cho các dữ liệu đầu ra. Thiết kế các test case.
- **D.** Thiết kế các test case. Phân các lớp cho miền giá trị của dữ liệu. Lấy giá trị thích hợp cho các dữ liệu đầu ra. Xác định các test case.

- **Đáp án:** **B.** Xác định các dữ liệu đầu vào và miền giá trị tương ứng. Phân các lớp cho miền giá trị của dữ liệu. Lấy giá trị thích hợp cho các dữ liệu đầu ra. Xác định các test case.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Thứ tự chuẩn khi áp dụng phân lớp tương đương (EP): **(1) Xác định biến đầu vào & miền giá trị → (2) Phân lớp tương đương cho miền giá trị → (3) Xác định đầu ra tương ứng cho từng lớp → (4) Chọn giá trị đại diện để lập test case**.

---
