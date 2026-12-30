# Chương 4c: câu trắc nghiệm

Claude soạn dựa trên slide. Bấm "Đáp án" để xem giải thích.

## Nguyên lý quy hoạch động

**Câu 1** (Dễ). Khi nào quy hoạch động có lợi hơn đệ quy thông thường?

- A. Khi dữ liệu đầu vào đã sắp xếp
- B. Khi các bài toán con lặp lại nhiều lần
- C. Khi bài toán không có công thức truy hồi
- D. Khi các bài toán con độc lập, không trùng nhau

<details><summary>Đáp án</summary>

**B**. Lưu kết quả giúp mỗi bài toán con chỉ tính một lần.

- A: Không liên quan.
- C: Quy hoạch động cần công thức truy hồi.
- D: Lúc đó chia để trị là đủ, lưu lại không giúp gì.

Slide: W8–9 s7–18

</details>

**Câu 2** (Trung bình). Hàm đệ quy có nhớ dùng `mem` khởi tạo bằng −1. Điều kiện đúng để dùng lại kết quả đã lưu là gì?

- A. `if (mem[n] == 0) return 0;`
- B. `if (mem[n] != -1) return mem[n];`
- C. `if (mem[n] == -1) return mem[n];`
- D. `if (n != -1) return mem[n];`

<details><summary>Đáp án</summary>

**B**. Khác −1 nghĩa là đã tính. Slide s17, s32, s39 viết nhầm thành `== -1`.

- A: Ô chưa tính có giá trị −1, không phải 0.
- C: Trả ngay −1 khi chưa tính, kết quả sai.
- D: n luôn khác −1 nên trả về ô chưa tính.

Slide: W8–9 s7–18

</details>

**Câu 3** (Trung bình). Đoạn mã sau in ra gì?
```cpp
int calls = 0;
function<int(int)> F = [&](int n) -> int {
    calls++;
    if (n <= 2) return 1;
    return F(n - 1) + F(n - 2);
};
int r = F(6);
cout << r << ' ' << calls;
```

- A. 8 6
- B. 5 9
- C. 8 9
- D. 8 15

<details><summary>Đáp án</summary>

**D**. F(6) = 8; số lời gọi khi không có nhớ là 2·F(6) − 1 = 15.

- A: Chỉ có thể ít lời gọi như vậy khi lưu kết quả hoặc dùng vòng lặp.
- B: F(6) là 8, còn 5 là F(5).
- C: Là số lời gọi 2n − 3 = 9 khi có nhớ.

Slide: W8–9 s7–18

</details>

## Đoạn con tổng lớn nhất (Kadane)

**Câu 4** (Dễ). `MaxSum(i)` là tổng lớn nhất của đoạn con **kết thúc tại** `i`. Công thức truy hồi là gì?

- A. `max(a[i], a[i] + MaxSum(i-1))`
- B. `max(MaxSum(i-1), a[i] + MaxSum(i-1))`
- C. `max(0, a[i])`
- D. `a[i] + MaxSum(i-1)`

<details><summary>Đáp án</summary>

**A**. Hoặc bắt đầu đoạn mới tại i, hoặc nối dài đoạn tốt nhất kết thúc tại i − 1.

- B: Vế đầu là đoạn không kết thúc tại i, công thức sai ở s20.
- C: Bỏ qua khả năng nối với các phần tử phía trước.
- D: Không cho phép bắt đầu lại khi tổng trước đó âm.

Slide: W8–9 s19–27

</details>

**Câu 5** (Trung bình). Với `a = [-2, 3, -1, 4, -6, 5]`, dãy giá trị `MaxSum(1..6)` là gì?

- A. −2, 1, 0, 4, −2, 3
- B. −2, 3, 3, 6, 6, 6
- C. −2, 3, 2, 6, 0, 5
- D. 0, 3, 2, 6, 0, 5

<details><summary>Đáp án</summary>

**C**. Mỗi giá trị là max(a[i], a[i] + giá trị trước): 3, 3−1, 2+4, 6−6, max(5, 0+5).

- A: Đây là mảng cộng dồn.
- B: Đây là giá trị lớn nhất tính đến i, không phải đoạn kết thúc tại i.
- D: Đoạn phải khác rỗng nên MaxSum(1) = −2.

Slide: W8–9 s19–27

</details>

**Câu 6** (Trung bình). Dãy toàn số âm `[-5, -2, -8]`, đoạn phải khác rỗng. Khởi tạo `ans = 0` cho kết quả gì?

- A. −5
- B. 0, sai vì đáp án đúng là −2
- C. −2, đúng
- D. −15

<details><summary>Đáp án</summary>

**B**. Không có đoạn khác rỗng nào có tổng 0; phải khởi tạo ans = MaxSum(1).

- A: Là phần tử đầu, không phải lớn nhất.
- C: Mọi MaxSum(i) đều âm nên ans không bao giờ được cập nhật khỏi 0.
- D: Là tổng cả dãy.

Slide: W8–9 s19–27

</details>

## Đổi tiền quy hoạch động

**Câu 7** (Dễ). `MinCoin(i, x)` là số đồng ít nhất để đổi `x` bằng `i` mệnh giá đầu (không giới hạn số lượng). Công thức là gì?

- A. `min(1 + MinCoin(i, x - D[i]), MinCoin(i-1, x))`
- B. `min(1 + MinCoin(i-1, x - D[i]), MinCoin(i-1, x))`
- C. `MinCoin(i, x - D[i]) + MinCoin(i-1, x)`
- D. `1 + MinCoin(i, x - D[i])`

<details><summary>Đáp án</summary>

**A**. Hoặc dùng thêm một đồng D[i] và vẫn được dùng tiếp, hoặc bỏ hẳn mệnh giá i.

- B: Chỉ cho dùng mỗi mệnh giá tối đa một lần (kiểu cái túi 0/1).
- C: Đây là dạng đếm số cách, không phải tìm ít đồng nhất.
- D: Bắt buộc luôn dùng D[i], bỏ sót phương án không dùng.

Slide: W8–9 s29–34

</details>

**Câu 8** (Trung bình). Mệnh giá `{1, 4, 6}`, số tiền 8. Số đồng ít nhất là bao nhiêu?

- A. 3
- B. 4
- C. 2
- D. 8

<details><summary>Đáp án</summary>

**C**. 4 + 4; tham lam sẽ cho 6 + 1 + 1 (3 đồng).

- A: Là kết quả của tham lam.
- B: Có nhiều cách ít đồng hơn.
- D: Toàn đồng 1.

Slide: W8–9 s29–34

</details>

**Câu 9** (Trung bình). Đếm số cách đổi tiền **không phân biệt thứ tự**: vòng lặp nào đúng?

- A. Ngoài: số tiền; trong: từng mệnh giá, `f[x] += f[x - d]`
- B. Ngoài: từng mệnh giá; trong: số tiền giảm dần, `f[x] += f[x - d]`
- C. Chỉ một vòng theo số tiền, `f[x] = f[x - 1] + 1`
- D. Ngoài: từng mệnh giá; trong: số tiền tăng dần, `f[x] += f[x - d]`

<details><summary>Đáp án</summary>

**D**. Mỗi tổ hợp được đếm một lần vì các mệnh giá được xét theo thứ tự cố định.

- A: Đếm cả thứ tự: 1 + 2 và 2 + 1 thành hai cách.
- B: Mỗi mệnh giá chỉ dùng được tối đa một lần.
- C: Không xét tới các mệnh giá.

Slide: W8–9 s29–34

</details>

## Dãy con tăng dài nhất (LIS)

**Câu 10** (Dễ). `LIS(i)` trong slide có nghĩa là gì?

- A. Độ dài dãy con tăng dài nhất trong `i` phần tử đầu
- B. Độ dài dãy con tăng dài nhất **kết thúc tại** phần tử thứ `i`
- C. Độ dài dãy con tăng dài nhất bắt đầu từ `i`
- D. Phần tử cuối của dãy con tăng dài nhất

<details><summary>Đáp án</summary>

**B**. Vì vậy đáp án cuối là max của LIS(i) với mọi i.

- A: Định nghĩa này không biết phần tử cuối nên không viết được truy hồi đơn giản.
- C: Cũng dùng được nhưng không phải định nghĩa của slide.
- D: Đó là giá trị, không phải độ dài.

Slide: W8–9 s35–44

</details>

**Câu 11** (Trung bình). Dãy `[5, 2, 8, 6, 3, 6, 9, 7]` có dãy con tăng chặt dài nhất bao nhiêu phần tử?

- A. 5
- B. 8
- C. 4
- D. 3

<details><summary>Đáp án</summary>

**C**. Ví dụ 2, 3, 6, 9 hoặc 2, 3, 6, 7.

- A: Không chọn được cả 9 và 7 vì 9 đứng trước 7.
- B: Dãy không tăng toàn bộ.
- D: Có dãy dài hơn, ví dụ 2, 3, 6, 7.

Slide: W8–9 s35–44

</details>

**Câu 12** (Trung bình). Thuật toán LIS O(n log n) dùng mảng `tails` và `lower_bound`. Đổi `lower_bound` thành `upper_bound` thì kết quả là gì?

- A. Độ dài dãy con **không giảm** dài nhất
- B. Thuật toán sai hoàn toàn
- C. Không thay đổi
- D. Độ dài dãy con giảm dài nhất

<details><summary>Đáp án</summary>

**A**. Phần tử bằng nhau được nối thêm thay vì thay thế.

- B: Vẫn đúng, nhưng cho bài toán khác.
- C: Khác nhau khi dãy có phần tử bằng nhau, ví dụ [2, 2].
- D: Cần đảo dấu hoặc duyệt ngược.

Slide: W8–9 s35–44

</details>

**Câu 13** (Trung bình). Với dãy `[3, 4, 1, 2, 5]`, nội dung `tails` sau khi xét hết là gì?

- A. [1, 4, 5]
- B. [3, 4, 5]
- C. [1, 2, 3, 4, 5]
- D. [1, 2, 5]

<details><summary>Đáp án</summary>

**D**. [3] → [3,4] → [1,4] → [1,2] → [1,2,5].

- A: 2 đã thay 4 ở vị trí độ dài 2.
- B: Là một LIS nhưng tails lưu phần tử cuối nhỏ nhất cho mỗi độ dài.
- C: Độ dài tails bằng độ dài LIS là 3.

Slide: W8–9 s35–44

</details>

## Dãy con chung dài nhất (LCS)

**Câu 14** (Dễ). Khi `X[i] = Y[j]`, công thức LCS có thêm phương án nào?

- A. `2 + LCS(i-1, j-1)`
- B. `LCS(i-1, j) + LCS(i, j-1)`
- C. `1 + LCS(i-1, j)`
- D. `1 + LCS(i-1, j-1)`

<details><summary>Đáp án</summary>

**D**. Ghép hai ký tự bằng nhau rồi xét phần còn lại của cả hai xâu.

- A: Mỗi cặp ghép chỉ thêm một ký tự vào dãy chung.
- B: Đây không phải phép lấy tối ưu.
- C: Ký tự Y[j] có thể bị dùng lại.

Slide: W8–9 s45–52

</details>

**Câu 15** (Trung bình). LCS của `ABCBDAB` và `BDCABA` có độ dài bao nhiêu?

- A. 4
- B. 3
- C. 5
- D. 6

<details><summary>Đáp án</summary>

**A**. Ví dụ BCBA hoặc BDAB.

- B: Có dãy chung dài hơn, ví dụ BCBA.
- C: Không tồn tại dãy chung dài 5.
- D: Bằng cả xâu thứ hai, nhưng xâu này không phải dãy con của xâu đầu.

Slide: W8–9 s45–52

</details>

**Câu 16** (Trung bình). Hai xâu dài 10^4 ký tự, mảng `int mem[10005][10005]` tốn khoảng bao nhiêu bộ nhớ?

- A. 4 MB
- B. 40 MB
- C. 400 MB
- D. 100 MB

<details><summary>Đáp án</summary>

**C**. 10⁸ ô × 4 byte = 4 × 10⁸ byte, vượt giới hạn 256 MB thường gặp.

- A: Ứng với bảng 1000 × 1000.
- B: Thiếu một chữ số 0: 10⁴ × 10⁴ = 10⁸.
- D: Mới tính số ô, chưa nhân 4 byte.

Slide: W8–9 s45–52

</details>

## Quy hoạch động bitmask (TSP)

**Câu 17** (Dễ). Trong `TSP(i, S)`, `S` biểu diễn điều gì?

- A. Tổng chi phí đã đi
- B. Tập các đỉnh đã thăm, mỗi bit ứng với một đỉnh
- C. Đỉnh kế tiếp cần đi
- D. Số đỉnh đã thăm

<details><summary>Đáp án</summary>

**B**. Bit j bằng 1 nghĩa là đỉnh j đã thăm.

- A: Chi phí là giá trị của hàm, không phải tham số.
- C: Đỉnh kế tiếp là biến j trong vòng lặp.
- D: Chỉ biết số lượng thì không biết còn đỉnh nào.

Slide: W8–9 s53–63

</details>

**Câu 18** (Trung bình). `S = 13` (nhị phân 1101) với các đỉnh đánh số từ 0. Kết luận nào đúng?

- A. Đã thăm các đỉnh 0, 2, 3
- B. Đã thăm các đỉnh 1, 3, 4
- C. Chỉ còn đỉnh 0 chưa thăm
- D. Đã thăm các đỉnh 0, 1, 3

<details><summary>Đáp án</summary>

**A**. Bit 0, 2, 3 bằng 1.

- B: Đánh số từ 1 thay vì từ 0.
- C: Bit 0 bằng 1 nên đỉnh 0 đã thăm; đỉnh 1 mới chưa thăm.
- D: Đọc bit từ trái sang; bit 0 ở bên phải.

Slide: W8–9 s53–63

</details>

**Câu 19** (Trung bình). Độ phức tạp thời gian của quy hoạch động bitmask cho TSP là gì?

- A. O(n³)
- B. O(n² · 2^n)
- C. O(n · 2^n)
- D. O(n!)

<details><summary>Đáp án</summary>

**B**. Có n · 2ⁿ trạng thái, mỗi trạng thái thử n đỉnh kế tiếp.

- A: TSP là bài NP-khó, chưa biết thuật toán đa thức.
- C: Mới là số trạng thái, chưa nhân số phép chuyển.
- D: Là chi phí duyệt mọi hoán vị.

Slide: W8–9 s53–63

</details>

**Câu 20** (Trung bình). Biểu thức nào thêm đỉnh `j` vào tập `S`?

- A. `S | j`
- B. `S & (1 << j)`
- C. `S | (1 << j)`
- D. `S + j`

<details><summary>Đáp án</summary>

**C**. Phép OR bật bit j lên 1, giữ nguyên các bit khác.

- A: j cần được đổi thành 2^j trước.
- B: Dùng để kiểm tra bit j.
- D: Cộng j không tương ứng bật bit j.

Slide: W8–9 s53–63

</details>
