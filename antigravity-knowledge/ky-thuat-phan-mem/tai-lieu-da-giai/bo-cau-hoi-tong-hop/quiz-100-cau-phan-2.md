# Quiz 100 Câu Tổng Hợp — Phần 2 (96 câu bản OCR)

> **Môn học:** Kỹ thuật phần mềm (IT3180 — HUST)  
> **Nguồn:** Phần 2 file `quiz-100-câu.pdf` (`q100-p2`) — **bản scan OCR gốc không kèm đáp án radio rõ ràng**.  
> **Tổng số câu:** **96/96 câu** đã được biên tập lại sạch sẽ (loại bỏ URL chân trang MS Forms và nhiễu OCR rõ ràng), gắn lại SVG cho 6 câu có sơ đồ tương ứng, và viết **đáp án + giải thích chi tiết bằng tiếng Việt**.
> **Lưu ý minh bạch:** Toàn bộ 96 câu đều ghi rõ `Lời giải AI (bản gốc OCR không kèm đáp án)`; những câu trùng với bộ `q100-p1` hoặc `maianh-p1/p2/p3` được đối chiếu chéo để đảm bảo chính xác tuyệt đối.

---

## Câu 1
Thẩm định là công việc chỉ được thực hiện sau:

- **A.** Giai đoạn đặc tả
- **B.** Giai đoạn thiết kế và lập trình
- **C.** Các giai đoạn phát triển phần mềm như: đặc tả, thiết kế, lập trình
- **D.** Tất cả các giai đoạn phát triển phần mềm như: đặc tả, thiết kế, lập trình

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Thẩm định/kiểm định (validation & verification) không chỉ chờ sau khi viết mã xong mà được thực hiện xuyên suốt **tất cả các giai đoạn** phát triển: rà soát đặc tả, thẩm định thiết kế, kiểm thử sau lập trình. *(Lưu ý: C và D gần như trùng nghĩa trong bản gốc OCR; D đầy đủ hơn nhờ nhấn mạnh “Tất cả”.)*

---

## Câu 2
Trong thiết kế phần mềm, giai đoạn thiết kế kiến trúc là:

- **A.** Các kiến trúc dữ liệu được dùng trong việc thực hiện hệ thống được thiết kế chi tiết và đặc tả
- **B.** Các hệ con tạo nên hệ tổng thể và các quan hệ của chúng được minh định và ghi thành tài liệu
- **C.** Các dịch vụ cung cấp bởi một hệ con được phân chia qua các thành phần của hệ con đó
- **D.** Đối với các hệ con, đặc tả các dịch vụ mà nó phải cung cấp và các ràng buộc mà nó phải tuân

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Theo Sommerville, **thiết kế kiến trúc (architectural design)** xác định các **hệ con (subsystems)** cấu thành hệ thống tổng thể cùng **mối quan hệ/giao tiếp giữa chúng**. A là thiết kế cấu trúc dữ liệu, C là thiết kế thành phần, D là đặc tả trừu tượng.

---

## Câu 3
Định nghĩa nào mô tả đúng nhất về vòng đời của phần mềm?

- **A.** Một quá trình phân tích và thiết kế phần mềm
- **B.** Một giai đoạn bắt đầu từ ý tưởng ban đầu về sản phẩm phần mềm đến việc vận hành và bảo trì phần mềm và kết thúc nếu phần mềm không được hỗ trợ
- **C.** Khoảng thời gian phần mềm được vận hành và bảo trì
- **D.** Khoảng thời gian phần mềm được phát triển

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Vòng đời phần mềm (SDLC) bao trùm trọn vẹn từ **lúc hình thành ý tưởng/yêu cầu ban đầu**, qua phát triển, triển khai, vận hành, bảo trì, cho đến **khi ngừng hỗ trợ/thanh lý**.

---

## Câu 4
Tình huống sau đây được mô hình hoá như thế nào bằng biểu đồ class diagram? “Mỗi một nhà hàng có ít nhất 1 nhà bếp, một nhà bếp là một phần của chính xác một nhà hàng.”

![Minh họa Câu 4](../diagrams/svg-ktpm-col-maianh-p2-q07-restaurant-kitchen.svg)

- **A.** Option 1: Restaurant (1..*) ◆─── (1..*) Kitchen
- **B.** Option 2: Restaurant (1) ◆─── (1..*) Kitchen
- **C.** Option 3: Restaurant (1..*) ───◆ (1) Kitchen
- **D.** Option 4: Restaurant (1) ◇─── (*) Kitchen

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR làm vỡ ký tự hình học của 4 ảnh; đã đối chiếu khớp với Câu 7 bộ `maianh-p2`.)*
  - Nhà bếp là **một phần bắt buộc và phụ thuộc vòng đời** vào nhà hàng → dùng **Composition** (hình thoi đặc `◆`) đặt ở đầu `Restaurant`.
  - Mỗi nhà bếp thuộc **chính xác 1** nhà hàng → bội số **`1`** ở phía `Restaurant`. Mỗi nhà hàng có **ít nhất 1** nhà bếp → bội số **`1..*`** ở phía `Kitchen`.

---

## Câu 5
Use case dưới đây được mô hình hóa theo Tiêu chuẩn UML 2. Tổ hợp tác nhân nào giao tiếp với Use case C?

![Minh họa Câu 5](../diagrams/svg-ktpm-col-maianh-p1-q30-uc-srtu-jbc.svg)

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
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR bị lỗi font nặng ở câu hỏi và 3 đáp án; đã đối chiếu khớp với Câu 30 bộ `maianh-p1` và Câu 12 bộ `maianh-p3`.)* Use case `C` chỉ có liên kết trực tiếp với tác nhân **`U`**. Quan hệ `<<include>>` đi từ `C` sang `B` và `J` **không** làm `C` kế thừa tác nhân `R, S, T` của `B` hay `J`.

---

## Câu 6
Trong quá trình phát triển phần mềm, giai đoạn đặc tả phần mềm có nghĩa là:

- **A.** Xây dựng không gian giải pháp cho vấn đề
- **B.** Xây dựng một hệ thống thực hiện được dựa vào thiết kế
- **C.** Thẩm định lại tính đúng đắn của giải pháp theo yêu cầu ban đầu đã đặt ra
- **D.** Nhận biết vấn đề, bài toán thực tế, các yêu cầu mà người dùng đặt ra

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Giai đoạn **đặc tả phần mềm (specification)** trả lời câu hỏi **“làm gì?” (WHAT)** — tức là nhận diện bài toán thực tế và xác định rõ các yêu cầu của người dùng. A là thiết kế, B là lập trình, C là kiểm định.

---

## Câu 7
Trong quá trình phát triển phần mềm, giai đoạn bảo trì phần mềm có nghĩa là:

- **A.** Thay đổi và phát triển hệ thống đã được xây dựng
- **B.** Xây dựng không gian giải pháp cho vấn đề
- **C.** Xây dựng một hệ thống thực hiện được dựa vào thiết kế
- **D.** Thẩm định lại tính đúng đắn của giải pháp theo yêu cầu ban đầu đã đặt ra

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** **Bảo trì (maintenance/evolution)** diễn ra sau khi bàn giao: sửa lỗi phát sinh, thích nghi môi trường mới và bổ sung/nâng cấp tính năng cho hệ thống đã xây dựng.

---

## Câu 8
Đặc điểm của giao diện dòng lệnh (CLI)?

- **A.** Giao diện đơn giản, thao tác thực hiện tuần tự
- **B.** Có nhiều cửa sổ, có thể tương tác song song
- **C.** Sử dụng cửa sổ, menu, icon,... bàn phím, chuột
- **D.** Giao diện đơn giản, có thể tương tác song song

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Giao diện dòng lệnh (CLI) chỉ dựa trên văn bản, **đơn giản, nhẹ** và người dùng thường thực hiện các **thao tác tuần tự** qua câu lệnh. B và C là đặc trưng của giao diện đồ họa (GUI/WIMP).

---

## Câu 9
Ưu điểm chính của việc sử dụng Mô hình tăng dần (Incremental Model) là gì?

- **A.** Khách hàng có thể phản hồi trên từng bản gia tăng phần mềm
- **B.** Được sử dụng khi có nhu cầu muốn đưa sản phẩm ra thị trường một cách nhanh chóng
- **C.** Các yêu cầu có thể được thay đổi ở bất kỳ giai đoạn phát triển nào
- **D.** Dễ bảo trì hơn

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR gộp dòng A và B vào cùng mục A; đối chiếu với Câu 27 bộ `maianh-p1`, đáp án chuẩn gốc là:)* **“Được sử dụng khi có nhu cầu muốn đưa sản phẩm ra thị trường một cách nhanh chóng”** (vì sớm phát hành được phiên bản lõi có giá trị thực tế cho người dùng).

---

## Câu 10
Biểu đồ dịch chuyển trạng thái (State Transition Diagram):

- **A.** Đưa ra hình ảnh về các đối tượng dữ liệu
- **B.** Đưa ra hình ảnh chức năng biến đổi luồng dữ liệu
- **C.** Chỉ ra hình ảnh dữ liệu được biến đổi như thế nào bởi hệ thống
- **D.** Chỉ ra những tương tác của hệ thống đối với sự kiện bên ngoài

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** **State Transition Diagram** mô tả các trạng thái của hệ thống/đối tượng và cách nó chuyển trạng thái khi phản ứng trước các **sự kiện bên ngoài**. *(Phản hồi OCR có kèm: “dùng trong pha thiết kế và phát triển phần mềm”.)*

---

## Câu 11
Phát biểu nào sau đây là đúng nhất về Kỹ nghệ phần mềm (Software Engineering)?

- **A.** Làm thế nào để viết mã chính xác
- **B.** Làm thế nào để phát triển phần mềm thông qua cách tiếp cận có hệ thống
- **C.** Làm thế nào để giải quyết các yêu cầu của khách hàng
- **D.** Tất cả các tùy chọn trên

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Theo IEEE, **Software Engineering** là việc áp dụng **cách tiếp cận có hệ thống, có kỷ luật và định lượng được** vào việc phát triển, vận hành và bảo trì phần mềm. *(Trùng Câu 1 bộ `maianh-p1` có đáp án gốc là B.)*

---

## Câu 12
Cái nào trong số này không phải là một trong những ràng buộc của một dự án?

- **A.** Phạm vi
- **B.** Tài nguyên
- **C.** Đội nhóm
- **D.** Ngân sách

**Đáp án:** **C**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Các ràng buộc kinh điển của dự án (Iron Triangle + mở rộng) gồm: **Phạm vi (Scope), Thời gian/Tài nguyên (Time/Resources), Ngân sách/Chi phí (Cost/Budget)**. “Đội nhóm” là nguồn lực thực hiện chứ không phải ràng buộc cốt lõi trong câu hỏi chuẩn này. *(Trùng Câu 7 `maianh-p1`.)*

---

## Câu 13
Tính khả thi của phần mềm dựa vào các yếu tố sau:

- **A.** Nghiệp vụ và tiếp thị
- **B.** Phạm vi, ràng buộc và thị trường
- **C.** Công nghệ, tiền bạc, thời gian và tài nguyên
- **D.** Kỹ năng và năng lực của nhà phát triển

**Đáp án:** **C**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã lọc URL MS Forms thừa ở cuối phương án D bản OCR.)* Nghiên cứu khả thi (feasibility study) trong IT3180 xét 4 trụ cột: **kỹ thuật/công nghệ, tài chính (tiền bạc), lịch trình (thời gian) và nguồn lực**.

---

## Câu 14
Trong các giai đoạn phát triển phần mềm, thứ tự kiểm thử nào sau đây phù hợp nhất?

- **A.** Kiểm thử hệ thống → Kiểm thử đơn vị → Kiểm thử tích hợp
- **B.** Kiểm thử đơn vị → Kiểm thử tích hợp → Kiểm thử hệ thống
- **C.** Kiểm thử hệ thống → Kiểm thử tích hợp → Kiểm thử đơn vị
- **D.** Kiểm thử đơn vị → Kiểm thử hệ thống → Kiểm thử tích hợp

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR đọc nhầm ký tự mũi tên `→` thành số `2`.)* Thứ tự kiểm thử chuẩn từ nhỏ đến lớn (theo nhánh phải mô hình chữ V) là: **Kiểm thử đơn vị (Unit) → Kiểm thử tích hợp (Integration) → Kiểm thử hệ thống (System) → Kiểm thử chấp nhận (Acceptance)**.

---

## Câu 15
Khái niệm "Đặc tả yêu cầu", nghĩa là:

- **A.** "Yêu cầu được viết bằng ngôn ngữ tự nhiên về các dịch vụ mà hệ thống phải cung cấp."
- **B.** "Yêu cầu được viết bằng ngôn ngữ chuyên ngành để mô tả chi tiết phần mềm."
- **C.** "Yêu cầu được đặc tả bởi các biểu đồ ngữ cảnh, đồ thị và lược đồ quan hệ,..."
- **D.** "Các dịch vụ được đặc tả một cách chi tiết, chính xác để có thể dùng làm cơ sở hợp đồng giữa hai bên."

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Theo Sommerville / giáo trình IT3180: **Định nghĩa yêu cầu (Requirements definition)** viết bằng ngôn ngữ tự nhiên cho khách hàng (A), còn **Đặc tả yêu cầu (Requirements specification)** viết chi tiết, chính xác, có thể dùng làm **cơ sở hợp đồng giữa bên đặt hàng và bên phát triển** (D). *(B là đặc tả thiết kế.)*

---

## Câu 16
Phát biểu nào sau đây không liên quan đến việc áp dụng phương pháp phát triển phần mềm nhanh (Agile methodology) trong quy trình phát triển phần mềm?

- **A.** Loại bỏ việc sử dụng lập kế hoạch và kiểm tra dự án
- **B.** Chỉ những thành phần chủ chốt, quan trọng của hệ thống được phát triển
- **C.** Quy trình cho phép nhóm sắp xếp các nhiệm vụ
- **D.** Sử dụng chiến lược phát triển sản phẩm theo mô hình tăng dần

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Agile **không hề loại bỏ** việc lập kế hoạch và kiểm tra; ngược lại Agile lập kế hoạch liên tục theo từng vòng lặp ngắn (Sprint/Release planning) và kiểm thử thường xuyên. *(Trùng Câu 18 `maianh-p1`.)*

---

## Câu 17
Làm thế nào để bạn mô hình hóa tình huống sau với sơ đồ use case UML 2: “Giám đốc (director) hoặc thư ký (secretary) của ông ta được phép tạo cuộc hẹn nhưng không ai khác có thể làm điều đó.”

![Minh họa Câu 17](../diagrams/svg-ktpm-col-maianh-p1-q28-make-appointment.svg)

- **A.** Hình 1
- **B.** Hình 2
- **C.** Hình 3
- **D.** Hình 4

**Đáp án:** **B (Hình 2)**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR sinh thêm mục nhiễu `ÄA—-kem`; đã đối chiếu khớp với Câu 28 bộ `maianh-p1`.)* Ở **Hình 2**, tác nhân trừu tượng **`{abstract} staff`** kết nối với `make appointment`, và chỉ hai tác nhân cụ thể `secretary` và `director` kế thừa từ `{abstract} staff` — đảm bảo **chỉ duy nhất** hai vai trò này thực hiện được (tránh trường hợp một `staff` khác làm được như ở Hình 4).

---

## Câu 18
Phát biểu nào phù hợp với mô hình phát triển phần mềm xoắn ốc?

- **A.** Bao gồm việc đánh giá những rủi ro phần mềm trong mỗi vòng lặp
- **B.** Nhiều hỗn độn hơn với mô hình gia tăng
- **C.** Kết thúc với việc xuất xưởng sản phẩm phần mềm
- **D.** Chỉ phù hợp cho thiết kế phần cứng máy tính

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Điểm đặc trưng cốt lõi của **Spiral Model** là phân tích và kiểm soát **rủi ro phần mềm trong mỗi vòng lặp**. *(Trùng Câu 13 `q100-p1`.)*

---

## Câu 19
Trong quá trình phát triển phần mềm, giai đoạn nào có thể lặp lại nhiều lần?

- **A.** Đặc tả, thiết kế
- **B.** Đặc tả, thiết kế, kiểm định
- **C.** Đặc tả, lập trình, bảo trì
- **D.** Đặc tả, thiết kế, lập trình, kiểm định, bảo trì

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Trong các mô hình phát triển lặp và tiến hóa hiện đại, **tất cả các giai đoạn** từ đặc tả, thiết kế, lập trình, kiểm định đến bảo trì đều có thể quay lại và lặp nhiều lần để thích ứng với thay đổi.

---

## Câu 20
Đâu là giải pháp cho thiết kế cấu trúc?

- **A.** Mô hình đặc tả theo sơ đồ luồng dữ liệu
- **B.** Các thủ tục được thể hiện dưới dạng các bubbles
- **C.** Mô hình đặc tả là biểu đồ cấu trúc hiển thị phân cấp gọi và phân luồng dữ liệu đến và đi của các thủ tục
- **D.** Nhấn mạnh vào phân rã các thủ tục

**Đáp án:** **C**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Trong **thiết kế có cấu trúc (structured design)**, công cụ đặc tả chuẩn là **biểu đồ cấu trúc (Structure Chart)** biểu diễn cây phân cấp lời gọi giữa các module/thủ tục cùng luồng dữ liệu (data couple) và cờ điều khiển (control couple) đi qua giao diện. A và B thuộc phân tích có cấu trúc (DFD).

---

## Câu 21
Giai đoạn kiểm định và bảo trì chiếm khoảng bao nhiêu phần trăm (%) trong quá trình phát triển phần mềm?

- **A.** 25%
- **B.** 30%
- **C.** 35%
- **D.** 40%

**Đáp án:** **D (hoặc ≥40% theo khung phương án)**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã lọc URL MS Forms thừa ở phương án D.)* Theo các câu hỏi trắc nghiệm IT3180 kinh điển (so sánh các mức 25%–40%), giai đoạn **kiểm định/kiểm thử và bảo trì** chiếm tỷ trọng lớn nhất trong tổng chi phí/công sức (thực tế thường từ 40%–60%+ cả vòng đời), nên trong 4 lựa chọn đã cho chọn **D (40%)**.

---

## Câu 22
Yêu cầu nào là yêu cầu chức năng?

- **A.** Cảnh báo người dùng khi dung lượng trống trên đĩa còn 20%
- **B.** Thực hiện thao tác thêm, xem, xóa, sửa dữ liệu nghiệp vụ
- **C.** Cảnh báo ngày hệ thống bị sai
- **D.** Yêu cầu chỉnh lại ngày giờ hệ thống mỗi khi làm việc

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Các thao tác **CRUD (thêm, xem, xóa, sửa) dữ liệu nghiệp vụ** là ví dụ điển hình nhất của **yêu cầu chức năng (functional requirement)**.

---

## Câu 23
Trong quá trình bàn giao sản phẩm, yêu cầu về "đào tạo" nghĩa là:

- **A.** Bên trúng thầu phải hướng dẫn sử dụng phần mềm cho người sử dụng
- **B.** Bên mời thầu đã phải được đào tạo để sử dụng tốt phần mềm
- **C.** Bên mời thầu phải hướng dẫn các chức năng cụ thể về phần mềm cho bên trúng thầu
- **D.** Bên trúng thầu phải hướng dẫn các nhân viên kỹ thuật về cách vận hành phần mềm

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã lọc ký tự thừa `x` đầu câu và URL MS Forms cuối câu.)* Trong bàn giao dự án phần mềm (slide IT3180 về RFP/hồ sơ mời thầu), yêu cầu **đào tạo (training)** quy định **bên trúng thầu (nhà phát triển)** có trách nhiệm **hướng dẫn sử dụng phần mềm cho người sử dụng** của bên mời thầu. *(Lưu ý: D thiên về chuyển giao vận hành kỹ thuật / operation support.)*

---

## Câu 24
Mô hình nguyên mẫu (prototyping model) của phát triển phần mềm là:

- **A.** Một cách tiếp cận hợp lý khi các yêu cầu được xác định rõ ràng
- **B.** Một cách tiếp cận hữu ích khi khách hàng không thể xác định các yêu cầu một cách rõ ràng
- **C.** Cách tiếp cận tốt nhất để sử dụng cho các dự án có nhóm phát triển lớn
- **D.** Một mô hình rủi ro hiếm khi tạo ra một sản phẩm có ý nghĩa

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Nguyên mẫu giúp trực quan hóa nhanh ý tưởng để khách hàng phản hồi và làm rõ nhu cầu khi **yêu cầu ban đầu còn mơ hồ**. *(Trùng Câu 24 `maianh-p1` và Câu 75 `q100-p1`.)*

---

## Câu 25
Điều nào sau đây là một yêu cầu chức năng (functional requirement)?

- **A.** Khả năng bảo trì
- **B.** Tính di động
- **C.** Độ bền
- **D.** Không yêu cầu nào trong số được đề cập trên

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Khả năng bảo trì (maintainability), tính di động (portability) và độ bền/tin cậy (robustness) đều là **yêu cầu phi chức năng (NFR)**. *(Trùng Câu 9 `maianh-p1`.)*

---

## Câu 26
Phát biểu nào sau đây về biểu đồ class sau là đúng? (A ◇— B)

![Minh họa Câu 26](../diagrams/svg-ktpm-col-maianh-p2-q04-aggregation-ab.svg)

- **A.** Nếu một thể hiện của A bị xoá, thể hiện của B liên kết với A qua quan hệ này không bị ảnh hưởng
- **B.** Một chuỗi các liên kết kết tập tạo thành một đồ thị có hướng không có chu trình
- **C.** A là một phần của B
- **D.** Nếu một thể hiện của A bị xoá, thể hiện của B liên kết với A qua quan hệ này cũng bị xoá theo
- **E.** Cấu trúc các object tạo từ các quan hệ này tạo ra một cấu trúc cây
- **F.** B là một phần của A

**Đáp án:** **A, B, F**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR gộp mất các lựa chọn E/F; đối chiếu khớp Câu 4 bộ `maianh-p2`.)* Hình thoi rỗng `◇` đặt ở `A` biểu thị **Aggregation (kết tập)**: (1) **`B` là một phần của `A`**, (2) **khi xóa `A`, `B` không bị ảnh hưởng** (vòng đời độc lập), và (3) **chuỗi kết tập tạo thành DAG (đồ thị có hướng không chu trình)** chứ không bắt buộc phải là cây vì một phần có thể thuộc nhiều toàn thể (shared aggregation).

---

## Câu 27
Phát triển phần mềm Agile dựa trên:

- **A.** Phát triển gia tăng
- **B.** Phát triển lặp đi lặp lại
- **C.** Phát triển tuyến tính
- **D.** Cả phát triển tăng dần và lặp đi lặp lại

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã lọc URL MS Forms cuối câu.)* Mọi phương pháp Agile (như Scrum, XP) đều kết hợp cả **lặp (iterative)** lẫn **tăng dần (incremental)**. *(Trùng Câu 23 `maianh-p1`.)*

---

## Câu 28
Các mức đặc tả yêu cầu:

- **A.** Định ra yêu cầu, đặc tả yêu cầu, đặc tả chức năng
- **B.** Định ra yêu cầu, đặc tả yêu cầu, đặc tả thiết kế
- **C.** Đặc tả chức năng, đặc tả phần mềm, đặc tả thiết kế
- **D.** Định ra yêu cầu, đặc tả phần mềm, đặc tả thiết kế

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Theo slide IT3180 (Chương Yêu cầu phần mềm, dịch từ Sommerville), 3 mức độ chi tiết tăng dần của đặc tả là: **Định ra yêu cầu (Requirements definition)** → **Đặc tả yêu cầu (Requirements specification)** → **Đặc tả thiết kế (Software/Design specification)**.

---

## Câu 29
Có bao nhiêu giai đoạn trong phân tích yêu cầu?

- **A.** 5

**Đáp án:** **A (5 giai đoạn)**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR chỉ còn 1 phương án A kèm phản hồi giải thích của giảng viên.)* Gồm 5 giai đoạn: (1) Trước khi phân tích, (2) Phân tích yêu cầu phần mềm và thảo luận với khách hàng, (3) Mô hình hóa các yêu cầu phần mềm, (4) Đặc tả yêu cầu phần mềm, (5) Định dạng/thẩm định đặc tả yêu cầu.

---

## Câu 30
Lựa chọn một mô hình phù hợp cho 1 dự án phần mềm cần dựa trên:

- **A.** Yêu cầu
- **B.** Nhóm phát triển và người dùng
- **C.** Loại dự án và rủi ro liên quan
- **D.** Tất cả những điều đã đề cập

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Việc chọn mô hình SDLC cần cân nhắc tổng hòa cả **đặc điểm yêu cầu**, **năng lực nhóm & sự tham gia của người dùng**, cũng như **quy mô/loại dự án và mức độ rủi ro**. *(Trùng Câu 21 `maianh-p1`.)*

---

## Câu 31
Điều nào sau đây không đúng về giai đoạn đầu của dự án?

- **A.** Chi phí liên quan khi bắt đầu dự án là cao nhất
- **B.** Các bên liên quan có ảnh hưởng tối đa trong giai đoạn này
- **C.** Sự không chắc chắn cao nhất là ở giai đoạn này của dự án
- **D.** Tất cả các câu trên đều đúng

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã lọc URL MS Forms thừa ở phương án D.)* Ở đầu dự án, **mức độ bất định (uncertainty)** và **ảnh hưởng của các bên liên quan** là cao nhất, còn **chi phí thực hiện và chi phí thay đổi lại thấp nhất** (tăng vọt về sau). *(Trùng Câu 8 `maianh-p1`.)*

---

## Câu 32
Để tinh chỉnh các yêu cầu đối với phần mềm, mô hình nguyên mẫu sử dụng:

- **A.** Nhận xét (feedback)
- **B.** Kế hoạch nhanh chóng (quick plan)
- **C.** Nguyên mẫu ném (throwaway prototype)
- **D.** Thiết kế nhanh (quick design)

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR gõ “tỉnh chỉnh” → “tinh chỉnh”.)* Cốt lõi để tinh chỉnh yêu cầu trong mô hình nguyên mẫu là thu thập **phản hồi/nhận xét (feedback)** của khách hàng sau khi trải nghiệm bản mẫu. *(Trùng Câu 25 `maianh-p1`.)*

---

## Câu 33
Việc kết hợp các mã nguồn chương trình, thư viện và dữ liệu, biên dịch sau đó liên kết để tạo ra một hệ thống thực thi được là:

- **A.** Xây dựng hệ thống
- **B.** Quản lý phiên bản bàn giao
- **C.** Quản lý thay đổi
- **D.** Quản lý cấu hình

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Đó chính là định nghĩa của **System Building (xây dựng hệ thống)** trong Quản lý cấu hình phần mềm (Sommerville): biên dịch, liên kết mã nguồn, thư viện và dữ liệu thành phiên bản thực thi được.

---

## Câu 34
Mô tả nào phù hợp nhất với mô hình Agile?

- **A.** Tập trung vào xây dựng các tài liệu trong tiến trình phát triển
- **B.** Nhấn mạnh đặc điểm toán học của yêu cầu
- **C.** Công việc được thực hiện theo trình tự: lập kế hoạch cơ bản, thiết kế ngoài, thiết kế trong, thiết kế chương trình, lập trình, kiểm thử
- **D.** Dễ dàng thích nghi với các thay đổi xảy ra

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR gõ “thích nghỉ” → “thích nghi”.)* Giá trị cốt lõi của Agile là **phản hồi và thích nghi nhanh với sự thay đổi**. A/C giống Waterfall, B giống phương pháp hình thức (Formal methods).

---

## Câu 35
Yếu tố nào trong kỹ nghệ phần mềm "cung cấp sự hỗ trợ tự động hay bán tự động cho các phương pháp"?

- **A.** Công cụ
- **B.** Thủ tục
- **C.** Kỹ thuật
- **D.** Phương pháp

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Theo 3 lớp của Pressman (**Tools — Methods — Process**), **Công cụ (Tools / CASE tools)** cung cấp sự hỗ trợ tự động hoặc bán tự động cho quy trình và các phương pháp.

---

## Câu 36
Bên mời thầu yêu cầu bên dự thầu phải: “chỉ rõ phần cứng, phần mềm và các dịch vụ cụ thể cần được cung cấp.”

- **A.** Yêu cầu về kỹ thuật
- **B.** Yêu cầu về sản phẩm
- **C.** Yêu cầu về tài nguyên phải đáp ứng
- **D.** Yêu cầu về phần mềm

**Đáp án:** **C**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Trong bài giảng IT3180 về hồ sơ mời thầu (RFP), phần chỉ rõ phần cứng, phần mềm, công cụ và dịch vụ cần cung cấp được phân loại là **Yêu cầu về tài nguyên phải đáp ứng (Resource requirements)**.

---

## Câu 37
Trong quá trình phát triển phần mềm, giai đoạn kiểm định phần mềm có nghĩa là:

- **A.** Nhận biết vấn đề, bài toán thực tế, các yêu cầu mà người dùng đặt ra
- **B.** Xây dựng không gian giải pháp cho vấn đề
- **C.** Xây dựng một hệ thống thực hiện được dựa vào thiết kế
- **D.** Thẩm định lại tính đúng đắn của giải pháp theo yêu cầu ban đầu đã đặt ra

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Giai đoạn **kiểm định (validation/verification)** kiểm tra và thẩm định xem hệ thống xây dựng có đúng với yêu cầu ban đầu hay không. A là đặc tả, B là thiết kế, C là lập trình.

---

## Câu 38
Đâu là câu hỏi quan trọng nhất mà Kỹ nghệ phần mềm hướng tới trả lời?

- **A.** Làm thế nào để đảm bảo chất lượng của phần mềm mà chúng ta phát triển?
- **B.** Làm thế nào để đáp ứng nhu cầu ngày càng tăng trong khi vẫn duy trì kiểm soát ngân sách?
- **C.** Làm thế nào để tránh được sự chậm trễ về thời gian (How do we avoid disastrous time delays)?
- **D.** Làm thế nào để đảm bảo độ tin cậy của phần mềm mà chúng ta phát triển?

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Trùng Câu 2 bộ `maianh-p1` có đáp án gốc là B.)* Theo ngân hàng đề Sanfoundry/IT3180, câu hỏi trung tâm nhất mà Software Engineering hướng tới giải quyết là đáp ứng **nhu cầu phần mềm ngày càng tăng trong khi vẫn kiểm soát được chi phí/ngân sách**.

---

## Câu 39
Hai mô hình nào không cho phép xác định các yêu cầu ở giai đoạn sớm trong chu trình phát triển?

- **A.** Thác nước & RAD
- **B.** Prototyping & Spiral
- **C.** Prototyping & RAD
- **D.** Thác nước & Spiral

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** **Prototyping** và **Spiral** đều sinh ra để xử lý các dự án mà **yêu cầu chưa thể xác định đầy đủ ngay ở đầu chu trình** (làm rõ dần qua phản hồi/vòng lặp). *(Trùng Câu 20 `maianh-p1`.)*

---

## Câu 40
Trong 6 giai đoạn của thiết kế phần mềm: (1) Thiết kế kiến trúc, (2) Thiết kế cấu trúc dữ liệu, (3) Đặc tả trừu tượng, (4) Thiết kế thuật toán, (5) Thiết kế giao diện, (6) Thiết kế các thành phần. Quá trình thiết kế chi tiết được thực hiện theo thứ tự:

- **A.** 1 → 3 → 5 → 6 → 2 → 4

**Đáp án:** **1 → 3 → 5 → 6 → 2 → 4 (theo Sommerville)**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR bị mất phần danh sách 4 lựa chọn trắc nghiệm, chỉ còn 6 mục đánh số.)* Theo giáo trình **Sommerville / slide IT3180**, trình tự chuẩn 6 hoạt động thiết kế từ tổng quát đến chi tiết là: **(1) Thiết kế kiến trúc → (3) Đặc tả trừu tượng → (5) Thiết kế giao diện → (6) Thiết kế các thành phần → (2) Thiết kế cấu trúc dữ liệu → (4) Thiết kế thuật toán**.

---

## Câu 41
Điều gì kết hợp các thủ tục và công cụ để quản lý các phiên bản khác nhau của các đối tượng cấu hình được tạo ra trong quy trình phát triển phần mềm?

- **A.** Quản lý thay đổi (Change Control)
- **B.** Quản lý phiên bản (Version Control)
- **C.** SCIs
- **D.** Không có đáp án nào đúng

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** **Version Control (quản lý phiên bản)** kết hợp thủ tục và công cụ (như Git) để lưu trữ, theo dõi và khôi phục các phiên bản khác nhau của từng đối tượng cấu hình (SCI).

---

## Câu 42
Trong các tính chất sau, tính chất nào là đặc trưng của thiết kế hướng đối tượng?

- **A.** Các đối tượng liên lạc với nhau thông qua trao đổi thông báo (message passing)
- **B.** Các đối tượng độc lập với nhau và không liên lạc
- **C.** Các đối tượng liên lạc với nhau thông qua các biến dùng chung
- **D.** Các đối tượng chia sẻ với nhau thông qua trạng thái hệ thống tập trung

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Trong mô hình hướng đối tượng, các đối tượng đóng gói trạng thái nội tại và **giao tiếp với nhau bằng cách gửi/nhận thông điệp (message passing / gọi phương thức)**. C và D phá vỡ tính đóng gói (shared global state).

---

## Câu 43
Bên mời thầu yêu cầu bên dự thầu phải: "xác định chi tiết lịch trình làm việc, kế hoạch nhân sự, quản lý nhân viên". Là nội dung của:

- **A.** Yêu cầu về phần mềm
- **B.** Yêu cầu về công ty
- **C.** Yêu cầu về kế hoạch nhân sự
- **D.** Yêu cầu về quản lý

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã lọc URL MS Forms cuối câu.)* Lịch trình làm việc, kế hoạch nhân sự và cách quản lý nhân viên thuộc **Yêu cầu về quản lý (Management requirements)** trong hồ sơ mời thầu.

---

## Câu 44
Use case dưới đây được mô hình hóa theo Tiêu chuẩn UML 2. Những tổ hợp tác nhân nào giao tiếp với Use case B?

![Minh họa Câu 44](../diagrams/svg-ktpm-col-maianh-p1-q29-uc-xy-ab.svg)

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
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR làm mất danh sách đáp án; đối chiếu khớp Câu 29 bộ `maianh-p1` và Câu 13 bộ `maianh-p3`.)* `B` trực tiếp liên kết với `Y`, đồng thời kế thừa liên kết của `A` với `X`. Vì `Y` kế thừa `X` (`Y ▷ X`), vai trò `X` có thể do `X` hoặc `Y` đảm nhận (`X ∨ Y`). Vậy tổ hợp hợp lệ là **`(X ∨ Y) ∧ Y`**, tức **`X ∧ Y` (D)**, **`Y ∧ Y` (E)** và chính biểu thức **`(X ∨ Y) ∧ Y` (G)**.

---

## Câu 45
Loại mô hình nào không được có trong kiến trúc phần mềm?

- **A.** Dữ liệu
- **B.** Động
- **C.** Xử lý
- **D.** Cấu trúc

**Đáp án:** **A (Dữ liệu)**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã bỏ nhiễu OCR `E: X\`.)* Theo slide IT3180 (phân loại góc nhìn mô hình kiến trúc từ Sommerville: **Mô hình tĩnh/Cấu trúc**, **Mô hình động**, **Mô hình xử lý/tiến trình** và mô hình phân phối), “Dữ liệu” không nằm trong bộ 3 mô hình kiến trúc nêu trên.

---

## Câu 46
Biểu đồ hoạt động (Activity Network) với ước tính thời gian tính theo tuần: (a) Tính độ chùng (slack) cho mỗi hoạt động; (b) Tìm đường trọng yếu (critical path); (c) Có thêm 1 nhân viên làm BE (5→3 tuần) hoặc BC (9→6 tuần): thời gian dự án giảm bao nhiêu?

![Minh họa Câu 46](../diagrams/svg-ktpm-col-maianh-p1-q31-activity-network.svg)

- **A.** Tự luận — Xem lời giải chi tiết đầy đủ bên dưới

**Đáp án:** **Critical path: A → B → C → E (16 tuần); (c.i) giảm 0 tuần; (c.ii) giảm 2 tuần**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR chỉ giữ đoạn nháp tính toán bị cắt cụt; lời giải đầy đủ đã được tính lại chính xác theo phương pháp CPM chuẩn.)*
  - **Các đường đi từ A đến E:**
    - `A → B → E`: `3 + 5 = 8` tuần
    - `A → B → D → E`: `3 + 3 + 6 = 12` tuần
    - `A → D → E`: `8 + 6 = 14` tuần
    - **`A → B → C → E`: `3 + 9 + 4 = 16` tuần** *(dài nhất)*
  - **Thời điểm sớm nhất (EST) / muộn nhất (LST) tại các nút:** `A(0,0)`, `B(3,3)`, `C(12,12)`, `D(8,10)`, `E(16,16)`.
  - **(a) Độ chùng `Slack = LST(cuối) − EST(đầu) − thời lượng`:**
    - `AB = 0`, `BC = 0`, `CE = 0` *(trên đường găng)*
    - `AD = 10 − 0 − 8 = 2` tuần
    - `DE = 16 − 8 − 6 = 2` tuần
    - `BD = 10 − 3 − 3 = 4` tuần
    - `BE = 16 − 3 − 5 = 8` tuần
  - **(b) Đường trọng yếu (Critical Path):** **`A → B → C → E`** với tổng thời gian **16 tuần**.
  - **(c.i) Rút `BE` từ 5 → 3 tuần:** Vì `BE` không nằm trên đường găng (slack = 8 tuần), tổng thời gian dự án **giảm 0 tuần** (vẫn 16 tuần).
  - **(c.ii) Rút `BC` từ 9 → 6 tuần:** Đường `A→B→C→E` còn `3+6+4 = 13` tuần, nhưng đường **`A→D→E = 14` tuần** trở thành đường găng mới! Do đó dự án hoàn thành trong **14 tuần** → **giảm `16 − 14 = 2` tuần**.

---

## Câu 47
Đáp án nào sau đây không đại diện cho thiết kế hướng đối tượng?

- **A.** Các thủ tục trong thiết kế cấu trúc được phân rã dưới dạng các lớp và đối tượng
- **B.** Chương trình được xem như là một tập hợp các đối tượng
- **C.** Biểu diễn bằng các biểu đồ lớp cho biết một chương trình tạo ra từ những lớp nào và quan hệ giữa chúng
- **D.** Phương pháp hướng đối tượng kết hợp cả phương pháp hướng cấu trúc

**Đáp án:** **A (hoặc D — xem giải thích)**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Thiết kế hướng đối tượng (OOD) **không phải** là việc bê nguyên các thủ tục của thiết kế cấu trúc rồi bọc thành lớp/đối tượng (A — cách hiểu sai thường gặp khi chuyển từ lập trình cấu trúc sang OOP). Lưu ý thêm: phương pháp hướng đối tượng là một paradigm **độc lập** (thay vì “kết hợp” thuần túy với thiết kế cấu trúc ở D), nhưng trong câu hỏi trắc nghiệm IT3180 gốc, **A** là phát biểu sai kinh điển nhất.

---

## Câu 48
Khái niệm vòng đời phần mềm:

- **A.** Một vòng đời phần mềm là quá trình phát triển từ khi nhận dự án đến khi phần mềm bị loại bỏ
- **B.** Một vòng đời phần mềm là quá trình phát triển theo chu kỳ từ giai đoạn đặc tả đến giai đoạn bảo trì phần mềm
- **C.** Một vòng đời phần mềm là quá trình phát triển từ giai đoạn thiết kế đến bảo trì phần mềm
- **D.** Một vòng đời phần mềm là quá trình phát triển từ giai đoạn đặc tả đến kiểm định phần mềm

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Định nghĩa đầy đủ nhất là quá trình từ **lúc bắt đầu/nhận dự án** (ý tưởng, yêu cầu) trải qua phát triển, vận hành, bảo trì **cho đến khi phần mềm ngừng sử dụng/bị loại bỏ**.

---

## Câu 49
Mô hình phát triển phần mềm gia tăng (incremental model) là:

- **A.** Một cách tiếp cận hợp lý khi các yêu cầu được xác định rõ ràng
- **B.** Một cách tiếp cận tốt khi một sản phẩm cốt lõi hoạt động được yêu cầu nhanh chóng
- **C.** Cách tiếp cận tốt nhất để sử dụng cho các dự án có nhóm phát triển lớn
- **D.** Một mô hình tiến hóa không được sử dụng cho các sản phẩm thương mại

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Incremental Model giúp chuyển giao nhanh **sản phẩm cốt lõi hoạt động được** rồi mở rộng dần. *(Trùng Câu 17 `maianh-p1` và Câu 69 `q100-p1`.)*

---

## Câu 50
Các yêu cầu phần mềm nhìn từ quan điểm của người phát triển?

- **A.** Tính khả chuyển
- **B.** Khả năng bảo trì
- **C.** Tính sẵn có
- **D.** Cả tính khả chuyển và khả năng bảo trì

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã lọc URL MS Forms cuối câu.)* Từ góc nhìn **lập trình viên / kỹ sư bảo trì**, các thuộc tính chất lượng nội tại quan trọng nhất là **khả năng bảo trì (maintainability)** và **tính khả chuyển (portability)**. Tính sẵn có (availability) thiên về góc nhìn người dùng/vận hành.

---

## Câu 51
Quan hệ kết tập (aggregation) trong biểu đồ class là một trường hợp đặc biệt của:

- **A.** association
- **B.** realization
- **C.** generalization
- **D.** composition

**Đáp án:** **A (association)**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR dính cả 4 từ vào dòng A; trùng Câu 6 bộ `maianh-p2`.)* **Aggregation** là dạng đặc biệt của **Association** (thể hiện quan hệ toàn thể–bộ phận yếu), còn **Composition** mới là dạng mạnh hơn/chặt chẽ hơn của Aggregation.

---

## Câu 52
Bước nào sau đây không phải là một bước của yêu cầu kỹ thuật phần mềm?

- **A.** thiết kế
- **B.** phân tích
- **C.** tài liệu
- **D.** khơi gợi yêu cầu (elicitation)

**Đáp án:** **A (thiết kế)**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR dính cả 4 phương án vào 1 dòng và kèm URL MS Forms; trùng Câu 22 bộ `maianh-p1`.)* Kỹ nghệ yêu cầu gồm khơi gợi, phân tích, đặc tả/tài liệu hóa và thẩm định — **thiết kế (design)** là pha kế tiếp, không thuộc bước kỹ nghệ yêu cầu.

---

## Câu 53
Lý do khiến người phát triển phần mềm phải tạo nguyên mẫu:

- **A.** Tạo nguyên mẫu làm cơ sở cho việc viết đặc tả cho sản phẩm
- **B.** Tạo nguyên mẫu dùng làm bản test cho phần mềm sau này
- **C.** Tạo nguyên mẫu giúp hạ thấp chi phí sửa lỗi
- **D.** Tất cả đều đúng

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã bỏ nhiễu OCR `E: X\`.)* Trong ngân hàng đề IT3180 (cũng giống Q82 bên dưới), cả 3 lợi ích trên đều được nêu trong slide về Prototyping nên chọn **D: Tất cả đều đúng**.

---

## Câu 54
Trong yêu cầu phi chức năng, phát biểu "Yêu cầu về hệ thống được phát triển như tốc độ, bộ nhớ, độ tin cậy, tính di chuyển được, tính dùng lại được..." là:

- **A.** Yêu cầu về quá trình phát triển phần mềm
- **B.** Các yêu cầu ngoại lai
- **C.** Các yêu cầu về sản phẩm
- **D.** Yêu cầu về phương pháp lập trình

**Đáp án:** **C**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã lọc URL MS Forms cuối câu.)* Theo phân loại NFR của Sommerville (3 nhóm: **Product**, **Organizational/Process**, **External**), các tiêu chí hiệu năng (tốc độ, bộ nhớ), độ tin cậy, tính di chuyển/dùng lại là **yêu cầu về sản phẩm (Product requirements)**.

---

## Câu 55
Mật độ lỗi (defect density) dùng để đo lường:

- **A.** Chất lượng sản phẩm cuối
- **B.** Dự án phần mềm
- **C.** Quá trình sản xuất
- **D.** Chất lượng bảo trì

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** **Defect density = Số lỗi / Kích thước phần mềm (KLOC hoặc Function Points)** là độ đo định lượng trực tiếp **chất lượng của sản phẩm phần mềm** (mật độ lỗi càng thấp, chất lượng càng cao).

---

## Câu 56
Mô hình quy trình phần mềm tiến hóa kết hợp tính chất lặp đi lặp lại của nguyên mẫu với khía cạnh có kiểm soát và có hệ thống của mô hình thác nước là:

- **A.** Mô hình tạo mẫu tiến hóa
- **B.** Mô hình xoắn ốc
- **C.** Mô hình gia tăng
- **D.** Mô hình Agile

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Đây là định nghĩa nguyên văn của Pressman về **Mô hình xoắn ốc (Spiral Model)**. *(Trùng Câu 26 bộ `maianh-p1`.)*

---

## Câu 57
Trong các thành phần sau, thành phần nào không chính xác trong các giai đoạn gọi thầu: (1) Đưa thông báo mời thầu lên các phương tiện thông tin đại chúng; (2) Lập ra các yêu cầu và chọn thứ tự ưu tiên giữa chúng; (3) Lập danh mục các hạng mục và dự tính chi phí; (4) Xây dựng các yêu cầu dự thầu; (5) Nhận đơn dự thầu; (6) Đánh giá và lựa chọn đơn dự thầu; (7) Ký hợp đồng.

- **A.** 1 và 5
- **B.** 1 và 3
- **C.** 1 và 7
- **D.** 2 và 3

**Đáp án:** **D (2 và 3)**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã bỏ nhiễu OCR `E: XI`.)* Trong slide IT3180 về quy trình **gọi thầu** (bên mời thầu), các bước chuẩn là: thông báo mời thầu (1), xây dựng yêu cầu dự thầu (4), nhận đơn (5), đánh giá & lựa chọn (6), ký hợp đồng (7). Bước (2) ưu tiên yêu cầu và (3) dự toán chi tiết hạng mục là công việc **khảo sát/lập kế hoạch nội bộ** hoặc của giai đoạn trước gọi thầu/bên dự thầu.

---

## Câu 58
"Xác định yêu cầu chức năng", nghĩa là:

- **A.** Đặc tả trừu tượng các ràng buộc mà hệ thống phải tuân theo
- **B.** Đặc tả các yêu cầu của người dùng
- **C.** Đặc tả trừu tượng các dịch vụ mà hệ thống phải cung cấp
- **D.** Đặc tả trừu tượng các nhu cầu của người dùng mà hệ thống phải cung cấp

**Đáp án:** **C**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Theo slide IT3180 (Sommerville): **yêu cầu chức năng** là đặc tả trừu tượng các **dịch vụ** hệ thống phải cung cấp; còn **yêu cầu phi chức năng** là đặc tả trừu tượng các **ràng buộc** hệ thống phải tuân theo (A — xem Câu 90).

---

## Câu 59
Yêu cầu nào sau đây là yêu cầu phù hợp với mô-đun của phần mềm từ quan điểm của kỹ sư phát triển (developers)?

- **A.** Tính sẵn sàng (available)
- **B.** Khả năng kiểm tra (Testability)
- **C.** Khả năng sử dụng (Usability)
- **D.** Tính linh hoạt (Flexibility)

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Lập trình viên/tester quan tâm trực tiếp đến **Testability (khả năng kiểm thử)** của từng mô-đun; các yếu tố A, C, D hướng tới người dùng hoặc nghiệp vụ. *(Trùng Câu 10 `maianh-p1`.)*

---

## Câu 60
Câu nào giải thích đúng về mô hình thác nước?

- **A.** Việc phát triển phần mềm được thực hiện tuần tự. Kết quả của giai đoạn trước được sử dụng làm đầu vào của giai đoạn tiếp theo và không thể quay lại các giai đoạn trước
- **B.** Vòng đời phát triển là một chuỗi các giai đoạn tuyến tính, trong đó đầu ra của giai đoạn trước được sử dụng làm đầu vào của giai đoạn hiện tại và có thể quay lại các giai đoạn trước để sửa đổi hoặc sửa lỗi (nếu có)
- **C.** Vòng đời phát triển liên quan đến khách hàng để cải thiện năng suất và giảm rủi ro thay đổi

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Trùng Câu 5 bộ `maianh-p1` có đáp án gốc là **A**.)* Theo định nghĩa **mô hình thác nước cổ điển (classic/pure waterfall)**, các giai đoạn thực hiện tuần tự và **không quay ngược lại** giai đoạn trước. *(Lưu ý: mô hình thác nước có phản hồi/iterative waterfall mới cho phép quay lại như B.)*

---

## Câu 61
Trong các liệt kê sau, liệt kê nào chỉ chứa các ứng dụng hệ thống (system application)?

- **A.** Windows, Office, Unikey
- **B.** Windows, Partition Magic, BK Antivirus
- **C.** MySQL, Access, Python
- **D.** Tất cả các câu trả lời đều đúng

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Office và Unikey là phần mềm ứng dụng (application software), còn **Windows** (HĐH), **Partition Magic** (quản lý phân vùng đĩa) và **BK Antivirus** (bảo vệ hệ thống) đều là **phần mềm/ứng dụng hệ thống**. *(Trùng Câu 3 `maianh-p1`.)*

---

## Câu 62
Phát biểu nào dưới đây mô tả phù hợp nhất cho nguyên lý mở–đóng (OCP) trong các nguyên lý thiết kế cơ bản?

- **A.** Nhiều giao diện con cụ thể thì tốt hơn một giao diện lớn tổng quát
- **B.** Một mô-đun (thành phần) nên được thiết kế thuận tiện cho việc mở rộng nhưng nên đóng cho việc hiệu chỉnh
- **C.** Các lớp không được tái sử dụng cùng nhau thì không nên nhóm lại với nhau
- **D.** Các lớp con nên được thiết kế để thay thế được các lớp cha

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** **OCP (Open/Closed Principle)** trong bộ SOLID: thực thể phần mềm nên **mở cho việc mở rộng (open for extension)** và **đóng cho việc sửa đổi (closed for modification)**. A là ISP, C là CRP, D là LSP.

---

## Câu 63
Mối quan hệ thường thấy giữa độ kết dính (cohesion) và tính liên kết (coupling) là gì?

- **A.** Khi độ kết dính tăng, độ liên kết cũng tăng
- **B.** Không có mối liên quan cụ thể nào giữa độ kết dính và tính liên kết
- **C.** Khi độ kết dính tăng, độ liên kết sẽ giảm

**Đáp án:** **C**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR gộp B và C vào 1 dòng kèm ký tự rác `v⁄ý`; trùng Câu 2 bộ `maianh-p2`.)* Thiết kế tốt luôn hướng tới **High Cohesion — Low Coupling**: khi các phần tử trong module càng gắn kết đúng nhiệm vụ (cohesion tăng), nó càng ít phụ thuộc lằng nhằng vào module khác (coupling giảm).

---

## Câu 64
Lựa chọn nào sau đây là giải thích phù hợp nhất với mô hình thác nước “Waterfall Model”?

- **A.** Một sản phẩm thực nghiệm được sinh ra, và việc kiểm tra các đặc tả yêu cầu và ước lượng được thực hiện trong giai đoạn sớm
- **B.** Ứng dụng được chia ra thành các đơn vị nhỏ. Sau đó từng đơn vị trong chúng được thiết kế và lập trình tuần tự cái nọ tiếp cái kia
- **C.** Thời gian phát triển được rút ngắn bởi sự tham gia của người dùng, bằng việc phát triển với ít kỹ sư hơn và bằng việc dùng có hiệu quả các công cụ phát triển

**Đáp án:** **B (trong 3 lựa chọn OCR)**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Lưu ý: bản gốc OCR có vẻ thiếu lựa chọn D chuẩn về tuyến tính giai đoạn.)* Trong 3 phương án hiện có, A mô tả Prototyping, C mô tả RAD, nên **B** (thiết kế và lập trình **tuần tự cái nọ tiếp cái kia** — mang ý nghĩa tuần tự của Waterfall dù diễn đạt hơi gần Incremental) là phương án phù hợp nhất nếu buộc phải chọn.

---

## Câu 65
Trong các mô hình sau, mô hình nào không phải là mô hình phát triển phần mềm?

- **A.** Mô hình tuần tự tuyến tính
- **B.** Mô hình bản mẫu
- **C.** Mô hình tương tranh
- **D.** Mô hình song song

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Theo Pressman)* Linear Sequential (Waterfall), Prototyping và Concurrent Development Model đều là mô hình quy trình phần mềm chuẩn; **“Mô hình song song”** không phải tên gọi mô hình quy trình phần mềm chuẩn trong giáo trình IT3180.

---

## Câu 66
Nếu phần mềm thoả mãn yêu cầu các chức năng không gây mâu thuẫn, có nghĩa phần mềm đã đáp ứng được nguyên tắc:

- **A.** Đầy đủ
- **B.** Tráng kiện
- **C.** Hợp lý
- **D.** Không mâu thuẫn

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Nguyên tắc **nhất quán / không mâu thuẫn (consistency)** yêu cầu các đặc tả và chức năng không được xung đột logic với nhau.

---

## Câu 67
Mục đích của tham chiếu chéo những yêu cầu (ma trận truy vết) trong tài liệu thiết kế là nhằm:

- **A.** Cho phép người quản lý theo dõi năng suất của nhóm thiết kế
- **B.** Xác minh là tất cả các yêu cầu đã được xem xét trong thiết kế
- **C.** Chỉ ra chi phí kết hợp với mỗi yêu cầu
- **D.** Cung cấp cho việc thực thi tên của những nhà thiết kế cho mỗi yêu cầu

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** **Requirements Traceability Matrix (RTM)** ánh xạ hai chiều giữa yêu cầu ↔ thiết kế ↔ mã nguồn ↔ test case để **đảm bảo không bỏ sót bất kỳ yêu cầu nào** trong quá trình thiết kế và kiểm thử.

---

## Câu 68
Trong Sơ đồ Use case của UML, mối quan hệ tổng quát hóa (generalization relationship) giữa usecase A và usecase B (B is a specialization of A) có nghĩa là:

- **A.** B kế thừa tất cả các mối quan hệ từ A
- **B.** A không được trừu tượng
- **C.** B có thể được thực thi thay vì A
- **D.** A kế thừa tất cả các mối quan hệ từ B

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã lọc URL MS Forms cuối câu; trùng Câu 13 `maianh-p1`.)* Khi `B` chuyên biệt hóa `A` (`B ▷ A`), `B` **kế thừa toàn bộ hành vi và mối quan hệ (associations)** của `A`, đồng thời có thể bổ sung/ghi đè. `A` hoàn toàn có thể là `{abstract}`.

---

## Câu 69
Trong quá trình phát triển phần mềm, giai đoạn thiết kế phần mềm có nghĩa là:

- **A.** Xây dựng không gian giải pháp cho vấn đề
- **B.** Nhận biết vấn đề, bài toán thực tế, các yêu cầu mà người dùng đặt ra
- **C.** Xây dựng một hệ thống thực hiện được dựa vào thiết kế
- **D.** Thẩm định lại tính đúng đắn của giải pháp theo yêu cầu ban đầu đã đặt ra

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR tách dấu `*` thành mục A rác nên đã dọn lại đúng 4 phương án.)* **Thiết kế** là bước chuyển từ không gian bài toán (WHAT) sang **không gian giải pháp (HOW)**.

---

## Câu 70
Câu nào không phải là đặc trưng cho một sản phẩm phần mềm?

- **A.** Một phần mềm không bị hao mòn
- **B.** Phát triển một sản phẩm phần mềm rất tốn kém
- **C.** Một phần mềm nên được hỗ trợ trong suốt toàn bộ vòng đời của nó
- **D.** Các thay đổi yêu cầu không được xem xét sau khi phát hành sản phẩm phần mềm

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Phần mềm **luôn cần tiếp nhận và xử lý thay đổi yêu cầu** sau khi phát hành (thông qua bảo trì/tiến hóa). *(Trùng Câu 4 `maianh-p1`.)*

---

## Câu 71
Mô hình phát triển dựa vào thành phần (Component-based development):

- **A.** Chỉ phù hợp cho thiết kế phần cứng máy tính
- **B.** Không thể hỗ trợ phát triển những thành phần sử dụng lại
- **C.** Dựa vào những kỹ thuật hỗ trợ đối tượng
- **D.** Không định chi phí hiệu quả bằng những độ đo phần mềm có thể định lượng

**Đáp án:** **C**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Theo Pressman, mô hình **CBD (Component-Based Development)** mang nhiều đặc điểm của mô hình xoắn ốc, nhấn mạnh tái sử dụng và **dựa trên các kỹ thuật công nghệ hướng đối tượng**.

---

## Câu 72
Trong yêu cầu phi chức năng, phát biểu "Yêu cầu về các chuẩn phải tuân theo, các yêu cầu về ngôn ngữ lập trình, phương pháp thiết kế, yêu cầu về phân phát..." là:

- **A.** Các yêu cầu về sản phẩm
- **B.** Yêu cầu về phương pháp thiết kế và lập trình
- **C.** Các yêu cầu ngoại lai
- **D.** Yêu cầu về quá trình phát triển phần mềm

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Theo phân loại của Sommerville, yêu cầu về chuẩn nội bộ, ngôn ngữ lập trình, phương pháp thiết kế và quy trình bàn giao/phân phát thuộc nhóm **yêu cầu tổ chức / quá trình phát triển (Organizational / Process requirements)**.

---

## Câu 73
Các dự án phần mềm có đặc trưng nào cơ bản nhất?

- **A.** Các thành viên trong đội dự án phải có cùng ý tưởng
- **B.** Phức tạp và sản phẩm ít hữu hình
- **C.** Rất khó tiêu tiền nên thường không giải ngân được
- **D.** Người quản lý không cần chuyên môn

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Theo Brooks (*No Silver Bullet*) và slide Quản lý dự án IT3180, hai đặc trưng thách thức nhất của dự án phần mềm là **độ phức tạp cao (complexity)** và **tính vô hình/ít hữu hình (invisibility)** của sản phẩm.

---

## Câu 74
Thông tin nào sau đây có thể thêm vào các quan hệ associations trong class diagram?

- **A.** Tên của quan hệ có thể có thêm các kí hiệu chỉ phạm vi truy cập
- **B.** Multiplicity ở hai đầu của association
- **C.** Mũi tên ở một đầu để chỉ chiều của quan hệ
- **D.** Tên của quan hệ có thể có ở cả hai đầu của association

**Đáp án:** **B, C**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã lọc URL MS Forms ở cuối D; trùng Câu 5 bộ `maianh-p2`.)* Association trong UML cho phép thêm **multiplicity** ở hai đầu (B) và **mũi tên điều hướng (navigability)** ở đầu quan hệ (C). *(Lưu ý: tên **vai trò — role name** mới đặt ở hai đầu kèm phạm vi truy cập; còn **tên quan hệ — association name** chỉ đặt ở giữa đường nối.)*

---

## Câu 75
Trong thiết kế hướng đối tượng, phát biểu nào sau đây không thể hiện sự liên kết (coupling) giữa hai class A và B?

- **A.** A là lớp con của B
- **B.** Phương thức của A có tham số tham chiếu tới B
- **C.** A có một thuộc tính tham chiếu tới B
- **D.** A có gọi tới một phương thức của B thông qua một biến cục bộ tham chiếu tới B
- **E.** Không lựa chọn nào đúng

**Đáp án:** **E**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR còn dính chữ “v⁄ Đúng” cạnh E; trùng Câu 1 bộ `maianh-p2`.)* Cả 4 cách A (kế thừa), B (tham số), C (thuộc tính) và D (biến cục bộ) đều tạo ra **sự phụ thuộc/liên kết (coupling)** từ A sang B.

---

## Câu 76
Trong DFDs, các tương tác giữa người dùng với hệ thống được biểu thị bằng:

- **A.** Khoanh tròn
- **B.** Mũi tên
- **C.** Hình chữ nhật
- **D.** Tam giác

**Đáp án:** **A (hoặc xem lưu ý đề gốc)**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Trùng Câu 14 bộ `maianh-p1`, nơi đáp án gốc MS Forms chấm là **A: Khoanh tròn**.)* Lưu ý học thuật chuẩn: trong DFD, người dùng/tác nhân ngoài là **hình chữ nhật**, luồng dữ liệu/tương tác là **mũi tên**, còn **hình tròn/oval** là tiến trình xử lý (process). Ở đây cần ghi nhớ đáp án khóa gốc IT3180 là **A** khi gặp lại đúng câu hỏi này.

---

## Câu 77
Trong thiết kế phần mềm, giai đoạn thiết kế kiến trúc là:

- **A.** Các kiến trúc dữ liệu được dùng trong việc thực hiện hệ thống được thiết kế chi tiết và đặc tả
- **B.** Các hệ con tạo nên hệ tổng thể và các quan hệ của chúng được minh định và ghi thành tài liệu
- **C.** Các dịch vụ cung cấp bởi một hệ con được phân chia qua các thành phần của hệ con đó
- **D.** Đối với các hệ con, đặc tả các dịch vụ mà nó phải cung cấp và các ràng buộc mà nó phải tuân

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Câu hỏi trùng lặp với **Câu 2** ở trên: thiết kế kiến trúc xác định các hệ con (subsystems) và mối quan hệ giữa chúng.

---

## Câu 78
Khái niệm "Đặc tả thiết kế", nghĩa là:

- **A.** "Yêu cầu được đặc tả bởi các biểu đồ ngữ cảnh, đồ thị và lược đồ quan hệ,..."
- **B.** "Yêu cầu được viết bằng ngôn ngữ chuyên ngành để mô tả chi tiết phần mềm."
- **C.** "Các dịch vụ được đặc tả một cách chi tiết, chính xác để có thể dùng làm cơ sở hợp đồng giữa hai bên."
- **D.** "Yêu cầu được viết bằng ngôn ngữ tự nhiên về các dịch vụ mà hệ thống phải cung cấp."

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Theo Sommerville/IT3180: **Định nghĩa yêu cầu** = ngôn ngữ tự nhiên (D); **Đặc tả yêu cầu** = hợp đồng chi tiết hai bên (C); **Đặc tả thiết kế / phần mềm** = mô tả chi tiết phần mềm bằng thuật ngữ chuyên ngành phục vụ cài đặt (B).

---

## Câu 79
Hệ thống phần mềm phải tuân thủ các ràng buộc về: thời gian, tốc độ xử lý... là yêu cầu:

- **A.** Phi chức năng
- **B.** Chức năng
- **C.** Chức năng và phi chức năng
- **D.** Hệ thống phần cứng

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR bị mất 2 chữ “lý...”.)* Thời gian phản hồi, tốc độ xử lý, dung lượng bộ nhớ... là các **yêu cầu phi chức năng (NFR)** về hiệu năng.

---

## Câu 80
Trong Sơ đồ Usecase của UML, một usecase A bao gồm (includes) một usecase B có nghĩa là:

- **A.** B không thể được thực hiện mà không có A
- **B.** Hành vi của B luôn phải được chèn vào hành vi của A
- **C.** Hành vi của A luôn phải được chèn vào hành vi của B
- **D.** B được thực hiện đầu tiên sau đó A được thực hiện

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Trùng Câu 12 bộ `maianh-p1`.)* Quan hệ **`A ──<<include>>──> B`** nghĩa là mỗi khi `A` thực thi thì hành vi của `B` **luôn bắt buộc được chèn vào** `A`. `B` vẫn có thể được thực thi độc lập hoặc được include bởi use case khác nên A sai.

---

## Câu 81
Trong quá trình phát triển phần mềm, giai đoạn lập trình phần mềm có nghĩa là:

- **A.** Nhận biết vấn đề, bài toán thực tế, các yêu cầu mà người dùng đặt ra
- **B.** Xây dựng một hệ thống thực hiện được dựa vào thiết kế
- **C.** Xây dựng không gian giải pháp cho vấn đề
- **D.** Thẩm định lại tính đúng đắn của giải pháp theo yêu cầu ban đầu đã đặt ra

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** **Lập trình / hiện thực hóa (implementation/coding)** chuyển bản thiết kế thành **hệ thống phần mềm thực thi được**.

---

## Câu 82
Lý do khiến nhóm phát triển phần mềm nên tạo nguyên mẫu (prototype)?

- **A.** Tạo nguyên mẫu dùng làm bản kiểm thử cho phần mềm sau này
- **B.** Tạo nguyên mẫu làm cơ sở cho việc viết đặc tả cho sản phẩm
- **C.** Tạo nguyên mẫu giúp hạ thấp chi phí sửa lỗi
- **D.** Tất cả các phương án đều đúng

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR tách dấu `*` thành mục A rác nên đã dọn lại đúng 4 phương án; tương tự Câu 53.)* Cả 3 lợi ích đều đúng theo đáp án chuẩn ngân hàng câu hỏi IT3180.

---

## Câu 83
Đâu là các loại yêu cầu phần mềm?

- **A.** Tính sẵn có
- **B.** Độ tin cậy
- **C.** Tính khả dụng
- **D.** Tất cả các đáp án trên

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Tính sẵn có (availability), độ tin cậy (reliability) và tính khả dụng/dễ sử dụng (usability) đều là các yêu cầu chất lượng (phi chức năng) của phần mềm.

---

## Câu 84
Tạo nguyên mẫu giúp cho chi phí sửa lỗi giảm xuống, vì:

- **A.** Nếu có bản nguyên mẫu, thì phần mềm không cần phải bảo trì
- **B.** Nếu khách hàng chấp nhận nguyên mẫu, thì khách hàng cũng chấp nhận phần mềm chính thức. Nên không mất chi phí sửa lỗi
- **C.** Tạo nguyên mẫu cho phép phát hiện sớm các lỗi, giúp cho việc sửa chữa diễn ra vào thời kỳ đầu của quá trình phát triển phần mềm. Vì vậy chi phí bảo trì giảm
- **D.** Tạo nguyên mẫu dùng làm tài liệu cho người sử dụng, vì vậy không tốn kém tiền đào tạo

**Đáp án:** **C**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR gộp dòng A và B.)* Sửa lỗi hiểu nhầm yêu cầu càng sớm thì chi phí càng rẻ hơn nhiều lần so với sửa sau khi lập trình xong hay sau khi triển khai.

---

## Câu 85
Khái niệm "Định ra yêu cầu", nghĩa là:

- **A.** "Các dịch vụ được đặc tả bằng ngôn ngữ tự nhiên, có thể dùng làm cơ sở hợp đồng giữa hai bên."
- **B.** "Yêu cầu được viết bằng ngôn ngữ chuyên ngành để mô tả chi tiết phần mềm."
- **C.** "Yêu cầu được đặc tả bởi các biểu đồ ngữ cảnh, đồ thị và lược đồ quan hệ,..."
- **D.** "Yêu cầu được viết bằng ngôn ngữ tự nhiên về các dịch vụ mà hệ thống phải cung cấp."

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Theo Sommerville / IT3180, **Định ra yêu cầu (Requirements definition)** là phát biểu bằng **ngôn ngữ tự nhiên** (kèm sơ đồ đơn giản) về các dịch vụ hệ thống phải cung cấp và các ràng buộc vận hành, dành cho khách hàng/quản lý đọc.

---

## Câu 86
Bước đầu tiên của phân tích yêu cầu là gì?

- **A.** Xác định bên liên quan
- **B.** Liệt kê các yêu cầu
- **C.** Thu thập yêu cầu
- **D.** Tất cả những điều đã đề cập

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã lọc URL MS Forms cuối câu; trùng Câu 11 bộ `maianh-p1`.)* Trước khi đi thu thập hay liệt kê yêu cầu, ta phải **xác định rõ các bên liên quan (stakeholders)** để biết hỏi ai và ai bị ảnh hưởng bởi hệ thống.

---

## Câu 87
Thiết kế phần mềm là:

- **A.** Một hoạt động phải chịu các ràng buộc
- **B.** Chỉ định bản chất và thành phần của sản phẩm phần mềm
- **C.** Đáp ứng nhu cầu và mong đợi của khách hàng
- **D.** Tất cả những đáp án trên

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Cả 3 phát biểu đều mô tả đúng bản chất của hoạt động thiết kế phần mềm (chịu ràng buộc kỹ thuật/chi phí, xác định cấu trúc thành phần, và thỏa mãn nhu cầu khách hàng).

---

## Câu 88
Trong chất lượng thiết kế phần mềm, độ đo "sự kết dính" (cohesion) là gì?

- **A.** Độ đo về tính khớp lại với nhau của các phần trong mô đun đó
- **B.** Độ ghép nối với nhau giữa các đơn vị hay mô đun của hệ thống
- **C.** Các phần tử trong mô đun được ghép lại trong một dãy điều khiển

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR chèn nhầm phần “Phản hồi: Gắn kết đề cập đến mức độ mà các phần tử của một mô-đun thuộc về nhau…” làm phương án B.)* **Cohesion** đo mức độ các thành phần **bên trong cùng một module** khớp/liên quan chặt chẽ với nhau. B (gốc C) là coupling.

---

## Câu 89
Đáp án nào trong các đáp án sau không phải là một nhiệm vụ của quản lý cấu hình phần mềm?

- **A.** Xác định các thành phần cấu hình
- **B.** Quản lý rủi ro
- **C.** Quản lý phiên bản bàn giao
- **D.** Quản lý nhánh phát triển

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Trùng Câu 32 `q100-p1`.)* **Quản lý rủi ro (Risk management)** thuộc Quản lý dự án (Project Management), không phải nhiệm vụ của Quản lý cấu hình phần mềm (SCM).

---

## Câu 90
"Xác định yêu cầu phi chức năng", nghĩa là:

- **A.** Đặc tả các yêu cầu của người dùng
- **B.** Đặc tả trừu tượng các nhu cầu của người dùng mà hệ thống phải cung cấp
- **C.** Đặc tả trừu tượng các dịch vụ mà hệ thống phải cung cấp
- **D.** Đặc tả trừu tượng các ràng buộc mà hệ thống phải tuân theo

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** **Yêu cầu phi chức năng (NFR)** định nghĩa các **ràng buộc, tiêu chí chất lượng** (hiệu năng, bảo mật, chuẩn tuân thủ, nền tảng...) mà hệ thống phải tuân theo. C là yêu cầu chức năng.

---

## Câu 91
Phát biểu nào là phù hợp nhất cho usecases?

- **A.** Nguyên mẫu được phát triển để xác định yêu cầu tốt hơn
- **B.** Tập hợp các kịch bản mô tả việc sử dụng hệ thống dưới góc nhìn của tác nhân
- **C.** Mô tả sự biến đổi trạng thái của hệ thống
- **D.** Mô tả về môi trường kĩ thuật của hệ thống

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** Định nghĩa chuẩn của **Use Case** là tập hợp các kịch bản (luồng chính + luồng thay thế) mô tả tương tác sử dụng hệ thống từ **góc nhìn của tác nhân (actor)**.

---

## Câu 92
Điều gì trong các điều sau là phát biểu không đúng về thiết kế cấu trúc?

- **A.** Thiết kế cấu trúc tập trung vào việc phân rã các thủ tục
- **B.** Ưu điểm là biểu diễn được luồng dữ liệu
- **C.** Thiết kế cấu trúc tuân theo biểu đồ cấu trúc
- **D.** Không có đáp án nào sai

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã lọc URL MS Forms cuối câu.)* Cả A (phân rã chức năng/thủ tục), B (kết hợp tốt với DFD biểu diễn luồng dữ liệu) và C (dùng biểu đồ cấu trúc — Structure Chart) đều là các đặc trưng đúng của thiết kế có cấu trúc.

---

## Câu 93
Một node trên biểu đồ deployment có thể là những lựa chọn nào sau đây?

- **A.** Thiết bị (device)
- **B.** Môi trường thực thi
- **C.** Máy tính
- **D.** Các tệp mã máy (binary files)
- **E.** Không lựa chọn nào đúng cả

**Đáp án:** **A, B, C**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Trùng Câu 3 bộ `maianh-p2`.)* Trong UML Deployment Diagram, **Node** có 2 dạng chính: **Device** (thiết bị phần cứng, máy tính — A, C) và **Execution Environment** (môi trường thực thi như JVM, Docker, Web Server — B). Các tệp mã máy (D) là **Artifact**, không phải Node.

---

## Câu 94
Có thể chọn mô hình nào nếu người dùng tham gia vào tất cả các giai đoạn của SDLC?

- **A.** Mô hình thác nước
- **B.** Mô hình nguyên mẫu
- **C.** Mô hình gia tăng
- **D.** Cả mô hình nguyên mẫu và gia tăng

**Đáp án:** **B**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Trùng Câu 16 bộ `maianh-p1` có đáp án gốc là **B**.)* Trong **Mô hình nguyên mẫu (Prototyping Model)**, người dùng tham gia xuyên suốt để dùng thử và phản hồi tinh chỉnh mẫu thử qua từng giai đoạn. *(Lưu ý: thực tế Incremental cũng nhận phản hồi ở mỗi bản tăng dần, nhưng theo đáp án khóa gốc `maianh-p1` là B.)*

---

## Câu 95
Thành phần của một kế hoạch quản lý cấu hình cho phép thiết lập phạm vi và hướng dẫn cho phiên bản hiện tại của phần mềm?

- **A.** Phạm vi (Scope of Software)
- **B.** Tài liệu tham chiếu (References)
- **C.** Thành phần cấu hình (Configuration Item)
- **D.** Cấu hình cơ bản (Baseline)

**Đáp án:** **A**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Bản gốc OCR gộp B và C vào 1 dòng.)* Phần **Scope (Phạm vi)** trong kế hoạch quản lý cấu hình (SCMP) thiết lập ranh giới, mục tiêu và hướng dẫn áp dụng cho phiên bản hiện tại của phần mềm.

---

## Câu 96
Trong các lựa chọn dưới đây, đâu là các phần trong báo cáo khả thi?

- **A.** Tính khả thi về kỹ thuật
- **B.** Nền kinh tế khả thi (khả thi tài chính)
- **C.** Khả năng hoạt động (khả thi vận hành)
- **D.** Tất cả những thứ ở đây

**Đáp án:** **D**  
**Nguồn đáp án:** Lời giải AI (bản gốc OCR không kèm đáp án)  
**Giải thích chi tiết:** *(Đã lọc rác OCR chân trang MS Forms ở E/F: “Quay lại trang cảm ơn”, “Nội dung này được tạo bởi...”.)* Báo cáo nghiên cứu khả thi luôn đánh giá đầy đủ cả 3 khía cạnh: **kỹ thuật (technical), kinh tế (economic) và vận hành (operational)**. *(Trùng Câu 15 `maianh-p1`.)*

---
