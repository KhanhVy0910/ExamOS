# Bai03.Xac_thuc_thong_diep.pdf

- doc_id: `is-lec-b03`
- nguồn: `information-security/lectures/Bai03.Xac_thuc_thong_diep.pdf`
- loại: slides
- số trang: 83
- origin: extracted (tự động, nguyên văn)


## Trang 1 — Xác thực thông điệp
<a id="p1"></a>

Bài 3.
Xác thực thông điệp
1


![is-lec-b03 trang 1](../assets/is-lec-b03/p0001.webp)


## Trang 2 — Nội dung
<a id="p2"></a>

Nội dung
- Các vấn đề xác thực thông điệp
- Mã xác thực thông điệp (MAC)
- Hàm băm và hàm băm HMAC
- Chữ ký số
2


![is-lec-b03 trang 2](../assets/is-lec-b03/p0002.webp)


## Trang 3 — 1. Đặt vấn đề
<a id="p3"></a>

1. Đặt vấn đề
3


![is-lec-b03 trang 3](../assets/is-lec-b03/p0003.webp)


## Trang 4 — Đặt vấn đề
<a id="p4"></a>

Đặt vấn đề
4
Kênh truyền
Alice Bob
Mallory
M
M’
M’’
Thay đổi nội dung M
thành M’
Hoặc, bản tin M’’ giả
danh Alice


![is-lec-b03 trang 4](../assets/is-lec-b03/p0004.webp)


## Trang 5 — Xác thực thông điệp
<a id="p5"></a>

Xác thực thông điệp
- Bản tin phải được xác minh:
- Nội dung toàn vẹn: bản tin không bị sửa đổi
- Bao hàm cả trường hợp Bob cố tình sửa đổi
- Nguồn gốc tin cậy:
- Bao hàm cả trường hợp Alice phủ nhận bản tin
- Bao hàm cả trường hợp Bob tự tạo thông báo và “vu khống”
Alice tạo ra thông báo này
- Đúng thời điểm
→Các dạng tấn công điển hình vào tính xác thực: Thay thế (Substitution), Giả danh (Masquerade), tấn công phát lại (Replay attack), Phủ nhận (Repudiation)
5


![is-lec-b03 trang 5](../assets/is-lec-b03/p0005.webp)


## Trang 6 — Tấn công thay thế
<a id="p6"></a>

Tấn công thay thế
- Chặn thông điệp, thay đổi nội dung và chuyển tiếp cho bên kia
6
Alice Bob
“Tôi là Alice.
Số tài khoản của
tôi là 456. Hãy
chuyển tiền cho
tôi!”
Kẻ tấn
công
“Tôi là Alice.
Số tài khoản của tôi là
123. Hãy chuyển tiền
cho tôi!”
Kênh truyền


![is-lec-b03 trang 6](../assets/is-lec-b03/p0006.webp)


## Trang 7 — Tấn công giả danh
<a id="p7"></a>

Tấn công giả danh
- Kẻ tấn công mạo danh một bên và chuyển các thông điệp cho bên kia.
7
Alice Bob
“Tôi là Alice. Đây
là số tài khoản của
tôi. Hãy chuyển
tiền cho tôi!”
Kẻ tấn
công
“Tôi là Bob.
Đây là số tài khoản
của tôi. Hãy chuyển
tiền cho tôi!”


![is-lec-b03 trang 7](../assets/is-lec-b03/p0007.webp)


## Trang 8 — Tấn công phủ nhận gửi
<a id="p8"></a>

Tấn công phủ nhận gửi
- Bên gửi phủ nhận việc đã gửi đi một thông tin
8
Alice Bob
“Tôi là Alice.
Hãy chuyển tiền của tôi vào tài khoản
123!”
“Tôi là Bob.
Tôi đã chuyển tiền của cô vào tài khoản
123.”
“Không.
Tôi chưa bao giờ yêu cầu chuyển tiền của tôi vào tài khoản 123!”


![is-lec-b03 trang 8](../assets/is-lec-b03/p0008.webp)


## Trang 9 — 2. Mã xác thực thông điệp (MAC)
<a id="p9"></a>

2. Mã xác thực thông điệp (MAC)
9


![is-lec-b03 trang 9](../assets/is-lec-b03/p0009.webp)


## Trang 10 — Message Authentication Code
<a id="p10"></a>

Message Authentication Code
- Hai bên đã trao đổi một cách an toàn khóa mật k
- Hàm MAC = (S, V) là một cặp thuật toán
- Sinh mã: t = S(k, m)
- Đầu ra: kích thước cố định, không phụ thuộc kích thước của bản tin đầu vào m
- Xác minh: V(k, m, t)
- Tính t* = S(k, m)
- Nếu t* = t thì V = true, ngược lại V = false
10
m
k
S(k, m) m
k
V(k, m, t)
Alice Bob
Insecure Channel
t
authenticated


![is-lec-b03 trang 10](../assets/is-lec-b03/p0010.webp)


## Trang 11 — MAC – Ví dụ 1
<a id="p11"></a>

MAC – Ví dụ 1
11
Khách hàng chuyển khoản
1. Chia sẻ khóa k
2. m = account || money
3. t = S(k, m)
Kẻ tấn công
1. Không biết k
2. Tạo m’ = account’||money
3. Tạo t’ trong khi không biết k
Thay đổi số tài khoản
nhận tiền
Mã MAC cho phép phát
hiện thông tin bị sửa đổi
Ngân hàng
V
m t
m’ t' V (k, m’, t’) = False
V (k, m t) = True


![is-lec-b03 trang 11](../assets/is-lec-b03/p0011.webp)


## Trang 12 — MAC – Ví dụ 2: Phần mềm Tripwire
<a id="p12"></a>

MAC – Ví dụ 2: Phần mềm Tripwire
12
- Khi cài đặt, tính giá trị MAC của các file cần bảo vệ
- Khi máy tính khởi động, các file được kiểm tra mã MAC
→ Cho phép phát hiện các file bị sửa đổi (ví dụ do nhiễm virus)
F
t = S(k, F)
file
F’
t = S(k, F)
file
V(k, F’, t) = False


![is-lec-b03 trang 12](../assets/is-lec-b03/p0012.webp)


## Trang 13 — Đặc tính của MAC
<a id="p13"></a>

Đặc tính của MAC
- Tính xác định: nếu m = m’ → S(k, m) = S(k, m’)
- Tính đúng đắn: V(k, m, S(k,m)) = True
- Tính hiệu quả: tính toán được với mọi m trong thời gian chấp nhận được
- Tính an toàn: nếu đối phương không biết k
- Không thể tính được t = S(k, m)
- Với t cho trước, không thể tìm được m sao cho S(k, m) =
t
- Không thể tìm được m và m’ sao cho S(k, m) = S(k, m’)
13


![is-lec-b03 trang 13](../assets/is-lec-b03/p0013.webp)


## Trang 14 — An toàn của MAC
<a id="p14"></a>

An toàn của MAC
- MAC là an toàn nếu với mọi thuật toán tấn công hiệu quả thì xác suất P(b = true) ≤ ε
→ kẻ tấn công không thể tạo giá trị t hợp lệ nếu không có khóa k
14
Thử thách
1. Sinh khóa k
3. Tính ti
= S(k, mi
)
5. b = V(k, m, t)
Tấn công
2. Chọn m1
, ..., mq
4. Chọn m và sinh t sao cho
(m,t) ∉ {(m1
,t1
),...,(mq
,tq
)}
m1
,...,mq
t1
,...,tq
m, t
b = {true,false}


![is-lec-b03 trang 14](../assets/is-lec-b03/p0014.webp)


## Trang 15 — An toàn của MAC
<a id="p15"></a>

An toàn của MAC
- MAC còn an toàn không nếu tồn tại thuật toán hiệu quả cho một trong các tình huống sau:
(1) Tìm được m* sao cho S(?, m*) = t với t chọn trước
(2) Tìm được m* sao cho S(?, m*) = S(?, m) với m chọn trước
(3) Tìm được m và m* sao cho S(?, m*) = S(?, m)
- Hoặc giá trị t có kích thước 10 bit
15


![is-lec-b03 trang 15](../assets/is-lec-b03/p0015.webp)


## Trang 16 — Một ví dụ khác
<a id="p16"></a>

Một ví dụ khác
- Một hàm MAC được tạo ra như sau:
S’(k, m1 || m2) = S(k, m1) || S(k, m2)
Trong đó S là hàm tạo mã MAC an toàn. S’ có phải là hàm MAC an toàn hay không?
16
Thử thách
1. Sinh khóa k
3. Tính t = S’(k, m)
= S(k, m1) || S(k, m2)
= t1 || t2
5. b = V(k, m*, t*) = true
Tấn công
2. Chọn m = m1 || m2
4. Chọn m* = m2 || m1
t* = t2 || t1
m
t
m*, t*


![is-lec-b03 trang 16](../assets/is-lec-b03/p0016.webp)


## Trang 17 — MAC cung cấp dịch vụ nào?
<a id="p17"></a>

MAC cung cấp dịch vụ nào?
- Toàn vẹn: đối phương không thể thay đổi bản tin mà không bị phát hiện
- Xác thực danh tính: Nếu Alice nhận được một bản tin có mã MAC hợp lệ với khóa bí mật đã chia sẻ với Bob thì Alice có thể xác định được người tạo bản tin là Bob
- Không có khả năng chống từ chối: Alice không có cách nào thuyết phục được với bên thứ ba rằng
Bob là người tạo bản tin
- Không có khả năng giữ bí mật:
- Nếu khóa tạo MAC không thay đổi, kẻ tấn công có thêm thông tin về bản tin gốc
17


![is-lec-b03 trang 17](../assets/is-lec-b03/p0017.webp)


## Trang 18 — Xây dựng MAC: CBC-MAC
<a id="p18"></a>

Xây dựng MAC: CBC-MAC
18
Mã
hóa
Mã
hóa
Mã
hóa
m[0] m[1] … m[L]
⊕ ⊕
⊕
Mã
hóa
⊕
k1
k1
k1
k1
k = (k1
, k2
)
rawCBC
t
Mã
hóa
k2


![is-lec-b03 trang 18](../assets/is-lec-b03/p0018.webp)


## Trang 19 — rawCBC-Tấn công chọn trước bản rõ
<a id="p19"></a>

rawCBC-Tấn công chọn trước bản rõ
t
E(k,·)
m
Vấn đề: S(k, m || t⊕m ) = S(k, E(k,m)⊕(t⊕m) ) =
S(k, t⊕(t⊕m) ) =
S(k,m) = t
⊕
E(k,·)
m t⊕m
⊕
E(k,·)
m
t
⊕
t
rawCBC rawCBC
19


![is-lec-b03 trang 19](../assets/is-lec-b03/p0019.webp)


## Trang 20 — Xây dựng MAC: CBC-MAC
<a id="p20"></a>

Xây dựng MAC: CBC-MAC
20
Mã
hóa
Mã
hóa
Mã
hóa
m[0] m[1] m[2] m[3]
⊕ ⊕
⊕
Mã
hóa
⊕
tag
k1
k1
k1
k1
Mã
hóa
k2
t
k = (k1
, k2
)
padding
Kích thước thông điệp không chia
hết cho kích thước một khối?


![is-lec-b03 trang 20](../assets/is-lec-b03/p0020.webp)


## Trang 21 — Padding cho CBC-MAC
<a id="p21"></a>

Padding cho CBC-MAC
- Yêu cầu: Mi
≠ Mj
thì pad(Mi
) ≠ pad(Mj
)
- Chuẩn ISO/IEC 9797-1:
- Sử dụng chuỗi padding bắt đầu bởi bit 1
- Nếu kích thước thông điệp là bội số kích thước của khối, luôn thêm
1 khối padding
m[0] m[1] m[0] m[1] 1000
m[0] m[1] m[0] m[1] 10000000


![is-lec-b03 trang 21](../assets/is-lec-b03/p0021.webp)


## Trang 22 — Độ an toàn của CBC-MAC
<a id="p22"></a>

Độ an toàn của CBC-MAC
- Giả sử m
1
và m
2
là hai bản tin có mã MAC giống
nhau:
S(k, m
1
) = S(k, m
2
)
→S(k, m
1
||W) = S(k, m
2
||W) với W bất kỳ
- Kịch bản tấn công:
1. Kẻ tấn công nhận được t
x
= S(k, m
x
) với x = 1, …,
N
2. Tìm cặp bản tin (m
i
, m
j
) có t
i
= t
j
. Nếu không tìm
thấy thực hiện lại bước 1
3. Chọn bản tin W và tính t = S(k, m
i
||W)
4. Thay m
i
|| W bằng m
j
|| W có lợi cho kẻ tấn công
22


![is-lec-b03 trang 22](../assets/is-lec-b03/p0022.webp)


## Trang 23 — Ví dụ tấn công vào tính đụng độ
<a id="p23"></a>

Ví dụ tấn công vào tính đụng độ
(1) Kẻ tấn công(Mr. Tung) tìm được 2 bản tin có mã
MAC giống nhau:
m1: ‘I will pay 1’
m2: ‘I will pay 2’
Chọn W = ‘000$ to Mr.Tung’
m1 || W = ‘I will pay 1000$ to Mr.Tung’ m2 || W = ‘I will pay 2000$ to Mr.Tung’
(2) Đánh lừa người dùng gửi bản tin ‘I will pay 1000$ to
Mr.Tung’ || S(k, ‘I will pay 1000$ to Mr.Tung’) cho ngân hàng
(3) Thay thế bằng ‘I will pay 2000$ to Mr.Tung’ || S(k, ‘I will pay 1000$ to Mr.Tung’) → Ngân hàng chấp nhận
23


![is-lec-b03 trang 23](../assets/is-lec-b03/p0023.webp)


## Trang 24 — An toàn của CBC-MAC
<a id="p24"></a>

An toàn của CBC-MAC
- Khóa được dùng nhiều lần → giảm độ an toàn
- Nếu gọi:
- q: số bản tin được tính MAC cùng với khóa không đổi
- X: Số lượng giá trị có thể của t
- Xác suất tấn công thành công ≤ 2*q^2 / X
- Để xác suất tấn công là không đáng kể (≤ 2^(-80)) thì sau bao nhiêu lần tính MAC phải đổi khóa?
- Ví dụ: Sử dụng AES-CBC-MAC:
2*q^2 / 2^128 ≤ 2^(-80) → q = ?


![is-lec-b03 trang 24](../assets/is-lec-b03/p0024.webp)


## Trang 25 — Tấn công phát lại (Replay attack)
<a id="p25"></a>

Tấn công phát lại (Replay attack)
- Kẻ tấn công phát lại bản tin M đã được chứng thực trong phiên truyền thông trước đó
- Thiết kế MAC không chống tấn công phát lại
→ cần thêm các yếu tố chống tấn công phát lại trong các giao thức truyền thông sử dụng MAC
- Một số kỹ thuật chống tấn công phát lại:
- Giá trị dùng 1 lần(nonce): S(k, m || nonce)
- Tem thời gian: S(k, m || timestamp)
25


![is-lec-b03 trang 25](../assets/is-lec-b03/p0025.webp)


## Trang 26 — Tấn công phát lại
<a id="p26"></a>

Tấn công phát lại
26
Khách hàng chuyển khoản
1. K = KeyGen(l)
2. Xác thực thông tin CK:
t = S(k, SoTK||money)
Publish
Kẻ tấn công
t = S(k, SoTK||money)
Sao chép và và phát lại các
yêu cầu chuyển khoản
Ngân hàng
V


![is-lec-b03 trang 26](../assets/is-lec-b03/p0026.webp)


## Trang 27 — Tấn công CCA – Nhắc lại
<a id="p27"></a>

Tấn công CCA – Nhắc lại
27
Thử thách
Sinh khóa k
Chọn b ∈ {0, 1}
c* = E(k, mb
)
Tấn công
Sinh ci
, mj
Sinh m0
, m1
Sinh c’i
, m’j
(c’i
≠ c*)
Đoán b’ ∈ {0, 1}
m0
, m1
c*
ci
, mj
c’i
, m’j
- Hệ mật chống lại được tấn công CCA (độ an toàn IND-CCA) nếu với mọi thuật toán tấn công hiệu quả thì P(b’ = b) ≤ ½ + ε mi
= D(k, ci
)
cj
= E(k, mj
)
mi
, cj
m’i
, c’j
m’i
= D(k, c’i
)
c’j
= E(k, m’j
)


![is-lec-b03 trang 27](../assets/is-lec-b03/p0027.webp)


## Trang 28 — Mật mã có xác thực(Authenticated Encryption)
<a id="p28"></a>

Mật mã có xác thực(Authenticated Encryption)
28
t
m || m
t’
m’ So
sánh
t
E D
k1
k2
k2
k1
a) MAC-then-encrypt (SSL)
S
S
V(k1
, m’,t’)
- Các sơ đồ mật mã đã xem xét không chống lại được tấn công CCA(chosen-cipher attack)
- Cách thức chung: kẻ tấn công sửa bản mã c* thành c’ i và yêu cầu giải mã. Dựa trên kết quả giải mã, hắn có thể thu được thêm thông tin.
- Mật mã có xác thực: sơ đồ mật mã đảm bảo đồng thời tính bí mật và toàn vẹn
- Cách thức 1: Kết hợp lược đồ mật mã và lược đồ MAC


![is-lec-b03 trang 28](../assets/is-lec-b03/p0028.webp)


## Trang 29 — Một số sơ đồ sử dụng mã MAC(tiếp)
<a id="p29"></a>

Một số sơ đồ sử dụng mã MAC(tiếp)
29
t
m So
sánh
E D
k1
k1
c) Encrypt-then-MAC (IPSec)
||
t’
k2
k2
True
S
S m
V(k1
, c’, t’)
t
m So
sánh
E D
k1
k1
b) Encrypt-and-MAC (SSH)
||
t’
k2
k2
S
S
V(k1
, m’,t’)
m'


![is-lec-b03 trang 29](../assets/is-lec-b03/p0029.webp)


## Trang 30 — Nhận xét
<a id="p30"></a>

Nhận xét
- Xác thực toàn
vẹn bản rõ
- Không xác thực
toàn vẹn bản
mật(không phát
hiện bản mật bị
thay thế)
- MAC chứa thông
tin bản rõ
- Có thể giảm sự an
toàn mã mật
- Xác thực toàn vẹn
bản rõ
- Không xác thực
toàn vẹn bản
mật(không phát
hiện tấn công thay
thế bản mật)
- Không có thông tin
về bản rõ từ MAC
- Chỉ đảm bảo an
toàn CCA khi mã ở
chế độ rand-CBC
hoặc rand-CTR
- Xác thực toàn
vẹn bản rõ
- Xác thực toàn
vẹn bản mật(có
thể phát hiện bản
mật bị thay thế)
- MAC không chứa
thông tin bản rõ
- Luôn đảm bảo an
toàn CCA
Sơ đồ a Sơ đồ b Sơ đồ c
30


![is-lec-b03 trang 30](../assets/is-lec-b03/p0030.webp)


## Trang 31 — Đọc thêm: Tấn công Lucky 13 (1)
<a id="p31"></a>

Đọc thêm: Tấn công Lucky 13 (1)
- TLS 1.0 sử dụng lược đồ MAC-then-encrypt với nhiều bộ thuật toán, trong đó phổ biến là AES-
CBC-HMAC
31


![is-lec-b03 trang 31](../assets/is-lec-b03/p0031.webp)


## Trang 32 — Đọc thêm: Tấn công Lucky 13 (2)
<a id="p32"></a>

Đọc thêm: Tấn công Lucky 13 (2)
- Giao thức SSL/TLS sử dụng lược đồ MAC-then- encrypt với nhiều bộ thuật toán, trong đó phổ biến là AES-CBC-HMAC
32


![is-lec-b03 trang 32](../assets/is-lec-b03/p0032.webp)


## Trang 33 — Đọc thêm: Tấn công Lucky 13 (2)
<a id="p33"></a>

Đọc thêm: Tấn công Lucky 13 (2)
- Kết hợp 2 kỹ thuật tấn công kênh bên
- Padding oracle attack: sử dụng kết quả kiểm tra phần đệm khi giải mã trong chế độ mã CBC
- Timing attack: sử dụng sự khác biệt về thời gian tính toán HMAC với các bản tin có kích thước khác nhau:
- Bản tin 55 byte: Cần 4 chu kỳ CPU
- Bản tin 56 byte: Cần 5 chu kỳ CPU
- Chi tiết:
https://www.ieee-security.org/TC/SP2013/papers/4977a526.pdf
33


![is-lec-b03 trang 33](../assets/is-lec-b03/p0033.webp)


## Trang 34 — Tái sử dụng khóa
<a id="p34"></a>

Tái sử dụng khóa
- Tái sử dụng khóa(Key reuse): sử dụng cùng khóa cho cả mã mật và MAC
- Hậu quả của tái sử dụng khóa:
- Tăng rủi ro: lộ khóa khiến sơ đồ mất cả tính bí mật và toàn vẹn
- Giảm an toàn của sơ đồ. Ví dụ sử dụng CBC-MAC và CBC-
Encryption với khóa giống nhau
- Dùng khóa khác nhau cho mục đích khác nhau:
- Khóa mã mật và khóa MAC khác nhau
- Mở rộng: khóa khác nhau cho các chiều truyền tin khác nhau
- Mở rộng: khóa khác nhau cho các loại dữ liệu khác nhau
- An toàn hơn nhưng tốn nhiều chi phí hơn


![is-lec-b03 trang 34](../assets/is-lec-b03/p0034.webp)


## Trang 35 — Cách thức 2: AEAD Encryption
<a id="p35"></a>

Cách thức 2: AEAD Encryption
35
- Authenticated encryption with additional data (AEAD)
- Là các phương pháp mật mã
Hàm mã hóa E: K x M x N → C
Hàm giải mã D: K x C x N →
M ∪ {⊥}
- Trong đó N là một dữ liệu được thêm vào để xác thực toàn vẹn của bản tin
- Một số chuẩn:
- GCM: Mã hóa ở chế độ CTR sau đó tính CW-MAC
- CCM: Tính CBC-MAC sau đó mã hóa ở chế độ CTR (802.11i)
- EAX: Mã hóa ở chế độ CTR sau đó tính CMAC
- Ưu điểm:
- Tốc độ tính toán nhanh hơn
- Luôn chống được CCA khi được dùng đúng
Từ chối giải mã các bản
mã không hợp lệ


![is-lec-b03 trang 35](../assets/is-lec-b03/p0035.webp)


## Trang 36 — AEAD-Ví dụ: GCM(Đọc thêm)
<a id="p36"></a>

AEAD-Ví dụ: GCM(Đọc thêm)
36
- Hạn chế: tái sử dụng
IV gây mất an toàn


![is-lec-b03 trang 36](../assets/is-lec-b03/p0036.webp)


## Trang 37 — 3. Hàm băm
<a id="p37"></a>

3. Hàm băm
37


![is-lec-b03 trang 37](../assets/is-lec-b03/p0037.webp)


## Trang 38 — Khái niệm
<a id="p38"></a>

Khái niệm
38
- Hàm băm H: thực hiện xử lý
- Đầu vào: bản tin có kích thước bất kỳ
- Đầu ra: giá trị mã băm(digest) h = H(m)có kích thước n bit cố định (thường nhỏ hơn rất nhiều so với kích thước bản tin đầu vào)
- Đặc tính của hàm băm mật mã:
- Tính đúng đắn: đầu vào giống nhau thì đầu ra giống nhau
- Tính hiệu quả: thực hiện trong thời gian chấp nhận được
- Tính một chiều: không thể xác định bản tin từ mã băm
- Tính chống đụng độ
- Tính ngẫu nhiên:không thể đoán được sự thay đổi của đầu ra khi thay đổi đầu vào
- Chỉ thay đổi 1 bit đầu vào, làm thay đổi hoàn toàn giá trị đầu ra


![is-lec-b03 trang 38](../assets/is-lec-b03/p0038.webp)


## Trang 39 — Tính chống đụng độ (Collision Resistance)
<a id="p39"></a>

Tính chống đụng độ (Collision Resistance)
- Đụng độ: Hai bản tin m
1
≠ m
2
có H(m
1
) = H(m
2
)
- Trong hàm băm, luôn tồn tại các bản tin thỏa mãn (Tại sao?)
- Tính chống đụng độ: với mọi thuật toán tấn công hiệu quả, xác suất tìm ra hai bản tin bất kỳ mà chúng đụng độ là không đáng kể
39


![is-lec-b03 trang 39](../assets/is-lec-b03/p0039.webp)


## Trang 40 — Tấn công vào tính 1 chiều
<a id="p40"></a>

Tấn công vào tính 1 chiều
- Mã băm có kích thước n bit
- Cho trước h có kích thước n bit → tìm được m sao cho H(m) = h
41
{m}
|m| >> |h|
{h}
|h| = 2^n
Chọn ra 2^n bản
tin ngẫu nhiên và
tính mã băm của
chúng.


![is-lec-b03 trang 40](../assets/is-lec-b03/p0040.webp)


## Trang 41 — Tấn công vào tính đụng độ
<a id="p41"></a>

Tấn công vào tính đụng độ
- Mã băm có kích thước n bit
- Cho trước m
1
→ tìm được m
2
sao cho H(m
2
) =
H(m
1
)
42
{m}
|m| >> |h|
{h}
|h| = 2^n
Chọn ra 2^n bản
tin m
2
ngẫu nhiên
và tính mã băm
của chúng.


![is-lec-b03 trang 41](../assets/is-lec-b03/p0041.webp)


## Trang 42 — Tấn công vào tính đụng độ
<a id="p42"></a>

Tấn công vào tính đụng độ
- Mã băm có kích thước n bit
- Tìm được m
1
, m
2
sao cho H(m
2
) = H(m
1
)
43
{m}
|m| >> |h|
{h}
|h| = 2^n
Chọn 2^n + 1 bản
tin ngẫu nhiên và
tính mã băm của
chúng.


![is-lec-b03 trang 42](../assets/is-lec-b03/p0042.webp)


## Trang 43 — Ví dụ
<a id="p43"></a>

Ví dụ
- Giả sử kẻ tấn công có khả năng tính toán
1.000.000 mã băm mỗi giây. Kích thước mã băm là bao nhiêu để kẻ tấn công thực hiện 100 năm, xác suất thành công cao nhất là là 2^(-80)
- Lời giải:
- Kích thước mã băm: n bit → số mã băm có thể là 2^n
- Số mã băm kẻ tấn công tính được trong 100 năm là: X
- Thỏa mãn: X/2^n <= 2^(-80)
44


![is-lec-b03 trang 43](../assets/is-lec-b03/p0043.webp)


## Trang 44 — Một số hàm băm phổ biến
<a id="p44"></a>

Một số hàm băm phổ biến
- MD5
- Kích thước digest: 128 bit
- Công bố thuật toán tấn công đụng độ (collision attack) vào 1995
- Đã bị tấn công thành công vào năm 2005
- SHA-1
- Kích thước digest: 160 bit
- Đã bị tấn công thành công vào năm 2017
- Hết hạn vào năm 2030
- SHA-2: 224/256/384/512 bit
- SHA-3: 224/256/384/512 bit
45


![is-lec-b03 trang 44](../assets/is-lec-b03/p0044.webp)


## Trang 45 — SHA-1
<a id="p45"></a>

SHA-1
- Bước 1: Padding dữ liệu sao cho bản tin đầu vào có độ dài
L sao cho L mod 512 = 448
- Bước 2: Biểu diễn độ dài của dữ liệu ban đầu dưới dạng 64 bit. Thêm giá trị độ dài này vào khối dữ liệu.
- Coi dữ liệu là một chuỗi các khối 512 bit: Y
0
, Y
1
, …, Y
K-1
- Hoặc là một chuỗi các khối 32 bit : m
0
, m
1
, …,m
N
- Bước 3: Khởi tạo các giá trị hằng số A, B, C, D, E
- A = 0x67 45 23 01
- B = 0xEF CD AB 89
- C = 0x98 BA DC FE
- D = 0x10 32 54 76
- E = 0xC3 D2 E1 F0


![is-lec-b03 trang 45](../assets/is-lec-b03/p0045.webp)


## Trang 46 — SHA-1
<a id="p46"></a>

SHA-1
- Bước 4: Thực hiện vòng lặp xử
lý các khối 512 bit
CV
q+1
= F(Y
q
, CV
q
)
- Xử lý khối dữ liệu Y
q
: thực hiện 4
vòng lặp. Mỗi vòng lặp áp dụng
hàm nén với K là hằng số xác định
trước
- Cộng modulo 2^32 mỗi khối với giá
trị CV
q
để có CV
q+1
- Bước 5: Kết quả xử lý khối
512 bit cuối cùng là giá trị băm
của thông điệp


![is-lec-b03 trang 46](../assets/is-lec-b03/p0046.webp)


## Trang 47 — Hàm nén trong SHA-1 (Tham khảo)
<a id="p47"></a>

Hàm nén trong SHA-1 (Tham khảo)
- Đầu vào:
- CV: Khối 160 bit
- W
t
: Khối dữ liệu mở rộng 32 bit
- K
t
: Hằng số
- Cộng modulo 2^32
- <<<5(30): dịch trái 5(30) bit
- ˄: AND, v: OR, ¬: NOT
F1 = (B˄C)˅(¬B ˄ D)
F2 = B ⊕ C ⊕ D
F3 = (B ˄ C) ˅ (B ˄ D) ˅ (C ˄ D)
F4 = B ⊕ C ⊕ D
- Thực hiện vòng lặp 20 bước


![is-lec-b03 trang 47](../assets/is-lec-b03/p0047.webp)


## Trang 48 — MD5 (Đọc thêm)
<a id="p48"></a>

MD5 (Đọc thêm)
- Bước 1: Padding dữ liệu sao cho bản tin đầu vào có độ dài
L sao cho L mod 512 = 448
- Bước 2: Biểu diễn độ dài của dữ liệu ban đầu dưới dạng 64 bit. Thêm giá trị độ dài này vào khối dữ liệu.
- Coi dữ liệu là một chuỗi các khối 512 bit: Y
0
, Y
1
, …, Y
K-1
- Hoặc là một chuỗi các khối 32 bit : m
0
, m
1
, …,m
N
- Bước 3: Khởi tạo các giá trị hằng số A, B, C, D
- A = 0x67 45 23 01
- B = 0xEF CD AB 89
- C = 0x98 BA DC FE
- D = 0x10 32 54 76


![is-lec-b03 trang 48](../assets/is-lec-b03/p0048.webp)


## Trang 49 — MD5
<a id="p49"></a>

MD5
- Bước 4: Thực hiện vòng lặp xử
lý các khối 512 bit
CV
q+1
= F(Y
q
, CV
q
)
- Xử lý khối dữ liệu Y
q
: thực hiện 4
vòng lặp. Mỗi vòng lặp áp dụng
hàm nén với T[1..64] là mảng hằng
số xác định trước
- Cộng modulo 2^32 mỗi khối với giá
trị CV
q
để có CV
q+1
- Bước 5: Kết quả xử lý khối
512 bit cuối cùng là giá trị băm
của thông điệp


![is-lec-b03 trang 49](../assets/is-lec-b03/p0049.webp)


## Trang 50 — Hàm nén trong MD5 (Tham khảo)
<a id="p50"></a>

Hàm nén trong MD5 (Tham khảo)
- Đầu vào:
- CV: Khối 128 bit
- M
i
: khối dữ liệu 32-bit
- T
i
: Hằng số
- Cộng modulo 2^32
- <<<s: dịch trái s bit
- ˄: AND, v: OR, ¬: NOT
F1 = (B˄C)˅(¬B ˄ D)
F2 = (B ˄ D) ˅(C ˄ ¬D)
F3 = B ⊕ C ⊕ D
F4=C ⊕ (B ˅ ¬D)
- Thực hiện vòng lặp 16
bước
Mi
Ti


![is-lec-b03 trang 50](../assets/is-lec-b03/p0050.webp)


## Trang 51 — Sử dụng hàm băm
<a id="p51"></a>

Sử dụng hàm băm
- Xác thực toàn vẹn dữ liệu khi công bố
- Công bố mã băm của dữ liệu. Ví dụ: công bố trên website
- Yêu cầu: truy cập dịch vụ web phải an toàn
- Xác thực toàn vẹn dữ liệu khi truyền:
- Chỉ phát hiện được lỗi ngẫu nhiên trong quá trình truyền
- Khi có tấn công chủ động: băm bản tin cùng với khóa bí mật đã chia sẻ trước
52
m
H
|| m
h
m’
h’
H
So sánh
Bản tin
toàn vẹn?
Bên gửi Bên nhận
Tấn công:
Thay m bằng m’
Tính lại h’ = H(k, m’) rất
khó vì không biết k
k
k


![is-lec-b03 trang 51](../assets/is-lec-b03/p0051.webp)


## Trang 52 — H(k || m) có an toàn?
<a id="p52"></a>

H(k || m) có an toàn?
- Tấn công mở rộng kích thước (Length extension attack)
- Có thể tính được H(k || (m1 || m2)) nếu biết length(k), length(m1) và h1 = H(k || m1)
- Kẻ tấn công có thể thay m1 bằng m1 || m2 và tính được mã băm dù không biết k
- Các hàm băm bị ảnh hưởng: MD5, SHA-1, SHA-2
- Thay đổi: H(m || k)
- An toàn hơn: sử dụng HMAC
53
H
k || m1
h1 ~ CVq
H
m2
m1 || H(k || m1)
→ (m1 || m2) || H(k || m1 || m2)
m1 || H(m1 || k)
→ (m2 || m1) || H(m2 || m1 || k)


![is-lec-b03 trang 52](../assets/is-lec-b03/p0052.webp)


## Trang 53 — HMAC
<a id="p53"></a>

HMAC
54
- Hashed MAC: xây dựng MAC dựa trên hàm băm m[0] m[1] m[2] || PB h
1
h
2
h
3
h
4
h h
h
h
IV
k ⨁ ipad
IV
(fixed)
h
h
k⨁opad
tag
PB: Padding Block


![is-lec-b03 trang 53](../assets/is-lec-b03/p0053.webp)


## Trang 54 — HMAC chống lại length extension attack
<a id="p54"></a>

HMAC chống lại length extension attack
55
H
k || m1
h1 ~ CVq
H
m2
m1 || H(k || m1)
→ (m1 || m2) || H(k || m1 ||
m2)
HMAC
m1
opad
HMAC
m1 || m2
opad


![is-lec-b03 trang 54](../assets/is-lec-b03/p0054.webp)


## Trang 55 — HMAC và MAC
<a id="p55"></a>

HMAC và MAC
- HMAC có tính chống đụng độ chắc chắn hơn do sử dụng hàm băm
- Tốc độ tính toán của HMAC nhanh hơn
- Kích thước giá trị tag được tạo bởi HMAC lớn hơn → an toàn hơn trước các tấn công
56


![is-lec-b03 trang 55](../assets/is-lec-b03/p0055.webp)


## Trang 56 — Tấn công tính đụng độ của hàm băm
<a id="p56"></a>

Tấn công tính đụng độ của hàm băm
- Đụng độ trong hàm băm: tồn tại m
1
≠ m
2
mà
H(m
1
) = H(m
2
)
- Nhắc lại: sự tồn tại các bản tin đụng độ dẫn đến các nguy cơ tấn công vào sơ đồ xác thực
- Tìm ra bản tin đụng độ: có thể thực hiện vét cạn
→ số bản tin cần tính tối thiểu là bao nhiêu sẽ chắc chắn thành công?


![is-lec-b03 trang 56](../assets/is-lec-b03/p0056.webp)


## Trang 57 — Nghịch lý ngày sinh (Birthday paradox)
<a id="p57"></a>

Nghịch lý ngày sinh (Birthday paradox)
- Bài toán: Khi chọn n người bất kỳ, xác suất để có tối thiểu 2 người có trùng ngày sinh là bao nhiêu?
- Số cách chọn ra n người bất kỳ: 365^n
- Số cách chọn ra n người không có cặp nào trùng ngày sinh: 365 x 364 x … x (365-(n-1)) = C^n
365
- Xác suất để chọn ra n người không có cặp nào trùng ngày sinh
*(công thức chép lại từ ảnh trang)*
$Q=\dfrac{365\times364\times\cdots\times(365-(n-1))}{365^n}$
- Xác suất cần tính: P = 1 – Q
- n = ? để P > 0.5 (cứ 2 lần chọn thì có 1 lần thỏa mãn)
58


![is-lec-b03 trang 57](../assets/is-lec-b03/p0057.webp)


## Trang 58 — Nghịch lý ngày sinh
<a id="p58"></a>

Nghịch lý ngày sinh
59


![is-lec-b03 trang 58](../assets/is-lec-b03/p0058.webp)


## Trang 59 — • Kiểm tra 2^(n/2) bản tin có xác suất tìm ra các bản tin đụng độ là ~ 0.5 • Cách thức tấn công: • Bước 1: Chọn ra 2^(n/2) bản tin ngẫu nhiên
<a id="p59"></a>

Tấn công dựa trên nghịch lý ngày sinh (Birthday paradox attack)
- Kiểm tra 2n/2 bản tin có xác suất tìm ra các bản tin đụng độ là ~ 0.5
- Cách thức tấn công:
- Bước 1: Chọn ra 2n/2 bản tin ngẫu nhiên
- Bước 2: Tính mã băm/MAC cho các bản tin
- Bước 3: Kiểm tra sự tồn tại của các bản tin đụng độ. Nếu không có, quay lại bước 1.
- Kỳ vọng: thành công sau 2 lần thử
60


![is-lec-b03 trang 59](../assets/is-lec-b03/p0059.webp)


## Trang 60 — 3. Chữ ký số
<a id="p60"></a>

3. Chữ ký số
61


![is-lec-b03 trang 60](../assets/is-lec-b03/p0060.webp)


## Trang 61 — Khái niệm – Digital Signature
<a id="p61"></a>

Khái niệm – Digital Signature
- Chữ kí số(Digital Signature) hay còn gọi là chữ ký điện tử là đoạn dữ liệu được bên gửi gắn vào văn bản gốc để chứng thực nguồn gốc và nội dung của văn bản
- Yêu cầu:
- Tính xác thực: người nhận có thể chứng minh được văn bản được ký bởi người gửi
- Chống từ chối: người gửi không thể phủ nhận được hành động ký vào văn bản
- Tính toàn vẹn: người nhận có thể chứng minh được không có ai sửa đổi văn bản đã được ký
- Không thể tái sử dụng: mỗi chữ ký chỉ có giá trị trên 1 văn bản
- Không thể giả mạo
- Đề nghị của Diffie-Hellman: Sử dụng khóa cá nhân trong mật mã công khai để tạo chữ ký.
62


![is-lec-b03 trang 61](../assets/is-lec-b03/p0061.webp)


## Trang 62 — Chữ ký số
<a id="p62"></a>

Chữ ký số
63
- Hàm sinh khóa: Gen()
- Hàm ký S(sk, m)
- Đầu vào:
- sk: Khóa ký
- m: Văn bản cần ký
- Đầu ra: chữ ký số sig
- Hàm kiểm tra: V(pk, m, sig)
- Đầu vào:
- pk: Khóa thẩm tra
- m, sig
- Đầu ra: True/False
- Hàm ký phải có tính
ngẫu nhiên
- Bất kỳ ai có khóa sk đều
có thể tạo chữ ký
- Bất kỳ ai có khóa pk đều
có thể kiểm tra chữ ký
- Tính đúng đắn: V(pk, m, S(sk,m)) = True


![is-lec-b03 trang 62](../assets/is-lec-b03/p0062.webp)


## Trang 63 — Tấn công vào chữ ký số
<a id="p63"></a>

Tấn công vào chữ ký số
- Kẻ tấn công chọn trước một số bản tin
*(công thức chép lại từ ảnh trang)*
Kẻ tấn công chọn trước một số bản tin $m_1,m_2,\ldots,m_q$ và có chữ ký của bản tin đó $sig_i\leftarrow S(sk,m_i)$
Mục tiêu: tạo ra chữ ký cho bản tin $m\notin\{m_1,m_2,\ldots,m_q\}$
1
2
←
1
2
- Yêu cầu đối với chữ ký số: Xác suất tấn công thành công là không đáng kể
- Quiz: Nếu kẻ tấn công tìm được 2 bản tin m
1
, m
2
sao cho V(pk, m
1
, sig) = V(pk, m
2
, sig) ∀(sk, pk)thì
chữ ký số đó có an toàn không?
64


![is-lec-b03 trang 63](../assets/is-lec-b03/p0063.webp)


## Trang 64 — Một số ứng dụng của chữ ký số
<a id="p64"></a>

Một số ứng dụng của chữ ký số
- Chữ ký xác thực phần mềm
- Chữ ký xác thực giao dịch
- Chữ ký xác thực thư điện tử: DKIM
- …
65
sk
Khởi tạo cài đặt, pk
Cập nhật, sig
Chi tiết giao dịch,
Mã PIN (nếu có) sk
Chi tiết giao dịch và
Chữ ký số Chữ ký số


![is-lec-b03 trang 64](../assets/is-lec-b03/p0064.webp)


## Trang 65 — Một số ứng dụng của chữ ký số (1) • Ký văn bản trên hệ thống doffice.hust.edu.vn
<a id="p65"></a>

66
Một số ứng dụng của chữ ký số (1)
- Ký văn bản trên hệ thống doffice.hust.edu.vn


![is-lec-b03 trang 65](../assets/is-lec-b03/p0065.webp)


## Trang 66 — Một số ứng dụng của chữ ký số (2) • Nộp hồ sơ khi sử dụng dịch vụ công trực tuyến
<a id="p66"></a>

67
Một số ứng dụng của chữ ký số (2)
- Nộp hồ sơ khi sử dụng dịch vụ công trực tuyến
- Ví dụ: doanh nghiệp nộp thuế điện tử
- Nghị quyết 130/NQ-CP vào tháng 09/2022: Cung cấp chữ ký số cá nhân cho người dân khi sử dụng dịch vụ công trực tuyến


![is-lec-b03 trang 66](../assets/is-lec-b03/p0066.webp)


## Trang 67 — Một số ứng dụng của chữ ký số (3) • Chữ ký số văn bản điện tử
<a id="p67"></a>

68
Một số ứng dụng của chữ ký số (3)
- Chữ ký số văn bản điện tử


![is-lec-b03 trang 67](../assets/is-lec-b03/p0067.webp)


## Trang 68 — Một số ứng dụng của chữ ký số (4) • Chữ ký số phần mềm
<a id="p68"></a>

69
Một số ứng dụng của chữ ký số (4)
- Chữ ký số phần mềm
- Công ty phát hành phần mềm ký lên bộ cài đặt
- Hệ điều hành chứng thực khi người dùng cài đặt
Phần mềm có chữ ký số tin cậy Phần mềm không có chữ ký số tin cậy


![is-lec-b03 trang 68](../assets/is-lec-b03/p0068.webp)


## Trang 69 — Một số ứng dụng của chữ ký số (5) • Chữ ký số xác thực đăng nhập
<a id="p69"></a>

70
Một số ứng dụng của chữ ký số (5)
- Chữ ký số xác thực đăng nhập


![is-lec-b03 trang 69](../assets/is-lec-b03/p0069.webp)


## Trang 70 — Chữ ký số sử dụng mật mã KCK
<a id="p70"></a>

Chữ ký số sử dụng mật mã KCK
71
- Phía gửi : hàm ký
1. Băm bản tin gốc, thu được giá
trị băm h
2. Mã hóa giá trị băm bằng khóa
riêng → chữ kí số sig
3. Gắn chữ kí số lên bản tin gốc (m
|| sig)
- Phía nhận : hàm xác thực
1. Tách chữ kí số sig khỏi bản tin.
2. Băm bản tin m, thu được giá trị
băm h
3. Giải mã sig với khóa công khai
của người gửi, thu được h’
4. So sánh : h và h’. Kết luận.


![is-lec-b03 trang 70](../assets/is-lec-b03/p0070.webp)


## Trang 71 — Chữ ký số RSA
<a id="p71"></a>

Chữ ký số RSA
- Sinh cặp khóa: k
U
= (n, e), k
R
= (n, d)
- Chữ ký: sig = E(k
R
, H(m)) = H(m)^d mod n
- Thẩm tra: nếu H(m) = sig^e mod n thì chấp nhận
72
D(kU
, sig)


![is-lec-b03 trang 71](../assets/is-lec-b03/p0071.webp)


## Trang 72 — Chuẩn chữ ký số DSS (Đọc thêm)
<a id="p72"></a>

Chuẩn chữ ký số DSS (Đọc thêm)
- Digital Signature Standard
- Các tham số:
- Hàm băm H
- L: là bội số của 64, N ≤ Kích thước mã băm
- Tạo khóa nhóm k
UG
= (p, q, g):
- Số nguyên tố q kích thước N bit
- Số nguyên p kích thước L bit, sao cho p−1 là bội số của q
- Chọn h là ngẫu nhiên 2 ≤ h ≤ p − 2
- g = h(p - 1)/q mod p
- Khóa riêng: x ngẫu nhiên thỏa mãn 0 < x < q
- Khóa công khai: y = g^x mod p
73


![is-lec-b03 trang 72](../assets/is-lec-b03/p0072.webp)


## Trang 73 — Chuẩn chữ ký số DSS
<a id="p73"></a>

Chuẩn chữ ký số DSS
- Tạo chữ ký:
- Chọn giá trị 0 < k < q ngẫu nhiên
- Tính r = (g^k mod p) mod q ; nếu r = 0 thì chọn lại k
- Tính s = [k -1 (H(m) + xr)] mod q; nếu s = 0 thì chọn lại k
- Chữ ký (r, s)
- Thẩm tra chữ ký:
- w = (s)^(-1) mod q
- u1 = [H(m)w] mod q
- u2 = rw mod q
- v = [(g^(u1)y^(u2)) mod p] mod q
- Nếu v = r thì chữ ký hợp lệ
74


![is-lec-b03 trang 73](../assets/is-lec-b03/p0073.webp)


## Trang 74 — Chữ ký số KCK cung cấp dịch vụ nào?
<a id="p74"></a>

Chữ ký số KCK cung cấp dịch vụ nào?
- Toàn vẹn: đối phương không thể thay đổi bản tin mà không bị phát hiện
- Xác thực danh tính: Nếu Alice xác thực chữ ký hợp lệ với khóa công khai của Bob thì Alice có thể xác định được người tạo bản tin là Bob
- Chống từ chối: Bob không thể phủ nhận được bản tin mà anh ta đã tạo ra
- Không có khả năng giữ bí mật:
- Nếu chữ ký số không thay đổi, kẻ tấn công có thêm thông tin về bản tin gốc
75


![is-lec-b03 trang 74](../assets/is-lec-b03/p0074.webp)


## Trang 75 — Chữ ký mù (Blind Signature)
<a id="p75"></a>

Chữ ký mù (Blind Signature)
- Một số giao dịch điện tử yêu cầu cần che giấu thông tin cá nhân của các bên tham gia:
- Thương mại điện tử
- Bầu cử điện tử
- Chữ ký mù: người ký không biết nội dung của văn bản
- Người kiểm tra tính hợp lệ của phiếu bầu không được phép biết nội dung của phiếu (tên cử tri, người được cử tri bầu...)
- Sau khi xác minh và chấp nhận cho khách hàng rút tiền, ngân hàng không thể kiểm tra lại trên tờ tiền điện tử lưu thông có tên người rút là gì.
76


![is-lec-b03 trang 75](../assets/is-lec-b03/p0075.webp)


## Trang 76 — Chữ ký mù RSA cho Phiếu bầu điện tử
<a id="p76"></a>

Chữ ký mù RSA cho Phiếu bầu điện tử
- Cơ quan bầu cử sử dụng cặp khóa k
U
= (e,n), k
R
= (d,n)
- Sau khi đã thực hiện xác thực với cơ quan bầu cử,
Alice điền thông tin trên phiếu bầu. Thông tin này được ghi lên bản tin x:
- Chọn 1 giá trị ngẫu nhiên r
- Làm mù nội dung lá phiếu: m’ = (H(x).r^e) mod n
- Đưa cho cơ quan bầu cử ký
- Cơ quan BC thực hiện ký mù
s’ = (m’)^d mod n = ((H(x))^d.r) mod n
- Alice xóa mù chữ ký: s = s’.r^(−1) mod n = (H(x))^d mod n
Lưu ý 1 < r^(−1) < n là giá trị sao cho r.r^(−1) mod n = 1
- Phiếu điện tử của Alice (x, s)
- Làm thế nào để cơ quan kiểm phiếu tin tưởng đây là phiếu bầu do cơ quan bầu cử phát hành?
77
Chữ ký điện
tử của cơ
quan BC lên
X


![is-lec-b03 trang 76](../assets/is-lec-b03/p0076.webp)


## Trang 77 — An toàn cho chữ ký số
<a id="p77"></a>

An toàn cho chữ ký số
78
- Tấn công phát lại
- Sự an toàn của khóa cá nhân
- Vấn đề: nếu khóa cá nhân bị kẻ tấn công đánh cắp, hắn có thể giả mạo chữ ký của người sở hữu khóa.
- Giải pháp:
- Bảo vệ bằng mật khẩu
- Sử dụng thẻ thông minh(Smart Card)
- Sử dụng thiết bị lưu trữ an toàn (USB Token)
- Sự tin cậy của khóa công khai.
- Vấn đề: kẻ tấn công làm sử dụng khóa công khai giả mạo. Nếu người dùng bị đánh lừa, họ sẽ tin cậy vào chữ ký giả mạo
- Giải pháp: sử dụng hệ thống PKI để phát hành khóa công khai dưới dạng chứng thư số


![is-lec-b03 trang 77](../assets/is-lec-b03/p0077.webp)


## Trang 78 — Bảo vệ khóa cá nhân(1)
<a id="p78"></a>

Bảo vệ khóa cá nhân(1)
79
- Khóa cá nhân được đóng gói vào
file(ví dụ .pfx), lưu trên thiết bị nhớ thông thường (ổ cứng, USB…)
- File được bảo vệ bởi mật khẩu
dạng mã PIN
- Mức an toàn thấp nhất:
- Dễ dàng sao chép file chứa khóa
- Mã PIN có thể bị đoán nhận


![is-lec-b03 trang 78](../assets/is-lec-b03/p0078.webp)


## Trang 79 — Mô hình sử dụng
<a id="p79"></a>

Mô hình sử dụng
- Bảo vệ khóa cá nhân
- Sử dụng khóa để tạo chữ ký
80
Người dùng
Tạo khóa mã
bảo vệ
Mật khẩu
Mã hóa
Khóa cá nhân
File mã của khóa
cá nhân
Chương trình ký
Giải mã
Mật khẩu
Ký
Khóa
cá nhân
Chữ ký số
File mã chứa
khóa cá nhân
Văn bản cần ký


![is-lec-b03 trang 79](../assets/is-lec-b03/p0079.webp)


## Trang 80 — Cải tiến
<a id="p80"></a>

Cải tiến
- Bảo vệ khóa cá nhân
- Sử dụng khóa để tạo chữ ký
81
Người dùng
Tạo khóa mã
bảo vệ
Mật khẩu
Mã hóa
Khóa cá nhân
File mã của
khóa cá nhân
Key Store
Do HĐH quản lý
Chương trình ký
Mật khẩu
Key Store
Giải mã
Mã băm
Ký
Văn bản
cần ký
Chữ ký


![is-lec-b03 trang 80](../assets/is-lec-b03/p0080.webp)


## Trang 81 — Bảo vệ khóa cá nhân(2)
<a id="p81"></a>

Bảo vệ khóa cá nhân(2)
82
- Khóa được lưu trữ trên chip điện
tử (IC) của Smart Card
- Khi thực hiện ký số:
- Giá trị băm được truyền vào chip IC
- Chip IC mã hóa giá trị băm bằng khóa
cá nhân (yêu cầu người dùng nhập mã
PIN) → chữ ký số
- Truyền chữ ký số từ Smart Card tới ứng dụng
- Yêu cầu:
- Phải có đầu đọc chuyên dụng
- Thư viện API để giao tiếp


![is-lec-b03 trang 81](../assets/is-lec-b03/p0081.webp)


## Trang 82 — Smart card
<a id="p82"></a>

Smart card
- Bảo vệ khóa cá nhân
- Sử dụng khóa để tạo chữ ký
83
Người dùng
Tạo khóa mã
bảo vệ
Mật khẩu Mã hóa
Khóa cá nhân
Chương trình ký
Mật khẩu
Smart Card
Giải mã
Mã băm
Ký
Văn bản
cần ký
Smart Card
Chữ ký


![is-lec-b03 trang 82](../assets/is-lec-b03/p0082.webp)


## Trang 83 — Bảo vệ khóa cá nhân (3)
<a id="p83"></a>

Bảo vệ khóa cá nhân (3)
84
- Khóa được lưu trữ trong thiết bị
nhớ chuyên dụng, sử dụng giao
tiếp USB
- Có nhiều mức độ giải pháp khác
nhau:
- Chỉ có chức năng lưu trữ khóa, cho
phép ứng dụng truy xuất khóa cá
nhân để sử dụng
- Kịch bản sử dụng tương tự Smart
Card
- Khóa có thể được sinh ngay trên
thiết bị


![is-lec-b03 trang 83](../assets/is-lec-b03/p0083.webp)
