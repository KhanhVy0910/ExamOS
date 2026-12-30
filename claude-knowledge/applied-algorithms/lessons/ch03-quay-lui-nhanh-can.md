# Chương 3: Quay lui, Nhánh và Cận

- **Nguồn gốc**: `week4-chap3-recursion-branch-and-bound-cbus-binpacking-2D.pdf` (21 slide) & `week5-chap3-recursion-branch-and-bound-cvrp.pdf` (30 slide)
- **Phạm vi**: Sơ đồ chung Quay lui / Nhánh và Cận, Bài toán xe buýt đón trả khách (CBUS), Bài toán cắt vật liệu 2D (Bin Packing 2D), Bài toán lộ trình xe tải giao hàng (CVRP).

---

## 1. Tổng quan & Mục tiêu học

Nhiều bài toán tối ưu tổ hợp (NP-khó) không có thuật toán đa thức hiệu quả. Khi kích thước dữ liệu nhỏ, ta dùng **Quay lui** (*Backtracking*) để duyệt không gian lời giải và nâng cấp lên **Nhánh và Cận** (*Branch and Bound*) để cắt bỏ sớm những nhánh chắc chắn không thể tốt hơn kỷ lục hiện tại.

**Sau chương này, bạn cần nắm vững:**
1. Sơ đồ đệ quy chuẩn: `check` → gán & **cập nhật trạng thái** → gọi đệ quy (kèm **cắt nhánh**) → **hoàn tác trạng thái**.
2. Cách thiết kế **cận dưới hợp lệ** $g(X_1, \dots, X_k)$ cho bài tìm `min`.
3. Kỹ thuật **phá đối xứng** (*symmetry breaking*) khi các đối tượng giống hệt nhau (điển hình ở bài CVRP).
4. Ba bài toán kinh điển trên hệ thống thi TTUD: **CBUS**, **Bin Packing 2D**, và **CVRP**.

---

## 2. Lý thuyết cốt lõi & Giải thích trực quan

### 2.1 Sơ đồ chung Quay lui & Nhánh cận (W4 s5–s8)

Ta mô hình hóa lời giải bằng dãy $n$ biến quyết định $X_1, X_2, \dots, X_n$ với miền giá trị $X_i \in A_i$.
- **Quay lui**: Thử lần lượt từng giá trị hợp lệ `v` cho $X_k$; đi sâu tới $k = n$ để ghi nhận lời giải; khi trở về thì khôi phục nguyên vẹn cấu trúc dữ liệu `D` như trước khi thử `v`.
- **Nhánh và Cận (cho bài tìm `min`)**:
  - Duy trì **kỷ lục** $f^*$ = giá trị hàm mục tiêu tốt nhất từng tìm được (khởi tạo $+\infty$).
  - Tại nút con ở mức $k$, tính **cận dưới** $g(X_1, \dots, X_k)$ sao cho:
    $$g(X_1, \dots, X_k) \le f(X_1, \dots, X_k, X_{k+1}, \dots, X_n)$$
    với **mọi** cách điền phần còn lại hợp lệ.
  - **Quy tắc cắt nhánh**: Nếu $g(X_1, \dots, X_k) \ge f^*$ thì chắc chắn không nhánh con nào cải thiện được $f^*$ → **cắt bỏ ngay, không gọi `try(k + 1)`!**
  - *Cảnh báo*: Nếu $g$ ước lượng quá cao (lớn hơn lời giải tối ưu thật sự), thuật toán sẽ cắt nhầm đáp án đúng! Ngược lại, $g$ càng sát giá trị thật (nhưng vẫn $\le$), cắt nhánh càng nhanh.

### 2.2 Bài toán lộ trình xe buýt — CBUS (W4 s9–s12)

- **Phát biểu**: Xe buýt sức chứa tối đa $K$ khách xuất phát từ `0`, phục vụ $n$ khách rồi quay về `0`. Khách $i$ có điểm đón là $i$, điểm trả là $i + n$ ($i = 1 \dots n$). Biết ma trận khoảng cách $d(i, j)$ ($0 \dots 2n$). Tìm tổng độ dài lộ trình nhỏ nhất.
- **Mô hình hóa**:
  - Dãy quyết định $X_1, X_2, \dots, X_{2n}$ là hoán vị của $\{1, 2, \dots, 2n\}$, đặt $X_0 = 0$.
  - `visited[v]`: đã đi qua điểm `v` chưa.
  - `load`: số khách đang ngồi trên xe ($0 \le \text{load} \le K$).
  - `f`: độ dài đã đi được qua $k$ chặng (`0 -> X1 -> ... -> Xk`).
  - $C_{\min} = \min_{i \ne j} d(i, j)$: khoảng cách nhỏ nhất giữa **2 điểm phân biệt**.
- **Ràng buộc `check(v, k)`**:
  1. Điểm `v` chưa thăm (`!visited[v]`).
  2. Nếu `v > n` (điểm trả khách `v - n`): khách đó **phải được đón trước đó** (`visited[v - n] == true`).
  3. Nếu `v <= n` (điểm đón khách `v`): xe **phải còn chỗ** (`load + 1 <= K`).
- **Phân tích cận dưới (W4 s11)**:
  Tổng lộ trình có $2n + 1$ chặng (từ `0` qua $2n$ điểm rồi quay lại `0`). Đã đi $k$ chặng với độ dài $f$, còn lại đúng **$2n + 1 - k$** chặng, mỗi chặng có độ dài $\ge C_{\min}$. Vậy:
  $$g = f + C_{\min} \cdot (2n + 1 - k)$$
  Cắt nhánh nếu $g \ge f^*$.

### 2.3 Bài toán cắt vật liệu 2D — Bin Packing 2D (W4 s13–s20)

- **Phát biểu**: Cho tấm phôi hình chữ nhật kích thước $H \times W$ (lưới các ô đơn vị) và $n$ miếng chữ nhật kích thước $h[i] \times w[i]$ (nguyên dương). Mỗi miếng được phép xoay $90^\circ$ hoặc không xoay. Tìm cách xếp tất cả $n$ miếng lên phôi sao cho không chồng lấn.
- **Mô hình hóa**:
  - Mỗi miếng thứ $k$ được biểu diễn bởi bộ ba `(x[k], y[k], o[k])`: góc trên trái `(x[k], y[k])` và trạng thái xoay `o[k] ∈ {0, 1}` (`0`: giữ nguyên `(wk, hk) = (w[k], h[k])`; `1`: xoay $90^\circ$ thành `(wk, hk) = (h[k], w[k])`).
  - Mảng đánh dấu `mark[i][j]`: `true` nếu ô đơn vị `(i, j)` đã bị chiếm chỗ.
  - **Cần đồng bộ trục tọa độ**: Trên slide 19–20, `vx` chạy từ `0` đến `W - wk` (trục ngang) và `vy` chạy từ `0` đến `H - hk` (trục dọc), nên khi truy cập `mark[i][j]`, ta khai báo `mark[W][H]` với `i ∈ [vx, vx + wk - 1]` và `j ∈ [vy, vy + hk - 1]` (hoặc đổi lại nhất quán `mark[H][W]` với hàng là `vy`, cột là `vx`).

### 2.4 Bài toán lộ trình xe tải giao hàng — CVRP (W5 s9–s29)

- **Phát biểu**: $K$ xe tải **giống hệt nhau**, mỗi xe tải trọng $Q$, xuất phát từ kho `0` đi giao cho $N$ khách hàng $1 \dots N$ (nhu cầu $d[i]$), khoảng cách $c(i, j)$, rồi quay về `0`. Mỗi khách được giao bởi đúng 1 xe; có thể **không dùng hết** $K$ xe. Tìm tổng quãng đường nhỏ nhất.
- **Tại sao không mô hình hóa đơn giản?** Nếu gán mỗi xe một lộ trình tùy ý, ta sẽ duyệt lặp lại các cách đánh số xe giống nhau ($K!$ lần đối xứng thừa!).
- **Thiết kế biến phá đối xứng cực đẹp (W5 s12–s13)**:
  - `y[k] ∈ {0..N}`: điểm giao **đầu tiên** của xe thứ $k$ (`y[k] = 0` nếu xe $k$ không chạy).
    - **Ràng buộc phá đối xứng**: $y[1] \le y[2] \le \dots \le y[K]$, và nếu $y[k-1] > 0$ thì bắt buộc **`y[k] > y[k-1]`** (các xe không dùng dồn về đầu, các xe thực dùng xếp theo thứ tự tăng của điểm giao đầu tiên!).
  - `x[i] ∈ {0..N}`: điểm tiếp theo ngay sau điểm giao `i` trên cùng một xe (`x[i] = 0` nghĩa là xe quay về kho).
  - `nbR`: số xe **thực sự** được dùng (số lượng `y[k] > 0`).
  - `segments`: số chặng (cạnh) đã nối được. Một phương án hoàn chỉnh khi và chỉ khi:
    $$\text{segments} = N + \text{nbR}$$
    *(Giải thích: Mỗi điểm trong $N$ điểm khách hàng có đúng 1 cạnh đi vào, cộng thêm đúng `nbR` cạnh quay về kho `0` của các xe thực dùng!)*
- **Chiến lược duyệt 2 tầng**:
  1. `TRY_Y(k)`: Chọn điểm xuất phát `(y[1], ..., y[K])` thỏa điều kiện tăng dần. Khi xong `k == K`: đặt `nbR = segments`, rồi gọi `TRY_X(y[1], 1)`.
  2. `TRY_X(s, k)`: Đang đứng tại điểm `s` của xe `k`:
     - Nếu `s == 0` (xe `k` rỗng): chuyển sang xe `k + 1` bằng `TRY_X(y[k+1], k+1)` (nếu `k < K`).
     - Ngược lại, thử điểm tiếp theo `v ∈ [0..N]`:
       - Nếu `v > 0`: nối `s -> v`, tiếp tục ở xe `k` (`TRY_X(v, k)`).
       - Nếu `v == 0`: xe `k` về kho; nếu `k == K` và `segments == N + nbR` thì `updateBest()`; nếu `k < K` thì chuyển sang xe `k + 1` (`TRY_X(y[k+1], k+1)`).
- **Cận dưới (W5 s28)**:
  $$g = f + (N + \text{nbR} - \text{segments}) \cdot C_{\min}$$
  Cắt nhánh khi $g \ge f^*$.

---

## 3. Các bước thực hiện & Code C++ mẫu sạch

### 3.0 Khung quay lui liệt kê (W4 s6)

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

### 3.1 CBUS (đã sửa lỗi `k == 2*n` của W4 s12)

```cpp
const int MAXN = 15;
const int INF = 1e9;
int n, K, d[2 * MAXN][2 * MAXN];
int X[2 * MAXN], visited[2 * MAXN];
int load = 0, f = 0, fBest = INF, Cmin = INF;

bool check(int v) {
    if (visited[v]) return false;
    if (v > n) return visited[v - n]; // Điểm trả: phải đã đón khách v - n
    return load + 1 <= K;             // Điểm đón: phải còn chỗ
}

void updateBest() {
    fBest = min(fBest, f + d[X[2 * n]][0]);
}

void Try(int k) {
    for (int v = 1; v <= 2 * n; v++) {
        if (!check(v)) continue;
        X[k] = v;
        visited[v] = 1;
        f += d[X[k - 1]][v];
        load += (v <= n ? 1 : -1);

        if (k == 2 * n) updateBest(); // Slide gốc nhầm k = n
        else if (f + Cmin * (2 * n + 1 - k) < fBest) Try(k + 1);

        // Hoàn tác (Recover)
        load -= (v <= n ? 1 : -1);
        f -= d[X[k - 1]][v];
        visited[v] = 0;
    }
}
// Khởi tạo trước khi gọi Try(1):
// X[0] = 0; tính Cmin = min_{i != j} d[i][j] (BỎ QUA đường chéo chính i == j!)
```

### 3.2 Bin Packing 2D (đã sửa lỗi `wk/hk` và thứ tự tham số của W4 s20)

```cpp
const int MAX = 35;
int H, W, n, h[MAX], w[MAX];
int x[MAX], y[MAX], o[MAX];
bool mark[MAX][MAX]; // mark[i][j] với i: trục W (0..W-1), j: trục H (0..H-1)
bool found = false;

bool check(int vx, int vy, int wk, int hk) {
    if (vx + wk > W || vy + hk > H) return false; // Dùng wk, hk sau xoay!
    for (int i = vx; i < vx + wk; i++)
        for (int j = vy; j < vy + hk; j++)
            if (mark[i][j]) return false;
    return true;
}

void doMark(int vx, int vy, int wk, int hk, bool val) {
    for (int i = vx; i < vx + wk; i++)
        for (int j = vy; j < vy + hk; j++)
            mark[i][j] = val;
}

void Try(int k) {
    if (found) return;
    for (int vo = 0; vo <= 1; vo++) {
        int wk = (vo == 0 ? w[k] : h[k]);
        int hk = (vo == 0 ? h[k] : w[k]);
        for (int vx = 0; vx <= W - wk; vx++) {
            for (int vy = 0; vy <= H - hk; vy++) {
                if (!check(vx, vy, wk, hk)) continue;
                x[k] = vx; y[k] = vy; o[k] = vo;
                doMark(vx, vy, wk, hk, true);
                if (k == n) found = true;
                else Try(k + 1);
                doMark(vx, vy, wk, hk, false);
                if (found) return;
            }
        }
    }
}
```

### 3.3 CVRP (đã sửa cú pháp `TRY_X` của W5 s28)

```cpp
const int MAXN = 20, MAXK = 10, INF = 1e9;
int N, K, Q, d[MAXN], c[MAXN][MAXN];
int y[MAXK], x[MAXN], load[MAXK];
bool visited[MAXN];
int segments = 0, nbR = 0, f = 0, fBest = INF, Cmin = INF;

bool checkX(int v, int k) {
    if (v > 0 && visited[v]) return false;
    if (load[k] + d[v] > Q) return false; // Đảm bảo d[0] = 0!
    return true;
}

void TRY_X(int s, int k) {
    if (s == 0) {
        if (k < K) TRY_X(y[k + 1], k + 1);
        return;
    }
    for (int v = 0; v <= N; v++) {
        if (!checkX(v, k)) continue;
        x[s] = v;
        if (v > 0) visited[v] = true;
        f += c[s][v];
        load[k] += d[v];
        segments++;

        if (v > 0) {
            if (f + (N + nbR - segments) * Cmin < fBest)
                TRY_X(v, k);
        } else {
            if (k == K) {
                if (segments == N + nbR) fBest = min(fBest, f);
            } else {
                if (f + (N + nbR - segments) * Cmin < fBest)
                    TRY_X(y[k + 1], k + 1);
            }
        }

        // Hoàn tác
        segments--;
        load[k] -= d[v];
        f -= c[s][v];
        if (v > 0) visited[v] = false;
    }
}

bool checkY(int v, int k) {
    if (v == 0) return true;
    if (load[k] + d[v] > Q) return false;
    if (visited[v]) return false;
    return true;
}

void TRY_Y(int k) {
    int s = (y[k - 1] > 0) ? y[k - 1] + 1 : 0; // Phá đối xứng xe giống nhau
    for (int v = s; v <= N; v++) {
        if (!checkY(v, k)) continue;
        y[k] = v;
        if (v > 0) {
            segments++;
            visited[v] = true;
            f += c[0][v];
            load[k] += d[v];
        }
        if (k < K) TRY_Y(k + 1);
        else {
            nbR = segments;
            if (nbR > 0) TRY_X(y[1], 1);
        }
        if (v > 0) {
            load[k] -= d[v];
            f -= c[0][v];
            visited[v] = false;
            segments--;
        }
    }
}
```

---

## 4. Ví dụ minh họa chạy tay từng bước

### Ví dụ 1: Trace cắt nhánh CBUS với $n = 2, K = 1$

Khách 1: đón `1`, trả `3`. Khách 2: đón `2`, trả `4`. Xe chỉ chở tối đa `K = 1` khách.
Ma trận khoảng cách (đường chéo = 0, $C_{\min} = \min_{i \ne j} d(i, j) = 1$):
- `d(0,1)=2, d(1,3)=1, d(3,2)=2, d(2,4)=1, d(4,0)=2`
- `d(0,2)=4, d(2,4)=1, d(4,1)=4, d(1,3)=1, d(3,0)=3`

| Bước | Nhánh thử | `load` | `f` | Số chặng còn lại `2n+1-k` | Cận dưới `g = f + Cmin*(5-k)` | Hành động |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `k=1` | `0 -> 1` | 1 | 2 | 4 | $2 + 1\cdot 4 = 6 < \infty$ | Đi tiếp `Try(2)` |
| `k=2` | `0 -> 1 -> 2` | — | — | — | — | **Loại ở `check`**: `load+1 = 2 > K=1` |
| `k=2` | `0 -> 1 -> 4` | — | — | — | — | **Loại ở `check`**: chưa đón `2` |
| `k=2` | `0 -> 1 -> 3` | 0 | 3 | 3 | $3 + 1\cdot 3 = 6 < \infty$ | Đi tiếp `Try(3)` |
| `k=3` | `0 -> 1 -> 3 -> 2` | 1 | 5 | 2 | $5 + 1\cdot 2 = 7 < \infty$ | Đi tiếp `Try(4)` |
| `k=4` | `0 -> 1 -> 3 -> 2 -> 4` | 0 | 6 | 1 (về `0`) | — | **Cập nhật kỷ lục** `f* = 6 + d(4,0) = 8` |
| `k=1` | `0 -> 2` | 1 | 4 | 4 | $4 + 1\cdot 4 = 8 \ge f^* = 8$ | **CẮT NHÁNH ngay từ `k=1`!** |

Kết quả tối ưu: `0 -> 1 -> 3 -> 2 -> 4 -> 0`, tổng độ dài **8** (cắt gọn toàn bộ nhánh bắt đầu bằng `2`!).

### Ví dụ 2: Không gian nghiệm CVRP phá đối xứng (W5 s10–s11)

Cho $N = 3$ điểm giao hàng, $K = 2$ xe, nhu cầu $d = [3, 2, 1]$.
- Với $Q = 10$, slide liệt kê 6 phương án **dùng cả 2 xe**:
  1. `0-1-0`, `0-2-3-0` (tải 3 và 3)
  2. `0-1-0`, `0-3-2-0` (tải 3 và 3)
  3. `0-1-2-0`, `0-3-0` (tải 5 và 1)
  4. `0-2-1-0`, `0-3-0` (tải 5 và 1)
  5. `0-1-3-0`, `0-2-0` (tải 4 và 2)
  6. `0-2-0`, `0-3-1-0` (tải 2 và 4)
- Khi giảm tải trọng xuống $Q = 4$: loại 2 phương án có xe chở khách `1` và `2` cùng lúc ($3 + 2 = 5 > 4$) → còn **4 phương án hợp lệ** (số 1, 2, 5, 6).
- *Lưu ý*: nếu cho phép xe rỗng (`y[1] = 0`, đúng như thuật toán ở W5 s12 và s29) thì với $Q = 10$ còn thêm $3! = 6$ phương án chỉ dùng 1 xe (tổng cầu $6 \le 10$), tức là 12 phương án. Với $Q = 4$ thì không thêm phương án nào vì $6 > 4$.

---

## 5. Độ phức tạp thời gian & bộ nhớ

| Bài toán | Không gian vét cạn xấu nhất | Có cắt nhánh / phá đối xứng | Bộ nhớ |
| --- | --- | --- | --- |
| Quay lui tổng quát | $O(\prod_{i=1}^n |A_i|)$ | Giảm mạnh nhờ cận $g < f^*$ | $O(n)$ (ngăn xếp đệ quy) |
| CBUS | $O((2n)!)$ | Chỉ hợp với $n$ nhỏ; nhanh hay chậm tùy $K$ và độ sát của $C_{\min}$ | $O(n)$ |
| Bin Packing 2D | $O((2 \cdot W \cdot H)^n)$ | Cải thiện mạnh nếu sort miếng lớn trước + cắt diện tích | $O(W \cdot H + n)$ |
| CVRP | $O((N + K)!)$ | Phá đối xứng `y[k] > y[k-1]` giảm $K!$ lần; cắt bằng `Cmin` | $O(N + K)$ |

---

## 6. Trường hợp đặc biệt & Lỗi thường gặp khi thi/code

1. **Tính nhầm $C_{\min} = 0$**: Nếu duyệt `for i = 0..n` và `for j = 0..n` mà quên `if (i != j)`, đường chéo chính `d[i][i] = 0` khiến $C_{\min} = 0$ → công thức cận dưới trở thành `f < f*`, mất gần hết hiệu lực cắt nhánh!
2. **Quên `d[0] = 0` và `c[0][0] = 0` trong CVRP**: Nếu `d[0]` chứa giá trị rác, `checkX(0, k)` sẽ sai.
3. **Quên hoàn tác (undo) đầy đủ**: Sau lời gọi đệ quy, mọi biến toàn cục đã sửa (`visited`, `load`, `f`, `segments`, `mark`) đều phải hoàn tác **theo thứ tự ngược lại**.
4. **Cắt nhánh dùng dấu `>` thay vì `>=`**: Khi $g == f^*$, ta đã có kỷ lục $f^*$ rồi nên không cần đi tiếp (`if (g < f*)` mới đi tiếp; $g \ge f^*$ thì cắt!).
5. **Dùng nhầm `w[k], h[k]` thay vì `wk, hk` sau khi xoay $90^\circ$** trong Bin Packing 2D.
6. **Không xử lý trường hợp CVRP có thể không dùng hết `K` xe**: Phải cho phép `y[k] = 0` và dùng biến `nbR` đếm số xe thực dùng.

---

## 7. ⚠️ Cảnh báo lỗi trong slide gốc

- **W4 s12 (CBUS)**: Ghi `if k = n then updateBest();` — **đúng phải là `if k == 2*n then updateBest();`** vì có $n$ điểm đón + $n$ điểm trả = $2n$ bước.
- **W4 s16 (Bin Packing 2D)**: Ghi `o[i]: xác định trạng thái xoay 90° (x[i] = 1) hoặc không xoay (x[i] = 0)` — gõ nhầm `x[i]` thay vì `o[i]`.
- **W4 s18 so với s19–s20**: s18 định nghĩa `mark[i, j]` với $i = 0..H-1$, $j = 0..W-1$, còn mã ở s19–s20 dùng $i$ chạy theo `vx` (trục $W$) và $j$ theo `vy` (trục $H$). Phải thống nhất một cách, nếu không sẽ vượt biên khi $H \ne W$.
- **W4 s20 (Bin Packing 2D)**:
  - Trong `check()`: ghi `if(vx + h[k] > W)` và `if(vy + w[k] > H)` — **đúng phải dùng `wk` và `hk`** (sau khi đã xét xoay `vo`).
  - Trong `doMark()`: vòng lặp dùng `h[k]` và `w[k]` — **đúng phải dùng `wk` và `hk`**.
  - Chữ ký `doMark(vx, vy, vo, k, mark_value)` đảo thứ tự tham số so với lời gọi `doMark(vo, vx, vy, k, true)` ở slide 19.
- **W5 s9 (CVRP)**: Vừa ghi *"Mỗi xe đều phải được phân công vận chuyển"*, vừa ghi *"Lưu ý: có thể không dùng hết cả K xe."* Thực tế thuật toán ở W5 s29 cho phép `y[k] = 0` nên là **có thể không dùng hết $K$ xe**.
- **W5 s11 (CVRP)**: Text ghi `Q = 4 -> còn 4 phương án vận chuyển sau`, nhưng vẫn giữ nguyên 6 dòng lộ trình từ slide 10 (trong bản raw text không có đánh dấu gạch bỏ 2 dòng chở $3+2=5 > 4$).
- **W5 s28 (CVRP)**: Trong `TRY_X`, có dấu `}` đóng sớm ngay sau `[. . .]` trước vòng `for v = 0 to n`.

---

## 8. Tóm tắt nhanh trước khi thi (Cheat sheet)

- **Sơ đồ Nhánh & Cận (tìm `min`)**: `check` → cập nhật `D` → nếu `k == n` thì `updateBest()`, else nếu **`g < f*`** thì `try(k+1)` → **hoàn tác `D`**.
- **CBUS**: `k` chạy tới **`2*n`**. Trả `v > n` cần `visited[v-n]`; đón `v <= n` cần `load + 1 <= K`. Cận: `f + Cmin * (2*n + 1 - k) < f*`.
- **Tính `Cmin`**: Luôn bỏ qua đường chéo chính **`i != j`**!
- **Bin Packing 2D**: Sau khi xét `vo ∈ {0,1}`, **mọi** phép kiểm tra biên và đánh dấu `mark` đều phải dùng **`wk, hk`**, không dùng `w[k], h[k]`.
- **CVRP**: `y[k]` = điểm đầu của xe `k` (phá đối xứng `y[k] > y[k-1]` nếu `y[k-1] > 0`); `x[i]` = điểm sau `i`. Hoàn chỉnh khi **`segments == N + nbR`**. Cận: `f + (N + nbR - segments) * Cmin < f*`.

---

## Ghi chú hiệu đính

Bản gốc do Antigravity soạn từ slide; Claude đối chiếu lại với slide, biên dịch và chạy thử mã C++.

- Thêm khung quay lui liệt kê có mã C++.
- Làm rõ ví dụ CVRP: 6 phương án của slide chỉ tính trường hợp dùng cả 2 xe.
- Bổ sung lỗi slide W4 s18: hai trục của `mark` không thống nhất.
