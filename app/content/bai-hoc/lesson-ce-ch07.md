## Bài tập: công thức cần dùng

| Việc | Công thức |
|---|---|
| Hai tín hiệu cách nhau $d$ | $P_b=\dfrac12\mathrm{erfc}\left(\dfrac d{2\sqrt{N_0}}\right)$ |
| Đối cực, 2-PSK, 2-PAM | $\dfrac12\mathrm{erfc}\sqrt{\dfrac{E_b}{N_0}}$ |
| Trực giao, 2-FSK và đơn cực | $\dfrac12\mathrm{erfc}\sqrt{\dfrac{E_b}{2N_0}}$ |
| 4-PAM Gray | $SER=\dfrac34\mathrm{erfc}\sqrt{\dfrac{2E_b}{5N_0}}$, $\ BER\approx\dfrac{SER}2$ |
| 4-PSK Gray | BER như 2-PSK, $SER=1-(1-BER)^2$ |
| Hàm $Q$ | $Q(x)=\dfrac12\mathrm{erfc}\left(\dfrac x{\sqrt2}\right)$ |
| Công suất | $S=E_bR_b=E_sR$ |
| Hiệu suất phổ | $\eta=\dfrac{R_b}B$, $\ SNR=\dfrac{E_b}{N_0}\eta$ |

**Bảng erfc:**

| $x$ | 0 | 0,5 | 1 | 1,5 | 2 | 2,5 | 3 |
|---|---|---|---|---|---|---|---|
| $\mathrm{erfc}(x)$ | 1 | 0,4795 | 0,1573 | 0,0339 | $4{,}68\cdot10^{-3}$ | $4{,}07\cdot10^{-4}$ | $2{,}2\cdot10^{-5}$ |

**Tra ngược cho 2-PSK, nên thuộc:**

| BER | $10^{-2}$ | $10^{-3}$ | $10^{-4}$ | $10^{-5}$ | $10^{-6}$ |
|---|---|---|---|---|---|
| $x=\sqrt{E_b/N_0}$ | 1,645 | 2,185 | 2,630 | 3,016 | 3,361 |
| $E_b/N_0$ | 4,3 dB | 6,8 dB | 8,4 dB | 9,6 dB | 10,5 dB |

## Dạng 1: tính BER khi biết Eb/N0

**Cách giải:**

1. Đổi dB sang lần.
2. Chọn đúng công thức theo loại chùm.
3. Tính phần trong căn, lấy căn, tra erfc.

**Ví dụ.** $E_b/N_0=6$ dB.

- $10^{0{,}6}\approx3{,}98$
- 2-PSK: $\frac12\mathrm{erfc}\sqrt{3{,}98}=\frac12\mathrm{erfc}(1{,}995)\approx2{,}39\cdot10^{-3}$
- 2-FSK: $\frac12\mathrm{erfc}\sqrt{1{,}99}=\frac12\mathrm{erfc}(1{,}411)\approx2{,}3\cdot10^{-2}$

Cùng năng lượng mà 2-FSK sai nhiều hơn khoảng 10 lần.

## Dạng 2: tìm Eb/N0 để đạt một BER

**Cách giải:** đặt công thức bằng BER, tìm $x$ trong bảng tra ngược, bình phương, rồi đổi ra dB.

**Ví dụ.** Cần $BER=10^{-4}$.

- 2-PSK: $x=2{,}630$, $E_b/N_0=2{,}630^2=6{,}92$ lần, tức 8,4 dB
- Đơn cực: $\dfrac{E_b}{2N_0}=6{,}92$ nên $E_b/N_0=13{,}83$ lần, tức **11,4 dB**, hơn đúng 3 dB

## Dạng 3: lập công thức BER từ dạng sóng

**Đây là dạng tự luận chuẩn.** Đề cho chùm hai tín hiệu và yêu cầu tính SER, BER theo $E_b/N_0$.

**Cách giải:**

1. Tìm cơ sở, viết tọa độ hai tín hiệu.
2. Tính khoảng cách $d$ theo $V$ và $T$.
3. Tính $E_b$ theo $V$ và $T$.
4. Khử $V,T$ để được $d$ theo $E_b$.
5. Thay vào $\dfrac12\mathrm{erfc}\left(\dfrac d{2\sqrt{N_0}}\right)$.

**Ví dụ.** RZ đơn cực $\{VP_{T/2}(t),0\}$.

- Tọa độ: $V\sqrt{T/2}$ và 0, nên $d^2=\dfrac{V^2T}2$
- $E_b=\dfrac12\left(\dfrac{V^2T}2+0\right)=\dfrac{V^2T}4$, vậy $d^2=2E_b$
- $P_b=\dfrac12\mathrm{erfc}\left(\dfrac{\sqrt{2E_b}}{2\sqrt{N_0}}\right)=\dfrac12\mathrm{erfc}\sqrt{\dfrac{E_b}{2N_0}}$

**Nhớ nhanh theo tỉ số $d^2/E_b$:**

| Chùm | $d^2/E_b$ | So với 2-PSK |
|---|---|---|
| Đối cực | 4 | mốc |
| Trực giao, đơn cực | 2 | kém 3 dB |
| 4-PAM | 1,6 | kém 4 dB |

## Dạng 4: SER của m-PAM

**Cách giải:** đếm số phía có thể sai.

```dothi
cỡ | 600 170
x | -5.5 5.5 | ρ
y | 0 1
vạch x | -3=−3A -2 -1=−A 1=A 2 3=3A
hàm | -5.5 5.5 | 0.75*exp(-(x+3)^2/0.7)
hàm | -5.5 5.5 | 0.75*exp(-(x+1)^2/0.7)
hàm | -5.5 5.5 | 0.75*exp(-(x-1)^2/0.7)
hàm | -5.5 5.5 | 0.75*exp(-(x-3)^2/0.7)
đứt | -2,0 -2,1
đứt | 0,0 0,1
đứt | 2,0 2,1
chữ | -3,0.88 00; -1,0.88 01; 1,0.88 11; 3,0.88 10
```

1. Gọi $p=\dfrac12\mathrm{erfc}\left(\dfrac A{\sqrt{N_0}}\right)$ là xác suất nhiễu đẩy qua **một** biên.
2. Hai điểm ngoài sai một phía: mỗi điểm $p$. Hai điểm trong sai hai phía: mỗi điểm $2p$.
3. $SER=\dfrac{p+2p+2p+p}4=\dfrac32p=\dfrac34\mathrm{erfc}\left(\dfrac A{\sqrt{N_0}}\right)$
4. Năng lượng: $E_s=\dfrac{9+1+1+9}4A^2=5A^2$, $E_b=\dfrac52A^2$ nên $A^2=\dfrac25E_b$.
5. $SER=\dfrac34\mathrm{erfc}\sqrt{\dfrac{2E_b}{5N_0}}$, gán Gray thì $BER\approx\dfrac{SER}2$.

**Tổng quát cho m-PAM:** $SER=\dfrac{m-1}m\mathrm{erfc}\left(\dfrac A{\sqrt{N_0}}\right)$.

**Thay số:** $E_b/N_0=10$ dB thì $BER\approx\dfrac38\mathrm{erfc}(2)\approx1{,}75\cdot10^{-3}$.

## Dạng 5: SER của 16-QAM

**Ý tưởng:** 16-QAM là hai 4-PAM vuông góc và độc lập.

1. Tính SER một trục, gọi là $P_1=\dfrac34\mathrm{erfc}\left(\dfrac A{\sqrt{N_0}}\right)$.
2. Đúng khi cả hai trục đều đúng: $SER=1-(1-P_1)^2\approx2P_1$.
3. $E_s=10A^2$, $k=4$ nên $E_b=\dfrac52A^2$, **giống 4-PAM**.
4. Vì vậy BER của 16-QAM bằng BER của 4-PAM, mà tốc độ gấp đôi trên cùng băng thông thông dải.

## Dạng 6: công suất và hiệu suất phổ

**Ví dụ.** $R_b=2$ Mbps, $B=1$ MHz, $N_0=10^{-10}$ W/Hz, cần $E_b/N_0=10$ dB.

- $E_b=10\cdot10^{-10}=10^{-9}$ J
- $S=10^{-9}\cdot2\cdot10^6=2$ mW
- $\eta=2$ bit/s/Hz, $SNR=10\cdot2=20$ lần, tức 13 dB

> **Dễ nhầm:** $E_b/N_0$ và SNR là hai đại lượng khác nhau. Chúng chỉ bằng nhau khi $\eta=1$.
