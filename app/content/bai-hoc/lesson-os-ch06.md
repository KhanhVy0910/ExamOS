@nhớ Tổng quãng đường là tổng **trị tuyệt đối** của hiệu hai vị trí liền nhau.
@nhớ **SSTF** chọn yêu cầu gần nhất, có thể gây đói.
@nhớ **SCAN** đi tới tận biên, **LOOK** chỉ đi tới yêu cầu xa nhất.
@nhớ C-SCAN và C-LOOK chỉ phục vụ một chiều. Đọc kỹ đề xem có tính quãng quay về không.
@nhớ **Ngắt** xảy ra bất ngờ, còn gọi chương trình con là do chương trình chủ động.
@nhớ **SPOOL** ghi tạm ra đĩa, nhờ đó thiết bị tuần tự như máy in dùng chung được.

## Bài tập: điều phối đầu đọc đĩa

**Cần tính:** tổng quãng đường, tức tổng **trị tuyệt đối** của hiệu hai vị trí liền nhau.

**Đề chung cho các ví dụ:** yêu cầu 98, 183, 37, 122, 14, 124, 65, 67. Đầu đọc ở 53, đĩa từ 0 tới 199.

**Bước đầu tiên luôn là sắp xếp** các yêu cầu, chia hai bên đầu đọc:

```mang
| 14 37 *53 65 67 98 122 124 183
```

## Dạng 1: FCFS

Đi đúng thứ tự đề cho:

```dothi
cỡ | 460 280
x | 0 210 |
y | 0 9 |
vạch x | 14=14 37=37 53=53 98=98 122=122 183=183
vạch y |
đường | 53,8.5 98,7.5 183,6.5 37,5.5 122,4.5 14,3.5 124,2.5 65,1.5 67,0.5
điểm đỏ | 53,8.5
```

$45+85+146+85+108+110+59+2=$ **640**. Đầu đọc chạy qua chạy lại rất phí.

## Dạng 2: SSTF

Mỗi lần tới yêu cầu **gần nhất**:

```dothi
cỡ | 460 280
x | 0 210 |
y | 0 9 |
vạch x | 14=14 37=37 53=53 98=98 122=122 183=183
vạch y |
đường | 53,8.5 65,7.5 67,6.5 37,5.5 14,4.5 98,3.5 122,2.5 124,1.5 183,0.5
điểm đỏ | 53,8.5
```

$12+2+30+23+84+24+2+59=$ **236**.

> **Dễ nhầm:** từ 67 thì 37 cách 30, 98 cách 31. Chọn 37.

## Dạng 3: SCAN và LOOK

Đi một chiều tới cùng rồi quay lại. SCAN đi tới **mép đĩa**, LOOK chỉ đi tới **yêu cầu xa nhất**.

Ví dụ đi về phía 0 trước:

```dothi
cỡ | 460 280
x | 0 210 |
y | 0 9 |
vạch x | 14=14 37=37 53=53 98=98 122=122 183=183
vạch y |
tên | SCAN: chạm 0 rồi mới quay lại
đường | 53,8.5 37,7.5 14,6.5 0,5.5 65,4.5 67,3.5 98,2.5 122,1.5 183,0.5
điểm đỏ | 53,8.5
```

| | Tính | Tổng |
|---|---|---|
| SCAN | $53+183$ | **236** |
| LOOK | $(53-14)+(183-14)$ | **208** |

> **Mẹo:** không cần cộng từng đoạn. Đi một chiều thì quãng đường bằng điểm xa nhất trừ điểm đầu.

## Dạng 4: C-SCAN và C-LOOK

Chỉ phục vụ **một chiều**, tới cuối thì nhảy về đầu bên kia rồi đi tiếp cùng chiều. Ví dụ đi về phía số lớn:

```dothi
cỡ | 460 280
x | 0 210 |
y | 0 9 |
vạch x | 14=14 37=37 53=53 98=98 122=122 183=183
vạch y |
tên | C-LOOK: nét đứt là nhảy về
đường | 53,8.5 65,7.5 67,6.5 98,5.5 122,4.5 124,3.5 183,2.5
đứt | 183,2.5 14,1.5
đường | 14,1.5 37,0.5
điểm đỏ | 53,8.5
```

| | Có tính quãng nhảy về | Không tính |
|---|---|---|
| C-LOOK | $130+169+23=$ **322** | 153 |
| C-SCAN | $146+199+37=$ **382** | 183 |

> **Dễ nhầm:** đề không nói rõ thì ghi luôn quy ước mình dùng vào bài làm.
