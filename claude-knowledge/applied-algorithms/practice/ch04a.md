# Chương 4a: bài luyện code

Mỗi bài có 5 test. Không kèm lời giải.

## CH04A-01: Tập công việc không giao nhau lớn nhất

Chủ đề: Tham lam – chọn công việc. Độ khó: Dễ. Nguồn: Từ slide gốc (W6 s32–37).

Cho `n` công việc, công việc thứ `i` bắt đầu tại thời điểm `s[i]` và kết thúc tại thời điểm `f[i]` (`s[i] < f[i]`). Hai công việc `i` và `j` được xem là **tương thích** nếu không chồng lấn thời gian, tức là `f[i] ≤ s[j]` hoặc `f[j] ≤ s[i]` (cho phép chạm nhau tại đầu mút). Hãy tìm số lượng lớn nhất các công việc đôi một tương thích.

**Input**

- Dòng 1: Số nguyên `n`.
- `n` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `s[i]` và `f[i]`.

**Output**

Một số nguyên duy nhất là số công việc tối đa có thể chọn.

**Ràng buộc**

- `1 ≤ n ≤ 10^5`
- `0 ≤ s[i] < f[i] ≤ 10^9`

**Test 1**

```text
5
1 10
2 4
3 6
5 8
7 9
```

Kết quả:

```text
2
```

**Test 2**

```text
4
0 3
3 5
5 7
7 10
```

Kết quả:

```text
4
```

**Test 3**

```text
4
1 10
2 9
3 8
4 7
```

Kết quả:

```text
1
```

**Test 4**

```text
1
100 200
```

Kết quả:

```text
1
```

**Test 5**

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

Kết quả:

```text
3
```

## CH04A-02: Lập lịch có hạn chót tối đa lợi nhuận

Chủ đề: Tham lam – lập lịch. Độ khó: Trung bình. Nguồn: Bổ sung luyện tập.

Có `n` công việc, mỗi công việc mất đúng `1` đơn vị thời gian để hoàn thành. Công việc thứ `i` có hạn chót `d[i]` (phải hoàn thành ở hoặc trước thời điểm `d[i]`) và mang lại lợi nhuận `p[i]` nếu được thực hiện. Tại mỗi đơn vị thời gian (`1, 2, ...`), chỉ được thực hiện tối đa `1` công việc. Không bắt buộc phải làm hết tất cả công việc. Hãy tìm tổng lợi nhuận lớn nhất có thể đạt được.

**Input**

- Dòng 1: Số nguyên `n`.
- `n` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `d[i]` và `p[i]`.

**Output**

Một số nguyên duy nhất là tổng lợi nhuận tối đa.

**Ràng buộc**

- `1 ≤ n ≤ 10^5`
- `1 ≤ d[i] ≤ n`
- `1 ≤ p[i] ≤ 10^9`

**Test 1**

```text
4
4 20
1 10
1 40
1 30
```

Kết quả:

```text
60
```

**Test 2**

```text
5
2 100
1 19
2 27
1 25
3 15
```

Kết quả:

```text
142
```

**Test 3**

```text
4
1 50
1 80
1 20
1 65
```

Kết quả:

```text
80
```

**Test 4**

```text
4
4 1000000000
4 1000000000
4 1000000000
4 1000000000
```

Kết quả:

```text
4000000000
```

**Test 5**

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

Kết quả:

```text
110
```

## CH04A-03: Nối dây chi phí nhỏ nhất

Chủ đề: Tham lam – priority_queue. Độ khó: Dễ. Nguồn: Bổ sung luyện tập.

Cho `n` sợi dây có độ dài lần lượt là `a[1], a[2], ..., a[n]`. Mỗi lần nối hai sợi dây có độ dài `x` và `y`, bạn thu được một sợi dây mới có độ dài `x + y` và phải trả chi phí đúng bằng `x + y`. Hãy tìm tổng chi phí nhỏ nhất để nối tất cả `n` sợi dây thành một sợi duy nhất (nếu `n = 1`, chi phí bằng `0`).

**Input**

- Dòng 1: Số nguyên `n`.
- Dòng 2: `n` số nguyên dương `a[1], a[2], ..., a[n]`.

**Output**

Một số nguyên duy nhất là tổng chi phí nhỏ nhất.

**Ràng buộc**

- `1 ≤ n ≤ 10^5`
- `1 ≤ a[i] ≤ 10^9`

**Test 1**

```text
1
100
```

Kết quả:

```text
0
```

**Test 2**

```text
4
4 3 2 6
```

Kết quả:

```text
29
```

**Test 3**

```text
4
5 5 5 5
```

Kết quả:

```text
40
```

**Test 4**

```text
4
2 2 3 3
```

Kết quả:

```text
20
```

**Test 5**

```text
5
1000000000 1000000000 1000000000 1000000000 1000000000
```

Kết quả:

```text
12000000000
```

## CH04A-04: Người thu ngân có tối ưu không?

Chủ đề: Tham lam – đổi tiền. Độ khó: Trung bình. Nguồn: W6 s14–20.

Cho `n` mệnh giá phân biệt (mỗi loại không giới hạn số lượng) và số tiền `x`. Tính hai giá trị:
1. Số đồng tiền dùng theo thuật toán **Người Thu Ngân**: mỗi bước trả đồng có mệnh giá lớn nhất không vượt quá số tiền còn lại. Nếu bị kẹt (còn tiền nhưng không có đồng nào vừa) thì ghi `-1`.
2. Số đồng tiền **ít nhất** có thể, hoặc `-1` nếu không đổi được.

**Input**

- Dòng 1: hai số nguyên `n` và `x`.
- Dòng 2: `n` mệnh giá.

**Output**

Một dòng gồm hai số theo thứ tự trên.

**Ràng buộc**

- `1 ≤ n ≤ 20`
- `1 ≤ x ≤ 10^5`, `1 ≤ mệnh giá ≤ 10^5`

**Test 1**

```text
9 140
1 10 21 34 70 100 350 1225 1500
```

Kết quả:

```text
8 2
```

**Test 2**

```text
3 15
7 8 9
```

Kết quả:

```text
-1 2
```

**Test 3**

```text
5 289
1 5 10 25 100
```

Kết quả:

```text
10 10
```

**Test 4**

```text
4 50
16 22 3 14
```

Kết quả:

```text
4 3
```

**Test 5**

```text
4 35
5 11 24 18
```

Kết quả:

```text
2 2
```

## CH04A-05: Bốn chiến lược xếp túi

Chủ đề: Tham lam – cái túi. Độ khó: Dễ. Nguồn: W6 s22–30.

Có `n` đồ vật, vật `i` có trọng lượng `W[i]`, giá trị `C[i]`; túi có dung lượng `b`. Mỗi chiến lược xét lần lượt các vật theo một thứ tự và lấy vật nếu còn vừa:
- `Greedy1`: giá trị giảm dần;
- `Greedy2`: trọng lượng tăng dần;
- `Greedy3`: tỉ số `C[i] / W[i]` giảm dần;
- `Greedy4`: kết quả tốt nhất trong ba kết quả trên.

Khi khóa sắp xếp bằng nhau, vật có chỉ số nhỏ hơn được xét trước. In tổng giá trị của từng chiến lược.

**Input**

- Dòng 1: hai số nguyên `n` và `b`.
- `n` dòng tiếp theo: hai số nguyên `W[i] C[i]`.

**Output**

Một dòng gồm bốn số: kết quả của `Greedy1`, `Greedy2`, `Greedy3`, `Greedy4`.

**Ràng buộc**

- `1 ≤ n ≤ 10^5`
- `1 ≤ b ≤ 10^9`, `1 ≤ W[i], C[i] ≤ 10^9`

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
27 19 27 27
```

**Test 2**

```text
3 19
14 20
6 16
10 8
```

Kết quả:

```text
20 24 24 24
```

**Test 3**

```text
2 1
5 9
7 7
```

Kết quả:

```text
0 0 0 0
```

**Test 4**

```text
10 40
8 17
11 28
1 5
7 4
2 22
2 27
13 18
14 9
14 17
7 17
```

Kết quả:

```text
117 120 120 120
```

**Test 5**

```text
12 22
14 21
4 8
9 25
4 4
2 6
4 20
2 10
7 29
8 6
1 4
14 26
1 5
```

Kết quả:

```text
60 57 82 82
```
