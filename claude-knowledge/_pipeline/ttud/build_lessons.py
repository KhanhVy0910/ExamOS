"""Dựng bài học Thuật toán ứng dụng: lấy bản chi tiết antigravity-knowledge/.../bai-hoc, sửa chỗ sai so với slide, bổ sung phần thiếu
-> claude-knowledge/applied-algorithms/lessons/*.md. Mọi chỗ sửa phải khớp đúng 1 lần, nếu không sẽ dừng."""
import re,os
R=os.path.abspath(__file__).replace('\\','/').rsplit('/claude-knowledge/',1)[0]
SRC=R+'/antigravity-knowledge/thuat-toan-ung-dung';OUT=R+'/claude-knowledge/applied-algorithms/lessons'
P={}   # tệp -> [(cũ, mới)]
ADD={} # tệp -> [(tiêu đề mục đứng ngay sau, nội dung chèn trước nó)]
LOG={} # tệp -> ghi chú hiệu đính

P['ch02-ctdl-nang-cao']=[
('M[j][i] = (a[leftIdx] < a[rightIdx]) ? leftIdx : rightIdx;','M[j][i] = (a[leftIdx] <= a[rightIdx]) ? leftIdx : rightIdx; // <= để giữ chỉ số NHỎ nhất khi bằng nhau'),
('- **W3 s8 & s10 (RMQ)**:','- **W3 s7 so với s8–s10 (RMQ)**: Mã ở s8–s9 so sánh bằng `<`, nên khi hai giá trị bằng nhau sẽ lấy chỉ số bên **phải**; bảng ở s7 theo đúng mã này (`M[1,7] = 8`, `M[3,4] = 8`). Nhưng hình ở s10 lại ghi `M[3,4] = 7`. Kết quả `RMQ(4,14) = 12` không đổi, nhưng nếu đề yêu cầu *chỉ số nhỏ nhất* thì phải dùng `<=` ở **cả** bước dựng bảng lẫn bước truy vấn (như mã ở mục 3.3).\n- **W3 s8 & s10 (RMQ)**:'),
('Một phần bảng `M[j][i]` (lưu **chỉ số** của min trong đoạn dài $2^j$ bắt đầu từ `i`):','Một phần bảng `M[j][i]` (lưu **chỉ số** của min trong đoạn dài $2^j$ bắt đầu từ `i`; dùng `<=` nên khi bằng nhau lấy chỉ số nhỏ hơn, vì vậy vài ô khác bảng ở slide 7):'),
]
LOG['ch02-ctdl-nang-cao']=['Sửa mã dựng Sparse Table: `<` thành `<=`. Mã cũ trả sai chỉ số khi có phần tử bằng nhau và mâu thuẫn với bảng minh hoạ của chính bài.','Bổ sung lỗi slide: bảng W3 s7 và hình W3 s10 không khớp nhau ở `M[3,4]`.']

P['ch03-quay-lui-nhanh-can']=[
('- Với $Q = 10$, 6 phương án không trùng lặp xe:','- Với $Q = 10$, slide liệt kê 6 phương án **dùng cả 2 xe**:'),
('→ còn **4 phương án hợp lệ** (số 1, 2, 5, 6).','→ còn **4 phương án hợp lệ** (số 1, 2, 5, 6).\n- *Lưu ý*: nếu cho phép xe rỗng (`y[1] = 0`, đúng như thuật toán ở W5 s12 và s29) thì với $Q = 10$ còn thêm $3! = 6$ phương án chỉ dùng 1 xe (tổng cầu $6 \\le 10$), tức là 12 phương án. Với $Q = 4$ thì không thêm phương án nào vì $6 > 4$.'),
('| Tốt với $n \\le 11$ (tùy $K$ và độ sát của $C_{\\min}$) |','| Chỉ hợp với $n$ nhỏ; nhanh hay chậm tùy $K$ và độ sát của $C_{\\min}$ |'),
('- **W4 s20 (Bin Packing 2D)**:','- **W4 s18 so với s19–s20**: s18 định nghĩa `mark[i, j]` với $i = 0..H-1$, $j = 0..W-1$, còn mã ở s19–s20 dùng $i$ chạy theo `vx` (trục $W$) và $j$ theo `vy` (trục $H$). Phải thống nhất một cách, nếu không sẽ vượt biên khi $H \\ne W$.\n- **W4 s20 (Bin Packing 2D)**:'),
]
ADD['ch03-quay-lui-nhanh-can']=[('### 3.1 CBUS','''### 3.0 Khung quay lui liệt kê (W4 s6)

```cpp
// Liệt kê mọi hoán vị của 1..n theo thứ tự từ điển
int nPerm, Xp[20];
bool usedP[20];
void TryPerm(int k, vector<vector<int>>& res) {
    for (int v = 1; v <= nPerm; v++) {
        if (usedP[v]) continue;              // check(v, k)
        Xp[k] = v; usedP[v] = true;          // gán + cập nhật D
        if (k == nPerm) res.push_back(vector<int>(Xp + 1, Xp + nPerm + 1)); // solution()
        else TryPerm(k + 1, res);
        usedP[v] = false;                    // khôi phục D
    }
}
```

''')]
LOG['ch03-quay-lui-nhanh-can']=['Thêm khung quay lui liệt kê có mã C++.','Làm rõ ví dụ CVRP: 6 phương án của slide chỉ tính trường hợp dùng cả 2 xe.','Bổ sung lỗi slide W4 s18: hai trục của `mark` không thống nhất.']

P['ch04a-tham-lam']=[
('  3. Nhiều mâu thuẫn hơn ($c_j$ giảm dần — hoặc ít mâu thuẫn tăng dần) → **SAI** (chọn sai thứ tự vẫn làm mất nhiều việc tương thích ở hai bên).','  3. Theo số mâu thuẫn $c_j$ → **SAI**, dù xét nhiều mâu thuẫn trước (như chữ trên slide) hay ít mâu thuẫn trước. Hình ở s34 là phản ví dụ của "**ít** mâu thuẫn trước": việc ở giữa chỉ vướng 2 việc nên được chọn đầu tiên, cuối cùng chỉ chọn được 3 việc trong khi tối ưu là 4.'),
('- **W6 s28 (Knapsack `Greedy3`)**:','- **W6 s33 so với s34**: chữ ghi "nhiều mâu thuẫn hơn xét trước, $c_j$ **giảm dần**", nhưng hình phản ví dụ ở s34 minh hoạ chiến lược $c_j$ **tăng dần** (ít mâu thuẫn trước). Cả hai đều không tối ưu.\n- **W6 s28 (Knapsack `Greedy3`)**:'),
('  - Bộ `{7, 8, 9}`, $x = 15$:','  - Bộ `{1, 5, 7}` (câu hỏi mở ở s5), $x = 10$: NTN chọn `7 + 1 + 1 + 1` (4 đồng), tối ưu là `5 + 5` (2 đồng).\n  - Bộ `{7, 8, 9}`, $x = 15$:'),
]
ADD['ch04a-tham-lam']=[('## 4. Ví dụ minh họa','''### 3.4 Bốn chiến lược tham lam cho cái túi (W6 s23–s30)

```cpp
// Xếp lần lượt theo thứ tự ord, vật nào còn vừa thì lấy
long long packInOrder(const vector<int>& ord, const vector<long long>& W,
                      const vector<long long>& C, long long b) {
    long long used = 0, val = 0;
    for (int i : ord)
        if (used + W[i] <= b) { used += W[i]; val += C[i]; }
    return val;
}

// Trả về {Greedy1, Greedy2, Greedy3, Greedy4}; hoà thì giữ thứ tự chỉ số nhỏ trước
vector<long long> knapsackGreedy(const vector<long long>& W, const vector<long long>& C, long long b) {
    int n = W.size();
    vector<int> id(n);
    iota(id.begin(), id.end(), 0);
    vector<long long> g;
    auto run = [&](auto cmp) {
        vector<int> o = id;
        stable_sort(o.begin(), o.end(), cmp);
        g.push_back(packInOrder(o, W, C, b));
    };
    run([&](int i, int j) { return C[i] > C[j]; });                  // Greedy1: giá trị giảm dần
    run([&](int i, int j) { return W[i] < W[j]; });                  // Greedy2: trọng lượng tăng dần
    run([&](int i, int j) { return C[i] * W[j] > C[j] * W[i]; });    // Greedy3: C/W giảm dần, nhân chéo để khỏi chia
    g.push_back(max({g[0], g[1], g[2]}));                            // Greedy4
    return g;
}
```

> Định lý $\\frac{1}{2}$OPT của Greedy4 cần giả thiết mọi đồ vật đều nằm vừa túi ($W_i \\le b$) hoặc bỏ trước những vật quá nặng; mã trên tự bỏ qua vì không vừa.

---

''')]
LOG['ch04a-tham-lam']=['Sửa phần "nhiều mâu thuẫn": hình trên slide là phản ví dụ của chiến lược ít mâu thuẫn trước.','Thêm mã C++ cho 4 chiến lược cái túi và phản ví dụ bộ mệnh giá {1, 5, 7}.']

P['ch04b-chia-de-tri']=[
('- **Cái bẫy kinh điển (s35)**: Viết `return pow(x, n/2) * pow(x, n/2);` → gọi đệ quy **2 lần**, thực chất vẫn chạy **$O(n)$** (theo Master Theorem $T(n) = 2T(n/2) + 1 = O(n)$)!','- **Bản chậm trên slide (s35)**: `return x * Pow(x, n - 1);` có $T(n) = T(n-1) + 1 = O(n)$, không nhanh hơn vòng lặp.\n- **Cái bẫy hay gặp (gợi ý ở s34)**: viết `return pow(x, n/2) * pow(x, n/2);` → gọi đệ quy **2 lần**, $T(n) = 2T(n/2) + 1 = O(n)$, vẫn chậm!'),
('- **Cách đúng (s36)**:','- **Cách đúng (s34, s36)**:'),
('int a[100005];\n\nint MaxLeftMid(int i, int m) {\n    int ans = a[m], sum = 0;','long long a[200005]; // long long: tổng 2e5 số cỡ 1e9 vượt int\n\nlong long MaxLeftMid(int i, int m) {\n    long long ans = a[m], sum = 0;'),
('int MaxRightMid(int m, int j) {\n    int ans = a[m], sum = 0;','long long MaxRightMid(int m, int j) {\n    long long ans = a[m], sum = 0;'),
('int SubSeqMax(int i, int j) {','long long SubSeqMax(int i, int j) {'),
('    int wL = SubSeqMax(i, m);\n    int wR = SubSeqMax(m + 1, j);\n    int wM =','    long long wL = SubSeqMax(i, m);\n    long long wR = SubSeqMax(m + 1, j);\n    long long wM ='),
('- **W7 s41 (Xâu Fibonacci)**:','- **W7 s17**: ghi $w_M$ là tổng "**độ dài**" hai đoạn con; đúng phải là tổng **trọng số** (tổng các phần tử) như mã ở s18–s19.\n- **W7 s41 (Xâu Fibonacci)**:'),
]
ADD['ch04b-chia-de-tri']=[('### 3.2 Tìm kiếm nhị phân','''```cpp
// --- Merge Sort (s12-s15), kèm đếm nghịch thế ---
long long A[200005], tmpA[200005];

long long Merge(int p, int q, int r) { // trộn A[p..q] và A[q+1..r]
    long long inv = 0;
    int i = p, j = q + 1, k = p;
    while (i <= q && j <= r) {
        if (A[i] <= A[j]) tmpA[k++] = A[i++];       // <= giữ tính ổn định
        else { inv += q - i + 1; tmpA[k++] = A[j++]; } // A[i..q] đều lớn hơn A[j]
    }
    while (i <= q) tmpA[k++] = A[i++];
    while (j <= r) tmpA[k++] = A[j++];
    for (k = p; k <= r; k++) A[k] = tmpA[k];
    return inv;
}

long long MergeSort(int p, int r) {
    if (p >= r) return 0;
    int q = (p + r) / 2;
    long long inv = MergeSort(p, q) + MergeSort(q + 1, r);
    return inv + Merge(p, q, r);
}
```

''')]
LOG['ch04b-chia-de-tri']=['Bổ sung mã Merge Sort (bản cũ chỉ có tiêu đề).','Sửa trích dẫn W7 s35: slide viết `x * Pow(x, n - 1)`, không phải gọi hai lần `Pow(x, n/2)`.','Đổi Max Subarray sang `long long` để không tràn.']

P['ch04c-quy-hoach-dong']=[
('    if (x < 0 || i == 0) return INF;\n    if (x == 0) return 0;\n    if (dpCoin','    if (x == 0) return 0;               // xét trước: đổi 0 đồng luôn cần 0 tờ, kể cả khi i = 0\n    if (x < 0 || i == 0) return INF;\n    if (dpCoin'),
('- **s47 (LCS)**: Khai báo','- **s34 (`Trace` đổi tiền), s50 và s52 (truy vết LCS)**: đọc thẳng `mem[...]` ở trạng thái cơ sở. Hàm chính trả về ngay ở cơ sở mà **không lưu** nên các ô đó vẫn là `-1`: `1 + mem[i][0] = 0` không bao giờ khớp, vì vậy bước cuối của truy vết bị sai. Chạy thử mã trên slide: `X = ab, Y = ab` chỉ in `b`; mệnh giá `{1, 5}`, đổi 5 thì in `1 1 1 1` thay vì `5`. s34 còn truy cập `mem[i][x - D[i]]` với chỉ số âm khi `x < D[i]`. **Sửa**: gọi lại hàm (`MinCoin(i, x - D[i])`, `LCS(i-1, j-1)`) như mã ở mục 3, hoặc lưu cả giá trị cơ sở.\n- **s44 (`IterTrace` LIS)**: đẩy **chỉ số** `i` vào stack nên in ra chỉ số, không phải giá trị `a[i]` như bản đệ quy ở s42–s43.\n- **s40 (LIS)**: vòng lặp đọc `mem[i]` nhưng chưa nơi nào gọi `LIS(i)`, nên mọi ô vẫn là `-1` và `ans = 0`. Phải gọi `LIS(i)` trong vòng lặp như mã ở mục 3.\n- **s52 (`IterTrace` LCS)**: vòng `for (k = 0; k < ans; k++)` lặp đúng `ans` lần, nhưng có lần chỉ lùi `i` hoặc `j` chứ không nhận ký tự nào, nên dừng quá sớm. **Đúng**: `while (i > 0 && j > 0)`.\n- **s47 (LCS)**: Khai báo'),
]
ADD['ch04c-quy-hoach-dong']=[('### 3.4 LCS','''```cpp
// --- LIS O(n log n): tails[k] = phần tử cuối NHỎ NHẤT của một dãy con tăng độ dài k + 1 (hướng cải tiến ở s41) ---
int lisFast(const vector<long long>& v) {
    vector<long long> tails;
    for (long long x : v) {
        auto it = lower_bound(tails.begin(), tails.end(), x); // lower_bound -> tăng CHẶT; upper_bound -> không giảm
        if (it == tails.end()) tails.push_back(x);
        else *it = x;
    }
    return tails.size(); // lưu ý: tails không nhất thiết là một dãy con thật của v
}
```

Ví dụ với `[2, 0, 6, 1, 2, 9]`: `tails` lần lượt là `[2]`, `[0]`, `[0,6]`, `[0,1]`, `[0,1,2]`, `[0,1,2,9]`, độ dài **4**.

''')]
LOG['ch04c-quy-hoach-dong']=['Thêm mã LIS O(n log n) mà slide chỉ gợi ý.','Bổ sung 3 lỗi truy vết trên slide (s34, s44, s50, s52) mà bản trước chưa nêu.','`MinCoin`: xét `x == 0` trước.']

P['ch05a-do-thi-dfs-cay']=[
('- Với **cầu**: `Low[v]` dùng `Num[w]` hay `Low[w]` đều không làm sai kết quả cầu, nhưng…\n- Với **đỉnh khớp** và **Tarjan SCC**: nếu dùng `Low[w]`','- Với **cầu** và **Tarjan SCC**: dùng `Num[w]` hay `Low[w]` đều cho kết quả đúng (với SCC phải có `inStack[w]`), nhưng…\n- Với **đỉnh khớp**: nếu dùng `Low[w]`'),
('(Nếu đồ thị có cạnh từ `2` tới một đỉnh đã đóng ở nhánh khác có `Num` nhỏ hơn `1`, việc thiếu `inStack[v]` sẽ phá hỏng toàn bộ thuật toán!)','(Ở ví dụ này thiếu `inStack` vẫn may mắn đúng vì `Num[4] > Low[2]`. Phản ví dụ thật: cạnh `1→2, 1→3, 3→2`. Đỉnh `2` đóng trước với `Num = 2`; đến `3` có `Num = 3`, nếu không kiểm tra `inStack[2]` thì `Low[3] = 2 ≠ Num[3]`, đỉnh `3` không được nhận là gốc SCC và bị gộp nhầm với `1`.)'),
('nhưng giả mã s45 lại viết sai điều kiện gốc `if u == pv and child > 1` (đúng phải là `p == -1 && child >= 2`).','nhưng giả mã s45 còn lỗi ở gốc. Điều kiện `u == p_v and child > 1` hiểu được nếu gọi gốc bằng `findArticulation(r, r)` (cha của gốc là chính nó, và `child > 1` chính là `child >= 2`), song nhánh `else if Low >= Num` vẫn chạy cho gốc chỉ có **1 con**. Với gốc thì `Low[con] >= Num[gốc]` luôn đúng nên gốc luôn bị đánh dấu là khớp. **Đúng**: gốc chỉ xét số con, không xét `Low`.'),
('> - **W10 s42** (`findBridges`):','> - **W10 s40–s41**: ghi "một **cạnh xuôi** $(u,v)$ là cầu khi…"; đúng phải là **cạnh cây** (cạnh xuôi theo định nghĩa ở s35 không bao giờ là cầu).\n> - **W10 s42** (`findBridges`):'),
]
ADD['ch05a-do-thi-dfs-cay']=[('## 4. Ví dụ minh họa','''### 3.5. Phần bổ trợ: BFS, DSU, Kruskal, Dijkstra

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

'''),('## 5. Độ phức tạp','''### Ví dụ D: Bảng `Num`/`Low` trên slide W10 s37, s48 (đồ thị có hướng, 11 đỉnh)

Cung: `1→2, 2→3, 3→1, 3→4, 4→6, 6→5, 6→7, 6→9, 7→9, 7→10, 9→4, 5→8, 8→11, 11→5` (đọc từ hình; tại đỉnh `6` xét `5` trước rồi mới đến `7`).

| `i` | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `Num[i]` | 1 | 2 | 3 | 4 | 6 | 5 | 9 | 7 | 10 | 11 | 8 |
| `Low[i]` | 1 | 1 | 1 | 4 | 6 | 4 | 4 | 6 | 4 | 11 | 6 |

Các đỉnh có `Num = Low` là `1, 4, 5, 10`, nên có **4 SCC**: `{1,2,3}`, `{4,6,7,9}`, `{5,8,11}`, `{10}`.

---

''')]
LOG['ch05a-do-thi-dfs-cay']=['Sửa khẳng định sai: Tarjan SCC vẫn đúng nếu dùng `Low[w]` thay `Num[w]`; chỉ bài đỉnh khớp mới sai.','Thay phản ví dụ `inStack` không tồn tại bằng phản ví dụ thật.','Nêu đúng lỗi ở giả mã đỉnh khớp (W10 s45): gốc có 1 con vẫn bị đánh dấu khớp.','Thêm BFS, DSU, Kruskal, Dijkstra (bổ trợ) và ví dụ bảng Num/Low của slide.']

P['ch05b-luong-cuc-dai-cap-ghep']=[
('- **Không đa thức**: Nếu dung lượng nguyên lớn nhất là $C$, Ford–Fulkerson tổng quát có thể lặp cỡ $O(f^*)$ lần','- **Không đa thức**: Nếu dung lượng nguyên lớn nhất là $C$, Ford–Fulkerson có thể phải lặp cỡ $C$ bước (W12 s18); tổng quát số bước $\\le f^*$ vì mỗi lần tăng ít nhất 1 đơn vị'),
]
ADD['ch05b-luong-cuc-dai-cap-ghep']=[('## 4. Ví dụ minh họa','''### 3.3. Cặp ghép cực đại KHÔNG trọng số — thuật toán Kuhn (đường mở)

Slide chỉ trình bày bản có trọng số, nhưng định nghĩa **đường mở** ở W12 s24 đủ để giải bản không trọng số: mỗi đỉnh trái chưa ghép thử tìm một đường mở, tìm được thì $|M|$ tăng 1. Độ phức tạp $O(|V| \\cdot |E|)$.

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

''')]
LOG['ch05b-luong-cuc-dai-cap-ghep']=['Thêm thuật toán Kuhn cho cặp ghép không trọng số.','Ghi đúng cách slide nêu số bước lặp của Ford–Fulkerson.']

P['ch07-xu-ly-xau']=[
('### Ví dụ A: Boyer–Moore trên chính xâu của slide W14 s5–s14\n\n- `T = "abacbacacbacacba"` (`N = 16`, 0-based `0..15`)','### Ví dụ A: Boyer–Moore trên xâu của slide W14 s5–s14\n\n- Slide chỉ hiện 12 ký tự đầu `abacbacacbac` (hình bị cắt ở mép phải). Ví dụ này nối thêm `acba` để có đủ ba lần khớp; 6 vị trí trượt đầu (`s = 0, 2, 3, 5, 7, 8`) trùng với hình ở s14.\n- `T = "abacbacacbacacba"` (`N = 16`, 0-based `0..15`)'),
('  - Khởi tạo `last[c] = 0` và kiểm tra `if last[p[i]] = 0` →','  - s8–s9 đánh chỉ số từ **1** (`Last[a] = 4, Last[b] = 3, Last[c] = 2`, `j = 4`), nên dùng `0` cho "không xuất hiện" là hợp lệ. Nhưng mã ở s15 lại đánh chỉ số từ **0** mà vẫn khởi tạo `last[c] = 0` và kiểm tra `if last[p[i]] = 0` →'),
]
LOG['ch07-xu-ly-xau']=['Ghi rõ xâu T trong ví dụ Boyer–Moore có 4 ký tự tự thêm, slide chỉ hiện 12 ký tự.','Giải thích đúng nguồn gốc lỗi `last = 0`: slide trộn chỉ số từ 1 với mã chỉ số từ 0.']

P['ch08-np-day-du']=[
('Dạng **tối ưu** là **NP-hard** (không thể kiểm chứng *"có chắc không tồn tại chu trình nào ngắn hơn nữa không?"* trong đa thức!).','Dạng **tối ưu** không phải bài toán quyết định nên không thuộc NPC theo định nghĩa; nó là **NP-hard**. Hiện cũng **chưa biết** cách kiểm chứng trong đa thức rằng không còn chu trình nào ngắn hơn.'),
]
LOG['ch08-np-day-du']=['Sửa cách nói "không thể kiểm chứng trong đa thức" thành "chưa biết cách" cho TSP tối ưu.']
P['ch01-gioi-thieu-va-stl']=[];LOG['ch01-gioi-thieu-va-stl']=['Đã đối chiếu với 29 slide, không phải sửa nội dung.']
P['ch06-hinh-hoc']=[];LOG['ch06-hinh-hoc']=['Đã đối chiếu với 33 slide và chạy thử mã, không phải sửa nội dung.']

P['00-tong-quan']=[
('- **Tài nguyên hình ảnh**: 42 slide công thức/sơ đồ gốc đã render và lưu tại `assets/`.\n',''),
('| 2 lần DFS (rerooting) |','| Đường kính: 2 lần DFS; tổng đường đi: DFS1 + DFS2 |'),
('| Longest Path / Sum Path on Tree | — | $O(|V| + |E|)$ | $O(|V|)$ |','| Đường đi dài nhất / Tổng đường đi trên cây | — | $O(|V| + |E|)$ | $O(|V|)$ |'),
('- **W12 s9–10**:','- **W10 s45**: gốc cây DFS chỉ có 1 con vẫn bị đánh dấu là đỉnh khớp.\n- **W12 s9–10**:'),
('- **W10 s38, s42','- **W8–9 s34, s50, s52**: truy vết đọc ô cơ sở chưa lưu (`-1`) nên bỏ sót phần tử cuối; s52 còn dừng vòng lặp quá sớm.\n- **W10 s38, s42'),
]
LOG['00-tong-quan']=['Bổ sung các lỗi slide mới phát hiện vào bảng tổng hợp.']

def build():
    os.makedirs(OUT,exist_ok=True)
    for n in sorted(P):
        t=open(f"{SRC}/{'lessons' if n.startswith('00') else 'bai-hoc'}/{n}.md",encoding='utf8').read().replace('\r\n','\n')
        def sub(a,b):
            nonlocal t
            assert t.count(a)==1,(n,t.count(a),a[:80]);t=t.replace(a,b)
        for a,b in P[n]: sub(a,b)
        for a,b in ADD.get(n,[]):
            assert t.count('\n'+a)==1,(n,t.count('\n'+a),a);t=t.replace('\n'+a,'\n'+b+a)
        t=re.sub(r'\n> \*\*Mã bài\*\*:.*\n(?:>.*\n)*','\n',t);t=re.sub(r'\n- \*\*Mã bài học\*\*:.*','',t)   # dòng dẫn tới tệp nội bộ của Antigravity
        t=re.sub(r'\]\(\.\./assets/','](../../../antigravity-knowledge/thuat-toan-ung-dung/assets/',t)
        t=re.sub(r'\]\(\.\./\.\./web-data/','](../../../antigravity-knowledge/web-data/',t)
        assert '(../lessons' not in t and '(../luyen-code' not in t and '(00-muc-luc' not in t,n
        t=t.rstrip()+'\n\n---\n\n## Ghi chú hiệu đính\n\nBản gốc do Antigravity soạn từ slide; Claude đối chiếu lại với slide, biên dịch và chạy thử mã C++.\n\n'+'\n'.join('- '+x for x in LOG[n])+'\n'
        open(f'{OUT}/{n}.md','w',encoding='utf8',newline='\n').write(t);print(n,len(t))
if __name__=='__main__': build()
