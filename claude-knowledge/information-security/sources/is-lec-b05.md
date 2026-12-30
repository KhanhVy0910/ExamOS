# Bai05.Xac_thuc_danh_tinh.pdf

- doc_id: `is-lec-b05`
- nguồn: `information-security/lectures/Bai05.Xac_thuc_danh_tinh.pdf`
- loại: slides
- số trang: 36
- origin: extracted (tự động, nguyên văn)


## Trang 1 — Xác thực danh tính
<a id="p1"></a>

Bài 5.
Xác thực danh tính
1
Nội dung
- Khái niệm chung
- Xác thực dựa trên mật khẩu
- Các giao thức xác thực dựa trên mật khẩu
- Giao thức zero-knowledge
- Giới thiệu một số phương pháp xác thực khác
2
1
2


![is-lec-b05 trang 1](../assets/is-lec-b05/p0001.webp)


## Trang 2 — Xác thực danh tính là gì?
<a id="p2"></a>

Xác thực danh tính là gì?
- Danh tính (Identifier) ~ Định danh
- Xác thực danh tính: Ai đang truy cập/trao đổi dữ liệu?
→ Khi có truy cập/trao đổi dữ liệu, hệ thống cần xác minh được liên kết giữa chủ thể ở thế giới thực với danh tính truy cập
- Một phương pháp xác thực:
- Cái chủ thể biết (What the entity knows)
- Cái chủ thể có (What the entity has)
- Chủ thể là gì (What the entity is)
- Vị trí của chủ thể (Where the entity is)…
- Xác thực đa yếu tố: sử dụng nhiều hơn 1 yếu tố xác thực
3
1. Xác thực bằng mật khẩu
4
3
4


![is-lec-b05 trang 2](../assets/is-lec-b05/p0002.webp)


## Trang 3 — Xác thực bằng mật khẩu
<a id="p3"></a>

Xác thực bằng mật khẩu
- Mật khẩu: một chuỗi ký tự hoặc một nhóm từ được sử dụng để xác thực danh tính của thực thể nào đó
- Thực thể(Entity) cần xác thực (người dùng, thiết bị, ứng dụng...)
- Người thẩm tra(Verifier): kiểm tra tính hợp lệ của mật khẩu
- Các lỗ hổng làm giảm sự tin cậy:
- Lưu trữ mật khẩu trong CSDL không an toàn
- Truyền mật khẩu trên kênh không an toàn
- Người dùng không cẩn trọng
5
Người dùng có thể bị đánh cắp tài khoản như thế nào?
- Con người không thể nhớ được nhiều mật khẩu được cho là “mạnh”
6
5
6


![is-lec-b05 trang 3](../assets/is-lec-b05/p0003.webp)


## Trang 4 — • Vì vậy, người dùng thường dùng lại mật khẩu cho các tài khoản khác nhau • Khi mật khẩu của 1 tài khoản nào đó bịlộ? • Thực tế: Hacker đã thửtấn công đánh cắp 
<a id="p4"></a>

Người dùng có thể bị đánh cắp tài khoản như thế nào?
- Vì vậy, người dùng thường dùng lại mật khẩu cho các tài khoản khác nhau
- Với hy vọng sẽ không xảy ra điều gì tồi tệ
- Khi mật khẩu của 1 tài khoản nào đó bị lộ?
- Kẻ tấn công có mật khẩu của người dùng
- Và đăng nhập vào các tài khoản khác
- Thực tế: Hacker đã thử tấn công đánh cắp các tài khoản vận hành mạng lưới điện của Mỹ theo hướng tiếp cận này
- Gửi email giả mạo chia sẻ tài liệu Dropbox
- Tấn công vào website có yêu cầu xác thực người dùng
7
Không đổ lỗi cho người dùng
- Thông thường, chúng ta thường đổ lỗi cho người dùng khi họ sơ ý bị kẻ tấn công khai thác
- Chúng ta cần xây dựng hệ thống có khả năng hỗ trợ người dùng không hành động sai
- Ví dụ: thư giả mạo (phising email)
8
7
8


![is-lec-b05 trang 4](../assets/is-lec-b05/p0004.webp)


## Trang 5 — Giải pháp cho người dùng
<a id="p5"></a>

Giải pháp cho người dùng
- Phần mềm quản lý mật khẩu
- Ví dụ: StickyPassword Free, RoboForm,…
- Có thể tạo ra các mật khẩu “mạnh” và quản lý tài khoản sử dụng mật khẩu này
- Người dùng chỉ cần nhớ 1 mật khẩu (Master Password) để mở
“kho mật khẩu”
- Thẻ xác thực 2 yếu tố U2F Security Keys
- Người dùng cần kết nối thẻ này với máy tính khi đăng nhập
- Có khả năng giảm thiểu nguy cơ bị tấn công phishing
- Kích hoạt tùy chọn xác thực hai yếu tố (2FA) trên các hệ thống dịch vụ
9
Tấn công vào hệ xác thực bằng mật khẩu
- Tấn công thụ động: nghe lén, quan sát quá trình nhập mật khẩu
- Nhìn trộm
- Sử dụng chương trình key logging
- Tấn công kênh bên
- Chặn bắt gói tin
- Tấn công chủ động:
- Đoán và thử
- Giả mạo chương trình cung cấp dịch vụ (server)
- Giả mạo chương trình khách (client)
- Tấn công man-in-the-middle
- Tấn công vào máy chủ vật lý cung cấp dịch vụ
10
9
10


![is-lec-b05 trang 5](../assets/is-lec-b05/p0005.webp)


## Trang 6 — Tấn công đoán và thử
<a id="p6"></a>

Tấn công đoán và thử
- Cách thức: dò thử lần lượt các mật khẩu, quan sát kết quả xác thực hệ thống trả lại
- Đặc điểm:
- Tương tác trực tiếp với hệ xác thực
- Có thể thử trên 1 hoặc đồng thời nhiều tài khoản
*(công thức chép lại từ ảnh trang)*
- Xác suất tấn công thành công: $P\ge(T\times G)/N$
- G: Tốc độ kẻ tấn công dò thử
- T: Thời gian kẻ tấn công dò thử
- N: Số mật khẩu hệ thống có thể tạo ra
- Giảm thiểu:
- Tăng độ dài của mật khẩu
- Quy định số lần thử xác thực tối đa trong một khoảng thời gian
11
Tấn công lợi dụng lỗ hổng lưu trữ
- Lưu mật khẩu dưới dạng rõ:
- Nguy cơ mất an toàn cao nhất
- Lưu mật khẩu dưới dạng bản mã:
- An toàn khi sử dụng hệ mật mã tốt, bảo vệ khóa giải mã an toàn
- Hạn chế: cần thao tác giải mã bất cứ khi nào cần xác thực
- Lưu mật khẩu dưới dạng mã băm:
- Chi phí thấp hơn
- Hạn chế: nguy cơ bị tấn công dò đoán dựa trên từ điển.
Có thể hạn chế bằng cách đưa thêm “salt” vào mật khẩu trước khi băm
12
11
12


![is-lec-b05 trang 6](../assets/is-lec-b05/p0006.webp)


## Trang 7 — Lưu bản mã
<a id="p7"></a>

Lưu bản mã
13
Tạo tài khoản
Mã hóa
kS
: được lưu trữ an toàn
Encrypted
password
Username
password
Giải mã
kS
So sánh
Hệ thống
User
password
Xác thực
User
Lưu mã băm mật khẩu
14
Tạo tài khoản
Băm
Hashed
password
Username
So sánh
Băm
Hệ thống
password
User
password
Xác thực
User
13
14


![is-lec-b05 trang 7](../assets/is-lec-b05/p0007.webp)


## Trang 8 — Tấn công từ điển/Tấn công cầu vồng
<a id="p8"></a>

Tấn công từ điển/Tấn công cầu vồng
- Dictionary attack/Rainbow attack
- Giảm thiểu nguy cơ: Hash(Password, Salt)
- Yêu cầu sử dụng salt là gì?
15
Hash(password)
password
H1
Abcdef
H2
123456
H3
Password
..
Guesme
..
Iloveyou
..
Qwerty
Băm mật khẩu với “salt”
- Lưu trữ [salt,Hash(password || salt)
- Ví dụ: Hệ điều hành Linux
- Lưu trữ trong CSDL
16
bkcs:$1$J54g/weK$aAVR2Nd6opPl9kcUuTTgk.:17422:0:99999:7:::
username salt hash
algorithm
1: MD5-based
2: Blowfish
5: SHA-256
6: SHA-512
Lần cuối thay đổi(tính từ ngày 1/1/1970)
Số ngày tối thiểu trước khi đổi
Số ngày tối đa trước khi đổi
Số ngày trước khi hết hạn sẽ cảnh báo
Ngày hết hạn (tính từ 1/1/1970)
hash
salt
username
5myyo4W7zppTOEdVUeP8/E6Km…
iU9KjTeD
levn
Y.xOpTBqJbWpc3f0uri.g8ErCu4wIiUGq
r.PhJ0HG
tungbt
15
16


![is-lec-b05 trang 8](../assets/is-lec-b05/p0008.webp)


## Trang 9 — Băm cùng salt
<a id="p9"></a>

Băm cùng salt
17
Tạo tài khoản
Băm
Hashed
password
Salt
Username
So sánh
Băm
Hệ thống
password
User
password
Xác thực
User
Tấn công từ điển
18
Hash(password)
password
H1
Abcdef
H2
123456
H3
Password
..
Guesme
..
Iloveyou
..
Qwerty
Không dùng salt Có dùng salt
Hash(salt +
password)
salt
password
X1
Abcdef
X2
123456
X3
Password
X4
Guesme
X5
Iloveyou
X6
Qwerty
- Phải băm lại
- Mỗi lần băm chỉ xác định
được mật khẩu của tối đa 1
tài khoản
Sử dụng bảng băm có sẵn
17
18


![is-lec-b05 trang 9](../assets/is-lec-b05/p0009.webp)


## Trang 10 — Băm mật khẩu với “salt” – Nâng cao an toàn
<a id="p10"></a>

Băm mật khẩu với “salt” – Nâng cao an toàn
- Kẻ tấn công có thể tạo ra từ điển mới với các giá trị “salt”
- Băm nhiều lần: hash(hash(…..hash(password || salt)))))
- Mục đích: làm chậm thời gian tính toán giá trị xác thực
→ làm chậm thời gian tấn công dò tìm…
- …nhưng kẻ tấn công có thể kiên nhẫn hơn nữa tạo ra từ điển mới
- Băm mật khẩu với một giá trị “pepper” bí mật
- Mục đích: ngăn chặn kẻ tấn công tạo ra từ điển mới
- Sử dụng một trong thuật toán bcrypt, scrypt,
PBKDF2 thay cho các hàm băm thông thường
19
Băm cùng salt + pepper
20
Tạo tài khoản
Băm
Hashed
password
Salt
Username
So sánh
Băm
Hệ thống
pepper: được lưu trữ bí mật
pepper: được lưu trữ bí mật
password
User
password
Xác thực
User
19
20


![is-lec-b05 trang 10](../assets/is-lec-b05/p0010.webp)


## Trang 11 — Khôi phục mật khẩu
<a id="p11"></a>

Khôi phục mật khẩu
- Làm thế nào để người dùng có thể khôi phục mật khẩu khi họ quên?
- Gửi trực tiếp qua email
- Reset qua email
- Câu hỏi bí mật
- Sử dụng tin nhắn SMS
- ...
- Cơ chế khôi phục không được dễ dàng hơn cơ chế xác thực để kẻ tấn công vượt qua
21
Sử dụng câu hỏi bí mật còn an toàn?
- Năm 2008, ứng viên Phó Tổng thống Hoa Kỳ
Sarah Palin bị đánh cắp tài khoản Yahoo Mail
- Năm 2012, ứng viên Tổng thống Mitt Romney bị đánh cắp tài khoản Hotmail
22
21
22


![is-lec-b05 trang 11](../assets/is-lec-b05/p0011.webp)


## Trang 12 — Một số chính sách sử dụng mật khẩu
<a id="p12"></a>

Một số chính sách sử dụng mật khẩu
- Mục đích: tăng cường an toàn cho hệ xác thực dựa trên mật khẩu
- Quy định độ dài tối thiểu
- Quy định các ký tự bắt buộc phải sử dụng
- Thay đổi mật khẩu định kỳ
- Hạn chế sử dụng lại mật khẩu cũ trong một khoảng thời gian nhất định
- Hạn chế số lần thử xác thực
- Tăng thời gian chờ thử xác thực lại
- Yêu cầu đổi mật khẩu sau lần đăng nhập đầu tiên
- Tuy nhiên, luôn phải cân nhắc sự trả giá cho tính tiện lợi
23
2. Một số giao thức xác thực
24
23
24


![is-lec-b05 trang 12](../assets/is-lec-b05/p0012.webp)


## Trang 13 — Giao thức PAP
<a id="p13"></a>

Giao thức PAP
- Password Authentication Protcol
- Được sử dụng trong giao thức mạng PPP trước đây
- Nội dung:
(1)U → S: ID || Password
(2)Server kiểm tra trong CSDL
S → U: ACK/NAK
- Không an toàn
25
Giao thức CHAP
- Challenge Handshake Authentication Protocol
(1) U → S: Request
(2) S → U: Challenge
(3) U → S: ID || Hash(ID || Hash(Password) ||
Challenge)
(4) Server kiểm tra
S → U: ACK / NAK
- Challenge: chuỗi ký tự ngẫu nhiên
- Hash: MD5
26
25
26


![is-lec-b05 trang 13](../assets/is-lec-b05/p0013.webp)


## Trang 14 — Xác thực 1 chiều dựa trên hệ mật mã KCK
<a id="p14"></a>

Xác thực 1 chiều dựa trên hệ mật mã KCK
(1)A → B: Request
(2)B → A: TokenID || NB
(3)A → B: TokenID || CertA
|| TokenAB
TokenID: chứa thông tin của phiên
TokenAB = NA
|| NB
|| E(KRA
, NA
|| NB
)
27
ISO/IEC 9798-3 / FIPS-196
Chữ ký số
Giao thức EAP
- Extensible Authentication Protocol
- Có khoảng 40 biến thể kết hợp thêm nhiều cơ chế khác nhau:
- EAP-MD5: tương tự CHAP
- EAP-TLS, EAP-TTLS, PEAP: kết hợp TLS
- EAP-POTP: kết hợp One-Time-Password
- EAP-PSK: kết hợp pre-shared key
...
28
27
28


![is-lec-b05 trang 14](../assets/is-lec-b05/p0014.webp)


## Trang 15 — Xác thực 2 chiều sử dụng hệ mật mã KĐX
<a id="p15"></a>

Xác thực 2 chiều sử dụng hệ mật mã KĐX
- Giả sử A và B đã chia sẻ khóa KS
(1) A → B: IDA
(2) B → A: NB
(3) A → B: f(KS
, NB
) || NA
(4) B → A: f(KS
, NA
)
Hàm f: có thể là các hàm mã hóa KĐX, hàm băm
KS
: khóa hoặc mật khẩu
29
Bài tập
- Xem xét tính an toàn của giao thức xác thực sau:
(1) A → B: IDA
|| NA
(2) B → A: f(KS
, NA
) || NB
(3) A → B: f(KS
, NB
)
- Nhận xét: người bắt đầu giao dịch phải là người chứng minh trước
30
29
30


![is-lec-b05 trang 15](../assets/is-lec-b05/p0015.webp)


## Trang 16 — Xác thực 2 chiều sử dụng hệ mật mã KCK
<a id="p16"></a>

Xác thực 2 chiều sử dụng hệ mật mã KCK
(1)A → B: Request
(2)B → A: TokenID || NB
(3)A → B: TokenID || CertA
|| TokenAB
(4)B → A: TokenID || CertB
|| TokenBA
TokenAB = NA
|| NB
|| E(KRA
, NA
|| NB
)
TokenBA = NA
|| NB
|| E(KRB
, NA
|| NB
)
31
ISO/IEC 9798-3 / FIPS-196
Giao thức dạng zero-knowledge (ZKP)
- Peggy có bí quyết để phân
biệt được các loại rượi
vang khác nhau
- Victor muốn bỏ tiền để
mua lại bí quyết
- Làm thế nào để Peggy
chứng minh với Victor mà
không làm lộ bí quyết?
32
31
32


![is-lec-b05 trang 16](../assets/is-lec-b05/p0016.webp)


## Trang 17 — Giao thức ZKP (Đọc thêm)
<a id="p17"></a>

Giao thức ZKP (Đọc thêm)
- Là các giao thức cho phép một bên chứng minh được thông tin của mình mà không làm lộ nội dung thông tin đó cho các bên còn lại (bên thứ 2 hoặc kẻ tấn công)
- Các bên tham gia giao thức:
- Peggy-Người chứng minh: Peggy nắm được một số thông tin nào đó và muốn chứng minh cho Victor nhưng không muốn để lộ thông tin này
- Victor-Người thẩm tra: Được quyền hỏi một số câu hỏi đến khi chắc chắn Peggy nắm thông tin. Victor không thể đoán thông tin từ câu trả lời của Peggy, hoặc do cố tình lừa Peggy tiết lộ thông tin
- Eve-Kẻ nghe lén: Giao thức cần chống lại việc Eve nghe lén thông tin
- Mallory: có nhiều quyền hơn Eve, có thể nghe lén, sửa đổi bản tin hoặc phát lại bản tin
33
Một ví dụ - Giao thức Feige–Fiat–Shamir
- Khởi tạo: Peggy chọn p, q là 2 số nguyên tố:
*(công thức chép lại từ ảnh trang)*
- Tính $n=p\times q$; chọn $s$ sao cho UCLN(s, n) = 1, $v$ sao cho $v=s^2\bmod n$
(1) P → V: $x=r^2\bmod n$, r: số ngẫu nhiên
(2) V chọn ngẫu nhiên $b\in\{0,1\}$, V → P: b
(3) P → V: $y=r\times s^b\bmod n$
(4) V kiểm tra phương trình đồng dư $y^2\equiv x\times v^b\ (\bmod\ n)$, hoặc viết dưới dạng khác $y^2\bmod n=x\times v^b\bmod n$
- Công bố (n,v). Peggy cần chứng minh cho Victor biết mình nắm giữ giá trị s
- Giao thức:
V → P: b
34
33
34


![is-lec-b05 trang 17](../assets/is-lec-b05/p0017.webp)


## Trang 18 — Giả mạo
<a id="p18"></a>

Giả mạo
- Mallory có thể giả mạo bằng 2 cách:
(1)Bắt các cặp giá trị (x, y) và phát lại
(2)Phán đoán giá trị của bit b mà Victor thử thách:
*(công thức chép lại từ ảnh trang)*
- Đoán b = 0, Mallory gửi $x=r^2\bmod n$ và $y=r\bmod n$
- Đoán b = 1, Mallory chọn y trước và tính x sao cho $y^2\equiv x\times v\ (\bmod\ n)$
- Đoán b = 1, Mallory chọn y trước và tính x sao cho
- Xác suất thành công của Mallory là bao nhiêu?
- Làm thế nào để giảm xác suất thành công của
Mallory trong 1 vòng kiểm tra?
35
Nhận xét
- Vì Peggy nắm được giá trị của s nên có thể qua được vô số vòng kiểm tra (Tính đầy đủ -
Completeness)
- Nếu Mallory không biết s, thì xác suất giả mạo thành công lớn nhất là 2^(−n) với n là số vòng kiểm tra
(Tính vững chãi- Soundness)
- Mallory không thể sử dụng lại bộ số (x,y) để lừa
Victor
- Victor không biết gì về s vì bài toán tính căn bậc 2 rời rạc là khó
- Tương tự, Eve nghe trộm được mọi bộ số (x,y,b) cũng không thể đoán được s
36
35
36


![is-lec-b05 trang 18](../assets/is-lec-b05/p0018.webp)


## Trang 19 — Các nguy cơ
<a id="p19"></a>

Các nguy cơ
- Peggy không thay đổi r sau mỗi vòng kiểm tra
- Chess Grandmaster Problem
- Mafia Problem
- Terrorist Problem
37
Giao thức ZKP dựa trên hệ mật mã RSA (Một ví dụ khác)
- Peggy có khóa công khai KU
= (e,n) cần chứng minh anh
ta có bí mật m
- Khởi tạo: Peggy tính c = m^e mod n
- Giao thức:
*(công thức chép lại từ ảnh trang)*
(1) P → V: $x=r^e\bmod n$, r: số ngẫu nhiên
(2) V chọn ngẫu nhiên $b\in\{0,1\}$, V → P: b
(3) P → V: $y=r\times m^b\bmod n$
(4) V kiểm tra phương trình đồng dư $y^e\equiv x\times c^b\ (\bmod\ n)$
V → P: b
Tự kiểm tra tính đầy đủ và bền vững của giao thức.
Hãy đọc thêm lý thuyết tổng quan về ZKP trong tài liệu.
38
37
38


![is-lec-b05 trang 19](../assets/is-lec-b05/p0019.webp)


## Trang 20 — 3. One Time Password (OTP)
<a id="p20"></a>

3. One Time Password (OTP)
39
Xác thực đa yếu tố
- Phương pháp xác thực sử dụng mật khẩu không đủ an toàn
- Sử dụng mật khẩu một cách an toàn:
- Đủ dài và khó đoán
- Không dùng chung cho nhiều tài khoản
- Thay đổi thường xuyên
- … → hầu hết người dùng không thực hiện được
- Kẻ tấn công có khả năng đánh cắp CSDL và thực hiện tấn công từ điển
- Xác thực đa yếu tố (MFA – Multi Factor Authentication)
- Cái người dùng biết: mật khẩu
- Yếu tố còn lại: tài sản, mẫu sinh trắc
→ kẻ tấn công chỉ biết mật khẩu là không đủ để vượt qua xác thực
40
39
40


![is-lec-b05 trang 20](../assets/is-lec-b05/p0020.webp)


## Trang 21 — One Time Password
<a id="p21"></a>

One Time Password
- Mật khẩu chỉ dùng để xác thực cho 1 phiên hoặc 1 giao dịch
- Phân loại:
- S/Key OTP
- Hash-based OTP (HOTP)
- Time-based OTP (TOTP)
- Cách thức phân phối:
- SMS
- Ứng dụng
- Email
- Token
41
Event-based OTP
S/Key OTP(RFC 1760)
- Sử dụng trong một số hệ điều hành
Unix
- Pha sinh mật khẩu:
(1) Server chọn một giá trị bí mật W
(2) Áp dụng hàm băm (hoặc HMAC) n
lần lên W
(3) Lưu Hn
trong CSDL
(4) Cung cấp cho client Hn
, Hn-1
,…, H1
(5) Client hủy giá trị Hn
42
41
42


![is-lec-b05 trang 21](../assets/is-lec-b05/p0021.webp)


## Trang 22 — S/Key OTP(tiếp)
<a id="p22"></a>

S/Key OTP(tiếp)
- Xác thực lần đầu
(1)Client gửi Hn-1
(2)Server so sánh Hash(Hn-1
) với Hn
trong CSDL
(3)Nếu bước 3 xác thực đúng, thay Hn
bằng Hn-1
. Gửi
thông báo xác thực thành công
(4)Client xóa Hn-1
nếu đăng nhập thành công
- Xác thực các phiên kế tiếp: tương tự
43
HOTP (RFC 4226)
- Bộ đếm: C (8 byte)
- Giá trị bí mật: K đã chia sẻ trước với client
- Hàm HOTP(K, C)
(1)Tính HS = HMAC-SHA-1(K,C)
(2)Trích xuất 4 bytes từ HS bằng hàm Dynamic
Truncation
Sbits = DT(HS)
(3) Chuyển Sbits sang dạng thập phân. Lấy giá trị
HOTP với số chữ số k tùy ý.
Snum = StToNum(Sbits)
D = Snum mod 10^k
44
43
44


![is-lec-b05 trang 22](../assets/is-lec-b05/p0022.webp)


## Trang 23 — Hàm DT
<a id="p23"></a>

Hàm DT
- Đầu vào: Chuỗi 20 byte S
- Xử lý:
- Lấy OffsetBits = 4 bit thấp của S[19]
- Biến đổi sang dạng thập phân Offset =
StToNum(OffsetBits)
- Trích xuất 4 byte trong chuỗi S bắt đầu từ vị trí Offset được chuỗi P
- Đầu ra: Xóa bit đầu tiên của P
45
Sử dụng HOTP trong giao thức xác thực
- Yêu cầu: Chia sẻ khóa K và C một cách an toàn
- Client: C ← C + 1. Tính HOTP(K, C) và người dùng gửi cho server
- Server:
- Server: C ← C + 1. Tính HOTP(K, C) và kiểm tra
- Nếu OTP nhận được là hợp lệ thông báo xác thực thành công
- Nếu OTP nhận được không hợp lệ, thực hiện đồng bộ lại với tham số đồng bộ s. Yêu cầu xác thực lại.
- Sau T lần xác thực lại không hợp lệ, khóa tài khoản
46
45
46


![is-lec-b05 trang 23](../assets/is-lec-b05/p0023.webp)


## Trang 24 — Đồng bộ trong HOTP
<a id="p24"></a>

Đồng bộ trong HOTP
- Khi sử dụng HOTP trên thiết bị OTP Hardware
Token, mã OTP được sinh ra theo yêu cầu người dùng
- Tính trạng mất đồng bộ: người dùng yêu cầu mã
OTP nhưng không xác thực → giá trị bộ đếm của
Token và Server khác nhau
- Đồng bộ hóa:
- Server tính toán HOTP cho s lần kế tiếp
- Yêu cầu người dùng gửi một chuỗi (2-3, hoặc hơn) các giá trị HOTP sinh được từ Token
- So sánh chuỗi HOTP của người dùng với chuỗi HOTP đã sinh và thực hiện đồng bộ
47
TOTP(RFC 6238)
- Thực hiện tương tự HOTP
- Thay thế bộ đếm C bằng
giá trị thời gian:
C = (Current UnixTime –
T0
)/X
T0
: Mốc thời gian
X: Bước thời gian (time step)
- Vấn đề trễ xử lý
- Client có thể gửi cùng 1
TOTP trong 1 bước thời
gian, nhưng server chỉ
chấp nhận cho 1 lần xác
thực
48
Client Server
Tạo và
gửi
TOTP
Nhận và
kiểm tra
47
48


![is-lec-b05 trang 24](../assets/is-lec-b05/p0024.webp)


## Trang 25 — Mất đồng bộ trong TOTP
<a id="p25"></a>

Mất đồng bộ trong TOTP
- Thời điểm tạo OTP ở client và kiểm tra ở server thuộc 2 chu kỳ khác nhau, hoặc
- Mất đồng bộ đồng hồ
- Phía kiểm tra cho phép chấp nhận một giá trị OTP nằm trong khoảng sai số cho phép
- Miền chấp nhận [TOTP(Tp
) , TOTP(Tf
)]
Tp
= (Current UnixTime – 2X + 1 – T0
)/X
Tf
= (Current UnixTime + X – 1 – T0
)/X
49
t
Thời điểm
kiểm tra
Tp Tf
Δtb
Δtf
SMS OTP
- Giá trị OTP được sinh ở server và gửi cho người dùng qua tin nhắn SMS
- Không đảm bảo an toàn:
- Điện thoại người dùng bị nghe lén
- Giả mạo trạm BTS
- Tấn công lợi dụng lỗ hổng của giao thức SS7
50
49
50


![is-lec-b05 trang 25](../assets/is-lec-b05/p0025.webp)


## Trang 26 — Tấn công lỗ hổng của SS7 (Đọc thêm)
<a id="p26"></a>

Tấn công lỗ hổng của SS7 (Đọc thêm)
- SS7(Signaling System 7): bộ giao thức điều khiển truyền dữ liệu giữa các cell trong mạng đi động
- Không có cơ chế xác thực
- IMSI: Định danh của thẻ SIM
- IMEI: Định danh của thiết bị
- MSISDN: Số thuê bao
- HLR(Home Location Register): CSDL thuê bao
- MSC(Mobile Switching Center): Bộ chuyển mạch
- MAP(Mobile Application Part): giao thức điều phối truyền dữ liệu giữa các thành phần trong phiên dịch vụ
51
Tấn công SS7 – Bước 1
(1) Kẻ tấn công gửi thông
điệp
SendRoutingInfoForSM
chứa MSISDN tới HLR
(2) HLR gửi thông điệp trả
lời chứa:
- Số thuê bao
- Địa chỉ của MSC đang xử
lý kết nối của nạn
nhân(Bob)
- IMSI của nạn nhân
52
51
52


![is-lec-b05 trang 26](../assets/is-lec-b05/p0026.webp)


## Trang 27 — Tấn công SS7 – Bước 2
<a id="p27"></a>

Tấn công SS7 – Bước 2
(1) Kẻ tấn công đăng ký
thông tin của Bob trên MSC
giả mạo (Fake MSC)
(2) HLR cập nhật vị trí mới
của Bob
(3) HLR yêu cầu MSC cũ giải
phóng thông tin
53
Tấn công SS7 – Bước 3
(1) Alex gửi tin nhắn SMS
cho Bob
(2) MSC chuyển tiếp tin nhắn
tới SMS-C
(3)SMS-C gửi thông điệp tới
HLR yêu cầu vị trí của Bob
(4) HLR trả lại địa chỉ của
Fake MSC
(5) SMS-C chuyển tiếp tin
nhắn tới Fake MSC
54
53
54


![is-lec-b05 trang 27](../assets/is-lec-b05/p0027.webp)


## Trang 28 — Một vụ việc tấn công xác thực người dùng
<a id="p28"></a>

Một vụ việc tấn công xác thực người dùng
55
Một vụ việc tấn công xác thực người dùng
Kịch bản sử dụng dịch vụ:
- B1: Khách hàng đăng nhập vào hệ thống eBanking
- B2: Khách hàng nhập lệnh chuyển tiền
- B3: Hệ thống eBanking gửi mã OTP qua tin nhắn
SMS tới số điện thoại mà khách hàng đã đăng ký
- B4: Khách hàng nhập mã OTP nhận được vào hệ thống để xác nhận chuyển tiền
→Xác thực đa yếu tố:
(1)Mật khẩu truyền thống
(2)SMS OTP
56
55
56


![is-lec-b05 trang 28](../assets/is-lec-b05/p0028.webp)


## Trang 29 — Một vụ việc tấn công xác thực người dùng
<a id="p29"></a>

Một vụ việc tấn công xác thực người dùng
- Vietcombank cung cấp ứng dụng
di động Vietcombank Smart OTP
cung cấp mã xác thực OTP
- B1: Mở ứng dụng và điền số ĐT
đăng ký SMS Banking
- B2: Hệ thống gửi mã xác thực OTP
tới số điện thoại
- B3: Người dùng nhập mã xác thực
vào ứng dụng
- B4: Nếu mã OTP đúng, ứng dụng
được kích hoạt
57
Xác thực bằng sinh trắc (biometric)
58
57
58


![is-lec-b05 trang 29](../assets/is-lec-b05/p0029.webp)


## Trang 30 — Dấu vân tay
<a id="p30"></a>

Dấu vân tay
59
Vân lòng bàn tay
60
59
60


![is-lec-b05 trang 30](../assets/is-lec-b05/p0030.webp)


## Trang 31 — Cấu trúc bàn tay
<a id="p31"></a>

Cấu trúc bàn tay
61
Khuôn mặt
62
61
62


![is-lec-b05 trang 31](../assets/is-lec-b05/p0031.webp)


## Trang 32 — Mống mắt
<a id="p32"></a>

Mống mắt
63
Vành tai
64
63
64


![is-lec-b05 trang 32](../assets/is-lec-b05/p0032.webp)


## Trang 33 — Mạch máu
<a id="p33"></a>

Mạch máu
65
Vượt qua xác thực đa yếu tố
- Tấn công chuyển tiếp(relay attack): sử dụng kỹ thuật giả mạo để đánh cắp các yếu tố
- Ví dụ:
- Sơ đồ xác thực 2 yếu tố:
- Yếu tố thứ 1: mật khẩu
- Yếu tố thứ 2: mã OTP gửi tới điện thoại
- Tấn công:
- Website giả mạo yêu cầu người dùng nhập mật khẩu
- Kẻ tấn công đăng nhập ngay vào website thật với mật khẩu đã có
- Website thật gửi mã OTP tới điện thoại người dùng
- Website giả mạo yêu cầu người dùng nhập mã OTP
- Kẻ tấn công sử dụng mã OTP để hoàn thành xác thực bước 2
66
65
66


![is-lec-b05 trang 33](../assets/is-lec-b05/p0033.webp)


## Trang 34 — Tấn công chuyển tiếp – Ví dụ
<a id="p34"></a>

Tấn công chuyển tiếp – Ví dụ
67
“Welcome to Google.
Please login”
Victim
Attacker
Google
“User: victim
Password: password123”
“User: victim
Password: password123”
“Your 2FA code is 382924”
Attacker
“Enter the security code.”
“382924”
“382924”
4. Single Sign On(SSO)
68
67
68


![is-lec-b05 trang 34](../assets/is-lec-b05/p0034.webp)


## Trang 35 — Khái niệm
<a id="p35"></a>

Khái niệm
- SSO là một cơ chế xác thực yêu cầu người dùng đăng nhập vào chỉ một lần với một tài khoản và mật khẩu để truy cập vào nhiều ứng dụng trong 1 phiên làm việc (session).
69
Single Sign On
70
69
70


![is-lec-b05 trang 35](../assets/is-lec-b05/p0035.webp)


## Trang 36 — Các giải pháp SSO
<a id="p36"></a>

Các giải pháp SSO
- OpenID Connect
- CAS
- Open SAML
- CA Single Sign On
- Java Open Single Sign On
- Google Sign-In
- Facebook Login
71
71


![is-lec-b05 trang 36](../assets/is-lec-b05/p0036.webp)
