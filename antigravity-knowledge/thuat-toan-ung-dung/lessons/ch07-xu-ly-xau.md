# Chương 7: Thuật toán Xử lý xâu (String Matching)

- **ID bài học**: `les-ttud-ch07-string`
- **Nguồn**: `input-materials/thuat-toan-ung-dung/slide/week14-chap7-string-algorithms.pdf` (48 slide)
- **Phương pháp trích xuất**: `direct_text`

---

## 1. So sánh 3 thuật toán so khớp mẫu $P$ (độ dài $M$) trong văn bản $T$ (độ dài $N$)

| Thuật toán | Hướng đối sánh | Tiền xử lý | Độ phức tạp tìm kiếm | Bộ nhớ |
| --- | --- | --- | --- | --- |
| **Boyer–Moore** (bad-char) | Phải → trái | `last[c]` — $O(M + |\Sigma|)$ | Thực tế rất nhanh; xấu nhất $O(NM)$ | $O(|\Sigma|)$ |
| **Rabin–Karp** | Băm trượt (*rolling hash*) | Hash $P, T[0..M-1]$ — $O(M)$ | TB $O(N + M)$; xấu nhất $O(NM)$ | $O(1)$ |
| **KMP** | Trái → phải | Mảng $\pi[1..M]$ — $O(M)$ | **Luôn đảm bảo $O(N + M)$** | $O(M)$ |

---

## 2. Thuật toán Boyer–Moore (s5–s15)

- **Ý tưởng**: Trượt mẫu $P$ từ trái sang phải, nhưng **đối sánh từ phải sang trái** (`j = M-1` về `0`).
- **Tiền xử lý**: `last[x]` = vị trí **bên phải nhất** của ký tự `x` trong $P$ (hoặc **`-1`** nếu `x` không xuất hiện trong $P$).
- **Quy tắc dịch khi không khớp tại vị trí `j`** với ký tự tồi `x = T[s + j]`:
  $$s \leftarrow s + \max\{j - \text{last}[x],\ 1\}$$
- **Ví dụ trong slide (s8)**: $P = \text{"acba"}$ (chỉ số 1-based trong slide: `last[a]=4, last[b]=3, last[c]=2`).
- **Lỗi in ấn trong slide gốc (s15)**:
  - `computeLast` khởi tạo `last[c] = 0` và kiểm tra `if last[p[i]] == 0` → không phân biệt được ký tự nằm ở **chỉ số 0** với ký tự **không có trong $P$**! **Đúng phải khởi tạo `last[c] = -1`** và kiểm tra `if last[p[i]] == -1`.
  - Vòng lặp `for i = k-1 downto i >= 0` (cú pháp đúng: `for i = k-1 downto 0`).

---

## 3. Thuật toán Rabin–Karp (s16–s18)

- **Ý tưởng**: Chuyển xâu thành số nguyên hệ cơ số $d$ (ví dụ $d = 256$) lấy đồng dư modulo $Q$ (số nguyên tố lớn để giảm va chạm).
  $$p = \big(P[1] d^{M-1} + P[2] d^{M-2} + \dots + P[M] d^0\big) \bmod Q$$
- **Rolling hash (lược đồ Horner)**:
  $$T_{s+1} = \Big((T_s - T[s+1] \cdot d^{M-1}) \cdot d + T[s+M+1]\Big) \bmod Q$$
- **Xử lý va chạm hash**:
  - `codeP != codeT` $\implies$ chắc chắn khác nhau (bỏ qua ngay trong $O(1)$).
  - `codeP == codeT` $\implies$ **bắt buộc đối sánh từng ký tự** để loại trừ *spurious hit* (va chạm giả).
- **Lỗi thường gặp / lưu ý trong slide s18**:
  - Tính `e = d^(M-1) % Q` (nếu không lấy `% Q` ngay trong vòng lặp sẽ tràn số!).
  - Trong C++, phép `(codeT - t) % Q` có thể ra **số âm** → luôn viết **`((codeT - t) % Q + Q) % Q`**.
  - Khi `s == N - M`, truy cập `T[s + M]` bị vượt biên chuỗi → chỉ cập nhật `codeT` khi `s < N - M`.

---

## 4. Thuật toán Knuth–Morris–Pratt — KMP (s19–s47)

- **Định nghĩa hàm tiền tố $\pi[q]$** (1-based, s21): độ dài của **tiền tố dài nhất cũng đồng thời là hậu tố ngặt** (*proper prefix = suffix*) của $P[1..q]$.
- **Ví dụ trong slide (s21)**: `P = "abababca"`
  | $q$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | $P[q]$ | `a` | `b` | `a` | `b` | `a` | `b` | `c` | `a` |
  | $\pi[q]$ | `0` | `0` | `1` | `2` | `3` | `4` | `0` | `1` |
- **Mã giả (s22–s23)**:
  ```text
  computePI(P):
      pi[1] = 0; k = 0;
      for q = 2 to M do {
          while k > 0 && P[k+1] != P[q] do k = pi[k];
          if P[k+1] == P[q] then k = k + 1;
          pi[q] = k;
      }

  kmp(P, T):
      q = 0;
      for i = 1 to N do {
          while q > 0 && P[q+1] != T[i] do q = pi[q];
          if P[q+1] == T[i] then q = q + 1;
          if q == M then {
              output(i - M + 1);
              q = pi[q]; // tiếp tục tìm các lần xuất hiện chồng lấn!
          }
      }
  ```
- **Chứng minh độ phức tạp $O(N + M)$**: Biến `k` (trong `computePI`) và `q` (trong `kmp`) chỉ tăng tối đa 1 ở mỗi vòng `for`, và mỗi bước lặp `while` giảm chúng ít nhất 1 nhưng luôn $\ge 0$ → tổng số bước `while` không vượt quá $M$ (tiền xử lý) và $N$ (tìm kiếm).
- **Trường hợp đặc biệt**: Sau khi tìm thấy `q == M`, gán **`q = pi[q]`** (KHÔNG gán `q = 0`!) để không bỏ sót các mẫu chồng lấn (ví dụ tìm `"aa"` trong `"aaa"` phải ra 2 lần!).
