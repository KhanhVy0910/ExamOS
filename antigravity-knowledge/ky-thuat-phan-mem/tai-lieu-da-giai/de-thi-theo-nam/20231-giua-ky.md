# Đề thi giữa kỳ 20231 (Lớp 144913) — Kỹ thuật phần mềm (IT3180)

- **Lớp học phần:** `NMCNPM-20231-144913`
- **Cấu trúc:** Phần I: Trắc nghiệm tiếng Anh **9 câu** (45 phút, dạng *multi-statement*) + Phần II: Tự luận **1 câu** `Q10` (45 phút, 11 điểm tổng / phần UC diagram 5 điểm) — tổng cộng **10 câu** (`exam-ktpm-20231-gk`).
- **Nguồn đáp án:** **Đáp án chữa đề của giảng viên trên bản PDF scan** (các vòng tròn đỏ và chữ viết tay đỏ trên trang 1–7 của file nguồn thể hiện trực tiếp đáp án MCQ, sơ đồ UC mẫu, rubric chấm điểm trừ `-2.5đ` nếu vẽ thêm `Customer`, và `UC detail` cho Q10!). Phần dịch tiếng Việt, giải thích chi tiết từng mệnh đề và lưu ý kiểm chứng theo chuẩn UML 2 do AI biên soạn bổ sung.

---

## Phần I. Trắc nghiệm tiếng Anh (45 phút — 9 câu)

### Q1 (`q-ktpm-exam20231gk-001`)
**Chủ đề:** Chương 6 — UML Use-Case View (4+1 View Model)

*(Câu hỏi gốc dạng văn bản, không có hình vẽ trong PDF.)*

**Đề gốc:** Which of the following statements allow to describe exactly the UML use-case view?
1. The use-case view describes the functionality of the system from the perspective of developers.
2. The use-case view represents the functionality of the system which are perceived by external actors.
3. The use-case view provides a brief description about what a user can do with the system.
4. The desired functionality of the system is described as a number of use cases, sometimes with support from the activity diagrams.
5. The system's functional requirements are captured by use cases and dynamic behaviors through sequence diagrams.
6. The designed use cases in use case view should conform to other views of the system such as logical view, deployment view.

**Dịch nghĩa tiếng Việt:** Phát biểu nào mô tả chính xác góc nhìn Use-Case (Use-case view) trong UML?
1. Mô tả chức năng hệ thống từ góc nhìn của lập trình viên.
2. Biểu diễn chức năng hệ thống dưới góc nhìn cảm nhận của các tác nhân bên ngoài (*external actors*).
3. Cung cấp mô tả ngắn gọn về những gì người dùng có thể làm với hệ thống.
4. Chức năng mong muốn được mô tả bằng một số use case, đôi khi có hỗ trợ từ biểu đồ hoạt động (*activity diagram*).
5. Yêu cầu chức năng được nắm bắt qua use case và hành vi động qua sequence diagram.
6. Các use case phải tuân theo các góc nhìn khác như logical view, deployment view.

- **A.** 1 and 4 · **B.** 2 and 3 · **C.** 3 and 5 · **D.** 3 and 6 · **E.** 2 and 5 · **F.** 4 and 5 · **G.** 2 and 4 · **H.** 5 and 6 · **I.** None of the above

- **Đáp án:** **G (`2 and 4`)**
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (khoanh đỏ chữa đề của giảng viên trên trang 1)
- **Giải thích chi tiết:**
  - **(1) Sai:** Use-case view nhìn từ phía **người dùng/tác nhân bên ngoài**, không phải lập trình viên.
  - **(2) Đúng:** Theo *4+1 View* (Kruchten) và *UML @ Classroom*, Use-case view thể hiện chức năng mà **tác nhân bên ngoài nhìn thấy/tương tác được**.
  - **(3) Sai/chưa đủ:** Use-case view không chỉ là "mô tả ngắn gọn" (*brief description*) mà là mô hình đầy đủ các use case + đặc tả.
  - **(4) Đúng:** Các chức năng được mô hình hóa bằng Use Case, đôi khi bổ sung **Activity Diagram** để làm rõ luồng nghiệp vụ.
  - **(5) Sai:** Sequence Diagram thuộc góc nhìn động/logic/process view (trong 4+1 View), không phải thành phần bắt buộc định nghĩa của use-case view.
  - **(6) Sai chiều:** Các view khác phải đáp ứng/triển khai *theo* Use-case view (use-case driven), không phải ngược lại.

---

### Q2 (`q-ktpm-exam20231gk-002`)
**Chủ đề:** Chương 6 — Ngữ nghĩa `<<include>>` trong UML 2

![](../diagrams/svg-ktpm-exam20231gk-q2.svg)

**Đề gốc:** The following `<<include>>` relationship means that …
1. … B cannot be executed without A.
2. … the behavior of A might or might not be inserted into the behavior of B.
3. … the behavior of B always has to be inserted into the behavior of A.
4. … the behavior of A always has to be inserted into the behavior of B.
5. … A cannot be executed without B.
6. … A might or might not invoke use case B.
7. … B can be executed instead of A.
8. … the behavior of B might or might not be inserted into the behavior of A.

**Dịch nghĩa tiếng Việt:** Mối quan hệ `A ..> B <<include>>` có nghĩa là…
1. B không thể thực thi nếu không có A.
2. Hành vi của A có thể hoặc không được chèn vào hành vi của B.
3. Hành vi của B **luôn phải được chèn vào** hành vi của A.
4. Hành vi của A luôn phải được chèn vào hành vi của B.
5. A **không thể thực thi nếu không có B**.
6. A có thể hoặc không gọi B.
7. B có thể thực thi thay cho A.
8. Hành vi của B có thể hoặc không được chèn vào A.

- **A.** 1 and 4 · **B.** 2 and 6 · **C.** 3 and 5 · **D.** 4 and 5 · **E.** 1 and 6 · **F.** 2 and 7 · **G.** 1 and 8 · **H.** None of the above

- **Đáp án:** **C (`3 and 5`)**
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (khoanh đỏ chữa đề của giảng viên trên trang 1)
- **Giải thích chi tiết:**
  - Mũi tên nét đứt `A ..> B <<include>>` có nghĩa **`A` (base UC) bắt buộc bao gồm `B` (included UC)**: mỗi lần thực thi `A`, hành vi của **`B` luôn được chèn vào `A`** (**3 đúng**), và do đó **`A` không thể chạy xong mà thiếu `B`** (**5 đúng**).
  - *Mẹo nhớ:* `B` vẫn có thể được thực thi độc lập (vì Actor `X` có nối trực tiếp với `B`) ⇒ (1) sai! Các ý tùy chọn (2, 6, 8) là của `<<extend>>`.

---

### Q3 (`q-ktpm-exam20231gk-003`)
**Chủ đề:** Chương 6 — Ngữ nghĩa `<<extend>>` trong UML 2

![](../diagrams/svg-ktpm-exam20231gk-q3.svg)

**Đề gốc:** The following `<<extend>>` relationship means that …
1. … A might or might not invoke B.
2. … B can extend A.
3. … A can extend B.
4. … B always has to invoke A.
5. … A cannot be executed without B.
6. … B might or might not invoke A.
7. … B can be executed instead of A.
8. … A can be executed instead of B.

**Dịch nghĩa tiếng Việt:** Mối quan hệ `A ..> B <<extend>>` có nghĩa là… *(Chú ý chiều mũi tên trỏ TỪ `A` VỀ `B`!)*

- **A.** 1 and 2 · **B.** 2 and 6 · **C.** 3 and 5 · **D.** 4 and 7 · **E.** 1 and 6 · **F.** 3 and 6 · **G.** 1 and 8 · **H.** None of the above

- **Đáp án:** **F (`3 and 6`)**
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (khoanh đỏ chữa đề của giảng viên trên trang 2)
- **Giải thích chi tiết:**
  - Trong UML 2, mũi tên `<<extend>>` luôn hướng **từ UC mở rộng (extension UC) VỀ UC cơ sở (base UC)**.
  - Trên sơ đồ, mũi tên hướng **`A ..> B <<extend>>`** ⇒ **`A` là UC mở rộng của `B` (`A can extend B` — 3 đúng)**, và khi chạy **`B` (cơ sở), `B` có thể gọi hoặc không gọi `A` (`B might or might not invoke A` — 6 đúng)**.
  - Các ý (1), (2) bị ngược chiều mũi tên; (4), (5) nhầm sang `<<include>>`.

---

### Q4 (`q-ktpm-exam20231gk-004`)
**Chủ đề:** Chương 6 — Kế thừa Actor & Use Case

![](../diagrams/svg-ktpm-exam20231gk-q4.svg)

**Đề gốc:** Which of the following statements about the given diagram clipping are correct?
1. X and Y can execute B together
2. X and Y can execute A together
3. X and Y can execute A separately
4. X and Y can execute B separately
5. Y cannot communicate with B as there is no association between actor Y and use case B
6. X cannot communicate with B as there is no association between actor X and use case B
7. X can either execute A or B
8. Y can either execute A or B

**Dịch nghĩa tiếng Việt:** Mệnh đề nào đúng về đoạn sơ đồ trên? *(Actor `Y ──▷ X`; UC `B ──▷ A`; `X ── A`.)*

- **A.** 1 and 2 · **B.** 3 and 4 · **C.** 5 and 6 · **D.** 7 and 8 · **E.** 3, 4, 7 and 8 · **F.** None of the above

- **Đáp án theo khoanh đỏ giảng viên:** **E (`3, 4, 7 and 8`)**
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (khoanh đỏ chữa đề của giảng viên trên trang 2) — *xem lưu ý đối chiếu chuẩn UML 2 bên dưới!*
- **Giải thích chi tiết & lưu ý quan trọng:**
  - **Vì sao `3, 4, 7, 8` được chọn theo giáo trình/bộ câu hỏi *UML @ Classroom* (Seidl et al.)?**
    - Trong *UML @ Classroom* (chương 3, ví dụ kế thừa Actor + Use Case):
      - `Y` kế thừa `X` ⇒ `Y` làm được những gì `X` làm (`A`).
      - `B` là trường hợp đặc biệt của `A` (`B ──▷ A`), nên `B` kế thừa giao tiếp với `X` (và gián tiếp `Y`).
      - Theo cách hiểu của bài giảng IT3180 (chính là **câu hỏi Q9 đề thi thử 20221**!), cả `X` và `Y` đều thực hiện được **riêng lẻ** `A` hoặc `B` (**3, 4, 7, 8 đúng**), không phải bắt buộc làm cùng nhau (**1, 2 sai**).
  - *⚠️ Đối chiếu chặt chẽ với đề Tự luận cuối kỳ 20232 Q1:* Trong chuẩn UML 2 trừu tượng hóa kiểu đa hình, `B ──▷ A` là *kế thừa hành vi + association* (`X` giao tiếp được với `B` **vì `B` là một dạng `A`**!). Ngược lại, trong đề cuối kỳ 20232 Q1 lại có thêm đường nối trực tiếp `Y ── B` và hỏi *"tác nhân nào giao tiếp với B?"* (đáp án là **chỉ Y** vì hiểu theo góc nhìn phân quyền chuyên biệt hóa!). Khi làm bài thi IT3180, hãy đọc kỹ ngữ cảnh: nếu **chỉ có `X ── A`** (như câu Q4 này và câu Q9 thi thử 20221) → cả `X` và `Y` đều thừa hưởng qua `B ──▷ A`!

---

### Q5 (`q-ktpm-exam20231gk-005`)
**Chủ đề:** Chương 6 — Abstract Actor & Kế thừa Use Case

![](../diagrams/svg-ktpm-exam20231gk-q5.svg)

**Đề gốc:** Which of the following statements about the given diagram clipping are true?
1. Y and Z can execute A separately.
2. Y or Z can execute B.
3. B inherits from A, it is a specialized A and can be executed by sub actors (descendants) of X.
4. Y and Z inherit the behavior of X, they are specialized X and can execute A.
5. Y and Z can execute A together.
6. Y and Z can execute B together.
7. X can execute either A or B.

- **A.** 1 and 2 · **B.** 1,2,3 and 4 · **C.** 3 and 4 · **D.** 5 and 6 · **E.** 3, 4 and 7 · **F.** 4 and 7

- **Đáp án:** **B (`1, 2, 3 and 4`)**
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (khoanh đỏ chữa đề của giảng viên trên trang 3)
- **Giải thích chi tiết:**
  - `X` là **tác nhân trừu tượng (`abstract X`)** nên không có thể hiện trực tiếp của `X` ⇒ **(7) Sai** (trực tiếp `X` không tự chạy được; chỉ các lớp con cụ thể `Y`, `Z` mới thực thi!).
  - **(1) Đúng:** `Y` và `Z` kế thừa `X` nên từng tác nhân chạy được `A` độc lập.
  - **(2) Đúng:** vì `B ──▷ A` (kế thừa liên kết với `X`), `Y` hoặc `Z` thực hiện được `B`.
  - **(3) Đúng:** `B` là chuyên biệt hóa của `A` và thực thi được bởi các tác nhân con của `X`.
  - **(4) Đúng:** `Y` và `Z` kế thừa hành vi từ `X` nên thực thi được `A`.
  - **(5), (6) Sai:** không có yêu cầu hai tác nhân phải tham gia *cùng nhau*.

---

### Q6 (`q-ktpm-exam20231gk-006`)
**Chủ đề:** Chương 6 — Mô hình hóa Use Case UML 2 (Công ty bảo hiểm)

![](../diagrams/svg-ktpm-exam20231gk-q6.svg)

**Đề gốc:** How do you model the following situation with a UML2 use case diagram?
*"In an insurance company, either a seller SD or a seller MD can make contract with a customer, but nobody else. During this course, the customer needs to sign and approve the contract. The contract is finally confirmed by the director of the insurance company."*

**Dịch nghĩa tiếng Việt:** *"Tại một công ty bảo hiểm, hoặc nhân viên bán hàng SD hoặc nhân viên bán hàng MD có thể lập hợp đồng với khách hàng, không ai khác. Trong quá trình này, khách hàng cần ký và phê duyệt hợp đồng. Hợp đồng cuối cùng được xác nhận bởi giám đốc công ty bảo hiểm."*

- **A.** 1 · **B.** 2 · **C.** 3 · **D.** 4 · **E.** 5

- **Đáp án:** **A (`1`)**
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (khoanh đỏ chữa đề của giảng viên trên trang 4)
- **Giải thích chi tiết:**
  - **Vì sao (1) đúng:**
    1. `(abstract) Seller` là tác nhân cha trừu tượng của `SD Seller` và `MD Seller` → đảm bảo *"chỉ SD hoặc MD mới được lập hợp đồng, không ai khác"*.
    2. Toàn bộ chuỗi ký duyệt/xác nhận xảy ra *trong cùng một Use Case* `Make contract` (*"During this course..."*), với hai tác nhân phụ là `Customer` và `Director` — **không lạm dụng tách Action nhỏ (`Sign`, `Confirm`) thành Use Case riêng** (rất khớp với lưu ý chấm thi của giảng viên IT3180!).
  - **Vì sao (2), (4), (5) sai:** tách các bước đơn lẻ (*Actions*) *"Sign"* và *"Confirm"* thành UC con bằng `<<include>>` gây thừa thãi (mô hình hóa sai mức trừu tượng Use Case).
  - **Vì sao (3), (4) sai thêm:** cho `MD Seller` kế thừa `SD Seller` là **sai ngữ nghĩa nghiệp vụ** (đề không hề nói MD là một loại đặc biệt của SD!).
  - **Vì sao (5) sai thêm:** không dùng tác nhân trừu tượng `(abstract) Seller` và nối riêng lẻ hai đường association làm khó biểu diễn ràng buộc *"either ... or ... nobody else"*.

---

### Q7 (`q-ktpm-exam20231gk-007`)
**Chủ đề:** Chương 6 — Đa tác nhân & Kế thừa Use Case

![](../diagrams/svg-ktpm-exam20231gk-q7.svg)

**Đề gốc:** Given the following use case diagram using UML2 standard. Which of the following statements are correct about the use-case Y?
1. Only one actor of role A and one actor of role B can do Y together.
2. Two actors of the same role A can communicate with Y, together.
3. One actor of role B and two actors of role A can communicate with Y at the same time.
4. Three actors of the same role A can communicate with Y at the same time.
5. Y inherits from X the communication with A, therefore there are two actors of role A can communicate with Y at the same time.
6. Two actors of role B and one actor of role A can communicate with Y, together.

**Dịch nghĩa tiếng Việt:** Phát biểu nào đúng về Use Case `Y`? *(A nối với X, A nối với Y, B nối với Y, và `Y ──▷ X`.)*

- **A.** 1 · **B.** 2 · **C.** 2 and 5 · **D.** 3 · **E.** 4 · **F.** 6

- **Đáp án:** **D (`3`)**
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (khoanh đỏ chữa đề của giảng viên trên trang 4)
- **Giải thích chi tiết:**
  - Use Case `Y` có **3 liên kết (bội số mặc định = `1` mỗi liên kết)**:
    - 1 liên kết trực tiếp với **Actor `A`**
    - 1 liên kết trực tiếp với **Actor `B`**
    - 1 liên kết **kế thừa từ `X`** (do `Y ──▷ X` mà `X` nối với `A`) ⇒ thêm 1 vai trò **`A`** nữa!
  - Tổng cộng khi thực thi `Y` cùng lúc cần: **2 tác nhân vai trò `A` và 1 tác nhân vai trò `B`** (**3 đúng**)!
  - Các phương án khác đều đếm sai tổng số liên kết (thiếu vai trò `B` ở ý 2/5 hoặc thiếu/dư số lượng ở ý 1/4/6).

---

### Q8 (`q-ktpm-exam20231gk-008`)
**Chủ đề:** Chương 6 — Kết hợp Kế thừa Actor, UC và `<<include>>`

![](../diagrams/svg-ktpm-exam20231gk-q8.svg)

**Đề gốc:** Given the following use case diagram using UML2 standard. Which of the following statements are correct?
1. Because A communicates with X, B inherits from A then B can communicate with X too.
2. Because Y inherits from X, Y can communicate with A through communication of X. Moreover, Y includes Z therefore A or B can communicate with Z.
3. Because Z inherits from W, Z can communicate with C through communication of W. Consequently, there are two actors of the same role C can communicate with Z at the same time.
4. A and B can communicate with X or Y together.

- **A.** 1 · **B.** 1 and 2 · **C.** 2 and 3 · **D.** 1 and 3 · **E.** 3 · **F.** 4

- **Đáp án:** **D (`1 and 3`)**
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (khoanh đỏ chữa đề của giảng viên trên trang 4)
- **Giải thích chi tiết:**
  - **(1) Đúng:** `A ── X` và `B ──▷ A` ⇒ `B` kế thừa quyền giao tiếp với `X` từ `A`.
  - **(2) Sai:** Quan hệ `Y ..> Z <<include>>` **không** đồng nghĩa với việc tác nhân của `Y` (`A` hoặc `B`) tự động giao tiếp trực tiếp với `Z` — tác nhân `C` mới là người liên kết trực tiếp với `Z`.
  - **(3) Đúng (cùng quy tắc đếm liên kết như Q7!):** `Z` có **1 liên kết trực tiếp** với `C` và **1 liên kết kế thừa từ `W`** (`Z ──▷ W` và `W ── C`) ⇒ **2 tác nhân cùng vai trò `C`** có thể giao tiếp với `Z` cùng lúc!
  - **(4) Sai:** Liên kết giữa `A` và `B` là quan hệ kế thừa, không bắt buộc cả hai tham gia đồng thời vào `X` hoặc `Y`.

---

### Q9 (`q-ktpm-exam20231gk-009`)
**Chủ đề:** Chương 6 — Kế thừa Actor/UC và `<<extend>>`

![](../diagrams/svg-ktpm-exam20231gk-q9.svg)

**Đề gốc:** Given the following use case diagram using UML2 standard. Which of the following statements are correct?
1. As Z extends X, during the course of X, Z might or might not be invoked. Since Z communicates with C, therefore C might or might not communicate with X.
2. B communicates with Y, C inherits from B therefore C can also communicate with Y. B or C can communicate with Y, separately. Y inherits from X and X communicates with A then A can communicate with Y. A and B can communicate with Y together.
3. C inherits from B, B communicates with Y then C can communicate with Y. A communicates with X, Y inherits from X then A can communicate with Y. A and C can communicate with Y together.
4. C or B can communicate with Z.

- **A.** 1 · **B.** 2 · **C.** 1 and 4 · **D.** 1 and 2 · **E.** 2 and 3 · **F.** 2 · **G.** 3

- **Đáp án:** **E (`2 and 3`)**
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (khoanh đỏ chữa đề của giảng viên trên trang 5)
- **Giải thích chi tiết:**
  - **(2) Đúng:**
    - `B ── Y` và `C ──▷ B` ⇒ cả `B` và `C` đều giao tiếp riêng lẻ được với `Y`.
    - `Y ──▷ X` và `A ── X` ⇒ `A` giao tiếp được với `Y` (qua kế thừa UC).
    - Do đó cặp `(A, B)` có thể cùng thực hiện `Y`.
  - **(3) Đúng:** Tương tự, vì `C` kế thừa `B` (và `B ── Y`) nên cặp `(A, C)` cũng có thể cùng thực hiện `Y`!
  - **(4) Sai:** `B` là **tác nhân cha** của `C` (`C ──▷ B`), không kế thừa từ `C`, nên **`B` KHÔNG giao tiếp được với `Z`**.
  - *Lưu ý nhẹ về **(1)**:* `Z` mở rộng `X` (`Z ..> X <<extend>>`) nên trong quá trình chạy `X`, `Z` có thể hoặc không được kích hoạt; khi `Z` được gọi thì `C` tham gia phần mở rộng `Z` (không nhất thiết hiểu là `C` giao tiếp trực tiếp với `X`), và đề cũng **không có lựa chọn `"1, 2 and 3"`**, nên **E (`2 and 3`)** là đáp án chính xác nhất.

---

## Phần II. Tự luận (45 phút — 11 điểm tổng)

### Q10 (`q-ktpm-exam20231gk-010`)
**Chủ đề:** Chương 6 — Biểu đồ Use Case & Đặc tả chi tiết UC `Process Order`

**Tóm tắt đề bài:** Trong hệ thống thương mại điện tử của một cửa hàng nhỏ, quy trình quản lý đơn hàng (*order management process*) được thực hiện bởi **quản trị viên cửa hàng (`Administrator`)** (phải đăng nhập trước). Khi khách hàng tạo đơn thành công, đơn được thêm vào hệ thống:
- Đơn đã thanh toán thành công hoặc chọn **CASH** có trạng thái `"RECEIVED"`.
- Đơn chưa thanh toán qua **MOMO/ZALO** có trạng thái `"PENDING"` trong vòng 24 giờ.
  - Nếu thanh toán thành công trong 24h → cổng thanh toán gửi thông tin, hệ thống tự động đổi trạng thái sang `"RECEIVED"`.
  - Quá 24h vẫn `"PENDING"` → hệ thống tự động hủy đơn (`"CANCELED"`).
- Đơn `"RECEIVED"` được `Administrator` lần lượt cập nhật qua `"CONFIRMED"` → `"PREPARED"` → `"SHIPPED"`.
- Khi đạt `"SHIPPED"`, đối tác vận chuyển **`ViettelPost`** đảm nhận giao hàng; trạng thái cuối `"DELIVERED"` được hệ thống xác nhận qua dịch vụ `ViettelPost`.
- Khách hàng có thể hủy đơn vừa đặt trong vòng 1 giờ kể từ khi đặt thành công (`"CANCELLED"`).

**Yêu cầu:** Vẽ biểu đồ Use Case (UC diagram) cho quy trình quản lý đơn hàng.

#### 1. Biểu đồ Use Case (theo nét bút đỏ chữa đề của giảng viên — trang 5)

![](../diagrams/svg-ktpm-exam20231gk-q10.svg)

- **Nguồn đáp án:** **Đáp án chính thức từ tài liệu gốc** (bút đỏ giảng viên chữa trực tiếp trên trang 5, 6, 7 file scan đề giữa kỳ 20231)

#### 2. Tiêu chí chấm điểm (trích nguyên văn ghi chú đỏ của giảng viên — trang 6)
- Đề chỉ yêu cầu sinh viên vẽ UC cho **`Process order`**.
- **Đủ điểm:** vẽ đúng **3 tác nhân**:
  1. Tác nhân chính: **`Administrator`**
  2. Tác nhân phụ: **`Viettel Post`**
  3. Tác nhân phụ: **`MoMo / Zalo Payment System`**
- **Trừ `-2.5 điểm`:** nếu vẽ thêm tác nhân **`Customer`** *(vì khách hàng không tương tác trực tiếp với UC `Process order`, mà tương tác qua chức năng quản lý đơn hàng của riêng khách hàng)*.
- **Hình vẽ khác hoàn toàn:** `0 điểm`.

#### 3. Bảng mô tả chi tiết UC `Process Order` (chuyển chữ viết tay đỏ trang 7 của giảng viên)

| Mục | Nội dung theo chữa đề giảng viên |
| --- | --- |
| **Use Case** | `Process Order` |
| **Primary Actor** | `Administrator` |
| **Secondary Actors** | `Viettel Post`, `Zalo / MoMo Payment System` |
| **Pre-condition** | Đã đăng nhập (`Logined`) |
| **Main Flow** | 1. **Admin:** Chọn một đơn hàng cần xử lý (*Chooses one order to process*).<br>2. **System:** Hiển thị thông tin đơn hàng (*Displays order information*).<br>3. **Admin:** Cập nhật trạng thái đơn hàng sang `"CONFIRMED"` nếu trạng thái hiện tại là `"RECEIVED"` *(và tiếp theo `"PREPARED"` theo đề bài)*.<br>4. **System:** Lưu cập nhật trạng thái `"CONFIRMED"` vào cơ sở dữ liệu.<br>5. **Admin:** Cập nhật trạng thái đơn hàng sang `"SHIPPED"`.<br>6. **System:** Cập nhật trạng thái đơn hàng trong hệ thống.<br>7. **Viettel Post:** Gửi thông báo trạng thái giao hàng.<br>8. **System:** Cập nhật trạng thái đơn hàng sang `"DELIVERED"`.<br>9. Quy trình xử lý đơn hàng kết thúc. |
| **Alternative Flow A** *(Thanh toán MoMo/Zalo thành công trong 24h)* | **4a.** Hệ thống nhận thông báo thanh toán MoMo/Zalo trong vòng 24 giờ.<br>**5a.** Hệ thống cập nhật trạng thái đơn hàng sang `"RECEIVED"`.<br>**6a.** Quay lại bước 3. |
| **Alternative Flow B** *(Quá hạn 24h chưa thanh toán)* | **4b.** Hệ thống không nhận được thanh toán trong vòng 24 giờ.<br>**5b.** Hệ thống cập nhật trạng thái đơn hàng sang `"CANCELED"` và kết thúc. |
