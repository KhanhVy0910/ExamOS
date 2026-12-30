# HDH_chuong 1_2019_color.pdf

- doc_id: `os-lec19-ch01`
- nguồn: `operating-systems/lectures/drive-download-20261229T133712Z-1-001.zip!/HDH_chuong 1_2019_color.pdf`
- loại: slides
- số trang: 111
- origin: extracted (tự động, nguyên văn)


## Trang 1 — NGUYÊN LÝ HỆ ĐIỀU HÀNH
<a id="p1"></a>

1
NGUYÊN LÝ HỆ ĐIỀU HÀNH
Bộ môn Khoa học Máy tính
Viện Công nghệ Thông tin và Truyền thông
Trường Đại Học Bách Khoa Hà Nội
[email đã ẩn]


![os-lec19-ch01 trang 1](../assets/os-lec19-ch01/p0001.webp)


## Trang 2 — MỤC ĐÍCH – YÊU CẦU
<a id="p2"></a>

2
MỤC ĐÍCH – YÊU CẦU
- Là giáo trình cơ sở chuyên ngành:
- Xét các vấn đề HĐH bất kỳ phải giải quyết,
- Phương thức giải quyết các vấn đề đó.
- Hỗ trợ cho các môn khác trong việc xây dựng cơ sở cho Tin học.
- Những v/đ xem xét sẽ không lạc hậu trong tương lai.


![os-lec19-ch01 trang 2](../assets/os-lec19-ch01/p0002.webp)


## Trang 3 — MỤC ĐÍCH – YÊU CẦU
<a id="p3"></a>

3
MỤC ĐÍCH – YÊU CẦU
- Mang yếu tố chuyên đề:
- Minh hoạ cho các v/đ lý thuyết,
- Khoảng cách giữa và thực tế công nghệ ở Tin học nói chung và HĐH nói riêng gần như bằng 0.
- Như vậy: đây là một giáo trình khó, khá nặng nề.


![os-lec19-ch01 trang 3](../assets/os-lec19-ch01/p0003.webp)


## Trang 4 — TÀI LIỆU
<a id="p4"></a>

4
TÀI LIỆU
- A.Tanenbaum Design and Implementation operating system.
- A. Tanenbaum Advanced Concepts to
Operating Systems.
- Microsoft Press Inside to WINDOWS 2000.
- Nguyên lý hệ điều hành:
- TS. Nguyễn Kim Tuấn
- TS.Hà Quang Thụy
- NXB Khoa học kỹ thuật
- Hệ điều hành: Tác giả: Ths.Nguyễn Thanh
Tùng


![os-lec19-ch01 trang 4](../assets/os-lec19-ch01/p0004.webp)


## Trang 5 — Thời gian biểu
<a id="p5"></a>

Thời gian biểu
- Lý thuyết: 45 tiết
- Bài tập: 15 tiết
- Đánh giá:
- Quá trình: Thi giữa kỳ+Điểm chuyên cần
- Cuối kỳ: Thi
- Hình thức thi
5


![os-lec19-ch01 trang 5](../assets/os-lec19-ch01/p0005.webp)


## Trang 6 — Chương 1: Tổng quan về Hệ điều hành
<a id="p6"></a>

Chương 1: Tổng quan về Hệ điều hành
6
1. Khái niệm Hệ điều hành
2. Lịch sử phát triển Hệ điều hành
3. Các khái niệm trong hệ điều hành
4. Định nghĩa và phân loại hệ điều hành
5. Tính chất cơ bản của Hệ điều hành
6. Cấu trúc hệ điều hành
7. Các vấn đề xây dựng hệ điều hành


![os-lec19-ch01 trang 6](../assets/os-lec19-ch01/p0006.webp)


## Trang 7 — Chương 1: Tổng quan về Hệ điều hành
<a id="p7"></a>

Chương 1: Tổng quan về Hệ điều hành
7
1. Khái niệm Hệ điều hành
2. Lịch sử phát triển Hệ điều hành
3. Các khái niệm trong hệ điều hành
4. Định nghĩa và phân loại hệ điều hành
5. Tính chất cơ bản của Hệ điều hành
6. Cấu trúc hệ điều hành
7. Các vấn đề xây dựng hệ điều hành


![os-lec19-ch01 trang 7](../assets/os-lec19-ch01/p0007.webp)


## Trang 8 — 1. Khái niệm Hệ điều hành
<a id="p8"></a>

1. Khái niệm Hệ điều hành
- Cấu trúc phân lớp của hệ thống
- Chức năng của Hệ điều hành
8


![os-lec19-ch01 trang 8](../assets/os-lec19-ch01/p0008.webp)


## Trang 9 — Cấu trúc phân lớp của hệ thống
<a id="p9"></a>

Cấu trúc phân lớp của hệ thống
- Kiến trúc của một hệ thống máy tính
9
- Một/Nhiều CPU, các thiết bị điều khiển được liên kết bằng một hệ thống bus chung để truy nhập tới bộ nhớ phân chia
- Các thiết bị điều khiển và CPU thực hiện đồng thời, cạnh tranh với nhau


![os-lec19-ch01 trang 9](../assets/os-lec19-ch01/p0009.webp)


## Trang 10 — Cấu trúc phân lớp của hệ thống
<a id="p10"></a>

Cấu trúc phân lớp của hệ thống
- Các thành phần của một hệ thống máy
tính
10


![os-lec19-ch01 trang 10](../assets/os-lec19-ch01/p0010.webp)


## Trang 11 — Cấu trúc phân lớp của hệ thống
<a id="p11"></a>

Cấu trúc phân lớp của hệ thống
- Phần cứng (Hardware) Cung cấp các tài nguyên tính toán cơ bản (CPU, bộ nhớ, thiết bị vào ra)
- Hệ điều hành (Operating System) điều khiển và phối hợp việc sử dụng phần cứng cho những ứng dụng khác nhau của nhiều người sử dụng khác nhau
- Chương trình Ứng dụng (Application
programs) hệ cơ sở dữ liệu, game, … sử dụng tài nguyên của máy tính để giải quyết yêu cầu của người dung
- Người dùng (Users) Người sử dụng, máy móc hay máy tính khác 11


![os-lec19-ch01 trang 11](../assets/os-lec19-ch01/p0011.webp)


## Trang 12 — Cấu trúc phân lớp của hệ thống
<a id="p12"></a>

Cấu trúc phân lớp của hệ thống
12


![os-lec19-ch01 trang 12](../assets/os-lec19-ch01/p0012.webp)


## Trang 13 — Cấu trúc phân lớp của hệ thống
<a id="p13"></a>

Cấu trúc phân lớp của hệ thống
- Vị trí
- Hệ điều hành nằm giữa phần cứng của hệ thống và chương trình ứng dụng
- Mục tiêu của hệ điều hành
- cung cấp một môi trường cho các chương trình ứng dụng.
- máy tính dể sử dụng hơn, thuận lợi hơn và hiệu quả hơn.
13


![os-lec19-ch01 trang 13](../assets/os-lec19-ch01/p0013.webp)


## Trang 14 — Chức năng của hệ điều hành
<a id="p14"></a>

Chức năng của hệ điều hành
- Giả lập một máy tính ảo
- Quản lý tài nguyên của hệ thống
14


![os-lec19-ch01 trang 14](../assets/os-lec19-ch01/p0014.webp)


## Trang 15 — Chức năng của hệ điều hành
<a id="p15"></a>

Chức năng của hệ điều hành
- Giả lập một máy tính ảo
- Trong suốt thành phần phần cứng
- Tập trung khai thác các chức năng của phần cứng máy tính dễ dàng và hiệu quả hơn.
- Đơn giản hóa vấn đề lập trình
- Không phải làm việc với dãy nhị phân
- Tiến trình sở hữu toàn bộ bộ nhớ, thời gian CPU, thiết bị,… của máy ảo
- Giao tiếp với các thiết bị dễ dang hơn so với phần cứng thuần túy.
VD: ethernet card: tcp/ip
- Mở rộng hệ thống theo nhu cầu sử dụng: bộ nhớ, máy in,…
- Các tiến trình không ảnh hưởng trực tiếp đến tiến trình khác → không làm ảnh hưởng đến hệ thống
- Hữu ích cho phát triển hệ điều hành
- Nếu HĐH thử nghiệm bị lỗi, chỉ ảnh hưởng đến tiến trình ảo
- Trợ giúp kiểm tra chương trình trên môi trường hệ điều hành khác
15


![os-lec19-ch01 trang 15](../assets/os-lec19-ch01/p0015.webp)


## Trang 16 — Chức năng của hệ điều hành
<a id="p16"></a>

Chức năng của hệ điều hành
- Giả lập một máy tính ảo
16


![os-lec19-ch01 trang 16](../assets/os-lec19-ch01/p0016.webp)


## Trang 17 — Chức năng của hệ điều hành
<a id="p17"></a>

Chức năng của hệ điều hành
- Quản lý tài nguyên của hệ thống
- Tài nguyên hệ thống (Vi xử lý, bộ nhớ, thiết bị vào ra
- Các chương trình đòi hỏi tài nguyên về mặt thời gian sử dụng và không gian bộ nhớ
→Hệ điều hành phải quản lý tài nguyên để hoạt động của máy tính là hiệu quả nhất
- Phân phối tài nguyên cho các chương trình
- Giải quyết tranh chấp tài nguyên
- Điều phối cấp phát tài nguyên đáp ứng yêu cầu
VD: quản lý tài nguyên bộ nhớ (hữu hạn): nhiều chương trình dung chung, tránh truy nhập không hợp lệ, toàn vẹn dữ liệu
17


![os-lec19-ch01 trang 17](../assets/os-lec19-ch01/p0017.webp)


## Trang 18 — Chức năng của hệ điều hành
<a id="p18"></a>

Chức năng của hệ điều hành
- Quản lý tài nguyên của hệ thống
- Hệ điều hành có thể được coi như là bộ phân phối tài nguyên của máy tính.
- VD: thời gian sử dụng CPU, bộ nhớ, tập tin, thiết bị vào ra, …
- Hệ điều hành tồn tại để giải quyết các vấn đề sử dụng hệ thống máy tính.
- thực hiện các chương trình dễ dàng hơn
- hỗ trợ cho các thao tác trên hệ thống máy tính hiệu quả hơn
18


![os-lec19-ch01 trang 18](../assets/os-lec19-ch01/p0018.webp)


## Trang 19 — Chương 1: Tổng quan về Hệ điều hành
<a id="p19"></a>

Chương 1: Tổng quan về Hệ điều hành
19
1. Khái niệm Hệ điều hành
2. Lịch sử phát triển Hệ điều hành
3. Các khái niệm trong hệ điều hành
4. Định nghĩa và phân loại hệ điều hành
5. Tính chất cơ bản của Hệ điều hành
6. Cấu trúc hệ điều hành
7. Các vấn đề xây dựng hệ điều hành


![os-lec19-ch01 trang 19](../assets/os-lec19-ch01/p0019.webp)


## Trang 20 — 2. Lịch sử phát triển Hệ điều hành
<a id="p20"></a>

2. Lịch sử phát triển Hệ điều hành
- Lịch sử phát triển của máy tính điện tử
- Lịch sử phát triển hệ điều hành
20


![os-lec19-ch01 trang 20](../assets/os-lec19-ch01/p0020.webp)


## Trang 21 — Lịch sử phát triển của máy tính điện tử
<a id="p21"></a>

Lịch sử phát triển của máy tính điện tử
21


![os-lec19-ch01 trang 21](../assets/os-lec19-ch01/p0021.webp)


## Trang 22 — Lịch sử phát triển của hệ điều hành
<a id="p22"></a>

Lịch sử phát triển của hệ điều hành
22


![os-lec19-ch01 trang 22](../assets/os-lec19-ch01/p0022.webp)


## Trang 23 — Lịch sử phát triển của hệ điều hành
<a id="p23"></a>

23
Lịch sử phát triển của hệ điều hành
- Thế hệ thứ nhất (1945-1955)
- Howard Aiken (Havard) và John von Neumann
(Princeton)
- Xây dựng máy tính dùng bóng chân không
- Kích thước lớn
- Với hơn 10000 bóng chân không
- Ngôn ngữ lập trình và Hệ điều hành chưa được biết đến
- Đầu những năm 50->phiếu đục lỗ thay cho bảng điều khiển


![os-lec19-ch01 trang 23](../assets/os-lec19-ch01/p0023.webp)


## Trang 24 — Lịch sử phát triển của HĐH
<a id="p24"></a>

24
Lịch sử phát triển của HĐH
- Thế hệ thứ 2 (1955-1965)
- Sự ra đời của thiết bị bán dẫn
- lập trình FORTRAN và hợp ngữ
- Hệ thống xử lý theo lô
- Thế hệ thứ 3 (1965-1980)
- mạch tích hợp (IC)
- hệ điều hành chia sẻ thời gian
- Thế hệ thứ 4 (1980-nay)
- máy tính cá nhân (PC-Personal Computer)
- hệ điều hành mạng và hệ điều hành phân tán


![os-lec19-ch01 trang 24](../assets/os-lec19-ch01/p0024.webp)


## Trang 25 — Lịch sử phát triển của HĐH
<a id="p25"></a>

Lịch sử phát triển của HĐH
25


![os-lec19-ch01 trang 25](../assets/os-lec19-ch01/p0025.webp)


## Trang 26 — Lịch sử phát triển của HĐH
<a id="p26"></a>

Lịch sử phát triển của HĐH
26


![os-lec19-ch01 trang 26](../assets/os-lec19-ch01/p0026.webp)


## Trang 27 — Lịch sử phát triển của HĐH
<a id="p27"></a>

Lịch sử phát triển của HĐH
27


![os-lec19-ch01 trang 27](../assets/os-lec19-ch01/p0027.webp)


## Trang 28 — Chương 1: Tổng quan về Hệ điều hành
<a id="p28"></a>

Chương 1: Tổng quan về Hệ điều hành
28
1. Khái niệm Hệ điều hành
2. Lịch sử phát triển Hệ điều hành
3. Các khái niệm trong hệ điều hành
4. Định nghĩa và phân loại hệ điều hành
5. Tính chất cơ bản của Hệ điều hành
6. Cấu trúc hệ điều hành
7. Các vấn đề xây dựng hệ điều hành


![os-lec19-ch01 trang 28](../assets/os-lec19-ch01/p0028.webp)


## Trang 29 — 3. Các khái niệm trong hệ điều hành
<a id="p29"></a>

3. Các khái niệm trong hệ điều hành
- Tiến trình và luồng
- Tài nguyên hệ thống
- Bộ xử lý lệnh (Shell)
- Lời gọi hệ thống
29


![os-lec19-ch01 trang 29](../assets/os-lec19-ch01/p0029.webp)


## Trang 30 — 3. Các khái niệm trong hệ điều hành
<a id="p30"></a>

3. Các khái niệm trong hệ điều hành
- Một tiến trình có thể có nhiều luồng
30


![os-lec19-ch01 trang 30](../assets/os-lec19-ch01/p0030.webp)


## Trang 31 — 3. Các khái niệm trong hệ điều hành
<a id="p31"></a>

3. Các khái niệm trong hệ điều hành
31
Tài nguyên hệ thống


![os-lec19-ch01 trang 31](../assets/os-lec19-ch01/p0031.webp)


## Trang 32 — 3. Các khái niệm trong hệ điều hành
<a id="p32"></a>

3. Các khái niệm trong hệ điều hành
- Tiến trình và luồng
- Tài nguyên hệ thống
- Bộ xử lý lệnh (Shell)
- Lời gọi hệ thống
32


![os-lec19-ch01 trang 32](../assets/os-lec19-ch01/p0032.webp)


## Trang 33 — Tài nguyên của hệ thống
<a id="p33"></a>

Tài nguyên của hệ thống
- Là tất cả những gì cần thiết để cho 1 tiến trình có thể thực hiện được
- Không gian: không gian lưu trữ của hệ thống
- Thời gian: Thời gian thực hiện lệnh/truy xuất dữ liệu
33


![os-lec19-ch01 trang 33](../assets/os-lec19-ch01/p0033.webp)


## Trang 34 — Tài nguyên của hệ thống
<a id="p34"></a>

Tài nguyên của hệ thống
- Tài nguyên hệ thống
- Bộ nhớ
- Đặc trưng: dung lượng và thời gian truy cập trực tiếp, tuần tự
- Phân cấp: bộ nhớ thực hiện/trong; mở rộng;
ngoài
- Phân biệt các khái niệm:
- Bộ nhớ → vùng vật lý chứa dữ liệu)
- Truy cập tới bộ nhớ → quá trình tìm đến dữ liệu trên bộ nhớ
34


![os-lec19-ch01 trang 34](../assets/os-lec19-ch01/p0034.webp)


## Trang 35 — Tài nguyên của hệ thống
<a id="p35"></a>

Tài nguyên của hệ thống
- Tài nguyên hệ thống
- Processor (VXL)
- Quan trọng nhất của hệ thống
- Được truy cập ở mức câu lệnh
- Quan tâm đến thời gian xử lý.
- Hệ thống nhiều VXL, thời gian của từng VXL được quản lý và phân phối độc lập
35


![os-lec19-ch01 trang 35](../assets/os-lec19-ch01/p0035.webp)


## Trang 36 — Tài nguyên của hệ thống
<a id="p36"></a>

Tài nguyên của hệ thống
- Tài nguyên hệ thống
- Thiết bị ngoại vi
- Tiếp nhận, kết xuất thông tin (thiết bị vào ra)
- Gắn với hệ thống bởi các thiết bị điều khiển
→ Xét chung thiết bị ngoại vi-thiết bị điều khiển
36


![os-lec19-ch01 trang 36](../assets/os-lec19-ch01/p0036.webp)


## Trang 37 — Tài nguyên của hệ thống
<a id="p37"></a>

Tài nguyên của hệ thống
- Phân loại tài nguyên
- Kiểu tài nguyên
- Tài nguyên vật lý: Các thiết bị vật lý
- Tài nguyên logic: biến nhớ; thiết bị ảo
- Khả năng sử dụng chung
- Dùng chung: tại 1 thời điểm nó có thể cấp phát cho nhiều tiến trình khác nhau. Ví dụ: Bộ nhớ
- Không dùng chung
- Phân chia: các TT sử dụng tài nguyên theo nguyên tắc lần lượt. Ví dụ: processor
- Không phân chia: tại 1 thời điểm nó chỉ có thể cấp phát cho 1 TT duy nhất. Ví dụ: Máy in
37


![os-lec19-ch01 trang 37](../assets/os-lec19-ch01/p0037.webp)


## Trang 38 — Tài nguyên của hệ thống
<a id="p38"></a>

Tài nguyên của hệ thống
- Tài nguyên logic
- Là loại tài nguyên cung cấp cho chương trình người sử dụng dưới dạng đã được biến đổi
- Chỉ xuất hiện khi hệ thống cần tới nó hoặc khi hệ thống tạo ra nó
- Tự động mất đi khi hệ thống kết thúc hay chính xác hơn là khi TT gắn với nó đã kết thúc.
- Ví dụ: Máy in ảo
38


![os-lec19-ch01 trang 38](../assets/os-lec19-ch01/p0038.webp)


## Trang 39 — 3. Các khái niệm trong hệ điều hành
<a id="p39"></a>

3. Các khái niệm trong hệ điều hành
- Tiến trình và luồng
- Tài nguyên hệ thống
- Bộ xử lý lệnh (Shell)
- Lời gọi hệ thống
39


![os-lec19-ch01 trang 39](../assets/os-lec19-ch01/p0039.webp)


## Trang 40 — Tài nguyên của hệ thống
<a id="p40"></a>

Tài nguyên của hệ thống
- Bộ xử lý lệnh (Shell)
- TT đặc biệt: nơi giao tiếp giữa người dùng và HĐH
- Nhiệm vụ
- Nhận lệnh của người sử dụng
- Phân tích lệnh
- Phát sinh TT mới để thực hiện yêu cầu của lệnh
- Nhận lệnh thông qua cơ chế dòng lệnh
- Môi trường đơn nhiệm (MS-DOS):
- Shell sẽ chờ cho tới khi TT này kết thúc mới có thể nhận lệnh mới
- Môi trường đa nhiệm (UNIX, WINXP,. . .) Sau khi khởi tạo và đưa TT mới vào hoạt động, Shell có thể nhận lệnh mới
40


![os-lec19-ch01 trang 40](../assets/os-lec19-ch01/p0040.webp)


## Trang 41 — 3. Các khái niệm trong hệ điều hành
<a id="p41"></a>

3. Các khái niệm trong hệ điều hành
- Tiến trình và luồng
- Tài nguyên hệ thống
- Bộ xử lý lệnh (Shell)
- Lời gọi hệ thống (System Call)
41


![os-lec19-ch01 trang 41](../assets/os-lec19-ch01/p0041.webp)


## Trang 42 — Lời gọi hệ thống
<a id="p42"></a>

Lời gọi hệ thống
• Tạo môi trường giao tiếp giữa chương trình của người sử dụng và HĐH
• Chương trình dùng các lời gọi hệ thống để yêu cầu các dịch vụ từ HĐH
• Tạo, xóa, sử dụng các đối tượng phần mềm khác nhau được vận hành bởi HĐH
•Mỗi lời gọi hệ thống ứng với 1 thư viện các chương trình con


![os-lec19-ch01 trang 42](../assets/os-lec19-ch01/p0042.webp)


## Trang 43 — Lời gọi hệ thống
<a id="p43"></a>

Lời gọi hệ thống
•Lời gọi hệ thống được thực hiện dưới dạng
•Các câu lệnh trong các ngôn ngữ lập trình cấp thấp
•Lệnh gọi ngắt trong hợp ngữ (Int)
•Thủ tục gọi hàm API trong windows
•Tham số cho các dịch vụ và kết quả trả về được đặt tại các vùng nhớ đặc biệt
•Ví dụ, khi gọi ngắt, mã chức năng được đặt trong thanh ghi
AH
•Int 05 : in màn hình ; Int 13/AH=03h - DISK - WRITE DISK
SECTOR


![os-lec19-ch01 trang 43](../assets/os-lec19-ch01/p0043.webp)


## Trang 44 — Lời gọi hệ thống
<a id="p44"></a>

Lời gọi hệ thống
Ví dụ
Ví dụ


![os-lec19-ch01 trang 44](../assets/os-lec19-ch01/p0044.webp)


## Trang 45 — Chương 1: Tổng quan về Hệ điều hành
<a id="p45"></a>

Chương 1: Tổng quan về Hệ điều hành
45
1. Khái niệm Hệ điều hành
2. Lịch sử phát triển Hệ điều hành
3. Các khái niệm trong hệ điều hành
4. Định nghĩa và phân loại hệ điều hành
5. Tính chất cơ bản của Hệ điều hành
6. Cấu trúc hệ điều hành
7. Các vấn đề xây dựng hệ điều hành


![os-lec19-ch01 trang 45](../assets/os-lec19-ch01/p0045.webp)


## Trang 46 — 4. Định nghĩa và phân loại Hệ điều hành
<a id="p46"></a>

4. Định nghĩa và phân loại Hệ điều hành
1. Định nghĩa
2. Phân loại


![os-lec19-ch01 trang 46](../assets/os-lec19-ch01/p0046.webp)


## Trang 47 — 4.1. Định nghĩa
<a id="p47"></a>

4.1. Định nghĩa
Góc độ quan sát
• Các đối tượng khác nhau có yêu cầu khác nhau về HĐH
• Nhiều góc độ quan sát đánh giá ⇒ nhiều định nghĩa
❖Người sử dụng
❖Người quản lý
❖Quan điểm kỹ thuật
❖Quan điểm hệ thống
Theo góc độ quan sát


![os-lec19-ch01 trang 47](../assets/os-lec19-ch01/p0047.webp)


## Trang 48 — 4.1. Định nghĩa
<a id="p48"></a>

Hệ điều hành là hệ thống chương trình phục vụ khai thác hệ thống tính toán một cách thuận lợi
Người sử dụng
4.1. Định nghĩa


![os-lec19-ch01 trang 48](../assets/os-lec19-ch01/p0048.webp)


## Trang 49 — 4.1. Định nghĩa
<a id="p49"></a>

4.1. Định nghĩa
Hệ điều hành là hệ thống chương trình phục vụ quản lý chặt chẽ và sử dụng tối ưu các tài nguyên của hệ thống tính toán
Người quản lý


![os-lec19-ch01 trang 49](../assets/os-lec19-ch01/p0049.webp)


## Trang 50 — 4.1. Định nghĩa
<a id="p50"></a>

4.1. Định nghĩa
Hệ điều hành là một hệ thống chương trình trang bị cho một máy tính cụ thể để tạo ra một máy tính logic mới với tài nguyên mới và khả năng mới
Quan điểm kỹ thuật


![os-lec19-ch01 trang 50](../assets/os-lec19-ch01/p0050.webp)


## Trang 51 — 4.1. Định nghĩa
<a id="p51"></a>

4.1. Định nghĩa
Hệ điều hành là một hệ thống mô hình hoá, mô phỏng hoạt động của máy tính, của người sử dụng và của các thao tác viên, hoạt động trong chế độ đối thoại nhằm tạo môi trường khai thác thuận lợi hệ thống máy tính và quản lý tối ưu tài nguyên của hệ thống.
Quan điểm hệ thống


![os-lec19-ch01 trang 51](../assets/os-lec19-ch01/p0051.webp)


## Trang 52 — 4.1. Định nghĩa
<a id="p52"></a>

4.1. Định nghĩa
Mô phỏng 3 thành phần ⇒đòi hỏi 3 loại
ngôn ngữ
• Ngôn ngữ máy
• Là ngôn ngữ thực hiện duy nhất
của hệ thống
• Mọi ngôn ngữ khác phải dịch ra
ngôn ngữ máy
• Ngôn ngữ vận hành của hệ thống
• Câu lệnh của HĐH (DOS: Dir, Del..;
Unix: ls, rm,..)
• Dịch bởi Shell
• Ngôn ngữ thuật toán
• Ngôn ngữ lập trình
• Chương trình dịch
Quan điểm hệ thống


![os-lec19-ch01 trang 52](../assets/os-lec19-ch01/p0052.webp)


## Trang 53 — 4. Định nghĩa và phân loại Hệ điều hành
<a id="p53"></a>

4. Định nghĩa và phân loại Hệ điều hành
1. Định nghĩa
2. Phân loại


![os-lec19-ch01 trang 53](../assets/os-lec19-ch01/p0053.webp)


## Trang 54 — • Hệ thống xử lý theo lô đơn chương trình
<a id="p54"></a>

4.2 Phân loại
• Hệ thống xử lý theo lô đơn chương trình
• Hệ thống xử lý theo lô đa chương trình
• Hệ thống phân chia thời gian
• Hệ thống xử lý thời gian thực
• Hệ thống song song
• Hệ thống phân tán


![os-lec19-ch01 trang 54](../assets/os-lec19-ch01/p0054.webp)


## Trang 55 — 4.2 Phân loại
<a id="p55"></a>

4.2 Phân loại
• Thực hiện các chương trình (Job) lần lượt theo những chỉ thị đã được xác định trước.
• Khi 1 Job kết thúc, hệ thống tự động thực hiện Job tiếp theo mà không cần sự can thiệp từ bên ngoài
• Phải tồn tại bộ giám sát thực hiện dãy các Job và bộ giám sát phải thường trú trong hệ thống
• Đòi hỏi tổ chức hàng đợi công việc (Job queue)
• Vấn đề: khi chương trình truy nhập thiết bị vào/ra; processor rơi vào trạng thái chờ đợi
Hệ thống xử lý theo lô đơn chương trình


![os-lec19-ch01 trang 55](../assets/os-lec19-ch01/p0055.webp)


## Trang 56 — 4.2 Phân loại
<a id="p56"></a>

4.2 Phân loại
• Cho phép thực hiện nhiều chương trình đồng thời
Hệ thống xử lý theo lô đa chương trình


![os-lec19-ch01 trang 56](../assets/os-lec19-ch01/p0056.webp)


## Trang 57 — 4.2 Phân loại
<a id="p57"></a>

4.2 Phân loại
• Cho phép thực hiện nhiều chương trình đồng thời
• Nạp một phần mã và dữ liệu của các chương trình/tiến trình vào bộ nhớ (phần còn lại sẽ được nạp tại thời điểm thích hợp).
=>Chương trình sẵn sàng được thực hiện
• Thực hiện chương trình như hệ thống đơn chương trình
• Nếu chương trình thực hiện vào ra, processor được chuyển giao cho chương trình đang sẵn sàng khác
Hệ thống xử lý theo lô đa chương trình


![os-lec19-ch01 trang 57](../assets/os-lec19-ch01/p0057.webp)


## Trang 58 — 4.2 Phân loại
<a id="p58"></a>

4.2 Phân loại
Ưu điểm:
•Tiết kiệm bộ nhớ (không cần nạp toàn bộ chương trình vào bộ nhớ)
•Hạn chế thời gian rỗi của processor
•Chi phí cao cho điều phối processor.
• Chương trình nào tiếp theo sẽ được sử dụng processor?
•Giải quyết vấn đề chia sẻ bộ nhớ giữa các chương trình ?
Hệ thống xử lý theo lô đa chương trình


![os-lec19-ch01 trang 58](../assets/os-lec19-ch01/p0058.webp)


## Trang 59 — 4.2 Phân loại
<a id="p59"></a>

4.2 Phân loại
• Chia sẻ thời gian của processor cho các chương trình/tiến trình đang sẵn sàng thực hiện
• Nguyên tắc giống như hệ thống xử lý theo lô đa chương trình
(nạp một phần của các chương trình)
• Processor được phân phối lại phụ thuộc chủ yếu vào sự điều phối của HĐH ⇒ Điều phối như thế nào? ⇒ Chương 2
• Thời gian hoán đổi giữa các tiến trình nhỏ, các chương trình cảm giác song song
• Thường được gọi: HĐH đa nhiệm (Windows)
Hệ thống phân chia thời gian


![os-lec19-ch01 trang 59](../assets/os-lec19-ch01/p0059.webp)


## Trang 60 — 4.2 Phân loại
<a id="p60"></a>

4.2 Phân loại
Hệ thống chia sẻ thời gian


![os-lec19-ch01 trang 60](../assets/os-lec19-ch01/p0060.webp)


## Trang 61 — 4.2 Phân loại
<a id="p61"></a>

4.2 Phân loại
Hệ thống chia sẻ thời gian


![os-lec19-ch01 trang 61](../assets/os-lec19-ch01/p0061.webp)


## Trang 62 — 4.2 Phân loại
<a id="p62"></a>

4.2 Phân loại
• Xây dựng cho các hệ thống có nhiều bộ vi xử lý
• Nhiều VXL, công việc thực hiện nhanh chóng hơn
• Độ tin cậy cao: hỏng một VXL không ảnh hưởng đến hệ thống
• Ưu thế hơn hệ thống nhiều máy có một VXL vì cùng chia sẻ bộ nhớ, thiết bị ngoại vi...
• Đa xử lý đối xứng (SMP: symmetric)
• Mỗi bộ xử lý chạy 1 tiến trình/tiểu trình
• Các VXL giao tiếp với nhau thông qua 1 bộ nhớ dùng chung
• Cơ chế chịu lỗi và khả năng cân bằng tải tối ưu
• Vấn đề: Đồng bộ giữa các VXL
• Ví dụ: HĐH WinNT
Hệ thống song song


![os-lec19-ch01 trang 62](../assets/os-lec19-ch01/p0062.webp)


## Trang 63 — 4.2 Phân loại
<a id="p63"></a>

4.2 Phân loại
• Đa xử lý không đối xứng (ASMP: asymmetric)
• 1 bộ xử lý chính kiểm soát toàn bộ hệ thống
• Các bộ xử lý khác thực hiện theo lệnh của bộ xử lý chính hoặc theo những chỉ thị đã được định nghĩa trước
• Mô hình này theo dạng quan hệ chủ tớ:
- Bộ xử lý chính sẽ lập lịch cho các bộ xử lý khác
• VD: IBM System/360
Hệ thống song song


![os-lec19-ch01 trang 63](../assets/os-lec19-ch01/p0063.webp)


## Trang 64 — 4.2 Phân loại
<a id="p64"></a>

4.2 Phân loại
• Mỗi bộ xử lý có bộ nhớ cục bộ riêng, và trao đổi với nhau thông qua các đường truyền thông
• Các VXL thường khác nhau về kích thước và chức năng (Máy cá nhân, máy trạm, máy mini,..)
Hệ thống phân tán


![os-lec19-ch01 trang 64](../assets/os-lec19-ch01/p0064.webp)


## Trang 65 — 4.2 Phân loại
<a id="p65"></a>

4.2 Phân loại
• Hệ thống phân tán được sử dụng để
• Chia xẻ tài nguyên : cung cấp cơ chế để chia xẻ tập tin, in ấn tại 1 vị trí xa...
• Tăng tốc độ tính toán: 1 thao tác tính toán được chia làm nhiều phần nhỏ được thực hiện cùng lúc trên nhiều vị trí khác nhau.
• An toàn: 1 vị trí trong hệ thống bị hỏng, các vị trí khác vẫn tiếp tục làm việc
Hệ thống phân tán


![os-lec19-ch01 trang 65](../assets/os-lec19-ch01/p0065.webp)


## Trang 66 — 4.2 Phân loại
<a id="p66"></a>

4.2 Phân loại
• Được sử dụng chủ yếu trong lĩnh vực
điều khiển.
• Giải quyết bài toán không muộn hơn 1
thời điểm nào đó
• Mỗi bài toán có 1 hạn định (deadline)
• Hệ thống phải cho kết quả chính xác
trong khoảng thời gian xác định
• HĐH này đòi hỏi sự phối hợp cao giữa
phần mềm và phần cứng.
• Ví dụ: VxWorks, RTLinux
Hệ thống xử lý thời gian thực


![os-lec19-ch01 trang 66](../assets/os-lec19-ch01/p0066.webp)


## Trang 67 — Cấu trúc Hệ điều hành •Các thành phần của hệ thống •Dịch vụ Hệ điều hành
<a id="p67"></a>

Cấu trúc Hệ điều hành
•Các thành phần của hệ thống
•Dịch vụ Hệ điều hành
•Lời gọi hệ thống
•Các cấu trúc hệ thống


![os-lec19-ch01 trang 67](../assets/os-lec19-ch01/p0067.webp)


## Trang 68 — •Quản lý tiến trình •Quản lý bộ nhớ chính
<a id="p68"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Cấu trúc Hệ điều hành
5.1 Các thành phần của hệ thống
•Quản lý tiến trình
•Quản lý bộ nhớ chính
•Quản lý hệ thống vào ra
•Quản lý file
•Quản lý bộ nhớ lưu trữ
•Hệ thống trao đổi dữ liệu (mạng)
•Hệ thống bảo vệ
•Giao diện người dùng


![os-lec19-ch01 trang 68](../assets/os-lec19-ch01/p0068.webp)


## Trang 69 — Quản lý tiến trình •Tiến trình (TT): Chương trình đang thực hiện
<a id="p69"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.1 Các thành phần của hệ thống
• Tiến trình (TT): Chương trình đang thực hiện
• TT sử dụng tài nguyên của hệ thống để hoàn thành công việc
•Tài nguyên được cấp khi TT được khởi tạo hay khi đang thi hành
•TT kết thúc, tài nguyên được trả về
• Hệ thống có thể tồn tại nhiều TT tại 1 thời điểm
•TT hệ thống
•TT người sử dụng
Quản lý tiến trình


![os-lec19-ch01 trang 69](../assets/os-lec19-ch01/p0069.webp)


## Trang 70 — Quản lý tiến trình •Nhiệm vụ của HĐH trong việc quản lý TT
<a id="p70"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.1 Các thành phần của hệ thống
• Nhiệm vụ của HĐH trong việc quản lý TT
•Tạo và hủy các TT của người sử dụng và của hệ thống
•Ngưng và thực hiện lại 1 TT
•Cung cấp cơ chế đồng bộ TT
•Cung cấp cách truyền thông tin giữa các TT
•Cung cấp cơ chế kiểm soát bế tắc giữa các TT
Quản lý tiến trình


![os-lec19-ch01 trang 70](../assets/os-lec19-ch01/p0070.webp)


## Trang 71 — •Mỗi phần tử có địa chỉ.
<a id="p71"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.1 Các thành phần của hệ thống
• Bộ nhớ chính là 1 mảng kiểu byte (word).
•Mỗi phần tử có địa chỉ.
•Đó là nơi lưu dữ liệu được CPU truy xuất
• 1 chương trình (CT) muốn thi hành trước hết phải được ánh xạ thành địa chỉ tuyệt đối và nạp vào bộ nhớ chính.
• CT thi hành, hệ thống truy xuất các chỉ thị và dữ liệu trong bộ nhớ chính.
• Để tối ưu hóa quá trình hoạt động của CPU và tốc độ của máy tính, một số TT được lưu giữ trong bộ nhớ
Quản lý bộ nhớ chính


![os-lec19-ch01 trang 71](../assets/os-lec19-ch01/p0071.webp)


## Trang 72 — • Vai trò của HĐH trong việc quản lý bộ nhớ chính
<a id="p72"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.1 Các thành phần của hệ thống
• Vai trò của HĐH trong việc quản lý bộ nhớ chính
•Lưu giữ thông tin về các vị trí trong bộ nhớ đã được sử dụng và ai sử dụng
•Quyết định TT nào được nạp vào bộ nhớ chính, khi bộ nhớ đã có thể dùng được
•Cấp phát và thu hồi bộ nhớ khi cần thiết
Quản lý bộ nhớ chính


![os-lec19-ch01 trang 72](../assets/os-lec19-ch01/p0072.webp)


## Trang 73 — Quản lý hệ thống vào ra •Mục đích: che dấu những đặc thù của các thiết bị phần
<a id="p73"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.1 Các thành phần của hệ thống
• Mục đích: che dấu những đặc thù của các thiết bị phần cứng đối với người sử dụng
•=> làm cho người sử dụng dễ thao tác hơn
• Quản lý hệ thống vào ra bao gồm
•Thành phần quản lý bộ nhớ gồm buffering, caching, spooling
•Giao tiếp điều khiển thiết bị (device drivers) tổng quát.
•Bộ điều khiển cho các thiết bị phần cứng đặc biệt.
•Chỉ có device driver mới hiểu đến cấu trúc đặc thù của thiết bị mà nó mô tả.
Quản lý hệ thống vào ra


![os-lec19-ch01 trang 73](../assets/os-lec19-ch01/p0073.webp)


## Trang 74 — Quản lý file •Máy tính có thể lưu trữ thông tin trên nhiều loại thiết bị lưu trữ khác nhau
<a id="p74"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.1 Các thành phần của hệ thống
• Máy tính có thể lưu trữ thông tin trên nhiều loại thiết bị lưu trữ khác nhau
• File (Tập tin): đơn vị lưu trữ cơ bản nhất
• Nhiệm vụ của quản lý file
•Tạo/ xoá một tập tin/ thư mục.
• Hỗ trợ các thao tác trên file và thư mục
•Ánh xạ file trên hệ thống lưu trữ phụ.
•Backup hệ thống file trên các thiết bị lưu trữ.
Quản lý file


![os-lec19-ch01 trang 74](../assets/os-lec19-ch01/p0074.webp)


## Trang 75 — Quản lý bộ nhớ lưu trữ •CT được lưu trữ trên bộ nhớ phụ (đĩa từ) cho tới khi nó được nạp vào trong bộ nhớ chính và thực hiện sử dụng đĩa
<a id="p75"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.1 Các thành phần của hệ thống
• CT được lưu trữ trên bộ nhớ phụ (đĩa từ) cho tới khi nó được nạp vào trong bộ nhớ chính và thực hiện sử dụng đĩa để chứa dữ liệu và kết quả xử lý
• Có thể sử dụng đĩa để chứa dữ liệu và kết quả xử lý tạm thời -> bộ nhớ ảo
• Vai trò của HĐH trong việc quản lý đĩa
•Quản lý vùng trống trên đĩa
•Cung cấp vùng lưu trữ theo yêu cầu
•Lập lịch cho truy nhập đĩa hiệu quả
Quản lý bộ nhớ lưu trữ


![os-lec19-ch01 trang 75](../assets/os-lec19-ch01/p0075.webp)


## Trang 76 — Hệ thống trao đổi dữ liệu (Hệ thống phân tán) •Hệ thống phân tán gồm tập các VXL (có thể không đồng nhất) không có đồng hồ và bộ nhớ chung. Mỗi VXL có bộ
<a id="p76"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.1 Các thành phần của hệ thống
• Hệ thống phân tán gồm tập các VXL (có thể không đồng nhất) không có đồng hồ và bộ nhớ chung. Mỗi VXL có bộ nhớ cục bộ riêng
• Các VXL liên kết qua hệ thống mạng truyền thông
• Truyền thông được thực hiện nhờ các giao thức (FTP,
HTTP...)
• Hệ phân tán cho phép người sử dụng truy nhập tới các tài nguyên khác nhau
• Truy nhập tới tài nguyên dùng chung cho phép
•Tăng tốc độ tính toán
•Tăng khả năng sẵn sàng của dữ liệu
•Tăng độ tin cậy của hệ thống
Hệ thống trao đổi dữ liệu (Hệ thống phân tán)


![os-lec19-ch01 trang 76](../assets/os-lec19-ch01/p0076.webp)


## Trang 77 — • Hệ thống nhiều người dùng đồng thời ⇒ Các TT phải được bảo vệ từ các sự hoạt động của TT khác
<a id="p77"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.1 Các thành phần của hệ thống
• Hệ thống nhiều người dùng đồng thời ⇒ Các TT phải được bảo vệ từ các sự hoạt động của TT khác
• Bảo vệ là cơ chế kiểm soát truy nhập của chương trình,
TT hay người dùng tới hệ thống hoặc các tài nguyên người dùng
• Cơ chế bảo vệ đòi hỏi
•Phân biệt giữa sử dụng hợp pháp và không hợp pháp
•Xác lập các kiểm soát được áp đặt
•Cung cấp phương tiện ép buộc
Bảo vệ hệ thống


![os-lec19-ch01 trang 77](../assets/os-lec19-ch01/p0077.webp)


## Trang 78 — Giao diện người dùng
<a id="p78"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.1 Các thành phần của hệ thống
Giao diện người dùng


![os-lec19-ch01 trang 78](../assets/os-lec19-ch01/p0078.webp)


## Trang 79 — •Thực hiện câu lệnh người dùng. •Các câu lệnh được cung cấp cho HĐH là các câu lệnh điều
<a id="p79"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.1 Các thành phần của hệ thống
• Thực hiện câu lệnh người dùng.
• Các câu lệnh được cung cấp cho HĐH là các câu lệnh điều khiển nhằm
•Tạo và quản lý tiến trình
•Quản lý bộ nhớ chính, bộ nhớ lưu trữ
•Truy nhập hệ thống file
•Bảo vệ
•Hệ thống mạng
•. . .
• Có thể là dòng lệnh (DOS, UNIX) hay thân thiện hơn nhờ dùng giao diện đồ họa (Windows, MacOS)
Giao diện người dùng


![os-lec19-ch01 trang 79](../assets/os-lec19-ch01/p0079.webp)


## Trang 80 — Một số hình thái giao tiếp người máy •Dòng lệnh (Command line)
<a id="p80"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.1 Các thành phần của hệ thống
Một số hình thái giao tiếp người máy
•Dòng lệnh (Command line)
•Đơn giản nhưng có tổ chức
•Không đòi hỏi cấu hình phức tạp
•Việc gắn thông số vào là hết sức đơn giản
•Bảng chọn
•Menu
•Popup
•Menu_popup: 2 phương thức on và onselect
•Biểu tượng
Cửa sổ, icon, desktop
Giao diện người dùng (tiếp)


![os-lec19-ch01 trang 80](../assets/os-lec19-ch01/p0080.webp)


## Trang 81 — •Các thành phần của hệ thống •Dịch vụ Hệ điều hành
<a id="p81"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Cấu trúc Hệ điều hành
•Các thành phần của hệ thống
•Dịch vụ Hệ điều hành
•Lời gọi hệ thống
•Các cấu trúc hệ thống


![os-lec19-ch01 trang 81](../assets/os-lec19-ch01/p0081.webp)


## Trang 82 — • Thi hành chương trình
<a id="p82"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.2 Dịch vụ Hệ điều hành
• Thi hành chương trình
• Thao tác nhập xuất
• Thao tác trên hệ thống tập tin
• Truyền thông
• Phát hiện lỗi
Dịch vụ chính yếu


![os-lec19-ch01 trang 82](../assets/os-lec19-ch01/p0082.webp)


## Trang 83 — • Thi hành chương trình : nạp chương trình vào bộ nhớ và thi hành.
<a id="p83"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.2 Dịch vụ Hệ điều hành
• Thi hành chương trình : nạp chương trình vào bộ nhớ và thi hành.
•Chấm dứt thi hành theo cách thông thường hay bất thường (lỗi)
• Thao tác nhập xuất : Để tăng tính hiệu quả, chương trình không truy xuất trực tiếp các thiết bị vào/ra.
•HĐH phải cung cấp phương tiện để thực hiện vào ra.
• Thao tác trên hệ thống tập tin : Chương trình có khả năng đọc, viết, tạo, xóa file
Dịch vụ chính yếu


![os-lec19-ch01 trang 83](../assets/os-lec19-ch01/p0083.webp)


## Trang 84 — •Truyền thông: Trao đổi thông tin giữa các TT đang thực thi trên cùng 1 máy hoặc trên các máy trong
<a id="p84"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.2 Dịch vụ Hệ điều hành
• Truyền thông: Trao đổi thông tin giữa các TT đang thực thi trên cùng 1 máy hoặc trên các máy trong mạng.
•Thực hiện nhờ chia sẻ bộ nhớ hoặc bằng kỹ thuật chuyển thông điệp.
• Phát hiện lỗi: Đảm bảo việc thực hiện được chính xác bởi chỉ ra lỗi tại CPU, bộ nhớ, trong thiết bị vào ra hay trong các chương trình.
•Mỗi dạng lỗi, HĐH sẽ có cách giải quyết tương ứng.
Dịch vụ chính yếu (tiếp)


![os-lec19-ch01 trang 84](../assets/os-lec19-ch01/p0084.webp)


## Trang 85 — Không nhằm trợ giúp người dùng mà dùng để vận hành hệ thống hiệu quả
<a id="p85"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.2 Dịch vụ Hệ điều hành
Không nhằm trợ giúp người dùng mà dùng để vận hành hệ thống hiệu quả
• Cung cấp tài nguyên Phân phối tài nguyên cho nhiều người dùng hoặc nhiều công việc thực hiện trong cùng thời điểm
• Thống kê báo cáo Lưu giữ thông tin về loại và số lượng tài nguyên sử dụng, nhằm sử dụng cho tính toán (giá thành sử dụng), nghiên cứu (cải tiến hệ thống)
• Bảo vệ Đảm bảo mọi truy nhập tới các tài nguyên hệ thống đều được kiểm soát
Dịch vụ phụ trợ


![os-lec19-ch01 trang 85](../assets/os-lec19-ch01/p0085.webp)


## Trang 86 — •Các thành phần của hệ thống •Dịch vụ Hệ điều hành
<a id="p86"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Cấu trúc Hệ điều hành
•Các thành phần của hệ thống
•Dịch vụ Hệ điều hành
•Lời gọi hệ thống
•Các cấu trúc hệ thống


![os-lec19-ch01 trang 86](../assets/os-lec19-ch01/p0086.webp)


## Trang 87 — Cung cấp 1 môi trường giao tiếp giữa tiến trình và HĐH
<a id="p87"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.3 Lời gọi hệ thống
Cung cấp 1 môi trường giao tiếp giữa tiến trình và HĐH
Lời gọi hệ thống


![os-lec19-ch01 trang 87](../assets/os-lec19-ch01/p0087.webp)


## Trang 88 — • Quản lý tiến trình: khởi tạo tiến trình, huỷ tiến trình..
<a id="p88"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.3 Lời gọi hệ thống
• Quản lý tiến trình: khởi tạo tiến trình, huỷ tiến trình..
• Quản lý bộ nhớ: cấp phát và giải phóng bộ nhớ...
• Quản lý file: tạo mới, xoá, đọc và ghi file...
• Quản lý thiết bị vào ra: thực hiện trao đổi vào/ra...
• Trao đổi thông tin với hệ thống: lấy/đặt ngày giờ...
• Truyền thông liên tiến trình
Lời gọi hệ thống


![os-lec19-ch01 trang 88](../assets/os-lec19-ch01/p0088.webp)


## Trang 89 — •Các thành phần của hệ thống •Dịch vụ Hệ điều hành
<a id="p89"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Cấu trúc Hệ điều hành
•Các thành phần của hệ thống
•Dịch vụ Hệ điều hành
•Lời gọi hệ thống
•Các cấu trúc hệ thống


![os-lec19-ch01 trang 89](../assets/os-lec19-ch01/p0089.webp)


## Trang 90 — Cấu trúc MS-DOS (Silberschatz 2002)
<a id="p90"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.4 Các cấu trúc hệ thống
Cấu trúc MS-DOS (Silberschatz 2002)


![os-lec19-ch01 trang 90](../assets/os-lec19-ch01/p0090.webp)


## Trang 91 — Cấu trúc UNIX (Silberschatz 2002)
<a id="p91"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.4 Các cấu trúc hệ thống
Cấu trúc UNIX (Silberschatz 2002)


![os-lec19-ch01 trang 91](../assets/os-lec19-ch01/p0091.webp)


## Trang 92 — Cấu trúc OS/2 (Silberschatz 2002)
<a id="p92"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.4 Các cấu trúc hệ thống
Cấu trúc OS/2 (Silberschatz 2002)


![os-lec19-ch01 trang 92](../assets/os-lec19-ch01/p0092.webp)


## Trang 93 — Máy ảo (Silberschatz 2002)
<a id="p93"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.4 Các cấu trúc hệ thống
Máy ảo (Silberschatz 2002)


![os-lec19-ch01 trang 93](../assets/os-lec19-ch01/p0093.webp)


## Trang 94 — Mô hình Client-Server (Tanenbaum 2001)
<a id="p94"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.4 Các cấu trúc hệ thống
Mô hình Client-Server (Tanenbaum 2001)


![os-lec19-ch01 trang 94](../assets/os-lec19-ch01/p0094.webp)


## Trang 95 — Mô hình Client-Server trong hệ phân tán (Tanenbaum 2001)
<a id="p95"></a>

Chương 1 Tổng quan về Hệ Điều Hành
5. Các khái niệm trong Hệ điều hành
5.4 Các cấu trúc hệ thống
Mô hình Client-Server trong hệ phân tán (Tanenbaum 2001)


![os-lec19-ch01 trang 95](../assets/os-lec19-ch01/p0095.webp)


## Trang 96 — Chương 1 Tổng quan về Hệ Điều Hành
<a id="p96"></a>

①Khái niệm Hệ điều hành
②Lịch sử phát triển Hệ điều hành
③Định nghĩa và phân loại Hệ điều hành
④Các khái niệm trong hệ điều hành
⑤Cấu trúc hệ điều hành
⑥Tính chất cơ bản của Hệ điều hành
⑦Vấn đề xây dựng Hệ điều hành
Chương 1 Tổng quan về Hệ Điều Hành


![os-lec19-ch01 trang 96](../assets/os-lec19-ch01/p0096.webp)


## Trang 97 — Tính chất cơ bản của Hệ điều hành
<a id="p97"></a>

Chương 1 Tổng quan về Hệ Điều Hành
6. Tính chất cơ bản của Hệ điều hành
Tính chất cơ bản của Hệ điều hành
•Độ tin cậy cao
•An toàn
•Hiệu quả
•Tổng quát theo thời gian
•Thuận tiện


![os-lec19-ch01 trang 97](../assets/os-lec19-ch01/p0097.webp)


## Trang 98 — •Mọi hoạt động, thông báo của HĐH phải chuẩn
<a id="p98"></a>

Chương 1 Tổng quan về Hệ Điều Hành
6. Tính chất cơ bản của Hệ điều hành
•Mọi hoạt động, thông báo của HĐH phải chuẩn xác
•Cung cấp thông tin chỉ khi chắc chắn đúng
•Khi gặp lỗi: thông báo và ngừng xử lý hoặc trao quyền quyết định cho người dùng
•Cần có hỗ trợ từ thiết bị
•Ví dụ: C:/>COPY C:/F.TXT A:
Độ tin cậy cao


![os-lec19-ch01 trang 98](../assets/os-lec19-ch01/p0098.webp)


## Trang 99 — •Kiểm tra cú pháp của lệnh copy
<a id="p99"></a>

Chương 1 Tổng quan về Hệ Điều Hành
6. Tính chất cơ bản của Hệ điều hành
•Ví dụ: C:/>COPY C:/F.TXT A:
•Kiểm tra cú pháp của lệnh copy
•Kiểm tra I/O card (động cơ, khả năng truy nhập ổ)
•Kiểm tra sự tồn tại của file F.TXT trên C
•Kiểm tra ổ đĩa A
•Kiểm tra tồn tại file F.TXT trên A Có đủ chỗ trống trên A
•Đĩa bị bảo vệ chống ghi
•Kiểm tra thông tin ghi vào (nếu có yêu cầu)
•....
Độ tin cậy cao


![os-lec19-ch01 trang 99](../assets/os-lec19-ch01/p0099.webp)


## Trang 100 — Tính chất cơ bản của Hệ điều hành
<a id="p100"></a>

Chương 1 Tổng quan về Hệ Điều Hành
6. Tính chất cơ bản của Hệ điều hành
Tính chất cơ bản của Hệ điều hành
•Độ tin cậy cao
•An toàn
•Hiệu quả
•Tổng quát theo thời gian
•Thuận tiện


![os-lec19-ch01 trang 100](../assets/os-lec19-ch01/p0100.webp)


## Trang 101 — •Dữ liệu và chương trình phải được bảo vệ
<a id="p101"></a>

Chương 1 Tổng quan về Hệ Điều Hành
6. Tính chất cơ bản của Hệ điều hành
•Dữ liệu và chương trình phải được bảo vệ
•Không bị thay đổi ngoài ý muốn và trong mọi chế độ làm việc
•Hạn chế truy nhập bất hợp pháp
•Các tài nguyên khác nhau có yêu cầu bảo vệ khác nhau
•Bảo vệ nhiều mức với nhiều công cụ khác nhau
•Quan trọng với HĐH đa nhiệm
An toàn


![os-lec19-ch01 trang 101](../assets/os-lec19-ch01/p0101.webp)


## Trang 102 — Tính chất cơ bản của Hệ điều hành
<a id="p102"></a>

Chương 1 Tổng quan về Hệ Điều Hành
6. Tính chất cơ bản của Hệ điều hành
Tính chất cơ bản của Hệ điều hành
•Độ tin cậy cao
•An toàn
•Hiệu quả
•Tổng quát theo thời gian
•Thuận tiện


![os-lec19-ch01 trang 102](../assets/os-lec19-ch01/p0102.webp)


## Trang 103 — Hiệu quả
<a id="p103"></a>

Chương 1 Tổng quan về Hệ Điều Hành
6. Tính chất cơ bản của Hệ điều hành
•Các tài nguyên phải được khai thác triệt để;
•Tài nguyên hạn chế vẫn giải quyết được những yêu cầu phức tạp.
•Hệ thống cần phải duy trì được tính đồng bộ;
•Các thiết bị tốc độ chậm không ảnh hưởng tới hoạt động của toàn hệ thống
Hiệu quả


![os-lec19-ch01 trang 103](../assets/os-lec19-ch01/p0103.webp)


## Trang 104 — Tính chất cơ bản của Hệ điều hành
<a id="p104"></a>

Chương 1 Tổng quan về Hệ Điều Hành
6. Tính chất cơ bản của Hệ điều hành
Tính chất cơ bản của Hệ điều hành
•Độ tin cậy cao
•An toàn
•Hiệu quả
•Tổng quát theo thời gian
•Thuận tiện


![os-lec19-ch01 trang 104](../assets/os-lec19-ch01/p0104.webp)


## Trang 105 — •Các thao tác, thông báo không được thay đổi
<a id="p105"></a>

Chương 1 Tổng quan về Hệ Điều Hành
6. Tính chất cơ bản của Hệ điều hành
•Hệ thống phải có tính kế thừa.
•Các thao tác, thông báo không được thay đổi
•Nếu thay đổi: thông báo và hướng dẫn cụ thể
(chkdsk/scandisk)
•Đảm bảo tính kế thừa duy trì và phát triển người sử dụng
•Hệ thống cần phải có khả năng thích nghi với những thay đổi có thể xảy ra
• Ví dụ: Vấn đề Y2K; FAT 12/16/32
Tổng quát theo thời gian


![os-lec19-ch01 trang 105](../assets/os-lec19-ch01/p0105.webp)


## Trang 106 — Tính chất cơ bản của Hệ điều hành
<a id="p106"></a>

Chương 1 Tổng quan về Hệ Điều Hành
6. Tính chất cơ bản của Hệ điều hành
Tính chất cơ bản của Hệ điều hành
•Độ tin cậy cao
•An toàn
•Hiệu quả
•Tổng quát theo thời gian
•Thuận tiện


![os-lec19-ch01 trang 106](../assets/os-lec19-ch01/p0106.webp)


## Trang 107 — Thuận tiện
<a id="p107"></a>

Chương 1 Tổng quan về Hệ Điều Hành
6. Tính chất cơ bản của Hệ điều hành
•Dễ sử dụng
•Nhiều mức với hiệu quả khác nhau
•Có hệ thống trợ giúp phong phú
Thuận tiện


![os-lec19-ch01 trang 107](../assets/os-lec19-ch01/p0107.webp)


## Trang 108 — Chương 1 Tổng quan về Hệ Điều Hành
<a id="p108"></a>

①Khái niệm Hệ điều hành
②Lịch sử phát triển Hệ điều hành
③Định nghĩa và phân loại Hệ điều hành
④Tính chất cơ bản của Hệ điều hành
⑤Các khái niệm trong hệ điều hành
⑥Cấu trúc hệ điều hành
⑦Vấn đề xây dựng Hệ điều hành
Chương 1 Tổng quan về Hệ Điều Hành


![os-lec19-ch01 trang 108](../assets/os-lec19-ch01/p0108.webp)


## Trang 109 — •Nguyên tắc modul
<a id="p109"></a>

Chương 1 Tổng quan về Hệ Điều Hành
7. Vấn đề xây dựng hệ điều hành
Nguyên tắc xây dựng hệ điều hành
•Nguyên tắc modul
•Nguyên tắc tương đối trong định vị
•Nguyên tắc macroprocessor
•Nguyên tắc khởi tạo trong cài đặt
•Nguyên tắc lặp chức năng
•Nguyên tắc giá trị chuẩn
•Nguyên tắc bảo vệ nhiều mức


![os-lec19-ch01 trang 109](../assets/os-lec19-ch01/p0109.webp)


## Trang 110 — Chương 1 Tổng quan về Hệ Điều Hành
<a id="p110"></a>

Tóm Lược
①Khái niệm Hệ điều hành
• Cấu trúc phân lớp của hệ thống
• Chức năng Hệ điều hành
②Lịch sử phát triển Hệ điều hành
• Lịch sử phát triển của máy tính điện tử
• Lịch sử phát triển Hệ điều hành
③Định nghĩa và phân loại Hệ điều hành
• Định nghĩa
• Phân loại Hệ điều hành
④Tính chất cơ bản của Hệ điều hành
• Độ tin cậy cao
• An toàn
• Hiệu quả
• Tổng quát theo thời gian
• Thuận tiện
Chương 1 Tổng quan về Hệ Điều Hành
⑤ Các khái niệm trong hệ
điều hành
• Tiến trình và luồng
• Tài nguyên hệ thống
• Bộ xử lý lệnh (Shell)
• Lời gọi hệ thống (System
calls)
⑥ Cấu trúc hệ điều hành
• Những thành phần của hệ
thống
• Dịch vụ Hệ điều Hành
• Lời gọi hệ thống
• Các cấu trúc hệ thống
⑦ Vấn đề xây dựng Hệ điều
hành


![os-lec19-ch01 trang 110](../assets/os-lec19-ch01/p0110.webp)


## Trang 111
<a id="p111"></a>


![os-lec19-ch01 trang 111](../assets/os-lec19-ch01/p0111.webp)
