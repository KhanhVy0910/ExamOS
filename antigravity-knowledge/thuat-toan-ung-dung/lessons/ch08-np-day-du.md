# Chương 8: Lý thuyết NP-đầy đủ & NP-khó

- **ID bài học**: `les-ttud-ch08-npc`
- **Nguồn**: `input-materials/thuat-toan-ung-dung/slide/week15-chap8-np-complete_trungbq.pdf` (36 slide)
- **Tài nguyên slide đính kèm**: `img-ttud-w15-npc-s11.png`, `s25.png`, `s27.png`, `s28.png`
- **Phương pháp trích xuất**: `direct_text`

---

## 1. Các lớp bài toán P, NP, NP-Complete, NP-Hard (s5–s12, s24–s25)

| Lớp | Định nghĩa | Ví dụ trong slide |
| --- | --- | --- |
| **P** | Giải được trong thời gian đa thức $O(n^c)$ | Kiểm tra liên thông đồ thị $O(n^2)$; nhân dãy ma trận $O(n^3)$ |
| **NP** | **Kiểm chứng** được một lời giải ứng viên trong thời gian đa thức | Chu trình Hamilton (HAM-CYCLE), TSP quyết định, Partition |
| **NP-Complete (NPC)** | (1) Thuộc **NP** VÀ (2) Mọi bài toán trong NP đều **quy dẫn đa thức** được về nó | CIRCUIT-SAT (Cook, 1971), TSP (dạng quyết định), HAM-CYCLE |
| **NP-Hard (NP-khó)** | Chỉ cần thỏa điều kiện (2): mọi bài toán trong NP đều quy dẫn được về nó (không bắt buộc thuộc NP) | TSP (dạng tối ưu), các bài tối ưu tổ hợp tổng quát |

- **Quan hệ chắc chắn (s10)**: $P \subseteq NP$ và $NPC \subseteq NP$.
- **Bài toán mở lớn nhất KHMT**: $P = NP$ hay $P \ne NP$? *(Đa số giới nghiên cứu tin $P \ne NP$, tức $P \cap NPC = \emptyset$, nhưng chưa chứng minh được!)*
- **Ý nghĩa thực tiễn (s12)**: Khi chứng minh được bài toán là NP-đầy đủ/NP-khó → không tốn công tìm thuật toán đa thức tổng quát; chuyển sang thuật toán chính xác cỡ nhỏ, xấp xỉ, heuristic/metaheuristic, hoặc giải các trường hợp đặc biệt.

---

## 2. Bài toán quyết định (PD) & Bài toán tối ưu (PO) (s14–s18)

- Lớp NPC **chỉ chứa các bài toán quyết định** (trả lời `YES`/`NO`).
- Với bài tối ưu $PO: \max\{f(x) : x \in D\}$, dạng quyết định tương ứng là:
  $$(PD):\ \text{"Cho } k, \text{ có tồn tại } u \in D \text{ sao cho } f(u) \ge k?\text{"}$$
- **Mối liên hệ bằng tìm kiếm nhị phân (s17–s18)**: Nếu $f$ nguyên trên $[\alpha_0, \beta_0]$ và giải được $(PD)$ trong $O(n^c)$, thì giải được $(PO)$ trong:
  $$O\big(\log(\beta_0 - \alpha_0) \cdot n^c\big)$$
  *(Ví dụ: Tập độc lập cực đại có $\alpha_0 = 1, \beta_0 = n \implies \le 1 + \log n$ lần gọi bài toán quyết định.)*

---

## 3. Phép quy dẫn đa thức ($A \prec B$) & Sơ đồ chứng minh NPC (s20–s32)

- **Định nghĩa**: $A \prec B$ nếu tồn tại thuật toán đa thức $R$ biến đầu vào $x$ của $A$ thành $R(x)$ của $B$ sao cho:
  $$x \text{ là } \text{YES}(A) \iff R(x) \text{ là } \text{YES}(B)$$
- **Ý nghĩa**: $A$ không khó hơn $B$ ($B$ khó ít nhất bằng $A$). **Tính bắc cầu**: $C \prec A$ và $A \prec B \implies C \prec B$.
- **Lỗi sai kinh điển khi chứng minh NPC**: Quy dẫn **NGƯỢC CHIỀU**! Để chứng minh $L$ là NPC, phải quy dẫn **từ bài NPC đã biết $L'$ sang bài cần chứng minh $L$** ($L' \prec L$), KHÔNG phải $L \prec L'$!
- **4 bước chuẩn chứng minh $L$ là NP-đầy đủ (s26)**:
  1. Chứng minh $L \in NP$ (viết bộ kiểm chứng đa thức).
  2. Chọn bài toán $L' \in NPC$ đã biết.
  3. Xây dựng phép biến đổi $R$ chạy trong thời gian đa thức: $x \mapsto R(x)$.
  4. Chứng minh 2 chiều: $x \in \text{YES}(L') \iff R(x) \in \text{YES}(L)$.

### Ví dụ kinh điển trong slide: $\text{HAM-CYCLE} \prec \text{TSP (quyết định)}$ (s31–s32)
- Cho đồ thị vô hướng $G = (V, E)$ của `HAM-CYCLE`, xây đồ thị đầy đủ $G' = (V, E', c)$ và đặt $k = 0$:
  - **$c(u, v) = 0$ nếu $(u, v) \in E$**
  - **$c(u, v) = 1$ nếu $(u, v) \notin E$**
- Khi đó $G$ có chu trình Hamilton $\iff$ $G'$ có chu trình TSP đi qua mọi đỉnh với tổng chi phí $\le 0$.

> [!WARNING]
> **Lỗi in ấn trong slide gốc (W15 s32)**: Slide ghi ngược `c(u,v) = 1` nếu `(u,v) ∈ E` và `0` nếu `(u,v) ∉ E` trong khi đặt `k = 0`! Đúng phải là `0` cho cạnh thuộc `E` và `1` cho cạnh không thuộc `E` (hoặc đặt `k = |V|` nếu cạnh thuộc `E` có chi phí 1 và cạnh không thuộc `E` có chi phí 2).

---

## 4. Các hướng tiếp cận giải bài toán NP-đầy đủ / NP-khó (s34–s35)

- **Chính xác (Exact / Complete)**: Quay lui, Nhánh cận, Chia để trị, Quy hoạch động, Quy hoạch nguyên tuyến tính (ILP), Quy hoạch ràng buộc (CP), Sinh cột (Column Generation / Branch-and-Price).
- **Gần đúng (Incomplete)**: Tham lam, Thuật toán xấp xỉ (Approximation), Heuristic / Metaheuristic (Local Search, Tabu Search, Genetic Algorithm, Simulated Annealing, PSO, ACO), Học tăng cường (RL), Học sâu (DL).
