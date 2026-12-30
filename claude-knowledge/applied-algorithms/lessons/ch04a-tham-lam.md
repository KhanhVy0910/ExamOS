# Chương 4a: Thuật toán Tham lam (Greedy)

- **Nguồn gốc**: `week6_chap4-greedy.pdf` (38 slide)
- **Phạm vi**: Sơ đồ chung Tham lam, phương pháp chứng minh đúng (Exchange Argument) & sai (phản ví dụ), Đổi tiền (Coin Change), Cái túi 0/1 (Knapsack `Greedy1..4` và xấp xỉ 1/2), Tập đoạn thẳng không giao nhau (Interval Scheduling).

---

## 1. Tổng quan & Mục tiêu học

Thuật toán **Tham lam** (*Greedy*) xây dựng lời giải theo từng bước: tại mỗi bước chọn ngay ứng cử viên có vẻ **tốt nhất theo thông tin cục bộ**, và **không bao giờ quay lại sửa quyết định đã chọn**.

- **Ưu điểm**: Ý tưởng trực quan, cài đặt ngắn gọn, chạy nhanh (thường $O(n \log n)$ do bước sắp xếp).
- **Nhược điểm chí mạng**: **Rất dễ sai!** Tham lam thường *không* đảm bảo tối ưu trừ khi bạn **chứng minh được** bằng toán học.

**Sau chương này, bạn cần nắm:**
1. Sơ đồ chung của thuật toán Tham lam (`Solution`, `Select`, `Feasible`).
2. Cách bác bỏ một thuật toán tham lam sai bằng **phản ví dụ** và chứng minh đúng bằng **Lập luận biến đổi** (*Exchange Argument*).
3. Khi nào Tham lam **đúng** và khi nào **sai** ở 3 bài toán kinh điển: Đổi tiền, Cái túi 0/1, và Chọn tập đoạn thẳng không giao nhau.

---

## 2. Lý thuyết cốt lõi & Giải thích trực quan

### 2.1 Sơ đồ chung & Cách chứng minh tính tối ưu (s4–s12)

Khởi đầu từ lời giải rỗng $S = \emptyset$ và tập ứng cử viên $C$:
- `Select(C)`: chọn ứng cử viên triển vọng nhất hiện tại.
- `Feasible(S ∪ {x})`: kiểm tra xem thêm `x` có vi phạm ràng buộc hay không.
- `Solution(S)`: kiểm tra xem $S$ đã là lời giải đầy đủ chưa.

**Cách chứng minh SAI**: Chỉ cần đưa ra **1 phản ví dụ** cụ thể mà kết quả tham lam kém hơn (hoặc không tìm được) lời giải tối ưu.

**Cách chứng minh ĐÚNG — Lập luận biến đổi (Exchange Argument, s10–s12)**:
Gọi $A(I)$ là lời giải do thuật toán tham lam sinh ra, $O$ là một lời giải tối ưu. Ta thiết kế một phép biến đổi $\varphi: O \to O'$ sao cho:
1. $O'$ vẫn hợp lệ và **tốt không kém** $O$ (nên $O'$ cũng là lời giải tối ưu).
2. $O'$ **giống $A(I)$ nhiều hơn** $O$.

Có 2 cách kết thúc lập luận:
- *Phản chứng (s11)*: Chọn $O$ là lời giải tối ưu giống $A(I)$ nhất. Nếu $A(I) \ne O$, áp dụng $\varphi$ thu được $O'$ tối ưu mà giống $A(I)$ hơn $O$ → **mâu thuẫn**.
- *Trực tiếp (s12)*: Biến đổi liên tiếp $O \to O' \to O'' \to \dots \to A(I)$, mọi bước đều giữ nguyên tính tối ưu → $A(I)$ tối ưu.

*(Một số bài toán tham lam kinh điển khác nhắc ở s5: Cây khung nhỏ nhất Prim & Kruskal, Đường đi ngắn nhất Dijkstra, Mã hóa Huffman.)*

### 2.2 Bài toán đổi tiền — Coin Change (s14–s20)

- **Phát biểu**: Với bộ mệnh giá `{1, 5, 10, 25, 100}` xu, đổi số tiền $x$ bằng ít đồng tiền nhất.
- **Thuật toán Người Thu Ngân (NTN)**: Ở mỗi bước, lấy đồng tiền mệnh giá **lớn nhất $\le$ số tiền còn lại**.
- **Vì sao đúng với `{1, 5, 10, 25, 100}`? (4 bổ đề, s17–s19)**:
  1. **Bổ đề 1**: Số đồng `1` xu $\le 4$ (nếu có 5 đồng, thay bằng 1 đồng `5`).
  2. **Bổ đề 2**: Số đồng `5` xu $\le 1$ (nếu có 2 đồng, thay bằng 1 đồng `10`).
  3. **Bổ đề 3**: Số đồng `25` xu $\le 3$ (nếu có 4 đồng, thay bằng 1 đồng `100`).
  4. **Bổ đề 4**: Tổng số đồng `5` và `10` xu $\le 2$ (nếu có 3 đồng `10` → thay bằng `25 + 5`; nếu có 2 đồng `10` + 1 đồng `5` → thay bằng 1 đồng `25`).
  Từ 4 bổ đề trên, nếu $c_k \le x < c_{k+1}$, chỉ dùng các đồng $c_1, \dots, c_{k-1}$ **không bao giờ** đổi được tới $c_k$ mà vẫn tối ưu (ví dụ: không thể tạo $\ge 25$ xu chỉ từ `1, 5, 10` vì tối đa chỉ có $4\cdot 1 + 2\cdot 10 = 24 < 25$!). Do đó mọi lời giải tối ưu đều bắt buộc chứa $c_k$, quy nạp cho $x - c_k$ → **NTN tối ưu**.
- **Cảnh báo**: Với bộ mệnh giá **bất kỳ**, NTN **SAI**!
  - Tem Hoa Kỳ `{1, 10, 21, 34, 70, 100, 350, 1225, 1500}`, $x = 140$: NTN chọn `100 + 34 + 6×1` (**8 đồng**), tối ưu là `70 + 70` (**2 đồng**).
  - Bộ `{1, 5, 7}` (câu hỏi mở ở s5), $x = 10$: NTN chọn `7 + 1 + 1 + 1` (4 đồng), tối ưu là `5 + 5` (2 đồng).
  - Bộ `{7, 8, 9}`, $x = 15$: NTN chọn `9` rồi **bế tắc** (còn `6`), trong khi tối ưu là `7 + 8`.
  → Với mệnh giá tổng quát phải dùng **Quy hoạch động** (xem Chương 4c).

### 2.3 Bài toán cái túi 0/1 — Knapsack (s22–s30)

Cho $n$ đồ vật $(W_i, C_i)$ và túi tải trọng $b$. Tìm tập $I \subseteq \{1 \dots n\}$ sao cho $\sum_{i \in I} W_i \le b$ và $\sum_{i \in I} C_i \to \max$.

Xét 4 chiến lược tham lam:
- `Greedy1`: Xếp giảm dần **giá trị** $C_i$ → **SAI** (một vật đắt nhưng quá nặng chặn mất nhiều vật vừa tiền cộng lại cao hơn).
- `Greedy2`: Xếp tăng dần **trọng lượng** $W_i$ → **SAI** (nhét đầy các vật nhẹ nhưng rẻ tiền, bỏ lỡ vật nặng rất có giá trị).
- `Greedy3`: Xếp giảm dần **mật độ giá trị** $C_i / W_i$ → **SAI** (một vật nhẹ có mật độ cao làm túi thừa chỗ không đủ nhét vật lớn giá trị cao hơn).
- `Greedy4`: Chạy cả 3 chiến lược trên và chọn lời giải tốt nhất $I_4 = \arg\max(C(I_1), C(I_2), C(I_3))$ → **Vẫn KHÔNG tối ưu tuyệt đối**, NHƯNG có **định lý đảm bảo xấp xỉ $\frac{1}{2}$** (slide 29):
  $$\sum_{i \in I_4} C_i \ge \frac{1}{2} \cdot \text{OPT}$$
  *(Lưu ý: với bài toán cái túi **phân số** — được phép cắt nhỏ đồ vật — thì `Greedy3` lại là **tối ưu tuyệt đối**!)*

### 2.4 Tập đoạn thẳng không giao nhau — Interval Scheduling (s32–s37)

- **Phát biểu**: Có $n$ công việc, việc $j$ diễn ra trong đoạn $[s_j, f_j]$. Tìm tập con có **nhiều công việc nhất** đôi một không chồng lấn.
- **So sánh 4 ý tưởng tham lam (s33–s34)**:
  1. Bắt đầu sớm ($s_j$ tăng dần) → **SAI** (một việc bắt đầu sớm nhất nhưng kéo dài suốt ngày sẽ chặn tất cả các việc ngắn bên trong).
  2. Ngắn hơn ($f_j - s_j$ tăng dần) → **SAI** (một việc ngắn nằm vắt ngang ranh giới giữa 2 việc dài sẽ chặn cả 2 việc đó).
  3. Theo số mâu thuẫn $c_j$ → **SAI**, dù xét nhiều mâu thuẫn trước (như chữ trên slide) hay ít mâu thuẫn trước. Hình ở s34 là phản ví dụ của "**ít** mâu thuẫn trước": việc ở giữa chỉ vướng 2 việc nên được chọn đầu tiên, cuối cùng chỉ chọn được 3 việc trong khi tối ưu là 4.
  4. **Kết thúc sớm ($f_j$ tăng dần)** → **ĐÚNG / TỐI ƯU TUYỆT ĐỐI**!
- **Trực giác vì sao "kết thúc sớm" luôn thắng**: Chọn việc kết thúc càng sớm thì **phần thời gian còn lại càng lớn**, tạo nhiều cơ hội nhất cho các việc tiếp theo!
- **Chứng minh Exchange Argument (s36–s37)**:
  - Gọi lời giải tham lam là $\{i_1, i_2, \dots, i_k\}$ và lời giải tối ưu trùng tiền tố dài nhất với tham lam là $\{j_1, j_2, \dots, j_m\}$ sao cho $i_1 = j_1, \dots, i_r = j_r$ ($r$ lớn nhất).
  - Vì tham lam luôn chọn việc hợp lệ kết thúc sớm nhất nên:
    $$f_{i_{r+1}} \le f_{j_{r+1}} \le s_{j_{r+2}}$$
  - Do đó có thể **thay thế $j_{r+1}$ bằng $i_{r+1}$** mà vẫn không xung đột với các việc phía sau $j_{r+2}, \dots, j_m$.
  - Ta thu được lời giải tối ưu mới có cùng số lượng $m$ công việc nhưng trùng với tham lam $r + 1$ phần tử đầu → **mâu thuẫn** với giả thiết $r$ lớn nhất!

---

## 3. Các bước thực hiện & Code C++ mẫu sạch

### 3.1 Sơ đồ chung Tham lam (Mã giả, s8)

```text
S = ∅
while (C ≠ ∅) and (Solution(S) == false) do {
    x = Select(C)
    C = C \ {x}
    if Feasible(S ∪ {x}) == true then
        S = S ∪ {x}
}
if Solution(S) == true then return S
else return "Không có lời giải"
```

### 3.2 Interval Scheduling — Kết thúc sớm xét trước ($O(n \log n)$)

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Job {
    int s, f; // Thời gian bắt đầu và kết thúc
};

int intervalScheduling(vector<Job>& jobs) {
    // Sắp xếp TĂNG DẦN theo thời gian kết thúc f
    sort(jobs.begin(), jobs.end(), [](const Job& a, const Job& b) {
        if (a.f != b.f) return a.f < b.f;
        return a.s < b.s;
    });

    int count = 0;
    int lastFinish = INT_MIN; // Xử lý an toàn cả khi thời gian bắt đầu âm hoặc bằng 0
    for (const auto& j : jobs) {
        if (j.s >= lastFinish) { // Đổi thành > nếu đề cấm chạm biên [a, b] và [b, c]
            count++;
            lastFinish = j.f;
        }
    }
    return count;
}
```

### 3.3 Đổi tiền Người Thu Ngân (chỉ dùng cho bộ mệnh giá chính tắc!)

```cpp
// Chỉ tối ưu cho bộ mệnh giá như {100, 25, 10, 5, 1}
vector<pair<int, int>> greedyCoinChange(int x, const vector<int>& coinsDesc) {
    vector<pair<int, int>> res;
    for (int c : coinsDesc) {
        if (x >= c) {
            int cnt = x / c; // Thay vì trừ từng đồng (nhanh hơn khi x lớn)
            res.push_back({c, cnt});
            x %= c;
        }
    }
    return res; // Nếu x > 0 sau vòng lặp -> không đổi được bằng tham lam
}
```

---

### 3.4 Bốn chiến lược tham lam cho cái túi (W6 s23–s30)

```cpp
// Xếp lần lượt theo thứ tự ord, vật nào còn vừa thì lấy
long long packInOrder(const vector<int>& ord, const vector<long long>& W,
                      const vector<long long>& C, long long b) {
    long long used = 0, val = 0;
    for (int i : ord)
        if (used + W[i] <= b) { used += W[i]; val += C[i]; }
    return val;
}

// Trả về {Greedy1, Greedy2, Greedy3, Greedy4}; hoà thì giữ thứ tự chỉ số nhỏ trước
vector<long long> knapsackGreedy(const vector<long long>& W, const vector<long long>& C, long long b) {
    int n = W.size();
    vector<int> id(n);
    iota(id.begin(), id.end(), 0);
    vector<long long> g;
    auto run = [&](auto cmp) {
        vector<int> o = id;
        stable_sort(o.begin(), o.end(), cmp);
        g.push_back(packInOrder(o, W, C, b));
    };
    run([&](int i, int j) { return C[i] > C[j]; });                  // Greedy1: giá trị giảm dần
    run([&](int i, int j) { return W[i] < W[j]; });                  // Greedy2: trọng lượng tăng dần
    run([&](int i, int j) { return C[i] * W[j] > C[j] * W[i]; });    // Greedy3: C/W giảm dần, nhân chéo để khỏi chia
    g.push_back(max({g[0], g[1], g[2]}));                            // Greedy4
    return g;
}
```

> Định lý $\frac{1}{2}$OPT của Greedy4 cần giả thiết mọi đồ vật đều nằm vừa túi ($W_i \le b$) hoặc bỏ trước những vật quá nặng; mã trên tự bỏ qua vì không vừa.

---

## 4. Ví dụ minh họa chạy tay từng bước

### Ví dụ 1: Bảng tổng hợp các phản ví dụ Cái túi 0/1 (s24, s26, s28, s30)

| Chiến lược | Sức chứa $b$ | Các đồ vật `(Wi, Ci)` | Greedy chọn | Tổng Greedy | Lời giải tối ưu `OPT` |
| --- | ---: | --- | --- | ---: | --- |
| `Greedy1` ($C_i$ giảm) | 19 | `(14, 20), (6, 16), (10, 8)` | `{1}` | **20** | `{2, 3}` = **24** |
| `Greedy2` ($W_i$ tăng) | 11 | `(5, 10), (6, 16), (10, 28)` | `{1, 2}` | **26** | `{3}` = **28** |
| `Greedy3` ($C_i/W_i$ giảm) | $b \ge 2$ | `(1, 10), (b, 10b - 1)` | `{1}` | **10** | `{2}` = **$10b - 1$** |
| `Greedy4` ($\max$ của 1,2,3) | 11 | `(4, 9), (5, 10), (6, 18), (10, 27)` | `Greedy1={4}`(27), `Greedy2={1,2}`(19), `Greedy3={3,1}`(27) | **27** | `{2, 3}` = **28** |

*(Kiểm chứng định lý `Greedy4` trên ví dụ cuối: $27 \ge \frac{1}{2} \cdot 28 = 14$ — hoàn toàn thỏa mãn!)*

### Ví dụ 2: Chạy tay Interval Scheduling (Kết thúc sớm)

Cho 6 công việc: `A=[1,4]`, `B=[3,5]`, `C=[0,6]`, `D=[5,7]`, `E=[5,9]`, `F=[8,9]`.
Sắp xếp tăng dần theo `f`: `A[1,4]`, `B[3,5]`, `C[0,6]`, `D[5,7]`, `E[5,9]`, `F[8,9]`.

| Bước | Xét việc | `s >= lastFinish`? | Quyết định | `lastFinish` mới | Tập chọn |
| --- | --- | --- | --- | ---: | --- |
| 1 | `A [1, 4]` | `1 >= -∞` (Đúng) | **Chọn A** | 4 | `{A}` |
| 2 | `B [3, 5]` | `3 >= 4` (Sai) | Bỏ | 4 | `{A}` |
| 3 | `C [0, 6]` | `0 >= 4` (Sai) | Bỏ | 4 | `{A}` |
| 4 | `D [5, 7]` | `5 >= 4` (Đúng) | **Chọn D** | 7 | `{A, D}` |
| 5 | `E [5, 9]` | `5 >= 7` (Sai) | Bỏ | 7 | `{A, D}` |
| 6 | `F [8, 9]` | `8 >= 7` (Đúng) | **Chọn F** | 9 | `{A, D, F}` |

Kết quả tối ưu: **3** công việc (`A, D, F`).

---

## 5. Độ phức tạp thời gian & bộ nhớ

| Thuật toán | Thời gian | Bộ nhớ | Tính tối ưu |
| --- | --- | --- | --- |
| Coin Change (NTN) | $O(k)$ ($k$ là số loại mệnh giá, nếu dùng phép chia `/`) | $O(1)$ | Tối ưu với `{1,5,10,25,100}`; **SAI** tổng quát |
| Knapsack `Greedy1..4` | $O(n \log n)$ (sắp xếp) | $O(n)$ | **SAI** tối ưu; `Greedy4` đảm bảo $\ge \frac{1}{2}\text{OPT}$ |
| Interval Scheduling (kết thúc sớm) | $O(n \log n)$ (sắp xếp) | $O(n)$ (hoặc $O(1)$ ngoài input) | **TỐI ƯU tuyệt đối** |

---

## 6. Trường hợp đặc biệt & Lỗi thường gặp khi thi/code

1. **Sắp xếp nhầm tiêu chí trong Interval Scheduling**: Sắp theo `s_j` hoặc `f_j - s_j` đều sai. Bắt buộc sắp theo **`f_j` tăng dần**.
2. **Điều kiện chạm biên `[a, b]` và `[b, c]`**: Đọc kỹ đề xem hai đoạn chạm nhau tại đầu mút có được tính là không giao nhau hay không (`>=` vs `>`).
3. **Khởi tạo `lastFinish = 0`**: Nếu thời điểm bắt đầu có thể âm (hoặc `s_j = 0`), khởi tạo `lastFinish = 0` có thể bỏ nhầm việc đầu tiên nếu dùng dấu `>`. Nên dùng `INT_MIN` (hoặc `LLONG_MIN`).
4. **Áp dụng tham lam cho bài Cái túi 0/1 hoặc Đổi tiền mệnh giá bất kỳ**: Trong bài thi, nếu không có chứng minh chắc chắn, hãy dùng **Quy hoạch động** hoặc **Nhánh và Cận**.
5. **Mệnh giá `c_1 > 1` trong Đổi tiền**: Tham lam không chỉ không tối ưu mà còn có thể **không tìm ra lời giải** dù lời giải tồn tại (ví dụ `{7, 8, 9}`, $x = 15$).

---

## 7. ⚠️ Cảnh báo lỗi trong slide gốc

- **W6 s5 (Kruskal)**: Slide ghi *"Sắp xếp các cạnh theo trọng số **giảm dần**"* — **đúng phải là tăng dần (không giảm)** để tìm cây khung nhỏ nhất (MST).
- **W6 s33 so với s34**: chữ ghi "nhiều mâu thuẫn hơn xét trước, $c_j$ **giảm dần**", nhưng hình phản ví dụ ở s34 minh hoạ chiến lược $c_j$ **tăng dần** (ít mâu thuẫn trước). Cả hai đều không tối ưu.
- **W6 s28 (Knapsack `Greedy3`)**: Ghi *"Số lượng đồ vật n = 3"*, nhưng bảng phản ví dụ ngay bên dưới chỉ có **2 đồ vật** (`1` và `2`).
- **W6 s30 (Knapsack `Greedy4`)**: Dòng cuối bảng ghi `Greedyi: 27 | 19 | 27 | 7` — có số `7` ở cột 4 không khớp với định nghĩa `Greedy4` (`max(27, 19, 27) = 27`). Giá trị chính xác: `Greedy1 = {4} → 27`, `Greedy2 = {1, 2} → 19`, `Greedy3 = {3, 1} → 18 + 9 = 27`, `Greedy4 = 27 < OPT = 28`.

---

## 8. Tóm tắt nhanh trước khi thi (Cheat sheet)

- **Chứng minh Greedy sai**: 1 phản ví dụ. **Chứng minh Greedy đúng**: Exchange Argument ($O \to O'$ tối ưu hơn về mức độ giống $A(I)$).
- **Đổi tiền `{1, 5, 10, 25, 100}`**: Tham lam **ĐÚNG**. Mệnh giá bất kỳ (vd `{1,10,21,34,70,100}`, $x=140$; `{7,8,9}`, $x=15$): **SAI** → dùng DP.
- **Cái túi 0/1**: Cả `Greedy1` (giá trị giảm), `Greedy2` (khối lượng tăng), `Greedy3` ($C/W$ giảm) và `Greedy4` ($\max$ của 1,2,3) đều **SAI**. Nhớ định lý: **`Greedy4 >= (1/2) * OPT`**.
- **Interval Scheduling**: Chỉ có **Kết thúc sớm ($f_j$ tăng)** là **ĐÚNG** ($O(n \log n)$). Cả bắt đầu sớm, ngắn nhất, nhiều/ít mâu thuẫn đều **SAI**.
- **Kruskal** (nhắc lại): Sắp cạnh **TĂNG DẦN** theo trọng số (không phải giảm dần!).

---

## Ghi chú hiệu đính

Bản gốc do Antigravity soạn từ slide; Claude đối chiếu lại với slide, biên dịch và chạy thử mã C++.

- Sửa phần "nhiều mâu thuẫn": hình trên slide là phản ví dụ của chiến lược ít mâu thuẫn trước.
- Thêm mã C++ cho 4 chiến lược cái túi và phản ví dụ bộ mệnh giá {1, 5, 7}.
