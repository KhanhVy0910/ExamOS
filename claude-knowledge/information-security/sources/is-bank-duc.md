# An toàn thông tin - ôn tập thầy Đức.pdf

- doc_id: `is-bank-duc`
- nguồn: `information-security/past-exams/cuối kì/An toàn thông tin - ôn tập thầy Đức.pdf`
- loại: question-bank
- số trang: 10
- origin: transcribed (chép từ ảnh trang; ảnh trang đi kèm là bản đối chiếu)

## Trang 1
<a id="p1"></a>

**Câu 1.1** (cùng nội dung với `is-exam-ck20211:01`)

Hệ mật mã khoá đối xứng có

- A. khoá mã hoá và khoá giải mã giống nhau.
- B. khoá công khai để mã hoá và khoá bí mật để giải mã.
- C. hai khoá khác nhau.
- D. khoá bí mật để mã hoá và khoá công khai để giải mã.

**Câu 1.2** (cùng nội dung với `is-exam-ck20211:01`)

Hệ mật mã khoá đối xứng có

- A. khoá mã hoá và khoá giải mã giống nhau.
- B. khoá công khai để mã hoá và khoá bí mật để giải mã.
- C. hai khoá khác nhau.
- D. khoá bí mật để mã hoá và khoá công khai để giải mã.

**Câu 1.3**

Đầu ra của hàm băm mật mã

- A. có thể dễ dàng tính được bởi kẻ tấn công.
- B. là dãy bit độ dài thay đổi.
- C. là dãy bit độ dài cố định.
- D. không thể tính được bởi kẻ tấn công.

**Câu 1.4**

Trong các sơ đồ chữ ký số, giá trị băm của thông điệp thường được mã hoá dùng

- A. khoá công khai của người dùng
- B. mật khẩu của người dùng.
- C. khoá bí mật của người dùng
- D. khoá phiên

![is-bank-duc trang 1](../assets/is-bank-duc/p0001.webp)

## Trang 2
<a id="p2"></a>

**Câu 2.1**

Giả sử bạn biết mã hóa của thông điệp "attack at vn" dùng one time pad encryption là 6c73d5240a948c86981bc294 (bản rõ ở dạng mã ASCII 8-bit và bản mã được viết ở dạng hexa). Bản mã của thông điệp "attack at us" với cùng khóa OTP là gì?
Chú ý: bạn chỉ điền mã ASCII 8-bit của bản mã ở dạng hexa.

![is-bank-duc trang 2](../assets/is-bank-duc/p0002.webp)

## Trang 3
<a id="p3"></a>

**Câu 3.1**

Xét hệ mã khối BkExam chuyên dùng cho việc thi học kỳ. BkExam sử dụng các chữ cái để mã hoá. Hàm mã hoá BkExam với khoá cụ thể $K$ được cho bởi bảng sau (A ứng với 0, …, Z ứng với 25):
| m | A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | P | K | X | C | Y | W | R | S | E | J | U | D | G |
| m | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | O | Z | A | T | N | M | V | F | H | L | I | B | Q |
Bản mã của thông điệp "ANTOAN" dùng ECB mode là gì?


**Câu 3.2**

Xét hệ mã khối BkExam chuyên dùng cho việc thi học kỳ. BkExam sử dụng các chữ cái để mã hoá. Hàm mã hoá BkExam với khoá cụ thể $K$ được cho bởi bảng sau (A ứng với 0, …, Z ứng với 25):
| m | A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | P | K | X | C | Y | W | R | S | E | J | U | D | G |
| m | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | O | Z | A | T | N | M | V | F | H | L | I | B | Q |
Do phép toán $\oplus$ không định nghĩa trên tập $\{A,\ldots,Z\}$, ta thay thế nó với phép cộng theo modun 26 (ví dụ, $C \oplus D = F$ và $Y \oplus C = A$).
Bản mã của thông điệp "TT" dùng CBC mode với IV = C là gì? Chú ý: Bạn phải viết cả IV vào bản mã.

![is-bank-duc trang 3](../assets/is-bank-duc/p0003.webp)

## Trang 4
<a id="p4"></a>

**Câu 4.1**

Những phần tử nào dưới đây là phần tử sinh của $\mathbb{Z}_{13}^*$?

- A. 2
- B. 9
- C. 3
- D. 7
- E. 5

**Câu 4.2**

Hãy dùng thuật toán Euclid mở rộng để tính $15^{-1} \bmod 799$.


**Câu 4.3** (cùng nội dung với `is-exam-thu20211:23`)

Hãy dùng thuật toán tính luỹ thừa nhanh để tính $779^{280001} \bmod 11413$ biết rằng $11413 = (101 \times 113)$.


**Câu 4.4** (cùng nội dung với `is-exam-gk20222:06`)

Hãy tính logarit rời rạc của 5 cơ sở 2 trong $\mathbb{Z}_{13}^*$.


**Câu 4.5** (cùng nội dung với `is-exam-gk20222:07`)

Xét G là một nhóm cyclic cấp q và g là một phần tử sinh. Giả sử rằng bài toán logarit rời rạc là khó trong G. Những bài toán nào dưới đây cũng là khó trong G?

- A. Lấy ngẫu nhiên $y \in G$, tìm x sao cho $g^x = y$
- B. Lấy ngẫu nhiên hai giá trị $x \in \mathbb{Z}_q$ và $y \in G$, tính $y^x \cdot g$
- C. Lấy ngẫu nhiên $x \in \mathbb{Z}_q$, tìm y sao cho $g^x = y$
- D. Tìm x và y sao cho $g^x = y$.

![is-bank-duc trang 4](../assets/is-bank-duc/p0004.webp)

## Trang 5
<a id="p5"></a>

**Câu 5.1** (cùng nội dung với `is-exam-gk20222:14`)

Xét sơ đồ mã hoá RSA với các tham số p = 31 và q = 37. Khoá công khai là e = 17. Ta cần giải mã bản mã y = 2. Bản rõ x tương ứng với bản mã y = 2 là gì?


**Câu 5.2** (cùng nội dung với `is-exam-gk20192:06`)

Trong các bài toán dưới đây, ta giả sử N là tích của hai số nguyên tố lớn p và q, và e nguyên tố cùng nhau với φ(N). Nếu bài toán RSA là khó, vậy những bài toán nào dưới đây cũng khó? Hãy giải thích.

- A. Cho trước N, e, và lấy ngẫu nhiên $y \in \mathbb{Z}_N^*$, tìm x sao cho $x^e = y \bmod N$.
- B. Cho trước N và e, tìm x, y sao cho $x^e = y \bmod N$.
- C. Cho trước N và e, tìm x sao cho $x^e = 8 \bmod N$.
- D. Cho trước N, e, và lấy ngẫu nhiên $x \in \mathbb{Z}_N^*$, tìm y sao cho $x^e = y \bmod N$.

**Câu 5.3** (cùng nội dung với `is-exam-ck20222:09`)

Nhắc lại rằng hoán vị cửa sập RSA được định nghĩa trong nhóm $\mathbb{Z}_N^*$ với $N$ là tích của hai số nguyên tố lớn. Khóa công khai là $(N, e)$ và khóa bí mật là $(N, d)$ trong đó $d$ là nghịch đảo của $e$ trong $\mathbb{Z}_{\varphi(N)}^*$.
Giả sử trong thuật toán RSA, thay vì dùng hợp số $N$ bạn lại dùng số nguyên tố $p$. Trong trường hợp này, bằng những cách nào dưới đây người ta có thể tính được khóa bí mật $(N, d)$ từ khóa công khai $(N, e)$.

- A. $d \leftarrow -e \pmod p$.
- B. $d \leftarrow e^2 \pmod p$.
- C. $d \leftarrow e^{-1} \pmod p$.
- D. $d \leftarrow e^{-1} \pmod{p-1}$.

![is-bank-duc trang 5](../assets/is-bank-duc/p0005.webp)

## Trang 6
<a id="p6"></a>

**Câu 6.1**

Xét $\mathbb{Z}_{19}^*$ là một nhóm cyclic với 3 là một phần tử sinh. Hãy tính giá trị $\mathrm{DH}_3(7, 15)$ trong nhóm này.


**Câu 6.2** (cùng nội dung với `is-exam-ck20222:14`)

Giả sử ta sửa đổi giao thức Diffie-Hellman như sau. Alice vẫn tương tác như thông thường, tức là chọn số ngẫu nhiên $a$ trong $\{1,\ldots,p-1\}$ và gửi cho Bob $A \leftarrow g^a$. Bob, tuy vậy, chọn số ngẫu nhiên $b$ trong $\{1,\ldots,p-1\}$ và gửi cho Alice $B \leftarrow g^{1/b}$. Giá trị chia sẻ bí mật secret nào dưới đây họ có thể sinh và làm thế nào họ sinh được?

- A. secret = $g^{a/b}$. Alice tính giá trị secret bằng $B^a$ và Bob tính bằng $A^{1/b}$.
- B. secret = $g^{ab}$. Alice tính giá trị secret bằng $B^a$ và Bob tính bằng $A^b$.
- C. secret = $g^{a/b}$. Alice tính giá trị secret bằng $B^{1/b}$ và Bob tính bằng $A^a$.
- D. secret = $g^{ab}$. Alice tính giá trị secret bằng $B^{1/a}$ và Bob tính bằng $A^b$.

![is-bank-duc trang 6](../assets/is-bank-duc/p0006.webp)

## Trang 7
<a id="p7"></a>

**Câu 7.1**

Xét đường cong Elliptic $E: y^2 = x^3 + 2x + 2 \bmod 17$. Để tiện cho việc tính toán, các điểm là bội của phần tử sinh (5,1) được liệt kê trong Bảng dưới đây.
| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| k·G | (5,1) | (6,3) | (10,6) | (3,1) | (9,16) | (16,13) | (0,6) | (13,7) | (7,6) | (7,11) |
| k | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|
| k·G | (13,10) | (0,11) | (16,4) | (9,1) | (3,16) | (10,11) | (6,14) | (5,16) | O |
Xét điểm $P_1 = (13,10)$ và $P_2 = (6,14)$. Hãy tính điểm $Q = P_1 + P_2$.
Chú ý: Hãy viết đáp án dưới dạng (p,q), không có dấu cách ở giữa.


**Câu 7.2** (cùng nội dung với `is-exam-gk20192:05`)

Xét đường cong Elliptic $E: y^2 = x^3 + 2x + 2 \bmod 17$ và điểm $P = (13,10)$. Alice và Bob sẽ thiết lập khoá chia sẻ dùng giao thức Diffie-Hellman trên đường cong E. Cụ thể, Alice sẽ thực hiện:
- Chọn giá trị $a = 4$ và gửi điểm $aP$ cho Bob;
- Nhận được điểm $bP = (16,13)$ từ Bob.
Hãy tính khoá chia sẻ $abP$ giữa Alice và Bob.

![is-bank-duc trang 7](../assets/is-bank-duc/p0007.webp)

## Trang 8
<a id="p8"></a>

**Câu 8.1** (cùng nội dung với `is-exam-gk20222:17`)

Giả sử H và H′ là các hàm băm kháng xung đột. Những hàm băm H″ nào dưới đây là kháng xung đột. Chú ý: Phép toán ∥ ký hiệu phép ghép xâu.

- A. H″(x) = H(x) ∥ 0…0
- B. H″(x) = H(H′(x))
- C. H″(x) = H(x) ∥ H′(x)
- D. H″(x) = H(x) ⊕ H′(x).

![is-bank-duc trang 8](../assets/is-bank-duc/p0008.webp)

## Trang 9
<a id="p9"></a>

**Câu 9.1**

Xét một hệ MAC an toàn $(S, V)$ trên $(K, M, T)$ với $M = \{0,1\}^n$ và $T = \{0,1\}^{128}$ (cụ thể, không gian khóa là $K$, không gian thông điệp là $\{0,1\}^n$, và không gian tag là $\{0,1\}^{128}$). Những MAC nào dưới đây là MAC an toàn: (ở đây, ta dùng ký hiệu ∥ là ghép xâu).

- A. $S'(k,m) = S(k,m)[0,\ldots,126]$ và $V'(k,m,t) = [V(k,m,t \| 0)$ hoặc $V(k,m,t \| 1)]$ (cụ thể, $V'(k,m,t)$ outputs "1" nếu hoặc $t \| 0$ hoặc $t \| 1$ là tag hợp lệ cho $m$).
- B. $S'(k,m) = S(k, m \| m)$ và $V'(k,m,t) = V(k, m \| m, t)$.
- C. $S'((k_1,k_2),m) = (S(k_1,m), S(k_2,m))$ và $V'((k_1,k_2),m,(t_1,t_2)) = [V(k_1,m,t_1)$ và $V(k_2,m,t_2)]$ (cụ thể, $V'$ outputs "1" nếu cả $t_1$ và $t_2$ đều là tag hợp lệ).
- D. $S'(k,m) = S(k, m[0,\ldots,n-2] \| 0)$ và $V'(k,m,t) = V(k, m[0,\ldots,n-2] \| 0, t)$
- E. $S'(k,m) = S(k,m)$ và $V'(k,m,t) = [V(k,m,t)$ hoặc $V(k, m \oplus 1^n, t)]$ (cụ thể, $V'(k,m,t)$ outputs "1" nếu $t$ là một tag hợp lệ cho hoặc $m$ hoặc $m \oplus 1^n$).
- F. $S'(k,m) = S(k,m)$ và $V'(k,m,t) =$ [if $m \neq 0^n$ return $V(k,m,t)$ else return "1"]

![is-bank-duc trang 9](../assets/is-bank-duc/p0009.webp)

## Trang 10
<a id="p10"></a>

**Câu 10.1** (cùng nội dung với `is-exam-gk20222:18`)

Cho sơ đồ chữ ký RSA (không kết hợp với hàm băm) với khoá công khai (n = 9797, e = 131), những chữ ký nào dưới đây là hợp lệ?

- A. (m = 123, σ = 6292)
- B. (m = 4333, σ = 4768)
- C. (m = 4333, σ = 1424)

**Câu 10.2** (cùng nội dung với `is-exam-gk20222:19`)

Ta xem xét sơ đồ chữ ký ElGamal. Bạn có khoá bí mật của Bob sk = d = (67) và khoá công khai tương ứng pk = (p, g, $g^d$) = (97, 23, 15). Hãy tính chữ ký Elgamal (r, s) cho thông điệp m = 17 và khoá tạm thời $k_E = 31$.

![is-bank-duc trang 10](../assets/is-bank-duc/p0010.webp)
