# Chương 5b: Luồng cực đại & Cặp ghép cực đại trên đồ thị hai phía

- **ID bài học**: `les-ttud-ch05b-flow`
- **Nguồn**: `input-materials/thuat-toan-ung-dung/slide/week12-chap5-MaxFlow-max-matching-Hungarian.pdf` (38 slide)
- **Tài nguyên slide đính kèm**: `img-ttud-w12-flow-s19.png`, `s24.png`, `s26.png`, `s27.png`, `s28.png`, `s32.png`, `s36.png`
- **Phương pháp trích xuất**: `mixed` (text + visual read công thức trên slide 27)

---

## 1. Luồng cực đại & Lát cắt cực tiểu (s6–s16)

- **Mạng (Network)** $G = (V, E)$: đồ thị có hướng, 1 đỉnh phát $s$ (không có cung vào), 1 đỉnh thu $t$ (không có cung ra), mỗi cung $e$ có khả năng thông qua $c(e) \ge 0$.
- **Luồng (Flow)** $f$ thỏa mãn 2 điều kiện:
  1. *Hạn chế khả năng thông qua*: $0 \le f(e) \le c(e), \ \forall e \in E$.
  2. *Cân bằng luồng*: $\sum_{e \in E^-(v)} f(e) = \sum_{e \in E^+(v)} f(e), \ \forall v \in V \setminus \{s, t\}$.
  - Giá trị luồng: $\text{val}(f) = \sum_{e \in E^+(s)} f(e) = \sum_{e \in E^-(t)} f(e)$.
- **Lát cắt $(S, T)$**: phân hoạch $V = S \sqcup T$ sao cho $s \in S, t \in T$.
  $$\text{Cap}(S, T) = \sum_{(u,v) \in E,\ u \in S,\ v \in T} c(u, v)$$
  *(Lưu ý lỗi in ấn trong slide s9–s10: ghi nhầm $f(u,v)$ thay vì $c(u,v)$!)*
- **Bổ đề yếu**: Với mọi luồng $f$ và mọi lát cắt $(S, T)$: $\text{val}(f) \le \text{Cap}(S, T)$.
- **Định lý Max-Flow Min-Cut (Ford–Fulkerson, 1956, s11, s16)**: Ba mệnh đề sau tương đương:
  1. Tồn tại lát cắt $(S, T)$ sao cho $\text{val}(f) = \text{Cap}(S, T)$.
  2. $f$ là luồng cực đại.
  3. Không còn đường tăng luồng từ $s$ đến $t$ trên đồ thị tăng luồng $G_f$.

---

## 2. Đồ thị tăng luồng (Residual Graph), Ford–Fulkerson & Edmonds–Karp (s12–s20)

- **Đồ thị tăng luồng** $G_f = (V, E_f)$:
  - Cung thuận $e \in E$ nếu $f(e) < c(e)$ với khả năng dư $c_f(e) = c(e) - f(e)$.
  - Cung nghịch $e^R = (v, u)$ nếu $f(e) > 0$ với khả năng dư $c_f(e^R) = f(e)$.
- **Đường tăng luồng** $P$: đường đi $s \to t$ trong $G_f$, lượng tăng $c_f(P) = \min_{e \in P} c_f(e)$.
  - Với cung thuận: $f(e) \leftarrow f(e) + c_f(P)$.
  - Với cung nghịch: $f(e) \leftarrow f(e) - c_f(P)$ *(slide s17 ghi nhầm `f(eR) <- f(e) - b`)*.
- **Ví dụ trong slide (s13–s15)**: Từ luồng ban đầu có cung `(s,4)=10`, `(s,2)=0`, `(4,3)=10`, `(2,3)=0`, `(2,5)=0`, `(3,t)=10`, `(5,t)=0` → tìm đường tăng `s -> 4 -> 3 -> 2 -> 5 -> t` dùng cung nghịch `(3,2)` với $c_f(P) = 4$ → tổng luồng tăng từ `10` lên **`14`**.
- **Nhược điểm Ford–Fulkerson (s18–s19)**:
  - **Không là thuật toán đa thức**: phụ thuộc $O(|E| \cdot f^*)$ (hoặc $O(|E| \cdot C)$).
  - Nếu khả năng thông qua là **số vô tỷ**, có thể **không dừng** (ví dụ Zwick, s19 với $\phi = (\sqrt{5}-1)/2$).
- **Thuật toán Edmonds–Karp (s20)**:
  - Chọn đường tăng luồng có **số cạnh ít nhất** bằng **BFS** trên $G_f$.
  - Các cách chọn tốt khác được nêu: *fat path* (khả năng dư lớn nhất), *capacity scaling* (thang độ hóa).
  - *(Bổ sung tham khảo)* Độ phức tạp Edmonds–Karp: **$O(|V| \cdot |E|^2)$**.

---

## 3. Cặp ghép cực đại có trọng số trên đồ thị hai phía — Thuật toán Hungary (s22–s36)

- **Bài toán (s22)**: Cho đồ thị hai phía $G = (X \cup Y, E)$ ($|X| = |Y| = n$), trọng số $w(u, v)$. Tìm cặp ghép hoàn hảo $n$ cạnh có tổng trọng số **lớn nhất**.
- **Nhãn đỉnh (Labels)** $l(u)$ thỏa điều kiện khả thi: $l(x) + l(y) \ge w(x, y)$.
  - **Khởi tạo (s26)**: Với $x \in X$: $l(x) = \max_y w(x, y)$; với $y \in Y$: $l(y) = 0$.
- **Đồ thị bình đẳng / đồ thị bù (Equality Graph, s23–s24)**:
  $$E_t = \{ (x, y) \in E \mid l(x) + l(y) = w(x, y) \}$$
- **Đường xen kẽ & đường mở (s24)**:
  - *Đường xen kẽ (Alternating path)*: đường đi đơn trong $G_t$ có các cạnh thuộc $M$ và ngoài $M$ xen kẽ.
  - *Đường mở (Augmenting path)*: đường xen kẽ có 2 đầu mút đều chưa ghép ($∉ M$). Lật trạng thái cạnh dọc đường mở sẽ tăng $|M|$ lên 1.
- **Cập nhật nhãn khi không tìm được đường mở (slide 27)**:

![Công thức cập nhật nhãn thuật toán Hungary](../assets/img-ttud-w12-flow-s27.png)

Với $S \subseteq X$ và $T \subseteq Y$ là tập đỉnh đã thăm trong quá trình tìm đường mở:
$$\Delta = \min_{s \in S,\ y \in Y \setminus T} \{ l(s) + l(y) - w(s, y) \}$$
$$l'(v) = \begin{cases} l(v) - \Delta & \text{nếu } v \in S \\ l(v) + \Delta & \text{nếu } v \in T \\ l(v) & \text{ngược lại} \end{cases}$$
- **Tính chất**: Mọi cạnh trong $M$ và cạnh nối $S \to T$ giữ nguyên đẳng thức $l'(x) + l'(y) = w(x, y)$; đồng thời xuất hiện ít nhất 1 cạnh mới từ $S$ sang $Y \setminus T$ được thêm vào $E_t$!
- **Lưu ý quy đổi *(bổ sung tham khảo)***: Nếu bài yêu cầu tìm cặp ghép trọng số **nhỏ nhất**, đổi dấu trọng số $w' = -w$ (hoặc $M - w$). Độ phức tạp chuẩn: $O(n^3)$.
