# Chương 8: Lý thuyết NP-đầy đủ & NP-khó


---

## 1. Tổng quan & Mục tiêu học

Chương 8 không dạy một thuật toán cụ thể nào, mà trả lời câu hỏi nền tảng nhất của khoa học máy tính: **"Những bài toán nào không (hoặc chưa) thể giải hiệu quả trong thời gian đa thức, và làm thế nào để nhận diện chúng?"**

**Mục tiêu sau khi học xong:**
- Phân biệt rạch ròi 4 lớp bài toán **P**, **NP**, **NP-Complete (NPC)** và **NP-Hard (NP-khó)** cùng câu hỏi mở $P \stackrel{?}{=} NP$.
- Chuyển đổi giữa **bài toán tối ưu (PO)** và **bài toán quyết định (PD)** bằng tìm kiếm nhị phân (độ phức tạp $O(\log(\beta_0 - \alpha_0) \cdot n^c)$).
- Hiểu đúng chiều của **phép quy dẫn đa thức** $L' \prec L$ và thuộc lòng **4 bước chứng minh chuẩn** một bài toán thuộc lớp NPC.
- Tự trình bày trọn vẹn phép quy dẫn kinh điển **$\text{HAM-CYCLE} \prec \text{TSP (quyết định)}$** và nắm các hướng tiếp cận thực tế cho bài toán NP-khó.

---

## 2. Lý thuyết cốt lõi & Giải thích trực quan

### 2.1. Bốn lớp bài toán: P, NP, NP-Complete, NP-Hard (W15 s5–s12, s24–s25)

Theo Cook và Karp (thập niên 1960), một thuật toán được coi là **hiệu quả** nếu thời gian chạy bị chặn bởi một **đa thức** $O(n^c)$ ($c$ hằng số). *(Ghi chú slide s9: dù $O(n^{100})$ trên lý thuyết là đa thức nhưng không thực tế; tuy nhiên khi đã tìm ra 1 thuật toán đa thức cho bài toán, cộng đồng thường nhanh chóng cải tiến xuống bậc thấp.)*

![Quan hệ giữa các lớp bài toán P, NP, NPC và NP-Hard](../../../antigravity-knowledge/web-data/diagrams/svg-ttud-p-np-npc.svg)

| Lớp | Định nghĩa chính xác | Dạng bài | Ví dụ kinh điển |
| --- | --- | --- | --- |
| **P** (*Polynomial*) | **Giải được** trong thời gian đa thức $O(n^c)$ | Quyết định (và tối ưu đa thức) | Kiểm tra liên thông đồ thị $O(n^2)$; nhân dãy ma trận $O(n^3)$; đường đi ngắn nhất |
| **NP** (*Nondeterministic Polynomial*) | **Kiểm chứng** được một lời giải ứng viên (*certificate*) là đúng trong thời gian đa thức | Quyết định | Chu trình Hamilton (`HAM-CYCLE`), `TSP` (quyết định), `PARTITION`, `SUBSET-SUM` |
| **NP-Complete (NPC)** (*NP-đầy đủ*) | **(1)** Thuộc **NP** VÀ **(2)** Mọi bài toán trong NP đều **quy dẫn đa thức** được về nó | **Chỉ bài quyết định!** | `CIRCUIT-SAT` (Cook, 1971), `SAT`, `3-CNF-SAT`, `CLIQUE`, `VERTEX-COVER`, `HAM-CYCLE`, `TSP` (quyết định) |
| **NP-Hard** (*NP-khó*) | Chỉ cần thỏa điều kiện **(2)**: mọi bài toán trong NP đều quy dẫn đa thức được về nó (*không bắt buộc thuộc NP*) | Quyết định hoặc Tối ưu | `TSP` (dạng tối ưu), `VRP`, bài toán dừng (*Halting Problem*) |

**Những điều chắc chắn & vấn đề mở (W15 s10–s11):**
- **Chắc chắn đúng**: $P \subseteq NP$, $NPC \subseteq NP$, và $NPC = NP \cap \text{NP-Hard}$.
- **Câu hỏi mở lớn nhất KHMT**: **$P = NP$ hay $P \ne NP$?**
  - Nếu **tìm được dù chỉ 1** thuật toán đa thức cho **1 bài toán NPC** $\implies$ mọi bài toán trong NP đều giải được trong thời gian đa thức $\implies P = NP$!
  - Đa số nhà khoa học tin **$P \ne NP$** (tức $P \cap NPC = \emptyset$, như hình vẽ trên), nhưng đến nay **chưa ai chứng minh được**.
- **Vì sao phải học lý thuyết NPC (W15 s12)?**
  Nhiều bài toán phát biểu cực kỳ đơn giản (như **`PARTITION`**: chia tập số nguyên thành 2 tập con có tổng bằng nhau) nhưng thực chất là NPC. Biết bài toán là NPC/NP-khó giúp ta **không phí công tìm thuật toán đa thức tổng quát**, mà chuyển sang giải chính xác cho $n$ nhỏ, thuật toán xấp xỉ, heuristic/metaheuristic, hoặc khai thác cấu trúc đặc biệt (như DP giả đa thức).

### 2.2. Bài toán quyết định (PD) & Bài toán tối ưu (PO) (W15 s14–s18)

- **Bài toán tối ưu (PO)**: Tìm nghiệm $x \in D$ thỏa ràng buộc sao cho cực đại hóa (hoặc cực tiểu hóa) $f(x)$:
  $$(PO):\ \max \{ f(x) : x \in D \}$$
- **Bài toán quyết định (PD)** tương ứng (chỉ trả lời **`YES`** hoặc **`NO`**):
  $$(PD):\ \text{"Cho giá trị } k,\ \text{hỏi có tồn tại } u \in D \text{ sao cho } f(u) \ge k?\text{"}$$
  *(Với bài tìm min, đổi điều kiện thành $f(u) \le k$.)*
- **Lưu ý quan trọng**: Lớp **NPC chỉ chứa bài toán quyết định**! Phép quy dẫn giữa các bài quyết định đơn giản và chặt chẽ hơn giữa các bài tối ưu.
- **Mối liên hệ PO ↔ PD qua Tìm kiếm nhị phân**:
  Giả sử $f$ nhận giá trị nguyên trên đoạn $[\alpha_0, \beta_0]$ và tồn tại thuật toán $A$ giải $(PD)$ trong $O(n^c)$. Khi đó ta giải được giá trị tối ưu của $(PO)$ trong:
  $$O\big(\log(\beta_0 - \alpha_0) \cdot n^c\big)$$
  *Ví dụ (W15 s18)*: **Tập độc lập cực đại** (*Max Independent Set*) trên đồ thị $n$ đỉnh có $\alpha_0 = 1,\ \beta_0 = n \implies$ cần không quá $1 + \lceil \log_2 n \rceil$ lần gọi bài toán quyết định.
  - Suy ra: nếu $(PD) \in P$ thì $(PO)$ cũng giải được trong thời gian đa thức (ngược lại $(PO)$ giải được thì $(PD)$ giải được hiển nhiên chỉ bằng 1 lần so sánh $f^* \ge k$!).

### 2.3. Phép quy dẫn đa thức ($A \prec B$) & Sơ đồ chứng minh NPC (W15 s20–s30)

**Định nghĩa**: Cho hai bài toán quyết định $A$ và $B$. Ta nói **$A$ quy dẫn đa thức về $B$**, ký hiệu **$A \prec B$** (hoặc $A \le_p B$), nếu tồn tại một thuật toán $R$ chạy trong **thời gian đa thức** biến mọi bộ dữ liệu $x$ của $A$ thành bộ dữ liệu $R(x)$ của $B$ sao cho:

$$x \in \text{YES}(A) \iff R(x) \in \text{YES}(B)$$

- **Trực giác "độ khó"**: Nếu có thuật toán đa thức giải $B$, ta chỉ cần biến đổi $x \mapsto R(x)$ rồi chạy bộ giải $B$ là giải được $A$ trong đa thức! Do đó **$A$ không khó hơn $B$** ($B$ **khó ít nhất bằng $A$**).
- **Tính bắc cầu (W15 s22)**: $C \prec A$ và $A \prec B \implies C \prec B$.
- **Bổ đề nền tảng (W15 s25)**:
  $$\text{Nếu } L' \in NPC,\ \ L \in NP,\ \text{và } \mathbf{L' \prec L} \implies L \in NPC$$
  *(Chỉ cần chứng minh 1 bài NPC đã biết quy dẫn về $L$, vì do tính bắc cầu, mọi bài trong NP vốn đã quy dẫn được về $L'$ nay cũng quy dẫn được về $L$!)*

**Cây quy dẫn các bài toán NPC cơ bản (W15 s27 — Cook, 1971 & Karp, 1972):**

```mermaid
flowchart TD
    CS["CIRCUIT-SAT (Cook, 1971)"] --> SAT["SAT"]
    SAT --> CNF["3-CNF-SAT"]
    CNF --> CL["CLIQUE"]
    CNF --> SS["SUBSET-SUM"]
    CL --> VC["VERTEX-COVER"]
    VC --> HC["HAM-CYCLE"]
    HC --> TSP["TSP (quyết định)"]
```

*(Định lý Cook–Levin: `CIRCUIT-SAT` là bài toán đầu tiên được chứng minh là NP-đầy đủ bằng cách mô phỏng quá trình kiểm chứng của bất kỳ bài toán NP nào thành một mạch logic có kích thước đa thức.)*

---

## 3. Các bước thực hiện: Khuôn 4 bước chứng minh $L$ là NP-đầy đủ

> [!IMPORTANT]
> **Mẫu trình bày chuẩn khi đi thi tự luận (W15 s26)**:
> 1. **Chứng minh $L \in NP$**: Mô tả một *lời giải ứng viên* (*certificate*) $y$ và chỉ ra bộ kiểm chứng (*verifier*) kiểm tra $y$ hợp lệ với đầu vào trong **thời gian đa thức**.
> 2. **Chọn bài toán $L' \in NPC$ đã biết** (thường có cấu trúc gần với $L$, ví dụ `HAM-CYCLE` khi chứng minh `TSP`).
> 3. **Xây dựng phép biến đổi $R$ chạy trong thời gian đa thức**: từ một bộ dữ liệu bất kỳ $x$ của $L'$, tạo ra bộ dữ liệu $R(x)$ của $L$ và **chỉ rõ độ phức tạp xây dựng $R(x)$ là đa thức**.
> 4. **Chứng minh 2 chiều (bắt buộc đủ CẢ HAI CHIỀU!)**:
>    - *Chiều thuận ($\Rightarrow$)*: Nếu $x \in \text{YES}(L')$ thì $R(x) \in \text{YES}(L)$.
>    - *Chiều ngược ($\Leftarrow$)*: Nếu $R(x) \in \text{YES}(L)$ thì $x \in \text{YES}(L')$.

### Phép chứng minh mẫu: $\text{TSP (quyết định)} \in NPC$ (bằng $\text{HAM-CYCLE} \prec \text{TSP}$)

- **Phát biểu**:
  - `HAM-CYCLE`: Cho đồ thị vô hướng $G = (V, E)$. Có tồn tại chu trình Hamilton (đi qua mỗi đỉnh đúng 1 lần rồi quay về đỉnh đầu) trong $G$ không?
  - `TSP (quyết định)`: Cho đồ thị đầy đủ vô hướng $G' = (V', E', c)$ với trọng số cạnh không âm và số $k$. Có tồn tại chu trình đi qua mọi đỉnh đúng 1 lần với tổng trọng số $\le k$ không?
- **Bước 1 (`TSP (dec) ∈ NP`)**: Cho 1 dãy đỉnh ứng viên $H = (v_1, v_2, \dots, v_n, v_1)$. Ta kiểm tra: (a) đủ $n$ đỉnh phân biệt thuộc $V'$ ($O(n)$ hoặc $O(n^2)$), và (b) $\sum_{i=1}^n c(v_i, v_{i+1}) \le k$ ($O(n)$). Tổng thời gian đa thức $\implies \text{TSP (dec)} \in NP$.
- **Bước 2 (Chọn bài gốc NPC)**: Chọn $L' = \text{HAM-CYCLE} \in NPC$.
- **Bước 3 (Xây dựng $R(G) = (G', c, k)$ trong thời gian đa thức)**:
  Từ $G = (V, E)$ với $|V| = n$, xây đồ thị đầy đủ $G' = (V, E')$ gồm mọi cặp đỉnh phân biệt $\{u, v\} \subset V$, đặt **$k = 0$**, và định nghĩa chi phí:
  $$c(u, v) = \begin{cases} \mathbf{0} & \text{nếu } (u, v) \in E \\ \mathbf{1} & \text{nếu } (u, v) \notin E \end{cases}$$
  *(Hoặc tương đương: đặt $c(u,v) = 1$ nếu $(u,v) \in E$, $c(u,v) = 2$ nếu $(u,v) \notin E$, và $k = n$.)*  
  Số cặp đỉnh là $\binom{n}{2} = O(n^2)$, nên phép biến đổi chạy trong thời gian **$O(n^2)$** (đa thức!).
- **Bước 4 (Chứng minh 2 chiều)**:
  - *Chiều thuận ($\Rightarrow$)*: Giả sử $G$ có chu trình Hamilton $H$. Vì mọi cạnh của $H$ đều thuộc $E$ nên mỗi cạnh có chi phí $0$ trong $G'$. Tổng chi phí của $H$ trong $G'$ là $0 \le k = 0 \implies R(G) \in \text{YES}(\text{TSP})$.
  - *Chiều ngược ($\Leftarrow$)*: Giả sử $G'$ có chu trình Hamilton $H'$ với tổng chi phí $\le 0$. Do mọi chi phí $c(u, v) \in \{0, 1\}$ đều không âm, bắt buộc **mọi cạnh của $H'$ phải có chi phí $0$**, tức là mọi cạnh của $H'$ đều thuộc $E$! Vậy $H'$ chính là chu trình Hamilton của $G \implies G \in \text{YES}(\text{HAM-CYCLE})$.
- **Kết luận**: $\text{TSP (quyết định)} \in NPC$ (và **TSP dạng tối ưu** là **NP-hard**!).

### Các hướng tiếp cận giải bài toán NP-đầy đủ / NP-khó (W15 s34–s35)

| Nhóm phương pháp | Tính đảm bảo nghiệm | Các kỹ thuật tiêu biểu trong slide | Phù hợp khi |
| --- | --- | --- | --- |
| **Chính xác** (*Exact / Complete / Deterministic*) | Đảm bảo **tối ưu toàn cục** | Quay lui (*Backtracking*), Nhánh cận (*Branch-and-Bound*), Chia để trị, Quy hoạch động (như TSP Bitmask $O(n^2 2^n)$), Quy hoạch nguyên tuyến tính (ILP), Quy hoạch ràng buộc (CP), Sinh cột (*Column Generation / Branch-and-Price*) | Kích thước $n$ nhỏ / vừa, hoặc cần chứng minh tối ưu |
| **Gần đúng** (*Incomplete*) | Không đảm bảo tối ưu tuyệt đối (nhanh với $n$ lớn) | Tham lam (*Greedy*), Thuật toán xấp xỉ (*Approximation* có cận bảo đảm), Heuristic / Metaheuristic (*Local Search, Tabu Search, Genetic Algorithm, Simulated Annealing, PSO, Ant Colony Optimization*), Học tăng cường (*RL*), Học sâu (*DL*) | Kích thước $n$ lớn, bài toán công nghiệp thực tế |

---

## 4. Ví dụ minh họa chạy tay từng bước

### Ví dụ A: Kiểm chứng phép quy dẫn `HAM-CYCLE ≺ TSP (dec)` trên 2 đồ thị cụ thể

**Trường hợp 1 — Bộ dữ liệu `YES` ($G_1$):**  
$V = \{1, 2, 3, 4\}$, $E_1 = \{(1,2), (2,3), (3,4), (4,1), (1,3)\}$ (thiếu đúng cạnh `(2,4)`).
- Xây $G_1'$ đầy đủ với $k = 0$: `c(1,2)=c(2,3)=c(3,4)=c(4,1)=c(1,3)=0`, **`c(2,4)=1`**.
- Chu trình $H = (1, 2, 3, 4, 1)$ có tổng chi phí $0 + 0 + 0 + 0 = 0 \le 0$ → **`YES`**.

**Trường hợp 2 — Bộ dữ liệu `NO` ($G_2$, đồ thị hình sao $K_{1,3}$):**  
$V = \{1, 2, 3, 4\}$, $E_2 = \{(1,2), (1,3), (1,4)\}$ (không có chu trình Hamilton).
- Xây $G_2'$ đầy đủ với $k = 0$: cạnh từ `1` có chi phí `0`, các cạnh giữa lá `{(2,3), (3,4), (2,4)}` có chi phí **`1`**.
- Xét mọi chu trình qua 4 đỉnh (ví dụ `1→2→3→4→1`): phải dùng ít nhất 2 cạnh giữa các lá → chi phí tối thiểu là $0 + 1 + 1 + 0 = \mathbf{2} > 0$ → **`NO`**!

### Ví dụ B: Chuyển bài tối ưu về bài quyết định bằng tìm kiếm nhị phân

Bài toán **Tập độc lập cực đại** (*Max Independent Set*) trên đồ thị $n = 8$ đỉnh ($\alpha_0 = 1,\ \beta_0 = 8$). Giả sử đáp án thực (ẩn) là $f^* = 3$, và hàm `A(k)` trả lời *"có tồn tại tập độc lập cỡ $\ge k$ không?"*:

| Bước lặp | Đoạn $[\alpha, \beta]$ | Điểm giữa $\theta = \lfloor(\alpha + \beta)/2\rfloor$ | Kết quả `A(θ)` | Cập nhật đoạn mới |
| :---: | :---: | :---: | :---: | --- |
| 1 | `[1, 8]` | `4` | `NO` (vì `3 < 4`) | `[1, 3]` |
| 2 | `[1, 3]` | `2` | `YES` (vì `3 >= 2`) | `[2, 3]` |
| 3 | `[2, 3]` | `3` *(chọn $\lceil(\alpha+\beta)/2\rceil$ để tránh lặp)* | `YES` (vì `3 >= 3`) | **`[3, 3]` → $f^* = 3$!** |

- Chỉ tốn **3 lần** gọi bài toán quyết định ($\le 1 + \log_2 8$).

---

## 5. Độ phức tạp thời gian & bộ nhớ

Chương 8 phân tích độ phức tạp theo **lớp bài toán**, không theo 1 thuật toán đơn lẻ:

| Khái niệm | Độ phức tạp yêu cầu |
| --- | --- |
| Giải bài toán thuộc **P** | $O(n^c)$ với $c$ là hằng số cố định |
| Kiểm chứng lời giải của bài toán thuộc **NP** | $O(n^c)$ (thời gian đa thức theo kích thước đầu vào) |
| Phép biến đổi quy dẫn $R$ trong $A \prec B$ | $O(n^c)$ (và kích thước $R(x)$ cũng bị chặn bởi đa thức theo $|x|$) |
| Giải bài tối ưu `PO` từ bài quyết định `PD` ($O(n^c)$) | $O\big(\log(\beta_0 - \alpha_0) \cdot n^c\big)$ |
| `HAM-CYCLE ≺ TSP (dec)` | Xây $G'$ đầy đủ: **$O(|V|^2)$** thời gian và **$O(|V|^2)$** bộ nhớ |

---

## 6. Trường hợp đặc biệt & Lỗi thường gặp khi thi/code

1. **Quy dẫn NGƯỢC CHIỀU (lỗi mất điểm nặng nhất khi thi tự luận!)**:
   - Để chứng minh bài mới $L \in NPC$, phải quy dẫn **TỪ bài NPC đã biết $L'$ SANG $L$** (**$L' \prec L$**).
   - Viết $L \prec L'$ chỉ chứng minh "$L$ không khó hơn $L'$" — hoàn toàn **vô nghĩa** (ngay cả bài dễ $O(1)$ cũng quy dẫn được về bài NPC!).
2. **Quên chứng minh $L \in NP$**: Thiếu Bước 1 chỉ chứng minh được $L$ là **NP-hard**, chưa đủ kết luận là **NP-complete**!
3. **Chỉ chứng minh 1 chiều** ($\Rightarrow$) mà bỏ quên chiều ngược ($\Leftarrow$): Thiếu mất một nửa tính tương đương `x ∈ YES(L') ⇔ R(x) ∈ YES(L)`.
4. **Nhầm `TSP tối ưu` là `NPC`**: Dạng **quyết định** của TSP mới thuộc NPC (vì kiểm chứng được $c(H) \le k$ trong đa thức). Dạng **tối ưu** không phải bài toán quyết định nên không thuộc NPC theo định nghĩa; nó là **NP-hard**. Hiện cũng **chưa biết** cách kiểm chứng trong đa thức rằng không còn chu trình nào ngắn hơn.
5. **Nhầm `O(n^2 · 2^n)` với đa thức, hoặc nhầm thuật toán DP giả đa thức (*pseudo-polynomial*) là đa thức**: Ví dụ `SUBSET-SUM` / `KNAPSACK` giải bằng DP trong $O(n \cdot S)$ vẫn là **NP-complete** vì độ dài biểu diễn số $S$ là $\log_2 S$ bit, nên $S = 2^{\log_2 S}$ thực chất là **hàm mũ** theo kích thước đầu vào!
6. **Phép quy dẫn không chạy trong thời gian đa thức**: Nếu thuật toán $R$ tốn thời gian hàm mũ để sinh $R(x)$, phép quy dẫn không hợp lệ.

---

## 7. ⚠️ Cảnh báo lỗi trong slide gốc

> [!WARNING]
> **Toàn bộ lỗi in ấn / logic phát hiện trong W15 (`week15-chap8-np-complete_trungbq.pdf`)**:
> - **W15 s32 (`HAM-CYCLE ≺ TSP` — LỖI ĐẢO CHI PHÍ!)**: Slide đặt ngưỡng **`k = 0`** nhưng lại gán ngược:
>   - `c(u, v) = 1` nếu `(u, v) ∈ E`
>   - `c(u, v) = 0` nếu `(u, v) ∉ E`
>   *(Với cách gán này, chu trình Hamilton thực sự trong $G$ có chi phí $|V| > 0$, còn chu trình toàn cạnh không tồn tại mới có chi phí $0$!)*  
>   **Bản đúng**: Với `k = 0`, phải gán **`c(u, v) = 0` nếu `(u, v) ∈ E`** và **`c(u, v) = 1` nếu `(u, v) ∉ E`** (hoặc dùng `1`/`2` với `k = |V|`).
> - **W15 s11**: Dùng ký hiệu phần tử $P \in NP,\ NPC \in NP$ thay vì tập con **$P \subseteq NP,\ NPC \subseteq NP$** (slide s10 ghi đúng `⊆`).
> - **W15 s17**: Điều kiện dừng tìm kiếm nhị phân ghi nhầm $\beta_{k+1} - \alpha_k \ge \epsilon$ (đúng là $\beta_{k+1} - \alpha_{k+1} \ge \epsilon$).
> - **W15 s25**: Bổ đề ghi *"Nếu B thuộc NPC, A thuộc NP, và $B \prec A$ thì A là NPC"* — **đúng logic** (chú ý slide đổi vai trò tên biến `A`/`B` so với dòng mô tả ngay phía trên nói *"chứng minh B là NPC... phép quy dẫn A về B"* — cần đọc kỹ tên biến tránh nhầm chiều!).
> - **W15 s35**: Lỗi chính tả nhỏ (*"Practical Swarm"* → *"Particle Swarm Optimization (PSO)"*, *"Deepth Learning"* → *"Deep Learning"*).

---

## 8. Tóm tắt nhanh trước khi thi (Cheat sheet)

| Câu hỏi hay gặp | Đáp án ngắn gọn |
| --- | --- |
| `P` vs `NP` vs `NPC` vs `NP-Hard`? | `P`: giải đa thức · `NP`: kiểm chứng đa thức · `NPC`: `∈ NP` + mọi `NP` quy dẫn về · `NP-Hard`: chỉ cần mọi `NP` quy dẫn về |
| Đã biết chắc điều gì? | $P \subseteq NP$, $NPC \subseteq NP$. Chưa biết $P = NP$ hay $P \ne NP$! |
| Quy dẫn `A ≺ B` nghĩa là gì? | $B$ **khó ít nhất bằng** $A$. (`A` giải đa thức nếu `B` giải đa thức) |
| Chiều chứng minh `L ∈ NPC`? | (1) `L ∈ NP` · (2) Chọn `L' ∈ NPC` · (3) Dựng $R$ đa thức: **`L' ≺ L`** · (4) CM 2 chiều |
| `TSP` quyết định vs tối ưu? | Quyết định: **NPC** · Tối ưu: **NP-Hard** |
| `PO` ↔ `PD`? | Binary search giá trị `f` trên $[\alpha_0, \beta_0]$ → **$O(\log(\beta_0 - \alpha_0) \cdot n^c)$** |
| Thứ tự cây quy dẫn cơ bản? | `CIRCUIT-SAT → SAT → 3-CNF-SAT → {SUBSET-SUM, CLIQUE → VERTEX-COVER → HAM-CYCLE → TSP}` |
| `HAM-CYCLE ≺ TSP (k=0)` gán `c(u,v)`? | **`0`** nếu `(u,v) ∈ E` · **`1`** nếu `(u,v) ∉ E` *(slide s32 bị đảo ngược!)* |

---

## Ghi chú hiệu đính

Bản gốc do Antigravity soạn từ slide; Claude đối chiếu lại với slide, biên dịch và chạy thử mã C++.

- Sửa cách nói "không thể kiểm chứng trong đa thức" thành "chưa biết cách" cho TSP tối ưu.
