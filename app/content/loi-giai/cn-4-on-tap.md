## q-cn-ol-tonghop-01

**Mạng** là tập hợp các phương tiện kỹ thuật giúp truyền thông tin giữa **hai điểm bất kỳ**, ở **khoảng cách bất kỳ**, một cách **trong suốt**, với **chi phí hợp lý**.

| Ý trong định nghĩa | Nghĩa là gì | Ví dụ gửi sách từ Việt Nam sang Mỹ |
|---|---|---|
| Phương tiện kỹ thuật | Cáp đồng, cáp quang, sóng vô tuyến | Máy bay, xe tải |
| Hai điểm bất kỳ | Ai cũng gửi được cho ai | Người gửi ở Việt Nam, người nhận ở Mỹ |
| Trong suốt | Người dùng không cần biết bên trong làm gì | Chỉ cần bỏ bưu kiện, không cần biết lộ trình |
| Chi phí hợp lý | Có nhiều mức để chọn | Chọn hãng nhanh hay hãng rẻ |

**Ví dụ mạng thật:** Internet, mạng điện thoại cố định, mạng di động, mạng LAN trong phòng máy.

## q-cn-ol-tonghop-02

```mermaid
flowchart LR
    A["Thiết bị đầu cuối"] -- đường truyền --> N1["Nút mạng"] -- đường truyền --> N2["Nút mạng"] -- đường truyền --> B["Thiết bị đầu cuối"]
```

| Thành phần | Nhiệm vụ | Internet | Điện thoại cố định |
|---|---|---|---|
| **Thiết bị đầu cuối** | Tạo ra và nhận thông tin | Máy tính, điện thoại, máy chủ | Máy điện thoại, máy fax |
| **Đường truyền** | Chở tín hiệu | Cáp quang, cáp xoắn, Wi-Fi | Cáp đồng, cáp quang giữa tổng đài |
| **Nút mạng** | Nhận và chuyển thông tin đi đúng hướng | Router, switch | Tổng đài thuê bao, tổng đài chuyển tiếp |

## q-cn-ol-tonghop-03

**Theo chiều truyền**

| Loại | Đặc điểm | Ví dụ |
|---|---|---|
| Đơn công | Chỉ một chiều | Đài phát thanh |
| Bán song công | Hai chiều nhưng **lần lượt** | Bộ đàm |
| Song công | Hai chiều **cùng lúc** | Điện thoại |

Bán song công mà hai bên cùng phát thì xảy ra xung đột.

**Theo môi trường**

| Loại | Gồm có |
|---|---|
| Có hướng | Cáp xoắn đôi, cáp đồng trục, cáp quang |
| Không hướng | Wi-Fi, Bluetooth, 4G, vệ tinh |

**Tham số đặc trưng cho tài nguyên:** với tín hiệu tương tự là **dải tần**, đơn vị Hz. Với tín hiệu số là **tốc độ truyền**, đơn vị bit/s. Hai đại lượng này cho biết đường truyền chở được bao nhiêu thông tin.

## q-cn-ol-tonghop-04

**Theo khoảng cách**

| Loại | Phạm vi | Ưu điểm | Nhược điểm |
|---|---|---|---|
| PAN | 5 – 10 m | Rẻ, tiện | Rất gần |
| LAN | dưới 1 km | Nhanh, trễ nhỏ | Trong một cơ quan |
| MAN | vài chục km | Phủ thành phố | Hạ tầng tốn kém |
| WAN | hàng trăm km trở lên | Phủ toàn cầu | Trễ cao, đắt |

**Theo hình trạng**

| Loại | Số liên kết với N nút | Xung đột | Tin cậy | Giá | Dùng cho |
|---|---|---|---|---|---|
| Trục | 1 đường chung | Có | Thấp | Thấp | LAN đời đầu |
| Vòng | N | Tránh nhờ thẻ bài | Thấp | Thấp | LAN, MAN |
| Lưới | $\frac{N(N-1)}2$ | Không | **Cao** | **Cao** | Mạng lõi ít nút |
| Sao | N | Chỉ khi dùng hub | Phụ thuộc trung tâm | Trung bình | LAN ngày nay |

**Ví dụ:** 10 nút nối lưới cần $\dfrac{10\cdot9}2=45$ liên kết, nối sao chỉ cần 10.

## q-cn-ol-tonghop-05

Lập luận theo ba bước:

1. **Nối từng đôi thì quá đắt.** N máy cần $\frac{N(N-1)}2$ dây. 100 máy cần 4950 dây.
2. **Vì vậy phải dùng chung đường truyền.** Mạng trục, vòng, sao dùng hub đều chung một đường, hoạt động bán song công.
3. **Dùng chung thì sinh xung đột.** Hai máy phát cùng lúc, tín hiệu chồng lên nhau, không ai đọc được.

Đa truy cập là bộ **luật chia lượt** để nhiều máy dùng chung một đường mà ít xung đột, tận dụng tốt băng thông và công bằng với mọi máy.

**Hình dung:** một phòng họp chỉ có một micro. Cần luật để biết ai được nói lúc nào.

## q-cn-ol-tonghop-06

```mermaid
sequenceDiagram
    participant A
    participant C
    Note over A: nghe thấy rỗi, phát
    A-->>C: tín hiệu đang lan trên cáp
    Note over C: chưa nghe thấy A, cũng phát
    Note over A,C: hai tín hiệu gặp nhau gần C, xung đột
    Note over C: phát hiện trước, phát tín hiệu JAM
    C-->>A: tín hiệu hỏng lan về A
    Note over A: phát hiện, dừng phát
    Note over A,C: chờ ngẫu nhiên rồi truyền lại
```

1. A và C cùng nghe, thấy rỗi. A phát trước.
2. Tín hiệu của A **chưa kịp tới** C nên C cũng phát.
3. Hai tín hiệu gặp nhau tại điểm gần C và chồng lên nhau.
4. Mỗi trạm so tín hiệu trên dây với tín hiệu mình phát. Khác nhau là có xung đột.
5. Hai trạm dừng phát, gửi tín hiệu JAM dài 32 bit để mọi trạm đều biết.
6. Trạm nhận thấy khung hỏng thì bỏ.
7. A và C chờ một thời gian ngẫu nhiên rồi truyền lại.

**Nguyên nhân gốc:** trễ lan truyền khác 0.

## q-cn-ol-tonghop-07

Có hai cách nhìn cùng một tín hiệu, hoàn toàn tương đương:

| Miền | Trả lời câu hỏi | Tham số |
|---|---|---|
| **Thời gian** | Cường độ ở mỗi thời điểm là bao nhiêu? | Tương tự hoặc số |
| **Tần số** | Tín hiệu gồm những tần số nào, mạnh yếu ra sao? | Phổ, dải tần từ $F_{min}$ đến $F_{max}$ |

Chuyển qua lại bằng **biến đổi Fourier** và biến đổi Fourier ngược.

**Hình dung:** một hợp âm. Miền thời gian là sóng âm thu được, miền tần số là danh sách các nốt đang vang lên.

## q-cn-ol-tonghop-08

```svg
<svg viewBox="0 0 600 170" width="600" height="170"><path class="l" d="M30 15V130H270M340 15V130H590"/><path class="lm" d="M30 90C60 20 90 20 120 70S180 125 210 70S250 30 265 45"/><path class="lm" d="M340 110H380V40H420V110H460V40H540V110H585"/><text x="150" y="158" text-anchor="middle">Tương tự: mọi giá trị</text><text x="465" y="158" text-anchor="middle">Số: chỉ vài mức</text></svg>
```

| | Tín hiệu tương tự | Tín hiệu số |
|---|---|---|
| Cường độ | Thay đổi **liên tục**, nhận mọi giá trị | Chỉ nhận vài mức **rời rạc**, thường là 2 mức ứng với 0 và 1 |
| Ví dụ | Giọng nói, tín hiệu micro | Dữ liệu trong máy tính, xung trên cáp Ethernet |
| Khi gặp nhiễu | Nhiễu lẫn vào, khó tách | Tái tạo lại được, vì chỉ cần biết đang ở mức nào |

## q-cn-ol-tonghop-09

- **Phổ** là biểu diễn của tín hiệu trên miền tần số: tín hiệu gồm những thành phần tần số nào, biên độ mỗi thành phần bao nhiêu. Có được nhờ biến đổi Fourier.
- **Dải tần** là khoảng tần số chứa phần chính của tín hiệu, bề rộng $B=F_{max}-F_{min}$.

**Ví dụ:** giọng nói qua điện thoại chiếm từ 300 Hz đến 3400 Hz, bề rộng $3400-300=3100$ Hz. Mạng điện thoại dành cho mỗi kênh 4 kHz.

> **Phân biệt:** phổ là cả bức tranh, dải tần chỉ là bề rộng của bức tranh đó.

## q-cn-ol-tonghop-10

```mermaid
flowchart LR
    A["Tín hiệu<br/>tương tự"] --> L["Lọc"] --> S["1. Lấy mẫu"] --> Q["2. Lượng tử hóa"] --> C["3. Mã hóa"] --> D["Dòng bit"]
```

| Bước | Rời rạc hóa cái gì | Làm thế nào |
|---|---|---|
| **Lấy mẫu** | Thời gian | Đo tín hiệu đều đặn, tần số lấy mẫu ít nhất gấp đôi tần số lớn nhất |
| **Lượng tử hóa** | Biên độ | Làm tròn mỗi mẫu về mức gần nhất. Bước này sinh **sai số**, không khôi phục được |
| **Mã hóa** | Không, chỉ đổi cách viết | Mỗi mức viết thành $n$ bit, có $2^n$ mức |

**Ví dụ với 16 mức, 4 bit:**

| Mẫu đo được | 1,1 | 9,2 | 15,2 | 10,8 | 5,6 | 2,8 |
|---|---|---|---|---|---|---|
| Làm tròn | 1 | 9 | 15 | 11 | 6 | 3 |
| Mã | 0001 | 1001 | 1111 | 1011 | 0110 | 0011 |

Hình trong slide **cắt xuống** thay vì làm tròn, nên 10,8 thành 10 và 5,6 thành 5. Hai cách đều là lượng tử hóa, chỉ khác quy tắc chọn mức.

**Thoại số:** 8000 mẫu mỗi giây, mỗi mẫu 8 bit, tốc độ $8000\cdot8=64$ kbps.

## q-cn-ol-tonghop-11

**Bản chất:** dành riêng một đường đi cố định cho mỗi cuộc gọi, từ đầu đến cuối.

```mermaid
flowchart LR
    T["1. Thiết lập<br/>giữ chỗ từng chặng"] --> D["2. Truyền<br/>chỉ A và B được dùng"] --> H["3. Hủy bỏ<br/>trả lại tài nguyên"]
```

| Tính chất | Vì sao |
|---|---|
| Trễ nhỏ và **cố định** | Không phải xếp hàng ở nút nào |
| Tốc độ cố định, thoại số là 64 kbps | Mỗi cuộc gọi giữ đúng một khe |
| Hợp dịch vụ **thời gian thực** | Trễ ổn định |
| **Hiệu suất thấp** | Im lặng vẫn giữ kênh, người khác không dùng được |
| Tính cước theo thời gian và khoảng cách | Trả tiền cho phần tài nguyên đã giữ |
| Có kết nối, từ đầu đến cuối | Phải thiết lập trước |

**Hình dung:** thuê riêng một làn đường cho xe của mình. Chạy êm, nhưng lúc không chạy thì làn bỏ trống.

## q-cn-ol-tonghop-12

**Bản chất:** chia bản tin thành gói, mỗi gói ghi địa chỉ rồi tự đi, dùng chung đường với mọi người.

1. Bên gửi **chia** bản tin thành các gói, gắn địa chỉ nguồn và đích.
2. **Không** thiết lập đường trước.
3. Ở mỗi nút: **lưu** gói vào bộ đệm, tra bảng định tuyến, **chuyển** ra cổng phù hợp. Gọi là *store and forward*.
4. Bên nhận **xếp lại** các gói thành bản tin.

| Tính chất | Vì sao |
|---|---|
| Trễ lớn và **thay đổi** | Phải xếp hàng, mỗi gói có thể đi một đường |
| **Hiệu suất cao** | Ai có dữ liệu thì dùng, không giữ chỗ |
| Hợp dịch vụ **không** thời gian thực | Thư, tệp, Web chịu được trễ |
| Cước theo dung lượng hoặc theo tháng | Không giữ kênh |
| *Best effort* | Cố hết sức nhưng không hứa chắc |

**Hình dung:** đường cao tốc chung. Tận dụng tốt mặt đường nhưng có lúc tắc.

## q-cn-ol-tonghop-13

Router có N đầu vào, N đầu ra. Ba loại phân biệt theo **chỗ đặt bộ đệm**:

| Loại | Gói chờ ở đâu | Đặc điểm |
|---|---|---|
| **Input buffer** | Đầu vào | Dễ làm, nhưng gói đầu hàng bị kẹt sẽ chặn cả hàng |
| **Output buffer** | Đầu ra | Gói qua ma trận ngay, chỉ chờ để phát. Cần ma trận nhanh gấp N lần đường truyền |
| **Input-output buffer** | Cả hai | Dung hòa hai loại trên |

**Loại dùng để mô hình hóa: output buffer.** Lý do: mỗi đầu ra là **một hàng đợi độc lập**, gói vào rồi phát lần lượt, nên áp dụng thẳng được lý thuyết hàng đợi để tính trễ.

## q-cn-ol-tonghop-14

**Ký hiệu:** $m$ chặng, bản tin chia thành $n$ gói.

- $t_{prop}=\dfrac LC$: thời gian bit chạy hết đường dây.
- $t_{transp}=\dfrac PR$: thời gian đẩy hết gói ra dây.

### Ví dụ 1: từng gói tới nơi rồi mới gửi gói kế

Một gói qua $m$ chặng mất $m(t_{prop}+t_{transp})$. Gửi lần lượt $n$ gói:

$$T=n\cdot m\cdot(t_{prop}+t_{transp})$$

Với một gói duy nhất thì $n=1$.

### Ví dụ 2: không chia gói, gửi cả bản tin

$$T=m\cdot(t_{prop}+t_{transp})$$

Ở đây $t_{transp}$ là thời gian phát **cả bản tin**, lớn hơn nhiều so với một gói.

### Ví dụ 3: chia gói, gửi nối đuôi nhau

Khi gói 1 đang ở chặng 2 thì gói 2 đã đi trên chặng 1. Công thức trong ghi chú gốc:

$$T=(n+m-1)(t_{prop}+t_{transp})$$

Công thức này coi mỗi chặng là một nhịp trọn vẹn. Nếu gói sau được phát **ngay khi** gói trước vừa rời đi thì trễ lan truyền chỉ tính $m$ lần:

$$T=m\,t_{prop}+(n+m-1)\,t_{transp}$$

Khi $t_{prop}$ rất nhỏ, hai công thức cho kết quả gần như nhau.

```svg
<svg viewBox="0 0 560 190" width="560" height="190"><text x="0" y="24">A</text><text x="0" y="64">R1</text><text x="0" y="104">R2</text><text x="0" y="144">B</text><path class="l" d="M36 20H550M36 60H550M36 100H550M36 140H550"/><path class="area" d="M50 20H110L125 60H65Z"/><path class="area" d="M125 60H185L200 100H140Z"/><path class="area" d="M200 100H260L275 140H215Z"/><path class="lr" d="M110 20H170L185 60H125ZM185 60H245L260 100H200ZM260 100H320L335 140H275Z"/><text x="58" y="180">Gói 2 (đỏ) bám sát gói 1 (xanh), không phải chờ gói 1 tới B</text></svg>
```

**Thử số:** 3 chặng, 10 gói, $t_{transp}=1$ ms mỗi gói, $t_{prop}\approx0$.

| Cách | Thời gian |
|---|---|
| Từng gói một | $10\cdot3\cdot1=30$ ms |
| Cả bản tin | $3\cdot10=30$ ms |
| Nối đuôi | $10+3-1=12$ ms |

Đó là lý do chia gói giúp truyền nhanh hơn.

## q-cn-ol-tonghop-15

| Dịch vụ | Dạng tương tự | Dạng số | Yêu cầu chính |
|---|---|---|---|
| **Thoại** | 0 – 4 kHz | 13 – 64 kbps | Trễ thấp, đều |
| **Âm thanh** | tới khoảng 20 **kHz** | khoảng 300 kbps | Chất lượng ổn định |
| **Hình ảnh, video** | 0 – 6 MHz | vài trăm kbps – 6 Mbps | Băng thông lớn |
| **Số liệu** | | vài chục bps – vài Gbps | Không sai, chịu được trễ |

**Lưu ý:** ghi chú gốc viết âm thanh 0 – 20 MHz. Tai người chỉ nghe tới khoảng 20 kHz nên đơn vị đúng là kHz.

Số liệu là các ký tự, được đổi thành bit bằng bảng mã như ASCII hoặc Unicode.

## q-cn-ol-tonghop-16

| Mốc | Sự kiện | Ý nghĩa |
|---|---|---|
| 1961 | Kleinrock dùng lý thuyết hàng đợi phân tích **chuyển mạch gói** | Nền tảng lý thuyết |
| 1964 | Khởi động dự án **ARPANET** | Tiền thân Internet |
| 1969 | Nút ARPANET đầu tiên | Bắt đầu chạy thật |
| 1972 | 15 nút | |
| 1979 | 200 nút | |
| 1980 – 1990 | **NSFNET**, ra đời TCP/IP, SMTP, FTP, DNS | Có bộ giao thức chung, 10.000 nút |
| 1990 – 2000 | **World Wide Web**, chat, chia sẻ tệp | Phổ cập, 50 triệu nút |
| Từ 2008 | SDN, 4G/5G, điện toán đám mây | Di động và dịch vụ đám mây |
| 2017 | 18 tỷ thiết bị | Theo số liệu trong tài liệu |

> **Mẹo nhớ mạch chính:** lý thuyết (1961) → ARPANET (1969) → TCP/IP (thập niên 80) → Web (thập niên 90) → di động và đám mây (từ 2008).

## q-cn-ol-tonghop-17

| Mốc | Sự kiện |
|---|---|
| **19/11/1997** | Việt Nam chính thức hòa mạng Internet toàn cầu |
| 11/1997 | VNPT, NetNam và một số công ty là các nhà cung cấp dịch vụ đầu tiên |
| 14/7/2005 | Thông tư liên tịch 02/2005 về quản lý đại lý Internet |
| 7/2011 | Hơn 31 triệu người dùng, khoảng 4 triệu dùng băng rộng |
| 2020 | 68,17 triệu người dùng, khoảng 70% dân số |

Mốc cần thuộc nhất là **19/11/1997**. Các con số khác lấy theo tài liệu ôn tập.

## q-cn-ol-tonghop-18

1. **Đơn giản hóa:** chia một hệ thống lớn thành các phần nhỏ, mỗi phần một nhóm chức năng.
2. **Rõ trách nhiệm:** biết mỗi tầng làm gì và quan hệ với tầng bên cạnh ra sao.
3. **Dễ bảo trì, nâng cấp:** sửa từng tầng một.
4. **Độc lập:** đổi bên trong một tầng không làm hỏng tầng khác.

**Ví dụ:** chuyển từ cáp mạng sang Wi-Fi chỉ đổi hai tầng dưới. Trình duyệt vẫn dùng như cũ, không cần cài lại.

## q-cn-ol-tonghop-19

### Vì sao cần OSI

Trước đó mỗi hãng, mỗi tổ chức làm một kiểu mạng riêng, vào các thời điểm khác nhau, bằng công nghệ khác nhau, nên **thiết bị hãng này không nói chuyện được với hãng khác**. OSI là bộ khung chung để mọi bên thiết kế theo.

### Đặc điểm

1. **Phân tầng**, gồm 7 tầng.
2. Hai tầng kề nhau giao tiếp qua **điểm truy cập dịch vụ SAP**.
3. Định nghĩa rõ **dịch vụ** của mỗi tầng và các hàm để gọi dịch vụ.
4. Định nghĩa **giao thức** giữa hai thực thể cùng tầng.
5. Định nghĩa **đơn vị dữ liệu** và cách đóng gói qua các tầng.
6. Có các tham số **chất lượng dịch vụ**.
7. Hỗ trợ cả truyền **có kết nối** và **không kết nối**.
8. Áp dụng được cho nhiều cấu hình mạng.

## q-cn-ol-tonghop-20

| Nguyên tắc | Lý do |
|---|---|
| Không quá nhiều tầng | Mỗi tầng thêm tiêu đề và thời gian xử lý |
| Ranh giới giữa các tầng đơn giản | Ít thông tin trao đổi qua lại |
| Chức năng khác nhau ở tầng khác nhau | Mỗi tầng một việc |
| Chức năng giống nhau gom vào một tầng | Tránh làm trùng |
| Sửa trong tầng không ảnh hưởng ranh giới | Dễ nâng cấp |
| Chỉ giao tiếp với tầng ngay trên và ngay dưới | Tránh rối |
| Khi cần có thể chia thành tầng con | Ví dụ tầng 2 chia thành LLC và MAC |
| Khi cần có thể bỏ qua tầng con | Linh hoạt |

## q-cn-ol-tonghop-21

| Khái niệm | Nghĩa | Chiều |
|---|---|---|
| **Hệ thống con** | Phần của một máy nằm ở tầng N | |
| **Lớp (tầng) N** | Tập hợp các hệ thống con cùng mức N trên mọi máy | |
| **Dịch vụ** | Những gì tầng N làm được cho tầng N+1 | **Dọc**, trong cùng một máy |
| **Giao thức** | Quy tắc và khuôn dạng để hai thực thể tầng N nói chuyện | **Ngang**, giữa hai máy |

```mermaid
flowchart LR
    subgraph A["Máy A"]
        A2["Tầng N+1"]
        A1["Tầng N"]
    end
    subgraph B["Máy B"]
        B2["Tầng N+1"]
        B1["Tầng N"]
    end
    A1 -- "dịch vụ" --> A2
    B1 -- "dịch vụ" --> B2
    A1 <-. "giao thức tầng N" .-> B1
```

> **Mẹo nhớ:** dịch vụ đi **dọc**, giao thức đi **ngang**.

## q-cn-ol-tonghop-22

| Nhóm | Tham số |
|---|---|
| **Tốc độ** | Trung bình, cực đại |
| **Trễ** | Trung bình, cực đại, biến thiên trễ |
| **Lỗi** | Tỉ lệ lỗi bit, tỉ lệ đơn vị dữ liệu bị lỗi |
| **Thứ tự** | Tỉ lệ đơn vị dữ liệu bị lặp, tỉ lệ sai thứ tự |

**Ví dụ:** gọi video cần trễ thấp và biến thiên trễ nhỏ. Tải tệp không quan tâm trễ nhưng tỉ lệ lỗi phải bằng 0.

## q-cn-ol-tonghop-23

| Đơn vị | Là gì |
|---|---|
| **SDU(N)** | Dữ liệu tầng N+1 giao xuống nhờ tầng N chuyển hộ |
| **PCI(N)** | Thông tin điều khiển tầng N thêm vào, chính là tiêu đề |
| **PDU(N)** | Đơn vị hoàn chỉnh của tầng N |

$$PDU(N)=PCI(N)+SDU(N)$$

```svg
<svg viewBox="0 0 560 150" width="560" height="150"><text x="0" y="36">Tầng N+1</text><rect class="on" x="190" y="14" width="220" height="36"/><text x="300" y="37" text-anchor="middle">PDU(N+1)</text><path class="l" d="M190 54V92M410 54V92"/><text x="0" y="118">Tầng N</text><rect class="ok" x="100" y="96" width="90" height="36"/><text x="145" y="119" text-anchor="middle">PCI(N)</text><rect class="on" x="190" y="96" width="220" height="36"/><text x="300" y="119" text-anchor="middle">SDU(N)</text><text x="425" y="119">= PDU(N)</text></svg>
```

**Ví dụ:** ở tầng mạng, đoạn TCP là SDU, tiêu đề IP là PCI, cả gói IP là PDU. Xuống tầng liên kết, gói IP này lại trở thành SDU.

## q-cn-ol-tonghop-24

| Tầng | Chức năng | Đơn vị dữ liệu | Ví dụ |
|---|---|---|---|
| 7. Ứng dụng | Giao diện cho người dùng | Dữ liệu | HTTP, SMTP |
| 6. Trình diễn | Biểu diễn, mã hóa, nén dữ liệu | Dữ liệu | JPEG, mã ký tự |
| 5. Phiên | Mở, đồng bộ, đóng phiên | Dữ liệu | Điểm kiểm tra khi truyền tệp |
| 4. Giao vận | Truyền giữa hai tiến trình, bảo đảm chất lượng | Đoạn | TCP, UDP |
| 3. Mạng | Đánh địa chỉ, định tuyến, liên mạng | Gói | IP |
| 2. Liên kết dữ liệu | Đóng khung, phát hiện lỗi, địa chỉ MAC, truy nhập đường truyền | Khung | Ethernet, Wi-Fi |
| 1. Vật lý | Đặc tính cơ, điện để truyền dòng bit | Bit | Cáp, đầu nối, mã đường truyền |

Tầng 2 chia thành hai tầng con: **LLC** điều khiển liên kết logic và **MAC** điều khiển truy nhập.

## q-cn-ol-tonghop-25

### Vì sao cần TCP/IP

OSI tốt về lý thuyết nhưng phức tạp, bộ giao thức ra chậm. TCP/IP xuất phát từ mạng đang chạy thật, **gọn hơn và có sẵn giao thức**, nối được mọi loại mạng vật lý khác nhau nên trở thành chuẩn thực tế của Internet.

### Chức năng các tầng

| Tầng | Chức năng | Giao thức |
|---|---|---|
| Ứng dụng | Cung cấp dịch vụ cho người dùng | HTTP, SMTP, IMAP, DNS |
| Giao vận | Truyền giữa hai tiến trình | TCP, UDP |
| Mạng | Đưa gói từ nguồn tới đích qua nhiều mạng | IP, giao thức định tuyến |
| Liên kết dữ liệu | Truyền giữa hai nút kề nhau | Ethernet, Wi-Fi, PPP |
| Vật lý | Truyền bit trên đường truyền | 1000BASE-T |

Khi vẽ 4 tầng thì gộp hai tầng cuối thành tầng truy nhập mạng.

## q-cn-ol-tonghop-26

**Giống nhau:** cùng phân tầng, đều có tầng mạng và giao vận, đều dựa trên chuyển mạch gói, tầng dưới phục vụ tầng trên.

**Khác nhau**

| | OSI | TCP/IP |
|---|---|---|
| Số tầng | 7 | 4 hoặc 5 |
| Tầng trên cùng | Tách ứng dụng, trình diễn, phiên | Gộp làm một |
| Thứ tự ra đời | Mô hình trước, giao thức sau | Giao thức trước, mô hình sau |
| Phân biệt dịch vụ, giao diện, giao thức | Rõ | Không rõ |
| Tầng mạng | Có kết nối và không kết nối | Chỉ không kết nối, là IP |
| Tầng giao vận | Có kết nối | Cả hai: TCP và UDP |
| Thực tế | Dùng để học, tham chiếu | Dùng trên Internet |

## q-cn-ol-tonghop-27

**Hub** là thiết bị **tầng 1**: nhận tín hiệu ở một cổng, khuếch đại rồi phát ra **tất cả** các cổng còn lại.

- Không có bộ đệm nên không giữ khung lại được.
- Không có ma trận chuyển mạch nên không chọn được cổng ra.
- Không đọc địa chỉ MAC.

**Hệ quả:** mọi máy nối vào hub nằm chung **một miền đụng độ**, chia nhau băng thông. Hub 100 Mbps có 10 máy thì trung bình mỗi máy chỉ được khoảng 10 Mbps.

## q-cn-ol-tonghop-28

**Switch** là thiết bị **tầng 2**, gồm:

| Bộ phận | Việc làm |
|---|---|
| Bộ đệm | Giữ khung khi cổng ra đang bận |
| Bảng MAC | Ghi địa chỉ nào ở cổng nào, lập bằng **tự học** |
| Ma trận chuyển mạch | Nối cổng vào với đúng cổng ra, nhiều cặp cùng lúc |

| | Hub | Switch |
|---|---|---|
| Tầng | 1 | 1 và 2 |
| Gửi khung ra | Mọi cổng | Đúng cổng đích |
| Miền đụng độ | Chung một miền | Mỗi cổng một miền |
| Băng thông | Chia nhau | Mỗi cổng dùng riêng |

## q-cn-ol-tonghop-29

| Tham số | Nghĩa | Mong muốn |
|---|---|---|
| **Xác suất xung đột** | Khả năng hai máy phát cùng lúc | Càng thấp càng tốt |
| **Hiệu suất truyền thành công** | Phần thời gian đường truyền chở dữ liệu tới nơi an toàn | Càng cao càng tốt |
| **Công bằng** | Các máy có cơ hội truyền như nhau | Không máy nào bị bỏ đói |

Ba tham số này thường kéo ngược nhau. TDMA không xung đột và công bằng, nhưng hiệu suất kém khi ít máy hoạt động.

## q-cn-ol-tonghop-30

```mermaid
flowchart TB
    D["Đa truy cập"] --> T["Tĩnh<br/>chia kênh cố định"]
    D --> N["Động<br/>truy nhập ngẫu nhiên"]
    D --> B["Lần lượt<br/>dùng thẻ bài"]
    T --> T1["FDMA<br/>theo tần số"]
    T --> T2["TDMA<br/>theo thời gian"]
    T --> T3["CDMA<br/>theo mã"]
    N --> N1["ALOHA<br/>Slotted ALOHA"]
    N --> N2["CSMA<br/>CSMA/CD, CSMA/CA"]
    B --> B1["Token Ring<br/>Token Bus"]
```

| Loại | Xung đột | Tải nhẹ | Tải nặng |
|---|---|---|---|
| Tĩnh | Không | Lãng phí | Tốt |
| Động | **Có** | Tốt | Nhiều xung đột |
| Thẻ bài | Không | Phải chờ thẻ | Tốt, công bằng |

## q-cn-ol-tonghop-31

| | FDMA | TDMA |
|---|---|---|
| Cắt theo | **Tần số** | **Thời gian** |
| Mỗi trạm có | Một dải tần hẹp, dùng **suốt** | Cả băng tần, dùng trong **một khe** |
| Phát | Liên tục, đồng thời | Từng đợt, lần lượt |
| Cần thêm | Dải tần bảo vệ | Đồng bộ thời gian |

**Điểm chung:** chia cố định nên không xung đột, công bằng, nhưng trạm im lặng thì phần của nó bỏ phí.

**Ví dụ:** đường 1 Mbps chia cho 10 trạm. Với cả hai cách mỗi trạm được trung bình 100 kbps, dù chín trạm kia không gửi gì.

## q-cn-ol-tonghop-32

### ALOHA

Có dữ liệu là phát ngay. Nếu xung đột thì truyền lại với xác suất $p$. Khung của tôi phải an toàn suốt $2T$.

### Slotted ALOHA

Thời gian chia thành khe bằng thời gian phát một khung. Chỉ được phát ở **đầu khe**, vùng nguy hiểm còn $T$.

### Tính hiệu suất Slotted ALOHA

$N$ trạm, mỗi trạm phát trong một khe với xác suất $p$.

1. Một trạm cụ thể thành công khi nó phát và $N-1$ trạm kia im: $p(1-p)^{N-1}$.
2. Có $N$ trạm: hiệu suất $S=Np(1-p)^{N-1}$.
3. Tìm $p$ tốt nhất bằng đạo hàm:

$$\frac{dS}{dp}=N(1-p)^{N-2}(1-Np)=0\Rightarrow p^*=\frac1N$$

4. Thay vào: $S_{max}=\left(1-\dfrac1N\right)^{N-1}\to\dfrac1e\approx37\%$ khi $N$ lớn.

### ALOHA thuần

Tương tự nhưng phải tránh hai khoảng nên $S=Np(1-p)^{2(N-1)}$, cực đại tiến tới $\dfrac1{2e}\approx18\%$.

**Thử số** với $N=10$: $p^*=0{,}1$, $S=0{,}9^9\approx38{,}7\%$.

## q-cn-ol-tonghop-33

**CSMA:** nghe trước khi nói. Rỗi mới phát, bận thì hoãn. Dùng trong mạng cáp đồng, bản mở rộng CSMA/CD dùng cho Ethernet.

Ba phiên bản khác nhau ở **cách xử sự khi đường truyền bận**:

| Phiên bản | Đường rỗi | Đường bận | Ưu, nhược |
|---|---|---|---|
| **1-persistent** | Phát ngay | Nghe liên tục, vừa rỗi là phát | Trễ thấp, nhưng hai máy cùng chờ thì **chắc chắn** xung đột |
| **Non-persistent** | Phát ngay | Bỏ đi, chờ ngẫu nhiên rồi nghe lại | Ít xung đột, nhưng có lúc đường rỗi mà không ai phát |
| **p-persistent** | Phát với xác suất $p$ | Nghe tới khi rỗi | Dung hòa, phải chọn $p$ phù hợp |

**Hình dung chờ qua đường đông người:** loại thứ nhất đứng sát vạch, đèn xanh là chạy. Loại thứ hai đi uống nước rồi quay lại xem. Loại thứ ba đèn xanh thì tung đồng xu.

## q-cn-ol-tonghop-34

```mermaid
flowchart TB
    S["Có dữ liệu"] --> N{"Đường truyền rỗi?"}
    N -- "Rỗi, 1-persistent và non-persistent" --> P["Phát ngay"]
    N -- "Rỗi, p-persistent" --> X{"Xác suất p"}
    X -- "p" --> P
    X -- "1 − p" --> K["Chờ khe sau"] --> N
    N -- "Bận, 1-persistent và p-persistent" --> W["Nghe liên tục"] --> N
    N -- "Bận, non-persistent" --> R["Chờ ngẫu nhiên"] --> N
```

- **1-persistent:** kiên trì nghe, rỗi là phát với xác suất 1. Nếu hai trạm cùng chờ một khung đang phát thì khi khung đó hết, cả hai phát cùng lúc và xung đột.
- **p-persistent:** kiên trì nghe, khi rỗi thì phát với xác suất $p$, hoãn sang khe sau với xác suất $1-p$. Hai trạm cùng chờ chỉ xung đột với xác suất $p^2$.
- **Non-persistent:** bận thì không nghe nữa, chờ một khoảng ngẫu nhiên. Các trạm quay lại vào lúc khác nhau nên ít xung đột, đổi lại trễ lớn hơn.

**Ví dụ:** $p=0{,}3$, hai trạm cùng chờ. Xác suất xung đột trong khe đầu là $0{,}3^2=9\%$, còn 1-persistent là 100%.

## q-cn-ol-tonghop-35

1. **Chiều dài đường truyền.** Dây càng dài thì trễ lan truyền $t_p$ càng lớn. Trong khoảng $t_p$ đó trạm khác chưa nghe thấy nên vẫn phát, vì vậy xung đột tăng.
2. **Kích thước khung.** Thời gian phát khung $t_c$ so với $t_p$ quyết định hiệu suất. Khung bị xung đột mà không phát hiện sớm thì khung càng dài càng phí.
3. **Số trạm và tải.** Càng nhiều trạm muốn phát, càng dễ có hai trạm phát gần nhau.
4. **Tốc độ đường truyền.** Tốc độ càng cao, trong cùng $t_p$ càng nhiều bit đã được phát.

Với CSMA/CD, hiệu suất gần đúng:

$$\eta\approx\frac1{1+5\dfrac{t_p}{t_c}}$$

Công thức cho thấy dây ngắn hoặc khung dài thì hiệu suất cao.

**Lưu ý:** ghi chú gốc viết gói càng dài thì xác suất thành công càng nhỏ. Điều đó đúng với ALOHA. Với CSMA/CD, khung dài giúp **hiệu suất** tăng vì đã chiếm được đường thì không ai chen vào.

## q-cn-ol-tonghop-36

**Ý tưởng:** mỗi lần xung đột thì tăng gấp đôi khoảng chờ, vì xung đột nhiều nghĩa là mạng đang đông.

Sau lần xung đột thứ $n$:

1. Tính $k=\min(n,\ 10)$.
2. Chọn ngẫu nhiên $r$ với $0\le r<2^k$.
3. Chờ $r$ khe rồi nghe lại. Một khe là thời gian phát 512 bit.

| Lần xung đột | Các giá trị r | Xác suất mỗi giá trị |
|---|---|---|
| 1 | 0, 1 | 1/2 |
| 2 | 0 – 3 | 1/4 |
| 3 | 0 – 7 | 1/8 |
| 10 trở lên | 0 – 1023 | 1/1024 |

Quá 16 lần thì bỏ cuộc và báo lỗi.

**Ví dụ mạng 10 Mbps:** một khe là $\dfrac{512}{10\cdot10^6}=51{,}2\ \mu s$. Lần 3 chọn được $r=5$ thì chờ $5\cdot51{,}2=256\ \mu s$.

**Hai trạm xung đột lần đầu** sẽ lại xung đột nếu cùng chọn 0 hoặc cùng chọn 1, xác suất $\frac12$. Lần sau chỉ còn $\frac14$, rồi $\frac18$.

## q-cn-ol-tonghop-37

**CSMA/CA** dùng cho mạng không dây, nơi không phát hiện được xung đột trong khi phát.

**Hoạt động cơ bản**

1. Nghe. Nếu rỗi suốt một khoảng gọi là DIFS thì được phát.
2. Nếu bận, chờ tới khi rỗi, rồi đếm lùi một số khe ngẫu nhiên.
3. Bên nhận chờ một khoảng ngắn SIFS rồi trả **ACK**.
4. Không thấy ACK thì coi như xung đột, chờ lâu hơn rồi phát lại.

**Vì sao cần RTS/CTS: vấn đề nút ẩn.** A và C cùng nghe được B nhưng không nghe thấy nhau. A đang phát, C vẫn tưởng rỗi.

```mermaid
sequenceDiagram
    participant A
    participant B
    participant C
    A->>B: RTS, xin phát
    B->>A: CTS, đồng ý
    B->>C: C cũng nghe được CTS
    Note over C: im lặng trong thời gian ghi trong CTS
    A->>B: dữ liệu
    B->>A: ACK
```

C không nghe được A nhưng nghe được CTS của B nên biết phải im. RTS và CTS rất ngắn, nếu có xung đột thì cũng chỉ mất ít thời gian. Khung ngắn thì thường bỏ bước này cho đỡ tốn.

## q-cn-ol-tonghop-38

**Thẻ bài** là một khung nhỏ chạy lần lượt qua các trạm. Chỉ trạm **giữ thẻ rỗi** mới được phát.

1. Trạm muốn phát chờ thẻ rỗi tới.
2. Đổi trạng thái thẻ thành **bận**, gắn dữ liệu vào phía sau.
3. Khung đi qua các trạm. Trạm đích **sao chép** dữ liệu, khung đi tiếp.
4. Khung về tới trạm gửi. Trạm gửi gỡ khung và thả thẻ **rỗi** cho trạm sau.

| | Token Ring | Token Bus |
|---|---|---|
| Đường đi của thẻ | Vòng vật lý | Vòng logic trên đường trục |

- **Ưu điểm:** không xung đột, công bằng, biết chắc thời gian chờ tối đa.
- **Nhược điểm:** tải nhẹ vẫn phải chờ thẻ. Mất thẻ hoặc một trạm hỏng thì cả vòng ngừng, cần trạm giám sát.

## q-cn-ol-tonghop-39

| Nhóm | Phương pháp | Dùng ở đâu |
|---|---|---|
| **Tĩnh** | TDMA, FDMA, CDMA | Mạng di động, vệ tinh, truyền hình cáp |
| **Động** | ALOHA, Slotted ALOHA | Mạng vô tuyến đời đầu, kênh xin truy nhập |
| | CSMA/CD | **Ethernet** có dây |
| | CSMA/CA | **Wi-Fi 802.11** |
| **Lần lượt** | Thẻ bài | Token Ring, FDDI |
| | Hỏi vòng từ trạm trung tâm | Bluetooth |

**Cách chọn:** thoại đều đặn hợp với chia tĩnh. Dữ liệu lúc có lúc không hợp với truy nhập ngẫu nhiên. Cần biết chắc trễ tối đa thì dùng thẻ bài.

## q-cn-ol-tonghop-40

Đa truy cập được cài trong **card mạng (NIC)** hoặc một con chip trên bo mạch, gồm cả tầng liên kết dữ liệu và tầng vật lý.

| Khi gửi | Khi nhận |
|---|---|
| Đóng gói dữ liệu thành khung | Kiểm tra lỗi bằng CRC |
| Thêm địa chỉ MAC và mã kiểm lỗi | Gửi ACK nếu giao thức cần |
| Nghe đường truyền, xử lý xung đột | Bóc khung lấy dữ liệu |
| Điều khiển luồng | Chuyển lên tầng mạng |

**Vì sao làm bằng phần cứng:** phải phản ứng trong vài micro giây, phần mềm chạy trên CPU không kịp.

## q-cn-ol-tonghop-41

| Năm | Mốc | Tốc độ |
|---|---|---|
| 1970 | ALOHA ở Hawaii, mạng truy nhập ngẫu nhiên không dây | |
| 1973 | Metcalfe thiết kế Ethernet đầu tiên trên dây | |
| 1979 | Chuẩn DIX Ethernet II của DEC, Intel, Xerox | |
| 1985 | IEEE 802.3 | 10 Mbps |
| 1995 | Fast Ethernet | 100 Mbps |
| 1998 | Gigabit Ethernet | 1 Gbps |
| Sau đó | 10 Gigabit, 40 Gigabit, 100 Gigabit Ethernet | 10 – 100 Gbps |

**Điều không đổi suốt các đời:** khuôn dạng khung. Nhờ vậy thiết bị cũ và mới vẫn làm việc được với nhau.

## q-cn-ol-tonghop-42

1. **Giúp đồng bộ:** tín hiệu đổi mức thường xuyên để bên nhận căn được nhịp đồng hồ. Chuỗi dài toàn 0 mà giữ nguyên một mức thì bên nhận dễ đếm sai số bit.
2. **Giảm thành phần một chiều:** mức cao và thấp cân bằng nhau, vì biến áp trên card mạng không cho dòng một chiều đi qua.
3. **Nhận biết mức chính xác hơn và phát hiện lỗi:** mã có quy luật, tín hiệu sai quy luật là có lỗi.

**Ví dụ:** chuỗi 00000000 với NRZ-L là một đường thẳng, không biết có mấy bit. Với Manchester có 8 lần đổi mức, đếm được ngay.

```song
bit | 0 0 0 0 0 0 0 0
NRZ-L
Manchester
```

## q-cn-ol-tonghop-43

### Manchester trên cáp đồng 10BASE-T

- Bit 0: sườn xuống, từ +V sang −V ở giữa bit.
- Bit 1: sườn lên, từ −V sang +V ở giữa bit.

```song
bit | 1 0 1 1 0 0 1
Manchester
```

**Ưu điểm:** tự đồng bộ, không có thành phần một chiều. **Nhược điểm:** cần băng thông gấp đôi NRZ vì mỗi bit có thể đổi mức hai lần. 10 Mbps cần tới 20 triệu mức mỗi giây.

### DPSK

Tín hiệu là sóng mang tuần hoàn, thông tin nằm ở **việc có đổi pha hay không**:

| Bit hiện tại | Pha so với bit trước |
|---|---|
| 0 | Không đổi |
| 1 | Đổi 180° |

Bên nhận chỉ cần so với bit trước, không cần biết pha gốc.

## q-cn-ol-tonghop-44

Dùng mã khối **8b/10b** và **64b/66b**, trên cáp quang và cáp đồng.

| Mã | Cách làm | Phần dư |
|---|---|---|
| 8b/10b | 8 bit dữ liệu thành 10 bit phát đi | $\frac2{10}=20\%$ tốc độ đường truyền |
| 64b/66b | 64 bit dữ liệu thêm 2 bit đồng bộ | $\frac2{66}\approx3\%$ |

**Vì sao không dùng Manchester:** Manchester tốn gấp đôi băng thông, ở tốc độ hàng chục Gbps thì không chịu nổi. Mã khối vẫn bảo đảm có đủ lần đổi mức để đồng bộ mà tốn ít hơn nhiều.

**Lưu ý:** 40 Gbps là *40 Gigabit Ethernet*, không phải Gigabit Ethernet, vốn chỉ 1 Gbps.

## q-cn-ol-tonghop-45

```mermaid
flowchart TB
    B1["1. Có khung, nghe đường truyền"] --> R{"Rỗi?"}
    R -- "Bận" --> B1
    R -- "Rỗi" --> B2["2. Bắt đầu phát"]
    B2 --> B3["3. Vừa phát vừa nghe"]
    B3 --> X{"Có xung đột?"}
    X -- "Không" --> OK["Phát xong"]
    X -- "Có" --> B4["4. Dừng, gửi JAM"]
    B4 --> B5["5. Chờ back-off ngẫu nhiên"]
    B5 --> B6["6. Thử lại"] --> B1
```

1. Có khung cần gửi thì nghe **liên tục** tới khi đường rỗi.
2. Vừa rỗi là phát ngay. Đây là chỗ thể hiện 1-persistent.
3. Vừa phát vừa nghe để phát hiện xung đột.
4. Có xung đột thì dừng, phát tín hiệu JAM để mọi trạm đều biết.
5. Các trạm gây xung đột chờ một thời gian ngẫu nhiên theo thuật toán back-off. Trạm khác không phải chờ.
6. Hết thời gian chờ thì quay lại bước 1.

## q-cn-ol-tonghop-46

### Nếu làm một LAN thật lớn trên một đường truyền chung

| Vấn đề | Vì sao |
|---|---|
| Tín hiệu yếu dần | Suy hao tăng theo chiều dài dây |
| Xung đột nhiều | Trễ lan truyền lớn, nhiều trạm cùng muốn phát |
| Băng thông mỗi máy giảm | Mọi máy chia nhau một đường. 10 Mbps cho 100 máy còn trung bình 0,1 Mbps |

### Kết nối ở lớp MAC để làm gì

Dùng bridge hoặc switch nối nhiều LAN nhỏ lại:

1. **Mở rộng** phạm vi địa lý mà mỗi đoạn vẫn ngắn.
2. **Chia nhỏ miền đụng độ**, mỗi đoạn tự xử lý xung đột của mình.
3. **Tăng băng thông** cho mỗi máy, vì lưu lượng nội bộ của một đoạn không tràn sang đoạn khác.

**Lưu ý:** switch chia miền **đụng độ**, còn khung quảng bá vẫn đi khắp nơi. Muốn chia miền quảng bá phải dùng router hoặc VLAN.

## q-cn-ol-tonghop-47

| | Lớp vật lý | Lớp MAC |
|---|---|---|
| Thiết bị | **Repeater, Hub** | **Bridge, Switch** |
| Xử lý | Tín hiệu, bit | Khung |
| Đọc địa chỉ MAC | Không | Có |
| Tác dụng | Khuếch đại, kéo dài phạm vi | Chuyển khung đúng nơi, chia nhỏ miền đụng độ |
| Nối các loại đường truyền khác nhau | Không | Được |

> **Mẹo nhớ:** hub là repeater nhiều cổng, switch là bridge nhiều cổng.

## q-cn-ol-tonghop-48

**Hub** là thiết bị tầng 1 nối nhiều máy trong một LAN. Tín hiệu vào một cổng được sao chép ra **mọi cổng khác**. Có thể coi là repeater nhiều cổng, thường từ 4 đến 24 cổng.

**Đặc điểm cần nhớ**

- Mọi máy cùng một miền đụng độ.
- Truyền bán song công.
- Máy nào cũng thấy khung của máy khác, nên kém an toàn.
- Ngày nay gần như đã được thay bằng switch.

## q-cn-ol-tonghop-49

**Bridge** là thiết bị tầng 2 nối hai hay nhiều đoạn mạng. Với mỗi khung, nó đọc địa chỉ MAC đích rồi quyết định:

| Đích nằm ở | Bridge làm |
|---|---|
| Cùng đoạn với nguồn | **Lọc**, không chuyển |
| Đoạn khác | **Chuyển** sang đúng đoạn |
| Chưa biết | Chuyển sang mọi đoạn khác |

Bảng địa chỉ do bridge **tự học** từ địa chỉ nguồn của các khung đi qua.

**Khác hub:** hub phát lại tất cả, bridge chỉ chuyển khi cần nên giảm lưu lượng thừa. Switch ngày nay chính là bridge có nhiều cổng.

## q-cn-ol-tonghop-50

Chuẩn IEEE 802.1D quy định ba khả năng, từ đơn giản tới đầy đủ:

1. **Lưu và chuyển:** nhận trọn khung vào bộ đệm, kiểm tra đường truyền bên kia rỗi mới gửi. Bridge chỉ làm việc này gọi là *no-frills bridge*.
2. **Tự học và lọc:** ghi nhớ trạm nào ở cổng nào. Khung có đích cùng đoạn với nguồn thì không chuyển sang đoạn khác.
3. **Cây bao trùm (spanning tree):** các bridge trao đổi bản tin STP để tắt bớt đường dư, tạo thành cây không có vòng lặp.

**Vì sao vòng lặp nguy hiểm:** khung Ethernet không có TTL. Có vòng thì khung quảng bá chạy mãi và nhân lên, làm sập mạng.

## q-cn-ol-tonghop-51

### Lọc gói

Đích cùng đoạn với nguồn thì không chuyển sang đoạn khác, nhờ vậy giảm tải.

### Tự học

Khi nhận khung ở cổng X từ trạm A, ghi vào bảng: **{MAC của A, cổng X, thời gian sống}**. Dòng nào lâu không dùng thì xóa, để trạm chuyển chỗ vẫn được cập nhật.

### Giao thức cây bao trùm STP

1. **Bầu bridge gốc:** bridge có ID nhỏ nhất.
2. **Chọn cổng gốc:** mỗi bridge còn lại chọn cổng có đường tới gốc rẻ nhất.
3. **Chọn bridge ủy quyền cho mỗi LAN:** bridge gần gốc nhất phụ trách LAN đó.
4. **Khóa** các cổng còn lại.

```mermaid
flowchart TB
    G["Bridge 1<br/>gốc, ID nhỏ nhất"] --- B2["Bridge 2"]
    G --- B3["Bridge 3"]
    B2 -. "cổng bị khóa" .- B3
```

Đường khóa vẫn được giữ làm **dự phòng**. Khi một đường khác hỏng, các bridge tính lại và mở nó ra.

## q-cn-ol-tonghop-52

**Với mạng nhỏ thì được, với quy mô Internet thì không.** Lý do:

1. **Địa chỉ MAC không có cấu trúc.** Nhìn MAC không biết máy ở đâu, nên không gom nhóm được. Mỗi máy phải có một dòng trong bảng.
2. **Bảng chuyển tiếp quá lớn** khi có hàng triệu máy.
3. **Một cây bao trùm cho cả thế giới là không khả thi:** ai làm gốc? Đường đi vòng xa, một thay đổi nhỏ khiến cả cây tính lại.
4. **Bão quảng bá:** ARP và bản tin cấu hình tràn ngập mọi nơi.
5. **Các mạng vật lý khác nhau** về khung và địa chỉ, rất khó chuyển đổi trực tiếp.

**Giải pháp:** thêm một lớp chung độc lập với mạng vật lý, là lớp **IP**, có địa chỉ phân cấp.

> **Hình dung:** MAC như số căn cước, IP như địa chỉ nhà. Muốn đưa thư phải biết địa chỉ nhà, biết số căn cước không giúp tìm đường.

## q-cn-ol-tonghop-53

1. **Địa chỉ có cấu trúc**, phản ánh vị trí trong mạng để định tuyến được. Một dòng trong bảng đại diện cho cả một mạng.
2. **Lớp chung độc lập với phần cứng:** chạy trên Ethernet, Wi-Fi, cáp quang hay vệ tinh đều được.
3. **Che giấu hạ tầng bên dưới** với các dịch vụ phía trên: ứng dụng chỉ thấy địa chỉ IP, không cần biết gói đi qua loại mạng nào.

Ba yêu cầu này được giao thức IP đáp ứng.

## q-cn-ol-tonghop-54

**Cách làm:** dữ liệu chia thành gói, thường khoảng 1000 byte. Mỗi gói gồm **tiêu đề** ghi địa chỉ nguồn, đích và **phần dữ liệu**.

**Tại mỗi nút:**

```mermaid
flowchart LR
    A["Nhận gói"] --> B["Lưu vào bộ đệm"] --> C["Tra bảng định tuyến<br/>theo địa chỉ đích"] --> D["Chuyển ra cổng phù hợp"]
```

| Đặc điểm | Ưu hay nhược |
|---|---|
| Nhiều cặp máy dùng chung đường truyền | Ưu: hiệu suất cao |
| Không cần thiết lập trước | Ưu: gửi được ngay |
| Chi phí thấp, tính theo dung lượng hoặc tháng | Ưu |
| Gói đi nhiều đường, có thể sai thứ tự | Nhược |
| Trễ lớn, thay đổi | Nhược: khó cho thời gian thực |
| *Best effort*, có thể mất gói | Nhược: cần TCP bù lại |

**Hợp với:** Web, thư điện tử, truyền tệp.

## q-cn-ol-tonghop-55

| Chức năng | Nghĩa |
|---|---|
| **Định tuyến** | Tìm đường tốt nhất từ nguồn tới đích, kết quả là bảng định tuyến |
| **Chuyển tiếp** | Với từng gói, đưa từ cổng vào sang cổng ra theo bảng |
| **Đánh địa chỉ** | Cho mỗi giao diện một địa chỉ IP duy nhất |
| **Đóng gói** | Thêm tiêu đề IP vào dữ liệu của tầng trên |
| **Chất lượng dịch vụ** | Ưu tiên một số loại lưu lượng khi cần |

> **Phân biệt định tuyến và chuyển tiếp:** định tuyến giống lập kế hoạch lộ trình trước chuyến đi. Chuyển tiếp giống việc rẽ đúng hướng tại từng ngã tư.

## q-cn-ol-tonghop-56

**Nguyên tắc chung**

1. Mỗi giao diện một địa chỉ, **không trùng** trong cùng phạm vi.
2. Các máy cùng một mạng có **cùng phần mạng**.
3. Router có một địa chỉ ở mỗi mạng nó nối vào.
4. Không gán địa chỉ mạng và địa chỉ quảng bá cho máy.

**Chọn dải địa chỉ theo tình huống**

| Tình huống | Địa chỉ dùng |
|---|---|
| Không nối Internet | Tự chọn, nên dùng dải cục bộ |
| Nối trực tiếp Internet | Địa chỉ công cộng do nhà cung cấp cấp |
| Nối qua NAT hoặc proxy | Dải **cục bộ** bên trong, một vài địa chỉ công cộng bên ngoài |

Ba dải cục bộ: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16.

## q-cn-ol-tonghop-57

| Lớp | Bit đầu | Byte đầu | Mặt nạ | Số máy mỗi mạng |
|---|---|---|---|---|
| A | 0 | 1 – 126 | /8 | $2^{24}-2\approx16{,}7$ triệu |
| B | 10 | 128 – 191 | /16 | $2^{16}-2=65534$ |
| C | 110 | 192 – 223 | /24 | $2^8-2=254$ |
| D | 1110 | 224 – 239 | | Địa chỉ đa hướng |
| E | 1111 | 240 – 255 | | Dự trữ |

Byte đầu 127 dành cho địa chỉ quay vòng của chính máy.

**Ưu điểm:** đơn giản, nhìn byte đầu là biết ngay phần mạng, không cần gửi kèm mặt nạ.

**Nhược điểm:** cứng nhắc và lãng phí. Công ty có 1000 máy: lớp C chỉ có 254, không đủ; lớp B có 65534, bỏ phí hơn 64000 địa chỉ.

**Giải pháp thay thế:** CIDR, cho phép phần mạng dài bất kỳ. Công ty trên dùng /22 với $2^{10}-2=1022$ địa chỉ là vừa.

## q-cn-ol-tonghop-58

**Subnetting** là chia một mạng lớn thành nhiều mạng nhỏ bằng cách **mượn bit của phần máy** làm phần mạng con.

```svg
<svg viewBox="0 0 560 130" width="560" height="130"><text x="0" y="36">Trước</text><rect class="on" x="80" y="14" width="300" height="34"/><rect class="dim" x="380" y="14" width="160" height="34"/><text x="230" y="36" text-anchor="middle">phần mạng 24 bit</text><text x="460" y="36" text-anchor="middle">máy 8 bit</text><text x="0" y="96">Sau</text><rect class="on" x="80" y="74" width="300" height="34"/><rect class="ok" x="380" y="74" width="50" height="34"/><rect class="dim" x="430" y="74" width="110" height="34"/><text x="230" y="96" text-anchor="middle">phần mạng 24 bit</text><text x="405" y="96" text-anchor="middle">2 bit</text><text x="485" y="96" text-anchor="middle">máy 6 bit</text></svg>
```

**Các bước**

1. Cần $N$ mạng con: tìm $k$ nhỏ nhất với $2^k\ge N$.
2. Mặt nạ mới: tiền tố cũ cộng $k$.
3. Bước nhảy: $2^{\text{số bit máy còn lại}}$.
4. Liệt kê các mạng con.

**Ví dụ:** chia 192.168.1.0/24 thành 4 mạng. $k=2$, mặt nạ /26, bước nhảy 64: .0, .64, .128, .192. Mỗi mạng 62 máy.

**Lợi ích:** giảm miền quảng bá, tách phòng ban, dùng địa chỉ tiết kiệm.

## q-cn-ol-tonghop-59

**Supernetting** ngược với subnetting: gộp nhiều mạng nhỏ **liền kề** thành một mạng lớn, bằng cách trả bớt bit phần mạng cho phần máy.

**Ví dụ:** gộp bốn mạng 192.168.4.0/24 đến 192.168.7.0/24.

| Mạng | Byte thứ ba |
|---|---|
| 192.168.4.0 | 000001**00** |
| 192.168.5.0 | 000001**01** |
| 192.168.6.0 | 000001**10** |
| 192.168.7.0 | 000001**11** |

6 bit đầu giống nhau, 2 bit cuối chạy đủ. Gộp thành **192.168.4.0/22**.

**Điều kiện:** số mạng là lũy thừa của 2, liền nhau, và mạng đầu tiên chia hết cho số đó. Ở đây 4 chia hết cho 4.

- **Lợi ích:** bảng định tuyến từ 4 dòng còn 1 dòng.
- **Nhược điểm:** cần giao thức định tuyến hỗ trợ CIDR.

## q-cn-ol-tonghop-60

**Địa chỉ có cấu trúc thì định tuyến mới gọn.**

1. Địa chỉ IP gồm phần **mạng** và phần **máy**. Các máy cùng nơi có cùng phần mạng.
2. Router chỉ cần nhớ đường tới **mạng**, không cần nhớ từng máy.
3. Giao thức định tuyến trao đổi các **tiền tố mạng**, tính đường tốt nhất tới mỗi tiền tố.
4. Các mạng gần nhau còn được gộp thành một dòng, bảng càng nhỏ.

**Ví dụ:** mọi máy có địa chỉ 192.168.4.x đều nằm sau cùng một router. Một dòng 192.168.4.0/24 thay cho 254 dòng.

Vì thế khi một máy chuyển sang mạng khác, **địa chỉ IP của nó phải đổi**, còn địa chỉ MAC thì không.

## q-cn-ol-tonghop-61

| | Địa chỉ MAC | Địa chỉ IP |
|---|---|---|
| Kích thước | 48 bit | 32 bit |
| Gắn với | Card mạng | Vị trí trong mạng |
| Có cấu trúc để tìm đường | Không | Có |
| Phạm vi | Một chặng | Từ đầu đến cuối |
| Tầng | 2 | 3 |

**Liên hệ:** gói IP muốn đi qua một chặng phải nằm trong khung Ethernet, nên cần biết MAC của chặng kế tiếp.

### ARP: biết IP, tìm MAC

```mermaid
sequenceDiagram
    participant A as A (IP .10)
    participant M as Mọi máy trong LAN
    participant B as B (IP .20)
    A->>M: quảng bá: ai có IP .20?
    B->>A: tôi đây, MAC là bb-bb
    Note over A: lưu vào bảng ARP, lần sau khỏi hỏi
```

Nếu đích ở mạng khác, A hỏi MAC của **router** chứ không hỏi MAC của đích.

### RARP: biết MAC, tìm IP

Máy không có ổ đĩa vừa bật lên chỉ biết MAC của mình, hỏi máy chủ RARP để được cho IP. Ngày nay đã được thay bằng **DHCP**.

> **Sửa ghi chú gốc:** RARP nhận vào địa chỉ MAC và trả về địa chỉ IP của **chính máy hỏi**.

## q-cn-ol-tonghop-62

**DNS** là hệ thống đổi tên miền dễ nhớ như `www.hust.edu.vn` thành địa chỉ IP. Đây là cơ sở dữ liệu **phân tán, phân cấp**, không máy chủ nào giữ toàn bộ.

```mermaid
flowchart TB
    R["Máy chủ gốc ."] --> V[".vn"]
    R --> C[".com"]
    V --> E["edu.vn"] --> H["hust.edu.vn"] --> W["www → địa chỉ IP"]
```

- Chạy trên **UDP cổng 53**.
- Kết quả được **lưu đệm** một thời gian để lần sau trả lời nhanh.
- Bản ghi hay gặp: A là IPv4, AAAA là IPv6, MX là máy chủ thư, NS là máy chủ tên miền, CNAME là tên khác.

**Vì sao phân tán:** một máy chủ duy nhất sẽ quá tải, ở xa nhiều người dùng, và hỏng là cả Internet mất tên miền.

## q-cn-ol-tonghop-63

**NAT** đổi địa chỉ IP trên gói khi đi qua router, thường là từ địa chỉ cục bộ sang công cộng và ngược lại.

| Loại | Cách ánh xạ | Dùng khi |
|---|---|---|
| **Tĩnh** | Một cục bộ ↔ một công cộng, cố định | Máy chủ cần truy cập từ ngoài |
| **Động** | Lấy địa chỉ rỗi trong một nhóm công cộng | Nhiều máy, ít khi dùng cùng lúc |
| **Nạp chồng (PAT)** | Nhiều cục bộ ↔ **một** công cộng, phân biệt bằng **cổng** | Mạng gia đình, công ty |

**Ví dụ nạp chồng:**

| Bên trong | Bên ngoài |
|---|---|
| 192.168.1.10 : 5000 | 2.2.2.2 : 20001 |
| 192.168.1.11 : 5000 | 2.2.2.2 : 20002 |

- **Lợi ích:** tiết kiệm địa chỉ IPv4, che cấu trúc mạng bên trong.
- **Hạn chế:** máy ngoài khó chủ động kết nối vào, router tốn công xử lý.

## q-cn-ol-tonghop-64

Mỗi đường truyền có **MTU**, kích thước gói lớn nhất. Gói lớn hơn thì router cắt thành mảnh, **máy đích** ghép lại.

| Trường | Vai trò |
|---|---|
| Identification | Các mảnh cùng gói có chung số |
| Cờ DF | Bằng 1 là cấm cắt. Gói quá lớn sẽ bị hủy và báo ICMP |
| Cờ MF | Bằng 1 là còn mảnh sau |
| Offset | Vị trí trong gói gốc, đơn vị **8 byte** |

**Ví dụ:** gói 4000 byte qua đường MTU 1500.

1. Dữ liệu: $4000-20=3980$ byte.
2. Mỗi mảnh chở tối đa $1500-20=1480$ byte, chia hết cho 8.

| Mảnh | Dữ liệu | Offset | MF |
|---|---|---|---|
| 1 | 1480 | 0 | 1 |
| 2 | 1480 | 185 | 1 |
| 3 | 1020 | 370 | 0 |

Kiểm tra: $1480+1480+1020=3980$.

## q-cn-ol-tonghop-65

| Nhóm | Trường | Kích thước | Ý nghĩa |
|---|---|---|---|
| Mô tả gói | Version | 4 bit | Phiên bản IP |
| | Header length | 4 bit | Độ dài tiêu đề, đơn vị 4 byte |
| | DS | 8 bit | Mức ưu tiên cho QoS |
| | Length | 16 bit | Độ dài cả gói |
| Phân mảnh | Identifier | 16 bit | Mảnh thuộc gói nào |
| | Flags | 3 bit | DF, MF |
| | Offset | 13 bit | Vị trí mảnh, đơn vị 8 byte |
| Điều khiển | TTL | 8 bit | Mỗi router trừ 1, về 0 thì hủy |
| | Protocol | 8 bit | Giao cho TCP, UDP hay ICMP |
| | Checksum | 16 bit | Kiểm lỗi tiêu đề |
| Địa chỉ | Source, Destination | 32 bit mỗi cái | Nguồn và đích |
| Mở rộng | Options | thay đổi | Ít dùng |

**Hai câu hay hỏi thêm**

- *TTL để làm gì?* Ngăn gói chạy mãi khi có vòng lặp định tuyến.
- *Vì sao mỗi router phải tính lại checksum?* Vì TTL đã thay đổi.

## q-cn-ol-tonghop-66

**ICMP** là giao thức tầng mạng giúp IP **báo lỗi và kiểm tra** tình trạng mạng. Thông điệp ICMP nằm trong gói IP. ICMP chỉ thông báo, không sửa lỗi.

| Type | Tên | Khi nào |
|---|---|---|
| 0 | Echo Reply | Trả lời ping |
| 3 | Destination Unreachable | Không tới được mạng, máy hoặc cổng |
| 8 | Echo Request | Ping hỏi |
| 11 | Time Exceeded | TTL về 0 |

**Hai công cụ dùng ICMP:** `ping` kiểm tra có thông không và đo RTT, `traceroute` liệt kê các router trên đường.

## q-cn-ol-tonghop-67

**Mẹo của traceroute:** cố tình cho gói "chết" ở từng router để router đó lộ diện.

```mermaid
sequenceDiagram
    participant A as Máy gửi
    participant R1 as Router 1
    participant R2 as Router 2
    participant B as Đích
    A->>R1: TTL = 1
    R1->>A: Time Exceeded, tôi là R1
    A->>R1: TTL = 2
    R1->>R2: TTL = 1
    R2->>A: Time Exceeded, tôi là R2
    A->>B: TTL = 3, tới nơi
    B->>A: trả lời, kết thúc
```

1. Gửi gói với TTL = 1, rồi 2, 3, …
2. Gói thứ $n$ tới router thứ $n$ thì TTL về 0. Router **hủy gói** và gửi ICMP **type 11, code 0** kèm địa chỉ của nó.
3. Máy gửi lấy thời điểm nhận trừ thời điểm gửi để ra **RTT** tới router đó.
4. Tới đích thì đích trả lời kiểu khác, máy gửi biết mà dừng. Bản dùng UDP nhận *Port Unreachable*, bản dùng ICMP nhận *Echo Reply*.

Mỗi TTL thường gửi 3 gói nên màn hình hiện 3 giá trị thời gian. Dấu `*` là router không trả lời.

## q-cn-ol-tonghop-68

| Cột | Ý nghĩa | Ví dụ |
|---|---|---|
| **Destination** | Mạng đích và mặt nạ | 192.168.4.0/24 |
| **Outgoing port** | Cổng ra của router này | eth1 |
| **Next hop** | Địa chỉ router kế tiếp | 10.0.0.2 |
| **Cost** | Chi phí tới đích | 2 chặng |

**Cách dùng:** lấy địa chỉ đích của gói so với từng dòng, chọn dòng khớp có **tiền tố dài nhất**. Dòng 0.0.0.0/0 là tuyến mặc định, khớp mọi địa chỉ nhưng ưu tiên thấp nhất.

Mạng nối trực tiếp thì không có next hop, chi phí 0.

## q-cn-ol-tonghop-69

### a) Bellman-Ford

$$d_x(y)=\min_v\{c(x,v)+d_v(y)\}$$

Đọc là: chi phí từ $x$ tới $y$ bằng nhỏ nhất, xét mọi hàng xóm $v$, của chi phí sang $v$ cộng chi phí từ $v$ tới $y$.

1. Mỗi nút giữ bảng khoảng cách của mình.
2. Gửi bảng cho hàng xóm.
3. Nhận bảng của hàng xóm thì tính lại theo công thức. Có thay đổi thì gửi tiếp.

**Ví dụ:** x có hàng xóm A chi phí 2, B chi phí 5. A báo tới y hết 7, B báo hết 1. $d_x(y)=\min(2+7,\ 5+1)=6$, đi qua B.

**Nhược điểm:** hội tụ chậm, có thể **đếm tới vô cùng** khi liên kết hỏng.

### b) Dijkstra

Mỗi nút biết **toàn bộ sơ đồ** rồi tự tính.

1. Chi phí tới chính mình là 0, tới hàng xóm là chi phí liên kết, còn lại là vô cùng.
2. Chọn nút chưa chốt có chi phí nhỏ nhất, **chốt** nó.
3. Với mỗi hàng xóm $v$ của nút $w$ vừa chốt: $D(v)=\min(D(v),\ D(w)+c(w,v))$.
4. Lặp tới khi chốt hết.

**Ví dụ:** từ A, các cạnh A–B 2, A–E 1, E–D 2, D–C 1, B–C 8, E–C 6.

| Bước | Chốt | B | C | D | E |
|---|---|---|---|---|---|
| 0 | A | 2 | ∞ | ∞ | 1 |
| 1 | E | 2 | 7 | 3 | |
| 2 | B | | 7 | 3 | |
| 3 | D | | 4 | | |
| 4 | C | | | | |

| | Bellman-Ford | Dijkstra |
|---|---|---|
| Cần biết | Bảng của hàng xóm | Toàn bộ sơ đồ |
| Giao thức | RIP | OSPF |

## q-cn-ol-tonghop-70

Định tuyến **nội miền** hoạt động bên trong một hệ tự trị, tức mạng do một tổ chức quản lý.

| Giao thức | Loại | Thuật toán | Đặc điểm |
|---|---|---|---|
| **RIP** | Véc tơ khoảng cách | Bellman-Ford | Chi phí là số chặng, tối đa 15. Dễ cài, hợp mạng nhỏ |
| **OSPF** | Trạng thái liên kết | Dijkstra | Chi phí theo băng thông, hội tụ nhanh, chia vùng cho mạng lớn |
| **IS-IS** | Trạng thái liên kết | Dijkstra | Hay dùng ở nhà mạng |
| **IGRP, EIGRP** | Véc tơ khoảng cách cải tiến | | Của Cisco |

## q-cn-ol-tonghop-71

Định tuyến **liên miền** nối các hệ tự trị với nhau. Giao thức duy nhất dùng trên Internet là **BGP phiên bản 4**.

| | Nội miền | Liên miền |
|---|---|---|
| Phạm vi | Trong một tổ chức | Giữa các tổ chức |
| Mục tiêu | Đường **ngắn nhất** | Theo **chính sách**, hợp đồng |
| Giao thức | RIP, OSPF | **BGP** |

BGP là giao thức **véc tơ đường đi**: mỗi thông báo ghi cả danh sách hệ tự trị đã đi qua, nhờ vậy thấy số của mình trong danh sách là biết có vòng lặp và bỏ qua. BGP chạy trên TCP cổng 179.

- **eBGP:** giữa hai hệ tự trị khác nhau.
- **iBGP:** giữa các router biên trong cùng một hệ tự trị.

## q-cn-ol-tonghop-72

IP không bảo đảm gói tới nơi, và không biết gói thuộc ứng dụng nào. Giải pháp là thêm **lớp giao vận** ở trên IP, chỉ cài ở **hai máy đầu cuối**, không cần sửa router.

```mermaid
flowchart TB
    A["Ứng dụng: Web, thư, thoại"] --> B["Lớp giao vận: TCP hoặc UDP"] --> C["IP: chỉ lo đưa gói tới máy"]
```

- Ứng dụng cần chắc chắn chọn **TCP**.
- Ứng dụng cần nhanh chọn **UDP**.

Phần phức tạp nằm ở hai đầu, lõi mạng giữ đơn giản. Đây là nguyên tắc thiết kế quan trọng của Internet.

## q-cn-ol-tonghop-73

Lớp host-to-host lấp khoảng trống giữa ứng dụng và IP:

1. **Ghép kênh và phân kênh:** nhiều ứng dụng trên một máy cùng dùng một đường IP, phân biệt bằng số hiệu cổng.
2. **Tăng độ tin cậy:** đánh số, báo nhận, phát lại gói mất. TCP có, UDP không.
3. **Kiểm soát luồng:** không gửi nhanh hơn sức nhận của bên kia.
4. **Kiểm soát tắc nghẽn:** không gửi nhanh hơn sức chịu của mạng.

IP lo từ **máy tới máy**, lớp này lo từ **tiến trình tới tiến trình**.

## q-cn-ol-tonghop-74

**Ghép kênh** là gom dữ liệu của nhiều ứng dụng để gửi chung qua một tầng mạng.

1. Dữ liệu ứng dụng được cắt thành các đoạn.
2. Mỗi đoạn gắn **cổng nguồn** và **cổng đích**, mỗi cổng 16 bit.
3. Bên nhận đọc cổng đích để trao cho đúng ứng dụng, gọi là phân kênh.

**Socket** là điểm nối giữa ứng dụng và tầng giao vận, xác định bởi **địa chỉ IP và cổng**.

| | UDP | TCP |
|---|---|---|
| Phân kênh dựa vào | IP đích, cổng đích | Cả bốn: IP nguồn, cổng nguồn, IP đích, cổng đích |

**Ví dụ:** hai máy cùng truy cập Web cổng 80. Máy chủ vẫn phân biệt được vì IP nguồn hoặc cổng nguồn khác nhau, mỗi kết nối có một socket riêng.

## q-cn-ol-tonghop-75

**ARQ** là cơ chế tự động phát lại: bên nhận báo nhận, bên gửi không thấy báo nhận thì gửi lại. Nhờ đó phát hiện được gói lỗi, gói mất, sắp lại thứ tự và điều khiển luồng.

| | Stop-and-wait | Go-back-N | Selective Repeat |
|---|---|---|---|
| Số gói gửi khi chưa có ACK | 1 | tới N | tới N |
| Khi một gói lỗi | Gửi lại gói đó | Gửi lại từ gói đó **trở đi** | Chỉ gửi lại **đúng gói đó** |
| Bộ đệm bên nhận | Không cần | Không cần | Cần |

### Hiệu suất

Gọi $T$ là thời gian phát một gói, $RTT$ là trễ hai chiều, $p$ là xác suất gói lỗi, $W$ là cửa sổ, và $a=\dfrac{RTT}T$. Bỏ qua thời gian phát ACK và lấy time-out bằng đúng một RTT.

**Stop-and-wait:** mỗi lần gửi tốn $T+RTT$, trung bình phải gửi $\dfrac1{1-p}$ lần.

$$\eta_{SW}=\frac{1-p}{1+a}$$

**Selective Repeat:**

$$\eta_{SR}=\begin{cases}1-p & W\ge1+a\\\dfrac{W(1-p)}{1+a} & W<1+a\end{cases}$$

**Go-back-N:** khi cửa sổ đủ lớn, mỗi lần lỗi phải gửi lại cả $1+a$ gói đang trên đường.

$$\eta_{GBN}=\frac{1-p}{1+a\,p}\quad(W\ge1+a)$$

**Thử số:** $T=1$ ms, $RTT=9$ ms nên $a=9$, $p=0{,}1$, $W\ge10$.

| Phương pháp | Hiệu suất |
|---|---|
| Stop-and-wait | $\dfrac{0{,}9}{10}=9\%$ |
| Go-back-N | $\dfrac{0{,}9}{1+0{,}9}\approx47\%$ |
| Selective Repeat | $90\%$ |

## q-cn-ol-tonghop-76

**UDP** là giao thức giao vận **không kết nối**: có dữ liệu là gửi ngay, không bắt tay, không báo nhận.

```svg
<svg viewBox="0 0 520 110" width="520" height="110"><rect class="on" x="0" y="10" width="125" height="36"/><rect class="on" x="125" y="10" width="125" height="36"/><rect class="on" x="250" y="10" width="125" height="36"/><rect class="on" x="375" y="10" width="125" height="36"/><text x="62" y="33" text-anchor="middle">Cổng nguồn</text><text x="187" y="33" text-anchor="middle">Cổng đích</text><text x="312" y="33" text-anchor="middle">Độ dài</text><text x="437" y="33" text-anchor="middle">Checksum</text><text class="i" x="250" y="68" text-anchor="middle">mỗi trường 16 bit, tổng tiêu đề 8 byte, sau đó là dữ liệu</text></svg>
```

| Ưu điểm | Nhược điểm |
|---|---|
| Nhanh, không mất thời gian thiết lập | Gói có thể mất |
| Tiêu đề chỉ 8 byte | Có thể sai thứ tự |
| Không giữ trạng thái, một máy chủ phục vụ được rất nhiều máy khách | Không kiểm soát luồng và tắc nghẽn |
| Hỗ trợ quảng bá, đa hướng | Ứng dụng phải tự xử lý lỗi |

**Dùng cho:** DNS, DHCP, thoại, video trực tiếp, trò chơi.

UDP vẫn có checksum để phát hiện lỗi, nhưng gặp gói lỗi thì chỉ bỏ, không xin gửi lại.

## q-cn-ol-tonghop-77

**TCP** là giao thức hướng kết nối, truyền **dòng byte tin cậy**.

### Thiết lập: 3 bước

SYN → SYN + ACK → ACK. Hai bên trao đổi số thứ tự khởi đầu và chuẩn bị bộ đệm.

### Hủy bỏ: 4 bản tin

```mermaid
sequenceDiagram
    participant A
    participant B
    A->>B: FIN
    B->>A: ACK
    B->>A: FIN
    A->>B: ACK
    Note over A: chờ một lúc rồi mới đóng hẳn
```

Mỗi chiều đóng riêng. A chờ thêm phòng khi ACK cuối bị mất.

### Bảo đảm tin cậy

| Cơ chế | Tác dụng |
|---|---|
| Đánh số thứ tự từng byte | Phát hiện mất, sắp lại thứ tự |
| Báo nhận ACK | Cho biết đang chờ byte nào |
| Checksum | Phát hiện lỗi |
| Time-out | Quá lâu không thấy ACK thì phát lại |
| 3 ACK trùng | Phát lại nhanh, không cần chờ time-out |

### Điều khiển luồng

Bên nhận báo chỗ trống qua trường **Receive Window**. Bên gửi không gửi quá số đó. Bảo vệ **bên nhận**.

### Điều khiển tắc nghẽn

Bên gửi tự giữ **cwnd**. Bảo vệ **mạng**.

- Slow Start: cwnd gấp đôi mỗi RTT tới khi chạm ssthresh.
- Tránh tắc nghẽn: cộng 1 MSS mỗi RTT.
- 3 ACK trùng: giảm một nửa. Time-out: về 1 MSS.

$$\text{Lượng gửi tối đa}=\min(cwnd,\ rwnd)$$

## q-cn-ol-tonghop-78

**Ý tưởng:** gửi liền nhiều gói không chờ từng ACK. Số gói gửi mà chưa được báo nhận không vượt quá **kích thước cửa sổ**.

```mang
Cửa sổ 4: đã báo nhận 1, 2. Đang gửi 3 đến 6
gói | !1 !2 *3 *4 *5 *6 ~7 ~8
Nhận ACK cho 3 và 4: cửa sổ trượt 2 ô, được gửi 7, 8
gói | !1 !2 !3 !4 *5 *6 *7 *8
```

1. Gói đã gửi nhưng chưa báo nhận được giữ trong bộ đệm, phòng khi phải gửi lại.
2. Nhận ACK thì xóa khỏi bộ đệm và trượt cửa sổ.
3. **Báo nhận gộp:** ACK cho byte $k$ nghĩa là đã nhận đủ mọi byte trước $k$.
4. Trong TCP, cửa sổ tính bằng **byte** và thay đổi theo Receive Window và cwnd.

**Chọn kích thước cửa sổ:** gọi $T_W$ là thời gian phát hết cửa sổ.

- $T_W<T_{gói}+RTT$: hết cửa sổ mà ACK chưa về, phải chờ, hiệu suất thấp.
- $T_W\ge T_{gói}+RTT$: phát liên tục, hiệu suất 100%.

**Ví dụ:** gói phát mất 1 ms, RTT 9 ms. Cần $W\ge10$ gói.

## q-cn-ol-tonghop-79

Mục này trong tài liệu gốc chỉ là ghi chú công thức. Trình bày lại và sửa một chỗ nhầm:

### Dải địa chỉ cục bộ

| Dải | Khoảng địa chỉ |
|---|---|
| 10.0.0.0/8 | 10.0.0.0 – 10.255.255.255 |
| **172**.16.0.0/12 | 172.16.0.0 – 172.31.255.255 |
| 192.168.0.0/16 | 192.168.0.0 – 192.168.255.255 |

Ghi chú gốc viết 178.16.0.0/12, đúng phải là **172.16.0.0/12**.

### Thời gian truyền với Stop-and-wait

$$T=\text{số khung}\times(T_{phát}+RTT)$$

$$T_{phát}=\frac{L_{khung}}R,\qquad\text{số khung}=\left\lceil\frac{L}{L_{khung}}\right\rceil$$

**Ví dụ:** tệp 10000 byte, khung 1000 byte, 1 Mbps, RTT 100 ms. Số khung 10, $T_{phát}=8$ ms, $T=10\cdot108=1080$ ms.

### Ghi chú về switch

Switch tầng 2 chỉ chuyển khung **trong cùng mạng cục bộ**. Muốn sang mạng khác phải qua router.

### Các ý chính của tầng ứng dụng nên ôn

- Mô hình khách – chủ và ngang hàng.
- HTTP: phương thức, mã trả lời, kết nối duy trì.
- DNS: phân giải đệ quy và tương tác, các loại bản ghi.
- Thư điện tử: SMTP để gửi, POP và IMAP để nhận.
- FTP: cổng 21 điều khiển, cổng 20 dữ liệu.
