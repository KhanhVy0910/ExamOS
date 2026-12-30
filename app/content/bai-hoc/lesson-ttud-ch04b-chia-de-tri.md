@thay
@nhớ So $a$ với $b^k$ để ra độ phức tạp.
@nhớ Đoạn con lớn nhất: trái, phải, hoặc vắt qua giữa.
@nhớ Tìm vị trí cuối cùng đạt thì ô giữa phải là `(lo + hi + 1) / 2`.
@nhớ Lũy thừa nhanh: gọi đệ quy **một lần** rồi bình phương.
# Chương 4b: Chia để trị

## Ba bước

1. **Chia** bài lớn thành các bài nhỏ cùng loại.
2. **Giải** từng bài nhỏ bằng đệ quy.
3. **Ghép** kết quả lại.

**Ví dụ.** Sắp xếp 5 2 8 1:

```mermaid
flowchart TD
  A[5 2 8 1] --> B[5 2]
  A --> C[8 1]
  B --> D[5]
  B --> E[2]
  C --> F[8]
  C --> G[1]
  D --> H[2 5]
  E --> H
  F --> I[1 8]
  G --> I
  H --> J[1 2 5 8]
  I --> J
```

Nửa trên là chia, nửa dưới là ghép.

## Tính độ phức tạp

$$T(n)=a\,T(n/b)+n^k$$

$a$ là số bài con, $n/b$ là cỡ mỗi bài con, $n^k$ là chi phí chia và ghép.

| So sánh | Kết quả |
|---|---|
| $a>b^k$ | $O(n^{\log_b a})$ |
| $a=b^k$ | $O(n^k\log n)$ |
| $a<b^k$ | $O(n^k)$ |

| Thuật toán | $a,\ b,\ k$ | Kết quả |
|---|---|---|
| Sắp xếp trộn | 2, 2, 1 | $O(n\log n)$ |
| Tìm nhị phân | 1, 2, 0 | $O(\log n)$ |
| $T(n)=4T(n/2)+n$ | 4, 2, 1 | $O(n^2)$ |
| $T(n)=2T(n/2)+n^2$ | 2, 2, 2 | $O(n^2)$ |

## Sắp xếp trộn

Phần đáng chú ý là bước ghép hai nửa đã sắp. So hai số đầu, lấy số nhỏ hơn:

```mang
So 2 với 1: lấy 1
trái | *2 5
phải | *1 8
kết quả | !1 _ _ _
So 2 với 8: lấy 2
trái | *2 5
phải | ~1 *8
kết quả | !1 !2 _ _
So 5 với 8: lấy 5
trái | ~2 *5
phải | ~1 *8
kết quả | !1 !2 !5 _
Trái hết: chép phần còn lại
trái | ~2 ~5
phải | ~1 *8
kết quả | !1 !2 !5 !8
```

@mã 3.1: Merge MergeSort

Hàm trả về **số cặp nghịch thế**, tức số cặp đứng trước mà lớn hơn. Chỉ cần sắp xếp thì bỏ biến `inv`.

## Đoạn con có tổng lớn nhất

**Ý tưởng:** chia đôi. Đoạn tốt nhất nằm hẳn bên trái, hẳn bên phải, hoặc **vắt qua giữa**.

**Ví dụ.** Dãy $-2,1,-3,4,-1\;|\;2,1,-5,4$

```mang
Tốt nhất bên trái: 4
| -2 1 -3 !4 -1 2 1 -5 4
Tốt nhất bên phải: 4
| -2 1 -3 4 -1 2 1 -5 !4
Vắt qua giữa: 3 + 3 = 6
| -2 1 -3 *4 *-1 *2 *1 -5 4
```

Tính đoạn vắt giữa: từ giữa đi sang trái lấy tổng lớn nhất, được $-1+4=3$. Từ giữa đi sang phải, được $2+1=3$. Đáp án **6**.

@mã 3.1: MaxLeftMid MaxRightMid SubSeqMax

Tốn $O(n\log n)$. Chương 4c có cách $O(n)$.

## Tìm nhị phân

**Điều kiện dùng:** câu trả lời đúng hoặc sai chỉ **đổi một lần** khi đi từ trái sang phải.

**Ví dụ.** Tìm vị trí đầu tiên có giá trị từ 4 trở lên trong 2 4 4 7 9.

```mang
Giữa là ô 2, giá trị 4: đạt. Giữ nửa trái, kể cả ô giữa
chỉ số | 0 1 2 3 4
| 2 4 *4 7 9
Giữa là ô 1, giá trị 4: đạt
| 2 *4 4 ~7 ~9
Giữa là ô 0, giá trị 2: không đạt. Bỏ ô 0
| *2 4 ~4 ~7 ~9
Còn một ô
| ~2 !4 ~4 ~7 ~9
```

**Hai khuôn cần thuộc:**

| Tìm | Ô giữa | Đạt | Không đạt |
|---|---|---|---|
| vị trí **đầu tiên** đạt | `(lo + hi) / 2` | `hi = mid` | `lo = mid + 1` |
| vị trí **cuối cùng** đạt | `(lo + hi + 1) / 2` | `lo = mid` | `hi = mid - 1` |

@mã 3.2

> **Dễ nhầm:** tìm vị trí cuối mà quên `+ 1` ở ô giữa thì khi còn hai ô, chương trình lặp mãi không dừng.

## Tìm nhị phân trên đáp án

**Dùng khi:** khó tính thẳng đáp án, nhưng cho trước một giá trị thì **kiểm tra được dễ dàng**.

**Ví dụ.** Có ba dây dài 8, 5, 7. Cắt được ít nhất 5 đoạn bằng nhau, độ dài nguyên, dài nhất có thể.

Đoạn càng dài thì cắt được càng ít, nên dùng được. Với độ dài $L$, số đoạn là $\lfloor8/L\rfloor+\lfloor5/L\rfloor+\lfloor7/L\rfloor$.

| Khoảng | Thử $L$ | Số đoạn | Đủ 5? |
|---|---|---|---|
| 1–8 | 5 | 1 + 1 + 1 = 3 | không |
| 1–4 | 3 | 2 + 1 + 2 = 5 | đủ |
| 3–4 | 4 | 2 + 1 + 1 = 4 | không |

Đáp án **3**.

```cpp
bool du(long long L) {
    long long dem = 0;
    for (long long x : day) dem += x / L;
    return dem >= can;
}
// tìm vị trí cuối cùng đạt trên khoảng 1..dài nhất
long long lo = 1, hi = daiNhat;
while (lo < hi) {
    long long mid = (lo + hi + 1) / 2;
    if (du(mid)) lo = mid; else hi = mid - 1;
}
```

Đoạn này giả sử luôn cắt được với $L=1$.

## Lũy thừa nhanh

**Ý tưởng:** tính $x^{n/2}$ **một lần** rồi bình phương.

$$x^{13}=(x^6)^2\cdot x,\qquad x^6=(x^3)^2,\qquad x^3=(x^1)^2\cdot x$$

**Ví dụ.** $3^{13}\bmod1000$:

```mermaid
flowchart RL
  A["3^1 = 3"] -->|"3·3·3"| B["3^3 = 27"]
  B -->|"27·27"| C["3^6 = 729"]
  C -->|"729·729·3"| D["3^13, dư 323"]
```

@mã 3.3: binPow

> **Dễ nhầm:** viết `pow(x, n/2) * pow(x, n/2)` là gọi hai lần, lại thành $O(n)$. Phải lưu vào biến.

Cách này dùng được cho mọi phép nhân có tính kết hợp, kể cả nhân ma trận.

## Ký tự thứ i của xâu Fibonacci

$G_1$ là `a`, $G_2$ là `b`, và $G_n=G_{n-2}+G_{n-1}$. Xâu dài rất nhanh nên không dựng ra được. Chỉ cần xét ký tự rơi vào **nửa nào**.

**Ví dụ.** Ký tự thứ 6 của $G_6$:

```mang
G6 = G4 + G5. Thứ 6 nằm trong G5, vị trí 6 - 3 = 3
| ~b ~a ~b a b *b a b
G5 = G3 + G4. Thứ 3 nằm trong G4, vị trí 3 - 2 = 1
| ~a ~b *b a b
G4 = G2 + G3. Thứ 1 nằm trong G2
| *b ~a ~b
```

Kết quả `b`.

@mã 3.3: fibChar

## Dạng bài và cách nhận ra

| Dấu hiệu | Dùng |
|---|---|
| "lớn nhất sao cho vẫn…", "nhỏ nhất đủ để…" | tìm nhị phân trên đáp án |
| $n$ tới $10^{18}$, tính lũy thừa | lũy thừa nhanh |
| dãy đã sắp, nhiều truy vấn | tìm nhị phân |
| hai nửa giải độc lập, ghép được | chia để trị |

## Lỗi in trong slide

- Slide 17: nói tổng độ dài hai đoạn, đúng là tổng **giá trị**.
- Slide 18 và 19 gọi cùng một hàm bằng hai tên: `MaxLeft` và `MaxLeftMid`.

## Tra trong bài giảng

| Mục | Tuần 7, slide |
|---|---|
| Sơ đồ, độ phức tạp | 4–11 |
| Sắp xếp trộn | 12–15 |
| Đoạn con lớn nhất | 16–19 |
| Tìm nhị phân | 20–30 |
| Lũy thừa nhanh | 33–37 |
| Xâu Fibonacci | 38–41 |
