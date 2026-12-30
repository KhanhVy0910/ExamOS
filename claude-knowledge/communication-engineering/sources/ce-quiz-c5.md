# Quiz _ Quiz luyện tập _ Chương trình học của IT4593 _ MOOC daotao.ai.pdf

- doc_id: `ce-quiz-c5`
- nguồn: `communication-engineering/exercises/Quiz _ Quiz luyện tập _ Chương trình học của IT4593 _ MOOC daotao.ai.pdf`
- loại: mooc-quiz
- số trang: 4
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

Quiz
Multiple Choice
1 điểm (không tích lũy, không hiển thị kết quả
Câu 1: Trong hệ thống truyền thông số qua kênh nhiễu tuân theo phân phối Gaussian với , bộ thu có nhiệm vụ khôi phục tín hiệu truyền đi . Khi phân tích trong không gian tín hiệu sinh bởi cơ sở trực chuẩn , điều nào sau đây là ĐÚNG?
Gửi
Multiple Choice
1 điểm (không tích lũy, không hiển thị kết quả
Câu 2: Tiêu chuẩn Cực đại Hậu nghiệm (MAP) và Cực đại Khả năng xảy ra (ML) là hai nguyên lý cơ bản trong lý thuyết ra quyết định tại bộ thu. Chọn những phát biểu ĐÚNG:
Gửi
Multiple Choice
1 điểm (không tích lũy, không hiển thị kết quả
Câu 3: Trong hệ thống truyền thông số sử dụng chùm tín hiệu qua kênh nhiễu trắng cộng Gaussian (AWGN), Tiêu chuẩn Cực đại Khả năng xảy ra
(ML) trở nên đơn giản hơn. Điều nào sau đây là ĐÚNG về Tiêu chuẩn ML trong trường hợp này?
☰ Khóa học CHƯƠNG 5: LÝ THUYẾT RA QUYẾT ĐỊNH Quiz luyện tập Quiz
  
r (t) = s (t) + n (t) N (0, )
σ2
=
σ2 N0
2
s (t) S B = { (t)}
bj
d
j=1
Tín hiệu nhận được thường không thuộc không gian tín hiệu r (t) S (r (t) ∉ S)
Bộ thu có thể chiếu nhiễu lên cơ sở trực chuẩn để thu được thành phần nhiễu , độc lập thống kê với thành phần nhiễu không thuộc n (t) B (t) ∈ S n
S
e (t)
S
Véctơ nhận được (sau khi chiếu lên ) chứa thông kê đầy đủ để khôi phục tín hiệu truyền r r (t) B s
T
Các thành phần nhiễu rời rạc của độc lập thống kê với nhau và có phương sai nj n =
σ2 N0
2
Tiêu chuẩn MAP luôn cho cùng lời giải với bài toán tối thiểu hóa xác suất xảy ra lỗi xác định ký hiệu ( ≠ )
P
r
sR
sT
Tiêu chuẩn ML chỉ được sử dụng khi bộ thu biết chính xác phân phối tiên nghiệm của các tín hiệu truyền đi
(X = x)
P
r
Hai tiêu chuẩn MAP và ML là tương đương và đưa ra cùng một quyết định nếu giả định rằng tất cả các tín hiệu truyền đi có xác suất xuất hiện bằng nhau si
( = )
P
r
sT
si
Tiêu chuẩn ML tìm kiếm tín hiệu cực đại hóa xác suất điều kiện sR
(r = p| = )
P
r
sT
si
M
Tiêu chuẩn ML tương đương với việc chọn tín hiệu có khoảng cách Euclid ngắn nhất tới tín hiệu nhận được sR ρ
Công thức tính khoảng cách Euclid giữa tín hiệu nhận và tín hiệu mẫu là ρ = ( , , … , ) ρ1 ρ2 ρd
= ( , , … , )
si
si1
si2
sid
(ρ − ) =
d2
E
si
∑
d
j=1
( − )
ρj
sij
2
Tiêu chuẩn ML được tối ưu hóa thành = arg (ρ − ) sR min ∈M si d2
E
si
Các thành phần nhiễu rời rạc tuân theo phân phối Gaussian với kỳ vọng và phương sai nj μ = 0 =
σ2 N
0
2
12:04 27/11/25 Quiz | Quiz luyện tập | Chương trình học của IT4593 | MOOC daotao.ai https://soict.daotao.ai/courses/course-v1:SoICT+IT4593+2023-1-Chien/courseware/14fc10ad656a4eda9e839acee82b6485/aed8a40e7c5345bf8add25603ea82c79/?activate_block_id=block-v1%3ASoICT%2BIT4593… 1/4


![ce-quiz-c5 trang 1](../assets/ce-quiz-c5/p0001.webp)


## Trang 2
<a id="p2"></a>

Gửi
Multiple Choice
1 điểm (không tích lũy, không hiển thị kết quả
Câu 4: Sau khi chiếu tín hiệu nhận lên cơ sở trực chuẩn, ta thu được vector , trong đó là vector tín hiệu truyền đi (đã biết) và là vector nhiễu Gaussian. Giả sử , các thành phần vector nhiễu có đặc điểm nào sau đây?
Gửi
Multiple Choice
1 điểm (không tích lũy, không hiển thị kết quả
Câu 5: Vùng Voronoi là một khái niệm hình học được ứng dụng để trực quan hóa quá trình ra quyết định dựa trên tiêu chuẩn khoảng cách ngắn nhất. Điều nào sau đây là ĐÚNG về Vùng Voronoi trong bối cảnh này?
Gửi
Multiple Choice
1 điểm (không tích lũy, không hiển thị kết quả
Câu 6: Giả sử tập tín hiệu , phương sai nhiễu , và tín hiệu nhận được . Hãy xác định tín hiệu quyết định theo tiêu chuẩn ML.
Gửi
Multiple Choice
1 điểm (không tích lũy, không hiển thị kết quả
Câu 7: Điều nào sau đây mô tả ĐÚNG nhất về vai trò của đường biên Voronoi và ảnh hưởng của nhiễu Gaussian trong quá trình ra quyết định ở bộ thu sử dụng tiêu chuẩn khoảng cách ngắn nhất?
r (t) r = + n
s
T
s
T
n
=
s
T
si
nj
Thành phần là biến ngẫu nhiên Gaussian với kỳ vọng và phương sai nj
E [ ] =
rj
sij
=
σ2
j
N0
2
Hai thành phần tín hiệu nhiễu và (với ) là độc lập thống kê r i r j i ≠ j
Nếu ta biểu diễn tín hiệu nhận theo xác suất có mật độ chuẩn hóa điều kiện, thì có mật độ xác suất Gaussian đơn biến ρ (ρ ∣ = ) f r s
T
s
i
Mật độ xác suất tỷ lệ thuận với
(ρ ∣ = )
f
r
s
T
s
i
(ρ − )
d
2
E
s
i
V ( )
si
Vùng Voronoi là tập hợp các điểm trong không gian mà tại đó bộ thu ra quyết định chọn
V ( )
si
ρ R
2
=
sR
si
Vùng Voronoi là tập hợp các điểm có khoảng cách Euclid đến tín hiệu mẫu lớn hơn hoặc bằng khoảng cách đến bất kỳ tín hiệu mẫu nào khác , với
V ( )
si
ρ si
sj
j ≠ i
Ranh giới (boundary) của các vùng Voronoi được xác định bởi các điểm có khoảng cách bằng nhau đến hai hoặc nhiều tín hiệu mẫu lân cận si
Tiêu chuẩn quyết định dựa trên Vùng Voronoi có thể được viết gọn là: Với , nếu , ta chọn .
r = ρ ρ ∈ V ( )
si
=
sR
si
M = (−1, 0) , (1, 0) , (0, 1) , (0, −1) = 0.5
N
0
r = (0.5, 0.4)
(-1, 0)
(1, 0)
(0, 1)
(0, -1)
12:04 27/11/25 Quiz | Quiz luyện tập | Chương trình học của IT4593 | MOOC daotao.ai https://soict.daotao.ai/courses/course-v1:SoICT+IT4593+2023-1-Chien/courseware/14fc10ad656a4eda9e839acee82b6485/aed8a40e7c5345bf8add25603ea82c79/?activate_block_id=block-v1%3ASoICT%2BIT4593… 2/4


![ce-quiz-c5 trang 2](../assets/ce-quiz-c5/p0002.webp)


## Trang 3
<a id="p3"></a>

Gửi
Multiple Choice
1 điểm (không tích lũy, không hiển thị kết quả
Câu 8: Đối với mô hình kênh truyền AWGN, đâu là đại lượng thống kê đầy đủ giúp chúng ta có thể xác định được tín hiệu từ tín hiệu ?
Gửi
Multiple Choice
1 điểm (không tích lũy, không hiển thị kết quả
Câu 9: Xét tập tín hiệu sau đây trên không gian tín hiệu 2 chiều
.
Phát biểu nào sau đây là chính xác?
Gửi
Multiple Choice
1 điểm (không tích lũy, không hiển thị kết quả
Câu 10: Giả sử tín hiệu gửi đi nằm trong tập tín hiệu
.
Tín hiệu được gửi đi qua kênh AWGN, phương sai nhiễu và tín hiệu nhận được là . Tín hiệu quyết định theo tiêu chuẩn ML là:
Đường biên Voronoi dịch chuyển theo độ lớn của nhiễu để đảm bảo tỷ lệ lỗi bit (BER) luôn ở mức tối thiểu.
Đường biên Voronoi là ranh giới có định được xác định bởi vị trí hình học của các điểm tín hiệu mẫu; khi nhiễu tăng, xác suất tín hiệu thu vượt qua đường biên này sẽ tăng.
Vùng Voronoi mở rộng ra khi nhiễu tăng, làm tăng khoảng cách tối thiểu giữa các tín hiệu mẫu.
dmin
Đường biên Voronoi là tập hợp các điểm có xác suất hậu nghiệm bằng nhau, và nó luôn bằng không khi nhiễu AWGN tăng lên.
P r ( |r)
sT
s (t) r (t)
Bản thân tín hiệu thu được r (t)
Hình chiếu trực giao của lên không gian tín hiệu r (t) S
Cả hai đáp án trên
Không có đáp án đúng
M = { = (1, 0) , = (1, 1) , = (0, 1) , = (−1, 1) , = (−1, 0) , = (−1, −1) , = (0, −1) , = (1, −1)}
s1
s2
s3
s4
s5
s6
s7
s8
V ( ) ⊆ {(x, y) ∈ : x ≤ − , y ≥ }
s4
R
2 1
2
1
2
V ( ) ⊆ {(x, y) ∈ : x ≥ 0, y ≥ 0}
s2
R
2
V ( ) ⊆ {(x, y) ∈ : −1 ≤ x ≤ 0, 0 ≤ y ≤ 1}
s4
R
2
V ( ) ⊆ {(x, y) ∈ : + ≤ 1}
s4
R2
(x + 1)
2
(y − 1)
2
= { = (1, 0) , = ( , ) , = (0, 1) , = (− , ) , = (−1, 0) , = (− , − ) , = (0, −1) , = ( , − )}
M
¯ ¯
¯
¯
¯
s1
s2
2
√
2
2
√
2
s3
s4
2
√
2
2
√
2
s5
s6
2
√
2
2
√
2
s7
s8
2
√
2
2
√
2
= 0.5
N
0
r = (0.2, 0.7)
= (0, 1)
s3
= ( , )
s2
2
√
2
2
√
2
= (− , )
s4
2
√
2
2
√
2
12:04 27/11/25 Quiz | Quiz luyện tập | Chương trình học của IT4593 | MOOC daotao.ai https://soict.daotao.ai/courses/course-v1:SoICT+IT4593+2023-1-Chien/courseware/14fc10ad656a4eda9e839acee82b6485/aed8a40e7c5345bf8add25603ea82c79/?activate_block_id=block-v1%3ASoICT%2BIT4593… 3/4


![ce-quiz-c5 trang 3](../assets/ce-quiz-c5/p0003.webp)


## Trang 4
<a id="p4"></a>

Gửi
Multiple Choice
1 điểm (không tích lũy, không hiển thị kết quả
Câu 11: Xét tập tín hiệu sau đây trên không gian tín hiệu 1 chiều
.
Phát biểu nào sau đây là chính xác?
Gửi
Multiple Choice
1 điểm (không tích lũy, không hiển thị kết quả
Câu 12: Xét mô hình kênh truyền Rayleigh fading đơn giản có dạng
,
trong đó là hệ số fading Rayleigh, biểu diễn sự suy hao ngẫu nhiên của tín hiệu do môi trường truyền. Phát biểu nào sau đây là đúng?
= (1, 0)
s1
M = { = +α, = −α}, α > 0
s1
s2
V ( ) ⊆ {x ∈ R : x ≥ 0}
s2
V ( ) ⊆ {x ∈ R : x ≤ 0}
s2
V ( ) ⊆ {x ∈ R : x ≥ α}
s2
V ( ) ⊆ {x ∈ R : x ≤ −α}
s2
r (t) = h ⋅ s (t) + n (t)
h ∈ (0, 1)
Giả sử kênh truyền không có nhiễu, tín hiệu nhận được có biên độ nhỏ hơn tín hiệu đã truyền r (t) s (t)
Giả sử kênh truyền không có nhiễu, nếu như tín hiệu là một tín hiệu năng lượng thì tín hiệu nhận được cũng là một tín hiệu năng lượng và có năng lượng ít hơn so với s (t) r (t) s (t)
Giả sử là nhiễu Gaussian với kỳ vọng bằng 0 và phương sai bằng , khi đó tiêu chuẩn ML vẫn tương đương với việc tìm tín hiệu sao cho nhỏ nhất n (t)
N0
2
s
(r, s)
dE
Tỷ lệ nhiễu trên tín hiệu (SNR) của mô hình kênh truyền Rayleigh fading này luôn lớn hơn tỷ lệ nhiễu trên tín hiệu (SNR) của kênh truyền AWGN với cùng loại nhiễu
12:04 27/11/25 Quiz | Quiz luyện tập | Chương trình học của IT4593 | MOOC daotao.ai https://soict.daotao.ai/courses/course-v1:SoICT+IT4593+2023-1-Chien/courseware/14fc10ad656a4eda9e839acee82b6485/aed8a40e7c5345bf8add25603ea82c79/?activate_block_id=block-v1%3ASoICT%2BIT4593… 4/4


![ce-quiz-c5 trang 4](../assets/ce-quiz-c5/p0004.webp)
