@thay
@nhớ Chọn nhiều việc nhất: xét việc **kết thúc sớm** trước.
@nhớ Muốn bác bỏ tham lam chỉ cần **một phản ví dụ**.
@nhớ Đổi tiền với mệnh giá bất kỳ và cái túi không cắt vật: tham lam **sai**.
@nhớ Chứng minh đúng bằng cách đổi dần lời giải tối ưu thành lời giải tham lam.
# Chương 4a: Tham lam

## Tham lam là gì

Mỗi bước chọn ngay cái tốt nhất trước mắt và **không bao giờ sửa lại**.

```mermaid
flowchart LR
  A[Sắp xếp ứng viên] --> B[Xét ứng viên tiếp theo]
  B --> C{Thêm vào có hợp lệ?}
  C -->|có| D[Chọn luôn]
  C -->|không| E[Bỏ hẳn]
  D --> B
  E --> B
```

Viết ngắn, chạy nhanh, nhưng **rất dễ sai**. Trước khi dùng phải trả lời được: vì sao chọn như vậy là tối ưu?

| Muốn | Cách làm |
|---|---|
| Chứng tỏ tham lam **sai** | đưa ra một phản ví dụ |
| Chứng tỏ tham lam **đúng** | lập luận đổi chỗ, xem cuối bài |

## Bài chọn việc không chồng nhau

**Đề:** có nhiều việc, mỗi việc có giờ bắt đầu và kết thúc. Chọn được nhiều việc nhất mà không việc nào đè lên nhau.

**Quy tắc đúng: xét việc kết thúc sớm trước.** Kết thúc càng sớm thì còn càng nhiều thời gian cho việc sau.

**Ví dụ.** Sáu việc, nét liền là việc được chọn:

```dothi
cỡ | 480 250
x | 0 10 | giờ
y | 0 6.8 |
vạch x | 1=1 2=2 3=3 4=4 5=5 6=6 7=7 8=8 9=9
vạch y | 6=A 5=B 4=C 3=D 2=E 1=F
lưới
đường | 1,6 4,6
đứt | 3,5 5,5
đứt | 0,4 6,4
đường | 5,3 7,3
đứt | 5,2 9,2
đường | 8,1 9,1
```

| Xét | Giờ | Việc trước xong lúc | Quyết định |
|---|---|---|---|
| A | 1–4 | | **chọn** |
| B | 3–5 | 4 | bỏ, vì 3 < 4 |
| C | 0–6 | 4 | bỏ, vì 0 < 4 |
| D | 5–7 | 4 | **chọn** |
| E | 5–9 | 7 | bỏ, vì 5 < 7 |
| F | 8–9 | 7 | **chọn** |

Được **3** việc: A, D, F.

@mã 3.2

**Hai quy tắc nghe hợp lý nhưng sai:**

*Bắt đầu sớm trước.* Việc dài ở trên bắt đầu sớm nhất, chiếm hết ngày:

```dothi
cỡ | 420 130
x | 0 10 | giờ
y | 0 3 |
vạch x |
vạch y |
đỏ | 0.5,2 9.5,2
đường | 1,1 3,1
đường | 4,1 6,1
đường | 7,1 9,1
```

*Ngắn nhất trước.* Việc ngắn ở trên nằm vắt giữa, phá cả hai việc dài:

```dothi
cỡ | 420 130
x | 0 10 | giờ
y | 0 3 |
vạch x |
vạch y |
đỏ | 4,2 6,2
đường | 0.5,1 4.7,1
đường | 5.3,1 9.5,1
```

## Bài đổi tiền

**Đề:** đổi số tiền $x$ bằng ít đồng nhất.

**Tham lam:** luôn lấy đồng lớn nhất còn vừa. Ví dụ đổi 68 với các đồng 1, 5, 10, 25, 100:

```mang
Lấy lần lượt
| !25 !25 !10 !5 !1 !1 !1
Còn lại
| 43 18 8 3 2 1 0
```

Mất 7 đồng, và đây là cách tốt nhất.

**Đổi bộ mệnh giá là có thể sai.** Đổi 10 với các đồng 1, 5, 7:

```mang
Tham lam: 4 đồng
| *7 *1 *1 *1
Tốt nhất: 2 đồng
| !5 !5
```

**Vì sao bộ 1, 5, 10, 25, 100 luôn đúng?** Trong lời giải tốt nhất:

- tối đa bốn đồng 1, vì năm đồng 1 đổi được một đồng 5
- tối đa một đồng 5, vì hai đồng 5 đổi được một đồng 10
- đồng 5 và đồng 10 cộng lại tối đa hai đồng
- tối đa ba đồng 25, vì bốn đồng 25 đổi được một đồng 100

Vậy chỉ dùng 1, 5, 10 thì được nhiều nhất $4+20=24$. Từ 25 trở lên **bắt buộc** phải có đồng 25. Các mức khác tương tự.

@mã 3.3

> **Mẹo:** đề cho bộ mệnh giá bất kỳ thì dùng quy hoạch động ở chương 4c, không dùng tham lam.

## Bài cái túi

**Đề:** mỗi vật có trọng lượng và giá trị, chọn vật bỏ vào túi chịu được $b$ sao cho tổng giá trị lớn nhất. Mỗi vật lấy hoặc bỏ, không cắt.

Cả ba cách tham lam tự nhiên đều **sai**:

| Xét trước | Túi | Các vật, dạng nặng / giá | Tham lam được | Tốt nhất |
|---|---|---|---|---|
| giá cao nhất | 19 | 14/20, 6/16, 10/8 | 20 | 16 + 8 = **24** |
| nhẹ nhất | 11 | 5/10, 6/16, 10/28 | 26 | **28** |
| giá trên cân cao nhất | 10 | 1/10, 10/99 | 10 | **99** |

Dòng cuối: vật nhẹ có tỉ lệ tốt nhất nên được lấy trước, và vật 99 không còn chỗ.

**Chạy cả ba rồi lấy kết quả tốt nhất** vẫn chưa chắc tối ưu, nhưng luôn được **ít nhất một nửa** mức tối ưu.

@mã 3.4

> **Mẹo:** nếu đề cho phép **cắt nhỏ** vật thì xét theo giá trên cân là tối ưu.

## Cách chứng minh tham lam đúng

**Lập luận đổi chỗ:** lấy một lời giải tối ưu, đổi dần từng phần cho giống lời giải tham lam mà không làm nó tệ đi.

Với bài chọn việc:

1. Giả sử hai lời giải giống nhau ở $r$ việc đầu, khác nhau từ việc thứ $r+1$.
2. Tham lam chọn việc kết thúc sớm nhất, nên việc của nó xong **không muộn hơn** việc của lời giải tối ưu.
3. Vậy thay được việc thứ $r+1$ mà không đè lên các việc sau.
4. Số việc không đổi, lời giải mới vẫn tối ưu và giống tham lam thêm một việc.
5. Lặp lại tới khi giống hoàn toàn. Suy ra tham lam tối ưu.

```mang
Đổi việc thứ 3 của lời giải tối ưu
tham lam | !A !D !F
tối ưu | !A !D *G
sau khi đổi | !A !D !F
```

## Dạng bài và cách nhận ra

| Dấu hiệu trong đề | Sắp xếp theo |
|---|---|
| nhiều việc nhất, không chồng nhau | giờ kết thúc tăng |
| túi được cắt nhỏ | giá trên cân giảm |
| ghép hai cái nhỏ nhất nhiều lần | dùng `priority_queue` lấy nhỏ nhất |
| nối mọi đỉnh với chi phí nhỏ nhất | trọng số cạnh tăng, thuật toán Kruskal |

**Cách làm chung:** nghĩ một quy tắc, thử phá nó bằng ví dụ 3 phần tử, không phá được thì chứng minh bằng đổi chỗ.

## Lỗi in trong slide

- Slide 5: Kruskal ghi sắp xếp cạnh giảm dần, đúng là **tăng dần**.
- Slide 28: ghi có 3 đồ vật nhưng bảng chỉ có 2.
- Slide 33–34: chữ nói xét việc nhiều mâu thuẫn trước, hình lại minh họa ít mâu thuẫn trước. Cả hai đều không tối ưu.

## Tra trong bài giảng

| Mục | Tuần 6, slide |
|---|---|
| Sơ đồ, chứng minh | 4–12 |
| Đổi tiền | 14–20 |
| Cái túi | 22–30 |
| Chọn việc | 32–37 |
