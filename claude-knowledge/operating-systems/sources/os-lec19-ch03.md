# HDH_chuong 3_2019_color.pdf

- doc_id: `os-lec19-ch03`
- nguồn: `operating-systems/lectures/drive-download-20261229T133712Z-1-001.zip!/HDH_chuong 3_2019_color.pdf`
- loại: slides
- số trang: 140
- origin: extracted (tự động, nguyên văn)


## Trang 1 — Hệ Điều Hành
<a id="p1"></a>

Hệ Điều Hành
(Nguyên lý các hệ điều hành)
Trình bày: Đỗ Tuấn Anh
Email: [email đã ẩn]
Bộ môn Khoa Học Máy Tính
Viện Công Nghệ Thông Tin và Truyền Thông


![os-lec19-ch03 trang 1](../assets/os-lec19-ch03/p0001.webp)


## Trang 2 — Chương 3 Quản lý bộ nhớ
<a id="p2"></a>

• Mục đích của hệ thống máy tính: thực hiện chương trình
• Chương trình và dữ liệu (toàn bộ hoặc một phần) phải nằm trong bộ nhớ chính trong khi thực hiện
• Byte tích cực:Những byte nội dung đang được thực hiện tại thời điểm quan sát
• Phần chương trình chưa đưa vào bộ nhớ chính được lưu trên bộ nhớ thứ cấp (VD: đĩa cứng)⇒ Bộ nhớ ảo
• Cho phép lập trình viên không lo lắng về giới hạn bộ nhớ vật lý
Chương 3 Quản lý bộ nhớ


![os-lec19-ch03 trang 2](../assets/os-lec19-ch03/p0002.webp)


## Trang 3 — Chương 3 Quản lý bộ nhớ
<a id="p3"></a>

• Để s/d CPU hiệu quả và tăng tốc độ đáp ứng của hệ thống:
• Cần luân chuyển CPU thường xuyên giữa các tiến trình
Điều phối CPU (Phần 3- Chương 2)
• Cần nhiều tiến trình sẵn sàng trong bộ nhớ
• Hệ số song song của hệ thống: Số tiến trình đồng thời tồn tại trong hệ thống
• Tồn tại nhiều chiến lược quản lý bộ nhớ khác nhau
• Nhiều chiến lược đòi hỏi trợ giúp từ phần cứng
• Thiết kế phần cứng có thể được tích hợp chặt chẽ với HDH
Chương 3 Quản lý bộ nhớ


![os-lec19-ch03 trang 3](../assets/os-lec19-ch03/p0003.webp)


## Trang 4 — Chương 3 Quản lý bộ nhớ
<a id="p4"></a>

①Tổng quan
②Các chiến lược quản lý bộ nhớ
③Bộ nhớ ảo
④Quản lý bộ nhớ trong VXL họ Intel
Chương 3 Quản lý bộ nhớ


![os-lec19-ch03 trang 4](../assets/os-lec19-ch03/p0004.webp)


## Trang 5 — •Ví dụ
<a id="p5"></a>

•Ví dụ
•Bộ nhớ và chương trình
•Liên kết địa chỉ
•Các cấu trúc chương trình
Chương 3 Quản lý bộ nhớ
1. Tổng quan


![os-lec19-ch03 trang 5](../assets/os-lec19-ch03/p0005.webp)


## Trang 6 — Quá trình biên dịch file C
<a id="p6"></a>

Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Quá trình biên dịch file C


![os-lec19-ch03 trang 6](../assets/os-lec19-ch03/p0006.webp)


## Trang 7 — Quá trình biên dịch file C
<a id="p7"></a>

Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Quá trình biên dịch file C


![os-lec19-ch03 trang 7](../assets/os-lec19-ch03/p0007.webp)


## Trang 8 — Quá trình biên dịch file C
<a id="p8"></a>

Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Quá trình biên dịch file C


![os-lec19-ch03 trang 8](../assets/os-lec19-ch03/p0008.webp)


## Trang 9 — Quá trình biên dịch file C
<a id="p9"></a>

Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Quá trình biên dịch file C


![os-lec19-ch03 trang 9](../assets/os-lec19-ch03/p0009.webp)


## Trang 10 — Quá trình biên dịch file C
<a id="p10"></a>

Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Quá trình biên dịch file C


![os-lec19-ch03 trang 10](../assets/os-lec19-ch03/p0010.webp)


## Trang 11 — Ví dụ : Tạo chương trình thực thi từ nhiều modul
<a id="p11"></a>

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
Kết quả
KQ: 1000
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Ví dụ : Tạo chương trình thực thi từ nhiều modul


![os-lec19-ch03 trang 11](../assets/os-lec19-ch03/p0011.webp)


## Trang 12 — Quá trình biên dịch toto project
<a id="p12"></a>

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
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.1 Ví dụ
Quá trình biên dịch toto project
toto.exe


![os-lec19-ch03 trang 12](../assets/os-lec19-ch03/p0012.webp)


## Trang 13 — •Ví dụ
<a id="p13"></a>

•Ví dụ
•Bộ nhớ và chương trình
•Liên kết địa chỉ
•Các cấu trúc chương trình
Chương 3 Quản lý bộ nhớ
1. Tổng quan


![os-lec19-ch03 trang 13](../assets/os-lec19-ch03/p0013.webp)


## Trang 14 — • Bộ nhớ là tài nguyên quan trọng của hệ thống • Chương trình phải nằm trong bộ nhớ trong để thực hiện
<a id="p14"></a>

• Bộ nhớ là tài nguyên quan trọng của hệ thống
• Chương trình phải nằm trong bộ nhớ trong để thực hiện
• Bộ nhớ được đặc trưng bởi kích thước và tốc độ truy nhập
• Bộ nhớ được phân cấp theo tốc độ truy nhập
Loại bộ nhớ Kích thước Tốc độ
Thanh ghi (Registers)
Cache trên VXL
Cache mức 2
Bộ nhớ chính
Bộ nhớ lưu trữ (Disk)
Băng từ, đĩa quang
bytes
Kilo Bytes
KiloByte-MegaByte
MegaByte-GigaByte
GigaByte-Terabytes
Không giới hạn
Tốc độ CPU(ηs) 10
nano seconds
100 nanoseconds e
Micro-seconds
Mili-Seconds 10
Seconds
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.2 Bộ nhớ và chương trình
Phân cấp bộ nhớ


![os-lec19-ch03 trang 14](../assets/os-lec19-ch03/p0014.webp)


## Trang 15 — Bộ nhớ chính
<a id="p15"></a>

00000
00001
FFFFE
FFFFF
Memory
• Dùng lưu trữ dữ liệu và chương trình
• Là mảng các ô nhớ kiểu bytes, words
• Mỗi ô nhớ có một địa chỉ riêng
• Địa chỉ vật lý: địa chỉ x/hiện ở chân VXL
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.2 Bộ nhớ và chương trình
Bộ nhớ chính


![os-lec19-ch03 trang 15](../assets/os-lec19-ch03/p0015.webp)


## Trang 16 — Chương trình
<a id="p16"></a>

• Tồn tại trên thiết bị lưu trữ ngoài
• Là các file nhị phân thực thi được
• Vùng tham số file
• Lệnh máy (mã nhị phân),
• Vùng dữ liệu (biến toàn cục), . .
• Phải được đưa vào bộ nhớ trong và
được đặt trong một tiến trình để
thực hiện (tiến trình thực hiện
chương trình)
• Hàng đợi vào (input queue)
• Tập các tiến trình ở bộ nhớ
ngoài (thông thường: disk)
• Đợi để được đưa vào bộ nhớ
trong và thực hiên
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.2 Bộ nhớ và chương trình
Chương trình


![os-lec19-ch03 trang 16](../assets/os-lec19-ch03/p0016.webp)


## Trang 17 — Thực hiện chương trình
<a id="p17"></a>

• Nạp chương trình vào bộ nhớ
• Đọc và phân tích (dịch) file thực thi (VD file *.com, file *.exe)
• Xin vùng nhớ để nạp chương trình từ file trên đĩa
• Thiết lập các tham số, các thanh ghi tới giá trị thích hợp
• Thực thi chương trình
• CPU lấy các lệnh trong bộ nhớ tại vị trí được xác định bởi bộ đếm chương trình (Program counter)
• Cặp thanh ghi CS:IP với VXL họ Intel (Ví dụ : 80x86)
• CPU giải mã lệnh
• Có thể lấy thêm toán hạng từ bộ nhớ
• Thực hiện lệnh với toán hạng
• Nếu cần thiết, lưu kết quả vào bộ nhớ tại một địa chỉ xác định
• Thực hiện xong
• Giải phóng vùng không gian nhớ dành cho chương trình
• Vấn đề
• Chương trình có thể được nạp vào vị trí bất kỳ trong bộ nhớ
• Khi thực hiện chương trình sinh ra chuỗi địa chỉ bộ nhớ
• Truy nhập địa chỉ bộ nhớ như thế nào?
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.2 Bộ nhớ và chương trình
Thực hiện chương trình


![os-lec19-ch03 trang 17](../assets/os-lec19-ch03/p0017.webp)


## Trang 18 — •Ví dụ
<a id="p18"></a>

•Ví dụ
•Bộ nhớ và chương trình
•Liên kết địa chỉ
•Các cấu trúc chương trình
Chương 3 Quản lý bộ nhớ
1. Tổng quan


![os-lec19-ch03 trang 18](../assets/os-lec19-ch03/p0018.webp)


## Trang 19 — Các bước xử lý chương trình ứng dụng
<a id="p19"></a>

Bộ nhớ trong
Chươngtrình
nguồn
Dịch
Nạp
Chươngtrình
trong bộ nhớ
Cácmodul đối
tượng khác
Thư viện
hệ thống
Thư viện hệ
thống được
nạp động
20/ 96
Liên
kết
Modul
đối
tượng
Modul
thực hiện
Liên kết động
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.3 Liên kết địa chỉ
Các bước xử lý chương trình ứng dụng


![os-lec19-ch03 trang 19](../assets/os-lec19-ch03/p0019.webp)


## Trang 20 — Các kiểu địa chỉ
<a id="p20"></a>

• Địa chỉ biểu tượng (symbolic)
• Là tên của đối tượng trong chương trình nguồn
• Ví dụ: counter, x, y,...
• Địa chỉ tương đối
• Sinh ra từ địa chỉ biểu tượng trong giai đoạn dịch (compiler)
• Là vị trí tương đối của đối tượng kể từ đầu modul
• Byte thứ 10 kể từ đầu modul
• EB08 ⇒ JMP +08: Nhảy tới vị trí cách vị trí hiện tại 8 ô
• Địa chỉ tuyệt đối
• Sinh ra từ địa chỉ tương đối trong giai đoạn nạp chương trình thực thi vào bộ nhớ để thực hiện
• Với PC: địa chỉ tương đối <Seg :Ofs>→ Seg * 16+Ofs
• Là địa chỉ của đối tượng trong bộ nhớ vật lý-địa chỉ vật lý
• Ví dụ: JMP 010A⇒ Nhảy tới ô nhớ có vị trí 010Ah tại cùng đoạn mã lệnh (CS)
• Nếu CS=1555h, sẽ đi tới vị trí: 1555h*10h+010Ah =1560Ah
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.3 Liên kết địa chỉ
Các kiểu địa chỉ


![os-lec19-ch03 trang 20](../assets/os-lec19-ch03/p0020.webp)


## Trang 21 — Xác định địa chỉ
<a id="p21"></a>

Xác định địa chỉ câu lệnh và dữ liệu trong bộ nhớ có thể thực hiện tại các giai đoạn khác nhau khi xử lý chương trình ứng dụng
• Giai đoạn dịch:
• Sử dụng nếu biết chương trình sẽ nằm ở đâu trong bộ nhớ
• Khi dịch sẽ sinh ra mã (địa chỉ) tuyệt đối
• Phải dịch lại khi vị trí bắt đầu thay đổi
• Thời điểm nạp:
• Sử dụng khi không biết c/trình sẽ nằm ở đâu trong bộ nhớ
• Các đối tượng được dịch ra sẽ mang địa chỉ tương đối
• Xác định địa chỉ được hoãn lại tới khi khi nạp chương trình vào bộ nhớ
• Trong khi thực hiện:
• S/dụng khi các tiến trình có thể thay đổi vị trí trong khi t/hiện
• Xác định địa chỉ được hoãn lại tới khi thực thi chương trình
• Thường đòi hỏi trợ giúp từ phần cứng
• Được sử dụng trong nhiều hệ điều hành
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.3 Liên kết địa chỉ
Xác định địa chỉ


![os-lec19-ch03 trang 21](../assets/os-lec19-ch03/p0021.webp)


## Trang 22 — Địa chỉ vật lý-địa chỉ logic
<a id="p22"></a>

• Địa chỉ logic (địa chỉ ảo)
• Được sinh ra trong tiến trình, (CPU đưa ra)
• Được khối quản lý bộ nhớ (MMU) chuyển sang địa chỉ vật lý khi truy nhập tới đối tượng trong chương trình
• Địa chỉ vật lý
• Địa chỉ của một phần tử (byte/word) của bộ nhớ
• Tương ứng với địa chỉ logic được CPU đưa ra
• Chương trình làm việc với địa chỉ logic
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.3 Liên kết địa chỉ
Địa chỉ vật lý-địa chỉ logic


![os-lec19-ch03 trang 22](../assets/os-lec19-ch03/p0022.webp)


## Trang 23 — •Ví dụ
<a id="p23"></a>

•Ví dụ
•Bộ nhớ và chương trình
•Liên kết địa chỉ
•Các cấu trúc chương trình
Chương 3 Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình


![os-lec19-ch03 trang 23](../assets/os-lec19-ch03/p0023.webp)


## Trang 24 — ① Cấu trúc tuyến tính
<a id="p24"></a>

① Cấu trúc tuyến tính
② Cấu trúc nạp động
③ Cấu trúc liên kết động
④ Cấu trúc Overlays
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1. 4 Các cấu trúc chương trình


![os-lec19-ch03 trang 24](../assets/os-lec19-ch03/p0024.webp)


## Trang 25 — Cấu trúc tuyến tính
<a id="p25"></a>

M0
M1
M2
M3
Biên tập M0 M1 M2 M3
• Sau khi biên tập, các modul được tập hợp thành một chương trình hoàn thiện
• Chứa đầy đủ các thông tin để có thể thực hiện được
• Các biến trỏ ngoài đã thay bằng giá trị cụ thể
• Để thực hiện, chỉ cần định vị 1 lần trong bộ nhớ
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc tuyến tính


![os-lec19-ch03 trang 25](../assets/os-lec19-ch03/p0025.webp)


## Trang 26 — • Ưu điểm • Đơn giản, dễ tổ chức biên tập và định vị chương trình • Thời gian thực hiện nhanh
<a id="p26"></a>

• Ưu điểm
• Đơn giản, dễ tổ chức biên tập và định vị chương trình
• Thời gian thực hiện nhanh
• Tính lưu động cao
• Nhược điểm
• Lãng phí bộ nhớ
• Không phải toàn bộ chương trình đều cần thiết cho thực hiện chương trình
• Không thực hiện được chương trình có kích thước lớn hơn kích thước bộ nhớ vật lý
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc tuyến tính


![os-lec19-ch03 trang 26](../assets/os-lec19-ch03/p0026.webp)


## Trang 27 — Cấu trúc nạp động
<a id="p27"></a>

M0
M1
M2
M3
Hệđiềuhành
• Mỗi modul được biên tập riêng
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc nạp động


![os-lec19-ch03 trang 27](../assets/os-lec19-ch03/p0027.webp)


## Trang 28 — Cấu trúc nạp động
<a id="p28"></a>

M0
M1
M2
M3
Hệđiềuhành
M0
• Mỗi modul được biên tập riêng
• Khi thực hiện, hệ thống sẽ định vị modul gốc
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc nạp động


![os-lec19-ch03 trang 28](../assets/os-lec19-ch03/p0028.webp)


## Trang 29 — Cấu trúc nạp động
<a id="p29"></a>

M0
M1
M2
M3
Hệđiềuhành
M0
M1
• Mỗi modul được biên tập riêng
• Khi thực hiện, hệ thống sẽ định vị modul gốc
• Cần tới modul nào sẽ xin bộ nhớ và giải nạp modul vào
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc nạp động


![os-lec19-ch03 trang 29](../assets/os-lec19-ch03/p0029.webp)


## Trang 30 — Cấu trúc nạp động
<a id="p30"></a>

M0
M1
M2
M3
Hệđiềuhành
M0
M1
M2
• Mỗi modul được biên tập riêng
• Khi thực hiện, hệ thống sẽ định vị modul gốc
• Cần tới modul nào sẽ xin bộ nhớ và giải nạp modul vào
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc nạp động


![os-lec19-ch03 trang 30](../assets/os-lec19-ch03/p0030.webp)


## Trang 31 — Cấu trúc nạp động
<a id="p31"></a>

M0
M1
M2
M3
Hệđiềuhành
M0
M1
M2
• Mỗi modul được biên tập riêng
• Khi thực hiện, hệ thống sẽ định vị modul gốc
• Cần tới modul nào sẽ xin bộ nhớ và giải nạp modul vào
• Khi sử dụng xong một modul, hoặc khi thiếu vùng nhớ sẽ đưa nhưng modul không cần thiết ra ngoài
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc nạp động


![os-lec19-ch03 trang 31](../assets/os-lec19-ch03/p0031.webp)


## Trang 32 — Cấu trúc nạp động
<a id="p32"></a>

M0
M1
M2
M3
Hệđiềuhành
M0
M3
• Mỗi modul được biên tập riêng
• Khi thực hiện, hệ thống sẽ định vị modul gốc
• Cần tới modul nào sẽ xin bộ nhớ và giải nạp modul vào
• Khi sử dụng xong một modul, hoặc khi thiếu vùng nhớ sẽ đưa nhưng modul không cần thiết ra ngoài
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc nạp động


![os-lec19-ch03 trang 32](../assets/os-lec19-ch03/p0032.webp)


## Trang 33 — Ưu điểm • Có thể sử dụng vùng nhớ nhiều hơn phần dành cho chương trình
<a id="p33"></a>

Ưu điểm
• Có thể sử dụng vùng nhớ nhiều hơn phần dành cho chương trình
• Hiệu quả sử dụng bộ nhớ cao nếu quản lý tốt
Nhược điểm
• Tốc độ thực hiện chậm
• Sai lầm sẽ dẫn tới lãng phí bộ nhớ và tăng thời gian thực hiện
• Yêu cầu người sử dụng phải nạp và xóa các modul
• Người dùng phải nắm rõ hệ thống
• Giảm tính lưu động
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc nạp động


![os-lec19-ch03 trang 33](../assets/os-lec19-ch03/p0033.webp)


## Trang 34 — Cấu trúc liên kết động (DLL:Dynamic-link library)
<a id="p34"></a>

M
toto()
toto()
M
toto
• Các liên kết sẽ hoãn lại cho tới
khi thực hiện chương trình
• Một phần của đoạn mã (stub)
được sử dụng để tìm kiếm thủ
tục tương ứng trong thư viện
trong bộ nhớ
• Khi tìm thấy, stub sẽ được thay
thế với địa chỉ của thủ tục và
thực hiện thủ tục
• Hữu ích cho xây dựng thư viện
Hệ điều hành
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc liên kết động (DLL:Dynamic-link library)


![os-lec19-ch03 trang 34](../assets/os-lec19-ch03/p0034.webp)


## Trang 35 — •Modul được chia thành các mức •Mức 0 chứa modul gốc, nạp và định vị chương trình •Mức 1 chứa các Modul được gọi từ những modul ở mức 0
<a id="p35"></a>

• Modul được chia thành các mức
• Mức 0 chứa modul gốc, nạp và định vị chương trình
• Mức 1 chứa các Modul được gọi từ những modul ở mức 0 và không đồng thời tồn tại
• . . .
• Bộ nhớ cũng được chia thành mức ứng với mức chương trình
• Kích thước bằng kích thước của modul lớn nhất cùng mức
• Để có cấu trúc Overlay, cần cung cấp thêm các thông tin
• Chương trình bao nhiêu mức, mỗi mức gồm những modul nào
• Thông tin cung cấp lưu trong file (sơ đồ overlay)
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays


![os-lec19-ch03 trang 35](../assets/os-lec19-ch03/p0035.webp)


## Trang 36 — • Modul mức 0 được biên tập thành file thực thi riêng
<a id="p36"></a>

• Modul mức 0 được biên tập thành file thực thi riêng
• Khi thực hiện chương trình
• Nạp modul mức 0 như chương trình tuyến tính
• Cần tới modul khác, sẽ nạp modul vào mức bộ nhớ tương ứng
• Nếu có modul đồng mức tồn tại, đưa ra bên ngoài
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays


![os-lec19-ch03 trang 36](../assets/os-lec19-ch03/p0036.webp)


## Trang 37 — Cấu trúc Overlays
<a id="p37"></a>

Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays


![os-lec19-ch03 trang 37](../assets/os-lec19-ch03/p0037.webp)


## Trang 38 — Cấu trúc Overlays
<a id="p38"></a>

M0
80K
80K
120K
Bộ nhớ trong
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays


![os-lec19-ch03 trang 38](../assets/os-lec19-ch03/p0038.webp)


## Trang 39 — Cấu trúc Overlays
<a id="p39"></a>

M0
80K
M1
80K
120K
Bộ nhớ trong
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays


![os-lec19-ch03 trang 39](../assets/os-lec19-ch03/p0039.webp)


## Trang 40 — Cấu trúc Overlays
<a id="p40"></a>

M0
80K
M1
80K
M11
120K
Bộ nhớ trong
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays


![os-lec19-ch03 trang 40](../assets/os-lec19-ch03/p0040.webp)


## Trang 41 — Cấu trúc Overlays
<a id="p41"></a>

80K
80K
120K
M0
M1
M11
M11 Bộ nhớ trong
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays


![os-lec19-ch03 trang 41](../assets/os-lec19-ch03/p0041.webp)


## Trang 42 — Cấu trúc Overlays
<a id="p42"></a>

M0
80K
M1
80K
M12
120K
Bộ nhớ trong
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays


![os-lec19-ch03 trang 42](../assets/os-lec19-ch03/p0042.webp)


## Trang 43 — Cấu trúc Overlays
<a id="p43"></a>

80K
80K
120K
M0
M1
M12
M1 Bộ nhớ trong
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays


![os-lec19-ch03 trang 43](../assets/os-lec19-ch03/p0043.webp)


## Trang 44 — Cấu trúc Overlays
<a id="p44"></a>

M
1
M0
80K
M2
80K
M12
120K
Bộ nhớ trong
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays


![os-lec19-ch03 trang 44](../assets/os-lec19-ch03/p0044.webp)


## Trang 45 — • Cho phép chạy chương trình có kích thước lớn hơn kích thước HĐH dành cho • Yêu cầu người sử dụng cung cấp các thông tin phụ
<a id="p45"></a>

• Cho phép chạy chương trình có kích thước lớn hơn kích thước
HĐH dành cho
• Yêu cầu người sử dụng cung cấp các thông tin phụ
• Hiệu quả sử dụng phụ thuộc vào các thông tin được cung cấp
• Hiệu quả sử dụng bộ nhớ phụ thuộc cách tổ chức các modul trong chương trình
• Nếu tồn tại một modul có kích thước lớn hơn các modul khác cùng mức rất nhiều ⇒Hiệu quả giảm rõ rệt
• Quá trình nạp các modul là động, nhưng chương trình có tính chất tĩnh ⇒Không thay đổi trong các lần thực hiện
• Cung cấp thêm bộ nhớ tự do, hiệu quả vẫn không đổi
Chương 3: Quản lý bộ nhớ
1. Tổng quan
1.4 Các cấu trúc chương trình
Cấu trúc Overlays:Nhận xét


![os-lec19-ch03 trang 45](../assets/os-lec19-ch03/p0045.webp)


## Trang 46 — Kết luận
<a id="p46"></a>

Chương 3: Quản lý bộ nhớ
1. Tổng quan
Kết luận


![os-lec19-ch03 trang 46](../assets/os-lec19-ch03/p0046.webp)


## Trang 47 — Chương 3 Quản lý bộ nhớ
<a id="p47"></a>

①Tổng quan
②Các chiến lược quản lý bộ nhớ
③Bộ nhớ ảo
④Quản lý bộ nhớ trong VXL họ Intel
Chương 3 Quản lý bộ nhớ


![os-lec19-ch03 trang 47](../assets/os-lec19-ch03/p0047.webp)


## Trang 48 — •Chiến lược phân chương cố định
<a id="p48"></a>

•Chiến lược phân chương cố định
•Chiến lược phân chương động
•Chiến lược phân đoạn
•Chiến lược phân trang
•Chiến lược kết hợp phân đoạn-phân trang
Chương 3 Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ


![os-lec19-ch03 trang 48](../assets/os-lec19-ch03/p0048.webp)


## Trang 49 — Chương 3 Quản lý bộ nhớ 2. Các chiến lược quản lý bộ nhớ
<a id="p49"></a>

Chương 3 Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ


![os-lec19-ch03 trang 49](../assets/os-lec19-ch03/p0049.webp)


## Trang 50 — Nguyên tắc
<a id="p50"></a>

Hệ điều hành
Chương1
Chương2
Chương3
Process Size time
P1 120 20
P2 80 15
P3 70 5
P4 50 5
P5 140 12
Hàng đợi
• Bộ nhớ được chia thành n phần
• Mỗi phần gọi là một chương (partition)
• kích thước: không nhất thiết phải bằng nhau
• được sử dụng như một vùng nhớ độc lập
• Tại 1 thời điểm chỉ cho phép 1 chương trình tồn tại
• Các chương trình nằm trong vùng nhớ cho tới khi kết thúc
• Ví dụ: Xét hệ thống:
0
150
300
500
600
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.1 Chiến lược phân chương cố định
Nguyên tắc


![os-lec19-ch03 trang 50](../assets/os-lec19-ch03/p0050.webp)


## Trang 51 — Nhận xét
<a id="p51"></a>

• Đơn giản, dễ tổ chức bảo vệ
• Chương trình và vùng nhớ có một khóa bảo vệ
• So sánh 2 khóa với nhau khi nạp chương trình
• Giảm thời gian tìm kiếm
• Phải sao các modul điều khiển ra làm nhiều bản và lưu ở nhiều nơi
• Hệ số song song không thể vượt quá n
• Bị phân đoạn bộ nhớ
• Kích thước chương trình lớn hơn kích thước chương lớn nhất
• Tổng bộ nhớ tự do còn lớn, nhưng không dùng để nạp các chương trình khác
⇒Sửa lại cấu trúc chương, kết hợp một số chương kề nhau
• Áp dụng
• Thường dùng cho quản lý các đĩa dung lượng lớn
• Hệ điều hành OS/360 của IBM
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.1 Chiến lược phân chương cố định
Nhận xét


![os-lec19-ch03 trang 51](../assets/os-lec19-ch03/p0051.webp)


## Trang 52 — •Chiến lược phân chương cố định
<a id="p52"></a>

•Chiến lược phân chương cố định
•Chiến lược phân chương động
•Chiến lược phân đoạn
•Chiến lược phân trang
•Chiến lược kết hợp phân đoạn-phân trang
Chương 3 Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ


![os-lec19-ch03 trang 52](../assets/os-lec19-ch03/p0052.webp)


## Trang 53 — Nguyên tắc
<a id="p53"></a>

Chỉ có 1 danh sách quản lý bộ nhớ tự do
• Thời điểm ban đầu toàn bộ bộ nhớ là tự do với các tiến trình ⇒ vùng trống lớn nhất (hole)
• Khi 1 tiến trình yêu cầu bộ nhớ
• Tìm trong DS vùng trống một phần tử đủ lớn cho yêu cầu
• Nếu tìm thấy
• Vùng trống được chia thành 2 phần
• 1 phần cung cấp theo yêu cầu
• 1 phần trả lại danh sách vùng trống tự do
• Nếu không tìm thấy
• Phải chờ tới khi có được 1 vùng trống thỏa mãn
• Cho phép tiến trình khác trong hàng đợi thực hiện (nếu độ ưu tiên đảm bảo)
• Khi tiến trình kết thúc
• Vùng nhớ chiếm được trả về DS quản lý vùng trống tự do
• Kết hợp với các vùng trống khác liên kề nếu cần thiết
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Nguyên tắc


![os-lec19-ch03 trang 53](../assets/os-lec19-ch03/p0053.webp)


## Trang 54 — Bộ nhớ chính
<a id="p54"></a>

0
400
2560
Process Size time
P1 600 10
P2 1000 5
P3 300 20
P4 700 8
P5 500 15
File đợi
0
400
2560
?
Hệ điều hành Hệ điều hành
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Bộ nhớ chính


![os-lec19-ch03 trang 54](../assets/os-lec19-ch03/p0054.webp)


## Trang 55 — Cónhiềuchiếnlượclựachọnvùngtrốngchoyêucầu
<a id="p55"></a>

Cónhiềuchiếnlượclựachọnvùngtrốngchoyêucầu
FirstFit:Vùngtrốngđầutiênthỏamãn
BestFit:Vùngtrốngvừavặnnhất
WorstFit:Vùngtrốngkíchthướclớnnhất
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Chiến lược lựa chọn vùng trống tự do


![os-lec19-ch03 trang 55](../assets/os-lec19-ch03/p0055.webp)


## Trang 56 — Chiến lược lựa chọn vùng trống tự do
<a id="p56"></a>

• Giả sử các vùng bộ nhớ còn trống có kích thước
100K, 500K, 200K, 300K, and 600K (theo thứ tự),
• First-fit, Best-fit, and Worst-fit
Sẽ nạp các tiến trình 212K, 417K, 112K, and 426K như thế nào?
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Chiến lược lựa chọn vùng trống tự do


![os-lec19-ch03 trang 56](../assets/os-lec19-ch03/p0056.webp)


## Trang 57 — Nguyên tắc: Chia đôi liên tiếp vùng trống tự do cho tới khi thu được vùng trống nhỏ nhất thỏa mãn
<a id="p57"></a>

Nguyên tắc: Chia đôi liên tiếp vùng trống tự do cho tới khi thu được vùng trống nhỏ nhất thỏa mãn
Cung cấp cho yêu cầu n bytes
• Chia vùng trống tìm được thành 2 khối bằng nhau (gọi là buddies)
• Tiếp tục chia vùng trống phía trên thành 2 phần cho tới khi đạt vùng trống nhỏ nhất kích thước lớn hơn n
Ví dụ
• Vùng trống 16K Bytes
• Yêu cầu 735 Bytes
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation: Cung cấp nhớ


![os-lec19-ch03 trang 57](../assets/os-lec19-ch03/p0057.webp)


## Trang 58 — Buddy Allocation: Cung cấp nhớ
<a id="p58"></a>

• Hệ thống duy trì các danh sách vùng
trống kích thước 1, 2, . . . , 2^n bytes
• Với yêu cầu K, tìm phần tử nhỏ nhất
kích thước lớn hơn K
• Nếu phần tử nhỏ nhất lớn hơn 2K,
chia liên tiếp tới khi được vùng nhỏ
nhất kích thước lớn hơn K
• Nhận xét: Với bộ nhớ kích thước n,
cần duyệt log2
n danh sách ⇒ Nhanh
Ví dụ bộ nhớ 16K bytes
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation: Cung cấp nhớ


![os-lec19-ch03 trang 58](../assets/os-lec19-ch03/p0058.webp)


## Trang 59 — Buddy Allocation: Cung cấp nhớ
<a id="p59"></a>

• Hệ thống duy trì các danh sách vùng
trống kích thước 1, 2, . . . , 2^n bytes
• Với yêu cầu K, tìm phần tử nhỏ nhất
kích thước lớn hơn K
• Nếu phần tử nhỏ nhất lớn hơn 2K,
chia liên tiếp tới khi được vùng nhỏ
nhất kích thước lớn hơn K
• Nhận xét: Với bộ nhớ kích thước n,
cần duyệt log2
n danh sách ⇒ Nhanh
Ví dụ bộ nhớ 16K bytes
• Yêu cầu 735 bytes
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation: Cung cấp nhớ


![os-lec19-ch03 trang 59](../assets/os-lec19-ch03/p0059.webp)


## Trang 60 — Buddy Allocation: Cung cấp nhớ
<a id="p60"></a>

• Hệ thống duy trì các danh sách vùng
trống kích thước 1, 2, . . . , 2^n bytes
• Với yêu cầu K, tìm phần tử nhỏ nhất
kích thước lớn hơn K
• Nếu phần tử nhỏ nhất lớn hơn 2K,
chia liên tiếp tới khi được vùng nhỏ
nhất kích thước lớn hơn K
• Nhận xét: Với bộ nhớ kích thước n,
cần duyệt log2
n danh sách ⇒ Nhanh
Ví dụ bộ nhớ 16K bytes
• Yêu cầu 735 bytes
• Yêu cầu 1205 bytes
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation: Cung cấp nhớ


![os-lec19-ch03 trang 60](../assets/os-lec19-ch03/p0060.webp)


## Trang 61 — Buddy Allocation: Cung cấp nhớ
<a id="p61"></a>

• Hệ thống duy trì các danh sách vùng
trống kích thước 1, 2, . . . , 2^n bytes
• Với yêu cầu K, tìm phần tử nhỏ nhất
kích thước lớn hơn K
• Nếu phần tử nhỏ nhất lớn hơn 2K,
chia liên tiếp tới khi được vùng nhỏ
nhất kích thước lớn hơn K
• Nhận xét: Với bộ nhớ kích thước n,
cần duyệt log2
n danh sách ⇒ Nhanh
Ví dụ bộ nhớ 16K bytes
• Yêu cầu 735 bytes
• Yêu cầu 1205 bytes
• Yêu cầu 2010 bytes
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation: Cung cấp nhớ


![os-lec19-ch03 trang 61](../assets/os-lec19-ch03/p0061.webp)


## Trang 62 — Buddy Allocation : Thu hồi vùng nhớ
<a id="p62"></a>

• Có thể kết hợp 2 vùng kề nhau có
cùng kích thước
• Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ


![os-lec19-ch03 trang 62](../assets/os-lec19-ch03/p0062.webp)


## Trang 63 — Buddy Allocation : Thu hồi vùng nhớ
<a id="p63"></a>

• Có thể kết hợp 2 vùng kề nhau có
cùng kích thước
• Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
• Giải phóng vùng nhớ thứ nhất (1K)
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ


![os-lec19-ch03 trang 63](../assets/os-lec19-ch03/p0063.webp)


## Trang 64 — Buddy Allocation : Thu hồi vùng nhớ
<a id="p64"></a>

• Có thể kết hợp 2 vùng kề nhau có
cùng kích thước
• Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
• Giải phóng vùng nhớ thứ nhất (1K)
• Kết hợp 2 vùng 1K thành vùng 2K
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ


![os-lec19-ch03 trang 64](../assets/os-lec19-ch03/p0064.webp)


## Trang 65 — Buddy Allocation : Thu hồi vùng nhớ
<a id="p65"></a>

• Có thể kết hợp 2 vùng kề nhau có
cùng kích thước
• Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
• Giải phóng vùng nhớ thứ nhất (1K)
• Kết hợp 2 vùng 1K thành vùng 2K
• Giải phóng vùng nhớ thứ hai (2K)
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ


![os-lec19-ch03 trang 65](../assets/os-lec19-ch03/p0065.webp)


## Trang 66 — Buddy Allocation : Thu hồi vùng nhớ
<a id="p66"></a>

• Có thể kết hợp 2 vùng kề nhau có
cùng kích thước
• Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
• Giải phóng vùng nhớ thứ nhất (1K)
• Kết hợp 2 vùng 1K thành vùng 2K
• Giải phóng vùng nhớ thứ hai (2K)
• Kết hợp 2 vùng 2K thành vùng 4K
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ


![os-lec19-ch03 trang 66](../assets/os-lec19-ch03/p0066.webp)


## Trang 67 — Buddy Allocation : Thu hồi vùng nhớ
<a id="p67"></a>

• Có thể kết hợp 2 vùng kề nhau có
cùng kích thước
• Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
• Giải phóng vùng nhớ thứ nhất (1K)
• Kết hợp 2 vùng 1K thành vùng 2K
• Giải phóng vùng nhớ thứ hai (2K)
• Kết hợp 2 vùng 2K thành vùng 4K
• Giải phóng vùng nhớ thứ ba (2K)
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ


![os-lec19-ch03 trang 67](../assets/os-lec19-ch03/p0067.webp)


## Trang 68 — Buddy Allocation : Thu hồi vùng nhớ
<a id="p68"></a>

• Có thể kết hợp 2 vùng kề nhau có
cùng kích thước
• Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
• Giải phóng vùng nhớ thứ nhất (1K)
• Kết hợp 2 vùng 1K thành vùng 2K
• Giải phóng vùng nhớ thứ hai (2K)
• Kết hợp 2 vùng 2K thành vùng 4K
• Giải phóng vùng nhớ thứ ba (2K)
• Kết hợp 2 vùng 2K thành vùng 4K
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ


![os-lec19-ch03 trang 68](../assets/os-lec19-ch03/p0068.webp)


## Trang 69 — Buddy Allocation : Thu hồi vùng nhớ
<a id="p69"></a>

• Có thể kết hợp 2 vùng kề nhau có
cùng kích thước
• Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
• Giải phóng vùng nhớ thứ nhất (1K)
• Kết hợp 2 vùng 1K thành vùng 2K
• Giải phóng vùng nhớ thứ hai (2K)
• Kết hợp 2 vùng 2K thành vùng 4K
• Giải phóng vùng nhớ thứ ba (2K)
• Kết hợp 2 vùng 2K thành vùng 4K
• Kết hợp 2 vùng 4K thành vùng 8K
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ


![os-lec19-ch03 trang 69](../assets/os-lec19-ch03/p0069.webp)


## Trang 70 — Buddy Allocation : Thu hồi vùng nhớ
<a id="p70"></a>

• Có thể kết hợp 2 vùng kề nhau có
cùng kích thước
• Tiếp tục kết hợp liên tiếp cho tới khi tạo ra vùng trống lớn nhất có thể
Ví dụ
• Giải phóng vùng nhớ thứ nhất (1K)
• Kết hợp 2 vùng 1K thành vùng 2K
• Giải phóng vùng nhớ thứ hai (2K)
• Kết hợp 2 vùng 2K thành vùng 4K
• Giải phóng vùng nhớ thứ ba (2K)
• Kết hợp 2 vùng 2K thành vùng 4K
• Kết hợp 2 vùng 4K thành vùng 8K
• Kết hợp 2 vùng 8K thành vùng 16K
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ


![os-lec19-ch03 trang 70](../assets/os-lec19-ch03/p0070.webp)


## Trang 71 — Buddy Allocation : Thu hồi vùng nhớ
<a id="p71"></a>

Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Buddy Allocation : Thu hồi vùng nhớ
Địa chỉ của hai khối nhớ chỉ khác nhau ở bit thứ k.


![os-lec19-ch03 trang 71](../assets/os-lec19-ch03/p0071.webp)


## Trang 72 — Vấn đề bố trí lại bộ nhớ
<a id="p72"></a>

Sau một thời gian hoạt động, các vùng trống nằm rải rác khắp nơi gây ra hiện tượng thiếu bộ nhớ.
⇒Cần phải bố trí lại bộ nhớ
• Dịch chuyển các tiến trình
• Phương pháp tráo đổi (swapping)
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Vấn đề bố trí lại bộ nhớ


![os-lec19-ch03 trang 72](../assets/os-lec19-ch03/p0072.webp)


## Trang 73 — Vấn đề bố trí lại bộ nhớ
<a id="p73"></a>

• Dịch chuyển các tiến trình
• Vấn đề không đơn giản vì các đối tượng bên trong khi chuyển sang vị trí mới sẽ có địa chỉ khác
• Sử dụng thanh ghi dịch chuyển (relocation register) chứa giá trị bằng độ dịch chuyển của tiến trình
• Vấn đề lựa chọn phương pháp để chi phí nhỏ nhất
• tất cả về một phía ⇒ vùng trống lớn nhất
• Dịch chuyển để tạo ra ngay lập tức một vùng trống vừa vặn
• Phương pháp tráo đổi (swapping)
• Lựa chọn thời điểm dừng tiến trình đang thực hiện
• Đưa tiến trình và trạng thái tương ứng ra bên ngoài
• Giải phóng vùng nhớ để kết hợp với các phần tử liền kề
• Tái định vị vào vị trí cũ và khôi phục trạng thái cũ
• Dùng thanh ghi dịch chuyển nếu đưa vào vị trí khác
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động
Vấn đề bố trí lại bộ nhớ


![os-lec19-ch03 trang 73](../assets/os-lec19-ch03/p0073.webp)


## Trang 74 — Nhận xét
<a id="p74"></a>

• Không phải sao lưu modul điều khiển ra nhiều nơi
• Tăng/giảm hệ số song song tùy theo số lượng và kích thước chương trình
• Không thực hiện được chương trình có kích thước lớn hơn kích thước bộ nhớ vật lý
• Gây ra hiện tượng rác
• Bộ nhớ không được sử dụng, nhưng cũng không nằm trong DS quản lý bộ nhớ tự do
• Do lỗi hệ điều hành
• Do phần mềm phá hoại
• Gây ra hiện tượng phân đoạn ngoài
• Vùng nhớ tự do được quản lý đầy đủ, nhưng nằm rải rác nên không sử dụng được
• Gây ra hiện tượng phân đoạn trong
• Vùng nhớ dành cho chương trình nhưng không được chương trình sử dụng tới
Nhận xét
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.2 Chiến lược phân chương động


![os-lec19-ch03 trang 74](../assets/os-lec19-ch03/p0074.webp)


## Trang 75 — •Chiến lược phân chương cố định
<a id="p75"></a>

•Chiến lược phân chương cố định
•Chiến lược phân chương động
•Chiến lược phân đoạn
•Chiến lược phân trang
•Chiến lược kết hợp phân đoạn-phân trang
Chương 3 Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ


![os-lec19-ch03 trang 75](../assets/os-lec19-ch03/p0075.webp)


## Trang 76 — Chương trình
<a id="p76"></a>

• Chương trình thường gồm các modul
• 1 chương trình chính (main program)
• Tập các chương trình con
• Các biến, các cấu trúc dữ liệu,. . .
• Các modul, đối tượng trong c/trình được xác định bằng tên
• Hàm sqrt(), thủ tục printf() . . .
• x, y, counter, Buffer. . .
• Các p/tử trong modul được x/định theo độ lệch với vị trí đầu
• Câu lệnh thứ 10 của hàm sqrt(). . .
• Phần tử thứ 2 của mảng Buffer. . .
Chương trình được tổ chức như thế nào trong bộ nhớ?
• Stack nằm trên hay Data nằm trên trong bộ nhớ?
• Địa chỉ vật lý các đối tượng . . .?
⇒Không quan tâm
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
Chương trình


![os-lec19-ch03 trang 76](../assets/os-lec19-ch03/p0076.webp)


## Trang 77 — Quan điểm người dùng
<a id="p77"></a>

subroutines array
main program
data
stack
Không gian
địa chỉ logic
Khi đưa c/trình vào bộ nhớ để thực hiện
C/trình gồm nhiều đoạn khác nhau
• Mỗi đoạn là một khối logic, ứng với một modul
• Mã lệnh: main(), thủ tục, hàm. . .
• Dữ liệu: Đối tượng toàn cục, cục bộ
• Các đoạn khác: stack, mảng. . .
• Mỗi đoạn chiếm một vùng liên tục
• Có vị trí bắt đầu và kích thước
• Có thể nằm tại bất cứ đâu trong bộ nhớ
• Đối tượng trong đoạn được xác định bởi vị trí tương đối so với đầu đoạn
• Lệnh thứ 5 của chương trình chính
• Phần tử đầu tiên của stack. . .
• Vị trí các đối tượng trong bộ nhớ?
Quan điểm người dùng
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn


![os-lec19-ch03 trang 77](../assets/os-lec19-ch03/p0077.webp)


## Trang 78 — HĐH
<a id="p78"></a>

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
Ví dụ
Không gian
địa chỉ logic
Bộ nhớ
HĐH
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn


![os-lec19-ch03 trang 78](../assets/os-lec19-ch03/p0078.webp)


## Trang 79 — Ví dụ
<a id="p79"></a>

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
HĐH
Đoạn 0
Đoạn 3
1400
4300
Ví dụ
Không gian
địa chỉ logic
Bộ nhớ
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn


![os-lec19-ch03 trang 79](../assets/os-lec19-ch03/p0079.webp)


## Trang 80 — Ví dụ
<a id="p80"></a>

HĐH
Đoạn 0
1400
4300
Ví dụ
Bộ nhớ
Lệnh thứ 5
P/tử thứ 11
5x4
11x2
Đoạn 3
1420
4322
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn


![os-lec19-ch03 trang 80](../assets/os-lec19-ch03/p0080.webp)


## Trang 81 — Cấu trúc phân đoạn
<a id="p81"></a>

Mark Address Length
. . .
. . .
. . .
. . .
. . .
. . .
Cấu trúc phân đoạn
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
0
...
n
• Chương trình là tập hợp các đoạn (modul,segment)
• Tên đoạn (số hiệu đoạn), độ dài của đoạn
• Mỗi đoạn có thể được biên tập riêng.
• Dịch và biên tập chương trình tạo ra bảng quản lý đoạn
(SCB: Segement Control Block)
• Mỗi phần tử của bảng ứng với một đoạn của chương trình
• Dấu hiệu (Mark(0/1)): Đoạn đã tồn tại trong bộ nhớ
• Địa chỉ (Address): Vị trí cơ sở (base) của đoạn trong bộ nhớ
• Độ dài (Length): Độ dài của đoạn
• Địa chỉ truy nhập: tên (số hiệu) đoạn và độ lệch trong đoạn
Vấn đề: Chuyển đổi từ địa chỉ 2 chiều ⇒ địa chỉ một chiều


![os-lec19-ch03 trang 81](../assets/os-lec19-ch03/p0081.webp)


## Trang 82 — HĐH
<a id="p82"></a>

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
Ví dụ
Không gian
địa chỉ logic
Bộ nhớ
HĐH
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
M A L
0 - 1000
0 - 400
0 - 400
0 - 1100
0 - 1000
SCB


![os-lec19-ch03 trang 82](../assets/os-lec19-ch03/p0082.webp)


## Trang 83 — HĐH
<a id="p83"></a>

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
Ví dụ
Không gian
địa chỉ logic
Bộ nhớ
HĐH
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
M A L
1 1400 1000
1 6300 400
0 - 400
1 3200 1100
1 4700 1000
SCB
Đoạn 0
Đoạn 3
Đoạn 4
Đoạn 1
1400
2400
3200
4300
4700
5700
6300
6700


![os-lec19-ch03 trang 83](../assets/os-lec19-ch03/p0083.webp)


## Trang 84 — HĐH
<a id="p84"></a>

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
Ví dụ
Không gian
địa chỉ logic
Bộ nhớ
HĐH
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
M A L
1 1400 1000
1 6300 400
0 - 400
1 3200 1100
1 4700 1000
SCB
Đoạn 0
Đoạn 3
Đoạn 4
Đoạn 1
1400
2400
3200
4300
4700
5700
6300
6700
Địa chỉ <3,345> = ?
Đoạn 3 bắt đầu tại 3200
P/tử 345
Offset 345 3545


![os-lec19-ch03 trang 84](../assets/os-lec19-ch03/p0084.webp)


## Trang 85 — HĐH
<a id="p85"></a>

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
Ví dụ
Không gian
địa chỉ logic
Bộ nhớ
HĐH
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
M A L
1 1400 1000
1 6300 400
0 - 400
1 3200 1100
1 4700 1000
SCB
Đoạn 0
Đoạn 3
Đoạn 4
Đoạn 1
1400
2400
3200
4300
4700
5700
6300
6700
Địa chỉ <4,185> = ?
4885


![os-lec19-ch03 trang 85](../assets/os-lec19-ch03/p0085.webp)


## Trang 86 — HĐH
<a id="p86"></a>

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
Ví dụ
Không gian
địa chỉ logic
Bộ nhớ
HĐH
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
M A L
1 1400 1000
1 6300 400
0 - 400
1 3200 1100
1 4700 1000
SCB
Đoạn 0
Đoạn 3
Đoạn 4
Đoạn 1
1400
2400
3200
4300
4700
5700
6300
6700
Địa chỉ <2,120> = ?
Jmp <2:120>
Đoạn 2
2800


![os-lec19-ch03 trang 86](../assets/os-lec19-ch03/p0086.webp)


## Trang 87–89 — HĐH
<a id="p89"></a>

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
Ví dụ
Không gian
địa chỉ logic
Bộ nhớ
HĐH
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
M A L
1 1400 1000
1 6300 400
1 2800 400
1 3200 1100
1 4700 1000
SCB
Đoạn 0
Đoạn 3
Đoạn 4
Đoạn 1
1400
2400
3200
4300
4700
5700
6300
6700
Địa chỉ <2,450> = ?
Jmp <2:120>
Đoạn 2
2800
Lỗi truy nhập!


![os-lec19-ch03 trang 89](../assets/os-lec19-ch03/p0089.webp)


## Trang 90 — Chuyển đổi địa chỉ
<a id="p90"></a>

Chuyển đổi địa chỉ
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
• Khi thực hiện chương trình
• Bảng quản lý đoạn được nạp vào bộ nhớ
• STBR (Segment-table base register): Vị trí SCB trong bộ nhớ
• STLR (Segment-table length register): Số phần tử của SCB
• Truy nhập tới địa chỉ logic < s, d >
① s ≥ STLR : Lỗi
② STBR + s * K : Vị trí phần tử s trong SCB
③ Kiểm tra trường dấu hiệu M của phần tử SCBs
• M = 0: Đoạn s chưa tồn tại trong bộ nhớ ⇒ Lỗi truy nhập ⇒ HĐH phải nạp đoạn
• Xin vùng nhớ có kích thước được ghi trong trường L
• Tìm modul tương ứng ở bộ nhớ ngoài và nạp và định vị vào vùng nhớ xin được
• Sửa lại trường địa chỉ A và trường dấu hiệu M(M = 1)
• Truy nhập bộ nhớ như trường hợp không gặp lỗi truy nhập
• M = 1 :Đoạn s đã tồn tại trong bộ nhớ
• d ≥ Ls: Lỗi truy nhập (vượt quá kích thước đoạn)
• d + As: Địa chỉ vật lý cần tìm


![os-lec19-ch03 trang 90](../assets/os-lec19-ch03/p0090.webp)


## Trang 91 — Chuyển đổi địa chỉ: Sơ đồ truy nhập
<a id="p91"></a>

Chuyển đổi địa chỉ: Sơ đồ truy nhập
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn


![os-lec19-ch03 trang 91](../assets/os-lec19-ch03/p0091.webp)


## Trang 92 — Nhận xét: ưu điểm
<a id="p92"></a>

Tiến trình 1
Data
(Read only)
sqrt()
S0
S3
S0
Nhận xét: ưu điểm
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
• Sơ đồ nạp modul không cần sự tham gia của người sử dụng
• Dễ dàng thực hiện nhiệm vụ bảo vệ đoạn
• Kiểm tra lỗi truy nhập bộ nhớ
• Địa chỉ không hợp lệ :vươt quá kích thước đoạn
• Kiểm tra tính chất truy nhập
• Đoạn mã: chỉ đọc -> Viết vào đoạn mã: lỗi truy nhập
• Kiểm tra quyền truy nhập modul
• Thêm trường quyền truy nhập(user/system) vào SCB
• Cho phép sử dụng chung đoạn (VD Soạn thảo văn bản)
Tiến trình 2


![os-lec19-ch03 trang 92](../assets/os-lec19-ch03/p0092.webp)


## Trang 93 — Dùng chung đoạn : Vấn đề chính
<a id="p93"></a>

Dùng chung đoạn : Vấn đề chính
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
• Đoạn dùng chung phải cùng
số hiệu trong SCB
• Call (0, 120) ?
• Read (1, 245) ?
• Giải quyết bằng cách truy nhập
gián tiếp
• JMP + 08
• Thanh ghi đoạn chứa số
hiệu
đoạn (ES:BX)


![os-lec19-ch03 trang 93](../assets/os-lec19-ch03/p0093.webp)


## Trang 94 — Nhận xét : Nhược điểm
<a id="p94"></a>

Nhận xét : Nhược điểm
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.3 Chiến lược phân đoạn
• Hiệu quả sử dụng phụ thuộc vào cấu trúc chương trình
• Bị phân mảnh bộ nhớ
• Phân phối vùng nhớ theo các chiến lược first fit /best fit...
• Cần phải bố trí lại bộ nhớ (dịch chuyển, swapping)
• Có thể dựa vào bảng SCB
• M ← 0 : Đoạn chưa được nạp vào
• Vùng nhớ được xác định bởi A và L được trả về DS tự do
• Vấn đề lựa chọn modul cần đưa ra
• Đưa ra modul tồn tại lâu nhất
• Đưa ra modul có lần sử dụng cuối cách xa nhất
• Đưa ra modul có tần xuất sử dụng thấp nhất ⇒Cần phương tiên ghi lại số lần và thời điểm truy nhập đoạn
• Giải pháp: phân phối bộ nhớ theo các đoạn bằng nhau (page)?


![os-lec19-ch03 trang 94](../assets/os-lec19-ch03/p0094.webp)


## Trang 95 — •Chiến lược phân chương cố định
<a id="p95"></a>

•Chiến lược phân chương cố định
•Chiến lược phân chương động
•Chiến lược phân đoạn
•Chiến lược phân trang
•Chiến lược kết hợp phân đoạn-phân trang
Chương 3 Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ


![os-lec19-ch03 trang 95](../assets/os-lec19-ch03/p0095.webp)


## Trang 96–97 — Nguyên tắc
<a id="p97"></a>

Nguyên tắc
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
• Bộ nhớ vật lý được chia thành từng khối có kích thước bằng nhau:
trang vật lý (frames – khung trang)
• Trang vật lý được đánh số 0, 1, 2, . . . : địa chỉ vật lý của trang
• Trang được dùng làm đơn vị phân phối nhớ
• Bộ nhớ logic (chương trình) được chia thành từng trang có kích thước bằng trang vật lý: trang logic (pages)
• Khi thực hiện chương trình
• Nạp trang logic (từ bộ nhớ ngoài) vào trang vật lý
• Xây dựng một bảng quản lý trang (PCB: Page Control Block) dùng để xác định mối quan hệ giữa trang vật lý và trang logic
• Mỗi phần tử của PCB ứng với một trang chương trình
• Cho biết trang vật lý chứa trang logic tương ứng
• Ví dụ PCB[8] = 4 ⇒ ?
• Địa chỉ truy nhập được chia thành
• Số hiệu trang (p) : Chỉ số trong PCB để tìm đ/chỉ cơ sở trang
• Độ lệch trong trang (d): Kết hợp địa chỉ cơ sở của trang để tìm ra đ/chỉ vật lý


![os-lec19-ch03 trang 97](../assets/os-lec19-ch03/p0097.webp)


## Trang 98 — Ví dụ
<a id="p98"></a>

6
5
4
3
2
1
0
3
2
1
0 Trang0
Trang1
Trang2
Trang3
Ví dụ
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
7
Bộ nhớ logic
Bộ nhớ vật lý
2
1
6
5
0
1
2
3
PCB
Trang 0


![os-lec19-ch03 trang 98](../assets/os-lec19-ch03/p0098.webp)


## Trang 99 — Ví dụ
<a id="p99"></a>

6
5
4
3
2
1
0
3
2
1
0 Trang0
Trang1
Trang2
Trang3
Ví dụ
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
7
Bộ nhớ logic
Bộ nhớ vật lý
2
1
6
5
0
1
2
3
PCB
Trang 1


![os-lec19-ch03 trang 99](../assets/os-lec19-ch03/p0099.webp)


## Trang 100 — Ví dụ
<a id="p100"></a>

6
5
4
3
2
1
0
3
2
1
0 Trang0
Trang1
Trang2
Trang3
Ví dụ
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
7
Bộ nhớ logic
Bộ nhớ vật lý
2
1
6
5
0
1
2
3
PCB
Trang 2


![os-lec19-ch03 trang 100](../assets/os-lec19-ch03/p0100.webp)


## Trang 101 — Ví dụ
<a id="p101"></a>

6
5
4
3
2
1
0
3
2
1
0 Trang0
Trang1
Trang2
Trang3
Ví dụ
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
7
Bộ nhớ logic
Bộ nhớ vật lý
2
1
6
5
0
1
2
3
PCB
Trang 3


![os-lec19-ch03 trang 101](../assets/os-lec19-ch03/p0101.webp)


## Trang 102 — Ghi chú
<a id="p102"></a>

Ghi chú
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
• Dung lượng trang luôn là lũy thừa của 2
• Cho phép ghép giữa số hiệu trang vật lý và độ lệch trong trang
• Ví dụ: Bộ nhớ n bit, kích thước trang 2^k số hiệu trang độ lệch
• Không cần thiết nạp toàn bộ trang logic vào
• Số trang vật lý phụ thuộc k/thước bộ nhớ, số trang logic tùy ý
• PCB cần trường dấu hiệu (Mark) cho biết trang đã được nạp vào bộ nhớ chưa
• M = 0 Trang chưa tồn tại
• M = 1 Trang đã được đưa vào bộ nhớ vật lý
• Phân biệt chiến lược phân trang - phân đoạn
• Chiến lược phân đoạn
• Các modul phụ thuộc cấu trúc logic của chương trình
• Chiến lược phân trang
• Các khối có kích thước độc lập kích thước chương trình
• Kích thước khối phụ thuộc phần cứng (VD: 2^9 → 2^13 bytes) n − k k


![os-lec19-ch03 trang 102](../assets/os-lec19-ch03/p0102.webp)


## Trang 103 — Ví dụ
<a id="p103"></a>

Ví dụ
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Bộ nhớ vật lý
2
1
6
5
0
1
2
3
PCB
Bộ nhớ logic
Truy nhập địa chỉ logic [ 6 ] ?
Địa chỉ [ 6 ]: Trang 1, độ lệch 2
Địa chỉ <1,2> = 6*4 + 2 = 26 (624
)
g
g


![os-lec19-ch03 trang 103](../assets/os-lec19-ch03/p0103.webp)


## Trang 104 — Thực hiện chương trình → Nạp chương trình vào bộ nhớ
<a id="p104"></a>

Thực hiện chương trình → Nạp chương trình vào bộ nhớ
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
• Nếu đủ trang vật lý tự do ⇒ nạp toàn bộ
• Nếu không đủ trang vật lý tự do ⇒ nạp từng phần


![os-lec19-ch03 trang 104](../assets/os-lec19-ch03/p0104.webp)


## Trang 105 — Thực hiện chương trình → Truy nhập bộ nhớ
<a id="p105"></a>

Thực hiện chương trình → Truy nhập bộ nhớ
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
• Nạp chương trình
• Xây dựng bảng quản lý trang và luôn giữ trong bộ nhớ
• PTBR (Page-table base register) trỏ tới PCB.
• PTLR(Page-table length register) kích thước PCB.
• Thực hiện truy nhập
• Địa chỉ truy nhập được chia thành dạng <p, d>
• PTBR + p ∗ K : Địa chỉ phần tử p của PCB trong bộ nhớ
• K Kích thước 1 phần tử của PCB
• Kiểm tra Mp
• Mp = 0 : Lỗi trang, sinh một ngắt để tiến hành nạp trang
• Xin trang vật lý tự do (Hết trang tự do?)
• Tìm kiếm trang logic ở bộ nhớ ngoài và nạp trang
• Sửa lại trường địa chỉ A và dấu hiệu M
• Mp = 1 : Trang đã tồn tại,
• Lấy Ap ghép với d ra địa chỉ cần tìm


![os-lec19-ch03 trang 105](../assets/os-lec19-ch03/p0105.webp)


## Trang 106 — Chuyển đổi địa chỉ: Sơ đồ truy nhập
<a id="p106"></a>

65/ 96
Chuyển đổi địa chỉ: Sơ đồ truy nhập
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang


![os-lec19-ch03 trang 106](../assets/os-lec19-ch03/p0106.webp)


## Trang 107 — Nạp trang và thay thế trang
<a id="p107"></a>

Nạp trang và thay thế trang
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
• Nhận xét
• Số trang vật lý dành cho chương trình lớn
• Thực hiện nhanh nhưng hệ số song song giảm
• Số trang vật lý dành cho chương trình bé
• Hệ số song song cao nhưng thực hiện chậm do hay thiếu trang
⇒ Hiệu quả phụ thuộc các chiến lược nạp trang và thay thế trang
• Các chiến lược nạp trang
• Nạp tất cả: Nạp toàn bộ chương trình
• Nạp trước: Dự báo trang cần thiết tiếp theo
• Nạp theo yêu cầu: Chỉ nạp khi cần thiết
• Các chiến lược thay thế trang
• FIFO First In First Out
• LRU Least Recently Used
• LFU Least Frequently Used
• . . .


![os-lec19-ch03 trang 107](../assets/os-lec19-ch03/p0107.webp)


## Trang 108 — Ưu điểm
<a id="p108"></a>

Ưu điểm
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
• Tăng tốc độ truy nhập
• Hai lần truy nhập bộ nhớ (vào PCB và vào địa chỉ cần tìm)
• Thực hiện phép ghép thay vì phép cộng
• Không tồn tại hiện tượng phân đoạn ngoài
• Hệ số song song cao
• Chỉ cần một vài trang của chương trình trong bộ nhớ
• Cho phép viết chương trình lớn tùy ý
• Dễ dàng thực hiện nhiệm vụ bảo vệ
• Địa chỉ truy nhập hợp lệ (vượt quá kích thước)
• Tính chất truy nhập (đọc/ghi)
• Quyền truy nhập (user/system)
• Cho phép sử dụng chung trang


![os-lec19-ch03 trang 108](../assets/os-lec19-ch03/p0108.webp)


## Trang 109 — Dùng chung trang : Soạn thảo văn bản
<a id="p109"></a>

Dùng chung trang : Soạn thảo văn bản
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
• Mỗi trang 50K
• 3 trang mã
• 1 trang dữ liệu
• 40 người dùng
• Không dùng chung
• Cần 8000K
• Dùng chung
• Chỉ cần 2150K


![os-lec19-ch03 trang 109](../assets/os-lec19-ch03/p0109.webp)


## Trang 110 — Dùng chung trang : Nguyên tắc
<a id="p110"></a>

Dùng chung trang : Nguyên tắc
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
• Cần thiết trong môi trường hoạt động có sự chia sẻ
• Giảm kích thước vùng nhớ cho tất cả các TT
• Phần mã dùng chung
• Chỉ 1 phiên bản chia sẻ giữa các TT trong bộ nhớ
• Ví dụ: Soạn thảo văn bản, chương trình dịch....
• Vấn đề: Mã dùng chung không đổi
• Trang dùng chung phải cùng vị trí trong không gian logic của tất cả TT⇒ Cùng số hiệu trong bảng quản lý trang
• Phần mã và dữ liệu riêng biệt
• Riêng biệt cho các TT
• Có thể nằm ở vị trí bất kỳ trong bộ nhớ logic của TT


![os-lec19-ch03 trang 110](../assets/os-lec19-ch03/p0110.webp)


## Trang 111 — Nhược điểm
<a id="p111"></a>

Nhược điểm
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
• Tồn tại hiện tượng phân đoạn trong
• Luôn xuất hiện ở trang cuối cùng
• Giảm hiện tượng phân đoạn trang bởi giảm kích thước trang ?
• Hay gặp lỗi trang
• Bảng quản lý trang lớn
• Đòi hỏi hỗ trợ của phần cứng
• Chi phí cho chiến lược phân trang lớn
• Khi chương trình lớn, bảng quản lý trang nhiều phần tử
• Chương trình 2^32, k/thước trang 2^12 -> PCB có 2^20 phần tử
• Tốn bộ nhớ lưu trữ PCB
• Giải quyết: Trang nhiều mức


![os-lec19-ch03 trang 111](../assets/os-lec19-ch03/p0111.webp)


## Trang 112 — Nguyên tắc: Bảng quản lý trang được phân trang Ví dụ trang 2 mức
<a id="p112"></a>

Trang nhiều mức
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
Nguyên tắc: Bảng quản lý trang được phân trang
Ví dụ trang 2 mức
• Máy 32 bít địa chỉ (2^32); trang kích thước 4K (2^12) được chia
• Số hiệu trang -20 bit
• Độ lệch trong trang -12 bit
• Bảng trang được phân trang. Số hiệu trang được chia thành
• Bảng trang ngoài (thư mục trang) - 10 bit
• Độ lệch trong một thư mục trang – 10 bit
• Địa chỉ truy nhập có dạng <p1
, p2
, d >


![os-lec19-ch03 trang 112](../assets/os-lec19-ch03/p0112.webp)


## Trang 113 — Trang nhiều mức: Ví dụ trang 2 mức
<a id="p113"></a>

Trang nhiều mức: Ví dụ trang 2 mức
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang


![os-lec19-ch03 trang 113](../assets/os-lec19-ch03/p0113.webp)


## Trang 114 — Trang nhiều mức: Truy nhập bộ nhớ
<a id="p114"></a>

Trang nhiều mức: Truy nhập bộ nhớ
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
• Khi thực hiện : Hệ thống nạp thư mục trang vào bộ nhớ
• Bảng trang và trang không sử dụng không cần nạp vào bộ nhớ
• Cần 3 lần truy nhập tới bộ nhớ
• Vấn đề: Với hệ thống 64 bit
• Trang 3, 4,... mức
• Cần 4, 5,... lần truy nhập bô nhớ ⇒ chậm
• Giải quyết: Bộ đệm chuyển hóa địa chỉ


![os-lec19-ch03 trang 114](../assets/os-lec19-ch03/p0114.webp)


## Trang 115 — Bộ đệm chuyển hóa địa chỉ
<a id="p115"></a>

Bộ đệm chuyển hóa địa chỉ
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2.4 Chiến lược phân trang
TLB: translation look-aside buffers
• Tập thanh ghi liên kết
(associative registers)
• Truy nhập song song
• Mỗi phần tử gồm
• Khóa: Page number
• Giá trị: Frame number
• TLB chứa đ/chỉ những
trang mới truy nhập
• Khi có y/cầu <p,d>
• Tìm p trong TLB
• Không có, tìm p trong
PCB rồi đưa < p, f >
vào TLB
98% truy nhập bộ nhớ được thực hiện qua TLB


![os-lec19-ch03 trang 115](../assets/os-lec19-ch03/p0115.webp)


## Trang 116 — •Chiến lược phân chương cố định
<a id="p116"></a>

•Chiến lược phân chương cố định
•Chiến lược phân chương động
•Chiến lược phân đoạn
•Chiến lược phân trang
•Chiến lược kết hợp phân đoạn-phân trang
Chương 3 Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ


![os-lec19-ch03 trang 116](../assets/os-lec19-ch03/p0116.webp)


## Trang 117 — • Chương trình được biên tập theo chế độ phân đoạn
<a id="p117"></a>

Nguyên tắc I
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2. 5 Chiến lược kết hợp phân đoạn-phân trang
• Chương trình được biên tập theo chế độ phân đoạn
• Tạo ra bảng quản lý đoạn SCB
• Mỗi phần tử của bảng quản lý đoạn ứng với 1 đoạn, gồm 3 trường M, A, L
• Mỗi đoạn được biên tập riêng theo chế độ phân trang
• Tạo ra bảng quản lý trang cho từng đoạn
• Địa chỉ truy nhập: bộ 3 < s, p, d >


![os-lec19-ch03 trang 117](../assets/os-lec19-ch03/p0117.webp)


## Trang 118 — • Địa chỉ truy nhập: bộ 3 < s, p, d > • Thực hiện truy nhập địa chỉ
<a id="p118"></a>

Nguyên tắc II
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2. 5 Chiến lược kết hợp phân đoạn-phân trang
• Địa chỉ truy nhập: bộ 3 < s, p, d >
• Thực hiện truy nhập địa chỉ
• STBR + s ⇒: địa chỉ phần tử s
• Kiểm tra trường dấu hiệu Ms, nạp PCBs nếu cần
• As + p ⇒ Địa chỉ phần tử p của PCBs
• Kiểm tra trường dấu hiệu Mp, nạp trang p nếu cần
• Ghép Ap với d ra được địa chỉ cần tìm
• Được sử dụng trong VXL Intel 80386, MULTICS . . .
• Quản lý bộ nhớ của VXL họ intel
• Chế độ thực
• Chế độ bảo vệ


![os-lec19-ch03 trang 118](../assets/os-lec19-ch03/p0118.webp)


## Trang 119 — Sơ đồ truy nhập bộ nhớ
<a id="p119"></a>

Sơ đồ truy nhập bộ nhớ
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2. 5 Chiến lược kết hợp phân đoạn-phân trang


![os-lec19-ch03 trang 119](../assets/os-lec19-ch03/p0119.webp)


## Trang 120 — Tổng kết
<a id="p120"></a>

Phân đoạn
M A L
0 − 2340
1 2140 5730
0 − 4264
0 − 1766
Bảng: SCB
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
Tổng kết
Chương 3: Quản lý bộ nhớ
2. Các chiến lược quản lý bộ nhớ
2. 5 Chiến lược kết hợp phân đoạn-phân trang
Kết hợp Phân đoạn – Phân trang


![os-lec19-ch03 trang 120](../assets/os-lec19-ch03/p0120.webp)


## Trang 121 — Chương 3 Quản lý bộ nhớ
<a id="p121"></a>

①Tổng quan
②Các chiến lược quản lý bộ nhớ
③Bộ nhớ ảo
④Quản lý bộ nhớ trong VXL họ Intel
Chương 3 Quản lý bộ nhớ


![os-lec19-ch03 trang 121](../assets/os-lec19-ch03/p0121.webp)


## Trang 122 — Chương 3: Quản lý bộ nhớ 3. Bộ nhớ ảo 3.1 Giới thiệu
<a id="p122"></a>

①Giới thiệu
②Các chiến lược đổi trang
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.1 Giới thiệu


![os-lec19-ch03 trang 122](../assets/os-lec19-ch03/p0122.webp)


## Trang 123 — Đặt vấn đề
<a id="p123"></a>

Đặt vấn đề
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.1 Giới thiệu
• Câu lệnh phải nằm trong bộ nhớ khi thực hiện !
• Toàn bộ chương trình phải nằm trong bộ nhớ ?
• Cấu trúc động; cấu trúc Overlays... : Nạp từng phần
• Đòi hỏi sự chú ý đặc biệt từ lập trình viên
⇒Không cần thiết
• Đoạn chương trình xử lý báo lỗi
• Lỗi ít xảy tra, ít được thực hiện
• Phần khai không dùng tới
• Khai báo ma trận 100x100, sử dụng 10x 10
• Thực hiện c/trình chỉ có 1 phần nằm trong bộ nhớ cho phép
• Viết chương trình trong không gian địa chỉ áo (virtual address space)
• lớn tùy ý
• Nhiều chương trình đồng thời tồn tại
⇒ tăng hiệu suất sử dụng CPU
• Giảm yêu cầu vào/ra cho việc nạp và hoán đổi chương trình
• Kích thước phần hoán đổi (swap) nhỏ hơn


![os-lec19-ch03 trang 123](../assets/os-lec19-ch03/p0123.webp)


## Trang 124 — • Không đủ bộ nhớ vật lý ?
<a id="p124"></a>

Khái niệm bộ nhớ ảo
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.1 Giới thiệu
• Không đủ bộ nhớ
vật lý ?


![os-lec19-ch03 trang 124](../assets/os-lec19-ch03/p0124.webp)


## Trang 125 — Khái niệm bộ nhớ ảo
<a id="p125"></a>

Khái niệm bộ nhớ ảo
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.1 Giới thiệu
• Dùng bộ nhớ thứ cấp
(HardDisk) lưu trữ
phần chương trình
chưa đưa vào bộ nhớ
vật lý
• Phân tách bộ nhớ logic
(của người dùng) với
bộ nhớ vật lý


![os-lec19-ch03 trang 125](../assets/os-lec19-ch03/p0125.webp)


## Trang 126 — Khái niệm bộ nhớ ảo
<a id="p126"></a>

Khái niệm bộ nhớ ảo
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.1 Giới thiệu
• VM ánh xạ địa chỉ
trong chương trình tới
địa chỉ vật lý
• Cho phép thể ánh xạ
vùng nhớ logic lớn vào
bộ nhớ vật lý nhỏ
• Cài đặt theo
• Phân trang
• Phân đoạn


![os-lec19-ch03 trang 126](../assets/os-lec19-ch03/p0126.webp)


## Trang 127 — Nạp từng phần của trang chương trình vào bộ nhớ
<a id="p127"></a>

Nạp từng phần của trang chương trình vào bộ nhớ
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.1 Giới thiệu
• Trang của tiến trình:
• bộ nhớ vật lý,
• một số trang
nằm trên đĩa(bộ
nhớ ảo)
• Biểu diễn nhờ sử
dụng 1 bit trong
bảng quản lý trang
• Khi yêu cầu trang,
đưa trang từ bộ nhớ
thứ cấp -> bộ nhớ vật
lý


![os-lec19-ch03 trang 127](../assets/os-lec19-ch03/p0127.webp)


## Trang 128 — Xử lý lỗi trang
<a id="p128"></a>

Xử lý lỗi trang
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.1 Giới thiệu
Nếu không có frames tự do, phải tiến hành đổi trang


![os-lec19-ch03 trang 128](../assets/os-lec19-ch03/p0128.webp)


## Trang 129 — Đổi trang
<a id="p129"></a>

Đổi trang
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.1 Giới thiệu
① Xác định vị trí trang
logic trên đĩa
② Lựa chọn trang vật
lý
• Ghi ra đĩa
• Sửa lại bit valid-
invalid
③ Nạp trang logic vào
trang vật lý được
chọn
④ Restart tiến trình


![os-lec19-ch03 trang 129](../assets/os-lec19-ch03/p0129.webp)


## Trang 130 — Chương 3: Quản lý bộ nhớ 3. Bộ nhớ ảo 3.2 Các chiến lược đổi trang
<a id="p130"></a>

①Giới thiệu
②Các chiến lược đổi trang
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.2 Các chiến lược đổi trang


![os-lec19-ch03 trang 130](../assets/os-lec19-ch03/p0130.webp)


## Trang 131 — • FIFO (First In First Out): Vào trước ra trước • OPT/MIN: Thuật toán thay thế trang tối ưu
<a id="p131"></a>

Các chiến lược
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.2 Các chiến lược đổi trang
• FIFO (First In First Out): Vào trước ra trước
• OPT/MIN: Thuật toán thay thế trang tối ưu
• LRU (Least Recently Used): Trang có lần sử dụng cuối cách đây lâu nhất
• LFU (Least Frequently used):Tần xuất sử dụng thấp nhất
• MFU (Most Frequently used): Tần xuất sử dụng cao nhất
• . . .


![os-lec19-ch03 trang 131](../assets/os-lec19-ch03/p0131.webp)


## Trang 132 — FIFO
<a id="p132"></a>

Ví dụ
FIFO
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.2 Các chiến lược đổi trang
Nhận xét
• Hiệu quả khi c/trình có cấu trúc tuyến tính.
• Kém hiểu quả khi c/trình theo nguyên tắc lập trình cấu trúc
• Đơn giản dễ thực hiện
• Dùng hàng đợi lưu các trang của chương trình trong bộ nhớ
• Chèn ở cuối hàng, Thay thế trang ở đầu hàng
• Tăng trang vật lý, không đảm bảo giảm số lần gặp lỗi trang
• Dãy truy nhập: 1 2 3 4 1 2 5 1 2 3 4 5
• 3 frames: 9 lỗi trang; 4 frames: 10 lỗi trang


![os-lec19-ch03 trang 132](../assets/os-lec19-ch03/p0132.webp)


## Trang 133 — OPT
<a id="p133"></a>

OPT
OPT
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.2 Các chiến lược đổi trang
Nguyên tắc: Đưa ra trang có lần sử dụng tiếp theo cách xa nhất
• Số lần gặp lỗi trang ít nhất
• Khó dự báo được diễn biến của chương trình


![os-lec19-ch03 trang 133](../assets/os-lec19-ch03/p0133.webp)


## Trang 134 — LRU
<a id="p134"></a>

L
✞
RU
LRU
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.2 Các chiến lược đổi trang
Nguyên tắc: Đưa ra trang có lần sử dụng cuối cách xa nhất
• Hiệu quả cho chiến lược thay thế trang
• Đảm bảo giảm số lỗi trang khi tăng số trang vật lý
• Tập các trang trong bộ nhớ có n frames luôn là tập con của các trang trong bộ nhớ có n + 1 frames
• Y/cầu sự trợ giúp kỹ thuật để chỉ ra thời điểm truy nhập cuối
• Cài đặt như thế nào?


![os-lec19-ch03 trang 134](../assets/os-lec19-ch03/p0134.webp)


## Trang 135 — LRU: Cài đặt
<a id="p135"></a>

LRU: Cài đặt
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.2 Các chiến lược đổi trang
• Bộ đếm
• Thêm 1 trường ghi thời điểm truy nhập vào mỗi phần tử của PCB
• Thêm vào khối điều khiển (C.U) đồng hồ/bộ đếm
• Khi có yêu cầu truy nhập trang
• Tăng bộ đếm
• Chép nội dung bộ đếm vào trường thời điểm truy nhập tại phần tử tương ứng trong PCB
• Cần có thủ tục cập nhật PCB (ghi vào trường thời điểm) và thủ tục tìm kiếm trang có giá trị trường thời điểm nhỏ nhất
• Hiện tượng tràn số !?
• Dãy số (Stack)
• Dùng dãy số ghi số trang
• Truy nhập tới một trang, cho phần tử tương ứng lên đầu dãy
• Thay thế trang: Phần tử cuối dãy
• Thường cài đặt dưới dạng DSLK 2 chiều
• 4 phép gán con trỏ ⇒ tốn thời gian


![os-lec19-ch03 trang 135](../assets/os-lec19-ch03/p0135.webp)


## Trang 136 — Thuật toán dựa trên bộ đếm
<a id="p136"></a>

Thuật toán dựa trên bộ đếm
Chương 3: Quản lý bộ nhớ
3. Bộ nhớ ảo
3.2 Các chiến lược đổi trang
Sử dụng bộ đếm (một trường của PCB) ghi nhận số lần truy nhập tới trang
• LFU: Trang có bộ đếm nhỏ nhất bị thay thế
• Trang truy nhập nhiều đến
• Trang quan trọng ⇒ hợp lý
• Trang khởi tạo, chỉ được dùng ở giai đoạn đầu ⇒ không hợp lý ⇒Dịch bộ đếm một bit (chia đôi) theo thời gian
• MFU: Trang có bộ đếm lớn nhất
• Trang có bộ đếm nhỏ nhất, vừa mới được nạp vào và vẫn chưa được sử dụng nhiều


![os-lec19-ch03 trang 136](../assets/os-lec19-ch03/p0136.webp)


## Trang 137 — Chương 3 Quản lý bộ nhớ
<a id="p137"></a>

①Tổng quan
②Các chiến lược quản lý bộ nhớ
③Bộ nhớ ảo
④Quản lý bộ nhớ trong VXL họ Intel
Chương 3 Quản lý bộ nhớ


![os-lec19-ch03 trang 137](../assets/os-lec19-ch03/p0137.webp)


## Trang 138 — Các chế độ
<a id="p138"></a>

Các chế độ
Chương 3: Quản lý bộ nhớ
4. Quản lý bộ nhớ trong vi xử lý họ Intel
• Intel 8086, 8088
• Chỉ có một chế độ quản lý: Chế độ thực (Real Mode)
• Quản lý vùng nhớ lên đến 1MB ( 20bit )
• Xác định địa chỉ ô nhớ bằng 2 giá trị 16 bit: Segment, Offset
• Thanh ghi đoạn: CS, SS, DS, ES,
• Thanh ghi độ lệch: IP, SP, BP...
• Địa chỉ vật lý: Seg SHL 4 + Ofs
• Intel 80286
• Chế độ thực, tương thích với 8086
• Chế độ bảo vệ (Protected mode),
• Sử dụng phương pháp phân đoạn
• Khai thác được bộ nhớ vật lý 16M (24bit )
• Intel 80386, Intel 80486, Pentium,..
• Chế độ thực, tương thích với 8086
• Chế độ bảo vệ :Kết hợp phân đoạn, phân trang
• Chế độ ảo (Virtual mode)
• Cho phép thực hiện mã 8086 trong chế độ bảo vệ


![os-lec19-ch03 trang 138](../assets/os-lec19-ch03/p0138.webp)


## Trang 139 — Chế độ bảo vệ trong Intel 386, 486, Pentium,..
<a id="p139"></a>

Chế độ bảo vệ trong Intel 386, 486, Pentium,..
Chương 3: Quản lý bộ nhớ
4. Quản lý bộ nhớ trong vi xử lý họ Intel


![os-lec19-ch03 trang 139](../assets/os-lec19-ch03/p0139.webp)


## Trang 140 — Kết luận
<a id="p140"></a>

2
Kết luận
Chương 3: Quản lý bộ nhớ
① Tổng quan
1. Ví dụ
2. Bộ nhớ và chương trình
3. Liên kết địa chỉ
4. Các cấu trúc chương trình
② Các chiến lược quản lý bộ nhớ
1. Chiến lược phân chương cố định
2. Chiến lược phân chương động
3. Chiến lược phân đoạn
4. Chiến lược phân trang
5. Chiến lược kết hợp phân đoạn-phân trang
③ Bộ nhớ ảo
1. Giới thiệu
2. Các chiến lược đổi trang
④ Quản lý bộ nhớ trong VXL họ Intel


![os-lec19-ch03 trang 140](../assets/os-lec19-ch03/p0140.webp)
