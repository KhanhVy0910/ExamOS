# Chương 4c: Quy hoạch động (DP) & DP Bitmask

- **ID bài học**: `les-ttud-ch04c-dp`
- **Nguồn**: `input-materials/thuat-toan-ung-dung/slide/week8-9-chap4-dynamic-programming.pdf` (64 slide)
- **Tài nguyên slide đính kèm**: `img-ttud-w08-09-dp-s12.png`, `s14.png`, `s30.png`, `s38.png`, `s46.png`, `s48.png`, `s57.png`
- **Phương pháp trích xuất**: `mixed` (text + visual read công thức trên s30, s38, s46, s57)

---

## 1. Bản chất & sơ đồ cài đặt (s7–s10)

- **Khác biệt với Chia để trị**: Chia để trị tách thành các bài toán con *độc lập*; Quy hoạch động (DP) giải các bài toán con **gối nhau**, lưu kết quả để **mỗi trạng thái chỉ tính tối đa 1 lần**.
- **2 cách tiếp cận**: Top-Down (đệ quy có nhớ — memoization) và Bottom-Up (duyệt bảng từ cơ sở lên).
- **Truy vết**: Lưu lại mảng `mem` (bộ nhớ) để lần ngược tìm ra các phần tử cấu thành lời giải tối ưu.

---

## 2. Fibonacci (s12–s18)

- $F(1) = F(2) = 1$, $F(n) = F(n-1) + F(n-2)$.
- Không nhớ: gần $O(2^n)$. Có nhớ (`mem[n]`): **$O(n)$**.
- **Lỗi in ấn trong slide gốc (s17)**: Ghi `if (mem[n] == -1) return mem[n];` — **đúng phải là `!= -1`**.

---

## 3. Đoạn con có tổng lớn nhất — Kadane DP (s19–s27)

- **Công thức SAI (s20)**: Đặt `MaxSum(i)` = tổng lớn nhất *trong* `[1..i]` → không nối được với `A[i+1]`.
- **Công thức ĐÚNG (s21)**: Đặt `MaxSum(i)` = tổng lớn nhất của đoạn **kết thúc tại `A[i]`**:
  $$\text{MaxSum}(1) = A[1], \qquad \text{MaxSum}(i) = \max(A[i], \; A[i] + \text{MaxSum}(i-1))$$
  Đáp án: $\max_{1 \le i \le n} \text{MaxSum}(i)$.
- **Độ phức tạp**: **$O(n)$** (nhanh hơn Chia để trị $O(n\log n)$). Truy vết: $O(n)$.
- **Pitfall (s24)**: Khởi tạo `ans = 0` sẽ sai nếu mảng toàn số âm (khi đề yêu cầu đoạn khác rỗng); nếu muốn cho phép rỗng thì giữ `0`, ngược lại khởi tạo `ans = mem[1]`. Nhớ xóa `mem`/`mark` giữa nhiều testcase!

---

## 4. Đổi tiền — Coin Change (s29–s34)

![Công thức DP đổi tiền](../assets/img-ttud-w08-09-dp-s30.png)

- **Trạng thái**: $\text{MinCoin}(i, x)$ = số đồng tiền ít nhất để đổi lượng $x$ bằng các mệnh giá $D_1, \dots, D_i$.
- **Cơ sở & truy hồi**:
  $$\text{MinCoin}(i, x) = \infty \ (x < 0), \quad \text{MinCoin}(i, 0) = 0, \quad \text{MinCoin}(0, x) = \infty \ (x > 0)$$
  $$\text{MinCoin}(i, x) = \min\big(1 + \text{MinCoin}(i, x - D_i), \; \text{MinCoin}(i - 1, x)\big)$$
- **Độ phức tạp**: **$O(n \cdot x)$**. Truy vết: $O(\max(n, x))$.
- **Lỗi in ấn trong slide gốc (s32)**: `if (mem[i][x] == -1) return mem[i][x];` — **đúng phải là `!= -1`**.

---

## 5. Dãy con tăng dài nhất — LIS (s35–s44)

![Công thức DP LIS](../assets/img-ttud-w08-09-dp-s38.png)

- **Trạng thái**: $\text{LIS}(i)$ = độ dài dãy con tăng chặt dài nhất **kết thúc tại $A[i]$**.
  $$\text{LIS}(i) = \max\Big(1, \; \max_{j < i,\ A[j] < A[i]} \{1 + \text{LIS}(j)\}\Big)$$
- **Độ phức tạp**: $O(n^2)$ (chạy tốt $n \le 10^4$). Cải tiến lên **$O(n \log n)$** bằng Segment Tree hoặc chặt nhị phân (s41).
- **Truy vết (s42–s44)**: Duyệt ngược `j` từ `i-1` về `1` giảm độ phức tạp truy vết từ $O(n^2)$ xuống $O(n)$.
- **Lỗi in ấn trong slide gốc**:
  - s37 ghi nhầm `LIS(1) = A[1]` (đúng là `1`).
  - s39 ghi `if (mem[i] == -1) return mem[i];` (**đúng phải là `!= -1`**).
  - s44 (`IterTrace`): vòng `while (!stk.empty())` nằm **bên trong** `for (int k = 0; k < ans; k++)` → **đúng phải đưa ra ngoài** vòng `for`.

---

## 6. Dãy con chung dài nhất — LCS (s45–s52)

![Công thức DP LCS](../assets/img-ttud-w08-09-dp-s46.png)

- **Trạng thái**: $\text{LCS}(i, j)$ = độ dài dãy con chung dài nhất của $X[1..i]$ và $Y[1..j]$.
- **Cơ sở**: $L(0, j) = L(i, 0) = 0$.
- **Truy hồi**:
  $$\text{LCS}(i, j) = \max \begin{cases} \text{LCS}(i, j-1) \\ \text{LCS}(i-1, j) \\ 1 + \text{LCS}(i-1, j-1) & \text{nếu } X[i] = Y[j] \end{cases}$$
- **Ví dụ (s45)**: $X = \text{"abcb"}$, $Y = \text{"bdcab"}$ → LCS = `"bcb"` (độ dài **3**).
- **Độ phức tạp**: **$O(n \cdot m)$**. Truy vết: **$O(n + m)$**.
- **Lưu ý cài đặt**: Xâu C++ đánh chỉ số 0 nên so sánh `X[i-1] == Y[j-1]`!

---

## 7. Quy hoạch động Bitmask — TSP (s53–s63)

- **Ý tưởng bitmask**: Biểu diễn tập con $S \subseteq \{0..n-1\}$ bằng số nguyên $0 \le S < 2^n$ (bit $j$ bật $\iff j \in S$).
  - Kiểm tra $j \in S$: `S & (1 << j)`
  - Thêm $j$ vào $S$: `S | (1 << j)`

![Công thức DP Bitmask TSP](../assets/img-ttud-w08-09-dp-s57.png)

- **Trạng thái**: $\text{TSP}(i, S)$ = chi phí nhỏ nhất để đi qua tất cả các đỉnh chưa thăm (ngoài $S$) từ đỉnh hiện tại $i$ rồi quay về đỉnh `0`.
- **Cơ sở**: $\text{TSP}(i, 2^n - 1) = C_{i, 0}$.
- **Truy hồi**:
  $$\text{TSP}(i, S) = \min_{j \notin S} \big\{ C_{i, j} + \text{TSP}(j, S \cup \{j\}) \big\}$$
  Gọi `TSP(0, 1)` (bắt đầu tại đỉnh `0`, $S = \{0\}$).
- **Độ phức tạp**: Số trạng thái $n \cdot 2^n$, mỗi trạng thái $O(n)$ → **$O(n^2 \cdot 2^n)$** (so với vét cạn $O(n!)$ chỉ chạy $n \le 11$, DP Bitmask chạy tốt **$n \le 20$**). Truy vết: $O(n^2)$.
- **Lỗi in ấn trong slide gốc (s58, s61)**:
  - Vòng lặp `for (int j = 1; j <= n; j++)` — **đúng phải là `j < n`** (vì đỉnh đánh số `0..n-1`!).
  - Hàm `Trace` ở s61 thiếu `return;` sau `cout << 0 << endl;` ở trường hợp cơ sở (sẽ chạy tiếp vào vòng `for`).
