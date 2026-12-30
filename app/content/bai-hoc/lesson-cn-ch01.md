@nhớ **Trễ truyền tin** phụ thuộc cỡ gói và băng thông, **trễ lan truyền** chỉ phụ thuộc khoảng cách và môi trường.
@nhớ Qua nhiều liên kết, trễ truyền tin **lặp lại ở mỗi liên kết**.
@nhớ Thông lượng của cả đường đi bằng thông lượng của **liên kết chậm nhất**.
@nhớ Đổi đơn vị trước khi tính: 1 byte = 8 bit, 1 Mbps = $10^6$ bps.

## Bài tập: công thức cần dùng

| Đại lượng | Công thức | Phụ thuộc vào |
|---|---|---|
| Trễ truyền tin | $d_{trans}=\dfrac LR$ | kích thước gói, băng thông |
| Trễ lan truyền | $d_{prop}=\dfrac ds$ | độ dài dây, tốc độ tín hiệu |
| Trễ một nút | $d=d_{xử\,lý}+d_{hàng\,đợi}+d_{trans}+d_{prop}$ | |
| Khứ hồi | $RTT\approx2\,d_{prop}$ khi bỏ qua các trễ khác | |
| Một gói qua nhiều chặng | $\sum\dfrac L{R_i}+\sum d_{prop,i}$ | mọi chặng |
| $N$ gói qua nhiều chặng | $\sum\dfrac L{R_i}+(N-1)\dfrac L{R_{min}}+\sum d_{prop,i}$ | chặng chậm nhất |
| Thông lượng cả đường | $\min(R_1,R_2,\dots)$ | nút cổ chai |

**Đổi đơn vị trước khi tính:**

- 1 byte bằng 8 bit
- 1 Mbps bằng $10^6$ bit/s
- $L$ tính bằng bit, $R$ tính bằng Mbps thì $\dfrac LR$ ra **micro giây**

## Dạng 1: trễ trên một liên kết

**Nhận biết:** đề cho kích thước gói, băng thông, độ dài dây.

**Cách giải:**

1. Đổi gói ra bit, tính $\dfrac LR$.
2. Tính $\dfrac ds$ với hai đại lượng cùng đơn vị km hoặc m.
3. Cộng lại, thêm các trễ khác nếu đề cho.

**Ví dụ.** Gói 1500 byte, đường 10 Mbps dài 400 km, tín hiệu đi 200.000 km/s.

- Truyền tin: $\dfrac{1500\cdot8}{10^7}=1{,}2$ ms
- Lan truyền: $\dfrac{400}{200000}=2$ ms
- Tổng: **3,2 ms**

```dothi
cỡ | 480 190
x | 0 4.4 | ms
y | 0 3.4 |
vạch x | 1.2=1,2 2=2 3.2=3,2
đường | 0,2.4 2,1
đường | 1.2,2.4 3.2,1
đứt | 0,2.4 3.6,2.4
đứt | 0,1 3.6,1
chữ | 0.6,2.8 phát gói; 2.6,0.55 nhận gói; 4,2.4 bên gửi; 4,1 bên nhận
```

Bit đầu đi lúc 0 và tới lúc 2 ms. Bit cuối đi lúc 1,2 ms và tới lúc 3,2 ms.

> **Dễ nhầm:** tăng băng thông chỉ giảm trễ truyền tin. Trễ lan truyền không đổi.

## Dạng 2: gói tin qua nhiều chặng

**Ý tưởng:** router phải nhận **đủ** gói rồi mới gửi tiếp, nên mỗi chặng tốn thêm một lần $\dfrac L{R_i}$.

**Ví dụ 1.** Gói 1000 byte đi qua ba chặng 4, 1 và 2 Mbps, bỏ qua lan truyền.

$$\frac{8000}{4\cdot10^6}+\frac{8000}{10^6}+\frac{8000}{2\cdot10^6}=2+8+4=14\text{ ms}$$

**Ví dụ 2.** Vẫn đường đó nhưng gửi 10 gói liền nhau.

1. Gói đầu tới đích sau 14 ms.
2. Các gói sau bị giữ ở chặng 1 Mbps, nên cứ 8 ms mới ra được một gói.
3. Tổng: $14+9\cdot8=$ **86 ms**.

> **Dễ nhầm:** lấy $10\cdot14=140$ ms. Các gói đi gối đầu nhau, không chờ gói trước tới đích.

## Dạng 3: thông lượng và nút cổ chai

```mermaid
flowchart LR
  A((Máy chủ)) ---|50 Mbps| R1[Router] ---|10 Mbps| R2[Router] ---|100 Mbps| B((Máy khách))
```

- Một luồng: $\min(50,10,100)=$ **10 Mbps**.
- Năm luồng cùng chia đều chặng giữa: $\dfrac{10}5=2$ Mbps mỗi luồng. So với hai đầu 50 và 100 thì nhỏ nhất vẫn là 2 Mbps.
- Tải tệp 5 MB với 10 Mbps: $\dfrac{5\cdot10^6\cdot8}{10^7}=4$ s.

## Dạng 4: chuyển mạch kênh hay chuyển mạch gói

**Phần tính toán.** Đường 1 Mbps, mỗi người dùng cần 200 kbps và chỉ hoạt động 20% thời gian.

| | Chuyển mạch kênh | Chuyển mạch gói |
|---|---|---|
| Cách tính | $\dfrac{1000}{200}$ | xác suất có quá 5 người cùng hoạt động |
| Phục vụ được | 5 người | 10 người, chỉ 0,64% thời gian bị quá tải |

$$P(X>5)=\sum_{k=6}^{10}\binom{10}k0{,}2^k\,0{,}8^{10-k}\approx0{,}0064$$

**Thời gian gửi qua kênh chia khe.** Tệp 100 KB, đường 2 Mbps chia 20 khe, thiết lập kênh mất 0,5 s.

1. Mỗi kênh được $\dfrac{2000}{20}=100$ kbps.
2. Gửi: $\dfrac{100\cdot8}{100}=8$ s.
3. Cộng thiết lập: **8,5 s**.

**Phần lý thuyết, nhận ra qua từ khóa:**

| Từ khóa trong đề | Chọn |
|---|---|
| thiết lập trước, dành riêng, đúng thứ tự, trễ ổn định | kênh |
| gửi ngay, hàng đợi, mất gói, sai thứ tự, dùng chung | gói |

## Dạng 5: xếp tầng, giao thức và thiết bị

**Mẹo nhớ OSI từ dưới lên:** Vật lý, Liên kết, Mạng, Giao vận, Phiên, Trình diễn, Ứng dụng.

| Tầng TCP/IP | Giao thức hay hỏi | Thiết bị | Địa chỉ | Đơn vị |
|---|---|---|---|---|
| Ứng dụng | HTTP, DNS, SMTP, FTP, DHCP | máy tính | tên miền | thông điệp |
| Giao vận | TCP, UDP | máy tính | cổng, 16 bit | segment |
| Mạng | IP, ICMP, OSPF | router | IP, 32 hoặc 128 bit | packet |
| Liên kết | Ethernet, WiFi, PPP, CSMA/CD | switch | MAC, 48 bit | frame |
| Vật lý | | hub, cáp | | bit |

**Câu "mở trang web dùng những giao thức nào"** trả lời theo tầng:

1. **DNS** đổi tên miền ra IP, chạy trên **UDP**.
2. **HTTP** lấy trang, chạy trên **TCP**.
3. Cả hai nằm trong gói **IP**.
4. **ARP** tìm địa chỉ MAC của router mặc định.
5. **Ethernet** hoặc WiFi chở gói đi từng chặng.

## Dạng 6: đóng gói và phần tiêu đề

Xuống mỗi tầng, dữ liệu được gắn thêm một tiêu đề.

```mang
Tầng ứng dụng
| dữ_liệu
Tầng giao vận
| *TCP dữ_liệu
Tầng mạng
| *IP TCP dữ_liệu
Tầng liên kết
| *MAC IP TCP dữ_liệu *FCS
```

**Ví dụ.** Gửi 1000 byte dữ liệu với tiêu đề TCP 20, IP 20, khung Ethernet 18 byte.

- Kích thước khung: $1000+20+20+18=1058$ byte
- Hiệu suất: $\dfrac{1000}{1058}\approx94{,}5\%$

Gửi chỉ 10 byte thì hiệu suất còn $\dfrac{10}{68}\approx14{,}7\%$, gói càng nhỏ càng lãng phí.

## Dạng 7: nhận dạng hình trạng

| Hình trạng | Dấu hiệu | Đứt một dây thì |
|---|---|---|
| Bus | chung một đường truyền | hỏng cả đoạn |
| Vòng | mỗi nút nối đúng hai nút kề | vòng đơn bị ngắt |
| Sao | mọi nút nối về thiết bị trung tâm | chỉ mất một máy |
| Lưới đầy đủ | mọi cặp nút đều có dây | còn đường khác |

Lưới đầy đủ $n$ nút cần $\dfrac{n(n-1)}2$ dây. Với 6 nút là 15 dây, trong khi hình sao chỉ cần 6 dây nối về trung tâm.
