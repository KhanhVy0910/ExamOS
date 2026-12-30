@thay
@nhớ Tổng đoạn: $S_j-S_{i-1}$, với $S_0=0$.
@nhớ Hai con trỏ ngược chiều cần dãy **đã sắp**, cùng chiều cần dãy **không âm**.
@nhớ Sparse Table chỉ dùng cho dãy **không đổi**, trả lời trong $O(1)$.
@nhớ Cây phân đoạn cho cả hỏi lẫn sửa trong $O(\log n)$, cần mảng `4 * N`.
# Chương 2: Cộng dồn, hai con trỏ, RMQ, cây phân đoạn

## Chọn công cụ

```mermaid
flowchart TD
  A{Hỏi nhiều lần trên đoạn i..j?} -->|có| B{Dãy có bị sửa?}
  A -->|không, tìm một đoạn hoặc một cặp| C[Hai con trỏ]
  B -->|có| D[Cây phân đoạn]
  B -->|không, hỏi tổng| E[Mảng cộng dồn]
  B -->|không, hỏi min hoặc max| F[Sparse Table]
```

## Mảng cộng dồn một chiều

**Ý tưởng:** tính sẵn tổng từ đầu tới từng vị trí. Tổng một đoạn bằng hiệu của hai tổng này.

```mang
chỉ số | 0 1 2 3 4 5
a | _ 3 1 *4 *1 *5
S | 0 3 !4 8 9 !14
```

$$\text{tổng}(i,j)=S_j-S_{i-1}$$

Tổng từ 3 đến 5: $S_5-S_2=14-4=10$, đúng bằng $4+1+5$.

> **Mẹo:** đánh chỉ số từ 1 và để $S_0=0$ thì không phải xét riêng $i=1$.

## Mảng cộng dồn hai chiều

$S_{i,j}$ là tổng hình chữ nhật từ góc trên trái tới ô $(i,j)$.

```mang
Dãy a, cần tổng vùng tô màu
| 1 2 3 4
| 5 *6 *7 *8
| 2 *1 *0 *3
Bảng S
| !1 3 6 ~10
| 6 14 24 36
| ~8 17 27 *42
```

**Lấy cả, bỏ phần trên, bỏ phần trái, cộng lại góc bị bỏ hai lần:**

$$42-10-8+1=25$$

Kiểm tra: $6+7+8+1+0+3=25$.

@mã 3.1

## Hai con trỏ ngược chiều

**Bài toán:** dãy tăng, đếm cặp có tổng bằng $Q$.

**Vì sao không cần thử mọi cặp?** Nếu số nhỏ nhất cộng số lớn nhất vẫn bé hơn $Q$ thì số nhỏ nhất đó ghép với ai cũng thiếu, bỏ luôn. Ngược lại thì bỏ số lớn nhất.

**Ví dụ.** Dãy 1 3 4 6 8 11, $Q=10$.

```mang
1 + 11 = 12, thừa: lùi phải
| *1 3 4 6 8 *11
1 + 8 = 9, thiếu: tiến trái
| *1 3 4 6 *8 ~11
3 + 8 = 11, thừa: lùi phải
| ~1 *3 4 6 *8 ~11
3 + 6 = 9, thiếu: tiến trái
| ~1 *3 4 *6 ~8 ~11
4 + 6 = 10, đúng
| ~1 ~3 !4 !6 ~8 ~11
```

Chỉ 5 bước thay vì 15 cặp.

## Hai con trỏ cùng chiều

**Bài toán:** dãy không âm, tìm đoạn liên tiếp dài nhất có tổng không quá $Q$.

**Ý tưởng:** cửa sổ trượt. Mở rộng bên phải, quá $Q$ thì co bên trái.

**Ví dụ.** Dãy 3 1 2 4 1 1 2, $Q=6$.

```mang
Phải tới ô 3: tổng 6, dài 3
| !3 !1 !2 4 1 1 2
Phải tới ô 4: tổng 10, quá. Bỏ 3 rồi bỏ 1, còn 6
| ~3 ~1 !2 !4 1 1 2
Phải tới ô 5: tổng 7, quá. Bỏ 2, còn 5
| ~3 ~1 ~2 !4 !1 1 2
Phải tới ô 6: tổng 6, dài 3
| ~3 ~1 ~2 !4 !1 !1 2
Phải tới ô 7: tổng 8, quá. Bỏ 4, còn 4
| ~3 ~1 ~2 ~4 !1 !1 !2
```

Đáp án **3**. Mỗi ô vào cửa sổ một lần và ra tối đa một lần, nên chỉ tốn $O(n)$.

@mã 3.2

> **Dễ nhầm:** dãy có số âm thì cách này **sai**, vì bỏ bớt phần tử có thể làm tổng tăng lên.

## Sparse Table: tìm nhỏ nhất trên dãy cố định

**Ý tưởng:** tính sẵn đáp án cho mọi đoạn dài 1, 2, 4, 8, … Đoạn bất kỳ được phủ kín bởi **hai** đoạn như vậy. Hai đoạn chồng lên nhau cũng không sao, vì lấy min hai lần không đổi kết quả.

**Ví dụ.** Tìm vị trí nhỏ nhất trong đoạn 1 đến 6. Đoạn dài 6, lấy lũy thừa lớn nhất không quá 6 là 4.

```mang
chỉ số | 0 1 2 3 4 5 6 7
a | 5 2 7 3 8 1 6 4
đoạn 1 | _ !2 !7 !3 !8 _ _ _
đoạn 2 | _ _ _ *3 *8 *1 *6 _
```

Đoạn 1 nhỏ nhất là 2, đoạn 2 nhỏ nhất là 1. Đáp án là vị trí **5**.

**Dựng bảng:** đoạn dài $2^j$ ghép từ hai nửa dài $2^{j-1}$.

$$M_{j,i}=\text{vị trí nhỏ hơn giữa }M_{j-1,i}\text{ và }M_{j-1,\,i+2^{j-1}}$$

@mã 3.3

## Cây phân đoạn

**Dùng khi** vừa hỏi vừa sửa. Mỗi nút giữ đáp án của một đoạn, nút cha ghép từ hai con.

```mermaid
flowchart TD
  A["1..8: 9"] --- B["1..4: 7"]
  A --- C["5..8: 9"]
  B --- D["1..2: 5"]
  B --- E["3..4: 7"]
  C --- F["5..6: 9"]
  C --- G["7..8: 8"]
  D --- D1["5"]
  D --- D2["3"]
  E --- E1["7"]
  E --- E2["6"]
  F --- F1["9"]
  F --- F2["2"]
  G --- G1["8"]
  G --- G2["4"]
  style D2 stroke-width:4px
  style E stroke-width:4px
  style F stroke-width:4px
```

**Hỏi lớn nhất từ 2 đến 6:** chỉ cần ba nút viền đậm: 3, 7 và 9. Đáp án **9**.

**Sửa một phần tử:** đi từ lá lên gốc, chỉ $\log n$ nút phải tính lại. Đổi số 9 thành 1 thì các nút `5..6`, `5..8`, `1..8` lần lượt thành 2, 8, 8.

**Ba trường hợp tại mỗi nút khi hỏi:**

| Đoạn của nút so với đoạn hỏi | Trả về |
|---|---|
| rời nhau | âm vô cùng |
| nằm trọn bên trong | giá trị của nút |
| giao một phần | hỏi hai con rồi lấy lớn hơn |

@mã 3.4

> **Dễ nhầm:** mảng cây cần `4 * N` ô, không phải `2 * N`. Trả 0 khi rời nhau thì sai nếu dãy toàn số âm.

**Đổi sang tính tổng:** thay `max` bằng cộng, và trả 0 khi rời nhau.

## Bảng tra nhanh

| Kỹ thuật | Chuẩn bị | Mỗi truy vấn | Sửa một phần tử |
|---|---|---|---|
| Cộng dồn | $O(n)$ | $O(1)$ | $O(n)$ |
| Hai con trỏ | | $O(n)$ cả bài | |
| Sparse Table | $O(n\log n)$ | $O(1)$ | không hỗ trợ |
| Cây phân đoạn | $O(n)$ | $O(\log n)$ | $O(\log n)$ |

## Lỗi in trong slide

- Tuần 2 slide 7: vòng lặp cột ghi tới `n`, đúng là tới `m`.
- Tuần 3 slide 9: vòng dựng Sparse Table bắt đầu từ `j = 0`, đúng là `j = 1`.
- Tuần 3 slide 8–9 so sánh bằng `<` nên khi bằng nhau sẽ lấy vị trí bên phải. Đề hỏi vị trí nhỏ nhất thì dùng `<=`.

## Tra trong bài giảng

| Mục | Slide |
|---|---|
| Cộng dồn | tuần 2, 5–9 |
| Hai con trỏ | tuần 2, 10–14 |
| RMQ | tuần 3, 5–10 |
| Cây phân đoạn | tuần 3, 11–20 |
