## q-ttud-ex-001

@như q-ttud-lc-ch01-01

## q-ttud-ex-002

@như q-ttud-lc-ch02-01

## q-ttud-ex-003

@như q-ttud-lc-ch02-02

**Lưu ý khi đọc slide:** vòng lặp cột trong slide ghi tới $n$, đúng phải tới $m$.

## q-ttud-ex-004

@như q-ttud-lc-ch02-03

## q-ttud-ex-005

@như q-ttud-lc-ch02-04

## q-ttud-ex-006

@như q-ttud-lc-ch02-05

**Lưu ý khi đọc slide:** chỉ số mảng bắt đầu từ 0, nên vòng lặp dựng bảng cũng phải bắt đầu từ 0, không phải từ 1 như slide ghi.

## q-ttud-ex-007

@như q-ttud-lc-ch02-06

## q-ttud-ex-008

@như q-ttud-lc-ch03-05

**Lưu ý khi đọc slide:** slide ghi điều kiện dừng là $k=n$, đúng phải là $k=2n$.

## q-ttud-ex-009

@như q-ttud-lc-ch03-06

**Muốn in ra cách xếp:** lưu `(x, y, turn)` của từng miếng ngay trước khi gọi `go(k + 1)`. Khi hàm trả về `true` thì các giá trị đã lưu chính là một phương án.

**Lưu ý khi đọc slide:** hàm kiểm tra và đánh dấu trong slide dùng `h[k]`, `w[k]` gốc, đúng phải dùng kích thước sau khi xoay.

## q-ttud-ex-010

@như q-ttud-lc-ch03-07

## q-ttud-ex-011

@như q-ttud-lc-ch04a-01

## q-ttud-ex-012

@như q-ttud-lc-ch03-03

**Đối chiếu với công thức trong bài giảng:** bài giảng định nghĩa ngược lại, $TSP(i,S)$ là chi phí nhỏ nhất để **đi nốt** khi đang ở $i$ và đã thăm $S$:

$$TSP(i,S)=\min_{j\notin S}\{C[i][j]+TSP(j,S\cup\{j\})\},\qquad TSP(i,\text{đủ})=C[i][0]$$

Đáp án là $TSP(0,\{0\})$. Hai cách cho cùng kết quả. Vòng lặp đỉnh trong slide ghi $j\le n$, đúng phải là $j<n$.

## q-ttud-ex-013

@như q-ttud-lc-ch05a-10

**Đối chiếu với công thức trong bài giảng:** bài giảng viết

$$f(v)=f(u)-\big(d(v)+N(v)\,w\big)+d(v)+\big(n-N(v)\big)w$$

Hai số hạng $d(v)$ triệt tiêu, rút gọn đúng thành $f(v)=f(u)+w\,(n-2N(v))$.

## q-ttud-ex-014

@như q-ttud-lc-ch06-01

**Đối chiếu với Graham Scan trong bài giảng:** Graham chọn điểm thấp nhất $P_0$, sắp các điểm còn lại theo góc quanh $P_0$, rồi duyệt một lượt và bỏ điểm khi không rẽ trái. Cách ở trên sắp theo tọa độ $x$ rồi duyệt hai lượt. Cùng ý tưởng, cùng O(n log n), nhưng không phải xử lý riêng các điểm có góc bằng nhau.

## q-ttud-ex-015

**Bài có hai phần.** Phần kiểm tra đa giác lồi làm một lần, phần kiểm tra điểm làm cho từng truy vấn.

### Phần 1: đa giác có lồi không

Đi một vòng quanh đa giác, mọi góc phải rẽ **cùng một phía**. Có cả rẽ trái lẫn rẽ phải thì đa giác lõm.

```svg
<svg viewBox="0 0 480 170" width="480" height="170"><path class="area" d="M40 130L150 140L190 60L110 20L30 60Z"/><path class="l" d="M40 130L150 140L190 60L110 20L30 60Z"/><path class="area" d="M270 130L430 140L360 85L420 20L280 30Z"/><path class="l" d="M270 130L430 140L360 85L420 20L280 30Z"/><circle class="ptr" cx="360" cy="85" r="6"/><text x="110" y="162" text-anchor="middle">Lồi: mọi góc rẽ trái</text><text x="350" y="162" text-anchor="middle">Lõm: rẽ phải tại điểm đỏ</text></svg>
```

### Phần 2: điểm có nằm trong không

Chia đa giác thành các tam giác hình quạt từ $P_0$, tìm nhị phân quạt chứa điểm, rồi xét một cạnh ngoài. Mỗi truy vấn O(log n).

```cpp
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
struct P { ll x, y; };
ll cross(P o, P a, P b) { return (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x); }

bool isConvex(const vector<P> &p) {
    int n = p.size(), sign = 0;
    for (int i = 0; i < n; i++) {
        ll c = cross(p[i], p[(i + 1) % n], p[(i + 2) % n]);
        int s = (c > 0) - (c < 0);
        if (s == 0) continue;                 // ba điểm thẳng hàng, bỏ qua
        if (sign == 0) sign = s;
        else if (s != sign) return false;     // đổi hướng rẽ
    }
    return sign != 0;
}

bool inside(const vector<P> &p, P t) {        // p lồi, ngược chiều kim đồng hồ
    int n = p.size();
    if (cross(p[0], p[1], t) < 0 || cross(p[0], p[n - 1], t) > 0) return false;
    int l = 1, r = n - 2;
    while (l < r) {
        int m = (l + r + 1) / 2;
        if (cross(p[0], p[m], t) >= 0) l = m;
        else r = m - 1;
    }
    return cross(p[l], p[l + 1], t) >= 0;     // bằng 0 là nằm trên cạnh
}

int main() {
    int n, k;
    cin >> n;
    vector<P> p(n);
    for (auto &a : p) cin >> a.x >> a.y;
    if (!isConvex(p)) { cout << "Không lồi\n"; return 0; }
    ll area = 0;
    for (int i = 0; i < n; i++) area += p[i].x * p[(i + 1) % n].y - p[(i + 1) % n].x * p[i].y;
    if (area < 0) reverse(p.begin(), p.end());   // đưa về ngược chiều kim đồng hồ
    cin >> k;
    while (k--) { P t; cin >> t.x >> t.y; cout << (inside(p, t) ? "Trong\n" : "Ngoài\n"); }
}
```

**Độ phức tạp:** kiểm tra lồi O(n), mỗi truy vấn O(log n), tổng O(n + K log n).

**Giả thiết:** các đỉnh cho theo thứ tự quanh đa giác và đa giác không tự cắt. Hình sao năm cánh cũng rẽ cùng một phía ở mọi góc nhưng không phải đa giác lồi.

> **Dễ nhầm:** quên hai góc cuối nối về đầu, tức các bộ $(P_{n-2},P_{n-1},P_0)$ và $(P_{n-1},P_0,P_1)$.

## q-ttud-ex-016

**Muốn chứng minh TSP là NP-đầy đủ phải làm đủ hai việc:** TSP thuộc NP, và một bài toán NP-đầy đủ đã biết quy dẫn được về TSP.

**Phát biểu TSP dạng quyết định:** cho đồ thị đầy đủ có trọng số và số $k$, có chu trình qua mọi đỉnh đúng một lần với tổng không quá $k$ không?

### Bước 1: TSP thuộc NP

Cho sẵn một dãy đỉnh, kiểm tra trong thời gian đa thức:

1. Đủ $n$ đỉnh, không lặp.
2. Cộng $n$ cạnh, so với $k$.

Tốn O(n).

### Bước 2: quy dẫn từ HAM-CYCLE

Đã biết HAM-CYCLE là NP-đầy đủ. Từ đồ thị $G=(V,E)$ dựng bộ dữ liệu TSP:

- Cùng tập đỉnh, nối mọi cặp đỉnh.
- $c(u,v)=0$ nếu $(u,v)\in E$, $c(u,v)=1$ nếu không.
- $k=0$.

Dựng ma trận tốn O(n²), là đa thức.

```svg
<svg viewBox="0 0 560 180" width="560" height="180"><path class="l" d="M50 40H150V130H50Z"/><circle class="ok" cx="50" cy="40" r="14"/><circle class="ok" cx="150" cy="40" r="14"/><circle class="ok" cx="150" cy="130" r="14"/><circle class="ok" cx="50" cy="130" r="14"/><text x="50" y="45" text-anchor="middle">1</text><text x="150" y="45" text-anchor="middle">2</text><text x="150" y="135" text-anchor="middle">3</text><text x="50" y="135" text-anchor="middle">4</text><text x="100" y="172" text-anchor="middle">G của HAM-CYCLE</text><path class="l" d="M205 85H275M267 80L275 85L267 90"/><path class="lr" d="M330 40H450V130H330Z"/><path class="lm" d="M330 40L450 130M450 40L330 130" stroke-dasharray="4 4"/><circle class="ok" cx="330" cy="40" r="14"/><circle class="ok" cx="450" cy="40" r="14"/><circle class="ok" cx="450" cy="130" r="14"/><circle class="ok" cx="330" cy="130" r="14"/><text x="330" y="45" text-anchor="middle">1</text><text x="450" y="45" text-anchor="middle">2</text><text x="450" y="135" text-anchor="middle">3</text><text x="330" y="135" text-anchor="middle">4</text><text x="390" y="28" text-anchor="middle">0</text><text x="470" y="90">0</text><text x="390" y="150" text-anchor="middle">0</text><text x="308" y="90">0</text><text x="390" y="70" text-anchor="middle">1</text><text x="390" y="172" text-anchor="middle">TSP với k = 0</text></svg>
```

### Bước 3: chứng minh hai chiều

- **Nếu G có chu trình Hamilton:** đi theo nó trong bộ dữ liệu TSP, mọi cạnh giá 0, tổng $0\le k$.
- **Nếu TSP có chu trình tổng không quá 0:** giá các cạnh không âm nên mọi cạnh đều giá 0, tức đều là cạnh thật của G. Đó là chu trình Hamilton của G.

Vậy hai câu trả lời luôn giống nhau.

### Kết luận

TSP thuộc NP và khó ít nhất bằng HAM-CYCLE, nên TSP là **NP-đầy đủ**. $\blacksquare$

> **Dễ nhầm:** quy dẫn ngược từ TSP về HAM-CYCLE. Chiều đúng là *bài đã biết khó → bài cần chứng minh*. Slide cũng ghi ngược hai giá trị 0 và 1 của $c$, hãy dùng bản ở trên.
