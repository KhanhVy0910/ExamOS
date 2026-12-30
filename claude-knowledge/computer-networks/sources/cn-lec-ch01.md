# IT3080_Chap01.pdf

- doc_id: `cn-lec-ch01`
- nguồn: `computer-networks/lectures/IT3080_Chap01.pdf`
- loại: slides
- số trang: 134
- origin: extracted (tự động, nguyên văn)


## Trang 1 — Mạng máy tính
<a id="p1"></a>

Mạng máy tính
Giới thiệu học phần
1


![cn-lec-ch01 trang 1](../assets/cn-lec-ch01/p0001.webp)


## Trang 2 — Về môn học này
<a id="p2"></a>

Về môn học này
- Mã HP: IT3080
- Tên học phần: Mạng máy tính
- Khối lượng: 3(3-0-1-6)
- Đánh giá:
- Quá trình (50%):
- Thực hành: 30%
- Kiểm tra giữa kỳ: 20%
- Chuyên cần: làm bài tập trắc nghiệm trên lớp
- Điểm thưởng: làm bài tập trắc nghiệm ở nhà
- Cuối kỳ (50%): thi trắc nghiệm + tự luận
- MOOC:
https://soict.daotao.ai/courses/course-v1:SoICT+IT3080+2023-1-
143834-143576/course/
2


![cn-lec-ch01 trang 2](../assets/cn-lec-ch01/p0002.webp)


## Trang 3 — Quy định điểm chuyên cần
<a id="p3"></a>

Quy định điểm chuyên cần
- Làm bài trắc nghiệm ngay trên lớp
- Chỉ được làm 1 lần
- Điểm bài trắc nghiệm > 5 được coi là đạt
- Điểm thành phần:
- Đạt tất cả các bài trắc nghiệm: +1
- Không đạt 2 bài: +1
- Không đạt 3-4 bài: 0
- Không đạt 5-6 bài: -1
- Không đạt ≥ 7 bài: -2
3


![cn-lec-ch01 trang 3](../assets/cn-lec-ch01/p0003.webp)


## Trang 4 — Quy định điểm thưởng
<a id="p4"></a>

Quy định điểm thưởng
- Làm bài tập về nhà trên MOOC
- Được làm nhiều lần
- Điểm bài trắc nghiệm = 10 x Tỉ lệ câu làm đúng
- Hệ số k = Điểm bài GK / 10
- Điểm thưởng = 20% * k * Điểm bài tập trắc nghiệm
- Nếu điểm quá trình >10 thì điểm vượt khung được cộng vào điểm cuối kỳ.
4


![cn-lec-ch01 trang 4](../assets/cn-lec-ch01/p0004.webp)


## Trang 5 — Tài liệu tham khảo
<a id="p5"></a>

Tài liệu tham khảo
1. Computer Network, 5th Edition, Andrew Tannenbaum,
Pearson Education 2011
2. Networking: a top-down approach featuring the
Internet, 6th Edition, James F. Kurose, Keith W. Ross,
Addison Wesley 2012
3. TCP/IP tutorial and technical overview, Lydia Parziale,
David T.Britt, IBM Redbooks 2006
4. Data and Computer Communications, 8th Edition
William Stallings, Pearson Prentice Hall 2007
5


![cn-lec-ch01 trang 5](../assets/cn-lec-ch01/p0005.webp)


## Trang 6 — Giảng viên
<a id="p6"></a>

Giảng viên
Bùi Trọng Tùng, Trường CNTT&TT - BK HN
Email : [email đã ẩn]
Địa chỉ : phòng 409 – nhà B1 – BKHN
Website: https://users.soict.hust.edu.vn/tungbt
FB: https://www.facebook.com/tungbui.hust
6


![cn-lec-ch01 trang 6](../assets/cn-lec-ch01/p0006.webp)


## Trang 7 — Chương 1.
<a id="p7"></a>

Chương 1.
Tổng quan về mạng máy tính
và truyền thông
7


![cn-lec-ch01 trang 7](../assets/cn-lec-ch01/p0007.webp)


## Trang 8 — Nội dung
<a id="p8"></a>

Nội dung
- Các khái niệm cơ bản
- Lịch sử phát triển của Internet
- Chuyển mạch kênh và chuyển mạch gói
- Kiến trúc hệ thống truyền thông
8


![cn-lec-ch01 trang 8](../assets/cn-lec-ch01/p0008.webp)


## Trang 9 — 1. Giới thiệu chung
<a id="p9"></a>

1. Giới thiệu chung
9


![cn-lec-ch01 trang 9](../assets/cn-lec-ch01/p0009.webp)


## Trang 10 — 1.1. Các khái niệm cơ bản
<a id="p10"></a>

1.1. Các khái niệm cơ bản
10


![cn-lec-ch01 trang 10](../assets/cn-lec-ch01/p0010.webp)


## Trang 11 — Mạng máy tính là gì?
<a id="p11"></a>

Mạng máy tính là gì?
11
• Tập hợp các máy tính điện tử
kết nối với nhau
• Máy tính đầu cuối (nút mạng)
• Thiết bị mạng
• Sử dụng các loại đường truyền
khác nhau để kết nối
• Triển khai theo một kiến trúc
mạng nào đó
Internet
mobile network
home network
enterprise
network
national or global ISP
local or
regional ISP
datacenter
network
content
provider
network
Hình ảnh từ: “Computer Networking: A Top Down
Approach”, Jim Kurose


![cn-lec-ch01 trang 11](../assets/cn-lec-ch01/p0011.webp)


## Trang 12 — Mô hình truyền thông
<a id="p12"></a>

Mô hình truyền thông
12
Ví dụ:


![cn-lec-ch01 trang 12](../assets/cn-lec-ch01/p0012.webp)


## Trang 13 — Đường truyền vật lý
<a id="p13"></a>

Đường truyền vật lý
- Là các phương tiện vật lý có khả năng truyền dẫn tín hiệu
- Phân loại:
- Hữu tuyến: cáp xoắn, cáp đồng trục, cáp quang,…
- Vô tuyến: sóng radio, viba, sóng hồng ngoại,…
- Một số thông số đặc trưng:
- Băng tần (Frequency band): Dải tần số mà tín hiệu có thể truyền đi hiệu quả trên đường truyền
- VD: Dải tần số của mạng 4G tại VN là 1710-1785 MHz uplink và 1805-1880MHz downlink
- Tỉ lệ lỗi bit khi truyền(BER – Bit Error Rate/Ratio)
*(công thức chép lại từ ảnh trang)*
$BER=\dfrac{\text{Số bit lỗi}}{\text{Số bit đã truyền}}$
- Độ suy hao: mức suy giảm tín hiệu khi truyền
13


![cn-lec-ch01 trang 13](../assets/cn-lec-ch01/p0013.webp)


## Trang 14 — Kiến trúc mạng
<a id="p14"></a>

Kiến trúc mạng
- Các nút mạng kết nối với nhau như thế nào? (Hình trạng –
Topology)
- Topology vật lý: hình trạng dựa trên cáp kết nối
Bus Ring (Vòng) Star (Sao) Mesh (Lưới)
- Topology logic: hình trạng dựa trên cách thức truyền tín hiệu:
điểm-điểm(point-to-point), quảng bá (broadcast)
- …và trao đổi dữ liệu với nhau như thế nào? (Giao thức –
Protocol)
14


![cn-lec-ch01 trang 14](../assets/cn-lec-ch01/p0014.webp)


## Trang 15 — Một vài ví dụ
<a id="p15"></a>

Một vài ví dụ
- Mạng Internet
- Mạng nội bộ cơ quan, trường học
- Mạng gia đình
- Hệ thống ATM của ngân hàng
- Mạng điện thoại
- ...
15


![cn-lec-ch01 trang 15](../assets/cn-lec-ch01/p0015.webp)


## Trang 16 — Phân loại mạng máy tính
<a id="p16"></a>

Phân loại mạng máy tính
- Mạng cá nhân (PAN – Personal Area Network)
- Phạm vi kết nối: Rất nhỏ, chỉ vài mét xung quanh một vài người
- Thường phục vụ cho cá nhân
- Công nghệ điển hình: Bluetooth
- Ví dụ: Kết nối điện thoại với tai nghe không dây, đồng hồ thông minh, kết nối thiết bị ngoại vi với máy tính.
- Ưu điểm: Tiện lợi, tiết kiệm năng lượng cho các thiết bị cá nhân.
16


![cn-lec-ch01 trang 16](../assets/cn-lec-ch01/p0016.webp)


## Trang 17 — Phân loại theo phạm vi kết nối (2)
<a id="p17"></a>

Phân loại theo phạm vi kết nối (2)
- Mạng cục bộ (LAN – Local Area Network)
- Phạm vi kết nối: vài ki-lô-mét
- Thường phục vụ cho hộ gia đình, tổ chức
- Kết nối: sử dụng dây cáp Ethernet, không dây (WiFi)
- Tốc độ truyền dữ liệu rất cao
17


![cn-lec-ch01 trang 17](../assets/cn-lec-ch01/p0017.webp)


## Trang 18 — Phân loại theo phạm vi kết nối (3)
<a id="p18"></a>

Phân loại theo phạm vi kết nối (3)
- Mạng đô thị (MAN – Metropolitian Area Network)
- Phạm vi kết nối: vài chục ki-lô-mét
- Số lượng người dùng: hàng triệu người
- Kiến trúc: Là tập hợp của nhiều mạng LAN
18


![cn-lec-ch01 trang 18](../assets/cn-lec-ch01/p0018.webp)


## Trang 19 — Phân loại theo phạm vi kết nối (4)
<a id="p19"></a>

Phân loại theo phạm vi kết nối (4)
- Mạng diện rộng (WAN – Wide Area Network)
- Phạm vi kết nối: hàng nghìn ki-lô-mét
- Số lượng người dùng: hàng tỉ người
- GAN – Global Area Network: phạm vi toàn cầu. Ví dụ:
mạng Internet
19


![cn-lec-ch01 trang 19](../assets/cn-lec-ch01/p0019.webp)


## Trang 20 — Một vài ví dụ
<a id="p20"></a>

Một vài ví dụ
- Mạng Internet
- Mạng nội bộ cơ quan, trường học
- Mạng gia đình
- Hệ thống ATM của ngân hàng
- Mạng điện thoại
- ...
20


![cn-lec-ch01 trang 20](../assets/cn-lec-ch01/p0020.webp)


## Trang 21 — Mạng Internet
<a id="p21"></a>

Mạng Internet
- Kết nối nhiều chục tỉ
thiết bị tính toán
- Năm 2024 có 6 tỉ người
dùng (~74% dân số)
- Đường truyền: cáp
quang, cáp đồng,
4G/5G…
- Truyền tải hàng tỉ
terabytes mỗi ngày
- Dịch vụ: Web, email,
mạng xã hội, Zalo…
21
wired
links
wireless
links
router
smartphone
PC
server
wireless
laptop
mobile network
global ISP
regional ISP
home
network
institutional
network
Hình ảnh từ: “Computer Networking: A Top Down
Approach”, Jim Kurose


![cn-lec-ch01 trang 21](../assets/cn-lec-ch01/p0021.webp)


## Trang 22 — Internet of Things (IoT)
<a id="p22"></a>

Internet of Things (IoT)
22
- IoT là một hệ thống
mà mọi thiết bị đều
được kết nối với
Internet
- Các thiết bị có khả
năng tự động thu
thập, xử lý và trao đổi
dữ liệu mà không
cần hoặc cần rất ít
sự can thiệp từ con
người


![cn-lec-ch01 trang 22](../assets/cn-lec-ch01/p0022.webp)


## Trang 23 — Mạng Internet
<a id="p23"></a>

Mạng Internet
- Mạng của các mạng (Network of networks)
23
Internet
Làm thế nào để kết nối
hàng triệu hệ thống mạng
với nhau?
home
network mobile
network
home
network
home
network
enterprise
network


![cn-lec-ch01 trang 23](../assets/cn-lec-ch01/p0023.webp)


## Trang 24 — Kiến trúc Internet: Mạng của các mạng
<a id="p24"></a>

Kiến trúc Internet: Mạng của các mạng
- Kết nối một mạng với tất cả các mạng khác?
24
network
network
network
network
network
network
network
network
network
network
network
network
network
network
network
network
Không có khả năng
mở rộng: Số lượng kết
nối O(n^2)
Hình ảnh từ: “Computer Networking: A Top Down Approach”, Jim Kurose


![cn-lec-ch01 trang 24](../assets/cn-lec-ch01/p0024.webp)


## Trang 25 — Kiến trúc Internet: Mạng của các mạng
<a id="p25"></a>

Kiến trúc Internet: Mạng của các mạng
- Kết nối mỗi mạng vào một trạm chuyển tiếp của một nhà cung cấp toàn cầu (global ISP – Internet Service Provider)
25
network
network
network
network
network
network
network
network
network
network
network
network
network
network
network
network
global
ISP
Hình ảnh từ: “Computer Networking: A Top Down Approach”, Jim Kurose


![cn-lec-ch01 trang 25](../assets/cn-lec-ch01/p0025.webp)


## Trang 26 — Kiến trúc Internet: Mạng của các mạng
<a id="p26"></a>

Kiến trúc Internet: Mạng của các mạng
- Thêm nhiều ISP...
26
network
network
network
network
network
network
network
network
network
network
network
network
network
network
network
network
ISP B
ISP A
ISP C
IXP
IXP
Kết nối ngang hàng
Trạm trung chuyển Internet
Hình ảnh từ: “Computer Networking: A Top Down Approach”, Jim Kurose


![cn-lec-ch01 trang 26](../assets/cn-lec-ch01/p0026.webp)


## Trang 27 — Kiến trúc Internet: Mạng của các mạng
<a id="p27"></a>

Kiến trúc Internet: Mạng của các mạng
- Thêm các mạng khu vực (regional network)...
27
network
network
network
network
network
network
network
network
network
network
network
network
network
network
network
network
ISP B
ISP A
ISP C
IXP
IXP
regional net
Hình ảnh từ: “Computer Networking: A Top Down Approach”, Jim Kurose


![cn-lec-ch01 trang 27](../assets/cn-lec-ch01/p0027.webp)


## Trang 28 — Kiến trúc Internet: Mạng của các mạng
<a id="p28"></a>

Kiến trúc Internet: Mạng của các mạng
- Thêm các mạng phân phối nội dung
28
network
network
network
network
network
network
network
network
network
network
network
network
network
network
network
network
ISP B
ISP A
ISP C
IXP
IXP
regional net
Content Delivery Network
Hình ảnh từ: “Computer Networking: A Top Down Approach”, Jim Kurose


![cn-lec-ch01 trang 28](../assets/cn-lec-ch01/p0028.webp)


## Trang 29 — Kiến trúc mạng
<a id="p29"></a>

Kiến trúc mạng
- Mạng biên (network edge):
- Nút mạng đầu cuối (end-system,
host): PC, điện thoại, máy chủ,
máy tính nhúng...
- Mạng truy nhập (access
network): đường truyền, thiết bị
kết nối (router, switch, hub, tổng
đài...)
- Mạng lõi (network core): đường
truyền, thiết bị kết nối
- Mạng của các mạng
- Mới chỉ đề cập đến khía cạnh
“Kết nối như thế nào?”
29
mobile network
global ISP
regional ISP
home
network
institutional
network
Hình ảnh từ: “Computer Networking: A Top Down Approach”, Jim Kurose


![cn-lec-ch01 trang 29](../assets/cn-lec-ch01/p0029.webp)


## Trang 30 — Định tuyến và chuyển tiếp
<a id="p30"></a>

Định tuyến và chuyển tiếp
30
- Định tuyến: xác định tuyến
đường để chuyển dữ liệu tới
đích
- Bộ chuyển mạch: tự học địa
chỉ các nút trong mạng
- Bộ định tuyến: sử dụng giao
thức định tuyến, kết hợp thông
tin của các bộ định tuyến khác
- Chuyển tiếp: đưa gói tin từ
cổng nhận tới cổng chuyển
đi


![cn-lec-ch01 trang 30](../assets/cn-lec-ch01/p0030.webp)


## Trang 31 — 1.2. Lịch sử Internet
<a id="p31"></a>

1.2. Lịch sử Internet
31


![cn-lec-ch01 trang 31](../assets/cn-lec-ch01/p0031.webp)


## Trang 32 — Nguồn gốc Internet: ARPANET
<a id="p32"></a>

Nguồn gốc Internet: ARPANET
32
- Bắt đầu từ một thí nghiệm của
dự án của Advanced Research
Project Agency (ARPA)1 – Bộ
quốc phòng Mỹ
- Một liên kết giữa hai nút (IMP tại
UCLA và IMP tại SRI) →
ARPANET
- Hợp tác giữa Bob Kahn2 tại
DARPA và Vint Cerf3 tại đại học
Stanford
ARPA: Advanced Research Project Agency
UCLA: University California Los Angeles
SRI: Stanford Research Institute
IMP: Interface Message Processor
Source:
http://www.cybergeography.org/atlas/historical.html
1 https://en.wikipedia.org/wiki/DARPA
2 https://en.wikipedia.org/wiki/Bob_Kahn
3 https://en.wikipedia.org/wiki/Vint_Cerf


![cn-lec-ch01 trang 32](../assets/cn-lec-ch01/p0032.webp)


## Trang 33 — 3 tháng sau, 12/1969
<a id="p33"></a>

3 tháng sau, 12/1969
33
Một mạng hoàn chỉnh với 4 nút, 56kbps
UTAH
SRI
UCSB
UCLA
UCSB: University of California, Santa Barbara
UTAH: University of Utah
source: http://www.cybergeography.org/atlas/historical.html


![cn-lec-ch01 trang 33](../assets/cn-lec-ch01/p0033.webp)


## Trang 34 — ARPANET thời kỳ đầu, 1971
<a id="p34"></a>

ARPANET thời kỳ đầu, 1971
34
Mạng phát
triển với tốc độ
thêm mỗi nút
một tháng
Source: http://www.cybergeography.org/atlas/historical.html


![cn-lec-ch01 trang 34](../assets/cn-lec-ch01/p0034.webp)


## Trang 35 — Sự mở rộng của ARPANET, 1974
<a id="p35"></a>

Sự mở rộng của ARPANET, 1974
35
Lưu lượng mỗi ngày vượt quá 3.000.000 gói tin source:
http://www.cybergeography.org/
atlas/historical.html


![cn-lec-ch01 trang 35](../assets/cn-lec-ch01/p0035.webp)


## Trang 36 — Kết nối liên mạng thập niên 70
<a id="p36"></a>

Kết nối liên mạng thập niên 70
- Đầu 1970 xuất hiện các mạng riêng:
- ALOHAnet1 tại Hawaii
- DECnet2
- IBM Systems Network Architecture (SNA)3
- → kết nối mạng riêng với ARPANET?
- 1974: Mô hình kết nối các hệ thống
mở
- Cerf & Kahn nghiên cứu sự khác nhau giữa các mạng riêng & phương pháp kết nối chúng vào mạng ARPANET
- Bộ giao thức IP & TCP ra đời
- Đạt giải thưởng Turing Awards
- 1976: Ethernet4 by Xerox PARC, tiền
thân của mạng cục bộ (LAN) sau này
- Cuối 1970: ATM
36
Mạng riêng
ARPANET
ARPANET
1 https://en.wikipedia.org/wiki/ALOHAnet
2 https://en.wikipedia.org/wiki/DECnet
3 https://en.wikipedia.org/wiki/Systems_Network_Architecture
4 https://en.wikipedia.org/wiki/Ethernet


![cn-lec-ch01 trang 36](../assets/cn-lec-ch01/p0036.webp)


## Trang 37 — Internet thập niên 80
<a id="p37"></a>

Internet thập niên 80
- Mạng NSFNET thay thế sứ mệnh ARPANET
- Sự xuất hiện của HĐH Unix & mạng USENET
- USENET chuyển từ ARPANET sang NSFNET
- Các giao thức mới & kết nối mạng mới
- NSFNET → Internet backbone
- Chuẩn hóa Internet:
- IETF: Internet Engineering Task Force
- RFC: Request for Comments
37


![cn-lec-ch01 trang 37](../assets/cn-lec-ch01/p0037.webp)


## Trang 38 — Mạng NSFNET
<a id="p38"></a>

Mạng NSFNET
- 1980: National Science
Foundation1 (NSF) thành lập
các “supercomputing center”
tại một số trường đại học
- 1986: NSF triển khai dự án
kết nối các “supercomputing
center” → NSFNET2
- Bộ giao thức TCP/IP được sử
dụng cho NSFNET
- Các đường truyền backbone
được phát triển
- 1990: ARPANET (Bộ quốc
phòng Mỹ) kết thúc sứ mệnh,
chuyển vai trò kết nối các
mạng riêng cho NSFNET
38
1 https://en.wikipedia.org/wiki/National_Science_Foundation
2 https://en.wikipedia.org/wiki/National_Science_Foundation_Network
Các “supercomputing center” kết nối vào NSFNET:
- JVNC: John von Neumann Center at Princeton University
- Cornell Theory Center at Cornell University
- San Diego Supercomputer Center (SDSC) University of
California
- National Center for Supercomputing Applications (NCSA),
University of Illinois
- Pittsburgh Supercomputing Center (PSC), a joint effort of
Carnegie Mellon University, the University of Pittsburgh, and
Westinghouse


![cn-lec-ch01 trang 38](../assets/cn-lec-ch01/p0038.webp)


## Trang 39 — Unix & mạng USENET
<a id="p39"></a>

Unix & mạng USENET
- Unix: Hệ điều hành máy tính lâu đời nhất vẫn phát triển đến nay
- USENET:
- Ra đời năm 1980 và vẫn được sử dụng đến gần đây
- Kết nối các máy tính chạy hệ điều hành Unix
- Sử dụng ARPANET làm đường truyền
- Hướng đến người dung Unix với các dịch vụ như email, file transfer, telnet
- Newsgroup: dịch vụ cung cấp thông tin rất phổ biến (trước khi có Web)
39
Source: Wikipedia
Usenet servers and clients:
Usenet Traffic Per Day:
1 https://en.wikipedia.org/wiki/Bell_Labs
2 https://en.wikipedia.org/wiki/National_Science_Foundation_Network
Source: Wikipedia


![cn-lec-ch01 trang 39](../assets/cn-lec-ch01/p0039.webp)


## Trang 40 — 1986: Kết nối USENET & NSFNET
<a id="p40"></a>

1986: Kết nối USENET & NSFNET
40
Source: http://www.cybergeography.org/atlas/historical.html


![cn-lec-ch01 trang 40](../assets/cn-lec-ch01/p0040.webp)


## Trang 41 — Giao thức mới, mạng mới & chuẩn hóa
<a id="p41"></a>

Giao thức mới, mạng mới & chuẩn hóa
- Bộ giao thức mạng TCP/IP:
- “Ngôn ngữ”của ARPANET & NFSNET
- 1985: tích hợp vào Unix của IBM, AT&T
- 1989: Berkeley tích hợp TCP/IP vào FreeBSD Unix
- Dịch vụ trên TCP/IP xuất hiện bên cạnh Unix Newsgroups: FTP, DNS, Mail, v.v..
- 1995: Microsoft tích hợp TCP/IP vào hệ điều hành Windows
- Internet Engineering Task Force (IETF) & Internet:
- 1986 – 1988: các mạng riêng mới kết vối vào NSFNET (MFENET, HEPNET - Dept.
Energy, SPAN - NASA, BITnet, CSnet, NSFnet, Minitel, v.v..)
- NSFNET trở thành mạng backbone kết nối các mạng khác với nhau → thuật ngữ
Internet được hình thành
- 1986: Cuộc họp đầu tiên theo hình thức mở cửa công cộng (public open) với các thành viên tham gia tự nguyện, tự đặt sứ mệnh chuẩn hóa TCP/IP
- 1987: Ed Krol, giám đốc trung tâm kết nối mạng trường đại học Illinois, mệt mỏi vì phải lặp lại việc trả lời các câu hỏi liên quan đến Internet, đã cho xuất bản tài liệu text online có tên “Hitchhiker's Guide to the Internet” (hitchhiker nghĩa là người đi nhờ xe).
Hai năm sau, tài liệu được IETF xuất bản với mã số RFC1118, trở thành bản hướng dẫn
“Internet manual”đầu tiên.
41


![cn-lec-ch01 trang 41](../assets/cn-lec-ch01/p0041.webp)


## Trang 42 — Kết nối Internet năm 1991
<a id="p42"></a>

Kết nối Internet năm 1991
42
zero bytes 100 billion bytes
Phổ lưu lượng trên
mạng backbone
NSFNET năm 1991
(nguồn: wikipedia)


![cn-lec-ch01 trang 42](../assets/cn-lec-ch01/p0042.webp)


## Trang 43 — Internet thập niên 90
<a id="p43"></a>

Internet thập niên 90
- Đầu 90: ARPAnet chỉ là
một phần của Internet
- Đầu 90: Web
- HTML, HTTP:
Berners-Lee
- 1994: Mosaic,
Netscape
- Cuối 90: Thương mại
hóa Internet
Cuối 1990’s – 2000’s:
- Nhiều ứng dụng mới: chat,
chia sẻ file P2P…
- E-commerce, Yahoo, Amazon,
Google…
- > 50 triệu máy trạm, > 100
triệu NSD
- Vấn đề an toàn an ninh thông
tin!
- Internet dành cho tất cả mọi
người
- Tất cả các dịch vụ phải quan
tâm tới vấn đề này
43


![cn-lec-ch01 trang 43](../assets/cn-lec-ch01/p0043.webp)


## Trang 44 — Internet Việt Nam
<a id="p44"></a>

Internet Việt Nam
- 1991: Kết nối đầu tiên1
- 1996: Chuẩn bị hạ tầng kết nối Internet
- ISP: VNPT
- 64kbps, 1 đường kết nối quốc tế
- 1997: Việt Nam chính thức kết nối Internet
- 1 IXP: VNPT
- 4 ISP: VNPT, Netnam (IoIT), FPT, SPT
- Quản lý Internet tại Việt Nam:
- Bộ Thông tin & Truyền thông với Trung tâm Internet Việt
Nam2 (VNNIC)
- Các ISP: VNPT, FPT, Viettel, CMC, VDC, Netnam, v.v..
44
1 https://vi.wikipedia.org/wiki/Internet_t%E1%BA%A1i_Vi%E1%BB%87t_Nam
2 https://vi.wikipedia.org/wiki/Trung_t%C3%A2m_Internet_Vi%E1%BB%87t_Nam


![cn-lec-ch01 trang 44](../assets/cn-lec-ch01/p0044.webp)


## Trang 45 — Thống kê gần đây
<a id="p45"></a>

Thống kê gần đây
- 2021: 68.72 triệu người dùng (70.3% dân số)
45
Nguồn: https://datareportal.com
50
64 64
68.17 68.72
0
10
20
30
40
50
60
70
80
2017 2018 2019 2020 2021
Biểu đồ tăng trưởng người dùng Internet
Số người dùng


![cn-lec-ch01 trang 45](../assets/cn-lec-ch01/p0045.webp)


## Trang 46 — Băng thông kết nối đi quốc tế
<a id="p46"></a>

Băng thông kết nối đi quốc tế
1678
3816
5581
7796
13633
0
2000
4000
6000
8000
10000
12000
14000
16000
2015 2016 2017 2018 2019
Tốc độ tăng trưởng băng thông(Gbps)
46
Nguồn: Vnnic, http://www.thongkeinternet.vn


![cn-lec-ch01 trang 46](../assets/cn-lec-ch01/p0046.webp)


## Trang 47 — 2. Chuyển mạch gói và
<a id="p47"></a>

2. Chuyển mạch gói và
chuyển mạch kênh
Chuyển tiếp dữ liệu qua các kết nối như thế nào?
47


![cn-lec-ch01 trang 47](../assets/cn-lec-ch01/p0047.webp)


## Trang 48 — 2.1. Đặt vấn đề
<a id="p48"></a>

2.1. Đặt vấn đề
- Kết nối điểm-điểm giữa 2 host
- Thông số của kết nối:
- Băng thông (bandwith - R): lượng dữ liệu truyền tối đa trong một đơn vị thời gian (bps – bit per second)
- Trễ (Latency): thời gian truyền dữ liệu từ A đến B
- Trễ truyền tải: Kích thước dữ liệu / Băng thông
- Trễ truyền dẫn: Độ dài liên kết / Tốc độ tín hiệu (~2x10^8 m/s)
48
A B


![cn-lec-ch01 trang 48](../assets/cn-lec-ch01/p0048.webp)


## Trang 49 — Kết nối điểm-điểm giữa 2 host
<a id="p49"></a>

Kết nối điểm-điểm giữa 2 host
- Truyền 100B từ A đến B
49
time=0
A B
100Byte packet
Time
1Mbps, AB = 200km
Thời gian truyền
1 bit = 1/10^6s
Thời gian truyền
800 bits=800x1/10^6s
Thời điểm bit
đầu tiên tới B
= 1/10^6+1/103s
Thời điểm bit
cuối cùng tới B
(800x1/10^6)+1/10^3s
= 1.8ms
Thời gian để lan truyền
tín hiệu: 1ms


![cn-lec-ch01 trang 49](../assets/cn-lec-ch01/p0049.webp)


## Trang 50 — Kết nối giữa nhiều host
<a id="p50"></a>

Kết nối giữa nhiều host
- Điểm-điểm giữa mọi cặp
- Hạn chế?
50


![cn-lec-ch01 trang 50](../assets/cn-lec-ch01/p0050.webp)


## Trang 51 — Kết nối giữa nhiều nút mạng
<a id="p51"></a>

Kết nối giữa nhiều nút mạng
- Điểm-đa điểm: Sử dụng 1 đường truyền chung cho tất cả → truyền “quảng bá” (broadcast)
- Hạn chế?
51
A
X


![cn-lec-ch01 trang 51](../assets/cn-lec-ch01/p0051.webp)


## Trang 52 — Kết nối giữa nhiều nút mạng
<a id="p52"></a>

Kết nối giữa nhiều nút mạng
- Giải pháp: mạng chuyển mạch (switching network)
- Mỗi host kết nối với 1 thiết bị chuyển mạch
- Các thiết bị chuyển mạch kết nối điểm-điểm và thực hiện chuyển tiếp dữ liệu tới đích
- Chia sẻ tài nguyên đường truyền
52
4
3
5
1
2
Câu hỏi: Làm thế nào
để xác định được tuyến
đường?
Trả lời: Định tuyến
A
B
D
C
E F
G


![cn-lec-ch01 trang 52](../assets/cn-lec-ch01/p0052.webp)


## Trang 53
<a id="p53"></a>

2.2. Chuyển mạch kênh


![cn-lec-ch01 trang 53](../assets/cn-lec-ch01/p0053.webp)


## Trang 54 — Chuyển mạch kênh
<a id="p54"></a>

Chuyển mạch kênh
- Circuit switching network: cấp phát tài nguyên đường truyền dành riêng cho từng kết nối logic giữa 2 nút mạng
- “circuit”: một liên kết đã được gán tài nguyên
54
(1) A phát yêu cầu xin thiết lập kênh
(2) Các thiết bị chuyển mạch thiết lập kênh
(3) A bắt đầu truyền dữ liệu
(4) A truyền xong: phát yêu cầu hủy kênh
4
3
5
1
2
A
B
10Mb/s?
10Mb/s?
10Mb/s?
10Mb/s?


![cn-lec-ch01 trang 54](../assets/cn-lec-ch01/p0054.webp)


## Trang 55 — Ghép kênh/Phân kênh
<a id="p55"></a>

Ghép kênh/Phân kênh
- Mong muốn: nhiều kênh truyền dữ liệu trên cùng 1 đường truyền vật lý
- Ghép kênh (Multiplexing): gửi dữ liệu của nhiều kênh khác nhau trên cùng một liên kết vật lý
- Phân kênh (Demultiplexing): phân dữ liệu nhận được trên liên kết vật lý vào các kênh tương ứng và chuyển đến đúng đích
55
Bộ ghép kênh Bộ phân kênh
MUX
DEMUX
1 liên kết
N kênh


![cn-lec-ch01 trang 55](../assets/cn-lec-ch01/p0055.webp)


## Trang 56 — Một số kỹ thuật ghép kênh
<a id="p56"></a>

Một số kỹ thuật ghép kênh
- Ghép kênh theo thời
gian(TDM): mỗi kết nối sử
dụng tài nguyên trong khe
thời gian được phân
- Ghép kênh theo tần
số(FDM): mỗi kết nối sử
dụng một băng tần tín
hiệu riêng
56
time
f
time


![cn-lec-ch01 trang 56](../assets/cn-lec-ch01/p0056.webp)


## Trang 57 — Giản đồ thời gian
<a id="p57"></a>

Giản đồ thời gian
57
Information
time
Thiết lập
kênh
Truyền dữ
liệu
Hủy kênh
A B
Sw1 Sw2


![cn-lec-ch01 trang 57](../assets/cn-lec-ch01/p0057.webp)


## Trang 58 — Ưu điểm và nhược điểm
<a id="p58"></a>

Ưu điểm và nhược điểm
- Ưu điểm:
- Kênh được thiết lập sẵn → Trễ khi chuyển mạch rất thấp
- Tài nguyên dành riêng cho kênh và không đổi trong quá trình truyền → đảm bảm chất lượng dịch vụ
- Nhược điểm?
58


![cn-lec-ch01 trang 58](../assets/cn-lec-ch01/p0058.webp)


## Trang 59 — Nhược điểm: kênh“trắng”
<a id="p59"></a>

Nhược điểm: kênh“trắng”
59
Information
Transfer
t
Thiết lập
kênh
Truyền dữ
liệu
Hủy kênh
Sw1 Sw2


![cn-lec-ch01 trang 59](../assets/cn-lec-ch01/p0059.webp)


## Trang 60 — Nhược điểm: kênh “bé”
<a id="p60"></a>

Nhược điểm: kênh “bé”
60
Information
t
Thiết lập
kênh
Truyền dữ liệu
Hủy kênh
Sw1 Sw2


![cn-lec-ch01 trang 60](../assets/cn-lec-ch01/p0060.webp)


## Trang 61 — Nhược điểm: lỗi kênh truyền
<a id="p61"></a>

Nhược điểm: lỗi kênh truyền
- Bắt đầu lại toàn bộ quá trình thiết lập kênh truyền nếu lỗi xảy ra trên thiết bị chuyển mạch khi truyền
61
4
3
5
1
2
A
B


![cn-lec-ch01 trang 61](../assets/cn-lec-ch01/p0061.webp)


## Trang 62
<a id="p62"></a>

2.3. Chuyển mạch gói


![cn-lec-ch01 trang 62](../assets/cn-lec-ch01/p0062.webp)


## Trang 63 — Chuyển mạch gói
<a id="p63"></a>

Chuyển mạch gói
- Packet switching network
- Dữ liệu được chia thành các gói tin (packet)
- Phần tiêu đề (header): địa chỉ, số thứ tự, …
- Phần dữ liệu (payload data)
- Thiết bị chuyển mạch chuyển tiếp gói tin dựa trên tiêu đề
63
01000111100010101001110100011001
Header
Data
header
payload


![cn-lec-ch01 trang 63](../assets/cn-lec-ch01/p0063.webp)


## Trang 64 — Chuyển tiếp gói tin
<a id="p64"></a>

Chuyển tiếp gói tin
64
tới FTU
NUCE
NEU
tới HUBT
Next Hop
Destination
4
NEU
5
NUCE
2
FTU
3
HUBT
Forwarding Table
111010010 FTU
switch#2
switch#5
switch#3
switch#4
HUST
switch#1


![cn-lec-ch01 trang 64](../assets/cn-lec-ch01/p0064.webp)


## Trang 65 — Chuyển mạch gói
<a id="p65"></a>

Chuyển mạch gói
- Mỗi gói tin có thể được xử lý độc lập
- Các gói tin có thể tới đích theo các đường khác nhau, không còn đúng thứ tự
- Tài nguyên dùng chung cho tất cả các kết nối
- Nếu còn tài nguyên, bất kỳ nút nào cũng được phục vụ
65


![cn-lec-ch01 trang 65](../assets/cn-lec-ch01/p0065.webp)


## Trang 66 — Giản đồ thời gian
<a id="p66"></a>

Giản đồ thời gian
66
t
payl
oad
h
d
r
A B
Sw
• Thiết bị chuyển mạch
chỉ chuyển tiếp khi
nhận được đầy đủ gói
tin (store and forward)
• Thiết bị chuyển mạch
cần thời gian để xử lý
gói tin (dproc
):
• Kiểm tra lỗi trên gói tin
• Quyết định gói tin gửi
đến đâu
• Thường rất nhỏ so với
trễ truyền tin
dproc


![cn-lec-ch01 trang 66](../assets/cn-lec-ch01/p0066.webp)


## Trang 67 — Chuyển mạch gói vs Chuyển mạch kênh
<a id="p67"></a>

Chuyển mạch gói vs Chuyển mạch kênh
67
Ví dụ:
- Băng thông đi 10 Mb/s
- Mỗi kết nối của người dùng
tới:
- Được cấp phát 1 Mb/s
- Thời gian sử dụng để truyền
dữ liệu: 10% tổng thời gian
❖Mạng chuyển mạch kênh:
- Tối đa 10 người dùng đồng
thời xin cấp phát
❖Mạng chuyển mạch gói:
- Giả sử có 30 người dùng sử
dụng chung
- Xác suất để >10 người dùng
đồng thời truyền dữ liệu là
bao nhiêu? (~0.0001)
N
users
10 Mbps
- Phân phối nhị thức:
P(x = k) = Cn
k pk (1-p)n-k
- Nếu số người dùng tăng lên?
1 Mbps
1 Mbps


![cn-lec-ch01 trang 67](../assets/cn-lec-ch01/p0067.webp)


## Trang 68 — Ví dụ: Hiệu suất truyền
<a id="p68"></a>

Ví dụ: Hiệu suất truyền
- Mạng chuyển mạch kênh:
*(công thức chép lại từ ảnh trang)*
Chuyển mạch kênh: $P(h=100\%)=C_{10}^{10}\times0.1^{10}\times(1-0.1)^{10-10}=10^{-10}$ (slide in số mũ cuối là 10−1)
Chuyển mạch gói: $P(h=100\%)=C_{30}^{10}\times0.1^{10}\times(1-0.1)^{30-10}$; slide in số mũ cuối là 30−1 và kết quả ≈ 0.0036, tính đúng là ≈ 0.00037
- Mạng chuyển mạch gói:
68


![cn-lec-ch01 trang 68](../assets/cn-lec-ch01/p0068.webp)


## Trang 69 — Hàng đợi
<a id="p69"></a>

Hàng đợi
69
Hàng đợi (FIFO)
1 Mbps


![cn-lec-ch01 trang 69](../assets/cn-lec-ch01/p0069.webp)


## Trang 70 — Hàng đợi
<a id="p70"></a>

Hàng đợi
70
1
1
Hàng đợi (FIFO)


![cn-lec-ch01 trang 70](../assets/cn-lec-ch01/p0070.webp)


## Trang 71 — Hàng đợi
<a id="p71"></a>

Hàng đợi
71
1 1
Hàng đợi (FIFO)
2
2


![cn-lec-ch01 trang 71](../assets/cn-lec-ch01/p0071.webp)


## Trang 72 — Hàng đợi
<a id="p72"></a>

Hàng đợi
72
2 2 1 1
Hàng đợi (FIFO)


![cn-lec-ch01 trang 72](../assets/cn-lec-ch01/p0072.webp)


## Trang 73 — Hàng đợi
<a id="p73"></a>

Hàng đợi
73
Hàng đợi (FIFO)


![cn-lec-ch01 trang 73](../assets/cn-lec-ch01/p0073.webp)


## Trang 74 — Mất gói tin
<a id="p74"></a>

Mất gói tin
- Kích thước hàng đợi có hạn
- Gói tin tới khi hàng đợi đã đầy sẽ bị mất
74


![cn-lec-ch01 trang 74](../assets/cn-lec-ch01/p0074.webp)


## Trang 75 — Một số thông số cơ bản
<a id="p75"></a>

Một số thông số cơ bản
- Băng thông ≡ Tốc độ truyền tin tối đa ≡ Dung lượng
- Thông lượng
- MTU(Maximum Transmission Unit): kích thước lớn nhất của gói tin
- Độ trễ
- Trễ trên thiết bị đầu cuối
- Trễ trên thiết bị trung gian
- Trễ truyền tin
- Trễ lan truyền
- Độ mất gói tin = Số gói bị mất/Tổng số gói truyền
75


![cn-lec-ch01 trang 75](../assets/cn-lec-ch01/p0075.webp)


## Trang 76 — Thông lượng (throughput)
<a id="p76"></a>

Thông lượng (throughput)
76
❖ Thông lượng: tốc độ (bits/sec) truyền tin qua một điểm nào đó trong mạng
- Tức thời: thông lượng tại một thời điểm
- Trung bình: thông lượng tính trung bình trong một khoảng thời gian
Bên gửi: gửi dữ
liệu lên kênh
Liên kết có
băng thông
Rs bits/sec
Liên kết có băng thông
Rc bits/sec


![cn-lec-ch01 trang 76](../assets/cn-lec-ch01/p0076.webp)


## Trang 77 — Thông lượng (tiếp)
<a id="p77"></a>

Thông lượng (tiếp)
77
❖ Rs
< Rc
Thông lượng trung bình là bao nhiêu?
Rs bits/sec Rc bits/sec
❖ Rs
> Rc
Thông lượng trung bình là bao nhiêu?
Là điểm tại đó làm giới hạn thông lượng trên đường truyền
Nút thắt cổ chai (bottleneck)
Rs bits/sec Rc bits/sec


![cn-lec-ch01 trang 77](../assets/cn-lec-ch01/p0077.webp)


## Trang 78 — Nút thắt cổ chai
<a id="p78"></a>

Nút thắt cổ chai
- Xác định nút thắt
cổ chai?
78


![cn-lec-ch01 trang 78](../assets/cn-lec-ch01/p0078.webp)


## Trang 79 — Độ trễ
<a id="p79"></a>

Độ trễ
79
dtrans
: trễ truyền tin:
- L: kích thước dữ liệu (bits)
- R: băng thông (bps)
- dtrans
= L/R
dprop
: trễ lan truyền (truyền dẫn)
- d: độ dài đường truyền
- s: tốc độ lan truyền tín hiệu (~2x10^8 m/sec)
- dprop
= d/s
lan truyền
xử lý tại nút
đợi trong hàng đợi
dnodal
= dproc
+ dqueue
+ dtrans
+ dprop
A
B
truyền tin
Trễ trên thiết bị đầu cuối
Trễ trên thiết bị trung gian
Trễ truyền tin
Trễ lan truyền


![cn-lec-ch01 trang 79](../assets/cn-lec-ch01/p0079.webp)


## Trang 80 — Độ trễ (tiếp)
<a id="p80"></a>

Độ trễ (tiếp)
80
dproc
: trễ xử lý
- Kiểm tra lỗi bit
- Xác định liên kết ra
- Thường < μsec
A
B
lan truyền
truyền tin
xử lý tại nút
đợi trong hàng đợi
dnodal
= dproc
+ dqueue
+ dtrans
+ dprop
dqueue
: trễ hàng đợi
- Phụ thuộc vào số lượng
dữ liệu trong hàng đợi
Trễ trên thiết bị đầu cuối
Trễ trên thiết bị trung gian
Trễ truyền tin
Trễ lan truyền


![cn-lec-ch01 trang 80](../assets/cn-lec-ch01/p0080.webp)


## Trang 81 — Trễ hàng đợi
<a id="p81"></a>

Trễ hàng đợi
81
- R: băng thông (bps)
- L: kích thước gói tin (bits)
- a: tốc độ đến của gói tin
- La/R ~ 0: trễ hàng đợi nhỏ
- La/R → 1: trễ hàng đợi lớn
- La/R > 1 : trễ vô cùng (mất gói tin)
Trễ trung bình trong
hàng đợi
R
La/R -> 1
a
a
L
La/R ~ 0


![cn-lec-ch01 trang 81](../assets/cn-lec-ch01/p0081.webp)


## Trang 82 — Ví dụ
<a id="p82"></a>

Ví dụ
- Khoảng cách giữa 2 nút A, B là 1000 km → tổng độ dài các kết nối mạng giữa A và B
- Tốc độ truyền tin trung bình là10 Mbps
- Trung bình, mạng chuyển tiếp được 10^7 gói tin trong mỗi giây. Trễ hàng đợi là không đáng kể.
- Tính thời gian A hoàn thành truyền 1 gói tin có kích thước
1000 byte tới B.
dtrans
= L/R = (1000 x 8)/(10 x 10^6) = 8 x 10^(-4) = 0.8 ms dprop
= d/s = (1000 x 1000)/(2 x 10^8) = 5 x 10^(-3) = 5 ms dproc
+ dqueue
= 1/10^7 = 10^(-4) ms = 0.0001 ms
d = 0.8 + 5 + 0.0001 = 5.8001 (ms)
82


![cn-lec-ch01 trang 82](../assets/cn-lec-ch01/p0082.webp)


## Trang 83 — Round Trip Time
<a id="p83"></a>

Round Trip Time
- RTT: Trễ khứ hồi (2 chiều) = t3
- t0
83
A B
t = t0
t = t1
• Trễ 1 chiều: t1
- t0
t = t2
B xử lý
dữ liệu
t = t3


![cn-lec-ch01 trang 83](../assets/cn-lec-ch01/p0083.webp)


## Trang 84 — MTU
<a id="p84"></a>

MTU
- Maximum Transmission Unit: Kích thước tối đa của gói tin có thể truyền trên đường truyền.
- Lý do: Giới hạn kỹ thuật của công nghệ và thiết bị truyền dẫn.
- Ví dụ: Mạng Ethernet có MTU = 1526 byte
- MTU không quá nhỏ làm giảm hiệu suất truyền
- length(packet) = length(header) + length(payload) ≤ MTU
- Kích thước header: length(header) là hằng số
→ MTU càng nhỏ thì payload càng mang được ít dữ liệu
84
H =
*(công thức chép lại từ ảnh trang)*
$H=\dfrac{length(payload)}{length(header)+length(payload)}$


![cn-lec-ch01 trang 84](../assets/cn-lec-ch01/p0084.webp)


## Trang 85
<a id="p85"></a>

3. Kiến trúc phân tầng
Xây dựng hệ thống như thế nào?


![cn-lec-ch01 trang 85](../assets/cn-lec-ch01/p0085.webp)


## Trang 86 — Nguyên tắc “chia để trị”
<a id="p86"></a>

Nguyên tắc “chia để trị”
- Xác định các nhiệm vụ cần thực hiện
- Tổ chức, điều phối thứ tự thực hiện các nhiệm vụ
- Phân định ai làm nhiệm vụ gì
- Ví dụ: Giám đốc công ty A & Giám đốc công ty B trao đổi thương thuyết hợp đồng
- Giám đốc A: chỉnh nội dung hợp đồng & chuyển thư ký
- Thư ký:
- Format hợp đồng, cho vào bì thư, điền tên & địa chỉ công ty B
- Đem đến bưu điện VNPT
- Bưu điện VNPT:
- Đóng gói bưu kiện
- Ghi địa chỉ bưu cục nhận
- Chuyển bưu kiện lên xe thư
- Đưa bưu kiện đến bưu cục nhận
86


![cn-lec-ch01 trang 86](../assets/cn-lec-ch01/p0086.webp)


## Trang 87 — Bức thư được gửi và nhận như thế nào?
<a id="p87"></a>

Bức thư được gửi và nhận như thế nào?
- Các bộ phận đồng cấp: Phương tiện và cách thức trao đổi thông tin giống nhau
87
Giám đốc
Thư ký
VNPT
Giám đốc
Thư ký
VNPT
Thương thảo hợp đồng
Phong thư
Bưu kiện
Ngôn ngữ tự nhiên
Địa chỉ
Mã bưu cục
Công ty A Công ty B


![cn-lec-ch01 trang 87](../assets/cn-lec-ch01/p0087.webp)


## Trang 88 — Trao đổi thông tin giữa các nút mạng
<a id="p88"></a>

Trao đổi thông tin giữa các nút mạng
- Dữ liệu được tổ chức như thế nào?
- Định danh – đánh địa chỉ: Phân biệt các máy với nhau trên mạng?
- Tìm đường đi cho dữ liệu qua hệ thống mạng như thế nào?
- Làm thế nào để phát hiện lỗi dữ liệu (và sửa)?
- Làm thế nào để dữ liệu gửi đi không làm quá tải đường truyền, quá tải máy nhận?
- Làm thế nào để chuyển dữ liệu thành tín hiệu?
- Làm thế nào để biết dữ liệu đã tới đích?...
→ Phân chia nhiệm vụ cho các thành phần, tổ chức các thành phần thành các tầng (layer)
88


![cn-lec-ch01 trang 88](../assets/cn-lec-ch01/p0088.webp)


## Trang 89 — Phân tầng
<a id="p89"></a>

Phân tầng
- Mỗi tầng:
- Có thể có một hoặc nhiều chức năng
- Triển khai dịch vụ để thực hiện các chức năng
- Cung cấp dịch vụ cho tầng trên
- Sử dụng dịch vụ tầng dưới
- Độc lập với các tầng còn lại
- Mỗi dịch vụ có thể có một hoặc nhiều cách triển khai khác nhau, cho phép tầng trên lựa chọn dịch vụ phù hợp
- Lợi ích:
- Dễ dàng thiết kế, triển khai
- Dễ dàng tái sử dụng
- Dễ dàng nâng cấp
89
Không phân tầng Phân tầng


![cn-lec-ch01 trang 89](../assets/cn-lec-ch01/p0089.webp)


## Trang 90 — Điểm truy cập dịch vụ
<a id="p90"></a>

Điểm truy cập dịch vụ
- Service Access Point: là một khái niệm trừu tượng, tại đó tầng trên sử dụng dịch vụ tầng dưới cung cấp
- Tầng trên chỉ cần quan tâm cách sử dụng dịch vụ tầng dưới
- ...không quan tâm tới cách thức thực hiện
- Quan điểm lập trình: cung cấp API (Application Programming
Interface)
- Tên hàm và các thức truyền đối số không đổi
- Nội dung hàm có thể thay đổi
90
function doMyWork(){
//do anything
lowerService(parameters);
//do anything
}


![cn-lec-ch01 trang 90](../assets/cn-lec-ch01/p0090.webp)


## Trang 91 — 3.1. Truyền thông trong
<a id="p91"></a>

3.1. Truyền thông trong
kiến trúc phân tầng


![cn-lec-ch01 trang 91](../assets/cn-lec-ch01/p0091.webp)


## Trang 92 — Truyền thông trong kiến trúc phân tầng
<a id="p92"></a>

Truyền thông trong kiến trúc phân tầng
- Các nguyên lý chung:
- Tầng trên sử dụng dịch vụ tầng dưới
- Các tầng ngang hàng sử dụng chung “ngôn ngữ” và phương tiện trao đổi dữ liệu
- Dữ liệu được xử lý tại mỗi tầng như thế nào?
- Chia thành các đơn vị dữ liệu giao thức - PDU (Protocol Data
Unit) gồm có
- Header: chứa địa chỉ, thông tin khác để hệ thống mạng xử lý
- Payload: dữ liệu cần truyền tải
- Chức năng mỗi tầng khác nhau, cách thức xử lý dữ liệu khác nhau → cần phối hợp chức năng giữa các tầng trong quá trình truyền tải
92


![cn-lec-ch01 trang 92](../assets/cn-lec-ch01/p0092.webp)


## Trang 93 — Truyền thông trong kiến trúc phân tầng
<a id="p93"></a>

Truyền thông trong kiến trúc phân tầng
- Bên gửi: thêm tiêu đề chứa thông tin phục vụ cho việc xử lý dữ liệu tại tầng tương ứng và chuyển cho tầng dưới (Đóng gói dữ liệu –
Encapsulation)
- Bên nhận: xử lý dữ liệu theo thông tin trong phần tiêu đề, tách tiêu đề và chuyển dữ liệu cho tầng trên
93
Tầng N
Tầng (N-1)
Tầng 2
Tầng1
Tầng N
Tầng (N-1)
Tầng 2
Tầng1
PDUN
HN-1
H2
...
...
H1
...
...
PDUN
HN-1
H2
...
...
H1
Gửi Nhận


![cn-lec-ch01 trang 93](../assets/cn-lec-ch01/p0093.webp)


## Trang 94 — Truyền thông trong kiến trúc phân tầng
<a id="p94"></a>

Truyền thông trong kiến trúc phân tầng
94
Tầng 4
Tầng 3
Tầng 2
Tầng1
Tầng 4
Tầng 3
Tầng 2
Tầng1
Gửi Nhận
SAP
sap3.send3(pdu4)
send3(data){
pdu3 = encapsulation3(data)
sap2.send2(pdu3)
}
send2(data){
pdu2 = encapsulation2(data)
sap1.send1(pdu2)
}
pdu4 = sap3.recv3()
recv3(){
pdu3 = sap2.recv2();
pdu 4 = decapsulation(pdu3);
return pdu4
}
recv2(){
pdu2 = sap1.recv1();
decapsulation(pdu2);
return pdu3
}


![cn-lec-ch01 trang 94](../assets/cn-lec-ch01/p0094.webp)


## Trang 95 — Truyền thông trong kiến trúc phân tầng (tiếp)
<a id="p95"></a>

Truyền thông trong kiến trúc phân tầng (tiếp)
- Nhận xét:
- PDU tại các tầng đồng cấp của hai bên giống nhau → truyền thông giữa các tầng ngang hàng (truyền thông logic)
- Phía nhận phải hiểu nội dung PDU của phía gửi
- Phía nhận xử lý PDU nhận được với các tham số là thông tin trong tiêu đề mà phía gửi đã thiết lập
- Phía nhận trả lời/không trả lời cho phía gửi
- Các PDU phải truyền đúng theo thứ tự
→ cần có bộ quy tắc cho hai bên
95
Là tập hợp các quy tắc quy định khuôn dạng, ngữ nghĩa, thứ tự các thông điệp được gửi và nhận giữa các nút mạng và các hành vi khi trao đổi các thông điệp đó
Giao thức (Network protocol)


![cn-lec-ch01 trang 95](../assets/cn-lec-ch01/p0095.webp)


## Trang 96 — Chồng giao thức (Protocol stack)
<a id="p96"></a>

Chồng giao thức (Protocol stack)
- Các chức năng được phân chia cho
các tầng
- Mỗi tầng có nhiều cách thức để thực
hiện các chức năng → sinh ra các
giao thức khác nhau
→chồng giao thức: ngăn xếp các giao
thức truyền thông trên kiến trúc phân
tầng
→Giao thức mỗi tầng bao gồm:
- Gọi dịch vụ nào của giao thức tầng dưới
- Và cung cấp dịch vụ cho giao thức tầng trên như thế nào
96
Các giao thức tầng
N
Các giao thức tầng
N-1
Các giao thức tầng
2
Các giao thức tầng
1
...


![cn-lec-ch01 trang 96](../assets/cn-lec-ch01/p0096.webp)


## Trang 97 — Truyền thông trong kiến trúc phân tầng (tiếp)
<a id="p97"></a>

Truyền thông trong kiến trúc phân tầng (tiếp)
- Các tầng đồng cấp ở mỗi bên sử dụng chung giao thức để điều khiển quá trình truyền thông logic giữa chúng
- 2 cách thức để giao thức điều khiển truyền thông logic giữa các tầng đồng cấp: hướng liên kết hoặc hướng không liên kết
97
Tầng N
Tầng (N-1)
Tầng 2
Tầng 1
Tầng N
Tầng (N-1)
Tầng 2
Tầng 1
...
...
Giao thức PN
Giao thức PN-1
Giao thức P2
Giao thức P1


![cn-lec-ch01 trang 97](../assets/cn-lec-ch01/p0097.webp)


## Trang 98 — Truyền thông hướng liên kết vs Truyền thông hướng không liên kết
<a id="p98"></a>

Truyền thông hướng liên kết vs
Truyền thông hướng không liên kết
- Truyền thông hướng liên kết (connection oriented):
- Dữ liệu được truyền qua một liên kết đã được thiết lập
- Ba giai đoạn: Thiết lập liên kết, Truyền dữ liệu, Hủy liên kết
- Tin cậy
- Truyền thông hướng không liên kết (conectionless)
- Không thiết lập liên kết, chỉ có giai đoạn truyền dữ liệu
- Không tin cậy
- “Best effort”: truyền ngay với khả năng tối đa
98


![cn-lec-ch01 trang 98](../assets/cn-lec-ch01/p0098.webp)


## Trang 99 — 3.2. Mô hình OSI và mô
<a id="p99"></a>

3.2. Mô hình OSI và mô
hình TCP/IP
Kiến trúc phân tầng trên thực tế (Bao nhiêu tầng? Chức năng cụ thể?...)
Kiến trúc phân tầng triển khai trên các nút mạng như thế nào?


![cn-lec-ch01 trang 99](../assets/cn-lec-ch01/p0099.webp)


## Trang 100 — Mô hình OSI/ISO
<a id="p100"></a>

Mô hình OSI/ISO
- Tầng Ứng dụng (Application): cung cấp các ứng dụng trên mạng (web, email, truyền file…)
- Tầng Trình diễn (Presentation): biểu diễn dữ liệu của ứng dụng, e.g., mã hóa, nén, chuyển đổi…
- Tầng Phiên(Session): quản lý phiên làm việc, đồng bộ hóa phiên, khôi phục quá trình trao đổi dữ liệu
- Tầng Giao vận (Transport): Xử lý việc truyền-nhận dữ liệu cho các ứng dụng chạy trên nút mạng đầu- cuối
- Tầng Mạng (Network): Chọn đường (định tuyến), chuyển tiếp gói tin từ nguồn đến đích
- Tầng Liên kết dữ liệu (Data link): Truyền dữ liệu trên các liên kết vật lý giữa các nút mạng kế tiếp nhau
- Tầng Vật lý (Physical): Chuyển dữ liệu (bit) thành tín hiệu và truyền
100
Application
Presentation
Session
Transport
Network
Data link
Physical


![cn-lec-ch01 trang 100](../assets/cn-lec-ch01/p0100.webp)


## Trang 101 — Mô hình OSI và TCP/IP
<a id="p101"></a>

Session layer
Transport layer
Application layer
Presentation layer
Network layer
Datalink layer
Physical layer
Mô hình OSI và TCP/IP
101
Trong mô hình TCP/IP (Internet), chức năng 3 tầng trên được phân định cho một tầng duy nhất
Transport layer
Application
HTTP, FTP, SMTP…
Network layer
Datalink layer
Physical layer


![cn-lec-ch01 trang 101](../assets/cn-lec-ch01/p0101.webp)


## Trang 102 — Mô hình OSI và TCP/IP (tiếp)
<a id="p102"></a>

Mô hình OSI và TCP/IP (tiếp)
- Mô hình OSI:
- Mô hình tham chiếu chức năng: Các mô hình khác phải tham chiếu từ mô hình OSI
- Cung cấp đầy đủ các chức năng mô hình OSI đã chỉ ra
- Đảm bảo thứ tự các tầng chức năng
- Có ý nghĩa lớn về mặt cơ sở lý thuyết
- Không sử dụng trên thực tế
- Mô hình TCP/IP: mô hình Internet
- Sử dụng trên hầu hết các hệ thống mạng
102


![cn-lec-ch01 trang 102](../assets/cn-lec-ch01/p0102.webp)


## Trang 103 — Triển khai kiến trúc phân tầng
<a id="p103"></a>

Triển khai kiến trúc phân tầng
- Nút mạng đầu cuối (end-system): PC, server, smartphone...
- Nút mạng trung gian: các thiết bị mạng chuyển tiếp dữ liệu (Hub, Switch, Router)
103
Transport
Network
Datalink
Physical
Application
Nút mạng
đầu cuối
Nút mạng
trung gian
Nút mạng
đầu cuối
Transport
Network
Datalink
Physical
Application
Network
Datalink
Physical
Datalink
Physical
Datalink
Physical


![cn-lec-ch01 trang 103](../assets/cn-lec-ch01/p0103.webp)


## Trang 104 — Triển khai kiến trúc phân tầng
<a id="p104"></a>

Triển khai kiến trúc phân tầng
Nút mạng đầu cuối (server,
PC, smartphone...)
Ứng dụng mạng cung cấp dịch
vụ cho người dùng
Điều khiển truyền dữ liệu giữa
các ứng dụng
Chọn đường, chuyển tiếp dữ liệu
Điều khiển truyền dữ liệu trên
các liên kết vật lý
Chuyển dữ liệu thành tín hiệu và
truyền đi
104
PC
Server


![cn-lec-ch01 trang 104](../assets/cn-lec-ch01/p0104.webp)


## Trang 105 — Triển khai kiến trúc phân tầng
<a id="p105"></a>

Triển khai kiến trúc phân tầng
Nút mạng trung gian: Bộ định tuyến
Ứng dụng mạng cung cấp dịch
vụ cho người dùng
Điều khiển truyền dữ liệu giữa
các ứng dụng
Chọn đường, chuyển tiếp dữ liệu
Điều khiển truyền dữ liệu trên
các liên kết vật lý
Chuyển dữ liệu thành tín hiệu và
truyền đi
105
PC
Server


![cn-lec-ch01 trang 105](../assets/cn-lec-ch01/p0105.webp)


## Trang 106 — Chồng giao thức TCP/IP
<a id="p106"></a>

Chồng giao thức TCP/IP
106
DNS SMTP
DHCP HTTP
SNMP FTP
UDP TCP
IP
Ethernet FDDI PPP DSL ARP
Copper Optical Radio PSTN
...
...
...
ICMP RIP OSPF
Aplication
Transport
Network
Data link
Physical
...
Sử dụng một giao thức liên mạng duy nhất là IP


![cn-lec-ch01 trang 106](../assets/cn-lec-ch01/p0106.webp)


## Trang 107 — Chồng giao thức TCP/IP
<a id="p107"></a>

Chồng giao thức TCP/IP
- Dạng “đồng hồ cát”: sử dụng duy nhất một giao thức liên mạng (IP – Internet Protocol) tại tầng mạng:
- Cho phép một hệ thống mạng mới sử dụng công nghệ truyền dẫn bất kỳ kết nối với hệ thống mạng hiện tại
- Tách rời phát triển ứng dụng ở tầng cao với công nghệ truyền dẫn các tầng thấp
- IP-based application: Ứng dụng trên nền tảng IP (VoIP...)
- Hỗ trợ thay đổi song song các công nghệ ở trên và dưới IP
- Tuy nhiên, rất khó để nâng cấp bản thân giao thức IP (vấn đề chuyển đổi IPv4 sang IPv6)
107


![cn-lec-ch01 trang 107](../assets/cn-lec-ch01/p0107.webp)


## Trang 108 — Cài đặt TCP/IP trên hệ thống mạng
<a id="p108"></a>

Cài đặt TCP/IP trên hệ thống mạng
108
- Trên các hệ thống đầu cuối
- Khác nhau trên các ứng dụng
khác nhau
- Như nhau trên mọi nút
- Trên mọi nút
- Khác nhau trên các liên kết
khác nhau
IP


![cn-lec-ch01 trang 108](../assets/cn-lec-ch01/p0108.webp)


## Trang 109 — Đóng gói trên chồng giao thức TCP/IP
<a id="p109"></a>

CAT5
WDM
Nút mạng
đầu cuối
Nút mạng
đầu cuối
Các nút mạng trung gian
CAT5
Ethernet/10M
IP
TCP
FTP
Ethernet/100M
IP
TCP
FTP
WDM
10M
IP
10G
CAT5
10G
IP
CAT5
Dữ liệu - payload
Đóng gói trên chồng giao thức TCP/IP
109
100M
CAT5: https://en.wikipedia.org/wiki/Category_5_cable
WDM: https://en.wikipedia.org/wiki/Wavelength-division_multiplexing


![cn-lec-ch01 trang 109](../assets/cn-lec-ch01/p0109.webp)


## Trang 110 — Đóng gói trên chồng giao thức TCP/IP
<a id="p110"></a>

CAT5
WDM
CAT5
Ethernet/10M
IP
TCP
FTP
Ethernet/100M
IP
TCP
FTP
WDM
10M
IP
10G
CAT5
10G
IP
CAT5
TCP header Dữ liệu - payload
100M
Nút mạng
đầu cuối
Nút mạng
đầu cuối
Các nút mạng trung gian
110
Đóng gói trên chồng giao thức TCP/IP


![cn-lec-ch01 trang 110](../assets/cn-lec-ch01/p0110.webp)


## Trang 111 — Đóng gói trên chồng giao thức TCP/IP
<a id="p111"></a>

CAT5
WDM
CAT5
Ethernet/10M
IP
TCP
FTP
Ethernet/100M
IP
TCP
FTP
WDM
10M
IP
10G
CAT5
10G
IP
CAT5
IP header TCP header Dữ liệu - payload
100M
Nút mạng
đầu cuối
Nút mạng
đầu cuối
Các nút mạng trung gian
111
Đóng gói trên chồng giao thức TCP/IP


![cn-lec-ch01 trang 111](../assets/cn-lec-ch01/p0111.webp)


## Trang 112 — Đóng gói trên chồng giao thức TCP/IP
<a id="p112"></a>

CAT5
WDM
CAT5
Ethernet/10M
IP
TCP
FTP
Ethernet/100M
IP
TCP
FTP
WDM
10M
IP
10G
CAT5
10G
IP
CAT5
IP header TCP header Dữ liệu - payload
Ethernet header
100M
Nút mạng
đầu cuối
Nút mạng
đầu cuối
Các nút mạng trung gian
112
Đóng gói trên chồng giao thức TCP/IP


![cn-lec-ch01 trang 112](../assets/cn-lec-ch01/p0112.webp)


## Trang 113 — Đóng gói trên chồng giao thức TCP/IP
<a id="p113"></a>

CAT5
WDM
CAT5
Ethernet/10M
IP
TCP
FTP
Ethernet/100M
IP
TCP
FTP
WDM
10M
IP
10G
CAT5
10G
IP
CAT5
IP header TCP header Dữ liệu - payload
100M
Nút mạng
đầu cuối
Nút mạng
đầu cuối
Các nút mạng trung gian
113
Đóng gói trên chồng giao thức TCP/IP


![cn-lec-ch01 trang 113](../assets/cn-lec-ch01/p0113.webp)


## Trang 114 — Đóng gói trên chồng giao thức TCP/IP
<a id="p114"></a>

CAT5
WDM
CAT5
Ethernet/10M
IP
TCP
FTP
Ethernet/100M
IP
TCP
FTP
WDM
10M
IP
10G
CAT5
10G
IP
CAT5
IP header TCP header Dữ liệu - payload
WDM header
100M
Nút mạng
đầu cuối
Nút mạng
đầu cuối
Các nút mạng trung gian
114
Đóng gói trên chồng giao thức TCP/IP


![cn-lec-ch01 trang 114](../assets/cn-lec-ch01/p0114.webp)


## Trang 115 — Đóng gói trên chồng giao thức TCP/IP
<a id="p115"></a>

CAT5
WDM
CAT5
Ethernet/10M
IP
TCP
FTP
Ethernet/100M
IP
TCP
FTP
WDM
10M
IP
10G
CAT5
10G
IP
CAT5
IP header TCP header Dữ liệu - payload
100M
Nút mạng
đầu cuối
Nút mạng
đầu cuối
Các nút mạng trung gian
115
Đóng gói trên chồng giao thức TCP/IP


![cn-lec-ch01 trang 115](../assets/cn-lec-ch01/p0115.webp)


## Trang 116 — Đóng gói trên chồng giao thức TCP/IP
<a id="p116"></a>

CAT5
WDM
CAT5
Ethernet/10M
IP
TCP
FTP
Ethernet/100M
IP
TCP
FTP
WDM
10M
IP
10G
CAT5
10G
IP
CAT5
IP header TCP header Dữ liệu - payload
Ethernet header
Nút mạng
đầu cuối
Nút mạng
đầu cuối
Các nút mạng trung gian
116
Đóng gói trên chồng giao thức TCP/IP


![cn-lec-ch01 trang 116](../assets/cn-lec-ch01/p0116.webp)


## Trang 117 — Đóng gói trên chồng giao thức TCP/IP
<a id="p117"></a>

CAT5
WDM
CAT5
Ethernet/10M
IP
TCP
FTP
Ethernet/100M
IP
TCP
FTP
WDM
10M
IP
10G
CAT5
10G
IP
CAT5
IP header TCP header Dữ liệu - payload
100M
Nút mạng
đầu cuối
Nút mạng
đầu cuối
Các nút mạng trung gian
117
Đóng gói trên chồng giao thức TCP/IP


![cn-lec-ch01 trang 117](../assets/cn-lec-ch01/p0117.webp)


## Trang 118 — Đóng gói trên chồng giao thức TCP/IP
<a id="p118"></a>

CAT5
WDM
CAT5
Ethernet/10M
IP
TCP
FTP
Ethernet/100M
IP
TCP
FTP
WDM
10M
IP
10G
CAT5
10G
IP
CAT5
TCP header Dữ liệu - payload
100M
Nút mạng
đầu cuối
Nút mạng
đầu cuối
Các nút mạng trung gian
118
Đóng gói trên chồng giao thức TCP/IP


![cn-lec-ch01 trang 118](../assets/cn-lec-ch01/p0118.webp)


## Trang 119 — Đóng gói trên chồng giao thức TCP/IP
<a id="p119"></a>

CAT5
WDM
CAT5
Ethernet/10M
IP
TCP
FTP
Ethernet/100M
IP
TCP
FTP
WDM
10M
IP
10G
CAT5
10G
IP
CAT5
Dữ liệu - payload
100M
Nút mạng
đầu cuối
Nút mạng
đầu cuối
Các nút mạng trung gian
119
Đóng gói trên chồng giao thức TCP/IP


![cn-lec-ch01 trang 119](../assets/cn-lec-ch01/p0119.webp)


## Trang 120
<a id="p120"></a>

3.3. Định danh trong TCP/IP
Tên miền
Số hiệu cổng
Địa chỉ IP
Địa chỉ MAC


![cn-lec-ch01 trang 120](../assets/cn-lec-ch01/p0120.webp)


## Trang 121 — Định danh
<a id="p121"></a>

Định danh
- Giá trị cho phép xác định một người hay một đối tượng
- Tên
- Bui Trong Tung
- Địa chỉ
- 1 Dai Co Viet, Hai Ba Trung, Ha Noi
- Số điện thoại
- 8680896
- Email
- [email đã ẩn]
121


![cn-lec-ch01 trang 121](../assets/cn-lec-ch01/p0121.webp)


## Trang 122 — Định danh và cây phân cấp
<a id="p122"></a>

Định danh và cây phân cấp
• Các định danh xác định địa chỉ có tính phân cấp
• Cho phép quản lý một các logic và hiệu quả một không gian địa chỉ khổng lồ
• Tính mở rộng
• Ví dụ về tính phân cấp
• Địa chỉ
• 1 Dai Co Viet, Hai Ba Trung, Ha Noi
• Số điện thoại
• +84-(4) 868-08-96
122
Hanoi
Dai Co Viet
Hai Ba Trung
So 1


![cn-lec-ch01 trang 122](../assets/cn-lec-ch01/p0122.webp)


## Trang 123 — Định danh trên kiến trúc phân tầng
<a id="p123"></a>

Định danh trên kiến trúc phân tầng
- Định danh trong hệ thống mạng máy tính: gán cho mỗi đối tượng (dịch vụ, máy trạm, thiết bị mạng) một giá trị riêng.
- Tại sao phải định danh?
- Phân biệt các đối tượng trong hệ thống
- Xác định dữ liệu xuất phát từ đâu
- Xác định dữ liệu đi đến đâu
- Mỗi tầng có nhiệm vụ khác nhau để điều khiển việc truyền thông tin giữa những đối tượng khác nhau → mỗi tầng có cơ chế định danh khác nhau
- Cùng một đối tượng có thể mang nhiều định danh → có thể cần cơ chế “phân giải” để tìm kiếm một định danh của đối tượng trên tầng này khi biết định danh của đối tượng đó ở tầng khác
123


![cn-lec-ch01 trang 123](../assets/cn-lec-ch01/p0123.webp)


## Trang 124 — Định danh trên TCP/IP
<a id="p124"></a>

Định danh trên TCP/IP
124
application
TCP/UDP
IP
data link
physical
Physical address / MAC address
e.g. 00:11:24:79:8e:82
IP address, e.g. 203.12.15.165
Domain name (Tên miền)
Port number (Số hiệu cổng ƯD)
Tín hiệu vật lý luôn truyền broadcast trên đường truyền, không thể áp dụng định danh


![cn-lec-ch01 trang 124](../assets/cn-lec-ch01/p0124.webp)


## Trang 125 — Tên miền (Domain name)
<a id="p125"></a>

Tên miền (Domain name)
- Định danh sử dụng trên tầng ứng dụng
- Là một chuỗi ký tự gợi nhớ
- Do người dùng sử dụng khi truy cập dịch vụ trên tầng ứng dụng
- Không có ý nghĩa khi truyền dữ liệu giữa các nút mạng
- Phân cấp
- Ví dụ: soict.hust.edu.vn
125


![cn-lec-ch01 trang 125](../assets/cn-lec-ch01/p0125.webp)


## Trang 126 — Số hiệu cổng ứng dụng
<a id="p126"></a>

Số hiệu cổng ứng dụng
- Định danh sử dụng trên tầng giao vận
- 16 bit
- Một chỉ số phụ, dùng kèm theo địa chỉ IP
- Các ứng dụng được dịnh danh bởi một địa chỉ IP và một số hiệu cổng
- Tương tự như số phòng trong một tòa nhà
- Địa chỉ nhà : Nhà C1, 1 Dai Co Viet, Ha Noi => Địa chỉ IP
- Phòng số 325 => Số hiệu cổng
- E.g. HTTP cổng 80, FTP cổng 20, 21 …
126


![cn-lec-ch01 trang 126](../assets/cn-lec-ch01/p0126.webp)


## Trang 127 — Địa chỉ IP
<a id="p127"></a>

Địa chỉ IP
- Định danh dùng trên tầng mạng
- Dùng trong giao thức IP - Internet Protocol (tầng mạng)
- Giá trị phụ thuộc từng mạng, mỗi card mạng được gán một địa chỉ IP
- Sử dụng để đinh danh một máy tính trong một mạng
IP, ví dụ:
- Địa chỉ IPv4: 133.113.215.10
- Địa chỉ IPv6: 2001:200:0:8803::53 (ipv6)
127


![cn-lec-ch01 trang 127](../assets/cn-lec-ch01/p0127.webp)


## Trang 128 — Địa chỉ dùng trên tầng liên kết dữ liệu
<a id="p128"></a>

Địa chỉ dùng trên tầng liên kết dữ liệu
- Kích thước: 48 bit
- Địa chỉ vật lý / địa chỉ MAC
- Sử dụng trong tầng liên kết dữ liệu
- Cố định trên card mạng NIC ( Network Interface Card)
- Sử dụng để định danh máy tính trong mạng cục bộ
128
00:11:24:79:8e:82
00000000 00010001 00100100 01111001 10001110 10000010
HEX
OUI Gán bới nhà sản xuất
OUI (Organizationally Unique Identifier): Mã nhà sản xuất
Mỗi nhà sản xuất có các giá trị OUI riêng
Mỗi nhà sản xuất có thể có nhiều OUI
BIN


![cn-lec-ch01 trang 128](../assets/cn-lec-ch01/p0128.webp)


## Trang 129
<a id="p129"></a>

Tổng kết về kiến trúc phân tầng


![cn-lec-ch01 trang 129](../assets/cn-lec-ch01/p0129.webp)


## Trang 130 — Khả năng cộng tác
<a id="p130"></a>

Khả năng cộng tác
- Rất nhiều công nghệ được triển khai theo nhiều cách rất khác nhau trên các nút mạng:
- Phần cứng của những NSX khác nhau: IBM, Dell, Fujitsu, Apple...
- HĐH khác nhau: Linux, Windows, MacOS, Android, iOS...
- Người dùng sử dụng các ứng dụng khác nhau: Firefox, Chrome, Cốc
Cốc...
- Thiết bị mạng của những NSX khác nhau: Cisco, TP-Link...
- Và luôn luôn thay đổi
- Phew!
130
Nhưng tất cả đều có thể nói chuyện với nhau vì chúng sử dụng chung giao thức


![cn-lec-ch01 trang 130](../assets/cn-lec-ch01/p0130.webp)


## Trang 131 — Trừu tượng và tái sử dụng
<a id="p131"></a>

Trừu tượng và tái sử dụng
- Mỗi tầng có nhiều lựa chọn giao thức để sử dụng:
- Tầng vật lý: cáp quang, ADSL, 3G, LTE...
- Tầng liên kết dữ liệu: Ethernet, Token Ring, SONET, FDDI...
- Giao vận: TCP, UDP
- Nhưng ở góc nhìn của tầng ứng dụng: Mozilla (và tất cả
NSX khác) không phải viết trình duyệt Firefox (và tất cả ứng dụng khác) với 1 phiên bản cho mạng LAN, 1 cho mạng cáp quang, 1 cho mạng WiFi... ☺
- Các giao thức cung cấp API chuẩn để phát triển ứng dụng
- Các tầng thấp “trong suốt” với tầng ứng dụng
131


![cn-lec-ch01 trang 131](../assets/cn-lec-ch01/p0131.webp)


## Trang 132 — Trong suốt
<a id="p132"></a>

Trong suốt
- Công nghệ trên mỗi tầng thực hiện các phương thức truyền thông khác nhau
- Thay thế công nghệ ở các tầng có thể thực hiện song song
- Miễn là giữ nguyên điểm truy cập dịch vụ SAP
- Thay thế công nghệ ở một tầng không ảnh hưởng đến các tầng khác
132


![cn-lec-ch01 trang 132](../assets/cn-lec-ch01/p0132.webp)


## Trang 133 — Hạn chế
<a id="p133"></a>

Hạn chế
- Một số thông tin ở tầng dưới bị “ẩn” (do tính trong suốt) đối với tầng trên có thế làm giảm hiệu năng hoạt động của tầng trên (và do đó làm giảm hiệu năng hoạt động của mạng)
- Ví dụ: TCP phải kiểm soát tắc nghẽn trên đường truyền
- Phần tiêu đề có kích thước đáng kể trong gói tin
- Một số công nghệ tầng dưới có thể làm giao thức tầng trên thực hiện khó khăn hơn:
- Ví dụ: TCP trên mạng không dây
- TCP/IP không có các cơ chế an toàn bảo mật thông tin
133


![cn-lec-ch01 trang 133](../assets/cn-lec-ch01/p0133.webp)


## Trang 134 — Tài liệu tham khảo
<a id="p134"></a>

Tài liệu tham khảo
- “Computer Networking: A Top Down Approach”, J.Kurose
- “Computer Networks”, A.Tanenbaum
- “Data and Computer Communications”, W.Stallings
134


![cn-lec-ch01 trang 134](../assets/cn-lec-ch01/p0134.webp)
