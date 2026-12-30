# Đề thi cuối kỳ 20191 — Kỹ thuật phần mềm (IT3180)

- **Mã học phần:** IT3180 — Nhập môn Công nghệ phần mềm
- **Kỳ thi:** Học kỳ 1 năm học 2019–2020 (Ngày thi: 13/01/2020)
- **Thời gian làm bài:** 90 phút
- **Cấu trúc:** Phần 1: Trắc nghiệm 20 câu (4 điểm) + Phần 2: Tự luận 1 case study lớn (6 điểm) — tổng cộng **21 câu** trong kho câu hỏi (`exam-ktpm-20191-ck`).
- **Nguồn đáp án chung:** **Lời giải AI** (đề gốc không công bố đáp án chính thức).
- **Lưu ý dữ liệu nguồn:** Trong file PDF gốc có cả **Đề 1** và **Đề 2** (20 câu trắc nghiệm Đề 2 chỉ đảo thứ tự câu và đáp án của Đề 1; phần tự luận khác nhau). Trong tài liệu này, câu 21 trình bày và giải đầy đủ **cả phần tự luận Đề 1 (a, b, c) và Đề 2 (a, b, c)**. Ngoài ra, chuỗi header/footer bị dính cuối phương án D của Câu 6 trong JSON đã được làm sạch.

---

## Phần 1. Trắc nghiệm (4 điểm — 20 câu)

### Câu 1 (`q-ktpm-exam20191-mcq-001`)
**Chủ đề:** Chương 2 — Vòng đời & Mô hình phát triển phần mềm

Lựa chọn nào sau đây là giải thích phù hợp nhất với mô hình thác nước “WaterFall Model”?

- **A.** Ứng dụng được chia ra thành các đơn vị nhỏ. Sau đó từng đơn vị trong chúng được thiết kế và lập trình tuần tự cái nọ tiếp cái kia.
- **B.** Việc phát triển hệ thống sẽ được làm theo thứ tự các pha trong tiến trình phần mềm, không quay trở lại công việc ở pha trước của tiến trình.
- **C.** Một sản phẩm thực nghiệm được sinh ra, và việc kiểm tra các đặc tả yêu cầu và ước lượng được thực hiện trong giai đoạn sớm.
- **D.** Thời gian phát triển được rút ngắn bởi sự tham gia của người dùng, bằng việc phát triển với ít kĩ sư hơn và bằng việc dùng có hiệu quả các công cụ phát triển.

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Mô hình thác nước thuần túy (*Classical Waterfall Model*) thực hiện tuần tự từng pha (Yêu cầu → Phân tích → Thiết kế → Cài đặt → Kiểm thử → Bảo trì); mỗi pha chỉ bắt đầu khi pha trước hoàn tất và **không quay ngược lại** pha trước.
  - **A** mô tả mô hình **tăng dần** (*Incremental*).
  - **C** mô tả mô hình **chế thử/nguyên mẫu** (*Prototyping*).
  - **D** mô tả mô hình **RAD** (*Rapid Application Development*).

---

### Câu 2 (`q-ktpm-exam20191-mcq-002`)
**Chủ đề:** Chương 9 — Đảm bảo chất lượng & Kiểm thử

Trong các giai đoạn phát triển phần mềm, thứ tự kiểm thử nào sau đây phù hợp nhất?

- **A.** Kiểm thử hệ thống → Kiểm thử tích hợp → Kiểm thử đơn vị
- **B.** Kiểm thử hệ thống → Kiểm thử đơn vị → Kiểm thử tích hợp
- **C.** Kiểm thử đơn vị → Kiểm thử tích hợp → Kiểm thử hệ thống
- **D.** Kiểm thử đơn vị → Kiểm thử hệ thống → Kiểm thử tích hợp

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Theo mô hình chữ V (*V-Model*) trong giáo trình IT3180, kiểm thử đi từ mức nhỏ nhất đến toàn hệ thống: **Unit Testing (đơn vị)** → **Integration Testing (tích hợp)** → **System Testing (hệ thống)** → **Acceptance Testing (chấp nhận)**.
  - Các phương án A, B, D đều sai trình tự từ đáy lên (bottom-up).

---

### Câu 3 (`q-ktpm-exam20191-mcq-003`)
**Chủ đề:** Chương 7 — Thiết kế phần mềm

Trong quá trình phát triển phần mềm, giai đoạn thiết kế phần mềm có nghĩa là?

- **A.** Xây dựng giải pháp cho vấn đề.
- **B.** Nhận biết vấn đề, bài toán thực tế, các yêu cầu mà người dùng đặt ra.
- **C.** Xây dựng một hệ thống thực thi được dựa vào thiết kế.
- **D.** Thẩm định lại tính đúng đắn của giải pháp theo yêu cầu ban đầu đã đặt ra.

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Phân tích xác định *"hệ thống cần làm gì (What)"*; **Thiết kế phần mềm** xác định *"làm như thế nào (How)"* — tức **xây dựng giải pháp kỹ thuật cho vấn đề**.
  - **B** là giai đoạn **phân tích/xác định yêu cầu**.
  - **C** là giai đoạn **cài đặt/lập trình (implementation)**.
  - **D** là giai đoạn **kiểm thử/thẩm định (verification & validation)**.

---

### Câu 4 (`q-ktpm-exam20191-mcq-004`)
**Chủ đề:** Chương 3 — Agile & Scrum

Mô tả nào phù hợp nhất với mô hình Agile?

- **A.** Công việc được thực hiện theo trình tự: lập kế hoạch cơ bản, thiết kế ngoài, thiết kế trong, thiết kế chương trình, lập trình, kiểm thử.
- **B.** Tập trung vào xây dựng các tài liệu trong tiến trình phát triển.
- **C.** Nhấn mạnh đặc điểm toán học của yêu cầu.
- **D.** Dễ dàng thích nghi với các thay đổi xảy ra.

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Một trong 4 giá trị cốt lõi của Tuyên ngôn Agile là: *"Phản hồi/thích nghi với sự thay đổi hơn là bám sát kế hoạch"* (*Responding to change over following a plan*).
  - **A** mô tả mô hình **Waterfall**.
  - **B** ngược với Agile (*Working software over comprehensive documentation*).
  - **C** mô tả **phương pháp hình thức** (*Formal Methods*).

---

### Câu 5 (`q-ktpm-exam20191-mcq-005`)
**Chủ đề:** Chương 2 — Mô hình nguyên mẫu (Prototyping)

Lý do khiến nhóm phát triển phần mềm nên tạo nguyên mẫu (prototype)?

- **A.** Tạo nguyên mẫu làm cơ sở cho việc viết đặc tả cho sản phẩm.
- **B.** Tạo nguyên mẫu dùng làm bản kiểm thử cho phần mềm sau này.
- **C.** Tạo nguyên mẫu giúp hạ thấp chi phí sửa lỗi.
- **D.** Tất cả các phương án đều đúng.

- **Đáp án:** **D** *(lưu ý nhẹ: ý B có phần ít chuẩn xác nhất trong thực tế nhưng trong bộ câu hỏi HUST/FE gốc đáp án được chọn là D)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Nguyên mẫu giúp làm rõ yêu cầu khách hàng để viết đặc tả chính xác (**A**), phát hiện sớm hiểu nhầm nên giảm mạnh chi phí sửa lỗi về sau (**C**), và cung cấp một bản mẫu sớm để khách hàng/nhóm phát triển đối chiếu kiểm thử giao diện và hành vi (**B**). Vì vậy trong đề trắc nghiệm này phương án bao quát nhất là **D**.

---

### Câu 6 (`q-ktpm-exam20191-mcq-006`)
**Chủ đề:** Chương 7 — Thiết kế hướng đối tượng

Trong các tính chất sau, tính chất nào là đặc trưng của thiết kế hướng đối tượng?

- **A.** Các đối tượng liên lạc với nhau thông qua các biến dùng chung.
- **B.** Các đối tượng liên lạc với nhau thông qua trao đổi thông báo.
- **C.** Các đối tượng độc lập với nhau và không liên lạc.
- **D.** Các đối tượng chia sẻ với nhau thông qua trạng thái hệ thống tập trung.

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Trong lập trình và thiết kế hướng đối tượng (*Object-Oriented Design*), các đối tượng đóng gói (*encapsulate*) trạng thái riêng và tương tác với nhau bằng **gửi/nhận thông điệp (*message passing*)** — tức gọi phương thức công khai của nhau.
  - **A** và **D** vi phạm tính đóng gói (đặc trưng của thiết kế dùng dữ liệu chung/truyền thống). **C** sai vì một hệ thống cần sự cộng tác giữa các đối tượng.

---

### Câu 7 (`q-ktpm-exam20191-mcq-007`)
**Chủ đề:** Chương 1 — Tổng quan Công nghệ phần mềm

Các dự án phần mềm có đặc trưng nào cơ bản nhất?

- **A.** Người quản lý không cần chuyên môn.
- **B.** Các thành viên trong đội dự án phải có cùng ý tưởng.
- **C.** Rất khó tiêu tiền nên thường không giải ngân được.
- **D.** Phức tạp và sản phẩm ít hữu hình.

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Theo Sommerville / Brooks (*No Silver Bullet*), hai đặc trưng cơ bản của dự án phần mềm là **độ phức tạp cao** (*complexity*) và **tính vô hình/ít hữu hình** (*invisibility/intangibility* — không thể sờ nắm hay ước lượng tiến độ trực quan như xây dựng vật lý).
  - Các đáp án A, B, C đều phi thực tế và sai kiến thức quản trị dự án.

---

### Câu 8 (`q-ktpm-exam20191-mcq-008`)
**Chủ đề:** Chương 6 — Kỹ nghệ yêu cầu (Use Case)

Phát biểu nào là phù hợp nhất cho usecases?

- **A.** Mô tả sự biến đổi trạng thái của hệ thống.
- **B.** Nguyên mẫu được phát triển để xác định yêu cầu tốt hơn.
- **C.** Tập hợp các kịch bản mô tả việc sử dụng hệ thống dưới góc nhìn của tác nhân.
- **D.** Mô tả về môi trường kĩ thuật của hệ thống.

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Theo định nghĩa chuẩn UML, một **Use Case** là **tập hợp các kịch bản (scenarios)** gắn với một mục tiêu người dùng, mô tả sự tương tác giữa tác nhân (*Actor*) bên ngoài với hệ thống để tạo ra giá trị quan sát được.
  - **A** là **biểu đồ trạng thái** (*State Machine Diagram*).
  - **B** là **Prototype**.
  - **D** là **kiến trúc triển khai** (*Deployment View*) hoặc yêu cầu môi trường.

---

### Câu 9 (`q-ktpm-exam20191-mcq-009`)
**Chủ đề:** Chương 2 — Mô hình xoắn ốc (Spiral Model)

Phát biểu nào phù hợp với mô hình phát triển phần mềm xoắn ốc?

- **A.** Kết thúc với việc xuất xưởng sản phẩm phần mềm
- **B.** Nhiều hỗn độn hơn với mô hình gia tăng
- **C.** Bao gồm việc đánh giá những rủi ro phần mềm trong mỗi vòng lặp
- **D.** Chỉ phù hợp cho thiết kế phần cứng máy tính

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Đặc trưng nhận diện quan trọng nhất của **mô hình xoắn ốc (Boehm, 1988)** là **phân tích và đánh giá rủi ro (*risk analysis*)** được tích hợp rõ ràng trong **mỗi vòng lặp** của xoắn ốc (gồm 4 góc phần tư: Xác định mục tiêu → Đánh giá & giảm rủi ro → Phát triển & kiểm chứng → Lập kế hoạch vòng tiếp theo).
  - **A, B, D** đều sai bản chất mô hình xoắn ốc.

---

### Câu 10 (`q-ktpm-exam20191-mcq-010`)
**Chủ đề:** Chương 5 — Quản lý cấu hình phần mềm (SCM)

Thành phần của một kế hoạch quản lý cấu hình cho phép thiết lập phạm vi và hướng dẫn cho phiên bản hiện tại của phần mềm?

- **A.** Phạm vi (Scope of Software)
- **B.** Tài liệu tham chiếu (References)
- **C.** Thành phần cấu hình (Configuration Item)
- **D.** Cấu hình cơ bản (Baseline)

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **Cấu hình cơ bản (*Baseline*)** là một đặc tả hoặc sản phẩm đã được rà soát và phê duyệt chính thức tại một cột mốc, đóng vai trò **cơ sở chuẩn (scope & guideline)** cho mọi hoạt động phát triển tiếp theo và chỉ được thay đổi thông qua quy trình kiểm soát thay đổi (*Change Control*).
  - **C (Configuration Item / SCI)** là từng đơn vị/hiện vật cụ thể được quản lý (tập tin mã nguồn, tài liệu SRS...).
  - **A** chỉ mô tả phạm vi chung của phần mềm, **B** chỉ liệt kê tài liệu tham chiếu.

---

### Câu 11 (`q-ktpm-exam20191-mcq-011`)
**Chủ đề:** Chương 7 — Nguyên lý thiết kế SOLID

Phát biểu nào dưới đây mô tả phù hợp nhất cho nguyên lý mở-đóng (OCP) trong các nguyên lý thiết kế cơ bản?

- **A.** Các lớp con nên được thiết kế để thay thế được các lớp cha.
- **B.** Các lớp không được tái sử dụng cùng nhau thì không nên nhóm lại với nhau.
- **C.** Nhiều giao diện con cụ thể thì tốt hơn một giao diện lớn tổng quát.
- **D.** Một mô-đun (thành phần) nên được thiết kế thuận tiện cho việc mở rộng nhưng nên đóng cho việc hiệu chỉnh.

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **OCP (*Open-Closed Principle*)**: *"Software entities should be open for extension, but closed for modification"* — dễ mở rộng hành vi mới (thông qua kế thừa/đa hình/interface) nhưng không phải sửa đổi mã nguồn cũ đang ổn định.
  - **A** là **LSP** (*Liskov Substitution Principle*).
  - **B** là **CRP** (*Common Reuse Principle*).
  - **C** là **ISP** (*Interface Segregation Principle*).

---

### Câu 12 (`q-ktpm-exam20191-mcq-012`)
**Chủ đề:** Chương 5 — Quản lý cấu hình phần mềm (SCM)

Điều gì kết hợp các thủ tục và công cụ để quản lý các phiên bản khác nhau của các đối tượng cấu hình được tạo ra trong quy trình phát triển phần mềm?

- **A.** Quản lý thay đổi (Change Control)
- **B.** Quản lý phiên bản (Version Control)
- **C.** SCIs
- **D.** Không có đáp án nào đúng

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Theo Pressman, **Quản lý phiên bản (*Version Control*)** kết hợp các thủ tục và công cụ (như Git, SVN) để theo dõi và quản lý các phiên bản khác nhau của các đối tượng cấu hình (*SCIs*).
  - **A (Change Control)** kiểm soát việc tiếp nhận, đánh giá, phê duyệt yêu cầu thay đổi.
  - **C (SCIs)** là bản thân các mục cấu hình, không phải quy trình/công cụ.

---

### Câu 13 (`q-ktpm-exam20191-mcq-013`)
**Chủ đề:** Chương 5 — Quản lý cấu hình phần mềm (SCM)

Đáp án nào trong các đáp án sau không phải là một nhiệm vụ của quản lý cấu hình phần mềm?

- **A.** Xác định các thành phần cấu hình
- **B.** Quản lý rủi ro
- **C.** Quản lý phiên bản bàn giao
- **D.** Quản lý nhánh phát triển

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **Quản lý rủi ro (*Risk Management*)** thuộc phạm vi **quản lý dự án (Ch.4)**, không phải nhiệm vụ của SCM.
  - **A, C, D** đều là nhiệm vụ cốt lõi của SCM (Identification, Release Management, Branch/Version Management).

---

### Câu 14 (`q-ktpm-exam20191-mcq-014`)
**Chủ đề:** Chương 5 — Quản lý cấu hình & Xây dựng hệ thống

Việc kết hợp các mã nguồn chương trình, thư viện và dữ liệu, biên dịch sau đó liên kết để tạo ra một hệ thống thực thi được là:

- **A.** Xây dựng hệ thống
- **B.** Quản lý phiên bản bàn giao
- **C.** Quản lý thay đổi
- **D.** Quản lý cấu hình

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Theo Sommerville (Chương Quản lý cấu hình), **Xây dựng hệ thống (*System Building*)** là quá trình biên dịch (*compile*) và liên kết (*link*) các thành phần mã nguồn, thư viện và dữ liệu để tạo ra một hệ thống có thể thực thi được.
  - **B** (*Release Management*) đóng gói và phân phối bản phát hành cho khách hàng. **C** (*Change Management*) xử lý yêu cầu thay đổi. **D** (*Configuration Management*) là khái niệm bao trùm.

---

### Câu 15 (`q-ktpm-exam20191-mcq-015`)
**Chủ đề:** Chương 6/7 — Phân tích & Thiết kế cấu trúc

Điều gì trong các điều sau là phát biểu **không đúng** về thiết kế cấu trúc?

- **A.** Thiết kế cấu trúc tập trung vào việc phân rã các thủ tục
- **B.** Ưu điểm là biểu diễn được luồng dữ liệu
- **C.** Thiết kế cấu trúc tuân theo biểu đồ cấu trúc
- **D.** Không có đáp án nào sai

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Cả ba phát biểu **A, B, C** đều đúng đối với thiết kế hướng cấu trúc (*Structured Design*): phân rã hệ thống theo hàm/thủ tục (*functional decomposition*), làm rõ luồng dữ liệu vào/ra (từ DFD chuyển sang), và biểu diễn phân cấp gọi module bằng **biểu đồ cấu trúc (*Structure Chart*)**. Do đó **D ("Không có đáp án nào sai")** là lựa chọn chính xác.

---

### Câu 16 (`q-ktpm-exam20191-mcq-016`)
**Chủ đề:** Chương 6/7 — Thiết kế cấu trúc

Đâu là giải pháp cho thiết kế cấu trúc?

- **A.** Mô hình đặc tả theo sơ đồ luồng dữ liệu
- **B.** Các thủ tục được thể hiện dưới dạng các bubbles
- **C.** Mô hình đặc tả là biểu đồ cấu trúc hiển thị phân cấp gọi và phân luồng dữ liệu đến và đi của các thủ tục
- **D.** Nhấn mạnh vào phân rã các thủ tục

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Trong bộ đôi SA/SD (*Structured Analysis / Structured Design*):
    - **A** và **B** (DFD với các tiến trình dạng hình tròn/*bubble*) thuộc bước **phân tích cấu trúc (SA)**.
    - **C** mô tả chính xác **biểu đồ cấu trúc (*Structure Chart*)** — sản phẩm trọng tâm của **thiết kế cấu trúc (SD)** thể hiện cây phân cấp gọi module và các cặp dữ liệu/điều khiển (*data/control couple*) truyền đi và về.
    - **D** chỉ nêu một ý ngắn, không đầy đủ và đặc trưng bằng **C**.

---

### Câu 17 (`q-ktpm-exam20191-mcq-017`)
**Chủ đề:** Chương 7 — Thiết kế hướng đối tượng

Đáp án nào sau đây **không** đại diện cho thiết kế hướng đối tượng?

- **A.** Các thủ tục trong thiết kế cấu trúc được phân rã dưới dạng các lớp và đối tượng
- **B.** Chương trình được xem như là một tập hợp các đối tượng
- **C.** Biểu diễn bằng các biểu đồ lớp cho biết một chương trình tạo ra từ những lớp nào và quan hệ giữa chúng
- **D.** Phương pháp hướng đối tượng kết hợp cả phương pháp hướng cấu trúc

- **Đáp án:** **A** *(lưu ý nhẹ: giữa A và D, phát biểu A sai trực tiếp về bản chất OO vì OO không "phân rã các thủ tục thành lớp" — lớp đóng gói cả dữ liệu lẫn hành vi, không xuất phát từ phân rã thủ tục. Một số đáp án truyền tay cũ cũng tranh luận phương án D; cần lưu ý cả hai.)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **B** và **C** rõ ràng là đặc trưng của thiết kế hướng đối tượng.
  - **A** sai bản chất vì hướng đối tượng **mô hình hóa miền bài toán thành các lớp/đối tượng** (gắn liền dữ liệu + hành vi), chứ không phải *"phân rã thủ tục trong thiết kế cấu trúc thành lớp và đối tượng"*.
  - *Ghi chú học tập:* Ở góc độ thực tế, bên trong từng phương thức của đối tượng vẫn dùng lập trình có cấu trúc (rẽ nhánh, vòng lặp), nên câu **D** mang nghĩa có thể chấp nhận hơn câu **A** khi đặt cạnh nhau.

---

### Câu 18 (`q-ktpm-exam20191-mcq-018`)
**Chủ đề:** Chương 7 — Thiết kế phần mềm

Thiết kế phần mềm là:

- **A.** Một hoạt động phải chịu các ràng buộc
- **B.** Chỉ định bản chất và thành phần của sản phẩm phần mềm
- **C.** Đáp ứng nhu cầu và mong đợi của khách hàng
- **D.** Tất cả những đáp án trên

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Thiết kế phần mềm luôn bị giới hạn bởi các **ràng buộc** kỹ thuật/chi phí/thời gian (**A**), có nhiệm vụ xác định **kiến trúc và các thành phần cấu tạo** sản phẩm (**B**), nhằm mục tiêu cuối cùng là **thỏa mãn nhu cầu khách hàng** (**C**).

---

### Câu 19 (`q-ktpm-exam20191-mcq-019`)
**Chủ đề:** Chương 1 / Chương 6 — Yêu cầu phần mềm

Đâu là các loại yêu cầu phần mềm?

- **A.** Tính sẵn có
- **B.** Độ tin cậy
- **C.** Tính khả dụng
- **D.** Tất cả các đáp án trên

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **Tính sẵn có (*Availability*)**, **Độ tin cậy (*Reliability*)**, và **Tính khả dụng (*Usability*)** đều là các yêu cầu chất lượng (yêu cầu phi chức năng) quan trọng của phần mềm.

---

### Câu 20 (`q-ktpm-exam20191-mcq-020`)
**Chủ đề:** Chương 6 / Chương 9 — Yêu cầu phi chức năng

Các yêu cầu phần mềm nhìn từ quan điểm của người phát triển?

- **A.** Tính khả chuyển
- **B.** Khả năng bảo trì
- **C.** Tính sẵn có
- **D.** Cả tính khả chuyển và khả năng bảo trì

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Theo phân loại yêu cầu chất lượng:
    - **Quan điểm người phát triển (*Developer's view*):** quan tâm tới **khả năng bảo trì (*Maintainability*)**, **tính khả chuyển (*Portability*)**, **khả năng kiểm thử (*Testability*)**, khả năng tái sử dụng.
    - **Quan điểm người dùng/khách hàng (*User's view*):** quan tâm tới **tính sẵn có (*Availability*)**, tính sử dụng được (*Usability*), độ tin cậy (*Reliability*), hiệu năng.
  - Vì vậy đáp án chính xác là **D**.

---

## Phần 2. Tự luận (6 điểm) — Câu 21 (`q-ktpm-exam20191-tl-001`)

> **Case study chung (BKStore):** Hệ thống bán hàng trực tuyến 24/7 trên Web (tương thích di động, hỗ trợ tiếng Việt & tiếng Anh). Khách hàng xem/tìm kiếm sản phẩm (không cần đăng nhập), thêm giỏ hàng; chỉ đăng nhập/đăng ký khi thanh toán (COD hoặc trực tuyến qua ngân hàng, mã hóa dữ liệu, gửi email xác nhận & tích điểm thưởng). Bộ phận giao hàng xác nhận đơn (1–3 ngày), kết xuất danh sách theo ngày/khu vực/loại hàng/trạng thái, cập nhật trạng thái hoàn tất. Bộ phận bán hàng cuối ngày cập nhật tồn kho/sản phẩm, cuối tháng thống kê doanh thu. Quản trị hệ thống quản lý tài khoản và cấu hình website.

- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)

### A. Lời giải Tự luận Đề 1

#### 1a) Phân tích ưu – nhược điểm chiến lược phát triển (2 điểm)
- **Chiến lược được đề xuất:** **Mô hình chế thử tiến hóa (*Evolutionary Prototyping*)** — xây dựng phiên bản tạm chạy trên máy chủ thử nghiệm để nhanh chóng quảng bá sản phẩm, sau đó tiếp tục phát triển dựa trên kinh nghiệm vận hành và phản hồi thực tế của khách hàng/bộ phận.
- **Ưu điểm:**
  1. **Đáp ứng mục tiêu kinh doanh sớm:** nhanh chóng có website quảng bá sản phẩm ra thị trường.
  2. **Giảm rủi ro hiểu sai yêu cầu:** khách hàng và bộ phận giao hàng/bán hàng được trải nghiệm trực tiếp và phản hồi ngay.
  3. **Linh hoạt với thay đổi:** dễ điều chỉnh UI đa thiết bị (responsive), đa ngôn ngữ (Việt/Anh) và luồng nghiệp vụ thanh toán theo phản hồi.
  4. **Tối ưu trải nghiệm người dùng (UX):** giao diện hoàn thiện dần sát với thói quen thực tế.
- **Nhược điểm:**
  1. **Dễ phát sinh kiến trúc kém bền vững (*technical debt*):** vội vã mở rộng từ bản tạm có thể làm thiết kế thiếu chuẩn hóa, khó bảo trì khi mở rộng quy mô.
  2. **Rủi ro bảo mật:** bài toán có yêu cầu mã hóa thông tin thanh toán/cá nhân; bản tạm chưa kiểm thử bảo mật kỹ dễ gây lỗ hổng khi đưa vào dùng thật.
  3. **Khó kiểm soát tiến độ, chi phí và phạm vi (*scope creep*):** liên tục sửa theo phản hồi dễ kéo dài dự án.
  4. **Thiếu tài liệu đặc tả đầy đủ:** nhóm phát triển thường bỏ qua tài liệu hóa khi chạy theo các vòng sửa nhanh.

#### 1b) Quy tắc cơ bản thiết kế UI & Thiết kế màn hình kết xuất đơn hàng (2 điểm)
- **Các quy tắc cơ bản trong thiết kế giao diện người dùng (theo Shneiderman / Nielsen):**
  1. **Nhất quán (*Consistency*):** bố cục, màu sắc, nút bấm, nhãn, định dạng ngày tháng thống nhất toàn hệ thống.
  2. **Phản hồi rõ ràng (*Feedback*):** mọi thao tác lọc/kết xuất/lỗi đều có thông báo trạng thái (đang tải, số bản ghi tìm thấy, báo lỗi nếu khoảng ngày không hợp lệ).
  3. **Ngăn ngừa và xử lý lỗi tốt (*Error prevention & recovery*):** dùng dropdown/date-picker thay vì gõ tự do; hiển thị gợi ý sửa lỗi rõ ràng.
  4. **Giảm tải ghi nhớ (*Reduce short-term memory load*):** hiển thị nhãn trực quan, giữ lại bộ lọc đang áp dụng.
  5. **Thao tác nhanh cho người dùng quen (*Shortcuts*):** nút "Xóa bộ lọc", "Chọn nhanh hôm nay / 7 ngày qua", "Xuất Excel/PDF".
  6. **Tối giản và dễ hiểu (*Simplicity & Clarity*):** nhóm các tiêu chí lọc gọn gàng, hỗ trợ hiển thị responsive.
- **Thiết kế wireframe màn hình kết xuất danh sách đơn hàng (Bộ phận giao hàng):**

```text
+------------------------------------------------------------------------------+
| BKStore - Quản trị Giao hàng                 [VI | EN]   [Nhân viên A v]     |
+------------------------------------------------------------------------------+
| BỘ LỌC KẾT XUẤT ĐƠN HÀNG                                                     |
| +--------------------------------------------------------------------------+ |
| | Trạng thái đơn:   [ v Tất cả (Chờ xác nhận / Đã xác nhận / Đang giao /   | |
| |                              Hoàn tất / Đã hủy)                        ] | |
| | Loại mặt hàng:    [ v Tất cả (Chọn nhiều bằng checkbox)                ] | |
| | Ngày đặt hàng:    Từ [ 01/01/2020 📅 ]  đến  [ 13/01/2020 📅 ]           | |
| | Khu vực giao:     Quận/Huyện [ v Ba Đình, Cầu Giấy, Đống Đa, ...       ] | |
| |                                                                          | |
| |         [ Đặt lại bộ lọc ]     [ Tìm kiếm / Kết xuất ]   [ Xuất Excel ]  | |
| +--------------------------------------------------------------------------+ |
|                                                                              |
| KẾT QUẢ: 24 đơn hàng (Sắp xếp: Ngày đặt mới nhất v)                          |
| +--------+------------+--------------+-----------+-------------+-----------+ |
| | Mã đơn | Ngày đặt   | Khách hàng   | Khu vực   | Trạng thái  | Thao tác  | |
| +--------+------------+--------------+-----------+-------------+-----------+ |
| | #1024  | 12/01/2020 | Nguyễn Văn A | Cầu Giấy  | Đã xác nhận | [Chi tiết]| |
| | #1023  | 12/01/2020 | Trần Thị B   | Đống Đa   | Đang giao   | [Hoàn tất]| |
| +--------+------------+--------------+-----------+-------------+-----------+ |
| Phân trang: < 1  2  3 >                                  Hiển thị: [20 v]    |
+------------------------------------------------------------------------------+
```

#### 1c) Phân lớp tương đương (Equivalence Partitioning) cho hàm tính điểm thưởng (2 điểm)
- **Đầu vào:** `soLoaiSP` (số loại sản phẩm, nguyên ≥ 1) và `giaTriDH` (giá trị đơn hàng, VNĐ ≥ 0).
- **Xác định các lớp tương đương:**
  - Theo `soLoaiSP`:
    - Không hợp lệ: `EP_S0`: `soLoaiSP ≤ 0` (hoặc không phải số nguyên).
    - Hợp lệ: `EP_S1`: `1 ≤ soLoaiSP < 3` (tức 1 hoặc 2 loại SP).
    - Hợp lệ: `EP_S2`: `soLoaiSP ≥ 3`.
  - Theo `giaTriDH` (áp dụng khi `soLoaiSP ≥ 3`):
    - Không hợp lệ: `EP_G0`: `giaTriDH < 0`.
    - Hợp lệ: `EP_G1`: `0 ≤ giaTriDH < 500.000`.
    - Hợp lệ: `EP_G2`: `500.000 ≤ giaTriDH < 1.600.000`.
    - Hợp lệ: `EP_G3`: `giaTriDH ≥ 1.600.000`.
- **Bộ ca kiểm thử tối thiểu (bao phủ mọi lớp hợp lệ & không hợp lệ):**

| TC | `soLoaiSP` | `giaTriDH` (đ) | Lớp phủ | Kết quả mong đợi |
| --- | ---: | ---: | --- | --- |
| TC1 | 2 | 300.000 | `EP_S1` | 1 điểm |
| TC2 | 3 | 300.000 | `EP_S2` + `EP_G1` | 2 điểm |
| TC3 | 4 | 1.000.000 | `EP_S2` + `EP_G2` | 3 điểm |
| TC4 | 5 | 2.000.000 | `EP_S2` + `EP_G3` | 4 điểm |
| TC5 | 0 | 500.000 | `EP_S0` (không hợp lệ) | Báo lỗi đầu vào |
| TC6 | 3 | -100.000 | `EP_G0` (không hợp lệ) | Báo lỗi đầu vào |

- **Nhược điểm của phân lớp tương đương trong trường hợp này:**
  1. **Không phát hiện lỗi tại giá trị biên (*boundary errors*)** — rất dễ xảy ra với các điều kiện so sánh `<` vs `<=` tại `soLoaiSP = 2, 3` và `giaTriDH = 500.000, 1.600.000` (cần kết hợp thêm **phân tích giá trị biên — BVA**).
  2. **Chưa xét đầy đủ sự kết hợp tổ hợp điều kiện** (ví dụ `soLoaiSP < 3` kèm `giaTriDH` rất lớn hoặc `giaTriDH = 0/âm`).

---

### B. Lời giải Tự luận Đề 2

#### 2a) Phân biệt FR/NFR & Xác định cho hệ thống BKStore (2 điểm)
- **Phân biệt:**
  - **Yêu cầu chức năng (*Functional Requirements — FR*):** mô tả *hệ thống phải làm gì* (chức năng, dịch vụ, xử lý nghiệp vụ cụ thể phản ứng với đầu vào).
  - **Yêu cầu phi chức năng (*Non-functional Requirements — NFR*):** mô tả *hệ thống phải hoạt động tốt như thế nào* — các ràng buộc về chất lượng, bảo mật, hiệu năng, giao diện, khả năng mở rộng, thời gian sẵn sàng.
- **Các tác nhân (Actors) của hệ thống:**
  1. **Khách hàng** (khách vãng lai & thành viên đã đăng nhập).
  2. **Bộ phận giao hàng** (nhân viên giao hàng).
  3. **Bộ phận bán hàng**.
  4. **Bộ phận quản trị hệ thống** (Admin).
  5. **Hệ thống thanh toán ngân hàng** (tác nhân phụ bên ngoài).
  6. **Dịch vụ Email** (tác nhân phụ bên ngoài, nếu mô hình hóa gửi mail).
- **Các yêu cầu chức năng (FR) tiêu biểu:**
  - Xem danh sách, chi tiết sản phẩm theo danh mục (không cần đăng nhập).
  - Tìm kiếm sản phẩm theo tên, chủng loại, giá thành.
  - Chuyển đổi ngôn ngữ hiển thị (Tiếng Việt / Tiếng Anh).
  - Thêm/sửa/xóa sản phẩm trong giỏ hàng; đăng ký/đăng nhập thành viên khi thanh toán.
  - Thanh toán đơn hàng (COD hoặc trực tuyến qua kết nối ngân hàng); gửi email xác nhận kèm ngày dự kiến giao; tích lũy điểm thưởng.
  - Xác nhận đơn hàng, kết xuất danh sách đơn theo ngày/khu vực/loại mặt hàng/trạng thái, cập nhật đơn hoàn tất (Bộ phận giao hàng).
  - Cập nhật tồn kho, thêm sản phẩm mới, ẩn sản phẩm hết hàng, thống kê doanh thu tháng (Bộ phận bán hàng).
  - Quản lý tài khoản và cấu hình website (Quản trị hệ thống).
- **Các yêu cầu phi chức năng (NFR) tiêu biểu:**
  - **Sẵn có (*Availability*):** hoạt động 24/7.
  - **Khả dụng / Tương thích (*Usability / Compatibility*):** responsive trên nhiều kích thước màn hình gồm cả điện thoại; hỗ trợ đa ngôn ngữ (VI/EN).
  - **Bảo mật (*Security*):** mã hóa toàn bộ thông tin cá nhân và thanh toán trước khi lưu trữ/truyền tải; xác thực nhân viên trước khi truy cập nghiệp vụ.
  - **Hiệu năng / Quy trình dịch vụ:** xử lý xác nhận đơn trong 1–3 ngày.

#### 2b) Phân biệt Phân tích cấu trúc vs Phân tích hướng đối tượng & Biểu đồ hoạt động thanh toán (2 điểm)
- **Phân biệt:**

| Tiêu chí | Phân tích cấu trúc (SA) | Phân tích hướng đối tượng (OOA) |
| --- | --- | --- |
| Trọng tâm | Tách riêng **chức năng (tiến trình)** và **dữ liệu** | Gộp dữ liệu và hành vi trong **đối tượng/lớp** |
| Công cụ chính | DFD, ERD, từ điển dữ liệu, bảng quyết định | Use Case, Class Diagram, Sequence, Activity, State Machine |
| Khả năng tái sử dụng | Thấp hơn, khó bảo trì khi nghiệp vụ phình to | Cao nhờ đóng gói, kế thừa, đa hình |
| Khoảng cách phân tích → thiết kế | Lớn (chuyển DFD → Structure Chart) | Nhỏ (cùng khái niệm lớp/đối tượng xuyên suốt) |

- **Luồng biểu đồ hoạt động (*Activity Diagram*) cho chức năng Thanh toán đơn hàng:**
  1. *(Bắt đầu)* → Kiểm tra trạng thái đăng nhập của khách hàng.
  2. **[Chưa đăng nhập]** → Hiển thị màn hình Đăng nhập / Đăng ký → Xác thực thành công.
  3. Nhập thông tin cá nhân giao hàng (Họ tên, SĐT, địa chỉ, email tùy chọn).
  4. Chọn phương thức thanh toán:
     - **Nhánh 1 — Thanh toán khi giao hàng (COD):** chuyển sang bước ghi nhận đơn hàng.
     - **Nhánh 2 — Thanh toán trực tuyến:** nhập ngân hàng, số TK/số thẻ, tên chủ TK → Mã hóa dữ liệu → Gửi yêu cầu tới *Hệ thống thanh toán ngân hàng* → Kiểm tra kết quả:
       - Thất bại → Báo lỗi & quay lại bước chọn/nhập lại thanh toán.
       - Thành công → Tiếp tục ghi nhận đơn hàng.
  5. Hệ thống lưu đơn hàng (dữ liệu đã mã hóa) & cộng điểm thưởng tích lũy.
  6. Kiểm tra điều kiện **[Có cung cấp email?]** → *(Có)* Gửi email thông tin đơn hàng & ngày dự kiến giao.
  7. Hiển thị xác nhận đặt hàng thành công → *(Kết thúc)*.

#### 2c) Basis Path Testing cho phương thức `process(int n, int a)` (2 điểm)
```java
int process(int n, int a) {
    int t = 0;                       // (1)
    if (n % 2 == 0) {                // (2)
        switch (a) {                 // (3)
            case 4: t = 2; break;    // (4)
            case 6: t = 3; break;    // (5)
        }
    } else {
        for (int i = 1; i <= n; i++) // (6)
            t = t + (i % 2);         // (7)
    }
    return t;                        // (8)
}
```
- **Đồ thị luồng điều khiển (CFG):**
  - Các nút: `N = 8` (1, 2, 3, 4, 5, 6, 7, 8).
  - Các cạnh: `E = 11`: `(1,2), (2,3), (2,6), (3,4), (3,5), (3,8), (4,8), (5,8), (6,7), (7,6), (6,8)`.
- **Độ phức tạp Cyclomatic:**
  $$V(G) = E - N + 2 = 11 - 8 + 2 = 5$$
  *(Kiểm chứng bằng số nút quyết định nhị phân: `if` = 1, `switch` 3 nhánh = 2, `for` = 1 ⇒ $V(G) = (1 + 2 + 1) + 1 = 5$.)*
- **5 đường cơ sở độc lập & Bộ ca kiểm thử tối thiểu:**

| TC | Đường đi (Basis Path) | Đầu vào `(n, a)` | Kết quả mong đợi (`t`) |
| --- | --- | --- | ---: |
| TC1 | `1 → 2 → 3 → 4 → 8` | `(2, 4)` | `2` |
| TC2 | `1 → 2 → 3 → 5 → 8` | `(2, 6)` | `3` |
| TC3 | `1 → 2 → 3 → 8` *(default)* | `(2, 5)` | `0` |
| TC4 | `1 → 2 → 6 → 8` *(lặp 0 lần)* | `(-1, 0)` | `0` |
| TC5 | `1 → 2 → 6 → 7 → 6 → 8` *(lặp ≥ 1 lần)* | `(1, 0)` | `1` |
