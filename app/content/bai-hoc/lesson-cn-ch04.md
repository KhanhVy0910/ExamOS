@nhớ Số máy của một mạng là $2^h-2$, với $h$ là số bit phần máy.
@nhớ Chia mạng con cỡ khác nhau: **mạng lớn xếp trước**.
@nhớ **Phân mảnh:** lấy MTU trừ 20 byte tiêu đề, làm tròn **xuống** bội của 8. Offset tính theo đơn vị 8 byte.
@nhớ Nhiều dòng cùng khớp trong bảng định tuyến thì chọn **tiền tố dài nhất**.
@nhớ Qua mỗi router, địa chỉ MAC thay đổi còn địa chỉ IP giữ nguyên, trừ khi có NAT.

## Bài tập: công thức cần dùng

| Việc | Công thức |
|---|---|
| Số địa chỉ máy trong mạng `/n` | $2^{32-n}-2$ |
| Mượn $k$ bit từ `/n` | $2^k$ mạng con, mặt nạ `/(n+k)` |
| Bước nhảy giữa hai mạng con | $256-$ byte mặt nạ đang xét |
| Dữ liệu tối đa mỗi mảnh | $8\left\lfloor\dfrac{MTU-20}8\right\rfloor$ |
| Offset | số byte dữ liệu đứng trước chia 8 |
| Gia hạn DHCP | tại $0{,}5T$, rồi $0{,}875T$ |

**Bảng mặt nạ nên thuộc:**

| `/n` | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|
| Byte cuối | 128 | 192 | 224 | 240 | 248 | 252 |
| Bước nhảy | 128 | 64 | 32 | 16 | 8 | 4 |
| Số máy | 126 | 62 | 30 | 14 | 6 | 2 |

## Dạng 1: tìm địa chỉ mạng, quảng bá, dải máy

**Cách giải:**

1. Tìm byte mà mặt nạ cắt ngang, tính bước nhảy.
2. Lấy byte đó của địa chỉ, làm tròn xuống bội của bước nhảy: ra **địa chỉ mạng**.
3. Cộng bước nhảy, trừ 1: ra **quảng bá**. Các byte phía sau là 255.
4. Dải máy nằm giữa hai địa chỉ này.

**Ví dụ 1.** 192.168.10.77 /28: bước nhảy 16, bội gần nhất dưới 77 là 64.

```mang
| *.64 .65 .66 … .77 … .78 *.79
```

Mạng 192.168.10.64, quảng bá 192.168.10.79, máy từ .65 đến .78.

**Ví dụ 2.** 172.16.75.200 /20: mặt nạ 255.255.240.0 cắt ở **byte thứ ba**, bước nhảy 16.

- $75$ làm tròn xuống còn $64$: mạng 172.16.64.0
- $64+16-1=79$: quảng bá 172.16.79.255
- Số máy: $2^{12}-2=4094$

> **Dễ nhầm:** ở ví dụ 2, địa chỉ như 172.16.70.0 vẫn gán được cho máy, vì nó nằm giữa dải.

## Dạng 2: chọn mặt nạ theo số máy

**Cách giải:** tìm $h$ nhỏ nhất để $2^h-2\ge$ số máy, mặt nạ là `/(32−h)`.

**Ví dụ.** 50 máy: $2^5-2=30$ thiếu, $2^6-2=62$ đủ. Mặt nạ /26 là 255.255.255.192.

> **Dễ nhầm:** 63 máy thì /26 **không** đủ vì chỉ có 62 địa chỉ, phải dùng /25. Nhớ tính cả cổng router.

## Dạng 3: chia đều thành nhiều mạng con

**Cách giải:**

1. Cần $N$ mạng con thì mượn $k$ bit sao cho $2^k\ge N$.
2. Mặt nạ mới `/(n+k)`, suy ra bước nhảy.
3. Liệt kê các mạng bằng cách cộng dần bước nhảy.

**Ví dụ.** Chia 192.168.5.0 /24 thành 5 mạng con: $2^3=8\ge5$, mượn 3 bit, mặt nạ /27, bước nhảy 32.

| Mạng con | Địa chỉ mạng | Dải máy | Quảng bá |
|---|---|---|---|
| 1 | 192.168.5.0 | .1 – .30 | .31 |
| 2 | 192.168.5.32 | .33 – .62 | .63 |
| 3 | 192.168.5.64 | .65 – .94 | .95 |
| 4 | 192.168.5.96 | .97 – .126 | .127 |
| 5 | 192.168.5.128 | .129 – .158 | .159 |

**Đếm mạng con khi cho hai mặt nạ:** 10.20.0.0 /16 dùng mặt nạ /27 có $2^{27-16}=2048$ mạng con.

**Đếm mạng con trên sơ đồ:** mỗi cổng router nối ra một LAN là một mạng, mỗi dây nối hai router cũng là **một** mạng.

## Dạng 4: chia mạng con kích thước khác nhau

**Cách giải:** xếp nhu cầu từ lớn đến nhỏ, cấp lần lượt từ đầu dải.

**Ví dụ.** Dải 192.168.20.0 /24 cho ba LAN 100, 50, 20 máy và một dây nối hai router.

| Nhu cầu | Mặt nạ | Mạng | Quảng bá |
|---|---|---|---|
| 100 máy | /25 | 192.168.20.0 | .127 |
| 50 máy | /26 | 192.168.20.128 | .191 |
| 20 máy | /27 | 192.168.20.192 | .223 |
| 2 cổng router | /30 | 192.168.20.224 | .227 |

```svg
<svg viewBox="0 0 560 84" width="560" height="84" role="img" aria-label="Dải 256 địa chỉ được chia lần lượt cho bốn mạng con"><g fill="none"><rect class="c" x="4" y="22" width="276" height="36"/><rect class="c" x="280" y="22" width="138" height="36"/><rect class="c" x="418" y="22" width="69" height="36"/><rect class="on" x="487" y="22" width="9" height="36"/><rect class="dim" x="496" y="22" width="60" height="36"/></g><g text-anchor="middle"><text x="142" y="45">100 máy, /25</text><text x="349" y="45">50 máy, /26</text><text x="452" y="45">20, /27</text><text x="527" y="45">trống</text><text x="491" y="14">/30</text></g><g text-anchor="middle"><text x="8" y="78">0</text><text x="280" y="78">128</text><text x="418" y="78">192</text><text x="487" y="78">224</text></g></svg>
```

## Dạng 5: phân mảnh IP

**Cách giải:**

1. Dữ liệu của gói là tổng độ dài trừ 20. Đề cho payload thì dùng luôn.
2. Dữ liệu mỗi mảnh: $MTU-20$, làm tròn xuống bội của 8.
3. Chia ra số mảnh, mảnh cuối lấy phần còn lại.
4. Độ dài mảnh là dữ liệu cộng 20. Offset là số byte trước đó chia 8. Cờ MF bằng 1, trừ mảnh cuối bằng 0.

**Ví dụ.** Payload 3000 byte, MTU 1000. Mỗi mảnh chở tối đa 980, làm tròn thành **976** byte.

| Mảnh | Dữ liệu | Độ dài | Offset | MF |
|---|---|---|---|---|
| 1 | 976 | 996 | 0 | 1 |
| 2 | 976 | 996 | 122 | 1 |
| 3 | 976 | 996 | 244 | 1 |
| 4 | 72 | 92 | 366 | 0 |

Kiểm tra: $3\cdot976+72=3000$, đúng.

**Bài ngược.** Biết offset 0, 122, 244 và payload 2500: mảnh 1 và 2 chở $122\cdot8=976$ byte, mảnh cuối còn $2500-244\cdot8=548$ byte.

> **Dễ nhầm:** đề nói "gói 3000 byte" thì phải trừ 20 trước. Nói "3000 byte dữ liệu" thì không trừ.

## Dạng 6: chọn tuyến trong bảng chuyển tiếp

**Cách giải:**

1. Kiểm tra TTL. Giảm 1 mà về 0 thì hủy và báo ICMP Time Exceeded.
2. Với từng dòng, tính dải địa chỉ rồi xem đích có thuộc không.
3. Nhiều dòng khớp thì chọn mặt nạ **dài nhất**.
4. Không dòng nào khớp và không có tuyến mặc định thì hủy, báo ICMP Destination Unreachable.

**Ví dụ.**

| Mạng | Dải byte thứ ba | Cổng |
|---|---|---|
| 130.40.0.0 /16 | 0 – 255 | E0 |
| 130.40.64.0 /18 | 64 – 127 | E1 |
| 130.40.96.0 /20 | 96 – 111 | E2 |
| 0.0.0.0 /0 | mọi địa chỉ | E3 |

| Đích | Khớp | Ra cổng |
|---|---|---|
| 130.40.100.7 | cả bốn dòng | **E2** |
| 130.40.120.9 | /16, /18, /0 | **E1** |
| 130.40.200.1 | /16, /0 | **E0** |
| 8.8.8.8 | chỉ /0 | **E3** |

## Dạng 7: Dijkstra

**Cách giải:**

1. Nguồn có khoảng cách 0, các nút khác vô cùng.
2. Chốt nút chưa chốt có khoảng cách nhỏ nhất.
3. Thử đi qua nút vừa chốt tới các láng giềng, ngắn hơn thì cập nhật cả nút trước.
4. Lặp tới khi chốt hết.

**Ví dụ.** Tìm đường từ A.

```mermaid
flowchart LR
  A((A)) ---|4| B((B))
  A ---|1| C((C))
  C ---|2| B
  B ---|5| D((D))
  C ---|8| D
  D ---|3| E((E))
  C ---|12| E
```

| Bước | Chốt | B | C | D | E |
|---|---|---|---|---|---|
| 1 | A | 4, từ A | **1, từ A** | ∞ | ∞ |
| 2 | C | **3, từ C** | | 9, từ C | 13, từ C |
| 3 | B | | | **8, từ B** | 13, từ C |
| 4 | D | | | | **11, từ D** |

Lần ngược "từ nút nào" để có đường đi: E ← D ← B ← C ← A.

```mermaid
flowchart LR
  A((A)) -->|1| C((C)) -->|2| B((B)) -->|5| D((D)) -->|3| E((E))
```

**Bảng chuyển tiếp của A:** mọi đích đều đi chặng đầu tiên là C.

## Dạng 8: vector khoảng cách

Mỗi nút tính lại theo láng giềng:

$$D_x(y)=\min_v\{c(x,v)+D_v(y)\}$$

**Ví dụ.** X có hai láng giềng: Y chi phí 2, Z chi phí 7. Đích W, biết $D_Y(W)=6$ và $D_Z(W)=0$.

- Qua Y: $2+6=8$
- Qua Z: $7+0=7$
- Chọn 7, chặng kế tiếp là Z

**Đếm đến vô cùng.** Mạng A – B – C, mỗi dây chi phí 1. Dây A – B đứt:

| Lần trao đổi | B nghĩ tới A | C nghĩ tới A |
|---|---|---|
| Trước khi đứt | 1 | 2 |
| 1 | $1+2=3$, tưởng đi qua C được | 2 |
| 2 | 3 | 4 |
| 3 | 5 | 4 |
| … | tăng mãi | tăng mãi |

Cách chặn: coi 16 là vô cùng, split horizon, poison reverse.

## Dạng 9: lập bảng định tuyến từ sơ đồ

```mermaid
flowchart LR
  N1[Mạng 10.1.0.0/16] --- R1[R1]
  R1 ---|"R1: 12.0.0.1<br/>R2: 12.0.0.2"| R2[R2]
  R2 --- N2[Mạng 10.2.0.0/16]
```

**Cách giải cho một router:**

1. Ghi các mạng nối trực tiếp: chi phí 0, không có chặng kế.
2. Với mỗi mạng xa, tìm đường ít chặng nhất.
3. **Chặng kế tiếp** là địa chỉ cổng của router **bên kia** dây, cổng ra là cổng của **mình**.
4. Có Internet thì thêm dòng 0.0.0.0/0.

**Bảng của R1:**

| Đích | Chặng kế tiếp | Chi phí |
|---|---|---|
| 10.1.0.0/16 | trực tiếp | 0 |
| 12.0.0.0/8 | trực tiếp | 0 |
| 10.2.0.0/16 | 12.0.0.2 | 1 |

> **Dễ nhầm:** ghi 12.0.0.1 làm chặng kế tiếp. Đó là cổng của chính R1.

## Dạng 10: NAT và PAT

**Quy tắc:** đi ra đổi **nguồn**, đi vào đổi **đích**. Bên ngoài không bao giờ thấy địa chỉ riêng.

**Ví dụ.** Máy 192.168.1.5 mở web 8.8.4.4, router có địa chỉ ngoài 5.5.5.5.

| Chặng | Nguồn | Đích |
|---|---|---|
| Máy tới router | 192.168.1.5 : 3000 | 8.8.4.4 : 80 |
| Router ra Internet | **5.5.5.5 : 6001** | 8.8.4.4 : 80 |
| Internet về router | 8.8.4.4 : 80 | 5.5.5.5 : 6001 |
| Router về máy | 8.8.4.4 : 80 | **192.168.1.5 : 3000** |

Router nhớ dòng 192.168.1.5:3000 ứng với 5.5.5.5:6001 để đổi ngược lại.

## Dạng 11: địa chỉ trên gói tin qua từng chặng

```mermaid
flowchart LR
  P1((PC1)) --- R[Router] --- P2((PC2))
```

| Chặng | MAC nguồn | MAC đích | IP nguồn | IP đích |
|---|---|---|---|---|
| PC1 tới router | PC1 | cổng router phía PC1 | PC1 | PC2 |
| Router tới PC2 | cổng router phía PC2 | PC2 | PC1 | PC2 |

**Quy tắc:** IP giữ nguyên cả đường, MAC đổi ở mỗi chặng. Có NAT thì IP mới đổi.

- Đích **cùng mạng**: ARP hỏi MAC của đích.
- Đích **khác mạng**: ARP hỏi MAC của **router mặc định**.

**Ping và ICMP:** gói hỏi có Type 8, gói trả lời có Type 0. Hết TTL báo Type 11.

## Dạng 12: DHCP

| Bước | Ai gửi | Ý nghĩa |
|---|---|---|
| Discover | máy trạm, quảng bá | có máy chủ DHCP nào không? |
| Offer | máy chủ | mời dùng địa chỉ này |
| Request | máy trạm, quảng bá | tôi xin địa chỉ đó |
| ACK | máy chủ | đồng ý, kèm thời hạn |

**Ví dụ.** Thời hạn 8 giờ: xin gia hạn lần đầu sau **4 giờ**. Không được trả lời thì thử lại lúc $0{,}875\cdot8=7$ giờ.
