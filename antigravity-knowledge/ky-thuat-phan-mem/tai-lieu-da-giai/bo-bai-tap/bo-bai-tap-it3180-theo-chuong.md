# Bộ bài tập thực hành IT3180 theo chương — Case study Chung cư BlueMoon

- **Nguồn gốc:** `08. Bo Bai Tap.pdf` (111 trang, 06/2023) — Bộ môn Công nghệ phần mềm, ĐHBK Hà Nội (HUST)
- **Phạm vi bao phủ:** **8 chương** (Chương 2 → Chương 9, tr. 9–110) và **15 trang sơ đồ/bài tập mẫu** trong `../../assets/`
- **Case study xuyên suốt:** **Phần mềm Quản lý nhân khẩu, hộ khẩu, thu phí và đóng góp tại chung cư BlueMoon** (ngân sách tham khảo 100.000.000 VNĐ; 3 module chính: *Quản lý thu phí*, *Quản lý người dùng*, *Quản lý hộ gia đình*; cài đặt mẫu bằng Java / JavaFX + MySQL theo kiến trúc MVC).

> **Liên hệ đề thi & LMS:** Các bài kiểm tra nhanh `Pr01`–`Pr12` trong [ch-final-tong-hop.md](../quiz-theo-tuan/ch-final-tong-hop.md) bám trực tiếp vào nội dung 8 chương của bộ bài tập này.

---

## Mục lục nhanh

| Chương | Trang nguồn | Trọng tâm thực hành | Trang sơ đồ mẫu |
| --- | --- | --- | --- |
| [Chương 2](#chương-2-vòng-đời-phần-mềm-tr-914) | tr. 9–14 | Khởi tạo thông tin dự án, SRS ban đầu, đề xuất quy trình SDLC | — |
| [Chương 3](#chương-3-phương-pháp-agile--scrum-tr-1519) | tr. 15–19 | Product Backlog, Sprint Backlog, bảng Scrum trên GitHub Projects | — |
| [Chương 4](#chương-4-quản-lý-dự-án-phần-mềm-tr-2027) | tr. 20–27 | Project Charter, WBS, Gantt Chart, đánh giá rủi ro | `p023`, `p024` |
| [Chương 5](#chương-5-quản-lý-cấu-hình-phần-mềm--git-tr-2838) | tr. 28–38 | Tổ chức thư mục, SCI, tạo kho GitHub & luồng làm việc Git | `p030`, `p031` |
| [Chương 6](#chương-6-kỹ-nghệ-yêu-cầu-phần-mềm--uml-tr-3948) | tr. 39–48 | Tác nhân, phân rã chức năng, Use Case, đặc tả *Tạo khoản thu*, Activity | `p044`, `p048` |
| [Chương 7](#chương-7-thiết-kế-phần-mềm-tr-4979) | tr. 49–79 | Lớp phân tích (BCE), Sequence, MVC, ERD/bảng dữ liệu, thiết kế UI | `p051`, `p052`, `p054`, `p058`, `p061` |
| [Chương 8](#chương-8-xây-dựng-phần-mềm-coding-style--refactoring-tr-8089) | tr. 80–89 | Lớp chi tiết, mã nguồn sạch, code smells, Refactoring, Javadoc | — |
| [Chương 9](#chương-9-đảm-bảo-chất-lượng-phần-mềm--kiểm-thử-tr-90110) | tr. 90–110 | Kiểm thử hộp trắng (CFG) & hộp đen (EP, Decision Table) | `p095`, `p097`, `p102`, `p104` |

---

## Chương 2: Vòng đời phần mềm (tr. 9–14)

### Danh sách bài tập
- **Bài 2.1 — Tổng hợp và phân tích dữ liệu của dự án:** Lập bảng thông tin chung (*tên dự án, nhà tài trợ, đơn vị thực hiện, phạm vi, bối cảnh, các bên liên quan*) — tiền thân của *Tuyên ngôn dự án (Project Charter)*.
- **Bài 2.2 — Chuẩn bị các tài liệu phân tích kỹ thuật:** Khởi tạo khung tài liệu **SRS** gồm yêu cầu chức năng (biểu đồ Use Case, đặc tả chi tiết, Sequence minh họa), yêu cầu phi chức năng (phân quyền, bảo mật, hoạt động 24/7) và yêu cầu dữ liệu/CSDL.
- **Bài 2.3 — Đề xuất quy trình, kế hoạch phát triển phù hợp:** Dựa trên đặc điểm dự án (mới hay nâng cấp, quy mô, độ rõ yêu cầu, thời hạn, nhân lực) để chọn mô hình SDLC thích hợp (Waterfall / Incremental / Prototyping / Agile Scrum).
- **Bài 2.4 — Các tài liệu liên quan trong quá trình vận hành:** Cập nhật, đồng bộ tài liệu theo tiến độ phát triển phần mềm.

### Tóm tắt bài giải / Hướng dẫn cần nhớ
1. **Phân biệt vai trò tài liệu:** *Project Charter* (trả lời *tại sao làm & quyền hạn*) ≠ *SRS* (trả lời *hệ thống phải làm **Cái gì?*** — tuyệt đối **không** ghi thuật toán cài đặt cụ thể trong SRS).
2. **Tiêu chí chọn mô hình cho BlueMoon:** Dự án quản lý thu phí quy mô vừa, yêu cầu có thể thay đổi theo thực tế ban quản trị chung cư và chia được thành các module độc lập (*Hộ khẩu – Thu phí – Người dùng*) → rất phù hợp với **Incremental / Agile Scrum** (mỗi Sprint giao một phần chức năng chạy được để kế toán dùng thử và góp ý).
3. **Điểm hay thi (Pr01):** Phần mềm = *chương trình + dữ liệu + tài liệu*; kiến trúc tổng thể kiểm tra tính khả thi nằm ở tài liệu *Thiết kế kiến trúc phần mềm*.

---

## Chương 3: Phương pháp Agile & Scrum (tr. 15–19)

### Danh sách bài tập
- **Bài 3.1 — Lập Product Backlog:** Viết các **User Story** theo mẫu *"Là một [vai trò], tôi muốn [chức năng] để [giá trị]"*, sắp xếp thứ tự ưu tiên theo giá trị nghiệp vụ và ước lượng công sức (ngày công / story point). Ví dụ trong BlueMoon:
  1. *(Ưu tiên 1 — 15 ngày công)* Là người quản lý thu phí, tôi muốn **tạo một khoản thu**.
  2. *(Ưu tiên 2 — 20 ngày công)* Là người quản lý thu phí, tôi muốn **ghi nhận các khoản thu**.
  3. *(Ưu tiên 3 — 25 ngày công)* Là người quản lý thu phí, tôi muốn **thống kê các khoản đóng góp của từng hộ gia đình**.
- **Bài 3.2 — Lập Sprint Backlog:** Gồm 2 phần trong buổi Sprint Planning: **(1) Việc cần làm** (*PO + Dev + Scrum Master* chốt Sprint Goal & chọn các item từ đỉnh Product Backlog) và **(2) Làm như thế nào** (*Dev + Scrum Master*, PO sẵn sàng giải đáp — phân rã thành các task nhỏ 1–2 ngày/người).
- **Bài 3.3 — Thiết lập bảng quản lý công việc trên GitHub Projects:** Tạo repo, cấu hình các cột Kanban/Scrum (*Product Backlog / To Do / In Progress / Review / Done*) và ánh xạ Issues theo Milestone/Sprint.

### Tóm tắt bài giải / Hướng dẫn cần nhớ
1. **Product Backlog vs. Sprint Backlog:** Product Backlog do **Product Owner** sở hữu và sắp ưu tiên theo **giá trị (value)**; Sprint Backlog do **Nhóm phát triển (Developers)** lập và chịu trách nhiệm.
2. **Kích thước task hợp lý:** Mỗi đầu việc trong Sprint Backlog nên đủ nhỏ để 1 thành viên hoàn thành trong **1–2 ngày** (tối ưu là trong 1 ngày) nhằm dễ theo dõi ở Daily Scrum (tối đa 15 phút).
3. **Kết thúc Sprint:** Dừng đúng khi **hết time-box**, bàn giao **Increment** khả dụng và có giá trị (Pr02).

---

## Chương 4: Quản lý dự án phần mềm (tr. 20–27)

### Danh sách bài tập & Sản phẩm mẫu
- **Bài 4.1 — Khởi tạo dự án (Project Charter — Chung cư BlueMoon):**
  - *Thông tin chung:* Tên dự án *"Xây dựng phần mềm quản lý và thu phí ở chung cư BlueMoon"*; Nhà tài trợ: Công ty ABC; phạm vi nội bộ.
  - *Các bên liên quan mẫu:* Đại diện khách hàng (*Trưởng ban quản trị*), người dùng cuối (*Kế toán*), kinh doanh (*Công ty ABC*).
  - *Tuyên bố phạm vi:* Mục tiêu định lượng (**100%** các loại phí cần thu, **100%** thông tin hộ gia đình & biến động nhân khẩu); **3 module chính** (*Thu phí, Người dùng, Hộ gia đình*); ngân sách **100.000.000 VNĐ**; bàn giao rõ *cho khách hàng* (bộ cài Windows, bản quyền, HDSD, HD cài đặt) vs. *cho chủ đầu tư* (mã nguồn, SRS, thiết kế, kiểm thử, API docs). *Ngoài phạm vi:* nhập liệu hộ khẩu/nhân khẩu ban đầu.
- **Bài 4.2 — Lập kế hoạch dự án (WBS & Gantt Chart):** Phân rã phạm vi theo sản phẩm / Waterfall / Scrum đến mức **gói công việc (Work Package)** và lập tiến độ bằng biểu đồ Gantt.
- **Bài 4.3 — Lập kế hoạch quản lý rủi ro:** Lập bảng nhận diện rủi ro gồm *STT, mô tả, xác suất ($P$), tác động ($I$), mức độ rủi ro ($\text{RE} = P \times I$), biện pháp phòng ngừa & khắc phục*.

### Trang sơ đồ mẫu trích xuất từ tài liệu gốc
- Trang 23 — Mẫu sơ đồ WBS / Kế hoạch công việc:
  ![Trang 23 - WBS và kế hoạch dự án](../../assets/img-ktpm-bbt-ch04-p023.png)
- Trang 24 — Mẫu biểu đồ Gantt / Bảng phân tích rủi ro:
  ![Trang 24 - Biểu đồ Gantt và quản lý rủi ro](../../assets/img-ktpm-bbt-ch04-p024.png)

### Tóm tắt bài giải / Hướng dẫn cần nhớ
1. **Project Charter KHÔNG chứa WBS chi tiết**; **Project Scope Statement KHÔNG chứa chiến lược truyền thông** (câu hỏi hay gặp ở `Pr03`).
2. **Phạm vi sản phẩm vs. Phạm vi dự án:** *Sản phẩm* = tạo ra cái gì (3 module phần mềm); *Dự án* = làm những công việc gì (phân tích, thiết kế, code, test, triển khai — loại trừ nhập liệu đầu vào).
3. **WBS hướng quy trình (Process-oriented):** Cấp 1 chia theo quy trình/pha (Khảo sát, Thiết kế, Cài đặt, Kiểm thử…), xuống cấp sâu sẽ hội tụ về các gói công việc giống WBS hướng sản phẩm.
4. **Rủi ro điển hình cần thuộc (Pr03):** *Thiếu tương tác đa chiều* → họp gỡ rối, dựng tình huống giả định, mở kênh Zalo/điện thoại. *Ước tính quá lạc quan* → dự phòng buffer, ước lượng lịch sử/nhiều chuyên gia (KHÔNG lẫn với điều khoản nghiệm thu!).

---

## Chương 5: Quản lý cấu hình phần mềm & Git (tr. 28–38)

### Danh sách bài tập & Sản phẩm mẫu
- **Bài 5.1 — Xây dựng cấu trúc thư mục dự án:** Quy ước đặt tên (ngắn gọn, không dấu cách/ký tự đặc biệt, đánh số `01`, `02`, dùng ngày `YYYYMMDD`, hậu tố trạng thái `draft`/`final`/`approved`/`archived`), tổ chức cây thư mục theo pha PMBOK/SDLC.
- **Bài 5.2 — Tạo lập kho lưu trữ dự án & Bảng SCI:** Xác định các mục cấu hình phần mềm (SCI: SRS, thiết kế, mã nguồn, test case…), lập bảng kiểm kê cấu hình và tạo repository trên GitHub.
- **Bài 5.3 — Thao tác cộng tác với Git & GitHub:** Chu trình `clone` → tạo nhánh (`git branch`) → sửa & `git status` → `git add` (staging) → `git commit` → `git push` → Pull Request & xử lý xung đột (merge conflict).

### Trang sơ đồ mẫu trích xuất từ tài liệu gốc
- Trang 30 — Mẫu cấu trúc thư mục & quy ước lưu trữ:
  ![Trang 30 - Cấu trúc thư mục dự án](../../assets/img-ktpm-bbt-ch05-p030.png)
- Trang 31 — Mẫu bảng quản lý mục cấu hình (SCI):
  ![Trang 31 - Bảng quản lý mục cấu hình](../../assets/img-ktpm-bbt-ch05-p031.png)

### Tóm tắt bài giải / Hướng dẫn cần nhớ
1. **Lệnh Git cốt lõi (Pr04 & Ch.5):** `git config user.email`, `git --version`, `git clone`, `git status`, `git branch dev` *(chỉ tạo nhánh **cục bộ**, không đẩy lên remote)*, tệp **`.gitignore`** *(bỏ qua file không muốn theo dõi/đồng bộ)*.
2. **Xung đột (Merge Conflict):** Xảy ra khi ≥ 2 người sửa cùng một tệp (thường cùng dòng); Git **không** luôn tự giải quyết được mà cần lập trình viên review và gộp thủ công.
3. **Semantic Versioning:** Sửa bug nhỏ không đổi tương thích → tăng **PATCH** (`2.0.0 → 2.0.1`). Baseline đã duyệt vẫn sửa được nhưng phải qua **Change Control**.

---

## Chương 6: Kỹ nghệ yêu cầu phần mềm & UML (tr. 39–48)

### Danh sách bài tập & Sản phẩm mẫu
- **Bài 6.1 — Đặc tả chung & Xác định tác nhân (BlueMoon):**
  - *Dữ liệu cốt lõi:* Sổ hộ khẩu (số hộ khẩu, chủ hộ, địa chỉ), nhân khẩu (họ tên, bí danh, ngày sinh, quê quán, dân tộc, nghề nghiệp, CMND/CCCD, lưu trú), biến đổi nhân khẩu (thêm mới, thay đổi, thường trú, tạm trú).
  - *Nghiệp vụ thu phí:* Phí vệ sinh **bắt buộc** (`6.000 VNĐ / người / tháng`, thu 1 lần/năm); khoản **đóng góp tự nguyện** theo đợt vận động (27/07, tết thiếu nhi, người nghèo…).
  - **2 Tác nhân chính (Actors):** **Tổ trưởng / Tổ phó** (quản lý hộ khẩu/nhân khẩu & phân quyền tài khoản) và **Kế toán** (quản lý khoản thu, đợt thu, thống kê & truy vấn).
- **Bài 6.2 — Biểu đồ hoạt động (Activity Diagram) & Phân rã chức năng:** Mô hình hóa quy trình *quản lý nhân/hộ khẩu* (Hình 6-1, 6-2) và *quản lý thu phí, đóng góp* (Hình 6-3, 6-4).
- **Bài 6.3 — Biểu đồ Use Case tổng quan & phân rã (nghiệp vụ thu phí):** Đăng nhập, quản lý khoản thu (Tạo/Sửa/Xóa), quản lý đợt thu phí (ghi nhận hộ đã nộp, thống kê, truy vấn).
- **Bài 6.4 — Đặc tả chi tiết Use Case *"Tạo khoản thu mới"*:** Gồm các mục chuẩn: *ID/Tên UC, Actor, Mô tả tóm tắt, Tiền điều kiện, Hậu điều kiện, Luồng sự kiện chính (Basic Flow — duy nhất 1 luồng!), Luồng thay thế (Alternative Flows), Luồng ngoại lệ (Exception Flows)*.
- **Bài 6.5 — Biểu đồ hoạt động chi tiết UC *"Tạo khoản thu"*:** Trực quan hóa luồng hành động giữa Kế toán và Hệ thống bằng Swimlanes, Decision/Merge nodes.

### Trang sơ đồ mẫu trích xuất từ tài liệu gốc
- Trang 44 — Biểu đồ Use Case tổng quan & phân rã nghiệp vụ thu phí:
  ![Trang 44 - Biểu đồ Use Case quản lý thu phí](../../assets/img-ktpm-bbt-ch06-p044.png)
- Trang 48 — Biểu đồ hoạt động chi tiết UC *Tạo khoản thu*:
  ![Trang 48 - Biểu đồ hoạt động Tạo khoản thu](../../assets/img-ktpm-bbt-ch06-p048.png)

### Tóm tắt bài giải / Hướng dẫn cần nhớ
1. **Quy tắc đặt tên chuẩn UML:** **Use Case** = **động từ/cụm động từ** (*Tạo khoản thu, Ghi nhận nộp tiền*); **Actor** = **danh từ** (*Kế toán, Tổ trưởng*).
2. **Quan hệ trong Use Case UML 2.0:**
   - Giữa Actor–Use Case: đường liền (*association*), có thể ghi cardinality ở đầu actor.
   - Giữa Use Case–Use Case: `«include»` *(bắt buộc)*, `«extend»` *(tùy chọn)*, *Generalization* *(kế thừa)* — **KHÔNG** dùng *association* giữa 2 use case!
3. **Activity Diagram UML 2.0:** Được phép có **nhiều** Initial Node và **nhiều** Final Node; *Fork* (song song) ≠ *Decision* (rẽ nhánh điều kiện); *Join* (đợi tất cả cạnh đến) ≠ *Merge* (gộp nhánh thay thế).

---

## Chương 7: Thiết kế phần mềm (tr. 49–79)

### Danh sách bài tập & Sản phẩm mẫu
- **Bài 7.1 — Mô hình lớp phân tích cho UC *"Thêm khoản thu"*:** Tách theo mẫu **BCE (Boundary – Control – Entity)**:
  - *Boundary:* `Form danh sách khoản thu`, `Form thêm khoản thu`.
  - *Entity:* `Khoản thu`.
  - *Control:* `Control quản lý khoản thu`.
  - Phân phối trách nhiệm hành vi bằng **Sequence Diagram** (hoặc Communication Diagram).
- **Bài 7.2 — Mô hình lớp phân tích cho UC *"Quản lý thu phí"*:** Mở rộng các lớp phân tích cho nghiệp vụ ghi nhận hộ nộp tiền, thống kê.
- **Bài 7.3 — Thiết kế kiến trúc phần mềm:** Áp dụng kiến trúc **MVC (Model – View – Controller)** kết hợp 3 lớp dữ liệu–nghiệp vụ–giao diện.
- **Bài 7.4 — Thiết kế dữ liệu:** Xây dựng **ERD** (quan niệm: thực thể, thuộc tính, quan hệ) → **lược đồ quan hệ** (logic: tách quan hệ $N:M$ thành bảng trung gian `nop_tien`) → **thiết kế bảng vật lý** trên MySQL (`users`, `chu_ho`, `ho_khau`, `khoan_thu`, `nhan_khau`, `nop_tien`, `quan_he`, `tam_tru`, `tam_vang`).
- **Phần UI/UX (cuối chương):** Hồ sơ người dùng, bối cảnh sử dụng, wireframe/mẫu thử nhiều phương án, style guide, kiểm tra luồng duyệt tin.

### Trang sơ đồ mẫu trích xuất từ tài liệu gốc
- Trang 51 — Biểu đồ trình tự (Sequence Diagram) / phân phối hành vi:
  ![Trang 51 - Sequence Diagram Thêm khoản thu](../../assets/img-ktpm-bbt-ch07-p051.png)
- Trang 52 — Mở rộng tương tác lớp phân tích:
  ![Trang 52 - Mô hình lớp phân tích](../../assets/img-ktpm-bbt-ch07-p052.png)
- Trang 54 — Thiết kế sơ đồ lớp / kiến trúc MVC:
  ![Trang 54 - Thiết kế kiến trúc MVC](../../assets/img-ktpm-bbt-ch07-p054.png)
- Trang 58 — Thiết kế dữ liệu / ERD & lược đồ:
  ![Trang 58 - Thiết kế dữ liệu ERD](../../assets/img-ktpm-bbt-ch07-p058.png)
- Trang 61 — Đặc tả bảng dữ liệu / giao diện chi tiết:
  ![Trang 61 - Thiết kế bảng và giao diện](../../assets/img-ktpm-bbt-ch07-p061.png)

### Tóm tắt bài giải / Hướng dẫn cần nhớ
1. **3 loại lớp phân tích BCE (Pr07):** **Boundary** (biên/UI tương tác actor), **Control** (điều phối logic UC), **Entity** (đóng gói thông tin/dữ liệu hệ thống).
2. **MVC:** **Model** = dữ liệu/nghiệp vụ, **View** = giao diện hiển thị & tương tác, **Controller** = điều phối xử lý.
3. **3 mức thiết kế dữ liệu:** *Conceptual (ERD: thực thể – thuộc tính – quan hệ)* → *Logical (bảng, khóa chính/ngoại, tách $N:M$)* → *Physical (DBMS, kiểu dữ liệu, chỉ mục)*.
4. **Quy tắc thiết kế UI (Pr08):** Đưa **nhiều mẫu thử** để người dùng chọn; **chỉnh sửa theo góp ý** (không tự ý chốt bỏ qua người dùng); trang chính điều hướng tới **tất cả** chức năng; lập **Style Guide** đảm bảo nhất quán; quét mắt **trái→phải, trên→dưới, theo chiều kim đồng hồ**; vùng trung tâm (ô `5` lưới 9 ô) dễ thấy nhất.

---

## Chương 8: Xây dựng phần mềm, Coding Style & Refactoring (tr. 80–89)

### Danh sách bài tập
- **Bài 8.1 — Thiết kế biểu đồ lớp chi tiết (BlueMoon):** Tách rõ package `models`, `views`, `controllers`/`services`/`adapters`:
  - **Model (`KhoanThu`):** chỉ trừu tượng hóa đối tượng thực tế — **KHÔNG** chứa `getConnection()`, `updateKhoanThuDb()`, `println()`, `addKhoanThu()`, hay `showAllKhoanThu()`!
  - **View:** hạn chế tối đa tính toán/truy vấn CSDL trực tiếp trên giao diện.
  - **Controller / Service:** có thể có nhiều controller cho một model (giảm coupling, tăng cohesion).
- **Bài 8.2 — Viết mã nguồn, tìm Code Smells & Refactor:**
  - *Bắt buộc:* Viết **test case trước** khi refactor để chứng minh hành vi không đổi.
  - *3 code smells điển hình trong bài tập:* **Shotgun Surgery** (thêm 1 thuộc tính khoản thu phải sửa cả Model, Controller, Service), **Duplicate Code** (copy-paste), **Data Clump** (truyền rời rạc `maKhoanThu, tenKhoanThu, loai, soTien` mà không đóng gói thành object).
- **Bài 8.3–8.6 — Tuân thủ Java Coding Convention & Javadoc:** Thụt lề 4 spaces, ngoặc `{` mở cùng dòng khai báo, quy tắc đặt tên chuẩn và viết tài liệu `/** ... */` với thẻ `@param`, `@return`.

### Tóm tắt bài giải / Hướng dẫn cần nhớ
1. **Java Coding Convention (Pr10):**
   - Class / Interface → **Danh từ, `PascalCase`** (viết hoa chữ đầu: `KhoanThu`, `FeeService`).
   - Biến → **Danh từ, `camelCase`** (viết thường chữ đầu: `soTien`, `maHoKhau`).
   - Method → **Động từ, `camelCase`** (viết thường chữ đầu: `addKhoanThu()`, `calculateFee()`).
   - Javadoc: hàm có giá trị trả về bắt buộc có **`@return`**.
2. **Refactoring Checklist (Ch.8):** (1) Code dễ đọc/hiểu hơn chưa? (2) **Không thêm chức năng mới**? (3) **Pass toàn bộ test case**?
3. **Phân biệt Code Smells (Pr09):** *Shotgun Surgery* = 1 thay đổi phải sửa **nhiều lớp**; *Divergent Change* = nhiều loại thay đổi đều đập vào **1 lớp**; *Data Clump* = cụm dữ liệu đi chung không đóng gói; *Null Object* = thay các lệnh `if (x != null)` lặp lại.

---

## Chương 9: Đảm bảo chất lượng phần mềm & Kiểm thử (tr. 90–110)

### Danh sách bài tập & Sản phẩm mẫu
- **Kiến trúc ứng dụng mẫu kiểm thử:** Java + JavaFX + MySQL (4 packages: `application`, `controller`, `models`, `views`; 9 bảng CSDL, trọng tâm kiểm thử tầng `controller` trên các bảng `users`, `chu_ho`, `ho_khau`, `khoan_thu`, `nhan_khau`, `nop_tien`).
- **Bài 9.1 — Kiểm thử chức năng Đăng nhập:** Hộp trắng (vẽ CFG, chọn đường dẫn bao phủ lệnh/nhánh) và hộp đen.
- **Bài 9.2 — Kiểm thử chức năng Tạo khoản thu:** Kiểm tra 4 trường thông tin khoản thu theo các lớp tương đương hợp lệ / không hợp lệ và bảng quyết định.
- **Bài 9.3 — Kiểm thử chức năng Thu phí (nộp tiền cho khoản thu):** Thiết kế bộ test case hộp trắng (dựa trên code controller) và hộp đen (ràng buộc số tiền, hộ khẩu, loại phí bắt buộc/tự nguyện).

### Trang sơ đồ mẫu trích xuất từ tài liệu gốc
- Trang 95 — Đồ thị luồng điều khiển (CFG) / Test case hộp trắng:
  ![Trang 95 - Kiểm thử hộp trắng CFG](../../assets/img-ktpm-bbt-ch09-p095.png)
- Trang 97 — Bảng ca kiểm thử hộp trắng chức năng tạo khoản thu:
  ![Trang 97 - Test case hộp trắng tạo khoản thu](../../assets/img-ktpm-bbt-ch09-p097.png)
- Trang 102 — Kiểm thử hộp đen / Bảng quyết định & phân lớp tương đương:
  ![Trang 102 - Kiểm thử hộp đen bảng quyết định](../../assets/img-ktpm-bbt-ch09-p102.png)
- Trang 104 — Bảng ca kiểm thử hộp đen chức năng thu phí:
  ![Trang 104 - Test case hộp đen thu phí](../../assets/img-ktpm-bbt-ch09-p104.png)

### Tóm tắt bài giải / Hướng dẫn cần nhớ
1. **Quy trình kiểm thử hộp trắng (CFG):** Vẽ đồ thị luồng điều khiển → xác định các đường đi cần bao phủ (lệnh / nhánh / đường dẫn) → giải điều kiện tìm đầu vào → lập test case kèm đầu ra mong đợi. *(Thứ bậc độ mạnh: Statement ≤ Branch ≤ Path.)*
2. **Quy trình kiểm thử hộp đen (EP):** Xác định biến đầu vào & miền giá trị → chia lớp tương đương (hợp lệ & không hợp lệ) → xác định đầu ra mong đợi tương ứng → chọn giá trị đại diện (nên kèm **phân tích giá trị biên BVA**) để lập test case.
3. **Vai trò thực hiện kiểm thử (Pr11–Pr12):**
   - **Hộp trắng** (cần mã nguồn — Unit/Integration): **Lập trình viên** *(lưu ý lỗi key LMS câu `pr12-001`!)*.
   - **Hộp đen** (dựa trên đặc tả — System): **Kiểm thử viên (Tester)**.
   - **Kiểm thử chấp nhận** (Acceptance): **Khách hàng / Người dùng cuối**.
4. **Nguyên lý Dijkstra:** Một test case **đạt (pass)** chỉ khẳng định *nó không phát hiện lỗi*, **không bao giờ** chứng minh được phần mềm không còn lỗi.
