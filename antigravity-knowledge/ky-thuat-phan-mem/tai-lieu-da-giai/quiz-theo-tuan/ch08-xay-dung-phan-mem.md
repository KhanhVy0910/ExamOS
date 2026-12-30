# Quiz LMS Chương 8 — Xây dựng phần mềm, Coding Style & Refactoring

- **Mã bộ đề:** `exam-ktpm-lms-ch08`
- **Số lượng câu hỏi:** **20 câu**
- **Phân bổ nguồn đáp án:** 19 câu chính thức từ LMS Moodle · 1 câu lời giải AI (gốc không kèm đáp án)
- **Môn học:** Nhập môn Công nghệ phần mềm (IT3180 — HUST)

Tổng hợp 20 câu hỏi trắc nghiệm (bài học 8.1–8.4). Đã giải bổ sung 1 câu chưa có đáp án gốc (`0803-004`) và cảnh báo lỗi nhãn thuật ngữ trên Moodle ở câu `0801-003` (Imperative vs. Declarative).

---

### Câu 1 (`q-ktpm-lms-0801-001`)

Việc này sau đây là KHÔNG được khuyến khích khi xây dựng một hệ thống lớn?

- **A.** Nắm vững cấu trúc dữ liệu và giải thuật
- **B.** Coi mỗi module như một chương trình độc lập không liên kết đến các module khác
- **C.** Sử dụng các framework hay thư viện có sẵn
- **D.** Tuân thủ theo các thiết kế

- **Đáp án:** **B.** Coi mỗi module như một chương trình độc lập không liên kết đến các module khác
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong hệ thống lớn, các mô-đun phải **cộng tác qua giao diện được thiết kế chặt chẽ**. Xem mỗi mô-đun như một chương trình tách biệt hoàn toàn không liên kết sẽ phá vỡ kiến trúc tích hợp.

---

### Câu 2 (`q-ktpm-lms-0801-002`)

Lựa chọn nào sau đây KHÔNG PHẢI là một mục tiêu của việc xây dựng phần mềm?

- **A.** Biên soạn tài liệu đi kèm với mã nguồn
- **B.** Thực hiện các tác vụ theo chỉ định của thiết kế
- **C.** Giảm chi phí của các giai đoạn kiểm thử và bảo trì
- **D.** Làm cho mã nguồn dễ đọc, dễ hiểu hơn

- **Đáp án:** **A.** Biên soạn tài liệu đi kèm với mã nguồn
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo slide bài giảng Ch.8 trên LMS, mục tiêu của pha xây dựng gồm chuyển thiết kế thành mã dễ đọc/dễ hiểu để giảm chi phí kiểm thử và bảo trì. *(Lưu ý: `ch08` lý thuyết vẫn xem *Documenting* là 1 trong 3 công việc đi kèm trong pha xây dựng, nhưng LMS câu này loại phương án A.)*

---

### Câu 3 (`q-ktpm-lms-0801-003`)

Trong hai loại mô thức lập trình, Imperative Paradigm và Declarative Paradigm, định nghĩa về Declarative Paradigm là...

- **A.** Lập trình viên cung cấp cho máy tính từng bước để hướng dẫn máy tính làm một công việc
- **B.** Lập trình viên đưa ra các đặc điểm của kết quả muốn có

- **Đáp án:** **A.** Lập trình viên cung cấp cho máy tính từng bước để hướng dẫn máy tính làm một công việc
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Đáp án gốc trên LMS chọn **A**. *(Cảnh báo học thuật quan trọng: trong khoa học máy tính chuẩn, **A ("cung cấp từng bước hướng dẫn máy")** là định nghĩa của **Imperative Paradigm (lập trình mệnh lệnh)**, còn **B ("đưa ra đặc điểm của kết quả muốn có", vd. SQL)** mới là **Declarative Paradigm (lập trình khai báo)**! LMS đã ghi nhầm nhãn câu hỏi — sinh viên cần nắm chắc lý thuyết chuẩn khi thi cuối kỳ.)*

---

### Câu 4 (`q-ktpm-lms-0801-004`)

Trong các loại mô thức lập trình, Procedural paradigm, Structured paradigm, Object-oriented paradigm, và Database oriented paradigm: định nghĩa về Structured paradigm là...

- **A.** Các câu lệnh được đưa ra lần lượt
- **B.** Các thành phần của một chương trình được coi là các đối tượng, và có thể tương tác với nhau bằng cách ”truyền thông điệp”
- **C.** Sử dụng các câu truy vấn, query, để yêu cầu máy tính thực hiện một công việc.
- **D.** Các câu lệnh được tổ chức một cách có cấu trúc (vd. thành các hàm), tương tự như tư tưởng ”chia để trị”

- **Đáp án:** **D.** Các câu lệnh được tổ chức một cách có cấu trúc (vd. thành các hàm), tương tự như tư tưởng ”chia để trị”
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Structured Paradigm (lập trình có cấu trúc)** tổ chức mã thành các khối điều khiển chuẩn (`sequence`, `selection`, `loop`) và hàm/thủ tục theo tư tưởng **chia để trị**. (A là mô tả sơ khai, B là OOP, C là Database-oriented.)

---

### Câu 5 (`q-ktpm-lms-0801-005`)

Vai trò của bước xây dựng phần mềm trong quy trình thác nước (waterfall) là lớn hơn hay nhỏ hơn các quy trình khác như (Scrum hay Spiral)

- **A.** Nhỏ hơn
- **B.** Như nhau
- **C.** Lớn hơn

- **Đáp án:** A (Nhỏ hơn)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo đáp án gốc trên LMS, vai trò tương đối của bước lập trình trong **Waterfall** thường được xem là **nhỏ hơn** so với các mô hình lặp như Scrum/Spiral (vì Waterfall dành tỷ trọng thời gian và tài liệu rất lớn cho phân tích, thiết kế và kiểm thử tuần tự).

---

### Câu 6 (`q-ktpm-lms-0802-001`)

Việc mã nguồn có phong cách lập trình tốt có thể giúp giảm chi phí phát triển phần mềm?

- **A.** Sai
- **B.** Đúng

- **Đáp án:** **B.** Đúng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Đúng.** Phong cách lập trình tốt giúp mã dễ đọc, dễ review, dễ debug và dễ bảo trì — từ đó **giảm đáng kể chi phí** phát triển và bảo trì dài hạn.

---

### Câu 7 (`q-ktpm-lms-0802-002`)

Việc mã nguồn có phong cách lập trình tốt có thể giúp cải thiện hiệu năng của chương trình

- **A.** Sai
- **B.** Đúng

- **Đáp án:** **A.** Sai
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Sai.** Phong cách lập trình (đặt tên, thụt lề, chú thích, cấu trúc sạch) cải thiện **khả năng đọc hiểu và bảo trì**, không trực tiếp làm tăng tốc độ/hiệu năng thực thi của chương trình (hiệu năng do thuật toán, cấu trúc dữ liệu và trình biên dịch quyết định).

---

### Câu 8 (`q-ktpm-lms-0802-003`)

Chú thích cho một hàm nên...

- **A.** Mô tả hàm làm như thế nào? (HOW)
- **B.** Mô tả hàm làm gì? (WHAT)
- **C.** Mô tả tại sao phải có hàm này? (WHY)
- **D.** Mô tả khi nào cần gọi hàm này? (WHEN)

- **Đáp án:** **B.** Mô tả hàm làm gì? (WHAT)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Chú thích đầu hàm (function doc comment) nên mô tả **hàm làm gì (`WHAT`)**, tham số đầu vào, giá trị trả về và ngoại lệ — không nên kể lể chi tiết từng bước bên trong (`HOW`).

---

### Câu 9 (`q-ktpm-lms-0802-004`)

Vì sao lại ví “phong cách lập trình” tương tự như “thời trang” trong lập trình

- **A.** Việc lập trình theo “phong cách” sẽ giúp phát triển các phần mềm hỗ trợ thời trang.
- **B.** Không bắt buộc phải theo phong cách lập trình hay ăn mặc hợp thời trang, tuy nhiên việc tuân theo các quy ước sẽ mang lại các hiệu quả nhất định.
- **C.** Vì các đoạn chú thích mã nguồn có thể được sử dụng để minh họa bằng các họa tiết, giúp mã nguồn đẹp mắt hơn.
- **D.** Chúng ta có thể áp dụng các khái niệm trong thiết kế thời trang vào trong phát triển phần mềm.

- **Đáp án:** **B.** Không bắt buộc phải theo phong cách lập trình hay ăn mặc hợp thời trang, tuy nhiên việc tuân theo các quy ước sẽ mang lại các hiệu quả nhất định.
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Phong cách lập trình giống "thời trang" vì trình biên dịch **không bắt buộc**, nhưng việc tuân thủ quy ước chung tạo sự nhất quán, dễ đọc và hiệu quả cao cho cả đội dự án.

---

### Câu 10 (`q-ktpm-lms-0802-005`)

Lựa chọn nào sau đây không phải là một quy tắc cơ bản của phong cách lập trình tốt?

- **A.** Tuân thủ quy tắc đặt tên nhất quán, gợi nhớ, có tính miêu tả
- **B.** Cấu trúc chương trình rõ ràng, dễ hiểu, khúc triết
- **C.** Chú thích cho từng dòng lệnh trong mã nguồn
- **D.** Mỗi function/method phải có một nhiệm vụ rõ ràng

- **Đáp án:** **C.** Chú thích cho từng dòng lệnh trong mã nguồn
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Chú thích cho từng dòng lệnh** là thói quen xấu gây nhiễu mã nguồn (mã tốt cần tự diễn giải qua tên biến/hàm rõ nghĩa); chỉ nên chú thích ở những đoạn logic phức tạp, lý do thiết kế hoặc đầu hàm/lớp.

---

### Câu 11 (`q-ktpm-lms-0803-001`)

Lợi ích của việc rà soát mã nguồn?

- **A.** Giảm thiểu công sức phải làm lại
- **B.** Phát hiện lỗi sớm
- **C.** Chia sẻ tri thức
- **D.** Tất cả các đáp án

- **Đáp án:** **D.** Tất cả các đáp án
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Rà soát mã nguồn (Code Review)** mang lại cả 3 lợi ích lớn: **phát hiện lỗi sớm** (rẻ hơn sửa ở kiểm thử/vận hành), **giảm công sức làm lại**, và **chia sẻ tri thức** trong đội ngũ.

---

### Câu 12 (`q-ktpm-lms-0803-002`)

Tái cấu trúc mã nguồn được thực hiện khi mã nguồn chương trình có lỗi hoặc chưa hoàn thiện, cần phải bổ sung thêm các tính năng mới hoặc sửa lỗi cho chương trình?

- **A.** Sai
- **B.** Đúng

- **Đáp án:** **A.** Sai
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Sai.** Bản chất của **Tái cấu trúc mã nguồn (Refactoring)** là làm sạch cấu trúc bên trong **mà KHÔNG thay đổi hành vi bên ngoài** — **không** dùng để thêm tính năng mới hay sửa lỗi nghiệp vụ.

---

### Câu 13 (`q-ktpm-lms-0803-003`)

Tái cấu trúc mã nguồn có thể tạo ra các lỗi mới cho chương trình

- **A.** Đúng
- **B.** Sai

- **Đáp án:** **A.** Đúng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Đúng.** Khi chỉnh sửa cấu trúc mã nguồn (đặc biệt nếu thiếu bộ test hồi quy đầy đủ), refactoring vẫn có nguy cơ **vô tình phát sinh lỗi mới**.

---

### Câu 14 (`q-ktpm-lms-0803-004`)

Check-list của tái cấu trúc mã nguồn KHÔNG bao gồm yêu cầu nào?

- **A.** Không có chức năng mới nào được thêm vào
- **B.** Tuân thủ các quy tắc viết mã nguồn
- **C.** Pass tất cả các kiểm thử
- **D.** Code đã dễ đọc, dễ hiểu hơn chưa?

- **Đáp án:** B
- **Nguồn đáp án:** Lời giải AI (tài liệu gốc không kèm đáp án)
- **Giải thích chi tiết:** Theo **giáo trình IT3180 Ch.8 (mục Refactoring Checklist)**, 3 câu hỏi kiểm tra bắt buộc sau refactoring gồm:
  1. Code đã dễ đọc, dễ hiểu hơn chưa (phương thức dài đã tách nhỏ chưa)? (**D**)
  2. **Không có chức năng mới nào** được thêm vào? (**A**)
  3. **Pass tất cả các kiểm thử**? (**C**)
  → **`B. Tuân thủ các quy tắc viết mã nguồn`** thuộc checklist của *Coding Convention / Code Review*, không nằm trong checklist sau refactoring.

---

### Câu 15 (`q-ktpm-lms-0803-005`)

Các khái niệm ”lớp lười”, ”mã trùng lặp”, ”phương thức dài”... là dấu hiệu của?

- **A.** Mã nguồn ”bốc mùi”
- **B.** Mã nguồn cần tái cấu trúc
- **C.** Mã nguồn cần rà soát
- **D.** Mã nguồn có lỗi

- **Đáp án:** **A.** Mã nguồn ”bốc mùi”
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo Martin Fowler, các dấu hiệu như *Lazy Class* ("lớp lười"), *Duplicate Code* ("mã trùng lặp"), *Long Method* ("phương thức dài") được gọi là **Code Smells (Mã nguồn "bốc mùi")** — tín hiệu gợi ý nên cân nhắc tái cấu trúc.

---

### Câu 16 (`q-ktpm-lms-0804-001`)

Theo nguyên tắc tái cấu trúc mã nguồn của Java, dấu ngoặc nhọn mở một block mới nên được viết ở...

- **A.** Dòng tiếp theo sau khai báo, cùng dòng với các khối lệnh của block
- **B.** Dòng tiếp theo sau khai báo, thẳng lề với khai báo
- **C.** Cùng dòng với khai báo
- **D.** Dòng tiếp theo sau khai báo, thẳng lề với các khối lệnh của block

- **Đáp án:** **C.** Cùng dòng với khai báo
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo **Java Coding Convention** (K&R style), dấu ngoặc nhọn mở `{` của một block mới được đặt **cùng dòng với khai báo** (ví dụ `if (cond) {`).

---

### Câu 17 (`q-ktpm-lms-0804-002`)

Đầu mỗi tệp mã nguồn, chú thích nên mô tả...

- **A.** Tên lớp
- **B.** Tên người lập trình
- **C.** Tất cả những mô tả trên
- **D.** Mô tả ngắn gọn về những gì chương trình sẽ thực hiện

- **Đáp án:** **C.** Tất cả những mô tả trên
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Phần chú thích header ở đầu mỗi tệp mã nguồn nên nêu đầy đủ: **tên lớp**, **mô tả ngắn gọn chức năng** và **tên tác giả/người lập trình** (cùng ngày tạo/phiên bản nếu cần).

---

### Câu 18 (`q-ktpm-lms-0804-003`)

Tên phương thức theo nguyên tắc tái cấu trúc mã nguồn của Java là động từ, và...

- **A.** viết hoa các chữ cái đầu của từ, thay khoảng trắng bằng dấu gạch dưới
- **B.** được viết toàn bộ bằng chữ thường
- **C.** viết hoa các chữ cái đầu của từ
- **D.** viết hoa các chữ cái đầu của từ, riêng từ đầu tiên viết thường

- **Đáp án:** **D.** viết hoa các chữ cái đầu của từ, riêng từ đầu tiên viết thường
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong Java, tên phương thức dùng quy ước **`camelCase`**: bắt đầu bằng động từ, **từ đầu viết thường, các từ tiếp theo viết hoa chữ cái đầu** (vd. `calculateTotalPrice()`).

---

### Câu 19 (`q-ktpm-lms-0804-004`)

Kỹ thuật tái cấu trúc mã nguồn sử dụng Null Object được sử dụng khi nào?

- **A.** Tất cả các trường hợp trên
- **B.** Trong mã nguồn có rất nhiều kiểm tra đối tượng có phải null hay không
- **C.** Trong mã nguồn có nhiều phương thức trả về null
- **D.** Trong mã nguồn có rất nhiều đối tượng mang giá trị null

- **Đáp án:** **B.** Trong mã nguồn có rất nhiều kiểm tra đối tượng có phải null hay không
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Mẫu tái cấu trúc **Introduce Null Object** giúp loại bỏ hàng loạt câu lệnh kiểm tra lặp lại dạng `if (obj != null)` bằng cách thay `null` bằng một đối tượng rỗng có hành vi mặc định an toàn.

---

### Câu 20 (`q-ktpm-lms-0804-005`)

Chúng ta sử dụng /// hoặc /** để bắt đầu chú thích trước các phương thức là để...

- **A.** các IDE tái cấu trúc mã nguồn cho phương thức
- **B.** vô hiệu hóa toàn bộ phương thức đó
- **C.** các IDE kiểm tra quy ước viết mã của phương thức
- **D.** các IDE tự động sinh ra các gợi ý để viết chú thích cho phương thức

- **Đáp án:** **D.** các IDE tự động sinh ra các gợi ý để viết chú thích cho phương thức
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Sử dụng tiền tố tài liệu **`/** ... */`** (Javadoc) hoặc **`///`** (XML doc trong C#) giúp **IDE nhận diện để tự động sinh khung chú thích** (tham số, kiểu trả về) và hỗ trợ xuất tài liệu HTML tự động.

---
