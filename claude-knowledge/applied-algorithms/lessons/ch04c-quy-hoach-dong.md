# Chương 4c: Quy hoạch động (DP) & DP Bitmask

- **Nguồn gốc**: `week8-9-chap4-dynamic-programming.pdf` (64 slide)
- **Phạm vi**: Bản chất DP (Top-Down & Bottom-Up), Truy vết, Fibonacci, Max Subarray (Kadane DP), Đổi tiền (MinCoin), Dãy con tăng dài nhất (LIS), Dãy con chung dài nhất (LCS), DP Bitmask cho bài Người du lịch (TSP).

---

## 1. Tổng quan & Mục tiêu học

**Quy hoạch động** (*Dynamic Programming — DP*) là chương **trọng tâm bậc nhất** trong môn Thuật toán ứng dụng (dài tới 64 slide!). Khác với Chia để trị (bài toán con *độc lập*), DP giải các bài toán có **bài toán con gối nhau** (*overlapping subproblems*): mỗi trạng thái chỉ được tính **tối đa 1 lần** và lưu vào bảng nhớ (`mem`).

**Sau chương này, bạn cần làm được:**
1. Phân biệt rõ DP **Top-Down** (đệ quy có nhớ — dễ nghĩ, sát công thức) và **Bottom-Up** (duyệt vòng lặp — tránh tràn stack, dễ tối ưu bộ nhớ).
2. Tự thiết lập được **định nghĩa trạng thái**, **cơ sở**, **công thức truy hồi** và **hàm truy vết** cho cả 6 bài toán kinh điển: Fibonacci, Kadane, Coin Change, LIS, LCS, và TSP Bitmask.
3. Tránh sạch các bug kinh điển trong cài đặt DP (điều kiện `!= -1`, quên gán `mem[1]`, `stack<char>`, giới hạn mảng 2D, vòng lặp bitmask `j < n`).

---

## 2. Lý thuyết cốt lõi & Giải thích trực quan

### 2.1 Bốn bước giải mọi bài Quy hoạch động (s7–s10)

1. **Định nghĩa trạng thái** (*State*): Chọn hàm mục tiêu sao cho bài toán lớn kết nối được tự nhiên với bài toán con (đây là bước khó nhất!). *Ví dụ kinh điển: ở Max Subarray và LIS, thêm ràng buộc **"kết thúc tại `A[i]`"** giúp nối dễ dàng với phần tử tiếp theo.*
2. **Trường hợp cơ sở** (*Base case*): Giá trị trực tiếp của các bài toán con nhỏ nhất.
3. **Công thức truy hồi** (*Transition*): Biểu diễn trạng thái hiện tại qua các trạng thái nhỏ hơn.
4. **Truy vết** (*Traceback* — nếu đề yêu cầu in nghiệm): Dùng mảng `mem` đã tính để lần ngược lại quyết định nào đã tạo ra giá trị tối ưu.

### 2.2 Fibonacci (s12–s18)

- $F(1) = F(2) = 1$, $F(n) = F(n - 1) + F(n - 2)$.
- Không nhớ: cây đệ quy phình hàm mũ gần $O(2^n)$ vì $F(3), F(4), \dots$ bị tính lặp đi lặp lại.
- Có nhớ `mem[n]`: có đúng $n$ trạng thái, mỗi trạng thái tốn $O(1)$ → **$O(n)$**.

### 2.3 Đoạn con có tổng lớn nhất — Kadane DP (s19–s27)

- **Vì sao công thức "tự nhiên" bị SAI (s20)?** Nếu gọi `MaxSum(i)` là tổng lớn nhất *trong* `[1..i]`, ta không biết đoạn đó có kết thúc ở `i` hay không nên không nối được với `A[i+1]`.
- **Công thức ĐÚNG (s21)**: Gọi `MaxSum(i)` = tổng lớn nhất của đoạn con liên tiếp **bắt buộc kết thúc tại `A[i]`**:
  $$\text{MaxSum}(1) = A[1], \qquad \text{MaxSum}(i) = \max\big(A[i], \; A[i] + \text{MaxSum}(i - 1)\big)$$
  - *Trực giác*: Tại `A[i]`, chỉ có 2 lựa chọn: bắt đầu đoạn mới ngay tại `A[i]`, hoặc nối tiếp vào đoạn tốt nhất kết thúc tại `A[i-1]`.
  - Đáp án toàn bài: $\max_{1 \le i \le n} \text{MaxSum}(i)$.

### 2.4 Đổi tiền — Coin Change (s29–s34)

![Công thức DP đổi tiền](../../../antigravity-knowledge/thuat-toan-ung-dung/assets/img-ttud-w08-09-dp-s30.png)

- **Bài toán**: Có $n$ loại mệnh giá $D_1, \dots, D_n$ (mỗi loại dùng **không giới hạn** số lượng). Tìm số đồng tiền ít nhất để đổi đúng số tiền $x$.
- **Trạng thái**: $\text{MinCoin}(i, x)$ = số đồng ít nhất đổi lượng $x$ khi chỉ được dùng các mệnh giá $\{D_1, \dots, D_i\}$.
- **Cơ sở**:
  $$\text{MinCoin}(i, 0) = 0; \qquad \text{MinCoin}(i, x) = +\infty \text{ nếu } x < 0 \text{ hoặc } (i = 0, x > 0)$$
- **Truy hồi**: Với đồng $D_i$, chọn **dùng ít nhất 1 đồng $D_i$** (vẫn giữ nguyên chỉ số $i$ vì được dùng lại!) hoặc **bỏ qua $D_i$** (chuyển xuống $i - 1$):
  $$\text{MinCoin}(i, x) = \min\Big(1 + \text{MinCoin}(i, x - D_i), \; \text{MinCoin}(i - 1, x)\Big)$$

### 2.5 Dãy con tăng dài nhất — LIS (s35–s44)

![Công thức DP LIS](../../../antigravity-knowledge/thuat-toan-ung-dung/assets/img-ttud-w08-09-dp-s38.png)

- **Bài toán**: Tìm độ dài dãy con (không cần liên tiếp) tăng chặt dài nhất của $A[1..n]$.
- **Trạng thái**: $\text{LIS}(i)$ = độ dài dãy con tăng chặt dài nhất **kết thúc tại $A[i]$**.
- **Truy hồi**: Đứng trước $A[i]$ có thể là bất kỳ $A[j]$ nào ($j < i$) thỏa $A[j] < A[i]$ (hoặc không có ai thì độ dài là `1`):
  $$\text{LIS}(i) = \max\Big(1, \; \max_{1 \le j < i,\; A[j] < A[i]} \{1 + \text{LIS}(j)\}\Big)$$
- Đáp án: $\max_{1 \le i \le n} \text{LIS}(i)$.
- **Hướng cải tiến lên $O(n \log n)$ (s41)**: Dùng Segment Tree / Fenwick Tree tìm $\max$ trên đoạn giá trị `< A[i]`, hoặc đặt lại trạng thái `tails[len]` = phần tử cuối nhỏ nhất của dãy con tăng độ dài `len` kết hợp chặt nhị phân `lower_bound`.

### 2.6 Dãy con chung dài nhất — LCS (s45–s52)

![Công thức DP LCS](../../../antigravity-knowledge/thuat-toan-ung-dung/assets/img-ttud-w08-09-dp-s46.png)

- **Bài toán**: Cho hai xâu $X[1..n]$ và $Y[1..m]$, tìm độ dài dãy con chung dài nhất.
- **Trạng thái**: $\text{LCS}(i, j)$ = độ dài LCS của tiền tố $X[1..i]$ và $Y[1..j]$.
- **Cơ sở**: $\text{LCS}(0, j) = \text{LCS}(i, 0) = 0$.
- **Truy hồi**:
  $$\text{LCS}(i, j) = \max \begin{cases} \text{LCS}(i - 1, j) \\ \text{LCS}(i, j - 1) \\ 1 + \text{LCS}(i - 1, j - 1) & \text{nếu } X[i] = Y[j] \end{cases}$$

### 2.7 Quy hoạch động Bitmask — TSP (s53–s63)

![Công thức DP Bitmask TSP](../../../antigravity-knowledge/thuat-toan-ung-dung/assets/img-ttud-w08-09-dp-s57.png)

- **Biểu diễn tập con bằng bitmask**: Tập $S \subseteq \{0, 1, \dots, n - 1\}$ được mã hóa thành số nguyên `0 <= S < (1 << n)`:
  - Bit thứ $j$ bằng `1` $\iff j \in S$.
  - Kiểm tra $j \in S$: `S & (1 << j)`.
  - Thêm $j$ vào $S$: `S | (1 << j)`.
  - Tập đủ cả $n$ đỉnh: `(1 << n) - 1`.
- **Trạng thái**: $\text{TSP}(i, S)$ = chi phí nhỏ nhất để đi từ đỉnh hiện tại $i$, thăm **tất cả các đỉnh chưa có trong $S$** (mỗi đỉnh 1 lần) rồi quay về đỉnh `0`.
- **Cơ sở**: $\text{TSP}(i, 2^n - 1) = C_{i, 0}$ (đã đi đủ $n$ đỉnh, chỉ việc quay về `0`).
- **Truy hồi**: Thử đi tiếp tới mọi đỉnh $j \notin S$:
  $$\text{TSP}(i, S) = \min_{j \notin S} \big\{ C_{i, j} + \text{TSP}(j, \; S \cup \{j\}) \big\}$$
- **Điểm gọi ban đầu**: `TSP(0, 1)` (bắt đầu tại đỉnh `0`, $S = \{0\} = 2^0 = 1$).
- **Hiệu quả**: Vét cạn $O(n!)$ chỉ chạy nổi $n \le 11$, còn DP Bitmask $O(n^2 \cdot 2^n)$ chạy tốt tới **$n \le 20$**!

---

## 3. Các bước thực hiện & Code C++ mẫu sạch

*(Toàn bộ mã dưới đây đã sửa sạch mọi lỗi trong slide gốc.)*

### 3.1 Fibonacci & Max Subarray (Kadane DP)

```cpp
// --- Fibonacci có nhớ (sửa != -1 của s17) ---
long long fibMem[100]; // Khởi tạo = -1 bằng memset
long long Fib(int n) {
    if (n <= 2) return 1;
    if (fibMem[n] != -1) return fibMem[n];
    return fibMem[n] = Fib(n - 1) + Fib(n - 2);
}

// --- Max Subarray DP (sửa gán mem[1] và ans = mem[1] của s23-s27) ---
const int MAXN = 1000005;
int a[MAXN], mem[MAXN];
bool mark[MAXN];

int MaxSum(int i) {
    if (i == 1) {
        mark[1] = true;
        return mem[1] = a[1]; // QUAN TRỌNG: slide gốc quên gán mem[1]!
    }
    if (mark[i]) return mem[i];
    mark[i] = true;
    return mem[i] = max(a[i], a[i] + MaxSum(i - 1));
}

void solveMaxSubarray(int n) {
    memset(mark, 0, sizeof(bool) * (n + 1));
    MaxSum(n);
    int ans = mem[1], pos = 1; // Khởi tạo từ mem[1] để đúng cả khi mảng toàn âm!
    for (int i = 2; i <= n; i++) {
        if (mem[i] > ans) {
            ans = mem[i];
            pos = i;
        }
    }
    int left = pos, sum = a[left];
    while (sum != ans && left > 1) { left--; sum += a[left]; }
    cout << "Max = " << ans << ", doan [" << left << ", " << pos << "]\n";
}
```

### 3.2 Đổi tiền (MinCoin) — đã sửa `!= -1` của s32

```cpp
const int INF = 1e9;
int D[25], dpCoin[25][100005]; // Khởi tạo -1

int MinCoin(int i, int x) {
    if (x == 0) return 0;               // xét trước: đổi 0 đồng luôn cần 0 tờ, kể cả khi i = 0
    if (x < 0 || i == 0) return INF;
    if (dpCoin[i][x] != -1) return dpCoin[i][x]; // Sửa == -1 thành != -1
    int take = 1 + MinCoin(i, x - D[i]);
    int skip = MinCoin(i - 1, x);
    return dpCoin[i][x] = min(take, skip);
}

void traceCoin(int i, int x) {
    if (x <= 0 || i == 0) return;
    if (x >= D[i] && dpCoin[i][x] == 1 + MinCoin(i, x - D[i])) {
        cout << D[i] << ' ';
        traceCoin(i, x - D[i]);
    } else {
        traceCoin(i - 1, x);
    }
}
```

### 3.3 LIS — đã sửa `!= -1` (s39) và `IterTrace` (s44)

```cpp
int arr[10005], dpLIS[10005]; // Khởi tạo -1

int LIS(int i) {
    if (dpLIS[i] != -1) return dpLIS[i];
    int res = 1;
    for (int j = 1; j < i; j++) {
        if (arr[j] < arr[i])
            res = max(res, 1 + LIS(j));
    }
    return dpLIS[i] = res;
}

void iterTraceLIS(int n) {
    int ans = 0, pos = 1;
    for (int i = 1; i <= n; i++) {
        if (LIS(i) > ans) { ans = dpLIS[i]; pos = i; }
    }
    stack<int> stk;
    int i = pos;
    for (int k = 0; k < ans; k++) {
        stk.push(arr[i]);
        for (int j = i - 1; j >= 1; j--) {
            if (arr[j] < arr[i] && dpLIS[i] == 1 + dpLIS[j]) {
                i = j;
                break;
            }
        }
    }
    // ĐƯA vòng while RA NGOÀI vòng for (slide 44 đặt nhầm bên trong!)
    while (!stk.empty()) {
        cout << stk.top() << ' ';
        stk.pop();
    }
}
```

```cpp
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

### 3.4 LCS — đã sửa `N = 1005` và `stack<char>` (s47, s52)

```cpp
const int MAXL = 1005; // Không dùng 1e4+5 (sẽ tốn ~400 MB -> MLE!)
string X, Y;
int dpLCS[MAXL][MAXL]; // Khởi tạo -1

int LCS(int i, int j) {
    if (i == 0 || j == 0) return 0;
    if (dpLCS[i][j] != -1) return dpLCS[i][j];
    int res = max(LCS(i - 1, j), LCS(i, j - 1));
    if (X[i - 1] == Y[j - 1])
        res = max(res, 1 + LCS(i - 1, j - 1));
    return dpLCS[i][j] = res;
}

void iterTraceLCS() {
    int i = X.size(), j = Y.size();
    stack<char> stk; // Phải là stack<char>, slide 52 dùng stack<int> sẽ in mã ASCII!
    while (i > 0 && j > 0) {
        if (X[i - 1] == Y[j - 1] && LCS(i, j) == 1 + LCS(i - 1, j - 1)) {
            stk.push(X[i - 1]);
            i--; j--;
        } else if (LCS(i - 1, j) >= LCS(i, j - 1)) {
            i--;
        } else {
            j--;
        }
    }
    while (!stk.empty()) {
        cout << stk.top();
        stk.pop();
    }
}
```

### 3.5 DP Bitmask TSP — đã sửa `j < n`, `return;` và tên hàm `Trace` (s58, s61)

```cpp
const int MAXN = 20;
const int INF = 1e9;
int n, C[MAXN][MAXN], dpTSP[MAXN][1 << MAXN]; // Khởi tạo -1

int TSP(int i, int S) {
    if (S == (1 << n) - 1)
        return dpTSP[i][S] = C[i][0];
    if (dpTSP[i][S] != -1) return dpTSP[i][S];
    int res = INF;
    for (int j = 1; j < n; j++) { // Sửa j <= n thành j < n!
        if (S & (1 << j)) continue;
        res = min(res, C[i][j] + TSP(j, S | (1 << j)));
    }
    return dpTSP[i][S] = res;
}

void Trace(int i, int S) {
    cout << i << " -> ";
    if (S == (1 << n) - 1) {
        cout << 0 << '\n';
        return; // Slide 61 thiếu return; ở đây!
    }
    for (int j = 1; j < n; j++) { // Sửa j <= n thành j < n!
        if (S & (1 << j)) continue;
        if (dpTSP[i][S] == C[i][j] + dpTSP[j][S | (1 << j)]) {
            Trace(j, S | (1 << j)); // Slide 61 viết nhầm chữ thường trace(...)
            break;
        }
    }
}
// Gọi: cout << TSP(0, 1) << '\n'; Trace(0, 1);
```

---

## 4. Ví dụ minh họa chạy tay từng bước

### Ví dụ 1: Bảng DP LIS trên `A = [2, 0, 6, 1, 2, 9]` (s35–s36)

| `i` | `1` | `2` | `3` | `4` | `5` | `6` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `A[i]` | `2` | `0` | `6` | `1` | `2` | `9` |
| Các `j < i` có `A[j] < A[i]` | — | — | `1, 2` | `2` | `2, 4` | `1, 2, 3, 4, 5` |
| `LIS(i)` | **1** | **1** | **2** | **2** | **3** | **4** |

- `ans = max(LIS) = 4`, đạt tại `pos = 6` (`A[6] = 9`).
- Truy vết ngược: `i = 6 (9)` → `j = 5 (2)` vì `LIS(6) = 1 + LIS(5)` → `j = 4 (1)` → `j = 2 (0)` → dãy con tăng dài nhất: **`[0, 1, 2, 9]`** (độ dài **4**).

### Ví dụ 2: Bảng DP LCS với `X = "abcb"` ($n=4$) và `Y = "bdcab"` ($m=5$) (s45)

| `i \ j` | `0` | `1 (b)` | `2 (d)` | `3 (c)` | `4 (a)` | `5 (b)` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `0` | 0 | 0 | 0 | 0 | 0 | 0 |
| `1 (a)` | 0 | 0 | 0 | 0 | **1** | 1 |
| `2 (b)` | 0 | **1** | 1 | 1 | 1 | **2** |
| `3 (c)` | 0 | 1 | 1 | **2** | 2 | 2 |
| `4 (b)` | 0 | 1 | 1 | 2 | 2 | **3** |

Truy vết từ `(4, 5)`:
- `X[4]='b' == Y[5]='b'` → lấy **`'b'`**, về `(3, 4)`.
- `dp[3][4] == dp[3][3] = 2` → sang trái `(3, 3)`.
- `X[3]='c' == Y[3]='c'` → lấy **`'c'`**, về `(2, 2)`.
- `dp[2][2] == dp[2][1] = 1` → sang trái `(2, 1)`.
- `X[2]='b' == Y[1]='b'` → lấy **`'b'`**, về `(1, 0)` dừng.
- Đảo ngược lại: **`"bcb"`** (độ dài **3**).

---

## 5. Độ phức tạp thời gian & bộ nhớ

| Bài toán DP | Số trạng thái | Chi phí / trạng thái | Tổng thời gian | Bộ nhớ | Thời gian truy vết |
| --- | --- | --- | --- | --- | --- |
| Fibonacci (memo) | $O(n)$ | $O(1)$ | $O(n)$ | $O(n)$ | — |
| Max Subarray (Kadane) | $O(n)$ | $O(1)$ | $O(n)$ | $O(n)$ (hoặc $O(1)$ không truy vết) | $O(n)$ |
| Coin Change (`MinCoin`) | $O(n \cdot x)$ | $O(1)$ | $O(n \cdot x)$ | $O(n \cdot x)$ | $O(\max(n, x))$ |
| LIS cơ bản | $O(n)$ | $O(n)$ | $O(n^2)$ | $O(n)$ | $O(n)$ (duyệt ngược) |
| LIS cải tiến (SegTree / BS) | — | — | $O(n \log n)$ | $O(n)$ | $O(n)$ |
| LCS | $O(n \cdot m)$ | $O(1)$ | $O(n \cdot m)$ | $O(n \cdot m)$ | $O(n + m)$ |
| DP Bitmask TSP | $O(n \cdot 2^n)$ | $O(n)$ | $O(n^2 \cdot 2^n)$ | $O(n \cdot 2^n)$ | $O(n^2)$ |

---

## 6. Trường hợp đặc biệt & Lỗi thường gặp khi thi/code

1. **Dùng `memset(mem, -1, sizeof(mem))` khi giá trị DP hợp lệ có thể âm** (như `MaxSum`!): Bắt buộc dùng mảng `bool mark[]` riêng thay vì kiểm tra `mem[i] != -1`.
2. **Quên reset `mem`/`mark` giữa nhiều bộ test (multi-testcase)**: Gây WA âm thầm từ test thứ 2 trở đi.
3. **Khởi tạo `ans = 0` ở Max Subarray**: Nếu đề yêu cầu đoạn con *khác rỗng* và mảng toàn số âm (vd `[-5, -2, -8]`), `ans = 0` sẽ trả sai (`0` thay vì `-2`). Phải khởi tạo `ans = mem[1]`.
4. **Tràn stack với đệ quy Top-Down khi $n = 10^6$** (như `MaxSum(1000000)`): Nhiều trình chấm giới hạn stack 8–64 MB → ưu tiên cài **Bottom-Up** bằng vòng lặp `for` khi $n > 10^5$.
5. **LCS tràn bộ nhớ (MLE)**: Khai báo `int mem[10005][10005]` tốn ~400 MB! Kiểm tra giới hạn đề trước khi khai báo mảng 2D.
6. **TSP Bitmask khi `n = 20`**: `mem[20][1 << 20]` kiểu `int` tốn $20 \times 2^{20} \times 4 \approx \mathbf{80\text{ MB}}$ — vẫn an toàn với giới hạn 256 MB, nhưng nếu dùng `long long` sẽ lên 160 MB (hãy chú ý giới hạn bộ nhớ!).
7. **Chỉ số xâu trong LCS**: C++ `string` đánh chỉ số từ `0`, còn bảng `LCS(i, j)` đánh từ `1` → luôn so sánh `X[i - 1] == Y[j - 1]`.

---

## 7. ⚠️ Cảnh báo lỗi trong slide gốc

Danh sách đầy đủ các lỗi phát hiện trực tiếp trong `week8-9-chap4-dynamic-programming.pdf` (64 slide):
- **s17 (Fibonacci)**, **s32 (Coin Change)**, **s39 (LIS)**: Điều kiện kiểm tra memo bị ngược thành `if (mem[...] == -1) return mem[...];` — **đúng phải là `!= -1`**.
- **s23–s24 & s27 (Max Subarray DP)**: Hàm `MaxSum(1)` trả về `a[1]` nhưng **không gán `mem[1] = a[1]`** (nên `mem[1]` vẫn bằng `0` khi duyệt tìm `ans` ở s24/s27). Đồng thời khởi tạo `ans = 0, pos = -1` sẽ sai/crash khi mảng toàn số âm.
- **s37 (LIS)**: Ghi nhầm trường hợp cơ sở `LIS(1) = A[1]` — **đúng phải là `LIS(1) = 1`**.
- **s44 (`IterTrace` LIS)**: Vòng `while (!stk.empty())` nằm **bên trong** vòng `for (int k = 0; k < ans; k++)` — **đúng phải đưa ra ngoài** vòng `for`.
- **s34 (`Trace` đổi tiền), s50 và s52 (truy vết LCS)**: đọc thẳng `mem[...]` ở trạng thái cơ sở. Hàm chính trả về ngay ở cơ sở mà **không lưu** nên các ô đó vẫn là `-1`: `1 + mem[i][0] = 0` không bao giờ khớp, vì vậy bước cuối của truy vết bị sai. Chạy thử mã trên slide: `X = ab, Y = ab` chỉ in `b`; mệnh giá `{1, 5}`, đổi 5 thì in `1 1 1 1` thay vì `5`. s34 còn truy cập `mem[i][x - D[i]]` với chỉ số âm khi `x < D[i]`. **Sửa**: gọi lại hàm (`MinCoin(i, x - D[i])`, `LCS(i-1, j-1)`) như mã ở mục 3, hoặc lưu cả giá trị cơ sở.
- **s44 (`IterTrace` LIS)**: đẩy **chỉ số** `i` vào stack nên in ra chỉ số, không phải giá trị `a[i]` như bản đệ quy ở s42–s43.
- **s40 (LIS)**: vòng lặp đọc `mem[i]` nhưng chưa nơi nào gọi `LIS(i)`, nên mọi ô vẫn là `-1` và `ans = 0`. Phải gọi `LIS(i)` trong vòng lặp như mã ở mục 3.
- **s52 (`IterTrace` LCS)**: vòng `for (k = 0; k < ans; k++)` lặp đúng `ans` lần, nhưng có lần chỉ lùi `i` hoặc `j` chứ không nhận ký tự nào, nên dừng quá sớm. **Đúng**: `while (i > 0 && j > 0)`.
- **s47 (LCS)**: Khai báo `const int N = 1e4 + 5; int mem[N][N];` tốn ~400 MB (vượt giới hạn bộ nhớ thi thông thường).
- **s52 (`IterTrace` LCS)**: Khai báo `stack<int> stk;` nhưng đẩy `char X[i-1]` vào → in ra mã ASCII thay vì ký tự! **Đúng phải là `stack<char> stk;`**.
- **s58 (TSP)**: Vòng lặp ghi `for (int j = 1; j <= n; j++)` — **đúng phải là `j < n`** (vì đỉnh đánh số `0..n-1`).
- **s61–s62 (TSP `Trace`)**:
  - Thiếu `return;` sau `cout << 0 << endl;` trong trường hợp cơ sở `S == (1 << n) - 1`.
  - Vòng lặp ghi `j <= n` — **đúng phải là `j < n`**.
  - Gọi đệ quy `trace(...)` viết thường trong khi tên hàm định nghĩa là `Trace(...)`.

---

## 8. Tóm tắt nhanh trước khi thi (Cheat sheet)

- **Kiểm tra nhớ**: Luôn là **`mem != -1`** (nếu đáp án có thể âm thì dùng `bool mark[]`).
- **Kadane DP**: `MaxSum(i) = max(A[i], A[i] + MaxSum(i-1))`, gán `mem[1] = A[1]`, `ans = mem[1]`, thời gian $O(n)$.
- **Coin Change**: `MinCoin(i, x) = min(1 + MinCoin(i, x - D[i]), MinCoin(i-1, x))`, thời gian $O(n \cdot x)$.
- **LIS**: `LIS(i) = max(1, max_{j<i, A[j]<A[i]}(1 + LIS(j)))`, $O(n^2)$ / cải tiến $O(n \log n)$.
- **LCS**: `LCS(i, j)` so sánh **`X[i-1] == Y[j-1]`**, $O(nm)$, truy vết $O(n+m)$ bằng **`stack<char>`**.
- **TSP Bitmask**: `TSP(i, S) = min_{j∉S} (C[i][j] + TSP(j, S | (1<<j)))`, cơ sở `S == (1<<n)-1` trả `C[i][0]`, gọi `TSP(0, 1)`, vòng lặp **`j < n`**, $O(n^2 \cdot 2^n)$ (tốt tới $n \le 20$).

---

## Ghi chú hiệu đính

Bản gốc do Antigravity soạn từ slide; Claude đối chiếu lại với slide, biên dịch và chạy thử mã C++.

- Thêm mã LIS O(n log n) mà slide chỉ gợi ý.
- Bổ sung 3 lỗi truy vết trên slide (s34, s44, s50, s52) mà bản trước chưa nêu.
- `MinCoin`: xét `x == 0` trước.
