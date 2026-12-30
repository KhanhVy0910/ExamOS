@nhớ Tìm bản tin có **cùng băm với bản tin cho trước** cần khoảng $2^n$ lần thử.
@nhớ Tìm **hai bản tin bất kỳ** đụng độ chỉ cần khoảng $2^{n/2}$ lần, theo nghịch lý ngày sinh.
@nhớ Ghép MAC từng nửa bản tin là không an toàn: đảo hai nửa sẽ được cặp hợp lệ mới.
@nhớ Chữ ký số cho tính xác thực, toàn vẹn, chống từ chối, **không giữ bí mật** bản tin.

## Bài tập: công thức cần dùng

| Việc | Công thức |
|---|---|
| Tìm hai bản tin bất kỳ đụng độ | khoảng $2^{n/2}$ lần băm |
| Tìm bản tin khớp mã băm cho trước | khoảng $2^n$ lần băm |
| Xác suất 50% có đụng độ | $1{,}18\cdot2^{n/2}$ bản tin |
| Ký ElGamal | $r=g^k\bmod p$, $s=(m-dr)k^{-1}\bmod(p-1)$ |
| Kiểm tra ElGamal | $\beta^r\cdot r^s\equiv g^m\pmod p$ với $\beta=g^d$ |

*Chữ ký ElGamal không nằm trong bài giảng nhưng ra thi nhiều lần nên được bổ sung.*

## Dạng 1: chữ ký ElGamal

**Cách giải:**

1. $r=g^k\bmod p$.
2. $k^{-1}\bmod(p-1)$ bằng Euclid mở rộng.
3. $s=(m-dr)k^{-1}\bmod(p-1)$.
4. Kiểm tra hai vế.

**Ví dụ.** $p=23$, $g=5$, $d=7$, $\beta=5^7\bmod23=17$. Ký $m=14$ với $k=3$.

- $r=5^3=125\equiv10$
- $3^{-1}\bmod22=15$, vì $3\cdot15=45=2\cdot22+1$
- $m-dr=14-70=-56\equiv10\pmod{22}$
- $s=10\cdot15=150\equiv18$
- Chữ ký **(10, 18)**

**Kiểm tra:** $17^{10}\cdot10^{18}\equiv4\cdot9=36\equiv13$ và $5^{14}\equiv13\pmod{23}$. Hai vế bằng nhau, hợp lệ.

> **Dễ nhầm:** $r$ lấy dư theo $p$, còn $s$ và $k^{-1}$ lấy dư theo $p-1$.

**Vì sao không được dùng lại $k$?** Hai chữ ký cùng $k$ có cùng $r$. Trừ hai phương trình được $(s_1-s_2)k\equiv m_1-m_2$, giải ra $k$ rồi ra luôn khóa bí mật $d$.

## Dạng 2: độ dài hàm băm và thời gian tấn công

**Ví dụ 1.** Băm 40 bit, máy băm $10^6$ lần mỗi giây.

- Tìm cặp đụng độ: $2^{20}\approx10^6$ lần, khoảng **1 giây**
- Tìm bản tin khớp mã băm cho trước: $2^{40}\approx1{,}1\cdot10^{12}$ lần, khoảng **12,7 ngày**

**Ví dụ 2.** Muốn thời gian tìm đụng độ tăng 500 lần thì thêm bao nhiêu bit?

$$2^{\Delta/2}\ge500\Rightarrow\Delta\ge2\log_2500=17{,}9\Rightarrow\textbf{18 bit}$$

> **Dễ nhầm:** quên chia đôi số mũ. Với vét cạn khóa thì thêm 9 bit là đủ, với đụng độ phải thêm 18 bit.

## Dạng 3: hệ MAC này có an toàn không

**Cách giải:** cố tạo một cặp thông điệp và thẻ **chưa từng hỏi**. Thử lần lượt:

| Thử | Phá được khi |
|---|---|
| Đổi chỗ các khối | thẻ là XOR của các khối riêng lẻ |
| Lặp một khối hai lần | XOR hai giá trị giống nhau triệt tiêu |
| Ghép hai thông điệp | thẻ là các thẻ con viết liền nhau |
| Thêm vào đuôi | $H(k\|m)$ với hàm băm xử lý từng khối, hoặc rawCBC |
| XOR ba thẻ đã biết | thẻ là tổng XOR có gắn số thứ tự |

**Ví dụ.** $t=F_k(m_1)\,\|\,F_k(m_2)$.

1. Hỏi thẻ của $A\|B$, được $t_A\|t_B$.
2. Nộp thông điệp $B\|A$ với thẻ $t_B\|t_A$.
3. Thẻ hợp lệ mà chưa từng hỏi thông điệp này, nên **không an toàn**.

**Nếu tin rằng an toàn:** chứng minh ngược. Giả sử có kẻ phá được hệ mới, dùng chính kẻ đó để phá hệ gốc vốn đã an toàn, suy ra mâu thuẫn.

## Dạng 4: tấn công nối dài vào H(k ‖ m)

```mermaid
flowchart LR
  A["Khối k và m"] --> B["Mã băm h<br/>kẻ tấn công thấy"] --> C["Băm tiếp khối m'"] --> D["Mã băm mới<br/>không cần biết k"]
```

- **Nguyên nhân:** mã băm chính là trạng thái bên trong sau khối cuối, nên ai có mã băm đều băm tiếp được.
- **HMAC chặn được** vì kết quả vòng trong lại được băm lần nữa với khóa, kẻ tấn công không thấy trạng thái vòng trong.

## Dạng 5: chọn MAC, băm hay chữ ký số

```mermaid
flowchart TD
  A{Cần chống kẻ cố ý sửa?} -->|không, chỉ lỗi ngẫu nhiên| B[Hàm băm]
  A -->|có| C{Cần chống chối bỏ hoặc nhiều người kiểm tra?}
  C -->|có| D[Chữ ký số]
  C -->|không, hai bên có khóa chung| E[HMAC]
```

| Tình huống | Chọn | Lý do |
|---|---|---|
| Hợp đồng điện tử | chữ ký số | cần chống chối bỏ |
| Gọi video | HMAC | hàng trăm gói mỗi giây, cần nhanh |
| Bản cập nhật phần mềm | chữ ký số | một người ký, hàng triệu người kiểm tra |

## Dạng 6: thiết kế bản tin vừa bí mật vừa xác thực

**Yêu cầu nào thì thêm công cụ đó:**

| Yêu cầu | Thêm |
|---|---|
| Bí mật | mã hóa bằng khóa phiên, khóa phiên mã bằng khóa công khai **người nhận** |
| Toàn vẹn, nguồn gốc, chống chối bỏ | ký mã băm bằng khóa cá nhân **người gửi** |
| Chống phát lại | số ngẫu nhiên hoặc nhãn thời gian, nằm **trong** phần được ký |

```mermaid
sequenceDiagram
  participant A
  participant B
  B->>A: số ngẫu nhiên N
  Note over A: ký lên H(m, N, tên B)
  A->>B: khóa phiên mã bằng khóa công khai của B
  A->>B: m và chữ ký, mã bằng khóa phiên
  Note over B: giải mã, kiểm chữ ký, so N
```

> **Mẹo:** ghi **tên người nhận** vào phần được ký. Nếu không, B có thể giải mã rồi chuyển chữ ký đó cho C, làm C tưởng A gửi cho mình.
