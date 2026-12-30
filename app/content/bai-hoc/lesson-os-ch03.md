@nhớ Producer–Consumer phải gọi `P(empty)` hoặc `P(full)` **trước** `P(mutex)`, đảo lại có thể bế tắc.
@nhớ **Phòng ngừa** làm một điều kiện cần không xảy ra được, **phòng tránh** xét từng yêu cầu, **nhận biết** để bế tắc xảy ra rồi xử lý.
@nhớ Dãy an toàn có thể **không duy nhất**: trắc nghiệm thì thử từng phương án.
@nhớ $n$ tiến trình, mỗi cái cần tối đa $k$ đơn vị: chắc chắn không bế tắc khi $m\ge n(k-1)+1$.

## Bài tập: công thức cần dùng

| Cần | Công thức |
|---|---|
| Giá trị đèn báo | $S=S_0-\text{số lần }P+\text{số lần }V$ |
| Số tiến trình bị chặn | $-S$ khi $S<0$, ngược lại bằng 0 |
| Nhu cầu còn lại | $Need=Max-Allocation$ |
| Còn trống | $Available=\text{tổng}-\text{đã cấp}$ |
| Số đơn vị đủ để không bế tắc | $\sum(max_i-1)+1$ |

## Dạng 1: tính giá trị đèn báo

**Ví dụ.** $S=3$, năm tiến trình lần lượt gọi `P(S)`:

```mang
lần gọi P | 1 2 3 4 5
S sau đó | !2 !1 !0 *-1 *-2
```

Ô xanh là được đi tiếp, ô vàng là bị chặn. Có **2** tiến trình bị chặn.

## Dạng 2: dùng đèn báo bắt việc này xong trước việc kia

**Cách giải:**

1. Vẽ sơ đồ thứ tự, mỗi mũi tên là một đèn báo **khởi tạo 0**.
2. Việc ở đầu mũi tên làm xong thì `V`.
3. Việc ở cuối mũi tên phải `P` trước khi làm.

**Ví dụ.** B chỉ chạy khi A và C đều xong:

```mermaid
flowchart LR
  A[P1: A] -->|S1| B[P2: B]
  C[P3: C] -->|S2| B
```

```c
S1 = 0; S2 = 0;
P1: A; V(S1);
P2: P(S1); P(S2); B;
P3: C; V(S2);
```

> **Dễ nhầm:** muốn loại trừ lẫn nhau thì khởi tạo **1**, muốn chờ nhau thì khởi tạo **0**.

## Dạng 3: các giá trị có thể có khi thiếu đồng bộ

**Cách giải:** mỗi lệnh gán gồm ba bước đọc, tính, ghi. Xét chạy lần lượt theo cả hai thứ tự, rồi xét hai bên **cùng đọc** giá trị cũ.

**Ví dụ.** $x=2$, P1 làm `x = x + 1`, P2 làm `x = x * 2`.

| Thứ tự | Kết quả |
|---|---|
| P1 xong rồi P2 | 6 |
| P2 xong rồi P1 | 5 |
| cùng đọc 2, P1 ghi sau | 3 |
| cùng đọc 2, P2 ghi sau | 4 |

Có 4 giá trị: 3, 4, 5, 6.

## Dạng 4: số tài nguyên tối thiểu để không bế tắc

**Ý tưởng:** xấu nhất là mỗi tiến trình thiếu đúng một đơn vị. Thêm một đơn vị nữa là chắc chắn có người xong.

**Ví dụ.** Ba tiến trình cần tối đa 4, 3, 5:

```mang
Mỗi tiến trình đang giữ, thiếu đúng một
P1 cần 4 | !1 !1 !1 *?
P2 cần 3 | !1 !1 *?
P3 cần 5 | !1 !1 !1 !1 *?
```

$3+2+4=9$ đơn vị vẫn có thể kẹt, nên cần **10**.

## Dạng 5: thuật toán Banker

**Cách giải:**

1. Tính $Need=Max-Allocation$.
2. Tìm tiến trình có $Need$ không quá phần còn trống ở **mọi** cột.
3. Cho nó chạy xong, cộng **Allocation** của nó vào phần còn trống.
4. Lặp lại. Xong hết là an toàn, thứ tự vừa làm là chuỗi an toàn.

**Ví dụ** dùng bảng P0–P4 ở mục 7, còn trống 3 3 2:

| Bước | Chọn | Need | Còn trống sau khi xong |
|---|---|---|---|
| 1 | P1 | 1 2 2 | 3 3 2 + 2 0 0 = 5 3 2 |
| 2 | P3 | 0 1 1 | 5 3 2 + 2 1 1 = 7 4 3 |
| 3 | P0 | 7 4 3 | 7 4 3 + 0 1 0 = 7 5 3 |
| 4 | P2 | 6 0 0 | 7 5 3 + 3 0 2 = 10 5 5 |
| 5 | P4 | 4 3 1 | 10 5 5 + 0 0 2 = 10 5 7 |

An toàn. Số cuối cùng bằng đúng tổng tài nguyên, đó là cách **tự kiểm tra**.

> **Dễ nhầm:** cộng lại Allocation, không cộng Need.

**Câu hỏi thêm: P1 xin 1 0 2 có cấp không?**

1. So với Need của P1 là 1 2 2: không vượt.
2. So với còn trống 3 3 2: không vượt.
3. Giả sử cấp: còn trống 2 3 0, Allocation của P1 là 3 0 2, Need là 0 2 0.
4. Chạy lại Banker: P1, P3, P0, P2, P4 xong được hết. **Cấp.**

## Dạng 6: đồ thị cấp phát tài nguyên

**Cách giải:** tìm tiến trình xin gì cũng được đáp ứng, xóa mọi cung của nó, lặp lại. Còn sót tiến trình nào là các tiến trình đó **bế tắc**.

```mermaid
flowchart LR
  P1((P1)) -->|xin| R2[R2, 1 đơn vị]
  R2 -->|đang cấp| P2((P2))
  P2 -->|xin| R1[R1, 1 đơn vị]
  R1 -->|đang cấp| P1
```

Không ai được đáp ứng, có vòng P1 → R2 → P2 → R1 → P1, mỗi tài nguyên một đơn vị: **bế tắc**.

> **Dễ nhầm:** có vòng mà tài nguyên có **nhiều đơn vị** thì chưa chắc bế tắc, phải thử xóa dần.

## Dạng 7: viết chương trình đồng bộ

**Cách giải:**

1. Liệt kê các điều kiện phải chờ. Mỗi điều kiện một đèn báo.
2. Số chỗ ban đầu của mỗi điều kiện là giá trị khởi tạo.
3. Biến đếm dùng chung thì bọc bằng `mutex` khởi tạo 1.
4. Gọi `P` của đèn chờ **trước** `P(mutex)`.

**Ví dụ: đếm bằng đèn báo trong Producer–Consumer.** Bộ đệm 5 chỗ, Producer đã đưa vào 3 lần:

```mang
bộ đệm | !x !x !x _ _
empty | 2
full | 3
```

`empty` luôn cộng `full` bằng số chỗ, khi không ai đang làm dở.
