# Phân tích đề thi các năm — Kỹ thuật phần mềm (IT3180)

- **Nguồn phân tích**: 9 tài liệu trong `input-materials/ky-thuat-phan-mem/past-exam/`
- **Dữ liệu chi tiết**: [../questions/past-exams.json](../questions/past-exams.json), [../questions/quiz-collections.json](../questions/quiz-collections.json)

## 1. Tổng hợp cấu trúc các đề thi hiện có

| Kỳ thi / Tài liệu | Loại | Số trang | Hình ảnh / Scan | Điểm lưu ý chính |
| --- | --- | ---: | --- | --- |
| **Cuối kỳ 20191** | Trắc nghiệm (4đ) + Tự luận (6đ) | 7 | Digital (0 ảnh) | Hỏi chuẩn mô hình Waterfall, thứ tự kiểm thử (Unit → Integration → System → Acceptance), phân tích/thiết kế |
| **Cuối kỳ 20211** | Trắc nghiệm online (20 câu, 30p) | 25 | Ảnh chụp màn hình (23 trang render) | Rất nhiều câu đọc **Class Diagram** (`Flat - Leasing Contract - Tenant`), Use Case UML 2 |
| **Cuối kỳ 20221 (kíp 3.1)** | Lý thuyết MOOC (daotao.ai) | 19 | Digital + 9 ảnh UML | Yêu cầu chức năng/phi chức năng, DFD, Waterfall/Incremental/Spiral/Agile Scrum, Baseline/SCM, Class Diagram, thiết kế chi tiết, Verification vs Validation |
| **Thi thử 20221** | Trắc nghiệm + Tự luận | 22 | 15 trang scan (có khoanh tay SV) | **Cảnh báo**: vòng tròn đỏ là ghi chú thí sinh, *không* phải đáp án chính thức |
| **Giữa kỳ 20231 (lớp 144913)** | Trắc nghiệm 45p (kiểu multi-statement) + Tự luận | 7 | Digital + 12 ảnh UML (đã render cả 7 trang) | Rất nặng **ngữ nghĩa UML 2**: 4+1 view, `<<include>>`, `<<extend>>`, kế thừa Actor/UC, bội số (multiplicity) trên association |
| **Tự luận cuối kỳ 20232** *(tên file ghi `20231`!)* | Tự luận 30p (ngày thi 18/01/2024) | 2 | Scan (đã đọc trực quan 100%) | **Q1 (1.5đ)**: kế thừa Actor & UC; **Q2a (2.0đ)**: vẽ UC đặt hàng CD/DVD/Book; **Q2b (1.5đ)**: xác định quan hệ Class Diagram (Dependency / Association / Aggregation / Composition / Generalization / Realization) |
| **Lời giải tự luận 20232** (`.docx`) | Lời giải & lưu ý chấm | — | 3 sơ đồ gốc (đã trích xuất PNG) | Phân biệt **UC vs Action**; code Java phân biệt Association / Aggregation / Composition |

## 2. Chủ đề xuất hiện lặp lại nhiều nhất (Ưu tiên ôn thi cao)

1. **UML 2 Use Case Diagram** *(rất nặng cả trắc nghiệm lẫn tự luận!)*:
   - Ngữ nghĩa `<<include>>` vs `<<extend>>` (cẩn thận **chiều mũi tên**!).
   - Kế thừa giữa **Actor** và kế thừa giữa **Use Case**.
   - Bội số (*multiplicity*) trên đường association giữa Actor và UC.
   - Phân biệt **Use Case** (chuỗi hành động liên tiếp) và **Action** (bước đơn lẻ).
2. **UML Class Diagram & 4 mối quan hệ cơ bản**:
   - Thứ tự độ chặt: **Dependency** < **Association** < **Aggregation** < **Composition**.
   - Đọc multiplicity (bài kinh điển `Flat — Leasing Contract — Tenant` xuất hiện cả đề 20211 và 20221!).
   - Chuyển đổi qua lại giữa mô tả code Java và quan hệ UML (xem `giai_tluan_20232.docx`).
3. **Vòng đời & Mô hình phát triển phần mềm (Ch.2 & Ch.3)**:
   - Waterfall vs Modified Waterfall vs Incremental vs Spiral vs WINWIN Spiral vs V-Model vs RAD vs Prototyping.
   - 4 giá trị Tuyên ngôn Agile; đặc trưng Scrum (không có vai trò *Tester* riêng biệt!).
4. **Kỹ nghệ yêu cầu & DFD / ERD / State Machine (Ch.6)**:
   - Yêu cầu chức năng (*Functional*) vs Phi chức năng (*Non-functional*: bảo trì, khả chuyển, hiệu năng...).
   - Thành phần DFD (External Entity, Process, Data Store, Data Flow).
5. **Quản lý cấu hình (Ch.5) & Kiểm thử (Ch.9)**:
   - Định nghĩa `Baseline`, `SCI`, lệnh `Git`.
   - **Verification** (*xác minh*: làm đúng cách không?) vs **Validation** (*kiểm chứng*: làm đúng thứ khách hàng cần không?).
   - Kiểm thử hộp trắng (CFG, bao phủ lệnh/nhánh) và hộp đen (phân lớp tương đương, giá trị biên).

## 3. Lưu ý độ tin cậy đáp án
- **Quiz 100 câu (Phần 1, 20231)**: Điểm gốc **100/100** → nguồn đáp án đáng tin cậy cao.
- **Quiz cô Mai Anh (Phần 1)**: Có biểu tượng ✓ hệ thống → đáng tin cậy cao.
- **Đề thi 20191 / 20211 / 20221 / 20231 GK / 20221 mock**: Không kèm đáp án chính thức từ giảng viên → lưu `answer_status: "not_provided"` để người học tự luyện và đối chiếu giáo trình.
