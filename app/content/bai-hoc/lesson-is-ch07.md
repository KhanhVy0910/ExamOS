## Bài tập: hình cần thuộc

Stack của một hàm có hai bộ đệm, địa chỉ tăng từ trái sang phải:

```mang
Ghi tràn buf2 sẽ đè lần lượt sang phải
| ~buf2[8] *buf1[8] *SFP *RIP *tham_số
byte | 8 8 4 4 …
```

Biến khai báo **trước** thường nằm ở địa chỉ **cao hơn**, tức gần RIP hơn.

## Dạng 1: tràn bộ đệm đè lên những gì

**Cách giải:**

1. Vẽ stack: tham số, RIP, SFP, rồi các biến theo thứ tự khai báo.
2. Dữ liệu tràn đi về phía địa chỉ **cao**.
3. Mọi thứ nằm phía trên bộ đệm bị đe dọa, phía dưới thì không.

**Ví dụ.**

```c
void f(char *s) {
    char buf1[8];
    char buf2[8];
    strcpy(buf2, s);
}
```

- Tràn `buf2` đè `buf1`, SFP, RIP
- Tràn `buf1` chỉ đè SFP, RIP, không chạm `buf2`

> **Dễ nhầm:** trình biên dịch thật có thể sắp xếp lại hoặc chèn thêm khoảng trống. Bài thi dùng cách xếp như slide.

## Dạng 2: tính số byte để đè địa chỉ trả về

**Ví dụ.** Với hàm trên, ghi vào `buf2`:

- Tới RIP: $8+8+4=20$ byte
- Thêm 4 byte địa chỉ mới, tổng 24 byte
- Muốn nhảy tới `0xbffff120`, bốn byte cuối viết ngược: `20 f1 ff bf`

```mang
| ~8_byte ~8_byte ~4_byte *20 *f1 *ff *bf
```

**Có canary 4 byte** nằm giữa biến và SFP thì khoảng cách thành 24 byte, và ghi qua canary sẽ bị phát hiện khi hàm trả về.

**Đoán canary:** canary 4 byte có $2^{32}$ giá trị, trung bình phải thử $2^{31}$ lần nếu các lần thử không trùng nhau.

## Dạng 3: tìm và sửa lỗi trong đoạn mã

| Dấu hiệu | Lỗi | Sửa |
|---|---|---|
| `gets`, `strcpy`, `strcat`, `sprintf` | tràn bộ đệm | `fgets`, `strlcpy`, `strlcat`, `snprintf` |
| `printf(s)` | xâu định dạng | `printf("%s", s)` |
| `i <= n` khi duyệt mảng $n$ phần tử | vượt một phần tử | `i < n` |
| so sánh `int` rồi truyền vào `size_t` | số âm thành số rất lớn | kiểm tra cả cận dưới |
| `malloc(n * size)` | phép nhân tràn số | kiểm tra `n > SIZE_MAX / size` |
| dùng sau `free` | truy cập vùng đã giải phóng | gán NULL sau `free` |
| `free` một vùng do nơi khác giữ | con trỏ treo | quy định rõ ai sở hữu vùng nhớ |

**Ví dụ.**

```c
char *copy(const char *src, int len) {
    char *p = malloc(len + 1);
    memcpy(p, src, len);
    p[len] = 0;
    return p;
}
```

| Lỗi | Khi nào xảy ra |
|---|---|
| không kiểm tra `malloc` | hết bộ nhớ, ghi vào NULL |
| `len = -1` | cấp 0 byte nhưng `memcpy` hiểu là số khổng lồ |
| `len` lớn hơn độ dài thật của `src` | đọc quá vùng nhớ |

**Khung trả lời:** chỉ dòng lỗi, nêu đầu vào gây lỗi, nêu hậu quả, viết lại dòng đã sửa.

## Dạng 4: điều kiện truy cập an toàn

- **An toàn không gian:** với mảng $n$ phần tử, cần $0\le i<n$.
- **An toàn thời gian:** vùng nhớ đã cấp phát, đã khởi tạo, chưa giải phóng.

**Ví dụ tiền điều kiện.** Hàm `int get(int *a, size_t n, size_t i) { return a[i]; }` cần: `a != NULL`, `a` trỏ tới ít nhất `n` phần tử hợp lệ, `i < n`.

## Dạng 5: ghép biện pháp với cách vượt

| Biện pháp | Chặn được | Vẫn thua |
|---|---|---|
| Canary | ghi liên tục qua RIP | lộ canary, ghi thẳng tới địa chỉ chọn trước, tràn trên heap |
| Stack không thực thi | shellcode trên stack | return-to-libc, ROP |
| ASLR | địa chỉ viết cứng | lộ một địa chỉ, dò trên hệ 32 bit |

**Vì sao phải dùng cả ba?** Mỗi biện pháp chặn một bước của cuộc tấn công. Dùng đủ thì kẻ tấn công cần thêm lỗi lộ thông tin mới đi tiếp được.
