## Bài tập: công thức cần dùng

| Đại lượng | Công thức |
|---|---|
| Năng lượng | $E=\displaystyle\int_{-\infty}^{\infty}x^2(t)\,dt$ |
| Công suất, tín hiệu tuần hoàn | $P=\dfrac1{T_0}\displaystyle\int_0^{T_0}x^2(t)\,dt$ |
| Hình sin biên độ $A$ | $P=\dfrac{A^2}2$, với mọi tần số và pha |
| Nhiều hình sin khác tần số | cộng các $\dfrac{A_i^2}2$ |
| Xung chữ nhật cao $A$, dài $T$ | $E=A^2T$ |
| Đoạn thẳng từ $a$ đến $b$, dài $L$ | $E=\dfrac L3(a^2+ab+b^2)$ |
| $Ae^{-at}$ với $t>0$ | $E=\dfrac{A^2}{2a}$ |
| Lấy mẫu | $f_s\ge2f_{max}$ |
| Tần số giả khi lấy mẫu thiếu | $f'=\lvert f-kf_s\rvert$, chọn $k$ để $f'\le f_s/2$ |

## Dạng 1: tín hiệu năng lượng hay công suất

**Cách giải:**

1. Tính $E$. Hữu hạn và khác 0 thì là **tín hiệu năng lượng**, dừng.
2. $E=\infty$ thì tính $P$. Hữu hạn và khác 0 thì là **tín hiệu công suất**.
3. Cả hai đều không thì **không thuộc loại nào**.

**Đoán nhanh trước khi tính:**

| Tín hiệu | Loại |
|---|---|
| Có độ dài hữu hạn, hoặc tắt nhanh về 0 | Năng lượng |
| Tuần hoàn, hằng số | Công suất |
| Tăng mãi như $t$, $e^{t}$ | Không loại nào |

**Ví dụ 1.** $x(t)=4e^{-2t}$ với $t>0$.
$$E=\int_0^\infty16e^{-4t}dt=\frac{16}4=4$$
Hữu hạn nên là tín hiệu năng lượng.

**Ví dụ 2.** $x(t)=6\cos(2\pi ft+\pi/3)$. Tuần hoàn nên $E=\infty$, $P=\dfrac{36}2=18$. Là tín hiệu công suất.

> **Bẫy hay ra:** hỏi *năng lượng* của một hình sin. Đáp án là **vô cùng**, không phải $A^2/2$.

## Dạng 2: tính năng lượng từ đồ thị

**Cách giải:** cắt đồ thị thành các đoạn hằng và đoạn thẳng, tính từng đoạn rồi cộng.

**Ví dụ.** Tín hiệu bằng 2 trên $[0,1)$, rồi giảm thẳng về 0 tại $t=4$.

```dothi
x | -0.5 5 | t
y | 0 2.4 | g(t)
vạch x | 1 4
vạch y | 2
vùng | 0,0 0,2 1,2 4,0
đường | 0,0 0,2 1,2 4,0
```

- Đoạn hằng: $2^2\cdot1=4$
- Đoạn dốc: $\dfrac33(2^2+2\cdot0+0^2)=4$
- Tổng: $E=8$

## Dạng 3: vẽ tín hiệu sau phép biến đổi

**Nhận biết:** cho hình $x(t)$, vẽ $y(t)=x(at+b)$.

**Cách giải bằng điểm mốc, không bao giờ nhầm chiều:**

1. Ghi các điểm mốc $t_{cũ}$ của $x$.
2. Giải $a\,t+b=t_{cũ}$, được $t=\dfrac{t_{cũ}-b}a$.
3. Đặt từng điểm sang vị trí mới, giữ nguyên độ cao, rồi nối lại.

**Ví dụ.** $x(t)$ tăng thẳng từ 0 tại $t=0$ lên 1 tại $t=2$, rồi về 0. Vẽ $x(2t+2)$ và $x(1-t)$.

| Mốc cũ | Độ cao | Với $2t+2$ | Với $1-t$ |
|---|---|---|---|
| 0 | 0 | $\frac{0-2}2=-1$ | $1-0=1$ |
| 2 | 1 | $\frac{2-2}2=0$ | $1-2=-1$ |

```dothi
cỡ | 600 130
tên | x(t)
x | -2 3 | t
y | 0 1.2
vạch x | -1 1 2
vạch y | 1
đường | -2,0 0,0 2,1 2,0 3,0
---
cỡ | 600 130
tên | x(2t+2): nén 2 lần, mốc cuối ở 0
x | -2 3 | t
y | 0 1.2
vạch x | -1 1 2
vạch y | 1
đường | -2,0 -1,0 0,1 0,0 3,0
---
cỡ | 600 130
tên | x(1−t): bị lật ngược
x | -2 3 | t
y | 0 1.2
vạch x | -1 1 2
vạch y | 1
đường | -2,0 -1,0 -1,1 1,0 3,0
```

**Dạng ngược:** cho hai đồ thị, tìm $a$, $b$. Lấy hai mốc tương ứng, giải hệ $a\,t_{mới}+b=t_{cũ}$.

> **Dễ nhầm:** $x(2t+2)$ dịch trái **1** đơn vị chứ không phải 2, vì $2t+2=2(t+1)$.

## Dạng 4: lấy mẫu và chồng phổ

**Cách giải:**

1. Tìm $f_{max}$: trong $\cos(2\pi ft)$, tần số là số đứng sau $2\pi$.
2. Tần số lấy mẫu tối thiểu là $2f_{max}$.
3. Nếu $f_s$ nhỏ hơn, thành phần nào có $f>f_s/2$ sẽ biến thành $f'=\lvert f-f_s\rvert$.

**Ví dụ.** $x(t)=\cos(2\pi\cdot1000t)+\cos(2\pi\cdot5000t)$, $f_s=8$ kHz.

- $f_{max}=5$ kHz nên cần ít nhất 10 kHz. 8 kHz là không đủ.
- 1 kHz: dưới 4 kHz, giữ nguyên.
- 5 kHz: vượt 4 kHz, thành $\lvert5-8\rvert=3$ kHz.

## Dạng 5: tích chập hai xung chữ nhật

**Quy tắc:** hai xung cao $A_1,A_2$, dài $T_1\le T_2$.

- Giá trị lớn nhất: $A_1A_2T_1$, là diện tích chồng nhau khi phủ kín.
- Hai xung bằng nhau thì ra **tam giác**, đỉnh $A^2T$.
- Hai xung khác độ dài thì ra **hình thang**.
- Bắt đầu tại tổng hai mốc đầu, kết thúc tại tổng hai mốc cuối.

**Ví dụ.** $x(t)=2$ trên $[1,4]$, tính $y=x*x$.

- Đỉnh: $2\cdot2\cdot3=12$
- Trải từ $1+1=2$ đến $4+4=8$, đỉnh ở giữa tại $t=5$

```dothi
x | 0 9 | t
y | 0 14 | y(t)
vạch x | 2 5 8
vạch y | 12
lưới
đường | 0,0 2,0 5,12 8,0 9,0
```

## Dạng 6: biến ngẫu nhiên Gauss

| Phép toán | Kết quả |
|---|---|
| $Y=aX+b$ | $\mathcal N(a\mu+b,\ a^2\sigma^2)$ |
| $X_1+X_2$ độc lập | $\mathcal N(\mu_1+\mu_2,\ \sigma_1^2+\sigma_2^2)$ |
| Moment bậc hai | $E\{X^2\}=\sigma^2+\mu^2$ |

**Ví dụ.** $X\sim\mathcal N(1,4)$ thì $Y=3X-2\sim\mathcal N(1,36)$.

> **Dễ nhầm:** cộng hằng số chỉ dời tâm, phương sai giữ nguyên. Khi cộng hai biến thì cộng **phương sai**, không cộng độ lệch chuẩn.
