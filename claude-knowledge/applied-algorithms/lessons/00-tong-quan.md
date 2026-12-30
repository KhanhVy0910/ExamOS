# Tổng quan môn học: Thuật toán ứng dụng

- **Mã môn trong KB**: `ttud`
- **Ngày thi (theo lịch thi)**: **08/01/2027** (T6) — ưu tiên **Cực cao** (chuỗi thi 4 ngày liên tiếp: Nhật 5 → Truyền thông → Mạng → Thuật toán).
- **Nguồn tài liệu**: 14 bộ slide PDF tại `input-materials/thuat-toan-ung-dung/slide/` (**479 slide**, tuần 1–15; tuần 8–9 gộp chung).

## 1. Hệ thống chương & lộ trình học

| Chương | Tuần | Chủ đề | Số slide | Bài học |
| --- | --- | --- | ---: | --- |
| Ch. 1 | W1 | Giới thiệu & Thư viện STL C++ | 29 | [ch01-gioi-thieu-va-stl.md](ch01-gioi-thieu-va-stl.md) |
| Ch. 2 | W2–W3 | Mảng cộng dồn, 2 con trỏ, RMQ (Sparse Table), Segment Tree | 36 | [ch02-ctdl-nang-cao.md](ch02-ctdl-nang-cao.md) |
| Ch. 3 | W4–W5 | Quay lui, Nhánh & Cận (CBUS, 2D Bin Packing, CVRP) | 51 | [ch03-quay-lui-nhanh-can.md](ch03-quay-lui-nhanh-can.md) |
| Ch. 4a | W6 | Thuật toán Tham lam (Greedy) | 38 | [ch04a-tham-lam.md](ch04a-tham-lam.md) |
| Ch. 4b | W7 | Chia để trị (Divide & Conquer) & Giảm để trị | 42 | [ch04b-chia-de-tri.md](ch04b-chia-de-tri.md) |
| Ch. 4c | W8–W9 | Quy hoạch động (DP) & DP Bitmask (TSP) | 64 | [ch04c-quy-hoach-dong.md](ch04c-quy-hoach-dong.md) |
| Ch. 5a | W10–W11 | DFS, Cầu, Đỉnh khớp, SCC (Tarjan), Đường đi dài nhất & Tổng đường đi trên cây | 64 | [ch05a-do-thi-dfs-cay.md](ch05a-do-thi-dfs-cay.md) |
| Ch. 5b | W12 | Luồng cực đại (Ford–Fulkerson, Edmonds–Karp) & Cặp ghép (Hungarian) | 38 | [ch05b-luong-cuc-dai-cap-ghep.md](ch05b-luong-cuc-dai-cap-ghep.md) |
| Ch. 6 | W13 | Thuật toán Hình học (Dot/Cross, Bao lồi Graham Scan, Point-in-Convex) | 33 | [ch06-hinh-hoc.md](ch06-hinh-hoc.md) |
| Ch. 7 | W14 | Thuật toán Xử lý xâu (Boyer–Moore, Rabin–Karp, KMP) | 48 | [ch07-xu-ly-xau.md](ch07-xu-ly-xau.md) |
| Ch. 8 | W15 | Lý thuyết NP-đầy đủ & NP-khó | 36 | [ch08-np-day-du.md](ch08-np-day-du.md) |

## 2. Bảng tra cứu nhanh độ phức tạp (Cheat Sheet ôn thi)

| Kỹ thuật / Thuật toán | Tiền xử lý / Xây dựng | Mỗi truy vấn / Chạy chính | Bộ nhớ | Ghi chú / Lưu ý thi |
| --- | --- | --- | --- | --- |
| Mảng cộng dồn 1D | $O(n)$ | $O(1)$ | $O(n)$ | Dùng `long long` tránh tràn số |
| Mảng cộng dồn 2D | $O(nm)$ | $O(1)$ | $O(nm)$ | Cẩn thận biên $a-1, b-1$ |
| 2 con trỏ | $O(n)$ (hoặc $O(n\log n)$ nếu sort) | $O(n)$ | $O(1)$ | Cửa sổ trượt yêu cầu mảng không âm |
| RMQ (Sparse Table) | $O(N \log N)$ | $O(1)$ | $O(N \log N)$ | Chỉ dùng cho mảng tĩnh (không update) |
| Segment Tree | $O(N)$ | $O(\log N)$ (get/update) | $O(4N)$ | Hỗ trợ cập nhật điểm + truy vấn đoạn |
| Quay lui / Nhánh & Cận | — | Hàm mũ (giảm nhờ cận $g < f^*$) | $O(n)$ | Nhớ hoàn tác (undo) trạng thái sau đệ quy |
| Greedy (Interval Scheduling) | $O(n \log n)$ | $O(n)$ | $O(n)$ | Sort tăng dần theo thời gian kết thúc $f_j$ |
| Merge Sort / Max Subarray (D&C) | — | $O(n \log n)$ | $O(n)$ / $O(\log n)$ | Định lý Thợ $T(n)=2T(n/2)+n$ |
| Binary Search (int / real) | $O(n)$ (sorted) | $O(\log n \cdot f)$ / $O(\log \frac{hi-lo}{\epsilon})$ | $O(1)$ | Hàm vị từ $P$ phải đơn điệu |
| Binary Exponentiation | — | $O(\log n \cdot f)$ | $O(\log n)$ | Xử lý $n$ lẻ: $(x^{(n-1)/2})^2 \cdot x$ |
| DP Max Subarray (Kadane) | — | $O(n)$ | $O(n)$ (truy vết) | Khởi tạo `ans = a[1]` nếu mảng toàn âm |
| DP Đổi tiền (`MinCoin`) | — | $O(n \cdot X)$ | $O(n \cdot X)$ | Kiểm tra `mem[i][x] != -1` |
| DP LIS (cơ bản / cải tiến) | — | $O(n^2)$ / $O(n \log n)$ | $O(n)$ | Dùng Segment Tree hoặc Binary Search |
| DP LCS | — | $O(nm)$ | $O(nm)$ | Truy vết $O(n + m)$ |
| DP Bitmask TSP | — | $O(n^2 \cdot 2^n)$ | $O(n \cdot 2^n)$ | Chạy tốt với $n \le 20$ |
| DFS / Cầu / Khớp / Tarjan SCC | — | $O(|V| + |E|)$ | $O(|V| + |E|)$ | Phân biệt `Low[v] > Num[u]` (cầu) và `>=` (khớp) |
| Đường đi dài nhất / Tổng đường đi trên cây | — | $O(|V| + |E|)$ | $O(|V|)$ | Đường kính: 2 lần DFS; tổng đường đi: DFS1 + DFS2 |
| Ford–Fulkerson | — | $O(|E| \cdot f^*)$ (không đa thức!) | $O(|V| + |E|)$ | Có thể không dừng với trọng số vô tỷ (Zwick) |
| Edmonds–Karp | — | $O(|V| \cdot |E|^2)$ | $O(|V| + |E|)$ | BFS tìm đường tăng ít cạnh nhất |
| Graham Scan (Bao lồi) | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ | Dùng `long long` cho tích có hướng |
| Point in Convex Polygon | $O(n)$ (đã CCW) | $O(\log n)$ | $O(n)$ | Binary search góc quanh $P[0]$ |
| KMP | $O(M)$ | $O(N + M)$ | $O(M)$ | Hàm tiền tố $\pi[q]$ |
| Boyer–Moore (bad-char) | $O(M + |\Sigma|)$ | TB nhanh, xấu nhất $O(NM)$ | $O(|\Sigma|)$ | Khởi tạo `last[c] = -1` |
| Rabin–Karp | $O(M)$ | TB $O(N + M)$, xấu nhất $O(NM)$ | $O(1)$ | Phải so khớp lại khi hash trùng |

## 3. Các lỗi in ấn/giả mã trong slide gốc đã phát hiện

Trong quá trình đọc toàn bộ 479 slide, các lỗi nhỏ sau trong mã giả của slide gốc đã được **phát hiện và ghi chú rõ** ngay trong từng bài học (không sửa ngầm, vẫn giữ nguyên nội dung gốc để đối chiếu):
- **W2 s7**: vòng lặp `for j = 1 to n` (đúng phải là `m`).
- **W3 s9**: `for (j = 0; 2^j <= N; j++)` (đúng phải bắt đầu từ `j = 1`).
- **W4 s12**: CBUS `if k = n then updateBest()` (đúng phải là `k = 2*n`).
- **W4 s20**: 2D Bin Packing dùng nhầm `h[k], w[k]` thay vì `wk, hk` sau khi xoay $90^\circ$.
- **W6 s5**: Kruskal ghi "giảm dần" (đúng phải là "tăng dần").
- **W7 s18–19**: tên hàm `MaxLeft`/`MaxRight` vs `MaxLeftMid`/`MaxRightMid`.
- **W8–9 s17, s32, s39**: điều kiện memoization `== -1` bị ngược (đúng phải là `!= -1`); s44 vòng `while` đặt trong `for`; s58, s61 `j <= n` (đúng phải là `j < n`), s61 thiếu `return`.
- **W8–9 s34, s50, s52**: truy vết đọc ô cơ sở chưa lưu (`-1`) nên bỏ sót phần tử cuối; s52 còn dừng vòng lặp quá sớm.
- **W10 s38, s42, s45, s49**: đảo biến `u`/`v` khi cập nhật `Low`, s44 ghi `>` thay vì `>=` cho đỉnh khớp, s49 kiểm tra `u == p_v` không đúng cho đồ thị có hướng (SCC Tarjan).
- **W11 s10–11**: text ghi `N(v)*d(v)` (slide 12 có công thức đúng `d(v) + N(v)*w(u,v)`).
- **W10 s45**: gốc cây DFS chỉ có 1 con vẫn bị đánh dấu là đỉnh khớp.
- **W12 s9–10**: `Cap(S,T)` ghi nhầm tổng `f(u,v)` thay vì `c(u,v)`; s17 `f(eR) <- f(e) - b`.
- **W14 s15**: `last[c] = 0` thay vì `-1`; s18 `(codeT - t) % Q` cần cộng `Q` tránh số âm.
- **W15 s32**: phép quy dẫn `HAM-CYCLE -> TSP` đảo ngược `c(u,v)` (0 và 1).

---

## Ghi chú hiệu đính

Bản gốc do Antigravity soạn từ slide; Claude đối chiếu lại với slide, biên dịch và chạy thử mã C++.

- Bổ sung các lỗi slide mới phát hiện vào bảng tổng hợp.
