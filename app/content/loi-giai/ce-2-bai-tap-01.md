## q-ce-bt01-1

**Công thức Shannon:** $C=B\log_2(1+SNR)$, với $SNR$ ở dạng **tuyến tính**. Đề cho dB nên phải đổi trước: $SNR=10^{SNR_{dB}/10}$.

**1)** $SNR=10^{1{,}2}=15{,}85$. $C=20\cdot\log_2(16{,}85)=20\cdot4{,}075\approx81{,}5$ Mbps.

**2)** SNR mới là 15 dB, tức $10^{1{,}5}=31{,}62$. $C'=20\log_2(32{,}62)\approx100{,}6$ Mbps. Tăng $\dfrac{100{,}6-81{,}5}{81{,}5}\approx23{,}4\%$.

**3)** $B$ nằm ngoài logarit nên $C$ tỉ lệ thuận với $B$: $C''=2\cdot81{,}5\approx163$ Mbps, tăng 100%.

**Nhận xét:** gấp đôi công suất (thêm 3 dB) chỉ được thêm 23,4%, còn gấp đôi băng thông (giữ nguyên SNR) được thêm 100%. Dung lượng tăng tuyến tính theo $B$ nhưng chỉ tăng theo logarit của SNR.

## q-ce-bt01-2

**1)** Công suất nhiễu: $N=N_0B=2\cdot10^{-10}\cdot8\cdot10^6=1{,}6\cdot10^{-3}$ W $=1{,}6$ mW.

**2)** $SNR=\dfrac PN=\dfrac{20}{1{,}6}=12{,}5$. Đổi ra dB: $10\lg12{,}5\approx10{,}97$ dB.

**3)** $C=8\log_2(1+12{,}5)=8\cdot3{,}755\approx30{,}0$ Mbps.

> **Dễ nhầm:** $N_0$ có đơn vị W/Hz, phải nhân với $B$ mới ra công suất. Thay vào công thức Shannon thì dùng 12,5, không dùng 10,97.

## q-ce-bt01-3

Đổi SNR ra tuyến tính, tính $C/B=\log_2(1+SNR)$ trước rồi nhân $B$:

| Hệ thống | SNR tuyến tính | $C/B$ [bit/s/Hz] | $B$ [MHz] | $C$ [Mbps] |
|---|---|---|---|---|
| A | $10^{0{,}6}=3{,}98$ | 2,32 | 40 | 92,7 |
| B | $10^{2{,}5}=316{,}2$ | 8,31 | 10 | 83,1 |
| C | $10^{1{,}5}=31{,}6$ | 5,03 | 20 | 100,6 |

**1)** Thứ tự giảm dần: **C > A > B**.

**2)** Hiệu suất phổ ở cột thứ ba.

**3)** **Không.** B có hiệu suất phổ cao nhất (8,31) nhưng dung lượng thấp nhất, vì băng thông quá hẹp. Dung lượng là **tích** của băng thông và hiệu suất phổ, nên hệ cân bằng cả hai như C lại thắng.

## q-ce-bt01-4

**1)** Từ $C=B\log_2(1+SNR)$ suy ra $B=\dfrac C{\log_2(1+SNR)}$. Với $SNR=10^{2{,}5}=316{,}2$: $B=\dfrac{2\cdot10^9}{8{,}309}\approx240{,}7$ MHz.

**2)** Từ cùng công thức suy ra $SNR=2^{C/B}-1$. Với $C/B=\dfrac{2000}{100}=20$: $SNR=2^{20}-1\approx1{,}05\cdot10^6$, tức khoảng **60,2 dB**.

**3)** Không khả thi: SNR 60 dB quá cao đối với liên kết vô tuyến. Có thể:
- dùng băng thông rộng hơn: chuyển lên sóng milimet hoặc gộp nhiều sóng mang;
- dùng nhiều ăng-ten (MIMO) để truyền song song nhiều luồng;
- rút ngắn chặng hoặc thay bằng cáp quang.

## q-ce-bt01-5

**1)** Đặt $x=\dfrac S{BN_0}>0$. Đạo hàm:

$$R'(B)=\log_2e\left[\ln(1+x)-\frac x{1+x}\right]$$

Xét $h(x)=\ln(1+x)-\dfrac x{1+x}$: $h(0)=0$ và $h'(x)=\dfrac x{(1+x)^2}>0$, nên $h(x)>0$ với mọi $x>0$. Do đó $R'(B)>0$, $R$ đồng biến và chọn **$B=B_{max}$**.

**2)** Thay số với $S/N_0=2\cdot10^7$:

| $B$ [MHz] | $x$ | $R$ [Mbps] |
|---|---|---|
| 1 | 20 | $1\cdot\log_221=4{,}39$ |
| 10 | 2 | $10\cdot\log_23=15{,}85$ |
| 100 | 0,2 | $100\cdot\log_21{,}2=26{,}30$ |

**3)** Khi $B\to\infty$ thì $x\to0$, dùng $\log_2(1+x)\approx x\log_2e$:

$$R_\infty=B\cdot\frac S{BN_0}\log_2e=\frac S{N_0}\log_2e\approx2\cdot10^7\cdot1{,}443=28{,}85\text{ Mbps}$$

**4)** Băng thông rộng thêm thì bộ thu cũng hứng thêm nhiễu: $N=N_0B$ tăng, còn $S$ cố định, nên SNR giảm. Hai tác động bù nhau và dung lượng tiến tới giới hạn.

## q-ce-bt01-6

**1)** $\eta=\dfrac{R_b}B=\dfrac{34}{20}=1{,}7$ bit/s/Hz.

**2)** Shannon yêu cầu $\eta\le\log_2(1+SNR)$, nên $SNR_{min}=2^{1{,}7}-1=2{,}25$, tức $10\lg2{,}25\approx3{,}52$ dB.

**3)** Băng thông xấp xỉ $R_s=\dfrac{R_b}k\le B$ cho $k\ge\dfrac{34}{20}=1{,}7$. $k$ phải nguyên nên $k=2$, $m=2^2=4$.

**4)** Đường đi trạm → vệ tinh → trạm dài $2\cdot35786=71572$ km:

$$t=\frac{71572}{3\cdot10^5}\approx0{,}2386\text{ s}=238{,}6\text{ ms}<500\text{ ms}$$

Yêu cầu được đáp ứng. Lưu ý nếu ứng dụng cần hỏi và đáp (khứ hồi) thì trễ khoảng 477 ms, chỉ còn rất ít thời gian cho xử lý.

## q-ce-bt01-7

### Phần 1. Các khối trong cuộc gọi video 4G

| Khối | Chức năng | Ví dụ |
|---|---|---|
| Nguồn tin | Tạo tín hiệu cần truyền | Camera, micro |
| Mã hóa nguồn | Nén, bỏ phần dư thừa | H.264 cho hình, AMR cho tiếng |
| Mã hóa kênh | Thêm bit dư **có kiểm soát** để phát hiện và sửa lỗi | Mã Turbo |
| Điều chế | Đổi bit thành dạng sóng hợp với kênh | QPSK, 16-QAM trên OFDM |
| Kênh truyền | Môi trường truyền; gây suy hao, nhiễu, fading | Sóng vô tuyến |
| Giải điều chế | Từ dạng sóng thu suy ra bit | Bộ thu QPSK, 16-QAM |
| Giải mã kênh | Dùng bit dư để sửa lỗi | Giải mã Turbo |
| Giải mã nguồn | Giải nén | Giải mã H.264 |
| Nơi nhận tin | Hiển thị, phát lại | Màn hình, loa |

### Phần 2. Mạng ở vùng núi

**3)** $SNR=10^{0{,}5}=3{,}16$, nên $\dfrac CB=\log_2(4{,}16)\approx2{,}06$ bit/s/Hz. Nguyên nhân SNR thấp:
- *fading diện rộng:* khoảng cách xa gây suy hao, núi che khuất gây bóng che;
- *fading diện hẹp:* sóng phản xạ nhiều đường tới máy thu với pha khác nhau, có lúc triệt tiêu nhau.

**4)** Một số giải pháp:
- đặt thêm trạm hoặc trạm lặp để rút ngắn khoảng cách;
- dùng ăng-ten định hướng hoặc MIMO;
- dùng băng tần thấp để truyền xa và ít bị che hơn;
- điều chế bậc thấp kèm mã sửa lỗi mạnh;
- dùng vệ tinh cho vùng quá xa.

## q-ce-bt01-8

| Tín hiệu | Thời gian | Biên độ | Tuần hoàn | Năng lượng / công suất | Tất định / ngẫu nhiên |
|---|---|---|---|---|---|
| 1) ECG trước ADC | Liên tục | Tương tự | Gần tuần hoàn, không chặt chẽ | Công suất | Ngẫu nhiên |
| 2) File WAV | Rời rạc | Số | Không | Năng lượng | Ngẫu nhiên |
| 3) $3\cos100\pi t+2\sin60\pi t$ | Liên tục | Tương tự | Có, $T_0=0{,}1$ s | Công suất | Tất định |
| 4) Nhiễu nhiệt | Liên tục | Tương tự | Không | Công suất | Ngẫu nhiên |
| 5) $(0{,}5)^n,\ n\ge0$ | Rời rạc | Không lượng tử hóa | Không | Năng lượng | Tất định |

**Giải thích các ô dễ sai:**
- **2)** File có độ dài hữu hạn nên năng lượng hữu hạn.
- **3)** Hai tần số 50 Hz và 30 Hz có ước chung lớn nhất 10 Hz nên $f_0=10$ Hz. Công suất $P=\dfrac{3^2}2+\dfrac{2^2}2=6{,}5$.
- **5)** Rời rạc theo thời gian chưa đủ để là tín hiệu số: biên độ nhận vô số giá trị. Năng lượng $E=\sum_{n\ge0}0{,}25^n=\dfrac1{1-0{,}25}=\dfrac43$.

## q-ce-bt01-9

**1)** Thành phần cao nhất là $f_{max}=7$ kHz, nên $f_{s,min}=2f_{max}=14$ kHz.

**2)** Lấy mẫu 10 kHz thì chỉ giữ đúng được tần số dưới 5 kHz. Thành phần 7 kHz bị gập về $|7-10|=3$ kHz, **trùng** với thành phần 3 kHz sẵn có. Sau khôi phục, hai thành phần cộng lại thành $1{,}5\cos(2\pi\cdot3000t)$: biên độ sai và không thể tách ra.

**3)** $L=2^{12}=4096$ mức; $R_b=f_s\cdot n=16\cdot12=192$ kbps.

**4)** Cần $f_sn\le128$ kbps nhưng vẫn phải có $f_s\ge14$ kHz. Cách đơn giản: giữ $f_s=16$ kHz và giảm xuống $n=\dfrac{128}{16}=8$ bit/mẫu. Đổi lại, nhiễu lượng tử tăng. Không được giảm $f_s$ xuống dưới 14 kHz.

## q-ce-bt01-10

**Cách nhận biết:** tính $E=\int|x|^2dt$. Nếu hữu hạn và khác 0 thì là tín hiệu năng lượng. Nếu $E=\infty$ thì tính công suất trung bình $P$.

**1)** $E=\int_0^\infty A^2e^{-2at}dt=\dfrac{A^2}{2a}$: **năng lượng**.

**2)** Hàm chẵn nên gấp đôi câu 1: $E=\dfrac{A^2}a$: **năng lượng**.

**3)** Khi $t\to-\infty$, $e^{-at}\to\infty$ rất nhanh nên cả $E$ và $P$ đều vô hạn: **không thuộc loại nào**. So với câu 1, khác biệt nằm ở chỗ thiếu $u(t)$.

**4)** Tuần hoàn nên $E=\infty$. $P=\dfrac1{T_0}\int_0^\tau A^2dt=\dfrac{A^2\tau}{T_0}$: **công suất**.

**5)** $|e^{j\theta}|=1$ nên $|x_5|^2=A^2$ không đổi, $P=A^2$: **công suất**.

## q-ce-bt01-11

**1) $x_1=Kt^{-1/3}$, $t>0$.**
- $\int_0^\tau K^2t^{-2/3}dt=3K^2\tau^{1/3}\to\infty$: không phải tín hiệu năng lượng.
- $P=\lim\dfrac{3K^2\tau^{1/3}}{2\tau}=\lim\dfrac{3K^2}{2\tau^{2/3}}=0$: không phải tín hiệu công suất.
- Vậy **không thuộc loại nào**.

**2) $x_2=K/t$, $t\ge1$.** $E=\int_1^\infty\dfrac{K^2}{t^2}dt=K^2\left[-\dfrac1t\right]_1^\infty=K^2$ hữu hạn: **tín hiệu năng lượng**.

**3) $x_3=Kt^{-1/2}$, $t>0$.** $\int_0^\tau\dfrac{K^2}tdt=K^2\left[\ln t\right]_0^\tau=\infty$ ngay tại $t=0$. Năng lượng trên mọi khoảng chứa 0 đều vô hạn nên công suất cũng vô hạn: **không thuộc loại nào**.

> **Bài học:** $E=\infty$ chưa đủ để kết luận là tín hiệu công suất. Phải kiểm tra thêm $0<P<\infty$.

## q-ce-bt01-12

**(a)** $g_1$ tắt dần và không lặp lại nên dùng **năng lượng**. Tách hai khoảng:

- $\int_{-2}^03^2dt=9\cdot2=18$
- $\int_0^\infty9e^{-2t/3}dt=9\cdot\dfrac32=13{,}5$

$E=18+13{,}5=31{,}5$.

**(b)** $g_2$ tuần hoàn chu kỳ 4 nên dùng **công suất**, tính trên một chu kỳ:

$$P=\frac14\int_{-2}^2t^2dt=\frac14\cdot\frac{t^3}3\Big|_{-2}^{2}=\frac14\cdot\frac{16}3=\frac43$$

## q-ce-bt01-14

**Đọc hình:** $x(t)=t$ trên $[0,2]$; $x(t)=2$ trên $[2,3]$; bằng 0 ở ngoài. Các mốc cần theo dõi là 0, 2, 3.

**Cách làm chung:** với $x(at+b)$, giải $at+b=$ mốc để tìm vị trí mới của từng mốc.

| Tín hiệu | Mốc 0 | Mốc 2 | Mốc 3 | Hình dạng |
|---|---|---|---|---|
| 1) $x(-t)$ | 0 | $-2$ | $-3$ | Lật: bằng 2 trên $[-3,-2]$, giảm về 0 tại 0 |
| 2) $x(t-1)$ | 1 | 3 | 4 | Dịch phải 1 |
| 3) $x(2t+2)$ | $-1$ | 0 | $\frac12$ | Dịch trái, nén 2 lần |
| 4) $x(1-\frac t2)$ | 2 | $-2$ | $-4$ | Lật, giãn 2 lần: bằng 2 trên $[-4,-2]$, giảm về 0 tại 2 |

```dothi
cỡ | 560 150
x | -5 5 | t
y | 0 2.4
vạch x | -3=-3 -2=-2
vạch y | 2=2
tên | 1) x(−t)
đường | -5,0 -3,0 -3,2 -2,2 0,0 5,0
---
cỡ | 560 150
x | -5 5 | t
y | 0 2.4
vạch x | 1=1 3=3 4=4
vạch y | 2=2
tên | 2) x(t − 1)
đường | -5,0 1,0 3,2 4,2 4,0 5,0
---
cỡ | 560 150
x | -5 5 | t
y | 0 2.4
vạch x | -1=-1 0.5=½
vạch y | 2=2
tên | 3) x(2t + 2)
đường | -5,0 -1,0 0,2 0.5,2 0.5,0 5,0
---
cỡ | 560 150
x | -5 5 | t
y | 0 2.4
vạch x | -4=-4 -2=-2 2=2
vạch y | 2=2
tên | 4) x(1 − t/2)
đường | -5,0 -4,0 -4,2 -2,2 2,0 5,0
```

**5)** Biểu thức từng đoạn:

$$x(2t+2)=\begin{cases}2t+2,&-1\le t\le0\\2,&0<t\le\frac12\\0,&\text{khác}\end{cases}$$

## q-ce-bt01-15

**Đọc hình:** các mốc của $g$ là $t=2$ (nhảy từ 0 xuống $-1$), $t=6$ (đi lên qua 0), $t=8$ (đỉnh $0{,}5$), $t=12$ (về 0).

Giải phương trình "biến bên trong = mốc" để có vị trí mới:

| Biến đổi | Mốc 2 | Mốc 6 | Mốc 8 | Mốc 12 | Ý nghĩa |
|---|---|---|---|---|---|
| a) $g(t-3)$ | 5 | 9 | 11 | 15 | Dịch phải 3 |
| b) $g(t+2)$ | 0 | 4 | 6 | 10 | Dịch trái 2 |
| c) $g(2t)$ | 1 | 3 | 4 | 6 | Nén 2 lần |
| d) $g(4-t)$ | 2 | $-2$ | $-4$ | $-8$ | Lật rồi dịch |

```dothi
cỡ | 560 170
x | -9 16 | t
y | -1.1 0.8
vạch x | 5=5 9=9 11=11 15=15
vạch y | -1=-1 0.5=0,5
tên | a) g(t − 3)
đường | -9,0 5,0 5,-1 9,0 11,0.5 15,0 16,0
---
cỡ | 560 170
x | -9 16 | t
y | -1.1 0.8
vạch x | 4=4 6=6 10=10
vạch y | -1=-1 0.5=0,5
tên | b) g(t + 2)
đường | -9,0 0,0 0,-1 4,0 6,0.5 10,0 16,0
---
cỡ | 560 170
x | -9 16 | t
y | -1.1 0.8
vạch x | 1=1 3=3 4=4 6=6
vạch y | -1=-1 0.5=0,5
tên | c) g(2t)
đường | -9,0 1,0 1,-1 3,0 4,0.5 6,0 16,0
---
cỡ | 560 170
x | -9 16 | t
y | -1.1 0.8
vạch x | -8=-8 -4=-4 -2=-2 2=2
vạch y | -1=-1 0.5=0,5
tên | d) g(4 − t)
đường | -9,0 -8,0 -4,0.5 -2,0 2,-1 2,0 16,0
```

**Vẽ câu d từ trái sang phải:** bằng 0 tại $-8$, tăng tới $0{,}5$ tại $-4$, giảm qua 0 tại $-2$, xuống $-1$ tại $2$ rồi nhảy về 0.

Các phép này chỉ thay đổi trục thời gian, giá trị trên trục tung giữ nguyên.

## q-ce-bt01-16

**1)** $T_b=\dfrac1{R_b}=\dfrac1{2\cdot10^6}=0{,}5$ µs. Mức của từng bit:

| Bit | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | Cách giữ mức |
|---|---|---|---|---|---|---|---|---|---|
| NRZ lưỡng cực | $-V$ | $+V$ | $+V$ | $-V$ | $+V$ | $+V$ | $-V$ | $-V$ | Suốt $T_b$ |
| NRZ đơn cực | 0 | $V$ | $V$ | 0 | $V$ | $V$ | 0 | 0 | Suốt $T_b$ |
| RZ lưỡng cực | $-V$ | $+V$ | $+V$ | $-V$ | $+V$ | $+V$ | $-V$ | $-V$ | Nửa đầu $T_b$, nửa sau về 0 |
| RZ đơn cực | 0 | $V$ | $V$ | 0 | $V$ | $V$ | 0 | 0 | Nửa đầu $T_b$, nửa sau về 0 |

Hình vẽ, với $T$ là $T_b=0{,}5$ µs:

```dothi
cỡ | 600 150
x | 0 8 | t
y | -1.2 1.6
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T 8=8T
vạch y | -1=-V 1=V
lưới |
tên | NRZ lưỡng cực
đường | 0,0 0,-1 1,-1 1,1 2,1 2,1 3,1 3,-1 4,-1 4,1 5,1 5,1 6,1 6,-1 7,-1 7,-1 8,-1 8,0
chữ | 0.5,1.35 0; 1.5,1.35 1; 2.5,1.35 1; 3.5,1.35 0; 4.5,1.35 1; 5.5,1.35 1; 6.5,1.35 0; 7.5,1.35 0
---
cỡ | 600 125
x | 0 8 | t
y | 0 1.6
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T 8=8T
vạch y | 1=V
lưới |
tên | NRZ đơn cực
đường | 0,0 0,0 1,0 1,1 2,1 2,1 3,1 3,0 4,0 4,1 5,1 5,1 6,1 6,0 7,0 7,0 8,0 8,0
chữ | 0.5,1.35 0; 1.5,1.35 1; 2.5,1.35 1; 3.5,1.35 0; 4.5,1.35 1; 5.5,1.35 1; 6.5,1.35 0; 7.5,1.35 0
---
cỡ | 600 150
x | 0 8 | t
y | -1.2 1.6
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T 8=8T
vạch y | -1=-V 1=V
lưới |
tên | RZ lưỡng cực
đường | 0,0 0,-1 0.5,-1 0.5,0 1,0 1,1 1.5,1 1.5,0 2,0 2,1 2.5,1 2.5,0 3,0 3,-1 3.5,-1 3.5,0 4,0 4,1 4.5,1 4.5,0 5,0 5,1 5.5,1 5.5,0 6,0 6,-1 6.5,-1 6.5,0 7,0 7,-1 7.5,-1 7.5,0 8,0 8,0
chữ | 0.5,1.35 0; 1.5,1.35 1; 2.5,1.35 1; 3.5,1.35 0; 4.5,1.35 1; 5.5,1.35 1; 6.5,1.35 0; 7.5,1.35 0
---
cỡ | 600 125
x | 0 8 | t
y | 0 1.6
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T 8=8T
vạch y | 1=V
lưới |
tên | RZ đơn cực
đường | 0,0 0,0 0.5,0 0.5,0 1,0 1,1 1.5,1 1.5,0 2,0 2,1 2.5,1 2.5,0 3,0 3,0 3.5,0 3.5,0 4,0 4,1 4.5,1 4.5,0 5,0 5,1 5.5,1 5.5,0 6,0 6,0 6.5,0 6.5,0 7,0 7,0 7.5,0 7.5,0 8,0 8,0
chữ | 0.5,1.35 0; 1.5,1.35 1; 2.5,1.35 1; 3.5,1.35 0; 4.5,1.35 1; 5.5,1.35 1; 6.5,1.35 0; 7.5,1.35 0
```

**2)** Năng lượng $=$ (biên độ)² × thời gian có xung. $E_b$ là trung bình của hai tín hiệu:

| Mã | Bit 1 | Bit 0 | $E_b$ |
|---|---|---|---|
| NRZ lưỡng cực | $V^2T_b$ | $V^2T_b$ | $V^2T_b$ |
| NRZ đơn cực | $V^2T_b$ | 0 | $\frac12V^2T_b$ |
| RZ lưỡng cực | $\frac12V^2T_b$ | $\frac12V^2T_b$ | $\frac12V^2T_b$ |
| RZ đơn cực | $\frac12V^2T_b$ | 0 | $\frac14V^2T_b$ |

> **Mẹo nhớ:** RZ phát nửa thời gian nên giảm một nửa; đơn cực chỉ phát cho bit 1 nên lại giảm một nửa.

## q-ce-bt01-17

**1)** $T_b=0{,}5$ µs. $T=T_b\log_2m$, số chu kỳ sóng mang bằng $fT$:

| Sơ đồ | $m$ | $T$ | Số chu kỳ trong $T$ |
|---|---|---|---|
| 2-PSK | 2 | 0,5 µs | $4\cdot0{,}5=2$ |
| 4-ASK | 4 | 1 µs | $4\cdot1=4$ |
| 4-PSK | 4 | 1 µs | 4 |
| 2-FSK | 2 | 0,5 µs | bit 0: $4\cdot0{,}5=2$; bit 1: $6\cdot0{,}5=3$ |

**2)** Dãy tín hiệu:
- **2-PSK** (từng bit 0 1 1 0 1 1 0 0): $s_1s_2s_2s_1s_2s_2s_1s_1$. Mỗi lần đổi bit thì sóng đảo pha 180°.
- **4-ASK** (nhóm 01 10 11 00): $s_2s_3s_4s_1$, biên độ $+V,-V,-3V,+3V$.
- **4-PSK** (cùng nhóm): $s_2s_3s_4s_1$, tức $\sin,-\cos,-\sin,\cos$.
- **2-FSK**: $f_1f_2f_2f_1f_2f_2f_1f_1$; biên độ không đổi, chỉ tần số đổi.

```dothi
cỡ | 640 150
x | 0 4 | t [µs]
y | -1.1 1.45
vạch x | 0.5=0,5 1=1 1.5=1,5 2=2 2.5=2,5 3=3 3.5=3,5 4=4
vạch y | -1=-V 1=V
lưới |
tên | 2-PSK: đổi bit thì đảo pha
hàm | 0 0.5 | cos(2*pi*4*x)
hàm | 0.5 1 | -cos(2*pi*4*x)
hàm | 1 1.5 | -cos(2*pi*4*x)
hàm | 1.5 2 | cos(2*pi*4*x)
hàm | 2 2.5 | -cos(2*pi*4*x)
hàm | 2.5 3 | -cos(2*pi*4*x)
hàm | 3 3.5 | cos(2*pi*4*x)
hàm | 3.5 4 | cos(2*pi*4*x)
chữ | 0.25,1.3 0; 0.75,1.3 1; 1.25,1.3 1; 1.75,1.3 0; 2.25,1.3 1; 2.75,1.3 1; 3.25,1.3 0; 3.75,1.3 0
---
cỡ | 640 180
x | 0 4 | t [µs]
y | -3.3 4.35
vạch x | 1=1 2=2 3=3 4=4
vạch y | -3=-3V -1=-V 1=V 3=3V
lưới |
tên | 4-ASK: đổi biên độ
hàm | 0 1 | sin(2*pi*4*x)
hàm | 1 2 | -sin(2*pi*4*x)
hàm | 2 3 | -3*sin(2*pi*4*x)
hàm | 3 4 | 3*sin(2*pi*4*x)
chữ | 0.5,3.9 01; 1.5,3.9 10; 2.5,3.9 11; 3.5,3.9 00
---
cỡ | 640 150
x | 0 4 | t [µs]
y | -1.1 1.45
vạch x | 1=1 2=2 3=3 4=4
vạch y | -1=-V 1=V
lưới |
tên | 4-PSK: biên độ giữ nguyên, đổi pha
hàm | 0 1 | sin(2*pi*4*x)
hàm | 1 2 | -cos(2*pi*4*x)
hàm | 2 3 | -sin(2*pi*4*x)
hàm | 3 4 | cos(2*pi*4*x)
chữ | 0.5,1.3 01; 1.5,1.3 10; 2.5,1.3 11; 3.5,1.3 00
---
cỡ | 640 150
x | 0 4 | t [µs]
y | -1.1 1.45
vạch x | 0.5=0,5 1=1 1.5=1,5 2=2 2.5=2,5 3=3 3.5=3,5 4=4
vạch y | -1=-V 1=V
lưới |
tên | 2-FSK: bit 0 có 2 chu kỳ, bit 1 có 3 chu kỳ
hàm | 0 0.5 | cos(2*pi*4*x)
hàm | 0.5 1 | cos(2*pi*6*x)
hàm | 1 1.5 | cos(2*pi*6*x)
hàm | 1.5 2 | cos(2*pi*4*x)
hàm | 2 2.5 | cos(2*pi*6*x)
hàm | 2.5 3 | cos(2*pi*6*x)
hàm | 3 3.5 | cos(2*pi*4*x)
hàm | 3.5 4 | cos(2*pi*4*x)
chữ | 0.25,1.3 0; 0.75,1.3 1; 1.25,1.3 1; 1.75,1.3 0; 2.25,1.3 1; 2.75,1.3 1; 3.25,1.3 0; 3.75,1.3 0
```

> **Khi vẽ:** kẻ sẵn các vạch chu kỳ ký hiệu $T$, đếm đúng số chu kỳ trong mỗi ô rồi mới vẽ sóng.

## q-ce-bt01-18

**1)** $k=\log_24=2$; $T=kT_b=2\cdot0{,}5=1$ µs; $R_s=\dfrac1T=1$ Msym/s.

**2)** Nhóm 01 10 11 00, nhãn tự nhiên: $s_2,s_3,s_4,s_1$, mức $-V,+V,+3V,-3V$.

**3)** Nhãn Gray $00\to s_1,\ 01\to s_2,\ 11\to s_3,\ 10\to s_4$. Cùng chuỗi bit cho mức $-V,+3V,+V,-3V$.

```dothi
cỡ | 520 190
x | 0 4 | t
y | -3.3 4.2
vạch x | 1=T 2=2T 3=3T 4=4T
vạch y | -3=-3V -1=-V 1=V 3=3V
lưới |
tên | Nhãn tự nhiên
đường | 0,0 0,-1 1,-1 1,1 2,1 2,3 3,3 3,-3 4,-3 4,0
chữ | 0.5,3.6 01; 1.5,3.6 10; 2.5,3.6 11; 3.5,3.6 00
---
cỡ | 520 190
x | 0 4 | t
y | -3.3 4.2
vạch x | 1=T 2=2T 3=3T 4=4T
vạch y | -3=-3V -1=-V 1=V 3=3V
lưới |
tên | Nhãn Gray
đường | 0,0 0,-1 1,-1 1,3 2,3 2,1 3,1 3,-3 4,-3 4,0
chữ | 0.5,3.6 01; 1.5,3.6 10; 2.5,3.6 11; 3.5,3.6 00
```

**4)** $s_2$ bị nhầm thành $s_3$:
- nhãn tự nhiên: $01\to10$, sai **2 bit**;
- nhãn Gray: $01\to11$, sai **1 bit**.

Gray tốt hơn, vì nhiễu thường chỉ đẩy sang điểm kề bên, mà điểm kề bên chỉ khác 1 bit.

**5)** $E_s=\dfrac{9+1+1+9}4V^2T=5V^2T$; $E_b=\dfrac{E_s}k=2{,}5V^2T$.

## q-ce-bt01-19

**1)** Đi một vòng $s_1(00)\to s_2(01)\to s_3(10)\to s_4(11)\to s_1$: khoảng cách Hamming lần lượt là **1, 2, 1, 2**. Có cặp kề khác nhau 2 bit nên **không phải Gray**.

**2)** Đổi nhãn của $s_3$ và $s_4$: $s_1=00,\ s_2=01,\ s_3=11,\ s_4=10$. Khoảng cách trên vòng là 1, 1, 1, 1: đúng là Gray.

**3)** Pha tương ứng: $00\to0,\ 01\to\frac\pi2,\ 11\to\pi,\ 10\to\frac{3\pi}2$. Chuỗi 10 01 11 00 cho pha $\dfrac{3\pi}2,\ \dfrac\pi2,\ \pi,\ 0$.

**4)** Đếm số cách:
- chọn nhãn cho $s_1$: 4 cách;
- hai điểm kề $s_1$ phải khác nhãn của nó đúng 1 bit: có đúng 2 nhãn như vậy, xếp vào hai vị trí được 2 cách;
- điểm đối diện nhận nhãn còn lại: 1 cách.

Tổng: $4\cdot2\cdot1=8$ cách.

## q-ce-bt01-20

**1)** $2^4=16$ véc-tơ: 0000, 0001, 0010, 0011, 0100, 0101, 0110, 0111, 1000, 1001, 1010, 1011, 1100, 1101, 1110, 1111.

**2)** Đếm vị trí khác nhau: $d(0000,1111)=4$; $d(1010,0101)=4$; $d(1100,1010)=2$.

**3)** Dùng công thức ở câu 4 với $k=4$: $d=1$ có $2^3\cdot4=32$ cặp; $d=2$ có $2^3\cdot6=48$ cặp.

**4)** Chứng minh: chọn một véc-tơ bất kỳ. Muốn có véc-tơ cách nó $d$ thì đảo đúng $d$ bit, có $\binom kd$ cách. Có $2^k$ véc-tơ, mỗi cặp bị đếm 2 lần, nên số cặp là $\dfrac{2^k\binom kd}2=2^{k-1}\binom kd$.

Kiểm tra với $H_3$: 12, 12, 4 cặp cho $d=1,2,3$; tổng $28=\binom82$, đúng bằng số cặp của 8 véc-tơ.

**5)** Coi mỗi bit là một tọa độ nhận giá trị 0 hoặc 1 thì mỗi véc-tơ là một đỉnh. **Cạnh** nối hai đỉnh khác nhau đúng 1 tọa độ, tức hai véc-tơ có $d_H=1$. Khoảng cách Hamming là số cạnh ít nhất phải đi giữa hai đỉnh.

## q-ce-bt01-21

**1)** $k=\log_28=3$; $T=\dfrac k{R_b}=\dfrac3{12\cdot10^6}=0{,}25$ µs; $R_s=\dfrac1T=4$ Msym/s.

**2)** $H_3=\{000,001,010,011,100,101,110,111\}$.

**3)** Dùng mã Gray phản xạ, đi quanh vòng tròn: 000, 001, 011, 010, 110, 111, 101, 100. Mỗi cặp kề khác 1 bit, kể cả cặp cuối 100 và đầu 000.

**4)** 16-PSK có $k=4$, cùng $R_s$ nên $R_b=4\cdot4=16$ Mbps. Cái giá: 16 điểm chen trên cùng vòng tròn nên gần nhau hơn, dễ quyết định sai. Muốn giữ BER phải tăng công suất phát.

## q-ce-bt01-22

**1)** $2f_{max}=40$ kHz $<44{,}1$ kHz nên **thỏa mãn Nyquist**. $L=2^{16}=65536$. $R_b=2\cdot44100\cdot16=1411{,}2$ kbps; thừa số 2 là do có 2 kênh âm thanh.

**2)** 8-PAM: $k=3$. $R_s=\dfrac{1411{,}2}3=470{,}4$ ksym/s; $T=\dfrac1{R_s}\approx2{,}126$ µs.

**3)** $SNR=10^2=100$; $C=0{,}5\log_2(101)=3{,}33$ Mbps $>1{,}41$ Mbps: **truyền được** theo Shannon.

**4)** $R_b=2\cdot48000\cdot24=2{,}304$ Mbps, vẫn nhỏ hơn 3,33 Mbps: **vẫn đủ**.

**5)** Nếu kênh không đủ, có thể can thiệp ở từng khối: nén ở *mã hóa nguồn* (AAC, MP3); dùng *mã kênh* hiệu quả hơn; tăng bậc *điều chế*, kèm tăng SNR; hoặc mở rộng băng thông kênh.

## q-ce-bt01-23

**1)** So từng vị trí của 1011001110 và 1001011100: khác nhau ở bit thứ **3, 6, 9**, nên $d_H=3$.

**2)** $BER\approx\dfrac3{10}=0{,}3$. Mẫu 10 bit không thể đánh giá mức $10^{-6}$: trung bình $10^6$ bit mới có 1 lỗi. Muốn ước lượng tin cậy cần khoảng 10–100 lỗi, tức $10^7$–$10^8$ bit.

**3)** Hai từ mã 000 và 111 khác nhau cả 3 vị trí nên $d_{min}=3$.
- Phát hiện tối đa $d_{min}-1=2$ lỗi.
- Sửa tối đa $\left\lfloor\dfrac{d_{min}-1}2\right\rfloor=1$ lỗi.

**4)** Quyết định theo đa số: 010 → **0**, 110 → **1**, 111 → **1**, 100 → **0**. Đánh đổi: tốc độ mã chỉ $\frac13$, tốn gấp 3 lần băng thông hoặc thời gian cho cùng lượng tin.

## q-ce-bt01-MP

**Mục tiêu:** thấy nhiễu Gauss trắng bằng số liệu, rồi thấy nhiễu gây lỗi bit. Mã dưới đây do ExamOS viết và đã chạy thử.

```python
import numpy as np
from math import erfc, sqrt, pi
rng = np.random.default_rng(1)
mu, var, N = 1, 0.5, 10**5

# 1-2) Sinh mẫu, ước lượng kỳ vọng và phương sai
x = mu + np.sqrt(var) * rng.standard_normal(N)
print("m =", x.mean(), " s2 =", x.var())

# 3) Histogram chuẩn hóa so với PDF lý thuyết, sai số của m theo N
h, edge = np.histogram(x, bins=60, density=True)
c = (edge[1:] + edge[:-1]) / 2
pdf = np.exp(-(c - mu)**2 / (2 * var)) / np.sqrt(2 * pi * var)
print("lệch lớn nhất so với PDF:", abs(h - pdf).max())
for n in [10**2, 10**3, 10**4, 10**5, 10**6]:
    print(n, abs((mu + np.sqrt(var) * rng.standard_normal(n)).mean() - mu))

# 4-5) Tự tương quan và PSD của phần nhiễu có kỳ vọng 0
n0 = x - x.mean()
R = [np.mean(n0[:N - k] * n0[k:]) for k in range(6)]
print("R(0..5) =", np.round(R, 3))
psd = np.abs(np.fft.fft(n0))**2 / N
print("PSD trung bình 4 dải:", np.round(psd[1:N // 2 + 1].reshape(4, -1).mean(axis=1), 3))

# 6) NRZ lưỡng cực, 8 mẫu/bit, quyết định theo dấu của mẫu giữa bit
bit = rng.integers(0, 2, 10**4)
s = np.repeat(2 * bit - 1, 8).astype(float)
for v in [0.1, 0.5, 1]:
    r = s + np.sqrt(v) * rng.standard_normal(s.size)
    ber = np.mean((r[4::8] > 0) != bit)
    print("sigma2 =", v, " BER =", ber, " lý thuyết", 0.5 * erfc(1 / sqrt(2 * v)))
```

**Giải thích kết quả:**
- **1–2)** $m\approx1$, $s^2\approx0{,}5$, gần đúng tham số đã đặt.
- **3)** Histogram bám sát đường PDF. Sai số $|m-\mu|$ giảm theo $\dfrac1{\sqrt N}$: tăng $N$ 100 lần thì sai số giảm cỡ 10 lần.
- **4)** $R(0)=\sigma^2$ là công suất nhiễu; $R(\tau\ne0)\approx0$ vì các mẫu độc lập.
- **5)** PSD phẳng ở mọi dải tần. Gọi là "trắng" vì chứa mọi tần số với cường độ như nhau, giống ánh sáng trắng.
- **6)** BER lý thuyết là $Q(V/\sigma)$: khoảng $7{,}8\cdot10^{-4}$; $0{,}079$; $0{,}159$ cho ba mức nhiễu. Kết quả mô phỏng dao động quanh các giá trị này.

```dothi
cỡ | 560 200
x | -2 4 | x
y | 0 0.65
vạch x | -1=-1 1=1 2=2 3=3
vạch y | 0.564=0,56
tên | PDF lý thuyết của câu 1. Histogram khi N lớn phải bám đường này
hàm | -2 4 | exp(-(x-1)^2)/sqrt(pi)
```

Phần vẽ: dùng `plt.plot(c, pdf)`, `plt.stairs(h, edge)`, `plt.loglog` cho sai số và `plt.plot(s[:80])` cho dạng sóng.

## q-ce-bt01-VN

Mã dưới đây do ExamOS viết và đã chạy thử. Khi nộp cần thêm hình vẽ và nhận xét của bạn.

```python
import numpy as np
rng = np.random.default_rng(1)
N = 10**5
# Phần A: bốn phân phối, giống mã MATLAB của đề
u = lambda: rng.random(N)
X = {
    "gauss":   rng.standard_normal(N),
    "uniform": u() * np.sqrt(12) - np.sqrt(12) / 2,
    "laplace": np.sign(u() - 0.5) * np.log(u()) / np.sqrt(2),
    "rayleigh": rng.rayleigh(1 / np.sqrt(2), N),
}
for name, x in X.items():
    y = x - x.mean()
    R1 = np.mean(y[:-1] * y[1:])
    print(f"{name:9s} mean={x.mean():.3f} var={x.var():.3f} R(1)={R1:.3f}")

# Phần B4: C(B) và tiệm cận
SN0 = 2e7
B = np.logspace(-1, np.log10(500), 6) * 1e6
C = B * np.log2(1 + SN0 / B)
print(np.round(C / 1e6, 2), "tiệm cận", round(SN0 * np.log2(np.e) / 1e6, 2))

# Phần B5: mã đường truyền, 8 mẫu/bit
def linecode(u, type, Rb, V, sps=8):
    u = np.asarray(u)
    level = V * (2 * u - 1) if type.startswith("Bi") else V * u
    shape = np.ones(sps)
    if type.endswith("-RZ"):
        shape[sps // 2:] = 0
    t = np.arange(u.size * sps) / (sps * Rb)
    return t, np.kron(level, shape)

for ty in ["Bi-NRZ", "Uni-NRZ", "Bi-RZ", "Uni-RZ"]:
    t, s = linecode([0, 1, 1, 0, 1, 1, 0, 0], ty, 2e6, 1)
    print(ty, s[::4].astype(int))
```

**Phần A.**
1. Gauss, đều và Laplace đối xứng quanh 0; Laplace nhọn ở giữa và đuôi dày; đều thì phẳng và cắt đột ngột ở $\pm\sqrt3$. Rayleigh chỉ có giá trị dương, lệch phải.
2. **Rayleigh không có phương sai bằng 1.** Với tham số $b=\frac1{\sqrt2}$: phương sai $=\left(2-\dfrac\pi2\right)b^2\approx0{,}215$, kỳ vọng $=b\sqrt{\dfrac\pi2}\approx0{,}886$. Cái bằng 1 là **moment bậc hai** $2b^2=1$. Muốn phương sai 1 phải chọn $b=\dfrac1{\sqrt{2-\pi/2}}\approx1{,}526$.
3. Cả bốn đều có $R(\tau\ne0)\approx0$ sau khi trừ kỳ vọng, nên PSD đều phẳng. Trắng hay không do **tính độc lập giữa các mẫu**, không do hình dạng phân phối. Riêng Rayleigh nếu không trừ kỳ vọng sẽ có thêm vạch tại $f=0$.

```dothi
cỡ | 620 270
x | -4 4 | x
y | 0 0.95
vạch x | -1.732=−√3 1.732=√3 3=3
hàm | -4 4 | exp(-x^2/2)/sqrt(2*pi)
hàm đứt | -4 4 | 0.7071*exp(-1.4142*abs(x))
đường | -4,0 -1.732,0 -1.732,0.2887 1.732,0.2887 1.732,0 4,0
hàm đỏ | 0 4 | 2*x*exp(-x^2)
chữ | -1.25,0.66 Laplace, nét đứt; 0.95,0.86 Rayleigh, đỏ; -1.72,0.31 đều; -2.6,0.12 Gauss
```

**Phần B.**
4. $C(B)$ tăng nhanh lúc đầu rồi tiến tới tiệm cận $R_\infty\approx28{,}85$ Mbps.
5. Hàm `linecode` trả về dạng sóng khớp với bảng mức ở Bài 16.

```dothi
cỡ | 600 230
x | 0 500 | B [MHz]
y | 0 33 | C [Mbps]
vạch x | 100=100 200=200 300=300 400=400 500=500
vạch y | 10=10 20=20
hàm | 0.1 500 | x*ln(1+20/x)/ln(2)
đứt | 0,28.85 500,28.85
chữ | 300,30.5 tiệm cận 28,85
```

