# Chương 9: Đảm bảo chất lượng, Kiểm thử & Bảo trì phần mềm

- **ID bài học**: `les-ktpm-ch09`
- **Nguồn**: `input-materials/ky-thuat-phan-mem/lecture-note/03.-Tai-Lieu-Doc-IT3180.pdf` (tr. 280–306)
- **Phương pháp trích xuất**: `direct_text`

---

## 1. Chất lượng phần mềm & Mô hình chữ V (tr. 280–283)

- **Định nghĩa IEEE**: (1) mức độ đạt được các **yêu cầu kỹ thuật đặt ra** (*góc nhìn nhà phát triển*); (2) mức độ đáp ứng **mong đợi của khách hàng/người dùng** (*góc nhìn người dùng*).
- **Verification vs Validation** *(câu thi kinh điển!)*:
  - **Verification (Xác minh)**: *"Are we building the product **right**?"* — hệ thống có thỏa đặc tả từng pha không (góc nhìn nhà phát triển).
  - **Validation (Kiểm chứng)**: *"Are we building the **right** product?"* — sản phẩm có đúng nhu cầu người dùng không (góc nhìn người dùng).
- **4 mức kiểm thử theo thứ tự (từ nhỏ đến lớn)**:
  **Unit Testing** (*đơn vị*) → **Integration Testing** (*tích hợp*) → **System Testing** (*hệ thống*) → **Acceptance / Validation Testing** (*chấp nhận*).
- **Test case**: cặp `<input, expected outcome>`.

---

## 2. Kiểm thử hộp trắng — White-box Testing (tr. 283–293)

- Dựa trên **cấu trúc bên trong & mã nguồn** (*structural testing*), chủ yếu dùng ở **Unit & Integration Test**.
- **2 hướng**: Kiểm thử **luồng điều khiển (CFG)** và Kiểm thử **luồng dữ liệu** (def–use).
- **3 tiêu chí bao phủ luồng điều khiển (từ yếu đến mạnh)**:
  1. **Bao phủ lệnh (*Statement coverage*)** — *yếu nhất*: mọi câu lệnh (đỉnh CFG) chạy ít nhất 1 lần.
  2. **Bao phủ nhánh (*Branch/Decision coverage*)**: mỗi điều kiện rẽ nhánh chạy cả **True** lẫn **False**.
  3. **Bao phủ đường dẫn (*Path coverage*)** — *mạnh nhất*: mọi đường dẫn khả thi từ Start → End (chú ý loại bỏ đường dẫn mâu thuẫn không khả thi!).
- **4 bước giải bài tập**: (1) Vẽ CFG đánh số đỉnh → (2) Liệt kê đường dẫn/nhánh/lệnh theo yêu cầu → (3) Giải bất phương trình tìm `<input>` → (4) Ghi `<input, expected output>`.
- **Ví dụ trong giáo trình (tr. 290–292)** — Xét điểm học phần `qt, ck ∈ [0, 10]`, đạt nếu `qt*0.3 + ck*0.7 >= 4` và không điểm liệt (`>= 3`):
  - Path `1-2-3`: `<1, 5, false>`
  - Path `1-2-4-5`: `<2, 8, false>`
  - Path `1-2-4-6`: `<4, 8, true>`

---

## 3. Kiểm thử hộp đen — Black-box Testing (tr. 293–297)

- Dựa trên **đặc tả chức năng**, **không cần biết mã nguồn** (*functional testing*), chủ yếu dùng ở **System & Acceptance Test**.
- **4 kỹ thuật chính**:
  1. **Phân lớp tương đương (*Equivalence Partitioning*)**: chia miền input thành các lớp mà hệ thống hành xử như nhau, mỗi lớp chọn 1 giá trị đại diện (gồm cả lớp hợp lệ & không hợp lệ).
  2. **Phân tích giá trị biên (*Boundary Value Analysis*)**: khắc phục nhược điểm của phân lớp tương đương (lỗi hay rơi ở biên!).
  3. **Bảng quyết định (*Decision Table*)**: dùng khi nhiều điều kiện đầu vào phụ thuộc lẫn nhau.
  4. **Kiểm thử trạng thái (*State-based Testing*)**.
- **Ví dụ giáo trình (tr. 296–297)**: Toán & Lý $\in [0, 100]$, đỗ nếu Toán $\ge 70$, Lý $\ge 70$ và TB $\ge 80$ → chia bởi các đường Toán=70,100; Lý=70,100; TB=80 thành **7 vùng tương đương** → 7 test case.

---

## 4. Quy trình SQA & Bảo trì phần mềm (tr. 298–306)

- **SQA** tích hợp với: Quản lý dự án, Quản lý yêu cầu (**RTM — Requirement Traceability Matrix**), Quản lý cấu hình, Quản lý mã nguồn, Kiểm thử (3 hoạt động: *Quản lý → Chuẩn bị → Thực thi*).
- **4 hình thái bảo trì phần mềm**:
  1. **Tu sửa / Sửa chữa (*Corrective*)**: khắc phục lỗi tiềm ẩn/sai sót sau bàn giao.
  2. **Thích nghi (*Adaptive*)**: thích ứng với môi trường mới (HĐH, phần cứng, luật...).
  3. **Cải tiến (*Perfective / Enhancement*)**: nâng cấp hiệu năng, thêm tính năng mới.
  4. **Phòng ngừa (*Preventive*)**: tái cấu trúc/dọn dẹp để ngăn lỗi trong tương lai.
