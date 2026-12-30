# Chương 6: Thuật toán Hình học (Computational Geometry)

> **Mã bài**: `ttud-ch06` · **Tuần**: W13 · **Nguồn**: `week13-chap6-geometry.pdf` (33 slide)  
> **Mục lục**: [00-muc-luc.md](00-muc-luc.md) · **Bản tóm tắt gốc**: [../lessons/ch06-hinh-hoc.md](../lessons/ch06-hinh-hoc.md) · **Luyện code**: [../luyen-code/](../luyen-code/)

---

## 1. Tổng quan & Mục tiêu học

Hình học tính toán trong lập trình thi đấu ưu tiên **phép toán số nguyên chính xác** (tránh chia, tránh `sqrt` và tránh sai số dấu phẩy động `double` nếu có thể). Chương 6 gồm 3 khối kiến thức cốt lõi:

1. **Bộ công thức hình học phẳng cơ bản**: vector, thẳng hàng, tích vô hướng (*dot*), tích có hướng (*cross*), phương trình đường thẳng, khoảng cách, giao 2 đoạn/đường thẳng, diện tích đa giác.
2. **Tìm bao lồi (*Convex Hull*)** bằng thuật toán **Graham Scan** (bài `P.08.13.05`).
3. **Kiểm tra điểm nằm trong đa giác lồi** trong thời gian **$O(\log n)$** mỗi truy vấn bằng tìm kiếm nhị phân theo góc (bài `P.08.13.06`).

**Mục tiêu sau khi học xong:**
- Thành thạo dấu của **tích có hướng** để phân biệt rẽ trái (CCW), thẳng hàng, rẽ phải (CW) và tính diện tích đa giác bằng công thức Shoelace.
- Hiểu rõ lý do dùng `long long` (`1LL * xa * yb`) và xử lý trường hợp biên thẳng hàng (bao gồm giao 2 đoạn thẳng thẳng hàng và các điểm thẳng hàng trên bao lồi).
- Tự code sạch và chạy tay được **Graham Scan** $O(n \log n)$ và **Point-in-Convex** $O(\log n)$.

---

## 2. Lý thuyết cốt lõi & Giải thích trực quan

### 2.1. Các công thức hình học cơ bản (W13 s5–s18)

Cho các điểm nguyên trên mặt phẳng Oxy: $A(x_A, y_A)$, $B(x_B, y_B)$, $O(x_O, y_O)$.

| Phép toán | Công thức | Ý nghĩa hình học / Dấu |
| --- | --- | --- |
| **Vector** $\overrightarrow{AB}$ | $(x_B - x_A,\ y_B - y_A)$ | Vector chỉ hướng từ $A$ đến $B$ |
| **3 điểm thẳng hàng** | $(x_A - x_B)(y_A - y_C) = (x_A - x_C)(y_A - y_B)$ | Tránh phép chia hệ số góc (an toàn với đường thẳng đứng!) |
| **Tích vô hướng** (*Dot*) | $\overrightarrow{OA} \cdot \overrightarrow{OB} = x_a x_b + y_a y_b = |\overrightarrow{OA}||\overrightarrow{OB}|\cos\alpha$ | `> 0`: góc nhọn (cùng phía đt $\perp OA$) · `= 0`: vuông góc · `< 0`: góc tù |
| **Tích có hướng** (*Cross*) | $\overrightarrow{OA} \times \overrightarrow{OB} = x_a y_b - y_a x_b = |\overrightarrow{OA}||\overrightarrow{OB}|\sin\alpha$ | **`> 0`: rẽ trái (CCW)** · `= 0`: thẳng hàng · **`< 0`: rẽ phải (CW)** |
| **Diện tích tam giác** | $S_{\triangle OAB} = \dfrac{1}{2} |\overrightarrow{OA} \times \overrightarrow{OB}|$ | Dùng số nguyên giữ $2S$ để khỏi bị sai số chia 2 |
| **Đường thẳng qua $A, B$** | $ax + by + c = 0$ với $a = y_A - y_B,\ b = x_B - x_A,\ c = x_A y_B - y_A x_B$ | Vector pháp tuyến $\vec{n} = (y_A - y_B, x_B - x_A)$ |
| **Khoảng cách điểm–đường thẳng** | $\text{dist}(l, P) = \dfrac{|a x_P + b y_P + c|}{\sqrt{a^2 + b^2}} = \dfrac{|\overrightarrow{AB} \times \overrightarrow{AP}|}{|\overrightarrow{AB}|}$ | Dựa vào công thức diện tích $\triangle ABP$ |
| **Giao điểm 2 đường thẳng** | $x_O = \dfrac{c_2 b_1 - c_1 b_2}{D},\ y_O = \dfrac{c_1 a_2 - c_2 a_1}{D}$, với $D = a_1 b_2 - a_2 b_1$ | **Kiểm tra $D \ne 0$!** ($D = 0$: song song hoặc trùng nhau) |
| **Giao 2 đoạn thẳng $AB, CD$** | $(\overrightarrow{AB} \times \overrightarrow{AC})(\overrightarrow{AB} \times \overrightarrow{AD}) \le 0$ **và** $(\overrightarrow{CD} \times \overrightarrow{CA})(\overrightarrow{CD} \times \overrightarrow{CB}) \le 0$ | **Bổ sung biên**: nếu cả 4 điểm thẳng hàng, kiểm tra thêm giao hình chữ nhật bao (*bounding box*)! |
| **Diện tích đa giác đơn** | $S = \dfrac{1}{2} \left| \sum_{i=1}^{n-2} (\overrightarrow{P_0 P_i} \times \overrightarrow{P_0 P_{i+1}}) \right|$ | Tổng có dấu nên **đúng cả với đa giác lõm**! |

*(Tương đương với công thức Shoelace quen thuộc: $S = \frac{1}{2} \left| \sum_{i=0}^{n-1} (x_i y_{i+1} - x_{i+1} y_i) \right|$ với $P_n \equiv P_0$.)*

### 2.2. Bao lồi — Thuật toán Graham Scan (`P.08.13.05`, W13 s19–s25)

**Bao lồi (*Convex Hull*)** của tập $n$ điểm là đa giác lồi có diện tích nhỏ nhất (hoặc chu vi nhỏ nhất) chứa toàn bộ các điểm (như sợi dây chun căng quanh các chiếc đinh đóng trên mặt bảng).

![Bao lồi Graham Scan và kiểm tra hướng quay CCW](../../web-data/diagrams/svg-ttud-convex-hull-ccw.svg)

**Trực giác Graham Scan**:
1. Chọn điểm **thấp nhất** `P[0]` (nhỏ nhất theo $y$; nếu bằng nhau thì nhỏ nhất theo $x$). Điểm này chắc chắn thuộc bao lồi và toàn bộ các điểm còn lại nằm ở nửa mặt phẳng phía trên (góc cực trong $[0, \pi]$).
2. Sắp xếp $P[1..n-1]$ theo **góc cực tăng dần ngược chiều kim đồng hồ (CCW)** quanh `P[0]`. Không cần gọi hàm `atan2` chậm và có sai số: chỉ cần so sánh `cross(P[0], A, B)`:
   - Nếu `cross > 0`: `A` đứng trước `B` (tia `P[0]A` nằm bên phải tia `P[0]B`, góc nhỏ hơn).
   - Nếu `cross == 0` (cùng tia): điểm **gần `P[0]` hơn** đứng trước (`dist2(P[0], A) < dist2(P[0], B)`).
3. Duyệt lần lượt các điểm theo thứ tự đã sắp xếp, duy trì ngăn xếp `C` (các đỉnh bao lồi tạm thời đi theo chiều CCW):
   - Mỗi khi thêm điểm mới `P[i]`, kiểm tra 3 điểm liên tiếp `(C[size-2], C[size-1], P[i])`.
   - Nếu **`ccw <= 0`** (rẽ phải hoặc thẳng hàng → tạo góc lõm/thừa đỉnh ở giữa), **pop `C[size-1]`** khỏi stack và lặp lại cho đến khi thực sự rẽ trái (`ccw > 0`) rồi mới đẩy `P[i]` vào!

### 2.3. Kiểm tra điểm nằm trong đa giác lồi — $O(\log n)$ (`P.08.13.06`, W13 s26–s32)

Cho đa giác lồi $P[0], P[1], \dots, P[n-1]$ sắp theo thứ tự **CCW** (như đầu ra của Graham Scan). Ta coi đa giác được chia thành $n - 2$ rẻ quạt tam giác chung gốc `P[0]`: $\triangle P[0] P[1] P[2],\ \triangle P[0] P[2] P[3],\ \dots,\ \triangle P[0] P[n-2] P[n-1]$.

![Kiểm tra điểm nằm trong đa giác lồi O(log n)](../../web-data/diagrams/svg-ttud-point-in-convex.svg)

Để kiểm tra điểm truy vấn $T$ có nằm **bên trong hoặc trên cạnh** đa giác không:
1. **Kiểm tra góc biên**: $T$ phải nằm trong góc $\angle P[1] P[0] P[n-1]$, tức là:
   - `same_side(P[0], P[1], P[n-1], T)` (không nằm bên phải tia `P[0]P[1]`).
   - `same_side(P[0], P[n-1], P[1], T)` (không nằm bên trái tia `P[0]P[n-1]`).
2. **Tìm kiếm nhị phân rẻ quạt** (`l = 1`, `r = n - 1`):
   - Tìm chỉ số `l` lớn nhất sao cho `T` vẫn nằm cùng phía với `P[n-1]` đối với đường thẳng `P[0]P[l]`.
   - Khi `r - l == 1`, điểm `T` (nếu nằm trong đa giác) **bắt buộc** phải nằm trong tam giác $\triangle P[0] P[l] P[r]$.
3. **Kiểm tra cạnh đối diện $P[l] P[r]$**:
   - $T$ nằm trong/trên biên $\iff$ `same_side(P[l], P[r], P[0], T)` là `true`!

---

## 3. Các bước thực hiện & Mã giả / Code C++ mẫu sạch

### 3.1. Bộ hàm hình học cơ bản (an toàn với `long long`, xử lý đúng giao đoạn thẳng hàng)

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Point {
    long long x, y;
    Point(long long x = 0, long long y = 0) : x(x), y(y) {}
};

long long dist2(const Point& a, const Point& b) {
    long long dx = a.x - b.x, dy = a.y - b.y;
    return dx * dx + dy * dy;
}

long long cross(const Point& O, const Point& A, const Point& B) {
    return (A.x - O.x) * (B.y - O.y) - (A.y - O.y) * (B.x - O.x);
}

long long dot(const Point& O, const Point& A, const Point& B) {
    return (A.x - O.x) * (B.x - O.x) + (A.y - O.y) * (B.y - O.y);
}

int ccw(const Point& a, const Point& b, const Point& c) {
    long long cp = cross(a, b, c);
    return (cp == 0) ? 0 : (cp > 0 ? 1 : -1);
}

bool sameSide(const Point& a, const Point& b, const Point& c, const Point& d) {
    return ccw(a, b, c) * ccw(a, b, d) >= 0;
}

bool onSegment(const Point& a, const Point& b, const Point& p) {
    return ccw(a, b, p) == 0 &&
           min(a.x, b.x) <= p.x && p.x <= max(a.x, b.x) &&
           min(a.y, b.y) <= p.y && p.y <= max(a.y, b.y);
}

// Giao nhau đầy đủ cả trường hợp 4 điểm thẳng hàng
bool segmentsIntersect(const Point& a, const Point& b, const Point& c, const Point& d) {
    int c1 = ccw(a, b, c), c2 = ccw(a, b, d);
    int c3 = ccw(c, d, a), c4 = ccw(c, d, b);
    if (c1 * c2 < 0 && c3 * c4 < 0) return true;
    return onSegment(a, b, c) || onSegment(a, b, d) ||
           onSegment(c, d, a) || onSegment(c, d, b);
}

// Diện tích × 2 của đa giác đơn (chính xác tuyệt đối bằng số nguyên)
long long polygonArea2(const vector<Point>& P) {
    long long sum = 0;
    int n = (int)P.size();
    for (int i = 1; i + 1 < n; i++) {
        sum += cross(P[0], P[i], P[i + 1]);
    }
    return llabs(sum);
}
```

### 3.2. Graham Scan (`P.08.13.05`) & Point in Convex Polygon (`P.08.13.06`)

```cpp
// Trả về các đỉnh bao lồi theo thứ tự CCW (ngược chiều kim đồng hồ)
vector<Point> convexHull(vector<Point> pts) {
    int n = (int)pts.size();
    if (n <= 1) return pts;

    // 1. Đưa điểm thấp nhất (tie-break trái nhất) về pts[0]
    int k = 0;
    for (int i = 1; i < n; i++) {
        if (pts[i].y < pts[k].y || (pts[i].y == pts[k].y && pts[i].x < pts[k].x)) {
            k = i;
        }
    }
    swap(pts[0], pts[k]);
    Point pivot = pts[0];

    // 2. Sắp xếp theo góc cực tăng dần quanh pivot
    sort(pts.begin() + 1, pts.end(), [&](const Point& a, const Point& b) {
        long long cp = cross(pivot, a, b);
        if (cp == 0) return dist2(pivot, a) < dist2(pivot, b);
        return cp > 0;
    });

    // 3. Quét stack giữ góc rẽ trái chặt (ccw > 0)
    vector<Point> hull;
    for (const Point& p : pts) {
        while (hull.size() >= 2 && ccw(hull[hull.size() - 2], hull.back(), p) <= 0) {
            hull.pop_back();
        }
        hull.push_back(p);
    }
    return hull;
}

// Kiểm tra điểm T nằm trong hoặc trên biên đa giác lồi C (CCW, |C| >= 3) — O(log n)
bool pointInConvex(const vector<Point>& C, const Point& T) {
    int last = (int)C.size() - 1;
    if (last < 2) return false;
    if (!sameSide(C[0], C[1], C[last], T) || !sameSide(C[0], C[last], C[1], T)) {
        return false;
    }
    int l = 1, r = last;
    while (r - l > 1) {
        int mid = (l + r) >> 1;
        if (sameSide(C[0], C[mid], C[last], T)) l = mid;
        else r = mid;
    }
    return sameSide(C[l], C[r], C[0], T);
}
```

> [!TIP]
> **Xử lý bài `P.08.13.06` đầy đủ (sửa lỗi biến `res` ở slide 32)**:
> ```cpp
> vector<Point> C = convexHull(P);
> bool isConvex = ((int)C.size() == n); // kiểm tra tập n điểm tạo thành đa giác lồi chặt
> for (int k = 0; k < K; k++) {
>     Point T; cin >> T.x >> T.y;
>     int ans = isConvex ? (pointInConvex(C, T) ? 1 : 0) : 0;
>     cout << ans << '\n';
> }
> ```

---

## 4. Ví dụ minh họa chạy tay từng bước

### Ví dụ A: Graham Scan với đúng bộ dữ liệu mẫu slide `P.08.13.05` (W13 s19)

Tập 6 điểm: `(4,5), (5,3), (5,6), (2,5), (8,7), (3,7)`.

1. **Tìm `P[0]`**: Điểm có `y` nhỏ nhất là **`(5, 3)`** (`y = 3`).
2. **Sắp xếp góc cực quanh `P[0] = (5, 3)`**:

   | Điểm `P` | Vector `P[0]P` | `dist2(P[0], P)` | Thứ tự sau `sort` | Ghi chú |
   | :---: | :---: | :---: | :---: | --- |
   | `(5, 3)` | `(0, 0)` | `0` | **`P[0]`** | Gốc |
   | `(8, 7)` | `(3, 4)` | `25` | **`P[1]`** | $\approx 53.1^\circ$ |
   | `(5, 6)` | `(0, 3)` | `9` | **`P[2]`** | $90.0^\circ$ |
   | `(4, 5)` | `(-1, 2)` | `5` | **`P[3]`** | $\approx 116.6^\circ$ (**gần hơn** nên đứng trước `(3,7)`) |
   | `(3, 7)` | `(-2, 4)` | `20` | **`P[4]`** | $\approx 116.6^\circ$ (thẳng hàng với `(4,5)`: `cross = 0`) |
   | `(2, 5)` | `(-3, 2)` | `13` | **`P[5]`** | $\approx 146.3^\circ$ |

3. **Quét stack `C`**:

   | Bước | Xét điểm `P[i]` | Kiểm tra `cross(C[-2], C[-1], P[i])` | Hành động | Stack `C` sau bước |
   | :---: | :---: | --- | --- | --- |
   | Init | `P[0], P[1]` | — | Push cả hai | `[(5,3), (8,7)]` |
   | `i=2` | `(5, 6)` | `cross((5,3),(8,7),(5,6)) = (3)(3)-(4)(0) = +9 > 0` | Push | `[(5,3), (8,7), (5,6)]` |
   | `i=3` | `(4, 5)` | `cross((8,7),(5,6),(4,5)) = (-3)(-2)-(-1)(-4) = +2 > 0` | Push | `[(5,3), (8,7), (5,6), (4,5)]` |
   | `i=4` | `(3, 7)` | `cross((5,6),(4,5),(3,7)) = (-1)(1)-(-1)(-2) = -3 <= 0` | **Pop `(4,5)`** | `[(5,3), (8,7), (5,6)]` |
   | `i=4` | `(3, 7)` | `cross((8,7),(5,6),(3,7)) = (-3)(0)-(-1)(-5) = -5 <= 0` | **Pop `(5,6)`** | `[(5,3), (8,7)]` |
   | `i=4` | `(3, 7)` | `cross((5,3),(8,7),(3,7)) = (3)(4)-(4)(-2) = +20 > 0` | Push `(3,7)` | `[(5,3), (8,7), (3,7)]` |
   | `i=5` | `(2, 5)` | `cross((8,7),(3,7),(2,5)) = (-5)(-2)-(0)(-6) = +10 > 0` | Push `(2,5)` | `[(5,3), (8,7), (3,7), (2,5)]` |

- **Kết quả**: **4 đỉnh** theo chiều CCW: **`(5,3), (8,7), (3,7), (2,5)`** — khớp hoàn toàn stdout slide 19!

### Ví dụ B: Point-in-Convex với bao lồi `C = [(5,3), (8,7), (3,7), (2,5)]` (`last = 3`)

| Truy vấn `T` | Bước 1: Kiểm tra góc biên `(P0,P1)` & `(P0,P3)` | Bước 2: Chặt nhị phân `l, r` | Bước 3: `sameSide(C[l], C[r], C[0], T)` | Kết quả |
| :---: | --- | --- | --- | :---: |
| **`(4, 5)`** | `ccw(P0,P1,T)=+1` (cùng `+1`), `ccw(P0,P3,T)=-1` (cùng `-1`) → Đạt | `mid=2 (3,7)`: `ccw(P0,P2,P3)=+1`, `ccw(P0,P2,T)=0` → `1·0≥0` ⇒ `l=2, r=3` | `ccw((3,7),(2,5),(5,3))=+1`, `ccw((3,7),(2,5),(4,5))=+1` | **`1` (trong)** |
| **`(3, 7)`** | Đạt (nằm trên tia `P0P2`, cả 2 `sameSide` đều `true`) | `l=2, r=3` | `ccw((3,7),(2,5),(3,7))=0` → `1·0≥0` | **`1` (trên biên/đỉnh)** |
| **`(8, 7)`** | `ccw(P0,P1,T)=0` (đỉnh `P1`) → Đạt | `mid=2`: `ccw(P0,P2,T)=-1` (khác `+1`) ⇒ `r=2, l=1` | `ccw((8,7),(3,7),(5,3))=+1`, `ccw((8,7),(3,7),(8,7))=0` | **`1` (đỉnh của bao)** |
| **`(0, 0)`** | `ccw(P0,P3,P1)=-1`, `ccw(P0,P3,(0,0))=+1` → `-1 < 0` ⇒ Trượt ngay! | — | — | **`0` (ngoài)** |

---

## 5. Độ phức tạp thời gian & bộ nhớ

| Thuật toán / Thao tác | Tiền xử lý | Chạy chính / Truy vấn | Bộ nhớ |
| --- | :---: | :---: | :---: |
| Dot / Cross / Diện tích tam giác / Giao đoạn thẳng | — | $O(1)$ | $O(1)$ |
| Diện tích đa giác đơn (Shoelace) | — | $O(n)$ | $O(n)$ |
| **Graham Scan** (Bao lồi) | $O(n \log n)$ (sort) | $O(n)$ (quét stack) → tổng **$O(n \log n)$** | $O(n)$ |
| **Point in Convex Polygon** | Đã có bao lồi CCW | **$O(\log n)$** mỗi truy vấn | $O(n)$ |

---

## 6. Trường hợp đặc biệt & Lỗi thường gặp khi thi/code

1. **Tràn số `int` trong `cross` và `dist2`**: Nếu $|x|, |y| \le 10^9$ thì $(x_B - x_A)(y_C - y_A)$ có thể tới $4 \cdot 10^{18}$ — **chạm ngưỡng `long long`!** Nếu đề có tọa độ lớn hơn $10^9$ phải dùng `__int128`. Với $|x|, |y| \le 10^9$, luôn ép `long long` từ trước phép nhân.
2. **Giao 2 đoạn thẳng thẳng hàng nhưng rời nhau**: Công thức tích có hướng `<= 0` trong slide 16 trả về `0 <= 0` (`true`) dù 2 đoạn nằm rời nhau trên cùng 1 đường thẳng! Phải thêm kiểm tra `onSegment` (bounding box).
3. **Chia cho `0` khi tính giao 2 đường thẳng**: Luôn kiểm tra mẫu số `D = L1.a * L2.b - L2.a * L1.b != 0` trước khi chia!
4. **Dùng `double` / `atan2` để sort góc cực**: Dễ sai số khi 2 điểm gần như thẳng hàng → luôn dùng `cross` số nguyên trong hàm `cmp`.
5. **Tập điểm đầu vào suy biến (trùng điểm, toàn bộ thẳng hàng, $n < 3$)**: Với Graham Scan, nếu tất cả điểm thẳng hàng thì `hull.size()` sẽ bằng `2` (2 đầu mút) → khi truyền sang `pointInConvex` cần guard `if (hull.size() < 3) return false;`.
6. **Chú ý biên `onSegment` khi `sameSide` trả `true` cho trường hợp 2 điểm cùng phía `sc * sd == 0`**: Hàm `pointInConvex` dựa vào `sc * sd >= 0` nên tính cả điểm **trên cạnh / trùng đỉnh** là nằm trong đa giác (đúng với đề `P.08.13.06`). Nếu đề yêu cầu **nằm hoàn toàn bên trong (strictly inside)** thì đổi các kiểm tra biên sang `sc * sd > 0`.

---

## 7. ⚠️ Cảnh báo lỗi trong slide gốc

> [!WARNING]
> **Toàn bộ lỗi in ấn / logic phát hiện trong W13 (`week13-chap6-geometry.pdf`)**:
> - **W13 s11, s12, s22, s24**: Trong hàm `cross_product`, dòng comment ghi nhầm `//tich vo huong 2 vector (O,A).(O,B)` (copy-paste từ hàm `dot_product`; đến slide 30 mới sửa đúng thành *"tích có hướng"*).
> - **W13 s16** (Giao 2 đoạn thẳng): Thiếu trường hợp biên khi **4 điểm thẳng hàng** — 2 đoạn rời nhau vẫn làm cả hai tích bằng `0 ≤ 0`.
> - **W13 s17** (Giao 2 đường thẳng): Không kiểm tra mẫu số `L1.a*L2.b - L2.a*L1.b == 0` (sẽ chia cho 0 nếu 2 đường song song/trùng nhau).
> - **W13 s20** (Graham Scan): Câu cuối ghi *"theo thứ tự cùng chiều kim đồng hồ khi lấy từ stack S ra"* — chỉ đúng nếu **pop lần lượt LIFO**; còn thứ tự lưu `C[0], C[1], ..., C[m-1]` trong `vector` (như code s25 in ra) là **ngược chiều kim đồng hồ (CCW)**!
> - **W13 s32 (`P.08.13.06` — BUG NGHIÊM TRỌNG TRONG CODE!)**:
>   ```cpp
>   if (res == 1)
>       res = checkInSideConvexHull(C, p);
>   printf("%d\n", res);
>   ```
>   Biến `res` bị **ghi đè ngay trong vòng lặp truy vấn `K` điểm**! Chỉ cần **một** điểm truy vấn `T_1` nằm ngoài đa giác (`res = 0`), thì **mọi truy vấn sau `T_2, ..., T_K` đều in `0`**, kể cả khi chúng nằm chính giữa đa giác! (Với đúng bộ sample ở slide 26, code slide 32 sẽ in `0 0 0 0` thay vì `0 1 1 0`!) Cách sửa: tách biến `bool isConvex = (C.size() == n);` bất biến và dùng biến `ans` riêng cho từng truy vấn.

---

## 8. Tóm tắt nhanh trước khi thi (Cheat sheet)

| Chủ đề | Công thức chốt |
| --- | --- |
| **Cross / CCW** | `(B.x-A.x)*(C.y-A.y) - (B.y-A.y)*(C.x-A.x)` · `>0` trái (CCW), `=0` thẳng, `<0` phải (CW) |
| **Dot** | `(A.x-O.x)*(B.x-O.x) + (A.y-O.y)*(B.y-O.y)` · `>0` nhọn, `=0` vuông, `<0` tù |
| **Diện tích đa giác** | `abs(sum cross(P[0], P[i], P[i+1])) / 2.0` (an toàn cả đa giác lõm) |
| **Graham Scan** | Pivot `(y min, x min)` → sort CCW (cùng tia chọn gần trước) → `while (ccw <= 0) pop` · **$O(n \log n)$** |
| **Point in Convex** | Check 2 tia biên `P[0]P[1]`, `P[0]P[n-1]` → BS rẻ quạt `[l, r]` → check `sameSide(P[l], P[r], P[0], T)` · **$O(\log n)$** |
| **Bug check trước nộp** | Dùng `long long` · Thêm `onSegment` · Không ghi đè cờ `isConvex` trong vòng lặp query! |
