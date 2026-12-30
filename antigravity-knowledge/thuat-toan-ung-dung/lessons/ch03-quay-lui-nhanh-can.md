# Chương 3: Quay lui, Nhánh và Cận

- **ID bài học**: `les-ttud-ch03`
- **Nguồn**:
  - `input-materials/thuat-toan-ung-dung/slide/week4-chap3-recursion-branch-and-bound-cbus-binpacking-2D.pdf` (21 slide)
  - `input-materials/thuat-toan-ung-dung/slide/week5-chap3-recursion-branch-and-bound-cvrp.pdf` (30 slide)
- **Phương pháp trích xuất**: `direct_text`

---

## 1. Sơ đồ chung Quay lui & Nhánh cận (W4 s5–s8)

- Mô hình hóa phương án bằng dãy biến quyết định $X_1, X_2, \dots, X_n$ với $X_i \in A_i$.
- **Quay lui (liệt kê)** và **Nhánh cận (tối ưu min với kỷ lục $f^*$)**:
  ```text
  try(k):
      for v in Ak do
          if check(v, k):
              Xk = v
              [Update data structure D]
              if k == n then updateBest()   // hoặc solution()
              else if g(X1, ..., Xk) < f* then try(k + 1)   // cắt nhánh nếu g >= f*
              [Recover data structure D]
  ```
- **Nguyên tắc cận dưới $g(X_1, \dots, X_k)$**: Phải là **cận dưới hợp lệ** (nhỏ hơn hoặc bằng mọi lời giải đầy đủ phát triển từ tiền tố hiện tại). Với bài min, cắt nhánh khi $g \ge f^*$.

---

## 2. Bài toán lộ trình xe buýt — CBUS (W4 s9–s12)

- **Phát biểu**: Xuất phát từ điểm `0`, đón/trả $n$ khách rồi quay về `0`. Khách $i$ đón tại $i$, trả tại $i + n$ ($i = 1..n$). Sức chứa tối đa $K$. Ma trận khoảng cách $d(i, j)$ ($0..2n$). Tìm tổng quãng đường nhỏ nhất.
- **Biến trạng thái**:
  - $X_1, \dots, X_{2n}$: hoán vị của $1..2n$ (khởi tạo $X_0 = 0$).
  - `visited[v]`: đã thăm điểm `v` chưa.
  - `load`: số khách hiện trên xe ($0 \le \text{load} \le K$).
  - `f`: độ dài lộ trình bộ phận; `f*`: kỷ lục hiện có; $C_{\min} = \min_{i \ne j} d(i, j)$.
- **Ràng buộc `check(v, k)`**:
  - Chưa thăm `v` (`!visited[v]`).
  - Nếu `v > n` (điểm trả): bắt buộc đã đón khách (`visited[v - n] == true`).
  - Nếu `v <= n` (điểm đón): `load + 1 <= K`.
- **Cận dưới (s11)**: Đã đi $k$ chặng với độ dài $f$, còn lại $2n + 1 - k$ chặng (kể cả chặng quay về `0`):
  $$g = f + C_{\min} \cdot (2n + 1 - k)$$
  Cắt nhánh nếu $g \ge f^*$. Khi hoàn tất $2n$ điểm: cập nhật $f^* = \min(f^*, f + d(X_{2n}, 0))$.
- **Lỗi in ấn trong slide gốc (W4 s12)**: Ghi `if k = n then updateBest();` — **đúng phải là `if k == 2*n`**.
- **Lưu ý / Pitfall**: Nếu `d(i, j)` có `d(i, i) = 0`, khi tính $C_{\min}$ phải bỏ qua đường chéo chính ($i \ne j$), nếu không $C_{\min} = 0$ sẽ vô hiệu hóa cắt nhánh!

---

## 3. Bài toán cắt vật liệu 2D — Bin Packing 2D (W4 s13–s20)

- **Phát biểu**: Cắt tấm phôi chữ nhật $H \times W$ thành $n$ miếng chữ nhật kích thước $h[i] \times w[i]$ (được phép xoay $90^\circ$), không chồng lấn.
- **Mô hình**: Mỗi miếng thứ $k$ đặc trưng bởi `(x[k], y[k], o[k])` — tọa độ góc trên trái và trạng thái xoay (`0`: không xoay, `1`: xoay $90^\circ$).
- **Mảng đánh dấu**: `mark[i][j] = true` nếu ô đơn vị `(i, j)` đã bị chiếm.
- **Thuật toán `Try(k)`**: Thử `vo ∈ {0, 1}` → gán `(wk, hk) = (w[k], h[k])` (hoặc đổi chỗ nếu `vo == 1`) → duyệt `vx ∈ [0, W - wk]`, `vy ∈ [0, H - hk]` → nếu `check` hợp lệ thì `doMark(..., true)`, đệ quy `Try(k+1)`, rồi hoàn tác `doMark(..., false)`.
- **Lỗi in ấn trong slide gốc (W4 s20)**:
  - Trong `check()`: ghi `if (vx + h[k] > W)` và `if (vy + w[k] > H)` → **đúng phải dùng `wk` và `hk`** (sau khi đã xét xoay `vo`!).
  - Trong `doMark()`: vòng lặp dùng `h[k]` và `w[k]` → **đúng phải dùng `wk` và `hk`**.
- **Tối ưu thêm *(ngoài slide)***: Cắt sớm nếu tổng diện tích các miếng còn lại vượt quá diện tích còn trống, hoặc sắp xếp các miếng theo diện tích giảm dần.

---

## 4. Bài toán lộ trình xe tải giao hàng — CVRP (W5 s9–s29)

- **Phát biểu**: $K$ xe giống nhau (tải trọng $Q$), kho tại `0`, $N$ điểm giao hàng có nhu cầu $d[i]$ ($i = 1..N$), khoảng cách $c(i, j)$. Mỗi điểm giao bởi đúng 1 xe; có thể không dùng hết $K$ xe. Tìm tổng độ dài nhỏ nhất.
- **Cấu trúc biến tránh hoán vị trùng lặp giữa các xe giống nhau (s12)**:
  - `y[k] ∈ {0..N}`: điểm giao **đầu tiên** của xe $k$ (`y[k] = 0` nghĩa là xe không dùng). Phá đối xứng: nếu `y[k-1] > 0` thì **`y[k] > y[k-1]`**.
  - `x[i] ∈ {0..N}`: điểm tiếp theo sau điểm `i` trên lộ trình.
  - `nbR`: số xe thực sự được sử dụng; `segments`: số chặng đã nối.
  - **Điều kiện hoàn chỉnh**: `segments == N + nbR` (vì mỗi xe thực dùng có 1 chặng về kho `0`).
- **Chiến lược duyệt 2 tầng (s13, s28–s29)**:
  1. `TRY_Y(k)`: Chọn điểm bắt đầu `y[1], ..., y[K]` theo thứ tự tăng (khi `v > 0`).
  2. Khi `k == K`: gán `nbR = segments`, gọi `TRY_X(y[1], 1)`.
  3. `TRY_X(s, k)`: Nếu `s == 0` chuyển sang xe `k+1`; ngược lại thử điểm kế tiếp `v ∈ [0..n]`. Nếu `v == 0` (về kho): nếu `k == K` và `segments == n + nbR` thì `updateBest()`, nếu `k < K` thì chuyển sang `TRY_X(y[k+1], k+1)`.
- **Cận dưới (s28)**:
  $$g = f + (n + \text{nbR} - \text{segments}) \cdot C_{\min}$$
  Cắt nhánh khi $g \ge f^*$.
- **Ví dụ minh họa (s10–s11)**: $N = 3, K = 2, d = [3, 2, 1]$. Với $Q = 10$ có 6 phương án (bỏ qua đối xứng xe); khi giảm $Q = 4$, loại các phương án chở $3+2=5 > 4$ còn 4 phương án hợp lệ.
- **Lỗi thường gặp**: Quên `d[0] = 0`; không phá đối xứng `y[k] > y[k-1]` khiến không gian tìm kiếm phình $K!$ lần; quên hoàn tác `load[k]`, `visited[v]`, `f`, `segments` khi quay lui.
