# Chương 4b: Chia để trị & Giảm để trị

- **ID bài học**: `les-ttud-ch04b-dnc`
- **Nguồn**: `input-materials/thuat-toan-ung-dung/slide/week7_chap4-divide-and-conquer.pdf` (42 slide)
- **Tài nguyên slide đính kèm**: `img-ttud-w07-dnc-s08.png`, `s15.png`, `s34.png`, `s35.png`, `s36.png`, `s38.png`, `s39.png`, `s40.png`
- **Phương pháp trích xuất**: `direct_text` (kèm ảnh công thức gốc)

---

## 1. Sơ đồ chung & Định lý Thợ rút gọn (s4–s11)

- **3 bước**: **CHIA** (thành $a$ bài toán con cỡ $n/b$) → **XỬ LÝ** (đệ quy đến $n \le n_0$) → **KẾT HỢP** (tổng hợp lời giải).
- **Phương trình truy hồi**: $T(n) = aT(n/b) + D(n) + C(n)$.
- **Định lý Thợ rút gọn (Master Theorem, s11)**: Với $T(n) = aT(n/b) + n^k$ ($a \ge 1, b \ge 2$):
  $$T(n) = \begin{cases} O(n^{\log_b a}) & \text{nếu } a > b^k \\ O(n^k \log n) & \text{nếu } a = b^k \\ O(n^k) & \text{nếu } a < b^k \end{cases}$$
- Ví dụ: $T(n) = 2T(n/2) + n$ có $a=2, b=2, k=1 \implies a = b^k \implies O(n \log n)$.

---

## 2. Sắp xếp trộn (Merge Sort) — s12–s15

- Chia mảng làm 2 nửa `[p..q]` và `[q+1..r]`, đệ quy sắp xếp từng nửa, trộn bằng `Merge(A, p, q, r)` mất $O(r - p + 1)$.
- Truy hồi: $T(n) = 2T(n/2) + \Theta(n) \implies O(n \log n)$. Bộ nhớ phụ $O(n)$.

---

## 3. Đoạn con có tổng lớn nhất (Max Subarray) — s16–s19

- **Ý tưởng**: Đoạn tối ưu trong `[i..j]` nằm ở 1 trong 3 vị trí:
  1. Hoàn toàn bên trái `m = (i+j)/2` → `wL = SubSeqMax(i, m)`
  2. Hoàn toàn bên phải `m+1` → `wR = SubSeqMax(m+1, j)`
  3. Đi qua điểm giữa → `wM = MaxLeftMid(i, m) + MaxRightMid(m+1, j)`
- Kết quả: `max(wL, wR, wM)`.
- **Độ phức tạp**: $T(n) = 2T(n/2) + O(n) = O(n \log n)$ (so với vét cạn $O(n^3)$, tích lũy $O(n^2)$, và DP Kadane $O(n)$).
- **Lỗi tên hàm trong slide gốc (s18 vs s19)**: Slide 18 gọi `MaxLeft(i, m)` / `MaxRight(m+1, j)` nhưng Slide 19 định nghĩa `MaxLeftMid` / `MaxRightMid`.

---

## 4. Giảm để trị — Tìm kiếm nhị phân (s20–s30)

Chỉ giảm về **1 bài toán con** cỡ $n/2$: $T(n) = T(n/2) + O(1) \implies O(\log n)$.

1. **Tìm kiếm nhị phân trên mảng đã sắp xếp (s22–s23)**: Cơ sở `lo > hi` → `false`; so sánh `A[mid]` với `x`.
2. **Tìm kiếm nhị phân trên số nguyên (s24–s26)**: Với vị từ đơn điệu $P: \{0..n-1\} \to \{\text{T}, \text{F}\}$ ($P(i)=\text{T} \Rightarrow P(j)=\text{T}\ \forall j>i$), tìm chỉ số $j$ nhỏ nhất sao cho $P(j)=\text{T}$ trong $O(\log n \cdot f)$:
   ```text
   while (lo < hi) {
       mid = (lo + hi) / 2;
       if (P(mid)) hi = mid; else lo = mid + 1;
   }
   ```
   *(Cẩn thận vòng lặp vô hạn nếu tìm `max` mà không dùng `mid = (lo + hi + 1) / 2`!)*
3. **Tìm kiếm nhị phân trên số thực / Bisection (s27–s29)**: Dừng khi `hi - lo < EPS` (ví dụ `1e-10`). Độ phức tạp $O(\log((hi-lo)/\epsilon) \cdot f)$.
4. **Tìm kiếm nhị phân trên câu trả lời (s30)**: Khi khó tối ưu trực tiếp nhưng **dễ kiểm tra** tính khả thi của giá trị `x` bằng hàm `P(x)` đơn điệu.

---

## 5. Nhị phân hàm mũ (Binary Exponentiation) — s33–s37

- **Sai lầm hay gặp (s35)**: Gọi `pow(x, n/2) * pow(x, n/2)` mà không lưu vào biến → vẫn là $O(n)$!
- **Đúng (s36)**:
  - `n == 0` → `1`
  - `n` chẵn → `t = pow(x, n/2); return t * t;` ($T(n) = 1 + T(n/2)$)
  - `n` lẻ → `return x * pow(x, n - 1);` ($T(n) = 1 + 1 + T((n-1)/2)$)
- **Độ phức tạp**: **$O(\log n \cdot f)$** với $f$ là chi phí 1 phép nhân.
- **Tổng quát hóa (s37)**: Áp dụng cho mọi toán tử kết hợp: lũy thừa số thực, **nhân ma trận $A^n$**, lũy thừa đồng dư $x^n \bmod m$.

## 6. Xâu Fibonacci (s38–s41)

- Dãy xâu $G_n = G_{n-2} + G_{n-1}$ có độ dài $\text{len}(G_n) = \text{Fib}_n$ tăng rất nhanh (hàm mũ).
- **Bài toán**: Tìm ký tự thứ $i$ trong $G_n$ không cần sinh xâu.
- **Ý tưởng Chia để trị**: So sánh $i$ với $\text{Fib}_{n-2}$: nếu $i \le \text{Fib}_{n-2}$ → tìm trong $G_{n-2}$; ngược lại → tìm ký tự thứ $i - \text{Fib}_{n-2}$ trong $G_{n-1}$. Độ phức tạp **$O(n)$** thay vì $O(\text{Fib}_n)$.
