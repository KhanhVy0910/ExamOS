@nhớ Bài điều phối làm theo thứ tự: vẽ Gantt, tìm thời điểm hoàn thành, tính thời gian lưu lại rồi thời gian chờ.
@nhớ **Thời gian chờ** = thời gian lưu lại − thời gian dùng CPU.
@nhớ SRTF tối ưu **thời gian chờ trung bình**, không phải thời gian đáp ứng.
@nhớ Điều phối ưu tiên: đọc kỹ đề xem số nhỏ hay số lớn là ưu tiên cao.
@nhớ Round Robin: tiến trình mới đến đúng lúc hết lượng tử thường xếp trước tiến trình vừa bị thu hồi CPU.

## Bài tập: công thức cần dùng

| Cần tính | Công thức |
|---|---|
| Thời gian hoàn thành | lúc kết thúc − lúc đến |
| Thời gian chờ | thời gian hoàn thành − thời gian chạy |
| Trung bình | tổng chia số tiến trình |
| Chờ tối đa trong RR | $(n-1)\cdot\tau$ |
| Dự đoán đợt CPU | $\tau_{mới}=\alpha\,t+(1-\alpha)\,\tau_{cũ}$ |

**Cách làm chung:** vẽ biểu đồ Gantt, đọc lúc kết thúc, lập bảng hai cột hoàn thành và chờ.

Bốn dạng dưới đây dùng chung một đề, số liệu tự đặt:

| Tiến trình | Đến lúc | Chạy |
|---|---|---|
| P1 | 0 | 7 |
| P2 | 2 | 4 |
| P3 | 4 | 1 |
| P4 | 5 | 4 |

Mỗi ô trong hình là một đơn vị thời gian, số ở trên là lúc bắt đầu ô.

## Dạng 1: FCFS

**Cách giải:** ai đến trước chạy trước, chạy tới xong.

```mang
chỉ số | 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
| P1 P1 P1 P1 P1 P1 P1 *P2 *P2 *P2 *P2 !P3 ~P4 ~P4 ~P4 ~P4
```

| | Kết thúc | Hoàn thành | Chờ |
|---|---|---|---|
| P1 | 7 | 7 | 0 |
| P2 | 11 | 9 | 5 |
| P3 | 12 | 8 | 7 |
| P4 | 16 | 11 | 7 |

Chờ trung bình $19/4=4{,}75$.

## Dạng 2: SJF không trưng dụng

**Cách giải:** mỗi khi CPU rảnh, chọn tiến trình **ngắn nhất trong số đã đến**.

```mang
chỉ số | 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
| P1 P1 P1 P1 P1 P1 P1 !P3 *P2 *P2 *P2 *P2 ~P4 ~P4 ~P4 ~P4
```

Lúc 0 chỉ có P1 nên P1 chạy hết. Lúc 7 có P2, P3, P4: chọn P3. Sau đó P2 và P4 bằng nhau, P2 đến trước nên chạy trước.

| | Kết thúc | Hoàn thành | Chờ |
|---|---|---|---|
| P1 | 7 | 7 | 0 |
| P2 | 12 | 10 | 6 |
| P3 | 8 | 4 | 3 |
| P4 | 16 | 11 | 7 |

Chờ trung bình $16/4=4$.

> **Dễ nhầm:** chọn P3 chạy đầu tiên vì ngắn nhất. Lúc 0 P3 chưa đến.

## Dạng 3: SRTF, tức SJF có trưng dụng

**Cách giải:** mỗi khi có tiến trình **mới đến**, so thời gian còn lại của mọi tiến trình, ai ít nhất thì chạy.

```mang
chỉ số | 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
| P1 P1 *P2 *P2 !P3 *P2 *P2 ~P4 ~P4 ~P4 ~P4 P1 P1 P1 P1 P1
```

| Lúc | Còn lại | Chọn |
|---|---|---|
| 0 | P1: 7 | P1 |
| 2 | P1: 5, P2: 4 | P2 |
| 4 | P1: 5, P2: 2, P3: 1 | P3 |
| 5 | P1: 5, P2: 2, P4: 4 | P2 |
| 7 | P1: 5, P4: 4 | P4 |
| 11 | P1: 5 | P1 |

| | Kết thúc | Hoàn thành | Chờ |
|---|---|---|---|
| P1 | 16 | 16 | 9 |
| P2 | 7 | 5 | 1 |
| P3 | 5 | 1 | 0 |
| P4 | 11 | 6 | 2 |

Chờ trung bình $12/4=3$, nhỏ nhất trong bốn cách.

## Dạng 4: Round Robin

**Cách giải:** luôn viết **hàng đợi** ra giấy. Hết lượng tử thì về cuối hàng. Tiến trình mới đến đúng lúc đó đứng **trước** tiến trình vừa hết lượt, trừ khi đề nói khác.

**Ví dụ** với $\tau=3$:

```mang
chỉ số | 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
| P1 P1 P1 *P2 *P2 *P2 P1 P1 P1 !P3 ~P4 ~P4 ~P4 *P2 P1 ~P4
```

| Lúc | Vừa chạy | Hàng đợi sau đó |
|---|---|---|
| 3 | P1, còn 4 | P2, P1 |
| 6 | P2, còn 1 | P1, P3, P4, P2 |
| 9 | P1, còn 1 | P3, P4, P2, P1 |
| 10 | P3 xong | P4, P2, P1 |
| 13 | P4, còn 1 | P2, P1, P4 |
| 14 | P2 xong | P1, P4 |
| 15 | P1 xong | P4 |

| | Kết thúc | Hoàn thành | Chờ |
|---|---|---|---|
| P1 | 15 | 15 | 8 |
| P2 | 14 | 12 | 8 |
| P3 | 10 | 6 | 5 |
| P4 | 16 | 11 | 7 |

Chờ trung bình $28/4=7$.

> **Dễ nhầm:** tiến trình xong sớm hơn lượng tử thì nhường CPU ngay, không chờ hết lượt.

## Dạng 5: dự đoán đợt CPU tiếp theo

**Ví dụ.** $\alpha=1/2$, đợt vừa rồi chạy 8, dự đoán cũ là 10:

$$\tau=\tfrac12\cdot8+\tfrac12\cdot10=9$$

> **Dễ nhầm:** $\alpha$ nhân với thời gian **thực tế**, không phải dự đoán cũ. Khi $\alpha=1/2$ thì đổi chỗ không sao, khác $1/2$ là sai.
