# Phân bố câu hỏi theo chương

Sinh tự động bởi `claude-knowledge/_pipeline/merge_kb.py`. "Trong đề thi" là số câu có mặt trong ít nhất một đề giữa kỳ, cuối kỳ hoặc ảnh đề. Đầy đủ chủ đề ở `data/question_stats.json`.

## Nhập môn kỹ thuật truyền thông

| Chương | Số câu | Trong đề thi | Chủ đề nhiều câu nhất |
|---|---|---|---|
| Chương 1: Giới thiệu kỹ thuật truyền thông | 50 | 16 | Giới thiệu kỹ thuật truyền thông (18); Dung lượng kênh Shannon (12); Ưu nhược điểm truyền thông số (4) |
| Chương 2: Tín hiệu | 70 | 30 | Tín hiệu (18); Tín hiệu năng lượng và công suất (8); Phép toán với tín hiệu (5) |
| Chương 3: Các hệ thống truyền thông kỹ thuật số | 42 | 10 | Hệ thống truyền thông số (16); Không gian Hamming (4); Tốc độ bit (4) |
| Chương 4: Không gian tín hiệu | 46 | 12 | Không gian tín hiệu (22); Năng lượng chùm tín hiệu (4); Nhiễu AWGN (4) |
| Chương 5: Quyết định tín hiệu | 34 | 4 | Lý thuyết ra quyết định (12); Vùng Voronoi (4); Xác suất hậu nghiệm (3) |
| Chương 6: Kiến trúc bộ thu | 38 | 9 | Bộ lọc phối hợp (19); Bộ thu tương quan (4); Tích chập (3) |
| Chương 7: Hiệu năng của hệ thống truyền thông | 30 | 8 | Hiệu năng bộ thu (10); Hiệu suất sử dụng phổ (3); Xác suất lỗi (2) |
| Chương 8: Mật độ phổ công suất của tín hiệu | 20 | 2 | Mật độ phổ công suất (7); Xác suất lỗi tiệm cận (4); Gán nhãn Gray (3) |
| Chương 9: Nhiễu liên ký hiệu | 45 | 18 | Tiêu chuẩn Nyquist (9); Nhiễu liên ký hiệu (8); Bộ lọc root raised cosine (6) |
| Chương 10: Điều chế biên độ xung | 77 | 47 | Biểu đồ mắt (10); Điều chế ASK (7); Điều chế m-PAM (7) |
| Chương 11: Điều chế khóa dịch pha | 43 | 17 | Điều chế 2-PSK (8); Xác suất lỗi m-PSK (4); Xác suất lỗi 4-PSK (4) |
| Chương 12: Thực hành mô phỏng | 12 | 0 | Mô phỏng Monte-Carlo và nhiễu Gauss (1); Phân phối xác suất và mã đường truyền (1); Mô phỏng 2-ASK (1) |

## Mạng máy tính

| Chương | Số câu | Trong đề thi | Chủ đề nhiều câu nhất |
|---|---|---|---|
| Chương 1: Tổng quan về mạng máy tính | 126 | 52 | Kiến trúc phân tầng (51); Khái niệm cơ bản (19); Tham số đường truyền (12) |
| Chương 2: Tầng vật lý | 45 | 17 | Mã hóa đường truyền và điều chế (14); Tín hiệu và kênh truyền (12); Tầng vật lý (7) |
| Chương 3: Tầng liên kết dữ liệu | 194 | 87 | Điều khiển truy nhập đường truyền (61); Chuyển mạch LAN (36); Mạng LAN: Ethernet, không dây, WAN (34) |
| Chương 4: Tầng mạng | 264 | 104 | Định tuyến (76); Địa chỉ IP (62); Tổng quan tầng mạng (29) |
| Chương 5: Tầng giao vận | 140 | 51 | TCP (53); UDP (21); Kiểm soát tắc nghẽn TCP (19) |
| Chương 6: Tầng ứng dụng | 60 | 34 | HTTP và Web (20); DNS (20); HTTP (7) |

Ngoài chương trình: 70 câu (đề K53 của ngành viễn thông).

## Nhập môn an toàn thông tin

| Chương | Số câu | Trong đề thi | Chủ đề nhiều câu nhất |
|---|---|---|---|
| Chương 1: Tổng quan về an toàn an ninh thông tin | 18 | 5 | Khái niệm cơ bản về ATTT (9); Nguyên tắc ATBM (8); Khác (1) |
| Chương 2: Các hệ mật mã | 170 | 121 | Mật mã khóa công khai (35); Chế độ mật mã khối (26); Số học đồng dư (24) |
| Chương 3: Xác thực thông điệp | 60 | 41 | Chữ ký số (23); Hàm băm (18); Mã xác thực thông điệp (MAC) (17) |
| Chương 4: Quản lý và phân phối khóa | 55 | 36 | Giao thức phân phối khóa (17); Diffie-Hellman (14); Phân phối khóa công khai (9) |
| Chương 5: Xác thực danh tính | 17 | 7 | Xác thực danh tính (14); Giao thức xác thực (3) |
| Chương 6: Phân quyền truy cập | 15 | 6 | Phân quyền (15) |
| Chương 7: An toàn cho tiến trình | 16 | 1 | Lỗ hổng truy cập bộ nhớ (1) (10); Lỗ hổng truy cập bộ nhớ (2) (5); Lỗ hổng truy cập bộ nhớ (1) |
| Chương 8: Phần mềm độc hại | 4 | 0 | Phần mềm độc hại (4) |
| Chương 9: An toàn an ninh mạng | 14 | 6 | An toàn an ninh mạng (12); Tường lửa (2) |

## Nguyên lý hệ điều hành

| Chương | Số câu | Trong đề thi | Chủ đề nhiều câu nhất |
|---|---|---|---|
| Chương 1: Tổng quan về hệ điều hành | 119 | 47 | Khái niệm và phân loại hệ điều hành (74); Cấu trúc hệ điều hành (21); Phân loại hệ điều hành (7) |
| Chương 2: Quản lý tiến trình | 452 | 115 | Điều phối CPU (168); Khái niệm tiến trình (75); Tiến trình (73) |
| Chương 3: Đồng bộ tiến trình và bế tắc | 318 | 84 | Bế tắc (139); Tài nguyên găng và đoạn găng (49); Đồng bộ (43) |
| Chương 4: Quản lý bộ nhớ | 150 | 62 | Phân trang và phân đoạn (42); Cấu trúc chương trình và địa chỉ (32); Phân vùng bộ nhớ (25) |
| Chương 5: Quản lý hệ thống file | 160 | 41 | Hệ thống file FAT, Boot và phân vùng (81); Đĩa từ (35); File và thư mục (28) |
| Chương 6: Quản lý vào ra | 70 | 26 | Quản lý vào ra và thiết bị (63); Vùng đệm (3); Điều phối truy nhập đĩa (1) |

## Nhập môn Kỹ thuật phần mềm

| Chương | Số câu | Trong đề thi | Chủ đề nhiều câu nhất |
|---|---|---|---|
| Chương 1: Tổng quan về Công nghệ phần mềm | 91 | 13 | Quiz LMS Tuần 1–2 (20); Quiz nhập môn CNPM (2023) (19); Tổng hợp / Kiểm tra bài tập lớn (Pr) (14) |
| Chương 2: Vòng đời phần mềm & Các mô hình phát triển | 88 | 12 | Quiz LMS Tuần 1–2 (Vòng đời phần mềm) (28); Quiz nhập môn CNPM (2023) (20); Ôn tập tổng hợp IT3180 (12) |
| Chương 3: Phương pháp Agile & Scrum | 65 | 6 | Phương pháp Agile (40); Ôn tập tổng hợp IT3180 (8); Tổng hợp / Kiểm tra bài tập lớn (Pr) (5) |
| Chương 4: Quản lý dự án phần mềm & Quản lý rủi ro | 68 | 4 | Quản lý dự án phần mềm (40); Quiz nhập môn CNPM (2023) (6); Tổng hợp / Kiểm tra bài tập lớn (Pr) (5) |
| Chương 5: Quản lý cấu hình phần mềm & Git | 74 | 12 | Quản lý cấu hình phần mềm (40); Ôn tập tổng hợp IT3180 (9); Đề thi cuối kỳ 20221 (kíp 3.1) (6) |
| Chương 6: Kỹ nghệ yêu cầu phần mềm & Mô hình hóa UML | 162 | 22 | Kỹ nghệ yêu cầu phần mềm (65); Quiz cô Mai Anh — Slide SE Introduction (26); Quiz nhập môn CNPM (2023) (17) |
| Chương 7: Thiết kế phần mềm & Thiết kế giao diện | 159 | 20 | Thiết kế phần mềm (60); Ôn tập tổng hợp IT3180 (29); Quiz nhập môn CNPM (2023) (18) |
| Chương 8: Xây dựng phần mềm, Phong cách lập trình & Refactoring | 42 | 4 | Xây dựng phần mềm (20); Tổng hợp / Kiểm tra bài tập lớn (Pr) (8); Ôn tập tổng hợp IT3180 (5) |
| Chương 9: Đảm bảo chất lượng, Kiểm thử & Bảo trì phần mềm | 112 | 10 | Đảm bảo chất lượng phần mềm (60); Quiz nhập môn CNPM (2023) (13); Ôn tập tổng hợp IT3180 (12) |

## Thuật toán ứng dụng

| Chương | Số câu | Trong đề thi | Chủ đề nhiều câu nhất |
|---|---|---|---|
| Chương 1: Giới thiệu chung & Thư viện STL C++ | 37 | 0 | Tràn số và kiểu dữ liệu (4); vector (4); stack (4) |
| Chương 2: Cấu trúc dữ liệu & kỹ thuật nâng cao | 39 | 0 | Segment Tree (8); Hai con trỏ cùng chiều (5); RMQ và Sparse Table (5) |
| Chương 3: Quay lui, Nhánh và Cận | 23 | 0 | Quay lui (3); CBUS (3); CVRP (3) |
| Chương 4a: Thuật toán Tham lam (Greedy) | 17 | 0 | Đổi tiền tham lam (3); Cái túi tham lam (3); Chọn công việc không giao nhau (3) |
| Chương 4b: Chia để trị & Giảm để trị | 25 | 0 | Tìm kiếm nhị phân (4); Lũy thừa nhị phân (4); Chia để trị và định lý thợ (3) |
| Chương 4c: Quy hoạch động (DP) & DP Bitmask | 30 | 0 | Dãy con tăng dài nhất (LIS) (4); Quy hoạch động bitmask (TSP) (4); Nguyên lý quy hoạch động (3) |
| Chương 5a: Đồ thị — DFS, Cầu, Khớp, SCC & Thuật toán trên cây | 34 | 0 | DFS và phân loại cạnh (4); BFS, DSU, Kruskal, Dijkstra (bổ trợ) (4); Cạnh cầu (3) |
| Chương 5b: Luồng cực đại & Cặp ghép cực đại trên đồ thị hai phía | 20 | 0 | Thuật toán Hungary (5); Luồng và lát cắt (3); Đồ thị tăng luồng, Ford–Fulkerson (3) |
| Chương 6: Thuật toán Hình học (Computational Geometry) | 24 | 0 | Bao lồi (5); Tích có hướng, hướng quay (3); Đường thẳng, giao đoạn thẳng (3) |
| Chương 7: Thuật toán Xử lý xâu (String Matching) | 20 | 0 | Boyer–Moore (5); KMP (5); Rabin–Karp (4) |
| Chương 8: Lý thuyết NP-đầy đủ & NP-khó | 16 | 0 | Phép quy dẫn, chứng minh NP-đầy đủ (4); Lớp P, NP, NPC (3); Bài toán quyết định và tối ưu (2) |

## Tư tưởng Hồ Chí Minh

| Chương | Số câu | Trong đề thi | Chủ đề nhiều câu nhất |
|---|---|---|---|
| Chương 2: Cơ sở lý luận hình thành tư tưởng Hồ Chí Minh | 1 | 0 | Cơ sở lý luận hình thành tư tưởng Hồ Chí Minh (1) |
| Chương 3: Tư tưởng Hồ Chí Minh về cách mạng giải phóng dân tộc | 2 | 0 | Con đường cách mạng vô sản (1); Lực lượng cách mạng giải phóng dân tộc (1) |
| Chương 4: Những vấn đề nguyên tắc trong hoạt động của Đảng & Nhà nước pháp quyền | 4 | 0 | Nguyên tắc tập trung dân chủ (1); Tự phê bình và phê bình (1); Đảng liên hệ mật thiết với nhân dân (1) |
| Chương 5: Tư tưởng Hồ Chí Minh về đại đoàn kết dân tộc | 2 | 0 | Lực lượng khối đại đoàn kết dân tộc (1); Phương thức xây dựng khối đại đoàn kết (1) |
| Chương 6: Tư tưởng Hồ Chí Minh về đạo đức và văn hóa | 2 | 0 | Chuẩn mực đạo đức cách mạng (1); Văn hóa và quan hệ với các lĩnh vực khác (1) |
