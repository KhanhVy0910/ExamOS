## Bài tập: công thức cần dùng

| Việc | Công thức |
|---|---|
| Độ lợi giữa hai chùm | $G=10\lg\dfrac{(d_{min}^2/E_b)_1}{(d_{min}^2/E_b)_2}$ dB |
| BER tiệm cận | $\dfrac{w_{min}}{2k}\mathrm{erfc}\left(\dfrac{d_{min}}{2\sqrt{N_0}}\right)$ |
| SER tiệm cận | $\dfrac{A_{min}}2\mathrm{erfc}\left(\dfrac{d_{min}}{2\sqrt{N_0}}\right)$ |
| PSD khi $\mu_a=0$ | $G_s(f)=\sigma_a^2\dfrac{\lvert P(f)\rvert^2}T$ |
| Xung $P_T(t)$ | $\lvert P(f)\rvert^2=T^2\mathrm{sinc}^2(fT)$ |
| PSD khi $\mu_a\ne0$ | cộng thêm $\dfrac{\mu_a^2}{T^2}\sum_n\left\lvert P\left(\tfrac nT\right)\right\rvert^2\delta\left(f-\tfrac nT\right)$ |
| Qua sóng mang | $\dfrac14[G_s(f-f_0)+G_s(f+f_0)]$ |
| Qua bộ lọc $H$ | $\lvert H(f)\rvert^2G_s(f)$ |

Trong bảng, $A_{min}$ và $w_{min}$ là giá trị **trung bình** trên các tín hiệu của chùm.

## Dạng 1: so sánh hai chùm

**Cách giải:**

1. Với mỗi chùm tính $d_{min}$ và $E_b$.
2. Lập tỉ số $d_{min}^2/E_b$.
3. Chùm có tỉ số lớn hơn thì tốt hơn. Lấy $10\lg$ của thương ra độ lợi.

**Ví dụ.** 2-PSK so với 4-PAM.

- 2-PSK: $d=2\sqrt{E_b}$, tỉ số 4
- 4-PAM: $d=2A$, $E_b=\frac52A^2$, tỉ số $\dfrac{4}{2{,}5}=1{,}6$
- $G=10\lg\dfrac4{1{,}6}\approx4$ dB. 4-PAM cần thêm 4 dB, đổi lại hiệu suất phổ gấp đôi.

## Dạng 2: xác suất lỗi tiệm cận

**Cách giải:**

1. Vẽ chùm và nhãn, tìm $d_{min}$ theo $E_b$.
2. Với mỗi điểm đếm láng giềng ở khoảng cách $d_{min}$, lấy trung bình ra $A_{min}$.
3. Cộng số bit khác nhau tới các láng giềng đó, lấy trung bình ra $w_{min}$.
4. Thay vào công thức.

**Ví dụ.** 8-PSK, nhãn Gray.

```dothi
cỡ | 340 300
x | -1.5 1.5 | b₁
y | -1.5 1.5 | b₂
tròn | 0,0,1
đỏ | 1,0 0.707,0.707
điểm | 1,0 000; 0.707,0.707 001; 0,1 011; -0.707,0.707 010; -1,0 110; -0.707,-0.707 111; 0,-1 101; 0.707,-0.707 100
```

- $E_s=3E_b$, $d_{min}=2\sqrt{E_s}\sin\dfrac\pi8$ nên $\dfrac{d_{min}^2}4=3E_b\sin^2\dfrac\pi8\approx0{,}439E_b$
- Mỗi điểm có 2 láng giềng, mỗi láng giềng khác 1 bit: $A_{min}=w_{min}=2$
- $BER\approx\dfrac{2}{2\cdot3}\mathrm{erfc}\sqrt{0{,}439\dfrac{E_b}{N_0}}=\dfrac13\mathrm{erfc}\sqrt{0{,}439\dfrac{E_b}{N_0}}$

> **Kiểm nhanh:** không gán Gray thì $w_{min}>A_{min}$, BER cao hơn dù SER không đổi.

## Dạng 3: tính và vẽ mật độ phổ công suất

**Dạng tự luận đã ra thi.** Cho chùm $\{c_iP_T(t)\}$, yêu cầu PSD.

**Cách giải:**

1. Tách $s(t)=\sum a[n]p(t-nT)$, chọn $p(t)=P_T(t)$ và $a[n]\in\{c_i\}$.
2. Tính $\mu_a=\dfrac1m\sum c_i$ và $\sigma_a^2=\dfrac1m\sum c_i^2-\mu_a^2$.
3. $\lvert P(f)\rvert^2=T^2\mathrm{sinc}^2(fT)$.
4. $G_s(f)=\sigma_a^2T\,\mathrm{sinc}^2(fT)$, cộng xung Dirac nếu $\mu_a\ne0$.
5. Vẽ: đỉnh $\sigma_a^2T$ tại 0, bằng 0 tại $\pm\dfrac1T,\pm\dfrac2T,\dots$

**Ví dụ.** Chùm $\{\pm2P_T(t)\}$: $\mu_a=0$, $\sigma_a^2=4$, $G_s(f)=4T\,\mathrm{sinc}^2(fT)$.

```dothi
cỡ | 600 190
x | -3.2 3.2 | f
y | 0 1.1 | G(f)
vạch x | -3=−3/T -2=−2/T -1=−1/T 1=1/T 2=2/T 3=3/T
vạch y | 1=4T
hàm | -3.2 3.2 | sinc(x)^2
```

**Ví dụ có Dirac.** Đơn cực $\{+AP_T,0\}$: $\mu_a=\dfrac A2$, $\sigma_a^2=\dfrac{A^2}4$.
$$G_s(f)=\frac{A^2T}4\mathrm{sinc}^2(fT)+\frac{A^2}4\delta(f)$$

Chỉ còn một xung Dirac tại $f=0$, vì $\mathrm{sinc}(n)=0$ với mọi $n\ne0$.

```dothi
cỡ | 600 190
x | -3.2 3.2 | f
y | 0 1.5 | G(f)
vạch x | -2=−2/T -1=−1/T 1=1/T 2=2/T
hàm | -3.2 3.2 | 0.8*sinc(x)^2
xung | 0,1.4
chữ | 0.62,1.3 A²/4 · δ(f)
```

## Dạng 4: phổ sau khi nhân sóng mang

**Cách giải:** chép phổ băng cơ sở sang hai tâm $+f_0$ và $-f_0$, chia chiều cao cho 4.

```dothi
cỡ | 600 170
x | -7 7 | f
y | 0 1.2 | G(f)
vạch x | -4=−f₀ 4=f₀
hàm | -7 -0.9 | sinc(x+4)^2
hàm | 0.9 7 | sinc(x-4)^2
chữ | 4,1.12 cao bằng 1/4; -4,1.12 cao bằng 1/4
```

Băng thông búp chính: băng cơ sở đếm từ 0 đến $\dfrac1T$, thông dải đếm cả hai bên nên là $\dfrac2T$. Đây là lý do thông dải **tốn gấp đôi** băng thông.

## Dạng 5: phổ của xung sinc

Xung $\mathrm{sinc}(t/T)$ có phổ là **hình chữ nhật** cao $T$, từ $-\dfrac1{2T}$ đến $\dfrac1{2T}$.

```dothi
cỡ | 600 130
x | -1.2 1.2 | f
y | 0 1.2 | P(f)
vạch x | -0.5=−1/2T 0.5=1/2T
vạch y | 1=T
đường | -1.2,0 -0.5,0 -0.5,1 0.5,1 0.5,0 1.2,0
```

> **Quy tắc đối ngẫu:** ngắn ở miền này thì dài ở miền kia. Xung chữ nhật có phổ sinc kéo dài vô hạn, xung sinc có phổ gọn trong một ô.
