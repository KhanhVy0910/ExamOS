# IT4593_LectureNotes_Nhap_mon_ky_thuat_truyen_thong (2).pdf

- doc_id: `ce-lec`
- nguồn: `communication-engineering/lectures/IT4593_LectureNotes_Nhap_mon_ky_thuat_truyen_thong (2).pdf`
- loại: lecture-notes
- số trang: 286
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

ĐẠI HỌC BÁCH KHOA HÀ NỘI
TRƯỜNG CÔNG NGHỆ THÔNG TIN & TRUYỀN THÔNG
BÀI GIẢNG
Nhập môn kỹ thuật truyền thông
Nhóm chuyên môn
Trịnh Văn Chiến
Tạ Hải Tùng
Đỗ Công Thuần


## Trang 2
<a id="p2"></a>

LỜI NÓI ĐẦU
Hệ thống truyền thông (communication systems) giữ vai trò quan trọng trong đời sống số hằng ngày. Mọi cuộc gọi, tin nhắn, cuộc họp trực tuyến và mạng xã hội đều dựa trên các chuỗi xử lý phát–truyền–thu được tối ưu hóa về độ tin cậy, độ trễ và hiệu suất phổ. Trên điện thoại thông minh, từ kết nối di động đến Wi-Fi và Bluetooth, các lớp điều chế, mã hóa và đa truy nhập bảo đảm nội dung được truyền nhanh và ổn định ngay cả trong môi trường nhiễu và quá tải. Truyền hình trực tuyến, nghe nhạc, chơi game trực tuyến, điện toán đám mây hay làm việc từ xa đều dựa vào thiết kế liên kết vô tuyến và quang học để giữ hình ảnh và âm thanh đảm bảo chất lượng. Định vị dẫn đường, thanh toán trực tuyến, nhà thông minh và
Internet vạn vật cho thấy truyền thông băng hẹp lẫn băng rộng cùng tồn tại, mỗi loại tối ưu cho năng lượng, độ phủ và độ trễ khác nhau. Trong y tế, tín hiệu sinh học và hình ảnh chẩn đoán được truyền an toàn, đòi hỏi chuỗi xử lý chống nhiễu và bảo mật lớp vật lý bổ sung cho các biện pháp mật mã. Logistics, thành phố thông minh và phương tiện kết nối cần liên kết tin cậy theo thời gian thực để định tuyến, giám sát và điều khiển. Khi thiên tai xảy ra, các mạng linh hoạt và tự phục hồi giúp duy trì liên lạc khẩn cấp. Thiết kế hạ tầng, quản lý phổ tần, lập lịch tài nguyên và tối ưu năng lượng giúp nhà mạng cung cấp dịch vụ với chi phí hợp lý và tính bền vững. Tóm lại, truyền thông biến dữ liệu thành trải nghiệm liền mạch trong mọi kịch bản số của đời sống hiện đại, và để hiểu rõ hơn về bản chất, giáo trình “nhập môn kỹ thuật truyền thông" giới thiệu cấu trúc lõi của một hệ thống truyền thông số.
Ở phía phát, nguồn thông tin được chuyển thành chuỗi dữ liệu nhị phân gồm các bit không và một, sau đó được gom thành các từ có độ dài cố định để thuận tiện cho việc ánh xạ. Quá trình gán nhãn nhị phân xác định quy tắc ánh xạ giữa mỗi từ bit và một ký hiệu truyền; gán nhãn Gray thường được dùng để giảm số bit sai khi nhầm lẫn giữa các ký hiệu lân cận. Mỗi ký hiệu tương ứng với một điểm trong không gian tín hiệu, tức một biểu diễn hình học giúp thiết kế và phân tích máy thu.
Từ điểm trong không gian tín hiệu, bộ tạo dạng xung sinh ra dạng sóng truyền có băng thông phù hợp và hạn chế giao thoa giữa các ký hiệu liên tiếp bằng những bộ lọc như cos nâng. Hệ thống lựa chọn một trong các sơ đồ điều chế như biên độ, tần số, dịch pha hoặc biên độ-pha kết hợp; với đa sóng mang, các sóng mang con trực giao cho phép khai thác hiệu quả băng thông. Dạng sóng được phát qua kênh truyền chịu tác động của nhiễu trắng cộng Gaussian, một mô hình thuận tiện cho phân tích vì có phổ phẳng theo tần số và ngẫu nhiên theo thời gian. Ở phía thu, tín hiệu đi qua bộ lọc phối hợp có đặc tính khớp với dạng sóng phát để tối đa hóa tỷ


## Trang 3
<a id="p3"></a>

lệ tín hiệu so với nhiễu tại thời điểm lấy mẫu. Bộ đồng bộ thời gian và tần số bảo đảm việc lấy mẫu diễn ra tại vị trí thích hợp của mỗi ký hiệu. Sau lấy mẫu, các đại lượng quan sát được quy chiếu trở lại không gian tín hiệu, rồi đưa vào bộ quyết định theo tiêu chuẩn cực đại khả năng: chọn ký hiệu có điểm gần nhất với quan sát trong không gian tín hiệu đối với kênh nhiễu trắng. Toàn bộ chuỗi xử lý tạo nên nền tảng của các hệ thống truyền thông số hiện đại.
Kỹ thuật truyền thông không chỉ hiện diện ở tầng ứng dụng quen thuộc mà còn định hình cách thức dữ liệu được mã hóa, truyền đi và phục hồi một cách tin cậy.
Hiểu rõ chuỗi xử lý từ phát đến thu giúp ta thiết kế những liên kết bền vững, hiệu quả và an toàn hơn, qua đó tiếp tục củng cố vai trò hạ tầng vô hình của kỹ thuật truyền thông trong đời sống số hằng ngày.


## Trang 4
<a id="p4"></a>

KÝ HIỆU TOÁN HỌC
Trong bài giảng này chúng ta dùng những kí hiệu toán học với các ý nghĩa xác định trong bảng dưới đây:
Z2
Tập hợp số nhị phân
R Tập hợp số thực
C Tập hợp số phức
H2
Không gian Hamming
dH(u, v) Khoảng cách Hamming giữa hai véc-tơ nhị phân u và v
∞ Dương vô cùng (tương đương với +∞)
−∞ Âm vô cùng
j Số ảo đơn vị với j^2 = −1
(·)∗ Phép lấy liên hiệp phức
Re(x) Phép lấy phần thực của số phức x
x Véc-tơ x
M Chùm tín hiệu với các tín hiệu liên tục
M Chùm tín hiệu với các tín hiệu rời rạc
B Cơ sở trực chuẩn
S Không gian tín hiệu
V(·) Vùng Voronoi
Pr(X) Xác suất của sự kiện X
Pr(X|Y ) Xác suất sự kiện X xảy ra với điều kiện sự kiện Y đã xảy ra
E{X} Kỳ vọng của sự kiện X
N(µ, σ^2) Phân phối Gaussian với kỳ vọng µ và phương sai σ^2 limx→∞
Giới hạn khi x tiến tới tiệm cận
F{·} Biến đổi Fourier
⊗ Phép lấy tích chập
Eg
Năng lượng của tín hiệu g(t)
Pg
Công suất của tín hiệu g(t)
Gs(f) Hàm mật độ phổ công suất của tín hiệu s(t)
Rs(τ) Hàm tự tương quan của tín hiệu s(t) với độ rộng cửa sổ τ arg max Hàm đối số của giá trị cực đại arg min Hàm đối số của giá trị cực tiểu exp(x) Hàm số mũ với biến x sin(x) Hàm sin với biến x cos(x) Hàm cos với biến x


![ce-lec trang 4](../assets/ce-lec/p0004.webp)


## Trang 5
<a id="p5"></a>

erfc(x) Hàm erfc với biến là x
sinc(x) Hàm sinc(x) = sin(πx)/(πx)
δ(t) Xung dirac với biến t
PT (t) Xung chữ nhật với biến t trong chu kỳ T rec(t) Xung chữ nhật với biến t
△T (t) Xung tam giác với biến t trong chu kỳ T


## Trang 6
<a id="p6"></a>

MỤC LỤC
CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG.................... 1
1.1 Khái niệm truyền thông......................................................................... 1
1.2 Khái niệm viễn thông............................................................................ 2
1.3 Số hóa và dữ liệu số.............................................................................. 3
1.4 Hệ thống truyền thông........................................................................... 5
1.5 Băng thông và dung lượng kênh ............................................................. 7
1.6 Các thế hệ mạng truyền thông ............................................................... 8
1.7 Một số mạng truyền dữ liệu không dây khác............................................ 11
1.8 Định hướng đào tạo tại SoICT................................................................ 13
1.9 Tổng kết chương ................................................................................... 13
1.10 Bài tập ............................................................................................... 14
1.10.1 Bài tập tự luận.......................................................................... 14
1.10.2 Bài tập trắc nghiệm .................................................................. 15
CHƯƠNG 2. TÍN HIỆU .......................................................................... 19
2.1 Tổng quan về tín hiệu............................................................................ 19
2.2 Phân loại tín hiệu.................................................................................. 19
2.3 Tín hiệu liên tục và tín hiệu rời rạc (theo thời gian).................................. 20
2.4 Tín hiệu tương tự và tín hiệu số.............................................................. 22
2.5 Tín hiệu tuần hoàn và tín hiệu không tuần hoàn....................................... 24
2.6 Tín hiệu năng lượng và tín hiệu công suất ............................................... 25
2.7 Tín hiệu ngẫu nhiên và tín hiệu tất định .................................................. 29
2.8 Một vài phép toán với tín hiệu................................................................ 30
2.9 Tổng kết chương ................................................................................... 32


## Trang 7
<a id="p7"></a>

2.10 Bài tập ............................................................................................... 32
2.10.1 Bài tập tự luận.......................................................................... 32
2.10.2 Bài tập trắc nghiệm .................................................................. 33
CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ ....... 38
3.1 Các khái niệm cơ bản về các hệ thống truyền thông số ............................. 38
3.2 Một số đại lượng đặc trưng các hệ thống truyền thông kỹ thuât số............. 40
3.3 Chuỗi dữ liệu nhị phân.......................................................................... 42
3.4 Chùm tín hiệu....................................................................................... 45
3.5 Không gian Hamming........................................................................... 46
3.6 Gán nhãn nhị phân................................................................................ 47
3.7 Dạng sóng truyền.................................................................................. 48
3.8 Một số dạng sóng truyền trong thực tế .................................................... 49
3.9 Tổng kết chương ................................................................................... 53
3.10 Bài tập ............................................................................................... 53
3.10.1 Bài tập tự luận.......................................................................... 53
3.10.2 Bài tập trắc nghiệm .................................................................. 54
CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU ................................................. 59
4.1 Quá trình ngẫu nhiên có tính ergodic ...................................................... 59
4.2 Kênh truyền thông ................................................................................ 60
4.3 Cơ sở trực chuẩn................................................................................... 62
4.4 Thuật toán Gram-Schmidt ..................................................................... 63
4.5 Không gian tín hiệu .............................................................................. 66
4.6 Rời rạc hóa tín hiệu............................................................................... 66
4.7 Năng lượng chùm tín hiệu...................................................................... 68
4.8 Tổng kết chương ................................................................................... 70


## Trang 8
<a id="p8"></a>

4.9 Bài tập................................................................................................. 71
4.9.1 Bài tập tự luận ........................................................................... 71
4.9.2 Bài tập trắc nghiệm .................................................................... 73
CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH........................................ 76
5.1 Nhiệm vụ của bộ thu............................................................................. 76
5.2 Biểu diễn sử dụng không gian tín hiệu .................................................... 77
5.3 Thông tin đầy đủ về mặt thống kê........................................................... 80
5.4 Tiêu chuẩn và lý thuyết ra quyết định...................................................... 81
5.5 Tiêu chuẩn MAP .................................................................................. 82
5.6 Tiêu chuẩn ML..................................................................................... 84
5.7 Vấn đề ra quyết định tại bộ thu............................................................... 86
5.8 Vùng Voronoi....................................................................................... 88
5.9 Tổng kết chương ................................................................................... 88
5.10 Bài tập ............................................................................................... 89
5.10.1 Bài tập tự luận.......................................................................... 89
5.10.2 Bài tập trắc nghiệm .................................................................. 90
CHƯƠNG 6. KIẾN TRÚC BỘ THU........................................................ 94
6.1 Bộ thu theo không gian tín hiệu ............................................................. 94
6.2 Bộ thu phối hợp.................................................................................... 97
6.3 Thiết kế bộ thu hoàn chỉnh theo thời gian................................................ 99
6.4 Bộ thu hoàn chỉnh theo thời gian với bộ lọc phối hợp...............................100
6.5 Bộ thu tương quan ................................................................................103
6.6 So sánh các bộ thu ................................................................................105
6.7 Tổng kết chương ...................................................................................106
6.8 Bài tập.................................................................................................106
6.8.1 Bài tập tự luận ...........................................................................106


## Trang 9
<a id="p9"></a>

6.8.2 Bài tập trắc nghiệm ....................................................................108
CHƯƠNG 7. HIỆU NĂNG BỘ THU .......................................................113
7.1 Xác suất lỗi..........................................................................................113
7.2 Hiệu suất sử dụng phổ...........................................................................115
7.3 Tỉ lệ lỗi ký hiệu ....................................................................................116
7.4 Hàm erfc..............................................................................................119
7.5 Phân tích tỉ lệ lỗi ký hiệu sử dụng hàm erfc.............................................120
7.6 Phân tích xác suất lỗi cho các tín hiệu đối cực nhị phân............................124
7.7 Tổng kết chương ...................................................................................125
7.8 Bài tập.................................................................................................126
7.8.1 Bài tập tự luận ...........................................................................126
7.8.2 Bài tập trắc nghiệm ....................................................................127
CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU....................131
8.1 So sánh tỉ lệ lỗi bit của các chùm tín hiệu................................................131
8.2 Xác suất lỗi tiệm cận.............................................................................134
8.3 Gán nhãn Gray .....................................................................................136
8.4 Mật độ phổ công suất của tín hiệu ..........................................................137
8.5 Mật độ phổ công suất của tín hiệu đối cực...............................................138
8.6 Trường hợp đặc biệt của tín hiệu đối cực.................................................140
8.7 Hệ thống tuyến tính bất biến theo thời gian .............................................142
8.8 Ví dụ hệ thống điều chế thông dải ..........................................................143
8.9 Ví dụ mật độ phổ công suất của tín hiệu tắt dần trong miền thời gian.........145
8.10 Tổng kết chương .................................................................................146
8.11 Bài tập ...............................................................................................147
8.11.1 Bài tập tự luận..........................................................................147
8.11.2 Bài tập trắc nghiệm ..................................................................148


## Trang 10
<a id="p10"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU ......................................................152
9.1 Tín hiệu vô hạn miền thời gian...............................................................152
9.2 Nhiễu liên ký hiệu ................................................................................157
9.3 Tín hiệu hữu hạn miền thời gian.............................................................159
9.4 Tiêu chuẩn Nyquist cho hệ thống không có nhiễu liên ký hiệu ..................162
9.5 Kiểm tra hệ thống sử dụng tiêu chuẩn Nyquist.........................................163
9.6 Bộ lọc phía phát và phía thu...................................................................168
9.7 Tổng kết chương ...................................................................................170
9.8 Bài tập.................................................................................................171
9.8.1 Bải tập tự luận ...........................................................................171
9.8.2 Bải tập trắc nghiệm ....................................................................173
CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG............................................177
10.1 Điều chế biên độ xung nhị phân (2-PAM) .............................................177
10.2 Biểu đồ mắt........................................................................................184
10.3 Xác suất lỗi của điều chế 2-PAM..........................................................187
10.4 Mã đường truyền từ điều chế 2-PAM ....................................................187
10.5 Điều chế biên độ xung m-PAM ............................................................197
10.6 Cân bằng giữa hiệu quả sử dụng phổ và xác suất lỗi ...............................204
10.7 Điều chế tuyến tính .............................................................................205
10.8 Tổng kết chương .................................................................................207
10.9 Bài tập ...............................................................................................208
10.9.1 Bài tập tự luận..........................................................................208
10.9.2 Bài tập trắc nghiệm ..................................................................209
CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA.........................................214
11.1 Điều chế 2-PSK..................................................................................214
11.2 Điều chế cầu phương (quadrature modulation).......................................224


## Trang 11
<a id="p11"></a>

11.3 Điều chế 4-PSK..................................................................................229
11.4 Điều chế m-PSK.................................................................................241
11.5 Tổng kết chương .................................................................................249
11.6 Bài tập ...............................................................................................250
11.6.1 Bài tập tự luận..........................................................................250
11.6.2 Bài tập trắc nghiệm ..................................................................250
CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH ...........................................255
12.1 Mô phỏng Monte-Carlo và đặc tính nhiễu Gaussian ...............................255
12.1.1 Cơ sở kiến thức ........................................................................255
12.1.2 Yêu cầu ...................................................................................255
12.1.3 Mã nguồn tham khảo và một số kết quả......................................256
12.2 Xây dựng hệ thống truyền thông sử dụng điều chế 2-ASK ......................258
12.2.1 Cơ sở kiến thức ........................................................................259
12.2.2 Yêu cầu ...................................................................................259
12.2.3 Mã nguồn tham khảo và một số kết quả......................................260
12.3 Xây dựng hệ thống truyền thông sử dụng điều chế m-PSK......................262
12.3.1 Cơ sở kiến thức ........................................................................262
12.3.2 Yêu cầu ...................................................................................263
12.3.3 Mã nguồn tham khảo và một số kết quả......................................263
12.4 Mô phỏng biểu đồ mắt ........................................................................269
12.4.1 Cơ sở kiến thức ........................................................................269
12.4.2 Yêu cầu ...................................................................................270
12.4.3 Mã nguồn tham khảo và một số kết quả......................................270
TÀI LIỆU THAM KHẢO.........................................................................274


## Trang 12
<a id="p12"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG
1.1 Khái niệm truyền thông . . . . . . . . . . . . . . . . . . . . . 1
1.2 Khái niệm viễn thông . . . . . . . . . . . . . . . . . . . . . . 2
1.3 Số hóa và dữ liệu số . . . . . . . . . . . . . . . . . . . . . . . 3
1.4 Hệ thống truyền thông . . . . . . . . . . . . . . . . . . . . . . 5
1.5 Băng thông và dung lượng kênh . . . . . . . . . . . . . . . . . 7
1.6 Các thế hệ mạng truyền thông . . . . . . . . . . . . . . . . . 8
1.7 Một số mạng truyền dữ liệu không dây khác . . . . . . . . . . 11
1.8 Định hướng đào tạo tại SoICT . . . . . . . . . . . . . . . . . 13
1.9 Tổng kết chương . . . . . . . . . . . . . . . . . . . . . . . . . 13
1.10 Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14
Chương này cung cấp cái nhìn tổng quan về khái niệm truyền thông và sự phát triển của các hệ thống truyền thông hiện đại. Nội dung trình bày từ giao tiếp cơ bản giữa con người đến hệ thống truyền thông kỹ thuật số, qua đó giúp người học hiểu rõ các thành phần chính trong một hệ thống truyền thông, khái niệm băng thông, dung lượng kênh, và sự tiến hóa của các thế hệ mạng di động. Bên cạnh đó, chương cũng giới thiệu các công nghệ truyền dữ liệu không dây phổ biến như
WiFi, Bluetooth và truyền thông vệ tinh. Đây là chương nền tảng để làm quen với các khái niệm và cấu trúc cơ bản sẽ được phát triển sâu hơn ở các chương sau.
1.1 Khái niệm truyền thông
“Communication" (giao tiếp) bắt nguồn từ tiếng Latin “communicare", mang ý nghĩa là “chia sẻ" hoặc “làm cho phổ biến". Vì vậy, giao tiếp được hiểu là quá trình truyền đạt và chia sẻ thông tin giữa các cá nhân hoặc nhóm người nhằm đạt được sự thấu hiểu lẫn nhau [Wee21]. Trong quá trình này, điều cốt lõi là đảm bảo mọi người đều nắm bắt và hiểu đúng nội dung (hoặc ý tưởng) được truyền tải.
Các hình thức giao tiếp truyền thống bao gồm lời nói, hình vẽ/khắc và chữ viết.
Một dấu mốc quan trọng là sự xuất hiện và phát triển của công nghệ in, giúp lưu giữ thông tin dưới dạng văn bản. Vào khoảng những năm 40 của thế kỷ 11, người
Trung Quốc đã có bước đột phá khi phát minh ra kỹ thuật in chữ rời. Sau đó, vào năm 1440, Johannes Gutenberg đã cách mạng hóa ngành in với việc chế tạo máy in sử dụng chữ kim loại. Đến năm 1844, Charles Fenerty giải quyết được bài toán về nguồn cung giấy bằng cách tạo ra giấy từ bột gỗ. Tiếp đó, năm 1958, Chester
Carlson giới thiệu chiếc máy photocopy giấy thường đầu tiên phù hợp với môi trường văn phòng, mở ra một kỷ nguyên mới trong việc sao chép và lưu trữ tài liệu.
1


## Trang 13
<a id="p13"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG
Hiện nay, cùng với sự phát triển mạnh mẽ của khoa học công nghệ, các hình thức giao tiếp đã trở nên đa dạng và phong phú hơn bao giờ hết, vượt xa các phương thức truyền thống. Bên cạnh giao tiếp trực tiếp mặt đối mặt, con người còn sử dụng nhiều kênh giao tiếp hiện đại như điện thoại, email, tin nhắn, mạng xã hội và các nền tảng họp trực tuyến (như Zoom, Microsoft Teams, Google Meet, . . .). Những hình thức này cho phép thông tin được truyền đi nhanh chóng, linh hoạt, vượt qua mọi giới hạn về không gian và thời gian. Ngoài ra, giao tiếp không lời (phi ngôn ngữ) như nét mặt, cử chỉ, ánh mắt, ngôn ngữ hình thể, . . . cũng đóng vai trò quan trọng trong việc truyền tải cảm xúc và thái độ trong các tương tác hàng ngày. Công nghệ trí tuệ nhân tạo, thực tế ảo (virtual reality-VR), thực tế tăng cường (augmented reality-
AR) và chatbot cũng đang dần được tích hợp vào các hoạt động giao tiếp, tạo nên những trải nghiệm mới mẻ và hiệu quả trong cả môi trường cá nhân lẫn công việc.
Sự thay đổi của truyền thông được mô tả đơn giản trong Hình 1.1. Tóm lại, giao
Hình 1.1: Sự thay đổi của truyền thông
tiếp ngày nay không chỉ là việc truyền đạt thông tin mà còn là sự kết nối toàn diện về cảm xúc, hình ảnh, âm thanh và công nghệ, góp phần tạo nên một xã hội toàn cầu hóa, tương tác liên tục và không ngừng đổi mới.
1.2 Khái niệm viễn thông
Viễn thông (telecommunication) là một khái niệm kết hợp giữa hai yếu tố:
khoảng cách và giao tiếp. Cụ thể, viễn thông được hiểu là quá trình truyền tải và trao đổi thông tin giữa hai hay nhiều điểm cách xa nhau thông qua các phương tiện kỹ thuật như sóng vô tuyến, cáp quang, vệ tinh, hoặc mạng Internet. Từ gốc
Latin và Hy Lạp, "tele" có nghĩa là "xa", còn "communication" mang ý nghĩa "giao tiếp". Do đó, viễn thông chính là hình thức giao tiếp từ xa, giúp con người kết nối, chia sẻ dữ liệu, âm thanh, hình ảnh mà không cần hiện diện tại cùng một địa điểm.
2


![ce-lec trang 13](../assets/ce-lec/p0013.webp)


## Trang 14
<a id="p14"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG
1.3 Số hóa và dữ liệu số
Trong truyền thông hiện đại, hầu hết các hệ thống đều ưu tiên sử dụng tín hiệu số thay vì tín hiệu tương tự. Nguyên nhân không chỉ nằm ở việc tín hiệu số dễ xử lý bằng máy tính, mà còn bởi khả năng chống chịu nhiễu tốt, dễ lưu trữ và chia sẻ
[Nai02]. Để hiểu được vì sao lại như vậy, chúng ta cần nắm rõ mối quan hệ giữa dữ liệu, thông tin, tín hiệu và quá trình số hóa.
Dữ liệu (data) là tập hợp các giá trị rời rạc hoặc liên tục chứa thông tin trong đó.
Các giá trị này mô tả: số lượng, chất lượng, sự kiện, số liệu thống kê... về một sự vật/sự việc. Khi dữ liệu được phân tích và đặt trong ngữ cảnh, nó trở thành thông tin (information) [Ibe17]. Tiếp tục được phân tích, tổng hợp và kết nối với kinh nghiệm thực tiễn, thông tin sẽ hình thành tri thức (knowledge) và cuối cùng tạo ra giá trị ứng dụng. Trong truyền thông, dữ liệu thường tồn tại dưới dạng tín hiệu - tức là sự thay đổi của đại lượng vật lý (điện áp, dòng điện, sóng điện từ, v.v.) theo thời gian. Quá trình tạo giá trị từ dữ liệu được mô tả trong tháp như Hình 1.2.
Dữ liệu
(Data)
Thông tin
(Information)
Tri thức
(Knowledge)
Thu thập
(Collecting)
Tổ chức dữ liệu
(Organizing)
Tóm tắt
(Summarizing)
Phân tích
(Analyzing)
Tổng hợp
(Synthesizing)
Ra quyết định
(Decision-making)
Giá trị
(Value)
Hình 1.2: Tháp dữ liệu - thông tin - tri thức - giá trị
Tín hiệu thu được từ các hiện tượng vật lý thường ở dạng tương tự (analog), liên tục theo thời gian và biên độ. Đây là dạng “không thân thiện” với máy tính, vì máy tính chỉ xử lý được dạng số (digital). Do đó, cần có quá trình số hóa (digitization) để chuyển từ tín hiệu tương tự sang tín hiệu số. Quá trình này bao gồm ba bước chính: lấy mẫu, lượng tử hóa và mã hóa. Chi tiết được mô tả như Hình 1.3.
- Lấy mẫu (sampling): là đo giá trị của tín hiệu tại những thời điểm rời rạc.
Tín hiệu có thể được biểu diễn trong miền thời gian (sự biến thiên của biên độ theo thời gian) hoặc trong miền tần số (sự phân bố biên độ theo các tần số
3


![ce-lec trang 14](../assets/ce-lec/p0014.webp)


## Trang 15
<a id="p15"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG
3
6
4
1 1
3
5
000
001
010
011
100
101
110
111
1
0 1 1
1 1 0 1 0 0 0
0 1 0 0 1 0 1 1
1 0 1
3
2
0 TÍN HIỆU TƯƠNG TỰ LẤY MẪ U
LƯỢNG TỬ HÓA
MÃ HÓA
Hình 1.3: Quá trình chuyển từ tín hiệu tương tự sang tín hiệu số thành phần). Theo định lý Fourier, bất kỳ tín hiệu nào cũng có thể được phân rã thành tổng của các tín hiệu điều hòa (hàm sin hoặc cos) với các tần số, biên độ và pha khác nhau. Nếu tín hiệu là tuần hoàn, nó được tổng hợp từ các thành phần tần số rời rạc; nếu tín hiệu không tuần hoàn, các thành phần tần số trải rộng liên tục. Biểu diễn miền tần số giúp ta hiểu rõ tác động của từng thành phần tần số lên chất lượng truyền thông, từ đó xác định băng thông và thiết kế hệ thống phù hợp. Nhờ biến đổi Fourier, ta biết được phổ của tín hiệu và tần số lớn nhất fmax
. Theo định lý Nyquist-Shannon, để khôi phục được tín hiệu gốc mà không bị méo, tần số lấy mẫu fs phải ít nhất gấp đôi tần số lớn nhất này: fs ≥ 2fmax. Nếu lấy mẫu thấp hơn mức này, sẽ xảy ra hiện tượng aliasing khiến tín hiệu khôi phục bị sai lệch.
- Lượng tử hóa (quantization): Sau khi lấy mẫu, mỗi giá trị đo được vẫn là một số thực liên tục, cần được lượng tử hóa để chuyển thành giá trị rời rạc gần nhất trong một tập hữu hạn các mức. Số mức lượng tử càng nhiều (tức số bit mã hóa mỗi mẫu càng lớn) thì sai số lượng tử càng nhỏ, và tín hiệu khôi phục càng gần với tín hiệu gốc. Ngược lại, ít mức lượng tử giúp giảm dung lượng lưu trữ và tốc độ truyền, nhưng làm giảm chất lượng tín hiệu.
- Mã hóa (encoding): Cuối cùng, các giá trị lượng tử được mã hóa thành chuỗi bit 0 và 1 để truyền hoặc lưu trữ. Ưu điểm của tín hiệu số là khi truyền qua kênh có nhiễu, chỉ cần mức điện áp hoặc sóng mang đủ để phân biệt giữa “0” và “1” thì thông tin vẫn được bảo toàn. Ngoài ra, tín hiệu số có thể được tái tạo nguyên vẹn bằng các bộ lặp (repeaters) mà không làm tích lũy nhiễu như tín hiệu tương tự.
4


![ce-lec trang 15](../assets/ce-lec/p0015.webp)


## Trang 16
<a id="p16"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG
000
001
010
011
100
101
110
111
1 1
6
4
3
5
CHU KÌ LẤ Y MẪ U SAI SỐ
LƯỢNG TỬ
BƯỚC
LƯỢNG TỬ
BIÊN ĐỘ (A)
Hình 1.4: Quá trình lượng tử hóa
Nhờ các đặc điểm trên, dữ liệu số dễ dàng được sao chép, lưu trữ và xử lý trên nhiều nền tảng mà không phụ thuộc vào thiết bị hay môi trường truyền dẫn cụ thể.
Đây chính là lý do truyền thông hiện đại gần như luôn dựa trên nền tảng số, từ thoại, âm thanh, hình ảnh cho tới video và dữ liệu Internet.
1.4 Hệ thống truyền thông
Hệ thống truyền thông là một tập hợp các thiết bị và môi trường truyền dẫn được thiết kế để thực hiện việc truyền tải thông tin từ đầu phát đến đầu thu [PS07]. Mục đích chính của hệ thống truyền thông là cung cấp dịch vụ cho khách hàng, đáp ứng nhu cầu giao tiếp và trao đổi thông tin của họ. Ví dụ điển hình về hệ thống truyền thông bao gồm mạng máy tính và mạng viễn thông. Những hệ thống này đóng vai trò quan trọng trong việc kết nối mọi người và thiết bị trên toàn cầu, tạo điều kiện cho việc trao đổi thông tin, dữ liệu và các loại hình nội dung khác một cách nhanh chóng và hiệu quả. Thành phần cơ bản của một hệ thống truyền thông 03 thành phần chính là bên phát (transmitter), môi trường truyền dẫn, và bên thu (receiver) như trong Hình 1.5. Về mặt cấu trúc, hệ thống truyền thông được mô tả chi tiết như
Hình 1.5: Kiến trúc cơ bản của hệ thống truyền thông
5


![ce-lec trang 16](../assets/ce-lec/p0016.webp)


## Trang 17
<a id="p17"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG trong Hình 1.6.
Hình 1.6: Các khối cơ bản của một hệ thống truyền thông
Trong đó, mã hóa nguồn nhằm giảm thiểu số bit cần thiết để biểu diễn tín hiệu đã số hóa, tức là loại bỏ phần dư thừa (redundancy) [Wha+24]. Điều này giúp tối ưu hóa việc sử dụng băng thông, giảm chi phí truyền thông, và tăng tốc độ truyền tải. Ví dụ: Trong mã hóa âm thanh, các thuật toán mã hóa nguồn như MP3 loại bỏ các tần số mà tai người không thể nghe thấy, giảm kích thước tệp tin mà không ảnh hưởng đáng kể đến chất lượng âm thanh. Mã hóa kênh thêm vào các bit dư thừa vào tín hiệu đã được mã hóa nguồn. Mục đích của việc này là giúp phát hiện và sửa lỗi có thể xảy ra trong quá trình truyền tín hiệu qua kênh truyền (do nhiễu, suy hao,...). Các bit dư thừa này tạo thành các mã sửa lỗi, giúp đảm bảo tính toàn vẹn của dữ liệu khi đến đích. Ví dụ: Các mã sửa lỗi được sử dụng để đảm bảo rằng dữ liệu hình ảnh và âm thanh được truyền đi không bị sai lệch do nhiễu từ không gian.
Thông tin được đi qua kênh truyền dẫn là môi trường vật lý truyền tín hiệu từ đầu router switch
Dây dẫn (cáp,..)
Truyền thông không dây
máy phát máy thu
sóng vô tuyến
Truyền thông có dây
Hình 1.7: Môi trường truyền dẫn có dây (ví dụ cáp đồng trục) và môi trường truyền dẫn không dây phát đến đầu thu (ví dụ: cáp, sóng vô tuyến trong Hình 1.7). Một khái niệm quan
6


![ce-lec trang 17](../assets/ce-lec/p0017.webp)


## Trang 18
<a id="p18"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG trọng là kênh truyền như minh họa trong Hình 1.8. Kênh truyền mô tả sự biến đổi của kênh bao gồm [BHS17]: fading diện rộng (large-scale fading) ví dụ như suy hao của kênh theo khoảng cách (pathloss) và hiệu ứng che khuất bởi các vật thể lớn
(shadow fading); fading diện hẹp (small-scale fading) là quá trình ngẫu nhiên, mô tả việc kết hợp đa đường truyền dẫn từ phía phát tới phía thu.
Ngược lại, giải mã kênh là quá trình phát hiện và sửa lỗi trong tín hiệu đã được mã hóa kênh. Các bit dư thừa được thêm vào trong quá trình mã hóa kênh sẽ được sử dụng để kiểm tra tính toàn vẹn của dữ liệu và xác định vị trí các bit bị lỗi. Sau đó, các thuật toán giải mã kênh sẽ sửa các bit lỗi này, khôi phục lại dữ liệu gốc trước khi được giải mã nguồn. Sau khi tín hiệu đã được truyền đến đích và trải qua giải mã kênh, giải mã nguồn sẽ khôi phục lại dữ liệu gốc từ dạng nén (đã loại bỏ phần dư thừa) về dạng đầy đủ ban đầu.
Fading diện rộng và Fading diện hẹp
Chất lượng kênh
Thời gian
Đồ thị mô phỏng Tín hiệu Fading
Hình 1.8: Fading diện rộng và fading diện hẹp
1.5 Băng thông và dung lượng kênh
Băng thông là khoảng tần số mà một kênh truyền vật lý có thể sử dụng để truyền tín hiệu một cách hiệu quả, được đo bằng Hertz (Hz) - Minh họa như Hình 1.9 . Về mặt toán học, băng thông B [Hz] được tính như sau
B = fmax − fmin, (1.1)
trong đó fmax
[Hz] và fmin
[Hz] là các giá trị tần số cực đại và cực tiểu trong dải tần sử dụng truyền tín hiệu. Để tính dung lượng kênh, chúng ta xem xét kênh nhiễu trắng (AWGN: Additive white Gaussian noise) - Hình 1.10 mô tả như sau y =
√
Ps + n, (1.2)
7


![ce-lec trang 18](../assets/ce-lec/p0018.webp)


## Trang 19
<a id="p19"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG với s là tín hiệu gửi đi từ bên phát được cấp phát công suất P; n là Nhiễu trắng tuân theo phân phối chuẩn có công suất N0
. Tỉ số tín hiệu (signal) trên nhiễu (noise) kí hiệu là SNR (signal to noise ratio) và được định nghĩa như sau
SNR =
P
N0
. (1.3)
Sau đó, dung lượng kênh (Shannon capacity) được xây dựng như sau
R = B log2
(1 + SNR)
= B log2
1 +
P
N0
[bps].
(1.4)
Dung lượng kênh Shannon là giới hạn lý thuyết về tốc độ truyền dữ liệu tối đa mà một kênh truyền thông có thể đạt được mà vẫn đảm bảo truyền không lỗi, ngay cả trong môi trường có nhiễu [TV05].
Hình 1.9: Băng thông
Hình 1.10: Kênh nhiễu trắng
1.6 Các thế hệ mạng truyền thông
Sự phát triển của các thế hệ mạng di động từ 1G đến 5G đã mở ra những bước tiến vượt bậc trong lĩnh vực truyền thông không dây, từ việc chỉ hỗ trợ thoại
8


![ce-lec trang 19](../assets/ce-lec/p0019.webp)


## Trang 20
<a id="p20"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG analog đến khả năng truyền dữ liệu tốc độ cao, hỗ trợ IoT và ứng dụng thông minh.
Hình 1.11 tóm tắt các đặc điểm nổi bật của từng thế hệ mạng.
Hình 1.11: Các thế hệ mạng truyền thông
Thế hệ mạng 1G (1980-1990): G là viết tắt của "Generation" (thế hệ). 1G là thế hệ đầu tiên của công nghệ điện thoại không dây, đánh dấu một bước ngoặt quan trọng trong lịch sử viễn thông. Với tốc độ tối đa lên tới 2.4kbps, 1G chủ yếu cung cấp dịch vụ gọi thoại trong phạm vi một quốc gia. Điểm đặc trưng của mạng 1G là sử dụng tín hiệu tương tự (analog), khác biệt với các thế hệ mạng sau này sử dụng tín hiệu số. Mặc dù mang tính đột phá, mạng 1G vẫn tồn tại nhiều hạn chế đáng kể.
Chất lượng cuộc gọi thấp, vòng đời pin ngắn, kích thước điện thoại lớn là những vấn đề gây bất tiện cho người dùng. Ngoài ra, mạng 1G không có khả năng bảo mật, khiến các cuộc gọi dễ dàng bị nghe lén. Hạn chế về thông lượng cũng là một điểm yếu của mạng 1G, khiến việc truyền dữ liệu trở nên chậm chạp và không hiệu quả. Cuối cùng, độ tin cậy trong việc chuyển giao (thay đổi trạm kết nối cơ sở khi người dùng di chuyển giữa các vùng phủ sóng khác nhau) kém, dẫn đến tình trạng gián đoạn cuộc gọi thường xuyên.
Thế hệ mạng 2G (1990 – 2000): 2G đã đánh dấu một bước tiến quan trọng trong công nghệ di động, là thế hệ mạng dựa trên hệ thống toàn cầu cho thông tin di động
(GSM - Global System for Mobile Communications). Ra mắt lần đầu tiên tại Phần
Lan vào năm 1991, 2G đã nhanh chóng lan rộng và trở thành tiêu chuẩn toàn cầu cho mạng di động. Không giống như 1G sử dụng tín hiệu tương tự, 2G sử dụng tín hiệu kỹ thuật số, mang lại tốc độ dữ liệu lên tới 64kbps. Điều này đã mở ra nhiều khả năng mới cho các dịch vụ di động. Các tính năng của mạng 2G:
- Cung cấp dịch vụ như tin nhắn văn bản, hình ảnh và tin nhắn đa phương tiện.
- Ổn định, tin cậy, chi phí hợp lý trong toàn bộ quá trình truyền dữ liệu.
- GSM được sử dụng ở 219 quốc gia và vùng lãnh thổ phục vụ hơn 5 tỷ người.
9


![ce-lec trang 20](../assets/ce-lec/p0020.webp)


## Trang 21
<a id="p21"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG
2.5G là công nghệ chuyển tiếp giữa 2G và 3G của điện thoại di động, kết hợp giữa 2G và GPRS (General Packet Radio Service). Mạng 2.5G mang lại tốc độ dữ liệu nhanh hơn so với 2G, từ 64 đến 144kbps, cho phép người dùng thực hiện các hoạt động như gọi thoại, gửi nhận email và duyệt web. Ngoài ra, điện thoại 2.5G cũng được trang bị camera, mở ra khả năng chụp ảnh và quay video trên điện thoại di động. Tuy nhiên, tốc độ mạng vẫn còn hạn chế, khi người dùng mất khoảng 6-9 phút để tải một bài hát mp3 dài 3 phút.
Thế hệ mạng 3G (2000 – 2010) Thế hệ mạng 3G ra đời vào những năm 2000, đánh dấu một bước nhảy vọt về tốc độ truyền dữ liệu so với các thế hệ trước. Với tốc độ từ 144kbps lên tới 2Mbps, 3G đã đáp ứng được những yêu cầu ngày càng cao của điện thoại thông minh, bao gồm nhu cầu tăng băng thông và tăng tốc độ truyền dữ liệu để hỗ trợ các ứng dụng dựa trên nền web và đa phương tiện. Sự ra đời của 3G đã mở ra cánh cửa cho một kỷ nguyên mới của điện thoại di động, nơi người dùng có thể truy cập internet, xem video, nghe nhạc và sử dụng nhiều ứng dụng khác một cách nhanh chóng và thuận tiện hơn.
Thế hệ mạng 4G (2010 – 2020): Thế hệ mạng 4G ra đời vào cuối thập niên
2000, đánh dấu một bước tiến vượt bậc so với 3G về tốc độ và khả năng cung cấp dịch vụ. Với khả năng cung cấp tốc độ lên tới 100Mbps - 1Gbps, 4G đã mở ra một kỷ nguyên mới cho các ứng dụng di động đòi hỏi băng thông lớn như xem video trực tuyến chất lượng cao, chơi game trực tuyến và các dịch vụ đám mây. 4G mang đến khả năng cung cấp bất kỳ loại dịch vụ nào vào bất kỳ lúc nào theo yêu cầu của người dùng ở bất cứ nơi đâu, đáp ứng nhu cầu ngày càng cao về tính linh hoạt và tiện lợi trong việc sử dụng các dịch vụ di động. Ngoài ra, 4G còn được cải thiện đáng kể về khả năng bảo mật, tốc độ, công suất và chi phí trên mỗi bit so với các thế hệ trước. Điều này giúp nâng cao trải nghiệm người dùng và thúc đẩy sự phát triển của các ứng dụng và dịch vụ di động.
Thế hệ mạng 5G (2020 – 2030): 5G là thế hệ mạng di động mới nhất, được tạo ra để đáp ứng nhu cầu ngày càng cao về tốc độ, độ trễ và khả năng kết nối trong thế giới số hiện đại. Với tốc độ truyền dữ liệu lên tới 10 Gbps, thời gian truyền lan
1 ms (so với 50 ms của 4G) và có khả năng di chuyển cao lên tới 500km/h, công nghệ 5G mang lại trải nghiệm kết nối vượt trội cho người dùng. 5G không chỉ đáp ứng nhu cầu của người dùng cá nhân mà hỗ trợ mạnh mẽ cho sự phát triển của IoT.
Do dung lượng kết nối lớn, 5G cho phép kết nối hàng tỷ thiết bị IoT, từ các cảm biến nhỏ đến các thiết bị công nghiệp lớn, tạo điều kiện cho việc xây dựng các ứng dụng và dịch vụ thông minh trong nhiều lĩnh vực. "Network slicing" là một trong những tính năng quan trọng của 5G, cho phép tạo ra nhiều mạng ảo trên cùng một hạ tầng vật lý duy nhất. Việc này giúp tối ưu hóa việc cung cấp dịch vụ cho các
10


## Trang 22
<a id="p22"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG nhóm người dùng khác nhau, đảm bảo mỗi nhóm nhận được chất lượng dịch vụ tốt nhất theo nhu cầu của mình. 5G cũng được thiết kế để nâng cao hiệu quả sử dụng năng lượng, giảm thiểu tiêu thụ năng lượng của các thiết bị và mạng lưới. Điều này không chỉ giúp tiết kiệm chi phí mà còn góp phần bảo vệ môi trường. Với những ưu điểm vượt trội, 5G được kỳ vọng sẽ là nền tảng cho sự phát triển của các công nghệ mới như thực tế ảo (AR), thực tế tăng cường (VR), thành phố thông minh, tự động hóa, y tế từ xa và nhiều ứng dụng khác.
1.7 Một số mạng truyền dữ liệu không dây khác
Mạng cục bộ không dây – WLAN (WiFi): Năm 1990, nhóm làm việc IEEE
802.11 ra đời với nhiệm vụ xây dựng các tiêu chuẩn kỹ thuật cho mạng WLAN và mở ra cơ hội phát triển cho công nghệ WiFi tương lai. Từ các bước đầu tiên đầu tiên với chuẩn IEEE 802.11, nơi mà tốc độ là 1-2Mbps vào năm 1997, công nghệ mã
WiFi đã trải qua quá trình cải tiến liên tục. Năm 1999, hai chuẩn IEEE 802.11a (54
Mbps) và IEEE 802.11b (11 Mbps) được công bố, đánh dấu bước tiến vượt bậc về tốc độ. Tiếp nối thành công đó, năm 2003, chuẩn IEEE 802.11g ra mắt, hỗ trợ tốc độ từ 1 đến 54 Mbps trên băng tần 2.4 GHz. Năm 2009, IEEE 802.11n đã nâng tốc độ lên 150Mbps tại cả hai băng tần 2.4 và 5 GHz. Những năm tiếp theo, các chuẩn
WiFi tiếp tục được cải tiến với tốc độ ngày càng cao hơn: IEEE 802.11ac (2014) hỗ trợ tốc độ từ 433 tới 6933 Mbps, IEEE 802.11ax (2020) hỗ trợ tốc độ từ 574 tới 9608 Mbps và chuẩn mới nhất IEEE 802.11be (2024) dự kiến hỗ trợ tốc độ cực nhanh từ 1376 tới 46120 Mbps. WiFi, thương hiệu của Wi-Fi Alliance, đã trở thành một phần không thể thiếu trong cuộc sống hiện đại, mang đến sự tiện lợi và linh hoạt cho người dùng trong việc kết nối internet không dây. Hình 1.12 mô tả quá trình thay đổi của Mạng cục bộ không dây. Bluetooth: phục vụ việc truyền dữ liệu
1990 1997 2014 2020
IEE 802.11
1-2Mbps
IEE 802.11a
54Mbps
IEE 802.11b
1-11Mbps
1999
IEEE 802.11g
1-54Mbps
2.4 GHz
2003 2009
IEEE 802.11n
150Mbps
2.4 và 5 GHz
IEEE 802.11ac
433-6933
Mbps
IEE 802.11ax
574-9608
Mbps
2024
IEE 802.11be
1376-46120
Mbps
Mạng cục bộ không dây – WLAN (WiFi)
Hình 1.12: Mạng không dây
trong khoảng cách ngắn. Bluetooth được thiết kế để truyền dữ liệu giữa các thiết bị trong phạm vi hẹp, thường từ 1 đến 10 mét. Công nghệ này hoạt động ở băng tần
11


![ce-lec trang 22](../assets/ce-lec/p0022.webp)


## Trang 23
<a id="p23"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG
2.4 GHz, sử dụng kỹ thuật nhảy tần trải phổ (FHSS – Frequency Hopping Spread
Spectrum) với 79 kênh (mỗi kênh rộng 1 MHz) để giảm nhiễu và tăng độ tin cậy khi truyền dữ liệu. Tùy theo phiên bản, Bluetooth có thể đạt tốc độ truyền khác nhau: Bluetooth 2.0 + EDR cho tốc độ tối đa khoảng 3 Mbps, Bluetooth 4.0 hỗ trợ
BLE (Bluetooth Low Energy) với tốc độ khoảng 1 Mbps, trong khi Bluetooth 5.0 nâng tốc độ lên đến 2 Mbps và mở rộng phạm vi lên đến 50 mét (nội thất) hoặc 200 mét (ngoài trời). Các đặc điểm nổi bật của Bluetooth bao gồm: khả năng kết nối tự động, tiêu thụ năng lượng thấp và chi phí triển khai hợp lý, phù hợp với các thiết bị như tai nghe, điện thoại, máy tính, loa di động, đồng hồ thông minh và các thiết bị
IoT. Với các phiên bản ngày càng hiện đại, Bluetooth đang đóng vai trò quan trọng trong hệ sinh thái thiết bị thông minh và truyền thông cá nhân. Hình 1.13 mô tả đặc điểm của Bluetooth.
Truyền thông vệ tinh: Thông tin vệ tinh là một công nghệ truyền thông sử dụng các vệ tinh nhân tạo đặt trong quỹ đạo quanh Trái Đất để truyền tín hiệu giữa các điểm trên mặt đất. Tùy theo độ cao và mục đích sử dụng, các vệ tinh được phân chia thành ba loại chính: GEO (geostationary earth orbit), MEO (medium earth orbit) và LEO (low earth orbit). Đặc điểm của truyền thông vệ tinh được tóm tắt trong
Hình 1.14.
Vệ tinh GEO quay đồng bộ với Trái Đất ở độ cao khoảng 35.786 km, giữ vị trí cố định so với mặt đất nên rất thuận lợi cho các dịch vụ truyền hình, viễn thông và khí tượng. Ưu điểm của GEO là chỉ cần 3 vệ tinh là có thể phủ sóng toàn bộ Trái
Đất, hệ thống đơn giản và ổn định. Tuy nhiên, nhược điểm là độ trễ cao ( 250 ms) khi truyền tín hiệu do khoảng cách xa, và tín hiệu có thể bị suy giảm ở vĩ độ cao.
Vệ tinh MEO hoạt động ở độ cao từ 2.000 đến 20.000 km, thường được sử dụng trong các hệ thống định vị như GPS, GLONASS, Galileo. Ưu điểm của MEO là độ trễ thấp hơn GEO, độ bao phủ rộng hơn LEO, và số lượng vệ tinh cần thiết ít hơn so với LEO. Tuy nhiên, nhược điểm là vẫn còn độ trễ đáng kể và chi phí phóng vệ tinh vẫn cao. Vệ tinh LEO bay ở độ cao từ 200 đến 2.000 km, có độ trễ rất thấp (dưới 50 ms) và tốc độ truyền dữ liệu cao, rất phù hợp cho các ứng dụng thời gian thực như internet vệ tinh, quan sát Trái Đất và IoT. Ưu điểm lớn nhất của LEO là tốc độ cao và độ trễ thấp, nhưng nhược điểm là mỗi vệ tinh chỉ phủ sóng trong thời gian ngắn, yêu cầu một mạng lưới dày đặc với hàng trăm đến hàng nghìn vệ tinh, kéo theo chi phí vận hành và đồng bộ phức tạp. Ngày nay các hệ thống truyền thông hiện đại thường kết hợp cả ba loại để tối ưu hóa hiệu suất, độ phủ sóng và chi phí vận hành.
12


## Trang 24
<a id="p24"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG
Bluetooth 2.0 + EDR
3 Mbps
Bluetooth 4.0 + BLE
1 Mbps
Bluetooth 5.0
2 Mbps
50 mét (nội thất)
200 mét (ngoài trời).
Bluetooth
Kết nối tự động Tiêu thụ năng lượng thấp Chi phí hợp lý
Phạm vi hẹp, thường 1-10 mét
Băng tần: 2.4 GHz
Kỹ thuật: FHSS (79 kênh x 1 MHz)
Các thiết bị
Hình 1.13: Bluetooth
GEO
Geostationary Earth Orbit
35.786 km
Độ trễ cao (250 ms)
Hệ thống đơn giản(tối
thiểu 3 vệ tinh phủ sóng
toàn cầu)
Tín hiệu có thể suy giảm
ở vĩ độ cao
MEO
Medium Earth Orbit
2.000 đến 20.000 km
Độ trễ và bao phủ trung
bình
Định vị
LEO
Low Earth Orbit
200 đến 2.000 km
Độ trễ rất thấp (<50 ms)
Ứng dụng thời gian
thực
Cần số lượng vệ tinh lớn
Chi phí vận hành và
đồng bộ phức tạp
Truyền thông vệ tinh
Hình 1.14: Truyền thông vệ tinh
1.8 Định hướng đào tạo tại SoICT
Sinh viên Trường Công nghệ Thông tin và Truyền thông (SoICT) được trang bị nền tảng kiến thức đại cương từ các môn học đại cương như Đại số, Giải tích, Xác suất thống kê và Vật lý. Trên cơ sở đó, sinh viên tiếp tục được đào tạo các học phần cơ sở ngành như Toán rời rạc và Mạng máy tính giúp hình thành tư duy logic và công nghệ vững chắc. Bên cạnh kiến thức đại cương và cơ sở ngành, chương trình đào tạo còn cung cấp cho sinh viên các học phần chuyên ngành chuyên sâu như Xử lý tín hiệu, Nhập môn kỹ thuật truyền thông, Lập trình mạng, Mạng truyền thông thế hệ mới và Bảo mật. Nhờ sự chuẩn bị toàn diện này, sinh viên SoICT có lợi thế lớn trong việc tham gia vào xu hướng "mềm hóa" hệ thống truyền thông không dây một hướng đi hiện đại và giàu tiềm năng trong lĩnh vực công nghệ.
1.9 Tổng kết chương
- Hệ thống truyền thông không dây cập nhật công nghệ khoảng 10 năm 1 lần
(một thế hệ mới ra đời)
- Hiện tại đang triển khai 5G và nghiên cứu đang hướng tới 6G với mục tiêu ra mắt vào năm 2030.
- Xu hướng của thế giới là mềm hóa hệ thống truyền thông. Sinh viên công nghệ thông tin & truyền thông có lợi thế trong việc học tập, nghiên cứu và việc làm.
13


![ce-lec trang 24](../assets/ce-lec/p0024.webp)


## Trang 25
<a id="p25"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG
1.10 Bài tập
1.10.1 Bài tập tự luận
Bài tập 1.1. Cho hệ thống có băng thông B = 10 [MHz], tỉ số tín hiệu trên nhiễu
SNR = 15 [dB]. Tính dung lượng kênh.
Bài tập 1.2. Một kênh truyền sử dụng băng thông B = 5 [MHz] với công suất tín hiệu truyền là P = 10 [mW], nhiễu trắng có mật độ phổ công suất N0 =
10^(−9) [W/Hz]. Tính dung lượng kênh theo công thức Shannon.
Bài tập 1.3. So sánh tốc độ truyền dữ liệu lý thuyết tối đa của hai hệ thống truyền thông A và B. Cho biết hệ thống nào có dung lượng lớn hơn?
- Hệ thống A: băng thông 20 [MHz], SNR = 10 [dB]
- Hệ thống B: băng thông 10 [MHz], SNR = 20 [dB]
Bài tập 1.4. Một sinh viên nghiên cứu mạng 5G với tốc độ truyền dữ liệu kỳ vọng là 1 [Gbps]. Giả sử SNR = 30 [dB], hãy tính băng thông tối thiểu cần thiết để đạt tốc độ này.
Bài tập 1.5. Cho sơ đồ hệ thống truyền thông cơ bản gồm các khối: nguồn, mã hóa nguồn, mã hóa kênh, điều chế, kênh truyền, giải điều chế, giải mã kênh, giải mã nguồn. Hãy thực hiện các yêu cầu sau
1. Mô tả chức năng của từng khối.
2. Nêu ví dụ thực tế tương ứng với mỗi khối (ví dụ: MP3 cho mã hóa nguồn,
Hamming code cho mã hóa kênh...).
Bài tập 1.6. Một công ty viễn thông triển khai mạng truyền dữ liệu ở khu vực miền núi với kênh truyền có SNR thấp (˜
5 dB). Hãy trả lời:
1. Vì sao dung lượng kênh tại đây bị hạn chế?
2. Những giải pháp nào (kỹ thuật hoặc kiến trúc) có thể cải thiện hiệu suất?
Bài tập 1.7. Cho hệ thống truyền thông có dung lượng kênh Shannon được tính như sau
R = B log2
1 +
S
BN0
. (1.5)
Biết băng thông B ∈ [Bmin, Bmax], xác định giá trị của băng thông B để dung lượng kênh đạt cực đại.
Bài tập 1.8. Cho hệ thống truyền thông có dung lượng kênh Shannon được tính như sau
R = B log2
1 +
S
BN0
. (1.6)
Giả sử năng lượng của tín hiệu là hữu hạn, tìm giới hạn của dung lượng kênh theo băng thông. Gợi ý: Sử dụng công thức xấp xỉ log2
(1 + x) ≈ x log2
e nếu x đủ lớn.
14


![ce-lec trang 25](../assets/ce-lec/p0025.webp)


## Trang 26
<a id="p26"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG
1.10.2 Bài tập trắc nghiệm
Một số khái niệm không cung cấp trong bài giảng, yêu cầu sinh viên đọc thêm để mở rộng kiến thức.
Câu 1.1. Tín hiệu rời rạc là tín hiệu có
A. Thời gian liên tục, biên độ rời rạc.
B. Thời gian rời rạc, biên độ liên tục.
C. Thời gian liên tục, biên độ liên tục.
D. Thời gian rời rạc, biên độ rời rạc.
Câu 1.2. Chọn những lý do trong truyền thông hiện đại, hầu hết các hệ thống đều ưu tiên sử dụng tín hiệu số thay vì tín hiệu tương tự?
A. Tín hiệu số có thể dễ dàng xử lý trên máy tính.
B. Tín hiệu số có khả năng chống nhiễu cao.
C. Tín hiệu số có khả năng chống nhiễu hoàn toàn.
D. Tín hiệu số có thể được truyền đi nhanh hơn tín hiệu tương tự.
Câu 1.3. Trong các loại vệ tinh sau, vệ tinh nào có độ trễ cao nhất?
A. GEO (geostationary earth orbit).
B. MEO (medium earth orbit).
C. LEO (low earth orbit).
D. Cả ba loại vệ tinh có độ trễ ngang nhau.
Câu 1.4. Sinh viên tìm hiểu về kỹ thuật trải phổ và cho biết kỹ thuật trải phổ nào được sử dụng trong công nghệ truyền thông Bluetooth?
A. DSSS (Direct Sequence Spread Spectrum).
B. FHSS (Frequency Hopping Spread Spectrum).
C. OFDM (Orthogonal Frequency Division Multiplexing).
D. CDMA (Code Division Multiple Access).
Câu 1.5. Trong các phát biểu sau đây về quá trình lượng tử hóa (quantization), phát biểu nào là không chính xác?
A. Lượng tử hóa biến tín hiệu có biên độ liên tục thành tín hiệu có biên độ rời rạc với số mức hữu hạn.
B. Giảm kích thước bước lượng tử (quantization step) sẽ làm giảm sai số lượng tử trung bình.
15


## Trang 27
<a id="p27"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG
C. Khi số bit lượng tử hóa tăng, tỉ số tín hiệu trên nhiễu lượng tử (SQNR) cũng tăng.
D. Khi số mức lượng tử giảm, độ chính xác biểu diễn tăng do nhiễu lượng tử giảm.
Câu 1.6. Trước khi truyền tín hiệu, người ta thường sử dụng bộ lọc thông thấp để loại bỏ các thành phần tần số cao không cần thiết. Trong các phát biểu dưới đây, phát biểu nào là không chính xác?
A. Khi tín hiệu lấy mẫu thỏa mãn định lý Shannon–Nyquist, bộ lọc thông thấp có thể được dùng để tái tạo lại tín hiệu ban đầu.
B. Bộ lọc thông thấp giúp loại bỏ các thành phần tần số nằm ngoài dải quan tâm, từ đó tránh lãng phí băng thông mà không làm mất thông tin cần truyền.
C. Bộ lọc thông thấp có thể loại bỏ hoàn toàn mọi thành phần nhiễu trong tín hiệu.
D. Bộ lọc thông thấp luôn đảm bảo tín hiệu sau lọc không bị méo dạng.
Câu 1.7. Mã Hamming (7,4) là một mã khối thêm vào 4 bit thông tin gốc 3 bit kiểm tra chẵn lẻ, giúp phát hiện và sửa được lỗi 1 bit trong quá trình truyền. Trong sơ đồ khối cơ bản của một hệ thống truyền thông, mã Hamming (7,4) có thể thuộc về khối nào?
A. Mã hóa nguồn. B. Mã hóa kênh. C. Giải mã nguồn. D. Giải mã kênh.
Câu 1.8. Sóng vô tuyến là các sóng điện từ với các bước sóng nằm trong dải từ 1 mm đến 100,000 km. Các sóng vô tuyến được chia làm 4 loại dựa trên tần số: sóng dài, sóng trung, sóng ngắn và sóng cực ngắn.
Loại sóng Bước sóng Đặc điểm
Sóng dài ≥ 1000 m Có năng lượng thấp, bị các vật trên mặt đất hấp thụ mạnh nhưng nước lại hấp thụ ít.
Sóng trung 100 – 1000 m Ban ngày bị tầng điện li hấp thụ mạnh, ban đêm bị tầng điện li phản xạ.
Sóng ngắn 10 – 100 m Có năng lượng lớn, bị phản xạ nhiều lần giữa tầng điện li và mặt đất.
Sóng cực ngắn 1 – 10 m Có năng lượng rất lớn, xuyên qua tầng điện li vào vũ trụ.
Dựa vào bảng tính chất của các loại sóng vô tuyến trên, những loại sóng vô tuyến nào phù hợp với việc truyền thông, liên lạc trên mặt đất?
A. Sóng dài. B. Sóng trung. C. Sóng ngắn. D. Sóng cực ngắn.
Câu 1.9. Giả sử trong quá trình lượng tử hóa sử dụng n bit, tín hiệu có giá trị nằm
16


**Bảng (nhận dạng tự động):**

| Loại sóng | Bước sóng | Đặc điểm |
|---|---|---|
| Sóng dài | ≥ 1000 m | Có năng lượng thấp, bị các vật trên mặt đất hấp thụ mạnh nhưng nước lại hấp thụ ít. |
| Sóng trung | 100 – 1000 m | Ban ngày bị tầng điện li hấp thụ mạnh, ban đêm bị tầng điện li phản xạ. |
| Sóng ngắn | 10 – 100 m | Có năng lượng lớn, bịphản xạnhiều lần giữa tầng điện li và mặt đất. |
| Sóng cực ngắn | 1 – 10 m | Có năng lượng rất lớn, xuyên qua tầng điện li vào vũ trụ. |


![ce-lec trang 27](../assets/ce-lec/p0027.webp)


## Trang 28
<a id="p28"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG trong khoảng [xmin, xmax] với B = xmax − xmin
. Khi đó sai số lượng tử tối đa là
A. B
2^n
. B. B
2n
. C. B
n^2
. D. B
2^(n+1)
.
Câu 1.10. Khái niệm viễn thông (telecommunication) được hiểu là gì?
A. Quá trình truyền đạt và chia sẻ thông tin giữa các cá nhân nhằm đạt được sự thấu hiểu lẫn nhau.
B. Quá trình chuyển dữ liệu thành trải nghiệm liền mạch trong mọi kịch bản số của đời sống hiện đại.
C. Quá trình truyền tải và trao đổi thông tin giữa hai hay nhiều điểm cách xa nhau thông qua các phương tiện kỹ thuật như sóng vô tuyến, cáp quang hoặc mạng
Internet.
D. Quá trình mã hóa và giải mã dữ liệu để tăng cường bảo mật lớp vật lý.
Câu 1.11. Quá trình số hóa (digitization) để chuyển tín hiệu tương tự (analog) sang tín hiệu số (digital) bao gồm mấy bước chính?
A. Hai bước: Lấy mẫu và Mã hóa.
B. Ba bước: Lấy mẫu, Lượng tử hóa và Mã hóa.
C. Bốn bước: Thu thập, Tổ chức dữ liệu, Tóm tắt và Phân tích.
D. Một bước: Lượng tử hóa.
Câu 1.12. Trong kiến trúc cơ bản của hệ thống truyền thông số, mục đích chính của khối “Mã hóa nguồn” (source coding) là gì?
A. Thêm vào các bit dư thừa để giúp phát hiện và sửa lỗi có thể xảy ra trong quá trình truyền tín hiệu qua kênh.
B. Loại bỏ phần dư thừa (redundancy) để giảm thiểu số bit cần thiết để biểu diễn tín hiệu đã số hóa.
C. Chuyển đổi tín hiệu từ dạng tương tự sang tín hiệu số.
D. Phân tách tín hiệu thành các thành phần pha và vuông pha.
Câu 1.13. Khối “Giải mã kênh” (channel decoding) ở phía thu có vai trò gì?
A. Khôi phục lại dữ liệu gốc từ dạng nén dữ liệu đầu ra ban đầu (Giải mã nguồn).
B. Phát hiện và sửa lỗi trong tín hiệu thu được từ kênh bằng cách sử dụng các bit dư thừa.
C. Tối đa hóa tỉ số tín hiệu so với nhiễu để cải thiện hiệu năng.
D. Chuyển đổi các giá trị biên độ liên tục của tín hiệu máy thành các giá trị rời rạc.
Câu 1.14. Thế hệ mạng truyền thông di động nào là thế hệ đầu tiên chuyển từ việc
17


## Trang 29
<a id="p29"></a>

CHƯƠNG 1. GIỚI THIỆU KỸ THUẬT TRUYỀN THÔNG sử dụng tín hiệu tương tự (analog) sang sử dụng tín hiệu kỹ thuật số (digital)?
A. 1G. B. 2G. C. 3G. D. 4G.
Câu 1.15. Một trong những đặc trưng nổi bật của mạng 5G là gì?
A. Tốc độ tối đa lên tới 2.4 kbps, chỉ hỗ trợ tín hiệu tương tự.
B. Là thế hệ mạng dựa trên hệ thống chuyển mạch kênh di động (GSM).
C. Tốc độ truyền dữ liệu lên tới 10 Gbps và thời gian truyền lan (latency) là 1 ms.
D. Cung cấp tốc độ lên tới 100 Mbps – 1 Gbps, nhưng kỳ nguyên xem video trực tuyến chất lượng cao.
Câu 1.16. Trong truyền thông vệ tinh, loại vệ tinh nào hoạt động ở độ cao từ 200 đến 2.000 [km] và có đặc điểm độ trễ rất thấp (dưới 50 [ms])?
A. GEO (Geostationary Earth Orbit).
B. MEO (Medium Earth Orbit).
C. LEO (Low Earth Orbit).
D. GPS (Global Positioning System).
Câu 1.17. Cho hệ thống có băng thông B = 20 [MHz], tỉ số tín hiệu trên nhiễu
SNR = 30 [dB]. Tính dung lượng kênh?
A. 199.345 [Mbps] B. 99.084 [Mbps] C. 99.084 [bps] D. 199.345 [bps]
Câu 1.18. Một kênh truyền sử dụng băng thông B = 10 MHz với công suất tín hiệu truyền là P = 100 mW, nhiễu trắng có mật độ phổ công suất N0 = 10^(−9) [W/Hz].
Tính dung lượng kênh theo công thức Shannon.
A. 132.88 [Mbps] B. 34.59 [Mbps] C. 132.88 [bps] D. 34.59 [bps]
Câu 1.19. Một sinh viên nghiên cứu mạng 5G với tốc độ truyền dữ liệu kỳ vọng là 1.5 [Gbps]. Giả sử SNR = 35 [dB], hãy tính băng thông tối thiểu cần thiết để đạt tốc độ này.
A. 130 [Hz] B. 291 [MHz] C. 130 [MHz] C. 291 [Hz]
18


## Trang 30
<a id="p30"></a>

CHƯƠNG 2. TÍN HIỆU
2.1 Tổng quan về tín hiệu . . . . . . . . . . . . . . . . . . . . . . 19
2.2 Phân loại tín hiệu . . . . . . . . . . . . . . . . . . . . . . . . . 19
2.3 Tín hiệu liên tục và tín hiệu rời rạc (theo thời gian) . . . . . . 20
2.4 Tín hiệu tương tự và tín hiệu số . . . . . . . . . . . . . . . . . 22
2.5 Tín hiệu tuần hoàn và tín hiệu không tuần hoàn . . . . . . . . 24
2.6 Tín hiệu năng lượng và tín hiệu công suất . . . . . . . . . . . 25
2.7 Tín hiệu ngẫu nhiên và tín hiệu tất định . . . . . . . . . . . . 29
2.8 Một vài phép toán với tín hiệu . . . . . . . . . . . . . . . . . . 30
2.9 Tổng kết chương . . . . . . . . . . . . . . . . . . . . . . . . . 32
2.10 Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 32
Chương này giới thiệu khái niệm tín hiệu - yếu tố trung tâm trong các hệ thống truyền thông và xử lý tín hiệu. Sinh viên sẽ được làm quen với các cách phân loại tín hiệu, các đặc trưng quan trọng như tuần hoàn, năng lượng, công suất và tính ngẫu nhiên. Ngoài ra, chương còn trình bày các phép biến đổi cơ bản như dịch, co giãn và đảo ngược theo thời gian. Những nội dung này là tiền đề quan trọng cho việc phân tích tín hiệu trong miền thời gian và miền tần số ở các chương sau.
2.1 Tổng quan về tín hiệu
Tín hiệu là một tập hợp thông tin hoặc dữ liệu mang theo một thông điệp nào đó.
Ví dụ về tín hiệu có thể kể đến như tín hiệu truyền hình, tín hiệu điện thoại, doanh số hàng tháng của một tập đoàn, hay giá cuối ngày của thị trường chứng khoán.
Trong môn học này, chúng ta sẽ tập trung vào các tín hiệu là hàm của thời gian, tức là các tín hiệu có giá trị thay đổi theo thời gian.
Một số câu hỏi quan trọng cần được đặt ra khi nghiên cứu về tín hiệu bao gồm:
Làm thế nào để đo lường một tín hiệu? Làm thế nào để phân biệt hai tín hiệu khác nhau? Việc trả lời những câu hỏi này sẽ giúp chúng ta hiểu rõ hơn về bản chất của tín hiệu và cách chúng được sử dụng trong truyền thông và xử lý thông tin.
2.2 Phân loại tín hiệu
Việc phân loại tín hiệu đóng vai trò quan trọng trong lĩnh vực xử lý và truyền thông tín hiệu, giúp đảm bảo hệ thống hoạt động hiệu quả và chính xác. Trước hết, phân loại tín hiệu cho phép lựa chọn phương pháp xử lý phù hợp. Ví dụ, tín hiệu liên tục cần kỹ thuật xử lý tương tự, trong khi tín hiệu rời rạc hoặc số sẽ sử dụng xử lý số. Thứ hai, phân loại giúp thiết kế hệ thống phù hợp với đặc điểm của từng
19


## Trang 31
<a id="p31"></a>

CHƯƠNG 2. TÍN HIỆU
loại tín hiệu, từ đó tối ưu hóa các thành phần như bộ lọc, bộ mã hóa hay giao thức truyền. Ngoài ra, việc xác định tín hiệu là xác định hay ngẫu nhiên cũng ảnh hưởng đến cách mô hình hóa và dự đoán tín hiệu, bởi tín hiệu xác định có thể mô tả bằng công thức toán học cụ thể, còn tín hiệu ngẫu nhiên yêu cầu sử dụng các công cụ xác suất và thống kê. Phân loại tín hiệu còn hỗ trợ việc lựa chọn giải pháp lưu trữ và truyền dẫn tối ưu, khi tín hiệu số dễ dàng được nén và mã hóa hơn so với tín hiệu tương tự. Cuối cùng, việc hiểu rõ bản chất và phân loại tín hiệu giúp định hướng đúng đắn trong từng ứng dụng thực tế, như dùng tín hiệu công suất trong phát thanh truyền hình hay tín hiệu năng lượng trong truyền dữ liệu ngắt quãng. Nhờ đó, việc phân loại tín hiệu trở thành một bước nền tảng không thể thiếu trong thiết kế và triển khai các hệ thống truyền thông hiện đại. Dựa trên tính chất, có 5 cách phân loại tín hiệu bao gồm:
- Tín hiệu liên tục - Tín hiệu rời rạc (theo thời gian)
- Tín hiệu tương tự - Tín hiệu số
- Tín hiệu tuần hoàn - Tín hiệu không tuần hoàn
- Tín hiệu công suất - Tín hiệu năng lượng
- Tín hiệu ngẫu nhiên (xác suất) - Tín hiệu xác định.
2.3 Tín hiệu liên tục và tín hiệu rời rạc (theo thời gian)
Tín hiệu liên tục (continuous-time signal) là loại tín hiệu có giá trị xác định tại mọi thời điểm trong một khoảng thời gian liên tục. Điều này có nghĩa là thời gian của tín hiệu không bị rời rạc hóa, và tín hiệu có thể được mô tả bằng một hàm toán học liên tục theo thời gian, ví dụ s(t), t ∈ R+
. Tín hiệu liên tục thường xuất hiện
trong tự nhiên và trong các hệ thống vật lý, chẳng hạn như âm thanh, ánh sáng, nhiệt độ, hay điện áp tương tự. Đặc điểm của tín hiệu liên tục là nó có thời gian liên tục, tức có thể nhận giá trị tại vô số thời điểm. Trong nhiều ứng dụng thực tế, tín hiệu liên tục thường có cả biên độ liên tục. Lưu ý, tín hiệu liên tục là một khái niệm nền tảng trong lý thuyết tín hiệu và đóng vai trò quan trọng trong nhiều ứng dụng kỹ thuật và thực tiễn, đặc biệt là trong các hệ thống cảm biến, điều khiển tự động và truyền thông tương tự.
Tín hiệu rời rạc là loại tín hiệu chỉ được xác định tại những thời điểm rời rạc, thường là các thời điểm cách đều nhau theo đơn vị thời gian. Không giống như tín hiệu liên tục biến thiên theo thời gian một cách mượt mà, tín hiệu rời rạc chỉ tồn tại tại các điểm có giá trị nguyên, ký hiệu là s[n] = sin(0.2πn), trong đó n là một số nguyên biểu thị thời gian rời rạc. Các tín hiệu rời rạc thường được tạo ra thông qua quá trình lấy mẫu từ tín hiệu liên tục, tức là đo giá trị của tín hiệu tại những
20


![ce-lec trang 31](../assets/ce-lec/p0031.webp)


## Trang 32
<a id="p32"></a>

CHƯƠNG 2. TÍN HIỆU
khoảng thời gian xác định. Nhờ đặc tính rời rạc, loại tín hiệu này rất phù hợp để xử lý bằng máy tính, đặc biệt trong các hệ thống xử lý tín hiệu số. Tín hiệu rời rạc có thể được phân loại thành tín hiệu tuần hoàn và không tuần hoàn, hữu hạn và vô hạn, hoặc theo các tiêu chí vật lý như năng lượng và công suất. Chúng đóng vai trò quan trọng trong nhiều lĩnh vực ứng dụng như xử lý âm thanh, xử lý ảnh, truyền thông số, điều khiển tự động, và phân tích tín hiệu sinh học trong y học. Xử lý tín hiệu dưới dạng rời rạc giúp hệ thống hiện đại hoạt động hiệu quả, chính xác và linh hoạt hơn. Hình 2.1 minh họa về tín hiệu liên tục và rời rạc về mặt thời gian.
Hình 2.1: Tín hiệu liên tục và tín hiệu rời rạc
Về mặt toán học, quá trình lấy mẫu là quá trình nhân tín hiệu liên tục s(t) với một chuỗi xung Dirac có chu kỳ lấy mẫu T (khoảng thời gian giữa hai mẫu liên tiếp) được định nghĩa như sau δT (t) =
∞
−∞
δ(t − nT), (2.1)
trong xung Diract cơ bản δ(t) được định nghĩa dưới dạng chính tắc δ(t) =
⎧
⎨
⎩
1, nếu t = 0,
0, nếu t ̸= 0.
(2.2)
Kết quả thu được là tín hiệu lấy mẫu
ssamp(t) = s(t)δT (t)
=
∞
−∞
s(nT)δ(t − nT).
(2.3)
21


![ce-lec trang 32](../assets/ce-lec/p0032.webp)


## Trang 33
<a id="p33"></a>

CHƯƠNG 2. TÍN HIỆU
Tín hiệu này chứa các giá trị của tín hiệu ban đầu tại các thời điểm rời rạc t = nT.
Nếu ta chỉ quan tâm đến dãy các giá trị lấy mẫu s[n] = s(nT), ta thu được tín hiệu rời rạc theo thời gian. Trong một số trường hợp, có thể "hoàn tác" thao tác lấy mẫu.
Tức là có thể khôi phục lại tín hiệu thời gian liên tục s(t) từ tín hiệu thời gian rời rạc s[nT], ∀n.
Định lý 2.1 (Định lý lấy mẫu Nyquist-Shannon). Nếu tần số cao nhất trong phổ tín hiệu là fmax
, tín hiệu có thể được tái tạo lại từ các mẫu của nó được lấy với tốc độ không nhỏ hơn 2fmax mẫu mỗi giây. Định nghĩa fs là tần số lấy mẫu của tín hiệu, ta có điều kiện ràng buộc fs ≥ 2fmax. (2.4)
Nếu điều kiện này không được thỏa mãn, hiện tượng nhiễu lấy mẫu (aliasing) sẽ xảy ra, khiến tín hiệu gốc không thể phục hồi chính xác từ tín hiệu rời rạc. Quá trình lấy mẫu là bước trung gian cần thiết trong việc chuyển đổi tín hiệu từ miền tương tự (analog) sang miền số (digital), tiền đề cho các kỹ thuật xử lý tín hiệu số.
Hình 2.2 mô tả quá trình lấy mẫu tín hiệu liên tục: tín hiệu s(t) được lấy mẫu theo chu kỳ T để tạo ra tín hiệu rời rạc si = s(iT)
Hình 2.2: Ví dụ về lấy mẫu Nyquist-Shannon
2.4 Tín hiệu tương tự và tín hiệu số
Tín hiệu tương tự (analog signal) là một loại tín hiệu có đặc trưng biến thiên liên tục theo thời gian và có thể nhận mọi giá trị trong một khoảng biên độ xác định.
Tín hiệu tương tự được xác định tại mọi thời điểm t trong miền thời gian và có biên độ liên tục, phản ánh chính xác các hiện tượng vật lý trong thế giới thực như âm thanh, nhiệt độ, áp suất hoặc điện áp. Về mặt toán học, tín hiệu tương tự thường được biểu diễn dưới dạng một hàm thời gian s(t), ví dụ như tín hiệu điều hòa s(t) = A cos(ωt + ϕ), (2.5)
22


![ce-lec trang 33](../assets/ce-lec/p0033.webp)


## Trang 34
<a id="p34"></a>

CHƯƠNG 2. TÍN HIỆU
trong đó A là biên độ, ω = 2πf là tần số góc được định nghĩa với f là tần số của tín hiệu, và ϕ là pha ban đầu. Tín hiệu tương tự đóng vai trò quan trọng trong các hệ thống đo lường, truyền thông và điều khiển vì nó mô tả chính xác các đại lượng liên tục trong tự nhiên.
Tín hiệu số (digital signal) là tín hiệu có giá trị xác định tại các thời điểm rời rạc và biên độ của nó chỉ nhận một tập hợp hữu hạn các giá trị, thường được biểu diễn bằng chuỗi nhị phân trong các hệ thống xử lý số. Không giống như tín hiệu tương tự có miền thời gian và biên độ liên tục, tín hiệu số là kết quả của quá trình rời rạc hóa tín hiệu tương tự thông qua ba bước chính: lấy mẫu (sampling) theo định lý Nyquist-Shannon; lượng tử hóa (quantization) để ánh xạ giá trị biên độ liên tục sang giá trị rời rạc và mã hóa (encoding) biễn giá trị lượng tử thành chuỗi bit 0 và
1. Tín hiệu số thích hợp cho việc lưu trữ, xử lý và truyền dẫn trong các hệ thống kỹ thuật số như máy tính, vi điều khiển, và thiết bị số vì tính chống nhiễu cao, khả năng mã hóa linh hoạt, cũng như khả năng tích hợp với các thuật toán xử lý tín hiệu hiện đại. Một tín hiệu số có thể được biểu diễn dưới dạng chuỗi x[n], trong đó n là chỉ số rời rạc thời gian và mỗi x[n] là một giá trị biên độ rời rạc, thường được mã hóa dưới dạng các bit nhị phân. Hình 2.3 minh họa về tín hiệu liên tục và rời rạc về mặt thời gian.
Hình 2.3: Tín hiệu tương tự và tín hiệu số
Người ta có thể thu được tín hiệu số thời gian rời rạc bằng cách lấy mẫu và lượng tử hóa một tín hiệu tương tự thời gian liên tục. Cụ thể như sau
- Để xử lý tín hiệu trong các hệ thống số, người ta cần chuyển đổi tín hiệu tương tự thành tín hiệu kỹ thuật số. Quá trình này bao gồm nhiều bước, trong đó bộ lượng tử hóa (quantizer) đóng vai trò then chốt trong việc biến đổi các giá trị
23


![ce-lec trang 34](../assets/ce-lec/p0034.webp)


## Trang 35
<a id="p35"></a>

CHƯƠNG 2. TÍN HIỆU
biên độ liên tục thành giá trị rời rạc. Sau khi tín hiệu tương tự được lấy mẫu theo thời gian, mỗi mẫu có giá trị biên độ thực (liên tục) sẽ được đưa vào khối lượng tử hóa để ánh xạ về một giá trị gần nhất trong một tập hợp hữu hạn các mức định trước.
- Biên độ của tín hiệu tương tự sẽ được chia thành L khoảng rời rạc, tương ứng với L mức lượng tử. Mỗi mẫu của tín hiệu - vốn có thể nhận vô số giá trị - sẽ được làm tròn hoặc làm gần đến một mức lượng tử gần nhất trong các mức này. Nhờ vậy, thay vì lưu trữ các giá trị biên độ dưới dạng số thực (khó thực hiện trong máy tính), hệ thống chỉ cần mã hóa mỗi mẫu thành một tổ hợp bit tương ứng với mức lượng tử mà nó được gán vào.
- Tuy nhiên, quá trình lượng tử hóa này gây ra sai số nhất định do làm tròn biên độ và dẫn đến một dạng mất mát thông tin, gọi là nhiễu lượng tử (quantization noise). Do việc làm tròn các giá trị biên độ, phần sai lệch giữa giá trị gốc và giá trị đã lượng tử hóa sẽ làm giảm độ chính xác của tín hiệu. Mặc dù có thể giảm sai số này bằng cách tăng số mức lượng tử (tăng số bit dùng để mã hóa), nhưng không thể loại bỏ hoàn toàn mất mát thông tin trong lượng tử hóa.
Trong thực tế, tín hiệu số đóng vai trò cốt lõi trong các hệ thống truyền thông số, xử lý âm thanh/hình ảnh số, và hệ thống điều khiển nhúng, nơi mà hiệu suất và tính chính xác cao là yêu cầu quan trọng. Khái niệm về tín hiệu tương tự và tín hiệu số khác với khái niệm về tín hiệu thời gian liên tục và thời gian rời rạc.
2.5 Tín hiệu tuần hoàn và tín hiệu không tuần hoàn
Tín hiệu tuần hoàn là loại tín hiệu có dạng sóng lặp lại theo chu kỳ, nghĩa là giá trị của tín hiệu lặp lại giống hệt sau một khoảng thời gian cố định. Về mặt toán học, một tín hiệu g(t) được gọi là tuần hoàn nếu tồn tại một hằng số dương T0 > 0 thỏa mãn điều kiện sau g(t) = g(t + T0), ∀t ∈ R+. (2.6) với T0 là chu kỳ của tín hiệu. Trong miền rời rạc, một tín hiệu x[n] là tuần hoàn nếu tồn tại số nguyên dương N sao cho x[n] = x[n + N], ∀n ∈ Z. (2.7)
Một tín hiệu là không tuần hoàn nếu không thỏa mãn tính chất trên. Một số hàm tuần hoàn phổ biến như sin(w0t), cos(w0, t), e^(jw)0 t, với w0 = 2π
T0
và T0
chu kỳ của hàm
tuần hoàn. Lưu ý: e^(jw)0
t = cos(w0t) + j sin(w0t) với số thực đơn vị j^2 = −1. Một tín hiệu tuần hoàn g(t) có thể được tạo ra bằng cách kéo dài tuần hoàn bất kỳ đoạn nào của g(t) trong khoảng thời gian T0 như trong Hình 2.4.
24


![ce-lec trang 35](../assets/ce-lec/p0035.webp)


## Trang 36
<a id="p36"></a>

CHƯƠNG 2. TÍN HIỆU
Hình 2.4: Các loại tín hiệu tuần hoàn
Tín hiệu tuần hoàn đóng vai trò quan trọng trong nhiều lĩnh vực như xử lý âm thanh, truyền thông, phân tích phổ và tổng hợp tín hiệu. Đặc điểm nổi bật của tín hiệu tuần hoàn là có thể được biểu diễn bằng chuỗi Fourier, giúp phân tích tín hiệu thành các thành phần tần số cơ bản, từ đó phục vụ cho việc xử lý và lọc tín hiệu hiệu quả hơn. Trong hệ thống thực tế, việc xác định chu kỳ và tính chất tuần hoàn của tín hiệu giúp tiết kiệm tài nguyên xử lý và dễ dàng hơn trong thiết kế hệ thống điều khiển hoặc truyền thông.
2.6 Tín hiệu năng lượng và tín hiệu công suất
Trong lý thuyết xử lý tín hiệu, năng lượng của một tín hiệu phản ánh "cường độ" tích lũy mà tín hiệu đó mang theo trong toàn bộ miền thời gian. Đây là một đại lượng quan trọng dùng để phân loại tín hiệu và phân tích các hệ thống xử lý tín hiệu. Năng lượng tín hiệu Eg của tín hiệu thực g(t) được định nghĩa như sau
Eg =
∞
−∞
g^2(t)dt. (2.8)
Trong trường hợp tín hiệu g(t) biểu diễn dưới dạng phức, thì năng lượng của g(t) được tính như sau
Eg =
∞
−∞
g∗(t)g(t)dt
=
∞
−∞
|g(t)|2dt,
(2.9)
trong đó g∗(t) là liên hợp phức của g(t). Nếu giá trị của tích phân này hữu hạn
Eg < ∞, ta nói rằng tín hiệu đó là tín hiệu năng lượng (energy signal).
25


![ce-lec trang 36](../assets/ce-lec/p0036.webp)


## Trang 37
<a id="p37"></a>

CHƯƠNG 2. TÍN HIỆU
Đối với tín hiệu rời rạc g[n], năng lượng của tín hiệu được xác định như sau
Eg =
⎧
⎨
⎩
∞
n=−∞
x^2[n], tín hiệu thực,
∞
n=−∞
|x[n]|2, tín hiệu phức.
(2.10)
Tín hiệu rời rạc cũng được gọi là tín hiệu năng lượng nếu tổng trên hội tụ (hữu hạn). Điều kiện cần để năng lượng là hữu hạn nếu biên độ tín hiệu sẽ tiến tới 0 theo thời gian. Hình 2.5 mô tả tín hiệu năng lượng hữu hạn và Hình 2.6 là ví dụ của tín hiệu không là tín hiệu năng lượng. Ngoài ra Hình 2.7 mô tả một tín hiệu rời rạc.
0 2 4 6 8 10
Th i gian (t)
0.4
0.2
0.0
0.2
0.4
0.6
0.8
Biên
Eg
= sin2 (2 t)e 2tdt= 2
1+4 2
0.24
Eg
<
Tín hi u n ng l ng gi i h n (energy-limited signal)
Hình 2.5: Ví dụ về tín hiệu năng lượng hữu hạn (tín hiệu năng lượng theo định nghĩa)
0 2 4 6 8 10
Th i gian (t)
0
5000
10000
15000
20000
Biên
Eg
=
0
e^(2t) dt
Eg
Tín hi u không ph i tín hi u n ng l ng
Hình 2.6: Ví dụ về tín hiệu có năng lượng vô hạn (không phải là tín hiệu năng lượng theo định nghĩa)
Trong lý thuyết xử lý tín hiệu, tín hiệu công suất (power signal) là loại tín hiệu có năng lượng vô hạn nhưng công suất trung bình hữu hạn. Công suất của tín hiệu có thể được hiểu là mức độ năng lượng mà tín hiệu truyền tải trong một đơn vị thời gian. Tín hiệu công suất thường xuất hiện trong các tín hiệu lặp lại, chẳng hạn như tín hiệu sóng sin, tín hiệu âm thanh, hoặc tín hiệu trong truyền thông. Hình 2.8 và
26


![ce-lec trang 37](../assets/ce-lec/p0037.webp)


## Trang 38
<a id="p38"></a>

CHƯƠNG 2. TÍN HIỆU
0.0 0.2 0.4 0.6 0.8
Th i gian (giây)
1.00
0.75
0.50
0.25
0.00
0.25
0.50
0.75
1.00
Biên
Tín hi u r i r c (discrete signal)
Hình 2.7: Tín hiệu năng lượng rời rạc trong khoảng thời gian xác định
2.9 mô tả ví dụ về tín hiệu sóng sin và tín hiệu âm thanh, một trong những loại tín hiệu công suất.
0 1 2 3 4 5 6
Th i gian (t)
1.00
0.75
0.50
0.25
0.00
0.25
0.50
0.75
1.00
Biên
Tín hi u sóng sin
x(t)=sin(2 t)
Hình 2.8: Tín hiệu công suất của sóng sin
Công suất trung bình Pg
của một tín hiệu được tính theo công thức
Pg = lim
T→∞
1
T
T
2
−T
2
|g(t)|2dt. (2.11)
Đối với tín hiệu thực, công suất trung bình Pg được tính như sau
Pg = lim
T→∞
1
T
T
2
−T
2
g^2(t)dt. (2.12)
27


![ce-lec trang 38](../assets/ce-lec/p0038.webp)


## Trang 39
<a id="p39"></a>

CHƯƠNG 2. TÍN HIỆU
0.000 0.002 0.004 0.006 0.008 0.010
Th i gian (giây)
1.00
0.75
0.50
0.25
0.00
0.25
0.50
0.75
1.00
Biên
Tín hi u âm thanh (t h p nhi u t n s )
Hình 2.9: Tín hiệu công suất của sóng âm thanh
Một tín hiệu là tín hiệu công suất nếu công suất Pg là hữu hạn, 0 < Pg < ∞. Bên cạnh đó, một tín hiệu không thể vừa là tín hiệu công suất vừa là tín hiệu năng lượng.
Lưu ý rằng ở một số tài liệu, công suất của tín hiệu có thể được định nghĩa như sau
Pg = lim
T→∞
1
2T
T
−T
|g(t)|2dt. (2.13)
Kết quả công suất vẫn là trung bình năng lượng của tín hiệu trong một chu kỳ. Đối với tín hiệu rời rạc g[n], công suất của tín hiệu được định nghĩa như sau
Pg = lim
N→∞
1
2N + 1
N
n=−N
|x[n]|2. (2.14)
Các công thức trên tính công suất trung bình của tín hiệu trong một khoảng thời gian dài (hoặc qua một số mẫu trong tín hiệu rời rạc). Điều này giúp xác định cường độ năng lượng mà tín hiệu "tiêu thụ" hoặc "truyền tải" trong mỗi chu kỳ.
Ví dụ 2.1. Giả sử tín hiệu g(t) = A cos(ω0t + θ), công suất của tín hiệu là
Pg = lim
T→∞
1
T
T/2
−T/2
A^2 cos2(ω0t + θ)dt
= lim
T→∞
1
T
T/2
−T/2
A^2
2
(1 + cos(2ω0t + 2θ))dt
=
A^2
2
lim
T→∞
1
T
T/2
−T/2
dt +
1
T
T/2
−T/2
cos(2ω0t + 2θ)dt
=
A^2
2
(2.15)
Tín hiệu công suất có tổng năng lượng trong suốt thời gian không hữu hạn, tức
28


![ce-lec trang 39](../assets/ce-lec/p0039.webp)


## Trang 40
<a id="p40"></a>

CHƯƠNG 2. TÍN HIỆU
là Eg = ∞. Tuy nhiên, công suất của tín hiệu luôn có giá trị hữu hạn. Ví dụ minh họa được chỉ giải thích rõ trong Hình 2.10.
10.0 7.5 5.0 2.5 0.0 2.5 5.0 7.5 10.0
Th i gian (t)
1.0
0.5
0.0
0.5
1.0
1.5
Biên
Eg
= cos2 ( 0
t+ )dt
Pg
=lim
T
1
T
T
T
cos2 ( 0
t+ )dt=1
2
<
Tín hi u công su t (power signal)
Hình 2.10: Tín hiệu công suất
2.7 Tín hiệu ngẫu nhiên và tín hiệu tất định
Tín hiệu ngẫu nhiên (random signal) là loại tín hiệu có đặc điểm không thể dự đoán được trước, nghĩa là các giá trị của tín hiệu không theo một quy luật xác định và thay đổi một cách ngẫu nhiên theo thời gian. Trong các hệ thống thực tế, rất nhiều tín hiệu như tiếng ồn trong các hệ thống, sự thay đổi nhiệt độ trong môi trường, hay các biến động trong tài chính đều mang tính chất ngẫu nhiên. Các khái niệm và tính chất liên quan đến tín hiệu ngẫu nhiên:
- Biến ngẫu nhiên: Tín hiệu ngẫu nhiên có thể được mô tả bằng các biến ngẫu nhiên (random variables), là những đại lượng mà giá trị của chúng không xác định trước mà được phân phối theo một phân phối xác suất. Tín hiệu ngẫu nhiên có thể là một chuỗi các biến ngẫu nhiên thay đổi theo thời gian.
- Xử lý thống kê: Các tín hiệu ngẫu nhiên thường được phân tích và xử lý theo phương pháp thống kê, sử dụng các khái niệm như kỳ vọng (expectation), phương sai (variance), đại lượng tự tương quan (autocorrelation function), và mật độ phổ (power spectral density).
- Phân phối xác suất: Tín hiệu ngẫu nhiên có thể được mô tả thông qua các phân phối xác suất khác nhau, ví dụ như phân phối chuẩn (Gaussian distribution), phân phối Poisson, hay phân phối Bernoulli, tùy thuộc vào tính chất ngẫu nhiên của tín hiệu.
Ví dụ về tín hiệu ngẫu nhiên như nhiễu (noise) trong các hệ thống điện tử. Nhiễu có thể xuất hiện trong quá trình truyền tín hiệu, hoặc trong các bộ khuếch đại và được đặc trưng bằng phân phối Gaussian. Tín hiệu truyền thông qua kênh thông tin
29


![ce-lec trang 40](../assets/ce-lec/p0040.webp)


## Trang 41
<a id="p41"></a>

CHƯƠNG 2. TÍN HIỆU
bị ảnh hưởng bởi nhiều yếu tố ngẫu nhiên như nhiễu và suy hao, dẫn đến tín hiệu nhận được sẽ là một tín hiệu ngẫu nhiên.
Một tín hiệu chỉ được biết đến dưới dạng mô tả xác suất là một tín hiệu ngẫu nhiên. Các đặc trưng thống kê quan trọng của tín hiệu ngẫu nhiên
- Kỳ vọng và phương sai: Kỳ vọng (mean) cho biết giá trị trung bình của tín hiệu trong một khoảng thời gian, trong khi phương sai (variance) thể hiện sự biến động của tín hiệu quanh giá trị trung bình.
- Hàm tự tương quan: Tín hiệu ngẫu nhiên thường được phân tích thông qua hàm tự tương quan (autocorrelation), đại diện cho mối quan hệ giữa giá trị của tín hiệu tại hai thời điểm khác nhau. Đặc biệt, trong các tín hiệu ngẫu nhiên có tính dừng (stationarity), hàm tự tương quan chỉ phụ thuộc vào độ lệch thời gian giữa hai điểm, chứ không phụ thuộc vào thời gian tuyệt đối.
Tín hiệu ngẫu nhiên là cơ sở để xây dựng các mô hình trong các hệ thống viễn thông. Trong hệ thống xử lý tín hiệu, việc lọc tín hiệu ngẫu nhiên (như lọc tiếng ồn) là một vấn đề quan trọng. Các thuật toán như lọc Kalman và lọc Wiener được sử dụng để giảm nhiễu và phục hồi tín hiệu gốc từ tín hiệu ngẫu nhiên.
Tín hiệu tất định là tín hiệu có đặc điểm là giá trị của nó được xác định hoàn toàn bởi một hàm toán học trong mọi thời điểm. Nghĩa là, nếu biết được phương trình mô tả tín hiệu, ta có thể dự đoán chính xác giá trị của tín hiệu tại bất kỳ thời điểm nào mà không có sự không chắc chắn hay thay đổi ngẫu nhiên. Trong tín hiệu tất định, mọi yếu tố của tín hiệu đều có thể được xác định chính xác từ các tham số đầu vào. Tín hiệu tất định thường xuất hiện trong các hệ thống lý thuyết, mô phỏng, và trong các hệ thống kỹ thuật khi chúng ta muốn mô hình hóa các tín hiệu có hành vi cố định, dễ dự đoán. Cụ thể hơn, các tín hiệu tất định được sử dụng trong thiết kế mạch điện, điều khiển tự động, truyền thông, và nhiều hệ thống kỹ thuật khác nơi yêu cầu tính toán chính xác và xác định.
2.8 Một vài phép toán với tín hiệu
Dịch tín hiệu theo thời gian: Tín hiệu x(t) và phiên bản của nó nhưng dịch đi T đơn vị thời gian được gọi là y(t) sẽ được biểu diễn như sau:
y(t) = x(t + T) hoặc y(t) = x(t − T). (2.16)
Nếu dịch x(t) đi +T đơn vị thời gian thì đây là dịch sang trái và được gọi là phiên bản sớm x(t + T). Ngược lại, nếu dịch x(t) đi −T đơn vị thời gian thì đây là dịch sang phải và được gọi là phiên bản trễ x(t − T). Hình 2.11 mô tả quá trình dịch trái và dịch phải tín hiệu theo thời gian.
30


## Trang 42
<a id="p42"></a>

CHƯƠNG 2. TÍN HIỆU
Hình 2.11: Dịch tín hiệu theo thời gian
Hình 2.12: Minh họa mở rộng và nén tín hiệu theo thời gian
Mở rộng tín hiệu theo thời gian (time scaling): "Time scaling" là thuật ngữ chỉ việc mở rộng hoặc thu hẹp tín hiệu theo trục thời gian. Giả thiết đã có tín hiệu x(t), phiên bản tín hiệu thu hẹp theo thời gian k lần được định nghĩa như sau y(t) = x t k hoặc y(t) = x(kt). (2.17)
Nếu k > 1, y(t) là phiên bản nén của x(t). Ngược lại, nếu 0 < k < 1, y(t) là phiên bản mở rộng của x(t). Hình 2.12 minh họa mở rộng tín hiệu theo thời gian.
Đảo ngược theo thời gian (Time inversion): Là trường hợp đặc biệt của Time
Scaling với k = −1 như minh họa trong Hình 2.13.
Hình 2.13: Minh họa phép toán đảo ngược theo thời gian
31


![ce-lec trang 42](../assets/ce-lec/p0042.webp)


## Trang 43
<a id="p43"></a>

CHƯƠNG 2. TÍN HIỆU
2.9 Tổng kết chương
Chương này đã cung cấp những kiến thức nền tảng về tín hiệu - thành phần cốt lõi trong kỹ thuật truyền thông và xử lý tín hiệu. Sinh viên đã được tìm hiểu khái niệm tín hiệu như là một hàm mang thông tin thay đổi theo thời gian, có thể tồn tại dưới dạng liên tục hoặc rời rạc, tương tự hoặc số. Việc phân loại tín hiệu theo các tiêu chí như thời gian, biên độ, tính lặp lại, năng lượng - công suất và tính xác định
(tất định hoặc ngẫu nhiên) giúp lựa chọn phương pháp xử lý phù hợp trong từng ứng dụng. Đặc biệt, chương đã giới thiệu định lý lấy mẫu Nyquist-Shannon giúp chuyển đổi tín hiệu liên tục sang dạng số, cùng với khái niệm lượng tử hóa và nhiễu lượng tử. Bên cạnh đó, các phép toán cơ bản như dịch thời gian, thu phóng và đảo ngược tín hiệu là những công cụ trực quan và quan trọng để phân tích, tổng hợp và biến đổi tín hiệu trong cả miền thời gian lẫn miền tần số. Ngoài ra, chươngnày cũng đã phân biệt rõ giữa tín hiệu tất định - có thể mô tả chính xác bằng hàm toán học và tín hiệu ngẫu nhiên, chỉ có thể mô tả bằng các đặc trưng thống kê như kỳ vọng, phương sai và hàm tự tương quan. Kiến thức trong chương này là tiền đề quan trọng cho việc nghiên cứu các hệ thống truyền thông, kỹ thuật lọc tín hiệu, biến đổi Fourier và xử lý tín hiệu trong các chương tiếp theo.
2.10 Bài tập
2.10.1 Bài tập tự luận
Bài tập 2.1. Phân biệt các khái niệm tín hiệu liên tục, tín hiệu rời rạc (trong miền thời gian) với tín hiệu tương tự - tín hiệu số.
Bài tập 2.2. Cho các tín hiệu sau, hãy phân loại theo các tiêu chí đã học (liên tục/rời rạc, tương tự/số, tuần hoàn/không tuần hoàn, năng lượng/công suất, tất định/ngẫu nhiên):
1. Dữ liệu đo nhiệt độ mỗi phút trong ngày.
2. Sóng hình sin x(t) = sin(2πt).
3. Chuỗi nhịp tim đo từ cảm biến sinh học.
4. Dữ liệu nhị phân điều khiển thiết bị: x[n] = {0, 1, 0, 1, . . . }.
Bài tập 2.3. Cho tín hiệu x(t) = rect(t) là hàm hình chữ nhật bằng 1 trong khoảng
[−1, 1] và bằng 0 ở ngoài khoảng này. Hãy vẽ và mô tả các tín hiệu sau:
1. x(t − 1)
2. x(2t)
3. x(−t + 1)
Bài tập 2.4. Một tín hiệu x(t) có thành phần tần số cao nhất là fmax = 6 kHz.
32


## Trang 44
<a id="p44"></a>

CHƯƠNG 2. TÍN HIỆU
1. Hỏi tần số lấy mẫu tối thiểu cần thiết theo định lý Nyquist là bao nhiêu?
2. Nếu lấy mẫu với fs = 8 kHz, điều gì xảy ra? Nếu fs = 4 kHz thì sao?
Bài tập 2.5. Giải thích sự khác nhau giữa tín hiệu công suất và tín hiệu năng lượng.
Cho ví dụ minh họa cụ thể cho từng loại.
Bài tập 2.6. Tín hiệu x(t) = cos(2πt) là tín hiệu tất định. Nếu ta cộng thêm nhiễu trắng n(t) vào để tạo thành y(t) = cos(2πt) + n(t) thì y(t) có còn là tín hiệu tất định không? Giải thích.
Bài tập 2.7. Tín hiệu x(t) = Ae^(−at) với A > 0, a > 0. Hãy kiểm tra xem tín hiệu này là tín hiệu năng lượng hay công suất. Tính năng lượng hoặc công suất (nếu có).
Bài tập 2.8. Bạn đang phát triển một ứng dụng ghi âm và phát lại tiếng nói. Mô tả ngắn gọn quá trình chuyển đổi tín hiệu từ analog → số → lưu trữ → phát lại (digital
→ analog). Liên hệ với các khái niệm đã học trong chương.
Bài tập 2.9. Cho x(t) là tín hiệu liên tục. Chứng minh các nhận định sau
a) Nếu năng lượng của x(t) là hữu hạn, thì công suất trung bình của x(t) bằng 0.
b) Nếu công suất trung bình của x(t) khác 0, x(t) có năng lượng vô hạn.
2.10.2 Bài tập trắc nghiệm
Câu 2.1. Đặc điểm nào sau đây mô tả chính xác một tín hiệu liên tục (continuous- time signal)?
A. Tín hiệu chỉ được xác định tại những thời điểm rời rạc.
B. Tín hiệu chỉ được mô tả bằng chuỗi bit nhị phân.
C. Tín hiệu có giá trị xác định tại mọi thời điểm trong một khoảng thời gian liên tục.
D. Biên độ của tín hiệu chỉ nhận một tập hữu hạn các giá trị.
Câu 2.2. Khác biệt chính giữa tín hiệu tương tự (analog) và tín hiệu số (digital) nằm ở yếu tố nào?
A. Tín hiệu tương tự có miền thời gian liên tục; tín hiệu số có miền thời gian rời rạc.
B. Tín hiệu tương tự có biên độ liên tục; tín hiệu số có biên độ chỉ nhận một tập hợp hữu hạn các giá trị.
C. Tín hiệu tương tự dễ xử lý bằng máy tính hơn.
D. Tín hiệu số không bị ảnh hưởng bởi nhiễu.
Câu 2.3. Quá trình chuyển đổi một tín hiệu tương tự liên tục thành một tín hiệu số
(digital) bao gồm những bước nào sau đây?
33


## Trang 45
<a id="p45"></a>

CHƯƠNG 2. TÍN HIỆU
A. Đồng bộ pha, Lọc thông thấp, và Mã hóa.
B. Lấy mẫu, Lượng tử hóa, và Mã hóa.
C. Chuẩn hóa, Biến đổi Fourier, và Lấy mẫu.
D. Biến đổi Fourier và Lọc phối hợp.
Câu 2.4. Đặc điểm nào sau đây là ưu điểm nổi bật của kênh có dây (wired channel) so với kênh không dây?
A. Linh hoạt, dễ triển khai, phạm vi rộng.
B. Độ tin cậy cao và khả năng truyền tải dữ liệu với băng thông rất lớn (ví dụ:
cáp quang).
C. Dễ bị nhiễu từ các nguồn sóng khác và các yếu tố môi trường.
D. Dễ bị nghe trộm hoặc đánh cắp dữ liệu.
Câu 2.5. Một tín hiệu x(t) = cos(8πt) + cos(14πt) + cos2(8πt). Tần số lấy mẫu tối thiểu theo định lý Nyquist là bao nhiêu?
A. 8 [Hz] B. 7 [Hz] C. 14 [Hz] D. 16 [Hz]
Câu 2.6. Phát biểu nào sau đây là đúng về tín hiệu công suất?
A. Tín hiệu công suất là tín hiệu tuần hoàn.
B. Công suất của tín hiệu công suất được tính bằng công thức PT = limT→∞
1
T
T/2
−T/2
|g(t)|2 dt.
C. Tín hiệu tuần hoàn là tín hiệu công suất.
D. Một tín hiệu vừa có thể là tín hiệu năng lượng vừa có thể là tín hiệu công suất.
Câu 2.7. Tín hiệu nào dưới đây là tín hiệu công suất?
A. s(t) = 2 cos2(2πf0t)
B. s(t) = const (hằng số khác 0)
C. s(t) = ej2πf0
t
D. s(t) = PT (t)
Câu 2.8. Một hệ thống truyền thông số đang truyền một chuỗi dữ liệu nhị phân với tốc độ bit Rb = 8 Mbps. Tính khoảng thời gian tồn tại Tb của mỗi bit trong quá trình truyền.
A. 0.125 [µs] B. 0.125 [s] C. 125 [ns] D. 125 [ps]
Câu 2.9. Một tín hiệu tương tự có tần số cao nhất là fmax = 16 [kHz]. Nếu tần số lấy mẫu là fs = 16 kHz thì điều gì sẽ xảy ra?
A. Tín hiệu đầu ra khôi phục được hoàn toàn.
B. Đầu ra không thu được gì cả.
34


![ce-lec trang 45](../assets/ce-lec/p0045.webp)


## Trang 46
<a id="p46"></a>

CHƯƠNG 2. TÍN HIỆU
C. Không thể khôi phục được tín hiệu gốc.
D. Xảy ra hiện tượng chồng phổ.
Câu 2.10. Xác định và tính năng lượng/công suất của tín hiệu sau: x(t) = Ae^(−at), A >
0, a > 0, t > 0.
A. A^2
a
B. A^2
2a
C. Là tín hiệu năng lượng D. Là tín hiệu công suất
Câu 2.11. Cho tín hiệu x(t) = rect(t) =
⎧
⎨
⎩
1, −
1
2
≤ t ≤
1
2
,
0, ngược lại.
Phổ biên độ |X(f)| của tín hiệu x(t) là:
A. |X(f)| =
sin(πf)
πf
.
B. |X(f)| =
⎧
⎨
⎩
sin(πf)
πf
, f ̸= 0,
1, f = 0.
C. |X(f)| =
⎧
⎪
⎨
⎪
⎩
sin(πf)
πf
, f ̸= 0,
1, f = 0.
D. |X(f)| = 1.
Câu 2.12. Trong các tín hiệu sau đây, những tín hiệu nào là tín hiệu năng lượng?
A. x1(t) = sin(2πt) B. x2(t) = sin(2πt)e−|t| C. x3(t) = e^(−t)2 D. x4(t) = te−|t|
Câu 2.13. Cho tín hiệu rời rạc ngẫu nhiên x[n] được xác định bởi x[n] =
⎧
⎨
⎩
x[n − 1] + 1, ∀n ≥ 1,
0, ∀n < 0,
trong đó x[0] ∼ N(0, 1). Kỳ vọng của tín hiệu x[n] là
A. E{x[n]} = n, ∀n ≥ 1.
B. E{x[n]} = 0, ∀n ≥ 1.
C. E{x[n]} = n − 1, ∀n ≥ 1.
D. E{x[n]} = 1, ∀n ≥ 1.
Câu 2.14. Cho tín hiệu năng lượng x(t) có năng lượng là E. Năng lượng của tín hiệu y(t) = x(2t − 3) là
A. E B. E
2
C. E
4
D. 2E
Câu 2.15. Cho hai tín hiệu năng lượng x(t) và y(t) thỏa mãn x(t), y(t) > 0, ∀t ∈ R.
Trong các tín hiệu sau đây, những tín hiệu nào là tín hiệu năng lượng?
A. x(t) + y(t) B. 2x(t) + 3y(t)e−2|t| C. x(t) sin(2πt) D. 3x(t) + 1
35


![ce-lec trang 46](../assets/ce-lec/p0046.webp)


## Trang 47
<a id="p47"></a>

CHƯƠNG 2. TÍN HIỆU
Câu 2.16. Trong các phát biểu sau đây, những phát biểu nào là chính xác?
A. Tín hiệu tuần hoàn là tín hiệu công suất.
B. Tín hiệu tuần hoàn là tín hiệu năng lượng.
C. Nếu x(t) là một tín hiệu công suất thì x(2t) cũng là một tín hiệu công suất.
D. Tồn tại tín hiệu năng lượng x(t) thỏa mãn lim t→+∞ x(t) = L > 0.
Câu 2.17. Cho tín hiệu x(t) = 3 cos(2πt) + 4 sin(3πt) − cos 4πt + π
6
. Tần số lấy
mẫu tối thiểu cần thiết theo định lý Nyquist là bao nhiêu?
A. 1 B. 1.5 C. 4 D. 2
Câu 2.18. Trong các tín hiệu sau đây, những tín hiệu nào là tín hiệu tuần hoàn?
A. x(t) = 2 cos(2t) + 3 sin(2t), ∀t ∈ R.
B. x[n] = 2 cos(2n) − sin(2n), ∀n ∈ Z.
C. x(t) = cos2(2πt), ∀t ∈ R.
D. x[n] = cos3
nπ
2
+
π
3
, ∀n ∈ Z.
Câu 2.19. Giả sử ta muốn lưu trữ một tín hiệu liên tục x(t) trên máy tính. Ta thực hiện quá trình lấy mẫu với chu kỳ lấy mẫu Ts > 0, thu được dãy x[n] = x(nTs), n ∈ Z.
Trong các phát biểu dưới đây, những phát biểu nào là chính xác?
A. Nếu x(t) là một tín hiệu tuần hoàn thì x[n] cũng là một tín hiệu tuần hoàn.
B. Nếu tần số lớn nhất trong phổ của x(t) là fmax thì tần số lấy mẫu nhỏ nhất để tránh hiện tượng nhiễu lấy mẫu (aliasing) là 2fmax
.
C. Nếu x(t) là một tín hiệu năng lượng thì x[n] cũng là một tín hiệu năng lượng.
D. Nếu x[n] là một tín hiệu tuần hoàn thì x(t) cũng là một tín hiệu tuần hoàn.
Câu 2.20. Cho tín hiệu rời rạc ngẫu nhiên x[n] được xác định bởi x[n] =
⎧
⎪
⎨
⎪
⎩
x[n − 1] + x[n − 2]
2
, ∀n ≥ 2,
0, ∀n < 0,
trong đó x[0], x[1] là hai biến ngẫu nhiên độc lập, có phân phối chuẩn tắc (x[0], x[1]) ∼
N(0, 1).
Trong các phát biểu sau đây, những phát biểu nào là chính xác?
36


![ce-lec trang 47](../assets/ce-lec/p0047.webp)


## Trang 48
<a id="p48"></a>

CHƯƠNG 2. TÍN HIỆU
A. Với mọi n ≥ 0, ta có E{x[n]} = 0.
B. Với mọi n ≥ 0, ta có x[n] ∼ N(0; 1).
C. Với mọi n ≥ 0, ta có V {x[n]} = 1.
D. Với mọi n ≥ 2, ta có x[n] độc lập với x[n − 1].
37


![ce-lec trang 48](../assets/ce-lec/p0048.webp)


## Trang 49
<a id="p49"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
3.1 Các khái niệm cơ bản về các hệ thống truyền thông số . . . . 38
3.2 Một số đại lượng đặc trưng các hệ thống truyền thông kỹ thuât số . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40
3.3 Chuỗi dữ liệu nhị phân . . . . . . . . . . . . . . . . . . . . . 42
3.4 Chùm tín hiệu . . . . . . . . . . . . . . . . . . . . . . . . . . 45
3.5 Không gian Hamming . . . . . . . . . . . . . . . . . . . . . . 46
3.6 Gán nhãn nhị phân . . . . . . . . . . . . . . . . . . . . . . . 47
3.7 Dạng sóng truyền . . . . . . . . . . . . . . . . . . . . . . . . . 48
3.8 Một số dạng sóng truyền trong thực tế . . . . . . . . . . . . . 49
3.9 Tổng kết chương . . . . . . . . . . . . . . . . . . . . . . . . . 53
3.10 Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 53
Chương 2 đã trình bày các khái niệm nền tảng về tín hiệu, phổ, lấy mẫu và lượng tử hóa trong quá trình chuyển đổi tín hiệu tương tự sang tín hiệu số. Trên cơ sở đó, chương này đi sâu vào các hệ thống truyền thông kỹ thuật số, nơi dữ liệu được mã hóa, điều chế và truyền qua các kênh vật lý dưới dạng tín hiệu số. Nội dung chương sẽ tập trung vào mô hình tổng quát của hệ thống truyền thông số, vai trò của chuỗi nhị phân, kênh truyền có dây và không dây, chùm tín hiệu, không gian Hamming, quá trình gán nhãn nhị phân, và cách xây dựng dạng sóng truyền. Những kiến thức này là nền tảng quan trọng để hiểu các kỹ thuật xử lý tín hiệu số và thiết kế hệ thống truyền thông hiệu quả trong các ứng dụng hiện đại.
3.1 Các khái niệm cơ bản về các hệ thống truyền thông số
Hệ thống truyền thông số là một phương pháp truyền tải thông tin trong đó tín hiệu được mã hóa và điều chế thành tín hiệu số để dễ dàng truyền qua kênh truyền thông [PS01]. Các kỹ thuật số giúp tăng cường khả năng chống nhiễu, bảo mật thông tin và tối ưu hóa hiệu quả truyền tải. Với sự phát triển nhanh chóng của các công nghệ số, hệ thống truyền thông số đã trở thành nền tảng cho hầu hết các ứng dụng hiện đại. Một số hệ thống truyền thông số tiêu biểu như các thế hệ mạng truyền thông (generation) 2G/3G/4G/5G, hệ thống thông tin vệ tinh, hệ thống thông tin quang, bộ điều giải (modem-modulator-demodulator).
Trong các hệ thống truyền thông kỹ thuật số, các chuỗi dữ liệu nhị phân là cơ sở để biểu diễn, lưu trữ và truyền tải thông tin. Hệ nhị phân {0, 1} cấu tạo thành các chuỗi dữ liệu nhị phân. Hệ thống truyền thông kỹ thuật số sử dụng các ký hiệu nhị phân (bit) để biểu diễn thông tin, trong đó mỗi bit có thể có một trong hai trạng thái:
38


## Trang 50
<a id="p50"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
0 hoặc 1. Chuỗi dữ liệu nhị phân là một dãy các ký hiệu được tạo thành từ hai trạng thái cơ bản này. Mỗi phần tử trong chuỗi này được gọi là một bit (binary digit). Ví dụ về chuỗi dữ liệu nhị phân: u = (010101); u = (1100110011); u = (001010111010).
Dữ liệu truyền đi có thể là tương tự hoặc số.
Một thành phần quan trọng trong hệ thống truyền thông số là kênh truyền
(channel). Về mặt vật lý, kênh truyền có thể là không dây hoặc có dây [TV05].
Kênh có dây (wired channel) sử dụng các vật chất dẫn để truyền dữ liệu, như dây cáp đồng, cáp quang, và các loại cáp khác. Một số đặc điểm của kênh có dây:
- Độ tin cậy cao: Các kênh có dây thường ít bị nhiễu hơn so với kênh không dây, do đó cung cấp độ tin cậy cao hơn.
- Băng thông lớn: Kênh có dây, đặc biệt là cáp quang, có khả năng truyền tải dữ liệu với băng thông rất lớn.
- Khoảng cách truyền: Khoảng cách truyền của kênh có dây có thể hạn chế bởi độ suy hao của tín hiệu trong cáp. Tuy nhiên, cáp quang có thể truyền dữ liệu qua khoảng cách rất xa với ít suy hao.
- Bảo mật: Kênh có dây thường an toàn vì chúng khó bị đánh cắp hoặc nghe trộm tín hiệu.
Kênh không dây (wireless channel) sử dụng sóng vô tuyến, sóng vi ba, sóng hồng ngoại, và các dạng sóng điện từ khác để truyền dữ liệu. Một số đặc điểm của kênh không dây bao gồm:
- Linh hoạt: Kênh không dây không yêu cầu kết nối vật lý, do đó dễ dàng triển khai và di chuyển.
- Phạm vi rộng: Sóng vô tuyến có thể truyền dữ liệu qua khoảng cách rộng mà không cần dây cáp.
- Nhiễu và suy hao: Kênh không dây dễ bị nhiễu từ các nguồn sóng khác và các yếu tố môi trường như thời tiết, vật cản.
- Bảo mật: Dữ liệu truyền qua kênh không dây dễ bị nghe trộm hơn, do đó yêu cầu các biện pháp bảo mật mạnh mẽ hơn như mã hóa.
Nếu thông tin tương tự (analog) như giọng nói và video được truyền đi, hệ thống cần tiến hành lấy mẫu và lượng tử hóa để tạo chuỗi nhị phân. Quá trình lấy mẫu
(sampling) nhằm chuyển tín hiệu liên tục theo thời gian thành tín hiệu rời rạc bằng cách lấy giá trị tín hiệu tại các thời điểm cách đều nhau. Lượng tử hóa (quantization) có vai trò chuyển các giá trị biên độ liên tục của tín hiệu lấy mẫu thành các giá trị rời rạc. Sau khi có dữ liệu số, hệ thống có thể tạo chuỗi dữ liệu nhị phân. Những
39


## Trang 51
<a id="p51"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ chuỗi bit này có thể được truyền qua các hệ thống truyền thông kỹ thuật số, cho dù là qua các kênh truyền có dây hay không dây. Hình 3.1 mô tả quá trình chuyển đổi tín hiệu tương tự thành tín hiệu số thông qua lấy mẫu và lượng tử hóa.
Hình 3.1: Minh họa quá trình lấy mẫu và lượng tử hóa
3.2 Một số đại lượng đặc trưng các hệ thống truyền thông kỹ thuât số
Tốc độ truyền dòng bit (bit-rate): Các chuỗi dữ liệu nhị phân được đặc trưng bởi tốc độ bit (bit rate). Cụ thể, tốc độ bit là số bit được truyền qua một kết nối mạng hoặc một kênh truyền dẫn trong một giây. Đơn vị đo thường được sử dụng cho tốc độ truyền dòng bit là bits per second (bps) hoặc các đơn vị lớn hơn như kilobits per second (kbps), megabits per second (Mbps), gigabits per second (Gbps), và terabits per second (Tbps). Tốc độ bit quyết định tốc độ mà dữ liệu có thể được truyền đi hoặc nhận được qua mạng hoặc các thiết bị kết nối. Đây là một khái niệm quan trọng để đánh giá hiệu suất và khả năng của các hệ thống truyền thông và mạng.
Băng thông (bandwidth): Các chuỗi dữ liệu nhị phân muốn được truyền qua một kênh có dây hay không dây thì đều phải được chuyển sang một dạng sóng s(t).
Dạng sóng s(t) được đặc trưng bởi phổ mật độ công suất của nó Gs(f) thông qua phép biến đổi Fourier. Từ đó, băng thông (B[ Hz]) là khoảng tần số chứa "phần có ý nghĩa quan trọng" của Gs(f). Một khái niệm quan trọng khác là băng tần
(frequency band). Băng tần là một khoảng trong miền tần số, xác định bởi tần số thấp và tần số cao. Thuật ngữ này có thể đề cập đến tần số vô tuyến hoặc phổ. Dải tần số của một hệ thống là phạm vi mà nó cung cấp hiệu suất tốt nhất, chẳng hạn như mức tín hiệu hữu ích với độ méo chấp nhận được.
Công suất: Công suất tín hiệu nhận được ký hiệu là S [W] hoặc [dBm] và nó phụ thuộc vào công suất truyền tín hiệu. Một đặc trưng của hệ thống bởi tỷ số công suất tín hiệu trên nhiễu (SNR-signal-to-noise ratio) tại phía bộ thu. SNR là tỷ lệ giữa công suất tín hiệu (signal power) và công suất nhiễu (noise power) trong một kênh truyền hoặc môi trường. SNR được đo bằng đơn vị decibel (dB) và là một chỉ số quan trọng cho chất lượng của tín hiệu nhận được. Nếu SNR cao, tức là tín hiệu
40


![ce-lec trang 51](../assets/ce-lec/p0051.webp)


## Trang 52
<a id="p52"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ càng mạnh hơn so với nhiễu, thì tín hiệu nhận được sẽ được cải thiện.
Xác suất lỗi: Từ chuỗi dữ liệu nhị phân uT = (uT [i]), ∀i, thông qua xử lý tín hiệu ở phía phát ta thu được dạng sóng truyền s(t). Do tính ngẫu nhiên và suy hao của môi trường truyền dẫn (kênh thực tế không lý tưởng), dạng sóng nhận r(t) nhìn chung sẽ khác dạng sóng truyền s(t), cụ thể r(t) ̸= s(t). Từ tín hiệu nhận r(t), phía thu sẽ giải mã ra chuỗi dữ liệu nhị phân uR = (uR[i]). Xác suất lỗi bít được định nghĩa là Pr(uR[i] ̸= uT [i]). Trong hệ thống thực tế, thuật ngữ BER là viết tắt của
"bit error rate" (tỷ lệ lỗi bit) đo lường tỷ lệ bit bị sai trong một dãy bit được truyền qua một kênh truyền dẫn hoặc môi trường truyền thông. Trong hệ thống truyền thông số, bit có thể xảy ra do nhiễu, suy giảm tín hiệu, hoặc các vấn đề khác gây ra trong quá trình truyền dẫn. BER thường được đo bằng số lượng bit bị sai so với tổng số bit được truyền và thường được biểu diễn dưới dạng phần trăm hoặc dưới dạng số thập phân như 1x10^(−6) (1 lỗi bit trên 1 triệu bit truyền).
Độ phức tạp (complexity): Độ phức tạp của hệ thống truyền thông là mức độ phức tạp trong việc thiết kế, triển khai và vận hành hệ thống, chịu ảnh hưởng bởi nhiều yếu tố. Trước hết, kiến trúc hệ thống càng nhiều thành phần như máy phát, máy thu, bộ mã hóa, giải mã, điều chế thì càng phức tạp. Thêm vào đó, các kỹ thuật xử lý tín hiệu như mã hóa, điều chế, lọc, đồng bộ hóa và sửa lỗi cũng góp phần làm tăng độ phức tạp nếu sử dụng các thuật toán tiên tiến. Môi trường truyền dẫn cũng là yếu tố quan trọng, hệ thống truyền trong môi trường không dây, nhiều nhiễu hoặc đa đường sẽ đòi hỏi kỹ thuật cao hơn như MIMO, OFDM. Ngoài ra, yêu cầu về tốc độ truyền cao, băng thông lớn và độ tin cậy, bảo mật cao cũng làm tăng nhu cầu xử lý, dẫn đến hệ thống trở nên phức tạp hơn. Nói chung, hệ thống càng hiện đại và hiệu suất cao thì thường đi kèm với độ phức tạp lớn hơn.
Độ trễ: Độ trễ của hệ thống truyền thông là khoảng thời gian từ khi dữ liệu được xử lý ở bên phát cho đến khi được khôi phục hoàn chỉnh ở bên thu. Quá trình này bao gồm nhiều giai đoạn khác nhau. Trước tiên, dữ liệu phải trải qua quá trình xử lý, mã hóa và điều chế tại phía phát, gây ra một độ trễ nhất định. Tiếp theo, nếu có hàng đợi trong hệ thống, dữ liệu có thể phải chờ đợi trước khi được truyền đi. Khi dữ liệu bắt đầu được truyền, nó mất một khoảng thời gian để được đưa đầy đủ vào kênh truyền - gọi là độ trễ truyền. Sau đó, tín hiệu cần thời gian để lan truyền qua kênh vật lý đến đầu thu, phụ thuộc vào khoảng cách và đặc điểm môi trường truyền
- được gọi là độ trễ lan truyền. Cuối cùng, tại bên thu, tín hiệu sẽ được giải điều chế, giải mã và khôi phục lại dữ liệu gốc, cũng tạo ra một phần độ trễ. Tổng hợp tất cả các thành phần này tạo nên độ trễ toàn bộ của hệ thống, ảnh hưởng trực tiếp đến hiệu năng và khả năng đáp ứng trong các ứng dụng như truyền thông.
Ví dụ 3.1. Xây dựng một hệ thống truyền thông kỹ thuật số với các điều kiện:
41


## Trang 53
<a id="p53"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
Dữ liệu có tốc độ bit Rb = 34Mbps; trên vùng tần số có độ rộng băng thông B =
20 [MHz] và tần số trung tâm fc = 18GHz; đảm bảo tối thiểu BER = 10^(−7) trong điều kiện công suất tín hiệu nhận S = −40 [dBm]; với độ trễ tối đa D = 500 [ms] và tối thiểu độ phức tạp.
3.3 Chuỗi dữ liệu nhị phân
Xem xét hệ nhị phân được cấu thành từ Z2 = {0, 1}. Một chuỗi dữ liệu nhị phân uT được định nghĩa như sau: uT = (uT [0], uT [1], . . . , uT [i], . . .) , i ∈ N, uT [i] ∈ Z2.
Ví dụ 3.2. Chuỗi dữ liệu nhị phân uT = (1101001 . . .).
Xem xét chuỗi dữ liệu nhị phân uT = (uT [0], uT [1], . . . , uT [i], . . .) có tốc độ bit
Rb
[bps]. Các bit dữ liệu trong chuỗi nhị phân uT
, mỗi bit được đánh chỉ số i. Điều
này chỉ ra rằng chuỗi nhị phân uT
bao gồm các bit dữ liệu được sắp xếp theo thứ tự từ uT [0] đến uT [n], với n là số lượng bit trong chuỗi. Mỗi bit uT [i] sẽ tồn tại trong khoảng Tb = 1/Rb giây thỏa mãn điều kiện iTb
≤ t < (i + 1)Tb
(3.1)
Tốc độ bit Rb
còn được xem như tần số của xung đồng hồ sử dụng để truyền chuỗi dữ liệu nhị phân uT
. Tần số Rb
xác định tần suất truyền dữ liệu qua mạng hoặc kênh truyền. Việc đồng bộ hóa giữa tần số này giữa các thiết bị truyền nhận đóng vai trò rất quan trọng để đảm bảo dữ liệu được truyền đi và nhận về chính xác.
Ví dụ 3.3. Nếu tốc độ bit là Rb = 1000 [bps] (1000 bit mỗi giây), thì mỗi bit sẽ tồn tại trong khoảng thời gian Tb = 1
1000
giây, tức là 1 ms. Tóm lại, thời gian tồn tại của mỗi bit trong quá trình truyền dữ liệu tỉ lệ nghịch với tốc độ truyền bit rate Rb
.
Ví dụ 3.4. Xem xét chuỗi dữ liệu nhị phân uT = (1101001 . . .), giản đồ thời gian được minh họa như trong Hình 3.2.
Hình 3.2: Ví dụ chuỗi dữ liệu nhị phân
42


![ce-lec trang 53](../assets/ce-lec/p0053.webp)


## Trang 54
<a id="p54"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
Chuỗi dữ liệu nhị phân ngẫu nhiên lý tưởng: Xem xét uT = (uT [0], uT [1], . . . , uT [i], . . .) thỏa mãn các điều kiện sau
- Các bit của nó độc lập thống kê với nhau, nghĩa là
Pr(uT [i] | uT [j]) = Pr(uT [i]). (3.2)
Điều này chỉ ra rằng các bit trong chuỗi nhị phân uT không ảnh hưởng lẫn nhau. Xác suất xuất hiện của một bit tại vị trí i không phụ thuộc vào giá trị của bất kỳ bit nào khác tại vị trí j với điều kiện i ̸= j. Nói cách khác, mỗi bit được tạo ra một cách độc lập.
- Xác suất xuất hiện của bit 0 và bit 1 là tương đồng, nghĩa là Pr(uT [i] = 0) =
Pr(uT [i] = 1), ∀i. Điều này chỉ ra rằng xác suất để một bit bất kỳ trong chuỗi nhị phân uT là 0 bằng với xác suất để bit đó là 1. Nói cách khác, mỗi bit có xác suất bằng nhau để là 0 hoặc 1, tức là xác suất này là 0.5 cho mỗi giá trị.
Đây là đặc điểm của một chuỗi dữ liệu nhị phân ngẫu nhiên và cân bằng, trong đó không có sự ưu tiên cho bit nào cụ thể.
Chuỗi nhị phân ngẫu nhiên lý tưởng là một đối tượng toán học quan trọng trong các lĩnh vực như lý thuyết thông tin, xử lý tín hiệu, mật mã học và khoa học máy tính. Các bit nhị phân (0 và 1) phân bố sao cho các tính chất thống kê và phổ tần của nó tương đương với một quá trình ngẫu nhiên thực sự, tức là không thể dự đoán và không chứa bất kỳ quy luật định hình nào. Về mặt xác suất, một chuỗi nhị phân ngẫu nhiên lý tưởng có tỷ lệ xuất hiện của các bit 0 và 1 xấp xỉ bằng nhau khi độ dài chuỗi tiến tới vô hạn, đồng thời hàm tự tương quan của chuỗi bằng không tại mọi độ trễ khác không, cho thấy tính độc lập thống kê giữa các phần tử trong chuỗi.
Trong miền tần số, phổ năng lượng của chuỗi phân bố đều trên toàn dải.
Ví dụ 3.5. Xem xét chuỗi dữ liệu nhị phân uT và dạng sóng truyền s(t) của chuỗi này theo mã NRZ lường cực (sẽ học về sau)
Ví dụ 3.6. Xem xét chuỗi nhị phân uT = (1101001 . . .) và xung hình chữ nhật PTb
(t)
được định nghĩa như sau
PTb
(t) =
⎧
⎨
⎩
1, nếu 0 < t ≤ Tb,
0, trường hợp khác.
(3.3)
Thực hiện phép gán uT [i] = 1 cho sóng +V PTb
(t) và uT [i] = 0 cho sóng −V PTb
(t).
Dạng sóng truyền s(t) được biểu diễn như trong Hình 3.4.
43


![ce-lec trang 54](../assets/ce-lec/p0054.webp)


## Trang 55
<a id="p55"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
Biểu diễn NRZ lưỡng cực
bit ‘1’ ⟶ tín hiệu +V
bit ‘0’ ⟶ tín hiệu -V
U =(1101001...)
t
U t
1 1 1
0 0 1
0
t
T
b
2T
b
3T
b
4T
b
5T
b
6T
b
7T
b
S(t)
+V
-V
T
b
2T
b
3T
b
4T
b
5T
b
6T
b
7T
b t
Hình 3.3: Ví dụ biểu diễn NRZ lưỡng cực
U =(1101001...)
t
Hình chữ nhật trong
khoảng thời gianTb
T
b t
0
1
P (t)
Tb
Hai tín hiệu tồn tại
U (i)=1 ⟶ +VP (t-iT )
T Tb b
S(t)
+V
-V
T
b
2T
b
3T
b
4T
b
5T
b
6T
b
7T
b
U (i)=0 ⟶ -VP (t-iT )
T Tb b
t
Hình 3.4: Ví dụ biểu diễn các dạng sóng truyền
44


![ce-lec trang 55](../assets/ce-lec/p0055.webp)


## Trang 56
<a id="p56"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
3.4 Chùm tín hiệu
Dữ liệu nhị phân sẽ được bên phát ánh xạ sang tín hiệu trước khi truyền đi xa.
Một chùm tín hiệu M được định nghĩa là tập hợp các tín hiệu
M = {s1(t), . . . , si(t), . . . , sm(t)}, (3.4) trong đó số phần tử của chùm tín hiệu M là m tín hiệu, được đánh số từ s1(t) đến sm(t). Chú ý, để tối ưu hóa hệ thống thường chọn m = 2^k với k là số bit được truyền đồng thời. Chẳng hạn, nếu muốn truyền 3 bit đồng thời k = 3, thì số lượng tín hiệu m = 2^3 = 8. Giả thiết rằng tất cả các tín hiệu si(t) đều có miền thời gian hữu hạn, tức là chúng chỉ tồn tại trong một khoảng thời gian nhất định
0 ≤ t < T = kTb
⇔ 0 ≤ t < kTb. (3.5)
Điều này có nghĩa là mỗi tín hiệu si(t) chỉ tồn tại trong khoảng thời gian từ 0 đến
T, và khoảng thời gian này bằng k lần khoảng thời gian bit Tb
. Ý nghĩa cụ thể:
- Miền thời gian hữu hạn: Tất cả các tín hiệu trong chùm M chỉ tồn tại trong khoảng thời gian hữu hạn từ 0 đến T và không thể kéo dài vô hạn.
- T = kTb
: Khoảng thời gian T của tín hiệu gấp k lần khoảng thời gian của một bit Tb
. Điều này chỉ ra rằng thời gian tồn tại của mỗi tín hiệu trong chùm M là k lần thời gian cần thiết để truyền một bit đơn lẻ.
Ví dụ 3.7. Nếu k = 5 và khoảng thời gian bit Tb là 1 ms, thì khoảng thời gian T mà mỗi tín hiệu si(t) tồn tại sẽ là T = kTb = 5 [ms].
Ví dụ 3.8. Một chùm tín hiệu M = {s1(t), s2(t)} với m = 2 gồm 2 tín hiệu s1(t) và s2(t) được định nghĩa như sau
M = {s1(t) = +V PT (t), s2(t) = −V PT (t)} , (3.6) với T là khoảng thời gian xung chữ nhật PT (t) có giá trị bằng 1 và V là mức điện áp. Tương tự, một chùm tín hiệu M = {s1(t), s2(t), s3(t), s4(t)} với m = 4 được định nghĩa như sau
M = {s1(t) = V PT (t) cos (2πf0t) , s2(t) = V PT (t) sin (2πf0t) , s3(t) = −V PT (t) cos (2πf0t) , s4(t) = −V PT (t) sin (2πf0t)} ,
(3.7)
với f0
là tần số giao động của xung điều hòa.
45


![ce-lec trang 56](../assets/ce-lec/p0056.webp)


## Trang 57
<a id="p57"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
3.5 Không gian Hamming
Không gian Hamming là một khái niệm trong lý thuyết mã hóa và khoa học máy tính, thường được sử dụng để mô tả cấu trúc của các dãy bit (hoặc chuỗi ký tự cố định độ dài). Cụ thể, không gian Hamming của véc tơ nhị phân k bit là tập hợp tất cả các chuỗi nhị phân có độ dài k. Mỗi chuỗi nhị phân có thể được coi như một vector trong không gian vector, với mỗi phần tử của vector là một bit (0 hoặc 1).
Xét véc-tơ nhị phân v gồm k bit nhị phân v = (u0, . . . , ui, . . . uk−1) , ui ∈ Z2
,
không gian Hamming Hk
được định nghĩa như sau
Hk = {(u0, . . . , ui, . . . , uk−1) |∀ui ∈ Z2} , (3.8) bao gồm |Hk
| = 2^k véc-tơ nhị phân có chiều dài k.
Ví dụ 3.9. Không gian Hamming của các véc-tơ có chiều dài 1, 2, và 3 bit nhị phân được định nghĩa như sau
H1 = {(0), (1)}, (3.9)
H2 = {(00), (01), (10), (11)}, (3.10)
H3 = {(000), (001), (010), (011), (100), (101), (110), (111)}. (3.11)
Chúng ta quan sát thấy H1
có 2 véc-tơ 1 bit, H2
có 4 véc-tơ 2 bit, và H3
có 8 véc-tơ
3 bit.
10 11
00 01
Hình 3.5: Không gian Hamming H2
000 001
010 011
110 111
100 101
Hình 3.6: Không gian Hamming H3
Trong các hệ thống truyền thông, không gian Hamming giúp trong việc thiết kế các mã hiệu quả để đảm bảo dữ liệu được truyền đi một cách chính xác. Hình 3.5 và 3.6 mô tả không gian Hamming H2 và H3
.
Một khái niệm quan trọng trong chuỗi nhị phân là khoảng cách Hamming.
Khoảng cách Hamming giữa hai chuỗi nhị phân có cùng độ dài là số vị trí mà tại đó hai chuỗi khác nhau. Về mặt toán học, hai chuỗi nhị phân x = (x1, x2, . . . , xn)
46


![ce-lec trang 57](../assets/ce-lec/p0057.webp)


## Trang 58
<a id="p58"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ và y = (y1, y2, . . . , yn) có khoảng cách Hamming được tính như sau dH(x, y) =
n
i=1
|xi − yi|. (3.12)
Ví dụ 3.10. Không gian Hamming 3-bit được định nghĩa như trong (3.11) và Hình
3.6. Khoảng cách giữa các véc-tơ (000) và (111) là 3; giữa (101) và (111) là 1.
Trong lý thuyết mã hóa, khoảng cách Hamming được sử dụng để xác định khả năng phát hiện và sửa lỗi của các mã. Một mã có khoảng cách Hamming lớn có thể phát hiện và sửa được nhiều lỗi hơn. Ngoài ra, khoảng cách Hamming cũng được sử dụng trong các ứng dụng đo độ tương đồng giữa các chuỗi nhị phân.
3.6 Gán nhãn nhị phân
Xem xét chùm tín hiệu M với số tín hiệu là m = 2^k. Gán nhãn nhị phân e(·) là một quá trình ánh xạ 1-1 (bejective-song ánh) được định nghĩa như sau e : Hk
↔ M
v ∈ Hk
↔ s(t) = e(v) ∈ M.
(3.13)
Ví dụ 3.11. Xem xét chùm dữ liệu M = {s1(t) = +V PT (t), s2(t) = −V PT (t)} có m = 2 và k = log2 m = 1. Do đó, không gian Hamming H1 = {(0), (1)} được biểu diễn như Hình 3.7. Quá trình gán nhãn nhị phân được định nghĩa như sau e : H1 ↔ M v1 = (0) ↔ s1(t) v2 = (1) ↔ s2(t)
(3.14)
1 0
Hình 3.7: Không gian Hamming H1
01
00
10
11
Hình 3.8: Không gian Hamming H2
47


![ce-lec trang 58](../assets/ce-lec/p0058.webp)


## Trang 59
<a id="p59"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
Ví dụ 3.12. Xem xét chùm tín hiệu có m = 4 và k = log2 m = 2 như sau
M = {s1(t) = V PT (t) cos (2πf0t) , s2(t) = V PT (t) sin (2πf0t) , s3(t) = −V PT (t) cos (2πf0t) , s4(t) = −V PT (t) sin (2πf0t)} .
(3.15)
Không gian Hamming H2
như định nghĩa trong (3.10) và Hình 3.8 với quá trình gán nhãn nhị phân được định nghĩa như sau e : H2 ↔ M v1 = (00) ↔ s1(t) v2 = (01) ↔ s2(t) v3 = (10) ↔ s3(t) v4 = (11) ↔ s4(t)
(3.16)
3.7 Dạng sóng truyền
Giả thiết hệ thống bao gồm chuỗi nhị phân uT
, chùm tín hiệu M, và quá trình
gán nhãn nhị phân e(·). Nhiệm vụ bây giờ là xây dựng dạng sóng truyền s(t). Lưu ý rằng M có 2^k phần tử. Quá trình gián nhãn nhị phân bắt đầu với việc chia uT thành các véc-tơ k-bit như sau vT [0] = (uT [0], uT [1], . . . , uT [k − 1]) , (3.17) vT [1] = (uT [k], uT [k + 1], . . . , uT [2k − 1]) , (3.18)
. . . , (3.19)
vT [n] = (uT [nk], uT [nk + 1], . . . , uT [(n + 1)k − 1]) , (3.20) với n ∈ N. Do mỗi bit tồn tại trong Tb giây, mỗi vector k-bit tồn tại trong T = kTb giây như sau uT = (vT [0]
T
, vT [1]
T
, . . . , vT [n]
T
, . . .). (3.21)
Lưu ý rằng mỗi tín hiệu si(t) ∈ M tồn tại trong T giây với 0 ≤ t < T = kTb
.
Quá trình gán nhãn nhị phân e : Hk
↔ M sẽ tạo ra dạng sóng truyền (transmitted waveform) như minh họa trong Hình 3.9.
Ví dụ 3.13. Cho chuỗi dữ liệu nhị phân uT = (0110011 . . .) với tốc độ bit Rb =
1 [Mbps] (chu kỳ bit T = Tb = 1 [µs]). Nếu chùm tín hiệu M = {s1(t) =
−V PT (t), s2(t) = +V PT (t)}, thì dạng sóng truyền minh họa như Hình 3.10.
48


![ce-lec trang 59](../assets/ce-lec/p0059.webp)


## Trang 60
<a id="p60"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
Hình 3.9: Quá trình tạo dạng sóng truyền từ gán nhãn nhị phân
Hình 3.10: Dạng sóng truyền sử dụng chùm tín hiệu trong ví dụ.
3.8 Một số dạng sóng truyền trong thực tế
Dạng sóng NRZ (non return to zero) lưỡng cực: Chùm tín hiệu M = {s1(t) =
+V PT (t), s2(t) = −V PT (t)} với s1(t) và s2(t) được minh họa như Hình 3.11. Ta có m = 2, k = log2(m) = 1, và T = Tb
.
Hình 3.11: Các tín hiệu của NRZ lưỡng cực
Dạng sóng NRZ đơn cực: Chùm tín hiệu M = {s1(t) = +V PT (t), s2(t) = 0} với s1(t) và s2(t) được minh họa như Hình 3.12. Ta có m = 2, k = 1, và T = Tb
.
Hình 3.12: Các tín hiệu của NRZ đơn cực
49


![ce-lec trang 60](../assets/ce-lec/p0060.webp)


## Trang 61
<a id="p61"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
Dạng sóng RZ lưỡng cực: Chùm tín hiệu M = {s1(t) = +V PT/2
(t), s2(t) =
−V PT/2
(t)} với s1(t) và s2(t) như Hình 3.13. Ta có m = 2, k = 1, và T = Tb
.
Hình 3.13: Các tín hiệu của RZ lưỡng cực
Dạng sóng RZ đơn cực: Chùm tín hiệu M = {s1(t) = +V PT/2
(t), s2(t) = 0} với
s1(t) và s2(t) như Hình 3.14. Ta có m = 2, k = 1, và T = Tb
.
Hình 3.14: Các tín hiệu của RZ đơn cực
Điều chế biên độ xung, m-PAM (pulse amplitude modulation): Xem xét 4-PAM với chùm tín hiệu M = {s1(t) = +3V PT (t), s2(t) = +V PT (t), s3(t) = −V PT (t), s4(t) =
−3V PT (t)} có các tín hiệu minh họa như Hình 3.15. Ta có m = 4, k = 2, và T = 2Tb
.
Hình 3.15: Các tín hiệu của 4-PAM
Điều chế dịch biên độ, m-ASK (amplitude shift keying): Xem xét 4-ASK với
50


![ce-lec trang 61](../assets/ce-lec/p0061.webp)


## Trang 62
<a id="p62"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ chùm tín hiệu M = {s1(t) = +3V PT (t) sin(2πf0t), s2(t) = +V PT (t) sin(2πf0t), s3(t) =
−V PT (t) sin(2πf0t), s4(t) = −3V PT (t) sin(2πf0t)}, các tín hiệu minh họa trong
Hình 3.16. Ta có m = 4, k = 2, và T = 2Tb
.
Hình 3.16: Ví dụ biểu đồ 4-ASK
Điều chế dịch pha, m-PSK (phase shift keying): Xem xét 2-PSK với chùm tín hiệu M = {s1(t) = +V PT (t) cos(2πf0t), s2(t) = −V PT (t) cos(2πf0t)} == {s1(t) =
+V PT (t) cos(2πf0t), s2(t) = +V PT (t) cos(2πf0t − π)}, các tín hiệu minh họa như
Hình 3.17. Ta có, m = 2, k = 1, và T = Tb
. Một ví dụ khác là 4-PSK với chùm tín
Hình 3.17: Các tín hiệu của điều chế 2-PSK
51


![ce-lec trang 62](../assets/ce-lec/p0062.webp)


## Trang 63
<a id="p63"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ hiệu được định nghĩa như sau
M =
s1(t) = +V PT (t) cos (2πf0t) , s2(t) = +V PT (t) sin (2πf0t) , s3(t) = −V PT (t) cos (2πf0t) , s4(t) = −V PT (t) sin (2πf0t)
=
s1(t) = +V PT (t) cos (2πf0t) , s2(t) = +V PT (t) cos 2πf0t − π
2
,
s3(t) = +V PT (t) cos (2πf0t − π) , s4(t) = V PT (t) cos 2πf0t − 3π
2
,
(3.22)
với các tín hiệu được minh họa như trong Hình 3.18. Ta có m = 4, k = 2, và
T = 2Tb
.
Hình 3.18: Ví dụ biểu đồ 4-PSK, f0
= 2Rb
Điều chế dịch tần số, m-FSK (frequency shift keying): Xem xét 2-FSK với chùm tín hiệu M = {s1(t) = +V PT (t) cos (2πf1t) , s2(t) = +V PT (t) cos (2πf2t)}, các tín hiệu minh họa như trong Hình 3.19 với f1 = 2Rb và f2 = 3Rb
. Ta có m = 2, k = 1,
và T = Tb
.
Hình 3.19: Ví dụ biểu đồ 2-FSK
52


![ce-lec trang 63](../assets/ce-lec/p0063.webp)


## Trang 64
<a id="p64"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
3.9 Tổng kết chương
- Chuỗi dữ liệu nhị phân: Là tập hợp các bit {0, 1} được truyền với tốc độ
Rb
[bps], mỗi bit tồn tại trong khoảng thời gian Tb = 1/Rb
. Đây là dạng dữ
liệu cơ bản trong hệ thống truyền thông số.
- Chùm tín hiệu M: Là tập các tín hiệu si(t) dùng để biểu diễn dữ liệu. Thường có m = 2^k tín hiệu tương ứng với k bit dữ liệu, tồn tại trong khoảng thời gian
T = kTb
.
- Không gian Hamming Hk
: Là tập hợp tất cả các véc-tơ nhị phân độ dài k.
Mỗi véc-tơ đại diện cho một tổ hợp dữ liệu có thể xảy ra. Khái niệm khoảng cách Hamming được dùng để đánh giá mức độ khác nhau giữa các véc-tơ.
- Gán nhãn nhị phân: Là phép ánh xạ 1-1 giữa các véc-tơ trong Hk và các tín hiệu trong M. Đây là bước mã hóa để chuyển dữ liệu từ dạng số sang dạng tín hiệu truyền.
- Dạng sóng truyền: Được tạo ra bằng cách ghép nối các tín hiệu tương ứng với từng véc-tơ dữ liệu theo thứ tự thời gian. Đây là tín hiệu đầu ra thực tế được truyền qua kênh vật lý.
3.10 Bài tập
3.10.1 Bài tập tự luận
Bài tập 3.1. Cho dữ liệu uT = (10011100 . . .) với tốc độ bit Rb = 1 [Mbps] và chùm tín hiệu
M = {s1(t) = −3PT (t), s2(t) = −PT (t), s3(t) = PT (t), s4(t) = 3PT (t)} . (3.23)
Giải quyết các vấn đề sau
a) Định nghĩa không gian Hamming và thực hiện quá trình gán nhãn dữ liệu.
b) Xây dựng và vẽ dạng sóng truyền s(t).
Bài tập 3.2. Cho chuỗi bit nhị phân uT = (10011100 . . .) với tốc độ bit Rb =
1 [Mbps] và chùm tín hiệu
M = {s1(t) = V PT (t) cos (2πf0t) , s2(t) = V PT (t) sin (2πf0t) , s3(t) = −V PT (t) cos (2πf0t) , s4(t) = −V PT (t) sin (2πf0t)} ,
(3.24)
với f0 = 1 [MHz]. Giải quyết các vấn đề sau
a) Định nghĩa không gian Hammming và thực hiện quá trình gán nhãn dữ liệu.
b) Xây dựng và vẽ dạng sóng truyền s(t).
53


## Trang 65
<a id="p65"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
Bài tập 3.3. Cho chuỗi dữ liệu bit nhị phân uT = (10011100 . . .) với tốc độ bit
Rb = 1 [Mbps]. Giải quyết các vấn đề sau
a) Xây dựng và vẽ dạng sóng truyền s(t) sử dụng NRZ lưỡng cực.
b) Xây dựng và vẽ dạng sóng truyền s(t) sử dụng NRZ đơn cực.
c) Xây dựng và vẽ dạng sóng truyền s(t) sử dụng RZ lưỡng cực.
d) Xây dựng và vẽ dạng sóng truyền s(t) sử dụng RZ đơn cực.
Bài tập 3.4. Cho không gian Hamming H3
. Hãy:
a) Liệt kê toàn bộ các véc-tơ trong không gian H3
.
b) Tính khoảng cách Hamming giữa các cặp véc-tơ (000) và (111); (101) và (100);
(001) và (011).
c) Tìm số cặp véc-tơ trong H3
có khoảng cách Hamming bằng 1.
Bài tập 3.5. Một hệ thống truyền thông sử dụng sơ đồ điều chế với chùm tín hiệu gồm m = 8 tín hiệu. Hãy:
a) Xác định số bit k cần thiết để ánh xạ vào chùm tín hiệu này.
b) Liệt kê không gian Hamming Hk
tương ứng.
c) Đề xuất một sơ đồ gán nhãn nhị phân hợp lý cho 8 tín hiệu trong chùm.
Bài tập 3.6. Một hệ thống truyền dữ liệu sử dụng lấy mẫu và lượng tử hóa để chuyển tín hiệu tương tự sang tín hiệu số. Hãy:
a) Mô tả vai trò của lấy mẫu và lượng tử hóa trong hệ thống truyền thông số.
b) Giả sử tín hiệu được lấy mẫu tại tần số fs = 8 [kHz] và mỗi mẫu được lượng tử hóa bằng 3 bit. Tính tốc độ dữ liệu (bit rate) của chuỗi nhị phân thu được.
Bài tập 3.7. Một chuỗi tín hiệu nhị phân uT = (10101010) được truyền qua kênh có nhiễu. Tại đầu thu nhận được chuỗi ˆ uT = (10100010). Hãy:
a) Tính khoảng cách Hamming giữa hai chuỗi.
b) Cho biết số lỗi truyền xảy ra và đánh giá mức độ sai lệch.
3.10.2 Bài tập trắc nghiệm
Câu 3.1. Trong hệ thống truyền thông kỹ thuật số, chuỗi dữ liệu nhị phân được đặc trưng bởi tốc độ truyền dòng bit Rb
. Thời gian tồn tại của mỗi bit (Tb
) được xác
định như thế nào?
A. Tb = Rb
B. Tb = 1
Rb
C. Tb = Rb
2
D. Tb = 2
Rb
Câu 3.2. Cho một chùm tín hiệu M gồm m tín hiệu được sử dụng để truyền k bit dữ liệu đồng thời. Mối quan hệ giữa số lượng tín hiệu m và số bit k là gì, và khoảng thời gian tồn tại của mỗi ký hiệu T là bao nhiêu?
54


## Trang 66
<a id="p66"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
A. m = k^2 và T = k
B. m = 2^k và T = Tb
k
C. m = 2^k và T = k × Tb
D. m = k × Tb
và T = 2^k
Câu 3.3. Trong không gian Hamming, khoảng cách Hamming dH(u, v) giữa hai véc-tơ nhị phân u và v có cùng độ dài được định nghĩa là gì?
A. Tổng bình phương các phần tử khác nhau.
B. Số lượng vị trí mà tại đó hai chuỗi có cùng giá trị.
C. Số lượng vị trí mà tại đó hai chuỗi khác nhau.
D. Khoảng cách Euclid giữa hai véc-tơ.
Câu 3.4. Đại lượng nào sau đây là một trong những chỉ số quan trọng được sử dụng để đánh giá chất lượng của hệ thống truyền thông kỹ thuật số, đo lường tỷ lệ bit bị sai trong một dãy bit được truyền qua kênh truyền dẫn?
A. Tốc độ truyền dòng bit Rb
B. Băng thông kênh B
C. Độ phức tạp (complexity)
D. Tỷ lệ lỗi bit (BER)
Câu 3.5. Điều chế biên độ xung m-PAM (Pulse Amplitude Modulation) có đặc điểm cơ bản nào sau đây về không gian tín hiệu và miền tần số?
A. Điều chế thông dải 2 chiều.
B. Điều chế thông dải 1 chiều.
C. Điều chế băng tần cơ sở (baseband) 1 chiều.
D. Điều chế băng tần cơ sở (baseband) 2 chiều.
Câu 3.6. Chuỗi dữ liệu nhị phân ngẫu nhiên lý tưởng được đặc trưng bởi hai điều kiện cơ bản. Điều kiện nào sau đây mô tả đúng chuỗi dữ liệu nhị phân lý tưởng?
A. Các bit độc lập thống kê với nhau.
B. P(u[i] = 0) = P(u[i] = 1) = 0.5
C. P(u[i] = 1) = 1, P(u[i] = 0) = 0
D. Chuỗi bit phải có chu kỳ xác định.
Câu 3.7. Trong kiến trúc hệ thống truyền thông số, quá trình “Gắn nhãn nhị phân”
(e : Hk
↔ M) và “Bộ tạo xung” đóng vai trò gì?
55


## Trang 67
<a id="p67"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
A. Gắn nhãn nhị phân sử dụng gán nhãn Gray để giảm số bit sai khi nhầm lẫn giữa các ký hiệu lân cận.
B. Gắn nhãn nhị phân là một quá trình ánh xạ 1-1 giữa các véc-tơ nhị phân k-bit trong không gian Hamming Hk và tín hiệu trong chùm tín hiệu M.
C. Bộ tạo dạng xung sinh ra dạng sóng truyền có băng thông phù hợp.
D. Bộ tạo dạng xung mã hóa dữ liệu nhị phân thành các tín hiệu tương tự.
Câu 3.8. Cho hai véc-tơ nhị phân u = (10110) và v = (11011). Hãy xác định khoảng cách Hamming dH(u, v) và ứng dụng của khái niệm này.
A. Khoảng cách Hamming dH(u, v) là số lượng vị trí mà hai chuỗi giống nhau.
B. Khoảng cách Hamming dH(u, v) là số lượng vị trí mà hai chuỗi khác nhau.
C. dH(u, v) = 3
D. Khoảng cách Hamming được sử dụng trong lý thuyết mã hóa để xác định khả năng phát hiện và sửa lỗi của các mã.
Câu 3.9. Cho chùm tín hiệu
M = {s1(t) = V PT cos(2πf0t), s2(t) = V PT sin(2πf0t), s3(t) = −V PT cos(2πf0t), s4(t) = −V PT cos(2πf0t + π
2
)}.
Cách gán nhãn Hamming nào sau đây là đúng?
A. s1 ↔ 1, s2 ↔ 0, s3 ↔ 10, s4 ↔ 01
B. s1 ↔ 10, s2 ↔ 11, s3 ↔ 01, s4 ↔ 00
C. s1 ↔ 00, s2 ↔ 01, s3 ↔ 10, s4 ↔ 11
D. s1 ↔ 10, s2 ↔ 01, s3 ↔ 10, s4 ↔ 11
Câu 3.10. Quá trình Gán nhãn nhị phân (e : Hk
↔ M) và vai trò của Gán nhãn
Gray trong hệ thống truyền thông số là gì?
A. Gán nhãn nhị phân là quá trình chuyển chuỗi nhị phân uT thành tín hiệu tương tự s(t)
B. Gán nhãn Gray đảm bảo rằng tất cả các ký hiệu trong chùm tín hiệu M có cùng năng lượng
C. Gán nhãn nhị phân là một phép ánh xạ 1–1 giữa các véc-tơ nhị phân k-bit trong không gian và các tín hiệu trong chùm
D. Gán nhãn Gray thường được sử dụng để giảm số bit sai khi có sự nhầm lẫn giữa các ký hiệu lân cận ở phía thu
56


## Trang 68
<a id="p68"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ
Câu 3.11. Xét một chuỗi dữ liệu nhị phân ngẫu nhiên lý tưởng uT = (uT [0], uT [1], uT [2], . . . , uT [i], . . .), trong đó mỗi uT [i] ∈ {0, 1} và các phần tử độc lập nhau. Trong các phát biểu sau đây, những phát biểu nào là chính xác?
A. E{uT [i]} = 1
2
, ∀i.
B. E{uT [i]^2} = 1
4
, ∀i.
C. Trong miền tần số, phổ năng lượng của chuỗi phân bố đều trên toàn dải.
D. Xác suất xuất hiện của một bit tại vị trí i không phụ thuộc vào giá trị của bất kỳ bit nào khác tại vị trí j với j ̸= i.
Câu 3.12. Xét không gian Hamming
Hk = {(u0, u1, . . . , uk−1) | ui ∈ Z2}.
Trong các phát biểu sau đây, những phát biểu nào là chính xác?
A. ∀u, v ∈ Hk, dH(u, v) = dH(v, u).
B. ∀u, v ∈ Hk, dH(u, v) = 0 ⇐⇒ u = v.
C. ∀u ∈ Hk, dH(u, 0) = 0.
D. ∀u, v, w ∈ Hk, dH(u, v) ≤ dH(u, w) + dH(w, v).
Câu 3.13. Xét không gian Hamming
Hk = {(u0, u1, . . . , uk−1) | ui ∈ Z2}.
Có bao nhiêu bộ hai vector u và v thỏa mãn dH(u, v) = 1?
A. 2^k B. k2^(k−1) C. 2^(k−1) D. k
Câu 3.14. Bộ mã sửa lỗi Hamming (7, 4) được định nghĩa như sau: Với mỗi thông điệp m (vector dữ liệu) có chiều dài 4, m = (m0, m1, m2, m3), ta thêm vào 3 bit kiểm tra để tạo thành từ mã c = (m0, m1, m2, m3, p1, p2, p3),
57


![ce-lec trang 68](../assets/ce-lec/p0068.webp)


## Trang 69
<a id="p69"></a>

CHƯƠNG 3. CÁC HỆ THỐNG TRUYỀN THÔNG KỸ THUẬT SỐ trong đó ⎧
⎪
⎪
⎪
⎨
⎪
⎪
⎪
⎩
p1 = m1 + m2 + m3 (mod 2),
p2 = m0 + m2 + m3 (mod 2),
p3 = m0 + m1 + m2 (mod 2).
Cho hai thông điệp
m1 = (1, 0, 1, 0), m2 = (0, 1, 0, 1)
thuộc H4 = Z^4
2
, khoảng cách Hamming giữa hai từ mã tương ứng c1 và c2 là:
A. 3 B. 1 C. 2 D. 7
Câu 3.15. Một hệ thống truyền thông đã sử dụng chùm tín hiệu sau đây:
M = {s1(t) = +3V PT (t) cos(2πf0t), s2(t) = +V PT (t) cos(2πf0t), s3(t) = −V PT (t) cos(2πf0t), s4(t) = −3V PT (t) cos(2πf0t)}.
Hệ thống truyền thông này đã sử dụng phương pháp điều chế nào?
A. Điều chế biên độ xung (PAM).
B. Điều chế dịch pha (PSK).
C. Điều chế dịch biên độ (ASK).
D. Điều chế dịch tần số (FSK).
Câu 3.16. Trong các phát biểu dưới đây, phát biểu nào là chính xác về điều chế dịch biên độ 4-ASK?
A. Mỗi ký hiệu biểu diễn hai bit nhị phân.
B. Dữ liệu nhị phân được biểu diễn theo 4 giá trị thay đổi của biên độ sóng mang.
C. Dữ liệu nhị phân được biểu diễn theo 4 giá trị thay đổi của tần số sóng mang.
D. Tốc độ ký hiệu (symbol rate) của 4-ASK gấp đôi tốc độ bit (bit rate).
Câu 3.17. Trong phương pháp điều chế nào thì hai giá trị nhị phân được biểu diễn bằng hai tần số khác nhau?
A. Điều chế dịch pha 2-PSK.
B. Điều chế biên độ 2-ASK.
C. Điều chế dịch tần số 2-FSK.
D. Điều chế biên độ xung PAM.
58


## Trang 70
<a id="p70"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
4.1 Quá trình ngẫu nhiên có tính ergodic . . . . . . . . . . . . . . 59
4.2 Kênh truyền thông . . . . . . . . . . . . . . . . . . . . . . . . 60
4.3 Cơ sở trực chuẩn . . . . . . . . . . . . . . . . . . . . . . . . . 62
4.4 Thuật toán Gram-Schmidt . . . . . . . . . . . . . . . . . . . 63
4.5 Không gian tín hiệu . . . . . . . . . . . . . . . . . . . . . . . 66
4.6 Rời rạc hóa tín hiệu . . . . . . . . . . . . . . . . . . . . . . . 66
4.7 Năng lượng chùm tín hiệu . . . . . . . . . . . . . . . . . . . . 68
4.8 Tổng kết chương . . . . . . . . . . . . . . . . . . . . . . . . . 70
4.9 Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 71
Trong lĩnh vực truyền thông kỹ thuật số, việc truyền tải thông tin chính xác và hiệu quả đóng vai trò then chốt. Sau khi tìm hiểu về hệ thống truyền thông và các phương pháp biểu diễn tín hiệu, bài toán tiếp theo cần giải quyết chính là nhận dạng tín hiệu ở phía thu. Bài toán này có liên quan mật thiết với Lý thuyết ra quyết định, bởi vì tín hiệu nhận được ở đầu thu thường bị ảnh hưởng bởi nhiễu trong quá trình truyền dẫn. Chương này tập trung vào việc phân tích và biểu diễn tín hiệu trong không gian tín hiệu để giải quyết bài toán nhận dạng tín hiệu. Thay vì xử lý trực tiếp trên dạng sóng phức tạp, chúng ta sẽ đơn giản hóa bằng cách biểu diễn tín hiệu dưới dạng vector trong không gian Euclid.
4.1 Quá trình ngẫu nhiên có tính ergodic
Quá trình ngẫu nhiên về cơ bản là chuỗi các biến ngẫu nhiên theo thời gian và một quá trình ngẫu nhiên được gọi là có tính chất ergodic nếu các đặc trưng thống kê của nó có thể suy ra được từ một chuỗi các mẫu đủ dài của nó. Hay nói cách khác, giá trị trung bình theo thời gian của quá trình ngẫu nhiên sẽ bằng giá trị trung bình của tất cả các mẫu tại một thời điểm cụ thể. Để hiểu rõ hơn, xem xét một quá trình ngẫu nhiên gồm nhiều biến {x1(t), x2(t), . . . , xn(t), . . .} như Hình 4.1. Nếu xn(t) là giá trị của mẫu thứ n tại thời điểm t, ta định nghĩa giá trung bình theo một khoảng thời gian T của quá trình ngẫu nhiên là:
¯
XnT =
1
T
T
0
xn(t)dt. (4.1)
Giá trị trung bình chính xác của xn(t) theo thời gian được tính như sau
¯
Xn = lim
T→∞
¯
XnT . (4.2)
59


![ce-lec trang 70](../assets/ce-lec/p0070.webp)


## Trang 71
<a id="p71"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
nT
X = x (t)dt
n
1
T 0
T
X = limT⟶
8
T
X
4
x (t)
x (t)
1
x (t)
2
x (t)
3
x (t)
5
t
t
t
t
t
X = x (t)
1
N
N
N n=1 n
(có thể phụ thuộc vào t)
X = lim X
8
N⟶ N
n
Hình 4.1: Quá trình ngẫu nhiên có tính chất ergodic
Tiếp theo, chúng ta định nghĩa giá trị trung bình của N mẫu trong quá trình X(t) =
{x1(t), x2(t), . . . , xn(t), . . .} tại một thời điểm t như sau
¯
XN =
1
N
N
n=1
xn(t). (4.3)
Sau đó, giá trị trung bình của tất cả các mẫu tại một thời điểm t được xác định
¯
X = lim
N→∞
¯
XN . (4.4)
Như vậy, X(t) là quá trình ngẫu nhiên ergodic nếu ¯
X = ¯
Xn. Trong xử lý tín hiệu và
hệ thống truyền thông, tính chất ergodic của quá trình ngẫu nhiên giữ vai trò then chốt vì cho phép ước lượng các đặc trưng thống kê như trung bình, phương sai và hàm tương quan chỉ từ một mẫu duy nhất của tín hiệu theo thời gian xn(t). Điều này đặc biệt quan trọng trong thực tiễn, khi không thể quan sát đồng thời nhiều biến ngẫu nhiên độc lập của cả quá trình. Việc giả định ergodicity giúp đơn giản hóa phân tích và thiết kế các hệ thống xử lý tín hiệu, đặc biệt trong các ứng dụng như lọc thích nghi, phân tích phổ công suất và mô hình hóa chuỗi thời gian. Nhờ đó, các tham số thống kê có thể được ước lượng trực tiếp từ dữ liệu quan sát, làm tăng hiệu quả và tính khả thi trong triển khai hệ thống thực.
4.2 Kênh truyền thông
Trong mô hình truyền thông, ban đầu có một chuỗi dữ liệu nhị phân đi vào bộ phát dưới dạng uT
, sau đó nó được chuyển thành dạng sóng s(t) và sẽ tiếp tục được truyền qua kênh để đi đến bộ thu. Dựa trên kết quả nhận được, bộ thu giải
60


![ce-lec trang 71](../assets/ce-lec/p0071.webp)


## Trang 72
<a id="p72"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
mã tín hiệu với kỳ vọng sẽ khôi phục lại chính xác chuỗi dữ liệu ban đầu uT
. Tuy
nhiên, quá trình này trong thực tế gặp nhiều thách thức do ảnh hưởng của nhiễu từ môi trường xung quanh phát sinh trong quá trình truyền dẫn. Chúng ta xem xét mô hình kênh nhiễu trắng theo phân phối Gausssian và có tính cộng (additive white
Gausssian noise-AWGN) như minh họa trong Hình 4.2.
Dữ liệu nhị phân đầu vào
Kênh truyền AWGN
Bộ phát
(Modulator)
+
Bộ lọc thu
(Receiver Filter)
Bộ gán nhãn nhị phân
(Decision Device)
Dữ liệu nhị phân thu được
Hình 4.2: Tính cộng của mô hình kênh AWGN
Về bản chất, mô hình AWGN biểu diễn toán học nhiễu có trong kênh và tại đầu thu. Sau khi xây dựng được mô hình toán học của kênh thì khi nhận được tín hiệu thu, hệ thống sẽ có khả năng dự đoán đặc điểm của tín hiệu đầu ra dựa trên tín hiệu nhận được. Mô hình kênh AWGN có những đặc tính sau: i) Tính tuyến tính và bất biến theo thời gian; ii) đáp ứng tần số lý tưởng H(f) = 1 (không gây ra suy hao của môi trường truyền dẫn như khoảng cách, vật chắn); Nhiễu Gaussian có tính cộng n(t), tức là tín hiệu đầu ra r(t) sẽ là tổng của tín hiệu đầu vào s(t) và tạp âm n(t).
Nhiễu Gaussian n(t) là quá trình ngẫu nhiên có tính ergodic. Mỗi biến ngẫu nhiên cũng tuân theo phân phối Gaussian với giá trị kỳ vọng µ = 0. Mật độ công suất phổ tín hiệu là hằng số Gn(f) = N0/2 như Hình 4.3 với N0 = kT với k = 1.38 × 10^(−23) là hằng số Boltzmann và T là nhiệt độ Kelvin. Hay nói cách khác, đối với mọi tần số thì cường độ của nhiễu là không đổi.
f
Gn
(f)
N0
/2
Hình 4.3: Mật độ công suất phổ tín hiệu bằng hằng số
61


![ce-lec trang 72](../assets/ce-lec/p0072.webp)


## Trang 73
<a id="p73"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
Mặc dù các biến ngẫu nhiên về bản chất là không thể đoán định được giá trị nhưng nó lại thường tuân theo một số phân phối xác suất nào đó. Định lý giới hạn trung tâm (central limit theorem) phát biểu rằng "Nếu ta có một tập hợp N các biến ngẫu nhiên độc lập thống kê với nhau và có phân phối xác suất giống nhau thì tổng của chúng sẽ tuân theo phân phối Gauss khi N tiến đến vô cùng". Quay trở lại hệ thống, có thể thấy rằng nhiễu là tổng hợp của nhiễu từ nhiều nguồn khác nhau đến từ các thiết bị và môi trường với giả sử chúng là các biến ngẫu nhiên độc lập thống kê với nhau, nhưng để sử dụng định lý giới hạn trung tâm thì cần phải có thêm điều kiện thứ hai là các biến ngẫu nhiên này phải tuân theo cùng một phân phối. Tuy nhiên, điều này là chưa thể chắc chắn nhưng vẫn có thể chấp nhận được.
Tại đầu thu, thiết bị nhận được r(t) và muốn khôi phục chuỗi dữ liệu nhị phân ban đầu uT
. Quá trình khôi phục này sẽ được chia thành 2 bước chính: đầu tiên, khi nhận được r(t), hệ thống phải khôi phục lại s(t) (đây chính là vấn đề khó). Sau đó, s(t) sẽ chuyển đổi nó trở lại chuỗi nhị phân uT ban đầu (đây là bước khá đơn giản dựa vào gán nhãn nhị phân). Để giải quyết bước khôi phục lại tín hiệu s(t) chung ta cần xây dựng không gian tín hiệu.
4.3 Cơ sở trực chuẩn
Từ chùm tín hiệu M = {s1(t), . . . , si(t), . . . , sm(t)}, ta sẽ xây dựng cơ sở trực chuẩn B, sau đó sẽ thực hiện xử lý trên không gian tín hiệu S sinh bởi B. Mỗi tín hiệu thuộc S có thể được biểu diễn là một tổ hợp tuyến tính của các thành phần cơ sở. Từ chùm tín hiệu M, chúng ta sẽ định nghĩa cơ sở trực chuẩn như sau
B = {b1(t), . . . , bj(t), . . . , bd(t)} , d ≤ m. (4.5) với bj(t), ∀j ∈ {1, . . . d} là véc-tơ cơ sở. Các vector trong cơ sở trực chuẩn đôi một vuông góc nhau (tích phân trong một chu kỳ của tích 2 phần tử bất kì bi(t) và bj(t) có giá trị bằng 0 với mọi j ̸= i. Tức là
T
0
bj(t)bi(t)dt = 0, ∀j ̸= i. (4.6)
Bên cạnh đó, mỗi véc-tơ cơ sở bj(t) sẽ có năng lượng đơn vị, nghĩa là
E{bj(t)} =
T
0
b^2
j(t)dt
= 1.
(4.7)
62


![ce-lec trang 73](../assets/ce-lec/p0073.webp)


## Trang 74
<a id="p74"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
Lưu ý, số phần tử của cơ sở trực chuẩn B là nhỏ nhất đủ để biểu diễu mỗi tín hiệu của M. Cụ thể si(t) là một tổ hợp tuyến tính các phần tử trong cơ sở trực chuẩn si(t) =
d
j=1
sijbj(t), sij ∈ R. (4.8)
Vậy từ chùm tín hiệu M làm sao để có thể xây dựng được cơ sở trực chuẩn. Với các chùm tín hiệu đơn giản, hoàn toàn không khó để ta có thể xây dựng được B một cách trực tiếp, nhưng trong các trường hợp với chùm tín hiệu đầu vào phức tạp hơn, một cách tổng quát, ta có thể sử dụng một thuật toán Gram-Schmidt.
4.4 Thuật toán Gram-Schmidt
Từ chùm tín hiệu M = {s1(t), . . . , si(t), . . . , sm(t)} các bước để thực hiện thuật toán Gram-Schmidt như sau
- Bước 1: Từ tín hiệu s1(t), tính versor (véc-tơ cơ bản) thứ nhất b∗
1
(t) như sau
b∗
1
(t) = s1(t). (4.9)
Tuy nhiên, chúng ta cần đảm bảo rằng các versor của B mang năng lượng đơn vị nên cần chuẩn hóa b∗
1
(t) theo năng lượng như sau
b1(t) =
b∗
1
(t)
E{b∗
1
(t)}
, (4.10)
với E{b∗
1
(t)} tính tương tự (4.7). Điều này đảm bảo năng lượng đơn vị bởi vì
E{b1(t)} =
T
0
b^2
1
(t)dt
=
T
0
b∗
1
(t)
E{b∗
1
(t)}
2
dt
=
T
0
(b∗
1
(t))^2dt
E{b∗
1
(t)}
= 1.
(4.11)
Lưu ý, nếu b∗
1
(t) = 0 thì b1(t) = 0 và chúng ta không đưa véc-tơ này vào trong cơ sở trực chuẩn.
- Bước 2: Tiếp tục sử dụng tín hiệu s2(t) để tìm véc-tơ cơ bản thứ hai. Véc-tơ cơ bản này cần phải trực giao với véc-tơ cơ sở đã định nghĩa trước đó trong B là
63


![ce-lec trang 74](../assets/ce-lec/p0074.webp)


## Trang 75
<a id="p75"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
b1(t). Vì vậy, ta tính phép chiếu của s2(t) lên véc-tơ cơ sở đầu tiên s21 =
T
0
s2(t)b1(t)dt. (4.12)
Sau đó, ta định nghĩa sự sai khác (tính riêng biệt) về thông tin chứa trong s2(t) so với b1(t) như sau b∗
2
(t) = s2(t) − s21b1(t) (4.13)
Để đảm bảo b2(t) mang năng lượng đơn vị, tương tự như đối với b1(t), chúng ta cần chuẩn hóa theo năng lượng như sau b2(t) =
b∗
2
(t)
E{b∗
2
(t)}
. (4.14)
Lưu ý, nếu b∗
2
(t) = 0 nghĩa là s2(t) tỷ lệ với b1(t) (hai véc-tơ phụ thuộc tuyến tính). Trong trường hợp này, b2(t) = 0 và không có véc-tơ cơ sở mới nào được thêm vào B. Ngược lại, nếu b∗
2
(t) ̸= 0, nghĩa là s2(t) chứa thông tin khác biệt so với b1(t). Điều này dẫn tới b2(t) ̸= 0 và một véc-tơ cơ sở mới được thêm vào cơ sở trực chuẩn B.
- Bước thứ i: Với tín hiệu si(t), 3 ≤ i ≤ m, ta tính phép chiếu lên các véc-tơ cơ sở trước đó như sau sij =
T
0
si(t)bj(t)dt, 1 ≤ j ≤ i − 1, (4.15)
với i−1 hệ số sij
và sau đó tìm tính riêng biệt của véc-tơ si(t) so với các véc-tơ co sở đã có trong cơ sở trực chuẩn b∗ i
(t) = si(t) −
i−1
j=1
sijbj(t). (4.16)
Sau đó, chúng ta tiến hành chuẩn hóa véc-tơ cơ bản b∗ i
(t) như sau
bi(t) =
b∗
i
(t)
E{b∗
i
(t)}
. (4.17)
Tương tự như quan sát trước đó, nếu b∗
i
(t) = 0, si(t) phụ thuộc tuyến tính với các véc-tơ cơ sở trước đó và bi(t) = 0 không phải là véc-tơ cơ sở mới. Nếu b∗ i
(t) ̸= 0, si(t) chứa thông tin riêng so với cơ sở trực chuẩn hiện có và bi(t) là một véc-tơ cơ sở mới.
64


![ce-lec trang 75](../assets/ce-lec/p0075.webp)


## Trang 76
<a id="p76"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
- Bước cuối cùng: Chúng ta cần đảm bảo loại bỏ tất cả các véc-tơ bi(t) = 0, ∀i và đánh lại chỉ số i cho các véc-tơ cơ sở khác 0. Từ đó, ta có cơ sở B như định nghĩa trong (4.5).
Thuật toán Gram-Schmidt trình bày ở đây thực hiện tìm mỗi véc-tơ trực giao và chuẩn hóa để tìm trực chuẩn. Chúng ta hoàn toàn có thể tách hai bước riêng biệt.
Cụ thể, chúng ta tìm d véc-tơ trực giao trước. Sau đó chuẩn hóa d véc-tơ trực giao này để tìm cơ sở trực chuẩn B. Lưu ý, thuật toán trình bày ở đây chọn véc-tơ s1(t) là véc-tơ khởi tạo. Chúng ta hoàn toàn có thể chọn véc-tơ bất kỳ trong chùm tín hiệu
M để khởi tạo. Do đó, cơ sở trực chuẩn B không là duy nhất.
Ví dụ 4.1. Cho chùm tín hiệu M = {s1(t) = +PT (t), s2(t) = −PT (t)}, chúng ta có thể xây dựng cơ sở trực chuẩn B như sau
- Bước 1: Khởi tạo véc-tơ cơ bản đầu tiên b∗
1
(t) = s1(t) = +PT (t) và tính năng
lượng của b∗
1
(t) như sau
E{b∗
1
(t)} =
T
0
(PT (t))^2 dt
= T.
(4.18)
Sau đó véc-tơ cơ sở đầu tiên trong cơ sở trực chuẩn B được xác định b1(t) =
b∗
1
(t)
E{b∗
1
(t)}
=
PT (t)
√
T
.
(4.19)
- Bước 2: Thực hiện phép chiếu s2(t) lên véc-tơ b1(t), ta được s21 =
T
0
s2(t)b1(t)
=
T
0
−(PT (t))^2
√
T
dt
= −
√
T.
(4.20)
Sau đó, chúng ta tiến hành xác định véc-tơ cơ bản thứ hai b∗
2
(t) = s2(t) − s21b1(t)
= −PT (t) +
√
T
PT (t)
√
T
= 0.
(4.21)
65


![ce-lec trang 76](../assets/ce-lec/p0076.webp)


## Trang 77
<a id="p77"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
Bởi vì b2(t) = 0, do đó véc-tơ này không trở thành véc-tơ cơ sở. Cơ sở trực chuẩn B được định nghĩa
B = b1(t) =
PT (t)
√
T
, (4.22)
chỉ bao gồm một véc-tơ cơ sở.
4.5 Không gian tín hiệu
Từ cơ sở trực chuẩn B = {b1(t), . . . , bj(t), . . . , bd(t)}, chúng ta có thể biểu diễn không gian S như sau
S = a(t) =
d
j=1
ajbj(t)|aj ∈ R . (4.23)
Nói một cách khác, không gian tín hiệu S là tập tất cả các tín hiệu có thể được biểu diễn như là tổ hợp tuyến tính của các tín hiệu cơ sở.
Ví dụ 4.2. Xem xét cơ sở trực chuẩn B = {b1(t) = + 1
√
T
PT (t)}. Do B chỉ có một
véc-tơ cơ sở, không gian tín hiệu S được định nghĩa S = a1
√
T
PT (t)|a1 ∈ R .
4.6 Rời rạc hóa tín hiệu
Cơ sở lý thuyết: Cho trước cơ sở trực chuẩn B và với mỗi tín hiệu a(t) ∈ S ta có a(t) =
d
j=1
ajbj(t). (4.24)
Tín hiệu a(t) sẽ dùng để xây dựng một véc-tơ rời rạc với d thành phần như sau a(t) ↔ a = (a1, ..., aj, ..., ad) ∈ R^d. (4.25)
Lưu ý, chúng ta có thể tái tạo a(t) từ véc-tơ a bằng cách nhân các thành phần của a với các tín hiệu trực chuẩn tương ứng rồi cộng chúng lại với nhau như trong (4.25).
Ngược lại, từ tín hiệu a(t) chúng ta có thể xây dựng véc-tơ a bằng cách chiếu a(t) lên từng thành phần của cơ sở trực chuẩn. Cụ thể, chiếu a(t) lên bj(t) ta thu được hệ số aj ∈ R tương ứng như sau aj =
T
0
a(t)bj(t)dt. (4.26)
66


![ce-lec trang 77](../assets/ce-lec/p0077.webp)


## Trang 78
<a id="p78"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
Sử dụng cơ sở lý thuyết này, chúng ta có thể biểu diễn mỗi tín hiệu si(t) ∈ S tương ứng với một véc-tơ rời rạc có d thành phần và ngược lại như sau si(t) ↔ si = (si1, ..., sij, ...sid) ∈ R^d, (4.27) với sij, j ∈ {1, . . . , d}, được định nghĩa bằng phép chiếu si(t) lên bj(t) như sau sij =
T
0
si(t)bj(t)dt. (4.28)
Bên cạnh đó, tín hiệu si(t) được khôi phục từ si như sau si(t) =
d
j=1
sijbj(t). (4.29)
Chùm tín hiệu M = {s1(t), ..., si(t), ..., sm(t)} được biểu diễn trong miền rời rạc là một tập các véc-tơ
¯
M = {s1, . . . , si, . . . , sm} ∈ Rd×m. (4.30)
Ta thấy, không gian tín hiệu S trong miền rời rạc có thể biểu diễn sử dụng không gian Euclid R^d bao gồm tập hợp của tất cả các véc-tơ có chiều dài d với các thành phần thực. Cụ thể, nếu d = 1, S được biểu diễn trên và có thể vẽ như một đường thẳng hay không gian Euclid 1 chiều (1D) như Hình 4.4. Nếu d = 2, S được biểu diễn trên không gian Euclide 2 chiều (2D) như Hình 4.5.
Hình 4.4: Biểu diễn không gian tín hiệu S trong miền rời rạc với d = 1.
Hình 4.5: Biểu diễn không gian tín hiệu S trong miền rời rạc với d = 2.
67


![ce-lec trang 78](../assets/ce-lec/p0078.webp)


## Trang 79
<a id="p79"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
4.7 Năng lượng chùm tín hiệu
Cơ sở lý thuyết: Cho tín hiệu a(t) ∈ S, chúng ta có thể tính năng lượng của a(t) trong một chu kỳ T như sau
Ea(t)
=
T
0
a^2(t)dt. (4.31)
Nếu a(t) có biểu diễn trong miền rời rạc dựa vào cơ sở trực chuẩn B như sau a(t) ↔ a = (a1, . . . , aj, . . . , ad), (4.32) với hệ số aj ∈ R, ∀j ∈ {1, . . . , d}, được định nghĩa thông qua phép chiếu a(t) lên véc-tơ cơ sở bj(t) như sau aj =
T
0
a(t)bj(t)dt. (4.33)
Năng lượng của véc-tơ a có thể tính theo công thức
Ea
=
d
j=1
a^2
j
. (4.34)
Định lý 4.1. Năng lượng của tín hiệu a(t) được bảo toàn trong miền rời rạc thông qua phép chiếu lên cơ sở trực chuẩn B, nghĩa là
Ea(t)
= Ea
, (4.35)
với Ea(t)
định nghĩa tại (4.31) và Ea
định nghĩa tại (4.34).
Chứng minh. Theo định nghĩa không gian tín hiệu, chúng ta có thể biểu diễn a(t) theo cơ sở trực chuẩn a(t) =
d
j=1
ajbj(t), (4.36)
với các hệ số rời rạc aj
được định nghĩa như trong (4.33). Do đó, năng lượng tín
68


![ce-lec trang 79](../assets/ce-lec/p0079.webp)


## Trang 80
<a id="p80"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
hiệu tính theo công thức sau
Ea(t)
=
T
0
a^2(t)dt
=
T
0
d
j=1
ajbj(t)
2
dt
=
d
j=1
a^2
j
T
0
b^2
j
(t)dt
=
d
j=1
a^2
j
= Ea
,
(4.37)
bằng cách sử dụng tính chất trực giao và năng lượng đơn vị. Hình 4.6 minh họa một ví dụ về phép chiếu với cơ sở trực chuẩn 2 chiều.
Hình 4.6: Minh họa phép chiếu với cơ sở trực chuẩn 2 chiều
Sử dụng cơ sở lý thuyết trên, chúng ta có thể xây dựng năng lượng chùm tín hiệu. Xét chùm tín hiệu rời rạc M gồm m tín hiệu rời rạc si ∈ R^d như sau
M = {s1, . . . , si, . . . , sd
} ⊆ R^d, với si = (si1, . . . , sij, . . . , sid). (4.38)
Đối với mỗi véc-tơ tín hiệu rời rạc si
, năng lượng của nó được định nghĩa là tổng bình phương của các thành phần của vector tín hiệu đó. Cụ thể, ta có năng lượng véc-tơ tín hiệu si như sau
Esi
=
d
j=1
s^2
ij
. (4.39)
69


![ce-lec trang 80](../assets/ce-lec/p0080.webp)


## Trang 81
<a id="p81"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
Năng lượng chùm (hay năng lượng trung bình của tập hợp các tín hiệu) Es được tính thông qua năng lượng của từng tín hiệu với xác suất tương ứng của nó
Es
=
m
i=1
Pr(si)Esi
, (4.40)
với Pr(si) là xác suất truyền tín hiệu si
. Bây giờ, chúng ta xem xét chuỗi dữ liệu nhị phân ngẫu nhiên, lí tưởng các vector nhị phân v ∈ Hk có xác suất tương đương nhau. Quá trình gán nhãn nhị phân được thực hiện e : Hk
↔ M, dẫn tới các tín
hiệu trong chùm si ∈ M có xác suất tương đương Pr(si) = 1 m
, với m là tổng số tín
hiệu trong chùm tín hiệu M. Do đó, năng lượng tín hiệu trung bình của M được tính như sau
Es
=
1
m
m
i=1
Esi
. (4.41)
Bởi vì mỗi tín hiệu truyền đi sẽ được biểu diễn thông qua các bit nhị phân. Một đại lượng quan trọng là năng lượng trên từng bit với công thức tính
Eb =
Es
k
, (4.42)
trong đó k là số bit để biểu diễn một tín hiệu với k = log2 m.
4.8 Tổng kết chương
- Trong chương này, chúng ta đã tìm hiểu cách biểu diễn tín hiệu trong không gian tín hiệu dựa trên cơ sở trực chuẩn. Mỗi tín hiệu có thể được xem là một tổ hợp tuyến tính của các véc-tơ cơ sở, từ đó giúp việc phân tích và xử lý tín hiệu trở nên trực quan hơn trong miền rời rạc.
- Thuật toán Gram-Schmidt được giới thiệu như một công cụ hiệu quả để xây dựng cơ sở trực chuẩn từ một chùm tín hiệu cho trước. Cơ sở trực chuẩn không chỉ giúp đơn giản hóa biểu diễn tín hiệu mà còn là nền tảng để đánh giá năng lượng, khoảng cách và hiệu suất hệ thống.
- Quá trình rời rạc hóa tín hiệu cho phép ánh xạ mỗi tín hiệu liên tục thành một véc-tơ trong không gian Euclide R^d, từ đó tạo điều kiện thuận lợi cho các phép tính toán số và trực quan hóa.
- Các đại lượng quan trọng như năng lượng tín hiệu, năng lượng trung bình chùm tín hiệu, năng lượng trên bit, khoảng cách Euclid và khoảng cách Hamming được trình bày giúp sinh viên hiểu rõ cách đánh giá và so sánh hiệu quả các sơ đồ tín hiệu.
- Việc hiểu và sử dụng không gian tín hiệu là bước đệm quan trọng cho các
70


![ce-lec trang 81](../assets/ce-lec/p0081.webp)


## Trang 82
<a id="p82"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
chương sau, đặc biệt là trong việc tính xác suất lỗi và thiết kế hệ thống truyền thông hiệu quả.
4.9 Bài tập
4.9.1 Bài tập tự luận
Bài tập 4.1. Cho chùm tín hiệu M = {s1(t) = 0, s2(t) = +PT (t)}, xây dựng cơ sở trực chuẩn B?
Bài tập 4.2. Cho chùm tín hiệu M = {s1(t) = +PT (t) cos(2πf0t), s2(t) = −PT (t) cos(2πf0t)}, xây dựng cơ sở trực chuẩn B?
Bài tập 4.3. Cho cơ sở trực chuẩn B = b1(t) = + 2
T
PT (t) cos(2πf0t) , định
nghĩa không gian tín hiệu S?
Bài tập 4.4 (Bài tập tổng hợp). Thực hiện các yêu cầu sau:
a) Xây dựng cơ sở trực chuẩn.
b) Biểu diễn dạng vecto của chùm tín hiệu.
c) Vẽ trên không gian Euclid.
d) Xác định không gian tín hiệu S?
e) Tính Es
và Eb
sử dụng các chùm tín hiệu sau đây
1. NRZ lưỡng cực M = {s1(t) = +V PT (t), s2(t) = −V PT (t)}, đơn cực M =
{s1(t) = +V PT (t), s2(t) = 0}
2. RZ lưỡng cực, đơn cực
3. Điều chế biên độ xung 4-PAM
4. Điều chế dịch biên độ 4-ASK
5. Điều chế dịch pha 2-PSK, 4-PSK
6. Điều chế dịch tần số 2-FSK
Bài tập 4.5. Cho chùm tín hiệu
M = {s1(t) = V PT (t) cos(2πf0t), s2(t) = V PT (t) sin(2πf0t)}.
Thực hiện các yêu cầu sau:
a) Kiểm tra tính trực giao giữa s1(t) và s2(t).
b) Chuẩn hóa và xây dựng cơ sở trực chuẩn B.
71


## Trang 83
<a id="p83"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
c) Biểu diễn véc-tơ rời rạc của từng tín hiệu.
d) Tính năng lượng chùm và năng lượng trên bit nếu giả sử mỗi tín hiệu mang 1 bit.
Bài tập 4.6. Cho cơ sở trực chuẩn B = {b1(t), b2(t)} và hai véc-tơ tín hiệu rời rạc s1 = (1, 1), s2 = (−1, 1).
a) Viết biểu thức tín hiệu liên tục s1(t) và s2(t) tương ứng.
b) Tính khoảng cách Euclid giữa hai tín hiệu.
c) Cho biết điều gì xảy ra nếu thay đổi vị trí hai véc-tơ s1, s2 trên không gian
Euclid.
Bài tập 4.7. Một sơ đồ điều chế sử dụng chùm tín hiệu gồm 8 tín hiệu có biểu diễn véc-tơ rời rạc trên R^2 như sau:
M = {(±1, ±1), (±3, ±1)} .
a) Vẽ sơ đồ tín hiệu trong không gian Euclid 2 chiều.
b) Tính năng lượng trung bình Es
và năng lượng trên bit Eb
.
c) Cho biết đây là sơ đồ điều chế nào? (gợi ý: so sánh với 8-PAM, 8-PSK,
QAM. . . )
Bài tập 4.8. Cho 4 tín hiệu si(t) có dạng sau:
si(t) =
2
T
PT (t) cos (2πf0t + θi) , i = 1, 2, 3, 4, với θi ∈ 0, π
2
, π, 3π
2
.
a) Xác định cơ sở trực chuẩn phù hợp.
b) Biểu diễn các véc-tơ si
trên mặt phẳng Euclid.
c) Tính khoảng cách Euclid giữa các tín hiệu gần nhất.
d) Sơ đồ trên tương ứng với loại điều chế nào?
Bài tập 4.9. Giả sử bạn có chùm tín hiệu điều chế nhị phân gồm M = {s1(t), s2(t)}
với năng lượng tín hiệu Es1
= Es2
= 2 và khoảng cách Euclid giữa chúng là 2.
a) Tìm năng lượng trung bình Es
và năng lượng trên bit Eb
.
b) Giải thích tại sao khoảng cách Euclid đóng vai trò quan trọng trong việc đánh
72


![ce-lec trang 83](../assets/ce-lec/p0083.webp)


## Trang 84
<a id="p84"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
giá xác suất lỗi.
4.9.2 Bài tập trắc nghiệm
Câu 4.1. Xét không gian tín hiệu S được sinh bởi chùm tín hiệu sau:
M = {s1(t) = 3V PT (t) cos(2πf0t), s2(t) = V PT (t) cos(2πf0t), s3(t) = −V PT (t) cos(2πf0t), s4(t) = −3V PT (t) cos(2πf0t)}.
Số chiều của không gian tín hiệu S là bao nhiêu?
A. 4 B. 2 C. 1 D. 3
Câu 4.2. Xét không gian tín hiệu S với một cơ sở trực chuẩn là B = {b1(t), b2(t)}.
Năng lượng của tín hiệu s(t) = b1(t) + 2b2(t) là bao nhiêu?
A. 5 B.
√
5 C. 3 D.
√
3
Câu 4.3. Xét không gian tín hiệu S với một cơ sở trực chuẩn là B = {b1(t), b2(t)}.
Biểu diễn vector của tín hiệu s(t) = 3b1(t) − 4b2(t) là gì?
A. ⃗
s = (4, 3) B. ⃗
s = (−3, 4) C. ⃗
s = (3, −4) D. ⃗
s = (−4, −3)
Câu 4.4. Xét không gian tín hiệu S được sinh bởi chùm tín hiệu sau:
M = {s1(t) = V PT (t) cos(2πf0t), s2(t) = V PT (t) sin(2πf0t), s3(t) = −V PT (t) cos(2πf0t), s4(t) = −3V PT (t) cos(2πf0t)}.
Biết rằng f0 = 1
T
. Một cơ sở trực chuẩn của không gian tín hiệu S là:
A. 2
T
PT (t) cos(2πf0t), 2
T
PT (t) sin(2πf0t)
B. {V PT (t) cos(2πf0t), V PT (t) sin(2πf0t)}
C. {PT (t) cos(2πf0t), 2PT (t) sin(2πf0t)}
D. {V PT (t) cos(2πf0t), −V PT (t) cos(2πf0t)}
Câu 4.5. Thuật toán Gram-Schmidt có thể được sử dụng để làm gì?
A. Xác định số chiều của không gian tín hiệu.
B. Tìm một cơ sở trực chuẩn của không gian tín hiệu.
C. Tìm hệ số chiếu của tín hiệu lên các vector trong cơ sở trực chuẩn.
D. Xây dựng một hệ tín hiệu trực chuẩn từ một hệ tín hiệu bất kỳ.
Câu 4.6. Xét không gian tín hiệu S được sinh bởi hệ {s1(t), s2(t), s3(t), s4(t)}. Sau khi thực hiện chuẩn trực Gram-Schmidt, ta thu được cơ sở trực chuẩn {ϕ1(t), ϕ2(t)}.
Trong các phát biểu dưới đây, phát biểu nào là chính xác?
A. S = {α1ϕ1(t) + α2ϕ2(t) | αi ∈ R}
73


![ce-lec trang 84](../assets/ce-lec/p0084.webp)


## Trang 85
<a id="p85"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
B. S = {α^2
1
ϕ1(t) + α^2
2
ϕ2(t) | αi ∈ R}
C. S = {α1s1(t) + α2s2(t) | αi ∈ R}
D. S = {α1s1(t) + α2s2(t) + α3s3(t) + α4s4(t) | αi ∈ R}
Câu 4.7. Phát biểu nào sau đây về không gian tín hiệu là chính xác?
A. Mọi tín hiệu trong không gian tín hiệu đều có thể được biểu diễn dưới dạng một tổ hợp tuyến tính của các tín hiệu cơ sở.
B. Mọi hệ tín hiệu trực chuẩn đều có thể được sử dụng làm cơ sở trực chuẩn của không gian tín hiệu.
C. Để xác định biểu diễn vector của một tín hiệu, ta có thể chiếu tín hiệu đó lên các tín hiệu trong cơ sở trực chuẩn.
D. Mọi hệ tín hiệu trực chuẩn đều độc lập tuyến tính.
Câu 4.8. Xét một không gian tín hiệu S được sinh bởi hệ tín hiệu {s1(t), s2(t), s3(t), s4(t)}.
Giả sử ta đã tìm được cơ sở trực chuẩn {ϕ1(t), ϕ2(t)}. Trong các hệ tín hiệu sau đây, hệ tín hiệu nào cũng có thể được sử dụng làm cơ sở trực chuẩn của không gian tín hiệu S?
A. {ϕ1(t) − ϕ2(t), ϕ1(t) + ϕ2(t)}
B. {ϕ1(t) − ϕ2(t), ϕ1(t) + 2ϕ2(t)}
C. 1
√
5
(ϕ1(t) + 2ϕ2(t)) , 1
√
5
(2ϕ1(t) − ϕ2(t))
D. {ϕ2(t), ϕ1(t)}
Câu 4.9. Xét tiến trình ngẫu nhiên {X(t)} = {x1(t), x2(t), . . . , xn(t), . . .}. Tiến trình ngẫu nhiên này là tiến trình ergodic khi nào?
A. Mọi mẫu của tiến trình ngẫu nhiên này đều là độc lập với nhau.
B. Các đặc trưng thống kê của tiến trình ngẫu nhiên này có thể được suy ra từ một chuỗi các mẫu đủ dài của nó.
C. Mọi mẫu của tiến trình ngẫu nhiên này đều có cùng phân phối xác suất.
D. Với mọi mẫu xn(t) của tiến trình, ta đều có Xn = X.
Câu 4.10. Cơ sở trực chuẩn B = {b1(t), b2(t), . . . , bd(t)} của Không gian Tín hiệu có đặc điểm gì về mặt năng lượng?
A. Tích phân bình phương của bj(t) trên chu kỳ T bằng 0.
B. Tích phân tích của hai tín hiệu bất kỳ bi(t)bj(t) bằng 1.
C. Mỗi cơ sở bj(t) phải có năng lượng đơn vị, tức T
0
b^2
j
(t) dt = 1.
D. Tổng năng lượng của tất cả các tín hiệu cơ sở bằng m.
74


![ce-lec trang 85](../assets/ce-lec/p0085.webp)


## Trang 86
<a id="p86"></a>

CHƯƠNG 4. KHÔNG GIAN TÍN HIỆU
Câu 4.11. Thuật toán nào được sử dụng để xây dựng cơ sở trực chuẩn B một cách tổng quát từ một chùm tín hiệu M cho trước?
A. Thuật toán Nyquist-Shannon.
B. Thuật toán Viterbi.
C. Thuật toán Gram-Schmidt.
D. Thuật toán Lượng tử hóa.
Câu 4.12. Quá trình Rời rạc hóa Tín hiệu (Signal Discretization), tức ánh xạ tín hiệu liên tục a(t) sang tín hiệu rời rạc a, được thực hiện bằng cách nào?
A. Tính biến đổi Fourier của tín hiệu.
B. Nhân tín hiệu a(t) với chuỗi xung Dirac.
C. Tính hàm tự tương quan Rs(τ).
D. Chiếu tín hiệu a(t) lên các thành phần của Cơ sở trực chuẩn bj(t) để tìm hệ số aj = T
0
a(t)bj(t) dt.
Câu 4.13. Năng lượng của tín hiệu a(t) trong miền liên tục (Ea(t)) và năng lượng của vector a trong không gian Euclid (Ea
) có mối quan hệ gì?
A. Ea(t) =
√
Ea
B. Ea(t) = Ea
C. Ea(t) = 2Ea
D. Ea(t) = d Ea
Câu 4.14. Nếu một Chùm Tín hiệu M có m = 16 tín hiệu và mỗi tín hiệu mang k bit, năng lượng trên bit (Eb
) được tính như thế nào? (Xét chuỗi dữ liệu nhị phân ngẫu nhiên, lý tưởng các vector nhị phân v ∈ Hk
)
A. Eb =
Es
4
B. Eb = Es
C. Eb =
Es
16
D. Eb = kEs
Câu 4.15. Mô hình kênh nhiễu trắng Gaussian (AWGN) có những đặc tính gì?
A. Tính tuyến tính và bất biến theo thời gian.
B. Đáp ứng tần số lý tưởng H(f) = 1 (không gây suy hao).
C. Nhiễu Gaussian n(t) có tính cộng, tức r(t) = s(t) + n(t).
D. Nhiễu n(t) có mật độ phổ công suất Gn(f) không đều theo tần số.
Câu 4.16. Các tính chất nào sau đây là yêu cầu đối với các tín hiệu trong Cơ sở
Trực chuẩn B = {b1(t), b2(t), . . . , bd(t)}?
A. Các tín hiệu phải đôi một vuông góc nhau (trực giao), tức T
0
bj(t)bi(t) dt = 0.
B. Mỗi tín hiệu phải có năng lượng đơn vị, tức T
0
b^2
j
(t) dt = 1.
C. Số phần tử d phải luôn bằng số tín hiệu trong chùm M.
D. Các tín hiệu cơ sở không nhất thiết phải là duy nhất khi sử dụng Thuật toán
Gram-Schmidt.
75


![ce-lec trang 86](../assets/ce-lec/p0086.webp)


## Trang 87
<a id="p87"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
5.1 Nhiệm vụ của bộ thu . . . . . . . . . . . . . . . . . . . . . . . 76
5.2 Biểu diễn sử dụng không gian tín hiệu . . . . . . . . . . . . . 77
5.3 Thông tin đầy đủ về mặt thống kê . . . . . . . . . . . . . . . . 80
5.4 Tiêu chuẩn và lý thuyết ra quyết định . . . . . . . . . . . . . 81
5.5 Tiêu chuẩn MAP . . . . . . . . . . . . . . . . . . . . . . . . . 82
5.6 Tiêu chuẩn ML . . . . . . . . . . . . . . . . . . . . . . . . . . 84
5.7 Vấn đề ra quyết định tại bộ thu . . . . . . . . . . . . . . . . . 86
5.8 Vùng Voronoi . . . . . . . . . . . . . . . . . . . . . . . . . . . 88
5.9 Tổng kết chương . . . . . . . . . . . . . . . . . . . . . . . . . 88
5.10 Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 89
Chương này trình bày các nguyên lý và tiêu chuẩn quyết định trong quá trình giải điều chế tín hiệu ở bộ thu của hệ thống thông tin số. Trước hết, chương giới thiệu các nhiệm vụ chính của bộ thu, sau đó lần lượt phân tích các tiêu chuẩn quyết định phổ biến như Maximum a Posteriori (MAP) và Maximum Likelihood (ML), đồng thời chỉ ra mối liên hệ giữa chúng. Tiếp theo, chương đi sâu vào trường hợp tín hiệu Gaussian, chứng minh rằng tiêu chuẩn ML tương đương với tiêu chuẩn khoảng cách ngắn nhất, từ đó dẫn tới khái niệm vùng Voronoi trong không gian tín hiệu. Các ví dụ trực quan và hình minh họa được cung cấp để giúp người học nắm vững cơ sở lý thuyết và hình dung quá trình ra quyết định.
5.1 Nhiệm vụ của bộ thu
Từ tín hiệu nhận được r(t), với giả thiết nhiễu trong quá trình truyền được mô hình hóa r(t) = s(t) + n(t), bộ thu có nhiệm vụ khôi phục lại s(t). Về mặt xử lý, cần chia tín hiệu thành các khoảng thời gian độ dài T, cụ thể như sau r(t) = r[0](t)
T
| r[1](t)
T
| . . . | r[k](t)
T
| . . . , (5.1)
s(t) = s[0](t)
T
| s[1](t)
T
| . . . | s[k](t)
T
| . . . , (5.2)
n(t) = n[0](t)
T
| n[1](t)
T
| . . . | n[k](t)
T
| . . . . (5.3)
Hình 5.1 minh họa ví dụ về phân chia tín hiệu nhận được r(t) thành các khoảng thời gian độ dài T đối với tín hiệu truyền s(t), nhiễu n(t) và tín hiệu thu r(t). Một vấn đề được đặt ra đó là liệu có thể phân tích một cách độc lập các tín hiệu nhận
76


**Bảng (nhận dạng tự động):**

| 5.1 | Nhiệm vụcủa bộthu . . . . . . . . . . . . . . . . . . . . . . . | 76 |
|---|---|---|
| 5.2 | Biểu diễn sửdụng không gian tín hiệu . . . . . . . . . . . . . | 77 |
| 5.3 | Thông tin đầy đủvềmặt thống kê . . . . . . . . . . . . . . . . | 80 |
| 5.4 | Tiêu chuẩn và lý thuyết ra quyết định . . . . . . . . . . . . . | 81 |
| 5.5 | Tiêu chuẩn MAP . . . . . . . . . . . . . . . . . . . . . . . . . | 82 |
| 5.6 | Tiêu chuẩn ML . . . . . . . . . . . . . . . . . . . . . . . . . . | 84 |
| 5.7 | Vấn đềra quyết định tại bộthu . . . . . . . . . . . . . . . . . | 86 |
| 5.8 | Vùng Voronoi . . . . . . . . . . . . . . . . . . . . . . . . . . . | 88 |
| 5.9 | Tổng kết chương . . . . . . . . . . . . . . . . . . . . . . . . . | 88 |
| 5.10 | Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 89 |


## Trang 88
<a id="p88"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
được ứng với một khoảng thời gian bất kì? Nói cách khác, việc phân tích r[k](t) có phụ thuộc vào r[j](t), s[j](t), n[j](t) với j ̸= k không? Để làm rõ các vấn đề này, chúng ta xét trong khoảng thời gian thứ k, với kT ≤ t < (k + 1)T với tín hiệu nhận được biểu diễn như sau r[k](t) = s[k](t) + n[k](t). (5.4)
Một số nhận xét từ (5.4): thứ nhất, r[k](t) phụ thuộc hoàn toàn vào tín hiệu đã truyền
s[k](t) và nhiễu kênh truyền n[k](t) trong khoảng thời gian xem xét [kT, (k + 1)T);
thứ hai, s[k](t) chỉ tồn tại trong khoảng thời gian [kT, (k + 1)T) và độc lập thống kê với s[m](t) với m ̸= k. Như vậy r[k](t) độc lập với s[m](t) với m ̸= k; tương tự, r[k](t) độc lập với n[m](t) với m ̸= k. Như vậy, các khoảng thời gian có thể được xử lí một cách độc lập với nhau. Nói cách khác, hiện tượng nhiễu liên kí tự
(intersymbol interference - ISI) không diễn ra.
Giả thiết xét trong thời gian gốc, tức k = 0, chúng ta có tín hiệu nhận được mô tả từ (5.4) như sau r[0](t) = s[0](t) + n[0](t) (5.5)
Do hiện tượng nhiễu liên kí tự không xảy ra, không mất tính tổng quát, ta có thể lược bỏ chỉ số [0] khỏi (5.5). Khi đó, ta sẽ giải mã và thu lại được s(t) từ tín hiệu nhận r(t) bằng một phương pháp hợp lý.
Hình 5.1: Phân chia tín hiệu truyền s(t), nhiễu n(t) và tín hiệu nhận r(t) thành các khoảng thời gian độ dài T.
5.2 Biểu diễn sử dụng không gian tín hiệu
Tín hiệu đã truyền s(t) chắc chắn thuộc không gian tín hiệu S. Tuy nhiên, n(t) nói chung là một tín hiệu không thuộc S. Do vậy, một cách tổng quát r(t) /
∈ S. Tuy
n(t) /
∈ S, chúng ta vẫn chiếu nhiễu lên cơ sở trực chuẩn B = {bj(t)}d j=1 với thành
77


![ce-lec trang 88](../assets/ce-lec/p0088.webp)


## Trang 89
<a id="p89"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
phần chiếu thứ j như sau
nj =
T
0
n(t)bj(t)dt, ∀j = 1, . . . , d. (5.6)
Lưu ý là nj
và ni
độc lập thống kê nếu i ̸= j. Chúng ta có thể chứng minh được các thành phần nj trong công thức (5.6) trên là các biến ngẫu nhiên Gauss với giá trị kỳ vọng E{nj} = 0, phương sai σ^2 = N0/2. Thật vậy, giá trị kỳ vọng có thể được tính như sau
E{nj} = E
T
0
n(t)bj(t)dt
=
T
0
E{n(t)}bj(t)dt
= 0,
(5.7)
sử dụng tính chất E{n(t)} = 0. Để tính phương sai của nj
, chúng ta xem xét trường
hợp tổng quát
E{njni} = E
T
0
n(t)bj(t)dt
T
0
n(x)bi(x)dx
= E
T
0
T
0
n(t)n(x)bj(t)bi(x)dtdx
=
T
0
T
0
E{n(t)n(x)}bj(t)bi(x)dtdx
=
T
0
T
0
N0
2
δ(t − x)bj(t)bi(x)dtdx.
(5.8)
Xung di-rac δ(t − x) = 1 khi và chỉ khi t = x, các trường hợp khác t ̸= x thì δ(t − x) = 0. Do đó, kỳ vọng trong (5.8) có thể viết lại như sau
E{njni} =
N0
2
T
0
bj(t)bi(t)dt
=
⎧
⎨
⎩
N0/2, nếu j = i,
0., nếu j ̸= i.
(5.9)
Do đó phương sai của nhiễu nj
có thể được xác định từ (5.9) như sau
σ^2 = E{n^2
j
} =
N0
2
. (5.10)
78


## Trang 90
<a id="p90"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
Nói cách khác, thành phần nhiễu nj
có phân phối Gaussian, ký hiệu là nj ∼
N(0, N0/2). Bây giờ chúng ta xem xét, thành phần nhiễu trong không gian tín hiệu
S. Chiếu n(t) lên hệ cơ sở trực chuẩn được xác định bởi (5.6) sau đó tổng hợp nhiễu trong không gian tín hiệu, chúng ta nhận được nS(t) =
d
j=1
njbj(t). (5.11)
Như vậy, nS(t) ∈ S hay chính là phần tín hiệu của n(t) thuộc S. Một cách tổng quát, n(t) ̸= nS(t) bởi vì tính chất của nhiễu. Do đó, chúng ta phân tích nhiễu thành hai thành phần như sau n(t) = nS(t) + e(t), (5.12) trong đó e(t) là thành phần của n(t) không thuộc S, ký hiệu e(t) /
∈ S. Xét tại thời
điểm t = t∗ bất kỳ, ta có
E{nS(t∗)e(t∗)} = E{nS(t∗)}E{e(t∗)}
= 0,
(5.13)
nghĩa là nS(t∗) và e(t∗) là độc lập thống kê tại thời điểm t∗. Tổng quát hóa, thành phần nhiễu trong và ngoài không gian S là độc lập thống kê.
Chúng ta sẽ tiến hành biểu diễn tín hiệu nhận r(t) trong không gian tín hiệu mặc dù đã quan sát r(t) /
∈ S. Chiếu r(t) lên hệ cơ sở trực chuẩn với các thành phần rj
,
j = 1, . . . d, được tính như sau
rj =
T
0
r(t)bj(t)dt. (5.14)
Chúng ta ký hiệu rS(t) là thành phần thuộc không gian tín hiệu S của r(t) và được định nghĩa bởi rS(t) =
d
j=1
rjbj(t), (5.15)
và ký hiệu rS(t) ∈ S. Tuy nhiên, một cách tổng quát, r(t) ̸= rS(t), do sự xuất hiện của nhiễu. Do đó, chúng ta biểu diễn lại tín hiệu nhận như sau r(t) = s(t) + n(t)
= s(t) + nS(t) + e(t),
(5.16)
79


![ce-lec trang 90](../assets/ce-lec/p0090.webp)


## Trang 91
<a id="p91"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
bằng cách sử dụng n(t) = nS(t) + e(t). Sau đó, (5.16) được biểu diễn lại r(t) = rS(t) + e(t), (5.17) với rS(t) = s(t) + nS(t). Lưu ý rS(t) thuộc không gian tín hiệu và nó là đủ về mặt thống kê để khôi phục lại s(t).
5.3 Thông tin đầy đủ về mặt thống kê
Từ (5.17), vấn đề của bộ thu được diễn giải như sau: Cho thành phần tín hiệu nhận được rS(t) = s(t) + nS(t), hãy tìm cách khôi phục s(t).
Sự khác biệt duy nhất giữa hai mô hình diễn giải r(t) và rS(t) là sự tồn tại của e(t). Đây là thành phần nhiễu không thuộc không gian tín hiệu S và nó độc lập thống kê với cả s(t) và nS(t). Chúng ta có các quan sát sau: rS(t) chứa thống kê đầy đủ để giải quyết vấn đề xác định tín hiệu truyền đi s(t) trong không gian S; các chiều không gian khác không chứa thông tin có ích mà chỉ chứa nhiễu. Hình 5.2 minh họa trực quan trong không gian 3 chiều mối quan hệ giữa tín hiệu truyền sT
,
nhiễu trong không gian S, nhiễu ngoài e(t) và tín hiệu nhận r(t).
Bây giờ chúng ta đi thiếp lập véc-tơ rời rạc (tín hiệu số) bằng phép chiếu lên hệ cơ sở trực chuẩn của không gian tín hiệu S từ r(t) đảm bảo khôi phục lại tín hiệu truyền đi. Do cả ba véc-tơ trong (5.17) bao gồm rS(t), s(t), và nS(t) thuộc không gian tín hiệu S. Chúng ta sử dụng phép chiếu để viết lại (5.17) dưới dạng véc-tơ rời rạc, cụ thể r = sT + n, (5.18) trong đó, r ∈ R^d là thành phần vector nhận được trong không gian S bằng phép chiếu r(t) lên cơ sở trực chuẩn; sT
∈ M là tín hiệu gửi đi từ bên phát; và n là véc-tơ nhiễu trong không gian S. Về mặt biểu diễn, r = (r1, . . . , rj, . . . rd) với rj được xác định bởi (5.14), n = (n1, . . . , nj, . . . nd) với nj được xác định bởi (5.6). Tương tự sT = (s1, . . . , sj, . . . sd).
Véc-tơ nhận được r trong không gian S có các thành phần được tính bởi: rj =
sj + nj
. Thành phần rj
là các biến ngẫu nhiên Gaussian với các thông tin sau: giá trị kỳ vọng E{rj} = sj
; phương sai σ^2
j
= N0/2. Bên cạnh đó, hai tín hiệu nhận ri và rj với i ̸= j là độc lập thống kê
E{rirj} = E{ri}E[rj]
= sisj,
(5.19)
với lưu ý ri = si + ni
và rj = sj + nj
. Như vậy, từ tín hiệu nhận r(t), véc-tơ r được
80


![ce-lec trang 91](../assets/ce-lec/p0091.webp)


## Trang 92
<a id="p92"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
e(t) Nhiễu ngoài
Hình 5.2: Minh họa 3D mối quan hệ giữa tín hiệu truyền, nhiễu trong/ngoài không gian S và tín hiệu nhận.
thiết kế dễ dàng từ các tín hiệu cơ sở trực chuẩn đã biết và có thể sử dụng để khôi phục tín hiệu số truyền từ bên phát.
5.4 Tiêu chuẩn và lý thuyết ra quyết định
Vấn đề đặt ra là từ r = sT + n nhận được tại bộ thu, chúng ta cần khôi phục lại sT gửi đi từ bên bên phát. Chúng ta đã biết sT về cơ bản là một trong những tín hiệu trong chùm tín hiệu rời rạc được gửi đi. Như vậy, chúng ta cần chọn sR
∈ M là tập
chùm tín hiệu rời rạc ban đầu, sao cho quyết định đúng được đưa ra là thành công với sR = sT
. Tuy nhiên, không phải lúc nào phía thu cũng có thể làm được điều này, do sự tồn tại của nhiễu n. Do bản chất ngẫu nhiên của nhiễu, chúng ta cần có các tiêu chuẩn ra quyết định để xác định sR sử dụng xác suất. Khi đó bài toán trở về tối thiểu hóa xác suất xảy ra lỗi xác định ký hiệu (tín hiệu), được thể hiện trong biểu thức dưới đây
Prs(e) = Pr(sR
̸= sT ). (5.20)
Về bài toán tối ưu, phía thu cần tìm sR có tỉ lệ sai sót thấp nhất với điều kiện véc-tơ tín hiệu nhận r = ρ ρ ρ. Cụ thể, sR = arg min sR
Pr(sR
̸= sT
|r = ρ
ρ
ρ). (5.21)
81


![ce-lec trang 92](../assets/ce-lec/p0092.webp)


## Trang 93
<a id="p93"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
Các phần tiếp theo của chương sẽ thảo luận cách giải bài toán tối ưu (5.21) dựa vào lý thuyết ra quyết định tín hiệu. Đối với một tập hữu hạn các phần tử như chùm tín hiệu rời rạc M, chúng ta cần quyết định khả năng nào, trong một tập các khả năng là đúng. Sau đây là cơ sở lý thuyết về xác suất cho việc đưa ra quyết định.
Một biến ngẫu nhiên X với m giá trị có thể xảy ra với xác suất tiên nghiệm (a priori), Pr(X = x). Tuy nhiên, trong thực tế, chúng ta nhiều khi không quan sát trực tiếp được sự kiện X = x. Thay vào đó, chúng ta quan sát biến ngẫu nhiên Y kết nối với X bởi các xác suất Pr(Y = y|X = x), được gọi là (likelihood - khả năng xảy ra). Khi một phép thử xác suất được thực hiện, chúng ta có hai không gian mẫu x ∈ X và y ∈ Y . Tuy nhiên, người ra quyết định sẽ chỉ quan sát được giá trị của y chứ không phải x. Từ quan sát giá trị của y, chúng ta sẽ xác định xem x mang giá trị nào. Nói cách khác, với giá trị quan sát được y, người quan sát cần ra quyết định d(y) = x′, quyết định này là đúng nếu x′ = x. Ở đây, d(y) là hàm ra quyết định (decision) được xác định dựa trên các tiêu chuẩn sau: tối đa quyết định đúng
Pr(x′ = x) hoặc tối thiểu quyết định sai P(x′ ̸= x).
Ví dụ 5.1. Bộ thu sẽ cần ra quyết định về tín hiệu nhận sR
, không biết trước sT
gửi
đi. Ánh xạ vào xác suât, Khi đó tín hiệu nhận đóng vai trò là y, và tín hiệu gửi đi đóng vai trò là x.
Sau đây, hai tiêu chuẩn quyết định MAP (maximum a posteriori) và ML (maximum likelihood) sẽ được thảo luận với chứng minh sự tương đương.
5.5 Tiêu chuẩn MAP
Xem xét xác suất với X = x và Y = y, tiêu chuẩn MAP có biểu thức như sau d(y) = arg max x
Pr(X = x|Y = y). (5.22)
Việc tối thiểu hóa xác suất để ra quyết định sai Pr(x′ ̸= x) sẽ cho ra cùng lời giải với bài toán xác định x để xác suất đúng cực đại, biết rằng giá trị quan sát được là y. Thật vậy, chúng ta dựa vào chứng minh sau
Pr(X′ ̸= X) =
x y
Pr(X′ ̸= X, X = x, Y = y) (5.23)
=
x y
Pr(X′ ̸= X | X = x, Y = y)Pr(X = x, Y = y) (5.24)
=
x y
Pr(X′(y) ̸= x | X = x, Y = y)Pr(X = x | Y = y)Pr(Y = y) (5.25)
=
y x
1 − δX′(y),x
Pr(X = x | Y = y) Pr(Y = y), (5.26)
82


![ce-lec trang 93](../assets/ce-lec/p0093.webp)


## Trang 94
<a id="p94"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
trong đó (5.23) dựa vào định nghĩa xác suất trong không gian mẫu rời rạc; (5.24) và (5.25) tuân theo định lý Bayes1 về xác suất có điều kiện. Quá trình X′(y) trong
(5.25) thiết lập X′ = X′(Y ) chỉ ra cách đạt được X′ bằng việc quan sát Y đảm bảo
Pr(X′(y) ̸= x | X = x, Y = y) = 1 − δX′(y),x
, (5.27)
với δX′(y),x
là hàm chỉ số Kronecker (Kronecker delta indicator) với δX′(y),x
= 1
nếu X′(y) = x và δX′(y),x
= 0 nếu X′(y) ̸= x. Quá trình lựa chọn X′(y) được định nghĩa như sau
X′(y) = arg min
z
x
(1 − δz,x) Pr(X = x | Y = y). (5.28)
Chúng ta quan sát thấy δz,x = 1 nếu z = x và δz,x = 0 nếu z ̸= x, do đó x
(1 − δz,x) Pr(X = x | Y = y) =
x̸=z
Pr(X = x | Y = y)
= 1 − Pr(X = x | Y = y),
(5.29)
bởi vì
x
Pr(X = x | Y = y) = 1. Do đó, quá trình lựa chọn X′(y) ở (5.28) được biểu diễn lại như sau
X′(y) = arg min
x
(1 − Pr(X = x | Y = y))
= arg max
x
Pr(X = x | Y = y).
(5.30)
và tiêu chuẩn MAP được thiết lập. Thuật toán 1 trình bày ý tưởng thực thi của tiêu chuẩn MAP.
1Với hai sự kiện X và Y có xác suất Pr(X) và Pr(Y ) với Pr(Y ̸= 0), định lý Bayes thiết lập mối quan hệ Pr(X|Y ) = Pr(Y |X)Pr(X)
Pr(Y )
.
83


## Trang 95
<a id="p95"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
Algorithm 1: Tiêu chuẩn MAP
Yêu cầu: Quan sát Y = y, tập hợp X các giá trị có thể của biến ngẫu nhiên
X, xác suất Pr(X = x | Y = y)
Đảm bảo: Giá trị ước lượng x∗ ∈ X cực đại xác suất tiền nhiệm
Khởi tạo: max_prob ← −∞ và x∗ ← rỗng
for x ∈ X do
1. Thiết lập prob ← Pr(X = x | Y = y)
2. if prob > max_prob do
2.1. Gán max_prob ← prob
2.2. Cập nhật x∗ ← x
3. end if
end for
Đầu ra: Giá trị x∗
Hình 5.3: Minh họa trực quan tiêu chuẩn MAP, Mean và Median trên một phân phối xác suất lệch.
Hình 5.3 cho thấy sự khác biệt giữa các giá trị ước lượng phổ biến: MAP chọn giá trị xác suất hậu nghiệm cực đại, Mean là kỳ vọng, và Median là điểm giữa phân phối. Trong các bài toán ra quyết định, MAP thường được ưu tiên khi ta muốn cực đại hóa xác suất chọn đúng.
5.6 Tiêu chuẩn ML
Xem xét xác suất hai biến ngẫu nhiên với X = x và Y = y, tiêu chuẩn ML được phát biểu như sau d(y) = arg max x
Pr(Y = y|X = x). (5.31)
84


![ce-lec trang 95](../assets/ce-lec/p0095.webp)


## Trang 96
<a id="p96"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
Ơ đây ta tiến hành quyết định x′ sao cho xác suất xảy ra giá trị y biết x là cao nhất.
Mặc dù công thức (5.31) có biểu thức đối lập so với công thức của MAP (5.22) về mặt thứ tự điều kiện, nhưng hai công thức này là tương đương. Thật vậy, theo định lý Bayes, ta có
Pr(X = x|Y = y) =
Pr(Y = y|X = x)Pr(X = x)
Pr(Y = y)
(5.32)
Khi tính d(y), chúng ta dễ dàng thiết lập Pr(Y = y) = 1 do biết trước Y = y. Do đó, từ (5.21) và (5.32), chúng ta rút ra d(y) = arg max x
Pr(Y = y|X = x)P(X = x). (5.33)
Giả thiết khi kích thước mẫu đủ lớn, xác suất xuất hiện của mỗi giá trị x trong tập mẫu X được coi là bằng nhau, tức là:
Pr(X = x) =
1
m
. (5.34)
Thay (5.34) vào (5.33), ta thu được tiêu chuẩn ML như sau d(y) = arg max x
Pr(Y = y|X = x). (5.35)
Chú ý, điều kiện các mẫu của X tuân theo phân phối đều là hợp lý khi dữ liệu truyền đủ lớn, do đó mỗi tín hiệu trong chùm tín hiệu có xác suất xuất hiện bằng nhau. Thuật toán 2 trình bày ý tưởng thực thi của tiêu chuẩn ML.
Algorithm 2: Tiêu chuẩn ML
Yêu cầu: Quan sát Y = y, tập hợp X các giá trị có thể của biến ngẫu nhiên
X, xác suất Pr(Y = y | X = x)
Đảm bảo: Giá trị ước lượng x∗ ∈ X cực đại xác suất ML
Khởi tạo: max_prob ← −∞ và x∗ ← rỗng
for x ∈ X do
1. Thiết lập prob ← Pr(Y = y | X = x)
2. if prob > max_prob do
2.1. Gán max_prob ← prob
2.2. Cập nhật x∗ ← x
3. end if
end for
Đầu ra: Giá trị x∗
85


![ce-lec trang 96](../assets/ce-lec/p0096.webp)


## Trang 97
<a id="p97"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
3^2 1 0 1 2 3
X
0.0
0.2
0.4
0.6
0.8
1.0
P(Y=y|X=x)
P(Y=y|X=x)=1
Z
exp
(
(x )2
2 2
)
X N( , 2),Y N( , 2)( =1.0, =0.7)
Tiêu chu n ML
Hàm liên t c P(Y=y|X=x)
MLE: x^* =1.00
Các giá tr r i r c x
Hình 5.4: Minh họa tiêu chuẩn ML
Hình 5.4 cho thấy cách tiêu chuẩn ML chọn giá trị ước lượng x∗: đây là điểm có xác suất điều kiện cao nhất để tạo ra giá trị quan sát y. Khác với MAP, ML không dùng thông tin về phân phối tiên nghiệm P(X) mà giả định các khả năng xuất hiện của x là đồng đều.
5.7 Vấn đề ra quyết định tại bộ thu
Tại bộ thu, chúng ta có biến ngẫu nhiên X là tín hiệu truyền và biến ngẫu nhiên
Y là tín hiệu nhận. Dựa trên hệ thống r = sT + n, sự liên kết giữa r và sT được biểu diễn bằng một hàm mật độ xác suất có điều kiện fr
(ρ
ρ
ρ|sT = si). Với giả sử nhiễu
Gaussian, chúng ta có hàm mật độ xác suất theo phân phối Gaussian với kỳ vọng si và phương sai N0/2 theo mỗi chiều của cơ sở trực chuẩn.
Cơ sở lý thuyết về hàm mật độ xác suất của phân phối Gaussian: Phần này nhằm nhắc lại về hàm mật độ phân bố Gaussian được đề cập ở trên để dẫn dắt trở về với tiêu chuẩn ML. Một biến r ngẫu nhiên tuân theo phân phối Gaussian r ∼ N(µ, σ^2) với kỳ vọng µ và phương sai σ^2. Hàm mật độ xác suất được định nghĩa như sau fr(ρ) =
1
σ
√
2π
exp −
(ρ − µ)^2
2σ^2
. (5.36)
Mở rộng hơn, một cặp biến ngẫu nhiên Gaussian r1, r2 độc lập và đồng nhất, với r1, r2 ∼ N(µ, σ^2). Khi đó, chúng ta có hàm mật độ xác suất đồng thời được định
86


![ce-lec trang 97](../assets/ce-lec/p0097.webp)


## Trang 98
<a id="p98"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
nghĩa
fr1
r2
([ρ1, ρ2]) =
1
√
2πσ
exp −
(ρ1 − µ)^2
2σ^2
×
1
√
2πσ
exp −
(ρ2 − µ)^2
2σ^2
=
1
(
√
2πσ)^2
exp −
(ρ1 − µ)^2 + (ρ2 − µ)^2
2σ^2
.
(5.37)
Điều này cho thấy phân phối đồng thời của hai biến Gaussian cũng tuân theo phân phối Gaussian. Tổng quát, r = (r1, r2, . . . , rd) là một véct-tơ d chiều của các biến ngẫu nhiên Gaussian sẽ có hàm mật độ xác suất fr
(ρ
ρ
ρ|sT = si), Trong đó các biến
ngẫu nhiên rj
có kỳ vọng µ = sij
, phương sai σ^2 = N0/2, và độc lập thống kê nếu i ̸= j. Có hàm mật độ xác suất đồng thời fr
(ρ
ρ
ρ | sT = si) =
1
√
πN0
d
exp −
d
j=1
(ρj − sij)^2
N0
. (5.38)
Áp dụng tiêu chuẩn ML(5.35) cho phân phối Gaussian, với r = ρ ρ ρ = (ρ1, ρ2, . . . , ρd) và tối ưu sR = d(ρ ρ ρ) = arg max s i
∈M
fr
(ρ
ρ
ρ|sT = si) (5.39)
Sử dụng (5.38) vào (5.39), chúng ta có bài toán được viết lại như sau sR
= arg max
si
∈M
1
√
πN0
d
exp −
d
j=1
(ρj − sij)^2
N0
(5.40)
= arg min
si
∈M
d
j=1
(ρj − sij)^2, (5.41)
bởi gì hàm exp(−x) là hàm đơn điệu giảm và các hằng số được loại khỏi bài toán tối ưu. Mặt khác, hàm tính khoảng cách Euclid giữa các véc-tơ trong không gian
R^d như sau
d^2
E
(ρ
ρ
ρ − si) =
d
j=1
(ρj − sij)^2, (5.42)
và bài toán ra quyết định dựa vào tiêu chuẩn ML (5.41) trở thành sR
= arg min
si
∈M
d^2
E
(ρ
ρ
ρ − si). (5.43)
Do đó tiêu chuẩn ML sử dụng cho bài toán truyền tương đương với tiêu chuẩn khoảng cách ngắn nhất xác định bởi (5.43).
87


![ce-lec trang 98](../assets/ce-lec/p0098.webp)


## Trang 99
<a id="p99"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
5.8 Vùng Voronoi
Vùng Voronoi (Voronoi region) là một kỹ thuật phân vùng không gian dựa trên khoảng cách của tín hiệu nhận r = ρ ρ ρ đến các điểm gốc (tâm) là tín hiệu si ∈ M.
Đây là một khái niệm quan trọng trong xử lý tín hiệu và truyền thông. Từ tiêu chuẩn
(5.43), ta định nghĩa vùng (quyết định) Voronoi là tập hợp tất cả các véc-tơ nhận được để quyết định lựa chọn sR = si như sau
V(si) = {ρ
ρ
ρ ∈ R^d | sR = si} (5.44)
Biểu thức (5.44) là vùng Voronoi của tín hiệu si
. Sử dụng tiêu chuẩn ML cho tín
hiệu Gaussian, (5.44) tương đương với
V(si) = {ρ
ρ
ρ ∈ Rd d2
E
(ρ
ρ
ρ − si) ≤ d2
E
(ρ
ρ
ρ − s), ∀s ∈ M} (5.45)
Khi đó, vùng Voronoi cho ta tập hợp của các véc-tơ nhận r = ρ ρ ρ được để đưa ra lựa chọn sR = si và tiêu chuẩn khoảng cách gần nhất giờ đây có thể viết lại thành: với r = ρ ρ ρ, nếu ρ ρ ρ ∈ V(si), chúng ta chọn sR = si
.
Hình 5.5 cho thấy khi áp dụng tiêu chuẩn khoảng cách ngắn nhất, không gian được chia thành các vùng Voronoi ứng với từng tín hiệu si
. Mỗi ranh giới Voronoi
là tập hợp các điểm có khoảng cách bằng nhau đến hai (hoặc nhiều) điểm gốc lân cận. Trong bài toán truyền thông số, vùng Voronoi chính là vùng quyết định, đảm bảo mọi tín hiệu nhận được sẽ được gán về tín hiệu phát gần nhất trong tập M.
a, Voronoi với 2 điểm
S
1
S
2
S
1
S
2
S
3
b, Voronoi với 3 điểm
S
1
S
2
S
3
S
4
c, Voronoi với 4 điểm
Hình 5.5: Minh họa các vùng Voronoi trong không gian 2 chiều
5.9 Tổng kết chương
Trong chương này, chúng ta đã:
- Hiểu rõ nhiệm vụ của bộ thu trong hệ thống truyền thông số và vai trò của quá
88


![ce-lec trang 99](../assets/ce-lec/p0099.webp)


## Trang 100
<a id="p100"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
trình ra quyết định.
- Nắm được tiêu chuẩn MAP và ML, cùng với mối quan hệ giữa chúng qua định lý Bayes.
- Phân tích trường hợp tín hiệu Gaussian, rút ra tiêu chuẩn ML tương đương với việc chọn tín hiệu có khoảng cách Euclid ngắn nhất so với tín hiệu nhận.
- Giới thiệu và mô tả vùng Voronoi, là cách trực quan hóa tiêu chuẩn khoảng cách ngắn nhất trong không gian tín hiệu.
- Sử dụng các ví dụ và hình minh họa để củng cố hiểu biết về các khái niệm trên.
Các kiến thức này là nền tảng cho việc thiết kế và phân tích các bộ thu trong những hệ thống truyền thông số hiện đại, đặc biệt khi áp dụng cho các sơ đồ điều chế và mã hóa tiên tiến.
5.10 Bài tập
5.10.1 Bài tập tự luận
Bài tập 5.1. Trình bày sự khác nhau và mối liên hệ giữa tiêu chuẩn MAP và ML.
Trong trường hợp nào hai tiêu chuẩn này cho kết quả giống nhau?
Bài tập 5.2. Với tín hiệu Gaussian, chứng minh rằng tiêu chuẩn ML tương đương với tiêu chuẩn khoảng cách Euclid ngắn nhất.
Bài tập 5.3. Cho hai biến ngẫu nhiên Gaussian độc lập X1 ∼ N(0, 9) và X2 ∼
N(4, 81). Đặt X = X1 + X2
, thực hiện các yêu cầu sau
a) Tính kỳ vọng E{X}.
b) Tính moment bậc hai E{X^2}.
c) Tính phương sai σ^2
X
.
Bài tập 5.4. Cho biến ngẫu nhiên X ∼ N(0, 1), tính E{X^4}.
Bài tập 5.5. Giả sử tập tín hiệu M = {(−1, 0), (1, 0), (0, 1), (0, −1)}, phương sai nhiễu N0 = 0.5, và tín hiệu nhận được r = (0.2, 0.7). Hãy xác định tín hiệu quyết định theo tiêu chuẩn ML.
Bài tập 5.6. Vẽ vùng Voronoi trong không gian tín hiệu 2 chiều cho tập tín hiệu
M = {(−1, −1), (−1, 1), (1, −1), (1, 1)}.
Bài tập 5.7. Viết chương trình Matlab/Python mô phỏng việc ra quyết định theo tiêu chuẩn ML cho tín hiệu BPSK trong kênh AWGN. Vẽ đồ thị xác suất lỗi bit
(BER) theo Eb/N0
và so sánh với công thức lý thuyết.
Bài tập 5.8. Giải thích ý nghĩa của đường biên trong các sơ đồ Voronoi đối với khả năng phân biệt tín hiệu ở bộ thu. Điều gì xảy ra với hình dạng vùng Voronoi khi
89


## Trang 101
<a id="p101"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
nhiễu tăng?
Bài tập 5.9. Trong thực tế, chất lượng tín hiệu có thể bị suy hao theo khoảng cách và tán xạ bởi hiệu ứng đa đường được mô tả bằng phân bố Rayleigh. Đối với kênh truyền Rayleigh fading, tiêu chuẩn ML có còn tương đương với khoảng cách Euclid ngắn nhất hay không? Giải thích và đề xuất cách điều chỉnh tiêu chuẩn.
5.10.2 Bài tập trắc nghiệm
Câu 5.1. Trong hệ thống truyền thông số qua kênh nhiễu r(t) = s(t) + n(t) tuân theo phân phối Gaussian N(0, σ^2) với σ^2 = N0
2
, bộ thu có nhiệm vụ khôi phục tín
hiệu truyền đi s(t). Khi phân tích trong không gian tín hiệu S sinh bởi cơ sở trực chuẩn B = {bj(t)}d j=1
, điều nào sau đây là đúng?
A. Tín hiệu nhận được r(t) thường không thuộc không gian tín hiệu S (r(t) /
∈ S).
B. Bộ thu có thể chiếu nhiễu n(t) lên cơ sở trực chuẩn B để thu được thành phần nhiễu nS(t) ∈ S, độc lập thống kê với thành phần nhiễu e(t) không thuộc S.
C. Véc-tơ nhận được r (sau khi chiếu r(t) lên B) chứa thông tin đầy đủ để khôi phục tín hiệu truyền đi sT
.
D. Các thành phần nhiễu rời rạc nj
của n độc lập thống kê với nhau và có phương sai σ^2 = N0
2
.
Câu 5.2. Tiêu chuẩn Cực đại Hậu nghiệm (MAP) và Cực đại Khả năng xảy ra
(ML) là hai nguyên lý cơ bản trong lý thuyết ra quyết định tại bộ thu. Chọn những phát biểu đúng:
A. Tiêu chuẩn MAP luôn cho cùng lời giải với bài toán tối thiểu hóa xác suất xảy ra lỗi xác định ký hiệu Pr(sR
̸= sT ).
B. Tiêu chuẩn ML chỉ được sử dụng khi bộ thu biết chính xác phân phối tiên nghiệm Pr(X = x) của các tín hiệu truyền đi.
C. Hai tiêu chuẩn MAP và ML là tương đương và đưa ra cùng một quyết định nếu giả định rằng tất cả các tín hiệu truyền đi si có xác suất xuất hiện Pr(sT = si) bằng nhau.
D. Tiêu chuẩn ML tìm kiếm tín hiệu sR
cực đại hóa xác suất điều kiện Pr(r |
sT = si).
Câu 5.3. Trong hệ thống truyền thông số sử dụng chùm tín hiệu M qua kênh nhiễu trắng cộng Gaussian (AWGN), tiêu chuẩn Cực đại Khả năng xảy ra (ML) trở nên đơn giản hơn. Điều nào sau đây là đúng về tiêu chuẩn ML trong trường hợp này?
A. Tiêu chuẩn ML tương đương với việc chọn tín hiệu sR có khoảng cách Euclid ngắn nhất tới tín hiệu nhận được ρ.
90


![ce-lec trang 101](../assets/ce-lec/p0101.webp)


## Trang 102
<a id="p102"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
B. Công thức tính khoảng cách Euclid giữa tín hiệu nhận ρ = (ρ1, ρ2, . . . , ρd) và tín hiệu mẫu si = (si1, si2, . . . , sid) là d^2
E
(ρ − si) = d
j=1
(ρj − sij)^2.
C. Tiêu chuẩn ML được tối ưu hóa thành sR = arg minsi
∈M d^2
E
(ρ − si).
D. Các thành phần nhiễu rời rạc nj
tuân theo phân phối Gaussian với kỳ vọng µ = 0 và phương sai σ^2 = N0
2
.
Câu 5.4. Sau khi chiếu tín hiệu nhận r(t) lên cơ sở trực chuẩn, ta thu được vector r = sT + n, trong đó sT là vector tín hiệu truyền đi (đã biết) và n là vector nhiễu
Gaussian. Giả sử sT = si
, các thành phần vector nhận rj
có đặc điểm nào sau đây?
A. Thành phần rj
là biến ngẫu nhiên Gaussian với kỳ vọng E[rj] = sij và phương sai σ^2 j
= N0
2
.
B. Hai thành phần nhiễu ni
và nj
(với i ̸= j) là độc lập thống kê.
C. Nếu d là số chiều của không gian tín hiệu, hàm mật độ xác suất đồng thời fr(ρ | sT = si) là tích của d hàm mật độ Gaussian đơn lẻ.
D. Hàm mật độ xác suất đồng thời tỉ lệ thuận với d^2
E
(ρ − si).
Câu 5.5. Vùng Voronoi V (si) là một khái niệm hình học được ứng dụng để trực quan hóa quá trình ra quyết định dựa trên tiêu chuẩn khoảng cách ngắn nhất. Điều nào sau đây là đúng về Vùng Voronoi trong bối cảnh này?
A. Vùng Voronoi V (si) là tập hợp các điểm ρ trong không gian R^d mà tại đó bộ thu ra quyết định chọn sR = si
.
B. Vùng Voronoi V (si) là tập hợp các điểm ρ có khoảng cách Euclid đến tín hiệu mẫu si lớn hơn hoặc bằng khoảng cách đến bất kỳ tín hiệu mẫu nào khác sj
,
với j ̸= i.
C. Ranh giới (boundary) của các vùng Voronoi được xác định bởi các điểm có khoảng cách bằng nhau đến hai hoặc nhiều tín hiệu mẫu lân cận.
D. Tiêu chuẩn quyết định dựa trên Vùng Voronoi có thể viết gọn là: Với r = ρ, nếu ρ ∈ V (si), ta chọn sR = si
.
Câu 5.6. Giả sử tập tín hiệu M = {(−1, 0), (1, 0), (0, 1), (0, −1)}, phương sai nhiễu
N0 = 0.5, và tín hiệu nhận được r = (0.5, 0.4). Hãy xác định tín hiệu quyết định theo tiêu chuẩn ML.
A. (−1, 0)
B. (1, 0)
C. (0, 1)
D. (0, −1)
91


![ce-lec trang 102](../assets/ce-lec/p0102.webp)


## Trang 103
<a id="p103"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
Câu 5.7. Điều nào sau đây mô tả đúng nhất về vai trò của đường biên Voronoi và ảnh hưởng của nhiễu Gaussian trong quá trình ra quyết định ở bộ thu sử dụng tiêu chuẩn khoảng cách ngắn nhất?
A. Đường biên Voronoi dịch chuyển theo độ lớn của nhiễu để đảm bảo tỷ lệ lỗi bit (BER) luôn ở mức tối thiểu.
B. Đường biên Voronoi là ranh giới cố định được xác định bởi vị trí hình học của các điểm tín hiệu mẫu; khi nhiễu tăng, xác suất tín hiệu thu vượt qua đường biên này sẽ tăng.
C. Vùng Voronoi mở rộng ra khi nhiễu tăng, làm tăng khoảng cách tối thiểu dmin giữa các tín hiệu mẫu.
D. Đường biên Voronoi là tập hợp các điểm có xác suất hậu nghiệm Pr(sT
| r)
bằng nhau, và nó luôn bằng không khi nhiễu AWGN tăng lên.
Câu 5.8. Đối với mô hình kênh truyền AWGN, đâu là đại lượng thống kê đầy đủ giúp chúng ta có thể xác định được tín hiệu s(t) từ tín hiệu r(t)?
A. Bản thân tín hiệu thu được r(t)
B. Hình chiếu trực giao của r(t) lên không gian tín hiệu S
C. Cả hai đáp án trên
D. Không có đáp án đúng
Câu 5.9. Xét tập tín hiệu sau đây trên không gian tín hiệu hai chiều:
M = {s1 = (1, 0), s2 = (1, 1), s3 = (0, 1), s4 = (−1, 1), s5 = (−1, 0), s6 = (−1, −1), s7 = (0, −1), s8 =
Phát biểu nào sau đây là chính xác?
A. V (s4) ⊆ {(x, y) ∈ R^2 : x ≤ −1
2
, y ≥ 1
2
}
B. V (s2) ⊆ {(x, y) ∈ R^2 : x ≥ 0, y ≥ 0}
C. V (s4) ⊆ {(x, y) ∈ R^2 : −1 ≤ x ≤ 0, 0 ≤ y ≤ 1}
D. V (s4) ⊆ {(x, y) ∈ R^2 : (x + 1)^2 + (y − 1)^2 ≤ 1}
Câu 5.10. Giả sử tín hiệu gửi đi nằm trong tập tín hiệu:
M = {s1 = (1, 0), s2 = (
√
2
2
,
√
2
2
), s3 = (0, 1), s4 = (−
√
2
2
,
√
2
2
), s5 = (−1, 0), s6 = (−
√
2
2
, −
√
2
2
), s7 = (0,
Tín hiệu được gửi đi qua kênh AWGN, phương sai nhiễu N0 = 0.5 và tín hiệu nhận được là r = (0.2, 0.7). Tín hiệu quyết định theo tiêu chuẩn ML là:
A. s3 = (0, 1)
92


![ce-lec trang 103](../assets/ce-lec/p0103.webp)


## Trang 104
<a id="p104"></a>

CHƯƠNG 5. LÝ THUYẾT RA QUYẾT ĐỊNH
B. s2 =
√
2
2
,
√
2
2
C. s4 = −
√
2
2
,
√
2
2
D. s1 = (1, 0)
Câu 5.11. Xét tập tín hiệu sau đây trên không gian tín hiệu 1 chiều:
M = {s1 = +α, s2 = −α}, α > 0.
Phát biểu nào sau đây là chính xác?
A. V (s2) ⊆ {x ∈ R : x ≥ 0}
B. V (s2) ⊆ {x ∈ R : x ≤ 0}
C. V (s2) ⊆ {x ∈ R : x ≥ α}
D. V (s2) ⊆ {x ∈ R : x ≤ −α}
Câu 5.12. Xét mô hình kênh truyền Rayleigh fading đơn giản có dạng:
r(t) = h · s(t) + n(t),
trong đó h ∈ (0, 1) là hệ số fading Rayleigh, biểu diễn sự suy hao ngẫu nhiên của tín hiệu do môi trường truyền. Phát biểu nào sau đây là đúng?
A. Giả sử kênh truyền không có nhiễu, tín hiệu nhận được r(t) có biên độ nhỏ hơn tín hiệu đã truyền s(t).
B. Giả sử kênh truyền không có nhiễu, nếu s(t) là tín hiệu năng lượng thì tín hiệu nhận được r(t) cũng là tín hiệu năng lượng và có năng lượng ít hơn so với s(t).
C. Giả sử n(t) là nhiễu Gaussian với kỳ vọng bằng 0 và phương sai bằng^N0
2
, khi
đó tiêu chuẩn ML vẫn tương đương với việc tìm tín hiệu s sao cho dE(r, s) nhỏ nhất.
D. Tỷ lệ nhiễu trên tín hiệu (SNR) của mô hình kênh truyền Rayleigh fading luôn lớn hơn SNR của kênh truyền AWGN với cùng loại nhiễu.
93


![ce-lec trang 104](../assets/ce-lec/p0104.webp)


## Trang 105
<a id="p105"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
6.1 Bộ thu theo không gian tín hiệu . . . . . . . . . . . . . . . . . 94
6.2 Bộ thu phối hợp . . . . . . . . . . . . . . . . . . . . . . . . . 97
6.3 Thiết kế bộ thu hoàn chỉnh theo thời gian . . . . . . . . . . . 99
6.4 Bộ thu hoàn chỉnh theo thời gian với bộ lọc phối hợp . . . . . 100
6.5 Bộ thu tương quan . . . . . . . . . . . . . . . . . . . . . . . . 103
6.6 So sánh các bộ thu . . . . . . . . . . . . . . . . . . . . . . . . 105
6.7 Tổng kết chương . . . . . . . . . . . . . . . . . . . . . . . . . 106
6.8 Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 106
Tín hiệu thu được sau quá trình truyền tin có thể bị ảnh hưởng bởi nhiễu và chúng ta đã đề xuất mô hình toán học cũng như cách giải quyết cho bài toán này.
Dựa trên lý thuyết quyết định, tiêu chuẩn quyết định ML và MAP cùng với phương án giải quyết vấn đề khôi phục tín hiệu ban đầu qua cực tiểu khoảng cách Euclide giữa các véc-tơ tín hiệu trong không gian tín hiệu hay vùng Voronoi của tập các tín hiệu truyền đi ban đầu. Áp dụng lý thuyết đã được đưa ra ở chương trước, chương này sẽ tập trung vào xây dựng bộ thu về mặt thiết kế hệ thống.
6.1 Bộ thu theo không gian tín hiệu
Tập hợp tín hiệu {s1(t), . . . , si(t), . . . , sm(t)} xác định trên [0, T] là các tín hiệu được dùng để tạo nên dạng sóng truyền và M = {s1(t), . . . , si(t), . . . , sm(t)} là chùm tín hiệu. Tại phía thu, tín hiệu cần khôi phục sẽ chỉ nằm trong không gian tín hiệu nên ta sẽ xây dựng bộ thu theo không gian tín hiệu. Giả sử, chúng ta có cơ sở trực chuẩn B = {b1(t), ..., bi(t), . . . , bd(t)} dùng để xây dựng các tín hiệu trong chùm tín hiệu. Giả sử tín hiệu nhận được là ρ(t) với 0 ≤ t < T, bộ thu theo không gian tín hiệu có thể được xây dựng qua các bước sau:
1. Thực hiên d phép chiếu lên d véc-tơ cơ sở của cơ sở trực chuẩn như sau ρj =
T
0
ρ(t)bj(t)dt, ∀j = 1, . . . , d. (6.1)
Có thể thấy, việc xây dựng bộ thu như trên cần có sự tính toán phép tính tích phân. Một phương pháp để giải quyết vấn đề này chính là sử dụng các bộ tích phân như trong Hình 6.1. Cụ thể, tín hiệu ρ(t) và bj(t) được đi qua bộ nhân để lấy kết quả, rồi sau đó đi qua bộ tích phân để thu được giá trị vô hướng ρj
.
Thực hiện quá trình này của ρ(t) với d tín hiệu trong cơ sở trực chuẩn B, chúng ta sẽ thu được véc-tơ rời rạc ρ ρ ρ = (ρ1, ..., ρj, ..., ρd).
94


![ce-lec trang 105](../assets/ce-lec/p0105.webp)


## Trang 106
<a id="p106"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
Hình 6.1: Bộ tích phân
2. Giả thiết véc-tơ nhận được bên thu ρ ρ ρ = (ρ1, ..., ρj, ..., ρd) sử dụng để chọn sR
∈ M theo tiêu chuẩn ML tức là tìm tín hiệu có khoảng cách Euclide tối thiểu khi nhiễu theo phân phối Gaussian hay vùng Voronoi như Hình 6.2. Cụ thể, phía thu tính khoảng cách giữa ρ ρ ρ và của các tín hiệu trong chùm tín hiệu để xác đinh tín hiệu khôi phục sR
. Nếu sR = sT
là tín hiệu đã truyền đi từ bên
phát, chúng ta ghi nhận quá trình khôi phục tín hiệu thành công.
Hình 6.2: Áp dụng tiêu chuẩn ML để chọn sR
∈ M
3. Với tín hiệu sR
, chúng ta tiến hành khôi phục lại véc-tơ thông tin nhị phân uR thông qua ánh xạ ngược như sau uR = e^(−1)(sR), (6.2) và được minh họa trong Hình 6.3. Lưu ý, chúng ta gọi quá trình này là ánh xạ ngược bởi vì các bước thực thi được thực thi ngược lại của quá trình gán nhãn nhị phân ở bên phát.
Kết hợp ba bước trên chúng ta thu được một sơ đồ bộ thu hoàn chỉnh như
Hình 6.4. Đây là một cấu trúc phổ biến trong các hệ thống thông tin số. Bộ thu
95


![ce-lec trang 106](../assets/ce-lec/p0106.webp)


## Trang 107
<a id="p107"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
Hình 6.3: Ánh xạ ngược
này hoạt động dựa trên nguyên lý so sánh độ tương quan giữa tín hiệu thu được và các tín hiệu cơ sở đã biết. Cụ thể, tín hiệu thu được sẽ được nhân lần lượt với từng véc-tơ cơ sở trực chuẩn b1(t), . . . , bj(t), . . . , bd(t), sau đó đưa qua các bộ tích phân trong khoảng thời gian [0, T] để tính toán độ tương quan thông qua thực hiện phép chiếu. Kết quả của quá trình này là các giá trị ρ1, . . . , ρj, . . . , ρd
, phản ánh mức độ
tương đồng giữa tín hiệu nhận và từng véc-tơ cơ sở trực chuẩn. Các giá trị này sau đó được đưa vào khối quyết định, nơi lựa chọn tín hiệu đã truyền đi thông qua mối quan hệ với tín hiệu thu trong không gian tín hiệu. Việc quyết định có thể được thực hiện theo hai phương pháp: dựa trên khoảng cách tối thiểu hoặc phân vùng
Voronoi. Cuối cùng, tín hiệu quyết định được đưa qua một khối ánh xạ ngược để khôi phục lại dữ liệu gốc.
Bộ thu tích phân có ưu điểm là tối ưu theo tiêu chí ước lượng cực đại khả năng xảy ra trong môi trường nhiễu trắng. Bộ thu được ứng dụng hiệu quả trong nhiều sơ đồ điều chế như ASK, PSK, FSK và QAM. Tuy nhiên, để đạt hiệu suất cao, bộ thu cần đảm bảo đồng bộ chính xác về thời gian và pha với tín hiệu phát. Sơ đồ này thể hiện rõ ràng tính trực quan và hiệu quả trong việc ra quyết định chính xác khi thu tín hiệu số bị ảnh hưởng bởi nhiễu.
Hình 6.4: Sơ đồ hoàn chỉnh của bộ thu tích phân
96


![ce-lec trang 107](../assets/ce-lec/p0107.webp)


## Trang 108
<a id="p108"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
6.2 Bộ thu phối hợp
Thay vì tính trực tiếp tích phân sử dụng bộ tích phân, các kĩ thuật xử lí tín hiệu khác có thể dùng để thay thế cho việc tính tích phân. Bộlọc phối hợp (Matched
Filter) thực hiện phép tích phân tương đương bằng cách đưa tín hiệu đầu vào đi qua bộ lọc có đáp ứng xung phù hợp.
Cơ sở lý thuyết: Cho một bộ lọc với đáp ứng xung h(t), tín hiệu đầu ra y(t) được xác định bởi tín hiệu đầu vào x(t) như sau y(t) = x(t) ⊗ h(t)
=
+∞
−∞
x(τ)h(t − τ)dτ,
(6.3)
với ⊗ là phép toán tích chập. Từ định nghĩa về lọc tín hiệu trong miền liên tục, bộ lọc phối hợp có thể được định nghĩa như sau: giả sử tín hiệu đầu vào bộ lọc là tín hiệu nhận được ρ(t) và đáp ứng xung của bộ lọc xây dựng dựa trên véc-tơ cơ sở trực chuẩn h(t) = bj(T − t). Áp dụng (6.3), tín hiệu đầu ra của bộ lọc phối hợp được định nghĩa như sau y(t) =
+∞
−∞
ρ(τ)h(t − τ)dτ
=
+∞
−∞
ρ(τ)bj(T − t + τ)dτ.
(6.4)
Bây giờ, chúng ta giả thiết tín hiệu y(t) được lấy mẫu tín hiệu đầu ra tại thời điểm t = T, nghĩa là y(t = T) =
+∞
−∞
ρ(τ)bj(τ)dτ
=
T
0
ρ(τ)bj(τ)dτ
= ρj.
(6.5)
Tại thời điểm t = T giá trị đầu ra của bộ lọc bằng với giá trị của phép tích phân của tín hiệu cần tính tại thời điểm đó. Do vậy, có thể sử dụng giá trị bộ lọc ở thời điểm này để thay thế cho phép tính tích phân. Mô hình bộ lọc phối hợp được minh họa trong Hình 6.5. Trong hình, một bộ lấy mẫu sẽ được thực hiên sau T đơn vị thời gian, biểu diễn cho việc lấy giá trị y(t) tại thời điểm T hay chính là giá trị y(T).
97


![ce-lec trang 108](../assets/ce-lec/p0108.webp)


## Trang 109
<a id="p109"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
Hình 6.5: Bộ lọc phối hợp thực hiện phép chiêu ρ(t) lên véc-tơ cơ sở bj
(t).
Sử dụng bộ lọc phối hợp cho chúng ta một phương án thay thế các bộ tích phân bằng cách sử dụng cơ sở trực chuẩn để định nghĩa đáp ứng xung của bộ lọc. Bằng cách đưa tín hiệu ρ(t) qua bộ lọc có đáp ứng xung h(t) = bj(T − t) ta thu được đầu ra trung gian y(t). Lấy mẫu giá trị đầu ra y(t) tại t = T sẽ thu được kết quả của phép chiếu ρj như bộ tích phân. Thay thế bộ tích phân bởi bộ lọc phối hợp vào bộ thu ta thu được một sơ đồ hoàn chỉnh như Hình 6.6.
Hình 6.6: Sơ đồ hoàn chỉnh với bộ lọc phối hợp.
Trong xử lý tín hiệu, việc sử dụng bộ lọc phối hợp thay cho bộ tích phân mang lại nhiều lợi ích, đặc biệt trong các hệ thống thông tin số. Trước hết, bộ lọc phối hợp là bộ lọc tuyến tính tối ưu theo tiêu chí cực đại tỉ số tín hiệu trên nhiễu (SNR) tại thời điểm lấy mẫu, trong môi trường có nhiễu Gaussian. Điều này giúp nâng cao khả năng phát hiện tín hiệu chính xác hơn so với bộ tích phân, vốn chỉ thực hiện phép tích phân (cộng theo thời gian) mà không quan tâm đến hình dạng tín
98


![ce-lec trang 109](../assets/ce-lec/p0109.webp)


## Trang 110
<a id="p110"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
hiệu. Đáp ứng xung của bộ lọc được thiết kế là phiên bản đối xứng thời gian và liên hợp phức của các véc-tơ cơ sở, tạo ra xung đầu ra có biên độ cực đại đúng vào thời điểm lấy mẫu, từ đó tăng độ chính xác trong quá trình giải điều chế. Không giống như bộ tích phân chỉ đặc biệt phù hợp với các tín hiệu dạng xung hình chữ nhật, bộ lọc phối hợp có thể xử lý hiệu quả với các dạng xung bất kỳ, giúp giảm nhiễu liên ký hiệu và tương thích tốt với các hệ thống truyền thông hiện đại. Ngoài ra, bộ lọc phối hợp còn tương đương với phép tương quan giữa tín hiệu nhận và tín hiệu cơ sở trong không gian tín hiệu, điều này đặc biệt hữu ích trong các ứng dụng như radar, sonar hoặc các hệ thống nhận dạng mẫu. Nhờ các đặc điểm ưu việt trên, bộ lọc phối hợp được xem là lựa chọn tối ưu trong các bộ thu tín hiệu số, vượt trội hơn hẳn so với bộ tích phân trong các môi trường thực tế có nhiễu và tín hiệu phức tạp.
6.3 Thiết kế bộ thu hoàn chỉnh theo thời gian
Sơ đồ bộ thu không gian tín hiệu đã được xây dựng theo hai cách sử dụng bộ tích phân hay bộ lọc phối hợp. Tuy vậy tín hiệu ρ(t) ở phần trên mới chỉ được xét trong chu kỳ đầu tiên [0, T]. Vậy, giống như chu kì đầu tiên, liệu sơ đồ bộ thu đã được xây dựng có thể áp dựng được cho toàn bộ các chu kỳ khác của tín hiệu? Ở phần này, bộ thu hoàn chỉnh theo không gian tín hiệu đã đề xuất ở phần trước sẽ được mở rộng cho toàn bộ các chu kì còn lại của tín hiệu.
Từ trước đến giờ, chúng ta tập trung vào chu kỳ đầu tiên [0, T] ở các khía cạnh sau: thứ nhất chùm tín hiệu M = {s1(t), . . . , si(t), . . . , sm(t)} được xây dựng bởi các
tín hiệu trên miền xác định [0, T]; thứ hai cơ sở trực chuẩn B = {b1(t), ..., bi(t), ..., bd(t)}
được xây dựng bởi các tín hiệu trên miền xác định [0, T]; thứ ba các phép chiếu tín hiệu nhận lên cơ sở trực chuẩn thực tế được xác định ρj = ρj[0] =
T
0
ρ(t)bj(t)dt, (6.6)
và định nghĩa cho chu kỳ đầu tiên của tín hiệu. Do đó, các chu kỳ khác thì tín hiệu sẽ được xử lý thế nào? Đề trả lời câu hỏi đó ta sẽ lấy ví dụ về chu kỳ thứ hai với khoảng thời gian t ∈ [T, 2T]. Các tín hiệu được sử dụng trong tính toán ở chu kỳ này tương tự tín hiệu trong chùm tín hiệu M, nhưng dịch đi một chu kỳ T. Cụ thể, chùm tín hiệu M′
= {s′
1
(t), . . . , s′
i
(t), . . . , s′
m
(t)} gồm các tín hiệu trong miền xác
định [T, 2T] được xác định như sau:
s′
i
= si(t − T), ∀i = 1, . . . m. (6.7)
Nói cách khác, dựa trên chùm tín hiệu M = {s1(t), . . . , si(t), . . . , sm(t)}, dịch chúng đi T đơn vị thời gian, ta thu được M′ . Dựa trên cơ sở trực chuẩn và phép chiếu
99


![ce-lec trang 110](../assets/ce-lec/p0110.webp)


## Trang 111
<a id="p111"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
trong chu kì đầu tiên dịch đi T đơn vị thời gian, ta thu được cơ sở trực chuẩn
B′
= {b′
1
(t), . . . , b′
i
(t), . . . , b′
d
(t)} với
b′
i
= bi(t − T), ∀i = 1, . . . , d. (6.8)
Sau đó các phép chiếu của tín hiệu nhận ở chu kỳ thứ hai lên cơ sở trực chuẩn được thực hiện như sau ρj[1] =
2T
T
ρ(t)b′
j
(t)dt, (6.9)
với chỉ số [1] ngụ ý chúng ta đang làm việc ở chu kỳ [T, 2T].
Mở rộng ra trường hợp tổng quát, tại chu kỳ n trong khoảng thời gian [nT, (n +
1)T], chùm tín hiệu sẽ là M dịch đi các khoảng nT đơn vị thời gian tương ứng. Do đó, ta có chùm tín hiệu M′
= {s′
1
(t), . . . , s′
i
(t), . . . , s′
m
(t)} với
s′
i
= si(t − nT), ∀i = 1, . . . , m. (6.10)
Cơ sở trực chuẩn B′
= {b′
1
(t), . . . , b′
i
(t), . . . , b′
d
(t)} với các thành phần
b′
i
= bi(t − nT), ∀i = 1, . . . , d. (6.11)
Sau đó, các phép chiếu trong khoảng thời gian [nT, (n + 1)T] được thiết lập ρj[n] =
(n+1)T
nT
ρ(t)b′
j
(t)dt, (6.12)
với chỉ số [n] cho biết bộ thu đang làm việc tại chu kỳ n.
6.4 Bộ thu hoàn chỉnh theo thời gian với bộ lọc phối hợp
Tại khoảng thời gian [nT, (n+1)T], đầu ra của bộ lọc được lấy mẫu tại thời điểm t = (n + 1)T như sau y(t = (n + 1)T) =
+∞
−∞
ρ(τ)bj(τ − nT)dτ
=
(n+1)T
nT
ρ(τ)bj(τ − nT)dτ
= ρj[n].
(6.13)
So sánh với (6.12), giá trị bộ lọc tại thời điểm t = (n+1)T chính là phép chiếu ρj[n] của tín hiệu ρ(t) lên tín hiệu trong cơ sở trực chuẩn định nghĩa trong chu kỳ này.
100


![ce-lec trang 111](../assets/ce-lec/p0111.webp)


## Trang 112
<a id="p112"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
Nói cách khác, bộ lọc phối hợp cho phép tính các phép chiếu ρj[n] không chỉ cho chu kỳ đầu tiên mà còn cho chu kỳ bất kỳ được định nghĩa trong khoảng thời gian
[nT, (n + 1)T]. Giá trị phép chiếu ρj[n] của tín hiệu ρ(t) trong chu kì [nT, (n + 1)T] có thể được tính qua việc lấy giá trị đầu ra của bộ lọc phối hợp tại thời điểm tương ứng là bội số của chu kỳ T. Tổng quát lại, việc tính trực tiếp phép chiếu sử dụng tích phân có thể được thay thế bằng việc sử dụng bộ lọc phối hợp và lấy mẫu giá trị đầu ra của bộ lọc theo tần số R = 1/T, tai thời điểm t = (n + 1)T. Tương tự như sơ đồ bộ thu với bộ lọc phối hợp cho chu kì đầu tiên, ta có sơ đồ bộ thu hoàn chỉnh như minh họa tại Hình 6.7.
Hình 6.7: Bộ thu hoàn chỉnh với bộ lọc phối hợp trong trường hợp tổng quát.
Một vấn đề cần quan tâm là đồng bộ ký tự để xác định thời điểm lấy mẫu cho bộ lọc phối hợp. Như chúng ta đã biết, một chuỗi dữ liệu nhị phân được đặc trưng bởi tốc độ dòng bit Rb
. Mỗi tín hiệu ở một chu kỳ xử lý sẽ tương ứng với tổng số k bit dữ liệu và tồn tại trong khoảng thời gian T = kTb
. Sau đó, tốc độ truyền ký hiệu
được xác định R = 1/T.
Ví dụ 6.1. Cho chùm tín hiệu có m = 4 tín hiệu và mỗi ký hiệu có k = log2 m = 2 bits. Bốn ký hiệu nhị phân truyền đi theo quá trình gián nhãn là (00), (01), (10), và
(11). Các ký hiệu này được truyền đi với tần suất
R =
1
T
=
Rb
k
=
Rb
2
. (6.14)
Tại bộ thu, đầu ra của của bộ lọc cũng phải được lấy mẫu với tần suất R. Lưu ý, giá trị danh nghĩa của R là đã biết, nhưng giá trị thực tế thì không phải chính xác như vậy do liên quan đến yếu tố về giới hạn về việc không lý tưởng của phần cứng.
Trong thực tế rất khó để tạo ra các bộ tạo dao động (oscillators) ở máy phát và máy
101


![ce-lec trang 112](../assets/ce-lec/p0112.webp)


## Trang 113
<a id="p113"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
thu cho giá trị giống hệt nhau về tốc độ ký hiệu R. Do vậy ta cần khôi phục lại tốc độ lấy mẫu chính xác từ tín hiệu nhận được. Bộ lọc phối hợp phải được lấy mẫu chính xác tại thời điểm t = (n + 1)T. Do đó, thông tin tham chiếu thời gian phải được định nghĩa dựa trên chu kỳ lấy mẫu ký hiệu T.
Một tiêu chí kỹ thuật quan trọng chính là việc đồng bộ ký hiệu. Cụ thể, bắt đầu từ tín hiệu nhận được, tốc độ ký hiệu và pha của tín hiệu phải được khôi phục lại chính xác. Việc đồng bộ kí tự là điều quan trọng để tính chính xác các phép chiếu và phát hiện tín hiệu truyền. Hình 6.8 minh họa đồng bộ ký hiệu sử dụng bộ lọc phối hợp và tín hiệu xung chữ nhật trong trường hợp không có nhiễu.
Hình 6.8: Đồng bộ kí hiệu trong trường hợp không nhiễu
Đối với sự xuất hiên của nhiễu trắng như Hình 6.9, đồng bộ ký hiệu dựa vào tín hiệu thu có thể sẽ trở nên phức tạp hơn nhiều do méo dạng tín hiệu.
Hình 6.9: Đồng bộ kí hiệu với kênh truyền AWGN
102


![ce-lec trang 113](../assets/ce-lec/p0113.webp)


## Trang 114
<a id="p114"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
Mặc dù bộ thu sử dụng bộ lọc phối hợp được đánh giá là tối ưu trong việc phát hiện tín hiệu dưới tác động của nhiễu trắng, song trong thực tế triển khai, cấu trúc này vẫn tồn tại một số nhược điểm kỹ thuật đáng lưu ý. Trước hết, bộ thu phối hợp yêu cầu phải biết chính xác một số đặc tính của tín hiệu phát, bao gồm dạng xung, pha và thời điểm truyền. Bất kỳ sai lệch nào về thời gian hoặc pha đều làm giảm hiệu quả của bộ lọc, do biên độ đầu ra đạt cực đại khi tín hiệu thu trùng khớp hoàn toàn với đáp ứng xung bộ lọc xây dựng dựa trên cơ sở trực chuẩn. Do đó, hệ thống cần đảm bảo khả năng đồng bộ thời gian cao, điều này làm tăng độ phức tạp trong thiết kế và điều khiển.
Ngoài ra, bộ lọc phối hợp chỉ tối ưu trong môi trường có nhiễu trắng Gaussian;
khi môi trường truyền bị ảnh hưởng bởi nhiễu màu, fading, hoặc các biến dạng do kênh đa đường, đa người dùng, hiệu suất của bộ lọc phối hợp sẽ suy giảm đáng kể. Trong những trường hợp này, các kỹ thuật lọc thích nghi hoặc cân bằng kênh thường được kết hợp để cải thiện hiệu quả. Hơn nữa, so với bộ tích phân đơn giản, bộ lọc phối hợp có độ phức tạp tính toán cao hơn, do yêu cầu thực hiện phép lọc với tín hiệu đảo thời gian, đặc biệt đối với các xung có dạng phi chuẩn. Điều này dẫn đến chi phí xử lý tăng và đòi hỏi phần cứng mạnh hơn. Cuối cùng, trong các hệ thống mà tín hiệu phát thay đổi liên tục hoặc không thể xác định trước, bộ lọc phối hợp trở nên kém hiệu quả hoặc không khả thi để triển khai. Vì vậy, dù có nhiều ưu điểm vượt trội, việc sử dụng bộ lọc phối hợp cần được cân nhắc kỹ lưỡng trong bối cảnh ứng dụng thực tế.
6.5 Bộ thu tương quan
Bên cạnh hai sơ đồ bộ thu theo không gian tín hiệu dựa vào cơ sở trực chuẩn, chúng ta có thể được xây dụng theo một cách tiếp cận khác gọi là bộ thu tương quan
(correlation receiver). Bộ thu tương quan được xây dựng từ việc thay thế phương pháp tính phép chiếu sử dụng tích phân. Phép chiếu tích phân sẽ được thay thế bằng phép tính giá trị tương quan. Bắt đầu từ tiêu chuẩn tối thiểu hóa xác suất lỗi sử dụng khoảng cách Euclid sR = arg min si
∈M
d^2
E
(ρ
ρ
ρ, si). (6.15)
103


![ce-lec trang 114](../assets/ce-lec/p0114.webp)


## Trang 115
<a id="p115"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
Xem xét cụ thể hơn khoảng cách giữa tín hiệu nhận ρ ρ ρ và tín hiệu si như sau d^2
E
(ρ
ρ
ρ, si) =
d
j=1
(ρj − sij)^2
=
d
j=1
ρ^2
j
+
d
j=1
s^2
ij
− 2
d
j=1
ρjsij,
(6.16)
với lưu ý ρ
ρ
ρ = (ρ1, . . . , ρd) và si = (si1, . . . , sid). Thay (6.16) vào (6.15), chúng ta thu được kết quả sau sR = arg min si
∈M
d^2
E
(ρ
ρ
ρ, si)
= arg min
si
∈M
d
j=1
ρ^2
j
+
d
j=1
s^2
ij
− 2
d
j=1
ρjsij .
(6.17)
Bởi vì arg min
si
∈M
d^2
E
(ρ
ρ
ρ, si) không phụ thuộc ρj, ∀j, (6.17) được tối giản như sau sR = arg min si
∈M
d
j=1
s^2
ij
− 2
d
j=1
ρjsij
= arg max
si
∈M
d
j=1
ρjsij −
1
2
d
j=1
s^2
ij
.
(6.18)
Lưu ý rằng năng lượng của tín hiệu si
được tính Esi
= d
j=1
s^2
ij
, (6.18) được diễn
đạt lại như sau
sR = arg max
si
∈M
d
j=1
ρjsij −
1
2
Esi
. (6.19)
Bây giờ xem xét phép chiếu tín hiệu nhận ρ(t) lên tín hiệu si(t) trong chùm tín hiệu
T
0
ρ(t)si(t)dt (a)
=
T
0
ρ(t)
d
j=1
sijbj(t) dt
=
d
j=1
sij
T
0
ρ(t)bj(t)dt
(b)
=
d
j=1
sijρj,
(6.20)
với (a) sử dụng định nghĩa không gian tín hiệu; (b) sử dụng phép chiếu của tín hiệu nhận lên véc-tơ cơ sở. Kết quả trong (6.20), là giá trị tương quan giữa tín hiệu
104


![ce-lec trang 115](../assets/ce-lec/p0115.webp)


## Trang 116
<a id="p116"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
nhận được ρ(t) và tín hiệu si(t) thuộc chùm tín hiệu định nghĩa ở bên phát. Kết hợp
(6.19) và (6.20), chúng ta có tiêu chuẩn ML dựa trên giá trị tương quan như sau sR = arg max si
∈M
T
0
ρ(t)si(t)dt −
1
2
Esi
(6.21)
. Từ cơ sở lý thuyết trên, chúng ta xây dựng sơ đồ bộ thu tương quan như Hình 6.10.
Bộ thu tương quan là một cấu trúc quan trọng trong hệ thống thông tin số, đặc biệt
Hình 6.10: Bộ thu tương quan
được sử dụng để phát hiện tín hiệu trong môi trường có nhiễu. Nguyên lý hoạt động của bộ thu tương quan dựa trên việc đo độ tương đồng (tương quan) giữa tín hiệu thu và các tín hiệu mẫu trong chùm tín hiệu đã biết tương ứng với từng ký hiệu truyền. Mỗi tín hiệu mẫu này đại diện cho một tín hiệu đã được điều chế tại phía phát. Cụ thể, bộ thu thực hiện phép nhân giữa tín hiệu thu ρ(t) và từng tín hiệu mẫu si(t), sau đó thực hiện phép tích phân trong chu kỳ của tín hiệu. Kết quả của phép tích phân chính là giá trị tương quan giữa tín hiệu thu và tín hiệu mẫu. Tín hiệu mẫu nào cho kết quả tương quan lớn nhất sẽ được chọn là tín hiệu đã được truyền.
Quá trình này có thể được thực hiện lần lượt với tất cả các mẫu tín hiệu trong chùm tín hiệu, hoặc tối ưu hơn bằng cách sử dụng cấu trúc véc-tơ và các phép nội suy.
6.6 So sánh các bộ thu
Tại mỗi chu kỳ tín hiệu, bộ thu sử dụng bộ lọc phối hợp cần định nghĩa d đáp ứng xung và một bộ quyết định dựa trên khoảng cách Euclid. Trong khi đó, bộ thu tương quan cần dùng m bộ tương quan (m ≥ d) và một bộ quyết định dựa trên giá trị ML lớn nhất. Về mặt toán học, bộ thu tương quan được xem là tương đương với bộ thu sử dụng bộ lọc phối hợp, vì cả hai đều cho kết quả tối ưu theo tiêu chí cực đại xác suất đúng (maximum likelihood) trong môi trường có nhiễu Gaussian. Tuy
105


![ce-lec trang 116](../assets/ce-lec/p0116.webp)


## Trang 117
<a id="p117"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
nhiên, sự khác biệt chính nằm ở cách triển khai: bộ lọc phối hợp sử dụng bộ lọc tuyến tính trong miền thời gian, trong khi bộ thu tương quan thực hiện phép nhân và tích phân trực tiếp với từng tín hiệu mẫu trong chùm tín hiệu.
Bộ thu tương quan có ưu điểm là trực quan, dễ hiểu và có thể áp dụng cho nhiều loại tín hiệu điều chế khác nhau. Tuy nhiên, trong thực tế, khi số lượng tín hiệu mẫu lớn hoặc tín hiệu quá dài, việc thực hiện phép tương quan trực tiếp sẽ đòi hỏi nhiều tài nguyên tính toán. Vì vậy, trong các hệ thống hiện đại, bộ thu tương quan thường được triển khai dưới dạng tín hiệu số và tối ưu bằng phần mềm hoặc phần cứng chuyên dụng.
6.7 Tổng kết chương
Trong chương này, chúng ta đã chuyển từ lý thuyết không gian tín hiệu sang các kiến trúc bộ thu cụ thể trong hệ thống thông tin số. Các nội dung chính gồm:
- Xây dựng bộ thu theo không gian tín hiệu, thực hiện phép chiếu tín hiệu nhận lên cơ sở trực chuẩn để quyết định ký hiệu.
- Triển khai phép chiếu bằng hai phương pháp: sử dụng bộ tích phân và sử dụng bộ lọc phối hợp, trong đó bộ lọc phối hợp tối ưu SNR tại thời điểm lấy mẫu trong môi trường AWGN.
- Mở rộng kiến trúc bộ thu cho nhiều chu kỳ ký hiệu và xử lý vấn đề đồng bộ ký hiệu.
- Giới thiệu bộ thu tương quan như một cách tiếp cận trực tiếp từ tín hiệu nhận với các tín hiệu mẫu, và phân tích mối quan hệ tương đương với bộ lọc phối hợp.
- So sánh ưu, nhược điểm và điều kiện ứng dụng của từng loại bộ thu.
Những kiến thức này đóng vai trò quan trọng trong thiết kế và tối ưu hóa bộ thu tín hiệu số, giúp lựa chọn cấu trúc phù hợp với điều kiện kênh truyền và yêu cầu hệ thống.
6.8 Bài tập
6.8.1 Bài tập tự luận
Bài tập 6.1. Cho tín hiệu s(t) được định nghĩa như sau s(t) =
⎧
⎨
⎩
1, nếu 0 ≤ t ≤ T,
0, trường hợp khác.
(6.22)
Hãy thực hiện các yêu cầu sau
106


![ce-lec trang 117](../assets/ce-lec/p0117.webp)


## Trang 118
<a id="p118"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
a) Định nghĩa và vẽ bộ lọc phối hợp h(t) cho tín hiệu s(t).
b) Cho tín hiệu s(t) qua bộ lội phối hợp h(t). Định nghĩa và vẽ dạng xung của tín hiệu y(t) sau bộ lọc.
Bài tập 6.2. Cho chùm tín hiệu M = {s1(t) = PT (t), s2(t) = −PT (t)}, thực hiện các yêu cầu sau:
a) Vẽ dạng sóng truyền cho chuỗi uT = (101010 . . .).
b) Xác định bộ lọc phối hợp.
c) Vẽ đầu ra bộ lọc phối hợp (trong trường hợp không tạp âm).
d) Kiểm chứng giá trị mẫu đầu ra MF (tại t = (n + 1)T) với các ký tự đã truyền.
Bài tập 6.3. Giả sử có chùm tín hiệu nhị phân M = {s1(t) = A cos(2πfct), s2(t) =
−A cos(2πfct)} với 0 ≤ t < T.
a) Xây dựng cơ sở trực chuẩn B.
b) Tính các hệ số chiếu ρj
khi tín hiệu nhận được là s1(t) bị cộng thêm nhiễu trắng Gaussian n(t).
c) Áp dụng tiêu chuẩn ML để xác định ký tự thu.
Bài tập 6.4. Một hệ thống sử dụng điều chế QPSK với m = 4 tín hiệu trong chùm
M, mỗi ký hiệu mang k = 2 bit.
a) Viết biểu thức toán học của các tín hiệu si(t) trong M.
b) Xây dựng sơ đồ bộ thu dùng bộ lọc phối hợp cho hệ thống này.
c) Mô phỏng tín hiệu thu và đầu ra bộ lọc phối hợp khi có nhiễu AWGN với
Eb/N0 = 10 dB.
Bài tập 6.5. Trong một hệ thống, tốc độ bit Rb = 1 Mbps và mỗi ký hiệu mang k = 3 bit.
a) Xác định tốc độ ký hiệu R và chu kỳ ký hiệu T.
b) Cho biết tần suất lấy mẫu cần thiết ở đầu ra bộ lọc phối hợp.
c) Giải thích vì sao việc đồng bộ ký hiệu là quan trọng trong hệ thống này.
Bài tập 6.6. Một bộ thu tương quan sử dụng m = 3 tín hiệu trong chùm M, mỗi tín hiệu có năng lượng khác nhau: Es1
= 1, Es2
= 2, Es3
= 1.5 (đơn vị: Joule).
a) Viết tiêu chuẩn quyết định ML dưới dạng giá trị tương quan và năng lượng tín hiệu.
b) Với các giá trị tương quan đo được lần lượt là Rρ,s1
= 0.9, Rρ,s2
= 1.5, Rρ,s3
=
1.0, xác định tín hiệu được chọn.
107


![ce-lec trang 118](../assets/ce-lec/p0118.webp)


## Trang 119
<a id="p119"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
Bài tập 6.7. Giả sử tín hiệu phát là s(t) = 2Eb
T
cos(2πfct), truyền qua kênh AWGN
với mật độ phổ công suất N0/2.
a) Xây dựng bộ lọc phối hợp tối ưu cho tín hiệu này.
b) Tính tỷ số SNR tại đầu ra bộ lọc phối hợp.
c) So sánh SNR đầu ra của bộ lọc phối hợp với SNR khi dùng bộ tích phân thông thường.
Bài tập 6.8. Cho hệ thống truyền thông r(t) = s(t) + n(t) với s(t) là tín hiệu phát và n(t) là nhiễu AWGN. Chứng minh nếu lựa chọn bộ lọc phối hợp h(t) = s(T − t), (6.23) thì SNR sẽ đạt cực đại.
6.8.2 Bài tập trắc nghiệm
Câu 6.1. Trong một hệ thống truyền thông sử dụng bộ lọc phối hợp, tín hiệu nhận được là r(t) = s(t) + n(t), trong đó s(t) là tín hiệu đã truyền và n(t) là nhiễu
Gaussian trắng với mật độ phổ công suất N0/2. Để tối đa hóa tỷ số tín hiệu trên nhiễu SNR tại thời điểm lấy mẫu quyết định, bộ lọc phối hợp nên được thiết kế như thế nào?
A. Bộ lọc phối hợp nên có đáp ứng xung là dạng đảo thời gian và liên hợp của tín hiệu đã truyền, tức là h(t) = s∗(T − t).
B. Bộ lọc phối hợp nên có đáp ứng xung là chính tín hiệu đã truyền, tức h(t) =
s(t).
C. Bộ lọc phối hợp nên có đáp ứng xung là hàm delta δ(t).
D. Bộ lọc phối hợp nên có đáp ứng xung là một hàm hằng.
Câu 6.2. Những phát biểu nào sau đây là chính xác về bộ lọc phối hợp (matched filter)?
A. Bộ lọc phối hợp là một hệ tuyến tính.
B. Bộ lọc phối hợp có thể được sử dụng để xác định hình chiếu trực giao của tín hiệu nhận được lên các tín hiệu trong cơ sở trực giao.
C. Bộ lọc phối hợp được dùng để loại bỏ nhiễu khỏi tín hiệu nhận được.
D. Bộ lọc phối hợp có thể tối đa hóa tỷ số tín hiệu trên nhiễu SNR tại thời điểm lấy mẫu quyết định trong kênh nhiễu Gaussian trắng (AWGN).
Câu 6.3. Xét một hệ tuyến tính bất biến với đáp ứng xung là h(t). Với tín hiệu đầu vào x(t), tín hiệu đầu ra y(t) tương ứng được xác định bằng?
108


## Trang 120
<a id="p120"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
A.
+∞
−∞
x(t) h(T − t) dt
B.
+∞
−∞
x(τ) h(t − τ) dτ
C.
+∞
−∞
x(t − τ) h(τ) dτ
D.
+∞
−∞
x(t − τ) h(t + τ) dτ
Câu 6.4. Phép toán tích chập giữa hai tín hiệu x(t) và y(t) được định nghĩa:
z(t) = (x ∗ y)(t) =
+∞
−∞
x(τ) y(t − τ) dτ.
Trong các phát biểu sau, phát biểu nào là chính xác?
A. Phép toán tích chập có tính giao hoán: x(t) ∗ y(t) = y(t) ∗ x(t).
B. Phép toán tích chập có tính kết hợp: x(t) ∗ [y(t) ∗ z(t)] = [x(t) ∗ y(t)] ∗ z(t).
C. Phép toán tích chập có tính phân phối: x(t)∗[y(t)+z(t)] = x(t)∗y(t)+x(t)∗z(t).
D. Phép toán tích chập với hàm delta δ(t) giữ nguyên tín hiệu ban đầu: x(t)∗δ(t) =
x(t).
Câu 6.5. Đâu là những nhược điểm của việc sử dụng bộ lọc phối hợp trong kiến trúc bộ thu?
A. Bộ lọc phối hợp yêu cầu kiến thức trước về dạng sóng của tín hiệu đã truyền.
B. Bộ lọc phối hợp có thể không hiệu quả trong môi trường có nhiều loại nhiễu khác nhau.
C. Bộ lọc phối hợp không thể tối ưu hóa tỷ số tín hiệu trên nhiễu (SNR) trong kênh AWGN.
D. Bộ lọc phối hợp có thể phức tạp về mặt tính toán và yêu cầu tài nguyên xử lý cao.
Câu 6.6. Xét tín hiệu đầu vào:
s(t) =
⎧
⎨
⎩
t, 0 ≤ t < 1,
0, ngược lại.
Đáp ứng xung của bộ lọc phối hợp tương ứng là:
A. h(t) = t, 0 ≤ t < 1; h(t) = 0 ngược lại.
109


![ce-lec trang 120](../assets/ce-lec/p0120.webp)


## Trang 121
<a id="p121"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
B. h(t) = 1 − t, 0 ≤ t < 1; h(t) = 0 ngược lại.
C. h(t) = −t, 0 ≤ t < 1; h(t) = 0 ngược lại.
D. h(t) = t − 1, 0 ≤ t < 1; h(t) = 0 ngược lại.
Câu 6.7. Đối với một tín hiệu truyền đi s(t) =
⎧
⎨
⎩
A, 0 ≤ t < T,
0, ngược lại,
tín hiệu nhận được là r(t) = s(t) + n(t), trong đó n(t) là nhiễu Gaussian trắng có mật độ phổ công suất N0/2. Tỷ số tín hiệu trên nhiễu (SNR) tại thời điểm lấy mẫu t = T khi dùng bộ lọc phối hợp là bao nhiêu?
A. 2A^2T
N0
B. A^2T
N0
C. A^2
N0T
D. A^2T2
N0
Câu 6.8. Bộ thu theo không gian tín hiệu được thiết kế để khôi phục tín hiệu đã truyền dựa trên cơ sở trực chuẩn B = {bj(t)}d j=1
. Điều nào sau đây là đúng?
A. Bộ thu thực hiện d phép chiếu tín hiệu nhận được r(t) lên d vector cơ sở để thu được vector rời rạc r = (r1, r2, . . . , rd).
B. Quá trình chiếu tín hiệu r(t) lên bj(t) có thể thực hiện bằng bộ tích phân trong khoảng [0, T].
C. Vector nhận được r sau đó được đưa vào bộ quyết định để chọn tín hiệu khôi phục sR
∈ M theo tiêu chuẩn ML.
D. Bộ thu theo không gian tín hiệu là cấu trúc tối ưu trong môi trường nhiễu
Gaussian trắng (AWGN).
Câu 6.9. Trong bộ thu tín hiệu theo không gian tín hiệu, tiêu chuẩn quyết định tối ưu trong môi trường AWGN là:
A. Chọn tín hiệu có năng lượng lớn nhất trong tập tín hiệu M.
B. Chọn tín hiệu có độ tương quan nhỏ nhất với nhiễu kênh.
C. Chọn tín hiệu có khoảng cách Euclid nhỏ nhất tới vector thu r = (r1, r2, . . . , rd).
D. Chọn tín hiệu có biên độ đỉnh lớn nhất khi đi qua bộ lọc phối hợp.
Câu 6.10. Bộ thu tương quan là một cấu trúc bộ thu thay thế, tương đương về toán
110


![ce-lec trang 121](../assets/ce-lec/p0121.webp)


## Trang 122
<a id="p122"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
học với bộ lọc phối hợp. Chọn những phát biểu đúng:
A. Bộ thu tương quan thực hiện tính T
0
r(t)si(t) dt để đo độ tương đồng giữa tín hiệu thu và từng tín hiệu mẫu.
B. Công thức quyết định ML cho bộ thu tương quan là:
sR = arg max
si
∈M
T
0
r(t)si(t) dt + Esi
.
C. Bộ thu tương quan cần sử dụng d bộ tương quan (với M là số tín hiệu) và một bộ quyết định dựa trên giá trị ML.
D. Bộ thu tương quan tối ưu cho kênh AWGN nhưng đòi hỏi ít tính toán hơn so với Bộ Lọc Phối Hợp.
Câu 6.11. Khi mở rộng sơ đồ bộ thu để xử lý chuỗi tín hiệu, ta xét từng chu kỳ T.
Chọn các phát biểu đúng:
A. Tại chu kỳ thứ n, bộ thu cần dùng cơ sở trực chuẩn dịch đi nT so với cơ sở gốc.
B. Để tính phép chiếu ρj[n] bằng bộ lọc phối hợp, cần lấy mẫu đầu ra tại thời điểm t = nT.
C. Đồng bộ ký hiệu yêu cầu bộ thu khôi phục chính xác tốc độ ký hiệu R = 1
T
và
pha tín hiệu thu.
D. Lấy mẫu không chính xác gây sai lệch ρj[n], dẫn tới lỗi khôi phục tín hiệu.
Câu 6.12. Chọn những phát biểu đúng khi so sánh các kiến trúc bộ thu:
A. Bộ lọc phối hợp tối ưu duy nhất cho AWGN; trong fading hoặc nhiễu màu hiệu suất giảm đáng kể.
B. Bộ thu tương quan trực quan, dễ hiểu và ít nhánh xử lý hơn so với bộ thu dùng cơ sở trực chuẩn.
C. Bộ lọc phối hợp yêu cầu biết dạng sóng, pha và thời điểm truyền của tín hiệu.
D. Về toán học, bộ lọc phối hợp và bộ thu tương quan tương đương và đều tối ưu
ML trong AWGN.
Câu 6.13. Giả sử hệ thống dùng cơ sở trực chuẩn b(t) =
1
√
T
PT (t),
với PT (t) là xung chữ nhật độ rộng T. Tín hiệu phát: s1(t) = 5PT (t), không có nhiễu. Tính phép chiếu r1 tại t = T.
111


![ce-lec trang 122](../assets/ce-lec/p0122.webp)


## Trang 123
<a id="p123"></a>

CHƯƠNG 6. KIẾN TRÚC BỘ THU
A. r1 = 1
√
5
B. r1 = 5
√
10
C. r1 = 5
√
T
D. r1 = 5
Câu 6.14. Cho tín hiệu
ρ(t) =
⎧
⎨
⎩
A, 0 ≤ t ≤ T,
0, khác.
Định nghĩa bộ lọc phối hợp với A = 1.
A. h(t) = ρ(T − t)
B. h(t) =
ρ(T − t)
√
T
C. h(t) =
ρ(t)
√
T
D. h(t) = P(t)
Câu 6.15. Cho tín hiệu
ρ(t) =
⎧
⎨
⎩
A, 0 ≤ t ≤ T,
0, khác.
Xác định đầu ra bộ lọc phối hợp y(t) = ρ(t) ⊗ h(t).
A. y(t) = {A^2t, 0 ≤ t ≤ T; A^2T, T < t ≤ 2T; 0, khác}
B. y(t) = {A^2t, 0 ≤ t ≤ T; A^2(T − t), T < t ≤ 2T; 0, khác}
C. y(t) = {A^2t, 0 ≤ t ≤ T; A^2(2T − t), T < t ≤ 2T; 0, khác}
D. y(t) = {A^2t, 0 ≤ t ≤ T; A^2(t − T), T < t ≤ 2T; 0, khác}
112


![ce-lec trang 123](../assets/ce-lec/p0123.webp)


## Trang 124
<a id="p124"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
7.1 Xác suất lỗi . . . . . . . . . . . . . . . . . . . . . . . . . . . . 113
7.2 Hiệu suất sử dụng phổ . . . . . . . . . . . . . . . . . . . . . . 115
7.3 Tỉ lệ lỗi ký hiệu . . . . . . . . . . . . . . . . . . . . . . . . . . 116
7.4 Hàm erfc . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 119
7.5 Phân tích tỉ lệ lỗi ký hiệu sử dụng hàm erfc . . . . . . . . . . 120
7.6 Phân tích xác suất lỗi cho các tín hiệu đối cực nhị phân . . . . 124
7.7 Tổng kết chương . . . . . . . . . . . . . . . . . . . . . . . . . 125
7.8 Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 126
Chương này trình bày cơ sở lý thuyết và các phương pháp tính toán xác suất lỗi trong hệ thống truyền thông số, đặc biệt trong môi trường nhiễu trắng Gauss
(AWGN). Nội dung bao gồm giới thiệu các khái niệm về xác suất lỗi ký hiệu (SER) và xác suất lỗi bit (BER), vai trò của hàm erfc(x) trong việc biểu diễn xác suất lỗi cho tín hiệu Gaussian, cũng như phân tích và minh họa cách tính SER/BER cho các hệ thống điều chế đơn giản như điều chế nhị phân đối cực. Bên cạnh đó, chương còn mô tả trực quan vùng quyết định (Voronoi region), mối quan hệ giữa BER và tỉ số Eb/N0
, và ý nghĩa của các đường cong BER trong đánh giá hiệu năng hệ thống.
Mục tiêu là giúp người đọc hiểu cơ chế xuất hiện lỗi, công cụ toán học để phân tích, và phương pháp áp dụng trong thiết kế, tối ưu hóa hệ thống truyền thông.
7.1 Xác suất lỗi
Chúng ta đã được giới thiệu chi tiết quá trình trình truyền thông qua kênh
AWGN. Bắt đầu với một chuỗi dữ liệu nhị phân uT được bên phát mã hóa thành dạng sóng truyền s(t). Tín hiệu này sau đó đi qua một kênh truyền AWGN. Tại đầu thu, tín hiệu nhận được r(t) là tổng hợp của tín hiệu truyền s(t) và nhiễu n(t), được biểu diễn toán học r(t) = s(t) + n(t). Nhiễu n(t) có thể làm sai lệch tín hiệu, gây ra lỗi trong quá trình giải mã và khôi phục dữ liệu gửi đi từ bên phát. Quá trình gửi dữ liệu từ chuỗi nhị phân có thể mô tả như sau uT
→ s(t) → r(t) = s(t) + n(t). (7.1)
Sau khi đã có cái nhìn tổng quan về truyền thông, chúng ta thấy nhiệm vụ của bộ thu là phục hồi lại được tín hiệu đã được truyền đi chính xác nhất sau khi thu được tín hiệu bị ảnh hưởng bởi nhiễu. Chúng ta cần xây dựng hệ cơ sở trực chuẩn B cấu tạo nên chùm tín hiệu M vì những lý do sau
113


## Trang 125
<a id="p125"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
- Giúp giảm nhiễu hiệu quả từ việc thiết kế cơ sở trực chuẩn bằng cách tách biệt
không gian tín hiệu và không gian nhiễu;
- Cho phép nén dữ liệu và giải mã tín hiệu hiệu quả hơn nhờ biểu diễn các tín
hiệu chuẩn trong chùm tín hiệu M từ cơ sở trực chuẩn B;
- Bởi vì các véc-tơ cơ sở trong trực chuẩn B là độc lập tuyến tính, phân tích và xử lý tín hiệu dễ dàng hơn. Hệ thống có thể tối ưu bằng cách định nghĩa thông
tin đầy đủ về mặt thống kê để khôi phục tín hiệu truyền;
- Tối ưu hóa được thông số hệ thống như công suất truyền, tỷ lệ lỗi bit thông qua không gian tín hiệu S.
Dựa trên cơ sở trực chuẩn, phía thu thực hiện rời rạc hóa tín hiệu liên tục bằng cách chiếu r(t) nhận được lên cơ sở trực chuẩn B tạo vec-tơ số r và không gian tín hiệu rời rạc M để quyết định tín hiệu đã gửi đi theo tiêu chuẩn khoảng cách tối thiểu
Với r = ρ
ρ
ρ chọn sR = arg min
si
∈M
d^2
E
(ρ
ρ
ρ, si), (7.2)
với sR
là tín hiệu giải mã ở phía thu sau khi ra quyết định. Quá trình ra quyết định cũng có thể được biểu diễn bởi tiêu chuẩn vùng Voronoi như sau
Với r = ρ
ρ
ρ nếu ρ
ρ
ρ ∈ V(s) chọn sR = s. (7.3)
Đối với các hệ thống truyền thông số, việc đánh giá độ tin cậy truyền tin là vô cùng quan trọng. Hai chỉ số thường dùng để đo lường độ tin cậy truyền tin là tỷ lệ lỗi ký hiệu (symbol error rate - SER) và tỷ lệ lỗi bit (bit error rate - BER). Cụ thể, xác suất lỗi ký hiệu Prs(e) được định nghĩa như sau
Prs(e) = Pr(sR[n] ̸= sT [n]), (7.4)
với chỉ số [n] là thứ tự của ký hiệu truyền đi. SER đo xác suất lỗi xảy ra trên mỗi ký hiệu truyền trong một dòng dữ liệu số. Bên cạnh đó, xác suất lỗi bit Prb(e) được định nghĩa như sau
Pr(uR[i] ̸= uT [i]), (7.5)
với chỉ số [i] là thứ tự của bít truyền đi. BER đo lường xác suất xảy ra lỗi trên mỗi bit truyền đi, phù hợp cho cả hệ thống điều chế ở mức ký tự và điều chế ở mức bit.
Hình 7.1 minh hoạ quan hệ giữa SNR và BER trong kênh AWGN đối với các điều chế M-PSK. Ta thấy khi SNR tăng thì BER giảm nhanh; cùng một SNR, bậc điều chế càng cao (8-PSK, 16-PSK) thì BER càng lớn so với 2-PSK/4-PSK do khoảng
114


![ce-lec trang 125](../assets/ce-lec/p0125.webp)


## Trang 126
<a id="p126"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
Hình 7.1: Đường cong BER theo SNR (dB) cho các sơ đồ điều chế m-PSK cách điểm chòm sao nhỏ hơn. Khoảng cách giữa các đường cong phản ánh đánh đổi cơ bản giữa hiệu suất phổ và độ tin cậy của hệ thống.
7.2 Hiệu suất sử dụng phổ
Một chỉ số quan trọng khác để đo chất lượng của hệ thống là hiệu suất sử dụng phổ. Để tìm hiểu về đại lượng này, chúng ta nhắc lại một số các khái niệm và ký hiệu cần thiết về hệ thống
- Rb
là tốc độ bit và Tb = 1/Rb
là thời gian truyền một bit.
- T = kTb
là thời gian truyền một ký hiệu với giả thiết một ký hiệu tương ứng k bit và R = 1/T là tốc độ truyền ký hiệu.
- Eb
là năng lượng để truyền một bit, Es
là năng lượng để truyền một ký hiệu,
và S = EbRb = EsR là công suất tín hiệu.
- N0
là mật độ phổ công suất nhiễu, B là băng thông sử dụng để truyền tín hiệu, và N = N0B là công suất nhiễu.
Bây giờ chúng ta ký hiệu SNR (signal to noise ratio) là tỷ số tín trên nhiễu. Bênh cạnh đó Eb/N0 là năng lương 1 bit thông tin chia cho mật độ phổ công suất nhiễu.
Chúng ta có mối liên hệ sau
SNR =
S
N
=
Eb
N0
Rb
B
=
Eb
N0
η,
(7.6)
115


![ce-lec trang 126](../assets/ce-lec/p0126.webp)


## Trang 127
<a id="p127"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
trong đó η = Rb
B
là hiệu suất sử dụng phổ (spectral efficiency), đo bằng số bít truyền đi trên một đơn vị băng thông. Hiệu suất sử dụng phổ đánh giá khả năng truyền dữ liệu của một hệ thống trên một giới hạn bằng thông cho trước. Nó được định nghĩa là tỷ số giữa tốc độ bit và băng thông được sử dụng, với đơn vị bit/s/Hz. Hiệu suất sử dụng phổ cao cho phép hệ thống truyền nhiều dữ liệu hơn trong cùng băng thông, giúp sử dụng tài nguyên phổ tần số một cách hiệu quả, là yếu tố quan trọng để cực đại hóa tốc độ dữ liệu trên đường truyền không dây. Từ (7.6), chúng ta quan sát thấy hiệu năng của hệ thống được thể hiện như một hàm của Eb/N0
. Mối quan
hệ của Eb/N0
và công suất tín hiệu nhận như sau
S =
S
N
N
=
Eb
N0
Rb
B
N0B
=
Eb
N0
RbN0.
(7.7)
Nếu Eb/N0
tăng nghĩa là công suất tín hiệu tăng cao hơn với công suất nhiễu, dẫn đến khả năng tỷ lệ lỗi thấp hơn và chất lượng đường truyền tốt hơn và ngược lại.
7.3 Tỉ lệ lỗi ký hiệu
Trong môi trường truyền thực tế, tín hiệu luôn bị ảnh hưởng bởi nhiễu và các hiệu ứng khác, làm cho ký hiệu nhận được tại đầu thu có thể khác với ký hiệu ban đầu. Xác suất lỗi ký hiệu Prs(e) cho biết mức độ ảnh hưởng của hệ thống trong quá trình khôi phục tín hiệu truyền. Để đạt được đường truyền tin cậy, chúng ta cần giảm thiểu xác suất lỗi ký hiệu Prs(e) bằng cách sử dụng các kỹ thuật mã hóa, điều chế, bù nhiễu hiệu quả hoặc tăng công suất phát. Từ chùm tín hiệu rời rạc, chúng ta có thể triển khai Prs(e) như sau
Prs(e) (a)
=
m
i=1
Prs(e|sT = si)Pr(sT = si)
=
1
m
m
i=1
Prs(e|sT = si),
(7.8)
với m là số lượng ký hiệu ứng với chùm tín hiệu trong gián nhãn nhị phân. Trong
(7.8), (a) đạt được dựa vào quy tắc chuỗi của xác suất (the chain rule of probability).
Bằng việc giả sử rằng tất cả các ký hiệu si đều có xác suất xuất hiện như nhau (điều này phù hợp nếu chuỗi bit nhị phân truyền đi đủ dài), chúng ta có Pr(si) = 1/m với m là số lượng ký hiệu trong hệ thống. Từ (7.8), chúng ta cần tính
Prs(e|sT = si) = Prs(sR
̸= sT
|sT = si), ∀i = 1, . . . m. (7.9)
116


## Trang 128
<a id="p128"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
Để giải (7.9), có hai cách tiếp cận phổ biến. Cách thứ nhất dựa trên việc tính toán phần bù của xác suất nhận đúng ký hiệu như Hình 7.2.
Hình 7.2: Xác suất lỗi ký hiệu (các phần màu trắng) là phần bù của xác suất khôi phục đúng (phần màu xanh).
Bắt đầu bằng việc xác định xác suất nhận đúng ký hiệu nhận được thuộc về vùng
Voronoi của một ký hiệu, sau đó lấy phần bù của xác suất này để thu được xác suất lỗi. Biểu diễn công thức toán học như sau
Pr(sR
̸= sT
|sT = si) = 1 − Pr(sR = sT
|sT = si)
= 1 − Pr(ρ ∈ V(si)|sT = si),
(7.10)
trong đó phương trình cuối cùng của (7.10) biểu diễn xác suất khôi phục đúng tín hiệu theo vùng Voronoi của tín hiệu si
. Cách thứ hai, chúng ta trực tiếp tính xác suất xảy ra lỗi bằng tổng xác suất nhận của tất cả các ký hiệu sai khi biết ký hiệu truyền đi như Hình 7.3.
Hình 7.3: Xác suất lỗi ký hiệu là tổng xác suất lỗi thành phần
117


![ce-lec trang 128](../assets/ce-lec/p0128.webp)


## Trang 129
<a id="p129"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
Điều này tương đương với việc tính tất cả các xác suất ký hiệu nhận được nằm trong vùng Voronoi của các ký hiệu sai. Cách diễn đạt thứ hai được biểu diễn dưới dạng công thức như sau
Pr(sR
̸= sT
|sT = si) = Pr(ρ
ρ
ρ /
∈ V(si)|sT = si)
=
j̸=i
Pr(sR = sj|sT = si)
=
j̸=i
Pr(ρ
ρ
ρ ∈ V(sj)|sT = si).
(7.11)
Khi tín hiệu nhật được khôi phục đúng sR = sT
, thì chuỗi nhị phân sẽ đúng vR = vT
bởi vì quá trình gán nhãn nhị phân không xảy ra lỗi. Ngược lại, khi tín hiệu nhận được là sai sR
̸= sT
, thì chuỗi nhị phân nhận được cũng sẽ bị sai (vR
̸= vT
). Tuy
nhiên, số lượng bit sai sẽ phụ thuộc vào việc gán nhãn nhị phân. Tỉ lệ lỗi bit (BER) trung bình của hai chuỗi nhị phân vR và vT được định nghĩa bởi công thức
BER(vR, vT ) =
dH(vR, vT )
k
, (7.12)
với dH
là khoảng cách Hamming giữa vR
và vT
(số bit khác nhau xét theo cùng vị
trí tương ứng giữa hai véc-tơ) và k là tổng số bit trong mỗi véc-tơ. Với chùm tín hiệu bao gồm m tín hiệu, xác suất lỗi bit (BER) được định nghĩa như sau
Prb(e) =
1
m
m
i=1
Prb (e|sT = si) . (7.13)
Để tính giá trị Prb (e|sT = si), chúng ta có thể xây dựng công thức tính toán xác suất lỗi bít (BER) từ công thức tính toán SER như sau
Prb(e|sT = si) =
j̸=i
Prb (e, sR = sj|sT = si)
=
j̸=i
dH (vj, vi)
k
Pr (sR = sj|sT = si)
=
j̸=i
dH (vj, vi)
k
Pr (ρ
ρ
ρ ∈ V(sj)|sT = si) ,
(7.14)
với vi = e^(−1)(si) và vj = e^(−1)(sj) trong đó e^(−1)(·) là ánh xạ ngược của quá trình gán nhãn nhị phân. Sử dụng kết quả (7.14) vào (7.13), chúng ta có BER được biểu diễn
118


![ce-lec trang 129](../assets/ce-lec/p0129.webp)


## Trang 130
<a id="p130"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
như sau
Prb (e|sT = si) =
1
m
m
i=1 j̸=i
dH(vj, vi)
k
Pr (ρ
ρ
ρ ∈ V(sj)|sT = si) . (7.15)
Kết quả SER trong (7.10) và (7.11), cũng như BER trong (7.15) được xây dựng cho trường hợp tổng quát, không phụ thuộc vào đặc tính kênh truyền và nhiễu.
7.4 Hàm erfc
Trước tiên, chúng ta xem xét hàm erfc (complementary error function) được định nghĩa như sau erfc(x) =
2
√
π
+∞
x
exp −t2 dt, (7.16)
chứa tích phân bất định và có đồ thị minh họa như Hình 7.4 biểu diễn theo các giá trị khác nhau của x. Tuy erfc(x) không có công thức dạng đóng (closed-form) bằng
Hình 7.4: Hàm erfc(x)
các hàm đại số thông thường. Giá trị của hàm erfc(x) thường tính gần đúng bằng bảng số hoặc thư viện số học. Dựa vào đồ thị chúng ta thấy miền xác định quan tâm trong hệ thống truyền thông là x ∈ [0, ∞] và hàm erfc(x) đơn điệu giảm. Cụ thể erfc(x) → 0 khi x → ∞ và erfc(0) = 1. Hàm erfc(x) đóng vai trò quan trọng để đánh giá xác suất của các sự kiện theo phân phối Gaussian. Cho biến ngẫu nhiên
Gauss n (phân phối chuẩn) với kỳ vọng µ và phương sai σ^2, chúng ta có công thức hàm mật độ phân bố xác suất (probability density function) định nghĩa như sau fn(x) =
1
√
2πσ^2
exp −
(x − µ)^2
2σ^2
. (7.17)
119


![ce-lec trang 130](../assets/ce-lec/p0130.webp)


## Trang 131
<a id="p131"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
Sử dụng định nghĩa xác suất và hàm mật độ (7.17), chúng ta có thể tính xác suất sự kiên n > x như sau
Pr(n > x) =
+∞
x
fn(x)dx
=
+∞
x
1
√
2πσ^2
exp −
(x − µ)^2
2σ^2
=
1
√
x
+∞
x−µ
√
2σ
exp −t2 dt
=
1
2
erfc
x − µ
√
2σ
.
(7.18)
Trong trường hợp hệ thống truyền thông với kênh AWGN có kỳ vọng µ = 0 và phương sai N0/2, xác suất sự kiện n > x được đơn giản thành
Pr(n > x) =
1
2
erfc
x
√
N0
. (7.19)
Phần tiếp theo, chúng ta sẽ sử dụng hàm erfc(x) để tính toán SER và BER cho một hệ thống cụ thể.
7.5 Phân tích tỉ lệ lỗi ký hiệu sử dụng hàm erfc
Xem xét một hệ thống có chùm tín hiệu trong cơ sở trực chuẩn một chiều (d = 1) gồm hai tín hiệu (m = 2), đối xứng qua gốc tọa độ
M = {s1 = +A, s2 = −A}. (7.20)
Bên phát gửi đi tín hiệu sT
∈ M qua kênh nhiễu trắng với n ∼ N(0, N0/2). Tín hiệu nhận được bên thu biểu diễn như sau r = sT + n. (7.21)
Giả sử tín hiệu nhận r = ρ, chúng ta có thể minh họa vùng Voronoi của từng tín hiệu như Hình 7.5 và xây đựng dưới dạng biểu thức toán học
V(s1) = {ρ = ρ1, ρ1 ≥ 0}, (7.22)
V(s2) = {ρ = ρ1, ρ1
⩽ 0}. (7.23)
Bây giờ, áp dụng cách diễn đạt thứ hai trong tính toán SER (7.11), chúng ta có
Prs(e) =
1
2
(Prs(e|sT = s1) + Prs(e|sT = s2)) . (7.24)
120


![ce-lec trang 131](../assets/ce-lec/p0131.webp)


## Trang 132
<a id="p132"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
−A 0 +A
Hình 7.4: Vùng Voronoi của hai tín hiệu.
87
Hình 7.5: Vùng Voronoi của hai tín hiệu
CHƯƠNG 7. HIỆU NĂNG BỘ THU
Bây giờ, áp dụng cách diễn đạt thứ hai trong tính toán SER (7.11), chúng ta có
Prs(e) =
1
2
(Prs(e|sT = s1) + Prs(e|sT = s2)) . (7.24)
Do vậy, chúng ta cần tính Prs(e|sT = s1) là xác suất truyền s1 nhưng khôi phục được s2 và Prs(e|sT = s2) là xác suất truyền s2 nhưng khôi phục được s1
. Cụ thể,
chúng ta minh họa phần nhầm lẫn truyền s1 nhưng khôi phục được s2 như Hình 8.6.
Xác suất khôi phục sai tín hiệu s1
được định nghĩa như sau
Prs(e|sT = s1) = Pr(ρ1 ∈ V(s2)|sT = s1) = Pr (ρ1 < 0|sT = s1) . (7.25)
−A 0 +A
Hình 7.5: Tín hiệu thu được khi truyền đi s1.
Bởi vì tín hiệu truyền đi từ bên phát sT = s1 = +A, nhiễu n = n1
, và tín hiệu
nhận r = ρ1
tại bên thu, ta có mô hình
ρ1 = A + n1. (7.26)
Thay (7.26) vào (7.25), xác suất không khôi phục được tín hiệu s1 trong khi sT = s1 như sau
Prs(e|sT = s1) = Pr(ρ1 < 0|sT = s1) = Pr(A + n1 < 0) = Pr(n1 < −A) (7.27)
Áp dụng hàm erfc(x) với n1
là biến ngẫu nhiên Gaussian có kỳ vọng µ = 0 và phương sai σ^2 = N0/2, chúng ta có thể viết (7.27) lại thành như sau
Prs(e|sT = s1) = Pr(n1 < −A) = Pr(n1 > A) =
1
2
erfc
A
√
N0
, (7.28)
do tính đối xứng của phân phối Gaussian. Tương tự, khi phía phát gửi tín hiệu
88
Hình 7.6: Tín hiệu thu được khi truyền đi s1
Do vậy, chúng ta cần tính Prs(e|sT = s1) là xác suất truyền s1 nhưng khôi phục được s2 và Prs(e|sT = s2) là xác suất truyền s2 nhưng khôi phục được s1
. Cụ thể,
chúng ta minh họa phần nhầm lẫn truyền s1 nhưng khôi phục được s2 như Hình 7.6.
Xác suất khôi phục sai tín hiệu s1
được định nghĩa như sau
Prs(e|sT = s1) = Pr(ρ1 ∈ V(s2)|sT = s1)
= Pr (ρ1 < 0|sT = s1) .
(7.25)
Bởi vì tín hiệu truyền đi từ bên phát sT = s1 = +A, nhiễu n = n1
, và tín hiệu nhận
r = ρ1
tại bên thu, ta có mô hình
ρ1 = A + n1. (7.26)
Thay (7.26) vào (7.25), xác suất không khôi phục được tín hiệu s1 trong khi sT = s1
121


![ce-lec trang 132](../assets/ce-lec/p0132.webp)


## Trang 133
<a id="p133"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
như sau
Prs(e|sT = s1) = Pr(ρ1 < 0|sT = s1)
= Pr(A + n1 < 0)
= Pr(n1 < −A)
(7.27)
Áp dụng hàm erfc(x) với n1
là biến ngẫu nhiên Gaussian có kỳ vọng µ = 0 và phương sai σ^2 = N0/2, chúng ta có thể viết (7.27) lại thành như sau
Prs(e|sT = s1) = Pr(n1 < −A)
= Pr(n1 > A)
=
1
2
erfc
A
√
N0
,
(7.28)
do tính đối xứng của phân phối Gaussian. Tương tự, khi phía phát gửi tín hiệu sT = s2
, chúng ta có xác suất khôi phục sai tín hiệu như sau
Prs(e|sT = s2) = Pr(ρ1 ∈ V(s1)|sT = s2)
= Pr(ρ1 > 0|sT = s2).
(7.29)
Hình 7.7 minh họa phần xác suất lỗi của hệ thống khi bên phát truyền tín hiệu
CHƯƠNG 7. HIỆU NĂNG BỘ THU
sT = s2
, chúng ta có xác suất khôi phục sai tín hiệu như sau
Prs(e|sT = s2) = Pr(ρ1 ∈ V(s1)|sT = s2) = Pr(ρ1 > 0|sT = s2). (7.29)
Hình 8.6 minh họa phần xác suất lỗi của hệ thống khi bên phát truyền tín hiệu
−A 0 +A
Hình 7.6: Tín hiệu thu được khi truyền đi s2
.
sT = s2
trong khi bên thu khôi phục ra tín hiệu s1
. Thực tế, mô hình tín hiệu nhận
như sau
ρ1 = A + n1
(7.30)
Thay (7.30) vào (7.29), chúng ta tính được xác suất lỗi ký hiệu khi sT = s2 và sR = s1 như sau
Prs(e|sT = s2) = Pr(−A + n1 < 0) = Pr(n1 > A) =
1
2
erfc
A
√
N0
(7.31)
Kết hợp (7.28) và (7.31), chúng ta có Prs(e|sT = s1) = Prs(e|sT = s2). Thay kết
Hình 7.7: Tín hiệu thu được khi truyền đi s2 sT = s2 trong khi bên thu khôi phục ra tín hiệu s1
. Thực tế, mô hình tín hiệu nhận
như sau
ρ1 = A + n1
(7.30)
Thay (7.30) vào (7.29), chúng ta tính được xác suất lỗi ký hiệu khi sT = s2 và
122


![ce-lec trang 133](../assets/ce-lec/p0133.webp)


## Trang 134
<a id="p134"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
sR = s1
như sau
Prs(e|sT = s2) = Pr(−A + n1 < 0)
= Pr(n1 > A)
=
1
2
erfc
A
√
N0
(7.31)
Kết hợp (7.28) và (7.31), chúng ta có Prs(e|sT = s1) = Prs(e|sT = s2). Thay kết quả đạt được vào (7.24), xác suất lỗi ký hiệu được tính như sau
Prs(e) = Prs(e|sT = s1)
=
1
2
erfc
A
√
N0
.
(7.32)
Nếu đặt khoảng cách giữa hai tín hiệu s1 và s2 là d, chúng ta có d = 2A. Do đó xác suất lỗi ký hiệu biểu diễn theo khoảng cách giữa hai tín hiệu như sau
Prs(e) =
1
2
erfc
d
2
√
N0
. (7.33)
Do năng lượng của tín hiệu s1
và s2
được tính bằng bình phương biên độ của nó
(giả định thời gian truyền 1 tín hiệu là một giây), chúng ta có Es1
= Es2
= A^2.
Năng lượng trung bình của mỗi tín hiệu được tính như sau
Es =
Es1
+ Es2
2
= A^2.
(7.34)
Bởi vì m = 2, số bit mỗi ký hiệu là k = log2 m = 1. Năng lượng mỗi bit được tính như sau
Eb =
Es
k
= Es
= A^2.
(7.35)
Xác suất lỗi ký hiệu được biểu diễn thông qua tỉ số Eb/N0 như sau
Ps(e) =
1
2
erfc
Eb
N0
. (7.36)
Ngoài ra, với không gian tín hiệu này ta cũng có thể thiết lập phương án gán nhãn
123


![ce-lec trang 134](../assets/ce-lec/p0134.webp)


## Trang 135
<a id="p135"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
nhị phân như sau
e : H1 ↔ M
v1 = (0) ↔ s1
v2 = (1) ↔ s2
(7.37)
và trong phương thức này, nếu tín hiệu sai thì dữ liệu nhị phân cũng chắc chắn sai theo. Do đó
Prb(e) = Prs(e)
=
1
2
erfc
Eb
N0
.
(7.38)
Công thức này cho thấy xác suất lỗi phụ thuộc vào giá trị Eb/N0
; cụ thể, khi Eb/N0
tăng, hàm erfc(x) suy giảm nhanh chóng theo hàm mũ, kéo theo sự suy giảm đáng kể của xác suất lỗi bit. Hàm erfc(x) có dạng suy giảm đơn điệu và nhanh về 0 khi tham số đầu vào lớn, điều này phản ánh hiệu quả của việc tăng cường năng lượng tín hiệu hoặc giảm nhiễu lên chất lượng truyền dẫn. Biểu thức này có ưu điểm là đơn giản và thuận tiện trong phân tích lý thuyết, giúp đánh giá hiệu năng và hỗ trợ thiết kế hệ thống truyền thông số.
7.6 Phân tích xác suất lỗi cho các tín hiệu đối cực nhị phân
Xem xét hệ thống truyền thông sử dụng tín hiệu đối cực nhị phân (binary antipodal signals) ở phía phát với s ∈ M = {s1 = −
√
Eb, s2 = +
√
Eb
}. Quá
trình gán nhãn nhị phân được thực hiện như sau e : H1 ↔ M v1 = (0) ↔ s1 v2 = (1) ↔ s2.
(7.39)
Tín hiệu tại đầu thu r = s + n với n ∼ N(0, N0/2). Xác suất lỗi bit của hệ thống được xác định như sau
Prb(e) =
1
2
erfc
Eb
N0
, (7.40)
với xác suất lỗi bit (BER) được minh họa trong Hình 7.8. Biểu đồ trên thể hiện mối quan hệ giữa xác suất lỗi bit (BER) và tỷ số năng lượng trên nhiễu Eb/N0 trong hệ thống truyền thông số. Trục hoành biểu diễn Eb/N0 theo đơn vị [dB], trong khi trục tung biểu diễn BER trên thang logarit. Đường cong cho thấy khi Eb/N0 tăng,
BER giảm theo hàm mũ. Ở mức Eb/N0
thấp, BER rất cao, cho thấy hệ thống dễ
124


![ce-lec trang 135](../assets/ce-lec/p0135.webp)


## Trang 136
<a id="p136"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
xảy ra hiện tượng khôi phục sai tín hiệu. Khi Eb/N0 vượt ngưỡng khoảng 10 − 11
[dB], BER giảm xuống dưới 10^(−6), phù hợp hơn cho các ứng dụng thực tế. Biểu đồ
BER này thường được sử dụng để đánh giá hiệu năng của các phương pháp điều chế trong môi trường nhiễu AWGN. Dữ liệu cho thấy hệ thống hoạt động hiệu quả hơn khi tăng cường chất lượng tín hiệu so với nhiễu. Vùng Eb/N0 cao cho BER gần như bằng không, thể hiện truyền dữ liệu gần như không lỗi. Đây là tiêu chí quan trọng để thiết kế và tối ưu hóa hệ thống truyền thông không dây. Tổng thể, biểu đồ khẳng định rằng cải thiện tỉ số Eb/N0 giúp nâng cao độ tin cậy của hệ thống.
Hình 7.8: Đồ thị BER phụ thuộc vào tỉ số năng lượng bit trên nhiễu Eb
/N0
7.7 Tổng kết chương
Trong chương này, chúng ta đã nghiên cứu các khái niệm và phương pháp tính toán xác suất lỗi trong hệ thống truyền thông số. Các nội dung chính bao gồm:
- Xác suất lỗi ký hiệu (SER) và xác suất lỗi bit (BER) là hai chỉ tiêu quan trọng để đánh giá chất lượng hệ thống.
- Hàm erfc(x) đóng vai trò then chốt trong việc biểu diễn xác suất lỗi cho tín hiệu Gaussian, đặc biệt trong kênh AWGN.
- Quy trình tính SER/BER cho trường hợp điều chế nhị phân đối cực, bao gồm việc xác định vùng quyết định, mô hình hóa tín hiệu nhận và áp dụng tích phân
Gaussian.
- Mối quan hệ giữa BER và Eb/N0
cho thấy khi tỉ số này tăng, BER giảm nhanh theo hàm mũ, từ đó cải thiện đáng kể độ tin cậy của hệ thống.
- Các kết quả và đồ thị minh họa cho phép dự đoán và so sánh hiệu năng của
125


![ce-lec trang 136](../assets/ce-lec/p0136.webp)


## Trang 137
<a id="p137"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
các sơ đồ điều chế trong môi trường nhiễu.
Kiến thức của chương là nền tảng để phân tích và tối ưu hóa các hệ thống truyền thông trong thực tế, đồng thời hỗ trợ trong việc lựa chọn kỹ thuật điều chế và cấu hình hệ thống phù hợp với yêu cầu về hiệu năng và chất lượng dịch vụ.
7.8 Bài tập
7.8.1 Bài tập tự luận
Bài tập 7.1. Tại sao trong tính toán xác suất lỗi của hệ thống truyền thông với kênh AWGN chúng ta không quan tâm giá trị của hàm erfc(x) với miền xác định x ∈ (−∞, 0)?
Bài tập 7.2. Một không gian tín hiệu gồm bốn tín hiệu M = {s1 = −3A, s2 =
−s3 = +A, s4 = +3A}. Hệ thống truyền thông r = s + n với s ∈ M và n ∼
N(0, N0/2). Định nghĩa vùng Voronoi và xây dựng công thức tính xác suất lỗi ký hiệu SER của hệ thống.
Bài tập 7.3. Cho chùm tín hiệu gồm 02 tín hiệu trực giao s1(t) và s2(t) được định nghĩa như sau
M = s1(t) =
2Eb
T
cos(2πf0t), s2(t) =
2Eb
T
cos(2πf1t) , (7.41)
với ràng buộc f2 − f1 = 1
T
để đảm bảo tính trực giao của hai tín hiệu. Giải quyết các vấn đề sau đây:
1. Tính năng lượng của hai tín hiệu trong một chu kỳ.
2. Xây dựng cơ sở trực chuẩn và định nghĩa không gian tín hiệu.
3. Rời rạc hóa hai tín hiệu s1(t) và s2(t) dạng véc-tơ.
4. Cho hệ thống r = s + n với s là tín hiệu trực giao dạng rời rạc và n ∼
N(0, N0/2). Tính xác suất lỗi của hệ thống.
Bài tập 7.4. Chứng minh rằng với phân phối Gaussian chuẩn n ∼ N(0, σ^2), xác suất Pr(n > x) có thể viết dưới dạng hàm erfc(x) như đã trình bày trong chương, và giải thích ý nghĩa vật lý của kết quả này trong bối cảnh kênh AWGN.
Bài tập 7.5. Một hệ thống điều chế nhị phân đối cực có BER được cho bởi công thức:
Prb(e) =
1
2
erfc
Eb
N0
. (7.42)
Tính giá trị Eb/N0
(theo đơn vị dB) cần thiết để đạt BER = 10^(−5). So sánh kết quả này với trường hợp yêu cầu BER = 10^(−3) và nhận xét.
Bài tập 7.6. Viết chương trình Matlab hoặc Python để vẽ đường cong BER lý
126


![ce-lec trang 137](../assets/ce-lec/p0137.webp)


## Trang 138
<a id="p138"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
thuyết của hệ thống BPSK trong kênh AWGN và so sánh với kết quả BER thu được từ mô phỏng Monte Carlo. Chú ý:
- Trục hoành: Eb/N0
từ 0 đến 12 [dB].
- Trục tung: BER trên thang logarit.
- Nhận xét sự khớp giữa kết quả mô phỏng và công thức lý thuyết.
Bài tập 7.7. Giả sử một hệ thống truyền thông số sử dụng điều chế 4-PAM với các mức tín hiệu {−3A, −A, +A, +3A} qua kênh AWGN.
1. Xác định khoảng cách tối thiểu dmin
giữa các tín hiệu.
2. Viết công thức tính SER của hệ thống theo Eb/N0 và erfc(·).
3. Nếu sử dụng ánh xạ Gray, tính BER xấp xỉ từ SER.
7.8.2 Bài tập trắc nghiệm
Câu 7.1. Cho hệ thống có chòm sao điều chế
M = {s1(t), s2(t), s3(t), s4(t)},
uT = (00011011), uH = (01011110).
Xác suất lỗi kí hiệu là:
A. 3
4
B. 3
8
C. 1
4
D. 5
8
Câu 7.2. Cho
Pb(e) orthogonal
=
1
2
erfc
Eb
2N0
, Pb(e) antipodal
=
1
2
erfc
Eb
N0
.
Phát biểu nào sau đây là ĐÚNG?
A. Cố định BER, hệ thống với không gian tín hiệu trực giao sẽ yêu cầu Eb
N0
bằng
2 lần so với hệ thống với không gian tín hiệu đối cực.
B. Cố định Eb
N0
, hệ thống với không gian tín hiệu đối cực sẽ có xác suất lỗi bit lớn hơn so với hệ thống với không gian tín hiệu trực giao.
C. Cố định Eb
N0
, hệ thống với không gian tín hiệu đối cực sẽ có xác suất lỗi bit
127


## Trang 139
<a id="p139"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
thấp hơn so với hệ thống với không gian tín hiệu trực giao.
D. Cố định BER, hệ thống với không gian tín hiệu trực giao sẽ yêu cầu Eb
N0
bằng
một nửa so với hệ thống với không gian tín hiệu đối cực.
Câu 7.3. Công thức tính hàm erfc(x) là:
A. 1
√
2π σ
exp −
(x − µ)^2
2σ^2
B. 2
√
π
∞
x
e^(−z)2
dz
C. 1
√
π
∞
−x
e−z^2
dz
D. 1
√
πσ^2
exp −
(x − µ)^2
2σ^2
Câu 7.4. Công thức tính xác suất lỗi kí hiệu Ps(e) là (giả sử tất cả si đều có xác suất xuất hiện như nhau):
A. Ps(e) =
m
i=1
Ps(e | sT = si) P(sT = si)
B. Ps(e) =
1
m
m
i=1
Ps(e | sT = si)
C. Ps(e) = P(sR
̸= sT
| sT = si)
D. Ps(e) =
j̸=i
P(r ∈ V (sj) | sT = si)
Câu 7.5. Tính xác suất lỗi của hệ thống biết hệ thống có chòm sao điều chế
M = {s1(t) = 5PT (t), s2(t) = −5PT (t)}, nhiễu tuân theo phân phối Gaussian n ∼ N(0, N0). Phát biểu nào sau đây là đúng?
A. Pb(e) =
1
2
erfc
25T
2N0
B. Pb(e) =
1
2
erfc
25T
N0
C. Pb(e) =
1
2
erfc
25
2N0
D. Pb(e) =
1
2
erfc
25
N0
Câu 7.6. Cho biến ngẫu nhiên X ∼ N(µ, σ). Trong những phát biểu sau đây, phát biểu nào là đúng về hàm mật độ xác suất (pdf) của X?
A. fX(x) =
1
σ
√
2π
exp −
(x − µ)^2
2σ^2
128


![ce-lec trang 139](../assets/ce-lec/p0139.webp)


## Trang 140
<a id="p140"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
B. Hàm mật độ xác suất của X có giá trị lớn nhất tại x = µ + σ
C. Hàm mật độ xác suất của X là một hàm đa thức bậc hai
D. Hàm mật độ xác suất của X không phụ thuộc vào giá trị của σ
Câu 7.7. Cho hàm erfc(x) được định nghĩa như sau:
erfc(x) =
2
√
π
∞
x
e^(−t)2
dt.
Xét biến ngẫu nhiên X ∼ N(µ, σ). Xác suất P(X > x) được biểu diễn như thế nào dưới dạng hàm erfc(·)?
A. P(X > x) = erfc
x − µ
σ
√
2
B. P(X > x) = 1 −
1
2
erfc
x − µ
σ
√
2
C. P(X > x) = 1 − erfc
x − µ
σ
√
2
D. P(X > x) =
1
2
erfc
x − µ
σ
√
2
Câu 7.8. Xét một hệ thống có chùm tín hiệu trong cơ sở trực chuẩn một chiều
(d = 1) gồm bốn tín hiệu (m = 4) đối xứng qua gốc tọa độ:
M = {s1 = −3α, s2 = −α, s3 = α, s4 = 3α}, α > 0.
Khi gửi tín hiệu sT
∈ M qua kênh AWGN với mật độ phổ công suất nhiễu N0/2, nhận được r = sT + n, trong đó n là nhiễu Gaussian với phương sai σ^2 = N0/2.
Sử dụng tiêu chuẩn ML, xác suất lỗi ký hiệu Ps(e) được biểu diễn dưới dạng hàm của α và N0 là bao nhiêu?
A. Ps(e) = 2 erfc
2α
√
N0
B. Ps(e) =
3
4
erfc
2α
√
N0
C. Ps(e) =
3
4
erfc
α
√
N0
D. Ps(e) = 3 erfc
2α
√
N0
Câu 7.9. Xét một hệ thống có chùm tín hiệu trong cơ sở trực chuẩn một chiều
(d = 1) gồm 16 tín hiệu (m = 16) đối xứng qua gốc tọa độ:
M = {sk = (2k − 1 − m)α, k = 1, 2, . . . , m}, α > 0.
129


![ce-lec trang 140](../assets/ce-lec/p0140.webp)


## Trang 141
<a id="p141"></a>

CHƯƠNG 7. HIỆU NĂNG BỘ THU
Khi gửi tín hiệu sT
∈ M qua kênh AWGN với mật độ phổ công suất nhiễu N0/2, nhận được r = sT + n, trong đó n là nhiễu Gaussian có phương sai σ^2 = N0/2.
Sử dụng tiêu chuẩn ML, xác suất lỗi ký hiệu Ps(e) dưới dạng hàm của tỉ số Eb
N0
là bao nhiêu?
A. Ps(e) =
15
8
erfc
2Eb
5N0
B. Ps(e) =
15
16
erfc
4Eb
85N0
C. Ps(e) =
15
16
erfc
Eb
85N0
D. Ps(e) =
15
8
erfc
4Eb
5N0
Câu 7.10. Xét một hệ thống có chùm tín hiệu trong cơ sở trực chuẩn hai chiều
(d = 2) gồm bốn tín hiệu (m = 4), được biểu diễn như sau:
M = {s1 = (α, 0), s2 = (0, α), s3 = (−α, 0), s4 = (0, −α)}, α > 0.
Khi gửi tín hiệu sT
∈ M qua kênh AWGN với mật độ phổ công suất nhiễu N0/2, nhận được r = sT + n, với n là nhiễu Gaussian có phương sai σ^2 = N0/2 trên mỗi trục.
Sử dụng tiêu chuẩn ML, xác suất lỗi ký hiệu Ps(e) biểu diễn dưới dạng hàm của tỉ số Eb
N0
là bao nhiêu khi Eb
N0
→ +∞?
A. Ps(e) = erfc
Eb
N0
B. Ps(e) =
3
4
erfc
Eb
N0
C. Ps(e) =
3
2
erfc
Eb
N0
D. Ps(e) = 2 erfc
Eb
N0
130


![ce-lec trang 141](../assets/ce-lec/p0141.webp)


## Trang 142
<a id="p142"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU
8.1 So sánh tỉ lệ lỗi bit của các chùm tín hiệu . . . . . . . . . . . 131
8.2 Xác suất lỗi tiệm cận . . . . . . . . . . . . . . . . . . . . . . . 134
8.3 Gán nhãn Gray . . . . . . . . . . . . . . . . . . . . . . . . . . 136
8.4 Mật độ phổ công suất của tín hiệu . . . . . . . . . . . . . . . 137
8.5 Mật độ phổ công suất của tín hiệu đối cực . . . . . . . . . . . 138
8.6 Trường hợp đặc biệt của tín hiệu đối cực . . . . . . . . . . . . 140
8.7 Hệ thống tuyến tính bất biến theo thời gian . . . . . . . . . . 142
8.8 Ví dụ hệ thống điều chế thông dải . . . . . . . . . . . . . . . . 143
8.9 Ví dụ mật độ phổ công suất của tín hiệu tắt dần trong miền thời gian . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 145
8.10 Tổng kết chương . . . . . . . . . . . . . . . . . . . . . . . . . 146
8.11 Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 147
Chương này trình bày các khái niệm và công cụ quan trọng để phân tích phổ tần và xác suất lỗi trong hệ thống truyền thông số. Trước hết, chúng ta nghiên cứu cách biểu diễn tín hiệu trong miền tần số thông qua mật độ phổ công suất (PSD) và mối quan hệ giữa PSD với hàm tự tương quan của tín hiệu. Tiếp theo, chương giới thiệu các trường hợp đặc biệt của tín hiệu đối cực, hệ thống tuyến tính bất biến theo thời gian (LTI) và tác động của đáp ứng tần số kênh truyền lên dạng phổ tín hiệu. Ngoài ra, các ví dụ thực tế về tín hiệu thông dải, tín hiệu tắt dần theo thời gian và bộ lọc thông thấp lý tưởng được trình bày nhằm giúp người học hình dung trực quan hơn.
Cuối cùng, chương phân tích công thức xác suất lỗi ký hiệu (SER) và xác suất lỗi bit (BER) ở miền tiệm cận, cùng với khái niệm gán nhãn Gray để tối ưu hiệu năng ở SNR cao.
8.1 So sánh tỉ lệ lỗi bit của các chùm tín hiệu
Với không gian tín hiệu nhị phân đối cực M = {s1 = −
√
Eb, s1 = +
√
Eb
} dưới
tác động của kênh nhiễu AWGN n ∼ N(0, N0/2), chúng ta có tỉ lệ lỗi bit
Prb(e)|antipodal =
1
2
erfc
Eb
N0
. (8.1)
131


**Bảng (nhận dạng tự động):**

| 8.1 | So sánh tỉlệlỗi bit của các chùm tín hiệu . . . . . . . . . . . 131 |
|---|---|
| 8.2 | Xác suất lỗi tiệm cận . . . . . . . . . . . . . . . . . . . . . . . 134 |
| 8.3 | Gán nhãn Gray . . . . . . . . . . . . . . . . . . . . . . . . . . 136 |
| 8.4 | Mật độphổcông suất của tín hiệu . . . . . . . . . . . . . . . 137 |
| 8.5 | Mật độphổcông suất của tín hiệu đối cực . . . . . . . . . . . 138 |
| 8.6 | Trường hợp đặc biệt của tín hiệu đối cực . . . . . . . . . . . . 140 |
| 8.7 | Hệthống tuyến tính bất biến theo thời gian . . . . . . . . . . 142 |
| 8.8 | Ví dụhệthống điều chếthông dải . . . . . . . . . . . . . . . . 143 |
| 8.9 | Ví dụ mật độ phổ công suất của tín hiệu tắt dần trong miền |
|  | thời gian . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 145 |
| 8.10 | Tổng kết chương . . . . . . . . . . . . . . . . . . . . . . . . . 146 |
| 8.11 | Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 147 |


![ce-lec trang 142](../assets/ce-lec/p0142.webp)


## Trang 143
<a id="p143"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU
Bây giờ chúng ta xem xét thêm về chúm tín hiệu trực giao với hai tín hiệu s1(t) và s2(t) như sau
M = s1(t) =
2Eb
T
cos(2πf0t), s2(t) =
2Eb
T
cos(2πf1t) , (8.2)
điều kiện |f1 − f0| = 1
T
đảm bảo tính trực giao của 02 tín hiệu. Chùm tín hiệu ở dạng rời rạc được định nghĩa như sau
M = {s1 = ( Eb, 0), s2 = (0, Eb)} (8.3) sau đó sử dụng hệ thống truyền thông với tín hiệu nhận r = s + n có các phần tử nhiễu tuân theo phân phối Gaussian N(0, N0/2) ta có công thức tính xác suất lỗi bit của hệ thống như sau
Prb(e)|orthogonal =
1
2
erfc
Eb
2N0
. (8.4)
Kết quả tỉ lệ lỗi bit trong (8.1) và (8.4) được minh họa ở Hình 8.1. Chúng ta quan sát thấy tín hiệu nhị phân đối cực có hiệu năng tốt hơn tín hiệu trực giao. Cụ thể, nếu chúng ta cố định giá trị BER, hệ thống với chùm tín hiệu đối cực sẽ yêu câu
Eb
N0
thấp hơn. Xem xét tỉ lệ^Eb
N0
= 12 dB, chùm tín hiệu nhị phân đối cực đạt được xác suất lỗi bit Prb(e) = 10^(−8). Trong khi, chùm tín hiệu trực giao có xác suất lỗi bit
Prb(e) = 5 × 10^(−5). Chúng ta lưu ý rằng giá trị xác suất cao hơn đồng nghĩa với việc hệ thống có hiệu năng kém hơn vì gây ra nhiều lỗi khôi phục tín hiệu hơn. Ngược lại, nếu cố định tỉ số Eb/N0
, hệ thống sử dụng chùm tín hiệu nhị phân đối cực sẽ có BER nhỏ hơn hệ thống với chùm tín hiệu trực giao. Để đạt được Prb(e) = 10^(−6), hệ thống với chùm tín hiệu nhị phân đối cực yêu cầu tỉ lệ năng lượng tín hiệu trên nhiễu Eb/N0 = 10.6 [dB]. Trong khi đó, hệ thống với chùm tín hiệu trực giao phải yêu cầu tỉ lệ này lên tới Eb/N0 = 13.6 [dB]. Điều này có nghĩa sử dụng tín hiệu nhị phân đối cực có lợi khoảng 3 [dB] so với tín hiệu trực giao. Bây giờ, chúng ta xem xét đường truyền thông có công suất tín hiệu nhận PR được biểu diễn như sau
PR = PT
GT GR
4πd
λ
2
, (8.5)
trong đó PT
là công suất truyền tín hiệu của bên phát; GT và GR tương ứng là hệ số tăng ích ăng-ten phát và ăng-ten thu; d là khoảng cách từ bên phát đến bên thu; và λ là bước sóng của sóng mang tín hiệu. Công thức (8.5) biểu thị mỗi quan hệ giữa công suất tín hiệu nhận và công suất tín hiệu phát trong môi trường suy hao không
132


## Trang 144
<a id="p144"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU
1E-14
1E-13
1E-12
1E-11
1E-10
1E-9
1E-8
1E-7
1E-6
1E-5
0.01
1E-4
1E-3
0.1
1
-2 0 2 4 6 8 10 12 14 16 18 20
Eb/N0 [dB]
Trực giao
Đối cực
BER
Hình 8.1: Đồ thị BER phụ thuộc vào hiệu suất hệ thống của tín hiệu đối cực và tín hiệu trực giao gian tự do. Một hệ thống sử dụng tín hiệu nhị phân đối cực có Prb(e) = 10^(−6) với công suất tín hiệu nhận được chỉ cần bằng một nửa công suất của hệ thống sử dụng tín hiệu trực giao. Bên cạnh đó, nếu cùng công suất truyền và xác suất lỗi bit, ta có
PR
|orthogonal
PR
|antipodal
=
d^2
antipodal
d^2
orthogonal
=
1
2
. (8.6)
Do đó, cùng công suất truyền, khoảng cách truyền của hệ thống sử dụng tín hiệu nhị phân đối cực sẽ lớn hơn hệ thống sử dụng tín hiệu trực giao
√
2 lần. Ngược lại,
trong cùng một khoảng cách truyền, giảm đi 1
2
công suất truyền nếu sử dụng tín
hiệu nhị phân đối cực (hoặc lợi hơn do sử dụng ăng-ten truyền nhỏ hơn). Tóm lại hệ thống dùng tín hiệu đối cực có BER thấp hơn tại cùng mức năng lượng so với tín hiệu trực giao, mang lại hiệu quả năng lượng. Tuy nhiên, tín hiệu trực giao lại có ưu điểm trong các hệ thống không đồng bộ hoặc môi trường fading do tính chất dễ tách biệt trong không gian tín hiệu. Vì vậy, lựa chọn giữa hai loại tín hiệu phụ thuộc vào yêu cầu cân bằng giữa hiệu suất năng lượng và khả năng chống nhiễu của hệ thống.
Trong trường hợp tổng quát, với hai chùm tín hiệu M1 và M2 có xác suất lỗi bit tương ứng như sau
Prb(e)|1 ≈ erfc y1
Eb
N0
, (8.7)
Prb(e)|2 ≈ erfc y2
Eb
N0
, (8.8)
133


![ce-lec trang 144](../assets/ce-lec/p0144.webp)


## Trang 145
<a id="p145"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU với y1 và y2 là hai hệ số điều khiển. Nếu y1 > y2
, hệ thống sử dụng chùm tín hiệu
M1
có hiệu năng tốt hơn (BER thấp hơn) hệ thống sử dụng chùm tín hiệu M2 do đặc tính đơn điệu giảm của hàm erfc(x).
8.2 Xác suất lỗi tiệm cận
Một trường hợp cần quan tâm trong thiết kế hệ thống đó chính là giả thiết tiệm cận (Eb/N0 → ∞). Điều này có thể đạt được khi năng lượng bit lớn hơn rất nhiều mật độ năng lượng của nhiễu Eb
≫ N0
. Khi có lỗi khôi phục tín hiệu xảy ra ở phía thu, gần như chỉ có thể xảy ra ở vùng Voronoi lân cận ứng với các tín hiệu có khoảng cách nhỏ nhất. Chúng ta có thể chứng minh rằng xác suất lỗi ký hiệu trong trường hợp tiệm cận được tính xấp xỉ như sau
Prs(e) ≈
1
2
Aminerfc
d^2
min
4N0
, (8.9)
với khoảng cách dmin
là khoảng cách giữa các tín hiệu lân cận đến s1 là nhỏ nhất được định nghĩa như sau dmin = min s1
,sj
∈M,s1
̸=sj
dE(s1, sj). (8.10)
Ở đây dE = ∥sj − s1∥ = (sj[1] − s1[1])^2 + . . . + (sj[d] − s1[d])^2. Công thức (8.10) giả sử vai trò của các tín hiệu là như nhau, do đó chúng ta có thể lấy s1 là tín hiệu tham chiếu để tính toán xác suất lỗi xấp xỉ ở miền tiệm cận. Trong công thức (8.9),
Amin
là tổng số tín hiệu láng giềng có khoảng cách bé nhất với tham chiếu là s1 dE(sj, s1) = dmin
. Tương tự, chúng ta có công thức xấp xỉ với tỉ lệ lỗi bit (BER) như sau
Prb(e) ≈
1
2
wmin
k
erfc
d^2
min
4N0
(8.11)
trong đó k = log2
m và wmin
là tổng khoảng cách Hamming của các tín hiệu láng giềng ứng với dmin
. Cụ thể wmin
được định nghĩa như sau
wmin =
sj
:dE
(s1
,sj
)=dmin
dH(v1, vj), (8.12)
trong đó v1
và vj
là các chuỗi nhị phân tương ứng với tín hiệu s1 và sj thông qua gán nhãn nhị phân; dH(v1, vj) là khoảng cách Hamming của hai véc-tơ v1 và vj
.
Các công thức tỷ lệ lỗi xấp xỉ trong (8.9) và (8.11) là giới hạn trên (hiểu theo nghĩa chất lượng tín hiệu tốt hơn rất nhiều nhiễu) và có thể được xem là giá trị xấp xỉ của các xác suất thực trong trường hợp SNR cao.
134


![ce-lec trang 145](../assets/ce-lec/p0145.webp)


## Trang 146
<a id="p146"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU
Ví dụ 8.1. Xem xét tín hiệu 4-PSK có chòm sao điều chế với quá trình gán nhãn nhị phân như sau e : H2 ↔ M v0 = (00) ↔ s0 v1 = (01) ↔ s1 v2 = (11) ↔ s2 v3 = (10) ↔ s3
(8.13)
Các tín hiệu s0 = (a, a), s1 = (−a, a), s2 = (−a, −a), s3 = (a, −a) và quá trình gán nhãn nhị phân được minh họa ở Hình 8.2.
Hình 8.2: Gray labelling 4-PSK
Chúng ta có tín hiệu s0
và s2
là hàng xóm của tín hiệu s1
với khoảng cách tối
thiểu dmin
được tính như sau
dmin = ∥s1 − s0∥ = ∥s2 − s1∥ = 2a. (8.14)
Bởi vì 2 tín hiệu cho khoảng cách dmin
nên chúng ta có Amin = 2. Tín hiệu s2
và s0
có khoảng cách Hamming dH(v2, v1) = dH(v0, v1) = 1, do đó wmin được tính wmin = dH(v2, v1) + dH(v0, v1) = 2. (8.15)
Sử dụng các kết quả dmin
, Amin
, và wmin
, chúng ta có xác suất lỗi ký hiệu (SER) và
135


![ce-lec trang 146](../assets/ce-lec/p0146.webp)


## Trang 147
<a id="p147"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU xác suất lỗi bit được tính như sau
Prs(e) ≈ erfc
d^2
min
4N0
= erfc
a
√
N0
, (8.16)
Prb(e) ≈
1
2
erfc
d^2
min
4N0
=
1
2
erfc
a
√
N0
. (8.17)
Với a =
√
Eb
và Eb
là năng lượng của mỗi bit nhị phân, chúng ta có công thức xấp xỉ SER và BER như sau
Prs(e) ≈ erfc
Eb
N0
, (8.18)
Prb(e) ≈=
1
2
erfc
Eb
N0
. (8.19)
Tại miền tiệm cận Eb/N0 → ∞, Prs(e) = 2Prb(e). Do đó, các công thức xấp xỉ tiệm cận có thể cho chúng ta quan sát rõ hơn về hiệu năng của hệ thống.
8.3 Gán nhãn Gray
Bởi vì khoảng cách Hamming dH(vj, v1) ≥ 1, ∀j, do đó chúng ta có
Amin ≤ wmin, (8.20)
dấu bằng xảy ra cũng là trường hợp tối ưu Amin = wmin khi dH(vj, v1) = 1 với các tín hiệu lân cận cho khoảng cách dmin
. Quá trình gán nhãn nhị phân đảm bảo yêu cầu này gọi là gán nhãn Gray (gray labelling) hoặc mã hóa Gray (Gray coding).
Định nghĩa 8.1. Cho tín hiệu si
liên kết với véc-tơ nhị phân vi
qua ánh xạ ngược
vi = e^(−1)(si). Tất cả các tín hiệu liền kề của si
(có dmin
nhỏ nhất với si
) được gán
nhãn từ các vec-tơ nhị phân có khoảng cách Hamming dH(vj, vi) = 1. Theo phương pháp gán nhãn Gray, tỷ lệ lỗi ký tự (SER) và lỗi bit (BER) được tối thiểu hóa tại miền tiệm cận khi Eb/N0 → ∞.
Gán nhãn Gray là một phương pháp ánh xạ các điểm trong chòm sao tín hiệu sang chuỗi nhị phân sao cho hai điểm lân cận chỉ khác nhau đúng một bit. Kỹ thuật này đặc biệt quan trọng trong truyền thông số vì giúp giảm xác suất lỗi bit (BER) khi xảy ra nhầm lẫn giữa các ký hiệu gần nhau trong không gian tín hiệu. Thay vì sử dụng mã nhị phân thông thường, vốn có thể dẫn đến sự khác biệt nhiều bit giữa các điểm lân cận, gán nhãn Gray đảm bảo rằng lỗi ký hiệu chỉ gây ra tối đa một lỗi bit. Ưu điểm này trở nên đặc biệt hữu ích trong các hệ thống có nhiễu Gaussian, nơi sai số chủ yếu đến từ các điểm gần nhất. Nhờ đó, gán nhãn Gray giúp cải thiện
136


![ce-lec trang 147](../assets/ce-lec/p0147.webp)


## Trang 148
<a id="p148"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU đáng kể hiệu suất hệ thống. Phương pháp này được ứng dụng rộng rãi trong các tiêu chuẩn truyền thông hiện đại như Wi-Fi, LTE, và 5G. Tóm lại, gán nhãn Gray là một chiến lược đơn giản nhưng hiệu quả nhằm tối ưu hóa khả năng chống lỗi của các hệ thống truyền thông số. Ví dụ về gán nhãn Gray cho 4-PSK được minh họa ở
Hình 8.2.
8.4 Mật độ phổ công suất của tín hiệu
Chúng ta mong muốn nghiên cứu các đặc tính trong miền tần số của tín hiệu truyền s(t) thông qua hàm mật độ phổ công suất Gs(f) và định nghĩa băng thông phù hợp của tín hiệu. Mật độ phổ công suất (power spectrum density-PSD) của một tín hiệu s(t) biểu thị phân bố năng lượng trung bình của tín hiệu trong miền tần số.
Về mặt toán học, Gs(f) được tính như sau
Gs(f) = F{Rs(τ)}
=
∞
−∞
Rs(τ) exp(−j2πfτ)dτ,
(8.21)
trong đó F{·} là phép biến đổi Fourier; Rs(τ) = E{s(t)s(t + τ)} là hàm tự tương quan. Công thức (8.21) chỉ ra rằng mật độ phổ công suất của tín hiệu là biến đổi
Fourier hàm tự tương quan của tín hiệu đó. Công suất của tín hiệu trong miền tần số được tính như sau
Ps =
∞
−∞
Gs(f)df. (8.22)
Bên cạnh đó, dựa vào hàm mật độ phổ công suất, chúng ta có định nghĩa băng thông của tín hiệu s(t) như sau.
Định nghĩa 8.2. Băng thông của tín hiệu s(t) là khoảng tần số chứa phần lớn giá trị của hàm mật độ phổ công suất Gs(f).
Ví dụ 8.2. Cho tín hiệu s(t) theo phân phối Gaussian s(t) ∼ (0, σ^2). Hàm tự tương quan của nhiễu Gaussian như sau
Rs(τ) = σ^2δ(τ), (8.23)
nghĩa là các giá trị tại hai thời điểm khác nhau là không tương quan (độc lập). Hàm mật độ phổ công suất của tín hiệu Gaussian được tính như sau
Gs(f) = F{Rs(τ)}
= σ^2,
(8.24)
tức là phổ phẳng hoàn toàn, có cùng công suất ở mọi tần số. Dựa vào Định nghĩa 8.2, băng thông của nhiễu trắng là vô hạn.
137


![ce-lec trang 148](../assets/ce-lec/p0148.webp)


## Trang 149
<a id="p149"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU
8.5 Mật độ phổ công suất của tín hiệu đối cực
Xem xét chùm tín hiệu lưỡng cực M = {s1(t) = +APT (t), s2(t) = −APT (t)}.
Đây là không gian tín hiệu một chiều (d = 1), với cơ sở véc-tơ trực chuẩn
B = b1(t) =
1
√
T
PT (t) . (8.25)
Do vậy, các tín hiệu trong chùm tín hiệu M có thể biểu diễn dạng vec-tơ rời rạc như sau
M = {s1 = +α, s2 = −α}, (8.26)
với α = A
√
T. Bây giờ chúng ta có thể biểu diễn dạng sóng truyền của tín hiệu lưỡng cực. Trong chu kỳ đầu tiên [0, T], phía phát gửi một trong hai tín hiệu sau s1(t) = +αb1(t) hoặc s2(t) = −αb1(t). (8.27)
Tương tự, trong chu kỳ bất kỳ [nT, (n + 1)T], phía phát sẽ truyền đi một trong hai tín hiệu sau s1(t − nT) = (+α)b1(t − nT) hoặc s2(t − nT) = (−α)b1(t − nT). (8.28)
Tổng hợp (8.27) và (8.28), chúng ta có thể biểu diễn dạng công thức toán học của dạng sóng của tín hiệu truyền đi theo thời gian như sau s(t) =
∞
n=0
a[n]p(t − nT), (8.29)
với a[n] ∈ {+α, −α} và p(t) = b1(t). Trường hợp tổng quát hơn với chùm tín hiệu đối cực (antipodal signal) một chiều bao gồm m tín hiệu như sau
M = {s1 = α1, s2 = α2, . . . , sm = αm} ⊆ R. (8.30) với tín hiệu trực chuẩn b1(t) định nghĩa trong (8.25), dạng sóng truyền theo thời gian vẫn sẽ có như (8.29) với p(t) = b1(t) và a[n] ∈ {α1, . . . , αi, . . . , αm}. Lưu ý rằng, chuỗi a[n] bao gồm các biến ngẫu nhiên có tính dừng (stationary). Các kí hiệu độc lập thống kê và có phân bố đều (uniform distribution) với xác suất
Pr(a[n] = αi) =
1
m
, (8.31)
138


![ce-lec trang 149](../assets/ce-lec/p0149.webp)


## Trang 150
<a id="p150"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU với m là tổng số tín hiệu trong chùm tín hiệu. Giá trị trung bình µa và phương sai σ^2 a của mỗi tín hiệu được tính như sau µa =
1
m
m
i=1
αi, σ^2
a
=
1
m
m
i=1
(αi − µa)^2. (8.32)
Từ kết quả đạt được về mặt thống kê, chúng ta có thể tính được mật độ phổ công suất của tín hiệu trong điều chế một chiều nhiều mức như sau.
Định lý 8.1. Xem xét tiến trình ngẫu nhiên s(t) = ∞ n=−∞
(a[n]p(t − nT)) với a[n]
là một chuỗi có tính chất dừng của biến ngẫu nhiên có Ma(i) = E{a[n]a[n + i]} và p(t) là tín hiệu thực với giá trị sau biến đổi Fourier là P(f). Hàm mật độ phổ công suất Gs(f) của tín hiệu s(t) được tính như sau
Gs(f) = Sa(f)
|P(f)|2
T
, (8.33)
với Sa(f) =
i
Ma(i) exp(−j2πfτ).
Chứng minh. Để tính được hàm mật độ phổ công suất sử dụng (8.33), trước tiên chúng ta cần tính hàm tự tương quan của một tiến trình ngẫu nhiên như sau
Rs(τ) =
1
T
T
0
Mss(t + τ, t)dt (8.34)
với Mss(t + τ, t) = E{s(t + τ)s(t)}. Sử dụng định nghĩa s(t), Mss(t + τ, t) được tính như sau
Mss(t + τ, t) = E
∞
m=−∞
a[m]p(t + τ − mT)
∞
n=−∞
a[n]p(t − nT)
=
∞
m=−∞
∞
n=−∞
E{a[m]a[n]}p(t + τ − mT)p(t − nT)
=
∞
m=−∞
∞
n=−∞
Ma(m − n)p(t + τ − mT)p(t − nT),
(8.35)
nhờ vào tính cho trước (deterministic) của p(t) để đưa kỳ vọng vào bên trong của tổng. Đăt i = m − n, chúng ta có m = n + i và (8.35) tương đương với
Mss(t + τ, t) =
∞
i=−∞
∞
n=−∞
Ma(i)p(t + τ − nT − iT)p(t − nT). (8.36)
139


![ce-lec trang 150](../assets/ce-lec/p0150.webp)


## Trang 151
<a id="p151"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU
Sử dụng (8.36) vào (8.34), hàm tự tương quan có thể được tính như sau
Rs(τ) =
1
T
∞
i=−∞
Ma(i)
∞
n=−∞
T
0
p(t + τ − nT − iT)p(t − nT)dt. (8.37)
Đặt t′ = (t − nT) ta có dt = dt′. Do đó, (8.37) tương đương với
Rs(τ) =
1
T
∞
i=−∞
Ma(i)
∞
n=−∞
−(n−1)T
−nT
p(t′ + τ − iT)p(t′)dt′
=
1
T
∞
i=−∞
Ma(i)
∞
−∞
p(t′ + τ − iT)p(t′)dt′.
(8.38)
Sử dụng Rs(τ) trong (8.38) vào định nghĩa của hàm mật độ phổ công suất trong
(8.33), chúng ta nhận được
Gs(f) =
∞
−∞
1
T
∞
i=−∞
Ma(i)
∞
−∞
p(t′ + τ − iT)p(t′)dt′ exp(−j2πfτ)dτ.
(8.39)
với t′′
= t′ + τ − iT chúng ta có τ = t′′ − t′ + iT. Điều này dẫn đến exp(−j2πfτ) =
exp(−j2πft′′
) exp(−j2πft′) exp(−j2πfiT). Do đó, hàm mật độ phổ công suất của tín hiệu s(t) trong (8.39) được xử lý tiếp như sau
Gs(f) =
1
T
∞
i=−∞
Ma(i)×
∞
−∞
∞
−∞
p(t′′
+ τ)p(t′) exp(−j2πft′′
) exp(−j2πft′) exp(−j2πfiT)dt′dt′′
=
1
T
∞
i=−∞
Ma(i)e−j2πfiT
∞
−∞
p(t′′
) exp(−j2πft′′
)dt′′
∞
−∞
p(t′) exp(j2πft′)dt′
=
1
T
Sa(f)P(f)P∗(f),
(8.40)
với Sa(f) = ∞
i=−∞
Ma(i)e−j2πfiT và P∗(f) là liên hợp phức của P(f). Do đó, chũng ta đạt được kết quả như trong định lý.
8.6 Trường hợp đặc biệt của tín hiệu đối cực
Bây giờ chúng ta xem xét trường hợp đặc biệt của tín hiệu đối cực với các ký hiệu độc lập thống kê và giá trị kỳ vọng µa = 0. Sử dụng không gian tín hiệu một chiều đối cực qua gốc tọa độ, với i ̸= 0 ta có
Ma(i) = E{a[n + i]a[n]} (a)
= E{a[n + i]}E{a[n]} (b)
= 0, (8.41)
140


![ce-lec trang 151](../assets/ce-lec/p0151.webp)


## Trang 152
<a id="p152"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU trong đó (a) đạt được là do biên độ a[n + i] và a[n] độc lập thống kê; (b) đạt được và do kỳ vọng E{a[n + i]} = E{a[n]} = µa = 0. Với i = 0, Ma(i) được tính như sau
Ma(i) = E{(a[n])^2}
= σ^2
a
,
(8.42)
bằng cách sử dụng tính chất E{(a[n])^2} = σ^2 a
+ µ^2
a
và µa = 0. Do đó, giá trị Sa(f)
được tính như sau
Sa(f) =
∞
i=−∞
Ma(i) exp(−j2πfi)
= σ^2
a
.
(8.43)
Do đó, mật đô phổ công suất của tín hiệu đối cực có kỳ vọng µ = 0 được đơn giản hóa như sau
Gs(f) = σ^2
a
|P(f)|2
T
(8.44)
Đối với chùm tín hiệu một chiều đối cực qua gốc tọa độ có kỳ vọng µa = 0, mật độ phổ công suất của tín hiệu truyền s(t) tỷ lệ với |P(f)|2.
Ví dụ 8.3. Xem xét chùm tín hiệu M = {s1(t) = +APT (t), s2(t) = −APT (t)}.
Đây là không gian một chiều (d = 1), với cơ sở véc-tơ trực chuẩn B = {b1(t) =
1
√
T
PT (t)}. Do vậy, chùm tín hiệu M biểu diễn dạng véc-tơ rời rạc như sau
M = {s1 = (+α), s2 = −α}, (8.45)
với α = A
√
T. Chúng Ta có thể biểu diễn dạng công thức toán học của tín hiệu truyền như sau s(t) =
∞
n=0
(a[n]p(t − nT)), a[n] ∈ {+α, −α}, p(t) = b1(t). (8.46)
Đặc điểm thống kê của chuỗi a[n] bao gồm: giá trị kỳ vọng µa = 0.5(α − α) = 0 và phương sai (σa)^2 = 0.5((α)^2 + (α)^2) = (α)^2 = A^2T. Bên cạnh đó chuỗi a[n] gồm các kí hiệu độc lập thống kê. Hàm mật độ phổ công suất của tín hiệu s(t) được định nghĩa như sau
Gs(f) = σ^2
a
|P(f)|2
T
, (8.47)
với p(t) = b1(t) = 1
√
T
PT (t). Bây giờ, chúng ta giới thiệu hàm sinc(x) = sin(πx) πx
, đây
chính là dạng biến đổi Fourier của xung hình chữ nhật. Do đó, biến đổi Fourier của
141


![ce-lec trang 152](../assets/ce-lec/p0152.webp)


## Trang 153
<a id="p153"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU p(t) được biểu diễn như sau
P(f) =
√
Tsinc(fT)e−jπfT
=
√
T
sin(πfT)
πfT
e−jπfT ,
(8.48)
với (a) sử dụng định nghĩa của hàm sinc. Do vậy, hàm mật độ phổ công suất của chùm tín hiệu này là
Gs(f) = A^2T
sin(πfT)
πfT
2
, (8.49)
và được minh họa như trong Hình (8.3). Đây là hàm mật độ phổ công suất ở băng
Hình 8.3: Mật độ phổ công suất của xung đối cực có kỳ vọng µa
= 0
tần cơ sở do công suất tập trung quanh gốc tọa độ. Giá trị của phổ bằng 0 tại các tần số là bội của tần số cơ bản f0 = 1
T
. Búp chính là nơi công suất tập trung nhiều nhất và có độ rộng băng tần ∆f = f2 − f1 = 2
T
trải dài từ f1 = − 1
T
đến f2 = + 1
T
.
Tất cả các búp phụ đều có độ rộng 1
T
với cường độ giảm dần khi f → −∞ hoặc
f → ∞.
8.7 Hệ thống tuyến tính bất biến theo thời gian
Trong lĩnh vực truyền thông số và xử lý tín hiệu, hệ thống tuyến tính bất biến theo thời gian đóng vai trò cốt lõi trong việc mã hóa thông tin số để truyền qua các môi trường vật lý khác nhau. Tín hiệu băng tần cơ sở là tín hiệu gốc, chưa được điều chế, thường tồn tại dưới dạng chuỗi bit hoặc tín hiệu tương tự. Quá trình xử lý được thực hiện nhằm biến đổi tín hiệu này thành dạng tín hiệu phù hợp với đặc tính của kênh truyền dẫn, tăng hiệu quả sử dụng phổ tần, giảm nhiễu, và hỗ trợ các kỹ thuật đa truy cập trong hệ thống truyền thông. Tín hiệu truyền sẽ đi qua một điều chế băng tần cơ bản với hàm đáp ứng tần số H(f) như mô tả ở Hình 8.4. Cụ thể,
Hình 8.4 biểu diễn một hệ thống xử lý tín hiệu tuyến tính bất biến theo thời gian
142


![ce-lec trang 153](../assets/ce-lec/p0153.webp)


## Trang 154
<a id="p154"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU
H(f)
s(t) r(t)
Hình 8.4: Hệ thống xử lý tín hiệu có đáp ứng tần số H(f) trong miền tần số. Trong đó, s(t) là tín hiệu vào phụ thuộc theo thời gian, đi qua một hệ thống có hàm truyền đạt H(f), và tạo ra tín hiệu đầu ra r(t). Hàm truyền đạt
H(f) mô tả cách hệ thống tác động lên các thành phần tần số của tín hiệu. Khi tín hiệu s(t) được biến đổi Fourier thành S(f), hệ thống sẽ nhân phổ này với H(f), tạo ra phổ đầu ra R(f) = H(f)S(f). Sau đó, tín hiệu đầu ra trong miền thời gian r(t) được khôi phục bằng phép biến đổi Fourier ngược từ R(f). Mô hình này thường được dùng để phân tích hoặc thiết kế các bộ lọc tín hiệu nhằm điều chỉnh các thành phần tần số theo mục tiêu mong muốn. Nếu hàm mật độ phổ công suất của tín hiệu vào Gs(f) không giới hạn trong trục tần số, thì chỉ kênh lý tưởng với đáp ứng tần số H(f) = 1 mới không tạo ra méo tín hiệu. Điều này được quan sát thông qua biểu diễn hàm mật độ phổ của r(t) như sau
Gr(f) = |H(f)|2 Gs(f). (8.50)
Với một kênh có đáp ứng tần số H(f), ta phải thiết kế một tín hiệu truyền sao cho phổ Gs(f) tập trung quanh khu vực tần số mà H(f) là “good”. Theo cách này, tín hiệu nhận được sẽ xấp xỉ tín hiệu truyền.
8.8 Ví dụ hệ thống điều chế thông dải
Chúng ta xem xét tín hiệu có dạng sóng truyền truyền được định nghĩa như sau s(t) =
+∞
n=0
a[n]p(t − nT), với a[n] ∈ {+α, −α}, p(t) = b1(t), (8.51) trong đó chuỗi a[n] có đặc tính thống kê bao gồm giá trị kỳ vọng µa = 0.5(−α+α) =
0 và phương sai σ^2
a
= 0.5(α^2 + α^2) = α^2 = A^2T
2
. Do đó, hàm mật độ phổ công suất
Gs(f) được định nghĩa như trong (8.47). Bây giờ chúng ta xem xét hàm số p(t) = b1(t)
=
2
T
PT (t) cos(2πf0t),
(8.52)
143


![ce-lec trang 154](../assets/ce-lec/p0154.webp)


## Trang 155
<a id="p155"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU và p(t) có biến đổi Fourier biểu diễn theo hàm sinc như sau
P(f) =
√
2T
sin(πfT)
πfT
exp(−jπfT)
1
2
(δ(f − f0) + δ(f + f0)) (8.53)
=
T
2
sin(π(f − f0)T)
π(f − f0)T
+
sin(π(f + f0)T)
π(f + f0)T
exp(−jπfT) (8.54)
Từ kết quả trong (8.53), |P(f)|2 được diễn đạt như sau
|P(f)|2 =
T
2
sin(π(f − f0)T)
π(f − f0)T
2
+
sin(π(f + f0)T)
π(f + f0)T
2
(8.55)
Kết hợp kết quả trong (8.55) và (8.47) chúng ta có hàm mật độ phổ công suất Gs(f) được biểu diễn như sau
Gs(f) =
A^2T
4
sin(π(f − f0)T)
π(f − f0)T
2
+
sin(π(f + f0)T)
π(f + f0)T
2
, (8.56)
và minh họa của Gs(f) theo tần số như Hình 8.5. Đây là phổ thông dải (bandpass)
(có tần số dao động f0 ̸= 0). Chúng ta lưu ý rằng mật độ phổ tần số Gs(f) = 0 tại các tần số là bội của 1
T
. Búp chính (hài bậc không) của Gs(f) có độ rộng 2
T
với trung
tâm tại tần số f0
. Các búp phụ khác (hài bậc cao) có độ rộng 1
T
và cường độ giảm
dần khi tần số f → −∞ hoặc f → ∞. Bây giờ chúng ta xem xét điều chế tuyến tính
Hình 8.5: Mật độ phổ công suất Gs
(f) sử dụng điều chế thông dải
(linear modulation). Cụ thể tín hiệu có dạng sóng truyền s(t) = +∞ n=0 a[n]p(t−nT) với hàm mật độ phổ công suất định nghĩa như (8.47). Nếu chúng ta xem xét một
144


![ce-lec trang 155](../assets/ce-lec/p0155.webp)


## Trang 156
<a id="p156"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU dạng sóng truyền mới được định nghĩa như sau s′(t) =
n=0
a[n]p′(t − nT), (8.57)
với p′(t) = p(t) cos(2πf0t). Sử dụng biến đổi Fourier của hàm điều hòa, hàm mật độ phổ công suất của tín hiệu s′(t) sẽ được biểu diễn như sau
Gs′
(f) =
1
4
(Gs(f − f0) + Gs(f + f0)), (8.58)
nghĩa là hàm mật độ phổ công suất Gs′
(f) được dịch đi từ hàm gốc Gs(f) trong miền tần số xung quanh f0
.
8.9 Ví dụ mật độ phổ công suất của tín hiệu tắt dần trong miền thời gian
Chúng ta xem xét chùm tín hiệu được định nghĩa như sau
M = s1(t) = +A
sin πt
T
πt
T
, s2(t) = −A
sin πt
T
πt
T
, (8.59)
đây là chùm tín hiệu biểu diễn trong không gian tín hiệu một chiều từ cơ sở véc-tơ trực chuẩn
B = b1(t) =
1
√
T
sin(πt
T
)
(πt
T
)
(8.60)
Sử dụng cơ sở véc-tơ trực chuẩn này, chúng ta có thể biểu diễn chùm tín hiệu dạng rời rạc như sau
M = {s1 = +α, s2 = −α} , (8.61)
với α = A
√
T. Dạng sóng truyền của tín hiệu phát được biểu diễn như sau s(t) =
+∞
n=0
a[n]p(t − nT), với a[n] ∈ {+α, −α}, p(t) = b1(t), (8.62)
Trong đó chuỗi a[n] bao gồm các biến ngẫu nhiên độc lập thống kê có kỳ vọng µa = 0.5(−α + α) = 0 và phương sai σ^2 a
= 0.5(α^2 + α^2) = α^2 = A^2T. Do đó, hàm
mật độ phổ công suất Gs(f) được biểu diễn như sau
Gs(f) = A^2|P(f)|2, (8.63)
với p(t) = b1(t) = 1
√
T
sin(πt
T
)
πt
T
, đây là bộ lọc thông thấp với biến đổi Fourier hằng số giữa − 1
2T
và + 1
2T
. Thật vậy, sử dụng công thức biến đổi Fourier của hàm sinc,
145


![ce-lec trang 156](../assets/ce-lec/p0156.webp)


## Trang 157
<a id="p157"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU chúng ta có phổ của hàm p(t) như sau
P(f) =
√
Trect 1
T
(f), (8.64)
trong đó xung chữ nhật rect 1
T
(f) được định nghĩa như sau
rect 1
T
(f) =
⎧
⎨
⎩
1, nếu |f| ≤ 1
2T
,
0, nếu f| ≥ 1
2T
.
(8.65)
Do đó, công suất |P(f)|2 được tính từ (8.64) và (8.65) như sau
|P(f)|2 = Trect 1
T
(f). (8.66)
Sử dụng kết quả trong (8.66) vào (8.63), chúng ta có mật độ phổ công suất của s(t) được biểu diễn như sau
Gs(f) = A^2Trect 1
T
(f). (8.67)
Hình 8.6 biểu diễn Gs(f) là một cửa sổ lọc hình chữ nhật trong miền tần số.
Hình 8.6: Hàm mật độ phổ công suất của bộ lọc thông thấp lý tưởng
8.10 Tổng kết chương
Trong chương này, chúng ta đã:
- Nắm vững khái niệm mật độ phổ công suất (PSD) và mối liên hệ với hàm tự tương quan tín hiệu.
- Phân tích PSD của tín hiệu đối cực trong trường hợp tổng quát và trường hợp đặc biệt µa = 0.
146


![ce-lec trang 157](../assets/ce-lec/p0157.webp)


## Trang 158
<a id="p158"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU
- Hiểu tác động của hệ thống LTI và đáp ứng tần số H(f) đến phổ tín hiệu đầu ra.
- Xem xét các ví dụ cụ thể: tín hiệu điều chế thông dải, tín hiệu tắt dần, và bộ lọc thông thấp lý tưởng.
- Nghiên cứu công thức tính SER và BER tiệm cận, xác định các tham số dmin, Amin, wmin
.
- Tìm hiểu lợi ích của gán nhãn Gray trong việc giảm BER ở SNR cao.
Kiến thức của chương là nền tảng quan trọng để phân tích và thiết kế hệ thống truyền thông số, đặc biệt trong việc tối ưu dạng sóng, cấu trúc chòm sao điều chế và đáp ứng phổ phù hợp với kênh truyền.
8.11 Bài tập
8.11.1 Bài tập tự luận
Bài tập 8.1. Cho hệ thống sử dụng chùm tín hiệu M = {s1(t), . . . , sm(t)} với kênh truyền AWGN định nghĩa như sau r(t) = si(t) + n(t) trong đó n(t) ∼ N(0, N0/2).
Phía thu khôi phục tín hiệu dùng bộ lọc phối hợp, hoặc tương đương với phát hiện theo khoảng cách Euclid trong không gian tín hiệu. Chúng ta rời rạc hóa các tín hiệu sj(t) và si(t) sử dụng cơ sở trực chuẩn đạt được các véc-tơ tương ứng sj và si
.
Với j ̸= i, chứng minh công thức tính xác suất lỗi sau
Pr(sR = sj|sT = si) =
1
2
erfc
d
4N0
, (8.68)
với d = ∥sj − si∥2.
Bài tập 8.2. Xét tín hiệu 4-PSK với năng lượng mỗi bit Eb truyền qua kênh AWGN.
Hãy thực hiện các yêu cầu sau
1. Xác định dmin
, Amin
và wmin
của chòm sao điều chế sử dụng gán nhãn Gray.
2. Sử dụng công thức tiệm cận, tính xấp xỉ SER và BER khi Eb/N0 = 12 dB.
Bài tập 8.3. Một tín hiệu điều chế đối cực M = {±APT (t)} có dạng sóng p(t) =
1
√
T
PT (t). Hãy thực hiện các yêu cầu sau
1. Tính phương sai σ^2
a
của chuỗi ký hiệu a[n] khi µa = 0.
2. Xác định mật độ phổ công suất Gs(f) và vẽ đồ thị Gs(f) theo f.
Bài tập 8.4. Một tín hiệu điều chế thông dải có p(t) = 2
T
PT (t) cos(2πf0t). Hãy
thực hiện các yêu cầu sau
1. Xác định và vẽ |P(f)|2.
147


![ce-lec trang 158](../assets/ce-lec/p0158.webp)


## Trang 159
<a id="p159"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU
2. Viết công thức Gs(f) và chỉ rõ búp chính, búp phụ, độ rộng băng tần.
Bài tập 8.5. Cho một hệ thống M-PSK với M = 8, năng lượng mỗi bit Eb
, truyền
qua kênh AWGN. Hãy thực hiện các yêu cầu sau
1. Viết biểu thức tổng quát xác suất lỗi ký hiệu (SER) theo công thức miền tiệm cận.
2. Sử dụng Eb/N0 = 15 dB, tính xấp xỉ SER và BER cho gán nhãn Gray.
Bài tập 8.6. Một tín hiệu tắt dần trong miền thời gian có dạng p(t) = sin(πt/T) πt/T
. Hãy
xác định các yêu cầu sau
1. Tìm biến đổi Fourier P(f) của p(t) và biểu diễn dưới dạng hàm rect.
2. Xác định và vẽ hàm mật độ phổ công suất Gs(f) khi A = 1 và T = 1 [s].
8.11.2 Bài tập trắc nghiệm
Câu 8.1. Xét tín hiệu có dạng s(t) = e−|t|. Biểu thức của phổ biên độ |S(f)| của tín hiệu này là gì?
A. |S(f)| =
1
π(1 + 4π^2f^2)
B. |S(f)| =
2
1 + 4π^2f^2
C. |S(f)| =
1
1 + 4π2f^2
D. |S(f)| =
2π
1 + 4π^2f^2
Câu 8.2. Xét tín hiệu có dạng
s(t) = A cos(2πf0t) e−2πf1
t.
Biểu thức của biến đổi Fourier S(f) của tín hiệu này là gì?
A. S(f) =
A
2
δ(f + f1 − f0) + δ(f + f1 + f0)
B. S(f) = A δ(f − f1 − f0) + δ(f − f1 + f0)
C. S(f) =
A
2
δ(f − f1 − f0) + δ(f − f1 + f0)
D. S(f) = A δ(f + f1 − f0) + δ(f + f1 + f0)
Câu 8.3. Xét tín hiệu có dạng s(t) = A cos(2πf0t), 0 ≤ t ≤ T. Biểu thức của hàm mật độ phổ công suất (Power Spectral Density – PSD) Ss(f) của tín hiệu này là gì?
A. Ss(f) =
A^2T
4
sinc2 T(f − f0) + sinc2 T(f + f0)
B. Ss(f) =
A^2T
2
sinc2 T(f − f0) + sinc2 T(f + f0)
148


![ce-lec trang 159](../assets/ce-lec/p0159.webp)


## Trang 160
<a id="p160"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU
C. Ss(f) =
A^2
4T
sinc2 T(f − f0) + sinc2 T(f + f0)
D. Ss(f) =
A^2
2T
sinc2 T(f − f0) + sinc2 T(f + f0)
Câu 8.4. Xét hàm mật độ phổ công suất (Power Spectral Density – PSD) của tín hiệu ngẫu nhiên dừng rộng. Trong các phát biểu sau đây, phát biểu nào đúng?
A. Hàm mật độ phổ công suất của một tín hiệu có thể được xác định bằng cách lấy biến đổi Fourier của hàm tự tương quan của tín hiệu đó.
B. Hàm mật độ phổ công suất của nhiễu trắng là như nhau ở mọi tần số.
C. Hàm mật độ phổ công suất của một tín hiệu có thể được dùng để tính toán năng lượng của tín hiệu.
D. Hàm mật độ phổ công suất của một tín hiệu có thể được dùng để tính toán công suất trung bình của tín hiệu.
Câu 8.5. Xét một hệ thống có chùm tín hiệu trong cơ sở trực chuẩn một chiều
(d = 1) gồm 16 tín hiệu (m = 16), đối xứng qua gốc tọa độ:
M = {sk = (2k − 1 − m)α, k = 1, 2, . . . , m}, α > 0.
Đâu có thể là một cách gán nhãn Gray hợp lệ cho các tín hiệu trong M?
A. s1 → 0000, s2 → 0001, s3 → 0010, . . . , s16 → 1111
B. s1 → 0000, s2 → 1000, s3 → 1100, s4 → 0100, . . . , s16 → 0001
C. s1 → 0000, s2 → 0011, s3 → 0110, . . . , s16 → 0111
D. s1 → 0000, s2 → 0001, s3 → 0011, s4 → 0010, . . . , s16 → 1000
Câu 8.6. Xét một hệ thống có chùm tín hiệu trong cơ sở trực chuẩn hai chiều
(d = 2) gồm 8 tín hiệu (m = 8), được biểu diễn như sau:
M = {s1 = (α, α), s2 = (α, 0), s3 = (α, −α), s4 = (0, −α), s5 = (−α, −α), s6 = (−α, 0), s7 = (− trong đó α > 0. Khi gửi tín hiệu sT
∈ M qua kênh AWGN với mật độ phổ công
suất nhiễu N0/2, nhận được tín hiệu r = sT + n, trong đó n là nhiễu Gaussian với phương sai σ^2 = N0/2 trên mỗi trục.
Sử dụng tiêu chuẩn ML, xác suất lỗi ký hiệu Ps(e) dưới dạng hàm của tỉ số Eb
N0
khi Eb
N0
→ +∞ là:
A. Ps(e) =
1
2
erfc
Eb
2N0
149


![ce-lec trang 160](../assets/ce-lec/p0160.webp)


## Trang 161
<a id="p161"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU
B. Ps(e) = 2 erfc
Eb
2N0
C. Ps(e) = erfc
Eb
2N0
D. Ps(e) = erfc
Eb
N0
Câu 8.7. Trong môi trường nhiễu AWGN, phát biểu nào sau đây là ĐÚNG khi so sánh hiệu năng xác suất lỗi bit (BER) giữa hệ thống sử dụng chùm tín hiệu nhị phân đối cực và chùm tín hiệu trực giao?
A. Tín hiệu trực giao có hiệu năng tốt hơn tín hiệu đối cực ở mọi mức Eb
N0
.
B. Tín hiệu đối cực có hiệu năng tốt hơn, cụ thể là có lợi khoảng 3 dB về tỉ số Eb
N0
so với tín hiệu trực giao để đạt cùng một mức BER.
C. Hai loại tín hiệu này có hiệu năng tương đương nhau về mặt lý thuyết.
D. Tín hiệu trực giao yêu cầu công suất thu thấp hơn một nửa so với tín hiệu đối cực để đạt cùng một xác suất lỗi.
Câu 8.8. Cho tín hiệu truyền có dạng
s(t) =
∞
n=−∞
a[n] p(t − nT),
trong đó chuỗi ký hiệu a[n] là các biến ngẫu nhiên độc lập thống kê, có kỳ vọng bằng 0 và phương sai σ^2 a
. Gọi P(f) là biến đổi Fourier của p(t).
Hàm mật độ phổ công suất Gs(f) của tín hiệu này được tính theo công thức nào?
A. Gs(f) =
σ^2
a
T
|P(f)|2
B. Gs(f) = σ^2
a
T |P(f)|2
C. Gs(f) =
σ^2
a
T
P(f)
D. Gs(f) = σ^2
a
T P(f)
Câu 8.9. Trong các sơ đồ điều chế tín hiệu, phương pháp gán nhãn Gray (Gray labeling) được sử dụng với mục đích chính là gì?
A. Để đảm bảo rằng các ký hiệu lân cận nhau (có khoảng cách Euclid nhỏ nhất) chỉ khác nhau 1 bit, giúp giảm thiểu tỷ lệ lỗi bit (BER) khi xảy ra lỗi chọn nhầm sang ký hiệu hàng xóm.
B. Để tăng khoảng cách Euclid giữa các điểm tín hiệu trong chùm tín hiệu.
C. Để làm cho phổ công suất của tín hiệu phẳng hơn trong miền tần số.
150


![ce-lec trang 161](../assets/ce-lec/p0161.webp)


## Trang 162
<a id="p162"></a>

CHƯƠNG 8. MẬT ĐỘ PHỔ CÔNG SUẤT CỦA TÍN HIỆU
D. Để đơn giản hóa cấu trúc của bộ lọc phối hợp tại phía thu.
Câu 8.10. Đề bài dùng chung cho 8.10, 8.11.
Xét một hệ thống có chùm tín hiệu trong cơ sở trực chuẩn hai chiều (d = 2) với
4 điểm tín hiệu (m = 4) được định nghĩa như sau:
s1 = (A, A), s2 = (−A, A), s3 = (−A, −A), s4 = (A, −A).
Giả sử ta gán nhãn Gray theo phương pháp sau:
s1 ↔ 00, s2 ↔ 01, s3 ↔ 11, s4 ↔ 10.
Kết luận nào sau đây là ĐÚNG khi Eb
N0
→ +∞?
A. dmin = 2A
B. Amin = 2
C. wmin = 2
D. Pb(e) =
1
2
erfc
A
√
N0
Câu 8.11. Tính xác suất lỗi bit (BER) của hệ thống trên khi sử dụng gán nhãn nếu đổi nhãn của s3 cho s4
.
A. 3
4
erfc
A
√
N0
B. 1
2
erfc
A
√
N0
C. 5
8
erfc
A
√
N0
D. 7
8
erfc
A
√
N0
151


![ce-lec trang 162](../assets/ce-lec/p0162.webp)


## Trang 163
<a id="p163"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
9.1 Tín hiệu vô hạn miền thời gian . . . . . . . . . . . . . . . . . 152
9.2 Nhiễu liên ký hiệu . . . . . . . . . . . . . . . . . . . . . . . . 157
9.3 Tín hiệu hữu hạn miền thời gian . . . . . . . . . . . . . . . . 159
9.4 Tiêu chuẩn Nyquist cho hệ thống không có nhiễu liên ký hiệu 162
9.5 Kiểm tra hệ thống sử dụng tiêu chuẩn Nyquist . . . . . . . . 163
9.6 Bộ lọc phía phát và phía thu . . . . . . . . . . . . . . . . . . . 168
9.7 Tổng kết chương . . . . . . . . . . . . . . . . . . . . . . . . . 170
9.8 Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 171
Trong chương này, chúng ta khảo sát sâu hơn về các yếu tố ảnh hưởng đến chất lượng truyền tín hiệu trong hệ thống truyền thông số. Trọng tâm được đặt vào hiện tượng nhiễu liên ký hiệu (Intersymbol Interference – ISI), một trong những nguyên nhân chính gây sai lệch khi giải điều chế tín hiệu. Bằng cách phân tích vai trò của bộ lọc phối hợp, điều kiện triệt tiêu ISI, và giới thiệu các bộ lọc thực tế như raised cosine và root raised cosine, chương này giúp người học hiểu rõ hơn cách thiết kế hệ thống truyền thông nhằm đạt được hiệu quả truyền dẫn tối ưu mà vẫn đảm bảo sử dụng băng thông hợp lý. Những kiến thức trong chương là nền tảng để tiếp cận các kỹ thuật điều chế, giải điều chế nâng cao cũng như tối ưu hóa hiệu suất phổ trong các chương tiếp theo.
9.1 Tín hiệu vô hạn miền thời gian
Trước tiên, chúng ta nhắc lại không gian tín hiệu một chiều trong miền rởi rạc
M = {s1 = α1, . . . , sm = αm} ⊆ R với một véc-tơ cơ sở trực chuẩn b1(t) và các biến ngẫu nhiên a[n] ∈ {α1, . . . , αm}. Dạng sóng truyền của tín hiệu truyền s(t) được xác định như sau s(t) =
∞
n=−∞
a[n]p(t − nT). (9.1)
Trong trường hợp chuỗi a[n] bao gồm các biến ngẫu nhiên có kỳ vọng µa = 0 thì mật độ phổ công suất được xác định bằng Gs(f) = σ^2 a
|P(f)|2/T. Do đó, nếu
p(t) = b1(t) hữu hạn trong miền thời gian, thì tín hiệu được truyền s(t) sẽ có phổ ở miền tần số là vô hạn. Ví dụ, phía phát sử dụng xung chữ nhật để mang thông tin truyền đi các kí tự nhị phân {0, 1} như minh họa Hình 9.1.
152


![ce-lec trang 163](../assets/ce-lec/p0163.webp)


## Trang 164
<a id="p164"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
Hình 9.2: Hàm mật đổ phổ công suất Gs
(f) của xung chữ nhật ở điều chế băng tần cơ sở
Hình 9.1: Xung chữ nhật mang thông tin nhị phân truyền đi
Với biên độ A = 1 và chu kỳ bit Tb
, hàm mật độ phổ công suất của tín hiệu s(t) được định nghĩa như sau
Gs(f) = Tb
sin(πfTb)
πfTb
2
, (9.2)
và được minh họa như trong Hình 9.2. Mặc dù mật độ công suất phổ công suất
Gs(f) là một hàm suy giảm theo tần số nhưng có thể sẽ có đuôi rất dài nếu thiết kế không tốt. Một ví dụ khác là quá trình điều chế biên độ tín hiệu (amplitude modulation-AM) của một chuỗi bit nhi phân như minh họa Hình 9.3. Trong các tài liệu kỹ thuật còn gọi là điều chế biên độ của dòng xung (the AM modulation of pulse stream). Dòng bít bao gồm các bit nhị phân có giá trị {0, 1} với chu kỳ
Tb
. Chuỗi xung chữ nhật này là một dạng tín hiệu số, đại diện cho thông tin cần
153


![ce-lec trang 164](../assets/ce-lec/p0164.webp)


## Trang 165
<a id="p165"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
truyền. Hàm mật độ phổ công suất của s(t) là hàm sinc bậc hai như minh họa trong
Hình 9.3. Mật độ phổ đạt cực đại tại các bội số của 1/Tb
. Bên cạnh đó, công suất
của phổ tập trung quanh gốc tọa độ ứng với ω = 2πf = 0. Dạng sóng truyền s(t) điều chế lên tần số ứng với ωc = 2πfc bằng cách nhân với sóng mang Ac cos(ωct).
Hay nói cách khác, quá trình điều chế biên độ chuyển tín hiệu từ dải tần số cơ sở lên dải tần cao (tần số trung tâm là ωc
). Kết quả là tín hiệu điều hòa ở tần số cao có biên độ thay đổi theo tín hiệu nhị phân gốc. Hàm mật độ phổ công suất của tín hiệu đầu ra là kết quả của việc dịch phổ tín hiệu dải gốc lên ±ωc
, tạo thành hai dải
bên như trong Hình 9.3. Về mặt toán học, hàm mật độ phổ công suất sau khi điều chế biên độ được biểu diễn như sau
GAM(ω) =
Ac
2
(Gs(ω − ωc) + Gs(ω + ωc)) . (9.3)
AM Modulation of
the pause stream
t
ONE ZERO
*
0
Hình 9.3: Xung s(t) được điều chế biên độ
Một hiện tượng nhiễu liên ký tự (intersymbol interference - ISI) xảy ra bên miền thời gian sau lọc bên miền tần số như minh họa ở Hình 9.7. Tín hiệu đầu vào là một chuỗi nhị phân rời rạc, được biểu diễn bằng các xung vuông với mức +1 và
−1 tương ứng với các ký tự “ONE" và “ZERO". Tín hiệu này có hàm mật độ phổ công suất rộng với nhiều thành phần tần số cao, như thể hiện trong đồ thị phổ ở góc trên bên trái. Phổ tín hiệu nhị phân lý tưởng này có dạng hàm sinc và trải dài ra vô hạn, do xung chữ nhật là tín hiệu không giới hạn băng thông trong miền tần số. Tuy nhiên, trong thực tế, các hệ thống truyền dẫn không thể xử lý toàn bộ phổ này do giới hạn vật lý của kênh truyền, và do đó cần áp dụng lọc băng thông. Bộ lọc được áp dụng trong hình có vai trò giới hạn phổ tín hiệu chỉ trong khoảng từ 0 đến 1/Tb
,
như mô tả ở phần trên bên phải của Hình 9.7. Quá trình lọc này làm mất đi các thành phần tần số cao, dẫn đến sự thay đổi dạng tín hiệu trong miền thời gian. Phần dưới bên phải của hình cho thấy kết quả sau lọc: tín hiệu không còn dạng vuông lý
154


![ce-lec trang 165](../assets/ce-lec/p0165.webp)


## Trang 166
<a id="p166"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
tưởng mà bị trải ra, với các biên xung bị kéo dài sang hai bên. Sự chồng lấn giữa các xung của các bit kế tiếp là biểu hiện rõ rệt của nhiễu liên ký tự. Nói cách khác, mỗi ký tự trong chuỗi không chỉ ảnh hưởng đến khoảng thời gian của chính nó, mà còn ảnh hưởng đến biên độ ở các thời điểm kế cận, gây ra can nhiễu. Hình 9.7 minh họa trực quan về sự đánh đổi giữa giới hạn băng thông và biến dạng tín hiệu trong truyền thông số. Việc giới hạn phổ để phù hợp với đặc tính kênh truyền là cần thiết, nhưng đồng thời đòi hỏi các kỹ thuật xử lý tín hiệu phù hợp để khắc phục các hệ quả như nhiễu liên ký tự nhằm đảm bảo hiệu suất truyền thông tối ưu.
t
ONE
ZERO
+1
-1
Hình 9.4: Tín hiệu trong miền thời gian bị nhiễu liên ký tự sau khi lọc tần số
Để giải quyết vấn đề tín hiệu trong miền tần số có đuôi rất dài, chúng ta có thể dùng các tín hiệu có miền thời gian vô hạn. Điều này giúp mật độ phổ công suất có dạng hữu hạn trong miền tần số. Chúng ta vẫn tiếp tục xét chùm tín hiệu M gồm các tín hiệu có miền thời gian không giới hạn (nhưng năng lượng hữu hạn), và giả thiết M thuộc không gian một chiều với cơ sở véc-tơ trực chuẩn B = {b1(t)}. Giả sử phía phát chỉ truyền một ký hiệu a[0]. Cho tín hiệu nhận được r(t) = ρ(t), chúng ta tính kết quả phép chiếu ρ(t) lên véc-tơ cơ sở trực chuẩn b1(t) với lưu ý khoảng tích phân không còn là từ 0 đến T mà trải toàn bộ trục thời gian như sau ρ[1] =
+∞
−∞
ρ(t)b1(t)dt (9.4)
Kết quả phép chiếu ρ[1] có thể đạt được bằng việc sử dụng bộ lọc phối hợp với đáp ứng xung q (t) = b1 (T − t) như trong Hình 9.5.
155


![ce-lec trang 166](../assets/ce-lec/p0166.webp)


## Trang 167
<a id="p167"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
Hình 9.5: Sơ đồ tính ρ[1] tại phía thu sử dụng bộ lọc phối hợp
Bây giờ chúng ta xét trường hợp phía phát gửi đi một chuỗi ký hiệu không giới hạn a[n] với dạng sóng truyền như sau s(t) =
+∞
n=−∞
a[n]p(t − nT). (9.5)
Giả thiết kênh truyền thực sự lý tưởng (không suy hao, tín hiệu truyền không bị méo) với tính chất H(f) = 1 và n(t) = 0. Điều này dẫn tới ρ (t) = s (t). Tại phía bộ thu, các phép chiếu ρ[n] được tính thông qua qua sử dụng bộ lọc phối hợp và lấy mẫu thời điểm phù hợp (n + 1)T như minh họa Hình 9.6.
Hình 9.6: Sơ đồ tính ρ[n] sử dụng bộ lọc phối hợp
Việc sử dụng bộ lọc phối hợp ở phía thu thì thời điểm lấy mẫu là rất quan trọng.
156


![ce-lec trang 167](../assets/ce-lec/p0167.webp)


## Trang 168
<a id="p168"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
Như trong Hình 9.6, chúng ta có tín hiệu ρ[n] đạt được như sau ρ[n] = y((n + 1)T)
= y(T + nT).
(9.6)
Ở đây, chúng ta có thể diễn đạt gọn lại như sau ρ[n] = y(t0 + nT). (9.7)
Trong trường hợp lý tưởng, t0 = T tuy nhiên thực tế thì việc lấy mẫu sẽ bị ảnh hưởng một số loại trễ như trễ truyền lan, trễ xử lý. Do đó, chúng ta có t0 = T + D với D biểu thị cho thời gian trễ. Ở phía bộ thu, các khối đồng bộ ký hiệu có thể xác định chính xác thời điểm t0
.
9.2 Nhiễu liên ký hiệu
Từ cách sử dụng của bộ lọc phối hợp, chúng ta có thể biểu diễn tín hiệu đầu ra như sau y(t) = ρ(t) ⊗ q(t), (9.8) với ⊗ là phép toán tích chập. Để xem xét hiện tượng nhiễu liên ký hiệu, chúng ta giả sử kênh truyền lý tưởng H(f) = 1 và nhiễu n(t) = 0. Giả thiết này đang xem xét liệu sử dụng bộ lọc phối hợp tại đầu thu có gây ra hiện tượng nhiễu liên ký hiệu
Kết quả về kênh truyền và nhiễu dẫn tới ρ(t) = s(t) . Do đó, (9.8) tương đương với y(t) = s(t) ⊗ q(t)
=
+∞
n=−∞
a [n] p (t − nT) ⊗ q(t)
(a)
=
+∞
n=−∞
a [n] x (t − nT) ,
(9.9)
với (a) đạt được do tính chất phân phối của tích chập và x(t) = p(t) ⊗ q(t). Sử dụng diễn giải của y(t) trong (9.9) vào (9.11), chúng ta có tín hiệu nhận được sau bộ lọc
157


![ce-lec trang 168](../assets/ce-lec/p0168.webp)


## Trang 169
<a id="p169"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
phối hợp tại chu kỳ n được tính như sau ρ[n] = y(t0 + nT)
=
∞
m=−∞
a[m]x(t0 + nT − mT)
=
∞
i=−∞
a[n − i]x(t0 + iT)
=
∞
i=−∞
x[i]a[n − i],
(9.10)
với x[i] = x(t0 + iT). Do đó, ký hiệu nhận được ρ[n] được tính toán qua ký hiệu truyền a[n] như sau ρ[n] = +∞ i=−∞ x[i]a[n − i]. Chúng ta có thể tín hiệu nhận được sau bộ lọc phối hợp thành ba thành phần như sau ρ[n] = x[0]a[n]
Ký hiệu mong muốn
+
∞
i=1
x[i]a[n − i]
ISI từ các ký hiệu trước
+
−1
i=−∞
x[i]a[n − i]
ISI từ các ký hiệu sau
,
(9.11)
trong đó thành phần thứ nhất là tín hiệu mong muốn tại chu kỳ n. Thành phần thứ hai là nhiễu liên ký hiệu đến từ các ký hiệu trước chu kỳ n. Thành phần thứ ba là nhiễu liên ký hiệu đến từ các ký hiệu sau chu kỳ n. Để trực quan hơn về hiện tượng nhiễu liên ký hiệu (ISI), Hình 9.7 minh họa cách các xung tín hiệu ở các chu kỳ khác nhau chồng lấn lên nhau tại điểm lấy mẫu, từ đó gây sai lệch khi giải điều chế.
158


![ce-lec trang 169](../assets/ce-lec/p0169.webp)


## Trang 170
<a id="p170"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
Hình 9.7: Minh họa hiện tượng nhiễu liên ký hiệu (ISI)
Có thể thấy rằng, ký hiệu nhận được ρ[n] không chỉ phụ thuộc vào ký hiệu truyền đi a[n], mà còn phụ thuộc vào các ký hiệu truyền khác trong chuỗi thông tin. Nghĩa là đã xuất hiện hiện tượng nhiễu liên ký hiệu (intersymbol interference-ISI). Với kênh truyền lý tưởng, chúng ta mong muốn khôi phục lại ρ[n] = a[n], tức là ký hiệu nhận giống hệt ký hiệu đã truyền đi. Từ (9.11), điều kiện để ρ[n] không phụ thuộc vào a[i] với i ̸= n là x[i] =
⎧
⎨
⎩
1, nếu i = 0,
0, nếu i ̸= 0.
(9.12)
Nếu điều kiện (9.12) thỏa mãn, các thành phần nhiễu liên ký hiệu ảnh hưởng đến a[n] sẽ triệt tiêu hoàn toàn.
9.3 Tín hiệu hữu hạn miền thời gian
Với các không gian tín hiệu có miền thời gian hữu hạn ví dụ t ∈ [0, T], chúng ta có thể chứng minh được hiện tượng nhiễu liên ký hiệu không xảy ra. Thật vậy đối với kênh lý tưởng, chúng ta đạt được ρ[n] = a[n], nghĩa là trong trường hợp này hàm x(t) = p(t) ⊗ q(t) tự động triệt tiêu nhiễu liên ký hiệu. Do đó, các bước xây dựng x(t) có thể được tóm lược lại như sau: giả sử b1(t) là véc-tơ cơ sở trực chuẩn hữu
159


![ce-lec trang 170](../assets/ce-lec/p0170.webp)


## Trang 171
<a id="p171"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
hạn trong miền thời gian t ∈ [0, T]. Chúng ta thiết lập p(t) = b1(t) và q(t) = p(T −t) với minh họa trong Hình 9.8.
p(t)=b1(t) q(t)=b1(T-t)
T T
0 0
Hình 9.8: Ví dụ minh họa hàm p(t) và q(t) cho bộ lọc phối hợp
Bây giờ chúng ta định nghĩa x(t) như sau x(t) = p(t) ⊗ q(t)
=
+∞
−∞
p(τ)q(t − τ)dτ
(9.13)
Chúng ta quan sát các trường hợp sau của x(t) dọc theo trục thời gian
1. Với t ≤ 0, x(t) = 0.
2. Với t = T, x(T) =
+∞
−∞
p(τ)q(T − τ)dτ =
+∞
−∞
b1(τ)b1(T − T + τ)dτ = 1.
3. với t ≥ 2T, x(t) = 0.
Dựa vào các quan sát trên, chúng ta có kết quả của x(t) với t0 = T như sau x(t0 + iT) =
⎧
⎨
⎩
1, nếu i = 0,
0, nếu i ̸= 0
(9.14)
Hàm x(t) tự động thỏa mãn điều kiện không có nhiễu liên ký tự trong không gian tín hiệu gồm các tín hiệu hữu hạn miền thời gian [0, T].
Ví dụ 9.1. chúng ta kiểm tra hệ thống sử dụng bộ lọc phối hợp có nhiễu liên ký hiệu trong không gian tín hiệu một chiều với véc-tơ cơ sở trực chuẩn b1(t) = 1
√
T
PT (t).
Chúng ta có p(t) = b1(t) = 1
√
T
PT (t) và q(t) = p(T − t) = 1
√
T
PT (t). Do đó,
x(t) = p(t) ⊗ q(t) được minh họa như trong Hình 9.9.
160


![ce-lec trang 171](../assets/ce-lec/p0171.webp)


## Trang 172
<a id="p172"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
1
0 T 2T
x(t)
x(t)=p(t)*q(t)
Hình 9.9: Hàm x(t) được định nghĩa x(t) = p(t) ⊗ q(t)
Dựa vào minh họa trong Hình 9.9, hàm x(t) thỏa mãn điều kiện x(t0 + iT) =
⎧
⎨
⎩
1, nếu i = 0,
0, nếu i ̸= 0,
(9.15)
với điểm bắt đầu lấy mẫu t0 = T, phía thu đạt được điều kiện x[i] =
⎧
⎨
⎩
1, nếu i = 0,
0, nếu i ̸= 0.
(9.16)
Hệ thống truyền thông đang xem xét với ρ[n] = y(T + nT) = a[n] không có nhiễu liên ký tự.
u
T
1 1 0 1
T 3T
2T 4T
T 2T 4T
s
T
(t)
3T
(a)
u
T
1 1 0 1
T 3T
2T 4T
T 3T
2T 4T
(b)
Hình 9.10: Minh họa tín hiệu của hệ thống: (a) tín hiệu bên phát; (b) tín hiệu bên thu
161


![ce-lec trang 172](../assets/ce-lec/p0172.webp)


## Trang 173
<a id="p173"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
9.4 Tiêu chuẩn Nyquist cho hệ thống không có nhiễu liên ký hiệu
Ở phía thu, chúng ta xem xét hàm số x(t) = p(t) ⊗ q(t) và tiêu chuẩn Nyquist cho hệ thống không có nhiễu liên ký hiệu như sau x(t0 + iT) =
⎧
⎨
⎩
1, nếu i = 0,
0, nếu i ̸= 0.
(9.17)
Để đơn giản hóa và không mất tính tổng quát, chúng ta xem xét trường hợp t0 = 0.
Điều kiện hệ thống không có nhiễu liên ký hiệu trong (9.17) được viết lại như sau x(iT) =
⎧
⎨
⎩
1, nếu i = 0,
0, nếu i ̸= 0.
(9.18)
Do các tiêu chuẩn (9.17) và (9.18) biểu diễn trong miền thời gian, đây là tiêu chuẩn
Nyquist cho hệ thống không có nhiễu liên ký hiệu theo miền thời gian.
Từ (9.18), chúng ta có thể biểu diễn tiêu chuẩn dưới dạng hàm liên tục theo thời gian như sau x(t)
∞
i=−∞
δ(t − iT) = δ(t), (9.19)
với xung dirac δ(t) = 1 nếu t = 0. Ngược lại, δ(t) = 1 nếu t ̸= 0. Áp dụng biến đổi
Fourier cho (9.19), chúng ta đạt được kết quả
X(f) ⊗
1
T
∞
n=−∞
δ f −
n
T
= 1, (9.20)
với lưu ý phép nhân trong miền thời gian là phép tích chập trong miền tần số và
X(f) là biến đổi Fourier của x(t). Tiến hành rút gọn (9.20), chúng ta được kết quả
∞
n=−∞
X f −
n
T
= T, (9.21)
là tiêu chuẩn Nyquist cho hệ thống không có nhiễu liên ký hiệu trong miền tần số.
Tóm lại, trong lĩnh vực truyền thông số, tiêu chuẩn Nyquist đóng vai trò nền tảng trong việc đảm bảo chất lượng tín hiệu truyền dẫn bằng cách loại bỏ hiện tượng giao thoa giữa các ký hiệu (nhiễu liên ký hiệu). Tiêu chuẩn này xác định các điều kiện mà hệ thống truyền dẫn phải thỏa mãn để tránh việc các ký hiệu chồng
162


![ce-lec trang 173](../assets/ce-lec/p0173.webp)


## Trang 174
<a id="p174"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
lấn lên nhau trong quá trình truyền và thu, từ đó giảm thiểu sai số do nhiễu nội tại gây ra. Trong miền thời gian, tiêu chuẩn yêu cầu đáp ứng xung tổng hợp của toàn hệ thống phải được thiết kế sao cho tại mỗi thời điểm lấy mẫu, chỉ có một ký hiệu duy nhất ảnh hưởng đến tín hiệu thu được, trong khi ảnh hưởng của các ký hiệu khác phải bị triệt tiêu hoàn toàn. Điều này đảm bảo việc tách biệt rõ ràng giữa các ký hiệu liên tiếp trong chuỗi tín hiệu. Trong miền tần số, tiêu chuẩn Nyquist đưa ra yêu cầu về sự phân bố phổ tần của tín hiệu sao cho không xảy ra hiện tượng chồng phổ giữa các ký hiệu kế tiếp. Điều kiện này nhằm giới hạn băng thông tối thiểu cần thiết cho việc truyền dữ liệu mà không làm phát sinh nhiễu giao thoa. Việc áp dụng tiêu chuẩn Nyquist trong thiết kế hệ thống truyền thông hiện đại là một yếu tố cốt lõi để đạt được hiệu suất truyền dữ liệu tối ưu mà vẫn duy trì độ tin cậy cao.
9.5 Kiểm tra hệ thống sử dụng tiêu chuẩn Nyquist
Cho hàm x(t), để kiểm tra tiêu chuẩn theo miền tần số, ta xét tất cả các phiên bản của X(f) tập trung xung quanh cấc tần số trung tâm là bội của 1
T
. Sau đó, chúng ta
tiến hành cộng các phiên bản để xem kết quả có phải là một hằng số theo trục tần số thỏa mãn (9.21). Một câu hỏi đặt ra là những hàm hàm x(t) nào thỏa mãn tiêu chuẩn Nyquist cho hệ thống không có nhiễu liên ký hiệu trong miền tần số?
Hàm số với miền tần số vô hạn: Ở đây chúng ta xem xét các hàm x(t) được đặc trưng bởi phổ X(f) (kết quả biển đổi Fourier) với miền tần số vô hạn. Lưu ý rằng bằng cách sử dụng bộ lọc phối hợp, chúng ta xây dựng dạng hàm x(t) = p(t) ⊗ q(t) với p(t) định nghĩa từ véc-tơ trực chuẩn với miền thời gian [0, T] và q(t) = p(T − t).
Thông qua định nghĩa như vậy, hệ thống chắc chắn thỏa mãn tiêu chuẩn Nyquist trong miền tần số.
Hàm số với miền tần số hữu hạn: Các hàm số x(t) được đặc trưng bởi phổ tín hiệu X(f) (hình thành do biến đổi Fourier) với miền tần số hữu hạn [−fmax, fmax].
Chúng ta xem xét 03 trường hợp sau
- Trường hợp thứ nhất với fmax < 1
2T
: Chúng ta minh họa các phiên bản của
X(f) dịch trong miền tần số như Hình 9.11.
Hình 9.11: Tiêu chuẩn Nyquist trường hợp 1
163


![ce-lec trang 174](../assets/ce-lec/p0174.webp)


## Trang 175
<a id="p175"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
Trong trường hợp này, chúng ta không thể tìm được hàm x(t) thõa mãn tiêu chuẩn Nyquist ở miền tần số, do tồn tại các điểm lõm (holes) tại các tần số là bội của n
2T
. Cụ thể hơn, khi phổ tín hiệu bị giới hạn bởi một tần số nhỏ hơn ngưỡng này, tức fmax < 1
2T
, tiêu chuẩn Nyquist không còn được đảm bảo.
Nguyên nhân là do phổ của tín hiệu không đủ rộng để lấp đầy toàn bộ dải tần số, dẫn đến sự gián đoạn trong miền tần số và làm cho đáp ứng xung trong miền thời gian không thể triệt tiêu chính xác ảnh hưởng của các ký hiệu lân cận tại các điểm lấy mẫu. Hệ quả là hệ thống sẽ xuất hiện nhiễu liên ký hiệu và gây sai lệch trong quá trình giải điều chế tín hiệu. Nói cách khác, việc không đạt tới băng thông Nyquist tối thiểu đồng nghĩa với việc mất đi khả năng truyền tải dữ liệu một cách chính xác và không can nhiễu trong hệ thống truyền thông số.
Ví dụ 9.2. Cho chuỗi bit cho Tb = 1 giây. Do đó, tốc độ bit (tốc độ lấy mẫu) là Rb = 1/Tb = 1. Tần số Nyquist là fmax < 0.5Rb = 0.5 [Hz]. Chúng ta chọn, fmax = 0.4 [Hz]. Phổ gốc X(f) được định nghĩa như sau
X(f) =
⎧
⎨
⎩
1, nếu |f| ≤ 0.4,
0, trường hợp khác.
(9.22)
Một số quan sát tại các tần số khác nhau như sau: Tại f = 0 [Hz], X(0)=
1. Do đó ∞
n=−∞
X(n
T
) = 1. Tại f = 0.5 [Hz], tần số nay không chứa bất kỳ bản sao nào của X(f), do đó ∞ n=−∞
X(0.5 − n
T
) = 0. Tại f = 1.1 [Hz],
∞
n=−∞
X(1.1 − n
T
) = X(0.1) = 1. Do đó, tổng phổ tại mỗi giá trị của tần số là 0 hoặc 1 chứ không phải là hằng số T = 1.
- Trường hợp thứ hai với fmax = 1
2T
: Chúng ta minh họa các phiên bản của X(f) dịch trong miền tần số như Hình 9.12.
Hình 9.12: Tiêu chuẩn Nyquist trường hợp 2
164


![ce-lec trang 175](../assets/ce-lec/p0175.webp)


## Trang 176
<a id="p176"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
Đây là trường hợp lý tưởng xảy ra khi tín hiệu x(t) có phổ giới hạn băng tần trong khoảng [−fmax, fmax] với fmax = 1
2T
. Khi đó, tần số lấy mẫu fs = 1
T
sẽ
vừa đủ để các bản sao của phổ X(f) trong miền tần số - được sinh ra bởi quá trình lấy mẫu - tiếp giáp nhau mà không chồng lấn (aliasing), đồng thời cũng không tạo ra khoảng trống phổ như trường hợp fmax < 1
2T
. Trong miền tần số,
quá trình lấy mẫu tín hiệu tương ứng với việc nhân phổ X(f) với một chuỗi dirac định kỳ, dẫn đến sự lặp lại các bản sao của X(f) tại các vị trí f = n
T
với n ∈ Z. Khi fmax = 1
2T
, các bản sao này ghép lại liên tục mà không chồng lên nhau, đảm bảo rằng tổng phổ tại mỗi điểm trong miền Nyquist (− 1
2T
, 1
2T
)
bằng đúng T, tức là (9.21) thỏa mãn. Điều kiện này là đủ để đảm bảo rằng tín hiệu x(t) có thể được khôi phục hoàn toàn. Như vậy, trường hợp fmax = 1
2T
đại
diện cho ranh giới giữa hai vùng: một bên là lấy mẫu đầy đủ cho phép tái tạo hoàn hảo, và bên kia là các trường hợp lấy mẫu thiếu gây mất mát thông tin hoặc aliasing. Đây cũng là cơ sở để xây dựng các hệ thống lấy mẫu trong thực tế. Một giải pháp để khôi phục tín hiệu cho trường hợp này là sử dụng bộ lọc thông thấp lý tưởng (ideal low pass filter) với đáp ứng thời gian x(t) =
sin(πt/T)
πt/T
, (9.23)
và đáp ứng tần số X(f) được xác định bằng biến đổi Fourier như sau
X(f) =
⎧
⎨
⎩
T, nếu |f| ≤ 1
2T
,
0, trường hợp khác,
(9.24)
và bộ lọc thông thấp lý tưởng thỏa mãn tiêu chuẩn Nyquist trong miền tần số.
- Trường hợp thư ba fmax > 1
2T
: Chúng ta minh họa các phiên bản của X(f) dịch trong miền tần số như Hình 9.13.
Hình 9.13: Biểu diễn miền thời gian
165


![ce-lec trang 176](../assets/ce-lec/p0176.webp)


## Trang 177
<a id="p177"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
Nếu tín hiệu có phổ giới hạn trong khoảng [−fmax, fmax], thì điều kiện Nyquist yêu cầu rằng tần số lấy mẫu phải thỏa mãn fs ≥ 2fmax
, hay tương đương
fmax ≤ 1
2T
. Trong trường hợp vi phạm điều kiện này, tức là fmax > 1
2T
, phổ
của tín hiệu gốc khi được nhân bản trong miền tần số thông qua quá trình lấy mẫu sẽ chồng lấn lên nhau. Hiện tượng này được gọi là aliasing - một dạng nhiễu phổ không thể tách ra bằng bất kỳ phép lọc tuyến tính nào. Trong miền tần số, quá trình lấy mẫu tương đương với việc lặp lại phổ X(f), tại các vị trí cách nhau 1
T
. Khi fmax > 1
2T
, các bản sao phổ X(f − n/T) sẽ trùng lặp trong một số vùng tần số, gây ra hiện tượng cộng chồng phổ. Tuy nhiên, chúng ta vẫn có thể thiết kế x(t) sao cho tổng phổ tại các tần số chồng bằng hằng số T, thỏa mãn tiêu chuẩn Nyquist trong miền tần số (tức là (9.20) thỏa mãn).
Ví dụ 9.3. Cho tín hiệu x(t) được biểu diễn trong miền thời gian như sau x(t) =
sin(πt/T)
πt/T
cos(πt/T)
1 − (2t/T)^2
. (9.25)
Biến đổi Fourier của x(t), ký hiệu là X(f), được định nghĩa như sau
X(f) =
⎧
⎨
⎩
T
2
(1 + cos(πTf)) , |f| ≤ 1
T
,
0, trường hợp khác.
(9.26)
Với fmax > 1
2T
, không mất tính tổng quát, chúng ta xem xét trường hợp 0 ≤ f ≤ 1/T. Tiêu chuẩn Nyquist trong miền tần số (9.21) được viết lại như sau
∞
n=−∞
X f −
n
T
= X(f) + X f −
1
T
= T. (9.27)
Hay nói cách khác X(f) thỏa mãn tiêu chuẩn Nyquist trong miền tần số cho hệ thống không có nhiễu liên ký hiệu.
Bộ lọc thông thấp lý tưởng có đáp ứng biên độ trong miền tần số là một hàm hình chữ nhật, truyền toàn bộ các tần số trong dải thông từ [−fmax, fmax] và triệt tiêu hoàn toàn các tần số ngoài dải đó. Trong việc lấy mẫu và tái tạo tín hiệu, nếu tín hiệu gốc x(t) là một hàm giới hạn băng tần tại fmax và quá trình lấy mẫu được thực hiện với tần số lấy mẫu fs ≥ 2fmax
, thì bộ lọc thông thấp lý tưởng có thể loại bỏ hoàn toàn các bản sao phổ không mong muốn sinh ra trong quá trình lấy mẫu, và tái tạo lại chính xác phổ gốc X(f). Nhờ đó, tín hiệu x(t) được khôi phục nguyên vẹn mà không chứa nhiễu liên ký hiệu.
Trong thực tế, bộ lọc thông thấp lý tưởng không khả thi do có đáp ứng xung
(impulse response) kéo dài vô hạn trong miền thời gian (hàm sinc) như định nghĩa
166


![ce-lec trang 177](../assets/ce-lec/p0177.webp)


## Trang 178
<a id="p178"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
trong (9.23). Giải pháp thực tiễn là sử dụng bộ lọc cốt nâng (raised cosine filter) với biểu diễn miền thời gian x(t) =
sin (πt/T)
πt/T
cos (απt/T)
1 − (2αt/T)^2
, (9.28)
trong đó 0 ≤ α ≤ 1 là hệ số cuốn (roll-off coefficient). Hàm x(t) này chắc chắn thỏa mãn tiêu chuẩn Nyquis trong miền thời gian bằng cách kiểm tra (9.18). Với α = 0, bộ lọc raised cosine trở thành bộ lọc thông thấp lý tưởng và tăng giá trị α thì bộ lọc giảm bớt tính lý tưởng như minh họa trong Hình 9.14. Sử dụng biến đổi
Hình 9.14: Biểu diễn miền thời gian
Fourier cho (9.28), chúng ta có phổ miền tần số X(f) được biểu diễn như sau
X(f) =
⎧
⎪
⎪
⎪
⎨
⎪
⎪
⎪
⎩
1, nếu |f| ≤ (1−α)
2T
,
T
2
1 − sin πT
α
|f| − 1
2T
, nếu (1−α)
2T
≤ |f| ≤ (1+α)
2T
,
0, nếu |f| ≥ (1+α)
2T
,
(9.29)
và phổ X(f) được biểu diễn như trong Hình (9.15) với hai giá trị hệ số cuốn khác nhau α = 0.2 và α = 0.8. Trục hoành trong đồ thị là fT, tức là tần số được nhân với chu kỳ T, còn trục tung biểu diễn phổ X(f)/T đã được chuẩn hóa. Đáp ứng tần số của bộ lọc raised cosine được chia làm ba vùng: bằng 1 trong vùng trung tâm
|f| ≤ 1−α
2T
, tuyến tính giảm từ 1 xuống 0 trong vùng chuyển tiếp 1−α
2T
≤ |f| ≤ 1+α
2T
,
167


![ce-lec trang 178](../assets/ce-lec/p0178.webp)


## Trang 179
<a id="p179"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
và bằng 0 ngoài dải |f| ≥ 1+α
2T
. Giá trị hệ số cuốn α ∈ [0, 1] quyết định độ rộng của vùng chuyển tiếp: khi α nhỏ, đáp ứng tần số có biên dạng gần như hình chữ nhật, còn khi α lớn, vùng chuyển tiếp mượt hơn nhưng chiếm băng thông rộng hơn.
Trong hình, phổ tần tương ứng với α = 0.2 thể hiện một đáp ứng sắc cạnh và hẹp hơn, chỉ mở rộng một phần nhỏ ngoài băng tần Nyquist f = ± 1
2T
. Trong khi đó,
với α = 0.8, đáp ứng tần số trải rộng ra đáng kể, thể hiện sự đánh đổi giữa băng thông tăng lên và đáp ứng thời gian mượt hơn, nhằm giảm đỉnh nhiễu liên ký hiệu trong miền thời gian. Như vậy, sự lựa chọn hệ số cuốn trong thiết kế bộ lọc raised cosine cho phép kiểm soát linh hoạt giữa hiệu suất phổ và khả năng triệt tiêu nhiễu liên ký hiệu, tùy theo yêu cầu cụ thể của hệ thống truyền thông.
1.5 1.0 0.5 0.0 0.5 1.0
fT
0.0
0.2
0.4
0.6
0.8
1.0
X(f)/T
=0.2
=0.8
Hình 9.15: Biểu diễn miền tần số của bộ lọc raised cosine
Chúng ta kiểm tra sự xuất hiện của nhiễu liên ký hiệu trong hệ thống sử dụng bộ lọc phối hợp với trường hợp t0 = 0. Nếu hàm x(t) thỏa mãn tiêu chuẩn Nyquist với t0 = 0, thì các hàm số x′(t) = x(t − t0) sẽ thỏa mãn tiêu chuẩn này với mọi t0 xác định. Điều này là do việc dịch thời gian chỉ tạo ra một bản sao của tín hiệu gốc bị tịnh tiến về bên trái hoặc bên phải trên trục thời gian, nhưng không làm thay đổi tính chất triệt tiêu ISI tại các điểm lấy mẫu mong muốn. Tại phía thu, mạch đồng bộ ký hiệu luôn có thể xác định chính xác t0 nên ta sẽ luôn xác định được hàm x′(t) thỏa mãn.
9.6 Bộ lọc phía phát và phía thu
Xem xét tính chất của hàm x(t), với x = p(t) ⊗ q(t). Bộ lọc phối hợp đặc trưng bởi q(t) được xác định trong miền thời gian q(t) = p(T − t) với phổ miền tần số
168


![ce-lec trang 179](../assets/ce-lec/p0179.webp)


## Trang 180
<a id="p180"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
tương ứng Q(f) = P(f) exp(−j2πfT) với Q(f) và P(f) là phổ của q(t) và p(t). Nếu x(t) là bộ lọc thông thấp lý tưởng và p(t) là hàm chẵn (có đặc tính p(t) = p(−t)).
Bởi vì q(t) = p(T − t) = p(t − T), chúng ta nhận được bộ lọc ở phía thu như sau q(t) = p(t). Lưu ý rằng, T có thể được xác định bởi các mạch đồng bộ. Trên miền tần số, chúng ta có mối quan hệ
X(f) = P(f)Q(f). (9.30)
Vì q(t) = p(t), theo đó Q(f) = P(f). Thay kết quả này vào (9.30), chúng ta được
X(f) = P(f)^2, từ đó chúng ta thiết kế phổ của bộ lọc phía phát và phía thu như sau
P(f) = Q(f) = X(f). (9.31)
Như vậy, ta có thể chia hàm x(t) thành hai hàm tương tự nhau, được gọi là bộ lọc phía phát (TX) và bộ lọc phía thu (RX). Với bộ lọc thông thấp lý tưởng x(t), ta có bộ lọc phía phát được định nghĩa như sau p(t) =
1
√
T
sin (πt/T)
(πt/T)
, (9.32)
đây cũng là bộ lọc thông thấp lý tưởng với băng thông chiếm dụng tối thiểu 1
2T
như
minh họa Hình 9.16.
Hình 9.16: Bộ lọc thông thấp lý tưởng
169


![ce-lec trang 180](../assets/ce-lec/p0180.webp)


## Trang 181
<a id="p181"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
Bây giờ, chúng ta xem xét bộ lọc raised cosine với đáp ứng xung như (9.28) và bộ lọc phía phát p(t) gọi là root raised cosine (RRC) sẽ được định nghĩa như sau p(t) =
1
√
T
sin π^t
T
(1 − α) + 4α^t
T
cos π^t
T
(1 + α)
π^t
T
1 − 4α^t
T
2
. (9.33)
Bộ lọc RRC có băng thông chiếm dụng 1
2T
(1 + α) như minh họa Hình 9.17.
Hình 9.17: Bộ lọc RRC
Bộ lọc RRC được thiết kế sao cho đáp ứng tần số của nó là căn bậc hai của bộ lọc raised cosine. Cụ thể, khi áp dụng cùng một bộ lọc RRC tại cả phía phát và phía thu, tích chập giữa hai đáp ứng xung thời gian sẽ tạo ra một bộ lọc raised cosine hoàn chỉnh. Điều này đảm bảo đáp ứng hệ thống tổng thể vẫn thỏa mãn tiêu chuẩn
Nyquist loại bỏ nhiễu liên ký hiệu, đồng thời phân bố đều nhiệm vụ lọc giữa hai đầu của kênh truyền (phía phát và phía thu).
9.7 Tổng kết chương
Trong chương này, chúng ta đã tìm hiểu hiện tượng nhiễu liên ký hiệu (ISI) – nguyên nhân dẫn đến tín hiệu nhận bị ảnh hưởng bởi các ký hiệu lân cận trong chuỗi dữ liệu. Thông qua việc phân tích đầu ra của bộ lọc phối hợp, ta thấy rằng để tránh ISI, bộ lọc tổng thể x(t) = p(t) ⊗ q(t) cần thỏa mãn điều kiện Nyquist:
x(iT) = 0 với i ̸= 0 và x(0) = 1.
Để đảm bảo điều kiện này, các bộ lọc như bộ lọc thông thấp lý tưởng hoặc bộ lọc raised cosine đã được giới thiệu. Trong thực tế, bộ lọc root raised cosine (RRC)
170


![ce-lec trang 181](../assets/ce-lec/p0181.webp)


## Trang 182
<a id="p182"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
được sử dụng ở cả phía phát và phía thu nhằm tạo nên một hệ thống truyền tuân thủ điều kiện Nyquist, loại bỏ ISI và tối ưu băng thông sử dụng.
Các kết luận quan trọng của chương:
- Nhiễu liên ký hiệu làm giảm chất lượng tín hiệu, gây lỗi khi giải mã.
- Bộ lọc phối hợp là công cụ quan trọng để tăng tỷ lệ tín hiệu trên nhiễu (SNR) ở đầu thu.
- Điều kiện Nyquist cung cấp tiêu chuẩn thiết kế bộ lọc để triệt tiêu ISI.
- Bộ lọc raised cosine và root raised cosine là lựa chọn thực tiễn giúp hiện thực hóa điều kiện Nyquist trong môi trường truyền dẫn giới hạn băng thông.
Những kiến thức từ chương này là tiền đề quan trọng để hiểu rõ các kỹ thuật điều chế nâng cao, kỹ thuật ghép kênh và tối ưu hóa hiệu suất truyền trong hệ thống truyền thông số hiện đại.
9.8 Bài tập
9.8.1 Bải tập tự luận
Bài tập 9.1. Cho hệ thống điều chế tín hiệu một chiều được xây dựng từ cơ sở trực chuẩn B = {b1(t) = 1
√
2T
P2T (t)}. Phía thu sử dụng bộ lọc phối hợp để khôi phục tín hiệu. Hãy giải quyết các vấn đề sau
1. Định nghĩa và vẽ hình p(t), q(t), và x(t).
2. Kiểm tra liệu hệ thống có thỏa mãn tiêu chuẩn Nyquist có thỏa mãn trong miền thời gian hay không.
Bài tập 9.2. Cho bộ lọc thông thấp lý tưởng định nghĩa trong (9.23). Biết bộ lọc bên phát và bên thu là giống nhau p(t) = q(t). Tìm p(t).
Bài tập 9.3. Cho bộ lọc raised cosine định nghĩa trong (9.28). Biết bộ lọc bên phát và bên thu là giống nhau p(t) = q(t). Tìm p(t).
Bài tập 9.4. Một hệ thống truyền sử dụng bộ lọc phối hợp tại phía thu. Giả sử tín hiệu truyền s(t) được biểu diễn như sau:
s(t) =
+∞
n=−∞
a[n] p(t − nT),
với p(t) là xung hình chữ nhật chuẩn hóa trong khoảng [0, T]:
p(t) =
⎧
⎨
⎩
1
√
T
, 0 ≤ t < T,
0, ngược lại.
171


![ce-lec trang 182](../assets/ce-lec/p0182.webp)


## Trang 183
<a id="p183"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
Hãy giải quyết các yêu cầu sau
1. Tìm q(t) là bộ lọc phối hợp với p(t).
2. Biểu diễn x(t) = p(t) ⊗ q(t).
3. Vẽ x(t) và kiểm tra xem hệ thống có gây ra ISI không.
Bài tập 9.5. Giả sử tín hiệu x(t) có dạng:
x(t) =
sin(πt/T)
πt/T
.
Hãy giải quyết các yêu cầu sau
1. Tính x(iT) với i ∈ Z.
2. Kết luận liệu tín hiệu này có thỏa mãn điều kiện Nyquist để loại bỏ ISI không.
3. Tính băng thông chiếm dụng của tín hiệu x(t).
Bài tập 9.6. Giả sử hệ thống truyền sử dụng bộ lọc tổng thể có đáp ứng xung x(t) là bộ lọc cốt nâng với hệ số cuốn α = 0.5 và tốc độ ký hiệu R = 1/T = 1 MHz.
Hãy giải quyết các yêu cầu sau
1. Tính băng thông chiếm dụng của hệ thống.
2. Nếu sử dụng RRC ở cả phía phát và thu, hãy xác định dạng biểu thức cho p(t).
3. So sánh băng thông trong trường hợp α = 0 và α = 1.
Bài tập 9.7. Một hệ thống truyền được yêu cầu không gây nhiễu liên ký hiệu và sử dụng băng thông không vượt quá 2.5 MHz. Nếu tốc độ ký hiệu R = 1/T = 1 MHz, hãy giải quyết các vấn đề sau
1. Xác định giá trị α tối đa mà hệ thống raised cosine có thể sử dụng.
2. Nếu sử dụng bộ lọc RRC tại cả phía phát và thu, hãy viết công thức tính P(f) và xác định băng thông mỗi bên.
Bài tập 9.8. Giả sử tín hiệu x(t) có dạng x(t) =
sin(πt/T)
πt/T
cos(πt/T)
1 − (2t/T)^2
.
Hãy giải quyết các yêu cầu sau
1. Tìm phổ của tín hiệu x(t), ký hiệu là X(f).
2. Kiểm tra tiêu chuẩn Nyquist trong miền tần số với các lựa chọn fmax < 1
2T
,
fmax = 1
2T
, và fmax > 1
2T
.
172


![ce-lec trang 183](../assets/ce-lec/p0183.webp)


## Trang 184
<a id="p184"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
Bài tập 9.9. Giả sử tín hiệu x(t) có dạng x(t) =
sin (πt/T)
πt/T
cos (απt/T)
1 − (2αt/T)^2
.
Hãy giải quyết các yêu cầu sau
1. Tìm phổ của tín hiệu x(t), ký hiệu là X(f).
2. Kiểm tra tiêu chuẩn Nyquist trong miền tần số với các lựa chọn fmax < 1+α
2T
,
fmax = 1+α
2T
, và fmax > 1+α
2T
.
9.8.2 Bải tập trắc nghiệm
Câu 9.1. Khái niệm ISI là gì?
A. Inter Signaling Interference.
B. Inter Symbol Interference.
C. Inter Signal Interference.
D. Inter System Interference.
Câu 9.2. Trong các phát biểu dưới đây, đâu có thể là nguyên nhân khiến xảy ra hiện tượng nhiễu liên ký hiệu (ISI)?
A. Do lọc tín hiệu không phù hợp kênh truyền.
B. Do tần số quá cao.
C. Do tốc độ truyền dữ liệu quá nhanh.
D. Do biên độ tín hiệu truyền đi quá lớn.
Câu 9.3. Đâu là hàm đáp ứng xung của bộ lọc root raised cosine với hệ số roll–off là α?
A.
h(t) =
4α
π
√
T
cos (1 + α)πt/T +
4αt
T
sin (1 − α)πt/T
1 −
4αt
T
2
B.
h(t) =
sin(πt/T)
πt/T
cos(απt/T)
1 − (2αt/T)^2
C.
h(t) =
sin (1 − α)πt/T + 2α
t
T
cos (1 + α)πt/T
πt/T [1 − (2αt/T)^2]
173


![ce-lec trang 184](../assets/ce-lec/p0184.webp)


## Trang 185
<a id="p185"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
D.
h(t) =
sin (1 + α)πt/T
πt/T
Câu 9.4. Tiêu chuẩn Nyquist trong miền thời gian là gì?
A. Phổ của tín hiệu phải bị giới hạn hoàn toàn trong băng tần hữu hạn để tránh hiện tượng chồng phổ.
B. Tín hiệu sau khi qua bộ lọc phải có đáp ứng xung sao cho tại các thời điểm lấy mẫu, giá trị bằng 0 với mọi ký hiệu khác ngoại trừ tại thời điểm trung tâm.
C. Chu kỳ lấy mẫu phải lớn hơn hai lần tần số cao nhất của tín hiệu.
D. Đáp ứng biên độ của bộ lọc phải bằng phẳng hoàn toàn trong dải thông.
Câu 9.5. Biểu diễn của đáp ứng xung của bộ lọc thông thấp lý tưởng trong miền thời gian là gì?
A. h(t) = e−j2πf0
t
B. h(t) =
sin(πt)
πt
C. h(t) = 2f0, t = 0 và h(t) =
sin(2πf0t)
πt
, t ̸= 0
D. h(t) = 1, t = 0 và h(t) = 0, t ̸= 0
Câu 9.6. Tại sao bộ lọc thông thấp lý tưởng không thể được thực hiện trên thực tế?
A. Bộ lọc thông thấp lý tưởng có đáp ứng xung kéo dài vô hạn theo thời gian nên không thể thực hiện được về mặt vật lý.
B. Bộ lọc thông thấp lý tưởng là hệ thống nhân quả nên có thể thực hiện được trong thực tế.
C. Bộ lọc thông thấp lý tưởng có băng thông quá hẹp so với tín hiệu thực tế.
D. Bộ lọc thông thấp lý tưởng yêu cầu khả năng cắt tần số tuyệt đối (độ dốc vô hạn), điều này không thể đạt được với linh kiện thực.
Câu 9.7. Tần số cắt (−3 dB) của bộ lọc thông thấp được định nghĩa là gì?
A. Là tần số tại đó đáp ứng tần số của bộ lọc bằng 0.
B. Là tần số cao nhất của tín hiệu đầu vào.
C. Là tần số tại đó công suất tín hiệu đầu ra bằng 0.
D. Là tần số tại đó biên độ đáp ứng tần số của bộ lọc giảm xuống còn 1
√
2
so với
giá trị cực đại trong dải thông.
Câu 9.8. Trong các phát biểu sau đây, phát biểu nào là đúng về ứng dụng của bộ lọc root raised cosine?
174


![ce-lec trang 185](../assets/ce-lec/p0185.webp)


## Trang 186
<a id="p186"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
A. Loại bỏ các thành phần tần số cao trong tín hiệu nhận được.
B. Giảm nhiễu liên ký tự (ISI) trong tín hiệu nhận được.
C. Tăng thành phần tần số thấp của tín hiệu mong muốn.
D. Giảm thiểu tất cả nhiễu tần số trong tín hiệu nhận được.
Câu 9.9. Cho không gian tín hiệu M được sinh bởi cơ sở trực chuẩn B = {b(t)}.
Giả sử ta sử dụng bộ lọc phối hợp với đáp ứng xung h(t) = p(T − t). Xét x(t) = p(t) ∗ h(t).
Trong trường hợp nào dưới đây thì hệ thống truyền thông không có nhiễu liên ký hiệu (ISI)?
A. Tần số lớn nhất trong phổ tín hiệu của x(t) bằng 1
4T
.
B. Tần số lớn nhất trong phổ tín hiệu của x(t) bằng 1
3T
.
C. Tần số lớn nhất trong phổ tín hiệu của x(t) nhỏ hơn 1
2T
.
D. Tần số lớn nhất trong phổ tín hiệu của x(t) bằng 1
2T
.
Câu 9.10. Để hệ thống truyền dẫn không xảy ra hiện tượng nhiễu liên ký hiệu
(Zero ISI), đáp ứng tần số tổng hợp X(f) của hệ thống phải thỏa mãn điều kiện nào sau đây theo tiêu chuẩn Nyquist (trong miền tần số)?
A. Tổng các phiên bản dịch chuyển của phổ X(f) theo các khoảng 1
T
phải là một
hằng số (cụ thể là T).
B. Phổ X(f) phải có dạng hình chữ nhật lý tưởng với độ rộng là 1
T
.
C. Phổ X(f) phải bằng 0 tại tất cả các tần số f >
1
2T
.
D. Tổng các mẫu của tín hiệu trong miền thời gian phải bằng 1.
Câu 9.11. Một hệ thống truyền thông sử dụng bộ lọc Raised Cosine để định hình xung nhằm giảm thiểu ISI. Biết tốc độ truyền ký hiệu là
R =
1
T
= 2 MHz
và hệ số cuốn (roll–off factor) α = 0.25. Băng thông dải cơ sở (baseband bandwidth) tuyệt đối cần thiết cho bộ lọc này là bao nhiêu?
A. 1 MHz
B. 1.25 MHz
C. 2 MHz
175


## Trang 187
<a id="p187"></a>

CHƯƠNG 9. NHIỄU LIÊN KÍ HIỆU
D. 2.25 MHz
Câu 9.12. Trong các hệ thống thực tế, tại sao người ta thường sử dụng bộ lọc Root
Raised Cosine (RRC) chia đều cho cả phía phát và phía thu, thay vì dùng một bộ lọc Raised Cosine duy nhất ở phía phát hoặc phía thu?
A. Để giảm độ phức tạp tính toán tại phía thu.
B. Để đảm bảo phía thu có thể khôi phục được sóng mang (carrier recovery) dễ dàng hơn.
C. Để hệ thống vừa thỏa mãn điều kiện Nyquist (không có ISI) cho đáp ứng tổng thể, vừa đóng vai trò là bộ lọc phối hợp (Matched Filter) giúp tối đa hóa tỉ số tín hiệu trên nhiễu (SNR) tại bộ thu.
D. Để loại bỏ hoàn toàn nhiễu màu (colored noise) sinh ra từ kênh truyền.
Câu 9.13. Kết luận nào sau đây là ĐÚNG?
A. Bộ lọc cos nâng (RRC) thỏa mãn tiêu chuẩn Nyquist với mọi hệ số cuốn (roll– off factor) α trong khoảng từ 0 đến 1.
B. Tín hiệu y(t) = s(t)⊗h(t) (với h(t) là bộ lọc phối hợp và s(t) là tín hiệu truyền đi, s(t) = 1, 0 ≤ t < T) sẽ thỏa mãn định lý Nyquist trong miền thời gian.
C. Tín hiệu x(t) = Aej(2πf0
t+θ) có công suất bằng A^2.
D. Tín hiệu x(t) = Aej(2πf0
t+θ) có năng lượng bằng A^2.
Câu 9.14. Băng thông của bộ lọc thông thấp lý tưởng được xác định là:
A. 1 + α
2T
B. 1 + α
T
C. 1
T
D. 1
2T
176


![ce-lec trang 187](../assets/ce-lec/p0187.webp)


## Trang 188
<a id="p188"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
10.1 Điều chế biên độ xung nhị phân (2-PAM) . . . . . . . . . . . 177
10.2 Biểu đồ mắt . . . . . . . . . . . . . . . . . . . . . . . . . . . . 184
10.3 Xác suất lỗi của điều chế 2-PAM . . . . . . . . . . . . . . . . 187
10.4 Mã đường truyền từ điều chế 2-PAM . . . . . . . . . . . . . . 187
10.5 Điều chế biên độ xung m-PAM . . . . . . . . . . . . . . . . . 197
10.6 Cân bằng giữa hiệu quả sử dụng phổ và xác suất lỗi . . . . . 204
10.7 Điều chế tuyến tính . . . . . . . . . . . . . . . . . . . . . . . . 205
10.8 Tổng kết chương . . . . . . . . . . . . . . . . . . . . . . . . . 207
10.9 Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 208
Điều chế biên độ xung (Pulse Amplitude Modulation - PAM) là một trong những kỹ thuật điều chế tuyến tính cơ bản và quan trọng trong truyền thông số, trong đó thông tin số được truyền tải bằng cách thay đổi biên độ của các xung được phát tại những thời điểm rời rạc đều đặn. Kỹ thuật này đặt nền tảng cho nhiều phương pháp điều chế phức tạp hơn như QAM và OFDM. Trong chương này, chúng ta sẽ tìm hiểu nguyên lý hoạt động, cấu trúc tín hiệu PAM, hiệu quả sử dụng phổ, xác suất lỗi, và mối quan hệ giữa bộ lọc phát – thu trong hệ thống PAM.
10.1 Điều chế biên độ xung nhị phân (2-PAM)
Điều chế biên độ xung nhị phân 2-PAM (Binary Pulse Amplitude Modulation) là một kỹ thuật điều chế đơn giản nhưng là nền tảng trong truyền thông số, trong đó mỗi bit thông tin được ánh xạ thành một trong hai mức biên độ đối ngược nhau và truyền đi dưới dạng xung. Khác với các sơ đồ điều chế mang tần số sóng mang,
2-PAM thuộc nhóm điều chế băng tần cơ sở (baseband modulation), nghĩa là tín hiệu được truyền trực tiếp mà không cần điều chế lên tần số cao hơn. Điều này giúp tiết kiệm tài nguyên phổ trong các kênh vật lý gần lý tưởng như cáp, sợi quang hoặc truyền không dây tầm ngắn.
Cụ thể, chúng ta xét chùm tín hiệu M = {s1(t) = −αp(t), s2(t) = +αp(t)} trong không gian một chiều (d = 1) với véc-tơ cơ sở b1(t) = p(t). Chiếu chùm tín hiệu lên véc-tơ cơ sở chúng ta có chùm tín hiệu rời rạc M = {s1 = −α, s2 = +α} ⊂ R.
Bởi vì không gian tín hiệu đang được xem xét chỉ có một vector trực chuẩn, nên không gian một chiều, bao gồm hai tín hiệu là tổ hợp tuyến tính của vector trực chuẩn và giá trị α và −α. Thời gian truyền một bit chính là thời gian truyền một kí
177


## Trang 189
<a id="p189"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
hiệu, R = Rb
và T = Tb
. Quá trình gán nhãn nhị phân như sau
e : H1 ↔ M
(0) ↔ s1
(1) ↔ s2,
(10.1)
nghĩa là chúng ta gán bit 0 cho s1
và bit 1 cho s2
như minh họa Hình 10.1. Để tìm
(-α) (+α)
0 / s
1
1 / s
2
0 b (t)
1
Hình 10.1: Gán nhãn nhị phân
hiểu rõ hơn về dạng sóng truyền, chúng ta xem xét p(t) là xung vuông, cứ mỗi một chu kỳ T dịch sang một xung vuông. Về mặt toán học, chúng ta định nghĩa dạng sóng truyền s(t) là hàm của biên độ và xung như sau s(t) =
+∞
n=−∞
a[n]p(t − nT), (10.2)
với T = Tb
, a[n] ∈ {−α, +α}. Nếu chúng ta thiết lập p(t) = 1
√
T
PT (t), dạng sóng
truyền s(t) được minh họa như Hình 10.2 cho chuỗi bít uT = (1101001). Từ dạng
S (t)
a T
T 2T 3T 4T 5T 6T 7T
-a T
T
Hình 10.2: Dạng sóng truyền của chuỗi bit uT
= (1101001).
sóng truyền của tín hiệu s(t), chúng ta định nghĩa hàm mật độ phổ công suất Gs(f) như sau
Gs(f) = σ^2
a
|P(f)|2
T
= x |P(f)|2 , (10.3)
với x = σ^2
a
/T. Chúng ta nhắc lại rằng Gs(f) trong (10.3) đạt được bằng cách giả
178


![ce-lec trang 189](../assets/ce-lec/p0189.webp)


## Trang 190
<a id="p190"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
sử các biến ngẫu nhiên a[n] độc lập thống kê với kỳ vọng µa = 0 và phương sai σ^2 a
.
Sau đó, chúng ta có thể định nghĩa băng thông của tín hiệu B [Hz].
Định nghĩa 10.1. Băng thông (đơn vị Hz) của tín hiệu s(t) là vùng tần số chứa phần quan trọng nhất của mật độ phổ công suất Gs(f).
Định nghĩa băng thông này là một cách diễn giải mang tính trực quan và phù hợp với thực tế, đặc biệt khi xử lý các tín hiệu không lý tưởng. Trong hầu hết các hệ thống thực, tín hiệu không có phổ giới hạn tuyệt đối (non-bandlimited) mà trải dài trên toàn trục tần số, với mật độ công suất giảm dần. Do đó, việc định nghĩa băng thông theo “vùng chứa phần lớn năng lượng" (ví dụ, 90% hoặc 99% năng lượng toàn phần) giúp kỹ sư có thể đánh giá và thiết kế hệ thống một cách thực tiễn. Tuy nhiên, về mặt học thuật, định nghĩa này không mang tính định lượng rõ ràng, bởi cụm từ “phần quan trọng nhất" là mơ hồ và không xác định ngưỡng cụ thể nào về năng lượng. Ngoài ra, định nghĩa trên cũng không phân biệt giữa các loại băng thông khác nhau được sử dụng trong lý thuyết hệ thống. Từ Định nghĩa 10.1, các biến thể của định nghĩa băng thông như sau
- Băng thông là độ rộng dải tần chứa toàn bộ phổ của tín hiệu. Đây là định nghĩa băng thông có ưu điểm là đơn giản, trực quan và bám sát khái niệm vật lý của phổ tín hiệu, giúp chúng ta dễ hình dung. Nó liên hệ chặt chẽ với lý thuyết
Fourier, thuận tiện cho phân tích tín hiệu trong miền tần số, đặc biệt phù hợp khi mô tả các tín hiệu lý tưởng có phổ giới hạn rõ ràng, chẳng hạn tín hiệu điều chế hình sin hoặc xung đã qua lọc lý tưởng. Tuy nhiên, định nghĩa này bộc lộ nhiều hạn chế khi áp dụng cho tín hiệu thực tế, bởi hầu hết các tín hiệu đều có phổ mở rộng vô hạn và việc xác định “toàn bộ phổ" là bất khả thi. Nó cũng không đưa ra tiêu chí cụ thể để cắt phổ dựa trên ngưỡng năng lượng, gây khó khăn cho đo lường thực nghiệm. Ngoài ra, định nghĩa này không phản ánh đầy đủ lượng thông tin mà tín hiệu truyền tải, bởi hai tín hiệu có cùng độ rộng phổ lý thuyết nhưng phân bố năng lượng khác nhau vẫn có hiệu quả truyền thông khác nhau. Trong các môi trường nhiễu hoặc kênh truyền giới hạn, băng thông hữu ích thường được xác định bởi điều kiện kênh và yêu cầu chất lượng, chứ không chỉ đơn thuần dựa trên toàn bộ phổ của tín hiệu.
- Băng thông là độ rộng dải tần tín hiệu tính đến một nửa công suất (lấy từ -3dB dưới đỉnh của phổ trở lên). Định nghĩa này có ưu điểm là phù hợp với thực tế đo lường và phân tích tín hiệu, vì nó dựa trên mức công suất cụ thể, dễ xác định bằng thiết bị phân tích phổ. Cách tiếp cận này phản ánh sát hơn phần phổ mang năng lượng chính của tín hiệu, loại bỏ các thành phần biên độ rất nhỏ ở xa tần số trung tâm, nhờ đó cho giá trị băng thông có ý nghĩa hơn đối với thiết kế mạch lọc, anten hay kênh truyền. Ngoài ra, việc chọn ngưỡng -3 dB tương
179


## Trang 191
<a id="p191"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
ứng với mức nửa công suất là tiêu chuẩn phổ biến trong kỹ thuật, giúp so sánh kết quả giữa các hệ thống trở nên nhất quán. Tuy vậy, định nghĩa này cũng có những hạn chế, như không phản ánh toàn bộ phổ tín hiệu, nên có thể bỏ qua các thành phần quan trọng nếu năng lượng phân tán rộng nhưng không vượt ngưỡng -3 dB. Bên cạnh đó, với những tín hiệu có dạng phổ không đối xứng hoặc nhiều đỉnh công suất, việc xác định băng thông theo tiêu chí này có thể gây nhầm lẫn hoặc không phản ánh đúng tính chất truyền dẫn và thu nhận của tín hiệu.
- Định nghĩa băng thông thông qua băng thông nhiễu tương đương - quy đổi đáp ứng biên độ bình phương |H(f)|2 thành một “hình chữ nhật" có chiều cao bằng biên độ cực đại và độ rộng sao cho diện tích bằng tổng công suất nhiễu đi qua lọc - có ưu điểm là gắn trực tiếp với công suất nhiễu đầu ra dưới giả thiết nhiễu trắng, nhờ đó cung cấp một thước đo tiện dụng để dự báo SNR, so sánh các bộ lọc/kênh không lý tưởng (dốc thoải, gợn, đuôi dài) bằng một đại lượng năng lượng tương đương, và dễ tiêu chuẩn hóa trong đo lường dựa vào cấu hình của máy phân tích phổ. Tuy nhiên, định nghĩa này cũng có những hạn chế: i) phụ thuộc giả thiết nhiễu trắng và tính dừng; khi hệ thống chịu ảnh hưởng của nhiễu màu theo tần số, định nghĩa băng thông này không còn dự đoán đúng công suất nhiễu; ii) nhạy với đuôi phổ và sóng bên xa dải thông, khiến băng thông tương đương có thể “rộng" hơn mức hữu dụng về mặt thông tin; iii) phụ thuộc chuẩn hóa theo đỉnh đáp ứng (đặc biệt với đáp ứng gợn,
nhiều đỉnh, hoặc bất đối xứng), gây sai lệch khi so sánh giữa các kiến trúc lọc;
và iv) bỏ qua cấu trúc phổ của tín hiệu, nên không phản ánh trực tiếp thông lượng dữ liệu hay chất lượng giải điều chế trong các sơ đồ điều chế/phân bổ phổ đặc thù.
- Băng thông là độ rộng dải tần tín hiệu “null-to-null" hay chính là độ rộng dải tần của búp chính. Cách định nghĩa này phản ánh đúng độ rộng của vùng năng lượng tập trung mạnh nhất của tín hiệu (búp chính), từ điểm triệt tiêu đầu tiên ở một bên trên trục tần số đến điểm triệt tiêu đầu tiên ở bên kia, giúp đánh giá độ phân giải phổ và yêu cầu về băng thông kênh truyền. Tuy nhiên, định nghĩa này cũng tồn tại một số hạn chế: nó bỏ qua hoàn toàn ảnh hưởng của các búp phụ và phần phổ ngoài búp chính, nên không phản ánh đầy đủ mức rò nhiễu hay năng lượng ngoài dải; đồng thời, đối với tín hiệu hoặc đáp ứng lọc không có điểm “null" rõ ràng (ví dụ phổ bị gợn hoặc suy giảm dần), việc áp dụng trở nên khó khăn hoặc mang tính ước lượng. Ngoài ra, băng thông null-to-null thường lớn hơn so với băng thông hữu ích trong truyền thông số, dẫn đến đánh giá thiếu chính xác về thông lượng dữ liệu hoặc hiệu suất sử dụng phổ.
180


## Trang 192
<a id="p192"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
- Định nghĩa băng thông là độ rộng dài tần chứa 99% công suất tín hiệu. Định nghĩa này có ưu điểm là phản ánh sát thực tế hơn so với các định nghĩa lý tưởng như “toàn bộ phổ" hay “null-to-null", vì nó chỉ tập trung vào phần năng lượng chính của tín hiệu, loại bỏ các thành phần biên độ rất nhỏ ở xa dải thông.
Cách xác định này có thể áp dụng cho cả tín hiệu có phổ mở rộng vô hạn, giúp đo lường băng thông một cách nhất quán và so sánh giữa các dạng tín hiệu khác nhau. Ngoài ra, nó liên hệ trực tiếp với hiệu quả sử dụng phổ và chất lượng truyền dẫn, đặc biệt hữu ích khi đánh giá khả năng đáp ứng băng thông của kênh truyền. Tuy nhiên, phương pháp này cũng có hạn chế: việc lựa chọn ngưỡng 99% là mang tính quy ước, nên giá trị băng thông có thể thay đổi nếu chọn ngưỡng khác (ví dụ 90% hay 95%). Thêm vào đó, quá trình tính toán yêu cầu tích phân phổ công suất, đòi hỏi phép đo hoặc mô phỏng chính xác; trong môi trường thực tế nhiễu lớn, việc xác định biên phổ chứa đúng 99% năng lượng có thể gặp sai số. Cuối cùng, định nghĩa này không trực tiếp phản ánh hình dạng phổ hay độ dốc sườn phổ, vốn cũng ảnh hưởng đáng kể đến nhiễu và giao thoa giữa các kênh.
- Băng thông đo bằng độ rộng dải tần số mà mật độ phổ công suất giảm đi một lượng chẳng hạn −35 [dB] (-50 [dB]). Cụ thể Gs(f) từ −35 [dB] dưới giá trị phổ lớn nhất. Đây là định nghĩa đơn giản, trực quan và dễ xác định trên đồ thị phổ hoặc từ kết quả đo bằng máy phân tích phổ. Cách tiếp cận này cho phép đánh giá băng thông dựa trên mức suy giảm năng lượng rõ ràng, phù hợp với các yêu cầu kỹ thuật về nhiễu phát xạ ngoài dải (out-of-band emission) hoặc tuân thủ tiêu chuẩn giới hạn phổ. Nó cũng giúp so sánh các bộ lọc hoặc tín hiệu khác nhau theo cùng một chuẩn suy giảm, hỗ trợ thiết kế đáp ứng lọc để hạn chế giao thoa giữa các kênh lân cận. Tuy nhiên, định nghĩa này cũng có một số hạn chế. Trước hết, việc chọn ngưỡng −35 [dB] hay −50 [dB] mang tính quy ước, nên giá trị băng thông đo được có thể khác nhau nếu tiêu chuẩn thay đổi. Bên cạnh đó, trong trường hợp tín hiệu có phổ gợn, không phẳng hoặc nhiều đỉnh phụ, việc xác định “giá trị phổ lớn nhất" và điểm suy giảm tương ứng có thể gây sai số hoặc thiếu nhất quán. Ngoài ra, cách đo này chỉ phản ánh vị trí các thành phần phổ mạnh so với ngưỡng suy giảm, chứ không tính đến tổng công suất hay phân bố năng lượng trong toàn dải tần, do đó đôi khi không phản ánh đúng hiệu quả sử dụng phổ hay mức nhiễu thực tế.
Ví dụ 10.1. Xét điều chế 2-PAM với không gian nhị phân đối cực và hàm p(t) xung vuông định nghĩa như sau p(t) = b1(t) =
1
√
T
PT (t), (10.4)
181


![ce-lec trang 192](../assets/ce-lec/p0192.webp)


## Trang 193
<a id="p193"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
với T = Tb
là chu kỳ bit. Sau đó, chúng ta có hàm mật độ phổ công suất Gs(f) được định nghĩa như sau
Gs(f) = A^2T
sin(πfT)
πfT
2
, (10.5)
và được minh họa như Hình 10.3. Tư quan sát mật độ phổ công suất ta có băng thông của tín hiệu như sau
-3 -2.5 -2 -1.5 -1 -0.5 0 0.5 1 1.5 2 2.5 3 fT b
G (f)
v
Hình 10.3: Phổ tín hiệu với không gian nhị phân đối cực với xung vuông
- Băng thông chứa toàn bộ phổ của tín hiệu: B = ∞ [Hz].
- Băng thông đo đến nửa công suất tín hiệu −3 [dB]: B ≈ 0.44/Tb
[Hz].
- Băng thông biểu diễn tương đương qua nhiễu: B = 0.5/Tb
[Hz].
- Băng thông đo từ “null-to-null": B = 1/Tb
[Hz].
- Băng thông đo bằng 99% năng lượng: B ≈ 10.29/Tb
[Hz].
- Băng thông đo tại năng lượng giảm −35 [dB]: B ≈ 17.57/Tb
[Hz].
- Băng thông đo tại năng lượng giảm −50 [dB]: B ≈ 100.52/Tb
[Hz].
Bây giờ, chúng ta cùng kiểm tra hiệu quả sử dụng phổ của điều chế 2-PAM, được định nghĩa như sau η =
Rb
B
[bps/Hz]. (10.6)
Do đó, hiểu quả sử dụng phổ η mô tả tốc độ bit trên một đơn vị tần số. Đối với bộ lọc thông thấp lý tưởng, hiệu quả sử dụng phổ của điều chế 2-PAM ηid =
Rb
Bid
= 2 [bps/Hz]. (10.7)
182


![ce-lec trang 193](../assets/ce-lec/p0193.webp)


## Trang 194
<a id="p194"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
Bên cạnh đó, nếu bên phát sử dụng bộ lọc RRC với hệ số cuốn α, thì băng thông hệ thống là
B =
R
2
(1 + α)
=
Rb
2
(1 + α) [Hz],
(10.8)
với thành phần dôi ra của băng thông 1 + α do sử dụng bộ lọc RRC chỉ ra tính không lý tưởng của bộ lọc. Do đó, hiệu quả sử dụng băng thông được tính như sau η =
Rb
B
=
2
1 + α
[bps/Hz].
(10.9)
So sánh hiệu quả sử dụng phổ trong (10.9) và (10.7), bộ lọc RRC giảm hiệu quả sử dụng phổ đi một lượng (1 + α) lần.
Bộ điều chế 2-PAM được minh họa như Hình 10.4 bao gồm dữ liệu từ chuỗi dữ liệu nhị phân, gán nhãn sử dụng không gian Hamming, đến đưa ra dạng sóng truyền. Trước hết, chuỗi nhị phân đầu vào uT = (vT [n])∞
−∞
được đưa vào khối gán
e(f)
u = (v [n]) (a[n]) s(t) = a[n] p (t - nT)
+
- T T -
+
- +
p(t)
Hình 10.4: Bộ điều chế 2-PAM
nhãn nhị phân e(·). Với điều chế 2-PAM, mỗi bit nhị phân được gán thành một biên độ xung: ví dụ bit 0 ánh xạ thành −1 và bit 1 ánh xạ thành +1, hoặc ngược lại. Kết quả sau ánh xạ là chuỗi (a[n])∞
−∞
biểu diễn các mức biên độ của các ký hiệu. Tiếp theo, chuỗi hệ số a[n] được đưa qua khối tạo dạng xung p(t). Xung p(t) là dạng sóng cơ sở cho mỗi ký hiệu (ví dụ: xung hình chữ nhật, raised cosine, hay root-raised cosine). Quá trình ghép các ký hiệu vào dạng sóng truyền được mô tả bởi (10.2).
Kết quả s(t) là tín hiệu PAM liên tục theo thời gian, mang thông tin của chuỗi nhị
183


![ce-lec trang 194](../assets/ce-lec/p0194.webp)


## Trang 195
<a id="p195"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
phân ban đầu dưới dạng biên độ xung.
Tại phía thu, sơ đồ giải điều chế 2-PAM được minh họa như Hình 10.5 sử dụng bộ lọc phối hợp và tiêu chuẩn ML. Tín hiệu thu r(t), bao gồm chuỗi ký hiệu PAM
Tiêu chuân
ML
e( )
Đông bô
ký hiêu
R =
1
r(t)
q(t)
y(t) p(t)
t + nT
.
.
T
s [n]
R
v [n]
R
0
Hình 10.5: Bộ giải điều chế 2-PAM
bị ảnh hưởng bởi nhiễu, trước tiên được đưa qua bộ lọc phối hợp với đáp ứng xung q(t) được thiết kế là phiên bản đối xứng thời gian của bộ lọc bên phát p(t) nhằm cực đại hóa tỷ số tín hiệu trên nhiễu (SNR) tại thời điểm lấy mẫu. Đầu ra của bộ lọc y(t) sau đó được lấy mẫu tại các thời điểm t0 + nT, do khối đồng bộ ký hiệu
(symbol synchronization) xác định. Khối đồng bộ này đảm bảo việc lấy mẫu diễn ra đúng đỉnh đáp ứng xung, giúp thu được thống kê đủ cho quá trình quyết định.
Các mẫu y[n] sau bộ lọc phối hợp sẽ được đưa vào bộ quyết định ML. Nếu xung truyền thoả mãn điều kiện Nyquist không nhiễu liên ký hiệu, quyết định ML sẽ đơn giản là so sánh ngưỡng tại 0, tương đương với phát hiện dấu của mẫu để suy ra ký hiệu ±1. Ngược lại, trong trường hợp tồn tại nhiễu liên ký hiệu, tiêu chuẩn ML sẽ được thực hiện thông qua ước lượng dãy tối ưu toàn cục (ví dụ bằng giải thuật giả mã phức tạp hơn như Viterbi), nhằm cực tiểu hóa sai số bình phương giữa tín hiệu quan sát và tín hiệu tái tạo từ các giả thiết chuỗi ký hiệu. Dãy ký hiệu quyết định sR[n] sau đó được đưa qua khối ánh xạ ngược e^(−1)(·) để chuyển đổi thành chuỗi bit thông tin nhị phân vR[n].
10.2 Biểu đồ mắt
Biểu đồ mắt (eye diagram) ở phía thu là một công cụ trực quan quan trọng để đánh giá chất lượng tín hiệu 2-PAM sau khi truyền qua kênh và trước (hoặc sau) quá trình giải điều chế. Biểu đồ này được tạo ra bằng cách chồng nhiều khoảng thời gian ký hiệu của tín hiệu thu y(t) (hoặc r(t)) lên cùng một trục thời gian với chu kỳ bằng T - thời gian ký hiệu. Ở phía thu, đặc biệt sau bộ lọc phối hợp, biểu
184


![ce-lec trang 195](../assets/ce-lec/p0195.webp)


## Trang 196
<a id="p196"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
đồ mắt cho thấy rõ ràng mức độ mở của “mắt" - tức là khoảng cách biên độ giữa hai mức logic tại thời điểm lấy mẫu tối ưu t0 + nT. Một biểu đồ mắt “mở rộng"
(open eye) biểu thị rằng tín hiệu có tỷ số SNR cao, méo dạng nhỏ, và ít nhiễu liên ký hiệu, từ đó đảm bảo xác suất lỗi bit thấp khi áp dụng tiêu chuẩn ML. Ngược lại, biểu đồ mắt “khép” (eye closure) cho thấy SNR thấp hoặc nhiễu liên ký hiệu đáng kể, khiến việc phân tách hai mức tín hiệu khó khăn và tăng nguy cơ sai quyết định. Các đặc điểm chính quan sát được từ biểu đồ mắt ở phía thu như minh họa
Hình 10.6 bao gồm:
- Độ mở theo phương đứng (vertical opening) liên quan trực tiếp đến SNR: càng mở rộng, tín hiệu càng ít bị ảnh hưởng bởi nhiễu.
- Độ mở theo phương ngang (horizontal opening) phản ánh mức độ nhạy của hệ thống với sai lệch thời gian lấy mẫu: càng mở, đồng bộ thời gian càng dễ và ít nhạy cảm với jitter.
- Độ dốc của sườn tín hiệu liên quan đến tốc độ chuyển mức và băng thông của hệ thống.
- Độ dày của đường tín hiệu cho biết mức nhiễu tức thời và méo dạng xung.
Độ nhạy với sai
số định thời
(Sensitivity to
timing error)
Thời điểm lấy
mẫu tối ưu
(Optimum
sampling time)
Méo dạng tại các
điểm qua không
(Distortion of
zero crossings)
Biên độ giới
hạn nhiễu
(Noise margin)
Độ méo đỉnh
(Peak distortion)
Hình 10.2.1: Minh họa các đại lượng trong biểu đồ mắt
Hình 10.6: Minh họa các định lượng trong biểu đồ mắt
Trong hệ thống giải điều chế 2-PAM sử dụng bộ lọc phối hợp, nếu xung phát tuân theo tiêu chuẩn Nyquist, biểu đồ mắt tại đầu ra bộ lọc phối hợp sẽ có mắt mở tối đa tại thời điểm lấy mẫu. Điều này đảm bảo rằng bộ quyết định ML có thể hoạt động gần mức tối ưu, đồng thời giúp chúng ta dễ dàng đánh giá chất lượng kênh truyền, xác định nguyên nhân suy giảm chất lượng (nhiễu, nhiễu liên ký hiệu, méo phi tuyến) và tinh chỉnh tham số hệ thống để cải thiện hiệu năng.
Ví dụ 10.2. Xem xét một hệ thống truyền thông sử dụng 2-PAM với bộ lọc bên phát p(t) = b1(t) = 1
√
T
PT (t), bộ lọc bên thu q(t) = p(T − t) = 1
√
T
PT (t), và bộ lọc
185


![ce-lec trang 196](../assets/ce-lec/p0196.webp)


## Trang 197
<a id="p197"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
tổng hợp x(t) = p(t) ⊗ q(t). Biểu đồ mắt trong trường hợp dùng bộ lọc thông thấp lý tưởng được minh họa như Hình 10.7. Biểu đồ mắt của hệ thống 2-PAM sử dụng
Hình 10.2.2: Biểu đồ mắt của hệ thống sử dụng điều chế 2-PAM và bộ lọc thông thấp lý tưởng
Hình 10.7: Biểu đồ mắt hệ thống sử dụng điều chế 2-PAM và bộ lọc thông thấp lý tưởng bộ lọc thông thấp lý tưởng thể hiện rõ ràng hai mức tín hiệu ổn định tại +1 và −1, tương ứng với hai ký hiệu của sơ đồ điều chế. Bộ lọc thông thấp lý tưởng với băng thông giới hạn ở 1
2T
loại bỏ hoàn toàn các thành phần tần số cao hơn, đảm bảo tín hiệu ở đầu ra có dạng mượt, không xuất hiện gợn sóng. Nhờ đáp ứng biên độ và pha lý tưởng, dạng xung tại đầu thu thoả mãn tiêu chuẩn Nyquist, từ đó loại bỏ nhiều liên ký hiệu tại các thời điểm lấy mẫu tối ưu. Trong biểu đồ, độ mở mắt tối đa cả về phương đứng và phương ngang tại thời điểm t = T, cho thấy hệ thống đạt tỷ số tín hiệu trên nhiễu (SNR) cao và ít nhạy cảm với sai lệch thời gian lấy mẫu.
Độ dốc của các sườn tín hiệu đối xứng phản ánh tính tuyến tính của hệ thống và đáp ứng pha tuyến tính của bộ lọc.
Trong trường hợp sử dụng bộ lọc RRC với hệ số cuốn α = 0.5 và dưới tác động của nhiễu AWGN, biểu đồ mắt thể hiện như Hình 10.8. Đồ thị cho thấy “mắt" mở
Hình 10.8: Biểu đồ mắt thực tế của hệ thống sử dụng bộ lọc RRC với hệ số cuốn α = 0.5 khá đều, thể hiện đặc trưng thỏa điều kiện Nyquist tại thời điểm lấy mẫu. Với cặp
RRC–RRC, đáp ứng tổng là raised-cosine (RC) nên các điểm t = nT có nhiễu liên
186


![ce-lec trang 197](../assets/ce-lec/p0197.webp)


## Trang 198
<a id="p198"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
ký hiệu bằng 0; vì vậy, ngay cả khi các vệt tín hiệu dày lên do AWGN, các đỉnh mẫu vẫn tập trung quanh hai mức ±1. Hệ số cuốn α = 0.5 mang lại băng thông tín hiệu B = 1+α
2T
= 0.75
T
; rộng hơn so với α nhỏ, nên sườn chuyển mức nhanh hơn và
“mắt" mở ngang tốt hơn (dễ đồng bộ thời gian), đồng thời đuôi xung ngắn hơn nên nhạy cảm nhiễu liên ký hiệu do lệch thời gian cũng giảm. Dưới tác động AWGN, độ dày của các vệt ở hai mức và tại điểm giao tăng lên (mở dọc bị thu hẹp), phản ánh phương sai nhiễu sau bộ lọc phối hợp.
10.3 Xác suất lỗi của điều chế 2-PAM
Tương tự các chương trước, xác suất lỗi ký hiệu (SER) và xác suất lỗi bit (BER) của hệ thống 2-PAM theo hàm erfc như sau
Prb(e) =
1
2
erfc
Eb
N0
, (10.10)
với Eb
là năng lượng bit và N0
là mật độ công suất nhiễu. Hình 10.9 minh họa kết quả xác suất lỗi trong (10.10).
Hình 10.9: Xác xuất lỗi của hệ thống sử dụng điều chế 2-PAM
10.4 Mã đường truyền từ điều chế 2-PAM
Mã lưỡng cực bipolar NRZ (Non-return to zero): Đây là phương pháp mã hóa dữ liệu nhị phân sử dụng hai mức điện áp đối xứng biểu diễn các bit 0 và 1. Tín hiệu NRZ không quay trở lại mức 0 giữa các bit như minh họa Hình 10.10. Chùm tín hiệu trong không gian một chiều (d = 1) được định nghĩa M = {s1(t) =
187


![ce-lec trang 198](../assets/ce-lec/p0198.webp)


## Trang 199
<a id="p199"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
Hình 10.10: Tập tín hiệu bipolar NRZ
+APT (t), s2(t) = −APT (t)} với véc-tơ cơ sở trực chuẩn b1(t) = 1
√
T
PT (t). Chùm tín
hiệu rời rạc sau khi chiếu các tín hiệu chuẩn lên véc-tơ cơ sở b1(t) được biểu diễn như sau M = {s1 = +α, s2 = −α}. Do đó, dạng sóng truyền s(t) được định nghĩa s(t) =
∞
n=−∞
a[n]p(t − nT), a[n] ∈ {+α, −α}. (10.11)
Hình 10.11 mô tả dạng sóng truyền của chuỗi bit uT = (1010) sử dụng điểu chế
2-PAM có xung hình chữ nhật. Bit 0 được gán với mức biên độ −A và bit 1 được gán với mức biên độ +A. Hàm mật độ phổ công suất của mã lưỡng cực NRZ được
Hình 10.11: Dạng sóng truyền của chuỗi bit uT
= (1010)
định nghĩa với dạng sóng truyền (10.11) như sau
Gs(f) = σ^2
a
|P(f)|2
T
= A^2Tsinc2(fT),
(10.12)
và được minh họa trong Hình 10.12.
Mã lưỡng cực bipolar RZ (return to zero): Đây là phương pháp mã hóa dữ liệu
188


![ce-lec trang 199](../assets/ce-lec/p0199.webp)


## Trang 200
<a id="p200"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
Hình 10.12: Hàm mật độ phổ công suất của mã lưỡng cực NRZ nhị phân sử dụng hai mức điện áp đối xứng để biểu diễn các bit 0 và 1, giống NRZ, nhưng có sự khác biệt là trở về mức 0 ở nửa chu kỳ. Chùm tín hiệu trong không gian một chiều được định nghĩa như sau M = {s1(t) = +APT/2
(t), s2(t) = −APT/2
(t)}
và được minh họa như Hình 10.13. Bằng việc sử dụng véc-tơ trực chuẩn b1(t) =
Hình 10.13: Tín hiệu của mã lưỡng cực bipolar RZ
√
2
√
T
PT/2
(t), chúng ta có thể định nghĩa chùm tín hiệu rời rạc M = {s1 = +α, s2 =
−α}. Sau đó, dạng sóng truyền s(t) được định nghĩa như trong (10.11), chú ý ở đây p(t) được định nghĩa khác. Hình 10.14 minh họa chuỗi bit nhị phân uT = (1010) và dạng sóng truyền s(t) sử dụng mã lưỡng cực BRZ. Sử dụng tính chất đối cực của
Hình 10.14: Dạng sóng truyền sử dụng mã BRZ của chuỗi bit uT
= (1010)
mã BRZ với µa = 0 và phương sai σ^2
a
, chúng ta có mật độ phổ công suất Gs(f) của
189


![ce-lec trang 200](../assets/ce-lec/p0200.webp)


## Trang 201
<a id="p201"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
tín hiệu s(t) được biểu diễn như sau
Gs(f) = σ^2
a
|P(f)|2
T
=
A^2T
4
sinc2
fT
2
,
(10.13)
và được minh họa như trong Hình 10.15. Mã lưỡng cực tam giác (bipolar triangular):
Hình 10.15: Hàm mật độ phổ công suất của mã BRZ
Có chùm tín hiệu được biểu diễn trong không gian một chiều M = {s1(t) =
+A∆T (t), s2(t) = −A∆T (t)}, với xung tam giác ∆T (t) được định nghĩa như sau
∆T (t) =
⎧
⎨
⎩
1 − 2
T
t − T
2
, 0 ≤ t ≤ T,
0, trường hợp khác.
(10.14)
Hai tín hiệu s1(t) và s2(t) được minh họa như trong Hình 10.16. Bởi vì không gian
Hình 10.16: Tập tín hiệu mã lưỡng cực tam giác tín hiệu một chiều, chúng ta định nghĩa véc-tơ cơ sở trực chuẩn b1(t) = 3
T
∆T (t)
và chiếu chùm tín hiệu M lên véc-tơ này. Kết quả chùm tín hiệu rời rạc được định nghĩa như sau M = {s1 = +α, s2 = −α}. Sau đó, dạng sóng truyền s(t) được biểu diễn như trong (10.11) nhưng với bộ lọc bên phát là hàm tam giác. Với chuỗi bit
190


![ce-lec trang 201](../assets/ce-lec/p0201.webp)


## Trang 202
<a id="p202"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
nhị phân uT = (1010), dạng sóng truyền của mã lưỡng cực tam giác được minh họa như Hình 10.17. Hàm mật độ phổ công suất của tín hiệu s(t) được biểu diễn như
Hình 10.17: Dạng sóng truyền sử dụng mã lưỡng cực tam giác của chuỗi bit uT
= (1010)
sau
Gs(f) = σ^2
a
|P(f)|2
T
=
A^2T
4
sinc4
fT
2
,
(10.15)
đây là hàm bậc bốn của sinc và được minh họa như trong Hình 10.18. Mã Manchester:
Hình 10.18: Mật độ phổ công suất của tín hiệu sử dụng mã lưỡng cực tam giac
Đây là phương pháp mã hóa dữ liệu nhị phân sử dụng hai mức điện áp để biểu diễn các bit 0 và 1, giống như NRZ, RZ, nhưng có sự khác biệt là sự thay đổi mức điện áp giữa mỗi nửa chu kỳ của một bit. Trong mỗi nửa chu kỳ bit, tín hiệu sẽ chuyển đổi mức điện áp một lần, từ cao sang thấp hoặc từ thấp sang cao. Chùm tín hiệu liên tục biểu diễn như sau M = {s1(t) = +Ax(t), s2(t) = −Ax(t)} với x(t) = [+PT/2
(t) − PT/2
(t − T/2)]. Hai tín hiệu s1(t) và s2(t) của mã Manchester được minh họa như trong Hình 10.19.
191


![ce-lec trang 202](../assets/ce-lec/p0202.webp)


## Trang 203
<a id="p203"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
Hình 10.19: Tập tín hiệu của mã Manchester
Trong không gian tín hiệu một chiều, chúng ta xem xét véc-tơ trực chuẩn b1(t) =
1
√
T
+PT/2
(t) − PT/2
(t − T/2) và, do đó, chùm tín hiệu rời rạc M = {s1 = +α, s2 =
−α} đạt được bằng việc chiếu s1(t) và s2(t) lên cơ sở trực chuẩn. Dạng sóng truyền s(t) của mã Manchester được biểu diễn như trong (10.11) với bộ lọc bên phát định nghĩa riêng. Hình 10.20 minh họa dạng sóng truyền của mã Manchester cho chuỗi bit nhị phân uT = (1010). Mật độ phổ công suất dạng sóng truyền biểu diễn bởi mã
Manchester được định nghĩa trong Định lý 10.1.
Hình 10.20: Dạng sóng truyền (Pseudoternary waveform) của chuỗi bit 1010
Định lý 10.1. Nếu biên độ a[n] ∈ {+A, −A} là các biến ngẫu nhiên độc lập có giá trị trung bình µa = 0 và phương sai σ^2 a
= A^2. Hàm mật độ phổ tín hiệu của mã
Manchester được định nghĩa như sau
Gs(f) = σ^2
a
|P(f)|2
T
= A^2T
sin4 πf^T
2
πf^T
2
2
.
(10.16)
Chứng minh. Trước tiên, chúng ta có bộ lọc bên phát p(t) được định nghĩa dựa vào
192


![ce-lec trang 203](../assets/ce-lec/p0203.webp)


## Trang 204
<a id="p204"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
véc-tơ cơ sở trực chuẩn b1(t) như sau
p(t) = b1(t)
=
1
√
T
+PT/2
(t) − PT/2
t −
T
2
.
(10.17)
Sử dụng biến đổi Fourier cho p(t), chúng ta có phổ P(f) được biểu diễn như sau
P(f) =
1
√
T
+
T
2
sinc f
T
2
exp −j2πf
T
4
−
T
2
sinc f
T
2
exp −j2πf
3T
4
= +
√
T
2
sinc f
T
2
exp − j2πf
T
4
1 − exp − jπfT ,
(10.18)
với exp(−j2πfT/4) = exp(−j2πf3T/4). Do đó công suất của P(f) tại một tần số f được tính như sau
|P(f)|2 =
T
4
sinc2 f
T
2
|1 − cos(−πfT) − j sin(−πfT)|2
=
T
4
sinc2 f
T
2
|1 − cos(−πfT) + j sin(πfT)|2
=
T
4
sinc2 f
T
2
[1 + cos2(πfT) − 2 cos(πfT) + sin2(πfT)]
=
T
2
sinc2 f
T
2
[1 − cos(πfT)]
= Tsinc2 f
T
2
sin2 πf
T
2
,
(10.19)
trong đó (a) đạt được bằng cách sử dụng tính chất lượng giác sin(A/2) = 1−cos(A)
2
.
Chúng ta lưu ý rằng Gs(f) = σ^2
a
|P(f)|2/T do tính chất của chuỗi a[n]. Sử dụng σ^2 a
= A^2 và P(f) trong (10.19), chúng ta có kết quả như định lý.
Kết quả hàm mật độ phổ công suất trong (10.16) chỉ ra công suất đạt giá trị cực đại tại f ≈ 0.74
T
. Hình 10.21 minh họa mật độ phổ công suất của tín hiệu dùng mã Manchester. Mã đơn cực unipolar NRZ: Đây là phương pháp mã hóa dữ liệu nhị phân sử dụng hai mức điện áp dương và mức điện áp 0V biểu diễn các bit 1 và 0. Giống với tín hiệu Bipolar NRZ, tín hiệu này không quay trở về mức 0 giữa các bit. Trong không tin tín hiệu một chiều, chùm tín hiệu liên tục M = {s1(t) =
+APT (t), s2(t) = 0} và được minh họa như Hình 10.22. Với véc-tơ cơ sở trực chuẩn b1(t) = 1
√
T
PT (t), chúng ta có chùm tín hiệu rời rạc M = {s1 = +α, s2 = 0} và dạng
193


![ce-lec trang 204](../assets/ce-lec/p0204.webp)


## Trang 205
<a id="p205"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
Hình 10.21: Mật độ phổ công suất của tín hiệu sử dụng mã Manchester
Hình 10.22: Các tín hiệu của mã đơn cực unipolar NRZ sóng truyền s(t) =
∞
n=−∞
a[n]p(t − nT), a[n] ∈ {+α, 0}. (10.20)
Hình 10.24 minh họa dạng sóng truyền của chuỗi bit uT = (1010) sử dụng mã đơn cực unipolar NRZ. Bên cạnh đó, mật độ phổ công suất của tín hiệu s(t), ký hiệu là
Hình 10.23: Dạng sóng truyền của của chuỗi bit uT
= (1010)
Gs(f), được xác định như trong Định lý 10.2.
Định lý 10.2. Giả sử chuỗi a[n] ∈ {+A, 0}, hàm mật độ phổ công suất của tín hiệu sử dụng mã unipolar NRZ được tính như sau
Gs(f) =
A^2
4
Tsinc2(fT) +
A^2
4
δ(f). (10.21)
194


![ce-lec trang 205](../assets/ce-lec/p0205.webp)


## Trang 206
<a id="p206"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
Chứng minh. Với biên độ a[n] ∈ {+A, 0} là các biến ngẫu nhiên độc lập tuyến tính, chúng ta có đặc tính thống kê
E{a[n]} =
A
2
,
E{a^2[n]} =
A^2
2
.
(10.22)
với hàm định dạng xung của mã đơn cực như minh họa trong Hình 10.22, phổ P(f) được tính như sau
P(f) = Tsinc(fT) exp(−jπfT). (10.23)
Do đó, năng lượng |P(f)|2 tại một tần số bất kỳ được tính như sau
|P(f)|2 = T^2sinc2(fT). (10.24)
Mặt khác, hàm mật độ phổ công suất dạng tổng quát của mã đường dây được định nghĩa như sau
Gs(f) = σ^2
a
|P(f)|2
T
+
µ^2
a
T^2
+∞
n=−∞
P
n
T
2
δ f −
n
T
(10.25)
Sử dụng kết quả trong (10.22), chúng ta có σ^2 a
= A^2/4 và µa = A/2. Lấy giá trị của
(10.24) ứng với xung Di-rac tại n = 0 chúng ta có kết quả như trong định lý.
Sử dụng kết quả (10.21), hàm mật độ phổ tín hiệu đơn cực unipolar NRZ được minh họa như trong Hình 10.24. Mã đơn cực unipolar RZ: Đây là phương pháp
Hình 10.24: Mật độ phổ công suất của tín hiệu sử dụng mã đơn cực unipolar NRZ
195


![ce-lec trang 206](../assets/ce-lec/p0206.webp)


## Trang 207
<a id="p207"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
mã hóa dữ liệu nhị phân sử dụng hai mức điện áp dương và mức điện áp 0V biểu diễn các bit 1 và 0. Giống với tín hiệu bipolar RZ, tín hiệu này trở về mức 0 ở giữa chu kỳ của bit ứng với mức điện áp dương. Trong không gian tín hiệu một chiều, chùm tín hiệu của mã đơn cực unipolar RZ M = {s1(t) = +APT/2
(t), s2(t) = 0}
và được minh họa như Hình 10.25. Chúng ta có véc-tơ Vector trực chuẩn b1(t) =
Hình 10.25: Chùm tín hiệu của mã đơn cực unipolar RZ
2
T
PT/2
(t). Do đó, chùm tín hiệu rời rạc được định nghĩa M = {s1 = +α, s2 = 0}
và dạng sóng truyền s(t) được mô tả như sau s(t) =
∞
n=−∞
a[n]p(t − nT), a[n] ∈ {+α, 0}. (10.26)
Hình 10.26 mô tả dạng sóng truyền s(t) của chuỗi tín hiệu đầu vào uT = (1010).
Mật độ phổ công suất của mã đơn cực unipolar RZ zuất hiện xung Dirac tại gốc
Hình 10.26: Dạng sóng truyền s(t) sử dụng mã đơn cực unipolar RZ với chuỗi bit nhị phân uT
= (1010).
tọa độ và các vị trí bội lẻ của 1/T với công thức như sau
Gs(f) =
A^2
16
Tsinc2 f
T
2
+
A^2
16
+∞
i=−∞
sinc2
(2i + 1)
2
δ f −
(2i + 1)
T
. (10.27)
Sử dụng kết quả trong (10.27), hàm mật độ phổ công suất được minh họa như
Hình 10.27.
196


![ce-lec trang 207](../assets/ce-lec/p0207.webp)


## Trang 208
<a id="p208"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
Hình 10.27: Mật độ phổ công suất của tín hiệu sử dụng mã unipolar RZ
10.5 Điều chế biên độ xung m-PAM
Tương tự với 2-PAM đã trình bày trước đó, điều chế m-PAM cũng có những tính chất như sau: điều chế băng tần cơ sở, không gian tín hiệu 1 chiều, m tín hiệu đối xứng qua gốc tọa độ, thông tin được “ẩn" trong biên độ của xung.
Giả sử chúng ta có tập hợp tín hiệu chuẩn s1(t), . . . , si(t), . . . , sm(t) xác định trên
[0, T] được dùng để tạo nên tín hiệu truyền đi ở phía phát. Chùm tín hiệu sau đó được định nghĩa như sau M = {si(t) = αip(t)}m i=1 với αi là biên độ của tín hiệu si(t). Véc-tơ cơ sở b1(t) = p(t) sẽ định nghĩa không gian tín hiệu một chiều tương ứng. Sau đó, chúng ta có thể định nghĩa tập các tín hiệu rời rạc như sau
M = {s1 = −(m−1)α, s2 = −(m−3)α, . . . , sm−1 = +(m−3)α, sm = +(m−1)α},
(10.28)
với M ⊆ R. Mỗi ký hiệu trong điều chế m-PAM có k = log2
(m) bit, chu kỳ của
mỗi ký hiệu T = kTb
, và tốc độ của mỗi ký hiệu R = Rb/k.
Ví dụ 10.3. Điều chế 4-PAM có chùm tín hiệu rời rạc được định nghĩa như sau
M = {s1 = −3α, s2 = −α, s3 = +α, s4 = +3α} ⊆ R, (10.29) với bốn tín hiệu đối xứng qua gốc tọa độ như minh họa trong Hình 10.28. Tương
Hình 10.28: Chòm sao điều chế tín hiệu 4-PAM
197


![ce-lec trang 208](../assets/ce-lec/p0208.webp)


## Trang 209
<a id="p209"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
tự, chúng ta có chùm tín hiệu rời rạc của điều chế 8-PAM được định nghĩa như sau
M = {s1 = −7α, s2 = −5α, s3 = −3α, s4 = −α, s5 = +α, s6 = +3α, s7 = +5α, s8 = +7α}, (10.30) với tám tín hiệu đối xứng qua gốc tọa độ như minh họa trong Hình 10.29.
Hình 10.29: Chòm sao điều chế tín hiệu 8-PAM
Để thực hiện truyền dữ liệu, bên phát cần thực hiện gán nhãn nhị phân e : Hk
↔
M. Lưy ý, chúng ta có thể gán nhãn nhị phân sử dụng phương pháp gán nhãn Gray để đảm bảo các ký hiệu liền kề chỉ sai khác nhau một bit nhằm tối ưu hóa xác suất lỗi của hệ thống.
Ví dụ 10.4. Xem xét điều chế 4-PAM (m = 4), chúng ta có thể gán nhãn nhị phân như Hình 10.30 với mỗi ký hiệu gồm k = log2 m = 2 bit. Từ Hình 10.30 chúng ta
Hình 10.30: Gán nhãn nhị phân trong điều chế 4-PAM sử dụng phương pháp gán nhãn
Gray
có quá trình gián nhãn nhị phân v1 = (00) ↔ s1 = −3α, v2 = (01) ↔ s2 = −α, v3 = (10) ↔ s1 = +α, và v1 = (11) ↔ s1 = +3α. Phương pháp gán nhãn Gray này đảm bảo hai ký hiệu liền kề trên chòm sao điều chế chỉ sai khác nhau một bit.
Tương tự, xem xét điều chế 8-PAM (m = 8), chúng ta có thể gán nhãn nhị phân như Hình 10.31 với mỗi ký hiệu gồm k = log2 m = 3 bit. Từ Hình 10.31 chúng ta
198


![ce-lec trang 209](../assets/ce-lec/p0209.webp)


## Trang 210
<a id="p210"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
Hình 10.31: Gán nhãn nhị phân trong điều chế 8-PAM sử dụng phương pháp gán nhãn
Gray
có quá trình gián nhãn nhị phân
v1 = (110) ↔ s1 = −7α,
v2 = (111) ↔ s2 = −5α,
v3 = (101) ↔ s3 = −3α,
v4 = (100) ↔ s4 = −α,
v5 = (000) ↔ s5 = +α,
v6 = (001) ↔ s6 = +3α,
v7 = (011) ↔ s7 = +5α,
v8 = (010) ↔ s8 = +7α.
(10.31)
Phương pháp gán nhãn Gray này đảm bảo hai ký hiệu liền kề trên chòm sao điều chế chỉ sai khác nhau một bit.
Tùy thuộc vào bộ lọc bên phát p(t), hệ thống sinh ra các dạng sóng truyền khác nhau như Ví dụ 10.5 sử dụng điều chế 4-PAM.
Ví dụ 10.5. Xem xét chuỗi bit nhị phân uT = (10110011). Nếu phía phát sử dụng bộ lọc định hình xung p(t) = 1
√
T
PT (t), chúng ta có dạng sóng truyền như Hình 10.32.
Bên cạnh đó, nếu bộ lọc RRC với hệ số cuốn α = 0.5 được sử dụng ở bên phát, chúng ta có dạng sóng truyền như Hình 10.33.
Bây giờ chúng ta xem xét băng thông và hiệu suất sử dụng phổ của hệ thống sử dụng điều chế m-PAM. Đối với trường hợp thứ nhất, nếu p(t) là bộ lọc thông thấp lý tưởng, thì băng thông sử dụng
Bid =
R
2
=
Rb/k
2
[Hz],
(10.32)
với R là tốc độ ký hiệu và Rb
là tốc độ bit. Ở đây, chúng ta sử dụng mối quan hệ
199


![ce-lec trang 210](../assets/ce-lec/p0210.webp)


## Trang 211
<a id="p211"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
Hình 10.32: Ví dụ bộ lọc xung vuông
p(t) = RRC, α = 0.5
2 4 6 8 10 12 14 16 18 20
0
-4
-3
-2
-1
0
1
2
3
4
-3 +1 -1 -1 -1 +3 -1 +1 -1 -1 -1 -3 +1 -1 -1 -1 -3 -3
Hình 10.33: Ví dụ bộ lọc RRC
R = Rb/k với k là số bit trong mỗi ký hiệu. Do đó, hiệu suất sử dụng phổ của hệ thống sử dụng bộ lọc thông thấp lý tưởng và điều chế m-PAM như sau ηid =
Rb
Bid
= 2k [bps/Hz],
(10.33)
nghĩa là hiệu suất sử dụng phổ của m-PAM gấp k lần hiệu suất sử dụng phổ của
2-PAM. Trường hợp p(t) là bộ lọc RRC với hệ số cuốn α, chúng ta có băng thông sử dụng như sau
B =
R
2
(1 + α)
=
Rb/k
2
(1 + α),
(10.34)
hệ số 1 + α chỉ ra lượng băng thông nhiều hơn trường hợp bộ lọc thông thấp lý tưởng. Chúng ta có hiệu suất sử dụng phổ trong trường hợp sử dụng bộ lọc RRC như sau η =
Rb
B
=
2k
1 + α
[bps/Hz].
(10.35)
Sơ đồ bộ điều chế của hệ thống sử dụng điều chế m-PAM được minh họa ở
Hình 10.35 từ chuỗi bit nhị phân đến dạng sóng truyền đưa ra môi trường. Dãy tín hiệu vào rời rạc theo thời gian uT = (vT [n])∞
−∞
trước hết được đưa vào khối gán
nhãn nhị phân, nơi các phần tử của dãy này được ánh xạ sang các giá trị biên độ tương ứng a[n] theo sơ đồ điều chế m-PAM. Các giá trị a[n] đại diện cho mức biên độ rời rạc của tín hiệu PAM, thường được chọn sao cho cân bằng công suất và giảm
200


![ce-lec trang 211](../assets/ce-lec/p0211.webp)


## Trang 212
<a id="p212"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
Hình 10.34: Hệ thống phía phát sử dụng điều chế m-PAM xác suất lỗi. Chúng ta có m mức biên độ khác nhau a[n] ∈ {−(m − 1)α, −(m − 3)α, ..., +(m − 3)α, +(m − 1)α}. (10.36)
Tiếp theo, dãy biên độ a[n] được đưa vào khối tạo dạng xung p(t). Quá trình này sử dụng một hàm xung cơ sở p(t) (ví dụ xung vuông, raised cosine, v.v.) để biến đổi các giá trị rời rạc thành tín hiệu tương tự liên tục theo thời gian. Kết quả của khối này là tín hiệu phát hay dạng sóng truyền theo thời gian s(t) = ∞
−∞
a[n]p(t − nT),
trong đó T là chu kỳ ký hiệu. Như vậy, toàn bộ hệ thống bên phát m-PAM bao gồm ba bước chính: gán nhãn nhị phân nhằm ánh xạ dữ liệu sang các mức biên độ (mã hóa), tạo dạng xung nhằm kiểm soát phổ tín hiệu và giảm nhiễu liên ký hiệu, và cuối cùng phát ra tín hiệu liên tục s(t) ra kênh truyền.
Ở phía thu, khi nhận được tín hiệu có nhiễu, hệ thống sẽ thực hiện giải điều chế như minh họa Hình 10.35 từ tín hiệu nhận r(t) đến chuỗi bit được khôi phục vR[n].
Tín hiệu thu được từ kênh r(t) trước hết được đưa vào bộ lọc phối hợp với đáp ứng uOưỚCĐ
ĐỒ NG BỘ
KÝ TỰ
TIÊU
CHUẨN
ML
Hình 10.35: Hệ thống phía thu sử dụng giải điều chế m-PAM xung q(t), nhằm cực đại hóa tỉ số tín hiệu trên nhiễu tại thời điểm lấy mẫu. Kết quả đầu ra của bộ lọc phối hợp là y(t), sau đó tín hiệu này đi qua bộ lấy mẫu với khoảng lấy mẫu T và thời điểm bắt đầu lấy mẫu t0 +nT được xác định bởi khối đồng bộ ký
201


![ce-lec trang 212](../assets/ce-lec/p0212.webp)


## Trang 213
<a id="p213"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
hiệu (symbol synchronization). Chuỗi các giá trị mẫu thu được sẽ được nhân với hàm xung p1(t) hoặc xử lý tương đương để thu được các giá trị ước lượng phù hợp với tiêu chí ML. Bộ quyết định ML sẽ so sánh các giá trị mẫu với các mức biên độ của sơ đồ m-PAM, từ đó đưa ra các ký hiệu rời rạc sR[n] tương ứng. Cuối cùng, các ký hiệu sR[n] được đưa vào khối ánh xạ ngược e^(−1)(·), khôi phục lại chuỗi bit dữ liệu vR[n] ban đầu. Nhờ bộ lọc phối hợp và đồng bộ ký hiệu, hệ thống có khả năng giảm thiểu sai số và đảm bảo việc khôi phục dữ liệu chính xác trong điều kiện nhiễu và méo tín hiệu từ kênh truyền.
Tại phía thu, chúng ta có thể quan sát biểu đồ mắt với những ảnh hưởng của hệ thống và kênh truyền như Hình 10.36 với tín hiệu 4-PAM và Hình 10.37 với tín hiệu 8-PAM sử dụng bộ lọc RRC có hệ số cuốn α = 0.5. Dựa vào hai đồ thị mắt
4-PAM, p(t) = RRC với α = 0.5.
Hình 10.36: Biểu đồ mắt cho hệ thống sử dụng điều chế 4-PAM
8-PAM, p(t) = RRC với α = 0.5.
Hình 10.37: Biểu đồ mắt cho hệ thống sử dụng điều chế 8-PAM này, chúng ta có thể phân tích và đánh giá chất lượng tín hiệu số, được tạo ra bằng cách chồng nhiều chu kỳ tín hiệu lên nhau trong miền thời gian. Mỗi “mắt" trên đồ thị đại diện cho khoảng thời gian tối ưu để lấy mẫu tín hiệu, và độ mở của mắt phản ánh khả năng phân biệt giữa các mức tín hiệu. Một đồ thị mắt lý tưởng sẽ có các mắt mở rộng và rõ ràng, thể hiện ít nhiễu và méo dạng, đồng thời sai lệch thời điểm lấy mẫu (timing jitter) nhỏ. Ở điều chế 4-PAM, tín hiệu chỉ gồm bốn mức biên độ rời rạc. Khoảng cách Euclidean giữa các mức biên độ tương đối lớn nên “mắt" trên biểu đồ mở rộng và dễ quan sát hơn. Điều này cho phép bộ thu phân biệt tín hiệu một cách chính xác hơn ngay cả khi có nhiễu, dẫn đến xác suất lỗi bit thấp hơn trong cùng điều kiện tỉ số tín hiệu trên nhiễu (SNR). Độ mở lớn của mắt cũng đồng nghĩa với việc hệ thống có khả năng chịu méo dạng xung và sai lệch thời điểm lấy mẫu tốt hơn. Ngược lại, ở điều chế 8-PAM, tín hiệu gồm tám mức biên độ. Do số mức tăng gấp đôi so với 4-PAM, nên khoảng cách giữa các mức biên độ giảm đáng
202


![ce-lec trang 213](../assets/ce-lec/p0213.webp)


## Trang 214
<a id="p214"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
kể, làm cho “mắt" trở nên hẹp hơn và các đường tín hiệu trở nên dày đặc. Khi đó, tín hiệu trở nên nhạy cảm hơn với nhiễu và méo dạng, khiến tỉ lệ lỗi bit tăng nếu
SNR không đủ cao. Tuy nhiên, lợi thế lớn của 8-PAM là khả năng truyền tải nhiều thông tin hơn trên mỗi ký hiệu (3 bit/ký hiệu so với 2 bit/ký hiệu ở 4-PAM), giúp tăng hiệu suất băng thông của hệ thống. Chính vì vậy, 8-PAM thường được sử dụng trong các hệ thống truyền thông có SNR cao, nơi mà độ mở mắt hẹp vẫn đảm bảo khả năng giải mã chính xác. Tóm lại, có sự đánh đổi rõ rệt giữa độ tin cậy và hiệu suất băng thông khi lựa chọn số mức PAM. Hệ điều chế 4-PAM cho độ mở mắt lớn, khả năng chống nhiễu cao, phù hợp với kênh truyền có SNR thấp đến trung bình. Trong khi đó, 8-PAM tối ưu hóa thông lượng dữ liệu, nhưng yêu cầu kênh truyền sạch và SNR cao để hạn chế sai số do khoảng cách biên độ nhỏ giữa các mức tín hiệu. Quan sát trên đồ thị mắt cho thấy 8-PAM có nhiều “mắt” nhỏ hơn và sát nhau, trong khi 4-PAM có cấu trúc mắt ít và rõ ràng hơn, minh chứng trực quan cho sự khác biệt này.
Xác suất lỗi bit của hệ thống m-PAM có thể đạt được bằng cách áp dụng phép tính gần đúng tiệm cận như sau
Prb(e) ≈
m − 1
mk
erfc
3k
m^2 − 1
Eb
N0
. (10.37)
Đây là một hàm của số mức điều chế m, chỉ số điều chế k, và tỉ số năng lượng bit trên nhiễu Eb/N0
. Ví dụ, sử dụng công thức (10.37), chúng ta có thể tính xác suất lỗi xấp xỉ cho 2-PAM và 4-PAM như sau
Prb,2−PAM(e) ≈
1
2
erfc
Eb
N0
,
Prb,4−PAM(e) ≈
3
8
erfc
2
5
Eb
N0
.
(10.38)
Dựa vào kết quả này chúng ta quan sát thây điều chế 2-PAM có xác suất lỗi tốt hơn
4-PAM với độ lợi tỉ lệ với 10 log(5/2) ≈ 4 [dB]. Hình 10.38 so sánh xác suất lỗi bit của hệ thống sử dụng m-PAM với m ∈ {2, 4, 8, 16, 32, 64, 128, 256} như là một hàm của tỉ lệ Eb/N0
. Chúng ta nhận thấy rằng, khi số mức điều chế M tăng, các đường cong BER dịch sang phải, nghĩa là để đạt cùng một mức BER, hệ thống cần giá trị Eb/N0 cao hơn. Nguyên nhân là khi M tăng, khoảng cách Euclid giữa các mức biên độ giảm, làm cho tín hiệu nhạy hơn với nhiễu và dễ bị phân loại sai. Ví dụ, với
BER khoảng 10^(−6), 2-PAM chỉ cần Eb/N0
khoảng 11 [dB], trong khi 256-PAM cần
trên 45 [dB]. Điều này phản ánh sự đánh đổi giữa hiệu suất băng thông và khả năng
203


![ce-lec trang 214](../assets/ce-lec/p0214.webp)


## Trang 215
<a id="p215"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
chống nhiễu: bậc điều chế cao (m lớn) truyền được nhiều bit/ký hiệu hơn, nhưng đòi hỏi kênh truyền sạch với SNR cao để đảm bảo chất lượng. Ngược lại, các hệ điều chế bậc thấp như 2-PAM, 4-PAM có BER tốt hơn ở SNR thấp, nhưng tốc độ dữ liệu thấp hơn.
Hình 10.38: Tỉ lệ lỗi bit của điều chế m-PAM
10.6 Cân bằng giữa hiệu quả sử dụng phổ và xác suất lỗi
Xem xét một kênh băng tần cơ sở với băng thông B [Hz] sử dụng điều chế m-
PAM. Bằng cách tăng số lượng tín hiệu (số mức điều chế) m = 2^k, chúng ta có thể tăng hiệu quả sử dụng phổ, ví dụ với bộ lọc thông thấp lý tưởng ηid = Rb/B =
2k [bps/Hz]. Do đó, hệ thống có thể truyền tốc độ dữ liệu cao hơn. Tuy nhiên, khi tăng số mức điều chế m, xác suất lỗi của hệ thống cũng tăng (độ tin cậy của hệ thống giảm). Với cùng một giá trị xác suất lỗi, tỷ lệ tín hiệu trên nhiễu Eb/N0 cần thiết để đạt được giá trị đó sẽ tăng theo m.
Ví dụ 10.6. Giả sử hệ thống có băng thông B = 4 [kHz] sử dụng bộ lọc thông thấp lý tưởng. Với điều chế 2-PAM, chúng ta có tốc độ truyền dữ liệu
Rb = ηidB = 2 × 4 = 8 [kbps], (10.39)
trong đó ηid = 2 là hiệu quả sử dụng phổ của 2-PAM. Với điều chế 256-PAM
204


![ce-lec trang 215](../assets/ce-lec/p0215.webp)


## Trang 216
<a id="p216"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
(m = 256, k = log2
m = 8), chúng ta có tốc độ truyền dữ liệu
Rb = ηidB = 2 × 8 × 4 = 64 [kbps]. (10.40)
Như vậy tốc độ truyền dữ liệu của điều chế 256-PAM gấp 8 lần điều chế 2-PAM.
Tuy nhiên, khi chúng ta cố định xác suất lỗi bit (ví dụ BER mục tiêu là 10^(−10)), điều chế 256-PAM yêu cầu tỷ lệ Eb/N0 lớn hơn của 2-PAM khoảng 34 [dB].
Trong thiết kế hệ thống, việc lựa chọn số mức điều chế m phải cân nhắc giữa tốc độ dữ liệu (hoặc hiệu suất băng thông) và độ tin cậy truyền dẫn. Trong môi trường kênh truyền có SNR cao và ổn định, việc sử dụng m lớn giúp tối ưu hóa thông lượng dữ liệu. Ngược lại, với kênh truyền nhiễu mạnh hoặc SNR thấp, các mức điều chế thấp sẽ phù hợp hơn để đảm bảo BER ở mức chấp nhận được. Nói cách khác, m-PAM thể hiện một sự đánh đổi cơ bản: tăng hiệu quả phổ đồng nghĩa với giảm khả năng chống nhiễu, và ngược lại.
10.7 Điều chế tuyến tính
Chúng ta đã xem xét m-PAM là một phương pháp điều chế băng tần cơ sở được đặc trưng bởi bộ lọc thông thấp bên phát p(t). Bây giờ, giả sử thay đổi bộ lọc bên phát từ p(t) thành p(t) cos(2πf0t), nghĩa là thêm một bộ dao động điều hòa với tần số f0
. Tuy dạng sóng truyền thay đổi, xác suất lỗi bit (BER) về nguyên tắc sẽ không thay đổi nếu các điều kiện sau được đảm bảo
- Bộ thu biết dạng tín hiệu và thực hiện giải điều chế/phục hồi pha tần số sóng mang. Việc nhân thêm cos(2πf0t) ở bộ phát tương đương với dịch phổ tín hiệu từ băng tần cơ sở (baseband) lên một băng thông dải với tần số f0
(passband
modulation).
- Nếu ở bộ thu thực hiện nhân lại với cos(2πf0t) (hoặc hàm sin cho kênh vuông pha nếu cần) và lọc thông thấp để đưa tín hiệu về băng tần cơ sở, thì dạng sóng sau khi khôi phục giống tín hiệu phát ban đầu, dẫn đến đặc tính xác suất lỗi bit (BER) giữ nguyên.
Lưu ý rằng thay p(t) bằng p(t) cos(2πf0t) chỉ thay đổi vị trí phổ của tín hiệu trong miền tần số, không làm thay đổi biên độ tương đối hay cấu trúc chòm sao của tín hiệu trong miền thời gian sau khi được giải điều chế về băng tần cơ sở. BER trong kênh AWGN chỉ phụ thuộc vào SNR ở đầu ra bộ lọc phối hợp, và quá trình dịch phổ này (nếu giải điều chế đúng) không làm thay đổi SNR. Một số ngoại lệ giá trị
BER có thể thay đổi, ví dụ nếu bộ thu không thực hiện giải điều chế chính xác hoặc kênh có nhiễu/đáp ứng phụ thuộc tần số (fading chọn lọc tần số), việc dịch phổ có thể làm tín hiệu rơi vào vùng bị suy hao hoặc nhiễu mạnh hơn, từ đó BER thay đổi.
205


## Trang 217
<a id="p217"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
Trong hệ thống thực tế, việc điều chế lên f0 yêu cầu đồng bộ tần số và pha; sai lệch trong đồng bộ có thể làm tăng BER.
Khi sử dụng bộ định dạng xung bên phát p′(t) = p(t) cos(2πf0t), chúng ta có dạng sóng truyền s′(t) =
n
a[n]p′(t − nT). Do đó, hàm mật độ phổ công suất của tín hiệu được định nghĩa như sau
G′(f) =
1
4
(G (f − f0) + G (f + f0)) , (10.41)
nghĩa là mật độ phổ công suất của tín hiệu dịch xung quanh tần số f0
. Nói cách
khác, điều chế tuyến tính dịch phổ xung quanh tần số f0
(tần số sóng mang).
Các định dạng điều chế thu được bằng cách áp dụng điều chế tuyến tính cho điều chế m-PAM được gọi là m-ASK (amplitude shift keying - khóa dịch biên độ).
Điều chế thực sự quan trọng là 2-ASK, luôn được gọi là 2-PSK (phase shift keying
- khóa dịch pha). Tuy nhiên, về mặt lý thuyết, chúng ta sẽ tìm hiểu các tính chất cơ bản của m-ASK bao gồm: không gian tín hiệu một chiều giống hệt m-PAM; vec-tơ cơ sở trực chuẩn b1(t) = p′(t) = p(t) cos (2πf0t); Mật độ phổ công suất của tín hiệu tập trung xung quanh tần số f0
, nên m-ASK là điều chế thông dải. Cụ thể Gs(f) được định nghĩa như sau
Gs(f) = x |P (f − f0)|2 + |P (f + f0)|2 , (10.42) với x ∈ R và được xác định cụ thể dựa vào bộ định dạng xung p(t). Với bộ lọc thông thấp lý tưởng, hàm mật độ phổ công suất được minh họa như Hình 10.39. Với bộ f0
R
f0
R
Hình 10.39: Mật độ phổ cống suất của tín hiệu điều chế tuyến tính sử dụng bộ lọc thông thấp lý tưởng
206


![ce-lec trang 217](../assets/ce-lec/p0217.webp)


## Trang 218
<a id="p218"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
lọc thông thấp lý tưởng, băng thông sử dụng cho điều chế m-ASK được định nghĩa
Bid = R
=
Rb
k
,
(10.43)
với chỉ số điều chế k = log2
m. Hiệu quả sử dụng phổ được định nghĩa ηid =
Rb
Bid
= k [bps/Hz].
(10.44)
Điều chế m-PAM và m-ASK đều thuộc nhóm điều chế biên độ đa mức, nhưng khác nhau về miền tần số và đặc tính truyền dẫn. Ở điều chế m-PAM, tín hiệu được điều chế trực tiếp trong miền tần số cơ bản với các mức biên độ phân bố đối xứng quanh giá trị trung bình bằng 0, do đó tận dụng được toàn bộ công suất phát và khoảng cách Euclid giữa các mức lớn hơn với cùng mức năng lượng bit Eb
. Ngược
lại, m-ASK thực hiện điều chế biên độ của sóng mang ở tần số fc
, trong đó các
mức biên độ thường chỉ nhận giá trị dương (unipolar) nên khoảng cách giữa các mức nhỏ hơn, làm tăng độ nhạy với nhiễu. Về phổ tín hiệu, m-PAM tập trung năng lượng ở dải tần thấp quanh 0 [Hz], trong khi m-ASK có phổ tập trung quanh tần số sóng mang, đòi hỏi bộ thu phải có khối giải điều chế đồng bộ để đưa tín hiệu về băng tần cơ bản. Trong thực tế, m-ASK ít được sử dụng vì nhược điểm nổi bật là kém chống chịu nhiễu biên độ và suy hao kênh truyền (fading), đặc biệt trong môi trường truyền vô tuyến, nơi biên độ tín hiệu dao động mạnh gây tăng xác suất lỗi bit (BER). Bên cạnh đó, hiệu quả sử dụng phổ của m-ASK thấp hơn so với m-PAM và càng thua kém hơn so với các sơ đồ điều chế hiện đại như m-QAM (quadrature amplitude modulation), vốn khai thác đồng thời cả biên độ và pha để nâng cao hiệu quả sử dụng phổ mà vẫn duy trì BER thấp ở cùng mức SNR. Chính vì vậy, m-ASK hầu như chỉ xuất hiện trong các hệ thống truyền dẫn đơn giản hoặc yêu cầu đặc thù, còn trong các ứng dụng băng thông cao, nó đã được thay thế bởi các phương pháp điều chế hiệu quả hơn.
10.8 Tổng kết chương
Chương này đã trình bày chi tiết về điều chế biên độ xung (PAM) – một kỹ thuật điều chế tuyến tính đơn giản nhưng đóng vai trò nền tảng trong truyền thông số.
Các nội dung chính bao gồm:
- Khái niệm và cấu trúc tín hiệu PAM, với tín hiệu được tạo thành từ các xung rời rạc có biên độ thay đổi theo chuỗi số liệu đầu vào.
207


## Trang 219
<a id="p219"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
- Biểu diễn tín hiệu PAM trong không gian tín hiệu, sử dụng cơ sở trực chuẩn và hình học Euclid để tính khoảng cách tối thiểu giữa các điểm chòm sao.
- Xác suất lỗi bit (BER) và các yếu tố ảnh hưởng đến BER như khoảng cách tối thiểu giữa các điểm và tỷ lệ Eb/N0
.
- Khái niệm phổ tín hiệu và hiệu quả sử dụng phổ η, giúp đánh giá khả năng truyền dữ liệu trên mỗi đơn vị băng thông.
- Các bộ lọc phát và thu như bộ lọc thông thấp lý tưởng và bộ lọc raised cosine nhằm loại bỏ nhiễu liên ký hiệu (ISI) và tối ưu hóa dạng sóng.
- Mối quan hệ đánh đổi giữa hiệu quả phổ và xác suất lỗi khi tăng số mức điều chế m.
- Điều chế tuyến tính (m-ASK) như một bước mở rộng của PAM trong miền thông dải, và so sánh đặc tính giữa PAM và ASK trong thực tiễn.
Hiểu rõ PAM không chỉ giúp người học nắm vững các nguyên lý cơ bản mà còn tạo nền tảng để tiếp cận các kỹ thuật điều chế phức tạp hơn trong các hệ thống truyền thông hiện đại.
10.9 Bài tập
10.9.1 Bài tập tự luận
Bài tập 10.1. Cho một kênh băng tần cơ sở với băng thông B = 4000 [Hz], hãy tính tốc độ truyền bit lớn nhất Rb chúng ta có thể truyền qua kênh này với không gian 2-PAM trong hai trường hợp:
1. Bộ lọc thông thấp lý tưởng.
2. Bộ lọc RRC filter với α = 0.25.
Bài tập 10.2. Cho một kênh băng tần cơ sở với băng thông B = 4000 [Hz], hãy tính tốc độ truyền bit lớn nhất Rb chúng ta có thể truyền qua kênh này với không gian 256-PAM trong hai trường hợp:
1. Bộ lọc thông thấp.
2. Bộ lọc RRC với hệ số cuốn α = 0.2.
Bài tập 10.3. Vẽ sơ đồ chòm sao tín hiệu (signal constellation) của hệ thống 4-
PAM và 8-PAM. Tính khoảng cách Euclid tối thiểu giữa hai điểm tín hiệu gần nhau nhất khi năng lượng trung bình của một bit Eb = 1.
Bài tập 10.4. Xét hệ thống sử dụng điều chế 2-PAM trên kênh AWGN với Eb/N0 =
8 [dB]. Tính xác suất lỗi bit lý thuyết và giải thích ý nghĩa kết quả.
Bài tập 10.5. Cho không gian tín hiệu PAM một chiều với cơ sở trực chuẩn b1(t) =
1
T
PT (t). Tính năng lượng của từng tín hiệu trong hệ thống 2-PAM và 4-PAM. Hệ
208


## Trang 220
<a id="p220"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
số điều chế k = log2
m.
Bài tập 10.6. Cho bộ định dạng xung sử dụng bộ lọc thông thấp lý tưởng p(t) =
1
√
T
sinc t
T
. Vẽ và mô tả phổ công suất G(f) của tín hiệu 2-PAM và 4-PAM. Xác định băng thông và hiệu quả sử dụng phổ η.
Bài tập 10.7. Một hệ thống truyền sử dụng 8-PAM và bộ lọc RRC với α = 0.3.
Tính băng thông chiếm dụng và hiệu quả sử dụng phổ của hệ thống nếu tốc độ bit
Rb = 48 [kbps].
Bài tập 10.8. Xét hệ thống điều chế tuyến tính sử dụng tín hiệu p(t) cos(2πf0t) với p(t) là bộ lọc thông thấp lý tưởng. Hãy xác định phổ công suất tín hiệu truyền đi.
Giải thích tại sao BER không đổi nếu thực hiện giải điều chế đúng tại phía thu.
Bài tập 10.9. So sánh hiệu quả sử dụng phổ η và độ nhạy với nhiễu của hai hệ thống sử dụng cùng tốc độ bit:
- Hệ thống A: 2-PAM sử dụng bộ lọc thông thấp lý tưởng.
- Hệ thống B: 8-PAM sử dụng bộ lọc RRC với α = 0.5.
Thảo luận ưu nhược điểm của mỗi hệ thống trong thực tế.
10.9.2 Bài tập trắc nghiệm
Câu 10.1. Số chiều của không gian tín hiệu khi sử dụng phương pháp điều chế biên độ xung m-PAM là bao nhiêu?
A. 1
B. 2
C. 3
D. 4
Câu 10.2. Hiện tượng Time jitter là gì?
A. Là sự thay đổi biên độ của tín hiệu theo thời gian.
B. Là sự dao động ngẫu nhiên của thời điểm lấy mẫu hoặc thời điểm chuyển mức của tín hiệu so với vị trí lý tưởng theo thời gian.
C. Là hiện tượng méo pha tuyến tính của hệ thống.
D. Là sự suy giảm công suất tín hiệu khi truyền qua kênh.
Câu 10.3. Điều chế tuyến tính (Linear modulation) là gì?
A. Là kỹ thuật điều chế trong đó tín hiệu phát là tổng tuyến tính của các xung mang dữ liệu, với biên độ hoặc pha thay đổi tỷ lệ tuyến tính theo chuỗi ký hiệu.
B. Là kỹ thuật điều chế trong đó tần số sóng mang thay đổi theo dữ liệu.
209


![ce-lec trang 220](../assets/ce-lec/p0220.webp)


## Trang 221
<a id="p221"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
C. Là kỹ thuật điều chế trong đó biên độ tín hiệu phát luôn không đổi theo thời gian.
D. Là kỹ thuật điều chế chỉ áp dụng cho tín hiệu tương tự.
Câu 10.4. Trong các phương pháp điều chế dưới đây, những phương pháp nào thuộc loại điều chế tuyến tính (Linear modulation)?
A. PAM
B. ASK
C. PSK
D. FSK
Câu 10.5. Điều chế băng tần cơ sở (Baseband modulation) là gì?
A. Là kỹ thuật điều chế trong đó tần số sóng mang được dịch lên dải tần cao để truyền đi.
B. Là kỹ thuật điều chế chỉ thay đổi pha của sóng mang.
C. Là kỹ thuật điều chế trong đó tín hiệu được truyền trực tiếp ở băng tần thấp quanh tần số 0 Hz, không sử dụng sóng mang cao tần.
D. Là kỹ thuật điều chế chỉ áp dụng cho tín hiệu tương tự.
Câu 10.6. Đồ thị mắt (Eye diagram) có thể cho ta thông tin về điều gì?
A. Phương thức điều chế đã được sử dụng.
B. Sự thay đổi thời gian giữa các tín hiệu.
C. Tỷ số tín hiệu trên nhiễu (SNR).
D. Tất cả các đáp án đều đúng.
Câu 10.7. Trong đồ thị mắt (Eye-diagram), mắt mở to có ý nghĩa gì?
A. Biên độ tín hiệu trung bình lớn hơn so với giá trị danh định.
B. Nhiễu liên ký hiệu ISI nhỏ, vùng lấy mẫu rộng và hệ thống ít nhạy với nhiễu.
C. Thời điểm lấy mẫu bị lệch nhiều so với vị trí tối ưu.
D. Nhiễu pha (phase noise) chiếm ưu thế trong hệ thống.
Câu 10.8. Đâu là lý do khiến phương pháp điều chế m-ASK thường ít được sử dụng trên thực tế?
A. Kém chống chịu nhiễu biên độ và suy hao kênh truyền (fading).
B. Băng thông yêu cầu lớn hơn nhiều so với các phương pháp điều chế khác.
C. Không thể thực hiện được trong các hệ thống truyền thông số.
210


## Trang 222
<a id="p222"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
D. Hiệu quả sử dụng phổ thấp hơn so với m-PAM và các sơ đồ điều chế hiện đại như m-QAM.
Câu 10.9. Những đặc trưng cơ bản của đồ thị mắt (eye-diagram) bao gồm những yếu tố nào?
A. Peak distortion, phản ánh mức méo biên độ lớn nhất của tín hiệu.
B. Noise margin, thể hiện khả năng chống nhiễu tại thời điểm lấy mẫu.
C. Distortion of zero crossings, phản ánh sai lệch thời gian và jitter.
D. Độ mở mắt theo phương đứng và phương ngang, liên quan đến ISI và sai lệch thời gian.
Câu 10.10. Xét kênh truyền băng tần cơ sở (baseband channel) có băng thông B, khi sử dụng điều chế 4-PAM và bộ lọc thu/phát là bộ lọc root-raised cosine (RRC) với hệ số roll–off α. Tốc độ truyền bit tối đa Rb và hiệu suất sử dụng phổ η đạt được lần lượt là bao nhiêu?
A. Rb =
2B
1 + α
, η =
2
1 + α
(bit/s/Hz)
B. Rb =
4B
1 + α
, η =
4
1 + α
(bit/s/Hz)
C. Rb = 2B(1 + α), η = 2(1 + α) (bit/s/Hz)
D. Rb =
B
1 + α
, η =
1
1 + α
(bit/s/Hz)
Câu 10.11. (Một đáp án đúng) Trong biểu đồ mắt tại phía thu, độ mở theo phương đứng (vertical opening) của “mắt” phản ánh đặc tính nào của hệ thống?
A. Mức độ nhạy cảm của hệ thống đối với sai số định thời gian (timing jitter).
B. Tốc độ chuyển mức và băng thông của hệ thống.
C. Khả năng chống nhiễu (liên quan trực tiếp đến tỉ số SNR); mắt càng mở rộng thì tín hiệu càng ít bị ảnh hưởng bởi nhiễu.
D. Độ méo dạng tín hiệu tại các điểm qua không (zero crossings).
Câu 10.12. (Một đáp án đúng) Khi tăng số mức điều chế m trong hệ thống m-PAM
(ví dụ từ 2-PAM lên 4-PAM, 8-PAM) trên cùng một kênh băng tần cơ sở, điều gì sẽ xảy ra đối với hiệu quả sử dụng phổ và độ tin cậy (xác suất lỗi) của hệ thống?
A. Hiệu quả sử dụng phổ tăng, và độ tin cậy của hệ thống cũng tăng (xác suất lỗi giảm).
B. Hiệu quả sử dụng phổ giảm, nhưng độ tin cậy của hệ thống tăng.
C. Hiệu quả sử dụng phổ tăng, nhưng độ tin cậy của hệ thống giảm (xác suất lỗi tăng với cùng tỉ số Eb
N0
).
211


**Bảng (nhận dạng tự động):**

| A. | R = b | 2B , 1 + α | 2 η = (bit/s/Hz) 1 + α |
|---|---|---|---|
| B. | R = b | 4B , 1 + α | 4 η = (bit/s/Hz) 1 + α |
| C. | R = b | 2B(1 + | α), η = 2(1 + α) (bit/s/Hz) |
| D. | R = b | B , 1 + α | 1 η = (bit/s/Hz) 1 + α |


## Trang 223
<a id="p223"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
D. Hiệu quả sử dụng phổ giảm, và độ tin cậy của hệ thống không thay đổi.
Câu 10.13. (Một đáp án đúng) Đối với hệ thống điều chế m-PAM sử dụng bộ lọc
Raised Cosine (RRC) với hệ số cuốn (roll–off factor) là α, mỗi ký hiệu mang k bits
(m = 2^k), hiệu suất sử dụng phổ (spectral efficiency) η được tính theo công thức nào sau đây?
A. η = 2k
B. η =
k
1 + α
C. η =
2k
1 + α
D. η =
k
2(1 + α)
Câu 10.14. (Nhiều đáp án đúng) Cho ba tín hiệu PAM sau đây:
s1(t) =
⎧
⎪
⎪
⎪
⎨
⎪
⎪
⎪
⎩
1
2
, 0 ≤ t < 2,
−
1
2
, 2 ≤ t < 4,
0, khác,
s2(t) =
⎧
⎨
⎩
1
2
, 0 ≤ t < 4,
0, khác,
s3(t) =
⎧
⎪
⎪
⎪
⎨
⎪
⎪
⎪
⎩
1
2
, 0 ≤ t ≤ 1 và 2 ≤ t ≤ 3,
−
1
2
, 1 ≤ t ≤ 2 và 3 ≤ t ≤ 4,
0, khác.
Hãy chọn các phát biểu ĐÚNG.
A. Tín hiệu s1
có năng lượng Es1
= 1.
B. Các tín hiệu s1
, s2
, s3
trực giao nhau.
C. Tín hiệu s3
có năng lượng Es3
= 1.
D. Tín hiệu s2
có năng lượng Es2
= 1.
Câu 10.15. (Nhiều đáp án đúng) Cho tín hiệu 4-PAM
M = {−3α, −α, α, 3α}.
Kết luận nào sau đây là ĐÚNG?
A. Nhãn Gray khả thi là 00 ↔ −3α, 01 ↔ −α, 11 ↔ α, 10 ↔ 3α.
B. Xác suất lỗi ký hiệu của hệ thống là Ps(e) =
3
4
erfc
α
√
N0
.
212


![ce-lec trang 223](../assets/ce-lec/p0223.webp)


## Trang 224
<a id="p224"></a>

CHƯƠNG 10. ĐIỀU CHẾ BIÊN ĐỘ XUNG
C. Xác suất lỗi bit của hệ thống với nhãn ở A là Pb(e) ≈
3
8
erfc
α
√
N0
.
D. Nhãn Gray khả thi là 00 ↔ −3α, 10 ↔ −α, 11 ↔ α, 01 ↔ 3α.
213


![ce-lec trang 224](../assets/ce-lec/p0224.webp)


## Trang 225
<a id="p225"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
11.1 Điều chế 2-PSK . . . . . . . . . . . . . . . . . . . . . . . . . . 214
11.2 Điều chế cầu phương (quadrature modulation) . . . . . . . . 224
11.3 Điều chế 4-PSK . . . . . . . . . . . . . . . . . . . . . . . . . . 229
11.4 Điều chế m-PSK . . . . . . . . . . . . . . . . . . . . . . . . . 241
11.5 Tổng kết chương . . . . . . . . . . . . . . . . . . . . . . . . . 249
11.6 Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 250
Trong chương này, chúng ta khảo sát sơ đồ điều chế vòng khóa pha mở rộng – m-PSK (Phase Shift Keying với m pha). Đây là một trong những kỹ thuật điều chế phổ biến trong truyền thông số hiện đại, cho phép tăng hiệu quả sử dụng phổ bằng cách mã hóa nhiều bit trên một ký hiệu thông qua sự thay đổi pha của sóng mang.
Nội dung chương sẽ trình bày nguyên lý hoạt động, cấu trúc hệ thống, phân tích tín hiệu, biểu đồ mắt và đánh giá xác suất lỗi bit của các sơ đồ m-PSK điển hình như
8-PSK và 16-PSK.
11.1 Điều chế 2-PSK
Điều chế 2-PSK (hay còn gọi là binary-phase shift keying), là một loại điều chế sóng mang dựa trên sự thay đổi pha của tín hiệu để truyền thông tin. Cụ thể với điều chế 2-PSK, pha của sóng mang có thể chuyển đổi giữa hai giá trị 0 và π tương ứng với các bit 0 và 1. Các đặc điểm của điều chế 2-PSK bao gồm
- Chùm tín hiệu một chiều và đối cực: chùm tín hiệu được biểu diễn trên chòm sao điều chế chỉ có hai điểm, nằm trên trục số thực của không gian Euclid, tương tự như 2-PAM.
- Bộ lọc phía phát: sử dụng p(t) cos(2πf0t), trong đó p(t) là dạng sóng cơ bản
(pulse shape) còn cos(2πf0t) là sóng mang có tần số f0
.
- Biên độ, tần số, và pha: các tín hiệu trong điều chế 2-PSK có cùng biên độ và tần số, chỉ khác nhau về pha. Hai pha lệch nhau một góc π.
- Thông tin pha: Thông tin tín hiệu được mã hóa thông qua pha của sóng mang.
Cụ thể, một pha đại diện cho bit 0 và pha còn lại đại diện cho bit 1.
Để xây dựng chùm tín hiệu cho điều chế 2-PSK, chúng ta bắt đầu với chùm tín hiệu
2-ASK như sau
M = {s1(t) = +αp(t) cos(2πf0t), s2(t) = −αp(t) cos(2πf0t)}. (11.1)
214


## Trang 226
<a id="p226"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Đặc điểm của s1(t) và s2(t) trong điều chế 2-ASK cho thấy đây là các tín hiệu cùng pha, cùng tần số, nhưng biên độ đối nhau. Bên cạnh đó, thông tin dữ liệu được liên kết với biên độ tín hiệu. Từ (11.1), chúng ta biến đổi lại chùm tín hiệu như sau
M = {s1(t) = +αp(t) cos(2πf0t), s2(t) = +αp(t) cos(2πf0t − π)}. (11.2)
Lưu ý rằng hai chùm tín hiệu trong (11.1) và (11.2) là tương đương về mặt toán học. Tuy nhiên chùm tín hiệu trong (11.2) mô tả điều chế khóa dịch pha hai mức
(m = 2). Cụ thể, hai tín hiệu s1(t) và s2(t) có cùng biên độ và tần số nhưng pha lệch nhau một góc π. Với điều chế 2-PSK, thông tin liên kết với pha sóng mang.
Để biểu diễn tín hiệu dưới dạng véc-tơ rời rạc, chúng ta sử dụng véc-tơ cơ sở trực chuẩn b1(t) = p(t) cos(2πf0t) trong không gian Euclid một chiều (d = 1).
Tín hiệu s1(t) = +αp(t) cos(2πf0t) tương ứng với s1 = +α. Bên cạnh đó, tín hiệu s2(t) = −αp(t) cos(2πf0t) tương ứng với s2 = −α. Do đó, chùm tín hiệu rời rạc được định nghĩa như sau
M = {s1 = +α; s2 = −α}. (11.3)
Trong không gian Euclid một chiều, các vector s1 và s2 sẽ nằm trên trục số thực như minh họa trong Hình 11.1. Đồ thị của chùm tín hiệu rời rạc là hai điểm nằm
Hình 11.1: Chùm tín hiệu 2-PSK biểu diễn trong không gian Euclid đối xứng qua gốc tọa độ. Điểm s1 nằm ở vị trí +α trên trục số thực, trong khi điểm s2 nằm ở vị trí −α trên trục số thực. Trong không gian tín hiệu 2-PSK, các tín hiệu có thể được biểu diễn dưới dạng véc-tơ trong không gian Euclid một chiều với các điểm biểu diễn thông tin qua pha của sóng mang. Điều này giúp đơn giản hóa việc phân tích và xử lý tín hiệu trong hệ thống truyền thông số. Để thực hiện thu phát sử dụng điều chế 2-PSK, hệ thống cần thực hiện gán nhãn tín hiệu để chuyển đổi dòng bit sang dạng tín hiệu điều chế. Quá trình ánh xạ song ánh giữa dòng bit và véc-tơ tín hiệu như sau. Giả sử chúng ta có ánh xạ song ánh e giữa không gian Hamming
H1
và tập véc-tơ tín hiệu rời rạc như sau
e : H1 ↔ M
v1 = (1) ↔ s1
v2 = (0) ↔ s2,
(11.4)
215


![ce-lec trang 226](../assets/ce-lec/p0226.webp)


## Trang 227
<a id="p227"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
với các giá trị s1 = +α và s2 = −α. Quá trình mã hóa thực hiện ánh xạ chuỗi bit thành ký hiệu tương ứng. Ví dụ chuỗi bit 1, phía phát sử dụng ánh xạ: e(1) = s1
,
chúng ta có ký hiệu truyền đi s1 = +α. Đến bây giờ, các thông số hệ thống điều chế 2-PSK được xác định: số mức điều chế m = 2 ứng với hai ký hiệu và k =
log2
m = 1 bit trên mỗi ký hiệu; Tốc độ truyền ký hiệu R bằng tốc độ bit Rb
, tức
là R = Rb/k = Rb
; và chu kỳ tín hiệu T = kTb = Tb
. Do đó, dạng sóng truyền thể
hiện tín hiệu được biểu diễn theo thời gian như sau s(t) =
+∞
n=−∞
s(n)
=
+∞
n=−∞
a[n]p1(t − nT),
(11.5)
trong đó a[n] ∈ {+α, −α} là biên độ của tín hiệu điều chế đại diện cho các bit dữ liệu thứ n và p1(t) = p(t) cos(2πf0t) là véc-tơ tạo dạng sóng truyền ở bên phát.
Ví dụ 11.1. Xem xét dạng sóng truyền sử dụng điều chế 2-PSK như trong Hình 11.2 với bộ lọc định dạng xung bên phát được định nghĩa như sau p1(t) =
1
√
T
PT (t) cos(2πf0t), (11.6)
với PT (t) là hàm xung vuông độ rộng thời gian T và tần số sóng mang f0 = 2Rb
.
Dạng sóng truyền được định nghĩa như sau s(t) =
+∞
n=−∞
a[n]
1
√
T
PT (t) cos(2πf0(t − nT)) (11.7)
Bây giờ, chúng ta sẽ xem xét băng thông và hiệu suất phổ của hệ thống 2-PSK trong hai trường hợp: sử dụng bộ lọc thông thấp lý tưởng và bộ lọc RRC với hệ số cuốn α. Đối với trường hợp bộ lọc thông thấp lý tưởng, Hình 11.3 minh họa băng thông và hiệu suất phổ. Trong trường hợp này, hàm truyền p(t) là bộ lọc thông thấp lý tưởng, và băng thông tổng được xác định bởi tốc độ bit Rb
.
216


![ce-lec trang 227](../assets/ce-lec/p0227.webp)


## Trang 228
<a id="p228"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
1.2
1.0
0.8
0.6
0,4
0.2
0.0
-0.2
-0.4
-0.6
-0.8
-1.0
-1.2
0 1 2 3 4 5 6 7 8
1 1 0 1 0 0 1
t/T
Hình 11.2: Dạng sóng truyền 2-PSK
R R
- f0 f0
Hình 11.3: Băng thông và hiệu suất phổ của 2-PSK
Băng thông sử dụng trong trường hợp bộ lọc thông thấp lý tưởng được xác định như sau
Bid = R = Rb, (11.8)
với R là tốc độ ký hiệu và Rb
là tốc độ bit. Trong trường hợp lý tưởng này, băng thông sử dụng bằng tốc độ bit truyền dữ liệu Rb
. Do đó, hiệu quả sử dụng phổ
(trường hợp lý tưởng) được tính như sau ηid =
Rb
Bid
= 1 [bps/Hz]. (11.9)
Điều này có nghĩa là với mỗi đơn vị tần số trong băng thông, chúng ta có thể truyền một bit dữ liệu mỗi giây. Bây giờ chúng ta tìm hiểu trường hợp sử dụng bộ lọc RRC với hệ số cuốn α như minh họa Hình 11.4. Vì hàm truyền p(t) là bộ lọc RRC, và
217


![ce-lec trang 228](../assets/ce-lec/p0228.webp)


## Trang 229
<a id="p229"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
R(1+α) R(1+α)
- f0 f0
Hình 11.4: Băng thông và hiệu suất phổ của 2-PSK băng thông tổng phụ thuộc vào α. Cụ thể, băng thông tín hiệu ứng với bộ lọc RRC được định nghĩa
B = R(1 + α)
= Rb(1 + α).
(11.10)
Hệ số cuốn α của bộ lọc RRC này quyết định mức độ mở rộng của băng thông so với trường hợp lý tưởng. Khi α = 0, băng thông tín hiệu bằng với trường hợp sử dụng bộ lọc thông thấp lý tưởng. Tuy nhiên, khi α tăng, băng thông tổng cũng tăng theo, thể hiện hiệu quả sử dụng tần số bị giảm xuống. Hiệu quả sử dụng phổ ứng với trường hợp sử dụng bộ lọc RRC như sau η =
Rb
B
=
1
1 + α
[bps/Hz].
(11.11)
Điều này có nghĩa là hiệu quả sử dụng phổ giảm khi α tăng.
Bộ điều chế 2-PSK: Dạng sóng truyền của hệ thống điều chế 2-PSK có thể được biểu diễn bởi (11.5), trong đó hàm p1(t) là véc-tơ cơ sở trực chuẩn được định nghĩa b1(t) = p(t) cos(2πf0t). Dạng sóng truyền của tín 2-PSK có thể được viết lại một cách chi tiết hơn như sau s(t) =
∞
n=−∞
a[n]p(t − nT) cos(2πf0(t − nT)). (11.12)
Để đơn giản hóa việc phân tích tín hiệu, chúng ta chọn tần số sóng mang f0 là bội số của R = 1/T, trong đó T là chu kỳ bit. Giả thiết này giúp làm cho hàm cos dễ
218


![ce-lec trang 229](../assets/ce-lec/p0229.webp)


## Trang 230
<a id="p230"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
xử lý hơn về mặt toán học, cos(2πf0(t − nT)) = cos(2πf0t − 2πf0nT) = cos(2πf0t).
Điều này xảy ra vì cos là hàm tuần hoàn và 2πf0nT sẽ là một số nguyên lần của 2π, làm cho cos(2πf0nT) có giá trị bằng một. Do đó, biểu thức của dạng sóng truyền s(t) được đơn giản hóa thành s(t) =
∞
n=−∞
a[n]p(t − nT) cos(2πf0t). (11.13)
Hình 11.5 minh họa của sơ đồ điều chế 2-PSK từ chuỗi bit nhị phân đến dạng sóng truyền với bộ dao động cos(2πf0t).
Hình 11.5: Bộ điều chế 2-PSK
Ở phía phát trên Hình 11.5, dãy bit uT [n] ∈ {0, 1}, trước hết được ánh xạ sang tập giá trị đối xứng a[n] ∈ {+A, −A} theo quy tắc a[n] = A(2uT [n] − 1), (11.14) ở đây A là biên độ của xung. Chú ý A có thể được chọn sao công suất trung bình là
Eb/T, nghĩa là A = 2Eb/T. Dãy ký hiệu này đi qua khối tạo xung/pulse-shaping p(t) (ví dụ như xung chữ nhật, raised-cosine hoặc root-raised-cosine thỏa chuẩn
Nyquist nhằm hạn chế băng thông và triệt tiêu nhiễu liên ký hiệu). Tín hiệu băng gốc nhận được ˜ s(t) = ∞ n=−∞ a[n]p(t − nT), trong đó T là chu kỳ ký hiệu (với
2-PSK, tốc độ ký hiệu bằng tốc độ bit). Khối nhân (mixer) ghép ˜ s(t) lên sóng mang điều hòa từ bộ dao động cos(2πf0t) để tạo tín hiệu băng tần thông dải như (11.13).
Dạng sóng truyền s(t) có biên độ không đổi, chỉ đổi dấu theo a[n]. Điều này nghĩa là pha tức thời của sóng mang tại mỗi khoảng thời gian [nT, (n + 1)T) nhận các giá trị {0, π} ứng với a[n]{+A, −A}. Như vậy, a[n] = A thì pha sóng mang giữ nguyên, còn a[n] = −A thì pha sóng mang xoay đi một góc 180◦, thể hiện nguyên lý của điều chế 2-PSK. Cuối cùng, tín hiệu ra đi qua bộ lọc để giới hạn băng thông và loại bỏ các thành phần không mong muốn. Kỹ thuật này có ưu điểm là cấu trúc máy
219


![ce-lec trang 230](../assets/ce-lec/p0230.webp)


## Trang 231
<a id="p231"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
phát - thu đơn giản, hiệu suất năng lượng cao và chống nhiễu tốt hơn so với điều chế biên độ, nhưng tốc độ bit bị giới hạn bởi băng thông kênh và hiệu suất sử dụng băng thông chưa tối ưu so với các kỹ thuật m-PSK bậc cao hơn (m ≥ 4).
Bộ giải điều chế 2-PSK: Trước tiên, chúng ta xem xét chu kỳ đầu tiên của tín hiệu [0, T). Với tín hiệu nhận được ρ(t), ký hiệu ở miền rời rạc đạt được bằng cách chiếu nó lên véc-tơ cơ sở trực chuẩn b1(t) = p(t) cos(2πf0t). Do đó, chúng ta cần tính phép chiếu sau ρ(0) =
∞
−∞
ρ(t)b1(t)dt
=
∞
−∞
ρ(t)p(t) cos(2πf0t)dt.
(11.15)
Như đã xem xét ở các chương trước, phép chiếu này có thể được tính bằng cách sử dụng một bộ lọc phối hợp. Nghĩa là chúng ta sẽ tính tích chập của tín hiệu nhận được ρ(t) với đáp ứng xung của bộ lọc được định nghĩa như sau q(t) = b1(T − t)
= p(T − t) cos(2πf0(T − t)).
(11.16)
Từ đó, chúng ta thu được tín hiệu y(t) sau bộ lọc phối hợp như sau y(t) = ∞
−∞
ρ(τ)p(T−
t + τ)cos(2πf0(T − t + τ))dτ, và lấy mẫu tại thời điểm t = T và thu được ρ(0) =
y(t = T). Một phương pháp khác, chúng ta có thể làm như sau: Tín hiệu nhận được ρ(t) nhân với cos(2πf0t), từ đó chúng ta thu được ρ′
(t) = ρ(t) cos(2πf0t). Tiếp
theo, chúng ta sử dụng một bộ lọc phối hợp có đáp ứng xung được định nghĩa q′
(t) = p(T − t) và thu được y(t) như sau y(t) =
∞
−∞
ρ′
(τ)q′
(t − τ)dτ
=
∞
−∞
ρ(τ) cos(2πf0τ)p(T − t + τ)dτ.
(11.17)
Bằng cách lấy mẫu tín hiệu đầu ra của bộ lọc phối hợp, chúng ta thu được kết quả ở miền rời rạc như sau ρ(0) = y(t = T)
=
∞
−∞
ρ(τ) cos(2πf0τ)p(τ)dτ
= ρ[0].
(11.18)
220


![ce-lec trang 231](../assets/ce-lec/p0231.webp)


## Trang 232
<a id="p232"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Tổng kết lại, chúng ta có sơ đồ sử dụng bộ lọc phối hợp trong hệ thống giải điều chế 2-PSK như Hình 11.6. Bộ lọc có nhiệm vụ tối đa hóa tỷ số tín hiệu trên nhiễu
(SNR) và khôi phục chính xác dữ liệu từ tín hiệu thu bị nhiễu. Với cấu trúc này, bộ lọc phối hợp trong giải điều chế 2-PSK cho phép thu tối ưu trong môi trường nhiễu trắng Gaussian, đảm bảo độ tin cậy cao cho hệ thống thông tin số.
Hình 11.6: Bộ lọc phối hợp trong sơ đồ giải điều chế 2-PSK
Tuy nhiên trong thực tế, ta cần phải đồng bộ pha của bộ dao động tạo sóng mang cos(2πf0t) kết hợp với thời gian (để lấy mẫu tại thời điểm T). Do vậy, chúng ta có bộ thu hoàn chỉnh để giải điều chế 2-PSK như Hình 11.7. Bộ thu giải điều chế
Đồng bộ
sóng mang
Đồng bộ
ký hiệu
Tiêu
chuẩn
ML
Hình 11.7: Bộ thu hoàn chỉnh để giải điều chế 2-PSK và khôi phục dữ liệu truyền
2-PSK sử dụng bộ lọc phối hợp được thiết kế nhằm khôi phục chính xác dãy bit gốc từ tín hiệu nhận bị ảnh hưởng bởi kênh truyền và nhiễu. Tín hiệu thu r(t) trước tiên đi qua bộ lọc đầu vào nhằm giới hạn băng thông và giảm nhiễu ngoài dải, sau đó được đưa đến khối đồng bộ sóng mang (carrier synchronization) để tạo ra tín hiệu tham chiếu cos(2πf0t) có tần số và pha đồng bộ với sóng mang phát.
221


![ce-lec trang 232](../assets/ce-lec/p0232.webp)


## Trang 233
<a id="p233"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Tín hiệu này được nhân với r(t) tại bộ nhân tách sóng (mixer) để hạ tần tín hiệu về băng gốc, loại bỏ phần tần số cao nhờ bộ lọc thông thấp và nhận được tín hiệu băng gốc chứa thông tin ký hiệu a[n]p(t − nT). Tiếp theo, tín hiệu băng gốc được đưa qua bộ lọc phối hợp có đáp ứng xung p(T − t), được thiết kế sao cho tối đa hóa tỷ số tín hiệu trên nhiễu (SNR) tại thời điểm lấy mẫu trong môi trường nhiễu
Gaussian. Đầu ra bộ lọc phối hợp y(t) được xử lý bởi khối đồng bộ ký hiệu (symbol synchronization) để xác định chính xác các thời điểm t0 + nT mà tại đó giá trị của xung là cực đại và ảnh hưởng nhiễu liên ký hiệu là nhỏ nhất. Các mẫu thu được tại những thời điểm này tạo thành dãy ρ[n], được đưa vào khối quyết định theo tiêu chí ML. Trong kênh AWGN, tiêu chí ML tương ứng với ngưỡng quyết định tại giá trị 0 nếu ρ[n] > 0 thì quyết định a[n] = +A ứng với bit 1, ngược lại nếu ρ[n] < 0 thì quyết định a[n] = −A ứng với bit 0. Cuối cùng, khối ánh xạ ngược (demapper) chuyển các giá trị ký hiệu a[n] thành dãy bit dữ liệu uR
. Cấu trúc này, nhờ kết hợp
lọc phối hợp, đồng bộ sóng mang và đồng bộ ký hiệu, đảm bảo tối ưu hiệu suất khôi phục tín hiệu và xác suất lỗi bit thấp trong điều kiện nhiễu Gaussian trắng.
Về mặt toán học, đưa tín hiệu từ băng thông dải về băng tần cơ sở trong giải điều chế 2-PSK được giải thích như sau. Xuất phát từ tín hiệu tại băng tần cơ sở v(t) =
∞
n=−∞
a[n]p(t − nT), (11.19)
trong đó v(t) là tín hiệu băng gốc, a[n] là các bit dữ liệu (thường là giá trị nhị phân 0 hoặc 1 trong trường hợp 2-PSK) sẽ được truyền. Với điều chế 2-PSK, các bit truyền đi này thường được ánh xạ thành các giá trị pha từ đó đảo dấu của biên độ, ví dụ như +A và -A; p(t) là hàm tạo xung, xác định hình dạng của tín hiệu cho mỗi bit.
Một lựa chọn phổ biến là xung chữ nhật với thời gian T sử dụng để truyền 1 bit.
Với tín hiệu truyền đi, phép nhân với hàm cos dịch chuyển phổ xung quanh tần số f0 và −f0
, được mô tả qua phương trình sau
s(t) = v(t) cos(2πf0t)
= v(t)
exp(j2πf0t) + exp(−j2πf0t)
2
.
(11.20)
Sử dụng biến đổi Fourier cho (11.20), chúng ta thu được phổ trong miền tần số
S(f) =
1
2
(V (f − f0) + V (f + f0)), (11.21)
với S(f) và V (f) là phổ của s(t) và v(t) đạt được thông qua biến đổi Fourier. Tại
222


![ce-lec trang 233](../assets/ce-lec/p0233.webp)


## Trang 234
<a id="p234"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
phía thu, khi đi qua bộ giải điều tín hiệu, phép nhân với hàm cos tạo ra kết quả s(t) cos (2πf0t) = v(t) cos2 (2πf0t)
= v(t)
1 + cos (2π (2f0) t)
2
.
(11.22)
Ở phía thu, tín hiệu đã điều chế s(t) được nhân với một hàm cosine để dịch phổ của tín hiệu về lại dải tần gốc:
s(t) cos(2πf0t) =
v(t)
2
+
v(t) cos(4πf0t)
2
. (11.23)
Tín hiệu s(t) cos(2πf0t) sau đó đi vào bộ lọc phối hợp q(t) = p(T − t). Đây là một bộ lọc thông thấp: các thành phần tần số cao xung quanh 2f0 bị loại bỏ. Chỉ có thành phần dải cơ sở v(t) =
n
a[n]p(t − nT) được giữ lại. Đầu ra của bộ lọc phối hợp sau đó bằng a[n] khi lấy mẫu tại t0 + nT.
Lưu ý dạng sóng truyền của 2-PSK biểu diễn ở (11.13) là thuộc trường số thực.
Sử dụng kết quả trong (11.20), s(t) có thể được diễn đạt như sau s(t) = Re{˙
s(t)}
= Re
∞
n=−∞
a[n]p(t − nT) exp(j2πf0t) ,
(11.24)
trong đó ˙
s(t) được gọi là tín hiệu phân tích liên kết với s(t) và Re{·} là phép lấy phần thực của một số phức. Tại bộ thu, chúng ta có thể quan sát biểu đồ mắt của tín hiệu giải điều chế 2-PSK sử dụng bộ lọc RRC với hệ số cuốn α = 0.5 như trong
Hình 11.8. Biểu đồ mắt của tín hiệu 2-PSK sau lọc RRC với hệ số cuốn α = 0.5 cho
Hình 11.8: Biểu đồ mắt của điều chế 2-PSK sử dụng bộ lọc RRC với hệ số cuốn α = 0.5
223


![ce-lec trang 234](../assets/ce-lec/p0234.webp)


## Trang 235
<a id="p235"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
thấy độ mở mắt lớn tại giữa mỗi chu kỳ ký hiệu, đảm bảo vùng lấy mẫu an toàn và xác suất lỗi bit thấp. Các mức tín hiệu chuẩn hóa ±1 được phân tách rõ ràng, trong khi sườn xung tương đối thoải phản ánh sự cân bằng giữa băng thông và khả năng chống nhiễu. Do đặc tính Nyquist của lọc RRC, nhiễu liên ký hiệu gần như bị triệt tại thời điểm lấy mẫu, đảm bảo tín hiệu thu tối ưu trong môi trường AWGN. Về xác suất lỗi bit (BER), như chúng ta đã phân tích, 2-PSK và 2-ASK là tương đồng, nghĩa là
Prb(e) =
1
2
erfc
Eb
N0
. (11.25)
Do đó 2-ASK và 2−PSK là hai tên gọi khác nhau của một loại điều chế.
11.2 Điều chế cầu phương (quadrature modulation)
Điều chế cầu phương là kỹ thuật điều chế trong đó tín hiệu được biểu diễn bằng hai thành phần trực giao về pha, gồm thành phần đồng pha (in-phase, I) và thành phần vuông pha (quadrature, Q). Xét trên một biểu đồ chòm sao điều chế hai chiều d = 2 bao gồm hai véc-tơ cơ sở được biểu diễn dưới các hàm số điều hòa sin và cos như sau b1(t) = p(t) cos(2πf0t), b2(t) = p(t) sin(2πf0t).
(11.26)
Khi chiếu tín hiệu lên các véc-tơ cơ sở, mỗi điểm tương ứng gồm hai thành phần thực biểu diễn một tín hiệu trong không gian tín hiệu S. Về mặt toán học, điểm si = (αi, βi) tương ứng với biểu diễn của tín hiệu si(t) = αib1(t) + βib2(t), (11.27) trong không gian tín hiệu S; chúng ta có mối quan hệ giữa dạng liên tục và rời rạc của tín hiệu si(t) ↔ si
. Do đó, chúng ta có thể coi chùm tín hiệu rời rạc M là một tập các điểm tín hiệu trên chòm sao điều chế M = {s1, s2, . . . , sm}. Với đầu vào bộ phát là tín hiệu số gồm các véc-tơ nhị phân vT [n], trong đó mỗi phần tử có độ dài tín hiệu là T, ta thực hiện ánh xạ vT [n] tới véc-tơ sT [n] = (α[n], β[n]) ∈ M tương ứng. Kết quả, chúng ta thu được dạng sóng truyền s(t) cho chuỗi dữ liệu đầu vào như sau s(t) =
∞
n=−∞
α[n]b1(t − nT) +
∞
n=−∞
β[n]b2(t − nT)
= a(t) + b(t),
(11.28)
224


![ce-lec trang 235](../assets/ce-lec/p0235.webp)


## Trang 236
<a id="p236"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
với a(t) = ∞
n=−∞
α[n]b1(t − nT) và b(t) = ∞
n=−∞
β[n]b2(t − nT). Do đó, chúng
ta có thể xác định mật độ phổ công suất Gs(f) của tín hiệu điều chế s(t) thông qua tổng mật độ phổ công suất Ga(f), Gb(f) của tín hiệu a(t) và b(t). Bởi vì, a(t) =
n
α[n]b1(t − nT), hàm mật độ phổ công suất của a(t) biểu diễn như sau
Ga(f) = Sα(f)
|B1(f)|2
T
, (11.29)
với B1(f) là biến đổi Fourier của tín hiệu b1(t). Chúng ta có thể giả thiết rằng chuỗi α[n] có các tính chất sau: đây là chuỗi các biến ngẫu nhiên có tính chất dừng; các biến ngẫu nhiên α[n] độc lập thống kê; và có giá trị trung bình µα = 0 và phương sai σ^2 a
. Khi đó, phổ Sα(f) = σ^2
α
và hàm mật độ phổ công suất Ga(f) được tính
Ga(f) =
σ^2
α
T
|B1(f)|2. (11.30)
Tiếp theo, chúng ta thực hiện tính phổ tín hiệu B1(f) bằng cách sử dụng biến đổi b1(t) = p(t) cos(2πf0t)
=
p(t)
2
(exp(j2πf0t) + exp(−j2πf0t)) .
(11.31)
Do đó, chúng ta có biến đổi Fourier của b1(t) như sau
B1(f) = F
p(t)
2
(exp(j2πf0t) + exp(−j2πf0t))
=
1
2
(P(f − f0) + P(f + f0)) ,
(11.32)
trong đó P(f) là biến đổi Fourier của bộ lọc thông thấp lý tưởng p(t). Sử dụng
(11.32), chúng ta đạt được công suất phổ theo tần số được biểu diễn như sau
|B1(f)|2 =
1
4
|P(f − f0)|2 + |P(f + f0)|2 + 2 Re (P(f − f0)P∗(f + f0)) ,
(11.33)
với P∗(f) là liên hợp phức của P(f). Chúng ta tiếp tục có thể giả thiết rằng f0 hoặc p(t) được chọn sao cho Re{P(f − f0)P∗(f + f0)} = 0, ∀f. Khi đó, mật độ phổ công suất của tín hiệu a(t) được biểu diễn
Ga(f) =
σ^2
α
T
|B1(f)|2
=
σ^2
α
4T
=x∈R
|P(f − f0)|2 + |P(f + f0)|2
(11.34)
225


![ce-lec trang 236](../assets/ce-lec/p0236.webp)


## Trang 237
<a id="p237"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Do đó, nếu a(t) =
n
α[n]b1(t − nT) =
n
α[n]p(t − nT) cos(2πf0t), hàm mật
độ phổ công suất Ga(f) có thể viết lại như sau
Ga(f) = x |P(f − f0)|2 + |P(f + f0)|2 , x ∈ R. (11.35)
Tương tự, ta có thể tính được mật độ phổ công suất Gb(f) của tín hiệu b(t) được biểu diễn
Gb(t) =
σ^2
β
T
|B2(f)|2 , (11.36)
với B2(f) là phổ của b2(t). Thực hiện biến đổi Fourier tín hiệu b2(t) = p(t) sin(2πf0t) =
p(t)(exp(j2πf0t) − exp(−j2πf0t))/2, chúng ta đạt được
B2(f) =
1
2
(P(f − f0) − P(f + f0)) . (11.37)
Do đó, hàm mật độ phổ công suất của tín hiệu b(t) được định nghĩa như sau
Gb(f) =
σ^2
β
4T
y∈R
|P(f − f0)|2 + |P(f + f0)|2 . (11.38)
Vậy, nếu b(t) =
n
β[n]b2(t − nT) =
n
β[n]p(t − nT) sin(2πf0t), chúng ta có
được mật độ phổ công suất của tín hiệu
Gb(f) = y |P(f − f0)|2 + |P(f + f0)|2 , y ∈ R. (11.39)
Với s(t) = a(t) + b(t), có thể chứng minh được rằng mật độ phổ công suất của tín hiệu s(t) như sau
Gs(f) = Ga(f) + Gb(f), (11.40)
với Gs(f) = z |P(f − f0)|2 + |P(f + f0)|2 , z ∈ R. Do đó hàm mật độ phổ công suất Ga
, Gb
và Gs
đều có chung hình dáng trên miền tần số như minh họa Hình
11.9. Bên cạnh đó, hàm mật độ phổ công suất của tín hiệu s(t) chỉ phụ thuộc vào giá trị của |P(f)|2.
Thành phần I/Q: Bây giờ chúng ta biểu diễn tín hiệu điều chế thông qua hai
226


![ce-lec trang 237](../assets/ce-lec/p0237.webp)


## Trang 238
<a id="p238"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Hình 11.9: Hình dạng chung của các mật độ phổ công suất Ga
(f), Gb
(f), Gs
(f)
thành phần trực giao về pha. Chúng ta phân tích dạng sóng truyền như sau s(t) = a(t) + b(t)
=
n
α[n]b1(t − nT) +
n
β[n]b2(t − nT)
=
n
α[n]p(t − nT)
i(t)
cos(2πf0t) +
n
β[n]p(t − nT)
q(t)
sin(2πf0t)
= [i(t)] cos(2πf0t) + [q(t)] sin(2πf0t),
(11.41)
với i(t) =
n
α[n]p(t − nT) là thành phần I (cùng pha) và q(t) =
n
β[n]p(t − nT)
ứng với thành phần Q (vuông pha). Do hai hàm điều hòa cos và sin trực giao, chúng ta xây dựng đường bao phức (complex envelope) từ i(t) và q(t) như sau
˜
s(t) = i(t) − jq(t), (11.42)
với j^2 = −1 là số phức đơn vị. Chúng ta xây dựng ˜ s(t) theo dạng sóng truyền như trong Bổ đề 11.1.
Bổ đề 11.1. Trong miền rời rạc, nếu hệ số phức (complex symbol) biểu diễn γ[n] =
α[n] − jβ[n], sau đó đường bao phức có thể được biểu diễn dưới dạng
˜
s(t) =
∞
n=−∞
γ[n]p(t − nT). (11.43)
227


![ce-lec trang 238](../assets/ce-lec/p0238.webp)


## Trang 239
<a id="p239"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Chứng minh. Sử dụng công thức đường bao phức trong (11.42), chúng ta có
˜
s(t) (a)
=
n
α[n]p(t − nT) − j
n
β[n]p(t − nT)
(b)
=
n
(α[n] − jβ[n])
γ[n]
p(t − nT),
(11.44)
với (a) đạt được do định nghịa của i(t) và q(t); (b) đạt được do tính chất kết hợp. Sử dụng định nghĩa của γ[n], chúng ta có kết quả như trong bổ đề.
Từ kết quả trong Bổ đề 11.1, chùm tín hiệu rởi rạc có thể được biểu diễn bằng một tập các số phức như sau M = {γi = αi − jβi}m i=1
. Bây giờ chúng ta xây dựng
mối quan hệ giữa dạng sóng truyền s(t) và đường bao phức ˜ s(t) như trong Định lý 11.1.
Định lý 11.1. Nếu ˙
s(t) = ˜
s(t) exp(j2πf0t) =
n
γ[n]p(t − nT) exp(j2πf0t), thì
dạng sóng truyền s(t) chính là phần thực của tín hiệu phức hợp ˙ s(t) như sau s(t) = Re{˙
s(t)}
= Re {˜
s(t) exp(j2πf0t)}
(11.45)
Chứng minh. Sử dụng định nghĩa của ˙
s(t) trong định lý và đường bao phức ˜
s(t)
trong bổ đề, chúng ta có
Re{˙
s(t)} = Re {˜
s(t) exp(j2πf0t)}
=Re
∞
n=−∞
γ[n]p(t − nT) exp(j2πf0t)
(a)
=Re
∞
n=−∞
(α[n] − jβ[n]) p(t − nT) exp(j2πf0t)
(b)
=Re
∞
n=−∞
(α[n] − jβ[n]) p(t − nT) cos (2πf0t)
+
∞
n=−∞
(α[n] − jβ[n]) p(t − nT)j sin (2πf0t)
=
∞
n=−∞
α[n]p(t − nT) cos (2πf0t) +
∞
n=−∞
β[n]p(t − nT) sin (2πf0t)
=s(t),
(11.46)
với (a) đạt được sử dụng định nghĩa γ[n]; và (b) sử dụng công thức Euler. Do đó, chũng ta có kết quả như trong định lý.
228


![ce-lec trang 239](../assets/ce-lec/p0239.webp)


## Trang 240
<a id="p240"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Nhờ đặc tính trực giao, phương pháp điều chế cầu phương cho phép truyền đồng thời hai luồng dữ liệu độc lập trên cùng một dải tần, từ đó nâng cao hiệu quả sử dụng băng thông và tăng gấp đôi lượng thông tin truyền so với điều chế chỉ sử dụng một sóng mang đơn pha. Việc tách hai thành phần I và Q tại máy thu được thực hiện dễ dàng thông qua nhân với sóng mang cos và sin, kết hợp với lọc thông thấp, cho phép xử lý song song và giảm nhiễu xuyên kênh. Hơn nữa, dữ liệu I/Q có thể xử lý trực tiếp trong miền số, hỗ trợ hiệu chỉnh méo, cân bằng kênh và bù dịch pha, giúp điều chế cầu phương phù hợp với các hệ thống vô tuyến định nghĩa bằng phần mềm. Nhờ tính linh hoạt này, điều chế cầu phương cũng dễ dàng tích hợp với các công nghệ tiên tiến.
11.3 Điều chế 4-PSK
Điều chế 4-PSK có những tính chất sau đây: điều chế thông dải, không gian tín hiệu hai chiều với các tín hiệu cơ sở p(t) cos(2πf0t) và p(t) sin(2πf0t), chùm tín hiệu bao gồm bốn tín hiệu cách đều nhau trên một vòng tròn (do cùng biên độ, chỉ sai khác nhau về pha), và thông tin dữ liệu biểu diễn bằng pha của các tín hiệu chuẩn.
Chúng ta xem xét chùm tín hiệu của điều chế 4-PSK được định nghĩa như sau
M ={s1(t) = Ap(t) cos(2πf0t), s2(t) = Ap(t) sin(2πf0t) s3(t) = −Ap(t) cos(2πf0t), s4(t) = −Ap(t) sin(2πf0t)},
(11.47)
trong đó, A là biên độ của tín hiệu, p(t) là một hàm bao định hình tín hiệu, và f0 là tần số dao động. Chúng ta có thể viết lại chùm tín hiệu như sau
M =
⎧
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎨
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎩
s1(t) = Ap(t) cos(2πf0t),
s2(t) = Ap(t) sin(2πf0t) = Ap(t) cos 2πf0t − π
2
,
s3(t) = −Ap(t) cos(2πf0t) = Ap(t) cos (2πf0t − π) , s4(t) = −Ap(t) sin(2πf0t) = Ap(t) cos 2πf0t −
3π
2
⎫
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎬
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎭
, (11.48)
thì thông tin dữ liệu sẽ được biểu diễn thông qua thay đổi pha của tín hiệu. Viết
(11.48) dưới dạng tổng quát, chúng ta định nghĩa chùm tín hiệu của điều chế 4-PSK như sau
M = {si(t) = Ap(t) cos(2πf0t − φi)}4
i=1
, với φi = (i − 1)
π
2
. (11.49)
229


## Trang 241
<a id="p241"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Nếu chúng ta chọn hai véc-tơ cơ sở trực chuẩn b1(t) = p(t) cos(2πf0t) và b2(t) =
p(t) sin(2πf0t), chùm tín hiệu dạng rời rạc được biểu diễn như sau
M = {s1 = (A, 0), s2 = (0, A), s3 = (−A, 0), s4 = (0, −A)} ⊆ R^2. (11.50)
Chùm tín hiệu xem xét trong (11.48) có pha cách nhau 90◦ bao gồm {0, π/2, π, 3π/2}.
Chúng ta có thể định nghĩa điều chế 4-PSK với chùm tín hiệu có pha ban đầu bất kỳ như sau
M = {si(t) = Ap(t) cos(2πf0t − φi)}4
i=1
, với φi = Φ + (i − 1)
π
2
. (11.51)
Nếu chúng ta tương tự chọn hai véc-tơ trực chuẩn b1(t) = p(t) cos(2πf0t) và b2(t) =
p(t) sin(2πf0t), chùm tín hiệu rời rạc M ⊆ R^2 có thể được định nghĩa như sau
M = {si = (αi, βi)}4
i=1
, αi = A cos φi, βi = A sin φi, φi = Φ + (i − 1) π
2
. (11.52)
Ví dụ 11.2. Với pha ban đầu Φ = 0, chùm tín hiệu rời rạc định nghĩa như sau
M = {s1 = (A, 0) , s2 = (0, A) , s3 = (−A, 0) , s4 = (0, −A)} ⊆ R^2. (11.53)
Biểu diễn từ đó thu được dạng biểu diễn của chùm tín hiệu rời rạc M ⊆ R^2 phụ thuộc vào pha tín hiệu như sau
M = {si = (αi, βi)}4
i=1
, αi = A cos φi, βi = A sin φi, φi = (i − 1) π
2
, (11.54)
với φi ∈ 0, π
2
, π, 3π
2
. Nếu pha ban đầu Φ = π/4, chúng ta định nghĩa chùm tín hiệu rời rạc M ⊆ R^2 như sau
M = {s1 = (−α, −α) , s2 = (+α, −α) , s3 = (+α, +α) , s4 = (−α, +α)}. (11.55)
Biểu diễn từ đó thu được dạng biểu diễn của chùm tín hiệu rời rạc M ⊆ R^2 phụ thuộc vào pha tín hiệu như sau
M = {si
= (αi, βi)}4
i=1
, αi = A cos φi, βi = A sin φi, φi =
π
4
+ (i − 1)
π
2
, (11.56)
với φi ∈ π
4
, 3π
4
, 5π
4
, 7π
4
.
Gán nhãn nhị phân: Gán nhãn Gray là một phương pháp mã hóa nhị phân đặc biệt trong đó hai mã liên tiếp chỉ khác nhau một bit. Đây là một dạng mã hóa nhằm giảm thiểu lỗi khi chuyển đổi giữa các giá trị liên tiếp. Đối với điều chế 4-PSK, gán
230


![ce-lec trang 241](../assets/ce-lec/p0241.webp)


## Trang 242
<a id="p242"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
nhãn nhị phân theo phương pháp Gray được mô tả như sau e : H2 ↔ M v0 = (00) ↔ s0 = (A, 0) v1 = (01) ↔ s1 = (0, A) v2 = (11) ↔ s2 = (−A, 0) v2 = (10) ↔ s3 = (0, −A),
(11.57)
và được minh họa như trong Hình 11.10. Chúng ta quan sát thấy các tín hiệu trên chòm sao điều chế nằm trên cùng một đường tròn, chỉ sai khác về pha. Dạng sóng
01
00
10
11
Hình 11.10: Phương pháp gán nhãn Gray tạo chòm sao điều chế 4-PSK truyền: Điều chế 4-PSK có số mức điều chế m = 4, do đó chỉ số điều chế k =
log2
m = 2 nghĩa là mỗi ký hiệu bao gồm hai bit. Dạng sóng truyền s(t) của điều chế 4-PSK được mô tả bằng biểu thức s(t) =
∞
n=−∞
α[n]p(t − nT) cos(2πf0t) +
∞
n=−∞
β[n]p(t − nT) sin(2πf0t)
= i(t) cos(2πf0t) + q(t) sin(2πf0t),
(11.58)
với i(t) =
n
α[n]p(t − nT) là tín hiệu cùng pha và q(t) =
n
β[n]p(t − nT) là tín
hiệu vuông pha. Trong trường hợp p(t) = 1
√
T
PT (t), chúng ta có dạng sóng truyền
minh họa như Hình 11.11. Tín hiệu phân tích: Từ i(t) = ∞ n=−∞ α[n]p(t − nT) và q(t) = ∞ n=−∞ β[n]p(t − nT), chúng ta giới thiệu tín hiệu ˜ s(t) như sau
˜
s(t) = i(t) − jq(t)
=
∞
n=−∞
γ[n]p(t − nT),
(11.59)
231


![ce-lec trang 242](../assets/ce-lec/p0242.webp)


## Trang 243
<a id="p243"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Hình 11.11: Dạng sóng truyền của chuỗi bit nhị phân uT
= (11010010) sử dụng điều chế
4-PSK
với γ[n] = α[n] − jβ[n]. Đặt ˙
s(t) = ˜
s(t) exp(j2πf0t), chúng ta có mối quan hệ sau s(t) = Re {˙
s(t)}
= Re ˜
s(t)ej2πf0
t ,
(11.60)
với Re{·} là hàm lấy phần thực của số phức. Từ đó chúng ta có thể biểu diễn chùm tín hiệu rời rạc trong miền phức như sau
M = {s1 = a − ja, s2 = −a − ja, s3 = −a + ja, s4 = a + ja} . (11.61)
Băng thông và hiệu quả sử dụng phổ: Từ dạng sóng truyền s(t) biểu diễn trong
(11.58), chúng ta có hàm mật độ phổ công suất Gs(f) của tín hiệu điều chế 4-PSK như sau
Gs(f) = z |P(f − f0)|2 + |P(f + f0)|2 , z ∈ R, (11.62) với lưu ý là mỗi thành phần α[n] và β[n] đều có chu kỳ T = 2Tb
. Nếu hệ thống sử
dụng bộ lọc thông thấp lý tưởng, băng thông của tín hiệu sẽ là
Bid = R
=
Rb
2
[Hz],
(11.63)
232


![ce-lec trang 243](../assets/ce-lec/p0243.webp)


## Trang 244
<a id="p244"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
và do đó hiệu quả sử dụng phổ trong trường hợp lọc thông thấp lý tưởng ηid =
Rb
Bid
= 2 [bps/Hz].
(11.64)
Nếu hệ thống sử dụng bộ lọc thông thấp không lý tưởng (ví dụ như bộ lọc RRC với hệ số cuốn α) thì băng thông của tín hiệu được định nghĩa như sau
B = R(1 + α)
=
Rb
2
(1 + α) [Hz],
(11.65)
và hiệu quả sử dụng phổ của điều chế 4-PSK trong trường hợp bộ lọc RRC như sau η =
Rb
B
=
2
1 + α
[bps/Hz],
(11.66)
với hệ số 1 + α cho thấy hiệu suất thấp hơn trường hợp lọc thông thấp lý tưởng.
Hình 11.12: Sơ đồ điều chế 4-PSK
Bộ điều chế 4-PSK: được minh họa ở Hình 11.12. Bộ điều chế hoạt động bắt đầu từ việc nhận dữ liệu nhị phân uT [i] từ nguồn phát. Dữ liệu này trước tiên được đưa qua một khối xử lý để tạo ra chuỗi ký hiệu số yT [i]. Trong quá trình mã hóa, chuỗi bit đầu vào được nhóm lại, với sơ đồ điều chế 4-PSK, cứ mỗi hai bit liên tiếp sẽ được gộp thành một nhóm, mỗi nhóm đại diện cho một ký hiệu (symbol) duy nhất. Sau đó, bộ điều chế sẽ tách hai bit trong một nhóm thành hai thành phần riêng biệt: thành phần đồng pha (in-phase) ký hiệu α[n] và thành phần vuông pha
(quadrature) ký hiệu β[n]. Hai thành phần này lần lượt được đưa qua các bộ lọc tạo xung p(t) để định dạng tín hiệu. Thành phần đồng pha α[n] sau khi lọc được nhân với sóng mang dạng cos(2πf0t), trong khi thành phần vuông pha β[n[ được nhân
233


![ce-lec trang 244](../assets/ce-lec/p0244.webp)


## Trang 245
<a id="p245"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
với sóng mang sin(2πf0t)-được tạo ra từ sóng cos(2πf0t) thông qua một khối dịch pha 90◦. Hai tín hiệu kết quả lần lượt là i(t) và q(t) sẽ được cộng lại để tạo ra tín hiệu băng tần hỗn hợp s(t). Cuối cùng, tín hiệu s(t) đi qua bộ lọc thông dải để loại bỏ các thành phần tần số không mong muốn, đảm bảo chỉ giữ lại thành phần phổ chính xác của tín hiệu 4-PSK trước khi truyền ra kênh.
TIÊU CHUẨN
ML
ĐỒNG BỘ KÍ HIỆU
ĐỒNG BỘ
SÓNG MANG
90
R K
Hình 11.13: Sơ đồ giải điều chế 4-PSK
Bộ giải điều chế 4-PSK: được minh họa ở Hình 11.13. Hệ thống giải điều chế hoạt động như sau: Tín hiệu sau khi đi qua kênh truyền sẽ chứa cả thành phần mong muốn và nhiễu. Để loại bỏ các thành phần không cần thiết, tín hiệu này trước tiên được đưa qua bộ lọc thông dải nhằm giới hạn phổ về dải tần chứa tín hiệu
4-PSK. Sau đó, tín hiệu đã lọc được chia thành hai nhánh để tách riêng hai thành phần trực giao. Ở nhánh thứ nhất, tín hiệu được nhân với sóng mang cos(2πf0t) thu được từ khối đồng bộ sóng mang, trong khi ở nhánh thứ hai, tín hiệu được nhân với sin(2πf0t). Hai tín hiệu kết quả sau nhân lần lượt được đưa qua các bộ lọc phối hợp p(t) để khôi phục dạng xung và tối đa hóa tỉ số tín hiệu trên nhiễu (SNR). Tiếp đó, khối đồng bộ ký hiệu xác định chính xác thời điểm lấy mẫu tối ưu t0 + nT, từ đó thu được các giá trị mẫu ρ ρ ρ1[n] và ρ ρ ρ2[n], tương ứng với hình chiếu của tín hiệu trên hai trục trực giao của chòm sao 4-PSK. Các giá trị này được đưa vào bộ ra quyết định dựa trên tiêu chuẩn cực đại khả năng (Maximum Likelihood Criterion) để xác định ký hiệu đã truyền. Cuối cùng, chuỗi ký hiệu được ánh xạ ngược thành chuỗi bit nhị phân và kết hợp dòng bit để khôi phục lại chính xác chuỗi dữ liệu nhị phân uR[i] tại đầu ra máy thu.
Biểu đồ mắt: của điều chế 4-PSK với bộ lọc RRC có hệ số cuốn α = 0.5 được minh họa trong Hình 11.14. Biểu đồ mắt thể hiện ở hình trên mô tả đặc tính tín hiệu sau quá trình giải điều chế 4-PSK tại hai kênh trực giao: kênh đồng pha (I) và kênh vuông pha (Q). Trục hoành biểu diễn thời gian chuẩn hóa theo chu kỳ ký hiệu
T (ký hiệu t/T), trong khi trục tung biểu diễn biên độ tín hiệu. Mỗi đường cong
234


![ce-lec trang 245](../assets/ce-lec/p0245.webp)


## Trang 246
<a id="p246"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Hình 11.14: Biểu đồ mắt của kênh I và kênh Q trong điều chế 4-PSK màu xanh đại diện cho dạng sóng của tín hiệu đã giải điều chế khi quan sát nhiều chuỗi ký hiệu khác nhau. Ở cả hai kênh I và Q, ta nhận thấy cấu trúc mắt được mở rộng và cân xứng, với các điểm giao nhau tập trung tại các thời điểm lấy mẫu tối ưu t = nT, với n nguyên). Độ mở lớn của biểu đồ mắt tại thời điểm lấy mẫu cho thấy tỷ lệ lỗi bit (BER) thấp và khả năng khôi phục dữ liệu cao. Các đường cong bao quanh thể hiện ảnh hưởng của nhiễu và can nhiễu liên ký hiệu. Khi hệ thống được đồng bộ tốt và bộ lọc phối hợp được thiết kế chuẩn, biên dạng mắt ở cả hai kênh sẽ gần như giống nhau, phản ánh sự cân bằng công suất giữa thành phần I và Q của tín hiệu 4-PSK. Việc quan sát đồng thời biểu đồ mắt của hai kênh I và Q cho phép đánh giá chất lượng giải điều chế, khả năng đồng bộ thời gian, cũng như mức độ méo và nhiễu của hệ thống. Trong điều kiện lý tưởng, hai biểu đồ mắt sẽ đối xứng và mở rộng tối đa, bảo đảm xác suất nhận đúng ký hiệu cao.
Mối quan hệ điều chế 4-PSK và điều chế 2-PSK: Chúng ta có thể xem xét điều chế 4-PSK là tích Đề-các của hai điều chế 2-PSK theo hai trục trực giao như minh họa Hình 11.15. Chòm sao 4-PSK gồm bốn điểm đặt trên hai trục trực giao I và Q.
Các điểm có toạ độ (±A, ±A), tức biên độ thành phần đồng pha và vuông pha đều
nhận một trong hai mức ±A. Vì thế năng lượng ký hiệu là Es = I^2 + Q^2 = 2A^2;
khi chuẩn hoá Es = 1 thì A = 1/
√
2 và bốn điểm nằm trên một vòng tròn bán kính
√
Es = 1 tại các góc {45◦, 135◦, −135◦, −45◦}. Các hình bên cho thấy phép chiếu
1-chiều của chòm sao lên từng trục: trên trục I chỉ còn hai mức ±A (một sơ đồ
2-PSK), và tương tự trên trục Q. Điều này phản ánh thực tế: 4-PSK có thể xem như hai kênh BPSK độc lập chạy song song, mỗi kênh mang một bit. Ranh giới quyết định tối ưu trong kênh AWGN là hai đường I = 0 và Q = 0 (trục tung và trục hoành), chia mặt phẳng thành bốn phần tư; mỗi phần tư ứng với một ký hiệu.
Với ánh xạ Gray điển hình, bốn điểm (±A, ±A) được gán bốn cặp bit sao cho hai điểm kề nhau chỉ khác một bit, giúp giảm BER ở SNR trung bình-cao. Khoảng
235


![ce-lec trang 246](../assets/ce-lec/p0246.webp)


## Trang 247
<a id="p247"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Hình 11.15: Chòm sao điều chế 4-PSK phân tích theo hai cơ sở trực chuẩn cách Euclid gần nhất giữa hai điểm kề là dmin = 2A; đây là tham số hình học ảnh hưởng đến xác suất lỗi khôi phục tín hiệu, khoảng cách càng lớn thì mắt càng mở
(trong biểu đồ mắt) và xác suất lỗi càng nhỏ. Tóm lại, hình vẽ minh hoạ trực quan ba khía cạnh cốt lõi của 4-PSK: i) bốn điểm chòm sao đối xứng quanh gốc; ii) phép tách/chiếu thành hai 2-PSK trên I và Q; và iii) ranh giới quyết định đơn giản theo dấu của kênh I và kênh Q. Điều này cũng đúng với nhãn nhị phân Gray (bit đầu tiên là thành phần I, bit thứ hai là thành phần Q) như minh họa Hình 11.16.
Chúng ta lưu ý gán nhãn Gray cho điều chế 4-PSK là phương pháp ánh xạ các cặp
11
1
1
01
00 01
0
0
Hình 11.16: Gán nhãn nhị phân trong điều chế 4-PSK theo hai cơ sở trực chuẩn bit nhị phân vào bốn điểm chòm sao tín hiệu sao cho các điểm kề nhau chỉ khác
236


![ce-lec trang 247](../assets/ce-lec/p0247.webp)


## Trang 248
<a id="p248"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
nhau duy nhất một bit. Trong chòm sao điều chế 4-PSK, mỗi điểm đại diện cho một pha của sóng mang, cách nhau π/2 trên mặt phẳng I-Q. Ví dụ, bốn điểm có thể được gán nhãn lần lượt là (00), (01), (11), và 10 theo chiều quay của pha, bảo đảm rằng khi nhiễu làm tín hiệu dịch sang điểm lân cận thì chỉ gây ra sai một bit thay vì hai bit. Trong hình minh họa, các sơ đồ bên dưới và bên phải còn cho thấy các dạng điều chế đơn giản hơn như 2-PSK hoặc 2-PAM là những trường hợp đặc biệt của phương pháp gán nhãn Gray trong không gian tín hiệu hai chiều.
Hình 11.17: Điều chế 4-PSK dưới ảnh hưởng của nhiễu Gaussian
Xem xét điều chế 4-PSK dưới ảnh hưởng của kênh AWGN được minh họa như
Hình 11.17. Nhiễu Gaussian độc lập theo hai trục làm mỗi ký hiệu trên chòm sao bị
“nhòe" thành một phân bố chuẩn quanh kỳ vọng của nó; các lát cắt theo trục I hoặc
Q cho ta các mật độ Gaussian (đường đỏ trong hình). Bộ tách sóng thu rI = sI +nI
,
rQ = sQ + nQ
và ra quyết định theo luật cực đại khả năng xảy ra (tiêu chuẩn ML) bằng cách so sánh dấu của rI và rQ
; biên quyết định là hai trục I = 0 và Q = 0.
Tóm lại, Hình 11.17 mô tả bốn điểm chòm sao, các phân bố của tín hiệu bị ảnh hưởng bởi nhiễu Gaussian theo từng trục, và gợi lý cơ chế ra quyết định để khôi phục hai bit của mỗi ký hiệu trong điều chế 4-PSK. Để làm được điều này chúng ta minh họa vùng Voronoi của các ký hiệu như trong Hình 11.18.
237


![ce-lec trang 248](../assets/ce-lec/p0248.webp)


## Trang 249
<a id="p249"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Hình 11.18: Minh họa vùng Voronoi trong điều chế 4-PSK
Trong sơ đồ điều chế 4-PSK, vùng Voronoi của một điểm trên chòm sao điều chếlà tập hợp tất cả các điểm trong mặt phẳng tín hiệu (I–Q) gần điểm đó hơn bất kỳ điểm chòm sao nào khác. Các vùng này được xác định bởi các đường biên quyết định - là các đường trung trực của đoạn nối giữa hai điểm chòm sao lân cận. Cụ thể, bốn điểm trên chòm sao điều chế nằm ở bốn góc phần tư của mặt phẳng I–Q, cách nhau π/2. Mỗi vùng Voronoi được bao quanh bởi hai đường thẳng vuông góc
(một theo trục I, một theo trục Q) đi qua gốc tọa độ. Trong hình minh họa, các đường chéo hoặc các đường gạch thể hiện biên phân cách giữa vùng của một điểm với các vùng lân cận. Khi tín hiệu thu rơi vào một vùng Voronoi nào đó, bộ tách sóng sẽ quyết định rằng ký tự tương ứng với điểm chòm sao trung tâm của vùng đó đã được truyền. Việc định nghĩa vùng Voronoi là cơ sở cho giải điều chế theo tiêu chuẩn ML trong kênh AWGN, bởi vì trong không gian Euclid, quyết định chọn điểm chòm sao gần nhất tương đương với việc xác định xem điểm thu thuộc vùng
Voronoi nào. Vùng Voronoi của điểm sk = (Ik, Qk) được định nghĩa như sau
Vk = (I, Q) ∈ R^2|(I − Ik)^2 + (I − Qk)^2 ≤ (I − Ii)^2 + (Q − Qi)^2, ∀i ̸= k ,
(11.67)
trong đó (I, Q) là tọa độ của tín hiệu thu trên mặt phẳng I-Q và khoảng cách được đo theo chuẩn Euclid.
Bây giờ, để tính xác suất lỗi của điều chế 4-PSK qua kênh AWGN, chúng ta tách thành hai kênh 2-PSK trực giao. Mỗi ký hiệu của điều chế 4-PSK bao gồm 2 bit, do đó chúng ta có
Es = 2Eb. (11.68)
238


![ce-lec trang 249](../assets/ce-lec/p0249.webp)


## Trang 250
<a id="p250"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Trên mỗi nhánh (I hoặc Q) ta có một 2-PSK với biên độ Es/2 =
√
Eb
. Vì vậy xác
suất lỗi một nhánh (cũng chính là BER của từng bit) bằng đúng kết quả 2-PSK
Prb(e) =
1
2
erfc
Eb
N0
. (11.69)
Tóm lại xác suất lỗi bit của điều chế 4-PSK và 2-PSK là như nhau và là xác suất lỗi trên trục I hoặc trục Q. vậy xác suất lỗi ký hiệu (SER) của điều chế 4-PSK được tính như sau
Prs(e) (a)
= 1 − (1 − Prb(e))^2
(b)
= 1 − 1 −
1
2
erfc
Eb
N0
2
= erfc
Eb
N0
−
1
4
erfc
Eb
N0
2
,
(11.70)
với (a) do xác suất lỗi ký hiệu xảy ra khi ít nhất một bit trong ký hiệu bị lỗi; (b) đạt được nhờ vào (11.69). Sử dụng kết quả (11.70) và (11.69), chúng ta có tỉ số
SER/BER như sau
SER
BER
=
Prs(e)
Prb(e)
= 2 1 −
1
4
erfc
Eb
N0
.
(11.71)
Bởi vì 0 ≤ erfc(x) ≤ 1 với x ≥ 0. Do đó, mối liên hệ giữa tỉ lệ lỗi bit và lỗi ký hiệu của điều chế 4-PSK như sau
1 ≤
SER
BER
≤ 2. (11.72)
Với góc nhìn điều chế 4-PSK là tổng hợp của hai điều chế 2-PSK trên chòm sao điều chế, chúng ta có thể xây dựng cấu trúc của bộ điều chế và bộ giải điều chế như sau: ở bộ điều chế, thay vì cần nhóm các cặp bit tín hiệu , với góc nhìn này , tín hiệu sẽ được đưa qua bộ chuyển đổi từ nối tiếp sang song song (serial to parallel-S/P), tín hiệu sẽ đi vào liên tục và được chuyển vào những bộ điều chế 2-PSK khác nhau như Hình 11.19.
239


![ce-lec trang 250](../assets/ce-lec/p0250.webp)


## Trang 251
<a id="p251"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Text
10110001
1100
0101
Hình 11.19: Xây dựng bộ điều chế 4-PSK từ điều chế 2-PSK
TIÊU CHUẨN
ML
TIÊU CHUẨN
ML
ĐỒNG BỘ KÍ HIỆU
ĐỒNG BỘ
SÓNG MANG
90
P/S
R
1100
0101
10110001
Hình 11.20: Xây dựng bộ giải điều chế 4-PSK từ 2-PSK
Ở bộ giải điều chế điều chế, tín hiệu sẽ được quyết định là bit 0 hoặc 1 trước khi được đưa qua bộ chuyển đổi từ song song sang nối tiếp (parallel to serial-P/S) để tổng hợp tín hiệu như Hình 11.20.
Điều chế 4-PSK là một phương pháp quan trọng trong nhiều hệ thống truyền thông hiện đại, bao gồm các ứng dụng như liên kết vệ tinh, liên kết vô tuyến mặt đất, GPS/Galileo, và các thế hệ mạng di động không dây. Trong liên kết vệ tinh,
4-PSK được sử dụng để tối ưu hóa băng tần, cải thiện khả năng chống nhiễu và truyền tải tín hiệu với băng thông hạn chế, đặc biệt trong các ứng dụng như truyền hình vệ tinh và internet vệ tinh. Trong liên kết vô tuyến mặt đất, 4-PSK giúp tiết kiệm băng tần và cải thiện hiệu quả sử dụng tần số, rất quan trọng đối với các hệ thống truyền thông không dây và mạng di động với hiệu suất phổ thấp. Còn trong các hệ thống định vị toàn cầu như GPS và Galileo, điều chế 4-PSK giúp cải thiện độ chính xác trong việc truyền tải dữ liệu định vị từ vệ tinh xuống đất, đặc biệt trong môi trường có nhiễu. Cuối cùng, trong UMTS (Hệ thống Viễn thông Di động
240


![ce-lec trang 251](../assets/ce-lec/p0251.webp)


## Trang 252
<a id="p252"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Toàn cầu), 4-PSK được sử dụng để truyền tải dữ liệu với tốc độ cao qua mạng di động 3G, giúp tối ưu hóa băng tần và giảm nhiễu. Trong 5G, mặc dù các phương pháp điều chế phức tạp hơn như m-QAM được sử dụng để đạt được tốc độ truyền dữ liệu cao, 4-PSK vẫn đóng vai trò quan trọng trong việc duy trì kết nối ổn định trong các môi trường có SNR thấp, nơi yêu cầu khả năng chống nhiễu tốt. Nhờ khả năng truyền tải hai bit mỗi ký hiệu, 4-PSK không chỉ tiết kiệm băng tần mà còn chống nhiễu tốt, làm cho nó trở thành một phương pháp lý tưởng cho các ứng dụng đòi hỏi hiệu suất truyền thông cao trong môi trường có điều kiện kênh suy hao lớn.
11.4 Điều chế m-PSK
Bây giờ chúng ta tìm hiểu trường hợp tổng quát của điều chế vòng khóa pha. Cụ thể m-PSK có những tính chất sau đây: đây là điều chế thông dải, không gian tín hiệu hai chiều với hai bộ tạo dạng xung p(t) cos(2πf0t) và p(t) sin(2πf0t), chòm sao điều chế bao gồm m ký hiệu, cách đều nhau trên một vòng tròn, và thông tin dữ liệu được thể hiện thông qua sự thay đổi của pha sóng mang.
Chùm tín hiệu M của điều chế m-PSK được định nghĩa như sau
M = {si(t) = Ap(t) cos(2πf0t − φi)}m
i=1
, φi = ϕ + (i − 1)
2π
m
, (11.73)
ở đây, A là biên độ của tín hiệu; p(t) là một hàm bao (envelope) định hình tín hiệu;
f0
là tần số dao động của sóng mang; và ϕi là pha của tín hiệu thứ i. Cụ thể hơn, tín hiệu si(t) có thể viết lại dưới dạng si(t) = A cos(φi)p(t) cos(2πf0t) + A sin(φi)p(t) sin(2πf0t), (11.74) nhờ vào chùm tín hiệu trong (11.73) và tính chất cos(x − y) = cos(x) cos(y) + sin(x) sin(y). Nếu hai véc-tơ cơ sở được lựa chọn b1(t) = p(t) cos(2πf0t) và b2(t) =
p(t) sin(2πf0t), tín hiệu si(t) trong (11.74) có thể viết lại dưới dạng tổ hợp tuyến tính của hai véc-tơ cở sở b1(t) và b2(t) như sau si(t) = A cos(φi)b1(t) + A sin(φi)b2(t). (11.75)
Chiếu si(t) lên các véc-tơ cơ sở trực chuẩn, chúng ta được chùm tín hiệu rời rạc
M = {si = (αi, βi)}m
i=1
, αi = A cos φi, βi = A sin φi, φi = ϕ + (i − 1)
2π
m
, (11.76)
với ϕ là pha khởi tạo của các tín hiệu trên chòm sao điều chế.
Ví dụ 11.3. Xem xét điều chế 8-PSK, có m = 8. Nếu chọn ϕ = 0, chùm tín hiệu
241


## Trang 253
<a id="p253"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
dạng rời rạc M được định nghĩa như sau
M = s1 = (A, 0), s2 =
A
√
2
,
A
√
2
, s3 = (0, A), s4 = −
A
√
2
,
A
√
2
,
s5 = (−A, 0), s6 = −
A
√
2
, −
A
√
2
, s7 = (0, −A), s8 = −
A
√
2
,
A
√
2
,
(11.77)
với chòm sao điều chế minh họa như Hình 11.21.
Hình 11.21: Chòm sao điều chế 8-PSK
Bây giờ chúng ta xem xét điều chế 16−PSK, có m = 16. Nếu chọn ϕ = 0, chùm
242


![ce-lec trang 253](../assets/ce-lec/p0253.webp)


## Trang 254
<a id="p254"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
tín hiệu dạng rời rạc M được định nghĩa như sau
M = s1 = (A, 0), s2 = (0.924A, 0.383A), s3 =
A
√
2
,
A
√
2
, s4 = (0.383A, 0.924A),
s5 = (0, A), s6 = (−0.383A, 0.924A),
s7 = −
A
√
2
,
A
√
2
, s8 = (−0.924A, 0.383A),
s9 = (−A, 0), s10 = (−0.924A, −0.383A), s11 = −
A
√
2
,
−A
√
2
, s12 = (−0.383A, −0.924A),
s13 = (0, −A), s14 = (0.383A, −0.924A), s15 =
A
√
2
, −
A
√
2
, s16 = (0.924A, −0.383A) ,
(11.78)
với chòm sao điều chế minh họa như Hình 11.22.
Hình 11.22: 16-PSK
Quá trình gán nhãn nhị phân cho điều chế m-PSK được thực hiện e : Hk
↔ M.
Tương tự các phương pháp điều chế đã trình bày, chúng ta sử dụng phương pháp gán nhãn Gray để mã hóa nhị phân nhằm đảm bảo hai giá trị liên tiếp chỉ khác nhau đúng một bit. Điều này có nghĩa là nếu chúng ta có một chuỗi nhị phân, mỗi chuỗi sẽ chỉ khác chuỗi trước hoặc sau nó bởi một thay đổi nhỏ nhất có thể trong mã nhị phân. Trong chòm sao điều chế, tập m tín hiệu si(t) được biểu diễn dưới dạng các điểm đều nhau trên đường tròn bán kính A. Chúng ta gán nhãn Gray cho các tín hiệu này sao cho hai tín hiệu liên tiếp trên đường tròn chỉ khác nhau đúng một bit trong mã nhị phân của chúng. Điều này đặc biệt hữu ích trong hệ thống truyền thông nhằm giảm thiểu xác suất lỗi bit.
243


![ce-lec trang 254](../assets/ce-lec/p0254.webp)


## Trang 255
<a id="p255"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
Ví dụ 11.4. Hình 11.23 minh họa phương pháp gán nhãn nhị phân Gray cho điều chế 8-PSK và 16-PSK.
000
001
011
111
101
100
110
010
0000
0001
0010
0011
0100
0101
0111
1100
1101
1111
1011
1001
1000
1010
1110
0110
Hình 11.23: Ví dụ gán nhãn Gray cho chòm sao điều chế 8-PSK và 16-PSK
Với điều chế m-PSK, dạng sóng truyền si(t) được mô tả bằng công thức toán học (11.58), trong đó T = kTb là thời gian truyền đi ký hiệu và k = log2 m là số bit ứng với 1 tín hiệu trong không gian m tín hiệu; tốc độ ký hiệu R = Rb k
. Hai thành
phần i(t) và q(t) có cùng chu kỳ ký hiệu T được định nghĩa tương tự như phân tích cho điều chế 4-PSK. Bên cạnh đó tín hiệu phân tích và hàm mật độ phổ công suất cho điều chế m-PSK cũng được xây dựng sử dụng tương tự như điều chế 4-PSK với lưu ý mỗi biên độ α[n] và β[n] tồn tại trong khoảng T = kTb
.
Bây giờ chúng ta xem xét băng thông và hiệu quả sử dụng phổ của điều chế m-PSK. Với bộ lọc thông thấp lý tưởng, băng thông sử dụng cho tín hiệu là Bid =
R = Rb
k
[Hz], và hiệu quả sử dụng phổ của điều chế m-PSK trong trường hợp bộ lọc thông thấp lý tưởng như sau ηid =
Rb
Bid
= k [bps/Hz]. (11.79)
Trong trường hợp điều chế m-PSK sử dụng bộ lọc RRC với hệ số cuốn α, băng thông của tín hiệu được tính như sau
B = R(1 + α) =
Rb
k
(1 + α) [Hz], (11.80)
và do đó hiệu quả sử dụng phổ được tính như sau η =
Rb
B
=
k
1 + α
[bps/Hz], (11.81)
244


![ce-lec trang 255](../assets/ce-lec/p0255.webp)


## Trang 256
<a id="p256"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
với quan sát η ≤ ηid
do bộ lọc RRC yêu cầu sử dụng nhiều băng thông hơn bộ lọc thông thấp lý tưởng. Tiếp theo, chúng ta tìm hiểu về kiến trúc hệ thống sử dụng điều chế và giải điều chế m-PSK trong thực tế.
Hình 11.24: Bộ điều chế m-PSK
Bộ điều chế m-PSK: được minh họa như Hình 11.25. Tại phía phát chuỗi dữ liệu nhị phân uT [i] được đưa vào bộ điều chế, trong đó các bit được nhóm lại thành từng cụm gồm k = log2
(m) bit. Mỗi cụm bit này được ánh xạ thành một tín hiệu trong tập m tín hiệu có pha khác nhau, đồng thời được biểu diễn thông qua hai thành phần:α[n] (thành phần đồng pha- trục I) và β[n] (thành phần vuông pha - trục Q).
Cả hai thành phần này được nhân với xung định dạng p(t) để điều chỉnh phổ tín hiệu. Cụ thể, thành phần đầu ra α[n] sau bộ định dạng xung được nhân với sóng mang cos(2πf0t) để tạo ra tín hiệu i(t) theo trục I. Trong khi đó, thành phần β[n] sau bộ tạo xung được nhân với sóng mang dịch pha π/2 là sin(2πf0t) để tạo ra tín hiệu q(t). Hai tín hiệu này sau đó được cộng lại, rồi đi qua bộ lọc nhằm giới hạn phổ và đảm bảo tín hiệu s(t) phù hợp với kênh truyền.
Đồng bộ
sóng mang
Đồng bộ
ký hiệu
Tiêu chuẩn
ML
Hình 11.25: Bộ giải điều chế m-PSK
Bộ giải điều chế m-PSK: được minh họa như Hình 11.25. Tín hiệu thu được từ
245


![ce-lec trang 256](../assets/ce-lec/p0256.webp)


## Trang 257
<a id="p257"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
kênh truyền trước hết được đưa qua bộ lọc thích hợp nhằm giới hạn phổ và chỉ giữ lại thành phần trong miền tần số của tín hiệu đã điều chế, giúp loại bỏ nhiễu ngoài băng. Sau đó, tín hiệu được chia làm hai nhánh và lần lượt nhân với cos(2πf0t) và sin(2πf0t) (thành phần thứ hai thu được thông qua bộ dịch pha 90◦). Quá trình này tách tín hiệu thành hai thành phần trực giao (đồng pha và vuông pha). Mỗi thành phần này sau đó đi qua bộ lọc thông thấp để loại bỏ các thành phần tần số cao phát sinh do phép nhân, đặc biệt là thành phần ở tần số 2f0
, thu được hai biên độ tín
hiệu tương tự α[i] và β[i] mang thông tin biên độ tức thời của tín hiệu trên hai trục
I và Q. Tiếp theo, các biên độ tín hiệu α[i] và β[i] được đưa vào khối đồng bộ ký hiệu, nơi xác định chính xác thời điểm lấy mẫu tối ưu t0 + nT sao cho giá trị lấy mẫu trùng với đỉnh của mỗi ký hiệu, đảm bảo giảm sai số lấy mẫu. Các giá trị tức thời này được gửi tới khối quyết định theo tiêu chuẩn ML, tại đây hệ thống xác định điểm chòm sao gần nhất trên giản đồ tín hiệu m-PSK. Cuối cùng, ký hiệu đã nhận được ánh xạ ngược về nhóm bit tương ứng, và các nhóm bit này được ghép lại thành chuỗi bit ban đầu trước khi điều chế, hoàn tất quá trình giải điều chế.
Biểu đồ mắt: Hình 11.26 minh họa biểu đồ mắt của điều chế 8-PSK sử dụng bộ lọc RRC với hệ số cuốn α = 0.5. Lưu ý, các hệ số biên độ α[i] và β[i] như sau α[i], β[i] ∈ {0.924, 0.383, −0.383, −0.924}, ∀i ∈ {1, 2, 3, 4}. (11.82)
Biểu đồ mắt trong hình thể hiện tín hiệu của hệ thống điều chế 8-PSK cho hai
Hình 11.26: Biểu đồ mắt của điều chế 8-PSK kênh thành phần: kênh đồng pha (kênh I) và kênh vuông pha (kênh Q). Mỗi biểu đồ mắt được tạo ra bằng cách chồng chập nhiều ký hiệu liên tiếp của tín hiệu, cho phép quan sát trực quan mức độ tách biệt giữa các ký hiệu và đánh giá các yếu tố như nhiễu, méo dạng xung và nhiều liên ký hiệu. Với 8-PSK, tín hiệu mang tám trạng thái pha khác nhau, cách đều nhau π/4 trên chòm sao điều chế. Mỗi điểm
246


![ce-lec trang 257](../assets/ce-lec/p0257.webp)


## Trang 258
<a id="p258"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
trên chòm sao điều chế có thể được biểu diễn dưới dạng hai thành phần biên độ I và Q, vì vậy các thành phần này không chỉ nhận giá trị ±, 0 mà còn xuất hiện nhiều mức trung gian như ±1/
√
2. Điều này giải thích tại sao trong biểu đồ mắt lại xuất hiện nhiều “tầng" biên độ thay vì chỉ hai mức như ở 2-PSK. Quan sát hình vẽ cho thấy khoảng mở của “mắt" tại các thời điểm lấy mẫu (t ≈ T, 2T, . . .) vẫn rộng và tách biệt rõ ràng, biểu thị tỉ số tín hiệu trên nhiễu (SNR) cao và khả năng quyết định ký hiệu chính xác. Các đường tín hiệu trong khoảng lấy mẫu ít bị chạm hoặc chồng lấn, chứng tỏ giao thoa ký hiệu được hạn chế và bộ lọc cũng như đồng bộ thời gian hoạt động hiệu quả. Do tính đối xứng của chòm sao 8-PSK, hai kênh I và
Q có dạng biểu đồ mắt tương tự nhau. Khi kết hợp phân tích biểu đồ mắt với chòm sao điều chế, chúng ta có thể thấy rõ mối liên hệ giữa các mức biên độ trong miền thời gian và vị trí pha trong miền tần số, qua đó đánh giá toàn diện chất lượng tín hiệu và hiệu quả của hệ thống giải điều chế.
Bây giờ chúng ta xem xét biểu đồ mắt điều chế chòm sao dày hơn đó là 16-PSK với bộ lọc RRC có hệ số cuốn α = 0.5 như minh họa Hình 11.27. Các giá trị biên độ tín hiệu α[i] và β[i] được định nghĩa như sau α[i], β[i]{0.981, 0.832, 0.556, 0.195, −0.195, −0.556, −0.832, −0.981}, ∀i ∈ {1, . . . , 8}.
(11.83)
Trong điều chế 16-PSK, chòm sao điều chế gồm 16 điểm cách nhau 22.5◦ trên
Hình 11.27: Biểu đồ mắt của điều chế 16-PSK vòng tròn đơn vị, dẫn đến thành phần I và Q xuất hiện nhiều mức biên độ trung gian hơn so với 8-PSK. Điều này làm cho biểu đồ mắt có số “tầng" dày đặc hơn và khoảng cách giữa các mức biên độ thu hẹp lại. Ở thời điểm lấy mẫu tối ưu, mắt của 16-PSK vẫn mở nhưng hẹp hơn 8-PSK, phản ánh khoảng cách Euclid giữa các điểm chòm sao nhỏ hơn và tín hiệu dễ bị ảnh hưởng bởi nhiễu hơn. Do mật độ điểm pha cao, các đường tín hiệu trong biểu đồ mắt 16-PSK sát nhau hơn, làm tăng nguy
247


![ce-lec trang 258](../assets/ce-lec/p0258.webp)


## Trang 259
<a id="p259"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
cơ nhiễu liên ký hiệu và đòi hỏi hệ thống phải có tỉ số tín hiệu trên nhiễu (SNR) cao để duy trì độ tin cậy. So với 8-PSK, mặc dù 16-PSK mang nhiều thông tin hơn (4 bit/ký hiệu so với 3 bit/ký hiệu), nhưng khả năng phân tách ký hiệu kém hơn, dẫn tới yêu cầu nghiêm ngặt hơn về chất lượng kênh truyền và đồng bộ. Cả hai kênh I và Q vẫn giữ được sự đối xứng do đặc tính phân bố đều của chòm sao tín hiệu.
Xác suất lỗi tại bộ thu: Khi Eb/N0 → ∞ (có thể đạt được khi phương sai nhiễu rất nhỏ), khi lỗi khôi phục ký hiệu chỉ xảy ra gần như chỉ có thể xảy ra ở vùng
Vonoroi kế bên như sau
Prb(e) ≈
1
k
erfc k
Eb
N0
sin2
π
m
. (11.84)
Do đó, khi tăng số mức điều chế m, nghĩa là chúng ta đang tăng số lượng pha mà tín hiệu có thể lựa chọn. Với số mức điều chế tăng, khoảng cách giữa các pha giảm, dẫn đến tăng khả năng các tín hiệu bị nhầm lẫn trong môi trường nhiễu cao hơn.
Điều này dẫn đến xác suất lỗi bit tăng lên như minh họa Hình 11.28. Chú ý 2-PSK và 4-PSK đã được thảo luận là có xác suất lỗi bit như nhau.
Hình 11.28: Xác suất lỗi bit (BER) của các phương pháp điều chế PSK
Ví dụ 11.5. Từ công thức tính xác suất lồi bit (BER) trong (11.84), chúng ta có thể lấy ví dụ một số trường hợp cụ thể như điều chế 4-PSK có BER
Prb(e) ≈
1
2
erfc
Eb
N0
, (11.85)
248


![ce-lec trang 259](../assets/ce-lec/p0259.webp)


## Trang 260
<a id="p260"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
với m = 4 và k = 2. Điều chế 8-PSK có xác suất lỗi xấp xỉ
Prb(e) ≈
1
3
erfc 0.439
Eb
N0
, (11.86)
với m = 8 và k = 3. Điều chế 16-PSK có xác suất lỗi xấp xỉ
Prb(e) ≈
1
4
erfc 0.152
Eb
N0
, (11.87)
với m = 16 và k = 4. Khi m tăng, với cùng mức năng lượng cấp phát cho mỗi bit xác suất lỗi sẽ tăng. Theo cách nhìn khác, nếu hệ thống mong muốn cùng một xác suất lỗi khôi phục dữ liệu tại phía thu thì năng lượng phát phải cao hơn khi tăng số mức điều chế tín hiệu.
11.5 Tổng kết chương
Chương này đã cung cấp các kiến thức quan trọng sau:
- Điều chế m-PSK là phương pháp truyền dữ liệu bằng cách thay đổi pha của sóng mang, với tín hiệu được biểu diễn trong không gian hai chiều.
- Không gian tín hiệu của m-PSK có hai cơ sở trực giao: p(t) cos(2πf0t) và p(t) sin(2πf0t); các tín hiệu nằm trên vòng tròn đều pha, có cùng năng lượng.
- Hiệu quả sử dụng phổ của hệ thống điều chế m-PSK là η = log2 m [bps/Hz], và băng thông yêu cầu phụ thuộc vào hệ số cuốn của bộ lọc.
- Sử dụng mã Gray giúp giảm xác suất lỗi bit so với mã nhị phân thông thường.
- Khi tăng số mức điều chế m, khoảng cách giữa các điểm trong chòm sao tín hiệu giảm, làm tăng xác suất lỗi nếu không tăng SNR tương ứng.
- Kiến trúc bộ phát và bộ thu m-PSK gồm các khối: ánh xạ tín hiệu, bộ tạo sóng mang, trộn tín hiệu, lọc, tách I/Q, lọc thông thấp, và bộ quyết định tối ưu
(ML).
- Xác suất lỗi bit BER của m-PSK trong kênh AWGN được phân tích dựa trên khoảng cách tối thiểu giữa các điểm trong chòm sao tín hiệu, có thể xấp xỉ bằng hàm Q hoặc erfc.
- Biểu đồ mắt và đồ thị BER giúp đánh giá trực quan hiệu năng của hệ thống theo từng mức điều chế m, hỗ trợ thiết kế phù hợp với yêu cầu hệ thống thực tế.
249


## Trang 261
<a id="p261"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
11.6 Bài tập
11.6.1 Bài tập tự luận
Bài tập 11.1. Cho một hệ thống truyền thông với băng thông B = 4000 [Hz], tập trung vào tần số f0 = 2 GHz, xác định tốc độ bit tối đa Rb sử dụng điều chế 2-PSK trong hai trường hợp sau:
1. Bộ lọc thông thấp lý tưởng.
2. Bộ lọc RRC với hệ số cuốn α = 0.2.
Bài tập 11.2. Cho dạng sóng truyền của 2-PSK được định nghĩa bởi s(t) =
n
a[n]p(t − nT) cos(2πf0(t − nT)),
với a[n] ∈ {+A, −A}, và xung p(t) được chuẩn hóa để có năng lượng bằng 1, tức là
T
0
p^2(t) dt = 1. Hãy giải quyết các yêu cầu sau:
1. Tính năng lượng của một bit dữ liệu, tức là T
0
s^2(t) dt.
2. Xác định biên độ A sao cho công suất trung bình là Eb/T.
Bài tập 11.3. Cho tín hiệu 4-PSK với chùm tín hiệu rời rạc trong không gian tín hiệu:
M = {s0 = (A, 0), s1 = (0, A), s2 = (−A, 0), s3 = (0, −A)} .
Hãy xác định vùng Voronoi ứng với mỗi tín hiệu trong mặt phẳng tín hiệu.
Bài tập 11.4. Cho một hệ thống truyền thông với băng thông B = 4000 [Hz], sử dụng điều chế m-PSK với m = 8 hoặc m = 16, tập trung vào tần số f0 = 2 GHz.
Hãy xác định tốc độ bit tối đa Rb
trong hai trường hợp sau:
1. Bộ lọc thông thấp lý tưởng.
2. Bộ lọc RRC với hệ số cuốn α = 0.2.
Bài tập 11.5. Cho hệ thống điều chế 8-PSK sử dụng mã hóa Gray. Viết bảng ánh xạ giữa các chuỗi bit 3-bit và điểm tín hiệu trong chòm sao điều chế. Tính khoảng cách Euclid tối thiểu giữa hai điểm gần nhất trong chòm sao và xác định BER xấp xỉ trong kênh AWGN sử dụng hàm Q.
Bài tập 11.6. Một hệ thống truyền dữ liệu sử dụng điều chế 16-PSK trên kênh
AWGN với tỷ lệ Eb/N0 = 12 [dB]. Hãy tính xấp xỉ xác suất lỗi bit sử dụng biểu thức gần đúng trong chương.
11.6.2 Bài tập trắc nghiệm
Câu 11.1. (Nhiều đáp án đúng) Trong các chùm tín hiệu dưới đây, những chùm tín hiệu nào có thể được tạo ra từ phương pháp điều chế m-PSK?
250


![ce-lec trang 261](../assets/ce-lec/p0261.webp)


## Trang 262
<a id="p262"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
A. { sk = Aej(π/7+2πk/8), k = 0, 1, . . . , 7 }
B. { sk = Aej(π/5+2πk/16), k = 0, 1, . . . , 15 }
C. { sk = Aej(π/6), k = 0, 1, . . . , 7 }
D. { sk1
,k2
= (2k1 − 1) + j(2k2 − 1), k1, k2 ∈ {0, 1} }
Câu 11.2. (Một đáp án đúng) Phương pháp BPSK điều chế với bao nhiêu bit trên mỗi ký hiệu?
A. 2 bit/ký hiệu.
B. 1 bit/ký hiệu.
C. 8 bit/ký hiệu.
D. 4 bit/ký hiệu.
Câu 11.3. (Một đáp án đúng) Các phương pháp điều chế dùng để làm gì?
A. Truyền tải các tín hiệu khác nhau một cách riêng biệt.
B. Đảm bảo rằng thông tin có thể được truyền đi trên một khoảng cách dài.
C. Cho phép sử dụng ăng-ten khả thi.
D. Giảm băng thông.
Câu 11.4. (Một đáp án đúng) Phương pháp điều chế m-PSK là loại điều chế nào?
A. Điều chế thông cao.
B. Điều chế thông dải.
C. Điều chế thông thấp.
D. Điều chế chặn dải.
Câu 11.5. (Một đáp án đúng) Trong những phát biểu sau về một cơ sở của không gian tín hiệu trong kỹ thuật truyền thông, phát biểu nào là chính xác?
A. Không gian tín hiệu có thể được xác định đầy đủ bởi một tập hợp con của các tín hiệu cơ sở.
B. Các tín hiệu trong cơ sở có tính chất trực giao và mọi tín hiệu trong không gian tín hiệu đều có thể biểu diễn dưới dạng một tổ hợp tuyến tính của các tín hiệu cơ sở.
C. Các tín hiệu cơ sở có thể không trực giao nhưng phải có năng lượng đơn vị.
D. Không có đáp án nào chính xác.
Câu 11.6. (Nhiều đáp án đúng) Cơ sở trực chuẩn là một trong những khái niệm cơ bản của kỹ thuật truyền thông. Trong các phát biểu dưới đây về một cơ sở trực chuẩn của không gian vector, phát biểu nào là chính xác?
251


![ce-lec trang 262](../assets/ce-lec/p0262.webp)


## Trang 263
<a id="p263"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
A. Cùng một tập hợp các vector độc lập tuyến tính, nếu sắp xếp theo một thứ tự khác thì sẽ tạo ra một cơ sở trực chuẩn khác.
B. Cùng một tập hợp các vector độc lập tuyến tính, nếu sắp xếp theo một thứ tự khác thì sẽ tạo ra cùng một cơ sở trực chuẩn.
C. Với mọi cơ sở của không gian vector hữu hạn chiều, tồn tại một tích vô hướng sao cho xét với tích vô hướng đó thì cơ sở đang xét là một cơ sở trực chuẩn.
D. Với mọi cơ sở của không gian vector hữu hạn chiều, luôn tồn tại một phép biến đổi tuyến tính để biến nó thành một cơ sở trực chuẩn.
Câu 11.7. (Một đáp án đúng) Trong phương pháp điều chế m-PSK, khi m tăng thì xác suất lỗi sẽ như thế nào?
A. Tăng.
B. Giảm.
C. Không thay đổi.
D. Không xác định.
Câu 11.8. (Một đáp án đúng) Với mức điều chế 4-PSK, xác suất lỗi ký hiệu là bao nhiêu khi Eb
N0
→ +∞?
A. Ps(e) ≈
1
4
erfc
Eb
2N0
B. Ps(e) ≈
1
4
erfc
2Eb
N0
C. Ps(e) ≈
1
2
erfc
Eb
N0
D. Ps(e) ≈ erfc
Eb
N0
Câu 11.9. (Một đáp án đúng) Đâu là đặc điểm chính xác mô tả chùm tín hiệu của điều chế m-PSK trong không gian tín hiệu hai chiều?
A. Các điểm tín hiệu nằm trên một đường thẳng và đối xứng qua gốc tọa độ.
B. Các điểm tín hiệu nằm trên các hình vuông đồng tâm với biên độ khác nhau.
C. Các điểm tín hiệu nằm cách đều nhau trên một vòng tròn (cùng biên độ, khác pha).
D. Các điểm tín hiệu có pha giống nhau nhưng biên độ khác nhau.
Câu 11.10. (Một đáp án đúng) Khi tăng số mức điều chế m trong hệ thống m-PSK
(ví dụ từ 4-PSK lên 8-PSK, 16-PSK) mà giữ nguyên năng lượng bit Eb
, điều gì sẽ
xảy ra?
252


![ce-lec trang 263](../assets/ce-lec/p0263.webp)


## Trang 264
<a id="p264"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
A. Hiệu quả sử dụng phổ giảm, xác suất lỗi giảm.
B. Hiệu quả sử dụng phổ tăng, nhưng xác suất lỗi bit (BER) tăng (hiệu năng kém đi).
C. Hiệu quả sử dụng phổ tăng và xác suất lỗi bit giảm.
D. Không có gì thay đổi về hiệu suất và xác suất lỗi.
Câu 11.11. (Một đáp án đúng) Trong điều kiện lý tưởng (bộ lọc Nyquist), hiệu suất sử dụng phổ η của hệ thống điều chế 4-PSK là bao nhiêu?
A. 1 bps/Hz
B. 2 bps/Hz
C. 4 bps/Hz
D. 0.5 bps/Hz
Câu 11.12. (Nhiều đáp án đúng) Cho chòm sao điều chế
M = {s1(t) = 10 cos(2πf0t), s2(t) = 10 cos(2πf0t − π)}.
Hãy chọn các phát biểu ĐÚNG.
A. Cơ sở trực chuẩn của chòm sao là b(t) =
10
√
50T
cos(2πf0t).
B. Năng lượng của tín hiệu s1
là Es1
= 100T.
C. Năng lượng của tín hiệu s2
là Es2
= 50T.
D. Xác suất lỗi ký hiệu của hệ thống là Ps(e) =
1
2
erfc
50T
2N0
, biết nhiễu
n ∼ N(0, 2N0).
Câu 11.13. (Nhiều đáp án đúng) Cho chòm sao điều chế 4-PSK với s1 = α1b1(t) + β1b2(t), s2 = −α1b1(t) + β1b2(t), s3 = −α1b1(t) − β1b2(t), s4 = α1b1(t) − β1b2(t), với nhiễu nb1
(t) ∼ N 0,
N0
2
, nb2
(t) ∼ N 0,
N0
2
.
Kết luận nào sau đây là ĐÚNG?
253


![ce-lec trang 264](../assets/ce-lec/p0264.webp)


## Trang 265
<a id="p265"></a>

CHƯƠNG 11. ĐIỀU CHẾ KHÓA DỊCH PHA
A. Năng lượng ký hiệu của hệ thống là
Es = α^2
1
+ β^2
1
.
B. Năng lượng ký hiệu của hệ thống là
Es =
α^2
1
+ β^2
1
2
.
C. Xác suất lỗi ký hiệu của hệ thống là
Ps(e) =
1
2
erfc
α^2
1
N0
+
1
2
erfc
β^2
1
N0
−
1
4
erfc
α^2
1
N0
erfc
β^2
1
N0
.
D. Xác suất lỗi ký hiệu của hệ thống là
Ps(e) =
1
2
erfc
α^2
1
N0
+
1
2
erfc
β^2
1
N0
.
254


## Trang 266
<a id="p266"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
Mô phỏng đóng vai trò quan trọng trong kỹ thuật truyền thông, giúp các nhà nghiên cứu và kỹ sư kiểm chứng ý tưởng trước khi triển khai thực tế. Thông qua mô phỏng, các hệ thống truyền dẫn, điều chế và mã hóa có thể được phân tích chi tiết trong nhiều điều kiện khác nhau. Điều này giúp tiết kiệm chi phí và thời gian so với việc xây dựng mô hình vật lý ngay từ đầu. Bên cạnh đó, mô phỏng cho phép phát hiện và tối ưu hóa hiệu suất hệ thống, từ đó nâng cao độ tin cậy và chất lượng dịch vụ. Nhờ vậy, lập trình mô phỏng trở thành công cụ thiết yếu trong nghiên cứu, giảng dạy và phát triển công nghệ truyền thông hiện đại. Trong chương này, chúng ta sẽ làm quen với sử dụng MATLAB để tiến hành thiết kế, mô phỏng hệ thống truyền thông đã được học.
12.1 Mô phỏng Monte-Carlo và đặc tính nhiễu Gaussian
Trong khuôn khổ bài thực hành, sinh viên cần nắm vững các kiến thức và kỹ năng lập trình cơ bản liên quan đến xử lý tín hiệu số, bao gồm việc sử dụng thành thạo các hàm liên quan trong MATLAB. Ngoài ra, sinh viên cần hiểu rõ và biết cách triển khai các khái niệm toán học như hàm tích chập, tích phân và hàm tương quan, vốn là nền tảng trong phân tích và xử lý tín hiệu. Về mặt thực hành, sinh viên cần biết cách sinh dữ liệu ngẫu nhiên tuân theo phân phối Gaussian, đồng thời có khả năng hiển thị các tín hiệu này thông qua các biểu đồ thời gian, histogram và mật độ phổ công suất để đánh giá các đặc trưng thống kê và phổ tần của tín hiệu.
Những kiến thức và kỹ năng này đóng vai trò thiết yếu trong việc phát triển tư duy phân tích, trực quan hóa dữ liệu tín hiệu cũng như chuẩn bị cho các ứng dụng nâng cao trong lĩnh vực truyền thông.
12.1.1 Cơ sở kiến thức
Phân phối chuẩn (Gaussian), histogram của dữ liệu, hàm tự tương quan (auto- correlation function), hàm mật độ xác suất (probability density function).
12.1.2 Yêu cầu
Sinh viên sử dụng các hàm của MATLAB ( bao gồm randn, plot, hist, trapz, conv, flipud, chol, repmat, fft, fftshift, mean) để thực hiện các bước thực hành:
1. Vẽ hàm mật độ xác suất (probability density function) của phân phối Gaussian với các đặc tính thống kê bao gồm kỳ vọng µ = 0 và phương sai σ^2 = 2.
2. Tạo N = 100000 mẫu (X1, . . . , XN ) theo phân phối Gaussian với kỳ vọng µ = 0 và phương sai σ^2 = 2. Từ N mẫu, kiểm tra ngược lại kỳ vọng và phương
255


## Trang 267
<a id="p267"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
sai bằng thực nghiệm sử dụng công thức:
µ =
X1 + . . . + XN
N
, (12.1)
σ^2 =
N
i=1
(Xi − µ)^2
N
. (12.2)
3. Vẽ hàm mật độ xác suất theo thực nghiệm và lý thuyết. Nhận xét kết quả thực nghiệm và lý thuyết bằng cách thay đổi giá trị N ∈ {10^2, 10^3, 10^4, 10^5, 10^6}.
4. Tìm hiểu về hàm tự tương quan và tính giá trị tự tương quan với N mẫu dữ liệu
Gaussian. Vẽ kết quả.
5. Sinh mẫu dữ liệu theo phân phối Gaussian và vẽ hàm mật độ phổ công suất.
12.1.3 Mã nguồn tham khảo và một số kết quả
Sinh viên sử dụng phần mềm MATLAB để thực thi chương trình. Lưu ý kết quả có thể không giống hoàn toàn với các yêu cầu đề ra, sinh viên phải tùy chỉnh.
Mã nguồn mô phỏng nhiễu Gaussian
1 clc; clear; close all;
2 L=100000; %Sample length for the random signal
3 mu=0;
4 sigma=2;
5 X=sigma*randn(L,1)+mu;
6 figure();
7 subplot(2,2,1)
8 plot(X);
9 title([’Gaussian noise : \mu_x=’,num2str(mu),’ \sigma^2=’, num2str(sigma^2)])
10 xlabel(’Samples’)
11 ylabel(’Sample Values’)
12 grid on;
13 %Plot Gaussian distribution
14 subplot(2,2,2)
15 n=100; %number of histrogram bins
16 [f,x]=hist(X,n);
17 bar(x,f/trapz(x,f)); hold on;
18 %Theoretical PDF of Gaussian Random Variable
19 g=(1/(sqrt(2*pi)*sigma))*exp(-((x-mu).^2)/(2*sigma^2));
20 plot(x,g);hold off; grid on;
21 title(’Theoretical PDF and Simulated PDF of Gaussian Noise’);
22 legend(’Histogram’,’Theoretical PDF’);
23 xlabel(’Bins’);
256


![ce-lec trang 267](../assets/ce-lec/p0267.webp)


## Trang 268
<a id="p268"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
24 ylabel(’PDF f_x(x)’);
25 %Compute the auto-correlation function
26 Rxx=1/L*conv(flipud(X),X);
27 lags=(-L+1):1:(L-1);
28 subplot(2,2,3);
29 plot(lags,Rxx);
30 title(’Auto-correlation Function of Gaussian noise’);
31 xlabel(’Lags’)
32 ylabel(’Correlation’)
33 grid on;
34 %Plot PSD
35 L = 1000;
36 N = 1024;
37 MU=mu*ones(1,N);
38 Cxx=(sigma^2)*diag(ones(N,1));
39 R = chol(Cxx);
40 z = repmat(MU,L,1) + randn(L,N)*R;
41 Z = 1/sqrt(N)*fft(z,[],2);
42 Pzavg = mean(Z.*conj(Z));
43 normFreq=[-N/2:N/2-1]/N;
44 Pzavg=fftshift(Pzavg);
45 subplot(2,2,4);
46 plot(normFreq,10*log10(Pzavg),’r’);
47 axis([-0.5 0.5 0 10]); grid on;
48 ylabel(’Power Spectral Density (dB/Hz)’);
49 xlabel(’Normalized Frequency’);
50 title(’PSD of Gaussian noise’);
Một số kết quả sinh ra từ đoạn mã nguồn trên như sau:
0 2 4 6 8 10
10^4
-10
-8
-6
-4
-2
0
2
4
6
8
10
x
= 0, 2 = 4
-8 -6 -4 -2 0 2 4 6 8
0
0.02
0.04
0.06
0.08
0.1
0.12
0.14
0.16
0.18
0.2
x
(x)
Histogram
Hình 12.1: Tín hiệu nhiễu Gaussian trong miền thời gian; Histogram và hàm mật độ xác suất lý thuyết của nhiễu Gaussian
257


![ce-lec trang 268](../assets/ce-lec/p0268.webp)


## Trang 269
<a id="p269"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
-1 -0.5 0 0.5 1
10^5
-0.5
0
0.5
1
1.5
2
2.5
3
3.5
4
4.5
-0.5 0 0.5
0
1
2
3
4
5
6
7
8
9
10
Hình 12.2: Hàm tự tương quan của nhiễu Gaussian và Phổ công suất (PSD) của nhiễu
Gaussian.
12.2 Xây dựng hệ thống truyền thông sử dụng điều chế 2-ASK
Hệ thống điều chế 2-ASK (amplitude shift keying) là một trong những sơ đồ điều chế đơn giản nhất, trong đó tín hiệu nhị phân được ánh xạ trực tiếp sang các mức biên độ khác nhau của sóng mang. Trong trường hợp cơ bản, bit ’0’ được ánh xạ thành mức biên độ bằng không, trong khi bit ‘1’ được ánh xạ thành một biên độ dương cố định A. Việc gán nhãn nhị phân này tương ứng với ánh xạ từ không gian
Hamming {0, 1} sang tập biên độ {0, A}, trong đó khoảng cách Hamming giữa hai mã nhị phân phản ánh độ khác biệt tối thiểu để nhận dạng tín hiệu tại bộ thu. Hệ thống như vậy được thiết kế trong không gian Hamming nhằm tối ưu hóa khả năng phân biệt tín hiệu trong môi trường nhiễu.
Phương trình sóng mang trong 2-ASK có dạng hàm điều hòa s(t) = A sin(2πfct) khi bit đầu vào là ‘1’ và bằng 0 khi bit là ‘0’, với fc là tần số sóng mang và Tb là chu kỳ bit. Trong môi trường lý tưởng không có nhiễu, tín hiệu nhận được tại bộ thu sẽ giữ nguyên dạng và có thể được giải điều chế thông qua so sánh với một ngưỡng cố định (thường là A/2). Tuy nhiên, trong thực tế, tín hiệu truyền qua kênh thường bị ảnh hưởng bởi nhiễu trắng Gaussian (AWGN), làm cho tín hiệu nhận được trở thành r(t) = s(t) + n(t), trong đó n(t) là nhiễu có phân phối chuẩn N(0, N0/2).
Để giải điều chế trong điều kiện này, hệ thống sử dụng bộ phát hiện tín hiệu dựa trên so sánh mức biên độ với ngưỡng quyết định tối ưu, cho phép ước lượng bit gốc với xác suất lỗi nhỏ nhất. Phân tích xác suất lỗi bit (BER) cho 2-ASK trong kênh
AWGN cho thấy hiệu suất phụ thuộc vào tỷ số tín hiệu trên nhiễu Eb/N0
, và được
biểu diễn qua hàm erfc. So với truyền dẫn lý tưởng (không có nhiễu), BER trong thực tế luôn lớn hơn 0 và phụ thuộc vào biên độ truyền cũng như mức nhiễu nền.
258


![ce-lec trang 269](../assets/ce-lec/p0269.webp)


## Trang 270
<a id="p270"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
12.2.1 Cơ sở kiến thức
Bên phát: Kiến trúc bộ phát bao gồm dữ liệu nhị phân, sóng mang, điều chế
2-ASK, không gian Hamming, gán nhãn nhị phân.
Bên thu: Kiến trúc bộ thu bao gồm cơ chế hoạt động và vai trò của bộ lọc phối hợp trong việc phát hiện tín hiệu. Giải điều chế tín hiệu 2-ASK. Khái niệm BER,
SNR, và công thức tính BER lý thuyết cho 2-ASK.
12.2.2 Yêu cầu
Sinh viên sử dụng hàm của MATLAB (bao gồm sin, ones, zeros, randn, plot, conv, flip, mean, sum, length, log10, semilogy) để thực hiện các bước thực hành:
1. Định nghĩa chu kỳ bit Tb
, tần số sóng mang fc
, định nghĩa sóng mang c =
2
Tb
sin(2πfct). Vẽ sóng mang.
2. Sinh N mẫu dữ liệu nhị phân. Vẽ giá trị của các mẫu dữ liệu và vẽ các mẫu dữ liệu nhị phân với chu kỳ bit Tb
.
3. Thực hiện gán nhãn nhị phân và điều chế tín hiệu 2-ASK.
4. Vẽ tín hiệu điều chế và so sánh với lý thuyết.
5. Thực hiện thêm nhiễu Gaussian. Vẽ và quan sát tín hiệu sau khi điều chế dưới tác dụng của nhiễu Gaussian.
6. Cài đặt bộ lọc phối hợp bao gồm Thiết kế bộ lọc phối hợp phù hợp với sóng mang và chu kỳ bit đã thiết lập. Sau đó, áp dụng bộ lọc lên tín hiệu đầu vào
(có và không có nhiễu).
7. Hiển thị kết quả thu không nhiễu bao gồm truyền tín hiệu 2-ASK không nhiễu qua bộ lọc phối hợp. Sau đó, hiển thị tín hiệu sau lọc và thực hiện giải điều chế để khôi phục tín hiệu.
8. Thu tín hiệu có nhiễu bao gồm truyền tín hiệu 2-ASK có nhiễu Gaussian trắng
(AWGN) qua bộ lọc phối hợp. Hiển thị tín hiệu đầu ra và giải điều chế bằng phương pháp ML.
9. Tăng số bit truyền thông tin, Phân tích BER theo SNR bao gồm thay đổi SNR, tăng số lượng bit truyền, tính BER thực nghiệm. Vẽ đồ thị biểu diễn BER thực nghiệm theo SNR.
10. So sánh với lý thuyết bao gồm xây dựng công thức tính BER lý thuyết (sinh viên cần xem lại các bài giảng đã học để xây dựng). Vẽ đồ thị BER lý thuyết và so sánh với thực nghiệm (trên cùng biểu đồ). Cuối cùng, sinh viên cần nhận xét kết quả lý thuyết và mô phỏng.
259


## Trang 271
<a id="p271"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
12.2.3 Mã nguồn tham khảo và một số kết quả
Sinh viên sử dụng phần mềm MATLAB để thực thi chương trình mã nguồn sau.
Lưu ý nếu kết quả có thể không giống hoàn toàn với các yêu cầu đề ra, sinh viên phải biết cách tùy chỉnh.
Mã nguồn mô phỏng quá trình điều chế và giải điều chế biên độ (ASK) với nhiễu Gaussian
1 clc; clear all; close all;
2 %GENERATE CARRIER SIGNAL
3 Tb=1; fc=10;
4 t=0:Tb/100:1;
5 c=sqrt(2/Tb)*sin(2*pi*fc*t);
6 %generate message signal
7 N=8;
8 m=rand(1,N);
9 t1=0;t2=Tb
10 for i=1:N
11 t=[t1:.01:t2]
12 if m(i)>0.5
13 m(i)=1;
14 m_s=ones(1,length(t));
15 else
16 m(i)=0;
17 m_s=zeros(1,length(t));
18 end
19 message(i,:)=m_s;
20 %product of carrier and message
21 ask_sig(i,:)=c.*m_s + randn(1,101);
22 t1=t1+(Tb+.01);
23 t2=t2+(Tb+.01);
24 %plot the message and ASK signal
25 subplot(5,1,2);
26 axis([0 N -2 2]);
27 plot(t,message(i,:),’r’);
28 title(’message signal’);
29 xlabel(’t--->’);
30 ylabel(’m(t)’);
31 grid on
32 hold on
33 subplot(5,1,4);
34 plot(t,ask_sig(i,:));
35 title(’ASK signal’);
260


![ce-lec trang 271](../assets/ce-lec/p0271.webp)


## Trang 272
<a id="p272"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
36 xlabel(’t--->’);
37 ylabel(’s(t)’);
38 grid on
39 hold on
40 end
41 hold off
42 %Plot the carrier signal and input binary data
43 subplot(5,1,3);
44 plot(t,c);
45 title(’carrier signal’);
46 xlabel(’t--->’);
47 ylabel(’c(t)’);
48 grid on
49 subplot(5,1,1);
50 stem(m);
51 title(’binary data bits’);
52 xlabel(’n--->’);
53 ylabel(’b(n)’);
54 grid on
55 %=========================================
56 % ASK Demodulation
57 t1=0;t2=Tb
58 for i=1:N
59 t=[t1:Tb/100:t2]
60 %correlator
61 x=sum(c.*ask_sig(i,:));
62 %decision device
63 if x>0
64 demod(i)=1;
65 else
66 demod(i)=0;
67 end
68 t1=t1+(Tb+.01);
69 t2=t2+(Tb+.01);
70 end
71 %plot demodulated binary data bits
72 subplot(5,1,5);stem(demod);
73 title(’ASK demodulated signal’);
74 xlabel(’n--->’);
75 ylabel(’b(n)’);
76 grid on
261


![ce-lec trang 272](../assets/ce-lec/p0272.webp)


## Trang 273
<a id="p273"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
Một số kết quả sinh ra từ đoạn mã nguồn trên như sau:
0 1 2 3 4 5 6 7 8
t (giây)
-2
0
2
m(t)
0 1 2 3 4 5 6 7 8 9
t (giây)
-5
0
5
s(t)
7 7.2 7.4 7.6 7.8 8 8.2
t (giây)
-2
0
2
c(t)
Sóng mang (carrier signal)
0
0.5
1
b(n)
1 2 3 4 5 6 7 8
0
0.5
1
b(n)
1 2 3 4 5 6 7 8
Hình 12.3: Quá trình điều chế và giải điều chế biên độ (ASK) với nhiễu Gaussian.
12.3 Xây dựng hệ thống truyền thông sử dụng điều chế m-PSK
Trong thiết kế hệ thống thông tin số, việc hiểu rõ khái niệm điều chế m-PSK
(m-ary Phase Shift Keying) là nền tảng để tối ưu hiệu suất truyền dẫn. Người thiết kế cần lựa chọn số mức điều chế m (ví dụ: 2, 4, 8, 16) phù hợp với yêu cầu về băng thông, tốc độ dữ liệu và chất lượng tín hiệu, vì giá trị m càng lớn thì tốc độ truyền dữ liệu càng tăng nhưng độ nhạy với nhiễu cũng cao hơn. Đồng thời, cần nắm vững cách xây dựng và phân tích các thành phần của hệ thống phát và thu tín hiệu m-PSK, bao gồm khối sinh chuỗi bit nhị phân, ánh xạ bit sang pha, tạo sóng mang, cũng như các khối giải điều chế và giải mã ở phía thu. Việc hiểu mối liên hệ giữa không gian Hamming, cách gán nhãn nhị phân và sơ đồ chòm sao điều chế giúp tối ưu hóa khả năng chống lỗi, đặc biệt khi kết hợp với kỹ thuật Gray coding để giảm xác suất lỗi bit. Cuối cùng, cần so sánh tín hiệu lý thuyết và tín hiệu thực tế trong môi trường thông qua các chỉ số SER (Symbol Error Rate) và BER (Bit
Error Rate), từ đó đánh giá ảnh hưởng của nhiễu, méo và các yếu tố kênh truyền để tinh chỉnh hệ thống đạt hiệu suất mong muốn.
12.3.1 Cơ sở kiến thức
Các kiến thức cơ bản về điều chế m-PSK, sóng mang, tín hiệu số, khoảng cách
Hamming, chòm sao điều chế, nhiễu trắng Gaussian (AWGN).
262


![ce-lec trang 273](../assets/ce-lec/p0273.webp)


## Trang 274
<a id="p274"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
12.3.2 Yêu cầu
Sinh viên sử dụng hàm của MATLAB (bao gồm randi, bi2de, conv, flip, randn, plot, mean, sum, length, log10, semilogy) để thực hiện các bước thực hành:
1. Sinh chuỗi bit ngẫu nhiên: Tiến hành tạo ra dữ liệu nguồn cho hệ thống truyền dẫn là chuỗi bit nhị phân ngẫu nhiên dài N.
2. Gán nhãn nhị phân: Chuyển đổi chuỗi bit thành các ký hiệu (symbol) chuẩn bị cho bước điều chế. Cụ thể, nhóm các bit thành từng cụm có độ dài k = log2 m.
Sau đó, anh xạ các nhóm bit vào vị trí trong chòm sao m-PSK (các pha tương ứng).
3. Đưa lên sóng mang: Đưa các ký hiệu đã gán nhãn vào tín hiệu sóng mang điều chế để truyền đi bằng cách sử dụng công thức điều chế pha sk(t) = A cos (2πfct + θk) , (12.3) trong đó θk = 2πk
M
là pha tương ứng với ký hiệu thứ k; A là biên độ sóng mang;
fc
là tần số sóng mang (Hz); và t là thời gian. Sau đó, sinh viên viết mã nguồn tạo ra dạng sóng truyền theo thời gian.
4. Thêm nhiễu AWGN vào sóng truyền: Mô phỏng kênh truyền trong thực tế, nơi tín hiệu bị ảnh hưởng bởi nhiễu. Cụ thể, sinh viên thêm nhiễu Gaussian trắng
(AWGN) vào tiến hiệu điều chế. Ngoài ra, sinh viên có thể điều chỉnh mức nhiễu dựa trên SNR (Signal-to-Noise Ratio).
5. Giải điều chế m-PSK: Mục đích của bước này là chuyển tín hiệu thu được (bị ảnh hưởng bởi nhiễu và pha) thành các ký hiệu ban đầu bao gồm hhận tín hiệu từ kênh truyền và giải mã tín hiệu.
6. Tính toán BER (SER) lý thuyết và mô phỏng: Vẽ đồ thị tỉ lệ lỗi theo lý thuyết và thực nghiệm theo SNR (trên cùng biểu đồ). Sau đó, sinh viên rút ra nhận xét về kết quả đạt được.
12.3.3 Mã nguồn tham khảo và một số kết quả
Mã nguồn sau đây mô phỏng hệ thống QPSK. Sinh viên sử dụng phần mềm
MATLAB để thực thi chương trình mã nguồn sau. Lưu ý nếu kết quả có thể không giống hoàn toàn với các yêu cầu đề ra, sinh viên phải biết cách tùy chỉnh.
263


## Trang 275
<a id="p275"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
Mã nguồn mô phỏng hệ thống QPSK
1 % QPSK modulation and demodulation with BER simulation
2 clear; clc; close all;
3 M = 4; % QPSK
4 k = log2(M); % Bits per symbol
5 Tb = 1; % Bit period
6 Ts = k * Tb; % Symbol period
7 Rs = 1 / Ts; % Symbol rate
8 f = 2 * Rs; % Carrier frequency
9 num_samples = 100; % Number of samples per symbol
10
11 t = Ts * (0:1/num_samples:1-1/num_samples);
12 carrier_signal = @(phase) cos(2 * pi * f * t + phase);
13
14 % Display carrier signals
15 phases = 2 * pi * (0:M-1) / M;
16 figure;
17 hold on;
18 for i = 1:M
19 plot(t, carrier_signal(phases(i)));
20 end
21 title(’Carrier signals for QPSK’);
22 xlabel(’Time (s)’);
23 ylabel(’Amplitude’);
24 legend(arrayfun(@(x) sprintf(’Phase = %.2f rad’, x), phases,
’UniformOutput’, false));
25 grid on;
26 hold off;
27
28 len_bits = 500;
29 bits = randi([0 1], 1, len_bits);
30 num_symbols = floor(len_bits / k);
31 bits = bits(1:num_symbols * k);
32 bit_pairs = reshape(bits, k, []).’;
33
34 % Gray mapping
35 gray_map = containers.Map({’00’, ’01’, ’11’, ’10’}, ...
36 {0, pi/2, pi, 3*pi/2});
37
38 % Generate data
39 symbol_phases = zeros(1, num_symbols);
40 for i = 1:num_symbols
41 key = sprintf(’%d%d’, bit_pairs(i,1), bit_pairs(i,2));
264


![ce-lec trang 275](../assets/ce-lec/p0275.webp)


## Trang 276
<a id="p276"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
42 symbol_phases(i) = gray_map(key);
43 end
44
45 % Modulate
46 modulation = [];
47 for i = 1:num_symbols
48 modulation = [modulation, carrier_signal(symbol_phases(i)
)];
49 end
50 t_sequence = 0:(Ts/num_samples):(num_symbols*Ts - Ts/
num_samples);
51
52 % Plot modulated signal
53 figure;
54 plot(t_sequence, modulation);
55 title(’QPSK Modulated Signal’);
56 xlabel(’Time (s)’);
57 ylabel(’Amplitude’);
58 grid on;
59
60 % Add AWGN
61 mu = 0;
62 No = 10;
63 noise = sqrt(No/2) * randn(1, length(modulation));
64 r_t = modulation + noise;
65
66 % Plot noisy signal
67 figure;
68 plot(t_sequence, r_t);
69 title(’QPSK Modulated Signal with AWGN’);
70 xlabel(’Time (s)’);
71 ylabel(’Amplitude’);
72 grid on;
73
74 % Demodulation
75 gray_map_inv = containers.Map({0, pi/2, pi, 3*pi/2}, ...
76 {[0 0], [0 1], [1 1], [1 0]});
77 demod_bits = [];
78 reference_carriers = containers.Map(’KeyType’, ’double’, ’
ValueType’, ’any’);
79 for p = phases
80 reference_carriers(p) = carrier_signal(p);
81 end
265


![ce-lec trang 276](../assets/ce-lec/p0276.webp)


## Trang 277
<a id="p277"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
82
83 for i = 1:num_symbols
84 symbol = r_t((i-1)*num_samples+1:i*num_samples);
85 max_corr = -Inf;
86 best_phase = 0;
87 for p = phases
88 ref = reference_carriers(p);
89 corr = trapz(symbol .* ref);
90 if corr > max_corr
91 max_corr = corr;
92 best_phase = p;
93 end
94 end
95 demod_bits = [demod_bits, gray_map_inv(best_phase)];
96 end
97
98 % Plot original and demodulated bits
99 demo_bit = repelem(demod_bits, num_samples);
100 y_bit = repelem(bits(1:length(demod_bits)), num_samples);
101 x_bit = Tb * (0:length(y_bit)-1) / num_samples;
102
103 figure;
104 stairs(x_bit, y_bit);
105 title(’Original Bit Sequence’);
106 ylim([-0.2, 1.2]);
107 grid on;
108
109 figure;
110 stairs(x_bit, demo_bit);
111 title(’Demodulated Bit Sequence’);
112 ylim([-0.2, 1.2]);
113 grid on;
114
115 % Compute BER
116 P_b = sum(demod_bits ~= bits(1:length(demod_bits))) / length(
demod_bits) * 100;
117 fprintf(’BER: %.2f%%\n’, P_b);
118
119 Eb = trapz(modulation(1:num_samples).^2) / k;
120 Eb_No_db = linspace(-10, 4, 100);
121 BER_sim = zeros(size(Eb_No_db));
122
266


![ce-lec trang 277](../assets/ce-lec/p0277.webp)


## Trang 278
<a id="p278"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
123 reference_carriers = containers.Map(’KeyType’, ’double’, ’
ValueType’, ’any’);
124 for p = phases
125 reference_carriers(p) = carrier_signal(p);
126 end
127
128 for idx = 1:length(Eb_No_db)
129 Eb_No = 10^(Eb_No_db(idx)/10);
130 No_i = Eb / Eb_No;
131 noise = sqrt(No_i/2) * randn(1, length(modulation));
132 r_t = modulation + noise;
133
134 demod_bits = [];
135 for i = 1:num_symbols
136 symbol = r_t((i-1)*num_samples+1:i*num_samples);
137 max_corr = -Inf;
138 best_phase = 0;
139 for p = phases
140 ref = reference_carriers(p);
141 corr = trapz(symbol .* ref);
142 if corr > max_corr
143 max_corr = corr;
144 best_phase = p;
145 end
146 end
147 demod_bits = [demod_bits, gray_map_inv(best_phase)];
148 end
149
150 BER_sim(idx) = sum(demod_bits ~= bits(1:length(demod_bits
))) / length(demod_bits);
151 end
152
153 % ====== BER======
154 Eb_No = 10.^(Eb_No_db/10);
155 BER_theory = 0.5 * erfc(sqrt(Eb_No));
156 figure;
157 semilogy(Eb_No_db, BER_theory, ’LineWidth’, 2); hold on;
158 semilogy(Eb_No_db, BER_sim, ’.’, ’MarkerSize’, 10);
159 xlabel(’$E_b/N_0$ (dB)’, ’Interpreter’, ’latex’);
160 ylabel(’BER’);
161 title(’BER vs $E_b/N_0$ for QPSK’);
162 legend(’Theoretical BER’, ’Simulated BER’);
163 grid on;
267


![ce-lec trang 278](../assets/ce-lec/p0278.webp)


## Trang 279
<a id="p279"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
Một số kết quả sinh ra từ đoạn mã nguồn trên như sau
0 0.05 0.1 0.15 0.2 0.25 0.3 0.35 0.4
-0.5
-0.4
-0.3
-0.2
-0.1
0
0.1
0.2
0.3
0.4
0.5
Pha = 0.00 rad
Pha = 1.57 rad
Pha = 3.14 rad
Pha = 4.71 rad
Hình 12.4: Sóng mang QPSK
Hình 12.5: Quá trình điều chế QPSK.
268


![ce-lec trang 279](../assets/ce-lec/p0279.webp)


## Trang 280
<a id="p280"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
-10 -8 -6 -4 -2 0 2 4
10^(-2)
10^(-1)
b
/N
0
cho QPSK
Hình 12.6: Tỉ lệ lỗi Bit hệ thống điều chế tín hiệu QPSK
12.4 Mô phỏng biểu đồ mắt
Trong lĩnh vực truyền thông số, biểu đồ mắt là một công cụ trực quan quan trọng giúp đánh giá chất lượng tín hiệu. Đồ thị này cho phép quan sát các đặc trưng như độ mở của mắt, can nhiễu giữa các ký hiệu, jitter thời gian và độ méo dạng tín hiệu.
Một đồ thị mắt càng mở rộng chứng tỏ tín hiệu càng ít bị méo và khả năng phân biệt các ký hiệu càng cao, phản ánh hiệu quả truyền thông tốt hơn.
Để hiểu rõ hơn về ảnh hưởng của các bộ lọc định hình xung, đặc biệt là bộ lọc cốt nâng (raised cosine filter), ta tiến hành thực hành vẽ đồ thị mắt với các hệ số cuốn khác nhau. Thông số hệ số cuốn điều chỉnh mức độ mở rộng của phổ tần, từ đó ảnh hưởng đến mức độ giao thoa giữa các ký hiệu. Khi hệ số cuốn thấp, xung có phổ hẹp hơn nhưng kéo dài về thời gian, dẫn đến khả năng nhiễu liên ký hiệu cao hơn. Ngược lại, hệ số cuốn cao giúp giảm nhiễu liên ký hiệu nhưng mở rộng phổ tần, gây chiếm băng thông nhiều hơn. Qua quá trình thực hành và phân tích đồ thị mắt tương ứng với từng hệ số cuốn, ta có thể quan sát rõ sự thay đổi về độ mở mắt, mức jitter và nhiễu liên ký hiệu. Từ đó, sinh viên có thể quan sát và kết luận về việc lựa chọn thông số bộ lọc phù hợp để tối ưu hóa hiệu suất của hệ thống truyền thông số, cân bằng giữa hiệu quả sử dụng băng thông và độ tin cậy của tín hiệu nhận được.
12.4.1 Cơ sở kiến thức
Biểu đồ mắt, bộ lọc cos nâng, bộ lọc RRC.
269


![ce-lec trang 280](../assets/ce-lec/p0280.webp)


## Trang 281
<a id="p281"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
12.4.2 Yêu cầu
Sinh viên sử dụng các hàm của MATLAB ( bao gồm rand, randi, randn, abs, real, imag, mean, sum, find, pi, sin, cos, conv, reshape, filter, plot, xlabel, ylabel, title, grid, axis) để thực hiện các bước thực hành:
1. Khởi tạo và tạo chuỗi nhị phân QPSK: Tạo tín hiệu ngẫu nhiên có pha và biên độ ±1 (QPSK). Dữ liệu này sẽ được truyền qua bộ lọc để mô phỏng một hệ thống truyền số.
2. Thiết kế bộ lọc: Đầu tiên, thiết kế bộ lọc cốt nâng (raised cosine) với hai hệ số cuốn để so sánh. Bộ lọc giúp giảm méo và nhiễu liên ký hiệu, chuẩn bị cho bước lọc tín hiệu.
x(t) =
sin(πt/T)
πt/T
cos(απt/T))
1 − (απt/T)^2
. (12.4)
Thiết kế bộ lọc root raised cosine
p(t) =
1
√
T
sin πt(1−α)
T
+ 4αt
T
cos πt(1−α)
T
πt
T
1 − 4αt
T
2
. (12.5)
3. Điều chế và lọc tín hiệu: Sau khi đã khởi tạo chuỗi tín hiệu và thiết kế bộ lọc raised cosine (RC), bước tiếp theo là áp dụng bộ lọc lên tín hiệu để mô phỏng quá trình truyền dẫn qua kênh truyền lý tưởng có bộ lọc truyền.
4. Vẽ đồ thị mắt: Chia tín hiệu thành các khung thời gian nhỏ và chồng lên nhau để tạo đồ thị mắt.
5. Đọc đồ thị mắt và rút ra kết luận: Sau khi vẽ đồ thị mắt, sinh viên cần quan sát và trả lời: Đồ thị mắt mở rộng hay bị đóng? Có nhiễu ISI rõ ràng không?
Đường bao tín hiệu có dao động hay ổn định? So sánh giữa α = 0.5 và α = 1:
cái nào phù hợp hơn nếu cần tối ưu băng thông? Cái nào dễ lấy mẫu hơn?
12.4.3 Mã nguồn tham khảo và một số kết quả
Sinh viên sử dụng phần mềm MATLAB để thực thi chương trình mã nguồn sau.
Lưu ý nếu kết quả có thể không giống hoàn toàn với các yêu cầu đề ra, sinh viên phải biết cách tùy chỉnh.
270


![ce-lec trang 281](../assets/ce-lec/p0281.webp)


## Trang 282
<a id="p282"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
Đồ thị mắt
1 clc;clear; close all;
2 N = 10^4; % number of symbols
3 am = 2*(rand(1,N)>0.5)-1 + 1i*(2*(rand(1,N)>0.5)-1); % generating random binary sequence
4 fs = 10; % sampling frequency in Hz
5 % defining the sinc filter
6 sincNum = sin(pi*[-fs:1/fs:fs]); % numerator of the sinc function
7 sincDen = (pi*[-fs:1/fs:fs]); % denominator of the sinc function
8 sincDenZero = find(abs(sincDen) < 10^-10);
9 sincOp = sincNum./sincDen;
10 sincOp(sincDenZero) = 1; % sin(pix/(pix) =1 for x =0
11 % raised cosine filter
12 alpha = 0.5;
13 cosNum = cos(alpha*pi*[-fs:1/fs:fs]);
14 cosDen = (1-(2*alpha*[-fs:1/fs:fs]).^2);
15 cosDenZero = find(abs(cosDen)<10^-10);
16 cosOp = cosNum./cosDen;
17 cosOp(cosDenZero) = pi/4;
18
19 gt_alpha5 = sincOp.*cosOp;
20
21 alpha = 1;
22 cosNum = cos(alpha*pi*[-fs:1/fs:fs]);
23 cosDen = (1-(2*alpha*[-fs:1/fs:fs]).^2);
24 cosDenZero = find(abs(cosDen)<10^-10);
25 cosOp = cosNum./cosDen;
26 cosOp(cosDenZero) = pi/4;
27 gt_alpha1 = sincOp.*cosOp;
28
29 % upsampling the transmit sequence
30 amUpSampled = [am;zeros(fs-1,length(am))];
31 amU = amUpSampled(:).’;
32
33 % filtered sequence
34 st_alpha5 = conv(amU,gt_alpha5);
35 st_alpha1 = conv(amU,gt_alpha1);
36
37 % taking only the first 10000 samples
38 st_alpha5 = st_alpha5([1:10000]);
39 st_alpha1 = st_alpha1([1:10000]);
271


![ce-lec trang 282](../assets/ce-lec/p0282.webp)


## Trang 283
<a id="p283"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
40
41 st_alpha5_reshape = reshape(st_alpha5,fs*2,N*fs/20).’;
42 st_alpha1_reshape = reshape(st_alpha1,fs*2,N*fs/20).’;
43
44 close all
45 figure;
46 plot([0:1/fs:1.99],real(st_alpha5_reshape).’,’b’);
47 title(’eye diagram with alpha=0.5’);
48 xlabel(’time’)
49 ylabel(’amplitude’)
50 grid on
51
52 figure;
53 plot([0:1/fs:1.99],real(st_alpha1_reshape).’,’b’);
54 title(’eye diagram with alpha=1’)
55 xlabel(’time’)
56 ylabel(’amplitude’)
57 grid on
Một số kết quả sinh ra từ đoạn mã nguồn trên như sau:
Hình 12.7: Sơ đồ mắt của tín hiệu sau lọc raised cosine với hệ số roll-off α = 0.5.
272


![ce-lec trang 283](../assets/ce-lec/p0283.webp)


## Trang 284
<a id="p284"></a>

CHƯƠNG 12. CÁC BÀI TẬP THỰC HÀNH
Hình 12.8: Sơ đồ mắt của tín hiệu sau lọc raised cosine với hệ số roll-off α = 1.
273


![ce-lec trang 284](../assets/ce-lec/p0284.webp)


## Trang 285
<a id="p285"></a>

TÀI LIỆU THAM KHẢO
[BHS17] Emil Bj¨
ornson, Jakob Hoydis and Luca Sanguinetti. “Massive MIMO networks: Spectral, energy, and hardware efficiency”. Foundations and
Trends® in Signal Processing 11.3-4 (2017), pages 154–655.
[Ibe17] Oliver C Ibe. Fundamentals of data communication networks. John
Wiley & Sons, 2017.
[Nai02] B Somanathan Nair. Digital electronics and logic design. PHI Learning
Pvt. Ltd., 2002.
[PS01] John G. Proakis and Masoud Salehi. Communication Systems Engineering.
Second. Prentice-Hall, august 2001.
[PS07] John G Proakis and Masoud Salehi. Fundamentals of communication systems. Pearson Education India, 2007.
[TV05] David Tse and Pramod Viswanath. Fundamentals of wireless communication.
Cambridge university press, 2005.
[Wee21] Ernest Weekley. An etymological dictionary of modern English. J. Murray,
1921.
[Wha+24] Jay Whang, Alliot Nagle, Anish Acharya, Hyeji Kim and Alexandros
G Dimakis. “Neural distributed source coding”. IEEE Journal on Selected
Areas in Information Theory 5 (2024), pages 493–508.
274


## Trang 286
<a id="p286"></a>

TÀI LIỆU THAM KHẢO
275
