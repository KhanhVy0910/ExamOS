@nhớ **Virus** bám vào chương trình khác, **worm** tự lan qua mạng, **trojan** giả dạng phần mềm hữu ích.
@nhớ **Đa hình** đổi lớp vỏ mã hóa, **siêu đa hình** đổi chính mã lệnh.

## Bài tập: cây quyết định

```mermaid
flowchart TD
  A{Có tự lan sang nơi khác?} -->|không| T[Trojan]
  A -->|có| B{Cần bám vào tệp khác và chờ người dùng mở?}
  B -->|có| V[Virus]
  B -->|không, tự lan qua mạng| W[Sâu]
```

Ransomware, spyware, rootkit là tên theo **hành vi**, có thể đi kèm bất kỳ loại nào ở trên. WannaCry vừa là sâu vừa là ransomware.

## Dạng 1: nhận dạng qua mô tả

| Mô tả | Loại |
|---|---|
| Trò chơi miễn phí, cài xong thì mở cửa hậu | trojan |
| Lây sang mọi tệp .exe trong máy khi chạy | virus |
| Tự quét cổng 445 rồi chép mình sang máy khác | sâu |
| Che tiến trình và tệp khỏi trình quản lý | rootkit |
| Xóa dữ liệu đúng ngày nhân viên bị sa thải | logic bomb |

## Dạng 2: đa hình và siêu đa hình

```mang
Đa hình: thân giống nhau, vỏ mã hóa khác nhau
bản 1 | *giải_mã ~thân_khóa_1
bản 2 | *giải_mã ~thân_khóa_2
Siêu đa hình: chính mã lệnh được viết lại
bản 1 | !mã_kiểu_A
bản 2 | !mã_kiểu_B
```

| | Đa hình | Siêu đa hình |
|---|---|---|
| Sau khi giải mã trong bộ nhớ | thân **giống hệt** | vẫn khác nhau |
| Cách phát hiện | dấu hiệu của bộ giải mã, hoặc cho chạy rồi so | theo **hành vi** |

## Dạng 3: tốc độ lan của sâu

Giai đoạn đầu số máy nhiễm tăng gấp đôi sau mỗi khoảng $T$:

$$N(t)=N_0\cdot2^{t/T}$$

**Ví dụ.** SQL Slammer gấp đôi mỗi 8,5 giây. Từ 1 máy lên khoảng 65.000 máy cần 16 lần gấp đôi, tức $16\cdot8{,}5=136$ giây.

*Công thức chỉ đúng lúc đầu, khi còn nhiều máy chưa nhiễm. Đây là phần suy ra thêm từ số liệu của bài giảng.*

**Ý nghĩa:** hơn hai phút thì con người không kịp phản ứng, nên phải phòng từ trước bằng bản vá và chặn cổng.

## Dạng 4: chọn cách phân tích

| Tình huống | Chọn |
|---|---|
| Cần biết nhanh mẫu này kết nối đi đâu | động, chạy trong sandbox |
| Mã độc nằm im khi thấy máy ảo | tĩnh, dịch ngược |
| Cần biết điều kiện kích hoạt ẩn | tĩnh |
