# IT3070-One.pdf

- doc_id: `os-lec-ch01`
- nguồn: `operating-systems/lectures/IT3070-One.pdf`
- loại: slides
- số trang: 114
- origin: extracted (tự động, nguyên văn)


## Trang 1 — NGUYÊN LÝ HỆ ĐIỀU HÀNH
<a id="p1"></a>

Nguyên lý Hệ điều hành
NGUYÊN LÝ
HỆ ĐIỀU HÀNH
Phạm Đăng Hải
[email đã ẩn]
[email đã ẩn]
Khoa Khoa học Máy tính
Trường Công nghệ Thông tin & Truyền Thông
Ngày 6 tháng 9 năm 2026
1 / 97


![os-lec-ch01 trang 1](../assets/os-lec-ch01/p0001.webp)


## Trang 2 — Chương 1: Tổng quan về Hệ Điều Hành
<a id="p2"></a>

Chương 1: Tổng quan về Hệ Điều Hành
Chương 1. Tổng quan về Hệ Điều Hành
2 / 97


![os-lec-ch01 trang 2](../assets/os-lec-ch01/p0002.webp)


## Trang 3 — Khái niệm Hệđiều hành Lịch sửphát triển Hệđiều hành
<a id="p3"></a>

Chương 1: Tổng quan về Hệ Điều Hành
1 Khái niệm Hệ điều hành
2 Lịch sử phát triển Hệ điều hành
3 Các khái niệm trong hệ điều hành
4 Định nghĩa và phân loại Hệ điều hành
5 Tính chất cơ bản của Hệ điều hành
6 Cấu trúc hệ điều hành
7 Vấn đề xây dựng Hệ điều hành
3 / 97


![os-lec-ch01 trang 3](../assets/os-lec-ch01/p0003.webp)


## Trang 4 — Khái niệm Hệđiều hành Lịch sửphát triển Hệđiều hành
<a id="p4"></a>

Chương 1: Tổng quan về Hệ Điều Hành
1. Khái niệm Hệ điều hành
1 Khái niệm Hệ điều hành
2 Lịch sử phát triển Hệ điều hành
3 Các khái niệm trong hệ điều hành
4 Định nghĩa và phân loại Hệ điều hành
5 Tính chất cơ bản của Hệ điều hành
6 Cấu trúc hệ điều hành
7 Vấn đề xây dựng Hệ điều hành
4 / 97


![os-lec-ch01 trang 4](../assets/os-lec-ch01/p0004.webp)


## Trang 5 — Khái niệm Hệđiều hành
<a id="p5"></a>

Chương 1: Tổng quan về Hệ Điều Hành
1. Khái niệm Hệ điều hành
1.1 Cấu trúc phân lớp của hệ thống
1 Khái niệm Hệ điều hành
Cấu trúc phân lớp của hệ thống
Chức năng Hệ điều hành
5 / 97


![os-lec-ch01 trang 5](../assets/os-lec-ch01/p0005.webp)


## Trang 6 — Kiến trúc của một hệ thống máy tính
<a id="p6"></a>

Chương 1: Tổng quan về Hệ Điều Hành
1. Khái niệm Hệ điều hành
1.1 Cấu trúc phân lớp của hệ thống
Kiến trúc của một hệ thống máy tính
Một/ nhiều CPUs, các thiết bị điều khiển được liên kết bằng một hệ thống bus chung để truy nhập tới bộ nhớ phân chia
Các thiết bị điều khiển và CPU thực hiện đồng thời, cạnh tranh với nhau
6 / 97


![os-lec-ch01 trang 6](../assets/os-lec-ch01/p0006.webp)


## Trang 7 — Các thành phần của một hệ thống máy tính(Silberschatz 2002)
<a id="p7"></a>

Chương 1: Tổng quan về Hệ Điều Hành
1. Khái niệm Hệ điều hành
1.1 Cấu trúc phân lớp của hệ thống
Các thành phần của một hệ thống máy tính(Silberschatz 2002)
7 / 97


![os-lec-ch01 trang 7](../assets/os-lec-ch01/p0007.webp)


## Trang 8–11 — Các thành phần của một hệthống máy tính Phần cứng (Hardware) Cung cấp các tài nguyên tính toán cơ bản (CPU, bộnhớ, thiết bịvào ra) Hệđiều hành (Operating system
<a id="p11"></a>

Chương 1: Tổng quan về Hệ Điều Hành
1. Khái niệm Hệ điều hành
1.1 Cấu trúc phân lớp của hệ thống
Các thành phần của một hệ thống máy tính
Phần cứng (Hardware) Cung cấp các tài nguyên tính toán cơ bản (CPU, bộ nhớ, thiết bị vào ra)
Hệ điều hành (Operating system) điều khiển và phối hợp việc sử dụng phần cứng cho những ứng dụng khác nhau của nhiều người sử dụng khác nhau
Chương trình ứng dụng(Application programs) (chương trình dịch, hệ cơ sở dữ liệu, game,...) sử dụng tài nguyên của máy tính để giải quyết các yêu cầu của người sử dụng
Người dùng (Users) Người sử dụng, máy móc hay máy tính khác
8 / 97


![os-lec-ch01 trang 11](../assets/os-lec-ch01/p0011.webp)


## Trang 12 — Các thành phần của một hệ thống máy tính (Tanenbaum 2001)
<a id="p12"></a>

Chương 1: Tổng quan về Hệ Điều Hành
1. Khái niệm Hệ điều hành
1.1 Cấu trúc phân lớp của hệ thống
Các thành phần của một hệ thống máy tính (Tanenbaum 2001)
9 / 97


![os-lec-ch01 trang 12](../assets/os-lec-ch01/p0012.webp)


## Trang 13–14 — Mục tiêu Hệ điều hành nằm giữa phần cứng của hệ thống và các chương trình ứng dụng
<a id="p14"></a>

Chương 1: Tổng quan về Hệ Điều Hành
1. Khái niệm Hệ điều hành
1.1 Cấu trúc phân lớp của hệ thống
Mục tiêu
Hệ điều hành nằm giữa phần cứng của hệ thống và các chương trình ứng dụng
Mục tiêu: Cung cấp một môi trường để người sử dụng có thể thực hiện các chương trình ứng dụng và làm cho máy tính dễ sử dụng hơn, thuận lợi hơn và hiệu quả hơn.
Chuẩn hóa giao diện người dùng đối với các hệ thống phần cứng khác nhau
Sử dụng hiệu quả tài nguyên phần cứng và khai thác tối đa hiệu suất của phần cứng
10 / 97


![os-lec-ch01 trang 14](../assets/os-lec-ch01/p0014.webp)


## Trang 15 — Khái niệm Hệđiều hành
<a id="p15"></a>

Chương 1: Tổng quan về Hệ Điều Hành
1. Khái niệm Hệ điều hành
1.2 Chức năng Hệ điều hành
1 Khái niệm Hệ điều hành
Cấu trúc phân lớp của hệ thống
Chức năng Hệ điều hành
11 / 97


![os-lec-ch01 trang 15](../assets/os-lec-ch01/p0015.webp)


## Trang 16 — Chức năng Hệ điều hành
<a id="p16"></a>

Chương 1: Tổng quan về Hệ Điều Hành
1. Khái niệm Hệ điều hành
1.2 Chức năng Hệ điều hành
Chức năng Hệ điều hành
1 Giả lập một máy tính ảo
2 Quản lý tài nguyên của hệ thống
12 / 97


![os-lec-ch01 trang 16](../assets/os-lec-ch01/p0016.webp)


## Trang 17 — Giả lập một máy tính ảo Giúp ẩn dấu chi tiết phải thực hiện và khai thác các chức năng của phần cứng máy tính dễ dàng và hiệu quả hơn. Đơn giản hóa vấn đề lập trình
<a id="p17"></a>

Chương 1: Tổng quan về Hệ Điều Hành
1. Khái niệm Hệ điều hành
1.2 Chức năng Hệ điều hành
Giả lập một máy tính ảo
Giúp ẩn dấu chi tiết phải thực hiện và khai thác các chức năng của phần cứng máy tính dễ dàng và hiệu quả hơn.
Đơn giản hóa vấn đề lập trình
Không phải làm việc với các dãy nhị phân
Tiến trình sở hữu toàn bộ bộ nhớ, thời gian CPU, thiết bị...
của máy ảo
Giao tiếp với thiết bị dễ dàng hơn so với phần cứng thuần túy.
Ethernet card: Trao đổi tin cậy, theo thứ tự (TCP/IP)
Mở rộng hệ thống →hệ thống dường như có những đặc trưng mong muốn (bộ nhớ ảo, máy in ảo..)
Các tiến trình không ảnh hưởng trực tiếp đến tiến trình khác
→ lỗi ở một tiến trình không làm hỏng toàn bộ hệ thống
Hữu ích cho phát triển hệ điều hành
Nếu HĐH thử nghiệm bị lỗi, chỉ giới hạn trong máy ảo
Trợ giúp kểm tra các chương trình trên các HĐH khác
13 / 97


![os-lec-ch01 trang 17](../assets/os-lec-ch01/p0017.webp)


## Trang 18 — Giả lập một máy tính ảo
<a id="p18"></a>

Chương 1: Tổng quan về Hệ Điều Hành
1. Khái niệm Hệ điều hành
1.2 Chức năng Hệ điều hành
Giả lập một máy tính ảo
14 / 97


![os-lec-ch01 trang 18](../assets/os-lec-ch01/p0018.webp)


## Trang 19–20 — Quản lý tài nguyên của hệthống Tài nguyên hệthống (Vi xửlý, bộnhớ, thiết bịvào ra, file...) được chương trình sửdụng đểthực hiện công việc xác định Các chương t
<a id="p20"></a>

Chương 1: Tổng quan về Hệ Điều Hành
1. Khái niệm Hệ điều hành
1.2 Chức năng Hệ điều hành
Quản lý tài nguyên của hệ thống
Tài nguyên hệ thống (Vi xử lý, bộ nhớ, thiết bị vào ra, file...) được chương trình sử dụng để thực hiện công việc xác định
Các chương trình đòi hỏi tài nguyên về mặt thời gian (sử dụng) và không gian (nhớ )
Hệ điều hành phải quản lý tài nguyên để hoạt động của máy tính là hiệu quả nhất
Phân phối các tài nguyên cho các chương trình khi cần thiết
Giải quyết tranh chấp
Quyết định thứ tự cấp phát tài nguyên cho những yêu cầu
Ví dụ: quản lý tài nguyên bộ nhớ (hữu hạn)
Nhiều chương trình cùng có thể được thực hiện
Tránh truy cập bất hợp lệ
Phải đảm bảo toàn vẹn dữ liệu (dùng chung vùng nhớ: file)
§
¦
¤
¥
Chức năng chính : Quản lý tài nguyên của hệ thống
15 / 97


![os-lec-ch01 trang 20](../assets/os-lec-ch01/p0020.webp)


## Trang 21 — Download chương trình máy ảo (Virtual
<a id="p21"></a>

Chương 1: Tổng quan về Hệ Điều Hành
1. Khái niệm Hệ điều hành
1.2 Chức năng Hệ điều hành
Bài tập
Download chương trình máy ảo (Virtual
PC, Bochs, PearPC...)
Cài đặt các hệ điều hành (Windows,
Linux, MacOS, Android,..) trên máy ảo
16 / 97


![os-lec-ch01 trang 21](../assets/os-lec-ch01/p0021.webp)


## Trang 22
<a id="p22"></a>


![os-lec-ch01 trang 22](../assets/os-lec-ch01/p0022.webp)


## Trang 23
<a id="p23"></a>


![os-lec-ch01 trang 23](../assets/os-lec-ch01/p0023.webp)


## Trang 24
<a id="p24"></a>


![os-lec-ch01 trang 24](../assets/os-lec-ch01/p0024.webp)


## Trang 25 — Khái niệm Hệđiều hành Lịch sửphát triển Hệđiều hành
<a id="p25"></a>

Chương 1: Tổng quan về Hệ Điều Hành
2. Lịch sử phát triển Hệ điều hành
1 Khái niệm Hệ điều hành
2 Lịch sử phát triển Hệ điều hành
3 Các khái niệm trong hệ điều hành
4 Định nghĩa và phân loại Hệ điều hành
5 Tính chất cơ bản của Hệ điều hành
6 Cấu trúc hệ điều hành
7 Vấn đề xây dựng Hệ điều hành
20 / 97


![os-lec-ch01 trang 25](../assets/os-lec-ch01/p0025.webp)


## Trang 26 — Lịch sử phát triển Hệ điều hành
<a id="p26"></a>

Chương 1: Tổng quan về Hệ Điều Hành
2. Lịch sử phát triển Hệ điều hành
2.1 Lịch sử phát triển của máy tính điện tử
2 Lịch sử phát triển Hệ điều hành
Lịch sử phát triển của máy tính điện tử
Lịch sử phát triển Hệ điều hành
21 / 97


![os-lec-ch01 trang 26](../assets/os-lec-ch01/p0026.webp)


## Trang 27 — Lịch sử phát triển của máy tính điện tử
<a id="p27"></a>

Chương 1: Tổng quan về Hệ Điều Hành
2. Lịch sử phát triển Hệ điều hành
2.1 Lịch sử phát triển của máy tính điện tử
Lịch sử phát triển của máy tính điện tử
1936 A. Turing & Church đưa ra mô hình tính toán hình thức và chứng minh sự tồn tại của máy tính vạn năng: Máy Turing
1941 Konzard Zuse (Đức) Xây dựng máy tính Rơle: Máy tính nhị phân lập trình được dựa trên công nghệ cơ điện.
1946 Máy ENIAC. Dựa trên đèn điện tử có tốc độ nhanh hơn.
Sơ đồ Von Neumann ra đời trong giai đoạn này
1950-1958 Dùng đèn điện tử thu nhỏ
1959-1963 Dùng chất bán dẫn
1964-1974 Dùng mạch tích hợp thay thế
1974-1990 Mạch tích hợp cỡ lớn: Kỹ thuật này cho phép sản xuất
CPU, bộ nhớ chính hoặc các thiết bị tương tự trong một mạch tích hợp. Kết quả phát sinh ra một lớp máy tính rẻ và các bộ xử lý song song gồm nhiều CPUs
1990-nay Mạch tích hợp cỡ rất lớn và mạch tích hợp thông minh
22 / 97


![os-lec-ch01 trang 27](../assets/os-lec-ch01/p0027.webp)


## Trang 28 — Lịch sử phát triển Hệ điều hành
<a id="p28"></a>

Chương 1: Tổng quan về Hệ Điều Hành
2. Lịch sử phát triển Hệ điều hành
2.2 Lịch sử phát triển Hệ điều hành
2 Lịch sử phát triển Hệ điều hành
Lịch sử phát triển của máy tính điện tử
Lịch sử phát triển Hệ điều hành
23 / 97


![os-lec-ch01 trang 28](../assets/os-lec-ch01/p0028.webp)


## Trang 29 — 1948-1970 : Phần cứng đắt; nhân công rẻ
<a id="p29"></a>

Chương 1: Tổng quan về Hệ Điều Hành
2. Lịch sử phát triển Hệ điều hành
2.2 Lịch sử phát triển Hệ điều hành
Lịch sử phát triển Hệ điều hành
1948-1970 : Phần cứng đắt; nhân công rẻ
1970-1985 : Phần cứng rẻ; nhân công đắt
1981- : Phần cứng rất rẻ, nhân công rất đắt
1981- : Các hệ thống phân tán
1995- : Các thiết bị di động
24 / 97


![os-lec-ch01 trang 29](../assets/os-lec-ch01/p0029.webp)


## Trang 30 — Phần cứng đắt, nhân công rẻ(1/4) Máy tính 1M$ : Tài sản quốc gia và sửdụng chủyếu trong quân sự ⇒Cần tối ưu hóa đểsửdụng hiệu quảphần cứng Thiếu sựtương tác giữ
<a id="p30"></a>

Chương 1: Tổng quan về Hệ Điều Hành
2. Lịch sử phát triển Hệ điều hành
2.2 Lịch sử phát triển Hệ điều hành
Phần cứng đắt, nhân công rẻ (1/4)
Máy tính 1M$ : Tài sản quốc gia và sử dụng chủ yếu trong quân sự
⇒ Cần tối ưu hóa để sử dụng hiệu quả phần cứng
Thiếu sự tương tác giữa người dùng và máy.
Không phân biệt người sử dụng; người lập trình, thao tác viên
Một người dùng tại một thời điểm
Người sử dụng sẽ viết chương trình; gồm nhiều bìa đục lỗ
Tấm bìa đầu tiên là chương trình mồi (bootstraps loader) được đọc vào bộ nhớ và thực hiện
Lệnh trong chương trình mồi đọc vào bộ nhớ và thực hiện các lệnh nằm trên các tấm bìa sau vào bộ nhớ và thực hiện
(chương trình ứng dụng)
Xem xét các đèn hiệu (kết quả), thực hiện gỡ rối
Khó gỡ rối
Lãng phí thời gian máy
Giải pháp: Xử lý theo lô (batch processing)
25 / 97


![os-lec-ch01 trang 30](../assets/os-lec-ch01/p0030.webp)


## Trang 31–32 — Phần cứng đắt, nhân công rẻ(2/4) Xửlý theo lô và có thao tác viên chuyên nghiệp Người lập trình đưa chương trình cho các thao tác viên Thao tác viên kết hợp các
<a id="p32"></a>

Chương 1: Tổng quan về Hệ Điều Hành
2. Lịch sử phát triển Hệ điều hành
2.2 Lịch sử phát triển Hệ điều hành
Phần cứng đắt, nhân công rẻ (2/4)
Xử lý theo lô và có thao tác viên chuyên nghiệp
Người lập trình đưa chương trình cho các thao tác viên
Thao tác viên kết hợp các chương trình thành một gói (batch)
Máy tính đọc và thực hiện lần lượt từng chương trình
Thao tác viên lấy kết quả được in ra và gửi lại người lập trình
Giảm thời gian đợi giữa các công việc
Vấn đề thắt nút trong thao tác vào/ra
Máy tính ngày càng nhanh
Thiết bị đọc bìa chậm
⇒CPU phải chờ đợi đọc/ghi bìa
26 / 97


![os-lec-ch01 trang 32](../assets/os-lec-ch01/p0032.webp)


## Trang 33 — Phần cứng đắt, nhân công rẻ(3/4) Thay thếthiết bịđọc bìa đục lỗbằng thiết bịbăng từ ⇒Máy tính ngoại vi độc lập làm nhiệm vụđọc ghi dữliệu Thiết bịngoại vi được 
<a id="p33"></a>

Chương 1: Tổng quan về Hệ Điều Hành
2. Lịch sử phát triển Hệ điều hành
2.2 Lịch sử phát triển Hệ điều hành
Phần cứng đắt, nhân công rẻ (3/4)
Thay thế thiết bị đọc bìa đục lỗ bằng thiết bị băng từ
⇒ Máy tính ngoại vi độc lập làm nhiệm vụ đọc ghi dữ liệu
Thiết bị ngoại vi được thiết kế để có thể truy nhập bộ nhớ trực tiếp (DMA: Direct Memory Access) bởi sử dụng cơ chế ngắt và kênh vào ra.
HĐH yêu cầu thiết bị vào/ra thực hiện rồi tiếp tục thực hiện công việc.
HĐH sẽ nhận tín hiệu ngắt khi các thiết bị vào ra thực hiện xong yêu cầu
⇒Cho phép overlap giữa tính toán và vào ra
27 / 97


![os-lec-ch01 trang 33](../assets/os-lec-ch01/p0033.webp)


## Trang 34 — Phần cứng đắt, nhân công rẻ (4/4)
<a id="p34"></a>

Chương 1: Tổng quan về Hệ Điều Hành
2. Lịch sử phát triển Hệ điều hành
2.2 Lịch sử phát triển Hệ điều hành
Phần cứng đắt, nhân công rẻ (4/4)
Lập trình lại CPU để dễ dàng hoán đổi giữa các chương trình
Phần cứng: bộ nhớ có kích thước lớn và rẻ hơn. Một vài chương trình thực hiện đồng thời : Đa chương trình
Có thể overlap nhiều hơn thời gian của CPU và thiết bị vào ra
Đòi hỏi bảo vệ bộ nhớ giữa các chương trình và giữ cho lỗi trong một chương trình không ảnh hưởng tới toàn hệ thống
Vấn đề: Hệ điều hành phải quản lý tất cả tương tác ⇒ vượt khỏi tầm kiểm soát (OS360: 1000 lỗi)
28 / 97


![os-lec-ch01 trang 34](../assets/os-lec-ch01/p0034.webp)


## Trang 35 — Phần cứng rẻ, nhân công đắt Các máy tính có giá 10.000$ ⇒được dùng rộng rãi cho nhiều loại việc Công nghệHDH đã ổn định. Sửdụng thiết bịđầu cuối giá rẻ(1000$) c
<a id="p35"></a>

Chương 1: Tổng quan về Hệ Điều Hành
2. Lịch sử phát triển Hệ điều hành
2.2 Lịch sử phát triển Hệ điều hành
Phần cứng rẻ, nhân công đắt
Các máy tính có giá 10.000$ ⇒ được dùng rộng rãi cho nhiều loại việc
Công nghệ HDH đã ổn định.
Sử dụng thiết bị đầu cuối giá rẻ (1000$) cho phép nhiều người dùng cùng tương tác với hệ thống tại một thời điểm
Người sử dụng thực hiện nhiều loại công việc (soạn thảo, chat, gỡ rối chương trình,..) ⇒ cần khai thác hệ thống hiệu quả
Ví dụ máy PC: 10M phép tính/giây; Tốc độ gõ phím 0.2s/1 ký tự => Mất 2M lệnh trong một lần gõ phím
⇒ Hệ điều hành phân chia thời gian
Vấn đề thời gian đáp ứng của hệ thống
Mạng máy tính ra đời (ARPANet : 1968)
Truyền thông giữa các máy
Bảo vệ chống lại những tấn công
29 / 97


![os-lec-ch01 trang 35](../assets/os-lec-ch01/p0035.webp)


## Trang 36 — Phần cứng rất rẻ, nhân công rất đắt Máy tính có giá trị1000$; nhân công 100K $/năm ⇒Máy tính được sửdụng rộng rãi đểviệc hiệu quảhơn Tính toán cá nhân,
<a id="p36"></a>

Chương 1: Tổng quan về Hệ Điều Hành
2. Lịch sử phát triển Hệ điều hành
2.2 Lịch sử phát triển Hệ điều hành
Phần cứng rất rẻ, nhân công rất đắt
Máy tính có giá trị 1000$; nhân công 100K $/năm
⇒ Máy tính được sử dụng rộng rãi để việc hiệu quả hơn
Tính toán cá nhân,
Máy tính rẻ, cung cấp cho mỗi người (PC: Máy tính cá nhân).
Hệ điều hành trên máy tính cá nhân
Tài nguyên phần cứng bị giới hạn (Thời gian đầu : 1980s)
HDH trở thành thư viện của các thủ tục cung cấp sẵn
Một chương trình tại một thời điểm (DOS)
Máy tính cá nhân trở nên mạnh
HDH gặp phải những vấn để phức tạp của một HDH lớn như đa nhiệm, bảo vệ bộ nhớ... (WINXP)
Giao diện người sử dung theo đồ họa (MAC, WIN,..)
30 / 97


![os-lec-ch01 trang 36](../assets/os-lec-ch01/p0036.webp)


## Trang 37 — Các hệ thống phân tán Giai đoạn phát triển của hệ điều hành mạng và HĐH phân tán
<a id="p37"></a>

Chương 1: Tổng quan về Hệ Điều Hành
2. Lịch sử phát triển Hệ điều hành
2.2 Lịch sử phát triển Hệ điều hành
Các hệ thống phân tán
Giai đoạn phát triển của hệ điều hành mạng và HĐH phân tán
Các mạng cục bộ
Các máy tính cùng chia xẻ tài nguyên: máy in, File servers,..
Mô hình Client / Server
Dịch vụ
Tính toán , Lưu trữ
Dịch vụ được cung cấp bởi Internet.
Vấn đề
Độ trễ truyền thông; băng thông, độ tin cậy,..
Virus (love letter virus 05/2000),..
31 / 97


![os-lec-ch01 trang 37](../assets/os-lec-ch01/p0037.webp)


## Trang 38 — Các thiết bị di động Các thiết bị di động ở khắp mọi nơi
<a id="p38"></a>

Chương 1: Tổng quan về Hệ Điều Hành
2. Lịch sử phát triển Hệ điều hành
2.2 Lịch sử phát triển Hệ điều hành
Các thiết bị di động
Các thiết bị di động ở khắp mọi nơi
Điện thoại, Laptop, PDA . . .
Nhỏ, khả chuyển và rẻ → Nhiều máy tính/người
Bị giới hạn về khả năng: tốc độ, bộ nhớ,..
Mạng diện rộng, mạng không dây
Máy tính truyền thống bị phân thành nhiều phần (bàn phím, chuột không dây, lưu trữ từ xa)
Hệ thống ngang hàng (peer-to-peer)
Nhiều thiết bị có cùng vai trò làm việc cùng nhau
Các thành phần của "hệ điều hành" trải rộng toàn cầu
Điện toán đám mây
Cloud operating system
32 / 97


![os-lec-ch01 trang 38](../assets/os-lec-ch01/p0038.webp)


## Trang 39 — Sựra đời và phát triển của hệđiều hành gắn
<a id="p39"></a>

Chương 1: Tổng quan về Hệ Điều Hành
2. Lịch sử phát triển Hệ điều hành
Kết luận
Sự ra đời và phát triển của hệ điều hành gắn liền với sự phát triển của máy tính
Sự phát triển của hệ điều hành kéo theo sự phát triển của máy tính.
33 / 97


![os-lec-ch01 trang 39](../assets/os-lec-ch01/p0039.webp)


## Trang 40 — Khái niệm Hệđiều hành Lịch sửphát triển Hệđiều hành
<a id="p40"></a>

Chương 1: Tổng quan về Hệ Điều Hành
3. Các khái niệm trong hệ điều hành
1 Khái niệm Hệ điều hành
2 Lịch sử phát triển Hệ điều hành
3 Các khái niệm trong hệ điều hành
4 Định nghĩa và phân loại Hệ điều hành
5 Tính chất cơ bản của Hệ điều hành
6 Cấu trúc hệ điều hành
7 Vấn đề xây dựng Hệ điều hành
34 / 97


![os-lec-ch01 trang 40](../assets/os-lec-ch01/p0040.webp)


## Trang 41 — Các khái niệm trong hệđiều hành Tiến trình và luồng
<a id="p41"></a>

Chương 1: Tổng quan về Hệ Điều Hành
3. Các khái niệm trong hệ điều hành
3.1 Tiến trình và luồng
3 Các khái niệm trong hệ điều hành
Tiến trình và luồng
Tài nguyên hệ thống
Bộ xử lý lệnh (Shell)
Lời gọi hệ thống (System calls)
35 / 97


![os-lec-ch01 trang 41](../assets/os-lec-ch01/p0041.webp)


## Trang 42–45 — Tiến trình (process) Tiến trình (tt): một chương trình đang thực hiện
<a id="p45"></a>

Chương 1: Tổng quan về Hệ Điều Hành
3. Các khái niệm trong hệ điều hành
3.1 Tiến trình và luồng
Tiến trình (process)
Tiến trình (tt): một chương trình đang thực hiện
Mã lệnh chương trình có thể thực thi
Dữ liệu của chương trình
Ngăn xếp, con trỏ ngăn xếp, các thanh ghi
Các thông tin cần thiết cho việc thực thi chương trình
Tiến trình >< chương trình
Chương trình: thực thể thụ động, chứa đựng các chỉ thị điều khiển máy tính thực hiện một nhiệm vụ nào đó
Tiến trình: trạng thái động của chương trình.
Hệ thống đa tiến trình phân chia thời gian:
HĐH theo chu kỳ :dừng một tiến trình để bắt đầu một tt khác
Cần lưu thông tin các tt ⇒ Bảng tiến trình (process table)
Một tiến trình có thể khởi tạo tiến trình khác
Shell của HĐH kích hoạt một tiến trình thực hiện lệnh; thực hiện xong, hủy tiến trình mới được kích hoạt
Các tiến trình có thể trao đổi thông tin với nhau
Một tiến trình có thế bao gồm nhiều luồng
36 / 97


![os-lec-ch01 trang 45](../assets/os-lec-ch01/p0045.webp)


## Trang 46 — Luồng (Thread) Luồng: chuỗi (luồng) lệnh được thực hiện trong tiến trình Tiến trình chỉchứa một luồng (Heavyweight Process) Tiến trình gồm nhiều luồng (Lightwei
<a id="p46"></a>

Chương 1: Tổng quan về Hệ Điều Hành
3. Các khái niệm trong hệ điều hành
3.1 Tiến trình và luồng
Luồng (Thread)
Luồng: chuỗi (luồng) lệnh được thực hiện trong tiến trình
Mã thực thi, dữ liệu, Con trỏ lệnh, ngăn xếp, tập thanh ghi riêng
Tiến trình chỉ chứa một luồng (Heavyweight Process)
Tiến trình gồm nhiều luồng (Lightweight process)
Mô hình đa luồng (Multi_Threading):
Các luồng h/động song song, chia sẻ biến toàn cục của tt
37 / 97


![os-lec-ch01 trang 46](../assets/os-lec-ch01/p0046.webp)


## Trang 47 — Các khái niệm trong hệđiều hành Tiến trình và luồng
<a id="p47"></a>

Chương 1: Tổng quan về Hệ Điều Hành
3. Các khái niệm trong hệ điều hành
3.2 Tài nguyên hệ thống
3 Các khái niệm trong hệ điều hành
Tiến trình và luồng
Tài nguyên hệ thống
Bộ xử lý lệnh (Shell)
Lời gọi hệ thống (System calls)
38 / 97


![os-lec-ch01 trang 47](../assets/os-lec-ch01/p0047.webp)


## Trang 48–51 — Định nghĩa Tài nguyên hệthống là tất cảnhững gì cần thiết đểcho một tiến trình có thểthực hiện được Tài nguyên hệthống
<a id="p51"></a>

Chương 1: Tổng quan về Hệ Điều Hành
3. Các khái niệm trong hệ điều hành
3.2 Tài nguyên hệ thống
Định nghĩa
Tài nguyên hệ thống là tất cả những gì cần thiết để cho một tiến trình có thể thực hiện được
Không gian: không gian lưu trữ của hệ thống
Thời gian: Thời gian thực hiện lệnh/truy xuất dữ liệu
Tài nguyên hệ thống
Bộ nhớ
Đặc trưng: dung lượng và thời gian truy cập trực tiếp, tuần tự
Phân cấp: bộ nhớ thực hiện/trong; mở rộng; ngoài
Phân biệt các khái niệm: bộ nhớ (vùng vật lý chứa dữ liệu) và truy cập tới bộ(quá trình tìm đến dữ liệu trên bộ nhớ )
Processor (VXL)
Quan trọng nhất của hệ thống và Được truy cập ở mức câu lệnh
Quan tâm đến thời gian xử lý. Hệ thống nhiều VXL thời gian của từng VXL được quản lý và phân phối độc lập
Thiết bị ngoại vi
Tiếp nhận, kết xuất thông tin (thiết bị vào ra)
Gắn với hệ thống bởi các thiết bị điều khiển
Xét chung thiết bị ngoại vi-thiết bị điều khiển
39 / 97


![os-lec-ch01 trang 51](../assets/os-lec-ch01/p0051.webp)


## Trang 52 — Phân loại tài nguyên Kiểu tài nguyên
<a id="p52"></a>

Chương 1: Tổng quan về Hệ Điều Hành
3. Các khái niệm trong hệ điều hành
3.2 Tài nguyên hệ thống
Phân loại tài nguyên
Kiểu tài nguyên
Tài nguyên vật lý: Các thiết bị vật lý
Tài nguyên logic: biến nhớ; thiết bị ảo
Khả năng sử dụng chung
Tài nguyên dùng chung được: tại một thời điểm nó có thể cấp phát cho nhiều tiến trình khác nhau. Ví dụ: Bộ nhớ
Tài nguyên không dùng chung được nhưng phân chia được:
Các tiến trình sử dụng tài nguyên theo nguyên tắc lần lượt Ví dụ: processor
Tài nguyên không dùng chung được và không phân chia được :
tại một thời điểm nó chỉ có thể cấp phát cho một tiến trình duy nhất. Ví dụ: Máy in
40 / 97


![os-lec-ch01 trang 52](../assets/os-lec-ch01/p0052.webp)


## Trang 53 — Tài nguyên ảo Là loại tài nguyên cung cấp cho chương trình người sửdụng dưới dạng đã được biến đổi Chỉxuất hiện khi hệthống cần tới nó hoặc khi hệthống tạo ra n
<a id="p53"></a>

Chương 1: Tổng quan về Hệ Điều Hành
3. Các khái niệm trong hệ điều hành
3.2 Tài nguyên hệ thống
Tài nguyên ảo
Là loại tài nguyên cung cấp cho chương trình người sử dụng dưới dạng đã được biến đổi
Chỉ xuất hiện khi hệ thống cần tới nó hoặc khi hệ thống tạo ra nó
Tự động mất đi khi hệ thống kết thúc hay chính xác hơn là khi tiến trình gắn với nó đã kết thúc.
Ví dụ: Máy in ảo
P1 P2
Virtual printer
Printer daemon
41 / 97


![os-lec-ch01 trang 53](../assets/os-lec-ch01/p0053.webp)


## Trang 54 — Các khái niệm trong hệđiều hành Tiến trình và luồng
<a id="p54"></a>

Chương 1: Tổng quan về Hệ Điều Hành
3. Các khái niệm trong hệ điều hành
3.3 Bộ xử lý lệnh
3 Các khái niệm trong hệ điều hành
Tiến trình và luồng
Tài nguyên hệ thống
Bộ xử lý lệnh (Shell)
Lời gọi hệ thống (System calls)
42 / 97


![os-lec-ch01 trang 54](../assets/os-lec-ch01/p0054.webp)


## Trang 55 — Bộ xử lý lệnh (Shell) Tiến trình đặc biệt: nơi giao tiếp giữa người dùng và hệ điều hành Nhiệm vụ
<a id="p55"></a>

Chương 1: Tổng quan về Hệ Điều Hành
3. Các khái niệm trong hệ điều hành
3.3 Bộ xử lý lệnh
Bộ xử lý lệnh (Shell)
Tiến trình đặc biệt: nơi giao tiếp giữa người dùng và hệ điều hành
Nhiệm vụ
Nhận lệnh của người sử dụng
Phân tích lệnh
Phát sinh tiến trình mới để thực hiện yêu cầu của lệnh
Nhận lệnh thông qua cơ chế dòng lệnh
Môi trường đơn nhiệm (MS-DOS):
Shell sẽ chờ cho tới khi tiến trình này kết thúc mới có thể nhận lệnh mới
Trong môi trường đa nhiệm (UNIX, WINXP,. . .)
Sau khi khởi tạo và đưa tiến trình mới vào hoạt động, Shell có thể nhận lệnh mới
43 / 97


![os-lec-ch01 trang 55](../assets/os-lec-ch01/p0055.webp)


## Trang 56 — Các khái niệm trong hệđiều hành Tiến trình và luồng
<a id="p56"></a>

Chương 1: Tổng quan về Hệ Điều Hành
3. Các khái niệm trong hệ điều hành
3.4 Lời gọi hệ thống
3 Các khái niệm trong hệ điều hành
Tiến trình và luồng
Tài nguyên hệ thống
Bộ xử lý lệnh (Shell)
Lời gọi hệ thống (System calls)
44 / 97


![os-lec-ch01 trang 56](../assets/os-lec-ch01/p0056.webp)


## Trang 57–58 — Mục đích Tạo môi trường giao tiếp giữa chương trình của người sử dụng và hệ điều hành
<a id="p58"></a>

Chương 1: Tổng quan về Hệ Điều Hành
3. Các khái niệm trong hệ điều hành
3.4 Lời gọi hệ thống
Mục đích
Tạo môi trường giao tiếp giữa chương trình của người sử dụng và hệ điều hành
Chương trình dùng các lời gọi hệ thống để yêu cầu các dịch vụ từ hệ điều hành
Tạo, xóa, sử dụng các dối tượng phần mềm khác nhau được vận hành bởi hệ điều hành
Mỗi lời gọi hệ thống ứng với một thư viện các chương trình con
Lời gọi hệ thống được thực hiện dưới dạng
Các câu lệnh trong các ngôn ngữ lập trình cấp thấp
Lệnh gọi ngắt trong hợp ngữ (Int)
Thủ tục gọi hàm API trong windows
Tham số cho các dịch vụ và kết quả trả về được đặt tại các vùng nhớ đặc biệt
Ví dụ, khi gọi ngắt, mã chức năng được đặt trong thanh ghi
AH
45 / 97


![os-lec-ch01 trang 58](../assets/os-lec-ch01/p0058.webp)


## Trang 59 — Ví dụ Hàm API: int ExitWindowsEx(int uFlags, int dwReason) uFlags Kiểu dịch vụ EWX_LOGOFF Kết thúc các tt và thoát khỏi Windows
<a id="p59"></a>

Chương 1: Tổng quan về Hệ Điều Hành
3. Các khái niệm trong hệ điều hành
3.4 Lời gọi hệ thống
Ví dụ
Hàm API: int ExitWindowsEx(int uFlags, int dwReason) uFlags Kiểu dịch vụ
EWX_LOGOFF Kết thúc các tt và thoát khỏi Windows
EWX_POWEROFF Shutdown hệ thống và tắt máy
EWX_REBOOT Shutdow và khởi động lại hệ thống dwReason Nguyên nhân kết thúc hệ thống
File log_off.c
#include␣<windows.h>
int␣main(int␣argc,␣char␣*argv[]){
␣␣␣␣ExitWindowsEx(EWX_LOGOFF,␣0);
␣␣␣␣return␣0;
}
46 / 97


![os-lec-ch01 trang 59](../assets/os-lec-ch01/p0059.webp)


## Trang 60 — Khái niệm Hệđiều hành Lịch sửphát triển Hệđiều hành
<a id="p60"></a>

Chương 1: Tổng quan về Hệ Điều Hành
4. Định nghĩa và phân loại Hệ điều hành
1 Khái niệm Hệ điều hành
2 Lịch sử phát triển Hệ điều hành
3 Các khái niệm trong hệ điều hành
4 Định nghĩa và phân loại Hệ điều hành
5 Tính chất cơ bản của Hệ điều hành
6 Cấu trúc hệ điều hành
7 Vấn đề xây dựng Hệ điều hành
47 / 97


![os-lec-ch01 trang 60](../assets/os-lec-ch01/p0060.webp)


## Trang 61 — Định nghĩa và phân loại Hệđiều hành
<a id="p61"></a>

Chương 1: Tổng quan về Hệ Điều Hành
4. Định nghĩa và phân loại Hệ điều hành
4.1 Định nghĩa
4 Định nghĩa và phân loại Hệ điều hành
Định nghĩa
Phân loại Hệ điều hành
48 / 97


![os-lec-ch01 trang 61](../assets/os-lec-ch01/p0061.webp)


## Trang 62 — Góc độquan sát Các đối tượng khác nhau có yêu cầu khác nhau vềHĐH Nhiều góc độquan sát đánh giá ⇒nhiều định nghĩa Người sửdụng Là hệthống chương trình phục vụkh
<a id="p62"></a>

Chương 1: Tổng quan về Hệ Điều Hành
4. Định nghĩa và phân loại Hệ điều hành
4.1 Định nghĩa
Góc độ quan sát
Các đối tượng khác nhau có yêu cầu khác nhau về HĐH
Nhiều góc độ quan sát đánh giá ⇒ nhiều định nghĩa
Người sử dụng Là hệ thống chương trình phục vụ khai thác hệ thống tính toán một cách thuận lợi
Người quản lý Là hệ thống chương trình phục vụ quản lý chặt chẽ và sử dụng tối ưu các tài nguyên của hệ thống tính toán
Quan điểm kỹ thuật Là một hệ thống chương trình trang bị cho một máy tính cụ thể để tạo ra một máy tính logic mới với tài nguyên mới và khả năng mới
Quan điểm hệ thống Là một hệ thống mô hình hoá, mô phỏng hoạt động của máy tính, của người sử dụng và của các thao tác viên, hoạt động trong chế độ đối thoại nhằm tạo môi trường khai thác thuận lợi hệ thống máy tính và quản lý tối ưu tài nguyên của hệ thống.
49 / 97


![os-lec-ch01 trang 62](../assets/os-lec-ch01/p0062.webp)


## Trang 63 — Quan điểm hệthống Mô phỏng 3 thành phần ⇒đòi hỏi 3 loại ngôn ngữ Ngôn ngữmáy
<a id="p63"></a>

Chương 1: Tổng quan về Hệ Điều Hành
4. Định nghĩa và phân loại Hệ điều hành
4.1 Định nghĩa
Quan điểm hệ thống
Mô phỏng 3 thành phần
⇒đòi hỏi 3 loại ngôn ngữ
Ngôn ngữ máy
Là ngôn ngữ thực hiện duy nhất
của hệ thống
Mọi ngôn ngữ khác phải dịch ra
ngôn ngữ máy
Ngôn ngữ vận hành của hệ thống
Câu lệnh của HĐH (DOS: Dir,
Del..; Unix: ls, rm,..)
Dịch bởi Shell
Ngôn ngữ thuật toán
Ngôn ngữ lập trình
Chương trình dịch
50 / 97


![os-lec-ch01 trang 63](../assets/os-lec-ch01/p0063.webp)


## Trang 64 — Định nghĩa và phân loại Hệđiều hành
<a id="p64"></a>

Chương 1: Tổng quan về Hệ Điều Hành
4. Định nghĩa và phân loại Hệ điều hành
4.2 Phân loại Hệ điều hành
4 Định nghĩa và phân loại Hệ điều hành
Định nghĩa
Phân loại Hệ điều hành
51 / 97


![os-lec-ch01 trang 64](../assets/os-lec-ch01/p0064.webp)


## Trang 65 — Phân loại
<a id="p65"></a>

Chương 1: Tổng quan về Hệ Điều Hành
4. Định nghĩa và phân loại Hệ điều hành
4.2 Phân loại Hệ điều hành
Phân loại
1 Hệ thống xử lý theo lô đơn chương trình
2 Hệ thống xử lý theo lô đa chương trình
3 Hệ thống phân chia thời gian
4 Hệ thống song song
5 Hệ thống phân tán
6 Hệ thống xử lý thời gian thực
52 / 97


![os-lec-ch01 trang 65](../assets/os-lec-ch01/p0065.webp)


## Trang 66 — Hệthống xửlý theo lô đơn chương trình Thực hiện các chương trình lần lượt theo những chỉthịđã được xác định trước. Khi một chương trình kết thúc, hệthống tựđộng
<a id="p66"></a>

Chương 1: Tổng quan về Hệ Điều Hành
4. Định nghĩa và phân loại Hệ điều hành
4.2 Phân loại Hệ điều hành
Hệ thống xử lý theo lô đơn chương trình
Thực hiện các chương trình lần lượt theo những chỉ thị đã được xác định trước.
Khi một chương trình kết thúc, hệ thống tự động thực hiện chương trình tiếp theo mà không cần sự can thiệp từ bên ngoài
Phải tồn tại bộ giám sát thực hiện dãy các công việc và bộ giám sát phải thường trú trong hệ thống
Đòi hỏi tổ chức hàng đợi công việc
Vấn đề: khi chương trình truy nhập thiết bị vào/ra; processor rơi vào trạng thái chờ đợi
53 / 97


![os-lec-ch01 trang 66](../assets/os-lec-ch01/p0066.webp)


## Trang 67 — Hệ thống xử lý theo lô đa chương trình Cho phép thực hiện nhiều chương trình đồng thời
<a id="p67"></a>

Chương 1: Tổng quan về Hệ Điều Hành
4. Định nghĩa và phân loại Hệ điều hành
4.2 Phân loại Hệ điều hành
Hệ thống xử lý theo lô đa chương trình
Cho phép thực hiện nhiều chương trình đồng thời
Nạp một phần mã và dữ liệu của các chương trình/tiến trình vào bộ nhớ (phần còn lại sẽ được nạp tại thời điểm thích hợp).
Chương trình sẵn sàng được thực hiện
Thực hiện chương trình như hệ thống đơn chương trình
Nếu chương trình thực hiện vào ra, processor được chuyên giao cho chương trình đang sẵn sàng khác
Tiết kiệm bộ nhớ (không cần nạp toàn bộ chương trình vào bộ nhớ)
Hạn chế thời gian rỗi của processor
Chi phí cao cho điều phối processor. Chương trình nào tiếp theo sẽ được sử dụng processor?
Giải quyết vấn đề chia sẻ bộ nhớ giữa các chương trình
54 / 97


![os-lec-ch01 trang 67](../assets/os-lec-ch01/p0067.webp)


## Trang 68 — Hệthống phân chia thời gian Chia sẻthời gian của processor cho các chương trình/tiến trình đang sẵn sàng thực hiện Nguyên tắc giống như hệthống xửlý theo lô đa 
<a id="p68"></a>

Chương 1: Tổng quan về Hệ Điều Hành
4. Định nghĩa và phân loại Hệ điều hành
4.2 Phân loại Hệ điều hành
Hệ thống phân chia thời gian
Chia sẻ thời gian của processor cho các chương trình/tiến trình đang sẵn sàng thực hiện
Nguyên tắc giống như hệ thống xử lý theo lô đa chương trình
(nạp một phần của các chương trình)
Processor được phân phối lại phụ thuộc chủ yếu vào sự điều phối của hệ điều hành
⇒ Điều phối như thế nào? ⇒ Chương 2
Thời gian hoán đổi giữa các tiến trình nhỏ, các chương trình cảm giac song song
Thường được gọi: Hệ điều hành đa nhiệm (Windows)
55 / 97


![os-lec-ch01 trang 68](../assets/os-lec-ch01/p0068.webp)


## Trang 69 — Hệ thống song song Xây dựng cho các hệ thống có nhiều bộ vi xử lý
<a id="p69"></a>

Chương 1: Tổng quan về Hệ Điều Hành
4. Định nghĩa và phân loại Hệ điều hành
4.2 Phân loại Hệ điều hành
Hệ thống song song
Xây dựng cho các hệ thống có nhiều bộ vi xử lý
Nhiều VXL, công việc thực hiện nhanh chóng hơn (Amdahl 67)
Độ tin cậy cao: hỏng một VXL không ảnh hưởng đến hệ thống
Ưu thế hơn hệ thống nhiều máy có một VXL vì cùng chia xẻ bộ nhớ, thiết bị ngoại vi..
Đa xử lý đối xứng (SMP: symmetric)
Mỗi bộ xử lý chạy một tiến trình/luồng
Các VXL giao tiếp với nhau thông qua một bộ nhớ dùng chung
Cơ chế chịu lỗi và khả năng cân bằng tải tối ưu
Vấn đề: Đồng bộ giữa các VXL
Ví dụ: HĐH WinNT
Đa xử lý không đối xứng (ASMP: asymmetric)
Một bộ xử lý chính kiểm soát toàn bộ hệ thống
Các bộ xử lý khác thực hiện theo lệnh của bộ xử lý chính hoặc theo những chỉ thị đã được định nghĩa trước
Mô hình theo dạng quan hệ chủ tớ: Bộ xử lý chính lập lịch cho các bộ xử lý khác
56 / 97


![os-lec-ch01 trang 69](../assets/os-lec-ch01/p0069.webp)


## Trang 70 — Hệthống phân tán Mỗi bộxửlý có bộnhớcục bộriêng, và trao đổi với nhau thông qua các đường truyền thông Các VXL thường khác nhau vềkích thước và chức năng (Máy
<a id="p70"></a>

Chương 1: Tổng quan về Hệ Điều Hành
4. Định nghĩa và phân loại Hệ điều hành
4.2 Phân loại Hệ điều hành
Hệ thống phân tán
Mỗi bộ xử lý có bộ nhớ cục bộ riêng, và trao đổi với nhau thông qua các đường truyền thông
Các VXL thường khác nhau về kích thước và chức năng (Máy cá nhân, máy trạm, máy mini,..)
Hệ thống phân tán được sử dụng để
Chia xẻ tài nguyên : cung cấp cơ chế để chia xẻ tập tin, in ấn tại một vị trí xa...
Tăng tốc độ tính toán: Một thao tác tính toán được chia làm nhiều phần nhỏ được thực hiện một lúc trên nhiều vị trí khác nhau.
An toàn: Một vị trí trong hệ thống bị hỏng, các vị trí khác vẫn tiếp tục làm việc
57 / 97


![os-lec-ch01 trang 70](../assets/os-lec-ch01/p0070.webp)


## Trang 71 — Được sửdụng chủyếu trong lĩnh vực điều khiển. Giải quyết bài toán không muộn hơn một thời
<a id="p71"></a>

Chương 1: Tổng quan về Hệ Điều Hành
4. Định nghĩa và phân loại Hệ điều hành
4.2 Phân loại Hệ điều hành
Hệ thống xử lý thời gian thực
Được sử dụng chủ yếu trong lĩnh vực điều khiển.
Giải quyết bài toán không muộn hơn một thời điểm nào đó
Mỗi bài toán có một hạn định (deadline)
Hệ thống phải cho kết quả chính xác trong khoảng thời gian xác định
Hệ điều hành này đòi hỏi sự phối hợp cao giữa phần mềm và phần cứng.
58 / 97


![os-lec-ch01 trang 71](../assets/os-lec-ch01/p0071.webp)


## Trang 72 — Khái niệm Hệđiều hành Lịch sửphát triển Hệđiều hành
<a id="p72"></a>

Chương 1: Tổng quan về Hệ Điều Hành
5.Tính chất cơ bản của Hệ điều hành
1 Khái niệm Hệ điều hành
2 Lịch sử phát triển Hệ điều hành
3 Các khái niệm trong hệ điều hành
4 Định nghĩa và phân loại Hệ điều hành
5 Tính chất cơ bản của Hệ điều hành
6 Cấu trúc hệ điều hành
7 Vấn đề xây dựng Hệ điều hành
59 / 97


![os-lec-ch01 trang 72](../assets/os-lec-ch01/p0072.webp)


## Trang 73 — Tính chất cơ bản của Hệđiều hành Độtin cậy cao
<a id="p73"></a>

Chương 1: Tổng quan về Hệ Điều Hành
5.Tính chất cơ bản của Hệ điều hành
5.1 Độ tin cậy cao
5 Tính chất cơ bản của Hệ điều hành
Độ tin cậy cao
An toàn
Hiệu quả
Tổng quát theo thời gian
Thuận tiện
60 / 97


![os-lec-ch01 trang 73](../assets/os-lec-ch01/p0073.webp)


## Trang 74 — Độ tin cậy cao Mọi hoạt động, thông báo của HĐH phải chuẩn xác
<a id="p74"></a>

Chương 1: Tổng quan về Hệ Điều Hành
5.Tính chất cơ bản của Hệ điều hành
5.1 Độ tin cậy cao
Độ tin cậy cao
Mọi hoạt động, thông báo của HĐH phải chuẩn xác
Cung cấp thông tin chỉ khi chắc chắn đúng
Khi gặp lỗi: thông báo và ngừng xử lý hoặc trao quyền quyết định cho người dùng
Cần có hỗ trợ từ thiết bị
Ví dụ: C:\>COPY C:\F.TXT A:
Kiểm tra cú pháp của lệnh copy
Kiểm tra I:\O Card (động cơ, khả năng truy nhập ổ)
Kiểm tra sự tồn tại của file F.TXT trên C
Kiểm tra ổ đĩa A
Kiểm tra tồn tại file F.TXT trên A
Có đủ chỗ trống trên A
Đĩa bị bảo vệ chống ghi
Kiểm tra thông tin ghi vào (nếu có yêu cầu)
. . .
61 / 97


![os-lec-ch01 trang 74](../assets/os-lec-ch01/p0074.webp)


## Trang 75 — Tính chất cơ bản của Hệđiều hành Độtin cậy cao
<a id="p75"></a>

Chương 1: Tổng quan về Hệ Điều Hành
5.Tính chất cơ bản của Hệ điều hành
5.2 An toàn
5 Tính chất cơ bản của Hệ điều hành
Độ tin cậy cao
An toàn
Hiệu quả
Tổng quát theo thời gian
Thuận tiện
62 / 97


![os-lec-ch01 trang 75](../assets/os-lec-ch01/p0075.webp)


## Trang 76 — Dữ liệu và chương trình phải được bảo vệ
<a id="p76"></a>

Chương 1: Tổng quan về Hệ Điều Hành
5.Tính chất cơ bản của Hệ điều hành
5.2 An toàn
An toàn
Dữ liệu và chương trình phải được bảo vệ
Không bị thay đổi ngoài ý muốn và trong mọi chế độ làm việc
Hạn chế truy nhập bất hợp pháp
Các tài nguyên khác nhau có yêu cầu bảo vệ khác nhau
Bảo vệ nhiều mức với nhiều công cụ khác nhau
Quan trọng với hệ điều hành đa nhiệm
63 / 97


![os-lec-ch01 trang 76](../assets/os-lec-ch01/p0076.webp)


## Trang 77 — Tính chất cơ bản của Hệđiều hành Độtin cậy cao
<a id="p77"></a>

Chương 1: Tổng quan về Hệ Điều Hành
5.Tính chất cơ bản của Hệ điều hành
5.3 Hiệu quả
5 Tính chất cơ bản của Hệ điều hành
Độ tin cậy cao
An toàn
Hiệu quả
Tổng quát theo thời gian
Thuận tiện
64 / 97


![os-lec-ch01 trang 77](../assets/os-lec-ch01/p0077.webp)


## Trang 78 — Các tài nguyên phải được khai thác triệt để;
<a id="p78"></a>

Chương 1: Tổng quan về Hệ Điều Hành
5.Tính chất cơ bản của Hệ điều hành
5.3 Hiệu quả
Hiệu quả
Các tài nguyên phải được khai thác triệt để;
Tài nguyên hạn chế vẫn giải quyết được những yêu cầu phức tạp.
Hệ thống cần phải duy trì được tính đồng bộ;
Các thiết bị tốc độ chậm không ảnh hưởng tới hoạt động của toàn hệ thống
65 / 97


![os-lec-ch01 trang 78](../assets/os-lec-ch01/p0078.webp)


## Trang 79 — Tính chất cơ bản của Hệđiều hành Độtin cậy cao
<a id="p79"></a>

Chương 1: Tổng quan về Hệ Điều Hành
5.Tính chất cơ bản của Hệ điều hành
5.4 Tổng quát theo thời gian
5 Tính chất cơ bản của Hệ điều hành
Độ tin cậy cao
An toàn
Hiệu quả
Tổng quát theo thời gian
Thuận tiện
66 / 97


![os-lec-ch01 trang 79](../assets/os-lec-ch01/p0079.webp)


## Trang 80 — Hệ thống phải có tính kế thừa.
<a id="p80"></a>

Chương 1: Tổng quan về Hệ Điều Hành
5.Tính chất cơ bản của Hệ điều hành
5.4 Tổng quát theo thời gian
Tổng quát
Hệ thống phải có tính kế thừa.
Các thao tác, thông báo không được thay đổi
Nếu thay đổi: thông báo và hướng dẫn cụ thể
(chkdsk/scandisk)
Đảm bảo tính kế thừa duy trì và phát triển người sử dụng
Hệ thống cần phải có khả năng thích nghi với những thay đổi có thể xảy ra
Ví dụ: Vấn đề Y2K; FAT 12/16/32
67 / 97


![os-lec-ch01 trang 80](../assets/os-lec-ch01/p0080.webp)


## Trang 81 — Tính chất cơ bản của Hệđiều hành Độtin cậy cao
<a id="p81"></a>

Chương 1: Tổng quan về Hệ Điều Hành
5.Tính chất cơ bản của Hệ điều hành
5.5 Thuận tiện
5 Tính chất cơ bản của Hệ điều hành
Độ tin cậy cao
An toàn
Hiệu quả
Tổng quát theo thời gian
Thuận tiện
68 / 97


![os-lec-ch01 trang 81](../assets/os-lec-ch01/p0081.webp)


## Trang 82 — Dễ sử dụng
<a id="p82"></a>

Chương 1: Tổng quan về Hệ Điều Hành
5.Tính chất cơ bản của Hệ điều hành
5.5 Thuận tiện
Thuận tiện
Dễ sử dụng
Nhiều mức với hiệu quả khác nhau
Có hệ thống trợ giúp phong phú
69 / 97


![os-lec-ch01 trang 82](../assets/os-lec-ch01/p0082.webp)


## Trang 83 — Khái niệm Hệđiều hành Lịch sửphát triển Hệđiều hành
<a id="p83"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
1 Khái niệm Hệ điều hành
2 Lịch sử phát triển Hệ điều hành
3 Các khái niệm trong hệ điều hành
4 Định nghĩa và phân loại Hệ điều hành
5 Tính chất cơ bản của Hệ điều hành
6 Cấu trúc hệ điều hành
7 Vấn đề xây dựng Hệ điều hành
70 / 97


![os-lec-ch01 trang 83](../assets/os-lec-ch01/p0083.webp)


## Trang 84 — Cấu trúc hệđiều hành Những thành phần của hệthống
<a id="p84"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.1 Những thành phần của hệ thống
6 Cấu trúc hệ điều hành
Những thành phần của hệ thống
Dịch vụ Hệ điều Hành
Lời gọi hệ thống
Các cấu trúc hệ thống
71 / 97


![os-lec-ch01 trang 84](../assets/os-lec-ch01/p0084.webp)


## Trang 85 — Quản lý tiến trình Quản lý bộ nhớ chính
<a id="p85"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.1 Những thành phần của hệ thống
Những thành phần của hệ thống
Quản lý tiến trình
Quản lý bộ nhớ chính
Quản lý hệ thống vào ra
Quản lý file
Quản lý bộ nhớ lưu trữ
Hệ thống trao đổi dữ liệu (mạng)
Hệ thống bảo vệ
Giao diện người dùng
72 / 97


![os-lec-ch01 trang 85](../assets/os-lec-ch01/p0085.webp)


## Trang 86 — Quản lý tiến trình Tiến trình: Chương trình đang thực hiện Tiến trình sử dụng tài nguyên của hệ thống để hoàn thành công việc
<a id="p86"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.1 Những thành phần của hệ thống
Quản lý tiến trình
Tiến trình: Chương trình đang thực hiện
Tiến trình sử dụng tài nguyên của hệ thống để hoàn thành công việc
Tài nguyên được cấp khi tiến trình được khởi tạo hay khi đang thi hành
Tiến trình kết thúc, tài nguyên được trả về
Hệ thống có thể tồn tại nhiều tiến trình tại một thời điểm
Tiến trình hệ thống
Tiến trình người sử dụng
Nhiệm của hệ điều hành trong việc quản lý tiến trình
Tạo và hủy các tiến trình của người sử dụng và của hệ thống
Ngưng và thực hiện lại một tiến trình
Cung cấp cơ chế đồng bộ tiến trình
Cung cấp cách thông tin giữa các tiến trình
Cung cấp cơ chế kiểm soát bế tắc giữa các tiến trình
73 / 97


![os-lec-ch01 trang 86](../assets/os-lec-ch01/p0086.webp)


## Trang 87 — Quản lý bộnhớchính Bộnhớchính là một mảng kiểu byte (word). Mỗi phần tửcó địa chỉ. Đó là nơi lưu dữliệu được CPU truy xuất Một chương trình muốn thi hành trước 
<a id="p87"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.1 Những thành phần của hệ thống
Quản lý bộ nhớ chính
Bộ nhớ chính là một mảng kiểu byte (word). Mỗi phần tử có địa chỉ. Đó là nơi lưu dữ liệu được CPU truy xuất
Một chương trình muốn thi hành trước hết phải được ánh xạ thành địa chỉ tuyệt đối và nạp vào bộ nhớ chính.Khi chương trình thi hành, hệ thống truy xuất các chỉ thị và dữ liệu của chương trình trong bộ nhớ chính.
Để tối ưu hóa quá trình hoạt động của CPU và tốc độ của máy tính, một số tiến trình được lưu giữ trong bộ nhớ
Vai trò của Hệ điều hành trong việc quản lý bộ nhớ chính
Lưu giữ thông tin về các vị trí trong bộ nhớ đã được sử dụng và ai sử dụng
Quyết định tiến trình nào được nạp vào bộ nhớ chính, khi bộ nhớ đã có thể dùng được
Cấp phát và thu hồi bộ nhớ khi cần thiết
74 / 97


![os-lec-ch01 trang 87](../assets/os-lec-ch01/p0087.webp)


## Trang 88 — Quản lý hệthống vào ra Mục đích: che dấu những đặc thù của các thiết bịphần cứng đối với người sửdụng thay vào đó làm cho người sửdụng dễ
<a id="p88"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.1 Những thành phần của hệ thống
Quản lý hệ thống vào ra
Mục đích: che dấu những đặc thù của các thiết bị phần cứng đối với người sử dụng thay vào đó làm cho người sử dụng dễ thao tác hơn
Quản lý hệ thống vào ra bao gồm
Thành phần quản lý bộ nhớ gồm buffering, caching, spooling
Giao tiếp điều khiển thiết bị (device drivers) tổng quát.
Bộ điều khiển cho các thiết bị phần cứng đặc biệt. Chỉ có device driver mới hiểu đến cấu trúc đặc thù của thiết bị mà nó mô tả.
75 / 97


![os-lec-ch01 trang 88](../assets/os-lec-ch01/p0088.webp)


## Trang 89 — Quản lý file Máy tính có thể lưu trữ thông tin trên nhiều loại thiết bị lưu trữ khác nhau,
<a id="p89"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.1 Những thành phần của hệ thống
Quản lý file
Máy tính có thể lưu trữ thông tin trên nhiều loại thiết bị lưu trữ khác nhau,
File (Tập tin)đơn vị lưu trữ cơ bản nhất
Nhiệm vụ của quản lý file
Tạo/ xoá một tập tin/ thư mục.
Hỗ trợ các thao tác trên file và thư mục
Ánh xạ file trên hệ thống lưu trữ phụ.
Backup hệ thống file trên các thiết bị lưu trữ.
76 / 97


![os-lec-ch01 trang 89](../assets/os-lec-ch01/p0089.webp)


## Trang 90 — Quản lý bộnhớlưu trữ Chương được lưu trữtrên bộnhớphụ(đĩa từ) cho tới khi nó được nạp vào trong bộnhớchính và thực hiện sửdụng đĩa để
<a id="p90"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.1 Những thành phần của hệ thống
Quản lý bộ nhớ lưu trữ
Chương được lưu trữ trên bộ nhớ phụ (đĩa từ) cho tới khi nó được nạp vào trong bộ nhớ chính và thực hiện sử dụng đĩa để chứa dữ liệu và kết quả xử lý
Có thể sử dụng đĩa để chứa dữ liệu và kết quả xử lý tạm thời:
bộ nhớ ảo
Vai trò của hệ điều hành trong việc quản lý đĩa
Quản lý vùng trống trên đĩa
Cung cấp vùng lưu trữ theo yêu cầu
Lập lịch cho truy nhâp đĩa hiệu quả
77 / 97


![os-lec-ch01 trang 90](../assets/os-lec-ch01/p0090.webp)


## Trang 91 — Hệ thống trao đổi dữ liệu (Hệ thống phân tán) Hệ thống phân tán gồm tập các VXL (có thể không đồng nhất) không có đồng hồ và bộ nhớ chung. Mỗi VXL có bộ nhớ cục bộ riêng
<a id="p91"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.1 Những thành phần của hệ thống
Hệ thống trao đổi dữ liệu (Hệ thống phân tán)
Hệ thống phân tán gồm tập các VXL (có thể không đồng nhất) không có đồng hồ và bộ nhớ chung. Mỗi VXL có bộ nhớ cục bộ riêng
Các VXL liên kết qua hệ thống mạng truyền thông
Truyền thông được thực hiện nhờ các giao thức (FTP,
HTTP...)
Hệ phân tán cho phép người sử dụng truy nhập tới các tài nguyên khác nhau
Truy nhập tới tài nguyên dùng chung cho phép
Tăng tốc độ tính toán
Tăng khả năng sẵn sàng của dữ liệu
Tăng độ tin cậy của hệ thống
78 / 97


![os-lec-ch01 trang 91](../assets/os-lec-ch01/p0091.webp)


## Trang 92 — Bảo vệ hệ thống Hệ thống nhiều người dùng đồng thời ⇒ Các tiến trình phải được bảo vệ từ các sự hoạt động của tiến trình khác
<a id="p92"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.1 Những thành phần của hệ thống
Bảo vệ hệ thống
Hệ thống nhiều người dùng đồng thời ⇒ Các tiến trình phải được bảo vệ từ các sự hoạt động của tiến trình khác
Bảo vệ là cơ chế kiểm soát truy nhập của chương trình, tiến trình hay người dùng tới hệ thống hoặc các tài nguyên người dùng
Cơ chế bảo vệ đòi hỏi
Phân biệt giữa sử dụng hợp pháp và không hợp pháp
Xác lập các kiểm soát được áp đặt
Cung cấp phương tiện ép buộc
79 / 97


![os-lec-ch01 trang 92](../assets/os-lec-ch01/p0092.webp)


## Trang 93 — Giao diện người dùng Thực hiện câu lệnh người dùng. Các câu lệnh được cung cấp cho hệ điều hành bởi các câu lệnh điều khiển nhằm
<a id="p93"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.1 Những thành phần của hệ thống
Giao diện người dùng
Thực hiện câu lệnh người dùng. Các câu lệnh được cung cấp cho hệ điều hành bởi các câu lệnh điều khiển nhằm
Tạo và quản lý tiến trình
Quản lý bộ nhớ chính, bộ nhớ lưu trữ
Truy nhập hệ thống file
Bảo vệ
Hệ thống mạng
. . .
Giao diện người dùng có thể là dòng lệnh (DOS, UNIX) hay thân thiện hơn nhờ dùng giao diện đồ họa (Windows, MacOS)
80 / 97


![os-lec-ch01 trang 93](../assets/os-lec-ch01/p0093.webp)


## Trang 94 — Cấu trúc hệđiều hành Những thành phần của hệthống
<a id="p94"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.2 Dịch vụ Hệ điều Hành
6 Cấu trúc hệ điều hành
Những thành phần của hệ thống
Dịch vụ Hệ điều Hành
Lời gọi hệ thống
Các cấu trúc hệ thống
81 / 97


![os-lec-ch01 trang 94](../assets/os-lec-ch01/p0094.webp)


## Trang 95–99 — Dịch vụchính yếu Thi hành chương trình : hệthống có khảnăng nạp chương trình vào bộnhớvà thi hành. Chương trình phải chấm dứt thi hành theo cách thông thường ha
<a id="p99"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.2 Dịch vụ Hệ điều Hành
Dịch vụ chính yếu
Thi hành chương trình : hệ thống có khả năng nạp chương trình vào bộ nhớ và thi hành. Chương trình phải chấm dứt thi hành theo cách thông thường hay bất thường (lỗi)
Thao tác nhập xuất : Để tăng tính hiệu quả, chương trình không truy xuất trực tiếp các thiết bị vào/ra. Hệ điều hành phải cung cấp phương tiện để thực hiện vào ra.
Thao tác trên hệ thống tập tin Chương trình có khả năng đọc, viết tạo xóa file
Truyền thông: Trao đổi thông tin giữa các tiến trình đang thực thi trên cùng một máy hoặc trên các máy trong mạng.
Truyền thông được thực hiện nhờ bộ nhớ phân chia hoặc bằng kỹ thuật chuyển thông điệp.
Phát hiện lỗi Đảm bảo thực hiện chính xác bởi chỉ ra lỗi tại
CPU, bộ nhớ, trong thiết bị vào ra hay trong các chương trình. Mỗi dạng lỗi, HĐH sẽ có cách giải quyết tương ứng.
82 / 97


![os-lec-ch01 trang 99](../assets/os-lec-ch01/p0099.webp)


## Trang 100 — Dịch vụ phụ trợ Không nhằm trợ giúp người dùng mà dùng để vận hành hệ thống hiệu quả
<a id="p100"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.2 Dịch vụ Hệ điều Hành
Dịch vụ phụ trợ
Không nhằm trợ giúp người dùng mà dùng để vận hành hệ thống hiệu quả
Cung cấp tài nguyên Phân phối tài nguyên cho nhiều người dùng hoặc nhiều công việc thực diện tròng cùng thời điểm
Thống kê báo cáo Lưu giữ thông tin về loại và số lượng tài nguyên sử dụng, nhằm sử dụng cho tính toán (giá thành sử dung), nghiên cứu (cải tiến hệ thống)
Bảo vệ Đảm bảo mọi truy nhập tới các tài nguyên hệ thống đều được kiểm soát
83 / 97


![os-lec-ch01 trang 100](../assets/os-lec-ch01/p0100.webp)


## Trang 101 — Cấu trúc hệđiều hành Những thành phần của hệthống
<a id="p101"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.3 Lời gọi hệ thống
6 Cấu trúc hệ điều hành
Những thành phần của hệ thống
Dịch vụ Hệ điều Hành
Lời gọi hệ thống
Các cấu trúc hệ thống
84 / 97


![os-lec-ch01 trang 101](../assets/os-lec-ch01/p0101.webp)


## Trang 102 — Lời gọi hệ thống Lời gọi hệ thống cung cấp một giao tiếp giữa tiến trình và hệ điều hành
<a id="p102"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.3 Lời gọi hệ thống
Lời gọi hệ thống
Lời gọi hệ thống cung cấp một giao tiếp giữa tiến trình và hệ điều hành
85 / 97


![os-lec-ch01 trang 102](../assets/os-lec-ch01/p0102.webp)


## Trang 103 — Phân loại lời gọi hệ thống Quản lý tiến trình: khởi tạo tiến trình, huỷ tiến trình.. Quản lý bộ nhớ: cấp phát và giải phóng bộ nhớ...
<a id="p103"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.3 Lời gọi hệ thống
Phân loại lời gọi hệ thống
Quản lý tiến trình: khởi tạo tiến trình, huỷ tiến trình..
Quản lý bộ nhớ: cấp phát và giải phóng bộ nhớ...
Quản lý file: tạo mới, xoá, đọc và ghi file...
Quản lý thiết bị vào ra: thực hiện trao đổi vào/ra...
Trao đổi thông tin với hệ thống lấy/đặt ngày giờ...
Truyền thông liên tiến trình
86 / 97


![os-lec-ch01 trang 103](../assets/os-lec-ch01/p0103.webp)


## Trang 104 — Cấu trúc hệđiều hành Những thành phần của hệthống
<a id="p104"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.4 Các cấu trúc hệ thống
6 Cấu trúc hệ điều hành
Những thành phần của hệ thống
Dịch vụ Hệ điều Hành
Lời gọi hệ thống
Các cấu trúc hệ thống
87 / 97


![os-lec-ch01 trang 104](../assets/os-lec-ch01/p0104.webp)


## Trang 105 — Cấu trúc đơn giản (MSDOS; phiên bản UNIX đầu tiên)
<a id="p105"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.4 Các cấu trúc hệ thống
Các cấu trúc hệ thống
Cấu trúc đơn giản (MSDOS; phiên bản UNIX đầu tiên)
Cấu trúc theo lớp (UNIX, OS2)
Máy ảo (MS-DOS chạy trên nền Windows, Máy ảo Java)
Mô hình Client-Server (WINNT)
88 / 97


![os-lec-ch01 trang 105](../assets/os-lec-ch01/p0105.webp)


## Trang 106 — Cấu trúc MS-DOS (Silberschatz 2002)
<a id="p106"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.4 Các cấu trúc hệ thống
Cấu trúc MS-DOS (Silberschatz 2002)
89 / 97


![os-lec-ch01 trang 106](../assets/os-lec-ch01/p0106.webp)


## Trang 107 — Cấu trúc UNIX (Silberschatz 2002)
<a id="p107"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.4 Các cấu trúc hệ thống
Cấu trúc UNIX (Silberschatz 2002)
90 / 97


![os-lec-ch01 trang 107](../assets/os-lec-ch01/p0107.webp)


## Trang 108 — Cấu trúc OS/2 (Silberschatz 2002)
<a id="p108"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.4 Các cấu trúc hệ thống
Cấu trúc OS/2 (Silberschatz 2002)
91 / 97


![os-lec-ch01 trang 108](../assets/os-lec-ch01/p0108.webp)


## Trang 109 — Máy ảo (Silberschatz 2002)
<a id="p109"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.4 Các cấu trúc hệ thống
Máy ảo (Silberschatz 2002)
92 / 97


![os-lec-ch01 trang 109](../assets/os-lec-ch01/p0109.webp)


## Trang 110 — Mô hình Client-Server (Tanenbaum 2001)
<a id="p110"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.4 Các cấu trúc hệ thống
Mô hình Client-Server (Tanenbaum 2001)
93 / 97


![os-lec-ch01 trang 110](../assets/os-lec-ch01/p0110.webp)


## Trang 111 — Mô hình Client-Server trong hệ phân tán (Tanenbaum 2001)
<a id="p111"></a>

Chương 1: Tổng quan về Hệ Điều Hành
6. Cấu trúc hệ điều hành
6.4 Các cấu trúc hệ thống
Mô hình Client-Server trong hệ phân tán (Tanenbaum 2001)
94 / 97


![os-lec-ch01 trang 111](../assets/os-lec-ch01/p0111.webp)


## Trang 112 — Khái niệm Hệđiều hành Lịch sửphát triển Hệđiều hành
<a id="p112"></a>

Chương 1: Tổng quan về Hệ Điều Hành
7.Vấn đề xây dựng Hệ điều hành
1 Khái niệm Hệ điều hành
2 Lịch sử phát triển Hệ điều hành
3 Các khái niệm trong hệ điều hành
4 Định nghĩa và phân loại Hệ điều hành
5 Tính chất cơ bản của Hệ điều hành
6 Cấu trúc hệ điều hành
7 Vấn đề xây dựng Hệ điều hành
95 / 97


![os-lec-ch01 trang 112](../assets/os-lec-ch01/p0112.webp)


## Trang 113 — Nguyên tắc modul Nguyên tắc tương đối trong định vị
<a id="p113"></a>

Chương 1: Tổng quan về Hệ Điều Hành
7.Vấn đề xây dựng Hệ điều hành
Nguyên tắc xây dựng hệ điều hành
Nguyên tắc modul
Nguyên tắc tương đối trong định vị
Nguyên tắc macroprocessor
Nguyên tắc khởi tạo trong cài đặt
Nguyên tắc lặp chức năng
Nguyên tắc giá trị chuẩn
Nguyên bảo vệ nhiều mức
96 / 97


![os-lec-ch01 trang 113](../assets/os-lec-ch01/p0113.webp)


## Trang 114 — Tóm tắt
<a id="p114"></a>

Chương 1: Tổng quan về Hệ Điều Hành
Tóm tắt
1 Khái niệm Hệ điều hành
Cấu trúc phân lớp của hệ thống
Chức năng Hệ điều hành
2 Lịch sử phát triển Hệ điều hành
Lịch sử phát triển của máy tính
điện tử
Lịch sử phát triển Hệ điều hành
3 Các khái niệm trong hệ điều hành
Tiến trình và luồng
Tài nguyên hệ thống
Bộ xử lý lệnh (Shell)
Lời gọi hệ thống (System calls)
4 Định nghĩa và phân loại Hệ điều
hành
Định nghĩa
Phân loại Hệ điều hành
5 Tính chất cơ bản của Hệ điều
hành
Độ tin cậy cao
An toàn
Hiệu quả
Tổng quát theo thời gian
Thuận tiện
6 Cấu trúc hệ điều hành
Những thành phần của hệ
thống
Dịch vụ Hệ điều Hành
Lời gọi hệ thống
Các cấu trúc hệ thống
7 Vấn đề xây dựng Hệ điều hành
97 / 97


![os-lec-ch01 trang 114](../assets/os-lec-ch01/p0114.webp)
