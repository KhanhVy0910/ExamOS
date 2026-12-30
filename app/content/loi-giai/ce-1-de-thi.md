## q-ce-exam-chua-de-gk2-08

**Hướng làm:** hiệu suất phổ là số bit mỗi giây truyền được trên mỗi Hz băng thông, $\eta=R_b/B$.

1. 2-PAM có $m=2$ mức nên mỗi ký hiệu mang $k=\log_22=1$ bit, tốc độ ký hiệu $R=R_b/k=5$ kBd.
2. PAM là điều chế **băng cơ sở**. Với bộ lọc thông thấp lý tưởng: $B=\dfrac R2=2{,}5$ kHz.
3. $\eta=\dfrac{R_b}B=\dfrac{5}{2{,}5}=2$ bps/Hz.

**Tổng quát:** $\eta=2\log_2m$ với m-PAM và bộ lọc lý tưởng. Kết quả không phụ thuộc $R_b$, nên con số 5 kbps trong đề chỉ để gây nhiễu.

## q-ce-exam-chua-de-gk2-09

1. 2-PAM: $k=1$ bit mỗi ký hiệu, nên $R_b=R$.
2. Băng cơ sở, bộ lọc lý tưởng: $B=\dfrac R2\Rightarrow R=2B$.
3. $R_b=2B=2\cdot1000=2000$ bps.

> **Mẹo nhớ:** kênh băng cơ sở rộng $B$ truyền được tối đa $2B$ ký hiệu mỗi giây mà không bị ISI. Nhân thêm $\log_2m$ để ra bit.

## q-ce-exam-chua-de-gk2-10

**Biểu đồ mắt** là hình thu được khi cắt tín hiệu ở đầu ra bộ lọc thu thành các đoạn dài vài chu kỳ ký hiệu rồi vẽ chồng lên nhau. Hình có dạng con mắt, dùng để đánh giá chất lượng tín hiệu trước khi quyết định.

| Quan sát | Cho biết |
|---|---|
| Vị trí mắt mở rộng nhất theo chiều dọc | **Thời điểm lấy mẫu tối ưu** |
| Độ mở dọc | Biên dự trữ chống nhiễu; ISI càng lớn mắt càng khép |
| Độ mở ngang | Khoảng thời gian lấy mẫu được mà chưa sai, tức độ chịu lệch đồng bộ |

Khi hỏi "dùng để làm gì", ý chính cần trả lời là **xác định thời điểm lấy mẫu tối ưu ở đầu ra bộ lọc phối hợp**.

## q-ce-exam-chua-de-gk2-11

**Dữ kiện:** $E_b=10^{-6}$ W·s, $N_0=10^{-7}$ W/Hz.

1. Tỉ số năng lượng bit trên nhiễu: $\dfrac{E_b}{N_0}=\dfrac{10^{-6}}{10^{-7}}=10$ (tức 10 dB).
2. Xác suất lỗi bit của 2-PAM:

$$P_b=\frac12\,\mathrm{erfc}\sqrt{\frac{E_b}{N_0}}$$

3. Thay số: $\sqrt{10}=3{,}162$; $\mathrm{erfc}(3{,}162)\approx7{,}74\cdot10^{-6}$.
4. $P_b\approx\dfrac{7{,}74\cdot10^{-6}}2=3{,}87\cdot10^{-6}$.

**Lưu ý:** đề gọi $10^{-7}$ là "công suất tạp âm trắng" nhưng đơn vị W/Hz cho thấy đó là mật độ phổ, và lời giải hiểu đó là $N_0$.

## q-ce-exam-chua-de-gk2-13

1. 8-PAM: $k=\log_28=3$ bit mỗi ký hiệu.
2. Mỗi bit kéo dài $T_b=\dfrac1{R_b}=\dfrac1{8000}=0{,}125$ ms.
3. Mỗi dạng sóng chở 3 bit nên kéo dài $T=kT_b=3\cdot0{,}125=0{,}375$ ms.

> **Dễ nhầm:** $T$ của ký hiệu dài gấp $k$ lần $T_b$, không phải ngắn đi.

## q-ce-exam-chua-de-gk2-14

**Hướng làm:** 16 điểm của 16-PAM nằm trên một đường thẳng, hai điểm kề cách nhau $2\alpha$. Chỉ cần biết hai nhãn cách nhau mấy bước.

1. Thứ tự nhãn Gray phản xạ 4 bit, đánh số từ 0:

| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| 0000 | 0001 | 0011 | **0010** | 0110 | 0111 | 0101 | 0100 |

| 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|
| 1100 | 1101 | 1111 | 1110 | **1010** | 1011 | 1001 | 1000 |

2. 0010 ở vị trí 3, 1010 ở vị trí 12, cách nhau $12-3=9$ bước.
3. Khoảng cách: $9\cdot2\alpha=18\alpha$.

> **Mẹo tìm vị trí nhanh:** đổi Gray sang nhị phân bằng cách giữ bit đầu, mỗi bit sau bằng XOR của bit nhị phân trước nó với bit Gray hiện tại. Ví dụ $1010\to1100_2=12$.

**Chú ý:** hai nhãn chỉ khác nhau 1 bit nhưng lại ở rất xa nhau. Gray bảo đảm điểm **kề nhau** khác 1 bit, không bảo đảm điều ngược lại.

## q-ce-exam-chua-de-gk2-15

1. Đổi Gray sang vị trí: $1100\to1000_2=8$; $1011\to1101_2=13$.
2. Số bước: $13-8=5$.
3. Hai mức kề cách nhau $2\alpha$, nên khoảng cách là $5\cdot2\alpha=10\alpha$.

> **Cách đổi Gray → nhị phân:** giữ bit đầu; mỗi bit sau là XOR của bit nhị phân vừa tính với bit Gray tiếp theo. Với 1011: $1$, $1\oplus0=1$, $1\oplus1=0$, $0\oplus1=1$ → 1101.

## q-ce-exam-chua-de-gk2-17

1. 16-PAM: $k=\log_216=4$ bit mỗi ký hiệu.
2. $R=\dfrac{R_b}k=\dfrac{16}4=4$ kBd.
3. Băng cơ sở, bộ lọc lý tưởng: $B=\dfrac R2=2$ kHz.
4. $\eta=\dfrac{R_b}B=\dfrac{16}2=8$ bps/Hz.

**Kiểm tra nhanh:** $\eta=2\log_2m=2\cdot4=8$.

## q-ce-exam-chua-de-gk2-18

1. 4-PAM: $k=2$, $R=\dfrac82=4$ kBd.
2. Bộ lọc lý tưởng: $B_{id}=\dfrac R2=2$ kHz.
3. Bộ lọc RRC, $\alpha=0{,}25$: $B_{RRC}=\dfrac R2(1+\alpha)=2\cdot1{,}25=2{,}5$ kHz.
4. So sánh: $\dfrac{B_{RRC}}{B_{id}}=1+\alpha=1{,}25$. Vậy bộ lọc lý tưởng cần băng thông **nhỏ hơn 1,25 lần**.

**Tổng quát:** tỉ số luôn bằng $1+\alpha$, không phụ thuộc $m$ hay $R_b$. Phần băng thông dư là cái giá để có bộ lọc thực hiện được.

## q-ce-exam-chua-de-gk2-19

**Công thức** cho m-PAM với nhãn Gray, $k=\log_2m$:

$$P_b\approx\frac{m-1}{mk}\,\mathrm{erfc}\sqrt{\frac{3k}{m^2-1}\cdot\frac{E_b}{N_0}}$$

1. $\dfrac{E_b}{N_0}=\dfrac{5\cdot10^{-6}}{10^{-7}}=50$; $m=256$, $k=8$.
2. Trong căn: $\dfrac{3\cdot8}{65535}\cdot50=0{,}0183$, căn bậc hai $\approx0{,}135$.
3. $\mathrm{erfc}(0{,}135)\approx0{,}848$.
4. $P_b\approx\dfrac{255}{256\cdot8}\cdot0{,}848\approx0{,}1245\cdot0{,}848\approx0{,}106$.

**Nhận xét:** 256 mức chen trên một đường thẳng nên các điểm rất sát nhau. Dù $E_b/N_0=17$ dB, cứ khoảng 10 bit vẫn sai 1 bit. Ở mức lỗi cao như vậy công thức chỉ là xấp xỉ.

## q-ce-exam-chua-de-gk2-24

1. Kênh nằm quanh 1 GHz nên đây là truyền **thông dải**.
2. Với bộ lọc lý tưởng, tín hiệu thông dải cần $B=R$ (gấp đôi băng cơ sở, vì phổ được dời lên $f_0$ có cả hai phía).
3. 2-PSK: $k=1$ bit mỗi ký hiệu, nên $R_b=kR=B$.

Kênh truyền tối đa **$B$ bit/s**. Tần số sóng mang 1 GHz không ảnh hưởng đến kết quả.

> **Dễ nhầm:** 2-PAM (băng cơ sở) được $2B$, còn 2-PSK (thông dải) chỉ được $B$.

## q-ce-exam-chua-de-gk2-26

Bốn điểm của 4-PSK cách đều trên đường tròn nên hai pha liên tiếp cách nhau $\dfrac{2\pi}4=\dfrac\pi2$. Cộng dần từ $\dfrac\pi6$:

- $s_2$: $\dfrac\pi6+\dfrac\pi2=\dfrac{2\pi}3$
- $s_3$: $\dfrac{2\pi}3+\dfrac\pi2=\dfrac{7\pi}6$
- $s_4$: $\dfrac{7\pi}6+\dfrac\pi2=\dfrac{5\pi}3$

**Kiểm tra:** cộng thêm $\dfrac\pi2$ nữa được $\dfrac{13\pi}6=2\pi+\dfrac\pi6$, quay về $s_1$.

## q-ce-exam-chua-de-gk2-tl

**Ý chính:** muốn không có ISI, các bản sao của $X(f)$ đặt cách nhau $1/T$ phải lấp kín trục tần số. Phổ quá hẹp thì giữa các bản sao có khe hở.

### Bước 1. Điều kiện không ISI

Tín hiệu sau bộ lọc phối hợp: $y(t)=\sum_na[n]\,x(t-nT)$. Để mẫu tại mỗi thời điểm chỉ chứa đúng một ký hiệu, các mẫu của $x$ cách nhau $T$ phải bằng 1 tại một điểm và bằng 0 tại các điểm còn lại. Chuyển sang miền tần số, đó là **tiêu chuẩn Nyquist**:

$$\sum_{k=-\infty}^{\infty}X\!\left(f-\frac kT\right)=T\quad\text{với mọi }f$$

### Bước 2. Hình dung các bản sao phổ

- $X(f)$ khác 0 trong $[-f_{max},f_{max}]$, tức rộng $2f_{max}$.
- Vế trái là tổng các bản sao của $X(f)$ có tâm tại $0,\pm\frac1T,\pm\frac2T,\ldots$

### Bước 3. Xét ba trường hợp

| $f_{max}$ | Các bản sao | Tổng | Kết luận |
|---|---|---|---|
| $<\frac1{2T}$ | Rời nhau, có khe hở | Bằng 0 trong khe hở | Không thể là hằng số, **luôn có ISI** |
| $=\frac1{2T}$ | Vừa chạm nhau | Hằng số chỉ khi $X(f)=T\,\mathrm{rect}(fT)$ | Không ISI với bộ lọc thông thấp lý tưởng |
| $>\frac1{2T}$ | Chồng lên nhau | Có thể là hằng số nếu phần chồng bù nhau | Không ISI với phổ thích hợp, ví dụ raised cosine |

Cụ thể với $f_{max}<\frac1{2T}$: bản sao thứ 0 kết thúc ở $f_{max}$, bản sao thứ 1 bắt đầu ở $\frac1T-f_{max}>\frac1{2T}$. Tại $f=\frac1{2T}$ mọi bản sao đều bằng 0 nên tổng bằng $0\ne T$.

### Kết luận

Điều kiện **cần** để loại bỏ ISI là $f_{max}\ge\dfrac1{2T}$. Đây chưa phải điều kiện đủ: phổ rộng hơn mà hình dạng không phù hợp thì vẫn có ISI.

> **Khi vẽ hình:** vẽ ba bản sao tại $-\frac1T,0,\frac1T$ cho cả ba trường hợp, đánh dấu khe hở quanh $\frac1{2T}$. Hình này là phần thuyết phục nhất của bài.

## q-ce-exam-ck20232-a165e3

**Dạng bài:** chùm đối cực băng cơ sở (NRZ lưỡng cực). Bốn ý nối tiếp nhau: cơ sở → dạng sóng → bộ lọc → kiểm chứng.

### a) Cơ sở trực chuẩn

- Năng lượng của $s_1$: $E_{s_1}=\int_0^TA^2dt=A^2T$.
- Chuẩn hóa: $b_1(t)=\dfrac{s_1(t)}{\sqrt{E_{s_1}}}=\dfrac1{\sqrt T}P_T(t)$.
- $s_2(t)=-s_1(t)$ phụ thuộc tuyến tính vào $s_1$ nên không sinh thêm véc-tơ cơ sở.

Vậy $B=\{b_1(t)\}$, không gian **một chiều**, với $s_1=(A\sqrt T)$ và $s_2=(-A\sqrt T)$.

### b) Dạng sóng cho $u_T=(010101\ldots)$

Chọn nhãn $0\to s_1$, $1\to s_2$ (phải ghi rõ quy ước trong bài). Mỗi ký hiệu mang 1 bit nên $T=T_b$.

| Khoảng | $[0,T)$ | $[T,2T)$ | $[2T,3T)$ | $[3T,4T)$ | $[4T,5T)$ | $[5T,6T)$ |
|---|---|---|---|---|---|---|
| Bit | 0 | 1 | 0 | 1 | 0 | 1 |
| Mức | $+A$ | $-A$ | $+A$ | $-A$ | $+A$ | $-A$ |

Hình vẽ là sóng vuông đổi dấu sau mỗi $T$. Nếu chọn nhãn ngược lại thì đảo dấu toàn bộ.

```dothi
cỡ | 600 160
x | 0 7 | t
y | -1.2 1.7
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T
vạch y | -1=-A 1=A
lưới |
tên | Dạng sóng truyền s(t)
đường | 0,0 0,1 1,1 1,-1 2,-1 2,1 3,1 3,-1 4,-1 4,1 5,1 5,-1 6,-1 6,0
chữ | 0.5,1.45 0; 1.5,1.45 1; 2.5,1.45 0; 3.5,1.45 1; 4.5,1.45 0; 5.5,1.45 1
```

### c) Bộ lọc phối hợp

$$q(t)=b_1(T-t)=\frac1{\sqrt T}P_T(T-t)=\frac1{\sqrt T}P_T(t)$$

Xung chữ nhật đối xứng qua $T/2$ nên lật rồi dịch vẫn là chính nó.

### d) Chứng minh khôi phục đúng tại $t=(n+1)T$

1. Tín hiệu phát: $s(t)=\sum_ka[k]\,b_1(t-kT)$ với $a[k]\in\{\pm A\sqrt T\}$.
2. Không nhiễu, đầu ra bộ lọc: $y(t)=\sum_ka[k]\,x(t-kT)$ với $x(t)=b_1(t)*q(t)$.
3. Tích chập hai xung chữ nhật cho xung tam giác:

$$x(t)=\begin{cases}t/T,&0\le t\le T\\2-t/T,&T<t\le2T\\0,&\text{khác}\end{cases}$$

   nên $x(T)=1$ và $x(mT)=0$ với mọi $m\ne1$.
4. Lấy mẫu:

$$y((n+1)T)=\sum_ka[k]\,x((n+1-k)T)=a[n]$$

vì chỉ số hạng $k=n$ cho $x(T)=1$, các số hạng khác bằng 0.

**Kết luận:** mẫu bằng đúng ký hiệu đã phát, không có ISI. So dấu của mẫu với 0 thì thu lại chính xác chuỗi bit (khi không có nhiễu).

```dothi
cỡ | 600 170
x | 0 7 | t
y | -1.2 1.4
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T
vạch y | -1=-A√T 1=A√T
lưới |
tên | Đầu ra bộ lọc phối hợp, chấm là mẫu
đường | 0,0 1,1 2,-1 3,1 4,-1 5,1 6,-1 7,0
điểm đỏ | 1,1; 2,-1; 3,1; 4,-1; 5,1; 6,-1
```

## q-ce-exam-ck20241-fc3285

**Bước quan trọng nhất:** đổi $s_3$ về dạng quen thuộc. Vì $\cos\left(x+\frac\pi2\right)=-\sin x$ nên $s_3(t)=-AP_T(t)\sin(2\pi f_0t)=-s_1(t)$.

### a) Cơ sở trực chuẩn

Giả thiết $f_0T$ nguyên (hoặc $f_0\gg1/T$), khi đó $\sin$ và $\cos$ trực giao trên $[0,T]$ và $\int_0^T\cos^2(2\pi f_0t)dt=\frac T2$.

$$b_1(t)=\sqrt{\tfrac2T}P_T(t)\cos(2\pi f_0t),\qquad b_2(t)=\sqrt{\tfrac2T}P_T(t)\sin(2\pi f_0t)$$

Ba tín hiệu nhưng $s_3=-s_1$, nên không gian chỉ có **hai chiều**.

### b) Dạng véc-tơ

Đặt $a=A\sqrt{\dfrac T2}$. Viết mỗi tín hiệu theo $(b_1,b_2)$:

- $s_1=AP_T\sin(\cdot)=a\,b_2\Rightarrow s_1=(0,\ a)$
- $s_2=-AP_T\cos(\cdot)=-a\,b_1\Rightarrow s_2=(-a,\ 0)$
- $s_3=-a\,b_2\Rightarrow s_3=(0,\ -a)$

### c) Vẽ trên mặt phẳng Euclid

Trục ngang $b_1$, trục dọc $b_2$. Ba điểm nằm trên đường tròn bán kính $a$: $s_1$ ở trên cùng, $s_2$ ở bên trái, $s_3$ ở dưới cùng. Khoảng cách $d(s_1,s_2)=d(s_2,s_3)=a\sqrt2=A\sqrt T$; $d(s_1,s_3)=2a$.

```dothi
cỡ | 330 300
x | -1.5 1.5 | b₁
y | -1.5 1.5 | b₂
tên | Đơn vị a = A√(T/2)
tròn | 0,0,1
điểm | 0,1 s₁; -1,0 s₂; 0,-1 s₃
```

### d) Không gian tín hiệu

$$S=\{a_1b_1(t)+a_2b_2(t)\mid a_1,a_2\in\mathbb R\}$$

Đó là tập mọi sóng mang tần số $f_0$ trên $[0,T]$ với biên độ và pha bất kỳ.

### e) Năng lượng

- Ba điểm cùng cách gốc $a$ nên $E_{s_i}=a^2=\dfrac{A^2T}2$. Với các ký hiệu đồng xác suất: $E_s=\dfrac{A^2T}2$.
- $E_b=\dfrac{E_s}{\log_2m}=\dfrac{A^2T}{2\log_23}\approx0{,}315A^2T$.

**Lưu ý:** $m=3$ không phải lũy thừa của 2 nên $\log_23\approx1{,}585$ không nguyên. Cứ để dạng $\log_23$ là đúng theo định nghĩa.

## q-ce-exam-ck20241-9d7bc8

1. $Y=X+c$ là phép dời, có hàm ngược $x=y-c$ và $\left|\dfrac{dx}{dy}\right|=1$.
2. Vì vậy $f_Y(y)=f_X(y-c)$. Thay vào mật độ Gauss:

$$f_Y(y)=\frac1{\sqrt{2\pi\sigma^2}}\exp\left(-\frac{(y-c-\mu)^2}{2\sigma^2}\right)=\frac1{\sqrt{2\pi\sigma^2}}\exp\left(-\frac{(y-(\mu+c))^2}{2\sigma^2}\right)$$

3. Đây là phân phối Gauss $\mathcal N(\mu+c,\ \sigma^2)$.

**Ý nghĩa:** cộng hằng số chỉ dời đường cong theo trục hoành, độ rộng (phương sai) giữ nguyên. Đây chính là mô hình kênh AWGN: phát $s$, thu $r=s+n$ thì $r\sim\mathcal N(s,\sigma^2)$.

**Lưu ý:** các phương án trong ảnh đề bị che. Khi làm bài, chọn phương án có phần mũ $(y-\mu-c)^2$ và mẫu số $2\sigma^2$ không đổi.

## q-ce-exam-gk20231-d1-04

1. $g(t)=5\sin(2\pi ft+\pi/2)$ là tín hiệu **tuần hoàn**, tồn tại với mọi $t\in(-\infty,\infty)$.
2. Mỗi chu kỳ $T_0$ đóng góp năng lượng $\dfrac{5^2}2T_0>0$. Có vô số chu kỳ nên $E=\int_{-\infty}^\infty g^2(t)dt=\infty$.

**Kết luận:** năng lượng vô hạn. Đây là **tín hiệu công suất** với $P=\dfrac{A^2}2=\dfrac{25}2=12{,}5$ W. Pha $\pi/2$ không ảnh hưởng gì.

> **Bẫy của đề:** hỏi "năng lượng" của sóng sin thì đáp án là $\infty$, không phải $A^2/2$. $A^2/2$ là công suất.

## q-ce-exam-gk20231-d1-06

**Hướng làm:** tìm $y(t)=x(at+b)$ bằng cách ghép các mốc tương ứng của hai đồ thị.

1. Đỉnh (giá trị 1): $x$ đạt tại $t=0$, $y$ đạt tại $t=\frac13$. Suy ra $\frac a3+b=0$.
2. Chân (giá trị 0): $x$ về 0 tại $t=3$, $y$ bằng 0 tại $t=-\frac23$. Suy ra $-\frac{2a}3+b=3$.
3. Trừ hai phương trình: $a=-3$, từ đó $b=1$.

Vậy $y(t)=x(1-3t)$.

**Kiểm tra:** $y(\frac13)=x(0)=1$; $y(-\frac23)=x(3)=0$; $y(0)=x(1)=\frac23$, nằm đúng trên đoạn tăng.

**Đọc ý nghĩa:** hệ số âm là lật trục thời gian (đang giảm thành tăng), trị tuyệt đối 3 là nén 3 lần (độ rộng từ 3 còn 1).

## q-ce-exam-gk20231-d1-07

**Tính chất:** xung chữ nhật chập với chính nó cho xung tam giác. Giá trị lớn nhất đạt khi hai xung chồng khít nhau.

1. Biên độ $A=2$, độ rộng $W=3-\frac12=2{,}5$.
2. Khi chồng khít: $y_{max}=\int A\cdot A\,d\tau=A^2W=4\cdot2{,}5=10$.
3. Vị trí đỉnh: $t=\frac12+3=3{,}5$ (tổng của mốc đầu và mốc cuối).

**Toàn bộ $y(t)$:** tam giác có chân tại $t=1$ và $t=6$, đỉnh 10 tại $t=3{,}5$.

## q-ce-exam-gk20231-d1-08

Khoảng cách Hamming là **số vị trí mà hai chuỗi khác nhau**. Tính bằng XOR rồi đếm bit 1:

$$110101\oplus110101=000000\Rightarrow d_H=0$$

Hai chuỗi giống hệt nhau nên khoảng cách bằng 0. (Hai chuỗi lấy đúng theo chữ đọc được trong ảnh đề.)

## q-ce-exam-gk20231-d1-09

Chùm có $m=8$ tín hiệu. Gán nhãn nhị phân là ánh xạ 1–1 giữa chùm và không gian Hamming $H_k$ (có $2^k$ véc-tơ), nên phải có $2^k=m$.

$$k=\log_28=3\text{ bit}$$

Mỗi dạng sóng ứng với một nhãn 3 bit, từ 000 đến 111.

## q-ce-exam-gk20231-d1-tl

**Dạng bài:** chùm 4-PAM băng cơ sở, tính tới mật độ phổ công suất (PSD).

### a) Dạng véc-tơ

- Cơ sở: $b_1(t)=\dfrac1{\sqrt T}P_T(t)$, vì $\int_0^T\frac1Tdt=1$. Mọi tín hiệu đều tỉ lệ với $P_T(t)$ nên không gian **một chiều**.
- $P_T(t)=\sqrt T\,b_1(t)$, do đó:

$$s_1=(3\sqrt T),\quad s_2=(\sqrt T),\quad s_3=(-\sqrt T),\quad s_4=(-3\sqrt T)$$

### b) Kỳ vọng và phương sai của $a[n]$

Viết $s(t)=\sum_na[n]\,p(t-nT)$ với $p(t)=P_T(t)$, $a[n]\in\{+3,+1,-1,-3\}$ đồng xác suất $\frac14$.

- $\mu_a=\dfrac{3+1-1-3}4=0$
- $\sigma_a^2=E\{a^2\}-\mu_a^2=\dfrac{9+1+1+9}4=5$

### c) Mật độ phổ công suất

1. Biến đổi Fourier của xung: $P(f)=T\,\mathrm{sinc}(fT)\,e^{-j\pi fT}$ nên $|P(f)|^2=T^2\mathrm{sinc}^2(fT)$.
2. Vì $\mu_a=0$ và các ký hiệu độc lập:

$$G(f)=\frac{\sigma_a^2|P(f)|^2}T=5T\,\mathrm{sinc}^2(fT)$$

**Lưu ý:** nếu chọn $p(t)=b_1(t)$ thì $a[n]\in\{\pm\sqrt T,\pm3\sqrt T\}$, $\sigma_a^2=5T$ và $|P(f)|^2=T\mathrm{sinc}^2(fT)$. Kết quả $G(f)$ vẫn như trên.

### d) Vẽ $G(f)$

- Đỉnh $5T$ tại $f=0$.
- Triệt tiêu tại $f=\pm\dfrac1T,\pm\dfrac2T,\ldots$
- Búp chính nằm trong $\left[-\dfrac1T,\dfrac1T\right]$; các búp phụ rộng $\dfrac1T$, thấp dần. Búp phụ đầu tiên chỉ cao khoảng 4,7% đỉnh.
- Đồ thị đối xứng qua trục tung và không âm.

```dothi
cỡ | 600 210
x | -3.5 3.5 | f
y | 0 1.15
vạch x | -3=-3/T -2=-2/T -1=-1/T 1=1/T 2=2/T 3=3/T
vạch y | 1=5T
hàm | -3.5 3.5 | sinc(x)^2
```

## q-ce-exam-gk20231-d2-03

Tín hiệu sin biên độ $A$ có công suất trung bình:

$$P=\frac1{T_0}\int_0^{T_0}A^2\sin^2(2\pi ft+\varphi)\,dt=\frac{A^2}2$$

vì trung bình của $\sin^2$ trên một chu kỳ bằng $\frac12$. Với $A=3$: $P=\dfrac92=4{,}5$ W (chuẩn hóa trên tải 1 Ω).

Tần số $f$ và pha $\pi/4$ không ảnh hưởng. Năng lượng của tín hiệu này là vô hạn.

## q-ce-exam-gk20231-d2-06

Tìm $y(t)=x(at+b)$ bằng cách ghép mốc:

1. Đỉnh: $x(0)=1$ và $y(-1)=1$, suy ra $-a+b=0$.
2. Chân: $x(3)=0$ và $y(\frac12)=0$, suy ra $\frac a2+b=3$.
3. Từ (1) $b=a$; thay vào (2): $\frac32a=3\Rightarrow a=2,\ b=2$.

Vậy $y(t)=x(2t+2)$.

**Kiểm tra:** độ rộng từ 3 còn $1{,}5$, đúng là nén 2 lần. $x(2t+2)=x(2(t+1))$: nén 2 lần rồi dịch **trái 1**.

> **Dễ nhầm:** $x(2t+2)$ dịch 1 chứ không phải 2 nếu nén trước rồi mới dịch.

## q-ce-exam-gk20231-d2-07

1. Xung chữ nhật biên độ $A=3$, độ rộng $W=5-1=4$.
2. Tự chập cho xung tam giác, đỉnh đạt khi hai xung chồng khít: $y_{max}=A^2W=9\cdot4=36$.
3. Đỉnh tại $t=1+5=6$; hai chân tại $t=2$ và $t=10$.

## q-ce-exam-gk20231-d2-08

XOR hai chuỗi rồi đếm số bit 1:

$$110101\oplus111011=001110$$

Có ba bit 1 (các vị trí 3, 4, 5 tính từ trái) nên $d_H=3$.

## q-ce-exam-gk20231-d2-09

Chùm có $m=2$ tín hiệu. Ánh xạ 1–1 với không gian Hamming cần $2^k=m$, nên $k=\log_22=1$ bit: một dạng sóng ứng với bit 0, dạng sóng kia ứng với bit 1.

## q-ce-exam-gk20231-d2-tl

**Điểm đặc biệt:** hai mức $+2$ và $-1$ **không đối xứng** qua 0. Cách làm vẫn như chùm đối cực, nhưng ngưỡng quyết định không phải 0.

Quy ước nhãn: $1\to s_1$, $0\to s_2$; $T=T_b$.

### a) Dạng sóng cho $u_T=10101001$

| Bit | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
|---|---|---|---|---|---|---|---|---|
| Mức | $+2$ | $-1$ | $+2$ | $-1$ | $+2$ | $-1$ | $-1$ | $+2$ |

Mỗi mức giữ trong $T$. Hai bit 0 liền nhau tạo một đoạn $-1$ dài $2T$.

```dothi
cỡ | 600 160
x | 0 9 | t
y | -1.2 2.8
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T 8=8T 9=9T
vạch y | -1=-1 2=2
lưới |
tên | Dạng sóng truyền s(t)
đường | 0,0 0,2 1,2 1,-1 2,-1 2,2 3,2 3,-1 4,-1 4,2 5,2 5,-1 6,-1 6,-1 7,-1 7,2 8,2 8,0
chữ | 0.5,2.55 1; 1.5,2.55 0; 2.5,2.55 1; 3.5,2.55 0; 4.5,2.55 1; 5.5,2.55 0; 6.5,2.55 0; 7.5,2.55 1
```

### b) Bộ lọc phối hợp

Cơ sở $b_1(t)=\dfrac1{\sqrt T}P_T(t)$, do đó $q(t)=b_1(T-t)=\dfrac1{\sqrt T}P_T(t)$.

Dạng véc-tơ: $s_1=(2\sqrt T)$, $s_2=(-\sqrt T)$.

### c) Đầu ra bộ lọc (không tạp âm)

- $x(t)=b_1*q$ là xung tam giác, chân tại 0 và $2T$, đỉnh 1 tại $T$.
- $y(t)=\sum_na[n]\,x(t-nT)$ với $a[n]\in\{2\sqrt T,-\sqrt T\}$.
- Các tam giác kề nhau chồng lên nhau và cộng lại thành **đường gấp khúc** nối các giá trị mẫu. Đồ thị bắt đầu từ 0 tại $t=0$, đi thẳng lên $2\sqrt T$ tại $T$, xuống $-\sqrt T$ tại $2T$, lên $2\sqrt T$ tại $3T$, … Đoạn từ $6T$ đến $7T$ nằm ngang ở $-\sqrt T$ vì hai bit 0 liền nhau.

```dothi
cỡ | 600 170
x | 0 9 | t
y | -1.2 2.4
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T 7=7T 8=8T 9=9T
vạch y | -1=-√T 2=2√T
lưới |
tên | Đầu ra bộ lọc phối hợp, chấm là mẫu
đường | 0,0 1,2 2,-1 3,2 4,-1 5,2 6,-1 7,-1 8,2 9,0
điểm đỏ | 1,2; 2,-1; 3,2; 4,-1; 5,2; 6,-1; 7,-1; 8,2
```

### d) Kiểm chứng tại $t=(n+1)T$

Vì $x(T)=1$ và $x(mT)=0$ với $m\ne1$ nên $y((n+1)T)=a[n]$:

| $t$ | $T$ | $2T$ | $3T$ | $4T$ | $5T$ | $6T$ | $7T$ | $8T$ |
|---|---|---|---|---|---|---|---|---|
| Mẫu | $2\sqrt T$ | $-\sqrt T$ | $2\sqrt T$ | $-\sqrt T$ | $2\sqrt T$ | $-\sqrt T$ | $-\sqrt T$ | $2\sqrt T$ |
| Bit | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 1 |

Trùng khớp chuỗi đã phát. Ngưỡng quyết định là trung điểm $\dfrac{2\sqrt T-\sqrt T}2=\dfrac{\sqrt T}2$.

## q-ce-exam-gk20231-k2-09

1. 2-PAM: $k=1$ nên $R=R_b=10$ kBd.
2. Băng cơ sở, bộ lọc lý tưởng: $B=\dfrac R2=5$ kHz.

**Kiểm tra:** $\eta=\dfrac{10}5=2$ bps/Hz, đúng với $2\log_22$.

## q-ce-exam-gk20231-k2-10

1. Băng cơ sở với RRC: $B=\dfrac R2(1+\alpha)$, suy ra $R=\dfrac{2B}{1+\alpha}$.
2. $R=\dfrac{2\cdot2000}{1{,}35}\approx2963$ Bd.
3. 2-PAM: $k=1$ nên $R_b=R\approx2963$ bps.

So với bộ lọc lý tưởng ($2B=4000$ bps), tốc độ giảm $1{,}35$ lần.

## q-ce-exam-gk20231-k2-12

1. $\dfrac{E_b}{N_0}=\dfrac{5\cdot10^{-6}}{10^{-6}}=5$ (≈ 7 dB).
2. 2-PAM: mỗi ký hiệu mang 1 bit nên **xác suất lỗi ký hiệu bằng xác suất lỗi bit**:

$$P_s=P_b=\frac12\,\mathrm{erfc}\sqrt5$$

3. $\sqrt5=2{,}236$; $\mathrm{erfc}(2{,}236)\approx1{,}57\cdot10^{-3}$, nên $P_s\approx7{,}8\cdot10^{-4}$.

(Hiểu $10^{-6}$ W/Hz trong đề là $N_0$.)

## q-ce-exam-gk20231-k2-14

Không gian M-PAM có $M$ dạng sóng. Gán nhãn nhị phân là ánh xạ 1–1 với các véc-tơ $k$ bit nên $2^k=M$, tức **$k=\log_2M$ bit** cho mỗi dạng sóng.

| | 2-PAM | 4-PAM | 8-PAM | 16-PAM |
|---|---|---|---|---|
| Số bit | 1 | 2 | 3 | 4 |

Hệ quả: $T=kT_b$ và tốc độ ký hiệu $R=R_b/k$.

## q-ce-exam-gk20231-k2-15

1. Đổi Gray sang vị trí: $1100\to1000_2=8$; $1010\to1100_2=12$.
2. Số bước: $12-8=4$. Hai mức kề cách nhau $2\alpha$.
3. Khoảng cách: $4\cdot2\alpha=8\alpha$.

> **Cách đổi:** giữ bit đầu, mỗi bit sau là XOR của bit nhị phân vừa tính với bit Gray tiếp theo.

## q-ce-exam-gk20231-k2-18

1. 8-PAM: $k=3$, $R=\dfrac{16}3\approx5{,}33$ kBd.
2. Băng cơ sở, bộ lọc lý tưởng: $B=\dfrac R2=\dfrac83\approx2{,}67$ kHz.

**Kiểm tra:** $\eta=\dfrac{16}{2{,}67}=6=2\log_28$.

## q-ce-exam-gk20231-k2-19

Công thức m-PAM: $\eta=\dfrac{2\log_2m}{1+\alpha}$.

1. Lý tưởng ($\alpha=0$): $\eta=2\cdot3=6$ bps/Hz.
2. RRC ($\alpha=0{,}5$): $\eta=\dfrac6{1{,}5}=4$ bps/Hz.
3. Tỉ số: $\dfrac64=1{,}5=1+\alpha$.

Bộ lọc lý tưởng có hiệu suất phổ **lớn hơn 1,5 lần**. Tốc độ 8 kbps không ảnh hưởng tới kết quả.

## q-ce-exam-gk20231-k2-20

**Hướng làm:** "hiệu suất" ở đây là hiệu quả năng lượng. So sánh xem 256-PAM cần thêm bao nhiêu $E_b/N_0$ để có cùng tỉ lệ lỗi với 128-PAM.

1. BER của m-PAM quyết định bởi đối số $\dfrac{3k}{m^2-1}\cdot\dfrac{E_b}{N_0}$. Muốn đối số như nhau thì $\dfrac{E_b}{N_0}$ tỉ lệ với $\dfrac{m^2-1}{3k}$.
2. 256-PAM ($k=8$): $\dfrac{65535}{24}\approx2730{,}6$. 128-PAM ($k=7$): $\dfrac{16383}{21}\approx780{,}1$.
3. Tỉ số $\approx3{,}5$, đổi ra dB: $10\lg3{,}5\approx5{,}44$ dB.

256-PAM **kém hơn khoảng 5,4 dB**. Đổi lại nó chở thêm 1 bit mỗi ký hiệu.

> **Quy luật:** gấp đôi số mức PAM thì mất gần 6 dB do $m^2$ tăng 4 lần, bù lại một ít nhờ $k$ tăng.

## q-ce-exam-gk20231-k2-23

1. 128-ASK: $k=\log_2128=7$ bit mỗi ký hiệu.
2. ASK là điều chế **thông dải** nên với bộ lọc lý tưởng $B=R$.
3. $\eta=\dfrac{R_b}B=\dfrac{kR}R=7$ bps/Hz.

> **So sánh:** 128-PAM (băng cơ sở) đạt $2\cdot7=14$ bps/Hz. ASK chỉ bằng một nửa vì nhân sóng mang làm phổ rộng gấp đôi.

## q-ce-exam-gk20231-k2-25

1. Kênh quanh 1 GHz: **thông dải**, RRC cần $B=R(1+\alpha)$.
2. $R=\dfrac B{1+0{,}5}=\dfrac{2B}3$.
3. 2-PSK: $k=1$ nên $R_b=R=\dfrac{2B}3$ bps.

So với bộ lọc lý tưởng ($R_b=B$), mất $\frac13$ tốc độ.

## q-ce-exam-gk20231-k2-26

**Bộ giải điều chế 2-PSK gồm ba bước:** nhân với sóng mang → lọc thông thấp → lấy mẫu và quyết định.

1. Tín hiệu thu (chưa kể nhiễu) $a\,p(t)\cos(2\pi f_0t)$ nhân với $\cos(2\pi f_0t)$ cho:

$$a\,p(t)\cos^2(2\pi f_0t)=\frac a2p(t)+\frac a2p(t)\cos(4\pi f_0t)$$

2. **Bộ lọc thông thấp** loại thành phần tần số $2f_0$, giữ lại phần băng cơ sở. Khi có đáp ứng $p(T-t)$, nó đồng thời là bộ lọc phối hợp, làm SNR lớn nhất tại thời điểm lấy mẫu.
3. **Đầu ra** của nó được lấy mẫu ở cuối mỗi chu kỳ $T$. Mẫu đó chính là thành phần của tín hiệu thu trên cơ sở trực chuẩn, được đưa vào bộ quyết định: dương thì chọn $s_1$, âm thì chọn $s_2$.

## q-ce-exam-gk20231-k2-27

Hai pha liên tiếp của 4-PSK cách nhau $\dfrac{2\pi}4=\dfrac\pi2$. Cộng dần từ $\dfrac\pi5$:

- $s_2$: $\dfrac\pi5+\dfrac\pi2=\dfrac{7\pi}{10}$
- $s_3$: $\dfrac\pi5+\pi=\dfrac{6\pi}5$
- $s_4$: $\dfrac\pi5+\dfrac{3\pi}2=\dfrac{17\pi}{10}$

## q-ce-ontap-III

**Dạng bài giống đề cuối kỳ 20241**, chỉ khác là có hai tín hiệu. Giả thiết $f_0T$ nguyên.

### a) Cơ sở trực chuẩn

- $\int_0^T\sin(2\pi f_0t)\cos(2\pi f_0t)dt=0$ nên hai tín hiệu trực giao, cần **hai** véc-tơ cơ sở.
- $E_{s_1}=\int_0^TA^2\sin^2(2\pi f_0t)dt=\dfrac{A^2T}2$, tương tự $E_{s_2}=\dfrac{A^2T}2$.
- Chuẩn hóa:

$$b_1(t)=\sqrt{\tfrac2T}P_T(t)\sin(2\pi f_0t),\qquad b_2(t)=\sqrt{\tfrac2T}P_T(t)\cos(2\pi f_0t)$$

### b) Dạng véc-tơ

$s_1=\left(A\sqrt{\tfrac T2},\ 0\right)$; $s_2=\left(0,\ -A\sqrt{\tfrac T2}\right)$. Dấu âm của $s_2$ đi vào tọa độ vì ta chọn $b_2$ là $+\cos$.

### c) Vẽ

Trục ngang $b_1$, trục dọc $b_2$. $s_1$ nằm trên nửa dương trục ngang, $s_2$ nằm trên nửa âm trục dọc, cùng cách gốc $A\sqrt{T/2}$.

Khoảng cách: $d=\sqrt{\dfrac{A^2T}2+\dfrac{A^2T}2}=A\sqrt T$.

```dothi
cỡ | 330 300
x | -1.5 1.5 | b₁
y | -1.5 1.5 | b₂
tên | Đơn vị A√(T/2)
đứt | 1,0 0,-1
điểm | 1,0 s₁; 0,-1 s₂
```

### d) Không gian tín hiệu

$S=\{a_1b_1(t)+a_2b_2(t)\mid a_1,a_2\in\mathbb R\}$, hai chiều.

### e) Năng lượng

$E_s=\dfrac{E_{s_1}+E_{s_2}}2=\dfrac{A^2T}2$. Có $m=2$ tín hiệu, mỗi tín hiệu mang $\log_22=1$ bit nên $E_b=E_s=\dfrac{A^2T}2$.

> **Trình tự luôn dùng cho dạng này:** kiểm tra trực giao → tính năng lượng → chuẩn hóa → chiếu → vẽ → $S$ → $E_s,E_b$.

## q-ce-ontap-II

**1. Tính băng thông.** Trước hết $R=\dfrac{R_b}{\log_2m}$, sau đó:

| | Bộ lọc lý tưởng | Bộ lọc RRC |
|---|---|---|
| Băng cơ sở (PAM) | $B=\dfrac R2$ | $B=\dfrac R2(1+\alpha)$ |
| Thông dải (ASK, PSK, QAM) | $B=R$ | $B=R(1+\alpha)$ |

**2. Lợi ích của PAM.** Đơn giản vì không cần sóng mang và chỉ có một chiều; hiệu suất phổ cao, $\eta=2\log_2m$ với bộ lọc lý tưởng.

**3. Bộ lọc phối hợp là gì?** Là bộ lọc có đáp ứng xung $h(t)=b_j(T-t)$, tức véc-tơ cơ sở lật và dịch đi $T$. Nó cho SNR lớn nhất tại thời điểm lấy mẫu trong kênh AWGN.

**4. M-PAM là điều chế gì?** Điều chế biên độ xung, băng cơ sở, một chiều: thông tin nằm ở biên độ của xung.

**5. Nhiễu liên ký hiệu xảy ra ở miền nào?** Miền **thời gian**: đuôi của xung này chồng lên thời điểm lấy mẫu của xung khác. Có thể kiểm tra bằng tiêu chuẩn Nyquist ở cả miền thời gian và miền tần số.

**6. Chu kỳ lấy mẫu Nyquist.** $f_s\ge2f_{max}$ nên $T_s\le\dfrac1{2f_{max}}$.

**7. Vì sao 4-PAM lỗi nhiều hơn 2-PAM?** Với cùng $E_b$, bốn mức phải chen trên cùng một đường thẳng nên gần nhau hơn: $d_{min}^2=\frac85E_b$ so với $4E_b$ của 2-PAM. Khoảng cách nhỏ thì nhiễu dễ đẩy qua biên, cần thêm khoảng 4 dB để đạt cùng BER.

**8. 2-PAM dùng bộ lọc gì?** Phía phát dùng bộ lọc thông thấp lý tưởng (lý thuyết) hoặc RRC (thực tế); phía thu dùng bộ lọc phối hợp với xung phát.
