# Chương 2: Cấu trúc dữ liệu & kỹ thuật nâng cao

- **ID bài học**: `les-ttud-ch02`
- **Nguồn**:
  - `input-materials/thuat-toan-ung-dung/slide/week2-chap2-advanced-data-structures.pdf` (15 slide)
  - `input-materials/thuat-toan-ung-dung/slide/week3-chap2-advanced-data-structures.pdf` (21 slide)
- **Phương pháp trích xuất**: `direct_text`

---

## 1. Mảng cộng dồn (Prefix Sum) — Tuần 2 (s5–s9)

### 1.1 Mảng cộng dồn 1D (P.02.02.01)
- **Bài toán**: Cho dãy $a_1, \dots, a_n$ và $Q$ truy vấn $(i, j)$ tính $\sum_{k=i}^{j} a_k$.
- **Cách trực tiếp**: $O(n)$ mỗi truy vấn → tổng $O(Qn)$.
- **Ý tưởng cộng dồn**: $S_0 = 0$, $S_k = S_{k-1} + a_k$ với $k = 1 \dots n$.
  $$\text{sum}(i, j) = S_j - S_{i-1}$$
- **Độ phức tạp**: Tiền xử lý $O(n)$, mỗi truy vấn $O(1)$ → tổng **$O(n + Q)$**. Bộ nhớ $O(n)$.

### 1.2 Mảng cộng dồn 2D (P.02.02.02)
- **Định nghĩa**: $S[0, j] = S[i, 0] = 0$, và với $1 \le i \le n, 1 \le j \le m$:
  $$S[i, j] = S[i-1, j] + S[i, j-1] - S[i-1, j-1] + a[i, j]$$
- **Truy vấn hình chữ nhật $(a, b) \to (c, d)$**:
  $$\text{query}(a, b, c, d) = S[c, d] - S[c, b-1] - S[a-1, d] + S[a-1, b-1]$$
- **Độ phức tạp**: Tiền xử lý $O(nm)$, mỗi truy vấn $O(1)$.
- **Lỗi in ấn trong slide gốc (W2 s7)**: Vòng trong ghi `for j = 1 to n` — **đúng phải là `for j = 1 to m`**.
- **Lưu ý / Pitfall**: Dùng kiểu `long long` cho $S$ vì tổng dễ vượt `int`. Đánh chỉ số từ `1` để tránh truy cập chỉ số âm `i-1`, `b-1`.

---

## 2. Kỹ thuật 2 con trỏ (Two Pointers) — Tuần 2 (s10–s14)

### 2.1 Hai con trỏ ngược chiều (P.02.02.03)
- **Bài toán**: Cho dãy **đã sắp tăng dần** $a[1..n]$ (đôi một khác nhau) và giá trị $Q$. Đếm số cặp $(i, j)$ ($i < j$) sao cho $a[i] + a[j] = Q$.
- **Mã giả (slide 12)**:
  ```text
  res = 0; i = 1; j = n;
  while i < j do {
      if a[i] + a[j] == Q then { res = res + 1; i = i + 1; j = j - 1; }
      else if a[i] + a[j] < Q then i = i + 1;
      else j = j - 1;
  }
  ```
- **Độ phức tạp**: $O(n)$ (hoặc $O(n \log n)$ nếu dãy chưa sắp xếp). Bộ nhớ $O(1)$.
- **Lưu ý trường hợp đặc biệt**: Nếu dãy có phần tử **trùng lặp**, không thể tăng `i` và giảm `j` đồng thời đơn giản như trên mà phải đếm tần suất hai đầu!

### 2.2 Hai con trỏ cùng chiều / Sliding Window (P.02.02.04)
- **Bài toán**: Cho dãy **không âm** $a[1..n]$ và $Q$. Tìm độ dài dãy con liên tiếp dài nhất có tổng $\le Q$.
- **Mã giả (slide 14)**:
  ```text
  res = 0; S = 0; L = 1;
  for R = 1 to n do {
      S = S + a[R];
      while S > Q do { S = S - a[L]; L = L + 1; }
      res = max(res, R - L + 1);
  }
  ```
- **Độ phức tạp**: $O(n)$ (mỗi con trỏ `L`, `R` chỉ tăng tối đa $n$ lần).
- **Điều kiện áp dụng / Lỗi thường gặp**: **Bắt buộc $a[i] \ge 0$** (để khi tăng `R` tổng không giảm, khi tăng `L` tổng không tăng). Nếu có số âm, kỹ thuật 2 con trỏ **sai**. Với $Q < 0$ hoặc phần tử $a[R] > Q$, vòng `while` có thể đưa `L = R + 1` → độ dài `R - L + 1 = 0` (vẫn an toàn).

---

## 3. Range Minimum Query — RMQ (Sparse Table) — Tuần 3 (s5–s10)

- **Bài toán (P.02.03.01)**: Cho mảng tĩnh $a_0, \dots, a_{N-1}$ và $K$ truy vấn $\text{RMQ}(i, j)$ trả về **chỉ số** phần tử nhỏ nhất trong $a[i..j]$.
- **Định nghĩa bảng thưa**: $M[i, j]$ là **chỉ số** phần tử nhỏ nhất trong đoạn bắt đầu tại $j$ có độ dài $2^i$.
- **Cơ sở & truy hồi**:
  - $M[0, j] = j$ với $j = 0, \dots, N-1$.
  - $M[i, j] = \arg\min(a[M[i-1, j]], \; a[M[i-1, j + 2^{i-1}]])$.
- **Truy vấn $O(1)$**: Đặt $k = \lfloor \log_2(j - i + 1) \rfloor$:
  $$\text{RMQ}(i, j) = \arg\min\big(a[M[k, i]], \; a[M[k, j - 2^k + 1]]\big)$$
  Hai đoạn dài $2^k$ có thể chồng lấn, nhưng phép `min` mang tính lũy đẳng (*idempotent*) nên vẫn đúng tuyệt đối!
- **Ví dụ trong slide (s7, s10)**: `a = [2,4,6,1,6,8,7,3,3,5,8,9,1,2,6,4]`. Truy vấn `RMQ(4, 14)`: $k = \lfloor \log_2(11) \rfloor = 3$; $M[3, 4] = 7$ ($a[7]=3$), $M[3, 7] = 12$ ($a[12]=1$) → kết quả **12**.
- **Độ phức tạp**: Tiền xử lý $O(N \log N)$, mỗi truy vấn $O(1)$, bộ nhớ $O(N \log N)$.
- **Lỗi in ấn trong slide gốc (W3 s9)**: Vòng lặp ngoài ghi `for (j = 0; 2^j <= N; j++)` — **đúng phải bắt đầu từ `j = 1`** (tránh truy cập `M[-1, i]`).
- **Hạn chế**: Chỉ dùng cho mảng **không thay đổi**; nếu có thao tác `update` phải dùng Segment Tree.

---

## 4. Cây phân đoạn (Segment Tree) — Tuần 3 (s11–s20)

- **Bài toán (P.02.03.02)**: Trên dãy $a_1..a_n$, hỗ trợ: `update i v` ($a_i = v$) và `get-max i j` ($\max_{i \le k \le j} a_k$).
- **Cấu trúc**: Cây nhị phân đầy đủ; nút `id` quản lý đoạn `[L, R]`:
  - Gốc: `id = 1`, đoạn `[1, N]`.
  - Con trái: `2*id` quản lý `[L, m]`, con phải: `2*id + 1` quản lý `[m+1, R]` với $m = \lfloor (L+R)/2 \rfloor$.
- **Số nút tối đa (s17)**: Với $k = \lceil \log_2 N \rceil$, tổng số nút $\le 2^{k+1} - 1 < 4N$ → khai báo mảng kích thước **`4 * N`**.
- **Mã giả (s15–s16)**:
  ```text
  GetMaxFromNode(id, L, R, i, j):
      if i > R or j < L then return -INF
      if i <= L and j >= R then return maxVal[id]
      m = (L + R) / 2
      return max(GetMaxFromNode(2*id, L, m, i, j),
                 GetMaxFromNode(2*id+1, m+1, R, i, j))

  UpdateFromNode(id, L, R, index, value):
      if index < L or index > R then return
      if L == R then { maxVal[id] = value; return }
      m = (L + R) / 2
      UpdateFromNode(2*id, L, m, index, value)
      UpdateFromNode(2*id+1, m+1, R, index, value)
      maxVal[id] = max(maxVal[2*id], maxVal[2*id+1])
  ```
- **Chứng minh độ phức tạp (s18–s20)**:
  - `GetMax(i, j)`: Tại mỗi mức của cây, có tối đa 2 đoạn `[L, R]` giao một phần (overlap) với `[i, j]` → mỗi mức thăm tối đa 4 nút con → $4 \cdot O(\log N) = O(\log N)$.
  - `Update(i, v)`: Mỗi mức chỉ đi vào đúng 1 nhánh chứa `index` → $O(\log N)$.
- **Lỗi thường gặp**: Quên cấp phát `4*N` gây tràn mảng; dùng `0` thay vì `-INF` khi mảng có số âm; quên hàm `build` ban đầu.
