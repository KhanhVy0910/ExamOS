## q-ttud-lc-ch06-01

**Ý tưởng:** quấn dây quanh các điểm từ trái sang phải để được **nửa dưới**, rồi từ phải sang trái để được **nửa trên**. Khi thêm điểm mới mà ba điểm cuối không rẽ trái thì bỏ điểm giữa.

**Rẽ trái hay phải** xác định bằng tích có hướng:

$$cross(O,A,B)=(x_A-x_O)(y_B-y_O)-(y_A-y_O)(x_B-x_O)$$

Dương là rẽ trái, âm là rẽ phải, 0 là thẳng hàng.

```svg
<svg viewBox="0 0 330 180" width="330" height="180"><path class="area" d="M30 150H150V30H30Z"/><path class="l" d="M30 150H150V30H30Z"/><circle class="pt" cx="30" cy="150" r="5"/><circle class="pt" cx="150" cy="150" r="5"/><circle class="pt" cx="150" cy="30" r="5"/><circle class="pt" cx="30" cy="30" r="5"/><circle class="ptr" cx="90" cy="90" r="5"/><circle class="ptr" cx="60" cy="120" r="5"/><text x="20" y="172">(0,0)</text><text x="140" y="172">(4,0)</text><text x="165" y="35">(4,4)</text><text x="185" y="90">Hai điểm đỏ nằm trong</text><text x="185" y="112">nên không thuộc bao</text></svg>
```

**Diện tích:** $2S=\left|\sum(x_iy_{i+1}-x_{i+1}y_i)\right|$. Hình vuông cạnh 4 cho $2S=32$.

```cpp
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
typedef pair<ll, ll> P;
ll cross(P o, P a, P b) {
    return (a.first - o.first) * (b.second - o.second) - (a.second - o.second) * (b.first - o.first);
}

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n;
    cin >> n;
    vector<P> p(n), h;
    for (auto &q : p) cin >> q.first >> q.second;
    sort(p.begin(), p.end());
    p.erase(unique(p.begin(), p.end()), p.end());         // bỏ điểm trùng
    for (int pass = 0; pass < 2; pass++) {                // nửa dưới rồi nửa trên
        size_t start = h.size();
        for (auto &q : p) {
            while (h.size() >= start + 2 && cross(h[h.size() - 2], h.back(), q) <= 0) h.pop_back();
            h.push_back(q);
        }
        h.pop_back();                                     // điểm cuối thuộc nửa sau
        reverse(p.begin(), p.end());
    }
    ll s2 = 0;
    int k = h.size(), first = 0;
    for (int i = 0; i < k; i++) {
        P a = h[i], b = h[(i + 1) % k];
        s2 += a.first * b.second - b.first * a.second;
        if (make_pair(h[i].second, h[i].first) < make_pair(h[first].second, h[first].first)) first = i;
    }
    cout << k << "\n" << s2 << "\n";
    for (int i = 0; i < k; i++) cout << h[(first + i) % k].first << ' ' << h[(first + i) % k].second << "\n";
}
```

**Độ phức tạp:** O(n log n).

> **Dễ nhầm:** điều kiện bỏ điểm phải là `<= 0`. Dùng `< 0` thì các điểm thẳng hàng trên cạnh vẫn ở lại.

## q-ttud-lc-ch06-02

**Ý tưởng:** từ đỉnh $P_0$ chia đa giác thành các tam giác hình quạt. Tìm nhị phân xem điểm nằm trong **quạt nào**, rồi chỉ kiểm tra một cạnh ngoài của quạt đó.

```svg
<svg viewBox="0 0 420 190" width="420" height="190"><path class="area" d="M30 160L130 170L210 110L190 40L90 20Z"/><path class="l" d="M30 160L130 170L210 110L190 40L90 20Z"/><path class="lm" d="M30 160L210 110M30 160L190 40" stroke-dasharray="4 4"/><circle class="ptr" cx="160" cy="95" r="5"/><circle class="pt" cx="30" cy="160" r="5"/><text x="8" y="182">P0</text><text x="130" y="188">P1</text><text x="218" y="115">P2</text><text x="198" y="40">P3</text><text x="78" y="14">P4</text><text x="250" y="60">T nằm trong quạt</text><text x="250" y="82">P0 P2 P3, chỉ cần xét</text><text x="250" y="104">T ở bên nào của P2P3</text></svg>
```

1. $T$ nằm ngoài góc $P_1P_0P_{n-1}$ thì ở ngoài.
2. Tìm nhị phân chỉ số $l$ lớn nhất có $cross(P_0,P_l,T)\ge0$.
3. Xét $cross(P_l,P_{l+1},T)$: âm là ngoài, bằng 0 là trên cạnh, dương là phía trong.
4. Nếu ở phía trong, còn phải xem $T$ có nằm đúng trên cạnh $P_0P_1$ hoặc $P_0P_{n-1}$ không.

```cpp
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
struct P { ll x, y; };
ll cross(P o, P a, P b) { return (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x); }

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, q;
    cin >> n;
    vector<P> p(n);
    for (auto &a : p) cin >> a.x >> a.y;
    cin >> q;
    while (q--) {
        P t;
        cin >> t.x >> t.y;
        ll a = cross(p[0], p[1], t), b = cross(p[0], p[n - 1], t);
        if (a < 0 || b > 0) { cout << "OUTSIDE\n"; continue; }
        int l = 1, r = n - 2;
        while (l < r) {
            int m = (l + r + 1) / 2;
            if (cross(p[0], p[m], t) >= 0) l = m;
            else r = m - 1;
        }
        ll c = cross(p[l], p[l + 1], t);
        if (c < 0) cout << "OUTSIDE\n";
        else if (c == 0 || a == 0 || b == 0) cout << "BOUNDARY\n";
        else cout << "INSIDE\n";
    }
}
```

**Vì sao `a == 0` là trên cạnh:** đã qua bước 1 và 3 nên $T$ không ở ngoài. Nằm trên đường thẳng $P_0P_1$ mà không ở ngoài thì phải nằm trên đoạn $P_0P_1$.

**Độ phức tạp:** O(log n) mỗi truy vấn, còn thử từng cạnh là O(n).

## q-ttud-lc-ch06-03

**Hai công cụ cơ bản của hình học**

| | Công thức với $\vec a=OA,\ \vec b=OB$ | Dấu cho biết |
|---|---|---|
| Tích có hướng | $a_xb_y-a_yb_x$ | **Trái** (+), **phải** (−), thẳng hàng (0) |
| Tích vô hướng | $a_xb_x+a_yb_y$ | Góc **nhọn** (+), vuông (0), **tù** (−) |

```svg
<svg viewBox="0 0 420 190" width="420" height="190"><path class="l" d="M110 130L200 100M191 97L200 100L193 107"/><path class="lr" d="M110 130L80 40M77 50L80 40L88 47"/><path class="lm" d="M110 130L150 180"/><circle class="pt" cx="110" cy="130" r="5"/><text x="92" y="148">O</text><text x="206" y="100">A</text><text x="62" y="40">B</text><text x="156" y="182">B'</text><text x="240" y="60">B ở bên trái tia OA</text><text x="240" y="86">B' ở bên phải tia OA</text></svg>
```

**Ví dụ:** O(2,5), A(5,6), B(6,2). $\vec a=(3,1)$, $\vec b=(4,-3)$.

- Có hướng: $3\cdot(-3)-1\cdot4=-13<0$, bên phải.
- Vô hướng: $3\cdot4+1\cdot(-3)=9>0$, góc nhọn.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int q;
    cin >> q;
    while (q--) {
        long long xo, yo, xa, ya, xb, yb;
        cin >> xo >> yo >> xa >> ya >> xb >> yb;
        __int128 ax = xa - xo, ay = ya - yo, bx = xb - xo, by = yb - yo;
        __int128 c = ax * by - ay * bx, d = ax * bx + ay * by;
        cout << (c > 0 ? "LEFT" : c < 0 ? "RIGHT" : "STRAIGHT") << ' '
             << (d > 0 ? "ACUTE" : d < 0 ? "OBTUSE" : "RIGHT_ANGLE") << "\n";
    }
}
```

**Kiểm tra tràn:** hiệu tọa độ tới $2\cdot10^9$, tích $4\cdot10^{18}$, tổng hai tích $8\cdot10^{18}$. Con số này vẫn vừa `long long`, giới hạn $9{,}2\cdot10^{18}$, nhưng sát. Dùng `__int128` cho chắc.

> **Dễ nhầm:** đổi thứ tự A và B thì dấu của tích có hướng đảo ngược.

## q-ttud-lc-ch06-04

**Ý tưởng:** hai đoạn cắt nhau khi **C và D ở hai phía của AB**, đồng thời **A và B ở hai phía của CD**.

```svg
<svg viewBox="0 0 480 150" width="480" height="150"><path class="l" d="M20 120L200 30"/><path class="lr" d="M50 20L170 130"/><text x="8" y="140">A</text><text x="206" y="28">B</text><text x="36" y="16">C</text><text x="176" y="142">D</text><path class="l" d="M260 120L350 75"/><path class="lr" d="M370 20L460 130"/><text x="248" y="140">A</text><text x="354" y="70">B</text><text x="356" y="16">C</text><text x="464" y="142">D</text><text x="110" y="148" text-anchor="middle">cắt</text><text x="350" y="148" text-anchor="middle">không cắt: A, B cùng phía CD</text></svg>
```

Gọi $d_1,d_2$ là dấu của C, D so với AB; $d_3,d_4$ là dấu của A, B so với CD.

- $d_1\ne d_2$ và $d_3\ne d_4$: cắt nhau.
- Có dấu bằng 0: điểm đó thẳng hàng với đoạn kia, kiểm tra xem nó có nằm **trong khung** của đoạn không. Đây là trường hợp chạm đầu mút hoặc chồng lên nhau.

```cpp
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
struct P { ll x, y; };
int side(P a, P b, P c) {
    ll v = (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x);
    return (v > 0) - (v < 0);
}
bool inBox(P a, P b, P c) {                       // c thẳng hàng với ab, có nằm giữa không
    return min(a.x, b.x) <= c.x && c.x <= max(a.x, b.x) &&
           min(a.y, b.y) <= c.y && c.y <= max(a.y, b.y);
}

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int q;
    cin >> q;
    while (q--) {
        P a, b, c, d;
        cin >> a.x >> a.y >> b.x >> b.y >> c.x >> c.y >> d.x >> d.y;
        int d1 = side(a, b, c), d2 = side(a, b, d), d3 = side(c, d, a), d4 = side(c, d, b);
        bool ok = (d1 != d2 && d3 != d4)
               || (d1 == 0 && inBox(a, b, c)) || (d2 == 0 && inBox(a, b, d))
               || (d3 == 0 && inBox(c, d, a)) || (d4 == 0 && inBox(c, d, b));
        cout << (ok ? "YES" : "NO") << "\n";
    }
}
```

> **Dễ nhầm:** chỉ kiểm tra một chiều. Trong hình bên phải, C và D ở hai phía của **đường thẳng** AB nhưng hai đoạn không cắt nhau.

## q-ttud-lc-ch06-05

**Công thức dây giày:**

$$2S=\left|\sum_{i=1}^n(x_iy_{i+1}-x_{i+1}y_i)\right|,\qquad\text{đỉnh }n+1\text{ là đỉnh }1$$

**Ví dụ:** hình chữ nhật (0,0), (4,0), (4,3), (0,3).

| Cạnh | $x_iy_{i+1}-x_{i+1}y_i$ |
|---|---|
| (0,0) → (4,0) | 0 |
| (4,0) → (4,3) | $4\cdot3-4\cdot0=12$ |
| (4,3) → (0,3) | $4\cdot3-0\cdot3=12$ |
| (0,3) → (0,0) | 0 |

$2S=24$, diện tích 12.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> x(n), y(n);
    for (int i = 0; i < n; i++) cin >> x[i] >> y[i];
    __int128 s = 0;                               // tổng trung gian có thể lớn
    for (int i = 0; i < n; i++) {
        int j = (i + 1) % n;
        s += (__int128)x[i] * y[j] - (__int128)x[j] * y[i];
    }
    if (s < 0) s = -s;                            // liệt kê cùng chiều kim đồng hồ thì âm
    cout << (long long)s << "\n";
}
```

**Vì sao đúng cả khi đa giác lõm:** mỗi số hạng là hai lần diện tích có dấu của tam giác với gốc tọa độ. Phần thừa ở bên ngoài bị trừ đi đúng bằng phần đã cộng.

> **Dễ nhầm:** quên cạnh nối đỉnh cuối về đỉnh đầu. Và chia 2 quá sớm bằng số nguyên làm mất 0,5.

## q-ttud-lc-ch06-06

**Ý tưởng:** đặt $\vec r=AB$, $\vec s=CD$. Điểm trên AB là $A+t\vec r$. Điều kiện nằm trên CD cho:

$$t=\frac{(C-A)\times\vec s}{\vec r\times\vec s}$$

| $\vec r\times\vec s$ | $(C-A)\times\vec r$ | Kết luận |
|---|---|---|
| Khác 0 | | Cắt nhau tại $A+t\vec r$ |
| 0 | 0 | Trùng nhau |
| 0 | Khác 0 | Song song |

**Ví dụ:** A(3,1), B(6,4), C(2,5), D(7,0).

1. $\vec r=(3,3)$, $\vec s=(5,-5)$, $\vec r\times\vec s=-15-15=-30$.
2. $C-A=(-1,4)$, $(C-A)\times\vec s=5-20=-15$.
3. $t=0{,}5$, giao điểm $(3+1{,}5;\ 1+1{,}5)=(4{,}5;\ 2{,}5)$.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int q;
    scanf("%d", &q);
    while (q--) {
        long long xa, ya, xb, yb, xc, yc, xd, yd;
        scanf("%lld %lld %lld %lld %lld %lld %lld %lld", &xa, &ya, &xb, &yb, &xc, &yc, &xd, &yd);
        long long rx = xb - xa, ry = yb - ya, sx = xd - xc, sy = yd - yc;
        long long det = rx * sy - ry * sx;
        if (det == 0) {
            bool same = (xc - xa) * ry - (yc - ya) * rx == 0;
            puts(same ? "SAME" : "PARALLEL");
            continue;
        }
        double t = double((xc - xa) * sy - (yc - ya) * sx) / det;
        double x = xa + t * rx, y = ya + t * ry;
        if (fabs(x) < 0.0005) x = 0;                 // tránh in -0.000
        if (fabs(y) < 0.0005) y = 0;
        printf("%.3f %.3f\n", x, y);
    }
}
```

> **Dễ nhầm:** so sánh `det` kiểu số thực với 0. Ở đây tính bằng số nguyên nên so sánh chính xác, chỉ chia ở bước cuối.

## q-ttud-lc-ch07-01

**Ý tưởng KMP:** khi khớp dở mà bị lệch, không quay lại từ đầu. Dùng **hàm tiền tố** để biết phần đã khớp còn dùng lại được bao nhiêu.

$\pi[q]$ là độ dài tiền tố dài nhất của P đồng thời là hậu tố của $P[1..q]$, không tính chính nó.

Với `aba`: $\pi=0,0,1$. Khớp xong cả mẫu thì còn dùng lại được 1 ký tự `a`, nhờ vậy tìm được các lần chồng lấn.

```mang
T = ababcababa, P = aba
vị trí | 1 2 3 4 5 6 7 8 9 10
T | a b a b c a b a b a
lần 1 | *a *b *a _ _ _ _ _ _ _
lần 2 | _ _ _ _ _ *a *b *a _ _
lần 3 chồng lên lần 2 | _ _ _ _ _ _ _ !a !b !a
```

Kết quả 1, 6, 8.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    string t, p;
    cin >> t >> p;
    int m = p.size();
    vector<int> pi(m, 0);
    for (int i = 1, k = 0; i < m; i++) {
        while (k > 0 && p[i] != p[k]) k = pi[k - 1];
        if (p[i] == p[k]) k++;
        pi[i] = k;
    }
    bool any = false;
    for (int i = 0, k = 0; i < (int)t.size(); i++) {
        while (k > 0 && t[i] != p[k]) k = pi[k - 1];      // lệch thì lùi trong mẫu
        if (t[i] == p[k]) k++;
        if (k == m) {
            cout << i - m + 2 << ' ';                      // vị trí tính từ 1
            any = true;
            k = pi[k - 1];                                 // tiếp tục, cho phép chồng lấn
        }
    }
    cout << (any ? "" : "-1") << "\n";
}
```

**Độ phức tạp:** O(|T| + |P|). Con trỏ trên T không bao giờ lùi.

> **Dễ nhầm:** sau khi khớp đặt `k = 0`. Khi đó bỏ sót các lần chồng lấn như vị trí 8.

## q-ttud-lc-ch07-02

**Ý tưởng:** **cây tiền tố**. Mỗi cạnh là một chữ cái, các từ có chung phần đầu đi chung đường. Mỗi nút đếm số từ đi qua nó, đó chính là số từ có tiền tố ấy.

```mermaid
flowchart LR
    R["gốc 5"] -- a --> A["3"] -- p --> P["ap<br/>3"]
    P -- p --> PP["app<br/>2"] -- l --> L["1"] -- e --> E["apple<br/>1"]
    P -- r --> PR["apr<br/>1"] --> X["… apricot"]
    R -- b --> B["2"] -- a --> BA["2"] -- n --> BN["ban<br/>2"]
```

Hỏi `ap` đi tới nút có số 3. Hỏi `cat` không có đường nên trả lời 0.

```cpp
#include <bits/stdc++.h>
using namespace std;

int nxt[500005][26], cnt[500005], nodes = 1;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, q;
    string s;
    cin >> n;
    while (n--) {
        cin >> s;
        int u = 0;
        for (char c : s) {
            int &v = nxt[u][c - 'a'];
            if (!v) v = nodes++;
            u = v;
            cnt[u]++;
        }
    }
    cin >> q;
    while (q--) {
        cin >> s;
        int u = 0;
        for (char c : s) {
            u = nxt[u][c - 'a'];
            if (!u) break;                // không có đường đi tiếp
        }
        cout << (u ? cnt[u] : 0) << "\n";
    }
}
```

**Độ phức tạp:** mỗi từ hoặc truy vấn O(độ dài của nó).

> **Dễ nhầm:** chỉ tăng đếm ở ký tự cuối. Như vậy mới đếm số từ **bằng** tiền tố, chưa phải số từ **bắt đầu bằng** tiền tố.

## q-ttud-lc-ch07-03

**Ý tưởng:** nếu $S$ có phần đầu dài $\ell$ trùng với phần cuối dài $\ell$, thì dịch $S$ đi $n-\ell$ vị trí nó lại khớp với chính nó. Vậy $n-\ell$ là một chu kỳ. Phần trùng **dài nhất** cho chu kỳ **nhỏ nhất**:

$$k=n-\pi[n]$$

```mang
ababab: phần trùng dài nhất là abab, dài 4, chu kỳ 6 − 4 = 2
S | a b a b a b
tiền tố | *a *b *a *b _ _
hậu tố | _ _ !a !b !a !b
```

Với `abcab`: $\pi=2$, chu kỳ 3. Đề không yêu cầu $n$ chia hết cho $k$ nên 3 vẫn được tính.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    string s;
    cin >> s;
    int n = s.size();
    vector<int> pi(n, 0);
    for (int i = 1, k = 0; i < n; i++) {
        while (k > 0 && s[i] != s[k]) k = pi[k - 1];
        if (s[i] == s[k]) k++;
        pi[i] = k;
    }
    cout << n - pi[n - 1] << "\n";
}
```

**Độ phức tạp:** O(n).

## q-ttud-lc-ch07-04

**Ý tưởng:** so mẫu từ **phải sang trái**. Gặp ký tự lệch của văn bản thì dịch mẫu sao cho ký tự đó trùng với lần xuất hiện **phải nhất** của nó trong mẫu. Ký tự không có trong mẫu thì nhảy qua luôn.

**Chạy tay:** T = `abacbacacbac`, P = `acba`, `Last`: a = 3, c = 1, b = 2.

| s | Đoạn của T | Lệch ở j | Ký tự T | Dịch |
|---|---|---|---|---|
| 0 | abac | 3 | c | $3-1=2$ |
| 2 | acba | khớp hết | | 1 |
| 3 | cbac | 3 | c | $3-1=2$ |
| 5 | acac | 3 | c | 2 |
| 7 | acba | khớp hết | | 1 |
| 8 | cbac | 3 | c | 2, dừng vì $10>8$ |

Hai lần xuất hiện, các vị trí đã xét: 0 2 3 5 7 8.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    string t, p;
    cin >> t >> p;
    int n = t.size(), m = p.size(), cnt = 0;
    vector<int> last(256, -1);
    for (int j = 0; j < m; j++) last[(unsigned char)p[j]] = j;
    vector<int> visited;
    for (int s = 0; s <= n - m; ) {
        visited.push_back(s);
        int j = m - 1;
        while (j >= 0 && p[j] == t[s + j]) j--;
        if (j < 0) { cnt++; s++; }
        else s += max(j - last[(unsigned char)t[s + j]], 1);
    }
    cout << cnt << "\n";
    for (int s : visited) cout << s << ' ';
    cout << "\n";
}
```

**Vì sao cần `max(…, 1)`:** lần xuất hiện phải nhất có thể nằm **bên phải** chỗ lệch, khi đó hiệu âm và mẫu sẽ lùi lại, gây lặp vô hạn.

**Độ phức tạp:** thực tế thường dưới O(n) vì nhảy xa, xấu nhất O(n·m).

## q-ttud-lc-ch07-05

**Ý tưởng:** đổi mỗi cửa sổ thành một số bằng **băm cuộn**. Trượt một bước chỉ cần bỏ ký tự đầu và thêm ký tự cuối, tốn O(1).

$$H_{mới}=(H_{cũ}-T[i]\cdot B^{M-1})\cdot B+T[i+M]\pmod p$$

**Xử lý trùng mã:** hai xâu khác nhau vẫn có thể cùng mã. Dùng **hai mã độc lập** với hai modulo. Xác suất trùng cả hai khoảng $\dfrac1{10^{18}}$ mỗi cặp, với $5\cdot10^9$ cặp vẫn không đáng kể.

**Ví dụ:** `abababa`, M = 2. Sáu cửa sổ: ab, ba, ab, ba, ab, ba. Có 2 xâu khác nhau.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, m;
    string t;
    cin >> n >> m >> t;
    const long long P1 = 1000000007, P2 = 998244353, B1 = 131, B2 = 137;
    long long h1 = 0, h2 = 0, w1 = 1, w2 = 1;       // w = B^(M-1)
    for (int i = 0; i < m; i++) {
        h1 = (h1 * B1 + t[i]) % P1;
        h2 = (h2 * B2 + t[i]) % P2;
        if (i) { w1 = w1 * B1 % P1; w2 = w2 * B2 % P2; }
    }
    vector<pair<long long, long long>> v{{h1, h2}};
    for (int i = 0; i + m < n; i++) {
        h1 = ((h1 + P1 - t[i] * w1 % P1) * B1 + t[i + m]) % P1;   // cộng P1 để không âm
        h2 = ((h2 + P2 - t[i] * w2 % P2) * B2 + t[i + m]) % P2;
        v.push_back({h1, h2});
    }
    sort(v.begin(), v.end());
    cout << unique(v.begin(), v.end()) - v.begin() << "\n";
}
```

**Độ phức tạp:** O(N) để băm, O(N log N) để đếm khác nhau.

> **Dễ nhầm:** đưa cả xâu con vào `set<string>`. Với $M=50000$ tốn $5\cdot10^4\cdot5\cdot10^4$ ký tự, hết bộ nhớ.

## q-ttud-lc-ch07-06

**Ý tưởng:** biết $\pi[q-1]=k$, tức đã có tiền tố dài $k$ trùng với hậu tố.

- Ký tự mới bằng $P[k+1]$: nối dài, $\pi[q]=k+1$.
- Không bằng: thử tiền tố ngắn hơn, lùi $k=\pi[k]$, lặp lại.

**Chạy tay với `abababca`**

```mang
q | 1 2 3 4 5 6 7 8
P | a b a b a b c a
π | 0 0 1 2 3 4 *0 1
```

Ở $q=7$: ký tự `c`, đang có $k=4$. $P[5]=a\ne c$, lùi về $\pi[4]=2$. $P[3]=a\ne c$, lùi về $\pi[2]=0$. $P[1]=a\ne c$, vậy $\pi[7]=0$.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    string p;
    cin >> p;
    vector<int> pi(p.size(), 0);
    for (size_t i = 1; i < p.size(); i++) {
        int k = pi[i - 1];
        while (k > 0 && p[i] != p[k]) k = pi[k - 1];
        if (p[i] == p[k]) k++;
        pi[i] = k;
    }
    for (int x : pi) cout << x << ' ';
    cout << "\n";
}
```

**Vì sao vẫn O(M) dù có vòng while:** mỗi bước $k$ tăng nhiều nhất 1, nên tổng số lần lùi không vượt quá số lần tăng.

> **Dễ nhầm:** lùi từng 1 đơn vị thay vì nhảy tới $\pi[k]$. Kết quả sẽ sai vì tiền tố dài $k-1$ chưa chắc là hậu tố.

## q-ttud-lc-ch07-07

**Ý tưởng Rabin–Karp:** so **mã** trước, mã bằng nhau mới so từng ký tự. Mã bằng mà nội dung khác là **va chạm giả**.

**Ví dụ:** $Q=13$, P = 26, mã $26\bmod13=0$. T = 31415926535.

| Cửa sổ | 31 | 14 | 41 | 15 | 59 | 92 | 26 | 65 | 53 | 35 |
|---|---|---|---|---|---|---|---|---|---|---|
| mod 13 | 5 | 1 | 2 | 2 | 7 | 1 | **0** | **0** | 1 | 9 |

Cửa sổ 26 khớp thật, 65 là va chạm giả vì $65=5\cdot13$. Kết quả `1 1`.

**Công thức cuộn:** từ 31 sang 14: $(31-3\cdot10)\cdot10+4=14$.

**Tránh so từng ký tự quá nhiều:** T và P toàn số giống nhau thì so $10^5\cdot10^5$ ký tự. Mã dưới dùng KMP để đánh dấu các vị trí khớp thật, rồi chỉ cần đếm.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    long long d, q;
    string t, p;
    cin >> d >> q >> t >> p;
    int n = t.size(), m = p.size();

    // vị trí khớp thật, bằng hàm tiền tố trên P + '#' + T
    string s = p + '#' + t;
    vector<int> pi(s.size(), 0);
    vector<bool> real_(n, false);
    for (size_t i = 1; i < s.size(); i++) {
        int k = pi[i - 1];
        while (k > 0 && s[i] != s[k]) k = pi[k - 1];
        if (s[i] == s[k]) k++;
        pi[i] = k;
        if (k == m) real_[i - 2 * m] = true;
    }

    long long hp = 0, ht = 0, w = 1 % q;
    for (int i = 0; i < m; i++) {
        hp = (hp * d + (p[i] - '0')) % q;
        ht = (ht * d + (t[i] - '0')) % q;
        if (i) w = w * d % q;
    }
    int match_ = 0, fake = 0;
    for (int i = 0; i + m <= n; i++) {
        if (hp == ht) { if (real_[i]) match_++; else fake++; }
        if (i + m < n) {
            ht = (ht - (t[i] - '0') * w % q + q) % q;       // bỏ chữ số đầu
            ht = (ht * d + (t[i + m] - '0')) % q;           // thêm chữ số cuối
        }
    }
    cout << match_ << ' ' << fake << "\n";
}
```

**Độ phức tạp:** O(|T| + |P|).

> **Dễ nhầm:** hiệu có thể âm, phải cộng `q` trước khi lấy dư.

## q-ttud-lc-ch08-01

**Ý nghĩa:** tìm chu trình thì khó, nhưng **kiểm tra** một chu trình cho sẵn thì dễ. Chính điều đó cho thấy bài toán thuộc NP.

**Cần kiểm tra hai điều**

1. Dãy có đủ $n$ đỉnh, không đỉnh nào lặp.
2. Tổng độ dài, kể cả đoạn quay về, không quá $k$.

**Ví dụ:** 1 → 2 → 3 → 4 → 1: $2+3+2+3=10\le10$, YES.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n; long long k;
    cin >> n >> k;
    vector<vector<int>> c(n + 1, vector<int>(n + 1));
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= n; j++) cin >> c[i][j];
    vector<int> v(n);
    for (int &x : v) cin >> x;
    vector<bool> seen(n + 1, false);
    bool ok = true;
    long long sum = 0;
    for (int i = 0; i < n; i++) {
        if (seen[v[i]]) ok = false;              // đỉnh bị lặp
        seen[v[i]] = true;
        sum += c[v[i]][v[(i + 1) % n]];          // phần tử cuối nối về đầu
    }
    cout << (ok && sum <= k ? "YES" : "NO") << "\n";
}
```

**Độ phức tạp:** kiểm tra O(n), đọc ma trận O(n²). Đều là đa thức.

**Vì sao không cần kiểm tra thiếu đỉnh:** có đúng $n$ số từ 1 đến $n$ mà không lặp thì chắc chắn đủ mọi đỉnh.

## q-ttud-lc-ch08-02

**Ý nghĩa quy dẫn:** biến bài "có chu trình Hamilton không" thành bài "có chu trình tổng độ dài không quá 0 không". Cạnh có thật thì miễn phí, cạnh không có thì mất 1.

- G có chu trình Hamilton: đi theo nó, tổng 0.
- Có chu trình tổng 0: không dùng cạnh giá 1 nào, tức toàn cạnh thật của G.

```mermaid
flowchart LR
    subgraph G["G: 5 cạnh"]
        1 --- 2
        2 --- 3
        3 --- 4
        4 --- 1
        1 --- 3
    end
    G -- "cạnh có: 0<br/>cạnh thiếu 2–4: 1" --> T["TSP đầy đủ, k = 0"]
```

Chu trình 1-2-3-4-1 tổng 0, trả lời YES.

**Giải phần quyết định:** $n\le15$ nên dùng quy hoạch động theo tập. `reach[S]` là tập các đỉnh có thể đứng cuối sau khi đi qua đúng tập $S$ bằng cạnh giá 0.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<int> adj(n, 0);                          // adj[u]: tập đỉnh kề, dạng bit
    while (m--) {
        int u, v; cin >> u >> v; u--; v--;
        adj[u] |= 1 << v; adj[v] |= 1 << u;
    }
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            cout << (i == j || (adj[i] >> j & 1) ? 0 : 1) << (j + 1 < n ? ' ' : '\n');
    vector<int> reach(1 << n, 0);
    reach[1] = 1;                                   // xuất phát từ đỉnh đầu
    for (int s = 1; s < (1 << n); s += 2)           // tập nào cũng chứa đỉnh đầu
        for (int u = 0; u < n; u++) if (reach[s] >> u & 1)
            for (int v = 0; v < n; v++)
                if (!(s >> v & 1) && (adj[u] >> v & 1)) reach[s | 1 << v] |= 1 << v;
    cout << (reach[(1 << n) - 1] & adj[0] ? "YES" : "NO") << "\n";   // còn cạnh quay về
}
```

**Độ phức tạp:** phép quy dẫn O(n²), là đa thức. Phần quyết định $O(2^nn^2)$, là hàm mũ, đúng với bản chất NP-khó.

> **Dễ nhầm chiều quy dẫn:** muốn chứng minh TSP khó thì biến **bài đã biết khó** (Hamilton) **thành TSP**, không làm ngược lại.

## q-ttud-lc-ch08-03

**Ý tưởng:** hai nhóm bằng nhau thì mỗi nhóm có tổng $S/2$. Vậy chỉ cần hỏi: **có chọn được một số phần tử có tổng đúng $S/2$ không?** $S$ lẻ thì trả lời NO ngay.

`can[j]` là true khi chọn được tổng $j$. Xét số $x$: `can[j] = can[j] || can[j-x]`, duyệt $j$ từ lớn về nhỏ.

**Ví dụ:** 1, 5, 11, 5. $S=22$, cần tổng 11.

| Sau khi xét | Các tổng đạt được |
|---|---|
| 1 | 0, 1 |
| 5 | 0, 1, 5, 6 |
| 11 | 0, 1, 5, 6, **11** |

Chia thành {11} và {1, 5, 5}.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    bitset<100001> can;                 // mỗi bit là một tổng
    can[0] = 1;
    int S = 0;
    while (n--) {
        int x; cin >> x;
        S += x;
        can |= can << x;                // cộng x vào mọi tổng đã có
    }
    cout << (S % 2 == 0 && can[S / 2] ? "YES" : "NO") << "\n";
}
```

`bitset` làm cả vòng lặp $j$ trong một phép dịch, nhanh hơn khoảng 64 lần.

**Vì sao vẫn là NP-đầy đủ dù có thuật toán O(n·S):** $S$ được viết bằng $\log S$ chữ số. Thêm một chữ số thì $S$ lớn gấp 10, thời gian cũng gấp 10. So với **độ dài đầu vào** thì đó là hàm mũ. Gọi là thuật toán **giả đa thức**.

## q-ttud-lc-ch08-04

**Ý tưởng:** xét đỉnh $v$ bậc lớn nhất còn lại, chỉ có hai khả năng:

- **Chọn $v$:** bỏ $v$ và mọi đỉnh kề.
- **Không chọn $v$:** bỏ mình $v$.

Lấy kết quả lớn hơn. Đỉnh không còn hàng xóm thì luôn chọn.

**Ví dụ vòng 5 đỉnh:** chọn 1 thì bỏ 2 và 5, còn 3–4 kề nhau, lấy thêm một. Kết quả 2.

```svg
<svg viewBox="0 0 360 180" width="360" height="180"><path class="l" d="M100 25L170 75L143 155H57L30 75Z"/><circle class="ok" cx="100" cy="25" r="15"/><circle class="dim" cx="170" cy="75" r="15"/><circle class="ok" cx="143" cy="155" r="15"/><circle class="dim" cx="57" cy="155" r="15"/><circle class="dim" cx="30" cy="75" r="15"/><text x="100" y="30" text-anchor="middle">1</text><text x="170" y="80" text-anchor="middle">2</text><text x="143" y="160" text-anchor="middle">3</text><text x="57" y="160" text-anchor="middle">4</text><text x="30" y="80" text-anchor="middle">5</text><text x="210" y="85">Đỉnh 1 và 3</text><text x="210" y="107">không kề nhau</text></svg>
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int n, m, adj[22];

int best(int left) {                          // left: tập đỉnh còn xét, dạng bit
    if (!left) return 0;
    int pick = -1, deg = -1;
    for (int v = 0; v < n; v++) if (left >> v & 1) {
        int d = __builtin_popcount(adj[v] & left);
        if (d == 0) return 1 + best(left & ~(1 << v));    // đứng lẻ, chọn luôn
        if (d > deg) { deg = d; pick = v; }
    }
    int without = best(left & ~(1 << pick));
    int with_ = 1 + best(left & ~(1 << pick) & ~adj[pick]);
    return max(without, with_);
}

int main() {
    cin >> n >> m;
    while (m--) {
        int u, v; cin >> u >> v; u--; v--;
        adj[u] |= 1 << v; adj[v] |= 1 << u;
    }
    cout << best((1 << n) - 1) << "\n";
}
```

**Độ phức tạp:** hàm mũ, nhưng chọn đỉnh bậc cao nhất làm cây tìm kiếm nhỏ lại nhanh. Với $n=22$ chạy tức thì.

**Liên hệ:** tập độc lập của $G$ chính là đồ thị con đầy đủ của đồ thị bù. Phần còn lại của tập độc lập là tập phủ đỉnh. Ba bài này khó như nhau.
