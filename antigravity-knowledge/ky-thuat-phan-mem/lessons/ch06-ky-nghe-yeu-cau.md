# Chương 6: Kỹ nghệ yêu cầu phần mềm & Mô hình hóa UML

- **ID bài học**: `les-ktpm-ch06`
- **Nguồn**: `input-materials/ky-thuat-phan-mem/lecture-note/03.-Tai-Lieu-Doc-IT3180.pdf` (tr. 142–186)
- **Phương pháp trích xuất**: `direct_text`

---

## 1. Khái niệm & phân loại yêu cầu (tr. 142–150)

- **Nguyên nhân thất bại lớn nhất của dự án PM**: **Yêu cầu không đầy đủ (13.1%)** và thiếu sự tham gia của người dùng (12.4%).
- **Tài liệu đầu ra**: **SRS** (*Software Requirement Specification*) — tiêu chí: rõ ràng, chính xác, phù hợp, đầy đủ, hoàn thiện; dùng làm cơ sở cho **kiểm thử chấp nhận** (*acceptance testing*).
- **Phân loại theo đặc tả**:
  - **Yêu cầu chức năng (*Functional Requirement*)**: mô tả hệ thống làm *gì* (giao dịch, dữ liệu, giao diện). Công cụ: DFD, FSM, Petri net, UML UC/AD.
  - **Yêu cầu phi chức năng (*Non-functional Requirement*)**: hiệu năng, độ tin cậy, tính khả chuyển, khả năng bảo trì, quy chuẩn tổ chức, tương thích hệ thống ngoài (*legacy*), nền tảng/HĐH/CSDL.
  - **Ràng buộc khác**: quy định tổ chức, luật pháp.
- **Quy trình phân tích**: Phỏng vấn → Brainstorming / JAD (*Joint Application Development*) / User story mapping → Phân tích hệ thống cũ → Phân tích bên liên quan → Thỏa thuận tính khả thi → Viết đặc tả SRS.

---

## 2. Mô hình hóa & UML 4+1 View (tr. 151–154)

- **UML (*Unified Modeling Language*)**: trực quan hóa, đặc tả, xây dựng và tài liệu hóa.
- **Mô hình 4+1 View (Kruchten)**: *Use-case view* (+1) kết nối 4 góc nhìn: *Logical view*, *Process view*, *Implementation/Development view*, *Deployment view*.
- **Cấu trúc tĩnh** (Class, Object, Package, Deployment) vs **Hành vi động** (Use-case, Activity, State machine, Interaction).

---

## 3. Các công cụ mô hình hóa trọng tâm (tr. 154–170)

### 3.1 Biểu đồ luồng dữ liệu — DFD (tr. 154–156)
- **4 thành phần**: *Thực thể ngoài (External Entity)*, *Tiến trình (Process — logic / vật lý)*, *Kho dữ liệu (Data Store — lưu trữ lâu dài)*, *Luồng dữ liệu (Data Flow — mũi tên)*.

### 3.2 Biểu đồ máy trạng thái — State Machine Diagram (tr. 156–159)
- Mô hình hóa sự chuyển trạng thái của **một đối tượng đơn** qua các sự kiện (vd. `Door`: *closed / opened / locked*; thang máy).
- Thành phần: *State*, *Initial state*, *Final state*, *Transition (sự kiện / điều kiện ràng buộc)*, *Self-transition*.

### 3.3 Biểu đồ thực thể – mối quan hệ — ERD (tr. 159–161)
- Mô hình hóa các thực thể dữ liệu (danh từ), mối quan hệ (động từ) và thuộc tính (danh từ) cho CSDL quan hệ.

### 3.4 Biểu đồ Ca sử dụng — UML Use Case Diagram (tr. 161–167) *(TRỌNG TÂM THI!)*
- **Actor (Tác nhân)**: vai trò nằm **ngoài hệ thống** (con người, thiết bị, hệ thống ngoài); đặt tên **danh từ chung, số ít**.
- **Use Case (UC)**: chuỗi hành động hoàn chỉnh trả về giá trị cho Actor (*phân biệt với Action đơn lẻ!*); đặt tên **Động từ + Danh từ** (ngoại lệ: *login, logout, sign-in, sign-out*).
- **Các mối quan hệ (hay bẫy trong đề thi!)**:

| Quan hệ | Ký hiệu & Chiều mũi tên | Ngữ nghĩa chính xác (UML 2) |
| --- | --- | --- |
| **Association** | Đường liền nối Actor ↔ UC (có thể có hướng) | Giao tiếp; nếu có hướng thì mũi tên xuất phát từ bên khởi tạo (*primary actor*) |
| **Generalization (Actor)** | Mũi tên tam giác rỗng: Con `──▷` Cha | Actor con kế thừa mọi liên kết với UC của Actor cha, có thể thay thế cha |
| **Generalization (UC)** | Mũi tên tam giác rỗng: UC con `──▷` UC cha | UC con kế thừa hành vi & tương tác của UC cha (là trường hợp chuyên biệt hơn) |
| **`<<include>>`** | Nét đứt: **A `──>` B** (`<<include>>`) | **Bắt buộc**: hành vi của **B luôn được chèn** vào A; **A không thể thực thi thiếu B** |
| **`<<extend>>`** | Nét đứt: **B `──>` A** (`<<extend>>`) *(ngược chiều include!)* | **Tùy chọn**: **B có thể mở rộng A** (hoặc không); A vẫn chạy độc lập được |

### 3.5 Biểu đồ hoạt động — Activity Diagram (tr. 168–171)
- Mô hình hóa luồng công việc/xử lý của UC (gồm *Action*, *Decision node*, *Fork/Join*, *Initial/Final node*). Lưu ý câu Đ/S hay thi: *một Activity Diagram có thể có **nhiều hơn 1** nút kết thúc!*
