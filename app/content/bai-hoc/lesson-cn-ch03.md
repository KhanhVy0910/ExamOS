@nhớ Số bit CRC bằng **bậc** của đa thức sinh, ít hơn chuỗi chia một bit.
@nhớ **Miền đụng độ:** mỗi cổng switch hoặc router là một miền, hub gộp mọi cổng làm một.
@nhớ **Miền quảng bá:** đếm theo cổng router và VLAN.
@nhớ Go-back-N phát lại từ gói lỗi trở đi, Selective Repeat chỉ phát lại gói lỗi.
@nhớ Kiểm tra không thấy lỗi chưa chắc là không có lỗi.

## Bài tập: công thức cần dùng

Ký hiệu: $t_F=\dfrac LR$ là thời gian phát một khung, $t_P$ là trễ lan truyền **một chiều**, $RTT=2t_P$.

| Việc | Công thức |
|---|---|
| Chu kỳ dừng và chờ | $T=t_F+2t_P+t_{ACK}$ |
| Hiệu suất dừng và chờ | $\eta=\dfrac{t_F}{T}$ |
| Hiệu suất cửa sổ trượt | $\eta=\min\left(1,\dfrac{W\,t_F}{T}\right)$ |
| Cửa sổ để dùng hết đường truyền | $W\ge\dfrac T{t_F}$ |
| Trung bình khi mất gói với xác suất $p$ | $T_{tốt}+\dfrac p{1-p}\,T_{timeout}$ |
| Khung ngắn nhất cho CSMA/CD | $L_{min}=2\,t_P\,R$ |
| Số bit CRC | bậc của đa thức sinh |

## Dạng 1: checksum

**Cách giải:**

1. Chia dữ liệu thành các khối $n$ bit rồi cộng.
2. Bit tràn cộng vòng vào cuối.
3. Đảo toàn bộ bit.

**Ví dụ.** Tính checksum 4 bit cho 1100 0101 1001.

| Bước | Nhị phân | Thập phân |
|---|---|---|
| Cộng hai khối đầu | 1100 + 0101 = 1 0001 | 17 |
| Cộng vòng | 0001 + 1 = 0010 | 2 |
| Cộng khối ba | 0010 + 1001 = 1011 | 11 |
| Đảo bit | **0100** | 4 |

**Kiểm tra bên nhận:** cộng cả checksum được 1011 + 0100 = 1111, toàn bit 1 nên không thấy lỗi.

> **Mẹo tính nhanh:** đổi ra thập phân, $12+5+9=26$, lấy dư theo 15 được 11, checksum là $15-11=4$. Nếu dư 0 thì checksum là 0000.

## Dạng 2: CRC

**Cách giải:**

1. Viết đa thức sinh thành bit. $x^3+x+1$ là 1011, bậc 3.
2. Thêm 3 bit 0 vào sau dữ liệu.
3. Chia bằng XOR: chỗ nào bit đầu là 1 thì XOR với 1011, là 0 thì bỏ qua.
4. 3 bit cuối còn lại là CRC.

**Ví dụ.** Dữ liệu 1101011, đa thức sinh $x^3+x+1$.

| Vị trí | 4 bit đang xét | XOR 1011 | Hạ thêm bit |
|---|---|---|---|
| 1 | 1101 | 0110 | 0 |
| 2 | 1100 | 0111 | 1 |
| 3 | 1111 | 0100 | 1 |
| 4 | 1001 | 0010 | 0 |
| 5 | 0100 | bỏ qua vì đầu là 0 | 0 |
| 6 | 1000 | 0011 | 0 |
| 7 | 0110 | bỏ qua vì đầu là 0 | hết |

Phần dư là **110**, chuỗi gửi đi:

```mang
| 1 1 0 1 0 1 1 !1 !1 !0
```

**Bên nhận:** chia 1101011110 cho 1011. Dư 000 thì nhận, dư khác 000 thì chắc chắn có lỗi.

> **Dễ nhầm:** thiếu hệ số 0. $x^4+x+1$ phải viết là 10011, không phải 111.

## Dạng 3: dừng và chờ

```mermaid
sequenceDiagram
  participant A as Bên gửi
  participant B as Bên nhận
  Note over A: phát khung, mất t_F
  A->>B: khung đi, mất t_P
  B->>A: ACK về, mất t_P
  Note over A: giờ mới được phát khung sau
```

**Cách giải:**

1. Tính $t_F$, $t_{ACK}$ và trễ hai chiều, tất cả ra ms.
2. Cộng thành một chu kỳ $T$.
3. Hiệu suất là $\dfrac{t_F}T$. Tổng thời gian là số khung nhân $T$.

**Ví dụ.** Khung 500 byte, đường 1 Mbps, trễ một chiều 10 ms, ACK rất ngắn.

- $t_F=\dfrac{4000}{10^6}=4$ ms, $T=4+20=24$ ms
- $\eta=\dfrac4{24}\approx16{,}7\%$
- Gửi 100 khung mất $100\cdot24=2400$ ms

**Bài ngược: khung dài bao nhiêu để $\eta\ge50\%$?** Thời gian phát phải ít nhất bằng thời gian chờ, tức $t_F\ge20$ ms. Vậy $L\ge10^6\cdot0{,}02=20000$ bit, là 2500 byte.

> **Dễ nhầm:** đề cho "trễ một chiều" thì nhân đôi, cho "RTT" thì giữ nguyên.

## Dạng 4: cửa sổ trượt

**Cách giải:** so thời gian phát hết cửa sổ $W\,t_F$ với chu kỳ $T$.

| So sánh | Nghĩa là | Tổng thời gian $N$ khung |
|---|---|---|
| $W\,t_F\ge T$ | phát liên tục, $\eta=100\%$ | $N\,t_F+2t_P$ |
| $W\,t_F<T$ | phát xong phải chờ | tính theo từng lượt |

**Ví dụ.** Số liệu như dạng 3, cửa sổ $W=4$.

```dothi
cỡ | 480 130
x | 0 50 | ms
y | 0 2 |
vạch x | 0=0 16=16 24=24 40=40 48=48
vùng | 0,0 0,1.2 16,1.2 16,0
vùng | 24,0 24,1.2 40,1.2 40,0
chữ | 8,1.5 4 khung; 20,1.5 chờ; 32,1.5 4 khung; 44,1.5 chờ
```

1. $W\,t_F=16$ ms, nhỏ hơn 24 ms, nên phải chờ.
2. $\eta=\dfrac{16}{24}\approx66{,}7\%$.
3. 100 khung chia thành 25 lượt. 24 lượt đầu tốn $24\cdot24=576$ ms.
4. Lượt cuối phát 16 ms rồi chờ ACK cuối về 20 ms.
5. Tổng: $576+16+20=$ **612 ms**, nhanh gần gấp 4 lần dừng và chờ.

**Cửa sổ nhỏ nhất để phát liên tục:** $W\ge\dfrac{24}4=6$ khung.

## Dạng 5: có mất gói

**Ví dụ.** Gửi thành công mất 5 ms, time-out 8 ms, xác suất mất 10%.

1. Số lần gửi hỏng trung bình của mỗi gói: $\dfrac{0{,}1}{0{,}9}\approx0{,}111$.
2. Thời gian trung bình một gói: $5+0{,}111\cdot8\approx5{,}89$ ms.
3. 1000 gói mất khoảng 5,89 s.

## Dạng 6: Go-back-N và Selective Repeat phát bao nhiêu gói

**Ví dụ.** Gửi gói 1 đến 6, cửa sổ 4, gói 2 mất đúng một lần.

```mang
Go-back-N: phát lại từ gói 2 trở đi
đã gửi | 1 *2 ~3 ~4 ~5
gửi lại | !2 !3 !4 !5 !6
Selective Repeat: chỉ phát lại gói 2
đã gửi | 1 *2 3 4 5
gửi lại | !2 !6
```

1. ACK của gói 1 về nên cửa sổ trượt, gói 5 cũng kịp gửi trước khi time-out.
2. **Go-back-N:** $5+5=10$ lượt phát.
3. **Selective Repeat:** $5+2=7$ lượt phát.

> **Dễ nhầm:** quên rằng cửa sổ trượt thêm sau ACK của gói 1, nên bỏ sót gói 5.

## Dạng 7: switch xử lý khung tin

**Cách giải, luôn làm đủ hai việc:**

1. **Học** địa chỉ **nguồn**: chưa có thì thêm vào bảng cùng cổng nhận, có rồi thì làm mới.
2. **Chuyển** theo địa chỉ **đích**.

```mermaid
flowchart TD
  A[Nhận khung ở cổng p] --> B[Ghi địa chỉ nguồn vào cổng p]
  B --> C{Đích có trong bảng?}
  C -->|không| D[Gửi ra mọi cổng trừ p]
  C -->|có, ở cổng khác| E[Gửi ra đúng cổng đó]
  C -->|có, cũng ở cổng p| F[Hủy khung]
```

**Ví dụ.** Bảng trống. A ở cổng 1, B ở cổng 2, C ở cổng 3.

| Khung | Học được | Gửi ra |
|---|---|---|
| A gửi B | A ở cổng 1 | cổng 2 và 3, vì chưa biết B |
| B gửi A | B ở cổng 2 | chỉ cổng 1 |
| C gửi địa chỉ quảng bá | C ở cổng 3 | cổng 1 và 2 |

## Dạng 8: đếm miền đụng độ và miền quảng bá

```mermaid
flowchart TD
  R[Router] --- S[Switch]
  R --- H[Hub]
  S --- P1((PC1))
  S --- P2((PC2))
  S --- P3((PC3))
  H --- P4((PC4))
  H --- P5((PC5))
```

- **Miền quảng bá:** đếm số cổng router đang dùng, được **2**.
- **Miền đụng độ:** mỗi dây cắm vào switch là một miền, gồm 3 máy và dây lên router là 4. Cả cụm hub là 1. Tổng **5**.

## Dạng 9: CSMA và các câu giải thích

| Câu hỏi | Ý phải có |
|---|---|
| Nghe rồi sao vẫn đụng độ? | tín hiệu cần thời gian lan truyền, trạm xa chưa nghe thấy nên tưởng đường rỗi |
| CSMA/CD làm gì khi đụng độ? | dừng ngay, phát tín hiệu JAM, chờ ngẫu nhiên rồi thử lại |
| Vì sao WiFi dùng CSMA/CA? | khó vừa phát vừa nghe, và có trạm ẩn, nên phải tránh từ trước |

**Tính khung ngắn nhất.** Muốn phát hiện đụng độ thì lúc tín hiệu báo đụng độ quay về, trạm vẫn phải đang phát.

Mạng 10 Mbps dài 2 km, tín hiệu đi 200.000 km/s:

- $t_P=\dfrac2{200000}=10\ \mu s$
- $L_{min}=2\cdot10^{-5}\cdot10^7=200$ bit, tức 25 byte

*Phần tính khung ngắn nhất là kiến thức bổ sung, không nằm trong bài giảng.*
