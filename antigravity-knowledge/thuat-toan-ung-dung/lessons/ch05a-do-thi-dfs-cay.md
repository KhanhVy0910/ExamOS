# Chương 5a: Đồ thị — DFS, Cầu, Khớp, SCC & Thuật toán trên cây

- **ID bài học**: `les-ttud-ch05a-dfs`
- **Nguồn**:
  - `input-materials/thuat-toan-ung-dung/slide/week10-chap5-graph-algorithms_DFS.pdf` (50 slide)
  - `input-materials/thuat-toan-ung-dung/slide/week11-chap5-graph-algorithms_sum_path_on_tree.pdf` (14 slide)
- **Tài nguyên slide đính kèm**: `img-ttud-w10-dfs-s35.png`, `s37.png`, `s40.png`, `s41.png`, `s44.png`, `s48.png`
- **Phương pháp trích xuất**: `mixed` (text + visual read sơ đồ cây DFS)

---

## 1. Tìm kiếm theo chiều sâu — DFS (W10 s5–s35)

- **Nguyên lý**: Duyệt LIFO (đệ quy hoặc ngăn xếp `stack`). Trả lời được: tồn tại đường đi từ $u$ đến $v$? tập đỉnh đi tới được từ $u$?
- **Độ phức tạp**: **$O(|V| + |E|)$** (với danh sách kề `Adj`).
- **4 loại cạnh trên cây DFS (s35)**:

![4 loại cạnh trên cây DFS](../assets/img-ttud-w10-dfs-s35.png)

| Loại cạnh | Định nghĩa | Ghi chú |
| --- | --- | --- |
| Cạnh cây (*Tree Edge*) | Thăm đỉnh mới chưa thăm | Tạo thành cây khung DFS |
| Cạnh ngược (*Back Edge*) | Từ con cháu về tổ tiên | Tồn tại $\iff$ đồ thị có chu trình |
| Cạnh xuôi (*Forward Edge*) | Từ tổ tiên xuống con cháu (không trực tiếp) | Chỉ có ở đồ thị có hướng |
| Cạnh vòng (*Cross Edge*) | Nối 2 đỉnh không có quan hệ tổ tiên–con cháu | Chỉ có ở đồ thị có hướng |

---

## 2. Cấu trúc `Num` và `Low` (W10 s36–s38)

- `Num[u]`: thứ tự thăm đỉnh `u` khi DFS lần đầu.
- `Low[u]`: giá trị nhỏ nhất trong:
  1. `Num[u]`
  2. `Low[v]` với mọi `v` là **con** của `u` trên cây DFS (cạnh cây)
  3. `Num[w]` với mọi `(u, w)` là **cạnh ngược** (không đi ngược về cha trực tiếp `p_u` trên đồ thị vô hướng).

> [!WARNING]
> **Lỗi đảo biến trong mã giả slide gốc (W10 s38, s42, s45, s49)**: Các slide đều trộn `u` và `v` (ghi `Low[u] = min(Low[u], Low[v])` thay vì cập nhật cho đỉnh cha đang xét `v` từ đỉnh con `u`, và dùng `Low[w]` thay vì `Num[w]` cho cạnh ngược). Dưới đây là bản **chuẩn hóa đúng** *(đánh dấu rõ để ôn thi)*.

```cpp
// Bản chuẩn hóa (corrected from W10 s38) — đồ thị vô hướng
void dfs(int u, int p) {
    Num[u] = Low[u] = ++cur_num;
    for (int v : Adj[u]) {
        if (v == p) continue;
        if (Num[v] == -1) {
            dfs(v, u);
            Low[u] = min(Low[u], Low[v]);
            // Cầu: if (Low[v] > Num[u]) bridge.push_back({u, v});
            // Khớp (u không phải gốc): if (p != -1 && Low[v] >= Num[u]) joint[u] = true;
        } else {
            Low[u] = min(Low[u], Num[v]); // cạnh ngược!
        }
    }
}
```

---

## 3. Tìm cạnh cầu (Bridges) & đỉnh khớp (Articulation Points) — W10 s40–s45

- **Cạnh cầu (s40–s42)**: Cạnh đồ thị vô hướng mà xóa đi làm tăng số TPLT.
  - **Điều kiện**: Cạnh cây $(u, v)$ ($v$ là con của $u$) là cầu $\iff$ **`Low[v] > Num[u]`** *(chặt!)*.
  - *Lưu ý đa cạnh*: Nếu có nhiều cạnh song song giữa $(u, p)$, chỉ bỏ qua đúng cạnh cha (theo ID cạnh), không bỏ qua theo đỉnh `p`.
- **Đỉnh khớp (s44–s45)**: Đỉnh đồ thị vô hướng mà xóa đi cùng các cạnh liên thuộc làm tăng số TPLT.
  - **Điều kiện đúng**:
    - Nếu $u$ **không là gốc** DFS: có ít nhất 1 con $v$ sao cho **`Low[v] >= Num[u]`** *(lưu ý slide s44 ghi nhầm `>`, slide s45 ghi đúng `>=`!)*.
    - Nếu $u$ **là gốc** DFS: có ít nhất **2 con trực tiếp** trên cây DFS (`child >= 2`).
- **Độ phức tạp**: **$O(|V| + |E|)$**.

---

## 4. Thành phần liên thông mạnh (SCC) — Thuật toán Tarjan (W10 s47–s49)

- **Định nghĩa**: Tập con tối đa các đỉnh sao cho giữa 2 đỉnh bất kỳ $u, v$ đều có đường đi $u \to v$ và $v \to u$ (trên đồ thị có hướng).
- **Ý tưởng Tarjan**: Dùng `stack S` lưu các đỉnh đang xét trên nhánh DFS (`inStack[v]` để phân biệt cạnh ngược thực sự với cạnh vòng sang SCC đã đóng). Khi duyệt xong đỉnh `u`, nếu **`Num[u] == Low[u]`** thì `u` là gốc của 1 SCC → pop liên tục từ `S` cho tới khi gặp `u`.
- **Lỗi trong slide gốc (W10 s49)**: Ghi `if u == p_v continue` (không đúng cho đồ thị có hướng!) và không kiểm tra `inStack` — cần dùng mảng `inStack[]` để bỏ qua đỉnh đã thuộc SCC khác!
- **Độ phức tạp**: **$O(|V| + |E|)$**.

---

## 5. Đường đi dài nhất trên cây — Tree Diameter (W11 s5–s7)

- **Bài toán**: Tìm đường đi đơn có tổng trọng số lớn nhất trên cây $T=(V,E)$ (giả thiết trọng số không âm).
- **Thuật toán 2 lần DFS**:
  1. Chọn đỉnh `s` bất kỳ, chạy `DFS(s)` tìm đỉnh `x` xa `s` nhất.
  2. Chạy `DFS(x)` tìm đỉnh `y` xa `x` nhất.
  3. Đường đi duy nhất `x -> y` là đường kính (đường đi dài nhất) trên cây!
- **Độ phức tạp**: **$O(|V| + |E|) = O(|V|)$**.
- **Pitfall**: Khởi tạo `d[s] = 0` (trong slide s6 chỉ đặt `d[v] = -1` cho mọi đỉnh, cần gán `d[s] = 0` trước khi gọi `DFS(s)`!). Không áp dụng trực tiếp nếu cây có cạnh trọng số âm.

---

## 6. Tổng đường đi trên cây — Rerooting DP (W11 s8–s13)

- **Bài toán**: Với mọi đỉnh $u \in V$, tính $f(u) = \sum_{v \in V} c(v, u)$.
- **Khai báo (chọn đỉnh 1 làm gốc)**:
  - $N(u)$: số đỉnh trong cây con gốc $u$ (gồm cả $u$).
  - $d(u)$: tổng khoảng cách từ các đỉnh trong cây con gốc $u$ đến $u$.
- **Pha 1 (`DFS1`, dưới lên)**: Với mỗi con $v$ của $u$:
  $$d(u) \mathrel{+}= d(v) + N(v) \cdot w(u, v), \qquad N(u) \mathrel{+}= N(v)$$
  *(Lưu ý slide s10–s11 viết nhầm `N(v)*d(v)`, slide s12 viết đúng `d(v) + N(v)*w(u,v)`!)*
- **Pha 2 (`DFS2`, trên xuống — Rerooting)**: Gốc `f(1) = d(1)`. Với mỗi con $v$ của $u$:
  $$F = f(u) - \big(d(v) + N(v) \cdot w(u, v)\big)$$
  $$f(v) = F + d(v) + (n - N(v)) \cdot w(u, v)$$
  *(Tương đương: $f(v) = f(u) + (n - 2N(v)) \cdot w(u, v)$!)*
- **Độ phức tạp**: **$O(|V| + |E|) = O(|V|)$** (dùng `long long` vì $f(u)$ có thể đạt $O(n^2 \cdot w)$!).
