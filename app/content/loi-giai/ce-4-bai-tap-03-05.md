## q-ce-bt03-1

**ML trong kênh AWGN = chọn tín hiệu gần điểm thu nhất.** So sánh $d^2$ là đủ, không cần lấy căn.

| Tín hiệu | $d^2(\rho,s_i)$ với $\rho=(0{,}6;\,0{,}5;\,0{,}8)$ | Kết quả |
|---|---|---|
| $s_1=(0,0,0)$ | $0{,}36+0{,}25+0{,}64$ | 1,25 |
| $s_2=(1,0,1)$ | $0{,}16+0{,}25+0{,}04$ | **0,45** |
| $s_3=(1,1,0)$ | $0{,}16+0{,}25+0{,}64$ | 1,05 |
| $s_4=(0,1,1)$ | $0{,}36+0{,}25+0{,}04$ | 0,65 |

Nhỏ nhất là $s_2$, vậy quyết định **$s_2$** đã được gửi.

## q-ce-bt03-2

**1)** Biên giữa $s_i$ và $s_j$ là tập điểm cách đều: $\|\rho-s_i\|^2=\|\rho-s_j\|^2$. Khai triển, các số hạng $x^2+y^2$ triệt tiêu:

- $s_1|s_2$: $(x+1)^2=(x-1)^2\Rightarrow x=0$
- $s_1|s_3$: $2x+1=-4y+4\Rightarrow x+2y=1{,}5$
- $s_2|s_3$: $-2x+1=-4y+4\Rightarrow-x+2y=1{,}5$

Ba đường gặp nhau tại $(0;\,0{,}75)$. Các vùng:
- $V(s_1)$: $x\le0$ và $x+2y\le1{,}5$
- $V(s_2)$: $x\ge0$ và $-x+2y\le1{,}5$
- $V(s_3)$: $x+2y\ge1{,}5$ và $-x+2y\ge1{,}5$

**2)** $\rho=(0{,}1;\,0{,}7)$: $x\ge0$ và $-0{,}1+1{,}4=1{,}3\le1{,}5$, nên $\rho\in V(s_2)$. Kiểm tra bằng khoảng cách: $d^2=1{,}7;\ 1{,}3;\ 1{,}7$. Quyết định **$s_2$**.

## q-ce-bt03-3

**1)** Chỉ có sin và cos nên cơ sở hai chiều: $b_1=\sqrt{\frac2T}P_T\cos2\pi f_0t$, $b_2=\sqrt{\frac2T}P_T\sin2\pi f_0t$. Đặt $a=V\sqrt{T/2}$:

$$s_1=(0,a),\quad s_2=(-a,0),\quad s_3=(a,0)$$

**2)** Vùng Voronoi:
- $s_1|s_3$: đường trung trực của $(0,a)$ và $(a,0)$ là $\rho_2=\rho_1$;
- $s_1|s_2$: $\rho_2=-\rho_1$;
- $s_2|s_3$: $\rho_1=0$.

Ba biên gặp nhau tại gốc tọa độ:
- $V(s_1)$: $\rho_2\ge|\rho_1|$, góc 90° phía trên;
- $V(s_3)$: $\rho_1\ge0$ và $\rho_2\le\rho_1$, góc 135° bên phải;
- $V(s_2)$: $\rho_1\le0$ và $\rho_2\le-\rho_1$, góc 135° bên trái.

**Khi vẽ:** hai tia chéo ở nửa trên và **tia thẳng đứng xuống dưới**. Không kéo dài các đường chéo xuống nửa dưới.

```dothi
cỡ | 400 340
x | -2 2 | b₁
y | -2 2 | b₂
tên | Đường đỏ là biên, vùng tô là của s₁
vùng | 0,0 2,2 -2,2
đỏ | 0,0 2,2
đỏ | 0,0 -2,2
đỏ | 0,0 0,-2
điểm | 0,1 s₁; -1,0 s₂; 1,0 s₃
```

## q-ce-bt03-4

**1)** $\dfrac{E_b}{N_0}=10^{0{,}1}=1{,}259$. Trọng số của mỗi ký hiệu: $w_i=\exp\left(-1{,}259\cdot\dfrac{d_i^2}{E_b}\right)$.

| Ký hiệu | Vị trí | $d^2/E_b$ | $w_i$ | Xác suất $w_i/\sum w$ |
|---|---|---|---|---|
| $s_1$ | $-3$ | 20,25 | $8{,}5\cdot10^{-12}$ | $1{,}07\cdot10^{-11}$ |
| $s_2$ | $-1$ | 6,25 | $3{,}8\cdot10^{-4}$ | $4{,}85\cdot10^{-4}$ |
| $s_3$ | $+1$ | 0,25 | 0,730 | **0,925** |
| $s_4$ | $+3$ | 2,25 | 0,0589 | 0,0746 |

**2)** Quyết định ML: **$s_3$**, điểm gần $1{,}5$ nhất. Vì các ký hiệu đồng xác suất nên MAP cũng cho $s_3$.

## q-ce-bt03-5

$\dfrac{E_b}{N_0}=1{,}259$; $\rho=(0{,}5;\,-0{,}25)$ theo đơn vị $\sqrt{E_b}$.

| Ký hiệu | $d^2/E_b$ | $w=e^{-1{,}259d^2}$ | Xác suất |
|---|---|---|---|
| $s_1=(1,0)$ | $0{,}25+0{,}0625=0{,}3125$ | 0,675 | **0,567** |
| $s_2=(0,1)$ | $0{,}25+1{,}5625=1{,}8125$ | 0,102 | 0,086 |
| $s_3=(-1,0)$ | $2{,}25+0{,}0625=2{,}3125$ | 0,054 | 0,046 |
| $s_4=(0,-1)$ | $0{,}25+0{,}5625=0{,}8125$ | 0,360 | 0,302 |

ML chọn $s_1$, nhưng $s_4$ vẫn có xác suất 30%: SNR thấp nên quyết định chưa chắc chắn.

## q-ce-bt03-6

**1)** Bit 1 → $+1$, bit 0 → $-1$. Dạng sóng: $+1,+1,-1,-1,+1,-1$, mỗi mức dài $T$.

```dothi
cỡ | 600 160
x | 0 7 | t
y | -1.2 1.7
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T
vạch y | -1=-1 1=1
lưới |
tên | Dạng sóng truyền s(t)
đường | 0,0 0,1 1,1 1,1 2,1 2,-1 3,-1 3,-1 4,-1 4,1 5,1 5,-1 6,-1 6,0
chữ | 0.5,1.45 1; 1.5,1.45 1; 2.5,1.45 0; 3.5,1.45 0; 4.5,1.45 1; 5.5,1.45 0
```

**2)** $b_1(t)=\dfrac1{\sqrt T}P_T(t)$, nên $h(t)=b_1(T-t)=\dfrac1{\sqrt T}P_T(t)$.

**3)** Mỗi xung chữ nhật qua MF thành xung tam giác rộng $2T$, đỉnh $\pm\sqrt T$. Các tam giác kề nhau cộng lại thành đường gấp khúc xuất phát từ 0, nối các điểm mẫu bên dưới.

```dothi
cỡ | 600 170
x | 0 7 | t
y | -1.2 1.4
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T
vạch y | -1=-√T 1=√T
lưới |
tên | Đầu ra bộ lọc phối hợp, chấm là mẫu
đường | 0,0 1,1 2,1 3,-1 4,-1 5,1 6,-1 7,0
điểm đỏ | 1,1; 2,1; 3,-1; 4,-1; 5,1; 6,-1
```

**4)** Mẫu tại $t=(n+1)T$:

| $t$ | $T$ | $2T$ | $3T$ | $4T$ | $5T$ | $6T$ |
|---|---|---|---|---|---|---|
| Mẫu | $+\sqrt T$ | $+\sqrt T$ | $-\sqrt T$ | $-\sqrt T$ | $+\sqrt T$ | $-\sqrt T$ |
| Bit | 1 | 1 | 0 | 0 | 1 | 0 |

Đúng chuỗi 110010. Hai bit giống nhau liền kề tạo đoạn nằm ngang.

## q-ce-bt03-7

**1)** $b_1(t)=\dfrac1{\sqrt T}P_T(t)$. Sơ đồ bộ thu:

$$r(t)\to\boxed{\times\,b_1(t-nT)}\to\boxed{\int_{nT}^{t}}\to\text{lấy mẫu }t=(n+1)T\to\text{so với }0$$

Sau mỗi ký hiệu bộ tích phân được **đặt lại về 0**.

**2)** Trong mỗi chu kỳ, tích phân của hằng số là đường thẳng đi từ 0 tới $\pm\sqrt T$, rồi rơi về 0. Đồ thị dạng răng cưa, dấu lần lượt $+,-,+,+,-,+,+,-$ cho 10110110.

```dothi
cỡ | 600 160
x | 0 9 | t
y | -1.2 1.7
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T 8=8T 9=9T
vạch y | -1=-1 1=1
lưới |
tên | Dạng sóng truyền s(t)
đường | 0,0 0,1 1,1 1,-1 2,-1 2,1 3,1 3,1 4,1 4,-1 5,-1 5,1 6,1 6,1 7,1 7,-1 8,-1 8,0
chữ | 0.5,1.45 1; 1.5,1.45 0; 2.5,1.45 1; 3.5,1.45 1; 4.5,1.45 0; 5.5,1.45 1; 6.5,1.45 1; 7.5,1.45 0
---
cỡ | 600 170
x | 0 9 | t
y | -1.2 1.4
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T 8=8T 9=9T
vạch y | -1=-√T 1=√T
lưới |
tên | Đầu ra bộ tích phân z(t), chấm là mẫu
đường | 0,0 1,1 1,0 2,-1 2,0 3,1 3,0 4,1 4,0 5,-1 5,0 6,1 6,0 7,1 7,0 8,-1 8,0
điểm đỏ | 1,1; 2,-1; 3,1; 4,1; 5,-1; 6,1; 7,1; 8,-1
```

**3)** Tại $t=(n+1)T$: $\pm\sqrt T$, dấu theo bit. Giá trị này **bằng đúng** mẫu của bộ lọc phối hợp.

| | Bộ thu tương quan | Bộ lọc phối hợp |
|---|---|---|
| Giữa các thời điểm mẫu | Răng cưa, về 0 mỗi chu kỳ | Đường gấp khúc liên tục |
| Tại $(n+1)T$ | $\pm\sqrt T$ | $\pm\sqrt T$ |

## q-ce-bt03-8

**1)** Năng lượng của xung: $A^2T$, nên $b_1(t)=\dfrac1{\sqrt T}$ trên $\left[0,\frac T2\right)$ và $-\dfrac1{\sqrt T}$ trên $\left[\frac T2,T\right)$.

$h(t)=b_1(T-t)$: lật ngược nên **âm ở nửa đầu, dương ở nửa sau**. Khác với NRZ, ở đây $h(t)\ne b_1(t)$.

**2)** Tích chập của tín hiệu $k=+1$ với $h(t)$ là đường gấp khúc qua các điểm:

$$(0;0),\ \left(\tfrac T2;-\tfrac{A\sqrt T}2\right),\ (T;\,A\sqrt T),\ \left(\tfrac{3T}2;-\tfrac{A\sqrt T}2\right),\ (2T;0)$$

Đỉnh chính nằm đúng tại $T$, hai bên có hai "thung lũng" âm.

```dothi
cỡ | 480 200
x | 0 2.3 | t
y | -0.7 1.2
vạch x | 0.5=T/2 1=T 1.5=3T/2 2=2T
vạch y | -0.5=-A√T/2 1=A√T
đường | 0,0 0.5,-0.5 1,1 1.5,-0.5 2,0
điểm đỏ | 1,1
```

**3)** Tại $(n+1)T$, xung của ký hiệu khác bằng 0 nên mẫu là $kA\sqrt T$. Với 10101001: $+,-,+,-,+,-,-,+$ (nhân $A\sqrt T$). Khớp chuỗi bit.

## q-ce-bt03-9

**1)** $b_1(t)=\sqrt{\frac2T}P_T(t)\cos2\pi f_0t$. Vì $f_0T$ nguyên nên $\cos(2\pi f_0(T-t))=\cos2\pi f_0t$:

$$h(t)=b_1(T-t)=\sqrt{\tfrac2T}P_T(t)\cos2\pi f_0t$$

**2)** Đầu ra MF là sóng cosin tần số $f_0$ có **đường bao tam giác**, cực đại tại $(n+1)T$.

Ánh xạ từng cặp bit của 11 00 11 01:

| Cặp bit | 11 | 00 | 11 | 01 |
|---|---|---|---|---|
| $a_i$ | $+1$ | $-3$ | $+1$ | $-1$ |
| Mẫu | $+V\sqrt{\frac T2}$ | $-3V\sqrt{\frac T2}$ | $+V\sqrt{\frac T2}$ | $-V\sqrt{\frac T2}$ |

Mẫu đúng bằng tọa độ véc-tơ của ký hiệu đã phát.

```dothi
cỡ | 640 260
x | 0 5.2 | t
y | -3.4 3.4
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T
vạch y | -3=-3 -1=-1 1=1 3=3
tên | Đơn vị V√(T/2), vẽ với f₀T = 4. Nét đứt là đường bao, chấm là mẫu
hàm | 0 1 | (0+1*x)*cos(2*pi*4*x)
hàm | 1 2 | (5-4*x)*cos(2*pi*4*x)
hàm | 2 3 | (0-11+4*x)*cos(2*pi*4*x)
hàm | 3 4 | (7-2*x)*cos(2*pi*4*x)
hàm | 4 5 | (0-5+1*x)*cos(2*pi*4*x)
đứt | 0,0 1,1 2,-3 3,1 4,-1 5,0
đứt | 0,0 1,-1 2,3 3,-1 4,1 5,0
điểm đỏ | 1,1; 2,-3; 3,1; 4,-1
```

## q-ce-bt03-10

**1)** Tương quan là tích vô hướng $\langle\rho,s_i\rangle$; thước đo ML trừ đi nửa năng lượng:

| | $E_{s_i}$ | $\langle\rho,s_i\rangle$ | $\langle\rho,s_i\rangle-\frac12E_{s_i}$ |
|---|---|---|---|
| $s_1=(2,0)$ | 4 | $0{,}9\cdot2=1{,}8$ | $-0{,}2$ |
| $s_2=(0,1)$ | 1 | $0{,}8$ | $\mathbf{0{,}3}$ |
| $s_3=(-1,-1)$ | 2 | $-0{,}9-0{,}8=-1{,}7$ | $-2{,}7$ |

**2)** Quyết định **$s_2$**. Nếu chỉ lấy tương quan lớn nhất thì chọn $s_1$ và **sai**: $s_1$ có năng lượng lớn nên tương quan bị phóng đại.

**Vì sao trừ $\frac12E$?** $\|\rho-s_i\|^2=\|\rho\|^2-2\langle\rho,s_i\rangle+E_{s_i}$, nên khoảng cách nhỏ nhất tương đương với $\langle\rho,s_i\rangle-\frac12E_{s_i}$ lớn nhất. Kiểm tra: $d^2(\rho,s_1)=1{,}85$; $d^2(\rho,s_2)=0{,}85$.

Chỉ bỏ qua được $\frac12E$ khi mọi tín hiệu cùng năng lượng, ví dụ PSK.

## q-ce-bt03-11

**1)** Hai điểm $V\sqrt T$ và 0 nên $d=V\sqrt T$. $E_b=\dfrac{V^2T+0}2=\dfrac{d^2}2$, suy ra $d=\sqrt{2E_b}$.

$$P_s=P_b=\frac12\mathrm{erfc}\left(\frac d{2\sqrt{N_0}}\right)=\frac12\mathrm{erfc}\sqrt{\frac{E_b}{2N_0}}$$

Hai mức nên mỗi ký hiệu mang 1 bit: SER bằng BER.

**2)** Cần $\frac12\mathrm{erfc}(x)=10^{-4}$, tức $\mathrm{erfc}(x)=2\cdot10^{-4}$, $x\approx2{,}63$.

$\dfrac{E_b}{2N_0}=2{,}63^2=6{,}92\Rightarrow\dfrac{E_b}{N_0}=13{,}83$, tức **≈ 11,4 dB**.

## q-ce-bt03-12

**1)** $s_{1,2}=\pm V\sqrt{\dfrac T2}$, $E_b=\dfrac{V^2T}2$ nên $d=2\sqrt{E_b}$. Thay vào:

$$P_s=P_b=\frac12\mathrm{erfc}\left(\frac{2\sqrt{E_b}}{2\sqrt{N_0}}\right)=\frac12\mathrm{erfc}\sqrt{\frac{E_b}{N_0}}$$

**2)**
- 4 dB: $10^{0{,}4}=2{,}512$, căn $1{,}585$; $P_b\approx1{,}25\cdot10^{-2}$.
- 8 dB: $10^{0{,}8}=6{,}310$, căn $2{,}512$; $P_b\approx1{,}91\cdot10^{-4}$.
- $P_b=10^{-5}$: $\mathrm{erfc}(x)=2\cdot10^{-5}$, $x\approx3{,}016$; $\dfrac{E_b}{N_0}=9{,}10$, tức **≈ 9,59 dB**.

> **Nên thuộc:** 2-PSK cần khoảng 9,6 dB để đạt BER $10^{-5}$.

## q-ce-bt03-13

**1)** Hai tín hiệu trực giao, mỗi tín hiệu có năng lượng $E_b=\dfrac{V^2T}2$: $d=\sqrt{E_b+E_b}=\sqrt{2E_b}$.

$$P_s=P_b=\frac12\mathrm{erfc}\left(\frac{\sqrt{2E_b}}{2\sqrt{N_0}}\right)=\frac12\mathrm{erfc}\sqrt{\frac{E_b}{2N_0}}$$

**2)** So với 2-PSK, trong căn có thêm hệ số $\frac12$. Muốn cùng BER phải tăng gấp đôi $\dfrac{E_b}{N_0}$, tức thêm $10\lg2\approx3$ dB.

Ở 8 dB: $\sqrt{6{,}31/2}=1{,}776$, $P_b\approx6{,}0\cdot10^{-3}$, lớn hơn 2-PSK ($1{,}91\cdot10^{-4}$) khoảng 31 lần.

## q-ce-bt03-14

**1)** Cơ sở $\frac1{\sqrt T}P_T$, các điểm $\pm A\sqrt T,\ \pm3A\sqrt T$:
- $d_{min}=2A\sqrt T$
- $E_s=\dfrac{9+1+1+9}4A^2T=5A^2T$; $E_b=\dfrac{E_s}2=2{,}5A^2T$

Gọi $p=\dfrac12\mathrm{erfc}\dfrac{A\sqrt T}{\sqrt{N_0}}$ là xác suất nhiễu vượt **một** biên. Hai điểm rìa có 1 biên, hai điểm giữa có 2 biên:

$$P_s=\frac{p+2p+2p+p}4=\frac32p=\frac34\mathrm{erfc}\left(\frac{A\sqrt T}{\sqrt{N_0}}\right)$$

Vì $A^2T=\dfrac{E_b}{2{,}5}=\dfrac{2E_b}5$: $P_s=\dfrac34\mathrm{erfc}\sqrt{\dfrac{2E_b}{5N_0}}$.

**2)** Với Gray, một lỗi ký hiệu thường chỉ sai 1 trong 2 bit: $P_b\approx\dfrac{P_s}2=\dfrac38\mathrm{erfc}\sqrt{\dfrac{2E_b}{5N_0}}$.

Ở 10 dB: $\sqrt{0{,}4\cdot10}=2$, $\mathrm{erfc}(2)=4{,}68\cdot10^{-3}$. Do đó $P_s\approx3{,}51\cdot10^{-3}$, $P_b\approx1{,}75\cdot10^{-3}$.

## q-ce-bt03-15

**1)** Các biên là đường thẳng $x=-2A,0,2A$ và $y=-2A,0,2A$, tạo thành lưới: 4 điểm trong có vùng ô vuông, 8 điểm cạnh có dải nửa vô hạn, 4 điểm góc có góc vuông vô hạn. Mọi biên song song với trục nên quyết định **tách được theo từng trục**: mỗi trục là một bài toán 4-PAM.

```dothi
cỡ | 420 380
x | -4.4 4.4 | 
y | -4.4 4.4
vạch x | -3=-3A -1=-A 1=A 3=3A
vạch y | -3=-3A -1=-A 1=A 3=3A
đỏ | -2,-4.4 -2,4.4
đỏ | 0,-4.4 0,4.4
đỏ | 2,-4.4 2,4.4
đỏ | -4.4,-2 4.4,-2
đỏ | -4.4,0 4.4,0
đỏ | -4.4,2 4.4,2
điểm | -3,-3; -3,-1; -3,1; -3,3; -1,-3; -1,-1; -1,1; -1,3; 1,-3; 1,-1; 1,1; 1,3; 3,-3; 3,-1; 3,1; 3,3
```

**2)** $E_b=\dfrac{E_s}4=2{,}5A^2$ nên $\dfrac{A^2}{N_0}=\dfrac{2E_b}{5N_0}$.
- SER trên một trục: $p=\dfrac34\mathrm{erfc}\sqrt{\dfrac{2E_b}{5N_0}}$.
- Đúng khi cả hai trục đúng: $P_s=1-(1-p)^2\approx2p=\dfrac32\mathrm{erfc}\sqrt{\dfrac{2E_b}{5N_0}}$.
- Gray, 4 bit mỗi ký hiệu: $P_b\approx\dfrac{P_s}4=\dfrac38\mathrm{erfc}\sqrt{\dfrac{2E_b}{5N_0}}$.

**So với 4-PAM:** SER gấp đôi nhưng **BER bằng nhau**. 16-QAM gửi được 4 bit mỗi ký hiệu bằng cách dùng thêm trục vuông góc, không phải trả giá về năng lượng.

## q-ce-bt03-MP

Mã do ExamOS viết và đã chạy thử.

```python
import numpy as np
from math import erfc, sqrt
rng = np.random.default_rng(1)
T, f0, sps, Es = 1.0, 4, 32, 2.0           # QPSK: Es = 2Eb, chọn Eb = 1
dt = T / sps; t = np.arange(sps) * dt
bI = np.sqrt(2 / T) * np.cos(2 * np.pi * f0 * t)
bQ = -np.sqrt(2 / T) * np.sin(2 * np.pi * f0 * t)

def run(nsym, dB=None):
    bit = rng.integers(0, 2, (nsym, 2))
    a = (1 - 2 * bit) * sqrt(Es / 2)       # Gray: mỗi bit quyết định dấu một trục
    r = a[:, :1] * bI + a[:, 1:] * bQ
    if dB is not None:
        N0 = 1 / 10**(dB / 10)
        r = r + np.sqrt(N0 / 2 / dt) * rng.standard_normal(r.shape)
    # mẫu của bộ lọc phối hợp tại (n+1)T: đảo thời gian rồi chập
    yI = np.array([np.convolve(x, bI[::-1])[sps - 1] * dt for x in r]) if nsym < 100 else r @ bI * dt
    yQ = r @ bQ * dt
    rho = np.stack([yI, yQ], 1)
    return a, rho, np.mean((rho < 0).astype(int) != bit)

a, rho, ber = run(50)
print("không nhiễu, sai khác lớn nhất:", abs(a - rho).max(), " BER", ber)
for dB in [0, 2, 4, 6, 8, 10]:
    n = 200000 if dB < 8 else 600000
    err = np.mean([run(n // 4, dB)[2] for _ in range(4)])
    print(dB, "dB  BER =", err, " lý thuyết", 0.5 * erfc(sqrt(10**(dB / 10))))
```

**Giải thích:**
1. Sau điều chế, sóng mang giữ biên độ không đổi, chỉ nhảy pha giữa các ký hiệu.
2. Không nhiễu: chùm thu là đúng 4 điểm $(\pm1,\pm1)$. Có AWGN 4 dB: mỗi điểm thành một đám mây tròn, vài điểm lấn sang góc phần tư khác và thành lỗi.
3. BER mô phỏng bám đường lý thuyết. Ở 10 dB xác suất chỉ $3{,}9\cdot10^{-6}$ nên $1{,}2$ triệu bit chỉ gặp vài lỗi, kết quả dao động mạnh. Muốn mượt phải tăng số bit.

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

## q-ce-bt03-VN

Mã do ExamOS viết và đã chạy thử; khi nộp cần thêm hình và nhận xét của bạn.

```python
import numpy as np
from math import erfc, sqrt
rng = np.random.default_rng(1)
f = lambda dB: 10**(dB / 10)
ber = {
    "2-PSK":           lambda g: 0.5 * erfc(sqrt(g)),
    "2-FSK, NRZ đơn cực": lambda g: 0.5 * erfc(sqrt(g / 2)),
    "4-PAM, 16-QAM":   lambda g: 0.375 * erfc(sqrt(0.4 * g)),
}
# 1) Bảng BER để vẽ (plt.semilogy)
for k, F in ber.items():
    print(k, ["%.1e" % F(f(d)) for d in range(0, 13, 2)])

# 2) Monte-Carlo 2-FSK ở mức véc-tơ, Eb = 1
n = 400000
for dB in [4, 6, 8]:
    N0 = 1 / f(dB); bit = rng.integers(0, 2, n)
    rho = np.stack([1 - bit, bit], 1) + np.sqrt(N0 / 2) * rng.standard_normal((n, 2))
    print(dB, "dB", np.mean((rho[:, 1] > rho[:, 0]) != bit), ber["2-FSK, NRZ đơn cực"](f(dB)))

# 3) Vùng quyết định: nhãn của điểm gần nhất trên lưới
def region(M, lim=3, n=9):
    g = np.linspace(-lim, lim, n); X, Y = np.meshgrid(g, g[::-1])
    P = np.stack([X, Y], -1)[..., None, :]
    return np.argmin(np.sum((P - np.array(M, float))**2, -1), -1) + 1
print(region([(-1, 0), (1, 0), (0, 2)]))     # chùm Bài 2
# vẽ đẹp: plt.contourf(X, Y, region(M, n=400))
```

**Nhận xét cho phần 1:** 2-PSK tốt nhất. 2-FSK và NRZ đơn cực trùng nhau, lệch phải đúng 3 dB. 4-PAM và 16-QAM lệch khoảng 4 dB so với 2-PSK. Ở BER thấp, các đường gần như song song.

```dothi
cỡ | 600 330
x | 0 16 | Eb/N₀ [dB]
y | -6 0 | BER
vạch x | 2=2 4=4 6=6 8=8 10=10 12=12 14=14 16=16
vạch y | -1=10⁻¹ -2=10⁻² -3=10⁻³ -4=10⁻⁴ -5=10⁻⁵ -6=10⁻⁶
lưới |
hàm | 0 10.52 | log(0.5*erfc(sqrt(1*10^(x/10))))
chữ | 10.34,-5.5 2-PSK
hàm đứt | 0 14.4 | log(0.375*erfc(sqrt(0.4*10^(x/10))))
chữ | 6.94,-1.7 4-PAM, 16-QAM
hàm đỏ | 0 13.54 | log(0.5*erfc(sqrt(0.5*10^(x/10))))
chữ | 12.3,-4.5 2-FSK
```

**Phần 3:** với chùm Bài 2, vùng số 3 ở phía trên có biên hình chữ V, đáy tại $(0;0{,}75)$; phía dưới chia đôi bởi $x=0$.

## q-ce-bt04-1

**Lưu ý ký hiệu:** đề đặt $d=\|s_j-s_i\|^2$, tức **bình phương** khoảng cách.

**1)** Biên là đường trung trực của đoạn nối hai điểm nên cách $s_i$ đúng một nửa đoạn: $\dfrac{\sqrt d}2$. Nhiễu trắng có cùng phương sai theo mọi phương, nên hình chiếu $n$ lên phương $s_j-s_i$ có phân phối $\mathcal N\left(0,\dfrac{N_0}2\right)$.

**2)** Phát $s_i$, bộ thu nhầm sang $s_j$ khi nhiễu theo phương nối hai điểm vượt quá biên:

$$\Pr(s_j\mid s_i)=\Pr\left(n>\frac{\sqrt d}2\right)$$

Dùng $\Pr(n>x)=\dfrac12\mathrm{erfc}\dfrac x{\sqrt{N_0}}$ với $x=\dfrac{\sqrt d}2$:

$$\Pr(s_j\mid s_i)=\frac12\mathrm{erfc}\left(\frac{\sqrt d}{2\sqrt{N_0}}\right)=\frac12\mathrm{erfc}\sqrt{\frac d{4N_0}}\qquad\blacksquare$$

Thành phần nhiễu **vuông góc** với phương nối chỉ làm điểm thu trượt dọc theo biên nên không gây nhầm giữa hai ký hiệu này.

## q-ce-bt04-2

**1) 4-PSK**
- $d_{min}=2\sqrt{E_s}\sin\dfrac\pi4$ với $E_s=2E_b$: $d_{min}=2\sqrt{2E_b}\cdot\dfrac{\sqrt2}2=2\sqrt{E_b}$.
- Mỗi điểm có 2 láng giềng gần nhất: $A_{min}=2$. Gray nên mỗi láng giềng khác 1 bit: $w_{min}=2$.
- $\dfrac{d_{min}^2}{4N_0}=\dfrac{E_b}{N_0}=10^{1{,}2}=15{,}85$, căn $3{,}981$.
- $P_s\approx\frac12\cdot2\cdot\mathrm{erfc}(3{,}981)\approx1{,}8\cdot10^{-8}$; $P_b\approx\frac12\cdot\frac22\cdot\mathrm{erfc}(3{,}981)\approx9{,}0\cdot10^{-9}$.

**2) 8-PSK**
- $E_s=3E_b$, $\dfrac{d_{min}^2}{4N_0}=3\sin^2\dfrac\pi8\cdot\dfrac{E_b}{N_0}=0{,}439\dfrac{E_b}{N_0}$.
- $P_s\approx\mathrm{erfc}\sqrt{0{,}439\,E_b/N_0}$. Ở 15 dB: $0{,}439\cdot31{,}62=13{,}89$, căn $3{,}727$, $P_s\approx1{,}35\cdot10^{-7}$.
- $P_b\approx\dfrac{P_s}3\approx4{,}5\cdot10^{-8}$.

**Nhận xét:** 8-PSK phải dùng thêm 3 dB mà BER vẫn lớn hơn, vì $0{,}439<1$, tức kém khoảng 3,6 dB.

## q-ce-bt04-3

**1)** Đồng xác suất nên $\mu_a=\dfrac{A\sqrt T-A\sqrt T}2=0$; $\sigma_a^2=E\{a^2\}=A^2T$.

**2)** $p(t)=\dfrac1{\sqrt T}P_T(t)$ nên $|P(f)|^2=\dfrac1T\cdot T^2\mathrm{sinc}^2(fT)=T\,\mathrm{sinc}^2(fT)$. Do đó:

$$G_s(f)=\frac{\sigma_a^2|P(f)|^2}T=A^2T\,\mathrm{sinc}^2(fT)$$

**Đồ thị:** đỉnh $A^2T$ tại $f=0$; bằng 0 tại $f=\pm\frac1T,\pm\frac2T,\ldots$

```dothi
cỡ | 600 210
x | -3.5 3.5 | f
y | 0 1.15
vạch x | -3=-3/T -2=-2/T -1=-1/T 1=1/T 2=2/T 3=3/T
vạch y | 1=A²T
hàm | -3.5 3.5 | sinc(x)^2
```

**Búp chính:** $|f|\le\dfrac1T$, độ rộng null-to-null $\dfrac2T$ tính cả hai phía. Băng thông một phía (chỉ tần số dương) là $\dfrac1T$.

## q-ce-bt04-4

**1)** Nhân với cosin dời phổ sang $\pm f_0$, mỗi bên hệ số $\frac12$:

$$P(f)=\sqrt{\tfrac2T}\cdot\tfrac12\left[F(f-f_0)+F(f+f_0)\right],\quad |F(f)|=T\,|\mathrm{sinc}(fT)|$$

Vì $f_0\gg\frac1T$ hai phần gần như không chồng nhau, bỏ qua tích chéo:

$$|P(f)|^2\approx\frac T2\left[\mathrm{sinc}^2((f-f_0)T)+\mathrm{sinc}^2((f+f_0)T)\right]$$

**2)** $\sigma_a^2=A^2T$, $\mu_a=0$ nên:

$$G_s(f)=\frac{A^2T}2\left[\mathrm{sinc}^2((f-f_0)T)+\mathrm{sinc}^2((f+f_0)T)\right]$$

- **Búp chính:** tâm $\pm f_0$, từ $f_0-\frac1T$ đến $f_0+\frac1T$.
- **Búp phụ:** rộng $\frac1T$ mỗi búp, thấp dần về hai phía.
- **Băng thông:** $\dfrac2T$, gấp đôi băng cơ sở với cùng xung, vì cả nửa phổ âm cũng được dời lên quanh $f_0$.

Đồ thị $|P(f)|^2$, đỉnh $\dfrac T2$ tại $\pm f_0$. $G_s(f)$ có cùng dạng, chỉ khác chiều cao là $\dfrac{A^2T}2$:

```dothi
cỡ | 640 220
x | -8 8 | f
y | 0 1.15
vạch x | -6=−f₀−1/T -4=−f₀+1/T 4=f₀−1/T 6=f₀+1/T
vạch y | 1=T/2
hàm | -8 8 | sinc(x-5)^2+sinc(x+5)^2
```

## q-ce-bt04-5

**1)** $q(t)=p(T-t)=\dfrac1{\sqrt T}$ trên $[0,T)$, giống hệt $p(t)$ vì xung chữ nhật đối xứng.

**2)** Tích chập là diện tích phần chồng nhau, nhân $\dfrac1T$:

$$x(t)=\begin{cases}\dfrac tT,&0\le t\le T\\[4pt]2-\dfrac tT,&T<t\le2T\\[4pt]0,&\text{khác}\end{cases}$$

**3)** $x(t)$ là tam giác đỉnh 1 tại $T$, chân tại 0 và $2T$. Lấy mẫu quanh đỉnh với bước $T$: $x(T)=1$; $x(0)=x(2T)=0$; các mẫu khác cũng bằng 0. Thỏa mãn tiêu chuẩn Nyquist nên **không có ISI**.

```dothi
cỡ | 460 170
x | 0 2.4 | t
y | 0 1.25
vạch x | 1=T 2=2T
vạch y | 1=1
tên | x(t), chấm là thời điểm lấy mẫu
đường | 0,0 1,1 2,0
điểm đỏ | 0,0; 1,1; 2,0
```

## q-ce-bt04-6

**1)** Xung dài $2T$: $p(t)=\dfrac1{\sqrt{2T}}$ trên $[0,2T)$; $q(t)=p(2T-t)=p(t)$. $x(t)=p*q$ là tam giác rộng $4T$, đỉnh 1 tại $2T$.

**2)** Ký hiệu được phát cách nhau $T$, nên phải xét các mẫu cách đỉnh bội của $T$:

| $t$ | 0 | $T$ | $2T$ | $3T$ | $4T$ |
|---|---|---|---|---|---|
| $x(t)$ | 0 | **0,5** | 1 | **0,5** | 0 |

$x(T)=x(3T)=0{,}5\ne0$ nên **không thỏa mãn Nyquist**. Mẫu thu được:

```dothi
cỡ | 500 130
x | 0 4.4 | t
y | 0 1.3
vạch x | 1=T 2=2T
vạch y | 1=1/√(2T)
tên | p(t) = q(t)
đường | 0,0 0,1 2,1 2,0
---
cỡ | 500 180
x | 0 4.4 | t
y | 0 1.3
vạch x | 1=T 2=2T 3=3T 4=4T
vạch y | 0.5=0,5 1=1
tên | x(t), chấm cách nhau T
đường | 0,0 2,1 4,0
điểm đỏ | 0,0; 1,0.5 ISI; 2,1; 3,0.5 ISI; 4,0
```

$$y=a[n]+0{,}5\,a[n-1]+0{,}5\,a[n+1]$$

Mỗi ký hiệu kề bên gây ISI bằng **0,5 lần** biên độ của nó. Khi hai láng giềng cùng ngược dấu với $a[n]$, mẫu bị triệt về 0, không quyết định được dù không có nhiễu.

**Nguyên nhân:** xung dài $2T$ nhưng chu kỳ phát chỉ $T$.

## q-ce-bt04-7

**1)** Tại $t=iT$ với $i\ne0$: $x(iT)=\dfrac{\sin(i\pi)}{i\pi}=0$. Tại $i=0$ dùng $\lim_{u\to0}\frac{\sin u}u=1$ nên $x(0)=1$. **Thỏa mãn Nyquist**, không có ISI.

**2)** $x(t)=\mathrm{sinc}(t/T)$ nên $X(f)=T\,\mathrm{rect}(fT)$: bằng $T$ khi $|f|\le\dfrac1{2T}$, bằng 0 ở ngoài. Băng thông $B=\dfrac1{2T}$, nhỏ nhất có thể khi không có ISI.

**3)** $p=q$ nên $X(f)=P(f)^2$:

$$P(f)=\sqrt{X(f)}=\sqrt T\,\mathrm{rect}(fT)\ \Rightarrow\ p(t)=\frac1{\sqrt T}\mathrm{sinc}\left(\frac tT\right)$$

**Hạn chế:** đây là bộ lọc thông thấp lý tưởng, không thực hiện được vì xung dài vô hạn. Đuôi giảm chậm cỡ $1/t$ nên chỉ lệch lấy mẫu một chút là ISI lớn. Vì vậy thực tế dùng raised cosine.

## q-ce-bt04-8

**1)** $B=\dfrac R2(1+\alpha)=\dfrac12\cdot1{,}5=0{,}75$ MHz.

| $\alpha$ | 0 | 0,5 | 1 |
|---|---|---|---|
| $B$ | 0,5 MHz | 0,75 MHz | 1 MHz |

$\alpha$ càng lớn thì tốn băng thông hơn, nhưng đuôi xung tắt nhanh hơn, dễ lấy mẫu hơn.

**2)** $p=q$ nên $P(f)=\sqrt{X(f)}$:

$$P(f)=\begin{cases}\sqrt T,&|f|\le\frac{1-\alpha}{2T}\\[4pt]\sqrt T\cos\left[\frac{\pi T}{2\alpha}\left(|f|-\frac{1-\alpha}{2T}\right)\right],&\frac{1-\alpha}{2T}<|f|\le\frac{1+\alpha}{2T}\\[4pt]0,&\text{khác}\end{cases}$$

Lấy căn không làm đổi khoảng tần số khác 0 nên băng thông vẫn là 0,75 MHz.

**3)** $\dfrac{1+\alpha}2\le0{,}8\Rightarrow\alpha\le0{,}6$. Lớn nhất là **$\alpha=0{,}6$**.

## q-ce-bt04-9

Với $\alpha=0{,}5$, $T=1$: phần phẳng $|f|\le0{,}25$, phần chuyển tiếp $0{,}25<|f|\le0{,}75$, và $\dfrac{\pi T}\alpha=2\pi$.

**1)**
- $X(0{,}4)=\frac12[1+\cos(2\pi\cdot0{,}15)]=\frac12(1+0{,}588)=0{,}794$
- $X(-0{,}6)=\frac12[1+\cos(2\pi\cdot0{,}35)]=\frac12(1-0{,}588)=0{,}206$

Tại $f=0{,}4$, bản sao $n=0$ cho $X(0{,}4)$, bản sao $n=1$ cho $X(0{,}4-1)=X(-0{,}6)$, các bản sao khác bằng 0. Tổng $=0{,}794+0{,}206=1=T$: **thỏa mãn**.

**2)** Cắt ở 0,5 thì $X(-0{,}6)$ bị bỏ, tổng tại $f=0{,}4$ chỉ còn $0{,}794\ne1$. Trong khi tại $f=0$ tổng vẫn bằng 1. Tổng không còn là hằng số nên **có ISI**.

**Ý nghĩa:** hai sườn phổ kề nhau bù khít cho nhau. Kênh cắt mất đuôi phổ là phá vỡ sự bù này.

## q-ce-bt04-MP

Mã do ExamOS viết và đã chạy thử.

```python
import numpy as np
rng = np.random.default_rng(1)
sps, span = 16, 10                         # mẫu/ký hiệu, độ dài RRC (ký hiệu)

def rrc(alpha):
    t = np.arange(-span * sps // 2, span * sps // 2 + 1) / sps
    p = np.zeros_like(t)
    for i, x in enumerate(t):
        if abs(x) < 1e-9: p[i] = 1 - alpha + 4 * alpha / np.pi
        elif alpha and abs(abs(4 * alpha * x) - 1) < 1e-9:
            p[i] = alpha / np.sqrt(2) * ((1 + 2/np.pi) * np.sin(np.pi/4/alpha) + (1 - 2/np.pi) * np.cos(np.pi/4/alpha))
        else:
            p[i] = (np.sin(np.pi*x*(1-alpha)) + 4*alpha*x*np.cos(np.pi*x*(1+alpha))) / (np.pi*x*(1-(4*alpha*x)**2))
    return p / np.sqrt(np.sum(p**2))       # năng lượng 1

def eye(p, noise=0.0, shift=0, nsym=2000):
    a = 2 * rng.integers(0, 2, nsym) - 1
    up = np.zeros(nsym * sps); up[::sps] = a
    r = np.convolve(up, p)
    r = r + noise * rng.standard_normal(r.size)
    y = np.convolve(r, p[::-1])            # bộ lọc phối hợp
    d = len(p) - 1                         # trễ tổng của hai bộ lọc
    k = np.arange(20, nsym - 20)
    v = y[d + k * sps + shift] * a[k]      # mẫu nhân dấu: dương là quyết định đúng
    return v.min()                         # nửa độ mở đứng của mắt; âm là mắt khép

rect = np.ones(sps) / np.sqrt(sps)
for name, p in [("chữ nhật", rect)] + [(f"RRC {a}", rrc(a)) for a in (0, 0.5, 1)]:
    print(f"{name:9s} chuẩn {eye(p):.2f} | lệch T/8 {eye(p, shift=2):.2f} | nhiễu 0.2 {eye(p, noise=0.2):.2f}")

# vẽ biểu đồ mắt: cắt y thành các đoạn 2*sps rồi plt.plot(chồng lên nhau)
```

**Cách đọc kết quả** (giá trị là độ mở của nửa mắt, 1 là mở hoàn toàn):
1. Lấy mẫu đúng: xung chữ nhật và RRC có $\alpha=0{,}5;\,1$ mở gần như hoàn toàn. RRC $\alpha=0$ chỉ còn khoảng 0,56: đuôi xung giảm rất chậm mà mã chỉ giữ 10 ký hiệu, nên phần bị cắt gây ra ISI.
2. **Lệch thời điểm lấy mẫu:** mắt khép lại; $\alpha$ càng nhỏ thì khép càng nhiều vì đuôi xung lớn.
3. **Nhiễu:** mọi mắt đều khép theo chiều dọc. Dùng bộ lọc thu không phối hợp cũng làm mẫu nhỏ đi và xuất hiện ISI.

Hai biểu đồ mắt khi không nhiễu, tính từ công thức của xung:

```dothi
cỡ | 460 230
x | -1 1 | t
y | -1.8 1.8
vạch x | -1=−T 1=T
vạch y | -1=-1 1=1
tên | Xung chữ nhật: mắt hình thoi, mở hết tại t = 0
đường | -1,1 0,1 1,1
đường | -1,1 0,1 1,-1
đường | -1,1 0,-1 1,1
đường | -1,1 0,-1 1,-1
đường | -1,-1 0,1 1,1
đường | -1,-1 0,1 1,-1
đường | -1,-1 0,-1 1,1
đường | -1,-1 0,-1 1,-1
---
cỡ | 460 230
x | -1 1 | t
y | -1.8 1.8
vạch x | -1=−T 1=T
vạch y | -1=-1 1=1
tên | RRC α = 0,5: vẫn chụm về ±1 tại t = 0
đường | -1,1 -0.875,0.788 -0.75,0.544 -0.625,0.279 -0.5,0.003 -0.375,-0.274 -0.25,-0.54 -0.125,-0.786 0,-1 0.125,-1.176 0.25,-1.306 0.375,-1.387 0.5,-1.415 0.625,-1.389 0.75,-1.309 0.875,-1.177 1,-1
đường | -1,1 -0.875,0.817 -0.75,0.58 -0.625,0.302 -0.5,0.003 -0.375,-0.298 -0.25,-0.576 -0.125,-0.815 0,-1 0.125,-1.123 0.25,-1.186 0.375,-1.194 0.5,-1.164 0.625,-1.111 0.75,-1.055 0.875,-1.014 1,-1
đường | -1,1 -0.875,0.896 -0.75,0.672 -0.625,0.359 -0.5,-0.003 -0.375,-0.364 -0.25,-0.676 -0.125,-0.898 0,-1 0.125,-0.972 0.25,-0.818 0.375,-0.563 0.5,-0.237 0.625,0.117 0.75,0.462 0.875,0.764 1,1
đường | -1,1 -0.875,0.978 -0.75,0.831 -0.625,0.578 -0.5,0.254 -0.375,-0.103 -0.25,-0.453 -0.125,-0.76 0,-1 0.125,-1.159 0.25,-1.237 0.375,-1.245 0.5,-1.203 0.625,-1.135 0.75,-1.066 0.875,-1.017 1,-1
đường | -1,1 -0.875,0.998 -0.75,0.995 -0.625,0.993 -0.5,0.992 -0.375,0.993 -0.25,0.996 -0.125,0.999 0,1 0.125,0.998 0.25,0.992 0.375,0.981 0.5,0.969 0.625,0.959 0.75,0.958 0.875,0.97 1,1
đường | -1,1 -0.875,0.979 -0.75,0.835 -0.625,0.59 -0.5,0.277 -0.375,-0.07 -0.25,-0.416 -0.125,-0.733 0,-1 0.125,-1.206 0.25,-1.346 0.375,-1.422 0.5,-1.438 0.625,-1.399 0.75,-1.31 0.875,-1.175 1,-1
đường | -1,-1 -0.875,-0.895 -0.75,-0.668 -0.625,-0.347 -0.5,0.025 -0.375,0.397 -0.25,0.713 -0.125,0.925 0,1 0.125,0.925 0.25,0.709 0.375,0.385 0.5,0.003 0.625,-0.38 0.75,-0.705 0.875,-0.923 1,-1
đường | -1,-1 -0.875,-1.121 -0.75,-1.181 -0.625,-1.188 -0.5,-1.157 -0.375,-1.106 -0.25,-1.053 -0.125,-1.014 0,-1 0.125,-1.014 0.25,-1.053 0.375,-1.106 0.5,-1.157 0.625,-1.188 0.75,-1.181 0.875,-1.121 1,-1
đường | -1,-1 -0.875,-1.161 -0.75,-1.25 -0.625,-1.274 -0.5,-1.249 -0.375,-1.192 -0.25,-1.122 -0.125,-1.055 0,-1 0.125,-0.964 0.25,-0.947 0.375,-0.947 0.5,-0.958 0.625,-0.973 0.75,-0.988 0.875,-0.998 1,-1
đường | -1,-1 -0.875,-0.785 -0.75,-0.535 -0.625,-0.258 -0.5,0.032 -0.375,0.319 -0.25,0.586 -0.125,0.818 0,1 0.125,1.125 0.25,1.191 0.375,1.204 0.5,1.175 0.625,1.122 0.75,1.064 0.875,1.018 1,1
đường | -1,-1 -0.875,-0.942 -0.75,-0.781 -0.625,-0.535 -0.5,-0.231 -0.375,0.1 -0.25,0.431 -0.125,0.737 0,1 0.125,1.21 0.25,1.362 0.375,1.453 0.5,1.484 0.625,1.454 0.75,1.364 0.875,1.212 1,1
đường | -1,1 -0.875,0.998 -0.75,0.99 -0.625,0.977 -0.5,0.963 -0.375,0.953 -0.25,0.953 -0.125,0.968 0,1 0.125,1.05 0.25,1.114 0.375,1.181 0.5,1.237 0.625,1.265 0.75,1.244 0.875,1.16 1,1
đường | -1,1 -0.875,1.046 -0.75,1.101 -0.625,1.155 -0.5,1.198 -0.375,1.216 -0.25,1.195 -0.125,1.126 0,1 0.125,0.817 0.25,0.582 0.375,0.307 0.5,0.009 0.625,-0.291 0.75,-0.572 0.875,-0.813 1,-1
đường | -1,1 -0.875,0.921 -0.75,0.7 -0.625,0.371 -0.5,-0.014 -0.375,-0.396 -0.25,-0.717 -0.125,-0.929 0,-1 0.125,-0.922 0.25,-0.707 0.375,-0.391 0.5,-0.02 0.625,0.351 0.75,0.67 0.875,0.895 1,1
đường | -1,-1 -0.875,-1.206 -0.75,-1.351 -0.625,-1.437 -0.5,-1.466 -0.375,-1.438 -0.25,-1.353 -0.125,-1.208 0,-1 0.125,-0.734 0.25,-0.418 0.375,-0.074 0.5,0.272 0.625,0.585 0.75,0.83 0.875,0.975 1,1
đường | -1,-1 -0.875,-0.764 -0.75,-0.46 -0.625,-0.114 -0.5,0.243 -0.375,0.569 -0.25,0.824 -0.125,0.975 0,1 0.125,0.893 0.25,0.667 0.375,0.353 0.5,-0.009 0.625,-0.368 0.75,-0.678 0.875,-0.897 1,-1
```

Độ mở đứng cho biết biên chống nhiễu, độ mở ngang cho biết mức chịu lệch đồng bộ.

## q-ce-bt04-VN

Mã do ExamOS viết và đã chạy thử.

```python
import numpy as np
from math import erfc, sqrt, sin, pi
from scipy.signal import welch
rng = np.random.default_rng(1)
sps, N = 8, 10**5
a = 2.0 * rng.integers(0, 2, N) - 1

# 1) PSD với xung chữ nhật, T = 1, A = 1
s = np.repeat(a, sps)
f, G = welch(s, fs=sps, nperseg=1024, return_onesided=False, detrend=False)
for f0 in [0, 0.25, 0.5, 1.0, 1.5]:
    i = np.argmin(abs(f - f0)); print(f0, "đo", round(G[i], 4), " lý thuyết", round(np.sinc(f0)**2, 4))

# xung RRC alpha = 0.5 tạo trong miền tần số
al, M = 0.5, N * sps
F = np.fft.fftfreq(M, 1 / sps); u = abs(F)
P = np.where(u <= (1-al)/2, 1.0, np.where(u <= (1+al)/2, np.cos(pi/(2*al) * (u - (1-al)/2)), 0))
up = np.zeros(M); up[::sps] = a
y = np.fft.ifft(np.fft.fft(up) * P).real * sps
f, G = welch(y, fs=sps, nperseg=1024, return_onesided=False)
print("tỉ lệ công suất trong |f| <= 0.75:", G[abs(f) <= 0.755].sum() / G.sum())

# 2) BER tiệm cận
def ber(m, dB):
    k = np.log2(m); return erfc(sqrt(k * sin(pi / m)**2 * 10**(dB / 10))) / k
for dB in range(0, 16, 3): print(dB, "dB  4-PSK %.1e  8-PSK %.1e" % (ber(4, dB), ber(8, dB)))
print("độ lệch tiệm cận:", 10 * np.log10(2 * sin(pi/4)**2 / (3 * sin(pi/8)**2)), "dB")
```

**Nhận xét:**
1. PSD đo được bám theo $\mathrm{sinc}^2(fT)$, triệt tiêu tại $f=1$. Với RRC $\alpha=0{,}5$, gần như toàn bộ công suất nằm trong $|f|\le\dfrac{1+\alpha}{2T}=0{,}75$ Hz, không còn búp phụ kéo dài.
2. Đường BER của 8-PSK nằm bên phải 4-PSK khoảng **3,6 dB** ở BER thấp: cái giá để chở thêm 1 bit mỗi ký hiệu.

```dothi
cỡ | 600 330
x | 0 16 | Eb/N₀ [dB]
y | -6 0 | BER
vạch x | 2=2 4=4 6=6 8=8 10=10 12=12 14=14 16=16
vạch y | -1=10⁻¹ -2=10⁻² -3=10⁻³ -4=10⁻⁴ -5=10⁻⁵ -6=10⁻⁶
lưới |
hàm | 0 10.52 | log(0.5*erfc(sqrt(1*10^(x/10))))
chữ | 9.28,-4.5 4-PSK
hàm đỏ | 0 13.94 | log(0.3333*erfc(sqrt(0.4393*10^(x/10))))
chữ | 12.64,-4.5 8-PSK
```

```dothi
cỡ | 560 170
x | -2.5 2.5 | f
y | 0 1.15
vạch x | -2=-2 -1=-1 1=1 2=2
vạch y | 1=1
tên | Xung chữ nhật
hàm | -2.5 2.5 | sinc(x)^2
---
cỡ | 560 170
x | -2.5 2.5 | f
y | 0 1.15
vạch x | -0.75=-0,75 0.75=0,75
vạch y | 1=1
tên | RRC α = 0,5: hết hẳn ngoài 0,75
đường | -2.5,0 -0.75,0
hàm | -0.75 -0.25 | (1+cos(2*pi*(abs(x)-0.25)))/2
đường | -0.25,1 0.25,1
hàm | 0.25 0.75 | (1+cos(2*pi*(abs(x)-0.25)))/2
đường | 0.75,0 2.5,0
```

## q-ce-bt05-1

Từ $B=\dfrac R2(1+\alpha)$ và $R_b=kR$ suy ra $R_b=\dfrac{2kB}{1+\alpha}$.

| | $k$ | 1) Lý tưởng, $\alpha=0$ | 2) RRC, $\alpha=0{,}25$ |
|---|---|---|---|
| 2-PAM | 1 | $2\cdot4000=8$ kbps | $\frac{8}{1{,}25}=6{,}4$ kbps |
| 256-PAM | 8 | $2\cdot8\cdot4000=64$ kbps | $\frac{64}{1{,}25}=51{,}2$ kbps |

256-PAM nhanh gấp 8 lần trên cùng băng thông, nhưng cần SNR cao hơn rất nhiều.

## q-ce-bt05-2

Các mức $\pm A,\pm3A,\ldots$ có năng lượng trung bình $E_s=\dfrac{m^2-1}3A^2$ và khoảng cách $d_{min}=2A$.

| | $E_s$ | $E_b=E_s/k$ | $A^2$ khi $E_b=1$ | $d_{min}=2A$ |
|---|---|---|---|---|
| 2-PAM | $A^2$ | $A^2$ | 1 | **2** |
| 4-PAM | $5A^2$ | $2{,}5A^2$ | 0,4 | **1,265** |
| 8-PAM | $21A^2$ | $7A^2$ | $\frac17$ | **0,756** |

**So sánh theo dB** (dùng $d_{min}^2$): 4-PAM kém $10\lg\dfrac4{1{,}6}=3{,}98$ dB; 8-PAM kém $10\lg\dfrac4{4/7}=8{,}45$ dB. Càng nhiều mức thì các điểm càng sát nhau khi giữ cùng $E_b$.

**Khi vẽ:** các điểm cách đều trên một trục, đối xứng qua gốc; ghi khoảng cách $2A$ giữa hai điểm kề.

```dothi
cỡ | 520 104
x | -3.2 3.2 | b₁
y | -1 1
vạch x | -2=-2 -1=-1 1=1 2=2
tên | 2-PAM khi Eb = 1, d = 2
điểm | -1,0; 1,0
---
cỡ | 520 104
x | -3.2 3.2 | b₁
y | -1 1
vạch x | -2=-2 -1=-1 1=1 2=2
tên | 4-PAM khi Eb = 1, d = 1,265
điểm | -1.897,0; -0.632,0; 0.632,0; 1.897,0
---
cỡ | 520 104
x | -3.2 3.2 | b₁
y | -1 1
vạch x | -2=-2 -1=-1 1=1 2=2
tên | 8-PAM khi Eb = 1, d = 0,756
điểm | -2.646,0; -1.89,0; -1.134,0; -0.378,0; 0.378,0; 1.134,0; 1.89,0; 2.646,0
```

## q-ce-bt05-3

**1)** Thay $m,k$ vào công thức:
- 2-PAM ($m=2,k=1$): $\dfrac{1}{2}\mathrm{erfc}\sqrt{\dfrac{3}{3}\cdot\dfrac{E_b}{N_0}}=\dfrac12\mathrm{erfc}\sqrt{\dfrac{E_b}{N_0}}$
- 4-PAM ($m=4,k=2$): $\dfrac3{8}\mathrm{erfc}\sqrt{\dfrac{6}{15}\cdot\dfrac{E_b}{N_0}}=\dfrac38\mathrm{erfc}\sqrt{\dfrac{2E_b}{5N_0}}$

**2)** Ở 10 dB ($E_b/N_0=10$):
- 2-PAM: $\frac12\mathrm{erfc}(3{,}162)\approx3{,}87\cdot10^{-6}$
- 4-PAM: $\frac38\mathrm{erfc}(2)\approx1{,}75\cdot10^{-3}$

Muốn hai đối số erfc bằng nhau, 4-PAM cần $E_b/N_0$ lớn hơn $\dfrac52=2{,}5$ lần, tức **≈ 4 dB**. (Tính cả hệ số đứng trước thì là 3,86 dB ở mức BER này.)

## q-ce-bt05-4

Xung sinc có $|P(f)|^2=T\,\mathrm{rect}(fT)$ nên $G(f)=\sigma_a^2\,\mathrm{rect}(fT)$: phổ **phẳng** trong $|f|\le\dfrac1{2T}$, bằng 0 ở ngoài.

| | 2-PAM | 4-PAM |
|---|---|---|
| $T$ | $T_b$ | $2T_b$ |
| $\sigma_a^2$ | $A^2T$ | $\frac{1+1+9+9}4A^2T=5A^2T$ |
| Chiều cao của $G(f)$ | $A^2T$ | $5A^2T$ |
| Băng thông $\frac1{2T}$ | $\frac{R_b}2$ | $\frac{R_b}4$ |
| $\eta=R_b/B$ | 2 bps/Hz | 4 bps/Hz |

**Vẽ:** hai hình chữ nhật tâm tại 0; hình của 4-PAM cao hơn và **hẹp bằng một nửa**.

```dothi
cỡ | 520 180
x | -1 1 | f
y | 0 11
vạch x | -0.5=−Rb/2 0.5=Rb/2
vạch y | 1=1
tên | 2-PAM, đơn vị A²Tb
đường | -1,0 -0.5,0 -0.5,1 0.5,1 0.5,0 1,0
---
cỡ | 520 180
x | -1 1 | f
y | 0 11
vạch x | -0.25=−Rb/4 0.25=Rb/4
vạch y | 10=10
tên | 4-PAM, cùng đơn vị: 5A²T = 10A²Tb vì T = 2Tb
đường | -1,0 -0.25,0 -0.25,10 0.25,10 0.25,0 1,0
```

## q-ce-bt05-5

**1)**

| | Hệ A: 2-PAM, lý tưởng | Hệ B: 8-PAM, RRC 0,3 |
|---|---|---|
| $R=R_b/k$ | $48$ kBd | $\frac{48}3=16$ kBd |
| $B=\frac R2(1+\alpha)$ | $24$ kHz | $8\cdot1{,}3=10{,}4$ kHz |
| $\eta=R_b/B$ | 2 bps/Hz | ≈ 4,62 bps/Hz |

**2)** Từ Bài 2: $d_{min}^2=4E_b$ (hệ A) và $\dfrac47E_b$ (hệ B). Hệ A lớn hơn **7 lần**, tức $10\lg7\approx8{,}45$ dB.

| | Ưu điểm | Nhược điểm |
|---|---|---|
| A | Chống nhiễu tốt | Tốn băng thông; bộ lọc lý tưởng không thực hiện được |
| B | Băng thông chưa bằng một nửa hệ A; bộ lọc khả thi | Cần thêm khoảng 8,45 dB để cùng BER |

## q-ce-bt05-6

**1)** Dùng $\cos^2u=\frac12(1+\cos2u)$:

$$E_b=\int_0^TA^2p^2(t)\cos^2(2\pi f_0t)dt=\frac{A^2}2\underbrace{\int_0^Tp^2(t)dt}_{=1}+\frac{A^2}2\underbrace{\int_0^Tp^2(t)\cos(4\pi f_0t)dt}_{\approx0}$$

Tích phân thứ hai xấp xỉ 0 vì $f_0\gg\frac1T$: cosin dao động rất nhanh so với $p^2(t)$ nên phần dương và âm triệt nhau. Vậy $E_b=\dfrac{A^2}2$.

**2)** $A=\sqrt{2E_b}$. Khi đó công suất trung bình là $\dfrac{E_b}T$.

Đây là lý do công thức 2-PSK thường viết với hệ số $\sqrt{2E_b}$, hoặc $\sqrt{2E_b/T}$ khi $p(t)$ là xung chữ nhật.

## q-ce-bt05-7

**1)** Biên giữa hai điểm kề là hai đường chéo $\rho_2=\rho_1$ và $\rho_2=-\rho_1$. Mỗi vùng là một góc 90° có tâm là điểm tín hiệu:
- $V(s_0)$, bên phải: $\rho_1\ge|\rho_2|$
- $V(s_1)$, phía trên: $\rho_2\ge|\rho_1|$
- $V(s_2)$, bên trái: $\rho_1\le-|\rho_2|$
- $V(s_3)$, phía dưới: $\rho_2\le-|\rho_1|$

**2)** Mọi điểm cách gốc $A$ nên $E_s=A^2$, $E_b=\dfrac{A^2}2$. Hai điểm kề: $d_{min}=\sqrt{A^2+A^2}=A\sqrt2$.

$\rho=(0{,}3A;\,0{,}8A)$ có $0{,}8A>0{,}3A$ nên thuộc $V(s_1)$: quyết định **$s_1$**.

## q-ce-bt05-8

Thông dải nên $B=R(1+\alpha)$, suy ra $R_b=kR=\dfrac{kB}{1+\alpha}$.

| | $k$ | 1) Lý tưởng | 2) RRC, $\alpha=0{,}2$ |
|---|---|---|---|
| 8-PSK | 3 | $3\cdot4=12$ kbps | $\frac{12}{1{,}2}=10$ kbps |
| 16-PSK | 4 | $4\cdot4=16$ kbps | $\frac{16}{1{,}2}\approx13{,}33$ kbps |

Tần số sóng mang 2 GHz chỉ cho biết đây là thông dải, không đi vào phép tính.

## q-ce-bt05-9

**1)** $E_s=3E_b=3$, bán kính $\sqrt3$. Tọa độ $\sqrt3(\cos\theta,\sin\theta)$:

| Bit | 000 | 001 | 011 | 010 | 110 | 111 | 101 | 100 |
|---|---|---|---|---|---|---|---|---|
| $\theta$ | 0° | 45° | 90° | 135° | 180° | 225° | 270° | 315° |
| $x$ | 1,732 | 1,225 | 0 | −1,225 | −1,732 | −1,225 | 0 | 1,225 |
| $y$ | 0 | 1,225 | 1,732 | 1,225 | 0 | −1,225 | −1,732 | −1,225 |

**2)** $d_{min}=2\sqrt3\sin\dfrac\pi8\approx1{,}326$. BER ở 12 dB ($15{,}85$):

$$P_b\approx\frac13\mathrm{erfc}\sqrt{3\sin^2\tfrac\pi8\cdot15{,}85}=\frac13\mathrm{erfc}(2{,}639)\approx6{,}3\cdot10^{-5}$$

**3)** 16-PSK: $P_b\approx\dfrac14\mathrm{erfc}\sqrt{4\sin^2\frac\pi{16}\cdot15{,}85}=\dfrac14\mathrm{erfc}(1{,}553)\approx7{,}0\cdot10^{-3}$.

Hiệu suất phổ lý tưởng: 3 và 4 bps/Hz. 16-PSK thêm được 1 bps/Hz nhưng BER kém khoảng **110 lần** ở cùng $E_b/N_0$.

## q-ce-bt05-10

**1)** $R=\dfrac B{1+\alpha}=\dfrac1{1{,}25}=0{,}8$ MBd, giống nhau cho mọi sơ đồ. $R_b=kR$, $\eta=\dfrac{R_b}B$.

**2)** Ở 10 dB: 2-PSK và 4-PSK cùng công thức $\frac12\mathrm{erfc}\sqrt{10}$; 8-PSK là $\frac13\mathrm{erfc}\sqrt{0{,}439\cdot10}$.

| | $R_b$ [Mbps] | $\eta$ [bps/Hz] | BER | $R_b\ge2$? | BER $\le2\cdot10^{-3}$? |
|---|---|---|---|---|---|
| 2-PSK | 0,8 | 0,8 | $3{,}87\cdot10^{-6}$ | Không | Có |
| 4-PSK | 1,6 | 1,6 | $3{,}87\cdot10^{-6}$ | Không | Có |
| 8-PSK | 2,4 | 2,4 | $1{,}01\cdot10^{-3}$ | **Có** | **Có** |

**3)** Chỉ **8-PSK** thỏa mãn cả hai yêu cầu.

> **Trình tự làm bài thiết kế:** băng thông → $R$ → $R_b$ của từng sơ đồ → loại sơ đồ không đủ tốc độ → kiểm tra BER.

## q-ce-bt05-MP

Mã do ExamOS viết và đã chạy thử.

```python
import numpy as np
from math import erfc, sqrt
rng = np.random.default_rng(1)
n = 10**6
gray = np.array([0b000, 0b001, 0b011, 0b010, 0b110, 0b111, 0b101, 0b100])   # nhãn của điểm i
ones = np.array([bin(i).count("1") for i in range(8)])
i = rng.integers(0, 8, n)                                # Eb = 1 nên Es = 3
s = np.sqrt(3) * np.exp(2j * np.pi * i / 8)
for dB in [4, 6, 8, 10, 12]:
    g = 10**(dB / 10)
    r = s + np.sqrt(1 / g / 2) * (rng.standard_normal(n) + 1j * rng.standard_normal(n))
    j = np.round(np.angle(r) / (np.pi / 4)).astype(int) % 8   # ML: góc gần nhất
    ser = np.mean(j != i)
    ber = ones[gray[i] ^ gray[j]].sum() / (3 * n)
    q = erfc(sqrt(0.439 * g))
    print(f"{dB:2d} dB  SER {ser:.2e} / {q:.2e}   BER {ber:.2e} / {q/3:.2e}")
```

**Giải thích:**
1. Mọi điểm cùng năng lượng nên quyết định theo **góc gần nhất** tương đương khoảng cách nhỏ nhất.
2. Ở SNR cao, mô phỏng trùng công thức tiệm cận. Ở 4 dB công thức lệch rõ hơn vì nó chỉ tính nhầm sang hai điểm kề và cộng trùng phần chồng lấn.
3. $BER\approx\dfrac{SER}3$ nhờ nhãn Gray: hầu hết lỗi ký hiệu chỉ sai 1 trong 3 bit.
4. Chùm thu ở 8 dB: tám đám mây nằm trên vòng tròn, các đám kề nhau đã chạm nhau.

Hai đường tiệm cận:

```dothi
cỡ | 600 330
x | 0 16 | Eb/N₀ [dB]
y | -6 0 | xác suất lỗi
vạch x | 2=2 4=4 6=6 8=8 10=10 12=12 14=14 16=16
vạch y | -1=10⁻¹ -2=10⁻² -3=10⁻³ -4=10⁻⁴ -5=10⁻⁵ -6=10⁻⁶
lưới |
hàm | 0 14.34 | log(1*erfc(sqrt(0.439*10^(x/10))))
chữ | 11.16,-3 SER
hàm đứt | 0 13.94 | log(0.3333*erfc(sqrt(0.439*10^(x/10))))
chữ | 13.22,-5 BER
```

## q-ce-bt05-VN

Mã do ExamOS viết và đã chạy thử.

```python
from math import erfc, sqrt, sin, pi, log2
def pam(m, g): k = log2(m); return (m-1)/(m*k) * erfc(sqrt(3*k/(m*m-1) * g))
def psk(m, g): k = log2(m); return 1/k * erfc(sqrt(k * sin(pi/m)**2 * g))
def need(F, m, target=1e-5):
    lo, hi = 0.0, 40.0                      # chia đôi theo dB
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if F(m, 10**(mid/10)) > target else (lo, mid)
    return hi
for m in (2, 4, 8):  print(f"{m}-PAM cần {need(pam, m):.2f} dB, eta lý tưởng {2*log2(m):.0f}, RRC 0.3: {2*log2(m)/1.3:.2f}")
for m in (4, 8, 16): print(f"{m}-PSK cần {need(psk, m):.2f} dB, eta lý tưởng {log2(m):.0f}, RRC 0.3: {log2(m)/1.3:.2f}")
```

**1)** $E_b/N_0$ cần để đạt BER $10^{-5}$ tăng nhanh theo $m$: mỗi lần gấp đôi số mức PAM mất khoảng 3,8–4,4 dB; gấp đôi số điểm PSK (từ 4 điểm trở lên) mất khoảng 3,4–4,5 dB.

```dothi
cỡ | 600 330
x | 0 20 | Eb/N₀ [dB]
y | -6 0 | BER
vạch x | 2=2 4=4 6=6 8=8 10=10 12=12 14=14 16=16 18=18 20=20
vạch y | -1=10⁻¹ -2=10⁻² -3=10⁻³ -4=10⁻⁴ -5=10⁻⁵ -6=10⁻⁶
lưới |
tên | m-PAM
hàm | 0 10.52 | log(0.5*erfc(sqrt(1.0*10^(x/10))))
chữ | 9.9,-5 2-PAM
hàm đứt | 0 14.4 | log(0.375*erfc(sqrt(0.4*10^(x/10))))
chữ | 13.74,-5 4-PAM
hàm đỏ | 0 18.76 | log(0.2917*erfc(sqrt(0.1429*10^(x/10))))
chữ | 18.1,-5 8-PAM
---
cỡ | 600 330
x | 0 20 | Eb/N₀ [dB]
y | -6 0 | BER
vạch x | 2=2 4=4 6=6 8=8 10=10 12=12 14=14 16=16 18=18 20=20
vạch y | -1=10⁻¹ -2=10⁻² -3=10⁻³ -4=10⁻⁴ -5=10⁻⁵ -6=10⁻⁶
lưới |
tên | m-PSK
hàm | 0 10.52 | log(0.5*erfc(sqrt(1.0*10^(x/10))))
chữ | 9.9,-5 4-PSK
hàm đứt | 0 13.94 | log(0.3333*erfc(sqrt(0.4393*10^(x/10))))
chữ | 13.28,-5 8-PSK
hàm đỏ | 0 18.44 | log(0.25*erfc(sqrt(0.1522*10^(x/10))))
chữ | 17.74,-5 16-PSK
```

**2)** Hiệu suất phổ:

| | $m=2$ | $m=4$ | $m=8$ | $m=16$ |
|---|---|---|---|---|
| PAM lý tưởng / RRC 0,3 | 2 / 1,54 | 4 / 3,08 | 6 / 4,62 | |
| PSK lý tưởng / RRC 0,3 | | 2 / 1,54 | 3 / 2,31 | 4 / 3,08 |

Ở cùng $m$, **PAM có $\eta$ gấp đôi PSK** vì truyền ở băng cơ sở, chỉ cần $R/2$; PSK là thông dải, cần $R$. Tuy vậy PAM băng cơ sở không truyền được trên kênh vô tuyến.
