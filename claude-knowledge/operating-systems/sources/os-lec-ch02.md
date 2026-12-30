# IT3070-Two.pdf

- doc_id: `os-lec-ch02`
- nguồn: `operating-systems/lectures/IT3070-Two.pdf`
- loại: slides
- số trang: 158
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
1 / 103


![os-lec-ch02 trang 1](../assets/os-lec-ch02/p0001.webp)


## Trang 2 — Chương 2: Quản lý tiến trình
<a id="p2"></a>

Chương 2: Quản lý tiến trình
Chương 2 Quản lý tiến trình
2 / 103


![os-lec-ch02 trang 2](../assets/os-lec-ch02/p0002.webp)


## Trang 3 — Giới thiệu Khi chương trình đang thực hiện
<a id="p3"></a>

Chương 2: Quản lý tiến trình
Giới thiệu
Khi chương trình đang thực hiện
Được cung cấp tài nguyên (CPU, bộ nhớ, thiết bị vào/ra. . .) để hoàn thành công việc
Tài nguyên được cấp khi bắt đầu chương trình hay trong khi chương trình đang thực hiện
Gọi là tiến trình (process)
Hệ thống bao gồm tập các tiến trình thực hiện đồng thời
Tiến trình hệ điều hành Thực hiện mã lệnh hệ thống
Tiến trình người dùng Thực hiện mã lệnh người dùng
Tiến trình có thể chứa một hoặc nhiều luồng điều khiển
Trách nhiệm của Hệ điều hành: Đảm bảo họat động của tiến trình và luồng
Tạo/xóa tiến trình (người dùng, hệ thống)
Điều phối tiến trình
Cung cấp cơ chế đồng bộ, truyền thông và ngăn ngừa tình trạng bế tắc giữa các tiến trình
3 / 103


![os-lec-ch02 trang 3](../assets/os-lec-ch02/p0003.webp)


## Trang 4 — Nội dung chính Tiến trình
<a id="p4"></a>

Chương 2: Quản lý tiến trình
Nội dung chính
1 Tiến trình
2 Luồng (Thread)
3 Điều phối CPU
4 / 103


![os-lec-ch02 trang 4](../assets/os-lec-ch02/p0004.webp)


## Trang 5 — Nội dung chính Tiến trình
<a id="p5"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
Nội dung chính
1 Tiến trình
2 Luồng (Thread)
3 Điều phối CPU
5 / 103


![os-lec-ch02 trang 5](../assets/os-lec-ch02/p0005.webp)


## Trang 6 — Tiến trình Khái niệm tiến trình
<a id="p6"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.1 Khái niệm tiến trình
1 Tiến trình
Khái niệm tiến trình
Điều phối tiến trình (Process Scheduling)
Thao tác trên tiến trình
Hợp tác tiến trình
Truyền thông liên tiến trình
6 / 103


![os-lec-ch02 trang 6](../assets/os-lec-ch02/p0006.webp)


## Trang 7–10 — Tiến trình Trạng thái hệthống Thực hiện chương trình ⇒Trạng thái hệthống thay đổi
<a id="p10"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.1 Khái niệm tiến trình
Tiến trình
Trạng thái hệ thống
Vi xử lý: Giá trị các thanh ghi
Bộ nhớ: Nội dung các ô nhớ
Thiết bị ngoại vi: Trạng thái thiết bị
Thực hiện chương trình ⇒Trạng thái hệ thống thay đổi
Thay đổi rời rạc, theo từng câu lệnh được thực hiện q0 q1 q2 qn
. . .
Tiến trình là một dãy thay đổi trạng thái của hệ thống
Chuyển từ trạng thái này sang trạng thái khác được thực hiện theo yêu cầu nằm trong chương trình của người sử dụng
Xuất phát từ một trạng thái ban đầu
§
¦
¤
¥
Tiến trình là quá trình thực hiện chương trình
7 / 103


![os-lec-ch02 trang 10](../assets/os-lec-ch02/p0010.webp)


## Trang 11–14 — Tiến trình >< chương trình Chương trình: thực thể thụ động (nội dung file trên đĩa)
<a id="p14"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.1 Khái niệm tiến trình
Tiến trình >< chương trình
Chương trình: thực thể thụ động (nội dung file trên đĩa)
Mã chương trình: Lệnh máy (CD2190EA...)
Dữ liệu: Biến được lưu trữ và sử dụng trong bộ nhớ
Biến toàn cục
Biến được cung cấp động (malloc, new,..)
Biến stack (tham số hàm, biến cục bộ )
Thư viện liên kết động (DLL)
Không được dịch & liên kết cùng với chương trình
Khi chương trình đang thực hiện, tài nguyên tối thiểu cần có
Bộ nhớ cho mã chương trình và dữ liệu
Các thanh ghi của VXL phục vụ cho quá trình thực hiện
Tiến trình: thực thể chủ động (bộ đếm lệnh, tập tài nguyên)
Một chương trình có thể
Chỉ là một phần của trạng thái tiến trình
Một chương trình, nhiều tiến trình( bộ dữ liệu khác nhau) gcc hello.c ∥ gcc baitap.c
Gọi tới nhiều tiến trình
8 / 103


![os-lec-ch02 trang 14](../assets/os-lec-ch02/p0014.webp)


## Trang 15 — Dịch và thực hiên một chương trình
<a id="p15"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.1 Khái niệm tiến trình
Dịch và thực hiên một chương trình
9 / 103


![os-lec-ch02 trang 15](../assets/os-lec-ch02/p0015.webp)


## Trang 16–21 — Thực hiện một chương trình Hệ điều hành tạo một tiến trình và phân phối vùng nhớ cho nó Bộ thực hiện (loader/exec)
<a id="p21"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.1 Khái niệm tiến trình
Thực hiện một chương trình
Hệ điều hành tạo một tiến trình và phân phối vùng nhớ cho nó
Bộ thực hiện (loader/exec)
Đọc và dịch (interprets) file thực thi (header file)
Thiết lập không gian địa chỉ cho tiến trình để chứa mã lệnh và dữ liệu từ file thực thi
Đặt các tham số dòng lệnh, biến môi trường (argc, argv, envp) vào stack
Thiết lập các thanh ghi của VXL tới các giá trị thích hợp và gọi hàm "_start()" (hàm của hệ điều hành)
Chương trình bắt đầu thực hiện tại "_start()". Hàm này gọi tới hàm main()(hàm của chương trình)
⇒"Tiến trình" đang thực hiện, không còn đề cập đến
"chương trình" nữa
Khi hàm main() kết thúc, OS gọi tới hàm "_exit()" để hủy bỏ tiến trình và thu hồi tài nguyên
Tiến trình là chương trình đang thực hiện
10 / 103


![os-lec-ch02 trang 21](../assets/os-lec-ch02/p0021.webp)


## Trang 22 — Khi thực hiện, tiến trình thay đổi trạng thái
<a id="p22"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.1 Khái niệm tiến trình
Trạng thái tiến trình
Khi thực hiện, tiến trình thay đổi trạng thái
Khởi tạo (New) Tiến trình đang được khởi tạo
Sẵn sàng (Ready) Tiến trình đang đợi sử dụng processor vật lý
Thực hiện (Running) Các câu lệnh của tiến trình đang được thực hiện
Chờ đợi (Waiting) Tiến trình đang chờ đợi một sự kiện nào đó xuất hiện (sự hoàn thành thao tác vào/ra)
Kết thúc (Terminated) Tiến trình thực hiện xong
Trạng thái của tiến trình là một phần trong hoạt động của tiến trình
11 / 103


![os-lec-ch02 trang 22](../assets/os-lec-ch02/p0022.webp)


## Trang 23–24 — Lưu đồ thay đổi trạng thái tiến trình (Silberschatz 2002)
<a id="p24"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.1 Khái niệm tiến trình
Lưu đồ thay đổi trạng thái tiến trình (Silberschatz 2002)
Hệ thống có một processor
Có duy nhất một tiến trình ở trạng thái thực hiện
Có thể có nhiều tiến trình ở trạng thái chờ đợi hoặc sẵn sàng
12 / 103


![os-lec-ch02 trang 24](../assets/os-lec-ch02/p0024.webp)


## Trang 25 — Khối điều khiển tiến trình (PCB: Process Control Block) Mỗi tiến trình được thểhiện trong hệthống bởi một khối điều khiển tiến trình PCB: cấu trúc thông tin cho
<a id="p25"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.1 Khái niệm tiến trình
Khối điều khiển tiến trình (PCB: Process Control Block)
Mỗi tiến trình được thể hiện trong hệ thống bởi một khối điều khiển tiến trình
PCB: cấu trúc thông tin cho phép xác định duy nhất một tt
Trạng thái tiến trình
Bộ đếm lệnh
Các thanh ghi của CPU
Thông tin dùng để điều phối tiến trình
Thông tin quản lý bộ nhớ
Thông tin tài nguyên có thể sử dụng
Thông tin thống kê
. . .
Con trỏ tới một PCB khác
13 / 103


![os-lec-ch02 trang 25](../assets/os-lec-ch02/p0025.webp)


## Trang 26–27 — Danh sách tiến trình tail head
<a id="p27"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.1 Khái niệm tiến trình
Danh sách tiến trình
head
tail
14 / 103


![os-lec-ch02 trang 27](../assets/os-lec-ch02/p0027.webp)


## Trang 28–29 — Tiến trình đơn luồng và tiến trình đa luồng Tiến trình đơn luồng : Là tiến trình chỉ có một luồng thực thi
<a id="p29"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.1 Khái niệm tiến trình
Tiến trình đơn luồng và tiến trình đa luồng
Tiến trình đơn luồng : Là tiến trình chỉ có một luồng thực thi
Có một luồng câu lệnh thực thi
⇒ Cho phép thực hiện chỉ một nhiệm vụ tại một thời điểm
Tiến trình đa luồng : Là tiến trình có nhiều luồng thực thi
Có nhiều luồng câu lệnh thực thi
⇒ Cho phép thực hiện nhiều hơn một nhiệm vụ tại một thời điểm
15 / 103


![os-lec-ch02 trang 29](../assets/os-lec-ch02/p0029.webp)


## Trang 30 — Tiến trình Khái niệm tiến trình
<a id="p30"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.2 Điều phối tiến trình
1 Tiến trình
Khái niệm tiến trình
Điều phối tiến trình (Process Scheduling)
Thao tác trên tiến trình
Hợp tác tiến trình
Truyền thông liên tiến trình
16 / 103


![os-lec-ch02 trang 30](../assets/os-lec-ch02/p0030.webp)


## Trang 31 — Mục đích Sử dụng tối đa thời gian của CPU ⇒ Cần có nhiều tiến trình trong hệ thống
<a id="p31"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.2 Điều phối tiến trình
Giới thiệu
Mục đích Sử dụng tối đa thời gian của CPU
⇒ Cần có nhiều tiến trình trong hệ thống
Vấn đề Luân chuyển CPU giữa các tiến trình
⇒ Phải có hàng đợi cho các tiến trình
Hệ thống một processor
⇒ Một tiến trình thực hiện
⇒ Các tiến trình khác phải đợi tới khi CPU tự do
17 / 103


![os-lec-ch02 trang 31](../assets/os-lec-ch02/p0031.webp)


## Trang 32 — Các hàng đợi tiến trình I Hệ thống có nhiều hàng đợi dành cho tiến trình
<a id="p32"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.2 Điều phối tiến trình
Các hàng đợi tiến trình I
Hệ thống có nhiều hàng đợi dành cho tiến trình
Job-queue Tập các tiến trình trong hệ thống
Ready-Queue Tập các tiến trình tồn tại trong bộ nhớ, đang sẵn sàng và chờ đợi để được thực hiện
Device queues Tập các tiến trình đang chờ đợi một thiết bị vào ra. Phân biệt hàng đợi cho từng thiết bị
18 / 103


![os-lec-ch02 trang 32](../assets/os-lec-ch02/p0032.webp)


## Trang 33 — Các hàng đợi tiến trình II Các tiến trình di chuyển giữa hàng đợi khác nhau
<a id="p33"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.2 Điều phối tiến trình
Các hàng đợi tiến trình II
Các tiến trình di chuyển giữa hàng đợi khác nhau
Tiến trình mới tạo, được đặt trong hàng đợi sẵn sàng, và đợi cho tới khi được lựa chọn để thực hiện
19 / 103


![os-lec-ch02 trang 33](../assets/os-lec-ch02/p0033.webp)


## Trang 34 — Các hàng đợi tiến trình III
<a id="p34"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.2 Điều phối tiến trình
Các hàng đợi tiến trình III
Tiến trình đã được chọn và đang thực hiên
1 Đưa ra một yêu cầu vào ra: đợi trong một hàng đợi thiết bị
2 Tạo một tiến trình con và đợi tiến trình con kết thúc
3 Hết thời gian sử dụng CPU, phải quay lại hàng đợi sẵn sàng
Trường hợp (1&2) sau khi sự kiện chờ đợi hoàn thành,
Tiến trình sẽ chuyển từ trạng thái đợi sang trạng thái sẵn sàng
Tiến trình quay lại hàng đợi sẵn sàng
Tiến trình tiếp tục chu kỳ (sẵn sàng, thực hiện, chờ đợi) cho tới khi kết thúc
Xóa khỏi tất cả các hàng đợi
PCB và tài nguyên đã cấp được giải phóng
20 / 103


![os-lec-ch02 trang 34](../assets/os-lec-ch02/p0034.webp)


## Trang 35 — Bộ điều phối (Scheduler)
<a id="p35"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.2 Điều phối tiến trình
Bộ điều phối (Scheduler)
Lựa chọn tiến trình trong các hàng đợi
Điều phối công việc (Job scheduler; Long-term scheduler)
Điều phối CPU (CPU scheduler; Short-term scheduler)
21 / 103


![os-lec-ch02 trang 35](../assets/os-lec-ch02/p0035.webp)


## Trang 36 — Điều phối công việc Chọn các tiến trình từhàng đợi tiến trình được lưu trong các vùng đệm (đĩa từ) và đưa vào bộnhớđểthực hiện Thực hiện không thường xuyên (đơn
<a id="p36"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.2 Điều phối tiến trình
Điều phối công việc
Chọn các tiến trình từ hàng đợi tiến trình được lưu trong các vùng đệm (đĩa từ) và đưa vào bộ nhớ để thực hiện
Thực hiện không thường xuyên (đơn vị giây/phút)
Điều khiển mức độ đa chương trình (số t/trình trong bộ nhớ )
Khi mức độ đa chương trình ổn định, điều phối công việc được gọi chỉ khi có tiến trình rời khỏi hệ thống
Vấn đề lựa chọn công việc
Tiến trình thiên về vào/ra: sử dụng ít thời gian CPU
Tiến trình thiên về tính toán: sử dụng nhiều thời gian CPU
Cần lựa chọn lẫn cả 2 loại tiến tình
⇒ tt vào ra: hàng đợi sẵn sàng rỗng, lãng phí CPU
⇒ tt tính toán: hàng đợi thiết bị rỗng, lãng phí thiết bị
22 / 103


![os-lec-ch02 trang 36](../assets/os-lec-ch02/p0036.webp)


## Trang 37 — Điều phối CPU Lựa chọn một tiến trình từ hàng đợi các tiến trình đang sẵn sàng thực hiện và phân phối CPU cho nó Được thực hiện thường xuyên (VD: 100ms/lần)
<a id="p37"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.2 Điều phối tiến trình
Điều phối CPU
Lựa chọn một tiến trình từ hàng đợi các tiến trình đang sẵn sàng thực hiện và phân phối CPU cho nó
Được thực hiện thường xuyên (VD: 100ms/lần)
Tiến trình thực hiện vài ms rồi thực hiện vào ra
Lựa chọn tiến trình mới, đang sẵn sàng
Phải thực hiện nhanh
10ms để quyết định ⇒10/(110)=9% thời gian CPU lãng phí
Vấn đề luân chuyển CPU từ tiến trình này tới tiến trình khác
Phải lưu trạng thái của tiến trình cũ (PCB) và khôi phục trạng thái cho tiến trình mới
Thời gian luân chuyển là lãng phí
Có thể được hỗ trợ bởi phần cứng
Vấn đề lựa chọn tiến trình (điều phối CPU)
23 / 103


![os-lec-ch02 trang 37](../assets/os-lec-ch02/p0037.webp)


## Trang 38 — Swapping tiến trình (Medium-term scheduler)
<a id="p38"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.2 Điều phối tiến trình
Swapping tiến trình (Medium-term scheduler)
Nhiệm vụ
Đưa t/trình ra khỏi bộ nhớ (làm giảm mức độ đa chương trình)
Sau đó đưa tiến trình quay trở lại (có thể ở vị trí khác) và tiếp tục thực hiện
Mục đích: Giải phóng vùng nhớ, tạo vùng nhớ tự do rộng hơn
24 / 103


![os-lec-ch02 trang 38](../assets/os-lec-ch02/p0038.webp)


## Trang 39 — Chuyển ngữcảnh (context switch) Chuyển CPU từtiến trình này sang tiến trình khác (hoán đổi tiến trình thực hiện) Thực hiện khi xuất hiện tín hiệu ngắt (ngắt thờ
<a id="p39"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.2 Điều phối tiến trình
Chuyển ngữ cảnh (context switch)
Chuyển CPU từ tiến trình này sang tiến trình khác (hoán đổi tiến trình thực hiện)
Thực hiện khi xuất hiện tín hiệu ngắt (ngắt thời gian) hoặc tiến trình đưa ra lời gọi hệ thống (thực hiện và ra)
Lưu đồ của chuyển CPU giữa các t/trình(Silberschatz 2002)
25 / 103


![os-lec-ch02 trang 39](../assets/os-lec-ch02/p0039.webp)


## Trang 40 — Tiến trình Khái niệm tiến trình
<a id="p40"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.3 Thao tác trên tiến trình
1 Tiến trình
Khái niệm tiến trình
Điều phối tiến trình (Process Scheduling)
Thao tác trên tiến trình
Hợp tác tiến trình
Truyền thông liên tiến trình
26 / 103


![os-lec-ch02 trang 40](../assets/os-lec-ch02/p0040.webp)


## Trang 41 — Thao tác trên tiến trình
<a id="p41"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.3 Thao tác trên tiến trình
Thao tác trên tiến trình
Tạo tiến trình
Kết thúc tiến trình
27 / 103


![os-lec-ch02 trang 41](../assets/os-lec-ch02/p0041.webp)


## Trang 42 — Tạo tiến trình Tiến trình có thể tạo nhiều tiến trình mới cùng hoạt động (CreateProcess(), fork())
<a id="p42"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.3 Thao tác trên tiến trình
Tạo tiến trình
Tiến trình có thể tạo nhiều tiến trình mới cùng hoạt động
(CreateProcess(), fork())
Tiến trình tạo: tiến trình cha
Tiến trình được tạo: tiến trình con
Tiến trình con có thể tạo tiến trình con khác ⇒Cây tiến trình
Vấn đề phân phối tài nguyên
Tiến trình con lấy tài nguyên từ hệ điều hành
Tiến trình con lấy tài nguyên từ tiến trình cha
Tất cả các tài nguyên
Một phần tài nguyên của tiến trình cha (ngăn ngừa việc tạo quá nhiều tiến trình con)
Vấn đề thực hiện
Tiến trình cha tiếp tục thực hiện đồng thời với tiến trình con
Tiến trình cha đợi tiến trình con kết thúc
28 / 103


![os-lec-ch02 trang 42](../assets/os-lec-ch02/p0042.webp)


## Trang 43 — Kết thúc tiến trình Hoàn thành câu lệnh cuối và yêu cầu HĐH xóa nó (exit)
<a id="p43"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.3 Thao tác trên tiến trình
Kết thúc tiến trình
Hoàn thành câu lệnh cuối và yêu cầu HĐH xóa nó (exit)
Gửi trả dữ liệu tới tiến trình cha
Các tài nguyên đã cung cấp được trả lại hệ thống
Tiến trình cha có thể kết thúc sự thực hiện của tiến trình con
Tiến trình cha phải biết định danh tiến trình con ⇒ tiến trình con phải gửi định danh cho tiến trình cha khi được khởi tạo
Sử dụng lời gọi hệ thống (abort)
Tiến trình cha kết thúc tiến trình con khi
Tiến trình con sử dụng vượt quá mức tài nguyên được cấp
Nhiệm vụ cung cấp cho tiến trình con không còn cần thiết nữa
Tiến trình cha kết thúc và hệ điều hành không cho phép tiến trình con tồn tại khi tiến trình cha kết thúc
⇒Cascading termination. VD, kết thúc hệ thống
29 / 103


![os-lec-ch02 trang 43](../assets/os-lec-ch02/p0043.webp)


## Trang 44–45 — Một số hàm với tiến trình trong WIN32 API CreateProcess(. . .)
<a id="p45"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.3 Thao tác trên tiến trình
Một số hàm với tiến trình trong WIN32 API
CreateProcess(. . .)
LPCTSTR Tên của chương trình được thực hiện
LPTSTR Tham số dòng lệnh
LPSECURITY_ATTRIBUTES Thuộc tính an ninh t/trình
LPSECURITY_ATTRIBUTES Thuộc tính an ninh luồng
BOOL Cho phép kế thừa các thẻ thiết bị (TRUE/FALSE)
DWORD Cờ tạo tiến trình (VD CREATE_NEW_CONSOLE)
LPVOID Trỏ tới khối môi trường
LPCTSTR Đường dẫn đầy đủ đến chương trình
LPSTARTUPINFO Cấu trúc thông tin cho tiến trình mới
LPPROCESS_INFORMATION Thông tin về tiến trình mới
TerminateProcess(HANDLE hProcess, UINT uExitCode) hProcess Thẻ tiến trình bị kết thúc đóng uExitCode Mã kết thúc tiến trình
30 / 103


![os-lec-ch02 trang 45](../assets/os-lec-ch02/p0045.webp)


## Trang 46 — Một sốhàm với tiến trình trong WIN32 API WaitForSingleObject(HANDLE hHandle, DWORD dwMs) ⇒Đợi đến khi đối tượng được báo hiệu hoặc hết thời gian hHandle Thẻđối 
<a id="p46"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.3 Thao tác trên tiến trình
Một số hàm với tiến trình trong WIN32 API
WaitForSingleObject(HANDLE hHandle, DWORD dwMs)
⇒Đợi đến khi đối tượng được báo hiệu hoặc hết thời gian hHandle Thẻ đối tượng dwMs Thời gian chờ đợi (INFINITE)
Hàm WaitForSingleObject() có thể đợi các đối tượng
Change notification
Event
Process
Semaphore
Thread
. . .
WaitForMultipleObjects(. . .)
DWORD nCount ← Số lượng các đối tượng đợi
HANDLE *lpHandles ← Mảng chứa thẻ các đối tượng
BOOL bWaitAll ← Đợi tất cả các đối tượng (TRUE) hay một đối tượng bất kỳ trong mảng thay đổi trạng thái
DWORD dwMilliseconds ← Thời gian đợi
31 / 103


![os-lec-ch02 trang 46](../assets/os-lec-ch02/p0046.webp)


## Trang 47 — Ví dụ
<a id="p47"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.3 Thao tác trên tiến trình
Ví dụ
#include <windows.h>
#include <stdio.h>
int main(){
STARTUPINFO si;
PROCESS_INFORMATION pi;
ZeroMemory(&si, sizeof(si));
si.cb = sizeof(si);
CreateProcess("Child.exe",NULL,NULL,NULL,FALSE,
CREATE_NEW_CONSOLE,NULL,NULL,&si,&pi);
WaitForSingleObject(pi.hProcess,10000);//INFINITE
TerminateProcess(pi.hProcess, 0);
CloseHandle(pi.hProcess);
CloseHandle(pi.hThread);
return 0;
}
32 / 103


![os-lec-ch02 trang 47](../assets/os-lec-ch02/p0047.webp)


## Trang 48 — Project 1: Tiny shell Giới thiệu Mục đích
<a id="p48"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
Project 1: Tiny shell
Giới thiệu
Thiết kế và cài đặt một shell đơn giản (myShell)
Mục đích
Nghiên cứu các API quản lý tiến trình trong Windows
Hiểu cách cài đặt và các thức shell làm việc
Nội dung
Shell nhận lệnh, phân tích và tạo tiến trình con thực hiện foreground mode: Shell phải đợi tiến trình kết thúc background mode: Shell và tiến trình thực hiện song song
Shell chứa các câu lệnh quản lý tiến trình
List: in ra DS tiến trình (process Id, Cmd name, status)
Kill, Stop, Resume.. một background process
Shell hiểu một số lệnh đặc biệt (exit, help, date, time, dir,..) path/addpath : xem và đặt lại biến môi trường
Shell có thể nhận tín hiệu ngắt từ bàn phím để hủy bỏ foreground process đang thực hiện (CRTL+C)
Shell có thể thực hiện được file *.bat
33 / 103


![os-lec-ch02 trang 48](../assets/os-lec-ch02/p0048.webp)


## Trang 49 — Project 1: Tiny shell → Ví dụ
<a id="p49"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
Project 1: Tiny shell → Ví dụ
34 / 103


![os-lec-ch02 trang 49](../assets/os-lec-ch02/p0049.webp)


## Trang 50 — Tiến trình Khái niệm tiến trình
<a id="p50"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.4 Hợp tác tiến trình
1 Tiến trình
Khái niệm tiến trình
Điều phối tiến trình (Process Scheduling)
Thao tác trên tiến trình
Hợp tác tiến trình
Truyền thông liên tiến trình
35 / 103


![os-lec-ch02 trang 50](../assets/os-lec-ch02/p0050.webp)


## Trang 51–52 — Phân loại tiến trình Các tiến trình tuần tự Các tiến trình song song
<a id="p52"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.4 Hợp tác tiến trình
Phân loại tiến trình
Các tiến trình tuần tự
Điểm bắt đầu của tiến trình này nằm sau điểm kết thúc của tiến trình kia
Các tiến trình song song
Điểm bắt đầu của tiến trình này nằm giữa điểm bắt đầu và kết thúc của tiến trình kia
Độc lập: Không ảnh hưởng tới hoặc bị ảnh hưởng bởi tiến trình khác đang thực hiện trong hệ thống
Có hợp tác: Ảnh hưởng tới hoặc chịu ảnh hưởng bởi tiến trình khác đang thực hiện trong hệ thống
Hợp tác tiến trình nhằm
Chia sẻ thông tin
Tăng tốc độ tính toán:
Module hóa
Tiện dụng
Hợp tác tiến trình đòi hỏi cơ chế cho phép
Truyền thông giữa các tiến trình
Đồng bộ hóa hoạt động của các tiến trình
36 / 103


![os-lec-ch02 trang 52](../assets/os-lec-ch02/p0052.webp)


## Trang 53 — Bài toán người sản xuất (producer)-người tiêu thụ(consumer) I
<a id="p53"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.4 Hợp tác tiến trình
Bài toán người sản xuất (producer)-người tiêu thụ(consumer) I
Hệ thống gồm 2 tiến trình
Producer sản xuất ra các sản phẩm
Consumer tiêu thụ các sản phẩm được sản xuất ra
Ứng dụng
Chương trình in (producer) sản xuất ra các ký tự được tiêu thụ bởi bộ điều khiển máy in (consumer)
Trình dịch (producer) sản xuất ra mã hợp ngữ, trình hợp ngữ
(consumer/producer) tiêu thụ mã hợp ngữ rồi sản xuất ra module đối tượng được bộ thực hiện (consumer) tiêu thụ
Producer và Consumer hoạt động đồng thời
37 / 103


![os-lec-ch02 trang 53](../assets/os-lec-ch02/p0053.webp)


## Trang 54 — Bài toán người sản xuất (producer)-người tiêu thụ(consumer) II Sửdụng vùng đệm dùng chung (Buffer) chứa sản phẩm được điền vào bởi producer và được lấy ra bởi c
<a id="p54"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.4 Hợp tác tiến trình
Bài toán người sản xuất (producer)-người tiêu thụ(consumer) II
Sử dụng vùng đệm dùng chung (Buffer) chứa sản phẩm được điền vào bởi producer và được lấy ra bởi consumer
IN Vị trí trống kế tiếp trong vùng đệm;
OUT Vị trí đầy đầu tiên trong vùng đệm.
Counter Số sản phẩm trong vùng đệm
Producer và Consumer phải đồng bộ
Consumer không cố gắng tiêu thụ một sản phẩm chưa được sản xuất
Vùng đệm dung lượng vô hạn
Khi Buffer rỗng, Consumer phải đợi
Producer không phải đợi khi đặt sản phẩm vào buffer
Vùng đệm dung lượng hữu hạn
Khi Buffer rỗng, Consumer phải đợi
Producer phải đợi nếu vùng đệm đầy
38 / 103


![os-lec-ch02 trang 54](../assets/os-lec-ch02/p0054.webp)


## Trang 55 — Bài toán người sản xuất (producer)-người tiêu thụ(consumer) III
<a id="p55"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.4 Hợp tác tiến trình
Bài toán người sản xuất (producer)-người tiêu thụ(consumer) III
Producer
while(1){
/*produce an item in nextProduced*/
while (Counter == BUFFER_SIZE) ; /*do nothing*/
Buffer[IN] = nextProduced;
IN = (IN + 1) % BUFFER_SIZE;
Counter++;
}
Consumer
while(1){
while(Counter == 0) ; /*do nothing*/
nextConsumed = Buffer[OUT];
OUT =(OUT + 1) % BUFFER_SIZE;
Counter--;
/*consume the item in nextConsumed*/
}
39 / 103


![os-lec-ch02 trang 55](../assets/os-lec-ch02/p0055.webp)


## Trang 56 — Tiến trình Khái niệm tiến trình
<a id="p56"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.5 Truyền thông liên tiến trình
1 Tiến trình
Khái niệm tiến trình
Điều phối tiến trình (Process Scheduling)
Thao tác trên tiến trình
Hợp tác tiến trình
Truyền thông liên tiến trình
40 / 103


![os-lec-ch02 trang 56](../assets/os-lec-ch02/p0056.webp)


## Trang 57–58 — Trao đổi giữa các tiến trình Dùng mô hình bộ nhớ phân chia
<a id="p58"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.5 Truyền thông liên tiến trình
Trao đổi giữa các tiến trình
Dùng mô hình bộ nhớ phân chia
Các tiến trình chia sẻ vùng nhớ chính
Mã cài đặt được viết tường minh bởi người lập trình ứng dụng
Ví dụ: Bài toán Producer-Consumer
Dùng mô hình truyền thông liên tiến trình
(Interprocess communication)
Là cơ chế cho phép các tiến trình truyền thông và đồng bộ các hoạt động
Thường được sử dụng trong các hệ phân
tán khi các tiến trình truyền thông nằm trên các máy khác nhau (chat)
Đảm bảo bởi hệ thống truyền thông điệp
41 / 103


![os-lec-ch02 trang 58](../assets/os-lec-ch02/p0058.webp)


## Trang 59–60 — Hệ thống truyền thông điệp Cho phép các tiến trình trao đổi với nhau không qua sử dụng các biến phân chia Yêu cầu 2 thao tác cơ bản
<a id="p60"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.5 Truyền thông liên tiến trình
Hệ thống truyền thông điệp
Cho phép các tiến trình trao đổi với nhau không qua sử dụng các biến phân chia
Yêu cầu 2 thao tác cơ bản
Send (msg) Các msg có kích thước cố định hoặc thay đổi
Cố định : dễ cài đặt mức hệ thống, nhiệm vụ lập trình khó
Thay đổi: cài đặt mức hệ thống phức tạp, lập trình đơn giản
Receive (msg)
Nếu 2 tiến trình P và Q muốn trao đổi, chúng cần
Thiết lập một liên kết truyền thông (vật lý/logic) giữa chúng
Trao đổi các messages nhờ các thao tác send/receive
Các vấn đề cài đặt
Các liên kết được thiết lập như thế nào?
Một liên kết có thể dùng cho nhiều hơn 2 tiến trình?
Bao nhiêu liên kết có thể tồn tại giữa mọi cặp tiến trình?
Kích thước thông báo mà liên kết chấp nhận cố định/thay đổi?
Liên kết một hay hai chiều?
42 / 103


![os-lec-ch02 trang 60](../assets/os-lec-ch02/p0060.webp)


## Trang 61–62 — Truyền thông trực tiếp Các tiến trình phải gọi tên tiến trình nhận/gửi một cách tường minh
<a id="p62"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.5 Truyền thông liên tiến trình
Truyền thông trực tiếp
Các tiến trình phải gọi tên tiến trình nhận/gửi một cách tường minh send (P, message) - gửi một thống báo tới tiến trình P receive(Q, message) - Nhận một thông báo từ tiến trình Q
Tính chất của liên kết truyền thông
Các liên kết được thiết lập tự động
Một liên kết gắn chỉ với cặp tiến trình truyền thông
Chỉ tồn tại một liên kết giữa cặp tiến trình
Liên kết có thể là một chiều, nhưng thường hai chiều
43 / 103


![os-lec-ch02 trang 62](../assets/os-lec-ch02/p0062.webp)


## Trang 63–65 — Truyền thông gián tiếp Các thông điệp được gửi/nhận tới/từcác hòm thư (mailboxes), cổng (ports) Tính chất các liên kết
<a id="p65"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.5 Truyền thông liên tiến trình
Truyền thông gián tiếp
Các thông điệp được gửi/nhận tới/từ các hòm thư
(mailboxes), cổng (ports)
Mỗi hòm thư có định danh duy nhất
Các tiến trình có thể trao đổi nếu chúng dùng chung hòm thư
Tính chất các liên kết
Các liên kết được thiết lập chỉ khi các tiến trình dùng chung hòm thư
Một liên kết có thể được gắn với nhiều tiến trình
Mỗi cặp tiến trình có thể dùng chung nhiều liên kết truyền thông
Liên kết có thể một hay hai chiều
Các thao tác
Tạo hòm thư
Gửi/nhận thông báo qua hòm thư
send(A, msg): Gửi một msg tới hòm thư A receive(A, msg): Nhận một msg từ hòm thư A
Hủy bỏ hòm thư
44 / 103


![os-lec-ch02 trang 65](../assets/os-lec-ch02/p0065.webp)


## Trang 66 — Vấn đềđồng bộhóa Truyền thông điệp có thểphải chờđợi (blocking), hoặc không chờđợi (non blocking) Blocking Truyền thông đồng bộ Non-blocking Truyền thông không 
<a id="p66"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.5 Truyền thông liên tiến trình
Vấn đề đồng bộ hóa
Truyền thông điệp có thể phải chờ đợi (blocking), hoặc không chờ đợi (non blocking)
Blocking Truyền thông đồng bộ
Non-blocking Truyền thông không đồng bộ
Các thủ tục send() và receive() có thể bị chờ đợi hoặc không chờ đợi
Blocking send Tiến trình gửi thông báo và đợi cho tới khi msg được nhận bởi tiến trình nhận hoặc bởi hòm thư
Non blockking send Tiến trình gửi thông báo và tiếp tục làm việc
Blocking receive Tiến trình nhận phải đợi cho tới khi có thông báo
Non-blocking receive Tiến trình nhận trả về hoặc một thông báo có giá trị, hoặc một giá trị null
45 / 103


![os-lec-ch02 trang 66](../assets/os-lec-ch02/p0066.webp)


## Trang 67 — Vùng đệm Các thông điệp trao đổi giữa các tiến trình được lưu trong hàng đợi tạm thời Hàng đợi có thể được cài đặt theo
<a id="p67"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.5 Truyền thông liên tiến trình
Vùng đệm
Các thông điệp trao đổi giữa các tiến trình được lưu trong hàng đợi tạm thời
Hàng đợi có thể được cài đặt theo
Khả năng chứa 0 (Zero capacity): Độ dài hàng đợi là 0
Không tồn tại thông điệp trong đường liên kết
⇒ Sender phải đợi cho tới khi thông điệp được nhận
Khả năng chứa có giới hạn(Bound capacity)
Hàng đợi có độ dài n ⇒ chứa nhiều nhất n thông điệp
Nếu hàng đợi không đầy, thông điệp sẽ được lưu vào trong vùng đệm và Sender tiếp tục bình thường
Nếu hàng đợi đầy, sender phải đợi cho tới khi có chỗ trống
Khả năng chứa không giới hạn (Unbound capacity)
Sender không bao giờ phải đợi
46 / 103


![os-lec-ch02 trang 67](../assets/os-lec-ch02/p0067.webp)


## Trang 68 — Socket
<a id="p68"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.5 Truyền thông liên tiến trình
Truyền thông trong hệ thống Client-Server
Socket
RPC (Remote Procedure Calls)
RMI (Remote Method Invocation) Cơ chế
truyền thông của Java
47 / 103


![os-lec-ch02 trang 68](../assets/os-lec-ch02/p0068.webp)


## Trang 69–72 — Socket Được xem như đầu mút cho truyền thông, qua đó các ứng dụng gửi/nhận dữliệu qua mạng Bao gồm cặp địa chỉIP và cổng. Ví dụ: 161.25.19.8:1625
<a id="p72"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.5 Truyền thông liên tiến trình
Socket
Được xem như đầu mút cho truyền thông, qua đó các ứng dụng gửi/nhận dữ liệu qua mạng
Truyền thông thực hiện giữa các cặp Sockets
Bao gồm cặp địa chỉ IP và cổng. Ví dụ: 161.25.19.8:1625
Địa chỉ IP: Địa chỉ của máy trong mạng
Cổng (port): Định danh tiến trình tham gia trao đổi trên máy
Các loại sockets
Stream Socket: Dựa trên giao thức TCP/IP →Truyền dữ liệu tin cậy
Datagram Socket: Dựa trên giao thức UDP/IP →Truyền dữ liệu không tin cậy
Win32 API: Winsock
Windows Sockets Application Programming Interface
48 / 103


![os-lec-ch02 trang 72](../assets/os-lec-ch02/p0072.webp)


## Trang 73 — Thiết lập quá trình trao đổi dữ liệu
<a id="p73"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.5 Truyền thông liên tiến trình
Thiết lập quá trình trao đổi dữ liệu
49 / 103


![os-lec-ch02 trang 73](../assets/os-lec-ch02/p0073.webp)


## Trang 74 — Một sốhàm trong Winsock API 32 socket() Tạo socket truyền dữliệu bind() Định danh cho socket vừa tạo (gán cho một cổng) Lắng nghe một kết nối listen()
<a id="p74"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.5 Truyền thông liên tiến trình
Một số hàm trong Winsock API 32
socket() Tạo socket truyền dữ liệu
bind() Định danh cho socket vừa tạo (gán cho một cổng) listen() Lắng nghe một kết nối accept() Chấp nhận một kết nối connect() kết nối với server.
send() Gửi dữ liệu với stream socket.
sendto() Gửi dữ liệu với datagram socket.
receive() Nhận dữ liệu với stream socket.
recvfrom() Nhận dữ liệu với datagram socket.
closesocket() Kết thúc một socket đã tồn tại.
..........
50 / 103


![os-lec-ch02 trang 74](../assets/os-lec-ch02/p0074.webp)


## Trang 75 — Tìm hiểu các phương pháp truyền thông Client-Server
<a id="p75"></a>

Chương 2: Quản lý tiến trình
1. Tiến trình
1.5 Truyền thông liên tiến trình
Bài tập
Tìm hiểu các phương pháp truyền thông
Client-Server
Xây dựng hệ thống Echo server
Viết chương trình giải quyết bài toán
Producer-Consumer
51 / 103


![os-lec-ch02 trang 75](../assets/os-lec-ch02/p0075.webp)


## Trang 76 — Nội dung chính Tiến trình
<a id="p76"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
Nội dung chính
1 Tiến trình
2 Luồng (Thread)
3 Điều phối CPU
52 / 103


![os-lec-ch02 trang 76](../assets/os-lec-ch02/p0076.webp)


## Trang 77 — Luồng (Thread) Giới thiệu
<a id="p77"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.1 Giới thiệu
2 Luồng (Thread)
Giới thiệu
Mô hình đa luồng
Cài đặt luồng với Windows
Vấn đề đa luồng
53 / 103


![os-lec-ch02 trang 77](../assets/os-lec-ch02/p0077.webp)


## Trang 78–79 — for(k = 0; k < n; k + +){ a[k] = b[k] ∗ c[k];
<a id="p79"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.1 Giới thiệu
Ví dụ: Vector
Tính toán trên vector kích thước lớn
for(k = 0; k < n; k + +){
a[k] = b[k] ∗ c[k];
}
Với hệ thống nhiều vi xử lý
54 / 103


![os-lec-ch02 trang 79](../assets/os-lec-ch02/p0079.webp)


## Trang 80–84 — Ví dụ: Chat
<a id="p84"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.1 Giới thiệu
Ví dụ: Chat
Process Q
while(1){
Receive(P,Msg);
PrintLine(Msg);
ReadLine(Msg);
Send(P,Msg);
}
Vấn đề nhận Msg
▶Blocking Receive
▶Non-blocking Receive
Giải quyết
Thực hiện song song
Receive & Send
Process P
while(1){
ReadLine(Msg);
Send(Q,Msg);
Receive(Q,Msg);
PrintLine(Msg);
}
55 / 103


![os-lec-ch02 trang 84](../assets/os-lec-ch02/p0084.webp)


## Trang 85 — Chương trình - Tiến trình - Luồng
<a id="p85"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.1 Giới thiệu
Chương trình - Tiến trình - Luồng
Chương trình: Dãy lệnh, các biến,..
Tiến trình: Chương trình đang thực hiện: Stack, t/bị, VXL,..
Luồng: C/trình đang thực hiện trong ngữ cảnh tiến trình
Nhiều processor → Nhiều luồng, mỗi luồng trên một VXL
Khác nhau về giá trị các thanh ghi, nội dung stack
56 / 103


![os-lec-ch02 trang 85](../assets/os-lec-ch02/p0085.webp)


## Trang 86–87 — Tiến trình đơn luồng và đa luồng Hệđiều hành truyền thống (MS-DOS, UNIX) Hệđiều hành hiện nay (Windows, Linux)
<a id="p87"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.1 Giới thiệu
Tiến trình đơn luồng và đa luồng
Hệ điều hành truyền thống (MS-DOS, UNIX)
Tiến trình có một luồng điều khiển (heavyweight process)
Hệ điều hành hiện nay (Windows, Linux)
Tiến trình có thể gồm nhiều luồng
Có thể thực hiện nhiều nhiệm vụ tại một thời điểm
57 / 103


![os-lec-ch02 trang 87](../assets/os-lec-ch02/p0087.webp)


## Trang 88 — Ví dụ: Word processor (Tanenbaum 2001)
<a id="p88"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.1 Giới thiệu
Ví dụ: Word processor (Tanenbaum 2001)
58 / 103


![os-lec-ch02 trang 88](../assets/os-lec-ch02/p0088.webp)


## Trang 89–93 — Khái niệm luồng Là đơn vị sử dụng CPU cơ bản, gồm
<a id="p93"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.1 Giới thiệu
Khái niệm luồng
Là đơn vị sử dụng CPU cơ bản, gồm
Định danh luồng (ID Thread)
Bộ đếm chương trình (Program Computer)
Tập các thanh ghi (Rigisters)
Không gian stack
Chia sẻ cùng các luồng khác trong cùng một tiến trình
Đoạn mã lệnh
Đoạn dữ liệu (đối tượng toàn cục)
Các tài nguyên hệ điều hành khác (file đang mở)
Các luồng có thể thực hiện cùng đoạn mã với ngữ cảnh (Tập thanh ghi, Bộ đếm chương trình, stack) khác nhau
Còn được gọi là tiến trình nhẹ (LWP: Lightweight Process)
Một tiến trình có ít nhất là một luồng
59 / 103


![os-lec-ch02 trang 93](../assets/os-lec-ch02/p0093.webp)


## Trang 94–99 — Tiến trình >< Luồng Tiến trình Luồng
<a id="p99"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.1 Giới thiệu
Tiến trình >< Luồng
Tiến trình
Tiến trình có đoạn mã/dữ
liệu/heap & các đoạn khác
Phải có ít nhất một luồng trong
mỗi tiến trình
Các luồng trong phạm vi một tiến
trình chia sẻ mã/dữ liệu/heap,
vào/ra nhưng có stack và tập
thanh ghi riêng
Thao tác khởi tạo, luân chuyển
tiến trình tốn kém
Bảo vệ tốt do có không gian điạ
chỉ riêng
Khi tiến trình kết thúc, các tài
nguyên được đòi lại và các luồng
phải kết thúc theo
Luồng
Luồng không có đoạn dữ liệu hay
heap riêng
Luồng không đứng riêng mà nằm
trong một tiến trình
Có thể tồn tại nhiều luồng trong
mỗi tiến trình. Luồng đầu là luồng
chính và sở hữu không gian stack
của tiến trình
Thao tác khởi tạo và luân chuyển
luồng không tốn kém
Không gian điạ chỉ chung, cần
phải bảo vệ
Luồng kết thúc, stack của nó được
thu hồi
60 / 103


![os-lec-ch02 trang 99](../assets/os-lec-ch02/p0099.webp)


## Trang 100–103 — Lợi ích của lập trình đa luồng Tăng tính đáp ứng với người dùng
<a id="p103"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.1 Giới thiệu
Lợi ích của lập trình đa luồng
Tăng tính đáp ứng với người dùng
Cho phép chương trình vẫn thực hiện ngay khi một phần đang chờ đợi (block) hoặc đang thực hiện tính toán tăng cường
Ví dụ trình duyệt Web (Web browser) đa luồng
Một luồng tương tác với người dùng
Một luồng thực hiện nhiệm vụ tải dữ liệu
Chia sẻ tài nguyên
Các luồng chia sẻ bộ nhớ và tài nguyên của tiến trình chứa nó
Tốt cho các thuật toán song song (sử dụng chung các CTDL)
Trao đổi giữa các luồng thông qua bộ nhớ phân chia
Cho phép một ứng dụng chứa nhiều luồng hoạt động trong cùng không gian địa chỉ
Tính kinh tế
Các thao tác khởi tạo, hủy bỏ và luân chuyển luồng ít tốn kém
Minh họa được tính song song trên bộ đơn VXL do thời gian luân chuyển CPU nhanh (Thực tế chỉ một luồng thực hiện)
Sử dụng kiến trúc nhiều vi xử lý
Các luồng chạy song song thực sự trên các bộ VXL khác nhau.
61 / 103


![os-lec-ch02 trang 103](../assets/os-lec-ch02/p0103.webp)


## Trang 104–105 — Lợi ích của lập trình đa luồng →Ví dụ Mô hình đa luồng Tính toán trên vector void fn(n0, n1) for(k = 0; k < n; k + +){ for(k = n0; k < n1; k + +){ a[k] = b[k] ∗
<a id="p105"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.1 Giới thiệu
Lợi ích của lập trình đa luồng → Ví dụ
Tính toán trên vector
for(k = 0; k < n; k + +){
a[k] = b[k] ∗ c[k];
}
Mô hình đa luồng
void fn(n0, n1)
for(k = n0; k < n1; k + +){
a[k] = b[k] ∗ c[k];
}
void main(){
CreateThread(fn(0, n/4));
CreateThread(fn(n/4, n/2));
CreateThread(fn(n/2, 3n/4));
CreateThread(fn(3n/4, n));
}
Câu hỏi
Tạo 4 tiến trình-CreateProcess() thay cho 4 luồng-CreateThread()
62 / 103


![os-lec-ch02 trang 105](../assets/os-lec-ch02/p0105.webp)


## Trang 106–107 — Cài đặt luồng Cài đặt trong không gian nhân
<a id="p107"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.1 Giới thiệu
Cài đặt luồng
Cài đặt trong không gian người dùng
Cài đặt trong không gian nhân
63 / 103


![os-lec-ch02 trang 107](../assets/os-lec-ch02/p0107.webp)


## Trang 108 — Luồng người dùng (User -Level Threads) Quản lý các luồng được thực hiện bởi chương trình ứng dụng Nhân hệ thống không biết gì về sự tồn tại luồng
<a id="p108"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.1 Giới thiệu
Luồng người dùng (User -Level Threads)
Quản lý các luồng được thực hiện bởi chương trình ứng dụng
Nhân hệ thống không biết gì về sự tồn tại luồng
Điều phối tiến trình như một đơn vị duy nhất
Gán cho mỗi tiến trình một trạng thái duy nhất
Sẵn sàng, chờ đợi, thực hiện,..
Chương trình ứng dụng được lập trình theo mô hình đa luồng bởi sử dụng thư viện luồng
Thư viện hỗ trợ tạo, hủy bỏ, truyền thông điệp giữa các luồng, điều phối, lưu trữ, khôi phục trạng thái (context) luồng ,..
Ưu điểm
Nhanh chóng trong tạo và quản lý luồng
Nhược điểm
Khi một luồng rơi vào trạng thái chờ đợi, tất cả các luồng trong cùng tiến trình bị chờ đợi theo ⇒Không tận dụng được ưu điểm của mô hình lập trình đa luồng
64 / 103


![os-lec-ch02 trang 108](../assets/os-lec-ch02/p0108.webp)


## Trang 109 — Luồng mức hệ thống (Kernel - Level threads) Nhân duy trì thông tin về tiến trình và các luồng Quản lý luồng được thực hiện bởi nhân
<a id="p109"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.1 Giới thiệu
Luồng mức hệ thống (Kernel - Level threads)
Nhân duy trì thông tin về tiến trình và các luồng
Quản lý luồng được thực hiện bởi nhân
Không tồn tại các mã quản lý luồng trong ứng dụng
Điều phối luồng được thực hiện bởi nhân, dựa trên các luồng
Nhược điểm:
Chậm trong tạo và quản lý luồng
Ưu điểm:
Một luồng chờ đợi vào ra, không ảnh hưởng tới luồng khác
Trong môi trường đa VXL, nhân có thể điều phối các luồng cho các VXL khác nhau
Hệ điều hành: Windows NT/2000/XP, Linux, OS/2,..
65 / 103


![os-lec-ch02 trang 109](../assets/os-lec-ch02/p0109.webp)


## Trang 110 — Luồng (Thread) Giới thiệu
<a id="p110"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.2 Mô hình đa luồng
2 Luồng (Thread)
Giới thiệu
Mô hình đa luồng
Cài đặt luồng với Windows
Vấn đề đa luồng
66 / 103


![os-lec-ch02 trang 110](../assets/os-lec-ch02/p0110.webp)


## Trang 111 — Giới thiệu Nhiều hệ thống hỗ trợ cả luồng mức người dùng và luồng mức hệ thống ⇒ Nhiều mô hình đa luồng khác nhau
<a id="p111"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.2 Mô hình đa luồng
Giới thiệu
Nhiều hệ thống hỗ trợ cả luồng mức người dùng và luồng mức hệ thống ⇒ Nhiều mô hình đa luồng khác nhau
67 / 103


![os-lec-ch02 trang 111](../assets/os-lec-ch02/p0111.webp)


## Trang 112 — Mô hình nhiều-một Ánh xạnhiều luồng mức người dùng tới một luồng mức hệthống Quản lý luồng được thực hiện trong
<a id="p112"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.2 Mô hình đa luồng
Mô hình nhiều-một
Ánh xạ nhiều luồng mức người dùng
tới một luồng mức hệ thống
Quản lý luồng được thực hiện trong
không gian người dùng
Hiệu quả
Cho phép tạo nhiều luồng tùy ý
Toàn bộ tiến trình sẽ bị khóa nếu
một luồng bị khóa
Không thể chạy song song trên các
máy nhiều vi xử lý (Chỉ một luồng có
thể truy nhập nhân tại một thời điểm)
Dùng trong hệ điều hành không hỗ trợ
luồng hệ thống
68 / 103


![os-lec-ch02 trang 112](../assets/os-lec-ch02/p0112.webp)


## Trang 113 — Mô hình một-một
<a id="p113"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.2 Mô hình đa luồng
Mô hình một-một
Ánh xạ mỗi luồng mức người dùng tới một luồng hệ thống
Cho phép thực hiện luồng khác khi một luồng bị chờ đợi
Cho phép chạy song song đa luồng trên máy nhiều vi xử lý
Tạo luồng mức người dùng đòi hỏi tạo một luồng mức hệ thống tương ứng
Ảnh hướng tới hiệu năng của ứng dụng
Chi phi cao ⇒ Giới hạn số luồng được hệ thống hỗ trợ
Được sử dụng trong Window NT/2000/XP
69 / 103


![os-lec-ch02 trang 113](../assets/os-lec-ch02/p0113.webp)


## Trang 114 — Mô hình nhiều-nhiều Nhiều luồng mức người dùng ánh xạ tới một sốnhỏluồng mức hệthống Sốlượng luồng nhân có thểđược xác định theo máy hoặc theo ứng dụng
<a id="p114"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.2 Mô hình đa luồng
Mô hình nhiều-nhiều
Nhiều luồng mức người dùng ánh xạ
tới một số nhỏ luồng mức hệ thống
Số lượng luồng nhân có thể được xác
định theo máy hoặc theo ứng dụng
VD: Được cấp nhiều luồng nhân hơn
trên hệ thống nhiều VXL
Có được ưu điểm của 2 mô hình trên
Cho phép tạo nhiều luồng mức ứng
dụng theo yêu cầu
Các luồng nhân tương ứng có thể
chạy song song trên hệ nhiều VXL
Một luồng bị khóa, nhân có thể cho
phép luồng khác thực hiện
Ví dụ: UNIX
70 / 103


![os-lec-ch02 trang 114](../assets/os-lec-ch02/p0114.webp)


## Trang 115 — Luồng (Thread) Giới thiệu
<a id="p115"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.3 Cài đặt luồng với Windows
2 Luồng (Thread)
Giới thiệu
Mô hình đa luồng
Cài đặt luồng với Windows
Vấn đề đa luồng
71 / 103


![os-lec-ch02 trang 115](../assets/os-lec-ch02/p0115.webp)


## Trang 116 — Một số hàm với luồng trong WIN32 API HANDLE CreateThread(. . .);
<a id="p116"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.3 Cài đặt luồng với Windows
Một số hàm với luồng trong WIN32 API
HANDLE CreateThread(. . .);
LPSECURITY_ATTRIBUTESlpThreadAttributes,
⇒Trỏ tới cấu trúc an ninh: thẻ trả về có thể được kế thừa?
DWORD dwStackSize,
⇒Kích thước ban đầu của stack cho luồng mới
LPTHREAD_START_ROUTINE lpStartAddress,
⇒Trỏ tới hàm được thực hiện bởi luồng mới
LPVOID lpParameter,
⇒Trỏ tới các biến được gửi tới luồng mới (tham số của hàm)
DWORD dwCreationFlags,
⇒Phương pháp tạo luồng
CREATE_SUSPENDED : Luồng ở trạng thái tạm ngừng
0: Luồng được thực hiện ngay lập tức
LPDWORD lpThreadId
⇒Biến ghi nhận định danh luồng mới
Kết quả trả về: Thẻ của luồng mới hoặc giá trị NULL nếu không tạo được luồng mới
72 / 103


![os-lec-ch02 trang 116](../assets/os-lec-ch02/p0116.webp)


## Trang 117 — Ví dụ
<a id="p117"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.3 Cài đặt luồng với Windows
Ví dụ
#include <windows.h>
#include <stdio.h>
void Routine(int *n){
printf("My argument is %d\n", *n);
}
int main(){
int i, P[5]; DWORD Id;
HANDLE hHandles[5];
for (i=0;i < 5;i++) {
P[i] = i;
hHandles[i] = CreateThread(NULL,0,
(LPTHREAD_START_ROUTINE)Routine,&P[i],0,&Id);
printf("Thread %d was created\n",Id);
}
for (i=0;i < 5;i++)
WaitForSingleObject(hHandles[i],INFINITE);
return 0;
}
73 / 103


![os-lec-ch02 trang 117](../assets/os-lec-ch02/p0117.webp)


## Trang 118 — Kết quả thực hiện
<a id="p118"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.3 Cài đặt luồng với Windows
Kết quả thực hiện
74 / 103


![os-lec-ch02 trang 118](../assets/os-lec-ch02/p0118.webp)


## Trang 119 — Luồng (Thread) Giới thiệu
<a id="p119"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.4 Vấn đề đa luồng
2 Luồng (Thread)
Giới thiệu
Mô hình đa luồng
Cài đặt luồng với Windows
Vấn đề đa luồng
75 / 103


![os-lec-ch02 trang 119](../assets/os-lec-ch02/p0119.webp)


## Trang 120 — Ví dụ
<a id="p120"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.4 Vấn đề đa luồng
Ví dụ
#include <windows.h>
#include <stdio.h>
int x = 0, y = 1;
void T1(){
while(1){ x = y + 1; printf("%4d", x); }
}
void T2(){
while(1){ y = 2; y = y * 2; }
}
int main(){
HANDLE h1, h2; DWORD Id;
h1=CreateThread(NULL,0,(LPTHREAD_START_ROUTINE)T1,NULL,0,&Id);
h2=CreateThread(NULL,0,(LPTHREAD_START_ROUTINE)T2,NULL,0,&Id);
WaitForSingleObject(h1,INFINITE);
WaitForSingleObject(h2,INFINITE);
return 0;
}
76 / 103


![os-lec-ch02 trang 120](../assets/os-lec-ch02/p0120.webp)


## Trang 121 — Kết quả thực hiện (Hệ thống đơn lõi)
<a id="p121"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.4 Vấn đề đa luồng
Kết quả thực hiện (Hệ thống đơn lõi)
77 / 103


![os-lec-ch02 trang 121](../assets/os-lec-ch02/p0121.webp)


## Trang 122 — Kết quả thực hiện (Hệ thống đa lõi)
<a id="p122"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.4 Vấn đề đa luồng
Kết quả thực hiện (Hệ thống đa lõi)
78 / 103


![os-lec-ch02 trang 122](../assets/os-lec-ch02/p0122.webp)


## Trang 123–124 — Giải thích Shared int y = 1 Thread T1 Thread T2 Thread T1 Thread T2 y ←2 x ←y+ 1
<a id="p124"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.4 Vấn đề đa luồng
Giải thích
Shared int y = 1
Thread T1 Thread T2
x ←y+ 1
y ←2
y ← y * 2
x = ?
t
Thread T1 Thread T2
y ←2
y ←y*2
t1
t2
x ←y+ 1
ta
x=2
79 / 103


![os-lec-ch02 trang 124](../assets/os-lec-ch02/p0124.webp)


## Trang 125 — Giải thích Shared int y = 1 Thread T1 Thread T2 Thread T1 Thread T2 y ←2 x ←y+ 1
<a id="p125"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.4 Vấn đề đa luồng
Giải thích
Shared int y = 1
Thread T1 Thread T2
x ←y+ 1
y ←2
y ← y * 2
x = ?
t
Thread T1 Thread T2
y ←2
y ←y*2
t1
t2
x ←y+ 1
ta
x=3
79 / 103


![os-lec-ch02 trang 125](../assets/os-lec-ch02/p0125.webp)


## Trang 126–127 — Giải thích Shared int y = 1 Thread T1 Thread T2 Thread T1 Thread T2 y ←2 x ←y+ 1
<a id="p127"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
2.4 Vấn đề đa luồng
Giải thích
Shared int y = 1
Thread T1 Thread T2
x ←y+ 1
y ←2
y ← y * 2
x = ?
Kết quả thực hiện các
luồng song song phụ
thuộc trật tự truy nhập
biến dùng chung giữa
chúng
t
Thread T1 Thread T2
y ←2
y ←y*2
t1
t2
x ←y+ 1
ta
x=5
79 / 103


![os-lec-ch02 trang 127](../assets/os-lec-ch02/p0127.webp)


## Trang 128 — Cài đặt bài toán Producer-Consumer sử
<a id="p128"></a>

Chương 2: Quản lý tiến trình
2. Luồng (Thread)
Bài tập
Cài đặt bài toán Producer-Consumer sử
dụng khái niệm luồng
Viết chương trình trao đổi thông báo giữa
2 máy (chat)
80 / 103


![os-lec-ch02 trang 128](../assets/os-lec-ch02/p0128.webp)


## Trang 129 — Nội dung chính Tiến trình
<a id="p129"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
Nội dung chính
1 Tiến trình
2 Luồng (Thread)
3 Điều phối CPU
81 / 103


![os-lec-ch02 trang 129](../assets/os-lec-ch02/p0129.webp)


## Trang 130 — Điều phối CPU Các khái niệm cơ bản
<a id="p130"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.1 Các khái niệm cơ bản
3 Điều phối CPU
Các khái niệm cơ bản
Tiêu chuẩn điều phối
Các thuật toán điều phối CPU
Điều phối đa xử lý
82 / 103


![os-lec-ch02 trang 130](../assets/os-lec-ch02/p0130.webp)


## Trang 131–134 — Giới thiệu Hệthống có một processor →Chỉcó một tiến trình được thực hiện tại một thời điểm Tiến trình được thực hiện (chiếm dụng VXL) cho tới khi phải chờđợi mộ
<a id="p134"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.1 Các khái niệm cơ bản
Giới thiệu
Hệ thống có một processor → Chỉ có một tiến trình được thực hiện tại một thời điểm
Tiến trình được thực hiện (chiếm dụng VXL) cho tới khi phải chờ đợi một thao tác vào ra
Hệ đơn chương trình: CPU không được sử dụng ⇒Lãng phí
Hệ đa chương trình: cố gắng sử dụng CPU (đang rảnh rỗi) cho các tiến trình khác (đang chờ đợi)
Cần nhiều tiến trình sẵn sàng trong bộ nhớ tại một thời điểm
Khi một tiến trình phải chờ, hệ điều hành lấy lại processor để phân cho tiến trình khác
Điều phối processor quan trong với hệ điều hành đa nhiệm
Luân chuyển CPU giữa các tiến trình → khai thác hệ thống hiệu quả hơn
Điều phối processor là nền tảng trong thiết kế hệ điều hành
83 / 103


![os-lec-ch02 trang 134](../assets/os-lec-ch02/p0134.webp)


## Trang 135–136 — Chu kỳ thực hiện CPU - I/O Tiến trình là chuỗi luân phiên giữa chu kỳ tính toán và chờ đợi vào/ra
<a id="p136"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.1 Các khái niệm cơ bản
Chu kỳ thực hiện CPU - I/O
Tiến trình là chuỗi luân phiên giữa chu kỳ tính toán và chờ đợi vào/ra
Bắt đầu bởi chu kỳ tính toán
Tiếp theo chu kỳ đợi vào/ra
Tính toán→ đợi vào/ra → tính toán
→ đợi vào/ra → . . .
Kết thúc: Tính toán (yêu cầu hệ
thống kết thúc thực hiện)
Phân biệt các kiểu tiến trình
Dựa trên sự phân bổ thời gian cho
các chu kỳ CPU & vào/ra
Tiến trình tính toán (CPU-bound
process) có vài chu kỳ CPU dài
Tiến trình vào ra (I/0-bound
process) có nhiều chu kỳ CPU ngắn
Để chọn giải thuật điều phối thích hợp
84 / 103


![os-lec-ch02 trang 136](../assets/os-lec-ch02/p0136.webp)


## Trang 137–139 — Bộđiều phối CPU Lựa chọn một trong sốcác tiến trình đang sẵn sàng trong bộ nhớvà cung cấp CPU cho nó Quyết định điều phối CPU xảy ra khi tiến trình
<a id="p139"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.1 Các khái niệm cơ bản
Bộ điều phối CPU
Lựa chọn một trong số các tiến trình đang sẵn sàng trong bộ nhớ và cung cấp CPU cho nó
Các tiến trình phải sắp hàng trong hàng đợi
Hàng đợi FIFO, Hàng đợi ưu tiên, DSLK đơn giản . . .
Quyết định điều phối CPU xảy ra khi tiến trình
1 Chuyển từ trạng thái thực hiện sang trạng thái chờ đợi (y/c vào/ra)
2 Chuyển từ trạng thái thực hiện sang trạng thái sẵn sàng (hết thời gian sử dụng CPU → ngắt thời gian)
3 Chuyển từ trạng thái chờ đợi sang trạng thái sẵn sàng (hoàn thành vào/ra)
4 Tiến trình kết thúc
Ghi chú
Trường hợp 1&4
⇒Điều phối không trưng dụng (non-preemptive)
Trường hợp khác
⇒Điều phối trưng dụng (preemptive)
85 / 103


![os-lec-ch02 trang 139](../assets/os-lec-ch02/p0139.webp)


## Trang 140–141 — Điều phối trưng dụng và không trưng dụng Điều phối không trưng dụng (Điều phối độc quyền)
<a id="p141"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.1 Các khái niệm cơ bản
Điều phối trưng dụng và không trưng dụng
Điều phối không trưng dụng (Điều phối độc quyền)
Tiến trình chiếm CPU cho tới khi giải phóng bởi
Kết thúc nhiệm vụ
Chuyển sang trạng thái chờ đợi
Không đòi hỏi phần cứng đặc biệt (đồng hồ )
Ví dụ: DOS, Win 3.1, Macintosh
Điều phối trưng dụng (Điều phối không độc quyền)
Tiến trình chỉ được phép thực hiện trong khoảng thời gian
Kết thúc khoảng thời gian được định nghĩa trước, ngắt thời gian xuất hiện, bộ điều vận (dispatcher) được kích hoạt để quyết định hồi phục lại tiến trình hay lựa chọn tiến trình khác
Bảo vệ CPU khỏi các tiến trình "đói-CPU"
Vấn đề dữ liệu dùng chung
Tiến trình 1 đang cập nhật DL thì bị mất CPU
Tiến trình 2, được giao CPU và đọc DL đang cập nhật
Ví dụ: Hệ điều hành đa nhiệm WinNT, UNIX
86 / 103


![os-lec-ch02 trang 141](../assets/os-lec-ch02/p0141.webp)


## Trang 142 — Điều phối CPU Các khái niệm cơ bản
<a id="p142"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.2 Tiêu chuẩn điều phối
3 Điều phối CPU
Các khái niệm cơ bản
Tiêu chuẩn điều phối
Các thuật toán điều phối CPU
Điều phối đa xử lý
87 / 103


![os-lec-ch02 trang 142](../assets/os-lec-ch02/p0142.webp)


## Trang 143 — Tiêu chuẩn điều phối I Sử dụng CPU (Lớn nhất)
<a id="p143"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.2 Tiêu chuẩn điều phối
Tiêu chuẩn điều phối I
Sử dụng CPU (Lớn nhất)
Mục đích của điều độ là làm CPU hoạt động nhiều nhất có thể
Độ sử dụng CPU thay đổi từ 40% (hệ thống tải nhẹ) đến 90%
(hệ thống tải nặng).
Thông lượng (throughput) (Lớn nhất)
Số lượng tiến trình hoàn thành trong một đơn vị thời gian
Các tiến trình dài: 1 tiến trình/giờ
Các tiến trình ngắn: 10 tiến trình/giây
Thời gian hoàn thành (Nhỏ nhất)
Khoảng thời gian từ thời điểm gửi đến hệ thống tới khi quá trình hoàn thành
Thời gian chờ đợi để đưa tiến trình vào bộ nhớ
Thời gian chờ đợi trong hàng đợi sẵn sàng
Thời gian chờ đợi trong hàng đợi thiết bị
Thời gian thực hiện thực tế
88 / 103


![os-lec-ch02 trang 143](../assets/os-lec-ch02/p0143.webp)


## Trang 144 — Tiêu chuẩn điều phối II Thời gian chờ đợi (Nhỏ nhất)
<a id="p144"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.2 Tiêu chuẩn điều phối
Tiêu chuẩn điều phối II
Thời gian chờ đợi (Nhỏ nhất)
Tổng thời gian chờ trong hàng đợi sẳn sàng (Giải thuật điều độ CPU không ảnh hưởng tới các tiến trình đang thực hiện hay đang đợi thiết bị vào ra)
Thời gian đáp ứng (Nhỏ nhất)
Từ lúc gửi câu hỏi cho tới khi câu trả lời đầu tiên được tạo ra
Tiến trình có thể tạo kết quả ra từng phần
Tiến trình vẫn tiếp tục tính toán kết quả mới trong khi kết quả cũ được gửi tới người dùng
Giả thiết: Các tiến trình chỉ có một chu kỳ tính toán (ms)
Đo đạc: Thời gian chờ đợi trung bình
89 / 103


![os-lec-ch02 trang 144](../assets/os-lec-ch02/p0144.webp)


## Trang 145 — Điều phối CPU Các khái niệm cơ bản
<a id="p145"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.3 Các thuật toán điều phối CPU
3 Điều phối CPU
Các khái niệm cơ bản
Tiêu chuẩn điều phối
Các thuật toán điều phối CPU
Điều phối đa xử lý
90 / 103


![os-lec-ch02 trang 145](../assets/os-lec-ch02/p0145.webp)


## Trang 146 — Đến trước phục vụtrước (FCFS: First Come, First Served) Nguyên tắc: Ví dụ
<a id="p146"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.3 Các thuật toán điều phối CPU
Đến trước phục vụ trước (FCFS: First Come, First Served)
Nguyên tắc:
Tiến trình được quyền sử dụng CPU theo trình tự xuất hiện
Tiến trình sở hữu CPU tới khi kết thúc hoặc chờ đợi vào ra
Ví dụ
Tiến trình Thời gian
P1 24
P2 3
P3 3
Đặc điểm
Đơn giản, dễ thực hiện
Tiến trình ngắn phải chờ đợi như tiến trình dài
Nếu P1
thực hiện sau cùng ?
91 / 103


![os-lec-ch02 trang 146](../assets/os-lec-ch02/p0146.webp)


## Trang 147 — Công việc ngắn trước (SJF: Shortest Job First) Nguyên tắc
<a id="p147"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.3 Các thuật toán điều phối CPU
Công việc ngắn trước (SJF: Shortest Job First)
Nguyên tắc
Mỗi tiến trình lưu trữ thời gian của chu kỳ sử dụng CPU tiếp theo
Tiến trình có thời gian sử dụng CPU ngắn nhất sẽ sở hữu CPU
Hai phương pháp
Không trưng dụng CPU
Có trưng dụng CPU (SRTF: Shortest Remaining Time First)
Ví dụ
Tiến trình Thời gian Thời điểm đến
P1 8 0.0
P2 4 1.0
P3 9 2.0
P4 5 3.0
Đặc điểm
SJF (SRTF) là tối ưu: Thời gian chờ đợi trung bình nhỏ nhất
Không thể biết chính xác thời gian của chu kỳ sử dụng CPU
Dự báo dựa trên những giá trị trước đó
92 / 103


![os-lec-ch02 trang 147](../assets/os-lec-ch02/p0147.webp)


## Trang 148 — Điều phối có ưu tiên (Priority Scheduling) Nguyên tắc
<a id="p148"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.3 Các thuật toán điều phối CPU
Điều phối có ưu tiên (Priority Scheduling)
Nguyên tắc
Mỗi tiến trình gắn với một sô hiệu ưu tiên (số nguyên)
CPU sẽ được phân phối cho tiến trình có độ ưu tiên cao nhất
SJF: độ ưu tiên gắn liền với thời gian thực hiện
Hai phương pháp
Không trưng dụng CPU
Có trưng dụng CPU
Ví dụ
Tiến trình Thời gian Độ ưu tiên
P1 10 3
P2 1 1
P3 2 4
P4 1 5
P5 5 2
Vấn đề "Nạn đói": Tiến trình có độ ưu tiên thấp phải chờ đợi lâu (thậm chí không được thực hiện)
Giải pháp tăng dần độ ưu tiên tt theo t/gian trong hệ thống
93 / 103


![os-lec-ch02 trang 148](../assets/os-lec-ch02/p0148.webp)


## Trang 149 — Vòng tròn (RR: Round Robin Scheduling) Nguyên tắc
<a id="p149"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.3 Các thuật toán điều phối CPU
Vòng tròn (RR: Round Robin Scheduling)
Nguyên tắc
Mỗi tiến trình được cấp một lượng tử thời gian τ để thực hiện
Khi hết thời gian, tiến trình bị trưng dụng processor và được đưa vào cuối hàng đợi sẵn sàng
Nếu có n tiến trình, thời gian chờ đợi nhiều nhất (n − 1)τ
Ví dụ
Tiến trình Thời gian
P1 24
P2 3
P3 3
Lượng tử thời gian τ = 4 ⇒ twait = 5.66
Vấn đề: Lựa chọn lượng tử thời gian τ
τ lớn: FCFS
τ nhỏ: Hãy phải luân chuyển CPU
Thông thường τ = 10-100ms
94 / 103


![os-lec-ch02 trang 149](../assets/os-lec-ch02/p0149.webp)


## Trang 150 — Điều phối hàng đợi đa mức (Multilevel Queue Scheduling) Hàng đợi sẵn sàng được phân chia thành nhiều hàng đợi nhỏ Tiến trình được ấn định cốđịnh cho một hàng đợ
<a id="p150"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.3 Các thuật toán điều phối CPU
Điều phối hàng đợi đa mức (Multilevel Queue Scheduling)
Hàng đợi sẵn sàng được phân chia thành nhiều hàng đợi nhỏ
Tiến trình được ấn định cố định cho một hàng đợi
Dựa vào tính chất như độ ưu tiên, kiểu tiến trình..
Mỗi hàng đợi sử dụng thuật toán điều độ riêng
Cần điều phối giữa các hàng đợi
Điều phối có trưng dụng, độ ưu tiên cố định
Tiến trình hàng đợi độ ưu tiên thấp chỉ được thực hiện khi các hàng đợi có độ ưu tiên cao rỗng
Tiến trình độ ưu tiên mức cao, trưng dụng tiến trình độ ưu tiên mức thấp
Có thể gặp tình trạng starvation
Phân chia thời gian giữa các hàng đợi
Hàng đợi cho foreground process, chiếm 80% thời gian CPU cho RR
Hàng đợi cho background process, chiếm 20% thời gian CPU cho FCFS
95 / 103


![os-lec-ch02 trang 150](../assets/os-lec-ch02/p0150.webp)


## Trang 151 — Điều phối hàng đợi đa mức → Ví dụ
<a id="p151"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.3 Các thuật toán điều phối CPU
Điều phối hàng đợi đa mức → Ví dụ
96 / 103


![os-lec-ch02 trang 151](../assets/os-lec-ch02/p0151.webp)


## Trang 152 — Hàng đợi hồi tiếp đa mức (Multilevel Feeedback Queue) Cho phép các tiến trình được dịch chuyển giữa các hàng đợi Phân chia tiến trình theo đặc điểm sử dụng VXL
<a id="p152"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.3 Các thuật toán điều phối CPU
Hàng đợi hồi tiếp đa mức (Multilevel Feeedback Queue)
Cho phép các tiến trình được dịch chuyển giữa các hàng đợi
Phân chia tiến trình theo đặc điểm sử dụng VXL
Nếu dùng quá nhiều thời gian của VXL → Chuyển xuống hàng đợi có độ ưu tiên thấp
Tiến trình vào ra nhiều → hàng đợi có độ ưu tiên cao
Tiến trình đợi quá lâu tại hàng đợi có độ ưu tiên thấp →
Chuyển lên hàng đợi độ ưu tiên cao
Ngăn ngừa tình trạng "đói CPU"
Được định nghĩa bởi các tham số
Số hàng đợi
Thuật toán điều độ cho mỗi hàng đợi
Điều kiện để tiến trình được chuyển lên/xuống hàng đợi có độ ưu tiên cao/thấp hơn
Phương pháp xác định một hàng đợi khi tiến trình cần phục vụ
97 / 103


![os-lec-ch02 trang 152](../assets/os-lec-ch02/p0152.webp)


## Trang 153 — Hàng đợi hồi tiếp đa mức → Ví dụ
<a id="p153"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.3 Các thuật toán điều phối CPU
Hàng đợi hồi tiếp đa mức → Ví dụ
98 / 103


![os-lec-ch02 trang 153](../assets/os-lec-ch02/p0153.webp)


## Trang 154 — Điều phối CPU Các khái niệm cơ bản
<a id="p154"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.4 Điều phối đa xử lý
3 Điều phối CPU
Các khái niệm cơ bản
Tiêu chuẩn điều phối
Các thuật toán điều phối CPU
Điều phối đa xử lý
99 / 103


![os-lec-ch02 trang 154](../assets/os-lec-ch02/p0154.webp)


## Trang 155 — Vấn đề Điều phối phức tạp hơn so với trường hợp có một VXL Vấn đề chia sẻ tải
<a id="p155"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
3.4 Điều phối đa xử lý
Vấn đề
Điều phối phức tạp hơn so với trường hợp có một VXL
Vấn đề chia sẻ tải
Mỗi VXL có một hàng đợi sẵn sàng riêng
Tồn tại VXL rảnh rỗi với hàng đợi rỗng trong khi VXL khác phải tính toán nhiều
Hàng đợi sẵn sàng dùng chung
Vấn đề dùng chung cấu trúc dữ liêu (hàng đợi) :
→Một tiến trình được lựa chọn bởi 2 processors hoặc
→Một tiến trình bị thất lạc trên hàng đợi
Đa xử lý không đối xứng
Chỉ có một processor truy nhập hàng đợi hủy bỏ vấn đề dùng chung cơ sở dữ liêu
Có thể tắc nghẽn tại một processor
100 / 103


![os-lec-ch02 trang 155](../assets/os-lec-ch02/p0155.webp)


## Trang 156 — Bài tập
<a id="p156"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
Bài tập
Viết chương trình mô phỏng hàng đợi hồi tiếp đa mức
101 / 103


![os-lec-ch02 trang 156](../assets/os-lec-ch02/p0156.webp)


## Trang 157 — Kết luận
<a id="p157"></a>

Chương 2: Quản lý tiến trình
3. Điều phối CPU
Kết luận
102 / 103


![os-lec-ch02 trang 157](../assets/os-lec-ch02/p0157.webp)


## Trang 158 — Kết luận
<a id="p158"></a>

Chương 2: Quản lý tiến trình
Kết luận
1 Tiến trình
Khái niệm tiến trình
Điều phối tiến trình (Process Scheduling)
Thao tác trên tiến trình
Hợp tác tiến trình
Truyền thông liên tiến trình
2 Luồng (Thread)
Giới thiệu
Mô hình đa luồng
Cài đặt luồng với Windows
Vấn đề đa luồng
3 Điều phối CPU
Các khái niệm cơ bản
Tiêu chuẩn điều phối
Các thuật toán điều phối CPU
Điều phối đa xử lý
103 / 103


![os-lec-ch02 trang 158](../assets/os-lec-ch02/p0158.webp)
