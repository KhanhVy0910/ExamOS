@thay
@nhớ Bốn bước: trạng thái, cơ sở, công thức, đáp án.
@nhớ Đoạn con và dãy con: trạng thái **kết thúc tại** $i$.
@nhớ Hai xâu: giống thì ô chéo cộng 1, khác thì lấy lớn hơn giữa ô trên và ô trái.
@nhớ Người du lịch: trạng thái gồm chỗ đang đứng và tập đã qua, tốn $O(n^2\cdot2^n)$.
@nhớ Đọc bảng nhớ khi ô **khác** `-1`.
# Chương 4c: Quy hoạch động

## Ý tưởng: tính một lần, nhớ lại

Tính Fibonacci bằng đệ quy thường, $F_3$ bị tính hai lần, $F_2$ ba lần:

```mermaid
flowchart TD
  A[F5] --> B[F4]
  A --> C[F3]
  B --> D[F3]
  B --> E[F2]
  C --> F[F2]
  C --> G[F1]
  D --> H[F2]
  D --> I[F1]
```

Lưu kết quả vào mảng thì mỗi giá trị chỉ tính một lần, từ hàm mũ xuống $O(n)$.

@mã 3.1: Fib

## Bốn bước làm mọi bài

1. **Trạng thái:** `f(…)` nghĩa là gì? Viết thành một câu đầy đủ.
2. **Cơ sở:** bài nhỏ nhất có đáp án là bao nhiêu?
3. **Công thức:** ở bước cuối có những lựa chọn nào? Lấy tốt nhất.
4. **Đáp án** nằm ở ô nào? Cần in lời giải thì truy vết ngược.

## Đoạn con có tổng lớn nhất

**Trạng thái:** $f(i)$ là tổng lớn nhất của đoạn **kết thúc tại** $i$.

**Lựa chọn tại $i$:** nối vào đoạn trước, hoặc bắt đầu đoạn mới.

$$f(i)=\max(a_i,\ a_i+f(i-1))$$

```mang
a | -2 1 -3 4 -1 2 1 -5 4
f | -2 1 -2 4 3 5 *6 1 5
Đoạn tìm được
| ~-2 ~1 ~-3 !4 !-1 !2 !1 ~-5 ~4
```

Tại số 4: nối thì $4-2=2$, bắt đầu mới thì được 4, nên bắt đầu mới. Đáp án là ô lớn nhất: **6**.

@mã 3.1: MaxSum solveMaxSubarray

> **Dễ nhầm:** khởi tạo đáp án bằng 0 thì sai khi dãy toàn số âm. Bắt đầu từ `a[1]`.

## Đổi tiền

**Trạng thái:** $f(i,x)$ là số đồng ít nhất để đổi $x$, chỉ dùng $i$ loại đồng đầu.

**Lựa chọn:** không dùng loại $i$, hoặc dùng một đồng loại $i$.

$$f(i,x)=\min\big(f(i-1,x),\ 1+f(i,x-D_i)\big)$$

**Ví dụ.** Đổi 10 bằng các đồng 1, 5, 7:

```mang
chỉ số | 0 1 2 3 4 5 6 7 8 9 10
thêm đồng 1 | 0 1 2 3 4 5 6 7 8 9 10
thêm đồng 5 | 0 1 2 3 4 1 2 3 4 5 2
thêm đồng 7 | 0 1 2 3 4 1 2 1 2 3 !2
```

Ô cuối: không dùng đồng 7 được 2 đồng, dùng đồng 7 thì mất $1+f(3)=1+3=4$. Chọn **2**, tức 5 + 5. Tham lam ở chương 4a cho 4 đồng.

@mã 3.2

## Dãy con tăng dài nhất

Dãy con **không cần liền nhau**, chỉ cần giữ thứ tự.

**Trạng thái:** $f(i)$ là độ dài dãy con tăng dài nhất **kết thúc tại** $a_i$.

$$f(i)=1+\max f(j)\quad\text{với } j<i,\ a_j<a_i$$

Không có $j$ nào thì $f(i)=1$.

```mang
chỉ số | 1 2 3 4 5 6
a | 2 0 6 1 2 9
f | 1 1 2 2 3 *4
Truy vết ngược: 9 lấy từ 2, 2 lấy từ 1, 1 lấy từ 0
| ~2 !0 ~6 !1 !2 !9
```

Đáp án **4**: dãy 0 1 2 9.

@mã 3.3

**Bản nhanh** $O(n\log n)$ ở hàm cuối giữ `tails[len]`, là số cuối nhỏ nhất của dãy tăng dài `len`:

| Đọc | tails |
|---|---|
| 2 | 2 |
| 0 | 0 |
| 6 | 0 6 |
| 1 | 0 1 |
| 2 | 0 1 2 |
| 9 | 0 1 2 9 |

> **Dễ nhầm:** `tails` cho đúng **độ dài**, nhưng nội dung của nó không phải lúc nào cũng là một dãy con thật.

## Dãy con chung dài nhất

**Trạng thái:** $f(i,j)$ là độ dài dãy chung của $i$ ký tự đầu xâu X và $j$ ký tự đầu xâu Y.

- Hai ký tự cuối **giống** nhau: lấy ô chéo cộng 1.
- **Khác** nhau: lấy số lớn hơn giữa ô trên và ô trái.

**Ví dụ.** X = `abcb`, Y = `bdcab`. Ô tô màu là nơi nhận ký tự khi truy vết:

```mang
| _ _ b d c a b
| _ 0 0 0 0 0 0
| a 0 0 0 0 1 1
| b 0 !1 1 1 1 2
| c 0 1 1 !2 2 2
| b 0 1 1 2 2 !3
```

Đáp án **3**: `bcb`.

**Truy vết** từ ô cuối: hai ký tự giống thì nhận và đi chéo, khác thì đi về phía ô có số lớn hơn.

@mã 3.4

## Người du lịch với bitmask

**Đề:** đi qua mọi thành phố đúng một lần rồi về chỗ cũ, tổng đường ngắn nhất.

**Lưu tập thành phố đã qua bằng một số nguyên.** Đã qua 0, 1 và 3:

```mang
thành phố | 3 2 1 0
bit | !1 0 !1 !1
```

Số nhị phân 1011, tức 11.

| Việc | Viết |
|---|---|
| $j$ đã qua chưa? | `S & (1 << j)` |
| thêm $j$ | `S \| (1 << j)` |
| đủ $n$ thành phố | `S == (1 << n) - 1` |

**Trạng thái:** $f(i,S)$ là đường ngắn nhất khi đang ở $i$, đã qua tập $S$, để đi hết phần còn lại rồi về 0.

$$f(i,S)=\min_{j\notin S}\big(c_{ij}+f(j,\,S\cup\{j\})\big)$$

**Ví dụ.** Bốn thành phố:

```dothi
cỡ | 340 240
x | 0 6 |
y | 0 6 |
vạch x |
vạch y |
đường | 1,5 5,5 5,1 1,1 1,5
đường | 1,5 5,1
đường | 1,1 5,5
điểm | 1,5 0; 5,5 1; 5,1 2; 1,1 3
chữ | 3,5.35 10; 5.4,3 35; 3,0.65 30; 0.6,3 20; 2.2,3.4 15; 4.1,3.7 25
```

| Đi trước tới | Phần còn lại tốt nhất | Tổng |
|---|---|---|
| 1 | 1 → 3 → 2 → 0: 25 + 30 + 15 = 70 | 10 + 70 = **80** |
| 2 | 2 → 3 → 1 → 0: 30 + 25 + 10 = 65 | 15 + 65 = **80** |
| 3 | 3 → 1 → 2 → 0: 25 + 35 + 15 = 75 | 20 + 75 = 95 |

Đáp án **80**. Hai dòng đầu là cùng một vòng đi theo hai chiều.

@mã 3.5

Tốn $O(n^2\cdot2^n)$, chạy được tới khoảng $n=20$.

## Dạng bài và cách nhận ra

| Đề hỏi | Trạng thái thường dùng |
|---|---|
| đoạn liên tiếp tốt nhất | kết thúc tại $i$ |
| dãy con có thứ tự | kết thúc tại $i$ |
| so hai xâu | $i$ ký tự đầu, $j$ ký tự đầu |
| chọn vật, tổng có hạn | $i$ vật đầu, còn $x$ |
| $n$ khoảng 20, đi qua mọi điểm | đang ở $i$, tập đã qua $S$ |

## Lỗi hay gặp

- Nhớ kết quả bằng `-1` thì phải viết `if (mem[i] != -1) return mem[i];`
- Dùng vô cùng lớn rồi cộng thêm 1 có thể tràn. Chọn `1e9`, đừng chọn `INT_MAX`.
- Bảng `10^4 × 10^4` số nguyên tốn khoảng 400 MB.

## Lỗi in trong slide

- Slide 17, 32, 39: điều kiện đọc bảng nhớ ghi `== -1`, đúng là `!= -1`.
- Slide 37: cơ sở của dãy con tăng ghi `A[1]`, đúng là `1`.
- Slide 40: đọc `mem[i]` khi chưa gọi `LIS(i)`.
- Slide 23–27: `MaxSum(1)` không lưu vào `mem[1]`.
- Slide 34, 50, 52: truy vết đọc ô cơ sở chưa được lưu nên thiếu phần tử.
- Slide 52: vòng lặp dừng sớm và ngăn xếp phải là `stack<char>`.
- Slide 58, 61: vòng lặp `j <= n`, đúng là `j < n`. Hàm truy vết thiếu `return`.

## Tra trong bài giảng

| Mục | Tuần 8–9, slide |
|---|---|
| Bốn bước, Fibonacci | 7–18 |
| Đoạn con lớn nhất | 19–27 |
| Đổi tiền | 29–34 |
| Dãy con tăng | 35–44 |
| Dãy con chung | 45–52 |
| Người du lịch | 53–63 |
