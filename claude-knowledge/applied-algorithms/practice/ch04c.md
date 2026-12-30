# Chương 4c: bài luyện code

Mỗi bài có 5 test. Không kèm lời giải.

## CH04C-01: Bài toán cái túi 0/1

Chủ đề: Quy hoạch động – cái túi. Độ khó: Trung bình. Nguồn: Từ slide gốc (W6 s22–30).

Có `n` đồ vật, đồ vật thứ `i` có trọng lượng `w[i]` và giá trị `v[i]`. Một cái túi có sức chứa tối đa `W`. Mỗi đồ vật chỉ có thể chọn **tối đa một lần** (hoặc chọn hoặc không chọn). Hãy tìm tổng giá trị lớn nhất có thể mang theo sao cho tổng trọng lượng không vượt quá `W`.

**Input**

- Dòng 1: Hai số nguyên `n` và `W`.
- `n` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `w[i]` và `v[i]`.

**Output**

Một số nguyên duy nhất là tổng giá trị lớn nhất.

**Ràng buộc**

- `1 ≤ n ≤ 100`
- `1 ≤ W ≤ 10^4`
- `1 ≤ w[i] ≤ 10^4`
- `1 ≤ v[i] ≤ 10^9`

**Test 1**

```text
4 11
4 9
5 10
6 18
10 27
```

Kết quả:

```text
28
```

**Test 2**

```text
2 10
1 10
10 99
```

Kết quả:

```text
99
```

**Test 3**

```text
3 5
6 10
7 20
8 30
```

Kết quả:

```text
0
```

**Test 4**

```text
5 10
2 3
3 4
4 5
5 8
9 10
```

Kết quả:

```text
15
```

**Test 5**

```text
4 10
5 1000000000
5 1000000000
5 1000000000
10 2500000000
```

Kết quả:

```text
2500000000
```

## CH04C-02: Dãy con tăng chặt dài nhất

Chủ đề: Quy hoạch động – LIS. Độ khó: Trung bình. Nguồn: Từ slide gốc (W8–9 s35–44).

Cho dãy số nguyên `a[1], a[2], ..., a[n]`. Một **dãy con** thu được bằng cách xóa một số phần tử (có thể không xóa phần tử nào) và giữ nguyên thứ tự của các phần tử còn lại. Hãy tìm độ dài lớn nhất của một dãy con **tăng chặt** (`a[i_1] < a[i_2] < ... < a[i_k]` với `i_1 < i_2 < ... < i_k`).

**Input**

- Dòng 1: Số nguyên `n`.
- Dòng 2: `n` số nguyên `a[1], a[2], ..., a[n]`.

**Output**

Một số nguyên duy nhất là độ dài lớn nhất tìm được.

**Ràng buộc**

- `1 ≤ n ≤ 10^5`
- `-10^9 ≤ a[i] ≤ 10^9`

**Test 1**

```text
8
10 9 2 5 3 7 101 18
```

Kết quả:

```text
4
```

**Test 2**

```text
5
9 7 5 3 1
```

Kết quả:

```text
1
```

**Test 3**

```text
6
4 4 4 4 4 4
```

Kết quả:

```text
1
```

**Test 4**

```text
7
-10 -2 -5 -1 0 -3 4
```

Kết quả:

```text
5
```

**Test 5**

```text
12
3 10 2 1 20 4 6 7 2 8 9 5
```

Kết quả:

```text
6
```

## CH04C-03: Dãy con chung dài nhất

Chủ đề: Quy hoạch động – LCS. Độ khó: Trung bình. Nguồn: Từ slide gốc (W8–9 s45–52).

Cho hai xâu ký tự `X` và `Y` chỉ gồm các chữ cái Latin thường. Hãy tìm độ dài của dãy con chung dài nhất giữa `X` và `Y` (các ký tự trong dãy con không nhất thiết liên tiếp nhưng phải giữ nguyên thứ tự tương đối).

**Input**

- Dòng 1: Xâu `X`.
- Dòng 2: Xâu `Y`.

**Output**

Một số nguyên duy nhất là độ dài dãy con chung dài nhất.

**Ràng buộc**

- `1 ≤ |X|, |Y| ≤ 1000`
- `X, Y` chỉ chứa các ký tự `a`–`z`.

**Test 1**

```text
abcb
bdcab
```

Kết quả:

```text
3
```

**Test 2**

```text
abc
def
```

Kết quả:

```text
0
```

**Test 3**

```text
algorithm
algorithm
```

Kết quả:

```text
9
```

**Test 4**

```text
axybczd
abcd
```

Kết quả:

```text
4
```

**Test 5**

```text
aggtab
gxtxayb
```

Kết quả:

```text
4
```

## CH04C-04: Đổi tiền với số đồng ít nhất

Chủ đề: Quy hoạch động – đổi tiền. Độ khó: Trung bình. Nguồn: Từ slide gốc (W8–9 s29–34).

Cho `n` mệnh giá tiền nguyên dương phân biệt `d[1], d[2], ..., d[n]` (mỗi mệnh giá có số lượng không giới hạn) và một số tiền cần đổi `X`. Hãy tìm số lượng đồng tiền **ít nhất** có tổng giá trị đúng bằng `X`. Nếu không thể đổi được, in ra `-1`.

**Input**

- Dòng 1: Hai số nguyên `n` và `X`.
- Dòng 2: `n` số nguyên dương phân biệt `d[1], d[2], ..., d[n]`.

**Output**

Một số nguyên duy nhất là số đồng tiền ít nhất (hoặc `-1` nếu không thể đổi).

**Ràng buộc**

- `1 ≤ n ≤ 100`
- `0 ≤ X ≤ 10^5`
- `1 ≤ d[i] ≤ 10^5`

**Test 1**

```text
9 140
1 10 21 34 70 100 350 1225 1500
```

Kết quả:

```text
2
```

**Test 2**

```text
3 15
7 8 9
```

Kết quả:

```text
2
```

**Test 3**

```text
3 7
2 4 6
```

Kết quả:

```text
-1
```

**Test 4**

```text
3 0
1 5 10
```

Kết quả:

```text
0
```

**Test 5**

```text
4 63
1 5 21 25
```

Kết quả:

```text
3
```

## CH04C-05: Đếm số cách đổi tiền

Chủ đề: Quy hoạch động – đổi tiền. Độ khó: Trung bình. Nguồn: W8–9 s29–33 (biến thể).

Cho `n` mệnh giá phân biệt, mỗi loại không giới hạn số lượng. Đếm số cách đổi đúng số tiền `x`. Hai cách khác nhau nếu số lượng của ít nhất một mệnh giá khác nhau (**không** phân biệt thứ tự trả). In kết quả theo modulo `10^9 + 7`.

**Input**

- Dòng 1: hai số nguyên `n` và `x`.
- Dòng 2: `n` mệnh giá.

**Output**

Một số nguyên là số cách theo modulo.

**Ràng buộc**

- `1 ≤ n ≤ 100`, `0 ≤ x ≤ 10^5`
- `1 ≤ mệnh giá ≤ 10^5`

**Test 1**

```text
3 5
1 2 5
```

Kết quả:

```text
4
```

**Test 2**

```text
2 3
2 4
```

Kết quả:

```text
0
```

**Test 3**

```text
3 0
3 5 7
```

Kết quả:

```text
1
```

**Test 4**

```text
6 499
6 39 38 36 14 24
```

Kết quả:

```text
3991
```

**Test 5**

```text
6 822
4 13 26 22 2 36
```

Kết quả:

```text
2046554
```

## CH04C-06: Đoạn con tổng lớn nhất kèm vị trí

Chủ đề: Quy hoạch động – Kadane, truy vết. Độ khó: Trung bình. Nguồn: W8–9 s19–27.

Cho dãy số nguyên `a[1..n]`. Tìm đoạn con liên tiếp **khác rỗng** có tổng lớn nhất và in vị trí của nó.

Nếu có nhiều đoạn cùng đạt tổng lớn nhất, chọn đoạn có đầu phải `R` nhỏ nhất; nếu vẫn còn nhiều, chọn đoạn ngắn nhất.

**Input**

- Dòng 1: số nguyên `n`.
- Dòng 2: `n` số nguyên.

**Output**

Một dòng gồm ba số: tổng lớn nhất, `L`, `R` (chỉ số từ `1`).

**Ràng buộc**

- `1 ≤ n ≤ 10^5`
- `|a[i]| ≤ 10^4`

**Test 1**

```text
9
-2 1 -3 4 -1 2 1 -5 4
```

Kết quả:

```text
6 4 7
```

**Test 2**

```text
3
-5 -2 -8
```

Kết quả:

```text
-2 2 2
```

**Test 3**

```text
5
0 0 3 -3 3
```

Kết quả:

```text
3 3 3
```

**Test 4**

```text
28
8 17 11 14 -5 5 0 13 5 -6 -7 -3 2 16 -11 14 7 15 19 14 -6 13 -3 -7 10 14 -15 11
```

Kết quả:

```text
149 1 26
```

**Test 5**

```text
23
7 1 -10 12 6 4 -14 3 -4 5 -18 10 10 -16 19 13 -3 -6 1 -3 -8 5 -15
```

Kết quả:

```text
36 12 16
```

## CH04C-07: Phân công công việc

Chủ đề: Quy hoạch động bitmask. Độ khó: Khó. Nguồn: W8–9 s53–60 (vận dụng).

Có `n` người và `n` công việc. Người `i` làm việc `j` tốn chi phí `c[i][j]`. Mỗi người làm đúng một việc và mỗi việc do đúng một người làm. Tìm tổng chi phí nhỏ nhất.

Gợi ý mục tiêu: dùng trạng thái là tập việc đã giao, O(n · 2^n).

**Input**

- Dòng 1: số nguyên `n`.
- `n` dòng tiếp theo: dòng `i` gồm `n` số nguyên `c[i][1..n]`.

**Output**

Một số nguyên là tổng chi phí nhỏ nhất.

**Ràng buộc**

- `1 ≤ n ≤ 18`
- `0 ≤ c[i][j] ≤ 10^6`

**Test 1**

```text
3
4 1 3
2 0 5
3 2 2
```

Kết quả:

```text
5
```

**Test 2**

```text
1
7
```

Kết quả:

```text
7
```

**Test 3**

```text
2
1 2
1 100
```

Kết quả:

```text
3
```

**Test 4**

```text
7
95 29 81 96 4 62 14
75 95 74 84 85 54 98
11 81 18 96 67 41 86
82 35 28 99 3 87 71
75 52 77 24 56 6 46
66 48 30 97 65 61 73
22 39 68 78 22 71 58
```

Kết quả:

```text
175
```

**Test 5**

```text
7
37 24 49 34 21 41 49
88 30 26 40 96 62 93
7 29 67 74 40 22 57
18 38 93 17 22 64 15
65 55 52 86 11 91 83
68 38 78 49 66 30 51
86 36 52 53 4 53 48
```

Kết quả:

```text
159
```

## CH04C-08: In dãy con tăng dài nhất

Chủ đề: Quy hoạch động – LIS, truy vết. Độ khó: Khó. Nguồn: W8–9 s35–44.

Cho dãy số nguyên `a[1..n]`. In độ dài và một dãy con **tăng chặt** dài nhất. Nếu có nhiều dãy, in dãy có thứ tự từ điển nhỏ nhất (so sánh lần lượt theo giá trị).

**Input**

- Dòng 1: số nguyên `n`.
- Dòng 2: `n` số nguyên.

**Output**

- Dòng 1: độ dài dãy con.
- Dòng 2: các giá trị của dãy con.

**Ràng buộc**

- `1 ≤ n ≤ 2000`
- `|a[i]| ≤ 10^9`

**Test 1**

```text
6
2 0 6 1 2 9
```

Kết quả:

```text
4
0 1 2 9
```

**Test 2**

```text
4
5 4 3 3
```

Kết quả:

```text
1
3
```

**Test 3**

```text
6
3 4 1 2 5 5
```

Kết quả:

```text
3
1 2 5
```

**Test 4**

```text
24
29 57 18 17 50 27 56 59 1 32 53 30 43 21 3 38 2 2 43 50 44 14 47 23
```

Kết quả:

```text
7
17 27 30 38 43 44 47
```

**Test 5**

```text
22
50 6 52 49 57 18 16 11 24 60 44 57 44 20 17 39 33 20 14 43 55 15
```

Kết quả:

```text
6
6 11 17 20 43 55
```

## CH04C-09: Biến đổi xâu bằng xóa và chèn

Chủ đề: Quy hoạch động – LCS. Độ khó: Trung bình. Nguồn: W8–9 s45–49 (vận dụng).

Cho hai xâu `X` và `Y`. Mỗi bước được xóa một ký tự bất kỳ hoặc chèn một ký tự bất kỳ vào vị trí bất kỳ của `X`. Tìm số bước ít nhất để biến `X` thành `Y`.

**Input**

- Dòng 1: xâu `X`.
- Dòng 2: xâu `Y`.

**Output**

Một số nguyên là số bước ít nhất.

**Ràng buộc**

- `1 ≤ |X|, |Y| ≤ 1000`
- Các xâu chỉ gồm chữ cái thường.

**Test 1**

```text
abcb
bdcab
```

Kết quả:

```text
3
```

**Test 2**

```text
aaa
bb
```

Kết quả:

```text
5
```

**Test 3**

```text
algorithm
algorithm
```

Kết quả:

```text
0
```

**Test 4**

```text
bcbcaacbbccacca
acbbcbbacccbbacabbcaa
```

Kết quả:

```text
14
```

**Test 5**

```text
aabababacbaabbcca
bbabaccbbaababa
```

Kết quả:

```text
8
```
