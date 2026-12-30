@nhớ HTTP/1.0 tốn **2 RTT cho mỗi đối tượng**, HTTP/1.1 chỉ bắt tay TCP một lần.
@nhớ Gửi thư dùng **SMTP**, lấy thư về dùng **POP hoặc IMAP**. Webmail dùng HTTP.
@nhớ HEAD giống GET nhưng phản hồi **không kèm** phần thân.

## Bài tập: công thức cần dùng

Trang web gồm 1 tệp HTML và $n$ đối tượng nhúng, tất cả trên một máy chủ, bỏ qua thời gian phát.

| Cách tải | Số kết nối TCP | Thời gian |
|---|---|---|
| HTTP/1.0, lần lượt | $n+1$ | $2(n+1)\,RTT$ |
| HTTP/1.1, lần lượt | 1 | $RTT+(n+1)\,RTT$ |
| HTTP/1.1, pipeline | 1 | $3\,RTT$ |

**Bảng cổng nên thuộc:**

| Dịch vụ | HTTP | HTTPS | DNS | SMTP | POP | IMAP | FTP |
|---|---|---|---|---|---|---|---|
| Cổng | 80 | 443 | 53 | 25 | 110 | 143 | 21 điều khiển, 20 dữ liệu |

Chỉ DNS thường dùng UDP, các dịch vụ còn lại dùng TCP. Riêng phiên bản HTTP/3 chạy trên UDP.

## Dạng 1: tính thời gian tải trang

**Cách giải:**

1. Đếm đối tượng, **nhớ tính cả tệp HTML**.
2. Mỗi lần mở kết nối tốn 1 RTT, mỗi lần hỏi đáp tốn 1 RTT.
3. Cộng thời gian phát $\dfrac LR$ nếu đề cho, cộng thời gian DNS nếu đề cho.

**Ví dụ.** Trang có 5 ảnh, RTT 50 ms.

| Cách tải | Phép tính | Kết quả |
|---|---|---|
| HTTP/1.0 | $6\cdot2\cdot50$ | 600 ms |
| HTTP/1.1 lần lượt | $50+6\cdot50$ | 350 ms |
| HTTP/1.1 pipeline | $50+50+50$ | 150 ms |

```mermaid
sequenceDiagram
  participant T as Trình duyệt
  participant W as Máy chủ
  T->>W: mở TCP
  W->>T: đồng ý
  Note over T,W: hết 1 RTT
  T->>W: GET trang HTML
  W->>T: 200 OK, HTML
  Note over T,W: hết 2 RTT
  T->>W: GET cả 5 ảnh liền nhau
  W->>T: 5 ảnh
  Note over T,W: hết 3 RTT, pipeline
```

> **Dễ nhầm:** ở pipeline vẫn phải chờ HTML về trước, vì chưa đọc HTML thì chưa biết có ảnh nào.

## Dạng 2: đếm kết nối TCP

| Tình huống | Số kết nối |
|---|---|
| HTTP/1.0, HTML và 5 ảnh | 6 |
| HTTP/1.1, tất cả một máy chủ | 1 |
| HTTP/1.1, 2 ảnh nằm ở máy chủ khác | 2 |

## Dạng 3: vẽ quá trình phân giải tên miền

**Tương tác:** máy được hỏi chỉ đường, máy hỏi tự đi hỏi tiếp.

```mermaid
sequenceDiagram
  participant M as Máy trạm
  participant L as DNS cục bộ
  participant R as Root
  participant T as Máy chủ .vn
  participant A as Máy chủ hust
  M->>L: www.hust.edu.vn?
  L->>R: hỏi
  R->>L: hãy hỏi .vn
  L->>T: hỏi
  T->>L: hãy hỏi máy chủ hust
  L->>A: hỏi
  A->>L: địa chỉ IP
  L->>M: địa chỉ IP
```

**Đệ quy:** máy được hỏi nhận việc, hỏi tiếp giúp rồi trả kết quả ngược lại từng bước.

```mermaid
sequenceDiagram
  participant M as Máy trạm
  participant L as DNS cục bộ
  participant R as Root
  participant T as Máy chủ .vn
  participant A as Máy chủ hust
  M->>L: www.hust.edu.vn?
  L->>R: hỏi
  R->>T: hỏi giúp
  T->>A: hỏi giúp
  A->>T: địa chỉ IP
  T->>R: địa chỉ IP
  R->>L: địa chỉ IP
  L->>M: địa chỉ IP
```

**Cách làm bài trộn hai kiểu:** xét từng máy chủ. Máy **tương tác** thì mũi tên quay về ngay kèm tên máy cần hỏi. Máy **đệ quy** thì mũi tên đi tiếp.

| Bản ghi | Trả lời câu hỏi |
|---|---|
| A | tên này có địa chỉ IPv4 nào? |
| AAAA | tên này có địa chỉ IPv6 nào? |
| NS | máy chủ nào quản lý miền này? |
| SOA | máy chủ chính và thông số của miền |

## Dạng 4: đọc thông điệp HTTP

```text
GET /tin/index.html HTTP/1.1
Host: www.vidu.vn
Connection: keep-alive
Cookie: phien=42
```

| Câu hỏi | Nhìn vào | Trả lời |
|---|---|---|
| Đường dẫn đầy đủ? | Host và dòng đầu | `http://www.vidu.vn/tin/index.html` |
| Phiên bản? | cuối dòng đầu | HTTP/1.1 |
| Có duy trì kết nối? | Connection | có |
| Đã từng vào trang này? | Cookie | có, trình duyệt gửi lại cookie cũ |

**Nhóm mã trả lời:** 2xx thành công, 3xx chuyển hướng, 4xx lỗi phía máy khách, 5xx lỗi phía máy chủ.

## Dạng 5: đường đi của một email

**Ví dụ.** An gửi bằng webmail, Bình nhận bằng phần mềm trên máy.

```mermaid
flowchart LR
  A((An)) -->|HTTP| M1[Máy chủ thư của An] -->|SMTP| M2[Máy chủ thư của Bình] -->|POP hoặc IMAP| B((Bình))
```

**Quy tắc điền giao thức:**

1. Dùng trình duyệt thì chặng đó là HTTP, dù gửi hay nhận.
2. Phần mềm email gửi đi là SMTP.
3. Giữa hai máy chủ luôn là SMTP.
4. Phần mềm email nhận về là POP hoặc IMAP.

## Dạng 6: lợi ích của bộ đệm

*Số liệu ví dụ tự đặt, công thức trung bình suy ra từ định nghĩa cache hit và cache miss.*

**Ví dụ.** Lấy từ proxy mất 10 ms, lấy từ máy chủ gốc mất thêm 200 ms, 40% yêu cầu có sẵn ở proxy.

$$T=10+0{,}6\cdot200=130\text{ ms}$$

Không có proxy thì mỗi yêu cầu mất 200 ms. Trung bình tiết kiệm 35% thời gian.
