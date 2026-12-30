# asset-v1_SoICT+IT3080+TungBT+type@asset+block@IT3080_Chap06.pdf

- doc_id: `cn-lec-ch06`
- nguồn: `computer-networks/lectures/asset-v1_SoICT+IT3080+TungBT+type@asset+block@IT3080_Chap06.pdf`
- loại: slides
- số trang: 76
- origin: extracted (tự động, nguyên văn)


## Trang 1 — Chương 6.
<a id="p1"></a>

Chương 6.
Tầng ứng dụng


![cn-lec-ch06 trang 1](../assets/cn-lec-ch06/p0001.webp)


## Trang 2
<a id="p2"></a>

1. Tổng quan về tầng ứng dụng


![cn-lec-ch06 trang 2](../assets/cn-lec-ch06/p0002.webp)


## Trang 3 — Tầng ứng dụng trong TCP/IP
<a id="p3"></a>

Tầng ứng dụng trong TCP/IP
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
• Điều khiển và cung cấp các
dịch vụ mạng.
• Trong mô hình TCP/IP không
có 2 tầng trình diễn và tầng
phiên như mô hình OSI
• Các ứng dụng mạng cài đặt
các chức năng của 2 tầng
này


![cn-lec-ch06 trang 3](../assets/cn-lec-ch06/p0003.webp)


## Trang 4 — Ứng dụng mạng
<a id="p4"></a>

Ứng dụng mạng
- Hoạt động trên các hệ thống đầu
cuối (end system)
- Cài đặt giao thức ứng dụng để
cung cấp dịch vụ
- Gồm có 2 chương trình giao tiếp
với nhau qua môi trường mạng:
- Client: cung cấp giao diện NSD, gửi
thông điệp yêu cầu dịch vụ
- Server: cung cấp dịch vụ, trả thông
điệp đáp ứng
- Ví dụ: Web
- Web browser (trình duyệt Web):
Chrome, Firefox…
- Web server: Apache, Tomcat…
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
application
transport
network
data link
physical
Hình ảnh từ: “Computer Networking: A Top Down
Approach”, Jim Kurose


![cn-lec-ch06 trang 4](../assets/cn-lec-ch06/p0004.webp)


## Trang 5 — Giao tiếp giữa các tiến trình ứng dụng
<a id="p5"></a>

Giao tiếp giữa các tiến trình ứng dụng
- Socket: đối tượng dịch vụ do tầng giao vận cung cấp
- Các tiến trình ứng dụng sử dụng dịch vụ của tầng giao vận để trao đổi thông điệp
- Địa chỉ socket: Địa chỉ IP, Số hiệu cổng
- Ví dụ: Socket mà phần mềm Web Server trên máy chủ của
SoICT có định danh 202.191.56.65:80
5
Network
controlled
by OS
controlled by
app developer
transport
application
physical
link
network
process
transport
application
physical
link
network
process
socket
Hình ảnh từ: “Computer Networking: A Top Down
Approach”, Jim Kurose


![cn-lec-ch06 trang 5](../assets/cn-lec-ch06/p0005.webp)


## Trang 6 — Giao tiếp giữa các tiến trình
<a id="p6"></a>

Giao tiếp giữa các tiến trình
- Tiến trình client: gửi yêu cầu
- Tiến trình server: trả lời
- Mô hình điển hình: 1 server – nhiều client
- Client cần biết địa chỉ của server: địa chỉ IP, số hiệu cổng
6
request response
handle
request
wait wait
wait for result handles response
client
server


![cn-lec-ch06 trang 6](../assets/cn-lec-ch06/p0006.webp)


## Trang 7 — Các mô hình ứng dụng
<a id="p7"></a>

Các mô hình ứng dụng
- Mô hình client/server
- Mô hình ngang hàng (P2P: Peer-to-peer)
- Mô hình ngang hàng không có cấu trúc (Unstructured
P2P)
- Mô hình ngang hàng thuần túy (Pure P2P)
- Mô hình ngang hàng lai (Hybrid P2P)
- Mô hình ngang hàng có cấu trúc
7


![cn-lec-ch06 trang 7](../assets/cn-lec-ch06/p0007.webp)


## Trang 8 — Mô hình client/server
<a id="p8"></a>

Mô hình client/server
- Client
- Gửi yêu cầu truy cập dịch vụ
đến server
- Về nguyên tắc, không liên
lạc trực tiếp với các máy
khách khác
- Server
- Thường xuyên online để chờ
yêu cầu đến từ client
- Có thể có máy chủ dự
phòng để nâng cao hiệu
năng, phòng sự cố
8
Server
Client
Client
Client
Client


![cn-lec-ch06 trang 8](../assets/cn-lec-ch06/p0008.webp)


## Trang 9 — Mô hình client/server: Ví dụ
<a id="p9"></a>

Mô hình client/server: Ví dụ
- Máy chủ file (File Server) đóng
vai lưu trữ các file mà client
muốn chia sẻ
(1) Client upload file F lên thư
mục chia sẻ trên File Server.
(2) File Server gửi thông điệp
đáp ứng báo thành công
hoặc thất bại.
(3) Các client khác gửi yêu cầu
download file F
(4) File Server gửi thông điệp
đáp ứng chứa nội dung file F.
(1)
(2) (3) (4)
(3)
(4)


![cn-lec-ch06 trang 9](../assets/cn-lec-ch06/p0009.webp)


## Trang 10 — Mô hình client/server: Ưu điểm và nhược điểm
<a id="p10"></a>

Mô hình client/server: Ưu điểm và nhược điểm
- Ưu điểm:
- Khả năng quản lý tập trung
- Tài nguyên được định vị rõ ràng
- Tính bảo mật: thuận lợi để triển khai các biện pháp nâng cao an toàn bảo mật cho dịch vụ trên server
- Nhược điểm:
- Điểm lỗi duy nhất (Single failure point): Nếu máy chủ gặp sự cố, việc cung cấp dịch vụ sẽ bị gián đoạn.
- Chi phí vận hành cao
- Khả năng mở rộng phụ thuộc vào server


![cn-lec-ch06 trang 10](../assets/cn-lec-ch06/p0010.webp)


## Trang 11 — Mô hình ngang hàng thuần túy (Pure P2P)
<a id="p11"></a>

Mô hình ngang hàng thuần túy (Pure P2P)
- Không có máy chủ trung
tâm
- Các máy có vai trò ngang
nhau
- Hai máy bất kỳ có thể liên
lạc trực tiếp với nhau
- Không cần vào mạng
thường xuyên
- VD: Dịch vụ chia sẻ file
ngang hàng Gnutella
11
Peer
Peer Peer
Peer Peer
Peer


![cn-lec-ch06 trang 11](../assets/cn-lec-ch06/p0011.webp)


## Trang 12 — Ví dụ (1)
<a id="p12"></a>

Ví dụ (1)
- Chia sẻ file trong mạng ngang
hàng thuần túy:
- Các peer đã biết địa chỉ Public IP
của nhau
- Peer 1 sẵn sàng chia sẻ file F1
- Peer 3 sẵn sàng chia sẻ file F3
(1) Nếu Peer 2 cần file F1, nó gửi
thông điệp tìm kiếm tới các
peer mà nó biết.
(2) Peer 1 gửi thông điệp trả lời,
cho biết nó có file F1
(3) Peer 2 gửi yêu cầu download
file F1 cho Peer 1
(4) Peer 1 đáp ứng yêu cầu của
Peer 2
Peer 1: File F1
Peer 2
Peer 3: File F3
(1)
(2)
(3)
(4)
(1)


![cn-lec-ch06 trang 12](../assets/cn-lec-ch06/p0012.webp)


## Trang 13 — Ví dụ (2)
<a id="p13"></a>

Ví dụ (2)
(5) Giả sử Peer 3 cũng cần file F1,
nó gửi thông điệp tìm kiếm tới các
peer mà nó biết.
(6) Peer 1 và Peer 2 gửi thông điệp
trả lời, cho biết mình có file F1.
(7) Giả sử Peer 3 chọn file F1 mà
Peer 2 có và gửi yêu cầu
download tới Peer 2.
(8) Peer 2 đáp ứng yêu cầu của
Peer 3.
(9) Trong khi đó, giả sử Peer 1 cần
file F3, Peer 3 đóng vai trò cung
cấp dịch vụ cho Peer 1.
Peer 1: File F1
Peer 2: File F1 Peer 3: File F3
(5)
(5)
(6)
(6)
(7)
(8)
(9)


![cn-lec-ch06 trang 13](../assets/cn-lec-ch06/p0013.webp)


## Trang 14 — Mô hình ngang hàng thuần túy
<a id="p14"></a>

Mô hình ngang hàng thuần túy
- Câu hỏi: Làm thế nào nếu mỗi peer không biết tất cả peer khác trong mạng?
- Giải pháp: Flooding
- Một peer chuyển tiếp yêu cầu nhận được tới các peer hàng xóm
- Time-to-live: Giới hạn số lần chuyển tiếp. Qua mỗi chặng, TTL giảm
1 đơn vị
- Mạng tràn ngập các gói tin tìm kiếm
Find X,
TTL =6
Find X,
TTL = 6
Find X,
TTL = 4
Find X,
TTL = 5 Find X,
TTL = 4
Find X,
TTL = 2
Find X,
TTL = 3
Find X,
TTL = 2
Find X,
TTL = 3
Find X,
TTL = 5
Find X,
TTL = 3
P5
P4
P2
P3 P6
P7
P8
P1


![cn-lec-ch06 trang 14](../assets/cn-lec-ch06/p0014.webp)


## Trang 15 — Mô hình ngang hàng thuần túy
<a id="p15"></a>

Mô hình ngang hàng thuần túy
- Câu hỏi: Làm thế nào nếu mỗi peer không biết tất cả peer khác trong mạng?
- Giải pháp: Flooding
- Phản hồi: Mỗi peer gửi phản hồi theo đường ngược lại
- Mạng tràn ngập các thông điệp phản hồi
P5
Response
from P5
Response
from A
Response
from P5
Response
from Pn
Response
from Pn
Response
from Pn
Response
from Pn
P1
P4
P2
P3 P6
P7
P8


![cn-lec-ch06 trang 15](../assets/cn-lec-ch06/p0015.webp)


## Trang 16 — Mô hình ngang hàng thuần túy
<a id="p16"></a>

Mô hình ngang hàng thuần túy
- Câu hỏi: Làm thế nào nếu mỗi peer không biết tất cả peer khác trong mạng ?
- Giải pháp: Flooding
- Peer gửi yêu cầu truy cập tài nguyên dựa trên phản hồi đã thu thập được
P5
P1
P4
P2
P3 P6
P7
P8
Request
to P5


![cn-lec-ch06 trang 16](../assets/cn-lec-ch06/p0016.webp)


## Trang 17 — Mô hình ngang hàng thuần túy (Pure P2P)
<a id="p17"></a>

Mô hình ngang hàng thuần túy (Pure P2P)
- Ưu điểm:
- Tính phi tập trung: Việc cung cấp dịch vụ không phụ thuộc vào server như mô hình tập trung → tự duy trì dịch vụ
- Khả năng tự mở rộng
- Chi phí thấp
- Hạn chế:
- Hiệu quả tìm kiếm
- Chất lượng dịch vụ không đồng đều
- Cập nhật thông tin các peer
- Giải quyết bài toán tương thích với NAT


![cn-lec-ch06 trang 17](../assets/cn-lec-ch06/p0017.webp)


## Trang 18 — Mô hình ngang hàng lai
<a id="p18"></a>

Mô hình ngang hàng lai
- Super-peer/Index Server
- Tạo chỉ mục (index) quản lý
thông tin các peer và vị trí tài
nguyên
- Trả lời truy vấn tìm kiếm tài
nguyên
- Các peer gửi yêu cầu tìm
kiếm tài nguyên tới super-
peer
- Các peer chia sẻ tài nguyên
với nhau dựa trên trả lời từ
super-peer
- VD: Bit Torrent
18
Peer
Peer
Peer
Peer
Peer
Peer
Super-peer
Truyền thông ngang hàng
Truyền thông client-server


![cn-lec-ch06 trang 18](../assets/cn-lec-ch06/p0018.webp)


## Trang 19 — Ví dụ
<a id="p19"></a>

Ví dụ
- Chia sẻ file trong mạng ngang
hàng thuần túy:
- Các peer đã biết địa chỉ Public
IP super-peer
(1) Mỗi peer đăng ký thông tin
file muốn chia sẻ cho super-
peer.
(2) Một peer gửi yêu cầu tìm
kiếm tới super-peer.
(3) Super-peer cung cấp thông
tin các peer đang có file
được tìm kiếm.
(4) Từ thông tin mà super-peer
cung cấp, peer yêu cầu lựa
chọn peer cung cấp file để
download.
Peer 2: File F1
Peer 1: File F1 Peer 3
(1) (1)
(3)
(2)
(4)
Super-peer
Truyền thông ngang hàng
Truyền thông client-server


![cn-lec-ch06 trang 19](../assets/cn-lec-ch06/p0019.webp)


## Trang 20
<a id="p20"></a>

2. Dịch vụ tên miền(DNS)


![cn-lec-ch06 trang 20](../assets/cn-lec-ch06/p0020.webp)


## Trang 21 — Giới thiệu chung
<a id="p21"></a>

Giới thiệu chung
- Tên miền: định danh trên tầng ứng dụng cho các nút mạng
- Trên Internet được quản lý tập trung
- Quốc tế: ICANN
- Việt Nam: VNNIC
- DNS(Domain Name System): hệ thống tên miền gồm các máy chủ quản lý thông tin tên miền và cung cấp dịch vụ
DNS
- Vấn đề phân giải tên miền sang địa chỉ IP
- Người sử dụng dùng tên miền để truy cập dịch vụ
- Máy tính và các thiết bị mạng không sử dụng tên miền mà dùng địa chỉ IP khi trao đổi dữ liệu
- Làm thế nào để chuyển đổi tên miền sang địa chỉ IP?
21


![cn-lec-ch06 trang 21](../assets/cn-lec-ch06/p0021.webp)


## Trang 22 — Chuyển đổi địa chỉ và ví dụ
<a id="p22"></a>

Chuyển đổi địa chỉ và ví dụ
22
Cần có chuyển
đổi địa chỉ
- Máy tính dùng địa chỉ IP
- NSD dùng tên miền
NSD
Tôi muốn vào địa chỉ
www.soict.hust.edu.vn
Máy chủ tên
miền
Mời truy cập vào
202.191.56.65
Máy chủ web
202.191.56.65


![cn-lec-ch06 trang 22](../assets/cn-lec-ch06/p0022.webp)


## Trang 23 — Không gian tên miền
<a id="p23"></a>

Không gian tên miền
23
• Kiến trúc : hình cây
• Root: Nút gốc
• Chia thành các vùng (zone) và vùng con (subzone)
• Mỗi nút là một tập hợp các bản ghi mô tả tên miền tương ứng với nút đó. Ví dụ: A, AAAA, SOA, NS


![cn-lec-ch06 trang 23](../assets/cn-lec-ch06/p0023.webp)


## Trang 24 — Ví dụ về bản ghi tên miền
<a id="p24"></a>

Ví dụ về bản ghi tên miền
$ORIGIN linuxfoundation.org
@ IN SOA ns1.dnsimple.com. admin.dnsimple.com. (
1557514032 ; Serial
3600 ; Refresh (1h)
600 ; Retry (10m)
604800 ; Expire (1w)
300 ; Minimum TTL (5m)
)
; NS RRs
@ IN NS ns1.dnsimple.com.
@ IN NS ns2.dnsimple.com.
; A RRs and AAAA RRs
@ IN A 3.131.150.69 ;linuxfoundation.org.
events IN A 23.185.0.2 ;events.linuxfoundation.org.
events IN AAAA 2620:12a:8000::2
events IN AAAA 2620:12a:8001::2


![cn-lec-ch06 trang 24](../assets/cn-lec-ch06/p0024.webp)


## Trang 25 — Hệ thống máy chủ DNS
<a id="p25"></a>

Hệ thống máy chủ DNS
- Máy chủ tên miền gốc (Root server)
- Trả lời truy vấn cho các máy chủ DNS Resolver
- Quản lý các zone và phân quyền quản lý cho máy chủ cấp dưới
- Có 13 hệ thống máy chủ gốc trên mạng Internet (http://www.root- servers.org)
25
Hình ảnh từ: Wikipedia


![cn-lec-ch06 trang 25](../assets/cn-lec-ch06/p0025.webp)


## Trang 26 — Hệ thống máy chủ DNS (tiếp)
<a id="p26"></a>

Hệ thống máy chủ DNS (tiếp)
- Máy chủ tên miền cấp 1 (Top Level Domain)
- Quản lý tên miền cấp 1
- Máy chủ được ủy quyền (Authoritative DNS servers)
- Quản lý tên miền cấp dưới
- Máy chủ DNS Resolver:
- Chỉ cung cấp dịch vụ phân giải tên miền
- Chuyển tiếp yêu cầu phân giải tên miền tới các máy chủ khác
- Không nằm trong phân cấp của hệ thống DNS
- Ví dụ: máy chủ DNS của Đại học BKHN
26


![cn-lec-ch06 trang 26](../assets/cn-lec-ch06/p0026.webp)


## Trang 27 — Phân giải tên miền
<a id="p27"></a>

Phân giải tên miền
- Tự phân giải
- File HOST:
- Windows: C:\WINDOWS\system32\drivers\etc\
- Linux: /etc/hosts
- Bộ đệm của ứng dụng
- Dịch vụ phân giải tên miền: giao thức DNS
- DNS over UDP: Sử dụng dịch vụ của UDP, cổng 53
- DNS over TCP: Sử dụng dịch vụ của TCP, cổng 53
- DNS over HTTPS (DoH): Đóng gói vào thông điệp
HTTP/2.0 và truyền trên kết nối TLS/SSL, cổng 443
- DNS over TLS (DoT): Truyền trực tiếp trên kết nối
TLS/SSL, cổng 853
27


![cn-lec-ch06 trang 27](../assets/cn-lec-ch06/p0027.webp)


## Trang 28 — Thông điệp DNS
<a id="p28"></a>

Thông điệp DNS
- DNS Query và DNS Reply
- Chung khuôn dạng
- ID: Định danh của truy vấn
- QUESTION: tên miền cần truy
vấn
- Số lượng: QDCOUNT
- ANSWER: nội dung các bản
ghi trả lời cho truy vấn
- Số lượng: ANCOUNT
- AUTHORITY: nội dung các bản
ghi NS
- ADDITIONAL: nội dung các
bản ghi bổ sung
Flags
ID
ANCOUNT
QDCOUNT
ARCOUNT
NSCOUNT
QUESTION
ANSWER
AUTHORITY
ADDITIONAL
28


![cn-lec-ch06 trang 28](../assets/cn-lec-ch06/p0028.webp)


## Trang 29 — Ví dụ: dig linux.com
<a id="p29"></a>

Ví dụ: dig linux.com
29
; <> DiG 9.9.2-P1 <> linux.com
;; global options: +cmd
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 21655
;; flags: qr rd ra; QUERY: 1, ANSWER: 2, AUTHORITY: 2,
ADDITIONAL: 2
;; QUESTION SECTION:
;linux.com. IN A
;; ANSWER SECTION:
linux.com. 1786 IN A 140.211.167.51
linux.com. 1786 IN A 140.211.167.50
;; AUTHORITY SECTION:
linux.com. 86386 IN NS ns1.linux-foundation.org.
linux.com. 86386 IN NS ns2.linux-foundation.org.
;; ADDITIONAL SECTION:
ns1.linux-foundation.org. 261 IN A 140.211.169.10 ns2.linux-foundation.org. 262 IN A 140.211.169.11
TTL: thời gian(s) lưu giữ
trả lời trong cache


![cn-lec-ch06 trang 29](../assets/cn-lec-ch06/p0029.webp)


## Trang 30 — Ví dụ: dig linux.com
<a id="p30"></a>

Ví dụ: dig linux.com
30
; <> DiG 9.9.2-P1 <> linux.com
;; global options: +cmd
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 21655
;; flags: qr rd ra; QUERY: 1, ANSWER: 2, AUTHORITY: 2,
ADDITIONAL: 2
;; QUESTION SECTION:
;linux.com. IN A
;; ANSWER SECTION:
linux.com. 1786 IN A 140.211.167.51
linux.com. 1786 IN A 140.211.167.50
;; AUTHORITY SECTION:
linux.com. 86386 IN NS ns1.linux-foundation.org.
linux.com. 86386 IN NS ns2.linux-foundation.org.
;; ADDITIONAL SECTION:
ns1.linux-foundation.org. 261 IN A 140.211.169.10 ns2.linux-foundation.org. 262 IN A 140.211.169.11
Tên các máy chủ DNS server trả lời truy vấn.
Nếu phần ANSWER rỗng, DNS Resolver gửi truy vấn tới các máy chủ này


![cn-lec-ch06 trang 30](../assets/cn-lec-ch06/p0030.webp)


## Trang 31 — Ví dụ: dig linux.com
<a id="p31"></a>

Ví dụ: dig linux.com
31
; <> DiG 9.9.2-P1 <> linux.com
;; global options: +cmd
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 21655
;; flags: qr rd ra; QUERY: 1, ANSWER: 2, AUTHORITY: 2,
ADDITIONAL: 2
;; QUESTION SECTION:
;linux.com. IN A
;; ANSWER SECTION:
linux.com. 1786 IN A 140.211.167.51
linux.com. 1786 IN A 140.211.167.50
;; AUTHORITY SECTION:
linux.com. 86386 IN NS ns1.linux-foundation.org.
linux.com. 86386 IN NS ns2.linux-foundation.org.
;; ADDITIONAL SECTION:
ns1.linux-foundation.org. 261 IN A 140.211.169.10 ns2.linux-foundation.org. 262 IN A 140.211.169.11
Địa chỉ IP của các máy chủ trả lời truy vấn.
Thông tin này được lưu vào cache


![cn-lec-ch06 trang 31](../assets/cn-lec-ch06/p0031.webp)


## Trang 32 — Phân giải đệ quy
<a id="p32"></a>

Phân giải đệ quy
- Cơ chế thường được cài đặt trên DNS Resolver
32
root
server
TLD
server
Authoritative
DNS server
soict.hust.edu.vn soict.hust.edu.vn
dns.vn
dns.hust.edu.vn
Hỏi dns.hust.edu.vn
202.191.56.65
DNS
Resolver
Client


![cn-lec-ch06 trang 32](../assets/cn-lec-ch06/p0032.webp)


## Trang 33 — Phân giải tương tác
<a id="p33"></a>

Phân giải tương tác
- Cơ chế thường được trên các máy chủ DNS
33
root
server
TLD
server
Authoritative
DNS server
soict.hust.edu.vn soict.hust.edu.vn
dns.vn
dns.hust.edu.vn
Hỏi dns.hust.edu.vn
202.191.56.65
DNS
Resolver
Client


![cn-lec-ch06 trang 33](../assets/cn-lec-ch06/p0033.webp)


## Trang 34
<a id="p34"></a>

3. Dịch vụ Web


![cn-lec-ch06 trang 34](../assets/cn-lec-ch06/p0034.webp)


## Trang 35 — HTTP và Web
<a id="p35"></a>

HTTP và Web
- Internet trước thập kỷ 1990s:
- Hầu như chỉ sử dụng hạn chế trong cơ quan chính phủ, phòng nghiên cứu...
- Các dịch vụ email, FPT không phù hợp cho chia sẻ thông tin đại chúng
- Không có cơ chế hiệu quả để liên kết các tài nguyên thông tin nằm rải rác trên Internet
- Năm 1990, Tim Berners-Lee giới thiệu World Wide Web:
- Trao đổi thông tin dưới dạng siêu văn bản (hypertext) sử dụng ngôn ngữ HTML (Hypertext Markup Language)
- Các đối tượng không cần đóng gói “tất cả trong một” như trên các văn bản trước đó
- Siêu văn bản chứa liên kết (hypertext) tới các đối tượng khác (định vị bằng URL).
35


![cn-lec-ch06 trang 35](../assets/cn-lec-ch06/p0035.webp)


## Trang 36 — Địa chỉ URL (Uniform Resource Locator)
<a id="p36"></a>

Địa chỉ URL (Uniform Resource Locator)
- Định vị một tài nguyên bất kỳ trên mạng và cách thức để truy cập tài nguyên đó protocol://hostname[:port]/directory-path/resource
- protocol: Giao thức (http, ftp, https, smtp, rtsp…)
- hostname: tên miền, địa chỉ IP
- port: cổng ứng dụng (có thể không cần)
- directory path: đường dẫn tới tài nguyên
- resource: định danh của tài nguyên
36


![cn-lec-ch06 trang 36](../assets/cn-lec-ch06/p0036.webp)


## Trang 37 — Kiến trúc chung của dịch vụ
<a id="p37"></a>

Kiến trúc chung của dịch vụ
subdomain.mysite.com/folder/page?id=5
Truy vấn CSDL
HTML Page, JS file, CSS file, image,.


![cn-lec-ch06 trang 37](../assets/cn-lec-ch06/p0037.webp)


## Trang 38 — HTTP
<a id="p38"></a>

HTTP
- HTTP: HyperText Transfer
Protocol
- Là giao thức tầng ứng dụng cho
Web
- Mô hình Client/Server
- Client yêu cầu truy nhập tới các
trang web (chứa các đối tượng
web) và hiển thị chúng trên trình
duyệt
- Server: Nhận yêu cầu và trả lời
cho client
38
PC running
Firefox browser
server
running
Apache Web
server
iphone running
Safari browser
Hình ảnh từ: “Computer Networking: A Top Down
Approach”, Jim Kurose


![cn-lec-ch06 trang 38](../assets/cn-lec-ch06/p0038.webp)


## Trang 39 — Hoạt động của HTTP
<a id="p39"></a>

Hoạt động của HTTP
- Thiết lập liên kết TCP
- Server mở một TCP socket chờ yêu cầu kết nối tại cổng
80 (mặc định)
- Client khởi tạo một liên kết TCP tới server
- Server chấp nhận yêu cầu, tạo liên kết
- Trao đổi thông điệp HTTP (giao thức ứng dụng)
- HTTP Request: Thông điệp yêu cầu
- HTTP Response: Thông điệp trả lời
- Đóng liên kết TCP
39


![cn-lec-ch06 trang 39](../assets/cn-lec-ch06/p0039.webp)


## Trang 40 — Khuôn dạng HTTP Request
<a id="p40"></a>

Khuôn dạng HTTP Request
- Mã ASCII (dễ dàng đọc được dưới dạng văn bản)
40
Dòng yêu cầu
Các dòng
tiêu đề
Báo kết thúc
tiêu đề
GET /mmt/lab05/ HTTP/1.1
Host: nct.soict.hust.edu.vn
User-Agent: Mozilla/5.0 (Win64; x64; rv:136.0)
Accept: text/html,application/xhtml+xml
Accept-Language: en-US,en;q=0.5
Accept-Encoding: gzip, deflate
Connection: keep-alive
\r\n


![cn-lec-ch06 trang 40](../assets/cn-lec-ch06/p0040.webp)


## Trang 41 — Các phương thức yêu cầu
<a id="p41"></a>

Các phương thức yêu cầu
HTTP/1.0
- GET
- POST
- HEAD
- yêu cầu máy chủ loại một số
đối tượng ra khỏi thông điệp
trả lời
HTTP/1.1
- GET, POST, HEAD
- PUT
- tải file lên máy chủ, đường
dẫn chỉ ra trong URL, file để
trong body
- DELETE
- Xóa file chỉ ra bới đường dẫn
41
Lưu ý: Có 2 cách để gửi tham số đến server: POST hoặc GET http://www.google.com/search?q=computer+network&flags=68&num=10


![cn-lec-ch06 trang 41](../assets/cn-lec-ch06/p0041.webp)


## Trang 42 — Khuôn dạng HTTP Response
<a id="p42"></a>

Khuôn dạng HTTP Response
42
Dòng trạng thái
trả lời
Các dòng
tiêu đề
Dữ liệu đáp ứng
yêu cầu
HTTP/1.1 200 OK
Date: Sun, 16 Mar 2025 08:03:51 GMT
Server: Apache/2.4.6 (CentOS)
Last-Modified: Tue, 18 Aug 2020 02:58:36 GMT
ETag: "5601-5ad1e1033af00“
Accept-Ranges: bytes
Content-Length: 22017
Keep-Alive: timeout=5, max=100
Connection: keep-alive
Content-Type: text/html; charset=UTF-8
\r\n
<html>
...
Báo kết thúc
tiêu đề


![cn-lec-ch06 trang 42](../assets/cn-lec-ch06/p0042.webp)


## Trang 43 — Mã trạng thái trả lời
<a id="p43"></a>

Mã trạng thái trả lời
200 OK
- request succeeded, requested object later in this message
301 Moved Permanently
- requested object moved, new location specified later in this message (Location:)
400 Bad Request
- request message not understood by server
404 Not Found
- requested document not found on this server
505 HTTP Version Not Supported
43
Trong dòng đầu tiên của thông điệp trả lời, ví dụ


![cn-lec-ch06 trang 43](../assets/cn-lec-ch06/p0043.webp)


## Trang 44 — Hiển thị (rendering) nội dung trang web
<a id="p44"></a>

Hiển thị (rendering) nội dung trang web
- Mô hình xử lý cơ bản tại trình duyệt:
- Nhận thông điệp HTTP Response
- Hiển thị:
- Xử lý mã HTML, CSS, Javascripts
- Gửi thông điệp HTTP Request yêu cầu các đối tượng khác(nếu có)
- Bắt và xử lý sự kiện
- Các sự kiện có thể xảy ra:
- Sự kiện của người dùng: OnClick, OnMouseOver…
- Sự kiện khi hiển thị: OnLoad, OnBeforeUnload…
- Theo thời gian: setTimeout(), clearTimeout()…
44


![cn-lec-ch06 trang 44](../assets/cn-lec-ch06/p0044.webp)


## Trang 45 — Các chế độ của HTTP
<a id="p45"></a>

Các chế độ của HTTP
HTTP không duy trì
- Chỉ một đối tượng web
được gửi qua liên kết TCP
- Sử dụng mặc định trong
HTTP/1.0
- HTTP 1.0: RFC 1945
HTTP có duy trì
- Nhiều đối tượng có thể
được gửi qua một liên kết
TCP.
- Sử dụng mặc định trong
HTTP/1.1
- HTTP 1.1: RFC 2068
45


![cn-lec-ch06 trang 45](../assets/cn-lec-ch06/p0045.webp)


## Trang 46 — Hoạt động của HTTP/1.0
<a id="p46"></a>

Hoạt động của HTTP/1.0
46
Time Time
Web client Web server
Yêu cầu thiết lập kết nối TCP
Gửi HTTP Request
Xử lý index.html: có 10 bức ảnh
được chèn
Gửi imageX.jpg
Đóng kết nối TCP
Chấp nhận kết nối TCP
Đóng kết nối TCP
Yêu cầu thiết lập kết nối TCP
Chấp nhận kết nối TCP
Lặp lại 10 lần


![cn-lec-ch06 trang 46](../assets/cn-lec-ch06/p0046.webp)


## Trang 47 — Hoạt động của HTTP/1.1 (Stop-and-wait)
<a id="p47"></a>

Hoạt động của HTTP/1.1 (Stop-and-wait)
47
Time Time
Web client Web server
Yêu cầu thiết lập kết nối TCP
Gửi HTTP Request
Xử lý index.html: có 10 bức ảnh
được chèn
Chấp nhận kết nối TCP
Yêu cầu ảnh 1
Yêu cầu ảnh 2
…
Yêu cầu ảnh 10
Đóng kết nối TCP
Gửi image1.jpg
Gửi image2.jpg
Gửi image10.jpg
…


![cn-lec-ch06 trang 47](../assets/cn-lec-ch06/p0047.webp)


## Trang 48 — HTTP/1.1 với pipeline
<a id="p48"></a>

HTTP/1.1 với pipeline
48
Time Time
Web client Web server
Yêu cầu thiết lập kết nối TCP
Gửi HTTP Request
Xử lý index.html: có 10 bức ảnh
được chèn
Chấp nhận kết nối TCP
Yêu cầu ảnh 1
Yêu cầu ảnh 2
…
Yêu cầu ảnh 10
Đóng kết nối TCP
…
Gửi image1.jpg
Gửi image10.jpg
Gửi image2.jpg


![cn-lec-ch06 trang 48](../assets/cn-lec-ch06/p0048.webp)


## Trang 49 — HTTP là giao thức stateless
<a id="p49"></a>

HTTP là giao thức stateless
- Một phiên hoạt động của HTTP:
- Trình duyệt kết nối với Web server
- Trình duyệt gửi thông điệp yêu cầu HTTP Request
- Web server đáp ứng với một thông điệp HTTP Response
- …lặp lại…
- Trình duyệt ngắt kết nối
- Các thông điệp HTTP Request được xử lý riêng biệt
- Web server không ghi nhớ trạng thái của phiên HTTP
- Nếu dịch vụ Web cần xác thực người dùng thì người dùng sẽ phải đăng nhập lại cho mỗi thông điệp HTTP Request gửi đi ☹
49


![cn-lec-ch06 trang 49](../assets/cn-lec-ch06/p0049.webp)


## Trang 50 — HTTP là stateless – Ví dụ
<a id="p50"></a>

HTTP là stateless – Ví dụ
50
time time
Web client Web server
Xác thực tài khoản thành công.
Không ghi nhớ trạng thái
Chưa xác thực. Báo lỗi!


![cn-lec-ch06 trang 50](../assets/cn-lec-ch06/p0050.webp)


## Trang 51 — HTTP Cookie
<a id="p51"></a>

HTTP Cookie
- Cookie: dữ liệu do ứng dụng Web tạo ra, chứa thông tin trạng thái của phiên làm việc
- Server có thể lưu lại cookie(một phần hoặc toàn bộ)
- Sau khi xử lý yêu cầu, Web server trả lại thông điệp HTTP Response với coookie đính kèm
- Set-Cookie: key = value; options;
- Trình duyệt lưu cookie
- Trình duyệt gửi HTTP Request tiếp theo với cookie được đính kèm
51
Trình duyệt Web server
HTTP Request
HTTP Response
Cookie
Cookie
Cookie
HTTP Request
Cookie


![cn-lec-ch06 trang 51](../assets/cn-lec-ch06/p0051.webp)


## Trang 52 — HTTP Cookie – Ví dụ
<a id="p52"></a>

HTTP Cookie – Ví dụ
time time
Web client Web server
Xác thực tài khoản thành công.
Tạo cookie chứa giá trị token
Xác thực token thành công


![cn-lec-ch06 trang 52](../assets/cn-lec-ch06/p0052.webp)


## Trang 53 — HTTPS
<a id="p53"></a>

HTTPS
- Hạn chế của HTTP:
- Không có cơ chế để người dùng kiểm tra tính tin cậy của Web server
→ lỗ hổng để kẻ tấn công giả mạo dịch vụ hoặc chèn mã độc vào trang web HTML
- Không có cơ chế mã hóa giữ mật → lỗ hổng để kẻ tấn công nghe lén đánh cắp thông tin nhạy cảm
- Secure HTTP: sử dụng liên kết SSL/TLS thay cho TCP để truyền các thông điệp HTTP
- Xác thực:
- Người dùng truy cập vào đúng Website mong muốn
- Dữ liệu trong quá trình truyền không bị thay đổi
- Bảo mật: dữ liệu được giữ bí mật trong quá trình truyền
- Số hiệu cổng ứng dụng: 443
53


![cn-lec-ch06 trang 53](../assets/cn-lec-ch06/p0053.webp)


## Trang 54 — HTTPS trên trình duyệt Web
<a id="p54"></a>

HTTPS trên trình duyệt Web
54
Truy cập Web với HTTPS
- Toàn bộ nội dung website (bao gồm
hình ảnh, CSS, Flash, scripts...) đã
được trình duyệt thẩm tra tính toàn vẹn và nguồn gốc tin cậy.
- Mọi thông tin trao đổi giữa trình duyệt và Vietcombank được giữ bí mật.


![cn-lec-ch06 trang 54](../assets/cn-lec-ch06/p0054.webp)


## Trang 55 — HTTPS
<a id="p55"></a>

HTTPS
- Tuy nhiên, HTTPS có thể gây hiểu nhầm cho người dùng rằng trang web là an toàn:
- Người dùng bất cẩn vì chỉ chú ý biểu tượng
- HTTPS không chống lại được các dạng tấn công khai thác điểm yếu của Website


![cn-lec-ch06 trang 55](../assets/cn-lec-ch06/p0055.webp)


## Trang 56
<a id="p56"></a>

Bộ đệm Web (Web caching)


![cn-lec-ch06 trang 56](../assets/cn-lec-ch06/p0056.webp)


## Trang 57 — Bộ nhớ đệm Web (Web Caching)
<a id="p57"></a>

Bộ nhớ đệm Web (Web Caching)
- Khi không có bộ nhớ đệm Web:
- Mọi yêu cầu tới tài nguyên giống nhau đều được gửi tới máy chủ gốc
- Máy chủ phải xử lý lặp lại nhiều lần
Client 1
Client 2
Web
Server
Client 3
Truy cập lần thứ 1
Truy cập lần thứ 2
CSDL


![cn-lec-ch06 trang 57](../assets/cn-lec-ch06/p0057.webp)


## Trang 58 — Bộ nhớ đệm trên server
<a id="p58"></a>

Bộ nhớ đệm trên server
- Cache miss: Nội dung không có sẵn trên bộ nhớ đệm
- Mất thời gian truy vấn, phản hồi chậm hơn
- Nội dung đáp ứng được lưu lại vào bộ đệm
- Cache hit: Nội dung có sẵn trên bộ nhớ đệm
- Không mất thời gian truy vấn, phản hồi nhanh hơn
Client 1
Client 2
Web
Server
Client 3
Truy cập lần thứ 1
Truy cập lần thứ 2
CSDL
Cache
Cache
miss
Cache
hit


![cn-lec-ch06 trang 58](../assets/cn-lec-ch06/p0058.webp)


## Trang 59 — Bộ nhớ đệm trên client
<a id="p59"></a>

Bộ nhớ đệm trên client
- Cache miss: Trình duyệt gửi yêu cầu tới server
- Lưu tài nguyên vào trong bộ đệm
- Cache hit: Trình duyệt hiển thị ngay
- Nhanh hơn rất nhiều
- Tiết kiệm băng thông
Client 1
Client 2
Web
Server
Client 3
Truy cập lần thứ 1
Truy cập lần thứ 2


![cn-lec-ch06 trang 59](../assets/cn-lec-ch06/p0059.webp)


## Trang 60 — Bộ nhớ đệm trên proxy server
<a id="p60"></a>

Bộ nhớ đệm trên proxy server
- Cache miss: Proxy server chuyển tiếp các thông điệp HTTP Request
- Lưu tài nguyên trong HTTP Response vào trong bộ đệm
- Cache hit: Proxy server tạo thông điệp HTTP Response để phản hồi ngay
- Giả sử nội dung website có kích thước 1 MB → không cần phải vận chuyển hàng GB dữ liệu cho mỗi 1000 yêu cầu lặp lại
- Trễ truyền tin thấp vì proxy server gần client hơn
Client 1
Client 2
Web
Server
Client 3
Truy cập lần thứ 1
Truy cập lần thứ 2
Proxy
Server


![cn-lec-ch06 trang 60](../assets/cn-lec-ch06/p0060.webp)


## Trang 61 — Mạng vận chuyển nội dung
<a id="p61"></a>

Mạng vận chuyển nội dung
- CDN: Content Delivery Network
- Tạo bản sao dữ liệu trên các PoP ở khắp nơi
- Client truy cập tới máy chủ biên ở PoP gần nhất
Client 1
Client 2
Client 3
Point of Presence
Edge
Server
Edge
Server
Edge
Server
Edge
Server
Point of Presence
Edge
Server
Edge
Server
Edge
Server
Edge
Server
Origin
Server


![cn-lec-ch06 trang 61](../assets/cn-lec-ch06/p0061.webp)


## Trang 62 — Mạng vận chuyển nội dung
<a id="p62"></a>

Mạng vận chuyển nội dung
- Làm cách nào để tìm PoP gần nhất?
- Dựa trên định tuyến:
- Các PoP khai báo địa chỉ IP giống nhau
- Khi nhận được các tuyến đường tới cùng đích, các bộ định tuyến
BGP chọn đường đi ngắn nhất
- Dựa trên DNS:
- Máy chủ DNS có nhiều bản ghi A để ánh xạ tên miền của website tới địa chỉ IP khác nhai của các máy chủ biên trong PoP
- Khi nhận được yêu cầu phân giải, máy chủ DNS phản hồi với địa chỉ
IP của máy chủ trong PoP gần với client
- Dựa trên điều khiển của máy chủ gốc:
- Thông điệp HTTP Request được gửi tới máy chủ gốc
- Máy chủ gốc gửi lại HTTP Response yêu cầu điều hướng tới máy chủ biên trong PoP gần client nhất
- Hoặc, HTTP Response có đường dẫn tới tài nguyên trên máy chủ trong PoP gần client nhất


![cn-lec-ch06 trang 62](../assets/cn-lec-ch06/p0062.webp)


## Trang 63
<a id="p63"></a>

Các phiên bản mới của HTTP


![cn-lec-ch06 trang 63](../assets/cn-lec-ch06/p0063.webp)


## Trang 64 — HTTP/2.0
<a id="p64"></a>

HTTP/2.0
- Chuẩn hóa vào năm 2015(RFC 7540)
- Kết nối đa luồng (Multiplexing)
- Gửi nhiều luồng trên cùng một kết nối TCP
- Thông điệp được đóng gói dạng nhị phân
- Nén tiêu đề (Header Compression)
- Đẩy dữ liệu từ máy chủ (Server Push)
- Thiết lập ưu tiên cho luồng (Stream Prioritization)


![cn-lec-ch06 trang 64](../assets/cn-lec-ch06/p0064.webp)


## Trang 65 — HTTP/3.0
<a id="p65"></a>

HTTP/3.0
- Phiên bản mới nhất của giao thức HTTP
- Chuẩn hóa năm 2022 (RFC 9114)
- Sử dụng giao thức QUIC dựa trên UDP
- Kết nối đa luồng (Multiplexing)
- Thuật toán nén tiêu đề mới
- Bảo mật tích hợp
- Khả năng di chuyển kết nối


![cn-lec-ch06 trang 65](../assets/cn-lec-ch06/p0065.webp)


## Trang 66
<a id="p66"></a>

4. Dịch vụ email


![cn-lec-ch06 trang 66](../assets/cn-lec-ch06/p0066.webp)


## Trang 67 — Dịch vụ email
<a id="p67"></a>

Dịch vụ email
- MUA (Mail User Agent)
- Gửi email đến máy chủ
- Lấy email từ máy chủ
- MTA (Mail Transfer Agent): Nhận và chuyển tiếp email
- MDA(Mail Delivery Agent ): Phân phối email vào hòm thư của người dùng
67
Mail User
Agent
Mail Server
Mail Transfer
Agent
Mail Delivery
Agent
Mail Server
Mail Transfer
Agent
Mail Delivery
Agent
Mail User
Agent
SMTP SMTP POP
IMAP


![cn-lec-ch06 trang 67](../assets/cn-lec-ch06/p0067.webp)


## Trang 68 — Giao thức SMTP
<a id="p68"></a>

Giao thức SMTP
- Tài liệu mô tả: RFC 2821
- Sử dụng dịch vụ của TCP, cổng 25: Chuyển email từ client đến server và giữa các server với nhau
- Tương tác yêu cầu/trả lời
- Yêu cầu: Lệnh với mã ASCII
- Trả lời: mã trạng thái và dữ liệu
68


![cn-lec-ch06 trang 68](../assets/cn-lec-ch06/p0068.webp)


## Trang 69 — Các giao thức nhận thư
<a id="p69"></a>

Các giao thức nhận thư
- POP: Post Office Protocol [RFC 1939]
- Sử dụng dịch vụ của TCP, cổng 110
- Truy cập hòm thư và lấy hết email về
- IMAP: Internet Mail Access Protocol [RFC 9051]
- Sử dụng dịch vụ của TCP, cổng 143
- Phức tạp hơn POP
- Cho phép lưu trữ và xử lý thư trên máy chủ
69


![cn-lec-ch06 trang 69](../assets/cn-lec-ch06/p0069.webp)


## Trang 70 — Web Mail
<a id="p70"></a>

Web Mail
- Sử dụng Web browser như một MUA
- MUA và MTA giao tiếp thông qua máy chủ Web mail
- MUA sử dụng giao thức HTTP
- Ví dụ:
- Gmail,
- Hotmail,
- Outlook Mail, etc.
- Ngày nay, rất nhiều các dịch vụ email cho phép truy cập thông qua giao diện web
- http://mail.hust.edu.vn
- http://mail.soict.hust.edu.vn
70


![cn-lec-ch06 trang 70](../assets/cn-lec-ch06/p0070.webp)


## Trang 71 — Khuôn dạng thông điệp thư điện tử
<a id="p71"></a>

Khuôn dạng thông điệp thư điện tử
RFC 822: Định nghĩa khuôn
dạng
- Phần đầu
- To:
- From:
- Subject:
- Phần thân
- Biểu diễn dưới dạng mã
ASCII
71
header
body
Dòng
trắng


![cn-lec-ch06 trang 71](../assets/cn-lec-ch06/p0071.webp)


## Trang 72 — Tiêu chuẩn MIME
<a id="p72"></a>

Tiêu chuẩn MIME
- Biểu diễn nội dung email có chứa dữ liệu đa phương tiện
- MIME: multimedia mail extension, RFC 2045, 2056
- Thêm một dòng trong phần đầu chỉ rõ khuôn dạng dữ liệu gửi đi
72
From: alice@crepes.fr
To: bob@hamburger.edu
Subject: Picture of yummy crepe.
MIME-Version: 1.0
Content-Transfer-Encoding: base64
Content-Type: image/jpeg
base64 encoded data .....
.........................
......base64 encoded data
multimedia data
type, subtype,
parameter declaration
method used
to encode data
MIME version
encoded data


![cn-lec-ch06 trang 72](../assets/cn-lec-ch06/p0072.webp)


## Trang 73
<a id="p73"></a>

5. Dịch vụ truyền tệp (FTP)


![cn-lec-ch06 trang 73](../assets/cn-lec-ch06/p0073.webp)


## Trang 74 — FTP: File Transfer Protocol
<a id="p74"></a>

FTP: File Transfer Protocol
- Mô hình Client-server
- Trao đổi file giữa các máy
- Sử dụng TCP, cổng dịch vụ 20,
21
74
TCP data
connection, port 20
(Active mode)
FTP
server
user
interface
FTP
client
local file system remote file system
user
TCP control
connection, port 21
• Điều khiển Out-of-band :
• Lệnh của FTP : cổng 21
• Dữ liệu: cổng 20
• Người dùng phải đăng nhập
trước khi truyền file
• Một số server cho phép người
dùng với tên là anonymous


![cn-lec-ch06 trang 74](../assets/cn-lec-ch06/p0074.webp)


## Trang 75 — Lệnh và mã trả lời
<a id="p75"></a>

Lệnh và mã trả lời
Một số ví dụ
- USER username
- PASS password
- LIST : trả về danh sách
file
- RETR filename Lấy file
- STOR filename Đặt file
lên máy chủ
Ví dụ về mã trả lời
- 331 Username OK, password
required
- 125 data connection already
open; transfer starting
- 425 Can’t open data
connection
- 452 Error writing file
75


![cn-lec-ch06 trang 75](../assets/cn-lec-ch06/p0075.webp)


## Trang 76 — Tài liệu tham khảo
<a id="p76"></a>

Tài liệu tham khảo
- Bài giảng có sử dụng các hình vẽ từ
- Tài liệu của trường đại học Keio và Ritsumekan
- Tài liệu “Computer Network, a top down approach” của
J.F Kurose và K.W. Ross
76


![cn-lec-ch06 trang 76](../assets/cn-lec-ch06/p0076.webp)
