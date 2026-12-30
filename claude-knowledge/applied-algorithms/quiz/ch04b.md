# Chương 4b: câu trắc nghiệm

Claude soạn dựa trên slide. Bấm "Đáp án" để xem giải thích.

## Chia để trị và định lý thợ

**Câu 1** (Dễ). Ba bước của mô hình chia để trị theo thứ tự là gì?

- A. Chia bài toán, trị bài toán con, kết hợp kết quả
- B. Sắp xếp, tìm kiếm, in kết quả
- C. Kết hợp, chia, trị
- D. Thử, kiểm tra, quay lui

<details><summary>Đáp án</summary>

**A**. Đây là mô hình chung ở s5.

- B: Không phải mô hình tổng quát.
- C: Không thể kết hợp khi chưa có kết quả con.
- D: Đó là thuật toán quay lui.

Slide: W7 s4–11

</details>

**Câu 2** (Trung bình). `T(n) = 2T(n/2) + O(n)` có nghiệm nào?

- A. O(n²)
- B. O(n log n)
- C. O(n)
- D. O(log n)

<details><summary>Đáp án</summary>

**B**. a = 2, b = 2, k = 1: a = b^k nên T(n) = O(n^k log n). Đây là công thức của Merge Sort.

- A: Cần phần đệ quy hoặc kết hợp lớn hơn, ví dụ 4T(n/2) + O(n).
- C: Xảy ra khi phần kết hợp chỉ tốn O(1): T(n) = 2T(n/2) + O(1).
- D: Ứng với T(n) = T(n/2) + O(1).

Slide: W7 s4–11

</details>

**Câu 3** (Trung bình). `T(n) = 4T(n/2) + O(n)` có nghiệm nào?

- A. O(n log n)
- B. O(n²)
- C. O(n² log n)
- D. O(n)

<details><summary>Đáp án</summary>

**B**. a = 4 > b^k = 2 nên T(n) = O(n^(log₂4)) = O(n²).

- A: Đúng khi a = b^k, ở đây 4 ≠ 2.
- C: Hệ số log chỉ xuất hiện khi a = b^k, ví dụ 4T(n/2) + O(n²).
- D: Đúng khi a < b^k.

Slide: W7 s4–11

</details>

## Merge Sort

**Câu 4** (Dễ). Trộn hai dãy đã sắp xếp có độ dài `p` và `q` mất bao lâu?

- A. O(p × q)
- B. O(log(p + q))
- C. O((p + q) log(p + q))
- D. O(p + q)

<details><summary>Đáp án</summary>

**D**. Mỗi bước đưa một phần tử vào dãy kết quả.

- A: Không cần so mọi cặp vì hai dãy đã sắp xếp.
- B: Phải chép tất cả phần tử.
- C: Là chi phí sắp xếp lại từ đầu, không tận dụng thứ tự sẵn có.

Slide: W7 s12–15

</details>

**Câu 5** (Trung bình). Khi trộn nửa trái `[2, 6, 9]` với nửa phải `[1, 5, 7]`, có bao nhiêu cặp nghịch thế giữa hai nửa?

- A. 3
- B. 5
- C. 6
- D. 9

<details><summary>Đáp án</summary>

**C**. Phần tử 1 nhỏ hơn cả 3 phần tử trái, 5 nhỏ hơn 6 và 9, 7 nhỏ hơn 9: 3 + 2 + 1 = 6.

- A: Mới tính các cặp với phần tử 1.
- B: Bỏ sót cặp (9, 7).
- D: Là tổng số cặp, có cặp không phải nghịch thế như (2, 5).

Slide: W7 s12–15

</details>

**Câu 6** (Trung bình). Trong hàm trộn, dùng `if (A[i] <= A[j])` thay vì `<` có tác dụng gì?

- A. Giữ tính ổn định: phần tử bằng nhau ở nửa trái được lấy trước
- B. Làm thuật toán nhanh hơn
- C. Tránh vượt chỉ số mảng
- D. Cho phép sắp xếp giảm dần

<details><summary>Đáp án</summary>

**A**. Thứ tự ban đầu của các phần tử bằng nhau không đổi.

- B: Số bước trộn như nhau.
- C: Biên được kiểm tra bằng điều kiện của vòng lặp.
- D: Muốn giảm dần phải đảo chiều so sánh.

Slide: W7 s12–15

</details>

## Đoạn con tổng lớn nhất (chia để trị)

**Câu 7** (Dễ). Đoạn con tổng lớn nhất đi qua điểm giữa `m` được tính thế nào?

- A. Tổng toàn bộ dãy
- B. Giá trị lớn hơn trong hai kết quả đệ quy
- C. Tổng lớn nhất của đoạn kết thúc tại `m` cộng tổng lớn nhất của đoạn bắt đầu tại `m + 1`
- D. Tổng của hai kết quả đệ quy trái và phải

<details><summary>Đáp án</summary>

**C**. Hai phần độc lập nên tối ưu riêng rồi cộng lại, tổng O(n).

- A: Dãy có số âm nên đoạn tốt nhất không nhất thiết là cả dãy.
- B: Bỏ sót đoạn vắt qua điểm giữa.
- D: Hai đoạn tối ưu đó có thể không liền nhau.

Slide: W7 s16–19

</details>

**Câu 8** (Trung bình). Dãy `[4, -5, 3, 2 | -1, 6, -8, 1]` chia ở giữa. Tổng lớn nhất của đoạn đi qua điểm giữa là bao nhiêu?

- A. 10
- B. 5
- C. 9
- D. 11

<details><summary>Đáp án</summary>

**A**. Bên trái tốt nhất 3 + 2 = 5, bên phải tốt nhất −1 + 6 = 5.

- B: Mới là tổng của một bên.
- C: Lấy cả 4 và −5 làm tổng bên trái giảm còn 4.
- D: Không thể bỏ −1 vì đoạn phải liên tiếp.

Slide: W7 s16–19

</details>

## Tìm kiếm nhị phân

**Câu 9** (Dễ). Điều kiện để tìm kiếm nhị phân trên câu trả lời dùng được là gì?

- A. Dãy đầu vào đã sắp xếp
- B. Chỉ có một nghiệm duy nhất
- C. Miền tìm kiếm là số nguyên
- D. Vị từ `P(x)` đơn điệu: chỉ đổi giá trị đúng/sai một lần

<details><summary>Đáp án</summary>

**D**. Nhờ vậy mỗi lần thử loại được một nửa khoảng.

- A: Chỉ cần vị từ đơn điệu, dữ liệu gốc không cần có thứ tự.
- B: Có thể có nhiều giá trị thỏa mãn, ta tìm giá trị biên.
- C: Áp dụng được cả với số thực.

Slide: W7 s21–30

</details>

**Câu 10** (Trung bình). Tìm `x` **lớn nhất** thỏa mãn `P(x)` (dạng T…TF…F) bằng `if (P(mid)) lo = mid; else hi = mid - 1;`. Phải tính `mid` thế nào?

- A. `mid = hi`
- B. `mid = lo + (hi - lo + 1) / 2`
- C. `mid = (hi - lo) / 2`
- D. `mid = lo + (hi - lo) / 2`

<details><summary>Đáp án</summary>

**B**. Làm tròn lên; nếu làm tròn xuống thì khi `hi = lo + 1`, `mid = lo` và khoảng không thu hẹp.

- A: Mỗi bước chỉ giảm 1, thành tìm tuần tự.
- C: Quên cộng lo nên mid có thể nằm ngoài khoảng.
- D: Gây lặp vô hạn khi còn hai phần tử và P(lo) đúng.

Slide: W7 s21–30

</details>

**Câu 11** (Trung bình). Đoạn mã sau in ra gì?
```cpp
vector<int> a = {1, 3, 3, 3, 5, 8};
int lo = 0, hi = 6;
while (lo < hi) {
    int mid = (lo + hi) / 2;
    if (a[mid] >= 3) hi = mid;
    else lo = mid + 1;
}
cout << lo;
```

- A. 1
- B. 2
- C. 4
- D. 3

<details><summary>Đáp án</summary>

**A**. Tìm vị trí đầu tiên có giá trị ≥ 3, chính là chỉ số 1.

- B: mid có thể rơi vào 2 nhưng thuật toán còn thu hẹp tiếp về bên trái.
- C: Là vị trí đầu tiên có giá trị lớn hơn 3.
- D: Là vị trí cuối cùng của giá trị 3.

Slide: W7 s21–30

</details>

**Câu 12** (Trung bình). Tìm nghiệm thực trên đoạn dài 1000 với sai số 10^−6 bằng chia đôi cần khoảng bao nhiêu bước?

- A. 10^9
- B. 1000
- C. 30
- D. 10

<details><summary>Đáp án</summary>

**C**. log₂(1000 / 10⁻⁶) = log₂(10⁹) ≈ 29.9.

- A: Là số bước nếu duyệt tuần tự với bước 10⁻⁶.
- B: Độ dài giảm một nửa mỗi bước nên cần ít hơn nhiều.
- D: log₂(1000) ≈ 10 mới chỉ thu đoạn về độ dài 1.

Slide: W7 s21–30

</details>

## Lũy thừa nhị phân

**Câu 13** (Dễ). Vì sao `return Pow(x, n/2) * Pow(x, n/2);` không nhanh hơn vòng lặp thông thường?

- A. Vì độ sâu đệ quy là n
- B. Vì n/2 bị làm tròn
- C. Vì phép nhân tốn O(n)
- D. Vì gọi đệ quy hai lần nên T(n) = 2T(n/2) + O(1) = O(n)

<details><summary>Đáp án</summary>

**D**. Phải lưu kết quả vào biến rồi bình phương để chỉ gọi một lần.

- A: Độ sâu chỉ là log₂n; vấn đề là số lời gọi.
- B: Làm tròn ảnh hưởng tính đúng khi n lẻ, không ảnh hưởng độ phức tạp.
- C: Phép nhân số nguyên thường là O(1).

Slide: W7 s33–37

</details>

**Câu 14** (Trung bình). Đoạn mã sau in ra gì?
```cpp
int calls = 0;
function<long long(long long, int)> Pow = [&](long long x, int n) -> long long {
    calls++;
    if (n == 0) return 1;
    long long t = Pow(x, n / 2);
    return n % 2 ? t * t * x : t * t;
};
long long r = Pow(3, 5);
cout << r << ' ' << calls;
```

- A. 243 3
- B. 243 4
- C. 81 4
- D. 243 5

<details><summary>Đáp án</summary>

**B**. Các lời gọi với n = 5, 2, 1, 0; 3⁵ = 243.

- A: Còn thiếu lời gọi ở trường hợp cơ sở n = 0.
- C: Quên nhân thêm x khi n lẻ.
- D: Số lời gọi là ⌊log₂5⌋ + 2 = 4, không phải n.

Slide: W7 s33–37

</details>

**Câu 15** (Trung bình). Tính số Fibonacci thứ `n = 10^18` theo modulo nên dùng cách nào?

- A. Quy hoạch động với mảng n phần tử
- B. Vòng lặp cộng dồn hai biến
- C. Đệ quy trực tiếp
- D. Lũy thừa nhị phân trên ma trận 2 × 2

<details><summary>Đáp án</summary>

**D**. Chỉ cần khoảng 60 bước nhân ma trận.

- A: 10¹⁸ ô nhớ và bước tính là không thể.
- B: Vẫn cần 10¹⁸ bước.
- C: Số lời gọi tăng theo hàm mũ của n.

Slide: W7 s33–37

</details>

## Xâu Fibonacci

**Câu 16** (Trung bình). Với `G(1) = A`, `G(2) = B`, `G(n) = G(n-2) + G(n-1)`, xâu `G(6)` là gì?

- A. BABAB
- B. ABBABBAB
- C. BABABBAB
- D. ABBAB

<details><summary>Đáp án</summary>

**C**. G(3) = AB, G(4) = BAB, G(5) = ABBAB, G(6) = G(4) + G(5) = BAB + ABBAB.

- A: Độ dài phải là 8, không phải 5.
- B: Ghép ngược thứ tự thành G(5) + G(4).
- D: Là G(5).

Slide: W7 s38–41

</details>

**Câu 17** (Trung bình). Muốn tìm ký tự thứ `i` của `G(n)` khi `i > |G(n-2)|` thì đệ quy tới đâu?

- A. Ký tự thứ `i - |G(n-2)|` của `G(n-1)`
- B. Ký tự thứ `i` của `G(n-2)`
- C. Ký tự thứ `i - |G(n-1)|` của `G(n-2)`
- D. Ký tự thứ `i` của `G(n-1)`

<details><summary>Đáp án</summary>

**A**. G(n-2) đứng trước, bỏ qua phần này rồi tìm trong G(n-1).

- B: Đó là trường hợp i ≤ |G(n-2)|.
- C: Đúng nếu định nghĩa ghép theo thứ tự G(n-1) + G(n-2).
- D: Quên trừ độ dài phần đứng trước.

Slide: W7 s38–41

</details>
