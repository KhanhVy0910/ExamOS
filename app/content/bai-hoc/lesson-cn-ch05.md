## Bài tập: công thức cần dùng

| Việc | Công thức |
|---|---|
| Lượng gửi tối đa | $\min(cwnd,\ rwnd)$ |
| ACK trả lời gói có dữ liệu | $ACK=SEQ+\text{số byte dữ liệu}$ |
| ACK trả lời SYN hoặc FIN | $ACK=SEQ+1$ |
| Số byte đã gửi của một bên | SEQ sau trừ SEQ trước |
| Thông lượng gần đúng | $\dfrac{\text{cửa sổ}}{RTT}$ |

**Bảng quyết định cwnd, thuộc bảng này là làm được mọi câu:**

| Sự kiện | $ssthresh$ mới | $cwnd$ mới |
|---|---|---|
| ACK cả lượt, $cwnd<ssthresh$ | giữ | gấp đôi, tới ngưỡng thì dừng |
| ACK cả lượt, $cwnd\ge ssthresh$ | giữ | cộng 1 MSS |
| 3 ACK trùng | $\dfrac{cwnd}2$ | bằng $ssthresh$ mới |
| Time-out | $\dfrac{cwnd}2$ | 1 MSS |

## Dạng 1: tính lượng gửi ở lượt tiếp theo

**Cách giải:**

1. Đọc **sự kiện**: ACK thành công, 3 ACK trùng hay time-out.
2. Nếu là ACK, so $cwnd$ với $ssthresh$ để biết giai đoạn.
3. Tính $cwnd$ mới theo bảng.
4. Lấy nhỏ nhất giữa $cwnd$ mới và $rwnd$.

**Ví dụ.** MSS 1000 byte, $cwnd=8000$, $ssthresh=16000$, $rwnd=12000$.

| Sự kiện | $cwnd$ mới | Gửi tối đa |
|---|---|---|
| ACK thành công | 16000 | $\min(16000,12000)=$ **12000** |
| 3 ACK trùng | 4000 | **4000** |
| Time-out | 1000 | **1000** |

> **Dễ nhầm:** quên so với $rwnd$, đề hay gài $rwnd$ nhỏ hơn $cwnd$ mới.

## Dạng 2: đọc và vẽ đồ thị cwnd

**Ví dụ.** Bắt đầu $cwnd=1$, $ssthresh=8$. Lượt 8 bị time-out, lượt 14 nhận 3 ACK trùng.

```dothi
cỡ | 520 230
x | 0 18 | lượt
y | 0 14 | cwnd
vạch x | 1=1 4=4 8=8 9=9 12=12 14=14 15=15
vạch y | 1=1 4=4 6=6 8=8 12=12
lưới
đường | 1,1 2,2 3,4 4,8 5,9 6,10 7,11 8,12 9,1 10,2 11,4 12,6 13,7 14,8 15,4 16,5 17,6
đứt | 1,8 8,8
đứt | 9,6 14,6
điểm | 1,1; 2,2; 3,4; 4,8; 5,9; 6,10; 7,11; 9,1; 10,2; 11,4; 12,6; 13,7; 15,4; 16,5; 17,6
điểm đỏ | 8,12 time-out; 14,8 3 ACK trùng
```

| Lượt | Giai đoạn | Giải thích |
|---|---|---|
| 1 – 4 | Slow Start | 1, 2, 4, 8 gấp đôi |
| 4 – 8 | Tránh tắc nghẽn | mỗi lượt thêm 1 |
| 9 | Slow Start lại | ngưỡng mới $\dfrac{12}2=6$, $cwnd=1$ |
| 12 – 14 | Tránh tắc nghẽn | từ 4 gấp đôi sẽ là 8, nhưng dừng ở ngưỡng 6 |
| 15 | Tránh tắc nghẽn | 3 ACK trùng ở lượt 14, $\dfrac82=4$ rồi tăng tiếp |

**Cách nhận ra nhanh:** rơi về **1** là time-out, rơi còn **một nửa** là 3 ACK trùng. Sự kiện xảy ra ở lượt **ngay trước** khi rơi.

## Dạng 3: điền SEQ và ACK

**Hai quy tắc:**

1. SEQ của tôi bằng ACK mà bên kia vừa gửi.
2. ACK của tôi bằng SEQ của bên kia cộng số byte vừa nhận.

**Ví dụ.** A gửi 500 byte, B trả lời kèm 200 byte.

```mermaid
sequenceDiagram
  participant A
  participant B
  A->>B: SEQ 1000, ACK 300, 500 byte
  B->>A: SEQ 300, ACK 1500, 200 byte
  A->>B: SEQ 1500, ACK 500
```

- ACK của B: $1000+500=1500$
- SEQ gói sau của A: 1500, đúng thứ B đang chờ
- ACK của A: $300+200=500$

**Tính lượng dữ liệu đã trao đổi:** với mỗi bên lấy SEQ cuối trừ SEQ đầu. A gửi $1500-1000=500$, B gửi $500-300=200$, tổng 700 byte.

## Dạng 4: vẽ thiết lập và đóng liên kết

```mermaid
sequenceDiagram
  participant C as Máy khách
  participant S as Máy chủ
  C->>S: SYN, SEQ x
  S->>C: SYN và ACK, SEQ y, ACK x+1
  C->>S: ACK y+1
  Note over C,S: liên kết đã mở, trao đổi dữ liệu
  C->>S: FIN
  S->>C: ACK
  S->>C: FIN
  C->>S: ACK
  Note over C: chờ TIME_WAIT rồi đóng
```

**Ý ghi điểm khi giải thích:**

1. Bước 1 và 2: hai bên báo số thứ tự bắt đầu của mình.
2. Bước 3: máy khách xác nhận, nhờ vậy cả hai chắc chắn hai chiều đều thông.
3. Đóng cần bốn gói vì **mỗi chiều đóng riêng**. Bên kia có thể vẫn còn dữ liệu muốn gửi.

**Vì sao không chỉ hai bước?** Một gói SYN cũ đến trễ sẽ làm máy chủ mở liên kết không ai dùng.

## Dạng 5: Go-back-N và Selective Repeat

**Ví dụ.** Gửi gói 0 đến 4, cửa sổ 3, gói 1 mất một lần.

```mermaid
sequenceDiagram
  participant G as Bên gửi
  participant N as Bên nhận
  G->>N: gói 0
  G-xN: gói 1 bị mất
  G->>N: gói 2
  N->>G: ACK gói 0
  G->>N: gói 3
  Note over N: Go-back-N hủy gói 2 và 3
  Note over G: gói 1 hết giờ
  G->>N: gói 1, 2, 3 gửi lại
  G->>N: gói 4
```

| Thuật toán | Các lượt phát | Tổng |
|---|---|---|
| Go-back-N | 0, 1, 2, 3, rồi 1, 2, 3, 4 | **8** |
| Selective Repeat | 0, 1, 2, 3, rồi 1, 4 | **6** |

**Cách đếm:** viết ra các gói đã rời bên gửi **trước** khi time-out, rồi mới viết phần gửi lại.

## Dạng 6: thông lượng theo cửa sổ

*Dạng này là kiến thức bổ sung, suy ra từ nguyên lý cửa sổ trượt.*

**Ví dụ.** Cửa sổ 64 KB, tức 65536 byte, RTT 100 ms, đường truyền 100 Mbps.

- Mỗi RTT gửi được một cửa sổ: $\dfrac{65536\cdot8}{0{,}1}\approx5{,}24$ Mbps
- Đường truyền 100 Mbps nhưng chỉ dùng khoảng 5%
- Muốn dùng hết cần cửa sổ $\dfrac{10^8\cdot0{,}1}8=1{,}25\cdot10^6$ byte

## Dạng 7: chọn TCP hay UDP

| Ứng dụng cần | Chọn | Ví dụ |
|---|---|---|
| đủ và đúng thứ tự | TCP | web, email, truyền tệp |
| nhanh, mất chút không sao | UDP | gọi thoại, video trực tiếp |
| hỏi đáp một gói ngắn | UDP | DNS |

**Câu "vì sao cần UDP, sao không gửi thẳng bằng IP?"** IP chỉ đưa gói tới **máy**. UDP thêm **số hiệu cổng** để tới đúng tiến trình, kèm checksum để kiểm tra lỗi.
