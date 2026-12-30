## Bài tập: công thức cần dùng

| Việc | Công thức |
|---|---|
| Quyết định ML | chọn $\mathbf s_i$ có $\lVert\rho-\mathbf s_i\rVert^2$ **nhỏ nhất** |
| Đường biên giữa $\mathbf s_i,\mathbf s_j$ | $2(\mathbf s_j-\mathbf s_i)\cdot\mathbf x=\lVert\mathbf s_j\rVert^2-\lVert\mathbf s_i\rVert^2$ |
| Xác suất hậu nghiệm, đồng xác suất | $\Pr(\mathbf s_i\mid\rho)=\dfrac{e^{-\lVert\rho-\mathbf s_i\rVert^2/N_0}}{\sum_je^{-\lVert\rho-\mathbf s_j\rVert^2/N_0}}$ |
| Bayes | $P(A\mid B)=\dfrac{P(B\mid A)P(A)}{P(B)}$ |
| Quyết định MAP | chọn $\lVert\rho-\mathbf s_i\rVert^2-N_0\ln P(\mathbf s_i)$ nhỏ nhất |
| Phương sai nhiễu mỗi chiều | $\sigma^2=\dfrac{N_0}2$ |

## Dạng 1: quyết định ML

**Cách giải:** lập bảng $\lVert\rho-\mathbf s_i\rVert^2$ rồi chọn dòng nhỏ nhất. Không cần lấy căn.

**Ví dụ.** $\mathbf s_1=(0,0)$, $\mathbf s_2=(4,0)$, $\mathbf s_3=(0,2)$, thu được $\rho=(1{,}5;\ 0{,}8)$.

| Tín hiệu | $\lVert\rho-\mathbf s_i\rVert^2$ |
|---|---|
| $\mathbf s_1$ | $2{,}25+0{,}64=\mathbf{2{,}89}$ |
| $\mathbf s_2$ | $6{,}25+0{,}64=6{,}89$ |
| $\mathbf s_3$ | $2{,}25+1{,}44=3{,}69$ |

Quyết định $\mathbf s_1$.

## Dạng 2: vẽ vùng Voronoi

**Cách giải:**

1. Với từng cặp điểm, viết đường trung trực bằng công thức trong bảng.
2. Vẽ các đường, chỉ giữ lại phần thật sự nằm giữa hai điểm gần nhau nhất.
3. Ba đường phải **đồng quy** tại một điểm. Đây là cách tự kiểm tra.

**Ví dụ.** Vẫn ba điểm trên.

- $\mathbf s_1,\mathbf s_2$: $8x=16$ nên $x=2$
- $\mathbf s_1,\mathbf s_3$: $4y=4$ nên $y=1$
- $\mathbf s_2,\mathbf s_3$: $-8x+4y=4-16$ nên $y=2x-3$

Thử điểm $(2,1)$: $2\cdot2-3=1$. Đúng, ba đường gặp nhau tại đây.

```dothi
cỡ | 460 300
x | -1.5 5.5 | b₁
y | -1.5 3.2 | b₂
vạch x | 1 2 3 4
vạch y | 1 2
đường | 2,-1.5 2,1
đường | -1.5,1 2,1
đường | 2,1 3.1,3.2
điểm | 0,0 s₁; 4,0 s₂; 0,2 s₃
điểm đỏ | 1.5,0.8 ρ
```

**Chùm đối xứng thì nhìn ra ngay:** hai điểm $\pm a$ có biên tại 0; bốn điểm $(\pm1,\pm1)$ có biên là hai trục tọa độ; m-PSK có biên là các tia chia đôi góc.

## Dạng 3: xác suất hậu nghiệm trên kênh nhị phân

**Cách giải:**

1. Tính xác suất thu được giá trị đó: cộng qua mọi khả năng phát.
2. Chia phần của bit cần tìm cho tổng.

**Ví dụ.** $P(0)=0{,}4$, $P(1)=0{,}6$. Phát 0 thu 1 với xác suất $0{,}1$; phát 1 thu 0 với xác suất $0{,}2$.

- Thu được 1: $P=0{,}4\cdot0{,}1+0{,}6\cdot0{,}8=0{,}04+0{,}48=0{,}52$
- $P(\text{phát }1\mid\text{thu }1)=\dfrac{0{,}48}{0{,}52}\approx0{,}923$
- Thu được 0: $P=0{,}36+0{,}12=0{,}48$, $P(\text{phát }0\mid\text{thu }0)=\dfrac{0{,}36}{0{,}48}=0{,}75$

**Xác suất lỗi chung:** $0{,}04+0{,}12=0{,}16$.

## Dạng 4: xác suất hậu nghiệm trên kênh AWGN

**Cách giải:**

1. Đổi $E_b/N_0$ từ dB ra lần, gọi là $\gamma$.
2. Với mỗi tín hiệu tính $w_i=e^{-d_i^2\gamma}$, trong đó $d_i$ tính theo đơn vị $\sqrt{E_b}$.
3. Chia mỗi $w_i$ cho tổng.

**Ví dụ.** Chùm $\pm\sqrt{E_b}$, $E_b/N_0=3$ dB nên $\gamma=2$, thu $\rho=0{,}5\sqrt{E_b}$.

| Tín hiệu | $d^2$ | $w=e^{-2d^2}$ | Xác suất |
|---|---|---|---|
| $+1$ | 0,25 | 0,6065 | **0,982** |
| $-1$ | 2,25 | 0,0111 | 0,018 |

## Dạng 5: ngưỡng MAP khi xác suất phát khác nhau

**Ví dụ.** Phát $\pm1$ với $P(+1)=0{,}8$, $N_0=1$.
$$\theta=\frac{N_0}{4A}\ln\frac{P(-A)}{P(+A)}=\frac14\ln\frac{0{,}2}{0{,}8}\approx-0{,}347$$

Thu $\rho>-0{,}347$ thì quyết định $+1$.

```dothi
cỡ | 560 190
x | -3 3 | ρ
y | 0 0.5
vạch x | -1 1
hàm | -3 3 | 0.8*exp(-(x-1)^2)/sqrt(pi)
hàm đỏ | -3 3 | 0.2*exp(-(x+1)^2)/sqrt(pi)
đứt | -0.347,0 -0.347,0.45
chữ | -0.347,0.49 ngưỡng; 1.9,0.38 phát +1; -1.7,0.16 phát −1
```

Tín hiệu hay xảy ra được phần đất rộng hơn, nên ngưỡng dịch về phía tín hiệu **ít** xảy ra.

## Dạng 6: phương sai và định lý giới hạn trung tâm

| Phân phối | Kỳ vọng | Phương sai |
|---|---|---|
| Đều trên $[-a,a]$ | 0 | $a^2/3$ |
| Tổng $n$ biến độc lập giống nhau | $n\mu$ | $n\sigma^2$ |
| Gauss $\mathcal N(0,\sigma^2)$ | 0 | $E\{X^4\}=3\sigma^4$ |

**Ví dụ.** Tổng 48 nguồn nhiễu đều trên $[-0{,}5;0{,}5]$: phương sai mỗi nguồn $\dfrac{0{,}25}3=\dfrac1{12}$, tổng $\dfrac{48}{12}=4$. Xấp xỉ $\mathcal N(0,4)$, độ lệch chuẩn 2.
