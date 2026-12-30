# Quiz LMS Chương 5 — Quản lý cấu hình phần mềm & Git

- **Mã bộ đề:** `exam-ktpm-lms-ch05`
- **Số lượng câu hỏi:** **40 câu**
- **Phân bổ nguồn đáp án:** 40 câu chính thức từ LMS Moodle · 0 câu lời giải AI (gốc không kèm đáp án)
- **Môn học:** Nhập môn Công nghệ phần mềm (IT3180 — HUST)

Tổng hợp 40 câu hỏi trắc nghiệm (bài học 5.1–5.4 và Quiz Kết thúc chương 5). Đã tái tạo **3 sơ đồ SVG** cho câu phân nhánh (`Branching`), mô hình VCS tập trung (`Centralized VCS`), và thao tác `check-out` / `check-in`.

---

### Câu 1 (`q-ktpm-lms-0501-001`)

Lựa chọn nào có thể được chỉ định để quản lý cấu hình trong quy trình quản lý cấu hình?

- **A.** Design specification, Activity diagrams
- **B.** Tất cả các phương án còn lại
- **C.** Project plan, Requirement specification, Class diagrams
- **D.** Source Code, Test Plan, Test Script, Test results

- **Đáp án:** **B.** Tất cả các phương án còn lại
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Mọi sản phẩm tạo ra trong vòng đời phần mềm (kế hoạch dự án, SRS, thiết kế, UML, mã nguồn, test plan/script/results) đều có thể được đưa vào quản lý cấu hình (SCI).

---

### Câu 2 (`q-ktpm-lms-0501-002`)

Thay đổi của phần mềm có thể ảnh hưởng đến các sản phẩm nào?

- **A.** Các tài liệu trong quá trình phát triển phần mềm
- **B.** Tất cả các phương án còn lại
- **C.** Kế hoạch dự án
- **D.** Mã nguồn phần mềm

- **Đáp án:** **B.** Tất cả các phương án còn lại
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Một thay đổi phần mềm thường lan truyền tác động đến cả **mã nguồn**, **tài liệu phát triển** và **kế hoạch dự án**.

---

### Câu 3 (`q-ktpm-lms-0501-003`)

Lựa chọn nào phù hợp cho mô tả về ”gồm các nguyên tắc và kỹ thuật đánh giá và kiểm soát sự thay đổi đối với các sản phẩm phần mềm trong và sau quá trình kỹ thuật phần mềm”?

- **A.** Quản lý nhà thầu phụ
- **B.** Quản lý rủi ro dự án phần mềm
- **C.** Lập kế hoạch dự án phần mềm
- **D.** Quản lý cấu hình phần mềm

- **Đáp án:** **D.** Quản lý cấu hình phần mềm
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Đây là định nghĩa chuẩn của **Quản lý cấu hình phần mềm (SCM — Software Configuration Management)**: đánh giá, theo dõi và kiểm soát mọi thay đổi đối với các sản phẩm phần mềm.

---

### Câu 4 (`q-ktpm-lms-0501-004`)

Mô tả nào sau đây không thể hiện sự tiến hóa của phần mềm?

- **A.** Các thành viên của nhóm dự án làm việc đồng thời trên phần mềm đang thay đổi
- **B.** Các sản phẩm được tạo ra trong quá trình phát triển phần mềm chỉ có một phiên bản duy nhất
- **C.** Phần mềm có thể thay đổi liên tục
- **D.** Nhiều yếu tố khác nhau được tạo ra trong suốt thời gian của dự án

- **Đáp án:** **B.** Các sản phẩm được tạo ra trong quá trình phát triển phần mềm chỉ có một phiên bản duy nhất
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong thực tế tiến hóa phần mềm, các sản phẩm (mã nguồn, tài liệu) liên tục sinh ra **nhiều phiên bản**, không bao giờ chỉ có một phiên bản duy nhất.

---

### Câu 5 (`q-ktpm-lms-0501-005`)

Những thay đổi của phần mềm có thể là?

- **A.** Thay đổi yêu cầu nghiệp vụ
- **B.** Thay đổi trong nhóm phát triển
- **C.** Tất cả các phương án còn lại
- **D.** Thay đổi yêu cầu người dùng

- **Đáp án:** **C.** Tất cả các phương án còn lại
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Thay đổi phần mềm có thể bắt nguồn từ yêu cầu nghiệp vụ, yêu cầu người dùng, lẫn biến động nhân sự/cấu trúc trong nhóm phát triển.

---

### Câu 6 (`q-ktpm-lms-0502-001`)

Vai trò chịu trách nhiệm xác định các mục cấu hình và xác định các thủ tục để tạo các sự tăng trưởng và các bản phát hành?

- **A.** Tất cả các phương án còn lại
- **B.** Lập trình viên
- **C.** Người quản lý cấu hình
- **D.** Ban kiểm soát thay đổi

- **Đáp án:** **C.** Người quản lý cấu hình
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Người quản lý cấu hình (Configuration Manager)** chịu trách nhiệm xác định các mục cấu hình (SCI) và quy trình tạo bản tăng trưởng/bản phát hành (CCB chỉ duyệt/từ chối yêu cầu thay đổi).

---

### Câu 7 (`q-ktpm-lms-0502-002`)

Phương án nào phù hợp với mô tả về hoạt động đánh giá cấu hình phần mềm bổ sung cho việc xét duyệt kỹ thuật và đảm bảo rằng thay đổi đã được thực hiện đúng cách?

- **A.** Nhận dạng mục cấu hình (Configuration item identification)
- **B.** Báo cáo trạng thái cấu hình (Configuration status reporting)
- **C.** Kiểm soát thay đổi (Change control)
- **D.** Kiểm toán cấu hình (Configuration audit)

- **Đáp án:** **D.** Kiểm toán cấu hình (Configuration audit)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Kiểm toán cấu hình (Configuration Audit)** bổ sung cho xét duyệt kỹ thuật nhằm xác minh chính thức rằng các thay đổi đã được thực hiện đầy đủ, đúng chuẩn và phản ánh đúng trong tài liệu.

---

### Câu 8 (`q-ktpm-lms-0502-003`)

Nhận dạng mục cấu hình là một phần thiết yếu của quản lý cấu hình phần mềm. Mô tả nào phù hợp về nhận dạng mục cấu hình?

- **A.** Cung cấp thông tin lịch sử về nỗ lực phát triển và bảo trì trong suốt vòng đời của sản phẩm
- **B.** Phát hiện sự không nhất quán trong quá trình phát triển
- **C.** Mục cấu hình có một tập hợp các đặc trưng riêng biệt giúp xác định nó một cách duy nhất
- **D.** Đảm bảo rằng tại một thời điểm chỉ có một người đang trong quá trình tạo phiên bản mới cho một nhánh (branch) cụ thể

- **Đáp án:** **C.** Mục cấu hình có một tập hợp các đặc trưng riêng biệt giúp xác định nó một cách duy nhất
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Nhận dạng mục cấu hình (CI Identification) gắn cho mỗi thực thể một **định danh và tập thuộc tính riêng biệt** để phân biệt duy nhất trong toàn bộ hệ thống.

---

### Câu 9 (`q-ktpm-lms-0502-004`)

Kiểm soát thay đổi (Change control) có thể được kích hoạt bởi?

- **A.** Các lỗi được tìm thấy trong quá trình kiểm thử
- **B.** Phát hiện sự không nhất quán trong quá trình phát triển
- **C.** Các thay đổi yêu cầu của khách hàng
- **D.** Tất cả các lựa chọn còn lại đều đúng

- **Đáp án:** **D.** Tất cả các lựa chọn còn lại đều đúng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Quy trình **kiểm soát thay đổi (Change Control)** có thể được kích hoạt từ yêu cầu khách hàng, lỗi phát hiện khi kiểm thử, hoặc sự không nhất quán phát hiện trong quá trình phát triển.

---

### Câu 10 (`q-ktpm-lms-0502-005`)

Lựa chọn nào đảm bảo rằng sự phát triển của hệ thống là một quá trình được quản lý và ưu tiên dành cho những thay đổi cấp bách nhất và tiết kiệm chi phí?

- **A.** Kiểm soát phiên bản (Version control)
- **B.** Tất cả các lựa chọn còn lại đều không đúng
- **C.** Kiểm toán cấu hình (Configuration audit)
- **D.** Kiểm soát thay đổi (Change control)

- **Đáp án:** **D.** Kiểm soát thay đổi (Change control)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Kiểm soát thay đổi (Change Control)** đảm bảo mọi đề xuất sửa đổi được đánh giá tác động, chi phí và ưu tiên thực hiện những thay đổi cấp bách/hiệu quả nhất.

---

### Câu 11 (`q-ktpm-lms-0503-001`)

Phân nhánh phiên bản (version branching) được sử dụng cho?

- **A.** Tất cả các lựa chọn còn lại đều đúng
- **B.** Thay đổi đồng thời trên các thành phần mã nguồn
- **C.** Phát triển thử nghiệm tính năng mới của phần mềm
- **D.** Đường phát triển độc lập của các lập trình viên

- **Đáp án:** **A.** Tất cả các lựa chọn còn lại đều đúng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Phân nhánh (branching)** phục vụ đồng thời nhiều mục tiêu: phát triển độc lập của các lập trình viên, thay đổi song song trên cùng thành phần, và thử nghiệm tính năng mới mà không làm hỏng nhánh chính.

---

### Câu 12 (`q-ktpm-lms-0503-002`)

Trong quá trình làm việc với công cụ quản lý phiên bản, chuỗi hoạt động nào là phù hợp để chỉnh sửa tệp mã nguồn hiện có?

- **A.** Check-out, thực hiện sửa đổi tệp mã nguồn ở phía máy chủ và check-in
- **B.** Check-in, sửa đổi bản sao của tệp mã nguồn trên máy cục bộ và check-out
- **C.** Check-out, sửa đổi bản sao của tệp mã nguồn trên máy cục bộ và check-in
- **D.** Check-in, thực hiện sửa đổi tệp mã nguồn ở phía máy chủ và check-out

- **Đáp án:** **C.** Check-out, sửa đổi bản sao của tệp mã nguồn trên máy cục bộ và check-in
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Chu trình làm việc chuẩn với VCS: **check-out** (lấy bản sao về máy) → **sửa đổi cục bộ** → **check-in** (đưa thay đổi trở lại kho lưu trữ).

---

### Câu 13 (`q-ktpm-lms-0503-003`)

Trong hệ thống quản lý phiên bản, các hoạt động phân nhánh và hợp nhất phiên bản (version branching and merging) được thể hiện bằng cấu trúc được gọi là?

- **A.** Version Graph
- **B.** History Tree
- **C.** Các lựa chọn còn lại đều không đúng
- **D.** Structure Chart

- **Đáp án:** **A.** Version Graph
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Quan hệ phân nhánh (branching) và hợp nhất (merging) giữa các phiên bản tạo thành một đồ thị có hướng gọi là **Version Graph (đồ thị phiên bản)**.

---

### Câu 14 (`q-ktpm-lms-0503-004`)

Trong các hệ thống quản lý phiên bản, lựa chọn nào mô tả phù hợp cho thao tác check-in?

- **A.** Nhà phát triển sao chép những thành phần cần sử dụng hoặc sửa đổi từ kho lưu trữ vào không gian làm việc riêng
- **B.** Hợp nhất các nhánh phiên bản để tạo phiên bản mới của thành phần bao gồm tất cả các thay đổi đã được thực hiện
- **C.** Các lựa chọn còn lại đều không đúng
- **D.** Nhà phát triển hoàn thành các thay đổi của mình trên không gian làm việc riêng, các thành phần đã thay đổi sẽ được trả lại vào kho lưu trữ

- **Đáp án:** **D.** Nhà phát triển hoàn thành các thay đổi của mình trên không gian làm việc riêng, các thành phần đã thay đổi sẽ được trả lại vào kho lưu trữ
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Check-in** (commit/push) là thao tác trả lại các thành phần đã chỉnh sửa từ không gian làm việc riêng (workspace) về **kho lưu trữ (repository)**. (A là mô tả của *check-out*, B là *merging*.)

---

### Câu 15 (`q-ktpm-lms-0503-005`)

Phát biểu nào sau đây là không chính xác?

- **A.** Một không gian làm việc (workspace) có thể bắt nguồn từ một kho lưu trữ (repository)
- **B.** Một không gian làm việc (workspace) có thể bắt nguồn từ cấu hình được bảo tồn của một không gian làm việc khác
- **C.** Kho lưu trữ dự án (repository) duy trì phiên bản ”chính” của tất cả các thành phần phần mềm
- **D.** Duy trì một hệ thống tệp (file system) dưới dạng vùng làm việc sẽ tiết kiệm không gian hơn so với sử dụng không gian làm việc (workspace)

- **Đáp án:** **D.** Duy trì một hệ thống tệp (file system) dưới dạng vùng làm việc sẽ tiết kiệm không gian hơn so với sử dụng không gian làm việc (workspace)
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Phát biểu D **sai**: việc nhân bản cả hệ thống tệp làm vùng làm việc thường **tốn nhiều không gian hơn** cơ chế quản lý workspace/delta của VCS.

---

### Câu 16 (`q-ktpm-lms-0504-001`)

Điều nào sau đây cần được xem xét khi lựa chọn công cụ quản lý cấu hình phần mềm?

- **A.** Tất cả các phương án còn lại
- **B.** Môi trường phát triển
- **C.** Yêu cầu phần cứng
- **D.** Hỗ trợ hệ điều hành

- **Đáp án:** **A.** Tất cả các phương án còn lại
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Khi lựa chọn công cụ SCM cần cân nhắc toàn diện cả môi trường phát triển, yêu cầu phần cứng và hệ điều hành hỗ trợ.

---

### Câu 17 (`q-ktpm-lms-0504-002`)

Cơ chế làm việc của hệ thống quản lý phiên bản Git?

- **A.** Git không lưu trữ những thay đổi được thực hiện đối với từng tệp theo thời gian mà ghi đè dữ liệu lên tệp cũ
- **B.** Git lưu trữ dữ liệu dưới dạng một tập hợp các tệp và những thay đổi được thực hiện đối với từng tệp theo thời gian
- **C.** Git lưu trữ dữ liệu như một luồng các ảnh chụp nhanh (stream of snapshots) trạng thái của dự án theo thời gian
- **D.** Tất cả các phương án còn lại đều không đúng

- **Đáp án:** **C.** Git lưu trữ dữ liệu như một luồng các ảnh chụp nhanh (stream of snapshots) trạng thái của dự án theo thời gian
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Điểm khác biệt nền tảng của **Git** so với nhiều VCS cũ là lưu trữ dữ liệu như **một luồng các ảnh chụp nhanh (stream of snapshots)** toàn bộ trạng thái dự án tại mỗi lần commit.

---

### Câu 18 (`q-ktpm-lms-0504-003`)

Git là gì?

- **A.** Tên gọi tắt của GitHub
- **B.** Một nền tảng kho lưu trữ (repository) từ xa
- **C.** Một ngôn ngữ lập trình
- **D.** Một hệ thống kiểm soát phiên bản

- **Đáp án:** **D.** Một hệ thống kiểm soát phiên bản
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Git** là một **hệ thống kiểm soát phiên bản phân tán (DVCS)**, còn GitHub mới là nền tảng lưu trữ repository từ xa dựa trên Git.

---

### Câu 19 (`q-ktpm-lms-0504-004`)

Lựa chọn nào phù hợp với mô tả về vùng tổ chức hay khu vực trung gian (staging area) trong hệ thống quản lý phiên bản Git?

- **A.** Khu vực các nhà phát triển làm việc trực tiếp để thay đổi, cập nhật tệp tin
- **B.** Tất cả các phương án còn lại đều đúng
- **C.** Khu vực sẽ lưu trữ những thay đổi trên tập tin để nó có thể được commit
- **D.** Khu vực này là nơi Git lưu trữ siêu dữ liệu và cơ sở dữ liệu đối tượng cho dự án. Đây là thứ được sao chép khi thực hiện lệnh clone kho lưu trữ từ máy tính khác hoặc kho lưu trữ từ xa trên đám mây

- **Đáp án:** **C.** Khu vực sẽ lưu trữ những thay đổi trên tập tin để nó có thể được commit
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Staging area (Index)** là khu vực trung gian dùng để gom và đánh dấu những thay đổi sẵn sàng được đóng gói vào bản commit tiếp theo. (A là Working Directory, D là `.git` repository.)

---

### Câu 20 (`q-ktpm-lms-0504-005`)

Một chức năng phần mềm đã được lập trình viên xây dựng không chính xác. Tính năng nào của công cụ quản lý phiên bản có thể được sử dụng để theo vết người lập trình và phiên bản được phát triển?

- **A.** Tất cả các phương án còn lại
- **B.** Branching
- **C.** Merging
- **D.** History log

- **Đáp án:** **D.** History log
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **History log** (ví dụ `git log`, `git blame`) lưu vết toàn bộ tác giả, thời điểm, thông điệp và phiên bản đã thay đổi mã nguồn.

---

### Câu 21 (`q-ktpm-lms-ch05-end-001`)

Mục đích chính của việc báo cáo trạng thái cấu hình / kiểm kê trạng thái là để?

- **A.** Cung cấp một hoặc nhiều mục cấu hình phần mềm và sự chấp thuận của các mục cấu hình thu được thông qua đánh giá kỹ thuật chính thức
- **B.** Đảm bảo rằng việc kiểm soát của bên thứ ba được thực hiện
- **C.** Đánh giá hiệu suất của các nhà phát triển phần mềm
- **D.** Đảm bảo rằng thông tin thay đổi được truyền đạt giữa tất cả những người có liên quan

- **Đáp án:** **D.** Đảm bảo rằng thông tin thay đổi được truyền đạt giữa tất cả những người có liên quan
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Báo cáo trạng thái cấu hình (Configuration Status Reporting)** trả lời các câu hỏi *chuyện gì đã xảy ra, ai làm, khi nào và ảnh hưởng gì* để **truyền đạt thông tin thay đổi tới mọi bên liên quan**.

---

### Câu 22 (`q-ktpm-lms-ch05-end-002`)

Khi một sản phẩm của quá trình phát triển phần mềm được xét duyệt chính thức trở thành baseline thì nó sẽ không được thay đổi tiếp sau đó?

- **A.** Sai
- **B.** Đúng

- **Đáp án:** **A.** Sai
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Sai.** Baseline vẫn **có thể thay đổi** nhưng phải đi qua **quy trình kiểm soát thay đổi chính thức** (Change Control) để tạo ra baseline mới (v1.1, v2.0…), không được sửa tự do.

---

### Câu 23 (`q-ktpm-lms-ch05-end-003`)

Mô tả phù hợp cho việc tìm kiếm các mục cấu hình phần mềm?

- **A.** Tất cả mọi thực thể (các tệp tin, tài liệu,...) trong dự án đều cần được định cấu hình
- **B.** Các mục cấu hình phần mềm chỉ bao gồm các thông số phần cứng và cấu hình mạng cần thiết để triển khai vận hành phần mềm
- **C.** Xác định một lược đồ đặt tên thực thể để định danh cho các mục cấu hình phần mềm
- **D.** Các mục cấu hình phần mềm chỉ bao gồm các tệp tin mã nguồn của phần mềm

- **Đáp án:** **C.** Xác định một lược đồ đặt tên thực thể để định danh cho các mục cấu hình phần mềm
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Bước xác định/tìm kiếm SCI bao gồm việc thiết lập **lược đồ đặt tên và định danh nhất quán** cho từng mục cấu hình (không phải mọi tệp rác đều đưa vào SCI).

---

### Câu 24 (`q-ktpm-lms-ch05-end-004`)

Quản lý cấu hình hỗ trợ kiểm soát thay đổi bằng cách?

- **A.** Ánh xạ cơ sở hạ tầng tới các ứng dụng và quy trình kinh doanh
- **B.** Đánh giá tác động của lỗi dịch vụ và tìm kiếm nguyên nhân liên quan
- **C.** Đánh giá chi phí và tác động liên quan đến sự thay đổi
- **D.** Xác định xu hướng và nguyên nhân gốc rễ

- **Đáp án:** **C.** Đánh giá chi phí và tác động liên quan đến sự thay đổi
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** SCM giúp **đánh giá chi phí và phạm vi tác động** (những tệp/tài liệu nào bị ảnh hưởng) trước khi phê duyệt một yêu cầu thay đổi.

---

### Câu 25 (`q-ktpm-lms-ch05-end-005`)

Câu lệnh để thu được thông tin phiên bản Git đã cài đặt là gì?

- **A.** git help version
- **B.** getGitVersion
- **C.** gitVersion
- **D.** git –version

- **Đáp án:** **D.** git –version
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Lệnh kiểm tra phiên bản Git đã cài trên máy là **`git --version`** (đề LMS hiển thị dấu gạch dài `–version`).

---

### Câu 26 (`q-ktpm-lms-ch05-end-006`)

Thuật ngữ nào sau đây phù hợp nhất với phát biểu ”Sự kết hợp các nhánh phiên bản để tạo phiên bản mới của thành phần bao gồm tất cả các thay đổi đã được thực hiện”?

- **A.** Codeline
- **B.** Baseline
- **C.** Branching
- **D.** Merging

- **Đáp án:** **D.** Merging
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Việc hợp nhất các nhánh phiên bản thành một phiên bản mới tích hợp tất cả thay đổi được gọi là **Merging (hợp nhất)**.

---

### Câu 27 (`q-ktpm-lms-ch05-end-007`)

Mô tả nào thể hiện sự cần thiết của quản lý cấu hình phần mềm?

- **A.** Các hoạt động trong quản lý cấu hình phần mềm làm cho quy trình phát triển phần mềm phức tạp hơn
- **B.** Quản lý cấu hình phần mềm cho phép các nhà phát triển theo dõi các thay đổi và khôi phục bất kỳ thay đổi nào khi gặp sự cố
- **C.** Quản lý cấu hình phần mềm yêu cầu các vai trò mới trong quy trình quản lý dự án
- **D.** Quản lý cấu hình phần mềm truyền bá các thay đổi trong các phiên bản chỉ dành cho người quản lý dự án

- **Đáp án:** **B.** Quản lý cấu hình phần mềm cho phép các nhà phát triển theo dõi các thay đổi và khôi phục bất kỳ thay đổi nào khi gặp sự cố
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Lợi ích thiết yếu của SCM là giúp lập trình viên **theo dõi toàn bộ lịch sử thay đổi và khôi phục (rollback)** về phiên bản ổn định khi có sự cố.

---

### Câu 28 (`q-ktpm-lms-ch05-end-008`)

Phần mềm hiện tại đang phát hành phiên bản 2.0.0. Nhà phát triển đã thực hiện sửa một lỗi (bug) nhỏ trong mã nguồn nhằm khắc phục việc hiển thị không chính xác của một nút bấm trên giao diện. Định danh phiên bản nào phù hợp để gán cho phần mềm sau thao tác sửa lỗi này?

- **A.** 3.0.0
- **B.** 1.2.1
- **C.** 2.0.1
- **D.** 2.1.0

- **Đáp án:** **C.** 2.0.1
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Theo chuẩn **Semantic Versioning (`MAJOR.MINOR.PATCH`)**: sửa một lỗi nhỏ không phá vỡ tương thích thì tăng số **PATCH** → từ `2.0.0` lên **`2.0.1`**.

---

### Câu 29 (`q-ktpm-lms-ch05-end-009`)

Đặc trưng của hệ thống kiểm soát phiên bản?

- **A.** Ghi lại lịch sử thay đổi
- **B.** Sử dụng các cơ chế lưu trữ phiên bản hiệu quả
- **C.** Định danh phiên bản và bản phát hành
- **D.** Tất cả các phương án còn lại

- **Đáp án:** **D.** Tất cả các phương án còn lại
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Hệ thống kiểm soát phiên bản (VCS) hội tụ đủ 3 đặc trưng: ghi lịch sử thay đổi, lưu trữ phiên bản hiệu quả (delta/snapshot/nén), và định danh phiên bản/bản phát hành.

---

### Câu 30 (`q-ktpm-lms-ch05-end-010`)

Trong hệ thống quản lý phiên bản Git, mô tả nào phù hợp cho trạng thái Staged của tệp tin?

- **A.** Tất cả các lựa chọn còn lại đều không đúng
- **B.** Dữ liệu (các thay đổi) đã được lưu trữ an toàn trong kho lưu trữ cục bộ
- **C.** Đánh dấu tệp tin đã được chỉnh sửa trong phiên bản hiện tại để đưa vào snapshot lần commit tiếp theo
- **D.** Tệp tin chưa được theo dõi phiên bản

- **Đáp án:** **C.** Đánh dấu tệp tin đã được chỉnh sửa trong phiên bản hiện tại để đưa vào snapshot lần commit tiếp theo
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trạng thái **Staged** (`git add`) đánh dấu các thay đổi hiện tại đã sẵn sàng để đưa vào snapshot của **lần commit tiếp theo**.

---

### Câu 31 (`q-ktpm-lms-ch05-end-011`)

Phát triển phiên bản 1.2 của thực thể obj thành các phiên bản 1.3 và 2.0 như hình minh họa trong hệ thống quản lý phiên bản được gọi là?

![](../diagrams/svg-ktpm-lms-ch05-vcs-branching.svg)

- **A.** Merging
- **B.** Branching
- **C.** Check-in
- **D.** Check-out

- **Đáp án:** **B.** Branching
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Từ phiên bản `obj 1.2` tách thành 2 hướng phát triển song song `obj 1.3` và `obj 2.0`. Đây là thao tác **Branching (phân nhánh)**.

---

### Câu 32 (`q-ktpm-lms-ch05-end-012`)

Phương án nào có thể được xác định là mục cấu hình phần mềm (Software Configuration Item)?

- **A.** Tài liệu thiết kế phần mềm, tài liệu hướng dẫn sử dụng
- **B.** Tài liệu đặc tả yêu cầu phần mềm
- **C.** Trình điều khiển cho các trường hợp kiểm thử
- **D.** Tất cả các phương án còn lại

- **Đáp án:** **D.** Tất cả các phương án còn lại
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Tất cả các tài liệu thiết kế, hướng dẫn sử dụng, SRS và mã điều khiển kiểm thử (test driver) đều có thể là **Software Configuration Item (SCI)**.

---

### Câu 33 (`q-ktpm-lms-ch05-end-013`)

Nhiệm vụ nào sau đây không phải là một phần của quản lý cấu hình phần mềm (SCM)?

- **A.** Project planning
- **B.** Version control
- **C.** Change control
- **D.** Configuration status reporting

- **Đáp án:** **A.** Project planning
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Lập kế hoạch dự án (Project planning)** thuộc quản lý dự án (Ch.4), không thuộc các nhiệm vụ lõi của SCM (Identification, Version Control, Change Control, Status Reporting, Audit).

---

### Câu 34 (`q-ktpm-lms-ch05-end-014`)

Hệ thống quản lý phiên bản như hình minh họa được gọi là?

![](../diagrams/svg-ktpm-lms-ch05-vcs-centralized.svg)

- **A.** Tất cả các lựa chọn còn lại đều không đúng
- **B.** Hệ thống quản lý phiên bản phân tán
- **C.** Hệ thống quản lý phiên bản tập trung
- **D.** Hệ thống chia sẻ tệp tin

- **Đáp án:** **C.** Hệ thống quản lý phiên bản tập trung
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Sơ đồ chỉ có **một Repository duy nhất đặt trên Server** trung tâm; mọi máy trạm (`PC #1, #2, #3`) chỉ giữ bản sao làm việc (`Working copy`) và đồng bộ `update`/`commit` trực tiếp với Server. Đây là **hệ thống quản lý phiên bản tập trung (Centralized VCS)**, như SVN/CVS.

---

### Câu 35 (`q-ktpm-lms-ch05-end-015`)

Các từ khóa có thể điền vào vị trí A, B theo thứ tự trong hình minh họa các thao tác của hệ thống quản lý phiên bản?

![](../diagrams/svg-ktpm-lms-ch05-checkout-checkin.svg)

- **A.** get, set
- **B.** copy, paste
- **C.** check-in, check-out
- **D.** check-out, check-in

- **Đáp án:** **D.** check-out, check-in
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Mũi tên **A** đưa `Original component (Revision X)` từ môi trường lưu trữ sang môi trường phát triển để chỉnh sửa → **`check-out`**. Mũi tên **B** trả `Modified component (Revision X + 1)` về lại môi trường lưu trữ → **`check-in`**.

---

### Câu 36 (`q-ktpm-lms-ch05-end-016`)

Trong khóa học này, thuật ngữ SCM là viết tắt cho?

- **A.** Software Change Management
- **B.** Supply Chain Management
- **C.** System Crossover Management
- **D.** Software Configuration Management

- **Đáp án:** **D.** Software Configuration Management
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Trong môn IT3180, **SCM** là viết tắt của **Software Configuration Management** (Quản lý cấu hình phần mềm).

---

### Câu 37 (`q-ktpm-lms-ch05-end-017`)

Câu lệnh để lấy trạng thái hiện tại của kho lưu trữ trong Git là gì?

- **A.** –status git
- **B.** git status
- **C.** git getStatus
- **D.** git config –status

- **Đáp án:** **B.** git status
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Lệnh kiểm tra trạng thái các tệp đang sửa/staged/untracked trong Git là **`git status`**.

---

### Câu 38 (`q-ktpm-lms-ch05-end-018`)

Trong hệ thống quản lý phiên bản, thao tác nào đảm bảo rằng những thay đổi trên một tệp mã nguồn được thực hiện bởi một nhà phát triển sẽ có sẵn cho tất cả những nhà phát triển khác?

- **A.** Branching
- **B.** Check-out
- **C.** Merging
- **D.** Check-in

- **Đáp án:** **D.** Check-in
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Thao tác **Check-in** đẩy các thay đổi từ không gian làm việc riêng vào kho lưu trữ chung, giúp các lập trình viên khác có thể cập nhật và sử dụng.

---

### Câu 39 (`q-ktpm-lms-ch05-end-019`)

Quản lý cấu hình phần mềm (SCM) nằm trong các hoạt động bao trùm (umbrella activities)?

- **A.** Đúng
- **B.** Sai

- **Đáp án:** **A.** Đúng
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** **Đúng.** Theo mô hình quy trình của Pressman, SCM (cùng với SQA, quản lý rủi ro, xét duyệt kỹ thuật…) là một **hoạt động bao trùm (umbrella activity)** diễn ra xuyên suốt vòng đời dự án.

---

### Câu 40 (`q-ktpm-lms-ch05-end-020`)

Câu lệnh trong Git để đặt email người dùng cho kho lưu trữ hiện tại là gì?

- **A.** git email
- **B.** git config email
- **C.** git email.user
- **D.** git config user.email

- **Đáp án:** **D.** git config user.email
- **Nguồn đáp án:** Đáp án chính thức từ tài liệu gốc (LMS Moodle)
- **Giải thích chi tiết:** Cú pháp Git chuẩn để cấu hình email tác giả cho kho lưu trữ hiện tại là **`git config user.email "<email>"`**.

---
