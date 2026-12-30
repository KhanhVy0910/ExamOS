## Bài tập: bảng tra nhanh

Chương này chỉ ra trắc nghiệm, chủ yếu cho **tình huống** rồi hỏi vi phạm điều gì. Làm theo hai bảng dưới.

| Chuyện xảy ra | Mất tính |
|---|---|
| người lạ đọc được | bí mật |
| dữ liệu bị sửa | toàn vẹn |
| cần mà không dùng được, mất dữ liệu | sẵn sàng |
| không chắc ai gửi | xác thực |

| Từ khóa trong câu chuyện | Nguyên tắc |
|---|---|
| nhiều chìa, nhiều người cùng đồng ý | chia sẻ trách nhiệm |
| nhiều lớp tường, vừa mật khẩu vừa OTP | bảo vệ theo chiều sâu |
| một chỗ hở làm hỏng cả hệ thống | mắt xích yếu nhất |
| giấu đi để không ai biết | trái với thiết kế mở |
| chuyển việc thì bị rút quyền cũ | tối thiểu hóa quyền |
| không có trong danh sách thì cấm | mặc định an toàn |
| chi phí bảo vệ lớn hơn thứ được bảo vệ | bài toán kinh tế |

## Dạng 1: tình huống vi phạm tính chất nào

**Cách giải:** tự hỏi lần lượt ba câu.

```mermaid
flowchart TD
  A{Có người đọc được thứ không nên đọc?} -->|có| B[Bí mật]
  A -->|không| C{Dữ liệu bị đổi trái phép?}
  C -->|có| D[Toàn vẹn]
  C -->|không| E{Người dùng hợp lệ có dùng được không?}
  E -->|không| F[Sẵn sàng]
```

**Ví dụ.**

| Tình huống | Trả lời |
|---|---|
| Nhân viên xem được bảng lương của cả công ty | mất bí mật |
| Sửa giá trên biểu mẫu từ 500 thành 50 rồi đặt hàng | mất toàn vẹn |
| Máy chủ hỏng, không có bản sao lưu | mất sẵn sàng |
| Mã độc mã hóa hết tệp rồi đòi tiền | mất sẵn sàng. Nếu còn chép dữ liệu đi thì mất cả bí mật |

> **Dễ nhầm:** câu hỏi nhiều đáp án. Một sự việc có thể phá hai tính chất cùng lúc.

## Dạng 2: tình huống ứng với nguyên tắc nào

**Ví dụ 1.** Két sắt cần hai chìa do hai người giữ. Không ai mở một mình được, nên là **chia sẻ trách nhiệm**.

**Ví dụ 2.** Cửa chính khóa ba lớp nhưng cửa sổ để ngỏ. Trộm vào qua cửa sổ, nên là **mắt xích yếu nhất**.

**Ví dụ 3.** Lập trình viên giấu thuật toán mã hóa tự chế và cho rằng thế là an toàn. Trái với **thiết kế mở**.

> **Dễ nhầm:** nhiều lớp khóa **nối tiếp** là chiều sâu. Nhiều người **cùng đồng ý** mới là chia sẻ trách nhiệm.

## Dạng 3: phân loại tấn công

| Hành vi | Thụ động hay chủ động |
|---|---|
| nghe lén, phân tích lưu lượng | thụ động, khó phát hiện, nên **ngăn chặn** bằng mã hóa |
| sửa, giả mạo, phát lại, từ chối dịch vụ | chủ động, khó ngăn hết, nên tập trung **phát hiện** |

## Dạng 4: báo nhầm và bỏ sót

**Ví dụ.** Trong 1000 sự kiện có 10 tấn công. Hệ thống báo động 30 lần, trong đó 8 lần đúng.

- Bỏ sót: $10-8=2$ vụ
- Báo nhầm: $30-8=22$ lần
- Khi có báo động, khả năng là tấn công thật: $\dfrac8{30}\approx27\%$
