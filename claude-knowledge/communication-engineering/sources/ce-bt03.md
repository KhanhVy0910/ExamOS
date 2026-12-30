# BT03_KTTT_20261.pdf

- doc_id: `ce-bt03`
- nguồn: `communication-engineering/exercises/BT03_KTTT_20261.pdf`
- loại: exercise-slides
- số trang: 19
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

Nhập môn Kỹ thuật truyền thông
Buổi bài tập 03
Th.S Nguyễn Minh Quân
Trường Công nghệ Thông tin và Truyền thông, Đại học Bách khoa Hà Nội
ONE LOVE. ONE FUTURE.


![ce-bt03 trang 1](../assets/ce-bt03/p0001.webp)


## Trang 2 — Buổi bài tập 03
<a id="p2"></a>

Buổi bài tập 03
Chương 5: Ra quyết định · Chương 6: Kiến trúc bộ thu
Chương 7: Hiệu năng bộ thu
Phần I (Bài 1–5): ML, vùng Voronoi, xác suất hậu nghiệm
Phần II (Bài 6–10): Bộ lọc phối hợp và bộ thu tương quan
Phần III (Bài 11–15): Tính SER/BER (hàm erfc)
SoICT · HUST IT4593 – Buổi bài tập 03 2 / 19


![ce-bt03 trang 2](../assets/ce-bt03/p0002.webp)


## Trang 3 — Bài tập 1
<a id="p3"></a>

Bài tập 1
Cho chùm tín hiệu trong R^3: s1 = (0, 0, 0), s2 = (1, 0, 1), s3 = (1, 1, 0), s4 = (0, 1, 1), kênh AWGN.
Bộ thu nhận được ρ = (0,6; 0,5; 0,8). Ký hiệu nào (thuộc M) đã được gửi theo tiêu chuẩn ML?
SoICT · HUST IT4593 – Buổi bài tập 03 3 / 19


![ce-bt03 trang 3](../assets/ce-bt03/p0003.webp)


## Trang 4 — Bài tập 2
<a id="p4"></a>

Bài tập 2
Cho chùm M = {s1 = (−1, 0), s2 = (1, 0), s3 = (0, 2)}.
1) Xác định vùng Voronoi của từng ký hiệu (viết các đường biên).
2) Thu được ρ = (0,1; 0,7). Bộ thu quyết định ký hiệu nào?
Gợi ý: biên giữa si, sj
là đường trung trực của hai điểm.
SoICT · HUST IT4593 – Buổi bài tập 03 4 / 19


![ce-bt03 trang 4](../assets/ce-bt03/p0004.webp)


## Trang 5 — Bài tập 3
<a id="p5"></a>

Bài tập 3
Cho chùm tín hiệu (f0
T ∈ Z):
- s1(t) = +VPT(t) sin(2πf0
t), s2(t) = −VPT(t) cos(2πf0
t),
s3(t) = +VPT(t) cos(2πf0
t).
1) Xây dựng cơ sở trực chuẩn và biểu diễn véc-tơ của các tín hiệu.
2) Vẽ vùng Voronoi của từng ký hiệu.
SoICT · HUST IT4593 – Buổi bài tập 03 5 / 19


![ce-bt03 trang 5](../assets/ce-bt03/p0005.webp)


## Trang 6 — Bài tập 4
<a id="p6"></a>

Bài tập 4
Chùm 4 tín hiệu trên một chiều: {−3, −1, +1, +3}
√
Eb (s1, s2, s3, s4), truyền qua
kênh AWGN với
Eb
N0
= 1 [dB], các ký hiệu đồng xác suất. Thu được ρ = 1,5
√
Eb.
Tính xác suất mỗi ký hiệu s1, s2, s3, s4 đã được gửi và cho biết quyết định ML. Gợi ý:
Pr(si|ρ) ∝ exp
(
− d^2
E
(ρ, si)/N0
)
, rồi chuẩn hóa.
SoICT · HUST IT4593 – Buổi bài tập 03 6 / 19


![ce-bt03 trang 6](../assets/ce-bt03/p0006.webp)


## Trang 7 — Bài tập 5
<a id="p7"></a>

Bài tập 5
Chùm 4 tín hiệu trên R^2: s1 = (1, 0), s2 = (0, 1), s3 = (−1, 0), s4 = (0, −1) (đơn vị
√
Eb), kênh AWGN với
Eb
N0
= 1 [dB], ký hiệu đồng xác suất. Thu được ρ = (0,5; −0,25)
√
Eb.
Tính xác suất của từng ký hiệu s1, . . . , s4 đã được gửi.
SoICT · HUST IT4593 – Buổi bài tập 03 7 / 19


![ce-bt03 trang 7](../assets/ce-bt03/p0007.webp)


## Trang 8 — Bài tập 6
<a id="p8"></a>

Bài tập 6
Cho chùm NRZ lưỡng cực M = {s1(t) = PT(t), s2(t) = −PT(t)} (bit 1 → s1, bit
0 → s2).
1) Vẽ dạng sóng truyền cho uT = 110010.
2) Xác định bộ lọc phối hợp (MF).
3) Vẽ đầu ra MF (không nhiễu).
4) Kiểm chứng giá trị mẫu đầu ra MF tại t = (n + 1)T với các ký hiệu đã truyền.
SoICT · HUST IT4593 – Buổi bài tập 03 8 / 19


![ce-bt03 trang 8](../assets/ce-bt03/p0008.webp)


## Trang 9 — Bài tập 7
<a id="p9"></a>

Bài tập 7
Cho chùm NRZ lưỡng cực M = {s1(t) = PT(t), s2(t) = −PT(t)} và chuỗi uT = 10110110.
1) Xác định cơ sở b1(t) và sơ đồ bộ thu tương quan (bộ nhân + bộ tích phân).
2) Vẽ đầu ra bộ thu tương quan z(t) =
∫ t
nT
r(τ) b1(τ − nT) dτ (không nhiễu) cùng
các ký hiệu đã truyền.
3) Giá trị đầu ra tại t = (n + 1)T là bao nhiêu? So sánh với mẫu của bộ lọc phối hợp.
SoICT · HUST IT4593 – Buổi bài tập 03 9 / 19


![ce-bt03 trang 9](../assets/ce-bt03/p0009.webp)


## Trang 10 — Bài tập 8
<a id="p10"></a>

Bài tập 8
Cho chùm tín hiệu (Manchester): s(t) =
⎧
⎪
⎨
⎪
⎩
kA, 0 ≤ t < T/2
−kA, T/2 ≤ t < T
0, còn lại
, với k ∈ {+1, −1}
(k = +1 cho bit 1, k = −1 cho bit 0).
1) Xác định cơ sở trực chuẩn và bộ lọc phối hợp.
2) Vẽ đầu ra MF (không nhiễu) khi phát một ký hiệu k = +1.
3) Kiểm chứng mẫu tại t = (n + 1)T với uT = 10101001.
SoICT · HUST IT4593 – Buổi bài tập 03 10 / 19


![ce-bt03 trang 10](../assets/ce-bt03/p0010.webp)


## Trang 11 — Bài tập 9
<a id="p11"></a>

Bài tập 9
Cho chùm 4-ASK (f0
T ∈ Z): M = {si = ai
V PT(t) cos(2πf0
t)} với
ai ∈ {+3, +1, −1, −3}, nhãn Gray 10 → +3, 11 → +1, 01 → −1, 00 → −3.
1) Xác định bộ lọc phối hợp.
2) Vẽ đầu ra MF (không nhiễu) và kiểm chứng giá trị mẫu tại t = (n + 1)T với uT = 11001101.
SoICT · HUST IT4593 – Buổi bài tập 03 11 / 19


![ce-bt03 trang 11](../assets/ce-bt03/p0011.webp)


## Trang 12 — Bài tập 10
<a id="p12"></a>

Bài tập 10
Bộ thu tương quan cho chùm s1 = (2, 0), s2 = (0, 1), s3 = (−1, −1) (kênh AWGN, đồng xác suất). Thu được ρ = (0,9; 0,8).
1) Tính năng lượng Esi
, tương quan ⟨ρ, si⟩ và thước đo ML ⟨ρ, si⟩ − 1
2
Esi
.
2) Bộ thu quyết định ký hiệu nào? Nếu chỉ chọn tương quan lớn nhất thì kết quả là gì và vì sao sai?
SoICT · HUST IT4593 – Buổi bài tập 03 12 / 19


![ce-bt03 trang 12](../assets/ce-bt03/p0012.webp)


## Trang 13 — Bài tập 11
<a id="p13"></a>

Bài tập 11
Cho chùm NRZ đơn cực M = {s1(t) = +V PT(t), s2(t) = 0} trong kênh AWGN, ký hiệu đồng xác suất.
1) Tính SER và BER theo Eb/N0 (dùng hàm erfc).
2) Tính Eb/N0 [dB] cần thiết để đạt BER = 10^(−4).
Gợi ý: Prs(e) = 1
2
erfc
(
d
2
√
N0
)
; erfc(·) là hàm đơn điệu giảm (erfc(2,63) ≈ 2 · 10^(−4)).
SoICT · HUST IT4593 – Buổi bài tập 03 13 / 19


![ce-bt03 trang 13](../assets/ce-bt03/p0013.webp)


## Trang 14 — Bài tập 12
<a id="p14"></a>

Bài tập 12
Cho chùm 2-PSK: M = {s1(t) = +V PT(t) cos(2πf0 t), s2(t) = −V PT(t) cos(2πf0
t)}
(f0
T ∈ Z).
1) Tính SER và BER theo Eb/N0.
2) Tính BER khi Eb/N0 = 4 [dB] và 8 [dB]; tính Eb/N0 [dB] cần để BER = 10^(−5).
SoICT · HUST IT4593 – Buổi bài tập 03 14 / 19


![ce-bt03 trang 14](../assets/ce-bt03/p0014.webp)


## Trang 15 — Bài tập 13
<a id="p15"></a>

Bài tập 13
Cho chùm 2-FSK (f2 − f1 = 1/T):
M = {s1 = +VPT cos(2πf1
t), s2 = +VPT cos(2πf2
t)}.
1) Tính SER và BER theo Eb/N0.
2) So với 2-PSK (Bài 12): cùng BER thì Eb/N0 của 2-FSK lớn hơn bao nhiêu dB?
Tính BER ở 8 [dB].
SoICT · HUST IT4593 – Buổi bài tập 03 15 / 19


![ce-bt03 trang 15](../assets/ce-bt03/p0015.webp)


## Trang 16 — Bài tập 14
<a id="p16"></a>

Bài tập 14
Cho chùm 4-PAM: M = {si = ai
A PT(t)}, ai ∈ {−3, −1, +1, +3}, nhãn Gray
00, 01, 11, 10 theo thứ tự tăng dần.
1) Tính dmin
, Es, Eb theo A, T và viết SER (tiệm cận hoặc chính xác) theo Eb/N0.
2) Tính BER (Gray) và giá trị khi Eb/N0 = 10 [dB].
Gợi ý: điểm ở rìa có 1 biên, điểm ở giữa có 2 biên; mỗi biên cách điểm dmin
/2 = A
√
T.
SoICT · HUST IT4593 – Buổi bài tập 03 16 / 19


![ce-bt03 trang 16](../assets/ce-bt03/p0016.webp)


## Trang 17 — Bài tập 15
<a id="p17"></a>

Bài tập 15
Cho chùm 16-QAM: s = ±(2m − 1)A ± (2n − 1)A j, m, n ∈ {1, 2} (mỗi trục là 4-PAM
±A, ±3A), nhãn Gray độc lập trên hai trục.
1) Vẽ vùng Voronoi của chùm. Quyết định có tách theo từng trục không?
2) Tính SER (tiệm cận) và BER (Gray) theo Eb/N0, biết Es = 10A^2 (đã chuẩn hóa
T = 1). So sánh với 4-PAM (Bài 14).
Gợi ý: SER = 1 − (1 − p)^2 ≈ 2p với p là SER trên một trục.
SoICT · HUST IT4593 – Buổi bài tập 03 17 / 19


![ce-bt03 trang 17](../assets/ce-bt03/p0017.webp)


## Trang 18 — Bài tập mô phỏng
<a id="p18"></a>

Bài tập mô phỏng
Dựa vào mã nguồn mẫu, mô phỏng QPSK với bộ lọc phối hợp:
1) Sinh chuỗi bit ngẫu nhiên, ánh xạ Gray, tạo s(t) và quan sát tín hiệu sau điều chế.
2) Cho r(t) qua bộ lọc phối hợp (hai nhánh I/Q), lấy mẫu tại t = (n + 1)T và quan sát chùm tín hiệu thu: không nhiễu rồi có AWGN (Eb/N0 = 4 [dB]).
3) Vẽ BER mô phỏng theo Eb/N0 (0, 2, . . . , 10 [dB]) và so sánh với BER lý thuyết
1
2
erfc
(√
Eb/N0
)
.
(Sinh viên sử dụng mã nguồn tham khảo trong lecture note, chạy code và giải thích kết quả.)
SoICT · HUST IT4593 – Buổi bài tập 03 18 / 19


![ce-bt03 trang 18](../assets/ce-bt03/p0018.webp)


## Trang 19 — Bài tập về nhà
<a id="p19"></a>

Bài tập về nhà
1) Vẽ trên cùng một đồ thị BER theo Eb/N0
(0–12 [dB], trục tung thang log) cho: 2-PSK
(Bài 12), 2-FSK và NRZ đơn cực (Bài 11, 13), 4-PAM/16-QAM Gray (Bài 14, 15). Nhận xét khoảng cách giữa các đường cong.
2) Mô phỏng Monte-Carlo cho 2-FSK (hai nhánh MF, so sánh ρ1 và ρ2
) và so sánh với
công thức ở Bài 13.
3) Viết hàm vẽ vùng quyết định ML bằng cách quét lưới (meshgrid, min theo khoảng cách) cho các chùm ở Bài 2, 3 và 16-QAM.
(Sinh viên nộp báo cáo gồm mã nguồn có chú thích và giải thích kết quả thu được.)
SoICT · HUST IT4593 – Buổi bài tập 03 19 / 19


![ce-bt03 trang 19](../assets/ce-bt03/p0019.webp)
