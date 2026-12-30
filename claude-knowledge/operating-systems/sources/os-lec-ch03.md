# IT3070-Three.pdf

- doc_id: `os-lec-ch03`
- nguồn: `operating-systems/lectures/IT3070-Three.pdf`
- loại: slides
- số trang: 325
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
1 / 123


![os-lec-ch03 trang 1](../assets/os-lec-ch03/p0001.webp)


## Trang 2 — Chương 3: Tài nguyên găng và Đồng bộ tiến trình
<a id="p2"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
CHƯƠNG 3
TÀI NGUYÊN GĂNG VÀ ĐỒNG BỘ TIẾN TRÌNH
2 / 123


![os-lec-ch03 trang 2](../assets/os-lec-ch03/p0002.webp)


## Trang 3 — Nội dung chính Khái niệm tài nguyên găng
<a id="p3"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
Nội dung chính
1 Khái niệm tài nguyên găng
2 Các công cụ điều độ cấp thấp
3 Công cụ điều độ cấp cao
4 Bế tắc
5 Xử lý bế tắc
3 / 123


![os-lec-ch03 trang 3](../assets/os-lec-ch03/p0003.webp)


## Trang 4
<a id="p4"></a>

(Nguồn: http://sedition.com/a/393)


![os-lec-ch03 trang 4](../assets/os-lec-ch03/p0004.webp)


## Trang 5
<a id="p5"></a>


![os-lec-ch03 trang 5](../assets/os-lec-ch03/p0005.webp)


## Trang 6 — Khái niệm tài nguyên găng Các công cụđiều độcấp thấp
<a id="p6"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
1 Khái niệm tài nguyên găng
1 Khái niệm tài nguyên găng
2 Các công cụ điều độ cấp thấp
3 Công cụ điều độ cấp cao
4 Bế tắc
5 Xử lý bế tắc
6 / 123


![os-lec-ch03 trang 6](../assets/os-lec-ch03/p0006.webp)


## Trang 7 — Ví dụ: Luồng song song
<a id="p7"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
1 Khái niệm tài nguyên găng
1.1 Giới thiệu
Ví dụ: Luồng song song
#include <windows.h>
#include <stdio.h>
int x = 0, y = 1;
void T1(){
while(1){ x = y + 1; printf("%4d", x); }
}
void T2(){
while(1){ y = 2; y = y * 2; }
}
int main(){
HANDLE h1, h2; DWORD ThreadId;
h1 = CreateThread(NULL,0,T1, NULL,0,&ThreadId);
h2 = CreateThread(NULL,0,T2, NULL,0,&ThreadId);
WaitForSingleObject(h1,INFINITE);
WaitForSingleObject(h2,INFINITE);
return 0;
}
7 / 123


![os-lec-ch03 trang 7](../assets/os-lec-ch03/p0007.webp)


## Trang 8 — Kết quả thực hiện
<a id="p8"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
1 Khái niệm tài nguyên găng
1.1 Giới thiệu
Kết quả thực hiện
8 / 123


![os-lec-ch03 trang 8](../assets/os-lec-ch03/p0008.webp)


## Trang 9–10 — Luồng song song Shared int y = 1 Thread T1 Thread T2 Thread T1 Thread T2 y ←2 x ←y+ 1
<a id="p10"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
1 Khái niệm tài nguyên găng
1.1 Giới thiệu
Luồng song song
Shared int y = 1
Thread T1 Thread T2
x ←y+ 1
y ←2
y ← y * 2
x = ?
t
Thread T1 Thread T2
y ←2
y ←y*2
t1
t2
x ←y+ 1
ta
x=2
9 / 123


![os-lec-ch03 trang 10](../assets/os-lec-ch03/p0010.webp)


## Trang 11 — Luồng song song Shared int y = 1 Thread T1 Thread T2 Thread T1 Thread T2 y ←2 x ←y+ 1
<a id="p11"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
1 Khái niệm tài nguyên găng
1.1 Giới thiệu
Luồng song song
Shared int y = 1
Thread T1 Thread T2
x ←y+ 1
y ←2
y ← y * 2
x = ?
t
Thread T1 Thread T2
y ←2
y ←y*2
t1
t2
x ←y+ 1
ta
x=3
9 / 123


![os-lec-ch03 trang 11](../assets/os-lec-ch03/p0011.webp)


## Trang 12–13 — Luồng song song Shared int y = 1 Thread T1 Thread T2 Thread T1 Thread T2 y ←2 x ←y+ 1
<a id="p13"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
1 Khái niệm tài nguyên găng
1.1 Giới thiệu
Luồng song song
Shared int y = 1
Thread T1 Thread T2
x ←y+ 1
y ←2
y ← y * 2
x = ?
Kết quả thực hiện các
luồng song song phụ
thuộc trật tự truy nhập
biến dùng chung giữa
chúng
t
Thread T1 Thread T2
y ←2
y ←y*2
t1
t2
x ←y+ 1
ta
x=5
9 / 123


![os-lec-ch03 trang 13](../assets/os-lec-ch03/p0013.webp)


## Trang 14 — Producer-Consumer
<a id="p14"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
1 Khái niệm tài nguyên găng
1.1 Giới thiệu
Producer-Consumer
Producer
while(1){
/*produce an item */
while(Counter==BUFFER_SIZE);
Buffer[IN] = nextProduced;
IN = (IN+1)%BUFFER_SIZE;
Counter++;
}
Consumer
while(1){
while(Counter == 0);
nextConsumed = Buffer[OUT];
OUT=(OUT+1)%BUFFER_SIZE;
Counter--;
/*consume the item*/
}
Nhận xét
Producer sản xuất một sản phẩm
Consumer tiêu thụ một sản phẩm
⇒Số sản phẩm còn trong Buffer không thay đổi
10 / 123


![os-lec-ch03 trang 14](../assets/os-lec-ch03/p0014.webp)


## Trang 15–22 — Producer-Consumer Counter++ Counter++ Counter−− Load R1, Counter
<a id="p22"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
1 Khái niệm tài nguyên găng
1.1 Giới thiệu
Producer-Consumer
Counter++
Load R1, Counter
Inc R1
Store Counter, R1
Counter−−
Load R2, Counter
Dec R2
Store Counter, R2
t
Counter++ Counter−−
Load R1,Counter
Load R2,Counter
Inc R1
R1 = 6
Dec R2
R2 = 4
Store Counter, R1
Store Counter, R2
Counter=4
11 / 123


![os-lec-ch03 trang 22](../assets/os-lec-ch03/p0022.webp)


## Trang 23–25 — Định nghĩa Tài nguyên Tất cả những gì cần thiết cho thực hiện tiến trình
<a id="p25"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
1 Khái niệm tài nguyên găng
1.1 Giới thiệu
Định nghĩa
Tài nguyên
Tất cả những gì cần thiết cho thực hiện tiến trình
Tài nguyên găng
Tài nguyên hạn chế về khả năng sử dụng chung
Cần đồng thời cho nhiều tiến trình
Tài nguyên găng có thể là thiết bị vật lý hay dữ liệu dùng chung
Vấn đề
Dùng chung tài nguyên găng có thể dẫn đến không đảm bảo tính toàn vẹn dữ liệu
⇒ Đòi hỏi cơ chế đồng bộ hóa các tiến trình
12 / 123


![os-lec-ch03 trang 25](../assets/os-lec-ch03/p0025.webp)


## Trang 26 — Tình trạng trong đó kết quảcủa việc nhiều tiến trình cùng truy nhập tới dữliệu phân chia phụthuộc vào trật tựcủa các truy nhập Làm cho chương trình không xác đị
<a id="p26"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
1 Khái niệm tài nguyên găng
1.1 Giới thiệu
Điều kiện cạnh tranh (Race condition)
Tình trạng trong đó kết quả của việc nhiều tiến trình cùng truy nhập tới dữ liệu phân chia phụ thuộc vào trật tự của các truy nhập
Làm cho chương trình không xác định
Ngăn ngừa điều kiện cạnh tranh được thực hiện bởi đồng bộ hóa (synchronize) các tiến trình thực hiện đồng thời
Chỉ một tiến trình truy nhập tới dữ liệu phân chia tại một thời điểm
Biến counter trong v/đề Producer-Consumer
Đoạn lệnh truy nhập tới dữ liệu phân chia trong các tiến trình phải thực hiện theo thứ tự xác định
VD Lệnh x←y+1 trong Thread T1 chỉ thực hiện khi cả 2 lệnh của Thread T2 đã thực hiện xong
13 / 123


![os-lec-ch03 trang 26](../assets/os-lec-ch03/p0026.webp)


## Trang 27 — Đoạn găng (chỗ hẹp) là đoạn chương trình sử dụng tài nguyên găng
<a id="p27"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
1 Khái niệm tài nguyên găng
1.2 Đọan găng và Bài toán đồng bộ tiến trình
Đoạn găng (Critical section)
Đoạn găng (chỗ hẹp) là đoạn chương trình sử dụng tài nguyên găng
Doạn chương trình thực hiện truy nhập và thao tác trên dữ liệu dùng chung
Khi có nhiều tiến trình sử dụng tài nguyên găng thì phải điều độ
Mục đích: đảm bảo không có quá một tiến trình nằm trong đoạn găng
14 / 123


![os-lec-ch03 trang 27](../assets/os-lec-ch03/p0027.webp)


## Trang 28 — Loại trừ lẫn nhau (Mutual Exclusion) Mỗi thời điểm, tài nguyên găng không phải phục vụ một số lượng tiến trình vượt quá khả năng của nó
<a id="p28"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
1 Khái niệm tài nguyên găng
1.2 Đọan găng và Bài toán đồng bộ tiến trình
Yêu cầu của chương trình điều độ
Loại trừ lẫn nhau (Mutual Exclusion) Mỗi thời điểm, tài nguyên găng không phải phục vụ một số lượng tiến trình vượt quá khả năng của nó
Một tiến trình đang thực hiện trong đoạn găng (sử dụng tài nguyên găng) ⇒ Không một tiến trình nào khác được quyền vào đoạn găng
Tiến triển (Progress) Tài nguyên găng còn khả năng phục vụ và tồn tại tiến trình muốn vào đoạn găng, thì tiến trình đó phải được sử dụng tài nguyên găng
Chờ đợi hữu hạn (Bounded Waiting) Nếu tài nguyên găng hết khả năng phục vụ và vẫn tồn tại tiến trình muốn vào đoạn găng, thì tiến trình đó phải được xếp hàng chờ đợi và sự chờ đợi là hữu hạn
15 / 123


![os-lec-ch03 trang 28](../assets/os-lec-ch03/p0028.webp)


## Trang 29 — Quy ước Có 2 tiến trình P1&P2 thực hiện đồng thời Các tiến trình dùng chung một tài nguyên găng Mỗi tiến trình đặt đoạn găng ởđầu, tiếp theo là phần còn lại
<a id="p29"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
1 Khái niệm tài nguyên găng
1.2 Đọan găng và Bài toán đồng bộ tiến trình
Quy ước
Có 2 tiến trình P1&P2 thực hiện đồng thời
Các tiến trình dùng chung một tài nguyên găng
Mỗi tiến trình đặt đoạn găng ở đầu, tiếp theo là phần còn lại
Tiến trình phải xin phép trước khi vào đoạn găng {phần vào}
Tiến trình khi thoát khỏi đoạn găng thực hiện {phần ra}
Cấu trúc tổng quát của một tiến trình
do{
Phần vào
{Đoạn găng của tiến trình}
Phần ra
{Phần còn lại của tiến trình}
}while(1);
16 / 123


![os-lec-ch03 trang 29](../assets/os-lec-ch03/p0029.webp)


## Trang 30 — Các công cụ cấp thấp
<a id="p30"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
1 Khái niệm tài nguyên găng
1.2 Đọan găng và Bài toán đồng bộ tiến trình
Phân loại các phương pháp đồng bộ
Các công cụ cấp thấp
Phương pháp khóa trong
Phương pháp kiểm tra và xác lập
Kỹ thuật đèn báo
Các công cụ cấp cao
Monitor
17 / 123


![os-lec-ch03 trang 30](../assets/os-lec-ch03/p0030.webp)


## Trang 31 — Khái niệm tài nguyên găng Các công cụđiều độcấp thấp
<a id="p31"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
1 Khái niệm tài nguyên găng
2 Các công cụ điều độ cấp thấp
3 Công cụ điều độ cấp cao
4 Bế tắc
5 Xử lý bế tắc
18 / 123


![os-lec-ch03 trang 31](../assets/os-lec-ch03/p0031.webp)


## Trang 32 — Các công cụđiều độcấp thấp Phương pháp khóa trong
<a id="p32"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.1 Phương pháp khóa trong
2 Các công cụ điều độ cấp thấp
Phương pháp khóa trong
Phương pháp kiểm tra và xác lập
Kỹ thuật đèn báo
Ví dụ về đồng bộ tiến trình
19 / 123


![os-lec-ch03 trang 32](../assets/os-lec-ch03/p0032.webp)


## Trang 33 — Nguyên tắc
<a id="p33"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.1 Phương pháp khóa trong
Nguyên tắc
Mỗi t/trình dùng một byte trong vùng nhớ chung làm khóa
Tiến trình vào đoạn găng, đóng khoá (byte khóa: true)
Tiến trình thoát khỏi đoạn găng, mở khóa (byte khóa: false)
Tiến trình muốn vào đoạn găng: kiểm tra khóa của tiến trình còn lại
Đang khóa ⇒ Đợi
Đang mở ⇒ Được quyền vào đoạn găng
20 / 123


![os-lec-ch03 trang 33](../assets/os-lec-ch03/p0033.webp)


## Trang 34 — Thuật toán điều độ Share var C1, C2 : Boolean // Các biến dùng chung làm khóa Khởi tạo C1 = C2 = false //Tài nguyên găng đang tự do
<a id="p34"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.1 Phương pháp khóa trong
Thuật toán điều độ
Share var C1, C2 : Boolean // Các biến dùng chung làm khóa
Khởi tạo C1 = C2 = false //Tài nguyên găng đang tự do
Process P1
do{
while(C2 == true);
C1 ← true;
{Đoạn găng của tiến trình P1}
C1 ← false;
{Phần còn lại của tiến trình P1}
}while(1);
Process P2
do{
while(C1 == true);
C2 ← true;
{Đoạn găng của tiến trình P2}
C2 ← false;
{Phần còn lại của tiến trình P2}
}while(1);
21 / 123


![os-lec-ch03 trang 34](../assets/os-lec-ch03/p0034.webp)


## Trang 35 — Thuật toán điều độ Share var C1, C2 : Boolean // Các biến dùng chung làm khóa Khởi tạo C1 = C2 = false //Tài nguyên găng đang tự do
<a id="p35"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.1 Phương pháp khóa trong
Thuật toán điều độ
Share var C1, C2 : Boolean // Các biến dùng chung làm khóa
Khởi tạo C1 = C2 = false //Tài nguyên găng đang tự do
Process P1
do{
C1 ← true;
while(C2 == true);
{Đoạn găng của tiến trình P1}
C1 ← false;
{Phần còn lại của tiến trình P1}
}while(1);
Process P2
do{
C2 ← true;
while(C1 == true);
{Đoạn găng của tiến trình P2}
C2 ← false;
{Phần còn lại của tiến trình P2}
}while(1);
21 / 123


![os-lec-ch03 trang 35](../assets/os-lec-ch03/p0035.webp)


## Trang 36–37 — Điều độ chưa hợp lý
<a id="p37"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.1 Phương pháp khóa trong
Nhận xét
Điều độ chưa hợp lý
Hai t/trình yêu cầu tài nguyên tại một thời điểm
Vấn đề loại trừ lẫn nhau (trường hợp 1)
Vấn đề tiến triển (trường hợp 2)
Nguyên nhân: Do tách rời giữa
Kiểm tra quyền vào đoạn găng
Xác lập quyền sử dụng tài nguyên găng
22 / 123


![os-lec-ch03 trang 37](../assets/os-lec-ch03/p0037.webp)


## Trang 38 — Thuật toán Dekker Sửdụng biến turn đểchỉra tiến trình được quyền ưu tiên Process P1 Process P2
<a id="p38"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.1 Phương pháp khóa trong
Thuật toán Dekker
Sử dụng biến turn để chỉ ra tiến trình được quyền ưu tiên
Process P1
do{
C1
← true;
while(C2==true){
if(turn == 2){
C1 ← false;
while(turn ==2);
C1
← true;
}
}
{Đoạn găng của tiến trình P1}
turn = 2;
C1
← false;
{Phần còn lại của tiến trình P1}
}while(1);
Process P2
do{
C2
← true;
while(C1==true){
if(turn == 1){
C2 ← false;
while(turn ==1);
C2
← true;
}
}
{Đoạn găng của tiến trình P2}
turn = 1;
C2
← false;
{Phần còn lại của tiến trình P2}
}while(1);
23 / 123


![os-lec-ch03 trang 38](../assets/os-lec-ch03/p0038.webp)


## Trang 39–40 — Nhận xét Điều độ hợp lý cho mọi trường hợp∗ Không đòi hỏi sự hỗ trợ đặc biệt của phần cứng nên có thể thực hiện bằng ngôn ngữ bất kỳ
<a id="p40"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.1 Phương pháp khóa trong
Nhận xét
Điều độ hợp lý cho mọi trường hợp∗
Không đòi hỏi sự hỗ trợ đặc biệt của phần cứng nên có thể thực hiện bằng ngôn ngữ bất kỳ
Quá phức tạp khi số tiến trình và số tài nguyên tăng lên
Phải chờ đợi tích cực (busy waiting) trước khi vào đoạn găng
Khi chờ đợi vẫn phải thực hiện kiểm tra quyền vào đoạn găng
Lãng phí thời gian của processor
∗Ghi chú: Thuật toán có thể thực hiện sai trong một số trường hợp
CPU cho phép thực hiện các lệnh không đúng trật tự
Chương trình dịch thực hiện tối ưu hóa khi sinh mã
Các mã bất biến bên trong vòng lặp được đưa ra ngoài
24 / 123


![os-lec-ch03 trang 40](../assets/os-lec-ch03/p0040.webp)


## Trang 41 — Các công cụđiều độcấp thấp Phương pháp khóa trong
<a id="p41"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.2 Phương pháp kiểm tra và xác lập (Test anh Set)
2 Các công cụ điều độ cấp thấp
Phương pháp khóa trong
Phương pháp kiểm tra và xác lập
Kỹ thuật đèn báo
Ví dụ về đồng bộ tiến trình
25 / 123


![os-lec-ch03 trang 41](../assets/os-lec-ch03/p0041.webp)


## Trang 42 — Nguyên tắc Sử dụng sự hỗ trợ từ phần cứng Phần cứng cung cấp các câu lệnh xử lý không tách rời
<a id="p42"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.2 Phương pháp kiểm tra và xác lập (Test anh Set)
Nguyên tắc
Sử dụng sự hỗ trợ từ phần cứng
Phần cứng cung cấp các câu lệnh xử lý không tách rời
Kiểm tra và thay đổi nội dung của một word
Boolean TestAndSet(VAR Boolean T) {
Boolean rv = T;
T = true;
return rv;
}
Hoán đổi nội dung của 2 word khác nhau
void Swap(VAR Boolean a, VAR Boolean b) {
Boolean temp = a;
a = b;
b = temp;
}
Xử lý không tách rời (atomically)
Khối lệnh không thể bị ngắt trong khi đang thực hiện
Được gọi đồng thời, sẽ được thực hiện theo thứ tự bất kỳ
26 / 123


![os-lec-ch03 trang 42](../assets/os-lec-ch03/p0042.webp)


## Trang 43 — Thuật toán với lệnh TestAndSet Biến dùng chung Boolean: Lock: trạng thái của tài nguyên: Khởi tạo: Lock = false ⇒Tài nguyên tựdo
<a id="p43"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.2 Phương pháp kiểm tra và xác lập (Test anh Set)
Thuật toán với lệnh TestAndSet
Biến dùng chung Boolean: Lock: trạng thái của tài nguyên:
Bị khóa (Lock=true)
Tự do (Lock=false)
Khởi tạo: Lock = false ⇒ Tài nguyên tự do
Thuật toán cho tiến trình Pi
do{
while(TestAndSet(Lock));
{Đoạn găng của tiến trình}
Lock = false;
{Phần còn lại của tiến trình}
}while(1);
27 / 123


![os-lec-ch03 trang 43](../assets/os-lec-ch03/p0043.webp)


## Trang 44 — Thuật toán với lệnh Swap Biến dùng chung Lock cho biết trạng thái tài nguyên Biến địa phương cho mỗi tiến trình: Key: Boolean Khởi tạo: Lock = false ⇒Tài nguyên
<a id="p44"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.2 Phương pháp kiểm tra và xác lập (Test anh Set)
Thuật toán với lệnh Swap
Biến dùng chung Lock cho biết trạng thái tài nguyên
Biến địa phương cho mỗi tiến trình: Key: Boolean
Khởi tạo: Lock = false ⇒ Tài nguyên tự do
Thuật toán cho tiến trình Pi
do{
key = true;
while(key == true)
swap(Lock, Key);
{Đoạn găng của tiến trình}
Lock = false;
{Phần còn lại của tiến trình}
}while(1);
28 / 123


![os-lec-ch03 trang 44](../assets/os-lec-ch03/p0044.webp)


## Trang 45 — Nhận xét Đơn giản, không phức tạp khi số tiến trình và số đoạn găng tăng lên
<a id="p45"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.2 Phương pháp kiểm tra và xác lập (Test anh Set)
Nhận xét
Đơn giản, không phức tạp khi số tiến trình và số đoạn găng tăng lên
Các tiến trình phải chờ đợi tích cực trước khi vào đoạn găng
Luôn kiểm tra xem tài nguyên găng đã được giải phóng chưa
⇒ Sử dụng Processor không hiệu quả
Không đảm bảo yêu cầu chờ đợi hữu hạn
Tiến trình được vào đoạn găng tiếp theo, sẽ phụ thuộc thời điểm giải phóng tài nguyên của tiến trình đang chiếm giữ
⇒ Cần khắc phục
29 / 123


![os-lec-ch03 trang 45](../assets/os-lec-ch03/p0045.webp)


## Trang 46 — Thuật toán cho nhiều tiến trình Nguyên tắc: Tiến trình khi ra khỏi đoạn găng sẽtìm tiến trình đang đợi đểtrao tài nguyên cho nó Dùng biến toàn cục Waiting[n] lư
<a id="p46"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.2 Phương pháp kiểm tra và xác lập (Test anh Set)
Thuật toán cho nhiều tiến trình
Nguyên tắc: Tiến trình khi ra khỏi đoạn găng sẽ tìm tiến trình đang đợi để trao tài nguyên cho nó
Dùng biến toàn cục Waiting[n] lưu trạng thái mỗi tiến trình
Sơ đồ cho tiến trình Pi
do{
Waiting[i] = true;
While(Waiting[i] && TestAndSet(Lock)) ;
Waiting[i] = False;
{Đoạn găng của tiến trình}
j = (i+1) % N;
while ( (j !=i) && (! Waiting[j])) j = (j+1) % N;
if (j == i) Lock = false;
else Waiting[j] = false;
{Phần còn lại của tiến trình}
}while(1);
30 / 123


![os-lec-ch03 trang 46](../assets/os-lec-ch03/p0046.webp)


## Trang 47 — Các công cụđiều độcấp thấp Phương pháp khóa trong
<a id="p47"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
2 Các công cụ điều độ cấp thấp
Phương pháp khóa trong
Phương pháp kiểm tra và xác lập
Kỹ thuật đèn báo
Ví dụ về đồng bộ tiến trình
31 / 123


![os-lec-ch03 trang 47](../assets/os-lec-ch03/p0047.webp)


## Trang 48 — Đèn báo (Semaphore) Là một biến nguyên S, khởi tạo bằng khảnăng phục vụcủa tài nguyên nó điều độ Chỉcó thểthay đổi giá trịbởi 2 thao tác cơ bản P và V
<a id="p48"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Đèn báo (Semaphore)
Là một biến nguyên S, khởi tạo bằng khả năng phục vụ của tài nguyên nó điều độ
Số tiến trình có thể phục vụ tại một thời điểm (VD 3 máy in)
Số đơn vị tài nguyên có sẵn (VD 10 chỗ trống trong buffer)
Chỉ có thể thay đổi giá trị bởi 2 thao tác cơ bản P và V
Thao tác P(S) (wait(S))
wait(S) {
while(S ≤ 0) no-op;
S − −;
}
Thao tác V(S) (signal(S))
signal(S) {
S + +;
}
Các thao tác P(S) và V(S) xử lý không tách rời
Đèn báo là công cụ điều độ tổng quát
32 / 123


![os-lec-ch03 trang 48](../assets/os-lec-ch03/p0048.webp)


## Trang 49 — Sử dụng đèn báo I Điều độ nhiều tiến trình qua đoạn găng
<a id="p49"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Sử dụng đèn báo I
Điều độ nhiều tiến trình qua đoạn găng
Sử dụng biến dùng chung S kiểu Semaphore
Khởi tạo S bằng 1
Thuật toán cho tiến trình Pi
do{
wait(S);
{Đoạn găng của tiến trình}
signal(S)
{Phần còn lại của tiến trình}
}while(1);
33 / 123


![os-lec-ch03 trang 49](../assets/os-lec-ch03/p0049.webp)


## Trang 50 — Sử dụng đèn báo II Điều độ thứ tự thực hiện bên trong các tiến trình
<a id="p50"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Sử dụng đèn báo II
Điều độ thứ tự thực hiện bên trong các tiến trình
Hai tiến trình P1 và P2 thực hiện đồng thời
P1
chứa lệnh S1
, P2
chứa lệnh S2
.
Yêu cầu S2
được thực hiện chỉ khi S1
thực hiện xong
Sử dụng đèn báo S được khởi tạo giá trị 0
Đoạn mã cho P1 và P2
P1
P2
Phần đầu Phần đầu
S1 Wait(S)
Signal(S) S2
Phần cuối Phần cuối
34 / 123


![os-lec-ch03 trang 50](../assets/os-lec-ch03/p0050.webp)


## Trang 51–53 — Hủy bỏchờđợi tích cực Sửdụng 2 thao tác đơn giản block() Ngừng tạm thời tiến trình đang thực hiện wakeup(P) Thực hiện tiếp t/trình P dừng bởi lệnh block() Khi t
<a id="p53"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Hủy bỏ chờ đợi tích cực
Sử dụng 2 thao tác đơn giản
block() Ngừng tạm thời tiến trình đang thực hiện wakeup(P) Thực hiện tiếp t/trình P dừng bởi lệnh block()
Khi tiến trình gọi P(S) và đèn báo S không dương
Tiến trình phải dừng bởi gọi tới câu lệnh block()
Lệnh block() đặt tiến trình vào hàng đợi gắn với đèn báo S
Hệ thống lấy lại CPU giao cho tiến trình khác (điều phối CPU)
Tiến trình chuyển sang trạng thái chờ đợi (waiting)
Tiến trình nằm trong hàng đợi đến khi tiến trình khác thực hiện thao tác V(S) trên cùng đèn báo S
Tiến trình đưa ra lời gọi V(S)
Lấy một tiến trình trong hàng đợi ra (nếu có)
Chuyển tiến trình lấy ra từ trạng thái chờ đợi sang trạng thái sẵn sàng và đặt lên hàng đợi sẵn sàng bởi gọi tới wakeup(P)
Tiến trình mới sẵn sàng có thể trưng dụng CPU từ tiến trình đang thực hiên nếu thuật toán điều phối CPU cho phép
35 / 123


![os-lec-ch03 trang 53](../assets/os-lec-ch03/p0053.webp)


## Trang 54 — Cài đặt đèn báo Semaphore S
<a id="p54"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Cài đặt đèn báo
Semaphore S
typedef struct{
int value;
struct process * Ptr;
}Semaphore;
P(S)/Wait(S)
void P(Semaphore S) {
S.value−−;
if(S.value < 0) {
Thêm tiên trình vào S.Ptr
block();
}
}
V(S)/Signal(S)/
void V(Semaphore S) {
S.value++;
if(S.value ≤ 0) {
Lấy ra tiến trình P từ S.Ptr
wakeup(P);
}
}
36 / 123


![os-lec-ch03 trang 54](../assets/os-lec-ch03/p0054.webp)


## Trang 55–56 — Ví dụđiều độ running P1 →P(S)
<a id="p56"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Ví dụ điều độ
P1
P2
P3
t
Semaphore S
running
running
running
S.value = 0
S.Ptr NULL
P1 →P(S)
37 / 123


![os-lec-ch03 trang 56](../assets/os-lec-ch03/p0056.webp)


## Trang 57–58 — Ví dụđiều độ running P1 →P(S)
<a id="p58"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Ví dụ điều độ
P1
P2
P3
t
Semaphore S
running
block
block
S.value = -2
S.Ptr PCB2 PCB3
P1 →P(S)
P2 →P(S)
P3 →P(S)
37 / 123


![os-lec-ch03 trang 58](../assets/os-lec-ch03/p0058.webp)


## Trang 59 — Ví dụđiều độ running P1 →P(S) P1 →V(S)
<a id="p59"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Ví dụ điều độ
P1
P2
P3
t
Semaphore S
running
running
block
S.value = -1
S.Ptr PCB3
P1 →P(S)
P2 →P(S)
P3 →P(S)
P1 →V(S)
37 / 123


![os-lec-ch03 trang 59](../assets/os-lec-ch03/p0059.webp)


## Trang 60–61 — Ví dụđiều độ running P1 →P(S) P1 →V(S)
<a id="p61"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Ví dụ điều độ
P1
P2
P3
t
Semaphore S
running
running
running
S.value = 1
S.Ptr NULL
P1 →P(S)
P2 →P(S)
P3 →P(S)
P1 →V(S)
P2 →V(S)
P3 →V(S)
37 / 123


![os-lec-ch03 trang 61](../assets/os-lec-ch03/p0061.webp)


## Trang 62–68 — Nhận xét Dễdàng áp dụng cho các hệthống phức tạp Không tồn tại hiện tượng chờđợi tích cực Hiệu quảsửdụng phụthuộc vào người dùng P(S) V(S) P(S)
<a id="p68"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Nhận xét
Dễ dàng áp dụng cho các hệ thống phức tạp
Không tồn tại hiện tượng chờ đợi tích cực
Hiệu quả sử dụng phụ thuộc vào người dùng
P(S)
{Đoạn găng}
V(S)
Điều độ đúng
V(S)
{Đoạn găng}
P(S)
Nhầm vị trí
P(S)
{Đoạn găng}
P(S)
Nhầm lệnh
Các phép xử lý P(S) và V(S) là không phân chia được
⇒bản thân P(S) và V(S) cũng là 2 tài nguyên găng
⇒Cũng cần điều độ.
Hệ thống một VXL: Cấm ngắt khi thực hiện wait(), signal()
Hệ thống nhiều vi xử lý
Không thể cấm ngắt trên VXL khác
Có thể dùng phương pháp khoa trong ⇒ Hiện tượng chờ đợi tích cực, nhưng thời gian chờ đợi ngắn (10 lệnh)
38 / 123


![os-lec-ch03 trang 68](../assets/os-lec-ch03/p0068.webp)


## Trang 69 — Đối tượng Semaphore trong WIN32 API CreateSemaphore(. . .) : Tạo một Semaphore
<a id="p69"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Đối tượng Semaphore trong WIN32 API
CreateSemaphore(. . .) : Tạo một Semaphore
LPSECURITY_ATTRIBUTES lpSemaphoreAttributes
⇒ Trỏ tới cấu trúc an ninh, thẻ trả về được kế thừa?
LONG InitialCount ⇒ Giá trị khởi tạo cho Semaphore
LONG MaximumCount ⇒ Giá trị lớn nhất của Semaphore
LPCTSTR lpName ⇒ Tên của Semaphore
Ví dụ CreateSemaphore(NULL,0,1,NULL);
Trả về thẻ (HANDLE) của đối tượng Semaphore hoặc NULL
WaitForSingleObject(HANDLE h, DWORD time)
Giá trị Semaphore sẽ giảm đi 1.
ReleaseSemaphore (. . .)
HANDLE hSemaphore ⇒ Thẻ của đối tượng Semaphore
LONG lReleaseCount ⇒ Giá trị được tăng lên,
LPLONG lpPreviousCount ⇒ Giá trị trước đó
Ví dụ: ReleaseSemaphore(S, 1, NULL);
39 / 123


![os-lec-ch03 trang 69](../assets/os-lec-ch03/p0069.webp)


## Trang 70 — Ví dụ1 #include <windows.h> #include <stdio.h> int x = 0, y = 1; HANDLE S1, S2; void T1();
<a id="p70"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Ví dụ 1
#include <windows.h>
#include <stdio.h>
int x = 0, y = 1;
HANDLE S1, S2;
void T1();
void T2();
int main(){
HANDLE h1, h2;
DWORD ThreadId;
S1 = CreateSemaphore( NULL,0, 1,NULL);
S2 = CreateSemaphore( NULL,0, 1,NULL);
h1 = CreateThread(NULL,0,T1, NULL,0,&ThreadId);
h2 = CreateThread(NULL,0,T2, NULL,0,&ThreadId);
getch();
return 0;
}
40 / 123


![os-lec-ch03 trang 70](../assets/os-lec-ch03/p0070.webp)


## Trang 71 — Ví dụ1 (tiếp tục) void T1(){ while(1){ WaitForSingleObject(S1,INFINITE); x = y + 1; ReleaseSemaphore(S2,1,NULL);
<a id="p71"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Ví dụ 1 (tiếp tục)
void T1(){
while(1){
WaitForSingleObject(S1,INFINITE);
x = y + 1;
ReleaseSemaphore(S2,1,NULL);
printf("%4d",x);
}
}
void T2(){
while(1){
y = 2;
ReleaseSemaphore(S1,1,NULL);
WaitForSingleObject(S2,INFINITE);
y = 2 * y;
}
}
41 / 123


![os-lec-ch03 trang 71](../assets/os-lec-ch03/p0071.webp)


## Trang 72 — Ví dụ 2
<a id="p72"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Ví dụ 2
//Ví dụ được thực hiện trên hệ thống đa lõi
#include <windows.h>
#include <stdio.h>
#define Max 20000
#define numThreads 5
int Counter;
HANDLE S;
void counterThread(){
int i;
for(i=0; i < Max; i++) {
WaitForSingleObject(S,INFINITE); //P(S)
Counter++;
ReleaseSemaphore(S,1,NULL); //V(S)
}
}
42 / 123


![os-lec-ch03 trang 72](../assets/os-lec-ch03/p0072.webp)


## Trang 73 — Ví dụ2 (tiếp tục) int main(){ HANDLE hThreads[numThreads]; DWORD Id; int i;
<a id="p73"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.3 Kỹ thuật đèn báo
Ví dụ 2 (tiếp tục)
int main(){
HANDLE hThreads[numThreads];
DWORD Id;
int i;
S = CreateSemaphore(NULL,1,1,NULL);
for(i=0; i < numThreads;i++)
hThreads[i] = CreateThread(NULL,0,
(LPTHREAD_START_ROUTINE)counterThread,NULL,0,&Id);
WaitForMultipleObjects(numThreads, hThreads,
TRUE, INFINITE);
printf("\nKet qua : %d\n", Counter);
return 0;
}
43 / 123


![os-lec-ch03 trang 73](../assets/os-lec-ch03/p0073.webp)


## Trang 74 — Các công cụđiều độcấp thấp Phương pháp khóa trong
<a id="p74"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
2 Các công cụ điều độ cấp thấp
Phương pháp khóa trong
Phương pháp kiểm tra và xác lập
Kỹ thuật đèn báo
Ví dụ về đồng bộ tiến trình
44 / 123


![os-lec-ch03 trang 74](../assets/os-lec-ch03/p0074.webp)


## Trang 75 — Người sản xuất-người tiêu thụ (Producer-Consumer) Triết gia ăn tối (Dining Philosophers)
<a id="p75"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Một số bài toán kinh điển
Người sản xuất-người tiêu thụ (Producer-Consumer)
Triết gia ăn tối (Dining Philosophers)
Người đọc và biên tập viên (Readers-Writers)
Người thợ cắt tóc ngủ gật (Sleeping Barber)
Bathroom Problem
Đồng bộ theo Barriers
. . .
45 / 123


![os-lec-ch03 trang 75](../assets/os-lec-ch03/p0075.webp)


## Trang 76 — Vấn đề sản xuất-tiêu thụ 1
<a id="p76"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề sản xuất-tiêu thụ 1
do{
{Tạo phần tử mới}
while(Counter==SIZE);
{Đặt phần tử mới vào Buffer
IN = (IN+1)%SIZE;}
Counter++;
} while (1);
Producer
do{
while(Counter == 0);
{Lấy 1 phần tử trong Buffer
OUT=(OUT+1)%SIZE;}
Counter−−;
{Xử lý phần tử vừa lấy ra}
} while (1);
Consumer
46 / 123


![os-lec-ch03 trang 76](../assets/os-lec-ch03/p0076.webp)


## Trang 77 — Vấn đề sản xuất-tiêu thụ 1
<a id="p77"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề sản xuất-tiêu thụ 1
do{
{Tạo phần tử mới}
if(Counter==SIZE) block();
{Đặt phần tử mới vào Buffer
IN = (IN+1)%SIZE;}
Counter++;
if(Counter==1)
wakeup(Consumer);
} while (1);
Producer
do{
if(Counter == 0) block()
{Lấy 1 phần tử trong Buffer
OUT=(OUT+1)%SIZE;}
Counter−−;
if(Counter==SIZE-1)
wakeup(Producer);
{Xử lý phần tử vừa lấy ra}
} while (1);
Consumer
46 / 123


![os-lec-ch03 trang 77](../assets/os-lec-ch03/p0077.webp)


## Trang 78–79 — Vấn đề sản xuất-tiêu thụ 2 Giải pháp: Dùng một đèn báo Mutex để điều độ biến Counter Khởi tạo: Mutex←1
<a id="p79"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề sản xuất-tiêu thụ 2
Giải pháp: Dùng một đèn báo Mutex để điều độ biến Counter
Khởi tạo: Mutex←1
do{
{Tạo phần tử mới}
if(Counter==SIZE) block();
{Đặt phần tử mới vào Buffer}
wait(Mutex);
Counter++;
signal(Mutex);
if(Counter==1)
wakeup(Consumer);
} while (1);
Producer
do{
if(Counter == 0) block();
{Lấy 1 phần tử trong Buffer}
wait(Mutex);
Counter−−;
signal(Mutex);
if(Counter==SIZE - 1)
wakeup(Producer);
{Xử lý phần tử vừa lấy ra}
} while (1);
Consumer
Vấn đề: Giả thiết Counter=0
Consumer kiểm tra counter ⇒ gọi thực hiện lệnh block()
Producer Tăng counter lên 1 và gọi wakeup(Consumer)
Consumer chưa bị block ⇒Câu lệnh wakeup() bị bỏ qua
47 / 123


![os-lec-ch03 trang 79](../assets/os-lec-ch03/p0079.webp)


## Trang 80–82 — Vấn đềsản xuất-tiêu thụ3 Giải pháp: Sửdụng 2 đèn báo full, empty được khởi tạo do{ do{ {Tạo phần tửmới} wait(full);
<a id="p82"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề sản xuất-tiêu thụ 3
Giải pháp: Sử dụng 2 đèn báo full, empty được khởi tạo full ← 0 : Số phần tử trong hòm thư empty ← BUFFER_SIZE: Số chỗ trống trong hòm thư
do{
{Tạo phần tử mới}
wait(empty);
{Đặt phần tử mới vào Buffer}
signal(full);
} while (1);
Producer
do{
wait(full);
{Lấy 1 phần tử trong Buffer}
signal(empty);
{Xử lý phần tử vừa lấy ra}
} while (1);
Consumer
Consumer
Producer full =
empty =
Running
IN
5
OUT
Running
Running
0
48 / 123


![os-lec-ch03 trang 82](../assets/os-lec-ch03/p0082.webp)


## Trang 83–84 — Vấn đềsản xuất-tiêu thụ3 Giải pháp: Sửdụng 2 đèn báo full, empty được khởi tạo do{ do{ {Tạo phần tửmới} wait(full);
<a id="p84"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề sản xuất-tiêu thụ 3
Giải pháp: Sử dụng 2 đèn báo full, empty được khởi tạo full ← 0 : Số phần tử trong hòm thư empty ← BUFFER_SIZE: Số chỗ trống trong hòm thư
do{
{Tạo phần tử mới}
wait(empty);
{Đặt phần tử mới vào Buffer}
signal(full);
} while (1);
Producer
do{
wait(full);
{Lấy 1 phần tử trong Buffer}
signal(empty);
{Xử lý phần tử vừa lấy ra}
} while (1);
Consumer
Consumer
Producer full =
empty =
Running
OUT
Running
Blocked
-1
4
IN
48 / 123


![os-lec-ch03 trang 84](../assets/os-lec-ch03/p0084.webp)


## Trang 85–91 — Vấn đềsản xuất-tiêu thụ3 Giải pháp: Sửdụng 2 đèn báo full, empty được khởi tạo do{ do{ {Tạo phần tửmới} wait(full);
<a id="p91"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề sản xuất-tiêu thụ 3
Giải pháp: Sử dụng 2 đèn báo full, empty được khởi tạo full ← 0 : Số phần tử trong hòm thư empty ← BUFFER_SIZE: Số chỗ trống trong hòm thư
do{
{Tạo phần tử mới}
wait(empty);
{Đặt phần tử mới vào Buffer}
signal(full);
} while (1);
Producer
do{
wait(full);
{Lấy 1 phần tử trong Buffer}
signal(empty);
{Xử lý phần tử vừa lấy ra}
} while (1);
Consumer
Consumer
Producer full =
empty =
Running
OUT
Running
0
IN
5
48 / 123


![os-lec-ch03 trang 91](../assets/os-lec-ch03/p0091.webp)


## Trang 92 — Vấn đềsản xuất-tiêu thụ3 Giải pháp: Sửdụng 2 đèn báo full, empty được khởi tạo do{ do{ {Tạo phần tửmới} wait(full);
<a id="p92"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề sản xuất-tiêu thụ 3
Giải pháp: Sử dụng 2 đèn báo full, empty được khởi tạo full ← 0 : Số phần tử trong hòm thư empty ← BUFFER_SIZE: Số chỗ trống trong hòm thư
do{
{Tạo phần tử mới}
wait(empty);
{Đặt phần tử mới vào Buffer}
signal(full);
} while (1);
Producer
do{
wait(full);
{Lấy 1 phần tử trong Buffer}
signal(empty);
{Xử lý phần tử vừa lấy ra}
} while (1);
Consumer
Consumer
Producer full =
empty =
OUT
Running
Blocked
-1
5
IN
48 / 123


![os-lec-ch03 trang 92](../assets/os-lec-ch03/p0092.webp)


## Trang 93–94 — Vấn đềsản xuất-tiêu thụ3 Giải pháp: Sửdụng 2 đèn báo full, empty được khởi tạo do{ do{ {Tạo phần tửmới} wait(full);
<a id="p94"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề sản xuất-tiêu thụ 3
Giải pháp: Sử dụng 2 đèn báo full, empty được khởi tạo full ← 0 : Số phần tử trong hòm thư empty ← BUFFER_SIZE: Số chỗ trống trong hòm thư
do{
{Tạo phần tử mới}
wait(empty);
{Đặt phần tử mới vào Buffer}
signal(full);
} while (1);
Producer
do{
wait(full);
{Lấy 1 phần tử trong Buffer}
signal(empty);
{Xử lý phần tử vừa lấy ra}
} while (1);
Consumer
Consumer
Producer full =
empty =
Running
OUT
IN
0
5
Running
48 / 123


![os-lec-ch03 trang 94](../assets/os-lec-ch03/p0094.webp)


## Trang 95 — Vấn đềsản xuất-tiêu thụ4 Vấn đề: Khi có nhiều Producers và Consumers, các biến IN, OUT trởthành tài nguyên găng giữa chúng Giải quyết: Dùng đèn báo thứ3 (mutex 
<a id="p95"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề sản xuất-tiêu thụ 4
Vấn đề: Khi có nhiều Producers và Consumers, các biến IN,
OUT trở thành tài nguyên găng giữa chúng
Giải quyết: Dùng đèn báo thứ 3 (mutex ← 1) để đồng bộ giữa các tiến trình cùng loại
49 / 123


![os-lec-ch03 trang 95](../assets/os-lec-ch03/p0095.webp)


## Trang 96 — Vấn đềsản xuất-tiêu thụ4 Vấn đề: Khi có nhiều Producers và Consumers, các biến IN, OUT trởthành tài nguyên găng giữa chúng Giải quyết: Dùng đèn báo thứ3 (mutex 
<a id="p96"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề sản xuất-tiêu thụ 4
Vấn đề: Khi có nhiều Producers và Consumers, các biến IN,
OUT trở thành tài nguyên găng giữa chúng
Giải quyết: Dùng đèn báo thứ 3 (mutex ← 1) để đồng bộ giữa các tiến trình cùng loại
do{
{Tạo phần tử mới}
wait(empty);
wait(mutex);
{Đặt phần tử mới vào Buffer}
signal(mutex);
signal(full);
} while (1);
Producer
do{
wait(full);
wait(mutex);
{Lấy 1 phần tử trong Buffer}
signal(mutex);
signal(empty);
{Xử lý phần tử vừa lấy ra}
} while (1);
Consumer
49 / 123


![os-lec-ch03 trang 96](../assets/os-lec-ch03/p0096.webp)


## Trang 97 — Vấn đềsản xuất-tiêu thụ4 Vấn đề: Khi có nhiều Producers và Consumers, các biến IN, OUT trởthành tài nguyên găng giữa chúng Giải quyết: Dùng đèn báo thứ3 (mutex 
<a id="p97"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề sản xuất-tiêu thụ 4
Vấn đề: Khi có nhiều Producers và Consumers, các biến IN,
OUT trở thành tài nguyên găng giữa chúng
Giải quyết: Dùng đèn báo thứ 3 (mutex ← 1) để đồng bộ giữa các tiến trình cùng loại
do{
{Tạo phần tử mới}
wait(empty);
wait(mutex);
{Đặt phần tử mới vào Buffer}
signal(mutex);
signal(full);
} while (1);
Producer
do{
wait(mutex);
wait(full);
{Lấy 1 phần tử trong Buffer}
signal(mutex);
signal(empty);
{Xử lý phần tử vừa lấy ra}
} while (1);
Consumer
49 / 123


![os-lec-ch03 trang 97](../assets/os-lec-ch03/p0097.webp)


## Trang 98 — Nhiều tiến trình (Readers) cùng truy nhập một cơ sởdữ liệu (CSDL) Một sốtiến trình (Writers) cập nhật cơ sởdữliệu Cho phép sốlượng tùy ý các tiến trình Readers 
<a id="p98"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Người đọc và biên tập viên
Nhiều tiến trình (Readers) cùng truy nhập một cơ sở dữ liệu (CSDL)
Một số tiến trình (Writers) cập nhật cơ sở dữ liệu
Cho phép số lượng tùy ý các tiến trình Readers cùng truy nhập CSDL
Đang tồn tại một tiến trình Reader truy cập CSDL, mọi tiến trình Readers khác mới xuất hiện đều được truy cập
CSDL (Tiến trình Writers phải xếp hàng chờ đợi)
Chỉ cho phép một tiến trình Writers cập nhật CSDL tại một thời điểm.
Vấn đề không trưng dụng. Các tiến trình ở trong đoạn găng mà không bị ngắt
CÀI ĐẶT BÀI TOÁN !!
50 / 123


![os-lec-ch03 trang 98](../assets/os-lec-ch03/p0098.webp)


## Trang 99 — Người thợcắt tóc ngủgật N ghếđợi dành cho khách hàng Một người thợchỉcó thểcắt tóc cho một khách hàng tại một thời điểm
<a id="p99"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Người thợ cắt tóc ngủ gật
N ghế đợi dành cho khách hàng
Một người thợ chỉ có thể cắt tóc
cho một khách hàng tại một thời
điểm
Không có khách hàng đợi, thợ
cắt tóc ngủ
Khi một khách hàng tới
Nếu thợ cắt tóc đang ngủ⇒Đánh
thức anh ta dậy làm việc
Nếu thợ cắt tóc đang làm việc
Không còn ghế đợi trống ⇒
bỏ đi
Còn ghế đợi trống⇒ Ngồi đợi
TÌM HIỂU VÀ CÀI ĐẶT
51 / 123


![os-lec-ch03 trang 99](../assets/os-lec-ch03/p0099.webp)


## Trang 100 — Bathroom Problem Thường dùng cho mục đích minh họa vấn đề phân phối tài nguyên trong nghiên cứu hệ điều hành và tính toán song song Bài toán
<a id="p100"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Bathroom Problem
Thường dùng cho mục đích minh họa vấn đề phân phối tài nguyên trong nghiên cứu hệ điều hành và tính toán song song
Bài toán
A bathroom is to be used by both men and women, but not at the same time
If the bathroom is empty, then anyone can enter
If the bathroom is occupied, then only a person of the same sex as the occupant(s) may enter
The number of people that may be in the bathroom at the same time is limited
Yêu cầu cài đặt bài toán thỏa mãn các ràng buộc
Có 2 kiểu tiến trình male() và female()
Mỗi t/trình ở trong Bathroom một khoảng t/gian ngẫu nhiên
CÀI ĐẶT BÀI TOÁN !!
52 / 123


![os-lec-ch03 trang 100](../assets/os-lec-ch03/p0100.webp)


## Trang 101–102 — Đồng bộ barriers
<a id="p102"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Đồng bộ barriers
Barrier
P1
P2
P3
P4
Các tiến trình hướng tới một Ba-ri-e chung
53 / 123


![os-lec-ch03 trang 102](../assets/os-lec-ch03/p0102.webp)


## Trang 103 — Đồng bộ barriers
<a id="p103"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Đồng bộ barriers
Barrier
P1
P2
P3
P4
Các tiến trình hướng tới một Ba-ri-e chung
Khi đạt tới Ba-ri-e, tất cả các tiến trình đều bị block ngoại trừ tiến trình đến cuối cùng
53 / 123


![os-lec-ch03 trang 103](../assets/os-lec-ch03/p0103.webp)


## Trang 104 — Đồng bộ barriers
<a id="p104"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Đồng bộ barriers
Barrier
P1
P2
P3
P4
Các tiến trình hướng tới một Ba-ri-e chung
Khi đạt tới Ba-ri-e, tất cả các tiến trình đều bị block ngoại trừ tiến trình đến cuối cùng
Khi tiến trình cuối tới, đánh thức tất cả các tiến trình đang bị block và cùng vượt qua Ba-ri-e
53 / 123


![os-lec-ch03 trang 104](../assets/os-lec-ch03/p0104.webp)


## Trang 105–112 — Bài toán tạo phân tửH2O Có 2 kiểu tiến trình (luồng): oxygen and hydrogen Đểkết hợp các tiến trình thành một phân tửnước, cần một Ba-ri-e đểcác tiến trình phải 
<a id="p112"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Bài toán tạo phân tử H2O
Có 2 kiểu tiến trình (luồng): oxygen and hydrogen
Để kết hợp các tiến trình thành một phân tử nước, cần một
Ba-ri-e để các tiến trình phải đợi cho tới khi một phân tử nước sẵn sàng được tạo ra.
Khi mỗi tiến trình vượt qua Ba-ri-e, nó phải kích hoạt liên kết.
Tất cả các tiến trình trong cùng một phân tử nước phải tạo liên kết, trước khi một tiến trình của phân tử nước khác gọi tới thủ tục tạo liên kết
Barrier
H3
H4
H1
H2
O2
O1
54 / 123


![os-lec-ch03 trang 112](../assets/os-lec-ch03/p0112.webp)


## Trang 113–114 — Vấn đềtriết gia ăn tối Bài toán đồng bộhóa tiến trình nổi tiếng, thểhiện tình trạng nhiều tiến trình phân chia nhiều tài nguyên 5 triết gia ăn tối quanh một bàn
<a id="p114"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề triết gia ăn tối
Bài toán đồng bộ hóa tiến trình nổi tiếng, thể hiện tình trạng nhiều tiến trình phân chia nhiều tài nguyên
5 triết gia ăn tối quanh một bàn tròn
Trước mỗi triết gia là một đĩa mì
Giữa 2 đĩa kề nhau là một cái dĩa
(fork)
Các triết gia thực hiện luân phiên, liên tục 2 việc :Ăn và Nghĩ
Mỗi triết gia cần 2 cái dĩa để ăn
Chỉ lấy một dĩa tại một thời điểm
Cái bên trái rồi tới cái bên phải
Ăn xong, triết gia để dĩa vào vị trí cũ
Yêu cầu: viết chương trình đồng bộ bữa tối của 5 triết gia
55 / 123


![os-lec-ch03 trang 114](../assets/os-lec-ch03/p0114.webp)


## Trang 115–117 — Vấn đềtriết gia ăn tối: Phương pháp đơn giản Mỗi chiếc dĩa là một tài nguyên găng, được điều độbởi một đèn báo fork[i] Semaphore fork[5] = {1, 1, 1, 1, 1}; Thuậ
<a id="p117"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề triết gia ăn tối: Phương pháp đơn giản
Mỗi chiếc dĩa là một tài nguyên găng, được điều độ bởi một đèn báo fork[i]
Semaphore fork[5] = {1, 1, 1, 1, 1};
Thuật toán cho Triết gia Pi
do{
wait(fork[i])
wait(fork[(i+1)% 5]);
{ Ăn}
signal(fork[(i+1)% 5]);
signal(fork[i]);
{Nghĩ}
} while (1);
Nếu tất cả các triết gia cùng muốn ăn
Cùng lấy chiếc dĩa bên trái (gọi tới: wait(fork[i]))
Cùng đợi lấy chiếc dĩa bên phải (gọi tới: wait(fork[(i+1)%5]))
⇒ Bế tắc (deadlock)
56 / 123


![os-lec-ch03 trang 117](../assets/os-lec-ch03/p0117.webp)


## Trang 118–119 — Vấn đềtriết gia ăn tối: Giải pháp 1 Chỉcho phép một nhà triết học lấy dĩa tại một thời điểm Semaphore mutex ←1; Thuật toán cho Triết gia Pi do{ wait(mutex)
<a id="p119"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề triết gia ăn tối: Giải pháp 1
Chỉ cho phép một nhà triết học lấy dĩa tại một thời điểm
Semaphore mutex ← 1;
Thuật toán cho Triết gia Pi
do{
wait(mutex)
wait(fork[i])
wait(fork[(i+1)% 5]);
signal(mutex)
{ Ăn}
signal(fork[(i+1)% 5]);
signal(fork[i]);
{Nghĩ}
} while (1);
Có thể làm cho 2 triết gia không kề nhau cùng được ăn tại một thời điểm (P1: ăn, P2: chiếm mutex⇒ P3 đợi)
57 / 123


![os-lec-ch03 trang 119](../assets/os-lec-ch03/p0119.webp)


## Trang 120–122 — Vấn đềtriết gia ăn tối: Giải pháp 2 Thứtựlấy dĩa của các triết gia khác nhau Thuật toán cho Triết gia Pi
<a id="p122"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề triết gia ăn tối: Giải pháp 2
Thứ tự lấy dĩa của các triết gia khác nhau
Triết gia số hiệu chẵn lấy dĩa trái trước
Triết gia số hiệu lẻ lấy dĩa phải trước
Thuật toán cho Triết gia Pi
do{
j = i%2
wait(fork[(i + j)%5])
wait(fork[(i+1 - j)% 5]);
{ Ăn}
signal(fork[(i+1 - j)% 5]);
signal(fork[(i + j)%5]);
{Nghĩ}
} while (1);
Giải quyết được vấn đề bế tắc
58 / 123


![os-lec-ch03 trang 122](../assets/os-lec-ch03/p0122.webp)


## Trang 123–126 — Vấn đề triết gia ăn tối: Một số giải pháp khác Trả lại dĩa bên trái nếu không lấy được cái bên phải
<a id="p126"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
2. Các công cụ điều độ cấp thấp
2.4 Ví dụ về đồng bộ tiến trình
Vấn đề triết gia ăn tối: Một số giải pháp khác
Trả lại dĩa bên trái nếu không lấy được cái bên phải
Kiểm tra dĩa phải sẵn sàng trước khi gọi wait(fork[(i+1)%5])
Nếu không sẵn có: trả lại dĩa trái, đợi một thời gian rồi thử lại
Không bị bế tắc, nhưng không tiến triển:nạn đói (starvation)
Thực hiện trong thực tế, nhưng không đảm bảo về lý thuyết
Sử dụng đèn báo đồng thời PSim(S1, S2, . . . , Sn)
Thu được tất cả đèn báo cùng một thời điểm hoặc không có bất kỳ đèn báo nào
Thao tác PSim
(S1, S2, . . . , Sn
) sẽ block() tiến trình/luồng gọi
khi có bất kỳ một đèn báo nào không thể thu được
Thuật toán
PSim(fork[i], fork[(i+1)% 5]);
{ Ăn}
VSim(fork[i], fork[(i+1)% 5]);
Khó cài đặt đèn báo đồng thời
Giải pháp đề xuất bởi Tanenbaum (Tanenbaum 2001)
Các công cụ điều độ cấp cao
59 / 123


![os-lec-ch03 trang 126](../assets/os-lec-ch03/p0126.webp)


## Trang 127
<a id="p127"></a>

(http://www.codinghorror.com/blog/2008/08/deadlocked.html)


![os-lec-ch03 trang 127](../assets/os-lec-ch03/p0127.webp)


## Trang 128 — Khái niệm tài nguyên găng Các công cụđiều độcấp thấp
<a id="p128"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
3 Công cụ điều độ cấp cao
1 Khái niệm tài nguyên găng
2 Các công cụ điều độ cấp thấp
3 Công cụ điều độ cấp cao
4 Bế tắc
5 Xử lý bế tắc
61 / 123


![os-lec-ch03 trang 128](../assets/os-lec-ch03/p0128.webp)


## Trang 129 — Giới thiệu Kỹ thuật đèn báo là cơ chế hiệu quả trong điều độ tiến trình Sử dụng đèn báo (công cụ cấp thấp)
<a id="p129"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
3 Công cụ điều độ cấp cao
Giới thiệu
Kỹ thuật đèn báo là cơ chế hiệu quả trong điều độ tiến trình
Sử dụng đèn báo (công cụ cấp thấp)
Người dùng phải biết về tài nguyên để điều độ
Có phải tài nguyên găng không?
Đặt các câu lệnh điều độ trong chương trình
⇒Nếu sử dụng nhầm có thể dẫn tới kết quả sai, khó gỡ rối
Nhận biết và điều độ tài nguyên găng: trách nhiệm của hệ thống
Công cụ thường dùng
Vùng găng
Monitor
62 / 123


![os-lec-ch03 trang 129](../assets/os-lec-ch03/p0129.webp)


## Trang 130 — Monitor monitor monitorName{ Là một kiểu dữliệu đặc biệt, được Khai báo các biến dùng chung đềnghịbởi HOARE 1974 procedure P1(. . .){ Bao gồm các thủtục, dữliệu
<a id="p130"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
3 Công cụ điều độ cấp cao
Monitor
monitor monitorName{
Khai báo các biến dùng chung
procedure P1(. . .){
. . .
}
. . .
procedure Pn(. . .){
. . .
}
{
Mã khởi tạo
}
} ;
Cú pháp của Monitor
Là một kiểu dữ liệu đặc biệt, được
đề nghị bởi HOARE 1974
Bao gồm các thủ tục, dữ liệu cục
bộ, đoạn mã khởi tạo
Các tiến trình chỉ có thể truy nhập
tới các biến bởi gọi tới các thủ tục
trong Monitor
Tại một thời điểm chỉ có một tiến
trình được quyền sử dụng Monitor
Tiến trình khác muốn sử dụng,
phải chờ đợi
Cho phép các tiến trình đợi trong
Monitor
Sử dụng các biến điều kiện
(condition variable)
63 / 123


![os-lec-ch03 trang 130](../assets/os-lec-ch03/p0130.webp)


## Trang 131 — Mô hình
<a id="p131"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
3 Công cụ điều độ cấp cao
Mô hình
64 / 123


![os-lec-ch03 trang 131](../assets/os-lec-ch03/p0131.webp)


## Trang 132 — Biến điều kiện Thực chất là tên của một hàng đợi Khai báo: condition x, y; Các biến điều khiển chỉcó thểđược sửdụng với 2 thao tác wait() Được gọi bởi các thủtụ
<a id="p132"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
3 Công cụ điều độ cấp cao
Biến điều kiện
Thực chất là tên của một hàng đợi
Khai báo: condition x, y;
Các biến điều khiển chỉ có thể được sử dụng với 2 thao tác wait() Được gọi bởi các thủ tục của Monitor (Cú pháp:x.wait() hoặc wait(x)) cho phép tiến trình đưa ra lời gọi bị tạm dừng (block) cho tới khi được một tiến trình khác kích hoạt bởi gọi tới signal() signal() Được gọi bởi các thủ tục của Monitor (Cú pháp: x.signal() hoặc signal(x)) kích hoạt chính xác một tiến trình đang đợi tại biến điều kiện x
(nằm trong hàng đợi x) ra tiếp tục hoạt động.
Nếu không có tiến trình nào đang đợi, thao tác không có hiệu lực (bị bỏ qua)
65 / 123


![os-lec-ch03 trang 132](../assets/os-lec-ch03/p0132.webp)


## Trang 133 — Mô hình
<a id="p133"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
3 Công cụ điều độ cấp cao
Mô hình
66 / 123


![os-lec-ch03 trang 133](../assets/os-lec-ch03/p0133.webp)


## Trang 134 — Sửdụng Monitor: một tài nguyên chung Monitor Resource{ Condition Nonbusy; Boolean Busy //-- Phần dành người dùng -- void Acquire(){ Cấu trúc tiến trình
<a id="p134"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
3 Công cụ điều độ cấp cao
Sử dụng Monitor: một tài nguyên chung
Monitor Resource{
Condition Nonbusy;
Boolean Busy
//-- Phần dành người dùng --
void Acquire(){
if(busy) Nonbusy.wait();
busy=true;
}
void Release(){
busy=false
signal(Nonbusy)
}
//---- Phần khởi tạo ----
busy= false;
Nonbusy = Empty;
}
Cấu trúc tiến trình
while(1){
. . .
Resource.Acquire()
{Sử dụng tài nguyên}
Resource.Release()
. . .
}
67 / 123


![os-lec-ch03 trang 134](../assets/os-lec-ch03/p0134.webp)


## Trang 135 — Sửdụng Monitor: Bài toán Producer - Consumer ProducerConsumer M; Producer while(1){ Item =Sản phẩm mới
<a id="p135"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
3 Công cụ điều độ cấp cao
Sử dụng Monitor: Bài toán Producer - Consumer
Monitor ProducerConsumer{
Condition Full, Empty;
int Counter ;
void Put(Item){
if(Counter=N) Full.wait();
{Đặt Item vào Buffer};
Counter++;
if(Counter=1)Empty.signal()
}
void Get(Item){
if(Counter=0) Empty.wait()
{Lấy Item từ Buffer};
Counter--;
if(Counter=N-1)Full.signal()
}
Counter=0;
Full, Empty = Empty;
}
ProducerConsumer M;
Producer
while(1){
Item =Sản phẩm mới
M.Put(Item)
. . .
}
Consumer
while(1){
M.Get(&Item)
{Sử dụng Msg}
. . .
}
68 / 123


![os-lec-ch03 trang 135](../assets/os-lec-ch03/p0135.webp)


## Trang 136 — Kết luận
<a id="p136"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
3 Công cụ điều độ cấp cao
Kết luận
69 / 123


![os-lec-ch03 trang 136](../assets/os-lec-ch03/p0136.webp)


## Trang 137 — Khái niệm tài nguyên găng Các công cụđiều độcấp thấp
<a id="p137"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
1 Khái niệm tài nguyên găng
2 Các công cụ điều độ cấp thấp
3 Công cụ điều độ cấp cao
4 Bế tắc
5 Xử lý bế tắc
70 / 123


![os-lec-ch03 trang 137](../assets/os-lec-ch03/p0137.webp)


## Trang 138
<a id="p138"></a>

(Nguồn: internet)


![os-lec-ch03 trang 138](../assets/os-lec-ch03/p0138.webp)


## Trang 139 — Bếtắc Khái niệm bếtắc
<a id="p139"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.1 Khái niệm bế tắc
4 Bế tắc
Khái niệm bế tắc
Điều kiện xảy ra bế tắc
Mô hình hóa hệ thống
72 / 123


![os-lec-ch03 trang 139](../assets/os-lec-ch03/p0139.webp)


## Trang 140 — Giới thiệu Hệthống gồm nhiều tiến trình hoạt động đồng thời cùng sử dụng tài nguyên Mỗi tiến trình thường gồm dãy liên tục các thao tác
<a id="p140"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.1 Khái niệm bế tắc
Giới thiệu
Hệ thống gồm nhiều tiến trình hoạt động đồng thời cùng sử dụng tài nguyên
Tài nguyên có nhiều loại (VD: CPU, bộ nhớ,..).
Mỗi loại tài nguyên có nhiều đơn vị (VD: 2 CPU, 5 máy in..)
Mỗi tiến trình thường gồm dãy liên tục các thao tác
Đòi hỏi tài nguyên: Nếu tài nguyên không có sẵn (đang được s/dụng bởi tiến trình khác) ⇒ tiến trình yêu cầu phải đợi
Sử dụng tài nguyên theo yêu cầu (in ấn, đọc dữ liệu...)
Giải phóng tài nguyên được cấp
Khi các tiến trình dùng chung ít nhất 2 tài nguyên, hệ thống có thể gặp "nguy hiểm"
Xét ví dụ:
Hệ thống có hai tiến trình P1 & P2
Hai tiến trình P1 & P2 dùng chung hai tài nguyên R1 & R2
R1
được điều độ bởi đèn báo S1
(S1
← 1)
R2
được điều độ bởi đèn báo S2
(S2
← 1)
73 / 123


![os-lec-ch03 trang 140](../assets/os-lec-ch03/p0140.webp)


## Trang 141–145 — Ví dụ Tiến trình P1 Tiến trình P2 P(S1) P(S2) P(S1) {Sửdụng R1&R2} P(S1)
<a id="p145"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.1 Khái niệm bế tắc
Ví dụ
P(S1)
P(S2)
{Sử dụng R1&R2}
V (S1)
V (S2)
Tiến trình P1
P(S1)
P(S2)
{Sử dụng R1&R2}
V (S1)
V (S2)
Tiến trình P2
t
Tiến trình P1 Tiến trình P2
S1 = −1 S2 = 0
P(S1)
P(S1)
block()
P2đợi R1
P(S2)
Sử dụng R1&R2
74 / 123


![os-lec-ch03 trang 145](../assets/os-lec-ch03/p0145.webp)


## Trang 146–147 — Ví dụ Tiến trình P1 Tiến trình P2 P(S1) P(S2) P(S1) {Sửdụng R1&R2} P(S1)
<a id="p147"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.1 Khái niệm bế tắc
Ví dụ
P(S1)
P(S2)
{Sử dụng R1&R2}
V (S1)
V (S2)
Tiến trình P1
P(S1)
P(S2)
{Sử dụng R1&R2}
V (S1)
V (S2)
Tiến trình P2
t
Tiến trình P1 Tiến trình P2
S1 = 0 S2 = −1
P(S1)
P(S1)
P(S2)
Sử dụng R1&R2
V(S1)
wakeup(P2) P(S2)
block()
P2đợi R2
74 / 123


![os-lec-ch03 trang 147](../assets/os-lec-ch03/p0147.webp)


## Trang 148–149 — Ví dụ Tiến trình P1 Tiến trình P2 P(S1) P(S2) P(S1) {Sửdụng R1&R2} P(S1)
<a id="p149"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.1 Khái niệm bế tắc
Ví dụ
P(S1)
P(S2)
{Sử dụng R1&R2}
V (S1)
V (S2)
Tiến trình P1
P(S1)
P(S2)
{Sử dụng R1&R2}
V (S1)
V (S2)
Tiến trình P2
t
Tiến trình P1 Tiến trình P2
S1 = 0 S2 = 0
P(S1)
P(S1)
P(S2)
Sử dụng R1&R2
V(S1)
wakeup(P2) P(S2)
V(S2)
wakeup(P2) Sử dụng R1&R2
74 / 123


![os-lec-ch03 trang 149](../assets/os-lec-ch03/p0149.webp)


## Trang 150–155 — Ví dụ Tiến trình P1 Tiến trình P2 P(S1) P(S2) P(S1) {Sửdụng R1&R2} P(S2)
<a id="p155"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.1 Khái niệm bế tắc
Ví dụ
P(S1)
P(S2)
{Sử dụng R1&R2}
V (S1)
V (S2)
Tiến trình P1
P(S2)
P(S1)
{Sử dụng R1&R2}
V (S1)
V (S2)
Tiến trình P2
t
Tiến trình P1 Tiến trình P2
S1 = −1 S2 = −1
P(S1)
P(S2)
P(S2)
block()
P1đợi R2
P(S1)
block()
P2đợi R1
Deadlock
74 / 123


![os-lec-ch03 trang 155](../assets/os-lec-ch03/p0155.webp)


## Trang 156 — Bế tắc là tình trạng
<a id="p156"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.1 Khái niệm bế tắc
Định nghĩa
Bế tắc là tình trạng
Hai hay nhiều tiến trình cùng chờ đợi một sự kiện nào đó xảy ra
Nếu không có sự tác động gì từ bên
ngoài, thì sự chờ đợi đó là vô hạn
75 / 123


![os-lec-ch03 trang 156](../assets/os-lec-ch03/p0156.webp)


## Trang 157 — Bếtắc Khái niệm bếtắc
<a id="p157"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.2 Điều kiện xảy ra bế tắc
4 Bế tắc
Khái niệm bế tắc
Điều kiện xảy ra bế tắc
Mô hình hóa hệ thống
76 / 123


![os-lec-ch03 trang 157](../assets/os-lec-ch03/p0157.webp)


## Trang 158 — Điều kiện cần Cần có 4 điều kiện sau, không được thiếu điều kiện nào Có tài nguyên găng
<a id="p158"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.2 Điều kiện xảy ra bế tắc
Điều kiện cần
Cần có 4 điều kiện sau, không được thiếu điều kiện nào
Có tài nguyên găng
Tài nguyên được sử dụng theo mô hình không phân chia được
Chỉ có một tiến trình dung tài nguyên tại một thời điểm
Tiến trình khác cũng yêu cầu tài nguyên ⇒ yêu cầu phải được hoãn lại tới khi tài nguyên được giải phóng
Chờ đợi trước khi vào đoạn găng
Tiến trình không được vào đoạn găng phải xếp hàng chờ đợi.
Trong khi chờ đợi vẫn chiếm giữ các tài nguyên được cung cấp
Không có hệ thống phân phối lại tài nguyên găng
Tài nguyên không thể được trưng dụng
Tài nguyên được giải phỏng chỉ bởi tiến trình đang chiếm giữ khi đã hoàn thành nhiệm vụ
Chờ đợi vòng tròn
Tồn tại tập các tiến trình {P0, P1, . . . , Pn} đang đợi nhau theo kiểu: P0 → R1 → P1
; P1 → R2 → P2
; . . . Pn−1 → Rn →
Pn
; Pn → R0
→ P0
Chờ đợi vòng tròn tạo ra chu trình không kết thúc
77 / 123


![os-lec-ch03 trang 158](../assets/os-lec-ch03/p0158.webp)


## Trang 159 — Ví dụ: Bài toán triết gia ăn tối Tài nguyên găng
<a id="p159"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.2 Điều kiện xảy ra bế tắc
Ví dụ: Bài toán triết gia ăn tối
Tài nguyên găng
Chờ đợi trước khi vào đoạn găng
Trưng dụng tài nguyên găng
Chờ đợi vòng tròn
78 / 123


![os-lec-ch03 trang 159](../assets/os-lec-ch03/p0159.webp)


## Trang 160 — Bếtắc Khái niệm bếtắc
<a id="p160"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.3 Mô hình hóa hệ thống
4 Bế tắc
Khái niệm bế tắc
Điều kiện xảy ra bế tắc
Mô hình hóa hệ thống
79 / 123


![os-lec-ch03 trang 160](../assets/os-lec-ch03/p0160.webp)


## Trang 161–164 — Đồthịcung cấp tài nguyên (Resource Allocation Graph) Dùng đểmô hình hóa tình trạng bếtắc trong hệthống Là độthịđịnh hướng gồm tập đỉnh V và tập cung E Tập đỉnh 
<a id="p164"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.3 Mô hình hóa hệ thống
Đồ thị cung cấp tài nguyên (Resource Allocation Graph)
Dùng để mô hình hóa tình trạng bế tắc trong hệ thống
Là độ thị định hướng gồm tập đỉnh V và tập cung E
Tập đỉnh V được chia thành 2 kiểu đỉnh
P = {P1, P2, . . . Pn} Tập chứa tất cả các tiến trình trong hệ thống
R = {R1
, R2
, . . . Rm} Tập chứa tất cả các kiểu tài nguyên trong hệ thống
Tập các cung E gồm 2 loại
Cung yêu cầu: đi từ tiến trình Pi tới tài nguyên Rj : Pi → Rj
Cung sử dụng: Đi từ tài nguyên Rj tới tiến trình Pi : Rj → Pi
Khi một tiến trình Pi yêu cầu tài nguyên Rj
1 Cung yêu cầu Pi → Rj được chèn vào đồ thị
2 Nếu yêu cầu được thỏa mãn, cung yêu cầu chuyển thành cung sử dung Rj → Pi
3 Khi tiến trình Pi giải phóng tài nguyên Rj , cung sử dụng
Rj → Pi bị xóa khỏi đồ thị
80 / 123


![os-lec-ch03 trang 164](../assets/os-lec-ch03/p0164.webp)


## Trang 165 — Đồthịcung cấp tài nguyên : Biểu diễn trong đồthị Đỉnh kiểu tiến trình được thểhiện bằng hình tròn Đỉnh kiểu tài nguyên được thểhiện
<a id="p165"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.3 Mô hình hóa hệ thống
Đồ thị cung cấp tài nguyên : Biểu diễn trong đồ thị
Đỉnh kiểu tiến trình được thể hiện
bằng hình tròn
Đỉnh kiểu tài nguyên được thể hiện
bằng hình chữ nhật
Mỗi đơn vị của kiểu tài nguyên được
biểu thị bằng một dấu chấm trong
hình chữ nhật
Cung yêu cầu đi từ đỉnh tiến trình tới
đỉnh tài nguyên
Cung sử dụng xuất phát từ dấu chấm
bên trong đỉnh tài nguyên tới đỉnh tiến trình
P
R
P R
P R
81 / 123


![os-lec-ch03 trang 165](../assets/os-lec-ch03/p0165.webp)


## Trang 166–170 — Đồthịcung cấp tài nguyên : Ví dụ Trạng thái hệthống P3 yêu cầu tài nguyên R4
<a id="p170"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.3 Mô hình hóa hệ thống
Đồ thị cung cấp tài nguyên : Ví dụ
P1 P2 P3
R1
R2 R3
R4
Trạng thái hệ thống
3 tiến trình P1, P2, P3
4 tài nguyên R1
, R2
, R3
, R4
P3 yêu cầu tài nguyên R4
Xuất hiện cung yêu cầu P3
→ R4
Cung yêu cầu P3
→ R4 chuyển
thành cung sử dụng R4 → P3
P3 Giải phóng tài nguyên R4
82 / 123


![os-lec-ch03 trang 170](../assets/os-lec-ch03/p0170.webp)


## Trang 171–173 — Đồthịcung cấp tài nguyên : Ví dụ Trạng thái hệthống P3 yêu cầu tài nguyên R4
<a id="p173"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.3 Mô hình hóa hệ thống
Đồ thị cung cấp tài nguyên : Ví dụ
P1 P2 P3
R1
R2 R3
R4
Trạng thái hệ thống
3 tiến trình P1, P2, P3
4 tài nguyên R1
, R2
, R3
, R4
P3 yêu cầu tài nguyên R4
Xuất hiện cung yêu cầu P3
→ R4
Cung yêu cầu P3
→ R4 chuyển
thành cung sử dụng R4 → P3
P3 Giải phóng tài nguyên R4
Cung sử dụng R4
→ P3 bị xóa
khỏi đồ thị
P3 yêu cầu tài nguyên R1
Xuất hiện cung yêu cầu P3 → R1
Trên đồ thị xuất hiện chu trình
Hệ thống bế tắc
Chu trình trên đồ thị và tình trạng bế tắc có liên quan?
82 / 123


![os-lec-ch03 trang 173](../assets/os-lec-ch03/p0173.webp)


## Trang 174 — Đồthịcung cấp tài nguyên : Lập luận cơ bản Đồthịcó chu trình nhưng hệthống không bếtắc
<a id="p174"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
4. Bế tắc
4.3 Mô hình hóa hệ thống
Đồ thị cung cấp tài nguyên : Lập luận cơ bản
P1 P2
P3
R1
R2
Đồ thị có chu trình nhưng hệ thống không bế tắc
Đồ thị không chứa chu trình, không bế tắc
Nếu đồ thị chứa đựng chu trình
Nếu tài nguyên chỉ có 1 đơn vị ⇒ Bế tắc
Nếu tài nguyên có nhiều hơn 1 đơn vị: có khả năng bế tắc
83 / 123


![os-lec-ch03 trang 174](../assets/os-lec-ch03/p0174.webp)


## Trang 175 — Khái niệm tài nguyên găng Các công cụđiều độcấp thấp
<a id="p175"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
1 Khái niệm tài nguyên găng
2 Các công cụ điều độ cấp thấp
3 Công cụ điều độ cấp cao
4 Bế tắc
5 Xử lý bế tắc
84 / 123


![os-lec-ch03 trang 175](../assets/os-lec-ch03/p0175.webp)


## Trang 176 — Các phương pháp xửlý bếtắc Phòng ngừa
<a id="p176"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
Các phương pháp xử lý bế tắc
1 Phòng ngừa
Áp dụng các biện pháp để đảm bảo hệ thống không bao giờ rơi vào tình trạng bế tắc
Tốn kém
Áp dụng cho hệ thống hay xảy ra bế tắc và tổn thất do bế tắc gây ra lớn
2 Phòng tránh
Kiểm tra từng yêu cầu tài nguyên của tiến trình và không chấp nhận yêu cầu nếu việc cung cấp tài nguyên có khả năng dẫn đến tình trạng bế tắc
Thường yêu cầu các thông tin phụ trợ
Áp dụng cho hệ thống ít xảy ra bế tắc nhưng tổn hại lớn
3 Nhận biết và khắc phục
Cho phép hệ thống hoạt động bình thường ⇒có thể rơi vào tình trạng bế tắc
Định kỳ kiểm tra xem bế tắc có đang xảy ra không
Nếu đang bế tắc, áp dụng các biện pháp loại bỏ bế tắc
Áp dụng cho hệ thống ít xảy ra bế tắc và thiệt hại không lớn85 / 123


![os-lec-ch03 trang 176](../assets/os-lec-ch03/p0176.webp)


## Trang 177 — Xửlý bếtắc Phòng ngừa bếtắc
<a id="p177"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.1 Phòng ngừa bế tắc
5 Xử lý bế tắc
Phòng ngừa bế tắc
Phòng tránh bế tắc
Nhận biết và khắc phục
86 / 123


![os-lec-ch03 trang 177](../assets/os-lec-ch03/p0177.webp)


## Trang 178 — Tác động vào 1 trong 4 điều kiện cần của bế tắc để nó không xảy ra
<a id="p178"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.1 Phòng ngừa bế tắc
Nguyên tắc
Tác động vào 1 trong 4 điều kiện cần của bế tắc để nó không xảy ra
Tài nguyên găng
Chờ đợi trước khi vào đoạn găng
Trưng dụng tài nguyên găng
Chờ đợi vòng tròn
87 / 123


![os-lec-ch03 trang 178](../assets/os-lec-ch03/p0178.webp)


## Trang 179 — Điều kiện tài nguyên găng Giảm bớt mức độgăng của hệthống Kỹthuật SPOOL(Simultaneous peripheral operation on-line)
<a id="p179"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.1 Phòng ngừa bế tắc
Điều kiện tài nguyên găng
Giảm bớt mức độ găng của hệ thống
Tài nguyên phân chia được (file chỉ đọc): Sử dụng đồng thời
Tài nguyên không phân chia được: Sử dụng không đồng thời
Kỹ thuật SPOOL(Simultaneous peripheral operation on-line)
Không phân phối tài nguyên khi không thực sự cần thiết
Chỉ một số ít tiến trình có khả năng yêu cầu tài nguyên
P1 P2
Virtual printer
Printer daemon
Chỉ printer daemon mới làm việc
với máy in ⇒ Bế tắc cho tài
nguyên máy in bị hủy bỏ
Không phải tài nguyên nào cũng
dùng kỹ thuật SPOOL được
88 / 123


![os-lec-ch03 trang 179](../assets/os-lec-ch03/p0179.webp)


## Trang 180 — Điều kiện chờ đợi trước khi vào đoạn găng Nguyên tắc: Đảm bảo môt tiến trình xin tài nguyên chỉ khi không sở hữu bất kỳ tài nguyên nào khác Cung cấp trước
<a id="p180"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.1 Phòng ngừa bế tắc
Điều kiện chờ đợi trước khi vào đoạn găng
Nguyên tắc: Đảm bảo môt tiến trình xin tài nguyên chỉ khi không sở hữu bất kỳ tài nguyên nào khác
Cung cấp trước
Tiến trình xin toàn bộ tài nguyên ngay từ đầu và chỉ thực hiện khi đã có đầy đủ tài nguyên
Hiệu quả sử dụng tài nguyên thấp
Tiến trình chỉ sử dụng tài nguyên ở giai đoạn cuối?
Tổng số tài nguyên đòi hỏi vượt quá khả năng của hệ thống?
Giải phóng tài nguyên
Tiến trình giải phóng tất cả tài nguyên trước khi xin (xin lại) tài nguyên mới
Nhận xét
Tốc độ thực hiện tiến trình chậm
Phải đảm bảo dữ liệu được giữ trong tài nguyên tạm giải phóng không bị mất
89 / 123


![os-lec-ch03 trang 180](../assets/os-lec-ch03/p0180.webp)


## Trang 181–182 — Điều kiện chờ đợi trước khi vào đoạn găng: minh họa Băng từ
<a id="p182"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.1 Phòng ngừa bế tắc
Điều kiện chờ đợi trước khi vào đoạn găng: minh họa
Băng từ
Giai đoạn 2
Giai đoạn 1
Tiến trình gồm 2 giai đoạn
Sao chép dữ liệu từ băng từ sang một file trên đĩa từ
Sắp xếp dữ liệu trong file và đưa ra máy in
Phương pháp cung cấp trước
Xin cả băng từ, file trên đĩa và máy in
Lãng phí máy in giai đoạn đầu, băng từ giai đoạn cuối
90 / 123


![os-lec-ch03 trang 182](../assets/os-lec-ch03/p0182.webp)


## Trang 183–184 — Điều kiện chờ đợi trước khi vào đoạn găng: minh họa Băng từ
<a id="p184"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.1 Phòng ngừa bế tắc
Điều kiện chờ đợi trước khi vào đoạn găng: minh họa
Băng từ
Giai đoạn 2
Giai đoạn 1
Tiến trình gồm 2 giai đoạn
Sao chép dữ liệu từ băng từ sang một file trên đĩa từ
Sắp xếp dữ liệu trong file và đưa ra máy in
Phương pháp cung cấp trước
Xin cả băng từ, file trên đĩa và máy in
Lãng phí máy in giai đoạn đầu, băng từ giai đoạn cuối
Phương pháp giải phóng tài nguyên
Xin băng từ và file trên đĩa cho giai đoạn 1
90 / 123


![os-lec-ch03 trang 184](../assets/os-lec-ch03/p0184.webp)


## Trang 185–186 — Điều kiện chờ đợi trước khi vào đoạn găng: minh họa Băng từ
<a id="p186"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.1 Phòng ngừa bế tắc
Điều kiện chờ đợi trước khi vào đoạn găng: minh họa
Băng từ
Giai đoạn 2
Giai đoạn 1
Tiến trình gồm 2 giai đoạn
Sao chép dữ liệu từ băng từ sang một file trên đĩa từ
Sắp xếp dữ liệu trong file và đưa ra máy in
Phương pháp cung cấp trước
Xin cả băng từ, file trên đĩa và máy in
Lãng phí máy in giai đoạn đầu, băng từ giai đoạn cuối
Phương pháp giải phóng tài nguyên
Xin băng từ và file trên đĩa cho giai đoạn 1
Giải phóng băng từ và file trên đĩa
Xin file trên đĩa và máy in cho giai đoạn 2(Nếu không được?)
90 / 123


![os-lec-ch03 trang 186](../assets/os-lec-ch03/p0186.webp)


## Trang 187 — Điều kiện trưng dụng tài nguyên găng Nguyên tắc: cho phép trưng dụng tài nguyên khi cần thiết Tiến trình Pi xin tài nguyên Rj ⋆Rj sẵn có: Cung cấp Rj cho Pi ⋆Rj
<a id="p187"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.1 Phòng ngừa bế tắc
Điều kiện trưng dụng tài nguyên găng
Nguyên tắc: cho phép trưng dụng tài nguyên khi cần thiết
Tiến trình Pi xin tài nguyên Rj
⋆ Rj sẵn có: Cung cấp Rj cho Pi
⋆ Rj không sẵn: (Rj bị chiếm bởi tiến trình Pk)
Pk đang đợi tài nguyên
Trưng dụng Rj
từ Pk
và cung cấp cho Pi
theo yêu cầu
Thêm Rj
vào danh sách các tài nguyên đang thiếu của Pk
Pk
được thực hiện trở lại khi
♣ Có được tài nguyên đang thiếu
♣ Đòi lại được Rj
Pk đang thực hiện
Pi
phải đợi (không giải phóng tài nguyên)
Cho phép trưng dụng tài nguyên nhưng chỉ khi cần thiết
Chỉ áp dụng cho các tài nguyên có thể lưu trữ và khôi phục trạng thái dễ dàng (CPU, không gian nhớ ). Khó có thể áp dụng cho các tài nguyên như máy in
Một tiến trình bị trưng dụng nhiều lần ?
91 / 123


![os-lec-ch03 trang 187](../assets/os-lec-ch03/p0187.webp)


## Trang 188 — Điều kiện chờ đợi vòng tròn Đặt ra một thứ tự toàn cục của tất cả các kiểu tài nguyên
<a id="p188"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.1 Phòng ngừa bế tắc
Điều kiện chờ đợi vòng tròn
Đặt ra một thứ tự toàn cục của tất cả các kiểu tài nguyên
R = {R1, R2, . . . Rn} Tập tất cả các kiểu tài nguyên
Xây dựng hàm trật tự f : R → N
Hàm f được xây dựng dựa trên trật tự sử dụng các tài nguyên
⋆ f(Băng từ) = 1
⋆ f( Đĩa từ) = 5
⋆ f(Máy in) = 12
Tiến trình chỉ được yêu cầu tài nguyên theo trật tự tăng
Tiến trình chiếm giữ tài nguyên kiểu Rk chỉ được xin tài nguyên kiểu Rj thỏa mãn f (Rj
) > f (Rk
)
Tiến trình yêu cầu tới tài nguyên Rk sẽ phải giải phóng tất cả tài nguyên Ri thỏa mãn điều kiện f (Ri
) ≥ f (Rk
)
Chứng minh
Giả thiết bế tắc xảy ra giữa các tiến trình {P1
, P2
, . . . Pm}
R1
→ P1
→ R2
→ P2
⇒ f (R1
) < f (R2
)
R2
→ P2
→ R3
→ P3
⇒ f (R2
) < f (R3
) . . .
Rm → Pm → R1
→ P1
⇒ f (Rm
) < f (R1
)
f (R1
) < f (R2
) < . . . < f (Rm
) < f (R1
) ⇒Vô lý
92 / 123


![os-lec-ch03 trang 188](../assets/os-lec-ch03/p0188.webp)


## Trang 189 — Xửlý bếtắc Phòng ngừa bếtắc
<a id="p189"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
5 Xử lý bế tắc
Phòng ngừa bế tắc
Phòng tránh bế tắc
Nhận biết và khắc phục
93 / 123


![os-lec-ch03 trang 189](../assets/os-lec-ch03/p0189.webp)


## Trang 190–193 — Ví dụ P(S1) P(S2) S1 = 0 sửdụng R1
<a id="p193"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ
t
P1 P(S1) P(S2)
sử dụng R1
P2 P(S2) P(S1)
S1 = 0
S2 = 0
sử dụngR2
94 / 123


![os-lec-ch03 trang 193](../assets/os-lec-ch03/p0193.webp)


## Trang 194 — Ví dụ P(S1) P(S2) S1 = −1 sửdụng R1
<a id="p194"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ
t
P1 P(S1) P(S2)
sử dụng R1
P2 P(S2) P(S1) S2 = 0
sử dụngR2 yêu cầuR1
S1 = −1
94 / 123


![os-lec-ch03 trang 194](../assets/os-lec-ch03/p0194.webp)


## Trang 195 — Ví dụ P(S1) P(S2) S1 = −1 Deadlock sửdụng R1 yêu cầuR2
<a id="p195"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ
t
P1 P(S1) P(S2)
sử dụng R1
P2 P(S2) P(S1)
sử dụngR2 yêu cầuR1
S1 = −1
yêu cầuR2
S2 = −1
Deadlock
94 / 123


![os-lec-ch03 trang 195](../assets/os-lec-ch03/p0195.webp)


## Trang 196–199 — Ví dụ P(S1) P(S2) S1 = 0 Block(P2) sửdụng R1 sửdụng R2
<a id="p199"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ
t
P1 P(S1) P(S2)
sử dụng R1
P2 P(S2) P(S1)
S1 = 0
S2 = 1
yêu cầuR2
Block(P2)
sử dụng R2
94 / 123


![os-lec-ch03 trang 199](../assets/os-lec-ch03/p0199.webp)


## Trang 200 — Ví dụ P(S1) P(S2) S1 = 0 Block(P2) sửdụng R1
<a id="p200"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ
t
P1 P(S1) P(S2)
sử dụng R1
P2 P(S2) P(S1)
S1 = 0
S2 = 1
yêu cầuR2
Block(P2)
Nhận xét:
Biết được chuỗi yêu cầu/giải phóng tài nguyên của các tiến trình, hệ thống có thể đưa ra được chiến lược phân phối tài nguyên (chấp thuận hay phải đợi) cho mọi yêu cầu để bế tắc không xảy ra.
94 / 123


![os-lec-ch03 trang 200](../assets/os-lec-ch03/p0200.webp)


## Trang 201–204 — Nguyên tắc Phải biết trước các thông tin vềtiến trình và tài nguyên Quyết định dựa trên kết quảkiểm tra trạng thái cung cấp tài nguyên (Resource-Allocation Stat
<a id="p204"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Nguyên tắc
Phải biết trước các thông tin về tiến trình và tài nguyên
Tiến trình phải khai báo lượng tài nguyên lớn nhất mỗi loại sẽ yêu cầu khi thực hiện
Quyết định dựa trên kết quả kiểm tra trạng thái cung cấp tài nguyên (Resource-Allocation State) -Trạng thái hệ thống
Trạng thái cung cấp tài nguyên xác định bởi các thông số
Số đơn vị tài nguyên có sẵn trong hệ thống
Số đơn vị tài nguyên đã được cấp cho mỗi tiến trình
Số đơn vị tài nguyên lớn nhất mỗi tiến trình có thể yêu cầu
Nếu hệ thống an toàn, sẽ đáp ứng cho yêu cầu
Thực hiện kiểm tra mỗi khi nhận được yêu cầu tài nguyên
Mục đích: Đảm bảo trạng thái hệ thống luôn an toàn
Thời điểm ban đầu (chưa c/cấp tài nguyên), hệ thống an toàn
Hệ thống chỉ cung cấp tài nguyên khi vẫn đảm bảo an toàn
⇒Hệ thống chuyển từ trạng thái an toàn này sang trạng thái an toàn khác
Trạng thái an toàn của hệ thống là gì?
95 / 123


![os-lec-ch03 trang 204](../assets/os-lec-ch03/p0204.webp)


## Trang 205 — Trạng thái của hệ thống là an toàn khi
<a id="p205"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Trạng thái an toàn
Trạng thái của hệ thống là an toàn khi
Có thể cung cấp tài nguyên cho từng tiến trình (đến yêu cầu lớn nhất) theo một trật tự nào đấy mà không xảy ra bế tắc
Tồn tại chuỗi an toàn của tất cả các
tiến trình
96 / 123


![os-lec-ch03 trang 205](../assets/os-lec-ch03/p0205.webp)


## Trang 206–209 — Chuỗi an toàn Chuỗi tiến trình P={P1, P2, . . . , Pn} là an toàn nếu Với mỗi tiến trình Pi, mọi yêu cầu tài nguyên trong tương lai đều có thểđáp ứng nhờvào Lượn
<a id="p209"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Chuỗi an toàn
Chuỗi tiến trình P={P1, P2, . . . , Pn} là an toàn nếu
Với mỗi tiến trình Pi , mọi yêu cầu tài nguyên trong tương lai đều có thể đáp ứng nhờ vào
Lượng tài nguyên hiện có trong hệ thống
Tài nguyên đang chiếm giữ bởi tất cả các tiến trình Pj (j < i)
Trong chuỗi an toàn, khi Pi yêu cầu tài nguyên
Nếu không thể đáp ứng ngay lập tức, Pi đợi cho tới khi Pj kết thúc (j < i)
Khi Pj kết thúc và giải phóng tài nguyên, Pi sẽ nhận được tài nguyên cần thiết, thực hiện, giải phóng các tài nguyên đã được cung cấp và kết thúc
Trong chuỗi an toàn
Khi Pi kết thúc và giải phóng tài nguyên ⇒ Pi+1 sẽ nhận được tài nguyên cần thiêt và kết thúc được . . .
Tất cả các tiến trình trong chuỗi an toàn đều kết thúc được
Lưu ý: P1 chỉ có thể kết thúc bởi tài nguyên hệ thống đang
97 / 123


![os-lec-ch03 trang 209](../assets/os-lec-ch03/p0209.webp)


## Trang 210 — Ví dụ minh họa Xem xét hệ thống gồm
<a id="p210"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa
Xem xét hệ thống gồm
3 tiến trình P1, P2, P3 và 1 tài nguyên R có 12 đơn vị
Các tiến trình (P1, P2, P3
) có thể yêu cầu tối đa tới (10, 4, 9)
đơn vị tài nguyên R
Tại thời điểm t0, các tiến trình (P1
, P2
, P3
) đã được cấp
(5, 2, 2) đơn vị tài nguyên R
98 / 123


![os-lec-ch03 trang 210](../assets/os-lec-ch03/p0210.webp)


## Trang 211–212 — Ví dụ minh họa Xem xét hệ thống gồm
<a id="p212"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa
Xem xét hệ thống gồm
3 tiến trình P1, P2, P3 và 1 tài nguyên R có 12 đơn vị
Các tiến trình (P1
, P2
, P3
) có thể yêu cầu tối đa tới (10, 4, 9)
đơn vị tài nguyên R
Tại thời điểm t0, các tiến trình (P1, P2, P3
) đã được cấp
(5, 2, 2) đơn vị tài nguyên R
Tại thời điểm hiện tại (t0) hệ thống có an toàn?
Hệ thống đã cấp (5 + 2 + 2) đơn vị, vậy còn lại 3 đơn vị
Các tiến trình (P1
, P2
, P3
) còn có thể yêu cầu (5, 2, 7) đơn vị
Với 3 đơn vị hiện có, mọi yêu cầu của P2 đều đáp ứng được
⇒ P2 chắc chắn kết thúc được và sẽ giải phóng 2 đơn vị R
Với 3 + 2 đơn vị, P1 chắc chắn kết thúc,sẽ giải phóng 5 đơn vị
Với 3 + 2 + 5 đơn vị P3 chắc chắn kết thúc được
Ở thời điểm t0 các tiến trình P1, P2, P3 đều chắc chắn kết thúc
⇒ hệ thống an toàn với dãy an toàn (P2, P1, P3)
98 / 123


![os-lec-ch03 trang 212](../assets/os-lec-ch03/p0212.webp)


## Trang 213–215 — Ví dụ minh họa Xem xét hệ thống gồm
<a id="p215"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa
Xem xét hệ thống gồm
3 tiến trình P1, P2, P3 và 1 tài nguyên R có 12 đơn vị
Các tiến trình (P1, P2, P3
) có thể yêu cầu tối đa tới (10, 4, 9)
đơn vị tài nguyên R
Tại thời điểm t0, các tiến trình (P1
, P2
, P3
) đã được cấp
(5, 2, 2) đơn vị tài nguyên R
Tại thời điểm t1, tiến trình P3 yêu cầu và được cấp 1 đơn vị tài nguyên R. Hệ thống có an toàn?
Với 2 đơn vị hiện có, mọi yêu cầu của P2 đều đáp ứng được
⇒ P2 chắc chắn kết thúc, giải phóng 2 đơn vị R
Khi P2 kết thúc số tài nguyên sẵn có trong hệ thống là 4
Với 4 đơn vị tài nguyên, P1 và P3 đều có thể phải đợi khi xin thêm 5 đơn vị tài nguyên
Vậy hệ thống không an toàn với dãy (P1, P3
)
Nhận xét: Tại thời điểm t1 nếu tiến trình P3 phải đợi khi yêu cầu thêm 1 đơn vị tài nguyên, bế tắc sẽ được loại trừ
98 / 123


![os-lec-ch03 trang 215](../assets/os-lec-ch03/p0215.webp)


## Trang 216–218 — Phòng tránh bế tắc Nhận xét
<a id="p218"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Phòng tránh bế tắc
Nhận xét
Hệ thống an toàn ⇒ Các tiến trình đều có thể kết thúc được
⇒ không xảy ra bế tắc
Hệ thống không an toàn ⇒ Có khả năng xảy ra bế tắc
Phương pháp
Không để hệ thống rơi vào tình trạng không an toàn
Kiểm tra mọi yêu cầu tài nguyên
Nếu hệ thống vẫn an toàn khi cung cấp ⇒ Cung cấp
Nếu hệ thống không an toàn khi cung cấp ⇒ Phải đợi
Thuật toán
Thuật toán dựa vào đồ thị cung cấp tài nguyên
Thuật toán người quản lý nhà băng
99 / 123


![os-lec-ch03 trang 218](../assets/os-lec-ch03/p0218.webp)


## Trang 219–222 — Thuật toán dựa vào đồthịcung cấp tài nguyên Sửdụng khi mỗi kiểu tài nguyên chỉcó 1 đơn vị Thêm vào đồthịloại cung mới: cung đòi hỏi/cung dựbáo Pi →Rj
<a id="p222"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Thuật toán dựa vào đồ thị cung cấp tài nguyên
Sử dụng khi mỗi kiểu tài nguyên chỉ có 1 đơn vị
Có chu trình, sẽ có bế tắc
Thêm vào đồ thị loại cung mới: cung đòi hỏi/cung dự báo
Pi → Rj
Cùng hướng với cung yêu cầu, thể hiện trong đồ thị −− >
Cho biết Pi có thể yêu cầu Rj trong tương lai
Tiến trình khi tham gia hệ thống, phải thêm tất cả các cung đòi hỏi tương ứng vào đồ thị
Khi Pi yêu cầu Rj , cung đòi hỏi Pi → Rj chuyển thành cung yêu cầu Pi → Rj
Khi Pi giải phóng Rj , cung sử dụng Rj → Pi chuyển thành cung đòi hỏi Pi → Rj
Thuật toán: Yêu cầu tài nguyên Rj của tiến trình Pi được thỏa mãn chỉ khi việc chuyển cung yêu cầu Pi → Rj thành cung sử dụng Rj → Pi không tạo chu trình trên đồ thị
Không chu trình: Hệ thống an toàn
Có chu trình: Việc cung cấp tài nguyên đẩy hệ thống vào tình
100 / 123


![os-lec-ch03 trang 222](../assets/os-lec-ch03/p0222.webp)


## Trang 223–230 — Ví dụ Hệthống: 2 tiến trình P1, P2 và 2 tài nguyên R1, R2, mỗi loại 1 đơn vị P1 yêu cầu tài nguyên R1
<a id="p230"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ
P1 P2
R1
R2
Hệ thống: 2 tiến trình P1, P2 và 2 tài
nguyên R1, R2, mỗi loại 1 đơn vị
P1 có thể xin R1
, R2 trong tương lai
P1 có thể xin R1
, R2 trong tương lai
P1 yêu cầu tài nguyên R1
Cung đòi hỏi trở thành cung yêu cầu
Yêu cầu của P1 được đáp ứng
Cung yêu cầu thành cung sử dụng
P2 yêu cầu tài nguyên R2 ⇒ cung đòi
hỏi trở thành cung yêu cầu P2 → R2
Nếu đáp ứng
⇒Cung yêu cầu thành cung sử dụng
⇒ Khi P1 yêu cầu R2
⇒ P1 phải đợi
⇒ Khi P2 yêu cầu R1
⇒ P2 phải đợi
Hệ thống bế tắc
101 / 123


![os-lec-ch03 trang 230](../assets/os-lec-ch03/p0230.webp)


## Trang 231–232 — Ví dụ Hệthống: 2 tiến trình P1, P2 và 2 tài nguyên R1, R2, mỗi loại 1 đơn vị P1 yêu cầu tài nguyên R1
<a id="p232"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ
P1 P2
R1
R2
Hệ thống: 2 tiến trình P1, P2 và 2 tài
nguyên R1, R2, mỗi loại 1 đơn vị
P1 có thể xin R1
, R2 trong tương lai
P1 có thể xin R1
, R2 trong tương lai
P1 yêu cầu tài nguyên R1
Cung đòi hỏi trở thành cung yêu cầu
Yêu cầu của P1 được đáp ứng
Cung yêu cầu thành cung sử dụng
P2 yêu cầu tài nguyên R2 ⇒ cung đòi
hỏi trở thành cung yêu cầu P2 → R2
Nếu đáp ứng
⇒Cung yêu cầu thành cung sử dụng
⇒ Khi P1 yêu cầu R2
⇒ P1 phải đợi
⇒ Khi P2 yêu cầu R1
⇒ P2 phải đợi
Hệ thống bế tắc
Yêu cầu của P2 không được đáp ứng
101 / 123


![os-lec-ch03 trang 232](../assets/os-lec-ch03/p0232.webp)


## Trang 233 — Thuật toán người quản lý nhà băng: Giới thiệu Thích hợp cho các hệthống gồm các kiểu tài nguyên có nhiều đơn vị Một tiến trình mới xuất hiện trong hệthống cần k
<a id="p233"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Thuật toán người quản lý nhà băng: Giới thiệu
Thích hợp cho các hệ thống gồm các kiểu tài nguyên có nhiều đơn vị
Một tiến trình mới xuất hiện trong hệ thống cần khai báo số đơn vị lớn nhất của mỗi kiểu tài nguyên sẽ sử dụng
Không được vượt quá tổng số tài nguyên của hệ thống
Khi một tiến trình yêu cầu tài nguyên, hệ thống kiểm tra liệu đáp ứng cho yêu cầu hệ thống có còn an toàn không
Nếu hệ thống vẫn an toàn ⇒ Cung cấp tài nguyên cho yêu cầu
Nếu hệ thống không an toàn ⇒ Tiến trình phải đợi
Thuật toán cần
Các cấu trúc dữ liệu biểu diễn trạng thái phân phối tài nguyên
Thuật toán kiểm tra tình trạng an toàn của hệ thông
Thuật toán yêu cầu tài nguyên
102 / 123


![os-lec-ch03 trang 233](../assets/os-lec-ch03/p0233.webp)


## Trang 234 — Các cấu trúc dữliệu I Hệthống n sốtiến trình trong hệthống m sốkiểu tài nguyên trong hệthống Các cấu trúc dữliệu
<a id="p234"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Các cấu trúc dữ liệu I
Hệ thống
n số tiến trình trong hệ thống
m số kiểu tài nguyên trong hệ thống
Các cấu trúc dữ liệu
Available Vector chiều dài m cho biết số đơn vị tài nguyên sẵn có trong hệ thống. (Available[3] = 8 ⇒?)
Max Ma trận n ∗ m cho biết số lượng lớn nhất mỗi kiểu tài nguyên của từng tiến trình. (Max[2,3] = 5 ⇒?)
Allocation Ma trận n ∗ m cho biết số lượng mỗi kiểu tài nguyên đã cấp cho tiến trình. (Allocation[2,3] = 2 ⇒?)
Need Ma trận n ∗ m chỉ ra số lượng mỗi kiểu tài nguyên còn cần đến của từng tiến trình. Need[2,3] = 3 ⇒?)
Need[i][j] = Max[i][j] - Allocation[i][j]
103 / 123


![os-lec-ch03 trang 234](../assets/os-lec-ch03/p0234.webp)


## Trang 235 — Các cấu trúc dữ liệu II Quy ước X, Y là các vector độ dài n
<a id="p235"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Các cấu trúc dữ liệu II
Quy ước
X, Y là các vector độ dài n
X ≤ Y ⇔ X[i] ≤ Y [i] ∀i = 1, 2, . . . , n
Các dòng của ma trận Max,Yêu cầu, Cung cấp được xử lý như các vector
Thuật toán tính toán trên các vector
Các cấu trúc cục bộ
Work vector độ dài m cho biết mỗi tài nguyên còn bao nhiêu
Finish vector độ dài n, kiểu logic cho biết tiến trình có chắc chắn kết thúc không
104 / 123


![os-lec-ch03 trang 235](../assets/os-lec-ch03/p0235.webp)


## Trang 236 — Thuật toán kiểm tra An toàn BOOL Safe(Current Resource-Allocation State){ Work←Available for (i : 1 →n) Finish[i]←false flag←true While(flag){
<a id="p236"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Thuật toán kiểm tra An toàn
BOOL Safe(Current Resource-Allocation State){
Work←Available
for (i : 1 → n) Finish[i]←false
flag← true
While(flag){
flag←false
for (i : 1 → n) do
if(Finish[i]=false AND Need[i] ≤Work){
Finish[i]← true
Work ← Work+Allocation[i]
flag← true
}//endif
}//endwhile
for (i : 1 → n) if (Finish[i]=false)return false
return true;
}//End function
105 / 123


![os-lec-ch03 trang 236](../assets/os-lec-ch03/p0236.webp)


## Trang 237 — Ví dụminh họa Xét hệthống gồm 5 tiến trình P0, P1, P2, P3, P4 và 3 tài nguyên R0, R1, R2 Yêu cầu tài nguyên lớn nhất và lượng tài nguyên đã cấp của mỗi tiến trì
<a id="p237"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa
Xét hệ thống gồm 5 tiến trình P0, P1, P2, P3, P4 và 3 tài nguyên R0, R1, R2
Tài nguyên R0 có 10 đơn vị, R1 có 5 đơn vị, R2 có 7 đơn vị
Yêu cầu tài nguyên lớn nhất và lượng tài nguyên đã cấp của mỗi tiến trình
R0 R1 R2
P0 7 5 3
P1 3 2 2
P2 9 0 2
P3 2 2 2
P4 4 3 3
Max
R0 R1 R2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
Hệ thống có an toàn?
Tiến trình P0 yêu cầu thêm 2 đơn vị R0 và 1 đơn vị R2?
Tiến trình P4 yêu cầu thêm 2 đơn vị R0 và 3 đơn vị R1?
Tiến trình P2 yêu cầu thêm 1 đơn vị R1 và 1 đơn vị R2?
Tiến trình P1 yêu cầu thêm 2 đơn vị R1 và 1 đơn vị R2?
106 / 123


![os-lec-ch03 trang 237](../assets/os-lec-ch03/p0237.webp)


## Trang 238–240 — Ví dụ minh họa : Kiểm tra tính an toàn Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2) Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
<a id="p240"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : Kiểm tra tính an toàn
Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2)
Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
R0 R1 R2
P0 7 5 3
P1 3 2 2
P2 9 0 2
P3 2 2 2
P4 4 3 3
Max
R0 R1 R2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F F F F F
Work (3, 3, 2)
107 / 123


![os-lec-ch03 trang 240](../assets/os-lec-ch03/p0240.webp)


## Trang 241 — Ví dụ minh họa : Kiểm tra tính an toàn Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2) Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
<a id="p241"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : Kiểm tra tính an toàn
Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2)
Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
R0 R1 R2
P0 7 5 3
P1 3 2 2
P2 9 0 2
P3 2 2 2
P4 4 3 3
Max
R0 R1 R2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F F F F F
Work (3, 3, 2)
107 / 123


![os-lec-ch03 trang 241](../assets/os-lec-ch03/p0241.webp)


## Trang 242 — Ví dụ minh họa : Kiểm tra tính an toàn Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2) Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
<a id="p242"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : Kiểm tra tính an toàn
Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2)
Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
R0 R1 R2
P0 7 5 3
P1 3 2 2
P2 9 0 2
P3 2 2 2
P4 4 3 3
Max
R0 R1 R2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F F F F F
Work (3, 3, 2)
107 / 123


![os-lec-ch03 trang 242](../assets/os-lec-ch03/p0242.webp)


## Trang 243 — Ví dụ minh họa : Kiểm tra tính an toàn Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2) Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
<a id="p243"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : Kiểm tra tính an toàn
Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2)
Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
R0 R1 R2
P0 7 5 3
P1 3 2 2
P2 9 0 2
P3 2 2 2
P4 4 3 3
Max
R0 R1 R2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F T F F F
Work (5, 3, 2)
107 / 123


![os-lec-ch03 trang 243](../assets/os-lec-ch03/p0243.webp)


## Trang 244 — Ví dụ minh họa : Kiểm tra tính an toàn Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2) Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
<a id="p244"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : Kiểm tra tính an toàn
Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2)
Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
R0 R1 R2
P0 7 5 3
P1 3 2 2
P2 9 0 2
P3 2 2 2
P4 4 3 3
Max
R0 R1 R2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F T F F F
Work (5, 3, 2)
107 / 123


![os-lec-ch03 trang 244](../assets/os-lec-ch03/p0244.webp)


## Trang 245 — Ví dụ minh họa : Kiểm tra tính an toàn Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2) Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
<a id="p245"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : Kiểm tra tính an toàn
Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2)
Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
R0 R1 R2
P0 7 5 3
P1 3 2 2
P2 9 0 2
P3 2 2 2
P4 4 3 3
Max
R0 R1 R2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F T F T F
Work (7, 4, 3)
107 / 123


![os-lec-ch03 trang 245](../assets/os-lec-ch03/p0245.webp)


## Trang 246 — Ví dụ minh họa : Kiểm tra tính an toàn Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2) Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
<a id="p246"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : Kiểm tra tính an toàn
Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2)
Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
R0 R1 R2
P0 7 5 3
P1 3 2 2
P2 9 0 2
P3 2 2 2
P4 4 3 3
Max
R0 R1 R2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F T F T T
Work (7, 4, 5)
107 / 123


![os-lec-ch03 trang 246](../assets/os-lec-ch03/p0246.webp)


## Trang 247 — Ví dụ minh họa : Kiểm tra tính an toàn Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2) Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
<a id="p247"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : Kiểm tra tính an toàn
Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2)
Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
R0 R1 R2
P0 7 5 3
P1 3 2 2
P2 9 0 2
P3 2 2 2
P4 4 3 3
Max
R0 R1 R2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F T F T T
Work (7, 4, 5)
107 / 123


![os-lec-ch03 trang 247](../assets/os-lec-ch03/p0247.webp)


## Trang 248 — Ví dụ minh họa : Kiểm tra tính an toàn Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2) Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
<a id="p248"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : Kiểm tra tính an toàn
Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2)
Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
R0 R1 R2
P0 7 5 3
P1 3 2 2
P2 9 0 2
P3 2 2 2
P4 4 3 3
Max
R0 R1 R2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish T T F T T
Work (7, 5, 5)
107 / 123


![os-lec-ch03 trang 248](../assets/os-lec-ch03/p0248.webp)


## Trang 249–250 — Ví dụ minh họa : Kiểm tra tính an toàn Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2) Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
<a id="p250"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : Kiểm tra tính an toàn
Số tài nguyên còn sẵn trong hệ thống (R0, R1, R2) =(3, 3, 2)
Yêu cầu còn lại của mỗi tiến trình (Need = Max - Allocation)
R0 R1 R2
P0 7 5 3
P1 3 2 2
P2 9 0 2
P3 2 2 2
P4 4 3 3
Max
R0 R1 R2
P0 0 1 0
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 7 4 3
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish T T T T T
Work (10, 5, 7)
Hệ thống an toàn (P1, P3, P4, P0, P2)
107 / 123


![os-lec-ch03 trang 250](../assets/os-lec-ch03/p0250.webp)


## Trang 251 — Thuật toán yêu cầu tài nguyên Request[i] Vector yêu cầu tài nguyên của tiến trình Pi Khi Pi yêu cầu tài nguyên, hệthống thực hiện
<a id="p251"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Thuật toán yêu cầu tài nguyên
Request[i] Vector yêu cầu tài nguyên của tiến trình Pi
Request[3,2] = 2: Tiến trình P3 yêu cầu 2 đơn vị tài nguyên R2
Khi Pi yêu cầu tài nguyên, hệ thống thực hiện
1 if(Request[i]>Need[i])
Error(Yêu cầu vượt quá khai báo tài nguyên)
2 if(Request[i]>Available)
Block(Không đủ tài nguyên, tiến trình phải đợi)
3 Thiết lập trạng thái phân phối tài nguyên mới cho hệ thống
Available = Available - Request[i]
Allocation[i] = Allocation[i] + Request[i]
Need[i] = Need[i] - Request[i]
4 Phân phối tài nguyên dựa trên kết quả kiểm tra tính an toàn của trạng thái phân phối tài nguyên mới if(Safe(New Resource Allocation State))
Phân phối cho Pi theo yêu cầu
else
Tiến trình Pi phải đợi
Khôi phục lại trạng thái cũ (Available, Allocation,Need)
108 / 123


![os-lec-ch03 trang 251](../assets/os-lec-ch03/p0251.webp)


## Trang 252–254 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p254"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F F F F F
Work (1, 3, 1)
109 / 123


![os-lec-ch03 trang 254](../assets/os-lec-ch03/p0254.webp)


## Trang 255 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p255"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F F F F F
Work (1, 3, 1)
109 / 123


![os-lec-ch03 trang 255](../assets/os-lec-ch03/p0255.webp)


## Trang 256 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p256"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F F F F F
Work (1, 3, 1)
109 / 123


![os-lec-ch03 trang 256](../assets/os-lec-ch03/p0256.webp)


## Trang 257 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p257"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F F F F F
Work (1, 3, 1)
109 / 123


![os-lec-ch03 trang 257](../assets/os-lec-ch03/p0257.webp)


## Trang 258 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p258"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F F F F F
Work (1, 3, 1)
109 / 123


![os-lec-ch03 trang 258](../assets/os-lec-ch03/p0258.webp)


## Trang 259 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p259"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F F F T F
Work (3, 4, 2)
109 / 123


![os-lec-ch03 trang 259](../assets/os-lec-ch03/p0259.webp)


## Trang 260 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p260"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F F F T F
Work (3, 4, 2)
109 / 123


![os-lec-ch03 trang 260](../assets/os-lec-ch03/p0260.webp)


## Trang 261 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p261"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F F F T F
Work (3, 4, 2)
109 / 123


![os-lec-ch03 trang 261](../assets/os-lec-ch03/p0261.webp)


## Trang 262 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p262"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F F F T F
Work (3, 4, 2)
109 / 123


![os-lec-ch03 trang 262](../assets/os-lec-ch03/p0262.webp)


## Trang 263 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p263"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F T F T F
Work (5, 4, 2)
109 / 123


![os-lec-ch03 trang 263](../assets/os-lec-ch03/p0263.webp)


## Trang 264 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p264"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F T F T F
Work (5, 4, 2)
109 / 123


![os-lec-ch03 trang 264](../assets/os-lec-ch03/p0264.webp)


## Trang 265 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p265"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F T F T T
Work (5, 4, 4)
109 / 123


![os-lec-ch03 trang 265](../assets/os-lec-ch03/p0265.webp)


## Trang 266 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p266"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish F T F T T
Work (5, 4, 4)
109 / 123


![os-lec-ch03 trang 266](../assets/os-lec-ch03/p0266.webp)


## Trang 267 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p267"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish T T F T T
Work (7, 5, 5)
109 / 123


![os-lec-ch03 trang 267](../assets/os-lec-ch03/p0267.webp)


## Trang 268–269 — Ví dụ minh họa : P0 yêu cầu (2, 0, 1) Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp Nếu cung cấp : Available = ( 1, 3, 1)
<a id="p269"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa : P0 yêu cầu (2, 0, 1)
Request[0]≤Available ((2, 0, 1) ≤ (3, 3, 2)) ⇒ Có thể cung cấp
Nếu cung cấp : Available = ( 1, 3, 1)
R0 R1 R2
P0 2 1 1
P1 2 0 0
P2 3 0 2
P3 2 1 1
P4 0 0 2
Allocation
R0 R1 R2
P0 5 4 2
P1 1 2 2
P2 6 0 0
P3 0 1 1
P4 4 3 1
Need
Thực hiện thuật toán an toàn
Tiến trình P0 P1 P2 P3 P4
Finish T T T T T
Work (10, 5, 7)
Hệ thống an toàn ⇒Yêu cầu được chấp nhận
109 / 123


![os-lec-ch03 trang 269](../assets/os-lec-ch03/p0269.webp)


## Trang 270–272 — Ví dụminh họa (tiếp tục) Tiến trình P4 yêu cầu thêm 2 đơn vịR0 và 3 đơn vịR1 ⇒Không đủtài nguyên, P4 phải đợi Tiến trình P2 yêu cầu thêm 1 đơn vịR1 và 1 đơn vịR
<a id="p272"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.2 Phòng tránh bế tắc
Ví dụ minh họa (tiếp tục)
Tiến trình P4 yêu cầu thêm 2 đơn vị R0 và 3 đơn vị R1
Request[4] = (2, 3, 0)
Available = (1, 3, 1)
⇒ Không đủ tài nguyên, P4 phải đợi
Tiến trình P2 yêu cầu thêm 1 đơn vị R1 và 1 đơn vị R2
Request[2] = (0, 1, 1) ≰ (6, 0, 0) = Need[2]
⇒ Lỗi Yêu cầu vượt quá khai báo tài nguyên
Tiến trình P1 yêu cầu thêm 2 đơn vị R1 và 1 đơn vị R2
Request[1]≤Available ((0, 2, 1) ≤ (1, 3, 1)) ⇒ Có thể cung cấp
Nếu cung cấp
Available = (1 , 1, 0)
Need[1] = (1 , 0, 1)
Thực hiện thuật toán an toàn
⇒ Tất cả các tiến trình đều có thể không kết thúc
⇒ Nếu chấp nhận, hệ thống rơi vào trạng thái không an toàn
⇒ Đủ tài nguyên nhưng không cung cấp. P1 phải đợi
110 / 123


![os-lec-ch03 trang 272](../assets/os-lec-ch03/p0272.webp)


## Trang 273 — Xửlý bếtắc Phòng ngừa bếtắc
<a id="p273"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
5 Xử lý bế tắc
Phòng ngừa bế tắc
Phòng tránh bế tắc
Nhận biết và khắc phục
111 / 123


![os-lec-ch03 trang 273](../assets/os-lec-ch03/p0273.webp)


## Trang 274–276 — Giới thiệu Nguyên tắc
<a id="p276"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Giới thiệu
Nguyên tắc
Không áp dụng các biện pháp phòng ngừa hoặc phòng tránh, để cho bế tắc xảy ra
Định kỳ kiểm tra xem bế tắc có đang xảy ra không. Nếu có tìm cách khắc phục
Để thực hiện, hệ thống phải cung cấp
Thuật toán xác định hệ thống đang bế tắc không
Thuật toán chữa bế tắc
Nhận biết bế tắc
Thuật toán dựa trên đồ thị cung cấp tài nguyên
Thuật toán chỉ ra bế tắc tổng quát
Khắc phục bế tắc
Kết thúc tiến trình
Trưng dụng tài nguyên
112 / 123


![os-lec-ch03 trang 276](../assets/os-lec-ch03/p0276.webp)


## Trang 277–280 — Thuận toán dựa trên đồthịcung cấp tài nguyên Áp dụng khi mỗi tài nguyên trong hệthống có một đơn vị Kiểm tra hệthống có bếtắc bằng cách kiểm tra chu trình trên 
<a id="p280"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Thuận toán dựa trên đồ thị cung cấp tài nguyên
Áp dụng khi mỗi tài nguyên trong hệ thống có một đơn vị
Kiểm tra hệ thống có bế tắc bằng cách kiểm tra chu trình trên đồ thị
Nếu trên đồ thị có chu trình, hệ thống đang bế tắc
Định kỳ gọi tới các thuật toán kiểm tra chu trình trên đồ thị
Thuật toán đòi hỏi n2 thao tác (n: số đỉnh của đồ thị)
Sử dụng đồ thị chờ đợi - phiên bản thu gọn của đồ thị cung cấp tài nguyên
Chỉ có các đỉnh dạng tiến trình
Cung chờ đợi Pi → Pj : Tiến trình Pi đang đợi tiến trình Pj giải phóng tài nguyên Pi cần
Cung chờ đợi Pi → Pj tồn tại trên đồ thị đợi khi và chỉ khi trên đồ thị phân phối tài nguyên tương ứng tồn tại đồng thời cung yêu cầu Pi → R và cung sử dụngR → Pj
113 / 123


![os-lec-ch03 trang 280](../assets/os-lec-ch03/p0280.webp)


## Trang 281 — Đồ thị chờ đợi: Ví dụ
<a id="p281"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Đồ thị chờ đợi: Ví dụ
P1 P2 P3
P4
P5
R1 R2
R3 R4 R5
114 / 123


![os-lec-ch03 trang 281](../assets/os-lec-ch03/p0281.webp)


## Trang 282 — Đồ thị chờ đợi: Ví dụ
<a id="p282"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Đồ thị chờ đợi: Ví dụ
P1 P2 P3
P4
P5
R1 R2
R3 R4 R5
114 / 123


![os-lec-ch03 trang 282](../assets/os-lec-ch03/p0282.webp)


## Trang 283 — Đồthịchờđợi
<a id="p283"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Đồ thị chờ đợi: Ví dụ
P1 P2 P3
P4
P5
R1 R2
R3 R4 R5
P1 P2 P3
P4
P5
Đồ thị chờ đợi
114 / 123


![os-lec-ch03 trang 283](../assets/os-lec-ch03/p0283.webp)


## Trang 284 — Thuật toán chỉra bếtắc tổng quát : Giới thiệu Sửdụng cho các hệthống có các kiểu tài nguyên gồm nhiều đơn vị Thuật toán tương tựthuật toán người quản lý nhà băn
<a id="p284"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Thuật toán chỉ ra bế tắc tổng quát : Giới thiệu
Sử dụng cho các hệ thống có các kiểu tài nguyên gồm nhiều đơn vị
Thuật toán tương tự thuật toán người quản lý nhà băng
Các cấu trúc dữ liệu
Available Vector độ dài m: Tài nguyên sẵn có trong hệ thống
Allocation Ma trận n ∗ m: Tài nguyên đã cấp cho tiến trình
Request Ma trận n ∗ m Tài nguyên tiến trình yêu cầu
Các cấu trúc cục bộ
Work Vector độ dài m cho biết tài nguyên hiện đang có
Finish Vector độ dài n cho biết tiến trình có thể kết thúc không
Các qui ước
Quan hệ ≤ giữa các Vector
Xử lý các dòng ma trận n ∗ m như các vector
115 / 123


![os-lec-ch03 trang 284](../assets/os-lec-ch03/p0284.webp)


## Trang 285–288 — Thuật toán chỉ ra bế tắc tổng quát
<a id="p288"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Thuật toán chỉ ra bế tắc tổng quát
BOOL Deadlock(Current Resource-Allocation State){
Work←Available
For (i : 1 → n)
if(Allocation[i]̸= 0) Finish[i]←false
else Finish[i]=true;//Allocation= 0 không nằm trong chu trình đợi flag← true
While(flag){
flag←false
for (i : 1 → n) do//Giả thiết tối ưu, đây là yêu cầu cuối
if(Finish[i]=false AND Request[i] ≤Work){
Finish[i]← true
Work ← Work+Allocation[i]
flag← true
}//endif
}//endwhile
for (i : 1 → n) if (Finish[i]=false) return true;
return false;//Finish[i] = false, tiến trình Pi đang bị bế tắc
}//End function
116 / 123


![os-lec-ch03 trang 288](../assets/os-lec-ch03/p0288.webp)


## Trang 289–291 — Ví dụminh họa 5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2 Trạng thái cung cấp tài nguyên tại thời điểm t0
<a id="p291"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa
5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2
Tài nguyên R0 có 7 đơn vị, R1 có 2 đơn vị, R2 có 6 đơn vị
Trạng thái cung cấp tài nguyên tại thời điểm t0
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 0
P3 1 0 0
P4 6 0 2
Request
Tài nguyên hiện có (R0, R1, R2) =(0, 0, 0)
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish F F F F F
Work (0, 0, 0)
117 / 123


![os-lec-ch03 trang 291](../assets/os-lec-ch03/p0291.webp)


## Trang 292 — Ví dụminh họa 5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2 Trạng thái cung cấp tài nguyên tại thời điểm t0
<a id="p292"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa
5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2
Tài nguyên R0 có 7 đơn vị, R1 có 2 đơn vị, R2 có 6 đơn vị
Trạng thái cung cấp tài nguyên tại thời điểm t0
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 0
P3 1 0 0
P4 6 0 2
Request
Tài nguyên hiện có (R0, R1, R2) =(0, 0, 0)
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish F F F F F
Work (0, 0, 0)
117 / 123


![os-lec-ch03 trang 292](../assets/os-lec-ch03/p0292.webp)


## Trang 293 — Ví dụminh họa 5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2 Trạng thái cung cấp tài nguyên tại thời điểm t0
<a id="p293"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa
5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2
Tài nguyên R0 có 7 đơn vị, R1 có 2 đơn vị, R2 có 6 đơn vị
Trạng thái cung cấp tài nguyên tại thời điểm t0
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 0
P3 1 0 0
P4 6 0 2
Request
Tài nguyên hiện có (R0, R1, R2) =(0, 0, 0)
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F F F F
Work (0, 1, 0)
117 / 123


![os-lec-ch03 trang 293](../assets/os-lec-ch03/p0293.webp)


## Trang 294 — Ví dụminh họa 5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2 Trạng thái cung cấp tài nguyên tại thời điểm t0
<a id="p294"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa
5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2
Tài nguyên R0 có 7 đơn vị, R1 có 2 đơn vị, R2 có 6 đơn vị
Trạng thái cung cấp tài nguyên tại thời điểm t0
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 0
P3 1 0 0
P4 6 0 2
Request
Tài nguyên hiện có (R0, R1, R2) =(0, 0, 0)
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F F F F
Work (0, 1, 0)
117 / 123


![os-lec-ch03 trang 294](../assets/os-lec-ch03/p0294.webp)


## Trang 295 — Ví dụminh họa 5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2 Trạng thái cung cấp tài nguyên tại thời điểm t0
<a id="p295"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa
5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2
Tài nguyên R0 có 7 đơn vị, R1 có 2 đơn vị, R2 có 6 đơn vị
Trạng thái cung cấp tài nguyên tại thời điểm t0
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 0
P3 1 0 0
P4 6 0 2
Request
Tài nguyên hiện có (R0, R1, R2) =(0, 0, 0)
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F T F F
Work (3, 1, 3)
117 / 123


![os-lec-ch03 trang 295](../assets/os-lec-ch03/p0295.webp)


## Trang 296 — Ví dụminh họa 5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2 Trạng thái cung cấp tài nguyên tại thời điểm t0
<a id="p296"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa
5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2
Tài nguyên R0 có 7 đơn vị, R1 có 2 đơn vị, R2 có 6 đơn vị
Trạng thái cung cấp tài nguyên tại thời điểm t0
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 0
P3 1 0 0
P4 6 0 2
Request
Tài nguyên hiện có (R0, R1, R2) =(0, 0, 0)
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F T T F
Work (5, 2, 4)
117 / 123


![os-lec-ch03 trang 296](../assets/os-lec-ch03/p0296.webp)


## Trang 297 — Ví dụminh họa 5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2 Trạng thái cung cấp tài nguyên tại thời điểm t0
<a id="p297"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa
5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2
Tài nguyên R0 có 7 đơn vị, R1 có 2 đơn vị, R2 có 6 đơn vị
Trạng thái cung cấp tài nguyên tại thời điểm t0
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 0
P3 1 0 0
P4 6 0 2
Request
Tài nguyên hiện có (R0, R1, R2) =(0, 0, 0)
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F T T F
Work (5, 2, 4)
117 / 123


![os-lec-ch03 trang 297](../assets/os-lec-ch03/p0297.webp)


## Trang 298 — Ví dụminh họa 5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2 Trạng thái cung cấp tài nguyên tại thời điểm t0
<a id="p298"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa
5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2
Tài nguyên R0 có 7 đơn vị, R1 có 2 đơn vị, R2 có 6 đơn vị
Trạng thái cung cấp tài nguyên tại thời điểm t0
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 0
P3 1 0 0
P4 6 0 2
Request
Tài nguyên hiện có (R0, R1, R2) =(0, 0, 0)
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F T T F
Work (5, 2, 4)
117 / 123


![os-lec-ch03 trang 298](../assets/os-lec-ch03/p0298.webp)


## Trang 299 — Ví dụminh họa 5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2 Trạng thái cung cấp tài nguyên tại thời điểm t0
<a id="p299"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa
5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2
Tài nguyên R0 có 7 đơn vị, R1 có 2 đơn vị, R2 có 6 đơn vị
Trạng thái cung cấp tài nguyên tại thời điểm t0
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 0
P3 1 0 0
P4 6 0 2
Request
Tài nguyên hiện có (R0, R1, R2) =(0, 0, 0)
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T T T T F
Work (7, 2, 4)
117 / 123


![os-lec-ch03 trang 299](../assets/os-lec-ch03/p0299.webp)


## Trang 300–301 — Ví dụminh họa 5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2 Trạng thái cung cấp tài nguyên tại thời điểm t0
<a id="p301"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa
5 tiến trình P0, P1, P2, P3, P4; 3 tài nguyên R0, R1, R2
Tài nguyên R0 có 7 đơn vị, R1 có 2 đơn vị, R2 có 6 đơn vị
Trạng thái cung cấp tài nguyên tại thời điểm t0
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 0
P3 1 0 0
P4 6 0 2
Request
Tài nguyên hiện có (R0, R1, R2) =(0, 0, 0)
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T T T T T
Work (7, 2, 6)
Hệ thống không bế tắc (P0, P2, P3, P1, P4)
117 / 123


![os-lec-ch03 trang 301](../assets/os-lec-ch03/p0301.webp)


## Trang 302–303 — Ví dụ minh họa (tiếp) P2 yêu cầu thêm 1 đơn vị tài nguyên R2 Trạng thái cung cấp tài nguyên tại thời điểm t1
<a id="p303"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa (tiếp)
P2 yêu cầu thêm 1 đơn vị tài nguyên R2
Trạng thái cung cấp tài nguyên tại thời điểm t1
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 1
P3 1 0 0
P4 6 0 2
Request
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish F F F F F
Work (0, 0, 0)
118 / 123


![os-lec-ch03 trang 303](../assets/os-lec-ch03/p0303.webp)


## Trang 304 — Ví dụ minh họa (tiếp) P2 yêu cầu thêm 1 đơn vị tài nguyên R2 Trạng thái cung cấp tài nguyên tại thời điểm t1
<a id="p304"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa (tiếp)
P2 yêu cầu thêm 1 đơn vị tài nguyên R2
Trạng thái cung cấp tài nguyên tại thời điểm t1
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 1
P3 1 0 0
P4 6 0 2
Request
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish F F F F F
Work (0, 0, 0)
118 / 123


![os-lec-ch03 trang 304](../assets/os-lec-ch03/p0304.webp)


## Trang 305 — Ví dụ minh họa (tiếp) P2 yêu cầu thêm 1 đơn vị tài nguyên R2 Trạng thái cung cấp tài nguyên tại thời điểm t1
<a id="p305"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa (tiếp)
P2 yêu cầu thêm 1 đơn vị tài nguyên R2
Trạng thái cung cấp tài nguyên tại thời điểm t1
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 1
P3 1 0 0
P4 6 0 2
Request
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F F F F
Work (0, 1, 0)
118 / 123


![os-lec-ch03 trang 305](../assets/os-lec-ch03/p0305.webp)


## Trang 306 — Ví dụ minh họa (tiếp) P2 yêu cầu thêm 1 đơn vị tài nguyên R2 Trạng thái cung cấp tài nguyên tại thời điểm t1
<a id="p306"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa (tiếp)
P2 yêu cầu thêm 1 đơn vị tài nguyên R2
Trạng thái cung cấp tài nguyên tại thời điểm t1
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 1
P3 1 0 0
P4 6 0 2
Request
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F F F F
Work (0, 1, 0)
118 / 123


![os-lec-ch03 trang 306](../assets/os-lec-ch03/p0306.webp)


## Trang 307 — Ví dụ minh họa (tiếp) P2 yêu cầu thêm 1 đơn vị tài nguyên R2 Trạng thái cung cấp tài nguyên tại thời điểm t1
<a id="p307"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa (tiếp)
P2 yêu cầu thêm 1 đơn vị tài nguyên R2
Trạng thái cung cấp tài nguyên tại thời điểm t1
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 1
P3 1 0 0
P4 6 0 2
Request
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F F F F
Work (0, 1, 0)
118 / 123


![os-lec-ch03 trang 307](../assets/os-lec-ch03/p0307.webp)


## Trang 308 — Ví dụ minh họa (tiếp) P2 yêu cầu thêm 1 đơn vị tài nguyên R2 Trạng thái cung cấp tài nguyên tại thời điểm t1
<a id="p308"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa (tiếp)
P2 yêu cầu thêm 1 đơn vị tài nguyên R2
Trạng thái cung cấp tài nguyên tại thời điểm t1
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 1
P3 1 0 0
P4 6 0 2
Request
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F F F F
Work (0, 1, 0)
118 / 123


![os-lec-ch03 trang 308](../assets/os-lec-ch03/p0308.webp)


## Trang 309 — Ví dụ minh họa (tiếp) P2 yêu cầu thêm 1 đơn vị tài nguyên R2 Trạng thái cung cấp tài nguyên tại thời điểm t1
<a id="p309"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa (tiếp)
P2 yêu cầu thêm 1 đơn vị tài nguyên R2
Trạng thái cung cấp tài nguyên tại thời điểm t1
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 1
P3 1 0 0
P4 6 0 2
Request
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F F F F
Work (0, 1, 0)
118 / 123


![os-lec-ch03 trang 309](../assets/os-lec-ch03/p0309.webp)


## Trang 310 — Ví dụ minh họa (tiếp) P2 yêu cầu thêm 1 đơn vị tài nguyên R2 Trạng thái cung cấp tài nguyên tại thời điểm t1
<a id="p310"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa (tiếp)
P2 yêu cầu thêm 1 đơn vị tài nguyên R2
Trạng thái cung cấp tài nguyên tại thời điểm t1
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 1
P3 1 0 0
P4 6 0 2
Request
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F F F F
Work (0, 1, 0)
118 / 123


![os-lec-ch03 trang 310](../assets/os-lec-ch03/p0310.webp)


## Trang 311 — Ví dụ minh họa (tiếp) P2 yêu cầu thêm 1 đơn vị tài nguyên R2 Trạng thái cung cấp tài nguyên tại thời điểm t1
<a id="p311"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa (tiếp)
P2 yêu cầu thêm 1 đơn vị tài nguyên R2
Trạng thái cung cấp tài nguyên tại thời điểm t1
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 1
P3 1 0 0
P4 6 0 2
Request
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F F F F
Work (0, 1, 0)
118 / 123


![os-lec-ch03 trang 311](../assets/os-lec-ch03/p0311.webp)


## Trang 312 — Ví dụ minh họa (tiếp) P2 yêu cầu thêm 1 đơn vị tài nguyên R2 Trạng thái cung cấp tài nguyên tại thời điểm t1
<a id="p312"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa (tiếp)
P2 yêu cầu thêm 1 đơn vị tài nguyên R2
Trạng thái cung cấp tài nguyên tại thời điểm t1
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 1
P3 1 0 0
P4 6 0 2
Request
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F F F F
Work (0, 1, 0)
118 / 123


![os-lec-ch03 trang 312](../assets/os-lec-ch03/p0312.webp)


## Trang 313 — Ví dụ minh họa (tiếp) P2 yêu cầu thêm 1 đơn vị tài nguyên R2 Trạng thái cung cấp tài nguyên tại thời điểm t1
<a id="p313"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa (tiếp)
P2 yêu cầu thêm 1 đơn vị tài nguyên R2
Trạng thái cung cấp tài nguyên tại thời điểm t1
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 1
P3 1 0 0
P4 6 0 2
Request
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F F F F
Work (0, 1, 0)
118 / 123


![os-lec-ch03 trang 313](../assets/os-lec-ch03/p0313.webp)


## Trang 314 — Ví dụ minh họa (tiếp) P2 yêu cầu thêm 1 đơn vị tài nguyên R2 Trạng thái cung cấp tài nguyên tại thời điểm t1
<a id="p314"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Ví dụ minh họa (tiếp)
P2 yêu cầu thêm 1 đơn vị tài nguyên R2
Trạng thái cung cấp tài nguyên tại thời điểm t1
R0
R1
R2
P0 0 1 0
P1 2 0 0
P2 3 0 3
P3 2 1 1
P4 0 0 2
Allocation
R0
R1
R2
P0 0 0 0
P1 2 0 2
P2 0 0 1
P3 1 0 0
P4 6 0 2
Request
Thực hiện thuật toán chỉ ra bế tắc
Tiến trình P0 P1 P2 P3 P4
Finish T F F F F
Work (0, 1, 0)
P0 có thể kết thúc nhưng hệ thống đang bế tắc.
Các tiến trình đang chờ đợi lẫn nhau (P1, P2, P3, P4)
118 / 123


![os-lec-ch03 trang 314](../assets/os-lec-ch03/p0314.webp)


## Trang 315–318 — Khắc phục bếtắc: Phương pháp kết thúc tiến trình Nguyên tắc: Hủy bỏcác tiến trình đang trong tình trạng bếtắc và lấy lại tài nguyên đã cấp cho tiến trình bịhủy 
<a id="p318"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Khắc phục bế tắc: Phương pháp kết thúc tiến trình
Nguyên tắc: Hủy bỏ các tiến trình đang trong tình trạng bế tắc và lấy lại tài nguyên đã cấp cho tiến trình bị hủy bỏ
Hủy bỏ tất cả các tiến trình
Nhanh chóng hủy bỏ bế tắc
Quá tốn kém
Các tiến trình bị hủy bỏ có thể gần kết thúc
Hủy bỏ lần lượt tiến trình cho tới khi bế tắc không xảy ra
Sau khi hủy bỏ, phải kiểm tra xem bế tắc còn tồn tại không
Thuật toán kiểm tra bế tắc có độ phức tạp m ∗ n2
Cần chỉ ra thứ tự tiến trình bị hủy bỏ để phá vỡ bế tắc
Độ ưu tiên của tiến trình.
Tiến trình đã tồn tại bao lâu, còn bao lâu nữa thì kết thúc
Tài nguyên tiến trình đang chiếm giữ, còn cần để kết thúc
. . .
Vấn đề hủy bỏ tiến trình
Tiến trình đang cập nhật file ⇒ File không hoàn chỉnh
Tiến trình sử dụng máy in ⇒ Reset trạng thái máy in
119 / 123


![os-lec-ch03 trang 318](../assets/os-lec-ch03/p0318.webp)


## Trang 319 — Hủy bỏtiến trình nào?
<a id="p319"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Phương pháp Hủy bỏ tiến trình
P1 P2 P3
P4
P5
R1 R2
R3 R4 R5
P1 P2 P3
P4
P5
Hủy bỏ tiến trình nào?
120 / 123


![os-lec-ch03 trang 319](../assets/os-lec-ch03/p0319.webp)


## Trang 320–323 — Khắc phục bếtắc: Phương pháp trưng dụng tài nguyên Nguyên tắc: Trưng dụng liên tục một vài tài nguyên từmột sốtiến trình đang bếtắc cho các tiến trình khác đến 
<a id="p323"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
5.3 Nhận biết và khắc phục
Khắc phục bế tắc: Phương pháp trưng dụng tài nguyên
Nguyên tắc:
Trưng dụng liên tục một vài tài nguyên từ một số tiến trình đang bế tắc cho các tiến trình khác đến khi bế tắc được hủy bỏ
Các vấn đề cần quan tâm
1 Lựa chọn nạn nhân (victim)
Tài nguyên nào và tiến trình nào được chọn?
Trật tự trưng dụng để chi phí nhỏ nhất?
Lượng tài nguyên nắm giữ, thời gian sử dụng. . .
2 Quay lui (Rollback)
Quay lui tới một trạng thái an toàn trước đó và bắt đầu lại
Yêu cầu lưu giữ thông tin trạng thái của t/trình đang thực hiện
3 Đói tài nguyên (Starvation)
Một tiến trình bị trưng dụng quá nhiều lần ⇒chờ đợi vô hạn
Giải pháp: ghi lại số lần bị trưng dụng
121 / 123


![os-lec-ch03 trang 323](../assets/os-lec-ch03/p0323.webp)


## Trang 324 — Tổng kết Bếtắc là tình trạng 2 hay nhiều tiến trình cùng chờđợi độc lập một sựkiện chỉcó thểxảy ra bởi sựhoạt động của các tiến trình đang đợi Bếtắc xảy ra khi 
<a id="p324"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
5. Xử lý bế tắc
Tổng kết
Bế tắc là tình trạng 2 hay nhiều tiến trình cùng chờ đợi độc lập một sự kiện chỉ có thể xảy ra bởi sự hoạt động của các tiến trình đang đợi
Bế tắc xảy ra khi hội đủ 4 điều kiện
Tồn tại tài nguyên găng
Phải chờ đợi trước khi vào đoạn găng
Không tồn tại hệ thống phân phối lại tài nguyên
Tồn tại hiện tượng chờ đợi vòng tròn
Để xử lý bế tắc có 3 lớp thuật toán
Phòng ngừa bế tắc
Tác động vào các điều kiện xảy ra bế tắc
Dự báo và phòng tránh
Ngăn ngừa hệ thống rơi vào tình trạng có thể dẫn đến bế tắc
Nhận biết và khắc phục
Cho phép bế tắc xảy ra, chỉ ra bế tắc và khắc phục sau
122 / 123


![os-lec-ch03 trang 324](../assets/os-lec-ch03/p0324.webp)


## Trang 325 — Kết luận
<a id="p325"></a>

Chương 3: Tài nguyên găng và Đồng bộ tiến trình
Kết luận
1 Khái niệm tài nguyên găng
Giới thiệu
Đọan găng và Bài toán đồng bộ
tiến trình
2 Các công cụ điều độ cấp thấp
Phương pháp khóa trong
Phương pháp kiểm tra và xác
lập
Kỹ thuật đèn báo
Ví dụ về đồng bộ tiến trình
3 Công cụ điều độ cấp cao
4 Bế tắc
Khái niệm bế tắc
Điều kiện xảy ra bế tắc
Mô hình hóa hệ thống
5 Xử lý bế tắc
Phòng ngừa bế tắc
Phòng tránh bế tắc
Nhận biết và khắc phục
123 / 123


![os-lec-ch03 trang 325](../assets/os-lec-ch03/p0325.webp)
