## q-cn-exam-final-scan-01

| Chuẩn | Tốc độ tối đa | Mẹo nhớ |
|---|---|---|
| Ethernet | **10 Mbps** | bản gốc |
| Fast Ethernet | **100 Mbps** | nhanh gấp 10 |
| Giga Ethernet | **1000 Mbps** | giga là 1000 mega |

Mỗi thế hệ nhanh gấp 10 lần thế hệ trước.

## q-cn-exam-final-scan-06

1. HTTP 1.0 dùng **kết nối không duy trì**: mỗi kết nối TCP chỉ tải được một đối tượng rồi đóng.
2. Đếm đối tượng: 1 tệp HTML và 5 ảnh, tổng 6.
3. Vậy cần **6 kết nối TCP**.

**So sánh:** HTTP 1.1 giữ kết nối mở, nếu tất cả nằm trên cùng máy chủ thì chỉ cần 1 kết nối.

> **Dễ nhầm:** quên đếm chính tệp HTML nên trả lời 5.

## q-cn-exam-final-scan-07

| Bản ghi | Cho biết | Ví dụ |
|---|---|---|
| **A** | Tên miền ứng với địa chỉ IPv4 nào | `www.example.com → 1.2.3.4` |
| **NS** | Máy chủ nào được **ủy quyền** quản lý vùng | `example.com → ns1.example.com` |
| **SOA** | Máy chủ gốc chịu trách nhiệm về vùng, nơi trả lời có thẩm quyền | máy chủ chính, số phiên bản dữ liệu |

> **Mẹo nhớ:** A là Address, NS là Name Server, SOA là Start Of Authority.

## q-cn-exam-final-scan-08

Hai cơ chế khác nhau ở việc máy chủ làm gì **khi không có sẵn câu trả lời**.

| | Đệ quy | Tương tác |
|---|---|---|
| Khi không biết | Tự đi hỏi máy chủ khác, rồi trả kết quả cuối: (3) | Trả về địa chỉ máy chủ khác để bên hỏi tự đi hỏi: (4) |
| Cài đặt | Cơ chế **mở rộng**: (1) | Cơ chế **mặc định**: (2) |
| Gánh nặng | Dồn lên máy chủ được hỏi | Dồn lên bên hỏi |

Hình dung khi hỏi đường: đệ quy là người ta đi hỏi giùm bạn. Tương tác là người ta chỉ bạn sang hỏi người khác.

## q-cn-exam-final-scan-09

Mã **200 OK**. Chữ số đầu cho biết nhóm:

| Nhóm | Ý nghĩa | Hay gặp |
|---|---|---|
| 1xx | Thông tin | 100 Continue |
| 2xx | **Thành công** | 200 OK |
| 3xx | Chuyển hướng | 301 chuyển vĩnh viễn, 304 không đổi |
| 4xx | Lỗi phía máy khách | 400, 403, 404 |
| 5xx | Lỗi phía máy chủ | 500, 503 |

## q-cn-exam-final-scan-11

1. $cwnd=29200\ge ssthresh=16060$: đang **tránh tắc nghẽn**.
2. ACK thành công, cộng 1 MSS: $cwnd=29200+1460=30660$.
3. Lượng gửi: $\min(30660,\ 20000)=$ **20000 byte**.

Bên nhận chỉ còn chỗ cho 20000 byte nên Receive Window quyết định.

## q-cn-exam-final-scan-13

| Địa chỉ | Số bit | Dùng ở tầng |
|---|---|---|
| Số hiệu cổng | **16** | Giao vận |
| IPv4 | **32** | Mạng |
| MAC | **48** | Liên kết dữ liệu |
| IPv6 | **128** | Mạng |

Số hiệu cổng 16 bit nên có giá trị từ 0 đến 65535.

## q-cn-exam-final-scan-14

**Quy tắc AMI:** mức 0 V là bit 0. Mức +V hoặc −V đều là bit 1, các bit 1 luân phiên dấu.

| Mức | +V | −V | +V | 0 | 0 | 0 | −V | +V |
|---|---|---|---|---|---|---|---|---|
| Bit | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 |

```song
bit | 1 1 1 0 0 0 1 1
AMI
```

Chuỗi bit là **11100011**. Kiểm tra: các xung lần lượt +, −, +, −, + nên luân phiên đúng.

> **Dễ nhầm:** đọc −V thành bit 0 như NRZ-L. Với AMI, chỉ mức 0 V mới là bit 0.

## q-cn-exam-final-scan-16

| Giao thức | Dịch vụ | Cổng |
|---|---|---|
| SMTP | **Gửi email** | 25 |
| HTTP | **World Wide Web** | 80 |
| POP | **Nhận email** | 110 |
| IMAP | **Nhận email** | 143 |
| FTP | **Truyền file** | 21 điều khiển, 20 dữ liệu |

POP thường tải thư về máy rồi xóa trên máy chủ. IMAP giữ thư trên máy chủ và đồng bộ nhiều thiết bị.

> **Mẹo nhớ:** SMTP có chữ S như **S**end, tức gửi.

## q-cn-exam-final-scan-17

| Đặc điểm | Kỹ thuật | Lý do |
|---|---|---|
| (1) Gửi đi ngay | **Gói** | Không cần giai đoạn thiết lập |
| (2) Thiết lập kênh trước | **Kênh** | Phải dành riêng đường trước khi truyền |
| (3) Có thể sai thứ tự | **Gói** | Mỗi gói tự tìm đường |
| (4) Luôn đi cùng tuyến | **Kênh** | Tuyến cố định suốt phiên |
| (5) Tài nguyên dùng riêng | **Kênh** | Không chia sẻ với phiên khác |

## q-cn-exam-final-scan-27

| Đặc điểm | Phương pháp | Từ khóa |
|---|---|---|
| (1) Chia sẻ bảng định tuyến với hàng xóm | **Véc tơ khoảng cách** | bảng, hàng xóm |
| (2) Tính lại khi có thông tin liên kết | **Trạng thái liên kết** | liên kết |
| (3) Thu thập liên kết của các router | **Trạng thái liên kết** | liên kết |
| (4) Tính lại khi có bảng từ hàng xóm | **Véc tơ khoảng cách** | bảng, hàng xóm |

> **Mẹo nhớ:** thấy "bảng định tuyến" và "hàng xóm" chọn véc tơ khoảng cách. Thấy "liên kết" chọn trạng thái liên kết.

## q-cn-exam-final-scan-33

| Ứng dụng | Giao vận | Lý do |
|---|---|---|
| SMTP | **TCP** | Mất một phần thư là hỏng |
| FTP | **TCP** | Tệp phải nguyên vẹn |
| DNS | **UDP** | Hỏi đáp ngắn, cần nhanh |
| HTTP | **TCP** | Trang web phải đủ và đúng |

DNS cũng dùng TCP khi câu trả lời lớn, nhưng truy vấn thông thường là UDP.

## q-cn-exam-final-scan-39

1. Phát một gói: $\dfrac{1000\cdot8}{10^7}=0{,}8$ ms.
2. Lan truyền một chiều: $\dfrac2{200000}=10^{-5}$ s $=0{,}01$ ms.
3. B xử lý: $100\ \mu s=0{,}1$ ms.
4. Một chu kỳ stop-and-wait: $0{,}8+0{,}01+0{,}1+0{,}01=0{,}92$ ms.
5. 100 gói: $100\cdot0{,}92=$ **92 ms**.

```mermaid
sequenceDiagram
    participant A
    participant B
    Note over A: phát gói 0,8 ms
    A->>B: lan truyền 0,01 ms
    Note over B: xử lý 0,1 ms
    B->>A: ACK lan truyền 0,01 ms
    Note over A: hết 0,92 ms, gửi gói kế tiếp
```

> **Dễ nhầm:** quên lan truyền chiều về, hoặc quên đổi 100 micro giây ra 0,1 ms.

## q-cn-exam-final-scan-45

1. Gói chở các byte từ 5601 đến $5601+1400-1=7000$.
2. ACK Number là byte **tiếp theo** đang chờ: **7001**.

$$ACK=SEQ+\text{số byte dữ liệu}$$

> **Dễ nhầm:** trả lời 7000. ACK không phải byte cuối đã nhận mà là byte kế tiếp.

## q-cn-exam-final-scan-47

| Đặc điểm | Hình trạng |
|---|---|
| (1) Một đường truyền chung cho mọi nút | **Trục** |
| (2) Có liên kết giữa mọi cặp nút | **Lưới** |
| (3) Mọi nút nối vào thiết bị trung tâm | **Sao** |
| (4) Nối thành đường khép kín | **Vòng** |

```svg
<svg viewBox="0 0 600 140" width="600" height="140"><path class="l" d="M10 60H130M30 60V35M70 60V35M110 60V35"/><circle class="pt" cx="30" cy="30" r="7"/><circle class="pt" cx="70" cy="30" r="7"/><circle class="pt" cx="110" cy="30" r="7"/><text x="70" y="128" text-anchor="middle">Trục</text><path class="l" d="M190 25H270V95H190ZM190 25L270 95M270 25L190 95"/><circle class="pt" cx="190" cy="25" r="7"/><circle class="pt" cx="270" cy="25" r="7"/><circle class="pt" cx="190" cy="95" r="7"/><circle class="pt" cx="270" cy="95" r="7"/><text x="230" y="128" text-anchor="middle">Lưới</text><path class="l" d="M380 60L340 25M380 60L420 25M380 60L340 95M380 60L420 95"/><circle class="pt" cx="340" cy="25" r="7"/><circle class="pt" cx="420" cy="25" r="7"/><circle class="pt" cx="340" cy="95" r="7"/><circle class="pt" cx="420" cy="95" r="7"/><rect class="on" x="368" y="48" width="24" height="24"/><text x="380" y="128" text-anchor="middle">Sao</text><circle class="l" cx="530" cy="60" r="38"/><circle class="pt" cx="530" cy="22" r="7"/><circle class="pt" cx="568" cy="60" r="7"/><circle class="pt" cx="530" cy="98" r="7"/><circle class="pt" cx="492" cy="60" r="7"/><text x="530" y="128" text-anchor="middle">Vòng</text></svg>
```

## q-cn-exam-final-scan-48

**Go-back-N:** gói nào time-out thì phát lại gói đó **và mọi gói đã gửi sau nó**.

```mang
Lượt 1: phát cả cửa sổ, gói 1 bị time-out
gói | *1 ~2 ~3 ~4 ~5
Lượt 2: phát lại từ gói 1, cộng 5 lượt phát
gói | !1 !2 !3 !4 !5
Tiếp tục các gói còn lại
gói | !6 !7 !8 !9 !10
```

Số gói đã phát: $5+5+5=$ **15**.

**Giả thiết:** các lần phát sau đều thành công. Nếu là Selective Repeat và chỉ gói 1 mất thì chỉ phát thêm một gói, tổng 11.

## q-cn-exam-final-scan-56

1. Chia khối: 0010, 1001, 0001.
2. Cộng: $0010+1001=1011$, rồi $1011+0001=1100$. Không tràn nên không cần cộng quay vòng.
3. Đảo bit: $1100\to$ **0011**.

**Kiểm tra:** $1100+0011=1111$, đúng.

## q-cn-exam-final-scan-59

| Đặc điểm | Phương pháp | Lý do |
|---|---|---|
| (1) Lần lượt sử dụng | **Token passing** | Ai giữ thẻ bài thì được phát |
| (2) Kiểm tra sóng mang | **CSMA** | CS là Carrier Sense, cảm nhận sóng mang |
| (3) Mỗi nút một băng tần | **FDMA** | F là Frequency, tần số |
| (4) Phát ngay, không kiểm tra | **Pure ALOHA** | Có dữ liệu là phát |

## q-cn-exam-gk20202-c01

| Giao thức | Tầng | Vì sao |
|---|---|---|
| HTTP | Ứng dụng | Trao đổi trang web |
| UDP | Giao vận | Truyền giữa hai tiến trình |
| IP | Mạng | Địa chỉ và chuyển gói |
| ICMP | Mạng | Báo lỗi cho IP |
| OSPF | Mạng | Tìm đường |
| CSMA | Liên kết dữ liệu | Điều khiển truy nhập đường truyền |
| Ethernet | Liên kết dữ liệu, có cả phần vật lý | Định nghĩa khung và cáp |
| Manchester | Vật lý | Biến bit thành mức điện áp |

## q-cn-exam-gk20202-c02

Làm với ví dụ trong đề, mã số 12345678.

### a) Địa chỉ IP

Chèn dấu chấm sau mỗi hai chữ số: **12.34.56.78**.

### b) Địa chỉ mạng với /27

1. /27 còn 5 bit máy, mỗi khối $2^5=32$ địa chỉ.
2. Khối chứa 78: $\lfloor78/32\rfloor=2$, bắt đầu tại $2\cdot32=64$.
3. Địa chỉ mạng: **12.34.56.64 /27**.

**Kiểm tra nhị phân:** $78=010|01110$, giữ 3 bit đầu, xóa 5 bit sau được $010|00000=64$.

**Với mã số của bạn:** byte cuối chia 32, lấy phần nguyên, nhân lại 32. Ví dụ byte cuối 45 cho mạng .32; byte cuối 99 cho mạng .96.

## q-cn-exam-gk20202-c03

**Dữ kiện:** $L=100$ byte $=800$ bit, $R=100$ kbps, trễ một chiều $t_P=20$ ms.

### a) Công thức hiệu suất

1. Phát một khung: $t_F=\dfrac LR=\dfrac{800}{100000}=8$ ms.
2. ACK của khung đầu về sau $t_F+2t_P=48$ ms. Đó là một chu kỳ.
3. Trong chu kỳ này bên gửi phát được tối đa $W$ khung, mất $W\cdot t_F$.

$$\eta=\begin{cases}\dfrac{W\,t_F}{t_F+2t_P} & \text{nếu } W\,t_F<t_F+2t_P\\[2mm]1 & \text{nếu } W\,t_F\ge t_F+2t_P\end{cases}$$

Trường hợp thứ hai: ACK về trước khi hết cửa sổ, bên gửi phát liên tục nên đạt 100%. Công thức bỏ qua thời gian phát ACK.

### b) Kích thước cửa sổ để đạt 50%

$$\frac{8W}{48}=0{,}5\Rightarrow W=3$$

Vậy **W = 3**. Muốn đạt 100% thì $W\ge\dfrac{48}8=6$.

## q-cn-exam-gk20202-c04

Làm với N = 3, các trường hợp khác ở bảng cuối.

### a) Giá trị N

N = (chữ số cuối của mã số) mod 5, cộng 2. Kết quả luôn từ 2 đến 6.

### b) Địa chỉ mạng và mặt nạ

1. Tìm số bit mượn: $2^1=2<3\le2^2=4$, mượn **2 bit**.
2. Mặt nạ: $24+2=$ **/26**, tức 255.255.255.192.
3. Bước nhảy: $2^{32-26}=64$.

| Mạng | Địa chỉ mạng | Dùng được | Quảng bá |
|---|---|---|---|
| 1 | 192.168.4.0 | .1 đến .62 | .63 |
| 2 | 192.168.4.64 | .65 đến .126 | .127 |
| 3 | 192.168.4.128 | .129 đến .190 | .191 |
| dư | 192.168.4.192 | .193 đến .254 | .255 |

### c) Số máy tối đa

$2^6-2=$ **62 máy** mỗi mạng.

| N | Bit mượn | Mặt nạ | Bước nhảy | Số máy |
|---|---|---|---|---|
| 2 | 1 | /25 | 128 | 126 |
| 3, 4 | 2 | /26 | 64 | 62 |
| 5, 6 | 3 | /27 | 32 | 30 |

## q-cn-exam-gk20202-c05

**Hướng làm:** đếm số mạng trước. Mỗi LAN là một mạng, mỗi đường nối hai router cũng là một mạng. Ở đây có 3 LAN và 3 đường nối, tổng 6 mạng.

### a) Gán địa chỉ

LAN dùng /24, đường nối hai router chỉ cần 2 địa chỉ nên dùng /30.

| Mạng | Địa chỉ mạng | Đầu thứ nhất | Đầu thứ hai |
|---|---|---|---|
| Hanoi LAN | 192.168.1.0/24 | Hanoi eth0 = .1 | hn-workstation = .10 |
| Saigon LAN | 192.168.2.0/24 | Saigon eth0 = .1 | sg-workstation = .10 |
| Danang LAN | 192.168.3.0/24 | Danang eth0 = .1 | dn-workstation = .10 |
| Hanoi – Saigon | 10.0.0.0/30 | Hanoi eth1 = 10.0.0.1 | Saigon eth1 = 10.0.0.2 |
| Hanoi – Danang | 10.0.0.4/30 | Hanoi eth2 = 10.0.0.5 | Danang eth1 = 10.0.0.6 |
| Saigon – Danang | 10.0.0.8/30 | Saigon eth2 = 10.0.0.9 | Danang eth2 = 10.0.0.10 |

Mặt nạ: /24 là 255.255.255.0, /30 là 255.255.255.252. Cổng Internet của Hanoi đã có sẵn là 4.7.10.10.

### b) Địa chỉ mạng của các LAN

Hanoi 192.168.1.0, Saigon 192.168.2.0, Danang 192.168.3.0.

### c) Bảng định tuyến

**Router Hanoi**

| Đích | Chặng kế tiếp | Cổng |
|---|---|---|
| 192.168.1.0/24 | trực tiếp | eth0 |
| 10.0.0.0/30 | trực tiếp | eth1 |
| 10.0.0.4/30 | trực tiếp | eth2 |
| 192.168.2.0/24 | 10.0.0.2 | eth1 |
| 192.168.3.0/24 | 10.0.0.6 | eth2 |
| 0.0.0.0/0 | router của nhà cung cấp | cổng Internet |

**Router Saigon**

| Đích | Chặng kế tiếp | Cổng |
|---|---|---|
| 192.168.2.0/24 | trực tiếp | eth0 |
| 10.0.0.0/30 | trực tiếp | eth1 |
| 10.0.0.8/30 | trực tiếp | eth2 |
| 192.168.3.0/24 | 10.0.0.10 | eth2 |
| 0.0.0.0/0 | 10.0.0.1 | eth1 |

**Router Danang**

| Đích | Chặng kế tiếp | Cổng |
|---|---|---|
| 192.168.3.0/24 | trực tiếp | eth0 |
| 10.0.0.4/30 | trực tiếp | eth1 |
| 10.0.0.8/30 | trực tiếp | eth2 |
| 192.168.2.0/24 | 10.0.0.9 | eth2 |
| 0.0.0.0/0 | 10.0.0.5 | eth1 |

Tuyến mặc định của Saigon và Danang trỏ về Hanoi nên đã bao luôn cả Hanoi LAN. Mỗi máy trạm đặt default gateway là địa chỉ .1 trong LAN của mình. Vì địa chỉ LAN là địa chỉ cục bộ nên router Hanoi cần bật NAT để ra Internet.

> **Dễ nhầm:** hai đầu một đường nối phải **cùng mạng con**, còn các cổng khác nhau của một router phải **khác mạng con**.

## q-cn-exam-gk20202-c06

**Không đủ.** IP chỉ đưa gói tới đúng **máy**, trong khi một máy chạy nhiều tiến trình cùng lúc. UDP thêm đúng hai thứ còn thiếu:

1. **Số hiệu cổng** nguồn và đích, để hệ điều hành trao dữ liệu cho đúng tiến trình.
2. **Checksum** bao cả phần dữ liệu. Checksum của IP chỉ kiểm tra tiêu đề IP.

**Sao không dùng luôn TCP?** TCP phải bắt tay, phát lại, giữ thứ tự, nên tốn thời gian và tiêu đề lớn hơn. Các ứng dụng như DNS, thoại, video trực tiếp cần nhanh hơn cần đủ. UDP phục vụ nhóm này với tiêu đề chỉ 8 byte.

## q-cn-exam-gk20211-c01

```song
bit | 0 0 0 0 1 0 1 0
NRZ-L
Manchester
```

**NRZ-L:** giữ một mức suốt thời gian bit. Bit 1 ở +V, bit 0 ở −V.

**Manchester:** đổi mức ở giữa bit. Bit 0 đi xuống, bit 1 đi lên.

**Nhận xét:** bốn bit 0 đầu làm NRZ-L nằm yên một mức nên bên nhận dễ mất đồng bộ. Manchester vẫn đổi mức đều đặn nên tự đồng bộ được.

## q-cn-exam-gk20211-c02

| Tầng | Giao thức trong đề |
|---|---|
| Ứng dụng | **DNS, HTTP** |
| Giữa ứng dụng và giao vận | **SSL**, đáp án của môn xếp vào tầng giao vận |
| Mạng | **IP, ICMP** |
| Liên kết dữ liệu | **CSMA, TDMA, ALOHA** |

Ba cái tên ở tầng liên kết dữ liệu đều là phương pháp **điều khiển truy nhập đường truyền**.

## q-cn-exam-gk20211-c03

**Hướng làm:** tính khoảng địa chỉ của từng dòng theo byte thứ ba, xem 90 rơi vào đâu.

| Dòng | Độ dài khối | Khoảng byte thứ ba | Chứa 90? |
|---|---|---|---|
| 67.125.64.0 /19 | $2^{24-19}=32$ | 64–95 | **có** |
| 67.125.0.0 /17 | $2^{24-17}=128$ | 0–127 | **có** |
| 67.125.96.0 /19 | 32 | 96–127 | không |
| 67.125.128.0 /17 | 128 | 128–255 | không |

Hai dòng cùng khớp. Theo quy tắc **khớp tiền tố dài nhất**, /19 dài hơn /17 nên chọn dòng đầu: chuyển ra **Eth0**.

> **Vì sao chọn tiền tố dài hơn:** nó mô tả một vùng nhỏ hơn, tức chỉ đường chính xác hơn.

## q-cn-exam-gk20211-c04

**Đề thiếu dữ kiện:** không cho tổng lượng dữ liệu. Vì vậy lập công thức cho $k$ gói rồi thay số khi biết $k$. Lấy $N=45$ kbps theo ví dụ.

**Tính trước**

1. Phát một gói: $t_F=\dfrac{100\cdot8}{45000}=17{,}78$ ms.
2. Phát ACK: $t_{ACK}=\dfrac8{45000}=0{,}18$ ms.
3. Trễ đi và về: $2\cdot20=40$ ms.

### a) Stop-and-wait

Mỗi gói mất trọn một chu kỳ: $17{,}78+0{,}18+40=57{,}96$ ms.

$$T_a=57{,}96\,k\text{ ms}$$

### b) Cửa sổ trượt, W = 8

1. Phát 8 gói mất $8\cdot17{,}78=142{,}2$ ms.
2. ACK đầu tiên về sau 57,96 ms, sớm hơn 142,2 ms. Bên gửi **không bao giờ phải dừng**.
3. Thời gian là phát liên tục $k$ gói, cộng thời gian chờ ACK cuối:

$$T_b=17{,}78\,k+0{,}18+40\text{ ms}$$

**Ví dụ** $k=10^5$ gói: $T_a\approx5796$ s, $T_b\approx1778$ s. Cửa sổ trượt nhanh hơn khoảng 3,3 lần.

## q-cn-exam-gk20211-c05

Làm với N = 3 theo ví dụ mã số tận cùng 5.

### a) Giá trị N

$N=5\bmod4+2=1+2=3$.

### b) Địa chỉ mạng và mặt nạ

1. $2^1<3\le2^2$ nên mượn **2 bit**.
2. Mặt nạ: /26, tức 255.255.255.192.
3. Bước nhảy $2^6=64$: chọn 3 trong 4 mạng **10.10.1.0**, **10.10.1.64**, **10.10.1.128**, còn dư 10.10.1.192.

### c) Số máy

$2^6-2=$ **62 máy** mỗi mạng.

| N | Bit mượn | Mặt nạ | Các mạng con | Số máy |
|---|---|---|---|---|
| 2 | 1 | /25 | .0, .128 | 126 |
| 3, 4 | 2 | /26 | .0, .64, .128, .192 | 62 |
| 5 | 3 | /27 | .0, .32, .64, .96, … .224 | 30 |

## q-cn-exam-gk20211-c06

**Hướng làm:** mỗi router có 4 loại dòng: mạng nối trực tiếp, hai mạng ở xa, và tuyến mặc định ra Internet. Chặng kế tiếp là địa chỉ của **router bên kia**.

**Router B**

| Đích | Chặng kế tiếp | Cổng ra |
|---|---|---|
| 155.0.0.0/8 | trực tiếp | cổng LAN |
| 133.133.0.0/16 | C1 | B1 |
| 203.203.203.0/24 | D1 | B2 |
| 0.0.0.0/0 | D1 | B2 |

**Router C**

| Đích | Chặng kế tiếp | Cổng ra |
|---|---|---|
| 133.133.0.0/16 | trực tiếp | cổng LAN |
| 155.0.0.0/8 | B1 | C1 |
| 203.203.203.0/24 | D2 | C2 |
| 0.0.0.0/0 | D2 | C2 |

**Router D**

| Đích | Chặng kế tiếp | Cổng ra |
|---|---|---|
| 203.203.203.0/24 | trực tiếp | cổng LAN |
| 155.0.0.0/8 | B2 | D1 |
| 133.133.0.0/16 | C2 | D2 |
| 0.0.0.0/0 | X | D3 |

**Rút gọn:** ở B và C, dòng 203.203.203.0/24 có cùng chặng kế tiếp với tuyến mặc định nên có thể bỏ.

## q-cn-exam-gk20211-c07

TCP đoán tắc nghẽn qua việc **mất gói**. Có hai dấu hiệu, mức nặng nhẹ khác nhau.

| Dấu hiệu | Suy ra | Xử lý |
|---|---|---|
| **Time-out**: không nhận được ACK nào | Tắc nặng, gói không qua được | $ssthresh=\dfrac{cwnd}2$, $cwnd=1$ MSS, quay lại **Slow Start** |
| **3 ACK trùng**: các gói sau vẫn tới nơi | Tắc nhẹ, chỉ mất một gói | $ssthresh=\dfrac{cwnd}2$, $cwnd=ssthresh$, chuyển sang **tránh tắc nghẽn**, phát lại ngay gói mất |

**Ví dụ** $cwnd=16$ MSS: time-out đưa về 1 rồi 2, 4, 8, 9…; ba ACK trùng đưa về 8 rồi 9, 10, 11…

## q-cn-exam-k53-tl01

*Câu này thuộc phần mạng viễn thông của đề cũ, bài giảng hiện tại không có. Dưới đây là gợi ý trả lời dựa trên kiến thức chung.*

**NGN** (mạng thế hệ kế tiếp) là mạng dùng chung một nền chuyển mạch gói IP cho cả thoại, dữ liệu và video.

### Yếu tố thúc đẩy

1. **Dữ liệu tăng vượt thoại.** Mạng điện thoại thiết kế cho thoại, giữ kênh riêng nên lãng phí khi truyền dữ liệu.
2. **Mỗi dịch vụ một mạng riêng** làm chi phí đầu tư, vận hành cao.
3. **Khó thêm dịch vụ mới** vì phần điều khiển nằm cứng trong từng tổng đài.
4. **Công nghệ đã chín:** cáp quang rẻ, mã hóa thoại tốt, VoIP và QoS trên IP.
5. **Cạnh tranh và mở cửa thị trường** buộc nhà mạng giảm giá, thêm tiện ích.

### Ý tưởng cốt lõi

Tách **điều khiển** khỏi **truyền tải**, chia thành bốn lớp: truy nhập, truyền tải IP, điều khiển (softswitch), dịch vụ.

### Tại Việt Nam

Các nhà mạng lớn đã lần lượt thay tổng đài chuyển mạch kênh bằng lõi IP/MPLS, sau đó tới cáp quang tới nhà, 4G và VoLTE đều chạy trên lõi IP. Phần này nên bổ sung số liệu mới nhất từ nguồn chính thức.

## q-cn-exam-k53-tl02

*Phần mạng viễn thông của đề cũ, bài giảng hiện tại không có. Gợi ý trả lời theo kiến thức chung.*

**MG** (Media Gateway) xử lý **dòng thoại**, **MGC** (Media Gateway Controller, còn gọi là softswitch) **ra lệnh**.

```mermaid
flowchart LR
    P["Mạng điện thoại<br/>PSTN"] -- thoại TDM --> MG["MG<br/>đổi TDM ↔ gói RTP"]
    MG -- gói RTP --> IP["Mạng IP"]
    MGC["MGC<br/>điều khiển cuộc gọi"] -. "MGCP hoặc H.248" .-> MG
    P -. báo hiệu số 7 .-> SG["Cổng báo hiệu"] -. SIGTRAN .-> MGC
```

| | MGC | MG |
|---|---|---|
| Lớp | Điều khiển | Truy nhập, truyền tải |
| Việc chính | Xử lý báo hiệu, định tuyến cuộc gọi, tính cước, điều khiển nhiều MG | Mã hóa thoại, đóng gói RTP, khử vọng, phát âm mời quay số |
| Không làm | Không chạm vào dòng thoại | Không tự quyết định cuộc gọi |

**Hoạt động khi có cuộc gọi**

1. Thuê bao nhấc máy, MG báo cho MGC.
2. MGC ra lệnh phát âm mời quay số và thu số.
3. MGC phân tích số, tìm MG phía bị gọi.
4. MGC lệnh cho hai MG mở kết nối, trao đổi địa chỉ IP và cổng của nhau.
5. Thoại đi thẳng giữa hai MG bằng RTP, không qua MGC.
6. Gác máy, MGC lệnh giải phóng và ghi cước.

## q-cn-exam-k53-tl03

*Phần mạng viễn thông của đề cũ, bài giảng hiện tại không có. Gợi ý trả lời theo kiến thức chung.*

Báo hiệu là các bản tin dùng để **thiết lập, duy trì và giải phóng** cuộc gọi, tách khỏi dòng thoại.

| Giao thức | Dùng giữa | Vai trò | Ví dụ |
|---|---|---|---|
| **H.323** | Đầu cuối – gateway | Bộ chuẩn hội nghị đa phương tiện đời đầu | Hội nghị truyền hình |
| **SIP** | Đầu cuối – máy chủ, MGC – MGC | Mở và đóng phiên, dạng văn bản như HTTP | Gọi VoIP, VoLTE |
| **MGCP, H.248/MEGACO** | MGC – MG | MGC điều khiển MG theo kiểu chủ – tớ | Lệnh cho MG phát chuông |
| **SIGTRAN** | Cổng báo hiệu – MGC | Chở báo hiệu số 7 trên mạng IP | Nối NGN với mạng điện thoại cũ |
| **BICC** | MGC – MGC | Báo hiệu cuộc gọi độc lập với mạng tải | Thay tổng đài chuyển tiếp |

**Ví dụ SIP:** A gửi `INVITE` → B trả `180 Ringing` rồi `200 OK` → A gửi `ACK` → nói chuyện qua RTP → `BYE` để kết thúc.

> **Cách nhớ:** SIP, H.323 và BICC là "ngang hàng". MGCP và H.248 là "chủ ra lệnh cho tớ".

## q-cn-exam-k53-tl04

*Phần chuyển mạch số của đề cũ, bài giảng hiện tại không có. Lời giải dùng giả thiết chuẩn của thoại số: mỗi mẫu 8 bit, một khung 125 µs.*

### a) Nguyên tắc và sơ đồ

Tầng T đổi **khe thời gian**, tầng S đổi **đường**. Ghép lại thì một khe bất kỳ ở đường vào nối được với một khe ở đường ra khác.

```mermaid
flowchart LR
    I["8 đường vào<br/>mỗi đường 128 khe"] --> T["8 khối T<br/>đổi khe thời gian"] --> S["Ma trận S 8 × 8<br/>đổi đường"] --> O["8 đường ra"]
    CT["Bộ nhớ điều khiển C-MEM"] -.-> T
    CS["Bộ nhớ điều khiển của S"] -.-> S
    CPU["Bộ xử lý"] -.-> CT
    CPU -.-> CS
```

| Khối | Chức năng | Vào | Ra |
|---|---|---|---|
| S-MEM | Lưu mẫu thoại của một khung, ghi tuần tự | Mẫu 8 bit | Mẫu 8 bit theo thứ tự mới |
| C-MEM của T | Cho biết khe ra này phải đọc ô nào | Số khe | Địa chỉ S-MEM |
| Ma trận S | Đóng điểm nối giữa đường vào và đường ra | 8 đường | 8 đường |
| C-MEM của S | Cho biết khe này đóng điểm nối nào | Số khe | Số đường vào |

**Ví dụ:** nối đường vào 1 khe 5 với đường ra 3 khe 20. Mẫu ghi vào ô 5 của S-MEM 1. Ở khe 20, C-MEM đọc ô 5 ra, cùng lúc ma trận S nối đường 1 với đường 3.

### b) Dung lượng bộ nhớ

| Bộ nhớ | Cách tính | Kết quả |
|---|---|---|
| S-MEM | $8\cdot128\cdot8$ bit | 8192 bit |
| C-MEM của T | $8\cdot128\cdot\log_2128=8\cdot128\cdot7$ | 7168 bit |
| C-MEM của S | $8\cdot128\cdot\log_28=8\cdot128\cdot3$ | 3072 bit |
| **Tổng** | | **18432 bit** |

Nếu C-MEM của S cần thêm một bit để báo "khe rỗi" thì là $8\cdot128\cdot4=4096$ bit.

**Thời gian ghi đọc:** mỗi khe dài $\dfrac{125}{128}=0{,}977\ \mu s$. Trong một khe phải làm một lần ghi và một lần đọc, nên mỗi thao tác được tối đa

$$t\le\frac{0{,}977}2\approx0{,}488\ \mu s=488\text{ ns}$$

### c) Ưu, nhược điểm

- **Ưu điểm:** đơn giản, ít bộ nhớ, trễ nhỏ vì chỉ có một tầng T, dung lượng lớn hơn tầng T đơn.
- **Nhược điểm:** **có thể phong tỏa**. Nếu hai khe ở cùng một đường vào cần đi tới hai đường ra khác nhau nhưng cùng số khe ra thì không nối đồng thời được. Muốn hết phong tỏa phải dùng ba tầng như T-S-T.

## q-cn-exam-k53-tl05

*Phần chuyển mạch số của đề cũ, bài giảng hiện tại không có. Đề không cho số khối T ở giữa, gọi là $k$. Giả thiết mẫu 8 bit.*

### a) Tổng dung lượng bộ nhớ

Cấu trúc: ma trận S vào $8\times k$, $k$ khối T, ma trận S ra $k\times4$.

| Bộ nhớ | Cách tính |
|---|---|
| S-MEM của $k$ khối T | $k\cdot128\cdot8$ |
| C-MEM của $k$ khối T | $k\cdot128\cdot7$ |
| Điều khiển S vào, theo 8 đường vào | $8\cdot128\cdot\lceil\log_2k\rceil$ |
| Điều khiển S ra, theo 4 đường ra | $4\cdot128\cdot\lceil\log_2k\rceil$ |

$$M=1920k+1536\lceil\log_2k\rceil\text{ bit}$$

Ví dụ $k=11$: $M=1920\cdot11+1536\cdot4=27264$ bit.

### b) Khả năng tiếp thông

Muốn nối phải tìm một khối T có **khe ghi rỗi** đúng lúc khe vào và **khe đọc rỗi** đúng lúc khe ra.

- Tại một khe vào, tối đa $8-1=7$ khối T bị các đường vào khác chiếm.
- Tại một khe ra, tối đa $4-1=3$ khối T bị các đường ra khác chiếm.
- Xấu nhất là $7+3=10$ khối khác nhau đều bận, cần thêm một khối nữa.

$$k\ge8+4-1=11\Rightarrow\text{không phong tỏa}$$

Nếu $k<11$ thì vẫn có thể phong tỏa. Mặt khác đầu ra chỉ có $4\cdot128=512$ khe, nên nhiều nhất 512 trong 1024 khe vào được nối cùng lúc.

### c) Ví dụ kết nối

Nối thuê bao ở **đường vào 2, khe 10** với thuê bao ở **đường ra 3, khe 50**:

1. Bộ xử lý tìm khối T rỗi ở cả khe ghi 10 và khe đọc 50, ví dụ T4.
2. Khe 10: S vào nối đường 2 với T4, mẫu thoại **ghi tuần tự** vào ô 10 của T4.
3. Khe 50: C-MEM của T4 cho đọc ô 10, S ra nối T4 với đường 3.
4. Chiều ngược lại làm tương tự bằng một kết nối thứ hai, vì chuyển mạch số truyền từng chiều riêng.

## q-cn-exam-k53-tl06

*Phần chuyển mạch của đề cũ, bài giảng hiện tại không có. Lời giải dùng điều kiện Clos.*

### Chọn thông số

Mạng ba tầng: $N=128$ đầu vào chia nhóm $n$, có $k$ khối ở tầng giữa.

1. **Không phong tỏa** (điều kiện Clos): $k\ge2n-1$.
2. Số điểm nối: $C=2Nk+k\left(\dfrac Nn\right)^2$. Giá trị nhỏ nhất đạt gần $n\approx\sqrt{\dfrac N2}=\sqrt{64}=8$.
3. Chọn $n=8$, nên $k=2\cdot8-1=15$ và số nhóm $\dfrac{128}8=16$.

| Tầng | Số khối | Kích thước mỗi khối | Điểm nối |
|---|---|---|---|
| 1 | 16 | $8\times15$ | 1920 |
| 2 | 15 | $16\times16$ | 3840 |
| 3 | 16 | $15\times8$ | 1920 |
| **Tổng** | | | **7680** |

Một tầng duy nhất cần $128^2=16384$ điểm nối, vậy tiết kiệm khoảng 53%.

```mermaid
flowchart LR
    A1["Khối vào 1<br/>8 × 15"] --> B1["Giữa 1<br/>16 × 16"]
    A1 --> B2["Giữa 15<br/>16 × 16"]
    A2["Khối vào 16<br/>8 × 15"] --> B1
    A2 --> B2
    B1 --> C1["Khối ra 1<br/>15 × 8"]
    B1 --> C2["Khối ra 16<br/>15 × 8"]
    B2 --> C1
    B2 --> C2
```

**Vì sao 15 là đủ:** xấu nhất, 7 đầu vào khác cùng nhóm chiếm 7 khối giữa và 7 đầu ra khác cùng nhóm chiếm 7 khối giữa khác. Tổng 14 khối bận, khối thứ 15 chắc chắn rỗi.

### Hoạt động

Nối đầu vào $i$ với đầu ra $j$: tìm một khối giữa có **cả** đường tới từ khối vào của $i$ lẫn đường ra tới khối ra của $j$ đang rỗi, rồi đóng ba điểm nối.

### Thuật toán chọn đường

| Cách | Làm thế nào | Nhận xét |
|---|---|---|
| Tuần tự | Luôn dò từ khối giữa số 1 | Đơn giản, dồn tải vào các khối đầu |
| Ngẫu nhiên | Bắt đầu dò từ vị trí ngẫu nhiên | Tải đều hơn |
| Xoay vòng | Dò tiếp từ khối vừa dùng | Tải đều, không cần số ngẫu nhiên |

Vì mạng không phong tỏa, cách nào cũng luôn tìm được đường. Khác nhau ở thời gian dò và độ đều của tải.

## q-cn-bank-c-s07

| Phương pháp | Loại | Cách hoạt động |
|---|---|---|
| TDMA | **Chia kênh** | Mỗi nút một khe thời gian |
| FDMA | **Chia kênh** | Mỗi nút một dải tần |
| CSMA | **Truy nhập ngẫu nhiên** | Nghe, rỗi thì phát, có thể đụng độ |
| Token Ring | **Thẻ bài** | Lần lượt, ai giữ thẻ bài thì phát |

> **Mẹo nhớ:** đuôi **DMA** đi với chia kênh. CSMA cũng có đuôi MA nhưng bắt đầu bằng CS là "nghe sóng mang", thuộc loại ngẫu nhiên.

## q-cn-bank-c-s16

```mermaid
flowchart LR
    A["Máy A<br/>tầng mạng lần 1"] --> R1["Router 1<br/>lần 2"] --> R2["Router 2<br/>lần 3"] --> B["Máy B<br/>lần 4"]
```

Mọi thiết bị có tầng mạng đều xử lý gói một lần: hai máy đầu cuối và hai router, tổng **4 lần**.

**Tổng quát:** qua $n$ router thì là $n+2$ lần. Switch và hub không tính vì chỉ có tới tầng 2.

## q-cn-bank-c-s17

1. /28: 4 bit máy, mỗi khối $2^4=16$ địa chỉ.
2. Khối: .0 đến .15.
3. Địa chỉ cuối là quảng bá: **206.73.35.15**.

## q-cn-bank-c-s20

1. Nhận **3 ACK trùng**: tắc nghẽn nhẹ, $ssthresh=cwnd=\dfrac{11200}2=5600$.
2. Lượng gửi: $\min(5600,\ 65535)=$ **5600 byte**, bằng 4 MSS.

Không cần so $cwnd$ với $ssthresh$ cũ, vì 3 ACK trùng luôn giảm một nửa. Nếu là time-out thì đáp án là 1400.

## q-cn-bank-c-s26

1. 255.255.255.128 là /25, vì $128=1000\,0000$ có một bit 1.
2. Bit mượn: $25-16=9$.
3. Số mạng con: $2^9=$ **512**.

## q-cn-bank-c-s27

1. Dữ liệu tối đa mỗi mảnh: $1160-20=1140$, làm tròn xuống bội của 8 được $142\cdot8=1136$ byte.
2. Số mảnh đầy: $\lfloor4213/1136\rfloor=3$, chở $3408$ byte.
3. Mảnh cuối: $4213-3408=$ **805 byte**.

| Mảnh | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Dữ liệu | 1136 | 1136 | 1136 | 805 |
| Offset | 0 | 142 | 284 | 426 |
| MF | 1 | 1 | 1 | 0 |

Mảnh cuối không cần chia hết cho 8.

## q-cn-bank-c-s30

1. $1224-20=1204$, làm tròn xuống bội của 8: $150\cdot8=1200$ byte.
2. $\lfloor5354/1200\rfloor=4$ mảnh đầy, chở 4800 byte.
3. Mảnh cuối: $5354-4800=$ **554 byte**, offset $4\cdot150=600$.

## q-cn-bank-c-s32

1. /25: 7 bit máy, mỗi khối $2^7=128$ địa chỉ.
2. Khối đầu: .0 đến .127.
3. Quảng bá: **222.17.188.127**.

## q-cn-bank-c-s35

Mã **404 Not Found**. Chữ số 4 đứng đầu là lỗi phía máy khách, ở đây là yêu cầu một địa chỉ không tồn tại.

| Mã | Nghĩa |
|---|---|
| 200 | Thành công |
| 301 | Đã chuyển sang địa chỉ khác |
| 400 | Yêu cầu sai cú pháp |
| 403 | Không có quyền |
| **404** | Không tìm thấy |
| 500 | Máy chủ gặp lỗi |

## q-cn-bank-c-s44

Mã **404 Not Found**: máy chủ vẫn hoạt động và hiểu yêu cầu, nhưng không có tài nguyên đó. Nhóm 4xx là lỗi phía máy khách, nhóm 5xx là lỗi phía máy chủ.

## q-cn-bank-c-s46

/25 có 7 bit máy, khối 128 địa chỉ, từ .0 đến .127. Đặt mọi bit máy bằng 1 được địa chỉ quảng bá **199.31.101.127**.

## q-cn-bank-c-s51

1. 255.255.128.0: byte thứ ba $128=1000\,0000$, vậy là /17.
2. Bit mượn: $17-16=1$.
3. Số mạng con: $2^1=$ **2**, gồm 172.31.0.0 và 172.31.128.0.
