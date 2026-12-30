@thay
# Tổng quan môn Kỹ thuật phần mềm

## Các chương nối với nhau thế nào

```mermaid
flowchart LR
  A[1. Tổng quan] --> B[2. Vòng đời]
  B --> C[3. Agile, Scrum]
  B --> D[4. Quản lý dự án]
  D --> E[5. Cấu hình, Git]
  B --> F[6. Yêu cầu]
  F --> G[7. Thiết kế]
  G --> H[8. Lập trình]
  H --> I[9. Kiểm thử, bảo trì]
```

Hàng dưới chính là các bước làm ra phần mềm, từ yêu cầu tới bảo trì.

## Học gì ở mỗi chương

| Chương | Cần làm được | Trang giáo trình |
|---|---|---|
| 1. Tổng quan | phân biệt phần mềm, công nghệ phần mềm, các bên liên quan | 11–27 |
| 2. Vòng đời | chọn mô hình phát triển hợp với dự án | 28–42 |
| 3. Agile, Scrum | nhớ vai trò, sự kiện, sản phẩm của Scrum | 43–62 |
| 4. Quản lý dự án | tính đường găng, xử lý rủi ro | 63–104 |
| 5. Cấu hình, Git | quy trình kiểm soát thay đổi, lệnh Git | 105–141 |
| 6. Yêu cầu | **vẽ use case**, viết đặc tả | 142–186 |
| 7. Thiết kế | **vẽ biểu đồ lớp**, nhận ra lỗi SOLID | 187–250 |
| 8. Lập trình | phong cách lập trình, tái cấu trúc | 251–279 |
| 9. Kiểm thử | **thiết kế ca kiểm thử** hộp trắng, hộp đen | 280–306 |

## Phần tự luận trong các đề đã có

Các đề tự luận trong kho đều xoay quanh một tình huống cửa hàng:

- vẽ biểu đồ use case từ đoạn mô tả
- viết đặc tả một use case
- vẽ biểu đồ lớp, áp dụng đa hình khi thêm loại mới
- thiết kế ca kiểm thử

Mỗi việc này có cách làm từng bước và ví dụ ở cuối chương 6, 7 và 9.
