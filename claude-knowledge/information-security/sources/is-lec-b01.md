# Bai01.TongQuanATANTT.pdf

- doc_id: `is-lec-b01`
- nguồn: `information-security/lectures/Bai01.TongQuanATANTT.pdf`
- loại: slides
- số trang: 67
- origin: extracted (tự động, nguyên văn)


## Trang 1 — Tổng quan về an toàn an ninh
<a id="p1"></a>

Bài 1.
Tổng quan về an toàn an ninh
thông tin
1


![is-lec-b01 trang 1](../assets/is-lec-b01/p0001.webp)


## Trang 2 — Nội dung
<a id="p2"></a>

Nội dung
- An toàn an ninh thông tin (security) là gì?
- Chính sách và các cơ chế an toàn an ninh
- Lỗ hổng an toàn bảo mật, nguy cơ an toàn an ninh
- Nguyên lý xây dựng hệ thống an toàn an ninh
2


![is-lec-b01 trang 2](../assets/is-lec-b01/p0002.webp)


## Trang 3 — 1. Mở đầu
<a id="p3"></a>

1. Mở đầu
3


![is-lec-b01 trang 3](../assets/is-lec-b01/p0003.webp)


## Trang 4 — 1. Mở đầu
<a id="p4"></a>

1. Mở đầu
- Báo cáo về an toàn an ninh thông tin:
- IBM X-Force Threat Intelligence Index 2022
- Verizon 2022 Data Breach Investigations Report
- Sophos 2022 Threat Report
- Viettel Security - Báo cáo tình hình nguy cơ ATTT
- http://www.networkworld.com/category/security0/
4


![is-lec-b01 trang 4](../assets/is-lec-b01/p0004.webp)


## Trang 5 — Tấn công AT-ANTT là phổ biến
<a id="p5"></a>

Tấn công AT-ANTT là phổ biến
- Thứ gì có thể hack được?
5
Symatec Internet Security Threat Report 2019


![is-lec-b01 trang 5](../assets/is-lec-b01/p0005.webp)


## Trang 6 — Tấn công AT-ANTT là phổ biến
<a id="p6"></a>

Tấn công AT-ANTT là phổ biến
- Đánh cắp thông tin cá nhân
6
Data breach report – IBM 2023
Vitetel Threat Intelligence Report Q2,3/2022


![is-lec-b01 trang 6](../assets/is-lec-b01/p0006.webp)


## Trang 7 — Tấn công AT-ANTT là phổ biến
<a id="p7"></a>

Tấn công AT-ANTT là phổ biến
7
IBM X-Force Threat Intelligence Index 2023


![is-lec-b01 trang 7](../assets/is-lec-b01/p0007.webp)


## Trang 8 — An toàn an ninh thông tin là gì?
<a id="p8"></a>

An toàn an ninh thông tin là gì?
Bảo vệ tài nguyên hệ thống thông tin trước các hành vi gây tổn hại
- Tài nguyên hệ thống:
- Phần cứng: máy tính, đường truyền, thiết bị mạng...
- Phần mềm
- Dữ liệu
- Người dùng
- Các hành vi gây tổn hại: phần lớn là các hành vi tấn công cố ý
- Tấn công vật lý: tấn công vào phần cứng
- Tấn công logic: sử dụng các chương trình phá hoại để can thiệp vào quá trình xử lý và truyền dữ liệu
8


![is-lec-b01 trang 8](../assets/is-lec-b01/p0008.webp)


## Trang 9 — An toàn an ninh thông tin là gì?
<a id="p9"></a>

An toàn an ninh thông tin là gì?
- Hoạt động của hệ thống: yêu cầu tính đúng đắn là thực hiện đầy đủ và chính xác với mọi giá trị đầu vào
- Có thể không phát hiện được tình huống đáp ứng một giá trị đầu vào độc hại sẽ dẫn đến một kết quả đầu ra nằm ngoài mong đợi
- AT-ANTT: là một dạng của tính đúng đắn
- Hệ thống có khả năng phát hiện và ngăn chặn các giá trị đầu vào không mong muốn
- Đạt được tính đúng đắn ngay cả khi có sự hiện diện của kẻ tấn công
9


![is-lec-b01 trang 9](../assets/is-lec-b01/p0009.webp)


## Trang 10 — Tại sao AT-ANTT là quan trọng?
<a id="p10"></a>

Tại sao AT-ANTT là quan trọng?
Các hành vi tấn công AT-ANTT tác động tiêu cực tới:
- An toàn thân thể của mỗi cá nhân
- Sự bí mật của thông tin cá nhân và tổ chức
- Tài sản của cá nhân và tổ chức
- Sự phát triển của một tổ chức
- Nền kinh tế của một quốc gia
- Tính an toàn của một quốc gia
- …
10


![is-lec-b01 trang 10](../assets/is-lec-b01/p0010.webp)


## Trang 11 — Nguy cơ với an toàn thân thể
<a id="p11"></a>

Nguy cơ với an toàn thân thể
11


![is-lec-b01 trang 11](../assets/is-lec-b01/p0011.webp)


## Trang 12 — Đánh cắp thông tin cá nhân
<a id="p12"></a>

Đánh cắp thông tin cá nhân
12


![is-lec-b01 trang 12](../assets/is-lec-b01/p0012.webp)


## Trang 13 — Đánh cắp tài sản
<a id="p13"></a>

Đánh cắp tài sản
13


![is-lec-b01 trang 13](../assets/is-lec-b01/p0013.webp)


## Trang 14 — Tác động tới nền kinh tế
<a id="p14"></a>

Tác động tới nền kinh tế
14
Báo cáo khảo sát Tội phạm kinh tế tại Việt Nam năm 2018 – PWC Vietnam


![is-lec-b01 trang 14](../assets/is-lec-b01/p0014.webp)


## Trang 15 — Tác động tới nền kinh tế
<a id="p15"></a>

Tác động tới nền kinh tế
15


![is-lec-b01 trang 15](../assets/is-lec-b01/p0015.webp)


## Trang 16 — Xâm phạm chủ quyền quốc gia
<a id="p16"></a>

Xâm phạm chủ quyền quốc gia
16


![is-lec-b01 trang 16](../assets/is-lec-b01/p0016.webp)


## Trang 17 — 2. Khái niệm cơ bản trong AT-ANTT
<a id="p17"></a>

2. Khái niệm cơ bản trong AT-ANTT
17


![is-lec-b01 trang 17](../assets/is-lec-b01/p0017.webp)


## Trang 18 — AT-ANTT là gì?
<a id="p18"></a>

AT-ANTT là gì?
- Bao gồm các khía cạnh:
- Chính sách
- Mô hình đe dọa
- Cơ chế AT-ANTT
- Chính sách AT-ANTT(security
policy): tuyên bố về các mục
tiêu/yêu cầu AT-ANTT của hệ
thống
- Chủ thể
- Hành vi phải thực hiện/được
phép/không được phép
- Tài nguyên
18
Security
Policiy
Mechan
-ism
Threat
model


![is-lec-b01 trang 18](../assets/is-lec-b01/p0018.webp)


## Trang 19 — Mục tiêu: Mô hình CIA
<a id="p19"></a>

Mục tiêu: Mô hình CIA
- Confidentiality (Bí mật): tài nguyên chỉ được tiếp cận bởi các bên được ủy quyền
- Integrity (Toàn vẹn): tài nguyên chỉ được sửa đổi bởi các bên được ủy quyền
- Availability (Sẵn sàng): tài nguyên sẵn sàng khi có yêu cầu
- Thời gian đáp ứng chấp nhận được
- Tài nguyên được định vị trí rõ ràng
- Khả năng chịu lỗi
- Dễ dàng sử dụng
- Đồng bộ khi đáp ứng yêu cầu
19


![is-lec-b01 trang 19](../assets/is-lec-b01/p0019.webp)


## Trang 20 — Mục tiêu: Mô hình AAA
<a id="p20"></a>

Mục tiêu: Mô hình AAA
- Assurance (Đảm bảo): hệ thống cung cấp sự tin cậy và quản trị được sự tin cậy
- Ví dụ: tính tin cậy trong hệ thống thanh toán trực tuyến
- Bao gồm khía cạnh kỹ thuật phần mềm: Làm thế nào chắc chắn rằng mã nguồn phần mềm được viết theo đúng thiết kế?
- Authenticity (Xác thực): khẳng định được danh tính của chủ thể trong hệ thống
- Anonymity (Ẩn danh): che giấu được thông tin cá nhân của chủ thể
20


![is-lec-b01 trang 20](../assets/is-lec-b01/p0020.webp)


## Trang 21 — Cơ chế AT-ANTT
<a id="p21"></a>

Cơ chế AT-ANTT
- Là các kỹ thuật, thủ tục để thi hành và đảm bảo chính sách AT-ANTT được thi hành
- Phân loại:
- Ngăn chặn (Prevention): ngăn chặn chính sách bị xâm phạm
- Phát hiện (Detection) và Ứng phó(Response): phát hiện chính sách bị xâm phạm
- False positive rate: Tỉ lệ cảnh báo sai
- False negative rate: Tỉ lệ bỏ sót tấn công
- Cần phát hiện những dạng xâm phạm không thể ngăn chặn
21


![is-lec-b01 trang 21](../assets/is-lec-b01/p0021.webp)


## Trang 22 — Một số cơ chế AT-ANTT(tiếp)
<a id="p22"></a>

Một số cơ chế AT-ANTT(tiếp)
- Bảo vệ vật lý (Physical protection)
- Mật mã học (Cryptography)
- Định danh (Identification)
- Xác thực (Authentication)
- Ủy quyền (Authorization)
- Nhật ký (Logging)
- Kiểm toán(Auditting)
- Sao lưu và khôi phục (Backup and Recovery)
- Dự phòng (Redundancy)
- Giả lập, ngụy trang (Deception)
- Gây nhiễu, ngẫu nhiên(randomness)
22


![is-lec-b01 trang 22](../assets/is-lec-b01/p0022.webp)


## Trang 23 — Mô hình đe dọa
<a id="p23"></a>

Mô hình đe dọa
- Threat Model: mô tả những mối đe dọa kẻ tấn công có thể gây ra cho hệ thống và hậu quả
- Cái gì cần bảo vệ?
- Ai có thể tấn công vào hệ thống? Chúng có gì?
- Hệ thống có thể bị tấn công như thế nào?
- Độ rủi ro (Risk): khả năng xảy ra các sự cố làm mất an toàn an ninh thông tin và thiệt hại của chúng cho hệ thống
- Lỗ hổng (Vulnerability): là những điểm yếu trong hệ thống có thể bị khai thác, lợi dụng để gây tổn hại cho hệ thống
- https://www.cvedetails.com/
- Tầm soát lỗ hổng định kỳ là một trong những giải pháp phòng chống tấn công
23


![is-lec-b01 trang 23](../assets/is-lec-b01/p0023.webp)


## Trang 24 — Ai có thể tấn công bạn?
<a id="p24"></a>

Ai có thể tấn công bạn?
- Tội phạm vì động cơ tiền bạc
- Tội phạm vì động cơ phá hoại
- Chính phủ các nước
- Nếu bạn đủ quan trọng và đáng giá :D
- Người thân quen:
- Kẻ tấn công nguy hiểm nhất
24


![is-lec-b01 trang 24](../assets/is-lec-b01/p0024.webp)


## Trang 25 — Động cơ tấn công
<a id="p25"></a>

Động cơ tấn công
- Tiền bạc
25
Kaspersky Security Bulletin 2021
Top 10
financial
malware


![is-lec-b01 trang 25](../assets/is-lec-b01/p0025.webp)


## Trang 26 — Ransomware(2021)
<a id="p26"></a>

Ransomware(2021)
26
Microsoft Digital Defense Report 2021


![is-lec-b01 trang 26](../assets/is-lec-b01/p0026.webp)


## Trang 27 — WannaCry (05/2017)
<a id="p27"></a>

WannaCry (05/2017)
27


![is-lec-b01 trang 27](../assets/is-lec-b01/p0027.webp)


## Trang 28 — Coinminer(2021)
<a id="p28"></a>

Coinminer(2021)
28
Kaspersky Security Bulletin 2020
Name %
1 Trojan.Win32.Miner.bbb 17.53
2 Trojan.Win32.Miner.ays 10.86
3 Trojan.JS.Miner.m 10.28
4 Trojan.Win32.Miner.gen 8.00


![is-lec-b01 trang 28](../assets/is-lec-b01/p0028.webp)


## Trang 29 — Động cơ tấn công
<a id="p29"></a>

Động cơ tấn công
- Gián điệp, tình báo: Tấn công có chủ đích
29
Fireeye M-Trends Reports 2021


![is-lec-b01 trang 29](../assets/is-lec-b01/p0029.webp)


## Trang 30 — Động cơ tấn công
<a id="p30"></a>

Động cơ tấn công
- Mục đích chính trị
30


![is-lec-b01 trang 30](../assets/is-lec-b01/p0030.webp)


## Trang 31 — Động cơ tấn công
<a id="p31"></a>

Động cơ tấn công
- Đùa cợt
- Thú vui phá hoại
31


![is-lec-b01 trang 31](../assets/is-lec-b01/p0031.webp)


## Trang 32 — Những giả định về tấn công
<a id="p32"></a>

Những giả định về tấn công
- Những giả định này là bi quan nhưng là sự cận trọng cần thiết
- Kẻ tấn công luôn có cơ hội thành công và kiên trì tới khi đạt được mục đích
- Kẻ tấn công có thể tương tác với hệ thống mà không gây ra sự khác biệt rõ ràng
- Kẻ tấn công có thể dễ dàng thu thập các thông tin thông thường của hệ thống(Ví dụ: hệ điều hành, phần mềm, dịch vụ,…)
32


![is-lec-b01 trang 32](../assets/is-lec-b01/p0032.webp)


## Trang 33 — Những giả định về tấn công(tiếp)
<a id="p33"></a>

Những giả định về tấn công(tiếp)
- Kẻ tấn công có thể truy cập vào hệ thống tương tự để xác định được cách thức hệ thống hoạt động như thế nào
- Kẻ tấn công có thể có một số quyền truy cập nhất định nào đó trên hệ thống mục tiêu
- Kẻ tấn công có khả năng tự động hóa các hành vi tấn công
- Kẻ tấn công có khả năng phối hợp, điều phối các hệ thống/thành phần khác nhau
- Kẻ tấn công có nguồn tài nguyên tính toán rất lớn
33


![is-lec-b01 trang 33](../assets/is-lec-b01/p0033.webp)


## Trang 34 — Phân loại tấn công
<a id="p34"></a>

Phân loại tấn công
- Tấn công thụ động(passive attack) và tấn công chủ động(active attack)
- Tấn công thụ động: không can thiệp, làm thay đổi hoạt động của hệ thống
- Tấn công chủ động: can thiệp, làm thay đổi hoạt động của hệ thống
- Tấn công có chủ đích(targeted attack/APT attack) và tấn công không có chủ đích(non- targeted attack)
- Tấn công có chủ đích: mục tiêu đã xác định
- Tấn công không có chủ đích: mục tiêu bất kỳ
- Tấn công bên trong và tấn công bên ngoài
34


![is-lec-b01 trang 34](../assets/is-lec-b01/p0034.webp)


## Trang 35 — 3. Xây dựng hệ thống AT-ANTT
<a id="p35"></a>

3. Xây dựng hệ thống AT-ANTT
36


![is-lec-b01 trang 35](../assets/is-lec-b01/p0035.webp)


## Trang 36 — Quy trình xây dựng
<a id="p36"></a>

Quy trình xây dựng
37
- Các giai đoạn được thực hiện tuần tự
- Luôn có sự phản hồi của giai đoạn sau tới giai đoạn trước
- Chia để trị
4 giai đoạn:
- Phân tích yêu cầu
- Thiết kế
- Triển khai
- Kiểm thử và bảo trì
Xây dựng chính sách AT-ANTT
Xác định các tình huống lạm quyền
Xây dựng mô hình nguy cơ
Thiết kế hướng bảo mật
Duyệt mã nguồn (Code review)
Kiểm thử theo nguy cơ ATBM
Kiểm thử xâm nhập


![is-lec-b01 trang 36](../assets/is-lec-b01/p0036.webp)


## Trang 37 — Quy trình xây dựng
<a id="p37"></a>

Quy trình xây dựng
- Xây dựng chính sách: có thể mô tả ban đầu bằng ngôn ngữ tự nhiên:
- Hành vi phải thực hiện/được phép/ không được phép
- Chủ thể của hành vi
- Đối tượng hành vi tác động tới
- Điều kiện
- Xây dựng các tình huống lạm quyền minh họa cho sự xâm phạm chính sách
- Chính sách AT-ANTT phải phù hợp với quy định luật pháp
38


![is-lec-b01 trang 37](../assets/is-lec-b01/p0037.webp)


## Trang 38 — Quy trình xây dựng
<a id="p38"></a>

Quy trình xây dựng
- Xây dựng mô hình đe dọa(Threat model):
1. Xác định, phân vùng tài nguyên cần bảo vệ
2. Xác định các luồng dữ liệu, hành vi tương tác tới tài nguyên
3. Phân tích các hoạt động diễn ra trên tài nguyên
4. Xác định các mối đe dọa có thể có, phân loại và đánh giá
5. Xác định các lỗ hổng liên quan
Mô hình đe dọa tồi(bad model) → Giải pháp AT-
ANTT tồi (bad security)
39


![is-lec-b01 trang 38](../assets/is-lec-b01/p0038.webp)


## Trang 39 — Xây dựng mô hình đe dọa
<a id="p39"></a>

Xây dựng mô hình đe dọa
- AT-ANTT trên thực tế khác với lý thuyết
40


![is-lec-b01 trang 39](../assets/is-lec-b01/p0039.webp)


## Trang 40 — Hiểu biết về mô hình đe dọa với hệ thống
<a id="p40"></a>

Hiểu biết về mô hình đe dọa với hệ
thống
- Ví dụ: Phần lớn két sắt chỉ có khả năng chống cháy
- Bảo vệ tài sản ở nhiệt độ bên trong < 177^oC trong thời gian tối thiểu 30 phút khi nhiệt độ bên ngoài > 1000^oC
- Bảo vệ tài sản ở nhiệt độ bên trong < 55^oC trong thời gian tối thiểu 30 phút khi nhiệt độ bên ngoài > 1000^oC
→ Chọn mua két sắt loại nào?
41


![is-lec-b01 trang 40](../assets/is-lec-b01/p0040.webp)


## Trang 41 — Quy trình xây dựng
<a id="p41"></a>

Quy trình xây dựng
- Thiết kế các thành phần theo mô hình nguy cơ:
lựa chọn cơ chế AT-ANTT
- Ngăn chặn: Loại bỏ hoàn toàn nguy cơ
- Giảm thiểu
- Chấp nhận nguy cơ
- Chuyển nhượng rủi ro
- Triển khai
- Chú ý: đào tạo người dùng
- Vận hành và bảo trì:
- Chú ý: cần liên tục giám sát hệ thống
42


![is-lec-b01 trang 41](../assets/is-lec-b01/p0041.webp)


## Trang 42 — Một số nguyên tắc
<a id="p42"></a>

Một số nguyên tắc
- AT-ANTT là bài toán kinh tế(Security is
Economics): để tăng mức độ an toàn phải tăng chi phí
- Giá trị tài nguyên cần bảo vệ/ Chi phí để bảo vệ
- Mức tổn thương mà tấn công gây ra / Chi phí để chống lại các kỹ thuật tấn công
- Chi phí thực thi tấn công / Giá trị thu lại
→Xây dựng hệ thống là an toàn nhất trong các điều kiện ràng buộc
→KISS: Keep It Simple, Sir!
→Complexity is the enemy
43


![is-lec-b01 trang 42](../assets/is-lec-b01/p0042.webp)


## Trang 43 — AT-ANTT là bài toán kinh tế - Ví dụ
<a id="p43"></a>

AT-ANTT là bài toán kinh tế - Ví dụ
44
TL-15
(3.000$)
TL-30
(4.500$)
TXTL-60
(>50.000$)
TRTL-30
(10.000$)


![is-lec-b01 trang 43](../assets/is-lec-b01/p0043.webp)


## Trang 44 — Một số nguyên tắc(tiếp)
<a id="p44"></a>

Một số nguyên tắc(tiếp)
- Tối thiểu hóa quyền (Least privilege ): không cấp quyền nhiều hơn những gì mà đối tượng cần để hoàn thành nhiệm vụ.
45


![is-lec-b01 trang 44](../assets/is-lec-b01/p0044.webp)


## Trang 45 — Tối thiểu hóa quyền – Ví dụ
<a id="p45"></a>

Tối thiểu hóa quyền – Ví dụ
- Ứng dụng này cần những quyền
gì?
- Có thể:
- Truy cập màn hình hiển thị
- Truy cập thư mục chứa file đã
download
- Truy cập vào các file của ứng dụng
- Thiết lập kết nối
- Chấp nhận kết nối
46


![is-lec-b01 trang 45](../assets/is-lec-b01/p0045.webp)


## Trang 46 — Tối thiểu hóa quyền
<a id="p46"></a>

Tối thiểu hóa quyền
- Trên thực tế, ứng dụng này có
thể làm những gì?
- Rò rỉ file ở đâu đó?
- Có thể xóa hết file?
- Gửi thư rác?
- Thực thi một tiến trình khác
47


![is-lec-b01 trang 46](../assets/is-lec-b01/p0046.webp)


## Trang 47 — Phân chia quyền (Privilege separation)
<a id="p47"></a>

Phân chia quyền (Privilege separation)
- Phân chia hệ thống sao cho các thành phần được cấp quyền nhỏ nhất có thể.
48
Big
Component
A
B
C
Small
Compponent 1
Small
Compponent 2
Small
Compponent 3
A
B
C
Big
Component
Resource
X
Resources Resources
Right 1
Right n
…
?


![is-lec-b01 trang 47](../assets/is-lec-b01/p0047.webp)


## Trang 48 — Chia sẻ trách nhiệm(Separation of responsibility) • Quyền chỉ được thực thi khi có yêu cầu đồng thời từ nhiều bên
<a id="p48"></a>

Chia sẻ trách nhiệm(Separation of responsibility)
- Quyền chỉ được thực thi khi có yêu cầu đồng thời từ nhiều bên
49


![is-lec-b01 trang 48](../assets/is-lec-b01/p0048.webp)


## Trang 49 — Một số nguyên tắc(tiếp)
<a id="p49"></a>

Một số nguyên tắc(tiếp)
- Chia sẻ tối thiểu(Least common mechanism): Tài nguyên cần được chia sẻ tới ít bên nhất có thể
- Dễ hiểu, dễ sử dụng cho người dùng(Usable):
- Người dùng sẽ tuân thủ cơ chế an toàn bảo mật hay quyết định phá vỡ nó?
- Nếu bạn không làm hệ thống dễ sử dụng và an toàn thì người dùng sẽ làm cho nó dễ sử dụng và không an toàn.
→KISS: Keep It Simple, Sir!
→Complexity is the enemy
50


![is-lec-b01 trang 49](../assets/is-lec-b01/p0049.webp)


## Trang 50 — Dễ hiểu, dễ sử dụng cho người dùng – Ví
<a id="p50"></a>

Dễ hiểu, dễ sử dụng cho người dùng – Ví dụ
51


![is-lec-b01 trang 50](../assets/is-lec-b01/p0050.webp)


## Trang 51 — Dễ hiểu cho người dùng – Ví dụ
<a id="p51"></a>

Dễ hiểu cho người dùng – Ví dụ
- Phần lớn người dùng không hiểu “revocation information”
- Lựa chọn không rõ ràng, người dùng không biết điều gì sẽ xảy ra khi chọn Yes/No
52
Báo lỗi xác thực chứng thư số HTTPS trên IE6


![is-lec-b01 trang 51](../assets/is-lec-b01/p0051.webp)


## Trang 52 — Dễ hiểu cho người dùng – Ví dụ
<a id="p52"></a>

Dễ hiểu cho người dùng – Ví dụ
- Trên IE8
53
Source
Risk
Choices
Process


![is-lec-b01 trang 52](../assets/is-lec-b01/p0052.webp)


## Trang 53 — Dễ hiểu cho người dùng – Ví dụ
<a id="p53"></a>

Dễ hiểu cho người dùng – Ví dụ
- Google Chrome
54
Risk
Choices
Explanation


![is-lec-b01 trang 53](../assets/is-lec-b01/p0053.webp)


## Trang 54 — Dễ hiểu cho người dùng – Ví dụ
<a id="p54"></a>

Dễ hiểu cho người dùng – Ví dụ
- Google Chrome
55
Choices
Process


![is-lec-b01 trang 54](../assets/is-lec-b01/p0054.webp)


## Trang 55 — Một số nguyên tắc(tiếp)
<a id="p55"></a>

Một số nguyên tắc(tiếp)
- Mặc định an toàn (Fail-safe default): nếu có ngoại lệ xảy ra, hệ thống cần xử lý mặc định sao cho đầu ra là an toàn
- Sử dụng danh sách trắng(white list) thay vì danh sách đen (black list)
- Sử dụng cơ chế mặc định từ chối (default-deny policies)
- Khi một đối tượng được khởi tạo, mặc định quyền truy cập của nó là rỗng
- Sao lưu (backup)
- …
56


![is-lec-b01 trang 55](../assets/is-lec-b01/p0055.webp)


## Trang 56 — Một số nguyên tắc(tiếp)
<a id="p56"></a>

Một số nguyên tắc(tiếp)
- Kiểm soát tất cả truy cập(Complete mediation)
57
Mọi truy cập cần phải được kiểm tra
tính xác thực, tính toàn vẹn và thẩm
quyền truy cập


![is-lec-b01 trang 56](../assets/is-lec-b01/p0056.webp)


## Trang 57 — Kiểm tra tất cả truy cập
<a id="p57"></a>

Kiểm tra tất cả truy cập
- Time Of Check To Time Of Use: TOCTTOU
- Lỗ hổng tranh đua điều kiện (Race Condition)
58
procedure withdrawal(w)
// contact central server to get balance
1. let b := balance
2. if b < w, abort
// balance could have decreased at this point
// contact server to set balance
3. set balance := b - w
4. dispense $w to user
Điều gì xảy ra nếu thủ tục trên được gọi trên các luồng thực thi song song?


![is-lec-b01 trang 57](../assets/is-lec-b01/p0057.webp)


## Trang 58 — Một số nguyên tắc (tiếp)
<a id="p58"></a>

Một số nguyên tắc (tiếp)
- Bảo vệ theo chiều sâu
(Defense in depth): tạo
ra nhiều lớp bảo vệ khác
nhau cho tài nguyên
- Kẻ tấn công cần phải
phá vỡ tất cả các lớp
bảo vệ
- Tuy nhiên, sẽ làm gia
tăng chi phí và ảnh
hưởng tới hiệu năng của
hệ thống
59


![is-lec-b01 trang 58](../assets/is-lec-b01/p0058.webp)


## Trang 59 — Một số nguyên tắc (tiếp)
<a id="p59"></a>

Một số nguyên tắc (tiếp)
- An toàn của hệ thống đặt tại mắt xích yếu nhất
(weakest link)
- Thiết kế mở(Open Design): Không phụ thuộc vào các giải pháp an toàn bảo mật dựa trên việc che giấu mọi thứ (“security through obsecurity”)
- Shannon's Maxim: "The Enemy Knows the System"
60


![is-lec-b01 trang 59](../assets/is-lec-b01/p0059.webp)


## Trang 60 — Một số nguyên tắc (tiếp)
<a id="p60"></a>

Một số nguyên tắc (tiếp)
- Security is process, not service
- AT-ANTT là quá trình, không phải dịch vụ
- Thiết kế AT-ANTT ngay từ đầu
61


![is-lec-b01 trang 60](../assets/is-lec-b01/p0060.webp)


## Trang 61 — 4. Cơ sở tính toán được tin cậy
<a id="p61"></a>

4. Cơ sở tính toán được tin cậy
(Trusted Computing Base)
62


![is-lec-b01 trang 61](../assets/is-lec-b01/p0061.webp)


## Trang 62 — Trusted Computing Base(TCB)
<a id="p62"></a>

Trusted Computing Base(TCB)
- TCB: Là một tập con của hệ thống, bao gồm phần cứng, phần mềm, mà hệ thống dựa vào nó để đạt được các mục tiêu AT-ANTT
- Các thành phần của TCB luôn tuân thủ chính sách AT-
ANTT của hệ thống
- TCB được xây dựng để đảm bảo chính sách AT-
ANTT được giữ vững ngay cả khi các thành phần ngoài TCB xâm phạm chính sách
→TCB phải đủ lớn để không có thành phần nào ngoài nó có thể xâm phạm AT-ANTT của hệ thống
- Trusted Path: là một kênh truyền thông mà các thành phần trên kênh đó có thể tin cậy lẫn nhau
63


![is-lec-b01 trang 62](../assets/is-lec-b01/p0062.webp)


## Trang 63 — TCB – Ví dụ
<a id="p63"></a>

TCB – Ví dụ
- Giả sử mục tiêu AT-ANTT là những người dùng được cấp quyền có thể sử dụng Teamviewer để điều khiển máy tính từ xa.
- TCB có thể gồm những gì?
64


![is-lec-b01 trang 63](../assets/is-lec-b01/p0063.webp)


## Trang 64 — Trusting trust?
<a id="p64"></a>

Trusting trust?
- “Reflections on Trusting Trust” –
Ken. Thompson
- Nếu tin tưởng vào các chương trình
thực thi?
- Ví dụ: #login
- RedHat có đáng tin không?
- Mật khẩu của người dùng có gửi đi đâu không?
- Nếu không tin tưởng
- Kiểm tra mã nguồn hoặc tự viết lại mã nguồn
- Vấn đề đã được giải quyết?
- Chúng ta tin cậy vào cái gì?
- Có thể lấy rất nhiều ví dụ khác...
65


![is-lec-b01 trang 64](../assets/is-lec-b01/p0064.webp)


## Trang 65 — TCB
<a id="p65"></a>

TCB
- Thiết kế AT-ANTT cho hệ thống luôn phải chỉ ra được các thành phần trong TCB
- Yêu cầu với TCB:
- Không thể vòng tránh(unbypassable)
- Chống sửa đổi (Tamper-resistant)
- Có thể thẩm tra (Verifiable)
→Thiết kế TCB sao cho đơn giản là rất quan trọng
- Simple = Small
66


![is-lec-b01 trang 65](../assets/is-lec-b01/p0065.webp)


## Trang 66 — TCB – Ví dụ
<a id="p66"></a>

TCB – Ví dụ
- TPM (Trusted Platform Module)
- Apple Secure Enclave Processor
- Qualcomm Trusted Execution Environment
- Samsung TEEGRIS
- Huawei TrustedCore
67


![is-lec-b01 trang 66](../assets/is-lec-b01/p0066.webp)


## Trang 67 — Bài giảng có sử dụng hình ảnh từ các khóa học: • Computer and Network Security, Stanford University • Computer Security, Berkeley University
<a id="p67"></a>

Bài giảng có sử dụng hình ảnh từ các khóa học:
- Computer and Network Security, Stanford
University
- Computer Security, Berkeley University
68


![is-lec-b01 trang 67](../assets/is-lec-b01/p0067.webp)
