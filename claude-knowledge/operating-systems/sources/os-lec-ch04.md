# IT3070-Four.pdf

- doc_id: `os-lec-ch04`
- nguồn: `operating-systems/lectures/IT3070-Four.pdf`
- loại: slides
- số trang: 254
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
1 / 98


![os-lec-ch04 trang 1](../assets/os-lec-ch04/p0001.webp)


## Trang 2 — Chương 4: Quản lý bộ nhớ
<a id="p2"></a>

Chương 4: Quản lý bộ nhớ
Chương 4. Quản lý bộ nhớ
2 / 98


![os-lec-ch04 trang 2](../assets/os-lec-ch04/p0002.webp)


## Trang 3–5 — Giới thiệu Mục đích của hệ thống máy tính: thực hiện chương trình
<a id="p5"></a>

Chương 4: Quản lý bộ nhớ
Giới thiệu
Mục đích của hệ thống máy tính: thực hiện chương trình
Chương trình và dữ liệu (toàn bộ hoặc một phần) phải nằm trong bộ nhớ chính trong khi thực hiện
Byte tích cực:Những byte nội dung đang được thực hiện tại thời điểm quan sát:
Phần chương trình chưa đưa vào bộ nhớ chính được lưu trên bộ nhớ thứ cấp (VD: đĩa cứng)⇒ Bộ nhớ ảo
Cho phép lập trình viên không lo lắng về giới hạn bộ nhớ vật lý
Để s/d CPU hiệu quả và tăng tốc độ đáp ứng của hệ thống:
Cần luân chuyển CPU thường xuyên giữa các tiến trình
Điều phối CPU (Phần 3- Chương 2)
Cần nhiều tiến trình sẵn sàng trong bộ nhớ
Hệ số song song của hệ thống: Số tiến trình đồng thời tồn tại trong hệ thống
Tồn tại nhiều sơ đồ quản lý bộ nhớ khác nhau
Nhiều sơ đồ đòi hỏi trợ giúp từ phần cứng
Thiết kế phần cứng có thể được tích hợp chặt chẽ với HDH
3 / 98


![os-lec-ch04 trang 5](../assets/os-lec-ch04/p0005.webp)


## Trang 6 — Nội dung chính Tổng quan
<a id="p6"></a>

Chương 4: Quản lý bộ nhớ
Nội dung chính
1 Tổng quan
2 Các chiến lược quản lý bộ nhớ
3 Bộ nhớ ảo
4 Quản lý bộ nhớ trong VXL họ Intel
4 / 98


![os-lec-ch04 trang 6](../assets/os-lec-ch04/p0006.webp)


## Trang 7 — Nội dung chính Tổng quan
<a id="p7"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
Nội dung chính
1 Tổng quan
2 Các chiến lược quản lý bộ nhớ
3 Bộ nhớ ảo
4 Quản lý bộ nhớ trong VXL họ Intel
5 / 98


![os-lec-ch04 trang 7](../assets/os-lec-ch04/p0007.webp)


## Trang 8 — Tổng quan Ví dụ
<a id="p8"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
1 Tổng quan
Ví dụ
Bộ nhớ và chương trình
Liên kết địa chỉ
Các cấu trúc chương trình
6 / 98


![os-lec-ch04 trang 8](../assets/os-lec-ch04/p0008.webp)


## Trang 9 — Chương 4: Quản lý bộnhớ 1. Tổng quan 1.1 Ví dụ 1 Demo: Chu kỳthực hiện lệnh
<a id="p9"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
1
Demo: Chu kỳ thực hiện lệnh
2 Tạo file thực thi dùng ngôn ngữ máy
3 Tạo file thực thi từ nhiều modul
7 / 98


![os-lec-ch04 trang 9](../assets/os-lec-ch04/p0009.webp)


## Trang 10 — Ví dụ1: Tạo chương trình thực thi dùng ngôn ngữmáy #include <stdio.h> char buf[19]={ 0xEB,0x08,0x48,0x65,0x6C, 0x6C,0x6F,0x21,0x24,0x90, 0xB4,0x09,0xBA,0x02,0x0
<a id="p10"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Ví dụ 1: Tạo chương trình thực thi dùng ngôn ngữ máy
#include <stdio.h>
char buf[19]={
0xEB,0x08,0x48,0x65,0x6C, 0x6C,0x6F,0x21,0x24,0x90,
0xB4,0x09,0xBA,0x02,0x01,0xCD,0x21,0xCD,0x20};
int main(int argc, char *argv[]){
int i;
FILE * f = fopen("Toto.com","w+");
for(i= 0; i < 19;i++)
fprintf(f,"%c",buf[i]);
fclose(f);
return 0;
}
8 / 98


![os-lec-ch04 trang 10](../assets/os-lec-ch04/p0010.webp)


## Trang 11 — Ví dụ 1: Kết quả File toto.com có kích thước 19 bytes
<a id="p11"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Ví dụ 1: Kết quả
File toto.com có kích thước 19 bytes
Nội dung các câu lệnh trong chương trình thực thi toto.com?
9 / 98


![os-lec-ch04 trang 11](../assets/os-lec-ch04/p0011.webp)


## Trang 12 — Ví dụ 1: Nội dung file Dùng debug xem nội dung file và dịch ngược ra hợp ngữ
<a id="p12"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Ví dụ 1: Nội dung file
Dùng debug xem nội dung file và dịch ngược ra hợp ngữ
10 / 98


![os-lec-ch04 trang 12](../assets/os-lec-ch04/p0012.webp)


## Trang 13–15 — Ví dụ1: Thực hiện file toto.com CS:0000 PSP: Program Dịch ngược Segment Prefix . . .
<a id="p15"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Ví dụ 1: Thực hiện file toto.com
Nội dung file Toto.com (19 bytes)
EB 08 48 65 6C 6C 6F 21 24 90 B4 09 BA 02 01 CD 21 CD 20
Dịch ngược
JMP 010A
DB ’Hello!$’
NOP
MOV AH, 9
MOV DX, 0102
INT 21
INT 20
CS:0000 PSP: Program
. . . Segment Prefix
CS:0100 JMP 010A ⇐CS:IP
CS:0102 ’Hello!$’
CS:0109 NOP
CS:010A MOV AH, 9
CS:010C MOV DX, 0102
CS:010F INT 21
CS:0111 INT 20
CS:0113 . . .
Khi thực hiện, nạp toto.com vào bộ nhớ tại địa chỉ CS:0100
Các thanh ghi đoạn CS, ES, DS,SS cùng trỏ tới PSP
Thanh ghi IP có giá trị 100 (CS:IP trỏ đến lệnh đầu tiên)
SP trỏ tới cuối đoạn; Các thanh ghi thông dụng bị xóa (0)
11 / 98


![os-lec-ch04 trang 15](../assets/os-lec-ch04/p0015.webp)


## Trang 16 — Ví dụ1: Thực hiện file toto.com CS:0000 PSP: Program Dịch ngược Segment Prefix . . .
<a id="p16"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Ví dụ 1: Thực hiện file toto.com
Nội dung file Toto.com (19 bytes)
EB 08 48 65 6C 6C 6F 21 24 90 B4 09 BA 02 01 CD 21 CD 20
Dịch ngược
JMP 010A
DB ’Hello!$’
NOP
MOV AH, 9
MOV DX, 0102
INT 21
INT 20
CS:0000 PSP: Program
. . . Segment Prefix
CS:0100 JMP 010A
CS:0102 ’Hello!$’
CS:0109 NOP
CS:010A MOV AH, 9 ⇐CS:IP
CS:010C MOV DX, 0102
CS:010F INT 21
CS:0111 INT 20
CS:0113 . . .
Khi thực hiện, nạp toto.com vào bộ nhớ tại địa chỉ CS:0100
Các thanh ghi đoạn CS, ES, DS,SS cùng trỏ tới PSP
Thanh ghi IP có giá trị 100 (CS:IP trỏ đến lệnh đầu tiên)
SP trỏ tới cuối đoạn; Các thanh ghi thông dụng bị xóa (0)
11 / 98


![os-lec-ch04 trang 16](../assets/os-lec-ch04/p0016.webp)


## Trang 17 — Ví dụ1: Thực hiện file toto.com CS:0000 PSP: Program Dịch ngược Segment Prefix . . .
<a id="p17"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Ví dụ 1: Thực hiện file toto.com
Nội dung file Toto.com (19 bytes)
EB 08 48 65 6C 6C 6F 21 24 90 B4 09 BA 02 01 CD 21 CD 20
Dịch ngược
JMP 010A
DB ’Hello!$’
NOP
MOV AH, 9
MOV DX, 0102
INT 21
INT 20
CS:0000 PSP: Program
. . . Segment Prefix
CS:0100 JMP 010A
CS:0102 ’Hello!$’
CS:0109 NOP
CS:010A MOV AH, 9
CS:010C MOV DX, 0102 ⇐CS:IP
CS:010F INT 21
CS:0111 INT 20
CS:0113 . . .
Khi thực hiện, nạp toto.com vào bộ nhớ tại địa chỉ CS:0100
Các thanh ghi đoạn CS, ES, DS,SS cùng trỏ tới PSP
Thanh ghi IP có giá trị 100 (CS:IP trỏ đến lệnh đầu tiên)
SP trỏ tới cuối đoạn; Các thanh ghi thông dụng bị xóa (0)
11 / 98


![os-lec-ch04 trang 17](../assets/os-lec-ch04/p0017.webp)


## Trang 18 — Ví dụ1: Thực hiện file toto.com CS:0000 PSP: Program Dịch ngược Segment Prefix . . .
<a id="p18"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Ví dụ 1: Thực hiện file toto.com
Nội dung file Toto.com (19 bytes)
EB 08 48 65 6C 6C 6F 21 24 90 B4 09 BA 02 01 CD 21 CD 20
Dịch ngược
JMP 010A
DB ’Hello!$’
NOP
MOV AH, 9
MOV DX, 0102
INT 21
INT 20
CS:0000 PSP: Program
. . . Segment Prefix
CS:0100 JMP 010A
CS:0102 ’Hello!$’
CS:0109 NOP
CS:010A MOV AH, 9
CS:010C MOV DX, 0102
CS:010F INT 21 ⇐CS:IP
CS:0111 INT 20
CS:0113 . . .
Khi thực hiện, nạp toto.com vào bộ nhớ tại địa chỉ CS:0100
Các thanh ghi đoạn CS, ES, DS,SS cùng trỏ tới PSP
Thanh ghi IP có giá trị 100 (CS:IP trỏ đến lệnh đầu tiên)
SP trỏ tới cuối đoạn; Các thanh ghi thông dụng bị xóa (0)
11 / 98


![os-lec-ch04 trang 18](../assets/os-lec-ch04/p0018.webp)


## Trang 19 — Ví dụ1: Thực hiện file toto.com Hello! CS:0000 PSP: Program Dịch ngược Segment Prefix . . .
<a id="p19"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Ví dụ 1: Thực hiện file toto.com
Nội dung file Toto.com (19 bytes)
EB 08 48 65 6C 6C 6F 21 24 90 B4 09 BA 02 01 CD 21 CD 20
Dịch ngược
JMP 010A
DB ’Hello!$’
NOP
MOV AH, 9
MOV DX, 0102
INT 21
INT 20
CS:0000 PSP: Program Hello!
. . . Segment Prefix
CS:0100 JMP 010A
CS:0102 ’Hello!$’
CS:0109 NOP
CS:010A MOV AH, 9
CS:010C MOV DX, 0102
CS:010F INT 21
CS:0111 INT 20 ⇐CS:IP
CS:0113 . . .
Khi thực hiện, nạp toto.com vào bộ nhớ tại địa chỉ CS:0100
Các thanh ghi đoạn CS, ES, DS,SS cùng trỏ tới PSP
Thanh ghi IP có giá trị 100 (CS:IP trỏ đến lệnh đầu tiên)
SP trỏ tới cuối đoạn; Các thanh ghi thông dụng bị xóa (0)
11 / 98


![os-lec-ch04 trang 19](../assets/os-lec-ch04/p0019.webp)


## Trang 20 — Ví dụ1: Thực hiện file toto.com Hello! CS:0000 PSP: Program Dịch ngược Segment Prefix terminated . . .
<a id="p20"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Ví dụ 1: Thực hiện file toto.com
Nội dung file Toto.com (19 bytes)
EB 08 48 65 6C 6C 6F 21 24 90 B4 09 BA 02 01 CD 21 CD 20
Dịch ngược
JMP 010A
DB ’Hello!$’
NOP
MOV AH, 9
MOV DX, 0102
INT 21
INT 20
CS:0000 PSP: Program Hello!
. . . Segment Prefix terminated
CS:0100 JMP 010A
CS:0102 ’Hello!$’
CS:0109 NOP
CS:010A MOV AH, 9
CS:010C MOV DX, 0102
CS:010F INT 21
CS:0111 INT 20
CS:0113 . . .
Khi thực hiện, nạp toto.com vào bộ nhớ tại địa chỉ CS:0100
Các thanh ghi đoạn CS, ES, DS,SS cùng trỏ tới PSP
Thanh ghi IP có giá trị 100 (CS:IP trỏ đến lệnh đầu tiên)
SP trỏ tới cuối đoạn; Các thanh ghi thông dụng bị xóa (0)
11 / 98


![os-lec-ch04 trang 20](../assets/os-lec-ch04/p0020.webp)


## Trang 21 — Ví dụ2: Tạo file thực thi từnhiều modul Toto project file main.c file M1.c #include <stdio.h> int y = 10; extern int x, y;
<a id="p21"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Ví dụ 2: Tạo file thực thi từ nhiều modul
Toto project
file main.c
#include <stdio.h>
extern int x, y;
extern void toto();
int main(int argc, char *argv[]){
toto();
printf("KQ: %d \n",x * y);
return 0;
}
file M1.c
int y = 10;
file M2.c
int x;
extern int y;
void toto(){
x = 10 * y;
}
Ket qua
KQ: 1000
12 / 98


![os-lec-ch04 trang 21](../assets/os-lec-ch04/p0021.webp)


## Trang 22–25 — Ví dụ2: Quá trình xửlý toto project Thư viện Header [y←10]
<a id="p25"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Ví dụ 2: Quá trình xử lý toto project
extern int x,y;
extern void toto();
int main(){
toto()
printf()
}
main.c
int y=10;
M1.c
int x;
extern int y;
toto()
M2.c
Compiler
(tcc -c)
x
y
toto
printf
main.o
[y←10]
M1.o
[x]
y
[toto]
M2.o
Thư viện
[printf]
Link
(tlink)
Header
[y←10]
[x]
[printf]
- -
[toto]
x
y
toto
printf
x
y
toto.exe
13 / 98


![os-lec-ch04 trang 25](../assets/os-lec-ch04/p0025.webp)


## Trang 26 — Ví dụ2: Quá trình xửlý toto project Thư viện Header [y←10]
<a id="p26"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Ví dụ 2: Quá trình xử lý toto project
extern int x,y;
extern void toto();
int main(){
toto()
printf()
}
main.c
int y=10;
M1.c
int x;
extern int y;
toto()
M2.c
Compiler
(tcc -c)
x
y
toto
printf
main.o
[y←10]
M1.o
[x]
y
[toto]
M2.o
Thư viện
[printf]
Link
(tlink)
Header
[y←10]
[x]
[printf]
- -
[toto]
x
y
toto
printf
x
y
toto.exe
C:\>tcc - c -I\Tc\Include main.c m1.c m2.c
C:\>tlink \Tc\Lib\c0s +m1+m2+main, main.exe , , \Tc\Lib\cs.lib
13 / 98


![os-lec-ch04 trang 26](../assets/os-lec-ch04/p0026.webp)


## Trang 27 — Tổng quan Ví dụ
<a id="p27"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.2 Bộ nhớ và chương trình
1 Tổng quan
Ví dụ
Bộ nhớ và chương trình
Liên kết địa chỉ
Các cấu trúc chương trình
14 / 98


![os-lec-ch04 trang 27](../assets/os-lec-ch04/p0027.webp)


## Trang 28–30 — Phân cấp bộnhớ Bộnhớlà tài nguyên quan trọng của hệthống Bộnhớđược đặc trưng bởi kích thước và tốc độtruy nhập
<a id="p30"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.2 Bộ nhớ và chương trình
Phân cấp bộ nhớ
Bộ nhớ là tài nguyên quan trọng của hệ thống
Chương trình phải nằm trong bộ nhớ trong để thực hiện
Bộ nhớ được đặc trưng bởi kích thước và tốc độ truy nhập
Bộ nhớ được phân cấp theo tốc độ truy nhập
Loại bộ nhớ Kích thước Tốc độ
Thanh ghi (Registers) bytes Tốc độ CPU(ηs)
Cache trên VXL Kilo Bytes 10 nano seconds
Cache mức 2 KiloByte-MegaByte 100 nanoseconds
Bộ nhớ chính MegaByte-GigaByte Micro-seconds
Bộ nhớ lưu trữ (Disk) GigaByte-Terabytes Mili-Seconds
Băng từ, đĩa quang Không giới hạn 10 Seconds
15 / 98


![os-lec-ch04 trang 30](../assets/os-lec-ch04/p0030.webp)


## Trang 31 — Bộ nhớ chính 00000 00001
<a id="p31"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.2 Bộ nhớ và chương trình
Bộ nhớ chính
00000
00001
Memory
FFFFE
FFFFF
Dùng lưu trữ dữ liệu và chương trình
Là mảng các ô nhớ kiểu bytes, words
Mỗi ô nhớ có một địa chỉ riêng
Địa chỉ vật lý: địa chỉ x/hiện ở chân VXL
16 / 98


![os-lec-ch04 trang 31](../assets/os-lec-ch04/p0031.webp)


## Trang 32–34 — Chương trình Tồn tại trên thiết bị lưu trữ ngoài Là các file nhị phân thực thi được
<a id="p34"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.2 Bộ nhớ và chương trình
Chương trình
Tồn tại trên thiết bị lưu trữ ngoài
Là các file nhị phân thực thi được
Vùng tham số file
Lệnh máy (mã nhị phân),
Vùng dữ liệu (biến toàn cục),
. . .
Phải được đưa vào bộ nhớ trong và
được đặt trong một tiến trình để
thực hiện (tiến trình thực hiện
chương trình)
Hàng đợi vào (input queue)
Tập các tiến trình ở bộ nhớ ngoài
(thông thường disk)
Đợi để được đưa vào bộ nhớ
trong và thực hiên 17 / 98


![os-lec-ch04 trang 34](../assets/os-lec-ch04/p0034.webp)


## Trang 35–38 — Thực hiện chương trình Nạp chương trình vào bộnhớ Thực thi chương trình
<a id="p38"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.2 Bộ nhớ và chương trình
Thực hiện chương trình
Nạp chương trình vào bộ nhớ
Đọc và phân tích (dịch) file thực thi (VD file *.com, file *.exe)
Xin vùng nhớ để nạp chương trình từ file trên đĩa
Thiết lập các tham số, các thanh ghi tới giá trị thích hợp
Thực thi chương trình
CPU lấy các lệnh trong bộ nhớ tại vị trí được xác định bởi bộ đếm chương trình (Program counter)
Cặp thanh ghi CS:IP với VXL họ Intel (Ví dụ : 80x86)
CPU giải mã lệnh
Có thể lấy thêm toán hạng từ bộ nhớ
Thực hiện lệnh với toán hạng
Nếu cần thiết, lưu kết quả vào bộ nhớ tại một địa chỉ xác định
Thực hiện xong
Giải phóng vùng không gian nhớ dành cho chương trình
Vấn đề
Chương trình có thể được nạp vào vị trí bất kỳ trong bộ nhớ
Khi thực hiện chương trình sinh ra chuỗi địa chỉ bộ nhớ
Truy nhập địa chỉ bộ nhớ như thế nào?
18 / 98


![os-lec-ch04 trang 38](../assets/os-lec-ch04/p0038.webp)


## Trang 39 — Tổng quan Ví dụ
<a id="p39"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.3 Liên kết địa chỉ
1 Tổng quan
Ví dụ
Bộ nhớ và chương trình
Liên kết địa chỉ
Các cấu trúc chương trình
19 / 98


![os-lec-ch04 trang 39](../assets/os-lec-ch04/p0039.webp)


## Trang 40 — Các bước xửlý chương trình ứng dụng Chương trình Các modul đối Thư viện hệ nguồn tượng khác thống được
<a id="p40"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.3 Liên kết địa chỉ
Các bước xử lý chương trình ứng dụng
Bộ nhớ trong
Chương trình
nguồn
Dịch
Modul đối
tượng
Liên
kết
Modul thực
hiện
Nạp
Chương trình
trong bộ nhớ
Các modul đối
tượng khác
Thư viện
hệ thống
Thư viện hệ
thống được
nạp động
Liên kết động
20 / 98


![os-lec-ch04 trang 40](../assets/os-lec-ch04/p0040.webp)


## Trang 41 — Các kiểu địa chỉ Địa chỉbiểu tượng (symbolic) Địa chỉtương đối
<a id="p41"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.3 Liên kết địa chỉ
Các kiểu địa chỉ
Địa chỉ biểu tượng (symbolic)
Là tên của đối tượng trong chương trình nguồn
Ví du: counter, x, y,...
Địa chỉ tương đối
Sinh ra từ địa chỉ biểu tượng trong giai đoạn dịch (compiler)
Là vị trí tương đối của đối tượng kể từ đầu modul
Byte thứ 10 kể từ đầu modul
EB08 ⇒ JMP +08: Nhảy tới vị trí cách vị trí hiện tại 8 ô
Địa chỉ tuyệt đối
Sinh ra từ địa chỉ tương đối trong giai đoạn nạp chương trình thực thi vào bộ nhớ để thực hiện
Với PC: địa chỉ tương đối <Seg :Ofs>→ Seg * 16+Ofs
Là địa chỉ của đối tượng trong bộ nhớ vật lý-địa chỉ vật lý
Ví du: JMP 010A⇒ Nhảy tới ô nhớ có vị trí 010Ah tại cùng đoạn mã lệnh (CS)
Nếu CS=1555h, sẽ đi tới vị trí: 1555h*10h+010Ah =1560Ah
21 / 98


![os-lec-ch04 trang 41](../assets/os-lec-ch04/p0041.webp)


## Trang 42–45 — Xác định địa chỉ Xác định địa chỉ câu lệnh và dữ liệu trong bộ nhớ có thể thực hiện tại các giai đoạn khác nhau khi xử lý chương trình ứng dung Giai đoạn dịch:
<a id="p45"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.3 Liên kết địa chỉ
Xác định địa chỉ
Xác định địa chỉ câu lệnh và dữ liệu trong bộ nhớ có thể thực hiện tại các giai đoạn khác nhau khi xử lý chương trình ứng dung
Giai đoạn dịch:
Sử dụng khi biết chương trình sẽ nằm ở đâu trong bộ nhớ
Khi dịch sẽ sinh ra mã (địa chỉ ) tuyệt đối
Phải dịch lại khi vị trí bắt đầu thay đổi
Thời điểm nạp:
Sử dụng khi không biết c/trình sẽ nằm ở đâu trong bộ nhớ
Các đối tượng được dịch ra sẽ mang địa chỉ tương đối
Xác định địa chỉ được hoãn lại tới khi khi nạp chương trình vào bộ nhớ
Trong khi thực hiện:
S/dụng khi các tiến trình có thể thay đổi vị trí trong khi t/hiện
Xác định địa chỉ được hoãn lại tới khi thực thi chương trình
Thường đòi hỏi trợ giúp từ phần cứng
Được sử dụng trong nhiều hệ điều hành
22 / 98


![os-lec-ch04 trang 45](../assets/os-lec-ch04/p0045.webp)


## Trang 46 — Địa chỉ vật lý-địa chỉ logic
<a id="p46"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.3 Liên kết địa chỉ
Địa chỉ vật lý-địa chỉ logic
Địa chỉ logic (địa chỉ ảo)
Được sinh ra trong tiến trình, (CPU đưa ra)
Được khối quản lý bộ nhớ (MMU) chuyển sang địa chỉ vật lý khi truy nhập tới đối tượng trong chương trình
Địa chỉ vật lý
Địa chỉ của một phần tử (byte/word) của bộ nhớ
Tương ứng với địa chỉ logic được CPU đưa ra
Chương trình làm việc với địa chỉ logic
23 / 98


![os-lec-ch04 trang 46](../assets/os-lec-ch04/p0046.webp)


## Trang 47 — Tổng quan Ví dụ
<a id="p47"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
1 Tổng quan
Ví dụ
Bộ nhớ và chương trình
Liên kết địa chỉ
Các cấu trúc chương trình
24 / 98


![os-lec-ch04 trang 47](../assets/os-lec-ch04/p0047.webp)


## Trang 48 — Các cấu trúc chương trình
<a id="p48"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Các cấu trúc chương trình
1 Cấu trúc tuyến tính
2 Cấu trúc nạp động
3 Cấu trúc liên kết động
4 Cấu truc Overlays
25 / 98


![os-lec-ch04 trang 48](../assets/os-lec-ch04/p0048.webp)


## Trang 49 — Cấu trúc tuyến tính I
<a id="p49"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc tuyến tính I
M0
M1
M2
M3
Biên tập M0 M1 M2 M3
Sau khi biên tập, các modul được tập hợp thành một chương trình hoàn thiện
Chứa đầy đủ các thông tin để có thể thực hiện được
Các biến trỏ ngoài đã thay bằng giá trị cụ thể
Để thực hiện, chỉ cần định vị một lần trong bộ nhớ
26 / 98


![os-lec-ch04 trang 49](../assets/os-lec-ch04/p0049.webp)


## Trang 50 — Cấu trúc tuyến tính II Ưu điểm
<a id="p50"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc tuyến tính II
Ưu điểm
Đơn giản, dễ tổ chức biên tập và định vị chương trình
Thời gian thực hiện nhanh
Tính lưu động cao
Nhược điểm
Lãng phí nhớ
Không phải toàn bộ chương trình đều cần thiết cho thực hiện chương trình
Không thực hiện được chương trình có kích thước lớn hơn kích thước bộ nhớ vật lý
27 / 98


![os-lec-ch04 trang 50](../assets/os-lec-ch04/p0050.webp)


## Trang 51 — Cấu trúc nạp động Hệđiều hành
<a id="p51"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc nạp động
M0
M1
M2
M3
Hệ điều hành
Mỗi modul được biên tập riêng
28 / 98


![os-lec-ch04 trang 51](../assets/os-lec-ch04/p0051.webp)


## Trang 52–54 — Cấu trúc nạp động Hệđiều hành
<a id="p54"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc nạp động
M0
M1
M2
M3
Hệ điều hành
M0
M1
M2
Mỗi modul được biên tập riêng
Khi thực hiện, hệ thống sẽ định vị modul gốc
Cần tới modul nào se xin bộ nhớ và giải nạp modul vào
28 / 98


![os-lec-ch04 trang 54](../assets/os-lec-ch04/p0054.webp)


## Trang 55 — Cấu trúc nạp động Hệđiều hành
<a id="p55"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc nạp động
M0
M1
M2
M3
Hệ điều hành
M0
M1
M2
Mỗi modul được biên tập riêng
Khi thực hiện, hệ thống sẽ định vị modul gốc
Cần tới modul nào se xin bộ nhớ và giải nạp modul vào
Khi sử dụng xong một modul, hoặc khi thiếu vùng nhớ sẽ đưa nhưng modul không cần thiết ra ngoài
28 / 98


![os-lec-ch04 trang 55](../assets/os-lec-ch04/p0055.webp)


## Trang 56 — Cấu trúc nạp động Hệđiều hành
<a id="p56"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc nạp động
M0
M1
M2
M3
Hệ điều hành
M0
M3
Mỗi modul được biên tập riêng
Khi thực hiện, hệ thống sẽ định vị modul gốc
Cần tới modul nào se xin bộ nhớ và giải nạp modul vào
Khi sử dụng xong một modul, hoặc khi thiếu vùng nhớ sẽ đưa nhưng modul không cần thiết ra ngoài
28 / 98


![os-lec-ch04 trang 56](../assets/os-lec-ch04/p0056.webp)


## Trang 57 — Cấu trúc nạp động (tiếp) Có thể sử dụng vùng nhớ nhiều hơn phần dành cho chương trình
<a id="p57"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc nạp động (tiếp)
Có thể sử dụng vùng nhớ nhiều hơn phần dành cho chương trình
Hiệu quả sử dụng bộ nhớ cao nếu quản lý tốt
Sai lầm sẽ dẫn tới lãng phí bộ nhớ và tăng thời gian thực hiện
Tốc độ thực hiện chậm
Yêu cầu người sử dụng phải nạp và xóa các modul
Người dùng phải nắm rõ hệ thống
Giảm tính lưu động
29 / 98


![os-lec-ch04 trang 57](../assets/os-lec-ch04/p0057.webp)


## Trang 58–60 — Cấu trúc liên kết động (DLL:Dynamic-link library) Các liên kết sẽ hoãn lại cho tới khi thực hiện chương trình
<a id="p60"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc liên kết động (DLL:Dynamic-link library)
Các liên kết sẽ hoãn lại cho tới khi
thực hiện chương trình
Một phần của đoạn mã (stub) được
sử dụng để tìm kiếm thủ tục tương
ứng trong thư viện trong bộ nhớ
Khi tìm thấy, stub sẽ được thay thế
với địa chỉ của thủ tục và thực hiện
thủ tục
Hữu ích cho xây dựng thư viện
M
toto()
toto()
Hệ điều hành
M
toto
30 / 98


![os-lec-ch04 trang 60](../assets/os-lec-ch04/p0060.webp)


## Trang 61–65 — Cấu truc Overlays Modul được chia thành các mức
<a id="p65"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu truc Overlays
Modul được chia thành các mức
Mức 0 chứa modul gốc, nạp và định vị chương trình
Mức 1 chứa các Modul được gọi từ những modul ở mức 0 và không đồng thời tồn tại
. . .
Bộ nhớ cũng được chia thành mức ứng với mức chương trình
Kích thước bằng kích thước của modul lớn nhất cùng mức
Để có cấu trúc Overlay, cần cung cấp thêm các thông tin
Chương trình bao nhiêu mức, mỗi mức gồm những modul nào
Thông tin cung cấp lưu trong file (sơ đồ overlay)
Modul mức 0 được biên tập thành file thực thi riêng
Khi thực hiện chương trình
Nạp modul mức 0 như chương trình tuyến tính
Cần tới modul khác, sẽ nạp modul vào mức bộ nhớ tương ứng
Nếu có modul đồng mức tồn tại, đưa ra bên ngoài
31 / 98


![os-lec-ch04 trang 65](../assets/os-lec-ch04/p0065.webp)


## Trang 66–67 — Cấu trúc Overlays: Ví dụ 80K
<a id="p67"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays: Ví dụ
Bộ nhớ trong
80K
80K
120K
M0
32 / 98


![os-lec-ch04 trang 67](../assets/os-lec-ch04/p0067.webp)


## Trang 68 — Cấu trúc Overlays: Ví dụ 80K
<a id="p68"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays: Ví dụ
Bộ nhớ trong
80K
80K
120K
M0
M1
32 / 98


![os-lec-ch04 trang 68](../assets/os-lec-ch04/p0068.webp)


## Trang 69 — Cấu trúc Overlays: Ví dụ 80K
<a id="p69"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays: Ví dụ
Bộ nhớ trong
80K
80K
120K
M0
M1
M11
32 / 98


![os-lec-ch04 trang 69](../assets/os-lec-ch04/p0069.webp)


## Trang 70 — Cấu trúc Overlays: Ví dụ 80K
<a id="p70"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays: Ví dụ
Bộ nhớ trong
80K
80K
120K
M0
M1
M11
M11
32 / 98


![os-lec-ch04 trang 70](../assets/os-lec-ch04/p0070.webp)


## Trang 71 — Cấu trúc Overlays: Ví dụ 80K
<a id="p71"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays: Ví dụ
Bộ nhớ trong
80K
80K
120K
M0
M1
M12
32 / 98


![os-lec-ch04 trang 71](../assets/os-lec-ch04/p0071.webp)


## Trang 72 — Cấu trúc Overlays: Ví dụ 80K
<a id="p72"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays: Ví dụ
Bộ nhớ trong
80K
80K
120K
M0
M1
M12
M1
32 / 98


![os-lec-ch04 trang 72](../assets/os-lec-ch04/p0072.webp)


## Trang 73 — Cấu trúc Overlays: Ví dụ 80K
<a id="p73"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays: Ví dụ
Bộ nhớ trong
80K
80K
120K
M0
M1
M12
M2
32 / 98


![os-lec-ch04 trang 73](../assets/os-lec-ch04/p0073.webp)


## Trang 74–78 — Cấu trúc Overlays: Nhận xét Cho phép dùng chương trình có kích thước lớn hơn kích thước hệ điều hành danh cho Yêu cầu người sử dụng cung cấp các thông tin phụ
<a id="p78"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays: Nhận xét
Cho phép dùng chương trình có kích thước lớn hơn kích thước hệ điều hành danh cho
Yêu cầu người sử dụng cung cấp các thông tin phụ
Hiệu quả sử dụng phụ thuộc vào các thông tin được cung cấp
Hiệu quả sử dụng bộ nhớ phụ thuộc cách tổ chức các modul trong chương trình
Nếu tồn tại một modul có kích thước lớn hơn các modul khác cùng mức rất nhiều ⇒Hiệu quả giảm rõ rệt
Quá trình nạp các modul là động, nhưng chương trình có tính chất tĩnh ⇒Không thay đổi trong các lần thực hiện
Cung cấp thêm bộ nhớ tự do, hiệu quả vẫn không đổi
33 / 98


![os-lec-ch04 trang 78](../assets/os-lec-ch04/p0078.webp)


## Trang 79 — Kết luận
<a id="p79"></a>

Chương 4: Quản lý bộ nhớ
1. Tổng quan
Kết luận
34 / 98


![os-lec-ch04 trang 79](../assets/os-lec-ch04/p0079.webp)


## Trang 80 — Nội dung chính Tổng quan
<a id="p80"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
Nội dung chính
1 Tổng quan
2 Các chiến lược quản lý bộ nhớ
3 Bộ nhớ ảo
4 Quản lý bộ nhớ trong VXL họ Intel
35 / 98


![os-lec-ch04 trang 80](../assets/os-lec-ch04/p0080.webp)


## Trang 81 — Các chiến lược quản lý bộnhớ Chiến lược phân chương cốđịnh
<a id="p81"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.1 Chiến lược phân chương cố định
2 Các chiến lược quản lý bộ nhớ
Chiến lược phân chương cố định
Chiến lược phân chương động
Chiến lược phân đoạn
Chiến lược phân trang
Chiến lược kết hợp phân đoạn-phân trang
36 / 98


![os-lec-ch04 trang 81](../assets/os-lec-ch04/p0081.webp)


## Trang 82 — Đơn chương trình
<a id="p82"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.1 Chiến lược phân chương cố định
Đơn chương trình
Hệ điều hành và chương trình ứng dụng sử dụng chung RAM
1 Hệ điều hành ở vùng nhớ thấp
2 Hệ điều hành ở trong ROM, vùng nhớ trên
3 Phần ROM phía trên chứa các trình điều khiển, phần RAM phía dưới chứa hệ điều hành
MS-DOS, (IBM-PC, phàn ROM là BIOS)
Khi nhận lện, nạp chương trình vào bộ nhớ và thực thi 37 / 98


![os-lec-ch04 trang 82](../assets/os-lec-ch04/p0082.webp)


## Trang 83–84 — Nguyên tắc Bộ nhớ được chia thành n phần
<a id="p84"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.1 Chiến lược phân chương cố định
Nguyên tắc
Bộ nhớ được chia thành n phần
Mỗi phần gọi là một chương (partition)
Chương không nhất thiết có kích thước bằng nhau
Chương được sử dụng như một vùng nhớ độc lập
Tại một thời điểm chỉ cho phép một chương trình tồn tại
Các chương trình nằm trong vùng nhớ cho tới khi kết thúc
Ví dụ: Xét hệ thống:
0
Hệ điều hành
150
Chương 1
300
Chương 2
500
Chương 3
600
Process Size time
P1 120 20
P2 80 15
P3 70 5
P4 50 5
P5 140 12
Hàng đợi
38 / 98


![os-lec-ch04 trang 84](../assets/os-lec-ch04/p0084.webp)


## Trang 85 — Vấn đề
<a id="p85"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.1 Chiến lược phân chương cố định
Vấn đề
Có một hàng đợi chung cho các chương
1 Chương trình nhỏ nạp vào chương có kích thước lớn
Mỗi chương một hàng đợi riêng
1 Một số chương rỗng, các chương khác đầy
39 / 98


![os-lec-ch04 trang 85](../assets/os-lec-ch04/p0085.webp)


## Trang 86–91 — Nhận xét Đơn giản, dễtổchức bảo vệ Giảm thời gian tìm kiếm Phải sao các modul điều khiển ra làm nhiều bản và lưu ở
<a id="p91"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.1 Chiến lược phân chương cố định
Nhận xét
Đơn giản, dễ tổ chức bảo vệ
Chương trình và vùng nhớ có một khóa bảo vệ
So sánh 2 khóa với nhau khi nạp chương trình
Giảm thời gian tìm kiếm
Phải sao các modul điều khiển ra làm nhiều bản và lưu ở nhiều nơi
Hệ số song song không thể vượt quá n
Bị phân đoạn bộ nhớ
Kích thước chương trình lớn hơn kích thước chương lớn nhất
Tổng bộ nhớ tự do còn lớn, nhưng không dùng để nạp các chương trình khác
⇒Sửa lại cấu trúc chương, kết hợp một số chương kề nhau
Áp dụng
Thường dùng cho quản lý các đĩa dung lượng lớn
Hệ điều hành OS/360 của IBM (OSMFT)
Multiprogramming with a Fixxed number of Task
40 / 98


![os-lec-ch04 trang 91](../assets/os-lec-ch04/p0091.webp)


## Trang 92 — Các chiến lược quản lý bộnhớ Chiến lược phân chương cốđịnh
<a id="p92"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
2 Các chiến lược quản lý bộ nhớ
Chiến lược phân chương cố định
Chiến lược phân chương động
Chiến lược phân đoạn
Chiến lược phân trang
Chiến lược kết hợp phân đoạn-phân trang
41 / 98


![os-lec-ch04 trang 92](../assets/os-lec-ch04/p0092.webp)


## Trang 93–96 — Nguyên tắc Chỉcó một danh sách quản lý bộnhớtựdo Thời điểm ban đầu toàn bộbộnhớlà tựdo với các tiến trình ⇒vùng trống lớn nhất (hole) Sau một thời gian, hệthống
<a id="p96"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Nguyên tắc
Chỉ có một danh sách quản lý bộ nhớ tự do
Thời điểm ban đầu toàn bộ bộ nhớ là tự do với các tiến trình
⇒ vùng trống lớn nhất (hole)
Sau một thời gian, hệ thống tồn tại tập các vùng trống
Khi một tiến trình yêu cầu bộ nhớ
Tìm trong DS vùng trống một phần tử đủ lớn cho yêu cầu
Nếu tìm thấy
Vùng trống được chia thành 2 phần
Một phần cung cấp theo yêu cầu
Một phần trả lại danh sách vùng trống tự do
Nếu không tìm thấy
Phải chờ tới khi có được một vùng trống thỏa mãn
Cho phép tiến trình khác trong hàng đợi thực hiện (nếu độ ưu tiên đảm bảo)
Khi một tiến trình kết thúc
Vùng nhớ chiếm được trả về DS quản lý vùng trống tự do
Kết hợp với các vùng trống khác liên kề nếu cần thiết
42 / 98


![os-lec-ch04 trang 96](../assets/os-lec-ch04/p0096.webp)


## Trang 97 — Ví dụ 400 400 Process Size time
<a id="p97"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Ví dụ
0
Hệ điều hành
400
Vùng trống tự do
2560
Process Size time
P1 600 10
P2 1000 5
P3 300 20
P4 700 8
P5 500 15
File đợi
0
Hệ điều hành
400
?
2560
43 / 98


![os-lec-ch04 trang 97](../assets/os-lec-ch04/p0097.webp)


## Trang 98 — Chiến lược lựa chọn vùng trống tự do Có nhiều chiến lược lựa chọn vùng trống cho yêu cầu
<a id="p98"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Chiến lược lựa chọn vùng trống tự do
Có nhiều chiến lược lựa chọn vùng trống cho yêu cầu
First Fit : Vùng trống đầu tiên thỏa mãn
Best Fit : Vùng trống vừa vặn nhất
Worst Fit : Vùng trống kích thước lớn nhất
44 / 98


![os-lec-ch04 trang 98](../assets/os-lec-ch04/p0098.webp)


## Trang 99–101 — Nguyên tắc: Chia đôi liên tiếp vùng trống tự do cho tới khi thu được vùng trống nhỏ nhất thỏa mãn
<a id="p101"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation: Cung cấp nhớ
Nguyên tắc: Chia đôi liên tiếp vùng trống tự do cho tới khi thu được vùng trống nhỏ nhất thỏa mãn
Cung cấp cho yêu cầu n bytes
Chia vùng trống tìm được thành 2 khối
bằng nhau (gọi là buddies)
Tiếp tục chia vùng trống phía trên thành
2 phần cho tới khi đạt vùng trống nhỏ
nhất kích thước lớn hơn n
Ví dụ
Vùng trống 16K Bytes
Tiến trình P1 yêu cầu 735 Bytes
16K
45 / 98


![os-lec-ch04 trang 101](../assets/os-lec-ch04/p0101.webp)


## Trang 102–105 — Nguyên tắc: Chia đôi liên tiếp vùng trống tự do cho tới khi thu được vùng trống nhỏ nhất thỏa mãn
<a id="p105"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation: Cung cấp nhớ
Nguyên tắc: Chia đôi liên tiếp vùng trống tự do cho tới khi thu được vùng trống nhỏ nhất thỏa mãn
Cung cấp cho yêu cầu n bytes
Chia vùng trống tìm được thành 2 khối
bằng nhau (gọi là buddies)
Tiếp tục chia vùng trống phía trên thành
2 phần cho tới khi đạt vùng trống nhỏ
nhất kích thước lớn hơn n
Ví dụ
Vùng trống 16K Bytes
Tiến trình P1 yêu cầu 735 Bytes
8K bytes
4K bytes
2K bytes
1K bytes
1K bytes
45 / 98


![os-lec-ch04 trang 105](../assets/os-lec-ch04/p0105.webp)


## Trang 106 — Nguyên tắc: Chia đôi liên tiếp vùng trống tự do cho tới khi thu được vùng trống nhỏ nhất thỏa mãn
<a id="p106"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation: Cung cấp nhớ
Nguyên tắc: Chia đôi liên tiếp vùng trống tự do cho tới khi thu được vùng trống nhỏ nhất thỏa mãn
Cung cấp cho yêu cầu n bytes
Chia vùng trống tìm được thành 2 khối
bằng nhau (gọi là buddies)
Tiếp tục chia vùng trống phía trên thành
2 phần cho tới khi đạt vùng trống nhỏ
nhất kích thước lớn hơn n
Ví dụ
Vùng trống 16K Bytes
Tiến trình P1 yêu cầu 735 Bytes
8K bytes
4K bytes
2K bytes
1K bytes
1K bytes
1K bytes
45 / 98


![os-lec-ch04 trang 106](../assets/os-lec-ch04/p0106.webp)


## Trang 107–108 — Buddy Allocation: Cung cấp nhớnhanh Hệthống duy trì các danh sách vùng trống kích thước 1, 2, . . . , 2^n bytes Với yêu cầu K, tìm phần tửnhỏnhất kích thước lớn 
<a id="p108"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation: Cung cấp nhớ nhanh
Hệ thống duy trì các danh sách vùng
trống kích thước 1, 2, . . . , 2n bytes
Với yêu cầu K, tìm phần tử nhỏ nhất
kích thước lớn hơn K
Nếu phần tử nhỏ nhất lớn hơn 2K, chia
liên tiếp tới khi được vùng nhỏ nhất kích thước lớn hơn K
Nhận xét: Với bộ nhớ kích thước N, cần
duyệt log2N danh sách ⇒ Nhanh
Ví dụ bộ nhớ 16K bytes
16K
46 / 98


![os-lec-ch04 trang 108](../assets/os-lec-ch04/p0108.webp)


## Trang 109–110 — Buddy Allocation: Cung cấp nhớnhanh Hệthống duy trì các danh sách vùng trống kích thước 1, 2, . . . , 2^n bytes Với yêu cầu K, tìm phần tửnhỏnhất 2K bytes kích t
<a id="p110"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation: Cung cấp nhớ nhanh
Hệ thống duy trì các danh sách vùng
trống kích thước 1, 2, . . . , 2n bytes
Với yêu cầu K, tìm phần tử nhỏ nhất
kích thước lớn hơn K
Nếu phần tử nhỏ nhất lớn hơn 2K, chia
liên tiếp tới khi được vùng nhỏ nhất kích thước lớn hơn K
Nhận xét: Với bộ nhớ kích thước N, cần
duyệt log2N danh sách ⇒ Nhanh
Ví dụ bộ nhớ 16K bytes
Tiến trình P1 yêu cầu 735 bytes
Tiến trình P1 yêu cầu 1205 bytes
8K bytes
4K bytes
2K bytes
1K bytes
1K bytes
46 / 98


![os-lec-ch04 trang 110](../assets/os-lec-ch04/p0110.webp)


## Trang 111–112 — Buddy Allocation: Cung cấp nhớnhanh Hệthống duy trì các danh sách vùng trống kích thước 1, 2, . . . , 2^n bytes Với yêu cầu K, tìm phần tửnhỏnhất 2K bytes kích t
<a id="p112"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation: Cung cấp nhớ nhanh
Hệ thống duy trì các danh sách vùng
trống kích thước 1, 2, . . . , 2n bytes
Với yêu cầu K, tìm phần tử nhỏ nhất
kích thước lớn hơn K
Nếu phần tử nhỏ nhất lớn hơn 2K, chia
liên tiếp tới khi được vùng nhỏ nhất kích thước lớn hơn K
Nhận xét: Với bộ nhớ kích thước N, cần
duyệt log2N danh sách ⇒ Nhanh
Ví dụ bộ nhớ 16K bytes
Tiến trình P1 yêu cầu 735 bytes
Tiến trình P1 yêu cầu 1205 bytes
Tiến trình P1 yêu cầu 2010 bytes
8K bytes
4K bytes
2K bytes
1K bytes
1K bytes
2K bytes
46 / 98


![os-lec-ch04 trang 112](../assets/os-lec-ch04/p0112.webp)


## Trang 113 — Buddy Allocation: Cung cấp nhớnhanh Hệthống duy trì các danh sách vùng trống kích thước 1, 2, . . . , 2^n bytes Với yêu cầu K, tìm phần tửnhỏnhất 2K bytes kích t
<a id="p113"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation: Cung cấp nhớ nhanh
Hệ thống duy trì các danh sách vùng
trống kích thước 1, 2, . . . , 2n bytes
Với yêu cầu K, tìm phần tử nhỏ nhất
kích thước lớn hơn K
Nếu phần tử nhỏ nhất lớn hơn 2K, chia
liên tiếp tới khi được vùng nhỏ nhất kích thước lớn hơn K
Nhận xét: Với bộ nhớ kích thước N, cần
duyệt log2N danh sách ⇒ Nhanh
Ví dụ bộ nhớ 16K bytes
Tiến trình P1 yêu cầu 735 bytes
Tiến trình P1 yêu cầu 1205 bytes
Tiến trình P1 yêu cầu 2010 bytes
8K bytes
4K bytes
2K bytes
1K bytes
1K bytes
2K bytes
2K bytes
2K bytes
46 / 98


![os-lec-ch04 trang 113](../assets/os-lec-ch04/p0113.webp)


## Trang 114–115 — Buddy Allocation : Thu hồi vùng nhớ Có thểkết hợp 2 vùng kềnhau có cùng kích 1K bytes thước 1K bytes Tiếp tục kết hợp liên tiếp cho tới khi tạo ra 2K bytes
<a id="p115"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ
Có thể kết hợp 2 vùng kề nhau có cùng kích thước
Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
1K bytes
1K bytes
2K bytes
2K bytes
2K bytes
8K bytes
47 / 98


![os-lec-ch04 trang 115](../assets/os-lec-ch04/p0115.webp)


## Trang 116 — Buddy Allocation : Thu hồi vùng nhớ Có thểkết hợp 2 vùng kềnhau có cùng kích 1K bytes thước 1K bytes Tiếp tục kết hợp liên tiếp cho tới khi tạo ra 2K bytes
<a id="p116"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ
Có thể kết hợp 2 vùng kề nhau có cùng kích thước
Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
P1 kết thúc, giải phóng vùng nhớ thứ nhất
1K bytes
1K bytes
2K bytes
2K bytes
2K bytes
8K bytes
47 / 98


![os-lec-ch04 trang 116](../assets/os-lec-ch04/p0116.webp)


## Trang 117 — Buddy Allocation : Thu hồi vùng nhớ Có thểkết hợp 2 vùng kềnhau có cùng kích thước 2K bytes Tiếp tục kết hợp liên tiếp cho tới khi tạo ra 2K bytes
<a id="p117"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ
Có thể kết hợp 2 vùng kề nhau có cùng kích thước
Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
P1 kết thúc, giải phóng vùng nhớ thứ nhất
Kết hợp 2 vùng 1K thành vùng 2K
2K bytes
2K bytes
2K bytes
2K bytes
8K bytes
47 / 98


![os-lec-ch04 trang 117](../assets/os-lec-ch04/p0117.webp)


## Trang 118 — Buddy Allocation : Thu hồi vùng nhớ Có thểkết hợp 2 vùng kềnhau có cùng kích thước 2K bytes Tiếp tục kết hợp liên tiếp cho tới khi tạo ra 2K bytes
<a id="p118"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ
Có thể kết hợp 2 vùng kề nhau có cùng kích thước
Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
P1 kết thúc, giải phóng vùng nhớ thứ nhất
Kết hợp 2 vùng 1K thành vùng 2K
P2 kết thúc, giải phóng vùng nhớ thứ hai
2K bytes
2K bytes
2K bytes
2K bytes
8K bytes
47 / 98


![os-lec-ch04 trang 118](../assets/os-lec-ch04/p0118.webp)


## Trang 119 — Buddy Allocation : Thu hồi vùng nhớ Có thểkết hợp 2 vùng kềnhau có cùng kích thước 4K bytes Tiếp tục kết hợp liên tiếp cho tới khi tạo ra
<a id="p119"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ
Có thể kết hợp 2 vùng kề nhau có cùng kích thước
Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
P1 kết thúc, giải phóng vùng nhớ thứ nhất
Kết hợp 2 vùng 1K thành vùng 2K
P2 kết thúc, giải phóng vùng nhớ thứ hai
Kết hợp 2 vùng 2K thành vùng 4K
4K bytes
2K bytes
2K bytes
8K bytes
47 / 98


![os-lec-ch04 trang 119](../assets/os-lec-ch04/p0119.webp)


## Trang 120 — Buddy Allocation : Thu hồi vùng nhớ Có thểkết hợp 2 vùng kềnhau có cùng kích thước 4K bytes Tiếp tục kết hợp liên tiếp cho tới khi tạo ra
<a id="p120"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ
Có thể kết hợp 2 vùng kề nhau có cùng kích thước
Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
P1 kết thúc, giải phóng vùng nhớ thứ nhất
Kết hợp 2 vùng 1K thành vùng 2K
P2 kết thúc, giải phóng vùng nhớ thứ hai
Kết hợp 2 vùng 2K thành vùng 4K
P1 kết thúc, giải phóng vùng nhớ thứ ba
4K bytes
2K bytes
2K bytes
8K bytes
47 / 98


![os-lec-ch04 trang 120](../assets/os-lec-ch04/p0120.webp)


## Trang 121 — Buddy Allocation : Thu hồi vùng nhớ Có thểkết hợp 2 vùng kềnhau có cùng kích thước 4K bytes Tiếp tục kết hợp liên tiếp cho tới khi tạo ra
<a id="p121"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ
Có thể kết hợp 2 vùng kề nhau có cùng kích thước
Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
P1 kết thúc, giải phóng vùng nhớ thứ nhất
Kết hợp 2 vùng 1K thành vùng 2K
P2 kết thúc, giải phóng vùng nhớ thứ hai
Kết hợp 2 vùng 2K thành vùng 4K
P1 kết thúc, giải phóng vùng nhớ thứ ba
Kết hợp 2 vùng 2K thành vùng 4K
4K bytes
4K bytes
8K bytes
47 / 98


![os-lec-ch04 trang 121](../assets/os-lec-ch04/p0121.webp)


## Trang 122 — Buddy Allocation : Thu hồi vùng nhớ Có thểkết hợp 2 vùng kềnhau có cùng kích thước Tiếp tục kết hợp liên tiếp cho tới khi tạo ra
<a id="p122"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ
Có thể kết hợp 2 vùng kề nhau có cùng kích thước
Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
P1 kết thúc, giải phóng vùng nhớ thứ nhất
Kết hợp 2 vùng 1K thành vùng 2K
P2 kết thúc, giải phóng vùng nhớ thứ hai
Kết hợp 2 vùng 2K thành vùng 4K
P1 kết thúc, giải phóng vùng nhớ thứ ba
Kết hợp 2 vùng 2K thành vùng 4K
Kết hợp 2 vùng 4K thành vùng 8K
8K bytes
8K bytes
47 / 98


![os-lec-ch04 trang 122](../assets/os-lec-ch04/p0122.webp)


## Trang 123 — Buddy Allocation : Thu hồi vùng nhớ Có thểkết hợp 2 vùng kềnhau có cùng kích thước Tiếp tục kết hợp liên tiếp cho tới khi tạo ra
<a id="p123"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ
Có thể kết hợp 2 vùng kề nhau có cùng kích thước
Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
P1 kết thúc, giải phóng vùng nhớ thứ nhất
Kết hợp 2 vùng 1K thành vùng 2K
P2 kết thúc, giải phóng vùng nhớ thứ hai
Kết hợp 2 vùng 2K thành vùng 4K
P1 kết thúc, giải phóng vùng nhớ thứ ba
Kết hợp 2 vùng 2K thành vùng 4K
Kết hợp 2 vùng 4K thành vùng 8K
Kết hợp 2 vùng 8K thành vùng 16K
16K
47 / 98


![os-lec-ch04 trang 123](../assets/os-lec-ch04/p0123.webp)


## Trang 124–126 — Vấn đềbốtrí lại bộnhớ Sau một thời gian hoạt động, các vùng trống nằm rải rác khắp nơi gây ra hiện tượng thiếu bộnhớ. ⇒Cần phải bốtrí lại bộnhớ Dịch chuyển các 
<a id="p126"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Vấn đề bố trí lại bộ nhớ
Sau một thời gian hoạt động, các vùng trống nằm rải rác khắp nơi gây ra hiện tượng thiếu bộ nhớ. ⇒Cần phải bố trí lại bộ nhớ
Dịch chuyển các tiến trình
Vấn đề không đơn giản vì các đối tượng bên trong khi chuyển sang vị trí mới sẽ mang địa chỉ khác đi
Sử dụng thanh ghi dịch chuyển (relocation register) chứa giá trị bằng độ dịch chuyển của tiến trình
Vấn đề lựa chọn phương pháp để chi phí nhỏ nhất
Dịch chuyển tất cả về một phía ⇒ vùng trống lớn nhất
Dịch chuyển để tạo ra ngay lập tức một vùng trống vừa vặn
Phương pháp tráo đổi (swapping)
Lựa chọn thời điểm dừng tiến trình đang thực hiện
Đưa tiến trình và trạng thái tương ứng ra bên ngoài
Giải phóng vùng nhớ để kết hợp với các phần tử liền kề
Tái định vị vào vị trí cũ và khôi phục trạng thái cũ
Dùng thanh ghi dịch chuyển nếu đưa vào vị trí khác
48 / 98


![os-lec-ch04 trang 126](../assets/os-lec-ch04/p0126.webp)


## Trang 127–132 — Nhận xét Không phải sao lưu modul điều khiển ra nhiều nơi Tăng/giảm hệsốsong song tùy theo sốlượng và kích thước chương trình Không thực hiện được chương trình 
<a id="p132"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Nhận xét
Không phải sao lưu modul điều khiển ra nhiều nơi
Tăng/giảm hệ số song song tùy theo số lượng và kích thước chương trình
Không thực hiện được chương trình có kích thước lớn hơn kích thước bộ nhớ vật lý
Gây ra hiện tượng rác
Bộ nhớ không được sử dụng, nhưng cũng không nằm trong DS quản lý bộ nhớ tự do
Do lỗi hệ điều hành
Do phần mềm phá hoại
Gây ra hiện tượng phân đoạn ngoài
Vùng nhớ tự do được quản lý đầy đủ, nhưng nằm rải rác nên không sử dụng được
Gây ra hiện tượng phân đoạn trong
Vùng nhớ dành cho chương trình nhưng không được chương trình sử dụng tới
49 / 98


![os-lec-ch04 trang 132](../assets/os-lec-ch04/p0132.webp)


## Trang 133 — Các chiến lược quản lý bộnhớ Chiến lược phân chương cốđịnh
<a id="p133"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
2 Các chiến lược quản lý bộ nhớ
Chiến lược phân chương cố định
Chiến lược phân chương động
Chiến lược phân đoạn
Chiến lược phân trang
Chiến lược kết hợp phân đoạn-phân trang
50 / 98


![os-lec-ch04 trang 133](../assets/os-lec-ch04/p0133.webp)


## Trang 134–137 — Chương trình Chương trình thường gồm các modul Các modul, đối tượng trong c/trình được xác định bằng tên
<a id="p137"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Chương trình
Chương trình thường gồm các modul
Một chương trình chính (main program)
Tập các chương trình con
Các biến, các cấu trúc dữ liệu,. . .
Các modul, đối tượng trong c/trình được xác định bằng tên
Hàm sqrt(), thủ tục printf() . . .
x, y, counter, Buffer. . .
Các p/tử trong modul được x/định theo độ lệch với vị trí đầu
Câu lệnh thư 10 của hàm sqrt(). . .
Phần tử thứ 2 của mảng Buffer. . .
Chương trình được tổ chức như thế nào trong bộ nhớ?
Stack nằm trên hay Data nằm trên trong bộ nhớ?
Địa chỉ vật lý các đối tượng . . .?
⇒Không quan tâm
51 / 98


![os-lec-ch04 trang 137](../assets/os-lec-ch04/p0137.webp)


## Trang 138–139 — Quan điểm người dùng Khi đưa c/trình vào bộnhớđểthực hiện C/trình gồm nhiều đoạn khác nhau
<a id="p139"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Quan điểm người dùng
subroutines array
main program
data
stack
Không gian
địa chỉ logic
Khi đưa c/trình vào bộ nhớ để thực hiện
C/trình gồm nhiều đoạn khác nhau
Mỗi đoạn là một khối logic, ứng với một modul
Mã lệnh: main(), thủ tục, hàm. . .
Dữ liệu: Đối tượng toàn cục, cục bộ
Các đoạn khác: stack, mảng. . .
Mỗi đoạn chiếm một vùng liên tục
Có vị trí bắt đầu và kích thước
Có thể nằm tại bất cứ đâu trong bộ nhớ
52 / 98


![os-lec-ch04 trang 139](../assets/os-lec-ch04/p0139.webp)


## Trang 140 — Quan điểm người dùng Khi đưa c/trình vào bộnhớđểthực hiện C/trình gồm nhiều đoạn khác nhau
<a id="p140"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Quan điểm người dùng
subroutines array
main program
data
stack
Không gian
địa chỉ logic
Lệnh thứ 5
P/tử thứ 11
Phần tử đầu
Khi đưa c/trình vào bộ nhớ để thực hiện
C/trình gồm nhiều đoạn khác nhau
Mỗi đoạn là một khối logic, ứng với một modul
Mã lệnh: main(), thủ tục, hàm. . .
Dữ liệu: Đối tượng toàn cục, cục bộ
Các đoạn khác: stack, mảng. . .
Mỗi đoạn chiếm một vùng liên tục
Có vị trí bắt đầu và kích thước
Có thể nằm tại bất cứ đâu trong bộ nhớ
Đối tượng trong đoạn được xác định bởi
vị trí tương đối so với đầu đoạn
Lệnh thứ 5 của chương trình chính
Phần tử đầu tiên của stack. . .
Vị trí các đối tượng trong bộ nhớ?
52 / 98


![os-lec-ch04 trang 140](../assets/os-lec-ch04/p0140.webp)


## Trang 141 — Ví dụ HĐH
<a id="p141"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Ví dụ
subroutine
Đoạn 2
array
Đoạn 3
main program
Đoạn 0
data
Đoạn 4
stack
Đoạn 1
Không gian
địa chỉ logic
HĐH
Bộ nhớ
53 / 98


![os-lec-ch04 trang 141](../assets/os-lec-ch04/p0141.webp)


## Trang 142 — Ví dụ HĐH 1400
<a id="p142"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Ví dụ
subroutine
Đoạn 2
array
Đoạn 3
main program
Đoạn 0
data
Đoạn 4
stack
Đoạn 1
Không gian
địa chỉ logic
HĐH
Bộ nhớ
Đoạn 0
Đoạn 3
1400
4300
53 / 98


![os-lec-ch04 trang 142](../assets/os-lec-ch04/p0142.webp)


## Trang 143 — Ví dụ HĐH 1400
<a id="p143"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Ví dụ
subroutine
Đoạn 2
array
Đoạn 3
main program
Đoạn 0
data
Đoạn 4
stack
Đoạn 1
Không gian
địa chỉ logic
HĐH
Bộ nhớ
Đoạn 0
Đoạn 3
1400
4300
Lệnh thứ 5
P/tử thứ 11
53 / 98


![os-lec-ch04 trang 143](../assets/os-lec-ch04/p0143.webp)


## Trang 144 — Ví dụ HĐH 1400
<a id="p144"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Ví dụ
subroutine
Đoạn 2
array
Đoạn 3
main program
Đoạn 0
data
Đoạn 4
stack
Đoạn 1
Không gian
địa chỉ logic
HĐH
Bộ nhớ
Đoạn 0
Đoạn 3
1400
4300
Lệnh thứ 5
P/tử thứ 11
Lệnh thứ 5 1420
5x4
P/tử thứ 11
11x2
4322
53 / 98


![os-lec-ch04 trang 144](../assets/os-lec-ch04/p0144.webp)


## Trang 145–148 — Cấu trúc phân đoạn Chương trình là tập hợp các đoạn (modul,segment) Dịch và biên tập chương trình tạo ra bảng quản lý đoạn (SCB: Segement Control Block)
<a id="p148"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Cấu trúc phân đoạn
Chương trình là tập hợp các đoạn (modul,segment)
Tên đoạn (số hiệu đoạn), độ dài của đoạn
Mỗi đoạn có thể được biên tập riêng.
Dịch và biên tập chương trình tạo ra bảng quản lý đoạn
(SCB: Segement Control Block)
Mỗi phần tử của bảng ứng với một đoạn của chương trình
Mark Address Length
0
.
.
. . . . . . . . . .
n . . . . . . . . .
Dấu hiệu (Mark (0/1)): Đoạn đã tồn tại trong bộ nhớ
Địa chỉ (Address): Vị trí cơ sở (base) của đoạn trong bộ nhớ
Độ dài (Length): Độ dài của đoạn
Địa chỉ truy nhập: tên (số hiệu) đoạn và độ lệch trong đoạn
§
¦
¤
¥
Vấn đề: Chuyển đổi từ địa chỉ 2 chiều ⇒ địa chỉ một chiều
54 / 98


![os-lec-ch04 trang 148](../assets/os-lec-ch04/p0148.webp)


## Trang 149 — Ví dụ HĐH
<a id="p149"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Ví dụ
subroutine
Đoạn 2
array
Đoạn 3
main program
Đoạn 0
data
Đoạn 4
stack
Đoạn 1
Không gian
địa chỉ logic
HĐH
Bộ nhớ
M A L
0 - 1000
0 - 400
0 - 400
0 - 1100
0 - 1000
SCB
55 / 98


![os-lec-ch04 trang 149](../assets/os-lec-ch04/p0149.webp)


## Trang 150 — Ví dụ HĐH
<a id="p150"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Ví dụ
subroutine
Đoạn 2
array
Đoạn 3
main program
Đoạn 0
data
Đoạn 4
stack
Đoạn 1
Không gian
địa chỉ logic
HĐH
Bộ nhớ
M A L
1 1400 1000
1 6300 400
0 - 400
1 3200 1100
1 4700 1000
SCB
55 / 98


![os-lec-ch04 trang 150](../assets/os-lec-ch04/p0150.webp)


## Trang 151 — Ví dụ HĐH
<a id="p151"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Ví dụ
subroutine
Đoạn 2
array
Đoạn 3
main program
Đoạn 0
data
Đoạn 4
stack
Đoạn 1
Không gian
địa chỉ logic
HĐH
Bộ nhớ
M A L
1 1400 1000
1 6300 400
0 - 400
1 3200 1100
1 4700 1000
SCB
1400
Đoạn 0
2400
6300
Đoạn 1 6700
3200
Đoạn 3 4300
4700
Đoạn 4
5700
55 / 98


![os-lec-ch04 trang 151](../assets/os-lec-ch04/p0151.webp)


## Trang 152–154 — Ví dụ HĐH Địa chỉ<3,345> = 3545 Đoạn 3 bắt đầu tại 3200
<a id="p154"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Ví dụ
subroutine
Đoạn 2
array
Đoạn 3
main program
Đoạn 0
data
Đoạn 4
stack
Đoạn 1
Không gian
địa chỉ logic
HĐH
Bộ nhớ
M A L
1 1400 1000
1 6300 400
0 - 400
1 3200 1100
1 4700 1000
SCB
1400
Đoạn 0
2400
6300
Đoạn 1 6700
3200
Đoạn 3 4300
4700
Đoạn 4
5700
P/tử 345
Đoạn 3 bắt đầu tại 3200
Địa chỉ <3,345> = 3545
Offset 345 3545
55 / 98


![os-lec-ch04 trang 154](../assets/os-lec-ch04/p0154.webp)


## Trang 155–156 — Ví dụ HĐH Địa chỉ<1,240> = 6540
<a id="p156"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Ví dụ
subroutine
Đoạn 2
array
Đoạn 3
main program
Đoạn 0
data
Đoạn 4
stack
Đoạn 1
Không gian
địa chỉ logic
HĐH
Bộ nhớ
M A L
1 1400 1000
1 6300 400
0 - 400
1 3200 1100
1 4700 1000
SCB
1400
Đoạn 0
2400
6300
Đoạn 1 6700
3200
Đoạn 3 4300
4700
Đoạn 4
5700
Địa chỉ <1,240> = 6540
55 / 98


![os-lec-ch04 trang 156](../assets/os-lec-ch04/p0156.webp)


## Trang 157–158 — Ví dụ HĐH Địa chỉ<2,120> = ?
<a id="p158"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Ví dụ
subroutine
Đoạn 2
array
Đoạn 3
main program
Đoạn 0
data
Đoạn 4
stack
Đoạn 1
Không gian
địa chỉ logic
HĐH
Bộ nhớ
M A L
1 1400 1000
1 6300 400
0 - 400
1 3200 1100
1 4700 1000
SCB
1400
Đoạn 0
2400
6300
Đoạn 1 6700
3200
Đoạn 3 4300
4700
Đoạn 4
5700
Địa chỉ <2,120> = ?
Jmp<2:120>
Đoạn 2
55 / 98


![os-lec-ch04 trang 158](../assets/os-lec-ch04/p0158.webp)


## Trang 159 — Ví dụ HĐH Địa chỉ<2,120> = ?
<a id="p159"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Ví dụ
subroutine
Đoạn 2
array
Đoạn 3
main program
Đoạn 0
data
Đoạn 4
stack
Đoạn 1
Không gian
địa chỉ logic
HĐH
Bộ nhớ
M A L
1 1400 1000
1 6300 400
1 4300 400
1 3200 1100
1 4700 1000
SCB
1400
Đoạn 0
2400
6300
Đoạn 1 6700
3200
Đoạn 3 4300
4700
Đoạn 4
5700
Địa chỉ <2,120> = ?
Jmp<2:120>
Đoạn 2
55 / 98


![os-lec-ch04 trang 159](../assets/os-lec-ch04/p0159.webp)


## Trang 160 — Ví dụ HĐH Địa chỉ<2,120> = 4420
<a id="p160"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Ví dụ
subroutine
Đoạn 2
array
Đoạn 3
main program
Đoạn 0
data
Đoạn 4
stack
Đoạn 1
Không gian
địa chỉ logic
HĐH
Bộ nhớ
M A L
1 1400 1000
1 6300 400
1 4300 400
1 3200 1100
1 4700 1000
SCB
1400
Đoạn 0
2400
6300
Đoạn 1 6700
3200
Đoạn 3 4300
4700
Đoạn 4
5700
Địa chỉ <2,120> = 4420
Jmp<2:120>
Đoạn 2 4420
55 / 98


![os-lec-ch04 trang 160](../assets/os-lec-ch04/p0160.webp)


## Trang 161–162 — Ví dụ HĐH Địa chỉ<2,450> = ? Lỗi truy nhập!
<a id="p162"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Ví dụ
subroutine
Đoạn 2
array
Đoạn 3
main program
Đoạn 0
data
Đoạn 4
stack
Đoạn 1
Không gian
địa chỉ logic
HĐH
Bộ nhớ
M A L
1 1400 1000
1 6300 400
1 4300 400
1 3200 1100
1 4700 1000
SCB
1400
Đoạn 0
2400
6300
Đoạn 1 6700
3200
Đoạn 3 4300
4700
Đoạn 4
5700
Đoạn 2
Địa chỉ <2,450> = ?
Lỗi truy nhập!
55 / 98


![os-lec-ch04 trang 162](../assets/os-lec-ch04/p0162.webp)


## Trang 163–164 — Chuyển đổi địa chỉ ■Khi thực hiện chương trình Bảng quản lý đoạn được nạp vào bộnhớ ■Truy nhập tới địa chỉlogic < s, d >
<a id="p164"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Chuyển đổi địa chỉ
- Khi thực hiện chương trình
Bảng quản lý đoạn được nạp vào bộ nhớ
STBR (Segment-table base register): Vị trí SCB trong bộ nhớ
STLR (Segment-table length register): Số phần tử của SCB
- Truy nhập tới địa chỉ logic < s, d >
1 s ≥ STLR : Lỗi
2 STBR + sxK : Vị trí phần tử s trong SCB
3 Kiểm tra trường dấu hiệu M của phần tử SCBs
M = 0: Đoạn s chưa tồn tại trong bộ nhớ ⇒ Lỗi truy nhập ⇒
Hệ điều hành phải nạp đoạn
1 Xin vùng nhớ có kích thước được ghi trong trường L
2 Tìm modul tương ứng ở bộ nhớ ngoài và nạp và định vị vào vùng nhớ xin được
3 Sửa lại trường địa chỉ A và trường dấu hiệu M(M = 1)
4 Truy nhập bộ nhớ như trường hợp không gặp lỗi truy nhập
M = 1 :Đoạn s đã tồn tại trong bộ nhớ
1 d ≥ Ls
: Lỗi truy nhập (vượt quá kích thước đoạn)
2 d + As
: Địa chỉ vật lý cần tìm
56 / 98


![os-lec-ch04 trang 164](../assets/os-lec-ch04/p0164.webp)


## Trang 165 — Chuyển đổi địa chỉ: Sơ đồ truy nhập
<a id="p165"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Chuyển đổi địa chỉ: Sơ đồ truy nhập
57 / 98


![os-lec-ch04 trang 165](../assets/os-lec-ch04/p0165.webp)


## Trang 166–168 — Nhận xét: ưu điểm Sơ đồ nạp modul không cần sự tham gia của người sử dụng Dễ dàng thực hiện nhiệm vụ bảo vệ đoạn
<a id="p168"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Nhận xét: ưu điểm
Sơ đồ nạp modul không cần sự tham gia của người sử dụng
Dễ dàng thực hiện nhiệm vụ bảo vệ đoạn
Kiểm tra lỗi truy nhập bộ nhớ
Địa chỉ không hợp lệ :vươt quá kích thước đoạn
Kiểm tra tính chất truy nhập
Đoạn mã: chỉ đọc
Viết vào đoạn mã: lỗi truy nhập
Kiểm tra quyền truy nhập modul
Thêm trường quyền truy nhập(user/system) vào SCB
Cho phép sử dụng chung đoạn (VD Soạn thảo văn bản)
Tiến trình 1
Tiến trình 2
Data
(Read only)
sqrt()
S0
S3
S0
58 / 98


![os-lec-ch04 trang 168](../assets/os-lec-ch04/p0168.webp)


## Trang 169 — Dùng chung đoạn : Vấn đề chính Đoạn dùng chung phải cùng
<a id="p169"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Dùng chung đoạn : Vấn đề chính
Đoạn dùng chung phải cùng
số hiệu trong SCB
Call (0, 120) ?
Read (1, 245) ?
Giải quyết bằng cách truy
nhập gián tiếp
JMP + 08
Thanh ghi đoạn chứa số
hiệu đoạn (ES:BX)
59 / 98


![os-lec-ch04 trang 169](../assets/os-lec-ch04/p0169.webp)


## Trang 170–171 — Nhận xét : Nhược điểm Hiệu quả sử dụng phụ thuộc vào cấu trúc chương trình Bị phân mảnh bộ nhớ
<a id="p171"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Nhận xét : Nhược điểm
Hiệu quả sử dụng phụ thuộc vào cấu trúc chương trình
Bị phân mảnh bộ nhớ
Phân phối vùng nhớ theo các chiến lược first fit /best fit...
Cần phải bố trí lại bộ nhớ (dịch chuyển, swapping)
Có thể dựa vào bảng SCB
- M ← 0 : Đoạn chưa được nạp vào
- Vùng nhớ được xác định bởi A và L được trả về DS tự do
Vấn đề lựa chọn modul cần đưa ra
- Đưa ra modul tồn tại lâu nhất
- Đưa ra modul có lần sử dụng cuối cách xa nhất
- Đưa ra modul có tần xuất sử dụng thấp nhất
⇒Cần phương tiên ghi lại số lần và thời điểm truy nhập đoạn
Giải pháp: phân phối bộ nhớ theo các đoạn bằng nhau (page)?
60 / 98


![os-lec-ch04 trang 171](../assets/os-lec-ch04/p0171.webp)


## Trang 172 — Các chiến lược quản lý bộnhớ Chiến lược phân chương cốđịnh
<a id="p172"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
2 Các chiến lược quản lý bộ nhớ
Chiến lược phân chương cố định
Chiến lược phân chương động
Chiến lược phân đoạn
Chiến lược phân trang
Chiến lược kết hợp phân đoạn-phân trang
61 / 98


![os-lec-ch04 trang 172](../assets/os-lec-ch04/p0172.webp)


## Trang 173–175 — Nguyên tắc Bộnhớvật lý được chia thành từng khối có kích thước bằng nhau: trang vật lý (frames) Bộnhớlogic (chương trình) được chia thành từng trang có
<a id="p175"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Nguyên tắc
Bộ nhớ vật lý được chia thành từng khối có kích thước bằng nhau: trang vật lý (frames)
Trang vật lý được đánh số 0, 1, 2, . . . : địa chỉ vật lý của trang
Trang được dùng làm đơn vị phân phối nhớ
Bộ nhớ logic (chương trình) được chia thành từng trang có kích thước bằng trang vật lý: trang logic (pages)
Khi thực hiện chương trình
Nạp trang logic (từ bộ nhớ ngoài) vào trang vật lý
Xây dựng một bảng quản lý trang (PCB: Page Control Block) dùng để xác định mối quan hệ giữa trang vật lý và trang logic
Mỗi phần tử của PCB ứng với một trang chương trình
Cho biêt biết trang vật lý chứa trang logic tương ứng
Ví dụ PCB[8] = 4 ⇒ ?
Địa chỉ truy nhập được chia thành
Số hiệu trang (p) : Chỉ số trong PCB để tìm đ/chỉ cơ sở trang
Độ lệch trong trang (d): Kết hợp địa chỉ cơ sở của trang để tìm ra đ/chỉ vật lý
62 / 98


![os-lec-ch04 trang 175](../assets/os-lec-ch04/p0175.webp)


## Trang 176–178 — Ví dụ Trang 0 Trang 1
<a id="p178"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Ví dụ
7
6
5
4
3
2
1
0
Bộ nhớ vật lý
3
2
1
0
Bộ nhớ logic
Trang 3
Trang 2
Trang 1
Trang 0
2
3
1
2
6
1
5
0
PCB
Trang 0
63 / 98


![os-lec-ch04 trang 178](../assets/os-lec-ch04/p0178.webp)


## Trang 179 — Ví dụ Trang 0 Trang 1
<a id="p179"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Ví dụ
7
6
5
4
3
2
1
0
Bộ nhớ vật lý
3
2
1
0
Bộ nhớ logic
Trang 3
Trang 2
Trang 1
Trang 0
2
3
1
2
6
1
5
0
PCB
Trang 1
63 / 98


![os-lec-ch04 trang 179](../assets/os-lec-ch04/p0179.webp)


## Trang 180 — Ví dụ Trang 0 Trang 2 Trang 1
<a id="p180"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Ví dụ
7
6
5
4
3
2
1
0
Bộ nhớ vật lý
3
2
1
0
Bộ nhớ logic
Trang 3
Trang 2
Trang 1
Trang 0
2
3
1
2
6
1
5
0
PCB
Trang 2
63 / 98


![os-lec-ch04 trang 180](../assets/os-lec-ch04/p0180.webp)


## Trang 181 — Ví dụ Trang 0 Trang 1 Trang 3
<a id="p181"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Ví dụ
7
6
5
4
3
2
1
0
Bộ nhớ vật lý
3
2
1
0
Bộ nhớ logic
Trang 3
Trang 2
Trang 1
Trang 0
2
3
1
2
6
1
5
0
PCB
Trang 3
63 / 98


![os-lec-ch04 trang 181](../assets/os-lec-ch04/p0181.webp)


## Trang 182–185 — Ví dụ i jk l mnpq
<a id="p185"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Ví dụ
7
6
5
4
3
2
1
0
Bộ nhớ vật lý
3
2
1
0
Bộ nhớ logic
2
3
1
2
6
1
5
0
PCB
a
b
c
d
e
f
g
h
i
j
k
l
m
n
p
q
a
bc
d
e
fg
h
i j
k
l
m
np
q
g
Truy nhập địa chỉ logic [ 6 ] ?
g
Địa chỉ [ 6 ]: Trang 1, độ lệch 2
Địa chỉ <1,2> = 6*4 + 2 = 26 (624)
63 / 98


![os-lec-ch04 trang 185](../assets/os-lec-ch04/p0185.webp)


## Trang 186–188 — Ghi chú Dung lượng trang luôn là lũy thừa của 2
<a id="p188"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Ghi chú
Dung lượng trang luôn là lũy thừa của 2
Cho phép ghép giữa số hiệu trang vật lý và độ lệch trong trang
Ví dụ: Bộ nhớ n bit, kích thước trang 2^k số hiệu trang độ lệch n − k k
Không cần thiết nạp toàn bộ trang logic vào
Số trang vật lý phụ thuộc k/thước bộ nhớ, số trang logic tùy ý
PCB cần trường dấu hiệu (Mark) cho biết trang đã được nạp vào bộ nhớ chưa
M = 0 Trang chưa tồn tại
M = 1 Trang đã được đưa vào bộ nhớ vật lý
Phân biệt chiến lược phân trang - phân đoạn
Chiến lược phân đoạn
Các modul phụ thuộc cấu trúc logic của chương trình
Chiến lược phân trang
Các khối có kích thước độc lập kích thước chương trình
Kích thước khối phụ thuộc phần cứng (VD: 29 → 213 bytes)
64 / 98


![os-lec-ch04 trang 188](../assets/os-lec-ch04/p0188.webp)


## Trang 189 — Thực hiện chương trình → Nạp chương trình vào bộ nhớ
<a id="p189"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Thực hiện chương trình → Nạp chương trình vào bộ nhớ
Nếu đủ trang vật lý tự do ⇒ nạp toàn bộ
Nếu không đủ trang vật lý tự do ⇒ nạp từng phần
65 / 98


![os-lec-ch04 trang 189](../assets/os-lec-ch04/p0189.webp)


## Trang 190–193 — Thực hiện chương trình →Truy nhập bộnhớ ⋆Nạp chương trình Xây dựng bảng quản lý trang và luôn giữtrong bộnhớ ⋆Thực hiện truy nhập
<a id="p193"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Thực hiện chương trình → Truy nhập bộ nhớ
⋆ Nạp chương trình
Xây dựng bảng quản lý trang và luôn giữ trong bộ nhớ
PTBR (Page-table base register) trỏ tới PCB.
PTLR(Page-table length register) kích thước PCB.
⋆ Thực hiện truy nhập
Địa chỉ truy nhập được chia thành dạng <p, d>
PTBR + p ∗ K : Địa chỉ phần tử p của PCB trong bộ nhớ
K Kích thước 1 phần tử của PCB
Kiểm tra Mp
Mp
= 0 : Lỗi trang, sinh một ngắt để tiến hành nạp trang
Xin trang vật lý tự do (Hết trang tự do?)
Tìm kiếm trang logic ở bộ nhớ ngoài và nạp trang
Sửa lại trường địa chỉ A và dấu hiệu M
Mp
= 1 : Trang đã tồn tại,
Lấy Ap
ghép với d ra địa chỉ cần tìm
66 / 98


![os-lec-ch04 trang 193](../assets/os-lec-ch04/p0193.webp)


## Trang 194 — Chuyển đổi địa chỉ: Sơ đồ truy nhập
<a id="p194"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Chuyển đổi địa chỉ: Sơ đồ truy nhập
67 / 98


![os-lec-ch04 trang 194](../assets/os-lec-ch04/p0194.webp)


## Trang 195–197 — Nạp trang và thay thế trang Nhận xét
<a id="p197"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Nạp trang và thay thế trang
Nhận xét
Số trang vật lý dành cho chương trình lớn
Thực hiện nhanh nhưng hệ số song song giảm
Số trang vật lý dành cho chương trình bé
Hệ số song song cao nhưng thực hiện chậm do hay thiếu trang
⇒ Hiệu quả phụ thuộc các chiến lược nạp trang và thay thế trang
Các chiến lược nạp trangg
Nạp tất cả Nạp toàn bộ chương trình
Nạp trước Dự báo trang cần thiết tiếp theo
Nạp theo yêu cầu Chỉ nạp khi cần thiết
Các chiến lược thay thế trang
FIFO First In First Out
LRU Least Recently Used
LFU Least Frequently Used
. . .
68 / 98


![os-lec-ch04 trang 197](../assets/os-lec-ch04/p0197.webp)


## Trang 198–202 — Ưu điểm Tăng tốc độ truy nhập
<a id="p202"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Ưu điểm
Tăng tốc độ truy nhập
Hai lần truy nhập bộ nhớ (vào PCB và vào địa chỉ cần tìm)
Thực hiện phép ghép thay vì phép cộng
Không tồn tại hiện tượng phân đoạn ngoài
Hệ số song song cao
Chỉ cần một vài trang của chương trình trong bộ nhớ
Cho phép viết chương trình lớn tùy ý
Dễ dàng thực hiện nhiệm vụ bảo vệ
Địa chỉ truy nhập hợp lệ (vượt quá kích thước)
Tính chất truy nhập (đọc/ghi)
Quyền truy nhập (user/system)
Cho phép sử dụng chung trang
69 / 98


![os-lec-ch04 trang 202](../assets/os-lec-ch04/p0202.webp)


## Trang 203–205 — Dùng chung trang : Soạn thảo văn bản Mỗi trang 50K 3 trang mã
<a id="p205"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Dùng chung trang : Soạn thảo văn bản
Mỗi trang 50K
3 trang mã
1 trang dữ liệu
40 người dùng
Không dùng chung
Cần 8000K
Dùng chung
Chỉ cần 2150K
70 / 98


![os-lec-ch04 trang 205](../assets/os-lec-ch04/p0205.webp)


## Trang 206–208 — Dùng chung trang: Nguyên tắc Cần thiết trong môi trường hoạt động phân chia Phần mã dùng chung
<a id="p208"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Dùng chung trang: Nguyên tắc
Cần thiết trong môi trường hoạt động phân chia
Giảm kích thước vùng nhớ cho tất cả các tiến trình
Phần mã dùng chung
Chỉ một phiên bản phân chia giữa các tiến trình trong bộ nhớ
Ví dụ: Soạn thảo văn bản, chương trình dịch....
Vấn đề: Mã dùng chung không đổi
Trang dùng chung phải cùng vị trí trong không gian logic của tất cả tiến trình ⇒ Cùng số hiệu trong bảng quản lý trang
Phần mã và dữ liệu riêng biệt
Riêng biệt cho các tiến trình
Có thể nằm ở vị trí bất kỳ trong bộ nhớ logic của tiến trình
71 / 98


![os-lec-ch04 trang 208](../assets/os-lec-ch04/p0208.webp)


## Trang 209–211 — Nhược điểm Tồn tại hiện tượng phân đoạn trong
<a id="p211"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Nhược điểm
Tồn tại hiện tượng phân đoạn trong
Luôn xuất hiện ở trang cuối cùng
Giảm hiện tượng phân đoạn trang bởi giảm kích thước trang ?
Hay gặp lỗi trang
Bảng quản lý trang lớn
Đòi hỏi hỗ trợ của phần cứng
Chi phí cho chiến lược phân trang lớn
Khi chương trình lớn, bảng quản lý trang nhiều phần tử
Chương trình 232, trang 212, ⇒ PCB có 220 phần tử
Tốn bộ nhớ lưu trữ PCB
Giải quyết: Trang nhiều mức
72 / 98


![os-lec-ch04 trang 211](../assets/os-lec-ch04/p0211.webp)


## Trang 212 — Nguyên tắc: Bảng quản lý trang được phân trang
<a id="p212"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Trang nhiều mức
Nguyên tắc: Bảng quản lý trang được phân trang
Ví dụ trang 2 mức
Máy 32 bít địa chỉ (2^32); trang kích thước 4K (2^12) được chia
Số hiệu trang -20 bit
Độ lệch trong trang -12bit
Bảng trang được phân trang. Số hiệu trang được chia thành
Bảng trang ngoài (thư mục trang) - 10 bit
Độ lệch trong một thư mục trang - 10bit
Địa chỉ truy nhập có dạng <p1, p2, d >
73 / 98


![os-lec-ch04 trang 212](../assets/os-lec-ch04/p0212.webp)


## Trang 213 — Trang nhiều mức: Ví dụ trang 2 mức
<a id="p213"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Trang nhiều mức: Ví dụ trang 2 mức
74 / 98


![os-lec-ch04 trang 213](../assets/os-lec-ch04/p0213.webp)


## Trang 214–217 — Trang nhiều mức: Truy nhập bộ nhớ
<a id="p217"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Trang nhiều mức: Truy nhập bộ nhớ
Khi thực hiện : Hệ thống nạp thư mục trang vào bộ nhớ
Bảng trang và trang không sử dụng không cần nạp vào bộ nhớ
Cần 3 lần truy nhập tới bộ nhớ
Vấn đề: Với hệ thống 64 bit
Trang 3, 4,... mức
Cần 4, 5,... lần truy nhập bô nhớ ⇒ chậm
Giải quyết: Bộ đệm chuyển hóa địa chỉ
75 / 98


![os-lec-ch04 trang 217](../assets/os-lec-ch04/p0217.webp)


## Trang 218–223 — Bộđệm chuyển hóa địa chỉ(TLB: translation look-aside buffers ) Tập thanh ghi liên kết (associative registers) Truy nhập song song Mỗi phần tửgồm
<a id="p223"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Bộ đệm chuyển hóa địa chỉ (TLB: translation look-aside buffers )
Tập thanh ghi liên kết
(associative registers)
Truy nhập song song
Mỗi phần tử gồm
Khóa: Page number
Giá trị: Frame nbr
TLB chứa đ/chỉ những
trang mới truy nhập
Khi có y/cầu <p,d>
Tìm p trong TLB
Không có, tìm p
trong PCB rồi đưa
< p, f > vào TLB
98% truy nhập bộ nhớ được thực hiện qua TLB
76 / 98


![os-lec-ch04 trang 223](../assets/os-lec-ch04/p0223.webp)


## Trang 224 — Các chiến lược quản lý bộnhớ Chiến lược phân chương cốđịnh
<a id="p224"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.5 Chiến lược kết hợp phân đoạn-phân trang
2 Các chiến lược quản lý bộ nhớ
Chiến lược phân chương cố định
Chiến lược phân chương động
Chiến lược phân đoạn
Chiến lược phân trang
Chiến lược kết hợp phân đoạn-phân trang
77 / 98


![os-lec-ch04 trang 224](../assets/os-lec-ch04/p0224.webp)


## Trang 225–229 — Nguyên tắc Chương trình được biên tập theo chếđộphân đoạn Mỗi đoạn được biên tập riêng theo chếđộphân trang
<a id="p229"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.5 Chiến lược kết hợp phân đoạn-phân trang
Nguyên tắc
Chương trình được biên tập theo chế độ phân đoạn
Tạo ra bảng quản lý đoạn SCB
Mỗi phần tử của bảng quản lý đoạn ứng với một đoạn, gồm 3 trường M, A, L
Mỗi đoạn được biên tập riêng theo chế độ phân trang
Tạo ra bảng quản lý trang cho từng đoạn
Địa chỉ truy nhập: bộ đôi < s, f >
f được tính toán thành số hiệu trang p và độ lệch trong trang d
Thực hiện truy nhập địa chỉ
STBR + s ⇒: địa chỉ phần tử s
Kiểm tra trường dấu hiệu Ms, nạp PCBs nếu cần
As
+ p ⇒ Địa chỉ phần tử p của PCBs
Kiểm tra trường dấu hiệu Mp, nạp trang p nếu cần
Ghép Ap với d ra được địa chỉ cần tìm
Được sử dụng trong VXL Intel 80386, MULTICS . . .
Quản lý bộ nhớ của VXL họ intel?
Chế độ thực
78 / 98


![os-lec-ch04 trang 229](../assets/os-lec-ch04/p0229.webp)


## Trang 230 — Sơ đồ truy nhập bộ nhớ
<a id="p230"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.5 Chiến lược kết hợp phân đoạn-phân trang
Sơ đồ truy nhập bộ nhớ
79 / 98


![os-lec-ch04 trang 230](../assets/os-lec-ch04/p0230.webp)


## Trang 231–233 — Tổng kết
<a id="p233"></a>

Chương 4: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
Tổng kết
M0 2340B M1 5730 B
M2 4264 B M3 1766 B
Phân đoạn
M A L
0 − 2340
1 2140 5730
0 − 4264
0 − 1766
Bảng: SCB
Kết hợp Phân đoạn - Phân trang
M A L
0 − 3
0 5 6
0 − 5
0 − 2
Bảng: SCB
M A
0 −
1 8
0 −
0 −
0 −
0 −
Bảng: PCB2
80 / 98


![os-lec-ch04 trang 233](../assets/os-lec-ch04/p0233.webp)


## Trang 234 — Nội dung chính Tổng quan
<a id="p234"></a>

Chương 4: Quản lý bộ nhớ
3. Bộ nhớ ảo
Nội dung chính
1 Tổng quan
2 Các chiến lược quản lý bộ nhớ
3 Bộ nhớ ảo
4 Quản lý bộ nhớ trong VXL họ Intel
81 / 98


![os-lec-ch04 trang 234](../assets/os-lec-ch04/p0234.webp)


## Trang 235 — Bộnhớảo
<a id="p235"></a>

Chương 4: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.1 Giới thiệu
3 Bộ nhớ ảo
3.1 Giới thiệu
3.2 Các chiến lược đổi trang
82 / 98


![os-lec-ch04 trang 235](../assets/os-lec-ch04/p0235.webp)


## Trang 236–237 — Đặt vấn đề Câu lệnh phải nằm trong bộnhớkhi thực hiện ! Toàn bộchương trình phải nằm trong bộnhớ? ⇒Không cần thiết
<a id="p237"></a>

Chương 4: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.1 Giới thiệu
Đặt vấn đề
Câu lệnh phải nằm trong bộ nhớ khi thực hiện !
Toàn bộ chương trình phải nằm trong bộ nhớ ?
Cấu trúc động; cấu trúc Overlays... : Nạp từng phần
Đòi hỏi sự chú ý đặc biệt từ lập trình viên
⇒Không cần thiết
Đoạn chương trình xử lý báo lỗi
Lỗi ít xảy tra, ít được thực hiện
Phần khai không dùng tới
Khai báo ma trận 100x100, sử dụng 10x 10
Thực hiện c/trình chỉ có 1 phần nằm trong bộ nhớ cho phép
Viết chương trình trong không gian địa chỉ áolớn tùy ý virtual address space
Nhiều chương trình đồng thời tồn tại
⇒ tăng hiệu suất sử dụng CPU
Giảm yêu cầu vào/ra cho việc nạp và hoán đổi chương trình
Kích thước phần hoán đổi (swap) nhỏ hơn
83 / 98


![os-lec-ch04 trang 237](../assets/os-lec-ch04/p0237.webp)


## Trang 238 — Khái niệm bộnhớảo Dùng bộnhớthứcấp (HardDisk) lưu trữ phần chương trình chưa đưa vào bộnhớvật lý
<a id="p238"></a>

Chương 4: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.1 Giới thiệu
Khái niệm bộ nhớ ảo
Dùng bộ nhớ thứ cấp
(HardDisk) lưu trữ
phần chương trình chưa
đưa vào bộ nhớ vật lý
Phân tách bộ nhớ logic
(của người dùng) với
bộ nhớ vật lý
Cho phép thể ánh xạ
vùng nhớ logic lớn
vào bộ nhớ vật lý
nhỏ
Cài đặt theo
Phân trang
Phân đoạn
84 / 98


![os-lec-ch04 trang 238](../assets/os-lec-ch04/p0238.webp)


## Trang 239 — Nạp từng phần của trang chương trình vào bộnhớ Một sốtrang của tiến trình nằm trong bộnhớvật lý,
<a id="p239"></a>

Chương 4: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.1 Giới thiệu
Nạp từng phần của trang chương trình vào bộ nhớ
Một số trang của
tiến trình nằm
trong bộ nhớ vật lý,
một số trang nằm
trên đĩa(bộ nhớ ảo)
Biểu diễn nhờ sử
dụng một bit trong
bảng quản lý trang
Khi yêu cầu trang,
đưa trang từ bộ
nhớ thứ cấp vào bộ
nhớ vật lý
85 / 98


![os-lec-ch04 trang 239](../assets/os-lec-ch04/p0239.webp)


## Trang 240 — Xử lý lỗi trang
<a id="p240"></a>

Chương 4: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.1 Giới thiệu
Xử lý lỗi trang
Nếu không có frames tự do, phải tiến hành đổi trang
86 / 98


![os-lec-ch04 trang 240](../assets/os-lec-ch04/p0240.webp)


## Trang 241 — Đổi trang Xác định vịtrí trang
<a id="p241"></a>

Chương 4: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.1 Giới thiệu
Đổi trang
1 Xác định vị trí trang
logic trên đĩa
2 Lựa chọn trang vật lý
Ghi ra đĩa
Sửa lại bit
valid-invalid
3 Nạp trang logic vào
trang vật lý được chọn
4 Restart tiến trình
87 / 98


![os-lec-ch04 trang 241](../assets/os-lec-ch04/p0241.webp)


## Trang 242 — Bộnhớảo
<a id="p242"></a>

Chương 4: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.2 Các chiến lược đổi trang
3 Bộ nhớ ảo
3.1 Giới thiệu
3.2 Các chiến lược đổi trang
88 / 98


![os-lec-ch04 trang 242](../assets/os-lec-ch04/p0242.webp)


## Trang 243 — FIFO (First In First Out): Vào trước ra trước OPT/MIN Thuật toán thay thế trang tối ưu
<a id="p243"></a>

Chương 4: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.2 Các chiến lược đổi trang
Các chiến lược
FIFO (First In First Out): Vào trước ra trước
OPT/MIN Thuật toán thay thế trang tối ưu
LRU (Least Recently Used): Trang có lần sử dụng cuối cách lâu nhất
LFU (Least Frequently used):Tần xuất sử dụng thấp nhất
MFU (Most Frequently used): Tần xuất sử dụng cao nhất
. . .
89 / 98


![os-lec-ch04 trang 243](../assets/os-lec-ch04/p0243.webp)


## Trang 244 — FIFO Ví dụ
<a id="p244"></a>

Chương 4: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.2 Các chiến lược đổi trang
FIFO
Ví dụ
Nhận xét
Hiệu quả khi chương trình có cấu trúc tuyến tính. Kém hiểu quả khi chương trình theo nguyên tắc lập trình cấu trúc
Đơn giản dễ thực hiện
Dùng hàng đợi lưu các trang của chương trình trong bộ nhớ
Chèn ở cuối hàng, Thay thế trang ở đầu hàng
Tăng trang vật lý, không đảm bảo giảm số lần gặp lỗi trang
Dãy truy nhập: 1 2 3 4 1 2 5 1 2 3 4 5
3 frames: 9 lỗi trang; 4 frames: 10 lỗi trang
90 / 98


![os-lec-ch04 trang 244](../assets/os-lec-ch04/p0244.webp)


## Trang 245 — Nguyên tắc: Đưa ra trang có lần sửdụng tiếp theo cách xa nhất
<a id="p245"></a>

Chương 4: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.2 Các chiến lược đổi trang
OPT
§
¦
¤
¥
Nguyên tắc: Đưa ra trang có lần sử dụng tiếp theo cách xa nhất
Số lần gặp lỗi trang ít nhất
Khó dự báo được diễn biến của chương trình
91 / 98


![os-lec-ch04 trang 245](../assets/os-lec-ch04/p0245.webp)


## Trang 246 — Nguyên tắc: Đưa ra trang có lần sửdụng cuối cách xa nhất
<a id="p246"></a>

Chương 4: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.2 Các chiến lược đổi trang
LRU
§
¦
¤
¥
Nguyên tắc: Đưa ra trang có lần sử dụng cuối cách xa nhất
Hiệu quả cho chiến lược thay thế trang
Đảm bảo giảm số lỗi trang khi tăng số trang vật lý
Tập các trang trong bộ nhớ có n frames luôn là tập con của các trang trong bộ nhớ có n + 1 frames
Y/cầu sự trợ giúp kỹ thuật để chỉ ra thời điểm truy nhập cuối
Cài đặt như thế nào?
92 / 98


![os-lec-ch04 trang 246](../assets/os-lec-ch04/p0246.webp)


## Trang 247 — LRU: Cài đặt Bộ đếm
<a id="p247"></a>

Chương 4: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.2 Các chiến lược đổi trang
LRU: Cài đặt
Bộ đếm
Thêm một trường ghi thời điểm truy nhập vào mỗi phần tử của PCB
Thêm vào khối điều khiển (C.U) đồng hồ/bộ đếm
Khi có yêu cầu truy nhâp trang
Tăng bộ đếm
Chép nội dung bộ đếm vào trường thời điểm truy nhập tại phần tử tương ứng trong PCB
Cần có thủ tục cập nhật PCB (ghi vào trường thời điểm) và thủ tục tìm kiếm trang có giá trị trường thời điểm nhỏ nhất
Hiện tượng tràn số !?
Dãy số
Dùng dãy số ghi số trang
Truy nhập tới một trang, cho phần tử tương ứng lên đầu dãy
Thay thế trang: Phần tử cuối dãy
Thường cài đặt dưới dạng DSLK 2 chiều
4 phép gán con trỏ ⇒ tốn thời gian
93 / 98


![os-lec-ch04 trang 247](../assets/os-lec-ch04/p0247.webp)


## Trang 248–250 — Thuật toán dựa trên bộ đếm Sử dụng bộ đếm (một trường của PCB) ghi nhận số lần truy nhập tới trang
<a id="p250"></a>

Chương 4: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.2 Các chiến lược đổi trang
Thuật toán dựa trên bộ đếm
Sử dụng bộ đếm (một trường của PCB) ghi nhận số lần truy nhập tới trang
LFU: Trang có bộ đếm nhỏ nhất bị thay thế
Trang truy nhập nhiều đến
Trang quan trọng ⇒ hợp lý
Trang khởi tạo, chỉ được dùng ở giai đoạn đầu ⇒ không hợp lý
⇒Dịch bộ đếm một bit (chia đôi) theo thời gian
MFU: Trang có bộ đếm lớn nhât
Trang có bộ đếm nhỏ nhất, vừa mới được nạp vào và vẫn chưa được sử dụng nhiều
94 / 98


![os-lec-ch04 trang 250](../assets/os-lec-ch04/p0250.webp)


## Trang 251 — Nội dung chính Tổng quan
<a id="p251"></a>

Chương 4: Quản lý bộ nhớ
4. Quản lý bộ nhớ trong VXL họ Intel
Nội dung chính
1 Tổng quan
2 Các chiến lược quản lý bộ nhớ
3 Bộ nhớ ảo
4 Quản lý bộ nhớ trong VXL họ Intel
95 / 98


![os-lec-ch04 trang 251](../assets/os-lec-ch04/p0251.webp)


## Trang 252 — Các chế độ Intel 8086, 8088
<a id="p252"></a>

Chương 4: Quản lý bộ nhớ
4. Quản lý bộ nhớ trong VXL họ Intel
Các chế độ
Intel 8086, 8088
Chỉ có một chế độ quản lý: Chế độ thực (Real Mode)
Quản lý vùng nhớ lên đến 1MB ( 20bit )
Xác định địa chỉ ô nhớ bằng 2 giá trị 16 bit: Segment, Offset
Thanh ghi đoạn: CS, SS, DS, ES,
Thanh ghi độ lệch: IP, SP, BP...
Địa chỉ vật lý: Seg SHL 4 +Ofs
Intel 80286
Chế độ thực, tương thích với 8086
Chế độ bảo vệ (Protected mode),
Sử dụng phương pháp phân đoạn
Khai thác được bộ nhớ vật lý 16M (24bit )
Intel 80386, Intel 80486, Pentium,..
Chế độ thực, tương thích với 8086
Chế độ bảo vệ :Kết hợp phân đoạn, phân trang
Chế độ ảo (Virtual mode)
Cho phép thực hiện mã 8086 trong chế độ bảo vệ
96 / 98


![os-lec-ch04 trang 252](../assets/os-lec-ch04/p0252.webp)


## Trang 253 — Chế độ bảo vệ trong Intel 386, 486, Pentium,..
<a id="p253"></a>

Chương 4: Quản lý bộ nhớ
4. Quản lý bộ nhớ trong VXL họ Intel
Chế độ bảo vệ trong Intel 386, 486, Pentium,..
97 / 98


![os-lec-ch04 trang 253](../assets/os-lec-ch04/p0253.webp)


## Trang 254 — Kết luận Tổng quan Ví dụ Bộnhớvà chương trình Liên kết địa chỉ Các cấu trúc chương trình
<a id="p254"></a>

Chương 4: Quản lý bộ nhớ
Kết luận
1 Tổng quan
Ví dụ
Bộ nhớ và chương trình
Liên kết địa chỉ
Các cấu trúc chương trình
2 Các chiến lược quản lý bộ nhớ
Chiến lược phân chương cố định
Chiến lược phân chương động
Chiến lược phân đoạn
Chiến lược phân trang
Chiến lược kết hợp phân đoạn-phân trang
3 Bộ nhớ ảo
3.1 Giới thiệu
3.2 Các chiến lược đổi trang
4 Quản lý bộ nhớ trong VXL họ Intel
98 / 98


![os-lec-ch04 trang 254](../assets/os-lec-ch04/p0254.webp)
