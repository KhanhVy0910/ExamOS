## q-ttud-lc-ch05a-01

**Ý tưởng:** mỗi bước đi tốn như nhau nên dùng **BFS**: loang ra từng lớp từ S. Lần đầu chạm T chính là đường ngắn nhất.

**Khoảng cách từ S trên lưới ví dụ**

| | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 1 | **S 0** | 1 | # | | |
| 2 | **1** | 2 | # | | |
| 3 | **2** | # | 6 | # | |
| 4 | **3** | **4** | **5** | **6** | **T 7** |

Đi xuống ba bước rồi sang phải bốn bước, tổng 7.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<string> g(n);
    for (auto &r : g) cin >> r;
    vector<vector<int>> d(n, vector<int>(m, -1));
    queue<pair<int, int>> q;
    int ans = -1;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++) if (g[i][j] == 'S') { d[i][j] = 0; q.push({i, j}); }
    const int dx[] = {-1, 1, 0, 0}, dy[] = {0, 0, -1, 1};
    while (!q.empty()) {
        auto [x, y] = q.front(); q.pop();
        if (g[x][y] == 'T') { ans = d[x][y]; break; }
        for (int k = 0; k < 4; k++) {
            int u = x + dx[k], v = y + dy[k];
            if (u < 0 || v < 0 || u >= n || v >= m || g[u][v] == '#' || d[u][v] >= 0) continue;
            d[u][v] = d[x][y] + 1;               // đánh dấu ngay khi đưa vào hàng đợi
            q.push({u, v});
        }
    }
    cout << ans << "\n";
}
```

**Độ phức tạp:** O(n·m).

> **Dễ nhầm:** đánh dấu đã thăm lúc **lấy ra** thay vì lúc đưa vào. Một ô sẽ vào hàng đợi nhiều lần. Và không dùng DFS ở đây, DFS không cho đường ngắn nhất.

## q-ttud-lc-ch05a-02

**Hai nhận xét**

1. Số thành phần liên thông $C$ bằng số lần phải bắt đầu duyệt mới.
2. Rừng gồm $C$ cây trên $n$ đỉnh có đúng $n-C$ cạnh. Nhiều cạnh hơn thì **có chu trình**.

$$\text{Có chu trình}\iff m>n-C$$

**Ví dụ:** 5 đỉnh, 4 cạnh, một thành phần: $4=5-1$, không có chu trình.

```mermaid
flowchart TB
    1 --- 2
    1 --- 3
    2 --- 4
    3 --- 5
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> g(n + 1);
    for (int i = 0; i < m; i++) {
        int u, v; cin >> u >> v;
        g[u].push_back(v); g[v].push_back(u);
    }
    vector<bool> seen(n + 1, false);
    int comp = 0;
    for (int s = 1; s <= n; s++) {
        if (seen[s]) continue;
        comp++;
        vector<int> st{s};
        seen[s] = true;
        while (!st.empty()) {
            int u = st.back(); st.pop_back();
            for (int v : g[u]) if (!seen[v]) { seen[v] = true; st.push_back(v); }
        }
    }
    cout << comp << ' ' << (m > n - comp ? "YES" : "NO") << "\n";
}
```

**Độ phức tạp:** O(n + m).

**Cách khác:** trong DFS, gặp đỉnh đã thăm mà không phải cha thì có chu trình. Cách đếm cạnh ngắn hơn và khó sai hơn.

## q-ttud-lc-ch05a-03

**Ý tưởng Dijkstra:** luôn chốt đỉnh chưa chốt có khoảng cách nhỏ nhất. Vì trọng số không âm nên không đường vòng nào làm nó ngắn hơn được nữa. Dùng hàng đợi ưu tiên để lấy nhanh đỉnh đó.

```mermaid
flowchart LR
    1 -- 4 --> 2
    1 -- 1 --> 3
    3 -- 2 --> 2
    2 -- 1 --> 4
    3 -- 5 --> 4
```

| Bước | Chốt | d[1] | d[2] | d[3] | d[4] |
|---|---|---|---|---|---|
| 0 | | 0 | ∞ | ∞ | ∞ |
| 1 | 1 | **0** | 4 | 1 | ∞ |
| 2 | 3 | | 3 | **1** | 6 |
| 3 | 2 | | **3** | | 4 |
| 4 | 4 | | | | **4** |

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, m, s;
    cin >> n >> m >> s;
    vector<vector<pair<int, long long>>> g(n + 1);
    for (int i = 0; i < m; i++) {
        int u, v; long long w; cin >> u >> v >> w;
        g[u].push_back({v, w});
    }
    const long long INF = LLONG_MAX;
    vector<long long> d(n + 1, INF);
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> pq;
    d[s] = 0; pq.push({0, s});
    while (!pq.empty()) {
        auto [du, u] = pq.top(); pq.pop();
        if (du != d[u]) continue;                 // bản cũ, đã có đường tốt hơn
        for (auto [v, w] : g[u])
            if (du + w < d[v]) { d[v] = du + w; pq.push({d[v], v}); }
    }
    for (int i = 1; i <= n; i++) cout << (d[i] == INF ? -1 : d[i]) << ' ';
    cout << "\n";
}
```

**Độ phức tạp:** O((n + m) log n).

> **Dễ nhầm:** `priority_queue` mặc định lấy **lớn nhất**, phải có `greater<>`. Khoảng cách tới $10^{14}$ nên dùng `long long`. Có cạnh âm thì Dijkstra sai, phải dùng Bellman-Ford.

**Lưu ý về bộ test:** đề ghi $w\le10^9$ nhưng test 5 có cạnh nặng 2.900.000.000, vượt giới hạn `int`. Vì vậy mã đọc trọng số bằng `long long`.

## q-ttud-lc-ch05a-04

**Ý tưởng Kruskal:** xét cạnh từ nhẹ đến nặng. Cạnh nối hai nhóm khác nhau thì lấy, nối trong cùng nhóm thì bỏ vì tạo chu trình. Đủ $n-1$ cạnh là xong.

**Chạy tay**

| Cạnh | Trọng số | Nhóm trước đó | Quyết định |
|---|---|---|---|
| 1–2 | 1 | {1} {2} {3} {4} | lấy |
| 2–3 | 2 | {1,2} {3} {4} | lấy |
| 3–4 | 3 | {1,2,3} {4} | lấy, đủ 3 cạnh |
| 1–3 | 4 | | không cần xét |

Tổng $1+2+3=6$.

```svg
<svg viewBox="0 0 300 170" width="300" height="170"><path class="lm" d="M50 30L50 140M250 30L50 30" stroke-dasharray="4 4"/><path class="lr" d="M50 140L250 140M250 140L250 30"/><path class="lr" d="M250 30L50 30"/><circle class="ok" cx="50" cy="30" r="15"/><circle class="ok" cx="250" cy="30" r="15"/><circle class="ok" cx="250" cy="140" r="15"/><circle class="ok" cx="50" cy="140" r="15"/><path class="lm" d="M62 40L239 130" stroke-dasharray="4 4"/><text x="50" y="35" text-anchor="middle">1</text><text x="250" y="35" text-anchor="middle">2</text><text x="250" y="145" text-anchor="middle">3</text><text x="50" y="145" text-anchor="middle">4</text><text x="150" y="22" text-anchor="middle">1</text><text x="272" y="90">2</text><text x="150" y="162" text-anchor="middle">3</text><text x="150" y="76">4</text></svg>
```

```cpp
#include <bits/stdc++.h>
using namespace std;

vector<int> p;
int find_(int x) { while (p[x] != x) x = p[x] = p[p[x]]; return x; }

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<array<int, 3>> e(m);
    for (auto &x : e) cin >> x[1] >> x[2] >> x[0];     // trọng số để đầu cho dễ sắp
    sort(e.begin(), e.end());
    p.resize(n + 1);
    iota(p.begin(), p.end(), 0);
    long long sum = 0; int cnt = 0;
    for (auto &[w, u, v] : e) {
        int a = find_(u), b = find_(v);
        if (a == b) continue;
        p[a] = b; sum += w; cnt++;
    }
    cout << (cnt == n - 1 ? sum : -1) << "\n";
}
```

**Độ phức tạp:** O(m log m).

> **Dễ nhầm:** quên kiểm tra đồ thị không liên thông. Khi đó số cạnh lấy được ít hơn $n-1$.

## q-ttud-lc-ch05a-05

**Ý tưởng:** ghi thời điểm vào và trạng thái mỗi đỉnh: **trắng** chưa thăm, **xám** đang thăm, **đen** đã xong. Khi xét cung $u\to v$:

| v đang | Loại cạnh | Nghĩa |
|---|---|---|
| Trắng | Cạnh **cây** | Đi tới đỉnh mới |
| Xám | Cạnh **ngược** | Quay về tổ tiên, có chu trình |
| Đen, vào **sau** u | Cạnh **xuôi** | Đi tắt xuống con cháu |
| Đen, vào **trước** u | Cạnh **vòng** | Sang nhánh khác đã xong |

**Ví dụ:** cung 1→2, 1→3, 1→4, 2→3, 4→5, 5→1.

```mermaid
flowchart TB
    1 -- cây --> 2
    2 -- cây --> 3
    1 -- cây --> 4
    4 -- cây --> 5
    1 -. xuôi .-> 3
    5 -. ngược .-> 1
```

Kết quả: 4 cây, 1 ngược, 1 xuôi, 0 vòng.

```cpp
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> g;
vector<int> in_, color;
int timer_ = 0, tree_ = 0, back_ = 0, fwd = 0, cross_ = 0;

void dfs(int u) {
    color[u] = 1; in_[u] = ++timer_;
    for (int v : g[u]) {
        if (color[v] == 0) { tree_++; dfs(v); }
        else if (color[v] == 1) back_++;
        else if (in_[v] > in_[u]) fwd++;
        else cross_++;
    }
    color[u] = 2;
}

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    g.resize(n + 1); in_.assign(n + 1, 0); color.assign(n + 1, 0);
    while (m--) { int u, v; cin >> u >> v; g[u].push_back(v); }
    for (auto &x : g) sort(x.begin(), x.end());         // đề yêu cầu xét tăng dần
    for (int u = 1; u <= n; u++) if (!color[u]) dfs(u);
    cout << tree_ << ' ' << back_ << ' ' << fwd << ' ' << cross_ << "\n";
}
```

**Kiểm tra nhanh:** tổng bốn số bằng $m$, và số cạnh cây bằng $n$ trừ số lần gọi DFS từ ngoài.

**Độ phức tạp:** O(n + m log m).

## q-ttud-lc-ch05a-06

**Ý tưởng:** DFS, với mỗi đỉnh lưu hai số:

- `num[u]`: thứ tự thăm.
- `low[u]`: đỉnh thăm sớm nhất mà cả nhánh của $u$ với tới được, dùng nhiều nhất một cạnh ngược.

Cạnh cây $u\to v$ là **cầu** khi `low[v] > num[u]`: từ nhánh $v$ không có đường nào khác quay về $u$ hay cao hơn.

**Ví dụ**

```mermaid
flowchart LR
    1 --- 2
    2 --- 3
    3 --- 1
    2 == cầu ==> 4
    4 --- 5
    5 --- 6
    6 --- 4
    4 == cầu ==> 7
```

| Đỉnh | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| num | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| low | 1 | 1 | 1 | **4** | 4 | 4 | **7** |

`low[4] = 4 > num[2] = 2` và `low[7] = 7 > num[4] = 4`, nên cầu là 2–4 và 4–7.

```cpp
#include <bits/stdc++.h>
using namespace std;

vector<vector<pair<int, int>>> g;                  // (đỉnh kề, số hiệu cạnh)
vector<int> num, low;
vector<pair<int, int>> res;
int timer_ = 0;

void dfs(int u, int parentEdge) {
    num[u] = low[u] = ++timer_;
    for (auto [v, id] : g[u]) {
        if (id == parentEdge) continue;            // chỉ bỏ đúng cạnh vừa đi
        if (num[v]) low[u] = min(low[u], num[v]);
        else {
            dfs(v, id);
            low[u] = min(low[u], low[v]);
            if (low[v] > num[u]) res.push_back(minmax(u, v));
        }
    }
}

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    g.resize(n + 1); num.assign(n + 1, 0); low.assign(n + 1, 0);
    for (int i = 0; i < m; i++) {
        int u, v; cin >> u >> v;
        g[u].push_back({v, i}); g[v].push_back({u, i});
    }
    for (int u = 1; u <= n; u++) if (!num[u]) dfs(u, -1);
    sort(res.begin(), res.end());
    cout << res.size() << "\n";
    for (auto &[u, v] : res) cout << u << ' ' << v << "\n";
}
```

**Độ phức tạp:** O(n + m).

> **Dễ nhầm:** bỏ qua theo **đỉnh cha** thay vì theo số hiệu cạnh. Khi có hai cạnh song song giữa u và v thì cạnh đó không phải cầu, nhưng bỏ theo đỉnh cha sẽ kết luận nhầm.

## q-ttud-lc-ch05a-07

**Ý tưởng:** dùng `num` và `low` như bài tìm cầu, chỉ đổi điều kiện.

| Đỉnh u | Là đỉnh khớp khi |
|---|---|
| Không phải gốc DFS | Có con $v$ với `low[v] >= num[u]` |
| Gốc DFS | Có **từ hai con** trở lên |

**Vì sao là ≥ chứ không phải >:** nhánh $v$ quay về được đúng $u$ thì cũng vô ích, vì $u$ bị xóa rồi.

**Vì sao gốc xét riêng:** gốc luôn có `low[v] >= num[gốc]` nên điều kiện trên luôn đúng. Chỉ khi có hai nhánh rời nhau thì xóa gốc mới làm rời đồ thị.

**Ví dụ:** hai tam giác 1-2-3 và 4-5-6 nối bằng cạnh 2–4, thêm lá 7 nối vào 4. Đỉnh khớp là **2** và **4**.

```cpp
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> g;
vector<int> num, low;
vector<bool> cut_;
int timer_ = 0;

void dfs(int u, int parent) {
    num[u] = low[u] = ++timer_;
    int child = 0;
    for (int v : g[u]) {
        if (v == parent) continue;
        if (num[v]) low[u] = min(low[u], num[v]);
        else {
            dfs(v, u);
            child++;
            low[u] = min(low[u], low[v]);
            if (parent && low[v] >= num[u]) cut_[u] = true;
        }
    }
    if (!parent && child >= 2) cut_[u] = true;
}

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    g.resize(n + 1); num.assign(n + 1, 0); low.assign(n + 1, 0); cut_.assign(n + 1, false);
    while (m--) { int u, v; cin >> u >> v; g[u].push_back(v); g[v].push_back(u); }
    for (int u = 1; u <= n; u++) if (!num[u]) dfs(u, 0);
    int cnt = count(cut_.begin(), cut_.end(), true);
    cout << cnt << "\n";
    if (cnt) {
        for (int u = 1; u <= n; u++) if (cut_[u]) cout << u << ' ';
        cout << "\n";
    }
}
```

**Độ phức tạp:** O(n + m).

## q-ttud-lc-ch05a-08

**Thành phần liên thông mạnh:** nhóm đỉnh mà từ đỉnh nào cũng đi tới được mọi đỉnh khác trong nhóm.

**Ý tưởng Tarjan:** DFS, đưa đỉnh vào ngăn xếp. Nếu nhánh của $u$ không với lên được đỉnh nào sớm hơn, tức `low[u] == num[u]`, thì $u$ là đỉnh đầu của một nhóm. Lấy khỏi ngăn xếp tới khi gặp $u$, được trọn nhóm.

**Ví dụ:** bốn nhóm.

```mermaid
flowchart LR
    subgraph A["1 2 3"]
        1 --> 2 --> 3 --> 1
    end
    subgraph B["4 6 7 9"]
        4 --> 6 --> 7 --> 9 --> 4
    end
    subgraph C["5 8 11"]
        5 --> 8 --> 11 --> 5
    end
    3 --> 4
    6 --> 5
    7 --> 10
```

```cpp
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> g, comp;
vector<int> num, low, st;
vector<bool> on;
int timer_ = 0;

void dfs(int u) {
    num[u] = low[u] = ++timer_;
    st.push_back(u); on[u] = true;
    for (int v : g[u]) {
        if (!num[v]) { dfs(v); low[u] = min(low[u], low[v]); }
        else if (on[v]) low[u] = min(low[u], num[v]);    // chỉ tính đỉnh còn trong ngăn xếp
    }
    if (low[u] == num[u]) {
        vector<int> c;
        int v;
        do { v = st.back(); st.pop_back(); on[v] = false; c.push_back(v); } while (v != u);
        sort(c.begin(), c.end());
        comp.push_back(c);
    }
}

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    g.resize(n + 1); num.assign(n + 1, 0); low.assign(n + 1, 0); on.assign(n + 1, false);
    while (m--) { int u, v; cin >> u >> v; g[u].push_back(v); }
    for (int u = 1; u <= n; u++) if (!num[u]) dfs(u);
    sort(comp.begin(), comp.end());                      // theo đỉnh nhỏ nhất
    cout << comp.size() << "\n";
    for (auto &c : comp) {
        for (int v : c) cout << v << ' ';
        cout << "\n";
    }
}
```

**Độ phức tạp:** O(n + m), cộng phần sắp xếp để in.

> **Dễ nhầm:** quên kiểm tra `on[v]`. Đỉnh đã thuộc nhóm khác mà vẫn dùng để cập nhật `low` thì hai nhóm bị gộp nhầm.

## q-ttud-lc-ch05a-09

**Ý tưởng:** đường dài nhất đi lên tới một đỉnh cao nhất rồi đi xuống. Tại mỗi đỉnh, ghép **hai nhánh sâu nhất**.

- `down[u]`: đường dài nhất từ $u$ đi xuống.
- Đáp án: lớn nhất của tổng hai nhánh dài nhất tại mỗi đỉnh.

```mermaid
flowchart TB
    1 -- 3 --> 2
    1 -- 2 --> 3
    2 -- 4 --> 4
    2 -- 1 --> 5
```

| Đỉnh | Hai nhánh dài nhất | Tổng |
|---|---|---|
| 2 | 4 và 1 | 5 |
| 1 | $3+4=7$ và 2 | **9** |

Đường 4 → 2 → 1 → 3 dài $4+3+2=9$.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n;
    cin >> n;
    vector<vector<pair<int, int>>> g(n + 1);
    for (int i = 1; i < n; i++) {
        int u, v, w; cin >> u >> v >> w;
        g[u].push_back({v, w}); g[v].push_back({u, w});
    }
    // duyệt cha trước con, rồi tính ngược từ lá lên, không cần đệ quy
    vector<int> order{1}, par(n + 1, 0), pw(n + 1, 0);
    for (size_t i = 0; i < order.size(); i++) {
        int u = order[i];
        for (auto [v, w] : g[u]) if (v != par[u]) { par[v] = u; pw[v] = w; order.push_back(v); }
    }
    vector<long long> down(n + 1, 0);
    long long best = 0;
    for (int i = n - 1; i > 0; i--) {
        int v = order[i], u = par[v];
        long long len = down[v] + pw[v];
        best = max(best, down[u] + len);         // ghép với nhánh dài nhất trước đó
        down[u] = max(down[u], len);
    }
    cout << best << "\n";
}
```

**Độ phức tạp:** O(n).

**Cách khác:** từ đỉnh bất kỳ tìm đỉnh xa nhất $A$, rồi từ $A$ tìm đỉnh xa nhất $B$. Khoảng cách $A$–$B$ là đáp án. Đúng khi trọng số không âm.

## q-ttud-lc-ch05a-10

**Ý tưởng đổi gốc:** tính $f$ cho một đỉnh, rồi suy ra cho đỉnh kề mà không tính lại từ đầu.

Chuyển từ $u$ sang con $v$ qua cạnh $w$:

- $N(v)$ đỉnh trong nhánh $v$ **gần** thêm $w$.
- $n-N(v)$ đỉnh còn lại **xa** thêm $w$.

$$f(v)=f(u)+w\cdot\big(n-2N(v)\big)$$

**Ví dụ:** cạnh 1–2 dài 3, 1–3 dài 2, 2–4 dài 4.

```mermaid
flowchart TB
    1 -- 3 --> 2
    1 -- 2 --> 3
    2 -- 4 --> 4
```

1. $f(1)=3+2+7=12$.
2. $N(2)=2$: $f(2)=12+3(4-4)=12$.
3. $N(3)=1$: $f(3)=12+2(4-2)=16$.
4. $N(4)=1$: $f(4)=12+4(4-2)=20$.

**Kiểm tra $f(4)$:** tới 2 là 4, tới 1 là 7, tới 3 là 9, tổng 20.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n;
    cin >> n;
    vector<vector<pair<int, int>>> g(n + 1);
    for (int i = 1; i < n; i++) {
        int u, v, w; cin >> u >> v >> w;
        g[u].push_back({v, w}); g[v].push_back({u, w});
    }
    vector<int> order{1}, par(n + 1, 0);
    vector<long long> pw(n + 1, 0), dist(n + 1, 0), N(n + 1, 1), f(n + 1, 0);
    for (size_t i = 0; i < order.size(); i++) {
        int u = order[i];
        f[1] += dist[u];
        for (auto [v, w] : g[u]) if (v != par[u]) {
            par[v] = u; pw[v] = w; dist[v] = dist[u] + w;
            order.push_back(v);
        }
    }
    for (int i = n - 1; i > 0; i--) N[par[order[i]]] += N[order[i]];   // đếm từ lá lên
    for (int i = 1; i < n; i++) {
        int v = order[i];
        f[v] = f[par[v]] + pw[v] * (n - 2 * N[v]);                     // đổi gốc
    }
    for (int u = 1; u <= n; u++) cout << f[u] << ' ';
    cout << "\n";
}
```

**Độ phức tạp:** O(n), thay vì O(n²) khi duyệt từ từng đỉnh.

## q-ttud-lc-ch05a-11

**Ý tưởng:** **cấu trúc hợp nhất tập hợp**. Mỗi nhóm có một người đại diện. Hai người cùng nhóm khi cùng đại diện.

**Hai mẹo tăng tốc**

- **Nén đường:** khi tìm đại diện, cho mọi người trên đường trỏ gần lên gốc.
- **Gộp theo cỡ:** nhóm nhỏ nhập vào nhóm lớn.

```mermaid
flowchart BT
    subgraph S["Sau union 1 2, union 3 4, union 2 3"]
        2 --> 1
        3 --> 1
        4 --> 3
    end
    5
```

`size 4`: 4 → 3 → 1, nhóm có 4 người.

```cpp
#include <bits/stdc++.h>
using namespace std;

vector<int> p, sz;
int find_(int x) { while (p[x] != x) x = p[x] = p[p[x]]; return x; }

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    p.resize(n + 1); sz.assign(n + 1, 1);
    iota(p.begin(), p.end(), 0);
    while (q--) {
        string op; int a, b;
        cin >> op >> a;
        a = find_(a);
        if (op == "size") { cout << sz[a] << "\n"; continue; }
        cin >> b;
        b = find_(b);
        if (op == "same") cout << (a == b ? "YES" : "NO") << "\n";
        else if (a != b) {
            if (sz[a] < sz[b]) swap(a, b);
            p[b] = a; sz[a] += sz[b];
        }
    }
}
```

**Độ phức tạp:** gần như O(1) mỗi thao tác.

> **Dễ nhầm:** viết `p[a] = b` với a, b chưa tìm đại diện. Phải nối **gốc với gốc**. Và gộp hai người đã cùng nhóm thì không được cộng cỡ lần nữa.

## q-ttud-lc-ch05b-01

**Ý tưởng Ford–Fulkerson:** tìm đường từ $s$ tới $t$ còn chỗ, đẩy thêm luồng bằng **chỗ hẹp nhất** trên đường, lặp tới khi hết đường.

**Đồ thị tăng luồng:** khi đẩy $x$ qua $u\to v$, chỗ còn lại của $u\to v$ giảm $x$, đồng thời thêm $x$ cho chiều **ngược** $v\to u$. Cạnh ngược cho phép rút lại quyết định trước đó.

**Ví dụ:** $s=1,\ t=6$.

```mermaid
flowchart LR
    1 -- 10 --> 4
    1 -- 8 --> 2
    4 -- 10 --> 3
    2 -- 4 --> 3
    2 -- 6 --> 5
    3 -- 10 --> 6
    5 -- 4 --> 6
```

| Đường | Chỗ hẹp nhất | Tổng |
|---|---|---|
| 1 → 2 → 3 → 6 | 4 | 4 |
| 1 → 2 → 5 → 6 | 4 | 8 |
| 1 → 4 → 3 → 6 | 6 | **14** |

Hai cung vào 6 đã đầy: $10+4=14$, không thể hơn.

Mã dùng thuật toán **Dinic**: mỗi lượt BFS chia lớp rồi đẩy nhiều đường ngắn nhất cùng lúc.

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Edge { int to; long long cap; };
vector<Edge> e;                               // cạnh i và i^1 ngược chiều nhau
vector<vector<int>> g;
vector<int> level, it;

void addEdge(int u, int v, long long c) {
    g[u].push_back(e.size()); e.push_back({v, c});
    g[v].push_back(e.size()); e.push_back({u, 0});
}
bool bfs(int s, int t) {
    fill(level.begin(), level.end(), -1);
    queue<int> q; q.push(s); level[s] = 0;
    while (!q.empty()) {
        int u = q.front(); q.pop();
        for (int i : g[u]) if (e[i].cap > 0 && level[e[i].to] < 0) {
            level[e[i].to] = level[u] + 1; q.push(e[i].to);
        }
    }
    return level[t] >= 0;
}
long long push(int u, int t, long long f) {
    if (u == t) return f;
    for (int &k = it[u]; k < (int)g[u].size(); k++) {
        int i = g[u][k], v = e[i].to;
        if (e[i].cap <= 0 || level[v] != level[u] + 1) continue;
        long long x = push(v, t, min(f, e[i].cap));
        if (x > 0) { e[i].cap -= x; e[i ^ 1].cap += x; return x; }
    }
    return 0;
}

int main() {
    int n, m, s, t;
    cin >> n >> m >> s >> t;
    g.resize(n + 1); level.resize(n + 1); it.resize(n + 1);
    while (m--) { int u, v; long long c; cin >> u >> v >> c; addEdge(u, v, c); }
    long long flow = 0;
    while (bfs(s, t)) {
        fill(it.begin(), it.end(), 0);
        while (long long x = push(s, t, LLONG_MAX)) flow += x;
    }
    cout << flow << "\n";
}
```

**Độ phức tạp:** O(n²m) trong trường hợp xấu nhất, thực tế nhanh hơn nhiều.

> **Dễ nhầm:** quên cạnh ngược. Không có nó, chọn sai đường đầu tiên là kẹt ở kết quả chưa tối ưu.

## q-ttud-lc-ch05b-02

**Ý tưởng:** với mỗi đỉnh trái, cố tìm bạn ghép. Nếu bạn muốn ghép đã có người khác, thử **nhờ người kia chuyển sang bạn khác**. Chuỗi nhường chỗ này gọi là đường tăng.

**Ví dụ:** 1 nối a, b; 2 nối a.

```svg
<svg viewBox="0 0 520 130" width="520" height="130"><path class="lr" d="M40 30H180"/><path class="lm" d="M40 30L180 100M40 100L180 30" stroke-dasharray="4 4"/><circle class="ok" cx="40" cy="30" r="14"/><circle class="ok" cx="40" cy="100" r="14"/><circle class="on" cx="180" cy="30" r="14"/><circle class="on" cx="180" cy="100" r="14"/><text x="40" y="35" text-anchor="middle">1</text><text x="40" y="105" text-anchor="middle">2</text><text x="180" y="35" text-anchor="middle">a</text><text x="180" y="105" text-anchor="middle">b</text><path class="l" d="M225 65H285M277 60L285 65L277 70"/><path class="lr" d="M330 30L470 100M330 100L470 30"/><path class="lm" d="M330 30H470" stroke-dasharray="4 4"/><circle class="ok" cx="330" cy="30" r="14"/><circle class="ok" cx="330" cy="100" r="14"/><circle class="on" cx="470" cy="30" r="14"/><circle class="on" cx="470" cy="100" r="14"/><text x="330" y="35" text-anchor="middle">1</text><text x="330" y="105" text-anchor="middle">2</text><text x="470" y="35" text-anchor="middle">a</text><text x="470" y="105" text-anchor="middle">b</text></svg>
```

Đỉnh 2 chỉ thích a. 1 nhường a và chuyển sang b, cả hai đều có cặp.

```cpp
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> g;
vector<int> mate;                 // mate[v]: đỉnh trái đang ghép với v
vector<bool> seen;

bool tryMatch(int u) {
    for (int v : g[u]) {
        if (seen[v]) continue;
        seen[v] = true;
        if (!mate[v] || tryMatch(mate[v])) { mate[v] = u; return true; }
    }
    return false;
}

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    g.resize(n + 1); mate.assign(m + 1, 0);
    while (k--) { int u, v; cin >> u >> v; g[u].push_back(v); }
    int res = 0;
    for (int u = 1; u <= n; u++) {
        seen.assign(m + 1, false);        // làm mới cho mỗi lượt tìm
        res += tryMatch(u);
    }
    cout << res << "\n";
}
```

**Độ phức tạp:** O(n·k).

**Liên hệ với luồng cực đại:** thêm đỉnh phát nối tới mọi đỉnh trái, đỉnh thu nối từ mọi đỉnh phải, mọi cung có sức chứa 1. Luồng cực đại chính là số cặp ghép.

## q-ttud-lc-ch05b-03

**Định lý:** giá trị luồng cực đại **bằng** khả năng thông qua của lát cắt cực tiểu.

**Hai bước**

1. Chạy luồng cực đại.
2. Từ $s$, đi theo các cung **còn chỗ** trên đồ thị tăng luồng. Những đỉnh tới được là tập $S$. Các cung từ $S$ ra ngoài đều đã đầy, chính là lát cắt.

**Ví dụ:** $s=1,\ t=5$.

```mermaid
flowchart LR
    subgraph S["S: tới được từ 1"]
        1 -- 10 --> 2
        1 -- 10 --> 3
        2 -- 2 --> 3
        2 -- 6 --> 4
        3 -- 9 --> 4
    end
    2 == 4 ==> 5
    4 == 10 ==> 5
```

Cung cắt là 2→5 và 4→5: $4+10=14$. Hai cung vào 5 đều đầy, trong khi 1 vẫn còn đường tới 2, 3, 4.

```cpp
#include <bits/stdc++.h>
using namespace std;

int n, m, s, t;
long long cap_[305][305];
int par[305];

bool bfs() {                                    // tìm đường tăng ngắn nhất
    fill(par, par + n + 1, 0);
    queue<int> q; q.push(s); par[s] = s;
    while (!q.empty()) {
        int u = q.front(); q.pop();
        for (int v = 1; v <= n; v++)
            if (!par[v] && cap_[u][v] > 0) { par[v] = u; q.push(v); }
    }
    return par[t];
}

int main() {
    cin >> n >> m >> s >> t;
    while (m--) { int u, v; long long c; cin >> u >> v >> c; cap_[u][v] += c; }
    long long flow = 0;
    while (bfs()) {
        long long x = LLONG_MAX;
        for (int v = t; v != s; v = par[v]) x = min(x, cap_[par[v]][v]);
        for (int v = t; v != s; v = par[v]) { cap_[par[v]][v] -= x; cap_[v][par[v]] += x; }
        flow += x;
    }
    cout << flow << "\n";
    for (int v = 1; v <= n; v++) if (par[v]) cout << v << ' ';   // lần BFS cuối đánh dấu đúng S
    cout << "\n";
}
```

**Vì sao S này ít đỉnh nhất:** mọi lát cắt cực tiểu đều phải chứa các đỉnh tới được từ $s$ qua cung còn chỗ, nếu không thì có cung chưa đầy đi ra khỏi lát cắt.

**Độ phức tạp:** Edmonds–Karp, mỗi lượt BFS O(n²) với ma trận kề.

## q-ttud-lc-ch05b-04

**Ý tưởng Hungary:** gán cho mỗi người một giá $u_i$, mỗi việc một giá $v_j$. Luôn giữ $u_i+v_j\le c_{ij}$. Chỉ ghép trên các cạnh **chặt**, tức $u_i+v_j=c_{ij}$. Khi không ghép được nữa thì chỉnh giá một lượng nhỏ nhất để có thêm cạnh chặt.

Thuật toán tìm tổng **nhỏ nhất**, nên đổi dấu trọng số: $c_{ij}=-w_{ij}$.

**Ví dụ**

| | 1 | 2 | 3 |
|---|---|---|---|
| 1 | **4** | 1 | 3 |
| 2 | 2 | 0 | **5** |
| 3 | 3 | **2** | 2 |

Tổng lớn nhất $4+5+2=11$.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n;
    cin >> n;
    vector<vector<long long>> c(n + 1, vector<long long>(n + 1));
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= n; j++) { cin >> c[i][j]; c[i][j] = -c[i][j]; }
    const long long INF = 1e18;
    vector<long long> u(n + 1, 0), v(n + 1, 0);
    vector<int> p(n + 1, 0), way(n + 1, 0);        // p[j]: hàng đang ghép với cột j
    for (int i = 1; i <= n; i++) {                 // thêm lần lượt từng hàng
        p[0] = i;
        int j0 = 0;
        vector<long long> minv(n + 1, INF);
        vector<bool> used(n + 1, false);
        do {
            used[j0] = true;
            int i0 = p[j0], j1 = 0;
            long long delta = INF;
            for (int j = 1; j <= n; j++) if (!used[j]) {
                long long cur = c[i0][j] - u[i0] - v[j];
                if (cur < minv[j]) { minv[j] = cur; way[j] = j0; }
                if (minv[j] < delta) { delta = minv[j]; j1 = j; }
            }
            for (int j = 0; j <= n; j++)
                if (used[j]) { u[p[j]] += delta; v[j] -= delta; }
                else minv[j] -= delta;
            j0 = j1;
        } while (p[j0] != 0);
        do { int j1 = way[j0]; p[j0] = p[j1]; j0 = j1; } while (j0);   // đổi ghép dọc đường tăng
    }
    long long sum = 0;
    for (int j = 1; j <= n; j++) sum -= c[p[j]][j];
    cout << sum << "\n";
}
```

**Độ phức tạp:** O(n³), với $n=300$ là 27 triệu.

**Khi nào dùng cách khác:** $n\le18$ thì quy hoạch động theo tập dễ viết hơn nhiều.

> **Dễ nhầm:** chọn tham lam ô lớn nhất từng hàng. Với bảng `10 9 / 9 1`, tham lam được $10+1=11$, tối ưu là $9+9=18$.
