# Bai04.Giao_thuc_mat_ma.pdf

- doc_id: `is-lec-b04`
- nguồn: `information-security/lectures/Bai04.Giao_thuc_mat_ma.pdf`
- loại: slides
- số trang: 61
- origin: extracted (tự động, nguyên văn)


## Trang 1 — Quản lý và phân phối khóa
<a id="p1"></a>

Bài 4.
Quản lý và phân phối khóa
1


![is-lec-b04 trang 1](../assets/is-lec-b04/p0001.webp)


## Trang 2 — Nội dung
<a id="p2"></a>

Nội dung
- Giới thiệu chung về giao thức mật mã
- Các giao thức trao đổi khóa đối xứng
- Các giao thức trao đổi khóa công khai
- Hạ tầng khóa công khai(PKI)
2


![is-lec-b04 trang 2](../assets/is-lec-b04/p0002.webp)


## Trang 3
<a id="p3"></a>

1. Giới thiệu chung về giao thức mật mã
3


![is-lec-b04 trang 3](../assets/is-lec-b04/p0003.webp)


## Trang 4 — Giao thức mật mã là gì?
<a id="p4"></a>

Giao thức mật mã là gì?
- Chúng ta đã biết về “mật mã” và các ứng dụng của nó:
- Bảo mật
- Xác thực
- Nhưng chúng ta cần biết “Sử dụng mật mã như thế nào?”
- Hệ mật mã an toàn chưa đủ để làm cho quá trình trao đổi thông tin an toàn
- Cần phải tính đến các yếu tố, cá nhân tham gia không trung thực
- Giao thức là một chuỗi các bước thực hiện mà các bên phải thực hiện để hoàn thành một tác vụ nào đó.
- Bao gồm cả quy cách biểu diễn thông tin trao đổi
- Giao thức mật mã: giao thức sử dụng các hệ mật mã để đạt được các mục tiêu an toàn bảo mật
4


![is-lec-b04 trang 4](../assets/is-lec-b04/p0004.webp)


## Trang 5 — Các đặc tính của giao thức mật mã
<a id="p5"></a>

Các đặc tính của giao thức mật mã
- Đặc tính của giao thức truyền thông:
- Các bên tham gia phải hiểu về các bước thực hiện giao thức
- Các bên phải đồng ý tuân thủ chặt chẽ các bước thực hiện
- Không có sự nhập nhằng trong giao thức
- Giao thức phải định nghĩa đầy đủ hành động cho mọi tình huống có thể
- Đặc tính riêng cho giao thức mật mã: Không bên nào thu được nhiều lợi ích hơn so với thiết kế của giao thức
5


![is-lec-b04 trang 5](../assets/is-lec-b04/p0005.webp)


## Trang 6 — Các yêu cầu của giao thức mật mã
<a id="p6"></a>

Các yêu cầu của giao thức mật mã
- Forward Secrecy: Dữ liệu của các phiên đã thực hiện trong quá khứ không thể được sử dụng để tấn công thỏa hiệp vào phiên trong tương lai
- Backward Secrecy: Dữ liệu của các phiên đã thực hiện vẫn được đảm bảo an toàn nếu các phiên trong tương lai bị tấn công thỏa hiệp.
- Với giao thức phân phối khóa:
- Perfect Forward Secrecy: Khóa ngắn hạn(short-term key) vẫn phải an toàn nếu trong tương lai khóa dài hạn
(long-term key) không còn an toàn
6


![is-lec-b04 trang 6](../assets/is-lec-b04/p0006.webp)


## Trang 7 — Giao thức có trọng tài(Trusted arbitrator)
<a id="p7"></a>

Giao thức có trọng tài(Trusted arbitrator)
- Trọng tài là bên thứ 3 thỏa mãn:
- Không có quyền lợi riêng trong giao thức
- Không thiên vị
- Các bên cần tin tưởng vào trọng tài
- Mọi thông tin từ trọng tài là đúng và tin cậy
- Trọng tài luôn hoàn thành đầy đủ nhiệm vụ trong giao thức
- Ví dụ: Alice cần bán một chiếc máy tính cho Bob, người sẽ trả bằng séc
- Alice muốn nhận tờ séc trước để kiểm tra
- Bob muốn nhận máy tính trước khi giao séc
7


![is-lec-b04 trang 7](../assets/is-lec-b04/p0007.webp)


## Trang 8 — Giao thức có trọng tài – Ví dụ 1
<a id="p8"></a>

Giao thức có trọng tài – Ví dụ 1
- Alice và Bob tin tưởng vào Trent-Bên thứ 3 mà cả
2 cùng tin tưởng
8
(1)
(2)
(3)
(4)
(5)
OK
(6)
OK
(7)
Trent
Alice Bob


![is-lec-b04 trang 8](../assets/is-lec-b04/p0008.webp)


## Trang 9 — Giao thức có trọng tài – Ví dụ 2
<a id="p9"></a>

Giao thức có trọng tài – Ví dụ 2
- Alice tin tưởng vào ngân hàng mà Bob ủy nhiệm
9
Alice
Bob
(1)
(2)
(3)
(3)
Tờ séc có xác thực của ngân hàng


![is-lec-b04 trang 9](../assets/is-lec-b04/p0009.webp)


## Trang 10 — Giao thức sử dụng trọng tài
<a id="p10"></a>

Giao thức sử dụng trọng tài
- Khi 2 bên đã không tin tưởng nhau, có thể đặt niềm tin vào bên thứ 3 không?
- Tăng chi phí
- Tăng trễ
- Trọng tài trở thành “cổ chai” trong hệ thống
- Trọng tài bị tấn công
10


![is-lec-b04 trang 10](../assets/is-lec-b04/p0010.webp)


## Trang 11 — Giao thức có người phân xử(Adjudicated Protocols)
<a id="p11"></a>

Giao thức có người phân xử(Adjudicated Protocols)
- Chia giao thức có trọng tài thành 2 giao thức:
- Giao thức không cần đến trọng tài, có thể thực hiện bất kỳ khi nào
2 bên muốn
- Giao thức cần người phân xử: chỉ sử dụng khi có tranh chấp
- Hãy xem xét lại giao dịch trong ví dụ trên với giải pháp mới này!
(1) Alice và Bob thỏa thuận hợp đồng
(2) Hai bên cùng ký xác thực vào hợp đồng
(3) Thực hiện giao dịch
Nếu có tranh chấp:
(4) Alice trình bằng chứng cho người phán xử
(5) Bob trình bằng chứng cho người phán xử
11


![is-lec-b04 trang 11](../assets/is-lec-b04/p0011.webp)


## Trang 12 — Giao thức tự phân xử(Self-Enforcing Protocols) • Không cần đến bên thứ 3 • Giao thức có cơ chế để một bên có thể phát hiện sự gian lận của bên còn lại • Thông t
<a id="p12"></a>

Giao thức tự phân xử(Self-Enforcing Protocols)
- Không cần đến bên thứ 3
- Giao thức có cơ chế để một bên có thể phát hiện sự gian lận của bên còn lại
- Thông thường giao thức là rất phức tạp
- Ví dụ: Các giao thức trong mạng Bitcoin
- Không phải tình huống nào cũng có thể tìm ra giao thức như vậy
12


![is-lec-b04 trang 12](../assets/is-lec-b04/p0012.webp)


## Trang 13 — Các dạng tấn công vào giao thức mật mã
<a id="p13"></a>

Các dạng tấn công vào giao thức mật mã
- Có thể lợi dụng các điểm yếu trong:
- Hệ mật mã
- Các bước thực hiện
- Tấn công thụ động: nghe trộm
- Tấn công chủ động: can thiệp vào giao thức
- Chèn thông điệp
- Thay thế thông điệp
- Sử dụng lại thông điệp
- Giả mạo một trong các bên
13


![is-lec-b04 trang 13](../assets/is-lec-b04/p0013.webp)


## Trang 14
<a id="p14"></a>

2. Các giao thức phân phối khóa bí mật
14


![is-lec-b04 trang 14](../assets/is-lec-b04/p0014.webp)


## Trang 15 — Hãy xem lại sơ đồ bảo mật sử dụng mật mã KĐX
<a id="p15"></a>

Hãy xem lại sơ đồ bảo mật sử dụng mật mã KĐX
15
Mã hóa Giải mã
Kênh truyền
Thám mã
M
kS
kS
m
c c
m*
kS
*
Bob
Kẻ tấn công
?
Làm thế nào để Alice
chuyển khóa một cách an
toàn cho Bob!
Alice


![is-lec-b04 trang 15](../assets/is-lec-b04/p0015.webp)


## Trang 16 — Giao thức phân phối khóa không tập trung
<a id="p16"></a>

Giao thức phân phối khóa không tập trung
- Khóa chính: k
M
đã được A và B chia sẻ an toàn
- Làm thế nào?
- Khóa chính được sử dụng để trao đổi khóa phiên K
S
- Khóa phiên k
S
: sử dụng để mã hóa dữ liệu trao
đổi
- Giao thức 1.1
(1) A → B: ID
A
(2) B → A: E(k
M
, ID
B
||k
S
)
- Giao thức này đã đủ an toàn chưa?
- Tấn công nghe lén
- Tấn công thay thế
- Tấn công giả mạo
- Tấn công phát lại
16


![is-lec-b04 trang 16](../assets/is-lec-b04/p0016.webp)


## Trang 17 — Tấn công phát lại vào giao thức 1.1
<a id="p17"></a>

Tấn công phát lại vào giao thức 1.1
- C là kẻ tấn công đã thu thập được khóa k s old và bản tin số (2) khi phân phối khóa này.
- C thay thế bản tin số (2) của phiên hiện tại bằng bản tin cũ:
B→C→A: E(k
M
, ID
B
|| k
s
old)
→A bị đánh lừa dùng khóa k
s
old
→A → B: E(k
s
old, secret)
→A cần phải xác định khóa trong bản tin số (2) là khóa mới của phiên hiện tại mà B trao chuyển
17


![is-lec-b04 trang 17](../assets/is-lec-b04/p0017.webp)


## Trang 18 — • Sử dụng các yếu tố chống tấn công phát lại (replay attack)
<a id="p18"></a>

Giao thức phân phối khóa không tập trung – Giao thức 1.2
- Sử dụng các yếu tố chống tấn công phát lại
(replay attack)
(1) A → B: ID
A
|| N
1
(2) B → A: E(k
M
, ID
B
|| k
S
|| N
1
|| N
2
)
(3) A → B: A kiểm tra N
1
và gửi E(k
S
, N
2
)
(4) B kiểm tra N
2
- E: Hàm mã hóa có xác thực
- N
1
, N
2
: Giá trị nonce (dùng 1 lần)
- Xem xét việc thỏa mãn các yêu cầu của giao thức mật mã
- Hạn chế của phân phối khóa không tập trung?
18


![is-lec-b04 trang 18](../assets/is-lec-b04/p0018.webp)


## Trang 19 — Sơ đồ trao đổi khóa Diffie-Hellman
<a id="p19"></a>

Sơ đồ trao đổi khóa Diffie-Hellman
- Alice và Bob cùng chia sẻ một khóa nhóm (p, g).
Trong đó
- p là một số nguyên tố
- 1< g < p thỏa mãn: (g^i mod p) ≠ (g^j mod p) ∀ 1 ≤ i ≠ j < p
19
XA
< p
YA
= g^X
A
mod p
XB
< p
YB
= g^X
B
mod p
YA
YB
A
kS
= YB
X
A
mod p
= (g^X
B
mod p)^X
A
mod p
= g^X
A
X
B
mod p
kS
= YA
X
B
mod p
= g^X
A
X
B
mod p
B


![is-lec-b04 trang 19](../assets/is-lec-b04/p0019.webp)


## Trang 20 — Ví dụ
<a id="p20"></a>

Ví dụ
- Khóa nhóm: p = 71, g= 7
- Hãy tự kiểm tra điều kiện thỏa mãn của g
- A chọn X
A
= 5, tính Y
A
= 7^5 mod 71 = 51
Sơ đồ này đạt những yêu cầu nào?
20
YA
YB
A B
XA
= 5
YA
= 7^5 mod 71 = 51
XB
= 12
YB
= 7^12 mod 71 = 4
kS
= 51^12 mod 71 = 30
kS
= 4^5 mod 71 = 30


![is-lec-b04 trang 20](../assets/is-lec-b04/p0020.webp)


## Trang 21 — Tấn công sơ đồ trao đổi khóa Diffie-Hellman
<a id="p21"></a>

Tấn công sơ đồ trao đổi khóa Diffie-Hellman
- Nhắc lại sơ đồ:
- Kịch bản tấn công man-in-the-middle
- C sinh 2 cặp khóa (X’
A
,Y’
A
) và (X’
B
,Y’
B
)
- Tráo khóa Y
A
bằng Y’
A
, Y
B
bằng Y’
B
- Hãy suy luận xem tại sao C có thể biết được mọi thông tin A và B trao đổi với nhau
21
XA
< p
YA
= g^X
A
mod p
XB
< p
YB
= g^X
B
mod p
YA
YB
A
kS
= YB
X
A
mod p
kS
= YA
X
B
mod p
B


![is-lec-b04 trang 21](../assets/is-lec-b04/p0021.webp)


## Trang 22 — Giao thức phân phối khóa tập trung
<a id="p22"></a>

Giao thức phân phối khóa tập trung
- Sử dụng bên thứ 3 được tin cậy – KDC (Key
Distribution Centre):
- Sinh khóa bí mật k
S
- Phân phối k
S
tới A và B
- A và KDC đã chia sẻ một khóa bí mật k
A
, B và
KDC đã chia sẻ một khóa bí mật k
B
- Làm thế nào?
22


![is-lec-b04 trang 22](../assets/is-lec-b04/p0022.webp)


## Trang 23 — Giao thức phân phối khóa tập trung-Giao thức 2.1 (1) A → KDC: IDA || IDB (2) KDC → A: E(kA, kS || IDA || IDB || E(kB, IDA || kS)) (3) A giải mã (2), thu được kS
<a id="p23"></a>

Giao thức phân phối khóa tập trung-Giao thức 2.1
(1) A → KDC: ID
A
|| ID
B
(2) KDC → A: E(k
A
, k
S
|| ID
A
|| ID
B
|| E(k
B
, ID
A
|| k
S
))
(3) A giải mã (2), thu được k
S
(4) A → B: E(k
B
, ID
A
|| k
S
). B giải mã, thu được k
S
(5) A B: E(k
S
, Data)
- E: Mã hóa có xác thực
- Hãy xem xét tính an toàn của giao thức này?
- Tấn công nghe lén
- Tấn công thay thế
- Tấn công giả mạo
- Tấn công phát lại
23


![is-lec-b04 trang 23](../assets/is-lec-b04/p0023.webp)


## Trang 24 — Giao thức 2.2 (Needham-Schroeder)
<a id="p24"></a>

Giao thức 2.2 (Needham-Schroeder)
(1) A → KDC: ID
A
|| ID
B
|| N
1
(2) KDC → A: E(k
A
, k
S
|| ID
A
|| ID
B
|| N
1
|| E(k
B
, ID
A
|| k
S
))
(3) A giải mã, kiểm tra N
1
thu được k
S
(4) A → B: E(k
B
, ID
A
|| k
S
) ← B giải mã, thu được k
S
(5) B → A: E(k
S
, N
2
) ← A giải mã, có được N
2
, tính f(N
2
)
(6) A → B: E(k
S
, f(N
2
)) ← B giải mã kiểm tra f(N
2
)
(7) A B: E(k
S
, Data)
E: mã hóa có xác thực
N
1
, N
2
: giá trị dùng 1 lần (nonce)
f(x): hàm biến đổi sao cho f(x) ≠ x với mọi x(Tại sao cần?)
- Hãy xem xét lại tính an toàn của giao thức này!
24


![is-lec-b04 trang 24](../assets/is-lec-b04/p0024.webp)


## Trang 25 — Giả định tấn công vào (4)
<a id="p25"></a>

Giả định tấn công vào (4)
- (4) A → C → B: E(k
B
, ID
A
|| k
S
old)
B giải mã và có khóa k
s
old
(5) B → A: E(k
s
old, N
2
)
A giải mã D(k
s
, E(k
s
old, N
2
)) = N’
2
≠ N
2
(6)A→B: E(k
s,
f(N’
2
))
B giải mã D(k
s
old, E(k
s
, f(N’
2
))) ≠ f(N’
2
) ≠ f(N
2
)
→ B từ chối phiên truyền tin
25


![is-lec-b04 trang 25](../assets/is-lec-b04/p0025.webp)


## Trang 26 — Giao thức 2.3 (Denning)
<a id="p26"></a>

Giao thức 2.3 (Denning)
(1) A → KDC: ID
A
|| ID
B
(2) KDC → A: E(k
A
, k
S
|| ID
A
|| ID
B
|| T || E(k
B
, ID
A
|| k
S
|| T))
(3) A giải mã, kiểm tra T, thu được k
S
(4) A → B: E(k
B
, ID
A
|| k
S
|| T) ← B giải mã, kiểm tra T
(5) B → A: E(k
S
, N
1
)
(6) A → B: E(k
S
, f(N
1
)) ← B giải mã, kiểm tra N
1
(7) A B: E(k
S
, Data)
E: mã hóa có xác thực
T: nhãn thời gian (time stamp) là thời điểm KDC phát bản tin
- Kiểm tra tính an toàn của sơ đồ này khi mất đồng bộ đồng hồ của các bên
26


![is-lec-b04 trang 26](../assets/is-lec-b04/p0026.webp)


## Trang 27 — Giao thức 2.3 (Denning)
<a id="p27"></a>

Giao thức 2.3 (Denning)
27


![is-lec-b04 trang 27](../assets/is-lec-b04/p0027.webp)


## Trang 28 — Giao thức 2.4 (Kehne)
<a id="p28"></a>

Giao thức 2.4 (Kehne)
(1) A → B: ID
A
|| N
A
(2) B → KDC: ID
B
|| N
B
|| E(k
B
, ID
A
|| N
A
|| T
B
)
(3) KDC → A: E(k
A
, ID
B
|| N
A
|| k
S
) || E(k
B
, ID
A
|| k
S
|| T
B
) || N
B
A giải mã, kiểm tra N
A
→ chấp nhận k
S
nếu N
A
hợp lệ
(4) A →B: E(k
B
, ID
A
|| k
S
|| T
B
) || E(k
S
, N
B
)
B giải mã, kiểm tra T
B
→ chấp nhận k
S
nếu T
B
hợp lệ
→ giải mã với k
S
, biết N
B
(4) và so sánh với N
B
(2) → xác nhận
được khóa k
S
mà A dùng giống B đang có
T
B
: Thời điểm B gửi bản tin số (2)
- Vì sao việc sử dụng nhãn thời gian T
B
của B tốt hơn nhãn
thời gian T của KDC trong giao thức 2.3
28


![is-lec-b04 trang 28](../assets/is-lec-b04/p0028.webp)


## Trang 29 — Giao thức 2.4 (Kehne)
<a id="p29"></a>

Giao thức 2.4 (Kehne)
29


![is-lec-b04 trang 29](../assets/is-lec-b04/p0029.webp)


## Trang 30
<a id="p30"></a>

3. Các giao thức phân phối khóa công khai
30


![is-lec-b04 trang 30](../assets/is-lec-b04/p0030.webp)


## Trang 31 — Hãy xem lại sơ đồ bảo mật sử dụng mật mã KCK
<a id="p31"></a>

Hãy xem lại sơ đồ bảo mật sử dụng mật mã KCK
31
Mã hóa Giải mã
Kênh truyền
Thám mã
M
kUB
kRB
M
C C
m*
k*
RB
Kẻ tấn
công
Alice
?
Alice có thể chắc chắn
rằng khóa kUB
đúng là
khóa công khai của
Bob?
Bob


![is-lec-b04 trang 31](../assets/is-lec-b04/p0031.webp)


## Trang 32 — Giao thức phân phối khóa không tập trung
<a id="p32"></a>

Giao thức phân phối khóa không tập trung
- Hãy xem xét giao thức sau(Giao thức 3.1):
(1) A → B: ID
A
|| k
UA
|| N
1
(2) B → A: ID
B
|| k
UB
|| N
2
|| E(k
UA
, f(N
1
))
(3) A kiểm tra f(N
1
)
A → B: E(k
UB
, g(N
2
))
(4) B kiểm tra g(N
2
)
(5) B → A: E(k
UA
, Data
A
)
(6) A → B: E(k
UB
, Data
B
)
- f(x) và g(x) là các hàm xác thực như MAC, HMAC
32


![is-lec-b04 trang 32](../assets/is-lec-b04/p0032.webp)


## Trang 33 — Giao thức 3.1 – Tấn công man-in-the-middle
<a id="p33"></a>

Giao thức 3.1 – Tấn công man-in-the-middle
- C tự sinh cặp khóa (k’
UA
, k’
RA
) và (k’
UB
, k’
RB
)
33
A C B
(1) A → B: IDA
|| kUA
|| N1 (1’) C → B: IDA
|| k’UA
|| N1
(2)B→A: IDB
|| kUB
|| E(k’UA
, f(N1
)) || N2
(2’)C→A: IDB
|| k’UB
|| E(kUA
, f(N1
)) || N2
(3) A → B: E(k’UB
, g(N2
))
(3’) C → B: E(kUB
, g(N2
))
(4)B→A: E(k’UA
, DataB
)
(4’)B→A: E(kUA
, DataB
)
(5) A → B: E(k’UB
, DataA
)
(5) A → B: E(kUB
, DataA
)
Reflection attack


![is-lec-b04 trang 33](../assets/is-lec-b04/p0033.webp)


## Trang 34 — Giao thức 3.2 (Đọc thêm)
<a id="p34"></a>

Giao thức 3.2 (Đọc thêm)
- Hãy xem xét giao thức sau(Giao thức 3.2):
(1) A → B: ID
A
|| k
UA
|| N
1
(2) B → A: ID
B
|| k
UB
|| N
2
|| E(k
UA
, f(N
1
))
(3) A → B: E(k
UB
, g(N
2
))
(4) B gửi phần còn lại bản tin E(k
UA
, f(N
1
))
(4’) A giải mã với k
RA
nhận được f(N
1
) và kiểm tra
A gửi phần còn lại của bản tin E(k
UB
, g(N
2
)) cho
B
(4’’) B giải mã với k
RB
nhận được g(N
2
) và kiểm tra.
(5) B → A: E(k
UA
, Data
A
)
(6) A → B: E(k
UB
, Data
B
)
34
B chỉ gửi một phần của
mẩu tin này cho A
A chỉ gửi một phần mẩu tin này cho B


![is-lec-b04 trang 34](../assets/is-lec-b04/p0034.webp)


## Trang 35 — Phân phối khóa không tập trung
<a id="p35"></a>

Phân phối khóa không tập trung
- A và B gặp nhau trong ngày làm việc đầu tiên và trao đổi khóa k
UA
và k
UB
trực tiếp
- Làm cách nào để phân khóa công khai của C tới
A và B?
- Nếu A và C đã trao đổi khóa công khai một cách tin cậy:
- Trao chuyển khóa dựa trên tin cậy ngang hàng → danh sách tin cậy (Trusted List)
- A→B: k
UC
|| Chữ ký số của A
- Khái niệm chữ ký số sẽ được đề cập sau
35


![is-lec-b04 trang 35](../assets/is-lec-b04/p0035.webp)


## Trang 36 — Giao thức 4.1
<a id="p36"></a>

Giao thức 4.1
- Sử dụng bên thứ 3 tin cậy – PKA (Public Key Authority)
- Có cặp khóa (k
UPKA
, k
RPKA
)
- Ngày làm việc đầu tiên:
- PKA Nhận các khóa công khai k
UA
của A và k
UB
của B
- A và B nhận khóa công khai k
UPKA
của PKA
- Giao thức 4.1
(1) A → PKA: ID
A
|| ID
B
(2) PKA → A: E(k
RPKA
, ID
B
|| k
UB
)
(3) A → B: E(k
UB
, N
1
)
(4) B → PKA: ID
B
|| ID
A
(5) PKA → B: E(k
RPKA
, ID
A
|| k
UA
)
(6) B → A: E(k
UA
, N
1
)
36
- Kiểm tra tính an toàn
của giao thức này?
- Có thể tấn công vào
giao thức này như thế
nào?


![is-lec-b04 trang 36](../assets/is-lec-b04/p0036.webp)


## Trang 37 — Giao thức 4.1
<a id="p37"></a>

Giao thức 4.1
37


![is-lec-b04 trang 37](../assets/is-lec-b04/p0037.webp)


## Trang 38 — Giao thức 4.2
<a id="p38"></a>

Giao thức 4.2
(1) A → PKA: ID
A
|| ID
B
|| T
1
(2) PKA → A: E(k
RPKA
, ID
B
|| k
UB
|| T
1
)
(3) A → B: E(k
UB
, N
1
)
(4) B → PKA: ID
B
|| ID
A
|| T
2
(5) PKA → B: E(k
RPKA
, ID
A
|| k
UA
|| T
2
)
(6) B → A: E(k
UA
, N
1
)
T
1
, T
2
: nhãn thời gian chống tấn công phát lại
- Giao thức này có hạn chế gì?
38


![is-lec-b04 trang 38](../assets/is-lec-b04/p0038.webp)


## Trang 39 — Giao thức 4.2
<a id="p39"></a>

Giao thức 4.2
39


![is-lec-b04 trang 39](../assets/is-lec-b04/p0039.webp)


## Trang 40 — Giao thức 4.3
<a id="p40"></a>

Giao thức 4.3
- Bên thứ 3 được tin cậy – CA(Certificate
Authority)
- Có cặp khóa (k
UCA
, k
RCA
)
- Phát hành chứng thư số cho khóa công khai của các bên có dạng
Cert = E(k
RCA
, ID || k
U
|| Time)
ID: định danh của thực thể
k
U
: khóa công khai của thực thể đã được đăng ký tại CA
Time: Thời hạn sử dụng khóa công khai. Thông thường có thời điểm bắt đầu có hiệu lực và thời điểm hết hiệu lực.
40


![is-lec-b04 trang 40](../assets/is-lec-b04/p0040.webp)


## Trang 41 — Giao thức 4.3 (tiếp)
<a id="p41"></a>

Giao thức 4.3 (tiếp)
(1) A → CA: ID
A
|| k
UA
|| Time
A
(2) CA → A: Cert
A
= E(k
RCA
, ID
A
|| k
UA
|| Time
A
)
(3) B → CA: ID
B
|| k
UB
|| Time
B
(4) CA → B: Cert
B
= E(k
RCA
, ID
B
|| k
UB
|| Time
B
)
(5) A → B: Cert
A
(6) B → A: Cert
B
- Làm thế nào để A và B có thể yên tâm sử dụng khóa công khai của nhau?
- Hãy cải tiến lại các giao thức trong các khâu cần đến xác thực thông điệp (sử dụng MAC hoặc hàm băm)
- Đọc thêm về PKI và chứng thư số theo chuẩn X.509
41


![is-lec-b04 trang 41](../assets/is-lec-b04/p0041.webp)


## Trang 42 — Giao thức 4.3 (tiếp)
<a id="p42"></a>

Giao thức 4.3 (tiếp)
42


![is-lec-b04 trang 42](../assets/is-lec-b04/p0042.webp)


## Trang 43 — Hạ tầng khóa công khai PKI
<a id="p43"></a>

Hạ tầng khóa công khai PKI
- Public Key Infrastructure
- Hệ thống bao gồm phần cứng, phần mềm, chính sách, thủ tục cần thiết để tạo, quản lý và lưu trữ, phân phối và thu hồi các chứng thư số
- Chứng thư số(còn gọi là chứng chỉ số): văn bản điện tử chứng thực khóa công khai
- Các thành phần:
- RA(Registration Authority): Chứng thực thông tin đăng ký
- CA(Certification Authority): Phát hành và quản lý chứng thư số
- CR(Certificate Reposiroty): Lưu trữ, chứng thực chứng thư số
- EE(End-Entity): đối tượng sử dụng chứng thư số
43


![is-lec-b04 trang 43](../assets/is-lec-b04/p0043.webp)


## Trang 44 — Các thành phần của PKI
<a id="p44"></a>

Các thành phần của PKI
44


![is-lec-b04 trang 44](../assets/is-lec-b04/p0044.webp)


## Trang 45 — Chứng thư số X.509
<a id="p45"></a>

Chứng thư số X.509
45


![is-lec-b04 trang 45](../assets/is-lec-b04/p0045.webp)


## Trang 46 — Chứng thư số X.509
<a id="p46"></a>

Chứng thư số X.509
46
- Version: phiên bản của chứng thư số
- Số serial của chứng thư số (tối đa 20 byte)
- Algorithm: Thuật toán chữ ký số được CA sử dụng để ký
- Issuer: Thông tin cơ quan cấp chứng thư số
- C: Quốc gia
- CN: Tên giao dịch của CA
- DN: Tên định danh
- O: Tên tổ chức phát hành
- ST: Tên đơn vị hành chính trực thuộc trung ương
- Validity: Thời gian hiệu lực của chứng thư số
- Not Before: Ngày bắt đầu có hiệu lực
- Not after: Ngày hết hiệu lực


![is-lec-b04 trang 46](../assets/is-lec-b04/p0046.webp)


## Trang 47 — Chứng thư số X.509(tiếp)
<a id="p47"></a>

Chứng thư số X.509(tiếp)
- Subject: Thông tin người được cấp chứng thư
- Các trường con tương tự thông tin tổ chức phát hành
- Subject’s Public Key Information: Thông tin khóa công khai
- Algorithm: Thuật toán tạo khóa
- Public Key: Giá trị khóa
- Signature: chữ ký số của cơ quan cấp chứng thư số
- Issuer UID: định danh của cơ quan cấp chứng thư số
- Subject UID: định danh của người được cấp chứng thư
- Extensions: Các trường mở rộng khác
47


![is-lec-b04 trang 47](../assets/is-lec-b04/p0047.webp)


## Trang 48 — Xác thực chứng thư số
<a id="p48"></a>

Xác thực chứng thư số
Chứng thư số cần được kiểm tra tính tin cậy:
- Kiểm tra tên thực thể sử dụng có khớp với tên đăng ký trong chứng thư số
- Kiểm tra hạn sử dụng của chứng thư số
- Kiểm tra tính tin cậy của CA phát hành chứng thư số
- Kiểm tra trạng thái thu hồi chứng thư số
- Kiểm tra chữ ký trên chứng thư số để đảm bảo chứng thư không bị sửa đổi, làm giả
48


![is-lec-b04 trang 48](../assets/is-lec-b04/p0048.webp)


## Trang 49 — Thu hồi chứng thư số
<a id="p49"></a>

Thu hồi chứng thư số
- Thực hiện khi khóa của người dùng mất an toàn
49
Yêu cầu thu hồi
chứng thư số
ID=1234
Công bố:
Chứng thư số ID = 1234
Tình trạng: Đã thu hồi
Thông tin công
bố được ký bởi
CA
Kiểm tra thông tin tình
trạng chứng thư số: 2
phương pháp
- CRLs
- OCSP
Alice
Bob
PKI


![is-lec-b04 trang 49](../assets/is-lec-b04/p0049.webp)


## Trang 50 — CRLs
<a id="p50"></a>

CRLs
- PKI công bố danh sách chứng thư số bị thu hồi. Danh sách này được ký bởi CA
50
PKI Chứng thư số ID = 1234
Tình trạng: Đã thu hồi
Bob
Download CRLs
Hạn chế:
- Kích thước CRLs lớn
- Không cập nhập liên tục


![is-lec-b04 trang 50](../assets/is-lec-b04/p0050.webp)


## Trang 51 — OCSP
<a id="p51"></a>

OCSP
- Dịch vụ kiểm tra trạng thái chứng thư số trực tuyến(Online Certificate Status Protocol)
51
PKI
Bob
Hãy cho biết tình trạng của chứng thư số ID = 1234
Chứng thư số ID = 1234 đã bị thu hồi
Hãy cho biết tình trạng của chứng thư số ID = 5678
Chứng thư số ID = 5678 còn giá trị
Thông điệp trả lời từ PKI được ký bởi CA


![is-lec-b04 trang 51](../assets/is-lec-b04/p0051.webp)


## Trang 52 — Kiến trúc PKI
<a id="p52"></a>

Kiến trúc PKI
- Kiến trúc PKI rất đa dạng, tương ứng theo mô hình hoạt động của mỗi tổ chức
- Các kiến trúc PKI sau được phân loại dựa trên số lượng CA, tổ chức và mối quan hệ giữa chúng:
- Kiến trúc đơn CA (Single CA)
- Kiến trúc PKI xí nghiệp (Enterprise PKI)
- Kiến trúc PKI lai (Hybrid PKI)
52


![is-lec-b04 trang 52](../assets/is-lec-b04/p0052.webp)


## Trang 53 — Kiến trúc đơn CA
<a id="p53"></a>

Kiến trúc đơn CA
- Chỉ sử dụng 1 CA trong hệ thống PKI
- Đơn giản, phù hợp với hệ thống nhỏ
- Không có khả năng mở rộng
- Mô hình danh sách tin cậy: 2 thực thể sử dụng chứng thư số được phát hành bởi 2 CA khác nhau
- Mỗi CA có danh sách các CA mà nó tin cậy
- Mỗi CA phải nằm trong danh sách tin cậy của CA còn lại
- Hạn chế: Luôn đòi hỏi phải đồng bộ. Ví dụ:
1 CA ngừng hoạt động
53


![is-lec-b04 trang 53](../assets/is-lec-b04/p0053.webp)


## Trang 54 — Kiến trúc PKI phân cấp
<a id="p54"></a>

Kiến trúc PKI phân cấp
- Mỗi CA chứng thực cho tất cả các CA cấp dưới của nó
- Dễ dàng mở rộng
- Yêu cầu: Root CA cần được giữ an toàn tuyệt đối(thông thường Root CA luôn nằm ở phân vùng mạng offline)
54


![is-lec-b04 trang 54](../assets/is-lec-b04/p0054.webp)


## Trang 55 — Chứng thư số trong kiến trúc PKI phân cấp
<a id="p55"></a>

Chứng thư số trong kiến trúc PKI phân cấp
55


![is-lec-b04 trang 55](../assets/is-lec-b04/p0055.webp)


## Trang 56 — Chuỗi xác thực
<a id="p56"></a>

Chuỗi xác thực
- Một chứng thư được phát hành bởi hệ thống PKI phân cấp cần được chứng thực theo một chuỗi hướng từ nút gốc tới nút lá trong cây phân cấp
- Ví dụ: Một chứng thư trong kiến trúc phân cấp
56
Certificate
“I’m because says so”
Certificate
“I’m because says so”
“I’m because I say so!”
Certificate


![is-lec-b04 trang 56](../assets/is-lec-b04/p0056.webp)


## Trang 57 — Chuỗi xác thực
<a id="p57"></a>

Chuỗi xác thực
57
Certificate
“I’m because says so”
Certificate
“I’m because says so”
“I’m because I say so!”
Certificate
- 
- 
- Chuỗi xác thực từ chối chứng thư số nếu có bất kỳ bước nào cho kết quả xác thực thất bại


![is-lec-b04 trang 57](../assets/is-lec-b04/p0057.webp)


## Trang 58 — Kết luận
<a id="p58"></a>

Kết luận
- Hệ thống có nguy cơ mất an toàn ngay cả khi chúng ta sử dụng hệ mật mã tốt nếu không có một giao thức quản lý và phân phối khóa an toàn
- Hãy sử dụng các giao thức tiêu chuẩn: IPSec, TLS,
IEEE802.11x, Keberos,…
- Mật mã phải gắn liền với xác thực
- Thực tế các giao thức phân phối khóa đã trình bày đều xác thực dựa trên các sơ đồ mã hóa của hệ mật mã. Chúng ta biết rằng, giải pháp này chưa thực sự an toàn (hãy xem lại những phân tích trong bài §3. Xác thực thông điệp).
- Bài tập: Hãy sử dụng MAC, hàm băm, chữ ký điện tử để tăng cường an toàn cho các sơ đồ trên.
58


![is-lec-b04 trang 58](../assets/is-lec-b04/p0058.webp)


## Trang 59 — Một số lưu ý
<a id="p59"></a>

Một số lưu ý
- Đảm bảo tính bí mật:
- Khóa bí mật
- Khóa cá nhân
- Các giá trị chia sẻ bí mật khác
- Đảm bảo tính toàn vẹn, xác thực:
- Khóa bí mật
- Khóa công khai
- Thông tin sinh khóa
- Kiểm tra tính hợp lệ của các tham số nhóm
- Kiểm tra tính hợp lệ của khóa công khai
- Kiểm tra quyền sở hữu khóa cá nhân
59


![is-lec-b04 trang 59](../assets/is-lec-b04/p0059.webp)


## Trang 60 — Một số lưu ý
<a id="p60"></a>

Một số lưu ý
- Không kết thúc ngay giao thức khi có 1 lỗi xảy ra
- Làm chậm thông báo lỗi
- Chỉ sử dụng các giao thức tiêu chuẩn
- Thông báo lỗi không nêu cụ thể nguyên nhân lỗi
- Không sử dụng khóa giống nhau cho cả 2 chiều truyền tin
- Không sử dụng khóa giống nhau cho 2 mục đích mã mật và xác thực
- Cần chống lại tấn công vào quá trình thỏa thuận của giao thức
60


![is-lec-b04 trang 60](../assets/is-lec-b04/p0060.webp)


## Trang 61 — MS Point-to-Point Encryption
<a id="p61"></a>

MS Point-to-Point Encryption
- Sử dụng mật mã RC4
- Hoạt động của giao thức
61
Client Server
(1) Thuật toán mã hóa
(40 bit, 56 bit, 128 bit)
(2) Thuật toán mã hóa
(40 bit, 56 bit, 128 bit)
Thỏa thuận thuật
toán mã hóa
(3)Nonce
K = hash(password ||
Nonce)
K = hash(password ||
Nonce)
RC4(K, Data)


![is-lec-b04 trang 61](../assets/is-lec-b04/p0061.webp)
