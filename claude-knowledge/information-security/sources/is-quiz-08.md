# Quiz 8 - Hàm băm và ứng dụng _ Quiz 8 - Hàm băm và ứng dụng _ Chương trình học của IT4015 _ MOOC daotao.ai.pdf

- doc_id: `is-quiz-08`
- nguồn: `information-security/exercises/Quiz 8 - Hàm băm và ứng dụng _ Quiz 8 - Hàm băm và ứng dụng _ Chương trình học của IT4015 _ MOOC daotao.ai.pdf`
- loại: mooc-quiz
- số trang: 3
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

Khóa học của tôi
Quiz 8 - Hàm băm và ứng dụng
Homework hạn Jan 9, 2025 07:00 +07 Đã hoàn tất
Câu hỏi #b3695e
(đạt 1/1 điểm, tích lũy vào tiến trình học)
Câu 1. Giả sử H(m) là một hàm băm mật mã an toàn. Người ta muốn tạo ra một hàm băm mới H'(x). Cách thiết kế hàm băm nào sau đây thỏa mãn là hàm 1 chiều?
✓
Câu hỏi #bb6e0b
(đạt 1/1 điểm, tích lũy vào tiến trình học)
Câu 2. Giả sử H(m) là một hàm băm mật mã an toàn. Người ta muốn tạo ra một hàm băm mới H'(x). Cách thiết kế hàm băm nào sau đây có khả năng chống đụng độ?(Chọn tất cả đáp án đúng)
✓
Câu hỏi #7675de
(đạt 1/1 điểm, tích lũy vào tiến trình học)
Câu 3. Giả sử Alice và Bob đã chia sẻ một khóa bí mật k. Alice gửi cho Bob bản tin E(k, m) || H(E(k, m)), trong đó E là mã hóa AES-
CBC còn H là hàm băm mật mã an toàn. Sơ đồ này thỏa mãn (những)yêu cầu nào?
✓
Câu hỏi #6983e3
(đạt 1/1 điểm, tích lũy vào tiến trình học)
Câu 4. Giả sử Alice và Bob đã chia sẻ một khóa bí mật k. Alice gửi cho Bob bản tin E(k, m) || H(k || E(k, m)), trong đó E là mã hóa
AES-CBC còn H là hàm băm SHA-1. Sơ đồ này thỏa mãn yêu cầu nào?
H'(m) = m*m;
H'(m) = H(H(m))
H'(m) = 1/2 số bit đầu tiên của m
H'(m) = H(m) mod 100
H'(m) = pow(g, m) mod p, trong đó pow() là hàm lũy thừa, p là số nguyên tố và g là giá trị ngẫu nhiên
H'(m) = H(m) || "end"
H'(m) = m*m;
H'(m) = H(H(m))
H'(m) = 1/2 số bit đầu tiên của m
H'(m) = H(m) mod 100
H'(m) = pow(g, m) mod p, trong đó pow() là hàm lũy thừa, p là số nguyên tố và g là giá trị ngẫu nhiên
H'(m) = H(m) || "end"
Tính bí mật (Confidentiality)
Tính xác thực toàn vẹn (Integrity)
Tính xác thực danh tính (Authenticity)
Không thỏa mãn yêu cầu nào


![is-quiz-08 trang 1](../assets/is-quiz-08/p0001.webp)


## Trang 2
<a id="p2"></a>

✓
Câu hỏi #eeab7d
(đạt 1/1 điểm, tích lũy vào tiến trình học)
Câu 5. Một hàm băm mật mã an toàn có kích thước đầu ra là 50 bit. Chọn trước 1 giá trị băm là x thì xác suất xuất hiện của bản tin m có H(m) = x là bao nhiêu?
✓
Câu hỏi #842060
(đạt 1/1 điểm, tích lũy vào tiến trình học)
Câu 6. Một hàm băm mật mã an toàn có kích thước đầu ra là 60 bit. Nếu chúng ta có hệ thống máy tính có khả năng thực hiện hàm băm trong 1 ns (nanosecond) thì mất bao nhiêu năm để tìm ra được bản tin m sao cho H(m) = x với x chọn trước?(Ghi đáp án là phần nguyên)
36 ✓
Câu hỏi #4b3add
(đạt 1/1 điểm, tích lũy vào tiến trình học)
Câu 7. Khi tấn công dựa trên nghịch lý ngày sinh vào hàm băm SHA-1 để tìm ra các bản tin đụng độ, theo kỳ vọng thì số lượng bản tin phải kiểm tra sẽ giảm đi bao nhiêu lần?
✓
Câu hỏi #0317fe
(đạt 1/1 điểm, tích lũy vào tiến trình học)
Câu 8. Một sơ đồ mật mã sử dụng chế độ CBC với khóa k = (k1, k2). Trong đó, k1 được sử dụng để tạo giá trị IV = HMAC(k1, m) còn k2 được sử dụng để mã hóa bản tin E(k2, m). Nếu khóa k được dùng nhiều lần, phát biểu nào sau đây là đúng?
✓
Tính bí mật (Confidentiality)
Tính xác thực toàn vẹn (Integrity)
Tính xác thực danh tính (Authenticity)
Tất cả các yêu cầu
0.02
2-50
2-25
36
279
2
80
280
240
Sơ đồ này không chống được tấn công CPA
Sơ đồ này không chống được tấn công KPA
Sơ đồ này chống được tấn công CCA
Sơ đồ này không chống được tấn công CCA nhưng chống được tấn công CPA


![is-quiz-08 trang 2](../assets/is-quiz-08/p0002.webp)


## Trang 3
<a id="p3"></a>

Câu hỏi #a1ef57
(đạt 1/1 điểm, tích lũy vào tiến trình học)
Câu 9. Khóa nào trong cặp khóa được sử dụng để tạo chữ ký số dùng mật mã khóa công khai?
✓
Câu hỏi #c91f31
(đạt 1/1 điểm, tích lũy vào tiến trình học)
Câu 10. Chữ ký số cung cấp được (những) dịch vụ gì mà các hàm MAC không có?
✓
Khóa công khai của người gửi
Khóa công khai của người nhận
Khóa riêng của người gửi
Khóa riêng của người nhận
Chống từ chối (Nonrepudiation)
Chống tấn công phát lại
Toàn vẹn (Integrity)
Xác thực (Authenticity)


![is-quiz-08 trang 3](../assets/is-quiz-08/p0003.webp)
