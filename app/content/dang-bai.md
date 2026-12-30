<!--
Gom câu tính toán và bài tập theo dạng, dùng cho Luyện tập → Theo dạng hay thi.

# mã môn                      bắt đầu một môn
gộp đề: a b, c d              các bộ đề là cùng một đề (hoặc cùng một nguồn), chỉ tính một lần; mỗi nhóm cách nhau bằng dấu phẩy
bỏ đề: a                      bộ đề không tính khi xếp hạng
## Tên dạng | ch02 1 2        chương và số thứ tự "Dạng N" trong bài học (có thể bỏ số, có thể ghi nhiều chương cách bằng dấu phẩy)
> một câu tả dạng
câu: mã, bỏ phần q-<môn>-     dùng * thay chuỗi bất kỳ, a..b cho một dãy số liền nhau, dấu trừ ở đầu để loại câu

Mỗi câu chỉ nằm trong một dạng. Câu không có ở đây là câu lý thuyết, gom theo chương.
Thứ hạng do build-data.mjs tính từ số đề thi thật có dạng đó, không ghi tay ở đây.
-->

# ce

## Dung lượng kênh Shannon | ch01 1 2 3
> Cho băng thông và SNR, tính tốc độ tối đa; hoặc làm ngược lại để tìm băng thông, SNR tối thiểu.
câu: bt01-1..6 lec-BT1.1..4 lec-BT1.7 lec-BT1.8 quiz-c1-08..10

## Công suất nhiễu và tỷ số tín hiệu trên nhiễu | ch07, ch10 6
> Tính công suất nhiễu từ mật độ phổ N₀ và băng thông, đổi SNR sang dB.
câu: exam-ck20241-413836 exam-ck20241-39e exam-ck20232-x-snr-2pam

## Tín hiệu năng lượng hay công suất | ch02 1 2
> Phân loại tín hiệu rồi tính năng lượng hoặc công suất trung bình.
câu: bt01-8 bt01-10..13 exam-gk20231-d1-04 exam-gk20231-d1-05 exam-gk20231-d2-03 exam-gk20231-d2-04 lec-BT2.2 lec-BT2.7 lec-BT2.9 ontap-I.3 quiz-c2-07 quiz-c2-10 quiz-c2-12 quiz-c2-14 quiz-c2-15

## Vẽ tín hiệu sau phép dịch, lật, co giãn | ch02 3
> Vẽ x(at + b) từ đồ thị của x(t), hoặc nhìn hình để viết lại theo x(t).
câu: bt01-14 bt01-15 exam-gk20231-d1-06 exam-gk20231-d2-06 lec-BT2.3

## Định lý lấy mẫu Nyquist | ch02 4
> Tìm tần số lớn nhất, tính tần số hoặc chu kỳ lấy mẫu, chỉ ra tần số bị chồng phổ.
câu: bt01-9 bt01-22 exam-ck20231-fe0658 exam-ck20231-bdb9f2 exam-ck20232-60f737 exam-gk20231-d2-10 lec-BT2.4 lec-BT3.6 quiz-c2-05 quiz-c2-09 quiz-c2-13 quiz-c2-17

## Tích chập và biến đổi Fourier | ch02 5
> Tích chập hai xung, tính phổ của các tín hiệu cơ bản.
câu: exam-gk20231-d1-07 exam-gk20231-d2-07 lec-8.1 lec-8.2 quiz-c2-11

## Biến ngẫu nhiên Gauss và quá trình ngẫu nhiên | ch02 6, ch05 6, ch04 5
> Kỳ vọng, phương sai của phép biến đổi tuyến tính; tổng hai biến độc lập; kiểm tra ergodic.
câu: bt02b-2 bt02b-4 bt02b-5 exam-ck20241-7daab exam-ck20241-9d7bc8 exam-ck20241-557841 lec-BT5.4 lec-2.13 lec-2.20 ontap-I.4 ontap-I.22 quiz-c7-06 quiz-c7-07

## Vẽ dạng sóng, gán nhãn, tính tốc độ ký hiệu | ch03 1 2 3 5
> Từ chuỗi bit và chùm tín hiệu, tính k, T, R rồi vẽ dạng sóng truyền đi.
câu: bt01-16..19 bt01-21 bt05-6 exam-gk20231-d1-09 exam-gk20231-d2-09 lec-BT3.1..3 lec-BT3.5 lec-BT6.5 quiz-c2-08 quiz-c3-01 quiz-c3-02 quiz-c3-09 quiz-c3-14 exam-chua-de-x-cycle

## Khoảng cách Hamming | ch03 4
> Đếm số vị trí khác nhau giữa hai chuỗi bit, làm việc trong không gian Hamming.
câu: bt01-20 bt01-23 exam-gk20231-d1-08 exam-gk20231-d2-08 lec-BT3.4 lec-BT3.7 quiz-c3-08 quiz-c3-12 quiz-c3-13

## Cơ sở trực chuẩn, véc-tơ tín hiệu, tính Es và Eb | ch04 1 2 3 4
> Tìm cơ sở, viết tín hiệu thành véc-tơ, vẽ không gian tín hiệu rồi tính năng lượng.
câu: bt02-1..11 bt02-13 exam-ck20241-fc3285 ontap-III lec-BT4.4 lec-BT4.5 lec-BT4.8 quiz-c4-01..04 quiz-c4-06 quiz-c4-08 quiz-c4-14

## Quyết định ML, MAP và vùng Voronoi | ch05 1 2 3 4 5
> Vẽ vùng quyết định, xác định tín hiệu bộ thu chọn, tính xác suất hậu nghiệm.
câu: bt02b-1 bt03-1..5 bt05-7 lec-BT5.5 lec-BT5.6 lec-BT6.3 quiz-c5-06 quiz-c5-09..11

## Bộ lọc phối hợp và đầu ra bộ lọc | ch06 1 2 3 4 5
> Tìm h(t), vẽ đầu ra, đọc mẫu tại t = T, dựng sơ đồ bộ thu.
câu: bt03-6..10 bt04-5 exam-chua-de-x-mf-shape exam-chua-de-3b6d0f exam-chua-de-a48bea exam-ck20232-a165e3 exam-gk20231-d2-tl lec-BT6.1 lec-BT6.2 lec-BT6.4 lec-BT6.6..8 lec-6.6 lec-6.7 lec-6.13..15

## Xác suất lỗi SER và BER | ch07 1 2 3 4 5, ch08 1 2, ch10 6, ch11 4
> Thay Eb/N0 vào công thức erfc, lập công thức cho từng chùm, so sánh hai chùm theo dB.
câu: bt02-12 bt02b-3 bt03-11..15 bt04-1 bt04-2 bt05-3 bt05-9 exam-chua-de-gk2-11 exam-chua-de-gk2-19 exam-gk20231-k2-12 exam-gk20231-k2-20 exam-ck20241-0cd592 exam-ck20241-cedc7d exam-ck20232-8d6652 lec-BT7.2..5 lec-BT10.4 lec-BT11.6 lec-8.6 lec-8.10 lec-8.11 lec-11.8 lec-11.12 lec-11.13 quiz-20251-11.13 quiz-c7-01 quiz-c7-02 quiz-c7-05 quiz-c7-08..10 ontap-I.19

## Mật độ phổ công suất | ch08 3 4 5
> Tính trung bình và phương sai của a[n], suy ra Gs(f) rồi vẽ phổ.
câu: bt04-3 bt04-4 exam-gk20231-d1-tl lec-BT8.6 lec-BT10.8 lec-8.3 lec-8.8

## Kiểm tra ISI bằng tiêu chuẩn Nyquist | ch09 1 2 4
> Kiểm tra x(iT) ở miền thời gian hoặc tổng phổ dịch ở miền tần số.
câu: bt04-6..9 bt05-4 exam-chua-de-gk2-01..03 exam-chua-de-gk2-tl exam-gk20231-k2-01..03 lec-BT9.3 lec-BT9.7..9 ontap-I.20

## Băng thông, tốc độ bit lớn nhất, hiệu suất phổ | ch09 3, ch10 1 2 3 8, ch11 1
> Liên hệ giữa Rb, k, hệ số uốn α và băng thông của PAM, ASK, PSK.
câu: bt05-1 bt05-5 bt05-8 bt05-10 exam-chua-de-gk2-08 exam-chua-de-gk2-09 exam-chua-de-gk2-13 exam-chua-de-gk2-17 exam-chua-de-gk2-18 exam-chua-de-gk2-23 exam-chua-de-gk2-24 exam-gk20231-k2-09 exam-gk20231-k2-10 exam-gk20231-k2-18 exam-gk20231-k2-19 exam-gk20231-k2-23..25 exam-ck20231-45c9d2 lec-BT10.1 lec-BT10.2 lec-BT10.7 lec-BT10.9 lec-BT11.1 lec-9.11 lec-10.10 lec-10.13 lec-11.11 ontap-I.5 ontap-I.14

## Chòm sao, khoảng cách giữa hai nhãn Gray, pha của PSK | ch10 4 5, ch11 2 3 5
> Vẽ chòm sao, tìm vị trí của nhãn Gray để tính khoảng cách, tìm pha các tín hiệu còn lại.
câu: bt05-2 exam-chua-de-gk2-07 exam-chua-de-gk2-14 exam-chua-de-gk2-15 exam-chua-de-gk2-26 exam-gk20231-k2-14 exam-gk20231-k2-15 exam-gk20231-k2-27 lec-BT10.5 lec-8.5

## Mô phỏng bằng Python hoặc MATLAB | ch12 1 2 3 4 5
> Viết chương trình mô phỏng BER, biểu đồ mắt, phổ rồi so với lý thuyết.
câu: bt01-MP bt01-VN bt02-MP bt02-VN bt03-MP bt03-VN bt04-MP bt04-VN bt05-MP bt05-VN lec-BT5.7 lec-BT7.6

# cn
gộp đề: photo-*, exam-20181 exam-dapan1
bỏ đề: exam-k53

## Tìm địa chỉ mạng, quảng bá, chọn mặt nạ | ch04 1 2
> Từ một địa chỉ kèm mặt nạ, tìm mạng, địa chỉ quảng bá, dải máy, số máy; chọn mặt nạ vừa đủ.
câu: bank-a-fixed-074 bank-a-fixed-078 bank-a-fixed-080 bank-a-fixed-081 bank-a-fixed-084 bank-c-s17 bank-c-s32 bank-c-s46 bank-crypto-079..084 exam-20181-c08 exam-dapan2-c01 exam-ck20221-4539ba exam-ck20221-99db3d exam-ck20222-6ab310 exam-ck20222-7adc2b exam-ck20241-1a exam-final-scan-30 exam-gk20202-c02 photo-r842-14 photo-t03-13 photo-t03-14 photo-t06-15 photo-t06-16 photo-s06-b4c1 quiz-06-05 quiz-06-06 quiz-07-01..03 quiz-07-05..07 quiz-07-09

## Chia mạng con | ch04 3 4
> Mượn bit để chia mạng, tính số mạng con và số máy, lập bảng địa chỉ cho từng mạng con.
câu: bank-a-fixed-075..077 bank-a-fixed-082 bank-a-fixed-083 bank-a-fixed-087 bank-c-s26 bank-c-s51 exam-ck20221-e582df exam-ck20222-db1 exam-final-scan-43 exam-gk20202-c04 exam-gk20211-c05 photo-r837-b1a photo-r838-b1b photo-r842-15 photo-r845-19 photo-s02-b1c1 photo-s03-b1 photo-s06-b4c2 photo-s09-b1c2 photo-s09-b1c3 quiz-07-10..12 lab-L3.1

## Phân mảnh gói tin IP | ch04 5
> Tính số mảnh, độ dài và Fragment Offset của từng mảnh.
câu: bank-a-fixed-099 bank-c-s27 bank-c-s30 exam-20181-c03 exam-20212-c10 exam-ck20221-59403f exam-ck20222-a55ad8 exam-ck20241-7e exam-ck20241-10b exam-ck20241-17g photo-r839-b2 photo-t06-17 quiz-08-02

## Chọn cổng ra trong bảng chuyển tiếp | ch04 6
> So khớp tiền tố dài nhất để biết gói tin đi ra cổng nào.
câu: bank-a-fixed-086 bank-c-s61 exam-ck-tuluan-20241-1 exam-final-scan-37 exam-gk20211-c03 quiz-08-07

## Dijkstra và vector khoảng cách | ch04 7 8
> Tìm đường đi ngắn nhất trên đồ thị router, cập nhật bảng khoảng cách.
câu: bank-a-fixed-106 bank-a-fixed-107 bank-a-fixed-115 bank-a-fixed-116 exam-ck-tuluan-20232-1

## Lập bảng định tuyến từ sơ đồ mạng | ch04 9
> Nhìn sơ đồ, viết bảng định tuyến của router, đếm số bảng và số cổng gói tin đi qua.
câu: exam-20181-c13 exam-dapan2-c11 exam-gk20202-c05 exam-gk20211-c06 exam-ck20231-tl1 photo-s09-b1c4 bank-c-s06 bank-c-s16 bank-c-s22 lab-L3.8 lab-L3.9

## NAT và địa chỉ của gói tin qua từng chặng | ch04 10 11
> Điền địa chỉ IP, MAC, số hiệu cổng trên gói tin trước và sau router.
câu: exam-de1-final-c11 quiz-08-09 photo-t10-ping

## Cửa sổ tắc nghẽn cwnd | ch05 1 2 6
> Tính cwnd sau mỗi lượt hoặc sau khi mất gói; đọc và vẽ đồ thị cwnd; tính lượng được gửi.
câu: bank-a-fixed-066..068 bank-a-fixed-070 bank-a-fixed-071 bank-c-s20 exam-20181-c11 exam-20212-c03 exam-ck20221-2d2bcf exam-ck20241-16e exam-dapan2-c10 exam-final-scan-11 exam-final-scan-22 photo-t05-b2 quiz-12-04..07

## Điền SEQ, ACK và vẽ liên kết TCP | ch05 3 4
> Tính số thứ tự và số báo nhận tiếp theo, vẽ bắt tay ba bước và đóng liên kết.
câu: bank-a-fixed-055 bank-a-fixed-069 exam-20181-c02 exam-20181-c09 exam-dapan2-c07 exam-final-scan-45 photo-t01-b2a photo-t02-b2b photo-t02-b2c quiz-11-13

## Hiệu suất dừng và chờ, cửa sổ trượt | ch03 3 4 5
> Tính thời gian phát, RTT, hiệu suất đường truyền, kích thước gói hoặc cửa sổ cần dùng.
câu: exam-20212-c06 exam-ck-tuluan-20241-2 exam-ck-tuluan-20232-2 exam-ck20231-tl2 exam-ck20241-7c exam-final-scan-39 exam-gk20202-c03 exam-gk20211-c04 photo-t01-b1b ol-tonghop-75

## Go-back-N và Selective Repeat phát bao nhiêu gói | ch03 6, ch05 5
> Đếm các gói phải phát lại khi mất một gói.
câu: bank-a-fixed-062 bank-c-s70 exam-ck20241-10d exam-ck20241-18c exam-final-scan-48 quiz-11-11 quiz-12-15

## Checksum và CRC | ch03 1 2
> Cộng bù một để tính checksum, chia đa thức để tính CRC, kiểm tra gói nhận được có lỗi không.
câu: exam-ck20221-p6a exam-ck20222-p11a exam-final-scan-04 exam-final-scan-56 quiz-04-03..05

## Switch xử lý khung tin theo bảng MAC | ch03 7 8
> Tra bảng MAC để biết khung bị hủy, chuyển tiếp hay phát ra mọi cổng; bảng thay đổi ra sao.
câu: bank-c-s09 exam-20181-c06 exam-dapan2-c02 exam-final-scan-18 exam-ck20241-2e photo-s01-sw lab-L2

## Tính toán với ALOHA, CSMA/CD và khung Ethernet | ch03 9
> Xác suất truyền thành công, xác suất chọn khe sau xung đột, phần băng thông bị lãng phí.
câu: photo-r841-01 photo-r842-06 photo-t04-b1a photo-t04-b1b ol-tonghop-32

## Trễ, thông lượng và nút cổ chai | ch01 1 2 3
> Tính trễ phát, trễ lan truyền, thời gian qua nhiều chặng, thông lượng theo liên kết chậm nhất.
câu: bank-a-fixed-003 exam-ck20221-48b20c ol-tonghop-14 quiz-02-04

## Vẽ và đọc mã đường truyền, tính tốc độ | ch02 1 2 3 4
> Vẽ NRZ, Manchester, AMI cho một chuỗi bit; đọc bit từ hình; tính tốc độ dữ liệu theo số xung.
câu: bank-c-s19 bank-c-s41 exam-20181-c07 exam-dapan2-c04 exam-final-scan-14 exam-final-scan-28 exam-gk20211-c01 quiz-03-05..07

## Tải trang web: đếm thông điệp và kết nối | ch06 1 2
> Đếm số HTTP Request, số kết nối TCP với HTTP 1.0 và 1.1, tính thời gian tải.
câu: bank-a-fixed-035..037 exam-final-scan-06

## Vẽ đường đi của truy vấn DNS và email | ch06 3 5
> Vẽ thứ tự các thông điệp khi phân giải tên miền hoặc khi gửi một email.
câu: exam-de1-final-c10 exam-20181-c12

## Đặt giao thức vào đúng tầng, mô tả đóng gói | ch01 5 6
> Xếp giao thức vào mô hình TCP/IP, nêu các tầng một yêu cầu web đi qua.
câu: exam-20181-c04 exam-20212-c07 exam-20212-c08 exam-gk20202-c01 exam-gk20211-c02

# is
gộp đề: exam-gk20242-*

## Nghịch đảo modulo bằng Euclid mở rộng | ch02 1
> Lập bảng Euclid mở rộng để tính a⁻¹ mod n.
câu: bank-duc-4.2 exam-ck20211-41 exam-ck20222-17 exam-gk20192-01 exam-gk20212-02b exam-gk20222-01 exam-thu20211-34 exam-thu20211-37 exam-thu20211-42 note-ontap-03 note-ontap-04

## Lũy thừa nhanh modulo | ch02 2
> Rút gọn số mũ bằng Fermat, Euler hoặc định lý phần dư Trung Hoa rồi bình phương liên tiếp.
câu: exam-ck20211-36..38 exam-ck20222-21 exam-gk20192-02 exam-gk20222-02 exam-thu20211-01 exam-thu20211-23 exam-thu20211-45 note-ontap-05 note-ontap-06

## RSA: tạo khóa, mã hóa, giải mã | ch02 3
> Tính n, φ(n), d rồi mã hóa hoặc giải mã; đếm phần tử nguyên tố cùng nhau.
câu: exam-ck20211-06..08 exam-ck20211-10 exam-ck20212-07 exam-ck20222-18 exam-gk20212-02a exam-gk20221-01 exam-gk20222-05 exam-gk20222-14 exam-gk20231-1-2 exam-gk20231-2-2 exam-thu20211-14 exam-thu20211-24 exam-thu20211-44 exam-ck20241-17 exam-ck20241-23 quiz-06-01..03

## Kiểm tra chữ ký RSA | ch03
> Tính σᵉ mod n rồi so với thông điệp m.
câu: exam-ck20211-23 exam-ck20211-24 exam-ck20222-13 exam-gk20222-18 exam-thu20211-09 exam-thu20211-17 exam-thu20211-20 exam-thu20211-27 exam-thu20211-28 exam-thu20211-31 exam-thu20211-38

## Chữ ký ElGamal | ch03 1
> Tính cặp (r, s) từ khóa bí mật, thông điệp và số ngẫu nhiên.
câu: exam-ck20211-21 exam-ck20211-22 exam-ck20211-25 exam-ck20222-12 exam-gk20222-19 exam-thu20211-13 exam-thu20211-39

## One-time pad dùng lại khóa | ch02 4
> XOR bản mã với hai bản rõ để ra bản mã mới, không cần tìm khóa.
câu: bank-duc-2.1 exam-ck20211-26 exam-ck20211-28..30 exam-ck20222-25 exam-ck20241-31 exam-gk20222-12 exam-thu20211-22 exam-thu20211-41 quiz-04-05 quiz-04-06

## Chế độ mã khối với bảng BkExam | ch02 5
> Mã hóa hoặc giải mã theo ECB, CBC, CTR… bằng bảng thay thế cho sẵn.
câu: bank-duc-3.1 bank-duc-3.2 exam-ck20211-31..34 exam-ck20222-24 exam-gk20192-07 exam-gk20222-13 exam-thu20211-06 exam-thu20211-08

## Đường cong elliptic | ch02 11, ch04 3
> Cộng điểm, nhân điểm với một số, tính khóa Diffie–Hellman trên đường cong.
câu: bank-duc-7.1 exam-ck20211-16..20 exam-gk20192-05 exam-gk20222-09 exam-gk20222-10 exam-thu20211-04 exam-thu20211-30 exam-thu20211-32 exam-thu20211-40 note-ontap-01 note-ontap-02

## Diffie–Hellman | ch04 1 2
> Tính khóa chung từ các số bí mật, hoặc tính DH(u, v) sau khi tìm logarit rời rạc.
câu: bank-duc-6.1 exam-ck20211-11 exam-ck20211-12 exam-ck20211-14 exam-ck20211-15 exam-ck20222-15 exam-gk20192-03 exam-gk20222-03 exam-thu20211-05 exam-thu20211-18 exam-thu20211-35 quiz-09-01 quiz-09-02

## Logarit rời rạc và phần tử sinh | ch02 10
> Lập bảng lũy thừa của phần tử sinh trong Zₚ* rồi tra ngược.
câu: bank-duc-4.1 exam-ck20211-40 exam-ck20222-20 exam-gk20222-04 exam-gk20222-06 exam-thu20211-15 exam-thu20211-19 exam-thu20211-25

## Chia đa thức trong trường AES | ch02 12
> Tìm nghịch đảo của đa thức trong GF(2⁸) rồi nhân và rút gọn.
câu: exam-gk20192-04 exam-gk20222-08 note-ontap-09

## Mật mã cổ điển | ch02 9
> Mã dịch vòng, affine, chuyển vị; đếm số khóa; phá mã bằng tần suất và chỉ số trùng khớp.
câu: exam-ck20212-02 exam-ck20212-03 exam-gk20212-01a exam-gk20212-01b exam-gk20231-1-1 exam-gk20231-2-1 exam-gk20242-p1-31 quiz-04-01..03

## Vét cạn khóa và tìm đụng độ hàm băm | ch02 7, ch03 2
> Tính thời gian thử khóa, tăng khóa thêm mấy bit, số lần thử theo nghịch lý ngày sinh.
câu: exam-ck20241-07 exam-gk20231-1-3 exam-gk20231-2-3 exam-gk20242-p1-38 quiz-03-05..07 quiz-05-08 quiz-08-05..07

## Phần đệm và tính toán với CBC | ch02 6
> Tính số byte đệm PKCS#7, lần theo CBC-MAC.
câu: quiz-05-04 quiz-05-05 exam-ck20222-22

## Kiểm tra hệ mật hoàn hảo | ch02 8
> Tính xác suất có điều kiện của bản rõ khi biết bản mã rồi so với xác suất ban đầu.
câu: note-ontap-07 note-ontap-08

## MAC và hàm băm tự ghép có an toàn không | ch03 3 4 5 6
> Chỉ ra cách giả mạo hoặc tìm đụng độ cho một cách ghép mới, hoặc giải thích vì sao an toàn.
câu: bank-duc-9.1 exam-ck20222-23 exam-ck20241-26 exam-gk20192-08 exam-gk20222-15 exam-gk20222-17 quiz-07-04..06 quiz-08-01..04 quiz-08-08

## Phân tích và sửa giao thức | ch04 4 5, ch05 3 4
> Tìm điểm yếu của một giao thức phân phối khóa hay đăng nhập rồi đề xuất cách sửa.
câu: exam-ck20211-13 exam-ck20212-21..23 exam-ck20221-01 exam-ck20221-02 exam-ck20222-14 exam-gk20221-02 quiz-10-01 quiz-10-02

## Lập quyền theo nhãn Bell–LaPadula và Biba | ch06 1
> Từ nhãn của người dùng và tệp, xác định ai được đọc, ai được ghi.
câu: quiz-12-08 quiz-12-09

## Tràn bộ đệm trong đoạn mã C | ch07 1 2 3 4
> Tìm dòng có lỗi, vùng nhớ bị ghi đè, chỗ đặt giá trị canh giữ và cách sửa.
câu: exam-ck20241-33 quiz-13-04..06 quiz-13-08..10 quiz-14-02 quiz-14-05

# os

## Điều phối CPU: FCFS, SJF, SRTF, RR, ưu tiên | ch02 1 2 3 4
> Vẽ sơ đồ Gantt rồi tính thời gian chờ, thời gian hoàn thành, thời gian đáp ứng.
câu: bank-300-099 bank-300-100 bank-300-103 bank-300-189..192 bank-300-202..212 bank-300-225..252 bank-300-267 bank-300-269..271 bank-300-286..300 bank-326-227..286 bank-ontap-007 bank-ontap-011 bank-ontap-106 bank-ontap-182..186 bank-tn-078..080 bank-tn-161 exam-gk-hai-D1-12 exam-gk-hai-D1-13 exam-gk-hai-D3-07 exam-gk-huy-B-C14..17 exam-gk-tanh-007 note-hai-TL-context ol-tuluan-4.1 ol-tuluan-4.2

## Dự đoán đợt CPU bằng trung bình mũ | ch02 5
> Áp dụng công thức τ mới từ đợt CPU vừa chạy và dự đoán cũ.
câu: bank-300-193 bank-300-198..200

## Đếm số lần chuyển trạng thái của một chương trình | ch02
> Đếm số lần tiến trình vào hàng đợi sẵn sàng hoặc chuyển sang chờ khi gọi printf.
câu: bank-ontap-083 bank-ontap-084 bank-ontap-266 exam-gk-huy-A-C01 exam-gk-tanh-039 exam-gk-tanh-048

## Thuật toán Banker | ch03 5
> Tính Need, tìm dãy an toàn, xét một yêu cầu mới có được cấp hay không.
câu: bank-300-219..221 bank-300-223 bank-300-224 bank-300-253..265 bank-300-274 bank-300-276..285 bank-326-209 bank-326-287..306 bank-ontap-008 bank-ontap-180 bank-ontap-181 bank-ontap-209..211 exam-ck20221-deadlock note-hai-68 ol-tuluan-5.1 ol-tuluan-5.2

## Đồ thị tài nguyên và số tài nguyên tối thiểu | ch03 4 6
> Vẽ và rút gọn đồ thị cấp phát, kết luận có bế tắc hay không; tính số đơn vị để không bao giờ bế tắc.
câu: bank-300-222 bank-300-273 bank-ontap-118 exam-gk-hai-D2-TL2 exam-gk20242-C30 exam-gk20242-TL2 note-hai-TL-dothi

## Giá trị đèn báo và thứ tự thực hiện | ch03 1 2 3
> Theo dõi giá trị semaphore, tìm kết quả in ra hoặc giá trị cuối của biến khi nhiều tiến trình chạy song song.
câu: bank-300-194..197 bank-300-213..218 bank-300-266 bank-300-268 bank-300-275 bank-326-152 bank-326-153 bank-326-307..326 bank-ontap-009 exam-ck20221-semab exam-ck20241-91b56e exam-ck20241-tl2 exam-gk-hai-D1-TL1 exam-gk-huy-B-C20 exam-gk20242-TL1

## Viết chương trình đồng bộ bằng semaphore | ch03 7
> Khai báo đèn báo và đặt P, V đúng chỗ cho một bài toán mới.
câu: ol-tuluan-6.1 ol-tuluan-6.2

## Đổi địa chỉ trong phân trang, phân đoạn | ch04 1 3
> Từ địa chỉ logic ra địa chỉ vật lý bằng bảng trang, bảng đoạn hoặc cả hai.
câu: bank-ontap-135 bank-ontap-136 bank-ontap-217 bank-ontap-225 bank-tn-068 bank-tn-069 exam-ck20241-981ee8 exam-ck20241-f899bd exam-ck20241-130c34 exam-gk-hai-D1-18..21 exam-gk-hai-D2-18 exam-gk-hai-D2-TL1 exam-gk-hai-D4-29 exam-gk-hai-T-42 exam-gk-tanh-012 ol-tuluan-1

## Số bit địa chỉ và cỡ bảng trang | ch04 2 7
> Tính số bit của trang và độ lệch, số phần tử và dung lượng của bảng trang.
câu: bank-ontap-141 bank-ontap-142 bank-ontap-218 exam-gk-hai-D1-TL2 exam-gk-hai-D4-26 exam-gk-huy-A-C23 exam-gk-huy-B-C24 exam-gk-tanh-016 exam-gk-tanh-017 ol-tuluan-2

## Thay trang và đếm lỗi trang | ch04 4
> Lập bảng khung trang cho FIFO, LRU, OPT rồi đếm số lần lỗi trang.
câu: bank-ontap-027 bank-ontap-197 bank-ontap-198 bank-ontap-200 bank-ontap-201 bank-ontap-223 bank-ontap-224 exam-ck20221-fifo3 exam-ck20221-fifo4 exam-gk-hai-D1-06 exam-gk-hai-D1-07 exam-gk-huy-A-C38 exam-gk-tanh-045 note-hai-46 ol-tuluan-3

## Buddy và chọn vùng nhớ trống | ch04 5 6
> Cấp phát theo Buddy, First Fit, Best Fit, Worst Fit trên một danh sách vùng trống.
câu: bank-ontap-022 bank-ontap-024 bank-ontap-193..196 bank-tn-071 bank-tn-135 exam-ck20221-buddy exam-ck20241-buddy exam-gk-hai-D3-TL1 exam-gk-tanh-014 exam-gk-tanh-043

## Bộ nhớ cần cho chương trình overlay | ch04
> Lấy tổng kích thước lớn nhất của các lớp cùng nằm trong bộ nhớ.
câu: bank-ontap-021 bank-ontap-137 bank-tn-072 exam-gk-tanh-004

## Lần theo bảng FAT | ch05 1 2
> Tìm dãy cluster của một file, cỡ file, vị trí sector ứng với cluster.
câu: bank-ontap-068 bank-ontap-234 bank-tn-109 bank-tn-136 exam-ck20241-tl1 exam-gk-tanh-040

## Đọc phần tử thư mục gốc và Boot sector | ch05 4
> Tách các byte hexa để tìm tên, thuộc tính, ngày giờ, cluster đầu, kích thước file.
câu: bank-ontap-034 bank-ontap-063 bank-ontap-065..067 bank-ontap-159 bank-ontap-160 bank-ontap-226..233 bank-ontap-235 bank-tn-108 bank-tn-133 exam-ck20241-0bbcae exam-ck20241-f34ca1 exam-gk-tanh-023 exam-gk-tanh-042 exam-gk-tanh-049 exam-gk-tanh-050 note-hai-99

## Tọa độ đĩa và bảng phân vùng | ch05 3
> Đổi giữa CHS và số sector tuyệt đối, đọc phần tử bảng phân vùng.
câu: bank-ontap-032 bank-ontap-036 bank-ontap-153 bank-ontap-167 bank-ontap-237 bank-tn-047..049 bank-tn-126 exam-gk-tanh-027 exam-gk-tanh-041 quiz-hai-03 quiz-hai-04

## Cỡ file lớn nhất với chỉ mục | ch05 5
> Đếm số con trỏ trong một khối rồi nhân theo số mức gián tiếp.
câu: bank-ontap-031 bank-ontap-199 bank-ontap-236 exam-gk-tanh-008

## Điều phối đầu đọc đĩa | ch06 1 2 3 4
> Tìm thứ tự phục vụ và tổng quãng đường theo FCFS, SSTF, SCAN, LOOK, C-SCAN.
câu: bank-ontap-041 bank-ontap-042 bank-ontap-051..058 bank-ontap-238..241 exam-ck20221-fcfsdisk exam-gk-tanh-028

# ktpm

## Vẽ biểu đồ use case và viết đặc tả | ch06 1 4 5
> Từ đoạn mô tả, tìm tác nhân, ca sử dụng, quan hệ rồi vẽ biểu đồ và viết kịch bản.
câu: exam20191-tl-001 exam20231gk-010 exam20211-021 exam20211-022 exam20232-tl-002a bbt-ch06-001

## Đọc biểu đồ use case | ch06 2 3
> Xét include, extend, kế thừa để biết tác nhân nào làm được ca sử dụng nào.
câu: exam20231gk-001..009 exam20221-036 exam20211-010 exam20211-016 exam20221m-009 exam20232-tl-001 maianh-p1-028 q100-p2-017 lms-0605-001 lms-0605-002 lms-0605-004 lms-0605-005 lms-pr05-005 lms-0608-001..004 lms-ch06-end-010..019 lms-pr06-004 maianh-p1-029 maianh-p1-030 q100-p2-005 q100-p2-044 maianh-s001..030 -maianh-s008 -maianh-s023 -maianh-s029

## Đọc biểu đồ lớp | ch07 1
> Từ bội số, kết tập, hợp thành, chọn phát biểu đúng hoặc biểu đồ đúng với tình huống.
câu: exam20221-006 exam20221-034 exam20211-001 exam20211-002 exam20211-008 maianh-p2-004 maianh-p2-007 maianh-p2-010..012 maianh-p2-014 maianh-p2-017..020 q100-p1-059 q100-p2-004 lms-0704-001 lms-0704-005

## Vẽ biểu đồ lớp, áp dụng nguyên lý thiết kế | ch07 1 2
> Xác định lớp và quan hệ, chỉ ra nguyên lý SOLID bị vi phạm rồi sửa thiết kế.
câu: exam20211-023 exam20211-024 exam20232-tl-002b bbt-ch07-001 bbt-ch08-001

## Gắn kết và phụ thuộc giữa các lớp | ch07 3
> Nhận ra loại gắn kết, loại phụ thuộc và so sánh các phương án thiết kế.
câu: maianh-p2-001 maianh-p2-002 q100-p2-063 q100-p1-102

## Đường găng và độ chùng | ch04 1
> Tính thời điểm sớm, muộn, độ chùng rồi tìm đường găng của dự án.
câu: exam20221-031 exam20221m-015 maianh-p1-031 q100-p2-046 bbt-ch04-001

## Thiết kế ca kiểm thử | ch09 1 2 3
> Vẽ đồ thị luồng điều khiển, chọn đường đi; phân lớp tương đương và giá trị biên.
câu: lms-0904-001..005 lms-0906-001..004 q100-p1-103 bbt-ch09-001

# ttud

## Tràn số và cấu trúc dữ liệu STL | ch01
> Chọn kiểu số và cấu trúc có sẵn trong C++ cho đúng bài toán.
câu: ex-001 lc-ch01-01..09

## Mảng cộng dồn và mảng hiệu | ch02
> Trả lời tổng đoạn, tổng hình chữ nhật trong O(1) sau một lần tính trước.
câu: ex-002 ex-003 lc-ch02-01 lc-ch02-02 lc-ch02-07

## Hai con trỏ | ch02
> Dịch hai đầu mút cùng chiều hoặc ngược chiều để duyệt trong O(n).
câu: ex-004 ex-005 lc-ch02-03 lc-ch02-04 lc-ch02-08

## Sparse Table và Segment Tree | ch02
> Truy vấn nhỏ nhất, tổng trên đoạn, có hoặc không có cập nhật.
câu: ex-006 ex-007 lc-ch02-05 lc-ch02-06 lc-ch02-09 lc-ch02-10

## Quay lui, nhánh và cận | ch03
> Liệt kê phương án rồi cắt nhánh bằng cận dưới: CBUS, TSP, CVRP, cắt vật liệu.
câu: ex-008..010 lc-ch03-01..07

## Tham lam | ch04a
> Tìm tiêu chí chọn cục bộ và lý do nó cho kết quả tối ưu.
câu: ex-011 lc-ch04a-01..05

## Chia để trị và tìm kiếm nhị phân | ch04b
> Merge sort, lũy thừa nhị phân, tìm kiếm nhị phân câu trả lời.
câu: lc-ch04b-01..08

## Quy hoạch động | ch04c
> Đặt trạng thái, viết công thức truy hồi, truy vết: cái túi, LIS, LCS, đổi tiền, bitmask.
câu: ex-012 lc-ch04c-01..09

## DFS, cạnh cầu, đỉnh khớp, thành phần liên thông mạnh | ch05a
> Dùng Num và Low để tìm cầu, khớp, SCC; phân loại cạnh.
câu: lc-ch05a-02 lc-ch05a-05..08

## BFS, Dijkstra, Kruskal, DSU | ch05a
> Đường đi ngắn nhất, cây khung nhỏ nhất, các tập rời nhau.
câu: lc-ch05a-01 lc-ch05a-03 lc-ch05a-04 lc-ch05a-11

## Quy hoạch động trên cây | ch05a
> Đường đi dài nhất và tổng khoảng cách với kỹ thuật đổi gốc.
câu: ex-013 lc-ch05a-09 lc-ch05a-10

## Luồng cực đại và cặp ghép | ch05b
> Edmonds–Karp, lát cắt cực tiểu, cặp ghép hai phía, thuật toán Hungary.
câu: lc-ch05b-01..04

## Hình học tính toán | ch06
> Tích có hướng, giao đoạn thẳng, diện tích đa giác, bao lồi, điểm trong đa giác.
câu: ex-014 ex-015 lc-ch06-01..06

## Xử lý xâu | ch07
> KMP, Rabin–Karp, Boyer–Moore và các bài dùng hàm tiền tố.
câu: lc-ch07-01..07

## Quy dẫn và NP-đầy đủ | ch08
> Chứng minh một bài toán là NP-đầy đủ, viết chương trình kiểm chứng.
câu: ex-016 lc-ch08-01..04
