# BT01_KTTT_20261.pdf

- doc_id: `ce-bt01`
- nguồn: `communication-engineering/exercises/BT01_KTTT_20261.pdf`
- loại: exercise-slides
- số trang: 27
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

Nhập môn Kỹ thuật truyền thông
Buổi bài tập 01
Th.S Nguyễn Minh Quân
Trường Công nghệ Thông tin và Truyền thông, Đại học Bách khoa Hà Nội
ONE LOVE. ONE FUTURE.


![ce-bt01 trang 1](../assets/ce-bt01/p0001.webp)


## Trang 2 — Buổi bài tập 01
<a id="p2"></a>

Buổi bài tập 01
Tổng quan; Tín hiệu; Hệ thống truyền thông số
SoICT · HUST IT4593 – Buổi bài tập 01 2 / 27


![ce-bt01 trang 2](../assets/ce-bt01/p0002.webp)


## Trang 3 — Bài tập 1
<a id="p3"></a>

Bài tập 1
Cho hệ thống có băng thông B = 20 [MHz] và tỉ số tín hiệu trên nhiễu
SNR = 12 [dB].
1) Tính dung lượng kênh Shannon C.
2) Nếu SNR tăng thêm 3 [dB] (giữ nguyên B), dung lượng tăng bao nhiêu phần trăm?
3) Nếu băng thông tăng gấp đôi nhưng SNR giữ nguyên 12 [dB], dung lượng thay đổi thế nào? So sánh với câu b) và rút ra nhận xét.
SoICT · HUST IT4593 – Buổi bài tập 01 3 / 27


![ce-bt01 trang 3](../assets/ce-bt01/p0003.webp)


## Trang 4 — Bài tập 2
<a id="p4"></a>

Bài tập 2
Một kênh truyền sử dụng băng thông B = 8 [MHz], công suất tín hiệu thu
P = 20 [mW]. Nhiễu trắng có mật độ phổ công suất N0 = 2 · 10^(−10) [W/Hz].
1) Tính công suất nhiễu trong băng N = N0
B.
2) Tính SNR (dạng tuyến tính và dạng dB).
3) Tính dung lượng kênh theo công thức Shannon.
Lưu ý: SNR = P/(N0
B); N0
là mật độ phổ [W/Hz], không phải công suất [W].
SoICT · HUST IT4593 – Buổi bài tập 01 4 / 27


![ce-bt01 trang 4](../assets/ce-bt01/p0004.webp)


## Trang 5 — Bài tập 3
<a id="p5"></a>

Bài tập 3
So sánh tốc độ truyền dữ liệu lý
thuyết tối đa của ba hệ thống:
Hệ thống B [MHz] SNR [dB]
A 40 6
B 10 25
C 20 15
1) Tính dung lượng của từng hệ thống và sắp xếp theo thứ tự giảm dần.
2) Tính hiệu suất phổ C/B [bit/s/Hz] của từng hệ thống.
3) Hệ thống có hiệu suất phổ cao nhất có phải là hệ thống có dung lượng lớn nhất không? Giải thích.
SoICT · HUST IT4593 – Buổi bài tập 01 5 / 27


![ce-bt01 trang 5](../assets/ce-bt01/p0005.webp)


## Trang 6 — Bài tập 4
<a id="p6"></a>

Bài tập 4
Một nhóm sinh viên thiết kế liên kết backhaul vô tuyến cho trạm 5G với tốc độ dữ liệu mục tiêu 2 [Gbps].
1) Giả sử SNR = 25 [dB], tính băng thông tối thiểu cần thiết.
2) Nếu nhà mạng chỉ được cấp phép B = 100 [MHz], SNR tối thiểu (dB) phải là bao nhiêu?
3) Kết quả câu b) có khả thi trong thực tế không? Đề xuất hai hướng giải quyết.
SoICT · HUST IT4593 – Buổi bài tập 01 6 / 27


![ce-bt01 trang 6](../assets/ce-bt01/p0006.webp)


## Trang 7 — Bài tập 5
<a id="p7"></a>

Bài tập 5
Cho hệ thống có dung lượng kênh
R(B) = B log2
(
1 +
S
BN0
)
,
S
N0
= 2 · 10^7 [Hz] cố định.
1) Chứng minh R(B) đồng biến theo B. Từ đó, với B ∈ [Bmin, Bmax], chọn B tối ưu.
2) Tính R tại B = 1, 10 và 100 [MHz].
3) Tìm giới hạn R∞ = limB→∞
R(B).
Gợi ý: log2
(1 + x) ≈ x log2
e khi x đủ nhỏ (x → 0).
4) Vì sao tăng băng thông mãi không làm dung lượng tăng vô hạn?
SoICT · HUST IT4593 – Buổi bài tập 01 7 / 27


![ce-bt01 trang 7](../assets/ce-bt01/p0007.webp)


## Trang 8 — Bài tập 6
<a id="p8"></a>

Bài tập 6
Xây dựng hệ thống số với yêu cầu: tốc độ bit Rb = 34 [Mbps], băng thông
B = 20 [MHz], tần số trung tâm fc = 18 [GHz], độ trễ tối đa D = 500 [ms].
1) Tính hiệu suất phổ yêu cầu η = Rb/B [bit/s/Hz].
2) Theo Shannon, SNR tối thiểu (dB) để có thể đạt Rb là bao nhiêu?
3) Giả sử mỗi ký hiệu chiếm băng thông xấp xỉ bằng tốc độ ký hiệu Rs = Rb/k.
Xác định số tín hiệu m = 2^k nhỏ nhất của chùm tín hiệu.
4) Nếu liên kết đi qua một vệ tinh GEO (độ cao 35 786 [km]), độ trễ lan truyền trạm
→ vệ tinh → trạm là bao nhiêu? Yêu cầu D có được đáp ứng không?
SoICT · HUST IT4593 – Buổi bài tập 01 8 / 27


![ce-bt01 trang 8](../assets/ce-bt01/p0008.webp)


## Trang 9 — Bài tập 7
<a id="p9"></a>

Bài tập 7
Phần 1. Xét một cuộc gọi video trên điện thoại qua mạng 4G. Với mỗi khối: nguồn tin, mã hóa nguồn, mã hóa kênh, điều chế, kênh truyền, giải điều chế, giải mã kênh, giải mã nguồn, nơi nhận tin, hãy:
1) Mô tả chức năng của khối.
2) Chỉ ra một công nghệ/thuật toán cụ thể tương ứng (ví dụ: H.264 cho mã hóa nguồn video).
Phần 2. Một nhà mạng triển khai mạng ở vùng núi, kênh truyền có SNR ≈ 5 [dB].
3) Tính hiệu suất phổ tối đa C/B. Vì sao dung lượng ở đây bị hạn chế (liên hệ fading diện rộng/diện hẹp)?
4) Đề xuất ít nhất 3 giải pháp kỹ thuật hoặc kiến trúc để cải thiện hiệu năng.
SoICT · HUST IT4593 – Buổi bài tập 01 9 / 27


![ce-bt01 trang 9](../assets/ce-bt01/p0009.webp)


## Trang 10 — Bài tập 8
<a id="p10"></a>

Bài tập 8
Phân loại các tín hiệu sau theo 5 tiêu chí:
1) Điện áp điện tâm đồ (ECG) tại đầu ra cảm biến, trước bộ ADC.
2) File âm thanh WAV lấy mẫu 44,1 [kHz], 16 bit/mẫu.
3) x(t) = 3 cos(100πt) + 2 sin(60πt).
4) Nhiễu nhiệt tại đầu vào bộ khuếch đại máy thu.
5) x[n] = (0,5)^n với n ≥ 0, và x[n] = 0 với n < 0.
# Liên tục/Rời rạc Tương tự/Số Tuần hoàn? Năng lượng/Công suất
Tất định/Ngẫu
nhiên
1
2
3
4
5
SoICT · HUST IT4593 – Buổi bài tập 01 10 / 27


![ce-bt01 trang 10](../assets/ce-bt01/p0010.webp)


## Trang 11 — Bài tập 9
<a id="p11"></a>

Bài tập 9
Cho tín hiệu x(t) = cos(2π · 3000 t) + 0,5 cos(2π · 7000 t).
1) Xác định fmax
và tần số lấy mẫu tối thiểu theo định lý Nyquist–Shannon.
2) Lấy mẫu với fs = 10 [kHz]: thành phần 7 [kHz] sẽ “hiện” ở tần số nào sau khi khôi phục? Hậu quả đối với thành phần 3 [kHz] là gì?
3) Lấy mẫu với fs = 16 [kHz] và lượng tử hóa mỗi mẫu bằng 12 bit. Tính số mức lượng tử L và tốc độ bit Rb.
4) Để giảm Rb xuống còn 128 [kbps] mà vẫn không xảy ra aliasing, cần thay đổi tham số nào và thay đổi thế nào?
SoICT · HUST IT4593 – Buổi bài tập 01 11 / 27


![ce-bt01 trang 11](../assets/ce-bt01/p0011.webp)


## Trang 12 — Bài tập 10
<a id="p12"></a>

Bài tập 10
Cho A > 0, a > 0. Với mỗi tín hiệu dưới đây, xác định đó là tín hiệu năng lượng, tín hiệu công suất hay không thuộc loại nào. Tính năng lượng hoặc công suất (nếu có).
1) x1(t) = Ae^(−at)u(t), trong đó u(t) là hàm bước đơn vị (Heaviside):
u(t) =
{
0, t < 0,
1, t > 0.
2) x2(t) = Ae−a|t|
3) x3(t) = Ae^(−at), với mọi t ∈ R
4) x4(t) = A [u(t) − u(t − τ)] lặp lại tuần hoàn với chu kỳ T0 > τ
5) x5(t) = A ej(2πf0t+θ)
SoICT · HUST IT4593 – Buổi bài tập 01 12 / 27


![ce-bt01 trang 12](../assets/ce-bt01/p0012.webp)


## Trang 13 — Bài tập 11
<a id="p13"></a>

Bài tập 11
Các tín hiệu sau là tín hiệu năng lượng, tín hiệu công suất, hay không thuộc loại nào? Chứng minh.
1) x1(t) =
{
K t^(−1/3), t > 0
0, t ≤ 0
2) x2(t) =
{
K/t, t ≥ 1
0, t < 1
3) x3(t) =
{
K t^(−1/2), t > 0
0, t ≤ 0
SoICT · HUST IT4593 – Buổi bài tập 01 13 / 27


![ce-bt01 trang 13](../assets/ce-bt01/p0013.webp)


## Trang 14 — Bài tập 12
<a id="p14"></a>

Bài tập 12
Xác định đại lượng đặc trưng phù
hợp (năng lượng hay công suất) cho
các tín hiệu trong hình và tính giá trị của đại lượng đó.
(a) g1(t) = 3 trên [−2, 0),
g1(t) = 3e^(−t/3) với t ≥ 0, bằng 0 khi
t < −2.
(b) g2(t): sóng răng cưa tuần hoàn
chu kỳ 4, g2(t) = t trên (−2, 2).
−2 3 6 9
3
3e^(−t/3)
(a) g1(t)
−6 −2 2 6
−2
2 (b) g2(t)
SoICT · HUST IT4593 – Buổi bài tập 01 14 / 27


![ce-bt01 trang 14](../assets/ce-bt01/p0014.webp)


## Trang 15 — Bài tập 13
<a id="p15"></a>

Bài tập 13
Trong các tín hiệu sau, tín hiệu nào là tín hiệu năng lượng? (Có thể chọn nhiều đáp án)
A. x1(t) = cos(4πt) u(t)
B. x2(t) = e−2|t| cos(10πt)
C. x3(t) =
1
1 + t^2
D. x4(t) = t e^(−t)2
E. x5(t) = u(t)
F. x6(t) = e^(−t), t ∈ R
SoICT · HUST IT4593 – Buổi bài tập 01 15 / 27


![ce-bt01 trang 15](../assets/ce-bt01/p0015.webp)


## Trang 16 — Bài tập 14
<a id="p16"></a>

Bài tập 14
Cho tín hiệu x(t) như hình. Vẽ dạng
các tín hiệu sau (ghi rõ các điểm mốc
trên trục thời gian):
1) x(−t) b) x(t − 1)
3) x(2t + 2) d) x(1 − t/2)
5) Viết biểu thức giải tích từng đoạn
của x(2t + 2). 1 2 3
1
2
t
x(t)
SoICT · HUST IT4593 – Buổi bài tập 01 16 / 27


![ce-bt01 trang 16](../assets/ce-bt01/p0016.webp)


## Trang 17 — Bài tập 15
<a id="p17"></a>

Bài tập 15
Cho tín hiệu g(t) như hình. Vẽ các phiên bản biến đổi:
a) g(t − 3) b) g(t + 2) c) g(2t) d) g(4 − t)
2 6 8 12
−1
0.5
t
g(t)
SoICT · HUST IT4593 – Buổi bài tập 01 17 / 27


![ce-bt01 trang 17](../assets/ce-bt01/p0017.webp)


## Trang 18 — Bài tập 16
<a id="p18"></a>

Bài tập 16
Cho chuỗi bit uT = (01101100 . . .) với tốc độ bit Rb = 2 [Mbps], mức điện áp V.
1) Tính Tb. Vẽ s(t) sử dụng: NRZ lưỡng cực, NRZ đơn cực, RZ lưỡng cực, RZ đơn cực (quy ước bit 1 → mức dương).
2) Tính năng lượng của mỗi tín hiệu trong chùm và năng lượng trung bình mỗi bit
Eb cho cả 4 dạng sóng (giả thiết bit 0/1 đồng xác suất).
3)
t
0 1 1 0 1 1 0 0
1Tb 2Tb 3Tb 4Tb 5Tb 6Tb 7Tb 8Tb
+V
−V
SoICT · HUST IT4593 – Buổi bài tập 01 18 / 27


![ce-bt01 trang 18](../assets/ce-bt01/p0018.webp)


## Trang 19 — Bài tập 17
<a id="p19"></a>

Bài tập 17
Cho uT = (01101100 . . .), Rb = 2 [Mbps]. Gán nhãn tự nhiên (m = 2: 0 → s1,
1 → s2; m = 4: 00 → s1, 01 → s2, 10 → s3, 11 → s4). Vẽ dạng sóng truyền cho:
- 2-PSK: s1,2(t) = ±VPT(t) cos(2πf0
t), f0 = 4 [MHz]
- 4-ASK: {+3V, +V, −V, −3V} · PT(t) sin(2πf0 t), f0 = 4 [MHz]
- 4-PSK: {cos, sin, − cos, − sin} như (3.22), f0 = 4 [MHz]
- 2-FSK: f1 = 4 [MHz] cho bit 0, f2 = 6 [MHz] cho bit 1
1) Với mỗi sơ đồ, xác định T và số chu kỳ sóng mang trong một ký hiệu.
2) Liệt kê dãy tín hiệu si(t) được phát.
SoICT · HUST IT4593 – Buổi bài tập 01 19 / 27


![ce-bt01 trang 19](../assets/ce-bt01/p0019.webp)


## Trang 20 — Bài tập 18
<a id="p20"></a>

Bài tập 18
Xét chùm 4-PAM:
M = {s1 = −3VPT(t), s2 = −VPT(t), s3 = +VPT(t), s4 = +3VPT(t)},
Rb = 2 [Mbps].
1) Tính k, chu kỳ ký hiệu T và tốc độ ký hiệu Rs.
2) Với gán nhãn tự nhiên 00 → s1, 01 → s2, 10 → s3, 11 → s4, vẽ s(t) cho uT = (01101100 . . .).
3) Đề xuất gán nhãn Gray cho chùm trên và vẽ lại s(t).
4) Bộ thu thường nhầm một ký hiệu sang ký hiệu lân cận. Với mỗi cách gán nhãn, nếu s2 bị nhầm thành s3 thì có bao nhiêu bit lỗi? Gán nhãn nào tốt hơn?
Vì sao?
5) Tính năng lượng trung bình mỗi ký hiệu Es và mỗi bit Eb.
SoICT · HUST IT4593 – Buổi bài tập 01 20 / 27


![ce-bt01 trang 20](../assets/ce-bt01/p0020.webp)


## Trang 21 — Bài tập 19
<a id="p21"></a>

Bài tập 19
Hình bên là chùm 4-PSK với cách gán nhãn trong bài giảng (Hình 3.8).
1) Tính khoảng cách Hamming giữa các cặp nhãn của các điểm kề nhau trên đường tròn.
Cách gán nhãn này có phải gán nhãn Gray không?
2) Đề xuất gán nhãn Gray. Kiểm tra lại câu a).
3) Với gán nhãn Gray ở câu b), cho
uT = (10011100 . . .). Liệt kê pha sóng mang của từng ký hiệu (dạng cos(2πf0 t − φ)).
4) Có tất cả bao nhiêu cách gán nhãn Gray cho chùm 4 điểm trên đường tròn?
cos
sin
00 s1
01
s2
10
s3
11
s4
SoICT · HUST IT4593 – Buổi bài tập 01 21 / 27


![ce-bt01 trang 21](../assets/ce-bt01/p0021.webp)


## Trang 22 — Bài tập 20
<a id="p22"></a>

Bài tập 20
Cho không gian Hamming H4.
1) H4 có bao nhiêu véc-tơ? Liệt kê theo thứ tự nhị phân.
2) Tính khoảng cách Hamming giữa: (0000) và (1111); (1010) và (0101); (1100) và
(1010).
3) Có bao nhiêu cặp véc-tơ trong H4 có dH = 1? Có bao nhiêu cặp có dH = 2?
4) Tổng quát hóa: chứng minh số cặp véc-tơ trong Hk có dH = d là 2^(k−1)
(
k
d
)
. Kiểm
tra lại với H3 (bài giảng).
5) Vì sao có thể coi Hk như các đỉnh của một siêu lập phương k chiều? Cạnh của siêu lập phương ứng với điều gì?
SoICT · HUST IT4593 – Buổi bài tập 01 22 / 27


![ce-bt01 trang 22](../assets/ce-bt01/p0022.webp)


## Trang 23 — Bài tập 21
<a id="p23"></a>

Bài tập 21
Một hệ thống sử dụng chùm 8-PSK (8 điểm cách đều nhau trên đường tròn) để truyền dữ liệu với Rb = 12 [Mbps].
1) Xác định số bit k mỗi ký hiệu, chu kỳ ký hiệu T và tốc độ ký hiệu Rs.
2) Liệt kê không gian Hamming Hk tương ứng.
3) Đề xuất một gán nhãn nhị phân sao cho mọi cặp điểm kề nhau (kể cả cặp
“đầu–cuối” của vòng tròn) chỉ khác nhau 1 bit.
4) Giả sử thay bằng 16-PSK với cùng Rs: tốc độ bit mới là bao nhiêu? Cái giá phải trả là gì?
SoICT · HUST IT4593 – Buổi bài tập 01 23 / 27


![ce-bt01 trang 23](../assets/ce-bt01/p0023.webp)


## Trang 24 — Bài tập 22
<a id="p24"></a>

Bài tập 22
Ứng dụng truyền nhạc số: tín hiệu âm thanh stereo (2 kênh) có fmax = 20 [kHz] được lấy mẫu ở fs = 44,1 [kHz], lượng tử hóa 16 bit/mẫu.
1) Kiểm tra điều kiện Nyquist. Tính số mức lượng tử L và tốc độ bit Rb của dòng dữ liệu.
2) Dòng bit được truyền bằng 8-PAM. Tính T và Rs.
3) Kênh truyền có B = 500 [kHz], SNR = 20 [dB]. Theo Shannon, có thể truyền dòng bit này không?
4) Nếu nâng cấp lên chuẩn 48 [kHz]/24 bit (stereo), kênh trên còn đủ không?
5) Nếu không đủ ở câu d), đề xuất cách xử lý dựa trên các khối của sơ đồ hệ thống truyền thông (Chương 1).
SoICT · HUST IT4593 – Buổi bài tập 01 24 / 27


![ce-bt01 trang 24](../assets/ce-bt01/p0024.webp)


## Trang 25 — Bài tập 23
<a id="p25"></a>

Bài tập 23
Chuỗi uT = (1011001110) được truyền qua kênh có nhiễu, phía thu nhận được
ˆ
uT = (1001011100).
1) Tính khoảng cách Hamming dH(uT, ˆ
uT). Xác định vị trí các bit lỗi.
2) Ước lượng tỉ lệ lỗi bit (BER). Mẫu 10 bit có đủ để đánh giá BER ≈ 10^(−6) không?
Cần khoảng bao nhiêu bit?
3) Để chống lỗi, mỗi bit được lặp 3 lần (0 → 000, 1 → 111), phía thu quyết định theo đa số. Khoảng cách Hamming tối thiểu giữa hai từ mã là bao nhiêu? Mã này phát hiện được tối đa bao nhiêu lỗi, sửa được bao nhiêu lỗi trong một từ mã?
4) Giải mã các từ nhận được: 010, 110, 111, 100. Đánh đổi của mã lặp là gì?
SoICT · HUST IT4593 – Buổi bài tập 01 25 / 27


![ce-bt01 trang 25](../assets/ce-bt01/p0025.webp)


## Trang 26 — Bài tập mô phỏng
<a id="p26"></a>

Bài tập mô phỏng
Sử dụng MATLAB/Python (randn, hist, trapz, xcorr, fft, fftshift, mean, var) để thực hiện:
1) Vẽ PDF lý thuyết của phân phối Gaussian với kỳ vọng µ = 1 và phương sai σ^2 = 0,5.
2) Sinh N = 10^5 mẫu Gaussian. Ước lượng m = 1
N
∑
i
Xi
và s2 = 1
N
∑
i
(Xi − m)^2, so
sánh với µ, σ^2.
3) Vẽ histogram chuẩn hóa chồng lên PDF lý thuyết với N ∈ {10^2, . . . , 10^6}. Vẽ |m − µ| theo N (thang log) và nhận xét tốc độ hội tụ.
4) Tính và vẽ hàm tự tương quan. Giải thích giá trị tại τ = 0 và τ ̸= 0.
5) Vẽ mật độ phổ công suất (qua FFT). Vì sao gọi là nhiễu “trắng”?
6) Sinh 10^4 bit ngẫu nhiên, tạo dạng sóng NRZ lưỡng cực (V = 1, 8 mẫu/bit), cộng nhiễu
Gaussian với σ^2 ∈ {0,1; 0,5; 1}. Vẽ dạng sóng phát/thu, quyết định bit theo dấu của mẫu giữa bit và ước lượng BER.
(Sinh viên sử dụng mã nguồn tham khảo trong lecture note, chạy code và giải thích kết quả.)
SoICT · HUST IT4593 – Buổi bài tập 01 26 / 27


![ce-bt01 trang 26](../assets/ce-bt01/p0026.webp)


## Trang 27 — Bài tập về nhà
<a id="p27"></a>

Bài tập về nhà
Phần A – Các phân phối xác suất (cùng µ = 0, σ^2 = 1, N = 10^5):
X_gauss = randn(N,1);
X_uniform = rand(N,1)*sqrt(12) - sqrt(12)/2;
X_laplace = sign(rand(N,1)-0.5).*log(rand(N,1))/sqrt(2);
X_rayl = raylrnd(1/sqrt(2),[N,1]); % kiem tra lai sigma^2
1) Vẽ PDF thực nghiệm của 4 phân phối trên cùng đồ thị; so sánh hình dạng, tính đối xứng.
2) Kiểm tra phương sai thực nghiệm của X_rayl: có đúng bằng 1 không? Giải thích.
3) Tính và so sánh hàm tự tương quan, PSD của 4 quá trình. Nhận xét.
Phần B – Truyền thông số:
4) Vẽ C(B) theo Shannon với S/N0 = 2 · 10^7 [Hz], B ∈ [0,1; 500] [MHz], kèm tiệm cận R∞
(Bài 5).
5) Viết hàm s = linecode(u, type, Rb, V) sinh Bi-NRZ, Uni-NRZ, Bi-RZ, Uni-RZ; kiểm tra với uT = (01101100).
(Sinh viên nộp báo cáo gồm mã nguồn có chú thích và giải thích kết quả thu được.)
SoICT · HUST IT4593 – Buổi bài tập 01 27 / 27


![ce-bt01 trang 27](../assets/ce-bt01/p0027.webp)
