# Kiến trúc ExamOS

Ứng dụng web chạy local, không backend, không tài khoản. Kế hoạch đã duyệt: [KE-HOACH.md](KE-HOACH.md).

## Luồng dữ liệu

```text
knowledge-base/data/*.json ──(scripts/build-data.mjs: kiểm lược đồ, tách theo môn)──> .generated/kb/*.json ──> src/lib/kb.ts
content/                   ──(scripts/solutions.mjs, chung bước trên)──┘
knowledge-base/assets/     ──(scripts/serve-files.mjs, chỉ đọc)──> /kb-assets/…
input-materials/*.pdf      ──(scripts/serve-files.mjs, chỉ đọc)──> /materials/…#page=N
IndexedDB "examos"         <──> src/lib/db.ts
```

- Kiến thức và dữ liệu cá nhân tách rời: `kb.ts` chỉ đọc, `db.ts` chỉ lưu `id` của câu, bài, thẻ. Cập nhật Knowledge Base rồi mở lại ứng dụng là đủ, tiến độ không mất.
- `core.json` (môn, chương, đề, lịch, nguồn) tải ngay. Câu hỏi `q-<môn>.json`, bài học `s-<môn>.json` và dạng bài `d-<môn>.json` tải khi cần.
- Cổng cố định `5180`: IndexedDB gắn với địa chỉ `http://localhost:5180`. Đổi cổng hoặc trình duyệt sẽ không thấy dữ liệu cũ; dùng sao lưu để chuyển.
- Máy chủ `scripts/start.mjs` chỉ nghe trên `localhost`.

## Nội dung viết thêm: `content/`

Lớp này đè lên Knowledge Base khi tạo dữ liệu, không sửa tệp gốc. Mã câu, bài, chương hoặc hình không tồn tại thì bước tạo dữ liệu dừng và báo lỗi.

| Tệp | Nội dung | Cách viết |
|---|---|---|
| `loi-giai/*.md` | lời giải từng câu | `## <id câu>` rồi Markdown. `@trang 1,2` ghi trang tài liệu gốc, `@như <id câu>` dùng lại lời giải của bài giống hệt |
| `sua-de.md` | sửa cách hiện đề | `## <id câu>`, `@ẩn tệp1, tệp2` bỏ hình lộ đáp án, phần còn lại thay chữ của đề |
| `bai-hoc/<id bài>.md` | phần bài tập nối vào cuối bài | dòng đầu `@thay` thì thay hẳn bài gốc, `@nhớ …` là một ý trong khung trọng tâm, `@mã 3.2: hàmA` chèn mã C++ của mục 3.2 trong bài gốc |
| `dang-bai.md` | gom câu theo dạng | cách viết ghi ở đầu tệp |

Hình vẽ bằng khối mã trong Markdown: `song` (dạng sóng mã đường truyền), `mang` (dãy ô), `uc` (biểu đồ use case), `dothi` (đồ thị hàm số), `svg` và `mermaid`. Bốn loại đầu nằm ở `src/lib/figures.ts`.

**Xếp hạng dạng bài:** đếm số bộ đề thi khác nhau có dạng đó, bằng nhau thì so số câu từng ra thi, rồi tổng số câu. Dòng `gộp đề` khiến các bản trùng hoặc ảnh chụp lẻ chỉ tính một lần, `bỏ đề` loại đề ngoài chương trình. Câu không thuộc dạng nào là câu lý thuyết, gom theo chương.

## Thư mục

| Đường dẫn | Nội dung |
|---|---|
| `src/lib/` | logic không phụ thuộc giao diện: chấm điểm, lặp lại ngắt quãng, lịch, thống kê, sao lưu |
| `src/ui/` | thành phần theo cách làm của shadcn/ui: mã nằm trong dự án, hành vi lấy từ Radix |
| `src/components/` | Markdown, câu hỏi, nguồn, khung trang |
| `src/pages/` | mỗi trang một tệp, tải theo nhu cầu |
| `scripts/` | dữ liệu, máy chủ, quét nội dung |
| `tests/` | `*.test.ts` cho logic, `e2e.mjs` chạy trên trình duyệt thật |

## Bảng IndexedDB

| Bảng | Khóa | Nội dung |
|---|---|---|
| `attempts` | `id` | từng lượt trả lời: câu, điểm 0–1, tự chấm hay máy chấm, thời gian |
| `sessions` | `id` | phiên luyện và thi: danh sách câu, bài làm, giờ bắt đầu, giờ nộp |
| `lessons` | `lessonId` | đang đọc / đã học, vị trí cuộn |
| `cards` | `id` | trạng thái lặp lại ngắt quãng của thẻ |
| `notes`, `marks` | `id`, `qid` | ghi chú, câu đánh dấu |
| `events` | `id` | buổi học trên lịch |
| `time` | `ngày\|môn\|loại` | số giây học thật |
| `examDates` | `id` | ngày thi người dùng thêm hoặc sửa, đè lên lịch gốc |
| `settings` | `key` | cài đặt |

## Quy ước chấm

- Trắc nghiệm: chọn đúng và đủ mới được điểm. Câu có `accept_any` chỉ cần một trong các đáp án.
- Tự luận, trả lời ngắn, lập trình: người học tự chấm 0 / 0,5 / 1 sau khi xem đáp án.
- Trắc nghiệm chưa có đáp án hoặc đề không có phương án đúng: hiện nhãn, không tính điểm.
- Độ khó có sẵn được giữ nguyên. Câu thiếu độ khó được ước lượng từ ít nhất 2 lượt làm và luôn ghi "ước lượng".

## Giao diện

Ý tưởng là tờ lịch bloc: giấy xám lạnh, mực xanh đen, xanh lá cho ngày thường, **đỏ chỉ dành cho ngày thi, mức hay ra thi và câu sai**. Mỗi môn có một màu cố định trên mọi nhãn và biểu đồ. Chữ: Be Vietnam Pro; số lớn: Big Shoulders Display; mã: JetBrains Mono. Phông đóng gói sẵn nên không cần mạng. Màu khai báo ở đầu `src/index.css`.

## Lệnh

`npm start` chạy bản hoàn chỉnh · `npm run dev` khi sửa mã · `npm test` kiểm thử logic · `npm run scan` quét công thức, ảnh, sơ đồ của toàn bộ nội dung · `npm run e2e` kiểm thử trên Edge/Chrome, thêm tên ca để chạy riêng.

Kiểm nội dung khi sửa `content/`: `node tests/mermaid.mjs` dựng thử mọi sơ đồ, `python -X utf8 tests/code-cpp.py` biên dịch mã C++ và chấm bằng test của đề, `python -X utf8 tests/code-loigiai.py` chạy thử mã Python. Chụp để xem bằng mắt: `node tests/shot-bai.mjs <môn>/<id bài>`, `node tests/shot-sol.mjs <môn>:<chữ trong đề>`, `node tests/shot-hinh.mjs <ra.png> <tệp.md>`.

## Bản đưa lên mạng (Railway)

- `railway.json` chạy `scripts/prod.mjs`. Bản chạy trên máy vẫn dùng `scripts/start.mjs`, không có trang quản trị.
- Trang `/admin` đếm, chặn, gỡ chặn thiết bị. Mật khẩu là biến `ADMIN_PASSWORD`, tên đăng nhập gõ gì cũng được. Không đặt biến thì trang tắt.
- Danh sách thiết bị nằm ở `devices.json` trong volume (hoặc `DATA_DIR`). Không gắn volume thì mất sau mỗi lần triển khai.
- Thiết bị được nhận ra bằng cookie, nên xóa dữ liệu duyệt web hoặc đổi trình duyệt sẽ thành thiết bị mới.
- Tài khoản (`src/lib/profiles.ts`) không có mật khẩu, mỗi tài khoản một kho IndexedDB trên thiết bị đó.
