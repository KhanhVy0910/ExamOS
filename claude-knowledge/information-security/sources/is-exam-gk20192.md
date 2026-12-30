# An-toàn-thông-tin-giữa-kì-20192.pdf

- doc_id: `is-exam-gk20192`
- nguồn: `information-security/past-exams/An-toàn-thông-tin-giữa-kì-20192.pdf`
- loại: exam
- số trang: 4
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

Họ và tên:...................................................... MSSV:..................
TRƯỜNG ĐẠI HỌC BÁCH KHOA HÀ NỘI
VIỆN CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG
Họ tên SV: . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . MSSV: . . . . . . . . . . . . . . . . . . . . .
Học phần: Nhập môn An Toàn Thông Tin . . . . . . Mã HP: . . . . . . . . . . . . . . . . . . . .
Bài thi [ ] giữa kỳ [X] cuối kỳ . . . . . . . . . . . . Ngày thi:. . . . . . . . . . . . . . . . .
Số thứ tự
Điểm của bài thi Chữ ký của (các) cán bộ chấm thi Chữ ký của cán bộ coi thi
Đề thi giữa kỳ Nhập môn An Toàn Thông Tin
Thời gian 90 phút. Chỉ được sử dụng tài liệu là một tờ giấy A4.
1. Hãy dùng thuật toán Euclid mở rộng để tính 18^(−1) mod 799. Hãy mô tả chi tiết từng bước trong quá trình tính toán.
2. Hãy dùng thuật toán tính luỹ thừa nhanh để tính 976^3532 mod 11413.
3. Xét nhóm ∗
23
với 5 là một phần tử sinh. Hãy tính logarit rời rạc Dlog
5
(17) trong nhóm này;
và dùng nó để tính giá trị của hàm Diffie-Hellman DH5
(17,15).
1


![is-exam-gk20192 trang 1](../assets/is-exam-gk20192/p0001.webp)


## Trang 2
<a id="p2"></a>

2
4. Tính đa thức
(x^6 + x^4 + x + 1)/(x^7 + x^6 + x^3 + x^2 + 1), trong GF(2^8) với đa thức bất khả quy là P(x) = x^8 + x^4 + x^3 + x + 1 (đa thức AES).
5. Xét đường cong Elliptic
E : y^2 = x^3 + 2x + 2 mod 17
và điểm P = (13,10). Alice và Bob sẽ thiết lập khoá chia sẻ dùng giao thức Diffie-Hellman trên đường cong E. Cụ thể, Alice sẽ thực hiện:
- Chọn giá trị a = 4 và gửi điểm aP cho Bob;
- Nhận được điểm bP = (16,13) từ Bob.
Hãy tính khoá chia sẻ abP giữa Alice và Bob.
6. Trong các bài toán dưới đây, ta giả sử N là tích của hai số nguyên tố lớn p và q, và e nguyên tố cùng nhau với φ(N). Nếu bài toán RSA là khó, vậy những bài toán nào dưới đây cũng khó?
Hãy giải thích.
1. Cho trước N, e, và lấy ngẫu nhiên y ∈ ∗
N
, tìm x sao cho x^e = y mod N.
2. Cho trước N và e, tìm x, y sao cho x^e = y mod N.
3. Cho trước N và e, tìm x sao cho x^e = 8 mod N.
4. Cho trước N, e, và lấy ngẫu nhiên x ∈ ∗
N
, tìm y sao cho x^e = y mod N


## Trang 3
<a id="p3"></a>

3
7. Xét hệ mã khối BkExam chuyên dùng cho thi giữa kỳ. Nó có kích thước khối là 4 bit và độ dài khoá là 64 bit. Mỗi khối được viết như một số hexa, ví dụ 5 ⊕ 9 = c.
Hàm mã hoá BkExam với khoá cụ thể K được cho bởi bảng sau:
m 0 1 2 3 4 5 6 7 8 9 a b c d e f
EK
(m) c 8 2 7 d 0 6 1 a e f 4 b 9 5 3
Biết rằng thông điệp được mã hoá dùng các mode như dưới đây. Hãy giải mã nó.
(a) ECB mode với bản mã c994f88
(b) CBC mode với bản mã b144f
8. Người ta muốn xây dựng hệ MAC dùng hai hệ MAC 1
= (S1
, V1
) và 2
= (S2
, V2
), sao cho
tại một thời điểm nào đó một trong hai hệ 1 hoặc 2 bị phá (nhưng không phải cả hai cùng bị phá) thì vẫn an toàn.
Định nghĩa = (S, V) trong đó
S((k1
, k2
), m) := (S1
(k1
, m),S2
(k2
, m)),
và V định nghĩa bởi: trên input ((k1
, k2
), m,(t1
, t2
)), V chấp nhận nếu và chỉ nếu cả V1
(k1
, m, t1
)
và V2
(k2
, m, t2
) đều chấp nhận. Hãy chứng minh rằng an toàn nếu 1 an toàn hoặc 2 an toàn.


## Trang 4
<a id="p4"></a>

4
9. Máy chủ email BK Mail mã hoá mọi email gửi tới Bob bằng khoá công khai pkbob của Bob.
Khi Bob đi nghỉ mát, Bob ra lệnh BK Mail: với tất cả email được gửi tới Bob, hãy chuyển tiếp cho đồng nghiệp Alice xử lý. Khóa công khai của Alice là pkalice
. Để làm điều này, BK Mail cần
một cách để dịch một email được mã hóa theo khoá công khai pkbob thành một email được mã hóa theo khoá công khai pkalice của Alice. Việc này có thể thực hiện dễ dàng nếu BK Mail có skbob
, nhưng vấn đề là, sau đó BK Mailcó thể đọc tất cả email gửi tới Bob, đây là điều Bob không muốn!
Xét là một nhóm cấp nguyên tố q và g ∈ là một phần tử sinh. Ta xét một biến thể của hệ mật ElGamal trong đó khoá công khai là pk := u = gα ∈ và hàm mã hoá định nghĩa như sau:
E(pk, m) = β ← q
, v = gβ , k = H(uβ ), c = Esym
(k, m), output (v, c)
với Esym
là hệ mã khoá đối xứng với không gian khoá sym
, và H là một hàm băm H : →
sym
.
Giả sử rằng pkbob
và pkalice
là khoá công khai trong sơ đồ mã hoá trên với khoá bí mật tương ứng là skbob
= α ∈ q
và skalice
= α ∈ q
. Để cho phép dịch bản mã từ pkbob
cho pkalice
, Alice
và Bob cùng nhau tính τ := α/α ∈ q
. Họ gửi τ tới máy chủ BK Mail.
(a) Hãy giải thích cách mà máy chủ BK Mail dùng τ để dịch bản mã c ← E(pkbob
, m) thành
bản mã c cho pkalice
cho cùng thông điệp m.
(b) Hãy giải thích cách mà BM Mail dùng τ để dịch bản mã theo hướng ngược lại. Tức là, nếu c ← E(pkalice
, m) thì BK Mail có thể xây dựng bản mã c cho pkbob cho cùng thông điệp m.
(c) Khi Bob quay về sau kỳ nghỉ mát, anh ta phải làm gì để từ nay Alice không còn đọc được email của anh ta nữa?
