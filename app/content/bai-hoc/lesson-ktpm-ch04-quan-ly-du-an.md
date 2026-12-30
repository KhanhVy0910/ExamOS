@nhớ **Dự án** có thời hạn và tạo ra kết quả duy nhất.
@nhớ **4P:** People, Product, Process, Project. Con người quan trọng nhất.
@nhớ **Phạm vi sản phẩm** hỏi tạo ra cái gì, **phạm vi dự án** hỏi cần làm những gì.
@nhớ **Năm nhóm quy trình:** khởi tạo, lập kế hoạch, thực thi, giám sát và kiểm soát, kết thúc.
@nhớ **Đường găng** gồm các việc không được phép trễ.
@nhớ **Mức rủi ro** $RE=P\times I$. Ứng phó bằng cách tránh, chuyển hoặc giảm thiểu.

## Bài tập: đường găng và độ chùng

| Ký hiệu | Nghĩa | Cách tính |
|---|---|---|
| ES, EF | bắt đầu và kết thúc sớm nhất | đi xuôi: ES lấy EF **lớn nhất** của các việc trước, EF = ES + thời gian |
| LS, LF | bắt đầu và kết thúc muộn nhất | đi ngược: LF lấy LS **nhỏ nhất** của các việc sau, LS = LF − thời gian |
| Độ chùng | được phép trễ bao nhiêu | LS − ES |

**Đường găng** gồm các việc có độ chùng bằng 0, cũng là đường dài nhất từ đầu tới cuối.

## Dạng 1: tìm đường găng

**Ví dụ.** Số trong ô là số tuần:

```mermaid
flowchart LR
  A[A: 3] ==> B[B: 4]
  A --> C[C: 2]
  B ==> D[D: 5]
  C --> E[E: 3]
  D ==> F[F: 2]
  E --> F
```

| Việc | ES | EF | LS | LF | Độ chùng |
|---|---|---|---|---|---|
| A | 0 | 3 | 0 | 3 | **0** |
| B | 3 | 7 | 3 | 7 | **0** |
| C | 3 | 5 | 7 | 9 | 4 |
| D | 7 | 12 | 7 | 12 | **0** |
| E | 5 | 8 | 9 | 12 | 4 |
| F | 12 | 14 | 12 | 14 | **0** |

Đường găng A–B–D–F, dự án dài **14** tuần.

**Hỏi thêm hay gặp:**

- C trễ 3 tuần thì dự án có trễ không? Không, vì độ chùng là 4.
- D trễ 1 tuần? Dự án trễ 1 tuần.

> **Dễ nhầm:** C và E dùng **chung** 4 tuần chùng. C trễ 4 tuần rồi thì E không được trễ nữa.

## Dạng 2: tính mức độ rủi ro

$$RE=P\times I$$

**Ví dụ.** Xác suất 0,3, thiệt hại 50 triệu: $RE=15$ triệu. Xử lý rủi ro có $RE$ lớn trước.
