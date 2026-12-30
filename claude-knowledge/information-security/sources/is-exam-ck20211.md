# An toàn thông tin - cuối kì 20211.pdf

- doc_id: `is-exam-ck20211`
- nguồn: `information-security/past-exams/cuối kì/An toàn thông tin - cuối kì 20211.pdf`
- tệp trùng nội dung: `information-security/past-exams/cuối kì/quiz_ATTT.pdf`
- loại: exam
- số trang: 13
- origin: transcribed (chép từ ảnh trang; ảnh trang đi kèm là bản đối chiếu)

## Trang 1
<a id="p1"></a>

**Câu 01**

Hệ mật mã khoá đối xứng có

- A. khoá mã hoá và khoá giải mã giống nhau.
- B. khoá công khai để mã hoá và khoá bí mật để giải mã.
- C. hai khoá khác nhau.
- D. khoá bí mật để mã hoá và khoá công khai để giải mã.

Đáp án ghi trong nguồn (hệ thống chấm): A

**Câu 02**

Những thành phần mật mã nào dưới đây nhằm giữ bí mật cho thông điệp?

- A. Hệ mật mã khoá công khai
- B. Hàm băm
- C. Sơ đồ chữ ký số
- D. Hệ mật mã khoá đối xứng
- E. Mã xác thực thông điệp

Đáp án ghi trong nguồn (hệ thống chấm): A,D

**Câu 03**

Những tiêu chí nào sau đây là cần thiết cho hệ mật mã đối xứng an toàn

- A. Đường truyền phải ổn định.
- B. Hàm mã hoá và giải mã phải giữ bí mật.
- C. Giữ bí mật khoá.
- D. Phải giữ bí mật thông điệp cần mã hoá.

Đáp án ghi trong nguồn (hệ thống chấm): C,D

![is-exam-ck20211 trang 1](../assets/is-exam-ck20211/p0001.webp)

## Trang 2
<a id="p2"></a>

**Câu 04**

Xét $k$ là một khoá được sinh ngẫu nhiên. Người dùng mã hoá bản rõ $x$ thành bản mã $y$ theo thuật toán $y = x \oplus k$. Những tính chất nào dưới đây là đúng:

- A. Nếu $x$ nhìn không giống ngẫu nhiên, ví dụ $x$ toàn bit 0, thì $y$ cũng nhìn không giống ngẫu nhiên.
- B. Bản mã $y$ nhìn như dãy bit ngẫu nhiên.
- C. Bản mã $y$ không thể nhìn như dãy bit ngẫu nhiên dù $x$ có thế nào đi nữa.
- D. Nếu $x$ nhìn như dãy bit ngẫu nhiên, thì $y$ nhìn không giống ngẫu nhiên.

Đáp án ghi trong nguồn (hệ thống chấm): B

**Câu 05**

Trong các sơ đồ chữ ký số, người ta ký thông điệp bằng

- A. mật khẩu của người dùng.
- B. khoá bí mật của người dùng
- C. khoá phiên
- D. khoá công khai của người dùng

Đáp án ghi trong nguồn (hệ thống chấm): B

**Câu 06**

Xét sơ đồ mã hoá RSA được cài đặt các tham số $p = 11$ và $q = 13$. Khoá công khai là $e = 7$. Ta cần giải mã bản mã $y = 2$. Ta giải mã được bản rõ $x$ bằng bao nhiêu?


Đáp án ghi trong nguồn (hệ thống chấm): 63

**Câu 07**

Xét sơ đồ mã hoá RSA được cài đặt các tham số $p = 13$ và $q = 11$. Khoá công khai là $e = 7$. Ta cần giải mã bản mã $y = 6$. Ta giải mã được bản rõ $x$ bằng bao nhiêu?


Đáp án ghi trong nguồn (hệ thống chấm): 7

![is-exam-ck20211 trang 2](../assets/is-exam-ck20211/p0002.webp)

## Trang 3
<a id="p3"></a>

**Câu 08**

Xét sơ đồ mã hoá RSA được cài đặt các tham số $p = 13$ và $q = 11$. Khoá công khai là $e = 7$. Ta cần giải mã bản mã $y = 7$. Ta giải mã được bản rõ $x$ bằng bao nhiêu?


Đáp án ghi trong nguồn (có thể sai, xem ghi chú của câu): 7

**Câu 09** (cùng nội dung với `is-exam-gk20192:06`)

Trong các bài toán dưới đây, ta giả sử N là tích của hai số nguyên tố lớn p và q, và e nguyên tố cùng nhau với φ(N). Nếu bài toán RSA là khó, vậy những bài toán nào dưới đây cũng khó? Hãy giải thích.

- A. Cho trước N, e, và lấy ngẫu nhiên $y \in \mathbb{Z}_N^*$, tìm x sao cho $x^e = y \bmod N$.
- B. Cho trước N và e, tìm x, y sao cho $x^e = y \bmod N$.
- C. Cho trước N và e, tìm x sao cho $x^e = 8 \bmod N$.
- D. Cho trước N, e, và lấy ngẫu nhiên $x \in \mathbb{Z}_N^*$, tìm y sao cho $x^e = y \bmod N$.

Đáp án ghi trong nguồn: D: lấy ngẫu nhiên y, tìm x (hệ thống chấm)

**Câu 10**

Xét sơ đồ mã hoá RSA được cài đặt các tham số $p = 13$ và $q = 11$. Khoá công khai là $e = 7$. Ta cần giải mã bản mã $y = 3$. Ta giải mã được bản rõ $x$ bằng bao nhiêu?


Đáp án ghi trong nguồn (hệ thống chấm): 16

**Câu 11**

Xét $\mathbb{Z}_{19}^*$ là một nhóm cyclic với 3 là một phần tử sinh. Hãy tính giá trị $\mathrm{DH}_3(11, 14)$ trong nhóm này.


Đáp án ghi trong nguồn (hệ thống chấm): 11

![is-exam-ck20211 trang 3](../assets/is-exam-ck20211/p0003.webp)

## Trang 4
<a id="p4"></a>

**Câu 12**

Xét $\mathbb{Z}_{19}^*$ là một nhóm cyclic với 3 là một phần tử sinh. Hãy tính giá trị $\mathrm{DH}_3(8, 11)$ trong nhóm này.


Đáp án ghi trong nguồn (hệ thống chấm): 1

**Câu 13**

Giả sử có $n+1$ bên, gọi là $B, A_1, \ldots, A_n$, muốn có một khóa chung cho cả nhóm. Họ muốn có một giao thức sao cho mọi người đều có chung một khóa bí mật, nhưng kẻ nghe lén dù thấy được toàn bộ quá trình trao đổi vẫn không xác định được $k$.
Các bên thống nhất một nhóm $G$ có cấp nguyên tố $q$ với phần tử sinh $g$ và dùng giao thức sau đây:
- Mỗi bên $A_i$ chọn một số ngẫu nhiên $a_i$ thuộc $\{1,\ldots,q\}$ và gửi cho Bên $B$ giá trị $X_i \leftarrow g^{a_i}$.
- Bên $B$ sinh một số ngẫu nhiên $b$ thuộc $\{1,\ldots,q\}$ và trả lại bên $A_i$ thông điệp $Y_i \leftarrow X_i^b$.
Khóa cuối cùng của nhóm là $g^b$. Rõ ràng Bên $B$ có thể tính được khóa này. Các bên $A_i$ tính khóa này như thế nào?

- A. Bên $A_i$ tính $g^b$ bằng $Y_i^{a_i}$
- B. Bên $A_i$ tính $g^b$ bằng $Y_i^{1/a_i}$
- C. Bên $A_i$ tính $g^b$ bằng $Y_i^{-1/a_i}$
- D. Bên $A_i$ tính $g^b$ bằng $Y_i^{-a_i}$

Đáp án ghi trong nguồn (hệ thống chấm): B

**Câu 14**

Xét $\mathbb{Z}_{19}^*$ là một nhóm cyclic với 3 là một phần tử sinh. Hãy tính giá trị $\mathrm{DH}_3(9, 12)$ trong nhóm này.


Đáp án ghi trong nguồn (hệ thống chấm): 11

**Câu 15**

Xét $\mathbb{Z}_{19}^*$ là một nhóm cyclic với 3 là một phần tử sinh. Hãy tính giá trị $\mathrm{DH}_3(10, 13)$ trong nhóm này.


Đáp án ghi trong nguồn (hệ thống chấm): 2

![is-exam-ck20211 trang 4](../assets/is-exam-ck20211/p0004.webp)

## Trang 5
<a id="p5"></a>

**Câu 16**

Xét đường cong Elliptic $E: y^2 = x^3 + 2x + 2 \bmod 17$. Để tiện cho việc tính toán, các điểm là bội của phần tử sinh (5,1) được liệt kê trong Bảng dưới đây.
| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| k·G | (5,1) | (6,3) | (10,6) | (3,1) | (9,16) | (16,13) | (0,6) | (13,7) | (7,6) | (7,11) |
| k | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|
| k·G | (13,10) | (0,11) | (16,4) | (9,1) | (3,16) | (10,11) | (6,14) | (5,16) | O |
Xét điểm $P = (13,10)$. Alice và Bob sẽ thiết lập khoá chia sẻ dùng giao thức Diffie-Hellman trên đường cong $E$. Cụ thể, Alice sẽ thực hiện:
- Chọn giá trị $a$ và tính điểm $aP = (16,3)$ cho Bob;
- Nhận được điểm $bP = (16,13)$ từ Bob.
Hãy tính khoá chia sẻ $abP$ giữa Alice và Bob.
Chú ý: Hãy viết đáp án dưới dạng (p,q), không có dấu cách ở giữa.


Đáp án ghi trong nguồn (hệ thống chấm): (9,16)

**Câu 17**

Xét đường cong Elliptic $E: y^2 = x^3 + 2x + 2 \bmod 17$. Để tiện cho việc tính toán, các điểm là bội của phần tử sinh (5,1) được liệt kê trong Bảng dưới đây.
| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| k·G | (5,1) | (6,3) | (10,6) | (3,1) | (9,16) | (16,13) | (0,6) | (13,7) | (7,6) | (7,11) |
| k | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|
| k·G | (13,10) | (0,11) | (16,4) | (9,1) | (3,16) | (10,11) | (6,14) | (5,16) | O |
Xét điểm $P = (13,10)$. Hãy tính điểm $Q = 91 \cdot P$.
Chú ý: Hãy viết đáp án dưới dạng (p,q), không có dấu cách ở giữa.


Đáp án ghi trong nguồn (hệ thống chấm): (16,4)

![is-exam-ck20211 trang 5](../assets/is-exam-ck20211/p0005.webp)

## Trang 6
<a id="p6"></a>

**Câu 18**

Xét đường cong Elliptic $E: y^2 = x^3 + 2x + 2 \bmod 17$. Để tiện cho việc tính toán, các điểm là bội của phần tử sinh (5,1) được liệt kê trong Bảng dưới đây.
| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| k·G | (5,1) | (6,3) | (10,6) | (3,1) | (9,16) | (16,13) | (0,6) | (13,7) | (7,6) | (7,11) |
| k | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|
| k·G | (13,10) | (0,11) | (16,4) | (9,1) | (3,16) | (10,11) | (6,14) | (5,16) | O |
Xét điểm $P = (13,10)$. Hãy tính điểm $Q = 70 \cdot P$.
Chú ý: Hãy viết đáp án dưới dạng (p,q), không có dấu cách ở giữa.


Đáp án ghi trong nguồn (hệ thống chấm): (7,11)

**Câu 19**

Xét đường cong Elliptic $E: y^2 = x^3 + 2x + 2 \bmod 17$. Để tiện cho việc tính toán, các điểm là bội của phần tử sinh (5,1) được liệt kê trong Bảng dưới đây.
| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| k·G | (5,1) | (6,3) | (10,6) | (3,1) | (9,16) | (16,13) | (0,6) | (13,7) | (7,6) | (7,11) |
| k | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|
| k·G | (13,10) | (0,11) | (16,4) | (9,1) | (3,16) | (10,11) | (6,14) | (5,16) | O |
Xét điểm $P = (13,10)$. Alice và Bob sẽ thiết lập khoá chia sẻ dùng giao thức Diffie-Hellman trên đường cong $E$. Cụ thể, Alice sẽ thực hiện:
- Chọn giá trị $a$ và tính điểm $aP = (0,11)$ cho Bob;
- Nhận được điểm $bP = (16,13)$ từ Bob.
Hãy tính khoá chia sẻ $abP$ giữa Alice và Bob.
Chú ý: Hãy viết đáp án dưới dạng (p,q), không có dấu cách ở giữa.


Đáp án ghi trong nguồn (hệ thống chấm): (7,11)

![is-exam-ck20211 trang 6](../assets/is-exam-ck20211/p0006.webp)

## Trang 7
<a id="p7"></a>

**Câu 20**

Xét đường cong Elliptic $E: y^2 = x^3 + 2x + 2 \bmod 17$. Để tiện cho việc tính toán, các điểm là bội của phần tử sinh (5,1) được liệt kê trong Bảng dưới đây.
| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| k·G | (5,1) | (6,3) | (10,6) | (3,1) | (9,16) | (16,13) | (0,6) | (13,7) | (7,6) | (7,11) |
| k | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|
| k·G | (13,10) | (0,11) | (16,4) | (9,1) | (3,16) | (10,11) | (6,14) | (5,16) | O |
Xét điểm $P = (13,10)$. Alice và Bob sẽ thiết lập khoá chia sẻ dùng giao thức Diffie-Hellman trên đường cong $E$. Cụ thể, Alice sẽ thực hiện:
- Chọn giá trị $a$ và tính điểm $aP = (16,4)$ cho Bob;
- Nhận được điểm $bP = (16,13)$ từ Bob.
Hãy tính khoá chia sẻ $abP$ giữa Alice và Bob.
Chú ý: Hãy viết đáp án dưới dạng (p,q), không có dấu cách ở giữa.


Đáp án ghi trong nguồn (hệ thống chấm): (9,1)

**Câu 21**

Ta xem xét sơ đồ chữ ký ElGamal. Bạn có khoá bí mật của Bob $sk = d = (67)$ và khoá công khai tương ứng $pk = (p, g, g^d) = (97, 23, 15)$. Hãy tính chữ ký Elgamal $(r, s)$ cho thông điệp $m = 18$ và khoá tạm thời $k_E = 35$.
Chú ý: Hãy viết chữ ký dưới dạng (r,s) không có dấu cách ở giữa.


Đáp án ghi trong nguồn (hệ thống chấm): (40,94)

**Câu 22**

Ta xem xét sơ đồ chữ ký ElGamal. Bạn có khoá bí mật của Bob $sk = d = (67)$ và khoá công khai tương ứng $pk = (p, g, g^d) = (97, 23, 15)$. Hãy tính chữ ký Elgamal $(r, s)$ cho thông điệp $m = 27$ và khoá tạm thời $k_E = 35$.
Chú ý: Hãy viết chữ ký dưới dạng (r,s) không có dấu cách ở giữa.


Đáp án ghi trong nguồn (hệ thống chấm): (40,1)

![is-exam-ck20211 trang 7](../assets/is-exam-ck20211/p0007.webp)

## Trang 8
<a id="p8"></a>

**Câu 23**

Cho sơ đồ chữ ký RSA (không kết hợp với hàm băm) với khoá công khai $(n = 9797, e = 7)$, những chữ ký nào dưới đây là hợp lệ?

- A. (m = 4706, σ = 1683)
- B. (m = 2015, σ = 7102)
- C. (m = 2600, σ = 7912)
- D. (m = 1894, σ = 1629)

Đáp án ghi trong nguồn (hệ thống chấm): A,B,C,D

**Câu 24**

Cho sơ đồ chữ ký RSA (không kết hợp với hàm băm) với khoá công khai $(n = 9797, e = 7)$, những chữ ký nào dưới đây là hợp lệ?

- A. (m = 2600, σ = 8502)
- B. (m = 2015, σ = 7103)
- C. (m = 1894, σ = 1629)
- D. (m = 4706, σ = 1683)

Đáp án ghi trong nguồn (hệ thống chấm): A,B,C,D

**Câu 25**

Ta xem xét sơ đồ chữ ký ElGamal. Bạn có khoá bí mật của Bob $sk = d = (67)$ và khoá công khai tương ứng $pk = (p, g, g^d) = (97, 23, 15)$. Hãy tính chữ ký Elgamal $(r, s)$ cho thông điệp $m = 20$ và khoá tạm thời $k_E = 35$.
Chú ý: Hãy viết chữ ký dưới dạng (r,s) không có dấu cách ở giữa.


Đáp án ghi trong nguồn (hệ thống chấm): (40,20)

![is-exam-ck20211 trang 8](../assets/is-exam-ck20211/p0008.webp)

## Trang 9
<a id="p9"></a>

**Câu 26**

Giả sử bạn biết mã hóa của thông điệp "gui duc 100d" dùng one time pad encryption là 6c73d5240a948c86981bc294 (bản rõ ở dạng mã ASCII 8-bit và bản mã được viết ở dạng hexa). Bản mã của thông điệp "gui duc 221d" với cùng khóa OTP là gì?
Chú ý: bạn chỉ điền mã ASCII 8-bit của bản mã ở dạng hexa.


Đáp án ghi trong nguồn (hệ thống chấm): 6c73d5240a948c869b19c394

**Câu 27** (cùng nội dung với `is-exam-gk20222:12`)

Giả sử bạn biết mã hóa của thông điệp "gui duc 100d" dùng one time pad encryption là 6c73d5240a948c86981bc294 (bản rõ ở dạng mã ASCII 8-bit và bản mã được viết ở dạng hexa). Bản mã của thông điệp "gui duc 321d" với cùng khóa OTP là gì?
Chú ý: bạn chỉ điền mã ASCII 8-bit của bản mã ở dạng hexa.


Đáp án ghi trong nguồn: 6c73d5240a948c869a19c394 (hệ thống chấm)

**Câu 28**

Giả sử bạn biết mã hóa của thông điệp "gui duc 100d" dùng one time pad encryption là 6c73d5240a948c86981bc294 (bản rõ ở dạng mã ASCII 8-bit và bản mã được viết ở dạng hexa). Bản mã của thông điệp "gui duc 323d" với cùng khóa OTP là gì?
Chú ý: bạn chỉ điền mã ASCII 8-bit của bản mã ở dạng hexa.


Đáp án ghi trong nguồn (hệ thống chấm): 6c73d5240a948c869a19c194

**Câu 29**

Giả sử bạn biết mã hóa của thông điệp "gui duc 100d" dùng one time pad encryption là 6c73d5240a948c86981bc294 (bản rõ ở dạng mã ASCII 8-bit và bản mã được viết ở dạng hexa). Bản mã của thông điệp "gui duc 211d" với cùng khóa OTP là gì?
Chú ý: bạn chỉ điền mã ASCII 8-bit của bản mã ở dạng hexa.


Đáp án ghi trong nguồn (hệ thống chấm): 6c73d5240a948c869b1ac394

![is-exam-ck20211 trang 9](../assets/is-exam-ck20211/p0009.webp)

## Trang 10
<a id="p10"></a>

**Câu 30**

Giả sử bạn biết mã hóa của thông điệp "gui duc 100d" dùng one time pad encryption là 6c73d5240a948c86981bc294 (bản rõ ở dạng mã ASCII 8-bit và bản mã được viết ở dạng hexa). Bản mã của thông điệp "gui duc 333d" với cùng khóa OTP là gì?
Chú ý: bạn chỉ điền mã ASCII 8-bit của bản mã ở dạng hexa.


Đáp án ghi trong nguồn (hệ thống chấm): 6c73d5240a948c869a18c194

**Câu 31**

Xét hệ mã khối BkExam chuyên dùng cho việc thi học kỳ. BkExam sử dụng các chữ cái để mã hoá. Hàm mã hoá BkExam với khoá cụ thể $K$ được cho bởi bảng sau (A ứng với 0, …, Z ứng với 25):
| m | A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | P | K | X | C | Y | W | R | S | E | J | U | D | G |
| m | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | O | Z | A | T | N | M | V | F | H | L | I | B | Q |
Do phép toán $\oplus$ không định nghĩa trên tập $\{A,\ldots,Z\}$, ta thay thế nó với phép cộng theo modun 26 (ví dụ, $C \oplus D = F$ và $Y \oplus C = A$).
Bản mã của thông điệp "XE" dùng CBC mode với IV = S là gì? Chú ý: Bạn phải viết cả IV vào bản mã.


Đáp án ghi trong nguồn (hệ thống chấm): SAY

**Câu 32**

Xét hệ mã khối BkExam chuyên dùng cho việc thi học kỳ. BkExam sử dụng các chữ cái để mã hoá. Hàm mã hoá BkExam với khoá cụ thể $K$ được cho bởi bảng sau (A ứng với 0, …, Z ứng với 25):
| m | A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | P | K | X | C | Y | W | R | S | E | J | U | D | G |
| m | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | O | Z | A | T | N | M | V | F | H | L | I | B | Q |
Bản rõ tương ứng với bản mã "VZE" dùng ECB mode là gì?


Đáp án ghi trong nguồn (hệ thống chấm): TOI

![is-exam-ck20211 trang 10](../assets/is-exam-ck20211/p0010.webp)

## Trang 11
<a id="p11"></a>

**Câu 33**

Xét hệ mã khối BkExam chuyên dùng cho việc thi học kỳ. BkExam sử dụng các chữ cái để mã hoá. Hàm mã hoá BkExam với khoá cụ thể $K$ được cho bởi bảng sau (A ứng với 0, …, Z ứng với 25):
| m | A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | P | K | X | C | Y | W | R | S | E | J | U | D | G |
| m | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | O | Z | A | T | N | M | V | F | H | L | I | B | Q |
Do phép toán $\oplus$ không định nghĩa trên tập $\{A,\ldots,Z\}$, ta thay thế nó với phép cộng theo modun 26 (ví dụ, $C \oplus D = F$ và $Y \oplus C = A$).
Bản rõ tương ứng với bản mã "SAI" dùng CBC mode là gì? Chú ý: Ký tự đầu tiên của bản mã (ký tự S) là IV.


Đáp án ghi trong nguồn (hệ thống chấm): XX

**Câu 34**

Xét hệ mã khối BkExam chuyên dùng cho việc thi học kỳ. BkExam sử dụng các chữ cái để mã hoá. Hàm mã hoá BkExam với khoá cụ thể $K$ được cho bởi bảng sau (A ứng với 0, …, Z ứng với 25):
| m | A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | P | K | X | C | Y | W | R | S | E | J | U | D | G |
| m | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | O | Z | A | T | N | M | V | F | H | L | I | B | Q |
Bản mã của thông điệp "DVKDQVXQNX" dùng ECB mode là gì?


Đáp án ghi trong nguồn (hệ thống chấm): CHUCTHITOI

**Câu 35** (cùng nội dung với `is-exam-gk20222:06`)

Hãy tính logarit rời rạc của 5 cơ sở 2 trong $\mathbb{Z}_{13}^*$.


Đáp án ghi trong nguồn: 9 (hệ thống chấm)

**Câu 36**

Hãy dùng thuật toán tính luỹ thừa nhanh để tính $770^{190401} \bmod 11413$ biết rằng $11413 = (101 \times 113)$.


Đáp án ghi trong nguồn (hệ thống chấm): 770

![is-exam-ck20211 trang 11](../assets/is-exam-ck20211/p0011.webp)

## Trang 12
<a id="p12"></a>

**Câu 37**

Hãy dùng thuật toán tính luỹ thừa nhanh để tính $779^{168001} \bmod 11413$ biết rằng $11413 = (101 \times 113)$.


Đáp án ghi trong nguồn (hệ thống chấm): 779

**Câu 38**

Hãy dùng thuật toán tính luỹ thừa nhanh để tính $779^{179201} \bmod 11413$ biết rằng $11413 = (101 \times 113)$.


Đáp án ghi trong nguồn (hệ thống chấm): 779

**Câu 39** (cùng nội dung với `is-exam-gk20222:07`)

Xét G là một nhóm cyclic cấp q và g là một phần tử sinh. Giả sử rằng bài toán logarit rời rạc là khó trong G. Những bài toán nào dưới đây cũng là khó trong G?

- A. Lấy ngẫu nhiên $y \in G$, tìm x sao cho $g^x = y$
- B. Lấy ngẫu nhiên hai giá trị $x \in \mathbb{Z}_q$ và $y \in G$, tính $y^x \cdot g$
- C. Lấy ngẫu nhiên $x \in \mathbb{Z}_q$, tìm y sao cho $g^x = y$
- D. Tìm x và y sao cho $g^x = y$.

Đáp án ghi trong nguồn: lấy ngẫu nhiên y, tìm x sao cho g^x = y (hệ thống chấm)

**Câu 40**

Hãy tính logarit rời rạc của 7 với cơ sở 2 trong $\mathbb{Z}_{13}^*$.


Đáp án ghi trong nguồn (hệ thống chấm): 11

![is-exam-ck20211 trang 12](../assets/is-exam-ck20211/p0012.webp)

## Trang 13
<a id="p13"></a>

**Câu 41**

Hãy dùng thuật toán Euclid mở rộng để tính $22^{-1} \bmod 113$.


Đáp án ghi trong nguồn (hệ thống chấm): 36

![is-exam-ck20211 trang 13](../assets/is-exam-ck20211/p0013.webp)
