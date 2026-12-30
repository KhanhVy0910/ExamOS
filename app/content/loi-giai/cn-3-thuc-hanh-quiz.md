## q-cn-photo-r837-b1a

### Đếm số mạng con

Mỗi LAN là một mạng, mỗi đường nối giữa hai router là một mạng:

- 3 LAN: PC1 với R1, PC2 với R2, PC3 với R3.
- 3 đường nối: R1–R2, R1–R3, R2–R3.

Tổng cần **6 mạng con**.

### Tính mặt nạ

1. $2^2=4<6\le2^3=8$, mượn **3 bit**.
2. Tiền tố $24+3=27$, mặt nạ **255.255.255.224**.
3. Bước nhảy $2^{32-27}=32$. Mỗi mạng có $32-2=30$ địa chỉ dùng được.

### Bảng mạng con

| Mạng | Địa chỉ mạng | Dùng được | Quảng bá |
|---|---|---|---|
| 1 | 192.168.9.0 | .1 – .30 | .31 |
| 2 | 192.168.9.32 | .33 – .62 | .63 |
| 3 | 192.168.9.64 | .65 – .94 | .95 |
| 4 | 192.168.9.96 | .97 – .126 | .127 |
| 5 | 192.168.9.128 | .129 – .158 | .159 |
| 6 | 192.168.9.160 | .161 – .190 | .191 |
| dư | 192.168.9.192 | .193 – .222 | .223 |
| dư | 192.168.9.224 | .225 – .254 | .255 |

> **Mẹo viết bảng nhanh:** viết cột địa chỉ mạng trước, cộng 32 mỗi dòng. Quảng bá là địa chỉ mạng kế tiếp trừ 1, dải dùng được là phần ở giữa.

## q-cn-photo-r838-b1b

**Nguyên tắc gán**

1. Hai đầu một đường nối nằm **cùng** mạng con.
2. Các cổng khác nhau của một router nằm ở mạng con **khác nhau**.
3. Cổng router trong LAN thường lấy địa chỉ đầu tiên, PC lấy địa chỉ kế tiếp.
4. Default gateway của PC là địa chỉ cổng router **trong cùng LAN**.
5. Broadcast của mọi địa chỉ trong một mạng con là giống nhau.

| Mạng con | Nằm ở | Các giao diện |
|---|---|---|
| .0/27 | LAN của R1 | R1 Fa0/0 = .1, PC1 = .2 |
| .32/27 | R1 – R2 | R1 S0/0/0 = .33, R2 S0/0/0 = .34 |
| .64/27 | R1 – R3 | R1 S0/0/1 = .65, R3 S0/0/1 = .66 |
| .96/27 | LAN của R2 | R2 Fa0/0 = .97, PC2 = .98 |
| .128/27 | R2 – R3 | R2 Fa0/1 = .129, R3 Fa0/1 = .130 |
| .160/27 | LAN của R3 | R3 Fa0/0 = .161, PC3 = .162 |

Từ bảng này điền ngược vào bảng của đề. Ví dụ PC2: IP 192.168.9.98, broadcast 192.168.9.127, gateway 192.168.9.97.

Router không cần default gateway trong bài này nên để dấu gạch.

## q-cn-photo-r839-b2

### a) Số mảnh

1. Dữ liệu tối đa mỗi mảnh: $400-20=380$ byte.
2. Làm tròn xuống bội của 8: $47\cdot8=376$ byte.
3. $\left\lceil\dfrac{1200}{376}\right\rceil=$ **4 mảnh**.

### b) Tổng chiều dài

Dữ liệu các mảnh là 376, 376, 376 và $1200-3\cdot376=72$ byte. Mỗi mảnh thêm 20 byte tiêu đề:

$$3\cdot396+92=1200+4\cdot20=1280\text{ byte}$$

### c) Offset và cờ MF

| Mảnh | Dữ liệu | Offset | MF |
|---|---|---|---|
| 1 | 376 | 0 | 1 |
| 2 | 376 | $376/8=47$ | 1 |
| 3 | 376 | 94 | 1 |
| 4 | 72 | 141 | 0 |

### d) Có nên ghép ở router trung gian không?

**Không hiệu quả**, vì:

1. Các mảnh có thể đi **đường khác nhau**, một router chưa chắc thấy đủ.
2. Router phải giữ mảnh trong bộ nhớ và chờ, làm **chậm** các gói khác.
3. Chặng sau có thể lại có MTU nhỏ, ghép xong lại phải **cắt lần nữa**.

Vì vậy IP chỉ ghép ở máy đích.

## q-cn-photo-s01-sw

Switch học địa chỉ **nguồn** của mỗi khung, không học địa chỉ đích.

| Sự kiện | Học được | Bảng sau đó | Switch gửi khung ra |
|---|---|---|---|
| 1. D gửi C | D ở cổng 3 | D→3 | Chưa biết C, gửi ra **cổng 1 và 2** |
| 2. C gửi D | C ở cổng 2 | C→2, D→3 | Đã biết D, chỉ **cổng 3** |
| 3. A gửi C | A ở cổng 1 | A→1, C→2, D→3 | Đã biết C, chỉ **cổng 2** |

## q-cn-photo-s02-b1c1

| Thông số | Kết quả | Cách tìm |
|---|---|---|
| Lớp địa chỉ | **B** | 167 thuộc 128–191 |
| Mặt nạ mặc định | **255.255.0.0** | Lớp B là /16 |
| Số mạng con cần | **6** | 3 LAN Ethernet, 1 vòng FDDI, 2 đường nối tiếp giữa router |
| Số bit mượn | **3** | $2^2<6\le2^3$ |
| Mặt nạ mạng con | **255.255.224.0** | $16+3=19$, ba bit 1 đầu của byte là 224 |
| Số mạng con tạo ra | **8** | $2^3$ |
| Địa chỉ dùng được | **8190** | $2^{32-19}-2=2^{13}-2$ |

**Cách đếm mạng con trong hình:** đi theo từng cổng router, mỗi cổng mở ra một mạng. Switch, hub, bridge **không** chia mạng con nên mọi thứ nối qua chúng vẫn chung một mạng.

1. LAN của Switch 1 và Hub, nối Router 1, 2, 3.
2. Đường nối Router 2 – Router 4.
3. LAN của Switch 2, nối Router 4.
4. Vòng FDDI, nối Router 4.
5. Đường nối Router 3 – Router 5.
6. LAN có Bridge, nối Router 5.

## q-cn-photo-s03-b1

Cách làm giống biến thể 167.203.0.0:

1. 170 thuộc 128–191 nên là lớp B, mặt nạ mặc định /16.
2. Cần 6 mạng con nên mượn 3 bit, mặt nạ /19 là 255.255.224.0.
3. Bước nhảy ở byte thứ ba: $2^{24-19}=32$.

| Thứ tự | Địa chỉ mạng | Dải dùng được | Quảng bá |
|---|---|---|---|
| 0 | 170.5.0.0 | 170.5.0.1 – 170.5.31.254 | 170.5.31.255 |
| 1 | 170.5.32.0 | 170.5.32.1 – 170.5.63.254 | 170.5.63.255 |
| 2 | 170.5.64.0 | 170.5.64.1 – 170.5.95.254 | 170.5.95.255 |
| 3 | 170.5.96.0 | 170.5.96.1 – 170.5.127.254 | 170.5.127.255 |
| 4 | 170.5.128.0 | 170.5.128.1 – 170.5.159.254 | 170.5.159.255 |
| 5 | 170.5.160.0 | 170.5.160.1 – 170.5.191.254 | 170.5.191.255 |
| 6 | 170.5.192.0 | 170.5.192.1 – 170.5.223.254 | 170.5.223.255 |
| 7 | 170.5.224.0 | 170.5.224.1 – 170.5.255.254 | 170.5.255.255 |

Mỗi mạng có $2^{13}-2=8190$ địa chỉ dùng được.

## q-cn-photo-s04-5.1

```svg
<svg viewBox="0 0 700 90" width="700" height="90"><rect class="dim" x="0" y="20" width="100" height="40"/><rect class="on" x="100" y="20" width="110" height="40"/><rect class="on" x="210" y="20" width="110" height="40"/><rect class="on" x="320" y="20" width="70" height="40"/><rect class="ok" x="390" y="20" width="210" height="40"/><rect class="on" x="600" y="20" width="98" height="40"/><text x="50" y="45" text-anchor="middle">Preamble</text><text x="155" y="45" text-anchor="middle">MAC đích</text><text x="265" y="45" text-anchor="middle">MAC nguồn</text><text x="355" y="45" text-anchor="middle">Type</text><text x="495" y="45" text-anchor="middle">Data</text><text x="649" y="45" text-anchor="middle">FCS</text><text class="i" x="50" y="80" text-anchor="middle">8 byte</text><text class="i" x="155" y="80" text-anchor="middle">6</text><text class="i" x="265" y="80" text-anchor="middle">6</text><text class="i" x="355" y="80" text-anchor="middle">2</text><text class="i" x="495" y="80" text-anchor="middle">46 – 1500</text><text class="i" x="649" y="80" text-anchor="middle">4</text></svg>
```

| Trường | Kích thước | Ý nghĩa |
|---|---|---|
| Preamble | 8 byte | Giúp bên nhận đồng bộ và biết khung bắt đầu |
| Destination | 6 byte | MAC đích. Toàn F là quảng bá |
| Source | 6 byte | MAC nguồn, switch dùng để học |
| Type | 2 byte | Dữ liệu bên trong là gì: 0x0800 là IPv4, 0x0806 là ARP |
| Data | 46–1500 byte | Gói của tầng trên. Ngắn hơn 46 thì thêm byte đệm |
| FCS | 4 byte | Mã CRC để phát hiện lỗi |

Không kể preamble, khung dài từ $6+6+2+46+4=64$ đến $6+6+2+1500+4=1518$ byte.

## q-cn-photo-s05-5.3

| Trường | Kích thước | Ý nghĩa |
|---|---|---|
| Source port | 16 bit | Cổng tiến trình gửi |
| Destination port | 16 bit | Cổng tiến trình nhận |
| Sequence Number | 32 bit | Số thứ tự byte đầu tiên trong gói |
| Acknowledgement Number | 32 bit | Byte tiếp theo đang chờ, có nghĩa khi cờ ACK bật |
| Data offset | 4 bit | Độ dài tiêu đề, đơn vị 4 byte, từ 5 đến 15 |
| Reserved | bit dự trữ | Bằng 0 |
| Flags | URG, ACK, PSH, RST, SYN, FIN | Loại gói |
| Window | 16 bit | Số byte bên nhận còn chứa được |
| Checksum | 16 bit | Kiểm tra lỗi cả tiêu đề và dữ liệu |
| Urgent pointer | 16 bit | Vị trí dữ liệu khẩn, dùng khi URG bật |
| Options | thay đổi | Tùy chọn, ví dụ thông báo MSS |

**Tính độ dài tiêu đề:** data offset 5 là $5\cdot4=20$ byte, 15 là 60 byte. Vậy tiêu đề TCP dài từ 20 đến 60 byte.

**Nhóm theo chức năng cho dễ nhớ**

- Tìm đúng tiến trình: hai trường port.
- Truyền tin cậy: Sequence, ACK, Checksum.
- Điều khiển luồng: Window.
- Quản lý kết nối: Flags.

## q-cn-photo-s06-b4c1

1. **Lớp địa chỉ:** byte đầu 172 thuộc 128–191, là **lớp B**, mặt nạ mặc định 255.255.0.0.
2. **Mặt nạ cho 32 mạng con:** $32=2^5$, mượn 5 bit. Tiền tố $16+5=21$. Byte thứ ba là $1111\,1000=248$, mặt nạ **255.255.248.0**.
3. **Kiểm tra số máy:** còn $32-21=11$ bit, mỗi mạng $2^{11}-2=2046$ máy, thừa sức chứa 200 máy.
4. **Số mạng con tối đa:** 200 máy cần $2^8-2=254\ge200$, tức 8 bit máy. Bit còn lại cho mạng con: $16-8=8$. Tối đa $2^8=$ **256 mạng con**, với mặt nạ 255.255.255.0.

> **Ý chính:** tổng bit mạng con cộng bit máy luôn là 16. Muốn nhiều mạng thì mỗi mạng ít máy, và ngược lại.

## q-cn-photo-s06-b4c2

1. **Mặt nạ:** subnet ID là 0110, dài 4 bit. Lớp C là /24 nên thành /28, mặt nạ **255.255.255.240**.
2. **Địa chỉ 213.34.23.129 có thuộc subnet này không?** Đổi byte cuối: $129=1000|0001$. Bốn bit đầu là 1000, khác 0110. **Không thuộc.**
   Subnet 0110 có byte cuối từ $0110|0000=96$ đến $0110|1111=111$.
3. **Số subnet:** $2^4=$ **16**.
4. **Số máy mỗi subnet:** $2^4-2=$ **14**.

## q-cn-photo-s07-b2

*Đây là bài thực hành, kết quả ping phải lấy từ máy của bạn. Dưới đây là một thiết kế mẫu và các bước làm. Số lượng mạng con tùy sơ đồ bạn chọn.*

### 1. Sơ đồ ba lớp

```mermaid
flowchart TB
    I(("Internet")) --- R["Router biên"]
    R --- C["Switch lõi tầng 3"]
    C --- A["Switch tòa nhà A"]
    C --- B["Switch tòa nhà B"]
    C --- S["Switch máy chủ"]
    A --- PA["PC phòng học"]
    B --- PB["PC văn phòng"]
    S --- SV["Web, Mail, DNS"]
```

### 2. Chia địa chỉ 192.168.1.0/24

Cần 4 mạng: tòa A, tòa B, máy chủ, đường nối router với switch lõi. Mượn 2 bit, mặt nạ /26 là 255.255.255.192.

| Mạng | Địa chỉ mạng | Gateway | Dải cho máy |
|---|---|---|---|
| Tòa A | 192.168.1.0 | .1 | .2 – .62 |
| Tòa B | 192.168.1.64 | .65 | .66 – .126 |
| Máy chủ | 192.168.1.128 | .129 | .130 – .190 |
| Router – lõi | 192.168.1.192 | | .193, .194 |

### 3. Các bước trong Packet Tracer

1. Kéo thiết bị, nối dây theo sơ đồ.
2. Gán IP cho từng cổng của switch lõi và router, bật cổng bằng `no shutdown`.
3. Bật `ip routing` trên switch lõi, đặt tuyến mặc định về 192.168.1.193.
4. Trên router biên thêm tuyến về ba mạng trong, cấu hình NAT để ra Internet.
5. Gán IP, mặt nạ, gateway cho PC.

### 4. Kiểm tra

| Lệnh | Kiểm tra điều gì |
|---|---|
| `ipconfig /all` | PC đã nhận đúng IP, mặt nạ, gateway |
| `ping 192.168.1.1` | Thông tới gateway |
| `ping` máy tòa khác | Định tuyến giữa các mạng con |
| `ping` địa chỉ ngoài | NAT và tuyến mặc định |
| `tracert` | Gói đi qua những chặng nào |

Kiểm tra từ gần tới xa. Hỏng ở bước nào thì lỗi nằm ở đoạn đó.

## q-cn-photo-s09-b1c2

Mặt nạ 255.255.224.0 là /19. Byte thứ ba tăng mỗi lần $256-224=32$.

| Thứ tự | Địa chỉ mạng | Dải dùng được | Quảng bá |
|---|---|---|---|
| 0 | 167.203.0.0 | 167.203.0.1 – 167.203.31.254 | 167.203.31.255 |
| 1 | 167.203.32.0 | 167.203.32.1 – 167.203.63.254 | 167.203.63.255 |
| 2 | 167.203.64.0 | 167.203.64.1 – 167.203.95.254 | 167.203.95.255 |
| 3 | 167.203.96.0 | 167.203.96.1 – 167.203.127.254 | 167.203.127.255 |
| 4 | 167.203.128.0 | 167.203.128.1 – 167.203.159.254 | 167.203.159.255 |
| 5 | 167.203.160.0 | 167.203.160.1 – 167.203.191.254 | 167.203.191.255 |
| 6 | 167.203.192.0 | 167.203.192.1 – 167.203.223.254 | 167.203.223.255 |
| 7 | 167.203.224.0 | 167.203.224.1 – 167.203.255.254 | 167.203.255.255 |

> **Mẹo:** bước nhảy luôn bằng 256 trừ byte "lẻ" của mặt nạ.

## q-cn-photo-s09-b1c3

**Hướng làm:** xác định thiết bị nằm trong LAN nào, rồi lấy một địa chỉ bất kỳ trong dải của LAN đó. Gateway là địa chỉ cổng router trong cùng LAN.

| Thiết bị | Nằm ở | IP | Gateway | Mạng con |
|---|---|---|---|---|
| PC1 | LAN của Router 5 | 167.203.160.8 | 167.203.160.1 | 167.203.160.0 |
| PC3 | LAN của Switch 1 | 167.203.0.7 | 167.203.0.1 | 167.203.0.0 |
| Printer server 2 | LAN của Switch 2 | 167.203.32.128 | 167.203.32.1 | 167.203.32.0 |
| Mail server | LAN của Switch 1 | 167.203.0.10 | 167.203.0.1 | 167.203.0.0 |
| Web server | Vòng FDDI | 167.203.64.2 | 167.203.64.1 | 167.203.64.0 |

PC3 và Mail server cùng nối Switch 1 nên phải **cùng mạng con**, cùng gateway. Đây là một cách gán theo bài làm mẫu, gán khác vẫn đúng nếu theo đúng nguyên tắc.

## q-cn-photo-s09-b1c4

**Cách đọc:** Router 2 nối trực tiếp hai mạng nên metric 0. RIP đếm số chặng, mỗi router phải đi qua cộng 1.

| Mạng đích | Metric | Đi qua | Vì sao |
|---|---|---|---|
| 167.203.0.0/19 | 0 | E0, nối trực tiếp | LAN của Switch 1 |
| 167.203.32.0/19 | 0 | S1, nối trực tiếp | đường sang Router 4 |
| 167.203.64.0/19 | 1 | S1, Router 4 | mạng của Router 4 |
| 167.203.96.0/19 | 1 | S1, Router 4 | mạng của Router 4 |
| 167.203.128.0/19 | 1 | E0, Router 3 | đường Router 3 – Router 5 |
| 167.203.160.0/19 | 2 | E0, Router 3 | qua Router 3 rồi Router 5 |
| 0.0.0.0/0 | 1 | E0, Router 1 | tuyến ra Internet |

**Lưu ý:** bài làm ở câu này đánh số mạng khác với câu gán địa chỉ (ở đó 167.203.32.0 là LAN của Switch 2). Khi viết báo cáo hãy dùng một cách đánh số thống nhất.

## q-cn-photo-t01-b1a

**Phân lớp** là nhóm các chức năng của mạng thành nhiều tầng xếp chồng. Mỗi tầng làm một nhóm việc, dùng dịch vụ của tầng ngay dưới và phục vụ tầng ngay trên.

**Vì sao là ý tưởng tốt**

1. **Chia nhỏ bài toán:** một hệ thống phức tạp thành nhiều phần dễ hiểu.
2. **Trách nhiệm rõ ràng:** biết tầng nào làm gì và giao tiếp ra sao.
3. **Dễ bảo trì, nâng cấp:** đổi bên trong một tầng không ảnh hưởng tầng khác nếu giao diện giữ nguyên. Ví dụ đổi cáp sang Wi-Fi mà trình duyệt không cần sửa.
4. **Dễ chuẩn hóa:** nhiều hãng cùng làm vẫn ghép được với nhau.

**Ví dụ minh họa:** gửi thư qua bưu điện. Người viết chỉ lo nội dung, bưu cục lo phân loại, xe tải lo vận chuyển. Đổi xe tải thành máy bay thì người viết thư không cần biết.

## q-cn-photo-t01-b1b

**Ý tưởng:** muốn dùng hết băng thông thì trong lúc chờ ACK, bên gửi phải luôn có dữ liệu để phát. Lượng dữ liệu của cả cửa sổ phải lấp đầy một RTT.

1. $RTT=2\cdot10=20$ ms.
2. Lượng bit chứa vừa trong một RTT: $155\cdot10^6\cdot0{,}02=3{,}1\cdot10^6$ bit.
3. Chia đều cho 10 khung: $L=\dfrac{3{,}1\cdot10^6}{10}=310000$ bit.
4. Đổi ra byte: $\dfrac{310000}8=$ **38750 byte**.

**Tính chặt hơn:** ACK của khung đầu về sau $\dfrac LR+RTT$ chứ không phải đúng RTT, nên cần $10\dfrac LR\ge\dfrac LR+RTT$, suy ra $L\ge\dfrac{R\cdot RTT}9\approx43056$ byte. Đáp án của đề dùng cách gần đúng 38750 byte. Khi làm bài nên nêu rõ mình bỏ qua thời gian phát một khung.

## q-cn-photo-t01-b2a

| Trường | Bản tin 1 | Bản tin 2 | Bản tin 3 |
|---|---|---|---|
| Chiều | trạm → chủ | chủ → trạm | trạm → chủ |
| SYN | 1 | **1** | **0** |
| ACK | 0 | **1** | **1** |
| FIN | 0 | **0** | **0** |
| Payload | 0 | **0** | **0** |
| Seq | 500 | 1000 | **501** |
| Ack | | **501** | **1001** |

**Giải thích**

- Bản tin 2 báo nhận SYN có Seq 500. SYN chiếm một số thứ tự nên $Ack=500+1=501$.
- Bản tin 3 gửi byte số 501, đúng số máy chủ đang chờ. Nó báo nhận SYN của máy chủ: $Ack=1000+1=1001$.

## q-cn-photo-t02-b2b

**Quy tắc:** $Ack=Seq+\text{payload}$ của gói vừa nhận. Seq của gói mình gửi bằng Ack mà bên kia vừa gửi tới.

| Bản tin | Chiều | ACK | Payload | Seq | Ack |
|---|---|---|---|---|---|
| 4 | trạm → chủ | 1 | 50 | 501 | 1001 |
| 5 | chủ → trạm | **1** | **0** | **1001** | **551** |
| 6 | trạm → chủ | **1** | 100 | **551** | **1001** |
| 7 | chủ → trạm | **1** | **0** | **1001** | **651** |

- Bản tin 5: đã nhận 50 byte từ 501, chờ byte $501+50=551$.
- Bản tin 7: $551+100=651$.
- Seq của máy chủ giữ nguyên 1001 vì nó không gửi dữ liệu nào. Gói chỉ có ACK không tiêu tốn số thứ tự.
- SYN và FIN đều bằng 0.

## q-cn-photo-t02-b2c

FIN giống SYN ở chỗ **chiếm một số thứ tự**, nên bên nhận trả $Ack=Seq+1$.

| Bản tin | Chiều | ACK | FIN | Seq | Ack | Ý nghĩa |
|---|---|---|---|---|---|---|
| 8 | trạm → chủ | 0 | 1 | 2000 | 3000 | Trạm muốn đóng |
| 9 | chủ → trạm | **1** | **0** | **3000** | **2001** | Đã nhận FIN của trạm |
| 10 | chủ → trạm | **1** | **1** | **3000** | **2001** | Máy chủ cũng đóng |
| 11 | trạm → chủ | **1** | **0** | **2001** | **3001** | Đã nhận FIN của máy chủ |

Payload đều bằng 0. Bản tin 9 không có dữ liệu và không có FIN nên bản tin 10 vẫn dùng Seq 3000.

**Vì sao cần 4 bản tin:** mỗi chiều đóng riêng, mỗi chiều cần một FIN và một ACK.

## q-cn-photo-t04-b1a

**Ý tưởng:** mỗi khung phải chở thêm phần không phải dữ liệu. Muốn khả thông lớn nhất thì dùng khung **dài nhất**, để phần phụ chiếm tỉ lệ nhỏ nhất.

| Thành phần | Byte |
|---|---|
| Preamble và dấu bắt đầu khung | 8 |
| Tiêu đề MAC | 14 |
| Dữ liệu | **1500** |
| FCS | 4 |
| Khoảng nghỉ giữa hai khung | 12 |
| **Tổng** | **1538** |

$$\text{Khả thông}=10\cdot\frac{1500}{1538}\approx9{,}75\text{ Mbps}$$

**So sánh:** với khung nhỏ nhất chở 46 byte, tổng là 84 byte, khả thông chỉ còn $10\cdot\dfrac{46}{84}\approx5{,}48$ Mbps.

## q-cn-photo-t04-b1b

Trong một khe có ba khả năng, tổng xác suất bằng 1:

| Khả năng | Xác suất | Kết quả |
|---|---|---|
| Không máy nào phát | $(1-P)^{10}$ | Khe trống |
| Đúng 1 máy phát | $10P(1-P)^9$ | Thành công |
| Từ 2 máy trở lên | phần còn lại | **Va chạm, lãng phí** |

Công thức hàng thứ hai: chọn 1 trong 10 máy, máy đó phát với xác suất $P$, 9 máy kia im lặng.

$$\text{Lãng phí}=1-(1-P)^{10}-10P(1-P)^9$$

**Thử số** $P=0{,}1$: $1-0{,}3487-0{,}3874=0{,}2639$, tức khoảng 26,4% băng thông mất vì va chạm.

> **Mẹo:** "ít nhất hai" luôn tính nhanh hơn bằng phần bù: 1 trừ "không ai" trừ "đúng một".

## q-cn-photo-t05-b2

**Cách đọc:** đường **cong vọt lên** là Slow Start, đường **thẳng thoải** là tránh tắc nghẽn.

| Câu | Trả lời | Dấu hiệu trên đồ thị |
|---|---|---|
| **a)** SS của TCP 1 | khoảng **0 – 250 ms** | tăng vọt từ 1 lên 32 |
| **b)** SS của TCP 2 | khoảng **0 – 500 ms**, và **từ 1000 ms** | tăng vọt lên 32, rồi rơi về 1 và tăng lại |
| **c)** CA của TCP 1 | khoảng **250 – 650 ms** và **từ 700 ms** | hai đoạn thẳng thoải |
| **d)** Mất gói ở TCP 2 | **Time-out** | cwnd rơi về **1** |
| **e)** ssthresh ban đầu | **32 segment** | cả hai đường đều gãy từ cong sang thẳng tại 32 |
| **f)** TCP 1 là bản nào | **Reno** | 40 giảm còn 20, không về 1 |

**Phân biệt Tahoe và Reno**

| | Time-out | 3 ACK trùng |
|---|---|---|
| Tahoe | về 1 | về 1 |
| Reno | về 1 | **giảm một nửa** |

TCP 1 chỉ giảm một nửa nên chắc chắn không phải Tahoe. TCP 2 về 1 nên không đủ để kết luận nó là bản nào.

## q-cn-photo-t10-ping

**Quy tắc vàng**

- Địa chỉ **IP** là hai đầu cuối, giữ nguyên suốt đường đi.
- Địa chỉ **MAC** chỉ dùng trong một chặng, thay ở mỗi router.

| Ô | Giá trị | Lý do |
|---|---|---|
| MAC đích | **0A:11:17:B2:5E:77** | Cổng E0 của Router 3, chặng kế tiếp để tới PC1 |
| MAC nguồn | **00:A5:17:EC:18:44** | PC3 |
| IP nguồn | **167.203.0.7** | PC3 |
| IP đích | **167.203.160.8** | PC1 |
| Kiểu ICMP | **Echo Request**, type 8 | PC3 là bên hỏi |

PC1 ở mạng 167.203.160.0, khác mạng của PC3, nên khung không thể gửi thẳng tới MAC của PC1.

**Bài viết tay trong ảnh có hai chỗ sai:** ghi MAC đích là của Router 5, thiết bị không cùng LAN với PC3; và ghi "Reply", trong khi gói PC3 gửi đi phải là Request.

## q-cn-photo-t13-5.4

**HTTP** là giao thức tầng ứng dụng để trình duyệt xin tài nguyên từ máy chủ Web. Chạy trên TCP, cổng 80. Hoạt động theo kiểu **hỏi – đáp** và **không lưu trạng thái**: mỗi yêu cầu độc lập với các yêu cầu trước.

```mermaid
sequenceDiagram
    participant T as Trình duyệt
    participant D as DNS
    participant W as Máy chủ Web
    T->>D: địa chỉ IP của tên miền?
    D->>T: trả về IP
    T->>W: mở kết nối TCP cổng 80
    T->>W: GET /index.html
    W->>T: 200 OK, kèm tệp HTML
    Note over T: đọc HTML, tải thêm ảnh, hiển thị trang
```

| Phiên bản | Đặc điểm |
|---|---|
| HTTP/1.0 | Mỗi đối tượng một kết nối TCP |
| HTTP/1.1 | Giữ kết nối, dùng lại cho nhiều đối tượng |
| HTTPS | HTTP chạy trên TLS, cổng 443, có mã hóa |

**Phương thức hay gặp:** GET lấy tài nguyên, POST gửi dữ liệu, HEAD chỉ lấy tiêu đề.

## q-cn-photo-t14-5.2

| Trường | Kích thước | Ý nghĩa |
|---|---|---|
| Version | 4 bit | Phiên bản, IPv4 là 4 |
| Header length | 4 bit | Độ dài tiêu đề, đơn vị 4 byte |
| Type of service | 8 bit | Mức ưu tiên |
| Total length | 16 bit | Độ dài cả gói, tối đa 65535 byte |
| Identification | 16 bit | Các mảnh cùng gói có chung số này |
| Flags | 3 bit | DF cấm phân mảnh, MF còn mảnh sau |
| Fragment offset | 13 bit | Vị trí mảnh, đơn vị 8 byte |
| Time to live | 8 bit | Mỗi router trừ 1, về 0 thì hủy |
| Protocol | 8 bit | Tầng trên: 1 là ICMP, 6 là TCP, 17 là UDP |
| Header checksum | 16 bit | Chỉ kiểm tra tiêu đề |
| Source, Destination | 32 bit mỗi trường | Địa chỉ nguồn và đích |
| Options, Padding | thay đổi | Tùy chọn, đệm cho đủ bội 32 bit |

Tiêu đề dài 20 byte khi không có Options, tối đa $15\cdot4=60$ byte.

> **Mẹo nhớ:** ba trường Identification, Flags, Fragment offset đi liền nhau và cùng phục vụ **phân mảnh**.

## q-cn-quiz-02-04

1. Thông lượng cả đường bằng liên kết **chậm nhất**: $\min(4,\ 1,\ 2)=1$ Mbps.
2. Đổi đơn vị: 10 MB $=10\cdot8=80$ Mb.
3. Thời gian: $\dfrac{80}1=$ **80 giây**.

Giống đường ống nước: nước chảy ra nhanh hay chậm do đoạn hẹp nhất quyết định.

> **Dễ nhầm:** quên đổi **B**yte sang **b**it, ra 10 giây.

## q-cn-quiz-03-05

Hình có ba mức: 0, trên và dưới. Các xung khác 0 luân phiên trên, dưới.

| Khoảng | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Mức | 0 | 0 | + | − | 0 | + | − | 0 |
| Bit | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 0 |

Đáp án: **00110110**. Quy tắc: mức 0 là bit 0, có xung bất kể dấu là bit 1.

## q-cn-quiz-03-06

Chỉ nhìn **đầu mỗi bit**: có đổi mức là 0, không đổi là 1. Bỏ qua lần đổi ở giữa bit vì bit nào cũng có.

```song
bit | 1 0 0 0 1 1 0 1
Manchester vi sai (trước cao)
```

| Bit | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Đổi mức ở đầu bit? | không | có | có | có | không | không | có | không |
| Giá trị | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 1 |

Đáp án: **10001101**. Bit đầu tiên cần biết mức trước đó, ở đây đáp án ứng với mức trước là cao.

## q-cn-quiz-03-07

Nhìn **giữa mỗi bit**: đi xuống là 0, đi lên là 1.

```song
bit | 0 1 1 1 0 0 1 0
Manchester
```

| Bit | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Giữa bit | ↓ | ↑ | ↑ | ↑ | ↓ | ↓ | ↑ | ↓ |
| Giá trị | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 0 |

Đáp án: **01110010**.

## q-cn-quiz-04-03

1. Cộng bốn khối: $1011+0101+1000+0000$. Đổi sang thập phân cho nhanh: $11+5+8+0=24=1\,1000_2$.
2. Cộng quay vòng bit nhớ: $1000+1=1001$.
3. Đảo bit: $1001\to$ **0110**.

**Kiểm tra:** $1001+0110=1111$, đúng.

## q-cn-quiz-04-05

1. Đa thức sinh $x^4+x+1$ viết thành bit: **10011**. Bậc 4 nên mã CRC dài 4 bit.
2. Thêm 4 bit 0 vào cuối dữ liệu: 1010010001**0000**.
3. Chia bằng phép XOR. Mỗi bước lấy 5 bit bắt đầu từ bit 1 đầu tiên còn lại:

| Bước | 5 bit đang xét | XOR 10011 |
|---|---|---|
| 1 | 10100 | 00111 |
| 2 | 11110 | 01101 |
| 3 | 11010 | 01001 |
| 4 | 10010 | 00001 |
| 5 | 11000 | 01011 |
| 6 | 10110 | 00101 |

4. Số dư 4 bit là **0101**.

Hệ thống quiz ghi đáp án **101**, là số dư đã bỏ số 0 ở đầu. Khi làm tự luận nên viết đủ 4 bit **0101**, vì mã CRC gắn vào khung phải đủ 4 bit: 1010010001**0101**.

## q-cn-quiz-06-04

IPv4 dài **32 bit**, chia thành 4 byte, mỗi byte viết dạng thập phân từ 0 đến 255. Tổng số địa chỉ là $2^{32}\approx4{,}3$ tỉ.

## q-cn-quiz-06-06

Mỗi 8 bit đổi thành một số:

| Byte | Tách | Giá trị |
|---|---|---|
| 1100 0000 | 128 + 64 | **192** |
| 1010 1000 | 128 + 32 + 8 | **168** |
| 1011 0011 | 128 + 32 + 16 + 2 + 1 | **179** |
| 1111 1111 | tất cả | **255** |

Kết quả: **192.168.179.255**.

> **Trọng số cần thuộc:** 128, 64, 32, 16, 8, 4, 2, 1.

## q-cn-quiz-10-03

Máy trạm xin gia hạn khi đã dùng được **một nửa** thời hạn: $\dfrac{12}2=$ **6 tiếng**.

**Vì sao không đợi hết hạn:** để còn thời gian thử lại nếu máy chủ DHCP đang bận. Nếu không ai trả lời, tới khoảng 87,5% thời hạn máy trạm sẽ hỏi quảng bá mọi máy chủ DHCP. Hết hạn mà vẫn không được thì phải bỏ địa chỉ.

## q-cn-quiz-10-07

**Echo Reply có Type = 0.** Echo Request có Type = 8.

| Type | Thông điệp |
|---|---|
| 0 | Echo Reply |
| 3 | Destination Unreachable |
| 8 | Echo Request |
| 11 | Time Exceeded, traceroute dùng loại này |

## q-cn-quiz-11-11

Cửa sổ 3 nên bên gửi có tối đa 3 gói chưa được báo nhận.

```mang
Phát 0, 1, 2. ACK của 0 và 1 về nên phát thêm 3, 4
gói | !0 !1 *2 ~3 ~4
Gói 2 mất nên bên nhận bỏ cả 3 và 4. Time-out, phát lại từ gói 2
gói | !2 !3 !4
```

Tổng: $5+3=$ **8 gói**.

> **Dễ nhầm:** chỉ cộng một lần phát lại gói 2, ra 6. Đó là kết quả của Selective Repeat.

## q-cn-quiz-11-13

$$ACK=SEQ+\text{số byte dữ liệu}=8536+1420=9956$$

Gói chứa các byte từ 8536 đến 9955, nên byte tiếp theo đang chờ là **9956**.

## q-cn-quiz-12-04

1. $cwnd=5600<ssthresh=28000$: đang **Slow Start**.
2. Cả lượt được báo nhận nên $cwnd$ gấp đôi: $2\cdot5600=11200$. Chưa vượt ngưỡng 28000.
3. $\min(11200,\ 65000)=$ **11200 byte**.

## q-cn-quiz-12-05

1. $cwnd=19600\ge ssthresh=14000$: **tránh tắc nghẽn**.
2. Cộng 1 MSS: $19600+1400=21000$.
3. $\min(21000,\ 11200)=$ **11200 byte**.

Lần này bên nhận là phía giới hạn. Quên so với Receive Window sẽ ra 21000, sai.

## q-cn-quiz-12-06

1. 3 ACK trùng: $cwnd$ còn một nửa, $\dfrac{8400}2=4200$.
2. $\min(4200,\ 65000)=$ **4200 byte**, bằng 3 MSS.

## q-cn-quiz-12-08

| Sau lượt | cwnd thay đổi | Kết luận |
|---|---|---|
| 9 | 34 → 1 | Time-out |
| **18** | 20 → 10 | **3 ACK trùng** |
| 22 | 13 → 1 | Time-out |

Dấu hiệu của 3 ACK trùng là cwnd giảm còn **một nửa**, nên đáp án là lượt **18**.

## q-cn-quiz-12-15

1. Phát 0, 1, 2. Gói 0 và 1 được báo nhận nên cửa sổ trượt, phát thêm 3 và 4. Đã phát **5** gói.
2. Gói 2 mất. Bên nhận Go-back-N bỏ 3 và 4 vì đến không đúng thứ tự.
3. Time-out gói 2, phát lại 2, 3, 4: thêm **3** gói.
4. Tổng: $5+3=$ **8**.

## q-cn-lab-L1.1

*Câu hỏi cảm nhận cá nhân, hãy viết theo trải nghiệm của bạn. Những khó khăn hay gặp để tham khảo:*

1. **Xếp đúng thứ tự 8 sợi dây** theo chuẩn, vì các dây nhỏ và hay bật ra khi cắt.
2. **Cắt bằng đầu và đẩy hết cỡ** để mọi sợi chạm đáy đầu RJ-45.
3. **Bấm đủ lực** để chân đồng cắm qua vỏ dây.
4. **Chừa vỏ ngoài** nằm trong đầu bấm, nếu không dây dễ tuột.

Thứ tự màu chuẩn T568B: trắng cam, cam, trắng lục, lam, trắng lam, lục, trắng nâu, nâu.

## q-cn-lab-L1.2

1. **Đúng độ dài:** đi dây trong tường hay tủ mạng cần độ dài không có sẵn ngoài cửa hàng.
2. **Sửa tại chỗ:** hỏng đầu bấm chỉ cần bấm lại, không phải kéo dây mới.
3. **Rẻ hơn** khi cần số lượng lớn.
4. **Luồn dây dễ:** dây chưa có đầu bấm chui qua ống nhỏ được.
5. **Hiểu bản chất:** phân biệt cáp thẳng với cáp chéo, biết cách tìm lỗi khi mạng không thông.

| Loại cáp | Hai đầu | Dùng để nối |
|---|---|---|
| Thẳng | cùng chuẩn | PC – switch, router – switch |
| Chéo | T568A và T568B | PC – PC, switch – switch |

Thiết bị mới thường tự nhận loại cáp nên cáp thẳng dùng được cho mọi trường hợp.

## q-cn-lab-L2

*Số cổng và địa chỉ MAC thật phải lấy từ buổi thực hành. Dưới đây là điều sẽ xảy ra về nguyên lý, giả sử bảng MAC ban đầu trống.*

**Trước hết xem ai cùng mạng với ai**

| Máy | Địa chỉ | Mạng |
|---|---|---|
| PC1 | 192.168.1.2/24 | 192.168.1.0 |
| PC2 | 192.168.1.3/24 | 192.168.1.0 |
| PC3 | 192.168.254.2/24 | 192.168.254.0 |
| PC4 | 172.168.1.5/16 | 172.168.0.0 |

### 1. PC1 ping PC2: thành công

1. PC1 gửi ARP quảng bá hỏi MAC của PC2. Switch **học MAC của PC1**, gửi ra mọi cổng.
2. PC2 trả lời. Switch **học MAC của PC2**.
3. ICMP đi lại giữa hai cổng này.

### 2. PC2 ping PC3: thất bại

Khác mạng, và không có router. PC2 không có gateway nên báo không tới được. PC3 không gửi khung nào nên bảng MAC không có thêm PC3 từ lệnh này.

### 3. PC3 ping PC4: thất bại

Cũng khác mạng. Nếu PC3 có đặt gateway, nó sẽ gửi ARP hỏi gateway và switch **học MAC của PC3**, dù ping vẫn hỏng.

> **Kết luận:** switch học từ mọi khung nó **nhận**, không quan tâm ping thành công hay không. Cắm chung một switch chưa đủ để liên lạc, còn phải cùng mạng IP hoặc có router.

Trên thực tế máy tính thường tự phát các khung nền nên bảng MAC có thể đã có sẵn cả bốn máy.

## q-cn-lab-L3.1

| Thiết bị | Địa chỉ | Mặt nạ |
|---|---|---|
| hn-workstation | 10.2.0.10 | 255.255.0.0 |
| Router Hanoi, eth0 | 10.2.0.1 | 255.255.0.0 |
| sg-workstation | 10.1.0.10 | 255.255.0.0 |
| Router Saigon, eth1 | 10.1.0.1 | 255.255.0.0 |

**Nguyên tắc:** máy trạm và cổng router cắm chung một switch phải **cùng mạng con**. Mặt nạ /16 nên hai số đầu phải giống nhau, hai số sau chọn tự do trừ 0.0 và 255.255.

Router lấy .1 chỉ là thói quen cho dễ nhớ, không bắt buộc.

## q-cn-lab-L3.2

**Hanoi**

```bash
sudo ifconfig eth0 10.2.0.10 netmask 255.255.0.0 up
```

**Saigon**

```bash
sudo ifconfig eth0 10.1.0.10 netmask 255.255.0.0 up
```

| Phần | Ý nghĩa |
|---|---|
| `eth0` | Tên card mạng. Gõ `ifconfig -a` để xem tên thật trên máy |
| `10.2.0.10` | Địa chỉ gán |
| `netmask …` | Mặt nạ |
| `up` | Bật card |

Kiểm tra bằng `ifconfig eth0`. Cấu hình này mất khi khởi động lại máy.

## q-cn-lab-L3.3

Cú pháp cho router Mikrotik:

```text
[Hanoi]  ip/address/add address=10.2.0.1/16 interface=<cổng nối LAN>
[Saigon] ip/address/add address=10.1.0.1/16 interface=<cổng nối LAN>
```

- `/16` thay cho mặt nạ 255.255.0.0.
- Thay `<cổng nối LAN>` bằng tên cổng thật, ví dụ `ether1`. Xem bằng `interface/print`.
- Kiểm tra lại bằng `ip/address/print`.

Nếu router là máy Linux thì dùng `ifconfig` như ở máy trạm.

## q-cn-lab-L3.4

Kết quả mong đợi trên hn-workstation:

```text
Destination   Gateway   Genmask       Flags  Iface
10.2.0.0      0.0.0.0   255.255.0.0   U      eth0
```

**Cách đọc:** muốn tới mạng 10.2.0.0/16 thì gửi thẳng ra eth0. Gateway 0.0.0.0 nghĩa là **không cần qua router** vì cùng mạng.

Hệ điều hành tự thêm dòng này khi card được gán địa chỉ. Trên sg-workstation dòng tương ứng là 10.1.0.0.

**Chưa có gì ở đây?** Chưa có đường tới LAN bên kia. Vì vậy lúc này hai máy trạm chưa ping được nhau.

## q-cn-lab-L3.5

```bash
# trên hn-workstation
ping 10.2.0.1
# trên sg-workstation
ping 10.1.0.1
```

Có dòng `64 bytes from …` là thông. Ping gửi ICMP Echo Request, router đáp lại Echo Reply.

**Nếu không thông, kiểm tra lần lượt**

1. Dây cắm và đèn cổng.
2. Card đã `up` chưa.
3. Hai địa chỉ có cùng mạng và cùng mặt nạ không.
4. Địa chỉ có gán nhầm sang cổng khác của router không.

## q-cn-lab-L3.6

| Cổng | Địa chỉ | Mặt nạ |
|---|---|---|
| Hanoi, eth1 | 10.10.0.2 | 255.255.255.0 |
| Saigon, eth0 | 10.10.0.1 | 255.255.255.0 |

**Hai điều kiện**

1. Hai đầu đường thuê riêng phải **cùng một mạng**.
2. Mạng này phải **khác** 10.1.0.0/16 và 10.2.0.0/16. Nếu trùng, router không biết gửi ra cổng nào.

Đường này chỉ có 2 đầu nên dùng /30 là đủ và tiết kiệm nhất.

## q-cn-lab-L3.7

```text
[Hanoi]  ip/address/add address=10.10.0.2/24 interface=<cổng leased line>
[Saigon] ip/address/add address=10.10.0.1/24 interface=<cổng leased line>
```

Chú ý đây là **cổng thứ hai** của mỗi router, khác cổng đã nối LAN. Kiểm tra bằng cách ping từ router này sang router kia: trên Hanoi gõ `ping 10.10.0.1`.

## q-cn-lab-L3.8

```text
[Hanoi]  ip/route/add dst-address=10.1.0.0/16 gateway=10.10.0.1
[Saigon] ip/route/add dst-address=10.2.0.0/16 gateway=10.10.0.2
```

**Đọc lệnh thành lời:** "Muốn tới mạng *dst-address* thì giao gói cho *gateway*".

- Hanoi muốn tới LAN Sài Gòn 10.1.0.0 thì giao cho router Saigon ở **10.10.0.1**.
- Saigon muốn tới LAN Hà Nội 10.2.0.0 thì giao cho router Hanoi ở **10.10.0.2**.

> **Dễ nhầm:** thiếu một trong hai chiều. Khi đó gói đi được nhưng gói trả lời không có đường về, ping vẫn hỏng.

## q-cn-lab-L3.9

**hn-workstation**, chọn một trong hai:

```bash
sudo route add -net 10.1.0.0 netmask 255.255.0.0 gw 10.2.0.1
sudo route add default gw 10.2.0.1
```

**sg-workstation**, chọn một trong hai:

```bash
sudo route add -net 10.2.0.0 netmask 255.255.0.0 gw 10.1.0.1
sudo route add default gw 10.1.0.1
```

| Cách | Nghĩa | Khi nào dùng |
|---|---|---|
| Tuyến riêng | Chỉ đường tới đúng một mạng | Có nhiều router trong LAN |
| Tuyến mặc định | Mọi nơi chưa biết đều gửi về router này | LAN chỉ có một lối ra, tiện nhất |

> **Dễ nhầm:** gateway phải là cổng router **trong LAN của mình**. Đặt 10.10.0.1 sẽ báo lỗi vì máy trạm không với tới trực tiếp được.

## q-cn-lab-L4.1

*Số thứ tự gói, cổng nguồn và Transaction ID lấy từ tệp Wireshark của bạn. Lọc bằng `dns`.*

| Mục | Giá trị | Giải thích |
|---|---|---|
| Giao thức giao vận | **UDP** | Hỏi đáp ngắn |
| IP nguồn | IP máy bạn | |
| Cổng nguồn | số ngẫu nhiên lớn | Hệ điều hành cấp tạm |
| IP đích | **máy chủ DNS** đã cấu hình | Không phải IP của website |
| Cổng đích | **53** | Dịch vụ DNS |
| Transaction ID | số hệ 16 | Dùng để ghép với câu trả lời |
| Type | **A** hoặc **AAAA** | Hỏi IPv4 hoặc IPv6 |

## q-cn-lab-L4.2

*Giá trị cụ thể lấy từ tệp đo của bạn.*

So với truy vấn, gói trả lời có:

| Mục | Truy vấn | Trả lời |
|---|---|---|
| IP nguồn | máy bạn | **máy chủ DNS** |
| IP đích | máy chủ DNS | **máy bạn** |
| Cổng nguồn | p | **53** |
| Cổng đích | 53 | **p** |
| Transaction ID | X | **X**, giống hệt |

**Tìm địa chỉ IP của nct.soict.hust.edu.vn:** mở phần *Answers* của gói trả lời, tìm bản ghi *type A*, đọc trường *Address*. Địa chỉ có thể thay đổi theo thời gian nên phải ghi giá trị bạn đo được.

## q-cn-lab-L4.3

1. **Giao thức giao vận:** UDP.
2. **Có thiết lập kết nối trước không?** Không. UDP gửi thẳng, trong Wireshark không thấy gói SYN nào trước truy vấn.
3. **Có biết bên kia đã nhận không?** Tầng giao vận không báo gì. Bên hỏi chỉ biết gián tiếp khi **nhận được câu trả lời**. Bên trả lời thì không biết câu trả lời có tới nơi hay không. Nếu quá lâu không thấy trả lời, bên hỏi tự gửi lại.
4. **Vì sao có truy vấn tới tên miền khác?** Trang web nhúng ảnh, mã lệnh, kiểu chữ nằm ở máy chủ khác, trình duyệt phải hỏi IP của từng nơi. Ngoài ra hệ điều hành và phần mềm chạy nền cũng tự gửi truy vấn.

## q-cn-lab-L4.4

*Số lượng và danh sách lấy từ tệp đo. Lọc bằng `http.request` để đếm yêu cầu, `http.response` để xem trả lời.*

**Mẫu bảng để điền**

| No. | Method | Đối tượng | No. trả lời | Mã | Mô tả |
|---|---|---|---|---|---|
| … | GET | /mmt/lab05/ | … | 200 | OK |
| … | GET | tệp ảnh hoặc CSS | … | 200 hoặc 304 | OK hoặc Not Modified |

**Có yêu cầu gửi liên tiếp không chờ trả lời không?** Thường là có. Trình duyệt đọc HTML, thấy nhiều đối tượng cần tải nên **tải song song** để trang hiện nhanh hơn. Cách làm phổ biến là mở nhiều kết nối TCP cùng lúc.

**Cách kiểm tra:** xem cổng nguồn của các yêu cầu. Cổng khác nhau nghĩa là chúng đi trên các kết nối khác nhau.

## q-cn-lab-L4.5

| Mục | Giá trị |
|---|---|
| Giao thức giao vận | **TCP** |
| Cổng đích | **80** |
| Phiên bản | **HTTP/1.1** |
| Host | `nct.soict.hust.edu.vn` |
| Connection | thường là `keep-alive` |

- **Host** cho máy chủ biết bạn muốn website nào. Cần thiết vì nhiều website có thể dùng chung một địa chỉ IP.
- **Connection: keep-alive** xin giữ kết nối TCP sau khi trả lời, để các yêu cầu sau khỏi bắt tay lại. Giá trị `close` là đóng luôn.

## q-cn-lab-L4.6

*Giá trị lấy từ tệp đo của bạn.*

| Tiêu đề | Ý nghĩa | Ví dụ |
|---|---|---|
| Accept-Ranges | Máy chủ cho tải từng phần tệp | `bytes` |
| Content-Length | Kích thước phần thân, tính bằng byte | `4096` |
| Keep-Alive | Giữ kết nối bao lâu, cho mấy yêu cầu | `timeout=5, max=100` |
| Connection | Giữ hay đóng kết nối | `keep-alive` |
| Content-Type | Kiểu dữ liệu | `text/html` |

**Thông điệp nằm trong những gói TCP nào?** Trang dài hơn 1460 byte sẽ bị cắt vào nhiều gói. Chọn gói HTTP response, xem dòng *Reassembled TCP Segments*, Wireshark liệt kê đủ các số gói.

**Kết nối còn giữ không?** Còn, nếu Connection là keep-alive và ngay sau đó không có gói FIN.

## q-cn-lab-L4.7

*Tên miền cụ thể lấy từ tệp đo của bạn.*

1. **Vì sao gửi tới website khác?** Mã HTML trả về có tham chiếu tới đối tượng đặt ở máy chủ khác, ví dụ `<img src="http://trang-khac/anh.png">`. Trình duyệt phải tự gửi yêu cầu tới đó để lấy về.
2. **Giá trị Referer:** `http://nct.soict.hust.edu.vn/mmt/lab05/`.
3. **Ý nghĩa:** cho máy chủ biết yêu cầu này **xuất phát từ trang nào**. Website dùng nó để thống kê nguồn truy cập hoặc chặn trang khác lấy ảnh của mình.

## q-cn-lab-L4.8

**Có**, vì HTTP chạy trên TCP. Tìm ba gói ngay trước HTTP Request đầu tiên.

| Gói | Chiều | Cờ bật | 6 bit cờ | Seq | Ack | Dữ liệu |
|---|---|---|---|---|---|---|
| 1 | trạm:p → chủ:80 | SYN | 000010 | x | | 0 |
| 2 | chủ:80 → trạm:p | SYN, ACK | 010010 | y | x + 1 | 0 |
| 3 | trạm:p → chủ:80 | ACK | 010000 | x + 1 | y + 1 | 0 |

Thứ tự 6 bit cờ: URG, ACK, PSH, RST, SYN, FIN.

**Lưu ý:** Wireshark mặc định hiện số thứ tự **tương đối**, nên bạn sẽ thấy 0 và 1 thay cho số thật.

## q-cn-lab-L4.9

*Số cụ thể lấy từ tệp đo của bạn.*

1. **Địa chỉ và cổng có khớp lúc bắt tay không?** Có. Một kết nối TCP được nhận dạng bằng bộ bốn: IP nguồn, cổng nguồn, IP đích, cổng đích. Bộ này không đổi suốt kết nối.
2. **Gói có tới nơi không?** Tìm gói từ máy chủ có cờ ACK và:

$$ACK\ Number\ge SEQ+\text{kích thước dữ liệu}$$

3. **Ví dụ:** gói HTTP Request có Seq = 1, dữ liệu 420 byte. Thấy gói về có Ack = 421 thì chắc chắn máy chủ đã nhận đủ.

Các cờ thường thấy trên gói này là ACK và PSH. PSH yêu cầu bên nhận đưa ngay dữ liệu lên ứng dụng.

## q-cn-lab-L4.10

*Số gói lấy từ tệp đo. Lọc bằng `tcp.flags.fin == 1`.*

| Gói | Chiều | Cờ | 6 bit cờ | Seq | Ack | Dữ liệu |
|---|---|---|---|---|---|---|
| 1 | A → B | FIN, ACK | 010001 | u | v | 0 |
| 2 | B → A | ACK | 010000 | v | u + 1 | 0 |
| 3 | B → A | FIN, ACK | 010001 | v | u + 1 | 0 |
| 4 | A → B | ACK | 010000 | u + 1 | v + 1 | 0 |

- FIN chiếm một số thứ tự nên Ack tăng 1.
- Gói 2 và 3 hay được **gộp làm một**, nên có thể bạn chỉ thấy 3 gói.
- Nếu thấy cờ **RST** thì kết nối bị ngắt đột ngột, không qua quy trình này.
- Không thấy gói nào có thể do bạn dừng bắt gói trước khi kết nối đóng.
