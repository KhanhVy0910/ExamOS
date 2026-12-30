# Đề thi cuối kỳ 20211 — Kỹ thuật phần mềm (IT3180)

- **Mã học phần:** IT3180 — Nhập môn Công nghệ phần mềm
- **Kỳ thi:** Cuối kỳ 20211
- **Cấu trúc:** Phần 1: Trắc nghiệm online 20 câu (30 phút) + Phần 2: Tự luận 4 câu về hệ thống **FastFood** (6 điểm, 60 phút) — tổng cộng **24 câu** (`exam-ktpm-20211-ck`).
- **Nguồn đáp án chung:** **Lời giải AI** (đề gốc **không** công bố đáp án chính thức; **mọi dấu tích/vẽ đỏ trên ảnh chụp màn hình đều chỉ là ghi chú của sinh viên, chưa kiểm chứng**).

---

## Phần 1. Trắc nghiệm online (20 câu)

### Câu 1 (`q-ktpm-exam20211-001`)
**Chủ đề:** Chương 7 — Biểu đồ lớp UML (Multiplicity & Association)

Phát biểu nào sau đây là đúng với biểu đồ lớp sau đây?

![](../../../web-data/diagrams/svg-ktpm-class-flat-leasing-tenant.svg)

- **A.** Một Flat có thể liên kết với nhiều Tenant thông qua các Leasing Contract khác nhau
- **B.** Một Tenant có thể liên kết với cùng 1 Flat nhiều lần qua các Leasing Contract khác nhau
- **C.** Một Flat có thể liên kết với nhiều Tenant thông qua cùng 1 Leasing Contract
- **D.** Nếu 1 Flat bị xoá thì toàn bộ Leasing Contract liên kết với nó cũng bị xoá theo
- **E.** Nếu 1 Tenant bị xoá thì toàn bộ Leasing Contract liên kết với nó cũng bị xoá theo

- **Đáp án:** **A** *(lưu ý quan trọng: xét chặt chẽ theo UML 2, **cả A, B và C đều đúng**! Trong câu hỏi gốc của *UML @ Classroom* đây là câu chọn nhiều đáp án hoặc bản dịch Moodle bỏ mất lựa chọn chuẩn — xem phân tích chi tiết bên dưới.)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; không có dấu đỏ ở câu này)
- **Giải thích chi tiết:**
  - Sơ đồ chỉ gồm **liên kết thường (Association)** — **không** có hình thoi đặc (Composition) ⇒ **D** và **E** chắc chắn **sai** (không xóa dây chuyền).
  - Đọc bội số:
    - `1 Flat` gắn với `* Leasing Contract`, mỗi `Leasing Contract` gắn với đúng `1 Flat`.
    - `1 Leasing Contract` gắn với `* Tenant`, và `1 Tenant` gắn với `* Leasing Contract`.
  - Do đó:
    - **A đúng:** 1 `Flat` → nhiều `Leasing Contract` → nhiều `Tenant`.
    - **B đúng về mặt cấu trúc:** 1 `Tenant` → nhiều `Leasing Contract`, mỗi hợp đồng có thể trỏ tới cùng 1 `Flat` (không có ràng buộc `{unique}` nào cấm).
    - **C đúng:** 1 `Flat` → 1 `Leasing Contract` → nhiều `Tenant` (nhiều người thuê chung một hợp đồng cho 1 căn hộ).
  - Trong đề thi HUST chọn 1 đáp án, **A** là câu tổng quát và được chọn phổ biến nhất (lưu ý nếu gặp lại ở dạng *multi-select*, hãy chọn cả A, B, C).

---

### Câu 2 (`q-ktpm-exam20211-002`)
**Chủ đề:** Chương 7 — Quan hệ Aggregation trong UML

Phát biểu nào sau đây về biểu đồ class sau là đúng?

![](../diagrams/svg-ktpm-exam20211-q2.svg)

- **A.** A là một phần của B
- **B.** Cấu trúc các object tạo từ các quan hệ này tạo ra một cấu trúc cây
- **C.** Nếu một thể hiện của A bị xoá, thể hiện của B liên kết với A qua quan hệ này cũng bị xoá theo
- **D.** Nếu một thể hiện của B bị xoá, thể hiện của A liên kết với B qua quan hệ này cũng bị xoá theo
- **E.** Nếu một thể hiện của A bị xoá, thể hiện của B liên kết với A qua quan hệ này không bị ảnh hưởng

- **Đáp án:** **E**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh E trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - Hình thoi **rỗng** (unfilled diamond) đặt ở đầu **A** biểu thị quan hệ **Aggregation** (tập hợp lỏng): **A là toàn thể (whole), B là bộ phận (part)**.
  - **A sai** vì ngược vai trò (B là một phần của A).
  - **B sai** vì Aggregation cho phép chia sẻ bộ phận (cấu trúc có thể là đồ thị, không bắt buộc là cây chặt chẽ như Composition).
  - **C, D sai** vì đó là xóa dây chuyền của **Composition** (hình thoi đặc).
  - **E đúng** vì trong Aggregation, vòng đời của bộ phận **B độc lập** với toàn thể **A**.

---

### Câu 3 (`q-ktpm-exam20211-003`)
**Chủ đề:** Chương 7 — Cú pháp biểu đồ lớp UML

Phát biểu nào sau đây là đúng về biểu đồ lớp trong UML?

- **A.** Mỗi thuộc tính của lớp đều phải có kiểu giá trị
- **B.** Mọi lớp đều cần phải có các thuộc tính và các phương thức
- **C.** Các phương thức có thể có tham số và kiểu giá trị trả về
- **D.** Một lớp có thể là lớp trừu tượng nhưng không có một phương thức trừu tượng nào
- **E.** Mỗi lớp trong biểu đồ lớp đều có một phần mô tả thông tin chung về class, vai trò và trách nhiệm

- **Đáp án:** **C** *(lưu ý UML 2 / Java: phát biểu **D** cũng đúng về mặt kỹ thuật!)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh C trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - **C đúng:** Theo cú pháp UML: `visibility name(paramList) : returnType` — cả danh sách tham số lẫn kiểu trả về đều là tùy chọn.
  - **A sai:** Trong giai đoạn phân tích/mức khái niệm, thuộc tính không bắt buộc phải ghi kiểu dữ liệu.
  - **B sai:** Một lớp có thể chỉ có tên, hoặc chỉ có thuộc tính (data class), hoặc chỉ có phương thức (utility/service).
  - **E sai:** Ngăn mô tả vai trò/trách nhiệm không phải là ngăn bắt buộc trong ký hiệu lớp UML.
  - *Lưu ý kỹ thuật về **D**:* Trong chuẩn UML 2 và Java/C#, một lớp `abstract` thực sự *có thể* không chứa phương thức `abstract` nào (để ngăn khởi tạo trực tiếp). Tuy nhiên trong bộ câu hỏi đơn chọn này, **C** là đáp án trực diện và chuẩn giáo trình nhất.

---

### Câu 4 (`q-ktpm-exam20211-004`)
**Chủ đề:** Chương 5 — Quản lý cấu hình phần mềm (SCM)

Khái niệm Quản lý cấu hình phần mềm (SCM)

- **A.** Gồm các nguyên tắc và kỹ thuật đánh giá và kiểm soát sự thay đổi đối với các sản phẩm phần mềm sau quá trình kỹ thuật phần mềm.
- **B.** Giúp cho việc kiểm soát tác động của các thây đổi trong xây dựng PM.
- **C.** Gồm các nguyên tắc và kỹ thuật đánh giá và kiểm soát sự thay đổi đối với các sản phẩm phần mềm trong quá trình kỹ thuật phần mềm.
- **D.** Gồm các nguyên tắc và kỹ thuật đánh giá và kiểm soát sự thay đổi đối với các sản phẩm phần mềm trong và sau quá trình kỹ thuật phần mềm.

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh D trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - Theo IEEE / Pressman, SCM là tập hợp các hoạt động theo dõi và kiểm soát thay đổi diễn ra **trong suốt quá trình phát triển lẫn sau khi bàn giao (bảo trì)** — tức **trong và sau quá trình kỹ thuật phần mềm**.
  - Các phương án A, B, C đều thiếu phạm vi (chỉ *trong*, chỉ *sau*, hoặc chỉ giai đoạn *xây dựng*).

---

### Câu 5 (`q-ktpm-exam20211-005`)
**Chủ đề:** Chương 1 — Tổng quan CNPM

Nhóm phát triển phần mềm cần phải hiểu .......

- **A.** Mong đợi của khách hàng, tổ chức của khách hàng, của người dùng cuối sản phẩm phần mềm về phần mềm
- **B.** Mong đợi của khách hàng và tổ chức của khách hàng nơi họ làm việc về phần mềm
- **C.** Mong đợi của người dùng về phần mềm
- **D.** Mong đợi của khách hàng về phần mềm

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh A trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - Các bên liên quan (*stakeholders*) cần thấu hiểu đầy đủ bao gồm **khách hàng** (người đặt hàng/tài trợ), **tổ chức của khách hàng** (môi trường nghiệp vụ/chính sách) và **người dùng cuối** (người trực tiếp thao tác hệ thống). Các phương án B, C, D đều thiếu đối tượng.

---

### Câu 6 (`q-ktpm-exam20211-006`)
**Chủ đề:** Chương 9 — Kiểm thử chấp nhận

Kiểm thử chấp nhận được thực hiện ở phía khách hàng, tại môi trường làm việc của khách hàng được gọi là

- **A.** Kiểm thử hộp trắng
- **B.** Kiểm thử hồi quy
- **C.** Kiểm thử hộp xám
- **D.** Kiểm thử beta

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh D trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - **Kiểm thử Beta (*Beta Testing*):** thực hiện bởi người dùng/khách hàng thật ngay **tại môi trường của khách hàng**, không có mặt trực tiếp của đội phát triển (ngược với **Alpha Testing** làm tại môi trường của nhà phát triển).
  - A, C là kỹ thuật thiết kế ca kiểm thử theo mức truy cập mã nguồn; B là kiểm thử lại sau khi sửa đổi.

---

### Câu 7 (`q-ktpm-exam20211-007`)
**Chủ đề:** Chương 7 — Biểu đồ lớp UML

> **⚠️ Cảnh báo lỗi đề gốc:** Đề bài viết *"quan hệ **composition** giữa hai lớp A và B"*, nhưng hình ảnh chụp thực tế từ màn hình thi vẽ **mũi tên kế thừa (Generalization — tam giác rỗng)** từ `B` trỏ lên `A`, hoàn toàn **không có hình thoi đặc Composition**!

Phát biểu nào sau đây là đúng về quan hệ composition giữa hai lớp A và B?

![](../diagrams/svg-ktpm-exam20211-q7.svg)

- **A.** Nhiều thể hiện của lớp B có thể liên kết với cùng một thể hiện của lớp C
- **B.** Thể hiện của lớp B cũng là thể hiện của lớp A
- **C.** Một thể hiện của lớp C có thể không liên kết với bất kỳ thể hiện nào của lớp B
- **D.** Một thể hiện của lớp A liên kết với * thể hiện của lớp C

- **Đáp án:** **B** *(xét trực tiếp theo quan hệ `B ──▷ A` vẽ trên sơ đồ gốc; đồng thời lưu ý A và C cũng đúng với liên kết `* — *` giữa B và C!)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; nét gạch đỏ cạnh B trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - Trên sơ đồ gốc, mũi tên **tam giác rỗng** hướng từ **B** lên **A** biểu thị **Generalization (kế thừa "is-a")**: mỗi thể hiện của lớp con **B** cũng là một thể hiện của lớp cha **A** ⇒ **B đúng**.
  - **D sai** vì lớp liên kết với `C` là `B` (không phải `A` nói chung; một thể hiện của `A` không nhất thiết là `B`).
  - *Lưu ý:* do đề bài gốc gõ nhầm "composition" và lấy hình kế thừa `* — *`, phát biểu A và C cũng mô tả đúng bản chất multiplicity `*` (từ 0 đến nhiều) giữa B và C — nhưng B là phát biểu duy nhất nói về mối quan hệ giữa **A và B** như câu hỏi đề cập.

---

### Câu 8 (`q-ktpm-exam20211-008`)
**Chủ đề:** Chương 7 — Biểu đồ lớp UML & Ràng buộc `{xor}`

Tình huống sau đây có thể được biểu diễn như thế nào? Mỗi một Talk chỉ được phép thực hiện bởi 1 Professor hoặc 1 trợ giảng.

![](../diagrams/svg-ktpm-exam20211-q8.svg)

- **A.** `Talk (*—1) Professor` và `Talk (*—1) Assistant` với ràng buộc nét đứt `{xor}` giữa hai liên kết
- **B.** `Talk (*—1) Professor` và `Talk (*—1) Assistant` không có ràng buộc `{xor}`
- **C.** `Talk (*—1) {abstract} Staff`, với `Professor` và `Assistant` kế thừa từ `Staff`
- **D.** Một lớp duy nhất `Talk` có thuộc tính `lecturer: String`

- **Đáp án:** **A** *(lưu ý quan trọng: **C** cũng là cách mô hình hóa hướng đối tượng hợp lệ và tương đương về ngữ nghĩa trong UML 2!)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh C trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - **A đúng (trực diện):** Ràng buộc **`{xor}`** giữa hai liên kết `Talk — Professor` và `Talk — Assistant` quy định mỗi thể hiện `Talk` chỉ liên kết với **đúng một trong hai** (hoặc 1 Professor, hoặc 1 Assistant, không được đồng thời cả hai hay không có ai).
  - **C cũng hợp lệ về mặt OO:** Nhờ lớp cha trừu tượng `{abstract} Staff`, mỗi thể hiện `Staff` bắt buộc là `Professor` hoặc `Assistant` và bội số `1` đảm bảo mỗi `Talk` do đúng 1 người đảm nhận (trừ khi về sau có thêm lớp con khác kế thừa `Staff`). Tuy nhiên câu đề không nhắc đến khái niệm `Staff` nên nhiều bộ đề chọn **A** vì kiểm tra trực tiếp ký hiệu `{xor}`.
  - **B sai:** Thiếu `{xor}` nghĩa là mỗi `Talk` phải có *đồng thời cả* 1 Professor **và** 1 Assistant.
  - **D sai:** Biểu diễn bằng chuỗi `String` làm mất hoàn toàn kiểu đối tượng và quan hệ giữa các lớp.

---

### Câu 9 (`q-ktpm-exam20211-009`)
**Chủ đề:** Chương 4 — Quản lý rủi ro dự án

Một yếu tố không biết trước mà khi nó xảy ra thì có thể ảnh hưởng đến việc hoàn thành các mục tiêu của dự án?

- **A.** Trạng thái dự án.
- **B.** Chất lượng phần mềm.
- **C.** Rủi ro dự án.
- **D.** Cấu hình hệ thống.

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh C trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - Theo PMBOK, **Rủi ro dự án (*Project Risk*)** là một sự kiện hoặc điều kiện không chắc chắn mà nếu xảy ra sẽ gây ảnh hưởng tích cực hoặc tiêu cực đến các mục tiêu của dự án (tiến độ, chi phí, phạm vi, chất lượng).

---

### Câu 10 (`q-ktpm-exam20211-010`)
**Chủ đề:** Chương 6 — Quan hệ `<<include>>` vs `<<extend>>` trong Use Case UML 2

Hãy mô hình hoá tình huống sau đây bằng biểu đồ UML usecase (2.0): *(A teacher is conducting the interview with her student, in the course of that the teacher always has to grade the student - Một giáo viên thực hiện cuộc phỏng vấn cùng với sinh viên của mình, trong quá trình thực hiện điều đó, người giáo viên luôn luôn là người phải cho điểm sinh viên).*

![](../diagrams/svg-ktpm-exam20211-q10.svg)

- **A.** Mũi tên nét đứt từ `"conduct interview"` đến `"grade"` có nhãn `«extend»`
- **B.** Mũi tên tổng quát hoá (tam giác rỗng) từ `"grade"` hướng lên `"conduct interview"`
- **C.** Mũi tên nét đứt không nhãn từ `"conduct interview"` đến `"grade"`
- **D.** Mũi tên nét đứt từ `"conduct interview"` đến `"grade"` có nhãn `«include»`

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh D trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - Từ khóa quyết định: ***"always has to"*** *(luôn luôn phải thực hiện)* ⇒ quan hệ bắt buộc **`<<include>>`**.
  - Chiều mũi tên của `<<include>>` luôn đi từ **Use Case cơ sở (`conduct interview`) → Use Case được bao gồm (`grade`)** ⇒ **D đúng**.
  - **A sai:** `<<extend>>` dành cho hành vi *tùy chọn* (và mũi tên của `<<extend>>` phải đi ngược từ UC mở rộng về UC cơ sở).
  - **B sai:** Tam giác rỗng là kế thừa ("grade là một loại phỏng vấn đặc biệt" — vô nghĩa).
  - **C sai:** Mũi tên nét đứt không có stereotype `<<include>>` chỉ là dependency chung, không đúng chuẩn mô hình hóa Use Case.

---

### Câu 11 (`q-ktpm-exam20211-011`)
**Chủ đề:** Chương 9 — Quản lý lỗi (Bug Priority vs Severity)

Thông báo cho kỹ sư phát triển loại bug nào cần được sửa chữa trước được gọi là ......

- **A.** thiết lập mức độ nghiêm trọng của bug
- **B.** thiết lập mức độ ưu tiên của bug
- **C.** khả năng có thể sửa chữa được của bug
- **D.** khả năng theo vết bug

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh B trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - **Priority (mức độ ưu tiên):** xác định lỗi nào **cần được sửa trước** (liên quan đến kế hoạch/kinh doanh).
  - **Severity (mức độ nghiêm trọng):** đánh giá **tác động kỹ thuật** của lỗi đối với hệ thống (crash, sai dữ liệu, lỗi giao diện...).

---

### Câu 12 (`q-ktpm-exam20211-012`)
**Chủ đề:** Chương 3 — Agile & Scrum

Product Backlog là gì?

- **A.** Biên bản của các cuộc họp đứng hàng ngày.
- **B.** Danh sách đầy đủ các yêu cầu — bao gồm lỗi, yêu cầu nâng cao, cải tiến khả năng sử dụng và hiệu suất — hiện không có trong bản phát hành sản phẩm.
- **C.** Biểu đồ được cập nhật mỗi ngày, cho thấy công việc còn lại trong sprint.
- **D.** Danh sách các hạng mục tồn đọng được chỉ định cho một sprint, nhưng chưa hoàn thành

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh B trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - **Product Backlog** là danh sách có thứ tự ưu tiên gồm toàn bộ yêu cầu, tính năng mới, sửa lỗi, cải tiến kỹ thuật/UX/hiệu năng cần làm cho sản phẩm (do Product Owner quản lý).
  - **A** là ghi chú Daily Stand-up. **C** là **Sprint Burndown Chart**. **D** mô tả **Sprint Backlog** chưa xong.

---

### Câu 13 (`q-ktpm-exam20211-013`)
**Chủ đề:** Chương 2 — Mô hình chế thử (Prototyping)

Định nghĩa về mô hình chế thử nhanh (rapid/throwable prototype).

- **A.** Mẫu chế thử đầu tiên được tạo ra cho khách hàng xem xét càng sớm càng tốt, sau đó các quyết định sẽ được đưa ra dựa trên phản hồi của khách hàng để tạo ra một giải pháp cuối cùng.
- **B.** Mẫu chế thử đầu tiên được tạo ra, xem xét, cải tiến dựa trên phản hồi của khách hàng và quá trình cứ vậy tiếp diễn.

*(Nguồn chỉ có 2 phương án A và B.)*

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh A trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - **Throwaway / Rapid Prototyping** xây mẫu nhanh chỉ để **làm rõ yêu cầu** từ phản hồi khách hàng, sau đó **bỏ mẫu đi** và xây dựng sản phẩm thật dựa trên đặc tả cuối cùng (**A**).
  - **B** mô tả **Evolutionary Prototyping** (chế thử tiến hóa — cải tiến liên tục chính mẫu đó cho đến khi thành sản phẩm cuối).

---

### Câu 14 (`q-ktpm-exam20211-014`)
**Chủ đề:** Chương 4 — Báo cáo khả thi (Feasibility Study)

Trong các lựa chọn dưới đây, đâu là các phần trong báo cáo khả thi?

- **A.** Tất cả các đáp án đều đúng
- **B.** Tính khả thi về mặt ngân sách
- **C.** Tính khả thi về mặt kỹ thuật
- **D.** Khả năng triển khai được

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh A trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - Nghiên cứu/báo cáo khả thi bao gồm đầy đủ 3 trụ cột cơ bản: **kinh tế/ngân sách (*Economic*)**, **kỹ thuật (*Technical*)**, và **triển khai/vận hành (*Operational*)**.

---

### Câu 15 (`q-ktpm-exam20211-015`)
**Chủ đề:** Chương 6 — Yêu cầu phi chức năng

Yêu cầu phi chức năng nào phù hợp với quan điểm của đội phát triển về một sản phẩm phần mềm?

- **A.** Tính kiểm thử được
- **B.** Tính sử dụng được
- **C.** Tính linh hoạt
- **D.** Tính sẵn có

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh A trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - Đội phát triển (*developer*) trực tiếp quan tâm tới **tính kiểm thử được (*Testability*)**, khả năng bảo trì, tính khả chuyển.
  - **B (Usability)** và **D (Availability)** thuộc góc nhìn người dùng/khách hàng. **C** mơ hồ, không trực diện bằng *Testability*.

---

### Câu 16 (`q-ktpm-exam20211-016`)
**Chủ đề:** Chương 6/7 — Kế thừa Use Case UML

Trong sơ đồ use-case của UML, mối quan hệ tổng quát hoá (generalization relationship) giữa usecase A và usecase B (được hiểu là B là một trường hợp đặc biệt của A) có nghĩa là:

- **A.** A không được trừu tượng
- **B.** B kế thừa tất cả các mối quan hệ từ A
- **C.** A kế thừa tất cả các mối quan hệ từ B
- **D.** B có thể được thực thi thay vì A

- **Đáp án:** **B** *(lưu ý nhẹ: theo nguyên lý thay thế/đa hình Liskov, D cũng có khía cạnh đúng ở một số ngữ cảnh, nhưng B là định nghĩa ngữ nghĩa chuẩn nhất trong *UML @ Classroom*!)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh B trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - Khi UC **B** kế thừa UC **A** (`B ──▷ A`), **B** kế thừa toàn bộ hành vi, thuộc tính và **tất cả các mối quan hệ (liên kết actor, `<<include>>`, `<<extend>>`) từ A**.
  - **A sai:** Use Case tổng quát `A` hoàn toàn *có thể* là trừu tượng (`{abstract}`).
  - **C sai:** Kế thừa chỉ đi một chiều từ cha xuống con, không ngược lại.

---

### Câu 17 (`q-ktpm-exam20211-017`)
**Chủ đề:** Chương 1/2 — Khái niệm mẫu thử (Prototype)

Thế nào là một mẫu thử?

- **A.** Các tác vụ cần được hoàn thành đúng hạn
- **B.** Là một phần mềm mới được tạo ra cho một mục đích đặc biệt nào đó
- **C.** được coi là một phần giả lập của một phần mềm hoặc một giải pháp cho một vấn đề nào đó
- **D.** Một tác vụ trong dự án phải được hoàn thành trước khi tác vụ khác được bắt đầu

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh C trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - **Prototype (mẫu thử)** là phiên bản đầu tiên/giả lập một phần của phần mềm hoặc giải pháp nhằm mô phỏng giao diện, hành vi hoặc kiểm chứng ý tưởng với người dùng trước khi xây dựng hoàn chỉnh.

---

### Câu 18 (`q-ktpm-exam20211-018`)
**Chủ đề:** Chương 6 — Sơ đồ luồng dữ liệu (DFD)

Trong lược đồ DFDs, các tương tác giữa người dùng với hệ thống được biểu thị bằng:

- **A.** Khoanh tròn
- **B.** Mũi tên
- **C.** Hình chữ nhật
- **D.** Tam giác

- **Đáp án:** **C** *(lưu ý nhẹ: câu này rất dễ nhầm với **B. Mũi tên**! Xem phân tích kỹ bên dưới.)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh C trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - Trong bộ ký hiệu DFD:
    - **Hình chữ nhật (*External Entity / Terminator*):** biểu diễn **tác nhân bên ngoài / người dùng** tương tác với hệ thống.
    - **Mũi tên (*Data Flow*):** biểu diễn **luồng dữ liệu** trao đổi giữa các thành phần.
    - **Hình tròn (*Process*):** biểu diễn tiến trình xử lý.
  - Câu hỏi *"các tương tác giữa người dùng với hệ thống"* trong đề dịch tiếng Việt của IT3180 (có cả trong đề thi thử 20221 Q2) hay dùng để hỏi ký hiệu **External Entity (hình chữ nhật)**, tuy nhiên cách diễn đạt tiếng Việt có thể gây hiểu nhầm sang **luồng dữ liệu (mũi tên)**. Do đó cần ghi nhớ cả hai vai trò khi đi thi.

---

### Câu 19 (`q-ktpm-exam20211-019`)
**Chủ đề:** Chương 4 — Ràng buộc dự án (Triple Constraints)

Lựa chọn đáp án **không** phải là ràng buộc của một dự án.

- **A.** Đội nhóm phát triển
- **B.** Phạm vi dự án
- **C.** Ngân sách dự án
- **D.** Tài nguyên dự án

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; dấu tích đỏ cạnh A trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - Bộ ba/bộ tứ ràng buộc cổ điển trong quản lý dự án gồm: **Phạm vi (*Scope*)**, **Ngân sách/Chi phí (*Cost/Budget*)**, **Thời gian (*Time*)**, và **Tài nguyên/Chất lượng (*Resources/Quality*)**. **Đội nhóm phát triển** là *nhân lực thực hiện dự án* (có thể phân bổ/điều chỉnh), không được liệt kê là ràng buộc dự án trong câu hỏi này.

---

### Câu 20 (`q-ktpm-exam20211-020`)
**Chủ đề:** Chương 1 — Tiến hóa phần mềm

Phần mềm được phát triển theo thời gian và liên tục có những thay đổi. Thay đổi đó là:

- **A.** Thay đổi tổng kế hoạch phát triển PM
- **B.** Thay đổi về yêu cầu người dùng dẫn tới thay đổi về chương trình, dữ liệu và tài liệu
- **C.** Thay đổi về yêu cầu nghiệp vụ, về công nghệ sử dụng
- **D.** Tất cả các thành phần trên

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; nét gạch đỏ cạnh D trên ảnh chỉ là ghi chú sinh viên)
- **Giải thích chi tiết:**
  - Phần mềm luôn chịu áp lực tiến hóa từ mọi phía: thay đổi kế hoạch dự án (**A**), yêu cầu người dùng kéo theo thay đổi mã nguồn/dữ liệu/tài liệu (**B**), và thay đổi nghiệp vụ lẫn nền tảng công nghệ (**C**). Do đó **D** là đáp án chính xác.

---

## Phần 2. Tự luận — Case Study Hệ thống FastFood (6 điểm)

- **Nguồn đáp án chung Phần 2:** **Lời giải AI** (đề gốc không công bố đáp án chính thức)

### Câu 21 (`q-ktpm-exam20211-021`) — Tự luận Câu 1 (1.5 điểm)
**Đề bài:** Dựa trên case study cửa hàng đồ ăn nhanh FastFood (tìm kiếm theo keyword hoặc duyệt 3 danh mục khai vị/chính/tráng miệng → thêm vào giỏ → đặt hàng → điền địa chỉ giao hàng → thanh toán Tiền mặt / Thẻ tín dụng; có thể tạo tài khoản mới). Hãy vẽ biểu đồ Use Case mô tả cho `PlaceOrder` cùng các quan hệ với `RegisterCustomer` và `Payment` (`Cash`, `CreditCard`).

- **Biểu đồ Use Case gợi ý:**

![](../diagrams/svg-ktpm-exam20211-q21.svg)

- **Giải thích thiết kế:**
  - **Tác nhân chính:** `Customer` (khách hàng).
  - **Tác nhân phụ:** `Payment Gateway` (liên kết với `CreditCard`).
  - **`PlaceOrder` `<<include>>` `Payment`:** Đặt hàng luôn bắt buộc phải chọn và thực hiện thanh toán.
  - **`Cash` và `CreditCard` kế thừa (`──▷`) từ `Payment`:** Hai phương thức thanh toán cụ thể của `Payment`.
  - **`RegisterCustomer` `<<extend>>` `PlaceOrder`:** Việc tạo tài khoản mới/đăng nhập để lưu thông tin cho lần sau là tùy chọn (mũi tên hướng từ UC mở rộng `RegisterCustomer` về UC cơ sở `PlaceOrder`).
  - Bổ sung thêm các UC duyệt món (`Search / Browse Products`) và `Manage Cart` để bám sát mô tả bài toán.

---

### Câu 22 (`q-ktpm-exam20211-022`) — Tự luận Câu 2 (1.5 điểm)
**Đề bài:** Vẽ bảng mô tả chi tiết (Use Case Specification) cho `PlaceOrder`.

- **Đáp án gợi ý (bảng đặc tả chuẩn):**

| Mục | Nội dung |
| --- | --- |
| **Tên Use Case** | `PlaceOrder` (Đặt hàng trực tuyến) |
| **Tác nhân** | Chính: `Customer`; Phụ: `Payment Gateway` (nếu trả bằng thẻ tín dụng) |
| **Mô tả** | Khách hàng đặt các món ăn đã chọn trong giỏ hàng, nhập thông tin giao hàng và hoàn tất thanh toán. |
| **Tiền điều kiện (Pre-conditions)** | Giỏ hàng của khách hàng có ít nhất 1 sản phẩm hợp lệ. |
| **Hậu điều kiện (Post-conditions)** | Đơn hàng được lưu vào hệ thống ở trạng thái *Chờ xử lý / Đã xác nhận*, giỏ hàng được làm rỗng, gửi xác nhận cho khách. |
| **Luồng chính (Main Flow)** | 1. Khách hàng nhấn nút "Đặt hàng" từ giỏ hàng.<br>2. Hệ thống hiển thị danh sách món, tổng tiền tạm tính và biểu mẫu thông tin giao hàng (họ tên, SĐT, email, địa chỉ chi tiết).<br>3. Khách hàng nhập/kiểm tra thông tin giao hàng và chọn phương thức thanh toán (`Cash` hoặc `CreditCard`).<br>4. *(Nếu chọn `Cash`)* Hệ thống xác nhận thanh toán khi nhận hàng.<br>5. Hệ thống hiển thị màn hình tóm tắt đơn hàng để khách hàng xác nhận.<br>6. Khách hàng nhấn "Xác nhận đặt hàng".<br>7. Hệ thống lưu đơn hàng, xóa giỏ hàng và thông báo mã đơn thành công. |
| **Luồng rẽ nhánh (Alternative Flows)** | **3a.** Khách hàng chưa có tài khoản và muốn lưu thông tin → kích hoạt `RegisterCustomer` → quay lại bước 3.<br>**4a.** Khách hàng chọn `CreditCard` → Hệ thống chuyển sang form nhập số thẻ, ngày hết hạn, CVV → Gửi yêu cầu tới `Payment Gateway` → Nếu hợp lệ, tiếp tục bước 5. |
| **Luồng ngoại lệ (Exception Flows)** | **2e.** Thông tin giao hàng thiếu hoặc sai định dạng (SĐT/email) → Hệ thống báo lỗi cụ thể và yêu cầu nhập lại.<br>**4e.** Giao dịch thẻ tín dụng bị từ chối / hết thời gian chờ → Hệ thống báo lỗi thanh toán, cho phép chọn lại thẻ khác hoặc chuyển sang `Cash`. |

---

### Câu 23 (`q-ktpm-exam20211-023`) — Tự luận Câu 3 (2.0 điểm)
**Đề bài:** Cho 6 lớp khởi đầu (`OrderInfo`, `OrderItem`, `Pizza`, `Drink`, `User`, `PlaceOrderControl`), hãy bổ sung quan hệ, thuộc tính, phương thức và các lớp trung gian nếu cần để xây dựng biểu đồ lớp chi tiết cho module `PlaceOrder`.

- **Biểu đồ lớp khởi đầu (tái hiện từ trang 25 đề gốc):**

![](../diagrams/svg-ktpm-exam20211-q23.svg)

- **Biểu đồ lớp hoàn chỉnh gợi ý:**

![](../diagrams/svg-ktpm-exam20211-q23-solution.svg)

- **Giải thích các quan hệ & cải tiến:**
  1. **Tạo lớp trừu tượng `Item` (`{abstract}`):** `Pizza` và `Drink` có chung các thuộc tính `-name`, `-description`, `-category`, `-price` → rút chung lên lớp cha `Item` (giảm lặp mã, hỗ trợ mở rộng thêm `Dessert`, `Appetizer`...). `Pizza` và `Drink` **kế thừa (`──▷`)** `Item`.
  2. **`OrderInfo` ◆── `OrderItem` (Composition, `1` — `1..*`):** Mỗi dòng hàng `OrderItem` không có ý nghĩa nếu tách rời khỏi đơn hàng `OrderInfo` chứa nó; khi hủy/xóa `OrderInfo` thì các `OrderItem` thuộc về đơn đó bị xóa theo.
  3. **`OrderItem` ── `Item` (Association, `*` — `1`):** Mỗi `OrderItem` tham chiếu tới đúng 1 sản phẩm `Item` trong danh mục thực đơn.
  4. **`OrderInfo` ── `User` (Association, `*` — `1`):** Một khách hàng có thể đặt nhiều đơn, mỗi đơn thuộc về 1 khách hàng (có thể đặt `0..1` nếu cho phép khách vãng lai).
  5. **`PlaceOrderControl` ..> `OrderInfo` (Dependency):** Lớp điều khiển sử dụng/tạo `OrderInfo` để thực hiện `placeOrder()`, `payOrder()`, `updateOrder()`.
  6. **Chuẩn bị mở rộng thanh toán (nối sang Câu 4):** `PlaceOrderControl` phụ thuộc vào interface `PaymentStrategy` (`+pay(amount)`).

---

### Câu 24 (`q-ktpm-exam20211-024`) — Tự luận Câu 4 (1.0 điểm)
**Đề bài:** Hiện có `PayByCash` và `PayByCreditCard`, tương lai cần mở rộng thêm `PayByMoMo`, `PayByZaloPay`... Hãy đưa ra giải pháp thiết kế.

- **Đáp án gợi ý — Áp dụng Strategy Pattern & nguyên lý Open-Closed (OCP):**
  1. **Định nghĩa giao diện chung `PaymentStrategy` (`<<interface>>`):**
     ```java
     public interface PaymentStrategy {
         boolean pay(double amount, OrderInfo order);
     }
     ```
  2. **Các lớp cài đặt cụ thể (*Concrete Strategies*):**
     - `PayByCash implements PaymentStrategy`
     - `PayByCreditCard implements PaymentStrategy`
     - Khi cần mở rộng tương lai: chỉ cần **tạo thêm lớp mới** `PayByMoMo`, `PayByZaloPay` cài đặt `PaymentStrategy` (không phải sửa mã cũ!).
  3. **Sử dụng Dependency Injection trong `PlaceOrderControl`:**
     - `PlaceOrderControl` chỉ giữ tham chiếu kiểu `PaymentStrategy` và gọi `strategy.pay(order.calcTotal(), order)`.
     - Tuân thủ nguyên lý **OCP** (*mở cho mở rộng, đóng cho sửa đổi*) và **DIP** (*phụ thuộc vào abstraction thay vì concrete class*), giảm kết nối chặt (*low coupling*).
