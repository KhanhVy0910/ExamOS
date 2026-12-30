# Chương 1: Giới thiệu chung & Thư viện STL C++

- **ID bài học**: `les-ttud-ch01`
- **Nguồn**: `input-materials/thuat-toan-ung-dung/slide/week 1 - chap1-introduction-library.pdf` (slide 1–29)
- **Phương pháp trích xuất**: `direct_text`

---

## 1. Phạm vi môn học & Bài toán mở đầu (P.01.01.01)

- **Chủ đề chính**: Quay lui/nhánh cận; CTDL (`stack`, `queue`, `set`, `disjoint set`, `priority_queue`, `segment tree`); mảng cộng dồn, 2 con trỏ, bitmask; tham lam, chia để trị, quy hoạch động; đồ thị (DFS, BFS, SCC, Shortest Path, MST, Max-Flow, Max-Matching); hình học; xử lý xâu; NP-đầy đủ.
- **Ví dụ kinh điển — Cộng hai số nguyên lớn (P.01.01.01, slide 7–12)**:
  - Đề bài: Cho $0 \le a, b \le 10^{19}$, tính $a + b$.
  - **Lỗi thường gặp 1**: Dùng `int` → tràn số ngay với $a, b > 2 \cdot 10^9$.
  - **Lỗi thường gặp 2**: Dùng `unsigned long long` (tối đa $\approx 1.844 \cdot 10^{19}$) → với $a = b = 10^{19}$, kết quả tràn còn `1553255926290448384`!
  - **Cách xử lý từ slide 12**: Tách chữ số cuối:
    ```cpp
    unsigned long long a1 = a / 10, b1 = b / 10;
    unsigned long long a2 = a % 10, b2 = b % 10;
    unsigned long long c1 = a1 + b1 + (a2 + b2) / 10;
    unsigned long long c2 = (a2 + b2) % 10;
    if (c1 > 0) cout << c1 << c2;
    else cout << c2;
    ```
  - **Trường hợp đặc biệt**: Nếu $a + b = 0$ thì `c1 == 0`, chỉ in `c2` (tránh in `00`). Nếu $a, b$ lớn hơn $10^{19}$ nữa (tổng quát), cần cộng xâu (big integer).

---

## 2. Thư viện cấu trúc dữ liệu STL trong C++

| CTDL | Bản chất | Thao tác chính trong slide | Độ phức tạp cơ bản *(bổ sung tham khảo)* | Slide |
| --- | --- | --- | --- | --- |
| `vector<T>` | Mảng động tuyến tính | `push_back`, `size`, `erase(l, r)`, `[]` | `push_back`: $O(1)$ khấu hao; `[]`: $O(1)$; `erase`: $O(n)$ | s14 |
| `list<T>` | Danh sách liên kết đôi | `push_back`, `advance(it, k)`, `insert(it, cnt, val)`, `erase(it)` | `insert`/`erase` tại iterator: $O(1)$; truy cập vị trí $k$: $O(k)$ | s15–16 |
| `string` | Chuỗi ký tự | `+`, `length()`, `substr(pos, len)`, `replace(pos, len, str)` | `substr`/`replace`: $O(n)$ | s17 |
| `stack<T>` | LIFO (vào sau ra trước) | `push`, `top`, `pop`, `empty` | Tất cả $O(1)$ | s18 |
| `queue<T>` | FIFO (vào trước ra trước) | `push`, `front`, `pop`, `empty` | Tất cả $O(1)$ | s19 |
| `set<T>` | Tập hợp phần tử **không lặp**, có thứ tự | `insert`, `find`, `erase`, `upper_bound(k)`, `lower_bound(k)` | Tất cả $O(\log n)$ | s20–24 |
| `map<K, V>` | Cặp `(khóa, giá trị)` có thứ tự theo khóa | `M[k]`, duyệt `begin()..end()` (`p->first`, `p->second`) | Tất cả $O(\log n)$ | s25 |
| `priority_queue` | Hàng đợi ưu tiên (mặc định **max-heap**) | `push`, `top`, `pop`, `empty`; min-heap: `priority_queue<pii, vector<pii>, greater<pii>>` | `push`/`pop`: $O(\log n)$; `top`: $O(1)$ | s26–28 |

### Phân biệt dễ nhầm trong thi (Slide 23–25)
- `S.upper_bound(k)`: trả về iterator đến phần tử **nhỏ nhất > `k`**. Nếu không có → `S.end()`.
- `S.lower_bound(k)`: trả về iterator đến phần tử **nhỏ nhất ≥ `k`**. Nếu không có → `S.end()`.
- `map`: truy cập `M[k]` khi `k` chưa tồn tại sẽ **tự chèn `(k, 0)`** vào `map` (thấy rõ ở slide 25 với `M["1234"] = 0`)! Nếu chỉ muốn kiểm tra tồn tại, dùng `M.find(k) != M.end()` hoặc `M.count(k)`.
- `priority_queue<pair<int,int>>`: mặc định lấy phần tử **lớn nhất** theo `first`, nếu bằng nhau thì theo `second`. Để lấy **nhỏ nhất**, truyền `vector<pii>, greater<pii>`.
- `substr(pos, len)` trong C++: tham số thứ 2 là **độ dài** (không phải chỉ số kết thúc như Java/Python slice!). Slide 17: `"hello world".substr(2, 6)` = `"llo wo"`.
