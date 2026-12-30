# Chương 1: Cơ bản & Thư viện cấu trúc dữ liệu

Các bài toán làm quen với xử lý số nguyên lớn, chuỗi ngoặc và thống kê tần suất.

> Quay lại mục lục: [00-muc-luc.md](00-muc-luc.md)

---

## TTUD-CH01-01: Tổng hai số nguyên rất lớn

- **Mã bài**: `TTUD-CH01-01`
- **Nguồn**: Từ slide gốc (P.01.01.01)
- **Độ khó**: Dễ
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho hai số nguyên không âm `a` và `b`. Hãy tính và in ra giá trị chính xác của tổng `a + b`.

### Input

Một dòng duy nhất chứa hai số nguyên `a` và `b`, cách nhau bởi một dấu cách.

### Output

Một dòng duy nhất chứa giá trị của `a + b` (không có chữ số `0` dư ở đầu).

### Ràng buộc

- `0 ≤ a, b ≤ 10^19`

### Test Cases

#### Test 1

**Input**
```text
12 34
```

**Output**
```text
46
```

#### Test 2

**Input**
```text
0 0
```

**Output**
```text
0
```

#### Test 3

**Input**
```text
99999 1
```

**Output**
```text
100000
```

#### Test 4

**Input**
```text
9223372036854775807 1
```

**Output**
```text
9223372036854775808
```

#### Test 5

**Input**
```text
10000000000000000000 10000000000000000000
```

**Output**
```text
20000000000000000000
```

---

## TTUD-CH01-02: Kiểm tra dãy ngoặc hợp lệ

- **Mã bài**: `TTUD-CH01-02`
- **Nguồn**: Bổ sung luyện tập
- **Độ khó**: Dễ
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho một xâu `s` chỉ gồm 6 loại ký tự ngoặc: `(`, `)`, `[`, `]`, `{`, `}`. Một xâu ngoặc được gọi là **hợp lệ** nếu mọi ngoặc mở đều được đóng đúng loại tương ứng và các cặp ngoặc được lồng ghép đúng thứ tự.

### Input

Một dòng duy nhất chứa xâu `s`.

### Output

In ra `YES` nếu `s` là dãy ngoặc hợp lệ, ngược lại in ra `NO`.

### Ràng buộc

- `1 ≤ |s| ≤ 10^5`
- `s` chỉ chứa các ký tự trong tập `()[]{}`.

### Test Cases

#### Test 1

**Input**
```text
{[()]}
```

**Output**
```text
YES
```

#### Test 2

**Input**
```text
([)]
```

**Output**
```text
NO
```

#### Test 3

**Input**
```text
((({}
```

**Output**
```text
NO
```

#### Test 4

**Input**
```text
)(
```

**Output**
```text
NO
```

#### Test 5

**Input**
```text
({[]}[(){[]}])({[]}[(){[]}])({[]}[(){[]}])
```

**Output**
```text
YES
```

---

## TTUD-CH01-03: Top-K từ xuất hiện nhiều nhất

- **Mã bài**: `TTUD-CH01-03`
- **Nguồn**: Bổ sung luyện tập
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho danh sách gồm `n` từ (chỉ chứa chữ cái Latin thường) và một số nguyên dương `k`. Hãy liệt kê `k` từ phân biệt có tần suất xuất hiện lớn nhất.

Quy tắc sắp xếp: ưu tiên tần suất **giảm dần**; nếu hai từ có cùng tần suất, ưu tiên từ có thứ tự từ điển **tăng dần**.

### Input

- Dòng 1: Hai số nguyên `n` và `k`.
- Dòng 2 (hoặc nhiều dòng): `n` từ cách nhau bởi khoảng trắng.

### Output

Gồm `k` dòng, mỗi dòng gồm `<từ> <số_lần_xuất_hiện>` theo thứ tự đã quy định.

### Ràng buộc

- `1 ≤ n ≤ 10^5`
- `1 ≤ k ≤ D`, với `D` là số từ phân biệt trong đầu vào
- Mỗi từ có độ dài từ `1` đến `20`, chỉ gồm ký tự `a`–`z`.

### Test Cases

#### Test 1

**Input**
```text
7 2
apple banana apple cherry banana apple date
```

**Output**
```text
apple 3
banana 2
```

#### Test 2

**Input**
```text
6 3
cat dog ant dog cat ant
```

**Output**
```text
ant 2
cat 2
dog 2
```

#### Test 3

**Input**
```text
4 1
algo algo algo algo
```

**Output**
```text
algo 4
```

#### Test 4

**Input**
```text
5 5
echo alpha delta bravo charlie
```

**Output**
```text
alpha 1
bravo 1
charlie 1
delta 1
echo 1
```

#### Test 5

**Input**
```text
15 4
ttud hanoi code ttud algo code code hanoi graph dp ttud graph algo dp hanoi
```

**Output**
```text
code 3
hanoi 3
ttud 3
algo 2
```

---
