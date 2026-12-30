# Chương 4b: Chia để trị & Giảm để trị

- **Nguồn gốc**: `week7_chap4-divide-and-conquer.pdf` (42 slide)
- **Phạm vi**: Mô hình 3 bước & Định lý Thợ rút gọn, Merge Sort, Max Subarray (D&C), Tìm kiếm nhị phân (mảng, số nguyên đơn điệu, số thực Bisection, chặt nhị phân kết quả), Nhị phân hàm mũ (Binary Exponentiation), Ký tự thứ $i$ của xâu Fibonacci.

---

## 1. Tổng quan & Mục tiêu học

**Chia để trị** (*Divide and Conquer*) giải bài toán lớn bằng cách tách thành nhiều bài toán con **độc lập** cùng dạng, giải đệ quy từng bài toán con rồi ghép lại. Khi chỉ giảm về **đúng 1 bài toán con** nhỏ hơn, ta gọi là **Giảm để trị** (*Decrease and Conquer*).

**Sau chương này, bạn cần nắm vững:**
1. Phân tích độ phức tạp bằng **Định lý Thợ rút gọn** (*Master Theorem*).
2. Cách giải `Merge Sort` và `Max Subarray` theo D&C trong $O(n \log n)$.
3. Thành thạo **4 biến thể Tìm kiếm nhị phân** (đặc biệt tránh bẫy lặp vô hạn và sai số thực).
4. **Nhị phân hàm mũ** $O(\log n)$ (và mở rộng cho lũy thừa modulo, nhân ma trận).
5. Tìm ký tự thứ $i$ trên xâu Fibonacci mà không cần sinh xâu ($O(n)$).

---

## 2. Lý thuyết cốt lõi & Giải thích trực quan

### 2.1 Sơ đồ 3 bước & Định lý Thợ rút gọn (s4–s11)

- **3 bước**:
  1. **CHIA** (*Divide*): Tách bài toán cỡ $n$ thành $a$ bài toán con cỡ $n/b$. Chi phí $D(n)$.
  2. **XỬ LÝ** (*Conquer*): Giải đệ quy từng bài toán con (đến neo đệ quy $n \le n_0$ thì giải trực tiếp).
  3. **KẾT HỢP** (*Combine*): Ghép lời giải các bài toán con. Chi phí $C(n)$.
- **Phương trình truy hồi**: $T(n) = aT(n/b) + D(n) + C(n)$.
- **Định lý Thợ rút gọn (s11)**: Với $T(n) = aT(n/b) + n^k$ ($a \ge 1, b \ge 2, k \ge 0$):
  $$T(n) = \begin{cases} O(n^{\log_b a}) & \text{nếu } a > b^k \quad (\text{nặng ở đáy cây đệ quy}) \\ O(n^k \log n) & \text{nếu } a = b^k \quad (\text{cân bằng mọi tầng}) \\ O(n^k) & \text{nếu } a < b^k \quad (\text{nặng ở gốc cây}) \end{cases}$$

### 2.2 Sắp xếp trộn — Merge Sort (s12–s15)

- Chia mảng `A[p..r]` tại `q = (p + r) / 2` thành 2 nửa.
- Đệ quy sắp xếp `A[p..q]` và `A[q+1..r]`.
- Trộn 2 mảng đã sắp bằng 2 con trỏ `Merge(A, p, q, r)` mất $\Theta(r - p + 1)$.
- Truy hồi: $T(n) = 2T(n/2) + \Theta(n)$ có $a = 2, b = 2, k = 1 \implies a = b^k \implies \mathbf{O(n \log n)}$.

### 2.3 Đoạn con có tổng lớn nhất — Max Subarray (s16–s19)

Xét đoạn `[i..j]` và điểm giữa `m = (i + j) / 2`. Đoạn con có tổng lớn nhất bắt buộc rơi vào **1 trong 3 trường hợp**:
1. Nằm hoàn toàn ở nửa trái `[i..m]` → `wL = SubSeqMax(i, m)`.
2. Nằm hoàn toàn ở nửa phải `[m+1..j]` → `wR = SubSeqMax(m + 1, j)`.
3. **Vắt ngang** điểm chia giữa (chứa cả `a[m]` và `a[m+1]`): phải là phần hậu tố lớn nhất của nửa trái cộng với phần tiền tố lớn nhất của nửa phải:
   $$w_M = \text{MaxLeftMid}(i, m) + \text{MaxRightMid}(m + 1, j)$$
- Đáp án là `max(wL, wR, wM)`.
- Truy hồi: $T(n) = 2T(n/2) + O(n) \implies O(n \log n)$ (so với vét cạn $O(n^3)$, tích lũy $O(n^2)$, và Kadane DP $O(n)$ ở Chương 4c).

### 2.4 Giảm để trị — 4 dạng Tìm kiếm nhị phân (s20–s30)

Giảm về đúng 1 bài toán con cỡ $n/2$: $T(n) = T(n/2) + O(1) \implies O(\log n)$.

1. **Tìm kiếm trên mảng đã sắp (s22–s23)**: So sánh `x` với `A[mid]` để bỏ đi một nửa mảng.
2. **Tìm kiếm nhị phân trên số nguyên đơn điệu (s24–s26)**:
   - Cho vị từ $P: \{0, \dots, n-1\} \to \{\text{T}, \text{F}\}$ có dạng `F, F, ..., F, T, T, ..., T` (nếu $P(i) = \text{T}$ thì $P(j) = \text{T}$ với mọi $j > i$).
   - Tìm **`j` nhỏ nhất** sao cho $P(j) = \text{T}$: dùng `mid = (lo + hi) / 2`; nếu `P(mid)` thì `hi = mid`, ngược lại `lo = mid + 1`.
   - Tìm **`j` lớn nhất** sao cho $P(j) = \text{T}$ (dạng `T, T, ..., T, F, F, ..., F`): **phải dùng `mid = (lo + hi + 1) / 2`**; nếu `P(mid)` thì `lo = mid`, ngược lại `hi = mid - 1`!
3. **Tìm kiếm nhị phân trên số thực / Bisection (s27–s29)**:
   - Khoảng `[lo, hi]` liên tục nên không bao giờ có `lo == hi`. Ta dừng khi `hi - lo < EPS` (ví dụ `EPS = 1e-10`) hoặc lặp cố định ~100 vòng.
   - Độ phức tạp: $O\big(\log\frac{hi - lo}{\epsilon} \cdot f\big)$.
4. **Chặt nhị phân trên câu trả lời (s30)**:
   - Khi khó tìm nghiệm tối ưu trực tiếp, nhưng **dễ viết hàm `P(x)` kiểm tra xem đáp án `x` có khả thi hay không** (và `P(x)` đơn điệu), ta chặt nhị phân trực tiếp trên miền giá trị của `x`.

### 2.5 Nhị phân hàm mũ — Binary Exponentiation (s33–s37)

Cần tính $x^n$ (với $n$ nguyên không âm):
- **Bản chậm trên slide (s35)**: `return x * Pow(x, n - 1);` có $T(n) = T(n-1) + 1 = O(n)$, không nhanh hơn vòng lặp.
- **Cái bẫy hay gặp (gợi ý ở s34)**: viết `return pow(x, n/2) * pow(x, n/2);` → gọi đệ quy **2 lần**, $T(n) = 2T(n/2) + 1 = O(n)$, vẫn chậm!
- **Cách đúng (s34, s36)**: Tính `t = pow(x, n / 2)` **một lần duy nhất**, lưu vào biến rồi bình phương:
  $$x^n = \begin{cases} 1 & \text{nếu } n = 0 \\ (x^{n/2})^2 & \text{nếu } n \text{ chẵn} \\ x \cdot x^{n-1} = x \cdot (x^{(n-1)/2})^2 & \text{nếu } n \text{ lẻ} \end{cases}$$
- **Mở rộng mạnh mẽ (s37)**: Hoạt động với **mọi phép toán có tính kết hợp** `*` (tốn chi phí $f$): số thực, lũy thừa đồng dư $x^n \bmod m$, **nhân ma trận $A^n$** (tính số Fibonacci thứ $10^{18}$ trong $O(\log n)$!).

### 2.6 Ký tự thứ $i$ của xâu Fibonacci (s38–s41)

Định nghĩa dãy xâu $G_1 = \text{"a"}$, $G_2 = \text{"b"}$ (hoặc hai xâu gốc bất kỳ) và $G_n = G_{n-2} + G_{n-1}$.
Độ dài $\text{len}(G_n) = \text{Fib}_n$ tăng theo hàm mũ nên **không thể sinh ra xâu** khi $n$ lớn (ví dụ $n = 90$).
- Vì $G_n$ là phép nối của $G_{n-2}$ (bên trái, dài $\text{Fib}_{n-2}$) và $G_{n-1}$ (bên phải):
  - Nếu $i \le \text{Fib}_{n-2}$: ký tự nằm trong $G_{n-2}$ → gọi `(n - 2, i)`.
  - Ngược lại: ký tự nằm trong $G_{n-1}$ ở vị trí mới → gọi `(n - 1, i - Fib[n - 2])`.
- Mỗi bước $n$ giảm ít nhất 1 → độ phức tạp **$O(n)$** thay vì $O(\text{Fib}_n)$!

---

## 3. Các bước thực hiện & Code C++ mẫu sạch

### 3.1 Merge Sort & Max Subarray (đã thống nhất tên hàm `MaxLeftMid`/`MaxRightMid` của s18–s19)

```cpp
// --- Max Subarray bằng Chia để trị ---
long long a[200005]; // long long: tổng 2e5 số cỡ 1e9 vượt int

long long MaxLeftMid(int i, int m) {
    long long ans = a[m], sum = 0;
    for (int k = m; k >= i; k--) {
        sum += a[k];
        ans = max(ans, sum);
    }
    return ans;
}

long long MaxRightMid(int m, int j) {
    long long ans = a[m], sum = 0;
    for (int k = m; k <= j; k++) {
        sum += a[k];
        ans = max(ans, sum);
    }
    return ans;
}

long long SubSeqMax(int i, int j) {
    if (i == j) return a[i];
    int m = (i + j) / 2;
    long long wL = SubSeqMax(i, m);
    long long wR = SubSeqMax(m + 1, j);
    long long wM = MaxLeftMid(i, m) + MaxRightMid(m + 1, j); // Slide 18 gọi nhầm MaxLeft/MaxRight
    return max({wL, wR, wM});
}
```

```cpp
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

### 3.2 Tìm kiếm nhị phân (nguyên & thực)

```cpp
// Dạng tìm j NHỎ NHẤT sao cho P(j) == true (F...F T...T)
int firstTrue(int lo, int hi) {
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2; // Tránh tràn số lo + hi
        if (P(mid)) hi = mid;
        else lo = mid + 1;
    }
    return P(lo) ? lo : -1;
}

// Dạng tìm j LỚN NHẤT sao cho P(j) == true (T...T F...F)
int lastTrue(int lo, int hi) {
    while (lo < hi) {
        int mid = lo + (hi - lo + 1) / 2; // BẮT BUỘC +1 để tránh lặp vô hạn!
        if (P(mid)) lo = mid;
        else hi = mid - 1;
    }
    return P(lo) ? lo : -1;
}

// Tìm kiếm nhị phân trên số thực (Bisection)
double bisection(double lo, double hi) {
    const double EPS = 1e-10;
    for (int iter = 0; iter < 100 && hi - lo >= EPS; iter++) {
        double mid = (lo + hi) / 2.0;
        if (P_real(mid)) hi = mid;
        else lo = mid;
    }
    return lo;
}
```

### 3.3 Nhị phân hàm mũ (modulo) & Xâu Fibonacci

```cpp
// Tính (x^n) % mod trong O(log n)
long long binPow(long long x, long long n, long long mod) {
    if (n == 0) return 1 % mod;
    long long t = binPow(x % mod, n / 2, mod); // Chỉ gọi ĐỆ QUY 1 LẦN!
    long long res = (t * t) % mod;
    if (n % 2 == 1) res = (res * (x % mod)) % mod;
    return res;
}

// Ký tự thứ i (1-indexed) trong xâu Fibonacci G_n = G_{n-2} + G_{n-1}
// Giả sử G_1 = "a", G_2 = "b", Fib[k] = len(G_k) đã tính trước
char fibChar(int n, long long i, const vector<long long>& Fib) {
    if (n == 1) return 'a';
    if (n == 2) return 'b';
    if (i <= Fib[n - 2]) return fibChar(n - 2, i, Fib);
    return fibChar(n - 1, i - Fib[n - 2], Fib);
}
```

---

## 4. Ví dụ minh họa chạy tay từng bước

### Ví dụ 1: Tính $3^{13} \bmod 1000$ bằng Binary Exponentiation

| Lời gọi | `n` | Chẵn/Lẻ | `t = binPow(3, n/2)` | `res` trả về |
| --- | ---: | --- | ---: | ---: |
| `binPow(3, 13)` | 13 | Lẻ | `binPow(3, 6) = 729` | `(729 * 729 * 3) % 1000 = 323` |
| `binPow(3, 6)` | 6 | Chẵn | `binPow(3, 3) = 27` | `(27 * 27) % 1000 = 729` |
| `binPow(3, 3)` | 3 | Lẻ | `binPow(3, 1) = 3` | `(3 * 3 * 3) % 1000 = 27` |
| `binPow(3, 1)` | 1 | Lẻ | `binPow(3, 0) = 1` | `(1 * 1 * 3) % 1000 = 3` |
| `binPow(3, 0)` | 0 | Cơ sở | — | `1` |

*(Kiểm chứng: $3^{13} = 1{,}594{,}323 \equiv 323 \pmod{1000}$, chỉ cần 5 bước thay vì 13!)*

### Ví dụ 2: Tìm ký tự thứ $i = 6$ trong $G_6$ (với $G_1 = \text{"a"}, G_2 = \text{"b"}$)

- Các xâu: `G1="a"` (1), `G2="b"` (1), `G3="ab"` (2), `G4="bab"` (3), `G5="abbab"` (5), `G6="bababbab"` (8).
- Chạy `fibChar(6, 6)`:

| Bước | Trạng thái `(n, i)` | `Fib[n-2]` | So sánh `i <= Fib[n-2]` | Chuyển trạng thái |
| --- | --- | ---: | --- | --- |
| 1 | `(6, 6)` | `Fib[4] = 3` | `6 <= 3` (Sai) | `(6-1, 6-3) = (5, 3)` |
| 2 | `(5, 3)` | `Fib[3] = 2` | `3 <= 2` (Sai) | `(5-1, 3-2) = (4, 1)` |
| 3 | `(4, 1)` | `Fib[2] = 1` | `1 <= 1` (Đúng) | `(4-2, 1) = (2, 1)` |
| 4 | `(2, 1)` | — | Cơ sở `n == 2` | Trả `'b'` |

*(Kiểm chứng: ký tự thứ 6 của `"bababbab"` là **`'b'`**!)*

### Ví dụ 3: Chặt nhị phân `firstTrue` với `A = [2, 4, 4, 7, 9]`, tìm `x = 4` (`P(i): A[i] >= 4`)

| Bước | `lo` | `hi` | `mid = (lo+hi)/2` | `P(mid)` (`A[mid] >= 4`) | Cập nhật |
| --- | ---: | ---: | ---: | --- | --- |
| 1 | 0 | 4 | 2 | `A[2]=4 >= 4` (T) | `hi = 2` |
| 2 | 0 | 2 | 1 | `A[1]=4 >= 4` (T) | `hi = 1` |
| 3 | 0 | 1 | 0 | `A[0]=2 >= 4` (F) | `lo = 1` |
| Dừng | 1 | 1 | — | `P(1)` là T | Trả **`1`** (vị trí đầu tiên của `4`) |

---

## 5. Độ phức tạp thời gian & bộ nhớ

| Thuật toán | Công thức truy hồi | Thời gian | Bộ nhớ |
| --- | --- | --- | --- |
| Merge Sort | $T(n) = 2T(n/2) + \Theta(n)$ | $O(n \log n)$ | $O(n)$ |
| Max Subarray (D&C) | $T(n) = 2T(n/2) + O(n)$ | $O(n \log n)$ | $O(\log n)$ (ngăn xếp) |
| Binary Search (mảng) | $T(n) = T(n/2) + O(1)$ | $O(\log n)$ | $O(1)$ lặp / $O(\log n)$ đệ quy |
| Binary Search (số nguyên / đáp án) | — | $O(\log n \cdot f)$ | $O(1)$ |
| Bisection (số thực) | — | $O(\log\frac{hi-lo}{\epsilon} \cdot f)$ | $O(1)$ |
| Binary Exponentiation | $T(n) = T(n/2) + f$ | $O(\log n \cdot f)$ | $O(\log n)$ đệ quy / $O(1)$ lặp |
| Ký tự thứ $i$ xâu Fibonacci | $T(n) \le T(n-1) + O(1)$ | $O(n)$ | $O(n)$ |

---

## 6. Trường hợp đặc biệt & Lỗi thường gặp khi thi/code

1. **Vòng lặp vô hạn khi chặt nhị phân tìm `max`**: Khi `hi == lo + 1`, `mid = (lo + hi) / 2` bằng đúng `lo`. Nếu `P(mid)` đúng và bạn gán `lo = mid` thì `lo` không hề đổi → treo chương trình (TLE)! Giải pháp: dùng `mid = (lo + hi + 1) / 2`.
2. **Tràn số `(lo + hi) / 2`**: Khi `lo, hi` gần $2 \times 10^9$ thì `lo + hi` tràn `int`. Luôn viết `lo + (hi - lo) / 2`.
3. **Vòng lặp vô hạn với Bisection số thực**: Nếu `EPS` quá nhỏ (ví dụ `1e-18`), giới hạn độ chính xác của `double` (chỉ ~15–17 chữ số có nghĩa) khiến `hi - lo >= EPS` luôn đúng mãi mãi! **Mẹo thi**: lặp cố định `for (int i = 0; i < 100; i++)` là $2^{-100} \approx 10^{-30}$, vừa chuẩn vừa không bao giờ lặp vô hạn.
4. **Gọi đệ quy 2 lần trong `binPow`**: `binPow(x, n/2) * binPow(x, n/2)` biến thuật toán $O(\log n)$ thành $O(n)$! Phải lưu vào biến `t`.
5. **Tràn số `t * t` khi `mod` lớn**: Nếu `mod = 10^9 + 7` thì `t * t <= 10^18`, vừa khít `long long` (phải dùng `long long`, không dùng `int`). Nếu `mod > 3e9`, cần dùng `__int128` hoặc phép nhân Ấn Độ.
6. **Xâu Fibonacci với $n > 92$**: `Fib[93]` vượt `long long` (và `Fib[94]` vượt `unsigned long long`). Nếu $n$ lớn hơn cần chặn `Fib[k]` ở `INF = 2e18` (đủ để so sánh với `i`).

---

## 7. ⚠️ Cảnh báo lỗi trong slide gốc

- **W7 s11 (Định lý Thợ rút gọn)**: Ghi *"với $a, b, c, k$ là các hằng số dương"*, trong khi biến $c$ không xuất hiện trong công thức $T(n) = aT(n/b) + n^k$.
- **W7 s18 vs s19 (Max Subarray)**: Slide 18 gọi tên hàm `MaxLeft(i, m)` và `MaxRight(m + 1, j)`, nhưng Slide 19 lại định nghĩa tên hàm là `MaxLeftMid` và `MaxRightMid`.
- **W7 s17**: ghi $w_M$ là tổng "**độ dài**" hai đoạn con; đúng phải là tổng **trọng số** (tổng các phần tử) như mã ở s18–s19.
- **W7 s41 (Xâu Fibonacci)**: Lỗi gõ thiếu ngoặc đóng: `O(len(Gn)`.

---

## 8. Tóm tắt nhanh trước khi thi (Cheat sheet)

- **Master Theorem** ($T(n) = aT(n/b) + n^k$): `a > b^k` → $O(n^{\log_b a})$; `a == b^k` → $O(n^k \log n)$; `a < b^k` → $O(n^k)$.
- **Max Subarray D&C**: `max(SubSeqMax(i,m), SubSeqMax(m+1,j), MaxLeftMid(i,m) + MaxRightMid(m+1,j))` → $O(n \log n)$.
- **Binary Search**:
  - Tìm `min` (`F...FT...T`): `mid = lo + (hi - lo)/2`; `P(mid) ? hi = mid : lo = mid + 1`.
  - Tìm `max` (`T...TF...F`): `mid = lo + (hi - lo + 1)/2`; `P(mid) ? lo = mid : hi = mid - 1`.
  - Số thực: lặp **100 vòng** (hoặc `hi - lo >= 1e-10`).
- **Binary Exponentiation**: Tính `t = pow(x, n/2)` **1 lần**, `res = t * t`, nếu `n & 1` thì `res *= x`. Mở rộng được cho `mod` và **nhân ma trận**.
- **Fibonacci String**: So sánh `i` với `Fib[n-2]`; nếu `<=` rẽ sang `(n-2, i)`, ngược lại `(n-1, i - Fib[n-2])`. Độ phức tạp **$O(n)$**.

---

## Ghi chú hiệu đính

Bản gốc do Antigravity soạn từ slide; Claude đối chiếu lại với slide, biên dịch và chạy thử mã C++.

- Bổ sung mã Merge Sort (bản cũ chỉ có tiêu đề).
- Sửa trích dẫn W7 s35: slide viết `x * Pow(x, n - 1)`, không phải gọi hai lần `Pow(x, n/2)`.
- Đổi Max Subarray sang `long long` để không tràn.
