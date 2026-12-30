# BT05_KTTT_20261.pdf

- doc_id: `ce-bt05`
- nguồn: `communication-engineering/exercises/BT05_KTTT_20261.pdf`
- loại: exercise-slides
- số trang: 14
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

Nhập môn Kỹ thuật truyền thông
Buổi bài tập 05
Th.S Nguyễn Minh Quân
Trường Công nghệ Thông tin và Truyền thông, Đại học Bách khoa Hà Nội
ONE LOVE. ONE FUTURE.


![ce-bt05 trang 1](../assets/ce-bt05/p0001.webp)


## Trang 2 — Buổi bài tập 05
<a id="p2"></a>

Buổi bài tập 05
Chương 10: Điều chế biên độ xung (PAM)
Chương 11: Điều chế khóa dịch pha (PSK)
Phần I (Bài 1–5): PAM: tốc độ bit, chùm tín hiệu, BER, phổ và hiệu suất phổ
Phần II (Bài 6–10): PSK: Voronoi, tốc độ bit, nhãn Gray, BER, bài tổng hợp
Mô phỏng: 8-PSK
SoICT · HUST IT4593 – Buổi bài tập 05 2 / 14


![ce-bt05 trang 2](../assets/ce-bt05/p0002.webp)


## Trang 3 — Bài tập 1
<a id="p3"></a>

Bài tập 1
Một kênh băng tần cơ sở có băng thông B = 4000 [Hz]. Tính tốc độ bit lớn nhất Rb có thể truyền qua kênh với điều chế 2-PAM và 256-PAM trong hai trường hợp:
1) Bộ lọc thông thấp lý tưởng.
2) Bộ lọc RRC với hệ số cuốn α = 0,25.
Quy ước (lecture note): băng cơ sở B = R
2
(1 + α); hiệu suất phổ η = Rb/B, với R = Rb/k, k = log2 m.
SoICT · HUST IT4593 – Buổi bài tập 05 3 / 14


![ce-bt05 trang 3](../assets/ce-bt05/p0003.webp)


## Trang 4 — Bài tập 2
<a id="p4"></a>

Bài tập 2
Vẽ chùm tín hiệu của hệ thống 4-PAM và 8-PAM (mức ±A, ±3A, . . . ). Tính khoảng cách Euclid nhỏ nhất dmin giữa hai điểm gần nhau nhất khi năng lượng trung bình mỗi bit Eb = 1, và so sánh với 2-PAM. Gợi ý: chuẩn hóa T = 1 (đơn vị
√
J):
Es = 1
m
∑
a2
i
A^2, Eb = Es/k.
SoICT · HUST IT4593 – Buổi bài tập 05 4 / 14


![ce-bt05 trang 4](../assets/ce-bt05/p0004.webp)


## Trang 5 — Bài tập 3
<a id="p5"></a>

Bài tập 3
Với m-PAM, xác suất lỗi bit tiệm cận là
BER ≈
m − 1
mk
erfc
(√
3k
m^2−1
Eb
N0
)
.
1) Viết công thức cho 2-PAM và 4-PAM.
2) Tính BER của hai hệ ở Eb/N0 = 10 [dB] và cho biết 4-PAM cần thêm khoảng bao nhiêu dB để bằng 2-PAM.
SoICT · HUST IT4593 – Buổi bài tập 05 5 / 14


![ce-bt05 trang 5](../assets/ce-bt05/p0005.webp)


## Trang 6 — Bài tập 4
<a id="p6"></a>

Bài tập 4
Bộ định dạng xung dùng bộ lọc thông thấp lý tưởng p(t) = 1
√
T
sinc(t/T). Vẽ và mô
tả mật độ phổ công suất G(f) của tín hiệu 2-PAM (±A
√
T, chu kỳ T = Tb) và
4-PAM (±A
√
T, ±3A
√
T, chu kỳ T = 2Tb). Xác định băng thông và hiệu suất phổ η của mỗi hệ. Gợi ý: G(f) = σ^2 a
|P(f)|2/T với |P(f)|2 = T rect(fT).
SoICT · HUST IT4593 – Buổi bài tập 05 6 / 14


![ce-bt05 trang 6](../assets/ce-bt05/p0006.webp)


## Trang 7 — Bài tập 5
<a id="p7"></a>

Bài tập 5
So sánh hai hệ thống cùng tốc độ bit Rb = 48 [kbps]:
- Hệ A: 2-PAM dùng bộ lọc thông thấp lý tưởng.
- Hệ B: 8-PAM dùng bộ lọc RRC với α = 0,3.
1) Tính tốc độ ký hiệu, băng thông chiếm dụng và hiệu suất phổ η của mỗi hệ.
2) Ở cùng năng lượng bit Eb, khoảng cách d^2 min của hệ nào lớn hơn và gấp bao nhiêu lần (đổi ra dB)? Nhận xét ưu, nhược điểm của mỗi hệ.
Gợi ý: B = R
2
(1 + α), η = Rb/B; d^2
min
ở Eb
cho trước lấy từ Bài 2.
SoICT · HUST IT4593 – Buổi bài tập 05 7 / 14


![ce-bt05 trang 7](../assets/ce-bt05/p0007.webp)


## Trang 8 — Bài tập 6
<a id="p8"></a>

Bài tập 6
Dạng sóng truyền của 2-PSK: s(t) =
∑
n
a[n] p(t − nT) cos
(
2πf0(t − nT)
)
với
a[n] ∈ {+A, −A} và p(t) chuẩn hóa năng lượng đơn vị (
∫ T
0
p^2(t)dt = 1), f0 ≫ 1/T.
1) Tính năng lượng mỗi bit dữ liệu Eb =
∫ T
0
s^2(t)dt.
2) Xác định biên độ A để năng lượng mỗi bit bằng Eb (công suất trung bình Eb/T).
SoICT · HUST IT4593 – Buổi bài tập 05 8 / 14


![ce-bt05 trang 8](../assets/ce-bt05/p0008.webp)


## Trang 9 — Bài tập 7
<a id="p9"></a>

Bài tập 7
Cho 4-PSK có chùm rời rạc
M = {s0 = (A, 0), s1 = (0, A), s2 = (−A, 0), s3 = (0, −A)}.
1) Xác định vùng Voronoi của từng tín hiệu trong mặt phẳng tín hiệu.
2) Tính Es, Eb và dmin
. Thu được ρ = (0,3A; 0,8A): quyết định ký hiệu nào?
SoICT · HUST IT4593 – Buổi bài tập 05 9 / 14


![ce-bt05 trang 9](../assets/ce-bt05/p0009.webp)


## Trang 10 — Bài tập 8
<a id="p10"></a>

Bài tập 8
Một hệ thống truyền thông dải có băng thông B = 4000 [Hz], tần số sóng mang f0 = 2 [GHz], dùng điều chế m-PSK với m = 8 hoặc m = 16. Xác định tốc độ bit lớn nhất Rb trong hai trường hợp:
1) Bộ lọc thông thấp lý tưởng.
2) Bộ lọc RRC với hệ số cuốn α = 0,2.
Quy ước (lecture note, thông dải): Bid = R, B = R(1 + α), Rb = kR.
SoICT · HUST IT4593 – Buổi bài tập 05 10 / 14


![ce-bt05 trang 10](../assets/ce-bt05/p0010.webp)


## Trang 11 — Bài tập 9
<a id="p11"></a>

Bài tập 9
Cho hệ thống 8-PSK dùng gán nhãn Gray, năng lượng mỗi bit Eb = 1, trong kênh
AWGN.
1) Viết bảng ánh xạ giữa các chuỗi 3 bit và các điểm tín hiệu (góc pha, tọa độ).
2) Tính khoảng cách Euclid nhỏ nhất dmin và xấp xỉ BER khi Eb/N0 = 12 [dB].
3) Với 16-PSK (Gray) ở cùng Eb/N0, tính xấp xỉ BER và so sánh hiệu suất phổ lý tưởng của hai hệ. Nhận xét.
Gợi ý: BER ≈ 1
k
erfc
(√
k sin2(π/m) Eb/N0
)
; PSK thông dải: ηid = k.
SoICT · HUST IT4593 – Buổi bài tập 05 11 / 14


![ce-bt05 trang 11](../assets/ce-bt05/p0011.webp)


## Trang 12 — Bài tập 10
<a id="p12"></a>

Bài tập 10
Bài tổng hợp. Một kênh thông dải có băng thông B = 1 [MHz], dùng bộ lọc RRC với α = 0,25 và điều chế 2-PSK, 4-PSK hoặc 8-PSK (Gray).
1) Tính tốc độ ký hiệu R, tốc độ bit lớn nhất Rb và hiệu suất phổ η của mỗi sơ đồ.
2) Tính BER của mỗi sơ đồ ở Eb/N0 = 10 [dB].
3) Cần Rb ≥ 2 [Mbps] và BER ≤ 2 · 10^(−3): chọn sơ đồ nào?
SoICT · HUST IT4593 – Buổi bài tập 05 12 / 14


![ce-bt05 trang 12](../assets/ce-bt05/p0012.webp)


## Trang 13 — Bài tập mô phỏng
<a id="p13"></a>

Bài tập mô phỏng
Mô phỏng 8-PSK (nhãn Gray) ở mức véc-tơ trong kênh AWGN và so sánh với công thức tiệm cận:
1) Sinh 10^6 ký hiệu ngẫu nhiên, ánh xạ nhãn Gray lên chùm
√
Es(cos 2πi
8
, sin 2πi
8
) với
Eb = 1.
2) Thêm nhiễu N(0, N0/2) vào mỗi thành phần; quyết định ML theo khoảng cách nhỏ nhất (hoặc theo góc); khôi phục bit.
3) Với Eb/N0 = 4, 6, 8, 10, 12 [dB], vẽ SER và BER mô phỏng và so sánh với
SER ≈ erfc
(√
0,439Eb/N0
)
, BER ≈ SER/3. Quan sát chùm tín hiệu thu ở 8 [dB].
(Sinh viên sử dụng mã nguồn tham khảo trong lecture note, chạy code và giải thích kết quả.)
SoICT · HUST IT4593 – Buổi bài tập 05 13 / 14


![ce-bt05 trang 13](../assets/ce-bt05/p0013.webp)


## Trang 14 — Bài tập về nhà
<a id="p14"></a>

Bài tập về nhà
1) Vẽ BER tiệm cận của m-PAM (m = 2, 4, 8; công thức ở Bài 3) và của m-PSK
(m = 4, 8, 16) theo Eb/N0 ∈ [0, 20] [dB] (thang log); rút ra Eb/N0 cần để đạt BER
= 10^(−5) cho từng sơ đồ.
2) Lập bảng hiệu suất phổ lý tưởng và có RRC α = 0,3 của m-PAM (m = 2, 4, 8) và m-PSK (m = 4, 8, 16); nhận xét sơ đồ nào có η cao hơn ở cùng m và vì sao.
(Sinh viên nộp báo cáo gồm mã nguồn có chú thích và giải thích kết quả thu được.)
SoICT · HUST IT4593 – Buổi bài tập 05 14 / 14


![ce-bt05 trang 14](../assets/ce-bt05/p0014.webp)
