# Quiz Cô Mai Anh — Phần 2: Google Forms / UML Class Diagram (20 câu)

> **Môn học:** Kỹ thuật phần mềm (IT3180 — HUST)  
> **Nguồn:** Bộ câu hỏi Google Forms cô Bùi Thị Mai Anh (`maianh-p2`) — **tài liệu gốc không kèm đáp án chính thức**.  
> **Tổng số câu:** **20/20 câu** có **đáp án + giải thích chi tiết bằng tiếng Việt** (phân tích kỹ Aggregation vs Composition, Generalization, Multiplicity, Navigability và `{abstract}` / `{xor}`).  
> **Sơ đồ đính kèm:** **11 SVG** vẽ lại chính xác toàn bộ 11 câu hỏi có hình ảnh UML.

---

## Câu 1
Trong thiết kế hướng đối tượng, phát biểu nào sau đây không thể hiện sự liên kết (coupling) giữa hai class A và B?

- **A.** A là lớp con của B
- **B.** Phương thức của A có tham số tham chiếu tới B
- **C.** A có một thuộc tính tham chiếu tới B
- **D.** A có gọi tới một phương thức của B thông qua một biến cục bộ tham chiếu tới B
- **E.** Không lựa chọn nào đúng

**Đáp án:** **E**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Cả 4 trường hợp A (kế thừa/generalization — coupling rất chặt), B (parameter coupling), C (attribute/association coupling) và D (dependency qua biến cục bộ) đều tạo ra **mối liên kết (coupling)** từ `A` sang `B`. Vì vậy **không có lựa chọn nào** là “không thể hiện coupling”.

---

## Câu 2
Mối quan hệ thường thấy giữa độ kết dính (cohesion) và tính liên kết (coupling) là gì?

- **A.** Khi độ kết dính tăng, độ liên kết cũng tăng
- **B.** Không có mối liên quan cụ thể nào giữa độ kết dính và tính liên kết
- **C.** Khi độ kết dính tăng, độ liên kết sẽ giảm

**Đáp án:** **C**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Nguyên lý vàng của thiết kế phần mềm là **High Cohesion — Low Coupling**. Khi mỗi module tập trung chặt chẽ vào một nhiệm vụ duy nhất (cohesion cao), nó ít cần truy cập chéo sang dữ liệu/hành vi của module khác (coupling giảm).

---

## Câu 3
Một node trên biểu đồ deployment có thể là những lựa chọn nào sau đây?

- **A.** Thiết bị (device)
- **B.** Môi trường thực thi
- **C.** Máy tính
- **D.** Các tệp mã máy (binary files)
- **E.** Không lựa chọn nào đúng cả

**Đáp án:** **A, B, C**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Trong UML Deployment Diagram, **Node** bao gồm **Device** (thiết bị phần cứng, máy chủ, máy tính — A, C) và **Execution Environment** (môi trường thực thi như OS, JVM, Docker, Application Server — B). Các tệp mã máy (D) là **Artifact** được triển khai *trên* Node.

---

## Câu 4
Phát biểu nào sau đây về biểu đồ class sau là đúng?

![Minh họa Câu 4](../diagrams/svg-ktpm-col-maianh-p2-q04-aggregation-ab.svg)

- **A.** Nếu một thể hiện của A bị xoá, thể hiện của B liên kết với A qua quan hệ này không bị ảnh hưởng
- **B.** Một chuỗi các liên kết kết tập tạo thành một đồ thị có hướng không có chu trình
- **C.** A là một phần của B
- **D.** Nếu một thể hiện của A bị xoá, thể hiện của B liên kết với A qua quan hệ này cũng bị xoá theo
- **E.** Nếu một thể hiện của B bị xoá, thể hiện của A liên kết với B qua quan hệ này cũng bị xoá theo
- **F.** Cấu trúc các object tạo từ các quan hệ này tạo ra một cấu trúc cây
- **G.** B là một phần của A

**Đáp án:** **A, B, G**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Hình thoi rỗng `◇` gắn ở **`A`** biểu thị quan hệ **Aggregation (kết tập — toàn thể/bộ phận yếu)**:
  - **`G` (Đúng):** **`B` là một phần của `A`** (đầu hình thoi là *whole*, đầu kia là *part*).
  - **`A` (Đúng):** Xóa `A` **không** làm xóa theo `B` (vòng đời độc lập; ngược lại D là của Composition).
  - **`B` (Đúng):** Chuỗi liên kết kết tập ở mức đối tượng không được chứa chu trình (tạo thành **DAG — Directed Acyclic Graph**).
  - **`F` (Sai trong shared aggregation):** Khác với Composition (bắt buộc tạo **cấu trúc cây** vì mỗi phần chỉ có 1 cha), trong Aggregation một phần `B` có thể được **chia sẻ** bởi nhiều toàn thể `A`, tạo thành **DAG** tổng quát chứ không bắt buộc là cây.
  - Kết luận chuẩn UML2 (*UML@Classroom*): **`A, B, G`**.

---

## Câu 5
Thông tin nào sau đây có thể thêm vào các quan hệ associations trong class diagram?

- **A.** Tên của quan hệ có thể có thêm các kí hiệu chỉ phạm vi truy cập
- **B.** Multiplicity ở hai đầu của association
- **C.** Mũi tên ở một đầu để chỉ chiều của quan hệ
- **D.** Tên của quan hệ có thể có ở cả hai đầu của association

**Đáp án:** **B, C**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Phân biệt rõ **tên quan hệ (association name)** và **tên vai trò (role name)** trong UML2:
  - **B (Đúng):** Bội số (`1`, `0..*`, `1..*`, `2`...) đặt ở hai đầu association.
  - **C (Đúng):** Mũi tên mở biểu thị **chiều điều hướng (navigability)**.
  - **A (Sai):** Ký hiệu phạm vi truy cập (`+`, `-`, `#`, `~`) chỉ gắn cho **role name**, không gắn cho association name.
  - **D (Sai):** Ở hai đầu association là **role name** (tên vai trò), còn **association name** chỉ có một tên đặt ở giữa đường nối.

---

## Câu 6
Quan hệ kết tập (aggregation) trong biểu đồ class là một trường hợp đặc biệt của:

- **A.** association
- **B.** realization
- **C.** generalization
- **D.** composition

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Thứ bậc quan hệ trong UML Class Diagram: **`Association`** (kết hợp tổng quát) → **`Aggregation ◇—`** (dạng đặc biệt của association biểu diễn quan hệ part-whole yếu) → **`Composition ◆—`** (dạng mạnh hơn/ràng buộc hơn của aggregation).

---

## Câu 7
Tình huống sau đây được mô hình hoá như thế nào bằng biểu đồ class diagram? “Mỗi một nhà hàng có ít nhất 1 nhà bếp, một nhà bếp là một phần của chính xác một nhà hàng.”

![Minh họa Câu 7](../diagrams/svg-ktpm-col-maianh-p2-q07-restaurant-kitchen.svg)

- **A.** Option 1: Restaurant (1..*) ◆─── (1..*) Kitchen
- **B.** Option 2: Restaurant (1) ◆─── (1..*) Kitchen
- **C.** Option 3: Restaurant (1..*) ───◆ (1) Kitchen
- **D.** Option 4: Restaurant (1) ◇─── (*) Kitchen

**Đáp án:** **B (Option 2)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Kiểm tra đồng thời **loại quan hệ**, **đầu hình thoi** và **bội số (multiplicity)**:
  - Nhà bếp là **bộ phận gắn chặt** (không thể tồn tại độc lập nếu nhà hàng bị phá bỏ) và thuộc về **duy nhất 1** nhà hàng → dùng **Composition (hình thoi đặc `◆`)** đặt ở đầu **`Restaurant`**.
  - “Một nhà bếp là một phần của **chính xác 1** nhà hàng” → bội số **`1`** ở đầu `Restaurant`.
  - “Mỗi nhà hàng có **ít nhất 1** nhà bếp” → bội số **`1..*`** ở đầu `Kitchen`.
  - Chỉ **Option 2 (B)** thỏa mãn chính xác cả 3 điều kiện! *(Option 4 sai vì dùng aggregation `◇` và `*` cho phép 0 nhà bếp.)*

---

## Câu 8
Quan hệ Association:

- **A.** Biểu diễn mối quan hệ giữa các thể hiện của lớp
- **B.** Biểu diễn mối quan hệ về mặt cấu trúc giữa các lớp
- **C.** Mỗi association cần phải có một tên duy nhất
- **D.** Có thể có thêm các kí hiệu biểu diễn multiplicity ở hai đầu của quan hệ
- **E.** Có thể có hướng hoặc vô hướng

**Đáp án:** **A, B, D, E**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Trong UML2: **Association** mô tả mối quan hệ **cấu trúc giữa các lớp** (B) và thể hiện các liên kết (*links*) giữa **các thể hiện của lớp** lúc chạy (A); có thể có **multiplicity** ở hai đầu (D); và có thể **có hướng (navigable) hoặc vô hướng** (E). **C sai** vì association không bắt buộc phải có tên.

---

## Câu 9
Quan hệ tổng quát hoá giữa một lớp cha và lớp con thể hiện:

- **A.** Lớp con kế thừa toàn bộ thuộc tính của lớp cha
- **B.** Một lớp con chỉ được kế thừa từ một lớp cha duy nhất để tránh hiệu ứng kim cương
- **C.** Lớp cha không được là abstract
- **D.** Lớp con không được là abstract

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Theo UML2:
  - **A (Đúng):** Lớp con kế thừa toàn bộ thuộc tính, phương thức và mối quan hệ của lớp cha (lưu ý: kể cả thuộc tính `private` về mặt cấu trúc dù không truy cập trực tiếp ở một số ngôn ngữ).
  - **B (Sai):** UML2 **hỗ trợ đa kế thừa (multiple inheritance)** ở mức mô hình hóa (dù Java/C# hạn chế ở mức cài đặt).
  - **C, D (Sai):** Cả lớp cha lẫn lớp con đều **có thể** là `{abstract}`.

---

## Câu 10
Phát biểu nào sau đây là đúng cho biểu đồ dưới đây? (Flat 1—* Leasing Contract *—* Tenant)

![Minh họa Câu 10](../diagrams/svg-ktpm-col-maianh-p2-q10-flat-contract-tenant.svg)

- **A.** Một Flat có thể liên kết với nhiều Tenant thông qua cùng 1 Leasing Contract
- **B.** Nếu 1 Tenant bị xoá thì toàn bộ Leasing Contract liên kết với nó cũng bị xoá theo
- **C.** Một Flat có thể liên kết với nhiều Tenant thông qua các Leasing Contract khác nhau
- **D.** Nếu 1 Flat bị xoá thì toàn bộ Leasing Contract liên kết với nó cũng bị xoá theo
- **E.** Một Tenant có thể liên kết với cùng 1 Flat nhiều lần qua các Leasing Contract khác nhau

**Đáp án:** **A, C, E**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Quan hệ đều là **Association thường** (không có hình thoi đen Composition!), nên **B và D sai** (xóa `Flat`/`Tenant` không tự động xóa lan `Leasing Contract`). Xét bội số:
  - `Flat 1 ─── * Leasing Contract`: 1 căn hộ có thể có **nhiều hợp đồng thuê**.
  - `Leasing Contract * ─── * Tenant`: 1 hợp đồng có thể đứng tên **nhiều người thuê**, và 1 người thuê có thể ký **nhiều hợp đồng**.
  - Do đó **A (Đúng)**, **C (Đúng)** và **E (Đúng)** (vì một người thuê có thể ký nhiều hợp đồng khác nhau cho cùng một căn hộ theo thời gian).

---

## Câu 11
Tình huống sau đây được mô phỏng như thế nào? “Một Team có thể bao gồm nhiều Team khác (các team nhỏ hơn trong một team).”

![Minh họa Câu 11](../diagrams/svg-ktpm-col-maianh-p2-q11-team-recursive.svg)

- **A.** Option 1: Team tự kết tập (self-aggregation ◇) *—* "consists of"
- **B.** Option 2: Team { teams: String[] }
- **C.** Option 3: Team { t: teams } + «enumeration» teams { team A, team B, team C }
- **D.** Option 4: Team ───▷ Team

**Đáp án:** **A (Option 1)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Đây là quan hệ **phần–toàn thể đệ quy (recursive aggregation)** trên chính lớp `Team`: một `Team` có thể chứa `*` (0 hoặc nhiều) `Team` con khác và có thể thuộc về `*` `Team` lớn hơn → **Option 1 (A)** là chính xác nhất. *(Option 2 chỉ lưu mảng chuỗi tên, không liên kết đối tượng Team; Option 3 dùng enum cố định sai bản chất; Option 4 vẽ lớp tự kế thừa chính nó — vô nghĩa.)*

---

## Câu 12
Phát biểu nào sau đây là đúng cho biểu đồ class dưới đây?

![Minh họa Câu 12](../diagrams/svg-ktpm-col-maianh-p2-q12-abstract-a-bc.svg)

- **A.** Tồn tại các thể hiện của lớp B không liên kết với bất kỳ một thể hiện nào của lớp A1
- **B.** Tồn tại các thể hiện của lớp B không liên kết với bất kỳ một thể hiện nào của lớp A1 và A2
- **C.** Tồn tại các thể hiện của lớp B liên kết với cả thể hiện của lớp A1 và A2
- **D.** Một thể hiện của lớp A1 có thể trực tiếp liên kết với một thể hiện của lớp B
- **E.** Một thể hiện không trực tiếp của lớp A có thể liên kết với một thể hiện của lớp A2
- **F.** Một đối tượng của lớp A1 có quan hệ với lớp A thông qua quan hệ "là-một"

**Đáp án:** **A, C, D, E, F**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Phân tích từng phát biểu với `{abstract} A`, `A1 ▷ A`, `A2 ▷ A`, `B *—2..* A`, `A *—* A`, `A2 *—* C`:
  - **A (Đúng):** `B` phải nối với ít nhất 2 thể hiện của `A` (tức là `A1` hoặc `A2`) — nên có thể nối cả 2 với `A2` và **0 với `A1`**.
  - **B (Sai):** Vì `A` là `{abstract}`, mọi thể hiện của `A` bắt buộc phải là `A1` hoặc `A2`. Do bội số `2..*` ở đầu `A`, **mọi `B`** phải liên kết với ít nhất 2 thể hiện thuộc `{A1, A2}`!
  - **C (Đúng):** 1 `B` có thể liên kết với 1 `A1` và 1 `A2` (đủ `2..*`).
  - **D (Đúng):** `A1` kế thừa liên kết của `A` với `B`.
  - **E (Đúng):** Do self-association `A *—* A`, thể hiện không trực tiếp của `A` (tức `A1` hoặc `A2`) có thể liên kết với `A2`.
  - **F (Đúng):** Kế thừa biểu diễn quan hệ **“is-a” (là-một)**.

---

## Câu 13
Phát biểu nào sau đây là đúng về biểu đồ lớp trong UML?

- **A.** Mọi lớp đều cần phải có các thuộc tính và các phương thức
- **B.** Mỗi lớp trong biểu đồ lớp đều có một phần mô tả thông tin chung về class, vai trò và trách nhiệm
- **C.** Mỗi thuộc tính của lớp đều phải có kiểu giá trị
- **D.** Các phương thức có thể có tham số và kiểu giá trị trả về
- **E.** Một lớp có thể là lớp trừu tượng nhưng không có một phương thức trừu tượng nào

**Đáp án:** **D, E**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Kiểm tra từng khẳng định theo chuẩn UML2:
  - **A (Sai):** Lớp có thể không có thuộc tính hoặc không có phương thức (marker class, data class...).
  - **B (Sai):** Không bắt buộc có ngăn mô tả trách nhiệm trong hộp lớp UML.
  - **C (Sai):** Kiểu dữ liệu của thuộc tính là **tùy chọn** trong UML.
  - **D (Đúng):** Phương thức có thể có danh sách tham số và kiểu trả về.
  - **E (Đúng):** Một lớp có thể được khai báo **`{abstract}`** dù **không chứa phương thức trừu tượng nào** (ví dụ để ngăn khởi tạo trực tiếp).

---

## Câu 14
Phát biểu nào sau đây là đúng với biểu đồ lớp dưới đây? (B, C ▷ A; A *—2 D)

![Minh họa Câu 14](../diagrams/svg-ktpm-col-maianh-p2-q14-abcd-inheritance.svg)

- **A.** Hai thể hiện của lớp D liên kết với 0 hoặc nhiều thể hiện của lớp A
- **B.** Mỗi thể hiện của lớp B sẽ liên kết với chính xác 2 thể hiện của lớp D
- **C.** Không có thể hiện trực tiếp từ lớp A
- **D.** Nhiều thể hiện của lớp C có thể liên kết với 1 thể hiện của lớp D
- **E.** Lớp B và lớp C có thể có nhiều thuộc tính giống nhau

**Đáp án:** **B, D, E**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Xét `A` (không ghi `{abstract}`!), `B ▷ A`, `C ▷ A`, `A *—2 D`:
  - **A (Sai):** Bội số `*` ở đầu `A` nói về **mỗi 1 thể hiện của `D`** liên kết với `0..*` thể hiện của `A` (không phải “hai thể hiện của D cùng liên kết”).
  - **B (Đúng):** `B` kế thừa liên kết `A ───(2)─── D`, nên mỗi `B` liên kết **chính xác 2** thể hiện `D`.
  - **C (Sai):** `A` **không** được đánh dấu `{abstract}`, nên hoàn toàn tạo được thể hiện trực tiếp từ `A`.
  - **D (Đúng):** `C` kế thừa `A`, và bội số `*` cho phép nhiều `C` liên kết với 1 `D`.
  - **E (Đúng):** Ngoài thuộc tính kế thừa từ `A`, `B` và `C` vẫn có thể khai báo thuộc tính giống nhau (dù về thiết kế thường nên đưa lên `A` nếu thực sự chung).

---

## Câu 15
Phát biểu nào sau đây đúng về một lớp trừu tượng?

- **A.** Lớp trừu tượng được tạo ra để thể hiện tính đa hình của hướng đối tượng
- **B.** Một lớp trừu tượng cần phải có ít nhất một phương thức trừu tượng
- **C.** Một lớp trừu tượng cần phải có ít nhất một phương thức cụ thể
- **D.** Một lớp trừu tượng cần phải có ít nhất một lớp con của nó
- **E.** Một lớp trừu tượng không thể có thể hiện trực tiếp và chỉ hữu dụng khi có ít nhất một lớp con

**Đáp án:** **A, E**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Theo UML2 & OOP:
  - **A (Đúng):** Abstract class là công cụ nền tảng hỗ trợ trừu tượng hóa và **đa hình (polymorphism)**.
  - **B, C (Sai):** Lớp trừu tượng **không bắt buộc** phải có phương thức trừu tượng hay phương thức cụ thể.
  - **D (Sai):** Về mặt cú pháp UML/ngôn ngữ, vẫn định nghĩa được lớp trừu tượng chưa có lớp con.
  - **E (Đúng):** Abstract class **không thể khởi tạo trực tiếp** và chỉ phát huy tác dụng thực tế khi có ít nhất một lớp con cụ thể kế thừa.

---

## Câu 16
Phát biểu nào sau đây là đúng về quan hệ composition giữa hai lớp A và B? (A ◆— B)

![Minh họa Câu 16](../diagrams/svg-ktpm-col-maianh-p2-q16-composition-ab.svg)

- **A.** Quan hệ composition là một kiểu đặc biệt của association, là phiên bản nhiều ràng buộc hơn của quan hệ kết tập aggregation
- **B.** A là một phần của B
- **C.** B là một phần của A
- **D.** Nếu thể hiện của A bị xoá thì thể hiện của B liên kết với A thông qua quan hệ composition cũng bị xoá theo
- **E.** Nếu thể hiện của A bị xoá thì các thể hiện của B liên kết với A thông qua quan hệ composition không bị ảnh hưởng
- **F.** Các composite object (thể hiện của các lớp composite, có quan hệ composition với các lớp khác) giúp tạo ra một cấu trúc cây
- **G.** Quan hệ composition của A và B có thể được cài đặt trong mã nguồn bằng các phương thức của A có tham số tham chiếu tới B

**Đáp án:** **A, C, D, F**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Hình thoi đặc `◆` ở đầu **`A`** là **Composition (hợp thành — toàn thể/bộ phận mạnh)**:
  - **A (Đúng):** Composition là trường hợp đặc biệt của Association và chặt chẽ hơn Aggregation.
  - **C (Đúng):** `B` là một phần của `A` (B sai).
  - **D (Đúng):** Xóa `A` sẽ **xóa lan (cascade delete)** các thể hiện `B` thuộc về nó (E sai).
  - **F (Đúng):** Vì mỗi phần tử `B` chỉ thuộc tối đa 1 composite `A` và không có chu trình, đồ thị đối tượng tạo thành **cấu trúc cây (tree)**.
  - **G (Sai):** Truyền `B` qua tham số phương thức chỉ tạo **Dependency** tạm thời, không phải Composition (Composition được cài đặt bằng trường/thuộc tính sở hữu vòng đời bên trong `A`).

---

## Câu 17
Tình huống sau đây có thể được biểu diễn như thế nào? “Mỗi một Talk chỉ được phép thực hiện bởi 1 Professor hoặc 1 trợ giảng (Assistant).”

![Minh họa Câu 17](../diagrams/svg-ktpm-col-maianh-p2-q17-talk-professor-assistant.svg)

- **A.** Option 1: Talk (*)—(1) Professor và Talk (*)—(1) Assistant (không ràng buộc)
- **B.** Option 2: Talk (*)—(1) {abstract} Staff, Professor ▷ Staff, Assistant ▷ Staff
- **C.** Option 3: Talk (*)—(1) Professor và Talk (*)—(1) Assistant kèm ràng buộc {xor}

**Đáp án:** **B, C (Option 2 và Option 3)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Phân tích cả 3 phương án:
  - **Option 1 (Sai):** Thiếu ràng buộc loại trừ, khiến một `Talk` đồng thời phải có **cả** 1 `Professor` **và** 1 `Assistant`!
  - **Option 2 (Đúng):** Tổng quát hóa thành lớp cha trừu tượng **`{abstract} Staff`** rồi nối `Talk *───1 Staff` — đảm bảo mỗi `Talk` do đúng 1 người là `Professor` **hoặc** `Assistant` thực hiện.
  - **Option 3 (Đúng):** Dùng ràng buộc **`{xor}`** nối giữa 2 association — thể hiện chính xác logic **hoặc là Professor, hoặc là Assistant (nhưng không cả hai)**.

---

## Câu 18
Phát biểu nào sau đây là đúng với biểu đồ lớp sau đây? (B ▷ A; B *—* C)

![Minh họa Câu 18](../diagrams/svg-ktpm-col-maianh-p2-q18-abc-inheritance.svg)

- **A.** Một thể hiện của lớp A liên kết với * thể hiện của lớp C
- **B.** Một thể hiện của lớp C có thể không liên kết với bất kỳ thể hiện nào của lớp B
- **C.** Nhiều thể hiện của lớp B có thể liên kết với cùng một thể hiện của lớp C
- **D.** Thể hiện của lớp B cũng là thể hiện của lớp A

**Đáp án:** **B, C, D**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Kiểm tra chiều kế thừa `B ▷ A`:
  - **A (Sai):** Liên kết `*—* C` gắn vào **`B`** chứ không phải `A`; lớp cha `A` **không kế thừa** quan hệ từ lớp con `B`.
  - **B (Đúng):** Bội số `*` tương đương `0..*`, nên một `C` có thể không nối với `B` nào.
  - **C (Đúng):** Bội số `*` phía `B` cho phép nhiều `B` nối cùng 1 `C`.
  - **D (Đúng):** Theo quan hệ “is-a”, mọi thể hiện của lớp con `B` đồng thời là thể hiện của lớp cha `A`.

---

## Câu 19
Phát biểu nào sau đây là đúng với biểu đồ lớp sau đây? ({abstract} B 2—1 E; C, A ▷ B; C *—1 D)

![Minh họa Câu 19](../diagrams/svg-ktpm-col-maianh-p2-q19-abcde-abstract.svg)

- **A.** Có thể tồn tại hai thể hiện của lớp E có liên kết với cùng 1 thể hiện của lớp A và cùng 1 thể hiện của lớp C
- **B.** Mỗi một thể hiện của lớp A chỉ liên kết với duy nhất một thể hiện của lớp E
- **C.** Tồn tại thể hiện của lớp E có thể liên kết với 1 thể hiện của lớp A và không thể hiện nào của lớp C
- **D.** Các thể hiện khác nhau của lớp C có thể liên kết với cùng một thể hiện của lớp D
- **E.** Một thể hiện của lớp D có thể liên kết với các thể hiện không trực tiếp của lớp B
- **F.** Một thể hiện không trực tiếp của lớp B có thể liên kết với duy nhất 1 thể hiện của lớp E

**Đáp án:** **B, D, F**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Đọc kỹ bội số `E 1 ─── 2 {abstract} B` (mỗi `E` liên kết với **đúng 2** thể hiện thuộc `{A, C}`; mỗi `A`/`C` liên kết với **đúng 1** `E`) và `D 1 ─── * C`:
  - **A (Sai):** Mỗi thể hiện `A` (hay `C`) chỉ liên kết với **tối đa 1** `E`, không thể nối cùng lúc 2 `E`.
  - **B (Đúng):** `A` kế thừa từ `B`, nên mỗi `A` nối với **chính xác 1** `E`.
  - **C (Sai):** Mỗi `E` bắt buộc nối với **đúng 2** thể hiện của `B` (có thể là `2 A`, `2 C`, hoặc `1 A + 1 C`), không thể chỉ nối `1 A` và `0 C`!
  - **D (Đúng):** Vì đầu `C` là `*`, nhiều `C` có thể nối chung 1 `D`.
  - **E (Sai):** `D` chỉ liên kết với `C` (chứ không phải mọi lớp con của `B` như `A`). *(Lưu ý: nếu hiểu “một thể hiện không trực tiếp nào đó của B là C” thì có thể liên kết, nhưng diễn đạt số nhiều “các thể hiện không trực tiếp của B” là sai vì không gồm `A`.)*
  - **F (Đúng):** Mọi thể hiện không trực tiếp của `B` (tức `A` hoặc `C`) đều kế thừa bội số `1` về phía `E`.

---

## Câu 20
Tình huống sau đây được mô phỏng như thế nào bằng biểu đồ lớp? “Trong một cuộc hẹn (Date), chỉ có duy nhất hai người tham gia, một người có thể tham gia nhiều cuộc hẹn khác nhau. Từ một thể hiện cụ thể lớp Person, không thể truy xuất ra toàn bộ cuộc hẹn của người đó.” (Ghi chú: dấu × thể hiện không cho phép điều hướng về đầu đó.)

![Minh họa Câu 20](../diagrams/svg-ktpm-col-maianh-p2-q20-date-person.svg)

- **A.** Option 1: Date (2) <──× (*) Person
- **B.** Option 2: Date (*) ─── (2) Person
- **C.** Option 3: Date (*) ×──> (2..*) Person
- **D.** Option 4: Date (*) ×──> (2) Person

**Đáp án:** **D (Option 4)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Kiểm tra 3 tiêu chí:
  1. **Một `Date` có duy nhất 2 `Person`** → bội số **`2`** ở đầu **`Person`** (loại A, C).
  2. **Một `Person` tham gia nhiều `Date`** → bội số **`*`** ở đầu **`Date`**.
  3. **Từ `Person` KHÔNG truy xuất được về `Date`** → dấu **`×`** đặt ở đầu **`Date`** và **mũi tên điều hướng `>`** hướng về **`Person`** (chỉ đi được chiều `Date → Person`, loại B).
  - Chỉ **Option 4 (D)** đúng hoàn toàn!

---
