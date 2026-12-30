## Bài tập: công thức cần dùng

| Đại lượng | Công thức |
|---|---|
| Số bit mỗi ký hiệu | $k=\log_2m$ |
| Chu kỳ bit | $T_b=\dfrac1{R_b}$ |
| Chu kỳ ký hiệu | $T=kT_b$ |
| Tốc độ ký hiệu | $R=\dfrac1T=\dfrac{R_b}k$ |
| Tốc độ bit khi số hóa | $R_b=f_s\cdot n\cdot$ số kênh |
| Số véc-tơ trong $H_k$ | $2^k$ |
| Số cặp cách nhau đúng $d$ | $\dfrac{2^k}{2}\dbinom kd$ |
| Ước lượng BER | $\dfrac{\text{số bit sai}}{\text{số bit truyền}}$ |

## Dạng 1: tính k, T, R

**Ví dụ.** Chùm 8 tín hiệu, $R_b=6$ Mbps.

- $k=\log_28=3$ bit
- $T_b=1/6\ \mu s$, $T=3\cdot\dfrac16=0{,}5\ \mu s$
- $R=6/3=2$ triệu ký hiệu/s

**Kiểm tra:** $R\cdot T=2\cdot0{,}5=1$. Đúng.

## Dạng 2: vẽ mã đường truyền

**Cách giải:**

1. Kẻ vạch chia đều, mỗi ô dài $T_b$. Ghi bit lên đầu ô.
2. Với mã RZ hoặc Manchester, kẻ thêm vạch ở giữa ô.
3. Vẽ từng ô theo bảng.

| Mã | Bit 1 | Bit 0 |
|---|---|---|
| NRZ lưỡng cực | $+V$ cả ô | $-V$ cả ô |
| NRZ đơn cực | $+V$ cả ô | 0 cả ô |
| RZ lưỡng cực | $+V$ nửa đầu, rồi 0 | $-V$ nửa đầu, rồi 0 |
| RZ đơn cực | $+V$ nửa đầu, rồi 0 | 0 cả ô |

**Ví dụ.** Chuỗi 1 0 1 1.

```dothi
cỡ | 600 120
tên | NRZ lưỡng cực
x | 0 4 | t
y | -1.2 1.2
vạch x | 1=T 2=2T 3=3T 4=4T
vạch y | 1=V -1=−V
lưới
đường | 0,0 0,1 1,1 1,-1 2,-1 2,1 4,1
chữ | 0.5,1.45 1; 1.5,1.45 0; 2.5,1.45 1; 3.5,1.45 1
---
cỡ | 600 100
tên | NRZ đơn cực
x | 0 4 | t
y | 0 1.2
vạch x | 1=T 2=2T 3=3T 4=4T
vạch y | 1=V
lưới
đường | 0,0 0,1 1,1 1,0 2,0 2,1 4,1
---
cỡ | 600 120
tên | RZ lưỡng cực
x | 0 4 | t
y | -1.2 1.2
vạch x | 1=T 2=2T 3=3T 4=4T
vạch y | 1=V -1=−V
lưới
đường | 0,0 0,1 0.5,1 0.5,0 1,0 1,-1 1.5,-1 1.5,0 2,0 2,1 2.5,1 2.5,0 3,0 3,1 3.5,1 3.5,0 4,0
---
cỡ | 600 100
tên | RZ đơn cực
x | 0 4 | t
y | 0 1.2
vạch x | 1=T 2=2T 3=3T 4=4T
vạch y | 1=V
lưới
đường | 0,0 0,1 0.5,1 0.5,0 2,0 2,1 2.5,1 2.5,0 3,0 3,1 3.5,1 3.5,0 4,0
```

> **Mẹo:** NRZ là *không về 0*, RZ là *có về 0*. Hai bit 1 liền nhau thì NRZ là một vạch dài, RZ là hai xung rời.

## Dạng 3: vẽ dạng sóng của chùm m tín hiệu

**Cách giải:**

1. Tính $k$, chia chuỗi bit thành nhóm $k$ bit từ trái sang.
2. Lập bảng gán nhãn theo đề, đổi mỗi nhóm thành một $s_i$.
3. Mỗi ô nay dài $T=kT_b$. Vẽ $s_i$ vào từng ô.

**Ví dụ.** 4-PAM $\{-3,-1,+1,+3\}$ gán nhãn tự nhiên 00, 01, 10, 11. Chuỗi 01 11 00 10.

| Nhóm | 01 | 11 | 00 | 10 |
|---|---|---|---|---|
| Mức | −1 | +3 | −3 | +1 |

```dothi
cỡ | 600 190
x | 0 4 | t
y | -3.4 3.4 | s(t)
vạch x | 1=T 2=2T 3=3T 4=4T
vạch y | 3 1 -1 -3
lưới
đường | 0,0 0,-1 1,-1 1,3 2,3 2,-3 3,-3 3,1 4,1
chữ | 0.5,0.6 01; 1.5,0.6 11; 2.5,0.6 00; 3.5,1.9 10
```

**Có sóng mang** thì trong mỗi ô vẽ hình sin. Ví dụ 2-PSK với một chu kỳ sóng mang mỗi ô, chuỗi 1 0 0, bit 1 là $+\cos$, bit 0 là $-\cos$:

```dothi
cỡ | 600 150
x | 0 3 | t
y | -1.2 1.2 | s(t)
vạch x | 1=T 2=2T 3=3T
vạch y | 1=V -1=−V
lưới
hàm | 0 1 | cos(2*pi*x)
đường | 1,1 1,-1
hàm | 1 3 | 0-cos(2*pi*x)
chữ | 0.5,1.45 1; 1.5,1.45 0; 2.5,1.45 0
```

Pha nhảy $180°$ tại chỗ đổi bit, còn hai bit 0 liền nhau thì sóng chạy liên tục.

## Dạng 4: khoảng cách Hamming

**Cách giải:** viết hai chuỗi thẳng cột, đếm số cột khác nhau.

```mang
A | 1 *0 1 *1 0 1
B | 1 *1 1 *0 0 1
```

Khác ở 2 cột nên $d_H=2$.

**Đếm số cặp:** trong $H_3$, số cặp cách nhau đúng 2 là $\dfrac{8}2\dbinom32=4\cdot3=12$ cặp.

**Ước lượng BER:** truyền 10 bit sai 2 thì $BER=2/10=0{,}2$.

## Dạng 5: gán nhãn Gray

**Điều kiện:** hai điểm **kề nhau** chỉ khác đúng 1 bit. Với PSK còn phải kiểm cả cặp cuối và đầu.

**Cách tạo nhãn Gray bằng soi gương:**

1. Bắt đầu với 0, 1.
2. Chép lại theo thứ tự ngược.
3. Thêm 0 vào trước nửa đầu, thêm 1 vào trước nửa sau.

| Bước | Dãy nhãn |
|---|---|
| 1 bit | 0, 1 |
| 2 bit | 00, 01, 11, 10 |
| 3 bit | 000, 001, 011, 010, 110, 111, 101, 100 |

**Kiểm tra một cách gán nhãn:** tính $d_H$ của từng cặp kề. Gặp một cặp bằng 2 là không phải Gray. Ví dụ gán tự nhiên 00, 01, 10, 11 thì cặp 01 và 10 có $d_H=2$.

## Dạng 6: tốc độ bit của tín hiệu số hóa

**Ví dụ.** Tiếng nói $f_s=8$ kHz, 8 bit mỗi mẫu, một kênh: $R_b=8000\cdot8=64$ kbps. Nếu thu stereo 16 bit thì $8000\cdot16\cdot2=256$ kbps.

**Dung lượng tệp:** lấy $R_b$ nhân số giây rồi chia 8 để ra byte.
