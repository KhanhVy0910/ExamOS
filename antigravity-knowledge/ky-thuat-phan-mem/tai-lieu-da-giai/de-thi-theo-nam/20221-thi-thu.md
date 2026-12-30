# Đề thi thử 20221 — Kỹ thuật phần mềm (IT3180)

- **Mã học phần:** IT3180 — Nhập môn Công nghệ phần mềm (MOOC `study.soict.ai`)
- **Cấu trúc:** **26 câu duy nhất** (25 MCQ + 1 Đúng/Sai) đã loại bỏ trùng lặp qua 3 lần làm thử (`exam-ktpm-20221-mock`).
- **Nguồn đáp án chung:** **Lời giải AI** (đề gốc **không** công bố đáp án chính thức; **mọi nút xanh radio và vòng tròn đỏ trên ảnh chụp màn hình đều chỉ là ghi chú/lần chọn thử của sinh viên, KHÔNG phải đáp án chính thức**).

---

### Câu 1 (`q-ktpm-exam20221m-001`)
**Chủ đề:** Chương 5 — Quản lý cấu hình phần mềm (SCM)

Nhiệm vụ Quản lý cấu hình phần mềm (Software Configuration Management (SCM))

- **A.** Quản lý các phiển bản của hệ thống (versions)
- **B.** Quản lý các hệ thống đang phát triển và kiểm soát các chi phí liên quan
- **C.** Quản lý tất cả các yếu tố trên
- **D.** Là quản lý con người

- **Đáp án:** **C** *(lưu ý nhẹ: một số đề cũ chỉ chọn **A** vì cho rằng "kiểm soát chi phí" là việc của Quản lý dự án — xem giải thích chi tiết bên dưới!)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; chọn thử của SV: Lần 1 xanh A / đỏ B, Lần 2 xanh B — đều chưa kiểm chứng)
- **Giải thích chi tiết:**
  - Theo Sommerville (*Software Configuration Management*), SCM quản lý các phiên bản/phát hành của hệ thống (**A**) **và** kiểm soát sự thay đổi của hệ thống đang phát triển kèm chi phí/tác động liên quan đến thay đổi đó (**B**), không phải quản lý con người (**D**). Vì vậy theo nguyên văn slide bài giảng CNPM, **C** (gồm cả A và B) là đáp án đầy đủ nhất; tuy nhiên khi thi cần cảnh giác nếu giảng viên muốn nhấn mạnh riêng **A**.

---

### Câu 2 (`q-ktpm-exam20221m-002`)
**Chủ đề:** Chương 6 — Sơ đồ luồng dữ liệu (DFD)

Trong lược đồ DFDs, các tương tác giữa người dùng với hệ thống được biểu thị bằng:

- **A.** Mũi tên
- **B.** Hình chữ nhật
- **C.** Tam giác
- **D.** Khoanh tròn

- **Đáp án:** **B** *(lưu ý giống đề 20211 Câu 18: câu hỏi dịch dễ gây nhầm giữa **Hình chữ nhật = External Entity** và **Mũi tên = Data Flow**!)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV chọn thử xanh A / đỏ D — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - Trong DFD: **Hình chữ nhật** là *Tác nhân bên ngoài (External Entity)* biểu diễn người dùng/hệ thống ngoài tương tác với hệ thống; **Mũi tên** là *Luồng dữ liệu (Data Flow)* mang dữ liệu đi/đến; **Hình tròn** là *Tiến trình (Process)*. Trong bộ đề IT3180 (cùng câu ở 20211 Q18), **Hình chữ nhật** là đáp án quy ước cho tương tác tác nhân người dùng.

---

### Câu 3 (`q-ktpm-exam20221m-003`)
**Chủ đề:** Chương 5 — Git

Git Pull là sự kết hợp của:

- **A.** fetch và merge
- **B.** branch và checkout
- **C.** commit và merge
- **D.** add và commit

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV chọn thử A — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - `git pull` = `git fetch` (tải commit mới từ remote về máy cục bộ) + `git merge` (trộn vào nhánh hiện tại).

---

### Câu 4 (`q-ktpm-exam20221m-004`)
**Chủ đề:** Chương 1 — Phân loại phần mềm

Trong các liệt kê sau, liệt kê nào chỉ chứa các ứng dụng hệ thống?

- **A.** Windows, Office, Unikey
- **B.** MySQL, Access, Python
- **C.** Tất cả các lựa chọn trên đều đúng
- **D.** Windows, Partition Magic, Antivirus, File Management

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV chọn thử D — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - **Windows, Partition Magic, Antivirus, File Management** đều là hệ điều hành và tiện ích hệ thống. **Office/Unikey** là ứng dụng người dùng; **MySQL/Access/Python** là hệ quản trị CSDL và công cụ lập trình.

---

### Câu 5 (`q-ktpm-exam20221m-005`)
**Chủ đề:** Chương 8 — Rà soát mã nguồn (Code Review)

Lựa chọn nào là quá trình mà mã nguồn (và cả thiết kế) được xem xét lại bởi một người (hoặc một nhóm người) khác thay vì chính tác giả?

- **A.** Kiểm thử đơn vị
- **B.** Tái cấu trúc mã nguồn
- **C.** Gỡ lỗi mã nguồn
- **D.** Rà soát mã nguồn

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV khoanh đỏ D — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - **Rà soát mã nguồn (*Code Review / Peer Review / Inspection*)** là kiểm tra tĩnh mã nguồn và thiết kế bởi đồng nghiệp khác với tác giả để phát hiện lỗi logic, bảo mật và vi phạm quy chuẩn.

---

### Câu 6 (`q-ktpm-exam20221m-006`)
**Chủ đề:** Chương 7 — Kiến trúc phần mềm

Hình ảnh sau đây tương ứng với kiểu kiến trúc hệ thống nào?

![](../diagrams/svg-ktpm-exam20221mock-q6.svg)

- **A.** Kiến trúc lấy dữ liệu làm trung tâm
- **B.** Kiến trúc luồng dữ liệu (đường ống và bộ lọc)
- **C.** Kiến trúc gọi và trả về
- **D.** Kiến trúc phân lớp

- **Đáp án:** **B**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV chọn thử B — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - Các hộp `Filter` biến đổi dữ liệu đầu vào và nối tiếp/song song qua các mũi tên dòng dữ liệu (`Pipe`) ⇒ đặc trưng điển hình của **Kiến trúc đường ống và bộ lọc (*Pipe-and-Filter / Data-flow Architecture*)**.

---

### Câu 7 (`q-ktpm-exam20221m-007`)
**Chủ đề:** Chương 3 — Scrum Master

Phát biểu nào sau đây đúng về Scrum Master trong mô hình Agile Scrum khi phát triển phần mềm

- **A.** Là người quản lý dự án (PM)
- **B.** Là QA Leader
- **C.** Là một thành viên của đội dự án, có am hiểu về quy trình Agile Scrum, đóng vai trò điều phối, tương tác với các thành viên khác để hoàn thành kế hoạch
- **D.** Là đại diện từ phía khách hàng

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV chọn thử Lần 1 C, Lần 2 A — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - **Scrum Master** không phải PM truyền thống (**A**), không phải QA Leader (**B**), và không phải đại diện khách hàng (**D** — đó là *Product Owner*), mà là người **phục vụ/điều phối quy trình Scrum (*servant leader*)**, tháo gỡ trở ngại giúp đội tự tổ chức hoàn thành Sprint (**C**).

---

### Câu 8 (`q-ktpm-exam20221m-008`)
**Chủ đề:** Chương 2 — Lựa chọn mô hình phát triển

Mô hình phần mềm nào sau đây nên được lựa chọn nếu đội phát triển có ít kinh nghiệm về dự án tương tự?

- **A.** Spiral
- **B.** Prototype
- **C.** RAD
- **D.** Waterfall

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Trùng Câu 10 đề 20221 CK: đội ít kinh nghiệm đối mặt với rủi ro cao ⇒ **Spiral Model** phù hợp nhất vì chú trọng phân tích & quản lý rủi ro qua từng vòng lặp.

---

### Câu 9 (`q-ktpm-exam20221m-009`)
**Chủ đề:** Chương 6 — Kế thừa Actor & Use Case (UML 2)

Hãy lựa chọn phát biểu đúng cho biểu đồ sau đây.

![](../diagrams/svg-ktpm-exam20221mock-q9.svg)

- **A.** A và B cùng thực hiện Y cùng nhau
- **B.** A và B có thể thực hiện Y nhưng chỉ có A thực hiện được Z
- **C.** A và B có thể thực hiện Z một cách riêng biệt
- **D.** A và B thực hiện Z đồng thời

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV Lần 1 xanh A / đỏ C, Lần 2 xanh C — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - `B` kế thừa `A` (`B ──▷ A`) nên `B` thực hiện được mọi Use Case mà `A` giao tiếp (`Y` và các chuyên biệt hóa của `Y`).
  - `Z` kế thừa `Y` (`Z ──▷ Y`) nên `Z` là trường hợp đặc biệt của `Y` và kế thừa liên kết với `A` (và gián tiếp cả `B`).
  - Do đó cả **`A` và `B` đều có thể thực hiện `Z` (hoặc `Y`) một cách riêng biệt** (**C đúng**).
  - **A, D sai** vì liên kết không yêu cầu hai tác nhân phải tham gia *đồng thời/cùng nhau*. **B sai** vì `B` cũng thực hiện được `Z`.

---

### Câu 10 (`q-ktpm-exam20221m-010`)
**Chủ đề:** Chương 4 — Rủi ro phần mềm

Rủi ro của quá trình phát triển phần mềm đến từ việc .......

- **A.** Một chức năng nào đó của phần mềm không chạy đúng như trong đặc tả yêu cầu của khách hàng hoặc một tác vụ nào đó vượt quá thời gian dự đoán ban đầu
- **B.** Giao diện của phần mềm gây khó hiểu cho người dùng
- **C.** Phần mềm đáp ứng chậm với một yêu cầu (request) của người dùng
- **D.** Một yếu tố đến từ việc thay đổi hoặc cập nhật của các công cụ hoặc thư viện được sử dụng trong quá trình phát triển phần mềm

- **Đáp án:** **D** *(lưu ý nhẹ: **A** mô tả sự cố/lỗi đã xảy ra — issue/defect — hơn là rủi ro, còn **D** nêu rõ *yếu tố bất định bên ngoài* trong quá trình phát triển có thể gây rủi ro. Xem phân tích!)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV khoanh đỏ A — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - **B** và **C** là **khiếm khuyết về chất lượng sản phẩm** (usability, performance — NFR).
  - **D** là **rủi ro công nghệ/công cụ điển hình** (cập nhật/thay đổi thư viện hoặc công cụ làm gián đoạn quá trình phát triển).
  - **A** cũng có thể bị chọn ở một số bài giảng nếu dịch thoáng "khả năng chức năng chạy sai hoặc trễ hạn", tuy nhiên theo văn phong gốc (`A risk is an uncertain event/factor...`), **D** khớp nhất với định nghĩa rủi ro trong quá trình phát triển.

---

### Câu 11 (`q-ktpm-exam20221m-011`)
**Chủ đề:** Chương 1 — Đặc trưng sản phẩm phần mềm

Lựa chọn nào sau đây **không** phải là đặc trưng của sản phẩm phần mềm?

- **A.** Phần mềm có chi phí phát triển rất cao
- **B.** Phần mềm không bị thoái hoá như phần cứng và các thiết bị vật lý khác
- **C.** Phần mềm là hàng hoá vô hình, được phát triển theo nhóm
- **D.** Phần mềm thường xuyên phải đối mặt với sự thay đổi

- **Đáp án:** **A** *(theo giáo trình IT3180 — lưu ý thực tế phần mềm vẫn tốn chi phí phát triển ban đầu lớn, nhưng câu **A** được coi là đáp án không phải đặc trưng phân biệt cốt lõi như B/C/D!)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV chọn thử A — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - **B** (*does not wear out* — không hao mòn vật lý, dù có thể xuống cấp do bảo trì), **C** (*intangible & team-developed*), và **D** (*continually evolving*) là 3 đặc trưng kinh điển trong slide Chương 1. **A** là đáp án cần loại.

---

### Câu 12 (`q-ktpm-exam20221m-012`)
**Chủ đề:** Chương 2 — Mô hình phát triển phần mềm

Hai mô hình phần mềm cho phép các yêu cầu phần mềm chưa cần xác định rõ ràng ở các giai đoạn sớm của dự án?

- **A.** Waterfall & RAD
- **B.** Waterfall & Spiral
- **C.** Incremental & Prototype
- **D.** Spiral & Prototype

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV khoanh đỏ D — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - Trùng Câu 30 đề 20221 CK: **Spiral & Prototype** cho phép yêu cầu chưa hoàn chỉnh ở giai đoạn đầu và làm rõ dần qua vòng lặp rủi ro/nguyên mẫu.

---

### Câu 13 (`q-ktpm-exam20221m-013`) — *Đúng/Sai*
**Chủ đề:** Chương 9 — Kiểm thử hộp trắng (Statement Coverage)

Kỹ thuật kiểm thử dựa trên bao phủ các câu lệnh mã nguồn cho phép kiểm chứng được tất cả mọi câu lệnh trong chương trình hay không?

- **A.** Đúng
- **B.** Sai

- **Đáp án:** **B (Sai)**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV chọn thử Sai — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - **Statement Coverage** chỉ đảm bảo mỗi câu lệnh **được thực thi ít nhất 1 lần**, **không** đảm bảo kiểm chứng đúng mọi nhánh điều kiện, mọi tổ hợp logic (như nhánh `else` rỗng ngầm định), lỗi thiếu yêu cầu hay lỗi biên/dữ liệu. Do đó **không** kiểm chứng hết được tính đúng đắn của mọi câu lệnh.

---

### Câu 14 (`q-ktpm-exam20221m-014`)
**Chủ đề:** Chương 3 — Sản phẩm bàn giao Sprint (Increment)

Sản phẩm nào được bàn giao vào cuối mỗi sprint trong mô hình Agile?

- **A.** Một thành phần gia tăng của phần mềm đang phát triển
- **B.** Một tài liệu chứa các trường hợp kiểm thử của sprint hiện tại
- **C.** Một tài liệu kiến trúc giải pháp
- **D.** Các wireframes thiết kế giao diện người dùng

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV khoanh đỏ A — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - Kết thúc mỗi Sprint, đội Scrum bàn giao một **Increment (thành phần gia tăng)** của phần mềm đạt tiêu chuẩn *Definition of Done* (chạy được, đã kiểm thử và có thể phát hành).

---

### Câu 15 (`q-ktpm-exam20221m-015`)
**Chủ đề:** Chương 4 — Đường găng (Critical Path Method)

Yếu tố nào là cần thiết cho việc xây dựng được đường trọng yếu (critical path) trong quản lý dự án?

- **A.** Ngày kết thúc dự án và ước lượng thời gian hoàn thành công việc
- **B.** Chỉ cần ước lượng về thời gian hoàn thành các công việc
- **C.** Đồ thị mạng và ma trận trách nhiệm của các thành viên
- **D.** Ước lượng thời gian hoàn thành các công việc và đồ thị mạng (Network diagram)

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV khoanh đỏ D — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - Đường trọng yếu (*Critical Path*) là **đường dài nhất** qua **đồ thị mạng phụ thuộc công việc (*Network Diagram*)** dựa trên **ước lượng thời lượng** của từng công việc. Không cần ma trận trách nhiệm (RACI) hay ngày kết thúc cho trước.

---

### Câu 16 (`q-ktpm-exam20221m-016`)
**Chủ đề:** Chương 8 — Phong cách lập trình tốt

Lựa chọn nào sau đây **không** phải là một quy tắc cơ bản của phong cách lập trình tốt?

- **A.** Chú thích cho từng dòng lệnh trong mã nguồn
- **B.** Mỗi function/method phải có một nhiệm vụ rõ ràng
- **C.** Tuân thủ quy tắc đặt tên nhất quán, gợi nhớ, có tính miêu tả
- **D.** Cấu trúc chương trình rõ ràng, dễ hiểu, khúc triết

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV chọn thử A — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - Trùng Câu 20 đề 20221 CK: chú thích từng dòng lệnh làm rối mã nguồn và giảm khả năng bảo trì.

---

### Câu 17 (`q-ktpm-exam20221m-017`)
**Chủ đề:** Chương 5 — Git

Tuỳ lệnh cho phép khi chuyển đến một nhánh, nếu nhánh đó không tồn tại thì tạo nhánh mới tương ứng?

- **A.** `-b`
- **B.** `-new`
- **C.** `-n`
- **D.** `-new-branch`

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV tích đỏ A — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - Lệnh `git checkout -b <ten-nhanh>` tạo mới nhánh (nếu chưa có) và chuyển ngay sang nhánh đó.

---

### Câu 18 (`q-ktpm-exam20221m-018`)
**Chủ đề:** Chương 9 — Verification vs Validation

Một hoạt động cho phép kiểm tra xem liệu chúng ta đã phát triển một sản phẩm đúng hay không.

- **A.** Validation - Kiểm chứng
- **B.** Đảm bảo chất lượng
- **C.** Quản lý chất lượng
- **D.** Verification - Xác minh

- **Đáp án:** **A** *(lưu ý dịch thuật: tiếng Anh phân biệt *"building **the right product**"* = **Validation**, và *"building the product **right**"* = **Verification**; cụm tiếng Việt **"một sản phẩm đúng"** dịch sát **"the right product" → Validation**!)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV chọn thử A — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - **Validation (*Kiểm chứng*):** kiểm tra xem có đang làm đúng thứ khách hàng cần hay không (*Are we building the right product?*).
  - **Verification (*Xác minh*):** kiểm tra xem quy trình/cách làm có tuân thủ đặc tả hay không (*Are we building the product right?* — tiếng Việt hay diễn đạt là *"đúng cách"* hoặc *"đúng đặc tả"*).

---

### Câu 19 (`q-ktpm-exam20221m-019`)
**Chủ đề:** Chương 4 — Ràng buộc dự án

Lựa chọn đáp án **không** phải là ràng buộc của một dự án.

- **A.** Đội nhóm phát triển
- **B.** Phạm vi dự án
- **C.** Ngân sách dự án
- **D.** Tài nguyên dự án

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV chọn thử A — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - Trùng Câu 19 đề 20211: **Phạm vi**, **Ngân sách**, **Tài nguyên** là các ràng buộc dự án; **Đội nhóm phát triển** không phải đáp án ràng buộc trong câu hỏi này.

---

### Câu 20 (`q-ktpm-exam20221m-020`)
**Chủ đề:** Chương 4 — CPM (EST/EFT/LST/LFT)

Thời gian muộn nhất có thể mà một hoạt động có thể hoàn thành mà không làm chậm dự án được gọi là:

- **A.** EFT
- **B.** LST
- **C.** EST
- **D.** LFT

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV chọn thử D — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - **LFT (*Latest Finish Time*):** thời điểm kết thúc muộn nhất mà không làm chậm tiến độ chung của dự án.
  - **EST/EFT:** bắt đầu/kết thúc sớm nhất; **LST:** bắt đầu muộn nhất.

---

### Câu 21 (`q-ktpm-exam20221m-021`)
**Chủ đề:** Chương 6/8 — Phân tích yêu cầu

Mục tiêu của bước phân tích yêu cầu trong quy trình xây dựng phần mềm là:

- **A.** Kiểm tra độ chính xác của chương trình so với yêu cầu
- **B.** Chuyển các yêu cầu của hệ thống thành mã nguồn chương trình
- **C.** Xác định xem hệ thống hiện tại đã làm được những gì, làm như thế nào, còn tồn tại các vấn đề gì
- **D.** Trực quan hóa các module chương trình

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV chọn thử D — **sai**, chưa kiểm chứng)
- **Giải thích chi tiết:**
  - Trùng Câu 3 đề 20221 CK: **C** là mục tiêu phân tích yêu cầu hiện trạng; **D** (*trực quan hóa các module*) là nhiệm vụ của bước thiết kế.

---

### Câu 22 (`q-ktpm-exam20221m-022`)
**Chủ đề:** Chương 9 — Kiểm thử chấp nhận

Kiểm thử chấp nhận được thực hiện ở phía khách hàng, tại môi trường làm việc của khách hàng được gọi là

- **A.** Kiểm thử beta
- **B.** Kiểm thử hộp xám
- **C.** Kiểm thử hồi quy
- **D.** Kiểm thử hộp trắng

- **Đáp án:** **A**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; câu này chưa trả lời trên ảnh)
- **Giải thích chi tiết:**
  - Trùng Câu 6 đề 20211: **Kiểm thử Beta** thực hiện tại môi trường làm việc thực của khách hàng.

---

### Câu 23 (`q-ktpm-exam20221m-023`)
**Chủ đề:** Chương 7 — Kết quả giai đoạn thiết kế

Các kết quả trong giai đoạn thiết kế biểu diễn một bức tranh hoàn chỉnh của phần mềm, bao gồm:

- **A.** Giao diện
- **B.** Kiến trúc
- **C.** Tất cả các đáp án
- **D.** Dữ liệu

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; câu chưa trả lời trên ảnh)
- **Giải thích chi tiết:**
  - Theo Pressman, sản phẩm của thiết kế phần mềm bao gồm thiết kế **kiến trúc (*Architecture*)**, thiết kế **dữ liệu (*Data*)**, thiết kế **giao diện (*Interface*)** và thiết kế **thành phần (*Component*)**.

---

### Câu 24 (`q-ktpm-exam20221m-024`)
**Chủ đề:** Chương 7 — Đánh giá giao diện người dùng (UI Evaluation)

Đâu là mô tả đúng về qui trình đánh giá giao diện người dùng?

- **A.** Tuần tự và lặp kiểu tăng trưởng
- **B.** Đánh giá bởi các kỹ thuật khác nhau tùy theo giai đoạn xây dựng giao diện người dùng
- **C.** Đánh giá tuần tự
- **D.** Giao diện người dùng được đánh giá lặp qua nhiều vòng

- **Đáp án:** **D** *(lưu ý nhẹ: **B** cũng có phần hợp lý theo thực tế — tùy giai đoạn mà dùng heuristic review, usability test... — nhưng trong slide IT3180 nhấn mạnh đặc trưng **vòng lặp đánh giá liên tục** của thiết kế/đánh giá UI → **D**!)*
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV chọn thử D — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - Quy trình thiết kế và đánh giá UI không làm một lần tuần tự mà được **lặp lại qua nhiều vòng** (phân tích → tạo mẫu → đánh giá → tinh chỉnh mẫu) cho tới khi đạt trải nghiệm người dùng mong muốn.

---

### Câu 25 (`q-ktpm-exam20221m-025`)
**Chủ đề:** Chương 2/3 — Agile

Mô hình Agile dựa trên các mô hình nào sau đây?

- **A.** Tăng dần - Incremental
- **B.** Tuyến tính - Linear
- **C.** Incremental & Iterative
- **D.** Lặp - Iterative

- **Đáp án:** **C**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức; SV chọn thử C — chưa kiểm chứng)
- **Giải thích chi tiết:**
  - Trùng Câu 8 đề 20221 CK: Agile kết hợp **Incremental & Iterative**.

---

### Câu 26 (`q-ktpm-exam20221m-026`)
**Chủ đề:** Chương 6 — Phân tích yêu cầu phần mềm

Đâu là bước đầu tiên trong quá trình phân tích yêu cầu phần mềm?

- **A.** Thu thập các yêu cầu
- **B.** Tất cả các lựa chọn trên đều đúng
- **C.** Liệt kê các yêu cầu
- **D.** Xác định các bên liên quan trong hệ thống

- **Đáp án:** **D**
- **Nguồn đáp án:** Lời giải AI (đề gốc không công bố đáp án chính thức)
- **Giải thích chi tiết:**
  - Muốn thu thập (**A**) và liệt kê (**C**) yêu cầu chính xác, việc **đầu tiên** phải làm là **xác định các bên liên quan (*Stakeholders*)** — để biết cần hỏi ai, phỏng vấn ai và ai chịu tác động bởi hệ thống.
