# IT3070-Five.pdf

- doc_id: `os-lec-ch05`
- nguồn: `operating-systems/lectures/IT3070-Five.pdf`
- loại: slides
- số trang: 243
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
1 / 108


![os-lec-ch05 trang 1](../assets/os-lec-ch05/p0001.webp)


## Trang 2 — Chương 5: Quản lý hệ thống file
<a id="p2"></a>

Chương 5: Quản lý hệ thống file
Chương 5 Quản lý hệ thống file
2 / 108


![os-lec-ch05 trang 2](../assets/os-lec-ch05/p0002.webp)


## Trang 3–7 — Giới thiệu Bộ nhớ ngoài (đĩa từ, băng từ, đĩa quang,..): dung lượng lớn và cho phép lưu trữ lâu dài
<a id="p7"></a>

Chương 5: Quản lý hệ thống file
Giới thiệu
Bộ nhớ ngoài (đĩa từ, băng từ, đĩa quang,..): dung lượng lớn và cho phép lưu trữ lâu dài
Được người dùng sử dụng lưu trữ dữ liệu và chương trình
Dữ liệu và chương trình được lưu dưới dạng file (tập tin/tệp)
⇒ Tạo nên hệ thống file
Hệ thống file gồm 2 phần riêng biệt
Các file: Chứa dữ liệu/chương trình của hệ thống/người dùng
Cấu trúc thư mục : Cung cấp các thông tin về file
Hệ thống file lớn ⇒ Quản lý như thế nào?
Các thuộc tính của file, thao tác cần phải cung cấp?
Lưu trữ và truy xuất dữ liệu trên thiết bị lưu trữ như thế nào?
Phương pháp cung cấp không gian lưu trữ, quản lý vùng tự do
⇒Khó khăn phải trong suốt với người dùng (tính thuận tiện)
Các file dữ liệu /chương trình có thể sử dụng chung
Đảm bảo tính toàn vẹn dữ liệu và loại bỏ truy nhập bất hợp lệ?
Dữ liệu không lưu trữ tập trung ⇒ hệ thống file phân tán
Truy nhập file từ xa, đảm bảo tính toàn vẹn...
3 / 108


![os-lec-ch05 trang 7](../assets/os-lec-ch05/p0007.webp)


## Trang 8 — Nội dung chính Hệthống file
<a id="p8"></a>

Chương 5: Quản lý hệ thống file
Nội dung chính
1 Hệ thống file
2 Cài đặt hệ thống file
3 Tổ chức thông tin trên đĩa từ
4 Hệ thống FAT
4 / 108


![os-lec-ch05 trang 8](../assets/os-lec-ch05/p0008.webp)


## Trang 9 — Nội dung chính Hệthống file
<a id="p9"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
Nội dung chính
1 Hệ thống file
2 Cài đặt hệ thống file
3 Tổ chức thông tin trên đĩa từ
4 Hệ thống FAT
5 / 108


![os-lec-ch05 trang 9](../assets/os-lec-ch05/p0009.webp)


## Trang 10 — Hệthống file
<a id="p10"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
1 Hệ thống file
Khái niệm file
Cấu trúc thư mục
6 / 108


![os-lec-ch05 trang 10](../assets/os-lec-ch05/p0010.webp)


## Trang 11 — Giới thiệu Thông tin lưu trữ trên nhiều phương tiện/thiết bị lưu trữ khác nhau
<a id="p11"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Giới thiệu
Thông tin lưu trữ trên nhiều phương tiện/thiết bị lưu trữ khác nhau
Ví dụ: Đĩa từ, băng từ, đĩa quang...
Thiết bị lưu trữ được mô hình như một mảng của các khối nhớ
File là tập thông tin ghi trên thiết bị lưu trữ.
File là đơn vị lưu trữ của hệ điều hành trên bộ nhớ ngoài
File bao gồm dãy các bits, bytes, dòng, bản ghi,... mang ý nghĩa được định nghĩa bởi người tạo ra
Cấu trúc của file được định nghĩa theo loại file
File văn bản: Chuỗi ký tự tổ chức thành dòng
File đối tượng: Bytes được tổ chức thành khối để chương trình liên kết (linker) hiểu được
File thực thi: Chuỗi các mã lệnh có thể thực hiện trong bộ nhớ
. . .
7 / 108


![os-lec-ch05 trang 11](../assets/os-lec-ch05/p0011.webp)


## Trang 12–18 — Các thuộc tính file Tên file (Name): Chuỗi ký tự (hello.c)
<a id="p18"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thuộc tính file
Tên file (Name): Chuỗi ký tự (hello.c)
Thông tin lưu dưới dạng người dùng có thể đọc được
Có thể phân biệt chữ hoa/chữ thường
Đảm bảo tính độc lập của file với tiến trình, người dùng...
A tạo file hello.c bằng notepad trên hệ Windows
B dùng emacs trên linux sửa lại file bởi xác định tên hello.c
Định danh (Identifier): Thẻ xác định duy nhất một file
Kiểu (Type): Dùng cho hệ thống hỗ trợ nhiều kiểu file
Có thể xác định kiểu file dựa trên một phần của tên file
Ví dụ: .exe, .com/ .doc, .txt/ .c, .jav, .pas/ .pdf, .jpg,...
Dựa trên kiểu, HĐH sẽ thao tác trên tập tin phù hợp
Thực hiện file thực thi mà file nguồn đã sửa ⇒ Dịch lại
Nháy đúp vào một file văn bản (*.doc)⇒ Gọi word processor
Vị trí (Position): Trỏ tới thiết bị và vị trí của file trên đó
Kích thước (Size): Kích thước hiện thời/ tối đa của file
Bảo vệ (Protection): Điều khiển truy nhập: Ai có thể đọc/ghi..
Thời gian (Time): Thời điểm tạo, sửa đổi, sử dụng cuối ...
8 / 108


![os-lec-ch05 trang 18](../assets/os-lec-ch05/p0018.webp)


## Trang 19–21 — Các thuộc tính file (tiếp tục) Thuộc tính file được lưu trong cấu trúc dữliệu: Bản ghi file Các bản ghi file được lưu giữtrong Thư mục file
<a id="p21"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thuộc tính file (tiếp tục)
Thuộc tính file được lưu trong cấu trúc dữ liệu: Bản ghi file
Có thể chỉ chứa tên file và định danh file; định danh file xác định các thông tin còn lại
Kích thước từ vài bytes lên tới kilobytes
Các bản ghi file được lưu giữ trong Thư mục file
Kích thước có thể đạt tới Megabytes
Thường được lữu trữ trên thiết bị nhớ ngoài
Được đưa từng phần vào bộ nhớ khi cần thiết
Thư mục file
Không gian lưu trữ
hello.c
vị trí
hdh.pdf
vị trí
hello.c hdh.pdf
Bản ghi file
9 / 108


![os-lec-ch05 trang 21](../assets/os-lec-ch05/p0021.webp)


## Trang 22 — Các thao tác cơ bản
<a id="p22"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản
1 Tạo file (Create)
2 Ghi file (Write)
3 Đọc file (Read)
4 Thay đổi vị trí trong file (Seek)
5 Xóa file (Delete)
6 Thu gọn file (Truncate)
7 . . .
10 / 108


![os-lec-ch05 trang 22](../assets/os-lec-ch05/p0022.webp)


## Trang 23 — Các thao tác cơ bản : Tạo file Create(SoNT.dat) Thư mục file
<a id="p23"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản : Tạo file
Thư mục file
Không gian lưu trữ
hello.c
vị trí
hello.c
Create(SoNT.dat)
11 / 108


![os-lec-ch05 trang 23](../assets/os-lec-ch05/p0023.webp)


## Trang 24–26 — Các thao tác cơ bản : Tạo file Create(SoNT.dat) Thư mục file
<a id="p26"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản : Tạo file
Thư mục file
Không gian lưu trữ
hello.c
vị trí
hello.c
Create(SoNT.dat)
SoNT.dat
vị trí
19/04/2011
Tìm vùng tự do trong không gian lưu trữ của hệ thống file
Cung cấp vùng trống như thế nào?
Tạo một phần tử mới trong thư mục file
Lưu tên file, vị trí của file và các thông tin khác
11 / 108


![os-lec-ch05 trang 26](../assets/os-lec-ch05/p0026.webp)


## Trang 27–28 — Các thao tác cơ bản : Ghi file Write(SoNT.dat, 17) Thư mục file
<a id="p28"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản : Ghi file
Thư mục file
Không gian lưu trữ
hello.c
vị trí
SoNT.dat
vị trí
19/04/2011
kiemtra.pdf
hello.c
2
3
5
Write(SoNT.dat, 17)
SoNT.dat
vị trí
19/04/2011
Lời gọi hệ thống Write() yêu cầu tên file và dữ liệu được ghi
Dùng tên file, tìm kiếm file trong thư mục file
12 / 108


![os-lec-ch05 trang 28](../assets/os-lec-ch05/p0028.webp)


## Trang 29–33 — Các thao tác cơ bản : Ghi file Write(SoNT.dat, 17) Thư mục file Write(SoNT.dat, 19) Write(SoNT.dat, 23) Write(SoNT.dat, 29)
<a id="p33"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản : Ghi file
Thư mục file
Không gian lưu trữ
hello.c
vị trí
SoNT.dat
vị trí
19/04/2011
kiemtra.pdf
hello.c
2
3
5
Write(SoNT.dat, 17)
17
Write(SoNT.dat, 19)
19
Write(SoNT.dat, 23)
23
wp
Write(SoNT.dat, 29)
29
Lời gọi hệ thống Write() yêu cầu tên file và dữ liệu được ghi
Dùng tên file, tìm kiếm file trong thư mục file
Dựa vào trường vị trí, tìm vị trí của file trên thiết bị lưu trữ
Hệ thống lưu con trỏ ghi (write pointer) để chỉ ra vị trí ghi
Con trỏ ghi thay đổi sau mỗi thao tác ghi
12 / 108


![os-lec-ch05 trang 33](../assets/os-lec-ch05/p0033.webp)


## Trang 34–35 — Các thao tác cơ bản : Đọc file Buf =Read(SoNT.dat) Thư mục file
<a id="p35"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản : Đọc file
Thư mục file
Không gian lưu trữ
hello.c
vị trí
SoNT.dat
vị trí
19/04/2011
kiemtra.pdf
hello.c
2
3
5
17
19
23
29
Buf =Read(SoNT.dat)
SoNT.dat
vị trí
19/04/2011
Lời gọi hệ thống Read() yêu cầu tên file và vùng đệm ghi KQ
Dùng tên file, tìm kiếm file trong thư mục file
13 / 108


![os-lec-ch05 trang 35](../assets/os-lec-ch05/p0035.webp)


## Trang 36–40 — Các thao tác cơ bản : Đọc file Buf =Read(SoNT.dat) Thư mục file Buf : 29
<a id="p40"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản : Đọc file
Thư mục file
Không gian lưu trữ
hello.c
vị trí
SoNT.dat
vị trí
19/04/2011
kiemtra.pdf
hello.c
2
3
5
17
19
23
29
Buf =Read(SoNT.dat)
rp
Buf : 29
Lời gọi hệ thống Read() yêu cầu tên file và vùng đệm ghi KQ
Dùng tên file, tìm kiếm file trong thư mục file
Dựa vào trường vị trí, tìm vị trí của file trên thiết bị lưu trữ
Hệ thống lưu con trỏ đọc (read pointer) chỉ ra vị trí được đọc
Con trỏ đọc thay đổi sau mỗi thao tác đọc dữ liệu
13 / 108


![os-lec-ch05 trang 40](../assets/os-lec-ch05/p0040.webp)


## Trang 41 — Các thao tác cơ bản : Đọc file Buf =Read(SoNT.dat) Thư mục file
<a id="p41"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản : Đọc file
Thư mục file
Không gian lưu trữ
hello.c
vị trí
SoNT.dat
vị trí
19/04/2011
kiemtra.pdf
hello.c
2
3
5
17
19
23
29
Buf =Read(SoNT.dat)
Lời gọi hệ thống Read() yêu cầu tên file và vùng đệm ghi KQ
Dùng tên file, tìm kiếm file trong thư mục file
Dựa vào trường vị trí, tìm vị trí của file trên thiết bị lưu trữ
Hệ thống lưu con trỏ đọc (read pointer) chỉ ra vị trí được đọc
Con trỏ đọc thay đổi sau mỗi thao tác đọc dữ liệu
Dùng một con trỏ cho cả thao tác đọc và ghi: con trỏ file
13 / 108


![os-lec-ch05 trang 41](../assets/os-lec-ch05/p0041.webp)


## Trang 42–43 — Các thao tác cơ bản : Xóa file Delete(SoNT.dat) Thư mục file
<a id="p43"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản : Xóa file
Thư mục file
Không gian lưu trữ
hello.c
vị trí
SoNT.dat
vị trí
19/04/2011
kiemtra.pdf
hello.c
Delete(SoNT.dat)
2
3
5
17
19
23
29
SoNT.dat
vị trí
19/04/2011
Dùng tên file, tìm kiếm file trong thư mục file
14 / 108


![os-lec-ch05 trang 43](../assets/os-lec-ch05/p0043.webp)


## Trang 44 — Các thao tác cơ bản : Xóa file Delete(SoNT.dat) Thư mục file
<a id="p44"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản : Xóa file
Thư mục file
Không gian lưu trữ
hello.c
vị trí
SoNT.dat
vị trí
19/04/2011
kiemtra.pdf
hello.c
Delete(SoNT.dat)
2
3
5
17
19
23
29
Dùng tên file, tìm kiếm file trong thư mục file
Vùng nhớ được xác định bởi 2 trường vị trí và kích thước được giải phóng để có thể sử dụng lại bởi các file khác
14 / 108


![os-lec-ch05 trang 44](../assets/os-lec-ch05/p0044.webp)


## Trang 45 — Các thao tác cơ bản : Xóa file Delete(SoNT.dat) Thư mục file
<a id="p45"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản : Xóa file
Thư mục file
Không gian lưu trữ
hello.c
vị trí
SoNT.dat
vị trí
19/04/2011
kiemtra.pdf
hello.c
Delete(SoNT.dat)
2
3
5
17
19
23
29
Dùng tên file, tìm kiếm file trong thư mục file
Vùng nhớ được xác định bởi 2 trường vị trí và kích thước được giải phóng để có thể sử dụng lại bởi các file khác
14 / 108


![os-lec-ch05 trang 45](../assets/os-lec-ch05/p0045.webp)


## Trang 46–47 — Các thao tác cơ bản : Xóa file Delete(SoNT.dat) Thư mục file
<a id="p47"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản : Xóa file
Thư mục file
Không gian lưu trữ
hello.c
vị trí
SoNT.dat
vị trí
19/04/2011
kiemtra.pdf
hello.c
Delete(SoNT.dat)
2
3
5
17
19
23
29
Dùng tên file, tìm kiếm file trong thư mục file
Vùng nhớ được xác định bởi 2 trường vị trí và kích thước được giải phóng để có thể sử dụng lại bởi các file khác
Xóa phần tử tương ứng trong thư mục file
Xóa logic / xóa vật lý
14 / 108


![os-lec-ch05 trang 47](../assets/os-lec-ch05/p0047.webp)


## Trang 48–49 — Các thao tác cơ bản : Thay đổi vị trí trong file và thu gọn file Thay đổi vị trí trong file
<a id="p49"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản : Thay đổi vị trí trong file và thu gọn file
Thay đổi vị trí trong file
Duyệt thư mục để tìm phần tử tương ứng
Con trỏ file được thay bằng giá trị thích hợp
Thao tác này không yêu cầu một hoạt động vào/ra
Thu gọn file
Được sử dụng khi người sử dụng muốn xóa nội dung file nhưng vẫn giữ nguyên các thuộc tính
Tìm kiếm file trong thư mục file
Đặt kích thước file về 0
Giải phóng vùng nhớ dành cho file
15 / 108


![os-lec-ch05 trang 49](../assets/os-lec-ch05/p0049.webp)


## Trang 50 — Các thao tác cơ bản : Một số thao tác khác Ngoài các thao tác cơ bản, còn tồn tại nhiều thao tác khác
<a id="p50"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản : Một số thao tác khác
Ngoài các thao tác cơ bản, còn tồn tại nhiều thao tác khác
Thêm dữ liệu vào cuối file (append)
Lấy/đặt thông tin thuộc tính file
Đổi tên file
Có thể được đảm bảo thông qua các thao tác cơ bản.
Ví dụ copy file
Tạo file mới
Đọc dữ liệu từ file cũ
Ghi ra file mới
16 / 108


![os-lec-ch05 trang 50](../assets/os-lec-ch05/p0050.webp)


## Trang 51 — Các thao tác cơ bản: Đóng mởfile Các thao tác file phải duyệt thư mục file ⇒Lãng phí thời gian Đểgiải quyết, các tiến trình phải thực hiện mởfile (open) trước k
<a id="p51"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.1 Khái niệm file
Các thao tác cơ bản: Đóng mở file
Các thao tác file phải duyệt thư mục file ⇒ Lãng phí thời gian
Để giải quyết, các tiến trình phải thực hiện mở file (open) trước khi thao tác với file
Thao tác mở file: tìm kiếm file trong thư mục file
Chép phần tử tương ứng vào bảng file mở
Chứa thông tin về các file đang được mở
Trả lại con trỏ của phần tử tương ứng trong bản file mở
Khi có yêu cầu, HĐH tìm kiếm trong bảng file mở
Dùng con trỏ trả về của thao tác mở file
Khi không sử dụng file nữa cần phải đóng (close) file.
HĐH sẽ loại bỏ phần tử tương ứng trong bảng file mở
Thao tác đóng/mỏ file trong môi trường đa người dùng
Dùng 2 loại bảng file mở: Cho từng tiến trình và cho hệ thống
Ghi lại số tiến trình đang mở file (File Open Counter)
Tăng/Giảm bộ đếm khi có tiến trình mở/đóng file
Xóa p/tử tương ứng trong bảng file mở mức hệ thống khi bộ đếm bằng không
17 / 108


![os-lec-ch05 trang 51](../assets/os-lec-ch05/p0051.webp)


## Trang 52 — Hệthống file
<a id="p52"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.2 Cấu trúc thư mục
1 Hệ thống file
Khái niệm file
Cấu trúc thư mục
18 / 108


![os-lec-ch05 trang 52](../assets/os-lec-ch05/p0052.webp)


## Trang 53 — Các phân vùng (Partition) Thư mục Phân vùng A Đĩa được chia thành nhiều phân vùng Files
<a id="p53"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.2 Cấu trúc thư mục
Các phân vùng (Partition)
Files
Thư mục
Phân vùng B
Files
Thư mục
Phân vùng A
Disk 1
Đĩa được chia thành nhiều phân vùng
Partitions, Minidisks, Volumes
Mỗi phân vùng được xử lý như vùng lưu trữ phân biệt
Có thể chứa một HĐH riêng
19 / 108


![os-lec-ch05 trang 53](../assets/os-lec-ch05/p0053.webp)


## Trang 54 — Các phân vùng (Partition) Thư mục Disk 2 Kết hợp một vài đĩa thành một cấu trúc logic lớn Người dùng chỉquan tâm tới cấu trúc file và
<a id="p54"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.2 Cấu trúc thư mục
Các phân vùng (Partition)
Files
Thư mục
Disk 3 Disk 2
Phân vùng C
Kết hợp một vài đĩa thành một cấu trúc logic lớn
Người dùng chỉ quan tâm tới cấu trúc file và thư mục logic
Không quan tâm tới cách phân phối vật lý không gian đĩa cho files
20 / 108


![os-lec-ch05 trang 54](../assets/os-lec-ch05/p0054.webp)


## Trang 55 — Các thao tác với thư mục Mỗi một phân khu lưu các thông tin vềfile trong nó Thư mục là bảng chuyển cho phép ánh xạtừmột tên (file) thành một phần tửtrong thư mụ
<a id="p55"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.2 Cấu trúc thư mục
Các thao tác với thư mục
Mỗi một phân khu lưu các thông tin về file trong nó
Các thông tin file được lưu trữ trong thư mục thiết bị - thư mục
Thư mục là bảng chuyển cho phép ánh xạ từ một tên (file) thành một phần tử trong thư mục
Thư mục có thể được cài đặt bằng nhiều cách khác nhau
Yêu cầu các thao tác chèn, tạo mới, xóa, duyệt danh sách
Các thao tác
Tìm kiếm file: Tìm phần tử ứng với một file xác định
Tạo file: Tạo file mới cần tạo phần tử trong thư mục
Xóa file: Khi xóa file, xóa phần tử tương ứng trong thư mục
Liệt kê thư mục: Liệt kê files và nội dung phần tử tương ứng trong thư mục
Đổi tên file: Thay đổi tên file, vị trí trong cấu trúc thư mục
Duyệt hệ thống file: Truy nhập tất cả thư mục và nội dung tất cả các files trong thư mục (backup dữ liệu lên băng từ)
21 / 108


![os-lec-ch05 trang 55](../assets/os-lec-ch05/p0055.webp)


## Trang 56 — Thư mục một mức Thư mục hdh.pdf test.c data.txt hello.c hello.exe
<a id="p56"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.2 Cấu trúc thư mục
Thư mục một mức
hdh.pdf data.txt test.c hello.c hello.exe
Thư mục
Files
Cấu trúc đơn giản nhất, các file nằm trong cùng một thư mục
Số người dùng và số file lớn, khả năng trùng tên file cao
Mỗi người dùng một thư mục riêng
22 / 108


![os-lec-ch05 trang 56](../assets/os-lec-ch05/p0056.webp)


## Trang 57–60 — Thư mục hai mức
<a id="p60"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.2 Cấu trúc thư mục
Thư mục hai mức
Mỗi người sử dụng có một thư mục riêng, khi làm việc với file chỉ duyệt thư mục riêng
Khi log in, hệ thống sẽ kiểm tra và cho phép người sử dụng làm việc với thư mục riêng
Khi thêm một người dùng
Hệ thống tạo phần tử mới trong Master file directory
Tạo ra User file directory
Giả quyết v/đề trùng tên; Hiệu quả khi người dùng độc lập 23 / 108


![os-lec-ch05 trang 60](../assets/os-lec-ch05/p0060.webp)


## Trang 61 — Thư mục cấu trúc cây
<a id="p61"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.2 Cấu trúc thư mục
Thư mục cấu trúc cây
Tồn tại một đường dẫn (tương đối/tuyệt đối) đến một file
Thư mục con là file được xử lý đặc biệt (bit đánh dấu)
Các thao tác tạo/xóa/duyệt... t/hiện trên thư mục hiện thời
Xóa thư mục con ⇒ Xóa hết các cây con của nó
24 / 108


![os-lec-ch05 trang 61](../assets/os-lec-ch05/p0061.webp)


## Trang 62 — Thư mục dùng chung
<a id="p62"></a>

Chương 5: Quản lý hệ thống file
1. Hệ thống file
1.2 Cấu trúc thư mục
Thư mục dùng chung
Người dùng có thể link đến một file của người dùng khác
Khi duyệt thư mục (backup) file có thể duyệt nhiều lần
Xóa file: liên kết/ nội dung (người tạo file /liên kết cuối)
25 / 108


![os-lec-ch05 trang 62](../assets/os-lec-ch05/p0062.webp)


## Trang 63 — Nội dung chính Hệthống file
<a id="p63"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
Nội dung chính
1 Hệ thống file
2 Cài đặt hệ thống file
3 Tổ chức thông tin trên đĩa từ
4 Hệ thống FAT
26 / 108


![os-lec-ch05 trang 63](../assets/os-lec-ch05/p0063.webp)


## Trang 64 — Cài đặt hệthống file Cài đặt thư mục
<a id="p64"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.1 Cài đặt thư mục
2 Cài đặt hệ thống file
Cài đặt thư mục
Các phương pháp phân phối vùng lưu trữ
Quản lý vùng lưu trữ tự do
27 / 108


![os-lec-ch05 trang 64](../assets/os-lec-ch05/p0064.webp)


## Trang 65 — Danh sách tuyến tính với con trỏ tới các khối dữ liệu Đơn giản cho lập trình Tốn thời gian khi thực hiện các thao tác với thư mục
<a id="p65"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.1 Cài đặt thư mục
Danh sách tuyến tính với con trỏ tới các khối dữ liệu
Đơn giản cho lập trình
Tốn thời gian khi thực hiện các thao tác với thư mục
Phải duyệt toàn bộ danh sách ⇐ Dùng cây nhị phân?
hello.c hdh.pdf bt.c
. . . de1.pdf
28 / 108


![os-lec-ch05 trang 65](../assets/os-lec-ch05/p0065.webp)


## Trang 66 — Bảng băm Giảm thời gian duyệt thư mục Đòi hỏi một hàm băm hiệu quả PLen(Name)
<a id="p66"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.1 Cài đặt thư mục
Bảng băm
Giảm thời gian duyệt thư mục
Đòi hỏi một hàm băm hiệu quả
h(Name) =
Len(Name)
i=1
ASCII(Name[i])
Table_Size
Vấn đề kích thước cố định
Tăng kích thước bảng → Phải tính
toán lại những phần đã tồn tại
Vấn đề đụng độ ← Hàm băm trả về
cùng một kết quả với 2 tên file khác
nhau
Bảng băm với danh sách tuyến tính
29 / 108


![os-lec-ch05 trang 66](../assets/os-lec-ch05/p0066.webp)


## Trang 67 — Bảng băm với danh sách tuyến tính Với trường hợp đụng độ, sử dụng danh sách tuyến tính
<a id="p67"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.1 Cài đặt thư mục
Bảng băm với danh sách tuyến tính
Với trường hợp đụng độ, sử dụng danh sách tuyến tính
30 / 108


![os-lec-ch05 trang 67](../assets/os-lec-ch05/p0067.webp)


## Trang 68 — Cài đặt hệthống file Cài đặt thư mục
<a id="p68"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
2 Cài đặt hệ thống file
Cài đặt thư mục
Các phương pháp phân phối vùng lưu trữ
Quản lý vùng lưu trữ tự do
31 / 108


![os-lec-ch05 trang 68](../assets/os-lec-ch05/p0068.webp)


## Trang 69 — Các phương pháp Mục đích Tăng hiệu năng truy nhập tuần tự
<a id="p69"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Các phương pháp
Mục đích
Tăng hiệu năng truy nhập tuần tự
Dễ dàng truy nhập ngẫu nhiên tới file
Dễ dàng quản lý file
Phương pháp
1 Phân phối liên tục (Continuous Allocation)
2 Phân phối liên kết (Linked List Allocation)
3 Phân phối chỉ mục (Indexed Allocation)
32 / 108


![os-lec-ch05 trang 69](../assets/os-lec-ch05/p0069.webp)


## Trang 70–71 — Nguyên tắc: File được phân phối các khối nhớ liên tiếp nhau
<a id="p71"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Phân phối liên tục
Nguyên tắc: File được phân phối các khối nhớ liên tiếp nhau
File Pos Size
file-1 15 4
file-2 4 5
file-3 11 3
Directory
0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 block
33 / 108


![os-lec-ch05 trang 71](../assets/os-lec-ch05/p0071.webp)


## Trang 72 — Nguyên tắc: File được phân phối các khối nhớ liên tiếp nhau
<a id="p72"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Phân phối liên tục
Nguyên tắc: File được phân phối các khối nhớ liên tiếp nhau
File Pos Size
file-1 15 4
file-2 4 5
file-3 11 3
Directory
0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 file-1
33 / 108


![os-lec-ch05 trang 72](../assets/os-lec-ch05/p0072.webp)


## Trang 73–74 — Nguyên tắc: File được phân phối các khối nhớ liên tiếp nhau
<a id="p74"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Phân phối liên tục
Nguyên tắc: File được phân phối các khối nhớ liên tiếp nhau
File Pos Size
file-1 15 4
file-2 4 5
file-3 11 3
Directory
0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 file-1 file-2 file-3
33 / 108


![os-lec-ch05 trang 74](../assets/os-lec-ch05/p0074.webp)


## Trang 75 — Phân phối liên tục (tiếp tục) File có độ dài n và bắt đầu ở khối b sẽ chiếm các khối b, b + 1, . . . , b + n − 1
<a id="p75"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Phân phối liên tục (tiếp tục)
File có độ dài n và bắt đầu ở khối b sẽ chiếm các khối b, b + 1, . . . , b + n − 1
Hai khối b và b + 1 liên tiếp nhau
⇒ Không phải dịch chuyển đầu từ khi đọc (trừ sector cuối)
⇒ Tốc độ truy nhập nhanh
Cho phép truy nhập trực tiếp khối i của file
⇒ truy nhập khối b + i − 1 trên thiết bị lưu trữ
Lựa chọn vùng trống khi có yêu cầu lưu trữ?
Các chiến lược First-Fit /Worst Fit /Best Fit
Hiện tượng phân đoạn ngoài
Khó khăn khi muốn tăng kích thước của file
34 / 108


![os-lec-ch05 trang 75](../assets/os-lec-ch05/p0075.webp)


## Trang 76–79 — Nguyên tắc: File được phân phối các khối nhớ không liên tục. Cuối mỗi khối là con trỏ, trỏ tới khối tiếp theo
<a id="p79"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Phân phối liên kết
Nguyên tắc: File được phân phối các khối nhớ không liên tục.
Cuối mỗi khối là con trỏ, trỏ tới khối tiếp theo
File Pos End
abc 12 3
def 5 11
Directory
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17
0 3 -1 0 6 8 14 9 11 7 -1 10 0 15 2 0 0
35 / 108


![os-lec-ch05 trang 79](../assets/os-lec-ch05/p0079.webp)


## Trang 80–82 — Nguyên tắc: File được phân phối các khối nhớ không liên tục. Cuối mỗi khối là con trỏ, trỏ tới khối tiếp theo
<a id="p82"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Phân phối liên kết
Nguyên tắc: File được phân phối các khối nhớ không liên tục.
Cuối mỗi khối là con trỏ, trỏ tới khối tiếp theo
File Pos End
abc 12 3
def 5 11
Directory
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17
0 3 -1 0 6 8 14 9 11 7 -1 10 0 15 2 0 0
File abc gồm 7 khối: 12, 10, 7, 14, 15, 2, 3
35 / 108


![os-lec-ch05 trang 82](../assets/os-lec-ch05/p0082.webp)


## Trang 83 — Nguyên tắc: File được phân phối các khối nhớ không liên tục. Cuối mỗi khối là con trỏ, trỏ tới khối tiếp theo
<a id="p83"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Phân phối liên kết
Nguyên tắc: File được phân phối các khối nhớ không liên tục.
Cuối mỗi khối là con trỏ, trỏ tới khối tiếp theo
File Pos End
abc 12 3
def 5 11
Directory
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17
0 3 -1 0 6 8 14 9 11 7 -1 10 0 15 2 0 0
File abc gồm 7 khối: 12, 10, 7, 14, 15, 2, 3
File def gồm 5 khối: 5, 6, 8, 9, 11
35 / 108


![os-lec-ch05 trang 83](../assets/os-lec-ch05/p0083.webp)


## Trang 84 — Phân phối liên kết(tiếp tục) Chỉáp dụng hiệu quảcho các file truy nhập tuần tự Đểtruy nhập khối thứn, phải duyệt qua n −1 khối trước đó Các khối trong file được
<a id="p84"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Phân phối liên kết(tiếp tục)
Chỉ áp dụng hiệu quả cho các file truy nhập tuần tự
Để truy nhập khối thứ n, phải duyệt qua n − 1 khối trước đó
Các khối không liên tục, phải định vị lại đầu từ
Tốc độ truy nhập chậm
Các khối trong file được liên kết bởi con trỏ. Nếu con trỏ lỗi?
Bị mất dư liệu do mất liên kết tới khối
Liên kết tới khối không có dữ liệu hoặc khối của file khác
Giải quyết: Sử dụng nhiều con trỏ trong mỗi khối ⇒Tốn nhớ
Áp dụng: FAT
Được sử dụng như danh sách liên kết
Gồm nhiều phần tử, mỗi phần tử ứng với một khối
Mỗi phần tử trong FAT, chứa khối tiếp theo của file
Khối cuối cùng có giá trị đặc biệt (FFFF)
Khối bị hỏng có giá trị (FFF7)
Khối chưa sử dụng có giá trị (0)
Trường vị trí trong bản ghi file, chứa khối đầu tiên của file
36 / 108


![os-lec-ch05 trang 84](../assets/os-lec-ch05/p0084.webp)


## Trang 85 — Nguyên tắc: Mỗi file có một khối chỉ mục chính (index block) chứa danh sách các khối dữ liệu của file
<a id="p85"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Phân phối chỉ mục
Nguyên tắc: Mỗi file có một khối chỉ mục chính (index block) chứa danh sách các khối dữ liệu của file
File Index block
abc 5
def 12
Directory
0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16
37 / 108


![os-lec-ch05 trang 85](../assets/os-lec-ch05/p0085.webp)


## Trang 86–87 — Nguyên tắc: Mỗi file có một khối chỉ mục chính (index block) chứa danh sách các khối dữ liệu của file
<a id="p87"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Phân phối chỉ mục
Nguyên tắc: Mỗi file có một khối chỉ mục chính (index block) chứa danh sách các khối dữ liệu của file
File Index block
abc 5
def 12
Directory
0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16
2
15
4
8
9
11
-1
...
-1
37 / 108


![os-lec-ch05 trang 87](../assets/os-lec-ch05/p0087.webp)


## Trang 88 — Nguyên tắc: Mỗi file có một khối chỉ mục chính (index block) chứa danh sách các khối dữ liệu của file
<a id="p88"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Phân phối chỉ mục
Nguyên tắc: Mỗi file có một khối chỉ mục chính (index block) chứa danh sách các khối dữ liệu của file
File Index block
abc 5
def 12
Directory
0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16
File abc gồm 6 khối: 2, 15, 4, 8, 9, 11
37 / 108


![os-lec-ch05 trang 88](../assets/os-lec-ch05/p0088.webp)


## Trang 89 — Nguyên tắc: Mỗi file có một khối chỉ mục chính (index block) chứa danh sách các khối dữ liệu của file
<a id="p89"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Phân phối chỉ mục
Nguyên tắc: Mỗi file có một khối chỉ mục chính (index block) chứa danh sách các khối dữ liệu của file
File Index block
abc 5
def 12
Directory
0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16
File abc gồm 6 khối: 2, 15, 4, 8, 9, 11 10
13
-1
...
-1
37 / 108


![os-lec-ch05 trang 89](../assets/os-lec-ch05/p0089.webp)


## Trang 90 — Nguyên tắc: Mỗi file có một khối chỉ mục chính (index block) chứa danh sách các khối dữ liệu của file
<a id="p90"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Phân phối chỉ mục
Nguyên tắc: Mỗi file có một khối chỉ mục chính (index block) chứa danh sách các khối dữ liệu của file
File Index block
abc 5
def 12
Directory
0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16
File abc gồm 6 khối: 2, 15, 4, 8, 9, 11
File def gồm 2 khối: 10, 13
37 / 108


![os-lec-ch05 trang 90](../assets/os-lec-ch05/p0090.webp)


## Trang 91 — Phân phối Phân phối chỉmục (tiếp tục) Phần tửthứi của khối chỉmục trỏtới khối thứi của file Tạo file, các phần tửcủa khối chỉmục có giá trịnull (-1) Cần thêm kh
<a id="p91"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Phân phối Phân phối chỉ mục (tiếp tục)
Phần tử thứ i của khối chỉ mục trỏ tới khối thứ i của file
Đọc khối i dùng con trỏ được khi tại p/tử i của khối chỉ mục
Tạo file, các phần tử của khối chỉ mục có giá trị null (-1)
Cần thêm khối i, địa chỉ khối được cấp, được đưa vào p/tử i
Nhận xét
Không gây hiện tượng phân đoạn ngoài
Cho phép truy nhập trực tiếp
Cần khối chỉ mục: file có k/thước nhỏ, vẫn cần 2 khối
Khối cho dữ liệu
Khối chi khối chỉ mục (chỉ dùng 1 phần tử )
Giải quyết: Giảm kích thước khối ⇒ Giảm phí tổn bộ nhớ
⇒ Vấn đề về kích thước file có thể lưu trữ.
Sơ đồ liên kết
Liên kết các khối chỉ mục lại
P/tử cuối của khối chỉ mục trỏ tới khối chỉ mục khác nếu cần
Index nhiều mức
Dùng một khối chỉ mục trỏ tới các khối chỉ mục khác
38 / 108


![os-lec-ch05 trang 91](../assets/os-lec-ch05/p0091.webp)


## Trang 92 — Sơ đồ kết hợp (UNIX) 12 direct block trỏ tới data block
<a id="p92"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.2 Các phương pháp phân phối vùng lưu trữ
Sơ đồ kết hợp (UNIX)
12 direct block trỏ
tới data block
Single indirect block
chứa địa chỉ khối
direct block
Double indirect block
chứa địa chỉ khối
Single indirect block
Triple indirect block
chứa địa chỉ khối
Double indirect
39 / 108


![os-lec-ch05 trang 92](../assets/os-lec-ch05/p0092.webp)


## Trang 93 — Cài đặt hệthống file Cài đặt thư mục
<a id="p93"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.3 Quản lý vùng lưu trữ tự do
2 Cài đặt hệ thống file
Cài đặt thư mục
Các phương pháp phân phối vùng lưu trữ
Quản lý vùng lưu trữ tự do
40 / 108


![os-lec-ch05 trang 93](../assets/os-lec-ch05/p0093.webp)


## Trang 94 — Phương pháp Bit vector Danh sách liên kết (link list)
<a id="p94"></a>

Chương 5: Quản lý hệ thống file
2. Cài đặt hệ thống file
2.3 Quản lý vùng lưu trữ tự do
Phương pháp
1 Bit vector
Mỗi block thể hiện bởi 1 bit (1: free; 0: allocated)
Dễ dàng tìm ra n khối nhớ liên tục
Cần có lệnh cho phép làm việc với bit
2 Danh sách liên kết (link list)
Lưu giữ con trỏ tới khối đĩa trống đầu tiên
Khối nhớ này chứa con trỏ trở tới khối đĩa trống tiếp theo
Không hiệu quả khi duyệt danh sách
3 Nhóm (Grouping)
Lưu trữ địa chỉ n khối tự do trong khối tự do đầu tiên n − 1 khối đầu tự do, khối n chứa đ/chỉ của n khối tự do tiếp
Ưu điểm: Tìm vùng nhớ tự do nhanh chóng
4 Bộ đếm (Counting)
Do các khối nhớ liên tục được c/cấp và g/phóng đồng thời
Nguyên tắc: Lưu địa chỉ khối nhớ tự do đầu tiên và kích thước vùng nhớ liên tục trong DS quản lý vùng trống
Hiệu quả khi bộ đếm lớn hơn 1
41 / 108


![os-lec-ch05 trang 94](../assets/os-lec-ch05/p0094.webp)


## Trang 95 — Nội dung chính Hệthống file
<a id="p95"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
Nội dung chính
1 Hệ thống file
2 Cài đặt hệ thống file
3 Tổ chức thông tin trên đĩa từ
4 Hệ thống FAT
42 / 108


![os-lec-ch05 trang 95](../assets/os-lec-ch05/p0095.webp)


## Trang 96 — Tổchức thông tin trên đĩa từ
<a id="p96"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
3 Tổ chức thông tin trên đĩa từ
Cấu trúc vật lý của đĩa
Cấu trúc logic của đĩa
43 / 108


![os-lec-ch05 trang 96](../assets/os-lec-ch05/p0096.webp)


## Trang 97 — Đĩa mềm 51
<a id="p97"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Đĩa mềm 51
4
44 / 108


![os-lec-ch05 trang 97](../assets/os-lec-ch05/p0097.webp)


## Trang 98 — Đĩa mềm 31
<a id="p98"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Đĩa mềm 31
2
45 / 108


![os-lec-ch05 trang 98](../assets/os-lec-ch05/p0098.webp)


## Trang 99 — Cấu trúc vật lý đĩa mềm Mặt 0 Rãnh Sector
<a id="p99"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Cấu trúc vật lý đĩa mềm
Mặt 1
Mặt 0
Rãnh
Sector
Mặt đĩa. Mỗi mặt đĩa được đọc bởi một đầu đọc (Header)
Các đầu từ được đánh số 0, 1
Rãnh đĩa (Track): Các vòng tròn đồng tâm
Được đánh số 0, 1,. . . từ ngoài vào trong
Cung từ (Sector)
Được đánh số 1, 2,. . .
46 / 108


![os-lec-ch05 trang 99](../assets/os-lec-ch05/p0099.webp)


## Trang 100–111 — Định vịthông tin trên đĩa mềm Sector đơn vịthông tin hệthống dùng làm việc với đĩa Sector xác định qua tọa độ3 chiều: Header, Track, Sector Sector được xác định
<a id="p111"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Định vị thông tin trên đĩa mềm
Sector đơn vị thông tin hệ thống dùng làm việc với đĩa
Sector xác định qua tọa độ 3 chiều: Header, Track, Sector
Ví dụ: Boot Sector của đĩa mềm: Sector <0, 0, 1>
Sector được xác định qua số hiệu sector (tọa độ 1 chiều)
Vị trí tương đối so với sector đầu tiên của đĩa
Sector < 0, 0, 8 >→ #7
47 / 108


![os-lec-ch05 trang 111](../assets/os-lec-ch05/p0111.webp)


## Trang 112–119 — Định vịthông tin trên đĩa mềm Sector đơn vịthông tin hệthống dùng làm việc với đĩa Sector xác định qua tọa độ3 chiều: Header, Track, Sector Sector được xác định
<a id="p119"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Định vị thông tin trên đĩa mềm
Sector đơn vị thông tin hệ thống dùng làm việc với đĩa
Sector xác định qua tọa độ 3 chiều: Header, Track, Sector
Ví dụ: Boot Sector của đĩa mềm: Sector <0, 0, 1>
Sector được xác định qua số hiệu sector (tọa độ 1 chiều)
Vị trí tương đối so với sector đầu tiên của đĩa
Sector < 1, 0, 8 >→ #15
47 / 108


![os-lec-ch05 trang 119](../assets/os-lec-ch05/p0119.webp)


## Trang 120 — Định vịthông tin trên đĩa mềm Sector đơn vịthông tin hệthống dùng làm việc với đĩa Sector xác định qua tọa độ3 chiều: Header, Track, Sector Sector được xác định
<a id="p120"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Định vị thông tin trên đĩa mềm
Sector đơn vị thông tin hệ thống dùng làm việc với đĩa
Sector xác định qua tọa độ 3 chiều: Header, Track, Sector
Ví dụ: Boot Sector của đĩa mềm: Sector <0, 0, 1>
Sector được xác định qua số hiệu sector (tọa độ 1 chiều)
Vị trí tương đối so với sector đầu tiên của đĩa
Sector < 0, 1, 1 >→ #16
47 / 108


![os-lec-ch05 trang 120](../assets/os-lec-ch05/p0120.webp)


## Trang 121 — Định vịthông tin trên đĩa mềm Sector đơn vịthông tin hệthống dùng làm việc với đĩa Sector xác định qua tọa độ3 chiều: Header, Track, Sector Sector được xác định
<a id="p121"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Định vị thông tin trên đĩa mềm
Sector đơn vị thông tin hệ thống dùng làm việc với đĩa
Sector xác định qua tọa độ 3 chiều: Header, Track, Sector
Ví dụ: Boot Sector của đĩa mềm: Sector <0, 0, 1>
Sector được xác định qua số hiệu sector (tọa độ 1 chiều)
Vị trí tương đối so với sector đầu tiên của đĩa
Mô hình thiết bị lưu trữ (Disk)
<0,0,1>
#0
<0,0,2>
#1
<0,0,3>
#2
<1,0,1>
#8
<1,0,2>
#9
47 / 108


![os-lec-ch05 trang 121](../assets/os-lec-ch05/p0121.webp)


## Trang 122 — Đĩa cứng
<a id="p122"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Đĩa cứng
48 / 108


![os-lec-ch05 trang 122](../assets/os-lec-ch05/p0122.webp)


## Trang 123 — Đĩa cứng
<a id="p123"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Đĩa cứng
49 / 108


![os-lec-ch05 trang 123](../assets/os-lec-ch05/p0123.webp)


## Trang 124 — Cấu trúc vật lý đĩa cứng Cấu trúc Gồm nhiều mặt đĩa, được đánh
<a id="p124"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Cấu trúc vật lý đĩa cứng
Cấu trúc
Gồm nhiều mặt đĩa, được đánh
số từ 0,1
Các rãnh cùng bán kính tạo nên
cylinder, được đánh số từ 0, 1,..
Các sector trên mỗi mặt của mỗi
cylinder, được đánh số từ 1,2,...
Định vị thông tin
Tọa độ 3 chiều (H, C, S)
Tọa độ 1 chiều: Số hiệu sector
Nguyên tắc như với đĩa mềm: Sector→Header→Cylinder
50 / 108


![os-lec-ch05 trang 124](../assets/os-lec-ch05/p0124.webp)


## Trang 125 — Truy nhập sector trên đĩa Sector là đơn vị thông tin máy tính dùng để làm việc với đĩa từ Có thể truy nhập (đọc/ghi/format/...) tới từng sector
<a id="p125"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Truy nhập sector trên đĩa
Sector là đơn vị thông tin máy tính dùng để làm việc với đĩa từ
Có thể truy nhập (đọc/ghi/format/...) tới từng sector
Truy nhập sử dụng ngắt BIOS 13h (chức năng 2, 3, 5,...)
Không phụ thuộc hệ điều hành
Sector được xác định theo địa chỉ <H,C,S>
Truy nhập sử dụng lời gọi hệ thống
Ngắt của hệ điều hành
Ví dụ: MSDOS cung cấp ngắt 25h/26h cho phép đọc/ghi các sector theo địa chỉ tuyến tính
Sử dụng hàm WIN32 API
CreateFile()/ReadFile()/WriteFile()...
51 / 108


![os-lec-ch05 trang 125](../assets/os-lec-ch05/p0125.webp)


## Trang 126 — Sửdụng ngắt 13h Thanh ghi Ý nghĩa 2h:Đọc secror; 3h: Ghi Sector Sốsector cần đọc Các sector phải trên cùng một mặt, một rãnh
<a id="p126"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Sử dụng ngắt 13h
Thanh ghi Ý nghĩa
AH 2h:Đọc secror; 3h: Ghi Sector
AL
Số sector cần đọc
Các sector phải trên cùng một mặt, một rãnh
DH Số hiệu mặt đĩa
DL
Số hiệu ổ đĩa. 0h:A;
80h: Đĩa cứng thứ nhất; 81h Đĩa cứng thứ 2
CH
Số hiệu Track/Cylinder
(Sử dụng 10 bit, trong đó lấy 2 bit cao của CL)
CL Số hiệu sector (chỉ sử dụng 6 bit thấp)
ES:BX
Trỏ tới vùng đệm, nơi sẽ chứa dữ liệu đọc đươc
(khi AH=2h) hoặc dữ liệu ghi ra đĩa (Khi AH=3h)
CarryFlag
CF=0 không có lỗi; CL chứa số sector đọc được
CF=1 Có lỗi, AH chứa mã lỗi
WinXP hạn chế sử dụng ngắt 13h để truy nhập trực tiếp
52 / 108


![os-lec-ch05 trang 126](../assets/os-lec-ch05/p0126.webp)


## Trang 127 — Sửdụng ngắt 13h (Ví dụ) #include <stdio.h> #include <dos.h> int main(int argc, char *argv[]){ union REGS regs; struct SREGS sregs;
<a id="p127"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Sử dụng ngắt 13h (Ví dụ)
#include <stdio.h>
#include <dos.h>
int main(int argc, char *argv[]){
union REGS regs;
struct SREGS sregs;
int Buf[512];
int i;
regs.h.ah = 0x02; regs.h.al = 0x01;
regs.h.dh = 0x00; regs.h.dl = 0x80;
regs.h.ch = 0x00; regs.h.cl = 0x01;
regs.x.bx = FP_OFF(Buf);
sregs.es = FP_SEG(Buf);
int86x(0x13,&regs,&regs,&sregs);
for(i=0;i<512;i++) printf("%4X",Buf[i]);
return 0;
}
53 / 108


![os-lec-ch05 trang 127](../assets/os-lec-ch05/p0127.webp)


## Trang 128 — Sử dụng WIN32 API HANDLE CreateFile(. . .): Mở file/thiết bị vào ra
<a id="p128"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Sử dụng WIN32 API
HANDLE CreateFile(. . .): Mở file/thiết bị vào ra
LPCTSTR lpFileName, ⇒ Tên file/thiết bị vào ra
”\\\\.\\C : ” Phân vùng / Ổ đĩa C
”\\\\.\\PhysicalDrive0” Ổ đĩa cứng thứ nhất
DWORD dwDesiredAccess,⇒ Thao tác với thiết bị
DWORD dwShareMode,⇒ Cho phép dùng chung
LPSECURITY_ATTRIBUTES lpSecurityAttributes (NULL),
DWORD dwCreationDisposition,⇒ Hành động thực hiện
DWORD dwFlagsAndAttributes, ⇒ Thuộc tính
HANDLE hTemplateFile (NULL)
BOOL ReadFile(. . .)
HANDLE hFile,⇒File muốn đọc
LPVOID lpBuffer, ⇒ Vùng đệm chứa dữ liệu
DWORD nNumberOfBytesToRead,⇒, số byte cần đọc
LPDWORD lpNumberOfBytesRead,⇒ số byte đọc được
LPOVERLAPPED lpOverlapped (NULL)
BOOL WriteFile(. . .) ⇒Tham số tương tự ReadFile()
54 / 108


![os-lec-ch05 trang 128](../assets/os-lec-ch05/p0128.webp)


## Trang 129 — Sử dụng WIN32 API (Ví dụ)
<a id="p129"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Sử dụng WIN32 API (Ví dụ)
#include <windows.h>
#include <stdio.h>
int main(int argc, char *argv[]){
HANDLE hDisk;
BYTE Buf[512];
int byteread,i;
hDisk=CreateFile("\\\\.\\PhysicalDrive0",GENERIC_READ,
FILE_SHARE_READ | FILE_SHARE_WRITE,
NULL, OPEN_EXISTING,0,NULL);
if (hDisk==INVALID_HANDLE_VALUE) printf("Loi thiet bi");
else {
ReadFile(hDisk,Buf,512,&byteread,NULL);
for(i=0;i<512;i++) printf("%4X",Buf[i]);
CloseHandle(hDisk);
}
return 0;
}
55 / 108


![os-lec-ch05 trang 129](../assets/os-lec-ch05/p0129.webp)


## Trang 130 — Kết quả thực hiện
<a id="p130"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.1 Cấu trúc vật lý của đĩa
Kết quả thực hiện
56 / 108


![os-lec-ch05 trang 130](../assets/os-lec-ch05/p0130.webp)


## Trang 131 — Tổchức thông tin trên đĩa từ
<a id="p131"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.2 Cấu trúc logic của đĩa
3 Tổ chức thông tin trên đĩa từ
Cấu trúc vật lý của đĩa
Cấu trúc logic của đĩa
57 / 108


![os-lec-ch05 trang 131](../assets/os-lec-ch05/p0131.webp)


## Trang 132 — Cấu trúc logic Đĩa mềm: Mỗi hệ điều hành có một chiến lược quản lý riêng Đĩa cứng (Có dung lượng lớn)
<a id="p132"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.2 Cấu trúc logic của đĩa
Cấu trúc logic
Đĩa mềm: Mỗi hệ điều hành có một chiến lược quản lý riêng
Đĩa cứng (Có dung lượng lớn)
Được chia thành nhiều phân vùng (Partitions, Volumes,..)
Mỗi vùng là tập hợp các Cylinder liên tiếp nhau
Người dùng ấn định kích thước (Ví dụ dùng: fdisk)
Mỗi phân vùng có thể được quản lý bởi một HĐH riêng
HĐH format phân vùng theo định dạng được sử dụng
Tồn tại nhiều hệ thống khác nhau: FAT, NTFS, EXT3,...
Trước tất cả các phân vùng là các sector bị che
Master Boot Record (MBR): Sector đầu tiên của đĩa
MBR
Sector ẩn Phân vùng 1
Phân vùng 2
Sector ẩn với phân vùng 2
58 / 108


![os-lec-ch05 trang 132](../assets/os-lec-ch05/p0132.webp)


## Trang 133 — Master Boor Record Sector quan trọng nhất của đĩa Là sector đầu tiên trên đĩa (Sốhiệu 0 hoặc địa chỉ<0, 0, 1>) Cấu trúc gồm 3 phần Chương trình nhận biết
<a id="p133"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.2 Cấu trúc logic của đĩa
Master Boor Record
Sector quan trọng nhất của đĩa
Là sector đầu tiên trên đĩa (Số hiệu 0 hoặc địa chỉ <0, 0, 1>)
Cấu trúc gồm 3 phần
CT nhận biết
Bảng phân chương
55AA
Chương trình nhận biết
Đọc bảng phân chương để biết
Vị trí các phân vùng
Phân vùng tích cực (chứa HĐH)
Đọc và thực hiện sector đầu tiên của
phân vùng tích cực
Bảng phân chương (64bytes)
Gồm 4 phần tử, mỗi phần tử 16 bytes
Mỗi phần tử chứa thông tin một vùng
Vị trí, kích thước, hệ thống chiếm giữ
Chữ ký hệ thống (luôn là 55AA)
59 / 108


![os-lec-ch05 trang 133](../assets/os-lec-ch05/p0133.webp)


## Trang 134 — Cấu trúc một phần tửbảng phân chương Stt Ofs Size Ý nghĩa Phân vùng tích cực? 80h nếu đúng; 0: Data Sốhiệu mặt đĩa đầu của phân vùng địa chỉđầu Sốhiệu sector và
<a id="p134"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.2 Cấu trúc logic của đĩa
Cấu trúc một phần tử bảng phân chương
Stt Ofs Size Ý nghĩa
1 0 1B Phân vùng tích cực? 80h nếu đúng; 0: Data địa chỉ đầu
2 1 1B Số hiệu mặt đĩa đầu của phân vùng
3 2 1W Số hiệu sector và cylinder đầu của phân vùng
4 4 1B Mã nhận diện hệ thống. 05/0F: Partition mở rộng; 06:Big Dos; 07:NTFS; 0B: FAT32,..
đ/c cuối
5 5 1B Số hiệu đầu đọc cuối
6 6 1W Số hiệu sector và cylinder cuối của phân vùng. (Số hiệu sector chỉ dùng 6 bit thấp)
7 8 1DW Địa chỉ đầu, tính theo số hiệu sector
8 12 1DW Số sector trong phân vùng
60 / 108


![os-lec-ch05 trang 134](../assets/os-lec-ch05/p0134.webp)


## Trang 135 — 00 01 01 00 07 FE 3F F8 3F 00 00 00 7A 09 3D 00 80 00 01 F9 0B FE BF 30 B9 09 3D 00 38 7B 4C 00 00 00 81 EB 0F FE FF FF 2B 1D B7 00 72 13 7A 00 00 00 00 00 00 0
<a id="p135"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.2 Cấu trúc logic của đĩa
Ví dụ 1
00 01 01 00 07 FE 3F F8 3F 00 00 00 7A 09 3D 00
80 00 01 F9 0B FE BF 30 B9 09 3D 00 38 7B 4C 00
00 00 81 EB 0F FE FF FF 2B 1D B7 00 72 13 7A 00
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
55 AA
Giải mã
Boot
Vị trí đầu Vị trí cuối
#sector số sector
Hdr Cyl Sec HdR Cyl Sec
No 1 0 1 254 248 63 63 4000122
Yes 0 249 1 254 560 63 4000185 5012280
No 0 747 1 254 1023 63 12000555 8000370
- 0 0 0 0 0 0 0 0
61 / 108


![os-lec-ch05 trang 135](../assets/os-lec-ch05/p0135.webp)


## Trang 136 — Ví dụ 2
<a id="p136"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.2 Cấu trúc logic của đĩa
Ví dụ 2
62 / 108


![os-lec-ch05 trang 136](../assets/os-lec-ch05/p0136.webp)


## Trang 137 — Bảng phân chương mở rộng Khi trường nhận diện có giá trị 05 hoặc 0F, partition tương ứng là partition mở rộng Partition mở rộng được tổ chức như một đĩa cứng vật lý
<a id="p137"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.2 Cấu trúc logic của đĩa
Bảng phân chương mở rộng
Khi trường nhận diện có giá trị 05 hoặc 0F, partition tương ứng là partition mở rộng
Partition mở rộng được tổ chức như một đĩa cứng vật lý
Sector đầu tiên là MBR, chứa thông tin về các phân vùng trong partition mở rộng này
Các phần tử trong partition mở rộng có thể là partition rộng
Cho phép tạo hơn 4 ổ đĩa logic
MBR
Phân vùng 1
MBR
Phân vùng mở rộng
Act
80
00
00
Sys
07
0B
0F
#Sector
Size
Bảng phân chương
Act
00
00
Sys
0B
05
#Sector
Size
Bảng phân chương mở rộng
63 / 108


![os-lec-ch05 trang 137](../assets/os-lec-ch05/p0137.webp)


## Trang 138 — Ví dụ về bảng phân chương mở rộng 1
<a id="p138"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.2 Cấu trúc logic của đĩa
Ví dụ về bảng phân chương mở rộng 1
64 / 108


![os-lec-ch05 trang 138](../assets/os-lec-ch05/p0138.webp)


## Trang 139 — Ví dụ về bảng phân chương mở rộng 2
<a id="p139"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.2 Cấu trúc logic của đĩa
Ví dụ về bảng phân chương mở rộng 2
65 / 108


![os-lec-ch05 trang 139](../assets/os-lec-ch05/p0139.webp)


## Trang 140 — Ví dụ về bảng phân chương mở rộng 3
<a id="p140"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.2 Cấu trúc logic của đĩa
Ví dụ về bảng phân chương mở rộng 3
66 / 108


![os-lec-ch05 trang 140](../assets/os-lec-ch05/p0140.webp)


## Trang 141 — Globally Unique IDentifier (GUID) Partation Table - GPT LBA: Logical Block Addressing UEFI: Unified Extensible Firmware Interfafe BIOS : Basic Input Output Syst
<a id="p141"></a>

Chương 5: Quản lý hệ thống file
3. Tổ chức thông tin trên đĩa từ
3.2 Cấu trúc logic của đĩa
Globally Unique IDentifier (GUID) Partation Table - GPT
LBA: Logical Block Addressing
UEFI: Unified Extensible Firmware Interfafe
BIOS : Basic Input Output System
Địa chỉ một sector bị giới hạn 32 bit
⇒ Kích thước phân vùng bị giới hạn
GPT
LBA 0: Protective Master Boot Record
LBA 1: Header GPT
LBA 2→33: Bảng phân chương, chiếm 32 sector
Gồm 128 phần tử, mỗi phần tử 128 byte
Sử dụng 8 byte để ghi đia chỉ (LBA) đầu và cuối của phân vùng
LBA 34 → . . .: Các phân vùng
LBA -33 → -2 32 sector, backup cho bảng phân chương
LBA -1 Sector cuối, backup cho Header GPT
67 / 108


![os-lec-ch05 trang 141](../assets/os-lec-ch05/p0141.webp)


## Trang 142 — Nội dung chính Hệthống file
<a id="p142"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
Nội dung chính
1 Hệ thống file
2 Cài đặt hệ thống file
3 Tổ chức thông tin trên đĩa từ
4 Hệ thống FAT
68 / 108


![os-lec-ch05 trang 142](../assets/os-lec-ch05/p0142.webp)


## Trang 143 — Các hệ thống file Tồn tại nhiều hệ thống file khác nhau Hệ thống FAT
<a id="p143"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
Các hệ thống file
Tồn tại nhiều hệ thống file khác nhau
Hệ thống FAT
FAT 12/ FAT16 dùng cho MSDOS
FAT32 dùng từ WIN98
12/16/32: Số bit dùng để định danh cluster
Hệ thống NTFS
Sử dụng trong WINNT, WIN2000
Dùng 64 bit để xác định một cluster
Ưu việt hơn FAT trong bảo mật, mã hóa, nén dữ liệu,...
Hệ thống EXT3
Sử dụng trong Linux
Hệ thống CDFS
Hệ thống quản lý file trong CDROM
Hạn chế về độ sâu cây thư mục và kích thước tên
Hệ thốngs UDF
Phát triển từ CDFS cho DVD-ROM, hỗ trợ tên file dài
69 / 108


![os-lec-ch05 trang 143](../assets/os-lec-ch05/p0143.webp)


## Trang 144 — Cấu trúc phân vùng cho FAT FAT12/16 Sốcluster lớn nhất FAT12: 2^12 −18; FAT16 : 2^16 −18 K/thước max: FAT12: 32MB; FAT16: 2GB/4GB (32K/64K Cluster) FAT32
<a id="p144"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
Cấu trúc phân vùng cho FAT
FAT12/16
Số cluster lớn nhất FAT12: 212 − 18; FAT16 : 216 − 18
K/thước max: FAT12: 32MB; FAT16: 2GB/4GB (32K/64K Cluster)
FAT32
Chỉ dùng 28 bit ⇒ Số cluster lớn nhất 2^28 − 18
K/thước max: 2TB/8TB/16TB (8KB/32KB/64KB Cluster)
Cấu trúc logic của hệ thống FAT
FAT16
BS FAT1 FAT2 ROOT FILES
Vùng hệ thống Vùng dữ liệu
FAT32
BS FAT1 FAT2 ROOT
Vùng hệ thống Vùng dữ liệu
Cluster
70 / 108


![os-lec-ch05 trang 144](../assets/os-lec-ch05/p0144.webp)


## Trang 145 — Hệthống FAT Boot sector
<a id="p145"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
4 Hệ thống FAT
Boot sector
Bảng FAT (File Allocation Table)
Thư mục gốc
71 / 108


![os-lec-ch05 trang 145](../assets/os-lec-ch05/p0145.webp)


## Trang 146 — Cấu trúc Jmp xx Bảng Tham số
<a id="p146"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Cấu trúc
Bảng Tham số
Chương trình mồi
55AA
Jmp xx
Sector đầu tiên của phân vùng
Cấu trúc gồm 3 phần
Bảng tham số đĩa (BPB: Bios Parameter Block)
Chương trình mồi (Boot strap loader)
Chữ ký hệ thống (luôn là 55AA)
72 / 108


![os-lec-ch05 trang 146](../assets/os-lec-ch05/p0146.webp)


## Trang 147 — Cấu trúc bảng tham sốđĩa - Phần chung Stt Ofs Giá trịmẫu Ý nghĩa EB 3C 90 Nhảy đến đầu chương trình mồi Tên hệthống file đã format đĩa 00 02 K/thước 1 sector, t
<a id="p147"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Cấu trúc bảng tham số đĩa - Phần chung
Stt Ofs Kt Giá trị mẫu Ý nghĩa
1 0 3B EB 3C 90 Nhảy đến đầu chương trình mồi
2 3 8B MSDOS5.0 Tên hệ thống file đã format đĩa
3 11 1W 00 02 K/thước 1 sector, thường là 512
4 13 1B 40 Số sector cho một cluster (32K-Cluster)
5 14 1W 01 00 Số scts đứng trước FAT/Số scts để dành
6 16 1B 02 Số bảng FAT
7 17 1W 00 02 Số phần tử của ROOT. FAT32: 00 00
8 19 1W 00 00 sector trên đĩa (< 32M) hoặc 0000
9 21 1B F8 Khuôn dạng đĩa (F8:HD, F0: Đĩa1.44M)
10 22 1W D1 09 Số sector cho một bảng FAT(209)
11 24 1W 3F 00 Số sector cho một rãnh (63)
12 26 1W 40 00 Số đầu đọc ghi (64)
13 28 1DW 3F 00 00 00 Số sector ẩn- Sectors trước volume (63)
14 32 1DW 41 0C 34 00 Tổng số sector trên đĩa (3411009)
73 / 108


![os-lec-ch05 trang 147](../assets/os-lec-ch05/p0147.webp)


## Trang 148 — Cấu trúc bảng tham sốđĩa - Phần dành cho FAT12/FAT16 Stt Ofs Giá trịmẫu Ý nghĩa 80h Sốhiệu ổđĩa vật lý 0: ổA; 80h: ổC Đểdành/Byte cao cho trường #ổđĩa 29h Boot 
<a id="p148"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Cấu trúc bảng tham số đĩa - Phần dành cho FAT12/FAT16
Stt Ofs Kt Giá trị mẫu Ý nghĩa
15 36 1B 80h Số hiệu ổ đĩa vật lý 0: ổ A; 80h: ổ C
16 37 1B 00 Để dành/Byte cao cho trường #ổ đĩa
17 38 1B 29h Boot sector mở rộng 29h
18 39 1DW D513 5B24 Volumn Serial number(245B-13D5)
19 43 11B NO NAME Volumn Label: nhãn đĩa (không dùng)
20 54 8B FAT16 Để dành, thường là đoạn text miêu tả dạng FAT
21 62 - Bootstrap loader
Ví dụ
74 / 108


![os-lec-ch05 trang 148](../assets/os-lec-ch05/p0148.webp)


## Trang 149 — Ví dụ giả mã bảng tham số đĩa của FAT16
<a id="p149"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
75 / 108


![os-lec-ch05 trang 149](../assets/os-lec-ch05/p0149.webp)


## Trang 150 — Ví dụ giả mã bảng tham số đĩa của FAT16
<a id="p150"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
75 / 108


![os-lec-ch05 trang 150](../assets/os-lec-ch05/p0150.webp)


## Trang 151 — Ví dụ giả mã bảng tham số đĩa của FAT16 Jmp+3C
<a id="p151"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Jmp+3C
75 / 108


![os-lec-ch05 trang 151](../assets/os-lec-ch05/p0151.webp)


## Trang 152 — Ví dụ giả mã bảng tham số đĩa của FAT16 OEName: MSDOS5.0
<a id="p152"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
OEName: MSDOS5.0
75 / 108


![os-lec-ch05 trang 152](../assets/os-lec-ch05/p0152.webp)


## Trang 153 — Ví dụ giả mã bảng tham số đĩa của FAT16 Kích thước sector: 512
<a id="p153"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Kích thước sector: 512
75 / 108


![os-lec-ch05 trang 153](../assets/os-lec-ch05/p0153.webp)


## Trang 154 — Ví dụ giả mã bảng tham số đĩa của FAT16 2 sector cho 1 cluster
<a id="p154"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
2 sector cho 1 cluster
75 / 108


![os-lec-ch05 trang 154](../assets/os-lec-ch05/p0154.webp)


## Trang 155 — Ví dụ giả mã bảng tham số đĩa của FAT16 Có 6 sector đứng trước bảng FAT thứ nhất
<a id="p155"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Có 6 sector đứng trước bảng FAT thứ nhất
75 / 108


![os-lec-ch05 trang 155](../assets/os-lec-ch05/p0155.webp)


## Trang 156 — Ví dụ giả mã bảng tham số đĩa của FAT16 Có 2 bảng FAT
<a id="p156"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Có 2 bảng FAT
75 / 108


![os-lec-ch05 trang 156](../assets/os-lec-ch05/p0156.webp)


## Trang 157 — Ví dụ giả mã bảng tham số đĩa của FAT16 Có tối đa 512 phần tử trong thư mục gốc
<a id="p157"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Có tối đa 512 phần tử trong thư mục gốc
75 / 108


![os-lec-ch05 trang 157](../assets/os-lec-ch05/p0157.webp)


## Trang 158 — Ví dụ giả mã bảng tham số đĩa của FAT16 Đĩa lớn hơn 32MB
<a id="p158"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Đĩa lớn hơn 32MB
75 / 108


![os-lec-ch05 trang 158](../assets/os-lec-ch05/p0158.webp)


## Trang 159 — Ví dụ giả mã bảng tham số đĩa của FAT16 Mã nhận diện khuôn dạng đĩa: F8
<a id="p159"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Mã nhận diện khuôn dạng đĩa: F8
75 / 108


![os-lec-ch05 trang 159](../assets/os-lec-ch05/p0159.webp)


## Trang 160 — Ví dụ giả mã bảng tham số đĩa của FAT16 Số sector cho một bảng FAT : 245
<a id="p160"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Số sector cho một bảng FAT : 245
75 / 108


![os-lec-ch05 trang 160](../assets/os-lec-ch05/p0160.webp)


## Trang 161 — Ví dụ giả mã bảng tham số đĩa của FAT16 Số sector cho một rãnh: 63
<a id="p161"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Số sector cho một rãnh: 63
75 / 108


![os-lec-ch05 trang 161](../assets/os-lec-ch05/p0161.webp)


## Trang 162 — Ví dụ giả mã bảng tham số đĩa của FAT16 Số đầu đọc ghi: 255
<a id="p162"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Số đầu đọc ghi: 255
75 / 108


![os-lec-ch05 trang 162](../assets/os-lec-ch05/p0162.webp)


## Trang 163 — Ví dụ giả mã bảng tham số đĩa của FAT16 Số sector ẩn: 63
<a id="p163"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Số sector ẩn: 63
75 / 108


![os-lec-ch05 trang 163](../assets/os-lec-ch05/p0163.webp)


## Trang 164 — Ví dụ giả mã bảng tham số đĩa của FAT16 Tổng số sector của Volume: 125889 (≈64MB)
<a id="p164"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Tổng số sector của Volume: 125889 (≈64MB)
75 / 108


![os-lec-ch05 trang 164](../assets/os-lec-ch05/p0164.webp)


## Trang 165 — Ví dụ giả mã bảng tham số đĩa của FAT16 Số hiệu ổ đĩa vật lý: 00 00
<a id="p165"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Số hiệu ổ đĩa vật lý: 00 00
75 / 108


![os-lec-ch05 trang 165](../assets/os-lec-ch05/p0165.webp)


## Trang 166 — Ví dụ giả mã bảng tham số đĩa của FAT16 BPB mở rộng: 29h
<a id="p166"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
BPB mở rộng: 29h
75 / 108


![os-lec-ch05 trang 166](../assets/os-lec-ch05/p0166.webp)


## Trang 167 — Ví dụ giả mã bảng tham số đĩa của FAT16 Volume serial number: 70D4-EAA6
<a id="p167"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Volume serial number: 70D4-EAA6
75 / 108


![os-lec-ch05 trang 167](../assets/os-lec-ch05/p0167.webp)


## Trang 168 — Ví dụ giả mã bảng tham số đĩa của FAT16 Nhãn đĩa: NO NAME
<a id="p168"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Nhãn đĩa: NO NAME
75 / 108


![os-lec-ch05 trang 168](../assets/os-lec-ch05/p0168.webp)


## Trang 169 — Ví dụ giả mã bảng tham số đĩa của FAT16 Kiểu FAT: FAT16
<a id="p169"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Kiểu FAT: FAT16
75 / 108


![os-lec-ch05 trang 169](../assets/os-lec-ch05/p0169.webp)


## Trang 170 — Ví dụ giả mã bảng tham số đĩa của FAT16 Bắt đầu của chương trình mồi
<a id="p170"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ giả mã bảng tham số đĩa của FAT16
Bắt đầu của chương trình mồi
75 / 108


![os-lec-ch05 trang 170](../assets/os-lec-ch05/p0170.webp)


## Trang 171 — Cấu trúc bảng tham sốđĩa - Phần dành cho FAT32 Stt Ofs Giá trịmẫu Ý nghĩa 1DW Tổng sốsector cho bảng FAT 00 00 Flags: #FAT chính(Không dùng) 00 00 Version: Phiê
<a id="p171"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Cấu trúc bảng tham số đĩa - Phần dành cho FAT32
Stt Ofs Kt Giá trị mẫu Ý nghĩa
15 36 1DW C9 03 00 00 Tổng số sector cho bảng FAT
16 40 1W 00 00 Flags: #FAT chính(Không dùng)
17 42 1W 00 00 Version: Phiên bản FAT32 (Không dùng)
18 44 1DW 02 00 00 00 Số hiệu cluster bắt đầu của ROOT
19 48 1W 01 00 #sector chứa File System information
20 50 1W 06 00 Số hiệu sector dùng backup Bootsector
21 52 12B 00 . . . 00 Để dành
22 64 1B 00 Số hiệu ổ đĩa vật lý 0: ổ A; 80h: ổ C
23 65 1B 00 Để dành/Byte cao cho trường #Driver
24 66 1B 29 Boot sector mở rộng. Luôn có giá trị 29h
25 67 1DW 62 0E 18 66 Volumn Serial number
26 71 11B NO NAME Volumn Label: Nhãn đĩa (Ko s/dụng)
27 82 8B FAT32 Để dành, thường là đoạn text miêu tả dạng FAT
76 / 108


![os-lec-ch05 trang 171](../assets/os-lec-ch05/p0171.webp)


## Trang 172 — Ví dụ Boot sector của một hệ thống dùng FAT32
<a id="p172"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Ví dụ Boot sector của một hệ thống dùng FAT32
77 / 108


![os-lec-ch05 trang 172](../assets/os-lec-ch05/p0172.webp)


## Trang 173 — Kết quả giải mã hệ thống FAT32 bằng chương trình
<a id="p173"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Kết quả giải mã hệ thống FAT32 bằng chương trình
78 / 108


![os-lec-ch05 trang 173](../assets/os-lec-ch05/p0173.webp)


## Trang 174 — File System Information Sector Thường là Sector thứ2 của Volume Cấu trúc Stt Ofs Size Ý nghĩa
<a id="p174"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
File System Information Sector
Thường là Sector thứ 2 của Volume
Ngay sau Boot sector (Sector số hiệu 1)
Cấu trúc
Stt Ofs Size Ý nghĩa
1 0 1DW Chữ ký thứ nhất của FSInfo sector. Giá trị các byte theo thứ tự: 52h 52h 61h 41h
2 4 480B Không rõ, thường chứa giá trị 00
3 484 1DW Chữ ký của File System Information Sector. Giá trị các byte theo thứ tự: 72h 72h 41h 61h
4 488 1DW Số cluster tự do. -1 nếu không xác định
5 492 1DW Số hiệu của cluster vừa mới được cung cấp
6 496 12B Để dành
7 508 2B Không xác định, thường bằng 0
8 510 2B Chữ ký Bootsector. Có giá trị 55 AA
79 / 108


![os-lec-ch05 trang 174](../assets/os-lec-ch05/p0174.webp)


## Trang 175 — File system information sector của một volume dùng FAT32
<a id="p175"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
File system information sector của một volume dùng FAT32
80 / 108


![os-lec-ch05 trang 175](../assets/os-lec-ch05/p0175.webp)


## Trang 176 — File system information sector của một volume dùng FAT32
<a id="p176"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
File system information sector của một volume dùng FAT32
80 / 108


![os-lec-ch05 trang 176](../assets/os-lec-ch05/p0176.webp)


## Trang 177 — Cấu trúc bảng tham sốđĩa cho hệthống NTFS 1 Stt Ofs Giá trịmẫu Ý nghĩa EB 52 90 Nhảy đến đầu chương trình mồi NTFS Tên hệthống file đã format đĩa 00 02 Bytes pe
<a id="p177"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Cấu trúc bảng tham số đĩa cho hệ thống NTFS 1
Stt Ofs Kt Giá trị mẫu Ý nghĩa
1 0 3B EB 52 90 Nhảy đến đầu chương trình mồi
2 3 8B NTFS Tên hệ thống file đã format đĩa
3 11 1W 00 02 Bytes per Sector
4 13 1B 08 Sectors per Cluster (4K-Cluster)
5 14 1W 00 00 Reserved sectors. Allways zero
6 16 1B 00 Allways 0 (FAT: Số bảng FAT)
7 17 1W 00 00 Allways 0 (FAT: Số p/tử của ROOT)
8 19 1W 00 00 Not used by NTFS (FAT:K/thước đĩa)
9 21 1B F8 Media Type
10 22 1W 00 00 Allway 0 (FAT:Sectors cho FAT)
11 24 1W 3F 00 Sector per Track (63)
12 26 1W FF 00 Number of Head (255)
13 28 1DW 3F 00 00 00 Hidden sectors (63)
14 32 1DW 00 00 00 00 Not used by NTFS (FAT: sectors)
81 / 108


![os-lec-ch05 trang 177](../assets/os-lec-ch05/p0177.webp)


## Trang 178 — Cấu trúc bảng tham sốđĩa cho hệthống NTFS 2 Stt Ofs Giá trịmẫu Ý nghĩa 1DW 80 00 80 00 Not used by NTFS(FAT:Tổng sốsec- tors cho FAT) 1LCN 2B 92 00 02 Total sec
<a id="p178"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Cấu trúc bảng tham số đĩa cho hệ thống NTFS 2
Stt Ofs Kt Giá trị mẫu Ý nghĩa
15 36 1DW 80 00 80 00 Not used by NTFS(FAT:Tổng số sec- tors cho FAT)
16 40 1LCN 2B 92 00 02 Total sectors (LCN:LONGLONG)
00 00 00 00 (33591851)
17 48 1LCN 00 00 0C 00 Logical cluster number for MFT
00 00 00 00 (786432)
18 56 1LCN 22 09 20 00 Logical #cluster for MFT mirroring
00 00 00 00 (2099490)
19 64 1DW F6 00 00 00 Clusters per file record segment (246)
20 68 1DW 01 00 00 00 Clusters per index block (1)
21 72 1LCN A6 CA D7 C6 Volume serial number
00 D8 6C 24 246C-D800-C6D7-CAA6
22 80 1DW 00 00 00 00 Checksum
23 84 - Bootstrap loader
82 / 108


![os-lec-ch05 trang 178](../assets/os-lec-ch05/p0178.webp)


## Trang 179 — Boot sectors của một đĩa dùng NTFS
<a id="p179"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Boot sectors của một đĩa dùng NTFS
83 / 108


![os-lec-ch05 trang 179](../assets/os-lec-ch05/p0179.webp)


## Trang 180–181 — Giải mã bảng tham số của đĩa dùng NTFS
<a id="p181"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Giải mã bảng tham số của đĩa dùng NTFS
84 / 108


![os-lec-ch05 trang 181](../assets/os-lec-ch05/p0181.webp)


## Trang 182 — Giải mã bảng tham số của đĩa dùng NTFS
<a id="p182"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Giải mã bảng tham số của đĩa dùng NTFS
84 / 108


![os-lec-ch05 trang 182](../assets/os-lec-ch05/p0182.webp)


## Trang 183–185 — Giải mã bảng tham số của đĩa dùng NTFS
<a id="p185"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Giải mã bảng tham số của đĩa dùng NTFS
84 / 108


![os-lec-ch05 trang 185](../assets/os-lec-ch05/p0185.webp)


## Trang 186 — Giải mã bảng tham số của đĩa dùng NTFS
<a id="p186"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Giải mã bảng tham số của đĩa dùng NTFS
84 / 108


![os-lec-ch05 trang 186](../assets/os-lec-ch05/p0186.webp)


## Trang 187 — Giải mã bảng tham số của đĩa dùng NTFS
<a id="p187"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Giải mã bảng tham số của đĩa dùng NTFS
84 / 108


![os-lec-ch05 trang 187](../assets/os-lec-ch05/p0187.webp)


## Trang 188 — Giải mã bảng tham số của đĩa dùng NTFS
<a id="p188"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Giải mã bảng tham số của đĩa dùng NTFS
84 / 108


![os-lec-ch05 trang 188](../assets/os-lec-ch05/p0188.webp)


## Trang 189 — Giải mã bảng tham số của đĩa dùng NTFS
<a id="p189"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Giải mã bảng tham số của đĩa dùng NTFS
84 / 108


![os-lec-ch05 trang 189](../assets/os-lec-ch05/p0189.webp)


## Trang 190 — Giải mã bảng tham số của đĩa dùng NTFS
<a id="p190"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Giải mã bảng tham số của đĩa dùng NTFS
84 / 108


![os-lec-ch05 trang 190](../assets/os-lec-ch05/p0190.webp)


## Trang 191 — Giải mã bảng tham số của đĩa dùng NTFS
<a id="p191"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Giải mã bảng tham số của đĩa dùng NTFS
84 / 108


![os-lec-ch05 trang 191](../assets/os-lec-ch05/p0191.webp)


## Trang 192 — Giải mã bảng tham số của đĩa dùng NTFS
<a id="p192"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Giải mã bảng tham số của đĩa dùng NTFS
84 / 108


![os-lec-ch05 trang 192](../assets/os-lec-ch05/p0192.webp)


## Trang 193 — Giải mã bảng tham số của đĩa dùng NTFS
<a id="p193"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Giải mã bảng tham số của đĩa dùng NTFS
84 / 108


![os-lec-ch05 trang 193](../assets/os-lec-ch05/p0193.webp)


## Trang 194 — Giải mã bảng tham số của đĩa dùng NTFS
<a id="p194"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Giải mã bảng tham số của đĩa dùng NTFS
84 / 108


![os-lec-ch05 trang 194](../assets/os-lec-ch05/p0194.webp)


## Trang 195 — Giải mã bảng tham số của đĩa dùng NTFS
<a id="p195"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.1 Boot sector
Giải mã bảng tham số của đĩa dùng NTFS
84 / 108


![os-lec-ch05 trang 195](../assets/os-lec-ch05/p0195.webp)


## Trang 196 — Hệthống FAT Boot sector
<a id="p196"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.2 Bảng FAT
4 Hệ thống FAT
Boot sector
Bảng FAT (File Allocation Table)
Thư mục gốc
85 / 108


![os-lec-ch05 trang 196](../assets/os-lec-ch05/p0196.webp)


## Trang 197 — Mục đích FAT được sử dụng để quản lý các khối nhớ (blocks/clusters) trong vùng dữ liệu của bộ nhớ lưu trữ Khối nhớ đang sử dụng
<a id="p197"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.2 Bảng FAT
Mục đích
FAT được sử dụng để quản lý các khối nhớ (blocks/clusters) trong vùng dữ liệu của bộ nhớ lưu trữ
Khối nhớ đang sử dụng
Phân phối cho từng file/thư mục
Khối nhớ tự do
Khối nhớ bị hỏng
Thực hiện như thế nào ?
86 / 108


![os-lec-ch05 trang 197](../assets/os-lec-ch05/p0197.webp)


## Trang 198 — Phương pháp FAT gồm nhiều phần tử Mỗi phần tửcó thể12bit, 16bit, 32bit Mỗi phần tửứng với 1 khối (cluster) trên vùng dữliệu
<a id="p198"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.2 Bảng FAT
Phương pháp
FAT gồm nhiều phần tử
Mỗi phần tử có thể 12bit, 16bit, 32bit
Mỗi phần tử ứng với 1 khối (cluster) trên vùng dữ liệu
2 phần tử đầu (0,1) có ý nghĩa đặc biệt
Khuôn dạng đĩa, Bit shutdown, Bit diskerrror
Phần tử thứ 2 ứng với cluster đầu của phần Data
FAT
0 1 2 3 4 5 6 7 8 9 10
Special
values
DATA
#2 #3 #4 #5 #6 #7 #8 #9
87 / 108


![os-lec-ch05 trang 198](../assets/os-lec-ch05/p0198.webp)


## Trang 199 — Cài đặt Mỗi phần tử của bảng FAT mang một giá trị đặc trưng cho tính chất của cluster tương ứng FAT[(32)16]12 Ý nghĩa
<a id="p199"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.2 Bảng FAT
Cài đặt
Mỗi phần tử của bảng FAT mang một giá trị đặc trưng cho tính chất của cluster tương ứng
FAT[(32)16]12 Ý nghĩa
[(0000)0]000h Cluster tương ứng tự do
[(0000)0]001h Giá trị không sử dụng
[(0000)0]002h Cluster đang được sử dụng. Giá trị đóng vai
→[(0FFF)F]FEFh trò con trỏ, trỏ tới cluster tiếp theo của file
[(0FFF)F]FF0h Các giá trị để dành, chưa được sử dụng
→[(0FFF)F]FF6h
[(0FFF)F]FF7h Đánh dấu cluster tương ứng bị hỏng
[(0FFF)F]FF8h→ Cluster đang đc sử dụng và là cluster cuối cùng
→[(0FFF)F]FFFh của file (EOC:End Of Cluster chain). Thực tế thường dùng giá trị [(0FFF)F]FFFh
88 / 108


![os-lec-ch05 trang 199](../assets/os-lec-ch05/p0199.webp)


## Trang 200–201 — Liên kết các cluster Root entry 008 ABC TXT A Time Date Size FAT
<a id="p201"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.2 Bảng FAT
Liên kết các cluster
Root entry
ABC TXT A Time Date 008 Size
FAT 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19
Special
values 00 00 00 00 00
03 04 05 FFF 09 10 12 15 16 FFF
FF7 21 FFF
DATA
#2 #3 #4 #5 #6 #7 #8 #9 #10 #11
#12 #13 #14 #15 #16 #17 #18 #19 #20 #21
89 / 108


![os-lec-ch05 trang 201](../assets/os-lec-ch05/p0201.webp)


## Trang 202 — Liên kết các cluster Root entry 008 ABC TXT A Time Date Size FAT
<a id="p202"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.2 Bảng FAT
Liên kết các cluster
Root entry
ABC TXT A Time Date 008 Size
FAT 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19
Special
values 00 00 00 00 00
03 04 05 FFF 09 10 12 15 16 FFF
FF7 21 FFF
DATA
#2 #3 #4 #5 #6 #7 #8 #9 #10 #11
#12 #13 #14 #15 #16 #17 #18 #19 #20 #21
89 / 108


![os-lec-ch05 trang 202](../assets/os-lec-ch05/p0202.webp)


## Trang 203 — Liên kết các cluster Root entry 008 ABC TXT A Time Date Size FAT
<a id="p203"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.2 Bảng FAT
Liên kết các cluster
Root entry
ABC TXT A Time Date 008 Size
FAT 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19
Special
values 00 00 00 00 00
03 04 05 FFF 09 10 12 15 16 FFF
FF7 21 FFF
DATA
#2 #3 #4 #5 #6 #7 #8 #9 #10 #11
#12 #13 #14 #15 #16 #17 #18 #19 #20 #21
89 / 108


![os-lec-ch05 trang 203](../assets/os-lec-ch05/p0203.webp)


## Trang 204 — Liên kết các cluster Root entry 008 ABC TXT A Time Date Size FAT
<a id="p204"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.2 Bảng FAT
Liên kết các cluster
Root entry
ABC TXT A Time Date 008 Size
FAT 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19
Special
values 00 00 00 00 00
03 04 05 FFF 09 10 12 15 16 FFF
FF7 21 FFF
DATA
#2 #3 #4 #5 #6 #7 #8 #9 #10 #11
#12 #13 #14 #15 #16 #17 #18 #19 #20 #21
89 / 108


![os-lec-ch05 trang 204](../assets/os-lec-ch05/p0204.webp)


## Trang 205 — Liên kết các cluster Root entry 008 ABC TXT A Time Date Size FAT
<a id="p205"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.2 Bảng FAT
Liên kết các cluster
Root entry
ABC TXT A Time Date 008 Size
FAT 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19
Special
values 00 00 00 00 00
03 04 05 FFF 09 10 12 15 16 FFF
FF7 21 FFF
DATA
#2 #3 #4 #5 #6 #7 #8 #9 #10 #11
#12 #13 #14 #15 #16 #17 #18 #19 #20 #21
89 / 108


![os-lec-ch05 trang 205](../assets/os-lec-ch05/p0205.webp)


## Trang 206 — Ví dụ: Đọc một sector của FAT32
<a id="p206"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.2 Bảng FAT
Ví dụ: Đọc một sector của FAT32
#include <windows.h>
#include <stdio.h>
int main(int argc, char *argv[]){
HANDLE hDisk;
BYTE Buf[512];
DWORD FAT[128];
WORD FATAddr; DWORD byteread, i;
hDisk = CreateFile("\\\\.\\F:", GENERIC_READ,
FILE_SHARE_READ | FILE_SHARE_WRITE,
NULL, OPEN_EXISTING,0,NULL);
ReadFile(hDisk,Buf,512,&byteread,NULL);
memcpy(&FATAddr,&Buf[14],2);//Offset 14 Sector truoc FAT
SetFilePointer(hDisk,FATAddr * 512, NULL,FILE_BEGIN);
ReadFile(hDisk,FAT,512,&byteread,NULL);
for(i=0;i<128;i++) printf(" %08X ",FAT[i]);
CloseHandle(hDisk);
return 0;
}
90 / 108


![os-lec-ch05 trang 206](../assets/os-lec-ch05/p0206.webp)


## Trang 207 — Ví dụ: Sector đầu của một FAT32 A Root entry FAT
<a id="p207"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.2 Bảng FAT
Ví dụ: Sector đầu của một FAT32
A Root entry
FAT
91 / 108


![os-lec-ch05 trang 207](../assets/os-lec-ch05/p0207.webp)


## Trang 208 — Hệthống FAT Boot sector
<a id="p208"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
4 Hệ thống FAT
Boot sector
Bảng FAT (File Allocation Table)
Thư mục gốc
92 / 108


![os-lec-ch05 trang 208](../assets/os-lec-ch05/p0208.webp)


## Trang 209 — Cấu trúc thư mục gốc Bảng gồm các bản ghi file
<a id="p209"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Cấu trúc thư mục gốc
Bảng gồm các bản ghi file
Mỗi bản ghi có kích thước 32 bytes
Chứa các thông tin liên quan tới một file/thư mục/ nhãn đĩa
Hệ thống FAT12/FAT16
Thư mục gốc nằm ngay sau các bảng FAT
Kích thước = Số phần tử tối đa trong thư mục gốc * 32
512
Hệ thống FAT32
Vị trí được xác định dựa vào BPB
Trường 18: Số hiệu cluster đầu của ROOT
Kích thước không xác định
Hỗ trợ tên file dài (LFN: Long File Name)
Một file có thể sử dụng nhiều hơn một phần tử
93 / 108


![os-lec-ch05 trang 209](../assets/os-lec-ch05/p0209.webp)


## Trang 210 — Cấu trúc một phần tử Stt Ofs Size Ý nghĩa Tên file Phần mởrộng Thuộc tính của file 10B Không dùng với FAT12/FAT16. Sửdụng với FAT32
<a id="p210"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Cấu trúc một phần tử
Stt Ofs Size Ý nghĩa
1 0 8B Tên file
2 8 3B Phần mở rộng
3 11 1B Thuộc tính của file
4 12 10B Không dùng với FAT12/FAT16. Sử dụng với FAT32
4.1 12 1B Để dành
4.2 13 1B Thời điểm tạo file, theo đơn vị 10ms
4.3 14 1W Thời điểm tạo file (giờ - phút - giây)
4.4 16 1W Ngày tạo file (tạo bởi ứng dụng hoặc bởi copy sang)
4.5 18 1W Ngày truy nhập cuối
4.6 20 1W Số hiệu cluster bắt đầu của file(FAT32: Phần cao)
5 22 1W Thời gian cập nhật cuối cùng
6 24 1W Ngày cập nhật cuối (không y/cầu sau ngày tạo file)
7 26 1W Số hiệu cluster bắt đầu của file (FAT32: Phần thấp)
8 28 1DW Kích thước tính bằng byte
94 / 108


![os-lec-ch05 trang 210](../assets/os-lec-ch05/p0210.webp)


## Trang 211 — Cấu trúc một phần tử:Tên file Chuỗi ASCII chứa tên file. Các ký tựlà chữin Không chấp nhận khoảng trống ởgiữa Nếu ít hơn 8 ký tự, được chèn các ký tựtrống cho đ
<a id="p211"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Cấu trúc một phần tử :Tên file
Chuỗi ASCII chứa tên file. Các ký tự là chữ in
Không chấp nhận khoảng trống ở giữa
Các câu lệnh copy, del,... không nhận biết tên có dấu trắng
Nếu ít hơn 8 ký tự, được chèn các ký tự trống cho đủ 8
Ký tự đầu có thể mang ý nghĩa đặc biệt
00h: Phần tử đầu tiên của phần chưa dùng đến
E5h (ký tự "δ"): File tương ứng với phần tử này đã bị xóa.
2Eh (ký tự "."): Đây là thư mục con
Trường số hiệu cluster bắt đầu chỉ đến chính nó
Cấu trúc như thư mục con giống như thư mục gốc: gồm các phần tử 32bytes
2Eh2Eh (ký tự ".."): Đây là thư mục cha của thư mục hiện tại
Trường số hiệu cluster bắt đầu chỉ đến thư mục cha
Nếu cha là gốc, #cluster bắt đầu bằng zero (FAT12/16)
Thư mục con nằm trên phần Data, được quản lý như một file
⇒ File của các bản ghi file
FAT12/16: Thư mục gốc ở vị trí xác định; FAT32: Thư mục gốc cũng nằm trong phần data
95 / 108


![os-lec-ch05 trang 211](../assets/os-lec-ch05/p0211.webp)


## Trang 212–216 — Thư mục con Name DATA Sub-1
<a id="p216"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Thư mục con
Name A Clst
DATA V 00
Sub-1 D
File-A A
Sub-2 D
ROOT
. D
.. D
File-F A
Sub-11 D
File-B A
Sub-directory
F
. D
.. D
File-E A
Sub-directory
F
F
. D
.. D
File-C A
File-D A
Sub-directory
F
F
F
96 / 108


![os-lec-ch05 trang 216](../assets/os-lec-ch05/p0216.webp)


## Trang 217 — Thư mục con Name DATA DATA Sub-1 Sub-1
<a id="p217"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Thư mục con
Name A Clst
DATA V 00
Sub-1 D
File-A A
Sub-2 D
ROOT
. D
.. D
File-F A
Sub-11 D
File-B A
Sub-directory
F
. D
.. D
File-E A
Sub-directory
F
F
. D
.. D
File-C A
File-D A
Sub-directory
F
F
F
DATA
Sub-1
File-F
Sub-11
File-C
File-D
File-B
File-A
Sub-2
File-E
96 / 108


![os-lec-ch05 trang 217](../assets/os-lec-ch05/p0217.webp)


## Trang 218 — Cấu trúc một phần tử : Trường thuộc tính
<a id="p218"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Cấu trúc một phần tử : Trường thuộc tính
Ví dụ: Byte thuộc tính 0Fh: 0 0 0 0 1 1 1 1
⇒ Có các thuộc tính Volume label+System+Hidden+Read only
Ghi chú: Giá trị byte thuộc tính 0x0F không sử dụng trong
MS-DOS ⇒ Dùng để đánh dấu là phần tử Long File Name
97 / 108


![os-lec-ch05 trang 218](../assets/os-lec-ch05/p0218.webp)


## Trang 219 — Cấu trúc một phần tử: Trường thời gian
<a id="p219"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Cấu trúc một phần tử: Trường thời gian
Ví dụ: 15 giờ 34 phút 45 giây
0 1 1 1 1 1 0 0 0 1 0 1 0 1 1 0
Có giá trị : 7C56
98 / 108


![os-lec-ch05 trang 219](../assets/os-lec-ch05/p0219.webp)


## Trang 220 — Cấu trúc một phần tử : Trường ngày tháng
<a id="p220"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Cấu trúc một phần tử : Trường ngày tháng
Ví dụ: 17 tháng 5 năm 2011
0 0 1 1 1 1 1 0 1 0 1 1 0 0 0 1
Có giá trị : 3EB1
99 / 108


![os-lec-ch05 trang 220](../assets/os-lec-ch05/p0220.webp)


## Trang 221 — Hệthống Long File Name (LFN) Ofs Ý nghĩa Trường thứtự. ... 5 ký tựunicode đầu tiên
<a id="p221"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Hệ thống Long File Name (LFN)
Phần tử 8.3 (ttt∼n.xxx)
Phần tử LFN 1
Phần tử LFN 2
Phần tử LFN 3
...
Ofs Kt Ý nghĩa
0 1B Trường thứ tự.
1 5W 5 ký tự unicode đầu tiên
11 1B Thuộc tính. Đánh dấu là phần tử
LFN. Luôn có giá trị 0Fh
12 1B Để dành (00)
13 1B Checksum: Cho phép kiểm tra tên
file dài có ứng với tên file 8.3?
14 6W Các ký tự unicode 6,7,8,9,10,11
26 1W Số hiệu cluster. Không dùng (0000)
28 1W Ký tự unicode 12
30 1W Ký tự unicode 13
100 / 108


![os-lec-ch05 trang 221](../assets/os-lec-ch05/p0221.webp)


## Trang 222 — Hệthống Long File Name: Trường thứtự Cho biết trật tựcác phần tửLFN Phần tửđầu tiên có giá trịtrường thứtựbằng 1 Phần tửcuối sẽdùng bít số6 đểđánh dấu
<a id="p222"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Hệ thống Long File Name: Trường thứ tự
Cho biết trật tự các phần tử LFN
Mỗi phần tử LFN chứa 13 ký tự Unicode
Phần tử đầu tiên có giá trị trường thứ tự bằng 1
Phần tử cuối sẽ dùng bít số 6 để đánh dấu
Chỉ dùng tối đa 20 phần tử
Sau ký tự cuối cùng là 0x00 0x00.
Các ký tự không sử dụng có giá trị 0xFF 0xFF
Bít số 7 (0x80) cho biết phần tử tương ứng đã bị xóa
Ví dụ file "This is a very long file name.docx"
Entry Ord Attr Data
LFN 3 0x43 0x0F ame.docx
LFN 2 0x02 0x0F y long file n
LFN 1 0x01 0x0F This is a ver
8.3 Name THISIS∼1.DOC
101 / 108


![os-lec-ch05 trang 222](../assets/os-lec-ch05/p0222.webp)


## Trang 223 — Ví dụ: Một sector của ROOT
<a id="p223"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Ví dụ: Một sector của ROOT
102 / 108


![os-lec-ch05 trang 223](../assets/os-lec-ch05/p0223.webp)


## Trang 224 — Ví dụ: Nội dụng của ROOT
<a id="p224"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Ví dụ: Nội dụng của ROOT
103 / 108


![os-lec-ch05 trang 224](../assets/os-lec-ch05/p0224.webp)


## Trang 225 — Giải mã ROOT 1
<a id="p225"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Giải mã ROOT 1
104 / 108


![os-lec-ch05 trang 225](../assets/os-lec-ch05/p0225.webp)


## Trang 226–227 — Giải mã ROOT 1 DATA Nhãn đĩa
<a id="p227"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Giải mã ROOT 1
Nhãn đĩa
DATA
#Cluster : 0 Size : 0
File đã bị xóa
104 / 108


![os-lec-ch05 trang 227](../assets/os-lec-ch05/p0227.webp)


## Trang 228 — Giải mã ROOT 2 File ReadMBR.C
<a id="p228"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Giải mã ROOT 2
File ReadMBR.C
105 / 108


![os-lec-ch05 trang 228](../assets/os-lec-ch05/p0228.webp)


## Trang 229 — Giải mã ROOT 2 File ReadMBR.C Tên file: READMBR
<a id="p229"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Giải mã ROOT 2
File ReadMBR.C
Tên file: READMBR
105 / 108


![os-lec-ch05 trang 229](../assets/os-lec-ch05/p0229.webp)


## Trang 230–232 — Giải mã ROOT 2 File ReadMBR.C Lưu trữ 600ms Mởrộng: C Tên file: READMBR
<a id="p232"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Giải mã ROOT 2
File ReadMBR.C
Tên file: READMBR Mở rộng: C
Lưu trữ
600ms
105 / 108


![os-lec-ch05 trang 232](../assets/os-lec-ch05/p0232.webp)


## Trang 233 — Giải mã ROOT 2 Create time 11h28m12s File ReadMBR.C Lưu trữ 600ms Mởrộng: C Tên file: READMBR
<a id="p233"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Giải mã ROOT 2
File ReadMBR.C
Tên file: READMBR Mở rộng: C
Lưu trữ
600ms
Create time
11h28m12s
105 / 108


![os-lec-ch05 trang 233](../assets/os-lec-ch05/p0233.webp)


## Trang 234 — Giải mã ROOT 2 Create time 11h28m12s File ReadMBR.C Lưu trữ 600ms Mởrộng: C Tên file: READMBR
<a id="p234"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Giải mã ROOT 2
File ReadMBR.C
Tên file: READMBR Mở rộng: C
Lưu trữ
600ms
Create time
11h28m12s
Create date
05/05/2011
105 / 108


![os-lec-ch05 trang 234](../assets/os-lec-ch05/p0234.webp)


## Trang 235 — Giải mã ROOT 2 Create time 11h28m12s File ReadMBR.C Lưu trữ 600ms Mởrộng: C Tên file: READMBR
<a id="p235"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Giải mã ROOT 2
File ReadMBR.C
Tên file: READMBR Mở rộng: C
Lưu trữ
600ms
Create time
11h28m12s
Create date
05/05/2011
Last access
05/05/2011
105 / 108


![os-lec-ch05 trang 235](../assets/os-lec-ch05/p0235.webp)


## Trang 236 — Giải mã ROOT 2 Create time 11h28m12s File ReadMBR.C Lưu trữ 600ms Mởrộng: C Tên file: READMBR
<a id="p236"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Giải mã ROOT 2
File ReadMBR.C
Tên file: READMBR Mở rộng: C
Lưu trữ
600ms
Create time
11h28m12s
Create date
05/05/2011
Last access
05/05/2011
Modified time
15h14m30s
105 / 108


![os-lec-ch05 trang 236](../assets/os-lec-ch05/p0236.webp)


## Trang 237 — Giải mã ROOT 2 Create time 11h28m12s File ReadMBR.C Lưu trữ 600ms Mởrộng: C Tên file: READMBR
<a id="p237"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Giải mã ROOT 2
File ReadMBR.C
Tên file: READMBR Mở rộng: C
Lưu trữ
600ms
Create time
11h28m12s
Create date
05/05/2011
Last access
05/05/2011
Modified time
15h14m30s
Modified date
04/05/2011
105 / 108


![os-lec-ch05 trang 237](../assets/os-lec-ch05/p0237.webp)


## Trang 238 — Giải mã ROOT 2 Create time 11h28m12s File ReadMBR.C Lưu trữ 600ms Mởrộng: C Tên file: READMBR
<a id="p238"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Giải mã ROOT 2
File ReadMBR.C
Tên file: READMBR Mở rộng: C
Lưu trữ
600ms
Create time
11h28m12s
Create date
05/05/2011
Last access
05/05/2011
Modified time
15h14m30s
Modified date
04/05/2011
First cluster
11840
105 / 108


![os-lec-ch05 trang 238](../assets/os-lec-ch05/p0238.webp)


## Trang 239 — Giải mã ROOT 2 Create time 11h28m12s File ReadMBR.C Lưu trữ 600ms Mởrộng: C Tên file: READMBR
<a id="p239"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Giải mã ROOT 2
File ReadMBR.C
Tên file: READMBR Mở rộng: C
Lưu trữ
600ms
Create time
11h28m12s
Create date
05/05/2011
Last access
05/05/2011
Modified time
15h14m30s
Modified date
04/05/2011
First cluster
11840
File size :2749
105 / 108


![os-lec-ch05 trang 239](../assets/os-lec-ch05/p0239.webp)


## Trang 240 — Giải mã ROOT 3
<a id="p240"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Giải mã ROOT 3
106 / 108


![os-lec-ch05 trang 240](../assets/os-lec-ch05/p0240.webp)


## Trang 241 — Giải mã ROOT 3 File: ReadBiosSector.c Phần tửLFN# 1(ReadBiosSecto) Phần tửLFN#2 - LFN cuối (r.c)
<a id="p241"></a>

Chương 5: Quản lý hệ thống file
4. Hệ thống FAT
4.3 Thư mục gốc
Giải mã ROOT 3
File: ReadBiosSector.c
Phần tử LFN#2 - LFN cuối (r.c)
Ký tự sau ký tự cuối (0x00 00)
Phần tử LFN# 1(ReadBiosSecto)
Phần tử 8.3 thường
READBI∼1.C
106 / 108


![os-lec-ch05 trang 241](../assets/os-lec-ch05/p0241.webp)


## Trang 242 — Bài tập Viết chương trình Diskedit
<a id="p242"></a>

Chương 5: Quản lý hệ thống file
Bài tập
1 Viết chương trình Diskedit
Cho phép xem (và sửa chữa) từng sector của một đĩa cứng.
Các sector được hiện thị dưới cả 2 dạng: Hexa và ASCII
2 Viết chương trình liệt kê tất cả các phân vùng của ổ đĩa cứng.
Nếu phân vùng sử dụng hệ thống file FAT32 hoặc NTFS, đưa ra các thông tin tương ứng
3 Viết chương trình đưa ra nội dung của thư mục gốc của đĩa cứng sử dụng FAT32
Chỉ sử dụng thủ tục đọc sector trên đĩa
4 Nghiên cứu cách tổ chức của các hệ thống file NTFS, EXT3
5 Xây dựng một hệ thống file trên một đĩa ảo
107 / 108


![os-lec-ch05 trang 242](../assets/os-lec-ch05/p0242.webp)


## Trang 243 — Kết luận Hệthống file Khái niệm file Cấu trúc thư mục Cài đặt hệthống file
<a id="p243"></a>

Chương 5: Quản lý hệ thống file
Kết luận
1 Hệ thống file
Khái niệm file
Cấu trúc thư mục
2 Cài đặt hệ thống file
Cài đặt thư mục
Các phương pháp phân phối vùng lưu trữ
Quản lý vùng lưu trữ tự do
3 Tổ chức thông tin trên đĩa từ
Cấu trúc vật lý của đĩa
Cấu trúc logic của đĩa
4 Hệ thống FAT
Boot sector
Bảng FAT (File Allocation Table)
Thư mục gốc
108 / 108


![os-lec-ch05 trang 243](../assets/os-lec-ch05/p0243.webp)
