# Mục lục & Lộ trình ôn thi: Thuật toán ứng dụng (TTUD)

> **Mã môn**: `ttud` · **Ngày thi**: **08/01/2027 (Thứ 6)** · **Mức ưu tiên**: **CỰC CAO** *(chuỗi thi 4 ngày liên tiếp: Tiếng Nhật 5 → Kỹ thuật truyền thông → Mạng máy tính → Thuật toán ứng dụng)*  
> **Nguồn tài liệu gốc**: 14 bộ slide PDF tại `input-materials/thuat-toan-ung-dung/slide/` (**479 slide**, tuần 1–15; tuần 8–9 gộp chung)  
> **Thực hành code C++**: [../luyen-code/](../luyen-code/) · **Bản tóm tắt ngắn gọn**: [../lessons/00-tong-quan.md](../lessons/00-tong-quan.md) · **Kho hình minh họa SVG**: `../../web-data/diagrams/`

---

## 1. Sơ đồ lộ trình học toàn khóa (11 bài học, Ch.1 – Ch.8)

```mermaid
flowchart LR
    C1["Ch.1 STL C++"] --> C2["Ch.2 Prefix / 2P / RMQ / ST"]
    C2 --> C3["Ch.3 Quay lui & Nhánh cận"]
    C3 --> C4a["Ch.4a Tham lam"]
    C4a --> C4b["Ch.4b Chia để trị"]
    C4b --> C4c["Ch.4c Quy hoạch động"]
    C4c --> C5a["Ch.5a DFS / Cầu / Khớp / SCC / Cây"]
    C5a --> C5b["Ch.5b Max-Flow & Hungary"]
    C5b --> C6["Ch.6 Hình học"]
    C6 --> C7["Ch.7 Xử lý xâu"]
    C7 --> C8["Ch.8 NP-đầy đủ"]
```

### Danh sách 11 bài học chuẩn sách giáo khoa (`bai-hoc/`)

| Chương | Tuần | Chủ đề chính | Số slide | Bài học chi tiết (`bai-hoc/`) | Bản tóm tắt (`lessons/`) | Sơ đồ SVG đi kèm |
| --- | :---: | --- | ---: | --- | --- | --- |
| **Ch. 1** | W1 | Giới thiệu môn học & Thư viện STL C++ | 29 | [ch01-gioi-thieu-va-stl.md](ch01-gioi-thieu-va-stl.md) | [lessons/ch01](../lessons/ch01-gioi-thieu-va-stl.md) | — |
| **Ch. 2** | W2–W3 | Mảng cộng dồn 1D/2D, 2 con trỏ, RMQ (Sparse Table), Segment Tree | 36 | [ch02-ctdl-nang-cao.md](ch02-ctdl-nang-cao.md) | [lessons/ch02](../lessons/ch02-ctdl-nang-cao.md) | `svg-ttud-segment-tree.svg` |
| **Ch. 3** | W4–W5 | Quay lui, Nhánh & Cận (CBUS, 2D Bin Packing, CVRP) | 51 | [ch03-quay-lui-nhanh-can.md](ch03-quay-lui-nhanh-can.md) | [lessons/ch03](../lessons/ch03-quay-lui-nhanh-can.md) | — |
| **Ch. 4a** | W6 | Thuật toán Tham lam (*Greedy*: Interval, Kruskal, Prim, Dijkstra...) | 38 | [ch04a-tham-lam.md](ch04a-tham-lam.md) | [lessons/ch04a](../lessons/ch04a-tham-lam.md) | — |
| **Ch. 4b** | W7 | Chia để trị (*Divide & Conquer*) & Giảm để trị (Binary Search, Pow) | 42 | [ch04b-chia-de-tri.md](ch04b-chia-de-tri.md) | [lessons/ch04b](../lessons/ch04b-chia-de-tri.md) | — |
| **Ch. 4c** | W8–W9 | Quy hoạch động (DP), LIS, LCS, Knapsack, DP Bitmask (TSP) | 64 | [ch04c-quy-hoach-dong.md](ch04c-quy-hoach-dong.md) | [lessons/ch04c](../lessons/ch04c-quy-hoach-dong.md) | — |
| **Ch. 5a** | W10–W11 | DFS, 4 loại cạnh, Cầu, Khớp, SCC (Tarjan), Đường kính & Tổng đường đi trên cây | 64 | [ch05a-do-thi-dfs-cay.md](ch05a-do-thi-dfs-cay.md) | [lessons/ch05a](../lessons/ch05a-do-thi-dfs-cay.md) | `svg-ttud-dfs-edge-types.svg` |
| **Ch. 5b** | W12 | Luồng cực đại (Ford–Fulkerson, Edmonds–Karp), Min-Cut, Cặp ghép (Hungary) | 38 | [ch05b-luong-cuc-dai-cap-ghep.md](ch05b-luong-cuc-dai-cap-ghep.md) | [lessons/ch05b](../lessons/ch05b-luong-cuc-dai-cap-ghep.md) | `svg-ttud-maxflow-residual.svg` |
| **Ch. 6** | W13 | Hình học (Dot/Cross, Giao đoạn, Diện tích, Bao lồi Graham Scan, Point-in-Convex) | 33 | [ch06-hinh-hoc.md](ch06-hinh-hoc.md) | [lessons/ch06](../lessons/ch06-hinh-hoc.md) | `svg-ttud-convex-hull-ccw.svg`, `svg-ttud-point-in-convex.svg` |
| **Ch. 7** | W14 | Xử lý xâu (Boyer–Moore, Rabin–Karp, KMP & chứng minh $O(N+M)$) | 48 | [ch07-xu-ly-xau.md](ch07-xu-ly-xau.md) | [lessons/ch07](../lessons/ch07-xu-ly-xau.md) | — |
| **Ch. 8** | W15 | Lý thuyết NP-đầy đủ & NP-khó, Quy dẫn đa thức, `HAM-CYCLE ≺ TSP` | 36 | [ch08-np-day-du.md](ch08-np-day-du.md) | [lessons/ch08](../lessons/ch08-np-day-du.md) | `svg-ttud-p-np-npc.svg` |

> **Liên kết thư mục luyện code**: Truy cập [../luyen-code/](../luyen-code/) để thực hành các bài tập C++ mẫu, bộ test và template chuẩn thi đấu bám sát 11 chương trên.

---

## 2. Gợi ý thứ tự ôn tập theo mức độ ưu tiên thi

| Nhóm ưu tiên | Chương | Lý do & trọng tâm |
| :---: | --- | --- |
| **Ưu tiên 1 (Cốt lõi, ra thi rất cao)** | Ch.2, Ch.3, Ch.4c, Ch.5a | Chiếm tỷ trọng lớn ở cả bài tập code lẫn tự luận: Segment Tree/RMQ, Nhánh & Cận (CBUS/CVRP), DP + Bitmask TSP, Cầu/Khớp/Tarjan/Rerooting DP |
| **Ưu tiên 2 (Kỹ thuật kinh điển)** | Ch.4a, Ch.4b, Ch.5b, Ch.7 | Tham lam (Interval Scheduling, MST), Chia để trị & Binary Search đáp án, Edmonds–Karp / Hungary, KMP (chứng minh $O(N+M)$ & trace `pi[]`) |
| **Ưu tiên 3 (Công thức & Lý thuyết)** | Ch.1, Ch.6, Ch.8 | STL C++ (tra nhanh), Hình học (CCW, Graham Scan, Point-in-Convex), NP-đầy đủ (quy dẫn `HAM-CYCLE ≺ TSP` 4 bước chuẩn) |

---

## 3. Bảng tổng hợp độ phức tạp các thuật toán kinh điển

| Chương | Kỹ thuật / Thuật toán | Tiền xử lý / Dựng | Chạy chính / Mỗi truy vấn | Bộ nhớ | Lưu ý quan trọng khi thi |
| :---: | --- | :---: | :---: | :---: | --- |
| Ch.2 | Mảng cộng dồn 1D | $O(n)$ | $O(1)$ | $O(n)$ | Dùng `long long` tránh tràn số |
| Ch.2 | Mảng cộng dồn 2D | $O(nm)$ | $O(1)$ | $O(nm)$ | Cẩn thận công thức bù trừ ở biên $a-1, b-1$ |
| Ch.2 | Hai con trỏ (*Two Pointers*) | $O(n)$ (hoặc $O(n\log n)$) | $O(n)$ | $O(1)$ | Cửa sổ trượt tổng đoạn yêu cầu mảng không âm |
| Ch.2 | RMQ (*Sparse Table*) | $O(N \log N)$ | $O(1)$ | $O(N \log N)$ | Chỉ dùng cho mảng **tĩnh** (không cập nhật) |
| Ch.2 | Segment Tree | $O(N)$ | $O(\log N)$ | $O(4N)$ | Hỗ trợ cập nhật điểm + truy vấn đoạn |
| Ch.3 | Quay lui / Nhánh & Cận | — | Hàm mũ (giảm nhờ cận $g < f^*$) | $O(n)$ | Luôn hoàn tác (*undo*) trạng thái sau đệ quy |
| Ch.4a | Greedy (Interval Scheduling) | $O(n \log n)$ | $O(n)$ | $O(n)$ | Sắp tăng dần theo thời gian kết thúc $f_j$ |
| Ch.4b | Merge Sort / Max Subarray (D&C) | — | $O(n \log n)$ | $O(n)$ / $O(\log n)$ | Định lý Thợ $T(n) = 2T(n/2) + O(n)$ |
| Ch.4b | Binary Search (nguyên / thực) | $O(n)$ (nếu cần sort) | $O(\log n \cdot f)$ / $O(\log \frac{hi-lo}{\epsilon})$ | $O(1)$ | Hàm vị từ $P(x)$ phải **đơn điệu** |
| Ch.4b | Lũy thừa nhị phân (*Binary Exp.*) | — | $O(\log n)$ | $O(\log n)$ / $O(1)$ | Lấy `% MOD` sau mỗi phép nhân |
| Ch.4c | DP Max Subarray (Kadane) | — | $O(n)$ | $O(n)$ (nếu truy vết) | Khởi tạo `ans = a[1]` (xử lý mảng toàn âm) |
| Ch.4c | DP Đổi tiền (`MinCoin`) | — | $O(n \cdot X)$ | $O(n \cdot X)$ | Memoization kiểm tra `!= -1` |
| Ch.4c | DP LIS (cơ bản / cải tiến) | — | $O(n^2)$ / $O(n \log n)$ | $O(n)$ | Binary Search (`lower_bound`) hoặc Segment Tree |
| Ch.4c | DP LCS | — | $O(nm)$ | $O(nm)$ | Truy vết ngược $O(n + m)$ |
| Ch.4c | DP Bitmask TSP | — | $O(n^2 \cdot 2^n)$ | $O(n \cdot 2^n)$ | Chạy tốt với $n \le 20$ |
| Ch.5a | DFS (danh sách kề) | — | $O(\|V\| + \|E\|)$ | $O(\|V\| + \|E\|)$ | Đủ 4 loại cạnh trên đồ thị có hướng |
| Ch.5a | Cầu & Đỉnh khớp | — | $O(\|V\| + \|E\|)$ | $O(\|V\| + \|E\|)$ | Cầu: `Low[v] > Num[u]` · Khớp: `>=` (gốc: `child >= 2`) |
| Ch.5a | SCC — Tarjan | — | $O(\|V\| + \|E\|)$ | $O(\|V\| + \|E\|)$ | Bắt buộc có `inStack[]`; gốc khi `Num[u] == Low[u]` |
| Ch.5a | Tree Diameter (2 DFS) | — | $O(\|V\|)$ | $O(\|V\|)$ | Đặt `d[start] = 0`; chỉ dùng cạnh trọng số $\ge 0$ |
| Ch.5a | Rerooting DP (Sum Path on Tree) | — | $O(\|V\|)$ | $O(\|V\|)$ | Dùng `long long`: $f(v) = f(u) + (n - 2N(v))w$ |
| Ch.5b | Ford–Fulkerson (DFS) | — | $O(\|E\| \cdot f^*)$ (không đa thức) | $O(\|V\| + \|E\|)$ | Có thể không dừng với dung lượng vô tỷ (Zwick) |
| Ch.5b | Edmonds–Karp (BFS) | — | $O(\|V\| \cdot \|E\|^2)$ | $O(\|V\|^2)$ / $O(\|V\|+\|E\|)$ | BFS tìm đường tăng ít cạnh nhất |
| Ch.5b | Thuật toán Hungary | — | $O(n^3)$ (bản `minv`) | $O(n^2)$ | Cặp ghép cực đại có trọng số trên đồ thị 2 phía |
| Ch.6 | Dot / Cross / Giao đoạn / Diện tích | — | $O(1)$ / $O(n)$ | $O(1)$ / $O(n)$ | Dùng `long long`; giao đoạn thẳng hàng cần bounding box |
| Ch.6 | Graham Scan (Bao lồi) | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ | Pop khi `ccw <= 0`; đầu ra vector theo thứ tự CCW |
| Ch.6 | Point in Convex Polygon | Đã có bao lồi CCW | $O(\log n)$ mỗi truy vấn | $O(n)$ | Binary search rẻ quạt quanh `P[0]` |
| Ch.7 | Boyer–Moore (bad-char) | $O(M + \|\Sigma\|)$ | TB nhanh; xấu nhất $O(NM)$ | $O(\|\Sigma\|)$ | Khởi tạo `last[c] = -1` |
| Ch.7 | Rabin–Karp (rolling hash) | $O(M)$ | TB $O(N + M)$; xấu nhất $O(NM)$ | $O(1)$ | Phải đối sánh lại khi hash trùng; tránh modulo âm |
| Ch.7 | KMP | $O(M)$ | **Luôn $O(N + M)$** | $O(M)$ | Khi `q == M` gán `q = pi[q]` (không gán `0`) |
| Ch.8 | Quy dẫn `PO → PD` (Binary Search) | — | $O(\log(\beta_0 - \alpha_0) \cdot n^c)$ | — | Chỉ quy dẫn `L' ≺ L` (từ NPC đã biết sang bài mới) |

---

## 4. Danh sách TOÀN BỘ lỗi in ấn / giả mã trong slide gốc (W2 – W15)

Trong quá trình rà soát toàn bộ 479 slide gốc, tất cả lỗi sau đã được phát hiện và ghi chú tường minh ngay trong từng bài học (mã C++ trong `bai-hoc/` đều đã được sửa chuẩn):

| Tuần / Slide | Chủ đề | Lỗi trong slide gốc | Cách sửa đúng |
| --- | --- | --- | --- |
| **W2 s7** | Mảng cộng dồn 2D | Vòng lặp `for j = 1 to n` | Đúng phải là `for j = 1 to m` |
| **W3 s9** | Sparse Table (RMQ) | `for (j = 0; 2^j <= N; j++)` | Đúng phải bắt đầu từ `j = 1` (vì mức `j=0` đã khởi tạo) |
| **W4 s12** | CBUS (Quay lui) | `if k = n then updateBest()` | Đúng phải là `k = 2*n` (cả đón và trả `n` khách) |
| **W4 s20** | 2D Bin Packing | Dùng nhầm `h[k], w[k]` sau khi xoay $90^\circ$ | Đúng phải dùng `wk, hk` đã hoán đổi |
| **W6 s5** | Kruskal (MST) | Ghi sắp xếp cạnh *"giảm dần"* | Đúng phải là **tăng dần** theo trọng số |
| **W7 s18–19** | Max Subarray (D&C) | Không nhất quán tên hàm `MaxLeft`/`MaxRight` vs `MaxLeftMid`/`MaxRightMid` | Thống nhất tên hàm gọi đệ quy và hàm tính qua giữa |
| **W8–9 s17, s32, s39** | DP Memoization | Điều kiện kiểm tra nhớ bị ngược `== -1` | Đúng phải là `!= -1` (đã tính thì trả về ngay) |
| **W8–9 s44** | DP | Vòng `while` đặt nhầm bên trong vòng `for` | Tách ra ngoài theo đúng cấu trúc truy vết |
| **W8–9 s58, s61** | DP Bitmask TSP | Viết `j <= n` (s58, s61) và thiếu `return` (s61) | Đúng là `j < n` (chỉ số 0-based `0..n-1`) và bổ sung `return` |
| **W10 s6** | DFS bằng Stack | Đánh dấu `visited[u] = true` khi `pop` nhưng không skip đỉnh đã thăm | Thêm `if (visited[u]) continue;` ngay sau `pop` |
| **W10 s38, s42, s45, s49** | `Num` / `Low` / Cầu / Khớp / SCC | Đảo biến `u`/`v` khi cập nhật `Low`, nhánh cạnh ngược dùng nhầm `Low[v]` | Cập nhật cha từ con `Low[u] = min(Low[u], Low[v])`; cạnh ngược dùng **`Num[v]`** |
| **W10 s42** | Cầu (*Bridges*) | Đặt `if Low[v] > Num[u]` ngoài khối `if Num[u] == -1` | Đặt bên trong nhánh cạnh cây và đúng thứ tự `Low[v] > Num[u]` |
| **W10 s44–45** | Đỉnh khớp | s44 ghi `Low[v] > Num[u]` (thiếu `=`); s45 ghi `if u == pv and child > 1` | Không gốc: `Low[v] >= Num[u]` · Gốc: `p == -1 && child >= 2` |
| **W10 s49** | Tarjan SCC | Ghi `if u == p_v continue` (sai cho đồ thị có hướng!) và thiếu `inStack[]` | Bỏ `u == p_v`, chỉ cập nhật cạnh đã thăm khi `inStack[v] == true` |
| **W11 s6** | Tree Diameter | Quên gán `d[s] = 0` (và `d[x] = 0`) sau khi `fill` `-1` | Gán `d[start] = 0` trước khi gọi `DFS(start)` |
| **W11 s10–11** | Rerooting DP | Text ghi `d(u) = d(u) + N(v)*d(v)` | Công thức đúng (ở s12): `d(u) += d(v) + N(v)*w(u, v)` |
| **W12 s7** | Luồng (Flow) | Ghi `E+(e)` thay vì `E+(v)`; giá trị luồng ghi `E+(t)` thay vì `E-(t)` | Bảo toàn tại đỉnh `v`; giá trị luồng = tổng cung **vào** `t` (`E-(t)`) |
| **W12 s9–10** | Lát cắt `Cap(S,T)` | Định nghĩa ghi nhầm tổng `f(u, v)` | Đúng phải là tổng dung lượng **`c(u, v)`** |
| **W12 s17** | `Augment(f, P)` | Xử lý cạnh nghịch ghi `f(eR) <- f(e) - b` | Đúng phải giảm trên cung thuận gốc: `f(e) <- f(e) - b` |
| **W12 s23–24** | Đồ thị hai phía | Ghi `S ∪ T = ∅` (s23) và `X ∪ Y = ∅` (s24) | Đúng phải là giao rỗng: `S ∩ T = ∅` và `X ∩ Y = ∅` |
| **W12 s26** | Khởi tạo Hungary | Diễn đạt mơ hồ *"gán cho đỉnh"* | `l(x) = max_y w(x, y)` với `x ∈ X`, `l(y) = 0` với `y ∈ Y` |
| **W13 s11–12, s22, s24** | Hình học | Comment trong `cross_product` ghi *"tích vô hướng"* | Copy-paste typo — đúng là *"tích có hướng"* (đã sửa ở s30) |
| **W13 s16–17** | Giao đoạn / đường thẳng | Thiếu kiểm tra bounding box khi 4 điểm thẳng hàng; thiếu check mẫu `D != 0` | Thêm `onSegment()` và kiểm tra `D = a1*b2 - a2*b1 != 0` |
| **W13 s20** | Graham Scan | Ghi kết quả *"cùng chiều kim đồng hồ khi lấy từ stack"* | Thứ tự trong vector `C[0..m-1]` là **CCW** (chỉ CW khi pop LIFO) |
| **W13 s32** | `P.08.13.06` (CODE) | Ghi đè `res = checkInSideConvexHull(C, p)` trong vòng lặp `K` truy vấn | Tách riêng `bool isConvex = (C.size() == n);` và biến `ans` cục bộ |
| **W14 s15** | Boyer–Moore | Khởi tạo `last[c] = 0`; cú pháp `downto i >= 0` | Khởi tạo **`last[c] = -1`** (phân biệt ký tự ở index 0); `downto 0` |
| **W14 s18** | Rabin–Karp | `e = d^(M-1)` thiếu `% Q`; `(codeT - t) % Q` âm; truy cập `T[s+M]` vượt biên | Lấy `% Q` mỗi bước; `(codeT - t + Q) % Q`; chỉ cập nhật khi `s < N - M` |
| **W14 s22–23, s47** | KMP | Giả mã dùng `=` trong `if (q = M)`, `if (P[q+1] = T[i])` | Trong C++ bắt buộc đổi thành **`==`** |
| **W15 s11, s17** | P/NP & Binary Search | Ghi `∈` thay vì `⊆`; ghi `β_{k+1} - α_k` | Đúng là `⊆` và `β_{k+1} - α_{k+1} ≥ ε` |
| **W15 s32** | `HAM-CYCLE ≺ TSP` | Đặt `k = 0` nhưng đảo `c(u,v) = 1` nếu `∈ E`, `0` nếu `∉ E` | Đúng là **`0` nếu `(u,v) ∈ E`**, **`1` nếu `(u,v) ∉ E`** (với `k = 0`) |

---

## 5. Checklist nước rút trước giờ thi (08/01/2027)

- [ ] Tự viết lại không nhìn tài liệu: **Segment Tree** (update + get), **Sparse Table RMQ**, **DFS Cầu/Khớp/Tarjan**, **Rerooting DP**.
- [ ] Tự trace tay: 1 bài **DP Bitmask TSP**, 1 bài **Edmonds–Karp** (có cung nghịch + đọc Min-Cut), 1 ma trận **Hungary 3×3**, 1 bảng **`pi[]` KMP**, 1 bộ điểm **Graham Scan**.
- [ ] Thuộc lòng **4 bước chứng minh NPC** và quy dẫn **`HAM-CYCLE ≺ TSP (k=0)`** (kiểm tra kỹ không bị đảo `0`/`1` và không quy dẫn ngược chiều!).
- [ ] Quét nhanh các lỗi kinh điển khi code C++: `long long` (prefix sum, rerooting, cross product, max-flow), `inStack[]` trong Tarjan, `d[start] = 0` trong Tree Diameter, `last[c] = -1` trong Boyer–Moore, `q = pi[q]` trong KMP, `+ Q` trước `% Q` trong Rabin–Karp.
