# Chương 8: Xây dựng phần mềm, Phong cách lập trình & Refactoring

- **ID bài học**: `les-ktpm-ch08`
- **Nguồn**: `input-materials/ky-thuat-phan-mem/lecture-note/03.-Tai-Lieu-Doc-IT3180.pdf` (tr. 251–279)
- **Phương pháp trích xuất**: `direct_text`

---

## 1. Các công việc & mô thức lập trình (tr. 251–259)

- **3 công việc chính**:
  1. **Coding**: chuyển thiết kế chi tiết thành mã nguồn.
  2. **Documenting**: *tài liệu ngoài* (wiki, web hướng dẫn) và *tài liệu trong* (comment theo chuẩn Javadoc/Doxygen).
  3. **Unit Test**: kiểm thử từng đơn vị do chính đội phát triển thực hiện trong pha xây dựng.
- **Mô thức lập trình**:
  - *Imperative (hướng mệnh lệnh)*: Procedural, Structured, OOP.
  - *Declarative (hướng khai báo)*: Database-oriented (SQL).
- **6 bước quy trình xây dựng phần mềm**: (1) Phân tích yêu cầu (IPO, ROI) → (2) Thiết kế giải pháp (top-down / bottom-up) → (3) Chứng thực thiết kế (*desk check*) → (4) Cài đặt → (5) Kiểm thử / Debug & beta → (6) Viết tài liệu & loại bỏ *dead code*.

---

## 2. Phong cách lập trình — Coding Convention (tr. 260–268)

- **4 quy tắc chung**: (1) **Nhất quán** (*consistency*), (2) **Khúc triết** (mỗi hàm 1 mục tiêu, ngắn, thường **< 6 tham số**), (3) **Rõ ràng** (comment đầu hàm/đoạn), (4) **Bao đóng** (không gây side effect ngoài giá trị trả về; không đổi biến đếm trong vòng lặp).
- **Cấu trúc & biểu thức**: thụt lề đúng (tránh lỗi *dangling else*!), dùng ngoặc đơn rõ ràng khi trộn `=` và `!=` (vd. `while ((c = getchar()) != EOF)`).

---

## 3. Tái cấu trúc mã nguồn (Refactoring) & Rà soát mã (tr. 269–279)

- **Định nghĩa**: Thay đổi cấu trúc bên trong mã nguồn để sạch hơn, dễ hiểu/bảo trì hơn **mà KHÔNG làm thay đổi hành vi bên ngoài** của chương trình.
- **3 thời điểm cần refactor**: khi thêm tính năng mới, khi debug sửa lỗi, trong quá trình **rà soát mã nguồn** (*code review*).
- **Checklist sau refactor** *(hay thi!)*:
  1. Code đã dễ đọc, dễ hiểu hơn chưa; phương thức dài đã tách nhỏ chưa?
  2. **Không thêm chức năng mới** trong quá trình refactor!
  3. **Tất cả các kiểm thử (test) đều phải PASS** sau khi refactor.
- **Code Smells tiêu biểu (Martin Fowler, tr. 272–273)**:
  - *Duplicate Code* (mã trùng lặp — copy & paste)
  - *Long Method* (phương thức quá dài)
  - *Large Class* (lớp lớn, giảm cohesion)
  - *Long Parameter List* (quá nhiều tham số)
  - **Divergent Change** (*many-to-one*: nhiều thay đổi khác loại tác động lên **1 lớp**) vs **Shotgun Surgery** (*one-to-many*: 1 thay đổi tác động lên **nhiều lớp**!)
  - *Lazy Class* (lớp lười), *Speculative Generality* (tổng quát hóa suy đoán thừa), *Temporary Field* (trường tạm thời).
- **Kỹ thuật mẫu trong giáo trình**: *Replace Null with Null Object* (Bài 8.4), *Replace Conditional with Polymorphism* (Bài 8.5).
- **2 kỹ thuật rà soát mã nguồn (Code Review, tr. 274)**:
  - **Inspection / Formal Technical Review** (*chính thống*): có checklist chuẩn bị trước, họp do người **không phải tác giả** dẫn dắt, có báo cáo follow-up.
  - **Walkthrough** (*không chính thống*): không cần chuẩn bị trước, do **tác giả** dẫn dắt, chi phí thấp, thiên về đào tạo.
