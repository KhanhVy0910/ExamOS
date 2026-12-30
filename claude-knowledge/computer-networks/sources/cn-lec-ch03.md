# asset-v1_SoICT+IT3080+TungBT+type@asset+block@IT3080_Chap03.pdf

- doc_id: `cn-lec-ch03`
- nguồn: `computer-networks/lectures/asset-v1_SoICT+IT3080+TungBT+type@asset+block@IT3080_Chap03.pdf`
- loại: slides
- số trang: 76
- origin: extracted (tự động, nguyên văn)


## Trang 1 — Chương 3.
<a id="p1"></a>

Chương 3.
Tầng liên kết dữ liệu
1


![cn-lec-ch03 trang 1](../assets/cn-lec-ch03/p0001.webp)


## Trang 2 — Nội dung 1. Tổng quát về tầng liên kết dữ liệu 2. Kiểm soát lỗi 3. Điều khiển truy nhập đường truyền
<a id="p2"></a>

Nội dung
1. Tổng quát về tầng liên kết dữ liệu
2. Kiểm soát lỗi
3. Điều khiển truy nhập đường truyền
4. Chuyển tiếp dữ liệu
5. Mạng cục bộ (LAN)
6. Mạng diện rộng (WAN)
2


![cn-lec-ch03 trang 2](../assets/cn-lec-ch03/p0002.webp)


## Trang 3
<a id="p3"></a>

1. Tổng quan
3


![cn-lec-ch03 trang 3](../assets/cn-lec-ch03/p0003.webp)


## Trang 4 — Tầng liên kết dữ liệu trên mô hình TCP/IP
<a id="p4"></a>

Tầng liên kết dữ liệu trên mô hình TCP/IP
4
Application
Transport
Network
Data-link
Physical
Tầng con Logic Link Control
- Kiểm soát luồng
- Dồn kênh, phân kênh các giao thức
Tầng con Media Access Control
- Đóng gói dữ liệu
- Định địa chỉ vật lý
- Phát hiện lỗi
- Điều khiển truy nhập đường truyền
802.16
WiMax
…
802.11
WiFi
802.5
Token Ring
802.4
Token Bus
802.3
Ethernet


![cn-lec-ch03 trang 4](../assets/cn-lec-ch03/p0004.webp)


## Trang 5 — Triển khai trên hệ thống mạng
<a id="p5"></a>

Triển khai trên hệ thống mạng
- Điều khiển truyền dữ liệu trên
liên kết vật lý giữa 2 nút mạng
kế tiếp
- Triển khai trên mọi nút mạng
- Các thức triển khai và cung
cấp dịch vụ phụ thuộc vào
đường truyền(WiFi, Wimax,
3G, cáp quang, cáp đồng...)
- Có thể thực hiện truyền thông
tin cậy
- Đơn vị truyền: frame (khung
tin)
5
application
transport
network
data link
physical
application
transport
network
data link
physical
network
data link
physical
network
data link
physical
network
data link
physical
network
data link
physical
network
data link
physical
network
data link
physical
network
data link
physical
network
data link
physical
network
data link
physical
network
data link
physical
network
data link
physical


![cn-lec-ch03 trang 5](../assets/cn-lec-ch03/p0005.webp)


## Trang 6 — Triển khai trên các nút mạng
<a id="p6"></a>

Triển khai trên các nút mạng
- Tầng liên kết dữ liệu được
triển khai kết hợp giữa
Phần cứng (NIC/Chipset)
và Phần mềm (Network
Driver trong OS Kernel).
- Phần cứng
- Triển khai các chức năng
tầng con MAC
- Cùng với tầng vật lý
- Phần mềm: triển khai tầng
con LLC
- NIC được kết nối với hệ
thống bus
6
control
ler
physical
transmission
cpu
memor
y
host
bus
(e.g., PCI)
network adapter
card
application
transport
network
link
link
physical


![cn-lec-ch03 trang 6](../assets/cn-lec-ch03/p0006.webp)


## Trang 7 — Các chức năng chính
<a id="p7"></a>

Các chức năng chính
- Đóng gói:
- Đơn vị dữ liệu: khung tin (frame)
- Bên gửi: thêm phần đầu cho gói tin nhận được từ tầng mạng
- Bên nhận: bỏ phần đầu, chuyển lên tầng mạng
- Địa chỉ hóa: sử dụng địa chỉ MAC
- Điều khiển truy nhập đường truyền: nếu mạng đa truy nhập, cần có giao thức điều khiển đa truy nhập
- Kiểm soát luồng: đảm bảo bên nhận không bị quá tải
- Kiểm soát lỗi: phát hiện và sửa lỗi bit trong các khung tin
- Chế độ truyền: simplex, half-duplex, full-duplex
7


![cn-lec-ch03 trang 7](../assets/cn-lec-ch03/p0007.webp)


## Trang 8 — Định danh: địa chỉ MAC
<a id="p8"></a>

Định danh: địa chỉ MAC
- Địa chỉ MAC: 48 bit, được quản lý bởi IEEE
- Mỗi cổng mạng được gán một MAC
- Không thể thay đổi → địa chỉ vật lý
- Không phân cấp, có tính di động
- Không cần thay đổi địa chỉ MAC khi host chuyển sang mạng khác
- Địa chỉ quảng bá trong mạng LAN:
FF-FF-FF-FF-FF-FF
8


![cn-lec-ch03 trang 8](../assets/cn-lec-ch03/p0008.webp)


## Trang 9
<a id="p9"></a>

2. Kiểm soát lỗi
9


![cn-lec-ch03 trang 9](../assets/cn-lec-ch03/p0009.webp)


## Trang 10 — Nguyên lý phát hiện lỗi
<a id="p10"></a>

Nguyên lý phát hiện lỗi
10
Data
Data
H EDC Data’
H EDC’
Tính EDC
Phát
hiện lỗi bit
Kênh truyền có lỗi bit
N
Y
Báo lỗi
EDC: Error Detection Code
- Mã parity
- Mã checksum
- Mã vòng CRC (được sử dụng chủ yếu trong các giao thức trên tầng liên kết dữ liệu)
Data’


![cn-lec-ch03 trang 10](../assets/cn-lec-ch03/p0010.webp)


## Trang 11 — Mã Checksum
<a id="p11"></a>

Mã Checksum
- Gửi:
- Chia dữ liệu thành các phần có kích thước n bit
- Tính tổng các phần. Nếu kết quả tràn quá n bit, cộng các bit tràn vào phần kết quả
- Đảo bit kết quả cuối cùng được checksum
- Truyền checksum kèm theo dữ liệu
- Nhận:
- Tách dữ liệu và checksum
- Chia dữ liệu thành các phần có kích thước n bit
- Tính tổng các phần và checksum. Nếu kết quả tràn quá n bit, cộng các bit tràn vào phần kết quả
- Nếu kết quả cuối xuất hiện bit 0→ dữ liệu bị lỗi
11


![cn-lec-ch03 trang 11](../assets/cn-lec-ch03/p0011.webp)


## Trang 12 — Mã checksum: Ví dụ
<a id="p12"></a>

Mã checksum: Ví dụ
Dữ liệu: 0011 0110 1000
Tính checksum 4 bit:
0011
0110
1000
10001
1
0010
Đảo bit → mã checksum: 1101
Chuỗi bit truyền: 0011 0110 1000 1101
12
+
Bít
tràn+


![cn-lec-ch03 trang 12](../assets/cn-lec-ch03/p0012.webp)


## Trang 13 — Mã checksum: Xử lý nhận
<a id="p13"></a>

Mã checksum: Xử lý nhận
Nhận chuỗi bit: 0011 0110 1000 1101
Kiểm tra:
0011
0110
1000
1101
11110
1
1111 → Không có lỗi bit
13
+
Bít
tràn


![cn-lec-ch03 trang 13](../assets/cn-lec-ch03/p0013.webp)


## Trang 14 — Bài tập
<a id="p14"></a>

Bài tập
- Tính checksum 4 bit cho chuỗi 1011 0101 1000
0000
- Một nút mạng nhận được chuỗi bit 0110 1000
1011 0101 0001, trong đó 4 bit cuối là checksum.
Chuỗi bit này có lỗi không?
14


![cn-lec-ch03 trang 14](../assets/cn-lec-ch03/p0014.webp)


## Trang 15 — Mã vòng CRC (Cyclic Redundancy Check)
<a id="p15"></a>

Mã vòng CRC (Cyclic Redundancy Check)
- Phía gửi
- Chọn 1 đa thức sinh bậc k (k là số bit của mã CRC)
G(x) = bk
x^k + bk-1
x^(k-1)+ .. +1
- Biểu diễn đa thức dưới dạng chuỗi bit P
P=bk
bk-1
..1
- Thêm k bit 0 vào frame dữ liệu F được Fk
- Chia Fk cho P, lấy phần dư R (có kích thước k bit)
- Ghép phần dư vào chuỗi dữ liệu được FR
- Phía nhận : lấy FR chia cho P
- Nếu chia hết → truyền đúng
- Nếu chia có dư, căn cứ vào số dư để phát hiện và sửa lỗi (nếu được)
15


![cn-lec-ch03 trang 15](../assets/cn-lec-ch03/p0015.webp)


## Trang 16 — Mã CRC – Ví dụ Frame : 1101011011 Generator : G(x) = x^4 + x + 1 →P = 10011 Dividend : Fk = 11010110110000
<a id="p16"></a>

Mã CRC – Ví dụ
Frame : 1101011011
Generator : G(x) = x4 + x + 1 → P = 10011
Dividend : Fk = 11010110110000
R = Fk mod P = 1110
Send : 11010110111110
16


![cn-lec-ch03 trang 16](../assets/cn-lec-ch03/p0016.webp)


## Trang 17 — Mã CRC – Ví dụ 11010110110000 10011 10011 010011
<a id="p17"></a>

Mã CRC – Ví dụ
11010110110000 10011
10011
010011
10011
0000010110
10011
0010100
10011
001110 → số dư: mã CRC
17


![cn-lec-ch03 trang 17](../assets/cn-lec-ch03/p0017.webp)


## Trang 18 — Mã CRC - Kiểm tra 11010110111110
<a id="p18"></a>

Mã CRC - Kiểm tra 11010110111110
11010110111110 10011
10011
010011
10011
0000010111
10011
0010011
10011
000000 → Không có lỗi
18


![cn-lec-ch03 trang 18](../assets/cn-lec-ch03/p0018.webp)


## Trang 19 — Mã CRC - Kiểm tra 11010010111110
<a id="p19"></a>

Mã CRC - Kiểm tra 11010010111110
19
11010010111110 10011
10011
010010
10011
000011011
10011
010001
10011
00010110
10011
00101 → có dư → có lỗi


![cn-lec-ch03 trang 19](../assets/cn-lec-ch03/p0019.webp)


## Trang 20 — Bài tập
<a id="p20"></a>

Bài tập
- Tính mã CRC cho chuỗi bit 1010010001 với đa thức sinh là x^4 + x + 1
- Đáp án: 0101
20


![cn-lec-ch03 trang 20](../assets/cn-lec-ch03/p0020.webp)


## Trang 21 — 3. Điều khiển truy cập đường
<a id="p21"></a>

3. Điều khiển truy cập đường
truyền
21


![cn-lec-ch03 trang 21](../assets/cn-lec-ch03/p0021.webp)


## Trang 22 — Các dạng liên kết
<a id="p22"></a>

Các dạng liên kết
- Điểm-điểm (point-to-point): ADSL, Telephone modem,
Leased line…
- Điểm-đa điểm (point-to-multipoint):
- Mạng LAN có dạng bus, mạng LAN hình sao dùng hub
- Mạng không dây
- Cần giao thức điều khiển truy cập để tránh xung đột
22
shared wire (e.g.,
cabled Ethernet)
shared RF
(e.g., 802.11 WiFi)
shared RF
(satellite)
humans at a
cocktail party
(shared air, acoustical)


![cn-lec-ch03 trang 22](../assets/cn-lec-ch03/p0022.webp)


## Trang 23 — Phân loại các giao thức đa truy cập
<a id="p23"></a>

Phân loại các giao thức đa truy cập
- Phân hoạch tài nguyên sử dụng kỹ thuật chia kênh:
- Chia tài nguyên của đường truyền thành nhiều phần nhỏ (Thời gian - TDMA, Tần số - FDMA, Mã - CDMA)
- Chia từng phần nhỏ đó cho các nút mạng
- Điều khiển truy cập ngẫu nhiên:
- Kênh không được chia, cho phép đồng thời truy cập, chấp nhận là có xung đột
- Cần có cơ chế để phát hiện và tránh xung đột
- e.g. Pure Aloha, Slotted Aloha, CSMA/CD, CSMA/CA…
- Điều khiên truy cập theo lượt:
- Theo hình thức quay vòng
- Token Ring, Token Bus….
23


![cn-lec-ch03 trang 23](../assets/cn-lec-ch03/p0023.webp)


## Trang 24 — 3.1. Các phương pháp sử dụng
<a id="p24"></a>

3.1. Các phương pháp sử dụng
chia kênh
24


![cn-lec-ch03 trang 24](../assets/cn-lec-ch03/p0024.webp)


## Trang 25 — Các phương pháp sử dụng chia kênh
<a id="p25"></a>

Các phương pháp sử dụng chia kênh
- FDMA: frequency division multiple access
- TDMA: time division multiple access
- CDMA: code division multiple access
25


![cn-lec-ch03 trang 25](../assets/cn-lec-ch03/p0025.webp)


## Trang 26 — TDMA và FDMA
<a id="p26"></a>

TDMA và FDMA
26
FDMA
frequency
time
TDMA:
frequency
time
4 máy
Ví dụ:


![cn-lec-ch03 trang 26](../assets/cn-lec-ch03/p0026.webp)


## Trang 27 — CDMA
<a id="p27"></a>

CDMA
27


![cn-lec-ch03 trang 27](../assets/cn-lec-ch03/p0027.webp)


## Trang 28 — 3.2. Các phương pháp điều khiển
<a id="p28"></a>

3.2. Các phương pháp điều khiển
truy cập ngẫu nhiên
28


![cn-lec-ch03 trang 28](../assets/cn-lec-ch03/p0028.webp)


## Trang 29 — Điều khiển truy cập ngẫu nhiên
<a id="p29"></a>

Điều khiển truy cập ngẫu nhiên
- Aloha (Pure Aloha)
- Truyền frame ngay khi cần
- Nếu có lỗi: đợi một khoảng thời gian ngẫu nhiên trước khi truyền lại
- Xác suất truyền
thành công là ~18.4%
29


![cn-lec-ch03 trang 29](../assets/cn-lec-ch03/p0029.webp)


## Trang 30 — Slotted Aloha
<a id="p30"></a>

Slotted Aloha
- Tất cả các nút phải đồng bộ về thời gian
- Frame phải có kích thước như nhau:
- Thêm phần đệm cho các frame có kích thước nhỏ hơn
- Chia khe thời gian bằng đúng thời gian truyền frame
- Chỉ truyền vào đầu khe thời gian
- Nếu có lỗi thì đợi một khe thời gian ngẫu nhiên để truyền lại
- Xác suất truyền
thành công: 36.8%
30


![cn-lec-ch03 trang 30](../assets/cn-lec-ch03/p0030.webp)


## Trang 31 — CSMA
<a id="p31"></a>

CSMA
- Điều khiển đa truy cập dựa trên cảm nhận sóng mang
- CSMA:
- Carrier Sense Multiple Access
- Cảm nhận sóng mang để quyết định
đường truyền có bận hay không?
- Nghe trước khi nói
- Đụng độ xảy ra do trễ trên đường truyền
- CSMA/CA: CSMA with Collision Avoidance
- CSMA/CD: CSMA with Collision Detection
- Phát hiện đụng độ : nghe trong khi nói
- Giải quyết đụng độ với backoff (thuật toán quay lui)
31


![cn-lec-ch03 trang 31](../assets/cn-lec-ch03/p0031.webp)


## Trang 32 — Đụng độ trong CSMA
<a id="p32"></a>

Đụng độ trong CSMA
- Giả sử kênh truyền có
4 nút
- Tín hiệu điện từ lan
truyền từ nút này đến
nút kia mất một thời
gian nhất định (trễ lan
truyền)
- Ví dụ:
32
spatial layout of nodes
A B C D


![cn-lec-ch03 trang 32](../assets/cn-lec-ch03/p0032.webp)


## Trang 33 — Thuật toán CSMA/CD
<a id="p33"></a>

Thuật toán CSMA/CD
1: Yêu cầu truyền dữ liệu
2: Đường truyền bận ?
3: Tổ chức data thành Frame
4: Truyền Frame
5: Có đụng độ ?
6: Tiếp tục truyền
7: Hết dữ liệu cần truyền ?
8: Kết thúc
9: Truyền tín hiệu JAM
10: Inc(attemps)
11: attemps > Max Attemps
12: Error !!!
13: Tính toán khoảng thời gian backoff = t
14: Delay(t)
33
8


![cn-lec-ch03 trang 33](../assets/cn-lec-ch03/p0033.webp)


## Trang 34 — CSMA/CA (Collision Avoidance)
<a id="p34"></a>

CSMA/CA (Collision Avoidance)
- Tại sao cần CSMA/CA:
- Các trạm cùng cảm nhận đường truyền rỗi và cùng truyền tín hiệu → gây ra đụng độ
- Tồn tại các trạm ẩn cùng truyền → gây ra đụng độ
- Trong mạng không dây, các nút không thể vừa nghe vừa truyền
→ không cảm nhận được đụng độ
- Giải pháp CSMA/CA.
- Mỗi trạm chờ một khoảng thời gian được tính ngẫu nhiên→ giảm xác xuất đụng độ.
- Cơ chế bắt tay (RTS/CTS): sử dụng thêm các gói tin Request to
Send (RTS) và Clear to Send (CTS) để "đặt chỗ" đường truyền
- Ứng dụng: WIFI 802.11
34


![cn-lec-ch03 trang 34](../assets/cn-lec-ch03/p0034.webp)


## Trang 35 — Cài đặt CSMA/CA trên 802.11
<a id="p35"></a>

Cài đặt CSMA/CA trên 802.11
- Máy trạm (STA) muốn truyền dữ liệu, nghe đường truyền xem có bận không?
- Nếu đường truyền trống với một khoảng thời gian lớn hơn hoặc bằng
Distributed Inter-Frame Space (DIFS), STA bắt đầu truyền
- Nếu đường truyền bận, STA phải đợi để tìm được một DIFS trống, sau đó đợi thêm một số ngẫu nhiên time slot (gọi là khoảng back-off time) để chống đụng độ nếu có STA khác cũng đang muốn truyền (collision avoidance)
- Nếu có STA khác chiếm dụng đường truyền trong khoảng back-off time, trạm STA hiện tại tạm dừng cơ chế back-off timer và đợi DIFS trống khác để truyền
35
t
Kênh truyền bận
DIFS
DIFS
Frame tiếp theo
Cửa sổ tranh chấp (contention
window): đợi ngẫu nhiên một
số slot (CA!!!)
slot time
Truy nhập kênh truyền nếu
kênh trống ≥ DIFS


![cn-lec-ch03 trang 35](../assets/cn-lec-ch03/p0035.webp)


## Trang 36 — Ví dụ CSMA/CA trên 802.11
<a id="p36"></a>

Ví dụ CSMA/CA trên 802.11
36
t
busy
boe
station1
station2
station3
station4
station5
Có yêu cầu truyền gói tin
DIFS
boe
boe
boe
busy
backoff time hợp lý (elapsed)
bor
backoff time còn dư (residual)
busy Chiếm dụng đường truyền
bor
bor
DIFS
boe
boe
boe
bor
DIFS
busy
busy
DIFS
boe
busy
boe
boe
bor
bor


![cn-lec-ch03 trang 36](../assets/cn-lec-ch03/p0036.webp)


## Trang 37 — So sánh chia kênh và truy cập ngẫu nhiên
<a id="p37"></a>

So sánh chia kênh và truy cập ngẫu nhiên
- Chia kênh
- Hiệu quả, công bằng cho đường truyền với lưu lượng lớn
- Lãng phí nếu chúng ta cấp kênh con cho một nút chỉ cần lưu lượng nhỏ
- Truy cập ngẫu nhiên
- Khi tải nhỏ: Hiệu quả vì mỗi nút có thể sử dụng toàn bộ kênh truyền
- Tải lớn: Xung đột tăng lên
- Phương pháp quay vòng: Có thể dung hòa ưu điểm của hai phương pháp trên
37


![cn-lec-ch03 trang 37](../assets/cn-lec-ch03/p0037.webp)


## Trang 38 — 3.3. Phương pháp điều khiển
<a id="p38"></a>

3.3. Phương pháp điều khiển
truy cập theo lượt
38


![cn-lec-ch03 trang 38](../assets/cn-lec-ch03/p0038.webp)


## Trang 39 — Token passing
<a id="p39"></a>

Token passing
39
- Bit trạng thái: rỗi hay bận
- Nút mạng nhận được thẻ bài rỗi, không mang dữ liệu thì được phép truyền dữ liệu
- Thiết lập trạng thái thẻ bài về trạng thái bận
- Tổ chức dữ liệu để truyền, thẻ bài trở thành tiêu đề của frame
- Sau khi truyền xong dữ liệu: thiết lập trạng thái thẻ bài là rỗi
- Nút đích: sao chép dữ liệu trên frame và trả lại frame cho nút nguồn
- Token Ring: vòng luân chuyển thẻ bài là vòng vật lý
- Token Bus: vòng luân chuyển thẻ bài là vòng logic
- Hạn chế


![cn-lec-ch03 trang 39](../assets/cn-lec-ch03/p0039.webp)


## Trang 40 — Khuôn dạng thẻ bài và gói tin
<a id="p40"></a>

Khuôn dạng thẻ bài và gói tin
- Thẻ bài trống
- Starting Delimiter (8bit): bắt đầu frame
- Access Control (8bit): điều khiển
- Mức ưu tiên (3 bit): xác lập quyền ưu tiên sử dụng thẻ bài
- Trạng thái thẻ bài (1 bit)
- Giám sát (1bit)
- Ending Delimiter(8 bit): kết thúc frame
- Frame dữ liệu:
- FC(8 bit): kiểu frame dữ liệu mang theo trong thẻ bài
- FS (8bit): báo nhận
40
SD AC ED
SD AC Địa chỉ đích
Địa chỉ
nguồn
FC Dữ liệu CRC ED FS


![cn-lec-ch03 trang 40](../assets/cn-lec-ch03/p0040.webp)


## Trang 41
<a id="p41"></a>

4. Chuyển tiếp dữ liệu
41


![cn-lec-ch03 trang 41](../assets/cn-lec-ch03/p0041.webp)


## Trang 42 — Chuyển tiếp dữ liệu tầng 2
<a id="p42"></a>

Chuyển tiếp dữ liệu tầng 2
- Bảng địa chỉ MAC
- Địa chỉ MAC của host
- Cổng kết nối với host
- TTL: thời gian giữ lại thông
tin trong bảng
- Cơ chế tự học
- Chuyển mạch
- Quảng bá: địa chỉ MAC là
FF:FF:FF:FF:FF:FF
42
TTL
Interface
MAC Addr.
S1
A
S1
B
S2
C


![cn-lec-ch03 trang 42](../assets/cn-lec-ch03/p0042.webp)


## Trang 43 — Switch: Cơ chế tự học
<a id="p43"></a>

Switch: Cơ chế tự học
43
- Cập nhật địa chỉ MAC
nguồn và cổng nhận gói tin
nếuvào bảng MAC Table:
- Địa chỉ nguồn chưa có
trong bảng MAC Table,
hoặc
- Địa chỉ nguồn đã có nhưng
nhận được gói tin trên cổng
khác
A
A’
B
B’ C
C’
1 2
3
4
5
6
A A’
Source: A
Dest: A’
MAC addr interface TTL
A 1 60 MAC Table
(ban đầu rỗng)


![cn-lec-ch03 trang 43](../assets/cn-lec-ch03/p0043.webp)


## Trang 44 — Switch: Cơ chế chuyển tiếp
<a id="p44"></a>

Switch: Cơ chế chuyển tiếp
Khi nhận được 1 frame
1. Tìm đ/c cổng vào (tự học)
2. Tìm địa chỉ cổng ra dùng bảng chuyển tiếp
3. if tìm thấy cổng ra
then {
if cổng ra == cổng vào
then hủy bỏ frame
else chuyển tiếp frame đến cổng ra
}
else quảng bá frame đến tất cả các cổng
44


![cn-lec-ch03 trang 44](../assets/cn-lec-ch03/p0044.webp)


## Trang 45 — Ví dụ
<a id="p45"></a>

Ví dụ
45
- Không có cổng ra:
Quảng bá
- Đã biết địa chỉ A:
Chuyển trực tiếp
A
A’
B
B’ C
C’
1 2
3
4
5
6
A A’
Source: A
Dest: A’
MAC addr interface TTL
MAC Table
(ban đầu rỗng)
A 1 60
A A’
A A’
A A’
A A’
A A’
A’ A
A’ 4 60


![cn-lec-ch03 trang 45](../assets/cn-lec-ch03/p0045.webp)


## Trang 46 — Kết nối các switch với nhau
<a id="p46"></a>

Kết nối các switch với nhau
- Các switch có thể được nối với nhau
46
- Cũng dùng cơ chế tự học
A
B
S1
C D
E
F
S2
S4
S3
H
I
G


![cn-lec-ch03 trang 46](../assets/cn-lec-ch03/p0046.webp)


## Trang 47
<a id="p47"></a>

5. Mạng cục bộ (LAN)
47


![cn-lec-ch03 trang 47](../assets/cn-lec-ch03/p0047.webp)


## Trang 48 — Các thiết bị kết nối trong mạng LAN
<a id="p48"></a>

Các thiết bị kết nối trong mạng LAN
- Repeater (bộ lặp), Hub (bộ chia)
- Đảm nhiệm chức năng tầng 1
- Tăng cường tín hiệu → mở rộng phạm vi kết nối
- Quy tắc: <=4 repeater / 1 đoạn mạng (đường truyền kết nối 2 nút mạng)
- Bridge (Cầu), Switch (Bộ chuyển mạch)
- Đảm nhiệm chức năng tầng 1 và 2
- Cho phép kết nối các loại đường truyền vật lý khác nhau
- Chia nhỏ miền đụng độ
- Chuyển mạch cho khung tin dựa trên địa chỉ MAC
- Router (Bộ định tuyến)
48


![cn-lec-ch03 trang 48](../assets/cn-lec-ch03/p0048.webp)


## Trang 49 — Router vs Switch
<a id="p49"></a>

Router vs Switch
- Xử lý gói tin: lưu và chuyển
tiếp (store-and-forward)
- Router: thiết bị tầng mạng
- Switch: thiêt bị tầng liên kết
dữ liệu
- Chuyển tiếp gói tin:
- Router: sử dụng thuật toán
định tuyến tính toán bảng
chuyển tiếp (Forwarding
Table), chuyển tiếp theo địa
chỉ IP đích
- Switch: sử dụng cơ chế tự
học tính toán bảng MAC
Table, chuyển tiếp theo địa
chỉ MAC đích
49
application
transport
network
link
physical
network
link
physical
link
physical
switch
datagram
application
transport
network
link
physical
frame
frame
frame
datagram


![cn-lec-ch03 trang 49](../assets/cn-lec-ch03/p0049.webp)


## Trang 50 — Hình trạng LAN: bus (mạng trục)
<a id="p50"></a>

Hình trạng LAN: bus (mạng trục)
- Tất cả các nút mạng sử dụng
chung đường truyền – trục
(backbone)
- Mỗi nút mạng kết nối vào trục
bằng đầu nối chữ T (T-
connector)
- Terminator hai đầu
- Phương thức truyền: điểm –
đa điểm (point-to-multipoint)
- Dữ liệu truyền theo 2 hướng
- Nút nhận: kiểm tra địa chỉ đích
của dữ liệu
- Ưu điểm
- Nhược điểm
50


![cn-lec-ch03 trang 50](../assets/cn-lec-ch03/p0050.webp)


## Trang 51 — Hình trạng LAN: star (hình sao)
<a id="p51"></a>

Hình trạng LAN: star (hình sao)
- Một nút mạng đóng vai trò
thiết bị trung tâm
- Hub
- Switch
- Router
- Các nút mạng khác kết nối
trực tiếp với thiết bị trung
tâm
- Phương thức truyền
- Điểm – điểm: switch, router
- Điểm – đa điểm: hub
- Ưu điểm
- Nhược điểm
51


![cn-lec-ch03 trang 51](../assets/cn-lec-ch03/p0051.webp)


## Trang 52 — Hình trạng LAN: ring (hình vòng)
<a id="p52"></a>

Hình trạng LAN: ring (hình vòng)
- Các nút mạng chung đường
truyền khép kín
- Phương thức truyền: điểm –
điểm (point-to-point) hoặc
điểm-đa điểm
- Dự phòng: FDDI vòng kép,
thường sử dụng cho khu vực
mạng xương sống
- Ưu điểm
- Nhược điểm
52
điểm – đa điểm
điểm – điểm
repeater


![cn-lec-ch03 trang 52](../assets/cn-lec-ch03/p0052.webp)


## Trang 53 — Tiêu chuẩn Ethernet IEEE802.3
<a id="p53"></a>

Tiêu chuẩn Ethernet IEEE802.3
- Bộ tiêu chuẩn cho tầng Liên kết dữ liệu và tầng Vật lý
- Điều khiển truy nhập: CSMA/CD
- Có nhiều chuẩn Ethernet khác nhau
- Cùng giao thức điều khiển truy nhập và cấu trúc Frame
- Hướng không liên kết, không báo nhận-phát lại
- Tốc độ khác nhau: 2 Mbps, 10 Mbps, 100 Mbps, 1Gbps, 10G bps
- Phương tiện truyền khác nhau: Cáp quang, cáp đồng trục, cáp xoắn đôi.
53


![cn-lec-ch03 trang 53](../assets/cn-lec-ch03/p0053.webp)


## Trang 54 — Cấu trúc gói tin Ethernet
<a id="p54"></a>

Cấu trúc gói tin Ethernet
- Preamble (7 byte): 101010… đánh dấu bắt đầu một Ethernet frame
- SFD (1 byte): Start frame delimiter = 10101011. Ngăn cách Preamble với frame
- MAC Address (6 byte): địa chỉ vật lý các trạm nguồn & đích
- EtherType (2 byte): xác định giao thức tầng trên (IP, Novell IPX,
AppleTalk, …)
- FCS (4 byte): Frame check sequence. Mã kiểm soát lỗi theo cơ chế
CRC.
54


![cn-lec-ch03 trang 54](../assets/cn-lec-ch03/p0054.webp)


## Trang 55 — Một số chuẩn Ethernet IEEE802.3
<a id="p55"></a>

Một số chuẩn Ethernet IEEE802.3
- Ethernet: tốc độ truyền tối đa là 10 Mbps
- Fast Ethernet: tốc độ truyền tối đa là 100 Mbps
- Giga Ethernet: tốc độ truyền tối đa là 1 Gbps
- Tên chuẩn: RBASECable
55


![cn-lec-ch03 trang 55](../assets/cn-lec-ch03/p0055.webp)


## Trang 56 — Wireless LAN (WLAN)
<a id="p56"></a>

Wireless LAN (WLAN)
- LAN sử dụng môi trường truyền dẫn vô tuyến
- Ưu điểm :
- Khả năng di động
- Triển khai dễ dàng
- Khả năng mở rộng
- Nhược điểm
- Bảo mật
- Phạm vi
- Độ tin cậy
- Tốc độ
56


![cn-lec-ch03 trang 56](../assets/cn-lec-ch03/p0056.webp)


## Trang 57 — Mạng LAN không dây
<a id="p57"></a>

Mạng LAN không dây
- Kết nối Wireless LAN với Ethernet
- Acces Point
- Mobile Station
- Wireless LAN layers
- Physic & Signaling:
- Sóng radio
- Tia hồng ngoại
- MAC:
- Phân kênh: FDM hoặc CDM
- Truy nhập đường truyền: CSMA/CA
- Wireless LAN standards
- 802.11 Infrared: 1 - 4 Mbps
- 802.11a: 5 GHz (54 Mbps)
- 802.11b: 2.4 GHz (11 Mbps)
- 802.11g: 2.4 GHz (54 Mbps)
57
802.2 Logical Link Control (LLC)
Media Access Control (MAC)
Physical Signaling sublayer
Media Specifications
Wireless LAN
802.1 High-level interface
802.11 W. LAN
(1)
(2)
(3)
(4)
(5)
(6)
(7)
OSI


![cn-lec-ch03 trang 57](../assets/cn-lec-ch03/p0057.webp)


## Trang 58 — Kiến trúc hệ thống
<a id="p58"></a>

Kiến trúc hệ thống
- Station (STA): Trạm làm việc, với kết nối không dây đến Access Point
- Access Point: Điểm điều phối các STA, đồng thời liên kết với hệ thống điều phối phân tán (Distributed System)
- Basic Service Set (BSS): nhóm các trạm làm việc chung trên một dải tần (với một
AP hoặc nhiều AP)
- Bridge: cầu kết nối với hệ thống có dây
(Ethernet, Bus, v.v..)
- Distribution System:
- Liên kết nhiều BSS để tạo nên một ESS
(Extended Service Set)
- Không được chuẩn hóa trong IEEE802.11, hoạt động tùy theo nhà sản xuất
58
Distribution
System
Bridge
802.x LAN
Access
Point
802.11 LAN
BSS2
802.11 LAN
BSS1
Access
Point
STA1
STA2
STA3
ESS


![cn-lec-ch03 trang 58](../assets/cn-lec-ch03/p0058.webp)


## Trang 59 — Mạng LAN ảo – VLAN (Virtual LAN)
<a id="p59"></a>

Mạng LAN ảo – VLAN (Virtual LAN)
- Yêu cầu thực tế
- Chia sẻ tài nguyên (file, máy in, v.v..) giữa các trạm trong LAN (broadcast zone)
- Vấn đề trạm “xa nhau”
- Bảo mật thông tin nội bộ
giữa các phòng ban
- Giải pháp mạng LAN ảo
- Nhóm các trạm vào các
broadcast zone
(LAN ảo)
- Broadcast zone
không bị ràng buộc
về mặt địa lý của các trạm
- Broadcast zone độc lập với
các ứng dụng mạng
59
VLAN1
VLAN2


![cn-lec-ch03 trang 59](../assets/cn-lec-ch03/p0059.webp)


## Trang 60 — Vai trò của Switch
<a id="p60"></a>

Vai trò của Switch
60
- Cấu hình một switch hoặc liên kết các switch để thiết lập broadcast zone (tương ứng VLAN)
- Một switch có thể chứa một hoặc nhiều VLAN


![cn-lec-ch03 trang 60](../assets/cn-lec-ch03/p0060.webp)


## Trang 61 — Các phương pháp chia VLAN
<a id="p61"></a>

Các phương pháp chia VLAN
- Port-based: chia theo cổng trên switch –
VLAN tĩnh (Static VLAN): tất cả các thiết bị gắn với cổng đó phải cùng VLAN
- MAC-based: chia theo địa chỉ MAC của thiết bị - VLAN động (Dynamic VLAN): linh hoạt
61


![cn-lec-ch03 trang 61](../assets/cn-lec-ch03/p0061.webp)


## Trang 62 — Chuẩn hóa: IEEE802.1Q
<a id="p62"></a>

Chuẩn hóa: IEEE802.1Q
- Phương pháp thiết lập VLAN theo cổng switch, địa chỉ MAC hoặc ánh xạ từ giao thức là dựa trên cơ chế hoạt động đặc thù của từng switch.
- Để các switch (của các hãng sản xuất khác nhau) có thể cùng phối hợp hoạt động VLAN, IEEE chuẩn hóa 802.1Q
- 802.1Q bổ sung một số trường dữ liệu vào gói tin Ethernet để switch xác định VLAN cho gói tin này:
- Tag Protocol ID (TPID)
- User Priority
- Canonical Format Indicator (CFI)
- VLAN Identifier (VID)
62


![cn-lec-ch03 trang 62](../assets/cn-lec-ch03/p0062.webp)


## Trang 63 — Kết nối Switch hỗ trợ VLAN
<a id="p63"></a>

Kết nối Switch hỗ trợ VLAN
- Access link:
- Thuộc về một VLAN đơn lẻ, thường nối trực tiếp từ 1 cổng đến 1 máy trạm.
- Switch gỡ bỏ các thông tin VLAN trong frame trước khi chuyển tiếp đến cổng chứa access link.
- Các thiết bị nối với access link không thể truyền thông trực tiếp với thiết bị khác VLAN
- Trunk link:
- Dùng chung cho nhiều VLAN khác nhau, thường nối giữa switch với nhau hoặc giữa switch với router.
- Trunk link cho phép 1 cổng thuộc về nhiều VLAN tại cùng một thời điểm để kết nối đến server hoặc với các swtich khác
63


![cn-lec-ch03 trang 63](../assets/cn-lec-ch03/p0063.webp)


## Trang 64 — Kết nối các VLAN
<a id="p64"></a>

Kết nối các VLAN
- Giống như kết nối các LAN
- Sử dụng router
64
Router kết nối các VLAN


![cn-lec-ch03 trang 64](../assets/cn-lec-ch03/p0064.webp)


## Trang 65 — 5. Mạng truy nhập sử dụng cáp
<a id="p65"></a>

5. Mạng truy nhập sử dụng cáp
quang


![cn-lec-ch03 trang 65](../assets/cn-lec-ch03/p0065.webp)


## Trang 66 — Mạng truy nhập (Access Network)
<a id="p66"></a>

Mạng truy nhập (Access Network)
- Mạng truy nhập thu thập dữ liệu từ phía người dùng và cung cấp cho mạng lõi
- Các dịch vụ phổ biến từ phía người dùng
- Điện thoại
- Mạng tryền hình cáp
- Truyền dữ liệu. Ví dụ trên nền đường truyền điện thoại
(xDSL) hoặc cáp quang (FTTH).
66


![cn-lec-ch03 trang 66](../assets/cn-lec-ch03/p0066.webp)


## Trang 67 — Kiến trúc của mạng truy nhập
<a id="p67"></a>

Kiến trúc của mạng truy nhập
Kiến trúc bao gồm một hub phía nhà cung cấp dịch vụ, các Remote Node đóng vai trò là nút phân phối ở ngoài trời, các NIU (Network Interface Unit) là các nút mạng phía người dùng
Ref: R. Ramaswami , K. Sivarajan, G. Sasaki, “Optical Networks: A Practical Perspective”, 3rd
Edition


![cn-lec-ch03 trang 67](../assets/cn-lec-ch03/p0067.webp)


## Trang 68 — Kiến trúc mạng truy nhập
<a id="p68"></a>

Kiến trúc mạng truy nhập
- Hub
- Nằm phía nhà cung cấp
- NIU: Network Interface Unit
- Nằm phía người sử dụng
- Nối với 1 người dùng hoặc 1 doanh nghiệp
- Remote Node
- Trong mạng broadcast, RN phân phối dữ liệu từ
Hub đến mọi NIU
- Trong mạng switched, RN nhận dữ liệu từ Hub và phân phối các luồng khác nhau đến các NIU


![cn-lec-ch03 trang 68](../assets/cn-lec-ch03/p0068.webp)


## Trang 69 — Mạng truy nhập quang: FTTx
<a id="p69"></a>

Mạng truy nhập quang: FTTx
- Dữ liệu được truyền trên cáp quang trong mạng phân phối (distribution network) cho đến ONU (Optical
Network Unit)
- Mong muốn: Cáp quang đến gần thuê bao nhất
- FTTCab (Fiber To The Cabinet): Cáp quang kết thúc ở một cabinet, dưới 1km cuối đến thuê bao dùng mạng phân phối cáp đồng.
- FTTC (Fiber To The Curb) / FTTB(Fiber To The Building); ONU phục vụ một số thuê bao (8 to 64); từ ONU đến NIU dùng cáp đồng (dưới 100m)
- FTTH (Fiber To The Home); ONUs thực hiện chức năng của
NIUs;
- ONU: có thể là modem quang.


![cn-lec-ch03 trang 69](../assets/cn-lec-ch03/p0069.webp)


## Trang 70 — Mạng truy nhập quang: FTTx
<a id="p70"></a>

Mạng truy nhập quang: FTTx
Ref: R.Ramaswami , K. Sivarajan, G. Sasaki, “Optical Networks: A Practical Perspective”, 3rd Edition


![cn-lec-ch03 trang 70](../assets/cn-lec-ch03/p0070.webp)


## Trang 71 — Mạng truy cập FTTx
<a id="p71"></a>

Mạng truy cập FTTx


![cn-lec-ch03 trang 71](../assets/cn-lec-ch03/p0071.webp)


## Trang 72 — AON vs. PON
<a id="p72"></a>

AON vs. PON
Remote Note (Distribution nodes) chia dữ liệu về các đích.
AON: Active Optical Network
- là mạng sử dụng công nghệ chủ động
(Remote Node tiêu thụ điện)
- Remote node phân tích và định tuyến riêng các gói tin theo địa chỉ đích
- Khoảng chạy cáp có thể daì đến 100km
PON: Passive Optical Network
- Là mạng sử dụng công nghệ thụ động.
(Remote Node không tiêu thụ điện)
- Remote node (Splitter) không phân tích mà chỉ lặp tín hiệu trên tất cả các cổng ra
- Upstream: MUX từ các nguồn khác nhau bằng
TDM (TDM PON) hoặc WDM (WDM PON)
- Khoảng chạy cáp giới hạn 20km
optical line
terminal


![cn-lec-ch03 trang 72](../assets/cn-lec-ch03/p0072.webp)


## Trang 73 — EPON: Ethernet PON
<a id="p73"></a>

EPON: Ethernet PON
- EPON: PON vận chuyển dữ liệu là các frame
Ethernet
- Chiều xuống (down stream)
- Quảng bá dữ liệu chung


![cn-lec-ch03 trang 73](../assets/cn-lec-ch03/p0073.webp)


## Trang 74 — EPON
<a id="p74"></a>

EPON
- Chiều lên (Upstream): dồn kênh
theo thời gian (TDM) trực tiếp
các gói Ethernet của người dùng
từ các nguồn khác nhau vào kết
nối chung OLT-RN
- EPON thuộc loại TDM PON


![cn-lec-ch03 trang 74](../assets/cn-lec-ch03/p0074.webp)


## Trang 75 — GPON: Gigabit Capable PON
<a id="p75"></a>

GPON: Gigabit Capable PON
- GPON có thể dùng để tải nhiều dữ liệu khác nhau: Ethernet, ATM, voice …
- Dữ liệu từ OLT đến người dùng chia sẻ kênh chung giữa OLT và RN
- Downstream broadcast
- Upstream TDM
- Các gói được đóng trong khung dữ liệu GPON có trường định danh người nhận (chiều downstream), người gửi (chiều upstream)
75


![cn-lec-ch03 trang 75](../assets/cn-lec-ch03/p0075.webp)


## Trang 76 — WPON (WDM PON)
<a id="p76"></a>

WPON (WDM PON)
- Được phát triển bởi các công ty, chưa chuẩn hóa
- Mỗi ONT sử dụng một bước sóng để truyền dữ liệu
- Remote note là AWG(Arrayed Waveguide Gratings) thiết bị có khả năng tách ghép các bước sóng, thực hiện
MUX/DEMUX theo bước sóng chiều xuống và lên.
- Thuộc loại Wavelength routing PON


![cn-lec-ch03 trang 76](../assets/cn-lec-ch03/p0076.webp)
