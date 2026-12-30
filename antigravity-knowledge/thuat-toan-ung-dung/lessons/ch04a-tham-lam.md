# Chương 4a: Thuật toán Tham lam (Greedy)

- **ID bài học**: `les-ttud-ch04a-greedy`
- **Nguồn**: `input-materials/thuat-toan-ung-dung/slide/week6_chap4-greedy.pdf` (38 slide)
- **Tài nguyên slide đính kèm**: `img-ttud-w06-greedy-s08.png`, `img-ttud-w06-greedy-s22.png`, `img-ttud-w06-greedy-s29.png` (và các slide chứng minh `s17`, `s18`, `s34`, `s36`, `s37`)
- **Phương pháp trích xuất**: `mixed` (text + visual read công thức trên slide s08, s22, s29)

---

## 1. Sơ đồ chung & phương pháp chứng minh (s4–s12)

- **Ý tưởng**: Tại mỗi bước chọn ngay ứng cử viên triển vọng nhất theo thông tin cục bộ, **không quay lui / không xét lại** quyết định đã chọn.
- **Đặc điểm**: Dễ đề xuất, chạy nhanh, nhưng **thường KHÔNG đảm bảo tối ưu** trừ khi chứng minh được tính tối ưu.
- **Sơ đồ tổng quát (slide 8)**:

![Sơ đồ thuật toán Tham lam](../assets/img-ttud-w06-greedy-s08.png)

```text
S = ∅
while (C ≠ ∅) && (Solution(S) == false) {
    x = Select(C)
    C = C \ {x}
    if (Feasible(S ∪ {x}) == true)
        S = S ∪ {x}
}
if (Solution(S) == true) return S
```

- **Chứng minh sai**: Chỉ cần **1 phản ví dụ**.
- **Chứng minh đúng — Lập luận biến đổi (Exchange Argument, s10–s12)**:
  - *Phản chứng*: Giả sử $A(I)$ không tối ưu; chọn lời giải tối ưu $O$ giống $A(I)$ nhiều nhất; xây dựng phép biến đổi $\varphi: O \to O'$ sao cho $O'$ vẫn tối ưu nhưng giống $A(I)$ hơn $O$ → mâu thuẫn.
  - *Trực tiếp*: Biến đổi liên tiếp $O \to O' \to O'' \to \dots \to A(I)$ đều tối ưu.
- **Lưu ý lỗi in ấn trong slide gốc (s5)**: Kruskal ghi "sắp xếp cạnh theo trọng số *giảm dần*" — **đúng phải là tăng dần** (không giảm) để tìm cây khung nhỏ nhất (MST).

---

## 2. Bài toán đổi tiền (Coin Change) — s14–s20

- **Phát biểu**: Với mệnh giá `1, 5, 10, 25, 100` xu, đổi lượng tiền $x$ bằng ít đồng tiền nhất.
- **Thuật toán Người Thu Ngân**: Mỗi bước chọn đồng tiền mệnh giá lớn nhất không vượt quá số tiền còn lại.
- **Tính tối ưu (s17–s19)**: Đúng với bộ `{1, 5, 10, 25, 100}` (chứng minh quy nạp dựa trên 4 bổ đề: số đồng 1 xu $\le 4$, 5 xu $\le 1$, 25 xu $\le 3$, số đồng 5 xu + 10 xu $\le 2$).
- **Phản ví dụ khi đổi bộ mệnh giá (s20)**:
  - Tem Hoa Kỳ `{1, 10, 21, 34, 70, 100, 350, 1225, 1500}`, $x = 140$: Tham lam ra `100+34+6×1` (**8 đồng**), tối ưu là `70+70` (**2 đồng**).
  - Bộ `{7, 8, 9}`, $x = 15$: Tham lam chọn `9` rồi bế tắc; tối ưu là `7+8`.
  - → Với mệnh giá bất kỳ phải dùng **Quy hoạch động** (xem [ch04c-quy-hoach-dong.md](ch04c-quy-hoach-dong.md)).

---

## 3. Bài toán cái túi 0/1 (Knapsack) — s22–s30

![Phát biểu bài toán cái túi](../assets/img-ttud-w06-greedy-s22.png)

Cho $n$ đồ vật $(W_i, C_i)$ và sức chứa $b$, tìm $I \subset \{1..n\}$ thỏa:
$$\sum_{i \in I} W_i \le b, \qquad \sum_{i \in I} C_i \to \max$$

| Chiến lược | Quy tắc chọn | Phản ví dụ trong slide | Kết quả Greedy vs OPT |
| --- | --- | --- | --- |
| `Greedy1` (s23–24) | Giảm dần giá trị $C_i$ | $b=19$; `(14,20), (6,16), (10,8)` | `{1}` = 20 vs `{2,3}` = **24** |
| `Greedy2` (s25–26) | Tăng dần trọng lượng $W_i$ | $b=11$; `(5,10), (6,16), (10,28)` | `{1,2}` = 26 vs `{3}` = **28** |
| `Greedy3` (s27–28) | Giảm dần tỷ lệ $C_i / W_i$ | $b \ge 2$; `(1,10), (b,10b-1)` | `{1}` = 10 vs `{2}` = **$10b-1$** |
| `Greedy4` (s29–30) | Lấy $\max(I_1, I_2, I_3)$ | $b=11$; `(4,9), (5,10), (6,18), (10,27)` | 27 vs `{2,3}` = **28** |

**Định lý xấp xỉ cho `Greedy4` (slide 29)**:

![Định lý xấp xỉ Greedy4](../assets/img-ttud-w06-greedy-s29.png)

$$\sum_{i \in I_4} C_i \ge \frac{1}{2} \cdot \text{OPT}$$

*(Tức `Greedy4` tuy không tối ưu tuyệt đối nhưng luôn đảm bảo ít nhất 50% giá trị tối ưu!)*

---

## 4. Tập đoạn thẳng không giao nhau (Interval Scheduling) — s32–s37

- **Phát biểu**: $n$ công việc, mỗi việc $j$ có đoạn $[s_j, f_j]$. Tìm tập con nhiều nhất các công việc đôi một không chồng lấn.
- **So sánh 4 chiến lược (s33–s34)**:
  1. Bắt đầu sớm ($s_j$ tăng) → **SAI** (1 việc rất dài bắt đầu sớm chặn nhiều việc ngắn).
  2. Ngắn hơn ($f_j - s_j$ tăng) → **SAI** (1 việc ngắn nằm vắt ngang 2 việc dài).
  3. Ít mâu thuẫn ($c_j$ tăng / slide ghi "nhiều mâu thuẫn" cũng sai!) → **SAI**.
  4. **Kết thúc sớm ($f_j$ tăng)** → **ĐÚNG / TỐI ƯU**!
- **Thuật toán**: Sắp xếp các đoạn theo **$f_j$ tăng dần**, chọn lần lượt đoạn có $s_j \ge$ `last_finish`.
- **Độ phức tạp**: **$O(n \log n)$** (chi phí sắp xếp). Bộ nhớ $O(n)$ (hoặc $O(1)$ ngoài input).
- **Ý tưởng chứng minh tối ưu (Exchange Argument, s36–s37)**: Gọi lời giải tham lam là $\{i_1, \dots, i_k\}$ và lời giải tối ưu trùng tiền tố dài nhất là $\{j_1, \dots, j_m\}$ với $i_1=j_1, \dots, i_r=j_r$. Vì chọn kết thúc sớm nên $f_{i_{r+1}} \le f_{j_{r+1}}$, do đó thay $j_{r+1}$ bằng $i_{r+1}$ không xung đột với $j_{r+2}$ → thu được lời giải tối ưu mới giống tham lam hơn → mâu thuẫn!
