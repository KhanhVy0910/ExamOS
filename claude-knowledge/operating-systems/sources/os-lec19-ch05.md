# HDH_chuong 5_2019_color.pdf

- doc_id: `os-lec19-ch05`
- nguồn: `operating-systems/lectures/drive-download-20261229T133712Z-1-001.zip!/HDH_chuong 5_2019_color.pdf`
- loại: slides
- số trang: 46
- origin: extracted (tự động, nguyên văn)


## Trang 1 — Hệ Điều Hành
<a id="p1"></a>

Hệ Điều Hành
(Nguyên lý các hệ điều hành)
BỘ MÔN KHOA HỌC MÁY TÍNH
VIỆN CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG
TRÌNH BÀY: ĐỖ TUẤN ANH
ANHDT@SOICT.HUST.EDU.VN


![os-lec19-ch05 trang 1](../assets/os-lec19-ch05/p0001.webp)


## Trang 2 — Chương 5 Quản lý vào ra
<a id="p2"></a>

Chương 5 Quản lý vào ra
①Nguyên tắc quản lý chung
②Dịch vụ vào ra của hệ thống
③ Hệ thống vào ra đĩa


![os-lec19-ch05 trang 2](../assets/os-lec19-ch05/p0002.webp)


## Trang 3 — Chương 5: Quản lý vào ra 1. Nguyên tắc chung
<a id="p3"></a>

Chương 5: Quản lý vào ra
1. Nguyên tắc chung
•Giới thiệu
•Ngắt và xử lý ngắt


![os-lec19-ch05 trang 3](../assets/os-lec19-ch05/p0003.webp)


## Trang 4 — Thiết bị vào ra
<a id="p4"></a>

Chương 5: Quản lý vào ra
1. Nguyên tắc chung
1.1 Giới thiệu
Thiết bị vào ra
• Đa dạng, nhiều loại thiết bị, mỗi loại có nhiều kiểu khác nhau


![os-lec19-ch05 trang 4](../assets/os-lec19-ch05/p0004.webp)


## Trang 5 — Quan điểm
<a id="p5"></a>

Chương 5: Quản lý vào ra
1. Nguyên tắc chung
1.1 Giới thiệu
Thiết bị vào ra
Quan điểm
• kỹ thuật: là các thiết bị với bộ VXL, motor, các linh kiện khác
• lập trình: Giao diện như phần mềm để nhận lệnh, thực hiện và trả kết quả về


![os-lec19-ch05 trang 5](../assets/os-lec19-ch05/p0005.webp)


## Trang 6 — • Phân loại thiết bị ngoại vi • khối (Đĩa từ, băng từ)
<a id="p6"></a>

Chương 5: Quản lý vào ra
1. Nguyên tắc chung
1.1 Giới thiệu
Thiết bị vào ra
• Phân loại thiết bị ngoại vi
• khối (Đĩa từ, băng từ)
• Thông tin được lưu trữ có kích thước cố định và địa chỉ riêng
• Có thể đọc ghi 1 khối độc lập với khối khác
• Tồn tại thao tác định vị thông tin (seek)
• ký tự (Máy in, Bàn phím, chuột,..)
• Chấp nhận luồng ký tự, không có cấu trúc khối
• Không có thao tác định vị thông tin
• Loại khác: Đồng hồ


![os-lec19-ch05 trang 6](../assets/os-lec19-ch05/p0006.webp)


## Trang 7 — • Thiết bị ngoại vi (Tbnv) đa dạng và nhiều loại • CPU không biết hết ⇒ Không tồn tại tín hiệu riêng cho từng thiết bị
<a id="p7"></a>

Thiết bị điều khiển I
Chương 5: Quản lý vào ra
1. Nguyên tắc chung
1.1 Giới thiệu
• Thiết bị ngoại vi (Tbnv) đa dạng và nhiều loại
• CPU không biết hết ⇒ Không tồn tại tín hiệu riêng cho từng thiết bị
• Processor không điều khiển trực tiếp thiết bị
• TBNV được nối với hệ thống qua thiết bị điều khiển (D.C -
Device Controller-Bộ điều khiển thiết bị)
• Các mạch điện tử được cắm trên các khe cắm (slot) của mainboard máy tính


![os-lec19-ch05 trang 7](../assets/os-lec19-ch05/p0007.webp)


## Trang 8 — Thiết bị điều khiển II
<a id="p8"></a>

Thiết bị điều khiển II
Chương 5: Quản lý vào ra
1. Nguyên tắc chung
1.1 Giới thiệu


![os-lec19-ch05 trang 8](../assets/os-lec19-ch05/p0008.webp)


## Trang 9 — Thiết bị điều khiển II
<a id="p9"></a>

Thiết bị điều khiển II
Chương 5: Quản lý vào ra
1. Nguyên tắc chung
1.1 Giới thiệu
• Mỗi TBĐK có thể điều khiển được
1,2,4,.. Tbnv
• Tùy theo số giắc cắm có trên
TBĐK
• Nếu giao diện điều khiển chuẩn
(ANSI, IEEE, ISO,...) có thể nối
tới nhiều thiết bị khác
• Mỗi TBĐK có các thanh ghi riêng để làm việc với CPU
• Dùng các không gian địa chỉ đặc biệt cho các thanh ghi:
cổng vào ra


![os-lec19-ch05 trang 9](../assets/os-lec19-ch05/p0009.webp)


## Trang 10 — Thiết bị điều khiển III
<a id="p10"></a>

Thiết bị điều khiển III
Chương 5: Quản lý vào ra
1. Nguyên tắc chung
1.1 Giới thiệu


![os-lec19-ch05 trang 10](../assets/os-lec19-ch05/p0010.webp)


## Trang 11 — Thiết bị điều khiển                                                        IV
<a id="p11"></a>

• Giao diện TBĐK và TBNV: Giao diện mức rất thấp
• Sector = 512bytes = 4096bits
• Bộ điều khiển đĩa phải đọc/ghi các bit và nhóm lại thành các sector
• HĐH chỉ làm việc với các TBĐK
• Thông qua các thanh ghi điều khiển của thiết bị
• Các câu lệnh và tham số sẽ được đưa vào các thanh ghi điều khiển
• Khi 1 lệnh được bộ điều khiển chấp nhận, CPU sẽ để cho bộ điều khiển hoạt động một mình và nó quay sang làm công việc khác
• Khi lệnh thực hiện xong, bộ điều khiển sẽ báo cho CPU bằng tín hiệu ngắt
• CPU sẽ lấy KQ và trạng thái thiết bị thông qua các thanh ghi điều khiển
Chương 5: Quản lý vào ra
1. Nguyên tắc chung
1.1 Giới thiệu
Thiết bị điều khiển IV


![os-lec19-ch05 trang 11](../assets/os-lec19-ch05/p0011.webp)


## Trang 12 — Trình điều khiển thiết bị (Device driver)
<a id="p12"></a>

Trình điều khiển thiết bị (Device driver)
Chương 5: Quản lý vào ra
1. Nguyên tắc chung
1.1 Giới thiệu
• Là đoạn mã trong nhân của hệ thống cho phép tương tác trực tiếp với phần cứng thiết bị
• Cung cấp 1 giao diện chuẩn cho các Tbvr khác nhau
• Các device driver thường được chia làm 2 mức
• Mức cao : Được truy nhập qua các lời gọi hệ thống
• Cài đặt tập lời gọi chuẩn như open(), close(), read(), write()...
• Là giao diện của nhân HĐH với trình điều khiển
• Luồng mức cao khởi động thiết bị thực hiện vào/ra và sau đó đặt luồng điều khiển tạm nghỉ
• Mức thấp: Được thực hiện như 1 thủ tục ngắt
• Đọc dữ liệu đầu vào, hoặc đưa khối dữ liệu tiếp theo ra ngoài
• Đánh thức luồng tạm nghỉ mức trên khi vào/ra kết thúc


![os-lec19-ch05 trang 12](../assets/os-lec19-ch05/p0012.webp)


## Trang 13 — Chu kỳ của một yêu cầu vào ra
<a id="p13"></a>

Chu kỳ của một yêu cầu vào ra
Chương 5: Quản lý vào ra
1. Nguyên tắc chung
1.1 Giới thiệu


![os-lec19-ch05 trang 13](../assets/os-lec19-ch05/p0013.webp)


## Trang 14 — Giao tiếp thiết bị ngoại vi với hệ điều hành
<a id="p14"></a>

Giao tiếp thiết bị ngoại vi với hệ điều hành
Chương 5: Quản lý vào ra
1. Nguyên tắc chung
1.1 Giới thiệu
• Sau khi HĐH gửi yêu cầu ra tbnv, HĐH cần phải biết
• Tbnv hoàn thành yêu cầu vào ra
• Tbnv gặp lỗi
• Có thể thực hiện theo 2 p/pháp Ngắt và thăm dò
• Ngắt (I/O interrupts)
• Tbnv phát sinh ra 1 tín hiệu ngắt để báo cho CPU biết
• IRQ: Đường dẫn vật lý đến bộ quản lý ngắt
• Ánh xạ các tín hiệu IRQ thành các vector ngắt
• Gọi tới chương trình xử lý ngắt
• Thăm dò (polling)
• HĐH chu kỳ kiểm tra thanh ghi trạng thái của thiết bị
• Lãng phí chu kỳ thăm dò nếu thao tác vào ra không thường xuyên
• Các thiệt bị hiện thời có thể kết hợp cả 2 p/pháp (VD Các thiết bị mạng băng thông cao)
• Ngắt khi gói tin đầu tiên tới
• Thăm dò với các gói tin tiếp theo cho tới khi vùng đệm rỗng


![os-lec19-ch05 trang 14](../assets/os-lec19-ch05/p0014.webp)


## Trang 15 — Chương 5: Quản lý vào ra 1. Nguyên tắc chung
<a id="p15"></a>

Chương 5: Quản lý vào ra
1. Nguyên tắc chung
•Giới thiệu
•Ngắt và xử lý ngắt


![os-lec19-ch05 trang 15](../assets/os-lec19-ch05/p0015.webp)


## Trang 16 — Ngắt là phương tiện để cho các thiết bị khác trong hệ
<a id="p16"></a>

Khái niệm ngắt
Chương 5: Quản lý vào ra
1. Nguyên tắc chung
1.2 Ngắt và xử lý ngắt
Ngắt là phương tiện để cho các thiết bị khác trong hệ thống báo cho processor biết trạng thái của nó
Ngắt là hiện tượng dừng đột xuất chương trình để chuyển sang thực hiện chương trình khác ứng với một sự kiện nào đó xảy ra
• Ngắt >< chương trình con !?


![os-lec19-ch05 trang 16](../assets/os-lec19-ch05/p0016.webp)


## Trang 17 — • Theo nguồn gốc • Ngắt bên trong • Ngắt bên ngoài
<a id="p17"></a>

Phân loại ngắt
Chương 5: Quản lý vào ra
1. Nguyên tắc chung
1.2 Ngắt và xử lý ngắt
• Theo nguồn gốc
• Ngắt bên trong
• Ngắt bên ngoài
• Theo thiết bị
• Ngắt cứng
• Ngắt mềm
• Theo khả năng quản lý
• Ngắt che được
• Ngắt không che được
• Theo thời điểm ngắt
• Yêu cầu
• Báo cáo


![os-lec19-ch05 trang 17](../assets/os-lec19-ch05/p0017.webp)


## Trang 18 — ① Ghi nhận đặc trưng sự kiện gây ngắt vào ô nhớ cố định ② Ghi nhận trạng thái của tiến trình bị ngắt
<a id="p18"></a>

Xử lý ngắt
Chương 5: Quản lý vào ra
1. Nguyên tắc chung
1.2 Ngắt và xử lý ngắt
① Ghi nhận đặc trưng sự kiện gây ngắt vào ô nhớ cố định
② Ghi nhận trạng thái của tiến trình bị ngắt
③ Chuyển địa chỉ của chương trình xử lý ngắt vào thanh ghi con trỏ lệnh
• Sử dụng bảng vector ngắt (IBM-PC)
④ Thực hiện chương trình xử lý ngắt
⑤ Khôi phục lại tiến trình bị ngắt


![os-lec19-ch05 trang 18](../assets/os-lec19-ch05/p0018.webp)


## Trang 19 — Chương 5 Quản lý vào ra
<a id="p19"></a>

Chương 5 Quản lý vào ra
①Nguyên tắc quản lý chung
②Dịch vụ vào ra của hệ thống
③Hệ thống vào ra đĩa


![os-lec19-ch05 trang 19](../assets/os-lec19-ch05/p0019.webp)


## Trang 20 — Chương 5: Quản lý vào ra 2. Dịch vụ vào ra của hệ thống 2.1 Vùng đệm
<a id="p20"></a>

Chương 5: Quản lý vào ra
2. Dịch vụ vào ra của hệ thống
2.1 Vùng đệm
•Vùng đệm (Buffer)
•Quản lý lỗi vào ra
•Kỹ thuật SPOOL


![os-lec19-ch05 trang 20](../assets/os-lec19-ch05/p0020.webp)


## Trang 21 — • Đặc trưng của Tbnv: hoạt động chậm • Kích hoạt thiết bị • Chờ đợi thiết bị đạt được trạng thái h/động thích hợp
<a id="p21"></a>

Khái niệm chung
Chương 5: Quản lý vào ra
2. Dịch vụ vào ra của hệ thống
2.1 Vùng đệm
• Đặc trưng của Tbnv: hoạt động chậm
• Kích hoạt thiết bị
• Chờ đợi thiết bị đạt được trạng thái h/động thích hợp
• Chờ đợi các thao tác vào ra được thực hiện
• Đảm bảo hiệu năng của hệ thống cần
• Giảm số lượng thao tác vào ra, làm việc với từng khối dữ liệu
• Thực hiện song song thao tác vào ra với các t/tác khác
• Thực hiện trước các phép truy nhập
Vùng đệm: Vùng nhớ trung gian, làm nơi lưu trữ thông tin trong các thao tác vào ra


![os-lec19-ch05 trang 21](../assets/os-lec19-ch05/p0021.webp)


## Trang 22 — • Vùng đệm vào
<a id="p22"></a>

Phân loại vùng đệm 1
Chương 5: Quản lý vào ra
2. Dịch vụ vào ra của hệ thống
2.1 Vùng đệm
• Vùng đệm vào
• Có thể thực hiện ngay phép truy nhập dữ liệu
• Ví dụ đọc đĩa
• Vùng đệm ra
• Thông tin được đưa ra vùng đệm, khi nào vùng đệm đầy sẽ đưa ra thiết bị


![os-lec19-ch05 trang 22](../assets/os-lec19-ch05/p0022.webp)


## Trang 23 — Phân loại vùng đệm 2
<a id="p23"></a>

Phân loại vùng đệm 2
Chương 5: Quản lý vào ra
2. Dịch vụ vào ra của hệ thống
2.1 Vùng đệm
• Vùng đệm gắn với thiết bị
• Được xây dựng khi mở thiết bị/file
• Phục vụ riêng cho thiết bị bị xóa khi đóng thiết bị
• Thích hợp khi các thiết bị có cấu trúc bản ghi vật lý khác nhau
• Vùng đệm gắn với hệ thống
• Xây dựng khi khởi tạo hệ thống, không gắn với thiết bị cụ thể
• Tồn tại trong suốt quá trình hoạt động của hệ thống
• Mở file/thiết bị ⇒ Gắn với 1 vùng đệm có sẵn
• Khi đóng file/thiết bị⇒ vùng đệm được trả về hệ thống
• Thích hợp khi các thiết bị có cấu trúc bản ghi vật lý chung
• Tránh việc tạo xóa vùng đệm nhiều lần
• Vùng đệm trở thành các tài nguyên găng ⇒ phải điều độ


![os-lec19-ch05 trang 23](../assets/os-lec19-ch05/p0023.webp)


## Trang 24 — • Vùng đệm trung chuyển • Vùng đệm vào
<a id="p24"></a>

Phân loại vùng đệm 3
Chương 5: Quản lý vào ra
2. Dịch vụ vào ra của hệ thống
2.1 Vùng đệm
• Vùng đệm trung chuyển
• Vùng đệm vào
• Vùng đệm ra
• Vùng đệm xử lý
• Vùng đệm vòng tròn
• Vùng đệm vào
• Vùng đệm ra
• Vùng đệm xử lý


![os-lec19-ch05 trang 24](../assets/os-lec19-ch05/p0024.webp)


## Trang 25 — Chương 5: Quản lý vào ra 2. Dịch vụ vào ra của hệ thống 2. 2 Quản lý lỗi vào ra
<a id="p25"></a>

Chương 5: Quản lý vào ra
2. Dịch vụ vào ra của hệ thống
2. 2 Quản lý lỗi vào ra
•Vùng đệm (Buffer)
•Quản lý lỗi vào ra
•Kỹ thuật SPOOL


![os-lec19-ch05 trang 25](../assets/os-lec19-ch05/p0025.webp)


## Trang 26 — Đặt vấn đề
<a id="p26"></a>

Đặt vấn đề
Chương 5: Quản lý vào ra
2. Dịch vụ vào ra của hệ thống
2.2 Quản lý lỗi vào ra
• Lỗi luôn có thể xảy ra tại mọi bộ phận của hệ thống
• Phần cứng: Intel 486?
• Phần mềm: Win 98 ?
• Tbnv: Hay gặp lỗi do tác động của môi trường
• Xử lý lỗi ⇒ Trách nhiệm của hệ thống
• Được quan tâm ngay tại giai đoạn thiết kế, chế tạo
• Kiểm tra chẵn/lẻ (parity check)
• Tổng kiểm tra (check sum)
• Các phép kiểm tra do phần cứng/phần mềm đảm nhiệm
• Yêu cầu sử dụng linh hoạt các phép kiểm tra


![os-lec19-ch05 trang 26](../assets/os-lec19-ch05/p0026.webp)


## Trang 27 — Xử lý lỗi
<a id="p27"></a>

Xử lý lỗi
Chương 5: Quản lý vào ra
2. Dịch vụ vào ra của hệ thống
2.2 Quản lý lỗi vào ra
• Phát hiện lỗi -> hệ thống cố gắng khắc phục bằng cách t/hiện lại nhiều lần
• Nếu lỗi ổn định ⇒Cố gắng khôi phục lại thông tin ban đầu
• Trường hợp lưu trữ, để đảm bảo chất lượng thông tin
• TBĐK đọc lại kết quả vừa lưu trữ
• So sánh với thông tin gốc/So sánh 2 tổng kiểm tra
• Kết quả báo cho hệ thống để có xử lý tương ứng
⇒ Lặp lại thao tác/ Thông báo lỗi
• Thiết bị vào ra thường cung cấp mã trả về (return code)
• Phân tích và đánh giá dựa trên mã nhận được


![os-lec19-ch05 trang 27](../assets/os-lec19-ch05/p0027.webp)


## Trang 28 — Chương 5: Quản lý vào ra 2. Dịch vụ vào ra của hệ thống 2.3 Kỹ thuật SPOOL
<a id="p28"></a>

Chương 5: Quản lý vào ra
2. Dịch vụ vào ra của hệ thống
2.3 Kỹ thuật SPOOL
•Vùng đệm (Buffer)
•Quản lý lỗi vào ra
•Kỹ thuật SPOOL


![os-lec19-ch05 trang 28](../assets/os-lec19-ch05/p0028.webp)


## Trang 29 — Kỹ thuật SPOOL (Simultaneous peripheral operation on-line)
<a id="p29"></a>

Kỹ thuật SPOOL (Simultaneous peripheral operation on-line)
Chương 5: Quản lý vào ra
2. Dịch vụ vào ra của hệ thống
2.3 Kỹ thuật SPOOL
• Trên phương diện lập trình, Tbvr là
• Trạm nhận các yêu cầu từ chương trình và thực hiện
• Trả các mã trạng thái để hệ thống phân tích
-> có thể dùng phần mềm mô phỏng các Tbvr
• Tbvr có thể coi như tiến trình
• Được điều độ theo quy tắc quản lý TT
• Mục đích
• Mô phỏng quá trình điều khiển, quản lý Tbnv
• Kiểm tra hoạt động của các thiết bị đang chế tạo
• Tạo hiệu ứng sử dụng song song cho các thiết bị truy nhập tuần tự


![os-lec19-ch05 trang 29](../assets/os-lec19-ch05/p0029.webp)


## Trang 30 — Kỹ thuật SPOOL: Ví dụ máy in ảo
<a id="p30"></a>

Kỹ thuật SPOOL: Ví dụ máy in ảo
Chương 5: Quản lý vào ra
2. Dịch vụ vào ra của hệ thống
2.3 Kỹ thuật SPOOL


![os-lec19-ch05 trang 30](../assets/os-lec19-ch05/p0030.webp)


## Trang 31 — Kỹ thuật SPOOL: Ví dụ nhập xuất thông tin
<a id="p31"></a>

Chương 5: Quản lý vào ra
2. Dịch vụ vào ra của hệ thống
2.3 Kỹ thuật SPOOL
Kỹ thuật SPOOL: Ví dụ nhập xuất thông tin


![os-lec19-ch05 trang 31](../assets/os-lec19-ch05/p0031.webp)


## Trang 32 — Chương 5 Quản lý vào ra
<a id="p32"></a>

Chương 5 Quản lý vào ra
①Nguyên tắc quản lý chung
②Dịch vụ vào ra của hệ thống
③Hệ thống vào ra đĩa


![os-lec19-ch05 trang 32](../assets/os-lec19-ch05/p0032.webp)


## Trang 33 — Chương 5: Quản lý vào ra 3. Hệ thống vào ra đĩa 3.1 Cấu trúc đĩa từ
<a id="p33"></a>

Chương 5: Quản lý vào ra
3. Hệ thống vào ra đĩa
3.1 Cấu trúc đĩa từ
•Cấu trúc đĩa từ
•Điều phối truy nhập đĩa


![os-lec19-ch05 trang 33](../assets/os-lec19-ch05/p0033.webp)


## Trang 34 — Cấu trúc
<a id="p34"></a>

Cấu trúc
Chương 5: Quản lý vào ra
3. Hệ thống vào ra đĩa
3.1 Cấu trúc đĩa từ
• Mô hình hóa như mảng một chiều các khối logic
• Khối logic là đơn vị trao đổi nhỏ nhất
• Ánh xạ liên tiếp các khối logic tới các sector của đĩa
• Khối 0 là sector đầu mặt 0 rãnh/Cylinder ngoài cùng
• Ánh xạ theo trật tự: Sector → Header → Track/Cylinder
• Ít phải dịch chuyển đầu từ khi đọc các sector kế tiếp nhau


![os-lec19-ch05 trang 34](../assets/os-lec19-ch05/p0034.webp)


## Trang 35 — Vấn đề truy nhập đĩa
<a id="p35"></a>

Vấn đề truy nhập đĩa
Chương 5: Quản lý vào ra
3. Hệ thống vào ra đĩa
3.1 Cấu trúc đĩa từ
• HĐH có trách nhiệm sử dụng hiệu quả phần cứng
• Với đĩa: Thời gian truy nhập nhanh và băng thông cao
• Băng thông được tính dựa trên
• Tổng số bytes đã trao đổi
• Khoảng t/gian từ y/cầu dịch vụ đầu tiên cho tới khi hoàn thành
• Thời gian truy nhập gồm 2 phần
• T/gian định vị (seek time) : T/gian dịch chuyển đầu từ tới cylinders chứa sector cần truy nhập
• Độ trễ quay (Rotational latency) :T/gian chờ đợi để đĩa quay tới sector cần truy nhập


![os-lec19-ch05 trang 35](../assets/os-lec19-ch05/p0035.webp)


## Trang 36 — • Mục đích: cực tiểu hóa thời gian định vị
<a id="p36"></a>

Vấn đề truy nhập đĩa
Chương 5: Quản lý vào ra
3. Hệ thống vào ra đĩa
3.1 Cấu trúc đĩa từ
• Mục đích: cực tiểu hóa thời gian định vị
• Thời gian định vị ≈khoảng cách dịch chuyển
• Hàng đợi yêu cầu
• Đĩa và bộ đ/khiển
• sẵn sàng -> y/cầu truy nhập đc thực hiện ngay
• chưa sẵn sàng -> y/cầu đc đặt trong hàng đợi
• Hoàn thành 1 y/cầu truy nhập đĩa -> lựa chọn y/cầu nào?


![os-lec19-ch05 trang 36](../assets/os-lec19-ch05/p0036.webp)


## Trang 37 — Chương 5: Quản lý vào ra 3. Hệ thống vào ra đĩa 3.2 Điều phối truy nhập đĩa
<a id="p37"></a>

Chương 5: Quản lý vào ra
3. Hệ thống vào ra đĩa
3.2 Điều phối truy nhập đĩa
•Cấu trúc đĩa từ
•Điều phối truy nhập đĩa


![os-lec19-ch05 trang 37](../assets/os-lec19-ch05/p0037.webp)


## Trang 38 — Tồn tại một số t/toán điều phối dịch vụ cho y/cầu vào ra đĩa FCFS:First Come First Served SSTF: Shortest Seek Time First
<a id="p38"></a>

Các thuật toán
Chương 5: Quản lý vào ra
3. Hệ thống vào ra đĩa
3. 2 Điều phối truy nhập đĩa
Tồn tại một số t/toán điều phối dịch vụ cho y/cầu vào ra đĩa
FCFS:First Come First Served
SSTF: Shortest Seek Time First
SCAN
C-SCAN: Circular SCAN
LOOK/C-LOOK
Giả thiết
• Các yêu cầu truy nhập 98, 183, 37, 122, 14, 124, 65, 67
• Đầu đọc đang ở cylinder 53


![os-lec19-ch05 trang 38](../assets/os-lec19-ch05/p0038.webp)


## Trang 39 — Truy nhập theo trật tự yêu cầu
<a id="p39"></a>

FCFS
Chương 5: Quản lý vào ra
3. Hệ thống vào ra đĩa
3. 2 Điều phối truy nhập đĩa
Truy nhập theo trật tự yêu cầu ⇒Không hiệu quả
Yêu cầu truy nhập 98, 183, 37, 122, 14, 124, 65, 67
45
85
59
85
108
110
2
146
Tổng: 630


![os-lec19-ch05 trang 39](../assets/os-lec19-ch05/p0039.webp)


## Trang 40 — Chọn truy nhập có t/gian định vị từ vị trí hiện tại nhỏ nhất
<a id="p40"></a>

SSTF
Chương 5: Quản lý vào ra
3. Hệ thống vào ra đĩa
3. 2 Điều phối truy nhập đĩa
Chọn truy nhập có t/gian định vị từ vị trí hiện tại nhỏ nhất ⇒Có thể tồn tại y/c phải đợi vô hạn do y/c mới x/hiện gần đầu đọc hơn (tương tự
SJF)
Yêu cầu truy nhập 98, 183, 37, 122, 14, 124, 65, 67
12
2
2
23
84
24
59
30
Tổng: 236


![os-lec19-ch05 trang 40](../assets/os-lec19-ch05/p0040.webp)


## Trang 41 — SCAN
<a id="p41"></a>

SCAN
Chương 5: Quản lý vào ra
3. Hệ thống vào ra đĩa
3. 2 Điều phối truy nhập đĩa
Đầu từ dich chuyển từ cylinder ngoài cùng đến cylinder trong cùng và quay ngược lại. Phục vụ cho các yêu cầu gặp trên đường đi
Yêu cầu truy nhập 98, 183, 37, 122, 14, 124, 65, 67
15
23
24
65 2
31
2
14
Tổng: 235
59
Đầu từ đang dịch về phía cylinder 0


![os-lec19-ch05 trang 41](../assets/os-lec19-ch05/p0041.webp)


## Trang 42 — C-SCAN
<a id="p42"></a>

C-SCAN
Chương 5: Quản lý vào ra
3. Hệ thống vào ra đĩa
3. 2 Điều phối truy nhập đĩa
Nguyên tắc: Xử lý các cylinders như một danh sách nối vòng: Cylinder ngoài cùng nối tiếp với cylinder trong cùng
• Đầu từ d/chuyển từ cylinder ngoài cùng -> cylinder trong cùng
• Phục vụ cho các y/cầu gặp trên đường đi
• Khi tới Cylinder trong cùng, quay ngược lại Cylinder ngoài cùng
• Không phục vụ cho các y/cầu gặp trên đường đi
• Nhận xét:
• Thu được thời gian đợi đồng nhất hơn thuật toán SCAN
• Khi đầu đọc đạt tới 1 phía của đĩa (cylinders trong cùng, ngoài cùng), mật độ các y/cầu xuất hiện ở phía bên kia > vị trí hiện tại (do vừa đi qua).
• Các y/cầu này cũng đợi lâu hơn ⇒ Quay ngay lập tức về phía bên kia


![os-lec19-ch05 trang 42](../assets/os-lec19-ch05/p0042.webp)


## Trang 43 — C-SCAN
<a id="p43"></a>

C-SCAN
Chương 5: Quản lý vào ra
3. Hệ thống vào ra đĩa
3. 2 Điều phối truy nhập đĩa
Đầu từ dich chuyển từ cylinder ngoài cùng đến cylinder trong cùng và quay ngược lại. Phục vụ cho các yêu cầu gặp trên đường đi
Yêu cầu truy nhập 98, 183, 37, 122, 14, 124, 65, 67


![os-lec19-ch05 trang 43](../assets/os-lec19-ch05/p0043.webp)


## Trang 44 — LOOK/ C-LOOK
<a id="p44"></a>

LOOK/ C-LOOK
Chương 5: Quản lý vào ra
3. Hệ thống vào ra đĩa
3. 2 Điều phối truy nhập đĩa
Phiên bản của SCAN/C-SCAN: Đầu đọc không di chuyển tới các cylinders ngoài/trong cùng mà chỉ đến các y/cầu xa nhất về 2 phía rồi quay lại ngay
Yêu cầu truy nhập 98, 183, 37, 122, 14, 124, 65, 67


![os-lec19-ch05 trang 44](../assets/os-lec19-ch05/p0044.webp)


## Trang 45 — Vấn đề lựa chọn thuật toán
<a id="p45"></a>

Vấn đề lựa chọn thuật toán
Chương 5: Quản lý vào ra
3. Hệ thống vào ra đĩa
3. 2 Điều phối truy nhập đĩa
• SSTF: Phổ biến, hiệu quả hơn FCFS
• SCAN/C-SCAN hoạt động tốt hơn cho hệ thống có nhiều y/cầu truy nhập đĩa
• Không gặp vấn đề "starvation: chờ đợi quá lâu"
• Hiệu quả của các t/toán phụ thuộc số lượng và kiểu các y/cầu
• Y/cầu truy xuất đĩa bị ảnh hưởng bởi các p/pháp phân phối đĩa cho file
• P/phối liên tục: đưa ra các y/cầu truy xuất lân cận nhau
• P/phối liên kết/ chỉ mục: có thể gồm các khối được phân bố rộng rãi trên đĩa
• T/toán điều phối truy nhập đĩa có thể được viết như những modul riêng biệt của HĐH cho phép có thể thay thế bởi các t/toán khác khi cần thiết
• Cả SSTF và LOOK đều có thể là lựa chọn hợp lý cho t/ toán mặc định


![os-lec19-ch05 trang 45](../assets/os-lec19-ch05/p0045.webp)


## Trang 46 — 1. Nguyên tắc quản lý chung
<a id="p46"></a>

Kết chương
Chương 5: Quản lý vào ra
1. Nguyên tắc quản lý chung
1. Giới thiệu
2. Ngắt và xử lý ngắt
2. Dịch vụ vào ra của hệ thống
1. Vùng đệm (Buffer)
2. Quản lý lỗi vào ra
3. Kỹ thuật SPOOL
3. Hệ thống vào ra đĩa
1. Cấu trúc đĩa từ
2. Điều phối truy nhập đĩa


![os-lec19-ch05 trang 46](../assets/os-lec19-ch05/p0046.webp)
