## q-ce-bt02-1

**Gram–Schmidt cho 1 chiều:** lấy tín hiệu khác 0 đầu tiên chia cho căn năng lượng của nó.

**Chùm (i): $s_1=0,\ s_2=VP_T$**
- $s_1=0$ không tạo được véc-tơ cơ sở nên bỏ qua. $E_{s_2}=\int_0^TV^2dt=V^2T$.
- $b_1(t)=\dfrac{s_2(t)}{V\sqrt T}=\dfrac1{\sqrt T}P_T(t)$.
- Véc-tơ: $s_1=(0)$, $s_2=(V\sqrt T)$. Năng lượng 0 và $V^2T$. Khoảng cách $d=V\sqrt T$.

**Chùm (ii): $s_{1,2}=\pm VP_T$**
- $b_1(t)=\dfrac{s_1(t)}{\sqrt{V^2T}}=\dfrac1{\sqrt T}P_T(t)$.
- $s_2-\langle s_2,b_1\rangle b_1=0$ nên không có thêm chiều.
- Véc-tơ: $s_1=(V\sqrt T)$, $s_2=(-V\sqrt T)$. Năng lượng đều $V^2T$. Khoảng cách $d=2V\sqrt T$.

**Nhận xét:** cùng cơ sở, nhưng chùm đối cực có khoảng cách gấp đôi nên chống nhiễu tốt hơn.

## q-ce-bt02-2

**1)** Năng lượng của $s_1$:

$$E_{s_1}=V^2\int_0^T\cos^2(2\pi f_0t)dt=V^2\left[\frac T2+\frac{\sin(4\pi f_0T)}{8\pi f_0}\right]=\frac{V^2T}2$$

vì $f_0T=n$ nguyên nên $\sin(4\pi n)=0$. Do đó:

$$b_1(t)=\frac{s_1(t)}{V\sqrt{T/2}}=\sqrt{\frac2T}P_T(t)\cos(2\pi f_0t)$$

$s_2=-s_1$ không thêm chiều mới, nên không gian **1 chiều** với $s_1=\left(V\sqrt{T/2}\right)$, $s_2=\left(-V\sqrt{T/2}\right)$.

**2)** Nếu $f_0T$ nguyên thì:
- số hạng $\sin(4\pi f_0T)$ bằng 0, năng lượng đúng bằng $V^2T/2$ và hệ số chuẩn hóa gọn là $\sqrt{2/T}$;
- $\cos$ và $\sin$ cùng tần số trực giao trên $[0,T]$, cần cho PSK và QAM.

## q-ce-bt02-3

**1)** Kiểm tra hai điều kiện:
- *Trực giao:* $\langle b_1,b_2\rangle=\dfrac1T\int_0^T\cos(2\pi f_0t)dt=0$ vì có nguyên số chu kỳ. Đạt.
- *Chuẩn hóa:* $E_{b_2}=\dfrac1T\int_0^T\cos^2(2\pi f_0t)dt=\dfrac12\ne1$. Không đạt.

Vậy hệ **trực giao nhưng chưa trực chuẩn**. Nhân $b_2$ với $\sqrt2$: $b_2=\sqrt{\dfrac2T}P_T(t)\cos(2\pi f_0t)$.

**2)** Không gian $S$ là mọi tổ hợp tuyến tính của cơ sở, $a_1,a_2\in\mathbb R$:

| Cơ sở | $S$ | Ý nghĩa |
|---|---|---|
| (a) | $\left\{\frac{a_1}{\sqrt T}P_T(t)\right\}$ | Mọi xung chữ nhật biên độ bất kỳ (PAM) |
| (b) | $\left\{a_1\sqrt{\frac2T}P_T\cos2\pi f_0t\right\}$ | Mọi sóng cosin biên độ bất kỳ (ASK) |
| (c) | $\{a_1b_1+a_2b_2\}$ | Mọi sóng mang $f_0$ với biên độ và pha bất kỳ (PSK, QAM) |

## q-ce-bt02-4

$T=T_b=0{,}5$ µs, $V=2$ V. Cả hai chùm đều tỉ lệ với $P_T(t)$ nên chung cơ sở $b_1(t)=\dfrac1{\sqrt T}P_T(t)$ và chung không gian $S=\{a_1b_1(t)\mid a_1\in\mathbb R\}$.

| | NRZ lưỡng cực | NRZ đơn cực |
|---|---|---|
| Véc-tơ | $(+V\sqrt T),\ (-V\sqrt T)$ | $(V\sqrt T),\ (0)$ |
| Hình vẽ trên trục $b_1$ | Hai điểm đối xứng qua gốc | Một điểm ở gốc, một điểm bên phải |
| Khoảng cách | $2V\sqrt T$ | $V\sqrt T$ |
| $E_s$ | $\frac{V^2T+V^2T}2=V^2T$ | $\frac{V^2T+0}2=\frac{V^2T}2$ |
| Bằng số | $4\cdot0{,}5=2$ µJ | 1 µJ |

Mỗi ký hiệu mang 1 bit nên $E_b=E_s$.

```dothi
cỡ | 520 104
x | -1.8 1.8 | b₁
y | -1 1
vạch x | -1=-1 1=1
tên | NRZ lưỡng cực, đơn vị V√T
điểm | -1,0 s₂; 1,0 s₁
---
cỡ | 520 104
x | -1.8 1.8 | b₁
y | -1 1
vạch x | 1=1
tên | NRZ đơn cực, đơn vị V√T
điểm | 0,0 s₂; 1,0 s₁
```

**Nhận xét:** đơn cực tiết kiệm một nửa năng lượng, nhưng $d^2$ giảm 4 lần. Tính ở cùng $E_b$, nó kém lưỡng cực 3 dB.

## q-ce-bt02-5

**1)** Xung chỉ tồn tại trong $[0,T/2)$ nên $\int V^2dt=\dfrac{V^2T}2$. Cơ sở:

$$b_1(t)=\sqrt{\frac2T}\,P_{T/2}(t)$$

- RZ lưỡng cực: $\left(V\sqrt{T/2}\right),\ \left(-V\sqrt{T/2}\right)$
- RZ đơn cực: $\left(V\sqrt{T/2}\right),\ (0)$

**2)** Với $V=2$ V, $T=0{,}5$ µs:
- lưỡng cực: $E_s=E_b=\dfrac{V^2T}2=1$ µJ;
- đơn cực: $E_s=E_b=\dfrac{V^2T}4=0{,}5$ µJ.

**3)** $E_b$ của RZ bằng **một nửa** NRZ tương ứng vì xung chỉ phát nửa chu kỳ. Khoảng cách giữa hai điểm cũng giảm $\sqrt2$ lần.

## q-ce-bt02-6

$T_b=0{,}5$ µs nên $T=2T_b=1$ µs.

**1)**

| | 4-PAM | 4-ASK |
|---|---|---|
| Cơ sở | $b_1=\frac1{\sqrt T}P_T(t)$ | $b_1=\sqrt{\frac2T}P_T(t)\cos2\pi f_0t$ |
| Véc-tơ | $s_i=(a_iV\sqrt T)$ | $s_i=(a_iV\sqrt{T/2})$ |
| Khoảng cách kề | $2V\sqrt T$ | $V\sqrt{2T}$ |
| $S$ | $\{a_1b_1(t)\}$ | $\{a_1b_1(t)\}$ |

Cả hai đều một chiều, bốn điểm cách đều và đối xứng qua gốc.

```dothi
cỡ | 520 104
x | -4 4 | b₁
y | -1 1
vạch x | -3=-3 -1=-1 1=1 3=3
tên | 4-PAM, đơn vị V√T
điểm | -3,0 s₄; -1,0 s₃; 1,0 s₂; 3,0 s₁
---
cỡ | 520 104
x | -4 4 | b₁
y | -1 1
vạch x | -2.121=-2,12 -0.707=-0,71 0.707=0,71 2.121=2,12
tên | 4-ASK, cùng đơn vị V√T: các điểm sát nhau hơn
điểm | -2.121,0 s₄; -0.707,0 s₃; 0.707,0 s₂; 2.121,0 s₁
```

**2)** Trung bình của $a_i^2$ là $\dfrac{9+1+1+9}4=5$:
- 4-PAM: $E_s=5V^2T=5$ µJ, $E_b=\dfrac{E_s}2=2{,}5$ µJ;
- 4-ASK: $E_s=5V^2\dfrac T2=2{,}5$ µJ, $E_b=1{,}25$ µJ.

**3)** Sóng mang dao động nên bình phương của nó có trung bình $\overline{\cos^2}=\dfrac12$, trong khi xung chữ nhật giữ mức suốt $T$.

## q-ce-bt02-7

**2-PSK** ($T=T_b$)
- $b_1=\sqrt{\frac2T}P_T\cos2\pi f_0t$; hai điểm $\pm A\sqrt{\dfrac{T_b}2}$.
- $E_s=E_b=\dfrac{A^2T_b}2$; $d_{min}=2A\sqrt{\dfrac{T_b}2}=A\sqrt{2T_b}$.

**4-PSK** ($T=2T_b$)
- Khai triển $\cos(x+\theta_i)=\cos x\cos\theta_i-\sin x\sin\theta_i$, chọn $b_1=\sqrt{\frac2T}P_T\cos2\pi f_0t$ và $b_2=-\sqrt{\frac2T}P_T\sin2\pi f_0t$.
- $s_i=A\sqrt{\dfrac T2}(\cos\theta_i,\sin\theta_i)=A\sqrt{T_b}(\cos\theta_i,\sin\theta_i)$: bốn điểm ở bốn góc phần tư, bán kính $A\sqrt{T_b}$.
- $E_s=A^2T_b$, $E_b=\dfrac{E_s}2=\dfrac{A^2T_b}2$.
- Hai điểm kề lệch 90° nên $d_{min}=\sqrt2\cdot A\sqrt{T_b}=A\sqrt{2T_b}$.

```dothi
cỡ | 520 104
x | -1.4 1.4 | b₁
y | -1 1
vạch x | -0.707=-0,71 0.707=0,71
tên | 2-PSK, đơn vị A√Tb
điểm | -0.707,0 s₂; 0.707,0 s₁
---
cỡ | 330 300
x | -1.4 1.4 | b₁
y | -1.4 1.4 | b₂
tên | 4-PSK, nét đứt là d nhỏ nhất
tròn | 0,0,1
đứt | 0.707,0.707 0.707,-0.707
điểm | 0.707,0.707 s₁; -0.707,0.707 s₂; -0.707,-0.707 s₃; 0.707,-0.707 s₄
```

**3) So sánh:** $E_b$ và $d_{min}$ **bằng nhau**, nên BER như nhau. Nhưng 4-PSK có $T$ dài gấp đôi, chỉ cần **một nửa băng thông**. Đây là lý do QPSK được dùng rộng rãi thay cho BPSK.

## q-ce-bt02-8

**1)** Dùng $\cos a\cos b=\frac12[\cos(a-b)+\cos(a+b)]$:

$$\int_0^Ts_1s_2dt=\frac{V^2}2\int_0^T\left[\cos2\pi(f_2-f_1)t+\cos2\pi(f_1+f_2)t\right]dt$$

$T=1$ µs nên $(f_2-f_1)T=1$ và $(f_1+f_2)T=5$ đều nguyên. Mỗi cosin chạy trọn số chu kỳ nên tích phân bằng 0: $s_1\perp s_2$.

**2)** Trực giao nên cần **hai** véc-tơ cơ sở: $b_i=\sqrt{\frac2T}P_T\cos2\pi f_it$.
- $s_1=\left(V\sqrt{T/2},\,0\right)$, $s_2=\left(0,\,V\sqrt{T/2}\right)$: hai điểm nằm trên hai trục.
- Khoảng cách: $d=\sqrt2\cdot V\sqrt{T/2}=V\sqrt T$.
- $S=\{a_1b_1+a_2b_2\mid a_1,a_2\in\mathbb R\}$.
- $E_s=E_b=\dfrac{V^2T}2=0{,}5$ µJ.

```dothi
cỡ | 330 300
x | -1.5 1.5 | b₁
y | -1.5 1.5 | b₂
vạch x | 1=1
vạch y | 1=1
tên | Đơn vị V√(T/2)
đứt | 1,0 0,1
điểm | 1,0 s₁; 0,1 s₂
```

> **So với 2-PSK:** cùng năng lượng nhưng $d_{2FSK}=V\sqrt T$, $d_{2PSK}=V\sqrt{2T}$. FSK kém 3 dB.

## q-ce-bt02-9

Coi mỗi tín hiệu là véc-tơ 3 thành phần. Ba khoảng đều dài 1 µs nên tích trong tính theo µs là tích vô hướng thông thường.

**1) Gram–Schmidt**

**Bước 1.** $\|s_1\|^2=2$ nên $b_1=\dfrac1{\sqrt2}(1,1,0)$.

**Bước 2.** $\langle s_2,b_1\rangle=\dfrac1{\sqrt2}$. Phần dư: $s_2-\frac12(1,1,0)=\left(-\frac12,\frac12,1\right)$, độ dài $\sqrt{\frac32}$. Vậy $b_2=\dfrac1{\sqrt6}(-1,1,2)$.

**Bước 3.** $\langle s_3,b_1\rangle=\sqrt2$, $\langle s_3,b_2\rangle=\dfrac2{\sqrt6}$. Phần dư: $(1,1,1)-(1,1,0)-\frac13(-1,1,2)=\left(\frac13,-\frac13,\frac13\right)$. Vậy $b_3=\dfrac1{\sqrt3}(1,-1,1)$.

**Bước 4.** $s_4=(1,2,1)=s_1+s_2$ nên phần dư bằng 0, không có $b_4$.

**2) Dạng véc-tơ**

- $s_1=(\sqrt2,\ 0,\ 0)$
- $s_2=\left(\frac1{\sqrt2},\ \sqrt{\frac32},\ 0\right)$
- $s_3=\left(\sqrt2,\ \sqrt{\frac23},\ \frac1{\sqrt3}\right)$
- $s_4=s_1+s_2=\left(\frac3{\sqrt2},\ \sqrt{\frac32},\ 0\right)$

**Kiểm tra bằng năng lượng:** $\|s_3\|^2=2+\frac23+\frac13=3$, đúng bằng $1+1+1$.

**3)** Không gian có **3 chiều**; $s_4=s_1+s_2$ là tín hiệu phụ thuộc tuyến tính.

## q-ce-bt02-10

**1)** Thay tọa độ vào $s(t)=a_1b_1(t)+a_2b_2(t)$:

- $s_1(t)=\sqrt{\frac2T}P_T(t)\left[\cos2\pi f_0t+\sin2\pi f_0t\right]=\dfrac2{\sqrt T}P_T(t)\cos\left(2\pi f_0t-\dfrac\pi4\right)$
- $s_2(t)=\sqrt{\frac2T}P_T(t)\left[-\cos2\pi f_0t+\sin2\pi f_0t\right]=\dfrac2{\sqrt T}P_T(t)\cos\left(2\pi f_0t-\dfrac{3\pi}4\right)$

Hai tín hiệu cùng biên độ, lệch pha 90°.

**2)** $d=\sqrt{(1-(-1))^2+(1-1)^2}=2$.

**3)** Hoán đổi vị trí chỉ là đổi tên. Tập điểm không đổi nên khoảng cách, năng lượng và xác suất lỗi giữ nguyên. Bên thu phải dùng đúng cách gán nhãn mới, nếu không mọi bit sẽ bị đảo.

## q-ce-bt02-11

**1)** Tám điểm nằm trên lưới 4 cột × 2 hàng: hoành độ $-3,-1,1,3$; tung độ $-1,1$.

```dothi
cỡ | 440 240
x | -4 4 | b₁
y | -2 2 | b₂
vạch x | -3=-3 -1=-1 1=1 3=3
vạch y | -1=-1 1=1
điểm | -3,-1; -3,1; -1,-1; -1,1; 1,-1; 1,1; 3,-1; 3,1
```

**2)** Năng lượng mỗi điểm là $x^2+y^2$:
- bốn điểm $(\pm1,\pm1)$: 2;
- bốn điểm $(\pm3,\pm1)$: 10.

$E_s=\dfrac{4\cdot2+4\cdot10}8=6$. $k=\log_28=3$ nên $E_b=\dfrac63=2$.

**3)** **8-QAM chữ nhật**. Không phải 8-PAM vì có hai chiều; không phải 8-PSK vì các điểm không cùng nằm trên một đường tròn.

## q-ce-bt02-12

**1)** $E_s=\dfrac{2+2}2=2$. Hai tín hiệu nên mỗi ký hiệu mang 1 bit: $E_b=2$.

**2)** Từ $d^2=E_{s_1}+E_{s_2}-2\langle s_1,s_2\rangle$: $4=2+2-2\langle s_1,s_2\rangle$ nên $\langle s_1,s_2\rangle=0$: **trực giao**.

(Nếu là đối cực thì $\langle s_1,s_2\rangle=-2$ và $d=2\sqrt2$.)

**3)** Bộ thu chọn điểm gần điểm thu nhất, nên chỉ sai khi nhiễu đẩy điểm thu qua đường biên, cách mỗi tín hiệu $\frac d2$:

$$P(e)=\frac12\,\mathrm{erfc}\left(\frac d{2\sqrt{N_0}}\right)$$

$d$ càng lớn thì xác suất này càng nhỏ, và giảm rất nhanh.

## q-ce-bt02-13

| Sơ đồ | Tọa độ khi $d_{min}=2$ | $E_s$ | $k$ | $E_b$ |
|---|---|---|---|---|
| 2-PSK | $(\pm1)$ | 1 | 1 | **1** |
| 4-PSK | $(\pm\sqrt2,0),\ (0,\pm\sqrt2)$ | 2 | 2 | **1** |
| 4-QAM | $(\pm1,\pm1)$ | 2 | 2 | **1** |

Cách tìm bán kính 4-PSK: hai điểm kề lệch 90° nên $d_{min}=r\sqrt2=2$, suy ra $r=\sqrt2$.

```dothi
cỡ | 520 104
x | -2 2 | b₁
y | -1 1
vạch x | -1=-1 1=1
tên | 2-PSK
điểm | -1,0; 1,0
---
cỡ | 330 300
x | -2 2 | b₁
y | -2 2 | b₂
vạch x | -1.414=-√2 1.414=√2
tên | 4-PSK, nét đứt dài 2
đứt | 1.414,0 0,1.414
điểm | 1.414,0; -1.414,0; 0,1.414; 0,-1.414
---
cỡ | 330 300
x | -2 2 | b₁
y | -2 2 | b₂
vạch x | -1=-1 1=1
vạch y | -1=-1 1=1
tên | 4-QAM, nét đứt dài 2
đứt | 1,1 1,-1
điểm | 1,1; 1,-1; -1,1; -1,-1
```

**Nhận xét:** ba sơ đồ có hiệu quả năng lượng **như nhau**. 4-QAM chính là 4-PSK quay 45°. Nhưng 4-PSK và 4-QAM mang 2 bit mỗi ký hiệu nên hiệu suất phổ gấp đôi 2-PSK.

## q-ce-bt02-MP

**Ý tưởng:** phát 2-ASK, chiếu tín hiệu thu lên $b_1$, so với ngưỡng nằm giữa hai điểm. Mã do ExamOS viết và đã chạy thử.

```python
import numpy as np
from math import erfc, sqrt
rng = np.random.default_rng(1)
Tb, f0, V, sps = 1.0, 4, 1.0, 64          # f0*Tb nguyên
dt = Tb / sps
t = np.arange(sps) * dt
b1 = np.sqrt(2 / Tb) * np.cos(2 * np.pi * f0 * t)   # cơ sở trực chuẩn
nbit = 20000
bit = rng.integers(0, 2, nbit)             # 1 -> s1, 0 -> s2 = 0
s = np.outer(bit, V * np.cos(2 * np.pi * f0 * t))   # mỗi hàng là một ký hiệu

print("kiểm tra năng lượng b1:", np.sum(b1**2) * dt)
th = V * sqrt(Tb / 2) / 2                  # ngưỡng: trung điểm hai tín hiệu
rho = s @ b1 * dt                          # không nhiễu
print("mẫu không nhiễu:", np.round(np.unique(np.round(rho, 6)), 4),
      " lỗi:", np.sum((rho > th) != bit))

Eb = V**2 * Tb / 4
for dB in [4, 8, 10]:
    N0 = Eb / 10**(dB / 10)
    r = s + np.sqrt(N0 / 2 / dt) * rng.standard_normal(s.shape)
    ber = np.mean((r @ b1 * dt > th) != bit)
    print(dB, "dB  BER =", ber, " lý thuyết", 0.5 * erfc(sqrt(Eb / (2 * N0))))
```

**Giải thích:**
1. Dạng sóng: bit 1 là một đoạn cosin, bit 0 là khoảng lặng.
2. Không nhiễu, phép chiếu cho đúng hai giá trị $V\sqrt{T_b/2}\approx0{,}7071$ và 0, không có lỗi.
3. Có AWGN, dạng sóng thu bị méo và đoạn lặng cũng dao động, nhưng phép chiếu lấy trung bình cả chu kỳ nên phần lớn bit vẫn đúng. BER bám theo $\dfrac12\mathrm{erfc}\sqrt{\dfrac{E_b}{2N_0}}$.

**Chú ý khi mô phỏng:** nhiễu có mật độ phổ $N_0/2$ thì phương sai mỗi mẫu là $\dfrac{N_0}{2\,dt}$, không phải $\dfrac{N_0}2$.

## q-ce-bt02-VN

Mã do ExamOS viết và đã chạy thử; khi nộp cần thêm hình và nhận xét của bạn.

```python
import numpy as np

def gram_schmidt(S, dt, eps=1e-9):
    B = []
    for s in S:
        r = s - sum((np.sum(s * b) * dt) * b for b in B)   # bỏ phần đã có
        E = np.sum(r**2) * dt
        if E > eps:                                        # còn dư thì thêm chiều
            B.append(r / np.sqrt(E))
    B = np.array(B)
    return B, S @ B.T * dt                                 # cơ sở, tọa độ

# 1) Tín hiệu của Bài 9, mỗi khoảng 1 µs lấy 100 mẫu
S = np.repeat(np.array([[1,1,0],[0,1,1],[1,1,1],[1,2,1]], float), 100, axis=1)
dt = 0.01
B, vec = gram_schmidt(S, dt)
print("số chiều:", len(B)); print(np.round(vec, 4))
print("E từ dạng sóng:", np.sum(S**2, axis=1) * dt)
print("E từ véc-tơ:   ", np.round(np.sum(vec**2, axis=1), 6))

# 2) Chùm 8 điểm của Bài 11
M = np.array([(x, y) for x in (-3, -1, 1, 3) for y in (-1, 1)])
Es = np.mean(np.sum(M**2, axis=1)); print("Es =", Es, " Eb =", Es / 3)

# 3) Ước lượng tham số Gauss
sigma2 = 2.0
x = np.sqrt(sigma2) * np.random.default_rng(1).standard_normal(10**5)
print("mean =", x.mean(), " var =", x.var())
```

**Kết quả cần thấy:**
1. Số chiều bằng 3; tọa độ khớp Bài 9; năng lượng tính theo hai cách đều là 2, 2, 3, 6.
2. $E_s=6$, $E_b=2$, khớp kết quả giải tích.
3. Kỳ vọng gần 0, phương sai gần $\sigma^2$; sai số cỡ $\dfrac1{\sqrt N}$.

Hình của câu 2:

```dothi
cỡ | 440 240
x | -4 4 | b₁
y | -2 2 | b₂
vạch x | -3=-3 -1=-1 1=1 3=3
vạch y | -1=-1 1=1
điểm | -3,-1; -3,1; -1,-1; -1,1; 1,-1; 1,1; 3,-1; 3,1
```

## q-ce-bt02b-1

**1) Xác suất toàn phần** (thu 1 có thể đến từ phát 0 bị lỗi hoặc phát 1 đúng):

$$P(\text{thu }1)=P(0)P_{01}+P(1)P_{11}=0{,}3\cdot0{,}01+0{,}7\cdot0{,}9=0{,}633$$

**2) Bayes:**
- $P(\text{phát }1\mid\text{thu }1)=\dfrac{0{,}7\cdot0{,}9}{0{,}633}=\dfrac{0{,}63}{0{,}633}\approx0{,}9953$
- $P(\text{phát }0\mid\text{thu }1)=\dfrac{0{,}003}{0{,}633}\approx0{,}0047$

Hai kết quả cộng lại bằng 1.

**3)** Quyết định bit phát là **1**, vì có xác suất hậu nghiệm lớn nhất: đó là tiêu chuẩn **MAP**. Nếu dùng ML thì so $P_{11}=0{,}9$ với $P_{01}=0{,}01$, ở đây cũng cho bit 1.

## q-ce-bt02b-2

**1)** Kỳ vọng cộng được: $E\{X\}=0+4=4$.

**2)** Hai biến độc lập nên phương sai cộng được: $\sigma_X^2=9+81=90$. Moment bậc hai: $E\{X^2\}=\sigma_X^2+(E\{X\})^2=90+16=106$.

**3)** Tổng hai biến Gauss độc lập vẫn là Gauss: $X\sim\mathcal N(4,90)$.

$$\Pr(X>10)=Q\left(\frac{10-4}{\sqrt{90}}\right)=Q(0{,}632)\approx0{,}264$$

> **Dễ nhầm:** $\mathcal N(4,81)$ có tham số thứ hai là **phương sai**, độ lệch chuẩn là 9. Cộng phương sai, không cộng độ lệch chuẩn.

## q-ce-bt02b-3

**1)** $\dfrac{E_b}{N_0}=10^{0{,}7}=5{,}01$. $P_b=Q\left(\sqrt{2\cdot5{,}01}\right)=Q(3{,}166)\approx7{,}73\cdot10^{-4}$.

**2)** Tính qua biến cố đối "không bit nào lỗi":

$$1-(1-P_b)^{1000}=1-e^{-0{,}773}\approx0{,}538$$

**3)** Phân phối nhị thức với $k=2$:

$$\binom{1000}2P_b^2(1-P_b)^{998}=499500\cdot(7{,}73\cdot10^{-4})^2\cdot0{,}462\approx0{,}138$$

**Nhận xét:** trung bình chỉ $1000\cdot P_b\approx0{,}77$ bit lỗi, nhưng khả năng gói 1000 bit có lỗi đã quá một nửa. Vì vậy cần mã sửa lỗi.

## q-ce-bt02b-4

**1)** Mỗi nguồn phân phối đều trên $[-0{,}1;0{,}1]$: kỳ vọng 0, phương sai $\dfrac{(0{,}2)^2}{12}=\dfrac1{300}$. Cộng 100 nguồn độc lập: kỳ vọng 0, phương sai $\dfrac{100}{300}=\dfrac13$ V².

**2)** **Định lý giới hạn trung tâm:** tổng của nhiều biến độc lập xấp xỉ Gauss, bất kể từng biến có phân phối gì. Vậy tổng nhiễu xấp xỉ $\mathcal N\left(0,\dfrac13\right)$.

**3)** $\sigma=\sqrt{1/3}=0{,}577$ V. $\Pr(N>1)=Q\left(\dfrac1{0{,}577}\right)=Q(1{,}732)\approx0{,}042$.

Nếu hiểu "vượt quá" là theo độ lớn $|N|>1$ thì gấp đôi, khoảng 0,083.

## q-ce-bt02b-5

**1) Trung bình tập hợp** (cố định $t$, lấy trung bình theo $\Theta$):

$$E\{X(t)\}=\frac A{2\pi}\int_0^{2\pi}\cos(2\pi f_ct+\theta)d\theta=0$$

vì tích phân của cosin trên trọn một vòng bằng 0.

**2) Trung bình thời gian** (cố định $\theta_n$, lấy trung bình theo $t$): cosin dao động đều quanh 0 nên $\overline{x(t)}=0$.

**3)** Hai trung bình bằng nhau nên quá trình **ergodic về giá trị trung bình**. Hàm tự tương quan tính theo hai cách cũng cùng bằng $\dfrac{A^2}2\cos(2\pi f_c\tau)$.

**Vì sao quan trọng:** thực tế ta chỉ đo được **một** mẫu tín hiệu theo thời gian, không thể đo vô số bản sao. Nhờ tính ergodic, một mẫu đủ dài là đủ để ước lượng kỳ vọng, công suất, tự tương quan của cả quá trình.
