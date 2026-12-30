@nhớ **Bell–LaPadula** giữ bí mật: thông tin chỉ chảy **lên**.
@nhớ **Biba** giữ toàn vẹn: thông tin chỉ chảy **xuống**.
@nhớ ACL là một **cột** của ma trận, gắn với tài nguyên. C-List là một **hàng**, gắn với người dùng.
@nhớ Muốn mở file cần quyền `x` trên **mọi thư mục** trong đường dẫn.
@nhớ Chương trình setuid của root mà bị tràn bộ đệm thì kẻ tấn công có quyền root.

## Bài tập: quy tắc cần nhớ

| Mô hình | Bảo vệ | Được đọc | Được ghi |
|---|---|---|---|
| Bell–LaPadula | bí mật | mức **thấp hơn hoặc bằng** mình | mức **cao hơn hoặc bằng** mình |
| Biba | toàn vẹn | mức **cao hơn hoặc bằng** mình | mức **thấp hơn hoặc bằng** mình |

Hai mô hình ngược hẳn nhau. Nhớ một cái là suy ra cái kia.

## Dạng 1: lập ma trận quyền theo nhãn

**Cách giải:**

1. Xếp các mức từ cao xuống thấp.
2. Với mỗi ô, so mức **người** với mức **tệp**.
3. Cùng mức thì được cả đọc và ghi. Khác mức thì tra bảng trên.

**Ví dụ.** Lan mức Tối mật, Minh mức Mật, Hoa mức Thường. Tệp X mức Tối mật, Y mức Mật, Z mức Thường.

```mermaid
flowchart BT
  Z["Thường: Hoa, tệp Z"] -->|"Bell–LaPadula: thông tin chỉ đi lên"| Y["Mật: Minh, tệp Y"] --> X["Tối mật: Lan, tệp X"]
```

**Theo Bell–LaPadula:**

| | X, Tối mật | Y, Mật | Z, Thường |
|---|---|---|---|
| Lan | rw | r | r |
| Minh | w | rw | r |
| Hoa | w | w | rw |

**Theo Biba:** đổi chỗ r và w ở mọi ô khác đường chéo.

| | X | Y | Z |
|---|---|---|---|
| Lan | rw | w | w |
| Minh | r | rw | w |
| Hoa | r | r | rw |

> **Dễ nhầm:** Hoa ghi được vào tệp Tối mật mà không đọc được. Nghe lạ nhưng đúng, vì ghi lên không làm lộ bí mật.

## Dạng 2: ACL hay Capability list

**Câu hỏi quyết định: danh sách quyền nằm ở đâu?**

| Ví dụ đời thường | Loại | Vì sao |
|---|---|---|
| Bảo vệ cầm danh sách khách mời, xem giấy tờ | ACL | danh sách nằm ở nơi được bảo vệ, cần kiểm danh tính |
| Đưa vé là được vào | Capability | quyền nằm trong tay người cầm, không hỏi tên |

**Tách ma trận:** từ bảng Bell–LaPadula ở dạng 1

- ACL của Y, lấy theo **cột**: Lan r, Minh rw, Hoa w
- Capability của Minh, lấy theo **hàng**: X w, Y rw, Z r

| Việc | ACL | Capability |
|---|---|---|
| Ai đọc được tệp này? | nhanh | phải hỏi mọi người |
| Người này có những quyền gì? | phải duyệt mọi tệp | nhanh |
| Thu hồi quyền trên một tệp | dễ | khó |

## Dạng 3: quyền trong Unix

**Cách giải:** mỗi nhóm ba ký tự cộng r = 4, w = 2, x = 1.

```mang
| r w x r - x r - -
giá trị | 4 2 1 4 0 1 4 0 0
| !7 _ _ !5 _ _ !4 _ _
```

`rwxr-xr--` là **754**: chủ sở hữu làm mọi việc, nhóm đọc và chạy, người khác chỉ đọc.

**Xét quyền theo thứ tự và dừng ngay ở nhóm khớp đầu tiên:** chủ sở hữu, nhóm, người khác. Với quyền 047, chủ sở hữu **không** đọc được tệp của chính mình, dù người khác đọc được.

**setuid:** tệp `passwd` thuộc root, có setuid. Ai chạy thì tiến trình có Effective UID là root, nhờ vậy ghi được tệp mật khẩu.

## Dạng 4: GRANT và REVOKE

**Ví dụ.** An cấp quyền đọc cho Bình kèm GRANT OPTION, Bình cấp tiếp cho Chi. An thu hồi quyền của Bình.

```mermaid
flowchart LR
  A((An)) -->|cấp| B((Bình)) -->|cấp tiếp| C((Chi))
```

Chi cũng mất quyền, vì quyền của Chi bắt nguồn từ Bình. Nếu Chi còn được An cấp trực tiếp thì vẫn giữ.

**Vì sao DAC không ngăn được lan truyền?** Bình đọc được thì có thể **chép** sang tệp mới do Bình sở hữu rồi chia sẻ tùy ý. Muốn chặn phải dùng mô hình có nhãn như Bell–LaPadula.

## Dạng 5: RBAC

- Quyền gắn vào **vai trò**, người dùng nhận vai trò.
- Trong một phiên, người dùng bật một phần vai trò của mình, theo nguyên tắc tối thiểu hóa quyền.

**Ví dụ lợi ích.** 200 nhân viên, 5 vai trò, mỗi vai trò 40 quyền. Gán thẳng cần tới $200\cdot40=8000$ dòng. Dùng RBAC cần $200+5\cdot40=400$ dòng nếu mỗi người một vai trò.
