## Bài tập: công thức cần dùng

| Việc | Công thức |
|---|---|
| Xác suất dò trúng | $P=\dfrac{T\cdot G}N$, với $G$ số lần thử mỗi giây, $T$ thời gian |
| Số mật khẩu | (số ký tự có thể)$^{\text{độ dài}}$ |
| Kẻ giả mạo qua $n$ vòng zero-knowledge | $2^{-n}$ |

## Dạng 1: tính thời gian dò mật khẩu

**Ví dụ.** Mật khẩu 8 ký tự gồm chữ hoa, chữ thường, chữ số. Máy thử $10^9$ lần mỗi giây.

1. Mỗi vị trí có $26+26+10=62$ lựa chọn.
2. Tổng: $62^8\approx2{,}18\cdot10^{14}$.
3. Thử hết: $2{,}18\cdot10^5$ giây, khoảng **2,5 ngày**.
4. Băm lặp 1000 lần thì mỗi lần thử chậm đi 1000 lần: khoảng 2500 ngày.

Thêm **một** ký tự làm thời gian gấp 62 lần, hiệu quả hơn nhiều so với thay chữ bằng ký hiệu.

## Dạng 2: chọn cách lưu mật khẩu

**Xếp từ kém đến tốt:**

```mermaid
flowchart LR
  A[bản rõ] --> B[mã hóa] --> C["H(mật khẩu)"] --> D["H(mật khẩu, salt)"] --> E["băm nhiều lần có salt và pepper"]
```

| Kẻ tấn công có | Băm thường | Băm có salt |
|---|---|---|
| Bảng tính sẵn | tra ra ngay | vô dụng |
| 1000 tài khoản bị lộ | băm một từ, so với cả 1000 | phải băm lại cho từng tài khoản |
| Hai người trùng mật khẩu | thấy ngay vì mã băm giống nhau | không thấy |

> **Dễ nhầm:** salt **không** làm cho việc dò **một** tài khoản cụ thể chậm hơn. Muốn chậm thì phải băm nhiều lần.

## Dạng 3: phân tích giao thức đăng nhập

**Bảng chấm điểm cho mọi giao thức:**

| A gửi | Nghe lén lấy được mật khẩu? | Phát lại được? | Ghi chú |
|---|---|---|---|
| $PW$ | có | có | kém nhất |
| $H(PW)$ | không trực tiếp | **có** | mã băm trở thành mật khẩu mới |
| $H(PW)\|T$ | không trực tiếp | **có** | T nằm ngoài nên bị thay |
| $H(PW\|T)\|T$ | không trực tiếp | chỉ trong thời gian ngắn | cần đồng bộ đồng hồ |
| $H(PW\|R)$, R do S gửi | không trực tiếp | không | cần thêm một lượt trao đổi |

**Điểm yếu chung:** kẻ nghe lén thử từng mật khẩu trong từ điển rồi so mã băm **ngoại tuyến**. Mật khẩu yếu thì giao thức nào ở trên cũng thua.

**Khung trả lời câu so sánh:**

1. Mục đích: chỉ xác thực, hay xác thực và cấp khóa phiên?
2. Xác thực một chiều hay hai chiều?
3. Chống phát lại bằng gì: số ngẫu nhiên hay nhãn thời gian?
4. Giá phải trả: số lượt gửi, đồng bộ đồng hồ, thứ máy chủ phải lưu.
5. Điểm yếu còn lại.

**Kịch bản phát lại để vẽ vào bài:**

```mermaid
sequenceDiagram
  participant A
  participant E as Kẻ tấn công
  participant S
  A->>S: H(PW)
  Note over E: ghi lại
  E->>S: gửi lại H(PW)
  S->>E: đăng nhập thành công
```

## Dạng 4: tấn công phản chiếu

**Nhận biết:** hai bên dùng **cùng khóa, cùng công thức** để trả lời thách thức.

```mermaid
sequenceDiagram
  participant E as Kẻ tấn công
  participant S
  E->>S: phiên 1: tôi là A
  S->>E: thách thức R
  E->>S: phiên 2: thách thức anh R
  S->>E: phiên 2: MAC(k, R)
  E->>S: phiên 1: MAC(k, R)
```

**Cách sửa:** đưa **tên người trả lời** vào phần tính, ví dụ $MAC(k,\,A\|R)$, hoặc dùng hai khóa cho hai chiều.

## Dạng 5: OTP và đa yếu tố

| Câu hỏi | Trả lời |
|---|---|
| Mật khẩu và câu hỏi bí mật có phải hai yếu tố? | không, đều là thứ **biết** |
| Mật khẩu và mã trên điện thoại? | có, một thứ biết và một thứ **có** |
| Vì sao TOTP tốt hơn HOTP? | mã tự hết hạn sau khoảng 30 giây, không lệch bộ đếm |
| S/Key vì sao dùng ngược? | biết $H^{k}$ không suy ra được $H^{k-1}$, mã dùng sau |
| OTP có chống được web giả mạo không? | không, web giả chuyển tiếp ngay mã sang web thật |

**Ví dụ S/Key.** Chuỗi $s\to H(s)\to H^2(s)\to H^3(s)\to H^4(s)$. Máy chủ lưu $H^4(s)$.

1. Lần 1 người dùng gửi $H^3(s)$. Máy chủ băm một lần, so với $H^4(s)$, đúng thì lưu $H^3(s)$.
2. Lần 2 gửi $H^2(s)$, cứ thế lùi dần.
