# attt_gki_ontap_TS.docx

- doc_id: `is-note-ontap`
- nguồn: `information-security/past-exams/cuối kì/attt_gki_ontap_TS.docx`
- loại: notes
- số trang: 1
- origin: transcribed (chép từ ảnh trang; ảnh trang đi kèm là bản đối chiếu)

## Trang 1
<a id="p1"></a>

Nguyên văn phần chữ của ghi chú (có thể có lỗi của người ghi):

Thuật toán tạo chữ ký ElGamal: (hình như đ học :v ae bỏ qua nhé)
Tìm (m-d*r) mod(p-1) rồi tìm ke^-1 mod (p-1) rồi nhân lại r mod p-1 thì ra s
Ví dụ:
Số nguyên tố
Phần tử sinh
Khoá bí mật
Thông điệp
Khoá tạm thời (số ngẫu nhiên)
Tính module nghịch đảo
Định lý fecma nhỏ : a^(p-1) mod p = 1 nếu a và p là nguyên tố cùng nhau.
các số nguyên dương đôi một nguyên tố cùng nhau (tức là với mọi ).
Định lý trung hoa về phần dư: (mã hoá RSA) thay vì tính x = c^d mod (n = pq) thì tính c^d (mod p) và c^d(mod q) và giải hệ ptrinh đồng dư x = c^d (mod p)
X = c^d (mod q)
RSA: biết được 2 giá trị khoá công khai(e,n)
Chữ ký thì 2 giá trị (m,o). Nếu là chữ ký hợp lệ thì o^e = m(mod n)
Cách giải mã bản rõ:
Tính n = p * q
Tính phi(n) = (p-1)*(q-1)
Tìm d sao cho d*e = 1(mod phi(n))
ở ví dụ trên: d*7 = 1(mod 120)
dùng thuật toán euclid mở rộng
120 = 7*17 + 1 => 1 = 120 – 7*17 = > d = -17 chuyển về số dương d = -17+120 = 103
Giải mã : x =y^d mod(n)
Mã hoá là c = m^e mod (n) :( buon cua S
Module nghịch đảo: Tính 22^-1 mod 113 . tức là đi tìm x sao cho x*22 = 1 mod 113
one-time pad: c = m xor k
c1 xor c2 = (m1 xor k) xor(m2 xor k) = m1 xor m2
C2 = c1 xor m1 xor m2
Đường cong eliptic:
Lưu ý y0, trong phép cộng, sài điểm P chứ khôg phải Q
Ví dụ : cho điểm sinh P(1,3) nằm trên đường cong eliptic y^2 = x^3 + 3x +5 mod 7. Tính 2P, 10P
Q= kP => Q là khoá công khai, k là khoá cá nhân
Tính s = dy/dx
2ydy = (3x^2+3) dx => dy/dx = (3x^2+3)/2y mod 7
Tính y0 = yp -s.xp = 3-1.1 = 2
Áp dụng vào P
S = 6/6 = 1 mod 7
Dùng công thức nhân đôi:
2P => x_2P = s^2 – 2xp = 1 – 2.1 = -1 mod 7 = 6 mod 7
Y_2P = - (s.x_2P + y0) = - (1.(-1) + 2) = -1 mod 7 = 6 mod 7
Điểm 2P là (6,6)
Ta có 10P = 3P do mod 7
Tính 3P ta dùng phép cộng 2P + P
S= (y_2P – y_P)/(x_2P – x_P) = (6-3)/(6-1) = 3/5 mod 7
Tức là bằng 3* 5^-1 mod 7.
Ta di tìm 5^-1 mod 7
7 = 5+2 => 2= 7-5
5= 2*2 +1 => 1= 5-2*(7-5) mod 7 = 5*3 -2*7 mod 7 => 5^-1 mod 7 = 3
S = 3*3 = 9 mod 7 = 2
Y0 = YP – S.XP = 3 – 2.1 = 1
X_3P = s^2 – xp – x_2P = 2^2 – 1 – 6 = -3 mod 7 = 4
Y_3P = - (s.x_3P + y0) = - (2.4+1) = -9 mod 7 = 5
Vậy 10P = 3P = (4,5)
GF_11 thì x chỉ thuộc từ 0 đến 10 => vét cạn
Tính 35^-1 mod 96
96 = 35*2 + 26 => 26 = 96 – 35*2
35 = 26.1 + 9 => 9 = 35 -26 = 35 – (96 – 35*2)
26 = 2* 9 + 8 = > 8 = 26 – 2*9 = 96 – 35*2 – 2*(35 – (96 – 35*2))
9 = 8 +1 => 1 = 9 – 8 = 35 – (96 – 35*2) – (96 – 35*2 – 2*(35 – (96 – 35*2))) mod 96
1= 35*11 mod 96 => 35^-1 mod 96 = 11
Tính 39^-1 mod 11
Vì 39>11 nên rút gọn 39, ta có 39 mod 11 = 6 nên bài toán tương đương Tính 6^-1 mod 11
Tính 3^222 mod 101
3^(2*100 + 22) mod 101
3^22 . 3^(2.100) mod 101
Có 3^100 mod 101 = 1 vì 3 và 101 nguyên tố cùng nhau
3^22 mod 101 mà 3^11 mod 101 = 94 (bấm máy)
3^22 mod 101 = 94^2 mod 101 = 49
X ứng với k = 23
S ứng với k = 18
E ứng với k = 4
CTR thì chỗ mã hoá thì giá trị IV tăng thêm 1
ứng với X => 23+18 mod 26 = 41 mod 26= 15 => P (thông điệp m)=> mã hoá thành A
ứng với E => A(thông điệp) + 4
mà A(thông điệp) ứng với k = 0
4+0 = 4 =>E (thông điệp) => mã hoá thành Y
Gửi là:
S (IV) || A || Y
tính logarit rời rạc của 5 theo cơ số 2 trong module 13. Tức là tìm x sao cho
2^x = 5 mod 13 =>Vét cạn )) module lớn thì chịu
2^2 = 4 mod 13
2^3 = 8 mod 13
2^4 = 3 mod 13…
Tính 770^190401 mod 11413.
Biết 11413 = 101. 113
Thử cách phi
770^11412.16 + 7809 mod 11413
770 với 11413 là nguyên tố cùng nhau => bài toán trở thành tính 770^7809 mod 11413
=>mũ vẫn lớn=> không giải thẳng được
Hình như còn cách Phi(n) = (101-1).(113-1) =11200 . tớ thì k rõ làm cách này đc k
770^190401 mod (101.113)
Tách thành 2 bài toán con
770^190401 mod (101) = 770^(1904.100+1) = 770 mod 101 do 770 và 101 nguyên tố cùng nhau
770^190401 mod(113) = 770^(1700.112+1) = 770 mod 113 do 770 và 113 nguyên tố cùng nhau
H cần tìm x thoả hptrinh
X = 770 (mod 101)
X = 770 (mod 113)
Vậy X = 770 (mod 113.101) = 770 mod 11413
Cách giải ptrinh hệ đồng dư:
Thử tính 9736^3533 mod 11413. Đáp: 5180
Chứng minh hệ mật hoàn hảo
Hình ở dưới là (AES, mà slide ghi tham khảo :v khả năng là đ thi)
Dùng mật mã … gửi nội dung 201 byte thì phần đệm bao nhiêu byte
Trao đổi khoá diff-helman:
Tức g = 3 và Z_19 nên mod 19
Khoá công khai A là 10 ( tức là 10 = 3^a mod 19)
Khoá công khai B là 13 (tức là 13 = 3^b mod 19)
Cần tìm khoá K chung; K = g^(ab) mod 19
Ta có
3^2 = 9
3^3 = 8 mod 19
3^4 = 5 mod 19
3^5 = 15 mod 19
3^6 = 7 mod 19
3^7 = 2 mod 19
3^8 = 6 mod 19
3^9 = 18 mod 19
3^10 = 16 mod 19
3^11 = 10 mod 19 => a =11
K = g^(ab) mod 19 = (3^b.a) mod 19 = 13^a mod 19 = 13^11 mod 19 = 2
K = 2

Bài tập trong ghi chú đã nhập vào kho câu hỏi:

**Câu 01**

Cho điểm P(1,3) nằm trên đường cong elliptic $y^2 = x^3 + 3x + 5 \bmod 7$. Tính 2P, 10P.


**Câu 02**

Tìm điểm P(x,y) trong trường $GF_{11}$ thuộc đường cong Elliptic: $y^2 = x^3 + x + 6 \bmod 11$.


**Câu 03**

Tính $35^{-1} \bmod 96$.


**Câu 04**

Tính $39^{-1} \bmod 11$.


**Câu 05**

Tính $3^{222} \bmod 101$.


**Câu 06**

Tính $9736^{3533} \bmod 11413$, biết $11413 = 101 \times 113$.


**Câu 07**

Cho hệ mật: M = {0,1}; P(M=0) = 1/2, P(M=1) = 1/2. K = {0,1,2}; P(K=0) = P(K=1) = P(K=2) = 1/3. E(k,m) = (k+m) mod 2. Kiểm tra tính hoàn hảo của hệ mật mã trên.


**Câu 08**

Cho hệ mật: M = {a,b}; P(M=a) = 1/4, P(M=b) = 3/4. K = {k1,k2,k3}; P(K=k1) = 1/2, P(K=k2) = P(K=k3) = 1/4. C = {1,2,3,4}. E(k1,a) = 1; E(k1,b) = 2; E(k2,a) = 2; E(k2,b) = 3; E(k3,a) = 3; E(k3,b) = 4. Kiểm tra tính hoàn hảo của hệ mật mã trên.


**Câu 09**

Tính đa thức $(x^4 + x + 1)/(x^7 + x^6 + x^3 + x^2)$, trong $GF(2^8)$ với đa thức bất khả quy là $P(x) = x^8 + x^4 + x^3 + x + 1$ (đa thức AES).


Đáp án ghi trong nguồn (có thể sai, xem ghi chú của câu): x^7 + x^3 + x^2 + x ({8E})

**Câu 10** (cùng nội dung với `is-exam-ck20211:22`)

Ta xem xét sơ đồ chữ ký ElGamal. Bạn có khoá bí mật của Bob $sk = d = (67)$ và khoá công khai tương ứng $pk = (p, g, g^d) = (97, 23, 15)$. Hãy tính chữ ký Elgamal $(r, s)$ cho thông điệp $m = 27$ và khoá tạm thời $k_E = 35$.
Chú ý: Hãy viết chữ ký dưới dạng (r,s) không có dấu cách ở giữa.


Đáp án ghi trong nguồn: (40,1) (hệ thống chấm)

**Câu 11** (cùng nội dung với `is-exam-ck20211:06`)

Xét sơ đồ mã hoá RSA được cài đặt các tham số $p = 11$ và $q = 13$. Khoá công khai là $e = 7$. Ta cần giải mã bản mã $y = 2$. Ta giải mã được bản rõ $x$ bằng bao nhiêu?


Đáp án ghi trong nguồn: 63 (hệ thống chấm)

**Câu 12** (cùng nội dung với `is-exam-ck20211:31`)

Xét hệ mã khối BkExam chuyên dùng cho việc thi học kỳ. BkExam sử dụng các chữ cái để mã hoá. Hàm mã hoá BkExam với khoá cụ thể $K$ được cho bởi bảng sau (A ứng với 0, …, Z ứng với 25):
| m | A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | P | K | X | C | Y | W | R | S | E | J | U | D | G |
| m | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | O | Z | A | T | N | M | V | F | H | L | I | B | Q |
Do phép toán $\oplus$ không định nghĩa trên tập $\{A,\ldots,Z\}$, ta thay thế nó với phép cộng theo modun 26 (ví dụ, $C \oplus D = F$ và $Y \oplus C = A$).
Bản mã của thông điệp "XE" dùng CBC mode với IV = S là gì? Chú ý: Bạn phải viết cả IV vào bản mã.


Đáp án ghi trong nguồn: SAY (hệ thống chấm)

**Câu 13** (cùng nội dung với `is-exam-ck20211:15`)

Xét $\mathbb{Z}_{19}^*$ là một nhóm cyclic với 3 là một phần tử sinh. Hãy tính giá trị $\mathrm{DH}_3(10, 13)$ trong nhóm này.


Đáp án ghi trong nguồn: 2 (hệ thống chấm)

**Câu 14** (cùng nội dung với `is-exam-ck20211:36`)

Hãy dùng thuật toán tính luỹ thừa nhanh để tính $770^{190401} \bmod 11413$ biết rằng $11413 = (101 \times 113)$.


Đáp án ghi trong nguồn: 770

**Câu 15** (cùng nội dung với `is-exam-ck20211:41`)

Hãy dùng thuật toán Euclid mở rộng để tính $22^{-1} \bmod 113$.


**Câu 16** (cùng nội dung với `is-quiz-05:05`)

Sử dụng mật mã AES ở chế độ CBC cho bản tin có kích thước 201 byte. Nếu dùng chuẩn PKCS#7, giá trị phần đệm viết dưới dạng hexa là bao nhiêu?


Đáp án ghi trong nguồn: bảng ghi trên lớp: 201 byte → đệm 7 byte

![is-note-ontap ảnh 1](../assets/is-note-ontap/image01.webp)
![is-note-ontap ảnh 2](../assets/is-note-ontap/image02.webp)
![is-note-ontap ảnh 3](../assets/is-note-ontap/image03.webp)
![is-note-ontap ảnh 4](../assets/is-note-ontap/image04.webp)
![is-note-ontap ảnh 5](../assets/is-note-ontap/image05.webp)
![is-note-ontap ảnh 6](../assets/is-note-ontap/image06.webp)
![is-note-ontap ảnh 7](../assets/is-note-ontap/image07.webp)
![is-note-ontap ảnh 8](../assets/is-note-ontap/image08.webp)
![is-note-ontap ảnh 9](../assets/is-note-ontap/image09.webp)
![is-note-ontap ảnh 10](../assets/is-note-ontap/image10.webp)
![is-note-ontap ảnh 11](../assets/is-note-ontap/image11.webp)
![is-note-ontap ảnh 12](../assets/is-note-ontap/image12.webp)
![is-note-ontap ảnh 13](../assets/is-note-ontap/image13.webp)
![is-note-ontap ảnh 14](../assets/is-note-ontap/image14.webp)
![is-note-ontap ảnh 15](../assets/is-note-ontap/image15.webp)
![is-note-ontap ảnh 16](../assets/is-note-ontap/image16.webp)
![is-note-ontap ảnh 17](../assets/is-note-ontap/image17.webp)
![is-note-ontap ảnh 18](../assets/is-note-ontap/image18.webp)
![is-note-ontap ảnh 19](../assets/is-note-ontap/image19.webp)
![is-note-ontap ảnh 20](../assets/is-note-ontap/image20.webp)
