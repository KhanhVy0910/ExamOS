# Quiz Cô Mai Anh — Phần 3: Slide UML2 Use Case Diagram (30 câu)

> **Môn học:** Kỹ thuật phần mềm (IT3180 — HUST)  
> **Nguồn:** Bộ 30 slide Use Case UML2 cô Bùi Thị Mai Anh (`maianh-p3`, nguồn câu hỏi gốc: *UML@Classroom* — TU Wien).  
> **Trạng thái đáp án:** **5/30 câu (`Q1, Q2, Q3, Q4, Q30`) có đánh dấu xác nhận từ slide gốc**, **25/30 câu còn lại có lời giải AI chi tiết từng bước theo đúng chuẩn UML2**.  
> **Tái sử dụng SVG thông minh:** Các sơ đồ dùng chung được liên kết tới cùng 1 SVG sắc nét — `{J,B,C / S,R,T,U}` (`Q3, Q12, Q19, Q28` và `maianh-p1 Q30`), `{A,G,H,K / S,R,U}` (`Q5, Q25, Q26`), `{X,Y / A,B}` (`Q1, Q6`).

---

## Câu 1
The following Use Case Diagram was modeled according to UML2 standard. Which combinations of actors communicate with Use Case A?

![Minh họa Câu 1](../diagrams/svg-ktpm-col-maianh-p3-uc-xy-ab-xboth.svg)

- **A.** Y ∧ Y
- **B.** X ∧ Y
- **C.** X ∧ Y ∧ Y
- **D.** Y
- **E.** X ∧ X ∧ Y
- **F.** X
- **G.** X ∧ X ∧ X
- **H.** X ∧ X
- **I.** Y ∧ Y ∧ Y

**Đáp án:** **B (X ∧ Y), E (X ∧ X ∧ Y)**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Quan sát sơ đồ: `X ─── B`, `X ─── A`, `Y ─── A`, và **`A ▷ B`** (không có kế thừa giữa `X` và `Y`).
  - `A` có 2 liên kết trực tiếp với `X` và `Y`, đồng thời **kế thừa** liên kết của `B` với `X`.
  - Do đó, khi thực thi `A`, cần: **`X` (kế thừa từ B) ∧ `X` (trực tiếp) ∧ `Y` (trực tiếp)** = **`X ∧ X ∧ Y` (E)** nếu hai thể hiện `X` khác nhau, **hoặc `X ∧ Y` (B)** nếu cùng một thể hiện `X` đóng cả hai vai trò.
  - *(Ghi chú slide gốc: cô Mai Anh khoanh đỏ đáp án B và E, đồng thời ghi chú `(X ∧ Y ∧ X)` ở góc phải.)*

---

## Câu 2
How do you model the following situation with a UML2 use case diagram: “A mother cooks dinner together with her daughter. In the course of that, the mother also always has to mix the cocktails.”

![Minh họa Câu 2](../diagrams/svg-ktpm-col-maianh-p3-q02-cook-dinner.svg)

- **A.** [Diagram A] daughter & mother nối cook dinner; cook dinner ──«include»──> mix cocktails (mother không nối mix cocktails)
- **B.** [Diagram B] mother & daughter ▷ {abstract} both —(2)— cook dinner; cook dinner ──«include»──> mix cocktails
- **C.** [Diagram C] mother & daughter ▷ {abstract} both — mix cocktails; cả hai nối cook dinner; cook dinner ──«include»──> mix cocktails
- **D.** [Diagram D] daughter & mother cùng nối cook dinner; mother nối thêm mix cocktails; cook dinner ──«include»──> mix cocktails

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** - Cụm từ **“always has to”** (*luôn luôn phải làm*) → bắt buộc dùng **`«include»`** (không phải `«extend»`), chiều mũi tên từ use case cơ sở **`cook dinner` ──«include»──> `mix cocktails`**.
  - Cả `mother` và `daughter` cùng nấu bữa tối → cả hai đều nối `cook dinner`.
  - Chỉ riêng **người mẹ** pha cocktail → nối trực tiếp **`mother ─── mix cocktails`** (tránh dùng `{abstract} both` vì sẽ khiến con gái cũng liên quan tới pha cocktail như ở C).
  - *(Ghi chú slide gốc: cô ghi “Sai” ở A, B, C và khoanh tròn tích đúng ở D.)*

---

## Câu 3
The following Use Case Diagram was modeled according to UML2 standard. Which combinations of actors communicate with Use Case B?

![Minh họa Câu 3](../diagrams/svg-ktpm-col-maianh-p1-q30-uc-srtu-jbc.svg)

- **A.** S ∧ S
- **B.** U
- **C.** R
- **D.** U ∧ R
- **E.** S ∧ S ∧ S
- **F.** S ∧ U
- **G.** U ∧ R ∧ S
- **H.** R ∧ S
- **I.** S

**Đáp án:** **C (R), I (S)**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Use case `B` chỉ có **1 đường association trực tiếp** với tác nhân **`R`**. Vì **`S ▷ R`** (`S` chuyên biệt hóa từ `R`), `S` kế thừa liên kết với `B` nên **`S` cũng có thể thực thi `B` thay cho `R`**.
  - Quan hệ `C ──«include»──> B` chỉ biểu thị chèn hành vi; theo quy tắc giao tiếp trực tiếp UML2 (*UML@Classroom*), tác nhân `U` (gắn với `C`) **không** được tính là association trực tiếp với `B`.
  - *(Ghi chú slide gốc: cô Mai Anh khoanh đỏ đáp án **C (`R`)** và **I (`S`)**.)*

---

## Câu 4
How do you model the following situation with a UML2 use case diagram: “A teacher is conducting an interview with a student. In the course of that, the teacher always has to grade the student.”

![Minh họa Câu 4](../diagrams/svg-ktpm-col-maianh-p3-q04-interview-grade.svg)

- **A.** [Diagram A] student & teacher nối conduct interview; teacher nối grade; conduct interview ──«extend»──> grade
- **B.** [Diagram B] student & teacher nối conduct interview; teacher nối grade; mũi tên nét liền mở (không stereotype) từ conduct interview đến grade
- **C.** [Diagram C] student & teacher nối conduct interview; teacher nối grade; conduct interview ──«include»──> grade
- **D.** [Diagram D] student & teacher nối conduct interview; teacher nối grade; grade ──▷ conduct interview

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** - Cụm từ **“always has to”** (*luôn bắt buộc thực hiện*) → dùng **`«include»`**, chiều từ use case bao chứa **`conduct interview` ──«include»──> `grade`**.
  - A sai vì dùng `«extend»` (chỉ dành cho tùy chọn có điều kiện).
  - B sai vì mũi tên nét liền không stereotype không đúng cú pháp include UML2.
  - D sai vì `grade` không phải là một trường hợp đặc biệt (*is-a*) của `conduct interview`.
  - *(Ghi chú slide gốc: cô khoanh tròn tích đúng tại **C** và ghi `teacher ∧ student ∧ teacher`.)*

---

## Câu 5
The following Use Case Diagram was modeled according to UML2 standard. Which combinations of actors communicate with Use Case H?

![Minh họa Câu 5](../diagrams/svg-ktpm-col-maianh-p3-uc-sru-aghk.svg)

- **A.** U ∧ R
- **B.** R ∧ U ∧ U
- **C.** S ∧ U ∧ U
- **D.** U ∧ U
- **E.** S
- **F.** U
- **G.** R
- **H.** U ∧ S

**Đáp án:** **F (U)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Use case `H` chỉ có **một liên kết trực tiếp với tác nhân `U`**. Quan hệ `H ──«extend»──> G` **không** phải kế thừa nên `H` **không** kế thừa tác nhân `R`/`S` từ `G`; đồng thời `K ▷ H` đi từ `K` lên `H` nên `H` không kế thừa từ `K`. Kết quả duy nhất: **`U` (F)**.

---

## Câu 6
The following Use Case Diagram was modeled according to UML2 standard. Which combinations of actors communicate with Use Case A?

![Minh họa Câu 6](../diagrams/svg-ktpm-col-maianh-p3-uc-xy-ab-xboth.svg)

- **A.** Y ∧ Y
- **B.** X ∧ Y
- **C.** X ∧ Y ∧ Y
- **D.** Y
- **E.** X ∧ X ∧ Y
- **F.** X
- **G.** X ∧ X ∧ X
- **H.** X ∧ X
- **I.** Y ∧ Y ∧ Y

**Đáp án:** **B (X ∧ Y), E (X ∧ X ∧ Y)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** *(Slide gốc Q6 là bản ảnh sạch không có nét bút đỏ, trùng hoàn toàn với Q1.)* `A` liên kết trực tiếp với `X` và `Y`, đồng thời kế thừa liên kết của `B` với `X` (`A ▷ B`). Do đó tổ hợp tác nhân giao tiếp với `A` là **`X ∧ X ∧ Y` (E)** (hai thể hiện `X` khác nhau) hoặc **`X ∧ Y` (B)** (một thể hiện `X` đóng cả hai vai trò).

---

## Câu 7
Which of the following statements about the given diagram clipping are true?

![Minh họa Câu 7](../diagrams/svg-ktpm-col-maianh-p3-q07-ab-yz.svg)

- **A.** A and B execute Y together.
- **B.** A and B can execute Z seperately.
- **C.** A and B execute Z together.
- **D.** A and B can execute Y separately.

**Đáp án:** **B, D**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Phân tích `A ─── Y`, `B ▷ A`, `Z ▷ Y`:
  - **D (Đúng):** `A` nối trực tiếp với `Y`; `B` kế thừa `A` nên `A` và `B` đều có thể thực thi `Y` **độc lập/riêng rẽ**.
  - **B (Đúng):** Vì `Z` chuyên biệt hóa `Y` (`Z ▷ Y`), `Z` kế thừa association của `Y` với `A` (và qua đó với `B`), nên `A` và `B` cũng có thể thực thi `Z` riêng rẽ.
  - **A, C (Sai):** Không có multiplicity hay ràng buộc nào bắt buộc `A` và `B` phải thực thi **cùng nhau** (*together*). *(Giữ nguyên chính tả gốc “seperately” trong option B.)*

---

## Câu 8
Actors in a use case diagram ...

- **A.** ... might use the described system.
- **B.** ... interact with the described system.
- **C.** ... represent roles of the users of the described system.
- **D.** ... can be linked to abstract and non-abstract use cases via associations.
- **E.** ... interact with the system in the form of <<include>>-relationships.
- **F.** ... might be used by the described system.
- **G.** ... are always located within the described system.
- **H.** ... can be linked to each other by inheritance.
- **I.** ... communicate with use cases and other actors.

**Đáp án:** **A, B, C, D, F, H**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Kiểm tra từng mệnh đề theo chuẩn UML2 (*UML@Classroom*):
  - **A, B, C (Đúng):** Actor biểu diễn **vai trò** tương tác/sử dụng hệ thống (primary actor).
  - **D (Đúng):** Actor có thể gắn association với cả use case trừu tượng (`{abstract}`) lẫn cụ thể.
  - **F (Đúng):** Hệ thống cũng có thể **sử dụng** actor phụ (secondary actor, ví dụ dịch vụ thanh toán, hệ thống email).
  - **H (Đúng):** Các actor có thể liên kết bằng **kế thừa (generalization)**.
  - **E (Sai):** `<<include>>` chỉ tồn tại giữa các use case.
  - **G (Sai):** Actor luôn nằm **ngoài** ranh giới hệ thống.
  - **I (Sai):** Actor **không** giao tiếp trực tiếp với actor khác trên sơ đồ Use Case.

---

## Câu 9
How do you model the following situation with a UML2 use case diagram: “The directors or his secretary are allowed to make an appointment, but nobody else.”

![Minh họa Câu 9](../diagrams/svg-ktpm-col-maianh-p1-q28-make-appointment.svg)

- **A.** [Diagram A] director ▷ secretary; cả hai nối make appointment
- **B.** [Diagram B] secretary & director ▷ {abstract} staff; chỉ {abstract} staff nối make appointment
- **C.** [Diagram C] secretary & director cùng nối trực tiếp make appointment (không kế thừa)
- **D.** [Diagram D] secretary & director ▷ staff (không {abstract}); chỉ staff nối make appointment

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** *(Tái sử dụng sơ đồ của Câu 28 `maianh-p1`.)* **Phương án B** là đáp án chuẩn nhất vì `{abstract} staff` gom chung quyền `make appointment` cho đúng hai tác nhân cụ thể `secretary` và `director`, đồng thời đảm bảo **không thể tồn tại tác nhân `staff` nào khác** (như lỗi ở D). A sai nghiệp vụ (`director` không kế thừa `secretary`).

---

## Câu 10
How do you model the following situation with a UML2 use case diagram: “A person goes for lunch. In the course of that it might be necessary that the person withdraws cash from an ATM.”

![Minh họa Câu 10](../diagrams/svg-ktpm-col-maianh-p3-q10-lunch-cash.svg)

- **A.** [Diagram A] person nối cả hai; withdraw cash ──«extend»──> go for lunch
- **B.** [Diagram B] person nối cả hai; go for lunch ──▷ withdraw cash
- **C.** [Diagram C] person nối cả hai; withdraw cash ──«include»──> go for lunch
- **D.** [Diagram D] person nối cả hai; go for lunch ──«include»──> withdraw cash
- **E.** [Diagram E] person nối cả hai; go for lunch ──«extend»──> withdraw cash
- **F.** [Diagram F] person nối cả hai; withdraw cash ──▷ go for lunch

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** - Cụm từ **“might be necessary”** (*có thể cần đến — tùy chọn*) → bắt buộc dùng **`«extend»`** (loại C, D dùng `«include»` và B, F dùng generalization).
  - **Quy tắc chiều mũi tên `«extend»`:** mũi tên nét đứt luôn đi **TỪ use case mở rộng (`withdraw cash`) TRỎ VỀ use case cơ sở (`go for lunch`)** → chỉ **Option A** đúng chiều! (E bị ngược chiều.)

---

## Câu 11
The following Use Case Diagram was modeled according to UML2 standard. Which combinations of actors communicate with Use Case B?

![Minh họa Câu 11](../diagrams/svg-ktpm-col-maianh-p3-q11-xy-ab-include.svg)

- **A.** X ∧ X ∧ Y
- **B.** Y ∧ Y
- **C.** X ∧ X ∧ X
- **D.** X
- **E.** X ∧ Y
- **F.** Y
- **G.** X ∧ Y ∧ Y
- **H.** X ∧ X
- **I.** Y ∧ Y ∧ Y

**Đáp án:** **F (Y)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Use case `B` chỉ có liên kết trực tiếp duy nhất với **`Y`** (và không có actor con kế thừa `Y`). Quan hệ **`A ──«include»──> B`** **không** làm `B` kế thừa tác nhân `X` của `A`. Do đó theo quy tắc UML2, chỉ **`Y` (F)** giao tiếp trực tiếp với `B`.

---

## Câu 12
The following Use Case Diagram was modeled according to UML2 standard. Which combinations of actors communicate with Use Case C?

![Minh họa Câu 12](../diagrams/svg-ktpm-col-maianh-p1-q30-uc-srtu-jbc.svg)

- **A.** R
- **B.** S
- **C.** U
- **D.** S ∧ U
- **E.** U ∧ T
- **F.** U ∧ R ∧ S
- **G.** T
- **H.** U ∧ R
- **I.** T ∧ T

**Đáp án:** **C (U)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** *(Tái sử dụng sơ đồ chung `{J,B,C / S,R,T,U}`; trùng Câu 30 `maianh-p1`.)* `C` chỉ liên kết trực tiếp với **`U`**. Hai mũi tên `«include»` đi từ `C` sang `B` và `J` không truyền association của `R, S, T` về `C`. Kết quả: **`U` (C)**.

---

## Câu 13
The following Use Case Diagram was modeled according to UML2 standard. Which combinations of actors communicate with Use Case B?

![Minh họa Câu 13](../diagrams/svg-ktpm-col-maianh-p1-q29-uc-xy-ab.svg)

- **A.** X
- **B.** Y ∧ Y ∧ Y
- **C.** X ∧ X ∧ X
- **D.** X ∧ Y
- **E.** Y ∧ Y
- **F.** X ∨ (Y ∧ Y)
- **G.** (X ∨ Y) ∧ Y
- **H.** X ∧ X
- **I.** X ∧ (X ∨ Y)
- **J.** Y

**Đáp án:** **D (X ∧ Y), E (Y ∧ Y), G ((X ∨ Y) ∧ Y)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** *(Tái sử dụng sơ đồ của Câu 29 `maianh-p1`.)* `B` có association trực tiếp với `Y` và kế thừa association của `A` với `X` (vì `B ▷ A`). Do `Y ▷ X`, vai trò `X` có thể được đóng bởi `X` hoặc `Y`. Vậy tổ hợp hợp lệ là **`(X ∨ Y) ∧ Y` (G)**, tương đương **`X ∧ Y` (D)** và **`Y ∧ Y` (E)**.

---

## Câu 14
The following Use Case Diagram was modeled according to UML2 standard. Which combinations of actors communicate with Use Case E?

![Minh họa Câu 14](../diagrams/svg-ktpm-col-maianh-p3-q14-srt-def.svg)

- **A.** T ∧ T
- **B.** S
- **C.** T ∧ S
- **D.** S ∧ S
- **E.** R ∧ T
- **F.** R
- **G.** R ∧ R
- **H.** R ∧ S
- **I.** T

**Đáp án:** **C (T ∧ S), D (S ∧ S), H (R ∧ S)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Phân tích sơ đồ (`S ▷ R`, `T ▷ R`, `S ─── D`, `T ─── F`, `R ─── E`, `E ▷ D`, `F ──«extend»──> D`):
  - `E` có liên kết trực tiếp với **`R`**; vì cả **`S`** và **`T`** đều kế thừa `R`, nên đầu `R` có thể do **`R ∨ S ∨ T`** đảm nhận.
  - `E` kế thừa `D` (`E ▷ D`), nên `E` thừa hưởng thêm liên kết của `D` với **`S`** (không có actor con nào của `S`).
  - *(Lưu ý: `F ──«extend»──> D` không truyền association của `F` cho `D`/`E`.)*
  - Tổ hợp hợp lệ: **`(R ∨ S ∨ T) ∧ S`**, khai triển đúng thành **`R ∧ S` (H)**, **`S ∧ S` (D)** và **`T ∧ S` (C)**!

---

## Câu 15
Which of the following statements about the given diagram clipping are true?

![Minh họa Câu 15](../diagrams/svg-ktpm-col-maianh-p3-q15-xab-yz.svg)

- **A.** A and B execute Y together.
- **B.** A or B can execute Z.
- **C.** A and B can execute Y seperately.
- **D.** Z inherits from Y, it is a specialised Y and can be executed by sub actors (descendants) of X. A and B inherit the behavior of X, they are specialised X and can execute Y.

**Đáp án:** **B, C, D**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Với `{abstract} X ─── Y`, `A ▷ X`, `B ▷ X`, `Z ▷ Y`:
  - **A (Sai):** Không có multiplicity hay ràng buộc yêu cầu `A` và `B` chạy `Y` cùng nhau.
  - **B (Đúng):** `Z` kế thừa association với `X`; do `A` và `B` là hậu duệ cụ thể của `X`, `A` hoặc `B` đều thực thi được `Z`.
  - **C (Đúng):** `A` và `B` đều thực thi được `Y` **một cách riêng lẻ**. *(Giữ chính tả gốc “seperately”.)*
  - **D (Đúng):** Diễn giải hoàn toàn chính xác ý nghĩa tổng quát hóa ở cả phía use case (`Z ▷ Y`) và phía actor (`A, B ▷ X`).

---

## Câu 16
The following <<include>>-relationship means, that ...

![Minh họa Câu 16](../diagrams/svg-ktpm-col-maianh-p3-q16-x-ab-include.svg)

- **A.** ... B cannot be executed without A.
- **B.** ... the behavior of A might or might not be inserted into the behavior of B.
- **C.** ... the behavior of B always has to be inserted into the behavior of A.
- **D.** ... the behavior of A always has to be inserted into the behavior of B.
- **E.** ... A cannot be executed without B.
- **F.** ... A might or might not invoke use case B.
- **G.** ... B can be executed instead of A.
- **H.** ... the behavior of B might or might not be inserted into the behavior of A.

**Đáp án:** **C, E**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Với **`A ──«include»──> B`** (và `X` nối cả `A` lẫn `B`):
  - **C (Đúng):** Định nghĩa chính xác của `«include»` — hành vi của `B` **luôn bắt buộc được chèn vào** `A`.
  - **E (Đúng):** Vì `A` luôn phải gọi `B`, `A` **không thể hoàn thành/thực thi nếu thiếu `B`**.
  - **A (Sai):** `B` hoàn toàn có thể thực thi độc lập với `X` mà không cần `A`.
  - **B, F, H (Sai):** Mô tả tính tùy chọn của `«extend»`, không phải `«include»`. **D** ngược chiều. **G** nhầm với generalization.

---

## Câu 17
How do you model the following situation with a UML2 use case diagram: “A travel booking is cancelled by a staff member or by the department head (who also is a staff member).”

![Minh họa Câu 17](../diagrams/svg-ktpm-col-maianh-p3-q17-cancel-booking.svg)

- **A.** [Diagram A] staff & department head ▷ {abstract} staff; {abstract} staff ─── cancel booking
- **B.** [Diagram B] staff ▷ department head; department head ─── cancel booking
- **C.** [Diagram C] department head ▷ staff; staff ─── cancel booking
- **D.** [Diagram D] department head & staff cùng nối trực tiếp cancel booking (không kế thừa)

**Đáp án:** **C**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** - Cụm từ **“department head (who also is a staff member)”** chính là quan hệ **is-a (tổng quát hóa)**: mũi tên tam giác rỗng đi từ **`department head` ──▷ `staff`**.
  - Chỉ cần nối **`staff ─── cancel booking`**, thì `department head` tự động kế thừa quyền hủy đặt vé!
  - A sai vì đặt trùng tên `{abstract} staff` và `staff` thừa thãi; B ngược chiều kế thừa; D thiếu quan hệ kế thừa.

---

## Câu 18
The following Use Case Diagram was modeled according to UML2 standard. Which combinations of actors communicate with Use Case B?

![Minh họa Câu 18](../diagrams/svg-ktpm-col-maianh-p3-q18-xy-ab-gen.svg)

- **A.** Y ∧ Y ∧ Y
- **B.** X ∧ X ∧ Y
- **C.** X ∧ Y
- **D.** X
- **E.** X ∧ X ∧ X
- **F.** Y ∧ Y
- **G.** X ∧ X
- **H.** X ∧ Y ∧ Y
- **I.** Y

**Đáp án:** **C (X ∧ Y)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Khác với Câu 13, sơ đồ này **KHÔNG** có mũi tên kế thừa giữa `X` và `Y`! `B` có liên kết trực tiếp với `Y` và kế thừa liên kết của `A` với `X` (vì `B ▷ A`). Do đó chỉ có duy nhất một tổ hợp hợp lệ: **`X ∧ Y` (C)**.

---

## Câu 19
With which use cases does actor T communicate - no matter if other actors are also involved?

![Minh họa Câu 19](../diagrams/svg-ktpm-col-maianh-p1-q30-uc-srtu-jbc.svg)

- **A.** J
- **B.** C
- **C.** B

**Đáp án:** **A (J)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** *(Tái sử dụng sơ đồ chung `{J,B,C / S,R,T,U}`.)* Chú ý chiều mũi tên kế thừa giữa tác nhân: **`U ▷ T`** nghĩa là `U` kế thừa quyền của `T` (nên `U` dùng được `J`), **KHÔNG** có chiều ngược lại (`T` không kế thừa association `U ─── C`). Vì vậy tác nhân `T` **chỉ giao tiếp với `J` (A)**.

---

## Câu 20
Which of the following statements about the given diagram clipping are true? (B ▷ A)

![Minh họa Câu 20](../diagrams/svg-ktpm-col-maianh-p3-q20-ab-gen.svg)

- **A.** B inherits the behavior of A and can override and expand it.
- **B.** B should not be abstract.
- **C.** B is called "sub use case".
- **D.** A inherits all relationships from B.
- **E.** B is called "base use case".
- **F.** A must not be abstract.
- **G.** B inherits all relationships from A.

**Đáp án:** **A, C, G**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Trong quan hệ tổng quát hóa use case **`B ▷ A`** (`A` là *base/super use case*, `B` là *sub use case*):
  - **A (Đúng):** `B` kế thừa hành vi của `A`, có thể ghi đè (override) và mở rộng thêm.
  - **C (Đúng):** `B` gọi là **sub use case** (E sai).
  - **G (Đúng):** `B` kế thừa **toàn bộ mối quan hệ** của `A` (D sai — ngược chiều).
  - **B, F (Sai):** Cả use case cha `A` lẫn use case con `B` đều **có thể là `{abstract}`**.

---

## Câu 21
How do you model the following situation with a UML2 use case diagram: “A mechanic does a car service. During that service, it might be necessary to change the break unit.”

![Minh họa Câu 21](../diagrams/svg-ktpm-col-maianh-p3-q21-car-service.svg)

- **A.** [Diagram A] mechanic nối cả hai; change break unit ──«extend»──> do car service
- **B.** [Diagram B] mechanic nối cả hai; do car service ──«extend»──> change break unit
- **C.** [Diagram C] mechanic nối cả hai; change break unit ──«include»──> do car service
- **D.** [Diagram D] mechanic nối cả hai; do car service ──«include»──> change break unit
- **E.** [Diagram E] mechanic nối cả hai; change break unit ──▷ do car service

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** *(Giữ nguyên chính tả gốc “break unit” trong đề.)*
  - Cụm **“it might be necessary”** (*có thể cần đến*) → dùng **`«extend»`** (loại C, D, E).
  - Mũi tên `«extend»` luôn đi **từ use case mở rộng (`change break unit`) trỏ về use case cơ sở (`do car service`)** → chỉ **Option A** đúng!

---

## Câu 22
The following <<extend>>-relationship means, that ...

![Minh họa Câu 22](../diagrams/svg-ktpm-col-maianh-p3-q22-x-ab-extend.svg)

- **A.** ... B can extend A.
- **B.** ... A might or might not invoke B.
- **C.** ... B might or might not invoke A.
- **D.** ... A can extend B.
- **E.** ... A cannot be executed without B.
- **F.** ... B always has to invoke A.
- **G.** ... B can be executed instead of A.

**Đáp án:** **C, D**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Chú ý kỹ chiều mũi tên nét đứt: **`A ──«extend»──> B`** (`A` là *extending use case*, `B` là *base use case*):
  - **D (Đúng):** **`A` có thể mở rộng `B`** (A sai vì ngược chiều).
  - **C (Đúng):** Khi chạy `B`, tùy điều kiện mà **`B` có thể gọi hoặc không gọi `A`** (F sai vì đó là `«include»`; B ngược chiều).
  - **E (Sai):** Trong sơ đồ này, `X` nối trực tiếp với cả `A` (vẫn có thể thực thi `A` riêng biệt).
  - **G (Sai):** Nhầm với generalization.

---

## Câu 23
Which of the following use cases are correct use cases when you want to design a use case diagram for an online book shop?

- **A.** Enter credit card details
- **B.** Do not order a book
- **C.** Enter book title
- **D.** Cancel order
- **E.** Look for a book
- **F.** Order a book
- **G.** Login

**Đáp án:** **D, E, F (xem lưu ý về G: Login)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Theo nguyên tắc xác định Use Case của *UML@Classroom* (nguồn bộ slide này), một use case đúng phải là **mục tiêu nghiệp vụ trọn vẹn có giá trị cho người dùng**:
  - **D (`Cancel order`), E (`Look for a book`), F (`Order a book`):** Đều là use case chuẩn!
  - **A (`Enter credit card details`), C (`Enter book title`):** Sai — quá vụn vặt, chỉ là **các bước nhập liệu UI** bên trong use case `Order a book` / `Look for a book`.
  - **B (`Do not order a book`):** Sai — **hành động phủ định** không phải use case.
  - **G (`Login`):** *Lưu ý học thuật:* Trong giáo trình TU Wien (*UML@Classroom*), `Login` thường bị coi là **không** phải use case nghiệp vụ chính của hiệu sách online (chỉ là tiền điều kiện/bước kỹ thuật); tuy nhiên một số đề giảng viên vẫn chấp nhận `Login` như một use case hỗ trợ.

---

## Câu 24
How do you model the following situation with a UML2 use case diagram: “The lab director does a lab test together with his assistant. The assistant always has to write a protocol during the lab test.”

![Minh họa Câu 24](../diagrams/svg-ktpm-col-maianh-p3-q24-lab-test.svg)

- **A.** [Diagram A] lab director & assistant nối do lab test; assistant nối write protocol; write protocol ──«include»──> do lab test
- **B.** [Diagram B] lab director & assistant nối do lab test; assistant nối write protocol; do lab test ──«extend»──> write protocol
- **C.** [Diagram C] lab director & assistant nối do lab test; assistant nối write protocol; do lab test ──«include»──> write protocol
- **D.** [Diagram D] lab director & assistant nối do lab test; assistant nối write protocol; write protocol ──«extend»──> do lab test

**Đáp án:** **C**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** - Cụm **“always has to”** (*luôn phải thực hiện*) → dùng **`«include»`** (loại B, D).
  - Chiều mũi tên từ use case cơ sở **`do lab test` ──«include»──> `write protocol`** (loại A bị ngược chiều).
  - Cả hai cùng nối `do lab test`, riêng `assistant` nối thêm `write protocol` → **Option C** đúng hoàn toàn! (Cùng mẫu với Câu 2 & Câu 4.)

---

## Câu 25
The following Use Case Diagram was modeled according to UML2 standard. Which combinations of actors communicate with Use Case K?

![Minh họa Câu 25](../diagrams/svg-ktpm-col-maianh-p3-uc-sru-aghk.svg)

- **A.** U ∧ U ∧ U
- **B.** S ∧ R ∧ U
- **C.** U
- **D.** R ∧ U ∧ U
- **E.** U ∧ U
- **F.** U ∧ R
- **G.** R

**Đáp án:** **C (U), E (U ∧ U)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** *(Tái sử dụng sơ đồ chung `{A,G,H,K / S,R,U}`.)* `K` có association trực tiếp với **`U`**, đồng thời kế thừa association của `H` với **`U`** (vì **`K ▷ H`**).
  - Tương tự quy tắc của Câu 1 (đã được cô Mai Anh xác nhận trên slide!): nếu 2 thể hiện `U` khác nhau đảm nhận 2 liên kết thì ta có **`U ∧ U` (E)**; nếu cùng 1 thể hiện `U` đóng cả 2 vai trò thì ta có **`U` (C)**.
  - `H ──«extend»──> G` **không** truyền tác nhân `R`/`S` cho `H` hay `K`.

---

## Câu 26
The following Use Case Diagram was modeled according to UML2 standard. Which combinations of actors communicate with Use Case A?

![Minh họa Câu 26](../diagrams/svg-ktpm-col-maianh-p3-uc-sru-aghk.svg)

- **A.** R ∧ S
- **B.** R ∧ U
- **C.** S ∧ S
- **D.** R ∧ R
- **E.** R
- **F.** U
- **G.** S

**Đáp án:** **E (R), G (S)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** *(Tái sử dụng sơ đồ chung `{A,G,H,K / S,R,U}`.)* `A` kế thừa từ `G` (`A ▷ G`), nên thừa hưởng liên kết của `G` với **`R`**. Do **`S ▷ R`**, vai trò `R` có thể do **`R`** hoặc **`S`** đảm nhận độc lập. Quan hệ `H ──«extend»──> G` không liên quan tới `A` hay tạo thêm actor bắt buộc `U`. Kết quả: **`R` (E)** và **`S` (G)**.

---

## Câu 27
The following Use Case Diagram was modeled according to UML2 standard. Which combinations of actors communicate with Use Case A?

![Minh họa Câu 27](../diagrams/svg-ktpm-col-maianh-p3-q27-xy-a-mult2.svg)

- **A.** X ∧ X
- **B.** X
- **C.** Y ∧ Y ∧ Y
- **D.** Y
- **E.** X ∧ X ∧ Y
- **F.** X ∧ X ∧ X
- **G.** X ∧ Y ∧ Y
- **H.** Y ∧ Y
- **I.** X ∧ Y

**Đáp án:** **A (X ∧ X), H (Y ∧ Y), I (X ∧ Y)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Multiplicity **`2`** trên đường nối `X ───(2)─── A` yêu cầu **chính xác 2 thể hiện** thuộc `X` cùng tham gia `A`. Vì **`Y ▷ X`**, mỗi vị trí có thể là **`X` hoặc `Y`** → công thức `(X ∨ Y) ∧ (X ∨ Y)`. Các tổ hợp hợp lệ gồm đúng 2 actor là: **`X ∧ X` (A)**, **`Y ∧ Y` (H)** và **`X ∧ Y` (I)**!

---

## Câu 28
The following Use Case Diagram was modeled according to UML2 standard. Which combinations of actors communicate with Use Case J?

![Minh họa Câu 28](../diagrams/svg-ktpm-col-maianh-p1-q30-uc-srtu-jbc.svg)

- **A.** T ∧ U ∧ U
- **B.** T ∧ T
- **C.** U ∧ T
- **D.** T
- **E.** (T ∨ U) ∧ U
- **F.** T ∧ T ∧ U
- **G.** U
- **H.** U ∧ U

**Đáp án:** **C (U ∧ T), E ((T ∨ U) ∧ U), H (U ∧ U)**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** *(Tái sử dụng sơ đồ chung `{J,B,C / S,R,T,U}`.)* `J` có **2 liên kết trực tiếp**: một tới **`T`** và một tới **`U`**. Vì **`U ▷ T`**, đầu `T` có thể do **`T ∨ U`** đảm nhận → công thức **`(T ∨ U) ∧ U` (E)**, khai triển thành **`U ∧ T` (C)** và **`U ∧ U` (H)**! *(Chú ý: không phải `T ∧ T` vì đầu `U` không thể thay bằng lớp cha `T`.)*

---

## Câu 29
The association between an actor and a use case...

- **A.** ...is modeled with a directed edge with the arrowhead pointing to the use case.
- **B.** ...is modeled with a dashed line.
- **C.** ...might have multiplicities.
- **D.** ...is binary.
- **E.** ...might be ternary.

**Đáp án:** **C, D**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** Kiểm tra cú pháp chuẩn UML2 cho **association** giữa Actor và Use Case:
  - **A (Sai):** Là đường **liền nét vô hướng** (không bắt buộc mũi tên; trong UML@Classroom không dùng mũi tên có hướng).
  - **B (Sai):** Đường **liền nét**, không phải nét đứt (nét đứt dành cho `«include»`/`«extend»`).
  - **C (Đúng):** Có thể ghi **bội số (multiplicity)** như `2` ở Câu 27 và `0..2` ở Câu 30.
  - **D (Đúng):** Luôn là quan hệ **nhị nguyên (binary)** nối đúng 1 Actor và 1 Use Case.
  - **E (Sai):** Không bao giờ là ternary (3 ngôi).

---

## Câu 30
The following Use Case Diagram was modeled according to UML2 standard. Which combinations of actors communicate with Use Case A?

![Minh họa Câu 30](../diagrams/svg-ktpm-col-maianh-p3-q30-xy-a-mult02.svg)

- **A.** Y ∧ Y
- **B.** X ∧ Y
- **C.** Y ∧ Y ∧ Y
- **D.** X ∧ Y ∧ Y
- **E.** X ∧ X ∧ Y
- **F.** X ∧ X
- **G.** X ∧ X ∧ X
- **H.** Y
- **I.** X

**Đáp án:** **B (X ∧ Y), E (X ∧ X ∧ Y), H (Y)**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Quan sát sơ đồ (KHÔNG có kế thừa giữa `X` và `Y`): `X ──(0..2)── A` và `Y ──(1)── A`.
  - Đầu `Y` luôn cần **đúng 1 thể hiện `Y`** (nên loại A, C, F, G, I).
  - Đầu `X` cho phép **0, 1 hoặc 2 thể hiện `X`** → 3 tổ hợp duy nhất hợp lệ:
    - 0 `X` + 1 `Y` = **`Y` (H)**
    - 1 `X` + 1 `Y` = **`X ∧ Y` (B)**
    - 2 `X` + 1 `Y` = **`X ∧ X ∧ Y` (E)**
  - *(Ghi chú slide gốc: cô Mai Anh viết `0..2` bên trái và `Y`, `X ∧ Y`, `X ∧ X ∧ Y` bên phải, đồng thời gạch bỏ A, D, G.)*

---
