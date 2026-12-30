@nhớ Phát hiện theo **dấu hiệu** ít báo sai nhưng bỏ sót tấn công mới.
@nhớ Phát hiện **bất thường** bắt được tấn công mới nhưng hay báo sai.
@nhớ Gói RST giả chỉ cần số thứ tự nằm trong cửa sổ nhận. Mở kết nối giả thì phải đoán đúng số khởi tạo của server.

## Bài tập: bảng tra tấn công

| Tấn công | Tầng | Lợi dụng | Phòng |
|---|---|---|---|
| SYN flood | giao vận | máy chủ giữ chỗ khi mới nhận SYN | SYN cookie, tường lửa |
| Khuếch đại DNS | ứng dụng | nguồn giả được, trả lời lớn hơn câu hỏi | chặn nguồn giả từ ISP |
| Đầu độc cache DNS | ứng dụng | QID đoán được | cổng ngẫu nhiên, DNSSEC |
| RST giả | giao vận | TCP không xác thực gói | IPSec |
| Cướp tiền tố BGP | mạng | tin mọi thông báo, ưu tiên tiền tố dài | ký thông báo định tuyến |

## Dạng 1: giải thích một tấn công bằng sơ đồ

**Khung trả lời bốn ý:** điểm yếu bị lợi dụng, các bước, hậu quả, cách phòng.

**Ví dụ SYN flood:**

```mermaid
sequenceDiagram
  participant E as Kẻ tấn công
  participant S as Máy chủ
  participant K as Khách thật
  E->>S: SYN, nguồn giả 1
  E->>S: SYN, nguồn giả 2
  E->>S: SYN, nguồn giả 3
  Note over S: giữ chỗ cho từng cái, chờ ACK
  K->>S: SYN
  Note over S: hết chỗ, từ chối
```

1. **Điểm yếu:** máy chủ cấp tài nguyên ngay từ bước 1 của bắt tay.
2. **Các bước:** gửi rất nhiều SYN, không bao giờ gửi ACK cuối.
3. **Hậu quả:** hàng đợi đầy, khách thật không vào được.
4. **Phòng:** SYN cookie, tức không giữ chỗ cho tới khi có ACK hợp lệ.

## Dạng 2: tính toán về từ chối dịch vụ

**Khuếch đại.** Hỏi 60 byte, trả lời 3000 byte: hệ số $\dfrac{3000}{60}=50$. Kẻ tấn công có 20 Mbps thì nạn nhân nhận $20\cdot50=1000$ Mbps.

**SYN flood.** Hàng đợi 1000 chỗ, mỗi chỗ giữ 50 giây. Chỉ cần $\dfrac{1000}{50}=20$ gói SYN mỗi giây là hàng đợi luôn đầy.

**Đầu độc DNS.** QID có 16 bit. Gửi 1000 trả lời giả với QID khác nhau thì trúng với xác suất $\dfrac{1000}{65536}\approx1{,}5\%$ mỗi đợt. Lặp lại nhiều đợt thì sẽ trúng. Thêm cổng nguồn ngẫu nhiên làm số khả năng tăng lên hàng tỉ.

## Dạng 3: WEP và các lỗ hổng

*WEP không nằm trong bài giảng nhưng đã ra thi 2 điểm nên được bổ sung.*

| Mục tiêu | WEP dùng | Vì sao hỏng |
|---|---|---|
| Bí mật | RC4 với khóa gồm IV 24 bit và khóa chung | IV quá ngắn nên **lặp lại**, thành dùng lại khóa dòng |
| Toàn vẹn | CRC-32 | CRC **tuyến tính**, sửa gói rồi sửa luôn CRC được |
| Xác thực | thách thức và đáp ứng bằng RC4 | nghe lén một lần là có dòng khóa để giả mạo |

**Tính nhanh:** IV có $2^{24}\approx16{,}8$ triệu giá trị. Nếu chọn ngẫu nhiên, theo nghịch lý ngày sinh chỉ khoảng $1{,}18\cdot2^{12}\approx4800$ gói là đã có 50% khả năng trùng.

**Khi trùng IV:** $c_1\oplus c_2=m_1\oplus m_2$, giống hệt lỗi dùng lại one-time-pad ở chương 2.

## Dạng 4: đọc luật tường lửa

**Cách giải:** xét từ trên xuống, dừng ở luật **khớp đầu tiên**.

| STT | Nguồn | Đích | Cổng đích | Hành động |
|---|---|---|---|---|
| 1 | bất kỳ | 10.0.0.5 | 443 | cho qua |
| 2 | 10.0.0.0/24 | bất kỳ | bất kỳ | cho qua |
| 3 | bất kỳ | bất kỳ | bất kỳ | chặn |

- Khách ngoài vào 10.0.0.5 cổng 443: khớp luật 1, **cho qua**
- Khách ngoài vào 10.0.0.5 cổng 22: rơi xuống luật 3, **chặn**
- Máy 10.0.0.7 ra Internet: khớp luật 2, **cho qua**

> **Dễ nhầm:** đưa luật chặn tất cả lên đầu thì không còn gì đi qua được.

**Tường lửa không chống được:** tấn công từ bên trong, lưu lượng đi đường khác như USB hay 4G, nội dung độc nằm trong kết nối đã cho phép.

## Dạng 5: so sánh giao thức bảo mật

| | IPSec | TLS |
|---|---|---|
| Tầng | mạng | trên TCP |
| Ứng dụng có phải sửa? | không | có |
| Hợp với | nối hai chi nhánh qua VPN | web, email |

**Bắt tay TLS, rút gọn:**

```mermaid
sequenceDiagram
  participant C as Trình duyệt
  participant S as Máy chủ
  C->>S: các thuật toán hỗ trợ, số ngẫu nhiên
  S->>C: thuật toán chọn, chứng thư, số ngẫu nhiên
  Note over C: kiểm tra chứng thư
  C->>S: trao đổi để có khóa chung
  Note over C,S: từ đây mã hóa bằng khóa phiên
```

> **Dễ nhầm:** HTTPS bảo vệ **đường truyền**. Trang web lừa đảo vẫn có thể có HTTPS hợp lệ.
