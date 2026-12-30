# Đề thi cuối kỳ 20221 (Kíp 3.1) — Kỹ thuật phần mềm (IT3180)

- **Mã học phần:** IT3180 — Nhập môn Công nghệ phần mềm
- **Kỳ thi:** Cuối kỳ 20221 (Kíp 3.1 — hệ thống MOOC `daotao.ai`)
- **Cấu trúc:** **45 câu** trắc nghiệm (`exam-ktpm-20221-ck`)
- **Nguồn đáp án chung:** **Lời giải AI** (đề gốc không công bố đáp án chính thức).
- **Lưu ý dữ liệu nguồn:** Câu 11 và Câu 29 trùng hoàn toàn nội dung (vẫn giữ đủ 45/45 câu theo đúng kho gốc). Câu 13 chỉ có 3 phương án (A, B, C).

---

### Câu 1 (`q-ktpm-exam20221-001`)
**Chủ đề:** Chương 6 — Yêu cầu chức năng vs Phi chức năng

Lựa chọn nào dưới đây để chỉ một yêu cầu chức năng của hệ thống?

- **A.** Khả năng bảo trì được
- **B.** Tính khả chuyển của hệ thống
- **C.** Không lựa chọn nào đúng
- **D.** Tính đúng đắn của hệ thống

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - *Khả năng bảo trì (Maintainability)* (**A**), *tính khả chuyển (Portability)* (**B**) và *tính đúng đắn (Correctness)* (**D**) đều là **yêu cầu phi chức năng (NFR)** thuộc nhóm thuộc tính chất lượng, không phải yêu cầu chức năng (dịch vụ/tính năng cụ thể hệ thống phải thực hiện). Do đó đáp án đúng là **C**.

---

### Câu 2 (`q-ktpm-exam20221-002`)
**Chủ đề:** Chương 6 — Sơ đồ luồng dữ liệu (DFD)

Chọn phát biểu đúng nhất của Kho dữ liệu trong mô hình hướng luồng dữ liệu DFD

- **A.** Là tiền đề để xây dựng các thực thể dữ liệu khi PT Hệ thống về dữ liệu
- **B.** Là 1 trong 5 thành phần của mô hình DFD
- **C.** Là nơi lưu trữ dữ liệu cần thiết, lâu dài cho các tiến trình xử lý của hệ thống
- **D.** Là nơi lưu trữ dữ liệu cho Hệ thống

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Trong DFD (gồm **4** thành phần cơ bản: External Entity, Process, Data Flow, Data Store — nên **B sai**), **Kho dữ liệu (*Data Store*)** là nơi lưu trữ dữ liệu **cần thiết, lâu dài** để các tiến trình (*Process*) đọc và ghi. **C** đầy đủ và chuẩn xác hơn **D**; **A** chỉ là hệ quả khi chuyển sang thiết kế dữ liệu/ERD.

---

### Câu 3 (`q-ktpm-exam20221-003`)
**Chủ đề:** Chương 6/8 — Phân tích yêu cầu

Mục tiêu của bước phân tích yêu cầu trong quy trình xây dựng phần mềm là:

- **A.** Chuyển các yêu cầu của hệ thống thành mã nguồn chương trình
- **B.** Trực quan hóa các module chương trình
- **C.** Kiểm tra độ chính xác của chương trình so với yêu cầu
- **D.** Xác định xem hệ thống hiện tại đã làm được những gì, làm như thế nào, còn tồn tại các vấn đề gì

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **D** phản ánh mục tiêu khảo sát và phân tích nghiệp vụ hiện trạng để rút ra yêu cầu hệ thống mới.
  - **A** là lập trình; **B** là thiết kế kiến trúc/chi tiết; **C** là kiểm thử.

---

### Câu 4 (`q-ktpm-exam20221-004`)
**Chủ đề:** Chương 2 — Mô hình thác nước (Waterfall)

Phát biểu nào sau đây đúng cho mô hình thác nước?

- **A.** Vòng đời phát triển liên quan đến khách hàng để cải thiện năng suất và giảm rủi ro thay đổi
- **B.** Vòng đời phát triển là một chuỗi các giai đoạn tuyến tính, trong đó đầu ra của giai đoạn trước được sử dụng làm đầu vào của giai đoạn hiện tại và có thể quay lại các giai đoạn trước để sửa đổi hoặc sửa lỗi (nếu có)
- **C.** Việc phát triển phần mềm được thực hiện tuần tự, kết quả của giai đoạn trước được sử dụng làm đầu vào cho giai đoạn tiếp theo và không thể quay lại các giai đoạn trước
- **D.** Một ứng dụng được chia thành nhiều phần khác nhau, mỗi phần được phát triển độc lập với nhau, các bản phát hành của sản phẩm được tạo ra bởi sự tích hợp dần dần của các bộ phận này

- **Đáp án:** **C** *(lưu ý: **B** mô tả **Waterfall cải tiến — Modified Waterfall**, còn **C** mô tả **Waterfall thuần túy — Classical Waterfall**; đa số câu hỏi HUST IT3180 chọn **C** theo định nghĩa kinh điển.)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Waterfall truyền thống đi tuần tự từng pha, không quay ngược lại pha trước (**C**).
  - **A** là đặc trưng của Spiral/Agile; **B** là *Modified Waterfall*; **D** là *Incremental Model*.

---

### Câu 5 (`q-ktpm-exam20221-005`)
**Chủ đề:** Chương 1/4 — Khái niệm Dự án

Chọn phát biểu đúng nhất về dự án:

- **A.** Một dự án là một tập công việc có thời hạn nhằm tạo ra một sản phẩm, dịch vụ hay kết quả duy nhất.
- **B.** Dự án là quá trình làm ra sản phẩm là phần mềm.
- **C.** Một dự án là một tập công việc có thời hạn nhằm tạo ra một sản phẩm, dịch vụ hay kết quả duy nhất và luôn thành công.
- **D.** Một dự án là một tập công việc nhằm tạo ra một sản phẩm, dịch vụ hay kết quả duy nhất thỏa mãn các ràng buộc về chất lượng, thời hạn và kinh phí

- **Đáp án:** **D** *(lưu ý: **A** sát nguyên văn PMBOK ngắn gọn "temporary endeavor undertaken to create a unique product, service, or result", còn **D** bổ sung đầy đủ bộ ba ràng buộc chất lượng – thời hạn – kinh phí; trong đề IT3180, **D** thường là đáp án được chọn.)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **B** quá hẹp (chỉ nói đến phần mềm). **C** sai vì dự án không phải lúc nào cũng thành công. **D** nêu rõ sản phẩm/dịch vụ duy nhất kèm **ba ràng buộc** cốt lõi (chất lượng, thời hạn, kinh phí).

---

### Câu 6 (`q-ktpm-exam20221-006`)
**Chủ đề:** Chương 7 — Biểu đồ lớp UML (`Flat – Leasing Contract – Tenant`)

Phát biểu nào sau đây là đúng với biểu đồ lớp sau đây?

![](../diagrams/svg-ktpm-exam20221-q6.svg)

- **A.** Một Tenant có thể liên kết với cùng 1 Flat nhiều lần qua các Leasing Contract khác nhau
- **B.** Một Flat có thể liên kết với nhiều Tenant thông qua cùng 1 Leasing Contract
- **C.** Nếu 1 Flat bị xoá thì toàn bộ Leasing Contract liên kết với nó cũng bị xoá theo
- **D.** Nếu 1 Tenant bị xoá thì toàn bộ Leasing Contract liên kết với nó cũng bị xoá theo
- **E.** Một Flat có thể liên kết với nhiều Tenant thông qua các Leasing Contract khác nhau

- **Đáp án:** **E** *(lưu ý giống đề 20211 Câu 1: theo chuẩn UML 2 chặt chẽ, **A, B và E đều đúng**! Trong bài đơn chọn này, **E** là đáp án tổng quát phổ biến nhất.)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Các đường nối là **Association** thông thường (không có hình thoi đặc Composition) ⇒ **C** và **D sai** (không xóa dây chuyền).
  - Do `Flat (1)—(*) Leasing Contract (*)—(*) Tenant`, 1 `Flat` liên kết được nhiều `Tenant` qua nhiều `Leasing Contract` khác nhau (**E**), đồng thời cũng có thể nhiều `Tenant` chung 1 `Leasing Contract` (**B**) hoặc 1 `Tenant` ký nhiều hợp đồng cho cùng 1 `Flat` (**A**).

---

### Câu 7 (`q-ktpm-exam20221-007`)
**Chủ đề:** Chương 7 — Thiết kế chi tiết

Nhiệm vụ của thiết kế chi tiết:

- **A.** Là thiết kế đi sau thiết kế tổng thể chuẩn bị cho bước cài đặt
- **B.** Là thiết [kế] các lớp/mô đun cùng với giải thuật và cấu trúc dữ liệu; thiết kế giao diện
- **C.** Là thiết kế cơ sở dữ liệu
- **D.** Tất cả các mục trên

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Thiết kế chi tiết (*Detailed Design*) nối tiếp thiết kế kiến trúc/tổng thể để chuẩn bị lập trình (**A**), bao gồm thiết kế lớp/module, thuật toán, cấu trúc dữ liệu, giao diện (**B**) và thiết kế chi tiết cơ sở dữ liệu/bảng vật lý (**C**).

---

### Câu 8 (`q-ktpm-exam20221-008`)
**Chủ đề:** Chương 2/3 — Agile

Mô hình Agile dựa trên các mô hình nào sau đây?

- **A.** Tuyến tính - Linear
- **B.** Incremental & Iterative
- **C.** Lặp - Iterative
- **D.** Tăng dần - Incremental

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Agile kết hợp cả **lặp (*Iterative*)** — cải tiến sản phẩm qua nhiều vòng lặp phản hồi — lẫn **tăng dần (*Incremental*)** — bàn giao từng phần chức năng chạy được sau mỗi Sprint/Iteration.

---

### Câu 9 (`q-ktpm-exam20221-009`)
**Chủ đề:** Chương 9 — Verification vs Validation

Một chu trình động (dynamic process) cho phép kiểm tra xem liệu chúng ta đã phát triển một sản phẩm theo các yêu cầu của khách hàng hay không.

- **A.** Đảm bảo chất lượng
- **B.** Quản lý chất lượng
- **C.** Verification - Xác minh
- **D.** Validation - Kiểm chứng

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **Validation (*Kiểm chứng*):** là *dynamic process* (thường thực thi phần mềm/kiểm thử) nhằm trả lời *"Are we building the right product?"* — sản phẩm có đáp ứng đúng **yêu cầu/nhu cầu khách hàng** hay không.
  - **Verification (*Xác minh*):** trả lời *"Are we building the product right?"* — sản phẩm có tuân thủ đúng đặc tả thiết kế ở từng pha hay không (thường bao gồm rà soát tĩnh).

---

### Câu 10 (`q-ktpm-exam20221-010`)
**Chủ đề:** Chương 2 — Lựa chọn mô hình phát triển

Mô hình phần mềm nào sau đây nên được lựa chọn nếu đội phát triển có ít kinh nghiệm về dự án tương tự?

- **A.** Waterfall
- **B.** RAD
- **C.** Prototype
- **D.** Spiral

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Khi đội phát triển **ít kinh nghiệm** với bài toán tương tự, mức độ **rủi ro kỹ thuật và yêu cầu rất cao**. **Spiral Model** tích hợp bước phân tích & giảm thiểu rủi ro ở mỗi vòng xoắn nên là lựa chọn phù hợp nhất. (**A** chỉ hợp khi yêu cầu rõ và đội giàu kinh nghiệm; **B** cần đội lành nghề và công cụ mạnh).

---

### Câu 11 (`q-ktpm-exam20221-011`)
**Chủ đề:** Chương 3 — Vai trò trong Scrum

Trong mô hình Agile Scrum, đâu là vai trò của kĩ sư kiểm thử phần mềm?

- **A.** Tạo kịch bản kiểm thử tự động
- **B.** Trong Scrum không có vai trò Kĩ sư kiểm thử (Tester)
- **C.** Gửi báo cáo thực hiện kiểm thử cho các bên liên quan (người phát triển, quản lý dự án, khách hàng, đối tác,...)
- **D.** Tìm lỗi của thành phần phát triển trong sprint hiện tại

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Theo *Scrum Guide*, Scrum chỉ định nghĩa **3 vai trò chính thức**: **Product Owner**, **Scrum Master**, và **Developers (Development Team)**. Không có chức danh riêng biệt là *"Tester / QA Engineer"* — việc đảm bảo chất lượng và kiểm thử là trách nhiệm chung của cả đội phát triển.

---

### Câu 12 (`q-ktpm-exam20221-012`)
**Chủ đề:** Chương 1 — Định nghĩa CNPM

Công nghệ phần mềm được hiểu là một lĩnh vực ...... nhằm phát triển phần mềm.

- **A.** Nghiên cứu các quy trình mới, các phương pháp và kỹ thuật liên quan
- **B.** Áp dụng các phương pháp luận và các kỹ thuật
- **C.** Áp dụng các quy trình một cách có hệ thống
- **D.** Tất cả các đáp án

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Công nghệ phần mềm bao hàm cả việc áp dụng quy trình có hệ thống (**C**), phương pháp luận và kỹ thuật (**B**), lẫn nghiên cứu cải tiến quy trình/công cụ mới (**A**).

---

### Câu 13 (`q-ktpm-exam20221-013`)
**Chủ đề:** Chương 5 — Baseline trong SCM

Theo định nghĩa về baseline trong quản lý cấu hình phần mềm, phát biểu nào sau đây là đúng?

- **A.** Khi có một thay đổi được tạo ra, có thể cập nhật trực tiếp vào baseline và thông báo cho các bên có liên quan về thay đổi này một cách chính thống
- **B.** Baseline chứa tất cả các yếu tố khác nhau được biết đến với tên chúng là yếu tố cấu hình phần mềm (software configuration items)
- **C.** Baseline là cơ sở để phát triển hệ thống tại các cột mốc của quá trình phát triển, khi một thay đổi được tạo ra cần phải có sự đồng thuận của tất cả các bên trong dự án mới được cập nhật vào baseline.

*(Nguồn chỉ có 3 phương án A, B, C.)*

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **A sai:** không được phép cập nhật trực tiếp vào baseline mà phải qua quy trình kiểm soát thay đổi (*Change Control*).
  - **B sai:** baseline chỉ chứa *tập con SCIs* tại một cột mốc đã được phê duyệt, không phải mọi yếu tố nháp đang phát triển.
  - **C đúng:** baseline là mốc chuẩn đã thống nhất và chỉ được sửa khi có phê duyệt/đồng thuận chính thức.

---

### Câu 14 (`q-ktpm-exam20221-014`)
**Chủ đề:** Chương 5 — Thành phần cấu hình phần mềm

Một cấu hình PM thường gồm:

- **A.** Chương trình (code)
- **B.** Tất cả các thành phần trên
- **C.** Tài liệu (Document)
- **D.** Dữ liệu Data

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Theo định nghĩa chuẩn, phần mềm = **Chương trình (Code) + Tài liệu (Documents) + Dữ liệu (Data)** — cả ba đều là thành phần của cấu hình phần mềm.

---

### Câu 15 (`q-ktpm-exam20221-015`)
**Chủ đề:** Chương 2 — Mô hình tăng dần (Incremental) vs Xoắn ốc (Spiral)

Mô hình tăng dần (incremental) khác với mô hình xoáy ốc (spiral) ở điểm nào?

- **A.** Tiến độ dự án có thể ước tính được với mô hình tăng dần
- **B.** Tất cả các lựa chọn trên đều đúng
- **C.** Khách hàng có thể nhìn thấy toàn bộ hệ thống từ các pha sớm trong mô hình tăng dần
- **D.** Thay đổi yêu cầu phần mềm có thể được thêm vào trong mô hình tăng dần

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **A đúng:** vì mô hình tăng dần chia hệ thống thành các phần rõ ràng theo lộ trình, **tiến độ và chi phí dễ ước tính hơn** nhiều so với Spiral (vốn phụ thuộc kết quả phân tích rủi ro ở mỗi vòng).
  - **C sai:** ở Incremental, khách hàng chỉ thấy **từng phần chức năng cốt lõi** sớm, không phải *toàn bộ* hệ thống.
  - **D sai:** cả Incremental lẫn Spiral đều cho phép bổ sung thay đổi yêu cầu.

---

### Câu 16 (`q-ktpm-exam20221-016`)
**Chủ đề:** Chương 2/4 — Nhược điểm mô hình xoắn ốc

Nhược điểm lớn nhất của mô hình xoắn ốc là gì?

- **A.** Làm việc không tốt lắm với các dự án vừa và nhỏ
- **B.** Tài liệu hoá mỗi giai đoạn và đảm bảo sự đồng thuận giữa các bên liên quan
- **C.** Các chức năng mới có thể được thêm vào dự án ở các pha muộn
- **D.** Phân tích rủi ro quá nhiều mà đây là một hoạt động tương đối phức tạp

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Hoạt động **phân tích rủi ro** đòi hỏi chuyên gia giàu kinh nghiệm và tốn nhiều chi phí/công sức; nếu đánh giá sai rủi ro thì cả dự án sẽ chệch hướng (**D**). (Phương án **A** cũng là nhược điểm nhưng chỉ là hệ quả của **D**.)

---

### Câu 17 (`q-ktpm-exam20221-017`)
**Chủ đề:** Chương 3 — Tuyên ngôn Agile (Agile Manifesto)

> **⚠️ Cảnh báo lỗi dịch đề gốc:** Bản dịch tiếng Việt của cả 4 phương án đều dịch sai từ *"over"* (*hơn là / ưu tiên hơn*) thành *"dựa trên / để / trong quá trình"*. Bốn giá trị đúng của Agile Manifesto là:
> 1. *Individuals and interactions **over** processes and tools*
> 2. *Working software **over** comprehensive documentation*
> 3. *Customer collaboration **over** contract negotiation*
> 4. *Responding to change **over** following a plan*

Lựa chọn nào sau đây đúng là một giá trị trong những Tuyên ngôn về Agile?

- **A.** Đáp ứng sự thay đổi dựa trên tài liệu toàn diện
- **B.** Các cá nhân và tương tác giữa các cá nhân để tuân thủ kế hoạch
- **C.** Cộng tác với khách hàng trong quá trình đàm phán hợp [đồng]
- **D.** Phần mềm làm việc dựa trên các quy trình và công cụ

- **Đáp án:** **C** *(cặp từ duy nhất ghép đúng hai vế của cùng một giá trị gốc — **Customer collaboration** vs **contract negotiation**!)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **A, B, D** đều ghép sai hai vế của các giá trị khác nhau trong Agile Manifesto.
  - Chỉ có **C** ghép đúng cặp thuật ngữ gốc ***"Customer collaboration over contract negotiation"*** dù dịch nhầm từ *"over"* thành *"trong quá trình"* (và bị cắt chữ *"đồng"* cuối câu).

---

### Câu 18 (`q-ktpm-exam20221-018`)
**Chủ đề:** Chương 4/9 — Phạm vi quản trị dự án

Trong những vấn đề sau, vấn đề nào không thuộc phạm vi quản trị dự án?

- **A.** Lập kế hoạch dự án
- **B.** Tất cả các vấn đề liệt kê ở đây đều thuộc phạm vi quản trị dự án
- **C.** Đảm bảo chất lượng
- **D.** Kiểm tra phạm vi

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Theo PMBOK, **lập kế hoạch dự án** (Planning), **đảm bảo chất lượng** (Quality Management) và **kiểm tra phạm vi** (Scope Verification/Control) đều là các lĩnh vực kiến thức cốt lõi của quản trị dự án.

---

### Câu 19 (`q-ktpm-exam20221-019`)
**Chủ đề:** Chương 9 — Bug Priority vs Severity

Thông báo cho kỹ sư phát triển loại bug nào cần được sửa chữa trước được gọi là ......

- **A.** thiết lập mức độ nghiêm trọng của bug
- **B.** thiết lập mức độ ưu tiên của bug
- **C.** khả năng có thể sửa chữa được của bug
- **D.** khả năng theo vết bug

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **Priority (ưu tiên)** quyết định thứ tự lỗi nào cần được sửa **trước**; **Severity (nghiêm trọng)** đo mức độ ảnh hưởng kỹ thuật của lỗi. (Trùng câu 11 đề 20211.)

---

### Câu 20 (`q-ktpm-exam20221-020`)
**Chủ đề:** Chương 8 — Phong cách lập trình tốt

Lựa chọn nào sau đây **không** phải là một quy tắc cơ bản của phong cách lập trình tốt?

- **A.** Chú thích cho từng dòng lệnh trong mã nguồn
- **B.** Cấu trúc chương trình rõ ràng, dễ hiểu, khúc triết
- **C.** Mỗi function/method phải có một nhiệm vụ rõ ràng
- **D.** Tuân thủ quy tắc đặt tên nhất quán, gợi nhớ, có tính miêu tả

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Chỉ nên chú thích **tại sao (*why*)** đối với logic phức tạp hoặc giải thích hợp đồng hàm/lớp — việc comment từng dòng lệnh hiển nhiên (`i = i + 1 // tăng i thêm 1`) gây nhiễu và khó bảo trì khi code thay đổi. **B, C, D** đều là chuẩn clean code.

---

### Câu 21 (`q-ktpm-exam20221-021`)
**Chủ đề:** Chương 1 — Phân loại phần mềm

Trong các liệt kê sau, liệt kê nào chỉ chứa các ứng dụng hệ thống?

- **A.** MySQL, Access, Python
- **B.** Windows, Office, Unikey
- **C.** Windows, Partition Magic, Antivirus, File Management
- **D.** Tất cả các lựa chọn trên đều đúng

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **Phần mềm/ứng dụng hệ thống (*System software*):** hệ điều hành và các tiện ích quản lý tài nguyên máy tính (**Windows, Partition Magic, Antivirus, File Management**).
  - **A** chứa phần mềm lập trình/DBMS; **B** chứa phần mềm ứng dụng văn phòng (**Office, Unikey**).

---

### Câu 22 (`q-ktpm-exam20221-022`)
**Chủ đề:** Chương 9 — Các mức độ kiểm thử

Đâu là phát biểu đúng về mức độ kiểm thử?

- **A.** Kiểm thử hệ thống và kiểm thử tích hợp
- **B.** Kiểm thử đơn vị và kiểm thử cấu trúc
- **C.** Kiểm thử hồi quy
- **D.** Kiểm thử vận hành

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **4 mức kiểm thử (*Testing Levels*):** Unit → **Integration (tích hợp)** → **System (hệ thống)** → Acceptance (chấp nhận).
  - *Kiểm thử cấu trúc* (hộp trắng) là kỹ thuật, *hồi quy* là loại kiểm thử lại sau thay đổi.

---

### Câu 23 (`q-ktpm-exam20221-023`)
**Chủ đề:** Chương 7 — Khái niệm Thiết kế phần mềm

Khái niệm về thiết kế phần mềm:

- **A.** Là các thiết kế tổng thể và thiết kế chi tiết
- **B.** Thiết kế chương trình, dữ liệu và giao diện
- **C.** Là 1 trong các giai đoạn của vòng đời phần mềm
- **D.** Là giai đoạn tiếp theo của PT nhằm xây dựng mô hình vật lý của PM về xử lý, dữ liệu, giao diện

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Theo bài giảng IT3180, phân tích tạo ra *mô hình logic*, còn **thiết kế phần mềm** là giai đoạn **ngay sau phân tích** nhằm chuyển hóa thành **mô hình vật lý** về xử lý, dữ liệu và giao diện (**D** bao hàm và định nghĩa chính xác hơn các câu A, B, C).

---

### Câu 24 (`q-ktpm-exam20221-024`)
**Chủ đề:** Chương 9 — Kỹ thuật kiểm thử

Kiểm thử được thực hiện bằng cách xác thực mã nguồn được gọi là gì?

- **A.** Kiểm thử hộp trắng
- **B.** Kiểm thử đơn vị
- **C.** Kiểm thử hộp đen
- **D.** Kiểm thử hồi quy

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **Kiểm thử hộp trắng (*White-box / Structural Testing*)** thiết kế ca kiểm thử dựa trực tiếp trên việc **đọc và kiểm tra cấu trúc mã nguồn bên trong** (bao phủ câu lệnh, nhánh, đường cơ sở).

---

### Câu 25 (`q-ktpm-exam20221-025`)
**Chủ đề:** Chương 2 — Mô hình chế thử (Prototyping)

Hình vẽ sau đây mô tả loại mô hình chế thử nào?

![](../diagrams/svg-ktpm-exam20221-q25.svg)

- **A.** Throwaway Prototype
- **B.** Evolutionary Prototype
- **C.** Requirement Prototype
- **D.** Incremental Prototype

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Sơ đồ thể hiện vòng lặp **phản hồi → tinh chỉnh yêu cầu → tinh chỉnh nguyên mẫu** (*Refine Prototype → Feedback*) lặp đi lặp lại để biến trực tiếp nguyên mẫu thành **Final Product** ⇒ đây là **Evolutionary Prototype (chế thử tiến hóa)**.

---

### Câu 26 (`q-ktpm-exam20221-026`)
**Chủ đề:** Chương 9 — Kiểm thử hồi quy

Thực hiện kiểm thử lại toàn bộ hệ thống phần mềm sau khi một thay đổi được tạo ra được gọi là gì?

- **A.** Kiểm thử hệ thống
- **B.** Kiểm thử tích hợp
- **C.** Kiểm thử lại (retesting)
- **D.** Kiểm thử hồi quy

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **Kiểm thử hồi quy (*Regression Testing*)** kiểm tra lại toàn bộ (hoặc tập con đại diện) các chức năng đã chạy tốt trước đó để đảm bảo thay đổi mới **không làm hỏng tính năng cũ**. Khác với *retesting* (**C**) chỉ kiểm tra lại riêng lỗi vừa sửa.

---

### Câu 27 (`q-ktpm-exam20221-027`)
**Chủ đề:** Chương 7 — Kiến trúc phần mềm

Hình ảnh sau đây mô tả kiến trúc đơn giản của một hệ điều hành, hãy cho biết hình ảnh phù hợp với kiểu kiến trúc nào?

![](../diagrams/svg-ktpm-exam20221-q27.svg)

- **A.** Kiến trúc lấy dữ liệu làm trung tâm
- **B.** Kiến trúc luồng dữ liệu (đường ống và bộ lọc)
- **C.** Kiến trúc phân lớp
- **D.** Kiến trúc gọi và trả về

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Các vòng tròn đồng tâm đại diện cho từng **tầng/lớp trừu tượng** xếp chồng từ trong ra ngoài (Phần cứng → Kernel → Dịch vụ hệ thống → Ứng dụng/UI), mỗi lớp chỉ giao tiếp với lớp lân cận ⇒ **Kiến trúc phân lớp (*Layered Architecture*)**.
  - *Ghi chú nguồn:* Ảnh PNG gốc bị mất chữ do vùng nền đen trong suốt, nên SVG minh họa có ghi chú rõ nhãn mô tả 4 lớp của hệ điều hành.

---

### Câu 28 (`q-ktpm-exam20221-028`)
**Chủ đề:** Chương 3 — Burndown Chart trong Scrum

Mục đích của lược đồ Burndown Chart là gì?

- **A.** Hiển thị tiến độ của dự án
- **B.** Đánh giá lượng công việc còn lại theo thời gian
- **C.** Tốc độ hoàn thành công việc của các thành viên trong Sprint
- **D.** Đánh giá mức độ hoàn thành công việc theo thời gian

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Trục tung của **Burndown Chart** luôn biểu diễn **lượng công việc còn lại (*remaining work* — story points hoặc giờ)**, trục hoành biểu diễn **thời gian (ngày trong Sprint)** — đường lý tưởng đi dốc xuống về `0`.

---

### Câu 29 (`q-ktpm-exam20221-029`)
**Chủ đề:** Chương 3 — Vai trò trong Scrum

*(Câu hỏi trùng với Câu 11 trong đề gốc `exam-ktpm-20221-ck`.)*

Trong mô hình Agile Scrum, đâu là vai trò của kĩ sư kiểm thử phần mềm?

- **A.** Gửi báo cáo thực hiện kiểm thử cho các bên liên quan (người phát triển, quản lý dự án, khách hàng, đối tác,...)
- **B.** Tạo kịch bản kiểm thử tự động
- **C.** Tìm lỗi của thành phần phát triển trong sprint hiện tại
- **D.** Trong Scrum không có vai trò Kĩ sư kiểm thử (Tester)

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Tương tự Câu 11: Scrum chỉ có 3 vai trò chính thức (**Product Owner**, **Scrum Master**, **Developers**) và không có vai trò riêng biệt là **Tester**.

---

### Câu 30 (`q-ktpm-exam20221-030`)
**Chủ đề:** Chương 2 — Mô hình phát triển phần mềm

Hai mô hình phần mềm cho phép các yêu cầu phần mềm chưa cần xác định rõ ràng ở các giai đoạn sớm của dự án?

- **A.** Waterfall & Spiral
- **B.** Spiral & Prototype
- **C.** Incremental & Prototype
- **D.** Waterfall & RAD

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **Waterfall** (có ở A và D) bắt buộc yêu cầu phải rõ ràng ngay từ đầu ⇒ loại A, D.
  - **Incremental** thường cần phác thảo đầy đủ phạm vi tổng thể để chia gói tăng dần.
  - **Spiral & Prototype** (**B**) là hai mô hình sinh ra để **khám phá, làm rõ yêu cầu dần dần** khi ban đầu yêu cầu còn mơ hồ.

---

### Câu 31 (`q-ktpm-exam20221-031`)
**Chủ đề:** Chương 4 — Phương pháp đường găng (CPM)

Kĩ thuật cho phép tính toán ngày bắt đầu sớm và ngày kết thúc sớm trong mạng lịch trình?

- **A.** Forward Pass - thực hiện từ node đầu tiên đến node cuối cùng trong mạng
- **B.** Kỹ thuật phân tích
- **C.** Backward Pass - thực hiện ngược từ node cuối cùng trở về node đầu tiên trong mạng
- **D.** Kỹ thuật ước lượng 3 điểm

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **Forward Pass (duyệt xuôi)** từ đầu đến cuối mạng tính **ES** (*Early Start*) và **EF** (*Early Finish*).
  - **Backward Pass (duyệt ngược)** từ cuối về đầu tính **LS** (*Late Start*) và **LF** (*Late Finish*).

---

### Câu 32 (`q-ktpm-exam20221-032`)
**Chủ đề:** Chương 2 — Mô hình tăng dần (Incremental)

Lựa chọn nào chỉ ra ưu điểm quan trọng nhất của mô hình tăng dần?

- **A.** Dễ dàng kiểm thử và sửa lỗi
- **B.** Mô hình này thường được dùng khi muốn phát triển một sản phẩm nhanh chóng đẩy ra thị trường
- **C.** Dễ dàng kiểm thử và sửa lỗi, nhanh chóng đẩy sản phẩm ra thị trường
- **D.** Khách hàng có thể phản hồi về từng phiên bản ”tăng dần”

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Mô hình tăng dần chia nhỏ thành các bản *increment* nên đồng thời **dễ kiểm thử/sửa lỗi từng phần** và **đưa nhanh sản phẩm lõi ra thị trường sớm** (**C** tổng hợp đầy đủ cả **A** và **B**).

---

### Câu 33 (`q-ktpm-exam20221-033`)
**Chủ đề:** Chương 8 — Xây dựng phần mềm (Software Construction)

Lựa chọn nào sau đây **không** phải là một mục tiêu của việc xây dựng phần mềm?

- **A.** Thực hiện các tác vụ theo chỉ định của thiết kế
- **B.** Làm cho mã nguồn dễ đọc, dễ hiểu hơn
- **C.** Giảm chi phí của các giai đoạn kiểm thử và bảo trì
- **D.** Biên soạn tài liệu đi kèm với mã nguồn

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Trong slide Chương 8 IT3180, mục tiêu chính của *xây dựng phần mềm* là hiện thực hóa thiết kế (**A**), giữ mã rõ ràng/dễ đọc (**B**) nhằm giảm chi phí kiểm thử và bảo trì (**C**). **Biên soạn tài liệu đi kèm mã nguồn** (**D**) là một *hoạt động hỗ trợ* xuyên suốt vòng đời, không được liệt kê là mục tiêu cốt lõi của giai đoạn xây dựng trong câu hỏi này.

---

### Câu 34 (`q-ktpm-exam20221-034`)
**Chủ đề:** Chương 7 — Đọc biểu đồ lớp UML nâng cao

Phát biểu nào sau đây là đúng với biểu đồ lớp sau đây

![](../diagrams/svg-ktpm-exam20221-q34.svg)

- **A.** Tồn tại các thể hiện của lớp B không liên kết với bất kỳ một thể hiện nào của lớp A1 và A2
- **B.** Tồn tại các thể hiện của lớp B không liên kết với bất kỳ một thể hiện nào của lớp A1
- **C.** Một thể hiện không trực tiếp của lớp A có thể liên kết với một thể hiện của lớp A2
- **D.** Một đối tượng của lớp A1 có quan hệ với lớp A thông qua quan hệ ”là một phần”

- **Đáp án:** **B** *(lưu ý kỹ thuật UML 2: phát biểu **C** cũng đúng vì `A` trừu tượng có tự liên kết `* — *` nên một thể hiện của `A1`/`A2` — tức "thể hiện không trực tiếp của A" — có thể liên kết với một thể hiện của `A2`!)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - **A sai:** Mỗi thể hiện của `B` bắt buộc liên kết với **ít nhất 2** (`2..*`) thể hiện của `A`; mà `A` là `{abstract}` nên mọi thể hiện của `A` phải thuộc `A1` hoặc `A2` ⇒ không thể không liên kết với *cả* `A1` lẫn `A2`.
  - **B đúng:** Một thể hiện của `B` hoàn toàn có thể liên kết với 2 (hoặc nhiều hơn) thể hiện của **`A2`** mà **không liên kết với bất kỳ thể hiện `A1` nào**.
  - **D sai:** `A1 ──▷ A` là quan hệ **kế thừa ("is-a")**, không phải *"là một phần" (part-of / aggregation)*.

---

### Câu 35 (`q-ktpm-exam20221-035`)
**Chủ đề:** Chương 2 — Mô hình chế thử (Prototyping)

Hình vẽ sau mô tả loại mô hình chế thử nào?

![](../diagrams/svg-ktpm-exam20221-q35.svg)

- **A.** Incremental Prototype
- **B.** Throwaway Prototype
- **C.** Requirement Prototype
- **D.** Evolutionary Prototype

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Luồng đi thẳng 1 lần: `Initial Requirements → Rapid Prototype → Client Feedback → Specify Final Requirements` (dừng lại ở **đặc tả yêu cầu cuối cùng**, không cải tiến tiếp nguyên mẫu thành sản phẩm cuối) ⇒ **Throwaway Prototype (chế thử bỏ đi)**.

---

### Câu 36 (`q-ktpm-exam20221-036`)
**Chủ đề:** Chương 6 — Use Case UML 2 (`mother`, `daughter`, `cook dinner`, `mix cocktails`)

Hãy mô hình hoá tình huống sau đây bằng biểu đồ UML usecase (2.0): *A mother cooks dinner together with her daughter. In the course of that, the mother always has to mix the cocktail - Một người mẹ nấu bữa tối cùng với con gái, trong quá trình thực hiện điều đó, người mẹ luôn luôn là người thực hiện việc pha chế cốc-tai*.

![](../diagrams/svg-ktpm-exam20221-q36.svg)

- **A.** Xem hình **A** trong sơ đồ trên
- **B.** Xem hình **B** trong sơ đồ trên
- **C.** Xem hình **C** trong sơ đồ trên
- **D.** Xem hình **D** trong sơ đồ trên

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Phân tích đề:
    - Cả `mother` và `daughter` đều tham gia `cook dinner`.
    - *"always has to mix the cocktail"* ⇒ `cook dinner` **`<<include>>`** `mix cocktails` (mũi tên hướng từ `cook dinner` sang `mix cocktails`).
    - *"the **mother** always has to mix"* ⇒ **chỉ có `mother`** liên kết với `mix cocktails` (**A đúng**).
  - **B sai:** không nối rõ `mother` với `mix cocktails` (gây mơ hồ ai pha chế).
  - **C sai:** nối `{abstract} both` với `mix cocktails` ⇒ hiểu nhầm cả con gái cũng pha chế được.
  - **D sai:** dùng bội số `2` trên `{abstract} both` — không cấm được 2 mẹ hoặc 2 con gái cùng nấu, và mất thông tin riêng *mẹ* phải pha cốc-tai.

---

### Câu 37 (`q-ktpm-exam20221-037`)
**Chủ đề:** Chương 6 — Công cụ đặc tả hình thức

Công cụ đặc tả hình thức các yêu cầu chức năng của phần mềm theo tiếp cận cấu trúc. Chọn phát biểu đúng nhất.

- **A.** Tất cả các mục trên
- **B.** Biểu đồ luồng dữ liệu DFD, Máy trạng thái hữu hạn FSM, Mạng Petri, ngôn ngữ đặc tả Z
- **C.** Đặc tả bằng ngôn ngữ tự nhiên có cấu trúc
- **D.** Biểu đồ luồng dữ liệu DFD, Máy trạng thái hữu hạn FSM, Mạng Petri

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - *Ngôn ngữ tự nhiên có cấu trúc* (**C**) là công cụ bán hình thức (không phải đặc tả hình thức toán học) ⇒ loại C và A.
  - Giữa **B** và **D**, **B** liệt kê đầy đủ hơn vì bao gồm cả **ngôn ngữ đặc tả hình thức `Z`** (dựa trên lý thuyết tập hợp & logic vị từ) bên cạnh DFD, FSM và mạng Petri.

---

### Câu 38 (`q-ktpm-exam20221-038`)
**Chủ đề:** Chương 8 — Tái cấu trúc mã nguồn (Refactoring)

Lựa chọn nào là quá trình cải thiện mã nguồn mà không cần viết thêm các chức năng mới, làm cho mã nguồn sạch hơn và chuyển đổi thiết kế phức tạp khó hiểu thành đơn giản.

- **A.** Rà soát mã nguồn
- **B.** Gỡ lỗi mã nguồn
- **C.** Biên soạn tài liệu đi kèm mã nguồn
- **D.** Tái cấu trúc mã nguồn

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Theo Martin Fowler, **Refactoring (Tái cấu trúc mã nguồn)** là thay đổi cấu trúc bên trong của mã nguồn để dễ đọc/dễ bảo trì hơn mà **không làm thay đổi hành vi bên ngoài** (không thêm chức năng mới).

---

### Câu 39 (`q-ktpm-exam20221-039`)
**Chủ đề:** Chương 1 — Định nghĩa Pressman về CNPM

Theo Pressman, công nghệ phần mềm là bộ môn tích hợp … để phát triển phần mềm máy tính.

- **A.** các kỹ thuật, phương pháp luận công nghệ học
- **B.** quy trình, các phương pháp, các công cụ
- **C.** các nguyên tắc công nghệ
- **D.** các phương pháp tiếp cận có hệ thống

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Trích nguyên văn *Software Engineering: A Practitioner's Approach* (Roger S. Pressman): CNPM tích hợp **3 tầng: Quy trình (*Process*) — Phương pháp (*Methods*) — Công cụ (*Tools*)** đặt trên nền tảng trọng tâm Chất lượng (*Quality Focus*).

---

### Câu 40 (`q-ktpm-exam20221-040`)
**Chủ đề:** Chương 5 — Sự cần thiết của SCM

Sự cần thiết của QL cấu hình phần mềm:

- **A.** Giúp xác định các tác động của thay đổi và kiểm soát trong pha “Xác định yêu cầu, PT Hệ thống và TK Hệ thống”
- **B.** Giúp xác định các tác động của thay đổi và kiểm soát trong tất cả các pha trong vòng đời phần mềm.
- **C.** SCM ngăn ngừa các lỗi có thể tránh được phát sinh từ các thay đổi xung đột
- **D.** Giúp xác định các tác động của thay đổi và kiểm soát trong pha “Xác định yêu cầu và PT Hệ thống”

- **Đáp án:** **B** *(lưu ý: **C** cũng là một lợi ích đúng của SCM, nhưng **B** khái quát vai trò xuyên suốt toàn bộ vòng đời phần mềm đối lập trực tiếp với hai phương án bẫy A và D bị giới hạn pha.)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Thay đổi xảy ra ở **mọi pha** (từ yêu cầu, phân tích, thiết kế, lập trình, kiểm thử tới bảo trì), do đó SCM cần thiết xuyên suốt **tất cả các pha trong vòng đời phần mềm**.

---

### Câu 41 (`q-ktpm-exam20221-041`)
**Chủ đề:** Chương 7 — Quy trình thiết kế giao diện người dùng (UI)

Mô tả nào sau đây **không** phải là một hoạt động chính trong quy trình thiết kế giao diện người dùng?

- **A.** System prototyping (Phát triển một loạt các bản mẫu để thử nghiệm)
- **B.** User analysis (Tìm hiểu người dùng sẽ làm gì với hệ thống)
- **C.** Interface evaluation (Thử nghiệm các bản mẫu cùng với người dùng)
- **D.** Interface programming (Lập trình giao diện)

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Theo Sommerville, **3 hoạt động cốt lõi** trong quy trình thiết kế UI (vòng lặp) là: **User analysis** (**B**) → **System prototyping** (**A**) → **Interface evaluation** (**C**). *Lập trình giao diện* (**D**) thuộc pha cài đặt (*implementation*).

---

### Câu 42 (`q-ktpm-exam20221-042`)
**Chủ đề:** Chương 1 — Định nghĩa Công nghệ phần mềm

Đâu **không** là định nghĩa của công nghệ phần mềm?

- **A.** Là lĩnh vực liên quan đến lý thuyết, phương pháp và công cụ dùng cho phát triển phần mềm
- **B.** Là việc xây dựng phần mềm nhiều phiên bản bởi nhiều người
- **C.** Là lĩnh vực khoa học về các phương pháp luận, kỹ thuật và công cụ tích hợp trong quy trình sản xuất và vận hành phần mềm nhằm tạo ra phần mềm với những chất lượng mong muốn
- **D.** Là lĩnh vực khoa học để tạo ra chương trình máy tính, dữ liệu và các tài liệu liên quan

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Câu **B** (*"xây dựng phần mềm nhiều phiên bản bởi nhiều người"*) là câu diễn đạt phiến diện/nói đến bối cảnh *lập trình trong nhóm lớn (programming-in-the-large)* và *quản lý phiên bản*, **không phải** định nghĩa học thuật của Công nghệ phần mềm (trái với A theo Sommerville, C theo IEEE/IT3180, D nói về sản phẩm PM).

---

### Câu 43 (`q-ktpm-exam20221-043`)
**Chủ đề:** Chương 5 — Git

Câu lệnh cho phép chuyển tới một nhánh tên *new-email* là gì?

- **A.** `git branch new-email`
- **B.** `git checkout branch new-email`
- **C.** `git checkout new-email`
- **D.** `git branch -move new-email`

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - `git checkout new-email` (hoặc `git switch new-email` ở Git mới) dùng để chuyển HEAD sang nhánh `new-email`.
  - **A** chỉ tạo nhánh mới chứ không chuyển sang; **B** và **D** sai cú pháp Git.

---

### Câu 44 (`q-ktpm-exam20221-044`)
**Chủ đề:** Chương 1 — Tổng quan CNPM

Nhóm phát triển phần mềm cần phải hiểu .......

- **A.** Mong đợi của người dùng về phần mềm
- **B.** Mong đợi của khách hàng và tổ chức của khách hàng nơi họ làm việc về phần mềm
- **C.** Mong đợi của khách hàng, tổ chức của khách hàng, của người dùng cuối sản phẩm phần mềm về phần mềm
- **D.** Mong đợi của khách hàng về phần mềm

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Trùng Câu 5 đề 20211: phải hiểu đầy đủ mong đợi của cả 3 nhóm stakeholder (**khách hàng**, **tổ chức của khách hàng**, và **người dùng cuối**).

---

### Câu 45 (`q-ktpm-exam20221-045`)
**Chủ đề:** Chương 5 — Quy trình quản lý cấu hình phần mềm

Hoạt động nhằm đảm bảo rằng sự phát triển của hệ thống là một quá trình được quản lý và ưu tiên dành cho những thay đổi cấp bách nhất và tiết kiệm chi phí.

- **A.** Nhận dạng mục cấu hình
- **B.** Quản lý thay đổi
- **C.** Quản lý phiên bản
- **D.** Kiểm toán cấu hình

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Theo Sommerville (*Software Engineering*), **Quản lý thay đổi (*Change Management*)** đảm bảo sự tiến hóa của hệ thống được kiểm soát, phân tích chi phí/tác động và ưu tiên những thay đổi cấp bách nhất, hiệu quả chi phí nhất.
