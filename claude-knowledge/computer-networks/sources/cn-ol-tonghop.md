# MMT_tonghop-1.pdf

- doc_id: `cn-ol-tonghop`
- nguồn: `computer-networks/lectures/đề cương ôn tập/MMT_tonghop-1.pdf`
- loại: outline
- số trang: 27
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

Câu 1. Hiểu rõ định nghĩa mạng và nêu ví dụ?
-Mạng là tập hợp các phương tiện kỹ thuật cho phép truyền thông tin giữa hai điểm bất kỳ, ở một khoảng cách bất kỳ
+ truyền thông tin bằng sóng ánh sáng trên đường dây cáp quan: kỹ thuật quang học
+truyền tt bằng tín hiệu điện trên đường dây cáp đồng: kỹ thuật điện
+trên phạm vi toàn thế giới
-Một cách trong suốt: Vd mạng điện thoại, mạng internet,…
-Với chi phí hợp lý
VD:
-Gửi sách từ người sử dụng A ( Việt Nam ) đến người sử dụng B ( Mỹ)
Thông tin: sách, được đóng gói thành bưu kiện
Gửi bưu kiện bằng máy bay: kỹ thuật hàng không và nhiều kỹ thuật khác
Giữa hai điểm bất kỳ: từ VN -> Mỹ
- một cách trong suốt : mất tgian 2 tuần
- chi phí hợp lý:
+ giá thành của dịch vụ hợp lý
+người sử dụng lựa chọn dịch vụ hợp lý trong nhiều dịch vụ khác nhau (DHL, UPS…)
Câu2: Các thành phần của mạng? Ví dụ cho các mạng cụ thể (Internet, điện thoại cố định…)
Các thành phần cơ bản của mạng:
- Thiết bị đầu cuối
Mạng điện thoại: máy điện thoại, máy Fax
Mạng internet: máy tính, laptop, bàn phím,máy in…
-đường truyền ( kết nối)
Cáp đồng truyền tín hiệu
Cáp quang(nhựa, thuỷ tinh) truyền sóng ánh sáng
Môi trường không khí truyền sóng điện từ
-Nút mạng
Mạng điện thoại: bộ tập trung thuê bao, tổng đài thuê bao, tổng đài chuyển tiếp
Mạng Internet: router, gateway…
Câu 3.Phân loại đường truyền khác nhau. Tài nguyên của đường truyền đặc trưng bởi tham số gì?
- Đơn công(simplex): 1 kết nối chỉ truyền 1 chiều, không được truyền theo chiều ngược lại
+ ví dụ: đài phát thanh
- Bán song công (half-duplex): 1 kết nối có thể truyền hai chiều nhưng không đồng thời. Nếu truyền 2 chiều đồng thời trên 1 kết nối -> xung đột
+VD: bộ đàm
-song công(duplex): 2 kết nối truyền 2 chiều đồng thời,không xảy ra xung đột
+VD: điện thoại
- Có hướng: cáp đồng, cáp quang
+ có hướng, cáp đồng xoắn
+ có hướng, cáp đồng trục
+ có hướng, cáp quang
- Không hướng: môi trường không dây
Wireless LAN, WAN(4G), Bluetooth, vệ tinh…
Tài nguyên của đường truyền đặc trưng cho khả năng truyền dẫn
Câu 4. Các phương pháp phân loại mạng? Phân tích ưu nhược điểm của các loại mạng, phạm vi ứng dụng và so sánh?
-Phân loại mạng theo khoảng cách
PAN (personal area network) : mạng cá nhân, kết nối các thiết bị đầu cuối cá nhân, phạm vi 5-10 m ( tai nghe, chuột , lap,..)


## Trang 2
<a id="p2"></a>

LAN (local area network): mạng cục bộ,kết nối các thiết bị đầu cuối trong phạm vi cơ quan, đơn vị, <1km
MAN (Metropolitan area network): mạng nội thị, kết nối trong phạm vi thành phố, vài chục Km
WAN (wide area network) : Mạng diện rộng, kết nối ở phạm vi toàn thế giới, vài trăm đến vài ngàn km
-Phân loại mạng theo cấu hình : tuyến tính, vòng, lưới , sao
+ tuyến tính(bus) :
o Nhiều thiết bị đầu cuối kết nối
với nhau bởi một đường truyền
duynhất, tại một thời điểm,
thiết bị chỉ gửi hoặc nhận
o Bán song công ➔ Xẩy ra hiện tượng xung đột (collision) o Broadcast: tín hiệu do 1 thiết bị phát ra lan truyền theo hai chiều
➔ Cần có các phương pháp đa truy cập (multiple access) o Độ tin cậy của mạng thấp do phụ thuộc vào độ tin cậy của đườngtruyền, giá thành thấp
➔ Áp dụng cho các mạng cục bộ, diện rộng
+ Vòng (ring):
o Một đường truyền duy nhất, điểm đầu hợp với điểm cuối o Truyền tín hiệu theo một chiều duy nhất o Độ tin cậy của mạng thấp, giá thành thấp o Không phải broadcast o Bán song công: tại một thời điểm, thiết bị chỉ gửi hoặc nhận
➔ Xẩy ra hiện tượng xung đột (collision)
➔ Cần có các phương pháp đa truy cập (multiple access) o Độ tin cậy của mạng thấp do phụ thuộc vào độ tin cậy của đườngtruyền, giá thành thấp
➔ Áp dụng cho các mạng nội thị, cục bộ
+Mạng lưới (grid, mesh)
o Hai nút mạng kết nối với nhau từng đôi một o Số kết nối tăng nhanh khi N tăng: N*(N-1)/2 o Độ tin cậy cao, giá thành cao
➔ Áp dụng cho các mạng nội thị có số nút nhỏ
➔ Không xẩy ra hiện tượng xung đột
+Mạng sao( star)
o Một trung tâm (hub, switch) ở giữa, kết nối các thiết bị đầu cuối với nhau o Kết nối bởi 1 đường truyền (bán song công) hoặc bởi 2 đường truyền (songcông)
➔ Xung đột xẩy ra khi kết nối bán song công o Số kết nối = số thiết bị o Độ tin cậy, giá thành, khả năng mở rộng phụ thuộc vào trung tâm kết nối
➔ Áp dụng cho các mạng nội thị, cục bộ
Câu 5. Tại sao cần có các phương pháp đa truy cập để giải quyết xung đột?
Do đối với mạng lưới, việc kết nối các nút mạng với nhau từng đôi một sẽ khiến số kết nối tăng nhanh, giá thành rất cao như vậy các mạng cục bộ thường sử dụng cấu hình tuyến tính, vòng, sao.


## Trang 3
<a id="p3"></a>

o Vòng, tuyến tính, sao: một đường truyền duy nhất kết nối nhiều thiết bị đầu cuối với nhau (bán songcông) ➔ Xẩy ra hiện tượng xung đột (collision) ➔ Cần có các phương pháp đa truy cập o Bán song công ➔ Tài nguyên đường truyền hạn chế chia sẻ giữa nhiều người sử dụng với nhau nên cầncó các phương pháp đa truy cập để thực hiện việc chia sẻ tài nguyên đường truyền theo các cách khác nhau và tránh xung đột
Câu 6.Mô tả quá trình xẩy ra xung đột trong mạng đường dây cáp đồng?
** đây là quá trình xảy ra xung đột nói chung!!
+ A và C cùng lắng nghe đường truyền, đường truyền rỗi, A gửi trước
+ C không hay biết và cũng gửi Xung đột xẩy ra tại một điểm gần C khi hai tín hiệu ngược chiều nhau gặp nhau
+ A và C sẽ lần lượt nhận được tín hiệu phản hồi, so sánh với tín hiệu gửi đi và phát hiện xung đột
+ Cả hai trạm sẽ cùng phải hủy bản tin đã gửi đi bằng cách không phát tiếp
+ Các trạm muốn nhận sẽ không nhận được cờ hiệu kết thúc bản tin và sẽ coi như bản tin không hợp lệ
+ A và C cũng có thể gửi đi tín hiệu jam signal (bản tin PURGE) đặc biệt với điện áp tăng gấp đôi, dài 32 bits để báo cho các trạm khác biết đang có xung đột
+ A và C thực hiện truyền lại
Câu 7.Tín hệu có thể biểu diễn theo sự thay đổi của các tham số nào? Để chuyển đổi giữa các phương pháp biểu diễn này, người ta sử dụng phép biến đổi nào?
Theo sự thay đổi về thời gian hoặc tần số, hai phuuơng pháp biểu diễn này tương đương nhau.
□ Trên miền thời gian - Tín hiệu tương tự (analog) vàsố (digital) o Cường độ tín hiệu biến thiên một cách liên tục theo thờigian ➔ tín hiệu tương tự (analog) o Cường độ tín hiệu biến thiên một cách rời rạc theo thờigian ➔ tín hiệu số (digital)
□ Trên miền tần số - Phổ và dải tần
o Phổ (spectrum) của tín hiệu
o Dải tần (bandwidth) của tín hiệu: Fmin - Fmax
Để chuyển đổi giữa các pp biểu diễn này, ta sử dụng phép biến đổi Fourier.
Câu 8.Giải thích thế nào là tín hiệu tương tự và tín hiệu số?


![cn-ol-tonghop trang 3](../assets/cn-ol-tonghop/p0003.webp)


## Trang 4
<a id="p4"></a>

Tín hiệu liên tục(analog) : Cường độ tín hiệu biến thiên một cách liên tục theo thời gian
Tín hiệu số ( digital) : cường độ tín hiệu biến thiên một cách rời rạc theo thời gian ( chỉ gồm 2 mức cao và thấp ( ứng với 1 và 0 trong máy tính )).
Câu 9: Định nghĩa phổ và dải tần của tín hiệu?
+ Phổ của tín hiệu: Là biểu diễn của tín hiệu trên miền tần số. Biến đổi qua lại tín hiệu giữa miền thời gian và miền tần số được thực hiện bởi cặp biến đổi Fourier.
+ Dải tần của tín hiệu: là phạm vi mà tín hiệu cung cấp hiệu suất tốt nhất, chẳng hạn như mức tín hiệu hữu ích với độ méo chấp nhận được. Ngoài phạm vi này là dải tàn số không hữu dụng.
Câu 10: Các bước để chuyển đổi tín hiệu từ dạng tương tự sang dạng số? Hiểu rõ bản chất của từng bước này?


![cn-ol-tonghop trang 4](../assets/cn-ol-tonghop/p0004.webp)


## Trang 5
<a id="p5"></a>

ADC Analog digital converter


![cn-ol-tonghop trang 5](../assets/cn-ol-tonghop/p0005.webp)


## Trang 6
<a id="p6"></a>

Câu 11:Hiểu rõ bản chất của chuyển mạch kênh và phân tích được tính chất của chuyển mạch kênh.


![cn-ol-tonghop trang 6](../assets/cn-ol-tonghop/p0006.webp)


## Trang 7
<a id="p7"></a>

Câu 12. Hiểu rõ bản chất của chuyển mạch gói và phân tích được tính chất của chuyển mạch gói


![cn-ol-tonghop trang 7](../assets/cn-ol-tonghop/p0007.webp)


## Trang 8
<a id="p8"></a>

Câu 13. Cấu trúc của một router trên Internet có những loại nào? Trong các loại đó, loại nào thường được sử dụng để mô hình hoá và tính toán đánh giá hiệu năng mạng?
Câu 14. Công thức tính toán trễ


![cn-ol-tonghop trang 8](../assets/cn-ol-tonghop/p0008.webp)


## Trang 9
<a id="p9"></a>


![cn-ol-tonghop trang 9](../assets/cn-ol-tonghop/p0009.webp)


## Trang 10
<a id="p10"></a>

Câu 15. Những dịch vụ cơ bản của mạng
- Dịch vụ truyền thoại (voice)
+ Truyền thoại dưới dạng tương tự: 0-4KHz
+Truyền thoại dưới dạng số: 13Kbps - 64Kbps
- Dịch vụ truyền âm thanh (sound)
+Truyền âm thanh dưới dạng tương tự: 0-20MHz
+Truyền âm thanh dưới dạng số: 300Kbps
- Dịch vụ truyền hình ảnh tĩnh/động (image)
+Truyền hình ảnh dưới dạng tương tự: 0-6MHz
+Truyền hình ảnh dưới dạng số: vài trăm Kbps đến 6Mbps
- Dịch vụ truyền số liệu (data)
+Truyền số liệu (tập hợp các ký tự) dưới dạng số: vài chục bps đến vài Gbps
+Biến đổi ký tự thành bít nhị phân (0 và 1): Sử dụng các phương pháp mã hoá khác nhau (Moorse, ASCII, Unicode)
Câu 16. Nêu rõ các mốc quan trọng trong sự ra đời và quá trình phát triển của Internet trên thế giới?
- 1961
oKleinrock áp dụng lý thuyết hàng đợi để chứng minh tính hiệu quả của kỹ thuật chuyển mạch gói, nền tảng của
Internet
- 1964, 1967, 1969, 1972
+1964: Dự án ARPANET (Advance Research Project Agency) ra đời
+1969: Triển khai nút đầu tiên của mạng ARPANET
+ 1972: 15 nút
-Đến năm 1979
+ARPANET có 200 nút
- 1980-1990
+NSFNET được thành lập.
+National Science Foundation: Phục vụ cho nghiên cứu khoa học, do sự quá tải của ARPANET
+Phát triển nhiều giao thức khác nhau như TCP/IP, SMTP, FTP, DNS
+ 10.000 nút
- 1990-2000
+Công nghệ Web (hypertext, HTML, HTTP…) phát triển mạnh mẽ
+Xuất hiện nhiều ứng dụng mới: chat, chia sẻ file ngang hàng
+50 triệu nút, 100 triệu người dùng, tốc độ Gbps
-2008 – đến nay
+Triển khai các mạng truy cập tốc độ cao (10-100’s Mbps)
+Triển khai công nghệ Software Defined Networking từ năm 2008


![cn-ol-tonghop trang 10](../assets/cn-ol-tonghop/p0010.webp)


## Trang 11
<a id="p11"></a>

+Triển khai rộng rãi các công nghệ 4G/5G, WiFi
+Triển khai các dịch vụ trên “cloud” (e.g., Amazon Web Services, Microsoft Azure)
+Từ năm 2017, số lượng các smartphone kết nối với Internet tăng mạnh
+18 tỷ thiết bị kết nối với Internet năm 2017
Câu 17. Nêu rõ các mốc quan trọng trong sự phát triển của Internet tại Việt nam?
Câu 18. Khi xây dựng các hệ thống phức tạp, tại sao cần phải phân lớp?
+ Đối với các hệ thống phức tạp, phân tầng giúp đơn giản hoá hệ thống bằng việc phân chia chứcnăng
+ Cho phép xác định rõ nhiệm vụ của mỗi bộ phận và quan hệ giữa chúng
+ Cho phép dễ bảo trì và nâng cấp hệ thống
+ Thay đổi bên trong một bộ phận không ảnh hưởng đến các bộ phận khác
Câu 19. Tại sao cần phải có mô hình OSI? Đặc điểm của mô hình OSI?


![cn-ol-tonghop trang 11](../assets/cn-ol-tonghop/p0011.webp)


## Trang 12
<a id="p12"></a>

Câu 20. Nguyên tắc phân lớp của mô hình OSI là gì?
+Không thiết kế quá nhiều tầng
+Ranh giới giữa các tầng được thiết kế đơn giản nhất có thể
+Các tầng khác nhau thực hiện các chức năng khác nhau
+Các chức năng tương tự nhau được thực hiện trong cùng tầng
+Tại mỗi tầng, có thể thay đổi các chức năng của một tầng nhưng không làm thay đổi ranh giới và các tầng bên trên hoặc bên dưới nó
+Một tầng chỉ có thể giao tiếp với tầng ngay bên trên hoặc bên dưới nó
+Trong trường hợp cần thiết, có thể chia tầng thành các tầng nhỏ hơn
+Trong trường hợp cần thiết, cho phép bỏ qua các lớp con
Câu 21. Định nghĩa lớp, giao thức, dịch vụ, hệ thống con của mô hình OSI?


![cn-ol-tonghop trang 12](../assets/cn-ol-tonghop/p0012.webp)


## Trang 13
<a id="p13"></a>

Câu 22. Các tham số đặc trưng cho chất lượng dịch vụ của mô hình OSI là gì?
- Tốc độ trung bình, tốc độ cực đại
- Trễ trung bình, trễ cực đại, biến thiên trễ
- Tỉ lệ lỗi bít
- Tỷ lệ lỗi của đơn vị dữ liệu
- Tỷ lệ đơn vị dữ liệu tăng gấp đôi
Tỷ lệ đơn vị dữ liệu sắp xếp không đúng thứ tự
Câu 23.Trao đổi thông tin giữa hai lớp trong mô hình OSI là gì?
-(N)-Service Data Unit – SDU:
+SDU của lớp N là đơn vị dữ liệu để hai thực thể của hai lớp cùng mức (N+1) có thể trao đổi dữ liệu với nhau.
-(N)-Protocol Data Unit-PDU:
+Là đơn vị dữ liệu của lớp N bao gồm đơn vị dữ liệu của lớp N và thông tin điều khiển của lớp N, được định nghĩa bởi giao thức của lớp N.
-(N)-Protocol-Control-Information:
+Là thông tin trao đổi giữa các thực thể của lớp N sử dụng kết nối của lớp (N-1)
Câu 24. Chức năng của các lớp trong mô hình OSI?


![cn-ol-tonghop trang 13](../assets/cn-ol-tonghop/p0013.webp)


## Trang 14
<a id="p14"></a>

Câu 25. Tại sao cần phải có mô hình TCP/IP? Chức năng của các lớp trong mô hình TCP/IP?
Câu 26. so sánh TCP/IP và OSI
Giống :
- OSI và TCP/IP đều có kiến trúc phân lớp.
- OSI và TCP/IP đều có lớp Network và lớp Transport.
- OSI và TCP/IP cùng sử dụng kỹ thuật chuyển Packet.
Khác:
Gg search
27. Cấu trúc của Hub trong mạng cục bộ?
Hub: nhận tín hiêụ từ một cổng, khuếch đại và gửi ra các đầu ra còn lại.
o Không có ma trận chuyển mạch, không có bộ đệm.


![cn-ol-tonghop trang 14](../assets/cn-ol-tonghop/p0014.webp)


## Trang 15
<a id="p15"></a>

o Đảm nhiệm chức năng tầng 1
28. Cấu trúc của Switch trong mạng cục bộ?
Switch là thiết bị chuyển mạch, lưu trữ khung trong bộ đệm, sử dụng ma trận chuyển mạch để kết nối một đầu vào với một đầu ra.
o Đảm nhiệm chức năng tầng 1 và 2
o Chuyển mạch cho khung tin dựa trên địa chỉ MAC với cơ chế tự học
29. Các tham số nào cho phép đánh giá hiệu năng của các phương pháp đa truy cập để giải quyết xung đột trong mạng
LAN?
o Xác suất xảy ra xung đột
o Hiệu suất truyền thành công (Lượng thông tin truyền thành công/tài nguyên kết nối) o Công bằng (fairness) giữa các thiết bị đầu cuối
30. Phân loại các phương pháp đa truy cập để giải quyết xung đột?
o Đa truy cập tĩnh (channel partitioning)
Chia tài nguyên của đường truyền thành nhiều phần cố định bằng nhau. 3 phương pháp.
- Chia thành nhiều dải tần nhỏ bằng nhau. (FDMA)
- Chia thành nhiều khe thời gian của các khung thời gian.(TDMA)
- CDMA : chia theo mã.
o Đa truy cập động (random access)
- Không chia tài nguyên của đường truyền mà cấp tài nguyên cho các thiết bị tuỳ theo yêu cầu thực tế tại từng thời điểm như thế nào
- Xẩy ra xung đột: giải quyết xung đột
o Sử dụng thẻ bài (taking turns by tokens)
- Chỉ được phép truyền khi đến lượt (nhận được thẻ bài)
31. Phân tích và so sánh hai phương pháp đa truy cập FDMA và TDMA?
o TDMA (Time Division Multiple Access)
- Tài nguyên của đường truyền trên miền thời gian:được chia thành nhiều phần
- Mỗi trạm được phép sử dụng một phần à Mỗi trạm được phép truy cập vào đường truyền tại một khe thời gian cố định của các khung thời gian liên tiếp nhau.
o FDMA (Frequency Division Multiple Access)
- Băng thông của đường truyền được chia thành các dải nhỏ (tần số).
- Mỗi trạm được sử dụng một dải nhỏ để truyền.
32. Nẳm vững phương pháp đa truy cập ALOHA và Slotted ALOHA cùng cách tính hiệu suất truyền thành công?
o Aloha : Khi một thiết bị đầu cuối có dữ liệu để truyền à Sẽ truyền ngay lập tứ
- Frame-time: thời gian để truyền hết một frame có kích thước lớn nhất
- Khi một nút mạng cần truyền dữ liệu:
o Frame đầu tiên: truyền ngay. Nếu có đụng độ thì truyền lại với xác suất p o Các frame sau: truyền với xác suất là p o Trong 1 frame-time chỉ được truyền 1 frame
- Xác suất xẩy ra xung đột: cao
o Slotted Aloha: Tất các khung có cùng chiều dài và thời gian được chia thành các khe slotted, bội số của t
- Trạm chỉ được phép truyền tại thời điểm bắt đầu của các khe thời gian
- Nếu hai trạm cùng truyền tại một khe thời gian à xung đột xẩy ra tại trạm nhận
- Nếu không có xung đột: trạm có thể truyền khung ở khe tiếp theo
- Nếu có xung đột: trạm truyền lại khung với xác suất p cho đến khi truyền thành công o Cách tính hiệu suất truyền thành công:
*(công thức chép lại từ ảnh trang)*
- Xác suất để 1 trạm truyền khung thành công trong 1 khe thời gian = $p(1-p)^{N-1}$
- Xác suất để any node truyền thành công là = $Np(1-p)^{N-1}$
- Hiệu suất truyền cao nhất: là giá trị p* để maximize giá trị $Np(1-p)^{N-1}$
33. Thế nào là CSMA và phạm vi áp dụng của nó? So sánh ba phiên bản của CSMA (1-persistent, non-persistent, p- persistent?
o CSMA: Khi có dữ liệu để truyền, lắng nghe đường truyền đang rỗi hoặc bận
- Nếu đường truyền rỗi à mới truyền
- Nếu đường truyền bận à trễ truyền


## Trang 16
<a id="p16"></a>

o Áp dụng trong mạng đường dây cáp đồng
Ba phiên bản CSMA:
34. Phân tích hoạt động của từng phiên bản trên?
o CSMA 1-persistent
- Khi có dữ liệu để truyền -> Lắng nghe đường truyền đang rỗi hay bận
- Nếu đường truyền rỗi ->Truyền
- Nếu đường truyền bận -> Kiên trì chờ đến khi đường truyền rỗi -> Truyền
Xảy ra xung đột nếu 2 khung tin cùng đợi.
o CSMA p-persistent
- Khi có dữ liệu để truyền -> Lắng nghe đường truyền đang rỗi hay bận
- Nếu đường truyền bận -> Kiên trì chờ đến khi đường truyền rỗi -> Truyền
- Nếu đường truyền rỗi -> Truyền với xác suất p và trễ truyền với xác suất 1-p o CSMA non-persistent
- Khi có dữ liệu để truyền -> Lắng nghe đường truyền đang rỗi hay bận
- Nếu đường truyền rỗi ->Truyền
- Nếu đường truyền bận -> Chờ một khoảng thời gian ngẫu nhiên và truy cập lại
35. Các tham số ảnh hưởng đến xung đột trong mạng đường dây cáp đồng hoạt động theo phương pháp đa truy cập
CSMA?
- Chiều dài đường truyền càng lớn thì tp càng lớn làm xác suất sảy ra xung đột càng lớn
- Kích thước gói càng lớn thì tc càng lớn thì xác suất truyền thành công càng nhỏ
36. Trình bầy cơ chế Backoff để giải quyết xung đột trong phương pháp đa truy cập CSMA?
o Truyền lại được thực hiện sau khi trễ truyền một số lần khe thời gian (slot time) o Số khe thời gian của lần truyền lại thứ n được lựa chọn theo phân bố đều 0 ≤ r < 2^k với k=min(n,10) o 1 slot time = K*512 bits. Ví dụ với bản 10Mbps, 1 slot time = K*512/10/106
Ví dụ:
- Lần truyền lại thứ nhất K=1: số khe thời gian phân bố đều 0, 1 với xác suất đều là 0.5
- Lần truyền lại thứ hai K=2: số khe thời gian được lựa chọn theo phân bố đều 0, 1, 2, 3 với xác suất đều là 0.25
- Lần truyền lại thứ K=3, số khe thời gian được lựa chọn theo phân bố đều là 0, 1, 2, 3, 4, 5, 6, 7 với xác suất đều là
0.125
37. Phân tích hoạt động của phương pháp đa truy cập CSMA/CA? Tại sao cần có cơ chế RTS/CTS trong mạng không dây sử dụng phương pháp đa truy cập CSMA/CA?


![cn-ol-tonghop trang 16](../assets/cn-ol-tonghop/p0016.webp)


## Trang 17
<a id="p17"></a>

CSMA/CA dùng trên đường truyền mạng không dây, truyền trên 1 dải tần.
Cần cơ chế RTS/CTS để tránh những xung đột do cộng hưởng với những trạm khác trong quá trình truyền tin.
38. Trình bầy phương pháp đa truy cập sử dụng thẻ bài?
Token passing
- Bit trạng thái : rỗi hay bận
- Nút mạng nhận được thẻ bài rỗi, không mang dữ liệu : được phép truyền dữ liệu oThiết lập trạng thái thẻ bài về trạng thái bận oTổ chức dữ liệu để truyền, thẻ bài trở thành tiêu đề của frame oSau khi truyền xong dữ liệu : thiết lập trạng thái thẻ bài là rỗi
- Nút đích : sao chép dữ liệu trên frame và trả lại frame cho nút nguồn
- Token Ring : vòng luân chuyển thẻ bài là vòng vật lý
- Token Bus : vòng luân chuyển thẻ bài là vòng logic
- Hiệu suất thấp, trễ lớn, độ tin cậy phụ thuộc vào trạm master
39. Phạm vi ứng dụng của các phương pháp đa truy cập ?
40. Các phương pháp đa truy cập được cài đặt tại các thiết bị đầu cuối trong mạng LAN như thế nào?


![cn-ol-tonghop trang 17](../assets/cn-ol-tonghop/p0017.webp)


## Trang 18
<a id="p18"></a>

41. Sự phát triển của Ethernet và các phiên bản của Ethernet?
42. Mục đích của các phương pháp mã hoá đường dây tại lớp vật lý của mạng Ethernet?
43. Trình bầy phương pháp mã hoá đường dây của các mạng 10BaseT Ethernet, cáp đồng


![cn-ol-tonghop trang 18](../assets/cn-ol-tonghop/p0018.webp)


## Trang 19
<a id="p19"></a>

44. Phương pháp mã hoá đường dây của mạng Gigabit Ethernet 40Gbps
45. Trình bầy 6 bước của phương pháp đa truy cập Ethernet 10Mbps CSMA/CD 1-persistent CSMA/CD
46. Tại sao phải kết nối mạng ở lớp MAC? Vấn đề gì sẽ xảy ra nếu xây dựng một mạng LAN với số nút lớn và bảo phủ một vùng địa lý rộng?
47. Phân loại các thiết bị kết nối mạng LAN: lớp vật lý và lớp MAC?
48. Khái niệm Hub?
- Hub là một thiết bị mạng cơ bản được sử dụng để kết nối nhiều máy tính hay thiết bị điện tử khác nhau trong cùng mạng LAN. Khi một gói dữ liệu đến một cổng, nó được sao chép và gửi tới tất cả các cổng khác.
- Hub còn được xem như một Repeater (bộ mở rộng vùng phủ sóng) với nhiều cổng. Thông thường, một Hub sẽ có từ 4 đến 24 cổng, tuy nhiên cũng có Hub có số cổng nhiều hơn.


![cn-ol-tonghop trang 19](../assets/cn-ol-tonghop/p0019.webp)


## Trang 20
<a id="p20"></a>

- 49. Khái niệm Bridge?
- Bridge trong mạng máy tính, còn được gọi là switch Layer 2, là một loại thiết bị mạng, được sử dụng để tách mạng thành các phần. Trong mô hình OSI, một bridge hoạt động ở layer-2, tức là lớp liên kết dữ liệu. Chức năng chính của thiết bị này là kiểm tra lưu lượng đến và kiểm tra xem nên lọc hay chuyển tiếp lưu lượng đó.
- Bridge tương tự như repeater và hub ở chỗ chúng truyền dữ liệu đến mọi node. Tuy nhiên, các bridge duy trì bảng địa chỉ Media Access Control (MAC) ngay sau khi chúng phát hiện ra các segment mới, vì vậy các lần truyền tiếp theo sẽ chỉ được gửi đến người nhận mong muốn.
- 50. Bridge theo chuẩn IEEE802.1d?
Ae tra slide thầy thanh có luôn nhá, dài vl :<


![cn-ol-tonghop trang 20](../assets/cn-ol-tonghop/p0020.webp)


## Trang 21
<a id="p21"></a>

51.
52. Kết nối nhiều mạng LAN ở lớp MAC có khả thi? Các khó khăn gặp phải là gì?
53. Các yêu cầu khi thiết kế mạng Internet là gì?


![cn-ol-tonghop trang 21](../assets/cn-ol-tonghop/p0021.webp)


## Trang 22
<a id="p22"></a>

54. Phân tích kỹ thuật chuyển mạch gói?
- Dữ liệu được chia thành các gói nhỏ (thông thường là 1000B) để truyền đi o Mỗi gói bao gồm: phần điều khiển (header), phần dữ liệu (payload) o Phần điều khiển bao gồm: địa chỉ đích, địa chỉ nguồn
- K thiết lập các chặng kết nối xuyên suốt với tốc độ cố định từ A -> B
- Tại mỗi nút (node) thực hiện Store and Forward:
o Lưu trữ tại bộ nhớ đệm
o Căn cứ địa chỉ đích tra bảng định tuyến o Chuyển gói ra đường truyền đến nút tiếp theo o Lặp lại cho đến khi dữ liệu được chuyển đến đích
- Đặc điểm:
- Các gói k đi theo chặng kết nối duy nhất mà đi theo nhiều hướng với tốc độ khác nhau để đến đích o Trễ lớn và k cố định, biến thiên trễ lớn và k cố định o Phù hợp với các dịch vụ k phải trong thời gian thực – no real time service
- Đường truyền giữa hai nút mạng được sử dụng để truyền thông tin của nhiều cặp thiết bị đầu cuối o Hiệu suất truyền cao
- Giá thành thấp
o K tính cước theo thời gian và khoảng cách o Tính cước theo kích thước bản tin hoặc thuê bao hang tháng
- Dịch vụ không phải trong thời gian thực (no-real time service): gửi thư điện tử, truyền file, world wide web…
- Không kết nối (connectionless) và từng chặng một (point to point)
- Cơ chế best-effort: tìm node tiếp theo tất nhất có thể
55. Nêu các chức năng chính của lớp Internetworking? Định tuyến, chuyển tiếp, đánh địa chỉ?
- Các chức năng chính:
o Định tuyến (Routing): Tìm tuyến đường (qua các nút trung gian) để gửi dữ liệu từ nguồn tới đích o Chuyển tiếp (Forwarding): Chuyển gói tin trên cổng vào tới cổng ra theo tuyến đường o Đánh địa chỉ (Addressing): Định danh cho các nút mạng o Đóng gói dữ liệu (Encapsulating): Nhận dữ liệu từ giao thức ở trên, thêm tiêu đề mang thông tin điều khiển quá trình truyền dữ liệu từ nguồn tới đích o Đảm bảo chất lượng dịch vụ (QoS): đảm bảo các thông số phù hợp của đường truyền theo từng dịch vụ
56. Nguyên tắc đánh địa chỉ là gì?
Khi đánh địa chỉ mạng cho 1 hệ thống, điều quan trọng cần xem xét là hệ thống đó có được kết nối Internet hay k.
- Nếu hệ thống không kết nối Internet, có thể sử dụng bất kì 1 lớp địa chỉ IP nào để đánh cho hệ thống.
- Nếu hệ thống có kết nối Internet, có 2 cách:
o Trường hợp kết nối thông qua Router hoặc Firewall, địa chỉ IP phải được cấp bởi tổ chức Internet hoặc cấp bởi ISP địa phương o Trường hợp kết nối gián tiếp thông qua Proxy server hoặc NAT server, phải sử dụng các lớp địa chỉ không trùng với địa chỉ có thể gây đụng độ trên mạng Internet
57. Địa chỉ IP có phân lớp A, B, C, D, E là gì? Phân tích ưu nhược điểm của việc đánh địa chỉ IP có phân lớp này?


![cn-ol-tonghop trang 22](../assets/cn-ol-tonghop/p0022.webp)


## Trang 23
<a id="p23"></a>

58. Giải thích quá trình subnetting?
- Quá trình phân chia mạng thành nhiều nhánh con được gọi là quá trình subnetting.
- Nguyên tắc:
o Lấy bớt 1 số bit của phần địa chỉ máy chủ để tạo địa chỉ mạng con o Lấy đi bao nhiêu bit phụ thuộc vào số mạng con cần thiết mà nhà khai thác mạng quyết định tạo ra
59. Giải thích quá trình supernetting?
- Quá trình kết hợp nhiều mạng IP hay mạng con (subnet) thành 1 mạng với tiền tố CIDR được gọi là quá trình supernetting. Supernetting cho phép các tổ chức thay đổi kích thước mạng của họ và hạn chế tối đa các yêu cầu của thiết bị định tuyến.
- Trong khi supernetting, các bit dữ liệu được mượn từ các ID mạng và phân bổ cho các ID chủ. Supernetting đòi hỏi việc sử dụng các giao thức định tuyến có thể hỗ trợ CIDR.
- Nhược điểm: Sự phức tạp của CIDR so với phân lớp thông thường, nhu cầu về giao thức định tuyến hỗ trợ CIDR
60. Nêu rõ mối liên hệ giữa giao thức định tuyến và phương thức đánh địa chỉ?
Giao thức định tuyến quyết định đường đi của dữ liệu từ nguồn tới đích. Các router dựa vào bảng định tuyến xác định router tiếp theo để chuyển gói vào dựa vào địa chỉ IP đích của gói. Theo nguyên tắc đánh địa chỉ, các địa chỉ IP k được trùng nhau và được đánh địa chỉ theo từng vùng. Do đó các giao thức định tuyến có thể dựa vào địa chỉ IP để tìm đường đi ngắn nhất để truyền dữ liệu.
61. Liên hệ giữa địa chỉ MAC và địa chỉ IP? Giao thức ARP và RARP?
- Địa chỉ IP là định danh của mạng, được sử dụng để truyền thông tin dữ liệu giữa các mạng khác nhau bằng giao thức TCP/IP. Địa chỉ MAC là định danh của 1 thiết bị trong mạng, được sử dụng để phân phối dữ liệu đến đúng thiết bị trong mạng. Khi thực hiện truyền thông tin dữ liệu, thiết bị nguồn dựa vào IP mạng đích để truyền dữ liệu đến router/modem mạng đó, sau đó router/modem dựa vào địa chỉ MAC để chuyển tiếp dữ liệu đến thiết bị phù hợp.
- Giao thức ARP là giao thức phân giải địa chỉ, lấy địa chỉ vật lý của người nhận để xác định rằng gói tin đó thuộc về người nhận. ARP ánh xạ địa chỉ logic (IPv4) 32-bit thành địa chỉ vật lý 48-bit của máy thu.
- Giao thức RARP là giao thức phân giải địa chỉ ngược, lấy địa chỉ logic của người nhận dựa vào máy chủ để xác định rằng gói tin đó thuộc về người nhận. RARP ánh xạ địa chỉ vật lý 48-bit thành địa chỉ logic 32-bit của máy thu.
62. Khái niệm Domain Name Systems?
- Là hệ thống tên miền gồm các máy chủ quản lý thông tin tên miền và cung cấp dịch vụ DNS giúp chuyển đổi tên miền dạng kí tự sang địa chỉ IP vật lí dạng số.
63. Khái niệm Network Address Translation? Phân loại NAT?
- NAT (Network Address Translation) là 1 kỹ thuật cho phép chuyển đổi địa chỉ IP. Thông thường, NAT được sử dụng khi cần chuyển tiếp dữ liệu từ mạng LAN(sử dụng địa chỉ cục bộ) sang mạng Internet(sử dụng địa chỉ công cộng) hoặc ngược lại.
- Phân loại
o NAT tĩnh
o NAT động
o NAT nạp chồng
64. Phân tích quá trình phân mảnh gói tin?
- Đường truyền có 1 giá trị MTU (maximum transmission unit). Một gói tin có kích thước lớn hơn MTU sẽ bị phân mảnh:
o Chia làm nhiều gói tin nhỏ hơn phù hợp với MTU o Được tập hợp lại tại trạm đích
- Một gói tin được phân mảnh gồm các trường o Identification ID: được sử dụng để tìm các phần của gói tin o Flags (3bits):
- Bit thứ 1: dự phòng


![cn-ol-tonghop trang 23](../assets/cn-ol-tonghop/p0023.webp)


## Trang 24
<a id="p24"></a>

- Bit thứ 2: Không được phép phân mảnh
- Bit thứ 3: Còn phân mảnh
o Độ lệch – Offset: Vị trí của gói tin phân mảnh trong gói tin ban đầu (Theo đơn vị 8 bytes)
65. Ý nghĩa các trường trong IP header của IP protocol?
- Ver (4 bits): phiên bản giao thức
- Header length (4 bits): Độ dài phần header
- DS (Differentiated Service: 8 bits): hỗ trợ quản lí QoS
- Length (16 bits): Độ dài toàn bộ tính cả phần đầu (theo bytes)
- Identifier (16 bits): Số hiệu gói tin, dùng để xác định chuỗi các gói tin của 1 gói tin bị phân mảnh
- Flag (3bits): Cờ báo phân mảnh
- Fragmentation offset (13bits): Vị trí gói tin phân mảnh trong gói tin ban đầu
- TTL (8bits) – Thời gian sống: Độ dài đường đi gói tin có thể đi qua (MAX: 255), Router giảm TTL đi 1 đơn vị khi xử lý,
TTL = 0 tức là gói tin bị huỷ.
- Upper protocol – giao thức tầng trên: Sử dụng để dồn kênh/phân kênh
- Checksum (16bits): Mã kiểm soát lỗi
- Địa chỉ IP nguồn (32bits)
- Địa chỉ IP đích (32bits)
- Option (32bits): Dùng để them các chức năng mới
66. Giao thức ICMP?
- Giao thức ICMP là giao thức của gói IP hay còn gọi là giao thức điều khiển truyền tin qua mạng Internet. ICMP được sử dụng ở tầng mạng để thông báo các lỗi có thể xảy ra trong quá trình truyền tin.
67. Quá trình Traceroute trong ICMP được thực hiện thế nào?
- Bên gửi truyền gói tin cho bên nhận:
o Lượt thứ nhất TTL = 1, lượt thứ hai TTL = 2, ….
- Khi gói tin thứ n đến router n:
o Router huỷ gói tin
o Gửi 1 gói tin ICMP (type 11, code 0) có chứa tên và địa chỉ IP Router
- Khi nhận được gói tin trả lời, bên gửi sẽ tính ra RTT
68. Bảng định tuyến trong các router có cấu trúc như thế nào?
- Destination: địa chỉ mạng đích
- Outgoing Port : cổng ra cho gói tin để tới mạng đích
- Next hop: địa chỉ cổng nhận gói tin của nút kế tiếp
- Cost: chi phí gửi gói tin từ nút đang xét tới đích
69. Thuật toán xây dựng cây theo đường ngắn nhất:
a. Bellman-Ford
Cho dx(y): Chi phí ngắn nhất từ x tới y c(x,v): chi phí từ x tới hang xóm v
Thuật toán Bellman-Ford thực hiện giải phương trình:
dx(y) = minv { c(x,v) + dv
(y) }
cho tất cả các v là hang xóm của x.
- Đối với định tuyến, thuật toán gôm các bước:
o Mỗi nút tính khoảng cách giữa nó và tất cả các nút khác trong hệ thống tự chủ và lưu trữ thông tin này trong 1 bảng o Mỗi nút gửi bảng thông tin của mình cho các nút lân cận o Khi một nút nhận được bảng thông tin của nút lân cận, nó tính các tuyến đường ngắn nhất tới các nút khác và cập nhật bảng thông tin của chính mình
- Nhược điểm:
o Không nhân rộng tốt
o Các thay đổi topo mạng k được ghi nhận nhanh do các cập nhật được lan truyền theo từng nút o Đếm dần đến vô cùng (nếu liên kết hỏng hoặc nút mạng hỏng làm cho một nút bị tách khỏi một tập các nút khác, các nút này vẫn sẽ tiếp tục ước tính khoảng cách tới nút đó và tăng dần giá trị tính được, trong khi đó còn có thể xảy ra việc định tuyến thành vòng tròn)
b. Dijikstra


## Trang 25
<a id="p25"></a>

70. Các giao thức định tuyến nội miền?
- RIP (Routing Information Protocol)
- OSPF (Open Shortest Path First)
- IS-IS, IGRP, EIGRP (Cisco) …
71. Các giao thức định tuyến liên miền?
- BGP (v4): Border Gateway Protocol
72. Làm thế nào để truyền nhiều ứng dụng với các yêu cầu khác nhau trên giao thức IP không tin cậy, độc lập với ứng dụng?
- Sử dụng 1 lớp ở trên lớp IP – Lớp Host-to-Host (Transport Layer)
73. Chức năng của lớp Host-to-Host là gì?
- Lớp host-to-host thực hiện các chức năng bổ sung giữa “application” và “internetwork” o Ghép nhiều luồng dữ liệu trên 1 thiết bị đầu cuối để truyền trên mạng IP o Tăng độ tin cậy của luồng thông tin
74. Thế nào là cơ chế ghép kênh của lớp truyền tải?
- Chức năng ghép kênh:
o Chia nhỏ dữ liệu của người dùng thành các segment lớp Host-to-Host o Ghép nhiều luồng dữ liệu lớp ứng dụng vào để truyền tải trên mạng IP
- Phương pháp ghép kênh:
o Mỗi ứng dụng/tiến trình có 1 địa chỉ cổng (port-number) khác nhau o Địa chỉ cổng 16bits o Các ứng dụng trao đổi dữ liệu qua socket. Mỗi socket được phân biệt qua 2 tham số:
- Địa chỉ port
- Địa chỉ IP
75. Cơ chế ARQ và phân loại các phương pháp ARQ khác nhau? Tính toán hiệu suất của các phương pháp này?
ARQ:
- Là cơ chế tự động kiểm tra và chống lỗi
- Trao đổi dữ liệu thông qua cơ chế: gửi – phúc đáp
- Phân loại:
o Stop and Wait
o Go-back-N
o Selective repeat
- Chức năng:
o Phát hiện lỗi gói
o Phát hiện mất gói
o Sắp xếp thứ tự gói


![cn-ol-tonghop trang 25](../assets/cn-ol-tonghop/p0025.webp)


## Trang 26
<a id="p26"></a>

o Điều khiển luồng: điều khiển kích thước cửa sổ trượt
Hiệu suất:
- Stop and Wait:
- Go-back-N:
76. Trình bầy giao thức UDP?
- Là giao thức truyền tải hướng k kết nối. Nó sẽ không thực hiện thao tác xây dựng kết nối trước khi truyền dữ liệu mà thực hiện truyền ngay lập tức khi có dữ liệu cần truyền (kiểu truyền best effort) => truyền tải rất nhanh cho dữ liệu của lớp ứng dụng
- Không đảm bảo tính tin cậy khi truyền dữ liệu và không có cơ chế phục hồi dữ liệu ( nó không quan tâm gói tin có đến đích hay không, không biết gói tin có bị mất mát trên đường đi hay không) => dễ bị lỗi
- K thực hiện các biện pháp đánh số thứ tự cho các đơn vị dữ liệu được truyền
- Nhanh và hiệu quả hơn đối với các dữ liệu có kích thước nhỏ
- Bản chất k trạng thái nên UDP hữu dụng đối với việc trả lời các truy vấn nhỏ với số lượng lớn người yêu cầu
77. Giao thức TCP và các cơ chế thiết lập kết nối, huỷ bỏ kết nối, báo nhận, đánh số thứ tự, timeout, cơ chế điều khiển luồng và điều khiển tắc nghẽn?
- Khái niệm: Là giao thức truyền tải hướng kết nối, nghĩa là phải thực hiện thiết lập kết nối trước khi truyền dữ liệu.
- Đặc điểm TCP:
o Giao thức truyền theo dòng bytes, tin cậy.
- Cơ chế phúc đáp ACK khi nhận dữu liệu
- Mã chống lỗi để bảo vệ dữ liệu
- Số thứ tự (sequence number) để phát hiện gói mất và gói k đúng thứ tự
- Cơ chế timeout (sau 1 thời gian bên phát k nhận được Ack) để gửi lại dữ liệu o Truyền theo kiểu pipeline, sử dụng cửa sổ trượt => Tăng hiệu quả o Kiểm soát luồng: Bên gửi k làm qua tải bên nhận (thực tế: quá tải) o Kiểm soát tắc nghẽn: Việc truyền dữ liệu không nên làm tắc nghẽn mạng (thực tế: luôn có tẵc nghẽn)
- Cơ chế thiết lập kết nối: quá trình bắt tay 3 bước o Bước 1: Thiết bị nguồn gửi SYN cho thiết bị đích
- chỉ ra giá trị khởi tạo seq.# của thiết bị nguồn
- K có dữ liệu
o Bước 2: Thiết bị đích nhận SYN, trả lời bằng SYN/ACK
- Thiết bị đích khởi tạo vùng đệm
- Chỉ ra giá trị khởi tạo seq.# của thiết bị đích o Bước 3: A nhận SYNACK, trả lời ACK, có thể kèm theo dữ liệu
- Cơ chế huỷ bỏ kết nối: quá trình chia tay 2 bước o Bước 1: Gửi FIN cho B o Bước 2: B nhận được FIN, trả lời ACK, đồng thời đóng liên kết và gửi FIN.
o Bước 3: A nhận FIN, trả lời ACK, vào trạng thái “chờ”.
o Bước 4: B nhận ACK. đóng liên kết.
Lưu ý: Cả 2 bên đều có thể đóng liên kết
78. Cơ chế cửa sổ trượt trong TCP?
- Nguyên tắc:
o Gửi nhiều khung dữ liệu để giảm thời gian chờ.
o Các khung đã gửi đi chưa báo nhận được lưu trữ tạm thời trong bộ nhớ đệm.
o Số khung được truyền đi phụ thuộc vào bộ nhớ đệm.
o Khi nhận được báo nhận :
- giải phóng khung dữ liệu đã truyền thành công khỏi bộ nhớ đệm
- Truyền tiếp các khung bằng với số khung đã truyền thành công o Xét hai trạm A, B kết nối bằng một đường truyền song công
- B có bộ nhớ đệm n khung dữ liệu


![cn-ol-tonghop trang 26](../assets/cn-ol-tonghop/p0026.webp)


## Trang 27
<a id="p27"></a>

- Như vậy B có thể nhận cùng một lúc n khung dữ liệu mà không cần báo nhận o Báo nhận
- Để ‘nhớ’ các khung dữ liệu đã báo nhận, cần đánh số các khung dữ liệu
- B báo nhận một khung bằng cách báo số khung dữ liệu mà B đang chờ nhận, ngầm định đã nhận tất cả các khung trước đó
- Một báo nhận có thể dùng cho nhiều khung dữ liệu
- Các khung dữ liệu đang được gửi đi được đánh số. Số thứ tự phải lớn hơn hoặc bằng kích thước cửa sổ
- Các khung dữ liệu được báo nhận bằng thông báo có đánh số
- Được báo gộp. Nếu 1,2,3,4 được nhận thành công, chỉ gửi báo nhận 4
- Khi đã nhận được thông báo nhận được khung k, có nghĩa là tất cả các khung k-1, k-2, ... đã nhận được
- Chú ý: Lựa chọn kích thước cửa sổ:
o RTT > kích thước cửa sổ: hiệu suất kênh truyền thấp o RTT = kích thước cửa sổ: Hiệu suất = 100%
79. Các câu hỏi trong Lớp Ứng dụng
- Notes:
Private IP: (IP cục bộ)
10.0.0.0/8;
178.16.0.0/12;
192.168.0.0/16;
Các switch chỉ giao tiếp với Local network
Thời gian phát với cơ chế dừng và chờ:
- T tổng = Số frame * (T_transmit + RTT)
- T_transmit (F) = L(Frame)/ R
- Số frame = L/L(frame)
