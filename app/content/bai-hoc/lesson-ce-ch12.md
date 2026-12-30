## Bài tập: các mẩu mã hay dùng

Mọi bài mô phỏng đều theo một khung:

```mermaid
flowchart LR
  A[Sinh bit] --> B[Đổi sang ký hiệu] --> C[Cộng nhiễu] --> D[Quyết định] --> E[Đếm lỗi]
```

| Công thức | Mã Python |
|---|---|
| dB sang lần | `g = 10**(dB/10)` |
| Phương sai nhiễu $N_0/2$ | `n = np.sqrt(N0/2)*rng.standard_normal(N)` |
| BER lý thuyết | `0.5*erfc(np.sqrt(g))` |
| Đếm lỗi | `np.mean(b != bh)` |

## Dạng 1: mô phỏng BER của 2-PSK

**Các bước:**

1. Chọn $E_b=1$, suy ra $N_0=1/g$.
2. Bit 1 thành $+1$, bit 0 thành $-1$.
3. Cộng nhiễu, so dấu, đếm lỗi.

```python
import numpy as np
from scipy.special import erfc

rng = np.random.default_rng(1)
N = 1_000_000
for dB in (0, 4, 8):
    g = 10 ** (dB / 10)
    b = rng.integers(0, 2, N)
    s = 2 * b - 1                                   # 0 -> -1, 1 -> +1
    r = s + np.sqrt(1 / g / 2) * rng.standard_normal(N)
    ber = np.mean((r > 0) != b)
    print(dB, ber, 0.5 * erfc(np.sqrt(g)))
```

Hai cột cuối phải gần bằng nhau: khoảng $7{,}9\cdot10^{-2}$, $1{,}25\cdot10^{-2}$ và $1{,}9\cdot10^{-4}$.

> **Dễ nhầm:** dùng $N_0$ thay cho $N_0/2$ làm phương sai. Khi đó đường mô phỏng lệch đúng 3 dB so với lý thuyết.

## Dạng 2: cần bao nhiêu bit?

**Quy tắc:** muốn tin được kết quả, phải đếm được ít nhất khoảng 100 lỗi.

$$N\ge\frac{100}{BER}$$

**Ví dụ.** Đo $BER=10^{-5}$ cần ít nhất $10^7$ bit. Chạy $10^5$ bit thì trung bình chỉ thấy 1 lỗi, con số thu được không có ý nghĩa.

## Dạng 3: mô phỏng m-PSK và m-PAM ở mức véc-tơ

**Các bước khác với 2-PSK:**

1. Mỗi ký hiệu mang $k$ bit nên $E_s=kE_b$.
2. m-PSK có hai chiều, mỗi chiều cộng một nhiễu riêng phương sai $N_0/2$.
3. Quyết định bằng góc gần nhất.
4. Đổi số thứ tự sang Gray bằng `i ^ (i >> 1)`, rồi đếm số bit khác nhau.

```python
import numpy as np
from scipy.special import erfc

rng = np.random.default_rng(1)
m, k, N = 8, 3, 1_000_000
g = 10 ** (10 / 10)                                 # Eb/N0 = 10 dB
i = rng.integers(0, m, N)
s = np.sqrt(k) * np.exp(2j * np.pi * i / m)         # Eb = 1, Es = k
n = np.sqrt(1 / g / 2) * (rng.standard_normal(N) + 1j * rng.standard_normal(N))
j = np.round(np.angle(s + n) / (2 * np.pi / m)).astype(int) % m
sai = (i ^ (i >> 1)) ^ (j ^ (j >> 1))               # các bit khác nhau
ber = sum(((sai >> t) & 1).sum() for t in range(k)) / (N * k)
print(ber, erfc(np.sqrt(k * g) * np.sin(np.pi / m)) / k)
```

## Dạng 4: vẽ biểu đồ mắt

**Các bước:**

1. Sinh ký hiệu $\pm1$, chèn $L-1$ số 0 giữa hai ký hiệu.
2. Chập với xung định dạng.
3. Cắt thành từng đoạn dài $2T$, tức $2L$ mẫu.
4. Vẽ chồng mọi đoạn lên cùng một trục.

**Nhận xét cần viết:** $\alpha$ tăng thì mắt mở ngang hơn, thêm nhiễu thì mắt khép theo chiều dọc.

## Dạng 5: ước lượng phổ

**Các bước:** sinh dạng sóng, gọi `scipy.signal.welch`, vẽ chung với công thức $A^2T\,\mathrm{sinc}^2(fT)$.

**Kiểm tra:** diện tích dưới đường PSD phải bằng công suất trung bình của tín hiệu, với xung $\pm1$ là 1.
