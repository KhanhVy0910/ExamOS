## q-ttud-lc-ch03-01

**Ý tưởng:** **quay lui**. Điền từng vị trí, thử mọi số chưa dùng, số nào sát với số trước thì bỏ qua ngay.

**Cây tìm kiếm với n = 4** (chỉ vẽ nhánh bắt đầu bằng 2):

```mermaid
flowchart TB
    R["2"] --> A["2 4"]
    R -. "1 sát 2, bỏ" .-> X1["2 1"]
    R -. "3 sát 2, bỏ" .-> X3["2 3"]
    A --> B["2 4 1"]
    A -. "3 sát 4, bỏ" .-> X4["2 4 3"]
    B --> C["2 4 1 3 ✓"]
```

Với $n=4$ có hai kết quả: `2 4 1 3` và `3 1 4 2`. Với $n=2,3$ không có hoán vị nào.

```cpp
#include <bits/stdc++.h>
using namespace std;

int n, p[10];
bool used[10], found = false;

void go(int i) {
    if (i > n) {
        found = true;
        for (int j = 1; j <= n; j++) cout << p[j] << (j < n ? ' ' : '\n');
        return;
    }
    for (int v = 1; v <= n; v++) {
        if (used[v] || (i > 1 && abs(v - p[i - 1]) == 1)) continue;
        used[v] = true; p[i] = v;
        go(i + 1);
        used[v] = false;                 // trả lại để nhánh khác dùng
    }
}

int main() {
    cin >> n;
    go(1);
    if (!found) cout << "NONE\n";
}
```

Thử $v$ từ nhỏ đến lớn nên kết quả tự ra theo thứ tự từ điển.

**Độ phức tạp:** nhiều nhất $n!$, với $n=8$ là 40320.

> **Dễ nhầm:** quên dòng `used[v] = false`. Khi đó chỉ ra được hoán vị đầu tiên.

## q-ttud-lc-ch03-02

**Ý tưởng:** mỗi hàng đặt đúng một hậu, nên chỉ cần chọn **cột** cho từng hàng. Đánh dấu cột và hai đường chéo đã bị chiếm.

**Nhận ra đường chéo:** ô (hàng $r$, cột $c$)

- Chéo xuống phải: $r-c$ không đổi.
- Chéo xuống trái: $r+c$ không đổi.

**Một lời giải với n = 4:** cột lần lượt là 2, 4, 1, 3.

```svg
<svg viewBox="0 0 330 170" width="330" height="170"><rect class="dim" x="10" y="5" width="40" height="40"/><rect class="on" x="50" y="5" width="40" height="40"/><rect class="dim" x="90" y="5" width="40" height="40"/><rect class="dim" x="130" y="5" width="40" height="40"/><rect class="dim" x="10" y="45" width="40" height="40"/><rect class="dim" x="50" y="45" width="40" height="40"/><rect class="dim" x="90" y="45" width="40" height="40"/><rect class="on" x="130" y="45" width="40" height="40"/><rect class="on" x="10" y="85" width="40" height="40"/><rect class="dim" x="50" y="85" width="40" height="40"/><rect class="dim" x="90" y="85" width="40" height="40"/><rect class="dim" x="130" y="85" width="40" height="40"/><rect class="dim" x="10" y="125" width="40" height="40"/><rect class="dim" x="50" y="125" width="40" height="40"/><rect class="on" x="90" y="125" width="40" height="40"/><rect class="dim" x="130" y="125" width="40" height="40"/><text x="70" y="31" text-anchor="middle">♛</text><text x="150" y="71" text-anchor="middle">♛</text><text x="30" y="111" text-anchor="middle">♛</text><text x="110" y="151" text-anchor="middle">♛</text><text x="190" y="60">Không hai hậu nào</text><text x="190" y="82">cùng cột hay</text><text x="190" y="104">cùng đường chéo</text></svg>
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int n, cnt = 0;
bool col[15], d1[30], d2[30];

void go(int r) {
    if (r == n) { cnt++; return; }
    for (int c = 0; c < n; c++) {
        if (col[c] || d1[r - c + n] || d2[r + c]) continue;
        col[c] = d1[r - c + n] = d2[r + c] = true;
        go(r + 1);
        col[c] = d1[r - c + n] = d2[r + c] = false;
    }
}

int main() {
    cin >> n;
    go(0);
    cout << cnt << "\n";
}
```

**Số cách:** n = 1: 1; 2: 0; 3: 0; 4: 2; 5: 10; 6: 4; 7: 40; 8: 92; 12: 14200.

> **Dễ nhầm:** $r-c$ có thể âm, phải cộng thêm $n$ để làm chỉ số mảng.

## q-ttud-lc-ch03-03

**Ý tưởng:** quay lui có **cận dưới**. Thử lần lượt thành phố kế tiếp, nhưng cắt nhánh khi chắc chắn không thể tốt hơn kết quả đang có.

**Cận dưới đơn giản:** gọi `cmin` là cạnh rẻ nhất. Đang đi được $k$ thành phố với chi phí $f$, còn phải đi $n-k+1$ cạnh nữa. Nếu

$$f+(n-k+1)\cdot cmin\ge\text{kết quả tốt nhất}$$

thì bỏ nhánh.

**Ví dụ cắt nhánh:** $n=4$, tốt nhất hiện tại là 20, `cmin = 3`. Mới đi 2 thành phố đã tốn 12: $12+3\cdot3=21\ge20$, bỏ ngay.

Với $n=15$, trường hợp xấu cận này có thể vẫn chậm, nên mã dưới dùng **quy hoạch động theo tập đã thăm**, chắc chắn đủ nhanh:

$$f[S][i]=\min_{j\in S,\,j\ne i}\big(f[S\setminus\{i\}][j]+C[j][i]\big)$$

$f[S][i]$ là chi phí nhỏ nhất đi từ 0, thăm đúng tập $S$, dừng ở $i$.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<vector<int>> c(n, vector<int>(n));
    for (auto &r : c) for (int &x : r) cin >> x;
    const int INF = 1e9;
    vector<vector<int>> f(1 << n, vector<int>(n, INF));
    f[1][0] = 0;                                   // mới ở thành phố 0
    for (int s = 1; s < (1 << n); s++)
        for (int i = 0; i < n; i++) {
            if (f[s][i] == INF) continue;
            for (int j = 0; j < n; j++)
                if (!(s >> j & 1))
                    f[s | 1 << j][j] = min(f[s | 1 << j][j], f[s][i] + c[i][j]);
        }
    int best = INF;
    for (int i = 1; i < n; i++) best = min(best, f[(1 << n) - 1][i] + c[i][0]);
    cout << best << "\n";
}
```

**Độ phức tạp:** $O(2^n n^2)$, với $n=15$ khoảng 7 triệu bước. Duyệt hết hoán vị là $14!\approx87$ tỉ.

**Bản nhánh cận để đối chiếu với bài giảng:**

```cpp
int n, c[20][20], x[20], cmin, best = 1e9, f = 0;
bool vis[20];
void Try(int k) {                              // chọn thành phố thứ k (k từ 1)
    for (int v = 1; v < n; v++) if (!vis[v]) {
        x[k] = v; vis[v] = true; f += c[x[k - 1]][v];
        if (k == n - 1) best = min(best, f + c[v][0]);
        else if (f + (n - k) * cmin < best) Try(k + 1);
        f -= c[x[k - 1]][v]; vis[v] = false;
    }
}
```

> **Dễ nhầm:** ma trận không đối xứng nên $C[j][i]$ và $C[i][j]$ khác nhau. Và nhớ cộng đoạn quay về 0.

## q-ttud-lc-ch03-04

**Ý tưởng:** quay lui chọn chỉ số tăng dần. Mỗi lần gọi, thử thêm một chỉ số lớn hơn chỉ số vừa chọn. Vì các số đều dương nên khi tổng vượt $S$ thì bỏ nhánh.

**Ví dụ:** dãy 1 2 3 4 5, $S=6$.

```mermaid
flowchart TB
    R["∅, còn 6"] --> A["{1}, còn 5"]
    R --> B["{2}, còn 4"]
    A --> A2["{1,2}, còn 3"] --> A3["{1,2,3} ✓"]
    A --> A5["{1,5} ✓"]
    B --> B4["{2,4} ✓"]
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int n, S, a[20];
vector<int> cur;
vector<vector<int>> res;

void go(int from, int left) {
    if (left == 0) { res.push_back(cur); return; }
    for (int i = from; i <= n; i++) {
        if (a[i] > left) continue;            // vượt tổng, bỏ
        cur.push_back(i);
        go(i + 1, left - a[i]);
        cur.pop_back();
    }
}

int main() {
    cin >> n >> S;
    for (int i = 1; i <= n; i++) cin >> a[i];
    go(1, S);
    cout << res.size() << "\n";
    for (auto &v : res) {
        for (size_t i = 0; i < v.size(); i++) cout << v[i] << (i + 1 < v.size() ? " " : "");
        cout << "\n";
    }
}
```

**Độ phức tạp:** nhiều nhất $2^{15}=32768$ tập.

**Vì sao dừng ngay khi `left == 0`:** mọi số đều dương, thêm nữa sẽ vượt. Nếu có số 0 hoặc số âm thì phải đi tiếp.

> **Dễ nhầm:** dùng `break` thay `continue` khi $a_i$ quá lớn. Dãy chưa sắp xếp nên số sau vẫn có thể vừa.

## q-ttud-lc-ch03-05

**Ý tưởng:** sinh thứ tự thăm $2n$ điểm bằng quay lui, chỉ đi tiếp khi hợp lệ:

| Điểm muốn đến | Điều kiện |
|---|---|
| Điểm đón $v\le n$ | Trên xe còn chỗ: `load < K` |
| Điểm trả $v>n$ | Khách $v-n$ đang ở trên xe |

**Cận dưới:** đã đi $k$ điểm với quãng đường $f$, còn $2n+1-k$ đoạn. Nếu $f+(2n+1-k)\cdot d_{min}\ge$ kết quả tốt nhất thì bỏ nhánh.

**Ví dụ n = 2, K = 1:** xe chỉ chở một người nên phải đón rồi trả ngay. Chỉ có hai lộ trình:

- 0 → 1 → 3 → 2 → 4 → 0: $2+1+2+1+2=8$
- 0 → 2 → 4 → 1 → 3 → 0: $4+1+4+1+3=13$

Kết quả 8.

```cpp
#include <bits/stdc++.h>
using namespace std;

int n, K, d[15][15], dmin = 1e9, best = 1e9;
bool vis[15];

void go(int k, int last, int load, int f) {            // đã thăm k điểm
    if (k == 2 * n) { best = min(best, f + d[last][0]); return; }
    if (f + (2 * n + 1 - k) * dmin >= best) return;    // cắt nhánh
    for (int v = 1; v <= 2 * n; v++) {
        if (vis[v]) continue;
        if (v <= n ? load == K : !vis[v - n]) continue;
        vis[v] = true;
        go(k + 1, v, load + (v <= n ? 1 : -1), f + d[last][v]);
        vis[v] = false;
    }
}

int main() {
    cin >> n >> K;
    for (int i = 0; i <= 2 * n; i++)
        for (int j = 0; j <= 2 * n; j++) {
            cin >> d[i][j];
            if (i != j) dmin = min(dmin, d[i][j]);
        }
    go(0, 0, 0, 0);
    cout << best << "\n";
}
```

**Độ phức tạp:** với $n=6$ có tối đa $\dfrac{12!}{2^6}\approx7{,}5$ triệu thứ tự hợp lệ, chạy tốt.

> **Dễ nhầm:** lộ trình đủ khi thăm **2n** điểm, không phải n.

## q-ttud-lc-ch03-06

**Ý tưởng:** đặt lần lượt từng miếng. Mỗi miếng thử hai hướng và mọi vị trí. Đặt được thì đánh dấu các ô, thử miếng kế. Kẹt thì gỡ ra thử chỗ khác.

**Một cách đặt cho phôi 4×4, miếng 4×2, 1×2, 2×3** (miếng 2×3 xoay thành 3×2):

```svg
<svg viewBox="0 0 330 170" width="330" height="170"><rect class="on" x="10" y="5" width="80" height="160"/><rect class="ok" x="90" y="5" width="80" height="40"/><rect class="dim" x="90" y="45" width="80" height="120"/><path class="lm" d="M50 5V165M130 5V165M10 45H170M10 85H170M10 125H170" stroke-dasharray="3 4"/><text x="50" y="90" text-anchor="middle">1</text><text x="130" y="30" text-anchor="middle">2</text><text x="130" y="110" text-anchor="middle">3, xoay</text><text x="190" y="70">8 + 2 + 6 = 16 ô</text><text x="190" y="92">vừa kín phôi</text></svg>
```

**Hai cách cắt nhánh:** tổng diện tích các miếng vượt $H\cdot W$ thì trả lời NO ngay. Đặt miếng **to trước** để sớm phát hiện bế tắc.

```cpp
#include <bits/stdc++.h>
using namespace std;

int H, W, n;
vector<pair<int, int>> p;
bool used[10][10];

bool fits(int x, int y, int h, int w) {
    if (x + h > H || y + w > W) return false;
    for (int i = x; i < x + h; i++)
        for (int j = y; j < y + w; j++) if (used[i][j]) return false;
    return true;
}
void fill_(int x, int y, int h, int w, bool v) {
    for (int i = x; i < x + h; i++)
        for (int j = y; j < y + w; j++) used[i][j] = v;
}
bool go(int k) {
    if (k == n) return true;
    for (int turn = 0; turn < 2; turn++) {
        int h = p[k].first, w = p[k].second;
        if (turn) { if (h == w) break; swap(h, w); }
        for (int x = 0; x + h <= H; x++)
            for (int y = 0; y + w <= W; y++)
                if (fits(x, y, h, w)) {
                    fill_(x, y, h, w, true);
                    if (go(k + 1)) return true;
                    fill_(x, y, h, w, false);
                }
    }
    return false;
}

int main() {
    cin >> H >> W >> n;
    p.resize(n);
    int area = 0;
    for (auto &q : p) { cin >> q.first >> q.second; area += q.first * q.second; }
    sort(p.begin(), p.end(), [](auto a, auto b) { return a.first * a.second > b.first * b.second; });
    cout << (area <= H * W && go(0) ? "YES" : "NO") << "\n";
}
```

> **Dễ nhầm:** khi xoay phải dùng kích thước **đã đổi** ở cả ba bước: kiểm tra, đánh dấu và gỡ dấu.

## q-ttud-lc-ch03-07

**Ý tưởng:** chia thành hai câu hỏi độc lập.

1. **Một xe chở tập khách $S$ thì đi ngắn nhất bao nhiêu?** Giống bài người du lịch, tính `tour[S]`.
2. **Chia các khách thành tối đa K nhóm thế nào?** Tách từng nhóm ra khỏi tập còn lại.

$$g[k][S]=\min_{T\subseteq S}\big(g[k-1][S\setminus T]+tour[T]\big),\quad\text{tổng nhu cầu của }T\le Q$$

**Ví dụ:** nhu cầu 3, 2, 1, tải 4, hai xe. Khách 1 và 2 cộng lại 5 vượt tải nên phải khác xe.

| Cách chia | Quãng đường |
|---|---|
| {1} và {2, 3} | $5+5$ và $4+1+3$, tổng **18** |
| {1, 3} và {2} | $5+6+3$ và $4+4$, tổng 22 |

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, K, Q;
    cin >> n >> K >> Q;
    vector<int> d(n);
    for (int &x : d) cin >> x;
    vector<vector<int>> c(n + 1, vector<int>(n + 1));
    for (auto &r : c) for (int &x : r) cin >> x;
    const int INF = 1e9;
    int full = 1 << n;
    // f[S][i]: rời kho, giao xong tập S, đang ở khách i
    vector<vector<int>> f(full, vector<int>(n, INF));
    vector<int> tour(full, INF), load(full, 0);
    tour[0] = 0;
    for (int i = 0; i < n; i++) f[1 << i][i] = c[0][i + 1];
    for (int s = 1; s < full; s++)
        for (int i = 0; i < n; i++) {
            if (s >> i & 1) load[s] += d[i];
            if (f[s][i] == INF) continue;
            tour[s] = min(tour[s], f[s][i] + c[i + 1][0]);
            for (int j = 0; j < n; j++) if (!(s >> j & 1))
                f[s | 1 << j][j] = min(f[s | 1 << j][j], f[s][i] + c[i + 1][j + 1]);
        }
    vector<int> g(full, INF);
    g[0] = 0;
    for (int k = 0; k < K; k++) {                     // thêm một xe
        vector<int> h = g;                            // xe này có thể không dùng
        for (int s = 1; s < full; s++)
            for (int t = s; t; t = (t - 1) & s)       // duyệt mọi tập con của s
                if (load[t] <= Q && g[s ^ t] < INF) h[s] = min(h[s], g[s ^ t] + tour[t]);
        g = h;
    }
    cout << (g[full - 1] >= INF ? -1 : g[full - 1]) << "\n";
}
```

**Độ phức tạp:** $O(2^nn^2+K\cdot3^n)$, với $n=8$ chỉ vài chục nghìn bước.

**So với quay lui trong bài giảng:** quay lui chọn điểm đầu cho từng xe theo thứ tự tăng để không đếm trùng các xe giống nhau, rồi nối tiếp từng điểm và cắt nhánh bằng cận dưới. Kết quả như nhau, cách trên ngắn và chắc hơn khi $n$ nhỏ.

> **Dễ nhầm:** bắt buộc dùng đủ K xe. Đề cho phép để xe trống.

## q-ttud-lc-ch04a-01

**Ý tưởng tham lam:** luôn chọn công việc **kết thúc sớm nhất** trong số còn làm được. Kết thúc sớm thì chừa nhiều chỗ cho việc sau.

**Ví dụ:** năm việc, đã xếp theo giờ kết thúc.

```svg
<svg viewBox="0 0 520 170" width="520" height="170"><path class="l" d="M40 140H500"/><rect class="ok" x="130" y="10" width="90" height="20"/><rect class="dim" x="175" y="36" width="135" height="20"/><rect class="ok" x="265" y="62" width="135" height="20"/><rect class="dim" x="355" y="88" width="90" height="20"/><rect class="dim" x="85" y="114" width="405" height="20"/><text x="175" y="25" text-anchor="middle">2–4 chọn</text><text x="242" y="51" text-anchor="middle">3–6 bỏ</text><text x="332" y="77" text-anchor="middle">5–8 chọn</text><text x="400" y="103" text-anchor="middle">7–9 bỏ</text><text x="287" y="129" text-anchor="middle">1–10 bỏ</text><text x="85" y="158" text-anchor="middle">1</text><text x="220" y="158" text-anchor="middle">4</text><text x="400" y="158" text-anchor="middle">8</text><text x="490" y="158" text-anchor="middle">10</text></svg>
```

Kết quả 2 việc.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<int, int>> v(n);                    // (kết thúc, bắt đầu)
    for (auto &x : v) cin >> x.second >> x.first;
    sort(v.begin(), v.end());
    int cnt = 0, last = -1;
    for (auto &x : v)
        if (x.second >= last) { cnt++; last = x.first; }
    cout << cnt << "\n";
}
```

**Vì sao đúng:** lấy một lời giải tối ưu bất kỳ, thay việc đầu tiên của nó bằng việc kết thúc sớm nhất. Vẫn không giao nhau, số việc không đổi. Lặp lại cho các việc sau là ra đúng lời giải tham lam.

**Độ phức tạp:** O(n log n).

> **Các cách chọn sai:** việc bắt đầu sớm nhất, vì có thể là việc rất dài như 1–10. Việc ngắn nhất, vì có thể nằm đè lên hai việc khác.

## q-ttud-lc-ch04a-02

**Ý tưởng:** xếp các việc theo hạn chót tăng dần. Nhận dần từng việc vào danh sách. Khi số việc đã nhận **vượt quá hạn** thì bỏ việc lợi nhuận thấp nhất. Dùng hàng đợi ưu tiên nhỏ nhất để lấy nhanh việc đó.

**Chạy tay:** (hạn, lợi nhuận) là (1,10), (1,40), (1,30), (4,20).

| Xét | Danh sách giữ lại | Ghi chú |
|---|---|---|
| hạn 1, 10 | 10 | |
| hạn 1, 40 | ~~10~~ 40 | 2 việc > hạn 1, bỏ 10 |
| hạn 1, 30 | ~~30~~ 40 | bỏ 30 |
| hạn 4, 20 | 40, 20 | 2 việc ≤ hạn 4 |

Tổng 60.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<int, int>> v(n);
    for (auto &x : v) cin >> x.first >> x.second;
    sort(v.begin(), v.end());
    priority_queue<int, vector<int>, greater<int>> keep;   // nhỏ nhất ở đỉnh
    long long sum = 0;
    for (auto &[d, p] : v) {
        keep.push(p);
        sum += p;
        if ((int)keep.size() > d) { sum -= keep.top(); keep.pop(); }
    }
    cout << sum << "\n";
}
```

**Vì sao đúng:** các việc hạn không quá $d$ phải nằm gọn trong $d$ ô thời gian đầu. Thừa một việc thì bỏ việc rẻ nhất là thiệt ít nhất.

**Độ phức tạp:** O(n log n).

**Cách khác hay dạy:** xếp lợi nhuận giảm dần, đặt mỗi việc vào ô trống muộn nhất còn kịp hạn. Tìm ô trống bằng cấu trúc hợp nhất tập hợp.

## q-ttud-lc-ch04a-03

**Ý tưởng:** dây nào nối sớm thì bị tính tiền lại ở mọi lần nối sau. Vì vậy luôn nối **hai sợi ngắn nhất**. Đây chính là cách dựng cây Huffman.

**Ví dụ:** dây 4, 3, 2, 6.

```mermaid
flowchart BT
    A["2"] --> P["5<br/>trả 5"]
    B["3"] --> P
    P --> Q["9<br/>trả 9"]
    C["4"] --> Q
    Q --> R["15<br/>trả 15"]
    D["6"] --> R
```

Tổng $5+9+15=29$.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n;
    cin >> n;
    priority_queue<long long, vector<long long>, greater<long long>> pq;
    for (long long x; n-- && cin >> x; ) pq.push(x);
    long long cost = 0;
    while (pq.size() > 1) {
        long long a = pq.top(); pq.pop();
        long long b = pq.top(); pq.pop();
        cost += a + b;
        pq.push(a + b);
    }
    cout << cost << "\n";
}
```

**Độ phức tạp:** O(n log n).

> **Dễ nhầm:** sắp xếp một lần rồi nối dồn từ trái sang. Với 1, 1, 1, 1 cách đó tốn $2+3+4=9$, còn đúng là $2+2+4=8$. Sợi vừa nối phải được đưa lại để so sánh.

## q-ttud-lc-ch04a-04

**Hai phần tách nhau:**

1. **Người thu ngân:** xếp mệnh giá giảm dần, lấy được bao nhiêu thì lấy: `x / d` đồng rồi còn `x % d`.
2. **Ít nhất:** quy hoạch động, $f[s]=1+\min_d f[s-d]$.

**Ví dụ cho thấy tham lam sai:** đổi 140 với 1, 10, 21, 34, 70, 100.

| Cách | Các đồng | Số đồng |
|---|---|---|
| Thu ngân | 100 + 34 + 1·6 | **8** |
| Tối ưu | 70 + 70 | **2** |

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, x;
    cin >> n >> x;
    vector<int> d(n);
    for (int &v : d) cin >> v;
    sort(d.rbegin(), d.rend());

    int left = x, greedy = 0;
    for (int v : d) { greedy += left / v; left %= v; }
    if (left > 0) greedy = -1;                  // bị kẹt

    const int INF = 1e9;
    vector<int> f(x + 1, INF);
    f[0] = 0;
    for (int s = 1; s <= x; s++)
        for (int v : d)
            if (v <= s && f[s - v] < INF) f[s] = min(f[s], f[s - v] + 1);
    cout << greedy << ' ' << (f[x] < INF ? f[x] : -1) << "\n";
}
```

**Độ phức tạp:** O(n·x).

**Khi nào tham lam đúng:** hệ tiền thực tế như 1, 2, 5, 10, 20, 50 được thiết kế để tham lam luôn tối ưu. Hệ bất kỳ thì không chắc.

> **Dễ nhầm:** tham lam bị kẹt không có nghĩa là không đổi được. Ví dụ mệnh giá 3, 4 đổi 6: tham lam lấy 4 rồi kẹt, nhưng 3 + 3 vẫn được.

## q-ttud-lc-ch04a-05

**Ý tưởng:** viết một hàm chung nhận **thứ tự xét**, rồi gọi ba lần với ba cách sắp xếp.

**Ví dụ:** túi 11, vật (W, C): (4, 9), (5, 10), (6, 18), (10, 27).

| Chiến lược | Thứ tự xét | Lấy | Giá trị |
|---|---|---|---|
| 1. Giá trị giảm | 27, 18, 10, 9 | vật 4 | 27 |
| 2. Nhẹ trước | 4, 5, 6, 10 | vật 1, 2 | 19 |
| 3. Tỉ số giảm | 3,0; 2,7; 2,25; 2,0 | vật 3, 1 | 27 |
| 4. Tốt nhất | | | 27 |

Tối ưu thật là vật 2 và 3, giá trị **28**. Cả bốn cách tham lam đều hụt.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n; long long b;
    cin >> n >> b;
    vector<long long> W(n), C(n);
    for (int i = 0; i < n; i++) cin >> W[i] >> C[i];
    vector<int> id(n);
    auto run = [&](auto better) {
        iota(id.begin(), id.end(), 0);
        stable_sort(id.begin(), id.end(), better);    // giữ thứ tự chỉ số khi bằng nhau
        long long left = b, val = 0;
        for (int i : id) if (W[i] <= left) { left -= W[i]; val += C[i]; }
        return val;
    };
    long long g1 = run([&](int i, int j) { return C[i] > C[j]; });
    long long g2 = run([&](int i, int j) { return W[i] < W[j]; });
    long long g3 = run([&](int i, int j) { return C[i] * W[j] > C[j] * W[i]; });
    cout << g1 << ' ' << g2 << ' ' << g3 << ' ' << max({g1, g2, g3}) << "\n";
}
```

**Hai chi tiết quan trọng**

- So sánh tỉ số bằng **nhân chéo** $C_iW_j>C_jW_i$ để không dùng số thực. Tích tối đa $10^{18}$, vừa `long long`.
- `stable_sort` giữ nguyên thứ tự ban đầu khi bằng nhau, đúng yêu cầu chỉ số nhỏ xét trước.

**Độ phức tạp:** O(n log n).

## q-ttud-lc-ch04b-01

**Ý tưởng:** chia đôi số mũ. $a^b=(a^{b/2})^2$, nếu $b$ lẻ thì nhân thêm $a$. Số mũ $10^{18}$ chỉ cần khoảng 60 bước.

**Chạy tay với $2^{10}\bmod1000$:** $10=1010_2$.

| Bit của b (từ phải) | base | Nhân vào kết quả? | Kết quả |
|---|---|---|---|
| 0 | 2 | không | 1 |
| 1 | 4 | có | 4 |
| 0 | 16 | không | 4 |
| 1 | 256 | có | 1024 → **24** |

```cpp
#include <iostream>
using namespace std;

int main() {
    long long a, b, m;
    cin >> a >> b >> m;
    long long res = 1 % m;             // để m = 1 cho ra 0
    a %= m;
    while (b > 0) {
        if (b & 1) res = res * a % m;
        a = a * a % m;
        b >>= 1;
    }
    cout << res << "\n";
}
```

**Độ phức tạp:** O(log b).

> **Dễ nhầm:** quên `a %= m` ở đầu. $a$ tới $10^{18}$, bình phương sẽ tràn. Và khi $m=1$ thì mọi kết quả là 0, nên khởi tạo `1 % m`.

## q-ttud-lc-ch04b-02

**Ý tưởng:** đếm trong lúc **sắp xếp trộn**. Khi trộn hai nửa đã sắp xếp, nếu lấy một phần tử bên phải trước thì nó nhỏ hơn **mọi** phần tử còn lại bên trái, cộng thêm ngần ấy cặp.

```mang
Trộn: 2 < 3 nên lấy 2, bên trái còn 3 số, thêm 3 nghịch thế
trái | *3 5 8
phải | *2 6 7
Lấy 3, 5. Rồi 6 < 8, bên trái còn 1 số, thêm 1
trái | ~3 ~5 *8
phải | ~2 *6 7
Lấy 7 trước 8, thêm 1. Tổng 5 nghịch thế
trái | ~3 ~5 *8
phải | ~2 ~6 *7
```

```cpp
#include <bits/stdc++.h>
using namespace std;

vector<int> a, tmp;

long long sortCount(int l, int r) {                // nửa khoảng [l, r)
    if (r - l < 2) return 0;
    int m = (l + r) / 2;
    long long cnt = sortCount(l, m) + sortCount(m, r);
    for (int i = l, j = m, k = l; k < r; k++) {
        if (j == r || (i < m && a[i] <= a[j])) tmp[k] = a[i++];
        else { tmp[k] = a[j++]; cnt += m - i; }    // a[j] nhỏ hơn cả m - i số bên trái
    }
    copy(tmp.begin() + l, tmp.begin() + r, a.begin() + l);
    return cnt;
}

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n;
    cin >> n;
    a.resize(n); tmp.resize(n);
    for (int &x : a) cin >> x;
    cout << sortCount(0, n) << "\n";
}
```

**Độ phức tạp:** O(n log n), còn đếm từng cặp là O(n²).

> **Dễ nhầm:** dùng `<` thay `<=` khi so sánh. Hai số bằng nhau sẽ bị tính là nghịch thế. Và kết quả có thể tới $2\cdot10^{10}$, phải dùng `long long`.

## q-ttud-lc-ch04b-03

**Ý tưởng chia để trị:** chia đôi dãy. Đoạn tốt nhất nằm ở một trong ba nơi: hẳn bên trái, hẳn bên phải, hoặc **vắt qua giữa**. Trường hợp vắt qua giữa bằng tổng lớn nhất kéo từ giữa sang trái cộng với tổng lớn nhất kéo từ giữa sang phải.

**Ví dụ:** dãy −2 1 −3 4 | −1 2 1 −5 4

- Bên trái tốt nhất: 4. Bên phải tốt nhất: 4.
- Vắt qua: kéo trái được 4, kéo phải $-1+2+1=2$, tổng **6**.

```cpp
#include <bits/stdc++.h>
using namespace std;

vector<long long> a;

long long best(int l, int r) {                     // đoạn [l, r]
    if (l == r) return a[l];
    int m = (l + r) / 2;
    long long L = LLONG_MIN, R = LLONG_MIN, s = 0;
    for (int i = m; i >= l; i--) { s += a[i]; L = max(L, s); }
    s = 0;
    for (int i = m + 1; i <= r; i++) { s += a[i]; R = max(R, s); }
    return max({best(l, m), best(m + 1, r), L + R});
}

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n;
    cin >> n;
    a.resize(n);
    for (auto &x : a) cin >> x;
    cout << best(0, n - 1) << "\n";
}
```

**Độ phức tạp:** O(n log n).

**Cách O(n) của Kadane:** đi từ trái sang, giữ tổng tốt nhất **kết thúc tại vị trí hiện tại**: `cur = max(a[i], cur + a[i])`. Ngắn hơn và nhanh hơn, xem bài đoạn con ở chương quy hoạch động.

> **Dễ nhầm:** khởi tạo kết quả bằng 0. Dãy toàn số âm thì đáp án phải âm, vì đoạn con không được rỗng.

## q-ttud-lc-ch04b-04

**Ý tưởng:** dãy đã sắp xếp nên dùng tìm kiếm nhị phân hai lần.

- `lower_bound`: vị trí đầu tiên có giá trị **≥ x**.
- `upper_bound`: vị trí đầu tiên có giá trị **> x**.
- Số lần xuất hiện là hiệu hai vị trí.

```mang
x = 4: lower ở vị trí 2, upper ở vị trí 4, có 2 lần
vị trí | 1 2 3 4 5
a | 2 *4 *4 !7 9
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> a(n);
    for (int &x : a) cin >> x;
    while (q--) {
        int x;
        cin >> x;
        auto lo = lower_bound(a.begin(), a.end(), x);
        auto hi = upper_bound(a.begin(), a.end(), x);
        if (lo == hi) cout << "-1 0\n";
        else cout << lo - a.begin() + 1 << ' ' << hi - lo << "\n";
    }
}
```

**Tự viết `lower_bound`:**

```cpp
int firstGE(const vector<int> &a, int x) {
    int l = 0, r = a.size();             // đáp án nằm trong [l, r]
    while (l < r) {
        int m = (l + r) / 2;
        if (a[m] >= x) r = m;            // m có thể là đáp án, giữ lại
        else l = m + 1;
    }
    return l;
}
```

**Độ phức tạp:** O(log n) mỗi truy vấn.

> **Dễ nhầm:** tìm được một vị trí bằng x rồi dò sang hai bên. Dãy toàn số giống nhau thì mỗi truy vấn thành O(n).

## q-ttud-lc-ch04b-05

**Ý tưởng:** **tìm kiếm nhị phân trên đáp án**. Đoạn càng dài thì cắt được càng ít. Vậy có một ngưỡng: dưới ngưỡng thì đủ $k$ đoạn, trên ngưỡng thì thiếu. Tìm ngưỡng đó.

Số đoạn cắt được với độ dài $L$: $\sum\lfloor a_i/L\rfloor$.

**Ví dụ:** gỗ 802, 743, 457, 539, cần 11 đoạn.

| L | Số đoạn | Đủ 11? |
|---|---|---|
| 200 | 4 + 3 + 2 + 2 = 11 | đủ |
| 201 | 3 + 3 + 2 + 2 = 10 | thiếu |

Đáp án 200.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n; long long k;
    cin >> n >> k;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    long long l = 0, r = *max_element(a.begin(), a.end());
    while (l < r) {
        long long m = (l + r + 1) / 2, cnt = 0;     // làm tròn lên để không lặp mãi
        for (long long x : a) cnt += x / m;
        if (cnt >= k) l = m;                        // đủ, thử dài hơn
        else r = m - 1;
    }
    cout << l << "\n";
}
```

**Độ phức tạp:** O(n log max a), khoảng 30 lần duyệt.

> **Dễ nhầm:** lấy `m = (l + r) / 2` cùng với `l = m`. Khi $r=l+1$ thì $m=l$, vòng lặp chạy mãi.

## q-ttud-lc-ch04b-06

**Ý tưởng:** $g(x)=x^3+ax$ **tăng dần** khi $x>0$. Tìm chỗ $g(x)=b$ bằng cách chia đôi khoảng chứa nghiệm.

- Cận dưới 0: $g(0)=0<b$.
- Cận trên 1000: $g(1000)\ge10^9\ge b$.
- Thử điểm giữa. $g$ nhỏ hơn $b$ thì nghiệm ở nửa phải, ngược lại ở nửa trái.

**Ví dụ $a=0,\ b=8$:** thử 500, 250, … khoảng thu hẹp dần quanh 2.

```cpp
#include <cstdio>

int main() {
    double a, b;
    scanf("%lf %lf", &a, &b);
    double l = 0, r = 1000;
    for (int it = 0; it < 100; it++) {          // mỗi lần khoảng giảm một nửa
        double m = (l + r) / 2;
        if (m * m * m + a * m < b) l = m;
        else r = m;
    }
    printf("%.4f\n", (l + r) / 2);
}
```

**Vì sao lặp 100 lần:** sau 100 lần khoảng còn $1000/2^{100}$, nhỏ hơn độ chính xác của `double`. Lặp theo số lần cố định an toàn hơn điều kiện `r - l > eps`, vì với `eps` quá nhỏ vòng lặp có thể không dừng.

## q-ttud-lc-ch04b-07

**Ý tưởng:** $G(80)$ dài hơn $10^{16}$ ký tự, không thể tạo ra. Nhưng $G(n)$ là $G(n-2)$ nối với $G(n-1)$, nên chỉ cần biết vị trí $i$ rơi vào phần nào rồi **đi tiếp vào phần đó**.

- $i\le|G(n-2)|$: tìm ký tự thứ $i$ của $G(n-2)$.
- Ngược lại: tìm ký tự thứ $i-|G(n-2)|$ của $G(n-1)$.

**Chạy tay (n = 6, i = 5):** độ dài lần lượt 1, 1, 2, 3, 5, 8.

```mang
G(6) = G(4) nối G(5) = BAB ABBAB. Vị trí 5 thuộc phần sau, thành vị trí 2 của G(5)
vị trí | 1 2 3 4 5 6 7 8
G(6) | ~B ~A ~B A *B B A B
G(5) = G(3) nối G(4) = AB BAB. Vị trí 2 thuộc phần đầu, là vị trí 2 của G(3) = AB, được B
vị trí | 1 2 3 4 5
G(5) | A *B ~B ~A ~B
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    vector<long long> len(81);
    len[1] = len[2] = 1;
    for (int i = 3; i <= 80; i++) len[i] = len[i - 1] + len[i - 2];
    int t;
    cin >> t;
    while (t--) {
        int n; long long i;
        cin >> n >> i;
        while (n > 2) {
            if (i <= len[n - 2]) n -= 2;
            else { i -= len[n - 2]; n -= 1; }
        }
        cout << (n == 1 ? 'A' : 'B') << "\n";
    }
}
```

**Độ phức tạp:** nhiều nhất $n$ bước mỗi truy vấn.

> **Dễ nhầm:** đảo thứ tự hai phần. Đề ghép $G(n-2)$ **trước**, $G(n-1)$ sau.

## q-ttud-lc-ch04b-08

**Ý tưởng:** một bước của Fibonacci viết được thành phép nhân ma trận:

$$\begin{pmatrix}F(n+1)\\F(n)\end{pmatrix}=\begin{pmatrix}1&1\\1&0\end{pmatrix}\begin{pmatrix}F(n)\\F(n-1)\end{pmatrix}$$

Lặp $n$ lần là nâng ma trận lên lũy thừa $n$:

$$\begin{pmatrix}1&1\\1&0\end{pmatrix}^n=\begin{pmatrix}F(n+1)&F(n)\\F(n)&F(n-1)\end{pmatrix}$$

Tính lũy thừa bằng chia đôi số mũ như bài $a^b\bmod m$.

**Kiểm tra nhỏ:** $\begin{pmatrix}1&1\\1&0\end{pmatrix}^2=\begin{pmatrix}2&1\\1&1\end{pmatrix}$, cho $F(3)=2,\ F(2)=1,\ F(1)=1$, đúng.

```cpp
#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1000000007;
typedef array<array<long long, 2>, 2> Mat;

Mat mul(const Mat &a, const Mat &b) {
    Mat c{};
    for (int i = 0; i < 2; i++)
        for (int j = 0; j < 2; j++)
            for (int k = 0; k < 2; k++)
                c[i][j] = (c[i][j] + a[i][k] * b[k][j]) % MOD;
    return c;
}

int main() {
    long long n;
    cin >> n;
    Mat res{}, base{};
    res[0][0] = res[1][1] = 1;                       // ma trận đơn vị
    base[0][0] = base[0][1] = base[1][0] = 1;
    for (; n > 0; n >>= 1) {
        if (n & 1) res = mul(res, base);
        base = mul(base, base);
    }
    cout << res[0][1] << "\n";
}
```

**Độ phức tạp:** O(log n), khoảng 60 bước với $n=10^{18}$.

## q-ttud-lc-ch04c-01

**Ý tưởng:** với mỗi vật chỉ có hai lựa chọn: lấy hoặc không. Gọi $f[j]$ là giá trị lớn nhất với sức chứa $j$:

$$f[j]=\max(f[j],\ f[j-w_i]+v_i)$$

**Chạy tay:** túi 11, vật (4, 9), (5, 10), (6, 18), (10, 27).

```mang
Mỗi hàng là f sau khi xét thêm một vật
sức chứa | 0 1 2 3 4 5 6 7 8 9 10 11
vật 1 | 0 0 0 0 *9 9 9 9 9 9 9 9
vật 2 | 0 0 0 0 9 *10 10 10 10 *19 19 19
vật 3 | 0 0 0 0 9 10 *18 18 18 19 *27 *28
vật 4 | 0 0 0 0 9 10 18 18 18 19 27 !28
```

$f[11]=28$ lấy vật 2 và 3: nặng $5+6=11$, giá trị $10+18$.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, W;
    cin >> n >> W;
    vector<long long> f(W + 1, 0);
    while (n--) {
        int w; long long v;
        cin >> w >> v;
        for (int j = W; j >= w; j--)          // đi từ lớn về nhỏ
            f[j] = max(f[j], f[j - w] + v);
    }
    cout << f[W] << "\n";
}
```

**Vì sao duyệt j từ lớn về nhỏ:** để $f[j-w]$ còn là giá trị **trước** khi xét vật này. Duyệt từ nhỏ lên thì vật bị lấy nhiều lần, thành bài cái túi không giới hạn.

**Độ phức tạp:** O(n·W).

## q-ttud-lc-ch04c-02

**Cách cơ bản O(n²):** $L[i]$ là độ dài dãy tăng dài nhất **kết thúc tại** $i$: $L[i]=1+\max L[j]$ với $j<i,\ a_j<a_i$.

**Cách O(n log n):** giữ mảng `tail`, ô thứ $k$ là **giá trị cuối nhỏ nhất** của các dãy tăng dài $k$. Số cuối càng nhỏ thì càng dễ nối tiếp.

Với mỗi $x$: tìm ô đầu tiên có giá trị **≥ x** rồi thay bằng $x$. Không có thì thêm vào cuối.

**Chạy tay với 10 9 2 5 3 7 101 18**

```mang
10, 9, 2: mỗi số nhỏ hơn thay số trước
tail | *2
5 thêm vào, rồi 3 thay 5
tail | 2 *3
7 và 101 thêm vào
tail | 2 3 *7 *101
18 thay 101, độ dài 4
tail | 2 3 7 *18
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> tail;
    while (n--) {
        int x;
        cin >> x;
        auto it = lower_bound(tail.begin(), tail.end(), x);
        if (it == tail.end()) tail.push_back(x);
        else *it = x;
    }
    cout << tail.size() << "\n";
}
```

> **Dễ nhầm:** tưởng `tail` là dãy con cần tìm. Nó chỉ cho đúng **độ dài**. Và dùng `upper_bound` thì ra dãy **không giảm** chứ không phải tăng chặt.

## q-ttud-lc-ch04c-03

**Ý tưởng:** $L[i][j]$ là độ dài dãy con chung dài nhất của $i$ ký tự đầu X và $j$ ký tự đầu Y.

- $X_i=Y_j$: dùng cả hai, $L[i][j]=L[i-1][j-1]+1$.
- Khác nhau: bỏ một bên, $L[i][j]=\max(L[i-1][j],\ L[i][j-1])$.

**Bảng với X = abcb, Y = bdcab**

| | ∅ | b | d | c | a | b |
|---|---|---|---|---|---|---|
| ∅ | 0 | 0 | 0 | 0 | 0 | 0 |
| a | 0 | 0 | 0 | 0 | **1** | 1 |
| b | 0 | **1** | 1 | 1 | 1 | **2** |
| c | 0 | 1 | 1 | **2** | 2 | 2 |
| b | 0 | **1** | 1 | 2 | 2 | **3** |

Ô in đậm là chỗ hai ký tự bằng nhau. Đáp án 3, dãy `bcb`.

```cpp
#include <bits/stdc++.h>
using namespace std;

int L[1005][1005];

int main() {
    string x, y;
    cin >> x >> y;
    for (size_t i = 1; i <= x.size(); i++)
        for (size_t j = 1; j <= y.size(); j++)
            L[i][j] = x[i - 1] == y[j - 1] ? L[i - 1][j - 1] + 1
                                           : max(L[i - 1][j], L[i][j - 1]);
    cout << L[x.size()][y.size()] << "\n";
}
```

**Độ phức tạp:** O(|X|·|Y|).

> **Dễ nhầm:** xâu C++ đánh số từ 0 còn bảng đánh từ 1, nên so sánh `x[i-1]` với `y[j-1]`.

## q-ttud-lc-ch04c-04

**Ý tưởng:** $f[s]$ là số đồng ít nhất để đổi $s$. Đồng cuối cùng là $d$ thì trước đó phải đổi $s-d$:

$$f[0]=0,\qquad f[s]=1+\min_{d\le s}f[s-d]$$

**Ví dụ nhỏ:** mệnh giá 1, 3, 4, đổi 6.

| s | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| f | 0 | 1 | 2 | 1 | 1 | 2 | **2** |

$f[6]=1+\min(f[5],f[3],f[2])=1+1=2$, tức 3 + 3. Tham lam lấy 4 + 1 + 1 mất 3 đồng.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, X;
    cin >> n >> X;
    vector<int> d(n);
    for (int &v : d) cin >> v;
    const int INF = 1e9;
    vector<int> f(X + 1, INF);
    f[0] = 0;
    for (int s = 1; s <= X; s++)
        for (int v : d)
            if (v <= s) f[s] = min(f[s], f[s - v] + 1);
    cout << (f[X] >= INF ? -1 : f[X]) << "\n";
}
```

**Độ phức tạp:** O(n·X), tối đa $10^7$.

> **Dễ nhầm:** chọn INF là `INT_MAX`, cộng 1 sẽ tràn thành số âm. Dùng $10^9$ là an toàn.

## q-ttud-lc-ch04c-05

**Ý tưởng:** $f[s]$ là số cách đổi $s$. Xét **từng mệnh giá một**: $f[s]\mathrel{+}=f[s-d]$.

**Thứ tự vòng lặp quyết định ý nghĩa:**

| Vòng ngoài | Đếm được gì |
|---|---|
| Mệnh giá | Tổ hợp, 1+2 và 2+1 là một. **Đúng đề** |
| Số tiền | Hoán vị, 1+2 và 2+1 là hai |

**Chạy tay:** mệnh giá 1, 2, 5, đổi 5.

```mang
s | 0 1 2 3 4 5
sau đồng 1 | 1 1 1 1 1 1
sau đồng 2 | 1 1 2 2 3 3
sau đồng 5 | 1 1 2 2 3 *4
```

Bốn cách: 5; 2+2+1; 2+1+1+1; 1+1+1+1+1.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    const int MOD = 1000000007;
    int n, x;
    cin >> n >> x;
    vector<int> f(x + 1, 0);
    f[0] = 1;                                 // một cách đổi 0 đồng: không lấy gì
    while (n--) {
        int d;
        cin >> d;
        for (int s = d; s <= x; s++) f[s] = (f[s] + f[s - d]) % MOD;
    }
    cout << f[x] << "\n";
}
```

Vòng $s$ đi từ **nhỏ lên lớn** để mỗi đồng được dùng nhiều lần.

**Độ phức tạp:** O(n·x).

## q-ttud-lc-ch04c-06

**Ý tưởng Kadane:** gọi `cur` là tổng lớn nhất của đoạn **kết thúc tại** $i$. Hoặc nối vào đoạn trước, hoặc bắt đầu mới tại $i$. Nối chỉ có lợi khi tổng trước đó **dương**.

**Hai quy tắc phụ của đề:**

- R nhỏ nhất: chỉ cập nhật kết quả khi **lớn hơn hẳn**.
- Đoạn ngắn nhất: khi tổng trước bằng 0 thì bắt đầu mới, không kéo dài vô ích.

**Chạy tay**

```mang
vị trí | 1 2 3 4 5 6 7 8 9
a | -2 1 -3 4 -1 2 1 -5 4
cur | -2 1 -2 *4 3 5 !6 1 5
bắt đầu | 1 2 2 4 4 4 4 4 4
```

Lớn nhất 6, từ 4 đến 7.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n;
    cin >> n;
    long long cur = 0, best = LLONG_MIN;
    int start = 1, L = 1, R = 1;
    for (int i = 1; i <= n; i++) {
        long long x;
        cin >> x;
        if (cur <= 0) { cur = x; start = i; }     // bỏ phần trước, kể cả khi bằng 0
        else cur += x;
        if (cur > best) { best = cur; L = start; R = i; }
    }
    cout << best << ' ' << L << ' ' << R << "\n";
}
```

**Độ phức tạp:** O(n), không cần lưu mảng.

> **Dễ nhầm:** viết `cur < 0`. Dãy `1 -1 5` khi đó cho đoạn 1–3, trong khi đoạn 3–3 ngắn hơn mà cùng tổng 5.

## q-ttud-lc-ch04c-07

**Ý tưởng:** giao việc lần lượt cho người 1, 2, 3… Chỉ cần nhớ **những việc nào đã giao**, không cần nhớ ai làm việc nào. Tập việc biểu diễn bằng số nhị phân $S$, số bit 1 cho biết đang tới người thứ mấy.

$$f[S\cup\{j\}]=\min\big(f[S]+c[i][j]\big),\qquad i=\text{số việc trong }S$$

**Ví dụ 3 người:**

| | Việc 1 | Việc 2 | Việc 3 |
|---|---|---|---|
| Người 1 | 4 | **1** | 3 |
| Người 2 | **2** | 0 | 5 |
| Người 3 | 3 | 2 | **2** |

Tối ưu: $1+2+2=5$. Lấy ô nhỏ nhất là 0 cho người 2 thì tổng còn lại ít nhất $3+3=6$, không tốt hơn.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<vector<int>> c(n, vector<int>(n));
    for (auto &r : c) for (int &x : r) cin >> x;
    vector<int> f(1 << n, INT_MAX);
    f[0] = 0;
    for (int s = 0; s + 1 < (1 << n); s++) {
        int i = __builtin_popcount(s);              // người tiếp theo
        for (int j = 0; j < n; j++)
            if (!(s >> j & 1)) f[s | 1 << j] = min(f[s | 1 << j], f[s] + c[i][j]);
    }
    cout << f[(1 << n) - 1] << "\n";
}
```

**Độ phức tạp:** $O(n2^n)$, với $n=18$ khoảng 4,7 triệu. Thử hết hoán vị là $18!\approx6{,}4\cdot10^{15}$.

## q-ttud-lc-ch04c-08

**Ý tưởng:** muốn dãy có thứ tự từ điển nhỏ nhất thì phải chọn **từ đầu dãy trở đi**. Vì vậy tính $L[i]$ là độ dài dãy tăng dài nhất **bắt đầu tại** $i$, đi từ cuối về.

**Chọn từng phần tử:** cần dãy dài $k$. Trong các vị trí sau vị trí trước, giá trị lớn hơn số vừa chọn và có $L[i]=k$, lấy **giá trị nhỏ nhất**. Bằng nhau thì lấy vị trí sớm nhất để còn nhiều lựa chọn.

```mang
vị trí | 1 2 3 4 5 6
a | 2 0 6 1 2 9
L | 3 *4 2 *3 *2 *1
```

Độ dài 4 chỉ bắt đầu được từ 0. Tiếp theo cần L = 3: số 1. Rồi L = 2: số 2. Rồi 9.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n), L(n, 1);
    for (int &x : a) cin >> x;
    for (int i = n - 1; i >= 0; i--)
        for (int j = i + 1; j < n; j++)
            if (a[j] > a[i]) L[i] = max(L[i], L[j] + 1);
    int len = *max_element(L.begin(), L.end());
    cout << len << "\n";
    int pos = -1;
    for (int k = len; k > 0; k--) {
        int pick = -1;
        for (int i = pos + 1; i < n; i++)
            if (L[i] == k && (pos < 0 || a[i] > a[pos]) && (pick < 0 || a[i] < a[pick]))
                pick = i;
        cout << a[pick] << ' ';
        pos = pick;
    }
    cout << "\n";
}
```

**Độ phức tạp:** O(n²), với $n=2000$ là 4 triệu.

## q-ttud-lc-ch04c-09

**Ý tưởng:** những ký tự **giữ lại** không bị xóa chính là một dãy con chung của X và Y. Giữ càng nhiều thì càng ít bước, nên giữ dãy con chung **dài nhất**.

- Xóa khỏi X: $|X|-LCS$ ký tự.
- Chèn cho đủ Y: $|Y|-LCS$ ký tự.

$$\text{Số bước}=|X|+|Y|-2\cdot LCS$$

**Ví dụ:** `abcb` → `bdcab`, LCS = 3 là `bcb`. Số bước $4+5-6=3$:

1. Xóa `a` ở đầu: `bcb`.
2. Chèn `d`: `bdcb`.
3. Chèn `a`: `bdcab`.

```cpp
#include <bits/stdc++.h>
using namespace std;

int L[1005][1005];

int main() {
    string x, y;
    cin >> x >> y;
    int n = x.size(), m = y.size();
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)
            L[i][j] = x[i - 1] == y[j - 1] ? L[i - 1][j - 1] + 1
                                           : max(L[i - 1][j], L[i][j - 1]);
    cout << n + m - 2 * L[n][m] << "\n";
}
```

**Độ phức tạp:** O(|X|·|Y|).

> **Dễ nhầm:** lẫn với khoảng cách chỉnh sửa có phép **thay** ký tự. Ở đây thay phải tính 2 bước: xóa rồi chèn.
