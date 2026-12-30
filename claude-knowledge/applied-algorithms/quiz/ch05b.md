# Chương 5b: câu trắc nghiệm

Claude soạn dựa trên slide. Bấm "Đáp án" để xem giải thích.

## Luồng và lát cắt

**Câu 1** (Dễ). Luồng hợp lệ trên mạng phải thỏa mãn những điều kiện nào?

- A. Không vượt quá khả năng thông qua, và tại đỉnh trung gian luồng vào bằng luồng ra
- B. Luồng trên mọi cung bằng khả năng thông qua
- C. Tại mọi đỉnh, kể cả `s` và `t`, luồng vào bằng luồng ra
- D. Luồng trên mọi cung phải lớn hơn 0

<details><summary>Đáp án</summary>

**A**. Đây là ràng buộc dung lượng và ràng buộc cân bằng luồng.

- B: Cung không bắt buộc bão hòa.
- C: s phát ra và t thu vào nên không cân bằng (trừ luồng 0).
- D: Luồng có thể bằng 0.

Slide: W12 s5–11

</details>

**Câu 2** (Dễ). Khả năng thông qua của lát cắt `(S, T)` được tính thế nào?

- A. Tổng khả năng thông qua mọi cung giữa hai tập
- B. Số cung đi từ `S` sang `T`
- C. Tổng khả năng thông qua các cung đi từ `S` sang `T`
- D. Tổng khả năng thông qua cung `S→T` trừ cung `T→S`

<details><summary>Đáp án</summary>

**C**. Các cung chiều T sang S không được tính.

- A: Tính thừa các cung chiều ngược.
- B: Cần cộng khả năng thông qua, không phải đếm cung.
- D: Đó là cách tính giá trị luồng qua lát cắt, không phải khả năng thông qua.

Slide: W12 s5–11

</details>

**Câu 3** (Trung bình). Nếu có luồng giá trị 12 và một lát cắt có khả năng thông qua 12 thì kết luận được gì?

- A. Mọi lát cắt đều có khả năng thông qua 12
- B. Luồng cực đại và lát cắt cực tiểu đều bằng 12
- C. Chưa kết luận được gì
- D. Luồng cực đại lớn hơn 12

<details><summary>Đáp án</summary>

**B**. Mọi luồng ≤ mọi lát cắt, nên khi bằng nhau thì cả hai đều tối ưu.

- A: Các lát cắt khác có thể lớn hơn.
- C: Dấu bằng chính là chứng nhận tối ưu.
- D: Lát cắt 12 chặn trên mọi luồng.

Slide: W12 s5–11

</details>

## Đồ thị tăng luồng, Ford–Fulkerson

**Câu 4** (Dễ). Cung `(u, v)` có khả năng thông qua 10 và đang có luồng 4. Trên đồ thị tăng luồng có những cung nào?

- A. `u→v` dung lượng 10 và `v→u` dung lượng 4
- B. `u→v` dung lượng 6 và `v→u` dung lượng 4
- C. `u→v` dung lượng 4 và `v→u` dung lượng 6
- D. Chỉ `u→v` dung lượng 6

<details><summary>Đáp án</summary>

**B**. Còn đẩy thêm được 6, và có thể rút lại tối đa 4.

- A: Phần đã dùng phải trừ khỏi 10.
- C: Đảo hai giá trị.
- D: Thiếu cung ngược để hủy luồng đã đẩy.

Slide: W12 s12–19

</details>

**Câu 5** (Trung bình). Đường tăng luồng `s→a→b→t` có dung lượng dư 7, 3, 5. Sau khi tăng luồng, dung lượng dư của ba cung là gì?

- A. 4, 0, 2
- B. 10, 6, 8
- C. 7, 0, 5
- D. 0, 0, 0

<details><summary>Đáp án</summary>

**A**. Tăng thêm min(7, 3, 5) = 3 trên cả đường.

- B: Dung lượng chiều thuận giảm, chiều ngược mới tăng.
- C: Phải trừ trên mọi cung của đường.
- D: Không thể đẩy quá cung hẹp nhất.

Slide: W12 s12–19

</details>

**Câu 6** (Trung bình). Vì sao Ford–Fulkerson có thể rất chậm hoặc không dừng?

- A. Vì phải thử mọi lát cắt
- B. Vì đồ thị tăng luồng luôn lớn dần
- C. Vì mỗi lần tăng luồng tốn thời gian hàm mũ
- D. Vì số lần tăng luồng phụ thuộc độ lớn của khả năng thông qua

<details><summary>Đáp án</summary>

**D**. Với số nguyên có thể cần tới cỡ C lần; với số vô tỉ có thể không dừng (s18, s19).

- A: Thuật toán không duyệt các lát cắt.
- B: Nó có tối đa 2|E| cung.
- C: Tìm một đường tăng chỉ tốn O(|E|).

Slide: W12 s12–19

</details>

## Edmonds–Karp

**Câu 7** (Dễ). Edmonds–Karp khác Ford–Fulkerson tổng quát ở điểm nào?

- A. Luôn chọn đường có dung lượng lớn nhất
- B. Chỉ dùng cho đồ thị hai phía
- C. Luôn chọn đường tăng luồng ít cung nhất bằng BFS
- D. Không dùng đồ thị tăng luồng

<details><summary>Đáp án</summary>

**C**. Nhờ đó số lần tăng luồng là O(|V|·|E|), không phụ thuộc khả năng thông qua.

- A: Đó là một biến thể khác (chọn đường "rộng" nhất).
- B: Dùng cho mọi mạng.
- D: Vẫn dùng đồ thị tăng luồng.

Slide: W12 s20

</details>

**Câu 8** (Trung bình). Mạng: `s→a (10), s→b (5), a→b (4), a→t (6), b→t (8)`. Luồng cực đại bằng bao nhiêu?

- A. 11
- B. 18
- C. 15
- D. 14

<details><summary>Đáp án</summary>

**D**. Chặn bởi các cung vào t: 6 + 8 = 14, đạt được bằng s→a = 9 (6 tới t, 3 qua b) và s→b = 5.

- A: Bỏ qua phần luồng đi a→b→t.
- B: Cung a→b không làm tăng lượng vào t quá 14.
- C: Tổng khả năng ra khỏi s là 15 nhưng vào t chỉ được 14.

Slide: W12 s20

</details>

**Câu 9** (Trung bình). Khi có nhiều cung song song cùng chiều `u→v`, lưu bằng ma trận `cap` phải làm gì?

- A. `cap[u][v] = max(cap[u][v], c)`
- B. `cap[u][v] += c`
- C. `cap[v][u] += c`
- D. `cap[u][v] = c`

<details><summary>Đáp án</summary>

**B**. Tổng khả năng của các cung song song được cộng dồn.

- A: Chỉ giữ một cung lớn nhất.
- C: Sai chiều cung.
- D: Cung sau ghi đè cung trước, luồng cực đại bị thiếu.

Slide: W12 s20

</details>

## Cặp ghép hai phía, đường mở

**Câu 10** (Dễ). Đường mở (augmenting path) đối với cặp ghép `M` là đường như thế nào?

- A. Bắt đầu và kết thúc ở đỉnh chưa ghép, các cạnh luân phiên không thuộc và thuộc `M`
- B. Chỉ gồm các cạnh thuộc `M`
- C. Đi qua mọi đỉnh của đồ thị
- D. Bắt đầu ở đỉnh đã ghép và kết thúc ở đỉnh chưa ghép

<details><summary>Đáp án</summary>

**A**. Đổi trạng thái các cạnh trên đường làm |M| tăng đúng 1.

- B: Các cạnh của M không kề nhau nên không tạo đường dài.
- C: Đó là đường Hamilton.
- D: Đổi trạng thái không làm tăng số cạnh ghép.

Slide: W12 s22–24

</details>

**Câu 11** (Trung bình). Đỉnh trái 1, 2, 3; cạnh `1-a, 1-b, 2-a, 3-b, 3-c`. Kích thước cặp ghép cực đại là bao nhiêu?

- A. 1
- B. 5
- C. 3
- D. 2

<details><summary>Đáp án</summary>

**C**. 1-b, 2-a, 3-c.

- A: Có nhiều cạnh rời nhau.
- B: Là số cạnh, nhiều cạnh chung đỉnh.
- D: Ghép 1-a trước thì phải dùng đường mở 2-a-1-b để sửa.

Slide: W12 s22–24

</details>

**Câu 12** (Trung bình). Có thể tìm cặp ghép cực đại không trọng số bằng luồng cực đại. Khả năng thông qua của các cung nên đặt thế nào?

- A. Mọi cung bằng vô cùng
- B. Mọi cung bằng 1: `s→trái`, `trái→phải`, `phải→t`
- C. Cung `s→trái` bằng bậc của đỉnh, còn lại bằng 1
- D. Cung `trái→phải` bằng 0

<details><summary>Đáp án</summary>

**B**. Mỗi đỉnh được ghép tối đa một lần.

- A: Không còn ràng buộc mỗi đỉnh một cạnh.
- C: Một đỉnh trái sẽ được ghép nhiều lần.
- D: Không có luồng nào đi qua được.

Slide: W12 s22–24

</details>

## Thuật toán Hungary

**Câu 13** (Dễ). Trong thuật toán Hungary tìm cặp ghép trọng số lớn nhất, nhãn đỉnh ban đầu được đặt thế nào?

- A. Mọi nhãn bằng 0
- B. `l(x)` bằng trọng số nhỏ nhất của cạnh kề `x`, `l(y) = 0`
- C. `l(x) = l(y) = 1`
- D. `l(x)` bằng trọng số lớn nhất của cạnh kề `x`, `l(y) = 0`

<details><summary>Đáp án</summary>

**D**. Bảo đảm l(x) + l(y) ≥ w(x, y) với mọi cạnh (s26).

- A: Vi phạm điều kiện khi có trọng số dương.
- B: Tổng nhãn có thể nhỏ hơn trọng số cạnh.
- C: Không bảo đảm điều kiện với trọng số lớn.

Slide: W12 s25–36

</details>

**Câu 14** (Trung bình). Đồ thị bình đẳng gồm những cạnh nào?

- A. Các cạnh có `l(x) + l(y) = w(x, y)`
- B. Các cạnh có trọng số bằng nhau
- C. Các cạnh có `l(x) + l(y) > w(x, y)`
- D. Các cạnh có `l(x) = l(y)`

<details><summary>Đáp án</summary>

**A**. Cặp ghép hoàn hảo chỉ gồm các cạnh này là cặp ghép có tổng trọng số lớn nhất.

- B: Bình đẳng nói về quan hệ giữa nhãn và trọng số.
- C: Những cạnh này còn "dư", chưa được dùng.
- D: Không yêu cầu hai nhãn bằng nhau.

Slide: W12 s25–36

</details>

**Câu 15** (Trung bình). Khi không tìm được đường mở, với `S` là các đỉnh X và `T` là các đỉnh Y trên cây, nhãn được sửa thế nào?

- A. Đặt lại mọi nhãn về 0
- B. Giảm `Δ` cho mọi đỉnh
- C. Giảm `Δ` cho đỉnh thuộc `S`, tăng `Δ` cho đỉnh thuộc `T`
- D. Tăng `Δ` cho đỉnh thuộc `S`, giảm `Δ` cho đỉnh thuộc `T`

<details><summary>Đáp án</summary>

**C**. Cạnh trong cây giữ nguyên tổng nhãn, đồng thời ít nhất một cạnh mới xuất hiện (s27).

- A: Mất toàn bộ tiến độ và vi phạm điều kiện nhãn.
- B: Vi phạm điều kiện tổng nhãn ≥ trọng số.
- D: Ngược dấu, không tạo thêm cạnh bình đẳng cần tìm.

Slide: W12 s25–36

</details>

**Câu 16** (Trung bình). Ma trận trọng số `[[7, 5], [6, 1]]`. Cặp ghép hoàn hảo có tổng trọng số lớn nhất là bao nhiêu?

- A. 8
- B. 11
- C. 12
- D. 13

<details><summary>Đáp án</summary>

**B**. Chọn 5 + 6 = 11; chọn cạnh lớn nhất trước chỉ được 7 + 1 = 8.

- A: Là kết quả khi tham lam lấy 7 trước.
- C: 7 và 5 cùng hàng nên không chọn được cả hai.
- D: 7 và 6 cùng cột nên không chọn được cả hai.

Slide: W12 s25–36

</details>
