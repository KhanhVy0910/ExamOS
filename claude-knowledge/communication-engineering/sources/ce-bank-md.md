# IT4593_Ngan_hang_cau_hoi_tong_hop.md

- doc_id: `ce-bank-md`
- nguồn: `communication-engineering/exercises/IT4593_Ngan_hang_cau_hoi_tong_hop.md`
- loại: question-bank
- origin: extracted (nguyên văn)

<a id="p1"></a>

# IT4593 — Ngân hàng câu hỏi tổng hợp

> Tổng hợp từ 14 PDF được gửi trong cuộc trò chuyện. Không thêm đáp án do yêu cầu ban đầu là gom câu hỏi. Những câu/cụm câu có nội dung lặp được giữ theo nguồn để dễ đối chiếu năm thi; các phần khó đọc được đánh dấu, không tự đoán.

## Cách sử dụng và lưu ý

- Các quiz MOOC có lớp văn bản PDF: nội dung được trích xuất trực tiếp; một số công thức toán có thể bị tách dòng do bố cục PDF.
- Các đề chụp màn hình/scan: nội dung bên dưới được nhận dạng từ ảnh (OCR tiếng Việt + kiểm tra bằng mắt ở những trang đọc rõ). OCR có thể sai dấu, ký hiệu, chỉ số và công thức; xem lại trang PDF gốc khi gặp ký hiệu quan trọng.
- Những câu xuất hiện ở nhiều năm không bị xóa. Có thể nhận ra một số chủ đề lặp lại: cấu trúc hệ thống truyền thông; băng thông; AWGN/SNR; Nyquist và aliasing; matched filter; Gram–Schmidt; ISI; PAM/ASK/PSK/FSK; tốc độ bit/tốc độ ký hiệu; không gian Hamming và Gray labeling; năng lượng/công suất tín hiệu; không gian tín hiệu/cơ sở trực chuẩn.
- Không suy ra đáp án chính thức từ dấu tròn/đánh dấu trên ảnh chụp; file này ưu tiên lưu câu hỏi và lựa chọn.

## Mục lục

- [Chương 1 — Quiz 1 (MOOC)](#chng-1--quiz-1-mooc )
- [Chương 2 — Quiz C2 (MOOC)](#chng-2--quiz-c2-mooc )
- [Chương 3 — Quiz 03 / Quiz_w3 (MOOC)](#chng-3--quiz-03--quizw3-mooc )
- [Chương 4 — Quiz 4 (MOOC)](#chng-4--quiz-4-mooc )
- [Chương 5 — Quiz luyện tập (MOOC)](#chng-5--quiz-luyn-tp-mooc )
- [Chương 7 — Quiz C7 (MOOC)](#chng-7--quiz-c7-mooc )
- [Tài liệu ôn tập tổng hợp](#ti-liu-n-tp-tng-hp )
- Đề chữa các kỳ — bộ câu hỏi tổng hợp
- Cuối kỳ 2021 (2021-1)
- Cuối kỳ 2022 (2022-1)
- Cuối kỳ 2023 (2023-1)
- Cuối kỳ 2023 (2023-2)
- Giữa kỳ 2022 (2022-1)
- Giữa kỳ 2023 (2023-1)

---

# Phần A — Quiz MOOC và tài liệu có văn bản trích xuất được

## Chương 1 — Quiz 1 (MOOC)

*Nguồn: `Quiz-1-_-Bài-tập-luyện-tập-Chương-1-_-IT4593-Courseware-_-MOOC-daotao.ai.pdf`*

---

Quiz 1
Homework due Sep 28, 2025 23:59 +07
Câu 1: Khái niệm viễn thông (telecommunication) được hiểu là gì?
Câu 2: Quá trình số hóa (digitization) để chuyển tín hiệu tương tự (analog) sang tín hiệu số (digital) bao gồm mấy bước chính?
Câu 3: Trong kiến trúc cơ bản của hệ thống truyền thông số, mục đích chính của khối "Mã hóa nguồn" (Source Coding) là gì?
Course
CHƯƠNG 1: GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG
Bài tập luyện tập Chương 1
Quiz 1
Quá trình truyền đạt và chia sẻ thông tin giữa các cá nhân nhằm đạt được sự thấu hiểu lẫn nhau.
Quá trình chuyển dữ liệu thành trải nghiệm liền mạch trong mọi kịch bản số của đời sống hiện đại.
Quá trình truyền tải và trao đổi thông tin giữa hai hay nhiều điểm cách xa nhau thông qua các phương tiện kỹ thuật như sóng vô tuyến, cáp
quang, hoặc mạng Internet.
Quá trình mã hóa và giải mã dữ liệu để tăng cường bảo mật lớp vật lý.

Hai bước: Lấy mẫu và Mã hóa.
Ba bước: Lấy mẫu, Lượng tử hóa và Mã hóa.
Bốn bước: Thu thập, Tổ chức dữ liệu, Tóm tắt và Phân tích.
Một bước: Lượng tử hóa.

Thêm vào các bit dư thừa để giúp phát hiện và sửa lỗi có thể xảy ra trong quá trình truyền tín hiệu qua kênh.
Loại bỏ phần dư thừa (redundancy) để giảm thiểu số bit cần thiết để biểu diễn tín hiệu đã số hóa.
Chuyển đổi tín hiệu từ dạng tương tự sang tín hiệu số.
Phân tách tín hiệu thành các thành phần đồng pha và vuông pha.
9/25/25, 10:04 AM
Quiz 1 | Bài tập luyện tập Chương 1 | IT4593 Courseware | MOOC daotao.ai
1/6



---

Câu 4: Khối "Giải mã kênh" (Channel Decoding) ở phía thu có vai trò gì?
Câu 5: Thế hệ mạng truyền thông di động nào là thế hệ đầu tiên chuyển từ việc sử dụng tín hiệu tương tự (analog) sang sử dụng tín hiệu kỹ thuật số
(digital)?
Câu 6: Một trong những đặc trưng nổi bật của mạng 5G là gì?

Khôi phục lại dữ liệu gốc từ dạng nén về dạng đầy đủ ban đầu (Giải mã nguồn).
Phát hiện và sửa lỗi trong tín hiệu đã được mã hóa kênh bằng cách sử dụng các bit dư thừa.
Tối đa hóa tỷ lệ tín hiệu so với nhiễu tại thời điểm lấy mẫu.
Chuyển đổi các giá trị biên độ liên tục của tín hiệu lấy mẫu thành các giá trị rời rạc.

1G.
2G.
3G.
4G.

Tốc độ tối đa lên tới 2.4kbps, chỉ hỗ trợ gọi thoại tương tự.
Là thế hệ mạng dựa trên hệ thống toàn cầu cho thông tin di động (GSM).
Tốc độ truyền dữ liệu lên tới 10 Gbps và thời gian truyền lan (latency) là 1 ms.
Cung cấp tốc độ lên tới 100Mbps - 1Gbps, mở ra kỷ nguyên xem video trực tuyến chất lượng cao.

9/25/25, 10:04 AM
Quiz 1 | Bài tập luyện tập Chương 1 | IT4593 Courseware | MOOC daotao.ai
2/6



---

Câu 7: Trong truyền thông vệ tinh, loại vệ tinh nào hoạt động ở độ cao từ 200 đến 2.000 km và có đặc điểm độ trễ rất thấp (dưới 50 ms)?
Câu 8: Cho hệ thống có băng thông B = 20 [MHz], tỉ số tín hiệu trên nhiễu SNR=30 [dB]. Tính dung lượng kênh?
Câu 9: Một kênh truyền sử dụng băng thông B = 10 [MHz] với công suất tín hiệu truyền là P = 100 [mW], nhiễu trắng có mật độ phổ công suất
 [W/Hz]. Tính dung lượng kênh theo công thức Shannon.
Câu 10: Một sinh viên nghiên cứu mạng 5G với tốc độ truyền dữ liệu kỳ vọng là 1.5 [Gbps]. Giả sử SNR = 35 [dB], hãy tính băng thông tối thiểu cần
thiết để đạt tốc độ này.
GEO (Geostationary Earth Orbit).
MEO (Medium Earth Orbit).
LEO (Low Earth Orbit).
GPS (Global Positioning System).

199.345 [Mbps]
99.084 [Mbps]
99.084 [bps]
199.345 [bps]

=
𝑁0
10−9
132.88 [Mbps]
34.59 [Mbps]
132.88 [bps]
34.59 [bps]

130 [Hz]
291 [MHz]
9/25/25, 10:04 AM
Quiz 1 | Bài tập luyện tập Chương 1 | IT4593 Courseware | MOOC daotao.ai
3/6



---

Câu 11. Tín hiệu rời rạc là tín hiệu có
Câu 12. Chọn những lý do trong truyền thông hiện đại, hầu hết các hệ thống đều ưu tiên sử dụng tín hiệu số thay vì tín hiệu tương tự?
Câu 13. Trong các loại vệ tinh sau, vệ tinh nào có độ trễ cao nhất?
130 [MHz]
291 [Hz]

Thời gian liên tục, biên độ rời rạc.
Thời gian rời rạc, biên độ liên tục.
Thời gian liên tục, biên độ liên tục.
Thời gian rời rạc, biên độ rời rạc.

Tín hiệu số có thể dễ dàng xử lý trên máy tính.
Tín hiệu số có khả năng chống nhiễu cao.
Tín hiệu số có khả năng chống nhiễu hoàn toàn.
Tín hiệu số có thể được truyền đi nhanh hơn tín hiệu tương tự.

GEO (geostationary earth orbit).
MEO (medium earth orbit).
LEO (low earth orbit).
Cả ba loại vệ tinh có độ trễ ngang nhau.
9/25/25, 10:04 AM
Quiz 1 | Bài tập luyện tập Chương 1 | IT4593 Courseware | MOOC daotao.ai
4/6



---

Câu 14. Kỹ thuật trải phổ nào được sử dụng trong công nghệ truyền thông Bluetooth?
Câu 15. Trong các phát biểu sau đây về quá trình lượng tử hóa (quantization), phát biểu nào là không chính xác?
Câu 16. Trước khi truyền tín hiệu, người ta thường sử dụng bộ lọc thông thấp để loại bỏ các thành phần tần số cao không cần thiết. Trong các phát
biểu dưới đây, phát biểu nào là không chính xác?

DSSS (Direct Sequence Spread Spectrum).
FHSS (Frequency Hopping Spread Spectrum).
OFDM (Orthogonal Frequency Division Multiplexing).
CDMA (Code Division Multiple Access).

Lượng tử hóa biến tín hiệu có biên độ liên tục thành tín hiệu có biên độ rời rạc với số mức hữu hạn.
Giảm kích thước bước lượng tử (quantization step) sẽ làm giảm sai số lượng tử trung bình.
Khi số bit lượng tử hóa tăng, tỉ số tín hiệu trên nhiễu lượng tử (SQNR) cũng tăng.
Khi số mức lượng tử giảm, độ chính xác biểu diễn tăng do nhiễu lượng tử giảm.

Khi tín hiệu lấy mẫu thỏa mãn định lý Shannon–Nyquist, bộ lọc thông thấp có thể được dùng để tái tạo lại tín hiệu ban đầu.
Bộ lọc thông thấp giúp loại bỏ các thành phần tần số nằm ngoài dải quan tâm, từ đó tránh lãng phí băng thông mà không làm mất thông tin
cần truyền.
Bộ lọc thông thấp có thể loại bỏ hoàn toàn mọi thành phần nhiễu trong tín hiệu.
Bộ lọc thông thấp luôn đảm bảo tín hiệu sau lọc không bị méo dạng.

9/25/25, 10:04 AM
Quiz 1 | Bài tập luyện tập Chương 1 | IT4593 Courseware | MOOC daotao.ai
5/6



---

Câu 17 [Mở rộng]. Mã Hamming (7, 4) là một mã khối thêm vào 4 bit thông tin gốc 3 bit kiểm tra chẵn lẻ, giúp phát hiện và sửa được lỗi 1 bit trong
quá trình truyền. Trong sơ đồ khối cơ bản của một hệ thống truyền thông, mã Hamming (7, 4) có thể thuộc về khối nào?
Câu 18: Giả sử trong quá trình lượng tử hoá sử dụng n bit, tín hiệu có giá trị nằm trong khoảng
 với
. Khi đó sai số lượng tử tối
đa là:
Mã hóa nguồn.
Mã hóa kênh.
Giải mã nguồn.
Giải mã kênh.

[
;
]
𝑥min 𝑥max
𝐵=
−
𝑥max
𝑥min
𝐵
2𝑛
𝐵
2𝑛
𝐵
𝑛2
𝐵
2𝑛+1
9/25/25, 10:04 AM
Quiz 1 | Bài tập luyện tập Chương 1 | IT4593 Courseware | MOOC daotao.ai
6/6

---

## Chương 2 — Quiz C2 (MOOC)

*Nguồn: `Quiz C2 _ Bài tập luyện tập Chương 2 _ Chương trình học của IT4593 _ MOOC daotao.ai.pdf`*

---

Câu 1: Đặc điểm nào sau đây mô tả chính xác một (continuous-time signal)?
Câu 2: Khác biệt chính giữa tín hiệu (analog) và tín hiệu (digital) nằm ở yếu tố nào?
Câu 3: Quá trình chuyển đổi một tín hiệu tương tự liên tục thành một tín hiệu số (digital) bao gồm những bước nào sau đây?
Câu 4: Đặc điểm nào sau đây là ưu điểm nổi bật của (wired channel) so với kênh không dây?
Khóa học
CHƯƠNG 2: TÍN HIỆU
Bài tập luyện tập Chương 2
Tín hiệu chỉ được xác định tại những thời điểm rời rạc.
Tín hiệu chỉ được mô tả bằng chuỗi bit nhị phân.
Tín hiệu có giá trị xác định tại mọi thời điểm trong một khoảng thời gian liên tục.
Biên độ của tín hiệu chỉ nhận một tập hợp hữu hạn các giá trị.
Tín hiệu tương tự có miền thời gian liên tục; tín hiệu số có miền thời gian rời rạc.
Tín hiệu tương tự có biên độ liên tục; tín hiệu số có biên độ chỉ nhận một tập hợp hữu hạn các giá trị.
Tín hiệu tương tự dễ xử lý bằng máy tính hơn.
Tín hiệu số không bị ảnh hưởng bởi nhiễu.
Đồng bộ pha, Lọc thông thấp, và Mã hóa.
Lấy mẫu, Lượng tử hóa, và Mã hóa.
Chuẩn hóa, Biến đổi Fourier, và Lấy mẫu.
Biến đổi Fourier và Lọc phối hợp.
18:09 7/10/25
Quiz C2 | Bài tập luyện tập Chương 2 | Chương trình học của IT4593 | MOOC daotao.ai
1/5



---

Câu 5: Một tín hiệu
. Tần số lấy mẫu tối thiểu theo định lý Nyquist là bao nhiêu ?
Câu 6: Phát biểu nào sau đây là đúng về tín hiệu công suất:
Câu 7: Tín hiệu nào dưới đây là tín hiệu công suất?
Linh hoạt, dễ triển khai, phạm vi rộng.
Độ tin cậy cao và khả năng truyền tải dữ liệu với băng thông rất lớn (ví dụ: cáp quang).
Dễ bị nhiễu từ các nguồn sóng khác và các yếu tố môi trường.
Dễ bị nghe trộm hoặc đánh cắp dữ liệu.
x (t) = cos (8πt) + cos (14πt) + co
(8πt)
s2
8 Hz.
7 Hz.
14 Hz.
16 Hz.
Tín hiệu công suất là tín hiệu tuần hoàn.
Công suất của tín hiệu công suất được tính bằng công thức
=
|
(t)| dt
PT
limT→∞1
T ∫
T
2
−T
2
g2
Tín hiệu tuần hoàn là tín hiệu công suất
Một tín hiệu vừa có thể là tín hiệu năng lượng vừa có thể là tín hiệu công suất.
s (t) = 2
(2π
t)
cos2
f0
 (hằng số khác 0)
s (t) = const
s (t) = ej2π
t
f0
s (t) =
(t)
PT
18:09 7/10/25
Quiz C2 | Bài tập luyện tập Chương 2 | Chương trình học của IT4593 | MOOC daotao.ai
2/5



---

Câu 8: Một hệ thống truyền thông số đang truyền một chuỗi dữ liệu nhị phân với tốc độ bit
. Tính khoảng thời gian tồn tại
 của mỗi bit
trong quá trình truyền.
Câu 9: Một tín hiệu tương tự có tần số cao nhất là
. Nếu tần số lấy mẫu là
 thì điều gì sẽ xảy ra?
Câu 10: Xác định và tính năng lượng/công suất của tín hiệu
,
.
Câu 11: Cho tín hiệu
 nếu
 ngược lại.
Phổ biên độ
 của tín hiệu
 là
= 8 Mbps
Rb
Tb
0.125 μs
0.125 s
125 ns
125 ps
= 16 kHz
fmax
= 16 kHz
fs
Tín hiệu đầu ra khôi phục được bình thường.
Đầu ra không thu được gì cả.
Không thể khôi phục được tín hiệu gốc.
Xảy ra hiện tượng chồng phổ.
x (t) = Ae−at A > 0, a > 0
A2
a
A2
2a
Là tín hiệu năng lượng.
Là tín hiệu công suất.
x (t) = rect (t) = 1,
−
≤t ≤
;
0,
1
2
1
2
|X (f) |
x (t)
|X (f) | = sin (πf)
πf
|X (f) | =
, f ≠0; 1, f = 0
sin (πf)
πf
|X (f) | =
, f ≠0; 1, f = 0
∣
∣∣sin (πf)
πf
∣
∣∣
18:09 7/10/25
Quiz C2 | Bài tập luyện tập Chương 2 | Chương trình học của IT4593 | MOOC daotao.ai
3/5



---

Câu 12: Trong các tín hiệu sau đây, những tín hiệu nào là tín hiệu năng lượng?
Câu 13: Giả sử ta muốn lưu trữ một tín hiệu liên tục
 trên máy tính. Ta thực hiện quá trình lấy mẫu với chu kỳ lấy mẫu
, thu được dãy
Trong các phát biểu dưới đây, những phát biểu nào là chính xác?
Câu 14: Cho tín hiệu năng lượng
 có năng lượng là
.
Năng lượng của tín hiệu
 là:
|X (f) | = 1
(t) = sin (2πt)
x1
(t) = sin (2πt)
x2
e−|t|
(t) =
x3
e−t2
(t) = t
x4
e−|t|
x (t)
> 0
Ts
x [n] = x (n
) ,  n ∈Z.
Ts
Nếu
 là một tín hiệu tuần hoàn thì
 cũng là một tín hiệu tuần hoàn.
x (t)
x [n]
Nếu tần số lớn nhất trong phổ của
 là
 thì tần số lấy mẫu nhỏ nhất để tránh hiện tượng nhiễu lấy mẫu (aliasing) là
.
x (t)
fmax
2fmax
Nếu
 là một tín hiệu năng lượng thì
 cũng là một tín hiệu năng lượng.
x (t)
x [n]
Nếu
 là một tín hiệu tuần hoàn thì
 cũng là một tín hiệu tuần hoàn.
x [n]
x (t)
x (t)
E
y (t) = x (2t −3)
E
E
2
E
4
2E
18:09 7/10/25
Quiz C2 | Bài tập luyện tập Chương 2 | Chương trình học của IT4593 | MOOC daotao.ai
4/5



---

Câu 15: Cho hai tín hiệu năng lượng
 và
 thỏa mãn
. Trong các tín hiệu sau đây, những tín hiệu nào là tín hiệu năng lượng?
Câu 16: Trong các phát biểu sau đây, những phát biểu nào là chính xác?
Câu 17: Cho tín hiệu
. Tần số lấy mẫu tối thiểu cần thiết theo định lý Nyquist là bao nhiêu?
Câu 18: Trong các tín hiệu sau đây, những tín hiệu nào là tín hiệu tuần hoàn?
x (t)
y (t)
x (t) , y (t) > 0, ∀t ∈R
x (t) + y (t)
2x (t) + 3y (t) ⋅e−2|t|
x (t) ⋅sin (2πt)
3x (t) + 1
Tín hiệu tuần hoàn là tín hiệu công suất.
Tín hiệu tuần hoàn là tín hiệu năng lượng.
Nếu
 là một tín hiệu công suất thì
 cũng là một tín hiệu công suất.
x (t)
x (2t)
Tồn tại tín hiệu năng lượng
 thỏa mãn
.
x (t)
x (t) = L > 0
limt→+∞
x (t) = 3 cos (2πt) + 4 sin (3πt) −cos(4πt +
)
π
6
1
1.5
4
2
x (t) = 2 cos (2t) + 3 sin (2t) ,  ∀t ∈R
x [n] = 2 cos (2n) −sin (2n) ,  ∀n ∈Z
x (t) =
(2πt) ,  ∀t ∈R
cos2
x [n] =
(
+
) ,  ∀n ∈Z
cos3
nπ
2
π
3
18:09 7/10/25
Quiz C2 | Bài tập luyện tập Chương 2 | Chương trình học của IT4593 | MOOC daotao.ai
5/5

---

## Chương 3 — Quiz 03 / Quiz_w3 (MOOC)

*Nguồn: `Quiz_w3.pdf`*

---

Homework due Oct 26, 2025 23:59 +07
Completed
Câu 1: Trong hệ thống truyền thông kỹ thuật số, chuỗi dữ liệu nhị phân được đặc trưng bởi tốc độ truyền dòng bit
. Thời gian tồn tại của mỗi bit
được xác định như thế nào?
Câu 2: Cho một chùm tín hiệu
 gồm
 tín hiệu được sử dụng để truyền  bit dữ liệu đồng thời. Mối quan hệ giữa số lượng tín hiệu
 và số bit  là gì,
và khoảng thời gian tồn tại của mỗi ký hiệu  là bao nhiêu?
Câu 3: Trong không gian Hamming, khoảng cách Hamming
 giữa hai véc-tơ nhị phân  và  có cùng độ dài được định nghĩa là gì?
Course
CHƯƠNG 3: CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
Bài tập luyện tập Chương 3
Rb
Tb
=
Tb
Rb
=
Tb
1
Rb
=
Tb
Rb
2
=
Tb
2
Rb
M
m
k
m
k
T
m =
, T = k
k2
m =
, T =
2k
Tb
k
m =
, T = k
2k
Tb
m = k
, T =
Tb
2k
(u, v)
dH
u
v
Tổng bình phương các phần tử khác nhau
Số lượng vị trí mà tại đó hai chuỗi có cùng giá trị
Số lượng vị trí mà tại đó hai chuỗi khác nhau
Khoảng cách Euclid giữa hai véc-tơ



---

Câu 4: Đại lượng nào sau đây là một trong những chỉ số quan trọng được sử dụng để đánh giá chất lượng của hệ thống truyền thông kỹ thuật số, đo
lường tỷ lệ bit bị sai trong một dãy bit được truyền qua kênh truyền dẫn?
Câu 5: Điều chế biên độ xung
-PAM (Pulse Amplitude Modulation) có đặc điểm cơ bản nào sau đây về không gian tín hiệu và miền tần số?
Câu 6: Chuỗi dữ liệu nhị phân ngẫu nhiên lý tưởng được đặc trưng bởi hai điều kiện cơ bản. Điều kiện nào sau đây mô tả đúng chuỗi dữ liệu nhị phân
lý tưởng?
Câu 7: Trong kiến trúc hệ thống truyền thông số, quá trình "Gán nhãn nhị phân"
 và "Bộ tạo xung" đóng vai trò gì?
Tốc độ truyền dòng bit Rb
Băng thông kênh B
Độ phức tạp (Complexity)
Tỷ lệ lỗi bit (BER)
m
Điều chế thông dải 2 chiều
Điều chế thông dải 1 chiều
Điều chế bằng tần cơ sở (Baseband) 1 chiều
Điều chế bằng tần cơ sở (Baseband) 2 chiều
Các bit độc lập thống kê với nhau
(u [i] = 0) =
(u [i] = 1) = 0.5
Pr
Pr
(u [i] = 1) = 1,
(u [i] = 0) = 0
Pr
Pr
Chuỗi bit phải có chu kỳ xác định
(e :
↔M)
Hk
Gán nhãn nhị phân sử dụng gán nhãn Gray để giảm số bit sai khi nhầm lẫn giữa các ký hiệu lân cận
Gán nhãn nhị phân là một quá trình ánh xạ 1-1 giữa các véc-tơ nhị phân k-bit trong không gian Hamming
 và
 tín hiệu trong chùm tín hiệu
Hk
m
M
Bộ tạo dạng xung sinh ra dạng sóng truyền có băng thông phù hợp
Bộ tạo dạng xung mã hóa dữ liệu nhị phân thành các tín hiệu tương tự



---

Câu 8: Cho hai véc-tơ nhị phân
 và
. Hãy xác định khoảng cách Hamming
 và ứng dụng của khái niệm này.
Câu 9: Cho chùm tín hiệu
.
Cách gán nhãn Hamming nào sau đây là đúng?
Câu 10: Quá trình Gán nhãn nhị phân
 và vai trò của Gán nhãn Gray trong hệ thống truyền thông số là gì?
Câu 11: Xét một chuỗi dữ liệu nhị phân ngẫu nhiên lý tưởng
,
u = (10110)
v = (11011)
(u, v)
dH
Khoảng cách Hamming
 là số lượng vị trí mà hai chuỗi giống nhau
(u, v)
dH
Khoảng cách Hamming
 là số lượng vị trí mà hai chuỗi khác nhau
(u, v)
dH
(u, v) = 3
dH
Khoảng cách Hamming được sử dụng trong lý thuyết mã hoá để xác định khả năng phát hiện và sửa lỗi của các mã
M = {
(t) =
cos (2π
t) ,
(t) =
sin (2π
t) ,
(t) = −
cos (2π
t) ,
(t) = −
cos (2π
t +
) }
s1
VPT
f0
s2
VPT
f0
s3
VPT
f0
s4
VPT
f0
π
2
↔1,
↔0,
↔10,
↔01
s1
s2
s3
s4
↔10,
↔11,
↔01,
↔00
s1
s2
s3
s4
↔00,
↔01,
↔10,
↔11
s1
s2
s3
s4
↔10,
↔01,
↔10,
↔11
s1
s2
s3
s4
(e :
↔M)
Hk
Gán nhãn nhị phân là quá trình chuyển chuỗi nhị phân
 thành tín hiệu tương tự
uT
s (t)
Gán nhãn Gray đảm bảo rằng tất cả các ký hiệu trong chùm tín hiệu
 có cùng năng lượng
M
Gán nhãn nhị phân là một phép ánh xạ 1-1 giữa các véc-tơ nhị phân -bit và tín hiệu trong chùm
k
Gán nhãn Gray thường được sử dụng để giảm số bit sai khi có sự nhầm lẫn (quyết định sai) giữa các ký hiệu lân cận ở phía thu
= (
[0] ,
[1] ,
[2] , … ,
[i] , …)
uT
uT
uT
uT
uT



---

trong đó mỗi
 và các phần tử độc lập nhau. Trong các phát biểu sau đây, những phát biểu nào là chính xác?
Câu 12: Xét không gian Hamming
.
Trong các phát biểu sau đây, những phát biểu nào là chính xác?
Câu 13: Xét không gian Hamming
.
Có bao nhiêu bộ hai vector  và  thoả mãn
?
Câu 14: Một hệ thống truyền thông đã sử dụng chùm tín hiệu
.
Hệ thống truyền thông này đã sử dụng phương pháp điều chế nào?
[i] ∈{0, 1}
uT
E [
[i]] =
,  ∀i
uT
1
2
E [
] =
,  ∀i
uT [i]2
1
4
Trong miền tần số, phổ năng lượng của chuỗi phân bố đều trên toàn dải
Xác suất xuất hiện của một bit tại vị trí  không phụ thuộc vào giá trị của bất kỳ bit nào khác tại vị trí  với
i
j
j ≠i
= {(
,
, … ,
) ∣
∈
}
Hk
u0 u1
uk−1
ui
Z2
∀u, v ∈
,
(u, v) =
(v, u)
Hk dH
dH
∀u, v ∈
,
(u, v) = 0 ⇔u = v
Hk dH
∀u ∈
,
(u, u) = 0
Hk dH
∀u, v, w ∈
,
(u, v) ≤
(u, w) +
(w, v)
Hk dH
dH
dH
= {(
,
, … ,
) ∣
∈
}
Hk
u0 u1
uk−1
ui
Z2
u
v
(u, v) = 1
dH
2k
k2k−1
2k−1
k
M = {
(t) = +3
(t) cos (2π
t) ,
(t) = +
(t) cos (2π
t) ,
(t) = −
(t) cos (2π
t) ,
(t) = −3
(t) cos (2π
t)}
s1
VPT
f0
s2
VPT
f0
s3
VPT
f0
s4
VPT
f0
Điều chế biên độ xung (PAM)
Điều chế dịch pha (PSK)
Điều chế dịch biên độ (ASK)



---

Câu 15: Trong các phát biểu dưới đây, phát biểu nào là chính xác về điều chế dịch biên độ 4-ASK?
Câu 16: Trong phương pháp điều chế nào thì hai giá trị nhị phân được biểu diễn bằng hai tần số khác nhau?
Điều chế dịch tần số (FSK)
Mỗi ký hiệu biểu diễn hai bit nhị phân
Dữ liệu nhị phân được biểu diễn theo 4 giá trị thay đổi của biên độ sóng mang
Dữ liệu nhị phân được biểu diễn theo 4 giá trị thay đổi của tần số sóng mang
Tốc độ ký hiệu (symbol rate) của 4-ASK gấp đôi tốc độ bit (bit rate)
Điều chế dịch pha 2-PSK
Điều chế dịch biên 2-ASK
Điều chế dịch tần số 2-FSK
Điều chế biên độ xung PAM

---

## Chương 4 — Quiz 4 (MOOC)

*Nguồn: `Quiz 4 _ Bài tập luyện tập Chương 4 _ Chương trình học của IT4593 _ MOOC daotao.ai.pdf`*

---

Câu 1: Xét không gian tín hiệu  được sinh bởi chùm tín hiệu
.
Số chiều của không gian tín hiệu  là bao nhiêu?
Câu 2: Xét không gian tín hiệu  với một cơ sở trực chuẩn là
.
Năng lượng của tín hiệu
 là bao nhiêu?
Câu 3: Xét không gian tín hiệu  với một cơ sở trực chuẩn là
.
Biểu diễn vector của tín hiệu
 là gì?
Khóa học
CHƯƠNG 4: KHÔNG GIAN TÍN HIỆU
Bài tập luyện tập Chương 4
S
M = {
(t) = 3
(t) cos (2π
t) ,
(t) =
(t) cos (2π
t) ,
(t) = −
(t) cos (2π
t) ,
(t) = −3
(t) cos (2π
t)}
s1
VPT
f0
s2
VPT
f0
s3
VPT
f0
s4
VPT
f0
S
4
2
1
3

S
B = {
(t) ,
(t)}
b1
b2
s (t) =
(t) + 2
(t)
b1
b2
5
5–
√
3
3–
√

S
B = {
(t) ,
(t)}
b1
b2
s (t) = 3
(t) −4
(t)
b1
b2
= (4, 3)
s⃗
= (−3, 4)
s⃗
11:34 5/11/25
Quiz 4 | Bài tập luyện tập Chương 4 | Chương trình học của IT4593 | MOOC daotao.ai
1/6



---

Câu 4: Xét không gian tín hiệu  được sinh bởi chùm tín hiệu
.
Biết rằng
.
Một cơ sở trực chuẩn của không gian tín hiệu  là:
Câu 5: Thuật toán Gram–Schmidt có thể được sử dụng để làm gì?
Câu 6: Xét không gian tín hiệu  được sinh bởi hệ
.
Sau khi thực hiện chuẩn trực Gram–Schmidt, ta thu được cơ sở trực chuẩn
.
Trong các phát biểu dưới đây, những phát biểu nào là chính xác?
= (3, −4)
s⃗
= (−4, −3)
s⃗

S
M = {
(t) = V
(t) cos (2π
t) ,
(t) = V
(t) sin (2π
t) ,
(t) = −V
(t) cos (2π
t) ,
(t) = −3V
(t) sin (2π
t)}
s1
PT
f0
s2
PT
f0
s3
PT
f0
s4
PT
f0
=
f0
1
T
S
{
(t) cos (2π
t) ,
(t) sin (2π
t)}
2
T
−−
√
PT
f0
2
T
−−
√
PT
f0
{V
(t) cos (2π
t) ,  V
(t) sin (2π
t)}
PT
f0
PT
f0
{
(t) cos (2π
t) ,  2
(t) sin (2π
t)}
PT
f0
PT
f0
{V
(t) cos (2π
t) ,   −V
(t) cos (2π
t)}
PT
f0
PT
f0

Xác định số chiều của không gian tín hiệu
Tìm một cơ sở trực chuẩn của không gian tín hiệu
Tìm hình chiếu của tín hiệu lên các vector trong cơ sở trực chuẩn
Xây dựng một hệ tín hiệu trực chuẩn từ một hệ tín hiệu bất kỳ

S
{
(t) ,
(t) ,
(t) ,
(t)}
s1
s2
s3
s4
{
(t) ,
(t)}
ϕ1
ϕ2
S = {
(t) +
(t) ∣
∈R}
α1ϕ1
α2ϕ2
αi
11:34 5/11/25
Quiz 4 | Bài tập luyện tập Chương 4 | Chương trình học của IT4593 | MOOC daotao.ai
2/6



---

Câu 7: Trong các phát biểu sau đây về không gian tín hiệu, những phát biểu nào là chính xác?
Câu 8: Xét một không gian tín hiệu  được sinh bởi hệ tín hiệu
.
Giả sử ta đã tìm được cơ sở trực chuẩn
.
Trong các hệ tín hiệu sau đây, những hệ tín hiệu nào cũng có thể được sử dụng làm cơ sở trực chuẩn của không gian tín hiệu ?
Câu 9: Xét tiến trình ngẫu nhiên
.
Tiến trình ngẫu nhiên này là tiến trình ergodic khi nào?
S = {
(t) +
(t) ∣
∈R}
α2
1ϕ1
α2
2ϕ2
αi
S = {
(t) +
(t) ∣
∈R}
α1s1
α2s2
αi
S = {
(t) +
(t) +
(t) +
(t) ∣
∈R}
α1s1
α2s2
α3s3
α4s4
αi

Mọi tín hiệu trong không gian tín hiệu đều có thể được biểu diễn dưới dạng một tổ hợp tuyến tính của các tín hiệu cơ sở
Mọi hệ tín hiệu trực chuẩn đều có thể được sử dụng làm cơ sở trực chuẩn của không gian tín hiệu
Để xác định biểu diễn vector của một tín hiệu, ta có thể chiếu tín hiệu đó lên các tín hiệu trong cơ sở trực chuẩn
Mọi hệ tín hiệu trực chuẩn đều độc lập tuyến tính

S
{
(t) ,
(t) ,
(t) ,
(t)}
s1
s2
s3
s4
{
(t) ,
(t)}
ϕ1
ϕ2
S
{
(t) −
(t) ,
(t) +
(t)}
ϕ1
ϕ2
ϕ1
ϕ2
{
(t) −
(t) ,
(t) + 2
(t)}
ϕ1
ϕ2
ϕ1
ϕ2
{
(
(t) + 2
(t) ),
(2
(t) −
(t) )}
1
5
√
ϕ1
ϕ2
1
5
√
ϕ1
ϕ2
{
(t) ,
(t)}
ϕ2
ϕ1

{X (t)} = {
(t) ,
(t) , … ,
(t) , …}
x1
x2
xn
Mọi mẫu của tiến trình ngẫu nhiên này đều là độc lập với nhau
Các đặc trưng thống kê của tiến trình ngẫu nhiên này có thể được suy ra từ một chuỗi các mẫu đủ dài của nó
11:34 5/11/25
Quiz 4 | Bài tập luyện tập Chương 4 | Chương trình học của IT4593 | MOOC daotao.ai
3/6



---

Câu 10: Cơ sở trực chuẩn
 của không gian tín hiệu có đặc điểm gì về mặt năng lượng?
Câu 11: Thuật toán nào được sử dụng để xây dựng cơ sở trực chuẩn  một cách tổng quát từ một chùm tín hiệu
 cho trước?
Câu 12: Quá trình rời rạc hóa tín hiệu (Signal Discretization), tức ánh xạ tín hiệu liên tục
 sang tín hiệu rời rạc
, được thực hiện bằng cách nào?
Mọi mẫu của tiến trình ngẫu nhiên này đều có cùng phân phối xác suất
Với mọi mẫu
 của tiến trình, ta đều có
(t)
xn
=
Xn
¯
¯
¯¯¯¯¯
X
¯ ¯
¯¯

B = {
(t) ,
(t) , … ,
(t)}
b1
b2
bd
Tích phân bình phương của
 trên chu kỳ  bằng 0
(t)
bj
T
Tích phân tích của hai tín hiệu bất kỳ
 bằng 1
(t)
(t)
bi
bj
Mỗi cơ sở
 phải có năng lượng đơn vị, tức
(t)
bj
(t) dt = 1
∫T
0 b2
j
Tổng năng lượng của tất cả các tín hiệu cơ sở bằng m

B
M
Thuật toán Nyquist–Shannon
Thuật toán Viterbi
Thuật toán Gram–Schmidt
Thuật toán lượng tử hóa

a (t)
aj
Tính biến đổi Fourier của tín hiệu
Nhân tín hiệu
 với chuỗi xung Dirac
a (t)
Tính hàm tự tương quan
(τ)
RS
Chiếu tín hiệu
 lên các thành phần của cơ sở trực chuẩn
 để tìm hệ số
a (t)
(t)
bj
=
a (t)
(t) dt
aj
∫T
0
bj
11:34 5/11/25
Quiz 4 | Bài tập luyện tập Chương 4 | Chương trình học của IT4593 | MOOC daotao.ai
4/6



---

Câu 13: Năng lượng của tín hiệu
 trong miền liên tục
 và năng lượng của vector  trong không gian Euclid
 có mối quan hệ gì?
Câu 14: Nếu một chùm tín hiệu
 có
 tín hiệu và mỗi tín hiệu mang  bit, năng lượng trên bit
 được tính như thế nào?
(Giả sử chuỗi dữ liệu nhị phân ngẫu nhiên lý tưởng, các vector nhị phân
)
Câu 15: Mô hình Kênh Nhiễu Trắng Cộng Gaussian (AWGN) được thảo luận trong Chương 4 có những đặc tính gì?

a (t)
(
(t))
Ea
a
(
)
Ea
(t) =
Ea
Ea
−−
−
√
(t) =
Ea
Ea
(t) = 2
Ea
Ea
(t) = d
Ea
Ea

M
m = 16
k
(
)
Eb
v ∈Hk
=
Eb
Es
4
=
Eb
Es
=
Eb
Es
16
= k
Eb
Es

Tính tuyến tính và bất biến theo thời gian
Đáp ứng tần số lý tưởng
 (không gây suy hao)
H (f) = 1
Nhiễu Gaussian
 có tính cộng, tức
n (t)
r (t) = s (t) + n (t)
Nhiễu
 có mật độ phổ công suất
 không đều theo tần số
n (t)
(f)
Gn

11:34 5/11/25
Quiz 4 | Bài tập luyện tập Chương 4 | Chương trình học của IT4593 | MOOC daotao.ai
5/6



---

Câu 16: Các tính chất nào sau đây là yêu cầu đối với các tín hiệu trong Cơ sở Trực chuẩn
?
B = {
(t) ,
(t) , … ,
(t)}
b1
b2
bd
Các tín hiệu phải đôi một vuông góc nhau (trực giao), tức
(t)
(t) dt = 0
∫T
0 bj
bi
Mỗi tín hiệu phải có năng lượng đơn vị, tức
(t) dt = 1
∫T
0 b2
j
Số phần tử  phải luôn bằng số tín hiệu
 trong chùm
d
m
M
Các tín hiệu cơ sở không nhất thiết phải là duy nhất khi sử dụng Thuật toán Gram–Schmidt
11:34 5/11/25
Quiz 4 | Bài tập luyện tập Chương 4 | Chương trình học của IT4593 | MOOC daotao.ai
6/6

---

## Chương 5 — Quiz luyện tập (MOOC)

*Nguồn: `Quiz _ Quiz luyện tập _ Chương trình học của IT4593 _ MOOC daotao.ai.pdf`*

---

Câu 1: Trong hệ thống truyền thông số qua kênh nhiễu
 tuân theo phân phối Gaussian
 với
, bộ thu có nhiệm vụ khôi
phục tín hiệu truyền đi
. Khi phân tích trong không gian tín hiệu  sinh bởi cơ sở trực chuẩn
, điều nào sau đây là ĐÚNG?
Câu 2: Tiêu chuẩn Cực đại Hậu nghiệm (MAP) và Cực đại Khả năng xảy ra (ML) là hai nguyên lý cơ bản trong lý thuyết ra quyết định tại bộ thu. Chọn
những phát biểu ĐÚNG:
Câu 3: Trong hệ thống truyền thông số sử dụng chùm tín hiệu
 qua kênh nhiễu trắng cộng Gaussian (AWGN), Tiêu chuẩn Cực đại Khả năng xảy ra
(ML) trở nên đơn giản hơn. Điều nào sau đây là ĐÚNG về Tiêu chuẩn ML trong trường hợp này?
Khóa học
CHƯƠNG 5: LÝ THUYẾT RA QUYẾT ĐỊNH
Quiz luyện tập
r (t) = s (t) + n (t)
N (0,
)
σ2
=
σ2
N0
2
s (t)
S
B = {
(t)}
bj
d
j=1
Tín hiệu nhận được
 thường không thuộc không gian tín hiệu
r (t)
S (r (t) ∉S)
Bộ thu có thể chiếu nhiễu
 lên cơ sở trực chuẩn  để thu được thành phần nhiễu
, độc lập thống kê với thành phần nhiễu
không thuộc
n (t)
B
(t) ∈S
nS
e (t)
S
Véctơ nhận được  (sau khi chiếu
 lên ) chứa thông kê đầy đủ để khôi phục tín hiệu truyền
r
r (t)
B
sT
Các thành phần nhiễu rời rạc
 của  độc lập thống kê với nhau và có phương sai
nj
n
=
σ2
N0
2
Tiêu chuẩn MAP luôn cho cùng lời giải với bài toán tối thiểu hóa xác suất xảy ra lỗi xác định ký hiệu
(
≠
)
Pr sR
sT
Tiêu chuẩn ML chỉ được sử dụng khi bộ thu biết chính xác phân phối tiên nghiệm
 của các tín hiệu truyền đi
(X = x)
Pr
Hai tiêu chuẩn MAP và ML là tương đương và đưa ra cùng một quyết định nếu giả định rằng tất cả các tín hiệu truyền đi
 có xác suất xuất
hiện
 bằng nhau
si
(
=
)
Pr sT
si
Tiêu chuẩn ML tìm kiếm tín hiệu
 cực đại hóa xác suất điều kiện
sR
(r = p|
=
)
Pr
sT
si
M
Tiêu chuẩn ML tương đương với việc chọn tín hiệu
 có khoảng cách Euclid ngắn nhất tới tín hiệu nhận được
sR
ρ
Công thức tính khoảng cách Euclid giữa tín hiệu nhận
 và tín hiệu mẫu
 là
ρ = (
,
, … ,
)
ρ1 ρ2
ρd
= (
,
, … ,
)
si
si1 si2
sid
(ρ −
) =
d2
E
si
∑d
j=1 (
−
)
ρj
sij
2
Tiêu chuẩn ML được tối ưu hóa thành
= arg
(ρ −
)
sR
min
∈M
si
d2
E
si
Các thành phần nhiễu rời rạc
 tuân theo phân phối Gaussian với kỳ vọng
 và phương sai
nj
μ = 0
=
σ2
N0
2
12:04 27/11/25
Quiz | Quiz luyện tập | Chương trình học của IT4593 | MOOC daotao.ai
1/4



---

Câu 4: Sau khi chiếu tín hiệu nhận
 lên cơ sở trực chuẩn, ta thu được vector
, trong đó
 là vector tín hiệu truyền đi (đã biết) và  là
vector nhiễu Gaussian. Giả sử
, các thành phần vector nhiễu
 có đặc điểm nào sau đây?
Câu 5: Vùng Voronoi
 là một khái niệm hình học được ứng dụng để trực quan hóa quá trình ra quyết định dựa trên tiêu chuẩn khoảng cách ngắn
nhất. Điều nào sau đây là ĐÚNG về Vùng Voronoi trong bối cảnh này?
Câu 6: Giả sử tập tín hiệu
, phương sai nhiễu
,
và tín hiệu nhận được
. Hãy xác định tín hiệu quyết định theo tiêu chuẩn ML.
Câu 7: Điều nào sau đây mô tả ĐÚNG nhất về vai trò của đường biên Voronoi và ảnh hưởng của nhiễu Gaussian trong quá trình ra quyết định ở bộ
thu sử dụng tiêu chuẩn khoảng cách ngắn nhất?
r (t)
r =
+ n
sT
sT
n
=
sT
si
nj
Thành phần
 là biến ngẫu nhiên Gaussian với kỳ vọng
 và phương sai
nj
E [
] =
rj
sij
=
σ2
j
N0
2
Hai thành phần tín hiệu nhiễu  và
 (với
) là độc lập thống kê
ri
rj
i ≠j
Nếu ta biểu diễn tín hiệu nhận  theo xác suất có mật độ chuẩn hóa điều kiện, thì
 có mật độ xác suất Gaussian đơn biến
ρ
(ρ ∣
=
)
fr
sT
si
Mật độ xác suất
 tỷ lệ thuận với
(ρ ∣
=
)
fr
sT
si
(ρ −
)
d2
E
si
V (
)
si
Vùng Voronoi
 là tập hợp các điểm  trong không gian
 mà tại đó bộ thu ra quyết định chọn
V (
)
si
ρ
R2
=
sR
si
Vùng Voronoi
 là tập hợp các điểm  có khoảng cách Euclid đến tín hiệu mẫu
 lớn hơn hoặc bằng khoảng cách đến bất kỳ tín hiệu mẫu
nào khác
, với
V (
)
si
ρ
si
sj
j ≠i
Ranh giới (boundary) của các vùng Voronoi được xác định bởi các điểm có khoảng cách bằng nhau đến hai hoặc nhiều tín hiệu mẫu
 lân cận
si
Tiêu chuẩn quyết định dựa trên Vùng Voronoi có thể được viết gọn là: Với
, nếu
, ta chọn
.
r = ρ
ρ ∈V (
)
si
=
sR
si
M = (−1, 0) , (1, 0) , (0, 1) , (0, −1)
= 0.5
N0
r = (0.5, 0.4)
(-1, 0)
(1, 0)
(0, 1)
(0, -1)
12:04 27/11/25
Quiz | Quiz luyện tập | Chương trình học của IT4593 | MOOC daotao.ai
2/4



---

Câu 8: Đối với mô hình kênh truyền AWGN, đâu là đại lượng thống kê đầy đủ giúp chúng ta có thể xác định được tín hiệu
 từ tín hiệu
?
Câu 9: Xét tập tín hiệu sau đây trên không gian tín hiệu 2 chiều
.
Phát biểu nào sau đây là chính xác?
Câu 10: Giả sử tín hiệu gửi đi nằm trong tập tín hiệu
.
Tín hiệu được gửi đi qua kênh AWGN, phương sai nhiễu
 và tín hiệu nhận được là
. Tín hiệu quyết định theo tiêu chuẩn ML là:
Đường biên Voronoi dịch chuyển theo độ lớn của nhiễu để đảm bảo tỷ lệ lỗi bit (BER) luôn ở mức tối thiểu.
Đường biên Voronoi là ranh giới có định được xác định bởi vị trí hình học của các điểm tín hiệu mẫu; khi nhiễu tăng, xác suất tín hiệu thu vượt
qua đường biên này sẽ tăng.
Vùng Voronoi mở rộng ra khi nhiễu tăng, làm tăng khoảng cách tối thiểu
 giữa các tín hiệu mẫu.
dmin
Đường biên Voronoi là tập hợp các điểm có xác suất hậu nghiệm
 bằng nhau, và nó luôn bằng không khi nhiễu AWGN tăng lên.
Pr (
|r)
sT
s (t)
r (t)
Bản thân tín hiệu thu được r (t)
Hình chiếu trực giao của
 lên không gian tín hiệu
r (t)
S
Cả hai đáp án trên
Không có đáp án đúng
M = {
= (1, 0) ,
= (1, 1) ,
= (0, 1) ,
= (−1, 1) ,
= (−1, 0) ,
= (−1, −1) ,
= (0, −1) ,
= (1, −1)}
s1
s2
s3
s4
s5
s6
s7
s8
V (
) ⊆{(x, y) ∈
: x ≤−,  y ≥
}
s4
R2
1
2
1
2
V (
) ⊆{(x, y) ∈
: x ≥0,  y ≥0}
s2
R2
V (
) ⊆{(x, y) ∈
: −1 ≤x ≤0,  0 ≤y ≤1}
s4
R2
V (
) ⊆{(x, y) ∈
:
+
≤1}
s4
R2
(x + 1)2
(y −1)2
= {
= (1, 0) ,
= (
,
) ,
= (0, 1) ,
= (−
,
) ,
= (−1, 0) ,
= (−
, −
) ,
= (0, −1) ,
= (
, −
)}
M
¯ ¯
¯¯¯
s1
s2
2
√
2
2
√
2
s3
s4
2
√
2
2
√
2
s5
s6
2
√
2
2
√
2
s7
s8
2
√
2
2
√
2
= 0.5
N0
r = (0.2, 0.7)
= (0, 1)
s3
= (
,
)
s2
2
√
2
2
√
2
= (−
,
)
s4
2
√
2
2
√
2
12:04 27/11/25
Quiz | Quiz luyện tập | Chương trình học của IT4593 | MOOC daotao.ai
3/4



---

Câu 11: Xét tập tín hiệu sau đây trên không gian tín hiệu 1 chiều
.
Phát biểu nào sau đây là chính xác?
Câu 12: Xét mô hình kênh truyền Rayleigh fading đơn giản có dạng
,
trong đó
 là hệ số fading Rayleigh, biểu diễn sự suy hao ngẫu nhiên của tín hiệu do môi trường truyền. Phát biểu nào sau đây là đúng?
= (1, 0)
s1
M = {
= +α,
= −α},  α > 0
s1
s2
V (
) ⊆{x ∈R : x ≥0}
s2
V (
) ⊆{x ∈R : x ≤0}
s2
V (
) ⊆{x ∈R : x ≥α}
s2
V (
) ⊆{x ∈R : x ≤−α}
s2
r (t) = h ⋅s (t) + n (t)
h ∈(0, 1)
Giả sử kênh truyền không có nhiễu, tín hiệu nhận được
 có biên độ nhỏ hơn tín hiệu đã truyền
r (t)
s (t)
Giả sử kênh truyền không có nhiễu, nếu như tín hiệu
 là một tín hiệu năng lượng thì tín hiệu nhận được
 cũng là một tín hiệu năng lượng
và có năng lượng ít hơn so với
s (t)
r (t)
s (t)
Giả sử
 là nhiễu Gaussian với kỳ vọng bằng 0 và phương sai bằng
, khi đó tiêu chuẩn ML vẫn tương đương với việc tìm tín hiệu  sao cho
 nhỏ nhất
n (t)
N0
2
s
(r, s)
dE
Tỷ lệ nhiễu trên tín hiệu (SNR) của mô hình kênh truyền Rayleigh fading này luôn lớn hơn tỷ lệ nhiễu trên tín hiệu (SNR) của kênh truyền AWGN
với cùng loại nhiễu
12:04 27/11/25
Quiz | Quiz luyện tập | Chương trình học của IT4593 | MOOC daotao.ai
4/4

---

## Chương 7 — Quiz C7 (MOOC)

*Nguồn: `Quiz C7 _ Quiz luyện tập _ Chương trình học của IT4593 _ MOOC daotao.ai.pdf`*

---

Câu 1: Cho hệ thống có chòm sao điều chế
,
,
. Xác suất lỗi ký hiệu là:
Câu 2: Cho
 và
.
Phát biểu nào sau đây là ĐÚNG?
Câu 3: Công thức tính hàm
 là:
Khóa học
CHƯƠNG 7: HIỆU NĂNG BỘ THU
Quiz luyện tập
M =
(t) ,
(t) ,
(t) ,
(t)
s1
s2
s3
s4
= (00011011)
uT
= (01011110)
uR
3
4
3
8
1
4
5
8
(e)
=
erfc(
)
Pb
|orthogonal
1
2
Eb
2N0
−−
−
√
(e)
=
erfc(
)
Pb
|antipodal
1
2
Eb
N0
−−
−
√
A. Cố định BER, hệ thống với không gian tín hiệu trực giao sẽ yêu cầu
 bằng 2 lần so với hệ thống với không gian tín hiệu đối cực.
Eb
N0
B. Cố định
, hệ thống với không gian tín hiệu đối cực sẽ có xác suất lỗi bit lớn hơn so với hệ thống với không gian tín hiệu trực giao.
Eb
N0
C. Cố định
, hệ thống với không gian tín hiệu đối cực sẽ có xác suất lỗi bit thấp hơn so với hệ thống với không gian tín hiệu trực giao.
Eb
N0
D. Cố định BER, hệ thống với không gian tín hiệu trực giao sẽ yêu cầu
 bằng một nửa so với hệ thống với không gian tín hiệu đối cực.
Eb
N0
erfc (x)
A.
1
2πσ2
√
e−
(x−μ)2
2σ2
B.
dz
2
π
√∫
∞
x e−z 2
C.
dz
1
π
√∫∞
−x e−z 2
D.
1
πσ2
√
e
−
(x−μ)2
2σ2
04:38 20/12/25
Quiz C7 | Quiz luyện tập | Chương trình học của IT4593 | MOOC daotao.ai
1/4



---

Câu 4: Công thức tính xác suất lỗi ký hiệu
 là (giả sử tất cả
 đều có xác suất xuất hiện như nhau):
Câu 5: Tính xác suất lỗi của hệ thống biết hệ thống có chòm sao điều chế
,
nhiễu tuân theo phân phối Gaussian
. Phát biểu nào sau đây là đúng?
Câu 6: Cho biến ngẫu nhiên
.
Trong những phát biểu sau đây, phát biểu nào là đúng về hàm mật độ xác suất (pdf) của
?
(e)
Ps
si
A.
(e) =
(e ∣
=
) P (
=
)
Ps
∑m
i=1 Ps
sT
si
sT
si
B.
(e) =
(e ∣
=
)
Ps
1
m ∑m
i=1 Ps
sT
si
C.
(e) = P (
≠
∣
=
)
Ps
sR
sT
sT
si
D.
(e) =
P(ρ ∈V (
) ∣
=
)
Ps
∑j≠i
sj
sT
si
M = {
(t) = 5
(t) ,
(t) = −5
(t)}
s1
PT
s2
PT
n ∼N (0,
)
N0
A.
(e) =
erfc(
)
Pb
1
2
25T
2N0
−−
−
√
B.
(e) =
erfc(
)
Ps
1
2
25T
2N0
−−
−
√
C.
(e) =
erfc(
)
Pb
1
2
25
2N0
−−
−
√
D.
(e) =
erfc(
)
Ps
1
2
25
2N0
−−
−
√
X ∼N (μ, σ)
X
A. Hàm mật độ xác suất của
 được cho bởi
.
X
(x) =
exp(−
)
fX
1
σ
2π
√
(x−μ)
2
2σ2
B. Hàm mật độ xác suất của
 có giá trị lớn nhất tại
.
X
x = μ + σ
C. Hàm mật độ xác suất của
 là một hàm đa thức bậc hai.
X
D. Hàm mật độ xác suất của
 không phụ thuộc vào giá trị của .
X
σ
04:38 20/12/25
Quiz C7 | Quiz luyện tập | Chương trình học của IT4593 | MOOC daotao.ai
2/4



---

Câu 7: Cho hàm
 được định nghĩa như sau:
Xét biến ngẫu nhiên
. Xác suất
 được biểu diễn như thế nào dưới dạng hàm
?
Câu 8: Xét một hệ thống có chùm tín hiệu trong cơ sở trực chuẩn một chiều (
) gồm bốn tín hiệu (
), đối xứng qua gốc tọa độ:
trong đó
. Khi gửi tín hiệu
 qua kênh AWGN với mật độ phổ công suất nhiễu
, nhận được tín hiệu
, trong đó  là nhiễu
Gaussian với phương sai
.
Sử dụng tiêu chuẩn ML, xác suất lỗi ký hiệu
 được biểu diễn dưới dạng hàm của  và
 là bao nhiêu?
Câu 9: Xét một hệ thống có chùm tín hiệu trong cơ sở trực chuẩn một chiều (
) gồm 16 tín hiệu (
),
đối xứng qua gốc tọa độ:
trong đó
. Khi gửi tín hiệu
 qua kênh AWGN với mật độ phổ công suất nhiễu
, nhận được
, với  là nhiễu Gaussian có
phương sai
.
Sử dụng tiêu chuẩn ML, xác suất lỗi ký hiệu
 dưới dạng hàm của tỉ số
 là bao nhiêu?
erfc (x)
erfc (x) =
dt.
2
π−
√
∫
∞
x
e−t2
X ∼N (μ, σ)
P (X > x)
erfc (⋅)
A. P (X > x) = erfc(
)
x−μ
σ
2
√
B. P (X > x) = 1 −
erfc(
)
1
2
x−μ
σ
2
√
C. P (X > x) = 1 −erfc(
)
x−μ
σ
2
√
D. P (X > x) =
erfc(
)
1
2
x−μ
σ
2
√
d = 1
m = 4
= {
= −3α,
= −α,
= α,
= 3α},
M
¯ ¯
¯¯¯
s1
s2
s3
s4
α > 0
∈
sT
M
¯ ¯
¯¯¯
/2
N0
r =
+ n
sT
n
=
/2
σ2
N0
(e)
Ps
α
N0
A.
(e) = 2 erfc(
)
Ps
2α
N0
√
B.
(e) =
erfc(
)
Ps
3
4
2α
N0
√
C.
(e) =
erfc(
)
Ps
3
4
α
N0
√
D.
(e) = 3 erfc(
)
Ps
2α
N0
√
d = 1
m = 16
= {
= (2k −1 −m) α,  k = 1, 2, … , m},
M
¯ ¯
¯¯¯
sk
α > 0
∈
sT
M
¯ ¯
¯¯¯
/2
N0
r =
+ n
sT
n
=
/2
σ2
N0
(e)
Ps
/
Eb N0
A.
(e) =
erfc(
)
Ps
15
8
2Eb
5N0
−−
−
√
04:38 20/12/25
Quiz C7 | Quiz luyện tập | Chương trình học của IT4593 | MOOC daotao.ai
3/4



---

Câu 10: Xét một hệ thống có chùm tín hiệu trong cơ sở trực chuẩn hai chiều (
) gồm bốn tín hiệu (
), được biểu diễn như sau:
trong đó
. Khi gửi tín hiệu
 qua kênh AWGN với mật độ phổ công suất nhiễu
,
nhận được
, với  là nhiễu Gaussian có phương sai
 trên mỗi trục.
Sử dụng tiêu chuẩn ML, xác suất lỗi ký hiệu
 biểu diễn dưới dạng hàm của tỉ số
 là bao nhiêu khi
 ?
B.
(e) =
erfc(
)
Ps
15
16
4Eb
85N0
−−
−−
√
C.
(e) =
erfc(
)
Ps
15
16
Eb
85N0
−−
−−
√
D.
(e) =
erfc(
)
Ps
15
8
4Eb
5N0
−−
−
√

d = 2
m = 4
= {
= (α, 0) ,
= (0, α) ,
= (−α, 0) ,
= (0, −α)},
M
¯ ¯
¯¯¯
s1
s2
s3
s4
α > 0
∈
sT
M
¯ ¯
¯¯¯
/2
N0
r =
+ n
sT
n
=
/2
σ2
N0
(e)
Ps
/
Eb N0
/
→+∞
Eb N0
A.
(e) = erfc(
)
Ps
Eb
N0
−−
−
√
B.
(e) =
erfc(
)
Ps
3
4
Eb
N0
−−
−
√
C.
(e) =
erfc(
)
Ps
3
2
Eb
N0
−−
−
√
D.
(e) = 2 erfc(
)
Ps
Eb
N0
−−
−
√
04:38 20/12/25
Quiz C7 | Quiz luyện tập | Chương trình học của IT4593 | MOOC daotao.ai
4/4

---

## Tài liệu ôn tập tổng hợp

*Nguồn: `Bản sao của Kỹ thuật truyền thông - ôn tập.pdf`*

---

I.
Trắc nghiệm có đáp án
1. Đầu vào và đầu ra của bộ lọc tuyến tính liên hệ với nhau bằng:
a) Phép nghịch đảo
b) Thông dải
c) Phép chập
d) Biến đổi Fourier
2. Phát biểu đúng về mật độ phổ (spectral density) của nhiễu trắng:
a) Mật độ phổ của nhiễu trắng thay đổi theo tần số
b) Mật độ phổ của nhiễu trắng là một hằng số
c) Mật độ phổ của nhiễu trắng thay đổi theo biên độ nhiễu
d) Mật độ phổ của nhiễu trắng thay đổi theo băng thông
3. Tín hiệu x(t) = Aexp(j(2πf0t + Θ)) là:
a) Tín hiệu năng lượng với năng lượng A2
b) Tín hiệu công suất với công suất A2
c) Tín hiệu x(t) là tín hiệu năng lượng với năng lượng 0.5A2
d) Tín hiệu x(t) không phải là tín hiệu công suất do nó không tuần hoàn
4. Với hai mẫu rời rạc X1, X2 tuân theo phân phối Gauss với trung bình 0 và phương sai lần lượt là
σ12 và σ22. Hơn nữa, X1, X2 độc lập với nhau. Ta định nghĩa X = X1X2 thì phân phối của nó là:
a) Phân phối Gauss với phương sai σ2 = σ12 + σ22
b) Không phải phân phối Gauss với phương sai σ2 = σ12 + σ22
c) Không phải phân phối Gauss với phương sai σ2 = σ12σ22
d) Phân phối Gauss với phương sai σ2 = σ12σ22
5. Đối với một hệ thống truyền thông kỹ thuật số với tốc độ bit M kbps và mức điều chế 8-PAM,
băng thông hệ thống là:
a) M kHz
b) M/2 kHz
c) 2M kHz
d) M/3 kHz
6. Phát biểu nào sau đây về BPSK là đúng
a) Nó có thể bao gồm cả điều chế khoá dịch pha và điều chế biên độ xung
b) Nó là một điều chế biên độ xung điển hình
c) Nó là một điều chế khoá dịch pha điển hình
d) Không có đáp án đúng
7. m-PAM là:
a) Điều chế cấm dải
b) Điều chế thông dải
c) Điều chế thông thấp
d) Điều chế thông cao
8. Một lợi ích của việc tăng chỉ số điều chế m-PAM là:
a) Tăng hiệu quả sử dụng phổ và giảm tỷ số tín hiệu trên nhiễu
b) Giảm hiệu quả sử dụng phổ và giảm tỷ số tín hiệu trên nhiễu
c) Tăng hiệu quả sử dụng phổ và tăng tỷ số tín hiệu trên nhiễu
d) Giảm hiệu quả sử dụng phổ và tăng tỷ số tín hiệu trên nhiễu
9. Nhiệt độ hoạt động của bộ thu phải:
a) Thấp
b) Cao
c) Không ảnh hưởng đến khả năng thu nhận
10. m-PSK là:



---

a) Điều chế thông cao
b) Điều chế thông dải
c) Điều chế chặn dải
d) Điều chế thông thấp
11. Điều kiện nào cần thoả mãn để có một hệ thống truyền thông kỹ thuật số tốt:
a) Tốc độ truyền cao
b) Công suất truyền thấp
c) Độ tin cậy cao
d) Tất cả các phương án đều đúng
12. Nhược điểm của truyền thông số:
a) Cần nhiều băng thông
b) Phức tạp hơn
c) Chi phí thấp hơn
d) A và B
13. Trong phương thức điều chế m-PSK, xác suất lỗi tang lên khi m tang vì:
a) Đối với năng lượng hữu hạn, các vùng Voronoi giảm
b) Nhiễu nhiệt tang
c) Bộ phát hiện maximum likelihood không hoạt động tốt
d) Không có đáp án đúng
14. Đối với một hệ thống truyền thông kỹ thuật số với tốc độ bit M kbps, mức điều chế 16-PSK, và
bộ lọc RRC với hệ số roll-off α, băng thông hệ thống là:
a) M(1 + α) kHz
b) 2M(1 + α)/3 kHz
c) 2M(1 + α) kHz
d) M(1 + α)/2 kHz
15. Trong m-PSK, khi m tăng, lỗi sẽ:
a) Tăng hoặc giảm
b) Giảm
c) Tăng
d) Không có đáp án đúng
16. Nếu tín hiệu nhận được liên tục tuân theo phân phối chuẩn, thì phiên bản rời rạc của nó thu
được bằng cách chiếu lên một vecto cơ sở sẽ tuân theo:
a) Phân phối đều
b) Phân phối mũ
c) Phân phối chuẩn
d) Không có đáp án đúng
17. Tần số Nyquist còn được gọi là
a) Tần số góc
b) Tần số lấy mẫu
18. So với hệ thống truyền thông khai thác bộ lọc thông thấp lý tưởng, bộ lọc root raised cosine:
a) Tăng băng thông hệ thống với hệ số 1 + α
b) Giảm bang thông hệ thống với hệ số 1 + α
c) Giữ nguyên băng thông hệ thống
d) Giảm băng thông hệ thống với hệ số α
19. Đối với một xác suất lỗi nhất định, 2-FSK nhỏ hơn 2-PSK
a) 1 lần
b) 0 lần
c) 2 lần



---

d) 3 lần
20. Biểu thức nào sau đây là tiêu chí Nyquist thoả mãn không có ISI trong miền tần số?
a) Σn X(f -
𝑛
𝑇) = T
b) Σn X(f -
2𝑛
𝑇) = T
c) Σn X(f -
𝑛
𝑇) = 0.5T
d) Σn X(f -
𝑛
2𝑇) = T
21. Điều nào sau đây là hiện tượng aliasing?
a) Chồng đỉnh
b) Chồng biên bộ
c) Chổng phổ
d) Chồng pha
22. Với hai mẫu rời rạc X1, X2 tuân theo phân phối Gauss với trung bình 0 và phương sai lần lượt là
σ12 và σ22. Hơn nữa, X1, X2 độc lập với nhau. Ta định nghĩa X = X1X2 thì phân phối của nó là:
a) Phân phối Gauss với phương sai σ2 = max(σ12, σ22)
b) Phân phối Gauss với phương sai σ2 = σ12 + σ22
c) Không phải phân phối Gauss với phương sai σ2 = min(σ12, σ22)
d) Phân phối Gauss với phương sai σ2 = min(σ12, σ22)
II.
Trắc nghiệm không có đáp án
1. Tính băng thông
2. Lợi ích của điều chế PAM
3. Bộ lọc phối hợp là gì
4. M-PAM là điều chế gì
5. Nhiễu liên kí hiệu xảy ra ở miền nào
6. Chu kì lấy mẫu Nyquist
7. Vì sao 4-PAM xác suất lỗi cao hơn 2-PAM
8. 2-PAM thì sử dụng bộ lọc gì
III.
Tự luận
Cho chòm sao điều chế M = {s1(t) = APT(t)sin(2πf0t), s2 = -APT(t)cos(2πf0t)}
a) Xây dựng cơ sở trực chuẩn cho chòm sao điều chế M
b) Biểu diễn chòm sao điều chế dưới dạng vecto
c) Vẽ chòm siêu điều chế dạng vecto lên không gian Euclid
d) Định nghĩa không gian tín hiệu S
e) Tính năng lượng của mỗi ký tự ES và năng lượng của mỗi bit Eb

---

# Phần B — Đề thi và tài liệu dạng ảnh/scan

> Phần này dùng OCR. Tên câu hỏi, dấu, biểu thức và các phương án có thể bị nhận dạng sai. Số trang là số trang trong PDF gốc.

## Đề chữa các kỳ — bộ câu hỏi tổng hợp

*Nguồn: `Bản sao của Kỹ thuật truyền thông - chữa đề các kì.pdf`*

> PDF ảnh chụp; có nét bút/đánh dấu trên ảnh. Nội dung OCR là bản nhận dạng, cần đối chiếu ảnh gốc ở những công thức hoặc dòng bị méo.

### Trang PDF 1

Câu hỏi đề 1
#c0cI5d
1 point possible (graded, results hidden)
Một hệ thống truyền thông hoàn chỉnh bao gồm?
○ Nouén tin, Kênh truyền, Bộ thu, Bộ chuyển đổi đầu rơ
○ Bản tin, Bộ phét, Kênh truyền, Bộ thu
iC) Bộ chuyển đổi đầu vao, Bộ phat, Kênh truyền, Bộ thu, Bộ chuyển đổi đầu ro
○ Bộ phát, Kênh truyền, Bộ thu.
#439329
1point possible (graded, results hidden)
Phat biểu nào sau day là đúng (chon đáp án đúng nhốt)?
○ Biéu diễn miền thời gian và biểu diễn miền tần số cho chúng ta thông tin về thông lượng của kênh truyền.
○ Biểu diễn miền thời gian và biểu diễn miền tan số cho chúng ta hiểu biết đầy đủ về tính chất của tín hiệu
○ Biểu diễn miền thời gian va biểu diễn miền tần số cho chúng ta thông tin về tính chốt của nguồn tin va kênh truyền
@s&o diễn miền thời gian và biểu diễn miền tần số cho chúng tơ thông tin về phổ của tín hiệu, phục vụ thiết kế bộ thu.
#ff02cb
1point possible (graded, results hidden)
Băng thông của tin hiệu la gi?
○ Vùng tần số được Cục tần số cấp phép cho kênh truyền
@ Tốc độ truyền dữ liệu của nguồn tin
Oving diss mà phần lớn năng lượng của tín hiệu tap trung ở đó
○ Tốc độ truyền tối da của kênh truyền
2-PSK?
(@oz liệu nhị phân được biểu diễn theo 2 gid trị thay đổi của góc pha tín hiệu cosine
)_Dữ liệu nhị phân được biểu diễn theo 2 gid trị thay đổi của góc pha
Dữ liệu nhị phân được biểu diễn theo 2 giá tri thay đổi của tén số
Không có phương an đúng
Tính chết “white” của AWGN la gì?
○ Không có dap án đúng
@ Một độ công suốt phổ tạp âm như nhau ở tan số cao vò khóc nhau ở tần số thấp
○ Một độ công suốt phổ tap ôm như nhau trên mọi tồn số
Mật độ công suốt phổ tap âm như nhu ở tần số thấp, và khác nhau ở tồn số cao.
#441358
1 point possible (graded, results hidden)
Thuột toán Gram-Schidt dùng để lam gi?
○ Xây dựng cơ sở trực giao của chùm tín hiệu
Oxy dựng cơ sở trực chuẩn củ chùm tin hiệu
Xây dựng cóc biểu diễn phối hợp tuyến tính của tín hiệu trong chùm

### Trang PDF 2

#441358
1point possible (graded, results hidden)
Thuột toón Gram-Schidt dùng để lam gi?
○ Xôy dựng cơ sở trực giao của chùm tín hiệu
((Š Xây dụng cơ số trực chuồn của chùm tín hiệu
○ Xôy dựng cóc biểu diễn phối hợp tuyến tính cia tín hiệu trong chùm
○ Không có đóp án đúng
( c lên các tín triệu tr
` "
BPSK điều chế với? -¬⁄ 4 Sk
○ 1bit/ký hiệu
○ 4bit/ký hiệu
○ 2bit/ky hiệu
○ khéng có đáp án đúng
Khdi niệm ISI là gì?
○ Inter Signaling Interference
œ® Inter Symbol Interference
ereymbonmerrerence
○ Inter Signal Interference
Không có dap an đúng
% I0 fyAv +00 nã

### Trang PDF 3

#dde562
1 point possible (graded, results hidden)
Điều kiện nào cần thỏa mGn để có một hệ thống truyền thông ky thuột số tốt
@ Tất cả các phương án đều đúng
○ Độ tincậycqo v
○ Công suết truyền thấp \L⁄
Tốc độ truyềncao  ⁄
1 point possible (graded, results hidden)
Tap âm trong chương trình học có tính chốt gi?
pe
Omer sian va ergodic = thêm hs 4.
— 058016972 foe Up vai
○ Trang, cộng, gausian ‘
Tome
○ Trắng, cộng, gaussian và nhân tạo
Trắng, cộng
#030a8f
1 point possible (graded, results hidden)
Phat biểu nào sau day đúng với tín hiệu công suất 9(t)
Tín hiệu công suất hội tụ đến một gié-tr+dương.
○ Tín hiệu công suốt có thể là hàm tuén hoàn
○ Tín hiệu có thể vừeè-tín hiệu năng lượng va tín hiệu công suất tùy thuộc vào khoảng thời gian xem xét
Tín hiệu công suất phôn kỳ khi ¿ -› oo
“
. ¬ vi ` < A
th lu ưng la s6) phúp nhc, la 7
.
u bền nit
○ Miền phẳng (Plane domain)
@ Miền tần số
Miền không gian
Miền thời gian
#496b27
point possible (graded, results hidden)
Phat biểu nao sau đây về dap ứng tồn số của bộ lọc thông thấp lò ding
○cho qua tất cả tần số dưới tần số cắt <
○ Cho qua tết cả tần số trên tan số đã xác định trước
○ Cho qua tết cả tan số giống nhau
○ Cho qua tất cả tồn số trên tan số cắt
#a9670d
1point possible (graded, results hidden)
Dap ứng xung cia bộ lọc root-raised cosine được xóc định bởi
○ Métham chữ nhật
Một hàm sin

### Trang PDF 4

○ Mét ham chữnhột

○ Mét ham sin

Một ham root raised cosine

○ Mét ham raised cosine

#aaSace

1 point possible (graded, results hidden)

Ví dụ về các bộ lọc théa man tiêu chi Nyquist không có ISI

Ox bộ lọc roised và bộ lọc root raised cosine RC

Bột lọc Raised | Rated —2 Ko LST
○ Bộ lọc Root raised cosine filter

○ Bộ lọc Cosine RC

#991474

1 point possible (graded, results hidden) Ns

Tỷ lệ kí hiệu (symbol rate) cho biết

○ Tỷ lệ nhận ký tự tối đa co

○ Tốc độ truyền ký tự tối đa

Băng thông tối đa được phan bổ cho hệ thống

○ Giá trị ISI tối đa cho phép.

#2c8747

1point possible (graded, results hidden)

‘Theo định lý lấy mẫu Nyauist~Shannon, hiện tượng aliasing xuất hiện nếu

Ow độ lốy mẫu phải nhỏ hơn hai lồn băng thông hệ thống t > a, tray.
Hiệu ứng aliasing được hỗ trợ bởi một định lý khóc, không phỏi định ly Nyquist-Shannon
○ Tốc độ lầy mẫu ít nhất gdp đôi băng thông hệ thống

○ Tín hiệu được lấy mau thươ
— :

### Trang PDF 5

—
pm...
Xét dạng meng cia tint) nin
+ S
or)
BH hie = CT €)
oy
pn mg ci be pan mth te) co tính nyo
○ im
i>
nd
○ *#
: '
° - 1
Ø +»
1
N
. ,
#d4d416.
‘point possible (graded, results hidden)
Phat biểu nào sau đây đúng về bộ lọc phối hợp (matched filter)
○ Nó đo lường mối tướng quan giữa tín hiệu nhộn được va đáp ứng xung của nó V
○ Các đặc tính của bộ lọc phối hợp (matched filter) phù hợp với tín hiệu đầu vào L⁄.
○ Đáp ứng xung của bộ lọc phối hợp (matched filter) phụ thuộc vỏo hình dang tín hiệu V7
○) rat cd 6p dn ten
‘#3b6d0f
1 point possible (graded, results hidden)
Đối với một tin hiệu truyền đi s (t) được định nghĩa như sau s(t) = 4,if0 < # <1\ and 2 < £ < 4,. Otherwise, s(t) =0. Tin hiệu nhận.
được r() = «(0 + n(t trong đó n(r)là nhiễu với một độ phổ công suốt Äụ/2 [W/H]. Tỷ số tn hiệu trên nhiễu tố dạ tại đu ro của
bộ lọc thích ngh là ————
J6A*/ No h
So + iP Ost <4 Wel r< 654
○ 2a /N Sté)= }
¬ o○ 0t/tWiš6
AN
3. BE É,
WN»w@œ = an
No \p
4t0 t ole
Be œ1 dt

### Trang PDF 6

po" MEN) Not

Ey œ3 “4v

a)

¬ + § Aidt = 34

(0) L

l& a>0 2a 2a

eee |e | đen |

mm.
=—

### Trang PDF 7

__ Nhược điểm của truyền thông kỹ thuật số. Ý ba a
○ a Chiphithdp hon F
Q○ b. Phức tạp hơn
Ge. Cannhiều bồng thông va phức tạp hơn
○ d. Cần nhiều băng thông.
Bang thông của tín hiệu 18 gi?
○ a. Tốc đô truyền tối đa của kênh truyền.
Ob. Ving tần số được Cục tần số cấp phép cho kênh truyền
(ÖĂc._ Vùng tan số mà phần lớn năng lương của tín hiệu tập trung ở đó
○ d, Tốc độ truyền dữ liệu của nguồn tin 5
. GPUYEE
‘Cong dung của eye diagram? b ty
-
— ○ a. Không cô đáp án đúng - - - bôi
___ O(Q Xác định thời điểm lấy mẫu tốiưu xác định đầu ra bỏ lọc phối hợp
○ 4. 3ếcdhih8đểntSxenMeu
MPR fa art
TOG Dự liệu nhị prin được biểu đến theo m gi tn thay đổi của góc phe tin iu cosine 72-22
OB. Dữ liệu nhị phân được biểu diễn theo m gi trị thay đối của góc pha. Ũ =o
○ € khong có Phương án dong 7
○ 4 Dữ liêu nhị phn được biểu diễn theo m giá trị thay đổi của tần số.
Phat biểu nào sau đây là đúng (chọn đáp án đúng nhất)? |
○ a. Biểu đến miền thời gin và biểu điễn miền tần số ho ching ta thong tin về thông lượng của Kênh truyền,
○) Biểu điến miền thời gan và biếu diễn miền tồn số cho chúng ta thông về phổ của tn hiểu, phục vụ thiết kế|
thụ
○ ○ Biéu điễn miền thor gian và biểu diễn miền tần số cho chúng ta hiểu biết đầy đủ về tinh chất của tin hiệu.
Oa Biểu diễn mền thời gian và biểu diễn miền tần số cho chúng ta thong tin về tính chất của nguờn tn và kênh...
Sy a 3 Dã Uae
| Tn đất whe ea AWGN ti? "m ~
"..- iL.
eerie ean ol in
tu *_Niện tượng IS xy ra bên miễn thời gan sau ac bên min 6:
ST 71,1. —
Ngực 1
○ OG Đo lọc íh hiệu phù hợp kênh tuyền, i
ah OB Do tnsố qui cao -
TT. 6 Do bién 6 tin hidu ton ¬.... ai Ẻ
○ 6. Do truyền đờ liêu qué nhanh. pot A SRI
pee Ì “Điều kiện nào cần thỏa min để cô một hệ thống truyền thông kỹ thuật sổ tốt |
| anssered. *
○ & Công suất truyền thấp
— OG Tất cổ các phương án
OE Tốcđộtmuyền œo ;
○ 4. Botinedy cao = Ga
“eae -|
SN Ais Bate ee 3Ì:
carer

### Trang PDF 8

9 Ấgtulthuyên nog hàm dòyếuðthngniotonmôhnh TOP
| Ea a eae sai
OG) mawuy <a
Ob Tang Uên ket
1 F |
O@ BẾ đưa bà toán ác định bit đ lậu truyền 8 thông qua vác inh dang bu iễn vector tương Ung HK
‘gan tọa độ + |
` b._ Để bi to xc nh it di eu yên ổ thông qua sác nh đạng bất đến dang sông in tượng ng ®
(O€ Để để đàng nhân dong be X:
○ tren đông bế hệu guả bơi <
` pie sao) (me aan
pete ]
○. Daritu nh phân được biếu didn theo 4 mức bến độ tín tu”
CD Da liêu nhị phân được biểu diễn theo 4 mức biển độ tí hiệu cosine |
Oe Darphin được ếu din theo pet 6b ï
(002 meee are ees na in 7 ae :
|, " mi —_—
| ee Sơ a =
TW Gram SRT Ging 2 —n
b 3 —
(a Không có đáp án đúng :
(OCB) Xy dưng cơ sở tực chẩn củ com tn gu b
OE _ Xây đụng các biểu diễn phối hợp tuyến nh của tín hệu trong chim |
Oa a SỐ ¬
“hres at alate ko introduction to dita ứangeioslod syeteme!
i E "Mẫu các thông tn tương tự cần truyền
ỒN ym huyện nu hát ương sng dang 6 ce got? —
Ou Rữlrechỏa. aimee
mu
GIẢ PB tây en ernest
○ Sm AOE
—_ O8. btu ` ‘iri (ce chuỗi dỡ lậu nhị phân
mm. es
hoc vai - Pies
¬ lạ + Làn, nA
__ Tngin tøng hương wn hc eit g7 TỶ:
CC & _ Trắng, công, gauslan.
CO. Tầng công
Oe Tống, công, gaussian và nhân tạo:
Wen, cong, gaussian và ergodic P
Phat biểu nào đứng: Điều chế tuyến tình near modvitor))' >>
○ 0.8 ng ○ ip tn dng : ‘ Maa ING
| ing tng co nu cn i tray cua tn 609 man 4 i
_ O_làkÿ thuật ha phổ tn hi en tn số sông mang tương Ong Pin
ˆ O(G) way thuật địa phế theo lê tò song mang tương ưng và bảng thôn
`...
lm..... TU
“nan n hon
.Ô á. Không có đáp ân đông,
○ by Inter Signaling interference
(○ & Inter Signal Interference
OG mer Symbot interference
che

### Trang PDF 9

vii ist gi?
○ 0 Không có ip bn đứng
Oh. ket Slonaling lneteronce
○ ter Signa ieterterence
OG ver Symbol interference
Mai thị phn duc biếu cd sha thn số khác nhau Hong?
Oa ps
Ob As
@ SK
Dd. Không co phương ăn nào dng
%
Truyền thông số th. vi thay đổi của mỗi tường
a không phụ thuộc
S() tmẫn cảm
D  _ không có đáp án ding
Od mắn cảm.
Say
○ ten hêu có năng lượng không hữu hàn
°
S502, tac
‘Kh nào thì SER tương ứng với BER? (1
Ta gin ely nu gấp min thi ian tuyền đông bi
1} TÉC 66 truyền kỷ hiệu va tốc đó truyền đông là như nha
> 6. Tha gan tuyên đông bê gíp m in hết gian tuyễn kỷ hệu
Bản nào sàuđy l bản tí số (đợi)?
Oa Fennec 0
Om Bánghheh A (ưng, dea )
Oe Bồ do dủanhiệtkếpholg tn v Ác
○ d Bản ghi âm thanh 4ˆ
exent Nhiệt độ hoạt đông của bộ thu pi
Nott
eee ( 13) Không ảnh hưởng đến khả nắng thu nhận.
Mead oot BS ha
= O® Thi
Oc Cao
5 d. Không có đáp án đứng
b
Queen2. 'Kênh AWGN là viết tắt của gì?
Naya
— ○ a Add White Gauss Noise
_. Ob. Adve White Gauss Noise
Š ○ Active White Gausian Noise
○ 4. Adcitional White Gaussian Noise
—. Bộ lọc phối hợp dung để lam gì? :
| Netyêt
pet 2 Tinh vung Voronoi
herald ○(6) Tính phép chiếu tin hiệu nhận được lên các tín triệu trong cơ sở trực chuẩn,
○) phép chiếu tin hiệu nhận được lên cóc tín triệu tro
`. x . 1 *

### Trang PDF 10

+ 8
D>
Ữ -2
+
Ar"
44 J
D

4 5
Or
Ễ

tị 2p
ar
b/s 40k

### Trang PDF 11

Bai kiểm tra
Hige phần i ia kỳ 2
Ỉ Hg vA nh Vhập môn kỹ thuật truyén thông = 174593 _
B “Rồi sạn: Sẽ phút
1 TRAE NGHIỆMI re
] Phin tr wt rk maim: —_ bee ————
| Gates No hi pho omc mc
jc a iieøi Sai NEEEIE-i
Shea a a a
1) Bp lọc hôn tp ime hot mi ce Ny R
dhakhe! heron 1 ee xerghtiegYD Ai xen
mi 1 không TT ng nu}
lạ gan nif Xí được nh bi vector ge đun máng A BỀN nat
TIÊ tới pa isotopy Om ing. Nhôm ee
| Bap pr oR Sata ohn A cm) ™ por OED 1x Ð Không Là bản aps
Pela nabs gi àe bo te dy seminal eh A Bến
TARE ig ice es meg STi ec Ta cocaine
(Luôn twa chọn được hàm x/ 14) Trong chim sao (constellation) của không gian tin kiện 167A
= dancin) hệ tảng lợi b đợc en wn tiểu Do y HT 0| Thư h 6 0 0018
nT), với a[n] = {+, ~#). : -
ĩ ae een totmi Fon sin (conetaion) con không gm tn iệu 16PASL
KỘ (Sạn roi Ge T050 22a
satiny 9 Begin BOS icing ing" PTO)
BS 16) Trong đều chế PSK tì cóc bít hông tn được liên Mf với đại I
cu rg EU iajiitechébingundiass?
tein acai eco” No. on masseese
Yếu si SƯ .C Bn độ sông mang TỐ, Cả pha và biên động ane
cation ad Ce go ta tiệt léAM ei rt là lề er, Tae
CI TT TT Tr—rM `, tường hợp bộ lo thông tấp ỷ tường, hiệ suất pi là tao nt
wae = ene 8
"` T phông da lo hệ Panto edn 303m Binge
ng suit lập trừng xung quanh Ty tong etm hợp ane hing bắp ý v49 P8
@ nh Suse asahi nà
7 soa 4 a
a monn ig 36cm i xo
ms, Am Tem 6 tệ ti 310 Na] cine se aR
7...
(han bàn kg cớ ie)
Ti ;
BNI ye omni co PN os ea arm ES
`...
... 8 Gin
ni Oening 8 1, Chea kta 8
oe a tec he ipa d11000092/6E Để
be đỘ thế này?”
Baines B0 bon BER performance identi -
san ` ..
`” = 18 i |
eon :
;
Ane
Bate
sc ...........
214m nh tho tin tưng 0p a -PSK phải được Hy mẫu vào Đi tên mọi Tí có Mô gi đễnghệ
Hite Nasa ie pheng tp hd ch vr tu ewido 1. Cảnh gi nà 6
MH wine hen mụn 0ẳmoàn cab iene ph So mo và PC go epee non
Se a. tesla súc Hệ non EE
Tế: io lt ca pd in Ce Thang
erro is cân 22) 8 sa hcp pp dis chế PSK vi CPC ame
oaks ni et ae ga = P0787. V6 0 làveae Á-Nhokm
Ũ
D Has the same BER
af -£#— new

### Trang PDF 12

Has the same BER
performance of a 2-PSK


## Cuối kỳ 2021 (2021-1)

*Nguồn: `Bản sao của Kỹ thuật truyền thông - cuối kì 20211.pdf`*

> PDF ảnh chụp màn hình; một số trang chỉ còn ảnh nền hoặc câu hỏi bị cắt. Những trang nhận dạng được giữ lại theo số trang PDF.

### Trang PDF 1

¬nốẮ

vụ W○ orn, |

‘ ay 7 |

2 a1 = |

9 0 |

t x t |

|

m=
|
y on €
4 ee
2 Í | fl * 74 AINA rh |
oh} 4 0 ———- Ị
Bài | am
4W lu
ue i x1

2 wy I |

RDRR○ VNI Telex 0 Viqr ® Tổng hop Tự động Chính AB○ dâu kiểu mới ( Bật Tt (F9) Ân Hiện bang điều Kiba Œ®)] N
Z :
_——
F d `

### Trang PDF 2

SPRATT "__
2 2 Ng
Ệ
|
# `
sca |
NT 2H VN TC Vi 8 Tông bop TY động BChinh 980 du kiêu mới [ Bật Tắt (F9) AnlHig Bang đều khin FS)
m 4 4) % 777 O
SS
® cas ›

### Trang PDF 3

Phát biểu nào đúng: Điều chế tuyến tính modulati Time left 0:42:22
kỹ thuật dua sẽ dịch chuyển tập trung quanh tần số |
b. Chiếu tín hiệu nhận được lên các tín hiệu trong hun, xác định biểu diễn vector của tín hiệu “gần nhất”, ánh xạ ngược xa
Sử dụng Voronoi và Maximum Likelihood, kết hợp ánh xạ ngược
d. Sử dụng tiêu chí Maximum Likelihood
lex Viqr ○ Tông hợp ○ Tự động E2Chính táế2Bö dau kiêu mới [ Bậu Tắt (E9) Ản Hiện bảng điển khiển (E8) ] |
= 548 PM
○ FB X)) sm

### Trang PDF 4

7 Nhiệt độ hoạt động của bộ thu phải
Mark ® a. Không ảnh hưởng đến khả nang thu nhận
b. Không có đáp án đúng
c Thấp
d. Cao
8 Hai giá trị nhị phân được biểu diễn bởi hai tần số khác nhau trong?
a. FSK
ñ À b. PSK
c.. Không có phương án nào đúng
d. ASK
9 Thế nào là một tiến trình ergodic?
rke ® a. Thuộc tinh thời gian và thuộc tính thống kê tương tự nhau
b. Tất cả đều đúng
○ Thuộc tính thời gian có thể được nghiên cứu từ thuộc tính thống kê
d.ˆ Thuộc tính thời thống kê có thể được nghiên cứu từ thuộc tính thời gian
Clear my choice
¥0.8 ○'Tät › VNI○ Telex ○ Viqr ® Tổng hợp ○ Tự động Chính tàEZBỏ dau kiểu mới [ Bậu Tắt (E9) Ân/ Hiện bang điều |

### Trang PDF 5

10 Thuật toán Gram-Schidt dùng để làm gì?
ked outc a. Xây dựng các biểu diễn phối hợp tuyến tính của tín hiệu trong chùm
b... Xây dựng cơ sở trực giao của chùm tín hiệu
c Không có đáp án đúng.
® d. Xây dựng cơ sở trực chuẩn của chùm tín hiệu
11 Kỹ thuật truyền thông nằm chủ yếu ở tầng nào trong mô hình TCP/IP
- a. Tang Liên kết dữ liệu
b. Không có đáp án đúng
c Tất cả các tầng, trừ tầng ứng dụng.
® d. Tầng Vật lý
12 Điều kiện nào cần thỏa mãn để có một hệ thống truyền thông kỹ thuật số tốt
k a. Tốc độ truyền cao
b. Công suất truyền thấp
c_ Độ in cay cao
® d. Tất cả các phương án
Clear my choice
VNI○ Telex ○ Viqr ○ Tổng hợp ○ Tự động EiChính tả#2Bỏ dấu kiểu mới [ Bật Tắt (F9) An/Hign bang điều khiên (E8) ]
mì

### Trang PDF 6

a 13 Quy trình chuyển mẫu tín hiệu tương tự sang dạng số được gọi là?
answered :
Oa Rời rạc hóa
aig b. Lượng từ hóa
○ Điều chế
d. S6hóa
IN
14 Nhược điểm của truyền thông kỹ thuật số
ee 3... Cân nhiều bang thông va phức tap hon
la b. Chỉ phí thấp hon
c_ Phức tap hơn
d. Cần nhiều bang thông
15 Điều gì lâm tín hiệu nhận được khác với tín hiệu đã được truyền đi (chon đáp án đúng nhất)?
>> 3... Do xuất hiện của các hiện tượng gây nhiễu nhân tao
bé tae b. Do xuất hiện của các hiện tượng gây nhiễu tự nhiên
○ Do xuất hiện của tap âm
d. Do xuất hiện của tạp âm và các nguồn nhiễu
JVNI ○ Telex ○ Viqr ® Tổng hợp ○ Tự động &Chinh tã#2Bỏ dau kiểu mới [ Bật/Tắt (F9) Ản/Hiện bảng điều khié

### Trang PDF 7

aS!

@ Dữ liệu nụ phan được bidy điền the trị thay đ/ a

f + h

`

18 i WGN là v

Additive Wh auss NOtS
Es ST
VI○ Telex > Viqr ® Tổng hop ○ Tự động E2Chính wEBo dầu kiêu mới ( Bật/Tắt (F9) An/Hign bang dite khiêu

### Trang PDF 8

> Phát biểu nao sau đây là đúng (chọn đáp án đúng nhất)?
a. Biểu diễn miền thời gian và biểu diễn miền tần số cho chúng ta thông tin về phổ của tín hiệu, phục vụ thiết kế bộ thủ
b... Biểu diễn miền thời gian và biểu diễn miền tan số cho chúng ta hiểu biết day đủ về tính chất của tín hiệu
c... Biểu diễn miền thời gian và biểu diễn miền tần số cho chúng ta thông tin về thông lượng của kênh truyền
4. Biểu diễn miền thời gian va biểu diễn miền tan số cho chúng ta thông tin về tinh chất của nguồn tin và kênh truyền
'
BER là gl
a. Bit Error Relay
b. Bit Evaluation Rate
Bit Error Rate `
d. Bit Efficient Rate
Bán tin nào sau day là bản tin số (digital)?
a. Độ đo của nhiệt kế phòng làm việc
b.. Bản ghi hình
file nhạc
d.. Bản ghi âm thanh
2 Telex ○ Viqr ○ Tổng hợp ○ Tự động E4Chính tá#2Bỏ dầu kiểu mới [ Bat/Tat (F9) Ản/Hiện bảng điều khiên (FS) ]
ma

### Trang PDF 9

Tine left 0
22 i 2
23
VNI○ Telex ○ Viqr ® Tổng hợp OT động @Chinh tả Bó dau kiểu mới [ Bậu Tát (F9) Ản/Hiện bảng điều khiên (F8))

### Trang PDF 10

25 Tín hiệu công suất là tín hiệu
AC a. à tín hiệu tuần hoàn va ang lượng hữu han
b.. không có đáp án đúng
là tín hiệu tuần hoàn và tồn tại tr 9 khoảng thời gian xác định
26 Tại sao xuất hiện ISI
3 a. Do lọc tín hiệu phù hợp kênh truyền
d. Do biên độ tín hiệu lớn
h
27 Một hệ thống truyền thông hoàn chỉnh bao gồm
Pas a,.. Ngưồn tin, Kênh truyền, Bộ thu, Bộ chuyến đổi đầu ra
re b. B○ chuyển đối đầu vào, Bộ phát, Kênh truyền, B○ thu, Bộ chuyến đối dau ra
¢ Ban tin, Bộ phát, Kênh truyền, Bộ thu
d. Bộ phát, Kênh truyền, Bộ thu
9.8 OTAt○ VNI○ Telex ○ Vigr @ Tổng hợp C Tự dong &@Chinh tá2Bö dau kiểu mới [ Bậu/Tắt (F9) Ản/Hiện bảng die

### Trang PDF 11

28 meee Time left 02997
29 ;
` |
30 20 phải bi hiệu qua cơ
Dé in xác định bit dữ tng qua xác định dạng biếu diễn vector tương ứng rên không giap tọa độ
Để truyền dòng bit hi
TA○ VNI○ Telex C Viqr ® Tong hợp ○ Tự động @Chinh We B○ đầu kiều mới [ Bậc Tắt (FD) An Hiện bảng điều khiên (F8) J SG... |
= sat mm
Ad) ~ Nm

### Trang PDF 12

Time left 02733
32 ủa tin hie
33 4-ASK là Phương pháp hóa tín h mà:
TÁC. VNI ○ Telex ○ Vigr ○ Tổng hợp ○ Tự động E4Chính taB6 dầu kiêu mới  BậuTất (F9) Ân/Hiện bảng điều khi ED] |
= 2.0) =< cae

### Trang PDF 13

1 kỹ thuật truyền thông
34 Nếu tì tín hiệu b tru h k sẽ truyền được
35 Kh thi SER tu g với BER
à b.. Thời gian truyền dòng bít gấp m lần t an truyền ký hiệu.
BS DTRC VNT○ Telex ○ Vigr® Tổng hợp ○ Tự động E4Chính ta&4B6 dau kiểu mới [ Bâu Tắt (E9) Án Hiện bang điều khiển (F8)] |
m S4 4) n 7


## Cuối kỳ 2022 (2022-1)

*Nguồn: `Bản sao của Kỹ thuật truyền thông - cuối kì 20221.pdf`*

> PDF ảnh chụp; có nhiều trang chụp nối tiếp/đè bút. OCR không khôi phục chắc chắn toàn bộ lựa chọn ở một số câu.

### Trang PDF 1

i Coe mẽ. `". ee |. oe ¬
h Be

Đáp ứng xung của bộ lọc phối hợp (matched filter) cho tín hiệu này là 7
○ su

Thợ

Lak P

È Đồ 3Ã
0 T q

o○ h(t) Ỹ

### Trang PDF 2

{ i i i a ee ee eT on it
" Tm(CGtchln H6 ee c2;
"m FT ^^ “vỗ nnmihngoop nn nhị mi
Ce ® Cả bộ lọc raised và bộ lọc root raised cosine |
i Ve ○) Bétloc Raised ae
II
Bộ lọc Root raised cosine filter
○ Bộ lọc Cosine | ae
#99fd74
| 1 điểm (có tích lũy, không hiển thị kết qua)
Tỷ lệ kí hiệu (symbol rate) cho biết |

### Trang PDF 3

TT " ma.
TT O○ Tiện tự tối đa co vá |
a ae ® Tốc độ truyền ký tự tối da

○ Bang thông tối da được phan bé cho hé thong

○ Giá trị ISI tối da cho phép

#2c8747

1 điểm (có tích lũy, không hiển thị kết qua)

Theo định lý lấy mẫu Nyquist-Shannon, hiện tượng aliasing xuất hiện nếu

### Trang PDF 4

H UVES) Ap AAR khác nhdu Ở tổ

### Trang PDF 5

„NT TT] Inter Signaling interference
○ Inter Symbol interference
○ Inter Signal Interference
Không có đáp án đúng
#de6a9f và

### Trang PDF 6

c2 000028000006 0l, a...
" ÔOÔ Mothamsin 0/2 | "Tình
\ ÔÔÔÒÔ _... @ Một hàm root raised cosine |
111W @ Métham raised cosine |
|
#3d3464
1 điểm (có tích lũy, không hiển thị kết quả)
ĐA Lan ennt raiearl ancina cá thd

### Trang PDF 7

m. n. dị tiện: :
i Vo "`. ND ụ DRE ‘

### Trang PDF 11

=........ ` &.

mm... (có tích lũy, không hiển thị kết qua) vn

po Phat biểu nào sau đây đúng với tin hiệu công suất g(t) q

và ○ Tín hiệu công suốt hội tụ đến một gid trị dương “3
ni @ Tín hiệu công suốt có thể là ham tuần hoàn F i 4
sẽ Tín hiệu có thé vừa là tín hiệu năng lượng va tín hiệu công suốt tùy thuộc vào khoảng thờig janx en

ee ○ Tin hiệu công suết phân ky khi ¿ -› œ aa

by i

### Trang PDF 12

Ll 202620210 ng ộ lọc phối hợp (matched fitter)

I lường mối tương quan giữa tin hiệu nhận được và dap ứng xung củanó......

=——__ ○j Gác đặc tính của bộ lọc phối hợp (matched filter) phù hợp với tín hiệu đầu vào hs.

ch ○ Pap ứng xung của bộ lọc phối hợp (matched filter) phụ thuộc vào hình dạngtínhiệu _.

= @ Tất cả đáp dn trên 4
Ƒ
~aZzinf _ if

### Trang PDF 13

een ' ii m i ‘snc thes if Bi
○ Trắng, cộng, agin | i
○) Trắng, cộng. gaussian và nhôn tạo
| | ○) Trắng, cộng |

### Trang PDF 14

○ Đáp ứng xung củc bộ lọc phối họ 5 :
ee oe phốt hợp (matched fiter) phy thuộc vaohinh dang tin hiệu in,
Tất cả dap ón trên i
#3b6d0f
1 điểm (có tích lũy, không hiển thị kết qua)
Đổi với một tin hiệu truyền đi s(t) được định nghĩa như sou s(t) = A,if0<t<1\and2<t<4,. Otherwise, s(t) = 0 Tín hiệu nhộn được r(£) = 5(#) +n()trong'
đó n(t) lò nhiễu với mat độ phổ công suốt No/2 [W/Hz]. Tỷ số tín hiệu trên nhiễu tối da tai đầu ra của bộ lọc thích nghĩ lẽ
—
@ 642/Ao
>) 24?/No
4A? /.No
A?/No
winded
„ mace
#a48bea

### Trang PDF 15

. Bằng thông của tín hiệu là gì? ầ 4
○ Ving tan số được Cục tần sổ cấp phép cho kênh truyền
○ Téc độ truyền dữ liệu của nguồn tin
○ Ving tần sổ mà phần lớn năng lượng của tín hiệu tập trung ởđó
○ Téc độ truyền tổi đa của kênh truyền

### Trang PDF 16

|
|
mm. ) Tốc độ lốy mẫu phải nhỏ hơn hai lồn băng thông hệ thống ae
○ Hiệu ứng aliasing được. heey bởi một định lý khác, không phải định lý Nyquist-Shannon -
Tốc độ lấy mẫu ít nhết gấp đôi băng thông hệ thống “7
○ Tin hiệu được lấy mẫu thưa a
bee
7
i.
if
#fa4e15 4 4
1 điểm (có tích lũy, không hiển thi kết quả) 3
SNR đề cập đến ì
○ Serial to notch ratio 4
○ Ty số tín hiệu trên nhiễu ‘

### Trang PDF 17

Ấ NA di
SNRs capdén ˆ
○ Serial to notch ratio
@ Tỷ số tín hiệu trên nhiễu ®
○ Serial to noise ratio
○ TY số tín hiệu trên notch
#Ocf6f8
1 điểm (có tích lũy, không hiển thị kết quả)
Xét dạng xung của tín hiệu s () như hình
* s(t)
1
k >

### Trang PDF 21

E7 TS k&..
Ce ○) B: băng thông tin hiệu băng cơ sở sẽ tập trung quanh tền số sóng mang (f0) và gid tri đối xứng (-f
R 7 ○ A: là kỹ thuật dua phổ tín hiệu lên tần số sóng mang tương ứng 2 Tả
○ Không có đáp grating =
: #dde562 =
== “4ˆ 2-2 «in In không hiển thị kết quả) =

### Trang PDF 24

=........ ` &.

mm... (có tích lũy, không hiển thị kết quả) vn

po Phat biểu nào sau đây đúng với tin hiệu công suất g(t) q

và ○ Tín hiệu công suốt hội tụ đến một gid trị dương “3
ni @ Tín hiệu công suốt có thể là ham tuần hoàn F i 4
sẽ Tín hiệu có thé vừa là tín hiệu năng lượng va tín hiệu công suốt tùy thuộc vào khoảng thờig janx en

ee ○ Tin hiệu công suết phân ky khi ¿ -› œ aa

by i

### Trang PDF 25

mm. .-—- y đúng về bộ lọc phối hợp (matched filter) k&..
`... ○ Né đo lường mối tương quan giữa tín hiệu nhận được và đáp ứng xung củanó........ <
ae ○ Cae đặc tính của bộ lọc phối hợp (matched filter) phù hợp với tín hiệu đầu vào sản
○ Pap ứng xung của bộ lọc phối hợp (matched filter) phụ thuộc vao hình dang tín hiệu |
@ Tất cả dap an trên 2
wohadnt ae

### Trang PDF 26

een ' ii m i "snc hes if Bi
○ Trắng, cộng, agin | i
○) Trắng, cộng. gaussian và nhôn tạo
| | ○) Trắng, cộng |

### Trang PDF 27

Ề #3b6dof *..
: 1 điểm (có tích lũy, không hiển thị kết qua) "
Đối với một tín hiệu truyền đi s (z) được định nghĩa như sau s(t)=A,if0<t<1\and2<t<4,. Otherwise, s(t) = 0. Tin hiệu nhận được r(t) =s() + )
Ỉ đó n(t) lò nhiễu với một độ phổ công suất No/2 [W/Hz]. TY số tín hiệu trên nhiễu tối da tại đầu ra cla bộ lọc thích nghĩ lời 4
○ 6A?/No ;
○ 247/No
○ 44?/No
○ #/No 3
#agsbea

### Trang PDF 28

. Bằng thông của tín hiệu là gì? ầ 4
○ Ving tan số được Cục tần sổ cấp phép cho kênh truyền
○ Tốc độ truyền dữ liệu của nguồn tin
○ Ving tần sổ mà phần lớn nding lượng của tín hiệu tập trung ởđó
○ Téc độ truyền tổi đa của kênh truyền

### Trang PDF 29

|
|
mo Tốc độ lốy mẫu phải nhỏ hơn hai lồn băng thông hệ thống ae
○ Hiệu ứng aliasing được. heey bởi một định lý khác, không phải định lý Nyquist-Shannon -
Tốc độ lấy mẫu ít nhết gấp đôi băng thông hệ thống “7
○ Tin hiệu được lấy mẫu thưa a
=
7
i.
if
#fa4e15 4 4
1 điểm (có tích lũy, không hiển thi kết qua) 3
SNR đề cập đến ì
○ Serial to notch ratio 4
○ Tỷ số tín hiệu trên nhiễu ì

### Trang PDF 30

NA nà Ni All
— §NRđếc@pđến
○ Serial to notch ratio
○ Tỷ số tín hiệu trên nhiễu ®
○ Serial to noise ratio
○ TY số tín hiệu trên notch
#Ocf6f8
1 điểm (có tích lũy, không hiển thị kết quả)
Xét dạng xung của tín hiệu s () như hình
* s(t)
1
{ >

### Trang PDF 34

ˆ Phót biểu nào đúng: Điều chế tuyển tinh (inearmodulation)? 7 -
Ce ......€) B: băng thông tin hiệu băng cơ sở sẽ tập trung quanh tền số sóng mang (f0) và gid tri đối xứng (-f
eee 7 ○ A: là kỹ thuật dua phổ tín hiệu lên tần số sóng mang tương ứng 2 Tả
○ Không có đáp gating =
: #dde562 =
== (ne 2-2 «in In không hiển thị kết quả) =


## Cuối kỳ 2023 (2023-1)

*Nguồn: `Bản sao của Kỹ thuật truyền thông - cuối kì 20231.pdf`*

> PDF ảnh chụp màn hình; nhiều ảnh là phần tiếp nối của cùng một câu hỏi. Câu trùng được giữ theo trang để đối chiếu.

### Trang PDF 1

` 4145 Trac nghiệm
8 kị 10
W Bookmark this page
13 14 15
t9 119 llbo Question #902042
'point possible (ungraded, results hidden)
Tin hiệu điều chế ASK có băng thông
28 29 30
Một nửa băng tần cơ sở
Bang băng tần cơ s¿
Gấp đôi băng tần cơ sở
Không có đáp án đúng
Question #3d020f
‘Point possible (ungraded, result hidden)
Nhiều Gauss được gọi là (chon iu trổ lời đúng nhất)

### Trang PDF 2

3 “ 5 ( TRAN
8 9110
Question #3d020f
1B. 19 2o
hề ra † point possible (ungraded, results hidden)
23 || 24) 25 Nhiễu Gauss được gọi là (chọn câu trả lời đúng nhất)
281129 lao Nhiều xanh
Nhiễu tuân theo phân bố chuẩn
Nhiễu trắng
Nhiễu đỏ
Question #fe0658
1boint possible (ungraded, re 4Its hidden)
Với tín hiệu s ( sin (3000) + cos (5000z2), chu kỳ lấy mẫu Nyquist là
ở fe

### Trang PDF 3

3 4 5 | `
8 || 9 1110
a cal Question #feO658
18 191120 1 point possible (ungraded, results hidden)
2: 4/95 Với tin hiệu s (#) = 1 + sin ( 30007t) + cos (5000z), chu kỳ lấy mẫu Nyquist là
29 30 0.2ms
0.4ms
0.3ms
0.1ms
Question #896qe3
1 boint possible (ungraded, result: hidden)
Số bit dữ liệu được truyền t ong một giây được gọi là
Tốc độ báo hiệ u dữ liệu
Fi b
ei

### Trang PDF 4

○) 0.1ms
9.110
14 15
Question #896ae3
1 point possible (ungraded results hidden)
So bit dữ liệu được truyền trong một giây được gọi là
Tốc độ báo hiệu dữ liệu
Tốc độ điều chế
Mã hóa Ì
Không có đép án đúng
Question #‡e667B0.
‘point possible (ungraded, results hidden)
. _

### Trang PDF 5

4 5
○) Không có đáp án đúng
9 llto
\ 19 20
aaa ce Question #66750
2 293)\3 ‘point possible (ungraded, results hidden)
Điều chế dùng để
Truyền tải khác nhau riêng biệt
Đảm bảo rằ ng thông tin có thể được truyền đi trên một khoảng cách dời
Cho phép sử dụng ăng- ten khả thi
Gi am băng thông ,
Question #59360
{Point possible (ungraded, results hidden)
D@LL
a ”
2

### Trang PDF 6

4\| 5 ○) Giảm băng thông
30
0 \\ 19/1420
34241125 Question #593a60
28. 29 30 1 point possible (ungraded, results hidden)
Tap âm trong chương trình học có tính chất gì?
Trang, cộng, gaussian và nhân tao
Trang, cộng, gaussian và ergodic
Trắng, cộng, gausian
Trắng, cộng
Question #a6a5bb
‘point possible (ungraded, results hidden)
Ghe met hê thống aữ dung chòm sao điểu chế adm 619 tin hiệu điều chế được xâv dưng từcg sở †

### Trang PDF 7

Trang, công, gaussian va nhân tao
Trồng, cộng, gaussian và ergodic
Trang, công, gausian
Trang, céng
Question #a6gBbb.
1 point possible (ungraded, results hidden)
Cho một hệ thống sử dung chòm sao điều chế gồm 512 tín hiệu điều chế được xây dựng từ cơ sở trực
véc tơ cơ sở. Nhộn định nào sau day la đúng.
Hệ thống nay khong'tén tai trong thực tê vi từ 2 véc tơ cơ sở chỉ xây dựng được 2 tín hiệu điều ch
Bộ thu với bộ lọc phối hợp (matched filter) cần sử dụng 512 bộ lọc thông thấp tương ứng vơi 612 t
Bộ thu tương quan phức tap hơn bộ thu sử dụng bộ lọc phối hợp (matched filter)
Bộ thu với bộ lọc phối hợp (matched filter) cần sử dụng 514 bộ lọc thông thấp (812 bộ lọc cho t u đi
chế và 2 bộ lọc cho các véc tơ cơ sở) để khôi phục tín hiệu
4x enc
D{1L
a

### Trang PDF 8

N00). THỊ 00M) ME wn he .= s2 =>...
0 0711111 1111100 S0UQQV)JU GUNG,
Hệ thống này không tồn tai trong thực tệ vì từ 2 véc tơ cơ sở chỉ xôy dựng được 2 tín hiệu điều chế
Bộ thu với bộ lọc phối hợp (matched filter) cần sử dụng 512 bộ lọc thông thấp tương ứng vơi 512 tín hiệu
Bộ thu tương quơn phức tạp hơn bộ thu sử dụng bộ lọc phối hợp (matched filter)
Bộ thu với bộ lọc phối hợp (matched filter) cần sử dụng 514 bộ loc thông thấp (512 bộ lọc cho tín hiệu điều
ché và 2 bộ lọc cho cúc véc tơ cơ sở) để khôi phục tín hiệu
Question #bdb9f2
1 point possible (ungraded, results hidden)
Ta định nghia f, và f,, lần lượt là tan số lấy mẫu và tần số thông tin. Phổ tín hiệu lấy mẫu có thé không bị chéng
héo khi và chỉ khi
fi †
fa > Uf
dx enc
%

### Trang PDF 9

1d đình nghia 7, và 7„ lần lượt la tần số lấy mau và tần số thông tin. Phổ
\ V○ ƒm Gn số lấy mẫu và tần số thông tin. Phổ tín hiệu lấy mẫu có thể khô ý
Ni nh biên i - iệu lấy mi
chẻo khi va chỉ khi eu lây mau có thê không bị chồng.
ƒ,>057„
1<:
đa 2Ƒ„
Question #d32601
1 point possible (ungraded, results hidden)
Phat biểu nào sau day bing về một cơ sở trong kỹ thuật truyền thông
Không gian tín hiệu có thể được xóc định đầy đủ bởi một tập hợp con của các tín hiệu cơ sở
Nó có tính chat trực giao và không gian tín hiệu được xác đính dựa trên tổ hợp tuyển tính của tất t
Các tin hiệu cơ sở có thể không trực giao nhưng phổi có năng lượng. fon vị
Không có dap án đúng
dx me 3
ere
DELL
r %
N )

### Trang PDF 10

○) Không có dap án đúng
Question #02d1d8
point possible (ungraded, results hidden)
Đổi với một tin hiệu truyền di s (¢) được định nghĩa như sau s(t) = 4, if0 < ¿ < 1 và 2 < # <4, Otherwise. s (2) = 0. Tí
hiệu nhận được r (#) = s(t) +  (¿) trong đó n (¿) là nhiễu với mat độ phổ cor g suất No/2 [W/Hz]. Tỷ số tín hiệu trên
nhiều tối da tai đầu ra của bộ lọc thích nghỉ là
4A? No "
6A?/Nụ
2A? / Ne
A? /No
4x ene
D@ALL ==——
zx ge
uae! ; `

### Trang PDF 11

Tối đa hóa hiệu suất phat hiện cho quá trình 5(t) > up
Question #e03ff3
1 point possible (ungraded, results hidden)
ASK hiểm khi được sử dung trong modem vi

Nó rất nhạy cảm với nhiều

Nó chỉ quan tâm đến biên độ

a)

Nó chỉ chuyển giữơ trang thái ON va OFF

Không có dap án đúng

Question #02d1d8

x. NG
’ — thi :

### Trang PDF 12

Question #f3d4ce
1point possible (ungraded, results hidden).
Phat biểu nào sau day đúng với cơ sở trực chuẩn
B: Cùng một tập độc lập tuyển tính, nếuviết theo một thứ tư khóc thì sẽ tao ra cùng một cơ sở trực chuẩn
A: Cùng một tập độc lập tuyến tính, nếu viết theo một thứ tự khác thì sẽ tạo ra một cơ sở trực chuẩn khác
○: Bat kỳ cơ sở nào trong không gian vectơ hữu hạn chiều cũng có thể xác định “inner product” mà với nó cơ sở
trở thành trực Chuẩn
Cả A vò C đều đúng
Question #e097e7
1 point possible (ungraded, results hidden)
dx ine
Po:
D@LL “ —
S

### Trang PDF 13

: Ề w cc
3 9 |) 10
3.) 141) 18 Question #e097e7
18 \\ 19 (90 ‘point possible (ungraded, results hidden)
Hệ thống BPSK điều biến với tốc độ
4 bit/ky tự
28 29 30
2 bit/ky tự
3 bit/ký tự
1bit/ký tự
Question #d22c72
1 point possible (ungraded, results hidden)
Trong m K, kh ○, xúc suốt lỗi sẽ tiến tới
1
Giới han

### Trang PDF 14

19 1120
24.25 Question #d22c72
311 29.1) 35 1 point possible (ungraded, results hidden)
Trong m-PSK, khi m -› oo Xúc suất lỗi sẽ tiến tới
1
Giới han
0
Không có dap án đứng
Question #f7ec09.
Tpoint possible (ungraded, results hidden)
Phat biểu nào sau dav đúng với tin hiêu năng lượng ot)
" lên ahs = Xe
Siete

### Trang PDF 15

19 20 ) Giới hạn
a TU ) 0
Không có dap án đúng
Question #f7ec09
1 point possible (ungraded, results hidden)
Phat biểu nào sau đây đúng với tín hiệu năng lượng 9 (2)
Tín hiệu năng lượng là một hàm không liên tục
Tín hiệu năng lượng có biên độ tiệm cận 0 khi¿ ¬ œ
Tín hiệu năng lượng có biên độ không giới hạn khi  -› oe
Không có đáp án đúng

### Trang PDF 16

99430
Question #e5fec0 )
point possible (ungraded, results hidden)
Tốc độ dữ liệu được định nghĩa là
) Thông tin trên một đơn vị thời gian
{hy
Tỷ lệ thông tin
Số bit thông tin trung bình mỗi giây
Tốt cả đáp án trên
——
\ ¬
= *

### Trang PDF 17

as a timed exam, i | 4 TÚ lệ ,
‘ xam, ue timer on the tight shows the time femaining in the exam, To receive credit for problems, you must
select “End My Exam", Show Less
5
Question #c8062d
10
I point possible (ungraded, results hidden)
RÌI TM Thời gian rung chuyển (time jitter) là
PHÙ ấm Thay đổi tần số
4.25 Thay đổi biên độ
29 ||'30 Độ lệch vị trí của các xung
Tốt cỏ dap dn trên
Question #45c9d2
1 point possible (ungraded, results hidden)
Đổi với một hệ thống truyền thông kỹ thuật số với tốc độ bit A7 kbps, mức điều che 16-PSK, và b R
số roll-off +, băng thông hệ thống là
2M(1 + a) kHz
M (14 a) kHz
ụ Mtn x a6

### Trang PDF 18

1 point possible Cungrade d, results hidden)
Tích chập trong miền thời gian ld phóp nhân tr nợ

Miễn thời gian

Miền phẳng (Plane domain)

Miền không gian

Miễn tồn số

"Z5
Fn f r ,

### Trang PDF 19

\90 eXoatm, The timer on the ri i
IGht shows the time remainin i i
E i ig in the exam. To recei
End My Exam", Showllese Ve credit for problems, you must
○) Tết cỏ dap dn trên INU t0 TT h —
af Question #45c9d2
1 Point possible (ungraded, results hidden)
in Đôi với một hệ thống truyền thông kỹ thuật số với tốc độ bit At kbps, mức điều chế 16-PSK , và bộ lọc RRC vá
30 Số roll-off a, băng thông hệ thống là
2M (1 + a) KHz
M (1+ a) kHz
2M (1 +a) /2kHz
M (1+ a) /4kHz
Question #416390
{point possible (ungraded, results hidden),
Đồ thi mat cung cấp một ý tưởng về dx mẽ OM

### Trang PDF 20

5 ○) M(1+a) kHz
Ny 2 !
10 ○) 2M (1+) /2kHz
HE ) M(I+œ)/4kHz
'|l2o
29 30
Question #416390
1 point possible (ungraded, results hidden)
Đồ thi mốt cung cdp một ý tưởng về
Phương thức điều chế
Sự thay đổi thời giofhpiữe cdc tín hiệu
Tỷ số tín hiệu trên nhiễu
Tất cô đáp an đều đúng

### Trang PDF 21

` 22/7/7111 11 110/117 the exam. To receive credit for problems, you rn
b\"End My Exam’, Show Less
) Tốt có dap dn đều dung
10
20 Question #1cc19
25 1 point possible (ungraded, results hidden)
iN Biéu thức liên hệ giữa tín hiệu z(t) với phổ của nó x (fF,
Không có mối quan hệ giữa z(t) và X (7)
x(t) |? =\XỨ)Ì,Vt.7
ƒŠ.rŒ)I?dt= ƒ® |X 0) Par
x (t) X(f) 7, Wes F
Next >
Pe
Ps |
: W
X š


## Cuối kỳ 2023 (2023-2)

*Nguồn: `Bản sao của Kỹ thuật truyền thông - cuối kì 20232.pdf`*

> Bộ đề này có trang trùng lặp và một số ảnh màn hình mờ. Các câu đọc rõ từ trang 1–8 được chép riêng bên dưới; các trang 9–16 là bản chụp lặp/khó đọc.

### Trang PDF 1

=———==—a =
Tự luận

### Trang PDF 2

‘209 emp
6 mn Đồ thị mắt cung cốp một ý tubing về
PRI) °¬............

### Trang PDF 3

|Êlexem. The timer on the right ‘shows the time ‘emaining inthe exam, To receive credit for problems, youmon AE
nd My Exam’. show Less

Question #3e772g

‘Point Possible (ungraded, resuts hidden)

8 —-L

### Trang PDF 4

5-8
Bem ...
e

### Trang PDF 5

○ Answer submitted. me —
an ==
| ‘Dam bảo rằng thông tin có thể được truyền đi trần một k

e

### Trang PDF 6

Dsbenn 0722000 ay Torctive ction you mn OO
Set EldM Đam quay vo

s ——__
L torte tee ia ộ

M ° \

### Trang PDF 7

5 Question #846652
Pex tafe (\/B)

safe (y
P.=‡et2 (3B)

### Trang PDF 9

sim =
Tự luận

### Trang PDF 10

‘809 exam
6 mn Đồ thị mắt cung cốp một ý tubing về
pm G5225...

### Trang PDF 11

Msc. Tho timer onthe right shows the ‘me remaining inthe exam. To receive TỶ.
Nd My Exam”. Show Lese

Question 237730

"Point possible (ungraded, results hidden)

5

### Trang PDF 12

=

anm.....
"BE...

HE...

### Trang PDF 13

○ Answer submitted. me —|
a ==
| ‘Dam bảo rằng thông tin có thể được truyền đi trần một ki

### Trang PDF 14

`".
nh...
HH.

bo | :

Bị

### Trang PDF 15

5 Question #846652
Pex tafe (\/B)

safe (y
P.=‡et2 (3B)

### Trang PDF 16

a.
a eet tareta son
E Question #5017379


## Giữa kỳ 2022 (2022-1)

*Nguồn: `Bản sao của Kỹ thuật truyền thông - giữa kì 20221.pdf`*

> PDF ảnh chụp màn hình; nội dung câu hỏi phần lớn đọc được, công thức và lựa chọn ở vài câu cần đối chiếu ảnh gốc.

### Trang PDF 1

Kết Thú 8i ThịcủaTöi — 0:29:58 4

Ban dang thơm gia "Để 1" là một kỳ thi tính giờ. Đồng hồ ở bên phải hiển thị thời gian còn.

lợ tong bath. nhộn được điểm cho các câu hồi, an phổi chọn “O7 cho ting côu hồi

trước khi bạn chọn "Kết thúc bai thi củo tôi". Hiển thị rút gọn
(=) Khẩnhee > péthioigaki > Dé1 > Câuhỏiđết
Câu hỏi để 1
#coelsd
điểm (có tích lũy, không hiển thị kết quổ)
Một hệ thống truyền thông hoàn chỉnh bao gồm?
○ Nguồn tin, Kênh truyền, Bộ thu, Bộ chuyển đổi đầu ro
○ Bain tin, Bộ phát, Kênh truyền, Bộ tha
○ Bộ chuyển đổi đầu vao, Bộ phat, Kênh truyền, Bộ thu, Bộ chuyển đổi đầu ro
○ Bộ phát, Kênh truyền, Bộ thụ
499229
‘1 điểm (có tích lũy, không hiển thi kết qué)
Phat biểu nao sau đôy là đúng (chọn đáp án đúng nhất)?
○ Biểu diễn miền thời gion va biểu diễn miền tồn số cho chúng ta thông tin về thông lượng oda kênh truyền
○ Biểu diễn miền thời gian va biểu diễn miền tổn sổ cho chúng ta hiểu biết đổy đủ về tính chất của tín hiệu
○ Biểu diễn miền thời gion và biểu diễn miền tần số cho chúng ta thông tin về tỉnh chốt của nguồn tín va kênh truyền.
○ Biểu diễn miễn thời gian va biểu diễn miền tần sổ cho chúng ta thông tin về phổ củo tín hiệu, phục vụ thiết kế bộ the

sử
#H02cb
1 điểm (có tích lũy, không hiển thị kết qué)
Băng thông củo tin igual?
○ Vùng tổn số được Cục tần số cấp phép cho kênh truyền
○ Tốc độ truyền dữ iệu của nguồn tin
○ Vũng tổnsố mà phần in ning lượng ca tin hu tập trung ð đồ
○ Tốc độ truyền tối đo cia kênh truyền
oa
[ceerana Specht]
"https:/istudy.soict.aicourses/course-v1;SolCT+IT4593+2022-1/coursewareec474fe85bf64d07a5ef6eb089ec 13d0/0917e4b092624e0e981d8cb1c8c77... 1/8.

### Trang PDF 2

| e2s5

Ban dang tham gia "ĐỂ lò một kỳ th tinh gid. Đồng hồ ở bên phải hiển thị thời gian còn
lợi trong bai thi Để nhộn được điểm cho các céu hôi, bọn phi chọn “Gis” cho từng câu hồi
trước khi bạn chọn 'Kết thúc bai thi củo tôi"

○ Diệu nhị phan được biểu diễn theo 2 gió trị thay đổi cba góc pha

○ Ditligu nhị phôn được biểu diễn theo 2 gió trị thay đổi cia tồn số

(○ Không có phương én đứng

#eOdaSf

1điểm (có tích lũy, không hiển thị kết qué)

Tính chét “white” của AWGN lò gi?

○ Không có đóp én đúng

○ Mat độ công suốt phổ tạp âm như nhau ở tổn sổ coo va khác nhou ở tần số thấp

| Một độ công suất phổ tạp am như nhou trên mọi tên số

○ Mat đồ công suốt phổ tap ôm như nhou ở tổn sổ thấp, va khóc nhau 6 tần số cao

Sử

#441888

1điểm (có tích lũy, không hiển thị kết qua)

Thuột toón Grom-Schidt dùng đổ lòm gi?

○ Xây dựng cơ sở trực gieo cia chùm tín hiệu

○ Xây dựng cơ sở trực chuẩn cia chim tín hiệu

○ Xây dựng cóc biểu diễn phối hợp tuyến tinh của tín hiệu trong chim

○ Không có đóp én đúng

ot

#8eb338

điểm (có tích ly, không hiển thị kết qué)

Bộ lọc phối hợp dùng để làm gi?

○ Xác định biểu diễn vector

○ Tính phép chiếu tn hiệu nhộn được lên cóc íntriệu trong cơ số trực chuẩn

○ Tĩnh ving Voronoi

○ Chống lạihiện tượng IS!
hitpsstudy. sơicaicoursesJoourse-xf:SolCT+ITAS99+2022-1Icoursewarelec474fe880fB4d07a5eföeb089eo13d010917e4u092624c0e981d8cbfcBc77.... 218

### Trang PDF 3

| e2s5
Bọn dang tham gia "ĐỂ lò một kỳ th tính gid. Đồng hồ ở bên phải hiển thị thời gian còn
lợi trong bai thi Để nhộn được điểm cho cóc céu hôi, bọn phi chọn “Gis” cho từng câu hồi
trước khi ban chọn "Kết thúc bồi thị củo tôi"
BPSK điều chế vai
Ð 1blV/ký hiệu
○ 4bi/kỹhiệu
○ 2bi/ký hiệu
○ không có đáp dn đúng
#130746
1điểm (có tích lay, không hiển thi kết qu)
Khối niệm lSllà gì?
) Inter Signaling interference
○ Inter Symbol Interference
○ Inter Signal interference
○ Không có đếp én đứng
#de6o9t
1điểm (có tích lũy, không hiển thị kết quổ)
Phốt biểu nào đúng; Điều chế tuyến tính (linear modulation)?
○ aves
○ B băng thong tin higu bang cơ sở $8 tộp trung quanh tổn số sóng mang (f0) và giá tr} dd xứng (-f0)
○ Asli kỹ thuật đưa phổ tín hiệu lên tổn số sóng mang tương ứng
○ Không có đáp én đúng
#ddeS62
1điểm (có tích lũy, không hiển thị kết gud)
Điều kiện nào cần thỏc mãn để có một hệ thống truyền thông kỹ thuật số tốt
○ Tết cả các phướng én đều đúng
○ Độ tincôy cao
Hgs//su/sơicL3icourseslootrae-vl:SølCT+IT4583+2022-1/coursewareiao474feBSbf4d07a5efBcb0Bc13đ0.0917e4b092624e09981dặcbfcBc77.... 3/8

### Trang PDF 4

| e2s5

Bọn dang tham gia "ĐỂ lò một kỳ th tinh gid. Đồng hồ ở bên phải hiển thị thời gian còn
lợi trong bai thi Để nhộn được điểm cho cóc céu hôi, bọn phi chọn “Gi” cho từng câu hồi
trước khi ban chọn "Kết thúc bài thì củo tôi"

#360809

1 diém (có tich lũy, không hiển thi kết qu)

Tap ôm trong chương trình học có tinh chất gl?

○ Trồng, cộng, gaussian và ergodic,

○ Trồng, cộng, gausian

○ Trồng, cộng, gaussian và nhan tạo

○ Trắng, cộng

out

#o80s8t

1điểm (có tích lũy, không hiển thị kết qua)

Phót biểu nào sau day đúng vớ tín hiệu công suốt 9(t)

○ Tínhiệu công suốt hội tụ đến một gió trị dương

○  Tínhiệu công suốt có thể là hàm tuần hoàn

○ Tínhiệu có thé vse lồ tn hiệu nông lượng vò tín hiệu công suốt tùy thuộc vöo khoởng thời gian xem xót

○ Tínhiệu công suốt phân kỳ khit ¬ 2°

#212596

1 diém (có tích lũy, không hiển thi kết quổ)

Tích chộp trong miễn thời gion a phép nhân trong

○ Miền phẳng (Plene domain)

○ Miền tổn số

Miền không gion

○ Min thời gion

#496b27

1điểm (có tích lũy, không hiển thị kết qu)

Phút biểu nào sau day về đáp ting tần số củo bộ lọc thông thấp lé đúng

( #etereingSttch out ]s dưới tần số cắt
Hgs//su/sơicL3icourseslootrae-vl:SølCT+IT4583+2022-1/coursewareiao474feBSbf4d07a5efBcb0Bc13đ0.0917e4b092624e09981dBcbfcBc77.... 4/8

### Trang PDF 5

| e2s5

Bọn dang tham gia "ĐỂ lò một kỳ th tính gid. Đồng hồ ở bên phải hiển thị thời gian còn
lợi trong bai thi Để nhộn được điểm cho cóc céu hôi, bọn phi chọn “Gis” cho từng câu hồi
trước khi ban chọn "Kết thúc bài thì củo tôi"

#096704

1điểm (có tích lũy, không hiển thi kết qu)

"Đếp ứng xung cia bộ lọc root-raised cosine được vóc định bồi

○ Mộthàm chữ nhật

○ Met ham sin

○ Motham root raised cosine

○ Motham raised cosine

#943464

điểm (có tích lũy, không hiển thị kết qué)

Bộ lọc tootroised cosine có thể

○ Giảm nhiễu liên ký tự trong tín hiệu nhận được

○ Tăng thành phần tổn số thấp của tín hiệu mong muốn

○ Giảm thiểu tốt cô nhiều tổn số từtin hiệu nhộn được

○ Không có đóp én đúng

#ooSAco

1điểm (có tích lay, không hiển thị kết qua)

Vi dụ về cóc bộ lọc théa man tiêu chí Nyquist không có IS

○ Cổ bộ lọc raised và bộ lọc root raised cosine

○ Bột lọc Roised

○ Bộ lọc Root raised cosine iter

○ 86 lạc Cosine

#o9d4

Í Eesecingspeeehape b hiển thịkết qué)
Hgs//su/sơicL3icourseslootrae-vl:SølCT+IT4583+2022-1/coursewareiae474feBSbf4d07a5efBcb0Bc13đ0,0917o4b092624e06981dặcbfcBc77... 8

### Trang PDF 6

0:29:55
Ban dang tham gia "ĐỂ lò một ky th tinh gid. Đồng hồ ở bên phải hiển thị thời gian còn
lợi trong bai thị. Để nhộn được điểm cho cóc céu hồi, ban phổi chon “Gif” cho từng côu hỏi
trước khi ban chọn "Kết thúc bồi thì củo tôi"
○ Gió trịlSltối đo cho phép
Sử
#268747
1điểm (có tích lũy, không hiển thi kết qué)
Theo inh i lấy mẫu Nyquist-Shannon, hiện tượng aliasing xuất hiện nếu
○ Tée độ lấy mẫu phối nhỏ hơn hơi lồn băng thông hệ thống
○ Hiệu ứng diosing được hỗ trợ bởi một địnhlý khóc, không phôi định lý Nyquist-Shonnon
○ Tée độ lấy mẫu it nhất gốp đôi bang thông hệ thống
○  Tínhiệu được lốy mẫu thực
Sử
tasers
1điểm (có tích lũy, không hiển thi kết gud)
SNR để cộp đến
○ Sønielto notch ratio
○ Ty số tínhiệu trên nhiều
○ Serial to noise ratio
○ Tỷ số tínhiệu trên notch
Sử
#Oct6f8
1điểm (có tích lũy, không hiển thị kết gud)
XXét dong xung củ tín hiệu s(() như hình
+t
L1
° 1
‘Bép ứng xung của bộ lọc phối hợp (matched filter) cho tín hiệu nòy là
[ Generating Speech Gust |
hitpsstusy soit alcoursestcourse-vt So1GT+1T4593+2022-"/eoursewarelect7 4feBSbI64d07aSetBeb089ec13d010917e4b082624e0098d8cbIc8C77.... 6/8

### Trang PDF 7

0:29:65
Ban dang tham gia "Để 1" là một kỳ thi tinh giờ. Đồng hồ ở bên phải hiển thị thời gian còn.
Ig trong bởi th. Để nhộn được điểm cho các cu hồi, ban phối chọn “is” cho từng câu hồi
trước khi bạn chọn 'Kết thúc bồi thí của tô:
ot
ch | hit)
7 ,
° T
Otay
th
° T
fe rn
fe) Mỹ
1
T oO. >
Sử
#⁄44d446
1 điểm (có tích lũy, không hiển thị kết qué)
Phat biểu nào sau day đúng về bộ lọc phối hợp (matched filter)
○ Né đo lường mối tương quan giữa tín hiệu nhộn được va đóp ứng xung của nó
○ Cée độc tính của bộ lọc phố hợp (matched filter) phi hợp với ínhiệu đầu vào
○ 6p ứng xung củo bộ lọc phối hợp (matched fiter) phụ thuộc vào hình ang tínhiệu
○ Tất cả đáp án trên,
Sử
#3b6dot
ett tog dn bt g4)
erereting Speech Out
'htps://study.soict.aiicourseslcourse-v†:SolCT+IT4683+2022-1/coursewareec474fe85bf64d07a5efBeb089ec 13d0/0917e4b092624e0e98 1d8cb1cBc77... 7/8

### Trang PDF 8

0:29:55
Ban dang tham gia "ĐỂ lò một ky th tinh gid. Đồng hồ ở bên phải hiển thị thời gian còn
lợi trong bai th Để nhộn được điểm cho cóc céu hai, ban phổi chon “ii” cho từng côu hỏi
trước khi bạn chọn 'Kết thúc bai thi củo tôi"
○ 242/8,
3 442/N,
3 AM
#o48beo
1điểm (có tích lay, không hiển thị kết qua)
Nổu tn hiệu đồu vòo s(t) = -'" được dua đến bộ lọc thích nghỉ, tín hiệu dura sẽ có phổ biên độ là
Í Semerging Speech Outpt |
hitpsstudy. sơicaicoursesJoourse-xf:SolCT+ITAS99+2022-1Icoursewarelec474fe880fB4d07a5eföeb089eo13d010917e40092624c0e981d8cbfcBc77.... 818


## Giữa kỳ 2023 (2023-1)

*Nguồn: `Bản sao của Kỹ thuật truyền thông - giữa kì 20231.pdf`*

> PDF scan đề giấy; OCR có lỗi ở phần công thức và một số câu, giữ nguyên mức nhận dạng để tránh tự suy diễn.

### Trang PDF 1

ovr xe gt cơ nọ ten va MSSV vào dé. Nộp để cùng với bài lăn, Sài làm không có dé sẽ không được chắn.)
oan 1 TRAC NGHIỆM. B
Hy ie lựa chị tông phải là 6 Tín hiệu x( có dạng đỗ thi như hình ay, vấc định
BH on ` T , = 1
B. Biểu đồ thống kê nồng độ bụi m tại một điểm tron k ae
4 Seat ác se hứng kho ngà 1.34
2) Phát tiện tui iy là đút n ]
tự là tín hiệu không lặp lại —
A. Di _
Bisa)
3) Khả năng khá
truyền thông tương tự. |
Ỉ hợp 5
B. Truyền
A |
call

### Trang PDF 2

1 ; m
yer) ○
L.TRẮC NGHIỆM x
` [ Tín hiệu. i) có dạng để tị nh Mình a), xác định @
: IS - nb nh 8
3) Hãy xác định công suất của tin hiệu: git) _ Ễ
chu) Ssin(2nft + z/4) x ip we 5
| hone? |i
1 3 Tả li =
gen. B=} att) với0<x<3 9 Rhoang ich Hamming sin 2 BS Trovor
bc gion laos với x <0,x >3 [papas ene —
B. Khong 9). Chim tin hiệu M = (6, 15152, 1EN)I.
D1 (011 (5200066aga4.xaleocasu | pp gin ebtn oi phn Cn x4 T-1 git chim tn fu
mì Chuyên đãi liệu từ dạng tương từ sang dang sé | tong dng voi boo niu Bi? ae
k6 Belen fra
in ○ Chuyên đối dữ liệu tương tự sang tin higu die | 10) Tan sé tây mẫu của một tin hiệu tương tự cân tôi.
— 1D, Không có đáp án đúng. hiểu là bao nhiêu để có thé khôi phục nguyên vẹn tin
4 eee Cả os —
liệm:
= A 0
hợp không tp ấm)
”.......à

### Trang PDF 3

Đài kiểm tra giữa kỳ số 2 r4493. hối nan: 45 phot
_— He thận Chư ng per ee
mẽ = ———— :
1%. HH
li trắc nghiệm: củø mat giấy ee
(a ee ee
ES a gw chuẩn Nyquist eng miễn (Tham thio ing t cu him ef)
ae Sai C-Bigad9 sing mang An 8170 PP TS
œ4 chế băng tin cơ Số? 17) Trong điều chế FSK thì các bit thông tin được liên hệ với đại lượng
M4 BPSK sơ
tin 56 nfo (với n € N, fo # 0) tướng là bao nhiề?
\ ce, Serene 1 19) Không gian tin hiệ #.PAM có tốc độ tuyền bí là8 hp. Hi at
D.Khing c ip 4n Ánh
7) Các bike rong không gian hậu 2-PAM là 20) Không gan in hiệu 256-PAM c6 iệu sutso với không gian in hiểu
{cle go ái cực _D. Chea kt ufo duge as
#) Cotati hc pin dn on pA (in Fea cn pan BỲ
xung vg |2, 72]? ing lượng đề uy n một sẽ tế no?
AI B2 Re B.Gim
sã D.Khôn xác nh được Fe . Cha kết hận đợc
9 Phuong phá đề dê 2-PAM ob th troy là 10 Kbps, BÀ 22). ml của hương pháp iu chí 2-.PAM so với ASK nh
eth thi ướng được ng, lì bảng hôn tổn ong tưng. 22) Thương pháp
sei hn Ti Lối aes
10) Cho mộ làn với bling hig 2 H và tí hận ay gunn y LDH K———
với sử dụng không gian 2-PAM và bộ lọc RRC có hệ số uốn 0.35. Tốc độ 23) Hiệu suất phổ của phương pháp điều chế 128-ASK là bao nhiêu?
truyen bi lớn nhát th đụ được là lao niu? VOB cs 3
Trả li: 24) Hiệu suất phd của phương pháp điều ché 4-ASK so với 4-PAM như
) Độ nó của biu đồ nút (ee agra) với hông gian 2-PAM cing th nia
oh hệo năng clahệ bồng A. Bằng nhau B.Gidm một nữa
Tag b.Gim C Ting một nửa D. Ting gắp đôi
Có bời đếm tg và hi đến gm sy omen dab ap gn etn
HỆ tông on ttn sổ ding không gian 2.PAM cô thé can cấp số 1 GHz. Neus đạn phương pip du hi 2-PSK wok bộ ee RRC với
bing one rhombi 10a Bir công tap mh s sắn 05h kênh apn Seen tê đa tao ble ox iy”
ing Gans 810° ant) de ub Bik acing be AA? TA i so saan Ó

### Trang PDF 4

36) Dat cia Bộ loc thing tap trong sơ đề thiết kế của bộ giải điều chổ  27)Trong điều chỉ +.PSK, giá sĩ pha ban đầu của tn hiệu song west
2-PSK dùng để làm gi? Ta WS thì pha của các tín hiệu còn lại là bao nhiêu:

PHAN II: TỰ LUẬN | : "

“Giải thích tại sao thành phan tn số lớn nhất /« của phổ tín hiệu .X/) cần

phải tối thiểu bằng 1/2T để có thé loại bỏ hiện tượng nhiễu ISI

Chả thich: X(p là biến đỗi Fourier của x/) = p()*4(), với p(y) là vector

trực chuẩn trong miền thời gian [0, T] và 4/) = p(7*/) là đáp ứng xung của

bộ lọc phối hợp.

Phan trả lời tự luận:


### Bổ sung đã kiểm tra bằng mắt — đề cuối kỳ 2023-2, trang 1–8

1. **Tự luận — câu hỏi #a165e3 (PDF trang 1).** Xét chòm sao điều chế `M = {s1(t) = A P_T(t), s2(t) = -A P_T(t)}`. Yêu cầu: (a) xây dựng cơ sở trực chuẩn cho chòm sao điều chế `M`; (b) vẽ dạng sóng truyền đi cho chuỗi dữ liệu đầu vào `u_T = (010101...)`; (c) xác định bộ lọc phối hợp (matched filter) cho các tín hiệu trong chòm sao; (d) chứng minh tại các thời điểm lấy mẫu `t = (n+1)T`, hệ thống có thể khôi phục chính xác tín hiệu đã truyền (phần cuối dòng ở ảnh bị cắt nhẹ).
2. **Câu hỏi #301123 (PDF trang 2).** “Đồ thị mắt cung cấp một ý tưởng về”: các lựa chọn đọc được gồm tỷ số tín hiệu trên nhiễu; sự thay đổi thời gian giữa các tín hiệu; phương thức điều chế; tất cả đáp án đều đúng.
3. **Câu hỏi #869693 (PDF trang 2).** “Tạp âm trong chương trình học có tính chất gì?” Các lựa chọn xoay quanh các thuộc tính trắng, cộng, Gaussian, ergodic/nhân tạo.
4. **Câu hỏi #3e7f3d (PDF trang 3).** “Phát biểu nào sau đây đúng với cơ sở trực chuẩn?” Các lựa chọn đề cập đến việc đổi thứ tự một tập độc lập tuyến tính, tính trực chuẩn và việc xác định inner product.
5. **Câu hỏi #42e9ea (PDF trang 3).** “Tín hiệu điều chế ASK có băng thông”: bằng băng tần cơ sở; gấp đôi băng tần cơ sở; một nửa băng tần cơ sở; không có đáp án đúng.
6. **Câu hỏi #58ac9e (PDF trang 4).** Với `s(t) = 1 + sin(3000πt) + cos(5000πt)`, hỏi chu kỳ lấy mẫu Nyquist. Các lựa chọn: `0.4 ms`, `0.2 ms`, `0.3 ms`, `0.1 ms`.
7. **Câu hỏi #315cfa (PDF trang 4).** Hỏi biểu thức liên hệ giữa tín hiệu năng lượng `x(t)` và phổ `X(f)`; các lựa chọn là các công thức liên hệ năng lượng theo miền thời gian và miền tần số (định lý Parseval).
8. **Câu hỏi #a0bf27 (PDF trang 5).** “Điều chế dùng để”: các lựa chọn gồm giảm băng thông; đảm bảo thông tin có thể truyền đi trên khoảng cách dài; truyền tải thông tin khác nhau riêng biệt; cho phép sử dụng anten khả thi.
9. **Câu hỏi #a4c2def (PDF trang 5).** “ASK hiếm khi được sử dụng trong modem vì…”; lựa chọn đầu đọc được là “nó rất nhạy cảm với nhiễu”, các lựa chọn còn lại liên quan đến biên độ và trạng thái ON/OFF.
10. **Câu hỏi về hệ thống 2-PAM/4-PSK (PDF trang 6–7).** Hỏi SNR hoặc tỷ số năng lượng tín hiệu trên nhiễu với dữ kiện hệ thống 2-PAM; tiếp theo hỏi biểu thức phù hợp nhất của xác suất lỗi với điều chế 4-PSK. Công thức trong ảnh có nét bút xanh che khuất một phần.
11. **Câu hỏi #a6a5bb (PDF trang 8).** Một hệ thống dùng chòm sao điều chế 512 tín hiệu, được xây dựng từ cơ sở trực chuẩn gồm 2 vector cơ sở. Hỏi nhận định đúng về số bộ lọc cần thiết ở bộ thu dùng matched filter/correlator.
12. **Câu hỏi #60f737 (PDF trang 8).** Với `s(t) = 1 + sin(3000πt) + cos(5000πt)`, hỏi tần số lấy mẫu Nyquist; lựa chọn đọc được gồm 1500 Hz, 3000 Hz, 2500 Hz và 5000 Hz.

**Ghi chú trùng lặp:** PDF này lặp lại bộ ảnh ở trang 9–16 (trùng nội dung trang 1–8); không chép lại lần thứ hai.

# Phần C — Các dạng câu hỏi lặp lại giữa nhiều nguồn

Bảng dưới đây là chỉ mục chủ đề để m ôn nhanh; đây không phải đáp án hay thống kê số lần xuất hiện tuyệt đối.

| Chủ đề | Nội dung thường được hỏi | Nguồn có thể đối chiếu |
|---|---|---|
| Cấu trúc hệ thống truyền thông | Các khối của hệ thống hoàn chỉnh; bộ phát, kênh truyền, bộ thu, chuyển đổi đầu vào/ra | Giữa kỳ 2022-1; Chữa đề các kỳ; Cuối kỳ 2021-1 |
| Biểu diễn thời gian/tần số | Ý nghĩa biểu diễn miền thời gian và miền tần số; phổ tín hiệu | Giữa kỳ 2022-1; Chữa đề các kỳ |
| Băng thông | Định nghĩa băng thông tín hiệu; băng thông ASK/PAM/PSK; roll-off RRC | Giữa kỳ 2022-1; Ôn tập; Cuối kỳ 2023-1; Quiz 4 |
| Lấy mẫu và aliasing | Nyquist-Shannon, tần số/chu kỳ lấy mẫu, điều kiện không chồng phổ | Quiz C2; Cuối kỳ 2023-1; Cuối kỳ 2023-2; Chữa đề các kỳ |
| AWGN, SNR, BER | Tính chất trắng/cộng/Gaussian; SNR; BER/SER | Cuối kỳ 2021-1; Giữa kỳ 2022-1; Cuối kỳ 2023-1; Quiz C7 |
| Bộ lọc và ISI | Matched filter; raised cosine/root-raised cosine; tiêu chí Nyquist; ISI | Giữa kỳ 2022-1; Chữa đề các kỳ; Ôn tập |
| Chòm sao và cơ sở trực chuẩn | Gram–Schmidt; vector tín hiệu; số chiều không gian; năng lượng | Quiz 4; Cuối kỳ 2023-2; Giữa kỳ 2023-1 |
| Điều chế | PAM, ASK, PSK, FSK; số bit/ký hiệu; hiệu suất phổ; xác suất lỗi | Quiz_w3; Ôn tập; Cuối kỳ 2023-1/2023-2; Giữa kỳ 2023-1 |
| Hamming và gán nhãn | Khoảng cách Hamming; số cặp cách nhau 1; Gray labeling | Quiz_w3; đề giữa kỳ 2023-1 |
| Tín hiệu năng lượng/công suất | Phân biệt năng lượng và công suất; tính chất tín hiệu tuần hoàn | Quiz C2; Ôn tập; Cuối kỳ 2023-2 |

---

**Lưu ý cuối:** Đây là bản tổng hợp để tra cứu nhanh từ các file đã gửi, không phải bản sao hoàn hảo của từng đề scan. Đặc biệt các PDF cuối kỳ 2021-1, 2022-1, 2023-1 và giữa kỳ 2023-1 có phần ảnh chụp bị mờ/cắt/chéo; khi gặp câu có công thức hoặc lựa chọn không rõ, đối chiếu đúng trang của PDF gốc.