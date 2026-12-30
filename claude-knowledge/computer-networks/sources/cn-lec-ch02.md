# asset-v1_SoICT+IT3080+TungBT+type@asset+block@IT3080_Chap02.pdf

- doc_id: `cn-lec-ch02`
- nguồn: `computer-networks/lectures/asset-v1_SoICT+IT3080+TungBT+type@asset+block@IT3080_Chap02.pdf`
- loại: slides
- số trang: 34
- origin: extracted (tự động, nguyên văn)


## Trang 1 — Chương 2.
<a id="p1"></a>

Chương 2.
Tầng vật lý
1


![cn-lec-ch02 trang 1](../assets/cn-lec-ch02/p0001.webp)


## Trang 2 — Nội dung
<a id="p2"></a>

Nội dung
- Các loại đường truyền vật lý
- Tiêu chuẩn ghép nối và truyền tín hiệu
- Mã đường truyền
2


![cn-lec-ch02 trang 2](../assets/cn-lec-ch02/p0002.webp)


## Trang 3 — Tổng quan • Điều khiển việc truyền dòng bit trên các đường truyền • Một số vấn đề
<a id="p3"></a>

Tổng quan
- Điều khiển việc truyền dòng bit trên các đường truyền
- Một số vấn đề
- Phương tiện truyền
- Tiêu chuẩn ghép nối và truyền tín hiệu
- Mã hóa - Điều chế
- Dồn kênh
3


![cn-lec-ch02 trang 3](../assets/cn-lec-ch02/p0003.webp)


## Trang 4 — Dữ liệu được truyền đi như thế nào?
<a id="p4"></a>

Dữ liệu được truyền đi như thế nào?
4
Packet
Transmission
Packets
Bit Stream
Digital Signal
Analog
Signal


![cn-lec-ch02 trang 4](../assets/cn-lec-ch02/p0004.webp)


## Trang 5
<a id="p5"></a>

1. Đường truyền vật lý
5


![cn-lec-ch02 trang 5](../assets/cn-lec-ch02/p0005.webp)


## Trang 6 — Đường truyền
<a id="p6"></a>

Đường truyền
- Hữu tuyến
- Twisted Pair
- Coaxial Cable
- Fiber Optics
- Vô tuyến, không dây
- Radio
- Hồng ngoại
- Ánh sáng
- …
6


![cn-lec-ch02 trang 6](../assets/cn-lec-ch02/p0006.webp)


## Trang 7 — Băng tần
<a id="p7"></a>

Băng tần
- Độ rộng tần số của tín hiệu được truyền đi
7


![cn-lec-ch02 trang 7](../assets/cn-lec-ch02/p0007.webp)


## Trang 8 — Cáp đồng trục
<a id="p8"></a>

Cáp đồng trục
- Cấu tạo
- Phân loại
- Cáp gầy : Φ 5mm
- Cáp béo : Φ 9.5mm
- Băng thông:
- Baseband : 10Mbps
- Broadband : 400Mbps
Cáp béo
Cáp gầy
Đặc điểm
N-series
BNC
Đầu nối
~500m
~185m
Độ dài đoạn
tối đa
100
30
Số đầu nối tối
đa trên 1 đoạn
Tốt
Tốt
Chống nhiễu
Cao
TB
Độ tin cậy
backbone
backbone
Ứng dụng
8


![cn-lec-ch02 trang 8](../assets/cn-lec-ch02/p0008.webp)


## Trang 9 — Cáp xoắn đôi
<a id="p9"></a>

Cáp xoắn đôi
- Cấu tạo
- Phân loại
- UTP : Unshielded Twisted Pair
- STP : Shielded Twisted Pair
- Categories
- Cat4 : 10Mbps
- Cat5, 5e : 100Mbps
- Cat6 : 1Gbps
- Kết nối :
- Đấu thẳng
- Đấu chéo
- Ứng dụng
RJ-45
Đầu nối
2
Số đầu nối tối đa
trên 1 đoạn
Tốt
Chống nhiễu
Cao
Độ tin cậy
9


![cn-lec-ch02 trang 9](../assets/cn-lec-ch02/p0009.webp)


## Trang 10 — Cáp quang
<a id="p10"></a>

Cáp quang
- Cấu tạo
- Băng thông : hàng chục
Gpbs
- Hạn chế : giá thành cao,
đấu nối phức tạp
- Phân loại :
- Single Mode & Multi Mode
- Indoor & Outdoor
- Ứng dụng
ST
Đầu nối
Km(s)
Độ dài đoạn
tối đa
2
Số đầu nối tối
đa trên 1 đoạn
Hoàn
toàn
Chống nhiễu
Rất cao
Độ tin cậy
10


![cn-lec-ch02 trang 10](../assets/cn-lec-ch02/p0010.webp)


## Trang 11 — Phương tiện truyền không dây
<a id="p11"></a>

Phương tiện truyền không dây
- Không sử dụng dây nối
- Truyền thông tin trên các dải tần khác nhau của sóng điện từ
- Tín hiệu truyền broadcast
- Có thể hoạt động ở chế độ bán song công hoặc song công
- Ảnh hưởng của môi trường gây ra các hiện tượng:
- Phản xạ, khúc xạ
- Nhiễu/giao thoa
- Tán xạ do vật cản
11


![cn-lec-ch02 trang 11](../assets/cn-lec-ch02/p0011.webp)


## Trang 12 — Phương tiện truyền không dây
<a id="p12"></a>

Phương tiện truyền không dây
- Truyền thông tin trên các dải tần khác nhau của sóng điện từ
- Không sử dụng dây nối
- Broadcast
- Có thể hoạt
- Ảnh hưởng của môi trường gây ra các hiện tượng:
- Phản xạ, khúc xạ
- Nhiễu/giao thoa
- Tán xạ do vật cản
12


![cn-lec-ch02 trang 12](../assets/cn-lec-ch02/p0012.webp)


## Trang 13 — 2. Tiêu chuẩn ghép nối và
<a id="p13"></a>

2. Tiêu chuẩn ghép nối và
truyền tín hiệu
13


![cn-lec-ch02 trang 13](../assets/cn-lec-ch02/p0013.webp)


## Trang 14 — Phương thức truyền
<a id="p14"></a>

Phương thức truyền
- Đơn công – Simplex: Dữ liệu chỉ được truyền theo 1 chiều
- Song công – Full Duplex: Dữ liệu có thể được truyền theo cả 2 chiều tại cùng 1 thời điểm
- Bán song công – Half duplex: Dữ liệu có thể truyền theo cả 2 chiều nhưng tại 1 thời điểm thì chỉ có thể truyền theo 1 chiều
14


![cn-lec-ch02 trang 14](../assets/cn-lec-ch02/p0014.webp)


## Trang 15 — Hình thức truyền
<a id="p15"></a>

Hình thức truyền
- Truyền nối tiếp: Truyền 1 bit tại 1 thời điểm (trên 1 dây dẫn)
- Truyền song song: Truyền đồng thời nhiều bit tại cùng 1 thời điểm (trên nhiều dây dẫn)
15
A B
1010
A B
1
0
1
0


![cn-lec-ch02 trang 15](../assets/cn-lec-ch02/p0015.webp)


## Trang 16 — Tiêu chuẩn ghép nối
<a id="p16"></a>

Tiêu chuẩn ghép nối
- Thiết bị đầu cuối dữ liệu (data terminal equipment,
DTE)
- Không có các tính năng truyền thông
- Cần có các thiết bị bổ sung để truy cập đường truyền
- Thiết bị cuối kênh dữ liệu (data circuit terminating equipment, DCE)
- Truyền các bít trên đường truyền
- Trao đổi dữ liệu và các thông tin điều khiển với DCE khác qua các dây nối
- Cần các tiêu chuẩn ghép nối giữa DTE, DCE
16


![cn-lec-ch02 trang 16](../assets/cn-lec-ch02/p0016.webp)


## Trang 17 — Tiêu chuẩn ghép nối
<a id="p17"></a>

Tiêu chuẩn ghép nối
- Cơ
- Hình dạng giắc cắm, số lượng chân, đảm bảo cắm được lẫn nhau
- Điện
- Mức điện áp sử dụng
- Chiều dài xung (tần số xung nhịp)
- Phương pháp mã hóa
- Chức năng
- Dây dẫn nào dùng làm gì
- Có 4 nhóm: dữ liệu, điều khiển, đồng bộ, nối đất
- Thủ tục
- Các thủ tục, chuỗi các sự kiện để thực hiện việc truyền tin
17


![cn-lec-ch02 trang 17](../assets/cn-lec-ch02/p0017.webp)


## Trang 18 — Ví dụ: EIA-232-E (RS-232)
<a id="p18"></a>

Ví dụ: EIA-232-E (RS-232)
- Chuẩn định nghĩa cho cổng nối tiếp
- Cơ: ISO 2110
- Điện: V. 28
- Chức năng: V. 24
- Thủ tục: V. 24
18


![cn-lec-ch02 trang 18](../assets/cn-lec-ch02/p0018.webp)


## Trang 19 — Ví dụ: V.24 /EIA-232-E
<a id="p19"></a>

Ví dụ: V.24 /EIA-232-E
- Cơ:
- 25 chân hoặc 15 chân
- Khoảng cách 15m
- Điện
- Tín hiệu số
- 1=-3v, 0=+3v (NRZ-L)
- Tốc độ truyền tin 20kbps
- Khoảng cách < 15m
19


![cn-lec-ch02 trang 19](../assets/cn-lec-ch02/p0019.webp)


## Trang 20
<a id="p20"></a>

3. Mã đường truyền
20


![cn-lec-ch02 trang 20](../assets/cn-lec-ch02/p0020.webp)


## Trang 21 — Mã đường truyền (Line Coding)
<a id="p21"></a>

Mã đường truyền (Line Coding)
- Biến đổi bit nhị phân thành dạng tín hiệu vật lý thích hợp để truyền trên đường truyền vật lý.
- Nguyên tắc chung: Sử dụng các tín hiệu rời rạc, điện áp khác nhau để biểu diễn các bit 0 và 1.
- Yêu cầu
- Giúp giảm thành phần một chiều trên đường dây
- Tránh truyền các thành phần tần số thấp, vì các thành phần này rất nhạy cảm với méo khi truyền qua kênh truyền.
- Tránh truyền các thành phần có tần số cao, do các thành phần tần số cao bị suy giảm nhiều hơn trên kênh truyền, mặt khác nhiễu xuyên âm tại tần số cao cũng lớn hơn.
- Phải có phương pháp đồng bộ giữa đầu thu và đầu phát (quan trọng trong quá trình khôi phục tín hiệu) bằng cách truyền theo cả tín hiệu đồng bộ trong dòng thông tin.
21


![cn-lec-ch02 trang 21](../assets/cn-lec-ch02/p0021.webp)


## Trang 22 — Mã Polar
<a id="p22"></a>

Mã Polar
- Chu kỳ mã: 1 bit
- Sử dụng mức điện áp −V và +V (hoặc −V)
- Mã NRZ(Non-return to zero): Trong thời gian của một bit, tín hiệu không chuyển về mức điện áp 0
- Polar NRZ-L (NRZ Level)
- Bit 1: Biểu diễn bằng mức +V
- Bit 0: Biểu diễn bằng mức −V
- Polar NRZ-I (NRZ Invert)
- Bit 1: Biểu diễn bằng đổi mức điện áp ở đầu bit
- Bit 0: Biểu diễn bằng mức giữ nguyên mức điện áp ở đầu bit
- Tin cậy hơn do không phụ thuộc mức điện áp
- Mã RZ (Return to zero): ở giữa thời gian của một bit, tín hiệu chuyển về mức điện áp 0.
- Không được sử dụng rộng rãi
22


![cn-lec-ch02 trang 22](../assets/cn-lec-ch02/p0022.webp)


## Trang 23 — Mã Polar (Ví dụ)
<a id="p23"></a>

Mã Polar (Ví dụ)
23


![cn-lec-ch02 trang 23](../assets/cn-lec-ch02/p0023.webp)


## Trang 24 — Đánh giá mã Polar
<a id="p24"></a>

Đánh giá mã Polar
- Ưu điểm: Đơn giản, hiệu quả sử dụng băng thông tốt.
- Nhược điểm
- Khó đồng bộ bằng tín hiệu
- Ví dụ: với NRZ-L khi có nhiều 0 hoặc 1 liên tiếp, tín hiệu giữ một mức trong khoảng thời gian dài, dễ mất đồng bộ.
- Tồn tại thành phần một chiều.
- Khó phát hiện lỗi.
- Ứng dụng
- NRZ-L không còn được sử dụng
- NRZ-I được kết hợp với các phương pháp mã khác trong các đường truyền tốc độ cao
24


![cn-lec-ch02 trang 24](../assets/cn-lec-ch02/p0024.webp)


## Trang 25 — Mã Polar hai pha
<a id="p25"></a>

Mã Polar hai pha
- Một chu kỳ mã(biểu diễn 1 bit) được chia làm hai phần.
- Luôn chuyển mức giữa chu kỳ → mỗi nửa chu kỳ mã được chiếm bởi một xung dương và một xung âm.
- Do đó trong toàn bộ chu kỳ mã, thành phần một chiều bằng 0.
- Ví dụ: mã Manchester và Manchester vi sai
- Mã Manchester:
- Bit 0: Chuyển mức điện áp cao xuống thấp
- Bit 1: Chuyển mức điện áp thấp lên cao
- Mã Manchester vi sai:
- Bit 0: Chuyển mức điện áp ở đầu chu kỳ mã
- Bit 1: Không chuyển mức điện áp ở đầu kỳ mã
- Lưu ý: Giữa chu kỳ vẫn luôn chuyển mức điện áp
25


![cn-lec-ch02 trang 25](../assets/cn-lec-ch02/p0025.webp)


## Trang 26 — Mã Manchester – Ví dụ
<a id="p26"></a>

Mã Manchester – Ví dụ
26


![cn-lec-ch02 trang 26](../assets/cn-lec-ch02/p0026.webp)


## Trang 27 — Đánh giá mã Manchester
<a id="p27"></a>

Đánh giá mã Manchester
- Ưu điểm:
- Đồng bộ tốt
- Không có thành phần một chiều
- Độ tin cậy cao
- Nhược điểm:
- Yêu cầu băng thông cao
- Hiệu quả sử dụng bằng thông thấp
- Ứng dụng: Sử dụng trong các chuẩn Ethernet
10Mbps
27


![cn-lec-ch02 trang 27](../assets/cn-lec-ch02/p0027.webp)


## Trang 28 — Mã lưỡng cực (Bipolar)
<a id="p28"></a>

Mã lưỡng cực (Bipolar)
- Chu kỳ mã: 1 bit
- Sử dụng 3 mức điện áp (+V, 0, -V) để mã hoá các bit nhị phân “0” và ”1”.
- Bipolar AMI
- Bit 0: Biểu diễn bằng mức 0
- Bit 1: Biểu diễn luân phiên bằng hai mức +V và -V
- Giả tam phân (pseudoternary)
- Bit 1: Biểu diễn bằng mức 0
- Bit 0: Biểu diễn luân phiên bằng hai mức +V và -V
28


![cn-lec-ch02 trang 28](../assets/cn-lec-ch02/p0028.webp)


## Trang 29 — Mã lưỡng cực (Bipolar) – Ví dụ
<a id="p29"></a>

Mã lưỡng cực (Bipolar) – Ví dụ
29


![cn-lec-ch02 trang 29](../assets/cn-lec-ch02/p0029.webp)


## Trang 30 — Đánh giá mã Bipolar
<a id="p30"></a>

Đánh giá mã Bipolar
- Ưu điểm:
- Thành phần một chiều xấp xỉ 0
- Đồng bộ và phát hiện lỗi tốt hơn Polar NRZ khi truyền bit 1
- Hiệu quả sử dụng băng thông tốt
- Nhược điểm
- Có khả năng mất đồng bộ khi truyền chuỗi bit 0
- Ứng dụng:
- Sử dụng trong các đường truyền thế hệ cũ như T1(Bắc
Mỹ) hoặc E1 (Châu Âu)
- Hiện tại ít được sử dụng
30


![cn-lec-ch02 trang 30](../assets/cn-lec-ch02/p0030.webp)


## Trang 31 — Mã MLT-3
<a id="p31"></a>

Mã MLT-3
- Chu kỳ mã: 1 bit
- Sử dụng 3 mức điện áp tuần hoàn với chu kỳ chuyển mức (0, +V, 0, −V)
- Quy tắc biểu diễn:
- Bit 0: giữ nguyên mức điện áp ở đầu bit
- Bit 1: Chuyển sang mức điện áp tiếp theo trong chuỗi tuần hoàn
- Ví dụ:
31
+V
0
−V


![cn-lec-ch02 trang 31](../assets/cn-lec-ch02/p0031.webp)


## Trang 32 — Đánh giá mã MLT-3
<a id="p32"></a>

Đánh giá mã MLT-3
- Ưu điểm:
- Hiệu quả sử dụng băng thông tốt
- Nhiễu điện từ thấp do không chuyển trực tiếp giữa hai mức +V và –V
- Nhược điểm:
- Khả năng xuất hiện thành phần 1 chiều cao hơn
Bipolar-AMI
- Có khả năng mất đồng bộ khi truyền chuỗi bit 0 ở mức điện áp 0
- Ứng dụng:
- Kết hợp với các phương pháp mã hóa khác trên đường truyền Ethernet tốc độ cao (từ 100Mbps)
32


![cn-lec-ch02 trang 32](../assets/cn-lec-ch02/p0032.webp)


## Trang 33 — Mã nB/mB
<a id="p33"></a>

Mã nB/mB
- Mã hóa theo khối n bit
- Nguyên tắc:
- Biễn diễn khối n bits dữ liệu thành m bits mã (m > n)
- Ví dụ: 4B/5B, 8B/10B, 64B/66B
- Kết hợp với các phương pháp mã đường truyền như NRZ-I và MLT-3:
- Vai trò: Tạo các bộ mã để khắc phục hạn chế của NRZ-I và MLT-3
- Ứng dụng:
- Ethernet sử dụng cáp xoắn đôi: nB/mB → NRZ-I → MLT-3
- Ethernet sử dụng cáp quang: nB/mB → NRZ-I hoặc Khác
33


![cn-lec-ch02 trang 33](../assets/cn-lec-ch02/p0033.webp)


## Trang 34 — Tốc độ tín hiệu/Tốc độ điều chế
<a id="p34"></a>

Tốc độ tín hiệu/Tốc độ điều chế
- Có bao nhiêu tín hiệu dùng cho 1 bít trong mã hóa NRZ,
Manchester?
34
Định nghĩa
Đơn vị
Thuật ngữ
Một bít đơn, giá trị 0 hoặc 1
bit
Đơn vị dữ liệu
Tốc độ truyền các đơn vị dữ
liệu
bit/s
Tốc độ dữ liệu
Phần tín hiệu tương ứng với
thời gian nhỏ nhất của 1 ký
hiệu
xung chữ nhật
xung hình sin
Đơn vị tín hiệu
Tốc độ truyền các đơn vị tín
hiệu
Đơn vị tín
hiệu/s (baud)
Tốc độ tín hiệu
Tốc độ điều chế


![cn-lec-ch02 trang 34](../assets/cn-lec-ch02/p0034.webp)
