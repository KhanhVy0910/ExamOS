# HĐH _ thầy Đỗ Tuấn Anh.pdf

- doc_id: `os-lec-dta`
- nguồn: `operating-systems/lectures/HĐH _ thầy Đỗ Tuấn Anh.pdf`
- loại: slides
- số trang: 36
- origin: extracted (tự động, nguyên văn)


## Trang 1 — MỤC ĐÍCH – YÊU CẦU HỆ ĐIỀU HÀNH MỤC ĐÍCH – YÊU CẦU TÀI LIỆU
<a id="p1"></a>

1
HỆ ĐIỀU HÀNH
Giáo viên: Đỗ Tuấn Anh
Bộ môn Khoa học Máy tính
Khoa Công nghệ Thông tin
ĐHBK Hà Nội
[email đã ẩn]
0989095167
2
MỤC ĐÍCH – YÊU CẦU
- Là giáo trình cơ sở chuyên ngành:
- Xét các vấn đề HĐH bất kỳ phải giải quyết,
- Phương thức giải quyết các vấn đề đó.
- Hỗ trợ cho các môn khác trong việc xây dựng cơ sở cho Tin học.
- Những v/đ xem xét sẽ không lạc hậu trong tương lai.
3
MỤC ĐÍCH – YÊU CẦU
- Mang yếu tố chuyên đề:
- Minh hoạ cho các v/đ lý thuyết,
- Khoảng cách giữa và thực tế công nghệ ở Tin học nói chung và HĐH nói riêng gần như bằng 0.
- Như vậy: đây là một giáo trình khó, khá nặng nề.
4
TÀI LIỆU
- A.Tanenbaum Design and Implementation operating system.
- A. Tanenbaum Advanced Concepts to
Operating Systems.
- Microsoft Press Inside to WINDOWS
2000.
- Nguyên lý hệ điều hành: Hà
- Hệ điều hành: Tác giả: Nguyễn Thanh
Tùng
5
Chương I. CÁC KHÁI NIỆM CƠ
BẢN
- 1- Cấu trúc phân lớp của hệ thống tính toán
- Máy tính điện tử đầu tiên ra đời năm 1944-1945,
- MTĐT được xây dựng và hoạt động theo
nguyên lý Von Neuman: Máy tính được điều khiển bằng chương trình và trong câu lệnh của chương trình người ta chỉ nêu địa chỉ nơi chứa giá trị chứ không nêu trực tiếp giá trị.
6
Chương I. CÁC KHÁI NIỆM CƠ
BẢN (tt.)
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


![os-lec-dta trang 1](../assets/os-lec-dta/p0001.webp)


## Trang 2 — Cấu trúc phân lớp của hệthống tính toán Cấu trúc phân lớp của hệthống tính toán
<a id="p2"></a>

7 8
Cấu trúc phân lớp của hệ thống tính
toán
MTĐT
Hệ lệnh = {Mã lệnh}
Command System =
{Command Code}
Ngôn ngữ riêng
(Ngôn ngữ máy)
9 10
Cấu trúc phân lớp của hệ thống tính
toán
- Người lập trình thường nhầm lẫn  năng suất lập trình thấp,
- Đã áp dụng nhiều biện pháp kích thích:
- Kỷ luật hành chính,
- Thưởng phạt kinh tế.
- Năng suất chỉ tăng chút ít và ổn định ở mức 8 câu lệnh/ngày công!
- Kết quả nghiên cứu tâm lý học: Bản chất con người không quen làm các công việc đơn điệu, không có tính quy luật, sớm hay muộn cũng sẽ có sai sót!
11
Cấu trúc phân lớp của hệ thống tính
toán
- Như vậy, để nâng cao năng suất - cần tác động vào MTĐT.
- ∃ các công việc mọi người và ∃ CT đều cần (V/d – Trao đổi vào ra)  tạo sẵn CT mẫu (Standard Programs – SP) cung cấp cùng với máy.
- Hình thành LSP = {SP}
12
MTDT
LSP
User
10%
10%
10%
10%
10%
10%
10%
10%
10%
10%
MTDT
USER


![os-lec-dta trang 2](../assets/os-lec-dta/p0002.webp)


## Trang 3 — Tác động phần mềm lên USER
<a id="p3"></a>

13
USER
16.6667%
16.6667%
16.6667%
16.6667%
16.6667%
16.6667%
10%
10%
10%
10%
10%
10%
10%
10%
10%
10%
14
Tác động phần mềm lên phần
cứng
- Cơ sở hoá hệ lệnh:
- Các lệnh phức tạp như x^(1/2), e^x,|x| . . . dần dần được thay thế bằng CT con,
- Tăng cường các lệnh xử lý bit.
- Tăng tốc độ của MT,
- Tăng tính vạn năng,
- Tăng độ tin cậy,
- Giảm giá thành,
- Cho phép phân các thiết bị thành từng nhóm độc lập, tăng độ mềm dẻo của cấu hình.
15
Tác động phần mềm lên phần
cứng
- Các yếu tố trên có sự tác động của tiến bộ công nghệ, nhưng phần mềm đóng vai trò quan trọng, nhiều khi có tính quyết định:
- Bàn phím,
- Máy in.
16
Tác động phần mềm lên USER
- Đẩy người dùng ra xa máy, nhưng tạo điều kiện để khai thác triệt để và tối ưu thiết bị
U S E R


![os-lec-dta trang 3](../assets/os-lec-dta/p0003.webp)


## Trang 4 — 2 – Các tài nguyên cơ bản b) PROCESSOR C) THIẾT BỊNGOẠI VI D) Tài nguyên chương trình
<a id="p4"></a>

19
2 – Các tài nguyên cơ bản
a) Bộ nhớ:
Vai trò,
Gót chân Asin của hệ thống,
Quan trọng: sử dụng như thế nào?
- Bảo vệ thông tin?
20
b) PROCESSOR
- Điều khiển máy tính,
- Thực hiện các phép tính số học, lô gic và điều khiển,
- Có tốc độ rất lớn (vài chục triệu phép tính / giây),
- Thông thường có thời gian rãnh (thời gian
“chết”) lớn hiệu suất sử dụng thấp,
- V/đ: tăng hiệu suất sử dụng (giảm thời gian chết).
21
C) THIẾT BỊ NGOẠI VI
- Số lượng: Nhiều,
- Chất lượng: Đa dạng,
- Tốc độ: Cực chậm (so với Processor),
- V/đ: Phải đảm bảo:
- Hệ thống thích nghi với số lượng và tính đa dạng,
- Tốc độ thiết bị ngoại vi không ảnh hưởng đáng kể đến năng suất hệ thống.
22
D) Tài nguyên chương trình
- Cần phải có các chương trình cần thiết,
- Một chương trình được kích hoạt: phục vụ cho nhiều người dùng ( cấu trúc Reenter),
- Khai thác On-Line, RPC,
- Cách tổ chức chương trình: cấu trúc và đảm bảo cho cấu trúc hoạt động,
23
Nhiệm vụ của hệ thống đối với tài
nguyên
- 2 nhiệm vụ chung(không phụ thuộc vào loại tài nguyên):
- Phân phối tài nguyên: Cho ai? Khi nào? Bao nhiêu
(với loại chia sẻ được)?
- Quản lý trạng thái tài nguyên: Còn tự do hay không hoặc số lượng còn tự do?
- Tồn tại nhiều giải thuật  Loại hệ thống:
- Xử lý theo lô,
- Phân chia thời gian,
- Thời gian thực.
24
3 - ĐỊNH NGHĨA HỆ ĐIỀU HÀNH
- Có nhiều góc độ quan sát và đánh giá,
- Các đối tượng khác nhau có yêu cầu, đòi hỏi khác nhau đối với OS,
- Xét 4 góc độ:
- Của người sử dụng,
- Của nhà quản lý,
- Của nhà kỹ thuật,
- Của người lập trình hệ thống.


![os-lec-dta trang 4](../assets/os-lec-dta/p0004.webp)


## Trang 5 — ĐỊNH NGHĨA HỆ ĐIỀU HÀNH
<a id="p5"></a>

25
ĐỊNH NGHĨA HỆ ĐIỀU HÀNH
- Người dùng: Thuận tiện,
- Nhà quản lý: Quản lý chặt chẽ, khai thác tối ưu,
- Nhà kỹ thuật:


![os-lec-dta trang 5](../assets/os-lec-dta/p0005.webp)


## Trang 6 — Tin cậy và chuẩn xác BẢO VỆ
<a id="p6"></a>

31
4 – TÍNH CHẤT CHUNG CỦA OS
- A) Tin cậy và chuẩn xác,
- B) Bảo vệ,
- C) Kế thừa và thích nghi,
- D) Hiệu quả,
- E) Thuận tiện.
32
Tin cậy và chuẩn xác
- Mọi công việc trong hệ thống đều phải có kiểm tra:
- Kiểm tra môi trường điều kiện thực hiện,
- Kiểm tra kết quả thực hiện,
- Nhiều chức năng KT: chuyển giao cho phần cứng.
- Ví dụ: Lệnh COPY A:F1.TXT B:
- Sau khi KT cú pháp, bắt đầu thực hiện lệnh. Lần lượt hệ thống sẽ KT gì và có thể có thông báo nào?
33
- Kt CARD I/O,
- Tồn tại ổ đĩa?
- Thiết bị điện tử ổ đĩa?
- Động cơ ổ đĩa?
- Khả năng truy nhập của ổ đĩa?
- Khả năng truy nhập đĩa?
- Tồn tại file F1.TXT?
- Khả năng truy nhập file?
- . . . . . . . .
- So sánh:
SCANDISK NDD
DEFRAG SPEEDISK 34
BẢO VỆ
- Hạn chế truy nhập không hợp thức,
- Hạn chế ảnh hưởng sai sót vô tình hay cố ý,
- Bảo vệ:
- Nhiều mức,
- Nhiều công cụ,
- Nhiều thời điểm và giai đoạn khác nhau.
- Chú ý: bảo vệ và chống bảo vệ: cùng mức  không thể đảm bảo an toàn tuyệt đối!
35
Kế thừa và thích nghi
36
5 - NGUYÊN LÝ TỔ CHỨC VÀ
HOẠT ĐỘNG
- Nguyên lý mô đun,
- Nguyên lý phủ chức năng,
- Nguyên lý Macroprocessor,
- Nguyên lý bảng tham số điều khiển,
- Nguyên lý giá trị chuẩn,
- Nguyên lý 2 loại tham số.


![os-lec-dta trang 6](../assets/os-lec-dta/p0006.webp)


## Trang 7 — NGUYÊN LÝ MÔ ĐUN
<a id="p7"></a>

37
NGUYÊN LÝ MÔ ĐUN
- Mỗi công việc ⇔ mô đun CT độc lập,
- Các mô đun – liên kết với nhau thông qua
Input/Output:
- Các mô đun được nhóm theo chức năng
 thành phần hệ thống.
38
NGUYÊN LÝ PHỦ CHỨC NĂNG
- Mỗi công việc trong hệ thống thông thường có thể thực hiện bằng nhiều cách với nhiều công cụ khác nhau,
- Lý do:
- Mỗi mô đun có hiệu ứng phụ chức năng,
- Người dùng có quyền khai thác mọi hiệu ứng phụ không phụ thuộc vào việc công bố,
- Lập trình:Phải đảm bảo các tính chất của OS với mọi hiệu ứng phụ,
- Vai trò:
- Đảm bảo thuận tiện cho người dùng,
- Đảm bảo an toàn chức năng của hệ thống,
- Ví dụ: In một file.
39
NGUYÊN LÝ MACROPROCESSOR
- Trong OS không có sẵn CT giải quyết v/đ,
- Khi cần thiết: Hệ thống tạo ra CT và thực hiện CT tạo ra:
- Nguyên lý này áp dụng với cả bản thân toàn bộ OS:
Trên đía chỉ có các thành phần. Khi cần các thành phần được lắp ráp thành HỆ ĐIỀU HÀNH (Nạp hệ thống).
- Lưu ý: Các nguyên lý Phủ chức năng và
Macroprocessor trái với lý thuyết lập trình có cấu trúc.
40
NGUYÊN LÝ BẢNG THAM SỐ ĐIỀU KHIỂN
Mỗi đối tượng trong OS ⇔ Bảng tham số (Con
Table, Control Block),
Hệ thống không bao giờ tham chiếu tới đối tượ vật lý mà chỉ tham chiếu tới bảng tham số điều khiển tương ứng.
Với các đĩa từ, CD – bảng tham số ghi ở phần đầu – Vùng hệ thống (System Area),
Với các files – Header.
41
Cấu trúc file định kiểu
42
Một số loại bảng tham số :
- Cho WINDOWS: Win.ini,
- Cho MS DOS: Config.sys,
- Cho WINWORD: Winword.ini,
- Bảng tham số cấu hình hệ thống: phục vụ cho mọi hệ điều hành: lưu trữ trong
CMOS,


![os-lec-dta trang 7](../assets/os-lec-dta/p0007.webp)


## Trang 8 — NGUYÊN LÝ GIÁ TRỊCHUẨN NGUYÊN LÝ 2 LOẠI THAM SỐ 6 – THÀNH PHẦN
<a id="p8"></a>

43
NGUYÊN LÝ GIÁ TRỊ CHUẨN
- Cách gọi khác: Nguyên tắc ngầm định (Default),
- Hệ thống chuẩn bị bảng giá trị cho các tham số - bảng giá trị chuẩn,
- Khi hoạt động: nếu tham số thiếu giá trị  OS lấy từ bảng giá trị chuẩn.
- Vai trò của nguyên lý:
- Thuận tiện: không phải nhắc lại những giá trị thường dùng,
- Người dùng không cần biết đầy dủ hoặc sâu về hệ thống.
44
Nguyên lý giá trị chuẩn
- Tác động lên giá trị
tham số hoặc bảng
giá trị chuẩn:
- Startup,
- Autoexec.bat,
- Control Panel
- Ví dụ: c:\csdl>dir
- Tham số thiếu giá trị:
- Ổ đĩa?
- Thư mục?
- Xem gì?
- Quy cách đưa ra?
- Nơi ra?
45
NGUYÊN LÝ 2 LOẠI THAM SỐ
- 2 loại tham số:
- Tham số vị trí (Position Parameters),
- Tham số khoá (Keyword Param.).
- Tham số khoá – theo trình tự tuỳ ý.
46
6 – THÀNH PHẦN
- Nhiều các phân chia theo chức năng, mức độ chi tiết,
- Hệ thống Supervisor,
- Hệ thống quản lý thiết bị ngoại vi,
- Hệ thống quản lý files,
- Hệ thống các chương trình điều khiển:
- Điều phối nhiệm vụ,
- Monitor,
- Biên bản hệ thống,
- Các chương trình phục vụ hệ thống.
47
Thành phần
Lưu ý: ngôn ngữ không phải là thành phần hệ thống, nhưng trong thành phần hệ thống có một số CT dịch.
Phân biệt: Chương trình phục vụ hệ thống và chương trình ứng dụng
48
Chương trình dịch trong Windows:
WIN.COM
COMMAND.COM
Nguyên tắc dịch: Interpreter


![os-lec-dta trang 8](../assets/os-lec-dta/p0008.webp)


## Trang 9 — II – QUẢN LÝ FILES VÀ THIẾT BỊ 1 – Nguyên tắc phân cấp trong NGOẠI VI quản lý thiết bịngoại vi
<a id="p9"></a>

49
II – QUẢN LÝ FILES VÀ THIẾT BỊ
NGOẠI VI
- Quản lý thiết bị ngoại vi: Cần đảm bảo hệ thống thích nghi với:
- Số lượng nhiều,
- Chất lượng đa dạng,
- Thuận tiện cho người dùng.
- Quản lý files: Cho phép người dùng:
- Tạo files ở các loại bộ nhớ ngoài,
- Tìm kiếm, truy nhập files,
- Đảm bảo độc lập giữa CT và thiết bị
50
1 – Nguyên tắc phân cấp trong
quản lý thiết bị ngoại vi
- Máy tính thế hệ I và II: Processor làm việc trực tiếp với thiết bị ngoại vi,
- Hạn chế: Tốc độ - Số lượng - Chủng loại,
- Từ thế hệ III trở lên:
Processor  TB điều khiển TB ngoại vi
(Control Devices)
(Controllers)
51
n
TB Vào/Ra
TB Vào/Ra
TB Vào/Ra
52
TB Vào/Ra
TB Vào/Ra
TB Vào/Ra
53
Nguyên tắc phân cấp trong quản lý thiết bị ngoại vi
Phép trao đổi vào ra: thực hiện theo nguyên lý
Macroprocessor,
Với máy vi tính: Thiết bị điều khiển vào ra ≡ I/O
Card,
Máy Card on Board,
Lập trình trên Card vào/ra: Viết TOOLS khởi tạo chương trình kênh,
Khái niệm kênh bó (Multiplex), Card
Multimedia.
54
Kênh Multiplex


![os-lec-dta trang 9](../assets/os-lec-dta/p0009.webp)


## Trang 10 — 2 - KỸ THUẬT PHÒNG ĐỆM
<a id="p10"></a>

55
2 - KỸ THUẬT PHÒNG ĐỆM
Khái niệm phòng đệm (Buffer) của OS.
DISK
BUFFER
SYSTEM
a
AM
AM
RAM 56
KỸ THUẬT PHÒNG ĐỆM
- Cơ chế phục vụ phòng đệm,
- Vấn đề đóng file output, FLUSH(F),
- Vai trò phòng đệm:
- Song song giữa trao đổi vào ra và xử lý,
- Đảm bảo độc lập:
- Thông tin và phương tiện mang,
- Bản ghi lô gíc và vật lý,
- Lưu trữ và xử lý,
- Giảm số lần truy nhập vật lý:Giả thiết mỗi lẩn truy nhập vật lý: 0.01”, truy nhập kiểu BYTE.
57
KỸ THUẬT PHÒNG ĐỆM
Không có
Buffer
Buffer
512B
1B 0.01” 0.01”
512B ~5” 0.01”
5KB ~50” 0.1”
50KB ~8’ 1”
58
Các loại phòng đệm
- Phòng đệm chung hoặc gắn với file,
- Các Hệ QTCSDL còn hệ thống phòng đệm riêng để nâng độ linh hoạt và tốc độ xử lý,
- Các loại bộ nhớ Cache và phòng đệm.
- Ba kiểu tổ chức chính:
- Phòng đệm truy nhập theo giá trị,
- Phòng đệm truy nhập theo địa chỉ,
- Phòng đệm vòng tròn.
59
Các loại phòng đệm
- A) Phòng đệm truy nhập theo giá trị:
60
Các loại phòng đệm
- B) Phòng đệm truy nhập theo địa chỉ:


![os-lec-dta trang 10](../assets/os-lec-dta/p0010.webp)


## Trang 11 — 3 - SPOOL SPOOL
<a id="p11"></a>

61
Các loại phòng đệm
C) Phòng đệm vòng tròn: thường áp dụng
cho các hệ QT CSDL.
62
3 - SPOOL
- SPOOL – Simultaneuos Peripheral
Opearations On-Line,
- Không can thiệp vào CT người dùng,
- Hai giai đoạn:
- Thực hiện: thay thế thiết vị ngoại vi bằng thiết bị trung gian (Đĩa cứng),
- Xử lý kết thúc:
- Sau khi kết thúc việc thực hiện CT,
- Đưa thông tin ra thiết bị yêu cầu.
- Chú ý: Đặc trưng của thiết bị trung gian.
63
SPOOL
- Đảm bảo song song giữa xử lý một CT với trao đổi vào ra của CT khác.
Thực hiện
chương trình
Xử lý kết thúc
(miễn phí)
64
SPOOL
- Giải phóng hệ thống khỏi sự ràng buộc về số lượng thiết bị,
- Khai thác thiết bị ngoại vi tối ưu,
- Kỹ thuật lập trình hiệu quả.
- Hệ thống cung cấp các phương tiện để
người dụng tạo SPOOL,
- Ai tạo SPOOL – người đó xử lý kết thúc.
65
- Giai đoạn thực hiện: với mỗi phép trao đổi vào ra hệ thống tạo 2 CT kênh:
- CT kênh I – theo thiết bị yêu cầu,
- CT kênh II – phục vụ ghi CT kênh I ra thiết bị trung gian,
- Xử lý kêt thúc: Đọc CT kênh đã lưu và chuyển giao cho kênh.
- Như vậy, mỗi thiết bị sử dụng  file CT kênh.
66
4 – HỆ THỐNG QUẢN LÝ FILES
- ∃ CSDL quản lý files,
- Hệ thống quản lý files - Hệ QT CSDL.


![os-lec-dta trang 11](../assets/os-lec-dta/p0011.webp)


## Trang 12 — QUẢN LÝ FILE TRONG TỔCHỨC THÔNG TIN TRÊN ĐĨA T WINDOWS
<a id="p12"></a>

67
?
68
69
QUẢN LÝ FILE TRONG
WINDOWS
- Mục đích:
- Minh hoạ nguyên lý bảng tham số điều khiển,
- Tính kế thừa và thích nghi,
- Cơ chế bảo vệ,
- Cách thể hiện một số chế độ quản lý bộ nhớ
(chương tiếp theo).
70
TỔ CHỨC THÔNG TIN TRÊN ĐĨA TỪ
Track
1
1
1
2
2
2
3
3
3
Sector
71
CÁC KHÁI NIỆM CƠ BẢN
- Sector:
- Đánh số từ 1,
- Số Sector/track – Constant,
- Hệ số đan xen (Interleave) – nguyên tố cùng nhau với số sector/track,
- Kích thước 1 sector:
- 128B
- 256B
- 512B
- 1KB
72
- Cylinder: 0,1,2, . . .
- Đầu từ (Header): 0, 1, 2, . . .
- Cluster:
- Nhóm sectors liên tiếp lôgic,
- Đơn vị phân phối cho người dùng,
- Đánh số: 2, 3, 4, . . .
- Kích thước: 1, 2, 4, 8, 16, 32, 64 (S),
- Địa chỉ vật lý:(H, S, Cyl),
- Địa chỉ tuyệt đối: 0, 1, 2, . . .
CÁC KHÁI NIỆM CƠ BẢN


![os-lec-dta trang 12](../assets/os-lec-dta/p0012.webp)


## Trang 13 — BOOT SECTOR
<a id="p13"></a>

73
CẤU TRÚC THÔNG TIN TRÊN ĐĨA TỪ
74
BOOT SECTOR
75
BOOT SECTOR
t Offs L (Byte) Ý Nghĩa
0 3 Lệnh JMP (EB xx 90)
3 8 Tên hệ thống Format đĩa
B 2 Kích thước Sector
D 1 Sec/Cluster
E 2 Địa chỉ tuyệt đối FAT1 trong đĩa lô gíc
10
H
1 Số lượng bảng FAT
11 2 FAT16: Số phần tử ∈ ROOT
FAT32: 00 00
13 2 Σ sect/Disk (<32MB) hoặc 00 00 76
BOOT SECTOR
9 15 1 Kiểu đĩa từ (F8 – HD, F0 – 1.44MB)
10 16 2 FAT16: Σ Sec/FAT
FAT32: 00 00
11 18 2 Sec/ Track
12 1A 2 Số đầu từ
16 28 2 Flags
13 1C 4 Địa chỉ tuyệt BS trong đĩa vật lý
14 20 4 Σ Sec / Disk (≥32MB) hoặc 0
15 24 4 Σ Sec / FAT
17 2A 2 Version
18 2C 4 Địa chỉ ROOT (Cluster)
77
30 2 Inf
32 2 Địa chỉ lưu BS
34 12
10
Dự trữ (00...00)
40 1 Địa chỉ ổ đĩa ( 80 – C:)
47 11
10
Volume Name
41 1 00
42 1 29 – BIOS mở rộng
43 4 Serial Number
52 8 FAT32
78
Boot Sector FAT 16
15 24 1 Địa chỉ ổ đĩa ( 80 – C:)
16 25 1 00
17 26 1 29 – BIOS mở rộng
18 27 4 Serial Number
19 2B 11
10
Volume Name
20 36 8 FAT16


![os-lec-dta trang 13](../assets/os-lec-dta/p0013.webp)


## Trang 14 — THƯ MỤC Phần tử8.3
<a id="p14"></a>

79
Ví dụ
58 90 4D 53 57 49 4E 34 2E 31 00 02 08 2D 00
00 00 00 00 F8 00 00 3F 00 40 00 3F 00 00 00
0C 34 00 03 0D 00 00 00 00 00 00 02 00 00 00
00 06 00 00 00 00 00 00 00 00 00 00 00 00 00
00 29 D1 09 47 32 20 20 20 20 20 20 20 20 20
20 46 41 54 33 32 20 20 20 FA 33 C9 8E 41 BC
80
THƯ MỤC
- Đóng vai trò mục lục tra cứu, tìm kiếm,
- Mọi hệ thống đều phải có với những tên khác nhau
(Catalog, Directory, Folder,. . .),
- Bao gồm: Thư mục gốc (ROOT) + Thư mục con,
- Các hệ thống của Microsoft và OS IBM – cấu trúc cây,
- UNIX - cấu trúc phân cấp,
- Thư mục = {Phần tử}, mỗi phần tử: 32
10
B
- Phần tử ↔ file,
- Thư mục con và ROOT: File có cấu trúc.
81
Cấu trúc phần tử thư mục tên ngắn
(Phần tử 8.3)
Stt Offs L Ý nghĩa
0 8 Tên (Name)
8 3 Phần mở rộng (Extention)
B 1 Thuộc tính (Attribute)
C 2 Thời điểm tạo file
E 2 Ngày tạo file
10
H
2 Ngày truy nhập gần nhất
12 1 00 (Cho NT)
13 1 Số 0.1” của thời điểm tạo file
82
Phần tử 8.3
9 14 2 2 bytes cao của cluster xuất phá
10 16 2 Thời điểm cập nhật cuối cùng
11 18 2 Ngày cập nhật cuối cùng
12 1A 2 2 bytes thấp của cluster xuất
phát
13 1C 4 Kích thước file (Byte)
83
Phần tử 8.3
Byte số 0: Vai trò đặc biệt.
00 – Chưa sử dụng, phần tử chưa
ử dụng đầu tiên - dấu hiệu kết
húc thư mục,
E5 – (σ) Đã bị xoá,
05 – Tên bắt đầu bằng ký tự σ,
2E 20 (. ) – Phần tử thứ I của thư
mục con,
2E 2E (..) – Phần tử thứ II của thư
mục con
84


![os-lec-dta trang 14](../assets/os-lec-dta/p0014.webp)


## Trang 15 — Tên dài Cấu trúc phần tửtên dài
<a id="p15"></a>

85
7 86
Tên dài
- Không quá 255 ký
tự,
- Unicode,
- Hệ thống phân biệt
theo 66 ký tự đầu
tiên,
- Lưu trữ theo cách
đưa vào,
- Nhận dạng: Đưa
về chữ hoa.
Phần tử tên dài n
Phần tử tên dài n-1
Phần tử tên dài 1
Phần tử 8.3
87
Cấu trúc phần tử tên dài
Stt Offs L Ý nghĩa
0 1 Số thứ tự i (64+i)
1 10
10
5 ký tự C
1
- C
5
B 1 Thuộc tính (00001111
B
)
C 1 00 – dấu hiệu phần tử tên dài
D 1 ΣK
phần tử 8.3
E 12
10
C
6
- C
11
1A 2 00 00
1C 4 C
12
- C
13 88
File Allocation Table
(FAT)
- Chức năng:
- Quản lý bộ nhớ phân phối cho từng file,
- Quản lý bộ nhớ tự do trên đĩa,
- Quản lý bộ nhớ kém chất lượng.
- FAT = {phần tử}
- Phần tử:
- Đánh số:0, 1, 2, . . .
- Từ phần tử số 2: phần tử ↔ Cluster
89 90
FAT
- Bit Shutdown = 1 – Ra khỏi hệ thống đúng cách
- Bit Diskerror = 1 – không có lỗi truy nhập đĩa ở lần truy nhập cuối cùng.
- Từ phần tử 2 trở đi:
- Giá trị 0 – Cluster tự do,
- FF7 (FFF7, 0FFFFFF7) – Bad cluster,
- Các giá trị khác – đã phân phối,
- Các phần tử tương ứng những Clusters của một file tạo thành một danh sách móc nối,
- EOC (End of Cluster Chain) – FFF (FFFF,
FFFFFFFF).


![os-lec-dta trang 15](../assets/os-lec-dta/p0015.webp)


## Trang 16 — MASTER BOOT
<a id="p16"></a>

91 92
MASTER BOOT
93
- Nguyên tắc khai thác HD:
- Chia HD thành các phần, mỗi phần có
kích thước cố định,
- Mỗi phần sử dụng như một đĩa từ độc
lập: Đĩa lô gic ( Logical Volume).
- OS cho phép tạo các đĩa kích thước động trong mỗi đĩa lô gic.
MASTER BOOT
94
Cấu trúc bảng phân vùng
- Bảng phân vùng bắt đầu từ địa chỉ 1BE
H
,
- Bảng phân vùng = {4 phần tử},
- Mỗi phần tử sử dụng ↔ Đĩa lô gic,
- Tồn tại cơ chế cho phép tạo nhiều hơn 4 đĩa lô gíc trên một đĩa vật lý.
95
Cấu trúc phần tử bảng phân vùng
96
Bảng phân vùng
80 01 01 00 0B 3F FF 4D 3F 00 00 00 41 0C 34 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
55AA
80010100 010511BF 11000000 6F4C0000
000001C0 5105511F 804C0000 40260000
00004120 510551DF C0720000 804C0000
000041E0 5105D132 40BF0000 12870000
55AA


![os-lec-dta trang 16](../assets/os-lec-dta/p0016.webp)


## Trang 17 — Truy nhập Boot Sector
<a id="p17"></a>

97
Truy nhập Boot Sector
Dùng các hàm API,
Chương trình đọc và đưa ra màn hình nội dung BS của đĩa mềm A: (Hexa và ASCII):
ogram R_BS_A;
es Crt, Dos;
nst s16: string[16]=‘0123456789ABCDEF’;
r B: array[0..511] of char;
reg: registers;
i,j,k: integer;
c: char;
GIN
clrscr;
fillchar(b,sizeof(b),0);
writeln(‘Cho dia vao o A: va bam phim bat
ky.’);
c:=readkey;
98
I := 0;
Repeat
with reg do
begin
dl := 0; { 0 -> A:, 128 -> C:}
dh := 0; {Đầu từ}
cl := 1; {Sector}
ch := 0; {Cylinder}
al := 1; {So Sectors can doc}
ah := 2; {2 -> Read; 3 -> Write;. . .}
es := seg(b);
bx := ofs(b)
end;
99
intr($13,reg);
inc(i)
Until i = 2;
for i := 0 to 511 do
begin
j := b[i] shr 4 + 1;
k := b[i] and $0F + 1;
write(s16[j]:2, s16[k]);
if (i+1) mod 16 = 0 then
begin write(‘ ‘:5);
for j := i-15 to i do
if (b[j] <32) or (b[j] = 255) then
write(‘.’)
else write(chr(b[j]));
100
writeln;
if i = 255 then c:= readkey
end
end;
Repeat
Until keypressed
END.
101
III – QUẢN LÝ BỘ NHỚ
Bộ nhớ tác động nhiều lên độ phức tạp của giải thuật,
Phải giải quyết 2 v/đ trái ngược nhau:
Tiết kiệm bộ nhớ,
Tận dụng tối đa bộ nhớ cho phép.
Phần lớn các chương trình: viết trên ngôn ngữ lập rình: Assembler, VB, JAVA, VC++, . . .
Với người lập trình: CT và thực hiên CT là ánh xạ từ ên sang giá trị.
102
QUẢN LÝ BỘ NHỚ
- Với hệ thống:


![os-lec-dta trang 17](../assets/os-lec-dta/p0017.webp)


## Trang 18 — 1 – CÁC BƯỚC XỬ LÝ CT
<a id="p18"></a>

103
1 – CÁC BƯỚC XỬ LÝ CT
I + J
A + B
A + I 104
CÁC BƯỚC XỬ LÝ CT
- Vai trò của Biên tập (Input/Output),
- Khái niệm bộ nhớ lô gíc.
Biên tập
(Link) Nạp và định vị
(Fetch)
Quản lý bộ nhớ
QL
Tiến trình
QL
Processor
105
CÁC BƯỚC XỬ LÝ CT
Không
tên
gian
Tên
user’s
Hàm
tên
Tên trong
Lô gíc
M
odul đích
M
odul thực
hiện
A
FETCH
Bộ nhớ vật lý
Chương trình thực hiện
Tổ chức bộ
nhớ vật lý?
106
2 – CẤU TRÚC CHƯƠNG TRÌNH
- Bộ nhớ lô gíc:
- Không gắn với máy tính cụ thể,
- Không giới hạn về kích thước,
- Chỉ chứa 1 mô đun hoặc 1 CT,
- Chỉ phục vụ lưu trữ, không thực hiện.
- Quản lý bộ nhớ lô gíc ~ tổ chức chương trình,
- Mỗi cách tổ chức CT ⇔ cấu trúc CT,
- Mọi cấu trúc: đều được sử dụng trong thực tế.
107
CẤU TRÚC CHƯƠNG TRÌNH
Đặc trưng mô đun đích (Object Modul): chứa thông tin về các moduls khác liên quan (các móc nối)  kích thước lớn.
Nhiệm vụ biên tập (Linked): Giải quyết các móc nối.
Các loại cấu trúc chính:
- Cấu trúc tuyến tính,
- Cấu trúc động (Dynamic Structure),
- Cấu trúc Overlay,
- Cấu trúc mô đun,
- Cấu trúc phân trang.
Một chương trình thực hiện có thể chứa nhiều cấu trúc khác nhau.
108
CẤU TRÚC CHƯƠNG TRÌNH
- A) Cấu trúc tuyến tính: CT biên tập tìm và lắp ráp các mô đun thành một mô đun duy nhất, chứa đầy đủ thông tin để thực hiện CT


![os-lec-dta trang 18](../assets/os-lec-dta/p0018.webp)


## Trang 19 — B) CẤU TRÚC ĐỘNG
<a id="p19"></a>

109
Cấu trúc tuyến tính
- Đặc điểm:
- Đơn giản,
- Thời gian thực hiện: min,
- Lưu động (mobilable) cao,
- Tốn bộ nhớ: với mỗi bộ dữ liệu chỉ có 13% -
17% câu lệnh đóng vai trò tích cực.
- Không dùng chung mô đun CT.
110
B) CẤU TRÚC ĐỘNG
- Trong CT nguồn: phải dùng các lệnh
macro hệ thống để nạp, móc nối, xoá
(Load, Attach, Delete) . . . các mô đun khi cần thiết, m0 m0 m0 m0 m0 m2 m2 m2 m1
111
CẤU TRÚC ĐỘNG
- Đặc điểm:
- Đòi hỏi user phải biết cơ chế và công cụ quản lý bộ nhớ,
- Thời gian thực hiện lớn: song song thực hiện với tìm kiếm, nạp và định vị,
- Tiết kiệm bộ nhớ,
- Kém lưu động  khó nạp, cập nhật, xoá.
- Được sử dụng rộng rãi những năm 60-70 và từ 90 đến nay.
- Thích hợp cho các CT hệ thống.
112
CẤU TRÚC ĐỘNG
- Các mô đun nạp trong quá trình thực hiện  vào các files .DLL ( dynamic Link Library)
- WIDOWS 98, WINDOWS XP – thư mục SYSTEM,
SYSTEM32,
- Biên bản cài đặt, uninstall.
- Winword, Excel, Vietkey . . .
- Các ngôn ngữ lập trình: ∃ công cụ tổ chức DLL.
113
C) CẤU TRÚC OVERLAY
Moduls  các lớp, lớp = {các moduls không tồn tại
đồng thời}
Moduls lớp i được gọi bởi moduls lớp i-1,
Thông tin về các lớp: Sơ đồ tổ chức overlay, do user ung cấp cho Link,
Link tạo sơ đồ quản lý overlay,
Supervisor Overlay tổ chức thực hiện.
Đặc điểm:
- Phân phối bộ nhớ theo sơ đồ tĩnh,
- Files .OVL
Ví dụ: FOXPRO, PCSHELL. . . .
114
Modu
mức
Moduls
mức 2
Mod
mức
MỨC 0
MỨC 1
MỨC 2
MỨC 3
RAM
Tổng cộng:


![os-lec-dta trang 19](../assets/os-lec-dta/p0019.webp)


## Trang 20 — D) CẤU TRÚC MODULS E) CẤU TRÚC PHÂN TRANG 3 - QUẢN LÝ BỘNHỚVẬT LÝ
<a id="p20"></a>

115
D) CẤU TRÚC MODULS
- Biên tập riêng từng mô đun,
- Tạo bảng quản lý mô đun để điều khiển thực hiện,
- Đặc điểm:
- Tự động hoàn toàn,
- Không cần phân phối bộ nhớ liên tục,
- Hiệu quả phụ thuộc vào cấu trúc ban đầu của CT nguồn,
- Dễ dàng sử dụng chung mô đun.
116
E) CẤU TRÚC PHÂN TRANG
- CT biên tập như cấu trúc tuyến tính,
- Chia thành các phần bằng nhau – trang,
- Tạo bảng quản lý trang.
- Đặc điểm:
- Tiết kiệm bộ nhớ,
- Hiệu quả không phụ thuộc và cấu trúc ban đầu của
CT nguồn.
117
3 - QUẢN LÝ BỘ NHỚ VẬT LÝ
- Đặc điểm:
- Có kích thước cụ thể,
- Có cấu hình sử dụng cụ thể.
- Phục vụ giai đoạn thực hiện CT:
- Bảo vệ thông tin,
- Bộ nhớ cho dữ liệu.
- Vấn đề:
- Cách tổ chức?
- Xác lập quan hệ với bộ nhớ lô gíc: như thế nào và khi nào?
- Tình huống thiếu bộ nhớ?
118
QUẢN LÝ BỘ NHỚ VẬT LÝ
- Các chế độ quản lý bộ nhớ vật lý:
- Chế độ phân vùng cố định,
- Chế độ phân vùng động,
- Chế độ mô đun,
- Chế phân trang,
- Chế độ kết hợp mô đun và phân trang.
- Mọi chế độ: đều đang được sử dụng.
119
a) Chế độ phân vùng cố định
Bộ nhớ  n phần,
ỗi phần có kích
ước cố định
hông nhất thiết
ng nhau),
dụng như một
nhớ độc lập,
ục vụ thực hiện
CT.
5 KB
A
B
C,B
120
Chế độ phân vùng cố định
- Đặc điểm:
- Mỗi vùng có một danh sách quản lý bộ nhớ tự d
- Mỗi vùng: thực hiện một CT ứng dụng,
- Sơ đồ bảo vệ thông tin: theo toàn vùng.
- Một số CT điều khiển phải dược copy vào từng vùng.
- Phân lớp CT phục vụ để hạn chế lãng phí bộ nhớ,
- Mô hình: Tổ chức đĩa cứng.


![os-lec-dta trang 20](../assets/os-lec-dta/p0020.webp)


## Trang 21 — b) CHẾ ĐỘPHÂN VÙNG ĐỘNG
<a id="p21"></a>

121
Chế độ phân vùng cố định
Công cụ phân bố lại bộ nhớ (SWAPPING):
- Lệnh OP,
- Do OP thực hiện,
- Những vùng nào biên thay đổi: mất thông tin. Lý do:
làm lại DSQL bộ nhó tự do.
Ví dụ: với đĩa cứng: FDISK.
CT điều khiển hệ thống: đơn giản.
Hệ số song song cố định.
122
b) CHẾ ĐỘ PHÂN VÙNG ĐỘNG
- CT  Phân phối vùng bộ
nhớ liên tục đủ thực hiện
và quản lý như bộ nhớ
độc lập.
- ∃ một danh sách QL bộ
nhớ tự do duy nhất.
123
CHẾ ĐỘ PHÂN VÙNG ĐỘNG
Đặc điểm:
- Hệ số song song biến thiên,
- ∃ hiện tượng phân đoạn ngoài (External Fragmentation) 
SWAPPING,
Công cụ SWAPPING:
- Lệnh OP,
- Do OP thực hiện,
- Không mất thông tin.
Nội dung SWAPPING.
Phức tạp của Swapping.
Mô hình quản lý đĩa từ SUBST, DRVSPACE
124
CHẾ ĐỘ PHÂN VÙNG ĐỘNG
125
C) CHẾ ĐỘ QUẢN LÝ THEO MÔ ĐUN
- CT – cấu trúc mô đun,
0
SCB
(Segment Control Block)
126
CHẾ ĐỘ QUẢN LÝ THEO MÔ ĐUN
- Thực hiện CT: địa chỉ dữ liệu phải biểu diễn dưới dạng một cặp
- SCB  RAM, địa chỉ đầu của SCB  R
s
- Segment
Register.
- Để đọc /ghi dữ liệu: cần 2 lần truy nhập tới bộ nhớ:
* (R
s
) + s  truy nhập tới phần tử thứ s∈ SCB,
** Khi D = 1: A+d  truy nhập tới dữ liệu.
№ Mô đun offset


![os-lec-dta trang 21](../assets/os-lec-dta/p0021.webp)


## Trang 22 — D) CHẾ ĐỘPHÂN TRANG
<a id="p22"></a>

127
s
RAM RAM
128
CHẾ ĐỘ QUẢN LÝ THEO MÔ ĐUN
- Đặc điểm:
- Không cần phân phối bộ nhớ liên tục,
- Không đòi hỏi công cụ đặc biệt  có thể áp dụng cho mọi MTĐT,
- Dễ dàng sử dụng chung mô đun giữa các CT,
- Hiệu quả phụ thuộc vào cấu trúc CT nguồn,
- Tồn tại hiện tượng phân đoạn ngoài (External
Fragmentation).
- Thiếu bộ nhớ, phận đoạn ngoài  Swapping
129
CHẾ ĐỘ QUẢN LÝ THEO MÔ ĐUN
- SWAPPING:
- Do hệ thống đảm nhiệm,
- Không mất thông tin,
- Nội dung swapping: đưa một hoặc một số mô đun ra bộ nhớ ngoài, giải phóng chổ nạp mô đun mới.
- Cách chọn mô đun đưa ra: Option
- Mô đun tồn tại lâu nhất trong bộ nhớ,
- Mô đun có lần sử dụng cuối cùng cách đây lâu nhất,
- Mô đun có tần xuất sử dùng thấp nhất.
- IBM PC 286 trở lên:
- Một trong 2 chế độ của 286 và một trong 3 chế độ của 386 trở lên,
- Swapping - ngầm định – tiêu chuẩn 2.
130
D) CHẾ ĐỘ PHÂN TRANG
- Bộ nhớ được chia thành các phần bằng
nhau – các trang (Pages),
- Các trang – đánh số 0, 1, 2, . . . - địa chỉ trang.
131
CHẾ ĐỘ PHÂN TRANG
- CT - cấu trúc phân trang,
- Bảng quản lý trang PCB (Page Control
Block),
DP
AP
132
CHẾ ĐỘ PHÂN TRANG
- Thực hiện CT: địa chỉ dữ liệu phải biểu diễn dưới dạng một cặp
- PCB  RAM, địa chỉ đầu của PCB  R
P
- Page
Register.
- Để đọc /ghi dữ liệu: cần 2 lần truy nhập tới bộ nhớ:
* (R
P
) + p  truy nhập tới phần tử thứ p∈ PCB,
** Khi D
p
= 1: A ∪ d  truy nhập tới dữ liệu.


![os-lec-dta trang 22](../assets/os-lec-dta/p0022.webp)


## Trang 23 — CHẾ ĐỘPHÂN TRANG E) CHẾ ĐỘKẾT HỢP MÔ ĐUN – CHẾ ĐỘPHÂN TRANG PHÂN TRANG
<a id="p23"></a>

133 134
CHẾ ĐỘ PHÂN TRANG
- Đặc điểm:
- Không cần phân phối bộ nhớ liên tục,
- Phải có công cụ kỹ thuật hõ trợ định vị trang,
- Không sử dụng chung mô đun giữa các CT,
- Hiệu quả không phụ thuộc vào cấu trúc CT nguồn,
- Bảng PCB có thể rất lớn,
- Không bị phân đoạn ngoài.
- Thiếu bộ nhớ (mọi trang đều đã được sử dụng)
 Swapping
135
CHẾ ĐỘ PHÂN TRANG
- SWAPPING:
- Do hệ thống đảm nhiệm,
- Không mất thông tin,
- Nội dung swapping: đưa một trang ra bộ nhớ ngoài, giải phóng chổ nạp trang mới.
- Cách chọn trang đưa ra: Option
- Trang tồn tại lâu nhất trong bộ nhớ,
- Trang có lần sử dụng cuối cùngcách đây lâu nhất,
- Trang có tần xuất sử dùng thấp nhất.
- IBM PC 386 trở lên: ngầm định – tiêu chuẩn 2.
136
E) CHẾ ĐỘ KẾT HỢP MÔ ĐUN –
PHÂN TRANG
- Bộ nhớ vật lý – phân trang,
- CT – cấu trúc mô đun,
- Mỗi mô đun – phân trang:
137
CHẾ ĐỘ KẾT HỢP MÔ ĐUN – PHÂN TRANG
138
CHẾ ĐỘ KẾT HỢP MÔ ĐUN – PHÂN
TRANG
- Thực hiện CT: địa chỉ dữ liệu phải biểu diễn dưới dạng một nhóm 3:
- SCB  RAM, địa chỉ đầu của SCB  R
s
- Segment Register.
- Để đọc /ghi dữ liệu: cần 3 lần truy nhập tới bộ nhớ:
* (R
s
) + s  truy nhập tới phần tử thứ s∈ SCB,
** Khi D = 1: A+d  truy nhập tới PCB
s
∈ SCB,
*** Khi D
p
= 1: A ∪ d  truy nhập tới dữ liệu.


![os-lec-dta trang 23](../assets/os-lec-dta/p0023.webp)


## Trang 24 — 4 - QUẢN LÝ BỘNHỚTRONG IBM PC IBM PC IBM PC
<a id="p24"></a>

139
1
300
Rs
= 15
s
12314
12314
150
12395
150
RAM
RAM
81 532
p d
1 405
405000
405532
RAM
140
4 - QUẢN LÝ BỘ NHỚ TRONG
IBM PC
- Bốn mức ưu tiên
(Privilege Levels)
thực hiện CT: 0 ÷ 3, cao
nhất – 0, thấp nhất – 3.
- Nguyên tắc tuy nhập:
một CT chỉ được
quyền truy nhập tới CT
và dữ liệu của CT
bằng hoặc kém ưu tiên
hơn.
Nhân
141
IBM PC
- Bộ nhớ phân phối cho CT - 2 loại: bộ nhớ chung (G) và bộ nhớ riêng (L).
142
IBM PC
- 2 chế độ: Chế độ thực
(XT) và chế độ bảo vệ
(AT).
- Chế độ Real Mode:
ROM
AM
BỘ NHỚ CƠ SỞ
143
Chế độ Protected Mode
MCB
Bộ nhớ vật lý
0
1
2
k
3FFF
Index
144
Chế độ Protected Mode
- Mỗi khối ⇔ MCB (Memory Control Block)
- Bộ nhớ chung ⇔{MCB}  GDT
(Global Descriptor Table).
- Bộ nhớ riêng ⇔{MCB}  LDT
(Local Descriptor Table).
- MCB: 8 Bytes/phần tử.
- Thực hiện CT: GDT  RAM, GDTR
LDT  RAM, LDTR
Lệnh: LGDTR, SGDTR, LLDTR, SLDTR


![os-lec-dta trang 24](../assets/os-lec-dta/p0024.webp)


## Trang 25 — 80386 - PENTUM
<a id="p25"></a>

145
MCB
MCB
A
Thuộc tính D A l
P DPL S E ED W A
Present
Descriptor
Privilege
Level
System
Executable
Expansion
direction
Writable
Accessed
ED
=
0
d = 1
d = 1
146
80286
- Địa chỉ tuyến tính: 32 bits.
- Khả năng:
- Vật lý: AR – 24 bits
- V
ph
= 2^24
- = 16MB
- Lô gic: V
lg
=2^13×21×2^16
- =2^30
- =1 GB
147
MCB
148
80386 - PENTUM
- G = 0 - Chế độ mô đun, đơn vị tính kích thước khối – Byte  L = 220 = 1 MB.
- G = 1 - Chế độ phân trang, đơn vị tính kích thước khối – trang (4 KB)  L = 2^20 P =
2^20×2^12 = 2^32 = 4 GB.
- D = 0 - Chế độ dữ liệu 16 bit,
- D = 1 - Chế độ dữ liệu 32 bit.
149
80386 - PENTUM
- Địa chỉ tuyến tính: 48 bits.
- Khả năng:
- Vật lý: AR – 32 bits
- V
ph
= 2^32
- = 4GB
- Lô gic: V
lg
=2^13×21×2^32
- =2^46
- = 2^6×2^40
- = 64 TB
150
80386 - PENTUM
- Chế độ kết hợp mô đun – phân trang:
- Phân phối bộ nhớ:


![os-lec-dta trang 25](../assets/os-lec-dta/p0025.webp)


## Trang 26 — Phân loại Phân loại Phân loại
<a id="p26"></a>

151
IV – QUẢN LÝ TIẾN TRÌNH
(PROCESS)
- 1 - Định nghĩa tiến trình:
- 2 – Phân loại: kế tiếp và song song,
- Tiến trình song song:
- 152
Phân loại
153
Phân loại
a) Độc lập: Bảo vệ thông tin,
b)Quan hệ thông tin:
- Tiến trình nhận: Tồn tại? Ở đâu? Giai đoạn nào?
- Cơ chế truyền tin:
- Hòm thư,
- I/O Ports,
- Monitor/
154
Phân loại
- c) Phân cấp:
- Tài nguyên cho tiến trình con:
- Hệ thống QL tài nguyên tập trung: từ hệ thống,
- Hệ thống QL tài nguyên phân tán: từ vốn tài nguyên tiến trình chính,
- QL phân tán: Tiến trình chính phải kết thúc sau tiến trình con  POST, WAIT.
- d) Đồng mức:
- Sử dụng chung theo nguyên tắc lần lượt,
- Các hệ thống mô phỏng, trò chơi, . . .
155
3 - BIỂU DIỄN TIẾN TRÌNH SONG
SONG
- Giả thiết: S1, S2, . . ., Sn – các công việc thực hiện song song (Trên 1 hoặc nhiều máy).
1 2 n
156
BIỂU DIỄN
- 2 cách mô tả phổ biến:
PARBEGIN COBEGIN
S
1
; S
1
;
S
2
; S
2
;
. . . . . . . . . . . . . .
S
n
S
n
PAREND; COEND;
Các công việc S
i
được mô tả chính xác
bằng một ngôn ngữ lập trình cụ thể.


![os-lec-dta trang 26](../assets/os-lec-dta/p0026.webp)


## Trang 27 — Yêu cầu
<a id="p27"></a>

157
- TÀI NGUYÊN GĂNG và ĐOẠN GĂNG
Tài nguyên găng: Khả năng phục vụ đồng
thời bị hạn chế, thông thường - bằng 1.
Ví dụ: Máy in, quá trình bán vé máy bay . . .
Đoạn găng (chỗ hẹp) của tiến trình,
Điều độ tiến trình qua đoạn găng: Tổ chức cho mọi tiến trình qua được chổ hẹp của mình.
Giải thuật điều độ phải đảm bảo 4 yêu cầu.
158
Yêu cầu
- i) Đảm bảo tài nguyên găng không phải phục vụ quá khả năng của mình,
- ii) Không để tiến trình nằm vô hạn trong đoạn găng,
- iii) Nếu có xếp hàng chờ thì sớm hay muộn tiến trình cũng qua được đoạn găng,
- iv) Nếu có tiến trình chờ đợi và nếu tài nguyên găng được giải phóng, thì tài nguyên găng phải phục vụ ngay cho tiến trình đang chờ đợi.
159
Công cụ điều độ
Công cụ điều độ: 2 loại:
- Cấp cao: do hệ thống đảm nhiệm, nằm ngoài tiến trình được điều độ,
- Cấp thấp: cài đặt ngay vào trong tiến trình được điều độ.
Các giải thuật điều độ cấp thấp: 3 lớp giải thuật:
- Phương pháp khoá trong,
- Phương pháp kiểm tra và xác lập,
- Kỹ thuật đèn báo.
160
5 – CÁC GIẢI THUẬT ĐIỀU ĐỘ
CẤP THẤP
- Phương pháp khoá trong:
- Nguyên lý:
- Mỗi tiến trình (TT) đặt tương ứng tài nguyên găng với 1 biến ∈ G,
- TT dùng biến này để đánh dấu việc mình đang sử dụng tài nguyên găng,
- Trước khi vào đoạn găng TT phải kiểm tra biến tương ứng của các TT khác và chỉ vào đoạn găng khi không có TT nào đang sử dụng tài nguyên găng.
161
Phương pháp khoá trong
Môi trường ví dụ: Xét trường hợp:
- 2 tiến trình,
- Mỗi TT có một đoạn găng ở đầu,
- 1 tài nguyên găng với khả năng phục vụ:1,
- Các tiến trình lặp vô hạn.
Tránh nhầm lẫn giữa 2 khái niệm:
- Sơ đồ nguyên lý: nêu ý tưởng chung,
- Giải thuật điều độ: sơ đồ hành động để đảm bảo điều độ.
162
SƠ ĐỒ NGUYÊN LÝ
- BEGIN
- Ban đầu k = 0; khoá mở
- PARBEGIN
- tt1: while k = 1 do; <-chờ đợi tích cực
- k := 1;
- <đoạn găng tt1>
- k := 0;
- <phần còn lại của tt1>
- tt2 : while k = 1 do; <-chờ đợi tích cực
- k := 1;
- <đoạn găng tt2>
- k := 0;
- <phần còn lại của tt2>
- PAREND
- END


![os-lec-dta trang 27](../assets/os-lec-dta/p0027.webp)


## Trang 28 — TEST and SET TEST and SET TEST and SET
<a id="p28"></a>

163
KIỂM TRA VÀ XÁC LẬP
(TEST and SET)
- Cơ sở: dùng lệnh máy TS có từ các máy tính thế hệ III trở đi.
164
TEST and SET
- IBM 360/370: ∃ 1 lệnh TS ( mã 92
H
),
- IBM PC: Nhóm lệnh BTS (Binary Test and Set)
L:= G ¬G G ¬G
G:= 1 0 1 0
165
TEST and SET
Sơ đồ điều độ:
166
TEST and SET
Đặc điểm:
- Đơn giản, độ phức tạp không tăng khi số tiến trình tăng. Nguyên nhân: Cục bộ hoá biến và tính liên tục của KT & XL,
- Tồn tại hiện tượng chờ đợi tích cực.
Nguyên nhân: Mỗi TT phải tự đưa mình vào đoạn găng.
167
KỸ THUẬT ĐÈN
BÁO(Semaphore)
Dijsktra đề xuất 1972.
Đề xuất:
- Mỗi tài nguyên găng được đặt tương ứng với một biến nguyên đặc biệt S (Semaphore),
- Ban đầu: S ← Khả năng phục vụ t.ng. găng,
- ∃ 2 lệnh máy P(S) và V(S) thay đổi giá tri của
S, mỗi lệnh làm 2 công việc và làm một cách liên tục.
168
KỸ THUẬT ĐÈN BÁO
- Nội dung lệnh P(S):
* Dec(s);
** If S < 0 then Đưa TT đi xếp hàng.
- Nội dung lệnh V(S):
* Inc(s);
** If S ≤ 0 then Kích hoạt TT đang xếp hàng.


![os-lec-dta trang 28](../assets/os-lec-dta/p0028.webp)


## Trang 29 — KỸ THUẬT ĐÈN BÁO
<a id="p29"></a>

169
KỸ THUẬT ĐÈN BÁO
Thực hiện:
- Vì nhiều lý do, không thể chế tạo MT với 2 lệnh trên,
- Lệnh P(S), V(S)  thủ tục tương ứng.
Đảm bảo tính liên tục:
170
KỸ THUẬT ĐÈN BÁO
- Sơ đồ điều độ:
171
Semaphore nhị phân:
Phần lớn các tài nguyên găng có khả năng phục vụ = 1  S nhị phân.
P(S):
If s = 0 then Xếp_hàng Else s := 0;
V(S):
If dòng_xếp_hàng ≠ NULL then Kích_hoạt
Else s := 1;
Vấn đề đặt tên các thủ tục P và V.
KỸ THUẬT ĐÈN BÁO
172
6 – CÔNG CỤ ĐIỀU ĐỘ CẤP CAO
- Đoạn găng quy ước,
- Biến điều kiện quy ước,
- Monitor hỗ trợ điều độ: cung cấp giá trị cho biến điều kiện quy ước.
- Monitor đóng vai trò vỏ bọc bảo vệ ngăn cách giữa tài nguyên găng và công cụ truy nhập tới nó.
173
7 - BẾ TẮC và CHỐNG BẾ TẮC
Khái niệm bế tắc (Deadlock):
Cùng chờ đợi,
Vô hạn nếu không có tác động từ bên ngoài.
Sẽ không có bế tắc nếu TT T bắt đầu đủ
sớm hay đủ muộn.
174
BẾ TẮC và CHỐNG BẾ TẮC
- Điều kiện xuất hiện bế tắc: hội đủ đồng thời
4 điều kiện:
- ∃ tài nguyên găng,
- Có tổ chức xếp hàng chờ đợi,
- Không phân phối lại tài nguyên,
- ∃ hiện tượng chờ đợi vòng tròn.
- Chống bế tắc: 3 lớp giải thuật:
- Phòng ngừa,
- Dự báo và tránh,
- Nhận biết và khắc phục.


![os-lec-dta trang 29](../assets/os-lec-dta/p0029.webp)


## Trang 30 — Phòng ngừa
<a id="p30"></a>

175
Phòng ngừa
Điều kiện áp dụng:
- Xác xuất xuất hiện bế tắc lớn,
- Các biện phápTổn thất lớn.
Biện pháp: tác động lên một hoặc một số điều kiện gây bế tắc để 4 điều kiện không xuất hiện đồng thời.
Các giải pháp: được áp dụng để nâng cao hiệu quả của hệ thống.
176
Phòng ngừa
- Chống tài nguyên găng:
- Tổ chức hệ thống tài nguyên lô gíc,
- 2 mức truy nhập,
- SPOOL.
- Chống xếp hàng chờ đợi:
- Chế độ phân phối sơ bộ,
- Trước khi ngắt TT: lưu trạng thái (Dump),
- Công cụ:
- Điểm gác (Control Points),
- Điểm ngắt (Break Points)
177
Phòng ngừa
Đặt điểm gác:
- Cố định trong CT,
- Theo tác nhân ngoài
(vd: thời gian)
Ứng dụng:
- Hiệu chỉnh CT,
- Thực hiện các CT dài,
- Với toàn bộ hệ thống: Hibernating.
178
Phòng ngừa
- Phân phối lại tài nguyên:
- Các tài nguyên quan trọng (Bộ nhớ, Processor
. . .) luôn luôn được phân phối lại,
- Chủ yếu: chỉ cần lưu ý các tài nguyên riêng,
- Hệ thống tài nguyên lô gíc: giảm nhu cầu phân phối lại.
- Để phân phối lại: Lưu và khôi phục trạng thái tà nguyên.
179
Phòng ngừa
Chống chờ đợi vòng tròn:
- Phân lớp tài nguyên, tạo thành hệ thống phân cấp,
- Nguyên tắc phân phối: Khi chuyển lớp - phải giải phóng tài nguyên lớp cũ.
180
DỰ BÁO VÀ TRÁNH
- Mỗi lần phân phối một tài nguyên: kiểm tra xem việc phân phối này có thể dẫn đến nguy cơ bế tắc cho một số tiến trình nào đó hay không và là những tiến trình nào?
- Điều kiện môi trường:
- Xác xuất xẩy ra bế tắc nhỏ,
- Tổn thất (nếu có bế tắc) – lớn.


![os-lec-dta trang 30](../assets/os-lec-dta/p0030.webp)


## Trang 31 — NHẬN BIẾT VÀ KHẮC PHỤC
<a id="p31"></a>

181
DỰ BÁO VÀ TRÁNH
- Giải thuật tiêu biểu: “Người chủ ngân hàng”.
- Giả thiết:
- Xét 1 loại tài nguyên, số lượng  tstb,
- n tiến trình,
- Max
i
,
- Ffoi
i
,
- Kt
i
- boolean,
- True – chắc chắn kết thúc được,
- False – trong trường hợp ngược lại.
182
DỰ BÁO VÀ TRÁNH
183
DỰ BÁO VÀ TRÁNH
Tiêu chuẩn dự báo: ngặt,
Dựa vào Kt
i
 biết các TT có nguy cơ bế tắc,
Xử lý trước khi TT bị bế tắc.
Đặc điểm giải thuật:
- Đơn giản,
- Input: Max
i
- tin cậy,
- Mỗi loại tài nguyên ⇔ thủ tục,
- Mỗi lần phân phối  kiểm tra.
184
NHẬN BIẾT VÀ KHẮC PHỤC
- Định kỳ kiểm tra các TT chờ đợi để phát hiện bế tắc,
- Điều kiện áp dụng:
- Xác xuất xẩy ra bế tắc bé,
- Tổn thất (nếu có bế tắc) – bé.
- Áp dụng với phần lớn OS trong thực tế,
- Do OP đảm nhiệm.
185
NHẬN BIẾT VÀ KHẮC PHỤC
- Lệnh OP  các nhóm lệnh phục vụ nhận
biết và khắc phục,
- Nhóm lệnh xem trạng thái (Display
Status),
- Nhóm lệnh tác động lên dòng xếp hàng
TT,
- Nhóm lệnh tác động lên TT,
- Quan trọng: các lệnh huỷ tiến trình,
- Các biện pháp hỗ trợ và ngăn chặn tự
động
186
8 - GỌI TIẾN TRÌNH
- TT có thể cạnh tranh hoặc tương tác với nhau,
- Mối quan hệ tương tác: tuần tự hoặc song song,
- Xác lập quan hệ:
- Lời gọi,
- Cơ chế xử lý sự kiện (Sẽ xét ở chương sau),
- Các cách gọi:
- Trong phạm vi một hệ thống,
- Giữa các hệ thống:
- RI (Remote Invocation),
- RPC (Remote Procedure Call),
- Lý thuyết chung: RMI (Remote Methods Invocation)


![os-lec-dta trang 31](../assets/os-lec-dta/p0031.webp)


## Trang 32 — GỌI TIẾN TRÌNH GỌI TIẾN TRÌNH V – QUẢN LÝ PROCESSOR
<a id="p32"></a>

187
GỌI TIẾN TRÌNH
Sơ đồ gọi:
- Không đối xứng,
- Đối xứng.
Kỹ thuật truyền tham số:
- Theo giá trị,
- Theo địa chỉ,
- CR (Call by Copy/Restore).
188
GỌI TIẾN TRÌNH
- Thông tin tối thiểu để lưu và khôi phục TT:
- Nội dung các thanh ghi,
- Địa chỉ lệnh,
- Vùng bộ nhớ RAM liên quan,
- Vùng bộ nhớ phục vụ của hệ thống,
- Các sự kiện chưa xử lý.
- Phân biệt sơ đồ gọi đối xứng và đệ quy.
189
V – QUẢN LÝ PROCESSOR
- Mục đích: Giảm thời gian chết của
Processor  nâng cao hiệu quả hệ thống,
- Vai trò thiết bị trung tâm: liên kết các bộ phận đọc lập (cứng và mềm) thành hệ thống hoạt động đồng bộ.
- Trong phần này: xét hoạt động của 1
CPU.
190
1 – PROCESSOR LÔ GÍC
191
2 – CÁC TRẠNG THÁI CƠ BẢN
CỦA TIẾN TRÌNH
Đặc trưng các loại trạng thái,
Vấn đề cần giải quyết: 3 loại.
TT
Sẵn sàng
TT
Thực hiện
TT
Chờ đợi
CT
192
VẤN ĐỀ
TT
Sẵn sàng
TT
Thực hiện
TT
Chờ đợi
CT


![os-lec-dta trang 32](../assets/os-lec-dta/p0032.webp)


## Trang 33 — VẤN ĐỀ VẤN ĐỀ VẤN ĐỀ
<a id="p33"></a>

193
VẤN ĐỀ
a) Liên quan tới dòng TT sẵn sàng: Cách tổ chức phục vụ dòng xếp hàng?
194
VẤN ĐỀ
- Trình tự phục vụ tác động lên thời gian chờ đợi trung bình t w
: giả thiết – 3 TT :
1
2
3
195
TT
Sẵn sàng
TT
Thực hiện
TT
Chờ đợi
KT
CT
2 chế độ phục vụ
VẤN ĐỀ
Thời gian thực hiện
iến trình:
- Không đẩy ra (Non-
preemptive),
(Xử lý theo lô)
- Có đẩy ra
(Preemptive)
(Phân chia thời gian)
Lượng tử thời gian:
0.03” ÷ 0.2”.
196
VẤN ĐỀ
- c) Thời điểm đưa TT chờ đợi trở lại sẵn sàng? Cơ chế sự kiện và ngắt.
TT
Sẵn sàng
TT
Thực hiện
TT
Chờ đợi
CT
Thời điểm?
197
3 - ĐIỀU ĐỘ THỰC HIỆN TT
- TT ⇔ thứ tự ưu tiên phục vụ,
- Yêu cầu:
- t
w
 min.
- TT kết thúc.
- Chế độ:
- Một dòng xếp hàng,
- Nhiều dòng xếp hàng.
198
Chế độ một dòng xếp hàng
- a) FCFS (First come – First served):
- Đơn giản,
- ∀ TT kết thúc được,
- Không cần input bổ sung,
- Tw – lớn,
- Non-Preemtipve.


![os-lec-dta trang 33](../assets/os-lec-dta/p0033.webp)


## Trang 34 — Chếđộmột dòng xếp hàng Chếđộmột dòng xếp hàng Chếđộmột dòng xếp hàng Chếđộnhiều dòng xếp hàng
<a id="p34"></a>

199
Chế độ một dòng xếp hàng
- b) SJN (Shortest Job – Next):
- Thời gian thực hiện ít  ưu tiên cao,
- T
w
giảm,
- TT dài có nguy cơ không kết thúc được,
- Khó dự báo thời điểm phục vụ TT,
- Non-Preemtipve,
- Input: Thời gian thực hiện TT.
200
Chế độ một dòng xếp hàng
- c) SRT (Shortest Remaining Time):
- Thứ tự ưu tiên phục vụ: xác định theo lượng thời gian còn lại cần thiết để kết thúc TT,
- t
w
giảm mạnh,
- Các đặc trưng khác: tương tự như SJN,
- TT dài càng có nguy cơ không kết thúc được!
- Ở các chế độ Non-Preemtipve: cần có t lim
 huỹ
TT hoặc đưa về thứ tự ưu tiên thấp nhất.
201
Chế độ một dòng xếp hàng
d) RR (Round
Robin):
- Preemtipve,
- ∀ TT - kết thúc
đươc,
- Khả năng đối
thoại với TT,
- Ưu tiên thích
đáng với TT dài:
phân lớp phục vụ
với t lớn hơn.
10%
10%
10%
10%
10%
10%
10%
10%
10%
10%
t (lượng tử
thời gian)
Bổ sung
TT mới
202
Chế độ nhiều dòng xếp hàng
203
4 - NGẮT và XỬ LÝ NGẮT
- Định nghĩa ngắt
(Interrupt):
- Cơ chế Sự kiện và
Ngắt: từ MT thế hệ III,
- IBM 360/370 – 7 loại
sự kiện,
- IBM PC – 256 loại sự
kiện.
204
PHÂN LOẠI NGẮT
- Ngắt trong và ngắt ngoài,
- Ngắt trong: /0, tràn ô, . . .
- Ngắt ngoài: I/O Int, Timer, . . .
- Ngắt chắn được và không chắn được:
- Chắn được: i/o Int,
- Không chắc được: Timer Int.
- Ngắt cứng và ngắt mềm.


![os-lec-dta trang 34](../assets/os-lec-dta/p0034.webp)


## Trang 35 — 5 - Xửlý ngắt trong IBM PC
<a id="p35"></a>

205
XỬ LÝ NGẮT
Mức xử lý I
Mức xử lý II
206
CT con và CT xử lý ngắt
207
5 - Xử lý ngắt trong IBM PC
Ngắt ⇔ Pointer (4 bytes),
Véc tơ ngắt = {Pointers} (1 KB),
Khối bộ nhớ xử lý ngắt,
Nét đặc biệt:
- ∃ các ngắt | Pointer  Bảng tham số (Int 11, 1E, 41, . . .),
- Ngắt KT CT – Int 20, Ngắt thường trú CT Int 27,
- Ngắt R/W đĩa theo địa chỉ tuyệt đối – Int 25, 26,
- ∃ ngắt tương ứng với việc bấm phím (Int 05, 1B),
- Ngăt OS mô phỏng xử lý các sự kiện (Int 21),
- Một số sự kiện: dành cho user tạo ngắt mềm  Lập trình hướng sự kiện (EOP).
208
VI - CẤU HÌNH và QUẢN LÝ HỆ
THỐNG
- 1 - Hệ thống nhiều Processors.
- Các loại cấu hình:
- Cấu hình phân cấp,
- Liên kết linh hoạt,
- Đẳng cấu,
- Quản lý tiến trình:
- S – tài nguyên găng,
- TS  S  điều độ,
- Đảm bảo toàn vẹn chức năng và toàn vẹn cấu hình
209
CẤU HÌNH và QUẢN LÝ HỆ THỐNG
2 - Bảo vệ hệ thống:
Nguy cơ:
- Mất hoặc hỏng dữ liệu,
- Sử dụng tài nguyên với mục đích xấu,
- Truy nhập không đăng ký,
- Dò rỉ thông tin.
Cơ chế bảo vệ:
- Nguyên lý ngăn chặn,
- Nguyên lý cho phép.
Giải thuật và biện pháp bảo vệ: linh hoạt, thường xuyên thay đổi.
210
CẤU HÌNH và QUẢN LÝ HỆ THỐNG
- 3 – Thiết kế và xây dựng hệ thống:
- Nguyên lý tập trung: WINDOWS, UNIX,
OS IBM, . . .
- Nguyên lý “Thử và sai”: LINUX:
- Không có đề xuất hướng chung,
- Mã nguồn mở cho phép mọi người nghiên cứu, bổ sung sửa đổi,
- Phát triển theo nguyên lý tự điều chỉnh,
- Giao diện: User tự trang bị.


![os-lec-dta trang 35](../assets/os-lec-dta/p0035.webp)


## Trang 36 — 4 - Hệ thống của Microsoft
<a id="p36"></a>

211
4 - Hệ thống của Microsoft
- .


![os-lec-dta trang 36](../assets/os-lec-dta/p0036.webp)
