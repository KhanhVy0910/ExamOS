## q-ktpm-maianh-p1-031

### Mạng công việc

```mermaid
flowchart LR
  A ==>|3| B
  B ==>|9| C
  C ==>|4| E
  A -->|8| D
  B -->|3| D
  D -->|6| E
  B -->|5| E
```

Mũi tên đậm là đường găng, tìm được ở dưới.

### Bước 1: tính thời điểm sớm nhất và muộn nhất

- **Sớm nhất:** đi từ trái sang, lấy giá trị **lớn nhất** trong các đường đến.
- **Muộn nhất:** đi từ phải về, lấy giá trị **nhỏ nhất** trong các đường đi.

| Đỉnh | Sớm nhất | Muộn nhất |
|---|---|---|
| A | 0 | 0 |
| B | 0 + 3 = 3 | min(12 − 9, 10 − 3, 16 − 5) = 3 |
| C | 3 + 9 = 12 | 16 − 4 = 12 |
| D | max(0 + 8, 3 + 3) = 8 | 16 − 6 = 10 |
| E | max(12 + 4, 8 + 6, 3 + 5) = 16 | 16 |

Dự án cần **16 tuần**.

### a) Độ chùng của từng hoạt động

$$\text{chùng}(i,j)=\text{muộn}(j)-\text{sớm}(i)-\text{thời gian}(i,j)$$

| Hoạt động | Tính | Độ chùng |
|---|---|---|
| AB | 3 − 0 − 3 | **0** |
| BC | 12 − 3 − 9 | **0** |
| CE | 16 − 12 − 4 | **0** |
| AD | 10 − 0 − 8 | 2 |
| DE | 16 − 8 − 6 | 2 |
| BD | 10 − 3 − 3 | 4 |
| BE | 16 − 3 − 5 | 8 |

### b) Đường găng

Là đường gồm toàn hoạt động có độ chùng 0: **A → B → C → E**, dài 16 tuần.

Kiểm tra lại bằng cách liệt kê mọi đường:

| Đường | Độ dài |
|---|---|
| A – B – C – E | 3 + 9 + 4 = **16** |
| A – D – E | 8 + 6 = 14 |
| A – B – D – E | 3 + 3 + 6 = 12 |
| A – B – E | 3 + 5 = 8 |

### c) Thêm một nhân viên

**i. Làm BE, giảm từ 5 còn 3 tuần.** BE không nằm trên đường găng, đường găng vẫn dài 16. Dự án giảm **0 tuần**.

**ii. Làm BC, giảm từ 9 còn 6 tuần.** Đường A – B – C – E còn 13 tuần. Lúc này đường dài nhất là A – D – E với 14 tuần. Dự án giảm 16 − 14 = **2 tuần**.

> **Dễ nhầm:** ở câu ii trả lời giảm 3 tuần. Rút ngắn đường găng thì đường khác có thể trở thành đường găng mới, phải tính lại đường dài nhất.

## q-ktpm-q100-p2-046

@như q-ktpm-maianh-p1-031

**Lưu ý về đáp án in trong nguồn:** nguồn ghi độ chùng theo từng **đường đi** là 8, 4 và 2, còn câu a hỏi theo từng **hoạt động**. Nguồn cũng ghi thời gian không đổi cho ý ii, điều này chỉ đúng với ý i.

## q-ktpm-exam20191-tl-001

*Đề không kèm đáp án chính thức. Dưới đây là lời giải đề xuất cho cả hai đề, vì hai đề dùng chung một mô tả.*

# Đề 1

### a) Ưu nhược điểm của chiến lược phát triển

Đưa ra bản tạm, lấy phản hồi rồi phát triển tiếp là chiến lược **làm mẫu tiến hóa**.

```mermaid
flowchart LR
  A[Bản tạm] --> B[Cửa hàng và khách dùng thử]
  B --> C[Thu phản hồi]
  C --> D[Cải tiến]
  D --> B
  D --> E[Bản hoàn chỉnh]
```

| Ưu điểm trong bài này | Nhược điểm trong bài này |
|---|---|
| Có ngay chỗ quảng bá sản phẩm, đúng điều quản lý cần | Bản tạm làm vội, cấu trúc xấu, càng vá càng khó bảo trì |
| Khách và các bộ phận dùng thật nên yêu cầu rõ dần | Khách tưởng bản tạm là bản cuối, đánh giá thấp cửa hàng |
| Phát hiện sớm hiểu nhầm, ít phải làm lại | Khó ước lượng thời gian và chi phí vì không biết dừng khi nào |
| Chia nhỏ rủi ro | Phần thanh toán và bảo mật không thể làm tạm bợ |

**Kết luận:** chiến lược phù hợp vì cần ra mắt nhanh và yêu cầu còn thay đổi. Nên giới hạn bản tạm ở phần **xem và tìm sản phẩm**, làm phần thanh toán cẩn thận ở các bản sau, và dành thời gian sắp xếp lại mã sau mỗi vòng.

### b) Quy tắc thiết kế và màn hình kết xuất đơn hàng

**Ba quy tắc vàng khi thiết kế giao diện:**

1. **Để người dùng kiểm soát:** cho hủy, quay lại, không ép theo một trình tự cứng.
2. **Giảm tải trí nhớ:** hiện sẵn lựa chọn, có giá trị mặc định, không bắt nhớ mã.
3. **Nhất quán:** cùng một kiểu nút, màu, vị trí trên mọi màn hình.

**Màn hình đề xuất:**

```svg
<svg viewBox="0 0 660 390" width="660" height="390" role="img" aria-label="Phác thảo màn hình kết xuất đơn hàng"><rect class="c" x="2" y="2" width="656" height="386" rx="8"/><rect class="dim" x="2" y="2" width="656" height="38" rx="8"/><text x="16" y="27">BKStore, bộ phận giao hàng</text><text x="644" y="27" text-anchor="end">Đăng xuất</text><text class="b" x="16" y="68">Kết xuất danh sách đơn hàng</text><text class="cap" x="16" y="96">Trạng thái</text><rect class="c" x="16" y="104" width="196" height="30" rx="4"/><text x="26" y="124">Chờ giao ▾</text><text class="cap" x="232" y="96">Loại mặt hàng</text><rect class="c" x="232" y="104" width="196" height="30" rx="4"/><text x="242" y="124">Tất cả ▾</text><text class="cap" x="448" y="96">Khu vực giao hàng</text><rect class="c" x="448" y="104" width="196" height="30" rx="4"/><text x="458" y="124">Hai Bà Trưng ▾</text><text class="cap" x="16" y="160">Ngày đặt, từ ngày</text><rect class="c" x="16" y="168" width="196" height="30" rx="4"/><text x="26" y="188">01/01/2020</text><text class="cap" x="232" y="160">Đến ngày</text><rect class="c" x="232" y="168" width="196" height="30" rx="4"/><text x="242" y="188">13/01/2020</text><rect class="c" x="448" y="168" width="90" height="30" rx="4"/><text x="493" y="188" text-anchor="middle">Xóa lọc</text><rect class="ok" x="554" y="168" width="90" height="30" rx="4"/><text x="599" y="188" text-anchor="middle">Tìm</text><rect class="dim" x="16" y="216" width="628" height="28"/><text x="26" y="235">Mã đơn</text><text x="126" y="235">Ngày đặt</text><text x="236" y="235">Mặt hàng</text><text x="366" y="235">Khu vực</text><text x="516" y="235">Trạng thái</text><text x="26" y="266">DH0012</text><text x="126" y="266">10/01/2020</text><text x="236" y="266">Sách</text><text x="366" y="266">Hai Bà Trưng</text><text x="516" y="266">Chờ giao</text><path class="z" d="M16 278H644"/><text x="26" y="298">DH0015</text><text x="126" y="298">12/01/2020</text><text x="236" y="298">Văn phòng phẩm</text><text x="366" y="298">Hai Bà Trưng</text><text x="516" y="298">Chờ giao</text><path class="z" d="M16 310H644"/><text class="cap" x="16" y="360">Tìm thấy 2 đơn hàng</text><rect class="c" x="430" y="340" width="100" height="32" rx="4"/><text x="480" y="361" text-anchor="middle">In</text><rect class="ok" x="544" y="340" width="100" height="32" rx="4"/><text x="594" y="361" text-anchor="middle">Xuất Excel</text></svg>
```

| Thành phần | Loại | Quy định |
|---|---|---|
| Trạng thái | Danh sách chọn | Tất cả, chờ xác nhận, chờ giao, hoàn tất |
| Loại mặt hàng | Danh sách chọn | Lấy từ danh mục sản phẩm |
| Từ ngày, đến ngày | Ô chọn ngày | Từ ngày phải ≤ đến ngày, sai thì báo ngay cạnh ô |
| Khu vực | Danh sách chọn | Các quận, huyện trong thành phố |
| Tìm | Nút | Hiện kết quả ở bảng bên dưới |
| Xuất Excel | Nút | Mờ đi khi chưa có kết quả |

### c) Kiểm thử phân lớp tương đương

Gọi $n$ là số loại sản phẩm, $v$ là giá trị đơn hàng.

| Lớp | Điều kiện | Kết quả |
|---|---|---|
| L1 | 1 ≤ n < 3 | 1 điểm |
| L2 | n ≥ 3 và 0 < v < 500.000 | 2 điểm |
| L3 | n ≥ 3 và 500.000 ≤ v < 1.600.000 | 3 điểm |
| L4 | n ≥ 3 và v ≥ 1.600.000 | 4 điểm |
| L5, không hợp lệ | n ≤ 0 | Báo lỗi |
| L6, không hợp lệ | v ≤ 0 | Báo lỗi |

Mỗi lớp lấy **một** đại diện:

| Ca | n | v | Mong đợi |
|---|---|---|---|
| 1 | 2 | 300.000 | 1 |
| 2 | 4 | 300.000 | 2 |
| 3 | 4 | 1.000.000 | 3 |
| 4 | 4 | 2.000.000 | 4 |
| 5 | 0 | 300.000 | Báo lỗi |
| 6 | 4 | −1 | Báo lỗi |

Tối thiểu là 4 ca cho phần hợp lệ, thêm 2 ca không hợp lệ.

**Nhược điểm trong bài này:** đại diện thường nằm giữa lớp nên không bắt được lỗi ở **biên**. Ví dụ lập trình viên viết `v <= 500000` thay vì `v < 500000` thì cả 6 ca vẫn đạt. Cần bổ sung phân tích giá trị biên: $n=2,3$ và $v=499.999$; $500.000$; $1.599.999$; $1.600.000$.

# Đề 2

### a) Yêu cầu chức năng và phi chức năng

| | Chức năng | Phi chức năng |
|---|---|---|
| Trả lời câu hỏi | Hệ thống **làm gì** | Hệ thống làm **tốt đến mức nào** |
| Ví dụ | Cho tìm kiếm sản phẩm | Phục vụ 24/7 |
| Kiểm tra | Có hay không có | Đo bằng chỉ số |

**Tác nhân:** khách hàng, bộ phận giao hàng, bộ phận bán hàng, quản trị hệ thống, hệ thống thanh toán của ngân hàng.

| Tác nhân | Yêu cầu chức năng |
|---|---|
| Khách hàng | Xem, tìm sản phẩm; quản lý giỏ hàng; đăng ký, đăng nhập; đặt hàng, thanh toán; đổi ngôn ngữ; tích điểm |
| Giao hàng | Xác nhận đơn; kết xuất danh sách đơn; cập nhật hoàn tất |
| Bán hàng | Cập nhật tồn kho; thêm, ẩn sản phẩm; thống kê doanh thu tháng |
| Quản trị | Quản lý tài khoản; cấu hình website |
| Ngân hàng | Kiểm tra tài khoản, thực hiện thanh toán |

**Yêu cầu phi chức năng:**

- **Sẵn sàng:** hoạt động 24/7.
- **Tương thích:** hiển thị tốt trên mọi kích thước màn hình, kể cả điện thoại.
- **Bảo mật:** mã hóa thông tin khách trước khi lưu và truyền; nhân viên phải xác thực.
- **Thời gian xử lý:** đơn được xử lý trong 1 đến 3 ngày.

### b) Phân tích cấu trúc và phân tích hướng đối tượng

| | Cấu trúc | Hướng đối tượng |
|---|---|---|
| Đơn vị chia nhỏ | Chức năng, tiến trình | Đối tượng, lớp |
| Dữ liệu và xử lý | Tách rời | Gói chung trong lớp |
| Mô hình chính | Luồng dữ liệu, thực thể – quan hệ | Use case, lớp, tuần tự, hoạt động |
| Khi yêu cầu đổi | Dễ phải sửa nhiều chỗ | Thường chỉ sửa trong một số lớp |

**Biểu đồ hoạt động cho chức năng thanh toán:**

```mermaid
flowchart TB
  S((Bắt đầu)) --> A[Khách chọn thanh toán giỏ hàng]
  A --> B{Đã đăng nhập?}
  B -->|Chưa| C[Đăng nhập hoặc đăng ký]
  C --> D[Nhập thông tin giao hàng]
  B -->|Rồi| D
  D --> E{Phương thức?}
  E -->|Khi giao hàng| I[Hệ thống ghi nhận đơn]
  E -->|Trực tuyến| F[Nhập thông tin ngân hàng]
  F --> G[Hệ thống mã hóa, gửi tới ngân hàng]
  G --> H{Thanh toán được?}
  H -->|Không| E
  H -->|Được| I
  I --> K[Cộng điểm thưởng]
  K --> L{Có email?}
  L -->|Có| M[Gửi thông tin đơn và ngày giao]
  L -->|Không| N((Kết thúc))
  M --> N
```

### c) Kiểm thử đường cơ sở

**Bước 1: đánh số và vẽ đồ thị luồng điều khiển.**

```mermaid
flowchart TB
  A["1: t = 0"] --> B{"2: n chẵn?"}
  B -->|Đúng| C{"3: a = 4?"}
  C -->|Đúng| D["4: t = 2"]
  C -->|Sai| E{"5: a = 6?"}
  E -->|Đúng| F["6: t = 3"]
  B -->|Sai| G{"7: i <= n?"}
  G -->|Đúng| H["8: t = t + i % 2, i++"]
  H --> G
  D --> Z["9: return t"]
  E -->|Sai| Z
  F --> Z
  G -->|Sai| Z
```

**Bước 2: tính độ phức tạp.** Có 4 nút quyết định là 2, 3, 5 và 7, nên $V(G)=4+1=5$. Cần 5 đường độc lập.

**Bước 3: chọn đường và dữ liệu.**

| Ca | Đường | n | a | Kết quả |
|---|---|---|---|---|
| 1 | 1-2-3-4-9 | 2 | 4 | 2 |
| 2 | 1-2-3-5-6-9 | 2 | 6 | 3 |
| 3 | 1-2-3-5-9 | 2 | 5 | 0 |
| 4 | 1-2-7-9 | −1 | 0 | 0 |
| 5 | 1-2-7-8-7-9 | 1 | 0 | 1 |

> **Dễ nhầm:** ca 4 cần n lẻ mà vòng lặp không chạy lần nào, nên phải lấy n lẻ và âm. Trong Java và C, $-1\%2=-1$, khác 0 nên đi vào nhánh lẻ.
>
> **Dễ nhầm:** đếm `switch` là một nút quyết định. Có 2 `case` thì tính là 2.

## q-ktpm-exam20231gk-010

*Lời giải này theo ghi chú chấm điểm viết tay của giảng viên trên đề.*

### Đọc kỹ phạm vi trước khi vẽ

Đề chỉ hỏi **quy trình quản lý đơn hàng**, do quản trị viên thực hiện. Phần khách tạo đơn đã xong từ trước.

| Tác nhân | Vai trò | Vì sao |
|---|---|---|
| Administrator | Chính | Đăng nhập, xử lý và cập nhật đơn |
| ZALO / MOMO | Phụ | Gửi kết quả thanh toán cho hệ thống |
| VIETTELPOST | Phụ | Gửi trạng thái giao hàng cho hệ thống |

### Biểu đồ use case

```uc
hệ thống | E-commerce
trái | Administrator
phải | ZALO / MOMO payment; VIETTELPOST
cột | Process Order
Administrator -- Process Order
ZALO / MOMO payment -- Process Order
VIETTELPOST -- Process Order
```

**Đăng nhập** là tiền điều kiện của use case, ghi ở phần đặc tả bên dưới.

### Thang điểm của giảng viên

| Bài làm | Điểm |
|---|---|
| Vẽ đúng 3 tác nhân | Đủ điểm |
| Vẽ thêm tác nhân Customer | Trừ 2,5 điểm |
| Hình vẽ khác | 0 điểm |

> **Dễ nhầm nhất:** thêm Customer vì đề có câu "khách có thể hủy đơn". Khách không thao tác qua use case Process Order, mà qua chức năng khác là *quản lý đơn hàng của khách*.

### Đặc tả use case

| Mục | Nội dung |
|---|---|
| **Tên** | Process Order |
| **Tác nhân chính** | Administrator |
| **Tác nhân phụ** | VIETTELPOST, hệ thống thanh toán ZALO / MOMO |
| **Tiền điều kiện** | Administrator đã đăng nhập |

**Luồng chính:**

| Bước | Thực hiện | Hành động |
|---|---|---|
| 1 | Admin | Chọn một đơn để xử lý |
| 2 | Hệ thống | Hiện thông tin đơn |
| 3 | Admin | Đổi trạng thái sang CONFIRMED nếu đơn đang là RECEIVED |
| 4 | Hệ thống | Lưu trạng thái CONFIRMED |
| 5 | Admin | Đổi trạng thái sang SHIPPED sau khi chuẩn bị hàng |
| 6 | Hệ thống | Lưu trạng thái |
| 7 | VIETTELPOST | Báo tình trạng giao hàng |
| 8 | Hệ thống | Đổi trạng thái sang DELIVERED |
| 9 | | Kết thúc |

**Luồng thay thế, khi đơn đang PENDING:**

| Bước | Tình huống | Xử lý |
|---|---|---|
| 4a – 6a | Nhận được tiền từ MOMO / ZALO trong 24 giờ | Đổi sang RECEIVED, quay lại bước 3 |
| 4b – 5b | Quá 24 giờ không nhận được tiền | Đổi sang CANCELED, kết thúc |

### Vòng đời đơn hàng để dễ nhớ

```mermaid
stateDiagram-v2
  [*] --> PENDING: chưa trả tiền
  [*] --> RECEIVED: tiền mặt hoặc đã trả
  PENDING --> RECEIVED: ZALO, MOMO báo đã trả
  PENDING --> CANCELED: quá 24 giờ
  RECEIVED --> CANCELED: khách hủy trong 1 giờ
  RECEIVED --> CONFIRMED: Admin
  CONFIRMED --> PREPARED: Admin
  PREPARED --> SHIPPED: Admin
  SHIPPED --> DELIVERED: VIETTELPOST báo
  DELIVERED --> [*]
  CANCELED --> [*]
```

### Bản chấm gốc

![Ghi chú chấm điểm của giảng viên](/kb-assets/ktpm/img-ktpm-exam20231-gk-p006.png)

![Đặc tả use case do giảng viên viết](/kb-assets/ktpm/img-ktpm-exam20231-gk-p007.png)

## q-ktpm-exam20211-021

*Đề không kèm đáp án chính thức. Đây là lời giải đề xuất.*

### Phân tích quan hệ

| Quan hệ | Loại | Vì sao |
|---|---|---|
| PlaceOrder và Payment | «include» | Đặt hàng **luôn** phải qua bước thanh toán |
| RegisterCustomer và PlaceOrder | «extend» | Tạo tài khoản là **tùy chọn**, không có vẫn đặt được |
| Cash, CreditCard và Payment | Kế thừa | Hai **cách làm cụ thể** của thanh toán |

### Biểu đồ

```uc
hệ thống | FastFood
trái | Khách hàng
cột | RegisterCustomer; PlaceOrder
cột | _; Payment
cột | Cash; CreditCard
Khách hàng -- RegisterCustomer
Khách hàng -- PlaceOrder
RegisterCustomer extend PlaceOrder
PlaceOrder include Payment
Cash kế thừa Payment
CreditCard kế thừa Payment
```

Chỉ vẽ những use case đề hỏi. Tìm sản phẩm, quản lý giỏ hàng có trong mô tả nhưng không thuộc use case đặt hàng.

### Cách nhớ chiều mũi tên

- **«include»:** từ use case chính chỉ tới phần **bắt buộc** phải gọi.
- **«extend»:** từ phần **thêm vào** chỉ ngược về use case chính.
- **Kế thừa:** từ con chỉ lên cha, tam giác rỗng ở phía cha.

> **Dễ nhầm:** vẽ PlaceOrder «include» RegisterCustomer. Khi đó khách nào cũng bị bắt tạo tài khoản, trái với đề.

## q-ktpm-exam20211-022

*Đề không kèm đáp án chính thức. Đây là lời giải đề xuất.*

| Mục | Nội dung |
|---|---|
| **Mã** | UC01 |
| **Tên** | PlaceOrder, đặt hàng |
| **Tác nhân chính** | Khách hàng |
| **Tác nhân phụ** | Ngân hàng, khi trả bằng thẻ |
| **Mô tả** | Khách đặt các món trong giỏ và chọn cách thanh toán |
| **Tiền điều kiện** | Giỏ hàng có ít nhất một sản phẩm |
| **Kích hoạt** | Khách bấm "Đặt hàng" |
| **Hậu điều kiện** | Đơn được lưu, giỏ hàng được làm trống |

### Luồng chính

| Bước | Thực hiện | Hành động |
|---|---|---|
| 1 | Khách hàng | Bấm "Đặt hàng" trong giỏ |
| 2 | Hệ thống | Hiện danh sách món, số lượng, tổng tiền và mẫu thông tin giao hàng |
| 3 | Khách hàng | Nhập họ tên, điện thoại, email, địa chỉ |
| 4 | Hệ thống | Kiểm tra thông tin hợp lệ |
| 5 | Khách hàng | Chọn phương thức thanh toán |
| 6 | Hệ thống | Gọi use case Payment |
| 7 | Hệ thống | Lưu đơn, làm trống giỏ |
| 8 | Hệ thống | Hiện mã đơn và gửi email xác nhận |

### Luồng thay thế và ngoại lệ

| Bước | Tình huống | Xử lý |
|---|---|---|
| 3a | Khách đã đăng nhập | Điền sẵn thông tin đã lưu, sang bước 4 |
| 3b | Khách muốn tạo tài khoản | Gọi RegisterCustomer rồi quay lại bước 3 |
| 4a | Thiếu hoặc sai thông tin | Báo lỗi cạnh ô sai, quay lại bước 3 |
| 4b | Có món vừa hết | Báo khách, đề nghị sửa giỏ, kết thúc |
| 6a | Thẻ bị từ chối | Báo lỗi, quay lại bước 5 |

**Dữ liệu vào:**

| Trường | Bắt buộc | Điều kiện |
|---|---|---|
| Họ tên | Có | Không trống |
| Điện thoại | Có | 10 chữ số |
| Email | Có | Đúng dạng email |
| Địa chỉ | Có | Có số nhà, đường, quận |

> **Mẹo lấy điểm:** luồng chính chỉ ghi trường hợp mọi thứ suôn sẻ. Mỗi bước có thể hỏng thì viết thành một dòng ở phần ngoại lệ, đánh số theo bước đó.

## q-ktpm-exam20211-023

*Đề không kèm đáp án chính thức. Đây là lời giải đề xuất.*

### Hướng làm

1. **Tìm phần chung.** Pizza và Drink cùng có name, description, category nên thêm lớp cha **Item**.
2. **Tìm quan hệ chứa.** OrderInfo gồm nhiều OrderItem, đơn bị xóa thì các dòng cũng mất: hợp thành.
3. **Tìm ai điều khiển.** PlaceOrderControl điều phối, tạo và cập nhật OrderInfo.

### Biểu đồ lớp

```mermaid
classDiagram
  class PlaceOrderControl {
    -sessionInfo
    +placeOrder(cart) OrderInfo
    +payOrder() boolean
    +updateOrder(items) void
  }
  class OrderInfo {
    -totalBill : double
    -date : Date
    -customerInfo : User
    -items : List~OrderItem~
    +addItem(item) void
    +removeItem(item) void
    +calculateTotal() double
  }
  class OrderItem {
    -item : Item
    -quantity : int
    -price : double
    +getSubTotal() double
  }
  class User {
    -userID : String
    -email : String
    -address : String
  }
  class Item {
    <<abstract>>
    #name : String
    #description : String
    #category : int
    #price : double
    +getPrice() double
  }
  class Pizza {
    -size : String
  }
  class Drink {
    -volume : int
  }
  PlaceOrderControl ..> OrderInfo : tạo, cập nhật
  User "1" -- "0..*" OrderInfo : đặt
  OrderInfo "1" *-- "1..*" OrderItem : gồm
  OrderItem "0..*" --> "1" Item : là món
  Item <|-- Pizza
  Item <|-- Drink
```

### Giải thích quan hệ

| Quan hệ | Loại | Lý do |
|---|---|---|
| Item với Pizza, Drink | Kế thừa | Pizza *là một* Item |
| OrderInfo với OrderItem | Hợp thành | Dòng đơn không tồn tại ngoài đơn |
| OrderItem với Item | Liên kết | Xóa đơn thì món vẫn còn trong thực đơn |
| User với OrderInfo | Liên kết 1 – nhiều | Một người đặt nhiều đơn |
| PlaceOrderControl với OrderInfo | Phụ thuộc | Chỉ dùng khi xử lý, không giữ lâu dài |

> **Vì sao OrderItem có price riêng:** giá trong thực đơn có thể đổi, còn giá trong đơn đã đặt thì phải giữ nguyên.

## q-ktpm-exam20211-024

*Đề không kèm đáp án chính thức. Đây là lời giải đề xuất.*

### Vấn đề của cách viết thông thường

```java
if (type.equals("CASH")) { ... }
else if (type.equals("CREDIT")) { ... }
else if (type.equals("MOMO")) { ... }   // thêm mỗi cách trả tiền lại phải sửa lớp này
```

Mỗi lần thêm hình thức mới phải mở lại mã đang chạy tốt, dễ gây lỗi. Điều này vi phạm nguyên lý **mở – đóng**: nên mở để mở rộng, đóng với việc sửa.

### Giải pháp: đưa phần thay đổi ra sau một giao diện

Tạo giao diện chung `PaymentMethod`, mỗi hình thức là một lớp cài đặt. Đây là mẫu thiết kế **Strategy**.

```mermaid
classDiagram
  class PlaceOrderControl {
    -method : PaymentMethod
    +setPaymentMethod(m) void
    +payOrder(order) boolean
  }
  class PaymentMethod {
    <<interface>>
    +pay(amount) boolean
  }
  PlaceOrderControl o--> PaymentMethod
  PaymentMethod <|.. PayByCash
  PaymentMethod <|.. PayByCreditCard
  PaymentMethod <|.. PayByMoMo
  PaymentMethod <|.. PayByZalopay
```

```java
interface PaymentMethod {
    boolean pay(double amount);
}

class PayByCash implements PaymentMethod {
    public boolean pay(double amount) { return true; }   // thu tiền khi giao
}

class PayByMoMo implements PaymentMethod {
    public boolean pay(double amount) {
        // gọi API của MoMo
        return true;
    }
}

class PlaceOrderControl {
    private PaymentMethod method;
    void setPaymentMethod(PaymentMethod m) { method = m; }
    boolean payOrder(OrderInfo order) { return method.pay(order.calculateTotal()); }
}
```

### Lợi ích

- Thêm PayByZalopay chỉ cần **viết một lớp mới**, không sửa PlaceOrderControl.
- Mỗi hình thức nằm riêng nên dễ kiểm thử.
- PlaceOrderControl phụ thuộc vào giao diện, không phụ thuộc lớp cụ thể. Đây cũng là nguyên lý **đảo ngược phụ thuộc**.

## q-ktpm-exam20232-tl-001

### Đọc biểu đồ

```uc
hệ thống | Hệ thống
trái | X; Y
cột | A; B
X -- A
Y -- B
B kế thừa A
Y kế thừa X
```

### Suy luận từng bước

1. **B có liên kết riêng với Y.** Vậy cần một tác nhân đóng vai Y.
2. **B kế thừa A**, nên B thừa hưởng mọi quan hệ của A, trong đó có liên kết với X. Vậy cần thêm một tác nhân đóng vai X.
3. **Y kế thừa X**, nên Y làm được mọi việc của X. Vai X có thể do một X hoặc một Y đảm nhận.

### Kết luận

UC B cần **hai vai cùng lúc**: một vai X và một vai Y. Hai tổ hợp thỏa mãn:

- **X và Y**
- **Y và Y**, trong đó một Y đóng vai X

Viết gọn: $(X\lor Y)\land Y$.

> **Dễ nhầm:** trả lời chỉ có Y vì thấy Y nối trực tiếp với B. Làm vậy là quên phần thừa hưởng từ A.
>
> **Dễ nhầm:** cho rằng X và X cũng được. X là cha, không đóng được vai của Y.

## q-ktpm-exam20232-tl-002a

### Bước 1: tìm tác nhân

- **Khách hàng:** tìm, thêm vào giỏ, đặt hàng.
- **Người quản lý cửa hàng:** xác nhận đơn, tạo đơn cho khách mua trực tiếp.
- **Phần mềm thanh toán online:** xử lý thẻ ngân hàng.
- **ViettelPost:** nhận đơn để giao.

### Bước 2: vẽ biểu đồ

```uc
hệ thống | Đặt hàng
trái | Khách hàng
phải | Người quản lý; ViettelPost; Thanh toán online
cột | Tìm kiếm sản phẩm; Thêm sản phẩm vào giỏ; Cập nhật giỏ hàng; Đặt hàng
cột | Tạo đơn tại cửa hàng; Xác nhận đơn hàng; _; Thanh toán
Khách hàng -- Tìm kiếm sản phẩm
Khách hàng -- Thêm sản phẩm vào giỏ
Khách hàng -- Cập nhật giỏ hàng
Khách hàng -- Đặt hàng
Đặt hàng include Thanh toán
Người quản lý -- Tạo đơn tại cửa hàng
Người quản lý -- Xác nhận đơn hàng
ViettelPost -- Xác nhận đơn hàng
Thanh toán online -- Thanh toán
```

Biểu đồ này theo lời giải tham khảo của đề, thêm use case *Tạo đơn tại cửa hàng* vì đề có nói người quản lý tạo đơn khi khách mua trực tiếp.

### Vì sao vẽ như vậy

- **Đặt hàng «include» Thanh toán:** đặt hàng luôn phải qua thanh toán.
- **Xác nhận đơn hàng nối với ViettelPost:** xác nhận xong thì đơn được chuyển cho bên giao.
- **Không vẽ "Chọn hình thức thanh toán", "Nhập thông tin thẻ".** Đó là các hành động đơn lẻ bên trong use case Thanh toán.

> **Phân biệt:** use case là **chuỗi hành động** có kết quả trọn vẹn. Một cú bấm hay một ô nhập chỉ là hành động.
>
> **Mẹo:** không chắc thì hạn chế dùng «include» và «extend». Dùng sai bị trừ điểm nặng hơn là không dùng.

## q-ktpm-exam20232-tl-002b

### Hướng làm: đổi câu văn thành quan hệ

| Câu trong đề | Quan hệ |
|---|---|
| Cửa hàng bán DVD, CD, Book | Tất cả *là một* Media: kế thừa |
| DVD và CD đều là đĩa | Kế thừa qua lớp Disc |
| DVD và CD xem, nghe thử được | Cài đặt giao diện Playable |
| Sách có chương mẫu | Book **gồm** Chapter: hợp thành |
| CD gồm tối đa 10 track | CompactDisc **gồm** Track: hợp thành |
| Đơn hàng chứa các mặt hàng | Order liên kết với Media |
| Aims có hàm main dùng Order | Phụ thuộc |

### Biểu đồ lớp

```mermaid
classDiagram
  class Order {
    +addItem(mc) void
  }
  class Aims {
    +main(args) void
  }
  class Media {
    -title : String
    -category : String
    -cost : float
  }
  class Book {
    -authors : List~String~
  }
  class DigitalVideoDisc {
    -director : String
  }
  class Playable {
    <<interface>>
    +play() void
  }
  Aims ..> Order
  Order --> "0..*" Media
  Media <|-- Disc
  Media <|-- Book
  Disc <|-- DigitalVideoDisc
  Disc <|-- CompactDisc
  Playable <|.. DigitalVideoDisc
  Playable <|.. CompactDisc
  Book *--> "0..*" Chapter
  CompactDisc *--> "1..10" Track
```

### Cách chọn giữa bốn quan hệ

Xếp từ lỏng đến chặt:

| Quan hệ | Dấu hiệu | Ký hiệu |
|---|---|---|
| Phụ thuộc | Chỉ dùng tạm trong một hàm | Nét đứt, mũi tên |
| Liên kết | Giữ tham chiếu lâu dài | Nét liền |
| Kết tập | Chứa, nhưng phần tử sống độc lập được | Hình thoi rỗng |
| Hợp thành | Chứa, cha mất thì con mất theo | Hình thoi đặc |

> **Dễ nhầm:** để Book cài đặt Playable. Đề nói với sách khách chỉ xem chi tiết và chương mẫu, không phải nghe hay xem thử.

## q-ktpm-q100-p1-101

**Ý chính: lỗi lan theo các sản phẩm làm sau nó, càng để lâu càng nhiều chỗ phải sửa.**

```mermaid
flowchart LR
  A[Yêu cầu sai] --> B[Thiết kế sai] --> C[Mã sai] --> D[Ca kiểm thử sai] --> E[Tài liệu sai]
```

1. **Sửa nhiều chỗ hơn.** Một yêu cầu sai phát hiện sau khi lập trình phải sửa cả thiết kế, mã, ca kiểm thử và tài liệu.
2. **Phải kiểm thử lại.** Mỗi chỗ sửa có thể sinh lỗi mới, nên phải chạy lại các ca cũ.
3. **Khó tìm gốc.** Hệ thống đã lớn, các phần phụ thuộc nhau, người viết ban đầu có thể đã chuyển việc.
4. **Ảnh hưởng ra ngoài.** Đã bàn giao thì còn trễ hạn, ảnh hưởng người dùng và uy tín.

**Ví dụ:** hiểu nhầm "giảm giá theo tổng đơn" thành "giảm giá theo từng món". Phát hiện lúc họp yêu cầu thì sửa một câu. Phát hiện khi đã bán hàng thì phải sửa mã, sửa hóa đơn đã phát hành và hoàn tiền cho khách.

**Rút ra:** cần rà soát, kiểm chứng ngay ở từng giai đoạn, không dồn tới lúc kiểm thử.

## q-ktpm-q100-p1-102

**Có thể, nếu hai người xét ở hai mức khác nhau.**

Giả sử A và B là hai lớp nằm trong cùng mô-đun M:

```mermaid
flowchart LR
  subgraph M[Mô-đun M]
    A -->|phụ thuộc| B
  end
```

| Người | Nhìn ở mức | Phụ thuộc A – B là | Tính vào |
|---|---|---|---|
| Linh | Mô-đun M | Quan hệ **bên trong** M | Độ gắn kết của M |
| Hùng | Lớp A và lớp B | Quan hệ **giữa** hai lớp | Độ liên kết giữa A và B |

**Trả lời gọn trong 2 câu:** Có, vì gắn kết đo quan hệ bên trong một mô-đun còn liên kết đo quan hệ giữa các mô-đun, nên cùng một phụ thuộc có thể là "bên trong" ở mức này và "giữa" ở mức kia. Nếu cả hai cùng coi A và B là hai mô-đun riêng thì không được, khi đó phụ thuộc này chỉ thuộc về liên kết.

> **Lưu ý:** bài làm in trong nguồn trả lời "không khả thi" và chưa được chấm. Lập luận đó chỉ đúng khi hai người xét cùng một mức.

## q-ktpm-q100-p1-103

*Tệp nguồn không in được đoạn mã. Lời giải dùng một cài đặt giả định, khi làm bài phải theo đúng mã đề cho.*

```java
int soNamCho(int nam, int nu) {
    int a = 0, b = 0;
    if (nam < 20) a = 20 - nam;   // D1
    if (nu < 18)  b = 18 - nu;    // D2
    if (a > b) return a;          // D3
    return b;
}
```

### Đồ thị luồng điều khiển

```mermaid
flowchart TB
  A["a = 0, b = 0"] --> B{"D1: nam < 20?"}
  B -->|Đúng| C["a = 20 - nam"] --> D{"D2: nu < 18?"}
  B -->|Sai| D
  D -->|Đúng| E["b = 18 - nu"] --> F{"D3: a > b?"}
  D -->|Sai| F
  F -->|Đúng| G[return a]
  F -->|Sai| H[return b]
```

### a) Bao phủ lệnh

Mỗi **ô lệnh** phải được chạy ít nhất một lần.

| Ca | nam | nữ | a | b | Chạy qua | Kết quả |
|---|---|---|---|---|---|---|
| 1 | 17 | 16 | 3 | 2 | Hai lệnh gán, return a | 3 |
| 2 | 19 | 15 | 1 | 3 | return b | 3 |

**2 ca là đủ.** Không thể chỉ 1 ca vì mỗi lần chạy chỉ qua một lệnh return.

### b) Bao phủ nhánh

Mỗi điều kiện phải có cả **đúng** và **sai**.

| Ca | nam | nữ | D1 | D2 | D3 | Kết quả |
|---|---|---|---|---|---|---|
| 1 | 17 | 16 | Đúng | Đúng | Đúng | 3 |
| 2 | 22 | 20 | Sai | Sai | Sai | 0 |

**2 ca là đủ.**

> **Phân biệt:** bộ ca ở câu a chưa phủ hết nhánh, vì D1 và D2 đều chỉ có trường hợp đúng. Phủ nhánh thì luôn phủ lệnh, chiều ngược lại không đúng.

## q-ktpm-q100-p1-104

**Vì kiểm thử chỉ chạy chương trình với một số ít dữ liệu được chọn.**

### Không khẳng định được "hết lỗi"

1. **Không thử hết được.** Một hàm nhận hai số nguyên 32 bit đã có $2^{64}$ cặp đầu vào.
2. **Ca kiểm thử do người viết**, có thể bỏ sót tình huống. Thời gian và nguồn lực cũng có hạn.
3. **Môi trường thay đổi.** Chạy đúng trên máy này chưa chắc đúng trên máy khác.
4. **Phần mềm thay đổi.** Mỗi lần sửa có thể sinh lỗi mới.

Mọi ca đều đạt chỉ có nghĩa là *bộ ca này chưa tìm thấy lỗi*.

### Khẳng định được "có lỗi"

Chỉ cần **một** ca cho kết quả sai là chứng minh được chương trình có lỗi. Sửa lỗi đó thì số lỗi còn lại giảm.

> **Ví von:** thấy một con cá thì chắc chắn hồ có cá. Thả lưới mà không thấy con nào thì chưa kết luận được hồ không có cá.

**Rút ra:** mục tiêu của kiểm thử là **tìm ra lỗi**, nên ca tốt là ca có khả năng phát hiện lỗi cao.

## q-ktpm-q100-p1-105

**Đối chiếu đặc điểm dự án với điều kiện áp dụng của từng mô hình.**

### Sáu câu hỏi cần trả lời

| Câu hỏi | Gợi ý chọn |
|---|---|
| Yêu cầu rõ và ổn định chưa? | Rõ: thác nước. Mơ hồ: làm mẫu. Hay đổi: Agile |
| Rủi ro cao, hệ thống lớn? | Xoắn ốc |
| Cần dùng sớm một phần? | Tăng trưởng |
| Rất gấp, chia được mô-đun, đủ người? | RAD |
| Khách tham gia thường xuyên được không? | Không thì khó dùng Agile và làm mẫu |
| Tổ chức có đòi nhiều tài liệu, hợp đồng cứng? | Nghiêng về thác nước |

### Sơ đồ chọn nhanh

```mermaid
flowchart TB
  A{Yêu cầu rõ và ổn định?} -->|Có| B[Thác nước]
  A -->|Không| C{Rủi ro cao, quy mô lớn?}
  C -->|Có| D[Xoắn ốc]
  C -->|Không| E{Khách tham gia thường xuyên?}
  E -->|Có| F[Agile hoặc làm mẫu]
  E -->|Không| G[Tăng trưởng]
```

**Ví dụ:** ứng dụng bán hàng cho cửa hàng nhỏ, yêu cầu đổi liên tục, chủ cửa hàng gặp được hằng tuần thì hợp Agile. Phần mềm điều khiển thang máy, yêu cầu cố định, cần hồ sơ an toàn thì hợp thác nước.

**Kết luận:** không có mô hình tốt nhất, chỉ có mô hình ít rủi ro nhất cho dự án đang xét. Có thể kết hợp nhiều mô hình.
