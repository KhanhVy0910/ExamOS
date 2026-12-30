@nhớ **Phân trang:** địa chỉ chia cho cỡ trang, thương là số trang, dư là độ lệch.
@nhớ **Phân đoạn:** độ lệch phải nhỏ hơn độ dài đoạn, nếu không là lỗi truy nhập.
@nhớ Những lần nạp trang đầu tiên vào khung còn trống **cũng tính** là lỗi trang.
@nhớ FIFO có thể lỗi nhiều hơn khi thêm khung trang, LRU và OPT thì không.
@nhớ Có TLB, thời gian truy nhập trung bình là $\alpha(t_{TLB}+t_m)+(1-\alpha)(t_{TLB}+2t_m)$.

## Bài tập: công thức cần dùng

| Cần | Công thức |
|---|---|
| Số hiệu trang, độ lệch | thương và dư khi chia địa chỉ cho cỡ trang |
| Địa chỉ vật lý, phân trang | $f\cdot2^k+d$ |
| Địa chỉ vật lý, phân đoạn | $A+d$, chỉ khi $d<L$ |
| Số bit độ lệch | $\log_2(\text{cỡ trang})$ |
| Số bit số trang | số bit địa chỉ − số bit độ lệch |
| Cỡ bảng trang | $2^{\text{bit số trang}}\times\text{cỡ một phần tử}$ |
| Thời gian truy nhập có TLB | $\alpha(t_{TLB}+t_m)+(1-\alpha)(t_{TLB}+2t_m)$ |

## Dạng 1: đổi địa chỉ trong phân trang

**Ví dụ.** Trang 4096 byte, địa chỉ logic 10000, trang 2 nằm ở frame 5.

1. $10000=2\cdot4096+1808$, vậy $p=2$, $d=1808$.
2. Địa chỉ vật lý $5\cdot4096+1808=$ **22288**.

```mang
địa chỉ logic | *trang_2 độ_lệch_1808
địa chỉ vật lý | !frame_5 độ_lệch_1808
```

Độ lệch **giữ nguyên**, chỉ thay số trang bằng số frame.

> **Mẹo:** địa chỉ cho dạng hex và trang 4 KB thì ba chữ số cuối là độ lệch. `2710h`: trang 2, độ lệch `710h`.

## Dạng 2: số bit và cỡ bảng trang

**Ví dụ.** Địa chỉ logic 32 bit, trang 4 KB, mỗi phần tử bảng trang 4 byte.

```mang
32 bit
| *số_trang:_20_bit độ_lệch:_12_bit
```

- $4\text{ KB}=2^{12}$ nên độ lệch 12 bit, số trang $32-12=20$ bit.
- Bảng trang có $2^{20}$ phần tử, chiếm $2^{20}\cdot4=$ **4 MB**.

## Dạng 3: đổi địa chỉ trong phân đoạn

**Cách giải:** so độ lệch với độ dài đoạn **trước**, rồi mới cộng.

| Đoạn | Địa chỉ đầu | Độ dài |
|---|---|---|
| 0 | 1000 | 500 |
| 1 | 3000 | 200 |

| Địa chỉ | Kiểm tra | Kết quả |
|---|---|---|
| ⟨0, 430⟩ | 430 < 500 | 1430 |
| ⟨1, 200⟩ | 200 không nhỏ hơn 200 | **lỗi** |

> **Dễ nhầm:** độ lệch đúng bằng độ dài đã là lỗi, vì độ lệch đếm từ 0.

## Dạng 4: thay trang

**Cách giải:** kẻ bảng, mỗi cột một lần truy nhập. Ghi trang trong các frame, đánh dấu cột có lỗi. Nạp vào frame trống **cũng là lỗi**.

**Ví dụ.** Dãy 1 2 3 4 1 2 5 1 2 3 4 5, ba frame. Ô vàng là trang vừa nạp do lỗi.

**FIFO:** thay trang **vào sớm nhất**.

```mang
truy nhập | 1 2 3 4 1 2 5 1 2 3 4 5
frame 1 | *1 1 1 *4 4 4 *5 5 5 5 5 5
frame 2 | _ *2 2 2 *1 1 1 1 1 *3 3 3
frame 3 | _ _ *3 3 3 *2 2 2 2 2 *4 4
```

**9** lỗi.

**LRU:** thay trang **lâu nhất chưa dùng**, nhìn ngược về bên trái.

```mang
truy nhập | 1 2 3 4 1 2 5 1 2 3 4 5
frame 1 | *1 1 1 *4 4 4 *5 5 5 *3 3 3
frame 2 | _ *2 2 2 *1 1 1 1 1 1 *4 4
frame 3 | _ _ *3 3 3 *2 2 2 2 2 2 *5
```

**10** lỗi.

**OPT:** thay trang **lâu nữa mới dùng**, nhìn về bên phải.

```mang
truy nhập | 1 2 3 4 1 2 5 1 2 3 4 5
frame 1 | *1 1 1 1 1 1 1 1 1 *3 *4 4
frame 2 | _ *2 2 2 2 2 2 2 2 2 2 2
frame 3 | _ _ *3 *4 4 4 *5 5 5 5 5 5
```

**7** lỗi, ít nhất có thể.

> **Dễ nhầm:** trong FIFO, dùng lại một trang **không** làm nó mới hơn. Trong LRU thì có.

## Dạng 5: cấp phát Buddy

**Cách giải:** làm tròn lên lũy thừa của 2, chia đôi vùng trống tới khi vừa. Lấy vùng trống nhỏ nhất đủ dùng.

**Ví dụ.** Bộ nhớ 256K, xin A 20K, B 60K, C 35K.

```mang
Ban đầu
| 256K
A cần 32K: chia 256 → 128 → 64 → 32
| !A:32K 32K 64K 128K
B cần 64K: có sẵn
| !A:32K 32K !B:64K 128K
C cần 64K: chia 128
| !A:32K 32K !B:64K !C:64K 64K
```

Lãng phí bên trong: $12+4+29=45$K.

**Khi trả:** chỉ ghép hai nửa **cùng tách từ một khối**. Trả A thì ghép được với ô 32K cạnh nó thành 64K, nhưng chưa ghép tiếp được vì B còn dùng.

## Dạng 6: chọn vùng trống

**Ví dụ.** Các vùng trống 100K, 500K, 200K, 300K, xin 180K:

```mang
First-fit: vùng đầu tiên đủ
| 100K !500K 200K 300K
Best-fit: vùng nhỏ nhất đủ
| 100K 500K !200K 300K
Worst-fit: vùng lớn nhất
| 100K !500K 200K 300K
```

## Dạng 7: thời gian truy nhập trung bình

**Ví dụ.** TLB 20 ns, bộ nhớ 100 ns, tỉ lệ trúng 90%:

- Trúng: $20+100=120$ ns.
- Trượt: $20+100+100=220$ ns, vì phải đọc thêm bảng trang.
- Trung bình: $0{,}9\cdot120+0{,}1\cdot220=$ **130 ns**.

*Công thức có TLB là phần bổ sung, bài giảng chỉ nêu tỉ lệ trúng khoảng 98%.*
