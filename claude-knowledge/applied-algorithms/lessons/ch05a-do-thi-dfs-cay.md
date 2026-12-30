# Chương 5a: Đồ thị — DFS, Cầu, Khớp, SCC & Thuật toán trên cây


---

## 1. Tổng quan & Mục tiêu học

Chương 5a mở rộng **Tìm kiếm theo chiều sâu (DFS)** từ một kỹ thuật duyệt đồ thị đơn giản thành công cụ mạnh mẽ giải quyết 5 bài toán kinh điển của đồ thị và cây trong thời gian **tuyến tính** $O(|V| + |E|)$:

1. **Phân loại cạnh trên cây DFS** (Tree, Back, Forward, Cross) và phát hiện chu trình.
2. **Tìm cạnh cầu (Bridges)** trên đồ thị vô hướng bằng mảng `Num` và `Low`.
3. **Tìm đỉnh khớp (Articulation Points / Cut Vertices)** trên đồ thị vô hướng.
4. **Tìm thành phần liên thông mạnh (SCC)** trên đồ thị có hướng bằng **thuật toán Tarjan**.
5. **Hai bài toán trên cây**: Đường đi dài nhất (**Tree Diameter** — 2 lần DFS) và Tổng đường đi từ mọi đỉnh đến mỗi đỉnh (**Rerooting DP** — `DFS1` + `DFS2`).

**Mục tiêu sau khi học xong:**
- Phân biệt chính xác 4 loại cạnh DFS dựa trên khoảng thời gian `[tin[u], tout[u]]`.
- Giải thích được bằng trực giác vì sao điều kiện **cầu** là `Low[v] > Num[u]` (dấu `>` chặt), còn **khớp** (không phải gốc) là `Low[v] >= Num[u]`, và gốc DFS cần `child >= 2`.
- Tự code không lỗi các hàm `dfs` (cầu/khớp), `tarjan` (SCC có mảng `inStack`), `treeDiameter`, `rerootingDP` bằng C++ mà không nhầm biến `u`/`v`.
- Nhận diện và tránh toàn bộ lỗi giả mã trong slide gốc W10–W11.

---

## 2. Lý thuyết cốt lõi & Giải thích trực quan

### 2.1. Tìm kiếm theo chiều sâu (DFS) & 4 loại cạnh trên cây DFS

DFS duyệt theo cơ chế **vào sau ra trước (LIFO)** bằng đệ quy hoặc ngăn xếp (`stack`). Khi thăm một đỉnh chưa thăm `u`, ta đi sâu hết mức có thể theo một nhánh rồi mới quay lui. Vết các cạnh lần đầu đưa ta đến đỉnh mới tạo thành **cây khung DFS** (hoặc **rừng DFS** nếu đồ thị không liên thông).

Nếu ghi lại thời điểm bắt đầu thăm `tin[u]` (hay `Num[u]`) và thời điểm kết thúc thăm `tout[u]` của mỗi đỉnh `u`, thì với mọi đỉnh `u` và `v`: `v` nằm trong cây con gốc `u` $\iff$ `tin[u] <= tin[v]` và `tout[v] <= tout[u]`.

![Phân loại 4 loại cạnh trong DFS (Đồ thị có hướng)](../../../antigravity-knowledge/web-data/diagrams/svg-ttud-dfs-edge-types.svg)

| Loại cạnh `(u, v)` | Định nghĩa | Điều kiện theo `[tin, tout]` | Có ở đồ thị vô hướng? | Ý nghĩa |
| --- | --- | --- | :---: | --- |
| **Cạnh cây** (*Tree Edge*) | Đi từ `u` đến đỉnh `v` chưa thăm | `v` chưa thăm khi xét `(u, v)` | Có | Tạo thành cây DFS |
| **Cạnh ngược** (*Back Edge*) | Đi từ con cháu `u` lên tổ tiên `v` | `tin[v] < tin[u]` và `v` đang mở (chưa `tout`) | Có (trừ cạnh về cha trực tiếp) | Tồn tại $\iff$ đồ thị có **chu trình** |
| **Cạnh xuôi** (*Forward Edge*) | Đi từ tổ tiên `u` xuống con cháu `v` không trực tiếp | `tin[u] < tin[v]` và `v` đã đóng | Không (bị xếp vào Back Edge khi nhìn ngược lại) | Không tạo chu trình mới |
| **Cạnh vòng** (*Cross Edge*) | Nối 2 đỉnh không có quan hệ tổ tiên–con cháu | `tout[v] < tin[u]` (đã đóng hoàn toàn) | Không | Có thể nối từ SCC này sang SCC khác |

> [!TIP]
> **Ghi nhớ nhanh**: Trên **đồ thị vô hướng**, sau khi bỏ qua cạnh đi ngược về cha trực tiếp `p`, mọi cạnh đã thăm còn lại đều là **cạnh ngược** (không bao giờ có cạnh xuôi hay cạnh vòng!). Trên **đồ thị có hướng**, cần phân biệt rõ cạnh ngược (đỉnh đích **còn trên stack**) với cạnh vòng sang nhánh/SCC đã đóng.

### 2.2. Cấu trúc `Num[u]` và `Low[u]`

Với mỗi đỉnh `u` trên cây DFS:
- **`Num[u]`**: thứ tự thăm đỉnh `u` lần đầu tiên (tăng dần `1, 2, ..., |V|`).
- **`Low[u]`**: giá trị `Num` **nhỏ nhất** có thể chạm tới khi xuất phát từ `u`, đi xuống **0 hoặc nhiều cạnh cây** trong cây con gốc `u`, rồi đi **tối đa 1 cạnh ngược** (không đi ngược lại cạnh nối lên cha trực tiếp `p` trong đồ thị vô hướng).

Công thức đệ quy chính xác:

$$\text{Low}[u] = \min \begin{cases} \text{Num}[u] \\ \text{Low}[v] & \text{với mọi cạnh cây } (u, v) \\ \text{Num}[w] & \text{với mọi cạnh ngược } (u, w) \end{cases}$$

**Vì sao cạnh ngược dùng `Num[w]` mà KHÔNG dùng `Low[w]`?**
- Với **cầu** và **Tarjan SCC**: dùng `Num[w]` hay `Low[w]` đều cho kết quả đúng (với SCC phải có `inStack[w]`), nhưng…
- Với **đỉnh khớp**: nếu dùng `Low[w]` trên cạnh ngược `(u, w)`, ta có thể "nhảy" tiếp lên **tổ tiên cao hơn `w` thông qua một nhánh khác đi qua `w`**, làm `Low[u]` nhỏ giả tạo! Lúc đó nếu xóa `w` đi, nhánh `u` không còn đường lên trên nữa nhưng `Low` vẫn báo nhỏ hơn `Num[w]` → **bỏ sót đỉnh khớp**! Vì vậy **luôn dùng `Num[w]` cho cạnh ngược**.

### 2.3. Cạnh cầu (Bridges) & Đỉnh khớp (Articulation Points)

Xét đồ thị **vô hướng**:

1. **Cạnh cầu (*Bridge*)**: Cạnh $e = (u, v)$ mà khi xóa $e$ thì số thành phần liên thông (TPLT) của đồ thị tăng lên.
   - Chỉ có thể là **cạnh cây** (vì cạnh ngược nằm trong chu trình, xóa đi vẫn còn đường theo cây).
   - Xét cạnh cây $(u, v)$ với `v` là con trực tiếp của `u`: xóa $(u, v)$ sẽ tách cây con `v` khỏi phần còn lại $\iff$ không có cạnh ngược nào từ cây con `v` quay ngược lên `u` hoặc tổ tiên của `u`.
   - **Điều kiện**:
     $$\text{Low}[v] > \text{Num}[u]$$
   - Nếu `Low[v] == Num[u]`, tức là từ cây con `v` vẫn có cạnh ngược quay về `u` → vẫn còn chu trình đi qua $(u, v)$ → **không phải cầu**.

2. **Đỉnh khớp (*Articulation Point / Cut Vertex*)**: Đỉnh $u$ mà khi xóa $u$ cùng toàn bộ cạnh liên thuộc thì số TPLT của đồ thị tăng lên.
   - **Trường hợp 1 (`u` KHÔNG phải gốc cây DFS)**: `u` là khớp $\iff$ tồn tại ít nhất 1 con trực tiếp `v` của `u` trên cây DFS sao cho:
     $$\text{Low}[v] \ge \text{Num}[u]$$
     *Trực giác*: khác với cầu, nếu từ cây con `v` có cạnh ngược chỉ quay về được **đúng `u`** (`Low[v] == Num[u]`), khi ta **xóa đỉnh `u`** thì cả cạnh ngược đó cũng biến mất theo → cây con `v` vẫn bị cô lập! Do đó dấu phải là **`>=`**.
   - **Trường hợp 2 (`u` LÀ gốc cây DFS)**: `u` là khớp $\iff$ `u` có **ít nhất 2 con trực tiếp** trên cây DFS (`child >= 2`).
     *Trực giác*: trong đồ thị vô hướng không có cạnh vòng giữa 2 cây con khác nhau của gốc `u`; nếu gốc có từ 2 cây con trở lên, xóa gốc sẽ tách chúng thành ít nhất 2 TPLT rời nhau. Ngược lại nếu gốc chỉ có 1 con, xóa gốc vẫn để lại 1 cây con liên thông.

### 2.4. Thành phần liên thông mạnh (SCC) — Thuật toán Tarjan

Trên **đồ thị có hướng**, một **thành phần liên thông mạnh (SCC)** là tập con **tối đa** các đỉnh sao cho giữa 2 đỉnh bất kỳ $u, v$ trong tập đều có cả đường đi $u \to v$ và $v \to u$.

**Ý tưởng Tarjan**:
- Mọi SCC tương ứng với một cây con liên thông trên rừng DFS, có duy nhất 1 đỉnh được thăm sớm nhất gọi là **gốc (root)** của SCC đó.
- Ta duy trì ngăn xếp `S` chứa các đỉnh **đã thăm nhưng chưa được gán vào SCC nào đã đóng**, cùng mảng đánh dấu `inStack[u]`.
- Khi xét cạnh có hướng `u -> v`:
  - Nếu `v` chưa thăm: gọi đệ quy `tarjan(v)`, sau đó `Low[u] = min(Low[u], Low[v])`.
  - Nếu `v` đã thăm **VÀ `inStack[v] == true`**: `v` vẫn nằm trên nhánh/SCC hiện tại → `Low[u] = min(Low[u], Num[v])`.
  - Nếu `v` đã thăm và `inStack[v] == false`: `(u, v)` là cạnh vòng sang SCC **đã đóng** → **bỏ qua**!
- Khi duyệt xong mọi đỉnh kề của `u`, nếu **`Num[u] == Low[u]`**: không có đỉnh nào trong cây con gốc `u` quay lên được tổ tiên của `u` → `u` chính là gốc của 1 SCC! Pop liên tục từ `S` (và đặt `inStack = false`) cho đến khi pop ra đúng `u`.

### 2.5. Đường đi dài nhất trên cây (Tree Diameter — W11 s5–s7)

Cho cây $T = (V, E)$ có trọng số cạnh **không âm** $w(u, v) \ge 0$. Đường đi đơn có tổng trọng số lớn nhất trên $T$ gọi là **đường kính** (*diameter*) của cây.

**Định lý nền tảng**: Với mọi đỉnh xuất phát bất kỳ $s \in V$, đỉnh $x$ cách xa $s$ nhất **luôn là một đầu mút** của ít nhất một đường kính trên cây $T$.
- *Chứng minh ngắn bằng phản chứng*: Giả sử đường kính là $a - b$ và $x$ không là đầu mút nào (cũng không cho đường đi cùng độ dài). Xét đường đi $s \to x$ và $a \to b$; vì $T$ là cây, hoặc hai đường không giao nhau (có 1 cạnh cầu nối), hoặc giao tại đoạn $p - q$. Dùng bất đẳng thức độ dài sẽ thấy thay một nửa của $a - b$ bằng nửa về phía $x$ tạo ra đường đi dài hơn $d(a, b)$ — mâu thuẫn!

Do đó chỉ cần **2 lần DFS**:
1. Chọn `s` bất kỳ, chạy `DFS(s)` tìm đỉnh `x` có `d[x]` lớn nhất.
2. Chạy `DFS(x)` tìm đỉnh `y` có `d[y]` lớn nhất.
3. Độ dài đường kính là `d[y]`, và đường đi duy nhất `x -> y` là đường đi dài nhất.

### 2.6. Tổng đường đi trên cây — Rerooting DP (W11 s8–s13)

Cho cây $T = (V, E)$ gồm $n$ đỉnh, cạnh $(u, v)$ có trọng số $w(u, v)$. Ký hiệu $c(v, u)$ là độ dài đường đi duy nhất giữa $v$ và $u$. Cần tính với **mọi** đỉnh $u \in V$:

$$f(u) = \sum_{v \in V} c(v, u)$$

Nếu chạy DFS từ từng đỉnh thì mất $O(n^2)$. Kỹ thuật **Rerooting DP (chuyển gốc)** giải trong $O(n)$ nhờ 2 pha:

Chọn đỉnh `1` làm gốc. Định nghĩa:
- $N(u)$: số đỉnh trong cây con gốc `u` (tính cả `u`).
- $d(u)$: tổng khoảng cách từ mọi đỉnh trong cây con gốc `u` đến `u`.

**Pha 1 (`DFS1` — từ dưới lên / bottom-up):**
Với mỗi con trực tiếp `v` của `u`:
- Mỗi đỉnh trong cây con `v` (có $N(v)$ đỉnh) khi đi lên `u` phải đi thêm cạnh $(v, u)$ có trọng số $w(u, v)$.
- Do đó đóng góp của cây con `v` vào $d(u)$ là $d(v) + N(v) \cdot w(u, v)$:
  $$d(u) \mathrel{+}= d(v) + N(v) \cdot w(u, v), \qquad N(u) \mathrel{+}= N(v)$$

**Pha 2 (`DFS2` — từ trên xuống / top-down, chuyển gốc từ `u` sang con `v`):**
- Tại gốc: $f(1) = d(1)$.
- Khi biết $f(u)$, ta tách cây thành 2 phần quanh cạnh $(u, v)$:
  - *Phần ngoài cây con `v`* (gồm $n - N(v)$ đỉnh): tổng khoảng cách đến `u` là:
    $$F = f(u) - \big(d(v) + N(v) \cdot w(u, v)\big)$$
  - *Chuyển đích từ `u` sang `v`*: mọi đỉnh ngoài cây con `v` phải đi **thêm** $w(u, v)$:
    $$f(v) = F + d(v) + (n - N(v)) \cdot w(u, v)$$
- **Dạng rút gọn cực đẹp** (thay `F` vào và triệt tiêu `d(v)`):
  $$f(v) = f(u) + (n - 2N(v)) \cdot w(u, v)$$
  *Trực giác*: Khi dời gốc qua cạnh $(u, v)$, có $N(v)$ đỉnh (trong cây con `v`) **gần hơn** $w(u, v)$ và $n - N(v)$ đỉnh (ngoài cây con `v`) **xa hơn** $w(u, v)$. Chênh lệch đúng bằng $(n - 2N(v)) \cdot w(u, v)$!

---

## 3. Các bước thực hiện & Mã giả / Code C++ mẫu sạch

### 3.1. Tìm cạnh cầu & đỉnh khớp (đồ thị vô hướng — xử lý đúng đa cạnh)

```cpp
#include <bits/stdc++.h>
using namespace std;

const int MAXN = 200005;
int n, m, curNum = 0;
vector<pair<int, int>> adj[MAXN]; // {đỉnh kề v, id cạnh}
int Num[MAXN], Low[MAXN];
bool isJoint[MAXN];
vector<pair<int, int>> bridges;

void dfs(int u, int parentEdgeId) {
    Num[u] = Low[u] = ++curNum;
    int children = 0; // số con trực tiếp trên cây DFS

    for (auto [v, eid] : adj[u]) {
        if (eid == parentEdgeId) continue; // bỏ đúng cạnh cha (an toàn cả khi có đa cạnh!)
        if (Num[v] == 0) {
            children++;
            dfs(v, eid);
            Low[u] = min(Low[u], Low[v]);

            // Điều kiện cạnh cầu: dấu > chặt
            if (Low[v] > Num[u]) {
                bridges.push_back({u, v});
            }
            // Điều kiện đỉnh khớp (u không là gốc): dấu >=
            if (parentEdgeId != -1 && Low[v] >= Num[u]) {
                isJoint[u] = true;
            }
        } else {
            // Cạnh ngược: LUÔN cập nhật theo Num[v], KHÔNG dùng Low[v]
            Low[u] = min(Low[u], Num[v]);
        }
    }
    // Điều kiện đỉnh khớp nếu u là gốc cây DFS
    if (parentEdgeId == -1 && children >= 2) {
        isJoint[u] = true;
    }
}

void runBridgesAndJoints() {
    for (int i = 1; i <= n; i++) {
        if (Num[i] == 0) dfs(i, -1); // duyệt hết mọi TPLT (đồ thị có thể không liên thông)
    }
}
```

### 3.2. Thành phần liên thông mạnh (SCC) — Thuật toán Tarjan (đồ thị có hướng)

```cpp
#include <bits/stdc++.h>
using namespace std;

const int MAXN = 200005;
int n, m, curNum = 0, sccCount = 0;
vector<int> adj[MAXN];
int Num[MAXN], Low[MAXN], compId[MAXN];
bool inStack[MAXN];
stack<int> st;

void tarjan(int u) {
    Num[u] = Low[u] = ++curNum;
    st.push(u);
    inStack[u] = true;

    for (int v : adj[u]) {
        if (Num[v] == 0) {
            tarjan(v);
            Low[u] = min(Low[u], Low[v]);
        } else if (inStack[v]) {
            // Chỉ cập nhật nếu v vẫn còn trên stack (cạnh ngược trong nhánh hiện tại)
            Low[u] = min(Low[u], Num[v]);
        }
    }

    // u là gốc của một SCC
    if (Num[u] == Low[u]) {
        sccCount++;
        while (true) {
            int v = st.top();
            st.pop();
            inStack[v] = false;
            compId[v] = sccCount;
            if (v == u) break;
        }
    }
}

void runTarjan() {
    for (int i = 1; i <= n; i++) {
        if (Num[i] == 0) tarjan(i);
    }
}
```

### 3.3. Đường đi dài nhất trên cây (2 lần DFS)

```cpp
#include <bits/stdc++.h>
using namespace std;

const int MAXN = 200005;
int n;
vector<pair<int, long long>> adj[MAXN];
long long distArr[MAXN];
int parentArr[MAXN];

int dfsFar(int start) {
    fill(distArr + 1, distArr + n + 1, -1);
    fill(parentArr + 1, parentArr + n + 1, 0);
    int far = start;
    distArr[start] = 0; // QUAN TRỌNG: nhớ gán dist[start] = 0!

    function<void(int)> go = [&](int u) {
        if (distArr[u] > distArr[far]) far = u;
        for (auto [v, w] : adj[u]) {
            if (distArr[v] == -1) {
                distArr[v] = distArr[u] + w;
                parentArr[v] = u;
                go(v);
            }
        }
    };
    go(start);
    return far;
}

// Trả về {độ dài đường kính, {đỉnh đầu x, đỉnh cuối y}}
pair<long long, pair<int, int>> treeDiameter() {
    int x = dfsFar(1);
    int y = dfsFar(x);
    return {distArr[y], {x, y}};
}
```

### 3.4. Tổng đường đi trên cây (Rerooting DP)

```cpp
#include <bits/stdc++.h>
using namespace std;

const int MAXN = 200005;
int n;
vector<pair<int, long long>> adj[MAXN];
long long subSize[MAXN], downSum[MAXN], totalSum[MAXN];

void dfs1(int u, int p) {
    subSize[u] = 1;
    downSum[u] = 0;
    for (auto [v, w] : adj[u]) {
        if (v == p) continue;
        dfs1(v, u);
        downSum[u] += downSum[v] + subSize[v] * w;
        subSize[u] += subSize[v];
    }
}

void dfs2(int u, int p) {
    for (auto [v, w] : adj[u]) {
        if (v == p) continue;
        // Công thức đầy đủ:
        // long long F = totalSum[u] - (downSum[v] + subSize[v] * w);
        // totalSum[v] = F + downSum[v] + (n - subSize[v]) * w;
        // Dạng rút gọn tương đương:
        totalSum[v] = totalSum[u] + (n - 2 * subSize[v]) * w;
        dfs2(v, u);
    }
}

void solveRerooting() {
    dfs1(1, 0);
    totalSum[1] = downSum[1];
    dfs2(1, 0);
}
```

---

### 3.5. Phần bổ trợ: BFS, DSU, Kruskal, Dijkstra

> Slide chỉ **nêu tên** các nội dung này trong danh sách chủ đề (W1 s6) và ví dụ tham lam (W6 s5), không có slide riêng. Mã dưới đây là phần bổ sung để đủ công cụ làm bài.

```cpp
#include <bits/stdc++.h>
using namespace std;

// BFS: số cạnh ít nhất từ s, O(|V| + |E|)
vector<int> bfsDist(int n, const vector<vector<int>>& g, int s) {
    vector<int> d(n + 1, -1);
    queue<int> q;
    d[s] = 0; q.push(s);
    while (!q.empty()) {
        int u = q.front(); q.pop();
        for (int v : g[u]) if (d[v] == -1) { d[v] = d[u] + 1; q.push(v); }
    }
    return d;
}

// DSU (các tập rời nhau): nén đường đi + gộp theo kích thước
struct DSU {
    vector<int> p, sz;
    DSU(int n) : p(n + 1), sz(n + 1, 1) { iota(p.begin(), p.end(), 0); }
    int find(int x) { return p[x] == x ? x : p[x] = find(p[x]); }
    bool unite(int a, int b) {
        a = find(a); b = find(b);
        if (a == b) return false;         // đã cùng tập -> thêm cạnh này sẽ tạo chu trình
        if (sz[a] < sz[b]) swap(a, b);
        p[b] = a; sz[a] += sz[b];
        return true;
    }
};

// Kruskal: xét cạnh theo trọng số TĂNG DẦN (W6 s5 ghi nhầm giảm dần); trả -1 nếu không liên thông
long long kruskal(int n, vector<array<long long, 3>> e) { // {w, u, v}
    sort(e.begin(), e.end());
    DSU d(n);
    long long total = 0; int cnt = 0;
    for (auto [w, u, v] : e) if (d.unite(u, v)) { total += w; cnt++; }
    return cnt == n - 1 ? total : -1;
}

// Dijkstra: chỉ đúng khi mọi trọng số KHÔNG ÂM, O((|V| + |E|) log |V|)
vector<long long> dijkstra(int n, const vector<vector<pair<int, long long>>>& g, int s) {
    vector<long long> d(n + 1, LLONG_MAX);
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> pq; // min-heap
    d[s] = 0; pq.push({0, s});
    while (!pq.empty()) {
        auto [du, u] = pq.top(); pq.pop();
        if (du != d[u]) continue;          // bản ghi cũ
        for (auto [v, w] : g[u])
            if (du + w < d[v]) { d[v] = du + w; pq.push({d[v], v}); }
    }
    return d; // LLONG_MAX nghĩa là không tới được
}
```

---

## 4. Ví dụ minh họa chạy tay từng bước

### Ví dụ A: Tìm cầu & đỉnh khớp (đồ thị vô hướng)

Cho đồ thị vô hướng 7 đỉnh `1..7`, 8 cạnh: `(1,2), (2,3), (3,1), (2,4), (4,5), (5,6), (6,4), (4,7)`. Danh sách kề sắp tăng dần. Gọi `dfs(1, -1)`:

| Bước | Sự kiện DFS | `u` | `Num[u]` | `Low[u]` trước | Hành động / Cập nhật | `Low[u]` sau | Kết luận |
| ---: | --- | :---: | :---: | :---: | --- | :---: | --- |
| 1 | Thăm `1` (gốc) | 1 | 1 | 1 | đi `2` | — | `child[1] = 1` |
| 2 | Thăm `2` | 2 | 2 | 2 | đi `3` | — | — |
| 3 | Thăm `3` | 3 | 3 | 3 | gặp cạnh ngược `(3,1)` (`Num[1]=1`) | `min(3,1)=1` | Xong `3` |
| 4 | Về `2` từ `3` | 2 | 2 | 2 | `Low[2]=min(2,Low[3]=1)` | **1** | `1>2` (S), `1>=2` (S) |
| 5 | Từ `2` đi `4` | 4 | 4 | 4 | đi `5` | — | — |
| 6 | Thăm `5` | 5 | 5 | 5 | đi `6` | — | — |
| 7 | Thăm `6` | 6 | 6 | 6 | gặp cạnh ngược `(6,4)` (`Num[4]=4`) | `min(6,4)=4` | Xong `6` |
| 8 | Về `5` từ `6` | 5 | 5 | 5 | `Low[5]=min(5,Low[6]=4)` | **4** | `4>5` (S), `4>=5` (S) |
| 9 | Về `4` từ `5` | 4 | 4 | 4 | `Low[4]=min(4,Low[5]=4)` | **4** | `4>4` (S), **`4>=4` → `4` là khớp** |
| 10 | Từ `4` đi `7` | 7 | 7 | 7 | đỉnh lá, xong `7` | 7 | — |
| 11 | Về `4` từ `7` | 4 | 4 | 4 | `Low[4]=min(4,Low[7]=7)` | **4** | **`7>4` → `(4,7)` là cầu**, `4` là khớp |
| 12 | Về `2` từ `4` | 2 | 2 | 1 | `Low[2]=min(1,Low[4]=4)` | **1** | **`4>2` → `(2,4)` là cầu**, **`4>=2` → `2` là khớp** |
| 13 | Về `1` từ `2` | 1 | 1 | 1 | `Low[1]=min(1,Low[2]=1)` | **1** | Gốc `1` có `child=1 < 2` → **không khớp** |

- **Kết quả**: **2 cạnh cầu**: `(2, 4)` và `(4, 7)`. **2 đỉnh khớp**: `2` và `4`.

### Ví dụ B: Tarjan SCC (đồ thị có hướng có cạnh vòng sang SCC đã đóng)

Cho đồ thị có hướng 5 đỉnh `1..5`, cạnh: `1→2, 2→3, 3→1, 2→4, 3→4, 4→5, 5→4`. Gọi `tarjan(1)`:

| Bước | Sự kiện | `u` | `(Num, Low)` | Stack `S` (đáy→đỉnh) | Ghi chú |
| ---: | --- | :---: | :---: | --- | --- |
| 1 | Thăm `1→2→3` | 3 | `(3, 3)` | `[1, 2, 3]` | `inStack = {1,2,3}` |
| 2 | Xét `3→1` | 3 | `(3, 1)` | `[1, 2, 3]` | `1 ∈ S` → cạnh ngược, `Low[3] = min(3, Num[1]=1) = 1` |
| 3 | Thăm `3→4→5` | 5 | `(5, 5)` | `[1, 2, 3, 4, 5]` | `inStack = {1,2,3,4,5}` |
| 4 | Xét `5→4` | 5 | `(5, 4)` | `[1, 2, 3, 4, 5]` | `4 ∈ S` → cạnh ngược, `Low[5] = min(5, Num[4]=4) = 4` |
| 5 | Về `4` từ `5` | 4 | `(4, 4)` | `[1, 2, 3, 4, 5]` | `Num[4]==Low[4]==4` → **Pop SCC #1 = `{5, 4}`** |
| 6 | Về `3` từ `4` | 3 | `(3, 1)` | `[1, 2, 3]` | `Low[3] = min(1, 4) = 1` |
| 7 | Về `2` từ `3` | 2 | `(2, 1)` | `[1, 2, 3]` | `Low[2] = min(2, 1) = 1` |
| 8 | Xét `2→4` | 2 | `(2, 1)` | `[1, 2, 3]` | **`inStack[4] == false` → BỎ QUA** (cạnh vòng sang SCC #1!) |
| 9 | Về `1` từ `2` | 1 | `(1, 1)` | `[1, 2, 3]` | `Num[1]==Low[1]==1` → **Pop SCC #2 = `{3, 2, 1}`** |

- **Kết quả**: 2 SCC là `{4, 5}` và `{1, 2, 3}`. (Ở ví dụ này thiếu `inStack` vẫn may mắn đúng vì `Num[4] > Low[2]`. Phản ví dụ thật: cạnh `1→2, 1→3, 3→2`. Đỉnh `2` đóng trước với `Num = 2`; đến `3` có `Num = 3`, nếu không kiểm tra `inStack[2]` thì `Low[3] = 2 ≠ Num[3]`, đỉnh `3` không được nhận là gốc SCC và bị gộp nhầm với `1`.)

### Ví dụ C: Tổng đường đi trên cây (Rerooting DP)

Cây `n = 4` đỉnh, các cạnh: `(1, 2, w=3)`, `(1, 3, w=2)`, `(2, 4, w=4)`. Chọn gốc `1`:

**Pha 1 (`DFS1`, dưới lên):**

| Đỉnh `u` | Các con `v` | `subSize[u]` | `downSum[u]` |
| :---: | --- | :---: | --- |
| `4` | (lá) | `1` | `0` |
| `2` | `4` (`w=4`) | `1 + 1 = 2` | `0 + 1·4 = 4` |
| `3` | (lá) | `1` | `0` |
| `1` | `2` (`w=3`), `3` (`w=2`) | `1 + 2 + 1 = 4` | `(4 + 2·3) + (0 + 1·2) = 10 + 2 = 12` |

**Pha 2 (`DFS2`, trên xuống — `totalSum[1] = downSum[1] = 12`):**

| Cạnh chuyển gốc `u → v` (`w`) | `F = f(u) - (d(v) + N(v)·w)` | `f(v) = F + d(v) + (n - N(v))·w` | Kiểm tra nhanh `f(u) + (n - 2N(v))·w` | Kiểm chứng cộng tay |
| --- | :---: | :---: | :---: | :---: |
| `1 → 2` (`w=3`) | `12 - (4 + 2·3) = 2` | `2 + 4 + (4-2)·3 = 12` | `12 + (4-4)·3 = 12` | `3 + 5 + 4 = 12` ✓ |
| `2 → 4` (`w=4`) | `12 - (0 + 1·4) = 8` | `8 + 0 + (4-1)·4 = 20` | `12 + (4-2)·4 = 20` | `4 + 7 + 9 = 20` ✓ |
| `1 → 3` (`w=2`) | `12 - (0 + 1·2) = 10` | `10 + 0 + (4-1)·2 = 16` | `12 + (4-2)·2 = 16` | `2 + 5 + 9 = 16` ✓ |

---

### Ví dụ D: Bảng `Num`/`Low` trên slide W10 s37, s48 (đồ thị có hướng, 11 đỉnh)

Cung: `1→2, 2→3, 3→1, 3→4, 4→6, 6→5, 6→7, 6→9, 7→9, 7→10, 9→4, 5→8, 8→11, 11→5` (đọc từ hình; tại đỉnh `6` xét `5` trước rồi mới đến `7`).

| `i` | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `Num[i]` | 1 | 2 | 3 | 4 | 6 | 5 | 9 | 7 | 10 | 11 | 8 |
| `Low[i]` | 1 | 1 | 1 | 4 | 6 | 4 | 4 | 6 | 4 | 11 | 6 |

Các đỉnh có `Num = Low` là `1, 4, 5, 10`, nên có **4 SCC**: `{1,2,3}`, `{4,6,7,9}`, `{5,8,11}`, `{10}`.

---

## 5. Độ phức tạp thời gian & bộ nhớ

| Thuật toán | Thời gian | Bộ nhớ | Ghi chú |
| --- | :---: | :---: | --- |
| DFS cơ bản (danh sách kề) | $O(|V| + |E|)$ | $O(|V| + |E|)$ | Ma trận kề sẽ là $O(|V|^2)$ |
| Cầu & Đỉnh khớp | $O(|V| + |E|)$ | $O(|V| + |E|)$ | Một lần DFS duy nhất |
| Tarjan SCC | $O(|V| + |E|)$ | $O(|V| + |E|)$ | Mỗi đỉnh push/pop stack đúng 1 lần |
| Tree Diameter (2 DFS) | $O(|V|)$ | $O(|V|)$ | Vì trên cây $|E| = |V| - 1$ |
| Rerooting DP (`DFS1` + `DFS2`) | $O(|V|)$ | $O(|V|)$ | Dùng `long long` cho tổng khoảng cách |

---

## 6. Trường hợp đặc biệt & Lỗi thường gặp khi thi/code

1. **Đồ thị không liên thông**: Luôn bọc vòng lặp `for (int i = 1; i <= n; i++) if (Num[i] == 0) dfs(i, -1);`, không chỉ gọi `dfs(1)`.
2. **Đa cạnh (cạnh song song) khi tìm cầu**: Nếu có 2 cạnh song song nối `(u, v)`, **không cạnh nào là cầu**. Nếu bỏ qua theo đỉnh cha (`if (v == p) continue;`) sẽ bỏ luôn cả cạnh song song thứ 2 và **báo sai là cầu**! Khắc phục: truyền `parentEdgeId`.
3. **Đếm trùng đỉnh khớp**: Một đỉnh `u` có thể thỏa `Low[v] >= Num[u]` với **nhiều con `v` khác nhau** → dùng mảng `bool isJoint[u] = true;` thay vì `cnt++` trực tiếp trong vòng lặp!
4. **Dùng nhầm `Low[v]` cho cạnh ngược**: Phải là `Low[u] = min(Low[u], Num[v])`.
5. **Quên `inStack[v]` trong Tarjan**: Cạnh vòng trỏ tới SCC đã pop có `Num[v]` nhỏ hơn `Num[u]`, nếu không kiểm tra `inStack[v]` sẽ gộp nhầm 2 SCC tách biệt thành 1.
6. **Cây có trọng số âm trong Tree Diameter**: Thuật toán 2 lần DFS **không đúng** nếu tồn tại cạnh âm (khi đó dùng Tree DP tính 2 nhánh dài nhất từ mỗi đỉnh).
7. **Quên gán `d[start] = 0` trong Tree Diameter**: Khi khởi tạo toàn bộ `d[v] = -1`, nếu quên gán `d[start] = 0` thì mọi khoảng cách lệch `-1` và đỉnh `start` có thể bị thăm lại.
8. **Tràn số `int` trong Rerooting DP**: Với $n = 10^5$ và $w = 10^4$, một cây đường thẳng cho $f(1) \approx \frac{n^2}{2} \cdot w \approx 5 \cdot 10^{13}$ → bắt buộc dùng `long long`!
9. **Tràn stack đệ quy (Stack Overflow)**: Khi cây/đồ thị dạng đường thẳng $n \ge 10^5$, đệ quy sâu có thể tràn stack trên máy thi/online judge nếu giới hạn stack nhỏ → cân nhắc cài DFS lặp (stack tự quản) hoặc tăng stack khi test local.

---

## 7. ⚠️ Cảnh báo lỗi trong slide gốc

> [!WARNING]
> **Toàn bộ lỗi in ấn / giả mã phát hiện trong W10 (`week10-chap5-graph-algorithms_DFS.pdf`) và W11 (`week11-chap5-graph-algorithms_sum_path_on_tree.pdf`)**:
> - **W10 s6** (DFS dùng `Stack`): Gán `visited[u] = true` sau khi `pop()`, nhưng lại không kiểm tra `if (visited[u]) continue;` ngay sau `pop()` → một đỉnh có thể được push và xử lý **nhiều lần**.
> - **W10 s38, s42, s45, s49** (`Analyze`, `findBridges`, `findArticulation`, `SCC`): Tất cả đều **đảo nhầm biến `u` và `v`**! Tham số hàm là `(v, p_v)` nhưng dòng cập nhật lại viết `Low[u] = min(Low[u], Low[v])` (cập nhật đỉnh con bằng đỉnh cha thay vì ngược lại), và nhánh `else` (cạnh ngược) viết `Low[v]` thay vì `Num[u]`.
> - **W10 s40–s41**: ghi "một **cạnh xuôi** $(u,v)$ là cầu khi…"; đúng phải là **cạnh cây** (cạnh xuôi theo định nghĩa ở s35 không bao giờ là cầu).
> - **W10 s42** (`findBridges`): Đặt điều kiện `if Low[v] > Num[u]` **bên ngoài** khối `if Num[u] == -1`, làm kiểm tra cả cạnh ngược và đảo chiều `u`/`v`.
> - **W10 s44** (Đỉnh khớp): Phát biểu ghi `Low[v] > Num[u]` *(sai — thiếu dấu `=`)*; sang **s45** mới ghi đúng `>=`, nhưng giả mã s45 còn lỗi ở gốc. Điều kiện `u == p_v and child > 1` hiểu được nếu gọi gốc bằng `findArticulation(r, r)` (cha của gốc là chính nó, và `child > 1` chính là `child >= 2`), song nhánh `else if Low >= Num` vẫn chạy cho gốc chỉ có **1 con**. Với gốc thì `Low[con] >= Num[gốc]` luôn đúng nên gốc luôn bị đánh dấu là khớp. **Đúng**: gốc chỉ xét số con, không xét `Low`.
> - **W10 s47**: Lỗi chính tả nhỏ (*"thành phần liên trong"*, *"đồ thi có việc"* → *"liên thông"*, *"có hướng"*).
> - **W10 s49** (Tarjan SCC): Viết `if u == p_v continue` (**sai hoàn toàn với đồ thị có hướng!** vì `u → v` và `v → u` tạo thành chu trình 2 đỉnh trong cùng 1 SCC) và **thiếu kiểm tra `inStack[u]`** để bỏ qua cạnh vòng sang SCC đã đóng. Ngoài ra khối `if Num[u] == Low[u]` cũng đảo `u`/`v`.
> - **W11 s6** (Tree Diameter): `Init` gán `d[v] = -1` cho mọi đỉnh nhưng **quên gán `d[s] = 0`** trước `DFS(s)` và `d[x] = 0` trước `DFS(x)`.
> - **W11 s10–s11** (Rerooting DP): Phần văn bản ghi nhầm `d(u) = d(u) + N(v)*d(v)` *(sai!)*. Slide **W11 s12** mới ghi đúng công thức `d(u) = d(u) + d(v) + N(v)*w(u,v)`.

*(Tất cả code C++ ở Mục 3 đã được chuẩn hóa đúng và có thể dùng trực tiếp khi ôn thi.)*

---

## 8. Tóm tắt nhanh trước khi thi (Cheat sheet)

| Bài toán | Công thức / Điều kiện vàng | Bẫy cần nhớ |
| --- | --- | --- |
| Cập nhật `Low[u]` | Cạnh cây: `min(Low[u], Low[v])` · Cạnh ngược: `min(Low[u], Num[v])` | Không dùng `Low[v]` cho cạnh ngược |
| **Cạnh cầu** `(u, v)` | `Low[v] > Num[u]` *(chặt)* | Đa cạnh phải check theo `edgeId` |
| **Đỉnh khớp** `u` | Không gốc: `∃ con v: Low[v] >= Num[u]` · Gốc: `child >= 2` | Dùng `bool isJoint[u]` tránh đếm trùng |
| **Tarjan SCC** | `if (!Num[v]) ... else if (inStack[v]) ...` · Gốc SCC: `Num[u] == Low[u]` | Không `if (v == p) continue;` trên đồ thị có hướng |
| **Tree Diameter** | `x = far(1); y = far(x);` → `dist[y]` | Đặt `d[start] = 0`; chỉ dùng cho trọng số $\ge 0$ |
| **Rerooting DP** | `DFS1`: `d[u] += d[v] + N[v]*w` · `DFS2`: `f[v] = f[u] + (n - 2*N[v])*w` | Dùng `long long`; `f[1] = d[1]` |

---

## Ghi chú hiệu đính

Bản gốc do Antigravity soạn từ slide; Claude đối chiếu lại với slide, biên dịch và chạy thử mã C++.

- Sửa khẳng định sai: Tarjan SCC vẫn đúng nếu dùng `Low[w]` thay `Num[w]`; chỉ bài đỉnh khớp mới sai.
- Thay phản ví dụ `inStack` không tồn tại bằng phản ví dụ thật.
- Nêu đúng lỗi ở giả mã đỉnh khớp (W10 s45): gốc có 1 con vẫn bị đánh dấu khớp.
- Thêm BFS, DSU, Kruskal, Dijkstra (bổ trợ) và ví dụ bảng Num/Low của slide.
