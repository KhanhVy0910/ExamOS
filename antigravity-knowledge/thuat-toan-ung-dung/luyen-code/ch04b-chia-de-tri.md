# Chương 4b: Tính toán số học & Xử lý dãy

Các bài toán lũy thừa theo modulo, đếm nghịch thế và đoạn con tổng lớn nhất.

> Quay lại mục lục: [00-muc-luc.md](00-muc-luc.md)

---

## TTUD-CH04B-01: Lũy thừa theo modulo

- **Mã bài**: `TTUD-CH04B-01`
- **Nguồn**: Từ slide gốc (W7 s33–37)
- **Độ khó**: Dễ
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho ba số nguyên `a`, `b`, `m`. Hãy tính giá trị của `a^b mod m`. Quy ước `0^0 mod m = 1 mod m`.

### Input

Một dòng duy nhất chứa ba số nguyên `a`, `b`, `m`.

### Output

Một số nguyên duy nhất trong đoạn `[0, m - 1]` là kết quả `a^b mod m`.

### Ràng buộc

- `0 ≤ a ≤ 10^18`
- `0 ≤ b ≤ 10^18`
- `1 ≤ m ≤ 10^9 + 7`

### Test Cases

#### Test 1

**Input**
```text
2 10 1000
```

**Output**
```text
24
```

#### Test 2

**Input**
```text
0 0 7
```

**Output**
```text
1
```

#### Test 3

**Input**
```text
123456789 987654321 1
```

**Output**
```text
0
```

#### Test 4

**Input**
```text
3 1000000000000000000 1000000007
```

**Output**
```text
246336683
```

#### Test 5

**Input**
```text
1000000000000000000 123456789012345678 998244353
```

**Output**
```text
330004318
```

---

## TTUD-CH04B-02: Đếm số cặp nghịch thế

- **Mã bài**: `TTUD-CH04B-02`
- **Nguồn**: Bổ sung luyện tập
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho dãy số nguyên `a[1], a[2], ..., a[n]`. Một cặp chỉ số `(i, j)` được gọi là một **cặp nghịch thế** nếu `1 ≤ i < j ≤ n` và `a[i] > a[j]` (hai phần tử bằng nhau không tạo thành nghịch thế). Hãy đếm tổng số cặp nghịch thế của dãy.

### Input

- Dòng 1: Số nguyên `n`.
- Dòng 2: `n` số nguyên `a[1], a[2], ..., a[n]`.

### Output

Một số nguyên duy nhất là số cặp nghịch thế.

### Ràng buộc

- `1 ≤ n ≤ 2 × 10^5`
- `-10^9 ≤ a[i] ≤ 10^9`

### Test Cases

#### Test 1

**Input**
```text
5
1 2 3 4 5
```

**Output**
```text
0
```

#### Test 2

**Input**
```text
5
5 4 3 2 1
```

**Output**
```text
10
```

#### Test 3

**Input**
```text
6
3 1 3 1 3 1
```

**Output**
```text
6
```

#### Test 4

**Input**
```text
5
-1 -5 0 -10 2
```

**Output**
```text
4
```

#### Test 5

**Input**
```text
8
8 4 2 1 7 3 6 5
```

**Output**
```text
15
```

---

## TTUD-CH04B-03: Đoạn con liên tiếp có tổng lớn nhất

- **Mã bài**: `TTUD-CH04B-03`
- **Nguồn**: Từ slide gốc (W7 s16–19 & W8–9 s19–27)
- **Độ khó**: Dễ
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho dãy số nguyên `a[1], a[2], ..., a[n]`. Hãy tìm tổng lớn nhất của một đoạn con liên tiếp **khác rỗng** `a[i..j]` (`1 ≤ i ≤ j ≤ n`).

### Input

- Dòng 1: Số nguyên `n`.
- Dòng 2: `n` số nguyên `a[1], a[2], ..., a[n]`.

### Output

Một số nguyên duy nhất là tổng lớn nhất tìm được.

### Ràng buộc

- `1 ≤ n ≤ 2 × 10^5`
- `-10^9 ≤ a[i] ≤ 10^9`

### Test Cases

#### Test 1

**Input**
```text
9
-2 1 -3 4 -1 2 1 -5 4
```

**Output**
```text
6
```

#### Test 2

**Input**
```text
5
-8 -3 -6 -2 -5
```

**Output**
```text
-2
```

#### Test 3

**Input**
```text
1
-1000000000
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
```

**Output**
```text
4000000000
```

#### Test 5

**Input**
```text
10
5 -2 3 -10 4 6 -1 2 -8 7
```

**Output**
```text
11
```

---
