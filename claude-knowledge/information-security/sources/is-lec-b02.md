# Bai02.Cac_he_mat_ma.pdf

- doc_id: `is-lec-b02`
- nguồn: `information-security/lectures/Bai02.Cac_he_mat_ma.pdf`
- loại: slides
- số trang: 61
- origin: extracted (tự động, nguyên văn)


## Trang 1 — Các hệ mật mã
<a id="p1"></a>

1
Bài 2.
Các hệ mật mã
1
Nội dung
- Mật mã (cipher) là gì?
- Nguyên tắc chung của các hệ mật mã
- Hệ mật mã khóa đối xứng
- Hệ mật mã khóa bất đối xứng
2
1
2


![is-lec-b02 trang 1](../assets/is-lec-b02/p0001.webp)


## Trang 2 — 1. Mật mã là gì?
<a id="p2"></a>

2
1. Mật mã là gì?
3
1.1. Khái niệm cơ bản
4
3
4


![is-lec-b02 trang 2](../assets/is-lec-b02/p0002.webp)


## Trang 3 — Khái niệm cơ bản
<a id="p3"></a>

3
Khái niệm cơ bản
- Mã hóa (code): biến đổi cách thức biểu diễn thông tin
- Mật mã (cipher):
- Khái niệm cũ: Mã hóa để che giấu, giữ mật thông tin
- Khái niệm mới: đảm bảo bí mật + toàn vẹn + xác thực
- Mật mã học (cryptography): ngành khoa học nghiên cứu các phương pháp toán học để mã hóa giữ mật thông tin
- Thám mã (cryptoanalysis): nghiên cứu các phương pháp toán học để phá vỡ hệ mật mã
- Trong học phần này, chỉ đề cập đến khái niệm cơ bản và cách thức sử dụng các phương pháp mật mã
5
Mục tiêu của mật mã: Tính bí mật
- Tính bí mật(Confidentiality): Đối phương không đọc được bản tin
- Giải pháp 1: Không sử dụng công cụ tính toán
- Alice cất bản tin vào hòm và khóa lại
- Alice chuyển bản tin (đã được cất trong hòm) quá kênh vận chuyển không bí mật
- Eve có thể đánh cắp hòm nhưng không thể mở được nếu không có chìa khóa
- Bob nhận được hòm và sử dụng chìa khóa để mở
6
Bản tin Bản tin
Khóa (Lock) Mở khóa
Kênh vận chuyển
không an toàn
Chìa khóa
(Key)
Chìa khóa
(Key)
5
6


![is-lec-b02 trang 3](../assets/is-lec-b02/p0003.webp)


## Trang 4 — Mục tiêu của mật mã: Tính bí mật
<a id="p4"></a>

4
Mục tiêu của mật mã: Tính bí mật
- Tính bí mật(Confidentiality): Đối phương không đọc được bản tin
- Giải pháp 2: Sử dụng mật mã học
- Alice mã hóa bản tin gốc (plaintext) với khóa mã hóa
- Alice gửi bản tin mã (ciphertext) qua kênh truyền không bí mật
- Eve có thể đánh cắp bản tin mã nhưng không thể đọc được nếu không có khóa để giải mã
- Bob giải mã bằng khóa giải mã
7
Bản tin gốc Bản tin gốc
Bản tin mã
Khóa Khóa
Mã hóa Giải mã
0110..1 0110..1
Kênh truyền
không an toàn
Mục tiêu của mật mã: Tính toàn vẹn và xác thực
- Tính toàn vẹn(Integrity): Đối phương không thay đổi được bản tin mà không bị phát hiện
- Tính xác thực(Authenticity): Đối phương không giả mạo được hai bên mà không bị phát hiện
- Cách thực hiện
- Alice tạo dấu/chữ ký xác thực cho bản tin với khóa ký
- Alice gửi bản tin có dấu/chữ ký qua kênh truyền không an toàn
- Mallory có thể sửa đổi/giả mạo bản tin nhưng không thể tạo dấu/chữ ký hợp lệ
- Bob kiểm tra dấu/chữ ký bằng khóa xác minh
8
Bản tin gốc Bản tin gốc
Bản tin có dấu/chữ ký
Khóa Khóa
Ký
Xác
minh
0110..1 0110..1
Kênh truyền
không an toàn
7
8


![is-lec-b02 trang 4](../assets/is-lec-b02/p0004.webp)


## Trang 5 — Ứng dụng của mật mã
<a id="p5"></a>

5
Ứng dụng của mật mã
- Giữ bí mật cho thông tin,
- …và không chỉ vậy…
- Chữ ký số(Digital Signature)
- Liên lạc ẩn danh (Anonymous Communication)
- Tiền ẩn danh (Anonymous digital cash)
- Bầu cử điện tử (E-voting)
9
Ứng dụng của mật mã – Ví dụ
- Bước 1: Trao đổi khóa
- Bước 2: Mã hóa dữ liệu
10
Google
Mail Server
Web
Browser
9
10


![is-lec-b02 trang 5](../assets/is-lec-b02/p0005.webp)


## Trang 6 — Ứng dụng của mật mã – Ví dụ
<a id="p6"></a>

6
Ứng dụng của mật mã – Ví dụ
11
Alice Alice
Thiết bị lưu trữ
Alice “hôm nay” truyền tin bí mật cho Alice “ngày mai”
Một ví dụ - Mật mã Caesar
- Julius Caesar đưa ra vào thế kỷ thứ 1 trước CN, sử dụng trong quân sự
- Ý tưởng: thay thế một ký tự (bản rõ)
trong bảng chữ cái bằng ký tự (bản
mật) đứng sau nó 3 (khóa) vị trí.
- Sử dụng bảng chữ cái vòng
- A → D, B → E, C → F,..., X → A, Y → B, Z
→ C
- Mô hình hóa bằng toán học(Mã dịch
vòng)
- Khóa 1 ≤ k ≤ 25
- Mã hóa: c = (m + k) mod 26
- Giải mã: m = (c − k) mod 26
- Dễ dàng bị phá ngay cả khi k thay đổi
12
Gaius Julius Caesar
11
12


![is-lec-b02 trang 6](../assets/is-lec-b02/p0006.webp)


## Trang 7 — Mật mã Caesar – Ví dụ
<a id="p7"></a>

7
Mật mã Caesar – Ví dụ
- Bảng thay thế
- Bản tin gốc (Plaintext – Bản rõ): PARIS
- Bản mật (Ciphertext): SDULV
- Bản tin gốc: NEWYORK
13
Z
Y
X
W
V
U
T
S
R
Q
P
O
N
M
L
K
J
I
H
G
F
E
D
C
B
A
C
B
A
Z
Y
X
W
V
U
T
S
R
Q
P
O
N
M
L
K
J
I
H
G
F
E
D
1.2. Lược sử mật mã (Đọc thêm)
14
13
14


![is-lec-b02 trang 7](../assets/is-lec-b02/p0007.webp)


## Trang 8 — Kỹthuật mật mã cổđiển (1) • Các công trình khảo cổcho thấy kỹthuật mật mã xuất hiện trong hầu hết các nền văn minh từrất sớm
<a id="p8"></a>

8
15
Kỹ thuật mật mã cổ điển (1)
- Các công trình khảo cổ cho thấy kỹ thuật mật mã xuất hiện trong hầu hết các nền văn minh từ rất sớm
- Người Ai Cập cổ đại sử dụng các chữ tượng hình không theo tiêu chuẩn
- Người Hy Lạp cổ đại sử dụng gậy scytale tạo ra kỹ thuật mật mã dựa trên hoán vị
- Hoàng đế Julius Ceasar sử dụng kỹ thuật mật mã dựa trên thay thế ký tự
Gậy scytale
Mật mã Caesar
Mật mã tại khu mộ của pharaoh
Amenemhet II
(bên trái là bản mã, bên phải là bản rõ)
16
Kỹ thuật mật mã cổ điển (2)
- Các kỹ thuật mã trở nên phức tạp
hơn, nhưng chủ yếu vẫn sử dụng
kỹ thuật thay thế
- Quy tắc thay thế ít biến đổi, thường
soạn thảo thành từ điển mã
(codebook)
- Sớm bị đánh bại bởi các kỹ thuật
thống kê của nhà phá mã (code
breaker)
Một từ điển mã tiếng Do Thái
Một từ điển mã tiếng Thái
Một từ điển mã tiếng Ả rập
15
16


![is-lec-b02 trang 8](../assets/is-lec-b02/p0008.webp)


## Trang 9 — Mật mã Vigenère • Phát minh bởi Giovan Battista Bellaso vào năm 1553 • Blaise de Vigenère đưa ra cải tiến quan trọng vào năm 1586 • Sửdụng kỹthuật thay thếtrên 
<a id="p9"></a>

9
17
Mật mã Vigenère
- Phát minh bởi Giovan Battista Bellaso vào năm 1553
- Blaise de Vigenère đưa ra cải tiến quan trọng vào năm 1586
- Sử dụng kỹ thuật thay thế trên nhiều bảng chữ cái thay vì sử dụng đơn bảng chữ cái như từ điển mã
- Trên cùng một văn bản, một mẫu ký tự gốc xuất hiện ở vị trí khác nhau có thể thay thế bằng những mẫu ký tự mã khác nhau.
→tạo ra sự hỗn loạn về thống kê
- Bền vững trong khoảng 300 năm trước khi bị phá
Đĩa mật mã sử dụng trong
nội chiến Hoa Kỳ
Thước mật mã sử dụng
trong quân đội Thụy Sĩ
(1914-1940)
Thước mật mã sử dụng
trong nội chiến Hoa Kỳ
18
Sự dịch chuyển thành khoa học mật mã (cryptology)
- Các kỹ thuật mật mã được sử dụng âm
thầm, nhưng vẫn chưa phát triển một cách có hệ thống cho đến thế kỷ 19
- Charles Babbage công bố phương pháp phá mã Vigenère dựa trên phân tích thống kê vào năm 1846
- Friedrich Kasiski hoàn thiện phương pháp của C. Babbage và trình bày như một công trình đầy đủ vào năm 1863
- “he had wrought a revolution in cryptology” –
David Kahn, The Codebreakers (1967)
- Cryptology = Cryptography +
Cryptanalysis
Friedrich Kasiski
(1805 – 1881)
Charles Babbage
(1791 – 1871)
17
18


![is-lec-b02 trang 9](../assets/is-lec-b02/p0009.webp)


## Trang 10 — Nguyên lý Kerckhoffs • Giới thiệu 6 nguyên lý thiết kếhệmật mã vào năm 1883: • Trởthành tôn chỉcho cảmật mã hiện đại • Nguyên lý thứ2 trởthành tiêu chuẩn để đán
<a id="p10"></a>

10
19
Nguyên lý Kerckhoffs
- Giới thiệu 6 nguyên lý thiết kế hệ mật mã vào năm 1883:
1. Tính thực tế
2. Thiết kế mở: Không giữ bí mật thiết kế
3. Khóa có thể dễ dàng lưu giữ và thay đổi
4. Có thể sử dụng cho điện tín
5. Thiết bị gọn nhẹ
6. Dễ hiểu và dễ cài đặt
- Trở thành tôn chỉ cho cả mật mã hiện đại
- Nguyên lý thứ 2 trở thành tiêu chuẩn để đánh giá cho hệ thống an toàn an ninh thông tin bất kỳ
Auguste Kerckhoffs
(1835 – 1903)
20
Sự ra đời của máy mật mã
- Các kỹ thuật mật mã cổ điển tiếp tục được sử dụng trong suốt CTTG lần 1
- Tuy nhiên, công cụ được sử dụng chủ yếu vẫn là giấy, bút, từ điển mã (codebook) và một số công cụ cơ khí đơn giản
- Các phương pháp thám mã dựa trên phân tích thống kê vẫn hiệu quả
- Máy mật mã (rotor machine) được chế tạo và sử dụng trong CTTG lần 2:
- Mã hóa và giải mã trở nên đơn giản
- Các phương pháp thám mã dựa trên phân tích thống kê dần kém hiệu quả hơn
- Tuy nhiên, vẫn có những thành công quan trọng.
- Ví dụ: Turing đã thành công trong việc phá mã Enigma
19
20


![is-lec-b02 trang 10](../assets/is-lec-b02/p0010.webp)


## Trang 11 — Kỹ thuật mật mã cổ điển trong CTTG
<a id="p11"></a>

11
21
Kỹ thuật mật mã cổ điển trong CTTG
Máy mật mã Enigma
Máy phá mã Enigma
Alan Turing
(1912 – 1954)
Nhà thám mã đầu tiên
của Hoa Kỳ Elizebeth
Friedman (1892 –
1980)
22
Sự dịch chuyển sang mật mã hiện đại
- Năm 1917, Gilbert Vernam phát minh phương pháp mật mã dựa trên mật mã Vigenère
- Năm 1919, Vernam đăng ký bằng sáng chế cho thiết kế sử dụng rơ le cơ điện
- Sơ đồ mạch tương ứng với toán tử XOR
- Đáp ứng nguyên lý của Kerckhoffs
- "perhaps one of the most important in the history of cryptography“, NSA(Cơ quan an ninh quốc gia Hoa Kỳ)
- Trên lý thuyết, hệ mật mã Vernam là hoàn hảo
(không thể bị phá vỡ trong mọi điều kiện) nếu khóa hoàn toàn ngẫu nhiên và không lặp lại
- Rất khó đáp ứng yêu cầu về khóa
- Ngược lại, nếu khóa bị lặp thì rất dễ bị phá. Ví dụ: dự án VENONA của Hoa Kỹ đã giải mã thành công hơn
3000 bức điện tín của tình báo Liên Xô từ 1943-1980
Gilbert Vernam
(1890 – 1960)
21
22


![is-lec-b02 trang 11](../assets/is-lec-b02/p0011.webp)


## Trang 12 — Lý thuyết Shannon • Claude E. Shannon: “Cha đẻcủa lý thuyết thông tin” • Năm 1945, công bố“A Mathematical Theory of Cryptography” • Năm 1948 công bố“A Mathemati
<a id="p12"></a>

12
23
Lý thuyết Shannon
- Claude E. Shannon: “Cha đẻ của lý thuyết thông tin”
- Năm 1945, công bố “A Mathematical Theory of Cryptography”
- Năm 1948 công bố “A Mathematical Theory of
Communication” đặt nền móng cho lý thuyết thông tin
- Năm 1949 công bố “Communication Theory of
Secrecy Systems” đặt nền móng cho mật mã học hiện đại
- Đưa ra khái niệm về “hệ mật mã hoàn hảo”
(perfect secrecy) và cách chứng minh
Claude E. Shannon
(1916 – 2001)
24
Máy tính trở thành công cụ mật mã
Máy tính Colossus (1943) được quân
đội Anh sử dụng để phá mã SZ42 của
Đức quốc xã
Hệ thống máy mật mã điện tử
KW-26 (1957) được Hoa Kỳ đưa
vào sử dụng
- Sự ra đời và tiến hóa của máy tính ảnh hưởng tới sự phát triển của tất cả các lĩnh vực, trong đó có an toàn an ninh thông tin
23
24


![is-lec-b02 trang 12](../assets/is-lec-b02/p0012.webp)


## Trang 13 — Mật mã DES • Đến thập niên 1970s, máy tính điện tửđã xuất hiện và dần hoàn thiện • Chính phủHoa Kỳchưa có một phương pháp mật mã thống nhất đểsửdụng →thúc đẩy n
<a id="p13"></a>

13
25
Mật mã DES
- Đến thập niên 1970s, máy tính điện tử đã xuất hiện và dần hoàn thiện
- Chính phủ Hoa Kỳ chưa có một phương pháp mật mã thống nhất để sử dụng → thúc đẩy nhu cầu thiết kế một tiêu chuẩn mật mã có thể cài đặt trên máy tính điện tử
- Hệ mật mã DES (Data Encryption Standard) được thiết kế bởi
IBM vào năm 1975 và chuẩn hóa vào năm 1977
- Kích thước khóa: 56 bit
- Ngay sau khi ra đời, rất nhiều tranh cãi về sự an toàn của DES
- Khóa 56 bit được cho là có nguy cơ bị vét cạn (brute-force attack)
- Các cải tiến được thiết kế: 2DES, 3DES
- Hết hạn vào năm 2005 do không còn an toàn để sử dụng
26
Mật mã AES
- DES và các biến thể ngày càng trở nên kém an toàn do máy tính điện tử ngày một “nhanh” hơn
- Nguy cơ tấn công vét cạn khóa ngày càng rõ
- Năm 1981, công nghệ máy tính lượng tử được đề xuất bởi
Richard Feynman kéo theo nhu cầu về một hệ mật mã an toàn có thể sử dụng trong tương lai xa hơn
- Chính phủ Hoa Kỳ giao cho NIST khởi động dự án thiết kế hệ mật mã tiên tiến từ năm 1997
- Hệ mật mã Rijmen được lựa chọn từ 15 thiết kế
- Thiết kế và ciới thiệu bởi V. Rijmen và cộng sự vào năm 1998
- Chuẩn hóa thành AES (Advanced Encryption Standard) vào năm 2002
- Kích thước khóa: 128, 192, 256 bit
- Là phương pháp mật mã an toàn nhất cho mục đích dân sự. Khóa có kích thước 256 bit chống được tấn công vét cạn trên máy tính lượng tử
25
26


![is-lec-b02 trang 13](../assets/is-lec-b02/p0013.webp)


## Trang 14 — Sự ra đời của mật mã khóa công khai (KCK)
<a id="p14"></a>

14
27
Sự ra đời của mật mã khóa công khai (KCK)
- Trong thập niên 1970s, mạng máy tính đã bắt đầu hình thành
- Bài toán chia sẻ khóa bí mật của hệ mật mã KĐX trở nên cấp thiết do nhu cầu trao đổi dữ liệu trên mạng máy tính tăng cao
- Năm 1976, Whitfield Diffie và Martin Hellman công bố phương pháp trao đổi khóa mới trong công trình “New Directions in Cryptography”. Khóa bí mật được tính toán dựa trên khóa công khai(public key) và khóa riêng(private key)
- Trở thành phương pháp chủ đạo để trao đổi khóa
- Mật mã KCK: sử dụng khóa mã hóa và khóa giải mã khác nhau
- Khóa công khai(Public key): Công bố cho mọi người biết
- Khóa riêng(Private key): Chỉ người sở hữu biết
Whitfield Diffie
Martin Hellman
1.3. Một số nguyên lý chung
28
27
28


![is-lec-b02 trang 14](../assets/is-lec-b02/p0014.webp)


## Trang 15 — Nguyên lý Kerckhoffs
<a id="p15"></a>

15
Nguyên lý Kerckhoffs
- Hệ mật mã gồm {KeyGen(), E(), D()}
- Làm cách nào để ngăn cản kẻ khác giải mã?
- Nguyên lý Kerckhoffs: “Một hệ mật mã cần an toàn ngay cả đối phương biết mọi thông tin về hệ, trừ khóa bí mật”
- Tại sao?
29
Hệ mật hoàn hảo
- Định nghĩa: Hệ mật là hoàn hảo khi và chỉ khi ∀m và
∀c mà Pr(C = c) > 0: Pr(M = m | C = c) = Pr(M = m)
- Bổ đề: ∀ cặp m0
, m1
có độ dài như nhau, ∀c
Pr(C = c | M = m0
) = Pr(C = c | M = m1
)
- Bản mật hoàn toàn không chứa thông tin về bản rõ
- Định lý: Một hệ mật mã là hoàn hảo thì ||K|| ≥ ||M||
30
29
30


![is-lec-b02 trang 15](../assets/is-lec-b02/p0015.webp)


## Trang 16 — Hệ mật hoàn hảo
<a id="p16"></a>

16
Hệ mật hoàn hảo
- Thử thách tấn công biết trước bản rõ(Known plaintext attack)
31
- Kẻ tấn công thắng nếu đoán đúng b’ = b
- Hệ mật là hoàn hảo nếu với mọi thuật toán, xác suất kẻ tấn công đoán đúng là P = ½ → không thể phân biệt được bản rõ nào đã được mã hóa
Thử thách
Sinh khóa k
Chọn b ∈ {0, 1}
c* = E(k, mb
)
Tấn công
Chọn m0
, m1
Đoán b’ ∈ {0, 1}
m0
, m1
c*
Lý thuyết Shannon
- Định lý: Một hệ mật có ||M|| = ||K|| = ||C|| là hoàn hảo khi và chỉ khi:
1. Xác suất xuất hiện của mọi giá trị khóa k là như nhau
2. Tồn tại duy nhất giá trị khóa k sao cho c = E(k, m) ∀m, ∀c
- Có thể chứng minh được rằng định lý trên đưa ra 2 yêu cầu cần cho một hệ mật hoàn hảo:
- Kích thước khóa k bằng kích thước bản tin m
- Khóa k chỉ được dùng 1 lần
32
31
32


![is-lec-b02 trang 16](../assets/is-lec-b02/p0016.webp)


## Trang 17 — An toàn theo tính toán
<a id="p17"></a>

17
An toàn theo tính toán
- Hệ mật hoàn hảo: Không có bất cứ thông tin về bản rõ
(plaintext) nào bị lộ ngay cả khi kẻ tấn công có vô hạn tài nguyên tính toán.
- Chi phí sử dụng hệ mật hoàn hảo là quá lớn hoặc không khả thi.
- Thực tế, chỉ cần hệ mật mã yếu hơn, nhưng đủ mạnh để thỏa mãn đồng thời 2 điều kiện:
- Chống lại được các phương pháp tấn công trong khoảng thời gian nào đó
- Kẻ tấn công chỉ có thể thành công với xác suất không đáng kể
→ Hệ mật an toàn theo tính toán
33
An toàn theo tính toán
- Định nghĩa 1: Hệ mật được gọi là an toàn theo tính toán với độ an toàn (t, ε) nếu kẻ tấn công thực hiện phá mã trong thời gian tối đa là t thì chỉ đạt được xác suất thành công tối đa là ε
- Ví dụ: Khóa có kích thước n, kẻ tấn công cần phải giải mã thử với 2^n giá trị khóa (Tấn công vét cạn). Giả sử rằng mỗi lần thử mất 1 chu kỳ CPU. Nếu t = 100 năm, ε
= 2^(-60)
- CPU = 16 GHz → n = ?
- CPU = 10^6 x 16 GHz → n = ?
- Tuy nhiên, ở góc độ lý thuyết, định nghĩa này không dùng cho chứng minh độ an toàn.
34
33
34


![is-lec-b02 trang 17](../assets/is-lec-b02/p0017.webp)


## Trang 18 — An toàn theo tính toán
<a id="p18"></a>

18
An toàn theo tính toán
- Định nghĩa 2: Một hệ mật được gọi là an toàn theo tính toán nếu với mọi thuật toán tấn công hiệu quả (độ phức tạp tính toán đa thức) thì xác suất thành công là ε không đáng kể
- Thời gian tấn công: t = poly(n)
- Xác suất tấn công: ε = f(n) sao cho ε nhỏ tùy ý ∀n ≥ N.
- Thực tế, xác suất không đáng kể: ε ≤ 2^(-80)
- Xác suất đáng kể: ε ≥ 2^(-30)
35
Lý thuyết Shannon (tiếp)
- Độ dư thừa của ngôn ngữ: Sự xuất hiện của n ký tự cho phép đoán nhận đúng ký tự xuất hiện tiếp theo với xác xuất p nào đó.
- Đối với thám mã: sử dụng phương pháp vét cạn, cần phải thu được tối thiểu u ký tự mật mã để tìm được chính xác khóa.
u: khoảng cách unicity (unicity distance)
→ u càng lớn độ an toàn của hệ càng cao
36
35
36


![is-lec-b02 trang 18](../assets/is-lec-b02/p0018.webp)


## Trang 19 — Lý thuyết Shannon (tiếp)
<a id="p19"></a>

19
Lý thuyết Shannon (tiếp)
- Tính toán khoảng cách unicity
*(công thức chép lại từ ảnh trang)*
Khoảng cách unicity: $u=\dfrac{l_KH(k)}{H(c)-H(m)}$; $l_K$: kích thước khóa; $H(k),H(m),H(c)$: entropy của ký tự
$H(m)=-\sum p(m_i)\times\log_2(p(m_i))$: entropy của ký tự bản rõ; $p(m_i)$: xác suất xuất hiện của ký tự trong không gian bản rõ
Khóa và bản mật ngẫu nhiên, chung bảng chữ cái N ký tự: $u=\dfrac{l_K\log_2(N)}{\log_2(N)-H(m)}$
: Kích thước khóa
)): entropy của ký tự bản
rõ
: xác suất xuất hiện của ký tự trong không gian bản rõ
- Nếu khóa và bản mật xuất hiện hoàn toàn ngẫu nhiên, và chung bảng chữ cái:
N: số ký tự của bảng chữ cái
- Làm thế nào để tăng độ an toàn khi sử dụng mật mã?
37
Thông tin tham khảo – Kích thước khóa
- Khóa có kích thước bao nhiêu?
- Mật mã được coi là an toàn khi phương pháp vét cạn
(brute-force) là cách nhanh nhất để bẻ khóa
- Mục tiêu: giảm thiểu nguy cơ bị tấn công vét cạn (đạt độ an toàn theo tính toán)
- Bạn nghe ở đâu đó, “dễ dàng” bẻ khóa mật mã DES có kích thước khóa 56 bit?
- Năm 1998, hệ thống phá mã EFF DES (trị giá 250K$) bẻ khóa DES trong khoảng 1 ngày
- Năm 2006, hệ thống phá mã COPACOBANA (trị giá
10K$) bẻ khóa DES trong 6,4 ngày
Sử dụng định luật Moore để tính thời gian bẻ khóa trong năm 2020 với chi phí 10K$?
38
37
38


![is-lec-b02 trang 19](../assets/is-lec-b02/p0019.webp)


## Trang 20 — Thông tin tham khảo – Kích thước khóa
<a id="p20"></a>

20
Thông tin tham khảo – Kích thước khóa
- Chi phí để bẻ khóa DES (năm 2006)
- 56 bit: $10.000
- 87 bit: $100.000.000.000 (thời gian bẻ khóa không đổi)
- Cần giữ thông tin mật trong bao lâu khi hệ thống phá mã là COPACOBANA? (năm 2006)
- 56 bit: 6.4 ngày
- 128 bit: ?
- Tham khảo kích thước khóa nên sử dụng trong tương lai tại địa chỉ http://csrc.nist.gov/groups/ST/toolkit/key_management.html
39
Thông tin tham khảo – Kích thước khóa
40
http://www.keylength.com
39
40


![is-lec-b02 trang 20](../assets/is-lec-b02/p0020.webp)


## Trang 21 — 2. Hệ mật mã khóa đối xứng
<a id="p21"></a>

21
2. Hệ mật mã khóa đối xứng
41
Hệ mật mã khóa đối xứng
- Symmetric cryptography, Secret-key cryptography: sử dụng cùng một khóa khi mã hóa và giải mã.
- Được phát triển từ rất sớm
- Thuật toán mã hóa: phối hợp các toán tử
- Thay thế
- Đổi chỗ (hoán vị)
- XOR
- Tốc độ thực hiện các thuật toán nhanh, có thể thực hiện bằng dễ dàng bằng phần cứng
- Một số hệ mật mã khóa đối xứng hiện đại: DES, 2DES, 3DES,
AES, RC4, RC5
42
41
42


![is-lec-b02 trang 21](../assets/is-lec-b02/p0021.webp)


## Trang 22 — 2.1. Sơ đồ nguyên lý
<a id="p22"></a>

22
2.1. Sơ đồ nguyên lý
Hệ mật mã gồm:
- Bản rõ (plaintext-m): thông tin không được che dấu
- Bản mật (ciphertext-c): thông tin được che dấu
- Khóa (key- k): giá trị đã được chia sẻ bí mật
- Sinh khóa KeyGen()
- Là hàm ngẫu nhiên
- Mã hóa (encrypt-E): c = E(k, m)
- E là hàm ngẫu nhiên
- Giải mã (decrypt): m = D(k, c)
- D là hàm xác định
- Tính đúng đắn D(k, E(k, m)) = m
43
Sơ đồ chung
44
Mã hóa Giải mã
Kênh truyền
Thám mã
m
k k
m
c c
m*
k*
Người
gửi
Người nhận
Kẻ tấn công
Khóa mã hóa và
giải mã giống nhau và được
chia sẻ trước
Yêu cầu với kS
:
- Ngẫu nhiên
- Chia sẻ một cách bí mật
43
44


![is-lec-b02 trang 22](../assets/is-lec-b02/p0022.webp)


## Trang 23 — Yêu cầu của lược đồ mã hóa KĐX
<a id="p23"></a>

23
Yêu cầu của lược đồ mã hóa KĐX
- Tính đúng đắn:
Dec(k, Enc(k, m)) = m ∀m, k
- Tính hiệu quả: thời gian mã hóa/giải mã ngắn
- Tính bí mật
- Lý thuyết Shannon(nhắc lại): bản mã không cung cấp bất cứ thông tin nào về bản gốc
45
Thám mã
- Nhắc lại nguyên lý Kerckhoffs “Một hệ mật mã cần an toàn ngay cả đối phương biết mọi thông tin về hệ, trừ khóa bí mật”
- Kẻ thám mã đã biết giải thuật sinh khóa, mã hóa, giải mã nhưng không biết khóa bí mật
- Tấn công chỉ biết bản mật:
- Kẻ thám mã có các bản mật (COA: ciphertext-only attack)
- Phương pháp phá mã: thử tất cả các tổ hợp khóa có thể để tìm ra tổ hợp khóa thích hợp. Trong trường hợp không gian khóa lớn thì phương pháp này không thực hiện được.
- Đối phương cần phải phân tích văn bản mật, thực hiện các kiểm nghiệm thống kê để giảm số lượng trường hợp cần thử.
46
45
46


![is-lec-b02 trang 23](../assets/is-lec-b02/p0023.webp)


## Trang 24 — Tấn công biết trước bản rõ
<a id="p24"></a>

24
Tấn công biết trước bản rõ
- Known-plaintext attack - KPA
- Kẻ tấn công đã có các cặp bản tin (mi
, ci
) mã hóa
với cùng khóa k (kẻ tấn công không biết k)
- Mục đích: xác định được thông tin bí mật trong các bản mã c ≠ ci được tạo ra khi sử dụng cùng khóa k ở trên
- Phương thức tấn công:
- Vét cạn
- Phân tích để đoán giá trị khóa
47
Thám mã (tiếp)
- Kiểm chứng tính an toàn trước tấn công KPA
48
Thử thách
Sinh khóa k
Chọn b ∈ {0, 1}
c* = E(k, mb
)
Tấn công
Chọn m0
, m1
Đoán b’ ∈ {0, 1}
m0
, m1
c*
- Hệ mật chống lại được tấn công KPA (độ an toàn IND-KPA) nếu với mọi thuật toán tấn công hiệu quả thì P(b’ = b) ≤ ½ + ε ε: không đáng kể (Hiện tại: ≤2^(-80))
47
48


![is-lec-b02 trang 24](../assets/is-lec-b02/p0024.webp)


## Trang 25 — Tấn công chọn trước bản rõ
<a id="p25"></a>

25
Tấn công chọn trước bản rõ
- Chosen-plaintext attack - CPA
- Kẻ tấn công có quyền truy cập không hạn chế vào thành phần mã hóa, nhưng hắn không biết giá trị khóa k
- Kẻ tấn công lựa chọn một số bản rõ (plaintext) theo ý muốn để mã hóa → nhận được các bản mã tương ứng
- Dựa vào các bản mã nhận được thì kẻ tấn công đoán nhận bản tin gốc mà các bên truyền đi / hoặc đoán giá trị khóa
49
Thám mã (tiếp)
- Kiểm chứng tính an toàn trước tấn công CPA
50
Thử thách
Sinh khóa k
c = E(k, m)
Chọn b ∈ {0, 1}
c* = E(k, mb
)
c’ = E(k, m’)
Tấn công
Chọn m
Chọn m0
, m1
Chọn m’
Đoán b’ ∈ {0, 1}
m0
, m1
c*
m
c
c’
m’
- Hệ mật chống lại được tấn công CPA (độ an toàn IND-CPA) nếu với mọi thuật toán tấn công hiệu quả thì P(b’ = b) ≤ ½ + ε
Lặp lại
tùy ý
Lặp lại
tùy ý
49
50


![is-lec-b02 trang 25](../assets/is-lec-b02/p0025.webp)


## Trang 26 — Tấn công chọn trước bản mật
<a id="p26"></a>

26
Tấn công chọn trước bản mật
- Chosen-ciphertext attack - CCA
- Tương tự tấn công tấn công CPA, nhưng kẻ tấn công có nhiều quyền hơn
- Kẻ tấn có thêm quyền truy cập tùy ý vào thành phần giải mã
- Kẻ tấn công có thể lựa chọn không giới hạn bản mã c và nhận được bản rõ tương ứng
51
Thám mã (tiếp)
- Kiểm chứng tính an toàn trước tấn công CCA
52
Thử thách
Sinh khóa k
Chọn b ∈ {0, 1}
c* = E(k, mb
)
Tấn công
Chọn ci
, mj
Chọn m0
, m1
Chọn c’i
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
Lặp lại
tùy ý
Lặp lại
tùy ý
51
52


![is-lec-b02 trang 26](../assets/is-lec-b02/p0026.webp)


## Trang 27 — Tổng kết - Các phương pháp thám mã • COA < KPA < CPA < CCA
<a id="p27"></a>

27
Tổng kết - Các phương pháp thám mã
- COA < KPA < CPA < CCA
53
2.2. Mật mã cổ điển
54
53
54


![is-lec-b02 trang 27](../assets/is-lec-b02/p0027.webp)


## Trang 28 — Mật mã thay thế(Substitution cipher) • Một/một mẫu ký tựđược thay thếbằng một/một mẫu ký tựkhác. • Mật mã Ceasar • Mật mã dịch vòng (Shift Cipher): mã từng ký t
<a id="p28"></a>

28
Mật mã thay thế(Substitution cipher)
- Một/một mẫu ký tự được thay thế bằng
một/một mẫu ký tự khác.
- Mật mã Ceasar
- Mật mã dịch vòng (Shift Cipher): mã từng ký tự
- Mật mã đơn bảng thế
- Khóa: 1 ≤ k ≤ 25
- Mã hóa: c = (m + k) mod 26
- Giải mã: m = (c − k) mod 26
55
Mật mã thay thế(Substitution cipher)
- Mật mã Vigener: mã 1 khối ký tự
- Mật mã đa bảng thế: sử dụng nhiều bảng thay thế
56
k = C R Y P T O C R Y P T O
m = W H A T A N I C E D A Y T O D A Y
C R Y P T
(+ mod 26)
c = Z Z Z J U C L U D T U N W G C Q S
55
56


![is-lec-b02 trang 28](../assets/is-lec-b02/p0028.webp)


## Trang 29 — Mật mã thay thế(Substitution cipher)
<a id="p29"></a>

29
Mật mã thay thế(Substitution cipher)
- Máy rotor (Rotor machine)
57
A
B
C
.
.
X
Y
Z
K
S
T
.
.
R
N
E
E
K
S
T
.
.
R
N
N
E
K
S
T
.
.
R
key
Hebern machine
Mật mã thay thế(Substitution cipher)
- Máy rotor (Rotor machine)
58
Enigma
57
58


![is-lec-b02 trang 29](../assets/is-lec-b02/p0029.webp)


## Trang 30 — Phá mã hệ mật mã thay thế(Đọc thêm)
<a id="p30"></a>

30
Phá mã hệ mật mã thay thế(Đọc thêm)
- Chỉ có bản mã: Dựa trên phương pháp thống kê
- Ví dụ: tiếng Anh
59
Thuộc tính thống kê của tiếng Anh
- Phân nhóm ký tự theo tần suất
I e
II t,a,o,i,n,s,h,r
III d,l
IV c,u,m,w,f,g,y,p,b
V v,k,j,x,q,z
- Một vài mẫu ký tự có tần suất xuất hiện cao
- Bigrams: th, he, in, an, re, ed, on, es, st, en at, to
- Trigrams: the, ing, and, hex, ent, tha, nth, was, eth, for, dth
60
59
60


![is-lec-b02 trang 30](../assets/is-lec-b02/p0030.webp)


## Trang 31 — Ví dụ: Phá mã dịch vòng
<a id="p31"></a>

31
Ví dụ: Phá mã dịch vòng
61
YKHLBA JCZ SVIJ JZB TZVHI JCZ VHJ DR IZXKHLBA VSS
RDHEI DR YVJV LBXSKYLBA YLALJVS IFZZXC CVI
LEFHDNZY EVBLRDSY JCZ FHLEVHT HZVIDB RDH JCLI CVI
WZZB JCZ VYNZBJ DR ELXHDZSZXJHDBLXI JCZ XDEFSZQLJT
DR JCZ RKBXJLDBI JCVJ XVB BDP WZ FZHRDHEZY WT JCZ
EVXCLBZ CVI HLIZB YHVEVJLXVSST VI V HXXIKSJ DR
JCLI HZXZBJ YZNZXDFEZBJ LB JZXCBDSDAT EVBT DR JCZ
XLFCZH ITIJZEIJCVJ PZHZ DBXZ XDBILYXHZYIZKHZ
VHZBDP WHZVMVWSZ
Ví dụ: Phá mã dịch vòng
G
F
E
D
C
B
A
Ký tự:
0
7
12
23
19
24
5
Tần suất:
N
M
L
K
J
I
H
Ký tự:
3
1
21
6
29
21
24
Tần suất:
U
T
S
R
Q
P
O
Ký tự:
0
8
14
11
1
3
0
Tần suất:
Z
Y
X
W
V
Ký tự:
45
12
17
5
27
Tần suất:
62
Z → e
fJ
=29, fV
= 27
fJCZ
= 8 →’ the’
⇒J → t, C → h
V đứng riêng: V → a
Nhóm: {J, V, B, H, D, I, L, C} → {t, a, o, i, n, s, h, r}
t a h
JZB → te? {teo, tei, ten, tes, ter}: B → n
61
62


![is-lec-b02 trang 31](../assets/is-lec-b02/p0031.webp)


## Trang 32 — Ví dụ: Phá mã dịch vòng (tiếp)
<a id="p32"></a>

32
Ví dụ: Phá mã dịch vòng (tiếp)
63
YKHLnA the SaIt ten TeaHI the aHt DR IeXKHLnA aSS
RDHEI DR Yata LnXSKYLnA YLALtaS IFeeXh haI
LEFHDNeY EanLRDSY the FHLEaHT HeaIDn RDH thLI haI
Ween the aYNent DR ELXHDeSeXtHDnLXI the XDEFSeQLtT
DR the RKnXtLDnI that Xan nDP We FeHRDHEeY WT the
EaXhLne haI HLIen YHaEatLXaSST aI a HXXIKSt DR thLI HeXent YeNeXDFEent Ln teXhnDSDAT EanT DR the
XLFheH ITIteEIthat PeHe DnXe XDnILYXHeYIeKHe aHenDP WHeaMaWSe
Nhóm: {J, V, B, H, D, I, L, C} → {t, a, o, i, n, s, h, r}
t a n h
aI → a? {ao, ai, as, ar}: I → s
Ví dụ: Phá mã dịch vòng (tiếp)
64
YKHLnA the Sast ten TeaHs the aHt DR seXKHLnA aSS
RDHEs DR Yata LnXSKYLnA YLALtaS sFeeXh has
LEFHDNeY EanLRDSY the FHLEaHT HeasDn RDH thLs has
Ween the aYNent DR ELXHDeSeXtHDnLXs the XDEFSeQLtT
DR the RKnXtLDns that Xan nDP We FeHRDHEeY WT the
EaXhLne has HLsen YHaEatLXaSST as a HXXsKSt DR thLs HeXent YeNeXDFEent Ln teXhnDSDAT EanT DR the
XLFheH sTsteEsthat PeHe DnXe XDnsLYXHeYseKHe aHenDP WHeaMaWSe
Nhóm: {J, V, B, H, D, I, L, C} → {t, a, o, i, n, s, h, r}
t a n s h
Rút gọn: {H, D, L} → {o, i, r}
thLs = th?s {thos, this, thrs}: L → i
63
64


![is-lec-b02 trang 32](../assets/is-lec-b02/p0032.webp)


## Trang 33 — Ví dụ: Phá mã dịch vòng (tiếp)
<a id="p33"></a>

33
Ví dụ: Phá mã dịch vòng (tiếp)
65
YKHinA the Sast ten TeaHs the aHt DR seXKHinA aSS
RDHEs DR Yata inXSKYinA YiAitaS sFeeXh has iEFHDNeY EaniRDSY the FHiEaHT HeasDn RDH this has
Ween the aYNent DR EiXHDeSeXtHDniXs the XDEFSeQitT
DR the RKnXtiDns that Xan nDP We FeHRDHEeY WT the
EaXhine has Hisen YHaEatiXaSST as a HXXsKSt DR this HeXent YeNeXDFEent in teXhnDSDAT EanT DR the
XiFheH sTsteEsthat PeHe DnXe XDnsiYXHeYseKHe aHenDP WHeaMaWSe
Nhóm: {H, D} → {o, r}
aHt = a?t {aot, art}: H → r, D → o
Ví dụ: Phá mã dịch vòng (tiếp)
66
YKrinA the Sast ten Tears the art oR seXKrinA aSS
RorEs oR Yata inXSKYinA YiAitaS sFeeXh has iEFroNeY EaniRoSY the FriEarT reason Ror this has
Ween the aYNent oR EiXroeSeXtroniXs the XoEFSeQitT oR the RKnXtions that Xan noP We FerRorEeY WT the
EaXhine has risen YraEatiXaSST as a rXXsKSt oR this reXent YeNeXoFEent in teXhnoSoAT EanT oR the
XiFher sTsteEsthat Pere onXe XonsiYXreYseKre arenoP WreaMaWSe reason Ror this has Ween→ reason for this has been this reXent → this recent
R → f, W → b, X → c
Z
Y
X
W
V
U
T
S
R
Q
P
O
N
M
L
K
J
I
H
G
F
E
D
C
B
A
e
a
i
t
s
r
o
h
n
65
66


![is-lec-b02 trang 33](../assets/is-lec-b02/p0033.webp)


## Trang 34 — Ví dụ: Phá mã dịch vòng (tiếp)
<a id="p34"></a>

34
Ví dụ: Phá mã dịch vòng (tiếp)
67
YKrinA the Sast ten Tears the art of secKrinA aSS forEs of Yata incSKYinA YiAitaS sFeech has iEFroNeY EanifoSY the FriEarT reason for this has been the aYNent of EicroeSectronics the coEFSeQitT of the fKnctions that can noP be FerforEeY bT the
Eachine has risen YraEaticaSST as a rccsKSt of this recent YeNecoFEent in technoSoAT EanT of the ciFher sTsteEsthat Pere once consiYcreYseKre arenoP breaMabSe of the fKnctions → of the functions of the ciFher → of the cipher
K → u, F → p
Z
Y
X
W
V
U
T
S
R
Q
P
O
N
M
L
K
J
I
H
G
F
E
D
C
B
A
e
c
b
a
f
i
t
s
r
o
h
n
2.3. Mật mã hiện đại
68
67
68


![is-lec-b02 trang 34](../assets/is-lec-b02/p0034.webp)


## Trang 35 — Mật mã one-time-pad (OTP)
<a id="p35"></a>

35
Mật mã one-time-pad (OTP)
69
- Vernam (1917)
- KeyGen(): Sinh khóa ngẫu nhiên
- Kích thước của khóa bằng kích thước của bản rõ
- Khóa chỉ dùng để mã hóa cho 1 thông điệp
- Mã hóa: E(k, m) = m ⊕ k
- Giải mã: D(k, c) = c ⊕ k
- Shannon : mật mã OTP là hệ mật hoàn hảo
0 1 0 1 1 1 0 0 0
1
Key:
1 1 0 0 0 1 1 0 0
0
Plaintext:
⊕
1 0 0 1 1 0 1 0 0
1
Ciphertext:
Mật mã OTP
- Khóa được dùng nhiều hơn 1 lần (two-time-pad):
không còn an toàn
70
c1
← m1
⊕ k
c2
← m2
⊕ k
Nếu kẻ tấn công có được bản mã:
c1
⊕ c2
→ m1
⊕ m2
Nếu kích thước bản tin đủ dài
m1
⊕ m2
→ m1
, m2
Hệ mật là an toàn trong một số điều kiện, ngược lại trở nên không an toàn
69
70


![is-lec-b02 trang 35](../assets/is-lec-b02/p0035.webp)


## Trang 36 — Two-time-pad trong lịch sử: Dựán VENONA • Tình báo Liên Xô đã sửdụng two-time-pad trong suốt chiến tranh thếgiới lần 2 • Dựán VENONA: thực hiện bởi tình báo Hoa
<a id="p36"></a>

36
Two-time-pad trong lịch sử: Dự án VENONA
- Tình báo Liên Xô đã sử dụng two-time-pad trong suốt chiến tranh thế giới lần 2
- Dự án VENONA: thực hiện bởi tình báo Hoa Kỳ để bẻ khóa các thông điệp thu được trong thời gian trên:
- Bao gồm xác định các gián điệp trong dự án Manhattan
- Dự án kéo dài đến 1980
- Không được giải mật cho đến 1995
- Bí mật đến mức tổng thống Truman không được thông báo về dự án
- Xô Viết phát hiện vào 1949, mặc dù hệ thống mật mã của họ đã được sửa chữa từ 1948
71
Tấn công vào tính toàn vẹn của OTP
72
m
enc ( ⊕k )
m⊕k
dec ( ⊕k )
m⊕p
p
(m⊕k)⊕p
From: Bob
enc ( ⊕k )
From: Bob
⋯
From: Eve
dec ( ⊕k )
From: Eve
71
72


![is-lec-b02 trang 36](../assets/is-lec-b02/p0036.webp)


## Trang 37 — Mật mã dòng (Stream Cipher)
<a id="p37"></a>

37
Mật mã dòng (Stream Cipher)
- Xử lý văn bản rõ theo dòng byte, thời gian thực
- RC4 (900 Mbps), SEAL (2400 Mbps), RC5(450 Mbps)
- Phù hợp với các hệ thống truyền dữ liệu thời gian thực trên môi trường mạng máy tính
- An toàn nếu khóa chỉ dùng 1 lần (one-time-pad)
- Trên thực tế, sử dụng hàm sinh khóa giả ngẫu nhiên (PRG - Pseudo Random Number Generator)
G: K → {0, 1}n (len(K) << n)
Hàm PRNG phải có tính không thể tiên đoán:
73
k
G(k)
m
c
⊕
Với mọi thuật toán hiệu quả, nếu đã
biết i bit đầu tiên thì xác suất đoán
đúng bit thứ i + 1 là ≤ ½ + ε
Mã RC4 (Rivest Cipher 4)
- Rivest Cipher 4: ra đời năm 1987
- Kích thước khóa: 40 hoặc 128 bit
- Hoạt động: gồm 2 thuật toán chính
- Key-scheduling algorithm (KSA): mở rộng khóa mã hóa thành 1 giá trị S có kích thước 256 byte
- Pseudo-random generation algorithm (PRGA): lựa chọn
1 byte K từ S để XOR 1 byte thông điệp
- Hiện không còn an toàn
74
73
74


![is-lec-b02 trang 37](../assets/is-lec-b02/p0037.webp)


## Trang 38 — Mã eStream
<a id="p38"></a>

38
Mã eStream
- Phương pháp mật mã dòng mới nhất được thiết kế để thay thế cho các phương pháp mã dòng cũ
- Hiện đang được phát triển, chưa công bố thành tiêu chuẩn
- Hàm sinh khóa giả ngẫu nhiên:
PRG: {0, 1}s × R ⟶ {0,1}n
R: giá trị chỉ dùng 1 lần, không lặp lại
- Mã hóa: E(k, m ; r) = m ⊕ PRG(k ; r)
- Ví dụ: Salsa20 có s = 128 hoặc 256 bit, R có kích thước 64 bit
75
Mật mã khối (Block Cipher)
- Xử lý khối dữ liệu có kích thước cố định
- Khóa có kích thước cố định
76
E
k k bits
n bits
plaintext
n bits
ciphertext
D
k k bits
n bits
ciphertext
n bits
plaintext
Mã hóa: c = E(k, m)
Đầu vào: khóa k bit, khối dữ
liệu rõ n bit
Đầu ra: khối dữ liệu mã n bit
Giải mã: m = D(k, c)
Đầu vào: khóa k bit, khối dữ
liệu mã n bit
Đầu ra: khối dữ liệu rõ n bit
75
76


![is-lec-b02 trang 38](../assets/is-lec-b02/p0038.webp)


## Trang 39 — Mật mã DES - Data Encryption Standard •  •  •
<a id="p39"></a>

39
Mật mã DES - Data Encryption Standard
- Kích thước khóa: 56 bit
- Kích thước khối dữ liệu: 64 bit
- Giải mã giống mã hóa nhưng đảo ngược thứ tự dùng khóa
- Không còn an toàn để sử dụng
77
Reverse
Initial
Permutation
Initial
Permutation
key expansion
key k1
key k
- • •
64 bits
64 bits
IP^(-1)
IP
R1
L1
R2
L2
R16
L16
R15
L15
f16
R0
L0
f1
⊕
f2
- • •
⊕ ⊕
Mạng Fiestel có 16 vòng lặp
56 bits
48 bits
key k2
key k16
m c
Cải tiến DES
- DES trở nên không an toàn do kích thước khóa ngắn
- 2DES: Sử dụng 2 khóa DES (k1,k2) = 112 bit
- Tuy nhiên, 2DES không an toàn hơn đáng kể so với DES vì có thể bị tấn công meet-in-the-middle
- 3DES:
- Sử dụng 2 khóa DES:
- Sử dụng 3 khóa DES:
- Sử dụng 3 khóa không an toàn hơn so với sử dụng 2 khóa
78
E(k1,.) E(k2,.)
E(k1,.) D(k2,.) E(k1,.)
E(k1,.) D(k2,.) E(k3,.)
77
78


![is-lec-b02 trang 39](../assets/is-lec-b02/p0039.webp)


## Trang 40 — Mật mã AES – Advanced Encryption Standard
<a id="p40"></a>

40
Mật mã AES – Advanced Encryption Standard
- Kích thước khóa: 128, 192, 256 bit
- Kích thước khối: 128 bit
- Số vòng lặp: 10, 12, 14 theo kích thước khóa
79
input
4
4
10 rounds
(1) ByteSub
(2) ShiftRow
(3) MixColumn
⨁
k2
k9
⨁
(1) ByteSub
(2) ShiftRow
(3) MixColumn
⨁
k1
⨁
k0
(1) ByteSub
(2) ShiftRow
output
4
4
⨁
k10
key
16 bytes
invertible
key expansion: 16 bytes ⟶176 bytes
AES – Hàm lặp (Tham khảo)
- ByteSub:
- ShiftRows:
- MixColumns:
80
79
80


![is-lec-b02 trang 40](../assets/is-lec-b02/p0040.webp)


## Trang 41 — Các vấn đề của mã khối
<a id="p41"></a>

41
Các vấn đề của mã khối
- Mã khối chỉ xử lý khối dữ liệu có kích thước cố định
- Làm cách nào để mã hóa bản tin có kích thước lớn hơn?
- Mã khối không an toàn trước tấn công CPA
81
Thử thách
Sinh khóa k
Chọn b ∈ {0, 1}
c* = E(k, mb
)
c’ = E(k, m’)
Tấn công
Chọn m0
, m1
Chọn m’ = m0
So sánh c0
và c*
m0
, m1
c0
m’
c*
Mã hóa là hàm xác định thì không an toàn trước tấn công CPA
Các chế độ mã khối
- Electronic Code Book (ECB): Mã từ điển
- Hạn chế: ECB không chống lại được tấn công KPA
82
ECB
m[0] m[1] … m[L]
c[0] c[1] … c[L]
Mã
hóa
Mã
hóa
Mã
hóa
Mã
hóa
k k k k
81
82


![is-lec-b02 trang 41](../assets/is-lec-b02/p0041.webp)


## Trang 42 — Chế độ CBC - Cipher Block Chaining
<a id="p42"></a>

42
Chế độ CBC - Cipher Block Chaining
- Chế độ mã móc xích
83
Mã
hóa
Mã
hóa
Mã
hóa
m[0] m[1] … m[L]
IV
⊕ ⊕
⊕
Mã
hóa
⊕
c[0] c[1] … c[L]
IV
k k k k
CBC chống lại được tấn công CPA nếu IV (Initial Vector) ngẫu nhiên
CBC – So sánh với ECB
84
Ảnh gốc Mã hóa ở chế độ
ECB
Mã hóa ở chế độ
CBC
83
84


![is-lec-b02 trang 42](../assets/is-lec-b02/p0042.webp)


## Trang 43 — Tấn công CPA khi đoán được IV
<a id="p43"></a>

43
Tấn công CPA khi đoán được IV
- Giả sử kẻ tấn công đoán được giá trị IV*
85
Thử thách
Sinh khóa k
c = [IV, E(k, IV)]
Chọn b ∈ {0, 1}
b = 0 → c* = [IV*, E(k, IV)]
b = 1 → c* = [IV*, E(k, m1
⊕ IV*)]
Tấn công
Sinh m = 0s
c = IV || E(k,IV)
Sinh m0
= IV* ⊕ IV
m1
≠ m0
c* = IV* || […]
Nếu c* = c đoán b’ = 0
Ngược lại b’ = 1
m0
, m1
c*
m = 0s
c
CBC – Giải mã
86
Giải
mã
Giải
mã
Giải
mã
c[0] c[1] c[2] c[3]
IV
⊕ ⊕
⊕
Giải
mã
⊕
m[0] m[1] m[2] m[3]
IV
k k k k
85
86


![is-lec-b02 trang 43](../assets/is-lec-b02/p0043.webp)


## Trang 44 — Phần đệm cho ECB và CBC
<a id="p44"></a>

44
Phần đệm cho ECB và CBC
- Khi kích thước bản tin gốc không chia hết cho một khối:
- r = Len(message) mod Len(block)
- Phần đệm có kích thước Len(block) – r
- Khi kích thước bản tin gốc chia hết cho 1 khối:
thêm phần đệm có kích thước là 1 khối
- Giá trị phần đệm khác nhau với mỗi chuẩn
- Không dùng chuỗi bit 0 để làm phần đệm
- Chuẩn PKCS#7: Nếu cần đệm n byte thì dùng phần đệm là chuỗi byte có giá trị mỗi byte là n
87
n
…
n
n
Khối cuối
Phần đệm: n byte
Chế độ CTR – Counter Mode
- Initial Vector:
- nonce: giá trị ngẫu nhiên
- counter: khởi tạo bằng 0
- Mã hóa: không cần padding
- Nếu IV lặp lại, chế độ CTR không an toàn
88
nonce
n bits
counter
n/2 bits n/2 bits
m[0] m[1] …
E(k,IV) E(k,IV+1) …
m[L]
E(k,IV+L)
⊕
c[0] c[1] … c[L]
IV
IV
87
88


![is-lec-b02 trang 44](../assets/is-lec-b02/p0044.webp)


## Trang 45 — Độ an toàn của các chế độ mã
<a id="p45"></a>

45
Độ an toàn của các chế độ mã
- Khóa được dùng nhiều lần → giảm độ an toàn
- Nếu gọi:
- q: số bản tin được mã hóa cùng với khóa không đổi
- L: số khối dữ liệu có trong bản tin dài nhất
- X: Số lượng giá trị có thể của 1 khối dữ liệu
- Chế độ CBC an toàn trước tấn công CPA khi q^2*L^2 <<
X
- Chế độ CTR an toàn trước tấn công CPA khi q^2*L << X
- Để xác suất tấn công là không đáng kể (≤ 2^(-80)) thì sau bao nhiêu khối phải đổi khóa?
- Tất cả các chế độ mã đã đề cập không an toàn trước tấn công CCA
89
Độ an toàn của các chế độ mã
- CBC: q^2*L^2 <<X, X: Số giá trị có thể có của 1 khối
- Kích thước 1 khối là n bit → X = 2n
→ q^2*L^2 <<2^n
→q^2*L2/2^n << 1
→q2*L^2/2^n <= 2^(-80)
- Ví dụ: mật mã AES có kích thước khối là 128 bit
AES-CBC còn an toàn nếu q^2*L^2/2^128 <= 2^(-80) q^2*L^2 <= 248 → q*L <= 2^24
→Mã tối đa 2^24 * 16 byte = 2^28 byte = 256 MB, sau đó cần đổi khóa mới.
90
89
90


![is-lec-b02 trang 45](../assets/is-lec-b02/p0045.webp)


## Trang 46 — Output Feedback - OFB
<a id="p46"></a>

46
Output Feedback - OFB
91
Tấn công vào mật mã khối
- Tấn công vét cạn (Exhaustive Search): Kẻ tấn công thử mọi giá trị khóa k khi có được một vài cặp (mi
, ci
)
- DES: Với 2 cặp, xác suất tìm được đúng khóa k là ~ 1 – 2^(-71) với thời gian vét cạn 2^56 giá trị
- AES-128: Với 2 cặp, xác suất tìm được đúng khóa k là ~ 1
- 2–128 với thời gian vét cạn 2^128 giá trị
- Sử dụng tính toán lượng tử: thời gian vét cạn còn T1/2 → sử dụng AES-256
92
DES adopted as federal standard
1976
3 months
Distributed search
1997
$250,000
3 days
EFF deep crack
1998
22 hours
Distributed search
1999
$10,000
7 days
COPACOBANA (120 FPGAs)
2006
91
92


![is-lec-b02 trang 46](../assets/is-lec-b02/p0046.webp)


## Trang 47 — Tấn công vào mật mã khối
<a id="p47"></a>

47
Tấn công vào mật mã khối
- Tấn công vét cạn (Exhaustive Search): Kẻ tấn công thử mọi giá trị khóa k khi có được một vài cặp (mi
, ci
)
- DES: Với 2 cặp, xác suất tìm được đúng khóa k là ~ 1 – 1/2^71 với thời gian vét cạn 2^56 giá trị
- AES-128: Với 2 cặp, xác suất tìm được đúng khóa k là ~ 1 –
1/2^128 với thời gian vét cạn 2^128 giá trị
- Sử dụng tính toán lượng tử: thời gian vét cạn còn T1/2 → sử dụng AES-256
- Tấn công tuyến tính (Linear Attack): Kẻ tấn công tính toán khóa k khi có rất nhiều cặp (mi
, ci
)
- DES: Với 2^42 cặp có thể tìm thấy khóa K trong thời gian 2^43
- AES-256: Với 2^99 cặp có thể tìm thấy khóa K trong thời gian
2^99
93
Tấn công vào mật mã khối
- Tấn công kênh bên (side-channel attack): phán đoán giá trị các bit khóa bằng cách ước lượng thời gian, lượng điện năng tiêu thụ, bức xạ điện từ… khi mã hóa, giải mã
- Ví dụ: phương pháp tấn công DES của Kocher và Jaffe năm
1998
- Tấn công dựa vào lỗi (Fault attacks): lỗi xảy ra ở vòng lặp cuối cùng trong DES sẽ làm lộ thông tin về khóa
94
93
94


![is-lec-b02 trang 47](../assets/is-lec-b02/p0047.webp)


## Trang 48 — 2.3. Sinh số ngẫu nhiên
<a id="p48"></a>

48
2.3. Sinh số ngẫu nhiên
Entropy: độ đo tính bất định (tính khó đoán trước) của thông tin. Đơn vị tính: bit
95
Vấn đề sinh khóa mã hóa
- Cách thức 1: Sinh khóa dựa trên mật khẩu
- Vấn đề: Entropy của mật khẩu rất thấp
- Giải quyết: Sử dụng hàm dẫn xuất khóa từ mật khẩu
PBKDF2() theo chuẩn PKCS#5
- Hàm lõi: HMAC (Hashed MAC)
- Thêm giá trị ngẫu nhiên(seed) có entropy lớn
- Thực hiện lặp N vòng (N nên lớn 1000)
→Khóa trông giống như chuỗi bit ngẫu nhiên
- Cách thức 2: Sử dụng nguồn ngẫu nhiên thực sự
- Cách thức 3: Sử dụng nguồn giả ngẫu nhiên
96
95
96


![is-lec-b02 trang 48](../assets/is-lec-b02/p0048.webp)


## Trang 49 — Tại sao sinh số ngẫu nhiên là quan trọng?
<a id="p49"></a>

49
Tại sao sinh số ngẫu nhiên là quan trọng?
- Sinh khóa mã hóa giải mã
- Sinh giá trị IV/nonce
- Sinh các giá trị ngẫu nhiên trong các kịch bản ứng dụng khác
- Nếu đối phương có thể đoán trước giá trị ngẫu nhiên được sinh ra, hệ thống không còn an toàn
- Nguồn sinh số ngẫu nhiên có entropy càng cao thì càng ngẫu nhiên
- Phân bố xác suất đều có entropy cao nhất
- Nguồn có entropy n bit thì tương đương với phân bố xác suất 2^(-n)
97
Bộ sinh số ngẫu nhiên thực sự
- Để sinh số ngẫu nhiên thực
sự, cần có nguồn vật lý. Ví dụ:
- Sự biến động của các đại lượng
trên mạch điện tử
- Hoạt động của người dùng
trong một khoảng thời gian
- …
- Hạn chế:
- Không cân bằng giữa số lượng
bit 0 và bit 1
- Tốc độ chậm
- Chi phí cao
98
Nguồn sinh số ngẫu nhiên thực
sự tại tập đoàn Clouflare: bức
tường bóng đèn đối lưu
97
98


![is-lec-b02 trang 49](../assets/is-lec-b02/p0049.webp)


## Trang 50 — Bộ sinh số giả ngẫu nhiên
<a id="p50"></a>

50
Bộ sinh số giả ngẫu nhiên
- PRNG: Pseudo Random Number Generator
- Thuật toán biến đổi 1 chuỗi bit thực sự ngẫu nhiên
(seed- số mầm) ngắn thành 1 chuỗi bit dài hơn và
“trông giống như” ngẫu nhiên
- Hàm PNRG có tính xác định: chuỗi bit đầu ra được sinh theo thuật toán
- Nhưng đối với kẻ tấn công, nếu không biết được seed thì không thể phân biệt sự khác nhau giữa đầu ra của hàm
PRNG với chuỗi bit ngẫu nhiên thực sự
- Tên khác: DRBG(Deterministic Random Bit Generator)
- Xây dựng hàm PRNG:
- Từ hàm mã hóa ở chế độ CTR
- Từ hàm HMAC
99
Tính an toàn của PRNG
- PRNG không thể tạo ra giá trị thực sự ngẫu nhiên:
- Giá trị đầu ra xác định theo giá trị seed khởi tạo
- Nếu seed có kích thước s bit thì chỉ có thể tạo ra 2^s đầu ra có thể.
- An toàn của PRNG:
- Thử thách: kẻ tấn công cần phần biệt một chuỗi bit ngẫu nhiên và một chuỗi bit là đầu ra của PRNG
- PRNG là an toàn nếu xác suất phân biệt đúng không lớn hơn ½ + ε
- Định nghĩa tương đương: kẻ tấn công không thể đoán được chuỗi bit đầu ra của PRNG
100
99
100


![is-lec-b02 trang 50](../assets/is-lec-b02/p0050.webp)


## Trang 51 — PRNG: Chống hồi phục (rollback resistant)
<a id="p51"></a>

51
PRNG: Chống hồi phục (rollback resistant)
- Dù kẻ tấn công biết được kết quả của một bước trung gian, hắn cũng không học được gì về kết của bước tính toán trước đó hoặc giá trị đầu ra.
- Thử thách: kẻ tấn công biết được kết quả tính toán trung gian và cần phân biệt một chuỗi bit ngẫu nhiên và một chuỗi bit đầu ra trước đó của PRNG
- Xác suất phân biệt đúng không lớn hơn 1/2 + ε
- PRNG không cần đáp ứng yêu cầu chống hồi phục nhưng là một tính năng hữu dụng
- Ví dụ: sử dụng PRNG để tạo sinh khóa bí mật và giá trị IV
- Kẻ tấn công biết được kết quả tính toán trung gian
- Nếu PRNG không chống hồi phục, kẻ tấn công có thể đoán được giá trị khóa bí mật
101
CTR-DRBG
- Sử dụng chế độ mã khối CTR để tạo chuỗi bit giả ngẫu nhiên
- Hạn chế: không có tính năng kháng hồi phục
- Có thể sử dụng HMAC-DRBG để thay thế
- Bài học sau sẽ giới thiệu về HMAC
102
output
101
102


![is-lec-b02 trang 51](../assets/is-lec-b02/p0051.webp)


## Trang 52 — 3. Hệ mật mã khóa bất đối xứng
<a id="p52"></a>

52
3. Hệ mật mã khóa bất đối xứng
Khóa mã hóa ≠ Khóa giải mã
103
Những hạn chế của mật mã khóa đối xứng
- Cần kênh mật để chia sẻ khóa bí mật giữa các bên
- Làm sao để chia sẻ một cách an toàn cho lần đầu tiên
- Quá trình trao đổi khóa và trao đổi dữ liệu đòi hỏi cả 2 bên đều online
- Giải pháp sử dụng bên thứ 3 tin cậy (trusted 3rd party) không giải quyết được vấn đề?
- Số lượng khóa lớn: n(n-1)/2
- Không dễ dàng để xác thực thông tin quảng bá (Chúng ta sẽ quay trở lại vấn đề này trong những bài sau)
104
103
104


![is-lec-b02 trang 52](../assets/is-lec-b02/p0052.webp)


## Trang 53 — Hệ mật mã khóa bất đối xứng
<a id="p53"></a>

53
Hệ mật mã khóa bất đối xứng
- Asymmetric key cryptography, Public key cryptography
- Sử dụng một cặp khóa:
- Khóa công khai kU
: Công bố cho tất cả cùng biết
- Khóa cá nhân kR
: Chỉ chủ sở hữu biết, giữ bí mật
- Mã hóa bằng khóa này thì giải mã bằng khóa còn lại.
- Cơ sở an toàn: Dựa trên một số bài toán không có lời giải trong thời gian đa thức
- Ví dụ: Phân tích một số thành thừa số nguyên tố
- Các thuật toán dựa trên các hàm toán học
- Một số hệ mật mã khóa công khai: RSA, El-Gamal,
Eliptic Curve Cipher (ECC)
105
Sơ đồ nguyên lý
- Hệ mật mã gồm:
- Bản rõ (plaintext-m): thông tin không được che dấu
- Bản mật (ciphertext-c): thông tin được che dấu
- Khóa: Bên nhận có 1 cặp khóa (kUB
, kRB
)
- Mã hóa (encrypt-E): c = E(kUB
, m)
- Là hàm ngẫu nhiên
- Giải mã (decrypt): m = D(kRB
, c)
- Là hàm xác định
- Tính đúng đắn: D(kRB
, E(kUB
, m)) = m
- Nếu hệ mật mã KCK an toàn trước tấn công KPA thì cũng an toàn trước tấn công CPA
106
105
106


![is-lec-b02 trang 53](../assets/is-lec-b02/p0053.webp)


## Trang 54 — Sơ đồ nguyên lý (tiếp)
<a id="p54"></a>

54
Sơ đồ nguyên lý (tiếp)
107
Mã hóa Giải mã
Kênh truyền
Thám mã
m
kUB
kRB
m
c c
m*
k*
RB
Người nhận
(B)
Kẻ tấn
công
Người
Gửi (A)
Khóa mã hóa và
giải mã khác nhau
Làm thế nào để B gửi
tin một cách bí mật
cho A?
Hệ mật RSA
- Sinh khóa:
- Chọn p,q là hai số nguyên tố ngẫu nhiên
- Tính n = p × q , Φ(n) = (p-1)×(q-1)
- Chọn e sao cho UCLN(Φ(n), e) = 1 ;1< e < Φ(n)
- Tính d sao cho (e × d) mod Φ(n) =1; 1 < d < Φ(n)
- Khóa công khai : kU
= (e, n)
- Khóa riêng : kR
= (d, n)
- Mã hóa : c = m^e mod n (điều kiện: m < n)
- Giải mã: m = c^d mod n (điều kiện: c < n)
108
107
108


![is-lec-b02 trang 54](../assets/is-lec-b02/p0054.webp)


## Trang 55 — Hệ mật RSA
<a id="p55"></a>

55
Hệ mật RSA
- Sinh khóa:
- Chọn p = 5, q = 11
- Tính n = p × q = 55, Φ(n) =(p-1)×(q-1) = 40
- Chọn e sao cho UCLN(Φ(n), e) = 1 và 1 < e < Φ(n)
VD: e = 7
- Tính d sao cho (e × d) mod Φ(n) = 1, 1 < d < Φ(n) d = 23
Cặp khóa : kU
= (7,55), kR
= (23,55)
- Mã hóa: m = 6 → c = me mod n = 6^7 mod 55 = 41
- Giải mã: c = 41 → m = c^d mod n = 41^23 mod 55 = 6
109
Nếu kẻ tấn công có kU
, làm thế nào để tính kR
?
Những vấn đề của mật mã RSA
- Bản tin gốc m có kích thước nhỏ → kẻ tấn công có thể thực hiện kiểm tra vét cạn để xác định bản tin gốc.
- m ≤ n^(1/e) với e đủ nhỏ
- Giá trị e nhỏ cho phép kẻ tấn công xác định được các bản tin gốc nếu chúng có liên quan với nhau
- Giá trị e nhỏ cho phép kẻ tấn công đoán nhận được bản tin gốc nếu bản tin đó được mã hóa và gửi tới nhiều đích
- Nếu biết c và số lượng bản tin m có thể là đủ nhỏ
→ thử mã hóa tất cả bản tin m và so sánh với c
110
109
110


![is-lec-b02 trang 55](../assets/is-lec-b02/p0055.webp)


## Trang 56 — RSA-OEAP (Chuẩn PKCS#1 v2.0)
<a id="p56"></a>

56
RSA-OEAP (Chuẩn PKCS#1 v2.0)
- Nếu bản tin m được mã 2 lần với cùng khóa k thì nội dung bản mã không thay đổi → không chống được tấn công KPA → không an toàn
- RSA-OEAP: sử dụng thêm khối đệm(padding) và giá trị ngẫu nhiên trong quá trình mã hóa
- Chống lại được tấn công CCA
- Xử lý bản m trước khi mã hóa:
- r: giá trị ngẫu nhiên kích thước k0 bit
- G, H: hàm băm
- Mã hóa:
- X = (m || padding) XOR G(r)
- Y = H(X) XOR r
- Mã hóa RSA (X||Y)
111
l–k0–k1
l–k0
Độ an toàn của RSA
112
http://www.keylength.com
111
112


![is-lec-b02 trang 56](../assets/is-lec-b02/p0056.webp)


## Trang 57 — Tấn công vào RSA
<a id="p57"></a>

57
Tấn công vào RSA
- Tấn công kênh bên: quan sát quá trình giải mã
- Phân tích thời gian [Kocher et al. 1997]: quá trình giải mã có thể lộ thông tin về khóa riêng
- Phân tích mức độ tiêu thụ năng lượng [Kocher et al. 1999]
- Phân tích tiếng ồn phát ra từ CPU [Daniel
Genkin et al. 2013]
- Tấn công dựa vào lỗi tính toán
- Tấn công do sinh khóa không ngẫu nhiên:
- Giả sử quá trình sinh khóa sử dụng p1 = p2 nhưng q1 ≠ q2 → UCLN(N1
, N2
) = p
- Thực tế: 0.4% số lần sinh khóa ra trong giao thức HTTPS gặp lỗi trên
113
x = C
for j = 1 to n
x = mod(x^2, N)
if dj == 1 then
x = mod(x^C, N)
end if
return x
Kết hợp mật mã KCK và mật mã KĐX
- Ưu điểm của mật mã khóa công khai:
- Không cần chia sẻ khóa mã hóa kUB
một cách
bí mật
- Khóa giải mã kRB
chỉ có B biết:
- An toàn hơn
- Có thể sử dụng kRB
để xác thực nguồn gốc thông tin
(Chúng ta sẽ quay lại vấn đề này trong bài sau)
- Số lượng khóa để mã mật tỉ lệ tuyến tính với số phần tử (n phần tử → n cặp khóa)
- Nhưng...
114
113
114


![is-lec-b02 trang 57](../assets/is-lec-b02/p0057.webp)


## Trang 58 — Kết hợp mật mã KCK và mật mã KĐX
<a id="p58"></a>

58
Kết hợp mật mã KCK và mật mã KĐX
- Hạn chế của mật mã khóa công khai so với mật mã khóa đối xứng:
- Kém hiệu quả hơn: khóa có kích thước lớn hơn, chi phí tính toán cao hơn
- Có thể bị tấn công toán học
→ Kết hợp 2 hệ mật mã
115
Sơ đồ “lai”
116
Mã hóa
KĐX
Thông điệp
(bản rõ)
Mã hóa
KCK
kS
Khóa được mã
hóa
Thông điệp
được mã hóa
Bản mã
kUB
Nguồn khóa
bí mật
- Phía gửi
Tự suy luận cách thức xử lý của phía
nhận như là một bài tập!
115
116


![is-lec-b02 trang 58](../assets/is-lec-b02/p0058.webp)


## Trang 59 — Những sai lầm khi sử dụng mật mã
<a id="p59"></a>

59
Những sai lầm khi sử dụng mật mã
- Không thay đổi giá trị IV(Initial Vector)
- Sử dụng chế độ mã từ điển (ECB)
- Case study: Lỗi sử dụng mật mã trong các ứng dụng
Android (2013)
- Phân tích 11.748 ứng dụng
117
Những sai lầm khi sử dụng mật mã
- Lỗ hổng trên HĐH Android được phát hiện vào năm
2013 cho thấy quá trình sinh khóa không đủ ngẫu nhiên
- Các ứng dụng sử dụng cơ chế mã hóa bị ảnh hưởng, trong đó có các ứng dụng sử dụng Bitcoin để thanh toán
- Lỗ hổng trên Chromebooks: sinh giá trị ngẫu nhiên chỉ có 32 bit thay vì 256 bit
- Sửa đổi/Thêm một vài yếu tố bí mật vào giải thuật, hệ mật mã sẽ an toàn hơn
- Sử dụng các hàm ngẫu nhiên không an toàn
- Ví dụ: các hàm ngẫu nhiên tiêu chuẩn của ngôn ngữ lập trình
118
117
118


![is-lec-b02 trang 59](../assets/is-lec-b02/p0059.webp)


## Trang 60 — Một số lưu ý khác
<a id="p60"></a>

60
Một số lưu ý khác
- Chỉ sử dụng thuật toán chuẩn và các thư viện lập trình được phê chuẩn: OpenSSL, Bouncy Castle,
Libgcrypt, RSA BSAFE, wolfCrypt
- Nếu có thể, sử dụng các thuật toán mạnh nhất
- Nếu phải sinh khóa từ một giá trị cho trước, sử dụng hàm PBKDF2()
- Sử dụng mật mã theo tiêu chuẩn. Ví dụ: PKCS, FIPS
- Cẩn trọng khi không gian bản gốc là hẹp và chúng có sự khác biệt về kích thước
119
Case study: Bảo mật trên iPhone
120
119
120


![is-lec-b02 trang 60](../assets/is-lec-b02/p0060.webp)


## Trang 61 — Bảo mật trên iPhone
<a id="p61"></a>

61
Bảo mật trên iPhone
- Triết lý bảo mật của Apple:
- Nếu điện thoại trong tay bạn, bạn có thể truy cập mọi thứ
- Nếu điện thoại trong tay người khác, nó chỉ là một “cục gạch”
- Apple triển khai tất cả các cơ chế bảo mật trên chip Secure Enclave Processor (SEP)
- Secure Enclave Processor là TCB của thiết bị
- Mọi phần còn lại của thiết bị được coi là không tin cậy
- Bộ nhớ là không tin cậy, vì vậy mọi dữ liệu được mã hóa
- CPU phải gửi yêu cầu tới Secure Enclave để giải mã
- Một vài dữ liệu bí mật chỉ có thể đọc bởi Secure
Enclave
121
Bảo mật trên iPhone
- Khóa chủ Kphone
được sử dụng để mã hóa các khóa
mật mã khác
- Kphone
được mã hóa bởi Kuser
, sinh từ mật khẩu của
người dùng
- Kuser
= PBKDF(password, hardcode)
- hardcode có kích thước 256 bit được sinh và lưu trữ trên chip SEP
- Làm cách nào kẻ tấn công có thể đánh cắp được dữ liệu mà không có mật khẩu người dùng?
122
121
122


![is-lec-b02 trang 61](../assets/is-lec-b02/p0061.webp)
