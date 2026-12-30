# An toàn thông tin - cuối kì 20212.pdf

- doc_id: `is-exam-ck20212`
- nguồn: `information-security/past-exams/cuối kì/An toàn thông tin - cuối kì 20212.pdf`
- loại: exam
- số trang: 4
- origin: transcribed (chép từ ảnh trang; ảnh trang đi kèm là bản đối chiếu)

## Trang 1
<a id="p1"></a>

**Câu 01**

Hai chế độ mật mã nào có khả năng đáp ứng tính toán song song:

- A. CBC và CTR
- B. ECB và OFG
- C. CBC và CTR
- D. ECB và CTR

Đáp án ghi trong nguồn (đáp án của giảng viên): D

**Câu 02**

Từ cùng một bản rõ, hệ số trùng khớp (IC) tính theo khóa nào sẽ là lớn nhất:

- A. "HelloBill"
- B. "Lovely"
- C. "abcdef"
- D. "Mississippii"
- E. "aaaaaaaaabbbbbbccccc"

Đáp án ghi trong nguồn (đáp án của giảng viên): E

**Câu 03**

Cho hệ mật mã dạng affine xác định thông qua công thức: y = x * k + l mod 26; trong đó x, y là vị trí ký tự trong bảng chữ cái tiếng Anh (A ở vị trí 0, B vị trí 1…, Z vị trí 25); khóa là cặp số (k, l). Số lượng giá trị khóa (k, l) thực sự phân biệt là:

- A. 260
- B. 300
- C. 312
- D. 360
- E. 338
- F. Khác

Đáp án ghi trong nguồn (đáp án của giảng viên): C

**Câu 04**

Giả sử hệ thống phân cấp các cơ quan CA ở một nước X được tổ chức dạng như một đồ thị cây (có CA trung ương ở gốc của cây này) có chiều cao tối đa là 5, và cây này có 100 nút lá. Cho biết khi 2 bên A và B đăng ký vào 2 CA khác nhau trong cây này thì số lượng tối đa (X) các phép kiểm tra xác thực certificate phải làm để A có thể xác thực khóa công khai của B là bao nhiêu?

- A. 5
- B. 100
- C. 101
- D. 10
- E. 9
- F. Khác

Đáp án ghi trong nguồn (đáp án của giảng viên): D,E

**Câu 05**

Tại sao nói thủ tục bắt tay ba bước trong giao thức TCP là điểm yếu dễ tấn công? Nêu các nguyên nhân đúng (đa lựa chọn)

- A. Thiết kế "ngây thơ" về ATTT
- B. Thiết kế lúc Internet chưa tồn tại
- C. Pha bắt tay thiếu xác thực
- D. Pha bắt tay không làm chữ ký số
- E. Các gói SYN quá to
- F. Thiếu chứng chỉ số

Đáp án ghi trong nguồn (đáp án của giảng viên): A,B,C

**Câu 06**

Phân tích điểm yếu của việc xây dựng hệ điều khiển truy nhập dựa trên khái niệm ma trận điều khiển ACM bằng đúng 3 câu.


Đáp án ghi trong nguồn (đáp án của giảng viên): ACM là lớn nên tốn kém tài nguyên nhớ, chưa kể rất nhiều trường rỗng; việc lưu toàn bộ là không cần thiết mà có thể phân rã để tiết kiệm bộ nhớ và xử lý hiệu quả hơn; phân theo dòng hay theo cột là phổ biến nhất.

**Câu 07**

Alice xây dựng hệ RSA cho mình dựa trên 2 số nguyên tố (p & q) có kích thước là 50 và 100 chữ số còn Cathy xây dựng với 2 số có độ dài 60 và 70 chữ số. Hãy so sánh có phân tích về tính an toàn giữa 2 trường hợp này. Bên nào tốt hơn, cho 1-2 câu phân tích.


Đáp án ghi trong nguồn (đáp án của giảng viên): Dường như với giải pháp của Alice thì tốt hơn vì n lớn hơn, tuy nhiên khi kẻ địch tiến hành thử phân tích thừa số nguyên tố thì sẽ sớm tìm ra p (số nhỏ) trước ➔ giải pháp của Cathy tốt hơn.

**Câu 08**

Những nhận định nào về mã xác thực thông điệp MAC và mã CRC-32 là đúng (đa lựa chọn)

- A. MAC an toàn hơn
- B. CRC-32 an toàn hơn
- C. MAC cho phép quản lý tài nguyên
- D. Mục đích khác nhau
- E. Mục đích có nhiều điểm chung

Đáp án ghi trong nguồn (đáp án của giảng viên): A,D,E

**Câu 09**

Khi nào cần đặt tường lửa bảo vệ liên mạng:

- A. Khi liên kết tài nguyên của cơ quan trong mạng nội bộ
- B. Khi cần hệ thống phòng chống virus
- C. Khi thường xuyên kết nối từ mạng nội bộ ra mạng Internet
- D. Khi hệ điều hành theo DAC thay vì MAC

Đáp án ghi trong nguồn (đáp án của giảng viên): C

![is-exam-ck20212 trang 1](../assets/is-exam-ck20212/p0001.webp)

## Trang 2
<a id="p2"></a>

**Câu 09** (tiếp, xem trang 1)

**Câu 10**

Bộ lọc gói trong bảo vệ có chức năng:

- A. Lọc các luồng dữ liệu với những thuộc tính lựa chọn để cho đi qua hệ thống bảo vệ.
- B. Lọc những thông tin có trong dữ liệu được mã hóa cho đi qua tường lửa.

Đáp án ghi trong nguồn (đáp án của giảng viên): A

**Câu 11**

Phương pháp mã hóa nào được sử dụng để mã hóa khóa bí mật khi thiết kế "phong bì điện tử"?

- A. thuật toán mã hoá đối xứng
- B. thuật toán mã hóa không đối xứng

Đáp án ghi trong nguồn (đáp án của giảng viên): B

**Câu 12**

Mạng riêng ảo (VPN) dùng để:

- A. Bảo vệ việc kết nối của mạng nội bộ và các máy tính cá nhân tới mạng Internet khỏi các tác động trái phép từ bên ngoài.
- B. Bảo vệ dữ liệu trong quá trình truyền qua mạng mở.

Đáp án ghi trong nguồn (đáp án của giảng viên): B

**Câu 13**

Giao thức nào được xây dựng để hỗ trợ cho hệ thống giao dịch điện tử của ngân hàng dùng thẻ?

- A. S/MIME
- B. SET
- C. IPSEC
- D. TLS 1.0

Đáp án ghi trong nguồn (đáp án của giảng viên): B

**Câu 14**

Để xác định tính hiệu lực của chứng thư số, ta phải sử dụng những cơ chế nào dưới đây?

- A. Chính sách an ninh tích hợp
- B. Chính sách chứng thư số
- C. Danh sách chứng thư bị thu hồi
- D. Các tên miền hết hiệu lực

Đáp án ghi trong nguồn (đáp án của giảng viên): C

**Câu 15**

Mô hình tin cậy PKI nào có thể được sử dụng giữa CA và các CA cấp dưới:

- A. Mô hình chứng thực chéo
- B. Mô hình phân cấp
- C. Mô hình bắc cầu
- D. Mô hình liên kết

Đáp án ghi trong nguồn (đáp án của giảng viên): B

**Câu 16**

Phương pháp mã hóa nào không phải là mã hóa đối xứng?

- A. DES
- B. El-Gamal
- C. RC5
- D. IDEA

Đáp án ghi trong nguồn (đáp án của giảng viên): B

**Câu 17**

Mô hình Bell-LaPadulla có 2 luật viết tắt là?

- A. "No Read Up" & "No Write Down"
- B. "No Read Down" & "No Write Up"
- C. "Read Up" & "Write Down"

Đáp án ghi trong nguồn (đáp án của giảng viên): A

**Câu 18**

Thuật toán DES dựa trên cấu trúc nào?

- A. cấu trúc Feistel
- B. mã hóa dòng
- C. kiến trúc SQUARE

Đáp án ghi trong nguồn (đáp án của giảng viên): A

![is-exam-ck20212 trang 2](../assets/is-exam-ck20212/p0002.webp)

## Trang 3
<a id="p3"></a>

**Câu 19**

Nhận định nào về RBAC là đúng:

- A. Mô hình có tính trực giác cao, tính đại biểu, hỗ trợ cái gọi là "đặc quyền tối thiểu"
- B. Là thừa kế có chọn lọc từ mô hình DAC và MAC, trong đó khái niệm vai trò khái quát hóa khái niệm nhóm
- C. Thể hiện quan hệ thừa kế giữa các phiên bản mô hình theo thời gian: RBAC0→ RBAC1→ RBAC2→ RBAC3

Đáp án ghi trong nguồn (đáp án của giảng viên): A

**Câu 20**

Thuật toán RSA thuộc dạng nào của thuật mã hóa (xét trên phương diện an toàn)?

- A. An toàn vô điều kiện
- B. An toàn chứng minh được
- C. An toàn thực tiễn

Đáp án ghi trong nguồn (đáp án của giảng viên): B,C

**Câu 21**

(Tự luận, câu 1) Sinh viên xác định X = MSSV mod 2 và Y = <hàng chục của MSSV> mod 2.
Thầy Lâm giới thiệu giao thức PRT_AU và bốn sinh viên An, Bình, Chi, Dũng đưa ra các phiên bản mới:
PRT_AU (thầy Lâm): 1) A→S: ID_A; 2) S→A: Password Request; 3) A→S: H(PW_A) || T
PROT_00 (An): 1) A→S: ID_A; 2) S→A: R; 3) A→S: H(PW_A || R)
PROT_10 (Bình): 1) A→S: ID_A; 2) S→A: R; 3) A→S: H(PW_A || R); 4) S→A: {ks} p_A
PROT_01 (Chi): A→S: ID_A || H(PW_A || T) || T
PROT_11 (Dũng): 1) A→S: ID_A; 2) S→A: R; 3) A→S: {R+1} p_A; 4) S→A: {ks} p_A, trong đó p_A = H(PW_A)
Ký hiệu: ID_A là danh tính của A; R là một số ngẫu nhiên; T là nhãn thời gian tại thời điểm hiện thời; PW_A là chuỗi ký tự mật khẩu của A; p_A là giá trị băm của mật khẩu của A, H là hàm băm xác định công bố trước.
Phân tích rõ mục đích của PRT_AU và từ đó so sánh với PROT_0X để thấy rõ ưu nhược điểm.


Đáp án ghi trong nguồn (đáp án của giảng viên): Mục đích của giao thức PRT_AU là xác thực danh tính (trong đăng nhập) bằng mật khẩu. Hệ thống (S) chỉ cần lưu giá trị băm của mật khẩu.
So với giải pháp của An hay Chi, PRT_AU yếu hơn: có vẻ dùng timestamp để chống tấn công phát lại nhưng không thành công, vì kẻ địch hoàn toàn có thể tạo T giả kết hợp với H(PW_A) đã nghe trộm. Giải pháp của An và Chi đều chống được replay attack: An dùng cơ chế thách thức-đáp ứng với số ngẫu nhiên R, còn Chi đưa T vào trong băm nên không thể can thiệp. Ở cả 2 giải pháp này S phải lưu chính mật khẩu của A (chứ không phải chỉ giá trị băm).

**Câu 22**

(Tự luận, câu 2) Cho các giao thức:
PRT_AU (thầy Lâm): 1) A→S: ID_A; 2) S→A: Password Request; 3) A→S: H(PW_A) || T
PROT_00 (An): 1) A→S: ID_A; 2) S→A: R; 3) A→S: H(PW_A || R)
PROT_10 (Bình): 1) A→S: ID_A; 2) S→A: R; 3) A→S: H(PW_A || R); 4) S→A: {ks} p_A
PROT_01 (Chi): A→S: ID_A || H(PW_A || T) || T
PROT_11 (Dũng): 1) A→S: ID_A; 2) S→A: R; 3) A→S: {R+1} p_A; 4) S→A: {ks} p_A, trong đó p_A = H(PW_A)
Ký hiệu: ID_A là danh tính của A; R là một số ngẫu nhiên; T là nhãn thời gian tại thời điểm hiện thời; PW_A là chuỗi ký tự mật khẩu của A; p_A là giá trị băm của mật khẩu của A, H là hàm băm xác định công bố trước.
Phân tích chỉ rõ sự khác biệt và tính năng mới của PROT_1Y so với hai giao thức ở câu trên (PRT_AU và PROT_0X).


Đáp án ghi trong nguồn (đáp án của giảng viên): Điểm mới chung so với PRT_AU là xác thực với cơ chế thách thức-đáp ứng dùng giá trị ngẫu nhiên R, luôn thay đổi qua các phiên, vì thế kẻ địch không thể phát lại bản ghi cũ một cách tầm thường. Giải pháp của Bình vẫn cần S lưu mật khẩu gốc của người sử dụng, còn giải pháp của Dũng thì S chỉ cần lưu giá trị băm của mật khẩu.
Tính năng mới (và cũng là điểm khác biệt chính với PROT_0X) là PROT_1Y tạo ra khóa phiên mới cho người dùng A, có thể dùng luôn để kết nối bằng mật mã với hệ thống trong phần trao đổi dữ liệu tiếp theo.

![is-exam-ck20212 trang 3](../assets/is-exam-ck20212/p0003.webp)

## Trang 4
<a id="p4"></a>

**Câu 21** (tiếp, xem trang 3)

**Câu 22** (tiếp, xem trang 3)

**Câu 23**

(Tự luận, câu 3) Thầy Lâm sau đó trình bày một phiên bản nâng cao khác và thách thức lớp phân tích và tìm ra vấn đề còn tồn tại.
1) A→S: ID_A || ID_B || r1
2) S→A: {ID_A || ID_B || r1 || ks || {ID_A || ks || r1} p_B } p_A
3) A→B: {ID_A || ks || r1} p_B
4) B→A: {r2} ks
5) A→B: {r1 + r2} ks
Sinh viên Đạt đã phân tích đúng vấn đề tồn tại và tìm ra giải pháp khắc phục thành công, chỉ cần thực hiện 1 sửa đổi ở bước 5. Em hãy phân tích mục đích của giao thức và thử đoán xem vấn đề tồn tại mà Đạt chỉ ra. Nếu có thể hãy chỉ ra giải pháp khắc phục cũng như ý tưởng giải quyết của Đạt.


Đáp án ghi trong nguồn (đáp án của giảng viên): Giao thức tạo khóa phiên cho A và B thông qua hỗ trợ của S (bao hàm sự xác thực của S đối với A) và hy vọng chống được kẻ địch biết khóa phiên cũ. Ý tưởng của người thiết kế là kẻ địch có khóa phiên cũ cũng không thể đáp ứng thành công ở bước 5 do không biết r1.
Tuy nhiên kẻ địch có thể đã ghi chép toàn bộ các thông điệp trong quá khứ, nên truy được các thông điệp đã dùng với khóa phiên cũ và từ đó tìm ra r1. Đây là điểm yếu Đạt đã phát hiện. Giải pháp khắc phục là che giấu r1, chẳng hạn dùng băm trong bước 5.

![is-exam-ck20212 trang 4](../assets/is-exam-ck20212/p0004.webp)
