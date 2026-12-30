@thay
@nhớ `Num[u]` là thứ tự thăm, `Low[u]` là số nhỏ nhất với tới được từ nhánh của $u$ bằng tối đa một cạnh ngược.
@nhớ Cầu: `Low[v] > Num[u]`. Đỉnh khớp: `Low[v] >= Num[u]`, riêng gốc cần **từ hai con**.
@nhớ Thành phần liên thông mạnh: đóng khi `Low[u] == Num[u]`, chỉ xét đỉnh **còn trong ngăn xếp**.
@nhớ Đường dài nhất trên cây: chạy DFS hai lần.
@nhớ Tổng khoảng cách: chuyển gốc sang con thì cộng $(n-2N_v)\cdot w$.
# Chương 5a: DFS, cầu, khớp và cây

## DFS: đi sâu hết mức rồi quay lại

```mermaid
flowchart TD
  A((1)) --> B((2))
  A --> E((5))
  B --> C((3))
  B --> D((4))
```

Số trong nút là thứ tự thăm. Đi hết nhánh trái rồi mới sang nhánh phải.

**Bốn loại cạnh** trong đồ thị có hướng:

![Bốn loại cạnh khi duyệt DFS](/kb-assets/ttud/svg-ttud-dfs-edge-types.svg)

| Cạnh | Đi tới | Ý nghĩa |
|---|---|---|
| cây | đỉnh chưa thăm | tạo nên cây DFS |
| ngược | tổ tiên đang mở | **có chu trình** |
| xuôi | con cháu đã xong | |
| vòng | nhánh khác đã xong | |

Đồ thị vô hướng chỉ có cạnh cây và cạnh ngược.

## Num và Low

- `Num[u]`: $u$ được thăm thứ mấy.
- `Low[u]`: từ nhánh của $u$, dùng **tối đa một** cạnh ngược, lên cao nhất tới đỉnh có số mấy.

Cách nghĩ: `Low` cho biết nhánh này có **đường vòng** quay lên trên hay không.

$$Low_u=\min\big(Num_u,\ Low_v\text{ của các con},\ Num_w\text{ của cạnh ngược}\big)$$

## Cầu và đỉnh khớp

- **Cầu:** bỏ cạnh này thì đồ thị rời ra.
- **Đỉnh khớp:** bỏ đỉnh này thì đồ thị rời ra.

**Ví dụ.** Nét dày là cầu:

```mermaid
flowchart LR
  A((1)) --- B((2))
  A --- C((3))
  B --- C
  B === D((4))
  D --- E((5))
  D --- F((6))
  E --- F
  D === G((7))
```

Bắt đầu từ 1, thăm theo thứ tự 1 2 3 4 5 6 7:

```mang
đỉnh | 1 2 3 4 5 6 7
Num | 1 2 3 4 5 6 7
Low | 1 1 1 4 4 4 7
```

- Đỉnh 3 có cạnh ngược về 1 nên `Low = 1`. Đỉnh 2 nhận số 1 từ con.
- Đỉnh 6 có cạnh ngược về 4 nên `Low = 4`.
- Đỉnh 7 không có đường vòng nào.

**So sánh từng cạnh cây:**

| Cạnh $u$ → $v$ | $Low_v$ | $Num_u$ | Cầu? | $u$ là khớp? |
|---|---|---|---|---|
| 1 → 2 | 1 | 1 | không | gốc, chỉ có 1 con nên không |
| 2 → 3 | 1 | 2 | không | không |
| 2 → 4 | 4 | 2 | **cầu** | **khớp** |
| 4 → 5 | 4 | 4 | không | **khớp** |
| 5 → 6 | 4 | 5 | không | không |
| 4 → 7 | 7 | 4 | **cầu** | **khớp** |

Kết quả: cầu 2–4 và 4–7, khớp 2 và 4.

**Vì sao một bên `>`, một bên `>=`?** Nhánh 5–6 quay về được đúng đỉnh 4. Bỏ cạnh 4–5 thì vẫn còn đường 4–6, nên không phải cầu. Nhưng bỏ hẳn **đỉnh** 4 thì đường vòng đó cũng mất.

@mã 3.1

> **Dễ nhầm:** gốc của DFS phải xét riêng. Gốc là khớp khi có **từ hai con** trong cây DFS.

## Thành phần liên thông mạnh

Nhóm đỉnh lớn nhất mà từ đỉnh nào cũng đi tới được mọi đỉnh kia, theo chiều mũi tên.

```mermaid
flowchart LR
  subgraph S1[Nhóm 1]
    A((1)) --> B((2))
    B --> C((3))
    C --> A
  end
  subgraph S2[Nhóm 2]
    D((4)) --> E((5))
    E --> D
  end
  B --> D
  C --> D
```

**Thuật toán Tarjan:** thăm tới đâu đẩy vào ngăn xếp tới đó. Khi `Low[u] == Num[u]`, lấy ra tới $u$ là được một nhóm.

```mang
Thăm 1, 2, 3. Cạnh 3 → 1 làm Low của 3 bằng 1
ngăn xếp | 1 2 *3
Thăm tiếp 4, 5. Cạnh 5 → 4 làm Low của 5 bằng 4
ngăn xếp | 1 2 3 4 *5
Đỉnh 4 có Low = Num = 4: lấy ra 5 và 4
ngăn xếp | 1 2 3 !4 !5
Về 2, cạnh 2 → 4: đỉnh 4 đã ra khỏi ngăn xếp, bỏ qua
ngăn xếp | 1 2 3
Đỉnh 1 có Low = Num = 1: lấy ra 3, 2, 1
ngăn xếp | !1 !2 !3
```

@mã 3.2

> **Dễ nhầm:** phải kiểm tra đỉnh còn trong ngăn xếp. Với cạnh 1 → 2, 1 → 3, 3 → 2, thiếu kiểm tra này thì 3 bị gộp nhầm với 1.

## Đường dài nhất trên cây

**Cách làm:** từ đỉnh bất kỳ tìm đỉnh xa nhất $x$. Từ $x$ tìm đỉnh xa nhất $y$. Đường $x$ tới $y$ là dài nhất, khi trọng số không âm.

```mermaid
flowchart LR
  C((3)) ---|2| A((1))
  A ---|3| B((2))
  B ---|4| D((4))
```

| Lần | Từ | Khoảng cách tới 1, 2, 3, 4 | Xa nhất |
|---|---|---|---|
| 1 | 1 | 0, 3, 2, 7 | đỉnh 4 |
| 2 | 4 | 7, 4, 9, 0 | đỉnh 3 |

Đường dài nhất từ 4 tới 3, dài **9**.

@mã 3.3

## Tổng khoảng cách tới mọi đỉnh

**Đề:** với mỗi đỉnh, tính tổng đường đi từ mọi đỉnh khác tới nó. Làm từng đỉnh thì $O(n^2)$.

**Ý tưởng:** biết kết quả ở $u$, chuyển sang con $v$ qua cạnh dài $w$. $N_v$ đỉnh trong nhánh $v$ **gần thêm** $w$, các đỉnh còn lại **xa thêm** $w$:

$$f_v=f_u+(n-2N_v)\cdot w$$

**Ví dụ** trên cây ở trên, gốc là 1:

| Đỉnh | $N$ | Tính | $f$ |
|---|---|---|---|
| 1 | 4 | cộng trực tiếp 3 + 2 + 7 | **12** |
| 2 | 2 | $12+(4-4)\cdot3$ | **12** |
| 3 | 1 | $12+(4-2)\cdot2$ | **16** |
| 4 | 1 | $12+(4-2)\cdot4$ | **20** |

Kiểm tra đỉnh 3: tới 1, 2, 4 lần lượt 2, 5, 9, tổng 16.

@mã 3.4

## Các thuật toán đồ thị cơ bản

| Cần | Dùng | Độ phức tạp |
|---|---|---|
| đường ngắn nhất, cạnh không trọng số | BFS | $O(V+E)$ |
| đường ngắn nhất, trọng số không âm | Dijkstra | $O(E\log V)$ |
| nối mọi đỉnh rẻ nhất | Kruskal với DSU | $O(E\log E)$ |

@mã 3.5

## Dạng bài và cách nhận ra

| Dấu hiệu | Dùng |
|---|---|
| "hỏng một con đường thì mất liên lạc" | cầu |
| "hỏng một trạm thì mất liên lạc" | đỉnh khớp |
| "đi được cả hai chiều", đường một chiều | liên thông mạnh |
| hai điểm xa nhau nhất trên cây | DFS hai lần |
| chọn điểm có tổng đường đi nhỏ nhất trên cây | tổng khoảng cách |

## Lỗi in trong slide

- Tuần 10 slide 38, 42, 45, 49: viết lẫn $u$ và $v$ khi cập nhật `Low`.
- Tuần 10 slide 44: điều kiện khớp ghi `>`, đúng là `>=`.
- Tuần 10 slide 45: gốc chỉ có một con vẫn bị coi là khớp.
- Tuần 10 slide 49: thiếu kiểm tra còn trong ngăn xếp, và bỏ qua cạnh về cha là sai với đồ thị có hướng.
- Tuần 11 slide 6: chưa gán khoảng cách của đỉnh xuất phát bằng 0.
- Tuần 11 slide 10–11: công thức cộng thiếu, slide 12 mới đúng.

## Tra trong bài giảng

| Mục | Slide |
|---|---|
| DFS, loại cạnh | tuần 10, 5–36 |
| Num, Low, cầu, khớp | tuần 10, 37–45 |
| Liên thông mạnh | tuần 10, 46–49 |
| Hai bài trên cây | tuần 11, 5–13 |
