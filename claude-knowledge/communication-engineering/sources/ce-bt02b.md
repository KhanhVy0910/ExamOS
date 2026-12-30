# (bổ sung) BT_KTTT_20261_02.pdf

- doc_id: `ce-bt02b`
- nguồn: `communication-engineering/exercises/(bổ sung) BT_KTTT_20261_02.pdf`
- loại: exercise-slides
- số trang: 7
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

Nhập môn Kỹ thuật truyền thông
Buổi bài tập 02 – Bổ sung
Th.S Nguyễn Minh Quân
Trường Công nghệ Thông tin và Truyền thông, Đại học Bách khoa Hà Nội
ONE LOVE. ONE FUTURE.


![ce-bt02b trang 1](../assets/ce-bt02b/p0001.webp)


## Trang 2 — Buổi bài tập 02 – Bổ sung
<a id="p2"></a>

Buổi bài tập 02 – Bổ sung
Ôn tập xác suất
SoICT · HUST IT4593 – Buổi bài tập 02 (bổ sung) 2 / 7


![ce-bt02b trang 2](../assets/ce-bt02b/p0002.webp)


## Trang 3 — Bài tập 1
<a id="p3"></a>

Bài tập 1
Xét kênh nhị phân với các xác suất tiên nghiệm P(0) = 0,3, P(1) = 0,7:
P(0) = 0,3 0
P(1) = 0,7 1
0
1
P00
P11
P01
P10
P01 = P(thu 1 | phát 0) = 0,01
P00 = 1 − P01 = 0,99
P10 = P(thu 0 | phát 1) = 0,1
P11 = 1 − P10 = 0,9
1) Xác suất bộ thu nhận được bit 1 là bao nhiêu?
2) Biết đã thu được bit 1, tính xác suất bit phát là 1 và xác suất bit phát là 0.
3) Khi thu được bit 1, ta nên quyết định bit phát là gì? Quyết định đó theo tiêu chuẩn nào ở Chương 5?
SoICT · HUST IT4593 – Buổi bài tập 02 (bổ sung) 3 / 7


![ce-bt02b trang 3](../assets/ce-bt02b/p0003.webp)


## Trang 4 — Bài tập 2
<a id="p4"></a>

Bài tập 2
Cho hai biến ngẫu nhiên Gauss độc lập X1 ∼ N(0, 9) và X2 ∼ N(4, 81). Đặt
X = X1 + X2.
1) Tính kỳ vọng E{X}.
2) Tính phương sai σ^2
X
và moment bậc hai E{X^2}.
3) X có phân phối gì? Tính Pr(X > 10) (dùng hàm Q).
Gợi ý: E{X^2} = σ^2
X
+ (E{X})^2; Pr(X > x) = Q
(
x−µ
σ
)
.
SoICT · HUST IT4593 – Buổi bài tập 02 (bổ sung) 4 / 7


![ce-bt02b trang 4](../assets/ce-bt02b/p0004.webp)


## Trang 5 — Bài tập 3
<a id="p5"></a>

Bài tập 3
Hệ BPSK truyền qua kênh AWGN với Eb/N0 = 7 [dB]. Xác suất lỗi bit của BPSK là
Pb = Q
(√
2Eb
N0
)
, Q(x) =
1
√
2π
∫
∞
x
e^(−t)2/2dt.
1) Tính xác suất lỗi bit Pb.
2) Truyền 1000 bit (các bit lỗi độc lập). Tính xác suất có ít nhất một bit lỗi.
3) Tính xác suất có đúng hai bit lỗi trong 1000 bit.
Gợi ý: số bit lỗi trong n bit có phân phối nhị thức: Pr(k) =
(
n
k
)
P^k
b
(1 − Pb)^(n−k).
SoICT · HUST IT4593 – Buổi bài tập 02 (bổ sung) 5 / 7


![ce-bt02b trang 5](../assets/ce-bt02b/p0005.webp)


## Trang 6 — Bài tập 4
<a id="p6"></a>

Bài tập 4
Nhiễu tại đầu vào bộ thu là tổng của 100 nguồn nhiễu độc lập, mỗi nguồn phân phối đều trên [−0,1; 0,1] [V].
1) Tính kỳ vọng và phương sai của tổng nhiễu.
2) Xấp xỉ phân phối của tổng nhiễu bằng một phân phối Gauss (nêu định lý được dùng).
3) Tính xác suất tổng nhiễu vượt quá 1 [V].
Gợi ý: biến phân phối đều trên [a, b] có phương sai (b − a)^2/12.
SoICT · HUST IT4593 – Buổi bài tập 02 (bổ sung) 6 / 7


![ce-bt02b trang 6](../assets/ce-bt02b/p0006.webp)


## Trang 7 — Bài tập 5
<a id="p7"></a>

Bài tập 5
Cho quá trình ngẫu nhiên X(t) = A cos(2πfc t + Θ), với A là hằng số và Θ phân phối đều trên [0, 2π].
1) Tính trung bình tập hợp (ensemble average) E{X(t)}.
2) Tính trung bình theo thời gian x(t) của một mẫu xn(t) = A cos(2πfc t + θn).
3) Quá trình này có ergodic không? Giải thích vì sao tính chất này quan trọng trong thực tế.
SoICT · HUST IT4593 – Buổi bài tập 02 (bổ sung) 7 / 7


![ce-bt02b trang 7](../assets/ce-bt02b/p0007.webp)
