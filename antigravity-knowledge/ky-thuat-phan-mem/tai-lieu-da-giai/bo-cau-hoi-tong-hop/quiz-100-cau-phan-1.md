# Quiz 100 Câu Tổng Hợp — Phần 1 (100 câu)

> **Môn học:** Kỹ thuật phần mềm (IT3180 — HUST)  
> **Nguồn:** Bộ câu hỏi MS Forms (`q100-p1`) — **99/100 câu có đáp án chính thức từ tài liệu gốc**, **1/100 câu (Q59) bổ sung lời giải AI** (thiếu ảnh 4 phương án trong PDF trích xuất).  
> **Tổng số câu:** 100/100 câu đã có đáp án và **giải thích chi tiết bằng tiếng Việt**.
> **Ghi chú biên tập:** Các phương án bị ngắt dòng trong bản xuất PDF MS Forms (gây ra cặp đáp án như `D, E`, `G, H` trong JSON gốc) đã được ghép nối gọn lại thành câu trọn vẹn và ghi chú minh bạch ở từng câu.

---

## Câu 1
Đâu là ưu điểm của mô hình chữ V?

- **A.** Tất cả các lựa chọn khác đều sai
- **B.** Công việc đều có mức độ quan trọng như nhau
- **C.** Công việc liên quan chặt chẽ với nhau
- **D.** Công việc được kiểm tra ở mỗi giai đoạn

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Mô hình chữ V (V-Model) mở rộng mô hình thác nước bằng cách gắn mỗi giai đoạn phát triển ở nhánh trái với một giai đoạn kiểm thử tương ứng ở nhánh phải (Yêu cầu ↔ Kiểm thử chấp nhận, Kiến trúc ↔ Kiểm thử hệ thống, Thiết kế chi tiết ↔ Kiểm thử tích hợp, Mã hóa ↔ Kiểm thử đơn vị). Nhờ vậy kế hoạch kiểm thử được chuẩn bị sớm và sản phẩm công việc được kiểm tra/xác minh ở mỗi giai đoạn, giúp phát hiện lỗi sớm hơn.

---

## Câu 2
Mô hình xoắn ốc WINWIN khác với mô hình xoắn ốc như thế nào?

- **A.** Nó xác định các nhiệm vụ cần thiết để đánh giá cả rủi ro quản lý và kỹ thuật
- **B.** Nó xác định các nhiệm vụ cần thiết để kiểm tra, cài đặt, xây dựng và cung cấp hỗ trợ người dùng
- **C.** Khi bắt đầu mỗi lần vượt qua vòng xoắn ốc, nó xác định một tập hợp các hoạt động liên quan đến đàm phán
- **D.** Nó xác định các nhiệm vụ cần thiết để xác định các mốc thời gian, tài nguyên và các thông tin liên quan đến dự án khác

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Theo Boehm, mô hình xoắn ốc WINWIN mở rộng mô hình xoắn ốc cổ điển bằng cách bổ sung **tập hợp hoạt động đàm phán (negotiation)** ở đầu mỗi vòng lặp để các bên liên quan (khách hàng và nhóm phát triển) cùng thống nhất điều kiện “cùng thắng” (win-win): khách hàng nhận được hệ thống đúng yêu cầu với chi phí/thời gian hợp lý, còn đội phát triển có mục tiêu và ràng buộc khả thi. *(Ghi chú: trong bản gốc PDF, đáp án này tách dòng nên khóa JSON ghi `D, E`.)*

---

## Câu 3
Lựa chọn nào không phải là quy tắc được chú trọng khi thiết kế giao diện người dùng?

- **A.** Giao diện cần nhất quán
- **B.** Đặt người dùng làm trung tâm
- **C.** Cung cấp khả năng tương tác đa dạng cho người dùng
- **D.** Giảm tải bộ nhớ cho người dùng

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Theo 3 nguyên tắc vàng (Golden Rules) của Theo Mandel trong thiết kế UI (IT3180): (1) Đặt người dùng vào vị trí kiểm soát / lấy người dùng làm trung tâm, (2) Giảm tải trí nhớ cho người dùng, (3) Làm cho giao diện nhất quán. “Cung cấp khả năng tương tác đa dạng” (nhiều cách làm khác nhau không cần thiết) không phải là quy tắc cốt lõi mà đôi khi còn làm tăng độ phức tạp và giảm tính nhất quán. *(Bản gốc có lỗi đánh máy “khả tăng” → “khả năng”.)*

---

## Câu 4
Phát biểu nào sau đây là không đúng khi nói đến kỹ nghệ yêu cầu phần mềm?

- **A.** Yêu cầu phải luôn thống nhất
- **B.** Yêu cầu rất dễ bị thay đổi
- **C.** Yêu cầu rất khó phát hiện
- **D.** Yêu cầu luôn được biết một cách chính xác

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Trong thực tế công nghệ phần mềm, yêu cầu hầu như **không bao giờ** được biết đầy đủ và chính xác ngay từ đầu: khách hàng thường chưa hình dung hết hệ thống, các bên liên quan có góc nhìn khác nhau và yêu cầu liên tục thay đổi theo nghiệp vụ.

---

## Câu 5
Trong biểu đồ usecase, một tác nhân đại diện cho:

- **A.** Cùng một người dùng thực hiện nhiều hành động khác nhau
- **B.** Một hệ thống vật lý hoặc một thiết bị phần cứng cùng với các giao diện của nó
- **C.** Một vai trò là một người, một thiết bị phần cứng hoặc hệ thống khác
- **D.** Một người dùng, khách hàng và không quan tâm đến vai trò của họ

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Trong UML Use Case Diagram, **Actor (tác nhân)** đại diện cho một **vai trò (role)** bên ngoài hệ thống tương tác với hệ thống — có thể là con người, thiết bị phần cứng, hoặc một hệ thống phần mềm khác. Một người dùng thực tế có thể đóng nhiều vai trò (nhiều Actor) khác nhau.

---

## Câu 6
Hình sau thuộc loại biểu đồ nào trong UML?

![Minh họa Câu 6](../diagrams/svg-ktpm-col-q100-p1-q006-state-machine.svg)

- **A.** Activity Diagram
- **B.** Class Diagram
- **C.** Object Diagram
- **D.** State Machine Diagram

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Biểu đồ gồm **Initial state** (chấm tròn đặc), các **State** (hình chữ nhật bo góc: `Dialing`, `Calling`, `CallReceived`, `InTalk`, `CallTerminated`), các **Transition** gắn sự kiện (`dial`, `receiveCall`, `chat`, `hangUp`) và **Final state** (chấm tròn đặc có vòng ngoài). Đây là **State Machine Diagram** (biểu đồ trạng thái) mô tả vòng đời trạng thái của một cuộc gọi.

---

## Câu 7
Đâu là quy trình đúng của mô hình xoắn ốc (spiral)?

- **A.** Lập kế hoạch phát triển, Kỹ nghệ, Phân tích rủi ro, Xây dựng & Xuất xưởng, Đánh giá, Giao tiếp khách hàng
- **B.** Kỹ nghệ, Lập kế hoạch phát triển, Phân tích rủi ro, Đánh giá, Xây dựng & Xuất xưởng, Giao tiếp khách hàng
- **C.** Phân tích rủi ro, Giao tiếp khách hàng, Lập kế hoạch phát triển, Kỹ nghệ, Xây dựng & Xuất xưởng, Đánh giá
- **D.** Giao tiếp khách hàng, Lập kế hoạch phát triển, Phân tích rủi ro, Kỹ nghệ, Xây dựng & Xuất xưởng, Đánh giá

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Chu trình chuẩn 6 vùng nhiệm vụ của mô hình xoắn ốc (theo Pressman) bắt đầu theo chiều kim đồng hồ từ **Giao tiếp khách hàng** (xác định mục tiêu/yêu cầu) → **Lập kế hoạch phát triển** → **Phân tích rủi ro** → **Kỹ nghệ** (thiết kế/phát triển) → **Xây dựng & Xuất xưởng** (kiểm thử/triển khai) → **Đánh giá của khách hàng**. *(Trong bản gốc PDF, phương án đúng tách 2 dòng nên JSON ghi `G, H`.)*

---

## Câu 8
Những lựa chọn nào sau đây là phát biểu thích hợp trong một tài liệu đặc tả yêu cầu?

- **A.** Chương trình sẽ không có bất kỳ lỗi nào
- **B.** Nhiều người dùng sẽ có thể đăng nhập mà không gặp xung đột hoặc thời gian tải chậm
- **C.** Nếu hệ thống gặp phải một vấn đề nghiêm trọng, nó sẽ lưu trạng thái và khởi động lại
- **D.** Hệ thống sẽ ngắt kết nối và trừng phạt người dùng nếu họ nhập giá trị không hợp lệ vào bất kỳ phần nào

**Đáp án:** **B, C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** A sai vì “không có bất kỳ lỗi nào” là bất khả thi/không thể kiểm chứng. D sai vì “trừng phạt người dùng” là mơ hồ, không phù hợp đặc tả chuyên nghiệp. B mô tả yêu cầu phi chức năng về đồng thời/hiệu năng khi đăng nhập (tuy thực tế nên định lượng thêm số người dùng và độ trễ), và C mô tả rõ ràng hành vi chịu lỗi/khôi phục khi gặp sự cố nghiêm trọng.

---

## Câu 9
Hình sau thuộc loại biểu đồ nào trong UML?

![Minh họa Câu 9](../diagrams/svg-ktpm-col-q100-p1-q009-class-diagram.svg)

- **A.** Object Diagram
- **B.** Class Diagram
- **C.** Deployment Diagram
- **D.** Component Diagram

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Biểu đồ gồm các hộp **Class** chia 3 ngăn (tên lớp, thuộc tính có kiểu dữ liệu, phương thức) như `Customer`, `CorporateCustomer`, `PersonalCustomer`, `Order`, `OrderLine`, `Product`, cùng các quan hệ **Generalization** (tam giác rỗng) và **Association** có bội số (`1`, `*`, `0..*`). Đây là **Class Diagram** (biểu đồ lớp).

---

## Câu 10
Theo Tuyên ngôn Agile, cách truyền đạt thông tin hiệu quả nhất là:

- **A.** Qua tin nhắn riêng
- **B.** Thông qua các cuộc họp công cộng
- **C.** Thông qua email an toàn
- **D.** Thông qua các cuộc trò chuyện trực tiếp

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Nguyên tắc thứ 6 trong 12 nguyên tắc của Tuyên ngôn Agile khẳng định: *“Phương pháp truyền đạt thông tin hiệu quả và hữu hiệu nhất đến nhóm phát triển và trong nội bộ nhóm là **trò chuyện trực tiếp mặt đối mặt (face-to-face conversation)**”*.

---

## Câu 11
Lệnh để xem phiên bản Git đã cài đặt là gì?

- **A.** git --version
- **B.** gitVersion
- **C.** getGitVersion
- **D.** git help version

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Trong CLI của Git, lệnh chuẩn để kiểm tra phiên bản Git đã cài đặt trên máy là `git --version` (hoặc `git -v` trên các bản Git mới). Các cú pháp `gitVersion`, `getGitVersion`, `git help version` không hợp lệ.

---

## Câu 12
Hình sau thuộc loại biểu đồ nào trong UML?

- **A.** Deployment Diagram
- **B.** Activity Diagram
- **C.** Class Diagram
- **D.** Package Diagram

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** *(Lưu ý: ảnh minh họa gốc của câu này không được tách ra trong `assets.json`.)* Theo đáp án gốc từ MS Forms, đây là **Activity Diagram** (biểu đồ hoạt động — thường nhận biết qua các hình chữ nhật bo góc hành động, hình thoi rẽ nhánh/decision, thanh đồng bộ fork/join, nút bắt đầu và nút kết thúc).

---

## Câu 13
Mô hình phát triển phần mềm xoắn ốc có đặc điểm là?

- **A.** Bao gồm việc đánh giá những rủi ro phần mềm trong mỗi vòng lặp
- **B.** Kết thúc với việc xuất xưởng sản phẩm phần mềm
- **C.** Nhiều hỗn độn hơn với mô hình gia tăng
- **D.** Tất cả các lựa chọn còn lại

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Đặc trưng nổi bật nhất phân biệt **Spiral Model (mô hình xoắn ốc)** với các mô hình tiến hóa khác là **phân tích và quản lý rủi ro trong từng vòng lặp**. B sai vì mô hình xoắn ốc không dừng lại khi xuất xưởng lần đầu mà còn lặp lại để tiến hóa/bảo trì; C sai vì mô hình xoắn ốc rất có cấu trúc và kiểm soát.

---

## Câu 14
Hoàn chỉnh phát biểu sau: "...... là cách biểu diễn tốt để mô tả hành vi của một số đối tượng. Nó rất tốt để mô tả hành vi liên quan đến một số đối tượng hợp tác với nhau không cần biểu diễn rõ trình tự thời gian"

- **A.** Biểu đồ trình tự (sequence diagram)
- **B.** Biểu đồ trạng thái (state diagram)
- **C.** Biểu đồ giao tiếp (communication diagram)
- **D.** Biểu đồ hoạt động (activity diagram)

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Trong UML, **Communication Diagram** (trước đây gọi là Collaboration Diagram) tập trung nhấn mạnh **cấu trúc liên kết và sự cộng tác giữa các đối tượng** thay vì trục thời gian rõ ràng như Sequence Diagram. Các thông điệp được đánh số thứ tự (1, 1.1, 2...) trên các đường liên kết.

---

## Câu 15
Loại mô hình nào được tạo ra trong phân tích yêu cầu phần mềm?

- **A.** Giải thuật và cấu trúc dữ liệu
- **B.** Kiến trúc và cấu trúc
- **C.** Tính tin cậy và tính sử dụng
- **D.** Chức năng và hành vi

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Trong pha **phân tích yêu cầu (requirements analysis)**, kỹ sư tập trung trả lời “Hệ thống làm gì?” (WHAT) thông qua **mô hình chức năng (functional)** và **mô hình hành vi (behavioral)** cùng mô hình dữ liệu. Giải thuật, cấu trúc dữ liệu chi tiết và kiến trúc thuộc pha **thiết kế (design)**.

---

## Câu 16
Lựa chọn nào sau đây là một trong những cơ hội để kiểm tra và thích ứng trong phương pháp Scrum?

- **A.** Cuộc họp đánh giá vận tốc
- **B.** Cuộc họp rủi ro Sprint
- **C.** Cuộc họp lập kế hoạch hồi cứu
- **D.** Cuộc họp đứng hàng ngày

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Theo Scrum Guide, 4 sự kiện chính thức để **thanh tra và thích nghi (inspect and adapt)** trong Sprint là: Sprint Planning, **Daily Scrum (họp đứng hàng ngày)**, Sprint Review và Sprint Retrospective. Các tên gọi ở A, B, C không phải sự kiện chuẩn của Scrum.

---

## Câu 17
Tính gắn kết (cohesion) là một chỉ số chất lượng để đánh giá thiết kế một module?

- **A.** Tập trung vào một nhiệm vụ đơn nhất
- **B.** Được kết nối với các module khác và thế giới bên ngoài
- **C.** Có thể được viết gọn hơn
- **D.** Hoàn thành chức năng của nó một cách kịp thời

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Cohesion (độ gắn kết/kết dính)** đo mức độ mà các phần tử bên trong **cùng một module** liên quan chặt chẽ và tập trung vào **một nhiệm vụ duy nhất (single responsibility)**. High cohesion giúp module dễ hiểu, dễ bảo trì và dễ tái sử dụng. B là định nghĩa của coupling.

---

## Câu 18
Đối với các nhóm Agile, thước đo tiến độ chính là:

- **A.** Biểu đồ Burndown
- **B.** Bảng Kanban
- **C.** Phần mềm làm việc
- **D.** Sự hài lòng của khách hàng

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Nguyên tắc thứ 7 của Tuyên ngôn Agile nêu rõ: *“**Phần mềm chạy được (working software)** là thước đo chính của tiến độ.”* Biểu đồ Burndown và bảng Kanban chỉ là công cụ theo dõi trực quan.

---

## Câu 19
Điều nào sau đây là lý do để thực hiện xét duyệt mã (code review)?

- **A.** Mã có dễ hiểu không?
- **B.** Đánh giá lập trình viên để thăng chức
- **C.** Huấn luyện thành viên mới
- **D.** Sản xuất các trường hợp kiểm thử mới

**Đáp án:** **A, C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Mục tiêu chính của **code review** là nâng cao chất lượng mã (kiểm tra tính đúng đắn, dễ đọc/dễ hiểu, tuân thủ coding convention), phát hiện lỗi sớm và **chia sẻ tri thức / huấn luyện (mentor) thành viên mới**. Code review không dùng làm thước đo thăng chức cá nhân (tránh tạo tâm lý phòng thủ).

---

## Câu 20
Cách viết chú thích nào sau đây là phù hợp?

- **A.** Chú thích cho từng câu lệnh đơn trong chương trình
- **B.** Chú thích mô tả phân công nhiệm vụ của người lập trình viên
- **C.** Chú thích ở đầu các module / hàm, mô tả mục đích, chức năng của module, tham số, giá trị trả về
- **D.** Chú thích cho tất cả các biến khai báo trong chương trình

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Chú thích tốt cần giải thích **“tại sao” (why)** và hợp đồng giao diện ở đầu module/hàm (mục đích, tham số đầu vào, giá trị trả về, ngoại lệ/điều kiện biên). Việc chú thích từng dòng lệnh hay mọi biến hiển nhiên gây nhiễu và dễ lỗi thời khi sửa mã. *(Bản gốc tách dòng phương án C nên JSON ghi `C, D`.)*

---

## Câu 21
Mô hình quy trình phần mềm nào dùng công cụ mạnh và thành phần tái sử dụng nhiều nhất?

- **A.** Mô hình RAD
- **B.** Mô hình thác nước
- **C.** Mô hình tăng dần
- **D.** Mô hình xoắn ốc

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **RAD (Rapid Application Development — Phát triển ứng dụng nhanh)** nhấn mạnh chu kỳ phát triển cực ngắn (60–90 ngày) bằng cách tận dụng tối đa **công cụ CASE/low-code mạnh, tạo mã tự động và các thành phần phần mềm tái sử dụng (component-based construction)**.

---

## Câu 22
Lựa chọn nào sau đây mô tả một yêu cầu chức năng?

- **A.** Hệ thống phải có khả năng trả lời tất cả các truy vấn trong 5 giây
- **B.** Hệ thống phải cho phép chủ cửa hàng nhập vào các chi tiết của sản phẩm mới
- **C.** Các người sử dụng của hệ thống sẽ gây ra ít lỗi hơn 50% so với hệ thống hiện tại
- **D.** Hàng tháng, báo cáo phải nộp lên giám đốc trước ngày 5 của tháng sau đó

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Yêu cầu chức năng (functional requirement)** mô tả dịch vụ/tác vụ cụ thể mà hệ thống phải cung cấp (cho phép chủ cửa hàng nhập chi tiết sản phẩm mới). A là yêu cầu phi chức năng (hiệu năng), C là yêu cầu phi chức năng (tính dễ sử dụng/giảm lỗi), D là quy trình/ràng buộc vận hành nghiệp vụ.

---

## Câu 23
Các minh họa (mockup) của 3 màn hình trong một ứng dụng sau mắc phải lỗi thiết kế giao diện nào?

- **A.** Đáp ứng kém
- **B.** Thiếu nhất quán
- **C.** Không có hướng dẫn / giúp đỡ
- **D.** Quá nhiều ghi nhớ

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** *(Lưu ý: ảnh mockup gốc không được tách ra trong `assets.json`.)* Theo đáp án gốc từ MS Forms, 3 màn hình vi phạm nguyên tắc **nhất quán (consistency)** — ví dụ dùng bố cục, màu sắc, vị trí nút bấm hoặc kiểu phông chữ/nhãn khác nhau giữa các màn hình cùng một ứng dụng.

---

## Câu 24
Mẫu kiến trúc (kiểu kiến trúc) nhấn mạnh tới những nội dung?

- **A.** Tập hợp những thành phần
- **B.** Ràng buộc hay kết nối giữa các thành phần
- **C.** Tất cả các lựa chọn còn lại
- **D.** Mô hình ngữ nghĩa

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Theo Mary Shaw / Pressman, một **kiểu kiến trúc (architectural style)** mô tả một họ hệ thống qua 4 yếu tố: (1) tập hợp các thành phần (components) thực hiện chức năng tính toán/dữ liệu, (2) tập hợp các bộ kết nối (connectors) điều phối giao tiếp, (3) các ràng buộc (constraints) về cách ghép nối, và (4) các mô hình ngữ nghĩa (semantic models).

---

## Câu 25
Những nguyên lý thiết kế giao diện cho phép người dùng ít phải ghi nhớ?

- **A.** Xác định những lối tắt trực quan
- **B.** Thiết lập những trường hợp mặc định có ý nghĩa
- **C.** Biểu lộ thông tin theo cách diễn tiến (tăng dần)
- **D.** Tất cả các lựa chọn còn lại

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Theo Theo Mandel, nguyên tắc **“Giảm tải trí nhớ cho người dùng”** bao gồm: giảm nhu cầu ghi nhớ ngắn hạn, **thiết lập giá trị mặc định hợp lý**, **định nghĩa lối tắt (shortcuts) trực quan**, dùng ẩn dụ đời thực, và **tiết lộ thông tin dần dần (progressive disclosure)**.

---

## Câu 26
Trong biểu đồ ca sử dụng (usecase diagram) các loại quan hệ có thể sử dụng là?

- **A.** Quan hệ mở rộng (extends relationship)
- **B.** Tất cả các lựa chọn còn lại
- **C.** Quan hệ bao gồm (includes relationship)
- **D.** Quan hệ tổng quát hoá (generalization relationship)

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Ngoài **Association** giữa Actor và Use Case, UML định nghĩa 3 loại quan hệ giữa các Use Case: **`<<include>>`** (bắt buộc chèn hành vi), **`<<extend>>`** (tùy chọn mở rộng hành vi theo điều kiện) và **Generalization** (tổng quát hóa/kế thừa).

---

## Câu 27
Trong Scrum, ai chịu trách nhiệm đo lường hiệu suất của dự án?

- **A.** Development Team
- **B.** Product Owner
- **C.** Scrum Master
- **D.** Delivery Manager

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Trong ngân hàng đề này (theo đáp án gốc MS Forms), **Product Owner** chịu trách nhiệm tối đa hóa giá trị sản phẩm, quản lý Product Backlog và theo dõi/đo lường tiến độ cũng như giá trị dự án hướng tới mục tiêu kinh doanh (Sprint Goal / Release projection). *(Lưu ý: theo Scrum Guide mới nhất, cả Scrum Team cùng minh bạch hóa tiến độ; PO chịu trách nhiệm về giá trị sản phẩm.)*

---

## Câu 28
Mục đích của biểu đồ gói (package diagram) là?

- **A.** Biểu diễn các đối tượng cộng tác trong một usecase như thế nào
- **B.** Cung cấp một vài kỹ thuật hữu ích cho phân tích, thiết kế và viết mã
- **C.** Cung cấp định nghĩa chặt chẽ mục đích các hành vi và trạng thái hợp lệ của lớp
- **D.** Biểu diễn cho nhóm các lớp và các phụ thuộc giữa chúng

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Package Diagram** trong UML dùng để tổ chức, phân nhóm các phần tử mô hình (lớp, use case, interface, package con...) thành các **gói (packages)** và biểu diễn **quan hệ phụ thuộc (`<<import>>`, `<<access>>`, `<<use>>`)** giữa các gói đó.

---

## Câu 29
Sự quan trọng của thiết kế phần mềm thể hiện qua mối quan hệ của thiết kế với?

- **A.** Sự chính xác
- **B.** Sự phức tạp
- **C.** Chất lượng
- **D.** Phạm vi

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Theo Pressman (*Software Engineering: A Practitioner’s Approach*), tầm quan trọng của thiết kế phần mềm nằm ở một từ duy nhất: **Chất lượng (Quality)** — thiết kế tạo ra bản biểu diễn để ta đánh giá chất lượng trước khi bắt tay viết mã.

---

## Câu 30
Tính hiệu quả của việc quản lý dự án phần mềm tập trung vào 4 yếu tố P nào?

- **A.** people, product, process, project
- **B.** people, performance, payoff, product
- **C.** people, process, payoff, product
- **D.** people, product, performance, process

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Quản lý dự án phần mềm hiệu quả xoay quanh **4 chữ P kinh điển (The 4 P’s)**: **People** (con người — quan trọng nhất), **Product** (sản phẩm), **Process** (quy trình) và **Project** (dự án).

---

## Câu 31
Liên kết (Coupling) là một chỉ báo chất lượng cho biết mức độ một module ...

- **A.** Tập trung vào một nhiệm vụ duy nhất
- **B.** Có thể hoàn thành chức năng của nó trong một cách thức phù hợp về thời gian
- **C.** Có thể được xây dựng một cách vững chắc
- **D.** Kết nối với module khác và môi trường bên ngoài

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Coupling (mức độ liên kết/ghép nối)** đo mức độ phụ thuộc và kết nối giữa một module với các module khác hoặc thế giới bên ngoài. Thiết kế tốt hướng tới **Low Coupling (liên kết lỏng lẻo)** để hạn chế hiệu ứng lan truyền lỗi khi thay đổi.

---

## Câu 32
Các lựa chọn nào sau đây là hoạt động quản lý cấu hình phần mềm?

- **A.** Branch management
- **B.** Risk management
- **C.** Configuration item identification
- **D.** Deployment management

**Đáp án:** **A, C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Quản lý cấu hình phần mềm (SCM)** gồm: nhận diện phần tử cấu hình (**Configuration item identification**), kiểm soát phiên bản/nhánh (**Branch management**), kiểm soát thay đổi, kiểm toán cấu hình và báo cáo trạng thái. Quản lý rủi ro (B) và quản lý triển khai (D) là các lĩnh vực quản lý khác.

---

## Câu 33
Loại biểu đồ nhằm diễn tả một quá trình xử lý thông tin ở mức logic, nhằm trả lời câu hỏi "Làm gì?" mà bỏ qua câu hỏi "Làm như thế nào"… là?

- **A.** Biểu đồ phân tích
- **B.** Biểu đồ luồng dữ liệu
- **C.** Tất cả các lựa chọn còn lại
- **D.** Biểu đồ thực thể quan hệ

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Biểu đồ luồng dữ liệu (DFD — Data Flow Diagram)** mô hình hóa cách dữ liệu di chuyển và được biến đổi qua các tiến trình ở mức logic (**WHAT — làm gì**), không đi sâu vào chi tiết cài đặt kỹ thuật (HOW).

---

## Câu 34
Điều nào sau đây không phải là một trong các giá trị của Agile?

- **A.** Cá nhân & Tương tác
- **B.** Phần mềm làm việc
- **C.** Hợp tác khách hàng
- **D.** Lập kế hoạch và Họp hành

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** 4 giá trị cốt lõi của Tuyên ngôn Agile: (1) Cá nhân & tương tác > quy trình & công cụ, (2) Phần mềm chạy được > tài liệu toàn diện, (3) Hợp tác với khách hàng > đàm phán hợp đồng, (4) Phản hồi với thay đổi > bám sát kế hoạch. “Lập kế hoạch và họp hành” không phải giá trị Agile.

---

## Câu 35
Việc đo “độ mạnh” của sự kết nối giữa hai thành phần hệ thống được biết như là?

- **A.** Aggregation (kết tập)
- **B.** Inheritance (kế thừa)
- **C.** Coupling (liên kết)
- **D.** Cohesion (gắn kết)

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Coupling (độ liên kết)** đo độ mạnh của sự phụ thuộc/kết nối giữa **hai thành phần khác nhau**. Ngược lại, **Cohesion (độ gắn kết)** đo sự liên quan giữa các phần tử bên trong **một** thành phần.

---

## Câu 36
Kiểu liên kết nào được thể hiện trong sơ đồ lớp sau?

- **A.** Tất cả các lựa chọn còn lại
- **B.** Mỗi Instructor có một hoặc nhiều Student
- **C.** Mỗi Student có thể liên kết với nhiều Instructor
- **D.** Nhiều Student có thể được liên kết với mỗi Instructor

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** *(Lưu ý: ảnh sơ đồ lớp gốc không được tách ra trong `assets.json`.)* Theo đáp án gốc từ MS Forms, đáp án là **C: Mỗi Student có thể liên kết với nhiều Instructor** (thường tương ứng bội số `0..*` hoặc `*` ở đầu `Instructor` — một sinh viên học với nhiều giảng viên).

---

## Câu 37
Lựa chọn nào sau đây KHÔNG được ngụ ý bởi sơ đồ lớp được đưa ra dưới đây?

- **A.** Một giáo viên chỉ dạy hai khóa học
- **B.** Một số giáo viên có thể không dạy bất kỳ khóa học nào
- **C.** Mỗi khóa học được giảng dạy bởi chính xác hai giáo viên
- **D.** Một số giáo viên có thể dạy ba khóa học

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** *(Lưu ý: ảnh sơ đồ lớp gốc không được tách ra trong `assets.json`.)* Đọc từ 3 phát biểu đúng (B, C, D), ta suy ra chính xác sơ đồ gốc là `Teacher 2 ─── * Course`: mỗi khóa học do chính xác **2 giáo viên** dạy (bội số `2` ở phía `Teacher`), còn một giáo viên có thể dạy **0, 1, 2, 3... khóa học** (bội số `*` ở phía `Course`). Do đó **A (“Một giáo viên chỉ dạy hai khóa học”)** là sai vì đọc nhầm đầu bội số!

---

## Câu 38
Trong nhận diện rủi ro dự án, việc không chắc chắn đáp ứng về lịch biểu thuộc loại rủi ro?

- **A.** Về con người
- **B.** Về hỗ trợ
- **C.** Về tiến độ
- **D.** Về hiệu năng

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Không chắc chắn đáp ứng lịch biểu/hạn bàn giao thuộc nhóm **rủi ro tiến độ (schedule risk)** — ảnh hưởng trực tiếp đến thời hạn hoàn thành và chi phí dự án.

---

## Câu 39
Trong biểu diễn lịch biểu dự án, "critical path" là đường?

- **A.** Là một đường duy nhất
- **B.** Tập hợp các công việc có quan hệ với nhau và ảnh hưởng trực tiếp đến ngày kết thúc dự án
- **C.** Có thời gian ngắn nhất
- **D.** Không tồn tại khái niệm về "critical path"

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Đường găng / đường trọng yếu (Critical Path)** là chuỗi các công việc phụ thuộc nhau có **tổng thời gian dài nhất** từ điểm bắt đầu đến kết thúc dự án (độ chùng slack = 0). Mọi sự chậm trễ trên đường này đều làm trễ ngày kết thúc dự án. Một dự án có thể có **nhiều** đường găng cùng độ dài nên A sai. *(Bản gốc tách dòng B nên JSON ghi `B, C`.)*

---

## Câu 40
Trong thiết kế dữ liệu quan hệ khi gặp quan hệ nhiều - nhiều, giải pháp thường thực hiện là?

- **A.** Gộp hai tập thực thể thành một tập thực thể
- **B.** Giữ nguyên không cần thay đổi
- **C.** Tách thành hai quan hệ một - nhiều và nhiều - một
- **D.** Xoá đi một quan hệ

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Hệ quản trị CSDL quan hệ (RDBMS) không biểu diễn trực tiếp quan hệ **N–M** giữa 2 bảng. Giải pháp chuẩn là tạo thêm một **bảng trung gian / thực thể liên kết** (associative table) chứa khóa ngoại trỏ về 2 bảng gốc, biến quan hệ N–M thành **hai quan hệ 1–N**.

---

## Câu 41
Trong lập trình cấu trúc, nhân tố quan trọng cho việc xây dựng logic module trong khởi tạo chương trình?

- **A.** Sử dụng chú giải hiệu quả để hiểu chương trình khi đọc mã
- **B.** Được mô tả với 3 cấu trúc điều khiển cơ bản: “tuần tự”, “rẽ nhánh” và “lặp”
- **C.** Kích thước chuẩn cho mỗi mô đun từ 100 đến 150 bước
- **D.** Nguyên tắc thụt cột giúp cho việc đọc chương trình dễ hơn

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Theo định lý lập trình cấu trúc (Böhm–Jacopini), mọi giải thuật tính toán đều có thể biểu diễn chỉ bằng **3 cấu trúc điều khiển cơ bản**: **tuần tự (sequence)**, **rẽ nhánh (selection)** và **lặp (iteration)**, hạn chế tối đa `goto`.

---

## Câu 42
Ưu tiên cao nhất của phát triển phần mềm Agile là gì?

- **A.** Bảo trì phần mềm liên tục
- **B.** Sự tích hợp phần mềm liên tục
- **C.** Cung cấp / phân phối phần mềm liên tục
- **D.** Việc triển khai phần mềm liên tục

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Nguyên tắc đầu tiên của Tuyên ngôn Agile: *“Ưu tiên cao nhất của chúng tôi là làm hài lòng khách hàng thông qua việc **bàn giao/phân phối sớm và liên tục** những phần mềm có giá trị.”*

---

## Câu 43
Kỹ thuật kiểm thử nào thường dùng cho mức kiểm thử đơn vị?

- **A.** Kỹ thuật kiểm thử tích hợp
- **B.** Kỹ thuật kiểm thử hộp đen
- **C.** Kỹ thuật kiểm thử hộp trắng
- **D.** Kỹ thuật kiểm thử hồi quy

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Ở mức **kiểm thử đơn vị (unit testing)**, lập trình viên hiểu rõ mã nguồn bên trong từng hàm/phương thức nên thường áp dụng **kiểm thử hộp trắng (white-box testing)** như bao phủ câu lệnh, bao phủ nhánh, đường đi cơ bản.

---

## Câu 44
Khám phá yêu cầu hay làm rõ yêu cầu (eliciting requirements) là?

- **A.** Các yêu cầu được tổng hợp lại theo nhiều hình thức
- **B.** Các yêu cầu được ghi nhận lại theo nhiều hình thức
- **C.** Xem xét các yêu cầu không thực tế, không thể đạt được
- **D.** Giao tiếp với khách hàng và người sử dụng để xác định các yêu cầu của họ

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Khơi gợi yêu cầu (Requirements Elicitation)** là quá trình giao tiếp, phỏng vấn, khảo sát, quan sát khách hàng và người dùng cuối nhằm tìm ra nhu cầu, mục tiêu và ràng buộc của hệ thống.

---

## Câu 45
Git là gì?

- **A.** Một nền tảng kho lưu trữ từ xa
- **B.** Một hệ thống kiểm soát phiên bản
- **C.** Một ngôn ngữ lập trình
- **D.** Một biệt danh cho GitHub

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Git** là **hệ thống kiểm soát phiên bản phân tán (DVCS — Distributed Version Control System)** dùng để theo dõi lịch sử thay đổi mã nguồn. **GitHub/GitLab** mới là nền tảng lưu trữ kho Git từ xa.

---

## Câu 46
Trong biểu đồ trình tự (sequence diagram), dòng đời hoạt động (life line) là?

- **A.** Hình chữ nhật hẹp đứng để nhấn mạnh rằng một đối tượng chỉ hoạt động trong suốt phần kịch bản tương ứng
- **B.** Thông điệp phản hồi
- **C.** Đường thẳng đứng dưới một đối tượng chỉ rõ khoảng thời gian trôi qua của đối tượng
- **D.** Thông điệp

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Trong Sequence Diagram, **lifeline (đường sống)** là đường thẳng đứng (thường nét đứt) kéo dài xuống dưới một đối tượng biểu diễn sự tồn tại của đối tượng theo trục thời gian. Hình chữ nhật hẹp đứng ở A là **activation bar / focus of control**. *(Trong bản gốc, phương án A bị tách 2 dòng nên nhãn D gốc tương ứng phương án C sau khi gộp!)*

---

## Câu 47
Phát biểu "Các danh sách dữ liệu cần hiển thị để thuận tiện cho việc quản lý với không quá 20 mục trên một trang màn hình và thời gian tải mỗi trang không quá 0.5 giây" là?

- **A.** Yêu cầu phi chức năng
- **B.** Yêu cầu chức năng
- **C.** Yêu cầu phần cứng
- **D.** Tất cả các lựa chọn còn lại

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Cả “tối đa 20 mục/trang để thuận tiện quản lý” (usability) lẫn “thời gian tải ≤ 0.5 giây” (performance) đều là các **tiêu chí chất lượng/ràng buộc vận hành**, thuộc nhóm **yêu cầu phi chức năng (non-functional requirement)**.

---

## Câu 48
Lệnh khởi tạo Git trên kho lưu trữ hiện tại là gì?

- **A.** initialize git
- **B.** start git
- **C.** git start
- **D.** git init

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Lệnh `git init` tạo thư mục ẩn `.git/` bên trong thư mục hiện tại để bắt đầu theo dõi phiên bản bằng Git.

---

## Câu 49
SRS là viết tắt của cụm từ nào?

- **A.** Solution Requirement Specification
- **B.** Solve Requirement Specification
- **C.** Studying Requirement Specification
- **D.** Software Requirement Specification

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **SRS = Software Requirement Specification** (Tài liệu đặc tả yêu cầu phần mềm) — văn bản chính thức mô tả yêu cầu chức năng, phi chức năng, giao diện và ràng buộc của hệ thống.

---

## Câu 50
Để biểu diễn các quan hệ vật lý giữa phần mềm và các thành phần phần cứng trong một hệ thống bạn sẽ dùng sơ đồ nào của UML?

- **A.** Sơ đồ triển khai (Deployment Diagram)
- **B.** Sơ đồ lớp (Class Diagram)
- **C.** Sơ đồ trạng thái (State Diagram)
- **D.** Sơ đồ hoạt động (Activity Diagram)

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Deployment Diagram (biểu đồ triển khai)** mô hình hóa cấu hình phần cứng thực thi (**nodes**, execution environments), các **artifacts** phần mềm được cài đặt lên từng node và đường kết nối truyền thông giữa chúng.

---

## Câu 51
Những lựa chọn nào sau đây là các nhiệm vụ chung trong xây dựng phần mềm?

- **A.** Thiết kế một giao diện người dùng
- **B.** Lập trình một thành phần phần mềm
- **C.** Kiểm thử đơn vị cho một thành phần
- **D.** Đánh giá chất lượng của thành phần

**Đáp án:** **B, C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Pha **xây dựng phần mềm (software construction)** tập trung trực tiếp vào việc **viết mã (coding/implementation)** và **kiểm thử đơn vị (unit testing)** các thành phần. Thiết kế UI thuộc pha Design.

---

## Câu 52
Minh họa thiết kế nhập dữ liệu trên màn hình trong một ứng dụng di động sau mắc phải lỗi thiết kế giao diện nào?

- **A.** Quá nhiều ghi nhớ
- **B.** Không có hướng dẫn / giúp đỡ
- **C.** Thiếu nhất quán
- **D.** Không nhạy cảm với ngữ cảnh

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** *(Lưu ý: ảnh mockup gốc không được tách ra trong `assets.json`.)* Theo đáp án gốc từ MS Forms, lỗi gặp phải là **không nhạy cảm với ngữ cảnh (lack of context sensitivity)** — ví dụ hiển thị bàn phím chữ cho ô nhập số điện thoại/mã OTP, hoặc không gợi ý định dạng phù hợp theo trường dữ liệu hiện tại.

---

## Câu 53
Hoàn chỉnh phát biểu sau về mối quan hệ giữa các usecases: "Sử dụng ...... khi chúng ta muốn tạo một use case mới bằng cách thêm một số bước vào một use case có sẵn."

- **A.** extend
- **B.** delegation
- **C.** generalization
- **D.** include

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Quan hệ **`<<extend>>`** được dùng khi một use case mở rộng **bổ sung thêm một số bước tùy chọn** vào một use case cơ sở tại một điểm mở rộng (extension point) khi thỏa mãn điều kiện cụ thể, mà không làm thay đổi luồng gốc của use case cơ sở.

---

## Câu 54
Cho biết ký hiệu trong hình biểu diễn cho quan hệ nào?

- **A.** Association (kết hợp)
- **B.** Aggregation (kết tập)
- **C.** Composition (hợp thành)
- **D.** Generalization (tổng quát hóa)

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** *(Lưu ý: ảnh ký hiệu gốc không được tách ra trong `assets.json`.)* Theo đáp án gốc, ký hiệu đó là **Aggregation (kết tập)** — hình thoi **rỗng (trắng)** `◇—` đặt ở đầu lớp tổng thể (whole), thể hiện quan hệ “có một / phần-toàn thể” yếu (phần có thể tồn tại độc lập với toàn thể).

---

## Câu 55
Phát biểu nào sau đây là sai khi nói về thiết kế?

- **A.** Thiết kế không là code, code không là thiết kế
- **B.** Thiết kế phải chỉ ra được hệ thống thực thi như thế nào, các yêu cầu được hiện thực hóa ra sao
- **C.** Mô hình thiết kế cung cấp chi tiết về kiến trúc (architecture), giao diện (interfaces) và thành phần (component) cần thiết để cài đặt phần mềm
- **D.** Thiết kế phải được đánh giá chất lượng khi nó đang được tạo không phải khi nó có vấn đề

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** *(Ghi chú: trong bản gốc PDF, phương án B tách 2 dòng nên JSON ghi `B, C`.)* A, C, D là 3 phát biểu nguyên văn từ slide IT3180/Pressman về chất lượng thiết kế. Theo đáp án gốc, B được chọn là “sai” vì trong pha thiết kế phần mềm (đặc biệt thiết kế mức cao), ta tập trung mô tả **kiến trúc, giao diện, cấu trúc thành phần**, chứ chưa phải chi tiết thực thi mã nguồn (coding/runtime execution).

---

## Câu 56
Quy trình nào sau đây liên quan đến việc phân tích chi phí và lợi ích của những thay đổi được đề xuất?

- **A.** Xây dựng hệ thống
- **B.** Quản lý thay đổi
- **C.** Quản lý phát hành
- **D.** Quản lý phiên bản

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Quản lý thay đổi (Change Management)** đảm nhiệm việc tiếp nhận yêu cầu thay đổi, **phân tích tác động, chi phí và lợi ích**, trình hội đồng kiểm soát thay đổi (CCB) phê duyệt trước khi thực hiện sửa đổi.

---

## Câu 57
Việc che giấu thông tin trong lập trình hướng đối tượng (OOP) được thực hiện theo khái niệm?

- **A.** Inheritance
- **B.** Abstraction
- **C.** Polymorphism
- **D.** Encapsulation

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Encapsulation (đóng gói)** gom dữ liệu (thuộc tính) và hành vi (phương thức) vào cùng một lớp, đồng thời **che giấu chi tiết cài đặt bên trong** qua các phạm vi truy cập (`private`, `protected`, `public`).

---

## Câu 58
Đặc điểm chung của các mô hình phát triển phần mềm tiến hóa (evolutionary models)?

- **A.** Dễ dàng điều tiết những thay đổi yêu cầu sản phẩm
- **B.** Tất cả các lựa chọn còn lại
- **C.** Bản chất lặp
- **D.** Nói chung không tạo ra những sản phẩm bỏ đi

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Các **mô hình tiến hóa (evolutionary)** như xoắn ốc, tạo mẫu tiến hóa đều có bản chất **lặp (iterative)**, dễ dàng thích ứng với thay đổi yêu cầu và liên tục hoàn thiện sản phẩm qua các phiên bản (thay vì làm bỏ đi).

---

## Câu 59
Biểu đồ Lớp UML nào sau đây mô hình hóa chính xác nhất cho phát biểu: "A Person keeps animals as pets. An animal has a single person as its owner".

- **A.** Option 3
- **B.** Option 4
- **C.** Option 2
- **D.** Option 1

**Đáp án:** **Không xác định được nhãn Option (thiếu ảnh gốc) — Xem đặc tả chuẩn bên dưới**  
**Nguồn đáp án:** Lời giải AI (tài liệu gốc không công bố đáp án chính thức)  
**Giải thích chi tiết:** **Lưu ý trung thực dữ liệu:** Trong bản PDF trích xuất gốc không còn đính kèm hình ảnh 4 biểu đồ ứng viên (`Option 1`, `Option 2`, `Option 3`, `Option 4`), vì vậy không thể gán chắc chắn nhãn chữ cái A/B/C/D mà không đoán mò.
  - **Biểu đồ lớp UML đúng chuẩn** cho phát biểu *"A Person keeps animals as pets. An animal has a single person as its owner"* phải có:
    - Hai lớp: `Person` và `Animal`.
    - Quan hệ **Association** (đường thẳng liền — không dùng Composition vì vật nuôi không nhất thiết bị hủy khi chủ bị xóa và có thể đổi chủ; có thể gắn nhãn `keeps` / `owns`).
    - **Multiplicity (bội số):** đầu `Person` là **`1`** (mỗi vật nuôi có đúng 1 chủ sở hữu), đầu `Animal` là **`0..*`** hoặc **`*`** (một người có thể nuôi 0 hoặc nhiều thú cưng).
    - **Vai trò (role names):** `owner` ở phía `Person` và `pet` ở phía `Animal`.
  - Khi đối chiếu lại ảnh gốc đề thi, hãy chọn Option đúng mô hình `Person [owner, 1] ——— [pet, 0..* / *] Animal`.

---

## Câu 60
Burndown chart thể hiện thông tin gì?

- **A.** Biên bản của các cuộc họp đứng hàng ngày
- **B.** Biểu diễn trực quan của công việc còn tồn đọng lại phải làm theo thời gian
- **C.** Danh sách đầy đủ các yêu cầu — bao gồm lỗi, yêu cầu nâng cao, cải tiến khả năng sử dụng và hiệu suất — hiện không có trong bản phát hành sản phẩm
- **D.** Danh sách các hạng mục tồn đọng được chỉ định cho một sprint, nhưng chưa hoàn thành

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Burndown Chart** là biểu đồ đường theo dõi **lượng công việc còn lại** (theo story points hoặc giờ) giảm dần theo **thời gian** trong Sprint/Release, đối chiếu với đường tiến độ lý tưởng để sớm nhận biết nguy cơ trễ hạn.

---

## Câu 61
Vòng đời của một phần mềm có thể kéo dài trong bao lâu?

- **A.** Từ 3 đến 8 tháng
- **B.** Tuỳ vào độ phức tạp của dự án
- **C.** Mãi mãi
- **D.** Từ 1 đến 4 tuần

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Không có một con số cố định nào cho vòng đời phần mềm; tùy vào quy mô, độ phức tạp, nhu cầu nghiệp vụ và thời gian bảo trì/hỗ trợ mà vòng đời có thể kéo dài từ vài tháng đến hàng chục năm.

---

## Câu 62
Phát biểu đúng về biểu đồ thực thể - quan hệ (ER diagram)?

- **A.** Chỉ ra những quyết định logic chính khi chúng xuất hiện
- **B.** Chỉ ra sự tương tác của hệ thống với sự kiện bên ngoài
- **C.** Đưa ra hình ảnh quan hệ giữa các đối tượng dữ liệu
- **D.** Đưa ra hình ảnh những chức năng biến đổi luồng dữ liệu

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **ERD (Entity-Relationship Diagram)** mô hình hóa dữ liệu ở mức khái niệm: các thực thể (đối tượng dữ liệu), thuộc tính và **mối quan hệ giữa các đối tượng dữ liệu**. B là State diagram, D là DFD.

---

## Câu 63
Việc biên soạn tài liệu đi kèm với mã nguồn nhằm mục tiêu?

- **A.** Dễ dàng xác minh sự phù hợp giữa mã nguồn với bản đặc tả của nó
- **B.** Các thủ tục xử lý chi tiết được thiết kế, mã hoá và hiệu chỉnh
- **C.** Ước lượng thời gian truy nhập và dung lượng
- **D.** Giúp phần mềm có hiệu quả kinh tế cao

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Tài liệu đi kèm mã nguồn giúp đội phát triển/kiểm thử/bảo trì hiểu rõ cấu trúc, thiết kế và **dễ dàng xác minh, đối chiếu mã nguồn với đặc tả yêu cầu**.

---

## Câu 64
Hoàn chỉnh phát biểu sau: "...... là cách biểu diễn tốt để mô tả luồng hoạt động trong một usecase và thường được dùng trong mô hình nghiệp vụ"

- **A.** Biểu đồ lớp (class diagram)
- **B.** Biểu đồ trạng thái (state diagram)
- **C.** Biểu đồ cộng tác (collaboration diagram)
- **D.** Biểu đồ hoạt động (activity diagram)

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Activity Diagram** tương tự lưu đồ nâng cao (hỗ trợ rẽ nhánh, vòng lặp, luồng song song fork/join và swimlanes phân vai), rất phù hợp để mô tả **luồng sự kiện trong một use case** và **quy trình nghiệp vụ (business workflow)**.

---

## Câu 65
Lệnh để xem lịch sử commit cho kho lưu trữ là gì?

- **A.** git --full-log
- **B.** git history
- **C.** git log
- **D.** git commits

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Lệnh chuẩn trong Git để hiển thị lịch sử các commit (mã hash, tác giả, thời gian, message) là `git log`.

---

## Câu 66
Nếu muốn tổ chức các phần tử vào trong các nhóm được sử dụng lại với sự che giấu thông tin đầy đủ, có thể sử dụng một trong các cấu trúc nào của UML?

- **A.** Class
- **B.** Package
- **C.** Subsystem hoặc Component
- **D.** Class và interface

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Package** chỉ đơn thuần gom nhóm để quản lý không gian tên/phụ thuộc; muốn **tái sử dụng với sự che giấu thông tin đầy đủ (encapsulation thông qua giao diện cung cấp/yêu cầu)** ở mức kiến trúc, UML sử dụng **Component** hoặc **Subsystem**.

---

## Câu 67
Mô tả về quy trình xoắn ốc (spiral model): "Khi quá trình tiến hóa này bắt đầu, nhóm công nghệ phần mềm di chuyển xung quanh hình xoắn ốc theo chiều kim đồng hồ... Chi phí và lịch trình được điều chỉnh dựa trên phản hồi thu được từ đánh giá của khách hàng." Mô hình xoắn ốc quan tâm đến mấy chiều?

- **A.** 4
- **B.** 0
- **C.** 2
- **D.** 1

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Đồ thị mô hình xoắn ốc biểu diễn **2 chiều**: **chiều bán kính (radial)** thể hiện **chi phí tích lũy / độ hoàn thiện tăng dần** qua các vòng lặp, và **chiều góc (angular)** thể hiện **tiến trình** đi qua từng pha trong một vòng lặp.

---

## Câu 68
Hình sau thuộc loại biểu đồ nào trong UML?

- **A.** State Transition Diagram
- **B.** Activity Diagram
- **C.** Object Diagram
- **D.** Communication Diagram

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** *(Lưu ý: ảnh biểu đồ gốc không được tách ra trong `assets.json`.)* Theo đáp án gốc từ MS Forms, đây là **Communication Diagram** (nhận biết qua các hộp đối tượng `:Class` nối với nhau bằng đường liên kết và các mũi tên thông điệp có đánh số thứ tự `1:`, `2:`, `3:`...).

---

## Câu 69
Mô hình phát triển phần mềm gia tăng là?

- **A.** Một mô hình cách mạng nhưng không được dùng cho sản phẩm thương mại
- **B.** Một hướng tốt khi cần tạo nhanh một sản phẩm lõi với những yêu cầu cơ bản nhất của hệ thống được phát triển
- **C.** Một hướng tốt nhất dùng cho những dự án có những nhóm phát triển lớn
- **D.** Một hướng hợp lý khi yêu cầu được xác định rõ

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Incremental Model** chuyển giao sớm **phần lõi (core product)** hoạt động được để khách hàng sử dụng và phản hồi, sau đó bổ sung dần các chức năng ở các bản gia tăng tiếp theo. *(Bản gốc tách dòng B nên JSON ghi `B, C`.)*

---

## Câu 70
Khái niệm về hệ thống (system) là?

- **A.** Một tập hợp các thành phần liên kết với nhau, thể hiện trong một phạm vi xác định, hoạt động liên kết với nhau nhằm tạo tới mục đích xác định
- **B.** Một phần mềm hoàn chỉnh
- **C.** Một tập hợp của nhiều thành phần độc lập
- **D.** Một tập hợp của nhiều tổ chức

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Theo lý thuyết hệ thống, một **hệ thống (system)** gồm 3 đặc trưng cốt lõi: các thành phần có liên kết/tương tác (không độc lập rời rạc), nằm trong một **ranh giới (boundary)** xác định, và phối hợp để đạt **mục đích chung**. *(Bản gốc tách dòng A nên JSON ghi `A, B`.)*

---

## Câu 71
Phần mềm dự báo thời tiết thu thập các số liệu về nhiệt độ, độ ẩm, … xử lý tính toán để cho ra các dự báo thời tiết là 1 ví dụ của loại phần mềm:

- **A.** Phần mềm hệ thống (System software)
- **B.** Phần mềm nghiệp vụ (Business software)
- **C.** Phần mềm trí tuệ nhân tạo (Artificial Intelligence Software)
- **D.** Phần mềm thời gian thực (Real time software)

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Trong phân loại phần mềm của Pressman (slide IT3180 Chương 1), phần mềm thu thập dữ liệu từ cảm biến/môi trường thực, xử lý và xuất kết quả đáp ứng ràng buộc thời gian được xếp vào nhóm **Real-time software (phần mềm thời gian thực)**.

---

## Câu 72
Chọn phát biểu đúng nhất trong các phát biểu sau?

- **A.** Mục tiêu chính của kiểm thử chấp nhận là kiểm tra hệ thống tương thích với các hệ thống khác
- **B.** Mục tiêu chính của kiểm thử chấp nhận là đảm bảo rằng hệ thống có thể đáp ứng đúng nhu cầu, chấp nhận đối với người dùng
- **C.** Mục tiêu chính của kiểm thử chấp nhận là tìm lỗi trong hệ thống
- **D.** Mục tiêu chính của kiểm thử chấp nhận là kiểm tra việc đáp ứng yêu cầu phi chức năng

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Kiểm thử chấp nhận (Acceptance Testing / UAT)** do khách hàng/người dùng cuối thực hiện để xác nhận (validation) rằng hệ thống **đáp ứng đúng nhu cầu nghiệp vụ và sẵn sàng đưa vào vận hành**. *(Bản gốc tách dòng B nên JSON ghi `C, D`.)*

---

## Câu 73
Giả sử ta đã thực thi/chạy bộ kiểm thử T trên chương trình P và thu được kết quả kiểm thử. Chọn kết luận đúng trong các kết luận sau:

- **A.** Nếu tất cả các ca kiểm thử đều thành công (all passed) thì T không phát hiện được lỗi của chương trình P
- **B.** Nếu có 1 ca kiểm thử thất bại thì chương trình P chỉ có 1 lỗi
- **C.** Nếu tất cả các ca kiểm thử đều thành công (all passed) thì P không còn lỗi
- **D.** Nếu tất cả các ca kiểm thử đều thành công (all passed) thì T đã chứng minh rằng P không có lỗi

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Theo nguyên lý nổi tiếng của Dijkstra: *“Kiểm thử chỉ chứng minh được sự **có mặt** của lỗi, không bao giờ chứng minh được sự **vắng mặt** của lỗi.”* Vì vậy nếu mọi ca kiểm thử đều pass, ta chỉ kết luận được bộ T **không phát hiện ra lỗi** ở P. *(Bản gốc tách dòng A nên JSON ghi `A, B`.)*

---

## Câu 74
Ba giai đoạn tổng quát của công nghệ phần mềm?

- **A.** What, How, Where
- **B.** Definition, Development, Support
- **C.** Programming, Debugging, Maintenance
- **D.** Analysis, Design, Testing

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Theo Pressman, quy trình công nghệ phần mềm ở mức tổng quát gồm **3 pha**: **Definition** (Xác định — What), **Development** (Phát triển — How) và **Support** (Hỗ trợ/Bảo trì — Change).

---

## Câu 75
Mô hình quy trình phần mềm dựa trên mẫu thử là?

- **A.** Một phương pháp hữu ích khi khách hàng không thể xác định yêu cầu một cách rõ ràng
- **B.** Một mô hình rất rủi ro, khó đưa ra được một sản phẩm tốt
- **C.** Một phương pháp thích hợp được sử dụng khi các yêu cầu đã được xác định rõ ràng
- **D.** Phương pháp tốt nhất được sử dụng trong các dự án có nhiều thành viên

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Prototyping Model** phát huy hiệu quả nhất khi khách hàng **chưa thể mô tả chính xác, chi tiết yêu cầu ngay từ đầu**: nhóm dựng nhanh nguyên mẫu để khách hàng dùng thử và phản hồi, giúp làm rõ yêu cầu.

---

## Câu 76
Đâu là mô tả chính xác nhất về kiểm thử tích hợp trong tiến trình phát triển hệ thống, ngay sau kiểm thử đơn vị (kiểm thử module) được hoàn tất?

- **A.** Xác nhận hệ thống có thể thi hành một cách hoàn hảo tất cả các chức năng trong tài liệu thiết kế
- **B.** Xác nhận mục tiêu cần đạt được về thời gian xử lý và hồi đáp
- **C.** Xác nhận không có vấn đề về giao diện giữa các module – các thành phần của chương trình
- **D.** Xác nhận không có vấn đề về kiểu và số lượng các thiết bị vào/ra; các thiết bị truyền thông được ghép nối

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Sau kiểm thử đơn vị, **kiểm thử tích hợp (integration testing)** tập trung kiểm tra **sự tương tác, giao tiếp và dữ liệu truyền qua giao diện giữa các module/thành phần** khi ghép nối lại với nhau. *(Bản gốc tách dòng C nên JSON ghi `D, E`.)*

---

## Câu 77
Thiết kế dữ liệu kiểm thử (testcase) cần theo ràng buộc?

- **A.** Nỗ lực và thời gian là tối thiểu
- **B.** Theo một cách thức đầy đủ
- **C.** Tất cả các lựa chọn còn lại
- **D.** Mục tiêu nhằm khám phá lỗi

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Một bộ test case tốt phải hướng tới mục tiêu **phát hiện càng nhiều lỗi càng tốt**, bao phủ hợp lý và đầy đủ các phân vùng/điều kiện biên, nhưng vẫn thực hiện với **nỗ lực và chi phí thời gian tối thiểu** (không dư thừa).

---

## Câu 78
Ca sử dụng (usecase) chứa những mô tả về?

- **A.** Những testcases cho sản phẩm phần mềm
- **B.** Phần mềm thực hiện như thế nào khi được dùng trong một tình huống cho trước
- **C.** Những công cụ CASE sẽ được dùng như thế nào để xây dựng hệ thống
- **D.** Kế hoạch xây dựng cho sản phẩm phần mềm

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Use Case** mô tả **kịch bản tương tác** giữa tác nhân và hệ thống — tức là hệ thống phản hồi/thực hiện như thế nào khi được sử dụng trong một tình huống nghiệp vụ cụ thể.

---

## Câu 79
Hình sau thuộc loại biểu đồ nào trong UML?

- **A.** Object Diagram
- **B.** Component Diagram
- **C.** Package Diagram
- **D.** Profile Diagram

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** *(Lưu ý: ảnh biểu đồ gốc không được tách ra trong `assets.json`.)* Theo đáp án gốc từ MS Forms, đây là **Component Diagram** (biểu đồ thành phần — nhận biết qua các ký hiệu thành phần `<<component>>`, provided interface hình kẹo mút *lollipop* và required interface hình ổ cắm *socket*).

---

## Câu 80
Trong biểu đồ luồng dữ liệu (DFD), một chức năng / xử lý được biểu diễn bởi?

- **A.** Một hình chữ nhật
- **B.** Một hình tròn hay một hình oval
- **C.** Một hình bình hành
- **D.** Một hình thoi

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Trong DFD chuẩn Yourdon/DeMarco, **tiến trình / chức năng xử lý (process)** được vẽ bằng **hình tròn hoặc hình oval** (ký hiệu Gane-Sarson dùng hình chữ nhật bo tròn góc). Hình chữ nhật vuông góc là tác nhân ngoài (external entity).

---

## Câu 81
Ký hiệu sau được sử dụng trong biểu đồ UML nào?

- **A.** Biểu đồ hoạt động
- **B.** Biểu đồ ca sử dụng
- **C.** Biểu đồ trình tự
- **D.** Biểu đồ lớp

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** *(Lưu ý: ảnh ký hiệu gốc không được tách ra trong `assets.json`.)* Theo đáp án gốc từ MS Forms, ký hiệu này thuộc **Biểu đồ hoạt động (Activity Diagram)** — thường là nút fork/join, decision diamond, hoặc hành động bo góc/swimlane.

---

## Câu 82
Loại biểu đồ nào thường dùng để nắm bắt các luồng sự kiện (flow of event) của một usecase?

- **A.** Relationship diagram
- **B.** Class diagram
- **C.** Activity diagram
- **D.** Deployment diagram

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Activity Diagram** thể hiện trực quan luồng chính (basic flow), các nhánh thay thế (alternative flows), điều kiện rẽ nhánh và xử lý song song trong một use case.

---

## Câu 83
Trong giai đoạn xây dựng phần mềm (software construction phase), mỗi lần lặp sẽ bao gồm?

- **A.** Analyse requirements, Design solution, Integration, Document solution, Implement design, Test solution
- **B.** Implement design, Validate design, Integration, Test solution, Document solution
- **C.** Analyse requirements, Design solution, Validate design, Implement design, Test solution, Document solution
- **D.** Design solution, Test solution, Validate design, Test solution, Integration, Document solution

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Thứ tự logic chuẩn trong mỗi vòng lặp xây dựng là: **Phân tích yêu cầu → Thiết kế giải pháp → Thẩm định thiết kế → Cài đặt thiết kế → Kiểm thử giải pháp → Viết tài liệu**. *(Bản gốc tách dòng C nên JSON ghi `D, E`.)*

---

## Câu 84
Hoạt động sau đây thuộc loại bảo trì nào “Làm cho hệ thống tốt hơn, nhanh hơn, nhỏ hơn, tài liệu đầy đủ hơn”?

- **A.** Bảo trì thích nghi (Adaptive maintenance)
- **B.** Bảo trì phòng tránh (Preventive maintenance)
- **C.** Bảo trì sửa lỗi (Corrective maintenance)
- **D.** Bảo trì hoàn chỉnh (Perfective maintenance)

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** 4 loại bảo trì chuẩn: **Corrective** (sửa lỗi), **Adaptive** (thích nghi môi trường mới như OS/phần cứng/luật), **Perfective** (hoàn thiện, nâng cao hiệu năng/chức năng/tài liệu để hệ thống tốt hơn), và **Preventive** (phòng ngừa rủi ro tương lai).

---

## Câu 85
Hình sau thuộc loại biểu đồ nào trong UML?

- **A.** Package Diagram
- **B.** Component Diagram
- **C.** Object Diagram
- **D.** Deployment Diagram

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** *(Lưu ý: ảnh biểu đồ gốc không được tách ra trong `assets.json`.)* Theo đáp án gốc từ MS Forms, đây là **Deployment Diagram** (biểu đồ triển khai — nhận biết qua các **khối hộp 3D Node** đại diện máy chủ/thiết bị chứa các artifact phần mềm và đường nối giao thức truyền thông).

---

## Câu 86
Hướng tiếp cận nào để phân tích tác vụ của người dùng trong thiết kế giao diện người dùng?

- **A.** Quan sát thao tác người dùng
- **B.** Nghiên cứu những hệ thống tự động liên quan
- **C.** Người dùng cho biết những ưa thích qua bảng câu hỏi
- **D.** Dựa vào ý kiến của những lập trình viên có kinh nghiệm

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Theo Pressman, **quan sát trực tiếp người dùng làm việc thực tế (task analysis by observation)** giúp nắm bắt đúng thao tác, thói quen, nút thắt và ngữ cảnh thật mà bảng hỏi hay ý kiến chủ quan của lập trình viên dễ bỏ sót.

---

## Câu 87
Mô hình mẫu thử tiến hóa (evolutionary prototype) thường thích được dùng vì:

- **A.** Sự tin cậy cao hơn
- **B.** Không đòi hỏi làm việc nhiều với khách hàng
- **C.** Dễ dàng thực hiện nhanh
- **D.** Cho phép tái sử dụng nguyên mẫu đầu

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Khác với throwaway prototype (làm xong bỏ đi để viết lại từ đầu), **evolutionary prototype** được thiết kế vững chắc hơn để **tái sử dụng và nâng cấp trực tiếp thành sản phẩm chính thức** qua các vòng lặp.

---

## Câu 88
Phiên bản được phê duyệt của sản phẩm công việc mà chỉ có thể được thay đổi thông qua các quy trình kiểm soát thay đổi chính thức và được sử dụng làm cơ sở để so sánh với kết quả thực tế gọi là:

- **A.** Mốc giới hay Đường cơ sở (baseline)
- **B.** Kho lưu trữ (repository)
- **C.** Cơ sở dữ liệu dự án (project database)
- **D.** Bản phát hành (release)

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Đây là định nghĩa chuẩn IEEE về **Baseline (đường cơ sở / mốc giới)**: một đặc tả hoặc sản phẩm đã được xem xét và phê duyệt chính thức, làm cơ sở cho phát triển tiếp theo và chỉ có thể thay đổi thông qua **quy trình kiểm soát thay đổi chính thức**.

---

## Câu 89
Trách nhiệm chính của Scrum Master là gì?

- **A.** Thu hẹp khoảng cách giữa Team và Customer
- **B.** Loại bỏ các trở ngại
- **C.** Tạo điều kiện cho cuộc họp khi được yêu cầu
- **D.** Tư vấn cho Development Team và Product Owner
- **E.** Giúp Product Owner đặt hàng Product Backlog

**Đáp án:** **B, C, D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Theo Scrum Guide, **Scrum Master** đóng vai trò **servant-leader** với 3 trách nhiệm cốt lõi khớp đáp án gốc: **loại bỏ trở ngại (impediments)** cho nhóm, **điều phối các sự kiện Scrum** khi cần/được yêu cầu, và **huấn luyện/tư vấn** cho cả Development Team lẫn Product Owner hiểu và áp dụng đúng Scrum.

---

## Câu 90
Minh họa màn hình trong một ứng dụng sau mắc phải lỗi thiết kế giao diện nào?

- **A.** Phức tạp / không thân thiện
- **B.** Không nhạy cảm với ngữ cảnh
- **C.** Không có hướng dẫn / giúp đỡ
- **D.** Thiếu nhất quán

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** *(Lưu ý: ảnh mockup gốc không được tách ra trong `assets.json`.)* Theo đáp án gốc từ MS Forms, màn hình mắc lỗi **phức tạp / không thân thiện** (nhồi nhét quá nhiều thông tin, điều khiển rối rắm, khó nhìn và khó thao tác).

---

## Câu 91
Phát biểu sai về kiểm thử phần mềm?

- **A.** Bộ dữ liệu kiểm thử không nên dư thừa và quá phức tạp
- **B.** Bộ dữ liệu kiểm thử phải có tính chọn lọc
- **C.** Bộ dữ liệu kiểm thử nhằm xác định phần mềm không có lỗi
- **D.** Bộ dữ liệu kiểm thử phải có khả năng tìm ra lỗi cao

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Kiểm thử phần mềm nhằm **tìm ra lỗi còn tiềm ẩn**, không thể khẳng định hay xác định rằng phần mềm **hoàn toàn không có lỗi**.

---

## Câu 92
Quản lý cấu hình hỗ trợ Quản lý thay đổi bằng cách:

- **A.** Xác định xu hướng và nguyên nhân gốc rễ
- **B.** Đánh giá tác động của lỗi dịch vụ và tìm kiếm các thay đổi liên quan
- **C.** Đánh giá rủi ro và tác động liên quan đến thay đổi
- **D.** Ánh xạ cơ sở hạ tầng tới các ứng dụng và quy trình kinh doanh

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Nhờ lưu giữ đầy đủ mối liên hệ phụ thuộc giữa các phần tử cấu hình (CIs), **Quản lý cấu hình (CM)** giúp **đánh giá rủi ro và phạm vi tác động** trước khi phê duyệt bất kỳ thay đổi nào.

---

## Câu 93
Kiểm thử chấp nhận thường được thực hiện bởi?

- **A.** Nhóm kiểm thử
- **B.** Kỹ sư hệ thống
- **C.** Người phát triển
- **D.** Những người dùng cuối

**Đáp án:** **D**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Acceptance Testing (UAT)** do **người dùng cuối / khách hàng** trực tiếp thực hiện nhằm quyết định có nghiệm thu và đưa hệ thống vào sử dụng hay không.

---

## Câu 94
Phân chia các kết quả (sản phẩm) chính của dự án thành những thành phần nhỏ hơn, dễ quản lý hơn gọi là?

- **A.** Kiểm tra phạm vi
- **B.** Xây dựng cấu trúc phân chia công việc (WBS)
- **C.** Hoạch định phạm vi
- **D.** Xác định phạm vi

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **WBS (Work Breakdown Structure — Cấu trúc phân chia công việc)** là kỹ thuật phân rã sản phẩm bàn giao và công việc dự án theo hình cây thành các gói công việc nhỏ hơn (work packages) dễ ước lượng, phân công và kiểm soát.

---

## Câu 95
Phát biểu đúng về biểu đồ trạng thái (State diagram)?

- **A.** Chỉ ra những tương tác của hệ thống đối với sự kiện bên ngoài
- **B.** Đưa ra hình ảnh chức năng biến đổi luồng dữ liệu
- **C.** Đưa ra hình ảnh về các đối tượng dữ liệu
- **D.** Chỉ ra hình ảnh dữ liệu được biến đổi như thế nào bởi hệ thống

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **State Diagram** biểu diễn các trạng thái khác nhau của hệ thống/đối tượng và cách nó **chuyển trạng thái khi phản ứng với các sự kiện bên ngoài**. B/D là DFD, C là ERD.

---

## Câu 96
Thuật ngữ nào sau đây thể hiện số liên kết của một đối tượng với một đối tượng khác?

- **A.** Coupling
- **B.** Tất cả các lựa chọn còn lại
- **C.** Cardinality
- **D.** Linkness

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Cardinality (lực lượng / bội số quan hệ)** chỉ số lượng thể hiện của một đối tượng có thể liên kết với một thể hiện của đối tượng khác (ví dụ: 1–1, 1–N, N–M).

---

## Câu 97
Phát biểu nào sau đây là đúng khi nói về sơ đồ luồng dữ liệu (DFD)?

- **A.** DFD có thể chứa tham số về thời gian
- **B.** DFD không cho biết chi tiết về dữ liệu trong các dòng dữ liệu cũng như kho dữ liệu
- **C.** DFD là một trong những phương pháp thông dụng để cấu trúc các yêu cầu của một hệ thống
- **D.** DFD chỉ ra các mối quan hệ giữa các thực thể

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **DFD** là công cụ kinh điển của phân tích có cấu trúc dùng để **mô hình hóa/cấu trúc hóa yêu cầu chức năng và luồng thông tin** của hệ thống. D là ERD; A sai vì DFD thuần không biểu diễn thứ tự thời gian/điều khiển; chi tiết dữ liệu trong DFD được mô tả trong Từ điển dữ liệu (Data Dictionary). *(Bản gốc tách dòng C nên JSON ghi `C, D`.)*

---

## Câu 98
Lệnh để commit các thay đổi theo giai đoạn cho kho lưu trữ Git là gì?

- **A.** git snapshot
- **B.** git save
- **C.** git commit
- **D.** git com

**Đáp án:** **C**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** Sau khi đưa thay đổi vào vùng staging (`git add`), lệnh chuẩn để ghi nhận snapshot vào kho lưu trữ cục bộ là `git commit` (thường kèm `-m "message"`).

---

## Câu 99
Kỹ thuật kiểm thử nào sử dụng các đặc tả yêu cầu để xây dựng các ca kiểm thử?

- **A.** Kiểm thử từ dưới lên
- **B.** Kiểm thử hộp đen
- **C.** Kiểm thử hộp trắng
- **D.** Kiểm thử từ trên xuống

**Đáp án:** **B**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Kiểm thử hộp đen (Black-box Testing)** thiết kế test case chỉ dựa vào **đặc tả yêu cầu (đầu vào / đầu ra mong đợi)** mà không quan tâm cấu trúc mã nguồn bên trong.

---

## Câu 100
Hình sau thuộc loại biểu đồ nào trong UML?

![Minh họa Câu 100](../diagrams/svg-ktpm-col-q100-p1-q100-package-diagram.svg)

- **A.** Package Diagram
- **B.** Use-Case Diagram
- **C.** Deployment Diagram
- **D.** Object Diagram

**Đáp án:** **A**  
**Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc  
**Giải thích chi tiết:** **Lưu ý dữ liệu gốc:** Ảnh gốc trong PDF (`img-ktpm-q100-p1-p048-01.png`) bị phần xuất trang MS Forms ghi đè thành logo *Microsoft 365*, và lựa chọn D gốc cũng dính văn bản 5 câu tự luận 101–105 ở chân trang. SVG đính kèm là **minh họa tham khảo chuẩn UML** cho **Package Diagram** (các thư mục hình tab chứa các lớp/thành phần và mũi tên phụ thuộc nét đứt `<<import>>`, `<<access>>`, `<<use>>`). Theo đáp án gốc MS Forms, câu này là **Package Diagram (A)**.

---
