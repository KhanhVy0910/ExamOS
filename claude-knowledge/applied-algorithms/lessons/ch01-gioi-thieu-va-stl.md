# Chương 1: Giới thiệu chung & Thư viện STL C++

- **Nguồn gốc**: `week 1 - chap1-introduction-library.pdf` (29 slide)
- **Phạm vi**: Mục tiêu học phần, xử lý tràn số nguyên lớn (P.01.01.01) và 8 cấu trúc dữ liệu cốt lõi trong C++ STL.

---

## 1. Tổng quan & Mục tiêu học

Chương mở đầu giúp bạn nắm toàn cảnh môn **Thuật toán ứng dụng** và trang bị "bộ đồ nghề" STL trong C++ để cài đặt nhanh, chính xác và đúng độ phức tạp khi thi thực hành cũng như làm bài tự luận.

**Nội dung chính của học phần** (Slide 5–6):
- Quay lui, nhánh và cận.
- Cấu trúc dữ liệu: `stack`, `queue`, `set`, disjoint set (DSU), `priority_queue`, `segment tree`.
- Kỹ thuật cơ bản: mảng cộng dồn, 2 con trỏ, biểu diễn và xử lý bitmask.
- Các mô hình thiết kế thuật toán: Tham lam, Chia để trị, Quy hoạch động.
- Đồ thị: DFS, BFS, thành phần liên thông mạnh (SCC), đường đi ngắn nhất, cây khung nhỏ nhất (MST), luồng cực đại (Max-Flow), cặp ghép cực đại (Max-Matching).
- Thuật toán hình học, xử lý xâu và lý thuyết NP-đầy đủ.

**Sau chương này, bạn cần làm được:**
1. Nhận diện sớm nguy cơ tràn số nguyên (`int`, `long long`, `unsigned long long`) và xử lý an toàn.
2. Phân biệt rõ bản chất, thao tác và độ phức tạp của `vector`, `list`, `string`, `stack`, `queue`, `set`, `map`, `priority_queue`.
3. Tránh các bẫy kinh điển của STL: `lower_bound` vs `upper_bound`, truy cập `M[k]` tự tạo khóa mới trong `map`, thứ tự tham số `substr(pos, len)`, và mặc định max-heap của `priority_queue`.

---

## 2. Lý thuyết cốt lõi & Giải thích trực quan

### 2.1 Bài toán mở đầu & Giới hạn kiểu số nguyên (P.01.01.01)

Trước khi học thuật toán nâng cao, slide mở đầu bằng một bài toán tưởng như "dễ nhất": tính tổng $a + b$ với $0 \le a, b \le 10^{19}$.

| Kiểu dữ liệu C++ | Miền giá trị xấp xỉ | Giới hạn an toàn |
| --- | --- | --- |
| `int` (32-bit có dấu) | $-2.14 \times 10^9 \dots 2.14 \times 10^9$ | $\approx 2 \times 10^9$ |
| `long long` (64-bit có dấu) | $-9.22 \times 10^{18} \dots 9.22 \times 10^{18}$ | $\approx 9 \times 10^{18}$ |
| `unsigned long long` (64-bit không dấu) | $0 \dots 18{,}446{,}744{,}073{,}709{,}551{,}615$ | $\approx 1.844 \times 10^{19}$ |

- **Trực giác vì sao vẫn tràn**: Khi $a = b = 10^{19}$, mỗi số đều vừa khít `unsigned long long`, nhưng tổng $a + b = 2 \times 10^{19}$ vượt ngưỡng $2^{64} - 1 \approx 1.844 \times 10^{19}$ nên bị "quay vòng" modulo $2^{64}$, cho kết quả sai `1553255926290448384`.
- **Ý tưởng giải quyết**: Tách chữ số hàng đơn vị ra khỏi phần còn lại:
  $$a = 10 \cdot a_1 + a_2, \quad b = 10 \cdot b_1 + b_2 \quad (0 \le a_2, b_2 \le 9)$$
  Khi đó phần cao $a_1, b_1 \le 10^{18}$, nên $c_1 = a_1 + b_1 + \lfloor (a_2 + b_2) / 10 \rfloor \le 2 \times 10^{18} + 1$, hoàn toàn nằm gọn trong `unsigned long long`. Phần đơn vị là $c_2 = (a_2 + b_2) \bmod 10$.

### 2.2 Bộ 8 cấu trúc dữ liệu STL C++

1. **`vector<T>` — Mảng động (Slide 14)**
   - Lưu các phần tử liên tiếp trên bộ nhớ, tự động mở rộng khi đầy.
   - Truy cập ngẫu nhiên `V[i]` cực nhanh ($O(1)$), thêm/xóa cuối mảng nhanh (`push_back`, `pop_back`).
   - Chèn hoặc xóa ở đầu/giữa (`erase`) phải dồn toàn bộ các phần tử phía sau nên tốn $O(n)$.

2. **`list<T>` — Danh sách liên kết đôi (Slide 15–16)**
   - Mỗi nút giữ con trỏ tới nút trước và nút sau.
   - Chèn/xóa ngay tại vị trí iterator `p` đã biết chỉ mất $O(1)$ (không phải dồn mảng).
   - **Điểm yếu**: Không có toán tử `[]`. Muốn tới vị trí thứ $k$ phải đi tuần tự từ đầu bằng `advance(p, k)` tốn $O(k)$.
   - **Lưu ý quan trọng**: `L.insert(p, cnt, val)` chèn `cnt` phần tử `val` **vào TRƯỚC** vị trí `p`.

3. **`string` — Xâu ký tự (Slide 17)**
   - Hoạt động gần giống `vector<char>`, hỗ trợ ghép xâu bằng `+`, lấy độ dài `length()` / `size()`.
   - `s.substr(pos, len)`: cắt xâu con bắt đầu tại chỉ số `pos` (tính từ 0) với **độ dài** `len`.
   - `s.replace(pos, len, str)`: thay `len` ký tự kể từ vị trí `pos` bằng nội dung `str`.

4. **`stack<T>` — Ngăn xếp LIFO (Slide 18)**
   - Giống chồng đĩa: phần tử **vào sau ra trước** (*Last In, First Out*).
   - Ứng dụng: khử đệ quy, duyệt DFS, kiểm tra dấu ngoặc hợp lệ, đơn điệu (monotonic stack), truy vết DP.
   - Chỉ thao tác ở đỉnh: `push`, `top`, `pop`, `empty`.

5. **`queue<T>` — Hàng đợi FIFO (Slide 19)**
   - Giống xếp hàng mua vé: phần tử **vào trước ra trước** (*First In, First Out*).
   - Ứng dụng: duyệt BFS, tìm đường đi ngắn nhất trên đồ thị không trọng số, thuật toán Edmonds–Karp.
   - Thao tác: `push` (cuối), `front` (xem đầu), `pop` (xóa đầu), `empty`.

6. **`set<T>` — Tập hợp có thứ tự, không lặp (Slide 20–24)**
   - Bên trong cài bằng cây tìm kiếm nhị phân cân bằng (cây Đỏ–Đen).
   - Tự động loại bỏ phần tử trùng lặp và luôn duy trì thứ tự tăng dần.
   - Hai hàm tìm kiếm nhị phân cực hay dùng:
     - `S.lower_bound(k)`: iterator tới phần tử **nhỏ nhất $\ge k$** (nếu không có trả `S.end()`).
     - `S.upper_bound(k)`: iterator tới phần tử **nhỏ nhất $> k$** (nếu không có trả `S.end()`).
   - Muốn cho phép phần tử trùng lặp thì dùng `multiset<T>`.

7. **`map<K, V>` — Ánh xạ cặp khóa–giá trị có thứ tự (Slide 25)**
   - Cài bằng cây Đỏ–Đen, lưu các cặp `(key, value)` **duy nhất theo `key`**, sắp xếp tăng dần theo `key`.
   - Duyệt bằng iterator `p`: `p->first` là khóa, `p->second` là giá trị.
   - **Bẫy lớn**: Đọc `M[k]` khi `k` chưa có trong `map` sẽ **tự động tạo phần tử mới `(k, 0)`** (hoặc giá trị mặc định của `V`).

8. **`priority_queue<T>` — Hàng đợi ưu tiên / Heap (Slide 26–28)**
   - Mặc định là **Max-Heap**: `top()` luôn trả về phần tử **lớn nhất**.
   - Với `pair<int, int>`, mặc định so sánh theo `first` trước; nếu `first` bằng nhau mới so sánh `second`.
   - Muốn đổi sang **Min-Heap** (lấy nhỏ nhất, cực hay dùng trong Dijkstra, Prim, Huffman):
     ```cpp
     priority_queue<pii, vector<pii>, greater<pii>> pq;
     ```

---

## 3. Các bước thực hiện & Code C++ mẫu sạch

### 3.1 Cộng hai số nguyên $0 \le a, b \le 10^{19}$ (P.01.01.01)

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    unsigned long long a, b;
    cin >> a >> b;

    // Tách chữ số hàng đơn vị để tránh tràn unsigned long long (max ~1.844e19)
    unsigned long long a1 = a / 10, a2 = a % 10;
    unsigned long long b1 = b / 10, b2 = b % 10;

    unsigned long long c1 = a1 + b1 + (a2 + b2) / 10; // Phần hàng chục trở lên
    unsigned long long c2 = (a2 + b2) % 10;            // Chữ số hàng đơn vị

    if (c1 > 0) cout << c1 << c2;
    else cout << c2; // Tránh in "00" khi a = b = 0
    return 0;
}
```

### 3.2 Mẫu thao tác chuẩn với `set`, `map`, `priority_queue`, `list`, `string`

```cpp
#include <bits/stdc++.h>
using namespace std;
using pii = pair<int, int>;

int main() {
    // 1. vector & erase [l, r)
    vector<int> V = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10};
    V.erase(V.begin(), V.begin() + 3); // Xóa 3 phần tử đầu: còn 4..10

    // 2. list: insert chèn TRƯỚC iterator p
    list<int> L = {1, 2, 3, 4, 5};
    auto it = L.begin();
    advance(it, 2);        // it trỏ tới phần tử 3
    L.insert(it, 2, 6);    // Chèn hai số 6 TRƯỚC 3 -> 1 2 6 6 3 4 5
    L.erase(it);           // Xóa phần tử 3 -> 1 2 6 6 4 5

    // 3. string: substr(pos, len) & replace(pos, len, str)
    string s = string("hello") + " world";
    string ss = s.substr(2, 6); // "llo wo" (từ vị trí 2, dài 6)
    s.replace(6, 5, "abc");     // "hello abc"

    // 4. set: lower_bound (>= k) và upper_bound (> k)
    set<int> S = {2, 4, 6, 8, 10};
    auto lo = S.lower_bound(4); // Trỏ tới 4
    auto hi = S.upper_bound(4); // Trỏ tới 6
    if (hi != S.end()) cout << *hi << '\n';

    // 5. map: kiểm tra tồn tại an toàn (không dùng M[k] trực tiếp để tránh tự chèn)
    map<string, int> M;
    M["abc"] = 1; M["def"] = 2; M["xyzt"] = 10;
    if (M.find("1234") == M.end()) cout << "Chua ton tai\n";
    // Duyệt M sẽ luôn theo thứ tự khóa tăng dần: abc -> def -> xyzt

    // 6. priority_queue: Min-Heap cho pair<int, int>
    priority_queue<pii, vector<pii>, greater<pii>> minPQ;
    minPQ.push({4, -40});
    minPQ.push({1, -10});
    minPQ.push({9, -900});
    // Lấy ra lần lượt: (1, -10), (4, -40), (9, -900)
    return 0;
}
```

---

## 4. Ví dụ minh họa chạy tay từng bước

### Ví dụ 1: Cộng $a = 10^{19}$, $b = 10^{19}$

| Biến | Giá trị | Giải thích |
| --- | --- | --- |
| `a`, `b` | `10000000000000000000` | Mỗi số có 20 chữ số (1 và 19 chữ số 0) |
| `a1 = a / 10` | `1000000000000000000` | $10^{18}$ |
| `a2 = a % 10` | `0` | Chữ số cuối của $a$ |
| `b1 = b / 10` | `1000000000000000000` | $10^{18}$ |
| `b2 = b % 10` | `0` | Chữ số cuối của $b$ |
| `c1 = a1 + b1 + (a2 + b2) / 10` | `2000000000000000000` | $2 \times 10^{18} < 1.844 \times 10^{19}$ (không tràn!) |
| `c2 = (a2 + b2) % 10` | `0` | Chữ số cuối của tổng |
| Output (`c1 > 0`) | `20000000000000000000` | Đúng $2 \times 10^{19}$ |

Nếu $a = 9$, $b = 8$: `a1 = b1 = 0`, `a2 = 9`, `b2 = 8` → `c1 = 1`, `c2 = 7` → in `17`.
Nếu $a = 0$, $b = 0$: `c1 = 0`, `c2 = 0` → nhánh `else` in `0` (không in `00`).

### Ví dụ 2: Trace `lower_bound` và `upper_bound` trên `S = {2, 4, 6, 8, 10}` (Slide 23–24)

| Truy vấn | Định nghĩa | Kết quả trả về |
| --- | --- | --- |
| `S.lower_bound(3)` | Nhỏ nhất $\ge 3$ | Iterator trỏ tới `4` |
| `S.upper_bound(3)` | Nhỏ nhất $> 3$ | Iterator trỏ tới `4` |
| `S.lower_bound(4)` | Nhỏ nhất $\ge 4$ | Iterator trỏ tới `4` |
| `S.upper_bound(4)` | Nhỏ nhất $> 4$ | Iterator trỏ tới `6` |
| `S.upper_bound(10)` | Nhỏ nhất $> 10$ | `S.end()` (không tồn tại) |
| `S.lower_bound(11)` | Nhỏ nhất $\ge 11$ | `S.end()` (không tồn tại) |

---

## 5. Độ phức tạp thời gian & bộ nhớ

| CTDL | Cấu trúc bên dưới | Thêm / Xóa | Tìm kiếm / Truy cập | Bộ nhớ | Ghi chú thi |
| --- | --- | --- | --- | --- | --- |
| `vector<T>` | Mảng động liên tiếp | Cuối: $O(1)$ khấu hao; Đầu/giữa: $O(n)$ | `V[i]`: $O(1)$; tìm tuyến tính: $O(n)$ | $O(n)$ | Ưu tiên mặc định khi duyệt nhanh |
| `list<T>` | Danh sách liên kết đôi | Tại iterator: $O(1)$ | Đến vị trí $k$: $O(k)$ | $O(n)$ (tốn con trỏ) | Không dùng `[]`, không chặt nhị phân được |
| `string` | Mảng ký tự động | `push_back`: $O(1)$ khấu hao | `s[i]`: $O(1)$; `substr`/`replace`: $O(n)$ | $O(n)$ | Tham số thứ 2 của `substr` là `len` |
| `stack<T>` | Adapter (mặc định `deque`) | `push`/`pop`: $O(1)$ | `top`: $O(1)$ | $O(n)$ | LIFO |
| `queue<T>` | Adapter (mặc định `deque`) | `push`/`pop`: $O(1)$ | `front`: $O(1)$ | $O(n)$ | FIFO |
| `set<T>` | Cây Đỏ–Đen (BBST) | `insert`/`erase`: $O(\log n)$ | `find`/`lower_bound`/`upper_bound`: $O(\log n)$ | $O(n)$ | Duyệt in-order tăng dần, không lặp |
| `map<K, V>` | Cây Đỏ–Đen (BBST) | `insert`/`erase`: $O(\log n)$ | `M[k]`/`find`: $O(\log n)$ | $O(n)$ | Dùng `unordered_map` chỉ khi cẩn thận hash collision |
| `priority_queue<T>` | Binary Heap trên `vector` | `push`/`pop`: $O(\log n)$ | `top`: $O(1)$ | $O(n)$ | Mặc định là Max-Heap |

---

## 6. Trường hợp đặc biệt & Lỗi thường gặp khi thi/code

1. **Dereference `S.end()`**: Gọi `*S.lower_bound(k)` hoặc `*S.upper_bound(k)` khi không tồn tại phần tử thỏa mãn sẽ gây **Segmentation Fault (RE)**. Luôn kiểm tra `if (p != S.end())`.
2. **Dùng hàm toàn cục `lower_bound(S.begin(), S.end(), k)` thay vì `S.lower_bound(k)`**: Với `set`/`map`, hàm toàn cục phải duyệt iterator tuyến tính nên chậm **$O(n)$** thay vì **$O(\log n)$**! Luôn gọi hàm thành viên `S.lower_bound(k)`.
3. **Truy cập `M[k]` chỉ để kiểm tra tồn tại**: Làm phình kích thước `map` và chèn giá trị rác `0`. Dùng `M.find(k) != M.end()` hoặc `M.count(k)`.
4. **Nhầm `substr(pos, len)` với `substring(start, end)`**: C++ dùng `(vị trí bắt đầu, độ dài)`. Trong Java/Python mới dùng `(bắt đầu, kết thúc)`.
5. **Gọi `top()`, `front()`, `pop()` trên `stack`/`queue`/`priority_queue` rỗng**: Gây hành vi không xác định (Undefined Behavior / crash). Luôn kiểm tra `!st.empty()` trước.
6. **Cộng hai số lớn hơn $10^{19}$**: Mẹo tách chữ số cuối chỉ đủ khi $a, b \le 10^{19}$. Nếu đề cho $a, b \le 10^{1000}$, bắt buộc đọc dưới dạng `string` và cộng từng chữ số có nhớ (Big Integer).
7. **In `00` cho bài P.01.01.01**: Khi $a + b < 10$, `c1 == 0`, nếu không có `if (c1 > 0)` sẽ in thừa số `0` ở đầu.

---

## 7. ⚠️ Cảnh báo lỗi trong slide gốc

Trong quá trình đối chiếu trực tiếp `week 1 - chap1-introduction-library.pdf` (29 slide), có 3 điểm dễ gây hiểu nhầm / sai khác trong slide gốc:
- **Slide 15 (`list::insert`)**: Chú thích ghi `//insert 2 occurrences of 6 after position p`. Thực tế trong C++, `L.insert(p, 2, 6)` chèn **TRƯỚC** vị trí `p` (chính output trên slide là `1 2 6 6 3 4 5` đã chứng minh hai số `6` nằm trước phần tử `3` mà `p` đang trỏ tới).
- **Slide 17 (`string`)**: Dòng in nhãn ghi `s2.substring(2,6) = llo wo`, nhưng tên hàm đúng của C++ được gọi ở dòng trên là `s2.substr(2,6)`.
- **Slide 25 (`map`)**: Output trên slide in `xyzt is mapped to value 10` **trước** `abc` và `def`. Thực tế `std::map<string, int>` sắp xếp khóa theo thứ tự từ điển tăng dần, nên output thật khi chạy chương trình phải là `abc` → `def` → `xyzt`.

---

## 8. Tóm tắt nhanh trước khi thi (Cheat sheet)

- `a, b <= 10^19` → tách `a1 = a/10, a2 = a%10`, tính `c1 = a1 + b1 + (a2 + b2)/10`, `c2 = (a2 + b2)%10`. Kiểm tra `if (c1 > 0)`.
- `set::lower_bound(k)` = phần tử nhỏ nhất **$\ge k$**; `set::upper_bound(k)` = phần tử nhỏ nhất **$> k$**. Đừng quên check `!= S.end()`!
- `list::insert(p, cnt, val)` chèn **trước** `p`; không dùng `[]`.
- `string::substr(pos, len)` tham số thứ 2 là **độ dài**, không phải chỉ số cuối.
- `map`: check tồn tại dùng `M.find(k) != M.end()`, không dùng `M[k]`. Duyệt luôn có thứ tự khóa tăng dần.
- `priority_queue<pii>` mặc định là **Max-Heap**; Min-Heap phải viết đầy đủ `priority_queue<pii, vector<pii>, greater<pii>>`.
- `stack` = LIFO (`top/push/pop`); `queue` = FIFO (`front/push/pop`). Mọi thao tác đều $O(1)$.

---

## Ghi chú hiệu đính

Bản gốc do Antigravity soạn từ slide; Claude đối chiếu lại với slide, biên dịch và chạy thử mã C++.

- Đã đối chiếu với 29 slide, không phải sửa nội dung.
