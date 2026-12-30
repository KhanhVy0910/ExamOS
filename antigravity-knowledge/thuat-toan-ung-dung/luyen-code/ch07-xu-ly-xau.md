# Chương 7: Xử lý xâu

Các bài toán tìm kiếm xâu mẫu, thống kê tiền tố và tìm chu kỳ xâu.

> Quay lại mục lục: [00-muc-luc.md](00-muc-luc.md)

---

## TTUD-CH07-01: Tìm tất cả vị trí xuất hiện của xâu mẫu

- **Mã bài**: `TTUD-CH07-01`
- **Nguồn**: Từ slide gốc (W14)
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho xâu văn bản `T` và xâu mẫu `P` (chỉ gồm chữ cái Latin thường). Hãy tìm tất cả các vị trí bắt đầu (đánh chỉ số **từ `1`**) mà `P` xuất hiện như một xâu con liên tiếp của `T`, **bao gồm cả các lần xuất hiện chồng lấn**.

### Input

- Dòng 1: Xâu `T`.
- Dòng 2: Xâu `P`.

### Output

Một dòng gồm các vị trí tìm được theo thứ tự tăng dần, cách nhau bởi một dấu cách. Nếu `P` không xuất hiện trong `T`, in ra `-1`.

### Ràng buộc

- `1 ≤ |P| ≤ |T| ≤ 2 × 10^5`
- `T, P` chỉ chứa các ký tự `a`–`z`.

### Test Cases

#### Test 1

**Input**
```text
ababcababa
aba
```

**Output**
```text
1 6 8
```

#### Test 2

**Input**
```text
aaaaa
aa
```

**Output**
```text
1 2 3 4
```

#### Test 3

**Input**
```text
abcdefgh
xyz
```

**Output**
```text
-1
```

#### Test 4

**Input**
```text
ababababcaab
abababca
```

**Output**
```text
3
```

#### Test 5

**Input**
```text
ttud
ttud
```

**Output**
```text
1
```

---

## TTUD-CH07-02: Đếm số từ có cùng tiền tố

- **Mã bài**: `TTUD-CH07-02`
- **Nguồn**: Bổ sung luyện tập
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho một danh sách gồm `n` từ (có thể có từ trùng nhau; mỗi lần xuất hiện được tính riêng) và `Q` truy vấn tiền tố. Với mỗi xâu truy vấn `p`, hãy đếm xem có bao nhiêu từ trong danh sách bắt đầu bằng tiền tố `p`.

### Input

- Dòng 1: Số nguyên `n`.
- `n` dòng tiếp theo: Mỗi dòng là một từ.
- Dòng tiếp theo: Số nguyên `Q`.
- `Q` dòng tiếp theo: Mỗi dòng là một xâu tiền tố `p`.

### Output

Gồm `Q` dòng, mỗi dòng là số từ bắt đầu bằng tiền tố tương ứng.

### Ràng buộc

- `1 ≤ n, Q ≤ 10^5`
- Tất cả các từ và truy vấn chỉ gồm ký tự `a`–`z`.
- Tổng độ dài tất cả các từ và truy vấn không vượt quá `5 × 10^5`.

### Test Cases

#### Test 1

**Input**
```text
5
apple
app
apricot
banana
band
4
ap
app
ban
cat
```

**Output**
```text
3
2
2
0
```

#### Test 2

**Input**
```text
5
code
code
coder
coding
code
3
code
cod
codex
```

**Output**
```text
4
5
0
```

#### Test 3

**Input**
```text
3
alpha
beta
gamma
3
delta
alphab
a
```

**Output**
```text
0
0
1
```

#### Test 4

**Input**
```text
4
a
aa
aaa
aaaa
4
a
aa
aaaa
aaaaa
```

**Output**
```text
4
3
1
0
```

#### Test 5

**Input**
```text
6
tree
trie
trim
trip
track
train
4
tr
tri
tra
tree
```

**Output**
```text
6
3
2
1
```

---

## TTUD-CH07-03: Độ dài chu kỳ nhỏ nhất của xâu

- **Mã bài**: `TTUD-CH07-03`
- **Nguồn**: Bổ sung luyện tập
- **Độ khó**: Trung bình
- **Giới hạn**: 1s / 256MB

### Đề bài

Cho một xâu `S` khác rỗng gồm các chữ cái Latin thường (đánh chỉ số từ `1` đến `|S|`). Một số nguyên dương `k` (`1 ≤ k ≤ |S|`) được gọi là một **chu kỳ** của `S` nếu `S` là tiền tố của xâu lặp vô hạn tiền tố `S[1..k]` — tương đương với `S[i] = S[i - k]` với mọi `k + 1 ≤ i ≤ |S|`.

Hãy tìm chu kỳ `k` **nhỏ nhất** của xâu `S`.

### Input

Một dòng duy nhất chứa xâu `S`.

### Output

Một số nguyên dương duy nhất là chu kỳ nhỏ nhất của `S`.

### Ràng buộc

- `1 ≤ |S| ≤ 10^6`
- `S` chỉ chứa các ký tự `a`–`z`.

### Test Cases

#### Test 1

**Input**
```text
ababab
```

**Output**
```text
2
```

#### Test 2

**Input**
```text
abcab
```

**Output**
```text
3
```

#### Test 3

**Input**
```text
zzzzz
```

**Output**
```text
1
```

#### Test 4

**Input**
```text
abcdef
```

**Output**
```text
6
```

#### Test 5

**Input**
```text
aabaa
```

**Output**
```text
3
```

---
