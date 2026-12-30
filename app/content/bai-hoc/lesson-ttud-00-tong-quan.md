@thay
# Tổng quan môn Thuật toán ứng dụng

## Học theo thứ tự nào

```mermaid
flowchart TD
  A[Ch.1 STL] --> B[Ch.2 Cấu trúc dữ liệu]
  A --> C[Ch.3 Quay lui, nhánh cận]
  C --> D[Ch.4a Tham lam]
  C --> E[Ch.4b Chia để trị]
  D --> F[Ch.4c Quy hoạch động]
  E --> F
  A --> G[Ch.5a DFS và cây]
  G --> H[Ch.5b Luồng, cặp ghép]
  A --> I[Ch.6 Hình học]
  A --> J[Ch.7 Xâu]
  F --> K[Ch.8 NP-đầy đủ]
```

Mũi tên chỉ phần nên học trước. Chương 4c dùng lại nhiều ý của chương 3, 4a và 4b nên để sau ba phần đó.

## Nhìn giới hạn dữ liệu để đoán thuật toán

Máy chấm làm được khoảng $10^8$ phép tính đơn giản trong một giây.

| $n$ tối đa | Độ phức tạp chịu được | Kỹ thuật thường gặp |
|---|---|---|
| 10 – 11 | $O(n!)$ | quay lui, hoán vị |
| 20 | $O(2^n\cdot n)$ | bitmask, nhánh cận |
| 100 – 400 | $O(n^3)$ | quy hoạch động ba vòng, Hungary |
| 5000 | $O(n^2)$ | quy hoạch động hai chiều |
| $10^5$ – $10^6$ | $O(n\log n)$ | sắp xếp, cây phân đoạn, chặt nhị phân |
| $10^7$ | $O(n)$ | cộng dồn, hai con trỏ, KMP |
| $10^{18}$ | $O(\log n)$ | lũy thừa nhanh, công thức |

## Nhìn yêu cầu để chọn kỹ thuật

```mermaid
flowchart TD
  Q{Đề hỏi gì?} --> A[Nhiều truy vấn trên đoạn]
  Q --> B[Lớn nhất, nhỏ nhất, đếm cách]
  Q --> C[Đồ thị]
  Q --> D[Tìm xâu con]
  A --> A1{Có sửa phần tử?}
  A1 -->|không| A2[Cộng dồn hoặc Sparse Table]
  A1 -->|có| A3[Cây phân đoạn]
  B --> B1{Bước trước ảnh hưởng bước sau?}
  B1 -->|chọn tại chỗ là đủ| B2[Tham lam]
  B1 -->|bài con lặp lại| B3[Quy hoạch động]
  C --> C1[DFS, SCC, luồng]
  D --> D1[KMP, Rabin–Karp]
```

## Độ phức tạp cần thuộc

| Thuật toán | Chuẩn bị | Chạy |
|---|---|---|
| Cộng dồn | $O(n)$ | $O(1)$ mỗi truy vấn |
| Hai con trỏ | | $O(n)$ |
| Sparse Table | $O(n\log n)$ | $O(1)$ mỗi truy vấn |
| Cây phân đoạn | $O(n)$ | $O(\log n)$ mỗi thao tác |
| Chọn việc không chồng nhau | $O(n\log n)$ | $O(n)$ |
| Trộn, đoạn con lớn nhất chia để trị | | $O(n\log n)$ |
| Lũy thừa nhanh | | $O(\log n)$ |
| Đổi tiền | | $O(nX)$ |
| Dãy con tăng | | $O(n^2)$ hoặc $O(n\log n)$ |
| Dãy con chung | | $O(nm)$ |
| Người du lịch bitmask | | $O(n^2\cdot2^n)$ |
| DFS, cầu, khớp, Tarjan | | $O(V+E)$ |
| Ford–Fulkerson | | $O(E\cdot f^*)$ |
| Edmonds–Karp | | $O(VE^2)$ |
| Bao lồi Graham | | $O(n\log n)$ |
| Điểm trong đa giác lồi | | $O(\log n)$ mỗi điểm |
| KMP | $O(M)$ | $O(N)$ |
| Boyer–Moore, Rabin–Karp | $O(M)$ | xấu nhất $O(NM)$ |

## Năm lỗi làm mất điểm nhiều nhất

1. **Tràn số.** Tổng hoặc tích có thể vượt $2\cdot10^9$ thì dùng `long long`.
2. **Lệch một.** Kiểm tra vòng lặp với $n=1$ trước khi nộp.
3. **Quên hoàn tác** sau lời gọi đệ quy trong quay lui.
4. **Khởi tạo sai.** Tìm lớn nhất mà bắt đầu từ 0 thì sai khi mọi số đều âm.
5. **Đọc chậm.** Dữ liệu lớn cần `ios::sync_with_stdio(false); cin.tie(nullptr);`
