# Chương 2: Cấu trúc dữ liệu & Kỹ thuật nâng cao

- **Nguồn gốc**: `week2-chap2-advanced-data-structures.pdf` (15 slide) & `week3-chap2-advanced-data-structures.pdf` (21 slide)
- **Phạm vi**: Mảng cộng dồn 1D/2D, Kỹ thuật 2 con trỏ (ngược chiều & cùng chiều/sliding window), RMQ (Sparse Table), Cây phân đoạn (Segment Tree).

---

## 1. Tổng quan & Mục tiêu học

Rất nhiều bài toán thi thực hành yêu cầu trả lời hàng trăm nghìn truy vấn trên đoạn con `[i, j]` hoặc tìm cặp chỉ số thỏa điều kiện. Cách duyệt trực tiếp thường tốn $O(n^2)$ hoặc $O(Qn)$ và bị **TLE**. Chương này giới thiệu 4 công cụ kinh điển để hạ thời gian chạy xuống $O(1)$, $O(\log n)$ hoặc $O(n)$.

**Bảng chọn công cụ nhanh:**

| Loại bài toán | Dữ liệu có thay đổi (`update`)? | Kỹ thuật nên dùng | Thời gian |
| --- | --- | --- | --- |
| Tính tổng đoạn `[i, j]` (1D) hoặc HCN (2D) | Không (tĩnh) | **Mảng cộng dồn (Prefix Sum)** | Tiền xử lý $O(n)$ / $O(nm)$, truy vấn $O(1)$ |
| Tìm cặp / đoạn con thỏa tính đơn điệu | Không | **2 con trỏ (Two Pointers)** | $O(n)$ |
| Truy vấn `min`/`max` trên đoạn `[i, j]` | Không (tĩnh) | **RMQ — Sparse Table** | Tiền xử lý $O(N \log N)$, truy vấn $O(1)$ |
| Truy vấn `max`/`min`/`sum` trên đoạn `[i, j]` | **Có** cập nhật điểm | **Segment Tree** | Build $O(N)$, truy vấn & cập nhật $O(\log N)$ |

---

## 2. Lý thuyết cốt lõi & Giải thích trực quan

### 2.1 Mảng cộng dồn 1D & 2D (Prefix Sum) — W2 s5–s9

- **1D (P.02.02.01)**: Muốn tính tổng $a_i + a_{i+1} + \dots + a_j$, ta tính trước "tổng từ đầu đến vị trí $k$":
  $$S_0 = 0, \qquad S_k = S_{k-1} + a_k \quad (1 \le k \le n)$$
  Khi đó tổng đoạn `[i, j]` chính là phần "cắt bỏ" đoạn đầu `[1, i-1]` ra khỏi `[1, j]`:
  $$\text{sum}(i, j) = S_j - S_{i-1}$$
  *(Mẹo đánh chỉ số từ `1` và đặt `S[0] = 0` giúp công thức dùng chung cho cả trường hợp `i = 1` mà không cần `if`!)*

- **2D (P.02.02.02)**: Định nghĩa $S[i, j]$ là tổng hình chữ nhật từ góc `(1, 1)` đến góc `(i, j)`, với biên $S[0, j] = S[i, 0] = 0$.
  Dựa trên nguyên lý bù trừ (*Inclusion–Exclusion*):
  - **Xây dựng**: Cộng hình chữ nhật trên ($S[i-1, j]$) và bên trái ($S[i, j-1]$) → vùng góc trên trái $S[i-1, j-1]$ bị cộng **2 lần** nên trừ bớt 1 lần, cuối cùng cộng ô $a[i, j]$:
    $$S[i, j] = S[i-1, j] + S[i, j-1] - S[i-1, j-1] + a[i, j]$$
  - **Truy vấn hình chữ nhật $(a, b) \to (c, d)$**: Lấy hình chữ nhật lớn `(1,1)->(c,d)`, trừ phần bên trái `(1,1)->(c,b-1)` và phần bên trên `(1,1)->(a-1,d)`, cộng lại vùng giao bị trừ 2 lần `(1,1)->(a-1,b-1)`:
    $$\text{query}(a, b, c, d) = S[c, d] - S[c, b-1] - S[a-1, d] + S[a-1, b-1]$$

### 2.2 Kỹ thuật 2 con trỏ (Two Pointers) — W2 s10–s14

Thay vì dùng 2 vòng lặp lồng nhau thử mọi cặp `(i, j)` trong $O(n^2)$, ta tận dụng tính **đơn điệu** để mỗi con trỏ chỉ di chuyển **một chiều duy nhất** từ đầu đến cuối (hoặc từ hai đầu vào giữa), nhờ đó tổng số bước di chuyển chỉ là $O(n)$.

- **Dạng 1 — Ngược chiều (P.02.02.03)**: Cho dãy **đã sắp tăng dần** (các phần tử đôi một khác nhau) $a[1..n]$ và số $Q$. Đếm số cặp $(i, j)$ ($i < j$) sao cho $a[i] + a[j] = Q$.
  - Đặt `i = 1` (đầu nhỏ nhất), `j = n` (đầu lớn nhất).
  - Nếu `a[i] + a[j] < Q`: cần tăng tổng → chắc chắn `a[i]` ghép với bất kỳ phần tử nào $\le a[j]$ đều $< Q$, nên loại bỏ `a[i]` bằng cách tăng `i++`.
  - Nếu `a[i] + a[j] > Q`: cần giảm tổng → tương tự, loại bỏ `a[j]` bằng cách giảm `j--`.
  - Nếu `a[i] + a[j] == Q`: ghi nhận 1 cặp, vì phần tử đôi một khác nhau nên cả `i` và `j` đều không còn ghép được với ai khác → `i++`, `j--`.

- **Dạng 2 — Cùng chiều / Cửa sổ trượt (P.02.02.04)**: Cho dãy **không âm** $a[1..n]$ và số $Q$. Tìm độ dài dãy con liên tiếp dài nhất có tổng $\le Q$.
  - Duy trì cửa sổ `[L, R]` với tổng `S`.
  - Khi mở rộng `R` sang phải, `S` chỉ **tăng hoặc giữ nguyên** (do $a[i] \ge 0$).
  - Nếu `S > Q`, co đầu trái `L` sang phải (trừ dần `a[L]`) cho tới khi `S <= Q`.
  - Vì `L` không bao giờ quay lùi, mỗi phần tử chỉ được cộng vào `S` đúng 1 lần và trừ ra khỏi `S` tối đa 1 lần → tổng thời gian $O(n)$.

### 2.3 Range Minimum Query — RMQ (Sparse Table) — W3 s5–s10

- **Bài toán (P.02.03.01)**: Cho mảng tĩnh $a_0, \dots, a_{N-1}$ và $K$ truy vấn $\text{RMQ}(i, j)$ trả về **chỉ số** phần tử nhỏ nhất trong $a[i..j]$.
- **Ý tưởng cốt lõi**: Mọi đoạn có độ dài $L = j - i + 1$ bất kỳ đều có thể được **phủ kín** bởi **đúng 2 đoạn chồng lấn** có độ dài lũy thừa của 2 là $2^k$, với $k = \lfloor \log_2 L \rfloor$:
  - Đoạn 1 bắt đầu tại $i$: $[i, \; i + 2^k - 1]$.
  - Đoạn 2 kết thúc tại $j$: $[j - 2^k + 1, \; j]$.
- Vì phép `min` có tính **lũy đẳng** (*idempotent*: $\min(x, x) = x$), phần chồng lấn giữa 2 đoạn hoàn toàn không làm sai lệch kết quả!
- Định nghĩa bảng thưa $M[i, j]$ = **chỉ số** phần tử nhỏ nhất trong đoạn dài $2^i$ bắt đầu tại $j$ ($a[j .. j + 2^i - 1]$):
  - Cơ sở: $M[0, j] = j$ (đoạn độ dài $2^0 = 1$).
  - Truy hồi: Chia đôi đoạn dài $2^i$ thành 2 đoạn dài $2^{i-1}$ kề nhau:
    $$M[i, j] = \arg\min\big(a[M[i-1, j]], \; a[M[i-1, j + 2^{i-1}]]\big)$$
  - Truy vấn:
    $$\text{RMQ}(i, j) = \arg\min\big(a[M[k, i]], \; a[M[k, j - 2^k + 1]]\big), \qquad k = \lfloor \log_2(j - i + 1) \rfloor$$

### 2.4 Cây phân đoạn (Segment Tree) — W3 s11–s20

Khi mảng có thao tác thay đổi giá trị `update i v`, Sparse Table không dùng được (phải rebuild tốn $O(N \log N)$ mỗi lần update). **Segment Tree** giải quyết đẹp cả hai thao tác `update` và `get-max` (P.02.03.02) trong **$O(\log N)$**.

- **Cấu trúc cây nhị phân đầy đủ**:
  - Mỗi nút `id` quản lý một đoạn liên tiếp `[L, R]` và lưu `maxVal[id]` = $\max_{L \le k \le R} a_k$.
  - Nút gốc: `id = 1`, quản lý `[1, N]`.
  - Nếu nút `id` quản lý `[L, R]` (với $L < R$), đặt $m = \lfloor (L + R) / 2 \rfloor$:
    - Con trái: `2 * id`, quản lý `[L, m]`.
    - Con phải: `2 * id + 1`, quản lý `[m + 1, R]`.
- **Vì sao cấp phát mảng `4 * N` (Slide 17)?**: Đặt $k = \lceil \log_2 N \rceil$. Số nút tối đa của cây nhị phân đầy đủ cao $k$ là:
  $$1 + 2^1 + 2^2 + \dots + 2^k = 2^{k+1} - 1 < 2^{\log_2 N + 2} = 4N$$
  *(Lưu ý: với $N$ không phải lũy thừa của 2, chỉ số nút lá có thể vượt quá $2N$ nên tuyệt đối không cấp phát `2 * N`, phải dùng `4 * N`!)*
- **Vì sao `GetMax(i, j)` chỉ tốn $O(\log N)$ (Slide 18–19)?**:
  - Tại mỗi mức của cây, ta chỉ gọi đệ quy tiếp ở những đoạn **giao một phần** (*overlap*) với `[i, j]` (nếu rời nhau thì trả `-INF`; nếu nằm trọn trong `[i, j]` thì trả luôn `maxVal[id]` và dừng).
  - Trên cùng một mức, các đoạn được xếp nối tiếp nhau không giao nhau. Do đó có **tối đa 2 đoạn** giao một phần với `[i, j]` (đoạn chứa đầu trái `i` và đoạn chứa đầu phải `j`); các đoạn nằm ở giữa đều nằm gọn trong `[i, j]` nên không đệ quy tiếp.
  - Mỗi đoạn giao một phần sinh ra tối đa 2 nút con ở mức dưới → mỗi mức thăm **tối đa 4 nút** → tổng thời gian $4 \cdot O(\log N) = O(\log N)$.

![Minh họa cây phân đoạn Segment Tree](../../../antigravity-knowledge/web-data/diagrams/svg-ttud-segment-tree.svg)

---

## 3. Các bước thực hiện & Code C++ mẫu sạch

### 3.1 Mảng cộng dồn 1D & 2D (đã sửa lỗi `j = 1 to m` của W2 s7)

```cpp
// --- Prefix Sum 1D ---
vector<long long> buildPrefix1D(const vector<long long>& a, int n) {
    vector<long long> S(n + 1, 0);
    for (int k = 1; k <= n; k++) S[k] = S[k - 1] + a[k];
    return S;
}
long long query1D(const vector<long long>& S, int i, int j) {
    return S[j] - S[i - 1];
}

// --- Prefix Sum 2D (a đánh chỉ số 1..n, 1..m) ---
// S[i][j] = S[i-1][j] + S[i][j-1] - S[i-1][j-1] + a[i][j]
// Chú ý: vòng trong chạy đến m (số cột), không phải n!
void buildPrefix2D(const vector<vector<long long>>& a,
                   vector<vector<long long>>& S, int n, int m) {
    S.assign(n + 1, vector<long long>(m + 1, 0));
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            S[i][j] = S[i - 1][j] + S[i][j - 1] - S[i - 1][j - 1] + a[i][j];
        }
    }
}
long long query2D(const vector<vector<long long>>& S, int a, int b, int c, int d) {
    return S[c][d] - S[c][b - 1] - S[a - 1][d] + S[a - 1][b - 1];
}
```

### 3.2 Hai con trỏ ngược chiều & cùng chiều

```cpp
// Dạng 1: Đếm cặp (i < j) có a[i] + a[j] == Q (a đã sắp tăng, đôi một khác nhau)
long long countPairs(const vector<int>& a, int n, int Q) {
    long long res = 0;
    int i = 1, j = n;
    while (i < j) {
        if (a[i] + a[j] == Q) {
            res++; i++; j--;
        } else if (a[i] + a[j] < Q) {
            i++;
        } else {
            j--;
        }
    }
    return res;
}

// Dạng 2: Độ dài dãy con liên tiếp dài nhất có tổng <= Q (yêu cầu a[i] >= 0)
int longestSubarrayLeQ(const vector<long long>& a, int n, long long Q) {
    int res = 0, L = 1;
    long long S = 0;
    for (int R = 1; R <= n; R++) {
        S += a[R];
        while (L <= R && S > Q) {
            S -= a[L];
            L++;
        }
        res = max(res, R - L + 1);
    }
    return res;
}
```

### 3.3 RMQ — Sparse Table (đã sửa lỗi `j = 1` của W3 s9)

```cpp
const int MAXN = 1000005;
const int LOGN = 20;
int a[MAXN];
int M[LOGN][MAXN]; // M[j][i] = chỉ số phần tử nhỏ nhất trong a[i .. i + 2^j - 1]

void preprocessing(int N) {
    for (int i = 0; i < N; i++) M[0][i] = i;
    // Bắt đầu từ j = 1 (slide gốc viết nhầm j = 0 gây truy cập M[-1][i])
    for (int j = 1; (1 << j) <= N; j++) {
        for (int i = 0; i + (1 << j) - 1 < N; i++) {
            int leftIdx = M[j - 1][i];
            int rightIdx = M[j - 1][i + (1 << (j - 1))];
            M[j][i] = (a[leftIdx] <= a[rightIdx]) ? leftIdx : rightIdx; // <= để giữ chỉ số NHỎ nhất khi bằng nhau
        }
    }
}

int RMQ(int i, int j) {
    int k = __lg(j - i + 1); // floor(log2(j - i + 1))
    int leftIdx = M[k][i];
    int rightIdx = M[k][j - (1 << k) + 1];
    return (a[leftIdx] <= a[rightIdx]) ? leftIdx : rightIdx;
}
```

### 3.4 Segment Tree (bổ sung hàm `build` đầy đủ)

```cpp
const int MAXN = 100005;
const long long NEG_INF = -4e18;
int N;
long long a[MAXN], maxVal[4 * MAXN];

void build(int id, int L, int R) {
    if (L == R) {
        maxVal[id] = a[L];
        return;
    }
    int m = (L + R) / 2;
    build(2 * id, L, m);
    build(2 * id + 1, m + 1, R);
    maxVal[id] = max(maxVal[2 * id], maxVal[2 * id + 1]);
}

long long getMax(int id, int L, int R, int i, int j) {
    if (i > R || j < L) return NEG_INF;           // Rời nhau
    if (i <= L && R <= j) return maxVal[id];      // Nằm trọn trong [i, j]
    int m = (L + R) / 2;
    return max(getMax(2 * id, L, m, i, j),
               getMax(2 * id + 1, m + 1, R, i, j));
}

void update(int id, int L, int R, int index, long long value) {
    if (index < L || index > R) return;           // Không chứa index
    if (L == R) {
        maxVal[id] = value;
        return;
    }
    int m = (L + R) / 2;
    update(2 * id, L, m, index, value);
    update(2 * id + 1, m + 1, R, index, value);
    maxVal[id] = max(maxVal[2 * id], maxVal[2 * id + 1]);
}
```

---

## 4. Ví dụ minh họa chạy tay từng bước

### Ví dụ 1: Hai con trỏ cùng chiều (Sliding Window)

Cho $a = [2, 1, 5, 1, 3, 2]$ ($n = 6$), $Q = 7$. Tìm độ dài đoạn con liên tiếp dài nhất có tổng $\le 7$.

| Bước `R` | `a[R]` | Tổng `S` sau cộng | Thao tác co `L` (`while S > 7`) | Cửa sổ `[L, R]` | Độ dài `R-L+1` | `res` |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| 1 | 2 | 2 | Không | `[1, 1]` = `{2}` | 1 | 1 |
| 2 | 1 | 3 | Không | `[1, 2]` = `{2, 1}` | 2 | 2 |
| 3 | 5 | 8 | Trừ `a[1]=2` → `S=6`, `L=2` | `[2, 3]` = `{1, 5}` | 2 | 2 |
| 4 | 1 | 7 | Không | `[2, 4]` = `{1, 5, 1}` | **3** | **3** |
| 5 | 3 | 10 | Trừ `a[2]=1` (`S=9`), trừ `a[3]=5` (`S=4`), `L=4` | `[4, 5]` = `{1, 3}` | 2 | 3 |
| 6 | 2 | 6 | Không | `[4, 6]` = `{1, 3, 2}` | **3** | **3** |

Kết quả: độ dài lớn nhất là **3** (đạt tại `[1, 5, 1]` và `[1, 3, 2]`).

### Ví dụ 2: Sparse Table — Truy vấn `RMQ(4, 14)` (W3 s7, s10)

Cho mảng $N = 16$:
- Chỉ số `i`: `0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15`
- Giá trị `a`: `2  4  6  1  6  8  7  3  3  5  8  9  1  2  6  4`

Một phần bảng `M[j][i]` (lưu **chỉ số** của min trong đoạn dài $2^j$ bắt đầu từ `i`; dùng `<=` nên khi bằng nhau lấy chỉ số nhỏ hơn, vì vậy vài ô khác bảng ở slide 7):

| `j` (độ dài $2^j$) | `i=0` | `i=4` | `i=7` | `i=8` | `i=12` |
| --- | ---: | ---: | ---: | ---: | ---: |
| `j=0` (dài 1) | 0 | 4 | 7 | 8 | 12 |
| `j=1` (dài 2) | 0 | 4 | 7 | 8 | 12 |
| `j=2` (dài 4) | 3 | 7 | 7 | 8 | 12 |
| `j=3` (dài 8) | 3 | **7** | **12** | 12 | — |

Truy vấn `RMQ(4, 14)`:
1. Độ dài đoạn: $14 - 4 + 1 = 11$.
2. $k = \lfloor \log_2 11 \rfloor = 3 \implies 2^k = 8$.
3. Đoạn 1: `[4, 11]` → `M[3][4] = 7`, giá trị `a[7] = 3`.
4. Đoạn 2: `[14 - 8 + 1, 14] = [7, 14]` → `M[3][7] = 12`, giá trị `a[12] = 1`.
5. So sánh: `a[7] = 3 > a[12] = 1` → trả về chỉ số **12**.

### Ví dụ 3: Segment Tree — Truy vấn `getMax(2, 6)` (W3 s14)

Cho $a = [5, 3, 7, 6, 9, 2, 8, 4]$ ($N = 8$). Cây gồm các nút:
- `1, [1,8]: 9` → `2, [1,4]: 7` và `3, [5,8]: 9`
- `4, [1,2]: 5`; `5, [3,4]: 7`; `6, [5,6]: 9`; `7, [7,8]: 8`
- Các lá `8..15` lưu lần lượt `5, 3, 7, 6, 9, 2, 8, 4`.

Gọi `getMax(1, 1, 8, 2, 6)`:
1. Nút `1 [1,8]` overlap `[2,6]` → gọi nút `2 [1,4]` và `3 [5,8]`.
2. Nút `2 [1,4]` overlap `[2,6]` → gọi `4 [1,2]` và `5 [3,4]`:
   - Nút `4 [1,2]` overlap `[2,6]` → gọi lá `8 [1,1]` (**rời nhau → `-INF`**) và lá `9 [2,2]` (**nằm trong → `3`**) → trả `3`.
   - Nút `5 [3,4]` **nằm trọn trong `[2,6]` → trả ngay `7`** (dừng, không xuống lá!).
   - Nút `2` trả `max(3, 7) = 7`.
3. Nút `3 [5,8]` overlap `[2,6]` → gọi `6 [5,6]` và `7 [7,8]`:
   - Nút `6 [5,6]` **nằm trọn trong `[2,6]` → trả ngay `9`**.
   - Nút `7 [7,8]` **rời nhau → trả `-INF`**.
   - Nút `3` trả `max(9, -INF) = 9`.
4. Gốc trả `max(7, 9) = 9`.

---

## 5. Độ phức tạp thời gian & bộ nhớ

| Kỹ thuật | Tiền xử lý / Build | Mỗi truy vấn | Cập nhật 1 điểm | Bộ nhớ |
| --- | --- | --- | --- | --- |
| Prefix Sum 1D | $O(n)$ | $O(1)$ | $O(n)$ (phải tính lại) | $O(n)$ |
| Prefix Sum 2D | $O(nm)$ | $O(1)$ | $O(nm)$ | $O(nm)$ |
| 2 con trỏ ngược chiều | $O(n \log n)$ nếu chưa sort | $O(n)$ (tổng) | — | $O(1)$ |
| 2 con trỏ cùng chiều | — | $O(n)$ (tổng) | — | $O(1)$ |
| RMQ (Sparse Table) | $O(N \log N)$ | $O(1)$ | Không hỗ trợ | $O(N \log N)$ |
| Segment Tree | $O(N)$ | $O(\log N)$ | $O(\log N)$ | $O(4N)$ |

---

## 6. Trường hợp đặc biệt & Lỗi thường gặp khi thi/code

1. **Tràn số `int` trong Prefix Sum**: Tổng của $10^5$ số cỡ $10^9$ lên tới $10^{14}$ → luôn dùng `long long` cho mảng `S`.
2. **Đánh chỉ số `0` thay vì `1` trong Prefix Sum**: Gây lỗi truy cập `S[-1]` hoặc `S[a-1][b-1]` khi `a = 0` hoặc `b = 0`.
3. **2 con trỏ cùng chiều trên mảng có số âm**: **SAI hoàn toàn!** Vì khi dịch `L`, tổng `S` có thể *tăng* lên thay vì giảm. Với mảng có số âm, phải đổi sang Prefix Sum + `map`/Fenwick/Segment Tree hoặc Kadane DP.
4. **2 con trỏ ngược chiều khi mảng có phần tử trùng nhau**: Không thể chỉ làm `res++; i++; j--;`. Phải đếm số lượng phần tử bằng `a[i]` (`cntL`) và bằng `a[j]` (`cntR`), rồi cộng `cntL * cntR` (riêng khi `a[i] == a[j]` thì cộng `cnt * (cnt - 1) / 2`).
5. **Sliding Window khi có phần tử `a[R] > Q`**: Vòng `while` sẽ đẩy `L` vượt lên `R + 1`, làm `R - L + 1 = 0` (độ dài rỗng). Đây là kết quả an toàn, nhớ kiểm tra `L <= R` trong `while` nếu $Q < 0$.
6. **Sparse Table trả về *chỉ số* hay *giá trị*?** Đề P.02.03.01 yêu cầu **chỉ số**; nhiều bài khác yêu cầu **giá trị** `a[RMQ(i, j)]`. Đọc kỹ đề và chú ý dấu `<=` khi có nhiều phần tử min bằng nhau (để ưu tiên chỉ số nhỏ hơn).
7. **Segment Tree cấp phát thiếu bộ nhớ**: Khai báo `maxVal[2 * N]` sẽ gây tràn mảng (WA/RE) với $N$ không là lũy thừa của 2. Luôn khai báo `4 * N`.
8. **Segment Tree khởi tạo trả về `0` thay vì `-INF`**: Sẽ sai khi đoạn truy vấn toàn số âm (ví dụ `max(-5, -2)` trả `0`).
9. **Quên gọi `build(1, 1, N)`** trước khi truy vấn Segment Tree (hoặc quên khởi tạo `maxVal` thành `-INF` nếu bài toán bắt đầu từ mảng rỗng).

---

## 7. ⚠️ Cảnh báo lỗi trong slide gốc

- **W2 s7 (Prefix Sum 2D)**: Vòng lặp trong ghi `for j = 1 to n do` — **đúng phải là `for j = 1 to m do`** (duyệt theo số cột `m`, không phải số dòng `n`).
- **W3 s9 (RMQ Sparse Table)**: Vòng lặp ngoài ghi `for (j = 0; 2^j ≤ N; j++)` — **đúng phải bắt đầu từ `j = 1`** vì trường hợp cơ sở `j = 0` đã tính ở dòng trên, nếu chạy `j = 0` sẽ truy cập `M[-1, i]`.
- **W3 s7 so với s8–s10 (RMQ)**: Mã ở s8–s9 so sánh bằng `<`, nên khi hai giá trị bằng nhau sẽ lấy chỉ số bên **phải**; bảng ở s7 theo đúng mã này (`M[1,7] = 8`, `M[3,4] = 8`). Nhưng hình ở s10 lại ghi `M[3,4] = 7`. Kết quả `RMQ(4,14) = 12` không đổi, nhưng nếu đề yêu cầu *chỉ số nhỏ nhất* thì phải dùng `<=` ở **cả** bước dựng bảng lẫn bước truy vấn (như mã ở mục 3.3).
- **W3 s8 & s10 (RMQ)**: Lỗi đánh máy dấu ngoặc vuông trong công thức: s8 ghi `a[M[i-1, j+2^{i-1}]` (thiếu `]`), s10 ghi `M[k, j-2^k+1]]` (thừa `]`).

---

## 8. Tóm tắt nhanh trước khi thi (Cheat sheet)

- **Prefix Sum 1D**: `sum(i, j) = S[j] - S[i-1]`, đặt `S[0] = 0`, kiểu `long long`.
- **Prefix Sum 2D**: `S[i][j] = S[i-1][j] + S[i][j-1] - S[i-1][j-1] + a[i][j]`; truy vấn `(a,b)->(c,d)`: `S[c][d] - S[c][b-1] - S[a-1][d] + S[a-1][b-1]`.
- **2 con trỏ ngược chiều**: Mảng **đã sort**, `i = 1, j = n`; tổng `< Q` tăng `i`, tổng `> Q` giảm `j`.
- **2 con trỏ cùng chiều**: Mảng **không âm**, mở rộng `R`, `while (L <= R && S > Q) S -= a[L++];`.
- **Sparse Table RMQ**: Chỉ dùng cho mảng **tĩnh**! Cơ sở `M[0][i] = i`; vòng xây dựng chạy **`j = 1`**; truy vấn `k = floor(log2(j-i+1))`, so sánh `M[k][i]` và `M[k][j - 2^k + 1]`.
- **Segment Tree**: Mảng kích thước **`4 * N`**. `getMax` trả **`-INF`** khi rời nhau, trả `maxVal[id]` khi nằm gọn `[i, j]`. Độ phức tạp `getMax` & `update` đều **$O(\log N)$**.

---

## Ghi chú hiệu đính

Bản gốc do Antigravity soạn từ slide; Claude đối chiếu lại với slide, biên dịch và chạy thử mã C++.

- Sửa mã dựng Sparse Table: `<` thành `<=`. Mã cũ trả sai chỉ số khi có phần tử bằng nhau và mâu thuẫn với bảng minh hoạ của chính bài.
- Bổ sung lỗi slide: bảng W3 s7 và hình W3 s10 không khớp nhau ở `M[3,4]`.
