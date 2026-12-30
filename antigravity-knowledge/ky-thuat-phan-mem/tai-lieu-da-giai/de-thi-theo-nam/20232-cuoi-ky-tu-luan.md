# Đề thi cuối kỳ 20232 (Tự luận) — Kỹ thuật phần mềm (IT3180)

> **⚠️ Lưu ý quan trọng về tên file gốc:** Tài liệu PDF scan gốc trong kho bị đặt nhầm tên chứa `20231`, nhưng **tiêu đề in trực tiếp trên giấy thi** ghi rõ:
> **`ĐỀ THI CUỐI KỲ 20232 — Thời gian: 30 phút — Ngày thi: 18/01/2024 — Mã học phần: IT3180`** (ĐHBK HN — Trường CNTT&TT).

- **Cấu trúc:** 3 câu tự luận (`Q1`: 1.5đ, `Q2a`: 2.0đ, `Q2b`: 1.5đ) — tổng cộng **3 câu** (`exam-ktpm-20232-tl`).
- **Tài liệu nguồn kèm theo:** `giai_tluan_20232.docx` (cung cấp lời giải tham khảo cho **Q2a** và **Q2b**, **không** ghi lời giải cho Q1).

---

### Câu 1 — Q1 (1.5 điểm) (`q-ktpm-exam20232-tl-001`)
**Chủ đề:** Chương 6 — Kế thừa Actor & Use Case (UML 2)

**Đề bài:** Cho biểu đồ UC dưới đây (Actor `Y` kế thừa Actor `X`; UC `B` kế thừa UC `A`; `X` liên kết với `A`; `Y` liên kết với `B`). **Những tác nhân nào sẽ giao tiếp với UC B? Hãy giải thích.**

![](../../../web-data/diagrams/svg-ktpm-exam20232-q1-uc-inheritance.svg)

- **Đáp án:** **Chỉ có tác nhân `Y` giao tiếp với UC `B`.**
- **Nguồn đáp án:** Lời giải AI (suy luận theo chuẩn UML 2 — file `giai_tluan_20232.docx` không ghi đáp án cho Q1)
- **Giải thích chi tiết:**
  - `B` có mũi tên kế thừa (`──▷`) hướng lên `A` ⇒ `B` là trường hợp **chuyên biệt hóa** của `A` (`B` kế thừa toàn bộ hành vi và giao tiếp từ `A`).
  - `Y` có mũi tên kế thừa (`──▷`) hướng lên `X` ⇒ `Y` là trường hợp **chuyên biệt hóa** của `X` (`Y` kế thừa giao tiếp với `A` từ `X`, đồng thời liên kết trực tiếp với `B`). Do đó **`Y` giao tiếp được với cả `A` và `B`**.
  - **Chiều ngược lại không đúng:** `X` **không** kế thừa `Y`, và `A` **không** kế thừa `B` (chỉ có `B` là con của `A`). Do đó **`X` chỉ giao tiếp được với `A`, KHÔNG thể giao tiếp với `B`**.
  - *Lưu ý phân biệt:* Nếu đề hỏi *"những tác nhân nào giao tiếp với UC **A**?"* thì đáp án sẽ là **cả `X` và `Y`** (vì `Y` kế thừa từ `X`).

---

### Câu 2 — Q2a (2.0 điểm) (`q-ktpm-exam20232-tl-002a`)
**Chủ đề:** Chương 6 — Biểu đồ Use Case (UML 2)

**Đề bài:** Một cửa hàng bán các trang thiết bị nghe nhạc và sách (`CD`, `DVD`, `Book`) cho phép hai hình thức bán hàng: bán hàng trực tiếp tại cửa hàng hoặc đặt hàng online trên web. Khi muốn mua hàng, khách hàng có thể tìm kiếm các sản phẩm mình thích, thêm vào giỏ hàng, thay đổi số lượng các sản phẩm trong giỏ hàng. Khi đã chọn đủ các sản phẩm mình thích khách hàng tiến hành đặt hàng. Khách đặt hàng sẽ phải cung cấp hai loại thông tin: thông tin giao hàng & chọn hình thức giao hàng / thông tin thanh toán & chọn hình thức thanh toán (tiền mặt hoặc thẻ ngân hàng online — nếu chọn thẻ, hệ thống yêu cầu điền thông tin thẻ và thanh toán online). Khi thanh toán hoàn tất, đơn hàng được ghi nhận và thêm vào hệ thống. Người quản lý cửa hàng xác nhận đơn và chuyển cho bộ phận giao nhận (`ViettelPost`). Nếu khách trực tiếp đến cửa hàng thì đơn hàng được người quản lý tạo tương tự (khách nhận ngay). **Vẽ biểu đồ UC cho chức năng đặt hàng nói trên.**

![](../../../web-data/diagrams/svg-ktpm-exam20232-q2a-uc.svg)

- **Đáp án:** Xem sơ đồ Use Case vẽ lại từ đáp án gốc (`img-ktpm-exam20232-tl-01.png`).
  - **Tác nhân:** `Khách hàng` (trái); `Người quản lý cửa hàng`, `ViettelPost`, `Phần mềm thanh toán online` (phải).
  - **Các Use Case chính:** `Tìm kiếm sản phẩm`, `Thêm sản phẩm vào giỏ hàng`, `Cập nhật giỏ hàng`, `Đặt hàng`, `Thanh toán`, `Xác nhận đơn hàng`.
  - **Quan hệ chính:** `Đặt hàng` `<<include>>` `Thanh toán` (mọi đơn hàng đều phải hoàn tất bước thanh toán).
- **Nguồn đáp án:** **Đáp án chính thức từ tài liệu gốc** (`giai_tluan_20232.docx` — hình `img-ktpm-exam20232-tl-01.png` kèm sơ đồ mẫu AIMS `img-ktpm-exam20232-tl-02.png`)
- **Lưu ý chấm bài từ tài liệu gốc:**
  1. **Phân biệt rõ Use Case và Action:** một **Use Case** là *chuỗi các hành động liên tiếp* mang lại giá trị cho tác nhân (ví dụ `Đặt hàng`, `Thanh toán`), **không** tách các bước đơn lẻ (như *"Chọn hình thức thanh toán"*, *"Điền số thẻ"*) thành oval Use Case riêng.
  2. **Không lạm dụng `<<include>>` / `<<extend>>`** khi chưa nắm vững ngữ nghĩa và chiều mũi tên.
  3. **Ghi nhận thêm trường hợp mua trực tiếp:** Trong bài làm đầy đủ, có thể nối thêm liên kết từ `Người quản lý cửa hàng` tới `Đặt hàng` (vì khi khách đến mua trực tiếp, người quản lý thao tác tạo đơn tương tự thay mặt khách).

---

### Câu 3 — Q2b (1.5 điểm) (`q-ktpm-exam20232-tl-002b`)
**Chủ đề:** Chương 7 — Biểu đồ lớp & 6 mối quan hệ UML

**Đề bài:** Cửa hàng bán `DigitalVideoDisc (DVD)`, `CompactDisc (CD)`, `Book`. Khi xem chi tiết thông tin đơn hàng, với DVD và CD khách hàng có thể xem/nghe thử (`Playable`); với sách thì khách có thể xem chi tiết và chương mẫu (`Chapter`). Ngoài ra khách cũng có thể tự tạo CD từ các bài hát (`Track`) được lưu trữ trong hệ thống (tối đa 10 tracks/CD). Thể hiện các quan hệ giữa các class có sẵn: `Order`, `Aims`, `Media`, `Chapter`, `Disc`, `Book`, `DigitalVideoDisc`, `CompactDisc`, `Track`, `<<Interface>> Playable`.

![](../../../web-data/diagrams/svg-ktpm-exam20232-q2b-class-diagram.svg)

- **Đáp án (các mối quan hệ chính):**
  1. **`Aims` ──(Dependency `..>`)── `Order`:** lớp `Aims` (chứa hàm `main`) chỉ khởi tạo/sử dụng tạm thời đối tượng `Order` cục bộ.
  2. **`Order` ──(Association `──`)── `Media`:** một đơn hàng lưu danh sách/liên kết các `Media` được đặt (bội số gợi ý `1` — `*` hoặc `*` — `*`).
  3. **`Disc` ──▷ `Media` và `Book` ──▷ `Media` (Generalization / Inheritance):** `Disc` và `Book` là các loại `Media` cụ thể.
  4. **`DigitalVideoDisc` ──▷ `Disc` và `CompactDisc` ──▷ `Disc` (Generalization):** DVD và CD kế thừa lớp `Disc`.
  5. **`DigitalVideoDisc` `..|>` `Playable` và `CompactDisc` `..|>` `Playable` (Realization):** DVD và CD cài đặt giao diện `Playable` (`+play()`).
  6. **`Book` ◆── `Chapter` (Composition):** chương sách gắn chặt với cuốn sách chứa nó.
  7. **`CompactDisc` ◆── `Track` (Composition, bội số `0..10` ở đầu `Track`):** theo lời giải gốc `img-ktpm-exam20232-tl-03.png` *(lưu ý kỹ thuật bên dưới!)*.
- **Nguồn đáp án:** **Đáp án chính thức từ tài liệu gốc** (`giai_tluan_20232.docx` — hình `img-ktpm-exam20232-tl-03.png`)
- **Giải thích chi tiết & ghi chú kiểm tra Java từ tài liệu gốc:**
  - **Thứ tự độ chặt giữa 4 quan hệ cơ bản:**
    $$\text{Dependency} \;<\; \text{Association} \;<\; \text{Aggregation} \;<\; \text{Composition}$$
  - **Lưu ý nhỏ về `CompactDisc` — `Track`:** Đề bài viết *"tự tạo CD từ các bài hát **được lưu trữ trong hệ thống**"*. Theo chuẩn UML chặt chẽ, nếu `Track` vẫn tồn tại độc lập trong kho nhạc ngay cả khi xóa CD tự tạo thì **Aggregation (◇──)** cũng rất hợp lý; tuy nhiên lời giải gốc trong `giai_tluan_20232.docx` vẽ **Composition (◆──)** (thể hiện CD chứa tối đa 10 `Track`). Khi làm bài thi nên ghi chú ngắn giải thích rõ giả định vòng đời để đạt điểm tối đa.
  - **Cách nhận biết nhanh qua mã Java (theo `giai_tluan_20232.docx`):**
    - **Dependency:** lớp B chỉ xuất hiện làm *biến cục bộ/tham số* trong phương thức của A.
    - **Association:** lớp B là *thuộc tính* của A, được truyền vào từ bên ngoài, không mang hàm ý "toàn thể – bộ phận".
    - **Aggregation / Composition:** mang hàm ý *"has-a / part-of"*; Composition khi A tự `new B()` và hủy B cùng A.
