# Chương 4c: Bài toán tối ưu trên dãy, xâu & tập hợp

Các bài toán chọn đồ vật, dãy con tăng, dãy con chung và đổi tiền tối ưu.

> Quay lại mục lục: [00-muc-luc.md](00-muc-luc.md)

---

## TTUD-CH04C-01: Bài toán cái túi 0/1

- **Mã bài**: `TTUD-CH04C-01`
- **Nguồn**: Từ slide gốc (W6 s22–30)
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Có `n` đồ vật, đồ vật thứ `i` có trọng lượng `w[i]` và giá trị `v[i]`. Một cái túi có sức chứa tối đa `W`. Mỗi đồ vật chỉ có thể chọn **tối đa một lần** (hoặc chọn hoặc không chọn). Hãy tìm tổng giá trị lớn nhất có thể mang theo sao cho tổng trọng lượng không vượt quá `W`.

### Input

- Dòng 1: Hai số nguyên `n` và `W`.
- `n` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `w[i]` và `v[i]`.

### Output

Một số nguyên duy nhất là tổng giá trị lớn nhất.

### Ràng buộc

- `1 ≤ n ≤ 100`
- `1 ≤ W ≤ 10^4`
- `1 ≤ w[i] ≤ 10^4`
- `1 ≤ v[i] ≤ 10^9`

### Test Cases

#### Test 1

**Input**
```text
4 11
4 9
5 10
6 18
10 27
```

**Output**
```text
28
```

#### Test 2

**Input**
```text
2 10
1 10
10 99
```

**Output**
```text
99
```

#### Test 3

**Input**
```text
3 5
6 10
7 20
8 30
```

**Output**
```text
0
```

#### Test 4

**Input**
```text
5 10
2 3
3 4
4 5
5 8
9 10
```

**Output**
```text
15
```

#### Test 5

**Input**
```text
4 10
5 1000000000
5 1000000000
5 1000000000
10 2500000000
```

**Output**
```text
2500000000
```

---

## TTUD-CH04C-02: Dãy con tăng chặt dài nhất

- **Mã bài**: `TTUD-CH04C-02`
- **Nguồn**: Từ slide gốc (W8–9 s35–44)
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho dãy số nguyên `a[1], a[2], ..., a[n]`. Một **dãy con** thu được bằng cách xóa một số phần tử (có thể không xóa phần tử nào) và giữ nguyên thứ tự của các phần tử còn lại. Hãy tìm độ dài lớn nhất của một dãy con **tăng chặt** (`a[i_1] < a[i_2] < ... < a[i_k]` với `i_1 < i_2 < ... < i_k`).

### Input

- Dòng 1: Số nguyên `n`.
- Dòng 2: `n` số nguyên `a[1], a[2], ..., a[n]`.

### Output

Một số nguyên duy nhất là độ dài lớn nhất tìm được.

### Ràng buộc

- `1 ≤ n ≤ 10^5`
- `-10^9 ≤ a[i] ≤ 10^9`

### Test Cases

#### Test 1

**Input**
```text
8
10 9 2 5 3 7 101 18
```

**Output**
```text
4
```

#### Test 2

**Input**
```text
5
9 7 5 3 1
```

**Output**
```text
1
```

#### Test 3

**Input**
```text
6
4 4 4 4 4 4
```

**Output**
```text
1
```

#### Test 4

**Input**
```text
7
-10 -2 -5 -1 0 -3 4
```

**Output**
```text
5
```

#### Test 5

**Input**
```text
12
3 10 2 1 20 4 6 7 2 8 9 5
```

**Output**
```text
6
```

---

## TTUD-CH04C-03: Dãy con chung dài nhất

- **Mã bài**: `TTUD-CH04C-03`
- **Nguồn**: Từ slide gốc (W8–9 s45–52)
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho hai xâu ký tự `X` và `Y` chỉ gồm các chữ cái Latin thường. Hãy tìm độ dài của dãy con chung dài nhất giữa `X` và `Y` (các ký tự trong dãy con không nhất thiết liên tiếp nhưng phải giữ nguyên thứ tự tương đối).

### Input

- Dòng 1: Xâu `X`.
- Dòng 2: Xâu `Y`.

### Output

Một số nguyên duy nhất là độ dài dãy con chung dài nhất.

### Ràng buộc

- `1 ≤ |X|, |Y| ≤ 1000`
- `X, Y` chỉ chứa các ký tự `a`–`z`.

### Test Cases

#### Test 1

**Input**
```text
abcb
bdcab
```

**Output**
```text
3
```

#### Test 2

**Input**
```text
abc
def
```

**Output**
```text
0
```

#### Test 3

**Input**
```text
algorithm
algorithm
```

**Output**
```text
9
```

#### Test 4

**Input**
```text
axybczd
abcd
```

**Output**
```text
4
```

#### Test 5

**Input**
```text
aggtab
gxtxayb
```

**Output**
```text
4
```

---

## TTUD-CH04C-04: Đổi tiền với số đồng ít nhất

- **Mã bài**: `TTUD-CH04C-04`
- **Nguồn**: Từ slide gốc (W8–9 s29–34)
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho `n` mệnh giá tiền nguyên dương phân biệt `d[1], d[2], ..., d[n]` (mỗi mệnh giá có số lượng không giới hạn) và một số tiền cần đổi `X`. Hãy tìm số lượng đồng tiền **ít nhất** có tổng giá trị đúng bằng `X`. Nếu không thể đổi được, in ra `-1`.

### Input

- Dòng 1: Hai số nguyên `n` và `X`.
- Dòng 2: `n` số nguyên dương phân biệt `d[1], d[2], ..., d[n]`.

### Output

Một số nguyên duy nhất là số đồng tiền ít nhất (hoặc `-1` nếu không thể đổi).

### Ràng buộc

- `1 ≤ n ≤ 100`
- `0 ≤ X ≤ 10^5`
- `1 ≤ d[i] ≤ 10^5`

### Test Cases

#### Test 1

**Input**
```text
9 140
1 10 21 34 70 100 350 1225 1500
```

**Output**
```text
2
```

#### Test 2

**Input**
```text
3 15
7 8 9
```

**Output**
```text
2
```

#### Test 3

**Input**
```text
3 7
2 4 6
```

**Output**
```text
-1
```

#### Test 4

**Input**
```text
3 0
1 5 10
```

**Output**
```text
0
```

#### Test 5

**Input**
```text
4 63
1 5 21 25
```

**Output**
```text
3
```

---
