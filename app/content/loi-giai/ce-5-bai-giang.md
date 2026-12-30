## q-ce-lec-BT1.1

1. Đổi SNR ra tuyến tính: $10^{15/10}=31{,}62$.
2. $C=B\log_2(1+SNR)=10\cdot\log_2(32{,}62)=10\cdot5{,}028\approx50{,}3$ Mbps.

> **Dễ nhầm:** thay thẳng 15 vào công thức. Con số trong $\log_2(1+SNR)$ luôn phải ở dạng tuyến tính.

## q-ce-lec-BT1.2

1. Công suất nhiễu: $N=N_0B=10^{-9}\cdot5\cdot10^6=5\cdot10^{-3}$ W $=5$ mW.
2. $SNR=\dfrac PN=\dfrac{10}5=2$ (≈ 3 dB).
3. $C=5\log_2(1+2)=5\cdot1{,}585\approx7{,}92$ Mbps.

## q-ce-lec-BT1.3

- **A:** $SNR=10$; $C_A=20\log_2(11)=20\cdot3{,}459\approx69{,}2$ Mbps.
- **B:** $SNR=100$; $C_B=10\log_2(101)=10\cdot6{,}658\approx66{,}6$ Mbps.

Hệ thống **A lớn hơn** một chút, dù SNR thấp hơn 10 lần. Băng thông gấp đôi bù được nhiều hơn, vì $C$ tỉ lệ thuận với $B$ nhưng chỉ tăng theo logarit của SNR.

## q-ce-lec-BT1.4

1. $SNR=10^{30/10}=1000$.
2. Từ $C=B\log_2(1+SNR)$: $B=\dfrac C{\log_2(1+SNR)}=\dfrac{10^9}{\log_2(1001)}=\dfrac{10^9}{9{,}967}\approx100{,}3$ MHz.

Đây là mức tối thiểu theo lý thuyết. Hệ thống thật cần rộng hơn vì mã và điều chế không đạt đúng giới hạn Shannon.

## q-ce-lec-BT1.5

| Khối | Chức năng | Ví dụ |
|---|---|---|
| Nguồn | Tạo ra tin cần gửi | Micro, camera |
| Mã hóa nguồn | **Bớt** bit: nén, bỏ dư thừa | MP3, H.264 |
| Mã hóa kênh | **Thêm** bit có kiểm soát để phát hiện và sửa lỗi | Hamming, Turbo, LDPC |
| Điều chế | Đổi bit thành dạng sóng hợp với kênh | QPSK, QAM |
| Kênh truyền | Mang tín hiệu; gây suy hao và nhiễu | Cáp đồng, sợi quang, vô tuyến |
| Giải điều chế | Từ dạng sóng thu suy ra bit | Bộ thu QPSK, QAM |
| Giải mã kênh | Sửa lỗi nhờ các bit thêm | Viterbi, giải mã hội chứng |
| Giải mã nguồn | Khôi phục dữ liệu gốc | Bộ giải nén MP3 |

> **Mẹo nhớ:** phía thu làm ngược thứ tự phía phát. Mã hóa nguồn và mã hóa kênh ngược mục đích nhau: một bên bỏ dư thừa vô ích, một bên thêm dư thừa có ích.

## q-ce-lec-BT1.6

**1) Vì sao dung lượng bị hạn chế?**

$SNR=10^{0{,}5}=3{,}16$ nên hiệu suất phổ tối đa chỉ $\dfrac CB=\log_2(4{,}16)\approx2{,}06$ bit/s/Hz. SNR thấp là do khoảng cách xa làm tín hiệu suy hao, núi che khuất đường truyền, và sóng phản xạ nhiều đường giao thoa với nhau.

**2) Giải pháp**

- *Kiến trúc:* thêm trạm hoặc trạm lặp để rút ngắn khoảng cách; dùng vệ tinh cho vùng quá xa.
- *Ăng-ten:* định hướng để tập trung năng lượng; MIMO để tận dụng đa đường.
- *Tần số:* băng tần thấp truyền xa và vòng qua vật cản tốt hơn.
- *Mã hóa, điều chế:* điều chế bậc thấp kèm mã sửa lỗi mạnh.
- *Băng thông:* mở rộng $B$ hiệu quả hơn tăng công suất.

## q-ce-lec-BT1.7

Đặt $x=\dfrac S{BN_0}>0$ và lấy đạo hàm theo $B$:

$$R'(B)=\log_2e\left[\ln(1+x)-\frac x{1+x}\right]$$

Xét $h(x)=\ln(1+x)-\dfrac x{1+x}$. Có $h(0)=0$ và $h'(x)=\dfrac1{1+x}-\dfrac1{(1+x)^2}=\dfrac x{(1+x)^2}>0$, nên $h(x)>0$ với $x>0$.

Vậy $R'(B)>0$: $R(B)$ đồng biến và đạt cực đại tại đầu mút phải, **$B=B_{max}$**.

## q-ce-lec-BT1.8

Khi $B\to\infty$ thì $x=\dfrac S{BN_0}\to0$. Dùng $\log_2(1+x)\approx x\log_2e$:

$$R_\infty=\lim_{B\to\infty}B\cdot\frac S{BN_0}\log_2e=\frac S{N_0}\log_2e\approx1{,}44\frac S{N_0}$$

**Ý nghĩa:** băng thông vô hạn vẫn chỉ cho dung lượng hữu hạn, vì băng thông rộng thì nhiễu $N_0B$ thu vào cũng nhiều lên.

**Lưu ý:** gợi ý trong đề ghi "$x$ đủ lớn" là nhầm. Công thức xấp xỉ chỉ đúng khi $x$ **đủ nhỏ**, đúng với trường hợp này.

## q-ce-lec-BT2.1

Hai cách phân loại này xét **hai trục khác nhau**:

| | Câu hỏi cần trả lời | Hai loại |
|---|---|---|
| Trục **thời gian** | Tín hiệu xác định tại những thời điểm nào? | *Liên tục:* mọi $t$. *Rời rạc:* chỉ tại $nT_s$ |
| Trục **biên độ** | Giá trị có thể nhận là gì? | *Tương tự:* mọi giá trị trong một khoảng. *Số:* chỉ một tập hữu hạn mức |

Hai cách độc lập nên có thể kết hợp:
- tiếng nói ở đầu ra micro: liên tục và tương tự;
- sau khi lấy mẫu, **chưa** lượng tử hóa: rời rạc nhưng vẫn tương tự;
- sau khi lượng tử hóa: rời rạc và là tín hiệu số.

> **Mẹo nhớ:** lấy mẫu cắt trục thời gian, lượng tử hóa cắt trục biên độ.

## q-ce-lec-BT2.2

| Tín hiệu | Thời gian | Biên độ | Tuần hoàn | Năng lượng / công suất | Tất định / ngẫu nhiên |
|---|---|---|---|---|---|
| 1) Nhiệt độ mỗi phút | Rời rạc | Số, khi đã ghi theo độ chia | Không | Năng lượng (dài hữu hạn) | Ngẫu nhiên |
| 2) $\sin(2\pi t)$ | Liên tục | Tương tự | Có, $T_0=1$ s | Công suất, $P=\frac12$ | Tất định |
| 3) Chuỗi nhịp tim | Rời rạc | Số, sau khi đo | Gần tuần hoàn | Công suất nếu kéo dài | Ngẫu nhiên |
| 4) $\{0,1,0,1,\ldots\}$ | Rời rạc | Số | Có, chu kỳ 2 mẫu | Công suất, $P=\frac{0+1}2=\frac12$ | Tất định |

**Cách suy luận:** đo ngoài thực tế thì thường ngẫu nhiên; viết được công thức chính xác thì tất định; dài hữu hạn thì là tín hiệu năng lượng; lặp mãi thì là tín hiệu công suất.

## q-ce-lec-BT2.3

$x(t)=1$ khi $-1\le t\le1$. Thay biểu thức bên trong vào điều kiện rồi giải theo $t$:

1. $x(t-1)$: $-1\le t-1\le1\Rightarrow0\le t\le2$. Dịch phải 1.
2. $x(2t)$: $-1\le2t\le1\Rightarrow-\frac12\le t\le\frac12$. Nén 2 lần.
3. $x(-t+1)$: $-1\le1-t\le1\Rightarrow0\le t\le2$. Lật rồi dịch phải 1.

Câu 3 trùng câu 1 vì $x$ là hàm chẵn, lật không làm thay đổi hình dạng. Biên độ luôn bằng 1.

```dothi
cỡ | 460 130
x | -2 3 | t
y | 0 1.3
vạch x | 1=1 2=2
vạch y | 1=1
tên | 1) x(t − 1)
đường | -2,0 0,0 0,1 2,1 2,0 3,0
---
cỡ | 460 130
x | -2 3 | t
y | 0 1.3
vạch x | -0.5=-½ 0.5=½
vạch y | 1=1
tên | 2) x(2t)
đường | -2,0 -0.5,0 -0.5,1 0.5,1 0.5,0 3,0
---
cỡ | 460 130
x | -2 3 | t
y | 0 1.3
vạch x | 1=1 2=2
vạch y | 1=1
tên | 3) x(−t + 1), trùng câu 1
đường | -2,0 0,0 0,1 2,1 2,0 3,0
```

## q-ce-lec-BT2.4

**1)** $f_{s,min}=2f_{max}=2\cdot6=12$ kHz.

**2)** Cả hai tần số đều nhỏ hơn 12 kHz nên đều bị **chồng phổ**. Chỉ các thành phần dưới $f_s/2$ còn đúng:

| $f_s$ | Giữ đúng tới | Thành phần 6 kHz hiện thành |
|---|---|---|
| 8 kHz | 4 kHz | $\lvert6-8\rvert=2$ kHz |
| 4 kHz | 2 kHz | $\lvert6-4\rvert=2$ kHz |

Với 4 kHz, méo nặng hơn nhiều vì mọi thành phần từ 2 đến 6 kHz đều bị gập. Chồng phổ đã xảy ra thì không khôi phục được, nên phải lọc thông thấp **trước** khi lấy mẫu.

## q-ce-lec-BT2.5

| | Tín hiệu năng lượng | Tín hiệu công suất |
|---|---|---|
| Điều kiện | $0<E<\infty$ | $0<P<\infty$ |
| Đại lượng còn lại | $P=0$ | $E=\infty$ |
| Thường gặp ở | Tín hiệu hữu hạn hoặc tắt dần | Tín hiệu tuần hoàn, kéo dài mãi |
| Ví dụ | $e^{-t}u(t)$: $E=\int_0^\infty e^{-2t}dt=\frac12$ | $\cos(2\pi t)$: $P=\frac12$ |

**Không tín hiệu nào thuộc cả hai loại**, vì $E$ hữu hạn kéo theo $P=0$. Có tín hiệu không thuộc loại nào, ví dụ $e^{-t}$ trên toàn trục thời gian.

## q-ce-lec-BT2.6

**Không.** $y(t)$ là tín hiệu **ngẫu nhiên**.

- Tín hiệu tất định: biết công thức thì tính được chính xác giá trị tại mọi thời điểm.
- $\cos(2\pi t)$ tính được, nhưng $n(t)$ thì không dự đoán được, nên tổng cũng không dự đoán được.
- Chỉ mô tả được bằng thống kê. Với nhiễu có kỳ vọng 0: $E\{y(t)\}=\cos(2\pi t)$, còn giá trị thật dao động quanh đường này.

Đây chính là tình huống ở bộ thu: tín hiệu phát thì biết dạng, tín hiệu thu thì ngẫu nhiên, nên phải dùng lý thuyết quyết định.

## q-ce-lec-BT2.7

**Trường hợp đúng theo đề, $t\in\mathbb R$:** khi $t\to-\infty$ thì $e^{-at}\to\infty$. Cả năng lượng và công suất đều vô hạn, nên **không thuộc loại nào**.

**Nếu chỉ xét $t\ge0$**, tức $x(t)=Ae^{-at}u(t)$:

$$E=\int_0^\infty A^2e^{-2at}dt=\frac{A^2}{2a}$$

hữu hạn, nên là **tín hiệu năng lượng**.

Khi làm bài nên nêu rõ miền thời gian đang xét, rồi trình bày cả hai trường hợp.

## q-ce-lec-BT2.8

**Chiều ghi**
1. **Micro:** âm thanh thành tín hiệu điện, liên tục và tương tự.
2. **Lọc chống chồng phổ:** bỏ thành phần cao hơn $f_s/2$.
3. **Lấy mẫu** với $f_s\ge2f_{max}$ (tiếng nói thường dùng 8 kHz): thành tín hiệu rời rạc.
4. **Lượng tử hóa và mã hóa** $n$ bit mỗi mẫu: thành tín hiệu số, tốc độ $f_sn$ bit/s.
5. **Nén** (mã hóa nguồn) rồi **lưu**.

**Chiều phát**

6. Đọc file, giải nén.
7. **DAC:** đổi số thành mức điện áp bậc thang.
8. **Lọc thông thấp:** làm mượt, khôi phục tín hiệu liên tục.
9. Khuếch đại ra **loa**.

**Mất mát ở đâu?** Lấy mẫu đúng Nyquist thì không mất thông tin. Lượng tử hóa luôn gây sai số không khôi phục được, chỉ giảm bằng cách tăng số bit.

## q-ce-lec-BT2.9

**a)** Giả sử $E=\int_{-\infty}^\infty|x(t)|^2dt<\infty$. Với mọi $T$:

$$0\le\frac1T\int_{-T/2}^{T/2}|x(t)|^2dt\le\frac ET$$

vì tích phân trên một đoạn không vượt quá tích phân toàn trục. Cho $T\to\infty$: $\dfrac ET\to0$, theo nguyên lý kẹp $P=0$. $\blacksquare$

**b)** Đây là **mệnh đề phản đảo** của a). Giả sử ngược lại $E$ hữu hạn; theo a) thì $P=0$, mâu thuẫn với $P\ne0$. Vậy $E=\infty$. $\blacksquare$

## q-ce-lec-BT3.1

**a)** Chùm có $m=4$ tín hiệu nên $k=2$, $H_2=\{00,01,10,11\}$. Gán nhãn Gray để hai mức kề khác nhau 1 bit:

| Tín hiệu | $s_1$ | $s_2$ | $s_3$ | $s_4$ |
|---|---|---|---|---|
| Mức | $-3$ | $-1$ | $+1$ | $+3$ |
| Nhãn | 00 | 01 | 11 | 10 |

**b)** $T=2T_b=2$ µs. Chia chuỗi 10 01 11 00:

| Khoảng [µs] | $[0,2)$ | $[2,4)$ | $[4,6)$ | $[6,8)$ |
|---|---|---|---|---|
| Cặp bit | 10 | 01 | 11 | 00 |
| Mức | $+3$ | $-1$ | $+1$ | $-3$ |

```dothi
cỡ | 520 190
x | 0 4 | t
y | -3.3 4.2
vạch x | 1=T 2=2T 3=3T 4=4T
vạch y | -3=-3 -1=-1 1=1 3=3
lưới |
tên | Nhãn Gray, T = 2 µs
đường | 0,0 0,3 1,3 1,-1 2,-1 2,1 3,1 3,-3 4,-3 4,0
chữ | 0.5,3.6 10; 1.5,3.6 01; 2.5,3.6 11; 3.5,3.6 00
```

$s(t)$ là đường bậc thang với bốn mức trên. Nếu dùng nhãn tự nhiên thì mức là $+1,-1,+3,-3$; cả hai đều đúng miễn là ghi rõ bảng nhãn.

## q-ce-lec-BT3.2

**a)** $m=4$, $H_2=\{00,01,10,11\}$. Theo nhãn của bài giảng: $00\to s_1,\ 01\to s_2,\ 10\to s_3,\ 11\to s_4$.

**b)** $T=2T_b=2$ µs; mỗi ký hiệu chứa $f_0T=1\cdot2=2$ chu kỳ sóng mang.

| Khoảng [µs] | $[0,2)$ | $[2,4)$ | $[4,6)$ | $[6,8)$ |
|---|---|---|---|---|
| Cặp bit | 10 | 01 | 11 | 00 |
| Tín hiệu | $s_3=-V\cos$ | $s_2=V\sin$ | $s_4=-V\sin$ | $s_1=V\cos$ |
| Bắt đầu ô ở | $-V$, đi lên | 0, đi lên | 0, đi xuống | $+V$, đi xuống |

```dothi
cỡ | 640 170
x | 0 8 | t [µs]
y | -1.1 1.45
vạch x | 2=2 4=4 6=6 8=8
vạch y | -1=-V 1=V
lưới |
hàm | 0 2 | -cos(2*pi*x)
hàm | 2 4 | sin(2*pi*x)
hàm | 4 6 | -sin(2*pi*x)
hàm | 6 8 | cos(2*pi*x)
chữ | 1,1.3 10; 3,1.3 01; 5,1.3 11; 7,1.3 00
```

Biên độ luôn là $V$, chỉ pha nhảy ở ranh giới các ô. Với nhãn Gray ($11\to s_3,\ 10\to s_4$), dãy là $s_4,s_2,s_3,s_1$.

## q-ce-lec-BT3.3

$T_b=1$ µs, quy ước bit 1 → $+V$.

| Bit | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | Trong mỗi $T_b$ |
|---|---|---|---|---|---|---|---|---|---|
| a) NRZ lưỡng cực | $+V$ | $-V$ | $-V$ | $+V$ | $+V$ | $+V$ | $-V$ | $-V$ | Giữ mức suốt $T_b$ |
| b) NRZ đơn cực | $V$ | 0 | 0 | $V$ | $V$ | $V$ | 0 | 0 | Giữ mức suốt $T_b$ |
| c) RZ lưỡng cực | $+V$ | $-V$ | $-V$ | $+V$ | $+V$ | $+V$ | $-V$ | $-V$ | Nửa đầu giữ mức, nửa sau về 0 |
| d) RZ đơn cực | $V$ | 0 | 0 | $V$ | $V$ | $V$ | 0 | 0 | Nửa đầu giữ mức, nửa sau về 0 |

Hình vẽ, với $T$ là $T_b=1$ µs:

```dothi
cỡ | 600 150
x | 0 8 | t
y | -1.2 1.6
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T 8=8T
vạch y | -1=-V 1=V
lưới |
tên | NRZ lưỡng cực
đường | 0,0 0,1 1,1 1,-1 2,-1 2,-1 3,-1 3,1 4,1 4,1 5,1 5,1 6,1 6,-1 7,-1 7,-1 8,-1 8,0
chữ | 0.5,1.35 1; 1.5,1.35 0; 2.5,1.35 0; 3.5,1.35 1; 4.5,1.35 1; 5.5,1.35 1; 6.5,1.35 0; 7.5,1.35 0
---
cỡ | 600 125
x | 0 8 | t
y | 0 1.6
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T 8=8T
vạch y | 1=V
lưới |
tên | NRZ đơn cực
đường | 0,0 0,1 1,1 1,0 2,0 2,0 3,0 3,1 4,1 4,1 5,1 5,1 6,1 6,0 7,0 7,0 8,0 8,0
chữ | 0.5,1.35 1; 1.5,1.35 0; 2.5,1.35 0; 3.5,1.35 1; 4.5,1.35 1; 5.5,1.35 1; 6.5,1.35 0; 7.5,1.35 0
---
cỡ | 600 150
x | 0 8 | t
y | -1.2 1.6
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T 8=8T
vạch y | -1=-V 1=V
lưới |
tên | RZ lưỡng cực
đường | 0,0 0,1 0.5,1 0.5,0 1,0 1,-1 1.5,-1 1.5,0 2,0 2,-1 2.5,-1 2.5,0 3,0 3,1 3.5,1 3.5,0 4,0 4,1 4.5,1 4.5,0 5,0 5,1 5.5,1 5.5,0 6,0 6,-1 6.5,-1 6.5,0 7,0 7,-1 7.5,-1 7.5,0 8,0 8,0
chữ | 0.5,1.35 1; 1.5,1.35 0; 2.5,1.35 0; 3.5,1.35 1; 4.5,1.35 1; 5.5,1.35 1; 6.5,1.35 0; 7.5,1.35 0
---
cỡ | 600 125
x | 0 8 | t
y | 0 1.6
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T 8=8T
vạch y | 1=V
lưới |
tên | RZ đơn cực
đường | 0,0 0,1 0.5,1 0.5,0 1,0 1,0 1.5,0 1.5,0 2,0 2,0 2.5,0 2.5,0 3,0 3,1 3.5,1 3.5,0 4,0 4,1 4.5,1 4.5,0 5,0 5,1 5.5,1 5.5,0 6,0 6,0 6.5,0 6.5,0 7,0 7,0 7.5,0 7.5,0 8,0 8,0
chữ | 0.5,1.35 1; 1.5,1.35 0; 2.5,1.35 0; 3.5,1.35 1; 4.5,1.35 1; 5.5,1.35 1; 6.5,1.35 0; 7.5,1.35 0
```

**Điểm khác khi vẽ:** với NRZ, ba bit 1 liền nhau là một đoạn thẳng dài $3T_b$. Với RZ, chúng là ba xung tách rời, nên dễ đồng bộ hơn nhưng tốn băng thông gấp đôi.

## q-ce-lec-BT3.4

**a)** 000, 001, 010, 011, 100, 101, 110, 111 ($2^3=8$ véc-tơ).

**b)** Đếm số vị trí khác nhau: $d(000,111)=3$; $d(101,100)=1$; $d(001,011)=1$.

**c)** Mỗi véc-tơ có 3 véc-tơ cách nó 1 (đảo từng bit). Có 8 véc-tơ, mỗi cặp bị đếm hai lần: $\dfrac{8\cdot3}2=12$ cặp. Đây cũng là số cạnh của hình lập phương.

## q-ce-lec-BT3.5

**a)** $k=\log_28=3$ bit.

**b)** $H_3=\{000,001,010,011,100,101,110,111\}$.

**c)** Dùng nhãn Gray theo thứ tự các điểm: 000, 001, 011, 010, 110, 111, 101, 100. Hai nhãn liền nhau khác đúng 1 bit, kể cả cặp cuối – đầu.

**Vì sao hợp lý:** nhiễu thường chỉ làm nhầm sang điểm kề bên. Với Gray, lỗi đó chỉ làm sai 1 trong 3 bit nên $BER\approx\dfrac{SER}3$.

## q-ce-lec-BT3.6

**a)**
- **Lấy mẫu** rời rạc hóa **thời gian**: chỉ giữ giá trị tại $nT_s$. Không mất thông tin nếu $f_s\ge2f_{max}$.
- **Lượng tử hóa** rời rạc hóa **biên độ**: làm tròn mỗi mẫu về một trong $L=2^n$ mức để biểu diễn bằng $n$ bit. Bước này luôn có sai số.

**b)** $R_b=f_s\cdot n=8000\cdot3=24000$ bit/s $=24$ kbps. Số mức là $2^3=8$.

## q-ce-lec-BT3.7

**a)** $10101010\oplus10100010=00001000$. Có một bit 1 nên $d_H=1$.

**b)** Có **1 bit lỗi**, ở vị trí thứ 5. Tỉ lệ lỗi trên mẫu này là $\dfrac18=12{,}5\%$.

Không nên coi 12,5% là BER của kênh: mẫu 8 bit quá ngắn. Muốn ước lượng tin cậy phải truyền đủ nhiều bit để gặp hàng chục lỗi trở lên.

## q-ce-lec-BT4.4

**Quy trình chung cho mọi chùm:**
1. Kiểm tra các tín hiệu có tỉ lệ với nhau không để biết số chiều.
2. Chuẩn hóa: $b(t)=\dfrac{\text{dạng sóng}}{\sqrt{\text{năng lượng}}}$.
3. Tọa độ $=\langle s_i,b_j\rangle$.
4. $E_s$ là trung bình của $\|s_i\|^2$; $E_b=\dfrac{E_s}{\log_2m}$.

Giả thiết $f_0T$ nguyên với các sơ đồ có sóng mang.

| Chùm | Cơ sở | Véc-tơ | $E_s$ | $E_b$ |
|---|---|---|---|---|
| NRZ lưỡng cực | $\frac1{\sqrt T}P_T$ | $\pm V\sqrt T$ | $V^2T$ | $V^2T$ |
| NRZ đơn cực | $\frac1{\sqrt T}P_T$ | $V\sqrt T,\ 0$ | $\frac{V^2T}2$ | $\frac{V^2T}2$ |
| RZ lưỡng cực | $\sqrt{\frac2T}P_{T/2}$ | $\pm V\sqrt{\frac T2}$ | $\frac{V^2T}2$ | $\frac{V^2T}2$ |
| RZ đơn cực | $\sqrt{\frac2T}P_{T/2}$ | $V\sqrt{\frac T2},\ 0$ | $\frac{V^2T}4$ | $\frac{V^2T}4$ |
| 4-PAM | $\frac1{\sqrt T}P_T$ | $\pm V\sqrt T,\ \pm3V\sqrt T$ | $5V^2T$ | $\frac52V^2T$ |
| 4-ASK | $\sqrt{\frac2T}P_T\cos2\pi f_0t$ | $\pm V\sqrt{\frac T2},\ \pm3V\sqrt{\frac T2}$ | $\frac52V^2T$ | $\frac54V^2T$ |
| 2-PSK | $\sqrt{\frac2T}P_T\cos2\pi f_0t$ | $\pm V\sqrt{\frac T2}$ | $\frac{V^2T}2$ | $\frac{V^2T}2$ |
| 4-PSK | thêm $\sqrt{\frac2T}P_T\sin2\pi f_0t$ | $\left(\pm V\sqrt{\frac T2},0\right),\ \left(0,\pm V\sqrt{\frac T2}\right)$ | $\frac{V^2T}2$ | $\frac{V^2T}4$ |
| 2-FSK | $\sqrt{\frac2T}P_T\cos2\pi f_1t$ và $\sqrt{\frac2T}P_T\cos2\pi f_2t$ | $\left(V\sqrt{\frac T2},0\right),\ \left(0,V\sqrt{\frac T2}\right)$ | $\frac{V^2T}2$ | $\frac{V^2T}2$ |

**Không gian tín hiệu:** $S=\{a_1b_1(t)\mid a_1\in\mathbb R\}$ với các chùm một chiều; $S=\{a_1b_1(t)+a_2b_2(t)\}$ với 4-PSK và 2-FSK.

**Hình vẽ:** chùm một chiều nằm trên trục số. 4-PSK là bốn điểm trên đường tròn. 2-FSK là hai điểm trên hai trục vuông góc, cách nhau $V\sqrt T$.

```dothi
cỡ | 520 104
x | -1.8 1.8 | b₁
y | -1 1
tên | Hai điểm đối cực: NRZ và RZ lưỡng cực, 2-PSK
điểm | -1,0 s₂; 1,0 s₁
---
cỡ | 520 104
x | -1.8 1.8 | b₁
y | -1 1
tên | NRZ và RZ đơn cực
điểm | 0,0 s₂; 1,0 s₁
---
cỡ | 520 104
x | -4 4 | b₁
y | -1 1
vạch x | -3=-3 -1=-1 1=1 3=3
tên | 4-PAM và 4-ASK
điểm | -3,0; -1,0; 1,0; 3,0
---
cỡ | 330 300
x | -1.5 1.5 | b₁
y | -1.5 1.5 | b₂
tên | 4-PSK
tròn | 0,0,1
điểm | 1,0 s₁; 0,1 s₂; -1,0 s₃; 0,-1 s₄
---
cỡ | 330 300
x | -1.5 1.5 | b₁
y | -1.5 1.5 | b₂
tên | 2-FSK
đứt | 1,0 0,1
điểm | 1,0 s₁; 0,1 s₂
```

## q-ce-lec-BT4.5

Giả thiết $f_0T$ nguyên.

**a)** $\int_0^TV^2\cos(2\pi f_0t)\sin(2\pi f_0t)dt=\dfrac{V^2}2\int_0^T\sin(4\pi f_0t)dt=0$: **trực giao**.

**b)** $E_{s_1}=E_{s_2}=\dfrac{V^2T}2$. Chuẩn hóa:

$$b_1=\sqrt{\tfrac2T}P_T\cos2\pi f_0t,\qquad b_2=\sqrt{\tfrac2T}P_T\sin2\pi f_0t$$

**c)** $s_1=\left(V\sqrt{\tfrac T2},\,0\right)$, $s_2=\left(0,\,V\sqrt{\tfrac T2}\right)$.

**d)** $E_s=\dfrac{V^2T}2$; mỗi tín hiệu mang 1 bit nên $E_b=E_s$.

## q-ce-lec-BT4.8

**a)** Khai triển $\cos(2\pi f_0t+\theta)=\cos\theta\cos2\pi f_0t-\sin\theta\sin2\pi f_0t$. Chọn:

$$b_1=\sqrt{\tfrac2T}P_T\cos2\pi f_0t,\qquad b_2=-\sqrt{\tfrac2T}P_T\sin2\pi f_0t$$

Dấu trừ ở $b_2$ giúp tọa độ gọn là $(\cos\theta_i,\sin\theta_i)$.

**b)** $\theta=0,\frac\pi2,\pi,\frac{3\pi}2$ cho $(1,0),\ (0,1),\ (-1,0),\ (0,-1)$: bốn điểm trên đường tròn bán kính 1.

```dothi
cỡ | 330 300
x | -1.5 1.5 | b₁
y | -1.5 1.5 | b₂
vạch x | -1=-1 1=1
vạch y | -1=-1 1=1
tròn | 0,0,1
đứt | 1,0 0,1
điểm | 1,0 s₁; 0,1 s₂; -1,0 s₃; 0,-1 s₄
```

**c)** $d_{min}=\sqrt{1^2+1^2}=\sqrt2$.

**d)** Cùng biên độ, cùng tần số, chỉ khác pha: **4-PSK**.

## q-ce-lec-BT5.1

| | MAP | ML |
|---|---|---|
| Câu hỏi | Ký hiệu nào **có khả năng đã gửi nhất** khi thấy $\rho$? | Ký hiệu nào **giải thích $\rho$ tốt nhất**? |
| Quy tắc | $\arg\max\Pr(s_i\mid\rho)$ | $\arg\max f(\rho\mid s_i)$ |
| Cần biết xác suất phát? | Có, $\Pr(s_i)$ | Không |
| Xác suất lỗi | Nhỏ nhất | Nhỏ nhất chỉ khi đồng xác suất |

**Mối liên hệ**, theo Bayes:

$$\Pr(s_i\mid\rho)=\frac{f(\rho\mid s_i)\Pr(s_i)}{f(\rho)}$$

$f(\rho)$ không phụ thuộc $i$ nên MAP chính là ML có thêm trọng số $\Pr(s_i)$. Khi **các ký hiệu đồng xác suất**, trọng số như nhau và hai tiêu chuẩn cho cùng kết quả.

## q-ce-lec-BT5.2

**1. Mô hình:** $\rho=s_i+n$, các thành phần nhiễu độc lập, $n_j\sim\mathcal N\left(0,\dfrac{N_0}2\right)$. Vậy khi phát $s_i$, $\rho_j\sim\mathcal N\left(s_{ij},\dfrac{N_0}2\right)$.

**2. Hàm hợp lẽ** là tích các mật độ:

$$f(\rho\mid s_i)=\prod_{j=1}^d\frac1{\sqrt{\pi N_0}}e^{-\frac{(\rho_j-s_{ij})^2}{N_0}}=(\pi N_0)^{-d/2}\exp\left(-\frac{\sum_j(\rho_j-s_{ij})^2}{N_0}\right)$$

**3. Nhận ra khoảng cách:** tổng trong số mũ chính là $d_E^2(\rho,s_i)$.

**4. Kết luận:** hệ số phía trước không phụ thuộc $i$; hàm $e^{-u/N_0}$ giảm theo $u$. Do đó:

$$\arg\max_if(\rho\mid s_i)=\arg\min_id_E^2(\rho,s_i)=\arg\min_id_E(\rho,s_i)\qquad\blacksquare$$

## q-ce-lec-BT5.4

Mật độ chuẩn $\varphi(x)=\frac1{\sqrt{2\pi}}e^{-x^2/2}$ có tính chất $\varphi'(x)=-x\varphi(x)$. Tích phân từng phần:

$$E\{X^4\}=\int x^3\cdot x\varphi(x)dx=\left[-x^3\varphi(x)\right]_{-\infty}^{\infty}+3\int x^2\varphi(x)dx=0+3E\{X^2\}=3$$

vì $E\{X^2\}=\sigma^2=1$.

**Tổng quát:** với $X\sim\mathcal N(0,\sigma^2)$ thì $E\{X^4\}=3\sigma^4$.

## q-ce-lec-BT5.5

Tính $d^2$ từ $r=(0{,}2;\,0{,}7)$:

| Tín hiệu | $d^2$ |
|---|---|
| $(-1,0)$ | $1{,}44+0{,}49=1{,}93$ |
| $(1,0)$ | $0{,}64+0{,}49=1{,}13$ |
| $(0,1)$ | $0{,}04+0{,}09=\mathbf{0{,}13}$ |
| $(0,-1)$ | $0{,}04+2{,}89=2{,}93$ |

Quyết định **$(0,1)$**. Giá trị $N_0=0{,}5$ không ảnh hưởng tới quyết định ML, chỉ ảnh hưởng tới xác suất quyết định sai.

## q-ce-lec-BT5.6

1. Trung trực của $(-1,1)$ và $(1,1)$ là $x=0$; của $(1,-1)$ và $(1,1)$ là $y=0$.
2. Hai trục tọa độ chia mặt phẳng thành bốn vùng. Vùng Voronoi của mỗi điểm là **góc phần tư chứa nó**.

```dothi
cỡ | 400 340
x | -2.2 2.2 | b₁
y | -2.2 2.2 | b₂
tên | Đường đỏ là biên, vùng tô là của (1, 1)
vùng | 0,0 2.2,0 2.2,2.2 0,2.2
đỏ | -2.2,0 2.2,0
đỏ | 0,-2.2 0,2.2
điểm | 1,1 (1, 1); 1,-1 (1, −1); -1,1 (−1, 1); -1,-1 (−1, −1)
```

Các cặp chéo nhau, ví dụ $(-1,-1)$ và $(1,1)$, có trung trực $x+y=0$ nhưng đường này không tạo thêm biên vì chỉ chạm các vùng tại gốc.

**Hệ quả:** bộ thu QPSK chỉ cần xét **dấu** của từng tọa độ.

## q-ce-lec-BT5.7

Mã do ExamOS viết và đã chạy thử.

```python
import numpy as np
from math import erfc, sqrt
rng = np.random.default_rng(1)
Eb, n = 1.0, 10**6
sim, ly = [], []
for dB in range(0, 11, 2):
    N0 = Eb / 10**(dB / 10)
    bit = rng.integers(0, 2, n)
    s = (2 * bit - 1) * sqrt(Eb)                    # BPSK: bit 1 -> +1, bit 0 -> -1
    rho = s + sqrt(N0 / 2) * rng.standard_normal(n)
    # ML: chọn điểm gần hơn trong hai điểm +-sqrt(Eb)
    dec = (abs(rho - sqrt(Eb)) < abs(rho + sqrt(Eb))).astype(int)
    sim.append(np.mean(dec != bit)); ly.append(0.5 * erfc(sqrt(Eb / N0)))
    print(f"{dB:2d} dB  mô phỏng {sim[-1]:.2e}  lý thuyết {ly[-1]:.2e}")

import matplotlib.pyplot as plt
plt.semilogy(range(0, 11, 2), sim, "o", range(0, 11, 2), ly, "-")
plt.xlabel("Eb/N0 [dB]"); plt.ylabel("BER"); plt.grid(True, which="both"); plt.show()
```

**Giải thích:**
- So khoảng cách tới $\pm\sqrt{E_b}$ tương đương với xét dấu của $\rho$.
- Các điểm mô phỏng nằm sát đường $\frac12\mathrm{erfc}\sqrt{E_b/N_0}$. Riêng ở 10 dB chỉ có vài lỗi trong $10^6$ bit nên dao động lớn.

Đường lý thuyết để đối chiếu:

```dothi
cỡ | 600 330
x | 0 12 | Eb/N₀ [dB]
y | -6 0 | BER
vạch x | 2=2 4=4 6=6 8=8 10=10 12=12
vạch y | -1=10⁻¹ -2=10⁻² -3=10⁻³ -4=10⁻⁴ -5=10⁻⁵ -6=10⁻⁶
lưới |
hàm | 0 10.52 | log(0.5*erfc(sqrt(1*10^(x/10))))
chữ | 7.86,-3.5 lý thuyết
```

## q-ce-lec-BT5.8

**Ý nghĩa của đường biên:** là tập hợp các điểm cách đều hai tín hiệu kề nhau. Điểm thu ở bên nào thì bộ thu chọn tín hiệu bên đó. Biên càng xa tín hiệu thì nhiễu càng khó đẩy điểm thu sang vùng khác.

**Khi nhiễu tăng:** hình dạng vùng Voronoi **không đổi**, vì nó chỉ phụ thuộc vị trí các tín hiệu (với ký hiệu đồng xác suất). Cái thay đổi là đám mây điểm thu quanh mỗi tín hiệu **rộng ra**, nên dễ vượt biên hơn và xác suất lỗi tăng.

```dothi
cỡ | 330 300
x | -2.6 2.6 | b₁
y | -2.6 2.6 | b₂
tên | Nhiễu nhỏ: mây điểm nằm gọn trong vùng
tròn | 1,1,0.6
tròn | 1,-1,0.6
tròn | -1,1,0.6
tròn | -1,-1,0.6
đỏ | -2.6,0 2.6,0
đỏ | 0,-2.6 0,2.6
điểm | 1,1; 1,-1; -1,1; -1,-1
---
cỡ | 330 300
x | -2.6 2.6 | b₁
y | -2.6 2.6 | b₂
tên | Nhiễu lớn: biên đỏ giữ nguyên, mây tràn qua biên
tròn | 1,1,1.45
tròn | 1,-1,1.45
tròn | -1,1,1.45
tròn | -1,-1,1.45
đỏ | -2.6,0 2.6,0
đỏ | 0,-2.6 0,2.6
điểm | 1,1; 1,-1; -1,1; -1,-1
```

> Nếu các ký hiệu **không** đồng xác suất và dùng MAP, biên dời về phía ký hiệu ít xảy ra hơn, và độ dời đó có phụ thuộc $N_0$.

## q-ce-lec-BT5.9

**1. Mô hình kênh fading:** $\rho=h\,s_i+n$, với $h$ là hệ số kênh ngẫu nhiên có biên độ phân bố Rayleigh. Kênh làm co giãn và xoay chùm tín hiệu nên so $\rho$ trực tiếp với $s_i$ là **không còn đúng**.

**2. Khi biết $h$** (ước lượng nhờ tín hiệu hoa tiêu): có điều kiện theo $h$, $\rho$ vẫn là Gauss quanh $hs_i$. ML trở thành khoảng cách tới chùm **đã qua kênh**:

$$s_R=\arg\min_i\|\rho-h\,s_i\|^2$$

Cách làm tương đương là cân bằng kênh: tính $\rho/h$ rồi so với $s_i$ như bình thường.

**3. Khi không biết $h$:** phải lấy trung bình hàm hợp lẽ theo phân bố của $h$, hoặc dùng điều chế vi sai, trong đó thông tin nằm ở **độ thay đổi pha** giữa hai ký hiệu liên tiếp nên không cần biết $h$.

## q-ce-lec-BT6.1

**a)** $h(t)=s(T-t)$. Lật và dịch xung chữ nhật trên $[0,T]$ được chính nó: $h(t)=1$ trên $[0,T]$, bằng 0 ở ngoài.

```dothi
cỡ | 460 130
x | 0 2.4 | t
y | 0 1.3
vạch x | 1=T
vạch y | 1=1
tên | h(t)
đường | 0,0 0,1 1,1 1,0 2.4,0
```

**b)** $y(t)=\int s(\tau)h(t-\tau)d\tau$ là độ dài phần chồng nhau của hai xung:

$$y(t)=\begin{cases}t,&0\le t\le T\\2T-t,&T<t\le2T\\0,&\text{khác}\end{cases}$$

Đồ thị là tam giác cân, đỉnh $T$ tại $t=T$. Giá trị đỉnh bằng đúng **năng lượng** của $s(t)$: $\int_0^T1\,dt=T$. Vì vậy phải lấy mẫu tại $t=T$.

```dothi
cỡ | 460 160
x | 0 2.4 | t
y | 0 1.25
vạch x | 1=T 2=2T
vạch y | 1=T
tên | y(t)
đường | 0,0 1,1 2,0
điểm đỏ | 1,1
```

## q-ce-lec-BT6.2

Quy ước bit $1\to s_1$, $0\to s_2$.

**a)** Sóng vuông $+1,-1,+1,-1,+1,-1,\ldots$, mỗi mức dài $T$.

```dothi
cỡ | 600 160
x | 0 7 | t
y | -1.2 1.7
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T
vạch y | -1=-1 1=1
lưới |
tên | Dạng sóng truyền s(t)
đường | 0,0 0,1 1,1 1,-1 2,-1 2,1 3,1 3,-1 4,-1 4,1 5,1 5,-1 6,-1 6,0
chữ | 0.5,1.45 1; 1.5,1.45 0; 2.5,1.45 1; 3.5,1.45 0; 4.5,1.45 1; 5.5,1.45 0
```

**b)** $b_1(t)=\dfrac1{\sqrt T}P_T(t)$ nên $h(t)=b_1(T-t)=\dfrac1{\sqrt T}P_T(t)$.

**c)** Đầu ra là đường gấp khúc: từ 0 lên $+\sqrt T$ tại $T$, xuống $-\sqrt T$ tại $2T$, lên $+\sqrt T$ tại $3T$, … Đồ thị cắt trục hoành ở giữa mỗi chu kỳ.

```dothi
cỡ | 600 170
x | 0 7 | t
y | -1.2 1.4
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T
vạch y | -1=-√T 1=√T
lưới |
tên | Đầu ra bộ lọc phối hợp, chấm là mẫu
đường | 0,0 1,1 2,-1 3,1 4,-1 5,1 6,-1 7,0
điểm đỏ | 1,1; 2,-1; 3,1; 4,-1; 5,1; 6,-1
```

**d)** Mẫu tại $T,2T,3T,\ldots$ là $+\sqrt T,-\sqrt T,+\sqrt T,-\sqrt T,\ldots$ Dấu dương ứng với bit 1, âm ứng với bit 0: thu lại đúng 101010.

## q-ce-lec-BT6.3

**a)** $E_{s_1}=\int_0^TA^2\cos^2(2\pi f_ct)dt=\dfrac{A^2T}2$ khi $f_cT$ nguyên. $s_2=-s_1$ nên chỉ cần một véc-tơ:

$$b_1(t)=\sqrt{\tfrac2T}\cos(2\pi f_ct),\quad0\le t<T$$

**b)** Chiếu $r(t)=s_1(t)+n(t)$ lên $b_1$:

$$\rho_1=\langle s_1,b_1\rangle+\langle n,b_1\rangle=A\sqrt{\tfrac T2}+n_1,\qquad n_1\sim\mathcal N\left(0,\tfrac{N_0}2\right)$$

**c)** Hai điểm $\pm A\sqrt{T/2}$ đối xứng qua 0 nên biên là 0: chọn $s_1$ nếu $\rho_1>0$, chọn $s_2$ nếu $\rho_1<0$.

Xác suất lỗi: $\dfrac12\mathrm{erfc}\sqrt{\dfrac{A^2T}{2N_0}}$.

## q-ce-lec-BT6.4

**a)** Bốn pha cách nhau 90°:

$$s_i(t)=\sqrt{\frac{2E_s}T}\,P_T(t)\cos\left(2\pi f_0t+(2i-1)\frac\pi4\right),\quad i=1,2,3,4$$

**b)** Sơ đồ bộ thu gồm hai nhánh song song:

```mermaid
flowchart LR
  R["r(t)"] --> I["Bộ lọc phối hợp nhánh I<br/>theo cos"]
  R --> Q["Bộ lọc phối hợp nhánh Q<br/>theo −sin"]
  I --> S1["Lấy mẫu (n+1)T"] --> D["Quyết định theo<br/>dấu của ρ1, ρ2"]
  Q --> S2["Lấy mẫu (n+1)T"] --> D
  D --> B["Giải ánh xạ Gray<br/>→ 2 bit"]
```

Cơ sở: $b_1=\sqrt{\frac2T}P_T\cos2\pi f_0t$, $b_2=-\sqrt{\frac2T}P_T\sin2\pi f_0t$.

**c)** Mã mô phỏng ở mức véc-tơ, do ExamOS viết và đã chạy thử:

```python
import numpy as np
from math import erfc, sqrt
rng = np.random.default_rng(1)
n, Eb, N0 = 10**6, 1.0, 0.1                     # Eb/N0 = 10 dB
bit = rng.integers(0, 2, (n, 2))
s = (1 - 2 * bit) * sqrt(Eb)                    # (±1, ±1): bốn góc phần tư
rho = s + sqrt(N0 / 2) * rng.standard_normal((n, 2))   # mẫu đầu ra MF
print("BER mô phỏng", np.mean((rho < 0) != bit), " lý thuyết", 0.5 * erfc(sqrt(Eb / N0)))
print("độ lệch chuẩn mỗi đám mây:", (rho - s).std(), "=", sqrt(N0 / 2))
```

Chùm thu là bốn đám mây nhỏ tách rời nhau. BER lý thuyết ở 10 dB là $3{,}9\cdot10^{-6}$, nên 2 triệu bit chỉ có khoảng 8 lỗi.

## q-ce-lec-BT6.5

**a)** $R=\dfrac{R_b}k=\dfrac{10^6}3\approx333{,}3$ ksym/s; $T=\dfrac1R=3$ µs.

**b)** Mỗi ký hiệu lấy **1 mẫu** tại $t=(n+1)T$: 333,3 nghìn mẫu/s.

**c)** Đầu ra bộ lọc phối hợp chỉ đạt đỉnh, và chỉ không lẫn ký hiệu khác, đúng tại $(n+1)T$. Lấy mẫu lệch gây ra hai hậu quả:
- biên độ mẫu giảm, SNR giảm;
- lẫn một phần ký hiệu kề bên, tức có ISI.

Chùm ở đây có $2^3=8$ tín hiệu, các điểm gần nhau nên sai lệch nhỏ cũng dễ gây quyết định sai.

## q-ce-lec-BT6.6

**a)** Khai triển khoảng cách: $\|\rho-s_i\|^2=\|\rho\|^2-2R_{\rho,s_i}+E_{s_i}$. Bỏ $\|\rho\|^2$ vì chung cho mọi $i$:

$$s_R=\arg\max_i\left[R_{\rho,s_i}-\frac12E_{s_i}\right]$$

**b)**

| | $R_{\rho,s_i}$ | $\frac12E_{s_i}$ | Thước đo |
|---|---|---|---|
| $s_1$ | 0,9 | 0,5 | 0,4 |
| $s_2$ | 1,5 | 1 | **0,5** |
| $s_3$ | 1,0 | 0,75 | 0,25 |

Chọn **$s_2$**. Khoảng cách giữa các thước đo khá nhỏ, nên không được bỏ qua số hạng năng lượng.

## q-ce-lec-BT6.7

**a)** $h(t)=s(T-t)=\sqrt{\dfrac{2E_b}T}\cos(2\pi f_c(T-t))$ trên $[0,T]$. Khi $f_cT$ nguyên, $h(t)=s(t)$.

**b)** Tại $t=T$: biên độ tín hiệu là $\int s^2=E_b$; phương sai nhiễu là $\dfrac{N_0}2\int h^2=\dfrac{N_0}2E_b$. Do đó:

$$SNR=\frac{E_b^2}{\frac{N_0}2E_b}=\frac{2E_b}{N_0}$$

**c)** Bộ tích phân thông thường, không nhân sóng mang: $\int_0^T\cos(2\pi f_ct)dt=0$ khi $f_cT$ nguyên. Tín hiệu bị triệt hoàn toàn còn nhiễu thì vẫn còn, nên $SNR\approx0$.

Muốn dùng bộ tích phân phải **nhân với sóng mang trước**. Khi đó ta có bộ thu tương quan, tương đương bộ lọc phối hợp.

## q-ce-lec-BT6.8

**1.** Đầu ra tại $t=T$ của bộ lọc $h$ bất kỳ:
- phần tín hiệu: $\int_0^Ts(\tau)h(T-\tau)d\tau$;
- công suất nhiễu: $\dfrac{N_0}2\int h^2(t)dt$.

$$SNR=\frac{\left(\int s(\tau)h(T-\tau)d\tau\right)^2}{\frac{N_0}2\int h^2(t)dt}$$

**2.** Bất đẳng thức Cauchy–Schwarz:

$$\left(\int s(\tau)h(T-\tau)d\tau\right)^2\le\int s^2(\tau)d\tau\cdot\int h^2(T-\tau)d\tau=E_s\int h^2(t)dt$$

**3.** Thay vào: $SNR\le\dfrac{E_s}{N_0/2}=\dfrac{2E_s}{N_0}$, một cận **không phụ thuộc $h$**.

**4.** Dấu bằng xảy ra khi $h(T-\tau)=c\,s(\tau)$, tức $h(t)=c\,s(T-t)$. Với $c=1$ ta được đúng bộ lọc phối hợp. $\blacksquare$

**Ý nghĩa:** SNR lớn nhất chỉ phụ thuộc **năng lượng** tín hiệu và $N_0$, không phụ thuộc hình dạng xung.

## q-ce-lec-BT7.1

**Lý do toán học:** đối số của erfc trong các công thức lỗi có dạng $\dfrac d{2\sqrt{N_0}}$ hoặc $\sqrt{c\dfrac{E_b}{N_0}}$. Khoảng cách và năng lượng không bao giờ âm, nên đối số luôn $\ge0$.

**Lý do vật lý:** nếu $x<0$ thì $\mathrm{erfc}(x)>1$ và $\frac12\mathrm{erfc}(x)>\frac12$, nghĩa là bộ thu nhị phân sai **nhiều hơn tung đồng xu**. Khi đó chỉ cần đảo quyết định là tốt hơn, nên bộ thu ML không bao giờ rơi vào trường hợp này.

Trường hợp xấu nhất là $x=0$ (hai tín hiệu trùng nhau hoặc nhiễu vô hạn), khi đó $P_e=\dfrac12$.

## q-ce-lec-BT7.2

**Vùng Voronoi:** bốn điểm $-3A,-A,+A,+3A$ có các biên ở trung điểm: $-2A,\ 0,\ 2A$.

| Điểm | Vùng | Số biên |
|---|---|---|
| $-3A$ | $(-\infty,-2A)$ | 1 |
| $-A$ | $(-2A,0)$ | 2 |
| $+A$ | $(0,2A)$ | 2 |
| $+3A$ | $(2A,\infty)$ | 1 |

**SER:** mỗi biên cách điểm $A$, xác suất vượt một biên là $p=\Pr(n>A)=\dfrac12\mathrm{erfc}\dfrac A{\sqrt{N_0}}$. Lấy trung bình bốn điểm đồng xác suất:

$$P_s=\frac{p+2p+2p+p}4=\frac32p=\frac34\,\mathrm{erfc}\left(\frac A{\sqrt{N_0}}\right)$$

## q-ce-lec-BT7.3

**1)** $E_{s_i}=\dfrac{2E_b}T\int_0^T\cos^2(\cdot)dt=\dfrac{2E_b}T\cdot\dfrac T2=E_b$ cho cả hai.

**2)** Hai tín hiệu trực giao nên cần hai véc-tơ:

$$b_1=\sqrt{\tfrac2T}\cos2\pi f_0t,\quad b_2=\sqrt{\tfrac2T}\cos2\pi f_1t,\quad S=\{a_1b_1+a_2b_2\mid a_1,a_2\in\mathbb R\}$$

**3)** $s_1=(\sqrt{E_b},0)$, $s_2=(0,\sqrt{E_b})$.

**4)** $d=\sqrt{E_b+E_b}=\sqrt{2E_b}$, do đó:

$$P_e=\frac12\mathrm{erfc}\left(\frac{\sqrt{2E_b}}{2\sqrt{N_0}}\right)=\frac12\mathrm{erfc}\sqrt{\frac{E_b}{2N_0}}$$

Kém 2-PSK đúng 3 dB.

## q-ce-lec-BT7.4

**Chứng minh.**

$$\Pr(n>x)=\int_x^\infty\frac1{\sqrt{2\pi}\sigma}e^{-\frac{u^2}{2\sigma^2}}du$$

Đặt $t=\dfrac u{\sqrt2\sigma}$, $du=\sqrt2\sigma\,dt$, cận dưới thành $\dfrac x{\sqrt2\sigma}$:

$$\Pr(n>x)=\frac1{\sqrt\pi}\int_{x/\sqrt2\sigma}^\infty e^{-t^2}dt=\frac12\,\mathrm{erfc}\left(\frac x{\sqrt2\sigma}\right)$$

theo định nghĩa $\mathrm{erfc}(z)=\dfrac2{\sqrt\pi}\int_z^\infty e^{-t^2}dt$. $\blacksquare$

**Ý nghĩa vật lý:** trong AWGN, $\sigma^2=\dfrac{N_0}2$ nên $\Pr(n>x)=\dfrac12\mathrm{erfc}\dfrac x{\sqrt{N_0}}$. Lấy $x$ là khoảng cách từ ký hiệu tới đường biên thì đây chính là **xác suất nhiễu đẩy điểm thu qua biên**, tức xác suất quyết định sai. $x$ lớn hoặc $N_0$ nhỏ thì xác suất này giảm rất nhanh.

## q-ce-lec-BT7.5

Giải $\dfrac12\mathrm{erfc}(x)=BER$ rồi lấy $\dfrac{E_b}{N_0}=x^2$:

| BER | $\mathrm{erfc}(x)$ | $x$ | $E_b/N_0$ | dB |
|---|---|---|---|---|
| $10^{-5}$ | $2\cdot10^{-5}$ | 3,016 | 9,10 | **9,59** |
| $10^{-3}$ | $2\cdot10^{-3}$ | 2,185 | 4,77 | **6,79** |

**Nhận xét:** chỉ cần thêm 2,8 dB (năng lượng gấp 1,9 lần) là BER giảm **100 lần**. Lý do: erfc giảm nhanh cỡ $e^{-x^2}$, nên đường BER ở thang log càng về sau càng dốc.

## q-ce-lec-BT7.6

Mã do ExamOS viết và đã chạy thử.

```python
import numpy as np
from math import erfc, sqrt
rng = np.random.default_rng(1)
dB = np.arange(0, 13, 2)
ly = [0.5 * erfc(sqrt(10**(d / 10))) for d in dB]
sim = []
for d in dB:
    err = n = 0
    while err < 100 and n < 2 * 10**7:          # dừng khi đủ 100 lỗi hoặc hết 2.10^7 bit
        noise = sqrt(0.5 / 10**(d / 10)) * rng.standard_normal(10**6)
        err += int(np.sum(1 + noise < 0)); n += 10**6   # đối xứng nên chỉ cần phát +1
    sim.append(err / n if err else np.nan)
    print(f"{d:2d} dB  mô phỏng {err / n:.2e}  lý thuyết {ly[d // 2]:.2e}  ({err} lỗi / {n} bit)")

import matplotlib.pyplot as plt
plt.semilogy(dB, ly, "-", label="Lý thuyết"); plt.semilogy(dB, sim, "o", label="Monte Carlo")
plt.xlabel("Eb/N0 [dB]"); plt.ylabel("BER"); plt.legend(); plt.grid(True, which="both"); plt.show()
```

**Nhận xét:**
- Từ 0 đến 8 dB hai kết quả gần như trùng nhau.
- Ở 10 dB số lỗi ít hơn nên dao động lớn hơn. Ở 12 dB, BER lý thuyết chỉ $9\cdot10^{-9}$: $2\cdot10^7$ bit thường không gặp lỗi nào, muốn đo được phải cần cỡ $10^{10}$ bit.
- Quy tắc nên nhớ: mô phỏng đủ để có khoảng **100 lỗi** thì ước lượng mới tin cậy.

Đường lý thuyết để đối chiếu:

```dothi
cỡ | 600 330
x | 0 12 | Eb/N₀ [dB]
y | -6 0 | BER
vạch x | 2=2 4=4 6=6 8=8 10=10 12=12
vạch y | -1=10⁻¹ -2=10⁻² -3=10⁻³ -4=10⁻⁴ -5=10⁻⁵ -6=10⁻⁶
lưới |
hàm | 0 10.52 | log(0.5*erfc(sqrt(1*10^(x/10))))
chữ | 7.86,-3.5 lý thuyết
```

## q-ce-lec-BT8.6

**1)** Cặp biến đổi cơ bản: $\mathrm{sinc}(t/T)\leftrightarrow T\,\mathrm{rect}(fT)$. Vậy $P(f)=T\,\mathrm{rect}(fT)$: bằng $T$ khi $|f|\le\dfrac1{2T}$, bằng 0 ở ngoài.

**2)** Với ký hiệu $\pm A$ độc lập, đồng xác suất:

$$G_s(f)=\frac{A^2}T|P(f)|^2=\frac{A^2}T\cdot T^2\,\mathrm{rect}(fT)=A^2T\,\mathrm{rect}(fT)$$

Thay $A=1$, $T=1$ s: $G_s(f)=\mathrm{rect}(f)$, hình chữ nhật cao 1 trên $|f|\le0{,}5$ Hz.

```dothi
cỡ | 460 160
x | -1.5 1.5 | f [Hz]
y | 0 1.3
vạch x | -0.5=-0,5 0.5=0,5
vạch y | 1=1
đường | -1.5,0 -0.5,0 -0.5,1 0.5,1 0.5,0 1.5,0
```

> **Đối xứng cần nhớ:** xung chữ nhật theo thời gian cho phổ sinc²; xung sinc theo thời gian cho phổ chữ nhật.

## q-ce-lec-BT9.3

**Hướng làm:** $x(t)=p(t)*q(t)$ với $p=q$ (chẵn), nên $X(f)=P(f)^2$ và $P(f)=\sqrt{X(f)}$.

**1. Lấy căn phổ raised cosine**, dùng $\frac12(1+\cos2u)=\cos^2u$:

$$P(f)=\begin{cases}\sqrt T,&|f|\le\frac{1-\alpha}{2T}\\[4pt]\sqrt T\cos\left[\frac{\pi T}{2\alpha}\left(|f|-\frac{1-\alpha}{2T}\right)\right],&\frac{1-\alpha}{2T}<|f|\le\frac{1+\alpha}{2T}\\[4pt]0,&\text{khác}\end{cases}$$

**2. Biến đổi Fourier ngược** được xung **root raised cosine (RRC)**:

$$p(t)=\frac{4\alpha}{\pi\sqrt T}\cdot\frac{\cos\left((1+\alpha)\frac{\pi t}T\right)+\frac T{4\alpha t}\sin\left((1-\alpha)\frac{\pi t}T\right)}{1-\left(\frac{4\alpha t}T\right)^2}$$

**Lưu ý:** riêng $p(t)$ **có** ISI. Chỉ khi ghép hai bộ lọc phát và thu, tổng thể $x(t)$ mới là raised cosine và không có ISI.

## q-ce-lec-BT9.7

**1)** Băng cơ sở: $B=\dfrac R2(1+\alpha)=\dfrac{1+\alpha}2\le2{,}5$ cho $\alpha\le4$. Nhưng hệ số cuốn chỉ nằm trong $[0,1]$, nên lớn nhất là **$\alpha=1$**, khi đó $B=1$ MHz, vẫn còn dư nhiều.

(Nếu hiểu là thông dải: $B=R(1+\alpha)=2$ MHz, cũng thỏa mãn.)

**2)** $P(f)=\sqrt{X(f)}$. Với $\alpha=1$, phần phẳng biến mất:

$$P(f)=\sqrt T\cos\left(\frac{\pi|f|T}2\right),\quad|f|\le\frac1T$$

Băng thông mỗi bên vẫn là $\dfrac{1+\alpha}{2T}=1$ MHz, vì lấy căn không làm phổ rộng ra hay hẹp đi.

## q-ce-lec-BT9.8

**1)** Đây là xung raised cosine với $\alpha=1$. Phổ:

$$X(f)=\begin{cases}\dfrac T2\left[1+\cos(\pi fT)\right],&|f|\le\dfrac1T\\0,&\text{khác}\end{cases}$$

**2)** Kiểm tra $\sum_nX\left(f-\dfrac nT\right)=T$. Phổ thật kéo tới $\dfrac1T$; $f_{max}$ là chỗ ta cắt phổ.

- **$f_{max}<\dfrac1{2T}$:** các bản sao rời nhau, có khe hở nơi tổng bằng 0. Có ISI.
- **$f_{max}=\dfrac1{2T}$:** các bản sao vừa chạm nhau nhưng tổng bằng chính $X(f)$, không phải hằng số. Có ISI.
- **$f_{max}>\dfrac1{2T}$, giữ đủ tới $\dfrac1T$:** với $0\le f\le\dfrac1T$:

$$X(f)+X\left(f-\tfrac1T\right)=\tfrac T2\left[1+\cos\pi fT\right]+\tfrac T2\left[1-\cos\pi fT\right]=T$$

vì $\cos(\pi fT-\pi)=-\cos\pi fT$. **Không có ISI.**

Vậy điều kiện $f_{max}\ge\dfrac1{2T}$ chỉ là cần; còn phải có đúng hình dạng phổ.

## q-ce-lec-BT9.9

**1)** Đây là xung raised cosine tổng quát với hệ số cuốn $\alpha$:

$$X(f)=\begin{cases}T,&|f|\le\frac{1-\alpha}{2T}\\[4pt]\frac T2\left[1-\sin\left(\frac{\pi T}\alpha\left(|f|-\frac1{2T}\right)\right)\right],&\frac{1-\alpha}{2T}<|f|\le\frac{1+\alpha}{2T}\\[4pt]0,&\text{khác}\end{cases}$$

Dạng này tương đương dạng có $1+\cos\left(\frac{\pi T}\alpha\left(|f|-\frac{1-\alpha}{2T}\right)\right)$ trong bài giảng.

**2)** Hai sườn dốc của hai bản sao kề nhau đối xứng qua điểm $\left(\dfrac1{2T},\dfrac T2\right)$:

- **$f_{max}\ge\dfrac{1+\alpha}{2T}$:** giữ đủ phổ. Phần sườn của bản sao này bù đúng phần thiếu của bản sao kia, tổng bằng $T$ ở mọi nơi. **Không có ISI.**
- **$f_{max}<\dfrac{1+\alpha}{2T}$:** mất phần đuôi, tổng nhỏ hơn $T$ trong vùng chuyển tiếp. **Có ISI.**

Ví dụ với $\alpha=0{,}5$, $T=1$: tại $f=0{,}4$ đủ phổ thì $0{,}794+0{,}206=1$; cắt ở 0,5 thì chỉ còn 0,794.

## q-ce-lec-BT10.1

Băng cơ sở: $B=\dfrac R2(1+\alpha)\Rightarrow R=\dfrac{2B}{1+\alpha}$. 2-PAM có $k=1$ nên $R_b=R$.

1. Lý tưởng, $\alpha=0$: $R_b=2\cdot4000=8$ kbps.
2. RRC, $\alpha=0{,}25$: $R_b=\dfrac{8}{1{,}25}=6{,}4$ kbps.

## q-ce-lec-BT10.2

256-PAM: $k=\log_2256=8$ bit mỗi ký hiệu, $R_b=\dfrac{2kB}{1+\alpha}$.

1. Lý tưởng: $R_b=2\cdot8\cdot4000=64$ kbps.
2. RRC, $\alpha=0{,}2$: $R_b=\dfrac{64}{1{,}2}\approx53{,}3$ kbps.

## q-ce-lec-BT10.4

1. $\dfrac{E_b}{N_0}=10^{0{,}8}=6{,}31$; $\sqrt{6{,}31}=2{,}512$.
2. $P_b=\dfrac12\mathrm{erfc}(2{,}512)\approx1{,}91\cdot10^{-4}$.

**Ý nghĩa:** trung bình cứ $\dfrac1{1{,}91\cdot10^{-4}}\approx5200$ bit thì có 1 bit lỗi. Mức này tạm chấp nhận được cho thoại, nhưng truyền dữ liệu cần thêm mã sửa lỗi hoặc tăng $E_b/N_0$ (khoảng 9,6 dB để đạt $10^{-5}$).

## q-ce-lec-BT10.5

$b_1$ có năng lượng 1 nên tín hiệu $s_i=a_iA\,b_1(t)$ có năng lượng $a_i^2A^2$, tức bình phương tọa độ.

| | Các mức | Năng lượng từng tín hiệu | $E_s$ | $k$ | $E_b$ |
|---|---|---|---|---|---|
| 2-PAM | $\pm A$ | $A^2,\ A^2$ | $A^2$ | 1 | $A^2$ |
| 4-PAM | $\pm A,\ \pm3A$ | $A^2,A^2,9A^2,9A^2$ | $\frac{A^2+A^2+9A^2+9A^2}4=5A^2$ | 2 | $2{,}5A^2$ |

Nếu định nghĩa mức theo điện áp, $s_i(t)=a_iVP_T(t)$, thì thay $A=V\sqrt T$.

## q-ce-lec-BT10.7

1. 8-PAM: $k=3$; $R=\dfrac{48}3=16$ kBd.
2. $B=\dfrac R2(1+\alpha)=8\cdot1{,}3=10{,}4$ kHz.
3. $\eta=\dfrac{R_b}B=\dfrac{48}{10{,}4}\approx4{,}62$ bps/Hz.

**Kiểm tra:** $\eta=\dfrac{2k}{1+\alpha}=\dfrac6{1{,}3}=4{,}62$.

## q-ce-lec-BT10.8

**Phổ công suất.** Với $p(t)$ lý tưởng, phổ băng cơ sở $G(f)$ phẳng trên $|f|\le\dfrac1{2T}$. Nhân với $\cos(2\pi f_0t)$ dời phổ sang hai bên:

$$G'(f)=\frac14\left[G(f-f_0)+G(f+f_0)\right]$$

Đồ thị gồm hai khối chữ nhật rộng $\dfrac1T$, tâm $\pm f_0$. Băng thông gấp đôi băng cơ sở.

**Vì sao BER không đổi?**
1. BER chỉ phụ thuộc khoảng cách giữa các điểm tín hiệu so với $N_0$.
2. Nhân sóng mang chỉ thay véc-tơ cơ sở, từ $p(t)$ sang $\sqrt2\,p(t)\cos2\pi f_0t$. Ở cùng $E_b$, tọa độ các điểm giữ nguyên nên khoảng cách giữ nguyên.
3. Nhiễu trắng có cùng phương sai $\dfrac{N_0}2$ theo mọi véc-tơ cơ sở đơn vị.

Điều kiện là giải điều chế **đúng tần số và đúng pha**. Lệch pha $\varphi$ làm biên độ thu giảm còn $\cos\varphi$ lần và BER tăng.

## q-ce-lec-BT10.9

**Hiệu suất phổ:** $\eta=\dfrac{2k}{1+\alpha}$.
- A: $\eta=2$ bps/Hz.
- B: $\eta=\dfrac6{1{,}5}=4$ bps/Hz.

**Độ nhạy với nhiễu:** ở cùng $E_b$, $d_{min}^2=4E_b$ với A và $\dfrac47E_b$ với B. B kém 7 lần, tức cần thêm khoảng **8,45 dB** để cùng BER.

| | Ưu điểm | Nhược điểm | Hợp với |
|---|---|---|---|
| A | Chống nhiễu tốt, bộ thu đơn giản | Tốn băng thông gấp đôi; bộ lọc lý tưởng không thực hiện được | Kênh nhiều nhiễu, dư băng thông |
| B | Tiết kiệm nửa băng thông; bộ lọc thực hiện được, ít nhạy với lệch đồng bộ | Cần SNR cao | Kênh sạch, băng thông hiếm |

## q-ce-lec-BT11.1

Thông dải: $B=R(1+\alpha)$; 2-PSK có $k=1$ nên $R_b=R=\dfrac B{1+\alpha}$.

1. Lý tưởng: $R_b=4$ kbps.
2. RRC, $\alpha=0{,}2$: $R_b=\dfrac4{1{,}2}\approx3{,}33$ kbps.

Bằng một nửa 2-PAM trên cùng băng thông, vì PSK là thông dải.

## q-ce-lec-BT11.6

Công thức gần đúng cho m-PSK với nhãn Gray:

$$P_b\approx\frac1k\,\mathrm{erfc}\sqrt{k\sin^2\frac\pi m\cdot\frac{E_b}{N_0}}$$

1. $m=16$, $k=4$; $\dfrac{E_b}{N_0}=10^{1{,}2}=15{,}85$.
2. $\sin\dfrac\pi{16}=0{,}1951$, bình phương $0{,}03806$.
3. Trong căn: $4\cdot0{,}03806\cdot15{,}85=2{,}413$, căn $1{,}553$.
4. $\mathrm{erfc}(1{,}553)\approx0{,}0280$, nên $P_b\approx\dfrac{0{,}0280}4\approx7{,}0\cdot10^{-3}$.

Mức lỗi này khá cao. 16 điểm chen trên một đường tròn là không hiệu quả, nên từ 16 điểm trở lên người ta thường chuyển sang QAM.
