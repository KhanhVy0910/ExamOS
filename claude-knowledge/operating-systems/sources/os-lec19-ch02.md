# HDH_chuong 2_2019_color.pdf

- doc_id: `os-lec19-ch02`
- nguồn: `operating-systems/lectures/drive-download-20261229T133712Z-1-001.zip!/HDH_chuong 2_2019_color.pdf`
- loại: slides
- số trang: 348
- origin: extracted (tự động, nguyên văn)


## Trang 1 — Hệ Điều Hành
<a id="p1"></a>

Hệ Điều Hành
(Nguyên lý các hệ điều hành)
Bộ môn Khoa Học Máy Tính
Viện Công Nghệ Thông Tin và Truyền
Thông


![os-lec19-ch02 trang 1](../assets/os-lec19-ch02/p0001.webp)


## Trang 2 — Chương 2 Quản lý tiến trình
<a id="p2"></a>

Chương 2 Quản lý tiến trình
① Định nghĩa tiến trình


![os-lec19-ch02 trang 2](../assets/os-lec19-ch02/p0002.webp)


## Trang 3 — Chương 2 Quản lý tiến trình
<a id="p3"></a>

Chương 2 Quản lý tiến trình
Tiến trình (TT) (nhắc lại)
•Khi chương trình đang thực hiện
• Được cung cấp tài nguyên (CPU, bộ nhớ, thiết bị vào/ra. . .) để hoàn thành công việc
• Tài nguyên được cấp khi:
•Bắt đầu c/trình
•Trong khi c/trình đang thực hiện
• Gọi là tiến trình (process)
•Hệ thống bao gồm tập các TT thực hiện
đồng thời
• TT hệ điều hành: T/hiện mã lệnh hệ thống
• TT người dùng: T/hiện mã lệnh người dùng
•Có thể chứa 1 hoặc nhiều tiểu trình


![os-lec19-ch02 trang 3](../assets/os-lec19-ch02/p0003.webp)


## Trang 4 — Chương 2 Quản lý tiến trình
<a id="p4"></a>

Chương 2 Quản lý tiến trình
Tiến trình (nhắc lại)
•Trách nhiệm của HĐH:
• Đảm bảo họat động của TT và tiểu trình (luồng)
• Tạo/xóa TT (người dùng, hệ thống)
• Điều phối TT
• Cung cấp cơ chế đồng bộ, truyền thông và ngăn ngừa tình trạng bế tắc giữa các TT


![os-lec19-ch02 trang 4](../assets/os-lec19-ch02/p0004.webp)


## Trang 5 — ①Tiến trình
<a id="p5"></a>

Chương 2 Quản lí tiến trình
①Tiến trình
②Luồng (Thread)
③Điều phối CPU
④Tài nguyên găng và điều độ tiến trình
⑤Bế tắc và xử lý bế tắc


![os-lec19-ch02 trang 5](../assets/os-lec19-ch02/p0005.webp)


## Trang 6 — •Khái niệm tiến trình •Điều phối tiến trình (Process Scheduling)
<a id="p6"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Khái niệm tiến trình
•Khái niệm tiến trình
•Điều phối tiến trình (Process Scheduling)
•Thao tác trên tiến trình
•Hợp tác tiến trình
•Truyền thông liên tiến trình


![os-lec19-ch02 trang 6](../assets/os-lec19-ch02/p0006.webp)


## Trang 7 — Tiến trình và trạng thái hệthống
<a id="p7"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Khái niệm tiến trình
- Trạng thái hệ thống
• Vi xử lý: Giá trị các thanh ghi
• Bộ nhớ: Nội dung các ô nhớ
• Thiết bị ngoại vi: Trạng thái thiết bị
• Thực hiện chương trình ⇒Trạng thái hệ thống thay đổi
• Thay đổi rời rạc, theo từng câu lệnh được thực hiện
• TT là một dãy thay đổi trạng thái của hệ thống
• Xuất phát từ 1 trạng thái ban đầu
• Chuyển từ trạng thái này sang trạng thái khác được thực hiện theo yêu cầu nằm trong chương trình của người sử dụng
Tiến trình là sự thực hiện chương trình
Tiến trình và trạng thái hệ thống


![os-lec19-ch02 trang 7](../assets/os-lec19-ch02/p0007.webp)


## Trang 8 — • Chương trình: thực thể thụ động (nội dung file trên đĩa)
<a id="p8"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Khái niệm tiến trình
• Chương trình: thực thể thụ động (nội dung file trên đĩa)
• Mã chương trình: Lệnh máy (CD2190EA...)
• Dữ liệu:
• Biến được lưu trữ và sử dụng trong bộ nhớ
• Biến toàn cục
• Biến được cung cấp động (malloc, new,..)
• Biến stack (tham số hàm, biến cục bộ)
• Thư viện liên kết động (DLL)
• Không được dịch & liên kết cùng với chương trình
Khi chương trình đang thực hiện, tài nguyên tối thiểu cần có
• Bộ nhớ cho mã chương trình và dữ liệu
• Các thanh ghi của VXL phục vụ cho quá trình thực hiện
Tiến trình >< chương trình


![os-lec19-ch02 trang 8](../assets/os-lec19-ch02/p0008.webp)


## Trang 9 — •Tiến trình: thực thể chủ động (bộ đếm lệnh,
<a id="p9"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Khái niệm tiến trình
•Tiến trình: thực thể chủ động (bộ đếm lệnh, tập tài nguyên)
Một chương trình có thể
•Chỉ là 1 phần của trạng thái tiến trình
•1 chương trình, nhiều TT ( bộ dữ liệu khác nhau)
VD: gcc hello.c || gcc baitap.c
•Gọi tới nhiều TT
Tiến trình >< chương trình


![os-lec19-ch02 trang 9](../assets/os-lec19-ch02/p0009.webp)


## Trang 10 — Dịch và thực hiên một chương trình
<a id="p10"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Khái niệm tiến trình
Dịch và thực hiên một chương trình


![os-lec19-ch02 trang 10](../assets/os-lec19-ch02/p0010.webp)


## Trang 11 — •HĐH tạo 1 TT và phân phối vùng nhớ cho nó •Bộ thực hiện (loader/exec)
<a id="p11"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Khái niệm tiến trình
•HĐH tạo 1 TT và phân phối vùng nhớ cho nó
•Bộ thực hiện (loader/exec)
•Đọc và dịch (interprets) file thực thi (header file)
•Thiết lập không gian địa chỉ cho TT để chứa mã lệnh và dữ liệu từ file thực thi
•Đặt các tham số dòng lệnh, biến môi trường (argc, argv, envp) vào stack
•Thiết lập các thanh ghi của VXL tới các giá trị thích hợp và gọi hàm "_start()" (hàm của HĐH)
Dịch và thực hiên một chương trình


![os-lec19-ch02 trang 11](../assets/os-lec19-ch02/p0011.webp)


## Trang 12 — •Chương trình bắt đầu thực hiện tại "_start()".
<a id="p12"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Khái niệm tiến trình
•Chương trình bắt đầu thực hiện tại "_start()".
Hàm này gọi tới hàm main()(hàm của chương trình)
⇒"Tiến trình" đang thực hiện, không còn đề cập đến "chương trình" nữa
•Khi hàm main() kết thúc, OS gọi tới hàm
"_exit()" để hủy bỏ TT và thu hồi tài nguyên
Dịch và thực hiên một chương trình


![os-lec19-ch02 trang 12](../assets/os-lec19-ch02/p0012.webp)


## Trang 13 — •Khởi tạo (New) TT đang được khởi tạo
<a id="p13"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Khái niệm tiến trình
Khi thực hiện, TT thay đổi trạng thái
•Khởi tạo (New) TT đang được khởi tạo
•Sẵn sàng (Ready) TT đang đợi sử dụng processor vật lý
•Thực hiện (Running) Các câu lệnh của TT đang được thực hiện
•Chờ đợi (Waiting) TT đang chờ đợi 1 sự kiện nào đó xuất hiện
(sự hoàn thành thao tác vào/ra)
•Kết thúc (Terminated) TT thực hiện xong
Trạng thái của TT là một phần trong hoạt động hiện tại của TT
Trạng thái tiến trình


![os-lec19-ch02 trang 13](../assets/os-lec19-ch02/p0013.webp)


## Trang 14 — Lưu đồ thay đổi trạng thái tiến trình (Silberschatz 2002)
<a id="p14"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Khái niệm tiến trình
Lưu đồ thay đổi trạng thái tiến trình (Silberschatz 2002)
Hệ thống có một processor
• Có duy nhất 1 TT ở trạng thái thực hiện
• Có thể có nhiều TT ở trạng thái chờ đợi hoặc sẵn sàng


![os-lec19-ch02 trang 14](../assets/os-lec19-ch02/p0014.webp)


## Trang 15 — Trạng thái tiến trình
<a id="p15"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Khái niệm tiến trình
Trạng thái tiến trình


![os-lec19-ch02 trang 15](../assets/os-lec19-ch02/p0015.webp)


## Trang 16 — Khối điều khiển tiến trình (PCB: Process Control Block)
<a id="p16"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Khái niệm tiến trình
Khối điều khiển tiến trình (PCB: Process Control Block)
• Trạng thái TT
• Bộ đếm lệnh
• Các thanh ghi của CPU
• Thông tin dùng để điều phối TT
• Thông tin quản lý bộ nhớ
• Thông tin tài nguyên có thể sử
dụng
• Thông tin thống kê
• Con trỏ tới 1 PCB khác
• . . .
• Mỗi TT được thể hiện trong hệ thống bởi 1 khối điều khiển TT
• PCB: cấu trúc thông tin cho phép xác định duy nhất 1 TT


![os-lec19-ch02 trang 16](../assets/os-lec19-ch02/p0016.webp)


## Trang 17 — Khối điều khiển tiến trình (PCB: Process Control Block)
<a id="p17"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Khái niệm tiến trình
Khối điều khiển tiến trình (PCB: Process Control Block)


![os-lec19-ch02 trang 17](../assets/os-lec19-ch02/p0017.webp)


## Trang 18 — Danh sách tiến trình
<a id="p18"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Khái niệm tiến trình
Danh sách tiến trình


![os-lec19-ch02 trang 18](../assets/os-lec19-ch02/p0018.webp)


## Trang 19 — • TT đơn luồng : Là TT thực hiện chỉ 1 luồng thực thi
<a id="p19"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Khái niệm tiến trình
Tiến trình đơn luồng và tiến trình đa luồng
• TT đơn luồng : Là TT thực hiện chỉ 1 luồng thực thi
⇒ Cho phép thực hiện chỉ 1 nhiệm vụ tại 1 thời điểm
• TT đa luồng : Là TT có nhiều luồng thực thi
⇒ Cho phép thực hiện nhiều hơn 1 nhiệm vụ tại 1 thời điểm


![os-lec19-ch02 trang 19](../assets/os-lec19-ch02/p0019.webp)


## Trang 20 — •Khái niệm tiến trình •Điều phối tiến trình (Process Scheduling)
<a id="p20"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.1. Điều phối tiến trình
- Khái niệm tiến trình
- Điều phối tiến trình (Process Scheduling)
- Thao tác trên tiến trình
- Hợp tác tiến trình
- Truyền thông liên tiến trình


![os-lec19-ch02 trang 20](../assets/os-lec19-ch02/p0020.webp)


## Trang 21 — Trong hệ thống đa nhiệm
<a id="p21"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Giới thiệu
Trong hệ thống đa nhiệm
Mục đích Sử dụng tối đa thời gian của CPU
⇒ Cần có nhiều TT trong hệ thống
Vấn đề Luân chuyển CPU giữa các TT
⇒ Phải có hàng đợi cho các TT
Hệ thống 1 processor
⇒ 1 TT thực hiện
⇒ Các TT khác phải đợi tới khi CPU tự do


![os-lec19-ch02 trang 21](../assets/os-lec19-ch02/p0021.webp)


## Trang 22 — Các hàng đợi tiến trình I
<a id="p22"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Các hàng đợi tiến trình I
Hệ thống có nhiều hàng đợi dành cho TT
• Job-queue Tập các TT trong hệ thống
• Ready-Queue Tập các TT tồn tại trong bộ nhớ, đang sẵn sàng và chờ đợi để được thực hiện
• Device queues Tập các TT đang chờ đợi 1 thiết bị vào ra. Phân biệt hàng đợi cho từng thiết bị


![os-lec19-ch02 trang 22](../assets/os-lec19-ch02/p0022.webp)


## Trang 23 — Các hàng đợi tiến trình II
<a id="p23"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Các hàng đợi tiến trình II


![os-lec19-ch02 trang 23](../assets/os-lec19-ch02/p0023.webp)


## Trang 24 — Các hàng đợi tiến trình III
<a id="p24"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Các hàng đợi tiến trình III
• Các TT di chuyển giữa hàng đợi khác nhau
• TT mới tạo, được đặt trong hàng đợi sẵn sàng, và đợi cho tới khi được lựa chọn để thực hiện


![os-lec19-ch02 trang 24](../assets/os-lec19-ch02/p0024.webp)


## Trang 25 — • TT đã được chọn và đang thực hiện ①Đưa ra 1 yêu cầu vào ra -> đợi trong 1 hàng đợi thiết bị
<a id="p25"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Các hàng đợi tiến trình IV
• TT đã được chọn và đang thực hiện
①Đưa ra 1 yêu cầu vào ra -> đợi trong 1 hàng đợi thiết bị
②Tạo 1 TT con và đợi TT con kết thúc
③Hết thời gian sử dụng CPU, phải quay lại hàng đợi sẵn sàng
• Trường hợp (1&2) sau khi sự kiện chờ đợi hoàn thành,
• TT sẽ chuyển từ t/thái đợi -> t/thái sẵn sàng
• TT quay lại hàng đợi sẵn sàng
• TT tiếp tục chu kỳ (sẵn sàng, thực hiện, chờ đợi) cho tới khi kết thúc
• Xóa khỏi tất cả các hàng đợi
• PCB và tài nguyên đã cấp được giải phóng


![os-lec19-ch02 trang 25](../assets/os-lec19-ch02/p0025.webp)


## Trang 26 — Bộ điều phối (Scheduler)
<a id="p26"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Bộ điều phối (Scheduler)
Lựa chọn TT trong các hàng đợi
• Điều phối công việc (Job
scheduler; Long-term scheduler)
• Điều phối CPU (CPU scheduler;
Short-term scheduler)


![os-lec19-ch02 trang 26](../assets/os-lec19-ch02/p0026.webp)


## Trang 27 — • Chọn các TT từ hàng đợi vào được lưu trong các vùng đệm
<a id="p27"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Điều phối công việc
• Chọn các TT từ hàng đợi vào được lưu trong các vùng đệm
(đĩa từ) và đưa vào bộ nhớ để thực hiện
• Thực hiện không thường xuyên (đơn vị giây/phút)
• Điều khiển mức độ đa chương trình (số TT trong bộ nhớ)
• Khi mức độ đa chương trình ổn định, điều phối công việc được gọi chỉ khi có TT rời khỏi hệ thống


![os-lec19-ch02 trang 27](../assets/os-lec19-ch02/p0027.webp)


## Trang 28 — • Vấn đề lựa chọn công việc (điều phối) • Xét chương trình sau
<a id="p28"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Điều phối công việc
• Vấn đề lựa chọn công việc (điều phối)
• Xét chương trình sau
IO
IO
CPU


![os-lec19-ch02 trang 28](../assets/os-lec19-ch02/p0028.webp)


## Trang 29 — • Vấn đề lựa chọn công việc (điều phối) • TT thiên về vào/ra: ít thời gian CPU • VD: Các chương trình đồ họa
<a id="p29"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Điều phối công việc
• Vấn đề lựa chọn công việc (điều phối)
• TT thiên về vào/ra: ít thời gian CPU
• VD: Các chương trình đồ họa


![os-lec19-ch02 trang 29](../assets/os-lec19-ch02/p0029.webp)


## Trang 30 — • Vấn đề lựa chọn công việc (điều phối) • TT thiên về tính toán: nhiều thời gian CPU • VD: Các chương trình toán học…
<a id="p30"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Điều phối công việc
• Vấn đề lựa chọn công việc (điều phối)
• TT thiên về tính toán: nhiều thời gian CPU
• VD: Các chương trình toán học…


![os-lec19-ch02 trang 30](../assets/os-lec19-ch02/p0030.webp)


## Trang 31 — • Vấn đề lựa chọn công việc (điều phối) • Cần lựa chọn lẫn cả 2 loại TT ⇒ tt vào ra: hàng đợi sẵn sàng rỗng, lãng phí CPU
<a id="p31"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Điều phối công việc
• Vấn đề lựa chọn công việc (điều phối)
• Cần lựa chọn lẫn cả 2 loại TT
⇒ tt vào ra: hàng đợi sẵn sàng rỗng, lãng phí CPU
⇒ tt tính toán: hàng đợi thiết bị rỗng, lãng phí thiết bị
Nếu đầu vào là các Job như sau
I/O Heavy CPU
Heavy


![os-lec19-ch02 trang 31](../assets/os-lec19-ch02/p0031.webp)


## Trang 32 — • Job scheduler sẽ sắp xếp lại vị trí các Job rồi gửi sang Process Scheduler
<a id="p32"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Điều phối công việc
• Job scheduler sẽ sắp xếp lại vị trí các Job rồi gửi sang Process
Scheduler


![os-lec19-ch02 trang 32](../assets/os-lec19-ch02/p0032.webp)


## Trang 33 — Điều phối CPU
<a id="p33"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Điều phối CPU
• Lựa chọn 1 TT từ hàng đợi các TT đang sẵn sàng thực hiện và phân phối CPU cho nó
• Được thực hiện thường xuyên (VD: 100ms/lần)
• TT thực hiện vài ms rồi thực hiện vào/ra
• Lựa chọn TT mới, đang sẵn sàng
• Phải thực hiện nhanh
• 10ms để quyết định ⇒10/(110)=9% thời gian CPU lãng phí
• Vấn đề luân chuyển CPU từ TT này -> TT khác
• Phải lưu t/thái của TT cũ (PCB) và khôi phục t/thái cho TT mới
• Thời gian luân chuyển là lãng phí
• Có thể được hỗ trợ bởi phần cứng
• Vấn đề lựa chọn TT (điều phối CPU)


![os-lec19-ch02 trang 33](../assets/os-lec19-ch02/p0033.webp)


## Trang 34 — Chuyển ngữ cảnh (context switch)
<a id="p34"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Chuyển ngữ cảnh (context switch)
• Chuyển CPU từ TT này -> TT khác (hoán đổi TT thực hiện)
• Thực hiện khi xuất hiện tín hiệu ngắt (ngắt thời gian) hoặc TT đưa ra lời gọi hệ thống (thực hiện vào/ra)
• Lưu đồ của chuyển CPU giữa các TT(Silberschatz 2002)


![os-lec19-ch02 trang 34](../assets/os-lec19-ch02/p0034.webp)


## Trang 35 — Hoán chuyển tiến trình (Medium-term scheduler)
<a id="p35"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.2. Điều phối tiến trình
Hoán chuyển tiến trình (Medium-term scheduler)
• Nhiệm vụ
• Đưa TT ra khỏi bộ nhớ (làm giảm mức độ đa chương trình)
• Sau đó đưa TT quay trở lại (có thể ở vị trí khác) và tiếp tục thực hiện
• Mục đích: Giải phóng vùng nhớ, tạo vùng nhớ tự do rộng hơn


![os-lec19-ch02 trang 35](../assets/os-lec19-ch02/p0035.webp)


## Trang 36 — • Khái niệm tiến trình • Điều phối tiến trình (Process Scheduling)
<a id="p36"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.3. Thao tác trên tiến trình
- Khái niệm tiến trình
- Điều phối tiến trình (Process Scheduling)
- Thao tác trên tiến trình
- Hợp tác tiến trình
- Truyền thông liên tiến trình


![os-lec19-ch02 trang 36](../assets/os-lec19-ch02/p0036.webp)


## Trang 37 — •Tạo tiến trình
<a id="p37"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.3. Thao tác trên tiến trình
•Tạo tiến trình
•Kết thúc tiến trình
Thao tác trên tiến trình


![os-lec19-ch02 trang 37](../assets/os-lec19-ch02/p0037.webp)


## Trang 38 — •TT có thể tạo nhiều TT mới cùng hoạt động
<a id="p38"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.3. Thao tác trên tiến trình
•TT có thể tạo nhiều TT mới cùng hoạt động
(CreateProcess(), fork())
•TT tạo: TT cha
•TT được tạo: TT con
•TT con có thể tạo TT con khác ⇒Cây tiến trình
Tạo tiến trình


![os-lec19-ch02 trang 38](../assets/os-lec19-ch02/p0038.webp)


## Trang 39 — •Ví dụ: Cây tiến trình trên HĐH Solaris
<a id="p39"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.3. Thao tác trên tiến trình
•Ví dụ: Cây tiến trình trên HĐH Solaris
Cây tiến trình


![os-lec19-ch02 trang 39](../assets/os-lec19-ch02/p0039.webp)


## Trang 40 — •Vấn đề phân phối tài nguyên
<a id="p40"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.3. Thao tác trên tiến trình
•Vấn đề phân phối tài nguyên
• TT con lấy từ HĐH
• TT con lấy từ TT cha
•Tất cả
•Một phần của TT cha (ngăn ngừa việc tạo quá nhiều TT con)
•Vấn đề thực hiện
• TT cha tiếp tục thực hiện đồng thời với TT con
• TT cha đợi TT con kết thúc
Tạo tiến trình


![os-lec19-ch02 trang 40](../assets/os-lec19-ch02/p0040.webp)


## Trang 41 — •Hoàn thành câu lệnh cuối và yêu cầu HĐH
<a id="p41"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.3. Thao tác trên tiến trình
•Hoàn thành câu lệnh cuối và yêu cầu HĐH xóa nó (exit)
• Gửi trả dữ liệu tới TT cha
• Các tài nguyên đã cung cấp được trả lại hệ thống
•TT cha có thể kết thúc sự thực hiện của TT con
• TT cha phải biết định danh TT con ⇒ TT con phải gửi định danh cho TT cha khi được khởi tạo
Kết thúc tiến trình


![os-lec19-ch02 trang 41](../assets/os-lec19-ch02/p0041.webp)


## Trang 42 — •TT cha kết thúc TT con khi
<a id="p42"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.3. Thao tác trên tiến trình
•TT cha kết thúc TT con khi
• TT con sử dụng vượt quá mức tài nguyên được cấp
• Nhiệm vụ cung cấp cho TT con không còn cần thiết nữa
• TT cha kết thúc và HĐH không cho phép TT con tồn tại khi
TT cha kết thúc
⇒Cascading termination. VD: kết thúc hệ thống
Kết thúc tiến trình (tiếp.)


![os-lec19-ch02 trang 42](../assets/os-lec19-ch02/p0042.webp)


## Trang 43 — • CreateProcess(. . .)
<a id="p43"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.3. Thao tác trên tiến trình
• CreateProcess(. . .)
• LPCTSTR Tên của chương trình được thực hiện
• LPTSTR Tham số dòng lệnh
• LPSECURITY_ATTRIBUTES Thuộc tính an ninh t/trình
• LPSECURITY_ATTRIBUTES Thuộc tính an ninh luồng
• BOOL Cho phép kế thừa các thẻ thiết bị (TRUE/FALSE)
• DWORD Cờ tạo tiến trình (VD CREATE_NEW_CONSOLE)
• LPVOID Trỏ tới khối môi trường
• LPCTSTR Đường dẫn đầy đủ đến chương trình
• LPSTARTUPINFO Cấu trúc thông tin cho tiến trình mới
• LPPROCESS_INFORMATION Thông tin về tiến trình mới
Một số hàm với tiến trình trong WIN32 API Library Kernel32.lib
DLL Kernel32.dll


![os-lec19-ch02 trang 43](../assets/os-lec19-ch02/p0043.webp)


## Trang 44 — Một sốhàm với tiến trình trong WIN32 API (tiếp)
<a id="p44"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.3. Thao tác trên tiến trình
• TerminateProcess(HANDLE hProcess, UINT uExitCode)
• hProcess Thẻ tiến trình bị kết thúc đóng
• uExitCode Mã kết thúc tiến trình
• WaitForSingleObject(HANDLE hHandle, DWORD dwMs)
• hHandle Thẻ đối tượng
• dwMs Thời gian chờ đợi (INFINITE)
Một số hàm với tiến trình trong WIN32 API (tiếp)


![os-lec19-ch02 trang 44](../assets/os-lec19-ch02/p0044.webp)


## Trang 45 — •Khái niệm tiến trình •Điều phối tiến trình (Process Scheduling)
<a id="p45"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.4. Hợp tác tiến trình
- Khái niệm tiến trình
- Điều phối tiến trình (Process Scheduling)
- Thao tác trên tiến trình
- Hợp tác tiến trình
- Truyền thông liên tiến trình


![os-lec19-ch02 trang 45](../assets/os-lec19-ch02/p0045.webp)


## Trang 46 — •Các TT tuần tự
<a id="p46"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.4. Hợp tác tiến trình
•Các TT tuần tự
• Điểm bắt đầu của TT này nằm sau điểm kết thúc của TT kia
•Các TT song song
• Điểm bắt đầu của TT này nằm giữa điểm bắt đầu và kết thúc của TT kia
• Độc lập: Không ảnh hưởng tới hoặc bị ảnh hưởng bởi TT khác đang thực hiện trong hệ thống
• Có hợp tác: Ảnh hưởng tới hoặc chịu ảnh hưởng bởi TT khác đang thực hiện trong hệ thống
Phân loại tiến trình


![os-lec19-ch02 trang 46](../assets/os-lec19-ch02/p0046.webp)


## Trang 47 — •Chia sẻ thông tin
<a id="p47"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.4. Hợp tác tiến trình
• Mục đích
•Chia sẻ thông tin
•Tăng tốc độ tính toán
•Module hóa
•Tiện dụng
• Đòi hỏi cơ chế cho phép
•Truyền thông giữa các TT
•Đồng bộ hóa hoạt động của các TT
Hợp tác tiến trình


![os-lec19-ch02 trang 47](../assets/os-lec19-ch02/p0047.webp)


## Trang 48 — Bài toán người sản xuất (producer)-người tiêu thụ(consumer) I
<a id="p48"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.4. Hợp tác tiến trình
- Hệ thống gồm 2 tiến trình
- Producer sản xuất ra các sản phẩm
- Consumer tiêu thụ các sản phẩm được sản xuất ra
- Ứng dụng
- Chương trình in (producer) sản xuất ra các ký tự được tiêu thụ bởi bộ điều khiển máy in (consumer)
- Trình dịch (producer) sản xuất ra mã hợp ngữ, trình hợp ngữ
(consumer/producer) tiêu thụ mã hợp ngữ rồi sản xuất ra module đối tượng được bộ thực hiện (consumer) tiêu thụ
Bài toán người sản xuất (producer)-người tiêu thụ(consumer) I


![os-lec19-ch02 trang 48](../assets/os-lec19-ch02/p0048.webp)


## Trang 49 — • Producer và Consumer hoạt động đồng thời
<a id="p49"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.4. Hợp tác tiến trình
- Producer và Consumer hoạt động đồng thời
Sử dụng vùng đệm dùng chung (Buffer) chứa sản phẩm đượ̣c điền vào bởi Producer và được lấy ra bởi Consumer
- IN Vị trí trống kế tiếp trong vùng đệm;
- OUT Vị trí đầy đầu tiên trong vùng đệm.
- Counter Số sản phẩm trong vùng đệm
- Producer và Consumer phải đồng bộ
- Consumer không cố gắng tiêu thụ sản phẩm chưa được sản xuất
Bài toán người sản xuất (producer)-người tiêu thụ(consumer) II


![os-lec19-ch02 trang 49](../assets/os-lec19-ch02/p0049.webp)


## Trang 50 — • Vùng đệm dung lượng vô hạn
<a id="p50"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.4. Hợp tác tiến trình
- Vùng đệm dung lượng vô hạn
- Khi Buffer rỗng, Consumer phải đợi
- Producer không phải đợi khi đặt sản phẩm vào buffer
- Vùng đệm dung lượng hữu hạn
- Khi Buffer rỗng, Consumer phải đợi
- Producer phải đợi nếu vùng đệm đầy
Bài toán người sản xuất (producer)-người tiêu thụ(consumer) III


![os-lec19-ch02 trang 50](../assets/os-lec19-ch02/p0050.webp)


## Trang 51 — Bài toán người sản xuất (producer)-người tiêu thụ(consumer) II
<a id="p51"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.4. Hợp tác tiến trình
Bài toán người sản xuất (producer)-người tiêu thụ(consumer) II
Producer
Consumer
while(1) {
/*produce an item in nextProduced*/
while (Counter == BUFFER_SIZE) ; /*do nothing*/
Buffer[IN] = nextProduced;
IN = (IN + 1) % BUFFER_SIZE;
Counter++;
}
while(1){
while(Counter == 0) ; /*do nothing*/
nextConsumed = Buffer[OUT];
OUT =(OUT + 1) % BUFFER_SIZE;
Counter--; /*consume the item in nextConsumed*/
}


![os-lec19-ch02 trang 51](../assets/os-lec19-ch02/p0051.webp)


## Trang 52 — •Khái niệm tiến trình •Điều phối tiến trình (Process Scheduling)
<a id="p52"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
- Khái niệm tiến trình
- Điều phối tiến trình (Process Scheduling)
- Thao tác trên tiến trình
- Hợp tác tiến trình
- Truyền thông liên tiến trình


![os-lec19-ch02 trang 52](../assets/os-lec19-ch02/p0052.webp)


## Trang 53 — Mô hình bộ nhớ dùng chung
<a id="p53"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
- Mô hình bộ nhớ dùng chung
- Các TT chia sẻ vùng nhớ chính
- Mã cài đặ̆t được viết tường minh bởi người lập trình ứng dụng
- Ví dụ: Bài toán Producer-Consumer
- Mô hình truyền thông liên TT (Interprocess communication)
- Là cơ chế cho phép các TT truyền thông và đồng bộ các hoạt động
- Thường được sử dụng trong các hệ phân tán khi các TT truyền thông nằm trên các máy khác nhau
(chat)
- Đảm bảo bởi hệ thống truyền thông điệp
Trao đổi giữa các tiến trình


![os-lec19-ch02 trang 53](../assets/os-lec19-ch02/p0053.webp)


## Trang 54 — • Cho phép các TT trao đổi với nhau không qua sử dụng các
<a id="p54"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
- Cho phép các TT trao đổi với nhau không qua sử dụng các biến dùng chung
- Yêu cầu 2 thao tác cơ bản
- Send (msg) Các msg có kích thước cố định hoặc thay đổi
- Cố định : dễ cài đặt mức hệ thống, nhiệm vụ lập trình khó
- Thay đổi: cài đặt mức hệ thống phức tạp, lập trình đơ̛n giản
- Receive (msg)
- Nếu 2 TT P và Q muốn trao đổi, chúng cần
- Thiết lập 1 liên kết truyền thông (vật lý/logic) giữa chúng
- Trao đổi các messages nhờ các thao tác send/receive
Hệ thống truyền thông điệp


![os-lec19-ch02 trang 54](../assets/os-lec19-ch02/p0054.webp)


## Trang 55 — Hệ thống truyền thông điệp và bài toán Producer consumer
<a id="p55"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
Hệ thống truyền thông điệp và bài toán Producer consumer


![os-lec19-ch02 trang 55](../assets/os-lec19-ch02/p0055.webp)


## Trang 56 — •Các vấn đề cài đặt
<a id="p56"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
•Các vấn đề cài đặt
•Các liên kết được thiết lập như thế nào?
•Một liên kết có thể dùng cho nhiều hơn 2 TT?
•Bao nhiêu liên kết có thể tồn tại giữa mọi cặp TT?
•Kích thước thông báo mà liên kết chấp nhận cố định/thay đổi?
•Liên kết một hay hai chiều?
Hệ thống truyền thông điệp


![os-lec19-ch02 trang 56](../assets/os-lec19-ch02/p0056.webp)


## Trang 57 — • Các TT phải gọi tên TT nhận/gửi một cách tường minh
<a id="p57"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
• Các TT phải gọi tên TT nhận/gửi một cách tường minh
• send (P, message) - gửi 1 thống báo tới TT P
• receive(Q, message) - nhận 1 thông báo từ TT Q
• Tính chất của liên kết truyền thông
• Được thiết lập tự động
• 1 liên kết gắn chỉ với cặp TT truyền thông
• Chỉ tồn tại 1 liên kết giữa cặp TT
• Liên kết có thể là 1 chiều, nhưng thường 2 chiều
Truyền thông trực tiếp


![os-lec19-ch02 trang 57](../assets/os-lec19-ch02/p0057.webp)


## Trang 58 — • Các thông điệp được gửi/nhận tới/từ các hòm thư (mailboxes), cổng (ports)
<a id="p58"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
• Các thông điệp được gửi/nhận tới/từ các hòm thư (mailboxes), cổng (ports)
• Mỗi hòm thư có định danh duy nhất
• Các TT có thể trao đổi nếu chúng dùng chung hòm thư
• Tính chất các liên kết
• Được thiết lập chỉ khi các TT dùng chung hòm thư
• 1 liên kết có thể được gắn với nhiều TT
• Mỗi cặp TT có thể dùng chung nhiều liên kết truyền thông
• Liên kết có thể 1 hay 2 chiều
• Các thao tác
• Tạo hòm thư
• Gửi/nhận thông báo qua hòm thư
• send(A, msg): Gửi 1 msg tới hòm thư A
• receive(A, msg): Nhậ̂n 1 msg từ hòm thư A
• Hủy bỏ hòm thư
Truyền thông gián tiếp


![os-lec19-ch02 trang 58](../assets/os-lec19-ch02/p0058.webp)


## Trang 59 — •Truyền thông điệp có thể phải chờ đợi (blocking), hoặc không chờ
<a id="p59"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
• Truyền thông điệp có thể phải chờ đợi (blocking), hoặc không chờ đợi (non blocking)
• Blocking Truyền thông đồng bộ
• Non-blocking Truyền thông không đồng bộ
• Các thủ tục send() và receive() có thể phải chờ đợi hoặc không
• Blocking send TT gửi thông báo và đợi cho tới khi msg được nhận bởi
TT nhận hoặc bởi hòm thư
• Non-blocking send TT gửi thông báo và tiếp tục làm việc
• Blocking receive TT nhận phải đợi cho tới khi có thông điệp
• Non-blocking receive TT nhận trả về hoặc 1 thông điệp có giá trị, hoặc
1 giá trị null
Vấn đề đồng bộ hoá


![os-lec19-ch02 trang 59](../assets/os-lec19-ch02/p0059.webp)


## Trang 60 — • Các thông điệp trao đổi giữa các TT
<a id="p60"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
- Các thông điệp trao đổi giữa các TT
được lưu trong hàng đợi tạm thời
(buffer)
Vùng đệm


![os-lec19-ch02 trang 60](../assets/os-lec19-ch02/p0060.webp)


## Trang 61 — • Hàng đợi có thể được cài đặt theo khả năng chứa
<a id="p61"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
- Hàng đợi có thể được cài đặt theo khả năng chứa
- 0 (Zero capacity): Độ dài hàng đợi là 0
- Không tồn tại thông điệp trong đường liên kết ⇒ Sender phải đợi cho tới khi thông điệp được nhận
- Có giới hạn(Bound capacity)
- Hàng đợi có độ dài n ⇒ chứa nhiều nhất n thông điệp
- Nếu hàng đợi không đầy, thông điệp sẽ được lưu vào trong vùng đệm và Sender tiếp tục bình thường
- Nếu hàng đợi đầy, sender phải đợi cho tới khi có chỗ trống
- Không giới hạn (Unbound capacity)
- Sender không bao giờ phải đợi
Vùng đệm


![os-lec19-ch02 trang 61](../assets/os-lec19-ch02/p0061.webp)


## Trang 62 — Windows XP Truyền thông điệp giữa các tiến trình
<a id="p62"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
Windows XP Truyền thông điệp giữa các tiến trình


![os-lec19-ch02 trang 62](../assets/os-lec19-ch02/p0062.webp)


## Trang 63 — Được xem như đầu mút cho truyền thô̂ng, qua đó các ứng dụng gửi/nhận dữ liệu qua mạng
<a id="p63"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
- Được xem như đầu mút cho truyền thô̂ng, qua đó các ứng dụng gửi/nhận dữ liệu qua mạng
- Truyền thông thực hiện giữa các cặp Sockets
- Bao gồm cặp địa chỉ IP và cổng. Ví dụ: 161.25.19.8:1625
- Địa chỉ IP: Địa chỉ của máy trong mạng
- Cổng (port): Định danh TT tham gia trao đổi trên máy
- Các loại sockets
- Stream Socket: Dựa trê̂n TCP/IP →Truyền dữ liệu tin cậy
- Datagram Socket: Dựa trên UDP/IP →Truyền dữ liệu không tin cậ̂y
- Win32 API: Winsock
- Windows Sockets Application Programming Interface
Truyền thông trong hệ thống Client-Server với Socket


![os-lec19-ch02 trang 63](../assets/os-lec19-ch02/p0063.webp)


## Trang 64 — Thiết lập quá trình trao đổi dữ liệu
<a id="p64"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
Thiết lập quá trình trao đổi dữ liệu


![os-lec19-ch02 trang 64](../assets/os-lec19-ch02/p0064.webp)


## Trang 65 — Một số hàm trong Winsock API 32
<a id="p65"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
Một số hàm trong Winsock API 32
socket()Tạo socket truyền dữ liệu
bind() Định danh cho socket vừa tạo (gán cho một cổng) listen() Lắng nghe một kết nối accept() Chấp nhận một kết nối connect() kết nối với server.
send() Gửi dữ liệu với stream socket.
sendto() Gửi dữ liệu với datagram socket.
receive() Nhận dữ liệu với stream socket.
recvfrom() Nhận dữ liệu với datagram socket.
closesocket() Kết thúc một socket đã tồn tại.
..........


![os-lec19-ch02 trang 65](../assets/os-lec19-ch02/p0065.webp)


## Trang 66 — Bài tập
<a id="p66"></a>

Chương 2 Quản lí tiến trình
1. Tiến trình
1.5. Truyền thông liên tiến trình
Bài tập
Sử dụng Winsock xây dựng chương trình Client-Server
Chương trình Chat.
..........


![os-lec19-ch02 trang 66](../assets/os-lec19-ch02/p0066.webp)


## Trang 67 — ①Tiến trình
<a id="p67"></a>

Chương 2 Quản lí tiến trình
①Tiến trình
②Luồng (Thread)
③Điều phối CPU
④Tài nguyên găng và điều độ tiến trình
⑤Bế tắc và xử lý bế tắc


![os-lec19-ch02 trang 67](../assets/os-lec19-ch02/p0067.webp)


## Trang 68 — •Giới thiệu •Mô hình đa luồng
<a id="p68"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
•Giới thiệu
•Mô hình đa luồng
•Cài đặt luồng với Windows
•Vấn đề đa luồng


![os-lec19-ch02 trang 68](../assets/os-lec19-ch02/p0068.webp)


## Trang 69 — •Tính toán trên vector kích thước lớn
<a id="p69"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
•Tính toán trên vector kích thước lớn
For (k = 0;k < n;k++) {
a[k] = b[k]*c[k];
}
Với hệ thống nhiều vi xử lý
Ví dụ: Tính toán trên vector


![os-lec19-ch02 trang 69](../assets/os-lec19-ch02/p0069.webp)


## Trang 70 — Ví dụ: Chat
<a id="p70"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Ví dụ: Chat
While (1) {
ReadLine(Msg);
Send(Q,Msg);
Receive(Q,Msg);
PrintLine(Msg);
}
While (1) {
Receive(P,Msg);
PrintLine(Msg);
ReadLine(Msg);
Send(P,Msg);
}
Vấn đề nhận Msg
• Blocking Recieve
• Non-blocking Receive
Giải quyết
Thực hiện song song
Receive & Send
Tiến trình P Tiến trình Q


![os-lec19-ch02 trang 70](../assets/os-lec19-ch02/p0070.webp)


## Trang 71 — Chương trình - Tiến trình - Luồng
<a id="p71"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Chương trình - Tiến trình - Luồng
• Chương trình: Dãy lệnh, các biến,..
• Tiến trình: Chương trình đang thực hiện: Stack, t/bị, VXL,..
• Luồng: C/trình đang thực hiện trong ngữ cảnh tiến trình
• Nhiều processor → Nhiều luồng, mỗi luồng trên một VXL
• Khác nhau về giá trị các thanh ghi, nội dung stack


![os-lec19-ch02 trang 71](../assets/os-lec19-ch02/p0071.webp)


## Trang 72 — Tiến trình đơn luồng và đa luồng
<a id="p72"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Tiến trình đơn luồng và đa luồng
• HĐH truyền thống (MS-DOS, UNIX)
• TT có 1 luồng điều khiển (heavyweight process)
• HĐH hiện nay (Windows, Linux)
• TT có thể gồm nhiều luồng
• Có thể thực hiện nhiều nhiệm vụ tại 1 thời điểm


![os-lec19-ch02 trang 72](../assets/os-lec19-ch02/p0072.webp)


## Trang 73 — Ví dụ: Word processor (Tanenbaum 2001)
<a id="p73"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Ví dụ: Word processor (Tanenbaum 2001)


![os-lec19-ch02 trang 73](../assets/os-lec19-ch02/p0073.webp)


## Trang 74 — • Là đơn vị sử dụng CPU cơ bản, gồm • Định danh luồng (ID Thread)
<a id="p74"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Khái niệm luồng
• Là đơn vị sử dụng CPU cơ bản, gồm
• Định danh luồng (ID Thread)
• Bộ đếm chương trình (Program Counter)
• Tập các thanh ghi (Registers)
• Không gian stack
• Chia sẻ cùng các luồng khác trong cùng 1 TT
• Đoạn mã lệnh
• Đoạn dữ liệu (đối tượng toàn cục)
• Các tài nguyên HĐH khác (file đang mở)
• Các luồng có thể thực hiện cùng đoạn mã với ngữ cảnh (Tập thanh ghi, Bộ đếm chương trình, stack) khác nhau
• Còn được gọi là TT nhẹ (LWP: Lightweight Process)
• 1 TT có ít nhất là 1 luồng


![os-lec19-ch02 trang 74](../assets/os-lec19-ch02/p0074.webp)


## Trang 75 — Phân biệt tiến trình và luồng
<a id="p75"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Phân biệt tiến trình và luồng
TT có đoạn mã/dữ liệu/heap & các
đoạn khác
Các luồng trong phạm vi 1 TT chia sẻ
mã/dữ liệu/heap, vào/ra nhưng có
stack và tập thanh ghi riêng
Phải có ít nhất 1 luồng trong mỗi TT
Thao tác khởi tạo, luân chuyển TT tốn
kém
Bảo vệ tốt do có không gian điạ chỉ
riêng
Khi TT kết thúc, các tài nguyên được
đòi lại và các luồng phải kết thúc theo
Luồng không có đoạn dữ liệu hay heap
riêng
Luồng không đứng riêng mà nằm trong
1 TT
Có thể tồn tại nhiều luồng trong mỗi
TT. Luồng đầu là luồng chính và sở
hữu không gian stack của TT
Thao tác khởi tạo và luân chuyển luồng
không tốn kém
Không gian điạ chỉ chung, cần phải bảo vệ
Luồng kết thúc, stack của nó được thu
hồi
Luồng
Tiến trình


![os-lec19-ch02 trang 75](../assets/os-lec19-ch02/p0075.webp)


## Trang 76 — Phân biệt tiến trình và luồng
<a id="p76"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Phân biệt tiến trình và luồng


![os-lec19-ch02 trang 76](../assets/os-lec19-ch02/p0076.webp)


## Trang 77 — •Tăng tính đáp ứng với người dùng
<a id="p77"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Lợi ích của lập trình đa luồng
•Tăng tính đáp ứng với người dùng
•Chia sẻ tài nguyên
•Tính kinh tế
•Sử dụng kiến trúc nhiều vi xử lý


![os-lec19-ch02 trang 77](../assets/os-lec19-ch02/p0077.webp)


## Trang 78 — • Tăng tính đáp ứng với người dùng • Cho phép TT vẫn thực hiện ngay khi 1 phần đang chờ đợi
<a id="p78"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Lợi ích của lập trình đa luồng
• Tăng tính đáp ứng với người dùng
• Cho phép TT vẫn thực hiện ngay khi 1 phần đang chờ đợi
(block) hoặc đang thực hiện tính toán tăng cường (lengthy operation)
• Chia sẻ tài nguyên
• Các luồng chia sẻ bộ nhớ và tài nguyên của TT chứa nó
• Tốt cho các thuật toán song song (sử dụng chung các CTDL)
• Trao đổi giữa các luồng thông qua bộ nhớ dùng chung
• Cho phép 1 ứng dụng chứa nhiều luồng hoạt động trong cùng không gian địa chỉ


![os-lec19-ch02 trang 78](../assets/os-lec19-ch02/p0078.webp)


## Trang 79 — Lợi ích của lập trình đa luồng (tiếp)
<a id="p79"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Lợi ích của lập trình đa luồng (tiếp)
• Tính kinh tế
• Các thao tác khởi tạo, hủy bỏ và luân chuyển luồng ít tốn kém
• Minh họa được tính song song trên bộ đơn VXL do thời gian luân chuyển CPU nhanh (Thực tế chỉ 1 luồng thực hiện)
• Sử dụng kiến trúc nhiều vi xử lý
• Các luồng chạy song song thực sự trên các bộ VXL khác nhau.


![os-lec19-ch02 trang 79](../assets/os-lec19-ch02/p0079.webp)


## Trang 80 — Lợi ích của lập trình đa luồng -> Ví dụ
<a id="p80"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Lợi ích của lập trình đa luồng -> Ví dụ
Tính toán trên vector
for (k = 0;k < n;k++) {
a[k] = b[k]*c[k];
}
void fn(a,b)
for(k = a; k < b; k ++){
a[k] = b[k] ∗ c[k];
}
void main(){
CreateThread(fn(0, n/4));
CreateThread(fn(n/4, n/2));
CreateThread(fn(n/2, 3n/4));
CreateThread(fn(3n/4, n));
}
Tính toán trên vector Mô hình đa luồng


![os-lec19-ch02 trang 80](../assets/os-lec19-ch02/p0080.webp)


## Trang 81 — Cài đặt luồng
<a id="p81"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Cài đặt luồng
Trong không gian người dùng Trong không gian nhân


![os-lec19-ch02 trang 81](../assets/os-lec19-ch02/p0081.webp)


## Trang 82 — • Quản lý các luồng được thực hiện bởi chương trình ứng dụng
<a id="p82"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Luồng người dùng (User -Level Threads)
• Quản lý các luồng được thực hiện bởi chương trình ứng dụng
• Nhân hệ thống không biết gì về sự tồn tại luồng
• Điều phối TT như 1 đơn vị duy nhất
• Gán cho mỗi TT 1 t/ thái duy nhất
• Sẵn sàng, chờ đợi, thực hiện,..
• Chương trình ứng dụng được lập trình theo mô hình đa luồng được hỗ trợ bởi thư viện luồng


![os-lec19-ch02 trang 82](../assets/os-lec19-ch02/p0082.webp)


## Trang 83 — Thư viện: POSIX Pthreads, Mach C-threads, Solaris 2 UI-threads, Win32 threads
<a id="p83"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Luồng người dùng (User -Level Threads)
• Ưu điểm
• Nhanh chóng trong tạo và quản lý luồng
• Nhược điểm
• Khi 1luồng rơi vào t/thái chờ đợi, tất cả các luồng trong cùng
TT bị chờ đợi theo
⇒Không tận dụng được ưu điểm của mô hình lập trình đa luồng
Thư viện: POSIX Pthreads, Mach C-threads, Solaris 2 UI-threads,
Win32 threads


![os-lec19-ch02 trang 83](../assets/os-lec19-ch02/p0083.webp)


## Trang 84 — • Nhân duy trì thông tin về TT và các luồng • Quản lý luồng được thực hiện bởi nhân
<a id="p84"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.1. Giới thiệu
Luồng mức hệ thống (Kernel - Level threads)
• Nhân duy trì thông tin về TT và các luồng
• Quản lý luồng được thực hiện bởi nhân
• Không tồn tại các mã quản lý luồng trong ứng dụng
• Điều phối luồng được thực hiện bởi nhân, dựa trên các luồng
• Nhược điểm:
• Chậm trong tạo và quản lý luồng
• Ưu điểm:
• 1 luồng chờ đợi vào ra, không ảnh hưởng tới luồng khác
• Trong môi trường đa VXL, nhân có thể điều phối các luồng cho các VXL khác nhau
• HĐH: Windows NT/2000/XP, Linux, OS/2,..


![os-lec19-ch02 trang 84](../assets/os-lec19-ch02/p0084.webp)


## Trang 85 — •Giới thiệu •Mô hình đa luồng
<a id="p85"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.2.Mô hình đa luồng
•Giới thiệu
•Mô hình đa luồng
•Cài đặt luồng với Windows
•Vấn đề đa luồng


![os-lec19-ch02 trang 85](../assets/os-lec19-ch02/p0085.webp)


## Trang 86 — • Nhiều hệ thống hỗ trợ cả luồng mức người dùng và luồng mức hệ thống ⇒ Nhiều mô hình đa luồng khác nhau
<a id="p86"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.2. Mô hình đa luồng
Giới thiệu
• Nhiều hệ thống hỗ trợ cả luồng mức người dùng và luồng mức hệ thống ⇒ Nhiều mô hình đa luồng khác nhau


![os-lec19-ch02 trang 86](../assets/os-lec19-ch02/p0086.webp)


## Trang 87 — • Ánh xạ nhiều luồng mức người dùng ->1 luồng mức hệ thống • Quản lý luồng được thực hiện trong
<a id="p87"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.2. Mô hình đa luồng
Mô hình nhiều-một
• Ánh xạ nhiều luồng mức người dùng
->1 luồng mức hệ thống
• Quản lý luồng được thực hiện trong
không gian người dùng
• Hiệu quả
• Cho phép tạo nhiều luồng tùy ý
• Toàn bộ TT sẽ bị khóa nếu 1
luồng bị khóa
• Không thể chạy song song trên các
máy nhiều vi xử lý (Chỉ 1 luồng có
thể truy nhập nhân tại 1 thời điểm)
• Dùng trong HĐH không hỗ trợ luồng
hệ thống


![os-lec19-ch02 trang 87](../assets/os-lec19-ch02/p0087.webp)


## Trang 88 — Mô hình một-một
<a id="p88"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.2. Mô hình đa luồng
Mô hình một-một
• Ánh xạ mỗi luồng mức người dùng -> 1 luồng hệ thống
• Cho phép thực hiện luồng khác khi 1 luồng bị chờ đợi
• Cho phép chạy song song đa luồng trên máy nhiều vi xử lý
• Tạo luồng mức người dùng đòi hỏi tạo 1 luồng mức hệ thống tương ứng
• Ảnh hướng tới hiệu năng của ứng dụng
• Chi phi cao ⇒ Giới hạn số luồng được hệ thống hỗ trợ
• Được sử dụng trong Window NT/2000/XP


![os-lec19-ch02 trang 88](../assets/os-lec19-ch02/p0088.webp)


## Trang 89 — Mô hình nhiều nhiều •Nhiều luồng mức người dùng ánh xạ tới một số nhỏ luồng mức hệ thống •Số lượng luồng nhân có thể được xác
<a id="p89"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.2. Mô hình đa luồng
Mô hình nhiều nhiều
• Nhiều luồng mức người dùng ánh xạ
tới một số nhỏ luồng mức hệ thống
• Số lượng luồng nhân có thể được xác
định theo máy hoặc theo ứng dụng
• VD: Được cấp nhiều luồng nhân
hơn trên hệ thống nhiều VXL
• Có được ưu điểm của 2 mô hình trên
• Cho phép tạo nhiều luồng mức ứng
dụng theo yêu cầu
• Các luồng nhân tương ứng có thể
chạy song song trên hệ nhiều VXL
• 1 luồng bị khóa, nhân có thể cho
phép luồng khác thực hiện
• Ví dụ: UNIX


![os-lec19-ch02 trang 89](../assets/os-lec19-ch02/p0089.webp)


## Trang 90 — Cách thức để kernel liên lạc với trình q/lý luồng mức user để duy trì số lượng luồng mức nhân hợp lý được phân phối cho TT
<a id="p90"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.2. Mô hình đa luồng
Cơ chế kích hoạt bộ điều phối (scheduler activation)
Cách thức để kernel liên lạc với trình q/lý luồng mức user để duy trì số lượng luồng mức nhân hợp lý được phân phối cho TT


![os-lec19-ch02 trang 90](../assets/os-lec19-ch02/p0090.webp)


## Trang 91 — • Kết hợp nhiều-nhiều và một-một
<a id="p91"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.2. Mô hình đa luồng
Mô hình 2 mức (two-level)
- Kết hợp nhiều-nhiều
và một-một
- Ưu tiên một số
luồng cần được phục
vụ nhiều hơn.


![os-lec19-ch02 trang 91](../assets/os-lec19-ch02/p0091.webp)


## Trang 92 — •Giới thiệu •Mô hình đa luồng
<a id="p92"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.3. Cài đặt luồng với Windows
•Giới thiệu
•Mô hình đa luồng
•Cài đặt luồng với Windows
•Vấn đề đa luồng


![os-lec19-ch02 trang 92](../assets/os-lec19-ch02/p0092.webp)


## Trang 93 — Một số hàm với luồng trong WIN32 API
<a id="p93"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.3. Cài đặt luồng với Windows
Một số hàm với luồng trong WIN32 API
• HANDLE CreateThread(. . .);
• LPSECURITY_ATTRIBUTESlpThreadAttributes,
⇒Trỏ tới cấu trúc an ninh: thẻ trả về có thể được kế thừa?
• DWORD dwStackSize,
⇒Kích thước ban đầu của stack cho luồng mới
• LPTHREAD_START_ROUTINE lpStartAddress,
⇒Trỏ tới hàm được thực hiện bởi luồng mới
• LPVOID lpParameter,
⇒Trỏ tới các biến được gửi tới luồng mới (tham số của hàm)
• DWORD dwCreationFlags,
⇒Phương pháp tạo luồng
• CREATE_SUSPENDED : Luồng ở trạng thái tạm ngừng
• 0: Luồng được thực hiện ngay lập tức
• LPDWORD lpThreadId
⇒Biến ghi nhận định danh luồng mới
• Kết quả trả về: Thẻ của luồng mới hoặc giá trị NULL nếu không tạo được luồng mới


![os-lec19-ch02 trang 93](../assets/os-lec19-ch02/p0093.webp)


## Trang 94 — Ví dụ
<a id="p94"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.3. Cài đặt luồng với Windows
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
for (i=0;i < 5;i++) WaitForSingleObject(hHandles[i],INFINITE);
return 0;
}


![os-lec19-ch02 trang 94](../assets/os-lec19-ch02/p0094.webp)


## Trang 95 — Luồng trong Windows XP
<a id="p95"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.3. Cài đặt luồng với Windows
Luồng trong Windows XP
Thread bao gồm
• Thread ID
• Registers
• user stack dùng trong user mode,
kernel stack dùng trong kernel
mode.
• Vùng lưu trữ riêng được dùng bởi
các thư viện khi thực hiện (run-
time) và thư viện liên kết động
executive thread block
Kernel thread block
Thread environment block


![os-lec19-ch02 trang 95](../assets/os-lec19-ch02/p0095.webp)


## Trang 96 — •Giới thiệu •Mô hình đa luồng
<a id="p96"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.4.Vấn đề đa luồng
•Giới thiệu
•Mô hình đa luồng
•Cài đặt luồng với Windows
•Vấn đề đa luồng


![os-lec19-ch02 trang 96](../assets/os-lec19-ch02/p0096.webp)


## Trang 97 — Ví dụ
<a id="p97"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.4. Vấn đề đa luồng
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


![os-lec19-ch02 trang 97](../assets/os-lec19-ch02/p0097.webp)


## Trang 98 — Kết quả thực hiện
<a id="p98"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.4. Vấn đề đa luồng
Kết quả thực hiện


![os-lec19-ch02 trang 98](../assets/os-lec19-ch02/p0098.webp)


## Trang 99 — Thread Thread
<a id="p99"></a>

Chương 2 Quản lí tiến trình
2. Luồng
2.4. Vấn đề đa luồng
Giải thích
Kết quả thực hiện các luồng
song song phụ thuộc trật tự
truy nhập biến dùng chung giữa
chúng
Thread
T1
Thread
T2
t
x = y + 1
y = 2
y = y * 2
x = y + 1
x = y + 1


![os-lec19-ch02 trang 99](../assets/os-lec19-ch02/p0099.webp)


## Trang 100 — ①Tiến trình
<a id="p100"></a>

Chương 2 Quản lí tiến trình
①Tiến trình
②Luồng (Thread)
③Điều phối CPU
④Tài nguyên găng và điều độ tiến trình
⑤Bế tắc và xử lý bế tắc


![os-lec19-ch02 trang 100](../assets/os-lec19-ch02/p0100.webp)


## Trang 101 — •Các khái niệm cơ bản •Tiêu chuẩn điều phối
<a id="p101"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.1. Các khái niệm cơ bản
•Các khái niệm cơ bản
•Tiêu chuẩn điều phối
•Các thuật toán điều phối
•CPU Điều phối đa xử lý


![os-lec19-ch02 trang 101](../assets/os-lec19-ch02/p0101.webp)


## Trang 102 — •Hệ thống có 1 processor → Chỉ có 1 TT được thực hiện tại 1 thời điểm •TT được thực hiện (chiếm dụng VXL) cho tới khi phải chờ đợi 1 thao tác
<a id="p102"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.1. Các khái niệm cơ bản
• Hệ thống có 1 processor → Chỉ có 1 TT được thực hiện tại 1 thời điểm
• TT được thực hiện (chiếm dụng VXL) cho tới khi phải chờ đợi 1 thao tác vào ra
•Hệ đơn c/trình: CPU không được sử dụng ⇒Lãng phí
•Hệ đa c/trình: cố gắng sử dụng CPU (đang rảnh rỗi) cho các TT khác (đang chờ đợi)
•Cần nhiều TT sẵn sàng trong bộ nhớ tại 1 thời điểm
•Khi 1 TT phải chờ, HĐH lấy lại processor để phân cho TT khác
Giới thiệu


![os-lec19-ch02 trang 102](../assets/os-lec19-ch02/p0102.webp)


## Trang 103 — •Luân chuyển CPU giữa các TT → khai thác hệ thống
<a id="p103"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.1. Các khái niệm cơ bản
• Điều phối processor quan trọng với HĐH đa nhiệm
•Luân chuyển CPU giữa các TT → khai thác hệ thống hiệu quả hơn
• Điều phối processor là nền tảng trong thiết kế HĐH
Giới thiệu


![os-lec19-ch02 trang 103](../assets/os-lec19-ch02/p0103.webp)


## Trang 104 — • TT là chuỗi luân phiên giữa chu kỳ
<a id="p104"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.1. Các khái niệm cơ bản
• TT là chuỗi luân phiên giữa chu kỳ
tính toán và chờ đợi vào/ra
• Bắt đầu bởi chu kỳ tính toán
• Tiếp theo chu kỳ đợi vào/ra
• Tính toán→ đợi vào/ra → tính toán →
đợi vào/ra → . . .
• Kết thúc: Tính toán (yêu cầu hệ thống kết thúc thực hiện)
Chu kỳ thực hiện CPU - I/O


![os-lec19-ch02 trang 104](../assets/os-lec19-ch02/p0104.webp)


## Trang 105 — • Phân biệt các kiểu TT
<a id="p105"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.1. Các khái niệm cơ bản
• Phân biệt các kiểu TT
• Dựa trên sự phân bổ thời gian cho các chu kỳ CPU & vào/ra
• TT tính toán (CPU-bound process) có
vài chu kỳ CPU dài
• TT vào ra (I/0-bound process) có
nhiều chu kỳ CPU ngắn
• Để chọn giải thuật điều phối thích hợp
Chu kỳ thực hiện CPU - I/O


![os-lec19-ch02 trang 105](../assets/os-lec19-ch02/p0105.webp)


## Trang 106 — •Lựa chọn 1 trong số các TT đang sẵn sàng trong bộ nhớ và cung
<a id="p106"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.1. Các khái niệm cơ bản
• Lựa chọn 1 trong số các TT đang sẵn sàng trong bộ nhớ và cung cấp CPU cho nó
•Các TT phải sắp hàng trong hàng đợi
•Hàng đợi FIFO, Hàng đợi ưu tiên, DSLK đơn giản . . .
Bộ điều phối CPU


![os-lec19-ch02 trang 106](../assets/os-lec19-ch02/p0106.webp)


## Trang 107 — 1)thực hiện → t/thái chờ đợi (y/c vào/ra)
<a id="p107"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.1. Các khái niệm cơ bản
• Quyết định điều phối CPU xảy ra khi TT chuyển từ t/thái
1)thực hiện → t/thái chờ đợi (y/c vào/ra)
2)thực hiện → t/thái sẵn sàng (CPU → ngắt t/gian)
3)chờ đợi → t/thái sẵn sàng (hoàn thành vào/ra)
4)Sang kết thúc
• Ghi chú
• T/hợp 1&4 ⇒Đ/phối không trưng dụng (non-preemptive)
• T/hợp khác ⇒Đ/phối trưng dụng (preemptive)
Bộ điều phối CPU


![os-lec19-ch02 trang 107](../assets/os-lec19-ch02/p0107.webp)


## Trang 108 — Điều phối trưng dụng và không trưng dụng
<a id="p108"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.1. Các khái niệm cơ bản
•Điều phối không trưng dụng
• TT chiếm CPU cho tới khi chủ động giải phóng:
•Kết thúc nhiệm vụ
•Chuyển sang trạng thái chờ đợi
• Không đòi hỏi phần cứng đặc biệt (đồng hồ )
• Ví dụ: DOS, Win 3.1, Macintosh
Điều phối trưng dụng và không trưng dụng


![os-lec19-ch02 trang 108](../assets/os-lec19-ch02/p0108.webp)


## Trang 109 — •Điều phối trưng dụng
<a id="p109"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.1. Các khái niệm cơ bản
•Điều phối trưng dụng
• TT chỉ được phép thực hiện trong 1 khoảng t/gian
• Hết t/gian, ngắt t/gian xuất hiện, bộ điều vận (dispatcher) quyết định phục hồi lại TT hay chọn TT khác
• Bảo vệ CPU khỏi các TT "đói-CPU"
• Vấn đề dữ liệu dùng chung
•TT 1 đang cập nhật DL thì bị mất CPU
•TT 2, được giao CPU và đọc DL đang cập nhật
• Ví dụ: HĐH đa nhiệm WinNT, UNIX
Điều phối trưng dụng và không trưng dụng


![os-lec19-ch02 trang 109](../assets/os-lec19-ch02/p0109.webp)


## Trang 110 — Điều phối trưng dụng và không trưng dụng
<a id="p110"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.1. Các khái niệm cơ bản
Điều phối trưng dụng và không trưng dụng


![os-lec19-ch02 trang 110](../assets/os-lec19-ch02/p0110.webp)


## Trang 111 — •Các khái niệm cơ bản •Tiêu chuẩn điều phối
<a id="p111"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.2. Tiêu chuẩn điều phối
•Các khái niệm cơ bản
•Tiêu chuẩn điều phối
•Các thuật toán điều phối
•CPU Điều phối đa xử lý


![os-lec19-ch02 trang 111](../assets/os-lec19-ch02/p0111.webp)


## Trang 112 — Tiêu chuẩn điều phối I
<a id="p112"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.2. Tiêu chuẩn điều phối
Tiêu chuẩn điều phối I


![os-lec19-ch02 trang 112](../assets/os-lec19-ch02/p0112.webp)


## Trang 113 — •Công bằng
<a id="p113"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.2. Tiêu chuẩn điều phối
ØTất cả hệ thống nói chung
- Công bằng
- Chia sẻ CPU công bằng giữa các TT
- Không phải chờ đợi vô hạn
ØCác chiến lược điều phối đề ra phải được tuân thủ
ØCân bằng tải: mọi thành phần của hệ thống đều bận rộn
ØHệ thống xử lý theo lô
Tiêu chuẩn điều phối I


![os-lec19-ch02 trang 113](../assets/os-lec19-ch02/p0113.webp)


## Trang 114 — ØHệ thống xử lý theo lô
<a id="p114"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.2. Tiêu chuẩn điều phối
ØHệ thống xử lý theo lô
ØSử dụng CPU (Lớn nhất)
ØMục đích của điều độ là làm CPU hoạt động nhiều nhất có thể
ØĐộ sử dụng CPU thay đổi từ 40% (hệ thống tải nhẹ) đến 90%
(hệ thống tải nặng).
ØThông lượng (throughput) (Lớn nhất)
ØSố lượng TT hoàn thành trong 1 đơn vị thời gian
ØCác TT dài: 1 TT/giờ
ØCác TT ngắn: 10 TT/giây
Tiêu chuẩn điều phối I


![os-lec19-ch02 trang 114](../assets/os-lec19-ch02/p0114.webp)


## Trang 115 — ØHệ thống xử lý theo lô •Thời gian hoàn thành (Nhỏ nhất)
<a id="p115"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.2. Tiêu chuẩn điều phối
ØHệ thống xử lý theo lô
•Thời gian hoàn thành (Nhỏ nhất)
•Khoảng t/gian từ thời điểm gửi đến hệ thống tới khi TT kết thúc. Gồm các khoảng t/gian chờ đợi
•để đưa TT vào bộ nhớ
•trong hàng đợi sẵn sàng
•trong hàng đợi thiết bị
•thực hiện thực tế
Tiêu chuẩn điều phối I


![os-lec19-ch02 trang 115](../assets/os-lec19-ch02/p0115.webp)


## Trang 116 — •Thời gian chờ đợi (Nhỏ nhất)
<a id="p116"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.2. Tiêu chuẩn điều phối
ØHệ thống xử lý theo lô
•Thời gian chờ đợi (Nhỏ nhất)
•Tổng t/gian chờ trong hàng đợi sẳn sàng
•(Giải thuật điều độ CPU không ảnh hưởng tới các TT đang thực hiện hay đang đợi thiết bị vào ra)
Tiêu chuẩn điều phối I


![os-lec19-ch02 trang 116](../assets/os-lec19-ch02/p0116.webp)


## Trang 117 — ØHệ thống tương tác
<a id="p117"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.2. Tiêu chuẩn điều phối
ØHệ thống tương tác
ØNhanh chóng phản hồi yêu cầu của người dùng
ØThời gian đáp ứng (Nhỏ nhất)
ØTừ lúc gửi câu hỏi cho tới khi câu trả lời đầu tiên được tạo ra
ØTT có thể tạo kết quả ra từng phần
ØTT vẫn tiếp tục tính toán kết quả mới trong khi kết quả cũ được gửi tới người dùng
Tiêu chuẩn điều phối I


![os-lec19-ch02 trang 117](../assets/os-lec19-ch02/p0117.webp)


## Trang 118 — ØHệ thống thời gian thực
<a id="p118"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.2. Tiêu chuẩn điều phối
ØHệ thống thời gian thực
ØKịp thời hạn mà không mất mát dữ liệu
ØCó khả năng dự đoán được việc giảm hiệu năng trong hệ thống đa phương tiện
Tiêu chuẩn điều phối I


![os-lec19-ch02 trang 118](../assets/os-lec19-ch02/p0118.webp)


## Trang 119 — •Các khái niệm cơ bản •Tiêu chuẩn điều phối
<a id="p119"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
•Các khái niệm cơ bản
•Tiêu chuẩn điều phối
•Các thuật toán điều phối
•CPU Điều phối đa xử lý
• Giả thiết: Các TT chỉ có 1 chu kỳ tính toán (ms)
• Đo đạc: Thời gian chờ đợi trung bình


![os-lec19-ch02 trang 119](../assets/os-lec19-ch02/p0119.webp)


## Trang 120 — • Nguyên tắc: TT được quyền sử dụng CPU theo trình tự xuất hiện
<a id="p120"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
• Nguyên tắc: TT được quyền sử dụng CPU theo trình tự xuất hiện
TT sở hữu CPU tới khi kết thúc hoặc chờ đợi vào/ra
Đến trước phục vụ trước (FCFS: First Come, First Served)


![os-lec19-ch02 trang 120](../assets/os-lec19-ch02/p0120.webp)


## Trang 121 — • Nguyên tắc: TT được quyền sử dụng CPU theo trình tự xuất hiện
<a id="p121"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
• Nguyên tắc: TT được quyền sử dụng CPU theo trình tự xuất hiện
TT sở hữu CPU tới khi kết thúc hoặc chờ đợi vào/ra
• Ví dụ
• Đặc điểm
• Đơn giản, dễ thực hiện
• TT ngắn phải chờ đợi như TT dài
•Nếu P1 thực hiện sau cùng ?
Đến trước phục vụ trước (FCFS: First Come, First Served)


![os-lec19-ch02 trang 121](../assets/os-lec19-ch02/p0121.webp)


## Trang 122 — • Nguyên tắc: Mỗi TT lưu trữ thời gian của chu kỳ sử dụng CPU tiếp theo
<a id="p122"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
• Nguyên tắc: Mỗi TT lưu trữ thời gian của chu kỳ sử dụng CPU tiếp theo
• TT có thời gian sử dụng CPU ngắn nhất sẽ sở hữu CPU
• 2 phương pháp
•Không trưng dụng CPU
•Có trưng dụng CPU (SRTF: Shortest Remaining Time
First)
• Ví dụ
Công việc ngắn trước (SJF: Shortest Job First)


![os-lec19-ch02 trang 122](../assets/os-lec19-ch02/p0122.webp)


## Trang 123 — • Mỗi TT gắn với 1 sô hiệu ưu tiên (số nguyên)
<a id="p123"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
• Mỗi TT gắn với 1 sô hiệu ưu tiên (số nguyên)
• CPU sẽ được phân phối cho TT có độ ưu tiên cao nhất
• SJF: độ ưu tiên gắn liền với thời gian thực hiện
• 2 phương pháp
• Không trưng dụng CPU
• Có trưng dụng CPU
• Ví dụ
Điều phối có ưu tiên (Priority Scheduling)


![os-lec19-ch02 trang 123](../assets/os-lec19-ch02/p0123.webp)


## Trang 124 — • Nguyên tắc
<a id="p124"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
• Nguyên tắc
• Mỗi TT được cấp 1 lượng tử t/gian τ để thực hiện
• Khi hết t/gian, TT bị trưng dụng processor và được đưa vào cuối hàng đợi sẵn sàng
• Nếu có n TT, t/gian chờ đợi nhiều nhất (n − 1) τ
Vòng tròn (RR: Round Robin Scheduling)


![os-lec19-ch02 trang 124](../assets/os-lec19-ch02/p0124.webp)


## Trang 125 — •Ví dụ
<a id="p125"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
•Ví dụ
Lượng tử thời gian τ = 4
•Vấn đề: Lựa chọn lượng tử t/gian τ
• τ lớn: FCFS
• τ nhỏ: Hay phải luân chuyển CPU
• Thông thường τ = 10-100ms
Vòng tròn (RR: Round Robin Scheduling)


![os-lec19-ch02 trang 125](../assets/os-lec19-ch02/p0125.webp)


## Trang 126 — Vòng tròn (RR: Round Robin Scheduling)
<a id="p126"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
Vòng tròn (RR: Round Robin Scheduling)


![os-lec19-ch02 trang 126](../assets/os-lec19-ch02/p0126.webp)


## Trang 127 — Vòng tròn (RR: Round Robin Scheduling)
<a id="p127"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
Vòng tròn (RR: Round Robin Scheduling)


![os-lec19-ch02 trang 127](../assets/os-lec19-ch02/p0127.webp)


## Trang 128 — •Hàng đợi sẵn sàng được phân chia thành nhiều
<a id="p128"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
•Hàng đợi sẵn sàng được phân chia thành nhiều hàng đợi nhỏ
•Phổ biến nhất là foreground và back ground
•2 kiểu TT có các yêu cầu phản hồi khác nhau
•TT được ấn định cố định cho một hàng đợi
• Dựa vào tính chất như: độ ưu tiên, kiểu TT, kích thước bộ nhớ...
•Mỗi hàng đợi sử dụng thuật toán điều độ riêng
Điều phối hàng đợi đa mức (Multilevel Queue Scheduling)


![os-lec19-ch02 trang 128](../assets/os-lec19-ch02/p0128.webp)


## Trang 129 — •Cần điều phối
<a id="p129"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
•Cần điều phối
•Điều phối có trưng dụng, độ ưu tiên cố định
•TT hàng đợi độ ưu tiên thấp chỉ được thực hiện khi các hàng đợi có độ ưu tiên cao rỗng
•TT độ ưu tiên mức cao, trưng dụng TT độ ưu tiên mức thấp
•Có thể gặp tình trạng starvation
•Phân chia thời gian giữa các hàng đợi của
•TT foreground, chiếm 80% t/ gian CPU cho RR
•TT background, chiếm 20% t/ gian CPU cho FCFS
Điều phối hàng đợi đa mức (Multilevel Queue Scheduling)
Giữa các hàng đợi


![os-lec19-ch02 trang 129](../assets/os-lec19-ch02/p0129.webp)


## Trang 130 — Điều phối hàng đợi đa mức (Ví dụ)
<a id="p130"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
Điều phối hàng đợi đa mức (Ví dụ)


![os-lec19-ch02 trang 130](../assets/os-lec19-ch02/p0130.webp)


## Trang 131 — Ví dụ: Queue 1 dung RR với quantum =2
<a id="p131"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
Điều phối hàng đợi đa mức (Multilevel Queue Scheduling)
Ví dụ: Queue 1 dung RR với quantum =2
Hàng đợi 2 dùng FCFS


![os-lec19-ch02 trang 131](../assets/os-lec19-ch02/p0131.webp)


## Trang 132 — •Cho phép các TT được dịch chuyển giữa các hàng đợi •Phân chia TT theo đặc điểm sử dụng VXL
<a id="p132"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
•Cho phép các TT được dịch chuyển giữa các hàng đợi
•Phân chia TT theo đặc điểm sử dụng VXL
• Nếu dùng quá nhiều t/gian của VXL → Chuyển xuống hàng đợi có độ ưu tiên thấp
• vào ra nhiều → hàng đợi có độ ưu tiên cao
• đợi quá lâu tại hàng đợi có độ ưu tiên thấp → Chuyển lên hàng đợi độ ưu tiên cao
•Ngăn ngừa tình trạng "đói CPU"
Hàng đợi hồi tiếp đa mức (Multilevel Feedback Queue)


![os-lec19-ch02 trang 132](../assets/os-lec19-ch02/p0132.webp)


## Trang 133 — •Bộ điều phối được xây dựng dựa trên các tham số
<a id="p133"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
•Bộ điều phối được xây dựng dựa trên các tham số
• Số hàng đợi
• Thuật toán điều độ cho mỗi hàng đợi
• Điều kiện TT được chuyển lên/xuống hàng đợi có độ ưu tiên cao/thấp hơn
• Phương pháp xác định một hàng đợi khi TT cần phục vụ
Hàng đợi hồi tiếp đa mức (Multilevel Feedback Queue)


![os-lec19-ch02 trang 133](../assets/os-lec19-ch02/p0133.webp)


## Trang 134 — • Ví dụ
<a id="p134"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
• Ví dụ
Hàng đợi hồi tiếp đa mức


![os-lec19-ch02 trang 134](../assets/os-lec19-ch02/p0134.webp)


## Trang 135 — •2 cấp độ song song: TT và luồng •Phổ biến là RR
<a id="p135"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.3. Các thuật toán điều phối
•2 cấp độ song song: TT và luồng
•Phổ biến là RR
Điều phối luồng
User level thread Kernel level thread


![os-lec19-ch02 trang 135](../assets/os-lec19-ch02/p0135.webp)


## Trang 136 — •Các khái niệm cơ bản •Tiêu chuẩn điều phối
<a id="p136"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.4. Điều phối đa xử lý
•Các khái niệm cơ bản
•Tiêu chuẩn điều phối
•Các thuật toán điều phối
•CPU Điều phối đa xử lý


![os-lec19-ch02 trang 136](../assets/os-lec19-ch02/p0136.webp)


## Trang 137 — •Điều phối phức tạp hơn so với trường hợp có 1 VXL
<a id="p137"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.4. Điều phối đa xử lý
•Điều phối phức tạp hơn so với trường hợp có 1 VXL
•Vấn đề chia sẻ tải
•2 mô hình
•Đa xử lý đối xứng
•Đa xử lý không đối xứng
Vấn đề


![os-lec19-ch02 trang 137](../assets/os-lec19-ch02/p0137.webp)


## Trang 138 — • Đa xử lý không đối xứng • 1 processor chạy c/trình điều phối
<a id="p138"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.4. Điều phối đa xử lý
• Đa xử lý không đối xứng
• 1 processor chạy c/trình điều phối
• Chỉ có 1 processor truy nhập hàng đợi
• -> Có thể tắc nghẽn tại 1 processor
Vấn đề


![os-lec19-ch02 trang 138](../assets/os-lec19-ch02/p0138.webp)


## Trang 139 — • Đa xử lý đối xứng • Mỗi processor chạy c/trình điều phối riêng
<a id="p139"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.4. Điều phối đa xử lý
• Đa xử lý đối xứng
• Mỗi processor chạy c/trình điều phối riêng
• Độc lập lựa chọn TT sẵn sàng trong hàng đợi
Vấn đề


![os-lec19-ch02 trang 139](../assets/os-lec19-ch02/p0139.webp)


## Trang 140 — Đa xử lý đối xứng •Mỗi VXL có 1 hàng đợi sẵn sàng riêng •chia các TT vào hàng đợi cố định
<a id="p140"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.4. Điều phối đa xử lý
• Mỗi VXL có 1 hàng đợi sẵn sàng riêng
• chia các TT vào hàng đợi cố định
Đa xử lý đối xứng
• Nhược:Tồn tại VXL rảnh rỗi
với hàng đợi rỗng trong khi
VXL khác phải tính toán
nhiều
• Ưu: Dễ tổ chức t/hiện


![os-lec19-ch02 trang 140](../assets/os-lec19-ch02/p0140.webp)


## Trang 141 — •Ưu điểm:
<a id="p141"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.4. Điều phối đa xử lý
• Hàng đợi sẵn sàng dùng chung (Global queue)
•Ưu điểm:
• Sử dụng hiệu quả CPU
• Công bằng với các TT
Đa xử lý đối xứng
• Nhược:
• Vấn đề dùng chung cấu trúc dữ
liêu (hàng đợi) :
→ 1 TT được lựa chọn bởi 2
processors hoặc
→ 1 TT bị thất lạc trên hàng đợi


![os-lec19-ch02 trang 141](../assets/os-lec19-ch02/p0141.webp)


## Trang 142 — •Dùng cả local và global
<a id="p142"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
3.4. Điều phối đa xử lý
• Kết hợp 2 kiểu hàng đợi
Đa xử lý đối xứng
•Dùng cả local và global
queue
•Chia sẻ tải từ các hàng đợi
•Mỗi CPU làm việc với local
queue của mình


![os-lec19-ch02 trang 142](../assets/os-lec19-ch02/p0142.webp)


## Trang 143 — Bài tập
<a id="p143"></a>

Chương 2 Quản lí tiến trình
3. Điều phối CPU
•Viết chương trình mô phỏng hàng đợi hồi tiếp đa mức
Bài tập


![os-lec19-ch02 trang 143](../assets/os-lec19-ch02/p0143.webp)


## Trang 144 — ①Tiến trình
<a id="p144"></a>

Chương 2 Quản lí tiến trình
①Tiến trình
②Luồng (Thread)
③Điều phối CPU
④Tài nguyên găng và điều độ tiến trình
⑤Bế tắc và xử lý bế tắc


![os-lec19-ch02 trang 144](../assets/os-lec19-ch02/p0144.webp)


## Trang 145 — •Khái niệm tài nguyên găng
<a id="p145"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
•Khái niệm tài nguyên găng
•Phương pháp khóa trong
•Phương pháp kiểm tra và xác lập
•Kỹ thuật đèn báo
•Ví dụ về đồng bộ tiến trình
•Công cụ điều độ cấp cao


![os-lec19-ch02 trang 145](../assets/os-lec19-ch02/p0145.webp)


## Trang 146 — Chương 2 Quản lí tiến trình 4. Tài nguyên găng và điều độ tiến trình 4.1 Khái niệm tài nguyên găng
<a id="p146"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng


![os-lec19-ch02 trang 146](../assets/os-lec19-ch02/p0146.webp)


## Trang 147 — Chương 2 Quản lí tiến trình 4. Tài nguyên găng và điều độ tiến trình 4.1 Khái niệm tài nguyên găng
<a id="p147"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng


![os-lec19-ch02 trang 147](../assets/os-lec19-ch02/p0147.webp)


## Trang 148 — Chương 2 Quản lí tiến trình 4. Tài nguyên găng và điều độ tiến trình 4.1 Khái niệm tài nguyên găng
<a id="p148"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng


![os-lec19-ch02 trang 148](../assets/os-lec19-ch02/p0148.webp)


## Trang 149 — Ví dụ
<a id="p149"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1. Khái niệm tài nguyên găng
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


![os-lec19-ch02 trang 149](../assets/os-lec19-ch02/p0149.webp)


## Trang 150 — Kết quả thực hiện
<a id="p150"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng
Kết quả thực hiện


![os-lec19-ch02 trang 150](../assets/os-lec19-ch02/p0150.webp)


## Trang 151 — Thread Thread
<a id="p151"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng
Giải thích
Kết quả thực hiện các luồng
song song phụ thuộc trật tự
truy nhập biến dùng chung giữa
chúng
Thread
T1
Thread
T2
t
x = y + 1
y = 2
y = y * 2
x = y + 1
x = y + 1


![os-lec19-ch02 trang 151](../assets/os-lec19-ch02/p0151.webp)


## Trang 152 — Bài toán người sản xuất (producer)-người tiêu thụ(consumer) I Hệ thống gồm 2 TT
<a id="p152"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng
- Hệ thống gồm 2 TT
- Producer sản xuất ra các sản phẩm
- Consumer tiêu thụ các sản phẩm được sản xuất ra
- Công việc của Producer phải đồng bộ với Consumer.
- Không đưa ra sản phẩm khi hết chỗ trống
- Không lấy được sản phẩm khi chưa có
Bài toán người sản xuất (producer)-người tiêu thụ(consumer) I


![os-lec19-ch02 trang 152](../assets/os-lec19-ch02/p0152.webp)


## Trang 153 — Bài toán người sản xuất (producer)-người tiêu thụ(consumer) II
<a id="p153"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng
Bài toán người sản xuất (producer)-người tiêu thụ(consumer) II
Producer Consumer
while(1) {
/*produce an item in
nextProduced*/
while (Counter ==
BUFFER_SIZE) ;
/*do nothing*/
Buffer[IN] = nextProduced;
IN = (IN + 1) % BUFFER_SIZE;
Counter++;
}
while(1){
while(Counter == 0) ;
/*do nothing*/
nextConsumed =
Buffer[OUT];
OUT =(OUT + 1) %
BUFFER_SIZE;
Counter--; /*consume the
item in
nextConsumed*/
}
Nhận xét
• Producer sản xuất 1 sản phẩm
• Consumer tiêu thụ 1 sản phẩm
⇒Số sản phẩm còn trong Buffer không thay đổi
Dùng chung


![os-lec19-ch02 trang 153](../assets/os-lec19-ch02/p0153.webp)


## Trang 154–160 — counter- Counter Load R1, counter
<a id="p160"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng
Bài toán người sản xuất (producer)-người tiêu thụ(consumer) II counter++ counter--
Load R1,
counter
Inc R1
Store
counter,R1
Load R2,
counter
Dec R2
Store
counter,R2
counter-
- t
Load R1,counter
Load R2,counter
Dec R2
Inc R1
Store counter,R1
Counter
++
R1 = 6
counter = 4
R2 = 4
Store counter,R2


![os-lec19-ch02 trang 160](../assets/os-lec19-ch02/p0160.webp)


## Trang 161 — Định nghĩa Tài nguyên Tất cả những gì cần thiết cho thực hiện TT
<a id="p161"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng
Định nghĩa
Tài nguyên
Tất cả những gì cần thiết cho thực hiện TT
Tài nguyên găng
• Tài nguyên hạn chế về khả năng sử dụng chung
• Cần đồng thời cho nhiều TT
• Có thể là thiết bị vật lý hay dữ liệu dùng chung
Vấn đề
Dùng chung tài nguyên găng có thể dẫn đến không đảm bảo tính toàn vẹn dữ liệu
⇒ Đòi hỏi cơ chế đồng bộ hóa các TT


![os-lec19-ch02 trang 161](../assets/os-lec19-ch02/p0161.webp)


## Trang 162 — Điều kiện cạnh tranh (Race condition)
<a id="p162"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng
Điều kiện cạnh tranh (Race condition)
• Tình trạng trong đó kết quả của việc nhiều
TT cùng truy nhập tới dữ liệu dùng chung phụ thuộc vào trật tự của các truy nhập
=>Làm cho c/trình không xác định


![os-lec19-ch02 trang 162](../assets/os-lec19-ch02/p0162.webp)


## Trang 163 — Điều kiện cạnh tranh (Race condition) II •Ngăn ngừa điều kiện cạnh tranh = đồng bộ hóa (synchronize) các TT
<a id="p163"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng
Điều kiện cạnh tranh (Race condition) II
• Ngăn ngừa điều kiện cạnh tranh = đồng bộ hóa (synchronize) các TT thực hiện đồng thời
• Chỉ 1 TT truy nhập tới dữ liệu dùng chung tại 1 thời điểm
• Biến counter trong vấn đề Producer-Consumer
• Đoạn lệnh truy nhập tới dữ liệu dùng chung trong các TT phải thực hiện theo thứ tự xác định
• VD: Lệnh x←y+1 trong Thread T1
chỉ thực hiện khi cả 2 lệnh
của Thread T2
đã thực hiện xong


![os-lec19-ch02 trang 163](../assets/os-lec19-ch02/p0163.webp)


## Trang 164 — •Đoạn găng (chỗ hẹp) là đoạn c/trình sử dụng tài nguyên
<a id="p164"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng
Đoạn găng (Critical section)
• Đoạn găng (chỗ hẹp) là đoạn c/trình sử dụng tài nguyên găng
• Đoạn c/trình thực hiện truy nhập và thao tác trên dữ liệu dùng chung
• Khi có nhiều TT sử dụng tài nguyên găng thì phải điều độ
• Mục đích: đảm bảo không có quá 1 TT nằm trong đoạn găng


![os-lec19-ch02 trang 164](../assets/os-lec19-ch02/p0164.webp)


## Trang 165 — •Loại trừ lẫn nhau (Mutual Exclusion) Mỗi thời điểm, tài nguyên găng không phải phục vụ một số lượng TT vượt quá khả năng
<a id="p165"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng
Yêu cầu của chương trình điều độ
• Loại trừ lẫn nhau (Mutual Exclusion) Mỗi thời điểm, tài nguyên găng không phải phục vụ một số lượng TT vượt quá khả năng của nó
• 1 TT đang thực hiện trong đoạn găng (sử dụng tài nguyên găng) ⇒ Không một TT nào khác được quyền vào đoạn găng
• Tiến triển (Progress) Tài nguyên găng còn khả năng phục vụ và tồn tại TT muốn vào đoạn găng, thì TT đó phải được sử dụng tài nguyên găng
• Chờ đợi hữu hạn (Bounded Waiting) Nếu tài nguyên găng hết khả năng phục vụ và vẫn tồn tại TT muốn vào đoạn găng, thì
TT đó phải được xếp hàng chờ đợi và sự chờ đợi là hữu hạn


![os-lec19-ch02 trang 165](../assets/os-lec19-ch02/p0165.webp)


## Trang 166 — • Có 2 TT P1&P2 thực hiện đồng thời • Các TT dùng chung 1 tài nguyên găng
<a id="p166"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng
Quy ước
• Có 2 TT P1&P2 thực hiện đồng thời
• Các TT dùng chung 1 tài nguyên găng
• Mỗi TT đặt đoạn găng ở đầu, tiếp theo là phần còn lại
• TT phải xin phép trước khi vào đoạn găng {phần vào}
• TT khi thoát khỏi đoạn găng thực hiện {phần ra}
• Cấu trúc tổng quát của 1 TT


![os-lec19-ch02 trang 166](../assets/os-lec19-ch02/p0166.webp)


## Trang 167 — • Các công cụ cấp thấp
<a id="p167"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.1 Khái niệm tài nguyên găng
Phân loại các phương pháp
• Các công cụ cấp thấp
• Phương pháp khóa trong
• Phương pháp kiểm tra và xác lập
• Kỹ thuật đèn báo
• Các công cụ cấp cao
• Monitor


![os-lec19-ch02 trang 167](../assets/os-lec19-ch02/p0167.webp)


## Trang 168 — •Khái niệm tài nguyên găng
<a id="p168"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.2. Phương pháp khóa trong
•Khái niệm tài nguyên găng
•Phương pháp khóa trong
•Phương pháp kiểm tra và xác lập
•Kỹ thuật đèn báo
•Ví dụ về đồng bộ tiến trình
•Công cụ điều độ cấp cao


![os-lec19-ch02 trang 168](../assets/os-lec19-ch02/p0168.webp)


## Trang 169 — Nguyên tắc
<a id="p169"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.2. Phương pháp khóa trong
• Mỗi t/trình dùng 1 byte trong vùng nhớ chung làm khóa
• TT vào đoạn găng, đóng khoá (byte khóa: true)
• TT thoát khỏi đoạn găng, mở khóa (byte khóa: false)
• TT muốn vào đoạn găng: kiểm tra khóa của TT còn lại
• Đang khóa ⇒ Đợi
Đang mở ⇒ Được quyền vào đoạn găng
Nguyên tắc


![os-lec19-ch02 trang 169](../assets/os-lec19-ch02/p0169.webp)


## Trang 170 — • Share var C1,C2 Boolean // Các biến dùng chung làm khóa
<a id="p170"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.2. Phương pháp khóa trong
• Share var C1,C2 Boolean // Các biến dùng chung làm khóa
• Khởi tạo C1 = C2 = false //Tài nguyên găng đang tự do
Thuật toán điều độ
Tiến trình P1 Tiến trình P2


![os-lec19-ch02 trang 170](../assets/os-lec19-ch02/p0170.webp)


## Trang 171 — • Share var C1,C2 Boolean // Các biến dùng chung làm khóa
<a id="p171"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.2. Phương pháp khóa trong
• Share var C1,C2 Boolean // Các biến dùng chung làm khóa
• Khởi tạo C1 = C2 = false //Tài nguyên găng đang tự do
Thuật toán điều độ
Tiến trình P1 Tiến trình P2


![os-lec19-ch02 trang 171](../assets/os-lec19-ch02/p0171.webp)


## Trang 172 — •Điều độ chưa hợp lý
<a id="p172"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.2. Phương pháp khóa trong
•Điều độ chưa hợp lý
• 2 TT yêu cầu tài nguyên tại cùng 1 thời điểm
•Vấn đề loại trừ lẫn nhau (trường hợp 1)
•Vấn đề tiến triển (trường hợp 2)
•Nguyên nhân: Do tách rời giữa
• Kiểm tra quyền vào đoạn găng
• Xác lập quyền sử dụng tài nguyên găng
Nhận xét


![os-lec19-ch02 trang 172](../assets/os-lec19-ch02/p0172.webp)


## Trang 173 — • Sử dụng biến turn để chỉ ra TT được quyền ưu tiên
<a id="p173"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.2. Phương pháp khóa trong
• Sử dụng biến turn để chỉ ra TT được quyền ưu tiên
Thuật toán Dekker
Tiến trình P1 Tiến trình P2


![os-lec19-ch02 trang 173](../assets/os-lec19-ch02/p0173.webp)


## Trang 174 — •Điều độ hợp lý cho mọi trường hợp
<a id="p174"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.2. Phương pháp khóa trong
•Điều độ hợp lý cho mọi trường hợp
•Không đòi hỏi sự hỗ trợ đặc biệt của phần cứng nên có thể thực hiện bằng ngôn ngữ bất kỳ
•Quá phức tạp khi số TT và số tài nguyên tăng lên
Nhận xét


![os-lec19-ch02 trang 174](../assets/os-lec19-ch02/p0174.webp)


## Trang 175 — •Phải chờ đợi tích cực (busy waiting) trước khi vào
<a id="p175"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.2. Phương pháp khóa trong
•Phải chờ đợi tích cực (busy waiting) trước khi vào đoạn găng
•Khi chờ đợi vẫn phải kiểm tra quyền vào đoạn găng => Lãng phí thời gian của processor
Ghi chú: Thuật toán có thể thực hiện sai trong một số trường hợp
• CPU cho phép thực hiện các lệnh không đúng trật tự
• Chương trình dịch thực hiện tối ưu hóa khi sinh mã
• Các mã bất biến bên trong vòng lặp được đưa ra ngoài
Nhận xét


![os-lec19-ch02 trang 175](../assets/os-lec19-ch02/p0175.webp)


## Trang 176 — •Khái niệm tài nguyên găng
<a id="p176"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.3 Phương pháp kiểm tra và xác lập (Test anh Set)
•Khái niệm tài nguyên găng
•Phương pháp khóa trong
•Phương pháp kiểm tra và xác lập
•Kỹ thuật đèn báo
•Ví dụ về đồng bộ tiến trình
•Công cụ điều độ cấp cao


![os-lec19-ch02 trang 176](../assets/os-lec19-ch02/p0176.webp)


## Trang 177 — • Sử dụng sự hỗ trợ từ phần cứng • Phần cứng cung cấp các câu lệnh xử lý không tách rời
<a id="p177"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.3 Phương pháp kiểm tra và xác lập (Test anh Set)
• Sử dụng sự hỗ trợ từ phần cứng
• Phần cứng cung cấp các câu lệnh xử lý không tách rời
• Kiểm tra và thay đổi nội dung của 1 word
• Hoán đổi nội dung của 2 word khác nhau
• Xử lý không tách rời (atomically)
• Khối lệnh không thể bị ngắt trong khi đang thực hiện
• Được gọi đồng thời, sẽ được thực hiện theo thứ tự bất kỳ
Nguyên tắc
boolean TestAndSet(VAR boolean target)
{
boolean rv = target;
target = true;
return rv;
}
void Swap(VAR boolean , VAR boolean
b) {
boolean temp = a;
a = b;
b = temp;
}


![os-lec19-ch02 trang 177](../assets/os-lec19-ch02/p0177.webp)


## Trang 178 — •Bị khóa (Lock=true)
<a id="p178"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.3 Phương pháp kiểm tra và xác lập (Test anh Set)
• Biến dùng chung Boolean: Lock: trạng thái của tài nguyên:
•Bị khóa (Lock=true)
•Tự do (Lock=false)
• Khởi tạo: Lock = false ⇒ Tài nguyên tự do
• Thuật toán cho TT Pi
Thuật toán với lệnh TestAndSet


![os-lec19-ch02 trang 178](../assets/os-lec19-ch02/p0178.webp)


## Trang 179 — • Biến dùng chung Lock cho biết trạng thái tài nguyên • Biến địa phương cho mỗi TT: Key: Boolean
<a id="p179"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.3 Phương pháp kiểm tra và xác lập (Test anh Set)
• Biến dùng chung Lock cho biết trạng thái tài nguyên
• Biến địa phương cho mỗi TT: Key: Boolean
• Khởi tạo: Lock = false ⇒ Tài nguyên tự do
• Thuật toán cho TT Pi
Thuật toán với lệnh Swap


![os-lec19-ch02 trang 179](../assets/os-lec19-ch02/p0179.webp)


## Trang 180 — •Đơn giản, không phức tạp khi số TT và số đoạn găng tăng lên
<a id="p180"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.3.Phương pháp kiểm tra và xác lập (Test anh Set)
•Đơn giản, không phức tạp khi số TT và số đoạn găng tăng lên
•Các TT phải chờ đợi tích cực trước khi vào đoạn găng
•Luôn kiểm tra xem tài nguyên găng đã được giải phóng chưa
⇒ Sử dụng Processor không hiệu quả
•Không đảm bảo yêu cầu chờ đợi hữu hạn
•TT được vào đoạn găng tiếp theo, sẽ phụ thuộc thời điểm giải phóng tài nguyên của TT đang chiếm giữ
⇒ Cần khắc phục
Nhận xét


![os-lec19-ch02 trang 180](../assets/os-lec19-ch02/p0180.webp)


## Trang 181 — Chương 2 Quản lí tiến trình 4. Tài nguyên găng và điều độ tiến trình 4.3.Phương pháp kiểm tra và xác lập (Test anh Set)
<a id="p181"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.3.Phương pháp kiểm tra và xác lập (Test anh Set)


![os-lec19-ch02 trang 181](../assets/os-lec19-ch02/p0181.webp)


## Trang 182 — •Khái niệm tài nguyên găng
<a id="p182"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4 Kỹ thuật đèn báo
•Khái niệm tài nguyên găng
•Phương pháp khóa trong
•Phương pháp kiểm tra và xác lập
•Kỹ thuật đèn báo
•Ví dụ về đồng bộ tiến trình
•Công cụ điều độ cấp cao


![os-lec19-ch02 trang 182](../assets/os-lec19-ch02/p0182.webp)


## Trang 183 — Đèn báo (Semaphore)
<a id="p183"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
Đèn báo (Semaphore)


![os-lec19-ch02 trang 183](../assets/os-lec19-ch02/p0183.webp)


## Trang 184 — Đèn báo (Semaphore)
<a id="p184"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
Đèn báo (Semaphore)


![os-lec19-ch02 trang 184](../assets/os-lec19-ch02/p0184.webp)


## Trang 185 — Sử dụng đèn báo I
<a id="p185"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
Sử dụng đèn báo I


![os-lec19-ch02 trang 185](../assets/os-lec19-ch02/p0185.webp)


## Trang 186 — Sử dụng đèn báo II
<a id="p186"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
Sử dụng đèn báo II


![os-lec19-ch02 trang 186](../assets/os-lec19-ch02/p0186.webp)


## Trang 187 — Hủy bỏ chờ đợi tích cực
<a id="p187"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
Hủy bỏ chờ đợi tích cực


![os-lec19-ch02 trang 187](../assets/os-lec19-ch02/p0187.webp)


## Trang 188 — Cài đặt đèn báo
<a id="p188"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
Cài đặt đèn báo


![os-lec19-ch02 trang 188](../assets/os-lec19-ch02/p0188.webp)


## Trang 189 — Sử dụng đèn báo
<a id="p189"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
Sử dụng đèn báo


![os-lec19-ch02 trang 189](../assets/os-lec19-ch02/p0189.webp)


## Trang 190–191 — Ví dụ điều độ
<a id="p191"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
Ví dụ điều độ
P1
P2
P3
running
running
running
Semaphore S
S.Value = 0
S.Ptr NULL
t
P1
→P(S)


![os-lec19-ch02 trang 191](../assets/os-lec19-ch02/p0191.webp)


## Trang 192–193 — Ví dụ điều độ
<a id="p193"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
Ví dụ điều độ
P1
P2
P3
running
block
block
Semaphore S
S.Value = -2
S.Ptr
t
P1
→P(S)
P2
→P(S)
PCB2
P3
→P(S)
PCB3


![os-lec19-ch02 trang 193](../assets/os-lec19-ch02/p0193.webp)


## Trang 194 — Ví dụ điều độ
<a id="p194"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
Ví dụ điều độ
P1
P2
P3
running
running
block
Semaphore S
S.Value = -1
S.Ptr
t
P1
→P(S)
P2
→P(S)
PCB3
P3
→P(S)
P1
→V(S)


![os-lec19-ch02 trang 194](../assets/os-lec19-ch02/p0194.webp)


## Trang 195–197 — Ví dụ điều độ
<a id="p197"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
Ví dụ điều độ
P1
P2
P3
running
running
running
Semaphore S
S.Value = 1
S.Ptr
t
P1
→P(S)
P2
→P(S)
P3
→P(S)
P1
→V(S)
P2
→V(S)
P3
→V(S)
NULL


![os-lec19-ch02 trang 197](../assets/os-lec19-ch02/p0197.webp)


## Trang 198 — • Dễ dàng áp dụng cho các hệ thống phức tạp
<a id="p198"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
• Dễ dàng áp dụng cho các hệ thống phức tạp
• Không tồn tại hiện tượng chờ đợi tích cực
• Hiệu quả sử dụng phụ thuộc vào người dùng
Nhận xét


![os-lec19-ch02 trang 198](../assets/os-lec19-ch02/p0198.webp)


## Trang 199 — •Các phép xử lý P(S) và V(S) là không phân chia được
<a id="p199"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
•Các phép xử lý P(S) và V(S) là không phân chia được
⇒bản thân P(S) và V(S) cũng là 2 tài nguyên găng
⇒Cũng cần điều độ.
• Hệ thống một VXL:
•Cấm ngắt khi thực hiện wait(), signal()
• Hệ thống nhiều VXL:
•Không thể cấm ngắt trên VXL khác
•Có thể dùng phương pháp khóa trong ⇒ Hiện tượng chờ đợi tích cực, nhưng thời gian chờ đợi ngắn (10 lệnh)
Nhận xét


![os-lec19-ch02 trang 199](../assets/os-lec19-ch02/p0199.webp)


## Trang 200 — • CreateSemaphore(. . .) : Tạo một Semaphore
<a id="p200"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
• CreateSemaphore(. . .) : Tạo một Semaphore
• LPSECURITY_ATTRIBUTES lpSemaphoreAttributes
⇒ Trỏ tới cấu trúc an ninh, thẻ trả về được kế thừa?
• LONG InitialCount, ⇒ Giá trị khởi tạo cho đối tượng Semaphore
• LONG MaximumCount, ⇒ Giá trị lớn nhất của đối tượng Semaphore
• LPCTSTR lpName ⇒ Tên của đối tượng Semaphore
Ví dụ CreateSemaphore(NULL,0,1,NULL);
• Trả về thẻ (HANDLE) của đối tượng Semaphore hoặc NULL
Đối tượng Semaphore trong WIN32 API


![os-lec19-ch02 trang 200](../assets/os-lec19-ch02/p0200.webp)


## Trang 201 — • WaitForSingleObject(HANDLE h, DWORD time)
<a id="p201"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
• WaitForSingleObject(HANDLE h, DWORD time)
• ReleaseSemaphore (. . .)
• HANDLE hSemaphore, ⇐Thẻ của đối tượng Semaphore
• LONG lReleaseCount, ⇐Giá trị được tăng lên,
• LPLONG lpPreviousCount ⇐Giá trị trước đó
• Ví dụ: ReleaseSemaphore(S, 1, NULL);
Đối tượng Semaphore trong WIN32 API


![os-lec19-ch02 trang 201](../assets/os-lec19-ch02/p0201.webp)


## Trang 202 — Ví dụ 1
<a id="p202"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
Ví dụ 1


![os-lec19-ch02 trang 202](../assets/os-lec19-ch02/p0202.webp)


## Trang 203 — Ví dụ 1
<a id="p203"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.4. Kỹ thuật đèn báo
Ví dụ 1


![os-lec19-ch02 trang 203](../assets/os-lec19-ch02/p0203.webp)


## Trang 204 — •Khái niệm tài nguyên găng
<a id="p204"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
•Khái niệm tài nguyên găng
•Phương pháp khóa trong
•Phương pháp kiểm tra và xác lập
•Kỹ thuật đèn báo
•Ví dụ về đồng bộ tiến trình
•Công cụ điều độ cấp cao


![os-lec19-ch02 trang 204](../assets/os-lec19-ch02/p0204.webp)


## Trang 205 — •Người sản xuất-người tiêu thụ (Producer-Consumer) •Bữa ăn tối của triết gia (Dining Philosophers)
<a id="p205"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
•Người sản xuất-người tiêu thụ (Producer-Consumer)
•Bữa ăn tối của triết gia (Dining Philosophers)
•Người đọc và biên tập viên (Readers-Writers)
•Người thợ cắt tóc ngủ gật (Sleeping Barber)
•Bathroom Problem
•Đồng bộ theo Barriers


![os-lec19-ch02 trang 205](../assets/os-lec19-ch02/p0205.webp)


## Trang 206 — Bài toán người sản xuất (producer)-người tiêu thụ(consumer)
<a id="p206"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Bài toán người sản xuất (producer)-người tiêu thụ(consumer)
Producer Consumer
while(1) {
/*produce an item in Buffer*/
while (Counter ==
BUFFER_SIZE) ;
/*do nothing*/
Buffer[IN] = nextProduced;
IN = (IN + 1) % BUFFER_SIZE;
Counter++;
}
while(1){
while(Counter == 0) ;
/*do nothing*/
nextConsumed =
Buffer[OUT];
OUT =(OUT + 1) %
BUFFER_SIZE;
Counter--; /*consume the
item in
nextConsumed*/
}


![os-lec19-ch02 trang 206](../assets/os-lec19-ch02/p0206.webp)


## Trang 207 — Bài toán người sản xuất (producer)-người tiêu thụ(consumer)
<a id="p207"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Bài toán người sản xuất (producer)-người tiêu thụ(consumer)
Producer Consumer
while(1) {
/*produce a product in Buffer
*/
if(Counter==SIZE) block();
/*do nothing*/
Buffer[IN] = nextProduced;
IN = (IN + 1) % BUFFER_SIZE;
Counter++;
if(Counter==1) wakeup(Consumer);
}
while(1){
if(Counter == 0) block();
/*do nothing*/
nextConsumed = Buffer[OUT];
OUT =(OUT + 1) %
BUFFER_SIZE;
Counter--;
if(Counter==SIZE-1)
wakeup(Producer);
/*consume the item in Buffer*/
}
Giải pháp: Dùng 1 đèn báo Mutex để diều độ biến
Counter
Khởi tạo: Mutex = 1
Vấn đề: Giả thiết Counter=0
- Consumer kiểm tra counter => gọi thực hiện lệnh block()
- Producer tăng counter lên 1 và gọi wakeup(Consumer)
- Consumer chưa bị block => Câu lệnh wakeup() bị bỏ qua


![os-lec19-ch02 trang 207](../assets/os-lec19-ch02/p0207.webp)


## Trang 208 — Bài toán người sản xuất (producer)-người tiêu thụ(consumer)
<a id="p208"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Bài toán người sản xuất (producer)-người tiêu thụ(consumer)
Producer Consumer
do{
{Tạo phần tử mới}
wait(empty);
{Đặt phần tử mới vào Buffer}
signal(full);
} while (1);
do{
wait(full);
{Lấy 1 phần tử trong Buffer}
signal(empty);
{Xử lý phần tử vừa lấy ra}
} while (1);
Giải pháp 2: Dùng 2 đèn báo full, empty được khởi tạo:
full ß 0 : Số phần tử trong buffer
emptyßBUFFER_SIZE: Số chỗ trống trong buffer


![os-lec19-ch02 trang 208](../assets/os-lec19-ch02/p0208.webp)


## Trang 209 — Vấn đề: Khi có nhiều TT cùng loại Producer và Consumer => biến IN và OUT→ tài nguyên găng
<a id="p209"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Bài toán người sản xuất (producer)-người tiêu thụ(consumer)
Producer Consumer
do{
{Tạo phần tử mới}
wait(empty);
wait(mutex);
{Đặt phần tử mới vào Buffer}
signal(mutex);
signal(full);
} while (1);
do{
wait(full);
wait (mutex);
{Lấy 1 phần tử trong Buffer}
signal(mutex);
signal(empty);
{Xử lý phần tử vừa lấy ra}
} while (1);
Vấn đề: Khi có nhiều TT cùng loại Producer và Consumer => biến IN và OUT→ tài nguyên găng
Giải pháp: Dùng đèn báo thứ 3 (mutex) để diều độ TT cùng loại


![os-lec19-ch02 trang 209](../assets/os-lec19-ch02/p0209.webp)


## Trang 210 — • Nhiều TT (Readers) cùng truy nhập 1 cơ sở dữ liệu (CSDL) • Một số TT (Writers) cập nhật cơ sở dữ liệu
<a id="p210"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
• Nhiều TT (Readers) cùng truy nhập 1 cơ sở dữ liệu (CSDL)
• Một số TT (Writers) cập nhật cơ sở dữ liệu
• Cho phép số lượng tùy ý các TT Readers cùng truy nhập CSDL
• Đang tồn tại 1 TT Reader truy cập CSDL, mọi TT Readers khác mới xuất hiện đều được truy cập CSDL
• (TT Writers phải xếp hàng chờ đợi)
• Chỉ cho phép 1 TT Writers cập nhật CSDL tại 1 thời điểm.
• Vấn đề không trưng dụng. Các TT ở trong đoạn găng mà không bị ngắt
Người đọc và biên tập viên


![os-lec19-ch02 trang 210](../assets/os-lec19-ch02/p0210.webp)


## Trang 211 — • N ghế đợi dành cho khách hàng • Một người thợ chỉ có thể cắt tóc cho
<a id="p211"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
• N ghế đợi dành cho khách hàng
• Một người thợ chỉ có thể cắt tóc cho
một khách hàng tại một thời điểm
• Không có khách hàng đợi, thợ cắt tóc
ngủ
• Khi một khách hàng tới
• Nếu thợ cắt tóc đang ngủ⇒Đánh
thức anh ta dậy làm việc
• Nếu thợ cắt tóc đang làm việc
•Không còn ghế đợi trống ⇒ bỏ đi
•Còn ghế đợi trống⇒ Ngồi đợi
Người thợ cắt tóc ngủ gật (Sleeping Barber)


![os-lec19-ch02 trang 211](../assets/os-lec19-ch02/p0211.webp)


## Trang 212 — Bài toán
<a id="p212"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Bathroom Problem
•A bathroom is to be used by both men and women, but not at the same time
•If the bathroom is empty, then anyone can enter
•If the bathroom is occupied, then only a person of the same gender as the occupant(s) may enter
•The number of people that may be in the bathroom at the same time is limited
Bài toán
• Yêu cầu cài đặt bài toán thỏa mãn các ràng buộc
• Có 2 kiểu TT male() và female()
• Mỗi TT ở trong Bathroom một khoảng t/gian ngẫu nhiên


![os-lec19-ch02 trang 212](../assets/os-lec19-ch02/p0212.webp)


## Trang 213 — Đồng bộ barriers
<a id="p213"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Đồng bộ barriers
• Các TT hướng tới một Ba-ri-e chung


![os-lec19-ch02 trang 213](../assets/os-lec19-ch02/p0213.webp)


## Trang 214 — Đồng bộ barriers
<a id="p214"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Đồng bộ barriers
• Các TT hướng tới một Ba-ri-e chung
• Khi đạt tới Ba-ri-e, tất cả các TT đều bị block ngoại trừ
TT đến cuối cùng


![os-lec19-ch02 trang 214](../assets/os-lec19-ch02/p0214.webp)


## Trang 215 — Đồng bộ barriers
<a id="p215"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Đồng bộ barriers
• Các TT hướng tới một Ba-ri-e chung
• Khi đạt tới Ba-ri-e, tất cả các TT đều bị block ngoại trừ
TT đến cuối cùng
• Khi TT cuối tới, đánh thức tất cả các TT đang bị block và cùng vượt qua Ba-ri-e


![os-lec19-ch02 trang 215](../assets/os-lec19-ch02/p0215.webp)


## Trang 216 — Bài toán tạo phân tử H2O
<a id="p216"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Bài toán tạo phân tử H2O
• Có 2 kiểu TT (luồng): oxygen and hydrogen
• Để kết hợp các TT thành 1 phân tử nước, cần 1 Ba-ri-e để các TT phải đợi cho tới khi 1 phân tử nước sẵn sàng được tạo ra.
• Khi mỗi TT vượt qua Ba-ri-e, nó phải kích hoạt liên kết.
• Tất cả các TT trong cùng một phân tử nước phải tạo liên kết, trước khi 1 TT của phân tử nước khác gọi tới thủ tục tạo liên kết


![os-lec19-ch02 trang 216](../assets/os-lec19-ch02/p0216.webp)


## Trang 217 — Bài toán tạo phân tử H2O
<a id="p217"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Bài toán tạo phân tử H2O
• Có 2 kiểu TT (luồng): oxygen and hydrogen
• Để kết hợp các TT thành 1 phân tử nước, cần 1 Ba-ri-e để các TT phải đợi cho tới khi 1 phân tử nước sẵn sàng được tạo ra.
• Khi mỗi TT vượt qua Ba-ri-e, nó phải kích hoạt liên kết.
• Tất cả các TT trong cùng một phân tử nước phải tạo liên kết, trước khi 1 TT của phân tử nước khác gọi tới thủ tục tạo liên kết


![os-lec19-ch02 trang 217](../assets/os-lec19-ch02/p0217.webp)


## Trang 218 — Bài toán tạo phân tử H2O
<a id="p218"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Bài toán tạo phân tử H2O
• Có 2 kiểu TT (luồng): oxygen and hydrogen
• Để kết hợp các TT thành 1 phân tử nước, cần 1 Ba-ri-e để các TT phải đợi cho tới khi 1 phân tử nước sẵn sàng được tạo ra.
• Khi mỗi TT vượt qua Ba-ri-e, nó phải kích hoạt liên kết.
• Tất cả các TT trong cùng một phân tử nước phải tạo liên kết, trước khi 1 TT của phân tử nước khác gọi tới thủ tục tạo liên kết


![os-lec19-ch02 trang 218](../assets/os-lec19-ch02/p0218.webp)


## Trang 219 — Bài toán tạo phân tử H2O
<a id="p219"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Bài toán tạo phân tử H2O
• Có 2 kiểu TT (luồng): oxygen and hydrogen
• Để kết hợp các TT thành 1 phân tử nước, cần 1 Ba-ri-e để các TT phải đợi cho tới khi 1 phân tử nước sẵn sàng được tạo ra.
• Khi mỗi TT vượt qua Ba-ri-e, nó phải kích hoạt liên kết.
• Tất cả các TT trong cùng một phân tử nước phải tạo liên kết, trước khi 1 TT của phân tử nước khác gọi tới thủ tục tạo liên kết


![os-lec19-ch02 trang 219](../assets/os-lec19-ch02/p0219.webp)


## Trang 220 — Bài toán tạo phân tử H2O
<a id="p220"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Bài toán tạo phân tử H2O
• Có 2 kiểu TT (luồng): oxygen and hydrogen
• Để kết hợp các TT thành 1 phân tử nước, cần 1 Ba-ri-e để các TT phải đợi cho tới khi 1 phân tử nước sẵn sàng được tạo ra.
• Khi mỗi TT vượt qua Ba-ri-e, nó phải kích hoạt liên kết.
• Tất cả các TT trong cùng một phân tử nước phải tạo liên kết, trước khi 1 TT của phân tử nước khác gọi tới thủ tục tạo liên kết


![os-lec19-ch02 trang 220](../assets/os-lec19-ch02/p0220.webp)


## Trang 221 — Bài toán đồng bộ hóa tiến trình nổi tiếng, thể hiện tình trạng nhiều tiến trình phân chia nhiều tài nguyên
<a id="p221"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Bữa ăn tối của triết gia
• 5 triết gia ăn tối quanh một bàn tròn
• Trước mỗi triết gia là một đĩa mì
• Giữa 2 đĩa kề nhau là một cái dĩa (fork)
• Các triết gia thực hiện luân phiên, liên tục 2 việc: Ăn và Nghĩ
• Mỗi triết gia cần 2 cái dĩa để ăn
• Chỉ lấy 1 dĩa tại 1 thời điểm
• Cái bên trái rồi tới cái bên phải
• Ăn xong, triết gia để dĩa vào vị trí cũ
Bài toán đồng bộ hóa tiến trình nổi tiếng, thể hiện tình trạng nhiều tiến trình phân chia nhiều tài nguyên


![os-lec19-ch02 trang 221](../assets/os-lec19-ch02/p0221.webp)


## Trang 222 — Vấn đề triết gia ăn tối: Phương pháp đơn giản
<a id="p222"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Vấn đề triết gia ăn tối: Phương pháp đơn giản
• Mỗi chiếc dĩa là một tài nguyên găng, được điều độ bởi một đèn báo fork[i]
• Semaphore fork[5] = {1, 1, 1, 1, 1};
• Thuật toán cho Triết gia Pi
• Nếu tất cả các triết gia cùng muốn ăn
• Cùng lấy chiếc dĩa bên trái (gọi tới: wait(fork[i]))
• Cùng đợi lấy chiếc dĩa bên phải (gọi tới: wait(fork[(i+1)%5]))
⇒ Bế tắc (deadlock)


![os-lec19-ch02 trang 222](../assets/os-lec19-ch02/p0222.webp)


## Trang 223 — Vấn đề triết gia ăn tối: Giải pháp 1
<a id="p223"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Vấn đề triết gia ăn tối: Giải pháp 1
• Chỉ cho phép một nhà triết học lấy dĩa tại một thời điểm
• Semaphore mutex ← 1;
• Thuật toán cho Triết gia Pi
• Có thể làm cho 2 triết gia không kề nhau cùng được ăn tại một thời điểm (P1: ăn, P2: chiếm mutex⇒ P3 đợi)


![os-lec19-ch02 trang 223](../assets/os-lec19-ch02/p0223.webp)


## Trang 224 — Vấn đề triết gia ăn tối: Giải pháp 2
<a id="p224"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Vấn đề triết gia ăn tối: Giải pháp 2
• Thứ tự lấy dĩa của các triết gia khác nhau
• Triết gia số hiệu chẵn lấy dĩa trái trước
• Triết gia số hiệu lẻ lấy dĩa phải trước
• Giải quyết được vấn đề bế tắc


![os-lec19-ch02 trang 224](../assets/os-lec19-ch02/p0224.webp)


## Trang 225 — Vấn đề triết gia ăn tối: Một số giải pháp khác
<a id="p225"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Vấn đề triết gia ăn tối: Một số giải pháp khác
• Trả lại dĩa bên trái nếu không lấy được cái bên phải
• Kiểm tra dĩa phải sẵn sàng trước khi gọi wait(fork[(i+1)%5])
• Nếu không sẵn có: trả lại dĩa trái, đợi một thời gian rồi thử lại
• Không bị bế tắc, nhưng không tiến triển:nạn đói (starvation)
• Thực hiện trong thực tế, nhưng không đảm bảo về lý thuyết của đề bài


![os-lec19-ch02 trang 225](../assets/os-lec19-ch02/p0225.webp)


## Trang 226 — Vấn đề triết gia ăn tối: Một số giải pháp khác (tiếp) •Sử dụng đèn báo đồng thời PSim(S1, S2, . . . , Sn) •Thu được tất cả đèn báo cùng một thời điểm hoặc không
<a id="p226"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Vấn đề triết gia ăn tối: Một số giải pháp khác (tiếp)
• Sử dụng đèn báo đồng thời PSim
(S1, S2, . . . , Sn)
• Thu được tất cả đèn báo cùng một thời điểm hoặc không có bất kỳ đèn báo nào
• Thao tác PSim
(S1, S2, . . . , Sn) sẽ block() TT/luồng gọi khi có bất kỳ một đèn báo nào không thể thu được
• Thuật toán
• Khó cài đặt đèn báo đồng thời
• Giải pháp đề xuất bởi Tanenbaum (Tanenbaum 2001)
PSim
(fork[i], fork[(i+1)% 5]);
{ Ăn}
VSim
(fork[i], fork[(i+1)% 5]);


![os-lec19-ch02 trang 226](../assets/os-lec19-ch02/p0226.webp)


## Trang 227 — Vấn đề triết gia ăn tối: Minh họa
<a id="p227"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
Vấn đề triết gia ăn tối: Minh họa


![os-lec19-ch02 trang 227](../assets/os-lec19-ch02/p0227.webp)


## Trang 228 — True problem ?
<a id="p228"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.5 Ví dụ về đồng bộ tiến trình
True problem ?


![os-lec19-ch02 trang 228](../assets/os-lec19-ch02/p0228.webp)


## Trang 229 — •Khái niệm tài nguyên găng
<a id="p229"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.6 Công cụ điều độ cấp cao
•Khái niệm tài nguyên găng
•Phương pháp khóa trong
•Phương pháp kiểm tra và xác lập
•Kỹ thuật đèn báo
•Ví dụ về đồng bộ tiến trình
•Công cụ điều độ cấp cao


![os-lec19-ch02 trang 229](../assets/os-lec19-ch02/p0229.webp)


## Trang 230 — Giới thiệu • Là 1 kiểu dữ liệu đặc biệt, được đề xuất bởi HOARE 1974
<a id="p230"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.6 Công cụ điều độ cấp cao
Giới thiệu
• Là 1 kiểu dữ liệu đặc biệt, được đề
xuất bởi HOARE 1974
• Bao gồm các thủ tục, dữ liệu cục bộ,
đoạn mã khởi tạo
• Các TT chỉ có thể truy nhập tới các
biến bằng cách gọi tới các thủ tục
trong Monitor
• Tại 1 thời điểm chỉ có 1 TT được
quyền sử dụng Monitor
• TT khác muốn sử dụng, phải chờ
đợi
• Cho phép các TT đợi trong Monitor
• Sử dụng các biến điều kiện
(condition variable)
Cú pháp của Monitor


![os-lec19-ch02 trang 230](../assets/os-lec19-ch02/p0230.webp)


## Trang 231 — Mô hình
<a id="p231"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.6 Công cụ điều độ cấp cao
Mô hình


![os-lec19-ch02 trang 231](../assets/os-lec19-ch02/p0231.webp)


## Trang 232 — Biến điều kiện
<a id="p232"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.6 Công cụ điều độ cấp cao
Biến điều kiện
- Thực chất là tên của 1 hàng đợi
- Khai báo: condition x,y;
- Các biến điều khiển chỉ có thể được sử dụng với 2 thao tác wait() và signal()


![os-lec19-ch02 trang 232](../assets/os-lec19-ch02/p0232.webp)


## Trang 233 — wait()
<a id="p233"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.6 Công cụ điều độ cấp cao
Biến điều kiện
wait()
- Được gọi bởi các thủ tục của Monitor
- Cú pháp: x.wait() hoặc wait(x)
- cho phép TT đưa ra lời gọi bị tạm dừng (block)
- cho tới khi được 1 TT khác kích hoạt bằng cách gọi tới signal()


![os-lec19-ch02 trang 233](../assets/os-lec19-ch02/p0233.webp)


## Trang 234 — signal()
<a id="p234"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.6 Công cụ điều độ cấp cao
Biến điều kiện
signal()
- Được gọi bởi các thủ tục của Monitor
- (Cú pháp: x.signal() hoặc signal(x))
- kích hoạt chính xác 1 TT đang đợi tại biến điều kiện x (nằm trong hàng đợi x) ra tiếp tục hoạt động.
- Nếu không có TT nào đang đợi, thao tác không có hiệu lực (bị bỏ qua)


![os-lec19-ch02 trang 234](../assets/os-lec19-ch02/p0234.webp)


## Trang 235 — Mô hình
<a id="p235"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.6 Công cụ điều độ cấp cao
Mô hình


![os-lec19-ch02 trang 235](../assets/os-lec19-ch02/p0235.webp)


## Trang 236 — Sử dụng Monitor: một tài nguyên chung
<a id="p236"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.6 Công cụ điều độ cấp cao
Sử dụng Monitor: một tài nguyên chung


![os-lec19-ch02 trang 236](../assets/os-lec19-ch02/p0236.webp)


## Trang 237 — Bài toán Producer - Consumer
<a id="p237"></a>

Chương 2 Quản lí tiến trình
4. Tài nguyên găng và điều độ tiến trình
4.6 Công cụ điều độ cấp cao
Bài toán Producer - Consumer


![os-lec19-ch02 trang 237](../assets/os-lec19-ch02/p0237.webp)


## Trang 238 — ①Tiến trình
<a id="p238"></a>

Chương 2 Quản lí tiến trình
①Tiến trình
②Luồng (Thread)
③Điều phối CPU
④Tài nguyên găng và điều độ tiến trình
⑤Bế tắc và xử lý bế tắc


![os-lec19-ch02 trang 238](../assets/os-lec19-ch02/p0238.webp)


## Trang 239
<a id="p239"></a>


![os-lec19-ch02 trang 239](../assets/os-lec19-ch02/p0239.webp)


## Trang 240
<a id="p240"></a>


![os-lec19-ch02 trang 240](../assets/os-lec19-ch02/p0240.webp)


## Trang 241 — 5.Bế tắc và xử lí bế tắc 5.1. Khái niệm bế tắc(Deadlock)
<a id="p241"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.1. Khái niệm bế tắc(Deadlock)
• Khái niệm bế tắc
• Điều kiện xảy ra bế tắc
• Các phương pháp xử lý bế tắc
• Phòng ngừa bế tắc
• Phòng tránh bế tắc
• Nhận biết và khắc phục


![os-lec19-ch02 trang 241](../assets/os-lec19-ch02/p0241.webp)


## Trang 242 — Khái niệm bế tắc •Hệ thống gồm nhiều TT hoạt động đồng thời cùng sử dụng tài nguyên
<a id="p242"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.1. Khái niệm bế tắc(Deadlock)
• Hệ thống gồm nhiều TT hoạt động đồng thời cùng sử dụng tài nguyên
(TN)
• TN có nhiều loại (VD: CPU, bộ nhớ,..).
• Mỗi loại TN có nhiều đơn vị (VD: 2 CPU, 5 máy in..)
• Mỗi TT thường gồm dãy liên tục các thao tác
• Đòi hỏi tài nguyên: Nếu TN không có sẵn (đang được s/dụng bởi TT khác) ⇒ TT yêu cầu phải đợi
• Sử dụng TN theo yêu cầu (in ấn, đọc dữ liệu...)
• Giải phóng TN được cấp
• Khi các TT dùng chung ít nhất 2 TN, hệ thống có thể gặp "nguy hiểm"
Khái niệm bế tắc


![os-lec19-ch02 trang 242](../assets/os-lec19-ch02/p0242.webp)


## Trang 243 — • Xét ví dụ: Hệ thống có 2 TT P1 & P2
<a id="p243"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.1. Khái niệm bế tắc(Deadlock)
• Xét ví dụ: Hệ thống có 2 TT P1
& P2
• 2 TT P1
& P2
dùng chung 2 TN R1
& R2
• R1
được điều độ bởi đèn báo S1
(S1
← 1)
• R2
được điều độ bởi đèn báo S2
(S2
← 1)
• Đoạn mã cho P1
và P2
Khái niệm bế tắc
P(S1
)
P(S2
)
{ Sử dụng R1
&R2
}
V(S1
)
V(S2
)


![os-lec19-ch02 trang 243](../assets/os-lec19-ch02/p0243.webp)


## Trang 244–247 — P(S1 )
<a id="p247"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.1. Khái niệm bế tắc(Deadlock)
Ví dụ
P(S1
)
P(S2
)
{ Sử dụng R1
&R2
}
V(S1
)
V(S2
)
P(S1
)
P(S2
)
{ Sử dụng R1
&R2
}
V(S1
)
V(S2
)
Process P1
Process P2
Process P1 Process P2
t
S2 = 0
S1 = -1
P(S1)
P(S1)
P2
block()
Vào hàng đợi
R1
P(S2)


![os-lec19-ch02 trang 247](../assets/os-lec19-ch02/p0247.webp)


## Trang 248–249 — P(S1 )
<a id="p249"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.1. Khái niệm bế tắc(Deadlock)
Ví dụ
P(S1
)
P(S2
)
{ Sử dụng R1
&R2
}
V(S1
)
V(S2
)
P(S1
)
P(S2
)
{ Sử dụng R1
&R2
}
V(S1
)
V(S2
)
Process P1
Process P2
Process P1 Process P2
t
S2 = -1
S1 = 0
P(S1)
P(S1)
P(S2)
Sử dụng R1
&R2
V(S1)
wakeup(P2
)
P(S2)
P2
block()
Vào hàng đợi
R2


![os-lec19-ch02 trang 249](../assets/os-lec19-ch02/p0249.webp)


## Trang 250–251 — P(S1 )
<a id="p251"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.1. Khái niệm bế tắc(Deadlock)
Ví dụ
P(S1
)
P(S2
)
{ Sử dụng R1
&R2
}
V(S1
)
V(S2
)
P(S1
)
P(S2
)
{ Sử dụng R1
&R2
}
V(S1
)
V(S2
)
Process P1
Process P2
Process P1 Process P2
t
S2 = 0
S1 = 0
P(S1)
P(S1)
P(S2)
Sử dụng R1
&R2
V(S1)
P(S2)
V(S2)
wakeup(P2
)
Sử dụng R1
&R2


![os-lec19-ch02 trang 251](../assets/os-lec19-ch02/p0251.webp)


## Trang 252–254 — P(S1 )
<a id="p254"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.1. Khái niệm bế tắc(Deadlock)
Ví dụ
P(S1
)
P(S2
)
{ Sử dụng R1
&R2
}
V(S1
)
V(S2
)
P(S2
)
P(S1
)
{ Sử dụng R1
&R2
}
V(S1
)
V(S2
)
Process P1
Process P2
Process P1 Process P2
t
S2 = 0
S1 = 0
P(S1)
P(S2)


![os-lec19-ch02 trang 254](../assets/os-lec19-ch02/p0254.webp)


## Trang 255–257 — P(S1 )
<a id="p257"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.1. Khái niệm bế tắc(Deadlock)
Ví dụ
P(S1
)
P(S2
)
{ Sử dụng R1
&R2
}
V(S1
)
V(S2
)
P(S2
)
P(S1
)
{ Sử dụng R1
&R2
}
V(S1
)
V(S2
)
Process P1
Process P2
Process P1 Process P2
t
S2 = -1
S1 = -1
P(S1)
P(S2)
P(S2)
P1
block()
Vào hàng đợi
R2
P(S1)
P2
block()
Vào hàng đợi
R1
Deadlock


![os-lec19-ch02 trang 257](../assets/os-lec19-ch02/p0257.webp)


## Trang 258 — Định nghĩa
<a id="p258"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.1. Khái niệm bế tắc(Deadlock)
Định nghĩa
Bế tắc là tình trạng
• Hai hay nhiều tiến trình cùng chờ đợi một sự kiện nào đó xảy ra
• Nếu không có sự tác động gì từ bên
ngoài, thì sự chờ đợi đó là vô hạn


![os-lec19-ch02 trang 258](../assets/os-lec19-ch02/p0258.webp)


## Trang 259 — 5.Bế tắc và xử lí bế tắc 5.1. Khái niệm bế tắc(Deadlock)
<a id="p259"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.1. Khái niệm bế tắc(Deadlock)
• Khái niệm bế tắc
• Điều kiện xảy ra bế tắc
• Các phương pháp xử lý bế tắc
• Phòng ngừa bế tắc
• Phòng tránh bế tắc
• Nhận biết và khắc phục


![os-lec19-ch02 trang 259](../assets/os-lec19-ch02/p0259.webp)


## Trang 260 — Điều kiện cần Cần có 4 điều kiện sau, không được thiếu điều kiện nào
<a id="p260"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.2. Điều kiện xảy ra bế tắc
Cần có 4 điều kiện sau, không được thiếu điều kiện nào
• Tồn tại tài nguyên găng
• TN được sử dụng theo mô hình không phân chia được
• Chỉ có 1 TT dùng TN tại 1 thời điểm
• TT khác cũng yêu cầu TN ⇒ yêu cầu phải được hoãn lại tới khi TN được giải phóng
• Chờ đợi trước khi vào đoạn găng
• TT không được vào đoạn găng phải xếp hàng chờ đợi.
• Trong khi chờ đợi vẫn chiếm giữ các TN được cung cấp
• Không có hệ thống phân phối lại tài nguyên găng
• TN không thể được trưng dụng
• TN được giải phỏng chỉ bởi TT đang chiếm giữ khi đã hoàn thành nhiệm vụ
• Chờ đợi vòng tròn
• Tồn tại tập các TT {P0
, P2
, . . . , Pn
} đang đợi nhau theo kiểu: P0
→ R1
→ P1
; P1
→ R2
→ P2
; . . . Pn−1
→ Rn
→Pn
; Pn
→ R0
→ P0
• Chờ đợi vòng tròn tạo ra chu trình không kết thúc
Điều kiện cần


![os-lec19-ch02 trang 260](../assets/os-lec19-ch02/p0260.webp)


## Trang 261 — Ví dụ: Bài toán bữa ăn tối của triết gia
<a id="p261"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.2. Điều kiện xảy ra bế tắc
• Tài nguyên găng
• Chờ đợi trước khi vào đoạn găng
• Trưng dụng tài nguyên găng
• Chờ đợi vòng tròn
Ví dụ: Bài toán bữa ăn tối của triết gia


![os-lec19-ch02 trang 261](../assets/os-lec19-ch02/p0261.webp)


## Trang 262 — • Dùng để mô hình hóa tình trạng bế tắc trong hệ thống • Là đồ thị định hướng gồm tập đỉnh V và tập cung E
<a id="p262"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.2. Điều kiện xảy ra bế tắc
• Dùng để mô hình hóa tình trạng bế tắc trong hệ thống
• Là đồ thị định hướng gồm tập đỉnh V và tập cung E
• Tập đỉnh V được chia thành 2 kiểu đỉnh
• P = {P1
, P2
, . . . Pn
} Tập chứa tất cả các TT trong hệ
thống
• R = {R1
, R2
, . . . Rm
} Tập chứa tất cả các kiểu TN trong
hệ thống
• Tập các cung E gồm 2 loại
• Cung yêu cầu: đi từ TT Pi
tới TN Rj
:
Pi
→ Rj
• Cung sử dụng: Đi từ TN Rj
tới TT Pi
:
Rj
→ Pi
Đồ thị cung cấp tài nguyên (Resource Allocation Graph) I


![os-lec19-ch02 trang 262](../assets/os-lec19-ch02/p0262.webp)


## Trang 263 — Khi 1 TT Pi yêu cầu TN Rj
<a id="p263"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.2. Điều kiện xảy ra bế tắc
Khi 1 TT Pi
yêu cầu TN Rj
• Cung yêu cầu Pi
→ Rj
được chèn vào đồ thị
• Nếu yêu cầu được thỏa mãn, cung yêu cầu chuyển thành cung sử dung Rj
→ Pi
• Khi TT Pi
giải phóng TN Rj
, cung sử dụng Rj
→ Pi
bị xóa khỏi
đồ thị
Đồ thị cung cấp tài nguyên (Resource Allocation Graph) II


![os-lec19-ch02 trang 263](../assets/os-lec19-ch02/p0263.webp)


## Trang 264 — • Đỉnh kiểu TT
<a id="p264"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.2. Điều kiện xảy ra bế tắc
• Đỉnh kiểu TT
• Đỉnh kiểu TN
• Mỗi đơn vị của kiểu TN được biểu thị
bằng 1 dấu chấm trong hình chữ nhật
• Cung yêu cầu đi từ đỉnh TT → đỉnh TN
• Cung sử dụng xuất phát từ dấu chấm bên trong đỉnh TN → đỉnh TT
Đồ thị cung cấp tài nguyên: Biểu diễn đồ trong đồ thị
P
P
P
R
R
R


![os-lec19-ch02 trang 264](../assets/os-lec19-ch02/p0264.webp)


## Trang 265 — •Trạng thái hệ thống •3 TT P1, P2, P3
<a id="p265"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.2. Điều kiện xảy ra bế tắc
• Trạng thái hệ thống
• 3 TT P1
, P2
, P3
• 4 tài nguyên R1
, R2
, R3
, R4
• P3
yêu cầu tài nguyên R4
• Xuất hiện cung yêu cầu P3
→ R4
Đồ thị cung cấp tài nguyên: Ví dụ
P1
P2 P3
R
2
R
3
R
1
R4


![os-lec19-ch02 trang 265](../assets/os-lec19-ch02/p0265.webp)


## Trang 266–268 — •Trạng thái hệ thống •3 TT P1, P2, P3
<a id="p268"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.2. Điều kiện xảy ra bế tắc
• Trạng thái hệ thống
• 3 TT P1
, P2
, P3
• 4 tài nguyên R1
, R2
, R3
, R4
• P3
yêu cầu tài nguyên R4
• Xuất hiện cung yêu cầu P3
→ R4
• Cung yêu cầu P3
→ R4
chuyển thành cung sử dụng R4
→ P3
• P3
Giải phóng tài nguyên R4
• Cung sử dụng R4
→ P3
bị xóa khỏi đồ
thị
• P3
yêu cầu tài nguyên R1
• Xuất hiện cung yêu cầu P3
→ R1
• Trên đồ thị xuất hiện chu trình
• Hệ thống bế tắc
Đồ thị cung cấp tài nguyên: Ví dụ
P1
P2 P3
R
2
R
3
R
1
R4


![os-lec19-ch02 trang 268](../assets/os-lec19-ch02/p0268.webp)


## Trang 269 — • Đồ thị không chứa chu trình, không bế tắc
<a id="p269"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.2. Điều kiện xảy ra bế tắc
• Đồ thị không chứa chu trình, không bế tắc
• Nếu đồ thị chứa đựng chu trình
• Nếu TN chỉ có 1 đơn vị ⇒ Bế tắc
• Nếu TN có nhiều hơn 1 đơn vị: có khả năng bế tắc
Đồ thị cung cấp tài nguyên: Lập luận cơ bản
Chu trình trên đồ thị và tình trạng bế tắc có liên quan ?
P1
P3
P2
R
2
R
1
Đồ thị có chu trình nhưng hệ thống không bế tắc


![os-lec19-ch02 trang 269](../assets/os-lec19-ch02/p0269.webp)


## Trang 270 — 5.Bế tắc và xử lí bế tắc 5.3 Các phương pháp xử lý bế tắc
<a id="p270"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.3 Các phương pháp xử lý bế tắc
• Khái niệm bế tắc
• Điều kiện xảy ra bế tắc
• Các phương pháp xử lý bế tắc
• Phòng ngừa bế tắc
• Phòng tránh bế tắc
• Nhận biết và khắc phục


![os-lec19-ch02 trang 270](../assets/os-lec19-ch02/p0270.webp)


## Trang 271 — Phương pháp •Phòng ngừa •Áp dụng các biện pháp để đảm bảo hệ thống không bao giờ rơi vào tình trạng bế tắc
<a id="p271"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.3. Các phương pháp xử lý bế tắc
• Phòng ngừa
• Áp dụng các biện pháp để đảm bảo hệ thống không bao giờ rơi vào tình trạng bế tắc
• Tốn kém
• Áp dụng cho hệ thống hay xảy ra bế tắc và tổn thất do bế tắc gây ra lớn
• Phòng tránh
• Kiểm tra từng yêu cầu TN của TT và không chấp nhận yêu cầu nếu việc cung cấp TN có khả năng dẫn đến tình trạng bế tắc
• Thường yêu cầu các thông tin phụ trợ
• Áp dụng cho hệ thống ít xảy ra bế tắc nhưng tổn hại lớn
• Nhận biết và khắc phục
• Cho phép hệ thống hoạt động bình thường ⇒có thể rơi vào tình trạng bế tắc
• Định kỳ kiểm tra xem bế tắc có đang xảy ra không
• Nếu đang bế tắc, áp dụng các biện pháp loại bỏ bế tắc
• Áp dụng cho hệ thống ít xảy ra bế tắc và thiệt hại không lớn
Phương pháp


![os-lec19-ch02 trang 271](../assets/os-lec19-ch02/p0271.webp)


## Trang 272 — 5.Bế tắc và xử lí bế tắc 5.4 Phòng ngừa bế tắc
<a id="p272"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.4 Phòng ngừa bế tắc
• Khái niệm bế tắc
• Điều kiện xảy ra bế tắc
• Các phương pháp xử lý bế tắc
• Phòng ngừa bế tắc
• Phòng tránh bế tắc
• Nhận biết và khắc phục


![os-lec19-ch02 trang 272](../assets/os-lec19-ch02/p0272.webp)


## Trang 273 — Tác động vào 1 trong 4 điều kiện cần của bế tắc để nó không xảy ra
<a id="p273"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.4 Phòng ngừa bế tắc
Tác động vào 1 trong 4 điều kiện cần của bế tắc để nó không xảy ra
Tài nguyên găng
Chờ đợi trước khi vào đoạn găng
Trưng dụng tài nguyên găng
Chờ đợi vòng tròn
Nguyên tắc


![os-lec19-ch02 trang 273](../assets/os-lec19-ch02/p0273.webp)


## Trang 274 — Điều kiện tài nguyên găng • Giảm bớt mức độ găng của hệ thống • TN phân chia được (file chỉ đọc): Sử dụng đồng thời
<a id="p274"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.4 Phòng ngừa bế tắc
Điều kiện tài nguyên găng
• Giảm bớt mức độ găng của hệ thống
• TN phân chia được (file chỉ đọc): Sử dụng đồng thời
• TN không phân chia được: Sử dụng không đồng thời
• Kỹ thuật SPOOL(Simultaneous peripheral operation on-line)
• Không phân phối TN khi không thực sự cần thiết
• Chỉ một số ít TT có khả năng yêu cầu TN
• Chỉ printer daemon mới làm việc
với máy in ⇒ Bế tắc cho TN máy
in bị hủy bỏ
• Không phải TN nào cũng dùng kỹ
thuật SPOOL được


![os-lec19-ch02 trang 274](../assets/os-lec19-ch02/p0274.webp)


## Trang 275 — Nguyên tắc: Đảm bảo 1 TT xin TN chỉ khi không sở hữu bất kỳ TN nào khác
<a id="p275"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.4 Phòng ngừa bế tắc
Điều kiện chờ đợi trước khi vào đoạn găng
Nguyên tắc: Đảm bảo 1 TT xin TN chỉ khi không sở hữu bất kỳ TN nào khác
• Cung cấp trước
• TT xin toàn bộ TN ngay từ đầu và chỉ thực hiện khi đã có đầy đủ TN
• Hiệu quả sử dụng TN thấp
• TT chỉ sử dụng TN ở giai đoạn cuối?
• Tổng số TN đòi hỏi vượt quá khả năng của hệ thống?
• Giải phóng TN
• TT giải phóng tất cả TN trước khi xin (xin lại) TN mới
• Nhận xét
• Tốc độ thực hiện TT chậm
• Phải đảm bảo dữ liệu được giữ trong TN tạm giải phóng không bị mất


![os-lec19-ch02 trang 275](../assets/os-lec19-ch02/p0275.webp)


## Trang 276 — Điều kiện chờ đợi trước khi vào đoạn găng: Ví dụ • TT gồm 2 giai đoạn • Sao chép dữ liệu từ băng từ sang một file trên đĩa từ
<a id="p276"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.4 Phòng ngừa bế tắc
Điều kiện chờ đợi trước khi vào đoạn găng: Ví dụ
• TT gồm 2 giai đoạn
• Sao chép dữ liệu từ băng từ sang một file trên đĩa từ
• Sắp xếp dữ liệu trong file và đưa ra máy in
• Phương pháp cung cấp trước
• Xin cả băng từ, file trên đĩa và máy in
• Lãng phí máy in giai đoạn đầu, băng từ giai đoạn cuối


![os-lec19-ch02 trang 276](../assets/os-lec19-ch02/p0276.webp)


## Trang 277 — Điều kiện chờ đợi trước khi vào đoạn găng: Ví dụ • TT gồm 2 giai đoạn • Sao chép dữ liệu từ băng từ sang một file trên đĩa từ
<a id="p277"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.4 Phòng ngừa bế tắc
Điều kiện chờ đợi trước khi vào đoạn găng: Ví dụ
• TT gồm 2 giai đoạn
• Sao chép dữ liệu từ băng từ sang một file trên đĩa từ
• Sắp xếp dữ liệu trong file và đưa ra máy in
• Phương pháp cung cấp trước
• Xin cả băng từ, file trên đĩa và máy in
• Lãng phí máy in giai đoạn đầu, băng từ giai đoạn cuối
• Phương pháp giải phóng tài nguyên
• Xin băng từ và file trên đĩa cho giai đoạn 1


![os-lec19-ch02 trang 277](../assets/os-lec19-ch02/p0277.webp)


## Trang 278 — Điều kiện chờ đợi trước khi vào đoạn găng: Ví dụ • TT gồm 2 giai đoạn • Sao chép dữ liệu từ băng từ sang một file trên đĩa từ
<a id="p278"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.4 Phòng ngừa bế tắc
Điều kiện chờ đợi trước khi vào đoạn găng: Ví dụ
• TT gồm 2 giai đoạn
• Sao chép dữ liệu từ băng từ sang một file trên đĩa từ
• Sắp xếp dữ liệu trong file và đưa ra máy in
• Phương pháp cung cấp trước
• Xin cả băng từ, file trên đĩa và máy in
• Lãng phí máy in giai đoạn đầu, băng từ giai đoạn cuối
• Phương pháp giải phóng TN
• Xin băng từ và file trên đĩa cho giai đoạn 1
• Giải phóng băng từ và file trên đĩa
• Xin file trên đĩa và máy in cho giai đoạn 2


![os-lec19-ch02 trang 278](../assets/os-lec19-ch02/p0278.webp)


## Trang 279 — Điều kiện trưng dụng tài nguyên găng Nguyên tắc: cho phép trưng dụng TN khi cần thiết •TT Pi xin tài nguyên Rj •Rj sẵn có: Cung cấp Rj cho Pi
<a id="p279"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.4 Phòng ngừa bế tắc
Điều kiện trưng dụng tài nguyên găng
Nguyên tắc: cho phép trưng dụng TN khi cần thiết
• TT Pi
xin tài nguyên Rj
• Rj
sẵn có: Cung cấp Rj
cho Pi
• Rj
không sẵn: (Rj
bị chiếm bởi TT Pk
)
• Pk
đang đợi TN khác
• Trưng dụng Rj
từ Pk
và cung cấp cho Pi
theo yêu cầu
• Thêm Rj
vào danh sách các TN đang thiếu của Pk
• Pk
được thực hiện trở lại khi
• Có được TN đang thiếu
• Đòi lại được Rj
• Pk
đang thực hiện
• Pi
phải đợi (không giải phóng tài nguyên)
• Cho phép trưng dụng TN nhưng chỉ khi cần thiết


![os-lec19-ch02 trang 279](../assets/os-lec19-ch02/p0279.webp)


## Trang 280 — Điều kiện trưng dụng tài nguyên găng Nguyên tắc: cho phép trưng dụng tài nguyên khi cần thiết
<a id="p280"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.4 Phòng ngừa bế tắc
Điều kiện trưng dụng tài nguyên găng
Nguyên tắc: cho phép trưng dụng tài nguyên khi cần thiết
• Chỉ áp dụng cho các TN có thể lưu trữ và khôi phục trạng thái dễ dàng
• (CPU, không gian nhớ)
• Khó có thể áp dụng cho các TN như máy in
• 1 TT bị trưng dụng nhiều lần ?


![os-lec19-ch02 trang 280](../assets/os-lec19-ch02/p0280.webp)


## Trang 281 — Điều kiện chờ đợi vòng tròn •Đặt ra một thứ tự toàn cục của tất cả các kiểu TN •R = {R1, R2, . . . Rn} Tập tất cả các kiểu TN
<a id="p281"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.4 Phòng ngừa bế tắc
Điều kiện chờ đợi vòng tròn
• Đặt ra một thứ tự toàn cục của tất cả các kiểu TN
• R = {R1
, R2
, . . . Rn
} Tập tất cả các kiểu TN
• Xây dựng hàm trật tự f : R → N
• Hàm f được xây dựng dựa trên trật tự sử dụng các TN f(Băng từ) = 1 f( Đĩa từ) = 5 f(Máy in) = 12
• TT chỉ được yêu cầu TN theo trật tự tăng
• TT chiếm giữ TN kiểu Rk
chỉ được xin TN kiểu Rj
thỏa mãn
f(Rj
) > f(Rk
)
• TT yêu cầu tới TN Rk
sẽ phải giải phóng tất cả TN Ri
thỏa mãn điều
kiện f(Ri
) ≥ f(Rk
)


![os-lec19-ch02 trang 281](../assets/os-lec19-ch02/p0281.webp)


## Trang 282 — •TT chỉ được yêu cầu TN theo trật tự tăng •TT chiếm giữ TN kiểu Rk chỉ được xin TN kiểu Rj thỏa mãn f(Rj) > f(Rk)
<a id="p282"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.4 Phòng ngừa bế tắc
Điều kiện chờ đợi vòng tròn
• TT chỉ được yêu cầu TN theo trật tự tăng
• TT chiếm giữ TN kiểu Rk
chỉ được xin TN kiểu Rj
thỏa
mãn f(Rj
) > f(Rk
)
• TT yêu cầu tới TN Rk
sẽ phải giải phóng tất cả TN Ri
thỏa mãn điều kiện f(Ri
) ≥ f(Rk
)
• Chứng minh
• Giả thiết bế tắc xảy ra giữa các TT {P1
, P2
, . . . Pm
}
• R1
→ P1
→ R2
→ P2
⇒ f(R1
) < f(R2
)
• R2
→ P2
→ R3
→ P3
⇒ f(R2
) < f(R3
) . . .
• Rm
→ Pm
→ R1
→ P1
⇒ f(Rm
) < f(R1
)
• f(R1
) < f(R2
) < . . . < f(Rm
) < f(R1
) ⇒Vô lý


![os-lec19-ch02 trang 282](../assets/os-lec19-ch02/p0282.webp)


## Trang 283 — 5.Bế tắc và xử lí bế tắc 5.5 Phòng tránh bế tắc
<a id="p283"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
• Khái niệm bế tắc
• Điều kiện xảy ra bế tắc
• Các phương pháp xử lý bế tắc
• Phòng ngừa bế tắc
• Phòng tránh bế tắc
• Nhận biết và khắc phục


![os-lec19-ch02 trang 283](../assets/os-lec19-ch02/p0283.webp)


## Trang 284 — Ví dụ
<a id="p284"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ
P1
P2 S2 = 1
S1 = 1
P(S1)
P(S2)
P(S2)
P(S1)
t
S1 = 0
yêu cầu R1


![os-lec19-ch02 trang 284](../assets/os-lec19-ch02/p0284.webp)


## Trang 285 — Ví dụ
<a id="p285"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ
P1
P2 S2 = 1
P(S1)
P(S2)
P(S2)
P(S1)
t
S1 = 0
sử dụng R1
yêu cầu R2


![os-lec19-ch02 trang 285](../assets/os-lec19-ch02/p0285.webp)


## Trang 286 — Ví dụ
<a id="p286"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ
P1
P2 S2 = 0
P(S1)
P(S2)
P(S2)
P(S1)
t
S1 = 0
sử dụng R1
sử dụng R2
yêu cầu R1


![os-lec19-ch02 trang 286](../assets/os-lec19-ch02/p0286.webp)


## Trang 287 — Ví dụ
<a id="p287"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ
P1
P2 S2 = 0
P(S1)
P(S2)
P(S2)
P(S1)
t
S1 = -1
Yêu cầu R2
sử dụng R2
yêu cầu R1
sử dụng R1
S2 = -1
DeadLock


![os-lec19-ch02 trang 287](../assets/os-lec19-ch02/p0287.webp)


## Trang 288 — Ví dụ
<a id="p288"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ
P1
P2 S2 = 1
P(S1)
P(S2)
P(S2)
P(S1)
t
S1 = 0
sử dụng R1
yêu cầu R2
Block(P2)
Yêu cầu R2


![os-lec19-ch02 trang 288](../assets/os-lec19-ch02/p0288.webp)


## Trang 289 — Ví dụ
<a id="p289"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ
P1
P2 S2 = 0
P(S1)
P(S2)
P(S2)
P(S1)
t
S1 = 0
sử dụng R1
yêu cầu R2
Block(P2)
sử dụng R2
Nhận xét:
Nếu biết được chuỗi yêu cầu/giải phóng TN của các TT, hệ thống có thể đưa ra được chiến lược phân phối TN (chấp thuận hay phải đợi) cho mọi yêu cầu để bế tắc không xảy ra.


![os-lec19-ch02 trang 289](../assets/os-lec19-ch02/p0289.webp)


## Trang 290 — Nguyên tắc •Phải biết trước các thông tin về TT và TN •TT phải khai báo lượng TN lớn nhất mỗi loại sẽ yêu cầu khi thực hiện •Quyết định dựa trên kết quả kiểm tr
<a id="p290"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Nguyên tắc
• Phải biết trước các thông tin về TT và TN
• TT phải khai báo lượng TN lớn nhất mỗi loại sẽ yêu cầu khi thực hiện
• Quyết định dựa trên kết quả kiểm tra t/thái cung cấp TN (Resource-
Allocation State) –T/thái hệ thống
• T/thái cung cấp t/nguyên xác định bởi các thông số:
• Số đơn vị TN
• có sẵn trong hệ thống
• đã được cấp cho mỗi TT
• lớn nhất mỗi TT có thể yêu cầu
• Nếu hệ thống an toàn, sẽ đáp ứng cho yêu cầu
• Thực hiện kiểm tra mỗi khi nhận được yêu cầu TN
• Mục đích: Đảm bảo t/thái hệ thống luôn an toàn
• Thời điểm ban đầu (chưa c/cấp tài nguyên), hệ thống an toàn
• Hệ thống chỉ cung cấp TN khi vẫn đảm bảo an toàn
⇒Hệ thống chuyển từ t/thái an toàn này → t/thái an toàn khác


![os-lec19-ch02 trang 290](../assets/os-lec19-ch02/p0290.webp)


## Trang 291 — Trạng thái của hệ thống là an toàn khi
<a id="p291"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Trạng thái an toàn
Trạng thái của hệ thống là an toàn khi
• Có thể cung cấp TN cho từng TT (đến yêu cầu lớn nhất) theo 1 trật tự nào đấy mà không xảy ra bế tắc
• Tồn tại chuỗi an toàn của tất cả các TT


![os-lec19-ch02 trang 291](../assets/os-lec19-ch02/p0291.webp)


## Trang 292 — Chuỗi tiến trình P={P1, P2, . . . , Pn} là an toàn nếu Với mỗi TT Pi, mọi yêu cầu TN trong tương lai đều có thể đáp ứng
<a id="p292"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Chuỗi an toàn
Chuỗi tiến trình P={P1, P2, . . . , Pn} là an toàn nếu
• Với mỗi TT Pi, mọi yêu cầu TN trong tương lai đều có thể đáp ứng nhờ vào
• Lượng TN hiện có trong hệ thống
• TN đang chiếm giữ bởi tất cả các TT Pj(j < i)
Trong chuỗi an toàn, khi Pi yêu cầu TN
• Nếu không thể đáp ứng ngay lập tức, Pi đợi cho tới khi Pj kết thúc (j < i)
• Khi Pj kết thúc và giải phóng TN, Pi sẽ nhận được TN cần thiết, thực hiện, giải phóng các TN đã được cung cấp và kết thúc
• Khi Pi kết thúc và giải phóng TN ⇒ Pi+1 sẽ nhận được TN cần thiêt và kết thúc được . . .
• Tất cả các TT trong chuỗi an toàn đều kết thúc được


![os-lec19-ch02 trang 292](../assets/os-lec19-ch02/p0292.webp)


## Trang 293 — Ví dụ minh họa Xem xét hệ thống gồm •3 TT P1, P2, P3 và 1 TN R có 12 đơn vị
<a id="p293"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ minh họa
Xem xét hệ thống gồm
• 3 TT P1
, P2
, P3
và 1 TN R có 12 đơn vị
• (P1
, P2
, P3
) có thể yêu cầu tối đa tới (10, 4, 9) đơn vị TN R
• Tại thời điểm t0
, (P1
, P2
, P3
) đã được cấp (5, 2, 2) đơn vị TN R
• Tại thời điểm hiện tại (t0
) hệ thống có an toàn?
• Hệ thống đã cấp (5 + 2 + 2) đơn vị, vậy còn lại 3 đơn vị
• (P1
, P2
, P3
) còn có thể yêu cầu (5, 2, 7) đơn vị
• Với 3 đơn vị hiện có, mọi yêu cầu của P2 đều đáp ứng được ⇒ P2 chắc chắn kết thúc được và sẽ giải phóng 2 đơn vị R
• Với 3 + 2 đơn vị, P1
chắc chắn kết thúc,sẽ giải phóng 5 đơn vị
• Với 3 + 2 + 5 đơn vị P3
chắc chắn kết thúc được
• Ở thời điểm t0
P1
, P2
, P3
đều chắc chắn kết thúc ⇒ hệ thống an toàn với dãy an toàn (P2
, P1
, P3
)


![os-lec19-ch02 trang 293](../assets/os-lec19-ch02/p0293.webp)


## Trang 294 — Ví dụ minh họa 2 Xem xét hệ thống gồm •3 TT P1, P2, P3 và 1 tài nguyên R có 12 đơn vị •Các TT (P1, P2, P3) có thể yêu cầu tối đa tới (10, 4, 9) đơn vị TN R
<a id="p294"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ minh họa 2
Xem xét hệ thống gồm
• 3 TT P1
, P2
, P3
và 1 tài nguyên R có 12 đơn vị
• Các TT (P1
, P2
, P3
) có thể yêu cầu tối đa tới (10, 4, 9) đơn vị TN R
• Tại thời điểm t0
, các TT (P1
, P2
, P3
) đã được cấp (5, 2, 2) đơn vị TN R
• Tại thời điểm t1,
TT P3
yêu cầu và được cấp 1 đơn vị TN R. Hệ thống có an toàn?
• Với 2 đơn vị hiện có, mọi yêu cầu của P2 đều đáp ứng được ⇒ P2 chắc chắn kết thúc, giải phóng 2 đơn vị R
• Khi P2
kết thúc số TN sẵn có trong hệ thống là 4
• Với 4 đơn vị TN, P1
và P3
đều có thể phải đợi khi xin thêm 5 đơn vị TN
• Vậy hệ thống không an toàn với dãy (P1
, P3
)
• Nhận xét: Tại thời điểm t1
nếu TT P3
phải đợi khi yêu cầu thêm 1 đơn vị
TN, bế tắc sẽ được loại trừ


![os-lec19-ch02 trang 294](../assets/os-lec19-ch02/p0294.webp)


## Trang 295 — Ví dụ minh họa •Nhận xét •Hệ thống an toàn ⇒ Các TT đều có thể kết thúc được ⇒ không xảy ra bế tắc
<a id="p295"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ minh họa
• Nhận xét
• Hệ thống an toàn ⇒ Các TT đều có thể kết thúc được
⇒ không xảy ra bế tắc
• Hệ thống không an toàn ⇒ Có khả năng xảy ra bế tắc
• Phương pháp
• Không để hệ thống rơi vào tình trạng không an toàn
• Kiểm tra mọi yêu cầu TN
• Nếu hệ thống vẫn an toàn khi cung cấp ⇒ Cung cấp
• Nếu hệ thống không an toàn khi cung cấp ⇒ Phải đợi
• Thuật toán
• Thuật toán dựa vào đồ thị cung cấp tài nguyên
• Thuật toán người quản lý nhà băng


![os-lec19-ch02 trang 295](../assets/os-lec19-ch02/p0295.webp)


## Trang 296 — Thuật toán dựa vào đồ thị cung cấp tài nguyên •Sử dụng khi mỗi kiểu TN chỉ có 1 đơn vị •Có chu trình, sẽ có bế tắc •Thêm vào đồ thị loại cung mới: cung đòi hỏi 
<a id="p296"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Thuật toán dựa vào đồ thị cung cấp tài nguyên
• Sử dụng khi mỗi kiểu TN chỉ có 1 đơn vị
• Có chu trình, sẽ có bế tắc
• Thêm vào đồ thị loại cung mới: cung đòi hỏi Pi → Rj
• Cùng hướng với cung yêu cầu, thể hiện trong đồ thị −− >
• Cho biết Pi có thể yêu cầu Rj trong tương lai
• TT khi tham gia hệ thống, phải thêm tất cả các cung đòi hỏi tương ứng vào đồ thị
• Khi Pi yêu cầu Rj, cung đòi hỏi Pi → Rj chuyển thành cung yêu cầu Pi
→ Rj
• Khi Pi giải phóng Rj, cung sử dụng Rj → Pi chuyển thành cung đòi hỏi
Pi → Rj


![os-lec19-ch02 trang 296](../assets/os-lec19-ch02/p0296.webp)


## Trang 297 — Thuật toán dựa vào đồ thị cung cấp tài nguyên Thuật toán: Yêu cầu tài nguyên Rj của TT Pi được thỏa mãn chỉ khi việc chuyển cung yêu
<a id="p297"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Thuật toán dựa vào đồ thị cung cấp tài nguyên
Thuật toán:
Yêu cầu tài nguyên Rj của TT Pi được thỏa mãn chỉ khi việc chuyển cung yêu cầu Pi → Rj thành cung sử dụng Rj → Pi không tạo chu trình trên đồ thị.
• Không chu trình: Hệ thống an toàn
• Có chu trình: Việc cung cấp tài nguyên đẩy hệ thống vào tình trạng không an toàn


![os-lec19-ch02 trang 297](../assets/os-lec19-ch02/p0297.webp)


## Trang 298 — Ví dụ Hệ thống: 2 TT P1, P2 và 2 tài nguyên R1, R2, mỗi loại 1 đơn vị
<a id="p298"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ
Hệ thống: 2 TT P1
, P2
và 2 tài nguyên
R1
, R2
, mỗi loại 1 đơn vị
• P1
có thể xin R1
, R2
trong tương lai
• P2
có thể xin R1
, R2
trong tương lai
P
1
P
2
R2
R
1
• P1
yêu cầu tài nguyên R1
• Cung đòi hỏi trở thành cung yêu cầu


![os-lec19-ch02 trang 298](../assets/os-lec19-ch02/p0298.webp)


## Trang 299 — Ví dụ Hệ thống: 2 TT P1, P2 và 2 tài nguyên R1, R2, mỗi loại 1 đơn vị
<a id="p299"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ
Hệ thống: 2 TT P1
, P2
và 2 tài nguyên
R1
, R2
, mỗi loại 1 đơn vị
• P1
có thể xin R1
, R2
trong tương lai
• P2
có thể xin R1
, R2
trong tương lai
P
1
P
2
R2
R
1
• P1
yêu cầu tài nguyên R1
• Cung đòi hỏi trở thành cung yêu cầu
• P2
yêu cầu tài nguyên R2
⇒ cung đòi hỏi
trở thành cung yêu cầu P2
→ R2
• Yêu cầu của P1
được đáp ứng
• Cung yêu cầu thành cung sử dụng


![os-lec19-ch02 trang 299](../assets/os-lec19-ch02/p0299.webp)


## Trang 300–301 — Ví dụ Hệ thống: 2 TT P1, P2 và 2 tài nguyên R1, R2, mỗi loại 1 đơn vị
<a id="p301"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ
Hệ thống: 2 TT P1
, P2
và 2 tài nguyên
R1
, R2
, mỗi loại 1 đơn vị
• P1
có thể xin R1
, R2
trong tương lai
• P2
có thể xin R1
, R2
trong tương lai
P
1
P
2
R2
R
1
• P1
yêu cầu tài nguyên R1
• Cung đòi hỏi trở thành cung yêu cầu
• P2
yêu cầu tài nguyên R2
⇒ cung đòi hỏi
trở thành cung yêu cầu P2
→ R2
• Nếu đáp ứng
⇒Cung yêu cầu thành cung sử dụng
⇒ Khi P1
yêu cầu R2
⇒ P1
phải đợi
⇒ Khi P2
yêu cầu R1
⇒ P2
phải đợi
• Yêu cầu của P1
được đáp ứng
• Cung yêu cầu thành cung sử dụng
Hệ thống bế tắc
• Yêu cầu của P2
không được đáp ứng


![os-lec19-ch02 trang 301](../assets/os-lec19-ch02/p0301.webp)


## Trang 302 — •Thích hợp cho các hệ thống gồm các kiểu TN có nhiều đơn vị •1 TT mới xuất hiện trong hệ thống cần khai báo số đơn vị lớn
<a id="p302"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Thuật toán người quản lý nhà băng: Giới thiệu
• Thích hợp cho các hệ thống gồm các kiểu TN có nhiều đơn vị
• 1 TT mới xuất hiện trong hệ thống cần khai báo số đơn vị lớn nhất của mỗi kiểu TN sẽ sử dụng
• Không được vượt quá tổng số TN của hệ thống
• Khi 1 TT yêu cầu TN, hệ thống kiểm tra liệu đáp ứng cho yêu cầu hệ thống có còn an toàn không
• Nếu hệ thống vẫn an toàn ⇒ Cung cấp TN cho yêu cầu
• Nếu hệ thống không an toàn ⇒ TT phải đợi
• Thuật toán cần
• Các cấu trúc dữ liệu biểu diễn t/thái phân phối TN
• Thuật toán kiểm tra tình trạng an toàn của hệ thông
• Thuật toán yêu cầu TN


![os-lec19-ch02 trang 302](../assets/os-lec19-ch02/p0302.webp)


## Trang 303 — Các cấu trúc dữ liệu I Hệ thống n số TT trong hệ thống
<a id="p303"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Các cấu trúc dữ liệu I
Hệ thống
n số TT trong hệ thống
m số kiểu TN trong hệ thống
Các cấu trúc dữ liệu
Available Vector chiều dài m cho biết số đơn vị TN sẵn có trong hệ thống. (Available[3] = 8 ⇒?)
Max Ma trận n ∗m cho biết số lượng lớn nhất mỗi kiểu TN của từng TT . (Max[2,3] = 5 ⇒?)
Allocation Ma trận n ∗ m cho biết số lượng mỗi kiểu TN đã cấp cho TT. (Allocation[2,3] = 2 ⇒?)
Need Ma trận n ∗ m chỉ ra số lượng mỗi kiểu TN còn cần đến của từng TT. Need[2,3] = 3 ⇒?)
Need[i][j] = Max[i][j] - Allocation[i][j]


![os-lec19-ch02 trang 303](../assets/os-lec19-ch02/p0303.webp)


## Trang 304 — Quy ước • X, Y là các vector độ dài n
<a id="p304"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Các cấu trúc dữ liệu I
Quy ước
• X, Y là các vector độ dài n
• X ≤ Y ⇔ X[i] ≤ Y[i] ∀i = 1, 2, . . . , n
• Các dòng của ma trận Max,Need,Allocation được xử lý như các vector
• Thuật toán tính toán trên các vector
• Các cấu trúc cục bộ
Work vector độ dài m cho biết mỗi TN còn bao nhiêu
Finish vector độ dài n, kiểu logic cho biết TT có chắc chắn kết thúc không


![os-lec19-ch02 trang 304](../assets/os-lec19-ch02/p0304.webp)


## Trang 305 — Thuật toán kiểm tra An toàn BOOL Safe(Current Resource-Allocation State){ Work←Available for (i : 1 → n) Finish[i]←false
<a id="p305"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Thuật toán kiểm tra An toàn
BOOL Safe(Current Resource-Allocation State){
Work←Available
for (i : 1 → n) Finish[i]←false
flag← true
While(flag){
flag←false
for (i : 1 → n)
if(Finish[i]=false AND Need[i] ≤Work){
Finish[i]← true
Work ← Work+Allocation[i]
flag← true
}//endif
}//endwhile
for (i : 1 → n) if (Finish[i]=false)return false
return true;
}//End function


![os-lec19-ch02 trang 305](../assets/os-lec19-ch02/p0305.webp)


## Trang 306 — Ví dụ minh họa •Xét hệ thống gồm 5 TT P0, P1, P2, P3, P4 và 3 TN R0, R1, R2 •TN R0 có 10 đơn vị, R1 có 5 đơn vị, R2 có 7 đơn vị •Yêu cầu TN lớn nhất và lượng TN
<a id="p306"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ minh họa
• Xét hệ thống gồm 5 TT P0
, P1
, P2
, P3
, P4
và 3 TN R0
, R1
, R2
• TN R0
có 10 đơn vị, R1
có 5 đơn vị, R2
có 7 đơn vị
• Yêu cầu TN lớn nhất và lượng TN đã cấp của mỗi TT
R0 R1 R
2
P0 7 5 3
P1 3 2 2
P2 9 0 2
P3 2 2 2
P4 4 3 3
Max
R0 R1 R
2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
• Hệ thống có an toàn?
• TT P1 yêu cầu thêm 1 đơn vị R0 và 2 đơn vị R2?
• TT P4 yêu cầu thêm 3 đơn vị R0 và 3 đơn vị R1?
• TT P0 yêu cầu thêm 2 đơn vị R1. Cung cấp?


![os-lec19-ch02 trang 306](../assets/os-lec19-ch02/p0306.webp)


## Trang 307 — Ví dụ minh họa : Kiểm tra tính an toàn •Số tài nguyên còn sẵn trong hệ thống Avaiable(R0, R1, R2) =(3, 3, 2) •Yêu cầu còn lại của mỗi TT (Need = Max - Allocatio
<a id="p307"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ minh họa : Kiểm tra tính an toàn
• Số tài nguyên còn sẵn trong hệ thống Avaiable(R0
, R1
, R2
) =(3, 3, 2)
• Yêu cầu còn lại của mỗi TT (Need = Max - Allocation)
R0
R1
R2
P0
7 5 3
P1
3 2 2
P2
9 0 2
P3
2 2 2
P4
4 3 3
Max
R0 R1 R
2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R
2
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need


![os-lec19-ch02 trang 307](../assets/os-lec19-ch02/p0307.webp)


## Trang 308 — Ví dụ minh họa : Kiểm tra tính an toàn •Số tài nguyên còn sẵn trong hệ thống Avaiable(R0, R1, R2) =(3, 3, 2)
<a id="p308"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ minh họa : Kiểm tra tính an toàn
• Số tài nguyên còn sẵn trong hệ thống Avaiable(R0
, R1
, R2
) =(3, 3, 2)
R0
R1
R2
P0
7 5 3
P1
3 2 2
P2
9 0 2
P3
2 2 2
P4
4 3 3
Max
R0 R1 R
2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R
2
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Tiến trình P0
P1
P2
P3
P4
Finish F F F F F
Work
F F F
T
(5,3,2)
(3,3,2)
F
T F
(7,4,3)


![os-lec19-ch02 trang 308](../assets/os-lec19-ch02/p0308.webp)


## Trang 309 — Ví dụ minh họa : Kiểm tra tính an toàn •Số tài nguyên còn sẵn trong hệ thống Avaiable(R0, R1, R2) =(3, 3, 2)
<a id="p309"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ minh họa : Kiểm tra tính an toàn
• Số tài nguyên còn sẵn trong hệ thống Avaiable(R0
, R1
, R2
) =(3, 3, 2)
R0
R1
R2
P0
7 5 3
P1
3 2 2
P2
9 0 2
P3
2 2 2
P4
4 3 3
Max
R0 R1 R
2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R
2
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Tiến trình P0
P1
P2
P3
P4
Finish F T F T T
Work
F F
T
(7,5,5) (7,4,5)
T
(10,5,7)
Hệ thống an toàn
(P1, P3, P4, P0, P2)


![os-lec19-ch02 trang 309](../assets/os-lec19-ch02/p0309.webp)


## Trang 310 — Thuật toán yêu cầu tài nguyên
<a id="p310"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Thuật toán yêu cầu tài nguyên
• Request[i] Vector yêu cầu tài nguyên của TT Pi
• Request[3,2] = 2: TT P3
yêu cầu 2 đơn vị tài nguyên R2
• Khi Pi yêu cầu TN, hệ thống thực hiện
① if(Request[i]>Need[i])
Error(Yêu cầu vượt quá khai báo TN)
② if(Request[i]>Available)
Block(Không đủ TN, TT phải đợi)
③ Thiết lập trạng thái phân phối TN mới cho hệ thống
• Available = Available - Request[i]
• Allocation[i] = Allocation[i] + Request[i]
• Need[i] = Need[i] - Request[i]
④ Phân phối TN dựa trên kết quả kiểm tra tính an toàn của trạng thái phân phối
TN mới
if(Safe(New Resource Allocation State))
Phân phối cho Pi theo yêu cầu
else
TT Pi phải đợi
Khôi phục lại trạng thái cũ (Available, Allocation,Need)


![os-lec19-ch02 trang 310](../assets/os-lec19-ch02/p0310.webp)


## Trang 311 — Ví dụ minh họa : P1 yêu cầu (1, 0, 2)
<a id="p311"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ minh họa : P1
yêu cầu (1, 0, 2)
• Request[1]≤Available ((1, 0, 2) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
• Nếu cung cấp : Available = ( 2 , 3, 0)
R0 R1 R
2
P0 0 1 0
P1 3 0 2
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation at t1
R0 R1 R
2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation


![os-lec19-ch02 trang 311](../assets/os-lec19-ch02/p0311.webp)


## Trang 312 — Ví dụ minh họa : P1 yêu cầu (1, 0, 2)
<a id="p312"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ minh họa : P1
yêu cầu (1, 0, 2)
• Request[1]≤Available ((1, 0, 2) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
• Nếu cung cấp : Available = ( 2 , 3, 0)
R0 R1 R
2
P0 7 4 3
P1 0 2 0
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need at t1
R0
R1
R2
P0
7 5 3
P1
3 2 2
P2
9 0 2
P3
2 2 2
P4
4 3 3
Max
R0 R1 R
2
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need


![os-lec19-ch02 trang 312](../assets/os-lec19-ch02/p0312.webp)


## Trang 313 — Ví dụ minh họa : P1 yêu cầu (1, 0, 2)
<a id="p313"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ minh họa : P1
yêu cầu (1, 0, 2)
• Request[1]≤Available ((1, 0, 2) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
• Nếu cung cấp : Available = ( 2 , 3, 0)
R0 R1 R
2
P0 0 1 0
P1 3 0 2
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R
2
P0 7 4 3
P1 0 2 0
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Tiến trình P0
P1
P2
P3
P4
Finish F F F F F
Work (2,3,0)
F


![os-lec19-ch02 trang 313](../assets/os-lec19-ch02/p0313.webp)


## Trang 314–320 — Ví dụ minh họa : P1 yêu cầu (1, 0, 2)
<a id="p320"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ minh họa : P1
yêu cầu (1, 0, 2)
• Request[1]≤Available ((1, 0, 2) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
• Nếu cung cấp : Available = ( 2 , 3, 0)
R0 R1 R
2
P0 0 1 0
P1 3 0 2
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R
2
P0 7 4 3
P1 0 2 0
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Tiến trình P0
P1
P2
P3
P4
Finish T T T T T
Work (10,5,7)
Yêu cầu được chấp nhận


![os-lec19-ch02 trang 320](../assets/os-lec19-ch02/p0320.webp)


## Trang 321 — Ví dụ minh họa : (tiếp tục) •TT P4 yêu cầu thêm 3 đơn vị R0 và 3 đơn vị R2 •Request[4] = (3, 0, 3) •Available = (2, 3, 0)
<a id="p321"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.5 Phòng tránh bế tắc
Ví dụ minh họa : (tiếp tục)
• TT P4
yêu cầu thêm 3 đơn vị R0
và 3 đơn vị R2
• Request[4] = (3, 0, 3)
• Available = (2, 3, 0)
⇒ Không đủ tài nguyên, P4
phải đợi
• TT P0
yêu cầu thêm 2 đơn vị R1
• Request[0]≤Available ((0, 2, 0) ≤ (2, 3, 0)) ⇒ Có thể cung cấp
• Nếu cung cấp : Available = (2 , 1, 0)
• Thực hiện thuật toán an toàn
⇒ Tất cả các TT đều có thể không kết thúc
⇒ Nếu chấp nhận, hệ thống rơi vào trạng thái không an toàn
⇒ Đủ tài nguyên nhưng không cung cấp. P0 phải đợi


![os-lec19-ch02 trang 321](../assets/os-lec19-ch02/p0321.webp)


## Trang 322 — 5.Bế tắc và xử lí bế tắc 5.6 Nhận biết và khắc phục
<a id="p322"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
• Khái niệm bế tắc
• Điều kiện xảy ra bế tắc
• Các phương pháp xử lý bế tắc
• Phòng ngừa bế tắc
• Phòng tránh bế tắc
• Nhận biết và khắc phục


![os-lec19-ch02 trang 322](../assets/os-lec19-ch02/p0322.webp)


## Trang 323 — Giới thiệu • Nguyên tắc • Không áp dụng các biện pháp phòng ngừa hoặc phòng tránh, để cho bế tắc xảy ra
<a id="p323"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Giới thiệu
• Nguyên tắc
• Không áp dụng các biện pháp phòng ngừa hoặc phòng tránh, để cho bế tắc xảy ra
• Định kỳ kiểm tra xem bế tắc có đang xảy ra không. Nếu có tìm cách khắc phục
• Để thực hiện, hệ thống phải cung cấp
• Thuật toán xác định hệ thống đang bế tắc không
• Biện pháp kỹ thuật chữa bế tắc
• Nhận biết bế tắc
• Thuật toán dựa trên đồ thị cung cấp TN
• Thuật toán chỉ ra bế tắc tổng quát
• Khắc phục bế tắc
• Kết thúc TT
• Trưng dụng tài nguyên


![os-lec19-ch02 trang 323](../assets/os-lec19-ch02/p0323.webp)


## Trang 324 — Thuận toán dựa trên đồ thị cung cấp tài nguyên
<a id="p324"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Thuận toán dựa trên đồ thị cung cấp tài nguyên I
• Áp dụng khi mỗi TN trong hệ thống có 1 đơn vị
•
• K/tra hệ thống có bế tắc bằng cách kiểm tra chu trình trên đồ thị
• Nếu trên đồ thị có chu trình, hệ thống đang bế tắc
• Định kỳ gọi tới các thuật toán kiểm tra chu trình trên đồ thị
• Thuật toán đòi hỏi n^2 thao tác (n: số đỉnh của đồ thị)


![os-lec19-ch02 trang 324](../assets/os-lec19-ch02/p0324.webp)


## Trang 325 — •Sử dụng đồ thị chờ đợi - phiên bản thu gọn của đồ thị cung
<a id="p325"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Thuận toán dựa trên đồ thị cung cấp tài nguyên II
• Sử dụng đồ thị chờ đợi - phiên bản thu gọn của đồ thị cung cấp tài nguyên
• Chỉ có các đỉnh dạng TT
• Cung chờ đợi Pi → Pj: TT Pi đang đợi TT Pj giải phóng tài nguyên Pi cần
• Cung chờ đợi Pi → Pj tồn tại trên đồ thị đợi khi và chỉ khi trên đồ thị phân phối tài nguyên tương ứng tồn tại đồng thời cung yêu cầu Pi → R và cung sử dụng R → Pj


![os-lec19-ch02 trang 325](../assets/os-lec19-ch02/p0325.webp)


## Trang 326 — Đồ thị chờ đợi
<a id="p326"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Đồ thị chờ đợi: Ví dụ
P
1
P
3
R2
R
3
R
1
R
4
R
5
P
5
P
2
P4
P
1
P
3
P
5
P
2
P4
Đồ thị chờ đợi


![os-lec19-ch02 trang 326](../assets/os-lec19-ch02/p0326.webp)


## Trang 327 — • Áp dụng: hệ thống có các kiểu tài nguyên gồm nhiều đơn vị
<a id="p327"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Thuật toán chỉ ra bế tắc tổng quát : Giới thiệu
• Áp dụng: hệ thống có các kiểu tài nguyên gồm nhiều đơn vị
• Thuật toán: tương tự thuật toán người quản lý nhà băng
• Các cấu trúc dữ liệu
• Available Vector độ dài m: Tài nguyên sẵn có
• Allocation Ma trận n ∗ m: Tài nguyên đã cấp
• Request Ma trận n ∗ m: Tài nguyên yêu cầu
• Các cấu trúc cục bộ
• Work Vector độ dài m cho biết TN hiện đang có
• Finish Vector độ dài n cho biết TT có thể kết thúc không
• Các qui ước
• Quan hệ ≤ giữa các Vector
• Xử lý các dòng ma trận n ∗ m như các vector


![os-lec19-ch02 trang 327](../assets/os-lec19-ch02/p0327.webp)


## Trang 328 — Thuật toán chỉ ra bế tắc tổng quát
<a id="p328"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Thuật toán chỉ ra bế tắc tổng quát
BOOL Deadlock(Current Resource-Allocation State){
Work←Available
for (i : 1 → n)
if(Allocation[i]≠0) Finish[i]←false
else Finish[i] ← true;
flag← true
while(flag){
flag←false
for (i : 1 → n)
if (Finish[i]=false AND Request[i] ≤Work){
Finish[i]← true
Work ← Work+Allocation[i]
flag← true
}//endif
}//endwhile
for (i : 1 → n) if (Finish[i]=false)return true;
return false;
}//End function
//Allocation= 0 không nằm trong chu trình đợi
//Finish[i] = false, tiến trình Pi đang bị bế tắc


![os-lec19-ch02 trang 328](../assets/os-lec19-ch02/p0328.webp)


## Trang 329 — •5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2 •Tài nguyên R0 có 7 đơn vị, R1 có 2 đơn vị, R2 có 6 đơn vị
<a id="p329"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Ví dụ minh họa
• 5 tiến trình P0
, P1
, P2
, P3
, P4
; 3 tài nguyên R0
, R1
, R2
• Tài nguyên R0
có 7 đơn vị, R1
có 2 đơn vị, R2
có 6 đơn vị
• Trạng thái cung cấp tài nguyên tại thời điểm t0
R0 R1 R
2
P0 0 0 0
P1 2 0 2
P2 0 0 0
P3 1 0 0
P4 6 0 2
Request
R0 R1 R
2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
• Tài nguyên hiện có (R0
, R1
, R2
) =(0, 0, 0)


![os-lec19-ch02 trang 329](../assets/os-lec19-ch02/p0329.webp)


## Trang 330–331 — Ví dụ minh họa
<a id="p331"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Ví dụ minh họa
R0 R1 R
2
P0 0 0 0
P1 2 0 2
P2 0 0 0
P3 1 0 0
P4 6 0 2
Request
R0 R1 R
2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
• Tài nguyên hiện có (R0
, R1
, R2
) =(0, 0, 0)
Tiến trình P0
P1
P2
P3
P4
Finish T F F F F
Work (0,1,0)
F F


![os-lec19-ch02 trang 331](../assets/os-lec19-ch02/p0331.webp)


## Trang 332–336 — Ví dụ minh họa
<a id="p336"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Ví dụ minh họa
R0 R1 R
2
P0 0 0 0
P1 2 0 2
P2 0 0 0
P3 1 0 0
P4 6 0 2
Request
R0 R1 R
2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
• Tài nguyên hiện có (R0
, R1
, R2
) =(0, 0, 0)
Tiến trình P0
P1
P2
P3
P4
Finish T T T T T
Work (7,2,6)
Hệ thống không bế tắc
(P0
, P2
, P3
, P1
, P4
)


![os-lec19-ch02 trang 336](../assets/os-lec19-ch02/p0336.webp)


## Trang 337 — •tại thời điểm t1: P2 yêu cầu thêm 1 đơn vị tài nguyên R2 •Trạng thái cung cấp tài nguyên
<a id="p337"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Ví dụ minh họa
• tại thời điểm t1
: P2
yêu cầu thêm 1 đơn vị tài nguyên R2
• Trạng thái cung cấp tài nguyên
R0 R1 R
2
P0 0 0 0
P1 2 0 2
P2 0 0 1
P3 1 0 0
P4 6 0 2
Request
R0 R1 R
2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
• Tài nguyên hiện có (R0
, R1
, R2
) =(0, 0, 0)


![os-lec19-ch02 trang 337](../assets/os-lec19-ch02/p0337.webp)


## Trang 338–340 — Ví dụ minh họa
<a id="p340"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Ví dụ minh họa
R0 R1 R
2
P0 0 0 0
P1 2 0 2
P2 0 0 1
P3 1 0 0
P4 6 0 2
Request
R0 R1 R
2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
Tiến trình P0
P1
P2
P3
P4
Finish T F F F F
Work (0,1,0)
F F F F
P0
có thể kết thúc nhưng hệ thống đang bế tắc.
Các tiến trình đang chờ đợi lẫn nhau (P1
, P2
, P3
, P4
)


![os-lec19-ch02 trang 340](../assets/os-lec19-ch02/p0340.webp)


## Trang 341 — Nguyên tắc: Hủy bỏ các TT đang trong tình trạng bế
<a id="p341"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Khắc phục bế tắc: Phương pháp kết thúc tiến trình
Nguyên tắc: Hủy bỏ các TT đang trong tình trạng bế tắc và lấy lại tài nguyên đã cấp cho TT bị hủy bỏ
•Hủy bỏ tất cả các TT
•Hủy bỏ lần lượt TT cho tới khi bế tắc không xảy ra


![os-lec19-ch02 trang 341](../assets/os-lec19-ch02/p0341.webp)


## Trang 342 — • Hủy bỏ tất cả các TT • Nhanh chóng loại bỏ bế tắc
<a id="p342"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Khắc phục bế tắc: Phương pháp kết thúc tiến trình
• Hủy bỏ tất cả các TT
• Nhanh chóng loại bỏ bế tắc
• Quá tốn kém
• Các TT bị hủy bỏ có thể gần kết thúc
• Hủy bỏ lần lượt TT cho tới khi bế tắc không xảy ra
• Sau khi hủy bỏ, phải kiểm tra xem bế tắc còn tồn tại không
• Thuật toán kiểm tra bế tắc có độ phức tạp m ∗ n^2
• Cần chỉ ra thứ tự TT bị hủy bỏ để phá vỡ bế tắc
• Độ ưu tiên.
• Thời gian tồn tại, thực hiện
• Tài nguyên đang chiếm giữ, còn cần để kết thúc
• . . .


![os-lec19-ch02 trang 342](../assets/os-lec19-ch02/p0342.webp)


## Trang 343 — • Vấn đề hủy bỏ TT
<a id="p343"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Khắc phục bế tắc: Phương pháp kết thúc tiến trình
• Vấn đề hủy bỏ TT
• TT đang cập nhật file ⇒ File không hoàn chỉnh
• TT sử dụng máy in ⇒ Reset trạng thái máy in


![os-lec19-ch02 trang 343](../assets/os-lec19-ch02/p0343.webp)


## Trang 344 — Nguyên tắc: Trưng dụng liên tục một vài tài nguyên từ một số TT đang bế tắc cho các TT khác đến khi bế tắc được hủy bỏ
<a id="p344"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Khắc phục bế tắc: Phương pháp trưng dụng tài nguyên
Nguyên tắc: Trưng dụng liên tục một vài tài nguyên từ một số
TT đang bế tắc cho các TT khác đến khi bế tắc được hủy bỏ
Các vấn đề cần quan tâm
①Lựa chọn nạn nhân (victim)
②Quay lui (Rollback)
③Đói tài nguyên (Starvation)


![os-lec19-ch02 trang 344](../assets/os-lec19-ch02/p0344.webp)


## Trang 345 — ①Lựa chọn nạn nhân (victim) • Tài nguyên nào và tiến trình nào ?
<a id="p345"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Khắc phục bế tắc: Phương pháp trưng dụng tài nguyên
①Lựa chọn nạn nhân (victim)
• Tài nguyên nào và tiến trình nào ?
• Trật tự trưng dụng để chi phí nhỏ nhất
• Lượng tài nguyên nắm giữ, thời gian sử dụng. . .
②Quay lui (Rollback)
• Quay lui tới một trạng thái an toàn trước đó và bắt đầu lại
• Yêu cầu lưu giữ thông tin trạng thái của TT đang thực hiện
③Đói tài nguyên (Starvation)
• 1 TT bị trưng dụng quá nhiều lần ⇒chờ đợi vô hạn
• Giải pháp: ghi lại số lần bị trưng dụng


![os-lec19-ch02 trang 345](../assets/os-lec19-ch02/p0345.webp)


## Trang 346 — Cách xử lý bế tắc khác ?
<a id="p346"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Cách xử lý bế tắc khác ?


![os-lec19-ch02 trang 346](../assets/os-lec19-ch02/p0346.webp)


## Trang 347 — Tổng kết
<a id="p347"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
Tổng kết
• Bế tắc là tình trạng 2 hay nhiều TT cùng chờ đợi độc lập 1 sự kiện chỉ có thể xảy ra bởi sự hoạt động của các TT đang đợi
• Bế tắc xảy ra khi hội đủ 4 điều kiện
• Tồn tại tài nguyên găng
• Phải chờ đợi trước khi vào đoạn găng
• Không tồn tại hệ thống phân phối lại tài nguyên
• Tồn tại hiện tượng chờ đợi vòng tròn
• Để xử lý bế tắc có 3 lớp thuật toán
• Phòng ngừa bế tắc
• Tác động vào các điều kiện xảy ra bế tắc
• Dự báo và phòng tránh
• Ngăn ngừa hệ thống rơi vào tình trạng có thể dẫn đến bế tắc
• Nhận biết và khắc phục
• Cho phép bế tắc xảy ra, chỉ ra bế tắc và khắc phục sau


![os-lec19-ch02 trang 347](../assets/os-lec19-ch02/p0347.webp)


## Trang 348 — Ví dụ minh họa •5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2 •Tài nguyên R0 có 6 đơn vị, R1 có 4 đơn vị, R2 có 7 đơn vị •Trạng thái cung cấp tài ngu
<a id="p348"></a>

Chương 2 Quản lí tiến trình
5.Bế tắc và xử lí bế tắc
5.6 Nhận biết và khắc phục
Ví dụ minh họa
• 5 tiến trình P0
, P1
, P2
, P3
, P4
; 3 tài nguyên R0
, R1
, R2
• Tài nguyên R0
có 6 đơn vị, R1
có 4 đơn vị, R2
có 7 đơn vị
• Trạng thái cung cấp tài nguyên tại thời điểm t0
R0 R1 R
2
P0 0 0 0
P1 2 1 2
P2 0 0 2
P3 1 0 0
P4 6 0 2
Request
R0 R1 R
2
P0 0 1 1
P1 1 0 0
P2 3 0 2
P3 2 1 1
P4 0 2 2
Allocation


![os-lec19-ch02 trang 348](../assets/os-lec19-ch02/p0348.webp)
