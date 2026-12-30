@nhớ **Yêu cầu chức năng** nói hệ thống làm gì, **phi chức năng** nói làm tốt tới mức nào.
@nhớ **Tác nhân** nằm ngoài hệ thống, đặt tên bằng danh từ.
@nhớ **Use case** mang lại một giá trị trọn vẹn cho tác nhân, đặt tên bằng động từ kèm danh từ.
@nhớ **Include** là bắt buộc, mũi tên đi từ use case chính ra ngoài.
@nhớ **Extend** là tùy trường hợp, mũi tên đi về use case chính.
@nhớ **Kế thừa:** tác nhân con làm được mọi việc của tác nhân cha.

## Bài tập: các bước vẽ biểu đồ use case

1. **Tìm tác nhân:** ai hoặc hệ thống nào ở **bên ngoài** dùng hệ thống? Gạch chân danh từ chỉ người, dịch vụ.
2. **Tìm use case:** mỗi tác nhân muốn **đạt được gì**? Đặt tên động từ kèm danh từ.
3. **Bỏ các bước nhỏ:** bấm nút, nhập ô, chọn dòng không phải use case.
4. **Nối quan hệ:** liên kết trước, rồi mới xét include, extend, kế thừa.

## Dạng 1: vẽ biểu đồ từ đoạn mô tả

**Ví dụ.** *Bạn đọc tìm sách và mượn sách. Mượn sách luôn phải kiểm tra thẻ. Khi mượn, nếu hết sách thì có thể đặt trước. Thủ thư quản lý sách.*

| Trong mô tả | Thành | Vì sao |
|---|---|---|
| bạn đọc, thủ thư | tác nhân | ở ngoài hệ thống |
| tìm sách, mượn sách, quản lý sách | use case | mục tiêu của tác nhân |
| **luôn phải** kiểm tra thẻ | include | bắt buộc |
| **có thể** đặt trước | extend | chỉ xảy ra khi hết sách |

```uc
hệ thống | Thư viện
trái | Bạn đọc
phải | Thủ thư
cột | Tìm sách; Mượn sách
cột | Đặt trước; Kiểm tra thẻ
cột | Quản lý sách
Bạn đọc -- Tìm sách
Bạn đọc -- Mượn sách
Mượn sách include Kiểm tra thẻ
Đặt trước extend Mượn sách
Thủ thư -- Quản lý sách
```

> **Dễ nhầm:** chiều mũi tên. Include đi từ use case **chính** tới phần dùng chung. Extend đi từ phần **mở rộng** về use case chính.

## Dạng 2: include hay extend

**Hỏi một câu:** thiếu phần kia thì use case chính có chạy trọn vẹn không?

| Trả lời | Quan hệ | Ví dụ |
|---|---|---|
| không chạy được | include | rút tiền luôn cần xác thực PIN |
| vẫn chạy được | extend | rút tiền có thể in hóa đơn |

## Dạng 3: tác nhân nào giao tiếp được với use case

**Cách giải:** tác nhân con làm được mọi việc của tác nhân cha. Chiều ngược lại **không** đúng.

```uc
hệ thống | Cửa hàng
trái | Nhân viên; Quản lý
cột | Bán hàng; Xem doanh thu
Nhân viên -- Bán hàng
Quản lý -- Xem doanh thu
Quản lý kế thừa Nhân viên
```

Quản lý bán hàng được. Nhân viên **không** xem doanh thu được.

## Dạng 4: viết đặc tả use case

| Mục | Ghi gì |
|---|---|
| Tên, tác nhân | như trong biểu đồ |
| Tiền điều kiện | điều phải đúng **trước** khi bắt đầu, ví dụ đã đăng nhập |
| Luồng chính | các bước đánh số khi mọi thứ suôn sẻ, luân phiên tác nhân và hệ thống |
| Luồng thay thế | ghi rẽ ra từ bước nào, xử lý gì, quay lại đâu |
| Hậu điều kiện | trạng thái **sau** khi xong |

**Ví dụ** với Mượn sách:

1. Bạn đọc chọn sách.
2. Hệ thống kiểm tra thẻ.
3. Hệ thống ghi phiếu mượn và giảm số sách còn lại.
4. Hệ thống báo ngày trả.

- *2a. Thẻ hết hạn:* báo lỗi, kết thúc.
- *3a. Hết sách:* hỏi đặt trước.

## Dạng 5: vẽ biểu đồ hoạt động

```mermaid
flowchart TD
  S((●)) --> A[Chọn sách]
  A --> B[Kiểm tra thẻ]
  B --> C{Thẻ hợp lệ?}
  C -->|không| D[Báo lỗi]
  C -->|có| E{Còn sách?}
  E -->|có| F[Ghi phiếu mượn]
  E -->|không| G[Đặt trước]
  D --> K((◉))
  F --> K
  G --> K
```

> **Dễ nhầm:** hình thoi phải có **điều kiện trên mỗi nhánh**. Việc làm song song dùng thanh ngang fork và join, không dùng hình thoi.
