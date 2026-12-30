# Chương 5a: bài luyện code

Mỗi bài có 5 test. Không kèm lời giải.

## CH05A-01: Đường đi ngắn nhất trên lưới

Chủ đề: BFS (bổ trợ). Độ khó: Dễ. Nguồn: Bổ sung luyện tập.

Cho một lưới ô vuông kích thước `n` hàng × `m` cột gồm các ký tự:
- `.`: ô trống có thể đi qua;
- `#`: tường không thể đi qua;
- `S`: ô xuất phát (duy nhất);
- `T`: ô đích (duy nhất).

Mỗi bước di chuyển được phép đi sang một trong 4 ô kề cạnh (trên, dưới, trái, phải). Hãy tìm số bước ít nhất để đi từ `S` đến `T`, hoặc in ra `-1` nếu không có đường đi.

**Input**

- Dòng 1: Hai số nguyên `n` và `m`.
- `n` dòng tiếp theo: Mỗi dòng gồm đúng `m` ký tự mô tả lưới.

**Output**

Một số nguyên duy nhất là số bước ít nhất từ `S` đến `T` (hoặc `-1`).

**Ràng buộc**

- `1 ≤ n, m ≤ 1000`

**Test 1**

```text
4 5
S.#..
..#..
.#..#
....T
```

Kết quả:

```text
7
```

**Test 2**

```text
3 3
S#.
##.
..T
```

Kết quả:

```text
-1
```

**Test 3**

```text
1 2
ST
```

Kết quả:

```text
1
```

**Test 4**

```text
5 5
S...#
###.#
....#
.###.
...T.
```

Kết quả:

```text
13
```

**Test 5**

```text
6 7
S.#....
..#.##.
#...#..
..#.#.#
#.#...#
..#..T.
```

Kết quả:

```text
10
```

## CH05A-02: Đếm thành phần liên thông và kiểm tra chu trình

Chủ đề: DFS – liên thông, chu trình. Độ khó: Trung bình. Nguồn: Bổ sung luyện tập.

Cho một đồ thị **vô hướng đơn** gồm `n` đỉnh (đánh số từ `1` đến `n`) và `m` cạnh (không có khuyên và không có cạnh song song). Hãy xác định:
1. Số thành phần liên thông của đồ thị.
2. Đồ thị có chứa ít nhất một chu trình hay không (`YES` hoặc `NO`).

**Input**

- Dòng 1: Hai số nguyên `n` và `m`.
- `m` dòng tiếp theo: Mỗi dòng gồm hai số nguyên `u v` mô tả một cạnh vô hướng giữa `u` và `v`.

**Output**

Một dòng duy nhất gồm `<số_thành_phần_liên_thông> <YES|NO>` cách nhau bởi một dấu cách.

**Ràng buộc**

- `1 ≤ n ≤ 10^5`
- `0 ≤ m ≤ 2 × 10^5`
- `1 ≤ u, v ≤ n`, `u ≠ v`

**Test 1**

```text
5 4
1 2
1 3
2 4
3 5
```

Kết quả:

```text
1 NO
```

**Test 2**

```text
3 3
1 2
2 3
3 1
```

Kết quả:

```text
1 YES
```

**Test 3**

```text
6 3
1 2
3 4
3 5
```

Kết quả:

```text
3 NO
```

**Test 4**

```text
7 6
1 2
2 3
4 5
5 6
6 7
7 4
```

Kết quả:

```text
2 YES
```

**Test 5**

```text
5 0
```

Kết quả:

```text
5 NO
```

## CH05A-03: Đường đi ngắn nhất có trọng số không âm

Chủ đề: Dijkstra (bổ trợ). Độ khó: Trung bình. Nguồn: Bổ sung luyện tập.

Cho một đồ thị **có hướng** gồm `n` đỉnh (đánh số `1..n`), `m` cung có trọng số không âm, và một đỉnh xuất phát `s`. Đồ thị có thể chứa cung song song hoặc khuyên. Với mỗi đỉnh `i` từ `1` đến `n`, hãy tính độ dài đường đi ngắn nhất từ `s` đến `i` (in `-1` nếu không đi tới được).

**Input**

- Dòng 1: Ba số nguyên `n`, `m`, `s`.
- `m` dòng tiếp theo: Mỗi dòng gồm ba số nguyên `u v w` biểu diễn cung có hướng `u → v` với trọng số `w`.

**Output**

Một dòng gồm `n` số nguyên cách nhau bởi dấu cách là khoảng cách ngắn nhất từ `s` đến `1, 2, ..., n`.

**Ràng buộc**

- `1 ≤ n ≤ 10^5`
- `0 ≤ m ≤ 2 × 10^5`
- `1 ≤ s, u, v ≤ n`
- `0 ≤ w ≤ 10^9`

**Test 1**

```text
4 5 1
1 2 4
1 3 1
3 2 2
2 4 1
3 4 5
```

Kết quả:

```text
0 3 1 4
```

**Test 2**

```text
4 3 1
1 2 5
2 1 3
3 4 2
```

Kết quả:

```text
0 5 -1 -1
```

**Test 3**

```text
5 5 1
1 2 0
2 3 0
3 4 0
4 5 0
1 5 10
```

Kết quả:

```text
0 0 0 0 0
```

**Test 4**

```text
4 5 1
1 2 1
2 3 1
3 4 1
1 4 10
1 4 5
```

Kết quả:

```text
0 1 2 3
```

**Test 5**

```text
4 4 1
1 2 1000000000
2 3 1000000000
3 4 1000000000
1 4 2900000000
```

Kết quả:

```text
0 1000000000 2000000000 2900000000
```

## CH05A-04: Cây khung có tổng trọng số nhỏ nhất

Chủ đề: Kruskal – DSU (bổ trợ). Độ khó: Trung bình. Nguồn: Bổ sung luyện tập.

Cho một đồ thị **vô hướng** gồm `n` đỉnh (đánh số `1..n`) và `m` cạnh có trọng số dương (có thể chứa khuyên hoặc cạnh song song). Hãy tìm tổng trọng số nhỏ nhất của một cây khung nối tất cả `n` đỉnh. Nếu đồ thị không liên thông, in ra `-1`.

**Input**

- Dòng 1: Hai số nguyên `n` và `m`.
- `m` dòng tiếp theo: Mỗi dòng gồm ba số nguyên `u v w` biểu diễn cạnh vô hướng giữa `u` và `v` với trọng số `w`.

**Output**

Một số nguyên duy nhất là tổng trọng số nhỏ nhất của cây khung (hoặc `-1`).

**Ràng buộc**

- `1 ≤ n ≤ 10^5`
- `0 ≤ m ≤ 2 × 10^5`
- `1 ≤ u, v ≤ n`
- `1 ≤ w ≤ 10^9`

**Test 1**

```text
4 5
1 2 1
1 3 4
2 3 2
2 4 5
3 4 3
```

Kết quả:

```text
6
```

**Test 2**

```text
4 2
1 2 3
3 4 7
```

Kết quả:

```text
-1
```

**Test 3**

```text
1 0
```

Kết quả:

```text
0
```

**Test 4**

```text
3 5
1 1 1
1 2 10
1 2 4
2 3 6
1 3 5
```

Kết quả:

```text
9
```

**Test 5**

```text
5 6
1 2 1000000000
2 3 1000000000
3 4 1000000000
4 5 1000000000
1 5 1500000000
2 4 2000000000
```

Kết quả:

```text
4000000000
```

## CH05A-05: Đếm bốn loại cạnh DFS

Chủ đề: DFS – phân loại cạnh. Độ khó: Trung bình. Nguồn: W10 s34–35.

Cho đồ thị có hướng không có khuyên, không có cung lặp. Chạy DFS đệ quy, xét đỉnh xuất phát theo thứ tự `1, 2, ..., n` (bỏ qua đỉnh đã thăm) và xét các đỉnh kề theo thứ tự **tăng dần**.

Đếm số cạnh cây, cạnh ngược, cạnh xuôi, cạnh vòng.

**Input**

- Dòng 1: hai số nguyên `n` và `m`.
- `m` dòng tiếp theo: cung `u v`.

**Output**

Một dòng gồm bốn số: số cạnh cây, cạnh ngược, cạnh xuôi, cạnh vòng.

**Ràng buộc**

- `1 ≤ n ≤ 10^4`, `0 ≤ m ≤ 10^5`
- `1 ≤ u, v ≤ n`, `u ≠ v`

**Test 1**

```text
5 6
1 2
1 4
2 3
1 3
4 5
5 1
```

Kết quả:

```text
4 1 1 0
```

**Test 2**

```text
3 3
1 2
1 3
3 2
```

Kết quả:

```text
2 0 0 1
```

**Test 3**

```text
3 0
```

Kết quả:

```text
0 0 0 0
```

**Test 4**

```text
9 14
5 4
4 8
9 7
6 3
7 6
8 1
2 7
9 2
7 3
5 9
1 3
6 2
4 2
9 3
```

Kết quả:

```text
5 1 0 8
```

**Test 5**

```text
9 20
3 2
4 1
1 5
7 3
6 9
6 2
9 8
9 7
9 1
6 3
8 9
4 5
9 2
8 5
2 4
4 6
2 5
2 6
2 1
3 1
```

Kết quả:

```text
7 4 1 8
```

## CH05A-06: Tìm cạnh cầu

Chủ đề: DFS – cạnh cầu (Num, Low). Độ khó: Khó. Nguồn: W10 s39–42.

Cho đồ thị vô hướng, có thể không liên thông và có thể có **nhiều cạnh song song** giữa hai đỉnh. Tìm mọi cạnh cầu, tức là cạnh mà khi bỏ đi thì số thành phần liên thông tăng lên.

**Input**

- Dòng 1: hai số nguyên `n` và `m`.
- `m` dòng tiếp theo: cạnh `u v`.

**Output**

- Dòng 1: số cạnh cầu.
- Mỗi dòng tiếp theo: một cầu `u v` với `u < v`, sắp tăng theo `u` rồi theo `v`.

**Ràng buộc**

- `1 ≤ n ≤ 10^5`, `0 ≤ m ≤ 2 × 10^5`
- `1 ≤ u, v ≤ n`, `u ≠ v`

**Test 1**

```text
7 8
1 2
2 3
3 1
2 4
4 5
5 6
6 4
4 7
```

Kết quả:

```text
2
2 4
4 7
```

**Test 2**

```text
4 3
1 2
2 1
3 4
```

Kết quả:

```text
1
3 4
```

**Test 3**

```text
5 5
1 2
2 3
3 4
4 5
5 1
```

Kết quả:

```text
0
```

**Test 4**

```text
12 12
5 10
8 12
1 8
9 10
8 10
5 9
5 9
4 7
4 5
7 12
7 11
9 12
```

Kết quả:

```text
2
1 8
7 11
```

**Test 5**

```text
12 13
9 11
2 3
7 10
5 12
2 10
1 5
11 12
1 7
7 10
2 8
2 4
6 7
1 6
```

Kết quả:

```text
8
1 5
2 3
2 4
2 8
2 10
5 12
9 11
11 12
```

## CH05A-07: Tìm đỉnh khớp

Chủ đề: DFS – đỉnh khớp (Num, Low). Độ khó: Khó. Nguồn: W10 s43–45.

Cho đồ thị vô hướng đơn, có thể không liên thông. Tìm mọi đỉnh khớp, tức là đỉnh mà khi bỏ đỉnh đó cùng các cạnh kề với nó thì số thành phần liên thông tăng lên.

**Input**

- Dòng 1: hai số nguyên `n` và `m`.
- `m` dòng tiếp theo: cạnh `u v`.

**Output**

- Dòng 1: số đỉnh khớp.
- Dòng 2: các đỉnh khớp theo thứ tự tăng dần (không in dòng này nếu không có đỉnh khớp).

**Ràng buộc**

- `1 ≤ n ≤ 10^5`, `0 ≤ m ≤ 2 × 10^5`
- `1 ≤ u, v ≤ n`, `u ≠ v`

**Test 1**

```text
7 8
1 2
2 3
3 1
2 4
4 5
5 6
6 4
4 7
```

Kết quả:

```text
2
2 4
```

**Test 2**

```text
4 4
1 2
2 3
3 4
4 1
```

Kết quả:

```text
0
```

**Test 3**

```text
6 4
1 2
1 3
4 5
5 6
```

Kết quả:

```text
2
1 5
```

**Test 4**

```text
12 15
2 12
2 7
1 11
6 8
6 11
1 12
6 10
5 12
2 6
3 12
11 12
5 7
2 5
3 5
10 11
```

Kết quả:

```text
1
6
```

**Test 5**

```text
12 15
5 8
4 6
2 5
3 11
1 5
1 6
5 9
5 7
1 11
2 9
9 11
2 7
1 9
3 12
3 6
```

Kết quả:

```text
3
3 5 6
```

## CH05A-08: Thành phần liên thông mạnh

Chủ đề: Tarjan – SCC. Độ khó: Khó. Nguồn: W10 s46–49.

Cho đồ thị có hướng. Tìm tất cả thành phần liên thông mạnh.

**Input**

- Dòng 1: hai số nguyên `n` và `m`.
- `m` dòng tiếp theo: cung `u v`.

**Output**

- Dòng 1: số thành phần liên thông mạnh.
- Mỗi dòng tiếp theo: các đỉnh của một thành phần theo thứ tự tăng dần. Các thành phần in theo thứ tự tăng của đỉnh nhỏ nhất.

**Ràng buộc**

- `1 ≤ n ≤ 10^5`, `0 ≤ m ≤ 2 × 10^5`
- `1 ≤ u, v ≤ n`, `u ≠ v`

**Test 1**

```text
11 14
1 2
2 3
3 1
3 4
4 6
6 7
6 5
6 9
7 9
7 10
9 4
5 8
8 11
11 5
```

Kết quả:

```text
4
1 2 3
4 6 7 9
5 8 11
10
```

**Test 2**

```text
3 3
1 2
1 3
3 2
```

Kết quả:

```text
3
1
2
3
```

**Test 3**

```text
2 2
1 2
2 1
```

Kết quả:

```text
1
1 2
```

**Test 4**

```text
11 17
7 10
1 9
3 8
10 3
1 2
4 7
8 4
5 3
10 5
9 6
11 6
4 3
7 1
9 7
9 3
5 9
6 1
```

Kết quả:

```text
3
1 3 4 5 6 7 8 9 10
2
11
```

**Test 5**

```text
11 16
7 3
11 1
11 7
2 9
1 3
2 1
6 2
2 7
8 7
8 3
6 1
8 9
8 10
5 1
6 9
8 5
```

Kết quả:

```text
11
1
2
3
4
5
6
7
8
9
10
11
```

## CH05A-09: Đường đi dài nhất trên cây

Chủ đề: Cây – hai lần DFS. Độ khó: Trung bình. Nguồn: W11 s5–7.

Cho cây `n` đỉnh, mỗi cạnh có trọng số không âm. Tìm độ dài của đường đi có tổng trọng số lớn nhất trên cây.

**Input**

- Dòng 1: số nguyên `n`.
- `n - 1` dòng tiếp theo: ba số nguyên `u v w`.

**Output**

Một số nguyên là độ dài lớn nhất.

**Ràng buộc**

- `1 ≤ n ≤ 10^5`
- `0 ≤ w ≤ 10^9`

**Test 1**

```text
5
1 2 3
1 3 2
2 4 4
2 5 1
```

Kết quả:

```text
9
```

**Test 2**

```text
1
```

Kết quả:

```text
0
```

**Test 3**

```text
4
1 2 1000000000
2 3 1000000000
3 4 1000000000
```

Kết quả:

```text
3000000000
```

**Test 4**

```text
14
10 1 1
9 1 38
14 10 29
8 9 39
4 9 48
2 4 20
11 4 8
5 11 35
7 11 45
13 11 5
6 13 31
12 13 7
3 6 35
```

Kết quả:

```text
195
```

**Test 5**

```text
18
14 1 48
5 1 10
9 1 33
8 14 21
6 5 35
2 6 36
10 6 50
18 6 44
4 10 3
11 18 18
17 11 5
3 17 39
12 17 37
15 3 2
7 12 47
16 7 17
13 15 19
```

Kết quả:

```text
282
```

## CH05A-10: Tổng đường đi trên cây

Chủ đề: Cây – DFS1 và DFS2 (đổi gốc). Độ khó: Khó. Nguồn: W11 s8–13.

Cho cây `n` đỉnh có trọng số cạnh. Gọi `f(u)` là tổng độ dài đường đi từ mọi đỉnh khác đến `u`. Tính `f(u)` với mọi đỉnh `u`.

Gợi ý mục tiêu: O(n).

**Input**

- Dòng 1: số nguyên `n`.
- `n - 1` dòng tiếp theo: ba số nguyên `u v w`.

**Output**

Một dòng gồm `f(1), f(2), ..., f(n)`.

**Ràng buộc**

- `1 ≤ n ≤ 10^5`
- `0 ≤ w ≤ 10^4`

**Test 1**

```text
4
1 2 3
1 3 2
2 4 4
```

Kết quả:

```text
12 12 16 20
```

**Test 2**

```text
1
```

Kết quả:

```text
0
```

**Test 3**

```text
6
1 2 1
1 3 1
1 4 1
1 5 1
1 6 1
```

Kết quả:

```text
5 9 9 9 9 9
```

**Test 4**

```text
13
3 1 31
2 1 16
5 2 42
12 3 14
10 5 35
8 10 30
4 12 13
6 8 34
13 4 33
9 6 15
11 13 32
7 11 6
```

Kết quả:

```text
1096 1112 1127 1234 1238 1929 1819 1623 2094 1413 1753 1169 1465
```

**Test 5**

```text
15
2 1 21
10 2 17
12 2 40
4 2 1
15 4 3
13 4 45
14 13 36
7 14 35
6 13 12
9 6 7
8 7 14
5 6 19
11 5 23
3 11 7
```

Kết quả:

```text
1139 866 1299 859 955 784 1433 1615 875 1087 1208 1386 724 1048 898
```

## CH05A-11: Nhóm bạn

Chủ đề: Các tập rời nhau (DSU). Độ khó: Trung bình. Nguồn: Bổ trợ (W1 s6 nêu tên).

Có `n` người, ban đầu mỗi người là một nhóm. Thực hiện `Q` thao tác:
- `union a b`: gộp nhóm chứa `a` với nhóm chứa `b`;
- `same a b`: in `YES` nếu `a` và `b` cùng nhóm, ngược lại in `NO`;
- `size a`: in số người trong nhóm chứa `a`.

**Input**

- Dòng 1: hai số nguyên `n` và `Q`.
- `Q` dòng tiếp theo: mỗi dòng một thao tác.

**Output**

Với mỗi thao tác `same` hoặc `size`, in kết quả trên một dòng.

**Ràng buộc**

- `1 ≤ n, Q ≤ 2 × 10^5`

**Test 1**

```text
5 7
union 1 2
union 3 4
same 1 3
union 2 3
same 1 4
size 4
size 5
```

Kết quả:

```text
NO
YES
4
1
```

**Test 2**

```text
1 2
same 1 1
size 1
```

Kết quả:

```text
YES
1
```

**Test 3**

```text
3 4
union 1 2
union 2 1
union 1 1
size 2
```

Kết quả:

```text
2
```

**Test 4**

```text
12 21
size 6
size 5
size 8
size 5
same 2 10
same 8 7
union 8 9
size 3
union 5 1
union 8 4
size 8
size 5
union 12 12
union 1 9
same 5 6
union 9 12
size 7
union 7 11
union 12 8
union 5 10
size 4
```

Kết quả:

```text
1
1
1
1
NO
NO
1
3
2
NO
1
7
```

**Test 5**

```text
14 17
union 5 13
union 1 1
size 8
union 6 1
union 2 13
union 1 3
union 1 6
size 6
union 12 10
same 2 4
size 8
same 3 3
union 3 11
union 4 12
same 8 4
same 2 10
size 14
```

Kết quả:

```text
1
3
NO
1
YES
NO
NO
1
```
