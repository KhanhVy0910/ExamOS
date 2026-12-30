## Bài tập: công thức cần dùng

m-PSK luôn là **thông dải**, nên không có hệ số $\frac12$ ở băng thông.

| Đại lượng | Công thức |
|---|---|
| Băng thông | $B=R(1+\alpha)=\dfrac{R_b}k(1+\alpha)$ |
| Hiệu suất phổ | $\eta=\dfrac k{1+\alpha}$ |
| Tốc độ bit lớn nhất | $R_b=\dfrac{kB}{1+\alpha}$ |
| Khoảng cách kề nhau | $d_{min}=2\sqrt{E_s}\sin\dfrac\pi m$ |
| BER, $m=2$ và $4$ | $\dfrac12\mathrm{erfc}\sqrt{\dfrac{E_b}{N_0}}$ |
| BER, $m\ge8$, Gray | $\dfrac1k\mathrm{erfc}\left(\sqrt{\dfrac{kE_b}{N_0}}\sin\dfrac\pi m\right)$ |

| $m$ | $k$ | $\eta$ lý tưởng | Kém 2-PSK |
|---|---|---|---|
| 2 | 1 | 1 | 0 dB |
| 4 | 2 | 2 | 0 dB |
| 8 | 3 | 3 | 3,6 dB |
| 16 | 4 | 4 | 8,2 dB |

## Dạng 1: tốc độ bit lớn nhất

**Ví dụ.** Kênh thông dải $B=6$ kHz.

| | Lý tưởng | $\alpha=0{,}5$ |
|---|---|---|
| 2-PSK | 6 kbps | 4 kbps |
| 8-PSK | 18 kbps | 12 kbps |

> **Dễ nhầm:** tần số sóng mang như 2 GHz **không** vào phép tính, chỉ báo cho biết đây là thông dải.

## Dạng 2: tìm pha của các tín hiệu còn lại

**Cách giải:** cộng liên tiếp $\dfrac{2\pi}m$.

**Ví dụ.** 4-PSK, pha đầu $\dfrac\pi8$. Bước $\dfrac\pi2$: các pha $\dfrac\pi8,\ \dfrac{5\pi}8,\ \dfrac{9\pi}8,\ \dfrac{13\pi}8$.

## Dạng 3: vẽ chòm sao, nhãn Gray và vùng Voronoi

**Cách giải:**

1. Chia đều đường tròn bán kính $\sqrt{E_s}$.
2. Gán nhãn Gray lần lượt theo chiều quay.
3. Biên là các tia chia đôi góc giữa hai điểm kề.

**Ví dụ.** 4-PSK đặt trên hai trục.

```dothi
cỡ | 340 300
x | -1.6 1.6 | b₁
y | -1.6 1.6 | b₂
tròn | 0,0,1
đứt | -1.4,-1.4 1.4,1.4
đứt | -1.4,1.4 1.4,-1.4
điểm | 1,0 00; 0,1 01; -1,0 11; 0,-1 10
điểm đỏ | 0.5,0.9 ρ
```

**Quyết định không cần tính khoảng cách:** điểm $\rho=(0{,}5;\ 0{,}9)$ có $\lvert y\rvert>\lvert x\rvert$ và $y>0$ nên thuộc vùng của $(0,1)$, ra bit 01.

**8-PSK:** góc của từng nhãn.

| Góc | 0° | 45° | 90° | 135° | 180° | 225° | 270° | 315° |
|---|---|---|---|---|---|---|---|---|
| Nhãn | 000 | 001 | 011 | 010 | 110 | 111 | 101 | 100 |

Cặp cuối 100 và 000 cũng chỉ khác 1 bit, vậy vòng tròn khép kín đúng Gray.

## Dạng 4: tính BER

**Ví dụ.** 8-PSK, $E_b/N_0=12$ dB $=15{,}85$ lần.

- $\sqrt{3\cdot15{,}85}\cdot\sin22{,}5°=6{,}896\cdot0{,}3827\approx2{,}639$
- $BER\approx\dfrac13\mathrm{erfc}(2{,}639)\approx6{,}3\cdot10^{-5}$

**SER của 4-PSK:** $BER=10^{-3}$ thì $SER=1-(0{,}999)^2\approx2\cdot10^{-3}$.

## Dạng 5: năng lượng từ dạng sóng

**Ví dụ.** $s(t)=\pm A\,p(t)\cos(2\pi f_0t)$ với $\int p^2dt=1$.
$$E_b=A^2\int p^2(t)\cos^2(2\pi f_0t)dt\approx\frac{A^2}2$$

Vì $\cos^2$ dao động rất nhanh, lấy trung bình bằng $\frac12$.

## Dạng 6: chọn sơ đồ điều chế

**Cách giải:**

1. Loại các sơ đồ không đủ tốc độ: tính $R_b=\eta B$.
2. Trong số còn lại, loại sơ đồ không đủ BER.
3. Chọn sơ đồ có $m$ **nhỏ nhất** còn lại, vì nó chịu nhiễu tốt nhất.

**Ví dụ.** $B=1$ MHz, $\alpha=0{,}25$, cần 1,5 Mbps, có $E_b/N_0=10$ dB, yêu cầu $BER\le10^{-5}$.

| | $R_b$ lớn nhất | Đủ tốc độ? | BER ở 10 dB |
|---|---|---|---|
| 2-PSK | 0,8 Mbps | Không | $3{,}9\cdot10^{-6}$ |
| 4-PSK | 1,6 Mbps | **Có** | $3{,}9\cdot10^{-6}$, **đạt** |
| 8-PSK | 2,4 Mbps | Có | $1{,}0\cdot10^{-3}$, không đạt |

Chọn 4-PSK.

## Dạng 7: vẽ sơ đồ thu phát

**Bộ thu 2-PSK:**

```mermaid
flowchart LR
  A["r(t)"] --> B["× cos 2πf₀t"] --> C["lọc thông thấp"] --> D["lấy mẫu"] --> E["dấu + hay −"] --> F["bit"]
```

**Vai trò bộ lọc thông thấp:** nhân hai cosin ra một thành phần ở tần số 0 và một ở $2f_0$. Bộ lọc giữ phần tần số 0 và bỏ phần $2f_0$.

**4-PSK** là hai nhánh như trên chạy song song: nhánh I nhân $\cos$, nhánh Q nhân $\sin$.
