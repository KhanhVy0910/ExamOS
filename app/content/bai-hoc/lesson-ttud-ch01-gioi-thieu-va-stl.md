@thay
@nhớ `lower_bound(k)` tìm số nhỏ nhất từ `k` trở lên, `upper_bound(k)` tìm số nhỏ nhất lớn hơn `k`.
@nhớ Kiểm tra khác `end()` trước khi đọc giá trị.
@nhớ Đọc `M[k]` sẽ tạo khóa mới. Muốn kiểm tra thì dùng `M.count(k)`.
@nhớ `priority_queue` mặc định lấy **lớn nhất**, muốn lấy nhỏ nhất phải thêm `greater`.
@nhớ `substr(pos, len)`: số thứ hai là độ dài.
# Chương 1: Giới thiệu và thư viện STL

## Chọn cấu trúc nào

| Cần làm | Dùng | Chi phí |
|---|---|---|
| Lưu dãy, truy cập theo chỉ số | `vector` | $O(1)$ |
| Lấy cái **vào sau** ra trước | `stack` | $O(1)$ |
| Lấy cái **vào trước** ra trước | `queue` | $O(1)$ |
| Luôn lấy cái **lớn nhất** | `priority_queue` | $O(\log n)$ |
| Tập không trùng, có thứ tự | `set` | $O(\log n)$ |
| Tra cứu theo khóa | `map` | $O(\log n)$ |
| Chèn giữa dãy liên tục | `list` | $O(1)$ khi đã đứng đúng chỗ |

## Tràn số nguyên

| Kiểu | Giới hạn gần đúng |
|---|---|
| `int` | $2{,}1\cdot10^9$ |
| `long long` | $9{,}2\cdot10^{18}$ |
| `unsigned long long` | $1{,}84\cdot10^{19}$ |

**Bài mở đầu:** tính $a+b$ với $a,b\le10^{19}$. Từng số vừa `unsigned long long`, nhưng tổng $2\cdot10^{19}$ thì tràn.

**Ý tưởng:** tách chữ số cuối, cộng hai phần riêng.

```mang
Ví dụ 958 + 467
| phần_đầu chữ_số_cuối
a | 95 8
b | 46 7
cộng | 141 15
nhớ 1 | !142 !5
```

Kết quả in liền nhau: 1425.

@mã 3.1

> **Dễ nhầm:** phần đầu bằng 0 thì không in, nếu không $0+0$ sẽ ra `00`.

## vector

```mang
V.erase(V.begin()+1) phải dồn cả dãy phía sau
trước | 10 *20 30 40 50
sau | 10 !30 !40 !50
```

- Thêm, xóa ở **cuối**: nhanh, $O(1)$.
- Thêm, xóa ở **đầu hoặc giữa**: phải dồn, $O(n)$.

## stack và queue

```mang
Đưa vào lần lượt 1, 2, 3
stack | 1 2 *3
queue | *1 2 3
```

`stack` lấy số 3 ra trước, giống chồng đĩa. `queue` lấy số 1 ra trước, giống xếp hàng.

**Ví dụ dùng stack: kiểm tra ngoặc** với xâu `([)]`.

| Đọc | Ngăn xếp | Việc làm |
|---|---|---|
| `(` | `(` | đẩy vào |
| `[` | `( [` | đẩy vào |
| `)` | `( [` | đỉnh là `[`, không khớp nên **sai** |

## set: tìm phần tử gần nhất

`S = {2, 4, 6, 8, 10}`

| Gọi | Nghĩa là | Kết quả |
|---|---|---|
| `S.lower_bound(4)` | nhỏ nhất **từ 4 trở lên** | 4 |
| `S.upper_bound(4)` | nhỏ nhất **lớn hơn 4** | 6 |
| `S.lower_bound(5)` | | 6 |
| `S.upper_bound(10)` | | `S.end()`, không có |

**Lấy số lớn nhất nhỏ hơn k:** gọi `lower_bound(k)`, nếu khác `S.begin()` thì lùi một bước.

```cpp
auto it = S.lower_bound(k);
if (it != S.begin()) cout << *prev(it);
```

> **Dễ nhầm:** đọc `*it` khi `it == S.end()` sẽ làm chương trình sập. Dùng `lower_bound(S.begin(), S.end(), k)` với `set` thì chậm $O(n)$, phải gọi `S.lower_bound(k)`.

## map: đếm và tra cứu

**Ví dụ.** Đếm từ trong "mưa nắng mưa gió mưa":

```cpp
map<string, int> dem;
string tu;
while (cin >> tu) dem[tu]++;
for (auto &[k, v] : dem) cout << k << ' ' << v << '\n';
```

Duyệt `map` luôn theo khóa **tăng dần**.

> **Dễ nhầm:** chỉ cần đọc `M[k]` là khóa `k` được tạo ra với giá trị 0. Muốn kiểm tra có hay không thì dùng `M.count(k)`.

## priority_queue

```mermaid
flowchart TD
  A((9)) --- B((7))
  A --- C((5))
  B --- D((2))
  B --- E((4))
```

Đỉnh luôn là số lớn nhất. Đổi sang lấy **nhỏ nhất**:

```cpp
priority_queue<int, vector<int>, greater<int>> pq;
```

**Ví dụ.** Nối các đoạn dây dài 4, 3, 2, 6, mỗi lần nối hai đoạn tốn bằng tổng độ dài. Luôn nối hai đoạn ngắn nhất:

| Lần | Lấy ra | Tốn | Còn lại |
|---|---|---|---|
| 1 | 2, 3 | 5 | 4, 5, 6 |
| 2 | 4, 5 | 9 | 6, 9 |
| 3 | 6, 9 | 15 | 15 |

Tổng **29**.

## string và list

| Gọi | Kết quả |
|---|---|
| `"hello world".substr(2, 6)` | `llo wo`, số thứ hai là **độ dài** |
| `s.replace(6, 5, "abc")` với `s = "hello world"` | `hello abc` |
| `L.insert(p, 2, 6)` | chèn hai số 6 **trước** vị trí `p` |

## Mẫu mã tổng hợp

@mã 3.2

## Lỗi in trong slide

- Slide 15 ghi `insert` chèn **sau** `p`. Đúng là chèn **trước**.
- Slide 17 in tên `substring`, tên đúng trong C++ là `substr`.
- Slide 25 in kết quả `map` không theo thứ tự khóa. Chạy thật sẽ ra `abc`, `def`, `xyzt`.

## Tra trong bài giảng

| Mục | Tuần 1, slide |
|---|---|
| vector, list | 14–16 |
| string, stack, queue | 17–19 |
| set | 20–24 |
| map, priority_queue | 25–28 |
