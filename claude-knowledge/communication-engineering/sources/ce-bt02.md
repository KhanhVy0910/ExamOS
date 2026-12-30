# (updated)_BT_KTTT_20261_02.pdf

- doc_id: `ce-bt02`
- nguồn: `communication-engineering/exercises/(updated)_BT_KTTT_20261_02.pdf`
- loại: exercise-slides
- số trang: 17
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

Nhập môn Kỹ thuật truyền thông
Buổi bài tập 02
Th.S Nguyễn Minh Quân
Trường Công nghệ Thông tin và Truyền thông, Đại học Bách khoa Hà Nội
ONE LOVE. ONE FUTURE.


![ce-bt02 trang 1](../assets/ce-bt02/p0001.webp)


## Trang 2 — Buổi bài tập 02
<a id="p2"></a>

Buổi bài tập 02
Chương 4: Không gian tín hiệu
Bài 1–8: Cơ sở trực chuẩn, véc-tơ tín hiệu, Es
, Eb
của các sơ đồ điều chế
Bài 9–13: Gram–Schmidt, từ véc-tơ sang tín hiệu, chùm tín hiệu và so sánh Eb
SoICT · HUST IT4593 – Buổi bài tập 02 2 / 17


![ce-bt02 trang 2](../assets/ce-bt02/p0002.webp)


## Trang 3 — Bài tập 1
<a id="p3"></a>

Bài tập 1
Cho hai chùm tín hiệu (V > 0):
(i) M1 = {s1(t) = 0, s2(t) = +V PT(t)}
(ii) M2 = {s1(t) = +V PT(t), s2(t) = −V PT(t)}
Với mỗi chùm:
1) Dùng thuật toán Gram–Schmidt xây dựng cơ sở trực chuẩn B.
2) Biểu diễn véc-tơ s1, s2, tính Es1
, Es2
và khoảng cách Euclid d.
SoICT · HUST IT4593 – Buổi bài tập 02 3 / 17


![ce-bt02 trang 3](../assets/ce-bt02/p0003.webp)


## Trang 4 — Bài tập 2
<a id="p4"></a>

Bài tập 2
Cho chùm M = {s1(t) = +VPT(t) cos(2πf0
t), s2(t) = −VPT(t) cos(2πf0
t)} với
T = Tb, f0 = nRb (n ∈ N∗).
1) Dùng Gram–Schmidt xây dựng cơ sở trực chuẩn B. Số chiều bằng bao nhiêu?
2) Vì sao đề bài yêu cầu f0
T ∈ Z (mỗi ký hiệu chứa số nguyên chu kỳ sóng mang)?
Gợi ý:
∫ T
0
cos2(2πf0
t)dt = T
2
+ sin(4πf0
T)
8πf0
.
SoICT · HUST IT4593 – Buổi bài tập 02 4 / 17


![ce-bt02 trang 4](../assets/ce-bt02/p0004.webp)


## Trang 5 — Bài tập 3
<a id="p5"></a>

Bài tập 3
Cho T = Tb, f0 = nRb (n ∈ N∗).
1) Hệ B =
{
b1 = 1
√
T
PT(t), b2 = 1
√
T
PT(t) cos(2πf0
t)
}
có là cơ sở trực chuẩn
không? Nếu không, hãy sửa b2.
2) Xác định không gian tín hiệu S sinh bởi mỗi cơ sở sau:
(a) B = {b1 = 1
√
T
PT(t)}
(b) B = {b1 =
√
2
T
PT(t) cos(2πf0
t)}
(c) B = {b1 =
√
2
T
PT cos(2πf0
t), b2 =
√
2
T
PT sin(2πf0
t)}
SoICT · HUST IT4593 – Buổi bài tập 02 5 / 17


![ce-bt02 trang 5](../assets/ce-bt02/p0005.webp)


## Trang 6 — Bài tập 4
<a id="p6"></a>

Bài tập 4
Hai mã đường truyền NRZ với Rb = 2 [Mbps] (T = Tb), V = 2 [V]:
- NRZ lưỡng cực: MA = {+VPT(t), −VPT(t)}; NRZ đơn cực:
MB = {+VPT(t), 0}.
Với mỗi chùm:
1) Xây dựng cơ sở trực chuẩn.
2) Biểu diễn dạng véc-tơ của chùm tín hiệu.
3) Vẽ chùm tín hiệu trong không gian Euclid.
4) Xác định không gian tín hiệu S.
5) Tính Es và Eb (ra µJ, chuẩn hóa trên 1 Ω).
SoICT · HUST IT4593 – Buổi bài tập 02 6 / 17


![ce-bt02 trang 6](../assets/ce-bt02/p0006.webp)


## Trang 7 — Bài tập 5
<a id="p7"></a>

Bài tập 5
Với V, T = Tb như Bài 4, xét hai mã RZ:
- RZ lưỡng cực: MC = {+VPT/2(t), −VPT/2(t)};
- RZ đơn cực: MD = {+VPT/2(t), 0}.
1) Xây dựng cơ sở trực chuẩn và biểu diễn véc-tơ của mỗi chùm.
2) Tính Es, Eb của mỗi chùm.
3) So sánh Eb của RZ với NRZ tương ứng ở Bài 4.
SoICT · HUST IT4593 – Buổi bài tập 02 7 / 17


![ce-bt02 trang 7](../assets/ce-bt02/p0007.webp)


## Trang 8 — Bài tập 6
<a id="p8"></a>

Bài tập 6
Cho Rb = 2 [Mbps], T = 2Tb, V = 1 [V], f0 = nRb và hai chùm 4 tín hiệu với ai ∈ {+3, +1, −1, −3}:
- 4-PAM: si(t) = ai
V PT(t); 4-ASK: si(t) = ai
V PT(t) cos(2πf0
t).
1) Xây dựng cơ sở trực chuẩn, biểu diễn véc-tơ, vẽ chùm và xác định S cho mỗi chùm.
2) Tính Es, Eb (bằng số, đơn vị µJ).
3) Giải thích vì sao Es của 4-ASK chỉ bằng một nửa 4-PAM dù cùng V.
SoICT · HUST IT4593 – Buổi bài tập 02 8 / 17


![ce-bt02 trang 8](../assets/ce-bt02/p0008.webp)


## Trang 9 — Bài tập 7
<a id="p9"></a>

Bài tập 7
Cho biên độ A, f0
T ∈ Z. Xét hai chùm:
- 2-PSK: {±APT(t) cos(2πf0
t)}, T = Tb;
- 4-PSK: si(t) = APT(t) cos(2πf0
t + θi), θi = π
4
+ (i − 1)π
2
, i = 1, . . . , 4, T = 2Tb.
1) Xây dựng cơ sở trực chuẩn và biểu diễn véc-tơ, vẽ chùm của mỗi chùm.
2) Tính Es, Eb và khoảng cách nhỏ nhất dmin
.
3) Với cùng A và cùng Rb, so sánh Eb và dmin của hai chùm. Nhận xét.
Gợi ý: cos(x + θ) = cos x cos θ − sin x sin θ.
SoICT · HUST IT4593 – Buổi bài tập 02 9 / 17


![ce-bt02 trang 9](../assets/ce-bt02/p0009.webp)


## Trang 10 — Bài tập 8
<a id="p10"></a>

Bài tập 8
Cho 2-FSK với Rb = 1 [Mbps], T = Tb, f1 = 2 [MHz], f2 = 3 [MHz], V = 1 [V]:
- s1(t) = VPT(t) cos(2πf1
t), s2(t) = VPT(t) cos(2πf2
t).
1) Chứng minh s1 ⊥ s2 bằng cách tính
∫ T
0
s1(t)s2(t)dt.
2) Xây dựng cơ sở trực chuẩn, biểu diễn véc-tơ, vẽ chùm, xác định S và tính Es,
Eb (bằng số).
SoICT · HUST IT4593 – Buổi bài tập 02 10 / 17


![ce-bt02 trang 10](../assets/ce-bt02/p0010.webp)


## Trang 11 — Bài tập 9
<a id="p11"></a>

Bài tập 9
Cho bốn tín hiệu trên [0, 3) µs, hằng số trên [0, 1), [1, 2), [2, 3) (biên độ theo V), ghi dưới dạng (l1, l2, l3):
s1 = (1, 1, 0), s2 = (0, 1, 1), s3 = (1, 1, 1), s4 = (1, 2, 1).
1) Dùng Gram–Schmidt (theo thứ tự s1, . . . , s4) tìm cơ sở trực chuẩn.
2) Biểu diễn véc-tơ s1, . . . , s4.
3) Số chiều của không gian là bao nhiêu? Tín hiệu nào phụ thuộc tuyến tính vào các tín hiệu còn lại?
SoICT · HUST IT4593 – Buổi bài tập 02 11 / 17


![ce-bt02 trang 11](../assets/ce-bt02/p0011.webp)


## Trang 12 — Bài tập 10
<a id="p12"></a>

Bài tập 10
Cho cơ sở trực chuẩn B =
{
b1 =
√
2
T
PT cos(2πf0
t), b2 =
√
2
T
PT sin(2πf0
t)
}
(f0
T ∈ Z) và hai véc-tơ tín hiệu rời rạc s1 = (1, 1), s2 = (−1, 1).
1) Viết biểu thức các tín hiệu liên tục s1(t) và s2(t).
2) Tính khoảng cách Euclid giữa hai tín hiệu.
3) Điều gì xảy ra nếu hoán đổi vị trí của s1 và s2 trên mặt phẳng Euclid?
SoICT · HUST IT4593 – Buổi bài tập 02 12 / 17


![ce-bt02 trang 12](../assets/ce-bt02/p0012.webp)


## Trang 13 — Bài tập 11
<a id="p13"></a>

Bài tập 11
Một sơ đồ điều chế dùng chùm 8 tín hiệu, mỗi tín hiệu là một véc-tơ rời rạc trong
R^2:
M = {(±1, ±1), (±3, ±1)}.
1) Vẽ chùm tín hiệu trong không gian Euclid 2 chiều.
2) Tính năng lượng trung bình Es và năng lượng trên bit Eb.
3) Đây là sơ đồ điều chế nào? (gợi ý: so sánh với 8-PAM, 8-PSK, QAM…)
SoICT · HUST IT4593 – Buổi bài tập 02 13 / 17


![ce-bt02 trang 13](../assets/ce-bt02/p0013.webp)


## Trang 14 — Bài tập 12
<a id="p14"></a>

Bài tập 12
Một hệ thống điều chế nhị phân có chùm M = {s1(t), s2(t)} với năng lượng
Es1
= Es2
= 2 và khoảng cách Euclid giữa chúng bằng 2.
1) Tìm năng lượng trung bình Es và năng lượng trên bit Eb.
2) Tính tích trong ⟨s1, s2⟩. Hai tín hiệu này là đối cực hay trực giao?
3) Giải thích vì sao khoảng cách Euclid đóng vai trò quan trọng trong việc đánh giá xác suất lỗi.
Gợi ý: d^2 = Es1
+ Es2
− 2⟨s1, s2⟩.
SoICT · HUST IT4593 – Buổi bài tập 02 14 / 17


![ce-bt02 trang 14](../assets/ce-bt02/p0014.webp)


## Trang 15 — Bài tập 13
<a id="p15"></a>

Bài tập 13
So sánh năng lượng trung bình trên bit Eb của các sơ đồ sau, giả sử cùng khoảng cách nhỏ nhất dmin = 2:
- 2-PSK; 4-PSK; 4-QAM (các điểm tạo thành lưới vuông).
1) Vẽ các chùm tín hiệu (có tọa độ).
2) Tính Es, Eb của từng sơ đồ và nhận xét về hiệu quả năng lượng.
SoICT · HUST IT4593 – Buổi bài tập 02 15 / 17


![ce-bt02 trang 15](../assets/ce-bt02/p0015.webp)


## Trang 16 — Bài tập mô phỏng
<a id="p16"></a>

Bài tập mô phỏng
Dựa vào mã nguồn mẫu, mô phỏng điều chế và giải điều chế 2-ASK (s1 = VPT cos(2πf0 t), s2 = 0):
1) Sinh chuỗi bit ngẫu nhiên, tạo dạng sóng s(t) và quan sát tín hiệu sau điều chế.
2) Kênh không tạp âm: giải điều chế bằng phép chiếu lên cơ sở b1 =
√
2/T PT cos(2πf0
t), quyết định theo ngưỡng; kiểm tra chuỗi bit thu được.
3) Kênh có AWGN: thêm nhiễu Gaussian, quan sát dạng sóng thu và so sánh với trường hợp không tạp âm.
(Sinh viên sử dụng mã nguồn tham khảo trong lecture note, chạy code và giải thích kết quả.)
SoICT · HUST IT4593 – Buổi bài tập 02 16 / 17


![ce-bt02 trang 16](../assets/ce-bt02/p0016.webp)


## Trang 17 — Bài tập về nhà
<a id="p17"></a>

Bài tập về nhà
1) Viết chương trình Matlab/Python áp dụng Gram–Schmidt cho các tín hiệu ở Bài 9 (tín hiệu lấy mẫu): in ra số chiều và các véc-tơ si
; kiểm tra Esi(t)
= Esi
.
2) Vẽ chùm 8 điểm ở Bài 11 và tính Es
, Eb
bằng chương trình; đối chiếu với kết quả giải tích.
3) Sinh N = 10^5 mẫu Gaussian N(0, σ^2) và ước lượng lại kỳ vọng, phương sai bằng thực nghiệm (chuẩn bị cho Chương 5).
(Sinh viên nộp báo cáo gồm mã nguồn có chú thích và giải thích kết quả thu được.)
SoICT · HUST IT4593 – Buổi bài tập 02 17 / 17


![ce-bt02 trang 17](../assets/ce-bt02/p0017.webp)
