## q-ttud-lc-ch01-01

**Cái bẫy:** $a+b$ lớn nhất là $2\cdot10^{19}$, trong khi `unsigned long long` chỉ chứa tới khoảng $1{,}84\cdot10^{19}$. Cộng thẳng sẽ tràn.

**Ý tưởng:** tách chữ số cuối ra cộng riêng, như đặt tính trên giấy.

1. $a=10a_1+a_2$, $b=10b_1+b_2$.
2. Cộng hàng đơn vị: $a_2+b_2$, giữ lại một chữ số, nhớ phần còn lại.
3. Phần đầu là $a_1+b_1+$ nhớ, chỉ cỡ $2\cdot10^{18}$, không tràn.

**Ví dụ:** $a=27,\ b=58$. Đơn vị: $7+8=15$, viết 5 nhớ 1. Phần đầu: $2+5+1=8$. Kết quả 85.

```cpp
#include <iostream>
using namespace std;

int main() {
    unsigned long long a, b;
    cin >> a >> b;
    unsigned long long last = a % 10 + b % 10;       // tổng hai chữ số cuối
    unsigned long long head = a / 10 + b / 10 + last / 10;
    if (head > 0) cout << head;                      // không in số 0 thừa ở đầu
    cout << last % 10 << "\n";
}
```

> **Dễ nhầm:** quên trường hợp `head = 0`, khi đó 3 + 4 in ra "07".

## q-ttud-lc-ch01-02

**Ý tưởng:** ngoặc mở sau cùng phải được đóng trước tiên. Vào sau ra trước chính là **ngăn xếp**.

1. Gặp ngoặc mở: đẩy vào ngăn xếp.
2. Gặp ngoặc đóng: đỉnh ngăn xếp phải là ngoặc mở cùng loại, lấy ra. Không khớp hoặc ngăn xếp rỗng thì sai.
3. Hết xâu mà ngăn xếp rỗng thì hợp lệ.

**Chạy tay với `{[()]}`**

```mang
Đọc { [ ( : đẩy cả ba vào
ngăn xếp | { [ *(
Đọc ) : khớp với ( ở đỉnh, lấy ra
ngăn xếp | { *[
Đọc ] rồi } : lần lượt khớp, ngăn xếp rỗng → YES
ngăn xếp | _
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    cin >> s;
    vector<char> st;
    bool ok = true;
    for (char c : s) {
        if (c == '(' || c == '[' || c == '{') { st.push_back(c); continue; }
        char open = c == ')' ? '(' : c == ']' ? '[' : '{';
        if (st.empty() || st.back() != open) { ok = false; break; }
        st.pop_back();
    }
    cout << (ok && st.empty() ? "YES" : "NO") << "\n";
}
```

**Độ phức tạp:** O(n), mỗi ký tự vào và ra ngăn xếp nhiều nhất một lần.

> **Dễ nhầm:** chỉ đếm số ngoặc. Xâu `([)]` đủ số lượng từng loại nhưng vẫn sai thứ tự.

## q-ttud-lc-ch01-03

**Ý tưởng:** hai việc tách bạch.

1. **Đếm** số lần xuất hiện bằng `map<string,int>`.
2. **Sắp xếp** các từ phân biệt theo tần suất giảm dần, bằng nhau thì theo thứ tự từ điển. In $k$ từ đầu.

**Ví dụ:** `cat dog ant dog cat ant`. Đếm được ant 2, cat 2, dog 2. Bằng nhau hết nên xếp theo chữ cái: ant, cat, dog.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    unordered_map<string, int> cnt;
    for (string w; n-- && cin >> w; ) cnt[w]++;
    vector<pair<string, int>> v(cnt.begin(), cnt.end());
    sort(v.begin(), v.end(), [](const auto &a, const auto &b) {
        if (a.second != b.second) return a.second > b.second;  // tần suất giảm
        return a.first < b.first;                              // từ điển tăng
    });
    for (int i = 0; i < k; i++) cout << v[i].first << ' ' << v[i].second << "\n";
}
```

**Độ phức tạp:** đếm O(n), sắp xếp O(D log D) với D là số từ phân biệt.

> **Dễ nhầm:** hàm so sánh phải trả về `false` khi hai phần tử bằng nhau. Dùng `>=` thay `>` làm `sort` chạy sai hoặc lỗi.

## q-ttud-lc-ch01-04

**Ý tưởng:** `set` luôn giữ các phần tử **đã sắp xếp** và có sẵn hai hàm đúng với đề:

| Cần tìm | Hàm |
|---|---|
| Nhỏ nhất **≥ x** | `lower_bound(x)` |
| Nhỏ nhất **> x** | `upper_bound(x)` |

Cả hai trả về `end()` khi không có phần tử nào.

```mang
S = {2, 4, 6, 8, 10}
lower_bound(4) | 2 *4 6 8 10
upper_bound(4) | 2 4 *6 8 10
lower_bound(3) | 2 *4 6 8 10
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int q;
    cin >> q;
    set<int> s;
    while (q--) {
        string op; int x;
        cin >> op >> x;
        if (op == "+") s.insert(x);
        else if (op == "-") s.erase(x);
        else {
            auto it = op == ">=" ? s.lower_bound(x) : s.upper_bound(x);
            if (it == s.end()) cout << "NONE\n";
            else cout << *it << "\n";
        }
    }
}
```

**Độ phức tạp:** mỗi thao tác O(log n).

> **Dễ nhầm:** viết `lower_bound(s.begin(), s.end(), x)`. Cách này trên `set` chạy O(n). Phải gọi hàm thành viên `s.lower_bound(x)`.

## q-ttud-lc-ch01-05

**Ý tưởng:** mỗi lần cần lấy phần tử lớn nhất, đúng việc của **hàng đợi ưu tiên**. Hai người cùng mức ưu tiên thì ai đến trước ra trước, nên cần lưu thêm **số thứ tự đến**.

**Mẹo:** `priority_queue` lấy phần tử lớn nhất ra trước. Lưu số thứ tự **âm** thì người đến sớm có giá trị lớn hơn.

| Người | p | −thứ tự | Lấy ra lượt |
|---|---|---|---|
| binh | 5 | −2 | **1** |
| chi | 5 | −3 | 2 |
| an | 3 | −1 | 3 |

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int q;
    cin >> q;
    priority_queue<tuple<int, int, string>> pq;      // (ưu tiên, -thứ tự đến, tên)
    for (int t = 1; t <= q; t++) {
        string op;
        cin >> op;
        if (op == "IN") {
            string name; int p;
            cin >> name >> p;
            pq.push({p, -t, name});
        } else if (pq.empty()) cout << "EMPTY\n";
        else { cout << get<2>(pq.top()) << "\n"; pq.pop(); }
    }
}
```

**Độ phức tạp:** mỗi sự kiện O(log n).

> **Dễ nhầm:** không lưu thứ tự đến. Khi đó hai người bằng mức ưu tiên sẽ được so theo tên, sai yêu cầu.

## q-ttud-lc-ch01-06

**Ý tưởng:** làm đúng như đề mô tả bằng `queue`. Đưa người đầu xuống cuối $k-1$ lần, rồi cho người đầu ra.

**Chạy tay với n = 7, k = 3**

```mang
Chuyển 1, 2 xuống cuối, người 3 ra
hàng | *3 4 5 6 7 1 2
Chuyển 4, 5 xuống cuối, người 6 ra
hàng | *6 7 1 2 4 5
Chuyển 7, 1 xuống cuối, người 2 ra
hàng | *2 4 5 7 1
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, k;
    cin >> n >> k;
    queue<int> q;
    for (int i = 1; i <= n; i++) q.push(i);
    while (!q.empty()) {
        for (int i = (k - 1) % q.size(); i > 0; i--) { q.push(q.front()); q.pop(); }
        cout << q.front() << ' ';
        q.pop();
    }
    cout << "\n";
}
```

**Vì sao lấy `(k - 1) % q.size()`:** chuyển đủ một vòng thì hàng không đổi, nên bỏ được các vòng thừa.

**Độ phức tạp:** nhiều nhất $n\cdot\min(n,k)=4\cdot10^6$ bước.

## q-ttud-lc-ch01-07

**Ý tưởng:** chèn vào giữa `string` tốn O(n). Thay vào đó dùng **hai ngăn xếp** đặt đối đầu nhau, con trỏ nằm ở giữa.

```mang
abcd, con trỏ ở cuối
trái | a b c d
phải | _
Sau L, L: hai ký tự sang bên phải
trái | a b
phải | c d
Sau I x: đẩy x vào ngăn trái
trái | a b *x
phải | c d
Sau D, D: bỏ hai ký tự ở ngăn trái
trái | a
phải | c d
```

| Lệnh | Việc cần làm |
|---|---|
| L | Chuyển đỉnh của ngăn trái sang ngăn phải |
| R | Chuyển đỉnh của ngăn phải sang ngăn trái |
| D | Bỏ đỉnh của ngăn trái |
| I c | Đẩy c vào ngăn trái |

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    string l, r;                       // r lưu ngược: ký tự sát con trỏ nằm cuối
    int q;
    cin >> l >> q;
    while (q--) {
        char op;
        cin >> op;
        if (op == 'L') { if (!l.empty()) { r += l.back(); l.pop_back(); } }
        else if (op == 'R') { if (!r.empty()) { l += r.back(); r.pop_back(); } }
        else if (op == 'D') { if (!l.empty()) l.pop_back(); }
        else { char c; cin >> c; l += c; }
    }
    reverse(r.begin(), r.end());
    l += r;
    cout << (l.empty() ? "EMPTY" : l) << "\n";
}
```

**Độ phức tạp:** mỗi lệnh O(1).

> **Dễ nhầm:** quên đảo ngăn phải trước khi ghép. Ngăn phải lưu ký tự gần con trỏ nhất ở trên cùng.

## q-ttud-lc-ch01-08

**Ý tưởng:** `string` của C++ có sẵn hai hàm đúng yêu cầu:

- `s.substr(pos, len)` lấy xâu con.
- `s.replace(pos, len, w)` thay `len` ký tự từ `pos` bằng `w`. Hai độ dài không cần bằng nhau.

**Chạy tay:** `helloworld`, lệnh `rep 5 5 abc`:

```mang
chỉ số | 0 1 2 3 4 5 6 7 8 9
trước | h e l l o *w *o *r *l *d
sau | h e l l o !a !b !c
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    int q;
    cin >> s >> q;
    while (q--) {
        string op; int pos, len;
        cin >> op >> pos >> len;
        if (op == "sub") cout << s.substr(pos, len) << "\n";
        else { string w; cin >> w; s.replace(pos, len, w); }
    }
}
```

**Độ phức tạp:** mỗi lệnh O(|s|), tổng khoảng $10^6$.

> **Dễ nhầm:** tham số thứ hai của `substr` là **độ dài**, không phải vị trí kết thúc.

## q-ttud-lc-ch01-09

**Ý tưởng:** dùng `vector`. Phần cần cẩn thận là giới hạn chỉ số.

`erase l r` xóa nửa khoảng $[l,r)$, tức xóa $l$ tới $r-1$. Phần vượt quá mảng thì bỏ qua, nên cắt cả hai đầu về kích thước mảng trước khi xóa.

```mang
erase 0 3 trên mảng 4 phần tử
chỉ số | 0 1 2 3
trước | *1 *2 *3 4
sau | !4
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    int q;
    cin >> q;
    vector<int> v;
    while (q--) {
        string op;
        cin >> op;
        if (op == "push") { int x; cin >> x; v.push_back(x); }
        else if (op == "pop") { if (!v.empty()) v.pop_back(); }
        else if (op == "size") cout << v.size() << "\n";
        else if (op == "get") {
            size_t i; cin >> i;
            if (i < v.size()) cout << v[i] << "\n";
            else cout << "ERROR\n";
        } else {
            size_t l, r; cin >> l >> r;
            l = min(l, v.size()); r = min(r, v.size());
            v.erase(v.begin() + l, v.begin() + r);
        }
    }
}
```

**Độ phức tạp:** `push`, `pop`, `get` là O(1), `erase` là O(n).

> **Dễ nhầm:** gọi `v.pop_back()` hay `v[i]` khi chỉ số không hợp lệ. C++ không báo lỗi mà chạy sai.

## q-ttud-lc-ch02-01

**Ý tưởng:** cộng lại từ đầu mỗi truy vấn tốn $10^5\cdot10^5$ bước, quá chậm. Tính sẵn **mảng cộng dồn** $S[k]=a_1+\cdots+a_k$. Khi đó

$$a_i+\cdots+a_j=S[j]-S[i-1]$$

```mang
Truy vấn (2, 4): S[4] − S[1] = 10 − 1 = 9
chỉ số | 0 1 2 3 4 5
a | _ 1 *2 *3 *4 5
S | 0 !1 3 6 !10 15
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, q;
    cin >> n;
    vector<long long> s(n + 1, 0);
    for (int i = 1; i <= n; i++) { cin >> s[i]; s[i] += s[i - 1]; }
    cin >> q;
    while (q--) {
        int i, j;
        cin >> i >> j;
        cout << s[j] - s[i - 1] << "\n";
    }
}
```

**Độ phức tạp:** O(n + Q).

> **Dễ nhầm:** dùng `int`. Tổng có thể tới $10^{14}$, bắt buộc `long long`. Và trừ $S[i-1]$ chứ không phải $S[i]$.

## q-ttud-lc-ch02-02

**Ý tưởng:** cộng dồn hai chiều. $S[i][j]$ là tổng cả hình chữ nhật từ góc $(1,1)$ tới $(i,j)$.

**Dựng bảng:** $S[i][j]=S[i-1][j]+S[i][j-1]-S[i-1][j-1]+a[i][j]$. Phần góc bị cộng hai lần nên trừ bớt một lần.

**Truy vấn:** lấy hình lớn, bỏ phần trên, bỏ phần trái, cộng lại góc bị trừ hai lần.

```svg
<svg viewBox="0 0 520 190" width="520" height="190"><rect class="dim" x="10" y="10" width="220" height="160"/><rect class="on" x="100" y="80" width="130" height="90"/><path class="l" d="M10 80H230M100 10V170"/><text x="55" y="50" text-anchor="middle">góc</text><text x="165" y="50" text-anchor="middle">trên</text><text x="55" y="130" text-anchor="middle">trái</text><text x="165" y="130" text-anchor="middle">cần tính</text><text x="250" y="50">cần tính =</text><text x="250" y="76">S[r2][c2]</text><text x="250" y="102">− S[r1−1][c2]   (bỏ trên và góc)</text><text x="250" y="128">− S[r2][c1−1]   (bỏ trái và góc)</text><text x="250" y="154">+ S[r1−1][c1−1]   (bù lại góc)</text></svg>
```

**Kiểm tra với ma trận 1 2 3 / 4 5 6, truy vấn (1,2)–(2,2):** $S[2][2]-S[0][2]-S[2][1]+S[0][1]=12-0-5+0=7=2+5$.

```cpp
#include <bits/stdc++.h>
using namespace std;

long long s[1005][1005];

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, m, q;
    cin >> n >> m;
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++) {
            cin >> s[i][j];
            s[i][j] += s[i - 1][j] + s[i][j - 1] - s[i - 1][j - 1];
        }
    cin >> q;
    while (q--) {
        int r1, c1, r2, c2;
        cin >> r1 >> c1 >> r2 >> c2;
        cout << s[r2][c2] - s[r1 - 1][c2] - s[r2][c1 - 1] + s[r1 - 1][c1 - 1] << "\n";
    }
}
```

**Độ phức tạp:** O(nm + Q).

## q-ttud-lc-ch02-03

**Ý tưởng:** mảng đã tăng dần nên dùng **hai con trỏ** từ hai đầu.

- Tổng nhỏ hơn Q: cần lớn hơn, dời con trỏ trái sang phải.
- Tổng lớn hơn Q: cần nhỏ hơn, dời con trỏ phải sang trái.
- Bằng Q: đếm một cặp, dời cả hai.

**Chạy tay với Q = 10**

```mang
1 + 8 = 9 < 10, tăng i
a | *1 2 3 4 6 *8
2 + 8 = 10, đếm 1, dời cả hai
a | ~1 *2 3 4 6 *8
3 + 6 = 9 < 10, tăng i
a | ~1 ~2 *3 4 *6 ~8
4 + 6 = 10, đếm 2
a | ~1 ~2 ~3 *4 *6 ~8
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n; long long q;
    cin >> n >> q;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    int i = 0, j = n - 1, res = 0;
    while (i < j) {
        long long t = a[i] + a[j];
        if (t == q) { res++; i++; j--; }
        else if (t < q) i++;
        else j--;
    }
    cout << res << "\n";
}
```

**Vì sao không bỏ sót:** khi $a_i+a_j<Q$ thì $a_i$ ghép với phần tử lớn nhất còn lại vẫn thiếu, nên $a_i$ không thể thuộc cặp nào. Bỏ đi là an toàn.

**Độ phức tạp:** O(n), mỗi bước bỏ ít nhất một phần tử.

> **Dễ nhầm:** cách này chỉ đúng khi mảng đã sắp xếp và các phần tử khác nhau.

## q-ttud-lc-ch02-04

**Ý tưởng:** **cửa sổ trượt**. Mở rộng đầu phải từng bước. Khi tổng vượt Q thì co đầu trái cho tới khi hợp lệ.

**Chạy tay với Q = 7**

```mang
Tổng 1+2+3+1 = 7, độ dài 4
a | *1 *2 *3 *1 1 5
Thêm 1 thành 8 > 7, bỏ số 1 đầu: tổng 7, độ dài vẫn 4
a | ~1 *2 *3 *1 *1 5
Thêm 5 thành 12, bỏ 2, 3: tổng 7, độ dài 3
a | ~1 ~2 ~3 *1 *1 *5
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n; long long q;
    cin >> n >> q;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    long long sum = 0;
    int l = 0, best = 0;
    for (int r = 0; r < n; r++) {
        sum += a[r];
        while (sum > q) sum -= a[l++];
        best = max(best, r - l + 1);
    }
    cout << best << "\n";
}
```

**Độ phức tạp:** O(n). Đầu trái chỉ tiến, tổng cộng nhiều nhất $n$ bước.

> **Vì sao cần số không âm:** thêm phần tử thì tổng không giảm. Nếu có số âm, bỏ bớt bên trái chưa chắc làm tổng nhỏ đi và cách này sai.

## q-ttud-lc-ch02-05

**Ý tưởng:** **bảng thưa**. Tính sẵn vị trí nhỏ nhất của mọi đoạn có độ dài $2^k$. Một đoạn bất kỳ được phủ kín bởi **hai** đoạn như vậy, chồng lên nhau cũng không sao vì phép lấy nhỏ nhất không bị ảnh hưởng.

$$M[k][i]=\text{chỗ nhỏ hơn giữa }M[k-1][i]\text{ và }M[k-1][i+2^{k-1}]$$

**Truy vấn (4, 14):** dài 11, lấy $k=3$ vì $2^3=8\le11$. Hai đoạn: 4–11 và 7–14.

```mang
chỉ số | 4 5 6 7 8 9 10 11 12 13 14
a | 6 8 7 3 3 5 8 9 *1 2 6
đoạn 1 | *x *x *x *x *x *x *x *x _ _ _
đoạn 2 | _ _ _ !x !x !x !x !x !x !x !x
```

Đoạn 1 nhỏ nhất ở 7, đoạn 2 ở 12. Vì $1<3$ nên trả lời **12**.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, q;
    cin >> n;
    vector<int> a(n);
    for (auto &x : a) cin >> x;
    int K = __lg(n) + 1;
    vector<vector<int>> M(K, vector<int>(n));
    auto better = [&](int x, int y) {                 // giá trị nhỏ hơn, bằng nhau lấy chỉ số nhỏ
        if (a[x] != a[y]) return a[x] < a[y] ? x : y;
        return min(x, y);
    };
    for (int i = 0; i < n; i++) M[0][i] = i;
    for (int k = 1; k < K; k++)
        for (int i = 0; i + (1 << k) <= n; i++)
            M[k][i] = better(M[k - 1][i], M[k - 1][i + (1 << (k - 1))]);
    cin >> q;
    while (q--) {
        int i, j;
        cin >> i >> j;
        int k = __lg(j - i + 1);
        cout << better(M[k][i], M[k][j - (1 << k) + 1]) << "\n";
    }
}
```

`__lg(x)` cho $\lfloor\log_2x\rfloor$.

**Độ phức tạp:** dựng O(n log n), mỗi truy vấn O(1).

> **Khi nào không dùng được:** mảng có cập nhật, phải dùng cây phân đoạn. Phép **tổng** cũng không dùng được kiểu hai đoạn chồng nhau, vì phần chồng bị cộng hai lần.

## q-ttud-lc-ch02-06

**Ý tưởng:** **cây phân đoạn**. Mỗi nút giữ giá trị lớn nhất của một đoạn, nút cha lấy lớn nhất của hai con.

```mermaid
flowchart TB
    A["đoạn 1–5<br/>max 5"] --> B["1–3<br/>max 5"]
    A --> C["4–5<br/>max 4"]
    B --> D["1–2<br/>max 5"]
    B --> E["3<br/>2"]
    C --> F["4<br/>4"]
    C --> G["5<br/>3"]
    D --> H["1<br/>1"]
    D --> I["2<br/>5"]
```

- **Cập nhật:** sửa một lá, đi ngược lên tính lại các nút trên đường. Khoảng $\log n$ nút.
- **Hỏi:** nút nằm trọn trong đoạn hỏi thì lấy luôn, nằm ngoài thì bỏ, giao một phần thì hỏi hai con.

**Ví dụ:** `update 2 0` đổi lá 2 thành 0. Đoạn 1–2 còn 1, đoạn 1–3 còn 2, gốc còn 4.

```cpp
#include <bits/stdc++.h>
using namespace std;

const int NEG = INT_MIN;
int n, q, t[400005], a[100005];

void build(int id, int l, int r) {
    if (l == r) { t[id] = a[l]; return; }
    int m = (l + r) / 2;
    build(2 * id, l, m); build(2 * id + 1, m + 1, r);
    t[id] = max(t[2 * id], t[2 * id + 1]);
}
void update(int id, int l, int r, int i, int v) {
    if (l == r) { t[id] = v; return; }
    int m = (l + r) / 2;
    if (i <= m) update(2 * id, l, m, i, v);
    else update(2 * id + 1, m + 1, r, i, v);
    t[id] = max(t[2 * id], t[2 * id + 1]);
}
int query(int id, int l, int r, int i, int j) {
    if (j < l || r < i) return NEG;                  // không giao
    if (i <= l && r <= j) return t[id];              // nằm trọn
    int m = (l + r) / 2;
    return max(query(2 * id, l, m, i, j), query(2 * id + 1, m + 1, r, i, j));
}

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    cin >> n;
    for (int i = 1; i <= n; i++) cin >> a[i];
    build(1, 1, n);
    cin >> q;
    while (q--) {
        string op; int x, y;
        cin >> op >> x >> y;
        if (op == "update") update(1, 1, n, x, y);
        else cout << query(1, 1, n, x, y) << "\n";
    }
}
```

**Độ phức tạp:** dựng O(n), mỗi thao tác O(log n).

> **Dễ nhầm:** khai báo cây chỉ $2n$ phần tử. Với cách đánh số $2id$, $2id+1$ cần **4n**. Và giá trị trả về khi không giao phải là âm vô cùng, không phải 0, vì mảng có số âm.

## q-ttud-lc-ch02-07

**Ý tưởng:** **mảng hiệu**. Thay vì cộng cả đoạn, chỉ đánh dấu chỗ bắt đầu và chỗ kết thúc:

- `d[l] += x`: từ đây trở đi cộng thêm x.
- `d[r+1] -= x`: từ đây trở đi thôi cộng.

Cuối cùng cộng dồn `d` là biết mỗi vị trí được cộng bao nhiêu.

```mang
Ba thao tác: 1 3 +2, 2 5 +3, 4 4 −1
chỉ số | 1 2 3 4 5 6
d | 2 3 0 -3 1 -3
cộng dồn | *2 *5 *5 *2 *3 0
```

Ở vị trí 4: $-2$ do hết đoạn một, $-1$ do thao tác ba, tổng $-3$.

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> a(n + 2), d(n + 2, 0);
    for (int i = 1; i <= n; i++) cin >> a[i];
    while (q--) {
        int l, r; long long x;
        cin >> l >> r >> x;
        d[l] += x;
        d[r + 1] -= x;
    }
    long long add = 0;
    for (int i = 1; i <= n; i++) {
        add += d[i];
        cout << a[i] + add << ' ';
    }
    cout << "\n";
}
```

**Độ phức tạp:** O(n + Q). Mỗi thao tác chỉ sửa hai ô.

> **Nhớ cặp đôi:** cộng dồn dùng cho *hỏi tổng đoạn*, mảng hiệu dùng cho *cộng cả đoạn*. Hai phép này ngược nhau.

## q-ttud-lc-ch02-08

**Ý tưởng:** cửa sổ trượt, nhưng ngược với bài "dài nhất". Mở rộng phải tới khi **đủ** tổng, rồi co trái **chừng nào còn đủ**, mỗi lần co ghi lại độ dài.

**Chạy tay với S = 7**

```mang
2+3+1+2 = 8 đủ, dài 4
a | *2 *3 *1 *2 4 3
Bỏ 2, thêm 4 được 10. Bỏ 3 còn 7, dài 3
a | ~2 ~3 *1 *2 *4 3
Thêm 3 được 10, bỏ 1, bỏ 2 còn 7, dài 2
a | ~2 ~3 ~1 ~2 *4 *3
```

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n; long long s;
    cin >> n >> s;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    long long sum = 0;
    int l = 0, best = n + 1;
    for (int r = 0; r < n; r++) {
        sum += a[r];
        while (sum >= s) {
            best = min(best, r - l + 1);      // ghi trước khi co
            sum -= a[l++];
        }
    }
    cout << (best > n ? 0 : best) << "\n";
}
```

**Độ phức tạp:** O(n).

| | Dài nhất có tổng ≤ Q | Ngắn nhất có tổng ≥ S |
|---|---|---|
| Co khi | Vi phạm | Còn thỏa |
| Ghi kết quả | Sau khi co xong | Trong lúc co |

## q-ttud-lc-ch02-09

**Ý tưởng:** mảng không đổi, hỏi rất nhiều nên dùng **bảng thưa**, một bảng cho lớn nhất, một bảng cho nhỏ nhất.

Với đoạn $[l,r]$: $k=\lfloor\log_2(r-l+1)\rfloor$, ghép hai đoạn dài $2^k$ bắt đầu ở $l$ và ở $r-2^k+1$.

**Ví dụ:** dãy 5 3 7 6 9 2 8 4, truy vấn 5–7. Dài 3, $k=1$. Hai đoạn: 5–6 là {9, 2}, 6–7 là {2, 8}. Lớn nhất 9, nhỏ nhất 2, hiệu 7.

```cpp
#include <bits/stdc++.h>
using namespace std;

int hi[17][100005], lo[17][100005];

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    for (int i = 1; i <= n; i++) { cin >> hi[0][i]; lo[0][i] = hi[0][i]; }
    for (int k = 1; (1 << k) <= n; k++)
        for (int i = 1; i + (1 << k) - 1 <= n; i++) {
            int j = i + (1 << (k - 1));
            hi[k][i] = max(hi[k - 1][i], hi[k - 1][j]);
            lo[k][i] = min(lo[k - 1][i], lo[k - 1][j]);
        }
    while (q--) {
        int l, r;
        cin >> l >> r;
        int k = __lg(r - l + 1), j = r - (1 << k) + 1;
        cout << max(hi[k][l], hi[k][j]) - min(lo[k][l], lo[k][j]) << "\n";
    }
}
```

**Độ phức tạp:** dựng O(n log n), mỗi truy vấn O(1).

**Kiểm tra tràn:** hiệu lớn nhất là $2\cdot10^9$, vẫn dưới giới hạn `int` là $2{,}147\cdot10^9$.

## q-ttud-lc-ch02-10

**Ý tưởng:** có cập nhật nên mảng cộng dồn không dùng được, sửa một ô phải tính lại cả mảng. Dùng **cây Fenwick**, mỗi ô giữ tổng của một đoạn có độ dài bằng bit 1 thấp nhất của chỉ số.

`i & -i` cho bit 1 thấp nhất. Ví dụ $6=110_2$ thì bit thấp nhất là 2, ô 6 giữ tổng $a_5+a_6$.

```mang
chỉ số | 1 2 3 4 5 6 7 8
ô giữ đoạn | 1 1–2 3 1–4 5 5–6 7 1–8
tổng 7 số đầu = ô 7 + ô 6 + ô 4
lấy | _ _ _ *4 _ *6 *7 _
```

- **Tổng $i$ số đầu:** cộng ô $i$, rồi trừ bit thấp nhất, lặp lại: 7 → 6 → 4 → 0.
- **Cộng thêm vào $a_i$:** sửa ô $i$, rồi cộng bit thấp nhất: 5 → 6 → 8.

Lệnh `set` đổi thành "cộng thêm phần chênh lệch".

```cpp
#include <bits/stdc++.h>
using namespace std;

int n, q;
long long f[100005];
void add(int i, long long x) { for (; i <= n; i += i & -i) f[i] += x; }
long long pre(int i) { long long s = 0; for (; i > 0; i -= i & -i) s += f[i]; return s; }

int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    cin >> n;
    vector<long long> a(n + 1);
    for (int i = 1; i <= n; i++) { cin >> a[i]; add(i, a[i]); }
    cin >> q;
    while (q--) {
        string op; long long x, y;
        cin >> op >> x >> y;
        if (op == "set") { add(x, y - a[x]); a[x] = y; }
        else cout << pre(y) - pre(x - 1) << "\n";
    }
}
```

**Độ phức tạp:** mỗi thao tác O(log n).

> **Dễ nhầm:** quên cập nhật `a[x] = y` sau khi `set`, lần `set` sau sẽ tính chênh lệch sai. Chỉ số phải bắt đầu từ 1, vì `0 & -0 = 0` gây lặp vô hạn.
