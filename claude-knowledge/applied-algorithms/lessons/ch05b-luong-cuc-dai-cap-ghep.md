# Chương 5b: Luồng cực đại & Cặp ghép cực đại trên đồ thị hai phía


---

## 1. Tổng quan & Mục tiêu học

Chương 5b giải quyết hai bài toán tối ưu tổ hợp nền tảng trên đồ thị:

1. **Luồng cực đại (*Maximum Flow*) & Lát cắt cực tiểu (*Minimum Cut*)**: Đẩy được lượng "hàng hóa" lớn nhất từ nguồn `s` tới đích `t` qua mạng có giới hạn băng thông.
2. **Cặp ghép cực đại có trọng số trên đồ thị hai phía (*Maximum Weight Bipartite Matching*)**: Ghép `n` cặp 1–1 tối ưu tổng trọng số bằng **thuật toán Hungary (Hungarian / Kuhn–Munkres)**.

**Mục tiêu sau khi học xong:**
- Hiểu rõ vai trò của **cung nghịch (*backward edge*)** trên đồ thị phần dư $G_f$ — chìa khóa giúp thuật toán "quay xe" sửa quyết định tham lam sai.
- Phát biểu và vận dụng định lý **Max-Flow Min-Cut** để chứng minh tính tối ưu hoặc đọc ra lát cắt cực tiểu từ $G_f$ cuối cùng.
- Giải thích được vì sao Ford–Fulkerson không đa thức (và có thể không dừng với ví dụ Zwick), còn **Edmonds–Karp** đảm bảo $O(|V|\cdot|E|^2)$.
- Chạy tay thuần thục **Edmonds–Karp** và **thuật toán Hungary** (công thức $\Delta$, cập nhật nhãn $l'$, bảo toàn đẳng thức).

---

## 2. Lý thuyết cốt lõi & Giải thích trực quan

### 2.1. Mạng, Luồng, Lát cắt & Định lý Max-Flow Min-Cut

- **Mạng (*Network*)** $G = (V, E)$: đồ thị có hướng, có 1 đỉnh phát (nguồn) `s` (không có cung vào), 1 đỉnh thu (đích) `t` (không có cung ra), mỗi cung $e \in E$ có khả năng thông qua $c(e) \ge 0$.
- **Luồng (*Flow*)** $f: E \to \mathbb{R}_{\ge 0}$ thỏa 2 luật:
  1. *Hạn chế khả năng thông qua (Capacity Rule)*: $0 \le f(e) \le c(e), \ \forall e \in E$.
  2. *Cân bằng luồng (Conservation Rule)*: với mọi đỉnh trung gian $v \in V \setminus \{s, t\}$:
     $$\sum_{e \in E^-(v)} f(e) = \sum_{e \in E^+(v)} f(e)$$
     *(tổng luồng đi vào = tổng luồng đi ra).*
  - **Giá trị luồng**: $\text{val}(f) = \sum_{e \in E^+(s)} f(e) = \sum_{e \in E^-(t)} f(e)$.
- **Lát cắt $(S, T)$**: phân hoạch $V = S \sqcup T$ sao cho $s \in S$ và $t \in T$. Khả năng thông qua của lát cắt chỉ tính **tổng dung lượng các cung đi từ $S$ sang $T$** (KHÔNG trừ cung từ $T$ về $S$!):
  $$\text{Cap}(S, T) = \sum_{(u,v) \in E,\ u \in S,\ v \in T} c(u, v)$$
- **Bổ đề 1 (Luồng qua lát cắt)**:
  $$\text{val}(f) = \sum_{e: S \to T} f(e) - \sum_{e: T \to S} f(e)$$
- **Bổ đề 2 (Bổ đề yếu)**: Vì $f(e) \le c(e)$ và $f(e) \ge 0$, nên với mọi luồng $f$ và mọi lát cắt $(S, T)$:
  $$\text{val}(f) \le \text{Cap}(S, T)$$
  *Hệ quả*: Nếu tìm được luồng $f$ và lát cắt $(S, T)$ sao cho $\text{val}(f) = \text{Cap}(S, T)$, thì **chắc chắn** $f$ là luồng cực đại và $(S, T)$ là lát cắt cực tiểu!

### 2.2. Đồ thị phần dư (*Residual Graph*), Ford–Fulkerson & Edmonds–Karp

![Luồng cực đại và đồ thị phần dư (Residual Graph)](../../../antigravity-knowledge/web-data/diagrams/svg-ttud-maxflow-residual.svg)

Với luồng hiện tại $f$, **đồ thị tăng luồng / phần dư** $G_f = (V, E_f)$ mô tả "còn có thể điều chỉnh luồng thêm bao nhiêu":
- **Cung thuận** $e = (u, v) \in E$ nếu $f(e) < c(e)$: khả năng dư $c_f(e) = c(e) - f(e)$ (*lượng có thể tăng thêm*).
- **Cung nghịch** $e^R = (v, u)$ nếu $f(e) > 0$: khả năng dư $c_f(e^R) = f(e)$ (*lượng có thể rút lại / hủy bỏ*).

**Đường tăng luồng (*Augmenting Path*)** $P$: một đường đi đơn $s \to t$ trên $G_f$. Nút thắt cổ chai (*bottleneck*) của $P$ là $b = c_f(P) = \min_{e \in P} c_f(e)$. Khi tăng luồng dọc $P$:
- Với mỗi **cung thuận** $e \in P$: $f(e) \leftarrow f(e) + b$ (và $c_f(e) \mathrel{-}= b$, $c_f(e^R) \mathrel{+}= b$).
- Với mỗi **cung nghịch** $e^R \in P$: $f(e) \leftarrow f(e) - b$ (tức là rút bớt $b$ đơn vị luồng trên cung gốc $e$ để nhường băng thông cho nhánh khác!).

**Định lý Max-Flow Min-Cut (Ford–Fulkerson, 1956)**: Ba mệnh đề sau tương đương:
1. Tồn tại lát cắt $(S, T)$ sao cho $\text{val}(f) = \text{Cap}(S, T)$.
2. $f$ là luồng cực đại.
3. Không còn đường tăng luồng từ `s` đến `t` trên đồ thị phần dư $G_f$.

*(Cách tìm Min-Cut sau khi dừng thuật toán: đặt $S$ = tập mọi đỉnh còn đi tới được từ `s` trên $G_f$, và $T = V \setminus S$!)*

**Hạn chế của Ford–Fulkerson & vì sao cần Edmonds–Karp:**
- **Không đa thức**: Nếu dung lượng nguyên lớn nhất là $C$, Ford–Fulkerson có thể phải lặp cỡ $C$ bước (W12 s18); tổng quát số bước $\le f^*$ vì mỗi lần tăng ít nhất 1 đơn vị (ví dụ kinh điển: mạng 4 đỉnh có cung giữa dung lượng `1`, các cung biên dung lượng `10^9` → nếu chọn đi qua cung giữa lặp đi lặp lại sẽ mất $2 \cdot 10^9$ bước!).
- **Có thể không dừng (ví dụ Zwick — W12 s19)**: Nếu khả năng thông qua là **số vô tỷ** (dùng tỉ số vàng $\phi = \frac{\sqrt{5}-1}{2} \approx 0.618034\dots$), tồn tại dãy đường tăng luồng khiến thuật toán lặp **vô hạn** và còn hội tụ sai!
- **Các chiến lược chọn đường tăng tốt hơn (W12 s20)**:
  1. *Fat path*: chọn đường có $c_f(P)$ lớn nhất.
  2. *Capacity scaling*: chỉ dùng các cung có $c_f(e) \ge \Delta$ rồi giảm dần $\Delta$.
  3. **Edmonds–Karp (*Shortest Augmenting Path*)**: Dùng **BFS** trên $G_f$ để chọn đường tăng có **số cạnh ít nhất** → luôn dừng trong **$O(|V| \cdot |E|^2)$** ngay cả với dung lượng thực!

### 2.3. Cặp ghép cực đại có trọng số — Thuật toán Hungary (W12 s22–s36)

**Bài toán**: Cho đồ thị hai phía $G = (X \cup Y, E)$ với $|X| = |Y| = n$ và $X \cap Y = \emptyset$, mỗi cạnh $(x, y) \in E$ có trọng số $w(x, y)$. Tìm cặp ghép hoàn hảo $M$ gồm $n$ cạnh sao cho $\sum_{(x,y) \in M} w(x, y)$ **lớn nhất**. *(Nếu đồ thị thiếu cạnh, coi cạnh thiếu có trọng số $0$ hoặc $-\infty$.)*

**Bộ khung lý thuyết (đối ngẫu tuyến tính trực quan):**
- **Nhãn đỉnh khả thi (*Feasible Vertex Labeling*)**: Gán số thực $l(v)$ cho mỗi đỉnh sao cho:
  $$l(x) + l(y) \ge w(x, y), \qquad \forall x \in X,\ y \in Y$$
  *Hệ quả vàng*: Với **bất kỳ** cặp ghép hoàn hảo $M$ nào:
  $$\sum_{(x,y) \in M} w(x, y) \le \sum_{x \in X} l(x) + \sum_{y \in Y} l(y)$$
  Do đó nếu tìm được cặp ghép hoàn hảo $M$ chỉ dùng các cạnh **đẳng thức**, $M$ **chắc chắn tối ưu toàn cục**!
- **Đồ thị bình đẳng / đồ thị bù (*Equality Graph*)**:
  $$G_t = (V, E_t), \qquad E_t = \{ (x, y) \in E \mid l(x) + l(y) = w(x, y) \}$$
- **Khởi tạo nhãn (W12 s26)**:
  $$l(x) = \max_{y \in Y} w(x, y) \quad (\forall x \in X), \qquad l(y) = 0 \quad (\forall y \in Y)$$
- **Đường xen kẽ & đường mở (*Alternating / Augmenting path*, W12 s24)**:
  - *Đường xen kẽ*: đường đi đơn trong $G_t$ có các cạnh thuộc $M$ và ngoài $M$ xen kẽ nhau.
  - *Đường mở*: đường xen kẽ bắt đầu tại 1 đỉnh **chưa ghép** ở $X$ và kết thúc tại 1 đỉnh **chưa ghép** ở $Y$. Lật trạng thái cạnh dọc đường mở ($M \leftarrow M \oplus P$) sẽ **tăng kích thước $|M|$ lên 1**.
- **Cập nhật nhãn khi bế tắc (W12 s27)**:
  Khi cây xen kẽ bắt đầu từ một đỉnh chưa ghép $r \in X$ (gồm tập đỉnh đã thăm $S \subseteq X$ và $T \subseteq Y$) không còn cạnh nào trong $E_t$ nối $S$ sang $Y \setminus T$:
  $$\Delta = \min_{s \in S,\ y \in Y \setminus T} \{ l(s) + l(y) - w(s, y) \}$$
  $$l'(v) = \begin{cases} l(v) - \Delta & \text{nếu } v \in S \\ l(v) + \Delta & \text{nếu } v \in T \\ l(v) & \text{ngược lại} \end{cases}$$
  - **Vì sao công thức này đúng?**
    - Cạnh $S \to T$: tổng nhãn đổi $-\Delta + \Delta = 0$ → **giữ nguyên đẳng thức** (không mất cạnh trong cây xen kẽ hay trong $M$ đã dựng!).
    - Cạnh $X \setminus S \to Y \setminus T$: tổng nhãn đổi $0$ → giữ nguyên tính khả thi và đẳng thức.
    - Cạnh $X \setminus S \to T$: tổng nhãn tăng $+\Delta$ → vẫn khả thi (có thể rời khỏi $E_t$, nhưng không thuộc $M$ nối vào $S$ vì mỗi đỉnh trong $T$ đã ghép với đỉnh trong $S$).
    - Cạnh $S \to Y \setminus T$: tổng nhãn giảm $-\Delta$ → không vi phạm khả thi (do $\Delta$ là min), **và có ít nhất 1 cạnh mới đạt đẳng thức** gia nhập $E_t$!

---

## 3. Các bước thực hiện & Mã giả / Code C++ mẫu sạch

### 3.1. Luồng cực đại — Edmonds–Karp (BFS trên đồ thị phần dư)

```cpp
#include <bits/stdc++.h>
using namespace std;

const int MAXN = 505;
const long long INF = 1e18;

int n, m;
vector<int> adj[MAXN];
long long cap[MAXN][MAXN]; // dung lượng phần dư c_f(u, v)
int parentArr[MAXN];

void addEdge(int u, int v, long long c) {
    adj[u].push_back(v);
    adj[v].push_back(u); // phải thêm cả cạnh ngược vào danh sách kề!
    cap[u][v] += c;      // dùng += để xử lý an toàn khi có đa cạnh cùng hướng
}

long long bfs(int s, int t) {
    fill(parentArr, parentArr + n + 1, -1);
    parentArr[s] = -2;
    queue<pair<int, long long>> q;
    q.push({s, INF});

    while (!q.empty()) {
        auto [u, flow] = q.front();
        q.pop();
        for (int v : adj[u]) {
            if (parentArr[v] == -1 && cap[u][v] > 0) {
                parentArr[v] = u;
                long long newFlow = min(flow, cap[u][v]);
                if (v == t) return newFlow;
                q.push({v, newFlow});
            }
        }
    }
    return 0;
}

long long edmondsKarp(int s, int t) {
    long long maxFlow = 0;
    while (true) {
        long long pushed = bfs(s, t);
        if (pushed == 0) break;
        maxFlow += pushed;

        // Cập nhật dung lượng phần dư dọc theo đường tăng từ t về s
        int cur = t;
        while (cur != s) {
            int prev = parentArr[cur];
            cap[prev][cur] -= pushed; // giảm dung lượng thuận
            cap[cur][prev] += pushed; // tăng dung lượng nghịch
            cur = prev;
        }
    }
    return maxFlow;
}
```

> [!NOTE]
> Nếu sau khi chạy `edmondsKarp(s, t)` đề yêu cầu **in lát cắt cực tiểu $(S, T)$**: chỉ cần chạy thêm 1 lần BFS/DFS từ `s` qua các cung còn `cap[u][v] > 0` → đánh dấu `inS[u] = true`. Các cạnh gốc `(u, v)` có `inS[u] && !inS[v]` chính là lát cắt cực tiểu!

### 3.2. Cặp ghép cực đại có trọng số — Thuật toán Hungary $O(n^3)$

Mã giả chuẩn 1-based tìm **tổng trọng số lớn nhất** (cho ma trận `W[1..n][1..n]`, muốn tìm **nhỏ nhất** thì truyền `W[i][j] = -cost[i][j]`):

```cpp
#include <bits/stdc++.h>
using namespace std;

const long long INF = 1e18;

// Trả về {tổng trọng số lớn nhất, matchY[j] = đỉnh x ghép với y = j}
pair<long long, vector<int>> hungarianMax(const vector<vector<long long>>& W) {
    int n = (int)W.size() - 1; // 1-based: W[1..n][1..n]
    // Quy về min bằng cách đổi dấu: C[i][j] = -W[i][j]
    // Giữ công thức nhãn u[i] + v[j] <= C[i][j] (tương đương l(x)+l(y) >= W[x][y])
    vector<long long> u(n + 1, 0), v(n + 1, 0);
    vector<int> p(n + 1, 0), way(n + 1, 0);

    for (int i = 1; i <= n; i++) {
        p[0] = i;
        int j0 = 0;
        vector<long long> minv(n + 1, INF);
        vector<bool> used(n + 1, false);

        do {
            used[j0] = true;
            int i0 = p[j0], j1 = 0;
            long long delta = INF;
            for (int j = 1; j <= n; j++) {
                if (!used[j]) {
                    long long cur = -W[i0][j] - u[i0] - v[j];
                    if (cur < minv[j]) {
                        minv[j] = cur;
                        way[j] = j0;
                    }
                    if (minv[j] < delta) {
                        delta = minv[j];
                        j1 = j;
                    }
                }
            }
            for (int j = 0; j <= n; j++) {
                if (used[j]) {
                    u[p[j]] += delta;
                    v[j] -= delta;
                } else {
                    minv[j] -= delta;
                }
            }
            j0 = j1;
        } while (p[j0] != 0);

        // Lật trạng thái dọc theo đường mở
        do {
            int j1 = way[j0];
            p[j0] = p[j1];
            j0 = j1;
        } while (j0 != 0);
    }

    long long maxWeight = 0;
    for (int j = 1; j <= n; j++) maxWeight += W[p[j]][j];
    return {maxWeight, p};
}
```

---

### 3.3. Cặp ghép cực đại KHÔNG trọng số — thuật toán Kuhn (đường mở)

Slide chỉ trình bày bản có trọng số, nhưng định nghĩa **đường mở** ở W12 s24 đủ để giải bản không trọng số: mỗi đỉnh trái chưa ghép thử tìm một đường mở, tìm được thì $|M|$ tăng 1. Độ phức tạp $O(|V| \cdot |E|)$.

```cpp
int nL, nR;
vector<int> adjL[505];   // adjL[x]: các đỉnh phải kề với đỉnh trái x
int matchR[505];         // matchR[y] = đỉnh trái đang ghép với y, 0 nếu chưa ghép
bool seen[505];

bool tryKuhn(int x) {
    for (int y : adjL[x]) {
        if (seen[y]) continue;
        seen[y] = true;
        // y còn trống, hoặc người đang giữ y chuyển được sang đỉnh khác
        if (matchR[y] == 0 || tryKuhn(matchR[y])) { matchR[y] = x; return true; }
    }
    return false;
}

int maxMatching() {
    int cnt = 0;
    fill(matchR, matchR + nR + 1, 0);
    for (int x = 1; x <= nL; x++) {
        fill(seen, seen + nR + 1, false); // xoá dấu cho MỖI đỉnh xuất phát
        if (tryKuhn(x)) cnt++;
    }
    return cnt;
}
```

---

## 4. Ví dụ minh họa chạy tay từng bước

### Ví dụ A: Edmonds–Karp tìm Max-Flow & Min-Cut

Mạng có 5 đỉnh `{s, u, v, w, t}` với các cung `(u, v): capacity`:  
`(s,u): 10`, `(s,v): 10`, `(u,v): 2`, `(u,t): 4`, `(u,w): 6`, `(v,w): 9`, `(w,t): 10`.

| Lần lặp | Đường tăng `P` (BFS ngắn nhất) | Bottleneck `c_f(P)` | Tổng luồng | Các cung bão hòa / thay đổi chính |
| :---: | --- | :---: | :---: | --- |
| 0 | — | — | `0` | Khởi tạo toàn bộ `f(e) = 0` |
| 1 | `s → u → t` (2 cạnh) | `min(10, 4) = 4` | **`4`** | `(u,t)` bão hòa (`4/4`); `(s,u)` còn dư `6` |
| 2 | `s → u → w → t` (3 cạnh) | `min(6, 6, 10) = 6` | **`10`** | `(s,u)` (`10/10`) và `(u,w)` (`6/6`) bão hòa; `(w,t)` còn dư `4` |
| 3 | `s → v → w → t` (3 cạnh) | `min(10, 9, 4) = 4` | **`14`** | `(w,t)` bão hòa (`10/10`); `(s,v)` còn dư `6`, `(v,w)` còn dư `5` |
| 4 | BFS từ `s`: thăm `{s, v, w, u}` | `0` (không tới `t`) | **`14`** | Dừng! Vì `(u,t)` và `(w,t)` đều có dư `0` |

- **Đọc lát cắt cực tiểu**: Từ $G_f$ cuối, $S = \{s, u, v, w\}$ (chú ý `u` tới được qua cung nghịch `w → u` với `c_f = 6`!) và $T = \{t\}$.
- **Kiểm chứng Max-Flow = Min-Cut**: Các cung đi từ $S$ sang $T$ là `(u,t)` (`cap=4`) và `(w,t)` (`cap=10`) → $\text{Cap}(S, T) = 4 + 10 = 14 = \text{val}(f)$ ✓.

### Ví dụ B: Tại sao phải có cung nghịch?

Mạng 4 đỉnh `{s, A, B, t}`, mỗi cung đều có dung lượng `10`: `(s,A), (s,B), (A,B), (A,t), (B,t)`.
- Nếu bước 1 lỡ chọn đường tăng `s → A → B → t` (đẩy `10`): `f(s,A)=10, f(A,B)=10, f(B,t)=10`. Khi đó trên đồ thị gốc không còn đường nào từ `s` tới `t`!
- Nhờ có **cung nghịch `(B, A)`** với $c_f(B, A) = 10$ trong $G_f$, bước 2 đi theo `s → B → A → t` (đẩy `10`):
  - Tăng `(s,B)` lên `10`, tăng `(A,t)` lên `10`, và **giảm `(A,B)` từ `10` về `0`**.
  - Luồng tổng tăng từ `10` lên **`20`** (tối ưu!).

### Ví dụ C: Thuật toán Hungary (ma trận $3 \times 3$, tối đa hóa trọng số)

Ma trận trọng số $W$:

| | `y1` | `y2` | `y3` | Nhãn ban đầu `l(x)` |
| :---: | :---: | :---: | :---: | :---: |
| **`x1`** | **4** | 1 | 3 | `l(x1) = 4` |
| **`x2`** | 2 | 0 | **5** | `l(x2) = 5` |
| **`x3`** | **3** | 2 | 2 | `l(x3) = 3` |
| **Nhãn ban đầu `l(y)`** | `0` | `0` | `0` | — |

1. **Bước 1 (đồ thị bình đẳng $E_t$)**:
   - $E_t = \{(x_1, y_1),\ (x_2, y_3),\ (x_3, y_1)\}$.
   - Ghép tham lam: $M = \{(x_1, y_1),\ (x_2, y_3)\}$ ($|M| = 2 < 3$). Đỉnh chưa ghép: `x3` và `y2`.
2. **Bước 2 (tìm đường mở từ `x3`)**:
   - $S = \{x_3\}$, thăm cạnh $(x_3, y_1) \in E_t$ (đã ghép với `x1`) → $T = \{y_1\}$, $S = \{x_3, x_1\}$.
   - Hết cạnh trong $E_t$ nối $S$ sang $Y \setminus T = \{y_2, y_3\}$ → **cập nhật nhãn**!
3. **Bước 3 (tính $\Delta$ và cập nhật nhãn)**:
   - Xét mọi cặp $(s, y) \in \{x_1, x_3\} \times \{y_2, y_3\}$:
     - $(x_1, y_2): 4 + 0 - 1 = 3$
     - $(x_1, y_3): 4 + 0 - 3 = 1$ ← **min**
     - $(x_3, y_2): 3 + 0 - 2 = 1$ ← **min**
     - $(x_3, y_3): 3 + 0 - 2 = 1$ ← **min**
   - Suy ra $\Delta = 1$. Cập nhật: $l'(x_1) = 3,\ l'(x_2) = 5,\ l'(x_3) = 2$; $l'(y_1) = 1,\ l'(y_2) = 0,\ l'(y_3) = 0$.
4. **Bước 4 (tìm đường mở trên $E_t$ mới)**:
   - Cạnh mới thêm vào $E_t$: `(x1, y3)`, `(x3, y2)`, `(x3, y3)`.
   - Xuất hiện ngay đường mở độ dài 1: **`x3 — y2`** (cả 2 đều chưa ghép!).
   - Lật cạnh → $M = \{(x_1, y_1),\ (x_2, y_3),\ (x_3, y_2)\}$ ($|M| = 3$, hoàn hảo!).
5. **Kiểm chứng tối ưu**:
   - Tổng trọng số $M$: $4 + 5 + 2 = \mathbf{11}$.
   - Tổng nhãn đỉnh: $(3 + 5 + 2) + (1 + 0 + 0) = \mathbf{11}$ → bằng đúng cận trên, chắc chắn tối ưu!

---

## 5. Độ phức tạp thời gian & bộ nhớ

| Thuật toán | Thời gian | Bộ nhớ | Ghi chú |
| --- | :---: | :---: | --- |
| Ford–Fulkerson (DFS) | $O(|E| \cdot f^*)$ | $O(|V| + |E|)$ | **Không đa thức**; có thể không dừng với dung lượng vô tỷ |
| Edmonds–Karp (BFS) | $O(|V| \cdot |E|^2)$ | $O(|V|^2)$ (ma trận) / $O(|V| + |E|)$ | Đảm bảo đa thức; chạy tốt với $|V| \le 500$ |
| Hungary (cơ bản / tối ưu `minv`) | $O(n^4)$ / **$O(n^3)$** | $O(n^2)$ | Cài đặt bằng mảng `minv[]`, `way[]` đạt chuẩn $O(n^3)$ |

---

## 6. Trường hợp đặc biệt & Lỗi thường gặp khi thi/code

1. **Quên thêm cung nghịch vào danh sách kề `adj`**: Trong Edmonds–Karp, chỉ thêm `adj[u].push_back(v)` mà quên `adj[v].push_back(u)` khiến BFS **không thể đi qua cung nghịch** → ra kết quả sai (nhỏ hơn Max-Flow)!
2. **Đa cạnh cùng hướng `(u, v)`**: Dùng `cap[u][v] += c;` thay vì `cap[u][v] = c;` (nếu dùng ma trận `cap`), nếu không sẽ ghi đè mất dung lượng cạnh trước.
3. **Mạng nhiều nguồn / nhiều đích**: Tạo 1 **siêu nguồn `S*`** nối tới mọi nguồn với dung lượng $+\infty$ và mọi đích nối tới **siêu đích `T*`** với dung lượng $+\infty$.
4. **Cặp ghép không trọng số trên đồ thị hai phía**: Quy thẳng về Max-Flow! Nối `S* → X` (cap 1), `X → Y` (cap 1), `Y → T*` (cap 1) → Max-Flow = kích thước cặp ghép cực đại.
5. **Đồ thị không cân bằng ($|X| \ne |Y|$) hoặc tìm cặp ghép nhỏ nhất trong Hungary**: Bổ sung đỉnh giả (cạnh trọng số `0`) cho tới khi $|X| = |Y| = n$; muốn tìm **min weight** thì đổi dấu trọng số `W' = -W` (hoặc `M - W`).
6. **Tính sai `Cap(S, T)`**: Chỉ cộng các cung **đi từ $S$ sang $T$**; KHÔNG cộng cung đi ngược từ $T$ về $S$!
7. **Tràn số `int` với dung lượng lớn**: Luôn dùng `long long` cho `cap`, `pushed`, `maxFlow`, và nhãn `u, v, minv` của Hungary.

---

## 7. ⚠️ Cảnh báo lỗi trong slide gốc

> [!WARNING]
> **Toàn bộ lỗi in ấn / giả mã phát hiện trong W12 (`week12-chap5-MaxFlow-max-matching-Hungarian.pdf`)**:
> - **W12 s7**: Luật cân bằng luồng ghi nhầm $\sum_{e \in E^+(e)} f(e)$ (đúng là $E^+(v)$), và giá trị luồng ghi nhầm $\sum_{e \in E^+(t)} f(e)$ (đúng là $E^-(t)$ — tập cung **vào** đỉnh thu `t`).
> - **W12 s9–s10**: Định nghĩa khả năng thông qua lát cắt `Cap(S, T)` ghi nhầm tổng **$f(u, v)$** thay vì **$c(u, v)$** (cần lưu ý phần số liệu ví dụ trên chính slide 9–10 vẫn cộng đúng `c(u, v)` là `10+5+15=30` và `28`).
> - **W12 s17** (`Augment`): Dòng xử lý cạnh nghịch ghi nhầm `f(eR) <- f(e) - b` *(sai!)*. Đúng phải giảm luồng trên **chính cung thuận gốc `e`**: **`f(e) <- f(e) - b`**.
> - **W12 s23–s24**: Điều kiện hai tập đỉnh rời nhau của đồ thị hai phía ghi nhầm **`S ∪ T = ∅`** (s23) và **`X ∪ Y = ∅`** (s24); đúng phải là giao bằng rỗng: **`S ∩ T = ∅`** và **`X ∩ Y = ∅`**.
> - **W12 s26**: Văn bản mô tả khởi tạo nhãn ghi *"gán giá trị trọng số của cạnh này có đỉnh"* khá mơ hồ — đúng chuẩn là: với $x \in X$ gán $l(x) = \max_y w(x, y)$, còn với $y \in Y$ gán **$l(y) = 0$** (nếu gán max cho cả hai phía sẽ mất tính khả thi/không có cạnh đẳng thức cần thiết khi $w > 0$).
> - **W12 s27**: Đã đối chiếu ảnh gốc `img-ttud-w12-flow-s27.png` — công thức $\Delta$ và $l'(v)$ trên slide này **hoàn toàn chính xác**.

---

## 8. Tóm tắt nhanh trước khi thi (Cheat sheet)

| Khái niệm / Thuật toán | Công thức / Quy tắc chốt |
| --- | --- |
| **Max-Flow Min-Cut** | `f` cực đại $\iff$ không còn đường tăng trên $G_f$ $\iff \exists (S,T): \text{val}(f) = \text{Cap}(S,T)$ |
| **Đồ thị phần dư $G_f$** | Cung thuận: $c_f(e) = c(e) - f(e)$ · Cung nghịch: $c_f(e^R) = f(e)$ |
| **Tăng luồng** | `cap[u][v] -= b; cap[v][u] += b;` (dùng `+=` trên cung nghịch!) |
| **Đọc Min-Cut** | $S$ = đỉnh tới được từ `s` qua `cap > 0`; cắt là các cạnh gốc `S → T` |
| **Edmonds–Karp** | BFS tìm đường tăng ít cạnh nhất → **$O(|V| \cdot |E|^2)$** |
| **Ví dụ Zwick** | Dung lượng vô tỷ ($\phi = (\sqrt{5}-1)/2$) → Ford–Fulkerson có thể **không dừng** |
| **Hungary** | Khởi tạo `l(x)=max w, l(y)=0` · $\Delta = \min_{s \in S, y \notin T}(l(s)+l(y)-w(s,y))$ · `S` trừ $\Delta$, `T` cộng $\Delta$ · **$O(n^3)$** |

---

## Ghi chú hiệu đính

Bản gốc do Antigravity soạn từ slide; Claude đối chiếu lại với slide, biên dịch và chạy thử mã C++.

- Thêm thuật toán Kuhn cho cặp ghép không trọng số.
- Ghi đúng cách slide nêu số bước lặp của Ford–Fulkerson.
