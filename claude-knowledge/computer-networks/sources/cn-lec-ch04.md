# asset-v1_SoICT+IT3080+TungBT+type@asset+block@IT3080_Chap04.pdf

- doc_id: `cn-lec-ch04`
- nguồn: `computer-networks/lectures/asset-v1_SoICT+IT3080+TungBT+type@asset+block@IT3080_Chap04.pdf`
- loại: slides
- số trang: 159
- origin: extracted (tự động, nguyên văn)


## Trang 1 — Chương 4.
<a id="p1"></a>

Chương 4.
Tầng liên mạng
1


![cn-lec-ch04 trang 1](../assets/cn-lec-ch04/p0001.webp)


## Trang 2
<a id="p2"></a>

1. Tổng quan về tầng liên mạng
2


![cn-lec-ch04 trang 2](../assets/cn-lec-ch04/p0002.webp)


## Trang 3 — Tầng liên mạng trên kiến trúc TCP/IP
<a id="p3"></a>

Tầng liên mạng trên kiến trúc TCP/IP
3
Application
(HTTP, Mail, …)
Datalink
(Ethernet, ADSL…)
Physical
(bits…)
Hỗ trợ các ứng dụng trên mạng
Điều khiển truyền dữ liệu giữa các tiến trình của tầng ứng dụng
Điều khiển truyền dữ liệu sang mạng khác
Hỗ trợ việc truyền thông cho các thành
phần kế tiếp trên cùng 1 mạng
Truyền và nhận dòng bit trên đường
truyền vật lý
Transport
(UDP, TCP …)
Network
(IP, ICMP…)


![cn-lec-ch04 trang 3](../assets/cn-lec-ch04/p0003.webp)


## Trang 4 — Tầng mạng
<a id="p4"></a>

Tầng mạng
- Truyền dữ liệu từ host-host
- Cài đặt trên mọi hệ thống
cuối và bộ định tuyến
- Đơn vị truyền: datagram
- Bên gửi: nhận dữ liệu từ tầng
giao vận, đóng gói
- Bên nhận: mở gói, chuyển
phần dữ liệu trong payload
cho tầng giao vận
- Bộ định tuyến(router): định
tuyến và chuyển tiếp gói tin
4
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
physical network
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
Hình ảnh từ: “Computer Networking: A Top Down
Approach”, Jim Kurose


![cn-lec-ch04 trang 4](../assets/cn-lec-ch04/p0004.webp)


## Trang 5 — Chức năng chính
<a id="p5"></a>

Chức năng chính
- Định tuyến (Routing): Tìm tuyến đường để gửi dữ liệu từ nguồn tới đích
- Chuyển tiếp (Forwarding): Chuyển gói tin tới cổng ra theo tuyến đường đã có
- Định địa chỉ (Addressing): Định danh cho các nút mạng
- Đóng gói dữ liệu (Encapsulating)
- Đảm bảo chất lượng dịch vụ(QoS): đảm bảo các thông số phù hợp của đường truyền theo từng dịch vụ
5


![cn-lec-ch04 trang 5](../assets/cn-lec-ch04/p0005.webp)


## Trang 6 — Định tuyến và chuyển tiếp
<a id="p6"></a>

Định tuyến và chuyển tiếp
6
1
2
3
Gói tin (tiêu đề chứa
địa chỉ đích)
Giao thức
định tuyến
Bảng chuyển tiếp
dest address outgoing port
net. address/net.mask
net. address/net.mask
net. address/net.mask
1
2
1
Giao thức định tuyến xác
định đường đi ngắn nhất
tới đích
Bảng chuyển tiếp xác
định cổng ra (outgoing
port) để chuyển dữ liệu
tới đích


![cn-lec-ch04 trang 6](../assets/cn-lec-ch04/p0006.webp)


## Trang 7 — Các giao thức tầng mạng
<a id="p7"></a>

Các giao thức tầng mạng
7
Giao thức định tuyến
- Tìm đường
- RIP, OSPF, BGP
IP
- Định danh
- Đóng gói
- Chuyển tiếp
- QoS
ICMP
- Báo lỗi
- Kiểm tra trạng thái nút mạng
transport layer: TCP, UDP
link layer
physical layer
Tầng
mạng


![cn-lec-ch04 trang 7](../assets/cn-lec-ch04/p0007.webp)


## Trang 8
<a id="p8"></a>

2. Giao thức IPv4
8


![cn-lec-ch04 trang 8](../assets/cn-lec-ch04/p0008.webp)


## Trang 9 — Đặc điểm cơ bản của giao thức
<a id="p9"></a>

Đặc điểm cơ bản của giao thức
- Internet Protocol
- Giao thức hướng không liên kết
- Chuyển tiếp từng datagram(gói tin)
- Không tin cậy / nhanh
- Truyền dữ liệu theo phương thức “best effort”
- IP không có cơ chế phục hồi nếu có lỗi
- Khi cần, ứng dụng sẽ sử dụng dịch vụ tầng trên để đảm bảo độ tin cậy (TCP)


![cn-lec-ch04 trang 9](../assets/cn-lec-ch04/p0009.webp)


## Trang 10
<a id="p10"></a>

2.1. Địa chỉ IPv4
10


![cn-lec-ch04 trang 10](../assets/cn-lec-ch04/p0010.webp)


## Trang 11 — Địa chỉ IPv4
<a id="p11"></a>

Địa chỉ IPv4
- Địa chỉ IPv4: Một số
32-bit để định danh
cổng kết nối mạng trên
nút đầu cuối (PC,
server, smart phone),
bộ định tuyến
- Mỗi địa chỉ IP được gán
cho một cổng duy nhất
- Địa chỉ IP có tính duy
nhất trong mạng
11
223.1.1.1
223.1.1.2
223.1.1.3
223.1.1.4 223.1.2.9
223.1.2.2
223.1.2.1
223.1.3.2
223.1.3.1
223.1.3.27
223.1.1.1 = 11011111 00000001 00000001 00000001
223 1 1
1


![cn-lec-ch04 trang 11](../assets/cn-lec-ch04/p0011.webp)


## Trang 12 — Cấp phát địa chỉ IPv4
<a id="p12"></a>

Cấp phát địa chỉ IPv4
- Cấp phát cố định(Static IP):
- Windows: Control Panel → Network → Configuration
→ TCP/IP → Properties
- Linux: /etc/network/interfaces
- Cấp phát tự động: DHCP- Dynamic Host
Configuration Protocol
12


![cn-lec-ch04 trang 12](../assets/cn-lec-ch04/p0012.webp)


## Trang 13 — Biểu diễn địa chỉ IPv4
<a id="p13"></a>

Biểu diễn địa chỉ IPv4
13
Số nguyên 8 bit
Sử dụng 4 phần 8 bit để miêu tả một địa chỉ 32 bits
Ví dụ:
203.178.136.63 o
259.12.49.192 x
133.27.4.27 o
0 1 1 0 0 1 0 0
1 0 0 0 1 1 1 1
1 1 0 0 1 0 1 1 1 0 1 1 0 0 1 0
203 178 143 100
- Biểu diễn dạng thập phân có chấm


![cn-lec-ch04 trang 13](../assets/cn-lec-ch04/p0013.webp)


## Trang 14 — Địa chỉ IPv4
<a id="p14"></a>

Địa chỉ IPv4
- Địa chỉ IP có hai phần
- Network ID – phần địa chỉ mạng: n bit đầu
- Host ID – phần địa chỉ máy trạm: (32-n) bit cuối
14
0 1 1 0 0 1 0 0
1 0 0 0 1 1 1 1
1 1 0 0 1 0 1 1 1 0 1 1 0 0 1 0
203 178 143 100
Network ID Host ID
• Làm thế nào biết được phần nào là cho máy trạm, phần nào cho mạng?
• Phân lớp địa chỉ
• Không phân lớp – CIDR


![cn-lec-ch04 trang 14](../assets/cn-lec-ch04/p0014.webp)


## Trang 15 — Các dạng địa chỉ
<a id="p15"></a>

Các dạng địa chỉ
- Địa chỉ mạng (Network Address):
- Định danh cho một mạng
- Tất cả các bit phần HostID là 0
- 0.0.0.0: Địa chỉ toàn mạng, đại diện cho 1 mạng bất kỳ
- Địa chỉ quảng bá (Broadcast Address)
- Địa chỉ dùng để gửi dữ liệu cho tất cả các máy trạm trong mạng
- Tất cả các bit phần HostID là 1
- 255.255.255.255: Địa chỉ quảng bá trong nội bộ của mạng
- Địa chỉ máy trạm (Unicast Address)
- Gán cho một cổng mạng
- Địa chỉ nhóm (Multicast address): định danh cho nhóm
15


![cn-lec-ch04 trang 15](../assets/cn-lec-ch04/p0015.webp)


## Trang 16 — Phân lớp địa chỉ IP(Classful Addressing)
<a id="p16"></a>

Phân lớp địa chỉ IP(Classful Addressing)
16
Class A 0
Class B 1 0
Class C 1 1 0
Class D 1 1 1 0
Class E 1 1 1 1 Reserve for future use
7 bit
6 bit
H
N
H H
H H
N N H
Multicast
5 bit
# of network # of hosts/1 net
Class A 128 2^24 - 2
Class B 16384 65534
Class C 2^21 254
8bits 8bits 8bits 8bits


![cn-lec-ch04 trang 16](../assets/cn-lec-ch04/p0016.webp)


## Trang 17 — Hạn chế của việc phân lớp địa chỉ
<a id="p17"></a>

Hạn chế của việc phân lớp địa chỉ
- Lãng phí không gian địa chỉ
- Việc phân chia thành các lớp (A, B, C, D, E) làm hạn chế việc sử dụng toàn bộ không gian địa chỉ
- Phương pháp CIDR: Classless Inter Domain
Routing
- Classless addressing
- Phần địa chỉ mạng (NetworkID) sẽ có độ dài bất kỳ
- Dạng địa chỉ: m1.m2.m3.m4 /n, trong đó n (mặt nạ mạng) là số bit trong phần ứng với địa chỉ mạng
(NetworkID)
17


![cn-lec-ch04 trang 17](../assets/cn-lec-ch04/p0017.webp)


## Trang 18 — Mặt nạ mạng
<a id="p18"></a>

Mặt nạ mạng
- Mặt nạ mạng xác định 2 phần trong địa chỉ IPv4
- Phần ứng với mạng (NetworkID)
- Phần ứng với máy trạm (HostID)
- Biểu diễn:
- Prefix: /n. Ví dụ: /27
- n: Số bit của NetworkID
- Nhị phân:
- Ví dụ: /27 = 11111111 11111111 11111111 11100000
- Thập phân có chấm: 255.255.255.224
18
. . . . . . . 0
. . . . . . . .
1 1 . . . . . . . . . . 1 0 0 .
n bits (32 – n) bits


![cn-lec-ch04 trang 18](../assets/cn-lec-ch04/p0018.webp)


## Trang 19 — Địa chỉ IP và mặt nạ mạng
<a id="p19"></a>

Địa chỉ IP và mặt nạ mạng
(1) 203.178.142.128 /25
(2) 203.178.142.128 /24
(3) 203.178.142.127 /25
(4) 203.178.142.127 /24
19
• Địa chỉ nào là địa chỉ máy trạm, địa chỉ mạng, địa chỉ quảng bá?
• Lưu ý: Với cách địa chỉ hóa theo CIDR, địa chỉ
IP và mặt nạ mạng luôn phải đi cùng nhau


![cn-lec-ch04 trang 19](../assets/cn-lec-ch04/p0019.webp)


## Trang 20 — Cách tính địa chỉ mạng
<a id="p20"></a>

Cách tính địa chỉ mạng
20
Netmask (/27) 111 1
1 111
255 .
111 1
1 111
255
111 1
1 111
255
111 0
0 000
224
. .
IP Address 110 1
0 011
203 .
101 0
1 010
178
100 1
0 110
142
100 0
0 010
130
. .
27 (bit)
AND
Network address 203.178.142.128 /27
Network part Host Part
110 1
0 011
203 .
101 0
1 010
178
100 1
0 110
142
100 0
0 000
128
. .


![cn-lec-ch04 trang 20](../assets/cn-lec-ch04/p0020.webp)


## Trang 21 — Mặt nạ mạng và kích thước mạng
<a id="p21"></a>

Mặt nạ mạng và kích thước mạng
- Mặt nạ mạng: /n
- Kích thước mạng: Số nút mạng tối đa có trong mạng
- Địa chỉ IP:
- Số lượng địa chỉ máy trạm (Unicast Address):
2^(32-n) - 2
- Mạng cần kết nối X nút, xác định /n = ?
2^(32-n) – 2 ≥ X
21
HostID
NetworkID
n bit (32-n) bit


![cn-lec-ch04 trang 21](../assets/cn-lec-ch04/p0021.webp)


## Trang 22 — Mạng con – subnet (1)
<a id="p22"></a>

Mạng con – subnet (1)
- Chia mạng con: phân hoạch mạng lớn ban đầu thành các mạng nhỏ hơn (mạng con - subnet)
- Mạng ban đầu:
- Kết nối bằng các switch
- Các nút mạng sử dụng địa chỉ IP có Network ID giống nhau
22
200.23.16.2 /24
200.23.16.3 /24
200.23.16.4 /24
200.23.16.5 /24
200.23.16.6 /24
Địa chỉ mạng: 200.23.16.0 /24


![cn-lec-ch04 trang 22](../assets/cn-lec-ch04/p0022.webp)


## Trang 23 — Mạng con – subnet (2)
<a id="p23"></a>

Mạng con – subnet (2)
23
200.23.16.2 /24
200.23.16.3 /24
200.23.16.4 /24
201.23.16.2 /24
201.23.16.3 /24
Địa chỉ mạng: 200.23.16.0 /24
Địa chỉ mạng: 201.23.16.0 /24
200.23.16.1 /24
201.23.16.1 /24
- Chia mạng con: phân hoạch mạng lớn ban đầu thành các mạng nhỏ hơn
- Các mạng con:
- Kết nối bằng router hoặc cấu hình VLAN trên switch
- Các mạng con sử dụng địa chỉ mạng khác nhau → các nút thuộc các mạng con khác nhau có Network ID khác nhau
- Giải pháp 1: Sử dụng địa chỉ mới


![cn-lec-ch04 trang 23](../assets/cn-lec-ch04/p0023.webp)


## Trang 24 — Mạng con – subnet (3)
<a id="p24"></a>

Mạng con – subnet (3)
- Chia mạng con: phân hoạch mạng lớn ban đầu thành các mạng nhỏ hơn
- Các mạng con:
- Kết nối bằng router hoặc cấu hình VLAN trên switch
- Các mạng con sử dụng địa chỉ mạng khác nhau → các nút thuộc các mạng con khác nhau có Network ID khác nhau
- Giải pháp 1: Sử dụng địa chỉ mới
- Giải pháp 2: Chia địa chỉ cũ cho mạng con
24


![cn-lec-ch04 trang 24](../assets/cn-lec-ch04/p0024.webp)


## Trang 25 — Ví dụ: Chia làm 2 subnets (1)
<a id="p25"></a>

Ví dụ: Chia làm 2 subnets (1)
11001000 00010111 00010000 00000000
200. 23. 16. 0 /24
25
11001000 00010111 00010000 00000000
200. 23. 16. 0 /25
11001000 00010111 00010000 10000000
200. 23. 16. 128 /25
Mặt nạ mạng con = Mặt nạ mạng cũ + Số bit SubnetID
Chia thành 4 mạng con? → Mặt nạ mạng con: /26
SubnetID


![cn-lec-ch04 trang 25](../assets/cn-lec-ch04/p0025.webp)


## Trang 26 — Ví dụ: Chia làm 2 subnets (2)
<a id="p26"></a>

Ví dụ: Chia làm 2 subnets (2)
- Mạng ban đầu
26
200.23.16.2 /25
200.23.16.3 /25
200.23.16.4 /25
200.23.16.130 /25
200.23.16.131 /25
Địa chỉ mạng: 200.23.16.0 /25
Địa chỉ mạng: 200.23.16.128 /25
200.23.16.1 /25
200.23.16.129 /25
200.23.16.2 /24
200.23.16.3 /24
200.23.16.4 /24
200.23.16.5 /24
200.23.16.6 /24
Địa chỉ mạng: 200.23.16.0 /24
- Chia thành 2 mạng con


![cn-lec-ch04 trang 26](../assets/cn-lec-ch04/p0026.webp)


## Trang 27 — Chia địa chỉ mạng con
<a id="p27"></a>

Chia địa chỉ mạng con
- Bài toán: Chia mạng BaseNet /n thành 2^k mạng con
(subnet)
- Thực hiện
(1) Phần định danh của mạng con(SubnetID): k bit
(2) Mặt nạ mạng con: /(n + k)
(3) Địa chỉ mạng con
- BaseNetID: n bit phần địa chỉ mạng (NetworkID) của BaseNet
- SubnetID: các giá trị k bit
27
00…0
SubnetID
BaseNetID
n bit k bit 32- (n + k) bit


![cn-lec-ch04 trang 27](../assets/cn-lec-ch04/p0027.webp)


## Trang 28 — Một số địa chỉ IPv4 đặc biệt
<a id="p28"></a>

Một số địa chỉ IPv4 đặc biệt
- Theo lý thuyết
- Có thể là 0.0.0.0 ～ 255.255.255.255
- Một số địa chỉ đặc biệt
- Địa chỉ IP đặc biệt (RFC1918)
- Địa chỉ liên kết nội bộ: 169.254.0.0/16 (tự động cấu hình)
28
10.0.0.0/8
172.16.0.0/16 → 172.31.0.0/16
192.168.0.0/24 → 192.168.255.0 /24
Private address
127.0.0.0 /8
Loopback address
224.0.0.0
～239.255.255.255
Multicast address


![cn-lec-ch04 trang 28](../assets/cn-lec-ch04/p0028.webp)


## Trang 29 — Quản lý địa chỉ IP công cộng
<a id="p29"></a>

Quản lý địa chỉ IP công cộng
- Internet Corporation for Assigned Names and Numbers
(ICANN): quản lý toàn bộ tài nguyên địa chỉ IP
- Regional Internet Registries: quản lý địa chỉ IP theo vùng
(châu Á-Thái Bình Dương, châu Âu và Trung Đông, châu
Phi, Bắc Mỹ, Nam Mỹ)
- Cơ quan quản lý quốc gia
- Việt Nam: VNNIC
- Nhà cung cấp dịch vụ (ISP)
- Cơ quan, tổ chức
- Ví dụ: ICANN → APNIC → VNNIC → HUST
29


![cn-lec-ch04 trang 29](../assets/cn-lec-ch04/p0029.webp)


## Trang 30
<a id="p30"></a>

2.2. Khuôn dạng gói tin IP
30


![cn-lec-ch04 trang 30](../assets/cn-lec-ch04/p0030.webp)


## Trang 31 — Tiêu đề gói tin IP
<a id="p31"></a>

Tiêu đề gói tin IP
31
ver length
32 bits
data
(variable length,
typically a TCP
or UDP segment)
16-bit identifier
header
checksum
time to
live
32 bit source IP address
IP protocol version
number
header length
(words)
max number
remaining hops
(decremented at
each router)
for
fragmentation/
reassembly
total datagram
length (bytes)
upper layer protocol
to deliver payload to
head.
len
DS
QoS support
flgs
fragment
offset
upper
protocol
32 bit destination IP address
Options (if any) E.g. timestamp,
record route
taken, specify
list of routers
to visit.


![cn-lec-ch04 trang 31](../assets/cn-lec-ch04/p0031.webp)


## Trang 32 — Tiêu đề gói tin IP (1)
<a id="p32"></a>

Tiêu đề gói tin IP (1)
- Version(4 bit): Phiên bản giao thức (4 bits)
- 0100: IPv4
- 0110: IPv6
- Header length(4 bit): Độ dài phần đầu
- Tính theo đơn vị word (4 bytes)
- Min: 5 → kích thước tiêu đề chuẩn là 5 x 4 = 20 byte
- Max: 15 → kích thước tiêu đề lớn nhất 15 x 4 = 60 byte
- DS (8bit): Differentiated Service
- Tên cũ: Type of Service
- Hiện tại được sử dụng trong quản lý QoS
32


![cn-lec-ch04 trang 32](../assets/cn-lec-ch04/p0032.webp)


## Trang 33 — Tiêu đề gói tin IP (2)
<a id="p33"></a>

Tiêu đề gói tin IP (2)
- Length(16 bit): Kích thước toàn bộ gói tin, tính cả phần tiêu đề
- Tính theo đơn vị byte
- Max: 65535
- Identifier (16 bit): Số hiệu gói tin
- Dùng để xác định một chuỗi các gói tin của một gói tin bị phân mảnh
- Flag – Cờ báo phân mảnh(3 bit)
- Fragmentation offset – Vị trí gói tin phân mảnh trong gói tin ban đầu (13 bit)
33


![cn-lec-ch04 trang 33](../assets/cn-lec-ch04/p0033.webp)


## Trang 34 — Tiêu đề gói tin IP (3)
<a id="p34"></a>

Tiêu đề gói tin IP (3)
- TTL(8 bit): Time-to-live
- Độ dài tối đa của đường đi mà gói tin có thể đi qua
- Max: 255
- Router giảm TTL đi ít nhất 1 đơn vị khi chuyển tiếp
- Gói tin bị hủy nếu TTL bằng 0
- Upper protocol(8 bit): số hiệu giao thức tầng trên
- Checksum – Mã kiểm soát lỗi
- Địa chỉ IP nguồn(32 bit) địa chỉ của nút gửi
- Địa chỉ IP đích(32 bit), địa chỉ của nút đích
34


![cn-lec-ch04 trang 34](../assets/cn-lec-ch04/p0034.webp)


## Trang 35 — IP header và trường Protocol
<a id="p35"></a>

IP header và trường Protocol
35
DS Total Length
HLEN
Ver
Identification
TTL Protocol Header Checksum
Source IP address
Destination IP address
Flags
Fragmentation
offset
Option
Protocol:
1: ICMP
2: IGMP
6: TCP
17: UDP
89: OSPF
Có thể xem số hiệu giao thức tại
/etc/protocols
C:\WINDOWS\system32\drivers\etc\protocols


![cn-lec-ch04 trang 35](../assets/cn-lec-ch04/p0035.webp)


## Trang 36 — IP header (5)
<a id="p36"></a>

IP header (5)
- Options: Dùng để thêm vào các chức năng mới.
- Có thể tới 40 bytes
36
Code (8) Length (8) Data (Variable length) copy Class Number
Copy:
0: copy only in first fragment
1: copy into all fragment
Class:
00: Datagram control
01: Reserved
10: Debugging and measurement
11: Reserved
Number:
00000: End of option
00001: No operation
00011: Loose source route
00100: Timestamp
00111: Record route
01001: Strict source route


![cn-lec-ch04 trang 36](../assets/cn-lec-ch04/p0036.webp)


## Trang 37 — Phân mảnh gói tin (1)
<a id="p37"></a>

Phân mảnh gói tin (1)
- Đường truyền có một giá trị
MTU (Kích thước đơn vị dữ
liệu tối đa)
- Các đường truyền khác
nhau có MTU khác nhau
- Một gói tin IP có kích thước
lớn quá MTU sẽ bị
- Chia làm nhiều gói tin nhỏ
hơn
- Được tập hợp lại tại trạm
đích
37
Phân mảnh:
in: 1 gói tin lớn
out: 3 gói tin nhỏ hơn
Hợp mảnh
…
…


![cn-lec-ch04 trang 37](../assets/cn-lec-ch04/p0037.webp)


## Trang 38 — Phân mảnh (2)
<a id="p38"></a>

Phân mảnh (2)
- Trường Identification
- ID được sử dụng để tìm các phần của gói tin
- Flags – cờ (3 bits)
- 1st bit: Dự phòng
- 2nd bit: Không được phép phân mảnh
- 3rd bit: Còn phân mảnh
- Độ lệch – Fragmentation Offset
- Vị trí của gói tin phân mảnh trong gói tin ban đầu
- Tính theo đơn vị 8 bytes
- Lưu ý: Kích thước phần dữ liệu trong mảnh phải là bội số của 8
38


![cn-lec-ch04 trang 38](../assets/cn-lec-ch04/p0038.webp)


## Trang 39 — Phân mảnh (3)
<a id="p39"></a>

Phân mảnh (3)
39
ID
=x
offset
=0
fragflag
=0
length
=4020
ID
=x
offset
=0
fragflag
=1
length
=1500
ID
=x
offset
=185
fragflag
=1
length
=1500
ID
=x
offset
=370
fragflag
=0
length
=1060
Ví dụ:
❖ Gói tin: 4020 byte
(header: 20 byte)
❖ MTU = 1500 bytes
1480 bytes in
data field
offset =
1480/8
offset =
2960/8
001


![cn-lec-ch04 trang 39](../assets/cn-lec-ch04/p0039.webp)


## Trang 40 — Bài tập
<a id="p40"></a>

Bài tập
- Một gói tin IP có kích thước 1280 byte được chuyển tiếp sang một mạng có MTU = 560 byte.
Hãy xác định thông tin phân mảnh trên các mảnh.
40


![cn-lec-ch04 trang 40](../assets/cn-lec-ch04/p0040.webp)


## Trang 41
<a id="p41"></a>

2.3. Chuyển tiếp gói tin
41


![cn-lec-ch04 trang 41](../assets/cn-lec-ch04/p0041.webp)


## Trang 42 — Chuyển tiếp gói tin IP
<a id="p42"></a>

Chuyển tiếp gói tin IP
- Mỗi nút mạng sử dụng bảng chuyển tiếp
(Forwarding Table)
- Là một phần của bảng định tuyến (Routing Table)
- Các thông tin:
- Đích đến (Destination): Địa chỉ mạng/Mặt nạ (/n)
- Lối ra mặc định: Sử dụng địa chỉ 0.0.0.0/0 đại diện cho một đích bất kỳ chưa biết
- Cổng chuyển tiếp (Outgoing port): địa chỉ của cổng ra trên router để chuyển tới nút kế tiếp trong đường đi
42


![cn-lec-ch04 trang 42](../assets/cn-lec-ch04/p0042.webp)


## Trang 43 — Bảng chuyển tiếp
<a id="p43"></a>

Bảng chuyển tiếp
43
1
2
3
Gói tin với địa chỉ nút đích
trong phần tiêu đề
Giao thức
định tuyến
Bảng chuyển tiếp
dest address outgoing port
net1. address/net.mask
net2. address/net.mask
net3. address/net.mask
1
2
1


![cn-lec-ch04 trang 43](../assets/cn-lec-ch04/p0043.webp)


## Trang 44 — Ví dụ - Bảng chuyển tiếp trên máy trạm
<a id="p44"></a>

Ví dụ - Bảng chuyển tiếp trên máy trạm
44
C:\Documents and Settings\tungbt>netstat –r
Route Table
========================================================================
Interface List
0x1 ........................... ………MS TCP Loopback interface
0x2 ...08 00 1f b2 a1 a3 ...... Realtek RTL8139 Family PCI Fast Ethernet NIC -
========================================================================
Default Gateway: 192.168.1.1
========================================================================
Metric
Interface
Gateway
Netmask
Network
20
192.168.1.34
192.168.1.1
0.0.0.0
0.0.0.0
1
127.0.0.1
127.0.0.1
255.0.0.0
127.0.0.0
20
192.168.1.34
192.168.1.34
255.255.255.0
192.168.1.0
20
127.0.0.1
127.0.0.1
255.255.255.255
192.168.1.34
20
192.168.1.34
192.168.1.34
255.255.255.255
192.168.1.255
20
192.168.1.34
192.168.1.34
240.0.0.0
224.0.0.0
1
192.168.1.34
192.168.1.34
255.255.255.255
255.255.255.255
Destination Outgoing port


![cn-lec-ch04 trang 44](../assets/cn-lec-ch04/p0044.webp)


## Trang 45 — Ví dụ - Bảng chuyển tiếp trên router (rút gọn)
<a id="p45"></a>

Ví dụ - Bảng chuyển tiếp trên router (rút gọn)
45
Router# show ip route
O 203.238.37.0/24 via 203.178.136.14, FastEthernet0/1
O 203.238.37.96/27 via 203.178.136.26, Serial0/0/0
C 203.238.37.128/27 is directly connected, Serial0/0/0
O 192.68.132.0/24 via 203.178.136.14, FastEthernet0/1
C 203.254.52.0/24 is directly connected, FastEthernet0/1
C 202.171.96.0/24 is directly connected, Serial0/0/1
Destination Outgoing port


![cn-lec-ch04 trang 45](../assets/cn-lec-ch04/p0045.webp)


## Trang 46 — Nguyên tắc tìm kiếm
<a id="p46"></a>

Nguyên tắc tìm kiếm
- So sánh n bit đầu tiên của địa chỉ đích trên gói tin với các bit tương ứng trên địa chỉ mạng đích
- /n: Mặt nạ mạng đích
- Nếu có mạng đích khớp chuyển ra cổng tương ứng
- Nếu không có mạng đích nào khớp, chuyển ra cổng mặc định (nếu có)
- Quy tắc “longest matching”: nếu có nhiều mạng đích thỏa mãn, chuyển tiếp tới mạng đích có mặt nạ lớn nhất
46
Outgoing Port
Destination
Se0/1
11.0.0.0 /8
Se0/2
11.1.0.0 /16
Se0/3
11.1.2.0/24
Địa chỉ đích của gói tin:
11.1.2.10


![cn-lec-ch04 trang 46](../assets/cn-lec-ch04/p0046.webp)


## Trang 47 — Ví dụ: Quy tắc “Longest matching”
<a id="p47"></a>

Ví dụ: Quy tắc “Longest matching”
So sánh
Địa chỉ đích
Mạng đích
00001011 00000001 00000010 00001010
00001011 00000000 00000000 00000000
11.1.2.10
11.0.0.0 /8
00001011 00000001 00000010 00001010
00001011.00000001 00000000 00000000
11.1.2.10
11.1.0.0 /16
00001011 00000001 00000010 00001010
00001011 00000001 00000010 00000000
11.1.2.10
11.1.2.0/24
47
- Gói tin được chuyển tiếp tới mạng 11.1.2.0 /24


![cn-lec-ch04 trang 47](../assets/cn-lec-ch04/p0047.webp)


## Trang 48 — Chuyển tiếp gói tin trên router
<a id="p48"></a>

Chuyển tiếp gói tin trên router
- B1 : Nếu TTL = 1(hoặc TTL = 0), hủy gói tin và báo lỗi. Kết thúc.
- B2 : Ngược lại, so khớp địa chỉ đích của gói tin với địa chỉ mạng đích.
- B3: Nếu tìm thấy mạng đích, chuyển tiếp gói tin tới cổng tương ứng. Giảm giá trị TTL của gói tin
- B4 : Nếu không có mạng đích khớp, kiểm tra cổng ra mặc định (tương ứng với đích 0.0.0.0 /0)
- Có cổng mặc định : chuyển gói tin tới cổng mặc định, giảm TTL
- Không có : hủy gói tin, báo lỗi.
48


![cn-lec-ch04 trang 48](../assets/cn-lec-ch04/p0048.webp)


## Trang 49 — Ví dụ: Chuyển tiếp gói tin
<a id="p49"></a>

Ví dụ: Chuyển tiếp gói tin
- Cho bảng chuyển tiếp của một router trong bảng 1.
Hãy cho biết router xử lý như thế nào khi nhận được các gói tin có các thông số trong bảng 2.
49
TTL
Destination
Address
Outgoing
Port
Destination
0
45.45.100.64
E3
45.45.160.0 /19
5
45.45.100.64
E1
45.45.64.0 /19
15
45.45.145.144
E3
45.45.96.0 /20
E2
45.64.0.0 /10
E1
45.45.96.128 /26
E1
0.0.0.0 /0


![cn-lec-ch04 trang 49](../assets/cn-lec-ch04/p0049.webp)


## Trang 50 — Gói tin tới 45.45.100.64, TTL = 5
<a id="p50"></a>

Gói tin tới 45.45.100.64, TTL = 5
50
So sánh
Địa chỉ đích
Mạng đích
45.45.100.64
45.45.160.0 /19
45.45.100.64
45.45.64.0 /19
45.45.100.64
45.45.96.0 /20
45.45.100.64
45.64.0.0 /10
45.45.100.64
45.45.96.128 /26
00101101 00101101 01100100 01000000
00101101 00101101 10100000 00000000
00101101 00101101 01100100 01000000
00101101 00101101 01000000 01000000
00101101 00101101 01100100 01000000
00101101 00101101 01100000 00000000
00101101 00101101 01100100 01000000
00101101 01000000 00000000 00000000
00101101 00101101 01100100 01000000
00101101 00101101 01100000 10000000


![cn-lec-ch04 trang 50](../assets/cn-lec-ch04/p0050.webp)


## Trang 51 — Cơ chế NAT
<a id="p51"></a>

Cơ chế NAT
- Network Address Translation: Cơ chế được triển khai trên thiết bị mạng, thường là router, để thay đổi địa chỉ của gói tin khi chuyển tiếp.
- Ban đầu được thiết kế với mục đích tiết kiệm địa chỉ IPv4 và giảm chi phí khi thay đổi ISP (RFC 1631, năm 1994).
- Mạng nội bộ có thể sử dụng các dải địa chỉ tùy ý
- Khi kết nối mạng nội bộ với Internet, chỉ cần sử dụng một số ít địa chỉ đại diện cho toàn bộ mạng
- Trở thành một giải pháp tiêu chuẩn để kết nối mạng LAN và
Internet:
- Gói tin truyền đi từ mạng LAN sử dụng địa chỉ riêng (private address)
- Gói tin truyền trên mạng Internet sử dụng địa chỉ công cộng (public address)
→ cần có cơ chế chuyển đổi địa chỉ trên gói tin
51


![cn-lec-ch04 trang 51](../assets/cn-lec-ch04/p0051.webp)


## Trang 52 — Vấn đề đối với địa chỉ riêng (Private Address)
<a id="p52"></a>

Vấn đề đối với địa chỉ riêng (Private Address)
52
Internet
ISP’s
Router
LAN’s
Router
LAN’s
Router
…
…
192.168.1.0 /24
192.168.1.0 /24
Src: a.b.c.d
Dst: 192.168.1.10
- Giả sử địa chỉ riêng được sử dụng để chuyển tiếp dữ liệu trên Internet e1 e2
Port
Destination
e1
192.168.1.0 /24
e2
192.168.1.0 /24
?


![cn-lec-ch04 trang 52](../assets/cn-lec-ch04/p0052.webp)


## Trang 53 — Hoạt động của NAT
<a id="p53"></a>

Hoạt động của NAT
- NAT router duy trì bảng NAT (NAT Table) để ghi nhận ánh xạ giữa địa chỉ bên trong và địa chỉ bên ngoài.
- Trong tình huống điển hình, kết nối LAN và Internet, địa chỉ bên trong là địa chỉ riêng và địa chỉ bên ngoài là địa chỉ công cộng.
- Chuyển đổi địa chỉ: Khi gói tin đi qua thiết bị NAT, router sẽ tra cứu bảng NAT và thực hiện chuyển đổi địa chỉ theo cấu hình
- Chuyển đổi thuận: Gói tin được chuyển tiếp từ mạng trong sang mạng ngoài, địa chỉ nguồn được chuyển từ địa chỉ bên trong sang địa chỉ bên ngoài
- Chuyển đổi ngược: Gói tin được chuyển từ mạng ngoài vào mạng trong, địa chỉ đích được chuyển từ địa chỉ bên ngoài thành địa chỉ bên trong
- Các chế độ chính:
- Static NAT
- Dynamic NAT
- PAT
53


![cn-lec-ch04 trang 53](../assets/cn-lec-ch04/p0053.webp)


## Trang 54 — Static NAT
<a id="p54"></a>

Static NAT
- Là dạng NAT đơn giản nhất
- Các ánh xạ địa chỉ để chuyển đổi được định nghĩa cố định trong bảng NAT
- Ánh xạ 1:1
- Thường sử dụng cho các tài nguyên nằm trong mạng LAN mà cho phép truy cập từ mạng công cộng
54


![cn-lec-ch04 trang 54](../assets/cn-lec-ch04/p0054.webp)


## Trang 55 — Static NAT - Ví dụ
<a id="p55"></a>

Static NAT - Ví dụ
Outside Address
Inside Address
202.191.56.11
10.0.0.10
202.191.56.65
10.0.0.20
Src: a.b.c.d
Dst: 202.191.56.65
Src: a.b.c.d
Dst: 10.0.0.20
Src: 10.0.0.20
Dst: a.b.c.d
Src: 202.191.56.65
Dst: a.b.c.d
NAT Table


![cn-lec-ch04 trang 55](../assets/cn-lec-ch04/p0055.webp)


## Trang 56 — Dynamic NAT
<a id="p56"></a>

Dynamic NAT
- NAT router tự động tạo các ánh xạ chuyển đổi địa chỉ khi chuyển tiếp gói tin ra ngoài
- Ánh xạ 1:1
- Nếu có nhiều địa chỉ bên ngoài, NAT router sử dụng lần lượt cho các ánh xạ.
- Khi phiên truyền kết thúc hoặc sau một thời gian không được sử dụng, ánh xạ được xóa và địa chỉ bên ngoài được thu hồi để dùng cho các ánh xạ khác.
56


![cn-lec-ch04 trang 56](../assets/cn-lec-ch04/p0056.webp)


## Trang 57 — Dynamic NAT – Ví dụ
<a id="p57"></a>

Dynamic NAT – Ví dụ
Outside Address
Inside Address
Src: 10.0.0.31
Dst: a.b.c.d
Src: 202.191.56.15
Dst: a.b.c.d
10.0.0.31 202.191.56.15
10.0.0.32 202.191.56.16
Src: a.b.c.d
Dst: 202.191.56.15
Src: a.b.c.d
Dst: 10.0.0.31
Src: 10.0.0.32
Dst: a.b.c.d
Src: ?
Dst: a.b.c.d
NAT Table


![cn-lec-ch04 trang 57](../assets/cn-lec-ch04/p0057.webp)


## Trang 58 — Port Address Translation (PAT)
<a id="p58"></a>

Port Address Translation (PAT)
- Là một dạng của Dynamic NAT, được gọi là là
NAT overloading
- Sử dụng một địa chỉ bên ngoài để tạo ánh xạ chuyển đổi cho nhiều địa chỉ bên trong
- Ánh xạ N:1
- Cần kết hợp với số hiệu cổng ứng dụng → Thay đổi thông tin tương ứng trong tiêu đề của giao thức tầng giao vận (TCP/UDP)
58


![cn-lec-ch04 trang 58](../assets/cn-lec-ch04/p0058.webp)


## Trang 59 — PAT – Ví dụ
<a id="p59"></a>

PAT – Ví dụ
Outside Address
Inside Address
Src: 10.0.0.31:6000
Dst: a.b.c.d:443
Src: 202.191.56.15:2001
Dst: a.b.c.d:443
10.0.0.31:6000 202.191.56.15:2001
10.0.0.32:7000 202.191.56.15: 2002
Src: a.b.c.d:443
Dst: 202.191.56.15:2001
Src: a.b.c.d:443
Dst: 10.0.0.31:6000
Src: 10.0.0.32:7000
Dst: a.b.c.d:443
Src: ?
Dst: a.b.c.d:443
NAT Table


![cn-lec-ch04 trang 59](../assets/cn-lec-ch04/p0059.webp)


## Trang 60 — Đánh giá NAT
<a id="p60"></a>

Đánh giá NAT
- Lợi ích:
- Tiết kiệm địa chỉ công cộng
- Giảm chi phí khi cấu hình kết nối cho mạng
- Che giấu địa chỉ riêng
- Tạo cơ chế bảo mật để kiểm soát dữ liệu đi vào mạng: gói tin chỉ được chuyển tiếp vào mạng bên trong nếu có ánh xạ địa chỉ trong bảng NAT
- Hạn chế:
- Tăng trễ xử lý
- Không tương thích với một số dịch vụ như VPN (Virtual Private
Network), P2P
60


![cn-lec-ch04 trang 60](../assets/cn-lec-ch04/p0060.webp)


## Trang 61
<a id="p61"></a>

3. Giao thức IPv6
61


![cn-lec-ch04 trang 61](../assets/cn-lec-ch04/p0061.webp)


## Trang 62 — Giao thức IPv6
<a id="p62"></a>

Giao thức IPv6
- Xuất phát từ nhu cầu thực tế: địa chỉ IPv4 cạn kiệt, không đủ để cấp phát
- Cải tiến trên IPv6:
- Mở rộng không gian địa chỉ
- Sử dụng địa chỉ có độ dài 128 bit
- Phân vùng địa chỉ(scope)
62
1mm 84.000 lần đường kính của thiên hà
Không gian địa chỉ IPv4 Không gian địa chỉ IPv6


![cn-lec-ch04 trang 62](../assets/cn-lec-ch04/p0062.webp)


## Trang 63 — Cải tiến trên IPv6(tiếp)
<a id="p63"></a>

Cải tiến trên IPv6(tiếp)
63
• Tăng tốc độ xử lý
• Khuôn dạng header đơn giản hơn
• Không phân mảnh gói tin
• Hỗ trợ QoS tốt hơn
• Về an toàn an ninh
• Sử dụng IPSec như một chuẩn
• Tự động cấu hình
• Chuẩn hóa cơ chế tự động cấu hình


![cn-lec-ch04 trang 63](../assets/cn-lec-ch04/p0063.webp)


## Trang 64 — Địa chỉ IPv6
<a id="p64"></a>

Địa chỉ IPv6
64
• Kích thước: 128 bit
• Biểu diễn: sử dụng hệ 16
• Phân cách “：” giữa các nhóm gồm 4 số hexa
• 3ffe:501:100c:e320:2e0:18ff:fe98:936d
• Bỏ qua chuỗi liên tiếp các số 0
• 3ffe:501:100c:e320:0:0:0:1 →
3ffe:501:100c:e320::1
• Sử dụng ký hiệu mặt nạ mạng /n


![cn-lec-ch04 trang 64](../assets/cn-lec-ch04/p0064.webp)


## Trang 65 — Cấu trúc địa chỉ IPv6
<a id="p65"></a>

Cấu trúc địa chỉ IPv6
- 2 phần: Network preﬁx và Interface ID
- Network preﬁx: 64 bit
- Host ID: 64 bit
- Chuẩn EUI-64 (extended unique identiﬁer )
- Trong trường hợp mạng Ethernet, Host ID được xác định từ địa chỉ MAC
65


![cn-lec-ch04 trang 65](../assets/cn-lec-ch04/p0065.webp)


## Trang 66 — Phân vùng địa chỉ
<a id="p66"></a>

Phân vùng địa chỉ
- Địa chỉ toàn cục: Network preﬁx có
- Global routing preﬁx: 48 bit với 3 bit đầu là 001
- SubnetID: 16 bit
- Địa chỉ liên kết nội bộ: Network preﬁx có
- 10 bit đầu là 1111 1110 10
- 54 bit còn lại mang giá trị 0
- Địa chỉ cục bộ: Network preﬁx có
- 7 bit đầu là 1111 110
- Global ID: Ngẫu nhiên
- SubnetID: 16 bit
66


![cn-lec-ch04 trang 66](../assets/cn-lec-ch04/p0066.webp)


## Trang 67 — Các dạng địa chỉ IPv6
<a id="p67"></a>

Các dạng địa chỉ IPv6
- Địa chỉ Unicast: gán cho một cổng giao tiếp mạng
- Địa chỉ Anycast: gán cho một nhóm cổng giao tiếp mạng
- Gói tin gửi tới địa chỉ Anycast được chuyển tiếp cho nút gần nhất xác định bởi giao thức định tuyến
- Địa chỉ Multicast: gán cho một nhóm cổng giao tiếp mạng trong một scope
- Bắt đầu bởi 1111 1111
- Gói tin gửi tới địa chỉ multicast addr. được chuyển tới tất cả các nút trong nhóm
67


![cn-lec-ch04 trang 67](../assets/cn-lec-ch04/p0067.webp)


## Trang 68 — Khuôn dạng gói tin IPv6
<a id="p68"></a>

Khuôn dạng gói tin IPv6
68
Version
(4 bit)
Traffic Class
(8 bit)
Flow Label
(20 bit)
Payload Length
(16 bit)
Next Header
(8 bit)
Hop Limit
(8 bit)
Payload(gồm tiêu đề mở rộng nếu có và gói tin của giao thức tầng trên)
Source address
(128bit)
Destination address
(128bit)
Các trường đổi tên từ IPv4


![cn-lec-ch04 trang 68](../assets/cn-lec-ch04/p0068.webp)


## Trang 69 — Tiêu đề gói tin IPv6 (1)
<a id="p69"></a>

Tiêu đề gói tin IPv6 (1)
- Version: Phiên bản giao thức(=110)
- Traffic Class: số hiệu giao thức tầng trên
- Flow Label: Điều khiển QoS
- Payload Length: kích thước phần dữ liệu
- Next header: Tiêu đề tiếp theo mở rộng tiếp theo
- Hop limit: tương tự TTL
69


![cn-lec-ch04 trang 69](../assets/cn-lec-ch04/p0069.webp)


## Trang 70 — Tiêu đề gói tin IPv6 (2)
<a id="p70"></a>

Tiêu đề gói tin IPv6 (2)
70
• Trong IPv6, tiêu đề mở rộng đặt trong phần payload
Extension
Header
・・・
Fixed length (40byte)
Các thông n chính
Extension
Header
Extension
Header
Các tiêu đề mở rộng nếu có
Next header
(8 bit)
Ext. header length
(8 bit)


![cn-lec-ch04 trang 70](../assets/cn-lec-ch04/p0070.webp)


## Trang 71
<a id="p71"></a>

4. Định tuyến
71


![cn-lec-ch04 trang 71](../assets/cn-lec-ch04/p0071.webp)


## Trang 72
<a id="p72"></a>

4.1. Khái niệm cơ bản
72


![cn-lec-ch04 trang 72](../assets/cn-lec-ch04/p0072.webp)


## Trang 73 — Định tuyến là gì?
<a id="p73"></a>

Định tuyến là gì?
- Tìm đường đi tốt nhất để
chuyển tiếp dữ liệu tới
nút đích
- Trong mạng IP chuyển
mạch gói:
- Các gói tin được chuyển
tiếp độc lập
- Định tuyến trên từng
chặng: Mỗi nút xác định
chặng kế tiếp, không xác
định toàn bộ lộ trình
73
Nguồn
Đích
Nút tiếp theo
là gì?
Nút tiếp theo
là gì?
Nút tiếp theo
là gì?
Nút tiếp
theo là gì?
Nút tiếp
theo là gì?
Nút tiếp
theo là gì?
Nút tiếp
theo là gì?


![cn-lec-ch04 trang 73](../assets/cn-lec-ch04/p0073.webp)


## Trang 74 — Các thành phần của định tuyến
<a id="p74"></a>

Các thành phần của định tuyến
- Thông tin định tuyến: Thông số của đường truyền được sử dụng làm độ đo tính toán chi phí đường đi
- Bảng định tuyến: Lưu thông tin đường đi đã tìm được tới các mạng đích
- Giải thuật, giao thức định tuyến: cách thức tìm đường đi và trao đổi thông tin định tuyến giữa các nút mạng
74


![cn-lec-ch04 trang 74](../assets/cn-lec-ch04/p0074.webp)


## Trang 75 — Bộ định tuyến (router)
<a id="p75"></a>

Bộ định tuyến (router)
- Thiết bị chuyển tiếp các gói tin giữa các mạng
- Là một máy tính, với các phần cứng chuyên dụng
- Kết nối nhiều mạng với nhau
- Chuyển tiếp gói tin dựa trên bảng định tuyến
- Có nhiều cổng kết nối mạng
- Phù hợp với nhiều dạng lưu lượng và phạm vi của mạng
75


![cn-lec-ch04 trang 75](../assets/cn-lec-ch04/p0075.webp)


## Trang 76 — Một số ví dụ…
<a id="p76"></a>

Một số ví dụ…
76
Cisco 2600
Cisco CRS-1
BUFFALO
BHR-4RV
Router mạng trục
Router ngoại vi
Router cỡ trung
Juniper M10
Cisco 3700
Foundry Networks
NetIron 800
Hitachi
GR2000-1B
YAMAHA
RTX-1500
PLANEX
GW-AP54SAG
http://www.cisco.com.vn
http://www.juniper.net/
http://www.buffalotech.com


![cn-lec-ch04 trang 76](../assets/cn-lec-ch04/p0076.webp)


## Trang 77 — Bảng định tuyến
<a id="p77"></a>

Bảng định tuyến
- Destination: địa chỉ mạng đích
- Định tuyến classless: Sử dụng địa chỉ không phân lớp
- Định tuyến classful: Sử dụng địa chỉ phân lớp
- Outgoing Port: cổng ra cho gói tin để tới mạng đích
- Next hop: địa chỉ cổng nhận gói tin của nút kế tiếp
- Cost: chi phí gửi gói tin từ nút đang xét tới đích
77
Cost
Next hop
Outgoing Port
Destination


![cn-lec-ch04 trang 77](../assets/cn-lec-ch04/p0077.webp)


## Trang 78 — Bảng định tuyến – Ví dụ
<a id="p78"></a>

Bảng định tuyến – Ví dụ
78
1.1.0.0 /16
4.0.0.0 /28
2.0.0.0 /8 3.1.64.0 /18
1.2.3.0 /24
3.1.64.1
4.0.0.3
4.0.0.2
2.0.0.1
1.1.0.1 1.2.3.1
4.0.0.1
R2
R3
R1
4.1.0.0 /16
R4
2.0.0.2
4.1.0.1


![cn-lec-ch04 trang 78](../assets/cn-lec-ch04/p0078.webp)


## Trang 79 — Vấn đề cập nhật bảng định tuyến
<a id="p79"></a>

Vấn đề cập nhật bảng định tuyến
- Sự thay đổi cấu trúc mạng: thêm mạng mới, một nút mạng bị mất kết nối
- Sự cần thiết phải cập nhật bảng định tuyến
- Cho tất cả các nút mạng (về lý thuyết)
- Thực tế, chỉ một số nút mạng phải cập nhật
- Làm thế nào để cập nhật ?
- Định tuyến tĩnh: Các mục trong bảng định tuyến được sửa đổi thủ công bởi người quản trị
- Định tuyến động: Tự động cập nhật bảng định tuyến các giao thức định tuyến
79


![cn-lec-ch04 trang 79](../assets/cn-lec-ch04/p0079.webp)


## Trang 80 — Định tuyến tĩnh
<a id="p80"></a>

Định tuyến tĩnh
- Khi có sự cố:
- Không thể nối vào Internet
kể cả khi có tồn tại đường
đi dự phòng
- Người quản trị mạng cần
thay đổi
80
Internet
Next-hop 10.0.0.3
10.0.0.1
10.0.0.3 10.0.0.2
Next-hop 10.0.0.1
Bảng định tuyến của 10.0.0.1 (1 phần)
Next-hop
Prefix
10.0.0.3
0.0.0.0/0
Kết nối bị lỗi


![cn-lec-ch04 trang 80](../assets/cn-lec-ch04/p0080.webp)


## Trang 81 — Định tuyến động
<a id="p81"></a>

Định tuyến động
- Khi có sự cố:
- Đường đi thay thế được cập nhật
một cách tự động
81
Bảng định tuyến của 10.0.0.1 (1 phần)
Next-hop
Prefix
10.0.0.2
0.0.0.0/0
10.0.0.3
0.0.0.0/0 Kết nối bị lỗi
Kết nối dự phòng
Internet
Next-hop 10.0.0.3
10.0.0.1
10.0.0.3 10.0.0.2
Next-hop 10.0.0.1


![cn-lec-ch04 trang 81](../assets/cn-lec-ch04/p0081.webp)


## Trang 82 — Vài trò của giao thức định tuyến
<a id="p82"></a>

Vài trò của giao thức định tuyến
- Cần thiết phải xây dựng bảng định tuyến một cách tự động tại các router
- Giải thuật định tuyến thực hiện tính toán đường đi
- Trong hoặc trước quá trình tính toán cần thu thập topo hoặc trao đổi thông tin giữa các nút mạng
- Giao thức định tuyến thực hiện việc trao đổi này.
- Giao thức định tuyến còn quy định các quy trình duy trì bảng định tuyến.
82


![cn-lec-ch04 trang 82](../assets/cn-lec-ch04/p0082.webp)


## Trang 83 — Biểu diễn mạng bởi đồ thị
<a id="p83"></a>

Biểu diễn mạng bởi đồ thị
- Đồ thị với các nút (bộ định tuyến) và các cạnh (liên kết)
- Chi phí cho việc sử dụng mỗi liên kết c(x,y)
- Băng thông, độ trễ, chi phí, mức độ tắc nghẽn…
- Giải thuật định tuyến: Xác định đường đi ngắn nhất giữa hai nút bất kỳ
83
u
y
x
w
v
z
2
2
1
3
1
1
2
5
3
5


![cn-lec-ch04 trang 83](../assets/cn-lec-ch04/p0083.webp)


## Trang 84 — Cây đường đi ngắn nhất - SPT
<a id="p84"></a>

Cây đường đi ngắn nhất - SPT
- SPT – Shortest Path Tree
- Các cạnh xuất phát từ nút gốc và tới các lá
- Đường đi duy nhất từ nút gốc tới nút v, là đường đi ngắn nhất giữa nút gốc và nút v
- Mỗi nút sẽ có một SPT của riêng nút đó
84
y
x
w
u z
u
y
x
w
v
z
2
2
1
3
1
1
2
5
3
5
v


![cn-lec-ch04 trang 84](../assets/cn-lec-ch04/p0084.webp)


## Trang 85 — Tập trung hay phân tán?
<a id="p85"></a>

Tập trung hay phân tán?
- Tập trung
- Thu thập thông tin kết nối của toàn bộ mạng
- Sử dụng các giải thuật tìm đường đi trên đồ thị
(thường sử dụng giải thuật dạng link-state)
- Phân bổ bảng định tuyến từ nút trung tâm tới các nút
- Phân tán
- Mỗi nút tự xây dựng bảng chọn đường riêng
- Giải thuật định tuyến: Link-state hoặc distance- vector
- Được sử dụng phổ biến trong thực tế
85


![cn-lec-ch04 trang 85](../assets/cn-lec-ch04/p0085.webp)


## Trang 86 — Phân cấp trong định tuyến
<a id="p86"></a>

Phân cấp trong định tuyến
- Internet = Mạng của các mạng
- Các mạng được quản lý bởi các tổ chức khác nhau, có chính sách rất khác nhau, trong đó có định tuyến
- Mỗi mạng như vậy có thể gọi là một hệ tự trị - Autonomous System
(AS)
86
AS 1
AS 5
AS 4
AS 3
AS 2


![cn-lec-ch04 trang 86](../assets/cn-lec-ch04/p0086.webp)


## Trang 87 — Khái niệm hệ tự trị - AS
<a id="p87"></a>

Khái niệm hệ tự trị - AS
- Góc nhìn định tuyến: Tập hợp các nút mạng có cùng chính sách chọn đường (Giao thức, quy ước chi phí…)
- Các ASes được nối kết thông qua các router hay gateway
- Mỗi hệ tự trị có một số hiệu riêng – AS number (ASN - 16 bits hay
32 bits).
87
2914 NTT-COMMUNICATIONS-2914 - NTT America, Inc.
3491 BTN-ASN - Beyond The Network America, Inc.
4134 CHINANET-BACKBONE No.31,Jin-rong Street
6453 GLOBEINTERNET Teleglobe America Inc.
24087 VNGT-AS-AP Vietnam New Generation Telecom
24066 VNNIC-AS-VN Vietnam Internet Network Information Center
17981 CAMBOTECH-KH-AS ISP Cambodia
……………………………….
Source: http://www.cidr-report.org


![cn-lec-ch04 trang 87](../assets/cn-lec-ch04/p0087.webp)


## Trang 88 — Phân cấp giao thức định tuyến
<a id="p88"></a>

Phân cấp giao thức định tuyến
- Trong một hệ tự trị: Giao thức định tuyến nội vùng
- IGP: Interior Gateway Protocol
- RIP: Routing Information Protocol
- OSPF: Open Shortest Path First
- IS-IS, IGRP, EIGRP (Cisco)…
- Giữa các hệ tự trị: Giao thức định tuyến liên vùng
(aka. Định tuyến ngoại vùng)
- EGP: Exterior Gateway Protocol
- BGP (v4): Border Gateway Protocol
88


![cn-lec-ch04 trang 88](../assets/cn-lec-ch04/p0088.webp)


## Trang 89 — Định tuyến nội vùng và định tuyến liên vùng
<a id="p89"></a>

Định tuyến nội vùng và định tuyến liên vùng
89
AS3
EGP
IGP
EGP
EGP
IGP
IGP
IGP
EGP
EGP
AS1
AS4
AS2
AS5 OSPF domain
RIP domain
RIP domain
RIP domain
OSPF domain
RIP domain


![cn-lec-ch04 trang 89](../assets/cn-lec-ch04/p0089.webp)


## Trang 90
<a id="p90"></a>

4.2. Định tuyến nội vùng
90


![cn-lec-ch04 trang 90](../assets/cn-lec-ch04/p0090.webp)


## Trang 91 — 4.2.1. Định tuyến theo
<a id="p91"></a>

4.2.1. Định tuyến theo
vec-tơ khoảng cách
91


![cn-lec-ch04 trang 91](../assets/cn-lec-ch04/p0091.webp)


## Trang 92 — Giới thiệu chung
<a id="p92"></a>

Giới thiệu chung
ý tưởng cơ bản:
- DV: Vector khoảng cách, tạm coi là
đường đi ngắn nhất của từ một nút
tới nút khác
- Mỗi nút tính toán lại DV nếu:
- Liên kết thay đổi
- Nhận được DV từ hàng xóm
- Thông báo cho hàng xóm nếu DV
thay đổi
- Hàng xóm sẽ thông báo cho hàng xóm
của chúng
92
Chờ (Thay đổi trong DV
của nút bên cạnh)
Tính lại ước lượng DV
Nếu DV thay đổi, Báo
cho nút bên cạnh
Mỗi nút:


![cn-lec-ch04 trang 92](../assets/cn-lec-ch04/p0092.webp)


## Trang 93 — Phương trình Bellman-Ford
<a id="p93"></a>

Phương trình Bellman-Ford
Định nghĩa
dx
(y): chi phí của đường đi ngắn nhất từ x tới y c(x,v): chi phí từ x tới hàng xóm v
Giải phương trình:
dx
(y) = min {c(x,v) + dv
(y) }
cho tất cả các v là hàng xóm của x
93
v


![cn-lec-ch04 trang 93](../assets/cn-lec-ch04/p0093.webp)


## Trang 94 — Minh họa phương trình Bellman-Ford
<a id="p94"></a>

Minh họa phương trình Bellman-Ford
94
u
y
x
w
v
z
2
2
1
3
1
1
2
5
3
5
Dễ thấy, dv
(z) = 5, dx
(z) = 3, dw
(z) = 3
du
(z) = min { c(u,v) + dv
(z),
c(u,x) + dx
(z),
c(u,w) + dw
(z) }
= min {2 + 5,
1 + 3,
5 + 3} = 4
Nút nào làm giá trị trên nhỏ nhất ➜ Lựa chọn là nút kế tiếp trong bảng định tuyến
B-F eq. cho ta biết:


![cn-lec-ch04 trang 94](../assets/cn-lec-ch04/p0094.webp)


## Trang 95 — Dx(y) = min{c(x,y) + Dy(y), c(x,z) + Dz(y)} = min{2+0 , 7+1} = 2 nút x chi phí tới chi phí tới x   y   z x   y   z Dx(z) = min{c(x,y) + 0  2   7 Dy(z), c(x,z) +
<a id="p95"></a>

x y z
x
y
z
0 2 7
∞ ∞ ∞
∞ ∞ ∞
từ
chi phí tới
từ
từ
x y z
x
y
z
0
từ
chi phí tới
x y z
x
y
z
∞ ∞
∞ ∞ ∞
chi phí tới
x y z
x
y
z
∞ ∞ ∞
7 1 0
chi phí tới
∞
2 0 1
∞ ∞ ∞
2 0 1
7 1 0
Thời gian
x z
1
2
7
y
nút x
nút y
nút z
Dx
(y) = min{c(x,y) + Dy
(y), c(x,z) + Dz
(y)}
= min{2+0 , 7+1} = 2
Dx
(z) = min{c(x,y) +
Dy
(z), c(x,z) + Dz
(z)}
= min{2+1 , 7+0} = 3
3
2
95


![cn-lec-ch04 trang 95](../assets/cn-lec-ch04/p0095.webp)


## Trang 96 — Dx(z) = min{c(x,y) + Dx(y) = min{c(x,y) + Dy(y), c(x,z) + Dz(y)} Dy(z), c(x,z) + Dz(z)} = min{2+0 , 7+1} = 2 nút x = min{2+1 , 7+0} = 3 chi phí tới chi phí tới 
<a id="p96"></a>

x y z
x
y
z
0 2 7
∞ ∞ ∞
∞ ∞ ∞
từ
chi phí tới
từ
từ
x y z
x
y
z
0 2 3
từ
chi phí tới
x y z
x
y
z
0 2 3
từ
chi phí tới
x y z
x
y
z
∞ ∞
∞ ∞ ∞
chi phí tới
x y z
x
y
z
0 2 7
từ
chi phí tới
x y z
x
y
z
0 2 3
từ
chi phí tới
x y z
x
y
z
0 2 3
từ
chi phí tới
x y z
x
y
z
0 2 7
từ
chi phí tới
x y z
x
y
z
∞ ∞ ∞
7 1 0
chi phí tới
∞
2 0 1
∞ ∞ ∞
2 0 1
7 1 0
2 0 1
7 1 0
2 0 1
3 1 0
2 0 1
3 1 0
2 0 1
3 1 0
2 0 1
3 1 0
thời gian
x z
1
2
7
y
nút x
nút y
nút z
Dx
(y) = min{c(x,y) + Dy
(y), c(x,z) + Dz
(y)}
= min{2+0 , 7+1} = 2
Dx
(z) = min{c(x,y) +
Dy
(z), c(x,z) + Dz
(z)}
= min{2+1 , 7+0} = 3
96


![cn-lec-ch04 trang 96](../assets/cn-lec-ch04/p0096.webp)


## Trang 97 — Vấn đề đếm tới vô cùng
<a id="p97"></a>

Vấn đề đếm tới vô cùng
- Count-to-infinity
- Xảy ra khi chi phí một liên kết tăng lên so với ban đầu
- Mỗi router không biết đường đi đến router khác lại đi qua chính nó
- Sau mỗi lần trao đổi và cập nhật bảng định tuyến, khoảng cách ước lượng sẽ tăng dần đến vô cùng
97


![cn-lec-ch04 trang 97](../assets/cn-lec-ch04/p0097.webp)


## Trang 98 — Count-to-inﬁnity: Example
<a id="p98"></a>

Count-to-inﬁnity: Example
98
A B
D
1 1
(D, 1)
(D, 2)
(D, ∞)
(D, 2)
A B
D
1 ∞
X
(D, 3)
(D, 4)
(D, 5)
Điều gì xảy ra khi A
(hoặc B) cần chuyển
tiếp gói tin tới D?


![cn-lec-ch04 trang 98](../assets/cn-lec-ch04/p0098.webp)


## Trang 99 — RIP ( Routing Information Protocol)
<a id="p99"></a>

RIP ( Routing Information Protocol)
- Là giao thức IGP
- RIP v.1, phiên bản mới RIP v.2
- Giao thức dạng vector khoảng cách
- Chọn đường đi theo số nút mạng đi qua
99
D
C
B
A
u v
w
x
y
z
Đích đến số nút
u 1
v 2
w 2
x 3
y 3
z 2
Từ nút A:


![cn-lec-ch04 trang 99](../assets/cn-lec-ch04/p0099.webp)


## Trang 100 — RIP: Trao đổi thông tin
<a id="p100"></a>

RIP: Trao đổi thông tin
- Trao đổi bảng định tuyến
- Định kỳ
- Các vector khoảng cách được trao đổi định kỳ - 30s
- Mỗi thông điệp chứa tối đa 25 mục
- Trong thực tế, nhiều thông điệp được sử dụng
- Sự kiện
- Gửi thông điệp cho nút hàng xóm mỗi khi có thay đổi
- Nút hàng xóm sẽ cập nhật bảng chọn đường của nó
100


![cn-lec-ch04 trang 100](../assets/cn-lec-ch04/p0100.webp)


## Trang 101 — RIP: Để tranh lỗi lặp vô hạn
<a id="p101"></a>

RIP: Để tranh lỗi lặp vô hạn
- Giới hạn số hop tối đa
- v1 : 15
- v2 : 30
- “Split horizon”
- Thông tin chọn đường không được quay về nút nguồn
- “Poison reverse”
- Khi liên kết bị lỗi, gửi giá trị của chi phí là 16 (hoặc 31)
- Liên kết chuyển sang trạng thái hold-down
101


![cn-lec-ch04 trang 101](../assets/cn-lec-ch04/p0101.webp)


## Trang 102 — 4.2.2. Định tuyến theo
<a id="p102"></a>

4.2.2. Định tuyến theo
trạng thái liên kết
102


![cn-lec-ch04 trang 102](../assets/cn-lec-ch04/p0102.webp)


## Trang 103 — Giới thiệu chung
<a id="p103"></a>

Giới thiệu chung
- Mỗi nút thu thập thông tin từ các nút khác để xây dựng topo của mạng
- Áp dụng giải thuật tìm đường đi ngắn nhất tới mọi nút trong mạng
- Khi có sự thay đổi bảng định tuyến, mỗi nút gửi thông tin thay đổi cho tất cả các nút khác trong mạng.
103


![cn-lec-ch04 trang 103](../assets/cn-lec-ch04/p0103.webp)


## Trang 104 — Xây dựng topo mạng: Ví dụ
<a id="p104"></a>

Xây dựng topo mạng: Ví dụ
104
A B
C
D
E
- A khởi tạo
- A nhận thông tin {From B: (BA, BC, BD)}
- A nhận thông tin {From C: (CA, CB)}
- A nhận thông tin {From D: (DB, DE)}
- Tiếp tục…
A B
C
A B
C
D
A B
C
D
E


![cn-lec-ch04 trang 104](../assets/cn-lec-ch04/p0104.webp)


## Trang 105 — Cập nhật topo mạng: Ví dụ
<a id="p105"></a>

Cập nhật topo mạng: Ví dụ
- A nhận thông tin: {From B:
(BA, BC)}
- A nhận thông tin: {From C:
(CA, CB, CD)}
105
A B
C
D
E
X
A B
C
D
E
A B
C
D
E
A B
C
D
E


![cn-lec-ch04 trang 105](../assets/cn-lec-ch04/p0105.webp)


## Trang 106 — Giải thuật Dijkstra (1)
<a id="p106"></a>

Giải thuật Dijkstra (1)
106
• G = (V,E) : Đồ thị với tập đỉnh V và tập cạnh E
• c(x,y): chi phí của liên kết x tới y; = ∞ nếu không phải 2 nút kế nhau
• d(v): chi phí hiện thời của đường đi từ nút nguồn tới nút đích v
• p(v): nút ngay trước nút v trên đường đi từ nguồn tới đích
• T: Tập các nút mà đường đi ngắn nhất đã được xác định


![cn-lec-ch04 trang 106](../assets/cn-lec-ch04/p0106.webp)


## Trang 107 — Giải thuật Dijkstra (2) • Init(): • update(u,v), trong dó (u,v) là một cạnh nào
<a id="p107"></a>

Giải thuật Dijkstra (2)
- Init():
Với mỗi nút v, d[v] = ∞, p[v] = NUL
d[s] = 0
- update(u,v), trong dó (u,v) là một cạnh nào đó của G if d[v] > d[u] + c(u,v) then d[v] = d[u] + c(u,v) p[v] = u
107


![cn-lec-ch04 trang 107](../assets/cn-lec-ch04/p0107.webp)


## Trang 108 — Giải thuật Dijkstra (3)
<a id="p108"></a>

Giải thuật Dijkstra (3)
108
1. Init() ;
2. T = Φ;
3. Repeat
4. u: u ∈ T | d(u) là bé nhất ;
5. T = T {u};
6. for all v ∈ neighbor(u) và v ∉T
7. update(u,v) ;
8. Until T = V


![cn-lec-ch04 trang 108](../assets/cn-lec-ch04/p0108.webp)


## Trang 109 — Dijkstra’s algorithm: Ví dụ
<a id="p109"></a>

Dijkstra’s algorithm: Ví dụ
109
Step
0
1
2
3
4
5
T
u
ux
uxy
uxyv
uxyvw
uxyvwz
d(v),p(v)
2,u
2,u
2,u
d(w),p(w)
5,u
4,x
3,y
3,y
d(x),p(x)
1,u
d(y),p(y)
∞
2,x
d(z),p(z)
∞
∞
4,y
4,y
4,y
y
x
w
u z
u
y
x
w
v
z
2
2
1
3
1
1
2
5
3
5
v
v
x
y
w
z
(u,v)
(u,x)
(u,x)
(u,x)
(u,x)
destination link
Bảng định tuyến của u:
SPT của u:


![cn-lec-ch04 trang 109](../assets/cn-lec-ch04/p0109.webp)


## Trang 110 — OSPF: Open Shortest Path First
<a id="p110"></a>

OSPF: Open Shortest Path First
- Tài liệu mô tả: RFC2740
- Thông tin định tuyến: Thông tin về trạng thái liên kết - LSA (link state advertisement)
- Hoạt động cơ bản:
- Quảng bá thông tin LSA khi trạng thái liên kết thay đổi
- Thu thập thông tin LSA và xây dựng topology của mạng.
- Áp dụng giải thuật Dijkstra tìm đường đi ngắn nhất
110


![cn-lec-ch04 trang 110](../assets/cn-lec-ch04/p0110.webp)


## Trang 111 — Thông tin chọn đường
<a id="p111"></a>

Thông tin chọn đường
- Link-State Advertisement (LSA): Chỉ ra một nút được nối tới nút nào (link) và chi phí (cost) tương ứng
- Ví dụ: nút A
- link to B, cost 30
- link to D, cost 20
- link to C, cost 10
- Ví dụ: nút D
- link to A, cost 20
- link to E, cost 20
- link to C, cost 50
111
A
B
C
D
E
20
30
10
20
50


![cn-lec-ch04 trang 111](../assets/cn-lec-ch04/p0111.webp)


## Trang 112 — Chi phí trong giao thức OSPF
<a id="p112"></a>

Chi phí trong giao thức OSPF
- Giá trị mặc định
100Mbps / bandwidth of interface
- Hiện nay người quản trị có thể gán giá trị này
- Khi tính toán bảng chọn đường
- Chọn đường đi chi phí nhỏ nhất
- Chi phí bằng nhau
- Có thể thực hiện cân bằng tải
112


![cn-lec-ch04 trang 112](../assets/cn-lec-ch04/p0112.webp)


## Trang 113 — Chi phí mặc định của OSPF
<a id="p113"></a>

Chi phí mặc định của OSPF
Default OSPF cost
Link Bandwidth
1785
56Kbps serial link
1562
64Kbps serial link
65
T1 (1.544Mbps) serial link
48
E1 (2.048Mbps) serial link
25
4Mbps Token Ring
10
Ethernet
6
16Mbps Token Ring
1
FDDI or Fast Ethernet
1
Gigabit Ethernet / 10G network
113


![cn-lec-ch04 trang 113](../assets/cn-lec-ch04/p0113.webp)


## Trang 114 — Quảng bá thông tin LSA-Flooding
<a id="p114"></a>

Quảng bá thông tin LSA-Flooding
114
X A
C B D
(a)
X A
C B D
(b)
X A
C B D
(c)
X A
C B D
(d)
X has link to A, cost 10
X has link to C, cost 20
LSAX
LSAX
LSAX
LSAX
LSAX
LSAX
B nhận được 2
thông điệp
giống nhau


![cn-lec-ch04 trang 114](../assets/cn-lec-ch04/p0114.webp)


## Trang 115 — So sánh các giải thuật LS và DV
<a id="p115"></a>

So sánh các giải thuật LS và DV
Thông điệp trao đổi
- LS: n nút, E cạnh, O(nE)
thông điệp
- DV: Chỉ trao đổi giữa các
hàng xóm
- Thời gian hội tụ thay đổi
Tốc độ hội tụ
- LS: Thuật toán: O(n^2) cần
O(nE) thông điệp
- DV: Thay đổi
Sự chắc chắn: Giải sử một
router hoạt động sai
LS:
- nút gửi các chi phí sai
- Mỗi nút tính riêng bảng
chọn đường -> có vẻ chắc
chắn hơn
DV:
- DV có thể bị gửi sai
- Mỗi nút tính toán dựa trên
các nút khác
- Lỗi bị lan truyền trong
mạng
115


![cn-lec-ch04 trang 115](../assets/cn-lec-ch04/p0115.webp)


## Trang 116 — RIP vs. OSPF
<a id="p116"></a>

RIP vs. OSPF
OSPF
RIP
- Phân câp
- Cấu hình phức tạp
- Mạng cỡ vừa và lớn
- Router bình đẳng
- Cấu hình dễ dàng
- Mạng cỡ nhỏ
Đặc điểm
o
x
Khả năng mở rộng
Lớn
Nhỏ
Độ phức tạp tính toán
Nhanh
Chậm
Hội tụ
Trạng thái liên kết
Bảng chọn đường
Trao đổi thông tin
Link-state
Distant vector
Giải thuật
10s (Hello packet)
30s
Cập nhật hàng xóm
Băng thông
Số nút mạng
Đơn vị chi phí
116


![cn-lec-ch04 trang 116](../assets/cn-lec-ch04/p0116.webp)


## Trang 117
<a id="p117"></a>

4.3. Định tuyến liên vùng
117


![cn-lec-ch04 trang 117](../assets/cn-lec-ch04/p0117.webp)


## Trang 118 — Yêu cầu mới với các giao thức định tuyến liên vùng
<a id="p118"></a>

Yêu cầu mới với các giao thức định tuyến liên vùng
- Mỗi AS có chính sách riêng về định tuyến
- Nhà cung cấp X không muốn truyền dữ liệu của họ qua mạng nhà cung cấp Y
- Nhà cung cấp X không muốn dữ liệu của nhà cung cấp Z truyền qua hệ thống mạng của họ
- Không thể thể hiện những chính sách này trong khái niệm
“đường đi ngắn nhất”
- Mỗi AS muốn “tự trị”: tự chọn các giao thức định tuyến nội vùng và các chính sách định tuyến đi kèm
- Mỗi AS muốn tính “riêng tư”: tự chọn topology, các chính sách điều phối hoạt động
118


![cn-lec-ch04 trang 118](../assets/cn-lec-ch04/p0118.webp)


## Trang 119 — Chọn giải thuật định tuyến nào?
<a id="p119"></a>

Chọn giải thuật định tuyến nào?
- Giữa các AS nên dùng giao thức nào?
- Khó có một chính sách và đơn vị chi phí chung
- LS: Chi phí không đồng nhất, CSDL quá lớn
- DV: Mạng quá rộng, khó hội tụ
- Giải pháp: BGP chọn đường theo path-vector
A B C
E
D
A
D→A
A
C→B→A
A
D→A best path
C→B→A ×
4
A
1
A
1
2
A
B→A
2
3
Chưa xét yếu
tố chính sách
119


![cn-lec-ch04 trang 119](../assets/cn-lec-ch04/p0119.webp)


## Trang 120 — BGP – Border Gateway Protocol
<a id="p120"></a>

BGP – Border Gateway Protocol
- Yếu tố gắn kết của Internet, kết nối các hệ tự trị
- Trao đổi thông tin đường đi NLRI (Network Layer
Reachability Information)
- Cho phép một AS biết được thông tin đi đến AS khác
- Gửi thông tin này vào bên trong AS đó
- Xác định đường đi tốt nhất dựa trên thông tin đó và các chính sách chọn đường
- Cho phép thiết lập các chính sách
- Chọn đường ra
- Quảng bá các đường vào
120


![cn-lec-ch04 trang 120](../assets/cn-lec-ch04/p0120.webp)


## Trang 121 — BGP: Ý tưởng tìm đường
<a id="p121"></a>

BGP: Ý tưởng tìm đường
121
Mỗi AS tính toán đường đi tốt
nhất khi nhận được danh
sách đường đi
Mỗi AS quảng bá
những đường đi tốt nhất
của nó tới các AS khác


![cn-lec-ch04 trang 121](../assets/cn-lec-ch04/p0121.webp)


## Trang 122 — BGP: Nguyên lý cơ bản (1)
<a id="p122"></a>

BGP: Nguyên lý cơ bản (1)
- Định tuyến theo vector đường đi
- Ý tưởng chính: quảng bá toàn bộ các chặng trên đường đi
- Distance vector: chọn đường dựa trên chi phí của đường đi tới các đích → có thể xuất hiện đường đi quẩn do vấn đề đếm tới vô cùng (count-to-infinity)
- Path vector: chọn đường dựa trên các chặng của đường đi tới đích → dễ dàng phát hiện các đường đi quẩn (loop)
122
3
2 1
“d: path (2,1)” “d: path (1)”
“d: path (3,2,1)”
d


![cn-lec-ch04 trang 122](../assets/cn-lec-ch04/p0122.webp)


## Trang 123 — BGP: Nguyên lý cơ bản (2)
<a id="p123"></a>

BGP: Nguyên lý cơ bản (2)
- Không chọn đường đi ngắn nhất
- Đường đi ngắn nhất(qua ít AS nhất) là mục tiêu rất quan trọng trong định tuyến liên vùng (vì sao?) nhưng không phải là ưu tiên hàng đầu.
- BGP ưu tiên chọn đường theo chính sách trước
123
2 3
1
Nút 2 có thể chọn
“2, 3, 1” thay vì “2, 1”


![cn-lec-ch04 trang 123](../assets/cn-lec-ch04/p0123.webp)


## Trang 124 — BGP: Nguyên lý cơ bản (3)
<a id="p124"></a>

BGP: Nguyên lý cơ bản (3)
- Quảng bá có chọn lựa
- Một AS có thể chọn để không quảng bá đường đi tới một đích nào đó
- Nói một các khác, một AS có đường đi tới AS đích nhưng không đảm bảo sẽ vận chuyển mọi lưu lượng mạng tới đó
124
Ví dụ: AS2 không muốn
vận chuyển thông tin
từ AS1 tới AS3
AS1 AS3
AS2


![cn-lec-ch04 trang 124](../assets/cn-lec-ch04/p0124.webp)


## Trang 125 — Quảng bá có chọn lựa
<a id="p125"></a>

Quảng bá có chọn lựa
125
• Lựa chọn: Đường đi nào được dùng để chuyển dữ liệu tới AS đích?
• Kiểm soát thông tin ra khỏi AS
• Quảng bá: Quảng bá cho AS khác đường đi nào?
• Kiểm soát thông tin vào AS
Đường đi
tới đích X
Lựa chọn
Khách hàng
Đối thủ
cạnh tranh
A
B
C
Quảng bá


![cn-lec-ch04 trang 125](../assets/cn-lec-ch04/p0125.webp)


## Trang 126 — Quảng bá có chọn lựa
<a id="p126"></a>

Quảng bá có chọn lựa
- Thay đổi mục tiêu khi định tuyến:
- Tối thiểu hóa chi phí, tối đa hóa lợi nhuận
- Tối đa hóa hiệu năng (đường đi qua ít AS nhất)
- Tối thiểu hóa lưu lượng qua AS (định tuyến kiểu “hot potato”)
- ...
- BGP có cơ chế gán thuộc tính cho các tuyến đường để thực hiện các mục tiêu trên
126


![cn-lec-ch04 trang 126](../assets/cn-lec-ch04/p0126.webp)


## Trang 127 — eBGP, iBGP và IGP
<a id="p127"></a>

eBGP, iBGP và IGP
- BGP cài đặt trên các router biên của AS(kết nối tới các AS khác): 2 phiên hoạt động
- External BGP (eBGP): thực hiện trao đổi thông điệp với các router biên trên AS khác để tìm đường đi tới đích nằm ngoài AS của nó
- Internal BGP (iBGP): trao đổi thông điệp với các router biên và router nội vùng cùng AS để quảng bá đường đi tới đích nằm ngoài
AS của nó
- IGP : Interior Gateway Protocol = Intra-domain Routing
Protocol
- Cài đặt trên router nội vùng
- Tìm đường đi tới đích nằm trong vùng AS
- Dữ liệu tới đích ngoài AS sẽ được chuyển tới router biên
127


![cn-lec-ch04 trang 127](../assets/cn-lec-ch04/p0127.webp)


## Trang 128 — eBGP và iBGP – Ví dụ
<a id="p128"></a>

eBGP và iBGP – Ví dụ
- Quảng bá thông tin đường đi sang một AS khác
1. 3a gửi tới 1c bằng eBGP
2. 1c gửi thông tin nội bộ tới (1b, 1d, …) trong AS1 bằng iBGP
3. 2a nhận thông tin từ 1b bằng eBGP
128
3b
1d
3a
1c
2a
AS3
AS1
AS2
1a
2c
2b
1b
3c
eBGP session
iBGP session


![cn-lec-ch04 trang 128](../assets/cn-lec-ch04/p0128.webp)


## Trang 129 — Các thông điệp BGP cơ bản
<a id="p129"></a>

Các thông điệp BGP cơ bản
- OPEN:
- Thiết lập phiên trao đổi thông tin đường đi
- Sử dụng TCP, cổng 179
- NOTIFICATION: thông báo các sự kiện bất thường
- UPDATE:
- Thông báo về đường đi mới
- Thông báo về đường đi không còn khả dụng
- KEEPALIVE: thông báo duy trì kết nối TCP
- Kết nối của TCP cung cấp cho BGP là nửa duy trì (semi- persistent)
129


![cn-lec-ch04 trang 129](../assets/cn-lec-ch04/p0129.webp)


## Trang 130 — Phiên trao đổi thông tin của BGP
<a id="p130"></a>

Phiên trao đổi thông tin của BGP
130
OPEN: Thiết lập
kết nối TCP cổng 179
Trao đổi thông tin
đường đi đang có
Trao đổi thông điệp
UPDATE, NOTIFICATION
AS1
AS2
Duy trì kết nối
BGP session


![cn-lec-ch04 trang 130](../assets/cn-lec-ch04/p0130.webp)


## Trang 131
<a id="p131"></a>

5. Một số giao thức khác


![cn-lec-ch04 trang 131](../assets/cn-lec-ch04/p0131.webp)


## Trang 132
<a id="p132"></a>

5.1. DHCP


![cn-lec-ch04 trang 132](../assets/cn-lec-ch04/p0132.webp)


## Trang 133 — Giới thiệu chung
<a id="p133"></a>

Giới thiệu chung
- Dynamic Host Configuration Protocol
- Dịch vụ tầng ứng dụng cung cấp cấu hình địa chỉ IP cho các nút mạng:
- Địa chỉ IP
- Mặt nạ mạng
- Địa chỉ bộ đinh tuyến mặc định (default router, default gateway)
- Có thể địa chỉ máy chủ DNS phân giải tên miền
- Hoạt động theo mô hình client/server: client sử dụng các thông số địa chỉ IP do server cấp phát
133


![cn-lec-ch04 trang 133](../assets/cn-lec-ch04/p0133.webp)


## Trang 134 — Các thông điệp DHCP
<a id="p134"></a>

Các thông điệp DHCP
Client
- DHCP Discover: tìm
kiếm DHCP Server
- DHCP Request: đăng
ký sử dụng địa chỉ IP
- DHCP Release: giải
phóng địa chỉ IP đang
sử dụng
- DHCP Decline: Từ chối
địa chỉ IP được cấp
phát
Server
- DHCP Offer: Cung cấp
thông số cấu hình địa
chỉ IP
- DHCP ACK: Chấp nhận
đăng ký
- DHCP NAK: Từ chối
đăng ký
134


![cn-lec-ch04 trang 134](../assets/cn-lec-ch04/p0134.webp)


## Trang 135 — Cấp phát cấu hình mới (1)
<a id="p135"></a>

Cấp phát cấu hình mới (1)
- Bước 1: Client gửi thông điệp DHCP Discover lên mạng theo kiểu quảng bá
135
DHCP Discover
(broadcast)
Client
DHCP
Server 1
DHCP
Server 2
PC


![cn-lec-ch04 trang 135](../assets/cn-lec-ch04/p0135.webp)


## Trang 136 — Cấp phát cấu hình mới (2)
<a id="p136"></a>

Cấp phát cấu hình mới (2)
- Bước 2: Mỗi DHCP Server gửi lại một thông điệp
DHCP Offer
136
DHCP Offer
Client
DHCP
Server 1
DHCP
Server 2
PC
DHCP Offer


![cn-lec-ch04 trang 136](../assets/cn-lec-ch04/p0136.webp)


## Trang 137 — Cấp phát cấu hình mới (3)
<a id="p137"></a>

Cấp phát cấu hình mới (3)
- Bước 3: Client chọn một cấu hình từ các DHCP Offer nhận được và gửi thông điệp DHCP Request theo kiểu quảng bá để đăng ký
137
DHCP Request
(broadcast)
Client
DHCP
Server 1
DHCP
Server 2
PC


![cn-lec-ch04 trang 137](../assets/cn-lec-ch04/p0137.webp)


## Trang 138 — Cấp phát cấu hình mới (4)
<a id="p138"></a>

Cấp phát cấu hình mới (4)
- Bước 4: DHCP Server quản lý cấu hình được client đăng ký gửi thông điệp DHCP ACK chấp nhận
138
DHCP ACK
Client
DHCP
Server 1
DHCP
Server 2
PC


![cn-lec-ch04 trang 138](../assets/cn-lec-ch04/p0138.webp)


## Trang 139 — Gia hạn sử dụng
<a id="p139"></a>

Gia hạn sử dụng
- Mỗi cấu hình được sử dụng trong khoảng thời gian T, do đó client cần gia hạn thời gian sử dụng
1) Khi t = 0.5*T, client gửi DHCP Request tới DHCP Server để yêu cầu gia hạn
- Nếu có DHCP ACK chấp nhận, client sử dụng với chu kỳ mới
2) Nếu không có DHCP ACK từ (1), khi t = 0.875*T, client gửi
DHCP Request quảng bá
- Nếu có DHCP ACK chấp nhận, client sử dụng với chu kỳ mới
3) Nếu không có DHCP ACK từ (2), khi t = T, client gửi DHCP
Discover để yêu cầu cấu hình mới
139


![cn-lec-ch04 trang 139](../assets/cn-lec-ch04/p0139.webp)


## Trang 140 — DHCP Relay
<a id="p140"></a>

DHCP Relay
- DHCP Server nằm trên một mạng khác với client → các gói tin quảng bá không được bộ định tuyến chuyển tiếp
→ cài đặt DHCP Relay trên bộ định tuyến
140
DHCP Client Router DHCP Server
DHCP Discover (broadcast) DHCP Discover (unicast)
DHCP Offer
DHCP Offer
DHCP Request (broadcast) DHCP Request (unicast)
DHCP ACK/NAK
DHCP ACK/NAK


![cn-lec-ch04 trang 140](../assets/cn-lec-ch04/p0140.webp)


## Trang 141
<a id="p141"></a>

5.2. ICMP
141


![cn-lec-ch04 trang 141](../assets/cn-lec-ch04/p0141.webp)


## Trang 142 — Giới thiệu chung về ICMP
<a id="p142"></a>

Giới thiệu chung về ICMP
- Internet Control Message Protocol
- IP là giao thức không tin cậy, hướng không liên kết
- Thiếu các cơ chế hỗ trợ và kiểm soát lỗi → Phía gửi không biết gói tin có được truyền thành công
- ICMP được sử dụng ở tầng mạng để trao đổi thông tin: 2 chức năng chính
- Báo lỗi khi chuyển tiếp một gói tin IP không thành công
- Truy vấn thông tin trạng thái
- Gói tin ICMP được đóng gói vào trong gói tin IP:
142
IP header ICMP message


![cn-lec-ch04 trang 142](../assets/cn-lec-ch04/p0142.webp)


## Trang 143 — Khuôn dạng gói tin ICMP
<a id="p143"></a>

Khuôn dạng gói tin ICMP
- Type: dạng gói tin ICMP
- Code: Nguyên nhân gây lỗi
- Checksum
- Rest of header: Mỗi dạng có phần còn lại tương ứng, phụ thuộc vào Type và Code ()
143
Type Code Checksum
Rest of the header
Data
0 15 16 31
7 8


![cn-lec-ch04 trang 143](../assets/cn-lec-ch04/p0143.webp)


## Trang 144 — Một số dạng gói tin ICMP
<a id="p144"></a>

Một số dạng gói tin ICMP
144
ICMP Message Type
3
4
5
11
12
8 or 0
13 or 14
17 or 18
9 or 10
Error-reporting
messages
Query
messages
Destination Unreachable
Source quench
Redirection
Time exceeded
Parameter problem
Echo request or reply
Time stamp request or reply
Address mask request or reply
Router advertisement or solicitation


![cn-lec-ch04 trang 144](../assets/cn-lec-ch04/p0144.webp)


## Trang 145 — ICMP và các công cụ debug
<a id="p145"></a>

ICMP và các công cụ debug
- ICMP luôn hoạt động song trong suốt với người dùng
- Có thể sử dụng ICMP thông qua các công cụ debug. Ví dụ:
- ping
- traceroute
145


![cn-lec-ch04 trang 145](../assets/cn-lec-ch04/p0145.webp)


## Trang 146 — ping
<a id="p146"></a>

ping
- Tác dụng: Kiểm tra trạng thái kết nối với một nút mạng
- Cú pháp: ping host_address
- host_address là địa chỉ IP hoặc tên miền
- Hoạt động
- Bên gửi: Gửi gói tin ICMP Echo Request (Type = 8)
- Bên nhận: Trả gói tin ICMP Echo Reply (Type = 0)
- Trường dữ liệu chứa thời gian gửi gói tin
- Khi nhận được phản hồi thì tính được trễ khứ hồi (RTT
- Round trip time)
146


![cn-lec-ch04 trang 146](../assets/cn-lec-ch04/p0146.webp)


## Trang 147 — ping: Ví dụ
<a id="p147"></a>

ping: Ví dụ
C:\Documents and Settings\admin>ping www.yahoo.co.uk
Pinging www.euro.yahoo-eu1.akadns.net [217.12.3.11] with 32 bytes of data:
Reply from 217.12.3.11: bytes=32 time=600ms TTL=237
Reply from 217.12.3.11: bytes=32 time=564ms TTL=237
Reply from 217.12.3.11: bytes=32 time=529ms TTL=237
Reply from 217.12.3.11: bytes=32 time=534ms TTL=237
Ping statistics for 217.12.3.11:
Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
Minimum = 529ms, Maximum = 600ms, Average = 556ms
147


![cn-lec-ch04 trang 147](../assets/cn-lec-ch04/p0147.webp)


## Trang 148 — traceroute
<a id="p148"></a>

traceroute
- Cú pháp:
- Windows: tracert host_address
- Linux: traceroute host_address
- Bên gửi truyền gói tin UDP cho bên nhận
- Lượt thứ n có TTL = n
- Khi gói tin lượt gửi thứ n đến router thứ n:
- Router hủy gói tin
- Gửi một gói tin ICMP báo lỗi “Time exceeded” (Type = 11)
- Dữ liệu có chứa tên và địa chỉ IP của router
- Khi nhận được gói tin trả lời, bên gửi sẽ xác định được địa chỉ của router thứ n và tính ra RTT
148
3 probes
3 probes
3 probes


![cn-lec-ch04 trang 148](../assets/cn-lec-ch04/p0148.webp)


## Trang 149 — traceroute
<a id="p149"></a>

traceroute
Điều kiện kết thúc
- Gói tin đến được đích
- Đích trả về gói tin ICMP báo lỗi “Time exceeded”
- Khi nguồn nhận được gói tin ICMP này sẽ dừng lại
149


![cn-lec-ch04 trang 149](../assets/cn-lec-ch04/p0149.webp)


## Trang 150 — Traceroute: Ví dụ
<a id="p150"></a>

Traceroute: Ví dụ
150
C:\Documents and Settings\admin>tracert www.jaist.ac.jp
Tracing route to www.jaist.ac.jp [150.65.5.208] over a maximum of 30 hops:
1 1 ms <1 ms <1 ms 192.168.1.1
2 15 ms 14 ms 13 ms 210.245.0.42
3 13 ms 13 ms 13 ms 210.245.0.97
4 14 ms 13 ms 14 ms 210.245.1.1
5 207 ms 230 ms 94 ms pos8-2.br01.hkg04.pccwbtn.net [63.218.115.45]
6 * 403 ms 393 ms 0.so-0-1-0.XT1.SCL2.ALTER.NET [152.63.57.50]
7 338 ms 393 ms 370 ms 0.so-7-0-0.XL1.SJC1.ALTER.NET [152.63.55.106]
8 402 ms 404 ms 329 ms POS1-0.XR1.SJC1.ALTER.NET [152.63.55.113]
9 272 ms 288 ms 310 ms 193.ATM7-0.GW3.SJC1.ALTER.NET [152.63.49.29]
10 395 ms 399 ms 417 ms ve-4.foundry3.nezu.wide.ad.jp [203.178.138.244]
11 355 ms 356 ms 378 ms ve-3705.cisco2.komatsu.wide.ad.jp [203.178.136.193]
12 388 ms 398 ms 414 ms c76.jaist.ac.jp [203.178.138.174]
13 438 ms 377 ms 435 ms www.jaist.ac.jp [150.65.5.208]
Trace complete.


![cn-lec-ch04 trang 150](../assets/cn-lec-ch04/p0150.webp)


## Trang 151
<a id="p151"></a>

5.3. ARP
151


![cn-lec-ch04 trang 151](../assets/cn-lec-ch04/p0151.webp)


## Trang 152 — Địa chỉ MAC và ARP
<a id="p152"></a>

Địa chỉ MAC và ARP
- Address Resolution Protocol
- Tìm địa chỉ MAC (định danh tầng liên kết dữ liệu) của một nút mạng khi đã biết địa chỉ IP
- Tại sao cần ARP?
- Truyền tin trên tầng mạng dùng địa chỉ IP
- Truyền tin trên tầng liên kết dữ liệu dùng địa chỉ MAC
- Khi gửi: dữ liệu chuyển từ tầng mạng xuống tầng liên kết dữ liệu.
- Dữ liệu gửi trong mạng LAN: Máy nguồn cần phải biết địa chỉ
MAC của máy đích
- Dữ liệu gửi ra ngoài mạng LAN: Máy nguồn phải biết địa chỉ
MAC của bộ định tuyến mặc định
152


![cn-lec-ch04 trang 152](../assets/cn-lec-ch04/p0152.webp)


## Trang 153 — Hoạt động của ARP
<a id="p153"></a>

Hoạt động của ARP
- Mỗi nút trong sử dụng bảng ARP Table:
- Ánh xạ <Địa chỉ IP, Địa chỉ MAC, TTL)
- TTL: Thời gian giữ ánh xạ trong bảng
- Khi tìm địa chỉ MAC của một nút khác, nút mạng gửi quảng bá gói tin ARP Request lên trên mạng.
- Gói tin ARP Request chứa địa chỉ IP của nút cần tìm kiếm
- Nút mạng mang địa chỉ IP được hỏi sẽ gửi ARP Reply trả lời
153


![cn-lec-ch04 trang 153](../assets/cn-lec-ch04/p0153.webp)


## Trang 154 — Hoạt động của ARP – Ví dụ
<a id="p154"></a>

Hoạt động của ARP – Ví dụ
154
Host A: 10.0.0.1
MAC: 11-29-9C-E8-FF-11
Host B: 10.0.0.2
MAC: 12-29-9C-E8-FF-12
Host C: 10.0.0.3
MAC: 13-29-9C-E8-FF-13
ARP Request
(broadcast)
Who has 10.0.0.2?
Host A: 10.0.0.1
MAC: 11-29-9C-E8-FF-11
Host B: 10.0.0.2
MAC: 12-29-9C-E8-FF-12
Host C: 10.0.0.3
MAC: 13-29-9C-E8-FF-13
ARP Request
(broadcast)
Who has 10.0.0.2?
ARP Request
(broadcast)
Who has 10.0.0.2?
Host A: 10.0.0.1
MAC: 11-29-9C-E8-FF-11
Host B: 10.0.0.2
MAC: 12-29-9C-E8-FF-12
Host C: 10.0.0.3
MAC: 13-29-9C-E8-FF-13
ARP Reply (unicast)
10.0.0.2 is at 12-29-9C-E8-FF-12


![cn-lec-ch04 trang 154](../assets/cn-lec-ch04/p0154.webp)


## Trang 155 — Chuyển tiếp dữ liệu tới LAN khác
<a id="p155"></a>

Chuyển tiếp dữ liệu tới LAN khác
155
Ví dụ: Gửi dữ liệu từ A tới B qua router R
- A soạn một gói tin IP với địa chỉ nguồn là A, địa chỉ đích là B
- Gói tin chuyển xuống tầng liên kết dữ liệu: đóng gói thành khung tin tầng 2 với địa chỉ MAC nguồn là A, địa chỉ MAC đích là R
R
1A-23-F9-CD-06-9B
222.222.222.220
111.111.111.110
E6-E9-00-17-BB-4B
CC-49-DE-D0-AB-7D
111.111.111.112
111.111.111.111
74-29-9C-E8-FF-55
A
222.222.222.222
49-BD-D2-C7-56-2A
222.222.222.221
88-B2-2F-54-1A-0F
B
IP
Eth
Phy
IP src: 111.111.111.111
IP dest: 222.222.222.222
MAC src: 74-29-9C-E8-FF-55
MAC dest: E6-E9-00-17-BB-4B
Switc
h
Switc
h
Hình ảnh từ: “Computer Networking: A Top Down
Approach”, Jim Kurose


![cn-lec-ch04 trang 155](../assets/cn-lec-ch04/p0155.webp)


## Trang 156 — Chuyển tiếp dữ liệu tới LAN khác
<a id="p156"></a>

Chuyển tiếp dữ liệu tới LAN khác
156
R
1A-23-F9-CD-06-9B
222.222.222.220
111.111.111.110
E6-E9-00-17-BB-4B
CC-49-DE-D0-AB-7D
111.111.111.112
111.111.111.111
74-29-9C-E8-FF-55
A
222.222.222.222
49-BD-D2-C7-56-2A
222.222.222.221
88-B2-2F-54-1A-0F
B
IP
Eth
Phy
❖ Khung tin được chuyển từ A tới R
IP
Eth
Phy
❖ Tại R: khung tin được bóc bỏ header, chuyển lên cho tầng mạng dưới dạng một gói tin IP
MAC src: 74-29-9C-E8-FF-55
MAC dest: E6-E9-00-17-BB-4B
IP src: 111.111.111.111
IP dest: 222.222.222.222
IP src: 111.111.111.111
IP dest: 222.222.222.222
Hình ảnh từ: “Computer Networking: A Top Down
Approach”, Jim Kurose


![cn-lec-ch04 trang 156](../assets/cn-lec-ch04/p0156.webp)


## Trang 157 — Chuyển tiếp dữ liệu tới LAN khác
<a id="p157"></a>

Chuyển tiếp dữ liệu tới LAN khác
157
R
1A-23-F9-CD-06-9B
222.222.222.220
111.111.111.110
E6-E9-00-17-BB-4B
CC-49-DE-D0-AB-7D
111.111.111.112
111.111.111.111
74-29-9C-E8-FF-55
A
222.222.222.222
49-BD-D2-C7-56-2A
222.222.222.221
88-B2-2F-54-1A-0F
B
IP src: 111.111.111.111
IP dest: 222.222.222.222
❖ R chuyển tiếp gói tin với địa chỉ IP nguồn là A, IP đích là B
❖ Gói tin chuyển xuống tầng liên kết dữ liệu: đóng gói thành khung tin tầng 2 với địa chỉ MAC nguồn là R, địa chỉ MAC đích là B
MAC src: 1A-23-F9-CD-06-9B
MAC dest: 49-BD-D2-C7-56-2A
IP
Eth
Phy
IP
Eth
Phy
Hình ảnh từ: “Computer Networking: A Top Down
Approach”, Jim Kurose


![cn-lec-ch04 trang 157](../assets/cn-lec-ch04/p0157.webp)


## Trang 158 — Còn rất nhiều vấn đề về tầng mạng
<a id="p158"></a>

Còn rất nhiều vấn đề về tầng mạng
- Giao thức IPv6
- Mobile IP
- Định tuyến trên mạng cáp quang
- Định tuyến trên mạng không dây
- Broadcast và Multicast
- An toàn bảo mật thông tin tầng mạng
- An toàn bảo mật cho các giao thức định tuyến...
158


![cn-lec-ch04 trang 158](../assets/cn-lec-ch04/p0158.webp)


## Trang 159 — Tài liệu tham khảo
<a id="p159"></a>

Tài liệu tham khảo
- Keio University
- “Computer Networking: A Top Down Approach”, J.Kurose
- “Computer Network”, Berkeley University
159


![cn-lec-ch04 trang 159](../assets/cn-lec-ch04/p0159.webp)
