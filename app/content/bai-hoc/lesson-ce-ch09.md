## Bài tập: công thức cần dùng

| Việc | Công thức |
|---|---|
| Không ISI, miền thời gian | $x(0)=1$, $x(iT)=0$ với mọi $i\ne0$ |
| Không ISI, miền tần số | $\sum_nX\left(f-\dfrac nT\right)=T$ với mọi $f$ |
| Băng thông tối thiểu, băng cơ sở | $\dfrac1{2T}=\dfrac R2$ |
| Cốt nâng, băng cơ sở | $B=\dfrac R2(1+\alpha)$ |
| Cốt nâng, thông dải | $B=R(1+\alpha)$ |
| Căn cốt nâng | $P(f)=\sqrt{X(f)}$ |

## Dạng 1: kiểm tra ISI ở miền thời gian

**Cách giải:**

1. Tìm $x(t)=p(t)*q(t)$. Dùng bộ lọc phối hợp thì đây là tự tương quan của xung.
2. Đọc giá trị tại $0,\pm T,\pm2T,\dots$ tính từ đỉnh.
3. Chỉ có đỉnh khác 0 thì không ISI.

**Trường hợp 1: xung chữ nhật dài đúng $T$.** $x(t)$ là tam giác, chạm 0 đúng tại $\pm T$. Không ISI.

```dothi
cỡ | 600 140
x | -2.4 2.4 | t
y | 0 1.2 | x(t)
vạch x | -2=−2T -1=−T 1=T 2=2T
vạch y | 1
đường | -2.4,0 -1,0 0,1 1,0 2.4,0
điểm đỏ | 0,1; -1,0; 1,0; -2,0; 2,0
```

**Trường hợp 2: xung dài $2T$ nhưng vẫn phát mỗi $T$.** Tam giác rộng gấp đôi, $x(\pm T)=\frac12$. **Có ISI** từ ký hiệu ngay trước và ngay sau.

```dothi
cỡ | 600 140
x | -2.4 2.4 | t
y | 0 1.2 | x(t)
vạch x | -2=−2T -1=−T 1=T 2=2T
vạch y | 0.5 1
lưới
đường | -2.4,0 -2,0 0,1 2,0 2.4,0
điểm đỏ | 0,1; -1,0.5; 1,0.5; -2,0; 2,0
```

**Tính mẫu thu được khi có ISI:** ký hiệu $+1$ đứng giữa hai ký hiệu $-1$ thì
$$\rho=1\cdot(+1)+\tfrac12(-1)+\tfrac12(-1)=0$$
Mẫu rơi đúng ngưỡng, chỉ cần chút nhiễu là sai.

## Dạng 2: kiểm tra ISI ở miền tần số

**Cách giải:**

1. Vẽ $X(f)$.
2. Vẽ thêm các bản sao dịch $\pm\dfrac1T,\pm\dfrac2T,\dots$
3. Cộng lại. Ra đường **nằm ngang** thì không ISI.

**Ví dụ.** Phổ tam giác từ $-\dfrac1T$ đến $\dfrac1T$: tại mỗi $f$, một cạnh đang giảm cộng một cạnh đang tăng luôn bằng $T$. Không ISI.

```dothi
cỡ | 600 160
x | -2.2 2.2 | f
y | 0 1.3
vạch x | -2=−2/T -1=−1/T 1=1/T 2=2/T
vạch y | 1=T
đường | -1,0 0,1 1,0
đứt | -2,0 -1,1 0,0 1,1 2,0
đỏ | -1.5,1 1.5,1
chữ | 0.95,1.18 tổng nằm ngang
```

**Phổ quá hẹp**, $f_{max}<\dfrac1{2T}$: giữa các bản sao có khoảng trống nên tổng không thể phẳng.

```dothi
cỡ | 600 150
x | -1.8 1.8 | f
y | 0 1.2
vạch x | -1=−1/T -0.35=−fₘₐₓ 0.35=fₘₐₓ 1=1/T
đường | -0.35,0 -0.35,1 0.35,1 0.35,0
đứt | 0.65,0 0.65,1 1.35,1 1.35,0
đứt | -0.65,0 -0.65,1 -1.35,1 -1.35,0
chữ | 0.5,0.55 trống; -0.5,0.55 trống
```

> **Trả lời câu "vì sao $f_{max}\ge1/2T$":** mỗi bản sao rộng $2f_{max}$, đặt cách nhau $1/T$. Muốn phủ kín thì $2f_{max}\ge1/T$.

## Dạng 3: băng thông với bộ lọc cốt nâng

**Cách giải:**

1. Có $R_b$ thì tính $R=\dfrac{R_b}k$.
2. Xem đề là **băng cơ sở** hay **thông dải** để chọn hệ số.
3. Thay $\alpha$.

**Ví dụ.** $R=2$ MHz, $\alpha=0{,}25$.

- Băng cơ sở: $B=\dfrac22\cdot1{,}25=1{,}25$ MHz
- Thông dải: $B=2\cdot1{,}25=2{,}5$ MHz

**Bài ngược.** Băng cơ sở cho $B=0{,}8$ MHz, $R=1$ MHz. $1+\alpha=\dfrac{2\cdot0{,}8}1=1{,}6$ nên $\alpha\le0{,}6$.

| $\alpha$ | Băng thông | Đuôi xung |
|---|---|---|
| 0 | nhỏ nhất, $R/2$ | tắt chậm như $1/t$, rất nhạy lệch đồng bộ |
| 0,5 | gấp 1,5 lần | tắt nhanh |
| 1 | gấp 2 lần | tắt nhanh nhất, như $1/t^3$ |

```dothi
cỡ | 600 200
tên | xung cốt nâng: xanh α = 1, đỏ α = 0
x | -4 4 | t
y | -0.3 1.1
vạch x | -3=−3T -2=−2T -1=−T 1=T 2=2T 3=3T
hàm | -4 4 | sinc(2*x)+0.5*sinc(2*x-1)+0.5*sinc(2*x+1)
hàm đỏ | -4 4 | sinc(x)
```

Cả hai đều bằng 0 tại $\pm T,\pm2T,\dots$ nên đều không ISI, nhưng xung $\alpha=1$ gần như tắt hẳn sau $2T$.

## Dạng 4: vì sao chia thành hai bộ lọc căn cốt nâng

**Cách giải thích đủ ý:**

1. Cả tuyến phải thỏa Nyquist: $P(f)Q(f)=X(f)$ là cốt nâng.
2. Bên thu phải là bộ lọc phối hợp để SNR lớn nhất: $\lvert Q\rvert=\lvert P\rvert$.
3. Hai điều kiện cho $P(f)=Q(f)=\sqrt{X(f)}$.

Một mình RRC **không** thỏa Nyquist, phải qua cả hai bộ lọc mới hết ISI.
