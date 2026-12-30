# Chương 4a: câu trắc nghiệm

Claude soạn dựa trên slide. Bấm "Đáp án" để xem giải thích.

## Nguyên lý tham lam

**Câu 1** (Dễ). Đặc trưng của thuật toán tham lam là gì?

- A. Duyệt mọi phương án rồi chọn tốt nhất
- B. Mỗi bước chọn phương án tốt nhất trước mắt và không xét lại
- C. Lưu lời giải bài toán con để dùng lại
- D. Chia bài toán thành các phần độc lập rồi ghép

<details><summary>Đáp án</summary>

**B**. Nhờ vậy thuật toán đơn giản và nhanh, nhưng phải chứng minh mới biết có tối ưu hay không.

- A: Đó là vét cạn.
- C: Đó là quy hoạch động.
- D: Đó là chia để trị.

Slide: W6 s4–12

</details>

**Câu 2** (Trung bình). "Lập luận biến đổi" (exchange argument) chứng minh tham lam tối ưu bằng cách nào?

- A. Biến đổi dần một lời giải tối ưu thành lời giải tham lam mà không làm nó xấu đi
- B. Chứng minh số phương án là hữu hạn
- C. So sánh độ phức tạp với quy hoạch động
- D. Chạy thử trên nhiều bộ dữ liệu ngẫu nhiên

<details><summary>Đáp án</summary>

**A**. Suy ra lời giải tham lam cũng tốt bằng lời giải tối ưu.

- B: Hữu hạn không kéo theo tham lam đúng.
- C: Tốc độ không nói lên tính tối ưu.
- D: Kiểm thử chỉ tìm được phản ví dụ, không chứng minh được.

Slide: W6 s4–12

</details>

## Đổi tiền tham lam

**Câu 3** (Dễ). Với mệnh giá `{1, 5, 10, 25, 100}`, thuật toán Người Thu Ngân đổi 289 cần bao nhiêu đồng?

- A. 8
- B. 11
- C. 9
- D. 10

<details><summary>Đáp án</summary>

**D**. 289 = 2×100 + 3×25 + 1×10 + 4×1, tổng 2 + 3 + 1 + 4 = 10 đồng.

- A: Tổng giá trị sẽ không đủ 289.
- B: Dùng thừa đồng, ví dụ đổi 10 thành hai đồng 5.
- C: Còn thiếu một đồng; bốn đồng 1 là bắt buộc để có phần dư 4.

Slide: W6 s14–20

</details>

**Câu 4** (Trung bình). Bộ mệnh giá `{1, 5, 7}` và số tiền 10. Tham lam và tối ưu lần lượt dùng bao nhiêu đồng?

- A. 3 và 2
- B. 4 và 2
- C. 2 và 2
- D. 4 và 3

<details><summary>Đáp án</summary>

**B**. Tham lam: 7 + 1 + 1 + 1; tối ưu: 5 + 5.

- A: Sau đồng 7 còn 3, phải dùng ba đồng 1.
- C: Tham lam lấy đồng 7 trước nên không ra 5 + 5.
- D: Có cách chỉ cần 2 đồng.

Slide: W6 s14–20

</details>

**Câu 5** (Trung bình). Với mệnh giá `{7, 8, 9}`, tham lam đổi 15 gặp vấn đề gì?

- A. Dùng 3 đồng
- B. Lặp vô hạn
- C. Bị kẹt: lấy 9, còn 6 không đổi được, dù 15 = 7 + 8
- D. Cho kết quả tối ưu 2 đồng

<details><summary>Đáp án</summary>

**C**. Bộ mệnh giá không có đồng 1 nên tham lam có thể không tìm ra lời giải nào.

- A: Không có cách đổi 15 bằng ba đồng trong bộ này vì 3 × 7 = 21 > 15.
- B: Khi không còn đồng nào vừa, thuật toán dừng và báo không đổi được.
- D: Tham lam lấy 9 trước nên bỏ lỡ 7 + 8.

Slide: W6 s14–20

</details>

## Cái túi tham lam

**Câu 6** (Dễ). `Greedy3` cho bài toán cái túi sắp xếp đồ vật theo tiêu chí nào?

- A. Tỉ số giá trị trên trọng lượng `C/W` giảm dần
- B. Trọng lượng `W` tăng dần
- C. Giá trị `C` giảm dần
- D. Trọng lượng `W` giảm dần

<details><summary>Đáp án</summary>

**A**. Ưu tiên vật "đáng giá" nhất trên mỗi đơn vị trọng lượng.

- B: Đây là Greedy2.
- C: Đây là Greedy1.
- D: Không phải tiêu chí nào trong ba chiến lược của slide.

Slide: W6 s22–30

</details>

**Câu 7** (Trung bình). Túi có `b = 10`; ba vật `(W, C)`: `(6, 13)`, `(5, 10)`, `(5, 9)`. `Greedy3` và tối ưu lần lượt đạt giá trị bao nhiêu?

- A. 19 và 19
- B. 10 và 19
- C. 13 và 19
- D. 13 và 23

<details><summary>Đáp án</summary>

**C**. Tỉ số 2.17, 2, 1.8: Greedy3 lấy vật 1 rồi không còn chỗ; tối ưu lấy vật 2 và 3 được 19.

- A: Greedy3 lấy vật 1 trước vì tỉ số cao nhất.
- B: Vật có tỉ số cao nhất là vật 1, không phải vật 2.
- D: Vật 1 và 2 nặng 11, vượt quá túi.

Slide: W6 s22–30

</details>

**Câu 8** (Trung bình). Slide nêu gì về chất lượng của `Greedy4` (lấy kết quả tốt nhất trong ba chiến lược)?

- A. Luôn đạt đúng giá trị tối ưu
- B. Luôn đạt ít nhất một nửa giá trị tối ưu
- C. Không có bảo đảm nào
- D. Luôn đạt ít nhất 90% giá trị tối ưu

<details><summary>Đáp án</summary>

**B**. Định lý ở s29: tổng giá trị ≥ ½ OPT (khi mọi vật đều vừa túi).

- A: s30 đưa phản ví dụ, cái túi 0/1 không giải được bằng tham lam.
- C: Có bảo đảm tỉ lệ ½.
- D: Không có kết quả như vậy.

Slide: W6 s22–30

</details>

## Chọn công việc không giao nhau

**Câu 9** (Dễ). Chiến lược tham lam nào cho kết quả tối ưu với bài toán chọn nhiều công việc không giao nhau nhất?

- A. Ngắn hơn xét trước
- B. Bắt đầu sớm xét trước
- C. Ít mâu thuẫn hơn xét trước
- D. Kết thúc sớm xét trước

<details><summary>Đáp án</summary>

**D**. Chừa lại nhiều thời gian nhất cho các việc còn lại; chứng minh bằng lập luận biến đổi.

- A: Một việc ngắn có thể chen giữa và làm hỏng hai việc dài.
- B: Một việc bắt đầu sớm nhưng rất dài có thể chặn mọi việc khác.
- C: Slide s34 có phản ví dụ chỉ chọn được 3 thay vì 4.

Slide: W6 s32–37

</details>

**Câu 10** (Trung bình). Các công việc `[1,4], [3,5], [0,6], [5,7], [3,8], [5,9], [6,10], [8,11]` (chạm đầu mút được phép). Chọn được nhiều nhất bao nhiêu việc?

- A. 4
- B. 5
- C. 3
- D. 2

<details><summary>Đáp án</summary>

**C**. Chọn [1,4], [5,7], [8,11] theo thứ tự kết thúc sớm.

- A: Không có bốn việc nào đôi một không giao nhau.
- B: Nhiều việc chồng lên nhau trong khoảng 3 đến 8.
- D: Có thể thêm [8,11] sau [5,7].

Slide: W6 s32–37

</details>

**Câu 11** (Trung bình). Độ phức tạp của thuật toán "kết thúc sớm xét trước" với n công việc là gì?

- A. O(2^n)
- B. O(n)
- C. O(n²)
- D. O(n log n)

<details><summary>Đáp án</summary>

**D**. Chủ yếu do sắp xếp; bước duyệt chỉ cần so với thời điểm kết thúc của việc chọn cuối cùng, O(n).

- A: Là chi phí vét cạn mọi tập con.
- B: Còn bước sắp xếp nếu dữ liệu chưa có thứ tự.
- C: Chỉ khi so mỗi việc với toàn bộ các việc đã chọn; điều này không cần thiết.

Slide: W6 s32–37

</details>
