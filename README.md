# ExamOS

Web ôn thi cuối kỳ chạy trên máy tính của bạn: bài học, luyện câu hỏi, thi thử có giờ, thẻ ghi nhớ, lịch học kéo thả và theo dõi tiến độ. Không cần tài khoản. Sau lần cài đầu tiên, không cần mạng.

## Chạy trên máy (Windows)

### 1. Cài một lần

- **Node.js** bản 22.12 trở lên (hoặc 20.19 trở lên trong dòng 20): tải bản LTS tại https://nodejs.org
- **Trình duyệt** Chrome hoặc Edge
- **Git**, chỉ cần khi tải mã nguồn về máy mới: https://git-scm.com

### 2. Tải mã nguồn

Bỏ qua bước này nếu máy đã có thư mục ExamOS.

```bash
git clone -c core.longpaths=true -b knowledge-base-data https://github.com/KhanhVy0910/ExamOS.git
```

- Chạy ở thư mục có đường dẫn ngắn, ví dụ ổ `E:\`. Một số tệp PDF có tên rất dài, thiếu `core.longpaths=true` thì Windows có thể báo `Filename too long` và tải thiếu tệp.
- `-b knowledge-base-data` là nhánh đầy đủ, nặng vài trăm MB do có tài liệu gốc.
- Chỉ cần chạy web thì tải nhánh `main` cho nhẹ: `git clone --single-branch https://github.com/KhanhVy0910/ExamOS.git`. Bản đó không mở được PDF gốc từ lời giải.

### 3. Mở ứng dụng

Vào thư mục `app`, bấm đúp **`ExamOS.bat`**.

- Lần đầu, máy tự cài thư viện (cần mạng) rồi dựng giao diện, mất khoảng 2 phút trở lên tùy mạng. Lỡ đóng giữa chừng thì mở lại, máy cài lại từ đầu.
- Trình duyệt tự mở http://localhost:5180
- Giữ cửa sổ đen mở trong lúc học. Đóng cửa sổ đó là tắt ứng dụng.

Muốn chạy bằng lệnh:

```bash
cd ExamOS/app
npm ci
npm start
```

`npm ci` chỉ cần chạy lần đầu, hoặc khi `package-lock.json` thay đổi.

## Cập nhật bản mới

Đóng cửa sổ đen, chạy lệnh sau trong thư mục ExamOS, rồi mở lại `ExamOS.bat`. Tiến độ học được giữ nguyên.

```bash
git pull
```

Nếu bản mới dùng thêm thư viện, `ExamOS.bat` tự cài (cần mạng).

## Sao lưu dữ liệu học

Tiến độ, lịch, ghi chú nằm trong trình duyệt bạn dùng để mở web, **không** nằm trong thư mục này và không được đẩy lên GitHub. Xóa dữ liệu duyệt web hoặc đổi trình duyệt là không còn thấy.

- **Sao lưu:** Cài đặt → Dữ liệu của bạn → Tải bản sao lưu.
- **Chuyển máy hoặc trình duyệt:** mở ExamOS ở nơi mới, vào cùng mục đó, chọn Khôi phục từ tệp.

## Khi gặp lỗi

| Hiện tượng | Cách xử lý |
|---|---|
| `git clone` báo `Filename too long` | Xóa thư mục vừa tải, chạy lại đúng lệnh ở bước 2 |
| Báo cần cài Node.js | Cài Node.js, rồi mở lại `ExamOS.bat` |
| Báo cài đặt lỗi ở lần đầu | Kiểm tra mạng rồi mở lại `ExamOS.bat`, máy tự cài lại từ đầu |
| Trang không mở được | Kiểm tra cửa sổ đen còn mở không, rồi vào http://localhost:5180 |
| Không thấy tiến độ cũ | Mở đúng trình duyệt đã dùng trước đó, đúng địa chỉ `http://localhost:5180` |
| Cổng 5180 bị phần mềm khác chiếm | Tắt phần mềm đó. Nên giữ nguyên cổng, vì đổi cổng thì web không thấy dữ liệu cũ |

## Cho người sửa mã

Chạy trong thư mục `app`:

| Lệnh | Việc |
|---|---|
| `npm run dev` | Chạy chế độ phát triển, tự cập nhật khi sửa mã (đóng `ExamOS.bat` trước vì dùng chung cổng) |
| `npm test` | Kiểm thử logic |
| `npm run e2e` | Kiểm thử trên trình duyệt Edge |
| `npm run scan` | Quét lỗi công thức và ảnh trong toàn bộ nội dung |

## Cấu trúc thư mục

| Thư mục | Nội dung |
|---|---|
| `app/` | Mã nguồn web. Xem [kiến trúc](app/docs/KIEN-TRUC.md) và [kế hoạch](app/docs/KE-HOACH.md) |
| `knowledge-base/` | Bài học, câu hỏi, thẻ, lịch thi mà web đọc |
| `input-materials/` | Tài liệu gốc, web dùng để mở đúng trang bài giảng |
| `claude-knowledge/`, `antigravity-knowledge/` | Dữ liệu trung gian khi xử lý tài liệu |
| `orchestration/`, `reports/` | Phân công và báo cáo xử lý tài liệu |
