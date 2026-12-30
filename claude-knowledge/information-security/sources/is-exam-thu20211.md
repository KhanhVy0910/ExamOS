# An toàn thông tin - thi thử kì 20211.pdf

- doc_id: `is-exam-thu20211`
- nguồn: `information-security/past-exams/cuối kì/An toàn thông tin - thi thử kì 20211.pdf`
- loại: exam
- số trang: 10
- origin: transcribed (chép từ ảnh trang; ảnh trang đi kèm là bản đối chiếu)

## Trang 1
<a id="p1"></a>

**Câu 01**

Hãy dùng thuật toán tính luỹ thừa nhanh để tính $779^{279998} \bmod 11413$ biết rằng $11413 = (101 \times 113)$.


**Câu 02** (cùng nội dung với `is-exam-ck20211:21`)

Ta xem xét sơ đồ chữ ký ElGamal. Bạn có khoá bí mật của Bob $sk = d = (67)$ và khoá công khai tương ứng $pk = (p, g, g^d) = (97, 23, 15)$. Hãy tính chữ ký Elgamal $(r, s)$ cho thông điệp $m = 18$ và khoá tạm thời $k_E = 35$.
Chú ý: Hãy viết chữ ký dưới dạng (r,s) không có dấu cách ở giữa.


**Câu 03** (cùng nội dung với `is-exam-ck20211:10`)

Xét sơ đồ mã hoá RSA được cài đặt các tham số $p = 13$ và $q = 11$. Khoá công khai là $e = 7$. Ta cần giải mã bản mã $y = 3$. Ta giải mã được bản rõ $x$ bằng bao nhiêu?


**Câu 04**

Xét đường cong Elliptic $E: y^2 = x^3 + 2x + 2 \bmod 17$. Để tiện cho việc tính toán, các điểm là bội của phần tử sinh (5,1) được liệt kê trong Bảng dưới đây.
| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| k·G | (5,1) | (6,3) | (10,6) | (3,1) | (9,16) | (16,13) | (0,6) | (13,7) | (7,6) | (7,11) |
| k | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|
| k·G | (13,10) | (0,11) | (16,4) | (9,1) | (3,16) | (10,11) | (6,14) | (5,16) | O |
Xét điểm $P = (13,10)$. Hãy tính điểm $Q = 312 \cdot P$.
Chú ý: Hãy viết đáp án dưới dạng (p,q), không có dấu cách ở giữa.


**Câu 05**

Xét $\mathbb{Z}_{19}^*$ là một nhóm cyclic với 3 là một phần tử sinh. Hãy tính giá trị $\mathrm{DH}_3(11, 8)$ trong nhóm này.

![is-exam-thu20211 trang 1](../assets/is-exam-thu20211/p0001.webp)

## Trang 2
<a id="p2"></a>

**Câu 06**

Xét hệ mã khối BkExam chuyên dùng cho việc thi học kỳ. BkExam sử dụng các chữ cái để mã hoá. Hàm mã hoá BkExam với khoá cụ thể $K$ được cho bởi bảng sau (A ứng với 0, …, Z ứng với 25):
| m | A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | P | K | X | C | Y | W | R | S | E | J | U | D | G |
| m | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | O | Z | A | T | N | M | V | F | H | L | I | B | Q |
Do phép toán $\oplus$ không định nghĩa trên tập $\{A,\ldots,Z\}$, ta thay thế nó với phép cộng theo modun 26 (ví dụ, $C \oplus D = F$ và $Y \oplus C = A$).
Bản mã của thông điệp "XX" dùng CBC mode với IV = S là gì? Chú ý: Bạn phải viết cả IV vào bản mã.


**Câu 07** (cùng nội dung với `is-exam-gk20222:04`)

Những phần tử nào dưới đây là phần tử sinh của $\mathbb{Z}_{17}^*$?

- A. 2, ⟨2⟩ = {1,2,4,8,16,15,13,9,1,2,4,8,16,15,13,9}
- B. 3, ⟨3⟩ = {1,3,9,10,13,5,15,11,16,14,8,7,4,12,2,6}
- C. 5, ⟨5⟩ = {1,5,8,6,13,14,2,10,16,12,9,11,4,3,15,7}
- D. 7, ⟨7⟩ = {1,7,15,3,4,11,9,12,16,10,2,14,13,6,8,5}
- E. 6, ⟨6⟩ = {1,6,2,12,4,7,8,14,16,11,15,5,13,10,9,3}

**Câu 08**

Xét hệ mã khối BkExam chuyên dùng cho việc thi học kỳ. BkExam sử dụng các chữ cái để mã hoá. Hàm mã hoá BkExam với khoá cụ thể $K$ được cho bởi bảng sau (A ứng với 0, …, Z ứng với 25):
| m | A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | P | K | X | C | Y | W | R | S | E | J | U | D | G |
| m | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | O | Z | A | T | N | M | V | F | H | L | I | B | Q |
Bản mã của thông điệp "DVKDQVXQNQ" dùng ECB mode là gì?


**Câu 09**

Cho sơ đồ chữ ký RSA (không kết hợp với hàm băm) với khoá công khai $(n = 9797, e = 3)$, những chữ ký nào dưới đây là hợp lệ?

- A. (m = 2015, σ = 1695)
- B. (m = 4706, σ = 1683)
- C. (m = 1894, σ = 1629)
- D. (m = 2600, σ = 8502)

**Câu 10** (cùng nội dung với `is-exam-ck20211:25`)

Ta xem xét sơ đồ chữ ký ElGamal. Bạn có khoá bí mật của Bob $sk = d = (67)$ và khoá công khai tương ứng $pk = (p, g, g^d) = (97, 23, 15)$. Hãy tính chữ ký Elgamal $(r, s)$ cho thông điệp $m = 20$ và khoá tạm thời $k_E = 35$.
Chú ý: Hãy viết chữ ký dưới dạng (r,s) không có dấu cách ở giữa.

![is-exam-thu20211 trang 2](../assets/is-exam-thu20211/p0002.webp)

## Trang 3
<a id="p3"></a>

**Câu 11** (cùng nội dung với `is-exam-ck20211:01`)

Hệ mật mã khoá đối xứng có

- A. khoá mã hoá và khoá giải mã giống nhau.
- B. khoá công khai để mã hoá và khoá bí mật để giải mã.
- C. hai khoá khác nhau.
- D. khoá bí mật để mã hoá và khoá công khai để giải mã.

**Câu 12** (cùng nội dung với `is-exam-ck20211:06`)

Xét sơ đồ mã hoá RSA được cài đặt các tham số $p = 11$ và $q = 13$. Khoá công khai là $e = 7$. Ta cần giải mã bản mã $y = 2$. Ta giải mã được bản rõ $x$ bằng bao nhiêu?


**Câu 13**

Ta xem xét sơ đồ chữ ký ElGamal. Bạn có khoá bí mật của Bob $sk = d = (67)$ và khoá công khai tương ứng $pk = (p, g, g^d) = (97, 23, 15)$. Hãy tính chữ ký Elgamal $(r, s)$ cho thông điệp $m = 21$ và khoá tạm thời $k_E = 35$.
Chú ý: Hãy viết chữ ký dưới dạng (r,s) không có dấu cách ở giữa.


**Câu 14**

Xét sơ đồ mã hoá RSA được cài đặt các tham số $p = 13$ và $q = 11$. Khoá công khai là $e = 7$. Ta cần giải mã bản mã $y = 10$. Ta giải mã được bản rõ $x$ bằng bao nhiêu?


**Câu 15**

Hãy tính logarit rời rạc của 10 với cơ sở 2 trong $\mathbb{Z}_{13}^*$.


**Câu 16** (cùng nội dung với `is-exam-ck20211:22`)

Ta xem xét sơ đồ chữ ký ElGamal. Bạn có khoá bí mật của Bob $sk = d = (67)$ và khoá công khai tương ứng $pk = (p, g, g^d) = (97, 23, 15)$. Hãy tính chữ ký Elgamal $(r, s)$ cho thông điệp $m = 27$ và khoá tạm thời $k_E = 35$.
Chú ý: Hãy viết chữ ký dưới dạng (r,s) không có dấu cách ở giữa.

![is-exam-thu20211 trang 3](../assets/is-exam-thu20211/p0003.webp)

## Trang 4
<a id="p4"></a>

**Câu 17**

Cho sơ đồ chữ ký RSA (không kết hợp với hàm băm) với khoá công khai $(n = 9797, e = 3)$, những chữ ký nào dưới đây là hợp lệ?

- A. (m = 3310, σ = 1874)
- B. (m = 3964, σ = 1871)
- C. (m = 9067, σ = 1870)
- D. (m = 5078, σ = 1873)

**Câu 18**

Xét $\mathbb{Z}_{19}^*$ là một nhóm cyclic với 3 là một phần tử sinh. Hãy tính giá trị $\mathrm{DH}_3(2, 4)$ trong nhóm này.


**Câu 19**

Hãy tính logarit rời rạc của 9 với cơ sở 2 trong $\mathbb{Z}_{13}^*$.


**Câu 20**

Cho sơ đồ chữ ký RSA (không kết hợp với hàm băm) với khoá công khai $(n = 9797, e = 3)$, những chữ ký nào dưới đây là hợp lệ?

- A. (m = 6006, σ = 1869)
- B. (m = 8987, σ = 1872)
- C. (m = 6022, σ = 1868)
- D. (m = 6549, σ = 1867)

**Câu 21** (cùng nội dung với `is-exam-ck20211:02`)

Những thành phần mật mã nào dưới đây nhằm giữ bí mật cho thông điệp?

- A. Hệ mật mã khoá công khai
- B. Hàm băm
- C. Sơ đồ chữ ký số
- D. Hệ mật mã khoá đối xứng
- E. Mã xác thực thông điệp

![is-exam-thu20211 trang 4](../assets/is-exam-thu20211/p0004.webp)

## Trang 5
<a id="p5"></a>

**Câu 22**

Giả sử bạn biết mã hóa của thông điệp "gui duc 100d" dùng one time pad encryption là 6c73d5240a948c86981bc294 (bản rõ ở dạng mã ASCII 8-bit và bản mã được viết ở dạng hexa). Bản mã của thông điệp "gui duc 010d" với cùng khóa OTP là gì?
Chú ý: bạn chỉ điền mã ASCII 8-bit của bản mã ở dạng hexa.


**Câu 23**

Hãy dùng thuật toán tính luỹ thừa nhanh để tính $779^{280001} \bmod 11413$ biết rằng $11413 = (101 \times 113)$.


**Câu 24**

Xét sơ đồ mã hoá RSA được cài đặt các tham số $p = 11$ và $q = 13$. Khoá công khai là $e = 7$. Ta cần giải mã bản mã $y = 5$. Ta giải mã được bản rõ $x$ bằng bao nhiêu?


**Câu 25**

Hãy tính logarit rời rạc của 11 với cơ sở 2 trong $\mathbb{Z}_{13}^*$.


**Câu 26** (cùng nội dung với `is-exam-thu20211:22`)

Giả sử bạn biết mã hóa của thông điệp "gui duc 100d" dùng one time pad encryption là 6c73d5240a948c86981bc294 (bản rõ ở dạng mã ASCII 8-bit và bản mã được viết ở dạng hexa). Bản mã của thông điệp "gui duc 010d" với cùng khóa OTP là gì?
Chú ý: bạn chỉ điền mã ASCII 8-bit của bản mã ở dạng hexa.

![is-exam-thu20211 trang 5](../assets/is-exam-thu20211/p0005.webp)

## Trang 6
<a id="p6"></a>

**Câu 27**

Cho sơ đồ chữ ký RSA (không kết hợp với hàm băm) với khoá công khai $(n = 9797, e = 3)$, những chữ ký nào dưới đây là hợp lệ?

- A. (m = 8481, σ = 1866)
- B. (m = 8966, σ = 1672)
- C. (m = 6022, σ = 1898)
- D. (m = 6549, σ = 1967)

**Câu 28**

Cho sơ đồ chữ ký RSA (không kết hợp với hàm băm) với khoá công khai $(n = 9797, e = 3)$, những chữ ký nào dưới đây là hợp lệ?

- A. (m = 3310, σ = 1274)
- B. (m = 5078, σ = 1973)
- C. (m = 3134, σ = 1871)
- D. (m = 9207, σ = 1870)

**Câu 29** (cùng nội dung với `is-exam-ck20211:13`)

Giả sử có $n+1$ bên, gọi là $B, A_1, \ldots, A_n$, muốn có một khóa chung cho cả nhóm. Họ muốn có một giao thức sao cho mọi người đều có chung một khóa bí mật, nhưng kẻ nghe lén dù thấy được toàn bộ quá trình trao đổi vẫn không xác định được $k$.
Các bên thống nhất một nhóm $G$ có cấp nguyên tố $q$ với phần tử sinh $g$ và dùng giao thức sau đây:
- Mỗi bên $A_i$ chọn một số ngẫu nhiên $a_i$ thuộc $\{1,\ldots,q\}$ và gửi cho Bên $B$ giá trị $X_i \leftarrow g^{a_i}$.
- Bên $B$ sinh một số ngẫu nhiên $b$ thuộc $\{1,\ldots,q\}$ và trả lại bên $A_i$ thông điệp $Y_i \leftarrow X_i^b$.
Khóa cuối cùng của nhóm là $g^b$. Rõ ràng Bên $B$ có thể tính được khóa này. Các bên $A_i$ tính khóa này như thế nào?

- A. Bên $A_i$ tính $g^b$ bằng $Y_i^{a_i}$
- B. Bên $A_i$ tính $g^b$ bằng $Y_i^{1/a_i}$
- C. Bên $A_i$ tính $g^b$ bằng $Y_i^{-1/a_i}$
- D. Bên $A_i$ tính $g^b$ bằng $Y_i^{-a_i}$

![is-exam-thu20211 trang 6](../assets/is-exam-thu20211/p0006.webp)

## Trang 7
<a id="p7"></a>

**Câu 30**

Xét đường cong Elliptic $E: y^2 = x^3 + 2x + 2 \bmod 17$. Để tiện cho việc tính toán, các điểm là bội của phần tử sinh (5,1) được liệt kê trong Bảng dưới đây.
| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| k·G | (5,1) | (6,3) | (10,6) | (3,1) | (9,16) | (16,13) | (0,6) | (13,7) | (7,6) | (7,11) |
| k | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|
| k·G | (13,10) | (0,11) | (16,4) | (9,1) | (3,16) | (10,11) | (6,14) | (5,16) | O |
Xét điểm $P = (13,10)$. Alice và Bob sẽ thiết lập khoá chia sẻ dùng giao thức Diffie-Hellman trên đường cong $E$. Cụ thể, Alice sẽ thực hiện:
- Chọn giá trị $a$ và tính điểm $aP = (3,16)$ cho Bob;
- Nhận được điểm $bP = (16,13)$ từ Bob.
Hãy tính khoá chia sẻ $abP$ giữa Alice và Bob.
Chú ý: Hãy viết đáp án dưới dạng (p,q), không có dấu cách ở giữa.


**Câu 31**

Cho sơ đồ chữ ký RSA (không kết hợp với hàm băm) với khoá công khai $(n = 9797, e = 3)$, những chữ ký nào dưới đây là hợp lệ?

- A. (m = 4706, σ = 1673)
- B. (m = 1829, σ = 1629)
- C. (m = 2630, σ = 8502)
- D. (m = 2015, σ = 1865)

**Câu 32**

Xét đường cong Elliptic $E: y^2 = x^3 + 2x + 2 \bmod 17$. Để tiện cho việc tính toán, các điểm là bội của phần tử sinh (5,1) được liệt kê trong Bảng dưới đây.
| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| k·G | (5,1) | (6,3) | (10,6) | (3,1) | (9,16) | (16,13) | (0,6) | (13,7) | (7,6) | (7,11) |
| k | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|
| k·G | (13,10) | (0,11) | (16,4) | (9,1) | (3,16) | (10,11) | (6,14) | (5,16) | O |
Xét điểm $P = (13,10)$. Alice và Bob sẽ thiết lập khoá chia sẻ dùng giao thức Diffie-Hellman trên đường cong $E$. Cụ thể, Alice sẽ thực hiện:
- Chọn giá trị $a$ và tính điểm $aP = (7,6)$ cho Bob;
- Nhận được điểm $bP = (16,13)$ từ Bob.
Hãy tính khoá chia sẻ $abP$ giữa Alice và Bob.
Chú ý: Hãy viết đáp án dưới dạng (p,q), không có dấu cách ở giữa.

![is-exam-thu20211 trang 7](../assets/is-exam-thu20211/p0007.webp)

## Trang 8
<a id="p8"></a>

**Câu 33** (cùng nội dung với `is-exam-ck20211:10`)

Xét sơ đồ mã hoá RSA được cài đặt các tham số $p = 13$ và $q = 11$. Khoá công khai là $e = 7$. Ta cần giải mã bản mã $y = 3$. Ta giải mã được bản rõ $x$ bằng bao nhiêu?


**Câu 34**

Hãy dùng thuật toán Euclid mở rộng để tính $17^{-1} \bmod 113$.


**Câu 35**

Xét $\mathbb{Z}_{19}^*$ là một nhóm cyclic với 3 là một phần tử sinh. Hãy tính giá trị $\mathrm{DH}_3(7, 17)$ trong nhóm này.


**Câu 36** (cùng nội dung với `is-exam-ck20222:07`)

Hệ mật mã khóa công khai có

- A. khoá mã hoá và khoá giải mã giống nhau.
- B. khoá công khai để mã hoá và khoá bí mật để giải mã.
- C. khoá bí mật để mã hoá và khoá công khai để giải mã.
- D. hai khoá khác nhau.

**Câu 37**

Hãy dùng thuật toán Euclid mở rộng để tính $15^{-1} \bmod 113$.

![is-exam-thu20211 trang 8](../assets/is-exam-thu20211/p0008.webp)

## Trang 9
<a id="p9"></a>

**Câu 38**

Cho sơ đồ chữ ký RSA (không kết hợp với hàm băm) với khoá công khai $(n = 9797, e = 3)$, những chữ ký nào dưới đây là hợp lệ?

- A. (m = 8287, σ = 1872)
- B. (m = 6906, σ = 1869)
- C. (m = 3934, σ = 1871)
- D. (m = 9007, σ = 1870)

**Câu 39**

Ta xem xét sơ đồ chữ ký ElGamal. Bạn có khoá bí mật của Bob $sk = d = (67)$ và khoá công khai tương ứng $pk = (p, g, g^d) = (97, 23, 15)$. Hãy tính chữ ký Elgamal $(r, s)$ cho thông điệp $m = 19$ và khoá tạm thời $k_E = 35$.
Chú ý: Hãy viết chữ ký dưới dạng (r,s) không có dấu cách ở giữa.


**Câu 40**

Xét đường cong Elliptic $E: y^2 = x^3 + 2x + 2 \bmod 17$. Để tiện cho việc tính toán, các điểm là bội của phần tử sinh (5,1) được liệt kê trong Bảng dưới đây.
| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| k·G | (5,1) | (6,3) | (10,6) | (3,1) | (9,16) | (16,13) | (0,6) | (13,7) | (7,6) | (7,11) |
| k | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|
| k·G | (13,10) | (0,11) | (16,4) | (9,1) | (3,16) | (10,11) | (6,14) | (5,16) | O |
Xét điểm $P = (13,10)$. Alice và Bob sẽ thiết lập khoá chia sẻ dùng giao thức Diffie-Hellman trên đường cong $E$. Cụ thể, Alice sẽ thực hiện:
- Chọn giá trị $a$ và tính điểm $aP = (6,14)$ cho Bob;
- Nhận được điểm $bP = (16,13)$ từ Bob.
Hãy tính khoá chia sẻ $abP$ giữa Alice và Bob.
Chú ý: Hãy viết đáp án dưới dạng (p,q), không có dấu cách ở giữa.


**Câu 41**

Giả sử bạn biết mã hóa của thông điệp "gui duc 100d" dùng one time pad encryption là 6c73d5240a948c86981bc294 (bản rõ ở dạng mã ASCII 8-bit và bản mã được viết ở dạng hexa). Bản mã của thông điệp "gui duc 111d" với cùng khóa OTP là gì?
Chú ý: bạn chỉ điền mã ASCII 8-bit của bản mã ở dạng hexa.

![is-exam-thu20211 trang 9](../assets/is-exam-thu20211/p0009.webp)

## Trang 10
<a id="p10"></a>

**Câu 42**

Hãy dùng thuật toán Euclid mở rộng để tính $16^{-1} \bmod 113$.


**Câu 43** (cùng nội dung với `is-exam-ck20222:19`)

Xét $G$ là một nhóm cyclic (còn gọi là nhóm vòng) cấp $n$ và xét một biến thể sau đây của hệ mật mã ElGamal trong $G$:
- Hàm sinh khoá: chọn một phần tử sinh ngẫu nhiên $g$ trong $G$ và một số ngẫu nhiên $x$ trong $\mathbb{Z}_n$. Output $pk = (g, h = g^x)$ và $sk = (g, x)$.
- Hàm mã hoá $E(pk, m \in G)$: chọn một số ngẫu nhiên $r$ trong $\mathbb{Z}_n$ và output $(g^r, m \cdot h^r)$.
- Hàm giải mã $D(sk, (c_0, c_1))$: output $c_1 / c_0^x$.
Biến thể ElGamal này không an toàn trước tấn công chọn bản mã vì ta có thể dễ dàng tính toán trên bản mã. Có nghĩa rằng, xét $(c_0, c_1)$ là output của $E(pk, m_0)$ và xét $(c_2, c_3)$ là output của $E(pk, m_1)$. Khi đó, cho hai bản mã này, ta có thể dễ dàng xây dựng được bản mã của $m_0 \cdot m_1$ như sau:

- A. $(c_0 \cdot c_3, c_1 \cdot c_2)$ là mã hoá của $m_0 \cdot m_1$.
- B. $(c_0 \cdot c_2, c_1 \cdot c_3)$ là mã hoá của $m_0 \cdot m_1$.
- C. $(c_0 / c_3, c_1 / c_2)$ là mã hoá của $m_0 \cdot m_1$.
- D. $(c_0 + c_2, c_1 + c_3)$ là mã hoá của $m_0 \cdot m_1$.

**Câu 44**

Trong hệ mật RSA chuẩn, modun $N$ là tích của hai số nguyên tố phân biệt. Giả sử ta chọn modun sao cho nó là tích của ba số nguyên tố, tức là $N = pqr$. Cho số mũ $e$ nguyên tố cùng nhau với $\varphi(N)$ ta có thể tính khoá bí mật $d = e^{-1} \bmod \varphi(N)$. Khoá công khai $(N, e)$ và khoá bí mật $(N, d)$ vẫn giống như trước đây. Giá trị $\varphi(N)$ là gì khi $N$ là tích của ba số nguyên tố?

- A. $\varphi(N) = (p-1)(q-1)(r-1)$
- B. $\varphi(N) = (p-1)(q-1)$
- C. $\varphi(N) = (p-1)(q-1)(r+1)$
- D. $\varphi(N) = (p-1)(q-1)r$

**Câu 45**

Hãy dùng thuật toán tính luỹ thừa nhanh để tính $779^{279997} \bmod 11413$ biết rằng $11413 = (101 \times 113)$.

![is-exam-thu20211 trang 10](../assets/is-exam-thu20211/p0010.webp)
