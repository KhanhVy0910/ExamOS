## q-ktpm-bbt-ch02-001

Chương này hỏi bốn việc cần làm khi khởi động một dự án. Ví dụ xuyên suốt là phần mềm quản lý thu phí chung cư Blue Moon.

### Bài 2.1: tổng hợp thông tin dự án

Lập một bảng ngắn để mọi bên hiểu giống nhau về dự án. Bảng này về sau phát triển thành tuyên ngôn dự án.

| Mục | Ví dụ Blue Moon |
|---|---|
| Tên dự án | Phần mềm quản lý và thu phí chung cư |
| Nhà tài trợ | Đơn vị cấp kinh phí |
| Đơn vị thực hiện | Nhóm phát triển |
| Phạm vi | Quản lý khoản thu, hộ khẩu, nhân khẩu |
| Chú ý | Phần mềm nội bộ, thay cho cách làm bằng Excel |

Người lập là quản lý của đơn vị hoặc quản lý dự án, lập xong gửi cho các bên liên quan.

### Bài 2.2: tài liệu kỹ thuật

Tài liệu chính là **SRS**, tức đặc tả yêu cầu phần mềm. Gồm ba phần:

| Phần | Nội dung | Cách mô tả |
|---|---|---|
| Yêu cầu chức năng | Hệ thống làm gì | Use case, bảng đặc tả, biểu đồ tuần tự |
| Yêu cầu phi chức năng | Phân quyền, bảo mật, phục vụ 24/7 | Bảng tiêu chí đo được |
| Yêu cầu dữ liệu | Các bảng và liên kết | Sơ đồ thực thể, bảng mô tả trường |

### Bài 2.3: chọn quy trình và lập kế hoạch

**Bước 1. Trả lời các câu hỏi để chọn mô hình:**

| Câu hỏi | Trả lời cho Blue Moon |
|---|---|
| Phần mềm mới hay nâng cấp? | Mới |
| Phạm vi? | Nội bộ, nhỏ |
| Nghiệp vụ đã rõ chưa? | Tương đối rõ, còn phải điều chỉnh |
| Khách có tham gia được không? | Có, ban quản trị tòa nhà |

Dự án nhỏ, yêu cầu còn chỉnh, khách tham gia được nên chọn **Agile**.

**Bước 2. Lập kế hoạch tổng thể** với mốc thời gian cho từng giai đoạn.

**Bước 3. Quy định thế nào là "xong":**

```mermaid
flowchart LR
  A[Nhận việc] --> B[Phát triển]
  B --> C[Kiểm thử, rà soát]
  C -->|Đạt| D[Hoàn thành]
  C -->|Không đạt| B
```

**Bước 4. Các quy định khác:** công cụ quản lý mã nguồn, ai được quyền đưa sản phẩm lên chạy thật, giao tiếp qua kênh nào. Tất cả phải ghi thành văn bản.

### Bài 2.4: tài liệu trong quá trình vận hành

1. Cập nhật thường xuyên, tài liệu cũ còn hại hơn không có.
2. Có quy trình yêu cầu thay đổi, thông báo và phản hồi.
3. Theo dõi tiến độ bằng biểu đồ burn-chart, theo dõi công việc bằng bảng Scrum hoặc Kanban.
4. Kết thúc dự án thì lưu trữ hoặc bàn giao tài liệu.

> **Ý cần nhớ:** chọn mô hình phải dựa vào đặc điểm dự án, và mọi quy định phải được viết ra trước khi làm.

## q-ktpm-bbt-ch03-001

Chương này hướng dẫn áp dụng Scrum: từ danh sách công việc tổng, chọn ra phần làm trong một sprint, rồi theo dõi trên bảng.

```mermaid
flowchart LR
  A[Product Backlog] -->|họp lập kế hoạch| B[Sprint Backlog]
  B --> C[Sprint]
  C --> D[Sản phẩm dùng được]
  D -->|phản hồi| A
```

### Bài 3.1: lập Product Backlog

Là danh sách **mọi** việc cần làm, xếp theo giá trị đem lại cho khách hàng.

**Bước 1. Viết user story** theo mẫu *Là [vai trò], tôi muốn [việc], để [lợi ích]*.

**Bước 2. Xếp ưu tiên và ước tính:**

| Ưu tiên | Hạng mục | Ngày công |
|---|---|---|
| 1 | Là người quản lý thu phí, tôi muốn tạo một khoản thu | 15 |
| 2 | Là người quản lý thu phí, tôi muốn ghi nhận các khoản thu | 20 |
| 3 | Là người quản lý thu phí, tôi muốn thống kê khoản đóng góp từng hộ | 25 |

Danh sách này luôn được cập nhật trong suốt dự án, và là nơi duy nhất quyết định thứ tự công việc.

### Bài 3.2: lập Sprint Backlog

Buổi họp trả lời hai câu hỏi:

| Câu hỏi | Ai tham gia |
|---|---|
| Làm **cái gì** trong sprint này? | Product Owner, nhóm phát triển, Scrum Master |
| Làm **như thế nào**? | Nhóm phát triển, Scrum Master, Product Owner sẵn sàng giải đáp |

Sau đó chia mỗi hạng mục thành việc nhỏ, mỗi việc một người làm trong 1 đến 2 ngày:

| Product Backlog | Sprint Backlog | Người làm | Ước tính |
|---|---|---|---|
| Tạo khoản thu | Chỉnh sửa cơ sở dữ liệu | A | 2 |
| | Tạo giao diện | A | 3 |
| | Bắt sự kiện trên giao diện | A | 5 |
| | Cập nhật khoản thu vào cơ sở dữ liệu | A | 5 |
| Ghi nhận khoản thu | Thiết kế giao diện nhập | B | |
| | Bắt lỗi nhập sai định dạng | B | |
| | Lưu vào cơ sở dữ liệu | B | |

> **Dễ nhầm:** Product Owner quyết định **thứ tự ưu tiên**, còn **khối lượng** nhận vào sprint do nhóm phát triển quyết định.

### Bài 3.3: bảng quản lý trên GitHub

1. Tạo repository, ví dụ `TestAgile`.
2. Vào mục Project, tạo bảng theo mẫu Scrum.
3. Bảng có 5 cột, thêm việc vào rồi kéo thả theo tiến độ:

```mermaid
flowchart LR
  A[Product Backlog] --> B[Sprint Backlog] --> C[Todo] --> D[Review] --> E[Done]
```

## q-ktpm-bbt-ch04-001

### Bài 4.1: tuyên ngôn dự án

Là tài liệu quan trọng nhất khi bắt đầu, do **nhà tài trợ** ban hành. Nó chính thức cho phép dự án tồn tại và trao quyền dùng nguồn lực cho người quản lý.

| Mục | Ví dụ Blue Moon |
|---|---|
| Bối cảnh | Thu phí thủ công, có dùng Excel nhưng hiệu quả thấp |
| Mục đích | Hỗ trợ quản lý phí, hộ khẩu, nhân khẩu |
| Mục tiêu đo được | Quản lý 100% loại phí và 100% hộ gia đình |
| Bàn giao cho khách | Bộ cài, bản quyền, hướng dẫn cài và sử dụng |
| Trong phạm vi | Đặc tả, thiết kế, lập trình, kiểm thử, triển khai |
| Ngoài phạm vi | Nhập dữ liệu ban đầu |
| Ngân sách | 100 triệu đồng, gồm cả dự phòng |
| Các mốc | Thử nghiệm 30/11, chính thức 15/12, xong 30/12/2023 |
| Ràng buộc | Không quá 4 tháng, không vượt ngân sách |

### Bài 4.2: cấu trúc phân cấp công việc WBS

Có hai cách chia. **Theo sản phẩm bàn giao:**

```mermaid
flowchart TB
  A[Phần mềm Blue Moon] --> B[1. Quản lý thu phí]
  A --> C[2. Quản lý người dùng]
  A --> D[3. Quản lý hộ gia đình]
  B --> B1[1.1 Tạo khoản thu]
  B --> B2[1.2 Thu phí]
  B --> B3[1.3 Thống kê]
  C --> C1[2.1 Đăng ký tài khoản]
```

**Theo quy trình,** ví dụ thác nước:

```mermaid
flowchart TB
  A[Phần mềm Blue Moon] --> B[1. Quản lý dự án]
  A --> C[2. Xây dựng]
  A --> D[3. Chăm sóc, hỗ trợ]
  A --> E[4. Vận hành]
  C --> C1[2.1 Phân tích]
  C --> C2[2.2 Thiết kế]
  C --> C3[2.3 Cài đặt]
  C --> C4[2.4 Kiểm thử]
```

> **Quy tắc 100%:** làm xong hết các gói con thì gói cha phải xong, không thiếu và không thừa.

Mỗi gói ở mức cuối phải đủ nhỏ để giao cho một người. Có WBS rồi mới lập được biểu đồ Gantt.

### Bài 4.3: quản lý rủi ro

1. Liệt kê rủi ro.
2. Cho điểm xác suất và tác động, mỗi thứ từ 1 đến 3.
3. Nhân hai điểm để ra mức rủi ro, xử lý mức cao trước.

| Rủi ro | Xác suất | Tác động | Mức | Ngăn ngừa |
|---|---|---|---|---|
| Ước tính quá lạc quan | 2 | 2 | **4** | Họp kỹ, hỏi nhiều bên |
| Thiếu trao đổi, hiểu lầm | 2 | 2 | **4** | Họp định kỳ, thêm kênh liên lạc |
| Tài liệu thiết kế chưa xong | 1 | 3 | **3** | Kiểm tra sản phẩm trung gian |
| Thay đổi yêu cầu | 2 | 1 | **2** | Có văn bản, quy trình thay đổi |
| Nhân sự rời dự án | 1 | 2 | **2** | Chuẩn bị người dự phòng |
| Cắt ngân sách | 1 | 1 | **1** | Có nguồn dự phòng |

Thang tác động: dưới 5% là thấp, 5 đến 10% là vừa, trên 10% là cao, tính theo phạm vi, chất lượng hoặc chi phí.

> **Lưu ý về tài liệu gốc:** phần giải thích năm mức rủi ro in lặp "Mức 4, Mức 5" ở hai dòng cuối. Theo mạch nghĩa thì đó là mức 2 và mức 1, vì mức 5 là nặng nhất.

## q-ktpm-bbt-ch05-001

### Bài 5.1: cấu trúc thư mục dự án

**Sáu bước thực hiện:**

1. Chọn định dạng chuẩn cho thư mục và tài liệu.
2. Đặt quy ước tên.
3. Tạo cây thư mục.
4. Chọn nơi lưu trữ.
5. Thiết lập quyền truy cập và kiểm soát phiên bản.
6. Xem xét, cập nhật thường xuyên.

**Quy ước đặt tên:**

| Nên | Không nên |
|---|---|
| `01_Concept`, `02_Definition` | `1 Concept`, vì 10 sẽ đứng trước 2 |
| `file_name.docx` | `file name.docx` có dấu cách |
| `BaoCao_20231022` | `BaoCao 22/10` có ký tự đặc biệt |
| `KeHoach_final` cho biết trạng thái | `KeHoach_moi_nhat_2` |

**Ví dụ cây thư mục theo giai đoạn:**

```text
AIMS_Project2023/
├── 01_Concept/
├── 02_Definition/
│   ├── 01_Architecture/
│   ├── 02_Requirements/
│   └── 03_Design/
├── 03_Development/
├── 04_Testing/
├── 05_Release/
├── 06_Deployment/
└── 07_Operations/
```

**Thư mục mã nguồn:**

| Tên | Chứa gì |
|---|---|
| `README.md` | Giới thiệu và cách chạy |
| `CHANGELOG` | Thay đổi theo phiên bản, mới nhất ở đầu |
| `LICENSE` | Giấy phép |
| `.gitignore` | Tệp không đưa lên kho |
| `src` | Mã nguồn, chia theo tính năng hoặc theo framework |
| `build`, `docs`, `test`, `config`, `scripts` | Kết quả biên dịch, tài liệu, kiểm thử, cấu hình, công cụ |

### Bài 5.2: tạo kho lưu trữ

**Cách 1, lấy kho có sẵn từ GitHub:**

```bash
git clone <địa chỉ kho>
```

**Cách 2, tạo ở máy rồi nối lên GitHub:**

```bash
git init
git add temp.txt
git commit -m "Tao moi file"
git remote add origin <địa chỉ kho>
```

Thêm thành viên: vào Settings, chọn Collaborators, bấm Add people.

### Bài 5.3: làm việc với kho

```mermaid
flowchart TB
  A[Chọn một lỗi hoặc tính năng] --> B[Pull bản mới nhất]
  B --> C[Tạo nhánh riêng]
  C --> D[Viết mã, commit]
  D --> E[Push nhánh lên GitHub]
  E --> F[Tạo pull request]
  F --> G{Được duyệt?}
  G -->|Chưa| D
  G -->|Rồi| H[Gộp vào nhánh chính]
```

**Xử lý xung đột** khi hai người sửa cùng một chỗ:

1. `git status` để biết tệp nào xung đột.
2. Mở tệp, chọn phần giữ lại, xóa các dòng đánh dấu.
3. `git add <tệp>`
4. `git commit -m "nội dung"`
5. `git push`

> **Phân biệt:** `commit` lưu vào kho ở máy, `push` đưa lên kho chung. Commit xong mà chưa push thì người khác chưa thấy gì.

## q-ktpm-bbt-ch06-001

### Bài 6.1: tìm tác nhân và nghiệp vụ

Đọc mô tả, gạch chân **ai** làm và **làm gì**:

| Tác nhân | Nghiệp vụ |
|---|---|
| Tổ trưởng, tổ phó | Quản lý hộ khẩu, nhân khẩu, biến đổi nhân khẩu, phân quyền tài khoản |
| Kế toán | Lập khoản thu, thu phí, thống kê, truy vấn |

Quy định cần nhớ: phí vệ sinh **bắt buộc**, 6.000 đồng mỗi tháng mỗi nhân khẩu. Khoản đóng góp thì **không quy định** số tiền.

**Ví dụ tính:** hộ 4 người nộp phí vệ sinh cả năm là $6000\cdot12\cdot4=288.000$ đồng.

### Bài 6.2: phân rã chức năng thu phí

```mermaid
flowchart TB
  A[Quản lý thu phí, đóng góp] --> B[Lập danh sách khoản thu]
  A --> C[Thu phí]
  A --> D[Thống kê]
  A --> E[Truy vấn]
```

### Bài 6.3: biểu đồ use case

**Tổng quan:**

```uc
hệ thống | Quản lý thu phí
trái | Kế toán
cột | Đăng nhập; Quản lý khoản thu; Quản lý đợt thu phí
Kế toán -- Đăng nhập
Kế toán -- Quản lý khoản thu
Kế toán -- Quản lý đợt thu phí
```

**Phân rã "Quản lý khoản thu":**

```uc
hệ thống | Quản lý khoản thu
trái | Kế toán
cột | Thêm khoản thu; Sửa khoản thu; Xóa khoản thu
Kế toán -- Thêm khoản thu
Kế toán -- Sửa khoản thu
Kế toán -- Xóa khoản thu
```

**Phân rã "Quản lý đợt thu phí":**

```uc
hệ thống | Quản lý đợt thu phí
trái | Kế toán
cột | Cập nhật khoản nộp của hộ; Truy vấn đợt thu; Thống kê đợt thu
Kế toán -- Cập nhật khoản nộp của hộ
Kế toán -- Truy vấn đợt thu
Kế toán -- Thống kê đợt thu
```

### Bài 6.4: đặc tả use case "Tạo khoản thu"

| Mục | Nội dung |
|---|---|
| Mã | UC002 |
| Tác nhân chính | Kế toán |
| Tiền điều kiện | Đã đăng nhập |
| Hậu điều kiện | Khoản thu mới được cập nhật cho từng hộ |

**Luồng chính, khoản thu bắt buộc:**

| Bước | Thực hiện | Hành động |
|---|---|---|
| 1 | Kế toán | Chọn chức năng tạo khoản thu |
| 2 | Hệ thống | Hiện màn hình tạo khoản thu |
| 3 | Kế toán | Chọn loại: bắt buộc hoặc đóng góp |
| 4 | Kế toán | Chọn khoản bắt buộc: tiền vệ sinh |
| 5 | Kế toán | Truy vấn nhân khẩu các hộ |
| 6 | Hệ thống | Trả về danh sách hộ |
| 7 | Kế toán | Chọn cập nhật khoản thu cho các hộ |
| 8 | Hệ thống | Tính số tiền từng hộ |
| 9 | Kế toán | Chọn hoàn thành |
| 10 | Hệ thống | Lưu khoản thu cho từng hộ |

**Luồng thay thế, khoản đóng góp:**

| Bước | Thực hiện | Hành động |
|---|---|---|
| 4a | Kế toán | Chọn đóng góp |
| 5a | Hệ thống | Hiện màn hình nhập |
| 6a | Kế toán | Nhập tên và số tiền tối thiểu, mặc định 0 đồng |
| 7a – 8a | | Hoàn thành nhập, hệ thống hiện khoản thu mới |
| 9a – 12a | | Truy vấn danh sách hộ, hoàn thành và lưu |

### Bài 6.5: biểu đồ hoạt động

Khi làm bài, vẽ **hai làn** Kế toán và Hệ thống. Hình dưới ghi tên làn ở đầu mỗi ô cho gọn. Bước 3 là chỗ rẽ nhánh.

```mermaid
flowchart TB
  S((Bắt đầu)) --> A["Kế toán: tạo khoản thu mới"]
  A --> B["Hệ thống: hiện màn hình"]
  B --> C["Kế toán: chọn loại khoản thu"]
  C --> D{Bắt buộc?}
  D -->|Đúng| E["Kế toán: truy vấn thông tin hộ"]
  E --> F["Hệ thống: hiện danh sách hộ"]
  F --> G["Kế toán: cập nhật khoản thu"]
  G --> H["Hệ thống: tính tiền từng hộ"]
  H --> I["Kế toán: chọn hoàn thành"]
  D -->|Đóng góp| K["Kế toán: nhập tên, số tiền tối thiểu"]
  K --> L["Hệ thống: hiện khoản thu mới"]
  L --> M["Kế toán: truy vấn hộ, hoàn thành"]
  I --> N["Hệ thống: lưu cho từng hộ"]
  M --> N
  N --> Z((Kết thúc))
```

> **Mẹo:** mỗi dòng trong bảng đặc tả thành một ô, mỗi luồng thay thế thành một nhánh từ hình thoi. Đặc tả đúng thì biểu đồ gần như tự có.

## q-ktpm-bbt-ch07-001

### Bài 7.1: lớp phân tích cho "Thêm khoản thu"

**Bước 1. Tìm lớp theo ba loại:**

| Loại | Câu hỏi | Lớp tìm được |
|---|---|---|
| Boundary | Người dùng nhìn thấy gì? | Form danh sách khoản thu, form thêm khoản thu |
| Control | Ai điều phối? | Control quản lý khoản thu |
| Entity | Lưu cái gì? | Khoản thu |

**Bước 2. Phân việc cho các lớp bằng biểu đồ tuần tự:**

```mermaid
sequenceDiagram
  actor K as Kế toán
  participant D as Form danh sách
  participant T as Form thêm
  participant C as Controller
  participant E as Khoản thu
  K->>D: xemDanhSachKhoanThu()
  D->>C: xemDanhSachKhoanThu()
  C->>E: getListKhoanThu()
  E-->>C: danh sách
  C-->>D: danh sách
  D-->>K: hiện danh sách
  K->>T: themKhoanThu()
  T->>C: themKhoanThu()
  C-->>T: hiển thị form điền
  K->>T: xacNhan(khoanthu)
  T->>C: addKhoanThu(khoanthu)
  C->>E: themVaoDatabase(khoanthu)
  E-->>C: thành công hoặc lỗi
  C-->>T: thông báo
  T-->>K: thông báo
```

**Bước 3. Vẽ sơ đồ lớp phân tích.** Hai lớp có gửi thông điệp cho nhau thì nối với nhau:

```mermaid
classDiagram
  class DanhSachKhoanThu {
    <<boundary>>
    +showKhoanThu()
    +searchKhoanThu()
    +delKhoanThu()
  }
  class ThemKhoanThu {
    <<boundary>>
    +addKhoanThu()
  }
  class SuaKhoanThu {
    <<boundary>>
    +updateKhoanThu()
  }
  class ControlKhoanThu {
    <<control>>
    +getListKhoanThu()
    +addKhoanThu()
    +updateKhoanThu()
    +delKhoanThu()
  }
  class KhoanThu {
    <<entity>>
    -maKhoanThu : int
    -tenKhoanThu : string
    -soTien : double
    -loaiKhoanThu : int
  }
  DanhSachKhoanThu -- ControlKhoanThu
  DanhSachKhoanThu -- ThemKhoanThu
  DanhSachKhoanThu -- SuaKhoanThu
  ControlKhoanThu -- KhoanThu
  ThemKhoanThu -- KhoanThu
  SuaKhoanThu -- KhoanThu
```

### Bài 7.2: lớp phân tích cho "Quản lý thu phí"

Làm tương tự: boundary là form danh sách nộp phí, entity là Khoản thu, Hộ khẩu, Nộp phí, control là Control thu phí.

### Bài 7.3: kiến trúc MVC

```mermaid
flowchart LR
  V[View] -->|sự kiện| C[Controller]
  C -->|cập nhật| M[Model]
  M -->|dữ liệu| V
```

| Package | Chứa gì |
|---|---|
| `models` | `KhoanThuModel` và các lớp dữ liệu |
| `views` | Các tệp giao diện `.fxml` |
| `controllers` | Lớp điều khiển theo use case |
| `services` | Truy vấn cơ sở dữ liệu |

### Bài 7.4: thiết kế dữ liệu

**Bước 1. Quan hệ giữa các thực thể:**

| Quan hệ | Bội số |
|---|---|
| Nhân khẩu là chủ hộ của Hộ khẩu | 1 – 1 |
| Hộ khẩu chứa Nhân khẩu | 1 – n |
| Nhân khẩu tham gia Tạm trú tạm vắng | 1 – n |
| Nhân khẩu thay đổi lịch sử Hộ khẩu | n – n |
| Hộ khẩu nộp phí cho Khoản thu | n – n |

**Bước 2. Đổi sang bảng.** Quan hệ n – n phải tách ra một bảng riêng, ở đây là `nop_tien`:

```mermaid
erDiagram
  ho_khau ||--|{ nop_tien : nop
  khoan_thu ||--|{ nop_tien : gom
  ho_khau {
    int MaHo PK
    varchar DiaChi
    int SoThanhVien
  }
  nop_tien {
    int IDNopTien PK
    int MaKhoanThu PK
    date NgayThu
    double SoTien
    varchar NguoiNop
  }
  khoan_thu {
    int MaKhoanThu PK
    varchar TenKhoanThu
    double SoTien
    int LoaiKhoanThu
  }
```

**Bước 3.** Đặc tả từng trường: kiểu, kích thước, ràng buộc.

### Bài 7.5: sơ đồ lớp chi tiết

1. Xác định phương thức, tham số và kiểu trả về.
2. Xác định loại quan hệ và số lượng.
3. Bổ sung thuộc tính.
4. Hoàn chỉnh: thêm **lớp trung gian** cho quan hệ n – n, thêm **lớp trừu tượng** khi nhiều lớp có phần chung.

### Bài 7.6: thiết kế màn hình

Làm theo thứ tự **bố cục → bản đơn sắc → bản phối màu**.

| Bố cục | Kích thước | Dùng cho |
|---|---|---|
| 1 | 1120 × 645 | Cửa sổ nhỏ: đăng nhập, tạo khoản thu |
| 2, đầu – thân – đuôi | 1440 × 1024 | Trang chính, thống kê |
| 3, trái – đầu – thân | 1440 × 1024 | Trang chính, thống kê |

Mỗi màn hình có bảng đặc tả, ví dụ màn hình đăng nhập:

| Phần tử | Loại | Ghi chú |
|---|---|---|
| Email | Ô nhập | Bắt buộc |
| Password | Ô nhập | Bắt buộc |
| Đăng nhập | Nút | Thành công thì mở trang chủ |
| Quên mật khẩu | Liên kết | Mở màn hình khôi phục |

### Bài 7.7: thiết kế điều hướng

Gắn sự kiện chuyển màn hình cho từng phần tử:

```mermaid
flowchart LR
  A[Đăng nhập] --> B[Trang chính]
  B --> C[Tạo khoản thu]
  B --> D[Thu phí]
  B --> E[Thống kê]
```

### Bài 7.8: đánh giá mẫu thử

Cho người dùng thử, xem phản hồi, sửa rồi lặp lại. Năm tiêu chí về tính dùng được:

| Tiêu chí | Câu hỏi |
|---|---|
| Khả năng học | Người mới mất bao lâu để dùng thạo? |
| Tốc độ vận hành | Phản ứng có kịp công việc không? |
| Chịu lỗi | Người dùng bấm sai thì có sao không? |
| Khôi phục | Có quay lại được sau khi sai không? |
| Tương thích | Có hợp với nhiều cách làm việc không? |

## q-ktpm-bbt-ch08-001

### Bài 8.1: biểu đồ lớp chi tiết

| Lớp | Nên | Không nên |
|---|---|---|
| Model | Chỉ mô tả đối tượng: `getSoTien()` | `updateKhoanThuDb()`, `showKhoanThuInfo()`, `println` |
| View | Chỉ hiển thị | Tính toán, nối cơ sở dữ liệu |
| Controller | Điều phối, một model có thể có nhiều controller | Ôm hết mọi việc |

Lớp model không nhất thiết giống hệt bảng trong cơ sở dữ liệu.

### Bài 8.2: tìm code smell rồi tái cấu trúc

**Trước khi sửa phải có bộ kiểm thử,** để chắc chắn sửa xong chương trình vẫn chạy như cũ.

| Code smell | Dấu hiệu | Cách sửa |
|---|---|---|
| Shotgun Surgery | Thêm một thuộc tính mà phải sửa cả Model, Controller, Service | Gom phần hay đổi về một chỗ |
| Duplicate Code | Sao chép dán nhiều nơi | Tách thành hàm chung |
| Data Clump | Mã, tên, loại, số tiền luôn đi cùng nhau | Gói thành một đối tượng |

*Cột cách sửa được bổ sung từ kiến thức chung.*

### Bài 8.3: quy ước viết mã Java

| Thành phần | Quy ước | Ví dụ |
|---|---|---|
| Lớp | Danh từ, viết hoa chữ đầu | `KhoanThuModel` |
| Phương thức | Động từ, viết thường chữ đầu | `getMaKhoanThu()` |
| Biến | Viết thường chữ đầu | `maKhoanThu` |
| Hằng | Viết hoa hết, nối bằng gạch dưới | `ID_PREFIX` |
| Thụt lề | 4 khoảng trắng | |
| Độ dài dòng | Không quá 80 ký tự | |

Javadoc đặt ngay trước lớp hoặc phương thức, gồm phần mô tả và phần thẻ:

```java
/**
 * Tính số tiền một hộ phải nộp.
 *
 * @param soNhanKhau số người trong hộ
 * @param soThang    số tháng cần thu
 * @return số tiền, đơn vị đồng
 */
int tinhPhiVeSinh(int soNhanKhau, int soThang) {
    return 6000 * soNhanKhau * soThang;
}
```

### Bài 8.4: thay kiểm tra null bằng Null Object

**Vấn đề:** chỗ nào dùng khách hàng cũng phải hỏi `if (customer == null)`.

**Cách sửa:** tạo một lớp con đại diện cho "không có khách".

```java
class NullCustomer extends Customer {
    public String getName() { return "occupant"; }
}

// findCustomer trả về NullCustomer thay vì null
Customer c = findCustomer();
name = c.getName();          // không cần kiểm tra null nữa
```

### Bài 8.5: thay switch bằng đa hình

**Vấn đề:** hàm `getSpeed()` có `switch` theo loại chim. Thêm loại mới phải sửa hàm cũ.

**Cách sửa:** mỗi nhánh thành một lớp con.

```mermaid
classDiagram
  class Bird {
    <<abstract>>
    +getSpeed()* double
  }
  class European {
    +getSpeed() double
  }
  class African {
    +getSpeed() double
  }
  class NorwegianBlue {
    +getSpeed() double
  }
  Bird <|-- European
  Bird <|-- African
  Bird <|-- NorwegianBlue
```

```java
abstract class Bird {
    abstract double getSpeed();
    double getBaseSpeed() { return 10; }
}
class European extends Bird {
    double getSpeed() { return getBaseSpeed(); }
}
class African extends Bird {
    int numberOfCoconuts;
    double getSpeed() { return getBaseSpeed() - getLoadFactor() * numberOfCoconuts; }
    double getLoadFactor() { return 1; }
}
class NorwegianBlue extends Bird {
    boolean isNailed;
    double voltage;
    double getSpeed() { return isNailed ? 0 : getBaseSpeed(voltage); }
    double getBaseSpeed(double v) { return Math.min(24, v * getBaseSpeed()); }
}
```

*Các con số 10, 1, 24 chỉ để mã chạy được, đề không cho.*

### Bài 8.6: công cụ tái cấu trúc của IDE

Với NetBeans: bấm phải vào tệp, chọn Refactor, rồi Inspect and Transform. Các IDE khác cũng có mục Refactor với những lệnh như đổi tên, tách phương thức, chuyển lớp. Dùng công cụ an toàn hơn sửa tay vì nó đổi hết mọi chỗ đang dùng.

## q-ktpm-bbt-ch09-001

Chương này kiểm thử ba chức năng, mỗi chức năng làm cả hai cách:

- **Hộp trắng:** nhìn vào mã, vẽ đồ thị luồng điều khiển, chọn ca đi qua các đường.
- **Hộp đen:** chỉ nhìn đầu vào và đầu ra, lập bảng quyết định.

### Bài 9.1: đăng nhập

Chương trình duyệt danh sách tài khoản. Tìm thấy tài khoản khớp thì mở màn hình làm việc, không thì báo lỗi.

**Hộp trắng.** Dữ liệu có sẵn một tài khoản `admin` / `123456789`. Có 6 đường trên đồ thị, nhưng 2 đường không chạy được vì biến `isLogin` không thể vừa đúng vừa sai. Còn 4 ca:

| Ca | Username | Password | Mong đợi |
|---|---|---|---|
| 1 | admin | 123456789 | Vào màn hình làm việc |
| 2 | admin | 123456 | Báo sai tài khoản hoặc mật khẩu |
| 3 | adminn | 123456789 | Báo sai |
| 4 | adminn | 12345678 | Báo sai |

**Hộp đen.** Bảng quyết định, dấu − là không cần xét:

| | Luật 1 | Luật 2 | Luật 3 |
|---|---|---|---|
| Đúng username | S | Đ | Đ |
| Đúng password | − | S | Đ |
| **Kết quả** | Báo lỗi | Báo lỗi | Vào hệ thống |

Ba luật thành ba ca kiểm thử: đúng cả hai; đúng username sai password; sai username.

### Bài 9.2: tạo khoản thu

**Ràng buộc:** mã là dãy 1 đến 11 chữ số và không trùng; tên từ 1 đến 50 ký tự; số tiền dưới 11 chữ số.

**Hộp trắng:**

```mermaid
flowchart TB
  A((1)) --> B{"2: mã hợp lệ?"}
  B -->|Đ| C{"3: mã không trùng?"}
  C -->|Đ| D{"4: tên hợp lệ?"}
  D -->|Đ| E{"5: tiền hợp lệ?"}
  E -->|Đ| F["6: thêm khoản thu"]
  B -->|S| G["7: báo lỗi"]
  C -->|S| G
  D -->|S| G
  E -->|S| G
  F --> H((8))
  G --> H
```

Có 4 nút quyết định nên cần $4+1=5$ đường. Mã khoản thu 1 đã có trong dữ liệu:

| Ca | Đường | Mã | Tên | Tiền | Mong đợi |
|---|---|---|---|---|---|
| 1 | 1-2-7-8 | trống | a | 5000 | Hãy nhập mã hợp lệ |
| 2 | 1-2-3-7-8 | 1 | a | 50000 | Mã đã bị trùng |
| 3 | 1-2-3-4-7-8 | 4 | trống | 50000 | Hãy nhập tên hợp lệ |
| 4 | 1-2-3-4-5-7-8 | 4 | tiền vệ sinh | trống | Hãy nhập số tiền hợp lệ |
| 5 | 1-2-3-4-5-6-8 | 4 | tiền vệ sinh | 50000 | Thêm thành công |

*Tài liệu gốc ghi các đường kết thúc ở nút 7. Theo hình vẽ thì nút 7 là báo lỗi, nút kết thúc là 8.*

**Hộp đen:**

| | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| Mã hợp lệ | S | Đ | Đ | Đ | Đ |
| Mã không trùng | − | S | Đ | Đ | Đ |
| Tên hợp lệ | − | − | S | Đ | Đ |
| Tiền hợp lệ | − | − | − | S | Đ |
| **Kết quả** | Lỗi mã | Trùng mã | Lỗi tên | Lỗi tiền | Thành công |

Năm luật này trùng đúng năm ca hộp trắng, nên dùng chung một bộ ca.

### Bài 9.3: thu phí

```mermaid
flowchart TB
  A((Bắt đầu)) --> B{Đã chọn khoản thu và người nộp?}
  B -->|Chưa| E[Báo nhập khoản nộp hợp lí]
  B -->|Rồi| C{Người này đã nộp khoản đó?}
  C -->|Đã nộp| F[Báo đã từng nộp]
  C -->|Chưa| D[Thêm nộp tiền]
```

| Ca | Người nộp | Khoản thu | Mong đợi |
|---|---|---|---|
| 1 | 2 | trống | Vui lòng nhập khoản nộp hợp lí |
| 2 | trống | 1 | Vui lòng nhập khoản nộp hợp lí |
| 3 | 3 | 1 | Người này đã từng nộp khoản phí này |
| 4 | 3 | 2 | Thêm nộp tiền thành công |

> **Cách làm chung cho mọi bài:** nút quyết định cộng 1 ra số ca hộp trắng. Bảng quyết định thì mỗi cột sau khi rút gọn là một ca hộp đen.
