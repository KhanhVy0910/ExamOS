## q-cn-exam-20181-c01

### a) Nguyên lý CSMA

CSMA là "**nghe trước khi nói**". Trước khi phát, nút đo năng lượng sóng mang trên đường truyền:

- Có sóng mang: đường truyền đang **bận**, chưa được phát.
- Không có sóng mang: đường truyền **rỗi**, được phát.

### b) Vì sao vẫn có đụng độ

Tín hiệu cần thời gian để lan từ đầu này sang đầu kia. Trong khoảng đó, nút ở xa chưa nghe thấy gì nên tưởng đường truyền rỗi.

```mermaid
sequenceDiagram
    participant A
    participant D as Nút D ở xa
    Note over A: t = 0, nghe thấy rỗi, bắt đầu phát
    A-->>D: tín hiệu đang trên đường tới D
    Note over D: tín hiệu của A chưa tới, D nghe thấy rỗi
    D-->>A: D cũng phát
    Note over A,D: hai tín hiệu gặp nhau, đụng độ
```

Trễ lan truyền càng lớn, tức dây càng dài, khả năng đụng độ càng cao.

### c) CSMA/CD xử lý khi phát hiện đụng độ

| Bên | Việc làm |
|---|---|
| Nút đang phát | Dừng phát dữ liệu, gửi **tín hiệu JAM** để mọi nút đều nhận ra đụng độ |
| Mọi nút liên quan | Chờ một khoảng **back-off ngẫu nhiên**, trong lúc chờ không truy nhập, sau đó quay lại bước nghe |
| Nút đã thử quá số lần cho phép | Bỏ cuộc và **báo lỗi** lên tầng trên |

> **Mẹo nhớ:** nghe → phát → vừa phát vừa nghe → đụng thì JAM → back-off → nghe lại.

## q-cn-exam-20181-c02

**Hai quy tắc cần nhớ**

- SEQ là số thứ tự của **byte đầu tiên** trong gói.
- ACK là số thứ tự của **byte tiếp theo đang chờ**. Vì vậy ACK bên này gửi đi chính là SEQ bên kia sẽ dùng ở gói kế.

### a) Tìm x, y, z

1. Gói 1 do A gửi, ACK = x: A đang chờ byte x từ B. Gói 2 B gửi có SEQ = 1300, vậy $x=1300$.
2. Gói 2 của B có ACK = 6400: B đã nhận hết tới byte 6399 và chờ byte 6400. Gói 3 của A phải bắt đầu từ đó, vậy $y=6400$.
3. Gói 3 của A có ACK = 3200: A chờ byte 3200. Gói 4 của B có $z=3200$.

```mermaid
sequenceDiagram
  participant A
  participant B
  A->>B: ACK = 1300, SEQ = 1700
  B->>A: ACK = 6400, SEQ = 1300
  A->>B: ACK = 3200, SEQ = 6400
  B->>A: ACK = 6400, SEQ = 3200
```

### b) Tổng dữ liệu đã trao đổi thành công

Chỉ tính phần **đã có báo nhận**.

| Gói | Chiều | Từ byte | ACK trả lời | Số byte |
|---|---|---|---|---|
| 1 | A → B | 1700 | 6400 | $6400-1700=4700$ |
| 2 | B → A | 1300 | 3200 | $3200-1300=1900$ |
| 3 | A → B | 6400 | 6400 | $6400-6400=0$ |
| 4 | B → A | 3200 | chưa thấy | không tính |

Tổng: $4700+1900+0=6600$ byte.

> **Dễ nhầm:** gói 3 có ACK trả lời bằng đúng SEQ của nó, nghĩa là nó không mang dữ liệu nào, chỉ để báo nhận.

## q-cn-exam-20181-c03

### a) Vì sao bị phân mảnh

Mỗi đường truyền có một **MTU**, kích thước gói lớn nhất chở được trong một khung. Khi router chuyển gói sang chặng có MTU nhỏ hơn kích thước gói, nó phải cắt gói ra thành nhiều mảnh vừa MTU.

### b) Ghép lại như thế nào

Ghép tại **nút đích**, không ghép ở router giữa đường, vì các mảnh có thể đi đường khác nhau. Nút đích dựa vào ba trường trong tiêu đề IP:

| Trường | Trả lời câu hỏi |
|---|---|
| **Identification** | Mảnh này thuộc gói nào? Các mảnh cùng gói có cùng giá trị |
| **Fragment offset** | Mảnh nằm ở đâu trong gói gốc? Tính theo đơn vị 8 byte |
| **Cờ MF** | Còn mảnh phía sau không? MF = 0 là mảnh cuối |

Quy trình: gom các mảnh cùng Identification → xếp theo offset → thấy mảnh MF = 0 và các đoạn nối liền nhau thì gói đã đủ. Thiếu một mảnh quá thời gian chờ thì hủy cả gói.

## q-cn-exam-20181-c04

| Tầng | Giao thức trong đề | Vì sao |
|---|---|---|
| Ứng dụng | **DNS, HTTP** | Phục vụ trực tiếp người dùng: tên miền, trang web |
| Giao vận | **TCP, UDP** | Đưa dữ liệu tới đúng tiến trình qua số hiệu cổng |
| Mạng | **IP, RIP** | IP đánh địa chỉ và chuyển gói, RIP tìm đường cho IP |
| Liên kết dữ liệu | **CSMA/CD** | Quyết định ai được phát trên đường truyền chung |
| Vật lý | không có | Truyền bit bằng tín hiệu |

```mang
Ứng dụng | !DNS !HTTP
Giao vận | !TCP !UDP
Mạng | !IP !RIP
Liên kết dữ liệu | !CSMA/CD
Vật lý | _
```

Nếu vẽ mô hình 4 tầng thì gộp hai tầng dưới thành **tầng truy nhập mạng**, CSMA/CD nằm ở đó.

> **Dễ nhầm:** RIP đóng gói trong UDP nên có tài liệu xếp vào tầng ứng dụng. Môn này xếp theo **chức năng** là định tuyến, tức tầng mạng.

## q-cn-exam-20181-c05

### a) Hình trạng

Mọi máy nối về **một thiết bị ở giữa**, không máy nào nối thẳng với nhau, nên đây là **hình sao**.

### b) Thiết bị trung tâm và chuẩn LAN

| Thiết bị | Hoạt động |
|---|---|
| Hub | Tầng 1, nhận tín hiệu ở một cổng rồi phát lại ra mọi cổng khác |
| Switch | Tầng 2, chuyển khung đúng cổng theo địa chỉ MAC |
| Router | Tầng 3, chuyển gói giữa các mạng theo địa chỉ IP |

Chuẩn LAN có thể dùng: 10BASE-T, 100BASE-TX, 100BASE-FX, 1000BASE-T. Chỉ cần nêu một.

**Cách đọc tên chuẩn:** `100BASE-TX` gồm tốc độ 100 Mbps, truyền băng cơ sở, T là cáp xoắn đôi, F là cáp quang.

## q-cn-exam-20181-c06

Switch luôn làm **hai việc** với mỗi khung:

1. **Học:** ghi địa chỉ MAC **nguồn** cùng cổng vừa nhận vào bảng.
2. **Chuyển:** tra địa chỉ MAC **đích**. Có trong bảng thì gửi ra đúng cổng, không có thì gửi ra mọi cổng trừ cổng nhận.

### Gói tin 1: nguồn dd…44, đích bb…22

- Học: dd…44 chưa có trong bảng, switch thêm dòng mới gồm dd…44 và cổng vừa nhận.
- Chuyển: bb…22 có trong bảng, gửi ra **Fa0/1**.

### Gói tin 2: nguồn aa…11, đích ee…55

- Học: aa…11 đã có ở Fa0/1, chỉ làm mới thời gian sống.
- Chuyển: ee…55 **không có** trong bảng, switch gửi ra **tất cả các cổng trừ cổng nhận**.

> **Dễ nhầm:** học theo **nguồn**, chuyển theo **đích**. Đảo hai vế này là mất điểm.

## q-cn-exam-20181-c07

```song
bit | 0 1 1 1 0 0 1 0
Manchester
Manchester vi sai (trước thấp)
Manchester vi sai (trước cao)
```

**Manchester:** luôn đổi mức ở **giữa** bit.

- Bit 0: cao xuống thấp.
- Bit 1: thấp lên cao.

**Manchester vi sai:** cũng luôn đổi mức ở giữa bit, nhưng giá trị bit xem ở **đầu** bit.

- Bit 0: **có** đổi mức ở đầu bit.
- Bit 1: **không** đổi mức ở đầu bit.

Vì phụ thuộc mức ngay trước đó nên vi sai có hai đáp án đối xứng nhau, vẽ dạng nào cũng đúng.

> **Cách vẽ không sai:** kẻ vạch chia bit và vạch giữa bit trước. Ở mỗi vạch giữa bit chắc chắn có một nét đứng. Sau đó chỉ cần quyết định có nét đứng ở đầu bit hay không.

## q-cn-exam-20181-c08

### a) Phân lớp

Byte đầu là 192, nằm trong khoảng 192 đến 223, nên là **lớp C**.

### b) Địa chỉ mạng

1. /27 nghĩa là 27 bit mạng, còn 5 bit máy. Mỗi khối có $2^5=32$ địa chỉ.
2. Các khối ở byte cuối: 0, 32, 64, 96, 128, **160**, 192, 224.
3. 161 nằm trong khối 160 đến 191, vậy địa chỉ mạng là **192.168.1.160 /27**.

Kiểm tra bằng nhị phân: $161=101|00001$, giữ 3 bit đầu được $101|00000=160$.

### c) Địa chỉ gán cho PC

| Địa chỉ | Vai trò |
|---|---|
| .160 | địa chỉ mạng, không gán |
| .161 | cổng E0 của router, đã dùng |
| **.162 đến .190** | gán được cho PC |
| .191 | địa chỉ quảng bá, không gán |

Ví dụ PC1 là 192.168.1.162, PC2 là 192.168.1.163, PC3 là 192.168.1.164, cùng mặt nạ 255.255.255.224.

> **Dễ nhầm:** quên loại .161 vì router đã dùng.

## q-cn-exam-20181-c09

```mermaid
sequenceDiagram
    participant A
    participant B
    A->>B: 1. SYN, SEQ = x
    B->>A: 2. SYN + ACK, SEQ = y, ACK = x + 1
    A->>B: 3. ACK, SEQ = x + 1, ACK = y + 1
    Note over A,B: kết nối đã thiết lập, bắt đầu truyền dữ liệu
```

| Bước | Ai gửi | Cờ | Ý nghĩa |
|---|---|---|---|
| 1 | A | SYN | Xin kết nối, thông báo số thứ tự khởi đầu x chọn ngẫu nhiên. Không mang dữ liệu |
| 2 | B | SYN, ACK | Đồng ý, báo đã nhận x, thông báo số thứ tự y của mình. Không mang dữ liệu |
| 3 | A | ACK | Báo đã nhận y. Gói này có thể mang dữ liệu |

**Vì sao ACK là x + 1 dù không có dữ liệu:** cờ SYN chiếm một số thứ tự.

**Vì sao cần 3 bước:** mỗi bên phải gửi số khởi đầu của mình **và** nhận được báo nhận cho nó. Bước 2 gộp hai việc của B nên bốn bước rút còn ba.

## q-cn-exam-20181-c10

### a) Khái niệm

**RTT** là thời gian từ lúc nút nguồn bắt đầu gửi dữ liệu cho tới khi nhận được trả lời của nút đích. Đây là trễ **cả đi lẫn về**.

### b) Các yếu tố ảnh hưởng

| Yếu tố | Loại trễ | Ảnh hưởng |
|---|---|---|
| Khoảng cách giữa hai nút | Lan truyền | Càng xa càng lâu |
| Băng thông đường truyền | Truyền tin | Băng thông lớn thì phát gói nhanh hơn |
| Tải của mạng | Hàng đợi | Mạng đông, gói phải chờ ở router |
| Khả năng xử lý của nút trung gian | Xử lý | Router chậm làm tăng trễ mỗi chặng |
| Khả năng xử lý của hai đầu cuối | Đầu cuối | Máy đích bận sẽ trả lời muộn |

> **Mẹo nhớ:** đi theo hành trình gói tin là không sót: máy gửi → đường dây → router → máy nhận → quay về.

## q-cn-exam-20181-c11

**Công thức chung:** lượng gửi tối đa $=\min(cwnd,\ rwnd)$. Vậy cần tính $cwnd$ mới trước.

### a) Nhận được ACK thành công

1. $cwnd=21000>ssthresh=16800$, đang ở giai đoạn **tránh tắc nghẽn**.
2. Mỗi lượt thành công $cwnd$ tăng 1 MSS: $cwnd=21000+MSS$.
3. $rwnd=16800$ nên lượng gửi là $\min(21000+MSS,\ 16800)=$ **16800 byte**.

Mạng còn sức nhưng bên nhận chỉ nhận được 16800 byte, nên điều khiển **luồng** quyết định.

### b) Xảy ra time-out

1. Time-out cho thấy tắc nghẽn nặng. TCP đặt $ssthresh=\dfrac{21000}2=10500$ và quay lại **Slow Start**.
2. $cwnd=1$ MSS.
3. Lượng gửi là $\min(1\ MSS,\ 16800)=$ **1 MSS**.

## q-cn-exam-20181-c12

| Chặng | Giao thức | Lý do |
|---|---|---|
| (1) Máy Alice – máy chủ tên miền | **DNS** | Hỏi địa chỉ IP của gmail.com |
| (2) Máy Alice – gmail.com | **HTTP/HTTPS** | Alice dùng email qua **trình duyệt Web** |
| (3) gmail.com – yahoo.com | **SMTP** | Máy chủ thư chuyển thư cho nhau |
| (4) Máy chủ tên miền – máy Bob | **DNS** | Hỏi địa chỉ máy chủ thư của Yahoo |
| (5) yahoo.com – máy Bob | **POP hoặc IMAP** | Outlook là phần mềm thư, dùng để **lấy** thư về |

```mermaid
flowchart LR
  D1[Máy chủ tên miền]
  A[Máy Alice] <-->|1: DNS| D1
  A -->|2: HTTP/HTTPS| G[gmail.com]
  G -->|3: SMTP| Y[yahoo.com]
  Y -->|5: POP hoặc IMAP| B[Máy Bob]
  D1 <-->|4: DNS| B
```

> **Dễ nhầm:** chặng (2) sẽ là SMTP nếu Alice dùng phần mềm thư như Outlook. Đọc kỹ cách truy cập trong đề trước khi điền.

## q-cn-exam-20181-c13

**Hướng làm:** đứng tại R4, xem mỗi hàng xóm đưa tới mạng nào sau bao nhiêu chặng. *Cổng chuyển tiếp* là cổng của R4, *chặng kế tiếp* là địa chỉ của router hàng xóm ở đầu kia.

R4 có hai hàng xóm:

- R2, qua cổng E1 (24.0.0.2), địa chỉ phía R2 là **24.0.0.1**.
- R3, qua cổng E0 (34.0.0.2), địa chỉ phía R3 là **34.0.0.1**.

| Mạng đích | Đường đi | Cổng ra của R4 | Chặng kế tiếp | Chi phí |
|---|---|---|---|---|
| 1.0.0.0 /8 | R4 → R2 → R1 | E1 | 24.0.0.1 | 2 |
| hoặc | R4 → R3 → R1 | E0 | 34.0.0.1 | 2 |
| 2.2.0.0 /16 | R4 → R2 | E1 | 24.0.0.1 | 1 |
| 3.3.3.0 /25 | R4 → R3 | E0 | 34.0.0.1 | 1 |

Mạng 1 có hai đường bằng nhau, điền một trong hai là đủ.

> **Dễ nhầm:** điền chặng kế tiếp bằng địa chỉ cổng của chính R4. Chặng kế tiếp phải là địa chỉ của **router bên kia**.

## q-cn-exam-20212-c01

### a) Căn cứ phân loại

1. **Khoảng cách địa lý:** PAN, LAN, MAN, WAN.
2. **Hình trạng:** trục, sao, vòng, lưới.
3. **Kỹ thuật chuyển mạch:** chuyển mạch kênh, chuyển mạch gói.
4. **Phương tiện truyền:** có dây, không dây.
5. **Mô hình ứng dụng:** khách–chủ, ngang hàng.

### b) Ưu, nhược điểm và phạm vi ứng dụng

**Theo khoảng cách**

| Loại | Ưu điểm | Nhược điểm | Dùng cho |
|---|---|---|---|
| PAN | Rẻ, tiện, ít năng lượng | Tầm vài mét | Tai nghe, chuột, đồng hồ |
| LAN | Nhanh, trễ nhỏ, tự quản lý | Phạm vi hẹp | Nhà, phòng làm việc, tòa nhà |
| MAN | Phủ cả thành phố | Đầu tư hạ tầng lớn | Mạng đô thị, truyền hình cáp |
| WAN | Phủ quốc gia, toàn cầu | Đắt, trễ cao, thuê đường truyền | Internet, mạng liên chi nhánh |

**Theo hình trạng**

| Loại | Ưu điểm | Nhược điểm | Dùng cho |
|---|---|---|---|
| Trục | Ít dây, rẻ | Dễ đụng độ, đứt trục là hỏng cả mạng | Ethernet đời đầu |
| Sao | Dễ lắp, một máy hỏng không ảnh hưởng máy khác | Phụ thuộc thiết bị trung tâm | LAN hiện nay |
| Vòng | Lần lượt phát nên không đụng độ | Một nút hỏng ảnh hưởng cả vòng | Token Ring, FDDI |
| Lưới | Tin cậy cao nhất | $\frac{N(N-1)}2$ liên kết, rất tốn | Mạng lõi, nối các router |

**Theo chuyển mạch**

| Loại | Ưu điểm | Nhược điểm | Dùng cho |
|---|---|---|---|
| Kênh | Tài nguyên riêng, trễ ổn định | Lãng phí khi im lặng, mất thời gian thiết lập | Điện thoại cố định |
| Gói | Dùng chung nên hiệu suất cao | Trễ thay đổi, có thể mất hoặc sai thứ tự | Internet |

## q-cn-exam-20212-c02

### a) So sánh TDMA và FDMA

Hai phương pháp cùng một ý: **chia tài nguyên thành phần cố định**, mỗi nút một phần nên không bao giờ đụng độ. Chỉ khác cách cắt.

```svg
<svg viewBox="0 0 560 210" width="560" height="210"><g><text x="110" y="16" text-anchor="middle">TDMA: chia theo thời gian</text><text x="410" y="16" text-anchor="middle">FDMA: chia theo tần số</text><path class="l" d="M40 30V180H230M330 30V180H520"/><text x="20" y="36">f</text><text x="222" y="198">t</text><text x="310" y="36">f</text><text x="512" y="198">t</text></g><g><rect class="on" x="44" y="40" width="40" height="138"/><rect class="ok" x="88" y="40" width="40" height="138"/><rect class="dim" x="132" y="40" width="40" height="138"/><rect class="on" x="176" y="40" width="40" height="138"/><text x="64" y="112" text-anchor="middle">A</text><text x="108" y="112" text-anchor="middle">B</text><text x="152" y="112" text-anchor="middle">C</text><text x="196" y="112" text-anchor="middle">A</text><rect class="on" x="334" y="40" width="176" height="40"/><rect class="ok" x="334" y="88" width="176" height="40"/><rect class="dim" x="334" y="136" width="176" height="40"/><text x="422" y="65" text-anchor="middle">A</text><text x="422" y="113" text-anchor="middle">B</text><text x="422" y="161" text-anchor="middle">C</text></g></svg>
```

| | TDMA | FDMA |
|---|---|---|
| Mỗi nút được | Toàn bộ băng tần, trong khe thời gian của mình | Một dải tần, suốt thời gian |
| Cần thêm | Đồng bộ thời gian giữa các nút | Dải tần bảo vệ giữa các kênh |
| Nhược điểm chung | Nút không có dữ liệu thì khe bỏ trống | Nút không có dữ liệu thì dải tần bỏ trống |

### b) Cáp đồng dùng CSMA/CD, không dây dùng CSMA/CA

- **Cáp đồng:** nút vừa phát vừa nghe được. Tín hiệu trên dây khác với tín hiệu mình phát là biết có đụng độ, dừng ngay, chỉ mất một đoạn ngắn. Phát hiện rẻ nên dùng **CD**.
- **Không dây:** không phát hiện đụng độ đáng tin được vì hai lý do.
  1. Tín hiệu mình phát mạnh hơn rất nhiều so với tín hiệu thu, lấn át hết.
  2. **Nút ẩn:** A và C cùng gửi cho B nhưng ở ngoài tầm nhau, không ai nghe thấy ai.

  Vì vậy phải **tránh trước** (CA): chờ thêm một khoảng, back-off ngẫu nhiên, đặt chỗ bằng RTS/CTS và xác nhận bằng ACK.

### c) Slotted ALOHA hiệu suất cao hơn ALOHA

Gọi $T$ là thời gian phát một khung.

- **ALOHA:** khung của tôi hỏng nếu có khung khác bắt đầu trong khoảng từ $T$ trước đến $T$ sau. Vùng nguy hiểm dài $2T$, hiệu suất tối đa $\dfrac1{2e}\approx18\%$.
- **Slotted ALOHA:** chỉ được phát ở đầu khe, nên hai khung hoặc trùng hẳn hoặc không chạm nhau. Vùng nguy hiểm còn $T$, hiệu suất tối đa $\dfrac1e\approx37\%$.

Vùng nguy hiểm giảm một nửa nên hiệu suất tối đa tăng gấp đôi. Đổi lại, các nút phải đồng bộ thời gian.

## q-cn-exam-20212-c03

**Cách đọc đồ thị cwnd**

| Hình dạng | Ý nghĩa |
|---|---|
| Từ 1 tăng gấp đôi: 1, 2, 4, 8, 16 | **Slow Start** |
| Tăng đều 1 mỗi lượt | **Tránh tắc nghẽn** |
| Rơi thẳng về 1 | **Time-out** ở lượt ngay trước |
| Giảm còn một nửa | **3 ACK trùng** ở lượt ngay trước |

Ghi các điểm đọc được:

| Lượt | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cwnd | 31 | 32 | 33 | 34 | **1** | 2 | 4 | 8 | 16 | 17 | 18 | 19 | 20 | **10** | 11 | 12 | 13 | **1** | 2 | 4 |

### a) Slow Start bắt đầu

Tại **lượt 10** và **lượt 23**, khi cwnd = 1 rồi tăng gấp đôi.

### b) Tránh tắc nghẽn

Các đoạn tăng đều 1: **lượt 6–9**, **14–18** và **19–22**.

Đoạn 14–18 hợp lý vì time-out ở lượt 9 đặt $ssthresh=34/2=17$, nên cwnd ngừng gấp đôi khi tới quanh ngưỡng này.

### c) Time-out

Tại **lượt 9** và **lượt 22**, vì lượt kế tiếp cwnd rơi về 1. Ở lượt 18 cwnd chỉ giảm từ 20 xuống 10 nên đó là 3 ACK trùng, không phải time-out.

## q-cn-exam-20212-c04

| Tiêu chí | TCP | UDP |
|---|---|---|
| Kết nối | Bắt tay 3 bước trước khi gửi | Không, gửi ngay |
| Độ tin cậy | Đánh số, ACK, phát lại gói mất | Không đảm bảo |
| Thứ tự | Đúng thứ tự | Có thể đảo lộn |
| Kiểm soát luồng, tắc nghẽn | Có | Không |
| Tiêu đề | 20 đến 60 byte | 8 byte |
| Kiểu truyền | Dòng byte, một–một | Từng gói rời, hỗ trợ quảng bá và đa hướng |

**TCP**

- Ưu điểm: dữ liệu tới đủ, đúng, theo thứ tự; tự điều chỉnh tốc độ nên không làm nghẽn mạng.
- Nhược điểm: tốn thời gian thiết lập, tiêu đề lớn, một gói mất làm cả dòng phải chờ.
- Dùng cho Web, thư điện tử, truyền tệp.

**UDP**

- Ưu điểm: nhanh, đơn giản, ít phụ phí, ứng dụng tự quyết khi nào gửi.
- Nhược điểm: gói mất không ai báo, ứng dụng phải tự xử lý nếu cần.
- Dùng cho DNS, DHCP, gọi thoại, video trực tiếp, trò chơi.

> **Cách chọn:** sai một byte là hỏng thì dùng TCP. Đến muộn là vô dụng thì dùng UDP.

## q-cn-exam-20212-c05

```mermaid
flowchart LR
    I1["Cổng vào 1<br/>nhận khung, kiểm tra"] --> L["Tra bảng<br/>chuyển tiếp"] --> Q1["Hàng đợi vào 1"]
    I2["Cổng vào 2"] --> Q2["Hàng đợi vào 2"]
    I3["Cổng vào 3"] --> Q3["Hàng đợi vào 3"]
    Q1 ==> X{{"Kết cấu chuyển mạch 3 × 3"}}
    Q2 --> X
    Q3 --> X
    X --> O1["Cổng ra 1"]
    X --> O2["Cổng ra 2"]
    X ==> O3["Cổng ra 3<br/>đóng khung, phát"]
```

1. **Nhận:** cổng vào 1 thu tín hiệu, khôi phục khung, kiểm tra lỗi, bóc tiêu đề tầng liên kết để lấy gói IP.
2. **Kiểm tra gói IP:** kiểm tra checksum tiêu đề, giảm TTL đi 1. Nếu TTL về 0 thì hủy gói và gửi ICMP về nguồn.
3. **Tra bảng chuyển tiếp:** so địa chỉ đích theo quy tắc khớp tiền tố dài nhất, kết quả là cổng ra 3.
4. **Xếp hàng ở đầu vào:** router loại này đặt bộ đệm ở cổng vào. Gói chờ trong hàng đợi 1 tới khi bộ lập lịch cho phép.
5. **Chuyển mạch:** gói đi qua kết cấu chuyển mạch sang cổng ra 3.
6. **Phát:** phân mảnh nếu gói lớn hơn MTU, đóng khung mới với địa chỉ MAC của chặng kế tiếp, phát lên đường truyền.

**Nhược điểm của bộ đệm đầu vào:** nếu gói đứng đầu hàng phải chờ cổng 3 thì các gói sau nó cũng phải chờ, dù cổng ra của chúng đang rỗi. Hiện tượng này gọi là **nghẽn đầu hàng** (HOL blocking).

## q-cn-exam-20212-c06

**Công thức Stop-and-Wait:** hiệu suất là phần thời gian thực sự dùng để phát dữ liệu trong một chu kỳ.

$$\eta=\frac{T_{data}}{T_{data}+T_{ACK}+2T_{trễ}}$$

**Dữ kiện:** $R=4$ kbps $=4$ bit/ms, trễ một chiều 20 ms, ACK 1 byte.

1. Phát một gói $n$ byte: $T_{data}=\dfrac{8n}4=2n$ ms.
2. Phát ACK: $T_{ACK}=\dfrac84=2$ ms.
3. Trễ đi và về: $2\cdot20=40$ ms.
4. Điều kiện: $\dfrac{2n}{2n+2+40}\ge0{,}5$.
5. Giải: $2n\ge n+21\Rightarrow n\ge21$.

Vậy gói phải dài **ít nhất 21 byte**.

**Kiểm tra:** $n=21$: $\dfrac{42}{42+42}=50\%$, đúng.

> **Dễ nhầm:** đề này cho **trễ một chiều** 20 ms. Nếu đề cho **RTT** 20 ms thì mẫu số chỉ cộng 20, kết quả là 11 byte.

> **Mẹo nhanh:** muốn hiệu suất từ 50% thì $T_{data}$ phải bằng ít nhất tổng thời gian chết $T_{ACK}+RTT$.

## q-cn-exam-20212-c07

Đi theo thứ tự các tầng OSI từ trên xuống:

| Tầng OSI | Giao thức | Dùng để |
|---|---|---|
| 7. Ứng dụng | **DNS**, **HTTP/HTTPS** | Đổi tên miền ra IP, rồi xin trang web |
| 6. Trình diễn, 5. Phiên | **TLS** nếu là HTTPS | Mã hóa, quản lý phiên bảo mật |
| 4. Giao vận | **UDP** cho DNS, **TCP** cho HTTP | Đưa dữ liệu tới đúng tiến trình |
| 3. Mạng | **IP**, ICMP khi có lỗi | Đưa gói qua các router |
| 2. Liên kết dữ liệu | **Ethernet** hoặc **Wi-Fi**, kèm **ARP** | Đưa khung tới router đầu tiên, ARP tìm MAC của nó |
| 1. Vật lý | 1000BASE-T, sóng vô tuyến | Truyền bit |

**Thứ tự diễn ra theo thời gian:** ARP tìm MAC của router → DNS qua UDP tìm IP → TCP bắt tay 3 bước → TLS nếu có → gửi HTTP GET → nhận trang.

## q-cn-exam-20212-c08

**Nguyên lý:** tầng trên giao gói của mình xuống. Tầng dưới coi cả gói đó là dữ liệu, không nhìn vào bên trong, rồi thêm thông tin điều khiển của mình.

$$PDU(N)=PCI(N)+SDU(N),\qquad SDU(N)=PDU(N+1)$$

```svg
<svg viewBox="0 0 640 190" width="640" height="190"><text x="0" y="40">Tầng 3 (IP)</text><rect class="on" x="230" y="18" width="260" height="36"/><text x="360" y="41" text-anchor="middle">Gói tin IP = PDU(3)</text><path class="l" d="M230 58V96M490 58V96"/><text x="0" y="124">Tầng 2 (802.3)</text><rect class="ok" x="110" y="100" width="120" height="40"/><text x="170" y="125" text-anchor="middle">MAC, Type</text><rect class="on" x="230" y="100" width="260" height="40"/><text x="360" y="125" text-anchor="middle">Data = SDU(2)</text><rect class="ok" x="490" y="100" width="80" height="40"/><text x="530" y="125" text-anchor="middle">FCS</text><path class="l" d="M110 152V160H570V152"/><text x="340" y="180" text-anchor="middle">Cả khung = PDU(2)</text></svg>
```

| Khái niệm OSI | Trong khung Ethernet |
|---|---|
| PDU(3) | Gói tin IP, nằm trọn trong trường **Data** |
| SDU(2) | Cũng là trường **Data**, dài 46 đến 1500 byte |
| PCI(2) | **Địa chỉ MAC đích, MAC nguồn, Length/Type** ở đầu và **FCS** ở đuôi |
| PDU(2) | **Toàn bộ khung** Ethernet |

> **Mẹo nhớ:** cùng một cục dữ liệu, nhìn từ tầng 3 gọi là PDU(3), nhìn từ tầng 2 gọi là SDU(2).

## q-cn-exam-20212-c09

**Giống nhau**

- Cùng phân tầng, tầng dưới phục vụ tầng ngay trên.
- Đều có tầng ứng dụng, giao vận, mạng với chức năng tương đương.
- Đều dựa trên chuyển mạch gói.

**Khác nhau**

| | OSI | TCP/IP |
|---|---|---|
| Số tầng | 7 | 4, có tài liệu tách thành 5 |
| Ra đời | Mô hình có trước, giao thức làm sau | Giao thức có trước, mô hình mô tả lại |
| Vai trò | Mô hình **tham chiếu**, dùng để học và thiết kế | Mô hình **thực tế** của Internet |
| Dịch vụ, giao diện, giao thức | Phân biệt rất rõ | Không tách bạch |

**Ánh xạ tầng**

| OSI | TCP/IP |
|---|---|
| Ứng dụng, Trình diễn, Phiên | Ứng dụng |
| Giao vận | Giao vận |
| Mạng | Mạng |
| Liên kết dữ liệu, Vật lý | Truy nhập mạng |

## q-cn-exam-20212-c10

### a) Số địa chỉ máy trạm của /26

1. Số bit máy: $32-26=6$.
2. Số địa chỉ: $2^6=64$.
3. Trừ địa chỉ mạng .128 và địa chỉ quảng bá .191: $64-2=$ **62 máy**.

### b) Kích thước ba mảnh

Offset đếm theo **đơn vị 8 byte**, nên đổi ra byte trước:

| Mảnh | Offset | Bắt đầu tại byte | Kích thước |
|---|---|---|---|
| 1 | 0 | 0 | $552-0=$ **552** |
| 2 | 69 | $69\cdot8=552$ | $1104-552=$ **552** |
| 3 | 138 | $138\cdot8=1104$ | $1200-1104=$ **96** |

**Kiểm tra:** $552+552+96=1200$, đúng.

## q-cn-exam-ck-tuluan-20241-1

**Quy trình của router:** giảm TTL → so địa chỉ **đích** với từng dòng → chọn dòng khớp có tiền tố **dài nhất** → không dòng nào khớp thì hủy và báo ICMP.

Đổi mỗi dòng thành khoảng địa chỉ cho dễ so:

| Mạng đích | Khoảng của byte thứ ba | Cổng |
|---|---|---|
| 150.28.204.0 /22 | 204 đến 207 | E1 |
| 124.85.16.0 /21 | 16 đến 23 | E2 |
| 124.85.22.0 /23 | 22 đến 23 | E3 |

Cách tính độ dài khối: /22 là $2^{24-22}=4$ giá trị, /21 là 8, /23 là 2.

### a) Đích 124.85.20.16, TTL = 20

1. Byte thứ ba là 20: thuộc 16–23, không thuộc 22–23. Chỉ khớp dòng E2.
2. Giảm TTL: $20-1=19$, vẫn lớn hơn 0.
3. **Chuyển tiếp ra cổng E2 với TTL = 19.**

### b) Đích 150.28.196.10, TTL = 30

1. Byte thứ ba là 196: không thuộc 204–207. Hai dòng còn lại khác hai byte đầu.
2. Không dòng nào khớp và bảng không có tuyến mặc định 0.0.0.0/0.
3. **Hủy gói tin và gửi ICMP Destination Unreachable** về nguồn 124.85.22.26.

> **Bẫy của đề:** địa chỉ nguồn 124.85.22.26 khớp dòng E3 và nguồn 150.28.204.12 khớp E1. Router chuyển theo địa chỉ **đích**, địa chỉ nguồn chỉ để gửi thông báo lỗi.

## q-cn-exam-ck-tuluan-20241-2

**Dữ kiện:** $R=10^8$ bps, $L=500$ KB, $F=2$ KB, $RTT=4$ ms, $W=10$, bỏ qua thời gian phát ACK.

1. Số khung: $\dfrac{500}2=250$.
2. Thời gian phát một khung: $t_F=\dfrac{2000\cdot8}{10^8}=0{,}16$ ms.
3. Cửa sổ có đủ lớn để phát liên tục không? Phát 10 khung mất $1{,}6$ ms, trong khi ACK đầu tiên về lúc $t_F+RTT=4{,}16$ ms. Vì $1{,}6<4{,}16$, bên gửi **phải dừng chờ**.
4. Vậy cứ mỗi 4,16 ms gửi được 10 khung. Số lượt: $\dfrac{250}{10}=25$.
5. 24 lượt đầu, mỗi lượt trọn chu kỳ: $24\cdot4{,}16=99{,}84$ ms.
6. Lượt cuối: phát nốt 10 khung rồi chờ ACK cuối: $10\cdot0{,}16+4=5{,}6$ ms.

$$T=99{,}84+5{,}6=105{,}44\text{ ms}$$

```mermaid
sequenceDiagram
    participant A
    participant B
    A->>B: khung 1 đến 10, phát trong 1,6 ms
    Note over A: hết cửa sổ, đứng chờ
    B->>A: ACK khung 1 về lúc 4,16 ms
    A->>B: khung 11 đến 20
    Note over A,B: lặp lại 25 lượt
```

> **Dễ nhầm:** lấy $25\cdot4{,}16=104$ ms. Lượt cuối phải chờ ACK của khung **thứ 10** chứ không phải khung đầu, nên dài hơn 4,16 ms.

## q-cn-exam-ck-tuluan-20232-1

**Ý tưởng Dijkstra:** mỗi bước chốt nút có khoảng cách nhỏ nhất, rồi thử xem đi qua nút đó có gần hơn cho các nút còn lại không.

Mỗi ô ghi *khoảng cách, nút trước*. Ô in đậm là nút được chốt ở bước đó.

| Bước | Tập đã chốt | B | C | D | E |
|---|---|---|---|---|---|
| 0 | A | 2, A | ∞ | ∞ | **1, A** |
| 1 | A, E | **2, A** | 7, E | 3, E | |
| 2 | A, E, B | | 7, E | **3, E** | |
| 3 | A, E, B, D | | **4, D** | | |
| 4 | A, E, B, D, C | | | | |

Diễn giải các phép cập nhật:

- Chốt E: tới D là $1+2=3$, tới C là $1+6=7$, tới B là $1+7=8$, không tốt hơn 2.
- Chốt B: tới C là $2+8=10$, không tốt hơn 7.
- Chốt D: tới C là $3+1=4$, tốt hơn 7 nên cập nhật.

Lần ngược cột "nút trước" để có cây đường đi:

```mermaid
flowchart LR
    A((A)) -- 2 --> B((B))
    A -- 1 --> E((E))
    E -- 2 --> D((D))
    D -- 1 --> C((C))
```

| Đích | Đường đi | Chi phí |
|---|---|---|
| B | A → B | 2 |
| E | A → E | 1 |
| D | A → E → D | 3 |
| C | A → E → D → C | 4 |

## q-cn-exam-ck-tuluan-20232-2

**Hướng làm:** tính thời gian trung bình cho **một** gói rồi nhân số gói.

1. Số gói: $\dfrac{10^7}{1000}=10^4$ gói.
2. Phát một gói: $\dfrac{1000\cdot8}{10^8}=0{,}08$ ms.
3. Một lần gửi **thành công**: phát, lan truyền đi, ACK lan truyền về: $0{,}08+1+1=2{,}08$ ms.
4. Một lần **mất gói**: chờ hết time-out, tốn 3 ms.
5. Số lần mất trung bình của mỗi gói, với xác suất mất $p=0{,}2$:

$$\frac p{1-p}=\frac{0{,}2}{0{,}8}=0{,}25$$

6. Thời gian trung bình một gói: $0{,}25\cdot3+2{,}08=2{,}83$ ms.
7. Tổng: $10^4\cdot2{,}83=28300$ ms $\approx$ **28,3 s**.

**Vì sao là $p/(1-p)$:** trung bình phải gửi $\dfrac1{1-p}=1{,}25$ lần mới thành công một lần, trong đó 1 lần thành công và 0,25 lần hỏng.

**Giả thiết đã dùng:** đồng hồ time-out tính từ lúc bắt đầu gửi và chỉ gói dữ liệu bị mất, ACK không mất.

## q-cn-exam-ck20221-41cce9

| Mô tả | Kỹ thuật | Dấu hiệu nhận ra |
|---|---|---|
| (1) Gửi nhiều gói không cần chờ báo nhận | **Sliding windows** | "nhiều gói" |
| (2) Gửi một gói rồi chờ | **Stop-and-wait** | "một gói", "phải chờ" |
| (3) Chỉ gửi lại gói bị lỗi | **Selective Reject** | "đúng gói bị lỗi" |
| (4) Gửi lại cả gói không lỗi | **Go-back-N** | "một số gói gồm cả gói không lỗi" |

Go-back-N quay lại gói lỗi rồi gửi lại **từ đó trở đi**, vì bên nhận bỏ mọi gói đến sau gói lỗi. Selective Reject cần bên nhận có bộ đệm để giữ các gói đến sớm.

## q-cn-exam-ck20221-f54a19

| Thứ tự | Tầng | Việc chính |
|---|---|---|
| 1 | Vật lý | Truyền bit |
| 2 | Liên kết dữ liệu | Truyền khung giữa hai nút kề nhau |
| 3 | Mạng (liên mạng) | Tìm đường, chuyển gói giữa các mạng |
| 4 | Giao vận | Truyền dữ liệu giữa hai tiến trình |
| 5 | Phiên | Mở, đồng bộ, đóng phiên |
| 6 | Trình diễn | Mã hóa, nén, đổi định dạng |
| 7 | Ứng dụng | Phục vụ người dùng |

> **Mẹo nhớ:** "Vật – Liên – Mạng – Giao – Phiên – Trình – Ứng", từ dưới lên.

## q-cn-exam-ck20221-p6a

1. Chia thành các khối 4 bit: 1010, 0011, 0111.
2. Cộng nhị phân:

$$1010+0011=1101,\qquad 1101+0111=1\,0100$$

3. Bit nhớ tràn ra ngoài 4 bit thì **cộng quay vòng**: $0100+1=0101$.
4. **Đảo bit** (bù 1): $0101\to1010$.

Checksum là **1010**.

**Kiểm tra như bên nhận:** cộng cả checksum: $0101+1010=1111$, toàn bit 1 nghĩa là không lỗi.

> **Dễ nhầm:** quên cộng bit nhớ quay vòng, hoặc quên đảo bit ở bước cuối.

## q-cn-exam-ck20221-2d2bcf

1. So $cwnd$ với ngưỡng: $14000>11200$, đang **tránh tắc nghẽn**.
2. Nhận ACK thành công cho cả lượt, tăng 1 MSS: $cwnd=14000+1400=15400$.
3. Lượng gửi: $\min(15400,\ 65535)=$ **15400 byte**.

**Bảng quyết định dùng cho mọi câu dạng này**

| Sự kiện | $cwnd<ssthresh$ | $cwnd\ge ssthresh$ |
|---|---|---|
| ACK thành công cả lượt | gấp đôi | cộng 1 MSS |
| 3 ACK trùng | còn một nửa | còn một nửa |
| Time-out | về 1 MSS | về 1 MSS |

Sau đó luôn lấy min với Receive Window.

## q-cn-exam-ck20221-4539ba

1. Cần $109+2=111$ địa chỉ, tính cả địa chỉ mạng và quảng bá.
2. Tìm số bit máy nhỏ nhất: $2^6=64<111\le2^7=128$, cần **7 bit**.
3. Tiền tố: $32-7=25$.
4. /25 đổi ra thập phân: byte cuối là $1000\,0000=128$, mặt nạ **255.255.255.128**.

**Bảng tra nhanh byte cuối của mặt nạ**

| Tiền tố | /24 | /25 | /26 | /27 | /28 | /29 | /30 |
|---|---|---|---|---|---|---|---|
| Byte cuối | 0 | 128 | 192 | 224 | 240 | 248 | 252 |
| Số máy | 254 | 126 | 62 | 30 | 14 | 6 | 2 |

## q-cn-exam-ck20221-fedc

DNS dùng cổng **53**, thường chạy trên UDP. Khi câu trả lời quá lớn hoặc khi hai máy chủ đồng bộ dữ liệu vùng thì dùng TCP cổng 53.

**Các cổng hay hỏi**

| Dịch vụ | FTP | SSH | Telnet | SMTP | DNS | DHCP | HTTP | POP3 | IMAP | HTTPS |
|---|---|---|---|---|---|---|---|---|---|---|
| Cổng | 20, 21 | 22 | 23 | 25 | 53 | 67, 68 | 80 | 110 | 143 | 443 |

## q-cn-exam-ck20221-99db3d

1. /26: còn $32-26=6$ bit máy, mỗi khối $2^6=64$ địa chỉ.
2. Khối của mạng này: .0 đến .63.
3. Địa chỉ cuối khối là quảng bá: **208.139.245.63**.

**Kiểm tra nhị phân:** byte cuối $00|111111=63$, toàn bộ bit máy bằng 1.

## q-cn-exam-ck20221-e582df

1. Đổi mặt nạ ra tiền tố: 255.255.255.192, byte cuối $192=1100\,0000$ có 2 bit 1, nên là $24+2=26$.
2. Số bit mượn làm mạng con: $26-16=10$.
3. Số mạng con: $2^{10}=$ **1024**.

> **Dễ nhầm:** lấy số bit **máy** còn lại ($32-26=6$) để tính. Đó là số địa chỉ mỗi mạng, không phải số mạng con.

## q-cn-exam-ck20221-59403f

1. Mỗi mảnh cũng cần tiêu đề IP 20 byte, nên dữ liệu tối đa: $968-20=948$ byte.
2. Offset tính theo đơn vị 8 byte, nên dữ liệu mỗi mảnh trừ mảnh cuối phải **chia hết cho 8**: $\lfloor948/8\rfloor\cdot8=944$ byte.
3. Số mảnh đầy: $\lfloor4723/944\rfloor=5$, chở $5\cdot944=4720$ byte.
4. Mảnh cuối: $4723-4720=$ **3 byte**.

| Mảnh | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Dữ liệu | 944 | 944 | 944 | 944 | 944 | 3 |
| Offset | 0 | 118 | 236 | 354 | 472 | 590 |
| MF | 1 | 1 | 1 | 1 | 1 | 0 |

> **Dễ nhầm:** dùng 948 thay cho 944 sẽ ra mảnh cuối 931 byte, sai.

## q-cn-exam-ck20222-6ab310

1. /27: 5 bit máy, mỗi khối $2^5=32$ địa chỉ.
2. Khối đầu: .0 đến .31.
3. Địa chỉ cuối khối là quảng bá: **199.99.94.31**.

> **Dễ nhầm:** trả lời .32. Khối có 32 địa chỉ nhưng đếm từ 0 nên địa chỉ cuối là 31, còn .32 đã là địa chỉ mạng của khối sau.

## q-cn-exam-ck20222-a55ad8

Đề cho **kích thước cả gói** 5246 byte, không phải payload, nên phải trừ tiêu đề trước.

1. Dữ liệu thật: $5246-20=5226$ byte.
2. Dữ liệu tối đa mỗi mảnh: $1192-20=1172$, làm tròn xuống bội của 8: $\lfloor1172/8\rfloor\cdot8=1168$ byte.
3. Số mảnh đầy: $\lfloor5226/1168\rfloor=4$, chở $4672$ byte.
4. Mảnh cuối: $5226-4672=$ **554 byte**.

> **Dễ nhầm:** đọc kỹ chữ *packet size* và *payload size*. Bỏ qua bước 1 sẽ ra 574.

## q-cn-exam-ck20222-p11a

1. Chia khối 4 bit: 0110, 1010, 0101.
2. Cộng: $0110+1010=1\,0000$, rồi $1\,0000+0101=1\,0101$.
3. Cộng quay vòng bit nhớ: $0101+1=0110$.
4. Đảo bit: $0110\to$ **1001**.

**Kiểm tra:** $0110+1001=1111$, đúng.

## q-cn-exam-ck20222-db1

1. 255.255.255.0 là /24, mạng gốc là /16.
2. Số bit mượn: $24-16=8$.
3. Số mạng con: $2^8=$ **256**.

Mỗi mạng con có $2^8-2=254$ máy.

## q-cn-exam-ck20222-7adc2b

1. Cần $103+2=105$ địa chỉ.
2. $2^6=64<105\le2^7=128$, cần 7 bit máy.
3. Tiền tố $32-7=25$, mặt nạ **255.255.255.128**.

Mạng này chứa được 126 máy, dư 23. Dùng /26 chỉ có 62 máy, không đủ.

## q-cn-exam-ck20231-tl1

### Phần 1: Bảng định tuyến của R2

Đứng tại R2, có hai hàng xóm:

- R1 qua cổng **e2**, địa chỉ phía R1 là **120.0.0.1**.
- R3 qua cổng **e1**, địa chỉ phía R3 là **230.0.0.2**.

| Mạng đích | Chặng kế tiếp | Cổng ra | Số chặng |
|---|---|---|---|
| 12.1.1.0 /24 | nối trực tiếp | e0 | 0 |
| 11.2.32.0 /22 | 120.0.0.1 (R1) | e2 | 1 |
| 14.32.0.0 /11 | 230.0.0.2 (R3) | e1 | 1 |
| 14.16.0.0 /12 | 230.0.0.2 (R3) | e1 | 1 |

Mỗi mạng đi thẳng qua hàng xóm chỉ mất 1 chặng, đi vòng mất 2, nên chọn đường thẳng.

### Phần 2: Gói có đích 14.40.0.1, TTL = 10

1. Đổi hai mạng ứng viên thành khoảng theo byte thứ hai:
   - 14.32.0.0 /11: còn $16-11=5$ bit, khối $32$, từ **32 đến 63**.
   - 14.16.0.0 /12: còn 4 bit, khối $16$, từ 16 đến 31.
2. Byte thứ hai của đích là 40, thuộc 32–63. Khớp dòng 14.32.0.0 /11.
3. Giảm TTL: $10-1=9>0$, gói còn sống.
4. **Chuyển tiếp qua cổng e1 tới chặng kế tiếp 230.0.0.2, TTL = 9.**

## q-cn-exam-ck20231-tl2

$$\eta=\frac{T_{data}}{T_{data}+T_{ACK}+RTT}\ge0{,}5$$

**Dữ kiện:** $R=4$ kbps $=4$ bit/ms, $RTT=20$ ms, ACK 1 byte.

1. $T_{data}=\dfrac{8N}4=2N$ ms.
2. $T_{ACK}=\dfrac84=2$ ms.
3. Hiệu suất từ 50% khi $T_{data}\ge T_{ACK}+RTT$, tức $2N\ge2+20=22$.
4. $N\ge$ **11 byte**.

**Kiểm tra:** $\dfrac{22}{22+2+20}=50\%$, đúng.

> **Dễ nhầm:** đề cho sẵn RTT, là trễ **hai chiều**. Không nhân đôi thêm lần nữa. Đề năm 20212 cho trễ một chiều nên đáp án là 21.

## q-cn-exam-ck20241-7c

1. Số gói: $\dfrac{10000}{1000}=10$.
2. Phát một gói: $\dfrac{1000\cdot8}{10^6}=0{,}008$ s $=8$ ms.
3. Stop-and-wait: mỗi gói mất thời gian phát cộng một RTT chờ ACK: $8+100=108$ ms.
4. Tổng: $10\cdot108=$ **1080 ms**.

**Nhận xét:** hiệu suất chỉ $\dfrac8{108}\approx7{,}4\%$. Đó là lý do người ta dùng cửa sổ trượt.

## q-cn-exam-ck20241-11f

Mã Manchester dùng **2 mức**: +V và −V. Mỗi bit có đúng một lần chuyển giữa hai mức ở giữa bit.

| Mã | Số mức |
|---|---|
| NRZ-L, NRZ-I, Manchester, Manchester vi sai | 2: +V, −V |
| Bipolar AMI, MLT-3 | 3: +V, 0, −V |

## q-cn-exam-ck20241-12b

**Quy tắc phân biệt:** switch làm việc ở **tầng 2** với địa chỉ MAC, trong một mạng. Router làm việc ở **tầng 3** với địa chỉ IP, giữa các mạng.

| Đặc điểm | Thiết bị | Từ khóa |
|---|---|---|
| (1) Đích trong cùng mạng | Switch | cùng mạng |
| (2) Đích ở mạng khác | Router | mạng khác |
| (3) Theo địa chỉ IP | Router | IP |
| (4) Bảng lập bằng tự học | Switch | tự học |
| (5) Theo địa chỉ MAC đích | Switch | MAC |
| (6) Bảng lập bằng định tuyến | Router | định tuyến |

## q-cn-exam-ck20241-17f

IPv6 dài **128 bit**, viết thành 8 nhóm, mỗi nhóm 4 chữ số hệ 16. Ví dụ `2001:0db8:0000:0000:0000:0000:0000:0001`, viết gọn là `2001:db8::1`.

| Địa chỉ | Kích thước |
|---|---|
| Cổng | 16 bit |
| IPv4 | 32 bit |
| MAC | 48 bit |
| IPv6 | 128 bit |

## q-cn-exam-dapan2-c01

### a) Phân lớp

Byte đầu 192 thuộc 192–223, nên là **lớp C**.

### b) Địa chỉ mạng

1. /27: khối $2^5=32$ địa chỉ, bắt đầu tại 0, 32, 64, **96**, 128…
2. 97 thuộc khối 96–127, địa chỉ mạng **192.168.1.96 /27**.

### c) Địa chỉ gán cho PC

- Loại .96 (địa chỉ mạng), .97 (cổng E0), .127 (quảng bá).
- Còn **192.168.1.98 đến 192.168.1.126**. Ví dụ PC1 .98, PC2 .99, PC3 .100, mặt nạ 255.255.255.224.

## q-cn-exam-dapan2-c02

Switch **học theo địa chỉ nguồn**, **chuyển theo địa chỉ đích**.

### Gói tin 1: nguồn bb…22, đích ee…55

- Học: bb…22 đã có ở Fa0/1, chỉ làm mới thời gian sống.
- Chuyển: ee…55 chưa có trong bảng, gửi ra **mọi cổng trừ cổng nhận**.

### Gói tin 2: nguồn dd…44, đích cc…33

- Học: dd…44 chưa có, thêm dòng dd…44 với cổng vừa nhận.
- Chuyển: cc…33 có trong bảng, gửi ra **Fa0/1**.

**Mở rộng:** nếu gói 2 đi vào chính cổng Fa0/1 thì đích nằm cùng phía với nguồn, switch sẽ **bỏ** khung, không chuyển lại ra cổng đó.

## q-cn-exam-dapan2-c04

```song
bit | 0 1 0 0 1 1 1 0
Manchester
Manchester vi sai (trước cao)
Manchester vi sai (trước thấp)
```

**Manchester:** ở giữa bit, 0 đi xuống, 1 đi lên.

**Manchester vi sai:** giữa bit luôn đổi mức. Ở đầu bit:

- Bit 0 có đổi mức.
- Bit 1 không đổi mức.

Dò lại bit 5, 6, 7 đều là 1: tại các vạch đầu của ba bit này không có nét đứng, đúng quy tắc.

## q-cn-exam-dapan2-c07

SEQ là byte đầu tiên trong gói, ACK là byte tiếp theo đang chờ. ACK bên này gửi chính là SEQ gói kế tiếp của bên kia.

### a) Tìm x, y, z

1. Gói 1 của B có ACK = 2800: B chờ byte 2800 của A. Gói 2 của A có $y=2800$.
2. Gói 3 của B có SEQ = 5800, là byte A đang chờ khi gửi gói 2, vậy $x=5800$.
3. Gói 4 của A có SEQ = 7700, là byte B đang chờ khi gửi gói 3, vậy $z=7700$.

```mermaid
sequenceDiagram
  participant A
  participant B
  B->>A: ACK = 2800, SEQ = 3700
  A->>B: ACK = 5800, SEQ = 2800
  B->>A: ACK = 7700, SEQ = 5800
  A->>B: ACK = 5800, SEQ = 7700
```

### b) Dữ liệu trao đổi thành công

| Gói | Chiều | Từ byte | Được báo nhận tới | Số byte |
|---|---|---|---|---|
| 1 | B → A | 3700 | 5800 | 2100 |
| 2 | A → B | 2800 | 7700 | 4900 |
| 3 | B → A | 5800 | 5800 | 0 |
| 4 | A → B | 7700 | chưa thấy | không tính |

Tổng: $2100+4900+0=$ **7000 byte**.

## q-cn-exam-dapan2-c10

Lượng gửi tối đa $=\min(cwnd,\ rwnd)$, với $rwnd=21000$.

### a) Nhận ACK thành công

1. $cwnd=28000>ssthresh=21000$: tránh tắc nghẽn, $cwnd=28000+MSS$.
2. $\min(28000+MSS,\ 21000)=$ **21000 byte**. Bên nhận là phía giới hạn.

### b) Time-out

1. $ssthresh=\dfrac{28000}2=14000$, $cwnd=1$ MSS, quay lại Slow Start.
2. Gửi tối đa **1 MSS**.

## q-cn-exam-dapan2-c11

Đứng tại R1. Hàng xóm: R2 ở đầu kia của E2, địa chỉ **12.0.0.2**; R3 ở đầu kia của E1, địa chỉ **13.0.0.2**.

| Mạng đích | Cổng ra của R1 | Chặng kế tiếp | Chi phí |
|---|---|---|---|
| 1.0.0.0 /8 | E0 (1.0.0.1) | nối trực tiếp | 0 |
| 2.2.0.0 /16 | E2 (12.0.0.1) | 12.0.0.2 | 1 |
| 3.3.3.0 /25 | E1 (13.0.0.1) | 13.0.0.2 | 1 |

Đi tới mạng 2 vòng qua R3 mất 2 chặng, nên chọn đường thẳng qua R2. Mạng 3 tương tự.

> **Lưu ý:** mạng nối trực tiếp không có chặng kế tiếp và chi phí bằng 0.

## q-cn-exam-de1-final-c08

| | Link-state | Distance-vector |
|---|---|---|
| Biết gì về mạng | **Toàn bộ** sơ đồ và chi phí các liên kết | Chỉ biết **hàng xóm** và bảng của họ |
| Trao đổi | Trạng thái liên kết của mình, gửi cho **mọi** router | Cả bảng định tuyến, chỉ gửi cho **hàng xóm** |
| Cách tính | Mỗi router tự tính tập trung | Tính phân tán, cập nhật dần |
| Thuật toán | **Dijkstra** | **Bellman-Ford** |
| Hội tụ | Nhanh | Chậm, có thể đếm tới vô cùng |
| Giao thức | OSPF | RIP |

Đề chỉ hỏi 2 điểm. Chắc ăn nhất là nêu **phạm vi thông tin** và **thuật toán**.

## q-cn-exam-de1-final-c10

### a) Khái niệm

- **Tên miền** là chuỗi ký tự làm định danh ở tầng ứng dụng cho nút mạng, dễ nhớ hơn địa chỉ IP.
- **Phân giải tên miền** là quá trình tìm thông tin gắn với tên miền, thường nhất là địa chỉ IP.

### b) Sơ đồ phân giải

```mermaid
sequenceDiagram
    participant C as Client
    participant S1 as Server1 (tương tác)
    participant S2 as Server2 (đệ quy)
    participant S3 as Server3
    C->>S1: test.example.com?
    S1->>C: hãy hỏi ns1.example.com
    C->>S2: test.example.com?
    S2->>S3: test.example.com?
    S3->>S2: 1.2.3.4
    S2->>C: 1.2.3.4
```

- **Tương tác** (Server1): không biết thì **chỉ đường** cho máy hỏi sang máy chủ khác. Client phải tự đi hỏi tiếp.
- **Đệ quy** (Server2): không biết thì **tự đi hỏi giùm** rồi trả về kết quả cuối cùng.

## q-cn-exam-de1-final-c11

### a) NAT

**NAT** chuyển đổi địa chỉ IP trên gói tin khi gói đi từ mạng cục bộ ra mạng công cộng và ngược lại. Lý do: địa chỉ cục bộ như 10.x.x.x không dùng được trên Internet.

### b) PAT

**PAT** đổi cả địa chỉ IP và **số hiệu cổng**, nhờ vậy nhiều máy dùng chung một địa chỉ công cộng. Router phân biệt các máy bằng số hiệu cổng.

| Gói tin | Nguồn | Đích |
|---|---|---|
| Đi, trong LAN | 10.0.1.2 : 10012 | 1.2.3.4 : 80 |
| Đi, ngoài Internet | **2.2.2.2 : p** | 1.2.3.4 : 80 |
| Về, ngoài Internet | 1.2.3.4 : 80 | **2.2.2.2 : p** |
| Về, trong LAN | 1.2.3.4 : 80 | 10.0.1.2 : 10012 |

Trong đó $p$ là cổng bất kỳ lớn hơn 1023 do router chọn. Dùng HTTPS thì thay 80 bằng 443.

Router ghi nhớ một dòng trong bảng NAT: `10.0.1.2:10012 ↔ 2.2.2.2:p`. Gói về tới cổng $p$ thì tra ngược để biết trả cho máy nào.

> **Mẹo điền:** địa chỉ máy chủ không bao giờ đổi. Chỉ phía máy trong LAN bị đổi, chiều đi đổi **nguồn**, chiều về đổi **đích**.

## q-cn-exam-de1-final-c12

**Nhiệm vụ:** tầng mạng đưa gói từ **máy tới máy**, tầng giao vận đưa tiếp từ **tiến trình tới tiến trình**.

**Công cụ:** mỗi tiến trình có một **số hiệu cổng** 16 bit. Mỗi gói TCP hay UDP đều có trường *source port* và *destination port*.

```mermaid
flowchart LR
    W["Trình duyệt<br/>cổng 50001"] --> D(("Dồn<br/>kênh"))
    M["Phần mềm thư<br/>cổng 50002"] --> D
    D -->|"một đường IP chung"| P(("Phân<br/>kênh"))
    P --> S1["Web<br/>cổng 80"]
    P --> S2["SMTP<br/>cổng 25"]
```

- **Dồn kênh** ở bên gửi: gom dữ liệu của nhiều tiến trình, gắn cổng nguồn và cổng đích, giao chung cho tầng mạng.
- **Phân kênh** ở bên nhận: đọc cổng đích, trao dữ liệu cho đúng tiến trình.

**Hình dung:** địa chỉ IP là địa chỉ tòa nhà, số hiệu cổng là số phòng.
