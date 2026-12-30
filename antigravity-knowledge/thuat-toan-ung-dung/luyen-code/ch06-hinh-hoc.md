# Chương 6: Hình học tính toán

Các bài toán đa giác lồi, diện tích và vị trí tương đối của điểm trong mặt phẳng.

> Quay lại mục lục: [00-muc-luc.md](00-muc-luc.md)

---

## TTUD-CH06-01: Bao lồi và diện tích bao lồi

- **Mã bài**: `TTUD-CH06-01`
- **Nguồn**: Từ slide gốc (P.08.13.05)
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho `n` điểm có tọa độ nguyên trên mặt phẳng (có thể có điểm trùng nhau hoặc thẳng hàng; dữ liệu đảm bảo không phải tất cả các điểm đều thẳng hàng). Hãy tìm đa giác lồi nhỏ nhất chứa tất cả `n` điểm sao cho **không giữ lại các điểm thẳng hàng nằm trên cạnh** (tức là các đỉnh của đa giác phải lồi chặt).

Đầu ra yêu cầu số đỉnh `h`, giá trị nguyên chính xác **`2 × S`** (hai lần diện tích đa giác), và danh sách `h` đỉnh theo thứ tự **ngược chiều kim đồng hồ**, bắt đầu từ đỉnh có **tung độ `y` nhỏ nhất** (nếu nhiều đỉnh cùng tung độ nhỏ nhất, chọn đỉnh có hoành độ `x` nhỏ nhất).

### Input

- Dòng 1: Số nguyên `n`.
- `n` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `x[i]` và `y[i]`.

### Output

- Dòng 1: Số nguyên `h` là số đỉnh của đa giác lồi.
- Dòng 2: Số nguyên dương `2 × S` (hai lần diện tích).
- `h` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `x y` là tọa độ các đỉnh theo thứ tự đã quy định.

### Ràng buộc

- `3 ≤ n ≤ 10^5`
- `-10^8 ≤ x[i], y[i] ≤ 10^8`

### Test Cases

#### Test 1

**Input**
```text
6
0 0
4 0
4 4
0 4
2 2
1 1
```

**Output**
```text
4
32
0 0
4 0
4 4
0 4
```

#### Test 2

**Input**
```text
8
0 0
2 0
4 0
4 2
4 4
2 4
0 4
0 2
```

**Output**
```text
4
32
0 0
4 0
4 4
0 4
```

#### Test 3

**Input**
```text
6
0 0
0 0
3 0
3 0
0 4
1 1
```

**Output**
```text
3
12
0 0
3 0
0 4
```

#### Test 4

**Input**
```text
4
-100000000 -100000000
100000000 -100000000
100000000 100000000
-100000000 100000000
```

**Output**
```text
4
80000000000000000
-100000000 -100000000
100000000 -100000000
100000000 100000000
-100000000 100000000
```

#### Test 5

**Input**
```text
7
0 0
5 1
2 5
-2 4
-1 1
1 2
3 0
```

**Output**
```text
6
46
0 0
3 0
5 1
2 5
-2 4
-1 1
```

---

## TTUD-CH06-02: Kiểm tra điểm trong đa giác lồi

- **Mã bài**: `TTUD-CH06-02`
- **Nguồn**: Từ slide gốc (P.08.13.06)
- **Độ khó**: Khó
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho một đa giác **lồi chặt** gồm `n` đỉnh tọa độ nguyên được liệt kê theo thứ tự **ngược chiều kim đồng hồ**, và `Q` điểm truy vấn. Với mỗi điểm truy vấn `(x, y)`, hãy xác định điểm đó nằm:
- `INSIDE`: nằm hoàn toàn bên trong đa giác;
- `BOUNDARY`: nằm trên một cạnh hoặc trùng một đỉnh của đa giác;
- `OUTSIDE`: nằm hoàn toàn bên ngoài đa giác.

### Input

- Dòng 1: Số nguyên `n`.
- `n` dòng tiếp theo: Mỗi dòng gồm hai số nguyên là tọa độ các đỉnh đa giác theo thứ tự ngược chiều kim đồng hồ.
- Dòng tiếp theo: Số nguyên `Q`.
- `Q` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `x y` là tọa độ điểm truy vấn.

### Output

Gồm `Q` dòng, mỗi dòng là một trong ba chuỗi `INSIDE`, `BOUNDARY`, hoặc `OUTSIDE`.

### Ràng buộc

- `3 ≤ n ≤ 10^4`
- `1 ≤ Q ≤ 10^5`
- `-10^8 ≤ x, y ≤ 10^8`

### Test Cases

#### Test 1

**Input**
```text
4
0 0
4 0
4 4
0 4
5
2 2
4 2
0 0
5 2
-1 0
```

**Output**
```text
INSIDE
BOUNDARY
BOUNDARY
OUTSIDE
OUTSIDE
```

#### Test 2

**Input**
```text
5
0 0
4 0
6 3
3 6
-1 3
5
3 3
5 1
2 4
6 3
1 6
```

**Output**
```text
INSIDE
OUTSIDE
INSIDE
BOUNDARY
OUTSIDE
```

#### Test 3

**Input**
```text
3
-100000000 -100000000
100000000 -100000000
0 100000000
4
0 0
0 -100000000
0 100000001
50000000 0
```

**Output**
```text
INSIDE
BOUNDARY
OUTSIDE
BOUNDARY
```

#### Test 4

**Input**
```text
3
0 0
10 0
1 2
5
2 1
5 1
1 1
11 0
0 1
```

**Output**
```text
INSIDE
INSIDE
INSIDE
OUTSIDE
OUTSIDE
```

#### Test 5

**Input**
```text
4
0 0
6 0
6 6
0 6
5
8 0
0 8
-2 0
3 6
3 3
```

**Output**
```text
OUTSIDE
OUTSIDE
OUTSIDE
BOUNDARY
INSIDE
```

---
