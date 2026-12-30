# OS - note thầy Hải.pdf

- doc_id: `os-note-hai`
- nguồn: `operating-systems/past-exams/drive-download-20261229T133743Z-1-001.zip!/OS - note thầy Hải.pdf`
- loại: notes
- số trang: 38
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

<Trac nghiem> <Tracnghiem 01> <Giáo trình>
1. Trong chiến lược quản lý bộ nhớ theo chiến lược phân chương động, giả thiết đang có tập vùng trống theo thứ tự, có kích thước 100KB, 500KB, 200KB,
300KB và 600KB. Với 2 tiến trình có có yêu cầu vùng nhớ kích thước lần lượt là 128K và 280K, chiến lược Worst Fit, sẽ sử dụng các vùng trống kích thước
A.Chỉ vùng trống 600K
B.Chỉ vùng trống 500K
C.200K và 300K
D.300K và 500K
E.500K và 600K
Giải: E
- First Fit : Vùng trống đầu tiên thỏa mãn
- Best Fit : Vùng trống vừa vặn nhất
- Worst Fit : Vùng trống kích thước lớn nhất
→ 128 → 600K; 280 → 500K
2. Ngắt xuất hiện ứng với các sự kiện do sự hoạt động của tiến trình gây ra được phân loại thành:
A.Ngắt bên trong
B.Ngắt che được
C.Ngắt cứng
D.Ngắt bên ngoài
E.Ngắt mềm
Giải: A
Dấu hiệu Ngắt: Ngắt là phương tiện để cho các thiết bị khác trong hệ thống báo cho processor biết trạng thái của nó. Ngắt là hiện tượng dừng đột xuất chương trình để chuyển sang thực hiện chương trình khác ứng với một sự kiện nào đó xảy ra
- Cách 1: Theo nguồn gốc
- Ngắt trong
- Ngắt ngoài
- Cách 2: Theo thiết bị
- Ngắt cứng: Ngắt đồng hồ, ngắt các thiết bị ngoại vi (ngắt ngoại)
- Ngắt mềm: Lời gọi dịch vụ từ trong chương trình (ngắt nội)
- Cách 3: Theo khả năng quản lý (Ngắt cứng chia làm 2 loại)
- Ngắt che được: Có khả năng khắc phục bởi phần mềm
- Ngắt không che được: Do lỗi thiết bị.
- Cách 4: Theo thời điểm ngắt


## Trang 2
<a id="p2"></a>

- Ngắt yêu cầu: Do CPU phát sinh để khởi động phép toán vào ra trên thiết bị.
- Ngắt báo cáo: Do thiết bị phát sinh khi kết thúc vào ra.
3. Khi các câu lệnh của tiến trình đang được xử lý thì tiến trình ở trạng thái
A.Sẵn sàng
B.Thực hiện
C.Chờ đợi
D.Bắt đầu
E.Tạm dừng
Giải: B
Khi thực hiện: 5 trạng thái
- Khởi tạo (New) Tiến trình đang được khởi tạo
- Sẵn sàng (Ready) Tiến trình đang đợi sử dụng processor vật lý
- Thực hiện (Running) Các câu lệnh của tiến trình đang được thực hiện
- Chờ đợi (Waiting) Tiến trình đang chờ đợi một sự kiện nào đó xuất hiện (sự hoàn thành thao tác vào/ra)
- Kết thúc (Terminated) Tiến trình thực hiện xongNot yet answered
4. Trong chế độ quản lý bộ nhớ phân đoạn kết hợp phân trang, việc truy nhập dữ liệu trên bộ nhớ cần mấy lần truy nhập?
A.1
B.3
C.4
D.2
Giải: B
- Quản lý bộ nhớ theo phân đoạn (module): 2 lần
- QLBN theo phân trang: 2 lần
- QLBN PĐ-PT: 3 lần
5. Trong kĩ thuật phân đoạn, số lượng phần tử trong bảng quản lý đoạn là:
A.Số lượng mô đun
B.1024 phần tử
C.3 đoạn (stack, data, code)
D.Không xác định
Giải: A
- Bảng phân đoạn (SCB: Segement Control Block)


## Trang 3
<a id="p3"></a>

- Mỗi phần tử của bảng ứng với một đoạn của chương trình
- Dấu hiệu (Mark (0/1): Đoạn đã tồn tại trong bộ nhớ
- Địa chỉ (Address): Vị trí cơ sở (base) của đoạn trong bộ nhớ
- Độ dài (Length): Độ dài của đoạn
Hãy cho biết sự khác nhau cơ bản giữa hệ thống đa chương trình và hệ thống phân chia thời gian (Tự luận)
- Giống nhau:
+ Cho phép thực hiện nhiều chương trình đồng thời
+ Nạp một phần mã và dữ liệu của chương trình vào bộ nhớ → tiết kiệm bộ nhớ
- Khác nhau:
+ Đa chương trình: Nếu chương trình / tiến trình thực hiện vào ra, processor sẽ được chuyển cho chương trình / tiến trình khác → Hạn chế thời gian rảnh rỗi của processor.
+ Phân chia thời gian: Chia sẻ thời gian sử dụng processor cho các chương trình / tiến trình đang sẵn sàng thực hiện; sau một khoảng thời gian xác định, processor sẽ được chuyển cho chương trình / tiến trình khác → Thời gian hoán đổi giữa các chương trình / tiến trình nhỏ, tạo cảm giác song song → Tăng tính đáp ứng đối với người dùng.
6. Mục đích chính của hệ điều hành trong giai đoạn phần cứng rẻ, nhân công đắt là:
A.Giảm thời gian rảnh rỗi của Processor
B.Tiết kiệm năng lượng tiêu thụ
C.Tăng tốc độ hoạt động của các thiết bị vào ra
D.Giảm thời gian chờ đợi của người dùng
E.Tăng khả năng phòng chống tấn công từ bên ngoài
Giải: ???
7. Một phần tử trong bảng phân chương có giá trị như sau
00 00 C1 FF 0F C1 FF FF 50 2F F7 01 B0 23 B1 02
Hãy cho biết phân vùng tương ứng bắt đầu ở cylinder số hiệu bao nhiêu?
A.2191
B.1876


## Trang 4
<a id="p4"></a>

C.1023
D.2190
E.1024
Giải mã (16bytes CylSec đọc theo thứ tự đầu nhỏ: phải → trái)
- Tổng số sector = (Cyl end – Cyl start + 1) * Tổng số HdR * Số sector
- Ở đây ta tham khảo VD 2 ở slide 63/109 chương 4
→ Số hiệu Cyl bằng LBA/[(Hdr+1)*Sec] = 2698???
Boot Vị trí đầu Vị trí cuối #sector
LBA
số sector Type
Hdr Cyl Sec Hdr Cyl Sec
00 00 C1 FF C1 FF FF 50 2F F7 01 B0 23 B1 02 0F
No 0 1023 1 193 1023 63 32976720 45163440 ?
8. Trong quản lý thiết bị ngoại vi, các máy tính thế hệ thứ ba trở đi làm việc theo nguyên tắc phân cấp nào:
A.Không đáp án nào đúng.
B.Processor - Thiết bị ngoại vi - Thiết bị điều khiển.
C.Processor - Thiết bị điều khiển - Thiết bị ngoại vi.
D.Thiết bị điều khiển - Thiết bị ngoại vi - Processor.
Giải D
- Máy thế hệ I và II: Processor làm việc trực tiếp với thiết bị ngoài → tốc độ thấp
- Máy thế hệ III trở lên: Processor → Thiết bị điều khiển → Thiết bị ngoại
9. Trong các chiến lược lựa chọn vùng nhớ trống, chiến lực nào lựa chọn vùng nhớ có kích thước lớn nhất
A.Second Fit
B.Next Fit
C.Worst Fit
D.Best Fit
E.First Fit
Giải: C


**Bảng (nhận dạng tự động):**

| Boot | Vị trí đầu |  |  | Vị trí cuối |  |  | #sector LBA | số sector | Type |
|---|---|---|---|---|---|---|---|---|---|
|  | Hdr | Cyl | Sec | Hdr | Cyl | Sec |  |  |  |
| 00 | 00 | C1 FF |  | C1 | FF FF |  | 50 2F F7 01 | B0 23 B1 02 | 0F |
| No | 0 | 1023 | 1 | 193 | 1023 | 63 | 32976720 | 45163440 | ? |


## Trang 5
<a id="p5"></a>

Xem lại câu 1: Chiến lược lựa chọn vùng trống: (Next fit), First fit (tiếp theo ), Best fit (nhỏ nhất ), Worst fit (lớn nhất)
10. Với 3 trạng thái của tiến trình: Sẵn sàng, Thực hiện và Chờ đợi. Các chuyển đổi có thể xảy ra là
A.Thực hiện --> Chờ đợi; Sẵn sàng -->Chờ đợi
B.Thực hiện -->;Sẵn sàng; Chờ đợi --> Sẵn sàng
C.Sẵn sàng -->;Thực hiện; Chờ đợi --> Thực hiện
D.Cả 3 cách chuyển đổi trên đều sai
E.Cả 3 cách chuyển đổi trên đều được
Giải: B
- Thực hiện (Running) : Khi tiến trình được cấp CPU hay lập lịch
- Khi đang ở trạng thái Running mà bị ngắt, gián đoạn thì —> Ready.
- Khi đang ở trạng thái Running mà có sự kiện vào ra (I/O) thì → Waiting. Kết thúc sự kiện I/O thì —> Ready.
Thế nào là hiện tượng phân đoạn ngoài? (Tự luận)
- Phân đoạn ngoài: vùng nhớ tự do được quan lý đầy đủ, nhưng nằm rải rác nên không thể sử dụng được.
- Phân đoạn trong: vùng nhớ dành cho chương trình nhưng chương trình không sử dụng tới.
11.Các tiến trình P1, P2, P3, P4, P5 dưới đây thực hiện song song, S1, S2, S3, S4 là các biến Semaphores được khởi tạo giá trị bằng 0. Các biến a, b có giá trị ban đầu là: a= 2, b= 3.
P1 P2 P3 P4 P5
P(S1) B=b+a P(S2) P(S1) P(S3)
B=b*2 V(S1) P(S4) A=a+2 A=a*2
V(S2) V(S1) B=b*a V(S3) V(S4)
Khi cả 5 tiến trình trên kết thúc, giá trị các biến a và b là:
Tất cả các đáp án khác đều sai
A = 8, b = 16
A = 8, b = 80
A = 6, b = 2
A = 4, b = 10
Giải:


## Trang 6
<a id="p6"></a>

Đây là bài tập điều độ tiến trình: Kỹ thuật Semaphore
- Trong HĐH xây dựng 2 thủ tục Ps (Probogen_giảm),Vs (Verbogen_Tăng)
- Khi một tiến trình vào đoạn găng nó gọi đến thủ tục P. Thủ tục này gồm 2 bước:
- Giảm S đi 1 Xét S ≥ 0: còn khả năng đáp ứng tài nguyên găng cấp tài nguyên cho tiến trình để nó thực hiện.
- S < 0: Hết khả năng phục vụ, đặt tiến trình vào dòng xếp hàng chờ đợi
- Khi tiến trình ra khỏi đoạn “găng” nó gọi thủ tục V. Thủ tục này gồm 2 bước:
- Tăng S lên 1 Xét S ≤ 0 trong dòng xếp hàng có tiến trình đang chờ đợi tài nguyên này. Chọn 1 tiến trình ở dòng xếp hàng chờ cấp tài nguyên cho nó thực hiện.
- S > 0: Không có tiến trình nào chờ tài nguyên vừa trả. Hệ thống hoạt động bình thường.
Giải bài tập
12.Tài nguyên găng của hệ thống là
A.Tài nguyên có khả năng phục vụ hạn chế và cần đồng thời cho nhiều tiến trình
B.Tài nguyên vật lý mà các tiến trình cần cho công việc của mình
C.Tài nguyên có khả năng phục vụ hạn chế
D.Tài nguyên cần đồng thời cho nhiều tiến trình
E.Tài nguyên vật lý mà các tiến trình cần cho công việc của mình và được sử dụng đồng thời cho nhiều tiến trình
Giải A
P/s: Tài nguyên găng có thể là TN vật lý/ dữ liệu dùng chung
13.Cho hệ thống 5 tiến trình, 3 tài nguyên với số lượng (3, 14, 12). Nhu cầu cực đại và lượng tài nguyên đã cấp cho trong bảng sau. <tool>
A B C A B C
P1 0 0 1 P1 0 0 1
P2 1 7 5 P2 1 0 0
P3 2 3 5 P3 1 3 5
P4 0 6 5 P4 0 6 3
P5 0 6 5 P5 0 0 1
MAX ALLOCATION


![os-note-hai trang 6](../assets/os-note-hai/p0006.webp)


## Trang 7
<a id="p7"></a>

Hãy chọn câu trả lời đúng nhất
Hệ thống an toàn với dãy: P1, P2, P3, P4, P5
Hệ thống an toàn với dãy: P5, P3, P1, P4, P2
Hệ thống an toàn với dãy: P1, P3, P5, P2, P4
Hệ thống an toàn với dãy: P1, P5, P2, P3, P4
Hệ thống không an toàn
14.Trong các chiến lược điều phối truy nhập đĩa sau, chiến lược nào có thể gây ra hiện tượng chờ đợi vô hạn (starvation):
A.LOOK
B.FCFS
C.SCAN
D.SSTF
E.Tất cả đều không loại bỏ được hiện tượng trên
Giải D
- Các chiến lượng KHÔNG BỊ starvation
- First Come First Serve ( FCFS )
- SCAN ( Elevator Disk Scheduling )
- C-SCAN ( Circular Scan )
- LOOK
- C-LOOK ( Circular Look )
- Các chiến lược BỊ starvation : SSTF (Giống SJF?)
15. Chữ ký hệ thống (2 Byte cuối cùng của MBR) là
A.AA55
B.5A5A
C.A5A5
D.5AA5
E.55AA
Giải E
16.Một thư mục con trong hệ thống file FAT32 có thuộc tính ẩn. Hãy cho biết giá trị byte thuộc tính trong bản ghi file ứng với thư mục con này là.
A.0x13


## Trang 8
<a id="p8"></a>

B.0x03
C.0x02
D.0x11
E.0x12
Giải: E
17.Một đĩa cứng có cấu trúc vật lý: 10 mặt đĩa, 897 cylinder và 63 sector trên một rãnh đĩa. Vậy sector có địa chỉ : H = 2, C = 1, S = 32 sẽ có số hiệu là bao nhiêu?
A.789
B.113 117
C.787
D.113 118
E.788
Giải C
Sector xác định qua tọa độ 3 chiều: Header, Track, Sector <H,T,S>
- Đầu đọc (Header) Các đầu từ được đánh số 0, 1
- Rãnh đĩa (Track): Các vòng tròn đồng tâm Được đánh số 0, 1,. . . từ ngoài vào trong
- Cung từ (Sector) Được đánh số 1, 2,. . .
→ Sector <2,1,32> → 10 * 63 + 2 * 63 + 32 -1 = 787
(Trong ví dụ slide 48/109 chương 3: Tọa độ sector: Vị trí tương đối so với sector đầu tiên của đĩa nên trừ 1 )
18.Hiện chỉ ra phát biểu chính xác về khái niệm lỗi trang
A.Chương truy sinh ra đia chỉ logic có độ lệch vượt quá kích thước của trang
B.Một trang vật lý bị lỗi
C.Chương trình sinh ra một lỗi tính toán khi thực hiện lệnh trong một trang logic
D.Chương trình truy nhập đến một trang chưa được đưa vào trong bộ nhớ vật lý
Giải: D
Khái niệm Lỗi trang: trang đang yêu cầu chưa có trong bộ nhớ ảo


![os-note-hai trang 8](../assets/os-note-hai/p0008.webp)


## Trang 9
<a id="p9"></a>

19.“Hệ điều hành cần phải duy trì được tính đồng bộ, sao cho các thiết bị chậm không ảnh hưởng tới hệ thống” là tính chất
A.Hiệu quả
B.Tổng quát theo thời gian
C.Tin cậy cao
D.An toàn
E.Thuận tiện
Giải: A
Tính chất cơ bản của HĐH
- Độ tin cậy cao : mọi hoạt động/thông báo của HĐH phải chuẩn xác
- An toàn : dữ liệu và chương trình phải được bảo vệ
- Hiệu quả : các tài nguyên phải được khai thác triệt để, hệ thống cần phải duy trì được tính đồng bộ
- Tổng quát theo thời gian : hệ thống phải có tính kế thừa, hệ thống cần phải có khả năng thích nghi với những thay đổi có thể xảy ra
- Thuận tiện : dễ sử dụng, nhiều mức với hiệu quả khác nhau, có hệ thống trợ giúp phong phú
20.Đặc trưng nào dưới đây KHÔNG thuộc về vùng đệm (Buffer) gắn với file.
A.Là tài nguyên găng của hệ thống
B. Không phải tạo/ xóa vùng đệm nhiều lần
C. Được xây dựng riêng cho từng thiết bị
D. Vùng đệm bị xóa đi khi xóa file/thiết bị
E. Tồn tại trong quá trình hoạt động của hệ thống
Giải A,B,E
- Vùng đệm gắn với thiết bị/File <slide 23/44 chương 5, có thể đọc thêm đặc điểm vùng đệm gắn với hệ thống>
- Được xây dựng khi mở thiết bị/file
- Phục vụ riêng cho thiết bị bị xóa khi đóng thiết bị
- Thích hợp khi các thiết bị có cấu trúc bản ghi vật lý khác nhau
Giả thiết một đĩa cứng có 30 Cylinder được đánh số từ 0 đến 29. Giả thiết đầu đọc đang ở vị trí số Cylinder số 15 và Cylinder vừa được phục vụ trước đó là Cylinder số
12. Hàng đợi yêu cầu truy nhập đĩa, tồn tại theo thứ tự các yêu cầu truy nhập tới
Cylinder 9, 19, 13, 25, 6, 18.
Hãy cho biết thuật toán SCAN sẽ di chuyển đầu đọc theo thứ tự nào


## Trang 10
<a id="p10"></a>

FCFS: 15 9 19 13 25 6 18
SSTF: 15 13 9 6 18 19 25
SCAN: 15 13 9 6 0 18 19 25
CSCAN: 15 18 19 25 29 0 6 9 13
LOOK: 15 13 9 6 18 19 25
CLOOK: 15 18 19 25 6 9 13
///////////////////////////
- SSTF (shortest-seek-time-first) Di chuyển đầu đọc đến các khối cần thiết theo vị trí lần lượt gần với vị trí hiện tại của đầu đọc nhất.
- SCAN Đầu đọc sẽ di chuyển về một phía của đĩa và từ đó di chuyển qua phía kia.
- C-SCAN tương tự SCAN, khác là khi nó di chuyển đến một đầu nào đó của đĩa, nó sẽ lập tức trở về đầu bắt đầu của đĩa.
- LOOK đầu đọc chỉ chuyển đến khối xa nhất ở mỗi hướng chứ không đến cuối
(CLOOK)
- FCFS first-come,first-served
21. Đặc trưng nào dưới đây THUỘC về vùng đệm (Buffer) gắn với thiết bị.
A. Không phải tạo/ xóa vùng đệm nhiều lần
B. Tồn tại trong quá trình hoạt động của hệ thống
C. Là tài nguyên găng của hệ thống
D. Gắn cố định với một file/thiết bị
E. Được xây xây dựng khi khởi tạo hệ thống
Giải D
22.Trong hàng đợi yêu cầu truy nhập đĩa, tồn tại theo thứ tự các yêu cầu truy nhập tới Cylinder 15, 4, 12, 7, 19. Giả thiết đầu đọc đang ở Cylinder số 8. Hãy cho biết thuật toán sử dụng để đầu đọc di chuyển lần lượt tới các Cylinder 8 -->7
--> 4 --> 12--> 15--> 19 là:
A.FCFS
B.SCAN
C.C-LOOK
D.LOOK
E.C-SCAN
23. Trong FAT32 kích thước file lớn nhất là bao nhiêu?
A.4GB
B.2GB


## Trang 11
<a id="p11"></a>

C.16GB
D.8GB
Giải A
- Trong FAT32 Dung lượng file phải nhỏ hơn 4GB, kích thước phân vùng tối đa
8TB.
- NTFS Không có giới hạn về kích thước tập tin và phân vùng về mặt lý thuyết
24.Các thành phần của hệ thống tính toán bao gồm
A.Phần cứng, hệ điều hành, chương trình ứng dụng và người dùng.
B.Phần cứng, hệ điều hành và chương trình ứng dụng.
C.Phần cứng, hệ điều hành và người dùng.
D.Phần cứng, chương trình ứng dụng và người dùng.
Giải:A
- Các thành phần của hệ thống tính toán : Application programs, System programs, Hardware, User
25. Trong kĩ thuật quản lý phân chương động, các vùng nhớ sau còn trống có kích thước như sau: 50k, 150k, 160k, 100k, 120k. Vùng nhớ nào sẽ được chọn để nạp chương trình có kích thước 130k theo giải thuật First Fit:
A.150k
B.50k
C.100k
D.120k
E.160k
Giải: A
26. Giá trị nào dưới đây được hệ thống file FAT32 sử dụng để đánh dấu cluster cuối cùng của một file?
A.0FFF FFF7
B.FFFF FFFF
C.FFFF FFF0
D.0FFF FFFF
E.0000 FFFF
Giải D
Fat32→ dùng 28 bit: Số bit dùng để định danh cluster
27. Hệ điều hành là hệ thống chương trình nhằm quản lý chặt chẽ và phục vụ tối ưu các tài nguyên của hệ thống tính toán ” là quan điểm của:
A.Hệ thống
B.Tất cả các quan niệm trên
C.Quản lý


## Trang 12
<a id="p12"></a>

D.Người dùng
E.Kỹ thuật
Giải C
Trên các góc độ quan sát khác nhau sẽ có các định nghĩa khác nhau
- Người sử dụng : HĐH là chương trình phục vụ khai thác hệ thống tính toán một cách thuận lợi
- Người quản lý : HĐH là chương trình phục vụ quản lý chặt chẽ và khai thác tối ưu các tài nguyên của hệ thống.
- QĐ kỹ thuật : HĐH là một chương trình trang bị cho một máy tính cụ thể để tạo ra máy tính logic mới với tài nguyên mới và khả năng mới.
- QĐ hệ thống : HĐH là một hệ thống mô hình hóa, mô phỏng hoạt động của máy tính
28. Trong chế độ hoạt động protected mode của VXL Intel 486, nếu chế độ phân trang được kích hoạt thì số lần truy nhập bộ nhớ để tính ra địa chỉ vật lý của một địa chỉ logic, là (không tính đến lần truy nhập vào địa chỉ vật lý ứng với địa chỉ logic cần tìm):
A.2
B.4
C.5
D.1
E.3
Giải E
32. Hàng đợi nào không có trong hệ điều hành
A.Program Queue
B.Ready Queue
C.Device Queue
D.Job Queue
Giải A
29.Giả thiết có 5 tiến trình đang trong trạng thái sẵn sàng thực hiện với thời gian hoạt động lần lượt là 7, 3, 4, 2, 5) và thời gian xuất hiện theo thứ tự là (0, 1, 2,
3, 4). Hãy tính Thời gian chờ đợi trung bình khi áp dụng thuật đoán điều độ RR với lượng tử thời gian là 3 là
A.0.9
B. 11,0
C. 8.8
D. 10.8


## Trang 13
<a id="p13"></a>

E. 9.8
Giải: C
30. Cấu trúc chương trình nào cho thời gian thực hiện nhanh nhất
A.Cấu trúc liên kết động
B.Cấu trúc Overlays
C.Cấu trúc tuyến tính
D.Cấu trúc nạp động
Giải C
31.Lớp giải thuật dự báo và phòng tránh bế tắc được áp dụng cho các hệ thống
A.Hay xảy ra bế tắc và tổn hại bế tắc gây ra nhỏ
B.Hay xảy ra bế tắc và tổn hại bế tắc gây ra lớn
C.Ít xảy ra bế tắc và tổn hại bế tắc gây ra lớn lớn
D.Tất cả các hệ thống có sử dụng tài nguyên găng
E.Ít xảy ra bế tắc và tổn hại do bế tắc gây ra nhỏ
Giải E
Các phương pháp
- Phòng ngừa: Áp dụng cho hệ thống hay xảy ra bế tắc và tổn thất do bế tắc gây ra lớn
- Phòng tránh: Áp dụng cho hệ thống ít xảy ra bế tắc nhưng tổn hại lớn
- Nhận biết và khắc phục: Áp dụng cho hệ thống ít xảy ra bế tắc và thiệt hại không lớn
32. Phát biểu nào không thuộc về điều kiện để xảy ra bế tắc
A.Không tổ chức chờ đợi trước khi vào đoạn găng
B.Tồn tại tài nguyên găng
C.Không thực hiện phân phối lại tài nguyên găng
D.Xuất hiện chờ đợi vòng tròn


![os-note-hai trang 13](../assets/os-note-hai/p0013.webp)


## Trang 14
<a id="p14"></a>

Giải: A
- Cần có 4 điều kiện sau, không được thiếu điều kiện nào
- Có tài nguyên gang
- Chờ đợi trước khi vào đoạn găng:
- Không có hệ thống phân phối lại tài nguyên găng
- Chờ đợi vòng tròn => tạo ra chu trình không kết thúc
33. Một bộ nhớ có 3 khung trang, hỏi có bao nhiêu lần lỗi trang xảy ra với chiến lược thay thế trang FCFS (Này là FIFO chứ???) và dãy truy cập vào các trang nhớ theo thứ tự: 1 2 3 4 1 2 5 1 2 3 4 5
A.8
B. 9
C. 7
D. 10
Giải:B
<tool>; P/s: giống ví dụ trong slide 91/99 chương 4
Các chiến lược đổi trang:
- FIFO (First In First Out): Vào trước ra trước
- OPT/MIN Thuật toán thay thế trang tối ưu
- LRU (Least Recently Used): Trang có lần sử dụng cuối cách lâu nhất
- LFU (Least Frequently used):Tần suất sử dụng thấp nhất
- MFU (Most Frequently used): Tần suất sử dụng cao nhất
Vùng đệm là gì? Trong hệ thống có những loại vùng đệm nào? Tại sao phải đóng file đã mở trước khi kết thúc một chương trình? (Tự luận)
- Vùng đệm là vùng nhớ trung gian, làm nơi lưu trữ thông tin trong các thao tác vào ra
- Có nhiều cách phân loại vùng đệm
+ Vùng đệm vào và vùng đệm ra


![os-note-hai trang 14](../assets/os-note-hai/p0014.webp)


## Trang 15
<a id="p15"></a>

+ Vùng đệm gắn với thiết bị và vùng đệm gắn với hệ thống
+ Vùng đệm trung chuyển, vùng đệm xử lý và vùng đệm vòng tròn
- Thông tin được đưa ra vùng đệm, và khi nào vùng đệm đầy thì sẽ đưa ra thiết bị. Vì vậy trước khi kết thúc một chương trình, chúng ta cần đóng file để đưa hết thông tin trong vùng đệm ra thiết bị, tránh mất mát thông tin khi thông tin trong vùng đệm chưa được đưa ra. Ngoài ra, việc đóng file còn giúp giải phóng vùng đệm, nhằm phục vụ cho các tiến trình sau.
34. Trong FAT32 kích thước của mỗi phần tử trong bảng FAT là bằng:
Tùy thuộc phiên bản của Hệ điều hành
A.Tùy thuộc kích thước của đĩa
B.16 Byte
C.32 Bit
D.32 Byte
Giải: C
35. Trong các cấu trúc chương trình sau, cấu trúc KHÔNG cho phép thực hiện chương trình có kích thước lớn hơn kích thước bộ nhớ vật lý là
A.Cấu trúc phân đoạn
B.Cấu trúc Overlay
C.Cấu trúc nạp động
D.Cấu trúc tuyến tính
E.Cấu trúc phân trang
Giải: D
CTTT: Không thực hiện được chương trình có kích thước lớn hơn kích thước bộ nhớ vật lý
Hãy giải thích sự khác nhau giữa 2 bộ Job Scheduler và CPU Scheduler (Tự luận) done
Job Scheduler CPU Scheduler
- Long term scheduler
- Chọn tiến trình trình từ job queue
để đưa vào hệ thống
- Thực hiện không thường xuyên
- Short term scheduler
- Chọn tiến trình từ ready queue để
cung cấp CPU
- Thực hiện thường xuyên


**Bảng (nhận dạng tự động):**

| Job Scheduler | CPU Scheduler |
|---|---|
| - Long term scheduler - Chọn tiến trình trình từ job queue để đưa vào hệ thống - Thực hiện không thường xuyên | - Short term scheduler - Chọn tiến trình từ ready queue để cung cấp CPU - Thực hiện thường xuyên |


## Trang 16
<a id="p16"></a>

36. Chức năng nào không phải là chức năng của Hệ điều hành
A.Hỗ trợ người dùng khai thác tài nguyên phần cứng của máy tính
B.Giả lập máy tính ảo
C.Lập trình điều khiển
D.Quản lý tài nguyên của hệ thống
Giải C
Chức năng hệ điều hành: 2 chức năng
- Giả lập một máy ảo.
- Quản lý tài nguyên của hệ thống. (chức năng chính)
37. Cho một chương trình có cấu trúc Overlay gồm các modul và các mức như sau
(slide 33/99)
Mức 0: M0 : 80K (Module M0 có kích thước là 80K)
Mức 1: M1 : 50K; M2 : 70K; M3 : 40K
Mức 2: M4 : 80K, M5 : 60K
Mức 3: M6 : 60K ; M7 : 50
Kích thước bộ nhớ nhỏ nhất để chương trình trên trên có thể thực hiện được là :
A.200KB
B.300K
C.320KB
D.240KB
E.290KB
Giải: E
Khi thực hiện chương trình CT Overlays
- Nạp module mức 0 như chương trình tuyến tính
- Cần tới modul khác, sẽ nạp modul vào mức bộ nhớ tương ứng
- Nếu có modul đồng mức tồn tại, đưa ra bên ngoài
→ 80+70+80+60=290K
38. Một hệ thống file sử dụng chiến lược phân phối vùng lưu trữ theo chỉ mục 3 mức. Mỗi file dùng 1 con trỏ gián tiếp bậc 3 để xác định khối chỉ mục chứa các con trỏ gián tiếp bậc 2. Mỗi con trỏ gián tiếp bậc 2 xác định một khối chỉ mục chứa các con trỏ gián tiếp bậc 1. Mỗi con trỏ gián tiếp bậc 1 xác định một khối chỉ mục chứa các con trỏ trực tiếp. Mỗi con trỏ trực tiếp xác định một khối chứa dữ liệu liệu của file. Giả thiết các khối (block) có kích thước 1024 bytes.
Con trỏ là 32bit. Kích thước lớn nhất của một file là:
A.16GB
B.64MB
C.256GB


## Trang 17
<a id="p17"></a>

D.Giá trị khác
E.8TB
Hãy trình bày các thao tác cơ bản liên quan tới hệ thống file. Các thao tác Open và Close File đóng vai trò gì gì trong cài đặt một hệ thống file (Tự luận)
- Các thao tác cơ bản
+ Tạo file
+ Ghi file
+ Đọc file
+ Xóa file
+ Đóng, mở file
+ Thay đổi vị trí trong file, thu gọn file
+ ....
- Vai trò:
+ Khi thực hiện các thao tác với file, chúng ta phải duyệt thư mục file nhiều lần, dẫn đến việc lãng phí thời gian. Để giải quyết vấn đề đó, các tiến trình phải thực hiện thao tác mở file trước khi thao tác với file, khi đó thông tin của các file đang được mở sẽ được lưu trong
Bảng file mở. Khi có yêu cầu thao tác với file, hệ điều hành chỉ cần tìm kiếm trong bảng file mở.
+ Khi không sử dụng file nữa, chúng ta cần đóng file để loại bỏ phần tử tương ứng trong bảng file mở.
39. Giải thuật Dekker điều độ tiến trình qua đoạn găng KHÔNG đảm bảo điều kiện nào?
A.Khi tài nguyên tự do các tiến trình đều có thể sử dụng tài nguyên găng
B.Không tiến trình nào phải đợi tài nguyên găng vô hạn
C.Chỉ một tiến trình sử dụng tài nguyên tại một thời điểm
D.Các tiến trình phải chờ đợi khi tài nguyên găng đang bị tiến trình khác sử dụng
E.Tiến trình không sử dụng processor khi đợi tài nguyên găng
Giải E
40. Trong hàng đợi yêu cầu truy nhập đĩa, tồn tại theo thứ tự, các yêu cầu truy nhập tới Cylinder 15, 4, 12, 7, 19. Giả thiết đầu đọc đang ở Cylinder số 8. Hãy cho biết tổng quãng đường đầu từ phải dịch chuyển theo thuật toán SSTF là:


## Trang 18
<a id="p18"></a>

A.18
B. 43
C. Giá trị khác
D. 36
E. 19
Giải E <tool> (thực ra không cần đâu :P)
8→7→4→12→15→19
41. Cho 3 tiến trình P1, P2, P3 cùng xuất hiện tại thời điểm t1=0, t2=1, t3=2 thời gian hoạt động của mỗi tiến trình tương ứng là: 24, 3, 4. Tính thời gian chờ đợi trung bình với thuật toán điều phối là FCFS
A.15
B.18
C.16
D.17
Giải: C
<tool>
Giả thiết có 5 tiến trình đang trong trạng thái sẵn sàng thực hiện với thời gian hoạt động lần lượt là 7, 3, 4, 2, 5) và thời gian xuất hiện theo thứ tự là (0, 1, 2, 3,
4). Hãy tính Thời gian chờ đợi trung bình khi áp dụng thuật đoán điều độ RR với lượng tử thời gian là 3 là (Tự luận) 8.8
42. Tình trạng 1 tiến trình phải chờ đợi CPU lâu vô hạn (starvation) có thể xảy ra trong các chiến lược điều phối processor:
A.SRTF và FCFS
B.SRTF và RR
C.SJF và SRTF
D.RR và FCFS


![os-note-hai trang 18](../assets/os-note-hai/p0018.webp)


## Trang 19
<a id="p19"></a>

E. RR và SJF
Giải: C
SJF và SRTF có khả năng xảy ra Starvation nhưng RR và FCFS thì không
43. Phương pháp cung cấp vùng lưu trữ cho file nào loại bỏ được hiện tượng phân đoạn ngoài?
A.Indexed
B.Cả Linked List và Indexed
C.Cả Continuous, Linked List và Indexed
D.Linked List
E.Continuous
Giải B
Linked list
Phân phối liên kết
Indexed
Phân phối chỉ mục
Continuous
Phân phối liên tục
- File được phân phối các
khối nhớ không liên tục.
Cuối mỗi khối là con trỏ,
trỏ tới khối tiếp theo
- Mỗi file có một khối chỉ
mục chính (index block)
chứa danh sách các khối
dữ liệu của file
- Không gây hiện tượng
phân đoạn ngoài
- File được phân phối các
khối nhớ liên tiếp nhau
- Hiện tượng phân đoạn
ngoài
44. Giải thuật điều độ nào dưới đây không đảm bảo tất cả các điều kiện của một thuật toán điều độ tiến trình qua chỗ hẹp
A.Thuật toán Kiểm tra và xác lập mở rộng
B.Kiểm tra và xác lập
C.Phương pháp khóa trong
D.Thuật toán Dekker
E.Kỹ thuật đèn báo
Giải: C + B
Note: Đoạn găng (chỗ hẹp) là đoạn chương trình sử dụng tài nguyên găng
Yêu cầu của thuật toán điều độ TT
- Loại trừ lẫn nhau : Mỗi thời điểm, tài nguyên găng không phải phục vụ vượt quá khả năng của nó
- Tiến triển : Nếu tài nguyên găng còn khả năng phục vụ mà vẫn có TT muốn vào đoạn găng thì TT đó phải được sử dụng tài nguyên găng


**Bảng (nhận dạng tự động):**

| Linked list Phân phối liên kết | Indexed Phân phối chỉ mục | Continuous Phân phối liên tục |
|---|---|---|
| - File được phân phối các khối nhớ không liên tục. Cuối mỗi khối là con trỏ, trỏ tới khối tiếp theo | - Mỗi file có một khối chỉ mục chính (index block) chứa danh sách các khối dữ liệu của file - Không gây hiện tượng phân đoạn ngoài | - File được phân phối các khối nhớ liên tiếp nhau - Hiện tượng phân đoạn ngoài |


## Trang 20
<a id="p20"></a>

- Chờ đợi hữu hạn : Không để tiến trình nằm vô hạn trong đoạn găng
→ Phương pháp khóa trong: Nguyên nhân không đáp ứng yêu cầu điều độ: Hải tiến trình yêu cầu tài nguyên tại một thời điểm→ Vấn đề loại trừ lẫn nhau (trường hợp 1)
+ Vấn đề tiến triển (trường hợp 2) (Slide 121/221)
→ Kiểm tra và xác lập (Test & Set) : Không đảm bảo yêu cầu chờ đợi hữu hạn Tiến trình được vào đoạn găng tiếp theo, sẽ phụ thuộc thời điểm giải phóng tài nguyên của tiến trình đang chiếm giữ
45. Hãy chọn phát biểu hợp lý nhất về lời gọi hệ thống trong hệ điều hành
A.Lời gọi hệ thống nhằm sử dụng các dịch vụ được cấp bởi hệ điều hành
B. Lời gọi hệ thống nhằm hỗ trợ khởi tạo, hủy các tiến trình
C.Lời gọi hệ thống nhằm hỗ trợ truyền thông liên tiến trình
D. Lời gọi hệ thống nhằm cấp phát, thu hồi bộ nhớ đã cấp cho tiến trình
E. Tất cả các câu trả lời khác đều sai
Giải: A
- Lời gọi hệ thống : tạo môi trường giao tiếp giữa chương trình của người sử dụng và HĐH , Chương trình dùng các lời gọi hệ thống để yêu cầu các dịch vụ từ hệ điều hành
- Quản lý tiến trình: khởi tạo tiến trình, hủy tiến trình..
- Quản lý bộ nhớ: cấp phát và giải phóng bộ nhớ…
- Quản lý file: tạo mới, xoá, đọc và ghi file... Quản lý thiết bị vào ra: thực hiện trao đổi vào/ra...
- Trao đổi thông tin với hệ thống lấy/đặt ngày giờ...
- Truyền thông liên tiến trình
46.Một chương trình theo chiến lược phân trang có các yêu cầu truy cập trang như
sau: 1, 2, 3, 4, 2, 5, 4, 1, 3, 5, 3, 2, 3, 2;
Hãy cho biết hệ thống có bao nhiêu lần gặp lỗi trang khi sử dụng Thuật toán FIFO với 3 trang vật lý
A.Không có câu trả lời đúng
B.7
C. 5
D.6
E. 8
Giải: E


## Trang 21
<a id="p21"></a>

47. Phát biểu nào không chính xác với cấu trúc nạp động
A.Không nhất thiết phải đưa toàn bộ chương trình vào bộ nhớ khi thực hiện
B.Tốc độ thực hiện chậm hơn so với cấu trúc tuyến tính
C.Khi cần thiết có thể đưa một số module ra ngoài để giải phóng vùng nhớ
D.Hiệu quả sử dụng bộ nhớ phụ thuộc kinh nghiệm của người dùng
E. Hiệu quả sử dụng chương trình không đổi khi tăng kích thước bộ nhớ vật lý
Giải: E
Overlays:
- Cho phép dùng chương trình có kích thước lớn hơn kích thước hệ điều hành dành cho
- Yêu cầu người sử dụng cung cấp các thông tin phụ
- Hiệu quả sử dụng bộ nhớ phụ thuộc cách tổ chức các module trong chương trình
- Quá trình nạp các modul là động, nhưng chương trình có tính chất tĩnh
- Cung cấp thêm bộ nhớ tự do, hiệu quả vẫn không đổi
48. Giải thuật điều độ nào được cho rằng không gây ra hiện tượng chờ đợi tích cực
A.Thuật toán Kiểm tra và xác lập mở rộng
B.Kiểm tra và xác lập
C. Phương pháp khóa trong
D.Thuật toán Dekker
E.Kỹ thuật đèn báo
Giải: E
49. Thông tin nào không được xem xét đến khi lập lịch tiến trình: Job
Scheduler
a.Thời gian vào ra (I/O)
b.Số lượng tài nguyên tiến trình đang chiếm giữ


![os-note-hai trang 21](../assets/os-note-hai/p0021.webp)


## Trang 22
<a id="p22"></a>

c.Độ ưu tiên
d.Thời điểm xuất hiện trong hàng đợi sẵn sàng
Giải: B
Tiêu chuẩn điều phối: 5 tiêu chuẩn điều phối
- Sử dụng CPU (Lớn nhất) : Mục đích của điều độ là làm CPU hoạt động nhiều nhất có thể
- Thông lượng (throughput) (Lớn nhất) Số lượng tiến trình hoàn thành trong một đơn vị thời gian (TT dài 1tt/h; TT ngắn 10tt/s)
- Thời gian hoàn thành (Nhỏ nhất) Khoảng thời gian từ thời điểm gửi đến hệ thống tới khi quá trình hoàn thành
- Thời gian chờ đợi (Nhỏ nhất) Tổng thời gian chờ trong hàng đợi sẵn sàng
- Thời gian đáp ứng (Nhỏ nhất) Từ lúc gửi câu hỏi cho tới khi câu trả lời đầu tiên được tạo ra
50. Trong chiến lược quản lý bộ nhớ phân chương cố định, số lượng lớn nhất các chương trình được đưa vào bộ nhớ cùng lúc là không đổi
A.Đúng
B.Sai
Giải A
- Bộ nhớ được chia thành n phần
- Mỗi phần gọi là một chương (partition)
- Chương không nhất thiết có kích thước bằng nhau
- Chương được sử dụng như một vùng nhớ độc lập
51. Mỗi một tiến trình luôn phải tồn tại ít nhất một luồng thực thi
A.Đúng
B.Sai
Giải A
52. Hệ thống tính toán có thể ghép nối để làm việc với các thiết bị mới mà không phải cài đặt hệ điều hành lại từ đầu nhờ thỏa mãn tính chất nào?
A.Thuận tiện
B.Tổng quát theo thời gian
C.An toàn
D.Tin cậy
Giải B
- Tổng quát theo thời gian : hệ thống phải có tính kế thừa, hệ thống cần phải có khả năng thích nghi với những thay đổi có thể xảy ra
53. Điều kiện nào sau đây không nằm trong nhóm điều kiện xảy ra bế tắc
A.Tồn tại tài nguyên găng


## Trang 23
<a id="p23"></a>

B.Có sự chia sẻ tài nguyên dùng chung
C.Không có sự thu hồi tài nguyên từ tiến trình đang chiếm giữ
D.Cả ba đều đúng
Giải B
54. Mô hình cài đặt ba luồng nào cho phép tạo nhiều luồng trong không gian người sử dụng đồng thời tận dụng kiến trúc đa xử lý
A.Mô hình một-nhiều
B.Mô hình một-một
C.Mô hình nhiều-nhiều
D.Mô hình nhiều-một
Giải C
55. Tiến trình chuyển từ trạng thái Running sang trạng thái Ready khi hết thời gian sử dụng Processor vật lý.
A.Đúng
B.Sai
Giải:A
Khi đang ở trạng thái Running mà bị ngắt, gián đoạn (tước bỏ CPU) thì quay về trạng thái Ready.
56. Phát biểu nào sau đây không chính xác:
A.Máy in có thể là tài nguyên găng
B.Không đáp án đúng
C.Tập tin có thể là tài nguyên găng
D.Tài nguyên găng là tài nguyên có khả năng sử dụng chung vô hạn
Giải D
57. Phương pháp kiểm tra và xác lập loại bỏ được hiện tượng chờ đợi tích cực
A.Đúng
B.Sai
Giải B
58. Bộ điều phối CPU (CPU-Scheduler) lựa chọn các tiến trình nằm trong hàng đợi thiết bị để phân phối Processor cho nó
A.Đúng
B.Sai
Giải: A
Bộ điều phối CPU - Lựa chọn một trong số các tiến trình đang sẵn sàng trong bộ nhớ và cung cấp CPU cho nó. Các tiến trình phải sắp hàng trong hàng đợi: Hàng đợi
FIFO, Hàng đợi ưu tiên, DSLK đơn giản . . .


## Trang 24
<a id="p24"></a>

59. Hệ thống có một vi xử lý thì chỉ có duy nhất một tiến trình nằm trong bộ nhớ
A.Đúng
B.Sai
Giải A???
60. Theo phương pháp kiểm tra và xác lập, trước khi vào đoạn găng, tiến trình cần phải kiểm tra
A.Mã đoạn găng
B.Khóa chung của tài nguyên
C.Giá trị semaphore của tài nguyên
D.Byte khóa của tiến trình khác
Giải B
Test and Set: TS với tham số là dấu hiệu vào đoạn “găng” của tiến trình. Thủ tục này xử lý biến tổng thể có giá trị là số tiến trình xin vào đoạn găng tại thời điểm được gọi.
Nếu chấp nhận tiến trình vào đoạn “găng” thì TS xóa dấu hiệu xác lập của tiến trình.
61. Cho bảng thông tin của các tiến trình
Tiến trình Thời điểm xuất hiện Thời gian thực hiện
P0 0 7
P1 2 5
P2 5 6
P3 8 4
Thời gian chờ đợi trung bình theo giải thuật FCFS là:
A.5.5
B.3
C.4
D.6.33
Giải A


![os-note-hai trang 24](../assets/os-note-hai/p0024.webp)


## Trang 25
<a id="p25"></a>

62. Tiến trình là một chương trình ứng dụng
A.Đúng
B.Sai
63. Chương trình được xây dựng theo cấu trúc nạp động có thể thực hiện trong vùng nhớ có kích thước nhỏ hơn kích thước chương trình
A.Đúng
B.Sai
64. Hệ thống xử lý theo lô đa chương trình cho phép giảm thời gian rảnh rỗi của
Processor
A.Đúng
B.Sai
Giải A
Hệ thống xử lý theo lô đa chương trình: Cho phép thực hiện nhiều chương trình đồng thời
- Nhược điểm: Chi phí cao cho điều phối processor.
- Ưu điểm : Tiết kiệm bộ nhớ (không cần nạp toàn bộ chương trình vào bộ nhớ), hạn chế thời gian rảnh rỗi của Processor.
Giả sử có 3 tiến trình sử dụng nhiều CPU, với các yêu cầu lần lượt là 10, 20 và
30 đơn vị thời gian. Thời gian xuất hiện của các tiến trình lần lượt là 0, 2 và 6.
Cần bao nhiêu lần chuyển ngữ cảnh ở điểm 0 và cuối. (Tự luận)
65. Trên đồ thị cung cấp tài nguyên, cung yêu cầu xuất phát từ đỉnh của kiểu tài nguyên
A.Đúng
B.Sai
Giải B


## Trang 26
<a id="p26"></a>

66. Nhận xét nào không chính xác cho thuật toán điều phối Round Robin (RR):
A.RR là một thuật toán điều phối không độc quyền
B. RR rất thích hợp với các hệ điều hành hiện nay vì RR giúp cho tính tương tác giữa ứng dụng và end-user tốt hơn
C. RR ưu tiên cho các tiến trình có thời gian sử dụng CPU ngắn
D. RR điều phối các tiến trình theo trình tự vào Ready-List
???????
67. Phương pháp “kiểm tra và xác lập” gặp phải vấn đề nào sau đây
A.Không đáp án đúng
B.Tính tiến triển
C.Tính loại trừ lẫn nhau
D.Chờ đợi tích cực
Trong một hệ thống đơn xử lý (1 processor), cứ mỗi phút có 6 tiến trình mới xuất hiện và mỗi tiến trình này cần CPU phục vụ 7s. Mức độ làm việc hiệu quả của bộ xử lý (CPU utilization) là bao nhiêu % → 70%
= (6*7)*100/60=70%
68. Xét hệ thống gồm 5 TT P0, P1, P2, P3, P4 và 3 TN R0, R1, R2
Tài nguyên R0 có 10 đơn vị, R1 có 5 đơn vị, R2 có 7 đơn vị
Số lượng yêu cầu Tài nguyên lớn nhất vfa lượng tài nguyên đã cấp cho mỗi tiến trình được cho trong bảng sau:
R0 R1 R2 R0 R1 R2
P1 7 5 3 P1 0 1 0
P2 3 2 2 P2 2 0 0
P3 9 0 2 P3 3 0 2
P4 2 2 2 P4 2 1 1


**Bảng (nhận dạng tự động):**

|  | R0 | R1 | R2 |  |  | R0 | R1 | R2 |
|---|---|---|---|---|---|---|---|---|
| P1 | 7 | 5 | 3 |  | P1 | 0 | 1 | 0 |
| P2 | 3 | 2 | 2 |  | P2 | 2 | 0 | 0 |
| P3 | 9 | 0 | 2 |  | P3 | 3 | 0 | 2 |
| P4 | 2 | 2 | 2 |  | P4 | 2 | 1 | 1 |


![os-note-hai trang 26](../assets/os-note-hai/p0026.webp)


## Trang 27
<a id="p27"></a>

P5 4 3 3 P5 0 0 1
MAX ALLOCATION
Tiến trình P1 yêu cầu thêm 1 đơn vị R0 và 2 đơn vị R2?
Hệ thống có an toàn? Đưa ra chuỗi an toàn? (Tự luận)
→ Có, P2 P4 P5 P1 P3
69. Trong hệ thống đa xử lý bất đối xứng, khi chỉ có 1 bộ xử lý được truy cập hàng đợi các tiến trình thì sẽ dẫn đến
A.Sự thất lạc tiến trình
B.Tắc nghẽn tại một bộ xử lý
C.Không câu nào đúng
D.Sự mất cân bằng tải
Giải D?
- Đa xử lý không đối xứng: Chỉ có một processor truy nhập hàng đợi hủy bỏ vấn đề dùng chung cơ sở dữ liệu
70.Một tiến trình khi được cấp phát đủ tài nguyên chỉ còn thiếu CPU tức là nó đã ở trạng thái
A.Sẵn sàng
b.Khởi tạo
C.Thực hiện
D.Chờ đợi
71. Phát biểu nào dưới đây là Sai về tổ chức cây thư mục sử dụng chung
a. Một file có thể là thành phần (là con) của nhiều thư mục khác nhau Thư mục là một file chứa thông tin về các file khác trong hệ thống
b. Khi xóa một thư mục cần phải xóa toàn bộ nội dung (xóa vật lý) tất cả các file và thư mục con của nó
c. Khi xóa một file, nội dung của file vẫn có thể truy nhật được từ thư mục khác Khi duyêt hệ thống file, một file có thể bị duyệt nhiều lần.
Giải B → không cần, có thể xóa logic
72.Thao tác cơ bản nào dưới đây được sử dụng để tránh phải duyệt thư mục file quá nhiều lần khi làm việc với file
a. Create File
b. Open file
c. Delete File


## Trang 28
<a id="p28"></a>

d. Read File
e. Write File
73. Một hệ thống file sử dụng chiến lược phân phối vùng lưu trữ theo chỉ mục 3 mức. Mỗi file dùng 1 con trỏ gián tiếp bậc 3 để xác định khối chỉ mục chứa các con trỏ gián tiếp bậc 2. Mỗi con trỏ gián tiếp bậc 2 xác định một khối chỉ mục chứa các con trỏ gián tiếp bậc 1. Mỗi con trỏ gián tiếp bậc 1 xác đinh một khối chỉ mục chứa các con trỏ trực tiếp. Mỗi con trỏ trực tiếp xác định một khối chứa dữ liệu của file. Giả thiết các khối (block) có kích thước 1024 bytes. con trỏ là 32bit. Kích thước lớn nhất của một file là:
a. 256GB
b. 64MB
c. 8TB
d. 16GB
e. Giá trị khác
→ 1 khối có 1024 / 4 = 256 con trỏ, 2^8 * 2^8 * 2^8 * 2^10 B = 16GB
74.Một phần tử trong bảng phân chương có giá trị như sau
80 01 01 00 07 7F BF 67 3F 00 00 00 C1 CB 4B 00
Hãy cho biết phân vùng tương ứng kết thúc ở cylinder số hiệu bao nhiêu?
a. 715
b. 1023
c. 615
d. 414
Giải: C
0001 → 0000 0000 0000 0001 → Cyl=0; Sec =1
67BF → 0110 0111 1011 1111 → Cyl = 615 ;Sec =63
004BCBC1 → 4967361
7F→ 127
75.40 Byte đầu tiên trong Bootsector của một đĩa sử dụng FAT 32 có giá trị như sau.
EB 58 90 4D 53 44 4F 53 35 2E 30 00 02 10 24 03
02 00 00 00 00 F8 00 00 3F 00 FF 00 00 08 00 00
00 E8 F3 01 6E 3E 00 00
Hãy cho biết số hiệu sector đầu tiên của vùng dữ liệu so với sector đầu tiên của phân vùng (3 Points)
a. 34816
b. 34817


## Trang 29
<a id="p29"></a>

c. 32768
d. 32769
e. 32027
00 02h - 2 bytes: Kích thước một sector: 512B
Số sector đứng trước bảng FAT thứ nhấ 24 03 → 03 24 → 804 (hex→dec)
02h - 1 byte: Số bảng FAT: 2.
0000 - 2 bytes: Số phần tử của ROOT: 0 (kích thước một phần tử ROOT là 32B) => kích thước ROOT chiếm 31.25 sectors = 0*32/512.
Só sector bảng fat 0000 - 00003E6E → 15982
Số sector ẩn 00000800 → 2048
→ 15982 * 2 + 804 = 32768
76.Phát biểu nào dưới đây là SAI về phương pháp cung cấp vùng lưu trữ cho file theo chỉ mục một mức (Indexed Allocation)
a. Tồn tại hiện tượng phân đoạn ngoài
b. Cho phép truy nhập trực tiếp
c. Bị giới hạn về kich thước của file Tồn tại hiện tượng phân đoạn trong
d. Lãng phí vùng lưu trữ khi file có kích thước nhỏ
Giải A
Note:
1 mức: trực tiếp
2 mức: gián tiếp
77.Một phần tử trong bảng phân chương có giá trị như sau
00 00 C1 FF 0F C1 FF FF 50 2F F7 01 B0 23 B1 02
Hãy cho biết phân vùng tương ứng bắt đầu ở cylinder số hiệu bao nhiêu?
(3 Points)
a. 1023
b. 1024
c. 2190
d. 2191
e. 1876
→ 32976720 /63/194 ra 2698
78.Hệ thống có 3 tiến trình dùng chung một tài nguyên găng. Nhu cầu tài nguyên lớn nhất của mỗi tiến trình lần lượt là 4, 3, 5 đơn vị. Lượng đơn vị tài nguyên nhỏ nhất để hệ thống không bao giờ rơi vào tình trạng bế tắc trong mọi chế độ hoạt động là
A.10
B.5


## Trang 30
<a id="p30"></a>

C.12
D.8
E. Đáp án khác
Giải: A
→ (4-1)+(3-1)+(5-1)+1=10
79. Trong một hệ thống phân chia thời gian, processor buộc phải chuyển cho một tiến trình khác khi
A. Tiến trình đang thực hiện thực hiện một chương trình con
B. Một yêu cầu vào ra thực hiện xong
C. Tiến trình đang thực hiện hết thời gian sử dụng processor
D. Tiến trình đang thực hiện tết thúc
E. Một tiến trình mới xuất hiện trong hệ thống
Giải: A C D
80. Giả thiết có 5 tiến trình đang trong trạng thái sẵn sàng thức hiện với các tham số như sau (thời gian tính theo đơn vị ms)
Thời gian chờ đợi trung bình khi áp dụng thuật đoán điều độ SJF là
TT Tg Thực hiện Tđ đến
P1 7 0
P2 3 1
P3 4 2
P4 2 3
P5 5 4
A.8.8
B.6.8
C.5.0
D.6.4
E.7.0
Giải: B
81.Đặc điểm KHÔNG thuộc về chiến lược quản lý bộ nhớ theo phương pháp phân chương cố định là
A.Chiến lược phân chương cố định có tất cả đặc điểm này
B.Tồn tại hiện tượng phân đoạn ngoài
C.Tồn tại hiện tượng phân đoạn trong
D. Hệ số song song không đổi
E. Không cho phép thực hiện chương trình lớn hơn kích thước bộ nhớ vật lý


**Bảng (nhận dạng tự động):**

| TT | Tg Thực hiện | Tđ đến |
|---|---|---|
| P1 | 7 | 0 |
| P2 | 3 | 1 |
| P3 | 4 | 2 |
| P4 | 2 | 3 |
| P5 | 5 | 4 |


## Trang 31
<a id="p31"></a>

Giải: B???
Phân chương cố định:
- Đơn giản, dễ tổ chức bảo vệ
- Giảm thời gian tìm kiếm
- Phải sao các modul điều khiển ra làm nhiều bản và lưu ở nhiều nơi
- Hệ số song song không thể vượt quá n
- Bị phân đoạn bộ nhớ (Phân đoạn ngoài)
Phân chương động:
- Không phải sao lưu modul điều khiển ra nhiều nơi
- Tăng/giảm hệ số song song tùy theo số lượng và kích thước chương trình
- Không thực hiện được chương trình có kích thước lớn hơn kích thước bộ nhớ vật lý
- Gây ra hiện tượng rác :Bộ nhớ không được sử dụng, nhưng cũng không nằm trong DS quản lý bộ nhớ tự do
- Gây ra hiện tượng phân đoạn ngoài
- Gây ra hiện tượng phân đoạn trong
82. Xét hệ thống gồm 5 TT P0, P1, P2, P3, P4 và 3 TN R0, R1, R2
Tài nguyên R0 có 3 đơn vị, R1 có 14 đơn vị, R2 có 12 đơn vị
Số lượng yêu cầu Tài nguyên lớn nhất vfa lượng tài nguyên đã cấp cho mỗi tiến trình được cho trong bảng sau:
R0 R1 R2 R0 R1 R2
P1 0 0 1 P1 0 0 1
P2 1 7 5 P2 1 0 0
P3 2 3 5 P3 1 3 5
P4 0 6 5 P4 0 6 3
P5 0 6 5 P5 0 0 1
MAX ALLOCATION
→ Hệ thống an toàn với dãy: P1, P3, P5, P2, P4
83.Tiêu chuẩn thời gian chờ đợi trong các giải thuật điều độ CPU đề cập tới tổng thời gian tiến trình ở trạng thái
A.Sẵn sàn thực hiện và thực hiện
B.Sẵn sàng thực hiện
C.Chờ đợi kết quả vào ra và thực hiện
D.Chờ đợi tới lượt sử dụng procesor và chờ đợi kết quả vào ra
E.Chờ đợi kết quả vào ra
Giải B


## Trang 32
<a id="p32"></a>

84.Hãy cho biết các trang còn lại trong bộ nhớ sau khi kết thúc dãy truy nhập sau:
1, 2, 3, 4, 2, 5, 4, 1, 3, 5, 3, 2, 3, 2;
nếu hệ thống có 3 trang vật lý và sử dụng Thuật toán đổi trang FIFO
A.1, 2, 3
B.1, 3, 5
C.Không có câu trả lời đúng
D.1, 2, 5
E.2, 3, 5
Giải A
85.Hãy chỉ ra thuật ngữ không nằm cùng nhóm với các thuật ngữ còn lại
A.Next-Fit
B. First-Fit
C.Best-Fit
D.LRU
E.Buddy - Allocation
86.Khái niệm phân mảnh bộ nhớ là
A.Vùng nhớ không sử dụng nằm giữa 2 tiến trình bất kỳ
B.Vùng nhớ tự do, được quản lý đầy đủ nhưng nằm rải rác nên không dùng được
C. Vùng nhớ được cấp cho tiến trình nhưng không được tiến trình sử dụng
D.Vùng nhớ không được sử dụng nhưng không được quán lý đầy đủ
E. Vùng nhớ mà tiến trình không được phép truy cập tới
87.Chọn phải biểu KHÔNG chính xác về đồ thị chờ đợi
A.Không tồn tại các đỉnh kiểu tài nguyên
B. Thu được từ đồ thị cung cấp tài nguyên.
C.Các cung trên đồ thị biểu diễn mỗi quan hệ chờ đợi giữa các tiến trình trong hệ thống
D.Trên đồ thị có chu trình, hệ thống có bế tắc
E.Chỉ sử dụng hiệu quả khi các tài nguyên chỉ có đúng một đơn vị
Giải: D
Có chu trình → có khả năng có bế tắc
88.Hệ thống xử lý theo lô đa chương trình KHÔNG thực hiện nhiệm vụ nào dưới đậy?
A.Duy trì nhiều chương trình trong bộ nhớ
B.Chuyển processor cho tiến trình khác khi tiến trình đang thực hiên yêu cầu vào ra
C.Chuyển processor cho tiến trình khác sau mỗi khoảng thời gian xác định
D.Nạp một phần chương trình cần thực thi vào bộ nhớ khi thực hiện
E.Bảo vệ không gian nhớ giữa các tiến trình


## Trang 33
<a id="p33"></a>

Giải C
//Hệ Thống phân chia thời gian: Chuyển processor cho tiến trình khác sau mỗi khoảng thời gian xác định
89. Xét hệ thống gồm 5 TT P0, P1, P2, P3, P4 và 3 TN R0, R1, R2
Tài nguyên R0 có 3 đơn vị, R1 có 9 đơn vị, R2 có 12 đơn vị
Số lượng yêu cầu Tài nguyên lớn nhất vfa lượng tài nguyên đã cấp cho mỗi tiến trình được cho trong bảng sau:
R0 R1 R2 R0 R1 R2
P1 0 0 1 P1 0 0 5
P2 1 0 0 P2 1 0 0
P3 1 3 5 P3 1 3 5
P4 0 6 3 P4 3 0 3
P5 0 0 1 P5 2 0 1
MAX ALLOCATION
→ Hệ thống bế tắc với các tiến trình: P1, P3, P4
90. Giả thiết trang vật lý có kích thước 1000B. Địa chỉ tương đối 2356 của một chương trình kích thước 3872B là bao nhiêu nếu các trang logic của chương trình đã được nạp theo thứ tự vào bộ nhớ vật lý tại các trang 7, 4 9, 6
→ 9356
Số trang logic trong không gian tiến trình = Kích thước không gian tiến trình/Kích thước trang = 3872/1000= 3 dư 872
91.Hãy chỉ ra phát biểu KHÔNG chính xác về luồng (thread) trong hệ diều hành
A. Mỗi một tiến trình luôn phải tồn tại ít nhất một luồng thực thi
B. Các luồng trong một tiến trình dùng chung không gian địa chỉ dữ liệu và lệnh
C. Mô hình lập trình đa luồng cho phép tăng tính đáp ứng của hệ thống
D. Trên hệ thống đơn vi xử lý, thực chất các luồng trong một tiến trình thực hiện tuần tự
E. Các luồng trong một tiến trình chia sẻ nhau không gian ngăn xếp của tiến trình
Giải E
92. Hãy cho biết các trang còn lại trong bộ nhớ sau khi kết thúc dãy truy nhập sau:
1, 2, 3, 4, 2, 5, 4, 1, 3, 5, 3, 2, 3, 2;


**Bảng (nhận dạng tự động):**

|  | R0 | R1 | R2 |  |  | R0 | R1 | R2 |
|---|---|---|---|---|---|---|---|---|
| P1 | 0 | 0 | 1 |  | P1 | 0 | 0 | 5 |
| P2 | 1 | 0 | 0 |  | P2 | 1 | 0 | 0 |
| P3 | 1 | 3 | 5 |  | P3 | 1 | 3 | 5 |
| P4 | 0 | 6 | 3 |  | P4 | 3 | 0 | 3 |
| P5 | 0 | 0 | 1 |  | P5 | 2 | 0 | 1 |
| MAX |  |  |  |  | ALLOCATION |  |  |  |


## Trang 34
<a id="p34"></a>

nếu hệ thống có 3 trang vật lý và sử dụng Thuật toán đổi trang LRU
A. Không có câu trả lời đúng
B. 1, 3, 5
C. 2, 3, 5
D. 2, 4, 5
E. 1, 3, 4
Giải C
93. Chọn giải thích hợp lý nhất cho phát biểu: Tiến trình đa luồng nhanh hơn tiến trình đơn luồng
A. Sai do tiến trình đa luồng và tiến trình đơn luồng có tốc độ thực hiện như nhau
B. Luôn đúng. Do vậy trong các hệ điều hành tiên tiến mới sử dụng mô hình này
C. Luôn sai, do phải tốn thời gian chuyển đổi giữa các luồng trong tiến trình đa luồng
D. Đúng khi tiến trình thực hiện nhiều tính toán
E. Đúng khi tiến trình thực hiện nhiều vào ra
94. Chọn câu trả lời phù hợp nhất: Hệ thống chuyển processor cho tiến trình khác khi một tiến trình đang ở trang thái thực hiện yêu cầu vào ra để nhằm mục đích
A. Cho phép tiến trình kết thúc đúng hạn
B. Tăng tốc độ hoạt động của thiết bị vào ra
C. Giảm thời gian chờ đợi của người dùng
D. Giảm thời gian rảnh của Processor
E. Chia sẻ bộ nhớ giữa các tiến trình
95. Hãy cho biết phát biểu nào dưới đây về thuật toán người quản lý nhà băng là đúng
A. Thuật toán người quản lý nhà băng chỉ ra bế tắc nhưng không ngăn ngừa bế tắc
B. Thuật toán người quản lý nhà băng được sử dụng để ngăn ngừa bế tắc xảy ra
C. Thuật toán người quản lý nhà băng dùng để chỉ ra bế tắc
D. Thuật toán người quản lý nhà băng yêu cầu biết độ ưu tiên của tiến trình
E. Thuật toán người quản lý nhà băng không cần biết trước về nhu cầu cực đại của mỗi tiến trình
96. Trong đồ thị cung cấp tài nguyên, một cung đi từ đỉnh tiến trình P tới đỉnh tài nguyên R và biểu diễn bởi nét đứt (P -----> R) biểu diễn
A. Tiến trình P đang yêu cầu tài nguyên R
B. Tiến trình P có thể yêu cầu R trong tương lai
C. Tất cả các câu trả lời khác đều sai
D. Tiến trình P đang sử dụng tài nguyên R


## Trang 35
<a id="p35"></a>

E. Tiến trình P đợi tài nguyên R được giải phóng
97.
Giả thiết: Đối tượng trong đoạn 1 có vị trí tương đối trongđoạn là 1200, kích thước trang 1000 → Số trang trong đoạn 1 là 1, số trang vật lý là 8 → địa chỉ:1200%1000 +
8*1000 = 8200.
98. Một chương trình có cấu trúc theo chiến lược phân đoạn, khi thực hiện bảng quản lý đoạn của ct có giá trị như bảng SCB bên dưới
M A L
0 1 252 600
1 1 2300 14
2 1 90 100
3 1 1370 580
4 1 1952 96
SBC
A <3,400> 1770
B <0,430> 680
C <1,10> 2310
D <4,112> x


**Bảng (nhận dạng tự động):**

|  | M | A | L |
|---|---|---|---|
| 0 | 1 | 252 | 600 |
| 1 | 1 | 2300 | 14 |
| 2 | 1 | 90 | 100 |
| 3 | 1 | 1370 | 580 |
| 4 | 1 | 1952 | 96 |


**Bảng (nhận dạng tự động):**

| A | <3,400> | 1770 |
|---|---|---|
| B | <0,430> | 680 |
| C | <1,10> | 2310 |
| D | <4,112> | x |


![os-note-hai trang 35](../assets/os-note-hai/p0035.webp)


## Trang 36
<a id="p36"></a>

Địa chỉ logic
Với các yêu cầu truy được cho trong bảng địa chỉ logic ở trên hãy cho biết địa chỉ logic sinh ra kết quả sau:
- Địa chỉ vật lý 980 → A
- Lỗi truy nhập → D
- Địa chỉ logic <2,70> sinh ra địa chỉ vật lý → 160
- Địa chỉ vật lý 682 → B
- Địa chỉ vật lý 1530 thuộc về đoạn nào? → Đoạn 3
98. Một thư mục con trong hệ thống FAT32 có thuộc tính ẩn. Hãy cho biết giá trị byte thuộc tính trong bảng ghi file ứng với thư mục con này là (1)
A. 0x11
B. 0x12
C. 0x13
D. 0x02
E. 0x03
99. Ngày tạo file 474A → 4A47 → 07/02/2017
100. Chiến lược truy cập đĩa → chờ đợi vô hạn SSTF
101. FAT32, giá trị để đánh dấu cluster cuối cùng của một file
0x0FFFFFF8 - 0x0FFFFFFF
0x0FFFFFF7 : file bị hỏng
102. Ngắt xuất hiện do hoạt động của tiến trình gây ra là ngắt: Ngắt bên trong
103. 0x0F → 0000 1111 → Long File Name
104. Đang ở 8 → 15, 4, 12, 7, 19 → SSTF: 8 7 4 12 15 19
Giả thiết and/chị nằm trong nhóm xây dựng hệ điều hành BKOS - hệ điều hành đã được đưa vào sử dụng tới phiên bản 2.0. Để nâng cấp lên phiên bản 3.0, một thành viên của nhóm đề nghị thêm vào mọi lời gọi hệ thống một tham số để chứa mã của trả về của dịch vụ. (Hiện tại, hệ thống đang sử dụng mã trả về với giá trị -1 khi gặp lỗi, 0 khi thành công). Với phương pháp thêm tham số này, sử dụng lời gọi hệ thống sẽ linh hoạt hơn. Tuy nhiên nhiều thành viên trong nhóm đã phản đối ý kiến này.
a. Dựa trên các tính chất của hệ điều hành, hãy cho biết tại sao ý kiến này bị phản đối?


## Trang 37
<a id="p37"></a>

b. Nếu vẫn muốn áp dụng sáng kiến trên, cần thự hiện như thế nào? Hệ quả (nếu có)
→ Lý do: vi phạm tính kế thừa. Ứng dụng đang dùng dịch vụ cũ khi nâng cấp lên phiên bản 3.0 sẽ không sử dụng được lời gọi hệ thống của phiên bản 2.0, do đó ứng dụng cũng phải nâng cấp lên phiên bản mới.
→ Cách xử lý:
- Thông báo và đưa ra hướng dẫn cho người dùng làm cách nào để chương trình trên phiên bản 2.0 vẫn chạy được trên phiên bản 3.0.
- Giữ cái cũ, thêm cái mới. Hệ quả: hệ điều hành cồng kềnh, nặng nề hơn.
Cho một đồ thi cung cấp tài nguyên như hình vẽ.
a. Hãy mô tả trạng thái hiện tại của hệ thống (bao nhiêu tiến trình, tài nguyên, tiến trình nào đang sử dụng tài nguyên nào)
b. Hãy cho biết hệ thống có đang ở trong tình trạng bế tắc hay không?
c. Nếu tiến trình P1 giải phóng tài nguyên R3 và hệ thống cung cấp tài nguyên R3 cho P4. Hệ thống có an toàn không? Giải thích
Note: Những kiến thức cần ôn tập:
- Lý thuyết: Chú ý những phần kiến thức yêu cầu liệt kê/ so sánh.
- Bài tập: Bài tập điều phối CPU, Bài tập điều độ tiến trình, Thuật toán Banker,
Điều độ tiến trình bằng Semaphore, Đồ thị cung cấp tài nguyên, Các thuật toán đổi trang, Tính số trang bị lỗi, , Vài câu về tính bộ nhớ, bảng phân chương & bảng phân đoạn, Dịch bảng Fat,MBR, ROOT,.. Tính số sector, đọc số hiệu sector, cylinder (không nên nhầm giữa sector và cyl, thầy nhắc rồi :<)
- Chú ý: 1 word: một giá trị 16-bit (quan điểm lập trình)
- Chú ý: <LINK> Ví dụ về giải mã bảng phân chương, Fat16 và Fat32, Chiến lược phân trang và chiến lược đổi trang
- GK có một bài đáp án = 24 thầy chỉ nhắc là kết quả phải là số chia hết cho 4, còn đề dài nên mk quên r :’#


![os-note-hai trang 37](../assets/os-note-hai/p0037.webp)


## Trang 38
<a id="p38"></a>

…. Chắc hết rồi đó :3
