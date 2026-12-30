## Bài tập: công thức cần dùng

| Đại lượng | Công thức | Đơn vị |
|---|---|---|
| Công suất nhiễu | $N=N_0B$ | W |
| Tỉ số tín hiệu trên nhiễu | $SNR=\dfrac{P}{N_0B}$ | lần |
| Đổi dB sang lần | $SNR=10^{SNR_{dB}/10}$ | |
| Dung lượng Shannon | $C=B\log_2(1+SNR)$ | bit/s |
| Băng thông tối thiểu | $B_{min}=\dfrac{R}{\log_2(1+SNR)}$ | Hz |
| SNR tối thiểu | $SNR_{min}=2^{R/B}-1$ | lần |
| Giới hạn khi $B\to\infty$ | $C_\infty=\dfrac{P}{N_0}\log_2e\approx1{,}44\dfrac P{N_0}$ | bit/s |

**Đổi dB nhanh:**

| dB | 0 | 3 | 5 | 6 | 10 | 15 | 20 | 30 |
|---|---|---|---|---|---|---|---|---|
| Lần | 1 | 2 | 3,16 | 4 | 10 | 31,6 | 100 | 1000 |

Cộng dB là nhân số lần: $13\text{ dB}=10\text{ dB}+3\text{ dB}\to10\cdot2=20$ lần.

**Bấm máy** $\log_2$: $\log_2x=\dfrac{\ln x}{\ln2}$.

## Dạng 1: tính dung lượng kênh

**Nhận biết:** đề cho $B$ và SNR, hoặc $B$, $P$, $N_0$.

**Cách giải:**

1. Đưa SNR về số lần. Cho dB thì đổi, cho $P$ và $N_0$ thì tính $N=N_0B$ rồi chia.
2. Tính $\log_2(1+SNR)$.
3. Nhân với $B$ tính bằng Hz.

**Ví dụ 1.** $B=10$ MHz, $SNR=20$ dB.

- $SNR=10^{20/10}=100$
- $C=10\cdot10^6\cdot\log_2(101)=10^7\cdot6{,}658\approx66{,}6$ Mbps

**Ví dụ 2.** $B=4$ MHz, $P=8$ mW, $N_0=10^{-9}$ W/Hz.

- $N=10^{-9}\cdot4\cdot10^6=4$ mW
- $SNR=8/4=2$
- $C=4\cdot10^6\cdot\log_23\approx6{,}34$ Mbps

> **Dễ nhầm:** thay thẳng 20 dB vào công thức, hoặc lấy $P/N_0$ mà quên nhân $N_0$ với $B$.

## Dạng 2: tìm băng thông hoặc SNR tối thiểu

**Nhận biết:** đề cho tốc độ cần đạt và hỏi "tối thiểu cần bao nhiêu".

**Cách giải:** đặt $C=R$ rồi giải ngược.

**Ví dụ.** Cần $R=100$ Mbps.

- Có $SNR=30$ dB, tìm $B$: $B=\dfrac{100}{\log_2(1001)}=\dfrac{100}{9{,}967}\approx10{,}03$ MHz
- Có $B=20$ MHz, tìm SNR: $SNR=2^{100/20}-1=31$ lần, tức $10\lg31\approx14{,}9$ dB

> **Mẹo:** khi SNR đã cao, thêm 3 dB chỉ thêm khoảng 1 bit/s/Hz. Còn gấp đôi băng thông ở cùng SNR thì gấp đôi tốc độ. Vì vậy băng thông có lợi hơn công suất.

## Dạng 3: dung lượng thay đổi theo băng thông

**Nhận biết:** công suất $P$ và $N_0$ cố định, cho $B$ chạy trong một khoảng hoặc ra vô cùng.

**Điều cần nhớ:** tăng $B$ thì nhiễu cũng tăng theo, nên $C$ vẫn tăng nhưng chậm dần rồi chạm trần.

**Cách giải:**

1. Viết $C(B)=B\log_2\left(1+\dfrac{P}{N_0B}\right)$.
2. Hàm này **đồng biến**, nên trong $[B_{min},B_{max}]$ chọn $B_{max}$.
3. Giới hạn: dùng $\ln(1+x)\approx x$ khi $x$ nhỏ, được $C_\infty=\dfrac P{N_0}\cdot\dfrac1{\ln2}$.

**Ví dụ.** $\dfrac P{N_0}=10^7$ Hz.

| $B$ | $C$ |
|---|---|
| 10 MHz | $10\cdot\log_22=10$ Mbps |
| 100 MHz | $100\cdot\log_2(1{,}1)\approx13{,}75$ Mbps |
| $\infty$ | $1{,}4427\cdot10=14{,}43$ Mbps |

```dothi
cỡ | 600 200
x | 0 60 | B (MHz)
y | 0 16 | C (Mbps)
vạch x | 10 20 30 40 50
vạch y | 5 10 14.43=14,4
lưới
hàm | 0.05 60 | x*ln(1+10/x)/ln(2)
hàm đứt | 0 60 | 14.43
điểm | 10,10
```

Gấp 10 lần băng thông mà dung lượng chỉ tăng 37%.

## Dạng 4: câu tự luận về sơ đồ hệ thống

**Nhận biết:** "vẽ sơ đồ và nêu chức năng từng khối".

**Bên phát:**

```mermaid
flowchart LR
  A[Nguồn tin] --> B[Mã hóa nguồn] --> C[Mã hóa kênh] --> D[Điều chế] --> K((Kênh))
```

**Bên thu:**

```mermaid
flowchart LR
  K((Kênh)) --> E[Giải điều chế] --> F[Giải mã kênh] --> G[Giải mã nguồn] --> H[Nơi nhận]
```

**Cách trình bày đủ ý:** mỗi khối viết một câu "làm gì" và một câu "để làm gì".

| Khối | Làm gì | Để làm gì |
|---|---|---|
| Mã hóa nguồn | Bỏ bit dư thừa | Giảm số bit phải truyền |
| Mã hóa kênh | Thêm bit kiểm tra có quy luật | Phát hiện và sửa lỗi |
| Điều chế | Đổi bit thành dạng sóng | Hợp với kênh truyền |
| Kênh | Suy hao, nhiễu, fading | Nguồn gốc của lỗi |
| Giải điều chế | Đoán lại bit từ dạng sóng | |
| Giải mã kênh | Dùng bit kiểm tra để sửa | |
| Giải mã nguồn | Khôi phục tin ban đầu | |

> **Mẹo nhớ:** khối bên thu là khối bên phát soi gương qua kênh.
