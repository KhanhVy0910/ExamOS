# asset-v1_SoICT+IT3080+TungBT+type@asset+block@IT3080_Chap05.pdf

- doc_id: `cn-lec-ch05`
- nguồn: `computer-networks/lectures/asset-v1_SoICT+IT3080+TungBT+type@asset+block@IT3080_Chap05.pdf`
- loại: slides
- số trang: 76
- origin: extracted (tự động, nguyên văn)


## Trang 1 — Chương 5
<a id="p1"></a>

Chương 5
Tầng giao vận
1


![cn-lec-ch05 trang 1](../assets/cn-lec-ch05/p0001.webp)


## Trang 2
<a id="p2"></a>

1. Tổng quan về tầng giao vận
2


![cn-lec-ch05 trang 2](../assets/cn-lec-ch05/p0002.webp)


## Trang 3 — Vị trí trong kiến trúc TCP/IP
<a id="p3"></a>

Vị trí trong kiến trúc TCP/IP
3
Application
(HTTP, Mail, …)
Transport
(UDP, TCP …)
Network
(IP, ICMP…)
Datalink
(Ethernet, ADSL…)
Physical
(bits…)
Hỗ trợ các ứng dụng trên mạng
Điều khiển truyền dữ liệu giữa các tiến trình của tầng ứng dụng
Chọn đường và chuyển tiếp gói tin giữa
các máy, các mạng
Hỗ trợ việc truyền thông cho các thành
phần kế tiếp trên cùng 1 mạng
Truyền và nhận dòng bit trên đường
truyền vật lý


![cn-lec-ch05 trang 3](../assets/cn-lec-ch05/p0003.webp)


## Trang 4 — Tổng quan về tầng giao vận (1)
<a id="p4"></a>

Tổng quan về tầng giao vận (1)
- Cung cấp phương tiện truyền
giữa các ứng dụng cuối
- Các ứng dụng là các tiến trình
chạy trên các máy.
- Bên gửI:
- Nhận dữ liệu từ ứng dụng
- Đặt dữ liệu vào các gói tin và
chuyển cho tầng mạng
- Nếu dữ liệu quá lớn, nó sẽ được
chia làm nhiều phần và đặt vào
nhiều gói tin khác nhau
- Bên nhận:
- Nhận các gói tin từ tầng mạng
- Tập hợp dữ liệu và chuyển lên
cho ứng dụng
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


![cn-lec-ch05 trang 4](../assets/cn-lec-ch05/p0004.webp)


## Trang 5 — Tổng quan về tầng giao vận (2)
<a id="p5"></a>

Tổng quan về tầng giao vận (2)
- Được cài đặt trên các hệ
thống cuối
- Không cài đặt trên các
routers, switch…
- Hai dạng dịch vụ giao vận
- Tin cậy, hướng liên kết, e.g
TCP
- Không tin cậy, không liên
kết, e.g. UDP
5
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
application
transport
network
data link
physical


![cn-lec-ch05 trang 5](../assets/cn-lec-ch05/p0005.webp)


## Trang 6 — Tại sao lại cần 2 loại dịch vụ?
<a id="p6"></a>

Tại sao lại cần 2 loại dịch vụ?
- Các yêu cầu đến từ tầng ứng dụng là đa dạng
- Các ứng dụng cần dịch vụ với 100% độ tin cậy như mail, web…
- Sử dụng dịch vụ của TCP
- Các ứng dụng cần chuyển dữ liệu nhanh, có khả năng chịu lỗi, e.g. VoIP, Video Streaming
- Sử dụng dịch vụ của UDP
6


![cn-lec-ch05 trang 6](../assets/cn-lec-ch05/p0006.webp)


## Trang 7 — Ứng dụng và dịch vụ giao vận
<a id="p7"></a>

Ứng dụng và dịch vụ giao vận
7
Ứng dụng
e-mail
remote terminal access
Web
file transfer
streaming multimedia
Internet telephony
Giao thức
ứng dụng
SMTP
Telnet
HTTP
FTP
giao thức riêng
(e.g. RealNetworks)
giao thức riêng
(e.g., Vonage,Dialpad)
Giao thức
giao vận
TCP
TCP
TCP
TCP
TCP or UDP
thường là UDP


![cn-lec-ch05 trang 7](../assets/cn-lec-ch05/p0007.webp)


## Trang 8 — Cung cấp dịch vụ cho tầng ứng dụng
<a id="p8"></a>

Cung cấp dịch vụ cho tầng ứng dụng
- Socket là đối tượng dịch vụ mà tầng giao vận cung cấp cho tiến trình ứng dụng.
- Phía gửi: Ứng dụng ghi dữ liệu cần gửi vào socket
- Tầng giao vận chuyển dữ liệu từ socket phía gửi tới socket phía nhận
- Phía nhận: Ứng dụng đọc dữ liệu trong socket
8


![cn-lec-ch05 trang 8](../assets/cn-lec-ch05/p0008.webp)


## Trang 9 — Dồn kênh/phân kênh - Mux/Demux
<a id="p9"></a>

Dồn kênh/phân kênh - Mux/Demux
9
process
socket
Sử dụng thông tin trên tiêu
đề gói tin để gửi dữ liệu tới
đúng socket
Nhận: Phân kênh
Nhận dữ liệu từ các tiến trình
tầng ứng dụng khác nhau (qua
socket), đóng gói theo giao
thức tầng giao vận và gửi trên
liên kết mạng
Gửi: Dồn kênh
transport
application
physical
link
network
P3
P1
transport
application
physical
link
network
P4
transport
application
physical
link
network
P2


![cn-lec-ch05 trang 9](../assets/cn-lec-ch05/p0009.webp)


## Trang 10 — Mux/Demux hoạt động ntn?
<a id="p10"></a>

Mux/Demux hoạt động ntn?
- Số hiệu cổng ứng dụng/dịch vụ
(Port Number): một số nguyên 16
bit là định danh được dùng tại
tầng giao vận
- Socket được xác định bởi (Địa
chỉ IP, Giao thức giao vận, Số
hiệu cổng ứng dụng)
- Trên tiêu đề gói tin có:
- Địa chỉ IP nguồn
- Địa chỉ IP đích
- Số hiệu cổng nguồn
- Số hiệu cổng đích
→ tại tầng giao vận ở phía nhận,
dữ liệu gửi tới đúng socket xác
định theo số hiệu cổng đích
10
source port # dest port #
32 bits
segment of
application data
(payload)
other header fields
source IP address
destination IP address
(other header fields)
Network Transport Application


![cn-lec-ch05 trang 10](../assets/cn-lec-ch05/p0010.webp)


## Trang 11
<a id="p11"></a>

2. Giao thức UDP
11


![cn-lec-ch05 trang 11](../assets/cn-lec-ch05/p0011.webp)


## Trang 12 — Đặc điểm chung
<a id="p12"></a>

Đặc điểm chung
- Giao thức hướng không kết nối (connectionless)
- Không tin cậy, gửi các gói tin một cách rời rạc:
- Phía nguồn gửi dữ liệu nhanh nhất, nhiều nhất có thể
- Truyền tin “best-effort”: chỉ gửi 1 lần với khả năng tốt nhất, không đảm bảo thành công và đúng thứ tự
- Vì sao cần UDP?
- Không cần thiết lập liên kết (giảm độ trễ)
- Đơn giản: Không cần lưu lại trạng thái liên kết ở bên gửi và bên nhận
- Phần đầu đoạn tin nhỏ
- UDP có những chức năng cơ bản gì?
- Dồn kênh/phân kênh
- Phát hiện lỗi bit bằng checksum
12


![cn-lec-ch05 trang 12](../assets/cn-lec-ch05/p0012.webp)


## Trang 13 — Khuôn dạng bức tin (datagram)
<a id="p13"></a>

Khuôn dạng bức tin (datagram)
- UDP sử dụng đơn vị dữ
liệu gọi là –datagram
(bức tin)
13
source port # dest port #
32 bits
Application
data
(message)
Khuôn dạng đơn vị
dữ liệu của UDP
length checksum
Độ dài toàn
bộ bức tin
tính theo byte


![cn-lec-ch05 trang 13](../assets/cn-lec-ch05/p0013.webp)


## Trang 14 — Ứng dụng truyền dữ liệu bằng UDP
<a id="p14"></a>

Ứng dụng truyền dữ liệu bằng UDP
14
P1
UDP socket
1. Gửi dữ liệu
(ghi vào socket)
2. Lấy dữ liệu ứng dụng
từ socket
3. Đóng gói dữ liệu vào
các gói tin UDP
4. Gửi liên tục các gói
tin (chuyển xuống tầng
mạng)
Tầng ứng dụng
Tầng giao vận
Tầng liên mạng
Địa chỉ IP: A
P2
UDP socket
Đọc dữ liệu từ
socket
5. Nhận dữ liệu từ tầng
mạng
6. Xử lý tiêu đề UDP
7. Nếu gói tin không lỗi,
đưa dữ liệu ứng dụng
vào socket
Tầng ứng dụng
Tầng giao vận
Tầng liên mạng
Địa chỉ IP: B
Số hiệu cổng
ứng dụng: X
Số hiệu cổng
ứng dụng: Y
Phía gửi Phía nhận
Src
port: X
Dst
port: Y
Data
Src
addr: A
Dst
addr: B
Src port: X Dst port: Y
Src
addr: A
Dst
addr: B
Src port: X Dst port: Y
Src
port: X
Dst
port: Y
Data


![cn-lec-ch05 trang 14](../assets/cn-lec-ch05/p0014.webp)


## Trang 15 — Các vấn đề của UDP
<a id="p15"></a>

Các vấn đề của UDP
- Không có kiểm soát tắc nghẽn
- Làm Internet bị quá tải
- Không bảo đảm được độ tin cậy
- Các ứng dụng phải cài đặt cơ chế tự kiểm soát độ tin cậy
- Việc phát triển ứng dụng sẽ phức tạp hơn
15


![cn-lec-ch05 trang 15](../assets/cn-lec-ch05/p0015.webp)


## Trang 16
<a id="p16"></a>

3. Giao thức TCP
16


![cn-lec-ch05 trang 16](../assets/cn-lec-ch05/p0016.webp)


## Trang 17 — 3.1. Khái niệm về truyền thông
<a id="p17"></a>

3.1. Khái niệm về truyền thông
tin cậy
Truyền thông tin cậy: đảm bảo dữ liệu được truyền đi thành công
Tất cả dữ liệu được tới đích theo đúng thứ tự và không có lỗi
17


![cn-lec-ch05 trang 17](../assets/cn-lec-ch05/p0017.webp)


## Trang 18 — Kênh có lỗi bit, không bị mất tin
<a id="p18"></a>

Kênh có lỗi bit, không bị mất tin
- Phát hiện lỗi : Sử dụng checksum
- Làm thế nào để báo cho bên gửi?
- ACK (acknowledgements): gói tin được nhận thành công
- NAK (negative acknowledgements): gói tin bị lỗi
- Phản ứng của bên gửi?
- Truyền lại nếu là NAK
18


![cn-lec-ch05 trang 18](../assets/cn-lec-ch05/p0018.webp)


## Trang 19 — Hoạt động
<a id="p19"></a>

Hoạt động
19
Sender Receiver
send pkt
pkt is corrupted
send NAK
rcv ACK
send next
packet
rcv NAK
resend pkt
pkt is OK
send ACK
stop-and-wait


![cn-lec-ch05 trang 19](../assets/cn-lec-ch05/p0019.webp)


## Trang 20 — Lỗi báo nhận ACK/NAK
<a id="p20"></a>

Lỗi báo nhận ACK/NAK
- Cần truyền lại gói tin
20
Sender Receiver
send pkt
pkt is OK
send ACK
rcv ???
resend pkt
rcv ACK
send next
packet
pkt is corrupted
send NAK


![cn-lec-ch05 trang 20](../assets/cn-lec-ch05/p0020.webp)


## Trang 21 — Lỗi báo nhận ACK/NAK
<a id="p21"></a>

Lỗi báo nhận ACK/NAK
- Cần truyền lại gói tin
- Cần xử lý lặp gói tin
21
Sender Receiver
send pkt
pkt is duplicated
(don’t know)
send ACK
rcv ???
resend pkt
rcv ACK
send next
packet
pkt is OK
send ACK


![cn-lec-ch05 trang 21](../assets/cn-lec-ch05/p0021.webp)


## Trang 22 — Đánh số thứ tự cho gói tin
<a id="p22"></a>

Đánh số thứ tự cho gói tin
- Cần xử lý lặp gói tin: thêm số thứ tự cho gói tin
22
Sender Receiver
send pkt0
pkt0 is duplicated
(same seq. no.)
send ACK
rcv ???
resend pkt0
rcv ACK
send next
packet
pkt0 is OK
send ACK


![cn-lec-ch05 trang 22](../assets/cn-lec-ch05/p0022.webp)


## Trang 23 — Giải pháp không dùng NAK
<a id="p23"></a>

Giải pháp không dùng NAK
23
Time Time
Sender Receiver
send pkt0
pkt1 is OK
send ACK1
rcv ACK0
send pkt1
rcv ACK1
send pkt2
pkt0 is OK
send ACK0
pkt2 is corrupted
send ACK1
rcv ACK1
resend pkt2
Gói tin nhận
được lỗi →
gửi lại ACK
trước đó
Nhận được
ACK với Seq#
không đổi →
gửi lại gói tin


![cn-lec-ch05 trang 23](../assets/cn-lec-ch05/p0023.webp)


## Trang 24 — Kênh có lỗi bit và mất gói tin
<a id="p24"></a>

Kênh có lỗi bit và mất gói tin
- Dữ liệu và ACK có thể bị mất
- Nếu không nhận được ACK?
- Truyền lại như thế nào?
- Timeout!
- Thời gian chờ là bao lâu?
- Ít nhất là 1 RTT (Round Trip Time)
- Mỗi gói tin gửi đi cần 1 timer
- Nếu gói tin vẫn đến đích và ACK bị mất?
- Dùng số hiệu gói tin
24


![cn-lec-ch05 trang 24](../assets/cn-lec-ch05/p0024.webp)


## Trang 25 — Minh họa
<a id="p25"></a>

Minh họa
25
sender receiver
rcv pkt1
rcv pkt2
send ack0
send ack1
send ack2
rcv ack0
send pkt2
send pkt1
rcv ack1
send pkt0
rcv pkt0
pkt0
pkt2
pkt1
ack1
ack0
ack2
(a) Không có mất gói tin
sender receiver
rcv pkt1
rcv pkt2
send ack0
send ack1
send ack2
rcv ack0
send pkt2
send pkt1
rcv ack1
send pkt0
rcv pkt0
pkt0
pkt2
ack1
ack0
ack2
(b) mất gói tin gửi đi
pkt1
X
loss
pkt1
timeout
resend pkt1


![cn-lec-ch05 trang 25](../assets/cn-lec-ch05/p0025.webp)


## Trang 26 — Minh họa
<a id="p26"></a>

Minh họa
26
rcv pkt1
send ack1
(detect duplicate)
pkt1
sender receiver
rcv pkt1
rcv pkt2
send ack0
send ack1
send ack2
rcv ack0
send pkt2
send pkt1
rcv ack1
send pkt0
rcv pkt0
pkt0
pkt2
ack1
ack0
ack2
(c) mất ACK báo nhận
ack1
X
loss
pkt1
timeout
resend pkt1
rcv pkt1
send ack1
(detect duplicate)
pkt1
sender receiver
rcv pkt1
send ack0
rcv ack0
send pkt1
send pkt0
rcv pkt0
pkt0
ack0
(d) timeout sớm/ACK tới trễ
pkt1
timeout
resend pkt1
ack1
send ack1
send pkt2
rcv ack1
pkt2
ack1
ack2
send pkt2
rcv ack1 pkt2
rcv pkt2
send ack2
ack2
rcv pkt2
send ack2
(detect duplicate)
Hiểu nhầm đây là ack cho
gói tin pkt1 gửi lại trước đó
Hiểu nhầm đây là
ack báo lỗi pkt2


![cn-lec-ch05 trang 26](../assets/cn-lec-ch05/p0026.webp)


## Trang 27 — Hiệu năng của stop-and-wait
<a id="p27"></a>

Hiệu năng của stop-and-wait
27
bit đầu tiên được gửi đi t = 0
sender
time
RTT
bit cuối cùng được gửi đi t = L / R
Nhận được ACK, gửi gói tiếp theo
t = RTT + L / R
time
L: Kích thước gói tin
R: Băng thông
RTT: Round trip time
*(công thức chép lại từ ảnh trang)*
$performance=\dfrac{L/R}{RTT+L/R}$
receiver
bit đầu tiên tới đích
bit cuối cùng tới đích


![cn-lec-ch05 trang 27](../assets/cn-lec-ch05/p0027.webp)


## Trang 28 — Pipeline
<a id="p28"></a>

Pipeline
- Gửi liên tục một lượng hữu hạn các gói tin mà không cần chờ ACK
- Số thứ tự các gói tin phải tăng dần
- Dữ liệu gửi đi chờ sẵn ở bộ đệm gửi
- Dữ liệu tới đích chờ ở bộ đệm nhận
28


![cn-lec-ch05 trang 28](../assets/cn-lec-ch05/p0028.webp)


## Trang 29 — Hiệu năng của pipeline
<a id="p29"></a>

Hiệu năng của pipeline
29
sender receiver
RTT
bit cuối cùng được gửi đi L / R
Nhận được ACK, gửi gói tiếp theo
RTT + L / R
time time
L: Kích thước gói tin
R: Băng thông
RTT: Round trip time
n: Số gói tin gửi liên tục
*(công thức chép lại từ ảnh trang)*
$performance=\dfrac{n\cdot L/R}{RTT+L/R}$
bit đầu tiên được gửi đi 0
các gói tin tới
đích


![cn-lec-ch05 trang 29](../assets/cn-lec-ch05/p0029.webp)


## Trang 30 — Selective Repeat
<a id="p30"></a>

Selective Repeat
- Gửi: chỉ gửi gói tin trong cửa sổ gửi
- Nhận: chỉ nhận gói tin trong cửa sổ nhận
- Sử dụng bộ đệm để lưu tạm thời các gói tin tới chưa đúng thứ tự
30
đã gửi,
đã nhận ACK
đã gửi,
chưa nhận
ACK
đang gửi
chưa gửi
#Seq
Cửa sổ gửi
kích thước Swnd
#Seq
Cửa sổ nhận
kích thước Rwnd đã nhận đúng
thứ tự
chưa nhận
đã nhận,
chưa đúng thứ
tự


![cn-lec-ch05 trang 30](../assets/cn-lec-ch05/p0030.webp)


## Trang 31 — Selective Repeat
<a id="p31"></a>

Selective Repeat
Bên gửi
- Chỉ gửi gói tin trong cửa sổ
gửi
- Dùng 1 timer cho mỗi gói
tin trong cửa sổ
- Nếu timeout cho gói tin
pkti chỉ gửi lại pkti
- Nhận được ACKi:
- Đánh dấu pkti đã có ACK
- Nếu i là giá trị nhỏ nhất trong
các gói tin chưa nhận ACK,
dịch cửa sổ sang vị trí gói tin
tiếp theo chưa nhận ACK
Bên nhận
- Chỉ nhận gói tin trong cửa
sổ nhận
- Nhận pkti:
- Gửi lại ACKi
- Không đúng thứ tự: đưa vào
bộ đệm
- Đúng thứ tự: chuyển cho
tầng ứng dụng cùng với các
gói tin trong bộ đệm đã trở
thành đúng thứ tự sau khi
nhận pkti
31


![cn-lec-ch05 trang 31](../assets/cn-lec-ch05/p0031.webp)


## Trang 32 — Selective Repeat
<a id="p32"></a>

Selective Repeat
32
Điều gì xảy ra nếu kích
thước cửa số lớn hơn ½
giá trị Seq# lớn nhất?
send pkt0
send pkt1
send pkt2
send pkt3
(wait)
sender receiver
receive pkt0, send ack0
receive pkt1, send ack1
receive pkt3, buffer,
send ack3
rcv ack0, send pkt4
rcv ack1, send pkt5
pkt 2 timeout
send pkt2
Xloss
receive pkt4, buffer,
send ack4
receive pkt5, buffer,
send ack5
rcv pkt2; deliver pkt2,
pkt3, pkt4, pkt5; send ack2
record ack3 arrived
0 1 2 3 4 5 6 7 8
sender window (N=4)
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8
record ack4 arrived
record ack5 arrived
Điều gì xảy ra nếu ack2 tới bên gửi


![cn-lec-ch05 trang 32](../assets/cn-lec-ch05/p0032.webp)


## Trang 33 — Kích thước cửa sổ quá lớn
<a id="p33"></a>

Kích thước cửa sổ quá lớn
- Giả sử Seq# = {0, 1 , 2 ,3}
- Kích thước cửa sổ: 3
- Phía nhận không phân biệt
được 2 trường hợp
- Trong trường hợp b, gói tin
pkt0 gửi lại được bên nhận
coi như gói tin mới, đưa vào
bộ đệm chờ xử lý
33
receiver
sender
0 1 2 3 0 1 2
0 1 2 3 0 1 2
0 1 2 3 0 1 2
pkt0
pkt1
pkt2
0 1 2 3 0 1 2
pkt0
0 1 2 3 0 1 2
0 1 2 3 0 1 2
0 1 2 3 0 1 2
Sẽ chấp nhận gói tin có
seq number = 0
0 1 2 3 0 1 2 pkt3
(a) pkt0 là gói tin mới
0 1 2 3 0 1 2
0 1 2 3 0 1 2
0 1 2 3 0 1 2
pkt0
pkt1
pkt2
0 1 2 3 0 1 2 pkt0
timeout
retransmit pkt0
0 1 2 3 0 1 2
0 1 2 3 0 1 2
0 1 2 3 0 1 2
X
X
X
Sẽ chấp nhận gói tin có
seq number = 0
(b) pkt0 là gói tin bị lặp
receiver
sender


![cn-lec-ch05 trang 33](../assets/cn-lec-ch05/p0033.webp)


## Trang 34 — Go-back-N
<a id="p34"></a>

Go-back-N
34
Bên gửi
- Chỉ gửi gói tin trong cửa sổ.
Chỉ dùng 1 bộ đếm (timer) cho
gói tin đầu tiên trong cửa sổ
- Nếu nhận được ACKi, dịch
cửa sổ sang vị trí (i+1). Đặt lại
timer
- Nếu timeout cho gói tin pkti gửi
lại tất cả gói tin trong cửa sổ
Bên nhận
- Gửi ACKi cho gói tin pkti đã
nhận được theo thứ tự
- Gói tin đến không theo thứ
tự: hủy gói tin và gửi lại
ACK của gói tin gần nhất
còn đúng thứ tự
đã gửi,
đã nhận ACK
đã gửi,
chưa nhận
ACK
đang gửi
chưa gửi
#Seq
Cửa sổ gửi
kích thước Swnd


![cn-lec-ch05 trang 34](../assets/cn-lec-ch05/p0034.webp)


## Trang 35 — Go-back-N
<a id="p35"></a>

Go-back-N
35
send pkt0
send pkt1
send pkt2
send pkt3
(wait)
sender receiver
receive pkt0, send ack0
receive pkt1, send ack1
receive pkt3, discard,
(re)send ack1
rcv ack0, send pkt4
rcv ack1, send pkt5
pkt 2 timeout
send pkt2
send pkt3
send pkt4
send pkt5
Xloss
receive pkt4, discard,
(re)send ack1
receive pkt5, discard,
(re)send ack1
rcv pkt2, deliver, send ack2
rcv pkt3, deliver, send ack3
rcv pkt4, deliver, send ack4
rcv pkt5, deliver, send ack5
ignore duplicate ACK
0 1 2 3 4 5 6 7 8
sender window (N=4)
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8
0 1 2 3 4 5 6 7 8


![cn-lec-ch05 trang 35](../assets/cn-lec-ch05/p0035.webp)


## Trang 36
<a id="p36"></a>

3.2. Hoạt động của TCP
36


![cn-lec-ch05 trang 36](../assets/cn-lec-ch05/p0036.webp)


## Trang 37 — Tổng quan về TCP
<a id="p37"></a>

Tổng quan về TCP
- Giao thức hướng liên kết
- Bắt tay ba bước
- Giao thức truyền dữ liệu theo dòng byte (byte stream), tin cậy
- Sử dụng vùng đệm
- Truyền theo kiểu pipeline
- Tăng hiệu quả
- Kiểm soát luồng
- Bên gửi không làm quá tải bên nhận
- Kiểm soát tắc nghẽn
- Việc truyền dữ liệu không nên làm tắc nghẽn mạng
37


![cn-lec-ch05 trang 37](../assets/cn-lec-ch05/p0037.webp)


## Trang 38 — Khuôn dạng đoạn tin - TCP segment
<a id="p38"></a>

Khuôn dạng đoạn tin - TCP segment
38
source port # dest port #
32 bits
application
data
(variable length)
sequence number
acknowledgement number
Receive window
Urg data pnter
checksum
F
S
R
P
A
U
head
len
not
used
Options (variable length)
URG: Dữ liệu khẩn
ACK: ACK #
PSH: Chuyển dữ liệu
ngay
RST, SYN, FIN:
Ký hiệu cho các
gói tin đặc biệt
-Số lượng bytes
có thế nhận
- Điều khiển luồng
- Dùng để truyền dữ
liệu tin cậy
- Tính theo bytes


![cn-lec-ch05 trang 38](../assets/cn-lec-ch05/p0038.webp)


## Trang 39 — TCP cung cấp dịch vụ tin cậy ntn?
<a id="p39"></a>

TCP cung cấp dịch vụ tin cậy ntn?
- Kiểm soát lỗi dữ liệu: checksum
- Kiểm soát mất gói tin: phát lại khi có time-out
- Kiểm soát dữ liệu đã được nhận chưa:
- Seq. #
- Ack. #
- Chu trình làm việc của TCP:
- Thiết lập liên kết
- Bắt tay ba bước
- Truyền/nhận dữ liệu: có thể thực hiện đồng thời(duplex) trên liên kết
- Đóng liên kết
39
Cơ chế báo nhận


![cn-lec-ch05 trang 39](../assets/cn-lec-ch05/p0039.webp)


## Trang 40 — Thiết lập liên kết TCP : Giao thức bắt tay 3 bước
<a id="p40"></a>

Thiết lập liên kết TCP : Giao thức bắt tay 3 bước
- Bước 1: A gửi SYN cho B
- chỉ ra giá trị khởi tạo seq #
của A
- không có dữ liệu
- Bước 2: B nhận SYN, trả lời
bằng SYNACK
- B khởi tạo vùng đệm
- chỉ ra giá trị khởi tạo seq. #
của B
- Bước 3: A nhận SYNACK, trả
lời ACK, có thể kèm theo dữ
liệu
40
A B
SYN_SENT
SYN_RCVD
ESTABLISHED
ESTABLISHED


![cn-lec-ch05 trang 40](../assets/cn-lec-ch05/p0040.webp)


## Trang 41 — Cơ chế báo nhận
<a id="p41"></a>

Cơ chế báo nhận
41
sequence number:
- Thứ tự byte đầu tiên trên
payload của gói tin
(segment)
acknowledgement number:
- Thứ tự của byte muốn
nhận source port # dest port #
sequence number
acknowledgement number
checksum
rwnd
urg pointer
Gói tin báo nhận
A
đã gửi
đã nhận
ACK
đã gửi
chưa nhận
ACK
đang
gửi
chưa
gửi
Seq.no.
source port # dest port #
sequence number
acknowledgement number
checksum
rwnd
urg pointer
Gói tin gửi đi ở phía gửi


![cn-lec-ch05 trang 41](../assets/cn-lec-ch05/p0041.webp)


## Trang 42 — Cơ chế báo nhận – Ví dụ
<a id="p42"></a>

Cơ chế báo nhận – Ví dụ
42
Seq. no.
- Số hiệu của byte
đầu tiên của đoạn
tin trong dòng dữ
liệu
ACK no.
- Số hiệu byte đầu
tiên mong muốn
nhận từ đối tác
Host A Host B
User
types
‘computer’
host ACKs
receipt
Gửi ACK
báo nhận
time
User
types
‘network’
ACK no. = Seq. no. + Kích thước gói tin


![cn-lec-ch05 trang 42](../assets/cn-lec-ch05/p0042.webp)


## Trang 43 — Phát lại trong TCP: Gói tin bị lỗi bit
<a id="p43"></a>

Phát lại trong TCP: Gói tin bị lỗi bit
43
Host B
Host A
Seq=92, 8 bytes of data
Seq=92, 8 bytes of data
ACK=100
Gói tin bị lỗi
→ Hủy gói tin.
X
ACK= 92


![cn-lec-ch05 trang 43](../assets/cn-lec-ch05/p0043.webp)


## Trang 44 — Phát lại trong TCP: Mất gói tin
<a id="p44"></a>

Phát lại trong TCP: Mất gói tin
44
mất gói tin
Host B
Host A
Seq=92, 8 bytes of data
Seq=92, 8 bytes of data
X
timeout
ACK=100
timeout
mất ACK
Host B
Host A
Seq=92, 8 bytes of data
ACK=100
Seq=92, 8 bytes of data
X
timeout
ACK=100
timeout


![cn-lec-ch05 trang 44](../assets/cn-lec-ch05/p0044.webp)


## Trang 45 — Báo nhận và hồi phục nhanh
<a id="p45"></a>

Báo nhận và hồi phục nhanh
- Thời gian timeout khá dài có
thể làm giảm hiệu năng khi
truyền ở chế độ pipeline:
- Các gói tin tới sau gói tin bị mất
phải chờ trong bộ đệm
- Cơ chế hồi phục nhanh:
- Bên nhận: Khi nhận gói tin
không đúng thứ tự, gửi báo
nhận lặp lại ACK# (duplicate
ACK) của gói tin còn đúng thứ
tự trước đó.
- Bên gửi: Nếu nhận được thêm
3 gói ACK trùng lặp, gửi lại ngay
gói tin mà không chờ time-out
45
X
Host B
Host A
Seq=92, 8 bytes of data
ACK=100
timeout
ACK=100
ACK=100
ACK=100
Seq=100, 20 bytes of data
Seq=100, 20 bytes of data
Seq=120


![cn-lec-ch05 trang 45](../assets/cn-lec-ch05/p0045.webp)


## Trang 46 — Đóng liên kết
<a id="p46"></a>

Đóng liên kết
46
FIN_WAIT_2
CLOSE_WAIT
FIN, seq=y
ACK, ACKnum=y+1
ACK, ACKnum=x+1
đợi nhận FIN
từ server
có thể tiếp tục
gửi dữ liệu
ngừng gửi dữ liệu
LAST_ACK
CLOSED
TIMED_WAIT
đợi trong
2 x thời gian gửi MSS
CLOSED
FIN_WAIT_1 FIN, seq=x
không gửi tiếp
nhưng vẫn nhận
dữ liệu
close(socket)
A state B state
ESTABLISHED
ESTABLISHED
A B


![cn-lec-ch05 trang 46](../assets/cn-lec-ch05/p0046.webp)


## Trang 47 — Chu trình sống của TCP (đơn giản hóa)
<a id="p47"></a>

Chu trình sống của TCP (đơn giản hóa)
47
SYN_SENT
FIN_WAIT_1
FIN_WAIT_2 ESTABLISHED
Receive ACK
Send nothing
Receive SYN/ACK
Send ACK
CLOSED
TIME_WAIT
CLOSED
LISTEN
LAST_ACK
SYN_RCVD
CLOSE_WAIT
ESTABLISHED
Receive SYN
Send SYN/ACK
Receive ACK
Send nothing
Receive FIN
Send ACK
Send FIN
Receive ACK
Send nothing
Server application
Creates a listen socket
Send SYN
Send FIN
Wait
Receive FIN
Send ACK
Client application
Initiates close connection


![cn-lec-ch05 trang 47](../assets/cn-lec-ch05/p0047.webp)


## Trang 48 — Ứng dụng truyền dữ liệu bằng TCP (1)
<a id="p48"></a>

Ứng dụng truyền dữ liệu bằng TCP (1)
48
P1
TCP socket
1. Yêu cầu thiết
lập liên kết
1.1. Gửi gói tin SYN
(chuyển xuống tầng
mạng)
Tầng ứng dụng
Tầng giao vận
Tầng liên mạng
Địa chỉ IP: A
P2
TCP socket
1.2. Nhận dữ liệu từ
tầng mạng
1.3. Xử lý tiêu đề TCP
Tầng ứng dụng
Tầng giao vận
Tầng liên mạng
Địa chỉ IP: B
Số hiệu cổng
ứng dụng: X
Số hiệu cổng
ứng dụng: Y
Phía gửi Phía nhận
Src
port: X
Dst
port: Y
Flags: SYN
Src
addr: A
Dst
addr: B
Src port: X Dst port: Y
Src
addr: A
Dst
addr: B
Src port: X Dst port: Y
Src
port: X
Dst
port: Y
Flags: SYN
LISTENING


![cn-lec-ch05 trang 48](../assets/cn-lec-ch05/p0048.webp)


## Trang 49 — Ứng dụng truyền dữ liệu bằng TCP (2)
<a id="p49"></a>

Ứng dụng truyền dữ liệu bằng TCP (2)
49
P1
TCP socket
1. Yêu cầu thiết
lập liên kết
1.5. Nhận dữ liệu từ
tầng mạng
1.6. Xử lý tiêu đề TCP
Tầng ứng dụng
Tầng giao vận
Tầng liên mạng
Địa chỉ IP: A
P2
TCP socket
1.4. Gửi gói tin
SYN/ACK (chuyển
xuống tầng mạng)
Tầng ứng dụng
Tầng giao vận
Tầng liên mạng
Địa chỉ IP: B
Số hiệu cổng
ứng dụng: X
Số hiệu cổng
ứng dụng: Y
Phía gửi Phía nhận
Src
addr: B
Dst
addr: A
Src port: Y Dst port: X
Src
port: Y
Dst
port: X
Flags: SYN/ACK
LISTENING
Src
addr: B
Dst
addr: A
Src port: Y Dst port: X
Src
port: Y
Dst
port: X
Flags: SYN/ACK


![cn-lec-ch05 trang 49](../assets/cn-lec-ch05/p0049.webp)


## Trang 50 — Ứng dụng truyền dữ liệu bằng TCP (3)
<a id="p50"></a>

Ứng dụng truyền dữ liệu bằng TCP (3)
50
P1
TCP socket
1. Yêu cầu thiết
lập liên kết
1.7. Gửi gói tin ACK
(chuyển xuống tầng
mạng)
1.8. Chuyển trạng thái
liên kết trên socket là
ESTABLISHED
Tầng ứng dụng
Tầng giao vận
Tầng liên mạng
Địa chỉ IP: A
P2
TCP socket
1.9. Nhận dữ liệu từ
tầng mạng
1.10. Xử lý tiêu đề TCP
1.11. Chuyển trạng thái
liên kết trên socket là
ESTABLISHED
Tầng ứng dụng
Tầng giao vận
Tầng liên mạng
Địa chỉ IP: B
Số hiệu cổng
ứng dụng: X
Số hiệu cổng
ứng dụng: Y
Phía gửi Phía nhận
Src
port: X
Dst
port: Y
Flags: ACK
Src
addr: A
Dst
addr: B
Src port: X Dst port: Y
Src
addr: A
Dst
addr: B
Src port: X Dst port: Y
Src
port: X
Dst
port: Y
Flags: ACK
ESTABLISHED


![cn-lec-ch05 trang 50](../assets/cn-lec-ch05/p0050.webp)


## Trang 51 — Ứng dụng truyền dữ liệu bằng TCP(4)
<a id="p51"></a>

Ứng dụng truyền dữ liệu bằng TCP(4)
51
P1
TCP socket
2. Gửi dữ liệu
(ghi vào socket)
2.1. Lấy dữ liệu ứng
dụng từ socket
2.2. Đóng gói dữ liệu
vào gói tin TCP
2.3. Gửi gói tin (chuyển
xuống tầng mạng)
2.4. Chờ báo nhận
Tầng ứng dụng
Tầng giao vận
Tầng liên mạng
Địa chỉ IP: A
P2
TCP socket
Đọc dữ liệu từ
socket
2.5. Nhận dữ liệu từ
tầng mạng
2.6. Xử lý tiêu đề TCP
2.7. Nếu gói tin không
lỗi, đưa dữ liệu ứng
dụng vào socket
Tầng ứng dụng
Tầng giao vận
Tầng liên mạng
Địa chỉ IP: B
Số hiệu cổng
ứng dụng: X
Số hiệu cổng
ứng dụng: Y
Phía gửi Phía nhận
Src
port: X
Dst
port: Y
Data
Src
addr: A
Dst
addr: B
Src port: X Dst port: Y
Src
addr: A
Dst
addr: B
Src port: X Dst port: Y
Src
port: X
Dst
port: Y
Data
ESTABLISHED
ESTABLISHED


![cn-lec-ch05 trang 51](../assets/cn-lec-ch05/p0051.webp)


## Trang 52 — Ứng dụng truyền dữ liệu bằng TCP (5)
<a id="p52"></a>

Ứng dụng truyền dữ liệu bằng TCP (5)
52
P1
TCP socket
2. Gửi dữ liệu
(ghi vào socket)
2.9. Nhận dữ liệu từ
tầng mạng
2.10. Xử lý tiêu đề TCP
2.11. Gửi gói tin tiếp
theo hoặc phát lại
2.12. Chờ báo nhận
Tầng ứng dụng
Tầng giao vận
Tầng liên mạng
Địa chỉ IP: A
P2
TCP socket
2.8. Gửi gói tin ACK báo
nhận (chuyển xuống
tầng mạng)
Tầng ứng dụng
Tầng giao vận
Tầng liên mạng
Địa chỉ IP: B
Số hiệu cổng
ứng dụng: X
Số hiệu cổng
ứng dụng: Y
Phía gửi Phía nhận
Src
addr: B
Dst
addr: A
Src port: Y Dst port: X
Src
port: Y
Dst
port: X
Flags: ACK
Src
addr: B
Dst
addr: A
Src port: Y Dst port: X
Src
port: Y
Dst
port: X
Flags: ACK
ESTABLISHED
ESTABLISHED


![cn-lec-ch05 trang 52](../assets/cn-lec-ch05/p0052.webp)


## Trang 53 — Ứng dụng truyền dữ liệu bằng TCP (6)
<a id="p53"></a>

Ứng dụng truyền dữ liệu bằng TCP (6)
53
P1
TCP socket
3. Đóng liên kết
3.1. Gửi gói tin FIN
(chuyển xuống tầng
mạng)
3.2. Chờ nhận ACK
3.3. Sau khi nhận ACK
chờ đóng liên kết
4.4. Đóng liên kết
Tầng ứng dụng
Tầng giao vận
Tầng liên mạng
Địa chỉ IP: A
Số hiệu cổng
ứng dụng: X
Phía gửi
ESTABLISHED
Src
port: X
Dst
port: Y
Flags: FIN
Src
addr: A
Dst
addr: B
Src port: X Dst port: Y
P2
TCP socket
4.1. Gửi gói tin FIN
(chuyển xuống tầng
mạng)
4.2. Chờ ACK
4.3. Sau khi nhận ACK,
đóng liên kết
Tầng ứng dụng
Tầng giao vận
Tầng liên mạng
Địa chỉ IP: B
Số hiệu cổng
ứng dụng: Y
Src
addr: B
Dst
addr: A
Src port: Y Dst port: X
Src
port: Y
Dst
port: X
Flags: FIN
ESTABLISHED
4. Đóng liên kết
CLOSED
CLOSED


![cn-lec-ch05 trang 53](../assets/cn-lec-ch05/p0053.webp)


## Trang 54 — Pipeline trong TCP (Đọc thêm)
<a id="p54"></a>

Pipeline trong TCP (Đọc thêm)
Câu hỏi: Go-back-N hay Selective Repeat?
Trả lời: Thuật toán lai
- Bên gửi:
- Nếu nhận được ACK# = i thì coi tất cả gói tin trước đó đã tới đích
(ngay cả khi chưa nhận được các ACK# < i). Dịch cửa sổ sang vị trí i
- Nếu có timeout của gói tin Seq# = i chỉ gửi lại gói tin đó
- Bên nhận:
- Đưa vào bộ đệm các gói tin không đúng thứ tự và gửi ACK
54


![cn-lec-ch05 trang 54](../assets/cn-lec-ch05/p0054.webp)


## Trang 55 — Pipeline trong TCP (Đọc thêm)
<a id="p55"></a>

Pipeline trong TCP (Đọc thêm)
Nhận dữ liệu từ tầng ứng
dụng
- Đóng gói dữ liệu vào gói tin
TCP với giá trị Seq# tương
ứng
- Tính toán và thiết lập giá trị
TimeOutInterval cho
bộ đếm thời gian (timer)
- Gửi gói tin TCP xuống tầng
mạng và khởi động bộ đếm
cho gói đầu tiên trong cửa
sổ
55
timeout:
- Gửi lại gói tin bị timeout
- Khởi động lại bộ đếm
Nhận ACK# = i
- Nếu là ACK cho gói tin nằm bên
trái cửa sổ → bỏ qua
- Ngược lại, trượt cửa sổ sang vị
trí i
- Khởi động timer cho gói tin kế
tiếp đang chờ ACK


![cn-lec-ch05 trang 55](../assets/cn-lec-ch05/p0055.webp)


## Trang 56 — Tính toán timeout (Đọc thêm)
<a id="p56"></a>

Tính toán timeout (Đọc thêm)
- Dựa trên giá trị RTT (> 1 RTT)
- Nhưng RTT thay đổi theo từng lượt gửi
- Timeout quá dài: hiệu năng giảm
- Timeout quá ngắn: không đủ thời gian để ACK báo về
- Ước lượng RTT
EstimatedRTTi
=
α*EstimatedRTTi-1
+ (1-α)*SampleRTTi-1
- EstimatedRTT: RTT ước lượng
- SampleRTT: RTT đo được
- 0 < α < 1: Jacobson đề nghị α = 0.875
56


![cn-lec-ch05 trang 56](../assets/cn-lec-ch05/p0056.webp)


## Trang 57 — Tính toán timeout (Đọc thêm)
<a id="p57"></a>

Tính toán timeout (Đọc thêm)
- Độ lệch:
DevRTTi
= (1-β)*DevRTTi-1
+
β*|SampleRTTi-1
- EstimatedRTTi-1
|
- Jacobson đề nghị β = 0.25
- Timeout:
TimeOutIntervali
=
EstimatedRTTi
+ 4*DevRTTi
57


![cn-lec-ch05 trang 57](../assets/cn-lec-ch05/p0057.webp)


## Trang 58 — Pipeline trong TCP (Đọc thêm)
<a id="p58"></a>

Pipeline trong TCP (Đọc thêm)
58
mất ACK
Host B
Host A
Seq=92, 8 bytes of data
ACK=100
Seq=92, 8 bytes of data
X
timeout
ACK=100
timeout quá ngắn
Host B
Host A
Seq=92, 8 bytes of data
ACK=100
Seq=92, 8
bytes of data
timeout
ACK=120
Seq=100, 20 bytes of data
ACK=120
timeout
timeout


![cn-lec-ch05 trang 58](../assets/cn-lec-ch05/p0058.webp)


## Trang 59 — Pipeline trong TCP (Đọc thêm)
<a id="p59"></a>

Pipeline trong TCP (Đọc thêm)
59
X
Host B
Host A
Seq=92, 8 bytes of data
ACK=100
Seq=120, 15 bytes of data
timeout
Seq=100, 20 bytes of data
ACK=120
ACK tích lũy


![cn-lec-ch05 trang 59](../assets/cn-lec-ch05/p0059.webp)


## Trang 60 — Pipeline trong TCP (Đọc thêm)
<a id="p60"></a>

Pipeline trong TCP (Đọc thêm)
- Nhận 1 gói tin với Seq#
= i đúng thứ tự, bộ đệm
trống
60
- Nhận 1 gói tin với Seq# = i
đúng thứ tự, trong khi còn
ACK cho gói trước đó
chưa gửi
Seq# = i, size = N
Đợi 500ms,
nếu không có
gói tin kế tiếp
ACK# = i + N
Seq# = j, size = *
ACK# = i + N
Seq# = i, size = N
ACK tích lũy
(cumulative ACK)
Bên nhận Bên nhận


![cn-lec-ch05 trang 60](../assets/cn-lec-ch05/p0060.webp)


## Trang 61 — Pipeline trong TCP (Đọc thêm)
<a id="p61"></a>

Pipeline trong TCP (Đọc thêm)
- Nhận gói tin đúng thứ tự Seq = i,
trong bộ đệm có gói tin không
đúng thứ tự liền kề
61
- Nhận gói tin không
đúng thức tự: thực
hiện cơ chế hồi
phục nhanh
Seq# = i, size = N
ACK# = i + N + M
Bên nhận
Seq# = i + N
size = M
ACK tích lũy
(cumulative ACK)


![cn-lec-ch05 trang 61](../assets/cn-lec-ch05/p0061.webp)


## Trang 62 — 3.3. Kiểm soát luồng và kiểm
<a id="p62"></a>

3.3. Kiểm soát luồng và kiểm
soát tắc nghẽn
62


![cn-lec-ch05 trang 62](../assets/cn-lec-ch05/p0062.webp)


## Trang 63 — Đặt vấn đề
<a id="p63"></a>

Đặt vấn đề
- TCP truyền theo pipeline: Cần điều khiển lượng dữ liệu được gửi đi
- Bảo đảm rằng hiệu quả là tốt
- Không làm quá tải hệ thống truyền
- Không làm quá tải nút đích
- Các bên sử dụng cửa sổ kiểm soát
- Rwnd: Cửa sổ nhận
- Cwnd: Cửa sổ kiểm soát tắc nghẽn
- Lượng dữ liệu gửi đi phải nhỏ hơn min(Rwnd, Cwnd)
63


![cn-lec-ch05 trang 63](../assets/cn-lec-ch05/p0063.webp)


## Trang 64 — Kiểm soát luồng trong TCP
<a id="p64"></a>

Kiểm soát luồng trong TCP
- Kích thước vùng đệm trống
= Rwnd
= RcvBuffer-[LastByteRcvd
- LastByteRead]
64
Receive Window(Rwnd, RcvWindow): Kích thước dữ liệu tối đa mà phía nhận có thể xử lý


![cn-lec-ch05 trang 64](../assets/cn-lec-ch05/p0064.webp)


## Trang 65 — Trao đổi thông tin về Rwnd
<a id="p65"></a>

Trao đổi thông tin về Rwnd
65
A B
• Bên nhận sẽ báo cho
bên gửi biết Rwnd trong
các đoạn tin
• Bên gửi đặt kích
thước cửa sổ gửi theo
Rwnd


![cn-lec-ch05 trang 65](../assets/cn-lec-ch05/p0065.webp)


## Trang 66
<a id="p66"></a>

Kiểm soát tắc nghẽn
66


![cn-lec-ch05 trang 66](../assets/cn-lec-ch05/p0066.webp)


## Trang 67 — Tổng quan về tắc nghẽn
<a id="p67"></a>

Tổng quan về tắc nghẽn
- Khi nào tắc nghẽn xảy ra ?
- Quá nhiều cặp gửi-nhận trên mạng
- Truyền quá nhiều làm cho mạng quá tải
- Hậu quả của việc nghẽn mạng
- Mất gói tin
- Thông lượng giảm, độ trễ tăng
- Tình trạng của mạng sẽ trở nên tồi tệ hơn.
67
Tắc ngẽn
xảy ra


![cn-lec-ch05 trang 67](../assets/cn-lec-ch05/p0067.webp)


## Trang 68 — Nguyên lý kiểm soát tắc nghẽn (1)
<a id="p68"></a>

Nguyên lý kiểm soát tắc nghẽn (1)
- Slow-start (SS)
- Đặt cwnd bằng 1 MSS
(Maximum segment size)
- Tăng cwnd thêm 1 MSS sau
mỗi lần bên gửi nhận được 1
gói tin ACK
- Đạt ngưỡng ssthresh thì
chuyển sang tránh tắc nghẽn
- Tránh tắc nghẽn: tăng cwnd
thêm 1 MSS khi nhận được
ACK cho tất cả dữ liệu đã gửi
68
2
4
6
8
10
12
14
16
18
20
Slow-Start
ssthresh = 16
cwnd


![cn-lec-ch05 trang 68](../assets/cn-lec-ch05/p0068.webp)


## Trang 69 — Xảy ra tắc nghẽn
<a id="p69"></a>

Xảy ra tắc nghẽn
- Khi có timeout của bên gửi
- TCP đặt ngưỡng ssthresh xuống còn một nửa giá trị hiện tại của cwnd
- TCP đặt cwnd về 1 MSS
- TCP chuyển về slow start
- Hồi phục nhanh:
- Nút nhận: nhận được 1 gói tin không đúng thứ tự thì gửi ACK lặp lại (duplicate ACK)
- Nút gửi: nhận được 3 ACK giống nhau
- TCP đặt ngưỡng ssthresh xuống còn một nửa giá trị hiện tại của cwnd
- TCP đặt cwnd về giá trị hiện tại của ngưỡng mới
- TCP chuyển trạng thái “congestion avoidance”(tránh tắc nghẽn)
69


![cn-lec-ch05 trang 69](../assets/cn-lec-ch05/p0069.webp)


## Trang 70 — Kiểm soát tắc nghẽn – minh họa
<a id="p70"></a>

Kiểm soát tắc nghẽn – minh họa
70
2
4
6
8
10
12
14
16
18
20
22
Timeout
3 ACKs
Slow Start
ssthresh =16
ssthresh =10
ssthresh=6
ssthresh is set to half of cwnd (20)
And slow start starts
ssthresh is set to half of cwnd (12)
And additive increase starts
cwnd
Step
Slow Start


![cn-lec-ch05 trang 70](../assets/cn-lec-ch05/p0070.webp)


## Trang 71 — Ví dụ
<a id="p71"></a>

Ví dụ
- Giả sử phía gửi đang có Cwnd = 5600 byte, ngưỡng ssthresh = 16800 byte, 1 MSS = 1400 byte. Phía gửi có thể gửi một lượng dữ liệu tối đa là bao nhiêu nếu nhận được tất cả ACK báo thành công có Rwnd = 8600 byte?
- Lời giải:
Cwnd = 5600 byte < ssthresh = 16800
→đang trong giai đoạn slow-start
→Cwnd = 2* 5600 = 11200
Rwnd = 8600 byte
Lượng dữ liệu gửi tối đa: min{Rwnd, Cwnd} = ?
71


![cn-lec-ch05 trang 71](../assets/cn-lec-ch05/p0071.webp)


## Trang 72 — Ví dụ (2)
<a id="p72"></a>

Ví dụ (2)
- Giả sử phía gửi đang có Cwnd = 11200 byte, ngưỡng ssthresh = 7000 byte, 1 MSS = 1400 byte. Phía gửi có thể gửi một lượng dữ liệu tối đa là bao nhiêu nếu nhận được tất cả ACK báo thành công có Rwnd = 28000 byte?
- Lời giải
Cwnd = 11200 byte > ssthresh = 7000 byte
→đang trong giai đoạn tránh tắc nghẽn
→Cwnd = 11200 + 1400 = 12600
Rwnd = 28000 byte
Lượng dữ liệu gửi tối đa: min{Rwnd, Cwnd} = ?
72


![cn-lec-ch05 trang 72](../assets/cn-lec-ch05/p0072.webp)


## Trang 73 — Ví dụ (3)
<a id="p73"></a>

Ví dụ (3)
- Giả sử phía gửi đang có Cwnd = 11200 byte, ngưỡng ssthresh = 7000 byte, 1MSS = 1400 byte. Phía gửi có thể gửi một lượng dữ liệu tối đa là bao nhiêu nếu nhận được 3 gói tin ACK lặp lại có Rwnd = 28000 byte?
- Lời giải
Nhận được 3 ACK giống nhau → hồi phục nhanh
Ssthresh = Cwnd/2 = 5600
Cwnd= ssthresh = 5600
Rwnd = 28000
→ Đáp án: ?
73


![cn-lec-ch05 trang 73](../assets/cn-lec-ch05/p0073.webp)


## Trang 74 — Ví dụ (4)
<a id="p74"></a>

Ví dụ (4)
- Giả sử phía gửi đang có Cwnd = 5600 byte, ngưỡng ssthresh = 16800 byte, 1 MSS = 1400 byte
Phía gửi có thể gửi một lượng dữ liệu tối đa là bao nhiêu nếu xảy ra time-out?
Ssthresh = Cwnd /2 = 5600/2 = 2800
Cwnd = 1 MSS = 1400 byte → bắt đầu ở Slow Start
Lượng dữ liệu gửi đi tối đa: 1400 byte.
74


![cn-lec-ch05 trang 74](../assets/cn-lec-ch05/p0074.webp)


## Trang 75 — Tổng kết
<a id="p75"></a>

Tổng kết
- Có hai dạng giao thức giao vận
- UDP và TCP
- Best effort vs. reliable transport protocol
- Các cơ chế bảo đảm độ tin cậy
- Báo nhận
- Truyền lại
- Kiểm soát luồng và kiểm soát tắc nghẽn
75


![cn-lec-ch05 trang 75](../assets/cn-lec-ch05/p0075.webp)


## Trang 76 — Tài liệu tham khảo
<a id="p76"></a>

Tài liệu tham khảo
- Bài giảng có sử dụng các hình vẽ từ
- Tài liệu của trường đại học Keio và Ritsumekan
- Tài liệu “Computer Network, a top down approach” của
J.F Kurose và K.W. Ross
76


![cn-lec-ch05 trang 76](../assets/cn-lec-ch05/p0076.webp)
