# Chương 5a: Đồ thị, Thành phần liên thông & Đường đi ngắn nhất

Các bài toán di chuyển trên lưới, cấu trúc liên thông, đường đi có trọng số và cây khung.

> Quay lại mục lục: [00-muc-luc.md](00-muc-luc.md)

---

## TTUD-CH05A-01: Đường đi ngắn nhất trên lưới

- **Mã bài**: `TTUD-CH05A-01`
- **Nguồn**: Bổ sung luyện tập
- **Độ khó**: Dễ
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho một lưới ô vuông kích thước `n` hàng × `m` cột gồm các ký tự:
- `.`: ô trống có thể đi qua;
- `#`: tường không thể đi qua;
- `S`: ô xuất phát (duy nhất);
- `T`: ô đích (duy nhất).

Mỗi bước di chuyển được phép đi sang một trong 4 ô kề cạnh (trên, dưới, trái, phải). Hãy tìm số bước ít nhất để đi từ `S` đến `T`, hoặc in ra `-1` nếu không có đường đi.

### Input

- Dòng 1: Hai số nguyên `n` và `m`.
- `n` dòng tiếp theo: Mỗi dòng gồm đúng `m` ký tự mô tả lưới.

### Output

Một số nguyên duy nhất là số bước ít nhất từ `S` đến `T` (hoặc `-1`).

### Ràng buộc

- `1 ≤ n, m ≤ 1000`

### Test Cases

#### Test 1

**Input**
```text
4 5
S.#..
..#..
.#..#
....T
```

**Output**
```text
7
```

#### Test 2

**Input**
```text
3 3
S#.
##.
..T
```

**Output**
```text
-1
```

#### Test 3

**Input**
```text
1 2
ST
```

**Output**
```text
1
```

#### Test 4

**Input**
```text
5 5
S...#
###.#
....#
.###.
...T.
```

**Output**
```text
13
```

#### Test 5

**Input**
```text
6 7
S.#....
..#.##.
#...#..
..#.#.#
#.#...#
..#..T.
```

**Output**
```text
10
```

---

## TTUD-CH05A-02: Đếm thành phần liên thông và kiểm tra chu trình

- **Mã bài**: `TTUD-CH05A-02`
- **Nguồn**: Bổ sung luyện tập
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho một đồ thị **vô hướng đơn** gồm `n` đỉnh (đánh số từ `1` đến `n`) và `m` cạnh (không có khuyên và không có cạnh song song). Hãy xác định:
1. Số thành phần liên thông của đồ thị.
2. Đồ thị có chứa ít nhất một chu trình hay không (`YES` hoặc `NO`).

### Input

- Dòng 1: Hai số nguyên `n` và `m`.
- `m` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `u v` mô tả một cạnh vô hướng giữa `u` và `v`.

### Output

Một dòng duy nhất gồm `<số_thành_phần_liên_thông> <YES|NO>` cách nhau bởi một dấu cách.

### Ràng buộc

- `1 ≤ n ≤ 10^5`
- `0 ≤ m ≤ 2 × 10^5`
- `1 ≤ u, v ≤ n`, `u ≠ v`

### Test Cases

#### Test 1

**Input**
```text
5 4
1 2
1 3
2 4
3 5
```

**Output**
```text
1 NO
```

#### Test 2

**Input**
```text
3 3
1 2
2 3
3 1
```

**Output**
```text
1 YES
```

#### Test 3

**Input**
```text
6 3
1 2
3 4
3 5
```

**Output**
```text
3 NO
```

#### Test 4

**Input**
```text
7 6
1 2
2 3
4 5
5 6
6 7
7 4
```

**Output**
```text
2 YES
```

#### Test 5

**Input**
```text
5 0
```

**Output**
```text
5 NO
```

---

## TTUD-CH05A-03: Đường đi ngắn nhất có trọng số không âm

- **Mã bài**: `TTUD-CH05A-03`
- **Nguồn**: Bổ sung luyện tập
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho một đồ thị **có hướng** gồm `n` đỉnh (đánh số `1..n`), `m` cung có trọng số không âm, và một đỉnh xuất phát `s`. Đồ thị có thể chứa cung song song hoặc khuyên. Với mỗi đỉnh `i` từ `1` đến `n`, hãy tính độ dài đường đi ngắn nhất từ `s` đến `i` (in `-1` nếu không đi tới được).

### Input

- Dòng 1: Ba số nguyên `n`, `m`, `s`.
- `m` dòng tiếp theo: Mỗi dòng gồm ba số nguyên `u v w` biểu diễn cung có hướng `u → v` với trọng số `w`.

### Output

Một dòng gồm `n` số nguyên cách nhau bởi dấu cách là khoảng cách ngắn nhất từ `s` đến `1, 2, ..., n`.

### Ràng buộc

- `1 ≤ n ≤ 10^5`
- `0 ≤ m ≤ 2 × 10^5`
- `1 ≤ s, u, v ≤ n`
- `0 ≤ w ≤ 10^9`

### Test Cases

#### Test 1

**Input**
```text
4 5 1
1 2 4
1 3 1
3 2 2
2 4 1
3 4 5
```

**Output**
```text
0 3 1 4
```

#### Test 2

**Input**
```text
4 3 1
1 2 5
2 1 3
3 4 2
```

**Output**
```text
0 5 -1 -1
```

#### Test 3

**Input**
```text
5 5 1
1 2 0
2 3 0
3 4 0
4 5 0
1 5 10
```

**Output**
```text
0 0 0 0 0
```

#### Test 4

**Input**
```text
4 5 1
1 2 1
2 3 1
3 4 1
1 4 10
1 4 5
```

**Output**
```text
0 1 2 3
```

#### Test 5

**Input**
```text
4 4 1
1 2 1000000000
2 3 1000000000
3 4 1000000000
1 4 2900000000
```

**Output**
```text
0 1000000000 2000000000 2900000000
```

---

## TTUD-CH05A-04: Cây khung có tổng trọng số nhỏ nhất

- **Mã bài**: `TTUD-CH05A-04`
- **Nguồn**: Bổ sung luyện tập
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho một đồ thị **vô hướng** gồm `n` đỉnh (đánh số `1..n`) và `m` cạnh có trọng số dương (có thể chứa khuyên hoặc cạnh song song). Hãy tìm tổng trọng số nhỏ nhất của một cây khung nối tất cả `n` đỉnh. Nếu đồ thị không liên thông, in ra `-1`.

### Input

- Dòng 1: Hai số nguyên `n` và `m`.
- `m` dòng tiếp theo: Mỗi dòng gồm ba số nguyên `u v w` biểu diễn cạnh vô hướng giữa `u` và `v` với trọng số `w`.

### Output

Một số nguyên duy nhất là tổng trọng số nhỏ nhất của cây khung (hoặc `-1`).

### Ràng buộc

- `1 ≤ n ≤ 10^5`
- `0 ≤ m ≤ 2 × 10^5`
- `1 ≤ u, v ≤ n`
- `1 ≤ w ≤ 10^9`

### Test Cases

#### Test 1

**Input**
```text
4 5
1 2 1
1 3 4
2 3 2
2 4 5
3 4 3
```

**Output**
```text
6
```

#### Test 2

**Input**
```text
4 2
1 2 3
3 4 7
```

**Output**
```text
-1
```

#### Test 3

**Input**
```text
1 0
```

**Output**
```text
0
```

#### Test 4

**Input**
```text
3 5
1 1 1
1 2 10
1 2 4
2 3 6
1 3 5
```

**Output**
```text
9
```

#### Test 5

**Input**
```text
5 6
1 2 1000000000
2 3 1000000000
3 4 1000000000
4 5 1000000000
1 5 1500000000
2 4 2000000000
```

**Output**
```text
4000000000
```

---
