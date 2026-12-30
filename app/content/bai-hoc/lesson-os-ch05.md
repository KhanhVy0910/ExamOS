@nhớ Số trên đĩa lưu theo **little-endian**: đọc `56 7C` là 7C56h.
@nhớ Đổi cluster ra sector phải **trừ 2**, vì cluster dữ liệu đầu tiên mang số 2.
@nhớ Trường giây lưu theo đơn vị 2 giây, nên đọc ra phải nhân 2.
@nhớ Xóa file trong FAT chỉ đổi byte đầu của tên thành E5h và trả cluster về 0, dữ liệu vẫn còn.

## Bài tập: công thức cần dùng

| Cần | Công thức |
|---|---|
| Sector đầu vùng dữ liệu | để dành + số FAT × cỡ FAT + cỡ ROOT |
| Cỡ ROOT theo sector | số phần tử × 32 / 512 |
| Sector đầu của cluster $N$ | đầu vùng dữ liệu + $(N-2)$ × sector mỗi cluster |
| Đổi tọa độ ra số hiệu sector | $(C\cdot H_{tổng}+H)\cdot S_{tổng}+S-1$ |
| Ngày | $(\text{năm}-1980)\cdot512+\text{tháng}\cdot32+\text{ngày}$ |
| Giờ | $\text{giờ}\cdot2048+\text{phút}\cdot32+\text{giây}/2$ |

## Dạng 1: lần theo bảng FAT

**Cách giải:** lấy cluster đầu từ thư mục. Đọc ô mang số đó trong FAT, giá trị trong ô là cluster **kế tiếp**. Dừng khi gặp dấu kết thúc.

**Ví dụ.** File bắt đầu ở cluster 5:

```mang
chỉ số | 2 3 4 5 6 7 8 9
FAT | 003 FFF 000 *009 *FFF 000 000 *006
Thứ tự đọc
cluster | !5 !9 !6
```

Ô 5 ghi 9, ô 9 ghi 6, ô 6 ghi FFF là hết. File chiếm **3** cluster: 5, 9, 6. Các cluster 4, 7, 8 còn trống.

**Cỡ file:** cluster 4 KB thì file dài từ $8\text{ KB}+1$ byte tới 12 KB.

## Dạng 2: đổi cluster ra sector

**Ví dụ.** Để dành 1 sector, 2 bảng FAT mỗi bảng 9 sector, ROOT 224 phần tử, mỗi cluster 1 sector.

```mang
Số sector từng vùng
| Boot:1 FAT1:9 FAT2:9 ROOT:14 !dữ_liệu
Sector bắt đầu
| 0 1 10 19 !33
```

- ROOT chiếm $224\cdot32/512=14$ sector.
- Dữ liệu bắt đầu ở $1+18+14=33$.
- Cluster 5 bắt đầu ở $33+(5-2)\cdot1=$ **36**.

> **Dễ nhầm:** quên trừ 2. Cluster dữ liệu đầu tiên mang số 2.

## Dạng 3: đổi tọa độ đĩa

**Ví dụ.** Đĩa 2 mặt, 18 sector mỗi rãnh. Mặt 1, cylinder 2, sector 3:

$$(2\cdot2+1)\cdot18+3-1=92$$

> **Dễ nhầm:** sector đếm từ **1** nên phải trừ 1, mặt và cylinder đếm từ 0.

## Dạng 4: giải mã ngày giờ

**Cách giải:**

1. Hai byte trên đĩa lưu ngược: đọc `47 4A` là `4A47h`.
2. Đổi ra 16 bit rồi cắt theo khuôn.

```mang
4A47h, khuôn ngày: 7 bit năm, 4 bit tháng, 5 bit ngày
| *0100101 !0010 00111
| *37 !2 7
```

Năm $1980+37=2017$. Kết quả **7/2/2017**.

Khuôn giờ: 5 bit giờ, 6 bit phút, 5 bit giây, giây phải **nhân 2**.

## Dạng 5: cỡ file lớn nhất với bảng chỉ mục UNIX

**Ví dụ.** Khối 4 KB, mỗi con trỏ 4 byte nên một khối chứa 1024 con trỏ.

| Phần | Số khối | Dung lượng |
|---|---|---|
| 12 trực tiếp | 12 | 48 KB |
| gián tiếp đơn | $1024$ | 4 MB |
| gián tiếp đôi | $1024^2$ | 4 GB |
| gián tiếp ba | $1024^3$ | 4 TB |

Cộng lại, cỡ lớn nhất hơn 4 TB một chút.
