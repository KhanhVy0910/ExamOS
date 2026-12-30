# Chương 4b: bài luyện code

Mỗi bài có 5 test. Không kèm lời giải.

## CH04B-01: Lũy thừa theo modulo

Chủ đề: Lũy thừa nhị phân. Độ khó: Dễ. Nguồn: Từ slide gốc (W7 s33–37).

Cho ba số nguyên `a`, `b`, `m`. Hãy tính giá trị của `a^b mod m`. Quy ước `0^0 mod m = 1 mod m`.

**Input**

Một dòng duy nhất chứa ba số nguyên `a`, `b`, `m`.

**Output**

Một số nguyên duy nhất trong đoạn `[0, m - 1]` là kết quả `a^b mod m`.

**Ràng buộc**

- `0 ≤ a ≤ 10^18`
- `0 ≤ b ≤ 10^18`
- `1 ≤ m ≤ 10^9 + 7`

**Test 1**

```text
2 10 1000
```

Kết quả:

```text
24
```

**Test 2**

```text
0 0 7
```

Kết quả:

```text
1
```

**Test 3**

```text
123456789 987654321 1
```

Kết quả:

```text
0
```

**Test 4**

```text
3 1000000000000000000 1000000007
```

Kết quả:

```text
246336683
```

**Test 5**

```text
1000000000000000000 123456789012345678 998244353
```

Kết quả:

```text
330004318
```

## CH04B-02: Đếm số cặp nghịch thế

Chủ đề: Merge Sort – nghịch thế. Độ khó: Trung bình. Nguồn: Bổ sung luyện tập.

Cho dãy số nguyên `a[1], a[2], ..., a[n]`. Một cặp chỉ số `(i, j)` được gọi là một **cặp nghịch thế** nếu `1 ≤ i < j ≤ n` và `a[i] > a[j]` (hai phần tử bằng nhau không tạo thành nghịch thế). Hãy đếm tổng số cặp nghịch thế của dãy.

**Input**

- Dòng 1: Số nguyên `n`.
- Dòng 2: `n` số nguyên `a[1], a[2], ..., a[n]`.

**Output**

Một số nguyên duy nhất là số cặp nghịch thế.

**Ràng buộc**

- `1 ≤ n ≤ 2 × 10^5`
- `-10^9 ≤ a[i] ≤ 10^9`

**Test 1**

```text
5
1 2 3 4 5
```

Kết quả:

```text
0
```

**Test 2**

```text
5
5 4 3 2 1
```

Kết quả:

```text
10
```

**Test 3**

```text
6
3 1 3 1 3 1
```

Kết quả:

```text
6
```

**Test 4**

```text
5
-1 -5 0 -10 2
```

Kết quả:

```text
4
```

**Test 5**

```text
8
8 4 2 1 7 3 6 5
```

Kết quả:

```text
15
```

## CH04B-03: Đoạn con liên tiếp có tổng lớn nhất

Chủ đề: Đoạn con tổng lớn nhất. Độ khó: Dễ. Nguồn: Từ slide gốc (W7 s16–19 & W8–9 s19–27).

Cho dãy số nguyên `a[1], a[2], ..., a[n]`. Hãy tìm tổng lớn nhất của một đoạn con liên tiếp **khác rỗng** `a[i..j]` (`1 ≤ i ≤ j ≤ n`).

**Input**

- Dòng 1: Số nguyên `n`.
- Dòng 2: `n` số nguyên `a[1], a[2], ..., a[n]`.

**Output**

Một số nguyên duy nhất là tổng lớn nhất tìm được.

**Ràng buộc**

- `1 ≤ n ≤ 2 × 10^5`
- `-10^9 ≤ a[i] ≤ 10^9`

**Test 1**

```text
9
-2 1 -3 4 -1 2 1 -5 4
```

Kết quả:

```text
6
```

**Test 2**

```text
5
-8 -3 -6 -2 -5
```

Kết quả:

```text
-2
```

**Test 3**

```text
1
-1000000000
```

Kết quả:

```text
-1000000000
```

**Test 4**

```text
4
1000000000 1000000000 1000000000 1000000000
```

Kết quả:

```text
4000000000
```

**Test 5**

```text
10
5 -2 3 -10 4 6 -1 2 -8 7
```

Kết quả:

```text
11
```

## CH04B-04: Vị trí đầu tiên và số lần xuất hiện

Chủ đề: Tìm kiếm nhị phân trên số nguyên. Độ khó: Dễ. Nguồn: W7 s22–26.

Cho dãy `a[1..n]` đã sắp xếp không giảm (có thể có phần tử bằng nhau) và `Q` giá trị `x`. Với mỗi `x`, in vị trí xuất hiện **đầu tiên** (từ `1`) và **số lần** xuất hiện của `x`. Nếu không có, in `-1 0`.

Gợi ý mục tiêu: O(log n) cho mỗi truy vấn.

**Input**

- Dòng 1: hai số nguyên `n` và `Q`.
- Dòng 2: `n` số nguyên không giảm.
- Dòng 3: `Q` giá trị `x`.

**Output**

`Q` dòng, mỗi dòng hai số.

**Ràng buộc**

- `1 ≤ n, Q ≤ 10^5`
- `|a[i]|, |x| ≤ 10^9`

**Test 1**

```text
5 4
2 4 4 7 9
4 2 5 9
```

Kết quả:

```text
2 2
1 1
-1 0
5 1
```

**Test 2**

```text
1 2
3
3 -3
```

Kết quả:

```text
1 1
-1 0
```

**Test 3**

```text
6 2
5 5 5 5 5 5
5 6
```

Kết quả:

```text
1 6
-1 0
```

**Test 4**

```text
24 8
1 1 2 4 4 4 4 5 6 6 6 7 8 9 9 9 9 9 10 10 10 11 11 12
0 8 7 8 6 13 0 1
```

Kết quả:

```text
-1 0
13 1
12 1
13 1
9 3
-1 0
-1 0
1 2
```

**Test 5**

```text
24 8
1 1 2 2 2 2 3 4 4 5 6 6 7 9 9 10 10 10 10 10 11 11 11 12
6 12 9 8 10 12 7 4
```

Kết quả:

```text
11 2
24 1
14 2
-1 0
16 5
24 1
13 1
8 2
```

## CH04B-05: Cắt gỗ

Chủ đề: Tìm kiếm nhị phân câu trả lời. Độ khó: Trung bình. Nguồn: W7 s30 (vận dụng).

Có `n` thanh gỗ dài `a[1..n]`. Cần cắt ra ít nhất `k` đoạn có **cùng độ dài nguyên** `L` (phần thừa bỏ đi, không được nối). Tìm `L` lớn nhất, hoặc in `0` nếu không cắt được với `L ≥ 1`.

**Input**

- Dòng 1: hai số nguyên `n` và `k`.
- Dòng 2: `n` số nguyên dương.

**Output**

Một số nguyên `L`.

**Ràng buộc**

- `1 ≤ n ≤ 10^5`, `1 ≤ k ≤ 10^14`
- `1 ≤ a[i] ≤ 10^9`

**Test 1**

```text
4 11
802 743 457 539
```

Kết quả:

```text
200
```

**Test 2**

```text
2 10
3 4
```

Kết quả:

```text
0
```

**Test 3**

```text
3 3
5 5 5
```

Kết quả:

```text
5
```

**Test 4**

```text
10 28
141 158 191 97 20 117 52 14 197 144
```

Kết quả:

```text
35
```

**Test 5**

```text
10 48
193 27 2 22 144 177 109 179 41 87
```

Kết quả:

```text
19
```

## CH04B-06: Nghiệm của phương trình bậc ba

Chủ đề: Tìm kiếm nhị phân trên số thực. Độ khó: Trung bình. Nguồn: W7 s27–29 (vận dụng).

Cho hai số nguyên `a ≥ 0`, `b ≥ 1`. Phương trình `x^3 + a·x = b` có đúng một nghiệm thực dương. Hãy tìm nghiệm đó bằng phương pháp chia đôi.

**Input**

Một dòng gồm hai số nguyên `a` và `b`.

**Output**

Nghiệm làm tròn đến đúng 4 chữ số thập phân.

**Ràng buộc**

- `0 ≤ a ≤ 1000`
- `1 ≤ b ≤ 10^9`

**Test 1**

```text
0 8
```

Kết quả:

```text
2.0000
```

**Test 2**

```text
1 1
```

Kết quả:

```text
0.6823
```

**Test 3**

```text
1000 1
```

Kết quả:

```text
0.0010
```

**Test 4**

```text
668 521375659
```

Kết quả:

```text
804.5770
```

**Test 5**

```text
772 637662656
```

Kết quả:

```text
860.4245
```

## CH04B-07: Ký tự thứ i của xâu Fibonacci

Chủ đề: Giảm để trị – xâu Fibonacci. Độ khó: Trung bình. Nguồn: W7 s38–41.

Dãy xâu được định nghĩa: `G(1) = A`, `G(2) = B`, `G(n) = G(n-2) + G(n-1)` (phép `+` là ghép xâu). Vài xâu đầu: `A, B, AB, BAB, ABBAB, ...`

Cho `T` truy vấn `(n, i)`, in ký tự thứ `i` (từ `1`) của `G(n)`.

**Input**

- Dòng 1: số nguyên `T`.
- `T` dòng tiếp theo: hai số nguyên `n i`.

**Output**

`T` dòng, mỗi dòng một ký tự `A` hoặc `B`.

**Ràng buộc**

- `1 ≤ T ≤ 10^4`
- `1 ≤ n ≤ 80`, `1 ≤ i ≤ |G(n)|`

**Test 1**

```text
5
1 1
2 1
5 1
6 5
6 8
```

Kết quả:

```text
A
B
A
B
B
```

**Test 2**

```text
2
3 1
3 2
```

Kết quả:

```text
A
B
```

**Test 3**

```text
2
80 1
80 23416728348467685
```

Kết quả:

```text
B
B
```

**Test 4**

```text
6
24 27223
63 6117307850527
34 1095858
22 1370
34 5233623
53 31593954267
```

Kết quả:

```text
B
A
A
B
B
B
```

**Test 5**

```text
6
22 13443
62 859056537519
63 1335467106386
68 45472701838288
29 288762
72 80779495391330
```

Kết quả:

```text
B
A
B
B
B
A
```

## CH04B-08: Fibonacci với n rất lớn

Chủ đề: Nhị phân hàm mũ trên ma trận. Độ khó: Khó. Nguồn: W7 s37 (vận dụng).

Dãy Fibonacci: `F(1) = F(2) = 1`, `F(n) = F(n-1) + F(n-2)`. Cho `n`, tính `F(n) mod (10^9 + 7)`.

Gợi ý mục tiêu: O(log n) bằng lũy thừa ma trận 2 × 2.

**Input**

Một số nguyên `n`.

**Output**

Một số nguyên là `F(n) mod (10^9 + 7)`.

**Ràng buộc**

- `1 ≤ n ≤ 10^18`

**Test 1**

```text
10
```

Kết quả:

```text
55
```

**Test 2**

```text
1
```

Kết quả:

```text
1
```

**Test 3**

```text
1000000000000000000
```

Kết quả:

```text
209783453
```

**Test 4**

```text
45529529994259164
```

Kết quả:

```text
624027884
```

**Test 5**

```text
43945088372008648
```

Kết quả:

```text
52730931
```
