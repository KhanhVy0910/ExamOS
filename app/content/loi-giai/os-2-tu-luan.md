## q-os-bank-300-086

**Đáp án: 1, tức bước Link.**

Đường đi từ mã nguồn tới tiến trình:

```mermaid
flowchart LR
  A[Mã nguồn] -->|Compile| B[File đối tượng]
  B -->|Link| C[File thực thi]
  C -->|Load| D[Chương trình trong bộ nhớ]
```

- **Compile** dịch mã nguồn, nhưng kết quả còn thiếu các hàm thư viện nên chưa chạy được.
- **Link** ghép các file đối tượng với thư viện, tạo ra file thực thi.
- **Load** nạp file thực thi đã có vào bộ nhớ.
- **Debug** là việc tìm lỗi, không tạo ra file thực thi.

> **Dễ nhầm:** chọn Compile. Sau Compile mới chỉ có file đối tượng.

## q-os-bank-300-087

**Đáp án: 4 thành phần.**

Xếp từ dưới lên:

1. **Phần cứng:** CPU, bộ nhớ, thiết bị vào ra.
2. **Hệ điều hành:** điều khiển và phân phối việc dùng phần cứng.
3. **Chương trình ứng dụng:** trình biên dịch, trình duyệt, cơ sở dữ liệu.
4. **Người dùng:** người, máy móc hoặc máy tính khác.

> **Nhớ:** hệ điều hành nằm giữa phần cứng và ứng dụng.

## q-os-bank-300-088

**Đáp án: 1 CPU chủ.**

- **Đa xử lý không đối xứng:** một CPU chủ giao việc và điều khiển, các CPU khác làm theo. Phải có ít nhất 1 CPU chủ thì hệ thống mới hoạt động.
- **Đa xử lý đối xứng:** các CPU ngang hàng, không có CPU chủ.

## q-os-bank-300-089

**Đáp án: 5 trạng thái.**

```mermaid
stateDiagram-v2
  direction LR
  [*] --> KhoiTao
  KhoiTao: Khởi tạo
  SanSang: Sẵn sàng
  ThucHien: Thực hiện
  ChoDoi: Chờ đợi
  KetThuc: Kết thúc
  KhoiTao --> SanSang: được nhận
  SanSang --> ThucHien: được cấp CPU
  ThucHien --> SanSang: hết lượt
  ThucHien --> ChoDoi: xin vào ra
  ChoDoi --> SanSang: vào ra xong
  ThucHien --> KetThuc: xong
  KetThuc --> [*]
```

| Trạng thái | Ý nghĩa |
|---|---|
| Khởi tạo | Đang được tạo lập |
| Sẵn sàng | Đủ mọi thứ, chỉ thiếu CPU |
| Thực hiện | Đang được CPU chạy lệnh |
| Chờ đợi | Đợi một sự kiện, ví dụ vào ra |
| Kết thúc | Đã chạy xong |

> **Dễ nhầm:** Sẵn sàng thiếu CPU, còn Chờ đợi thiếu sự kiện. Từ Chờ đợi không thể sang thẳng Thực hiện.

## q-os-bank-300-090

**Loại còn lại là hàng đợi thiết bị. Tổng cộng có 3 loại.**

| Hàng đợi | Chứa gì |
|---|---|
| Job-Queue | Mọi tiến trình trong hệ thống |
| Ready-Queue | Tiến trình trong bộ nhớ, đang đợi CPU |
| Device-Queue | Tiến trình đang đợi một thiết bị vào ra |

> **Nhớ:** mỗi thiết bị có một hàng đợi riêng, nhưng vẫn tính là một loại.

## q-os-bank-300-091

**Đáp án: 3 loại bộ điều phối.**

| Bộ điều phối | Việc làm | Tần suất |
|---|---|---|
| Dài hạn | Chọn công việc từ đĩa nạp vào bộ nhớ | Thưa |
| Ngắn hạn | Chọn tiến trình sẵn sàng để cấp CPU | Rất thường xuyên |
| Trung hạn | Đưa tiến trình tạm ra đĩa rồi nạp lại | Ở giữa |

## q-os-bank-300-092

**Đáp án: 5 tiêu chuẩn.**

| Tiêu chuẩn | Ý nghĩa | Mong muốn |
|---|---|---|
| Hiệu suất CPU | Tỉ lệ thời gian CPU bận | Cao |
| Thông lượng | Số tiến trình xong trong một đơn vị thời gian | Cao |
| Thời gian hoàn thành | Từ lúc đến tới lúc kết thúc | Thấp |
| Thời gian chờ đợi | Tổng thời gian nằm trong hàng đợi sẵn sàng | Thấp |
| Thời gian đáp ứng | Từ lúc yêu cầu tới lúc có phản hồi đầu tiên | Thấp |

> **Mẹo nhớ:** hai cái đầu càng cao càng tốt, ba cái sau đều là thời gian nên càng thấp càng tốt.

## q-os-bank-300-093

**Đáp án: 1 luồng.**

Luồng là đơn vị thật sự được CPU chạy. Một tiến trình phải có ít nhất một luồng thì mới chạy được lệnh. Tiến trình đa luồng có thêm các luồng khác dùng chung mã, dữ liệu và file mở.

## q-os-bank-300-094

**Đáp án: 3 trạng thái.**

Mô hình này chỉ giữ ba trạng thái khi tiến trình đang sống: **sẵn sàng**, **thực hiện**, **chờ đợi**.

> **Phân biệt:** mô hình đầy đủ có 5 trạng thái vì thêm **khởi tạo** và **kết thúc**. Đọc kỹ đề đang hỏi mô hình nào.

## q-os-bank-300-095

**Đáp án: 4 chuyển đổi.**

```mermaid
stateDiagram-v2
  direction LR
  SanSang: Sẵn sàng
  ThucHien: Thực hiện
  ChoDoi: Chờ đợi
  SanSang --> ThucHien: 1. được cấp CPU
  ThucHien --> SanSang: 2. hết lượt
  ThucHien --> ChoDoi: 3. xin vào ra
  ChoDoi --> SanSang: 4. vào ra xong
```

Ba trạng thái có 6 cặp chuyển có hướng, nhưng hai cặp không xảy ra:

- **Sẵn sàng → Chờ đợi:** muốn chờ vào ra thì phải đang chạy để phát ra yêu cầu.
- **Chờ đợi → Thực hiện:** xong vào ra phải quay lại hàng đợi sẵn sàng, đợi được cấp CPU.

## q-os-bank-300-096

**Đáp án: 1 tiến trình.**

Mỗi thời điểm một processor chỉ chạy được lệnh của một tiến trình. Các tiến trình khác nằm ở Sẵn sàng hoặc Chờ đợi. Cảm giác nhiều chương trình chạy cùng lúc là do CPU chuyển rất nhanh giữa chúng.

## q-os-bank-300-097

**Đáp án: 4 tiến trình.**

Mỗi processor chạy tối đa một tiến trình tại một thời điểm, nên 4 processor chạy tối đa 4. Nếu có ít hơn 4 tiến trình sẵn sàng thì con số thực tế nhỏ hơn.

## q-os-bank-300-098

**Đáp án: 1 bộ đếm lệnh.**

Mỗi luồng chạy tới một chỗ khác nhau trong mã, nên phải tự nhớ lệnh kế tiếp của mình.

| Riêng từng luồng | Chung cho cả tiến trình |
|---|---|
| Bộ đếm lệnh | Mã chương trình |
| Tập thanh ghi | Dữ liệu |
| Ngăn xếp | File đang mở |

## q-os-bank-300-099

$$\text{hoàn thành}=\text{kết thúc}-\text{đến}=12-2=10$$

> **Dễ nhầm:** trả lời 12. Đó là thời điểm kết thúc, chưa trừ lúc tiến trình xuất hiện.

## q-os-bank-300-100

$$\text{chờ}=\text{hoàn thành}-\text{thời gian CPU}=10-4=6$$

Trong 10 đơn vị thời gian ở hệ thống, tiến trình chỉ chạy 4, còn lại 6 là nằm đợi.

*Giả thiết tiến trình không có vào ra. Nếu có thì phải trừ thêm thời gian vào ra.*

## q-os-bank-300-186

**Đáp án: 3 mô hình.**

| Mô hình | Cách ánh xạ | Điểm chính |
|---|---|---|
| Nhiều – một | Nhiều luồng người dùng vào 1 luồng nhân | Một luồng bị chặn thì cả tiến trình bị chặn |
| Một – một | Mỗi luồng người dùng có 1 luồng nhân | Chạy song song thật, tốn luồng nhân |
| Nhiều – nhiều | Nhiều luồng người dùng vào một số luồng nhân | Dung hòa hai cách trên |

## q-os-bank-300-187

**Đáp án: 2 cơ chế.**

| | Bộ nhớ chung | Truyền thông điệp |
|---|---|---|
| Cách làm | Cùng đọc ghi một vùng nhớ | Gửi và nhận qua hệ điều hành |
| Ưu điểm | Nhanh | Dễ dùng, hợp với hệ phân tán |
| Nhược điểm | Phải tự lo đồng bộ | Chậm hơn vì đi qua nhân |

## q-os-bank-300-188

**Đáp án: 2 thuật toán, là FCFS và SJF.**

Độc quyền nghĩa là tiến trình đã có CPU thì giữ tới khi xong hoặc tự nhả ra.

| Thuật toán | Độc quyền | Khi nào mất CPU |
|---|---|---|
| FCFS | Có | Chỉ khi xong hoặc vào ra |
| SJF | Có | Chỉ khi xong hoặc vào ra |
| SRTF | Không | Có tiến trình mới ngắn hơn phần còn lại |
| RR | Không | Hết lượng tử thời gian |

> **Nhớ:** SRTF chính là SJF có thu hồi CPU.

## q-os-bank-300-194

Mỗi lần P(S) làm S giảm 1. Theo định nghĩa của môn học, S được phép âm.

```mang
Bắt đầu | 1
P lần 1 | !0
P lần 2 | *-1
P lần 3 | *-2
```

**Đáp án: −2.** Lần đầu đi qua, hai lần sau bị chặn.

> **Ý nghĩa:** khi S âm, giá trị tuyệt đối của S là số tiến trình đang bị chặn.

## q-os-bank-300-195

P giảm S đi 1, V tăng S lên 1:

$$2\;\xrightarrow{P}\;1\;\xrightarrow{P}\;0\;\xrightarrow{V}\;1$$

**Đáp án: 1.** Tính nhanh: $S=2-2+1=1$.

## q-os-bank-300-196

Mỗi P(S) giảm S đi 1, tiến trình bị chặn khi S sau khi giảm **nhỏ hơn 0**.

| Tiến trình | S sau P(S) | Kết quả |
|---|---|---|
| 1 | 2 | Đi qua |
| 2 | 1 | Đi qua |
| 3 | 0 | Đi qua |
| 4 | −1 | **Bị chặn** |
| 5 | −2 | **Bị chặn** |

**Đáp án: 2 tiến trình.**

> **Dễ nhầm:** S = 0 vẫn là đi qua. Chỉ khi S âm mới bị chặn.

## q-os-bank-300-197

**Đáp án: 3 tiến trình.**

Mỗi tiến trình bị chặn đã làm S giảm 1 dưới mức 0. Vì vậy khi S âm, số tiến trình đang đợi bằng $|S|=|-3|=3$.

> **Phân biệt:** khi S dương, S là số tiến trình còn được phép đi qua mà không bị chặn.

## q-os-bank-300-266

Trước khi đưa một phần tử vào, Producer gọi P(empty) nên empty giảm 1. Đưa xong thì gọi V(full) nên full tăng 1.

| Sau lần | empty | full | mutex |
|---|---|---|---|
| Ban đầu | 5 | 0 | 1 |
| 1 | 4 | 1 | 1 |
| 2 | 3 | 2 | 1 |
| 3 | **2** | 3 | 1 |

**Đáp án: 2.** Đó cũng là số ô còn trống trong buffer.

> **Kiểm tra:** khi không ai đang ở giữa thao tác, empty + full luôn bằng kích thước buffer, ở đây là 5.

## q-os-bank-300-268

Mỗi triết gia cần **2 chiếc đũa** mới ăn được. Có 5 chiếc nên:

$$\left\lfloor\frac52\right\rfloor=2$$

Hai người đó phải không ngồi cạnh nhau, vì người cạnh nhau dùng chung một chiếc đũa.

```svg
<svg viewBox="0 0 300 250" width="300" height="250" role="img" aria-label="Năm triết gia, hai người không kề nhau đang ăn"><circle class="dim" cx="150" cy="125" r="62"/><circle class="ok" cx="150" cy="28" r="21"/><circle class="c" cx="242" cy="95" r="21"/><circle class="ok" cx="207" cy="203" r="21"/><circle class="c" cx="93" cy="203" r="21"/><circle class="c" cx="58" cy="95" r="21"/><text x="150" y="33" text-anchor="middle">1</text><text x="242" y="100" text-anchor="middle">2</text><text x="207" y="208" text-anchor="middle">3</text><text x="93" y="208" text-anchor="middle">4</text><text x="58" y="100" text-anchor="middle">5</text><path class="lm" d="M179 85L191 69M121 85L109 69M197 140L216 147M150 175L150 195"/><path class="l" d="M103 140L84 147"/></svg>
```

Người 1 và 3 đang ăn, dùng 4 chiếc đũa xanh. Còn 1 chiếc nên không ai ăn thêm được.

**Đáp án: 2 triết gia.**

## q-os-bank-300-272

**Đáp án: 5 trạng thái:** khởi tạo, sẵn sàng, thực hiện, chờ đợi, kết thúc.

```mermaid
flowchart LR
  A[Khởi tạo] --> B[Sẵn sàng]
  B --> C[Thực hiện]
  C --> B
  C --> D[Chờ đợi]
  D --> B
  C --> E[Kết thúc]
```

> **Phân biệt:** nếu đề nói mô hình đơn giản gồm sẵn sàng, thực hiện, chờ đợi thì đáp án là 3.

## q-os-bank-300-273

**Xét tình huống xấu nhất:** mỗi tiến trình đã giữ gần đủ, chỉ thiếu đúng 1 đơn vị, và không ai chịu nhả.

| Tiến trình | Nhu cầu tối đa | Giữ mà vẫn chưa chạy xong |
|---|---|---|
| P1 | 4 | 3 |
| P2 | 3 | 2 |
| P3 | 5 | 4 |
| **Tổng** | | **9** |

Có 9 đơn vị thì vẫn có thể kẹt. Thêm 1 đơn vị nữa thì chắc chắn một tiến trình đủ, chạy xong và trả lại tài nguyên cho người khác.

$$\sum(Max_i-1)+1=3+2+4+1=10$$

**Đáp án: 10 đơn vị.**

> **Dễ nhầm:** cộng hết nhu cầu thành 12. Số đó dư, đề hỏi mức tối thiểu.

## q-os-bank-300-274

Khi một tiến trình hoàn thành, nó trả lại **toàn bộ** phần đang giữ:

$$Available_{mới}=Available+Allocation(P2)=(3,1)+(2,1)=(5,2)$$

**Tài nguyên thứ nhất: 5.**

> **Dễ nhầm:** cộng Max hoặc Need. Tiến trình chỉ trả lại thứ nó đang giữ, tức Allocation.

## q-os-bank-300-275

Đánh số triết gia và đũa từ 1 đến 5. Triết gia $i$ có đũa trái là $i$, đũa phải là $i+1$. Giả sử triết gia 1 và 2 đang cầm đũa trái.

| Triết gia | Cần đũa | Tình trạng |
|---|---|---|
| 1 | 1 và 2 | Đũa 2 bị người 2 giữ, phải đợi |
| 2 | 2 và 3 | Đũa 3 rảnh, lấy được nên **ăn** |
| 3 | 3 và 4 | Đũa 3 đã bị người 2 lấy |
| 4 | 4 và 5 | Cả hai rảnh nên **ăn** |
| 5 | 5 và 1 | Đũa 5 đã bị người 4 lấy |

**Đáp án: 2 triết gia**, bằng đúng mức tối đa khi có 5 chiếc đũa.

## q-os-exam-ck20241-tl1

### Tách bản ghi file

Bản ghi dài 32 byte. Các trường cần dùng:

| Vị trí | Byte | Ý nghĩa |
|---|---|---|
| 00h – 07h | 52 45 41 44 4D 42 52 20 | Tên: READMBR |
| 08h – 0Ah | 43 20 20 | Phần mở rộng: C |
| 0Bh | **21** | Thuộc tính |
| 10h – 11h | **BF 48** | Ngày tạo |
| 14h – 15h | 00 00 | Cluster đầu, phần cao |
| 1Ah – 1Bh | **16 00** | Cluster đầu, phần thấp |

> **Quan trọng:** số nhiều byte được lưu ngược, byte thấp đứng trước. BF 48 đọc là 48BFh, 16 00 đọc là 0016h.

### 1. File có thuộc tính ẩn không

21h đổi ra nhị phân:

```mang
Ý nghĩa | - - Lưu_trữ Thư_mục Nhãn_đĩa Hệ_thống Ẩn Chỉ_đọc
Bit | 0 0 !1 0 0 0 *0 !1
```

Bit ẩn bằng 0. File chỉ có hai thuộc tính lưu trữ và chỉ đọc.

**Trả lời: Sai.**

### 2. Ngày tạo file

48BFh = 0100 1000 1011 1111. Cắt thành 7 bit năm, 4 bit tháng, 5 bit ngày:

| Phần | Bit | Giá trị |
|---|---|---|
| Năm | 0100100 | 36, cộng 1980 được 2016 |
| Tháng | 0101 | 5 |
| Ngày | 11111 | 31 |

**Trả lời: 31/05/2016.**

### 3. Các cluster tự do

Cluster tự do là phần tử FAT có giá trị **00**. Hai phần tử 00 và 01 không ứng với cluster nào, nên 30 cluster đầu tiên là từ 02 đến 1F.

- Hàng 0 có số 00 tại cột 04 và 0A.
- Hàng 1 có số 00 tại cột 4, 5 và C, tức cluster 14, 15 và 1C.

**Trả lời: 04, 0A, 14, 15, 1C** ở hệ hexa.

### 4. Các cluster của file

Bắt đầu từ 16h. Mỗi phần tử FAT cho biết cluster kế tiếp, gặp −1 là hết file.

```mermaid
flowchart LR
  A[16] --> B[10] --> C[12] --> D[1D] --> E[1A] --> F[0E] --> G[13] --> H[19] --> I([-1, hết])
```

**Trả lời: 16, 10, 12, 1D, 1A, 0E, 13, 19** ở hệ hexa, tổng cộng 8 cluster.

> **Dễ nhầm:** hàng là chữ số cao, cột là chữ số thấp. Cluster 1D nằm ở hàng 1, cột 0D.

## q-os-exam-ck20241-tl2

### Vẽ quan hệ trước sau

```mermaid
flowchart LR
  A1 --> A2
  B1 --> B2
  C1 --> C2
  B1 -->|S1| A2
  C1 -->|S1| A2
  A2 -->|S2| C2
  B2 -->|S2| C2
```

- **A2** đợi 2 việc là B1 và C1, nên cần 2 lần P(S1).
- **C2** đợi 2 việc là A2 và B2, nên cần 2 lần P(S2).

### Đặt P và V

Khởi tạo **S1 = 0, S2 = 0**.

| P1 | P2 | P3 |
|---|---|---|
| A1 | B1 | C1 |
| P(S1) | V(S1) | V(S1) |
| P(S1) | B2 | P(S2) |
| A2 | V(S2) | P(S2) |
| V(S2) | | C2 |

### Vì sao đúng

- S1 bằng 0 nên P1 chỉ qua được hai lệnh P(S1) khi đã có hai lệnh V(S1). Hai lệnh V đó nằm ngay sau B1 và ngay sau C1. Vậy A2 luôn chạy sau cả hai.
- S2 bằng 0 nên P3 chỉ qua được hai lệnh P(S2) khi A2 và B2 đều xong.
- Không bế tắc: B1 và C1 không phải đợi ai nên luôn chạy được, sau đó tới A2 và B2, cuối cùng là C2.

> **Mẹo:** việc phải đợi thì đặt P ngay **trước** nó. Việc được đợi thì đặt V ngay **sau** nó. Đợi bao nhiêu việc thì P bấy nhiêu lần.

## q-os-exam-gk-hai-D1-TL1

### Ai phải đợi ai

Ba đèn báo đều bằng 0, nên lệnh P phải đợi lệnh V tương ứng.

1. P1 đợi S2 và S3, tức đợi cả P2 và P3 xong.
2. P3 đợi S1, tức đợi P2 tính xong b = b + a.
3. P2 không đợi ai nên chạy đầu tiên.

```mermaid
flowchart LR
  A["P2: b = b + a = 5"] --> B["P2: b = b * 2"]
  A -->|S1| C["P3: a = a + b"]
  C --> D["P3: a = a * 2"]
  B -->|S2| E["P1: b = b * a"]
  D -->|S3| E
```

### Chỗ chạy đua

Sau khi b = 5, hai lệnh sau chạy song song, không biết lệnh nào trước:

- P2: b = b * 2
- P3: a = a + b

| | P3 đọc b **trước** khi nhân đôi | P3 đọc b **sau** khi nhân đôi |
|---|---|---|
| b lúc P3 đọc | 5 | 10 |
| a = a + b | 3 + 5 = 8 | 3 + 10 = 13 |
| a = a * 2 | **16** | **26** |
| b trước khi P1 chạy | 10 | 10 |
| P1: b = b * a | 10 · 16 = **160** | 10 · 26 = **260** |

### Kết luận

**(a = 16, b = 160)** hoặc **(a = 26, b = 260)**.

> **Dễ nhầm:** ghép chéo a = 16 với b = 260. P1 dùng đúng giá trị a đã tính nên hai số luôn đi theo cặp.

## q-os-exam-gk-hai-D1-TL2

### 1. Số bit đánh địa chỉ trang vật lý

- Trang 4KB = $2^{12}$ byte, nên độ lệch trong trang dùng 12 bit.
- Địa chỉ vật lý 32 bit, phần còn lại là số hiệu trang: $32-12=$ **20 bit**.

### 2. Kích thước một phần tử bảng trang

| Trường | Số bit |
|---|---|
| Số hiệu trang vật lý | 20 |
| Dấu hiệu | 1 |
| Mức đặc quyền | 2 |
| Đọc/ghi | 1 |
| Đếm số lần truy nhập | 8 |
| **Tổng** | **32** |

32 bit = **4 byte**.

### 3. Kích thước bảng trang với 36 bit địa chỉ logic

- Số trang logic: $2^{36}/2^{12}=2^{24}$ trang.
- Mỗi trang cần một phần tử 4 byte:

$$2^{24}\cdot4=2^{26}\text{ byte}=64\text{ MB}$$

### 4. Trang nhiều mức

- Mỗi bảng nằm gọn trong một trang nên chứa được $4096/4=1024=2^{10}$ phần tử. Vậy mỗi mức dùng tối đa **10 bit**.
- Số hiệu trang logic có 24 bit, cần $\lceil24/10\rceil=$ **3 mức**.

Chia 36 bit địa chỉ logic:

```mang
Phần | Mức_1 Mức_2 Mức_3 Độ_lệch
Số bit | *4 10 10 !12
```

Mức ngoài cùng nhận phần lẻ là 4 bit, hai mức trong dùng đủ 10 bit.

> **Kiểm tra:** $4+10+10+12=36$.
>
> **Dễ nhầm:** số hiệu trang **vật lý** tính từ 32 bit, còn số trang **logic** tính từ 36 bit.

## q-os-exam-gk-hai-D2-TL1

### 1. Điền cột L

L là số trang của đoạn, lấy kích thước chia 1000 rồi **làm tròn lên**:

| Đoạn | Kích thước | L | M | A |
|---|---|---|---|---|
| 0 | 6745 | **7** | 1 | 17 |
| 1 | 8434 | **9** | 1 | 18 |
| 2 | 4668 | **5** | 1 | 10 |
| 3 | 12456 | **13** | 1 | 16 |
| 4 | 9910 | 10 | 1 | 19 |

Dòng cuối đề cho sẵn 10, khớp với cách tính.

### 2. Số trang vật lý cần dùng

| Nội dung | Số trang |
|---|---|
| Nội dung chương trình: 7 + 9 + 5 + 13 + 10 | 44 |
| Bảng quản lý trang, mỗi đoạn một bảng | 5 |
| Bảng quản lý đoạn | 1 |
| **Tổng** | **50** |

### 3. Địa chỉ 2356 của đoạn 2

1. Tách địa chỉ: $2356=2\cdot1000+356$, tức trang 2, độ lệch 356.
2. Đoạn 2 có 5 trang, trang 2 hợp lệ.
3. Tra bảng trang của đoạn 2:

```mang
chỉ số | 0 1 2 3 4
Khung | 7 4 *12 9 6
```

4. Trang 2 nằm ở khung 12, nên địa chỉ vật lý là $12\cdot1000+356=$ **12356**.

> **Dễ nhầm:** trang đánh số từ 0, nên trang 2 là phần tử thứ ba, giá trị 12 chứ không phải 4.

## q-os-exam-gk-hai-D2-TL2

**Đề bị cắt.** Ảnh chỉ còn hai dòng đầu của bảng, thiếu các sự kiện sau đó, nên không thể đưa ra đáp án đầy đủ. Dưới đây là phần giải được và cách làm dạng này.

### Phần giải được

Đèn báo khởi tạo bằng khả năng phục vụ của tài nguyên: **S1 = 2, S2 = 1**.

| Thời điểm | Sự kiện | S1 | S2 |
|---|---|---|---|
| Ban đầu | | 2 | 1 |
| 1 | P1 gọi P(S1) | 1 | 1 |
| 2 | P2 gọi P(S2) | 1 | 0 |

### Cách làm các dòng còn lại

1. Gặp P(S): giảm S đi 1. Nếu S âm, tiến trình bị chặn và vào hàng đợi của S.
2. Gặp V(S): tăng S lên 1. Nếu S vẫn ≤ 0, đánh thức tiến trình đợi đầu tiên.
3. Tiến trình đang bị chặn không thể có sự kiện nào cho tới khi được đánh thức.
4. Mọi tiến trình đều bị chặn, đợi nhau thành vòng thì hệ thống bế tắc.

### Ví dụ luyện tập

*Các sự kiện dưới đây do lời giải tự đặt để minh họa, không phải đề gốc.*

| Thời điểm | Sự kiện | S1 | S2 | Ghi chú |
|---|---|---|---|---|
| 3 | P3 gọi P(S1) | 0 | 0 | Đi qua |
| 4 | P1 gọi P(S2) | 0 | −1 | P1 bị chặn |
| 5 | P2 gọi P(S1) | −1 | −1 | P2 bị chặn |
| 6 | P3 gọi V(S1) | 0 | −1 | Đánh thức P2 |
| 7 | P2 gọi V(S2) | 0 | 0 | Đánh thức P1 |

## q-os-exam-gk20242-TL1

### Ai phải đợi ai

- P1 có 2 lệnh P(S1), nên đợi cả P2 và P3 gọi V(S1). Lúc đó b = 3 và c = 4 đã có.
- P3 có 2 lệnh P(S2), nên đợi cả P1 và P2 gọi V(S2). Vậy X được tính **sau cùng**.

```mermaid
flowchart LR
  A["P2: b = 3"] --> B["P2: b = b * 2"]
  A -->|S1| D["P1: a = b + c"]
  C["P3: c = 4"] -->|S1| D
  B -->|S2| E["P3: X = b * a"]
  D -->|S2| E
```

### Chỗ chạy đua

Hai lệnh a = b + c của P1 và b = b * 2 của P2 chạy song song.

| | P1 đọc b **trước** khi nhân đôi | P1 đọc b **sau** khi nhân đôi |
|---|---|---|
| b lúc P1 đọc | 3 | 6 |
| a = b + c | 3 + 4 = 7 | 6 + 4 = 10 |
| b lúc tính X | 6 | 6 |
| X = b * a | **42** | **60** |

**Kết luận:** X = 42 hoặc X = 60.

> **Dễ nhầm:** nghĩ rằng b lúc tính X có thể bằng 3. P2 chỉ gọi V(S2) sau khi đã nhân đôi b, nên lúc tính X chắc chắn b = 6.

## q-os-exam-thu20202-21

Cả hai đều chọn tiến trình từ một hàng đợi, nhưng ở hai giai đoạn khác nhau:

```mermaid
flowchart LR
  A[Hàng đợi công việc trên đĩa] -->|Job Scheduler| B[Hàng đợi sẵn sàng trong bộ nhớ]
  B -->|CPU Scheduler| C[CPU]
```

| | Job Scheduler | CPU Scheduler |
|---|---|---|
| Tên khác | Điều phối dài hạn | Điều phối ngắn hạn |
| Chọn từ đâu | Hàng đợi trên đĩa | Hàng đợi sẵn sàng |
| Kết quả | Tiến trình được nạp vào bộ nhớ | Tiến trình được cấp CPU |
| Tần suất | Thưa, tính bằng giây hoặc phút | Rất dày, ví dụ 100 ms một lần |
| Yêu cầu tốc độ | Có thể chậm | Phải nhanh |
| Vai trò | Quyết định mức đa chương trình | Quyết định ai chạy kế tiếp |

**Vì sao CPU Scheduler phải nhanh:** nếu mất 10 ms để quyết định cho mỗi 100 ms chạy thì $10/110\approx9\%$ thời gian CPU bị lãng phí.

**Job Scheduler nên chọn thế nào:** trộn hợp lý tiến trình thiên về tính toán và tiến trình thiên về vào ra. Toàn loại thiên về vào ra thì CPU rỗi, toàn loại thiên về tính toán thì thiết bị rỗi.

## q-os-note-hai-TL-dachuongtrinh

**Khác nhau cơ bản nằm ở lúc chuyển processor.**

| | Đa chương trình | Phân chia thời gian |
|---|---|---|
| Khi nào chuyển | Khi tiến trình yêu cầu vào ra | Khi vào ra **hoặc** hết khoảng thời gian được cấp |
| Mục tiêu | Giảm thời gian rảnh của processor | Đáp ứng nhanh cho người dùng |
| Cảm nhận | Một chương trình có thể chiếm CPU rất lâu | Các chương trình như chạy song song |

**Giống nhau:**

- Cho nhiều chương trình cùng thực hiện.
- Chỉ nạp một phần mã và dữ liệu nên tiết kiệm bộ nhớ.

**Ví dụ:** một chương trình chỉ tính toán, không vào ra. Ở hệ đa chương trình, nó giữ CPU tới khi xong. Ở hệ phân chia thời gian, cứ hết lượt là phải nhường.

## q-os-note-hai-TL-phandoanngoai

**Phân đoạn ngoài** là hiện tượng bộ nhớ tự do nằm rải rác thành nhiều mảnh nhỏ, nên tổng dung lượng trống thì đủ mà không có vùng **liên tục** nào đủ lớn để cấp.

```mang
Bộ nhớ | !P1 ~20K !P2 ~30K !P3 ~25K
```

Cần 60K liên tục. Tổng trống là 75K nhưng mảnh lớn nhất chỉ 30K, nên không cấp được.

| | Phân đoạn ngoài | Phân đoạn trong |
|---|---|---|
| Phần lãng phí ở đâu | Giữa các vùng đã cấp | Bên trong vùng đã cấp |
| Vì sao | Cấp và thu hồi nhiều lần | Cấp nhiều hơn mức cần |
| Hay gặp ở | Phân chương động, phân đoạn | Phân chương cố định, phân trang |

**Cách khắc phục:** dồn các vùng trống về một chỗ, hoặc dùng phân trang để chương trình không cần nằm liên tục.

## q-os-note-hai-TL-vungdem

### 1. Vùng đệm là gì

Vùng đệm là vùng nhớ trung gian, giữ tạm dữ liệu khi trao đổi với thiết bị. CPU nhanh hơn thiết bị rất nhiều, nên gom dữ liệu lại trao đổi một lần giúp giảm số lần vào ra vật lý.

### 2. Các loại vùng đệm

| Phân theo | Các loại |
|---|---|
| Chiều dữ liệu | Vùng đệm vào, vùng đệm ra |
| Nơi gắn | Gắn với thiết bị, gắn với hệ thống |
| Cách tổ chức | Trung chuyển, xử lý, vòng tròn |

### 3. Vì sao phải đóng file

```mermaid
flowchart LR
  A[Chương trình ghi] --> B[Vùng đệm ra]
  B -->|đầy, hoặc đóng file| C[Đĩa]
```

1. **Không mất dữ liệu.** Lệnh ghi mới chỉ đưa dữ liệu vào vùng đệm. Phần chưa đầy vùng đệm vẫn nằm trong bộ nhớ, đóng file mới đẩy nốt ra đĩa.
2. **Trả lại vùng đệm** cho tiến trình khác dùng.

## q-os-note-hai-TL-openclose

### 1. Các thao tác cơ bản với file

| Thao tác | Việc làm |
|---|---|
| Tạo | Tìm chỗ trống, thêm phần tử vào thư mục |
| Ghi | Ghi dữ liệu tại vị trí con trỏ ghi |
| Đọc | Đọc dữ liệu tại vị trí con trỏ đọc |
| Đổi vị trí | Dời con trỏ, không cần vào ra |
| Xóa | Giải phóng vùng nhớ và phần tử thư mục |
| Thu gọn | Xóa nội dung nhưng giữ lại thuộc tính |
| Mở, đóng | Chuẩn bị và kết thúc việc dùng file |

### 2. Vì sao cần Open và Close

Muốn làm gì với file cũng phải tìm phần tử của nó trong thư mục. Tìm lại mỗi lần đọc, ghi thì rất tốn thời gian.

```mermaid
flowchart LR
  A[Thư mục trên đĩa] -->|Open: tìm một lần, chép vào| B[Bảng file mở trong bộ nhớ]
  C[Đọc, ghi, đổi vị trí] -->|tra nhanh| B
  B -->|Close: loại phần tử| D[Giải phóng]
```

- **Open** tìm file một lần rồi chép phần tử thư mục vào **bảng file mở**. Các thao tác sau chỉ tra bảng này.
- **Close** loại phần tử khỏi bảng, trả chỗ cho file khác và ghi nốt những thay đổi còn lại.

## q-os-note-hai-99

1. **Đảo byte.** Lưu theo thứ tự byte thấp trước, nên 47 4A đọc là **4A47h**.
2. **Đổi ra nhị phân:** 4A47h = 0100 1010 0100 0111.
3. **Cắt thành 7 – 4 – 5 bit:**

| Phần | Bit | Giá trị |
|---|---|---|
| Năm | 0100101 | 37, cộng 1980 được **2017** |
| Tháng | 0010 | **2** |
| Ngày | 00111 | **7** |

**Ngày tạo: 07/02/2017.**

> **Dễ nhầm:** quên đảo byte, hoặc cộng 1900 thay vì 1980. Mốc của hệ FAT là năm 1980.

## q-os-note-hai-TL-bkos

### a) Vì sao ý kiến bị phản đối

Vì vi phạm tính **tổng quát theo thời gian**, cụ thể là **tính kế thừa**.

- Ứng dụng viết cho bản 2.0 gọi hệ thống với số tham số cũ.
- Bản 3.0 đòi thêm một tham số, nên lời gọi cũ sai khuôn dạng và ứng dụng cũ không chạy được.
- Người dùng buộc phải nâng cấp mọi ứng dụng. Nhiều người sẽ không chuyển sang bản mới.

### b) Muốn vẫn áp dụng thì làm thế nào

1. **Giữ nguyên** các lời gọi cũ, vẫn trả về −1 khi lỗi và 0 khi thành công.
2. **Thêm** một bộ lời gọi mới có tham số chứa mã trả về.
3. Lời gọi cũ có thể gọi sang lời gọi mới ở bên trong, để không phải viết hai lần.
4. **Thông báo và hướng dẫn** người lập trình chuyển dần sang bộ mới.

*Ý 3 là gợi ý thêm của lời giải, không có trong đáp án nguồn.*

**Hệ quả:** hệ điều hành cồng kềnh hơn và phải bảo trì hai bộ lời gọi.

> **Mẹo làm bài:** câu hỏi kiểu "thay đổi cái cũ" gần như luôn dẫn về tính kế thừa. Cách giải là *giữ cái cũ, thêm cái mới, có hướng dẫn*.

## q-os-ol-3f-I-1

### 1. Năm tính chất cơ bản

| Tính chất | Nghĩa là |
|---|---|
| Tin cậy cao | Mọi hoạt động và thông báo phải chính xác |
| An toàn | Dữ liệu, chương trình không bị thay đổi ngoài ý muốn |
| Hiệu quả | Khai thác triệt để tài nguyên |
| Tổng quát theo thời gian | Có tính kế thừa, thích nghi được với thay đổi |
| Thuận tiện | Dễ dùng, có hệ thống trợ giúp |

### 2. Vì sao phải là hệ thống mở

Phần cứng và nhu cầu thay đổi liên tục. Hệ mở cho phép sửa, thêm, nâng cấp từng phần mà không phải làm lại từ đầu. Nhờ đó giữ được cả năm tính chất trên về lâu dài.

### 3. Vì sao tích hợp nhiều hình thái giao tiếp

Người dùng có trình độ và nhu cầu khác nhau, mà mỗi hình thái có ưu nhược riêng:

| Hình thái | Ưu điểm | Nhược điểm |
|---|---|---|
| Dòng lệnh | Nhẹ, truyền tham số dễ | Phải nhớ lệnh, gõ chậm |
| Bảng chọn | Không phải nhớ lệnh | Khó truyền tham số tùy ý |
| Biểu tượng | Thân thiện, chọn nhanh | Đòi cấu hình máy cao hơn |

Người dùng cuối thích biểu tượng, người quản trị cần dòng lệnh.

### 4. Nguyên lý xây dựng hệ thống mở

- **Nguyên tắc môđun:** hệ thống ghép từ các môđun độc lập. Chúng chỉ liên hệ qua dữ liệu vào ra và có bộ quy tắc liên kết.
- **Nguyên tắc sinh:** có môđun khởi sinh, từ đó tạo ra bản hệ điều hành phù hợp với từng cấu hình máy.

## q-os-ol-3f-I-2

### Định nghĩa

- **Về kiến trúc:** hệ điều hành là một hệ thống chương trình.
- **Về chức năng:** đảm bảo giao tiếp giữa người và máy, đồng thời quản lý tài nguyên của hệ thống tính toán.

```mermaid
flowchart TB
  A[Người dùng] --> B[Chương trình ứng dụng] --> C[Hệ điều hành] --> D[Phần cứng]
```

### Hai chức năng chính

1. **Giúp khai thác phần cứng dễ hơn.** Che đi chi tiết phức tạp, ví dụ người dùng chỉ cần "lưu file", không phải điều khiển đầu từ.
2. **Quản lý tài nguyên.** Phân phối CPU, bộ nhớ, thiết bị, dữ liệu cho các chương trình và giải quyết tranh chấp.

> **Nhớ:** một câu đủ ý là *hệ thống chương trình, làm trung gian người – máy và quản lý tài nguyên*.

## q-os-ol-3f-I-3

### Các kiến trúc

| Kiến trúc | Đặc điểm |
|---|---|
| Phân lớp | Chia thành nhiều lớp, lớp trên chỉ dùng dịch vụ của lớp dưới |
| Vi nhân | Nhân chỉ giữ phần tối thiểu, phần còn lại chạy bên ngoài |
| Đa nhân | Có nhiều nhân cùng phục vụ |
| Máy ảo | Mô phỏng một môi trường máy để chạy ứng dụng |

### Phân loại hệ điều hành

| Tiêu chí | Các loại |
|---|---|
| Số chương trình cùng lúc | Đơn chương, đa chương |
| Cách nhận việc | Xử lý theo lô: nhận cả dãy công việc rồi làm lần lượt |
| Cách bố trí máy | Tập trung: một máy chủ xử lý. Phân tán: các máy ngang quyền |
| Cách chia CPU | Phân chia thời gian: luân phiên từng khoảng ngắn |
| Ràng buộc thời hạn | Thời gian thực: phải có kết quả trước hạn định |

> **Dễ nhầm:** *kiến trúc* nói về cách tổ chức bên trong, *phân loại* nói về cách hệ thống phục vụ công việc.

## q-os-ol-3f-I-4

Hệ điều hành chia thành **hai lớp**: điều khiển hệ thống và phục vụ hệ thống.

```mermaid
flowchart TB
  A[Hệ điều hành] --> B[Điều khiển hệ thống]
  A --> C[Phục vụ hệ thống]
  B --> B1[Quản lý tài nguyên]
  B --> B2[Chương trình monitor]
  B --> B3[Điều phối công việc]
  C --> C1[Ghi nhật ký]
  C --> C2[Soạn thảo hệ thống]
  C --> C3[Tiện ích]
```

### Phần quản lý tài nguyên

| Bộ phận | Nhiệm vụ |
|---|---|
| CPU | Lập lịch, chọn tiến trình được chạy |
| Bộ nhớ | Cấp phát, thu hồi, bảo vệ, chọn tiến trình nạp vào |
| Tiến trình | Tạo, hủy, tạm dừng, kích hoạt lại, liên lạc, đồng bộ |
| Vào ra | Gửi lệnh điều khiển, nhận ngắt, xử lý lỗi, tối ưu trao đổi |

### Phần phục vụ

- **Nhật ký** ghi lại trạng thái hệ thống để giám sát và phục hồi.
- **Soạn thảo hệ thống** dùng để sửa cấu hình.
- **Tiện ích** hỗ trợ các việc hằng ngày của người dùng.

## q-os-ol-3f-II-1

### Vì sao phải quản lý

Nhiều tiến trình cùng chạy và cùng muốn dùng các tài nguyên có khả năng phục vụ **hữu hạn** như máy in, bộ nhớ, CPU. Không có người điều phối thì sẽ xung đột, sai dữ liệu hoặc bế tắc.

### Nhiệm vụ

1. Tạo lập và hủy bỏ tiến trình.
2. Tạm dừng và kích hoạt lại tiến trình.
3. Cung cấp cơ chế liên lạc giữa các tiến trình.
4. Cung cấp cơ chế đồng bộ khi chúng dùng chung tài nguyên.

### Mục tiêu

- Hạn chế tối đa xung đột và bế tắc, có cách xử lý khi xảy ra.
- Tận dụng tối đa CPU. Đây là bài toán lập lịch.

**Ví dụ:** hai tiến trình cùng in ra một máy in mà không điều phối thì các dòng của hai tài liệu sẽ xen lẫn vào nhau.

## q-os-ol-3f-II-2

### Bốn giải pháp điều độ

| Giải pháp | Ý tưởng | Hạn chế |
|---|---|---|
| Khóa trong | Dùng biến chung đánh dấu ai muốn vào | Phức tạp khi nhiều tiến trình, phải chờ tích cực |
| Test and Set | Lệnh phần cứng vừa đọc vừa ghi, không bị ngắt | Vẫn chờ tích cực |
| Semaphore | Biến S với hai thao tác P và V, chờ thì đi ngủ | Đặt sai P, V dễ gây bế tắc |
| Công cụ cấp cao | Monitor, tự đảm bảo chỉ một tiến trình ở trong | Cần ngôn ngữ hỗ trợ |

*Cột hạn chế được bổ sung từ kiến thức chung, đề cương gốc chỉ liệt kê tên.*

### Ba yêu cầu bắt buộc

1. **Loại trừ lẫn nhau:** mỗi lúc chỉ một tiến trình ở trong đoạn găng.
2. **Tiến triển:** đoạn găng đang trống mà có người muốn vào thì phải cho vào, không bị tiến trình bên ngoài cản.
3. **Chờ đợi hữu hạn:** ai xin vào thì sau một số lượt giới hạn phải được vào, không bị đợi mãi.

> **Mẹo nhớ:** *một người, có người vào, không ai đợi mãi*.

## q-os-ol-3f-II-5

**Đáp án: phòng ngừa bế tắc.**

Chọn cách xử lý theo khả năng xảy ra và mức thiệt hại:

| Phương pháp | Khi nào dùng |
|---|---|
| **Phòng ngừa** | **Hay xảy ra, thiệt hại lớn** |
| Phòng tránh | Ít xảy ra nhưng thiệt hại lớn |
| Nhận biết và khắc phục | Ít xảy ra, thiệt hại nhỏ |

**Phòng ngừa làm gì:** phá ít nhất một trong bốn điều kiện cần của bế tắc, nên bế tắc không bao giờ xảy ra.

| Điều kiện | Cách phá |
|---|---|
| Có tài nguyên găng | Giảm mức độ găng, ví dụ dùng SPOOL cho máy in |
| Giữ và chờ | Xin tất cả ngay từ đầu, hoặc trả hết rồi mới xin tiếp |
| Không bị trưng dụng | Cho phép lấy lại tài nguyên khi cần |
| Chờ vòng tròn | Đánh số tài nguyên, chỉ được xin theo thứ tự tăng |

Đổi lại, cách này tốn kém và giảm hiệu quả dùng tài nguyên.

## q-os-ol-3f-II-7

**Lời gọi hệ thống** là cách chương trình yêu cầu hệ điều hành làm giúp một việc, ví dụ mở file, tạo tiến trình, cấp bộ nhớ.

```mermaid
flowchart LR
  A[Người dùng] -->|gõ lệnh| B[Shell]
  B -->|lời gọi hệ thống| C[Hệ điều hành]
  D[Chương trình] -->|lời gọi hệ thống| C
```

| | Shell | Lời gọi hệ thống |
|---|---|---|
| Nối ai với ai | Người dùng và hệ điều hành | Chương trình và hệ điều hành |
| Bản chất | Một tiến trình đặc biệt | Một thư viện các chương trình con |
| Cách dùng | Gõ lệnh, bấm chọn | Viết trong mã nguồn |
| Ví dụ | Gõ lệnh sao chép file | Gọi hàm mở file, đọc file |

> **Mối liên hệ:** Shell cũng là chương trình, nên khi thực hiện lệnh của bạn nó lại dùng lời gọi hệ thống.

## q-os-ol-3f-II-8

**Công cụ là ngắt.** Khi có ngắt, CPU tạm dừng tiến trình đang chạy để xử lý sự kiện, rồi quay lại. Nhờ vậy hệ điều hành giành lại được quyền điều khiển.

### Tìm chương trình xử lý

Mỗi ngắt có một số hiệu. Hệ thống dùng số hiệu tra **bảng ngắt** để lấy địa chỉ chương trình con xử lý.

### Năm bước xử lý

```mermaid
flowchart TB
  A["1. Lưu đặc trưng của ngắt, xác định chương trình con"] --> B["2. Lưu trạng thái tiến trình bị ngắt"]
  B --> C["3. Gọi chương trình con xử lý ngắt"]
  C --> D["4. Thực hiện chương trình con"]
  D --> E["5. Phục hồi tiến trình bị ngắt và chạy tiếp"]
```

> **Dễ nhầm:** bỏ sót bước lưu trạng thái. Không lưu thì tiến trình không thể chạy tiếp đúng chỗ đã dừng.

## q-os-ol-3f-III-1

### Vì sao phải quản lý

- Bộ nhớ có hạn.
- Chương trình muốn chạy thì phải nằm trong bộ nhớ.
- Hệ điều hành muốn giữ nhiều tiến trình cùng lúc để tận dụng CPU.

### Mục tiêu

1. **Hiệu suất cao:** nạp được nhiều chương trình, ít bị giới hạn bởi dung lượng vật lý.
2. **An toàn:** tránh xung đột khi nhiều tiến trình cùng ở trong bộ nhớ.

### Năm nhiệm vụ

| Nhiệm vụ | Nghĩa là |
|---|---|
| Tái định vị | Chương trình chạy đúng dù nạp ở vị trí nào |
| Bảo vệ | Không cho tiến trình đụng vào vùng của tiến trình khác |
| Chia sẻ | Cho nhiều tiến trình dùng chung một vùng khi cần |
| Tổ chức logic | Bộ nhớ theo góc nhìn của chương trình: môđun, đoạn |
| Tổ chức vật lý | Chuyển dữ liệu giữa bộ nhớ chính và bộ nhớ phụ |

## q-os-ol-3f-III-3

**Giống nhau:** đều có nhiều chương trình cùng tồn tại trong bộ nhớ và hoạt động xen kẽ.

| | Đa nhiệm | Thường trú |
|---|---|---|
| Ai khởi tạo, kết thúc | Hệ điều hành | Người dùng tự lo |
| Ai cấp tài nguyên | Hệ điều hành | Người dùng tự lo |
| Số phiên bản trong bộ nhớ | Một chương trình có thể có nhiều phiên bản | Chỉ một phiên bản |

**Ví dụ:** trên hệ đa nhiệm có thể mở ba cửa sổ của cùng một trình soạn thảo. Chương trình thường trú trên DOS, như bộ gõ tiếng Việt, chỉ nạp một bản và nằm sẵn chờ được gọi.

*Ví dụ do lời giải bổ sung.*

## q-os-ol-3f-IV-1

### Khi nào có lỗi

Khi số file đang mở cùng lúc vượt giới hạn mà hệ điều hành cho phép.

### Nguyên nhân

Mỗi file mở chiếm một phần tử trong bảng quản lý của hệ thống, mà bảng này có kích thước cố định. Lỗi thường do:

- Mở quá nhiều chương trình cùng lúc.
- Chương trình mở file mà quên đóng.

### Cách khắc phục

1. Đóng các file và chương trình không cần.
2. Trong mã nguồn, mở file xong phải đóng.
3. Tăng giới hạn: sửa tham số **files=** trong tệp config.sys, với Windows XP là config.nt.

*Cách 3 chỉ áp dụng cho hệ DOS và Windows đời cũ.*

## q-os-ol-3f-IV-2

**Vì mỗi file mở cần một khối FCB, mà số khối FCB là hữu hạn.** Khối FCB chính là tài nguyên găng, nên mở và đóng file hoạt động đúng như P và V.

| | Đèn báo | File |
|---|---|---|
| Giá trị ban đầu của S | Khả năng phục vụ của tài nguyên | Số khối FCB được khai báo |
| P(S) | Xin một đơn vị, S giảm 1 | Mở file, lấy một khối FCB |
| V(S) | Trả một đơn vị, S tăng 1 | Đóng file, trả khối FCB |
| S hết | Không vào được | Báo lỗi "Too many files open" |

**Hệ quả:** quên đóng file giống như quên gọi V. Khối FCB không được trả lại, dần dần không ai mở được file nữa.

> **Khác biệt nhỏ:** P làm tiến trình phải đợi, còn mở file thất bại thì báo lỗi ngay.

## q-os-ol-3f-IV-3

**Quản lý vào ra** là phần của hệ điều hành điều khiển việc trao đổi dữ liệu giữa máy tính và thiết bị ngoại vi.

### Nhiệm vụ

1. Gửi lệnh điều khiển tới thiết bị.
2. Tiếp nhận ngắt từ thiết bị.
3. Phát hiện và xử lý lỗi.
4. Tối ưu thời gian trao đổi.

### Vấn đề tối ưu

Thiết bị chậm hơn CPU rất nhiều, nên mục tiêu là **giảm số lần truy nhập thiết bị**.

| Kỹ thuật | Cách làm | Lợi ích |
|---|---|---|
| Kết khối dữ liệu | Gộp nhiều bản ghi thành một khối, đọc ghi một lần | Ít lần truy nhập hơn |
| Vùng đệm | Giữ tạm dữ liệu trong bộ nhớ | CPU không phải đợi thiết bị |

**Ví dụ:** đọc 100 bản ghi, mỗi khối chứa 10 bản ghi. Kết khối giảm từ 100 lần xuống còn 10 lần truy nhập.

## q-os-ol-3f-IV-7

**Virus** là đoạn mã có khả năng tự nhân bản, sao chép chính nó vào đối tượng khác và gây hại.

### Cơ chế hoạt động

| Khía cạnh | Cách làm |
|---|---|
| Tồn tại | Tự nhân bản, bám vào chương trình hoặc file khác |
| Ẩn mình | Nằm lẫn trong đối tượng bị lây, chỉ chạy khi đối tượng đó chạy |
| Phá hoại | Chiếm quyền điều khiển, làm cạn bộ nhớ, hỏng chương trình và dữ liệu |

*Dòng ẩn mình được bổ sung từ kiến thức chung, tài liệu gốc không nói rõ.*

### Phân biệt với spyware

| | Virus | Spyware |
|---|---|---|
| Mục đích chính | Phá hoại máy tính | Thu thập thông tin, thường vì thương mại |
| Tự nhân bản | Có | Thường không |
| Dấu hiệu | Máy hỏng, mất dữ liệu | Âm thầm, khó nhận ra |

**Giống nhau:** đều chạy mà người dùng không mong muốn và đều có mục đích xấu.

## q-os-ol-3f-IV-8

### Điều gì xảy ra khi in

Máy in rất chậm. Hệ điều hành không bắt chương trình đợi, mà ghi tạm dữ liệu in vào vùng **spool** trên đĩa rồi trả quyền điều khiển ngay.

```mermaid
flowchart LR
  A[Chương trình] -->|nhanh| B[Vùng spool trên đĩa]
  B -->|chậm| C[Máy in]
```

### Nguyên nhân

Tài liệu có nhiều hình và bảng nên cần nhiều bộ nhớ. Khi bộ nhớ hoặc chỗ trống trên đĩa không đủ, dữ liệu không được đưa hết vào vùng spool, phần thiếu bị mờ hoặc mất.

### Cách xử lý

1. Đóng bớt ứng dụng và tài liệu khác để lấy lại bộ nhớ.
2. Khởi động lại máy.
3. Kiểm tra và dọn ổ đĩa chứa thư mục spool.

## q-os-ol-tuluan-2

### a) Số bit offset

Offset phải chỉ được mọi byte trong trang:

$$16\text{KB}=2^4\cdot2^{10}=2^{14}\text{ byte}\Rightarrow\textbf{14 bit}$$

### b) Số khung trang vật lý

$$\frac{800\text{MB}}{16\text{KB}}=\frac{800\cdot2^{20}}{2^{14}}=800\cdot2^6=\textbf{51200 khung}$$

### c) Số trang logic

Địa chỉ logic 32 bit, bớt 14 bit offset còn 18 bit số hiệu trang:

$$2^{32-14}=2^{18}=\textbf{262144 trang}$$

### d) Đổi địa chỉ 23032

Chia cho kích thước trang 16384, thương là $p$, dư là $d$:

$$23032=1\cdot16384+6648\Rightarrow\textbf{<1, 6648>}$$

> **Dễ nhầm:** số khung tính theo bộ nhớ **vật lý**, số trang tính theo địa chỉ **logic**. Hai số này không cần bằng nhau.

## q-os-ol-tuluan-6.1

### Phân tích

- Lắp 1 xe phải đợi 5 thứ: 4 bánh và 1 khung.
- Không nên tạo thừa: tạo đủ 4 bánh và 1 khung thì dừng, đợi lắp xong mới tạo tiếp.

### Các đèn báo

| Đèn báo | Ban đầu | Ý nghĩa |
|---|---|---|
| mutexBanhXe | 4 | Số bánh còn được phép tạo |
| mutexKhungXe | 1 | Số khung còn được phép tạo |
| mutexLapRap | 0 | Số bộ phận đã xong, chờ lắp |

### Lời giải

```c
TaoBanhXe() {
    while (1) {
        down(mutexBanhXe);
        printf("Banh xe \n");
        up(mutexLapRap);
    }
}

TaoKhungXe() {
    while (1) {
        down(mutexKhungXe);
        printf("Khung xe \n");
        up(mutexLapRap);
    }
}

LapRap() {
    while (1) {
        for (int i = 0; i < 5; i++) down(mutexLapRap);   // đợi đủ 5 bộ phận
        printf("Chiec xe \n");
        for (int i = 0; i < 4; i++) up(mutexBanhXe);     // cho tạo 4 bánh mới
        up(mutexKhungXe);                                // cho tạo 1 khung mới
    }
}
```

### Vì sao đúng

Trong một vòng, tối đa chỉ có 4 bánh và 1 khung được tạo. Vì vậy khi LapRap qua đủ 5 lần down, chắc chắn đó là 4 bánh và 1 khung, không thể là 5 bánh.

> **Dễ nhầm:** đếm chung 5 bộ phận mà không giới hạn số bánh. Khi đó 5 bánh cũng làm LapRap chạy dù chưa có khung.

## q-os-ol-tuluan-6.2

### Phân tích

- Thuyền đợi đủ 4 khách mới qua sông.
- Thuyền chỉ có 4 chỗ, nên khách thứ 5 phải đợi chuyến sau.

### Các đèn báo

| Đèn báo | Ban đầu | Ý nghĩa |
|---|---|---|
| mutexLT | 4 | Số chỗ trống trên thuyền |
| mutexQS | 0 | Số khách đã lên thuyền |

### Lời giải

```c
KhachLenThuyen() {
    while (1) {
        down(mutexLT);               // đợi có chỗ
        printf("LenThuyen \n");
        up(mutexQS);                 // báo có thêm một khách
    }
}

QuaSong() {
    while (1) {
        for (int i = 0; i < 4; i++) down(mutexQS);   // đợi đủ 4 khách
        printf("Dua khach qua song \n");
        for (int i = 0; i < 4; i++) up(mutexLT);     // trả lại 4 chỗ
    }
}
```

### Chạy thử

| Sự kiện | mutexLT | mutexQS |
|---|---|---|
| Ban đầu | 4 | 0 |
| 4 khách lên | 0 | 4 |
| Thuyền nhận đủ 4 khách | 0 | 0 |
| Qua sông xong | 4 | 0 |

Khách thứ 5 đến khi mutexLT = 0 sẽ bị chặn cho tới khi thuyền trả lại chỗ.

> **Dễ nhầm:** gọi up(mutexLT) trước khi in "Dua khach qua song". Khi đó khách mới có thể lên trong lúc thuyền đang chạy.
