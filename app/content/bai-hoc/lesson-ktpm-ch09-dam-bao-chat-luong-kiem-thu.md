@nhớ **Verification:** làm sản phẩm đúng cách. **Validation:** làm đúng sản phẩm cần làm.
@nhớ **Bốn mức kiểm thử:** đơn vị → tích hợp → hệ thống → chấp nhận.
@nhớ **Hộp trắng** dựa vào mã nguồn. Bao phủ mạnh dần: lệnh, nhánh, đường.
@nhớ **Hộp đen** dựa vào đặc tả: phân lớp tương đương, giá trị biên, bảng quyết định, trạng thái.
@nhớ **Ca kiểm thử** luôn gồm đầu vào và kết quả mong đợi.
@nhớ **Bốn loại bảo trì:** sửa chữa, thích nghi, cải tiến, phòng ngừa.

## Bài tập: công thức cần dùng

| Cần | Cách tính |
|---|---|
| Độ phức tạp chu trình | $V=E-N+2$, hoặc số điều kiện + 1 |
| Bao phủ lệnh | số lệnh đã chạy / tổng số lệnh |
| Bao phủ nhánh | số nhánh đã chạy / tổng số nhánh |
| Giá trị biên của $[a,b]$ | $a-1,\ a,\ a+1,\ b-1,\ b,\ b+1$ |

*Độ phức tạp chu trình là phần bổ sung, tài liệu môn học chỉ nêu các tiêu chí bao phủ.*

## Dạng 1: kiểm thử hộp trắng

**Cách giải:** vẽ đồ thị luồng điều khiển, liệt kê nhánh, chọn đầu vào đi qua từng nhánh, ghi kết quả mong đợi.

**Ví dụ.**

```c
int f(int x) {          // 1
    int y;
    if (x < 0)          // 2
        y = -x;         // 3
    else
        y = x;          // 4
    while (y > 10)      // 5
        y = y - 10;     // 6
    return y;           // 7
}
```

```mermaid
flowchart TD
  N1((1)) --> N2((2))
  N2 -->|đúng| N3((3))
  N2 -->|sai| N4((4))
  N3 --> N5((5))
  N4 --> N5
  N5 -->|đúng| N6((6))
  N6 --> N5
  N5 -->|sai| N7((7))
```

8 cạnh, 7 đỉnh: $V=8-7+2=3$, đúng bằng hai điều kiện cộng 1.

| Ca | Đầu vào | Đường đi | Kết quả |
|---|---|---|---|
| 1 | −5 | 1 2 3 5 7 | 5 |
| 2 | 5 | 1 2 4 5 7 | 5 |
| 3 | 15 | 1 2 4 5 6 5 7 | 5 |

- **Bao phủ mọi lệnh và mọi nhánh:** chỉ cần ca 1 và ca 3.
- **Bao phủ mọi đường độc lập:** cần cả ba ca.

> **Dễ nhầm:** `if` không có `else` thì chạy hết lệnh vẫn chưa hết nhánh. Phải thêm ca cho nhánh **sai**.

## Dạng 2: phân lớp tương đương và giá trị biên

**Ví dụ.** Ô nhập tuổi nhận từ 18 tới 60.

```mang
| ~nhỏ_hơn_18 !18_tới_60 ~lớn_hơn_60
chọn | 10 30 70
```

- **Phân lớp:** 3 ca, ví dụ 10, 30, 70.
- **Giá trị biên:** 17, 18, 19 và 59, 60, 61.

| Đầu vào | Mong đợi |
|---|---|
| 17 | từ chối |
| 18, 19, 59, 60 | nhận |
| 61 | từ chối |

> **Dễ nhầm:** đề ghi "**từ đủ** 18" thì 18 hợp lệ. Lỗi hay gặp trong mã là viết `> 18` thay cho `>= 18`, và chỉ ca đúng bằng 18 mới bắt được.

## Dạng 3: bảng quyết định

**Dùng khi** kết quả phụ thuộc nhiều điều kiện cùng lúc.

**Ví dụ.** Giảm giá khi là thành viên **và** đơn từ 500 nghìn:

| | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Thành viên | có | có | không | không |
| Đơn từ 500 nghìn | có | không | có | không |
| **Giảm giá** | **có** | không | không | không |

$n$ điều kiện đúng sai cho $2^n$ cột, mỗi cột một ca kiểm thử.
