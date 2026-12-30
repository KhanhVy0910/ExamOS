@thay
@nhớ Luồng trên mỗi cung không vượt sức chứa, vào bằng ra ở mọi đỉnh giữa.
@nhớ Luồng lớn nhất **bằng** lát cắt nhỏ nhất.
@nhớ Cung ngược cho phép **rút lại** luồng đã đẩy.
@nhớ Edmonds–Karp dùng BFS tìm đường ít cạnh nhất, tốn $O(VE^2)$.
@nhớ Hungary: bế tắc thì giảm nhãn bên trái, tăng nhãn bên phải một lượng $\Delta$.
# Chương 5b: Luồng cực đại và cặp ghép

## Luồng là gì

Hình dung mạng ống nước từ nguồn $s$ tới đích $t$. Mỗi ống có sức chứa. Hỏi mỗi giây đưa được nhiều nhất bao nhiêu nước?

```mermaid
flowchart LR
  s((s)) -->|10| u((u))
  s -->|10| v((v))
  u -->|2| v
  u -->|4| t((t))
  u -->|6| w((w))
  v -->|9| w
  w -->|10| t
```

**Hai luật:** không vượt sức chứa, và ở mỗi đỉnh giữa lượng vào bằng lượng ra.

## Tìm luồng: đẩy dần từng đường

1. Tìm một đường từ $s$ tới $t$ còn chỗ.
2. Đẩy thêm lượng bằng **chỗ hẹp nhất** trên đường.
3. Lặp lại tới khi không còn đường.

| Lần | Đường | Chỗ hẹp nhất | Tổng |
|---|---|---|---|
| 1 | s → u → t | min(10, 4) = 4 | 4 |
| 2 | s → u → w → t | min(6, 6, 10) = 6 | 10 |
| 3 | s → v → w → t | min(10, 9, 4) = 4 | **14** |

Kết quả, viết dạng đang chảy / sức chứa:

```mermaid
flowchart LR
  s((s)) -->|10/10| u((u))
  s -->|4/10| v((v))
  u -->|0/2| v
  u ==>|4/4| t((t))
  u -->|6/6| w((w))
  v -->|4/9| w
  w ==>|10/10| t
```

## Vì sao cần cung ngược

Mọi ống chứa 10. Lần đầu lỡ đẩy theo s → A → B → t:

```mermaid
flowchart LR
  s((s)) ==>|10/10| A((A))
  A ==>|10/10| B((B))
  B ==>|10/10| t((t))
  s -->|0/10| B
  A -->|0/10| t
```

Nhìn tưởng đã kẹt ở 10. Cung ngược B → A cho phép **rút lại** 10 đã đẩy qua A → B. Đi tiếp s → B → A → t, được:

```mermaid
flowchart LR
  s((s)) ==>|10/10| A((A))
  A -->|0/10| B((B))
  B ==>|10/10| t((t))
  s ==>|10/10| B
  A ==>|10/10| t
```

Tổng **20**. Vậy mỗi cung có hai số trong đồ thị phần dư:

| Hướng | Còn được bao nhiêu |
|---|---|
| xuôi | sức chứa trừ luồng |
| ngược | đúng bằng luồng |

## Lát cắt nhỏ nhất

**Lát cắt** chia các đỉnh thành hai nhóm, một nhóm chứa $s$, một nhóm chứa $t$. Giá trị là tổng sức chứa các cung đi từ nhóm $s$ **sang** nhóm $t$.

$$\text{luồng lớn nhất}=\text{lát cắt nhỏ nhất}$$

**Cách tìm:** chạy xong luồng, lấy mọi đỉnh còn đi tới được từ $s$ trên đồ thị phần dư.

Ở ví dụ đầu, từ $s$ còn tới được $v$, $w$, rồi $u$ nhờ cung ngược. Nhóm $t$ chỉ còn $t$. Các cung cắt là hai nét dày: $4+10=14$, đúng bằng luồng.

> **Dễ nhầm:** không cộng, cũng không trừ các cung đi ngược từ nhóm $t$ về nhóm $s$.

## Ford–Fulkerson và Edmonds–Karp

Cùng ý tưởng, khác cách tìm đường:

| | Tìm đường | Độ phức tạp |
|---|---|---|
| Ford–Fulkerson | đường nào cũng được | $O(E\cdot f^*)$ |
| Edmonds–Karp | BFS, ít cạnh nhất | $O(VE^2)$ |

Chọn đường tùy ý có thể rất chậm. Bốn cung ngoài chứa $10^9$, cung giữa chứa 1:

```mermaid
flowchart LR
  s((s)) -->|10^9| A((A))
  s -->|10^9| B((B))
  A ==>|1| B
  A -->|10^9| t((t))
  B -->|10^9| t
```

Cứ đi qua cung giữa thì mỗi lần chỉ thêm được 1. BFS thì xong sau hai lần.

@mã 3.1

## Cặp ghép không trọng số

**Đề:** ghép người với việc, mỗi người một việc, nhiều cặp nhất.

**Đường mở:** người mới muốn việc đã có chủ thì thử chuyển chủ cũ sang việc khác.

```mermaid
flowchart LR
  A1[An] ===|đang ghép| V1[việc 1]
  A1 --- V2[việc 2]
  B1[Bình] --- V1
```

Sau khi chuyển:

```mermaid
flowchart LR
  A2[An] --- W1[việc 1]
  A2 ===|ghép| W2[việc 2]
  B2[Bình] ===|ghép| W1
```

Bình chỉ làm được việc 1. Chuyển An sang việc 2, thế là ghép được cả hai.

@mã 3.3

**Giải bằng luồng:** nối $s$ tới mọi người, người tới việc, việc tới $t$, mọi cung chứa 1. Luồng lớn nhất chính là số cặp.

## Cặp ghép có trọng số: thuật toán Hungary

**Đề:** ghép đủ $n$ cặp, tổng điểm **lớn nhất**.

**Ý tưởng:** gán nhãn cho mỗi người và mỗi việc sao cho tổng hai nhãn luôn **từ điểm trở lên**. Chỉ ghép ở các ô mà tổng hai nhãn **bằng đúng** điểm.

**Ví dụ.** Nhãn hàng ban đầu là số lớn nhất của hàng, nhãn cột bằng 0. Ô tô màu là ô bằng đúng:

```mang
| _ y1:0 y2:0 y3:0
| x1:4 !4 1 3
| x2:5 2 0 !5
| x3:3 !3 2 2
```

1. Ghép x1–y1 và x2–y3. Còn x3 chỉ có ô y1 nhưng đã bị x1 giữ, x1 không có ô nào khác: **bế tắc**.
2. Các hàng đã xét là x1, x3, cột đã xét là y1. Tính độ hụt nhỏ nhất ở các cột chưa xét:

| | y2 | y3 |
|---|---|---|
| x1 | 4 + 0 − 1 = 3 | 4 + 0 − 3 = **1** |
| x3 | 3 + 0 − 2 = **1** | 3 + 0 − 2 = **1** |

3. $\Delta=1$. Giảm nhãn x1, x3 đi 1, tăng nhãn y1 thêm 1:

```mang
| _ y1:1 y2:0 y3:0
| x1:3 *4 1 !3
| x2:5 2 0 *5
| x3:2 !3 *2 !2
```

4. Có ô mới x3–y2, ghép được ngay. Ba cặp là các ô vàng: $4+5+2=$ **11**.

**Kiểm tra tối ưu:** tổng mọi nhãn $3+5+2+1=11$, đúng bằng tổng điểm nên không thể hơn.

> **Mẹo:** đề hỏi tổng **nhỏ nhất** thì đổi dấu mọi số rồi làm như trên.

@mã 3.2

## Dạng bài và cách nhận ra

| Dấu hiệu | Dùng |
|---|---|
| đưa nhiều nhất từ A tới B, đường có giới hạn | luồng cực đại |
| cắt ít đường nhất để A không tới được B | lát cắt nhỏ nhất |
| ghép cặp nhiều nhất | Kuhn hoặc luồng |
| ghép đủ cặp, tổng điểm tốt nhất | Hungary |

## Lỗi in trong slide

- Slide 7: giá trị luồng ở $t$ phải tính cung **vào** $t$.
- Slide 9–10: công thức lát cắt ghi tổng luồng $f$, đúng là tổng sức chứa $c$. Con số trong ví dụ vẫn đúng.
- Slide 17: đi qua cung ngược thì giảm luồng trên **cung gốc**.
- Slide 23–24: hai tập đỉnh rời nhau là **giao** bằng rỗng, không phải hợp.

## Tra trong bài giảng

| Mục | Tuần 12, slide |
|---|---|
| Luồng, lát cắt | 5–13 |
| Ford–Fulkerson, Edmonds–Karp | 14–21 |
| Cặp ghép, Hungary | 22–36 |
