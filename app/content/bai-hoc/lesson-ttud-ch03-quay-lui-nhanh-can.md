@thay
@nhớ Bốn bước: kiểm tra, ghi lại, gọi tiếp, **hoàn tác**.
@nhớ Cắt nhánh khi cận dưới **không nhỏ hơn** kỷ lục.
@nhớ Cận dưới không bao giờ được cao hơn giá trị thật.
@nhớ Xe buýt: đi đủ $2n$ điểm mới ghi nhận, $C_{min}$ không tính đường chéo.
@nhớ Xe tải: xong khi số cạnh bằng $N$ cộng số xe dùng.
# Chương 3: Quay lui, nhánh và cận

## Quay lui là gì

Thử từng lựa chọn, đi sâu tới cùng, rồi quay lại thử lựa chọn khác. Giống đi mê cung: gặp ngõ cụt thì lùi về ngã rẽ gần nhất.

**Ví dụ.** Liệt kê hoán vị của 1, 2, 3:

```mermaid
flowchart TD
  R(( )) --> A1[1]
  R --> A2[2]
  R --> A3[3]
  A1 --> B1[1 2] --> C1[1 2 3]
  A1 --> B2[1 3] --> C2[1 3 2]
  A2 --> B3[2 1] --> C3[2 1 3]
  A2 --> B4[2 3] --> C4[2 3 1]
  A3 --> B5[3 1] --> C5[3 1 2]
  A3 --> B6[3 2] --> C6[3 2 1]
```

**Khung bốn bước, thuộc khung này là viết được mọi bài:**

1. Kiểm tra lựa chọn có hợp lệ không.
2. Ghi lựa chọn và cập nhật trạng thái.
3. Đủ thì ghi nhận, chưa đủ thì gọi tiếp.
4. **Hoàn tác** trạng thái như trước bước 2.

@mã 3.0

> **Dễ nhầm:** quên bước 4. Số đã dùng bị đánh dấu mãi, chương trình chỉ in được hoán vị đầu tiên.

## Nhánh và cận: bỏ sớm nhánh vô ích

**Ý tưởng:** tại mỗi nút, tính **cận dưới**, tức mức tốt nhất mà nhánh này *có thể* đạt được. Nếu mức đó đã không tốt hơn kỷ lục hiện có thì khỏi đi tiếp.

$$\text{cận dưới}\ge\text{kỷ lục}\Rightarrow\text{cắt}$$

| Cận dưới | Hậu quả |
|---|---|
| quá thấp | vẫn đúng nhưng cắt được ít, chạy chậm |
| sát thật | cắt nhiều, chạy nhanh |
| cao hơn giá trị thật | **sai**, có thể cắt mất đáp án |

## Bài xe buýt đón trả khách

**Đề:** xe có $K$ chỗ, đi từ 0, đón khách $i$ ở điểm $i$, trả ở điểm $i+n$, cuối cùng về 0. Tìm đường ngắn nhất.

**Điểm tiếp theo hợp lệ khi:**

- chưa đi qua
- là điểm **đón** thì xe còn chỗ
- là điểm **trả** thì khách đó đã lên xe

**Cận dưới:** cả hành trình có $2n+1$ chặng. Đã đi $k$ chặng dài $f$, mỗi chặng còn lại ít nhất bằng $C_{min}$:

$$g=f+(2n+1-k)\cdot C_{min}$$

**Ví dụ.** 2 khách, xe 1 chỗ, $C_{min}=1$. Khách 1 đi từ 1 đến 3, khách 2 đi từ 2 đến 4.

```mermaid
flowchart TD
  O["0"] -->|2| A["tới 1<br/>f = 2, g = 6"]
  O -->|4| B["tới 2<br/>f = 4, g = 8"]
  A -->|1| C["tới 3<br/>f = 3, g = 6"]
  C -->|2| D["tới 2<br/>f = 5, g = 7"]
  D -->|1| E["tới 4<br/>f = 6"]
  E -->|2| F["về 0<br/>kỷ lục 8"]
  B --> X["8 không tốt hơn 8: cắt"]
```

Đi hết nhánh trái được kỷ lục **8**. Nhánh phải mới bước một bước đã có cận 8, cắt ngay cả nhánh.

@mã 3.1

> **Dễ nhầm:** tính $C_{min}$ mà lấy cả đường chéo $d_{i,i}=0$ thì $C_{min}=0$ và gần như không cắt được gì.

## Bài xếp hình vào tấm phôi

**Đề:** xếp mọi miếng chữ nhật vào phôi $W\times H$, được xoay 90 độ, không chồng nhau.

**Ví dụ.** Phôi $4\times3$, ba miếng $3\times2$, $3\times1$ và $1\times3$.

```dothi
cỡ | 330 250
x | 0 4.4 | x
y | 0 3.5 | y
vạch x | 1=1 2=2 3=3 4=4
vạch y | 1=1 2=2 3=3
lưới
vùng | 0,0 0,2 3,2 3,0
vùng | 0,2 0,3 3,3 3,2
vùng | 3,0 3,3 4,3 4,0
chữ | 1.5,1 miếng 1; 1.5,2.5 miếng 2; 3.5,1.5 miếng 3
```

**Cách thử:** với miếng thứ $k$, thử hai hướng, rồi thử mọi vị trí góc. Dùng bảng `mark` đánh dấu ô đã bị chiếm.

@mã 3.2

> **Mẹo:** xếp miếng **lớn trước**. Miếng lớn ít chỗ đặt nên sai sớm, cắt sớm.

> **Dễ nhầm:** sau khi xoay phải dùng kích thước mới `wk`, `hk` ở **mọi** chỗ, không dùng lại `w[k]`, `h[k]`.

## Bài xe tải giao hàng

**Đề:** $K$ xe giống nhau, mỗi xe chở tối đa $Q$, giao đủ $N$ khách, tổng đường ngắn nhất.

**Ví dụ lời giải.** 5 khách, 2 xe:

```dothi
cỡ | 420 250
x | 0 10 |
y | 0 6 |
vạch x |
vạch y |
đường | 5,3 2,4.5 1,2 3,1 5,3
đỏ | 5,3 8,5 9,2 5,3
điểm | 2,4.5 1; 1,2 2; 3,1 3; 8,5 4; 9,2 5
điểm đỏ | 5,3 kho
```

**Lưu lời giải bằng hai mảng:**

- `y[k]`: khách đầu tiên của xe $k$. Ở đây `y = 1, 4`
- `x[i]`: đi đâu sau khách $i$. Ở đây `x[1] = 2`, `x[2] = 3`, `x[3] = 0`

**Tránh đếm lặp:** các xe giống nhau nên đổi tên xe không ra lời giải mới. Bắt buộc `y[1] < y[2] < …` là mỗi lời giải chỉ xuất hiện một lần.

**Khi nào xong?** Mỗi khách có một cạnh đi vào, mỗi xe có một cạnh về kho. Ở hình trên có $5+2=7$ cạnh.

$$\text{số cạnh}=N+\text{số xe dùng}$$

**Cận dưới:** số cạnh còn thiếu nhân $C_{min}$, cộng đoạn đã đi.

@mã 3.3

## Bảng tra nhanh

| Bài | Số lời giải phải xét | Cắt nhờ |
|---|---|---|
| Hoán vị | $n!$ | |
| Xe buýt | tối đa $(2n)!$ | số chỗ, thứ tự đón trả, $C_{min}$ |
| Xếp hình | $(2WH)^n$ | ô bị chiếm |
| Xe tải | tăng theo giai thừa | thứ tự xe, tải trọng, $C_{min}$ |

## Lỗi in trong slide

- Tuần 4 slide 12: ghi nhận kỷ lục khi `k = n`, đúng là `k = 2n`.
- Tuần 4 slide 18–20: hai trục của `mark` không thống nhất, và hàm kiểm tra dùng kích thước chưa xoay.
- Tuần 5 slide 9: vừa nói mọi xe đều phải chạy, vừa nói có thể không dùng hết. Thuật toán theo ý thứ hai.

## Tra trong bài giảng

| Mục | Slide |
|---|---|
| Khung quay lui, nhánh cận | tuần 4, 5–8 |
| Xe buýt | tuần 4, 9–12 |
| Xếp hình | tuần 4, 13–20 |
| Xe tải | tuần 5, 9–29 |
