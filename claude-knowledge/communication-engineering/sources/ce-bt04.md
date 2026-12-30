# BT04_KTTT_20261.pdf

- doc_id: `ce-bt04`
- nguồn: `communication-engineering/exercises/BT04_KTTT_20261.pdf`
- loại: exercise-slides
- số trang: 13
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

Nhập môn Kỹ thuật truyền thông
Buổi bài tập 04
Th.S Nguyễn Minh Quân
Trường Công nghệ Thông tin và Truyền thông, Đại học Bách khoa Hà Nội
ONE LOVE. ONE FUTURE.


![ce-bt04 trang 1](../assets/ce-bt04/p0001.webp)


## Trang 2 — Buổi bài tập 04
<a id="p2"></a>

Buổi bài tập 04
Chương 8: Xác suất lỗi tiệm cận và mật độ phổ công suất
Chương 9: Nhiễu liên ký hiệu (ISI)
Phần I (Bài 1–2): Xác suất lỗi tiệm cận, gán nhãn Gray
Phần II (Bài 3–4): Mật độ phổ công suất Gs(f) và băng thông
Phần III (Bài 5–9): Bộ lọc phối hợp, tiêu chuẩn Nyquist, bộ lọc raised cosine
Mô phỏng: biểu đồ mắt
SoICT · HUST IT4593 – Buổi bài tập 04 2 / 13


![ce-bt04 trang 2](../assets/ce-bt04/p0002.webp)


## Trang 3 — Bài tập 1
<a id="p3"></a>

Bài tập 1
Cho chùm tín hiệu M = {s1, . . . , sm} trong kênh AWGN n ∼ N(0, N0/2), bộ thu quyết định theo khoảng cách Euclid nhỏ nhất. Với hai ký hiệu si (phát) và sj (j ̸= i), đặt d = ∥sj − si∥2.
1) Đường biên giữa V(si) và V(sj) cách si một khoảng bằng bao nhiêu? Thành phần nhiễu theo phương sj − si có phân phối gì?
2) Chứng minh: Pr(sR = sj | sT = si) =
1
2
erfc
(√
d
4N0
)
.
Gợi ý: Pr(n > x) = 1
2
erfc
(
x/
√
N0
)
với n ∼ N(0, N0/2).
SoICT · HUST IT4593 – Buổi bài tập 04 3 / 13


![ce-bt04 trang 3](../assets/ce-bt04/p0003.webp)


## Trang 4 — Bài tập 2
<a id="p4"></a>

Bài tập 2
Một hệ thống M-PSK dùng nhãn Gray, năng lượng mỗi bit Eb, truyền qua kênh
AWGN.
1) 4-PSK: xác định dmin
, Amin
(số láng giềng gần nhất) và wmin
(tổng khoảng cách
Hamming tới các láng giềng đó). Tính xấp xỉ SER và BER khi Eb/N0 = 12 [dB].
2) 8-PSK: viết biểu thức SER tiệm cận theo Eb/N0 và tính SER, BER khi
Eb/N0 = 15 [dB].
Gợi ý: Ps ≈ 1
2
Amin
erfc
(√
d^2
min
/4N0
)
, Pb ≈ 1
2
wmin
k
erfc
(√
d^2
min
/4N0
)
; M điểm cách đều trên
đường tròn bán kính
√
Es
có dmin
= 2
√
Es sin(π/M). Ôn: Es = kEb
(Chương 4), nhãn Gray
(Chương 3).
SoICT · HUST IT4593 – Buổi bài tập 04 4 / 13


![ce-bt04 trang 4](../assets/ce-bt04/p0004.webp)


## Trang 5 — Bài tập 3
<a id="p5"></a>

Bài tập 3
Cho chùm đối cực M = {±A PT(t)}, dạng sóng s(t) =
∑
n
a[n]p(t − nT) với
p(t) = 1
√
T
PT(t) và a[n] ∈ {±A
√
T} đồng xác suất, độc lập.
1) Tính kỳ vọng µa và phương sai σ^2
a
của chuỗi ký hiệu.
2) Xác định mật độ phổ công suất Gs(f), vẽ đồ thị theo f. Xác định búp chính và băng thông (null-to-null).
Gợi ý: Gs(f) = σ^2
a
|P(f)|2/T khi µa = 0 và các ký hiệu độc lập; F{PT} = T sinc(fT)e−jπfT.
SoICT · HUST IT4593 – Buổi bài tập 04 5 / 13


![ce-bt04 trang 5](../assets/ce-bt04/p0005.webp)


## Trang 6 — Bài tập 4
<a id="p6"></a>

Bài tập 4
Một hệ điều chế thông dải dùng xung p(t) =
√
2
T
PT(t) cos(2πf0
t) (f0 ≫ 1/T), các
ký hiệu a[n] ∈ {±A
√
T} độc lập, đồng xác suất.
1) Xác định và vẽ |P(f)|2.
2) Viết biểu thức Gs(f) và chỉ rõ búp chính (độ rộng, tần số trung tâm), búp phụ, băng thông.
Gợi ý: cos(2πf0
t) = 1
2
(ej2πf0
t + e−j2πf0
t) dịch phổ của PT
đi ±f0
; bỏ qua số hạng chéo vì
f0 ≫ 1/T.
SoICT · HUST IT4593 – Buổi bài tập 04 6 / 13


![ce-bt04 trang 6](../assets/ce-bt04/p0006.webp)


## Trang 7 — Bài tập 5
<a id="p7"></a>

Bài tập 5
Hệ thống dùng bộ lọc phối hợp ở phía thu. Tín hiệu phát s(t) =
∑
n
a[n]p(t − nT)
với p(t) là xung chữ nhật chuẩn hóa: p(t) = 1
√
T
khi 0 ≤ t < T, bằng 0 nơi khác.
1) Tìm q(t), bộ lọc phối hợp với p(t).
2) Biểu diễn x(t) = p(t) ⊗ q(t).
3) Vẽ x(t) và cho biết hệ thống có gây ISI không (kiểm tra tiêu chuẩn Nyquist theo thời gian).
SoICT · HUST IT4593 – Buổi bài tập 04 7 / 13


![ce-bt04 trang 7](../assets/ce-bt04/p0007.webp)


## Trang 8 — Bài tập 6
<a id="p8"></a>

Bài tập 6
Một hệ thống băng tần cơ sở dùng cơ sở trực chuẩn B = {b1(t) = 1
√
2T
P2T(t)},
phía thu dùng bộ lọc phối hợp, nhưng các ký hiệu được phát với chu kỳ T (nghĩa là s(t) =
∑
n
a[n]p(t − nT), p(t) = b1(t)).
1) Định nghĩa và vẽ p(t), q(t) và x(t).
2) Kiểm tra xem hệ thống có thỏa mãn tiêu chuẩn Nyquist theo thời gian không.
Nếu không, mức ISI từ ký hiệu lân cận là bao nhiêu?
SoICT · HUST IT4593 – Buổi bài tập 04 8 / 13


![ce-bt04 trang 8](../assets/ce-bt04/p0008.webp)


## Trang 9 — Bài tập 7
<a id="p9"></a>

Bài tập 7
Cho tín hiệu x(t) =
sin(πt/T)
πt/T
.
1) Tính x(iT) với i ∈ Z. Tín hiệu này có thỏa mãn điều kiện Nyquist để loại bỏ ISI không?
2) Tính phổ X(f) và băng thông chiếm dụng của x(t).
3) Nếu x(t) = p(t) ⊗ q(t) với bộ lọc phát và thu giống nhau (p = q), hãy tìm P(f) và p(t).
Gợi ý: F{sinc(t/T)} = T rect(fT); khi p = q chẵn thì X(f) = P(f)^2.
SoICT · HUST IT4593 – Buổi bài tập 04 9 / 13


![ce-bt04 trang 9](../assets/ce-bt04/p0009.webp)


## Trang 10 — Bài tập 8
<a id="p10"></a>

Bài tập 8
Một hệ thống có đáp ứng xung tổng thể x(t) là bộ lọc raised cosine (RC) với hệ số cuốn α = 0,5 và tốc độ ký hiệu R = 1/T = 1 [MHz].
1) Tính băng thông chiếm dụng của hệ thống. So sánh với α = 0 và α = 1.
2) Nếu dùng RRC ở cả phía phát và phía thu (p = q), viết biểu thức P(f) theo X(f) của RC và nêu băng thông mỗi bên (tính từ f = 0).
3) Hệ thống cần không có ISI và băng thông tối đa 0,8 [MHz] với R = 1 [MHz]: α lớn nhất là bao nhiêu?
Quy ước (lecture note): băng thông RC/RRC (băng cơ sở, một phía) B = 1+α
2T
= R(1+α)
2
.
SoICT · HUST IT4593 – Buổi bài tập 04 10 / 13


![ce-bt04 trang 10](../assets/ce-bt04/p0010.webp)


## Trang 11 — Bài tập 9
<a id="p11"></a>

Bài tập 9
Cho phổ raised cosine với α = 0,5, T = 1:
X(f) =
⎧
⎪
⎪
⎨
⎪
⎪
⎩
T, |f| ≤ 1−α
2T
T
2
[
1 + cos
(
πT
α
(
|f| − 1−α
2T
))]
, 1−α
2T
< |f| ≤ 1+α
2T
0, nơi khác.
1) Tính X(0,4) và X(−0,6). Kiểm tra tiêu chuẩn Nyquist trong miền tần số
∑
n
X(f − n/T) = T tại f = 0,4.
2) Nếu phổ bị cắt ở fmax = 0,5 < 1+α
2T
(bỏ mọi thành phần |f| > 0,5) thì tổng tại f = 0,4 bằng bao nhiêu? Kết luận về ISI.
SoICT · HUST IT4593 – Buổi bài tập 04 11 / 13


![ce-bt04 trang 11](../assets/ce-bt04/p0011.webp)


## Trang 12 — Bài tập mô phỏng
<a id="p12"></a>

Bài tập mô phỏng
Dựa vào mã nguồn mẫu, mô phỏng biểu đồ mắt (eye diagram) cho 2-PAM (a[n] ∈ {±1}):
1) Sinh chuỗi ký hiệu ngẫu nhiên, tạo dạng sóng s(t) =
∑
n
a[n]p(t − nT) với 8–16
mẫu/ký hiệu; p(t) là xung chữ nhật, rồi p(t) là RRC với α ∈ {0; 0,5; 1} (phát và thu dùng cùng RRC).
2) Vẽ biểu đồ mắt: chồng các đoạn dài 2T của tín hiệu sau bộ lọc thu. Quan sát độ mở đứng (tại t = nT) và độ mở ngang.
3) Thêm nhiễu AWGN hoặc lệch thời điểm lấy mẫu / dùng bộ lọc không phối hợp; quan sát mắt khép lại và giải thích.
(Sinh viên sử dụng mã nguồn tham khảo trong lecture note, chạy code và giải thích kết quả.)
SoICT · HUST IT4593 – Buổi bài tập 04 12 / 13


![ce-bt04 trang 12](../assets/ce-bt04/p0012.webp)


## Trang 13 — Bài tập về nhà
<a id="p13"></a>

Bài tập về nhà
1) Ước lượng PSD. Sinh 10^5 ký hiệu ±1 với xung chữ nhật (T = 1, 8 mẫu/ký hiệu); ước lượng Gs(f) bằng pwelch và vẽ cùng A^2T sinc2(fT) (Bài 3). Lặp lại với xung RRC α = 0,5 và kiểm tra băng thông 1+α
2T
.
2) Xác suất lỗi tiệm cận. Vẽ BER tiệm cận của 4-PSK và 8-PSK (Bài 2) theo
Eb/N0 ∈ [0, 15] [dB] (thang log) và so sánh độ lệch giữa hai đường.
(Sinh viên nộp báo cáo gồm mã nguồn có chú thích và giải thích kết quả thu được.)
SoICT · HUST IT4593 – Buổi bài tập 04 13 / 13


![ce-bt04 trang 13](../assets/ce-bt04/p0013.webp)
