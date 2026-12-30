@nhớ **Hai giai đoạn:** thiết kế kiến trúc rồi thiết kế chi tiết.
@nhớ **Mục tiêu:** gắn kết cao, phụ thuộc thấp.
@nhớ **Thiết kế xấu có ba dấu hiệu:** cứng nhắc, dễ vỡ, khó tái sử dụng.
@nhớ **SOLID:** một trách nhiệm, mở để mở rộng, thay thế được lớp cha, giao diện nhỏ, phụ thuộc vào trừu tượng.
@nhớ **Ba loại lớp phân tích:** Entity giữ dữ liệu, Boundary giao tiếp, Control điều khiển.

## Bài tập: từ mô tả tới biểu đồ lớp

1. **Danh từ** quan trọng thành lớp, danh từ nhỏ thành thuộc tính.
2. **Động từ** thành phương thức, đặt ở lớp giữ dữ liệu cần dùng.
3. Chọn quan hệ theo bảng dưới.
4. Ghi số lượng ở hai đầu, ví dụ 1 và 0..*.

| Quan hệ | Câu hỏi thử | Ví dụ | Ký hiệu |
|---|---|---|---|
| Kế thừa | A **là một** B? | sách là sản phẩm | tam giác rỗng ở lớp cha |
| Hợp thành | mất A thì B mất theo? | đơn hàng và dòng đơn hàng | hình thoi đặc ở A |
| Kết tập | B vẫn sống khi không có A? | lớp học và sinh viên | hình thoi rỗng ở A |
| Liên kết | hai bên chỉ biết nhau? | khách và đơn hàng | đường liền |
| Hiện thực | lớp làm theo giao diện? | thẻ tín dụng và cách thanh toán | nét đứt, tam giác rỗng |

## Dạng 1: vẽ biểu đồ lớp

**Ví dụ.** *Khách hàng đặt nhiều đơn. Mỗi đơn có một hay nhiều dòng, mỗi dòng ứng với một sản phẩm. Sản phẩm gồm sách và đĩa. Thanh toán bằng tiền mặt hoặc thẻ.*

```mermaid
classDiagram
  class KhachHang {
    +ten
    +datHang()
  }
  class DonHang {
    +ngay
    +tongTien()
  }
  class DongDon {
    +soLuong
    +thanhTien()
  }
  class SanPham {
    +ten
    +gia
  }
  class ThanhToan {
    <<interface>>
    +tra(soTien)
  }
  KhachHang "1" --> "0..*" DonHang
  DonHang "1" *-- "1..*" DongDon
  DongDon --> "1" SanPham
  SanPham <|-- Sach
  SanPham <|-- Dia
  DonHang --> ThanhToan
  ThanhToan <|.. TienMat
  ThanhToan <|.. The
```

`tongTien` nằm ở đơn hàng vì đơn hàng giữ các dòng. `thanhTien` nằm ở dòng đơn vì dòng giữ số lượng.

## Dạng 2: chỉ ra nguyên lý SOLID bị vi phạm

| Dấu hiệu trong mã | Vi phạm | Cách sửa |
|---|---|---|
| một lớp vừa tính tiền vừa in vừa lưu file | S | tách thành nhiều lớp |
| thêm loại mới phải sửa chuỗi `if … else if` | O | dùng lớp con và đa hình |
| lớp con ném lỗi ở phương thức của lớp cha | L | thiết kế lại quan hệ kế thừa |
| lớp phải viết phương thức rỗng cho đủ giao diện | I | chia nhỏ giao diện |
| lớp nghiệp vụ tự `new` lớp cơ sở dữ liệu | D | phụ thuộc vào giao diện, truyền từ ngoài vào |

**Ví dụ thường gặp: thêm cách thanh toán mới.**

```java
// trước: thêm ví điện tử phải sửa hàm này
void thanhToan(String loai, int tien) {
    if (loai.equals("tienmat")) { /* ... */ }
    else if (loai.equals("the")) { /* ... */ }
}

// sau: thêm một lớp mới, hàm cũ giữ nguyên
interface ThanhToan { void tra(int tien); }
class ViDienTu implements ThanhToan { public void tra(int tien) { /* ... */ } }
void thanhToan(ThanhToan cach, int tien) { cach.tra(tien); }
```

## Dạng 3: gắn kết và phụ thuộc

- **Gắn kết** đo các phần **trong** một mô-đun liên quan với nhau tới đâu: càng **cao** càng tốt.
- **Phụ thuộc** đo mô-đun này dính tới mô-đun **khác** tới đâu: càng **thấp** càng tốt.

```mermaid
flowchart LR
  subgraph A[Mô-đun A]
    A1[ ] === A2[ ]
    A2 === A3[ ]
    A1 === A3
  end
  subgraph B[Mô-đun B]
    B1[ ] === B2[ ]
  end
  A3 -->|một đường nối| B1
```

> **Mẹo:** gộp A và B làm một thì các phụ thuộc giữa chúng biến thành liên kết **bên trong**, tức chuyển từ tính phụ thuộc sang tính gắn kết.
