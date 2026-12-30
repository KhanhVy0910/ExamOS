## Bài tập: công thức cần dùng

| Việc | Công thức |
|---|---|
| Bộ lọc phối hợp | $h(t)=b(T-t)$ |
| Đầu ra lúc lấy mẫu | $y((n+1)T)=$ tọa độ của ký hiệu thứ $n$ |
| Bộ thu tương quan | chọn $\langle\rho,\mathbf s_i\rangle-\dfrac{E_i}2$ **lớn nhất** |
| SNR lớn nhất sau bộ lọc | $\dfrac{2E}{N_0}$ |

## Dạng 1: tìm bộ lọc phối hợp

**Cách giải:** tìm cơ sở $b(t)$, lật ngược theo thời gian rồi dịch phải $T$.

| Cơ sở | Bộ lọc phối hợp |
|---|---|
| $\frac1{\sqrt T}P_T(t)$ | giống hệt, vì xung đối xứng |
| Sóng mang $\cos$, $f_0T$ nguyên | giống hệt |
| Sóng mang $\sin$, $f_0T$ nguyên | đổi dấu |
| Manchester: $+$ rồi $-$ | $-$ rồi $+$ |
| Xung chỉ có ở nửa đầu | chuyển sang nửa sau |

```dothi
cỡ | 600 110
tên | b(t): chỉ có ở nửa đầu
x | 0 1.4 | t
y | 0 1.2
vạch x | 0.5=T/2 1=T
đường | 0,0 0,1 0.5,1 0.5,0 1.4,0
---
cỡ | 600 110
tên | h(t) = b(T−t): chuyển sang nửa sau
x | 0 1.4 | t
y | 0 1.2
vạch x | 0.5=T/2 1=T
đường | 0,0 0.5,0 0.5,1 1,1 1,0 1.4,0
```

## Dạng 2: vẽ dạng sóng và đầu ra bộ lọc phối hợp

**Dạng tự luận ra thi nhiều lần.** Đề cho chùm $\{c_1P_T(t),c_2P_T(t)\}$ và một chuỗi bit.

**Cách giải:**

1. Cơ sở $b_1=\dfrac1{\sqrt T}P_T(t)$, tọa độ của $cP_T(t)$ là $c\sqrt T$.
2. Vẽ $s(t)$ theo từng ô $T$.
3. Bộ lọc phối hợp $h(t)=\dfrac1{\sqrt T}P_T(t)$.
4. Đầu ra bắt đầu từ 0 tại $t=0$. Tại $t=(n+1)T$ nó bằng đúng tọa độ của ký hiệu thứ $n$.
5. **Nối các điểm đó bằng đoạn thẳng**, vì tích phân của hằng số là đường thẳng.
6. Lấy mẫu tại $T,2T,\dots$ rồi so ngưỡng.

**Ví dụ.** $s_1=+P_T$ cho bit 1, $s_2=-P_T$ cho bit 0, chuỗi 1 0 0 1 1.

```dothi
cỡ | 600 130
tên | s(t)
x | 0 6 | t
y | -1.2 1.2
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T
vạch y | 1 -1
lưới
đường | 0,0 0,1 1,1 1,-1 3,-1 3,1 5,1 5,0 6,0
chữ | 0.5,1.5 1; 1.5,1.5 0; 2.5,1.5 0; 3.5,1.5 1; 4.5,1.5 1
---
cỡ | 600 140
tên | đầu ra bộ lọc phối hợp y(t)
x | 0 6 | t
y | -1.2 1.2
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T 6=6T
vạch y | 1=√T -1=−√T
lưới
đường | 0,0 1,1 2,-1 3,-1 4,1 5,1 6,0
điểm đỏ | 1,1; 2,-1; 3,-1; 4,1; 5,1
```

Lấy mẫu tại các điểm đỏ được $+,-,-,+,+$. So với ngưỡng 0 ra lại 1 0 0 1 1.

**Chùm không đối xứng** như $\{+3P_T,-P_T\}$: ngưỡng ở giữa, $\dfrac{3\sqrt T-\sqrt T}2=\sqrt T$.

> **Dễ nhầm:** hai bit giống nhau liền kề thì đầu ra **nằm ngang**, không về 0 giữa chừng.

## Dạng 3: bộ thu tương quan

**Khác với bộ lọc phối hợp thế nào?** Trong mỗi ô, bộ tích phân bắt đầu lại từ 0. Hai bộ thu chỉ giống nhau tại thời điểm lấy mẫu.

```dothi
cỡ | 600 140
tên | đầu ra bộ tương quan, cùng chuỗi 1 0 0 1 1
x | 0 6 | t
y | -1.2 1.2
vạch x | 1=T 2=2T 3=3T 4=4T 5=5T
vạch y | 1=√T -1=−√T
lưới
đường | 0,0 1,1 1,0 2,-1 2,0 3,-1 3,0 4,1 4,0 5,1 5,0
điểm đỏ | 1,1; 2,-1; 3,-1; 4,1; 5,1
```

**Tính thước đo quyết định.** $\mathbf s_1=(2,0)$, $\mathbf s_2=(0,1)$, $\mathbf s_3=(-1,-1)$, thu $\rho=(0{,}6;\ 0{,}9)$.

| | $\langle\rho,\mathbf s_i\rangle$ | $E_i/2$ | Thước đo | Kiểm: $\lVert\rho-\mathbf s_i\rVert^2$ |
|---|---|---|---|---|
| $\mathbf s_1$ | 1,2 | 2 | −0,8 | 2,77 |
| $\mathbf s_2$ | 0,9 | 0,5 | **0,4** | **0,37** |
| $\mathbf s_3$ | −1,5 | 1 | −2,5 | 6,17 |

Chọn $\mathbf s_2$, khớp với cách tính khoảng cách. Nếu quên trừ $E_i/2$ sẽ chọn nhầm $\mathbf s_1$.

## Dạng 4: có sóng mang

Với $s_i(t)=a_iVP_T(t)\cos(2\pi f_0t)$:

- Cơ sở $b_1=\sqrt{\dfrac2T}P_T\cos(2\pi f_0t)$, tọa độ $a_iV\sqrt{T/2}$
- Đầu ra bộ lọc là dao động có biên độ lớn dần, **đạt đỉnh đúng lúc lấy mẫu** $t=T$

```dothi
cỡ | 600 150
tên | đầu ra khi chỉ gửi một ký hiệu, f₀T = 4
x | 0 2 | t
y | -1.2 1.2
vạch x | 1=T 2=2T
hàm | 0 1 | x*cos(8*pi*x)
hàm | 1 2 | (2-x)*cos(8*pi*x)
đứt | 0,0 1,1 2,0
điểm đỏ | 1,1 lấy mẫu
```

Lấy mẫu lệch một chút là biên độ tụt mạnh. Đây là lý do phải đồng bộ sóng mang.

## Dạng 5: vẽ sơ đồ bộ thu

**Bộ thu dùng bộ lọc phối hợp**, $d$ nhánh:

```mermaid
flowchart LR
  R["r(t)"] --> A["b₁(T−t)"] --> C["lấy mẫu t = T"] --> D["Quyết định<br/>điểm gần nhất"]
  R --> B["b₂(T−t)"] --> E["lấy mẫu t = T"] --> D
  D --> F["Đổi nhãn ra bit"]
```

**Bộ thu tương quan**, $m$ nhánh, mỗi nhánh:

```mermaid
flowchart LR
  R["r(t)"] --> A["× sᵢ(t)"] --> B["tích phân 0 → T"] --> C["− Eᵢ/2"] --> D["chọn lớn nhất"]
```

**Chọn loại nào?** So $d$ với $m$. Ví dụ 16-QAM có $d=2$, $m=16$: bộ lọc phối hợp chỉ cần 2 nhánh.
