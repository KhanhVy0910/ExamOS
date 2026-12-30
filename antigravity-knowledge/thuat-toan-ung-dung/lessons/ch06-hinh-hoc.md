# Chương 6: Thuật toán Hình học (Computational Geometry)

- **ID bài học**: `les-ttud-ch06-geo`
- **Nguồn**: `input-materials/thuat-toan-ung-dung/slide/week13-chap6-geometry.pdf` (33 slide)
- **Tài nguyên slide đính kèm**: `img-ttud-w13-geo-s16.png`, `img-ttud-w13-geo-s27.png`
- **Phương pháp trích xuất**: `direct_text`

---

## 1. Các công thức hình học cơ bản (s5–s18)

- **Vector**: $\overrightarrow{AB} = (x_B - x_A,\ y_B - y_A)$.
- **3 điểm thẳng hàng** (tránh chia cho 0, s6):
  $$(x_A - x_B)(y_A - y_C) = (x_A - x_C)(y_A - y_B)$$
- **Tích vô hướng (Dot product, s7–s9)**:
  $$\overrightarrow{OA} \cdot \overrightarrow{OB} = x_a x_b + y_a y_b = |\overrightarrow{OA}||\overrightarrow{OB}|\cos\alpha$$
  - $> 0$: góc nhọn ($A, B$ cùng phía so với đường vuông góc với $OA$).
  - $= 0$: vuông góc.
  - $< 0$: góc tù (khác phía).
- **Tích có hướng (Cross product, s10–s12)**:
  $$\overrightarrow{OA} \times \overrightarrow{OB} = x_a y_b - y_a x_b = |\overrightarrow{OA}||\overrightarrow{OB}|\sin\alpha$$
  - $> 0$: rẽ trái (**CCW** — ngược chiều kim đồng hồ).
  - $= 0$: thẳng hàng.
  - $< 0$: rẽ phải (**CW** — cùng chiều kim đồng hồ).
  - $|\overrightarrow{OA} \times \overrightarrow{OB}| = 2 \cdot S_{\triangle OAB}$.
- **Phương trình đường thẳng qua $A, B$** ($ax + by + c = 0$, s13–s14):
  $$a = y_A - y_B, \qquad b = x_B - x_A, \qquad c = x_A y_B - y_A x_B$$
- **Khoảng cách từ điểm $P$ đến đường thẳng $l: ax+by+c=0$** (s15):
  $$\text{dist}(l, P) = \frac{|ax_P + by_P + c|}{\sqrt{a^2 + b^2}}$$
- **Giao nhau của 2 đoạn thẳng $AB$ và $CD$** (s16):
  $$(\overrightarrow{AB} \times \overrightarrow{AC})(\overrightarrow{AB} \times \overrightarrow{AD}) \le 0 \quad \text{và} \quad (\overrightarrow{CD} \times \overrightarrow{CA})(\overrightarrow{CD} \times \overrightarrow{CB}) \le 0$$
  *(Lưu ý trường hợp biên *(bổ sung)*: khi cả 4 điểm thẳng hàng, tích đều bằng 0 dù 2 đoạn có thể rời nhau → cần kiểm tra thêm bounding box giao nhau!)*
- **Giao điểm 2 đường thẳng** $a_1x + b_1y + c_1 = 0$ và $a_2x + b_2y + c_2 = 0$ (s16–s17):
  $$x_O = \frac{c_2 b_1 - c_1 b_2}{a_1 b_2 - a_2 b_1}, \qquad y_O = \frac{c_1 a_2 - c_2 a_1}{a_1 b_2 - a_2 b_1}$$
  *(Kiểm tra mẫu số $D = a_1 b_2 - a_2 b_1 \ne 0$ để tránh chia cho 0 khi song song/trùng nhau!)*
- **Diện tích đa giác đơn $P_0, P_1, \dots, P_{n-1}$** (s18):
  $$S = \frac{1}{2} \left| \sum_{i=1}^{n-2} \big(\overrightarrow{P_0 P_i} \times \overrightarrow{P_0 P_{i+1}}\big) \right|$$

---

## 2. Tìm bao lồi — Graham Scan (P.08.13.05, s19–s25)

- **Các bước**:
  1. Tìm điểm thấp nhất (nếu bằng $y$ thì chọn $x$ nhỏ nhất), đặt làm `P[0]`.
  2. Sắp xếp $P[1..n-1]$ theo góc cực tăng dần quanh `P[0]` bằng hàm `cmp`:
     - So sánh `cp = cross_product(P[0], A, B)`. Nếu `cp == 0` (cùng tia) thì điểm gần `P[0]` hơn đứng trước.
  3. Đưa `P[0]`, `P[1]` vào stack `C`.
  4. Với mỗi `P[i]` ($i = 2..n-1$):
     ```cpp
     while (C.size() > 1 && ccw(C[C.size()-2], C[C.size()-1], P[i]) <= 0)
         C.pop_back();
     C.push_back(P[i]);
     ```
- **Độ phức tạp**: **$O(n \log n)$** (chi phối bởi bước sắp xếp). Bộ nhớ $O(n)$.
- **Lỗi thường gặp**: Tràn số khi nhân tọa độ — luôn ép `1LL * xa * yb` (`long long`)!
- **Lưu ý nhỏ trong slide s20**: Câu cuối ghi *"cùng chiều kim đồng hồ"* — thực tế với `ccw <= 0` bị pop, thứ tự đỉnh `C[0], C[1], ...` trong `vector` đi **ngược chiều kim đồng hồ (CCW)** (khi pop ngược từ stack mới ra CW).

---

## 3. Kiểm tra điểm nằm trong đa giác lồi (P.08.13.06, s26–s32)

- **Điều kiện**: Đa giác lồi $P[0], \dots, P[n-1]$ sắp theo thứ tự CCW (hoặc CW).
- **Ý tưởng chặt nhị phân $O(\log n)$ mỗi truy vấn (s27–s29)**:
  1. Kiểm tra $T$ có nằm trong góc $\angle P[1] P[0] P[n-1]$ không:
     - `same_side(P[0], P[1], P[n-1], T)` và `same_side(P[0], P[n-1], P[1], T)`.
  2. Binary search tìm $l \in [1, n-2]$ ($r = l+1$) sao cho $T$ nằm trong rẻ quạt tam giác $\triangle P[0] P[l] P[r]$:
     - `if (same_side(P[0], P[mid], P[last], T)) l = mid; else r = mid;`
  3. Kiểm tra $T$ nằm cùng phía với $P[0]$ đối với cạnh $P[l] P[r]$: `same_side(P[l], P[r], P[0], T)`.
- **Độ phức tạp**: Xây bao lồi $O(n \log n)$, mỗi truy vấn điểm **$O(\log n)$**.
- **Lưu ý**: Đề bài P.08.13.06 hỏi thêm *"tập $P_1..P_n$ có tạo thành đa giác lồi không"* — cần kiểm tra `C.size() == n` (và không có 3 điểm thẳng hàng dư nếu yêu cầu lồi chặt).
