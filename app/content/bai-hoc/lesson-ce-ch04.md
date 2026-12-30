## Bài tập: công thức cần dùng

| Đại lượng | Công thức |
|---|---|
| Hệ số chiếu | $s_{ij}=\displaystyle\int_0^Ts_i(t)b_j(t)\,dt$ |
| Năng lượng | $E_i=\displaystyle\int_0^Ts_i^2(t)\,dt=\lVert\mathbf s_i\rVert^2$ |
| Năng lượng trung bình | $E_s=\dfrac1m\sum E_i$, $\quad E_b=\dfrac{E_s}k$ |
| Khoảng cách | $d_{ij}=\lVert\mathbf s_i-\mathbf s_j\rVert$ |
| Hai tín hiệu trực giao | $\displaystyle\int_0^Ts_1s_2\,dt=0$ |

**Cơ sở trực chuẩn hay gặp, nên thuộc:**

| Dạng của $s(t)$ | Cơ sở $b(t)$ | Tọa độ của $V\times$ dạng đó |
|---|---|---|
| $P_T(t)$ | $\frac1{\sqrt T}P_T(t)$ | $V\sqrt T$ |
| $P_{T/2}(t)$ | $\sqrt{\frac2T}P_{T/2}(t)$ | $V\sqrt{T/2}$ |
| $P_T(t)\cos(2\pi f_0t)$ | $\sqrt{\frac2T}P_T(t)\cos(2\pi f_0t)$ | $V\sqrt{T/2}$ |
| $P_T(t)\sin(2\pi f_0t)$ | $\sqrt{\frac2T}P_T(t)\sin(2\pi f_0t)$ | $V\sqrt{T/2}$ |

Ba dòng dưới có $\sqrt2$ vì $\cos^2$, $\sin^2$ trung bình bằng $\frac12$, còn $P_{T/2}$ chỉ dài nửa chu kỳ. Điều kiện: $f_0T$ là số nguyên.

## Dạng 1: tìm cơ sở bằng cách nhìn

**Nhận biết:** chùm chỉ gồm các tín hiệu $P_T$, $\cos$, $\sin$. Đây là dạng **hay ra thi nhất**, không cần chạy Gram–Schmidt đầy đủ.

**Cách giải:**

1. Đưa mọi tín hiệu về $\cos(2\pi f_0t)$ và $\sin(2\pi f_0t)$.
2. Có mấy hàm khác nhau thì có bấy nhiêu chiều. Chuẩn hóa theo bảng trên.
3. Đọc tọa độ là hệ số nhân với $\sqrt{T/2}$.
4. Vẽ các điểm.

**Đổi góc hay dùng:**

| Biểu thức | Bằng |
|---|---|
| $\cos(x+\frac\pi2)$ | $-\sin x$ |
| $\cos(x-\frac\pi2)$ | $\sin x$ |
| $\cos(x+\pi)$ | $-\cos x$ |
| $\cos(x+\theta)$ | $\cos\theta\cos x-\sin\theta\sin x$ |

**Ví dụ.** $s_1=AP_T\cos(2\pi f_0t)$, $s_2=AP_T\cos\left(2\pi f_0t+\frac\pi2\right)$, $s_3=-AP_T\cos(2\pi f_0t)$.

- $s_2=-AP_T\sin(2\pi f_0t)$. Chùm có cos và sin nên $d=2$.
- $b_1=\sqrt{\frac2T}P_T\cos(2\pi f_0t)$, $b_2=\sqrt{\frac2T}P_T\sin(2\pi f_0t)$
- Đặt $a=A\sqrt{T/2}$: $\mathbf s_1=(a,0)$, $\mathbf s_2=(0,-a)$, $\mathbf s_3=(-a,0)$

```dothi
cỡ | 300 260
x | -1.6 1.6 | b₁
y | -1.6 1.6 | b₂
vạch x | -1=−a 1=a
vạch y | -1=−a
điểm | 1,0 s₁; 0,-1 s₂; -1,0 s₃
```

**Không gian tín hiệu:** $S=\{a_1b_1(t)+a_2b_2(t)\mid a_1,a_2\in\mathbb R\}$, là một mặt phẳng.

> **Dễ nhầm:** chọn $b_1,b_2$ rồi thì tọa độ phải theo đúng thứ tự và dấu. Chọn $b_2=-\sin$ cũng được, khi đó $\mathbf s_2=(0,a)$.

## Dạng 2: Gram–Schmidt với tín hiệu bậc thang

**Nhận biết:** tín hiệu cho bằng hình, hằng số trên từng đoạn.

**Mẹo lớn:** ghi mỗi tín hiệu thành một dãy số, ví dụ $(2,0)$. Tích phân trở thành **nhân từng ô rồi cộng**, nhân với độ dài đoạn. Bài toán thành Gram–Schmidt của véc-tơ.

**Cách giải:**

1. $b_1=\dfrac{s_1}{\sqrt{E_1}}$.
2. Với tín hiệu tiếp theo: tính hình chiếu lên các $b$ đã có, trừ đi.
3. Phần dư bằng 0 thì bỏ qua. Khác 0 thì chuẩn hóa thành $b$ mới.
4. Lặp đến hết.

**Ví dụ.** Mỗi đoạn dài 1 giây: $s_1=(2,2)$, $s_2=(2,0)$, $s_3=(0,2)$.

```dothi
cỡ | 600 95
tên | s₁
x | 0 2.4 | t
y | 0 2.4
vạch x | 1 2
vạch y | 2
đường | 0,0 0,2 2,2 2,0
---
cỡ | 600 95
tên | s₂
x | 0 2.4 | t
y | 0 2.4
vạch x | 1 2
vạch y | 2
đường | 0,0 0,2 1,2 1,0 2,0
---
cỡ | 600 95
tên | s₃
x | 0 2.4 | t
y | 0 2.4
vạch x | 1 2
vạch y | 2
đường | 0,0 1,0 1,2 2,2 2,0
```

- **$s_1$:** $E_1=4+4=8$, $b_1=\dfrac{(2,2)}{\sqrt8}=\dfrac1{\sqrt2}(1,1)$
- **$s_2$:** chiếu $s_{21}=\dfrac{2}{\sqrt2}=\sqrt2$. Dư $(2,0)-\sqrt2\,b_1=(2,0)-(1,1)=(1,-1)$, năng lượng 2. Vậy $b_2=\dfrac1{\sqrt2}(1,-1)$
- **$s_3$:** $s_{31}=\sqrt2$, $s_{32}=-\sqrt2$. Dư $(0,2)-(1,1)+(1,-1)=(0,0)$. Bỏ qua.

Không gian có $d=2$ chiều:

| Tín hiệu | Véc-tơ | $\lVert\mathbf s\rVert^2$ | $\int s^2dt$ |
|---|---|---|---|
| $s_1$ | $(2\sqrt2,\ 0)$ | 8 | 8 |
| $s_2$ | $(\sqrt2,\ \sqrt2)$ | 4 | 4 |
| $s_3$ | $(\sqrt2,-\sqrt2)$ | 4 | 4 |

> **Luôn làm bước kiểm tra:** hai cột cuối phải bằng nhau. Lệch là sai ở phép chiếu.

## Dạng 3: năng lượng và khoảng cách của chùm

**Cách giải:**

1. Năng lượng mỗi điểm là bình phương khoảng cách tới gốc.
2. Lấy trung bình ra $E_s$, chia $k$ ra $E_b$.
3. $d_{min}$ là khoảng cách ngắn nhất giữa hai điểm bất kỳ.

**Ví dụ.** Chùm $\{(0,0),(2,0),(0,2),(2,2)\}$.

- $E_s=\dfrac{0+4+4+8}4=4$, $E_b=\dfrac42=2$, $d_{min}=2$
- Dời tâm về gốc thành $\{(\pm1,\pm1)\}$: $E_s=2$, $E_b=1$, $d_{min}$ vẫn bằng 2

```dothi
cỡ | 300 250
x | -1.6 2.8 | b₁
y | -1.6 2.8 | b₂
vạch x | -1 1 2
vạch y | -1 1 2
điểm đỏ | 0,0; 2,0; 0,2; 2,2
điểm | 1,1; -1,1; 1,-1; -1,-1
```

Đỏ là chùm ban đầu, xanh là chùm đã dời. Cùng khoảng cách nhưng tốn nửa năng lượng, vì vậy chùm tốt luôn có **tâm ở gốc tọa độ**.

## Dạng 4: chứng minh trực giao với FSK

**Cách giải:** dùng công thức tích thành tổng.
$$\int_0^T\cos(2\pi f_1t)\cos(2\pi f_2t)dt=\frac12\int_0^T\left[\cos2\pi(f_1-f_2)t+\cos2\pi(f_1+f_2)t\right]dt$$

Tích phân của $\cos(2\pi ft)$ trên $[0,T]$ bằng 0 khi $fT$ là số nguyên khác 0. Vậy chỉ cần $(f_1-f_2)T$ và $(f_1+f_2)T$ đều nguyên.

**Ví dụ.** $T=1\ \mu s$, $f_1=2$ MHz, $f_2=3$ MHz: hiệu nhân $T$ bằng $-1$, tổng nhân $T$ bằng 5. Cả hai nguyên nên trực giao.

## Dạng 5: kiểm tra tính ergodic

**Cách giải:** tính hai trung bình rồi so.

1. Trung bình tập hợp: giữ $t$, lấy kỳ vọng theo biến ngẫu nhiên.
2. Trung bình thời gian: giữ một mẫu, lấy trung bình theo $t$.
3. Bằng nhau thì ergodic theo kỳ vọng.

**Ví dụ.** $X(t)=C$ với $C$ là hằng số ngẫu nhiên, bằng $+1$ hoặc $-1$ với xác suất như nhau. Trung bình tập hợp bằng 0, trung bình thời gian bằng $C=\pm1$. Khác nhau nên **không** ergodic.
