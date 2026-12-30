# Chương 2: Cấu trúc dữ liệu nâng cao & Truy vấn trên dãy

Các bài toán truy vấn đoạn 1D/2D, đếm cặp, tìm đoạn con liên tiếp và cập nhật điểm.

> Quay lại mục lục: [00-muc-luc.md](00-muc-luc.md)

---

## TTUD-CH02-01: Tổng các phần tử trên đoạn

- **Mã bài**: `TTUD-CH02-01`
- **Nguồn**: Từ slide gốc (P.02.02.01)
- **Độ khó**: Dễ
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho dãy số nguyên `a[1], a[2], ..., a[n]` và `Q` truy vấn. Mỗi truy vấn gồm hai chỉ số `i, j` (`1 ≤ i ≤ j ≤ n`), yêu cầu tính tổng `a[i] + a[i+1] + ... + a[j]`.

### Input

- Dòng 1: Số nguyên `n`.
- Dòng 2: `n` số nguyên `a[1], a[2], ..., a[n]`.
- Dòng 3: Số nguyên `Q`.
- `Q` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `i` và `j`.

### Output

Gồm `Q` dòng, dòng thứ `t` là tổng các phần tử trên đoạn `[i, j]` của truy vấn thứ `t`.

### Ràng buộc

- `1 ≤ n ≤ 10^5`
- `1 ≤ Q ≤ 10^5`
- `-10^9 ≤ a[k] ≤ 10^9`
- `1 ≤ i ≤ j ≤ n`

### Test Cases

#### Test 1

**Input**
```text
5
1 2 3 4 5
3
1 5
2 4
3 3
```

**Output**
```text
15
9
3
```

#### Test 2

**Input**
```text
6
-5 10 -3 7 -2 8
4
1 1
1 3
2 6
4 5
```

**Output**
```text
-5
2
20
5
```

#### Test 3

**Input**
```text
1
-1000000000
1
1 1
```

**Output**
```text
-1000000000
```

#### Test 4

**Input**
```text
4
1000000000 1000000000 1000000000 1000000000
2
1 4
2 3
```

**Output**
```text
4000000000
2000000000
```

#### Test 5

**Input**
```text
8
3 -7 12 0 -4 9 11 -6
5
1 8
2 5
3 6
5 5
6 8
```

**Output**
```text
18
1
17
-4
14
```

---

## TTUD-CH02-02: Tổng các phần tử trong hình chữ nhật con

- **Mã bài**: `TTUD-CH02-02`
- **Nguồn**: Từ slide gốc (P.02.02.02)
- **Độ khó**: Dễ
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho ma trận số nguyên `a` kích thước `n` hàng × `m` cột (đánh chỉ số từ `1`) và `Q` truy vấn. Mỗi truy vấn gồm bốn số nguyên `r1, c1, r2, c2`, yêu cầu tính tổng tất cả các phần tử `a[i][j]` thỏa mãn `r1 ≤ i ≤ r2` và `c1 ≤ j ≤ c2`.

### Input

- Dòng 1: Hai số nguyên `n` và `m`.
- `n` dòng tiếp theo: Mỗi dòng chứa `m` số nguyên của ma trận.
- Dòng tiếp theo: Số nguyên `Q`.
- `Q` dòng tiếp theo: Mỗi dòng gồm bốn số nguyên `r1 c1 r2 c2`.

### Output

Gồm `Q` dòng, mỗi dòng là kết quả của truy vấn tương ứng.

### Ràng buộc

- `1 ≤ n, m ≤ 1000`
- `1 ≤ Q ≤ 10^5`
- `-10^6 ≤ a[i][j] ≤ 10^6`
- `1 ≤ r1 ≤ r2 ≤ n`, `1 ≤ c1 ≤ c2 ≤ m`

### Test Cases

#### Test 1

**Input**
```text
2 3
1 2 3
4 5 6
3
1 1 2 3
1 2 2 2
2 1 2 3
```

**Output**
```text
21
7
15
```

#### Test 2

**Input**
```text
3 4
1 -2 3 -4
-5 6 -7 8
9 -10 11 -12
3
1 1 3 4
2 2 3 3
1 4 3 4
```

**Output**
```text
-2
0
-8
```

#### Test 3

**Input**
```text
1 1
-42
1
1 1 1 1
```

**Output**
```text
-42
```

#### Test 4

**Input**
```text
2 2
1000000 1000000
1000000 1000000
2
1 1 2 2
1 2 2 2
```

**Output**
```text
4000000
2000000
```

#### Test 5

**Input**
```text
4 3
10 -3 7
0 5 -8
4 4 2
-6 9 1
4
1 1 4 3
2 2 4 3
3 1 3 3
1 3 4 3
```

**Output**
```text
25
13
10
2
```

---

## TTUD-CH02-03: Đếm cặp phần tử có tổng bằng Q

- **Mã bài**: `TTUD-CH02-03`
- **Nguồn**: Từ slide gốc (P.02.02.03)
- **Độ khó**: Dễ
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho dãy số nguyên `a[1], a[2], ..., a[n]` đã được sắp xếp **tăng chặt** (đôi một khác nhau) và một số nguyên `Q`. Hãy đếm số cặp chỉ số `(i, j)` sao cho `1 ≤ i < j ≤ n` và `a[i] + a[j] = Q`.

### Input

- Dòng 1: Hai số nguyên `n` và `Q`.
- Dòng 2: `n` số nguyên `a[1], a[2], ..., a[n]` tăng chặt.

### Output

Một số nguyên duy nhất là số cặp `(i, j)` thỏa mãn.

### Ràng buộc

- `1 ≤ n ≤ 10^5`
- `-10^9 ≤ Q ≤ 10^9`
- `-10^9 ≤ a[i] ≤ 10^9`, `a[1] < a[2] < ... < a[n]`

### Test Cases

#### Test 1

**Input**
```text
6 10
1 2 3 4 6 8
```

**Output**
```text
2
```

#### Test 2

**Input**
```text
5 100
1 2 3 4 5
```

**Output**
```text
0
```

#### Test 3

**Input**
```text
1 5
5
```

**Output**
```text
0
```

#### Test 4

**Input**
```text
7 0
-10 -5 -3 0 3 5 9
```

**Output**
```text
2
```

#### Test 5

**Input**
```text
8 10
-1000000000 -5 0 4 6 10 15 1000000010
```

**Output**
```text
4
```

---

## TTUD-CH02-04: Dãy con liên tiếp dài nhất có tổng không vượt quá Q

- **Mã bài**: `TTUD-CH02-04`
- **Nguồn**: Từ slide gốc (P.02.02.04)
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho dãy gồm `n` số nguyên **không âm** `a[1], a[2], ..., a[n]` và số nguyên không âm `Q`. Hãy tìm độ dài lớn nhất của một dãy con liên tiếp có tổng các phần tử nhỏ hơn hoặc bằng `Q`. Nếu không tồn tại dãy con liên tiếp nào (khác rỗng) thỏa mãn, in ra `0`.

### Input

- Dòng 1: Hai số nguyên `n` và `Q`.
- Dòng 2: `n` số nguyên không âm `a[1], a[2], ..., a[n]`.

### Output

Một số nguyên duy nhất là độ dài lớn nhất tìm được.

### Ràng buộc

- `1 ≤ n ≤ 10^5`
- `0 ≤ Q ≤ 10^14`
- `0 ≤ a[i] ≤ 10^9`

### Test Cases

#### Test 1

**Input**
```text
6 7
1 2 3 1 1 5
```

**Output**
```text
4
```

#### Test 2

**Input**
```text
4 3
5 6 7 8
```

**Output**
```text
0
```

#### Test 3

**Input**
```text
5 0
1 0 0 2 0
```

**Output**
```text
2
```

#### Test 4

**Input**
```text
5 100
10 20 30 15 25
```

**Output**
```text
5
```

#### Test 5

**Input**
```text
7 3000000000
1000000000 1000000000 500000000 1000000000 800000000 700000000 1000000000
```

**Output**
```text
4
```

---

## TTUD-CH02-05: Chỉ số phần tử nhỏ nhất trên đoạn tĩnh

- **Mã bài**: `TTUD-CH02-05`
- **Nguồn**: Từ slide gốc (P.02.03.01)
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho mảng tĩnh `a[0], a[1], ..., a[n-1]` (đánh chỉ số **từ `0`**) và `Q` truy vấn. Mỗi truy vấn cho hai chỉ số `i, j` (`0 ≤ i ≤ j ≤ n-1`), yêu cầu trả về **chỉ số** của phần tử nhỏ nhất trong đoạn `a[i..j]`. Nếu có nhiều phần tử cùng đạt giá trị nhỏ nhất trên đoạn, in ra **chỉ số nhỏ nhất**.

### Input

- Dòng 1: Số nguyên `n`.
- Dòng 2: `n` số nguyên `a[0], a[1], ..., a[n-1]`.
- Dòng 3: Số nguyên `Q`.
- `Q` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `i` và `j`.

### Output

Gồm `Q` dòng, mỗi dòng là chỉ số `0`-based của phần tử nhỏ nhất trên đoạn tương ứng.

### Ràng buộc

- `1 ≤ n ≤ 10^5`
- `1 ≤ Q ≤ 10^5`
- `-10^9 ≤ a[k] ≤ 10^9`
- `0 ≤ i ≤ j ≤ n-1`

### Test Cases

#### Test 1

**Input**
```text
16
2 4 6 1 6 8 7 3 3 5 8 9 1 2 6 4
4
4 14
0 15
0 2
7 8
```

**Output**
```text
12
3
0
7
```

#### Test 2

**Input**
```text
6
5 2 8 2 9 2
3
0 5
2 5
3 4
```

**Output**
```text
1
3
3
```

#### Test 3

**Input**
```text
1
-100
1
0 0
```

**Output**
```text
0
```

#### Test 4

**Input**
```text
7
-3 -9 4 -9 0 12 -1
4
0 6
2 6
4 6
1 3
```

**Output**
```text
1
3
6
1
```

#### Test 5

**Input**
```text
10
15 12 18 7 9 3 11 14 2 6
5
0 3
2 6
5 8
8 9
0 9
```

**Output**
```text
3
5
8
8
8
```

---

## TTUD-CH02-06: Cập nhật điểm và tìm giá trị lớn nhất trên đoạn

- **Mã bài**: `TTUD-CH02-06`
- **Nguồn**: Từ slide gốc (P.02.03.02)
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho dãy số nguyên `a[1], a[2], ..., a[n]` (đánh chỉ số **từ `1`**) và `Q` thao tác lần lượt. Mỗi thao tác thuộc một trong hai dạng:
- `update i v`: gán `a[i] = v`.
- `get-max i j`: in ra giá trị lớn nhất trong đoạn `a[i..j]`.

### Input

- Dòng 1: Số nguyên `n`.
- Dòng 2: `n` số nguyên `a[1], a[2], ..., a[n]`.
- Dòng 3: Số nguyên `Q`.
- `Q` dòng tiếp theo: Mỗi dòng là một thao tác `update i v` hoặc `get-max i j`.

### Output

Với mỗi thao tác `get-max`, in ra giá trị lớn nhất tương ứng trên một dòng.

### Ràng buộc

- `1 ≤ n ≤ 10^5`
- `1 ≤ Q ≤ 10^5`
- `-10^9 ≤ a[k], v ≤ 10^9`
- `1 ≤ i ≤ j ≤ n`

### Test Cases

#### Test 1

**Input**
```text
5
1 5 2 4 3
5
get-max 1 5
update 2 0
get-max 1 5
update 5 10
get-max 3 5
```

**Output**
```text
5
4
10
```

#### Test 2

**Input**
```text
4
-10 -5 -20 -3
4
get-max 1 4
get-max 1 3
update 4 -100
get-max 1 4
```

**Output**
```text
-3
-5
-5
```

#### Test 3

**Input**
```text
1
42
3
get-max 1 1
update 1 -7
get-max 1 1
```

**Output**
```text
42
-7
```

#### Test 4

**Input**
```text
6
3 1 4 1 5 9
6
get-max 2 4
update 3 -5
get-max 1 4
update 6 -2
get-max 5 6
get-max 1 6
```

**Output**
```text
4
3
5
5
```

#### Test 5

**Input**
```text
5
-1000000000 1000000000 0 -500 500
5
get-max 1 5
update 2 -1000000000
get-max 1 2
update 3 999999999
get-max 1 5
```

**Output**
```text
1000000000
-1000000000
999999999
```

---
