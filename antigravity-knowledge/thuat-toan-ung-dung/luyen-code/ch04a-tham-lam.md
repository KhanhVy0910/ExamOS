# Chương 4a: Bài toán lựa chọn & Lập lịch

Các bài toán chọn tập đoạn, lập lịch có hạn chót và nối ghép chi phí nhỏ nhất.

> Quay lại mục lục: [00-muc-luc.md](00-muc-luc.md)

---

## TTUD-CH04A-01: Tập công việc không giao nhau lớn nhất

- **Mã bài**: `TTUD-CH04A-01`
- **Nguồn**: Từ slide gốc (W6 s32–37)
- **Độ khó**: Dễ
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho `n` công việc, công việc thứ `i` bắt đầu tại thời điểm `s[i]` và kết thúc tại thời điểm `f[i]` (`s[i] < f[i]`). Hai công việc `i` và `j` được xem là **tương thích** nếu không chồng lấn thời gian, tức là `f[i] ≤ s[j]` hoặc `f[j] ≤ s[i]` (cho phép chạm nhau tại đầu mút). Hãy tìm số lượng lớn nhất các công việc đôi một tương thích.

### Input

- Dòng 1: Số nguyên `n`.
- `n` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `s[i]` và `f[i]`.

### Output

Một số nguyên duy nhất là số công việc tối đa có thể chọn.

### Ràng buộc

- `1 ≤ n ≤ 10^5`
- `0 ≤ s[i] < f[i] ≤ 10^9`

### Test Cases

#### Test 1

**Input**
```text
5
1 10
2 4
3 6
5 8
7 9
```

**Output**
```text
2
```

#### Test 2

**Input**
```text
4
0 3
3 5
5 7
7 10
```

**Output**
```text
4
```

#### Test 3

**Input**
```text
4
1 10
2 9
3 8
4 7
```

**Output**
```text
1
```

#### Test 4

**Input**
```text
1
100 200
```

**Output**
```text
1
```

#### Test 5

**Input**
```text
8
1 4
3 5
0 6
5 7
3 8
5 9
6 10
8 11
```

**Output**
```text
3
```

---

## TTUD-CH04A-02: Lập lịch có hạn chót tối đa lợi nhuận

- **Mã bài**: `TTUD-CH04A-02`
- **Nguồn**: Bổ sung luyện tập
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Có `n` công việc, mỗi công việc mất đúng `1` đơn vị thời gian để hoàn thành. Công việc thứ `i` có hạn chót `d[i]` (phải hoàn thành ở hoặc trước thời điểm `d[i]`) và mang lại lợi nhuận `p[i]` nếu được thực hiện. Tại mỗi đơn vị thời gian (`1, 2, ...`), chỉ được thực hiện tối đa `1` công việc. Không bắt buộc phải làm hết tất cả công việc. Hãy tìm tổng lợi nhuận lớn nhất có thể đạt được.

### Input

- Dòng 1: Số nguyên `n`.
- `n` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `d[i]` và `p[i]`.

### Output

Một số nguyên duy nhất là tổng lợi nhuận tối đa.

### Ràng buộc

- `1 ≤ n ≤ 10^5`
- `1 ≤ d[i] ≤ n`
- `1 ≤ p[i] ≤ 10^9`

### Test Cases

#### Test 1

**Input**
```text
4
4 20
1 10
1 40
1 30
```

**Output**
```text
60
```

#### Test 2

**Input**
```text
5
2 100
1 19
2 27
1 25
3 15
```

**Output**
```text
142
```

#### Test 3

**Input**
```text
4
1 50
1 80
1 20
1 65
```

**Output**
```text
80
```

#### Test 4

**Input**
```text
4
4 1000000000
4 1000000000
4 1000000000
4 1000000000
```

**Output**
```text
4000000000
```

#### Test 5

**Input**
```text
7
3 35
4 30
4 25
2 20
3 15
1 12
2 5
```

**Output**
```text
110
```

---

## TTUD-CH04A-03: Nối dây chi phí nhỏ nhất

- **Mã bài**: `TTUD-CH04A-03`
- **Nguồn**: Bổ sung luyện tập
- **Độ khó**: Dễ
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho `n` sợi dây có độ dài lần lượt là `a[1], a[2], ..., a[n]`. Mỗi lần nối hai sợi dây có độ dài `x` và `y`, bạn thu được một sợi dây mới có độ dài `x + y` và phải trả chi phí đúng bằng `x + y`. Hãy tìm tổng chi phí nhỏ nhất để nối tất cả `n` sợi dây thành một sợi duy nhất (nếu `n = 1`, chi phí bằng `0`).

### Input

- Dòng 1: Số nguyên `n`.
- Dòng 2: `n` số nguyên dương `a[1], a[2], ..., a[n]`.

### Output

Một số nguyên duy nhất là tổng chi phí nhỏ nhất.

### Ràng buộc

- `1 ≤ n ≤ 10^5`
- `1 ≤ a[i] ≤ 10^9`

### Test Cases

#### Test 1

**Input**
```text
1
100
```

**Output**
```text
0
```

#### Test 2

**Input**
```text
4
4 3 2 6
```

**Output**
```text
29
```

#### Test 3

**Input**
```text
4
5 5 5 5
```

**Output**
```text
40
```

#### Test 4

**Input**
```text
4
2 2 3 3
```

**Output**
```text
20
```

#### Test 5

**Input**
```text
5
1000000000 1000000000 1000000000 1000000000 1000000000
```

**Output**
```text
12000000000
```

---
