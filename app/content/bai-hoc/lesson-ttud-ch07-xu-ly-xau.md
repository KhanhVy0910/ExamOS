@thay
@nhớ KMP không bao giờ lùi trên văn bản, luôn $O(N+M)$.
@nhớ `pi[q]` là độ dài đoạn đầu dài nhất cũng là đoạn cuối của `q` ký tự đầu.
@nhớ Boyer–Moore so từ **phải sang trái**, lệch thì trượt theo vị trí cuối của ký tự gây lệch.
@nhớ Rabin–Karp: mã bằng nhau vẫn phải so lại từng ký tự.
# Chương 7: Xử lý xâu

## Bài toán

Tìm mẫu P dài $M$ trong văn bản T dài $N$. Cách thô là đặt mẫu ở mọi vị trí rồi so, tốn $O(NM)$. Ba thuật toán dưới đây tránh việc so lại từ đầu.

| Thuật toán | Mẹo | Xấu nhất |
|---|---|---|
| KMP | nhớ phần đã khớp | $O(N+M)$ |
| Boyer–Moore | nhảy xa khi gặp ký tự lạ | $O(NM)$ |
| Rabin–Karp | so mã số thay vì so chữ | $O(NM)$ |

## KMP

**Quan sát:** đã khớp `ababab` rồi mới lệch thì không cần làm lại từ đầu, vì đoạn cuối `abab` cũng chính là đoạn đầu của mẫu.

```mang
Lệch ở ô vàng
T | a b a b a b *a b c a
P | !a !b !a !b !a !b *c a _ _
Trượt mẫu, bốn ký tự vẫn khớp
T | a b a b a b *a b c a
P | _ _ !a !b !a !b *a b c a
```

**Bảng `pi`** cho biết trượt tới đâu: độ dài đoạn đầu dài nhất cũng là đoạn cuối, không tính cả xâu.

```mang
chỉ số | 1 2 3 4 5 6 7 8
P | a b a b a b c a
pi | 0 0 1 2 3 *4 0 1
```

Sáu ký tự đầu `ababab`: đoạn đầu `abab` bằng đoạn cuối `abab`, nên `pi[6] = 4`.

**Cách tính `pi` bằng tay,** tại ô $q$ với $k$ là giá trị ô trước:

1. Ký tự thứ $k+1$ giống ký tự thứ $q$ thì `pi[q] = k + 1`.
2. Khác thì đổi $k$ thành `pi[k]` rồi so lại.
3. $k$ đã về 0 mà vẫn khác thì `pi[q] = 0`.

**Ví dụ ô 7,** ký tự `c`, bắt đầu với $k=4$:

| $k$ | So | Kết quả |
|---|---|---|
| 4 | P[5] = a với c | khác, $k$ thành `pi[4]` = 2 |
| 2 | P[3] = a với c | khác, $k$ thành `pi[2]` = 0 |
| 0 | P[1] = a với c | khác, `pi[7] = 0` |

**Tìm trong T,** $q$ là số ký tự đang khớp:

```mang
chỉ số | 1 2 3 4 5 6 7 8 9 10
T | a b a b a b a b c a
q | 1 2 3 4 5 6 *5 6 7 !8
```

Ở ô 7, $q$ từ 6 lùi về `pi[6] = 4`, khớp thêm một ký tự thành 5. Ở ô 10, $q=8$ là khớp cả mẫu, bắt đầu từ vị trí $10-8+1=3$.

**Vì sao nhanh?** Mỗi ký tự làm $q$ tăng nhiều nhất 1, nên tổng số lần lùi không quá $N$.

@mã 3.3

> **Dễ nhầm:** khớp xong phải đặt `q = pi[M]`, không đặt về 0. Tìm `aa` trong `aaa` có **hai** kết quả chồng nhau.

## Boyer–Moore

**So từ phải sang trái.** Gặp ký tự lệch thì kéo mẫu sao cho ký tự đó trùng với vị trí **cuối cùng** của nó trong mẫu.

$$\text{trượt}=\max(j-last[x],\ 1)$$

**Ví dụ.** T = `abacbacacbacacba`, P = `acba`. Bảng `last`: a là 3, b là 2, c là 1, ký tự khác là −1.

```mang
Vị trí 0: lệch ở chữ c, trượt 3 - 1 = 2
T | a b a *c b a c a c b a c a c b a
P | a c b *a
Vị trí 2: khớp cả mẫu, trượt 1
T | a b !a !c !b !a c a c b a c a c b a
P | _ _ !a !c !b !a
Vị trí 3: lệch ở chữ c, trượt 2
T | a b a c b a *c a c b a c a c b a
P | _ _ _ a c b *a
```

Tiếp tục như vậy, tìm thấy ở vị trí **2, 7, 12**, đếm từ 0.

**Nhảy xa nhất khi nào?** Ký tự lệch không có trong mẫu, $last=-1$, nhảy qua hẳn ký tự đó.

@mã 3.1

## Rabin–Karp

**Đổi mỗi đoạn thành một số,** so số trước, bằng nhau mới so chữ.

**Mã trượt:** sang vị trí mới thì bỏ chữ số đầu, thêm chữ số cuối.

```mang
Từ 31 sang 14 trong 31415926535
| *3 1 4 1 5 9 2 6 5 3 5
Bỏ 3, nhân 10, thêm 4
| ~3 !1 !4 1 5 9 2 6 5 3 5
```

$$(31-3\cdot10)\cdot10+4=14$$

**Ví dụ.** Tìm `26`, lấy dư cho 13. Mã của 26 là 0:

```mang
đoạn | 31 14 41 15 59 92 !26 *65 53 35
mã | 5 1 2 2 7 1 !0 *0 1 9
```

- `26` có mã 0, so chữ thấy giống: **khớp**.
- `65` cũng có mã 0 nhưng chữ khác: trùng mã ngẫu nhiên, **bỏ qua**.

@mã 3.2

> **Dễ nhầm:** trừ xong có thể ra số âm, phải cộng `Q` trước khi lấy dư.

## Chọn thuật toán nào

| Tình huống | Dùng |
|---|---|
| tìm một mẫu, cần chắc chắn nhanh | KMP |
| văn bản tự nhiên, nhiều loại ký tự | Boyer–Moore |
| nhiều mẫu cùng độ dài, so nhiều đoạn con | Rabin–Karp |

**Hai mẹo dùng bảng `pi`:**

- Xâu ghép từ một đoạn lặp lại: nếu $n$ chia hết cho $n-pi[n]$ và $pi[n]>0$ thì đoạn lặp dài $n-pi[n]$. `abcabcabc` có `pi[9] = 6`, đoạn lặp dài 3.
- Đoạn đầu trùng đoạn cuối dài nhất chính là `pi[n]`.

*Mẹo thứ nhất là phần bổ sung, không có trong bài giảng.*

## Lỗi in trong slide

- Slide 15: đếm từ 0 nhưng khởi tạo `last` bằng 0, đúng là **−1**.
- Slide 18: phép trừ có thể ra âm, và vòng cuối đọc quá cuối xâu.
- Slide 22, 23, 47: điều kiện viết `=`, trong C++ phải là `==`.

## Tra trong bài giảng

| Mục | Tuần 14, slide |
|---|---|
| Boyer–Moore | 5–15 |
| Rabin–Karp | 16–18 |
| KMP | 19–47 |
