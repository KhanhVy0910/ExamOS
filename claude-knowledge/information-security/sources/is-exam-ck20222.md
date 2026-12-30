# An toàn thông tin - cuối kì 20222.pdf

- doc_id: `is-exam-ck20222`
- nguồn: `information-security/past-exams/cuối kì/An toàn thông tin - cuối kì 20222.pdf`
- tệp trùng nội dung: `information-security/past-exams/cuối kì/exam_20222_cki.pdf`
- loại: exam
- số trang: 9
- origin: transcribed (chép từ ảnh trang; ảnh trang đi kèm là bản đối chiếu)

## Trang 1
<a id="p1"></a>

**Câu 01** (cùng nội dung với `is-exam-ck20211:03`)

Những tiêu chí nào sau đây là cần thiết cho hệ mật mã đối xứng an toàn

- A. Đường truyền phải ổn định.
- B. Hàm mã hoá và giải mã phải giữ bí mật.
- C. Giữ bí mật khoá.
- D. Phải giữ bí mật thông điệp cần mã hoá.

Đáp án ghi trong nguồn: giữ bí mật khoá; phải giữ bí mật thông điệp cần mã hoá (bút đỏ)

**Câu 02**

Thành phần mật mã nào dưới đây là thích hợp nhất để đạt được tính toàn vẹn thông điệp giữa hai người dùng đã có chung một khóa chia sẻ?

- A. Mã xác thực thông điệp.
- B. Hàm băm kháng xung đột.
- C. Sơ đồ mã khoá đối xứng.
- D. Sơ đồ mã khoá công khai.
- E. Mã khối.
- F. Sơ đồ chữ ký số.

Đáp án ghi trong nguồn (bài làm trong tài liệu): A

![is-exam-ck20222 trang 1](../assets/is-exam-ck20222/p0001.webp)

## Trang 2
<a id="p2"></a>

**Câu 03** (cùng nội dung với `is-exam-ck20211:02`)

Những thành phần mật mã nào dưới đây nhằm giữ bí mật cho thông điệp?

- A. Hệ mật mã khoá công khai
- B. Hàm băm
- C. Sơ đồ chữ ký số
- D. Hệ mật mã khoá đối xứng
- E. Mã xác thực thông điệp

Đáp án ghi trong nguồn: hệ khoá công khai; hệ khoá đối xứng (bút đỏ)

**Câu 04**

Nén dữ liệu thường sử dụng trong lưu trữ và truyền dữ liệu. Giả sử bạn muốn dùng nén dữ liệu kết hợp với mã hóa. Lựa chọn nào dưới đây có ý nghĩa nhất:

- A. Nén sau đó mã hóa.
- B. Mã hóa sau đó nén.
- C. Thứ tự không quan trọng – không trường hợp nào nén được dữ liệu.
- D. Thứ tự không quan trọng – cả hai đều tốt.

Đáp án ghi trong nguồn (bài làm trong tài liệu): A

**Câu 05** (cùng nội dung với `is-exam-ck20211:05`)

Trong các sơ đồ chữ ký số, người ta ký thông điệp bằng

- A. mật khẩu của người dùng.
- B. khoá bí mật của người dùng
- C. khoá phiên
- D. khoá công khai của người dùng

Đáp án ghi trong nguồn: khoá bí mật của người dùng (bút đỏ)

**Câu 06** (cùng nội dung với `is-exam-ck20211:01`)

Hệ mật mã khoá đối xứng có

- A. khoá mã hoá và khoá giải mã giống nhau.
- B. khoá công khai để mã hoá và khoá bí mật để giải mã.
- C. hai khoá khác nhau.
- D. khoá bí mật để mã hoá và khoá công khai để giải mã.

Đáp án ghi trong nguồn: khoá mã hoá và khoá giải mã giống nhau (bút đỏ)

![is-exam-ck20222 trang 2](../assets/is-exam-ck20222/p0002.webp)

## Trang 3
<a id="p3"></a>

**Câu 06** (tiếp, xem trang 2)

**Câu 07**

Hệ mật mã khóa công khai có

- A. khoá mã hoá và khoá giải mã giống nhau.
- B. khoá công khai để mã hoá và khoá bí mật để giải mã.
- C. khoá bí mật để mã hoá và khoá công khai để giải mã.
- D. hai khoá khác nhau.

Đáp án ghi trong nguồn (bài làm trong tài liệu): B,D

**Câu 08** (cùng nội dung với `is-exam-gk20192:06`)

Trong các bài toán dưới đây, ta giả sử N là tích của hai số nguyên tố lớn p và q, và e nguyên tố cùng nhau với φ(N). Nếu bài toán RSA là khó, vậy những bài toán nào dưới đây cũng khó? Hãy giải thích.

- A. Cho trước N, e, và lấy ngẫu nhiên $y \in \mathbb{Z}_N^*$, tìm x sao cho $x^e = y \bmod N$.
- B. Cho trước N và e, tìm x, y sao cho $x^e = y \bmod N$.
- C. Cho trước N và e, tìm x sao cho $x^e = 8 \bmod N$.
- D. Cho trước N, e, và lấy ngẫu nhiên $x \in \mathbb{Z}_N^*$, tìm y sao cho $x^e = y \bmod N$.

Đáp án ghi trong nguồn: lấy ngẫu nhiên y, tìm x (bút đỏ)

**Câu 09**

Nhắc lại rằng hoán vị cửa sập RSA được định nghĩa trong nhóm $\mathbb{Z}_N^*$ với $N$ là tích của hai số nguyên tố lớn. Khóa công khai là $(N, e)$ và khóa bí mật là $(N, d)$ trong đó $d$ là nghịch đảo của $e$ trong $\mathbb{Z}_{\varphi(N)}^*$.
Giả sử trong thuật toán RSA, thay vì dùng hợp số $N$ bạn lại dùng số nguyên tố $p$. Trong trường hợp này, bằng những cách nào dưới đây người ta có thể tính được khóa bí mật $(N, d)$ từ khóa công khai $(N, e)$.

- A. $d \leftarrow -e \pmod p$.
- B. $d \leftarrow e^2 \pmod p$.
- C. $d \leftarrow e^{-1} \pmod p$.
- D. $d \leftarrow e^{-1} \pmod{p-1}$.

Đáp án ghi trong nguồn (bài làm trong tài liệu): D

![is-exam-ck20222 trang 3](../assets/is-exam-ck20222/p0003.webp)

## Trang 4
<a id="p4"></a>

**Câu 09** (tiếp, xem trang 3)

**Câu 10**

Xét $G$ là một nhóm cyclic cấp $q$ và $g$ là một phần tử sinh. Giả sử rằng bài toán logarit rời rạc là khó trong $G$. Những bài toán nào dưới đây cũng là khó trong $G$? (đề có năm phương án)

- A. Lấy ngẫu nhiên $y \in G$, tìm $x$ sao cho $g^x = y$
- B. Lấy ngẫu nhiên hai giá trị $x \in \mathbb{Z}_q$ và $y \in G$, tính $y^x \cdot g$
- C. Lấy ngẫu nhiên $x \in \mathbb{Z}_q$, tìm $y$ sao cho $g^x = y$
- D. Tìm $x$ và $y$ sao cho $g^x = y$.
- E. Lấy ngẫu nhiên $y \in G$, tìm $x$ sao cho $g^{x+1} = y$

Đáp án ghi trong nguồn (bài làm trong tài liệu): A,E

**Câu 11** (cùng nội dung với `is-exam-ck20211:20`)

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


Đáp án ghi trong nguồn: (9,1) (bút đỏ)

![is-exam-ck20222 trang 4](../assets/is-exam-ck20222/p0004.webp)

## Trang 5
<a id="p5"></a>

**Câu 12**

Ta xem xét sơ đồ chữ ký ElGamal. Bạn có khoá bí mật của Bob $sk = d = (12)$ và khoá công khai tương ứng $pk = (p, g, g^d) = (29, 2, 7)$. Hãy tính chữ ký Elgamal $(r, s)$ cho thông điệp $m = 20$ và khoá tạm thời $k_E = 5$.
Chú ý: Hãy viết chữ ký dưới dạng (r,s) không có dấu cách ở giữa.


**Câu 13**

Cho sơ đồ chữ ký RSA (không kết hợp với hàm băm) với khoá công khai $(n = 9797, e = 7)$, những chữ ký nào dưới đây là hợp lệ?

- A. (m = 2601, σ = 7496)
- B. (m = 1894, σ = 8667)
- C. (m = 4707, σ = 4976)
- D. (m = 2016, σ = 8159)

Đáp án ghi trong nguồn (bài làm trong tài liệu): A

**Câu 14**

Giả sử ta sửa đổi giao thức Diffie-Hellman như sau. Alice vẫn tương tác như thông thường, tức là chọn số ngẫu nhiên $a$ trong $\{1,\ldots,p-1\}$ và gửi cho Bob $A \leftarrow g^a$. Bob, tuy vậy, chọn số ngẫu nhiên $b$ trong $\{1,\ldots,p-1\}$ và gửi cho Alice $B \leftarrow g^{1/b}$. Giá trị chia sẻ bí mật secret nào dưới đây họ có thể sinh và làm thế nào họ sinh được?

- A. secret = $g^{a/b}$. Alice tính giá trị secret bằng $B^a$ và Bob tính bằng $A^{1/b}$.
- B. secret = $g^{ab}$. Alice tính giá trị secret bằng $B^a$ và Bob tính bằng $A^b$.
- C. secret = $g^{a/b}$. Alice tính giá trị secret bằng $B^{1/b}$ và Bob tính bằng $A^a$.
- D. secret = $g^{ab}$. Alice tính giá trị secret bằng $B^{1/a}$ và Bob tính bằng $A^b$.

Đáp án ghi trong nguồn (bài làm trong tài liệu): A

**Câu 15**

Xét $\mathbb{Z}_{19}^*$ là một nhóm cyclic với 3 là một phần tử sinh. Hãy tính giá trị $\mathrm{DH}_3(15, 18)$ trong nhóm này.


Đáp án ghi trong nguồn (bài làm trong tài liệu): 18

![is-exam-ck20222 trang 5](../assets/is-exam-ck20222/p0005.webp)

## Trang 6
<a id="p6"></a>

**Câu 15** (tiếp, xem trang 5)

**Câu 16** (cùng nội dung với `is-exam-gk20222:09`)

Xét đường cong Elliptic $E: y^2 = x^3 + 2x + 2 \bmod 17$. Để tiện cho việc tính toán, các điểm là bội của phần tử sinh (5,1) được liệt kê trong Bảng dưới đây.
| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| k·G | (5,1) | (6,3) | (10,6) | (3,1) | (9,16) | (16,13) | (0,6) | (13,7) | (7,6) | (7,11) |
| k | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|
| k·G | (13,10) | (0,11) | (16,4) | (9,1) | (3,16) | (10,11) | (6,14) | (5,16) | O |
Xét điểm P = (13,10). Hãy tính điểm $Q = 78 \cdot P$.


Đáp án ghi trong nguồn: (13,7) (bút đỏ, sai; đáp án đúng là (10,6))

**Câu 17**

Hãy dùng thuật toán Euclid mở rộng để tính $30^{-1} \bmod 113$.


Đáp án ghi trong nguồn (bài làm trong tài liệu): 49

**Câu 18**

Xét sơ đồ mã hoá RSA được cài đặt các tham số $p = 13$ và $q = 19$. Khoá công khai là $e = 17$. Ta cần giải mã bản mã $y = 12$. Ta giải mã được bản rõ $x$ bằng bao nhiêu?


Đáp án ghi trong nguồn (bài làm trong tài liệu): 103

**Câu 19**

Xét $G$ là một nhóm cyclic (còn gọi là nhóm vòng) cấp $n$ và xét một biến thể sau đây của hệ mật mã ElGamal trong $G$:
- Hàm sinh khoá: chọn một phần tử sinh ngẫu nhiên $g$ trong $G$ và một số ngẫu nhiên $x$ trong $\mathbb{Z}_n$. Output $pk = (g, h = g^x)$ và $sk = (g, x)$.
- Hàm mã hoá $E(pk, m \in G)$: chọn một số ngẫu nhiên $r$ trong $\mathbb{Z}_n$ và output $(g^r, m \cdot h^r)$.
- Hàm giải mã $D(sk, (c_0, c_1))$: output $c_1 / c_0^x$.
Biến thể ElGamal này không an toàn trước tấn công chọn bản mã vì ta có thể dễ dàng tính toán trên bản mã. Có nghĩa rằng, xét $(c_0, c_1)$ là output của $E(pk, m_0)$ và xét $(c_2, c_3)$ là output của $E(pk, m_1)$. Khi đó, cho hai bản mã này, ta có thể dễ dàng xây dựng được bản mã của $m_0 \cdot m_1$ như sau:

- A. $(c_0 \cdot c_3, c_1 \cdot c_2)$ là mã hoá của $m_0 \cdot m_1$.
- B. $(c_0 \cdot c_2, c_1 \cdot c_3)$ là mã hoá của $m_0 \cdot m_1$.
- C. $(c_0 / c_3, c_1 / c_2)$ là mã hoá của $m_0 \cdot m_1$.
- D. $(c_0 + c_2, c_1 + c_3)$ là mã hoá của $m_0 \cdot m_1$.

Đáp án ghi trong nguồn (bài làm trong tài liệu): B

![is-exam-ck20222 trang 6](../assets/is-exam-ck20222/p0006.webp)

## Trang 7
<a id="p7"></a>

**Câu 19** (tiếp, xem trang 6)

**Câu 20**

Hãy tính logarit rời rạc của 4 với cơ sở 3 trong $\mathbb{Z}_{17}^*$.


Đáp án ghi trong nguồn (bài làm trong tài liệu): 12

**Câu 21**

Hãy dùng thuật toán tính luỹ thừa nhanh để tính $779^{201602} \bmod 11413$ biết rằng $11413 = (101 \times 113)$.


**Câu 22**

Xét CBC MAC với hàm mã hóa dựa trên AES (sơ đồ trong đề: mỗi khối được XOR với đầu ra trước đó rồi mã hóa bằng khóa k, khối đầu XOR với 0, kết quả là đầu ra của lần mã hóa cuối).
Giả sử rằng ta tính tag cho một thông điệp $m$ bao gồm $x$ khối AES. Xét $m'$ là thông điệp dài $x$-block sinh từ $m$ bằng cách đảo bit cuối của $m$ (cụ thể, nếu bit cuối của $m$ là $b$ thì bit cuối của $m'$ là $b \oplus 1$). Cần bao nhiêu lần gọi AES để có thể tính tag cho $m'$ từ tag của $m$ và khóa MAC? (trong câu hỏi này, ta có thể bỏ qua việc padding mà đơn giản giả sử rằng độ dài thông điệp là chia hết cho kích thước khối của AES)

- A. 4
- B. 5
- C. x
- D. 2

Đáp án ghi trong nguồn (bài làm trong tài liệu): A

![is-exam-ck20222 trang 7](../assets/is-exam-ck20222/p0007.webp)

## Trang 8
<a id="p8"></a>

**Câu 22** (tiếp, xem trang 7)

**Câu 23**

Giả sử một hệ MAC $(S, V)$ được dùng để bảo vệ các file trong hệ thống bằng cách thêm một MAC tag vào mỗi file. Thuật toán ký MAC $S$ được áp dụng trên nội dung của file và không có gì khác. Kiểu tấn công giả mạo nào dưới đây mà hệ thống này không thể chống được?

- A. Hoán đổi hai file trong hệ thống file.
- B. Thay thế tag và nội dung của một file bằng tag và nội dung của file đặt trên máy tính khác cũng được bảo vệ bởi cùng hệ MAC, nhưng với khóa khác.
- C. Thay thế nội dung của một file với việc ghép hai file trên hệ thống.
- D. Xóa byte cuối của nội dung file.

Đáp án ghi trong nguồn (bài làm trong tài liệu): A

**Câu 24**

Xét hệ mã khối BkExam chuyên dùng cho việc thi học kỳ. BkExam sử dụng các chữ cái để mã hoá. Hàm mã hoá BkExam với khoá cụ thể $K$ được cho bởi bảng sau (A ứng với 0, …, Z ứng với 25):
| m | A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | P | K | X | C | Y | W | R | S | E | J | U | D | G |
| m | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $E_K(m)$ | O | Z | A | T | N | M | V | F | H | L | I | B | Q |
Do phép toán $\oplus$ không định nghĩa trên tập $\{A,\ldots,Z\}$, ta thay thế nó với phép cộng theo modun 26 (ví dụ, $C \oplus D = F$ và $Y \oplus C = A$).
Bản mã của thông điệp "TETA" dùng CBC mode với IV = H là gì? Chú ý: Bạn phải viết cả IV vào bản mã.


Đáp án ghi trong nguồn (bài làm trong tài liệu): HPVZQ

![is-exam-ck20222 trang 8](../assets/is-exam-ck20222/p0008.webp)

## Trang 9
<a id="p9"></a>

**Câu 24** (tiếp, xem trang 8)

**Câu 25**

Giả sử bạn biết mã hóa của thông điệp "gui duc 100d" dùng one time pad encryption là 5c73d5340a948c86981bc294 (đề trong tài liệu nguồn bị cắt tại đây, thiếu thông điệp thứ hai).

![is-exam-ck20222 trang 9](../assets/is-exam-ck20222/p0009.webp)
