## Bài tập: quy tắc cần nhớ

| Mã | Quy tắc vẽ một câu | Số mức |
|---|---|---|
| NRZ-L | 1 ở trên, 0 ở dưới | 2 |
| NRZ-I | gặp 1 thì đảo, gặp 0 giữ nguyên | 2 |
| Manchester | giữa bit: 1 đi lên, 0 đi xuống | 2 |
| Manchester vi sai | giữa bit luôn đảo, đầu bit chỉ đảo khi gặp **0** | 2 |
| AMI | 0 nằm giữa, 1 lần lượt lên rồi xuống | 3 |
| Giả tam phân | 1 nằm giữa, 0 lần lượt lên rồi xuống | 3 |
| MLT-3 | gặp 1 thì đi bước kế trong vòng $0,+V,0,-V$ | 3 |

## Dạng 1: vẽ tín hiệu từ chuỗi bit

**Cách giải:**

1. Kẻ các vạch dọc chia đều từng bit, ghi bit lên trên.
2. Ghi rõ quy ước và mức ban đầu.
3. Vẽ từng bit theo quy tắc. Mã có nhớ thì nhìn mức ngay trước.
4. Đọc ngược lại từ hình để kiểm tra.

**Ví dụ.** Chuỗi 1 0 1 1 0 0 0 1, mức trước đó là thấp.

```song
bit | 1 0 1 1 0 0 0 1
NRZ-L
NRZ-I
Manchester
Manchester vi sai (trước thấp)
```

**Làm mẫu Manchester vi sai:**

| Bit | Trước đó | Đầu bit | Nửa đầu | Nửa sau |
|---|---|---|---|---|
| 1 | thấp | không đảo | thấp | cao |
| 0 | cao | đảo | thấp | cao |
| 1 | cao | không đảo | cao | thấp |
| 1 | thấp | không đảo | thấp | cao |

> **Dễ nhầm:** hai mức ban đầu khác nhau cho hai hình lộn ngược nhau và cả hai đều đúng. Đề không cho thì tự nêu giả thiết.

## Dạng 2: vẽ mã ba mức

Cùng chuỗi bit trên, mức ban đầu 0 V:

```song
bit | 1 0 1 1 0 0 0 1
AMI
Giả tam phân
MLT-3
```

- **AMI:** các bit 1 lần lượt là $+V,-V,+V,-V$.
- **MLT-3:** mỗi bit 1 đi một bước $+V,0,-V,0$. Bit 0 đứng yên nên có thể nằm lại ở bất kỳ mức nào.

## Dạng 3: đọc chuỗi bit từ hình vẽ

| Mã | Nhìn vào đâu |
|---|---|
| NRZ-L | độ cao của từng ô |
| NRZ-I | vạch **đầu** ô: có đảo là 1 |
| Manchester | **giữa** ô: đi lên là 1 |
| Manchester vi sai | vạch **đầu** ô: có đảo là 0 |
| AMI | ô nằm ở 0 V là bit 0 |

**Ví dụ.** Hình dưới là Manchester vi sai, mức trước đó thấp. Đọc ra chuỗi 0 1 1 0 1:

```song
bit | 0 1 1 0 1
Manchester vi sai (trước thấp)
```

> **Mẹo:** Manchester vi sai không cần quan tâm giữa ô, vì chỗ đó lúc nào cũng đảo.

## Dạng 4: tốc độ bit và tốc độ tín hiệu

| Mã | Số đơn vị tín hiệu cho một bit | 10 Mbps cần |
|---|---|---|
| NRZ, AMI, MLT-3 | 1 | 10 Mbaud |
| Manchester, Manchester vi sai | 2 | 20 Mbaud |

**Mã khối $n$B/$m$B:** tốc độ trên dây $=R\cdot\dfrac mn$.

- 4B/5B, dữ liệu 100 Mbps: trên dây $100\cdot\dfrac54=125$ Mbaud, lãng phí 20%.
- 64B/66B, dữ liệu 10 Gbps: trên dây $10\cdot\dfrac{66}{64}=10{,}3125$ Gbaud, chỉ lãng phí khoảng 3%.

## Dạng 5: chọn mã, giải thích ưu nhược điểm

**Bốn tiêu chí để viết đủ ý:**

| Tiêu chí | NRZ-L | Manchester | AMI |
|---|---|---|---|
| Đồng bộ khi bit lặp | kém | tốt, luôn đổi mức | kém khi nhiều 0 |
| Thành phần một chiều | có | không | không |
| Băng thông | nhỏ | gấp đôi | nhỏ |
| Phát hiện lỗi | không | thiếu đổi mức giữa bit | hai xung liền cùng dấu |

**Ví dụ câu hỏi:** vì sao Ethernet 10 Mbps dùng Manchester nhưng 100 Mbps thì không?

1. Manchester giữ đồng bộ tốt vì bit nào cũng có một lần đổi mức.
2. Đổi lại phải phát 2 đơn vị tín hiệu cho mỗi bit. Ở 100 Mbps cần tới 200 Mbaud, quá sức cáp đồng thông dụng.
3. Vì vậy dùng 4B/5B để tránh chuỗi 0 dài, kết hợp MLT-3 để giảm tần số.
