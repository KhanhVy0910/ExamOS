# Chương 5b: Luồng mạng & Cặp ghép hai phía

Các bài toán truyền tải trên mạng có hướng và ghép cặp tối đa.

> Quay lại mục lục: [00-muc-luc.md](00-muc-luc.md)

---

## TTUD-CH05B-01: Luồng cực đại trên mạng có hướng

- **Mã bài**: `TTUD-CH05B-01`
- **Nguồn**: Từ slide gốc (W12 s6–20)
- **Độ khó**: Khó
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho mạng có hướng gồm `n` đỉnh (đánh số `1..n`), `m` cung, đỉnh phát `s` và đỉnh thu `t` (`s ≠ t`). Mỗi cung có hướng `(u, v)` có khả năng thông qua `c ≥ 0` (có thể có nhiều cung cùng chiều giữa một cặp đỉnh — khả năng thông qua của chúng được cộng dồn; có thể có cả cung ngược chiều `(v, u)`). Hãy tính giá trị luồng cực đại có thể gửi từ `s` đến `t`.

### Input

- Dòng 1: Bốn số nguyên `n`, `m`, `s`, `t`.
- `m` dòng tiếp theo: Mỗi dòng gồm ba số nguyên `u v c` mô tả một cung có hướng `u → v` khả năng thông qua `c`.

### Output

Một số nguyên duy nhất là giá trị luồng cực đại từ `s` đến `t`.

### Ràng buộc

- `2 ≤ n ≤ 500`
- `0 ≤ m ≤ 5000`
- `1 ≤ s, t, u, v ≤ n`, `s ≠ t`
- `0 ≤ c ≤ 10^9`

### Test Cases

#### Test 1

**Input**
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

**Output**
```text
14
```

#### Test 2

**Input**
```text
4 2 1 4
1 2 10
3 4 10
```

**Output**
```text
0
```

#### Test 3

**Input**
```text
4 5 1 4
1 2 5
1 2 7
2 3 10
3 2 3
2 4 12
```

**Output**
```text
12
```

#### Test 4

**Input**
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

**Output**
```text
23
```

#### Test 5

**Input**
```text
4 4 1 4
1 2 1000000000
1 3 1000000000
2 4 1000000000
3 4 1000000000
```

**Output**
```text
2000000000
```

---

## TTUD-CH05B-02: Cặp ghép cực đại trên đồ thị hai phía

- **Mã bài**: `TTUD-CH05B-02`
- **Nguồn**: Từ slide gốc (biến thể không trọng số W12)
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho đồ thị hai phía gồm tập đỉnh trái `L = {1, ..., n}`, tập đỉnh phải `R = {1, ..., m}` và `k` cạnh nối một đỉnh thuộc `L` với một đỉnh thuộc `R` (đầu vào có thể có cạnh lặp). Hãy tìm số lượng cạnh lớn nhất có thể chọn sao cho không có hai cạnh nào dùng chung đỉnh.

### Input

- Dòng 1: Ba số nguyên `n`, `m`, `k`.
- `k` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `u v` (`u ∈ L`, `v ∈ R`) biểu diễn một cạnh.

### Output

Một số nguyên duy nhất là kích thước cặp ghép cực đại.

### Ràng buộc

- `1 ≤ n, m ≤ 500`
- `0 ≤ k ≤ 5000`
- `1 ≤ u ≤ n`, `1 ≤ v ≤ m`

### Test Cases

#### Test 1

**Input**
```text
3 3 3
1 1
2 2
3 3
```

**Output**
```text
3
```

#### Test 2

**Input**
```text
3 4 5
1 1
1 1
2 2
2 3
3 4
```

**Output**
```text
3
```

#### Test 3

**Input**
```text
3 3 0
```

**Output**
```text
0
```

#### Test 4

**Input**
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

**Output**
```text
4
```

#### Test 5

**Input**
```text
5 4 6
1 1
2 1
3 1
4 2
4 3
5 4
```

**Output**
```text
3
```

---
