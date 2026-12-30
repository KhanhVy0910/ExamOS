# Chương 3: Liệt kê & Tối ưu tổ hợp

Các bài toán sinh cấu hình có ràng buộc, đếm nghiệm và tìm hành trình tối ưu.

> Quay lại mục lục: [00-muc-luc.md](00-muc-luc.md)

---

## TTUD-CH03-01: Liệt kê hoán vị không kề nhau

- **Mã bài**: `TTUD-CH03-01`
- **Nguồn**: Bổ sung luyện tập
- **Độ khó**: Dễ
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho số nguyên dương `n`. Hãy liệt kê tất cả các hoán vị `p[1], p[2], ..., p[n]` của tập `{1, 2, ..., n}` sao cho không có hai phần tử liên tiếp nào có chênh lệch bằng `1` (tức là `|p[i] - p[i-1]| ≠ 1` với mọi `2 ≤ i ≤ n`).

Các hoán vị được in theo thứ tự từ điển tăng dần.

### Input

Một dòng duy nhất chứa số nguyên dương `n`.

### Output

Mỗi hoán vị hợp lệ in trên một dòng, các số cách nhau bởi một dấu cách. Nếu không tồn tại hoán vị nào thỏa mãn, in ra `NONE`.

### Ràng buộc

- `1 ≤ n ≤ 8`

### Test Cases

#### Test 1

**Input**
```text
1
```

**Output**
```text
1
```

#### Test 2

**Input**
```text
2
```

**Output**
```text
NONE
```

#### Test 3

**Input**
```text
3
```

**Output**
```text
NONE
```

#### Test 4

**Input**
```text
4
```

**Output**
```text
2 4 1 3
3 1 4 2
```

#### Test 5

**Input**
```text
5
```

**Output**
```text
1 3 5 2 4
1 4 2 5 3
2 4 1 3 5
2 4 1 5 3
2 5 3 1 4
3 1 4 2 5
3 1 5 2 4
3 5 1 4 2
3 5 2 4 1
4 1 3 5 2
4 2 5 1 3
4 2 5 3 1
5 2 4 1 3
5 3 1 4 2
```

---

## TTUD-CH03-02: Đếm số cách xếp N quân hậu

- **Mã bài**: `TTUD-CH03-02`
- **Nguồn**: Bổ sung luyện tập
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho bàn cờ vuông kích thước `n × n`. Hãy đếm số cách đặt `n` quân hậu lên bàn cờ sao cho không có hai quân hậu nào có thể ăn nhau (tức là không cùng hàng, không cùng cột và không cùng đường chéo).

### Input

Một dòng duy nhất chứa số nguyên dương `n`.

### Output

Một số nguyên duy nhất là số cách đặt hợp lệ.

### Ràng buộc

- `1 ≤ n ≤ 12`

### Test Cases

#### Test 1

**Input**
```text
1
```

**Output**
```text
1
```

#### Test 2

**Input**
```text
2
```

**Output**
```text
0
```

#### Test 3

**Input**
```text
4
```

**Output**
```text
2
```

#### Test 4

**Input**
```text
8
```

**Output**
```text
92
```

#### Test 5

**Input**
```text
10
```

**Output**
```text
724
```

---

## TTUD-CH03-03: Chu trình người du lịch ngắn nhất

- **Mã bài**: `TTUD-CH03-03`
- **Nguồn**: Từ slide gốc (TSP)
- **Độ khó**: Khó
- **Giới hạn**: 1s / 256MB

### Đề bài

Có `n` thành phố được đánh số từ `0` đến `n-1` và ma trận chi phí đi lại `C`, trong đó `C[i][j]` là chi phí đi trực tiếp từ thành phố `i` đến thành phố `j` (ma trận không nhất thiết đối xứng). Một người du lịch xuất phát từ thành phố `0`, đi thăm mỗi thành phố còn lại đúng một lần rồi quay về thành phố `0`. Hãy tìm tổng chi phí nhỏ nhất của hành trình.

### Input

- Dòng 1: Số nguyên `n`.
- `n` dòng tiếp theo: Dòng thứ `i` (`0 ≤ i ≤ n-1`) gồm `n` số nguyên `C[i][0], C[i][1], ..., C[i][n-1]`.

### Output

Một số nguyên duy nhất là tổng chi phí nhỏ nhất.

### Ràng buộc

- `2 ≤ n ≤ 15`
- `0 ≤ C[i][j] ≤ 10^4`
- `C[i][i] = 0` với mọi `0 ≤ i ≤ n-1`

### Test Cases

#### Test 1

**Input**
```text
2
0 7
13 0
```

**Output**
```text
20
```

#### Test 2

**Input**
```text
4
0 10 15 20
10 0 35 25
15 35 0 30
20 25 30 0
```

**Output**
```text
80
```

#### Test 3

**Input**
```text
4
0 1 10 10
10 0 1 10
10 10 0 1
1 10 10 0
```

**Output**
```text
4
```

#### Test 4

**Input**
```text
5
0 10 15 20 12
5 0 9 10 8
6 13 0 12 7
8 8 9 0 6
7 11 14 5 0
```

**Output**
```text
38
```

#### Test 5

**Input**
```text
6
0 3 0 8 12 7
9 0 4 5 2 10
6 11 0 0 9 3
4 7 13 0 1 8
5 6 2 10 0 4
8 3 7 9 6 0
```

**Output**
```text
17
```

---
