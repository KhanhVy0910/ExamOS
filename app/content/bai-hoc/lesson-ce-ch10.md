## Bài tập: công thức cần dùng

Chương này ra thi nhiều nhất. Gần như mọi câu đều bắt đầu bằng $k=\log_2m$ và $R=\dfrac{R_b}k$.

| | m-PAM, băng cơ sở | m-ASK, thông dải |
|---|---|---|
| Băng thông lý tưởng | $\dfrac R2$ | $R$ |
| Băng thông RRC | $\dfrac R2(1+\alpha)$ | $R(1+\alpha)$ |
| Hiệu suất phổ lý tưởng | $2k$ | $k$ |
| Hiệu suất phổ RRC | $\dfrac{2k}{1+\alpha}$ | $\dfrac k{1+\alpha}$ |
| Tốc độ bit lớn nhất | $R_b=\eta B$ | $R_b=\eta B$ |

$$BER\approx\frac{m-1}{mk}\mathrm{erfc}\sqrt{\frac{3k}{m^2-1}\cdot\frac{E_b}{N_0}}$$

| $m$ | $k$ | $\eta$ lý tưởng | $\dfrac{m-1}{mk}$ | $\dfrac{3k}{m^2-1}$ | Kém 2-PAM |
|---|---|---|---|---|---|
| 2 | 1 | 2 | 0,5 | 1 | 0 dB |
| 4 | 2 | 4 | 0,375 | 0,4 | 4,0 dB |
| 8 | 3 | 6 | 0,292 | 0,143 | 8,5 dB |
| 16 | 4 | 8 | 0,234 | 0,0471 | 13,3 dB |

## Dạng 1: băng thông và hiệu suất phổ

**Cách giải:** $k\to R\to B\to\eta=R_b/B$.

**Ví dụ.** 16-PAM, $R_b=32$ kbps.

- $k=4$, $R=8$ kBd
- Lý tưởng: $B=4$ kHz, $\eta=8$
- RRC $\alpha=0{,}25$: $B=5$ kHz, $\eta=6{,}4$

**Kiểm tra:** $\dfrac{32}5=6{,}4=\dfrac8{1{,}25}$. Đúng.

> **Dễ nhầm:** hiệu suất phổ **không** phụ thuộc $R_b$. Đề cho $R_b$ để đánh lạc hướng.

## Dạng 2: tốc độ bit lớn nhất qua kênh

**Cách giải:** $R_b=\eta B$.

**Ví dụ.** Kênh băng cơ sở $B=3$ kHz.

| | Lý tưởng | RRC $\alpha=0{,}5$ |
|---|---|---|
| 2-PAM | $2\cdot3=6$ kbps | 4 kbps |
| 8-PAM | $6\cdot3=18$ kbps | 12 kbps |

## Dạng 3: thời gian một dạng sóng

$T=kT_b=\dfrac k{R_b}$. Ví dụ 16-PAM, $R_b=8$ kbps: $T=\dfrac4{8000}=0{,}5$ ms.

## Dạng 4: khoảng cách giữa hai nhãn Gray

**Nhận biết:** "khoảng giữa hai véc-tơ có mã Gray ... và ...".

**Cách giải:**

1. Đổi mỗi mã Gray ra số nhị phân: giữ bit đầu, mỗi bit sau bằng bit nhị phân vừa có XOR bit Gray tiếp theo.
2. Trừ hai số ra số bước.
3. Nhân với $2\alpha$, vì hai mức kề cách nhau $2\alpha$.

**Ví dụ.** 16-PAM, mã 0110 và 1101.

| Gray | Từng bước | Nhị phân | Vị trí |
|---|---|---|---|
| 0110 | $0;\ 0\oplus1=1;\ 1\oplus1=0;\ 0\oplus0=0$ | 0100 | 4 |
| 1101 | $1;\ 1\oplus1=0;\ 0\oplus0=0;\ 0\oplus1=1$ | 1001 | 9 |

Cách nhau 5 bước nên khoảng cách là $5\cdot2\alpha=10\alpha$.

```mang
vị trí | 0 1 2 3 4 5 6 7
nhãn | 0000 0001 0011 0010 *0110 0111 0101 0100
vị trí | 8 9 10 11 12 13 14 15
nhãn | 1100 *1101 1111 1110 1010 1011 1001 1000
```

## Dạng 5: năng lượng và khoảng cách của m-PAM

$$E_s=\frac{m^2-1}3\alpha^2,\qquad E_b=\frac{E_s}k,\qquad d_{min}=2\alpha=2\sqrt{\frac{3k}{m^2-1}E_b}$$

**Ví dụ.** 8-PAM với $E_b=1$: $d_{min}=2\sqrt{\dfrac9{63}}\approx0{,}756$, trong khi 2-PAM là 2.

```dothi
cỡ | 600 80
tên | 4-PAM cùng trục với α = 1
x | -4 4 | 
y | -0.5 0.5
vạch x | -3 -1 1 3
điểm | -3,0 00; -1,0 01; 1,0 11; 3,0 10
```

## Dạng 6: tính BER và so sánh theo dB

**Ví dụ 1.** 2-PAM, $E_b=4\cdot10^{-6}$ J, $N_0=10^{-6}$ W/Hz. $\dfrac{E_b}{N_0}=4$, $BER=\dfrac12\mathrm{erfc}(2)\approx2{,}34\cdot10^{-3}$.

**Ví dụ 2.** 16-PAM kém 8-PAM bao nhiêu? Chia hai hệ số trong căn: $\dfrac{0{,}1429}{0{,}0471}\approx3{,}04$, tức $10\lg3{,}04\approx4{,}8$ dB.

> **Quy luật:** khi $m$ đã lớn, mỗi lần gấp đôi $m$ mất thêm khoảng 5 đến 6 dB, chỉ được thêm 1 bit.

## Dạng 7: vẽ phổ và đọc biểu đồ mắt

**Phổ khi dùng bộ lọc lý tưởng:** hình chữ nhật từ $-\dfrac R2$ đến $\dfrac R2$. Chiều cao là $\sigma_a^2\dfrac{\lvert P\rvert^2}T$.

**Đọc biểu đồ mắt:**

```dothi
cỡ | 600 190
x | 0 2 | t
y | -1.3 1.3
vạch x | 0.5 1=lấy_mẫu 1.5
hàm | 0 2 | sin(pi*x/2)
hàm | 0 2 | 0-sin(pi*x/2)
hàm | 0 2 | cos(pi*x/2)^2*1+sin(pi*x/2)^2
hàm | 0 2 | 0-1
đỏ | 1,-1 1,1
chữ | 1.32,0.35 độ mở dọc
```

| Nhìn thấy | Nghĩa là |
|---|---|
| Mở **dọc** rộng | Chịu nhiễu tốt |
| Mở **ngang** rộng | Chịu lệch thời điểm lấy mẫu tốt |
| Mắt khép | Nhiễu hoặc ISI mạnh, BER cao |
| Chỗ mở rộng nhất | Thời điểm nên lấy mẫu |

## Dạng 8: so sánh hai hệ thống

**Cách trả lời:** lập bảng ba dòng rồi kết luận theo cái đề cần tiết kiệm.

**Ví dụ.** Cùng $R_b=12$ kbps: A là 2-PAM lý tưởng, B là 8-PAM với $\alpha=0{,}5$.

| | A | B |
|---|---|---|
| $R$ | 12 kBd | 4 kBd |
| $B$ | 6 kHz | $\frac42\cdot1{,}5=3$ kHz |
| $\eta$ | 2 | 4 |
| $E_b/N_0$ cần thêm | 0 | 8,5 dB |

Thiếu **băng thông** thì chọn B, thiếu **công suất** thì chọn A.
