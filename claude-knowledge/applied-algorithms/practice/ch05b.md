# Chương 5b: bài luyện code

Mỗi bài có 5 test. Không kèm lời giải.

## CH05B-01: Luồng cực đại trên mạng có hướng

Chủ đề: Luồng cực đại – Edmonds–Karp. Độ khó: Khó. Nguồn: Từ slide gốc (W12 s6–20).

Cho mạng có hướng gồm `n` đỉnh (đánh số `1..n`), `m` cung, đỉnh phát `s` và đỉnh thu `t` (`s ≠ t`). Mỗi cung có hướng `(u, v)` có khả năng thông qua `c ≥ 0` (có thể có nhiều cung cùng chiều giữa một cặp đỉnh — khả năng thông qua của chúng được cộng dồn; có thể có cả cung ngược chiều `(v, u)`). Hãy tính giá trị luồng cực đại có thể gửi từ `s` đến `t`.

**Input**

- Dòng 1: Bốn số nguyên `n`, `m`, `s`, `t`.
- `m` dòng tiếp theo: Mỗi dòng gồm ba số nguyên `u v c` mô tả một cung có hướng `u → v` khả năng thông qua `c`.

**Output**

Một số nguyên duy nhất là giá trị luồng cực đại từ `s` đến `t`.

**Ràng buộc**

- `2 ≤ n ≤ 500`
- `0 ≤ m ≤ 5000`
- `1 ≤ s, t, u, v ≤ n`, `s ≠ t`
- `0 ≤ c ≤ 10^9`

**Test 1**

```text
6 7 1 6
1 4 10
1 2 8
4 3 10
2 3 4
2 5 6
3 6 10
5 6 4
```

Kết quả:

```text
14
```

**Test 2**

```text
4 2 1 4
1 2 10
3 4 10
```

Kết quả:

```text
0
```

**Test 3**

```text
4 5 1 4
1 2 5
1 2 7
2 3 10
3 2 3
2 4 12
```

Kết quả:

```text
12
```

**Test 4**

```text
6 10 1 6
1 2 16
1 3 13
2 3 10
3 2 4
2 4 12
3 5 14
4 3 9
5 4 7
4 6 20
5 6 4
```

Kết quả:

```text
23
```

**Test 5**

```text
4 4 1 4
1 2 1000000000
1 3 1000000000
2 4 1000000000
3 4 1000000000
```

Kết quả:

```text
2000000000
```

## CH05B-02: Cặp ghép cực đại trên đồ thị hai phía

Chủ đề: Cặp ghép hai phía – Kuhn. Độ khó: Trung bình. Nguồn: Từ slide gốc (biến thể không trọng số W12).

Cho đồ thị hai phía gồm tập đỉnh trái `L = {1, ..., n}`, tập đỉnh phải `R = {1, ..., m}` và `k` cạnh nối một đỉnh thuộc `L` với một đỉnh thuộc `R` (đầu vào có thể có cạnh lặp). Hãy tìm số lượng cạnh lớn nhất có thể chọn sao cho không có hai cạnh nào dùng chung đỉnh.

**Input**

- Dòng 1: Ba số nguyên `n`, `m`, `k`.
- `k` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `u v` (`u ∈ L`, `v ∈ R`) biểu diễn một cạnh.

**Output**

Một số nguyên duy nhất là kích thước cặp ghép cực đại.

**Ràng buộc**

- `1 ≤ n, m ≤ 500`
- `0 ≤ k ≤ 5000`
- `1 ≤ u ≤ n`, `1 ≤ v ≤ m`

**Test 1**

```text
3 3 3
1 1
2 2
3 3
```

Kết quả:

```text
3
```

**Test 2**

```text
3 4 5
1 1
1 1
2 2
2 3
3 4
```

Kết quả:

```text
3
```

**Test 3**

```text
3 3 0
```

Kết quả:

```text
0
```

**Test 4**

```text
4 4 7
1 1
1 2
2 1
3 2
3 3
4 3
4 4
```

Kết quả:

```text
4
```

**Test 5**

```text
5 4 6
1 1
2 1
3 1
4 2
4 3
5 4
```

Kết quả:

```text
3
```

## CH05B-03: Lát cắt cực tiểu

Chủ đề: Luồng cực đại – lát cắt cực tiểu. Độ khó: Khó. Nguồn: W12 s9–16.

Cho mạng có hướng với đỉnh phát `s`, đỉnh thu `t`. Tìm khả năng thông qua nhỏ nhất của một lát cắt `(S, T)` với `s` thuộc `S`, `t` thuộc `T`.

Trong các lát cắt cực tiểu, in tập `S` có **ít đỉnh nhất** (tập này là duy nhất, chính là tập các đỉnh tới được từ `s` trên đồ thị tăng luồng sau khi luồng đã cực đại).

**Input**

- Dòng 1: bốn số nguyên `n`, `m`, `s`, `t`.
- `m` dòng tiếp theo: cung `u v c`.

**Output**

- Dòng 1: giá trị lát cắt cực tiểu.
- Dòng 2: các đỉnh của `S` theo thứ tự tăng dần.

**Ràng buộc**

- `2 ≤ n ≤ 300`, `0 ≤ m ≤ 5000`, `s ≠ t`
- `u ≠ v`, `0 ≤ c ≤ 10^9`; có thể có cung song song.

**Test 1**

```text
5 7 1 5
1 2 10
1 3 10
2 3 2
2 5 4
2 4 6
3 4 9
4 5 10
```

Kết quả:

```text
14
1 2 3 4
```

**Test 2**

```text
3 1 1 3
1 2 5
```

Kết quả:

```text
0
1 2
```

**Test 3**

```text
4 5 1 4
1 2 10
1 3 10
2 3 10
2 4 10
3 4 10
```

Kết quả:

```text
20
1
```

**Test 4**

```text
7 15 1 2
4 6 8
4 1 12
4 7 9
6 7 10
5 7 5
6 1 3
6 1 2
6 3 2
4 5 11
1 6 2
4 2 9
7 4 5
7 4 6
4 2 7
6 2 11
```

Kết quả:

```text
2
1
```

**Test 5**

```text
7 14 1 2
6 1 8
7 5 9
2 7 10
1 3 3
1 5 1
6 3 7
6 1 1
4 1 9
3 4 10
3 4 6
4 7 4
3 4 7
5 4 2
5 3 7
```

Kết quả:

```text
0
1 3 4 5 7
```

## CH05B-04: Ghép cặp có tổng trọng số lớn nhất

Chủ đề: Thuật toán Hungary. Độ khó: Khó. Nguồn: W12 s22–36.

Cho đồ thị hai phía đầy đủ, mỗi phía `n` đỉnh, cạnh `(i, j)` có trọng số `w[i][j]`. Chọn `n` cạnh sao cho mỗi đỉnh thuộc đúng một cạnh và tổng trọng số **lớn nhất**.

**Input**

- Dòng 1: số nguyên `n`.
- `n` dòng tiếp theo: dòng `i` gồm `n` số nguyên `w[i][1..n]`.

**Output**

Một số nguyên là tổng trọng số lớn nhất.

**Ràng buộc**

- `1 ≤ n ≤ 300`
- `-10^6 ≤ w[i][j] ≤ 10^6`

**Test 1**

```text
3
4 1 3
2 0 5
3 2 2
```

Kết quả:

```text
11
```

**Test 2**

```text
1
-5
```

Kết quả:

```text
-5
```

**Test 3**

```text
2
10 9
9 1
```

Kết quả:

```text
18
```

**Test 4**

```text
7
3 -16 -13 -6 -10 -13 20
40 52 76 -19 91 56 17
-9 58 -18 4 -1 67 11
42 56 3 2 -15 28 -14
39 22 -9 -19 54 75 -12
39 90 23 12 59 35 44
17 12 13 48 -20 45 48
```

Kết quả:

```text
397
```

**Test 5**

```text
7
35 -15 -7 -16 -7 39 -4
59 -6 83 18 71 2 67
71 48 20 90 36 43 3
32 69 -16 27 3 60 42
34 45 21 91 6 -3 12
21 20 33 98 83 71 16
-15 -13 67 21 3 95 84
```

Kết quả:

```text
520
```
