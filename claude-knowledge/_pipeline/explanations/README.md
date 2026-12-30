# Lớp giải thích trắc nghiệm (yêu cầu của người dùng)
Mọi câu có phương án phải có: vì sao đáp án đúng, vì sao từng phương án còn lại sai, trang bài giảng liên quan.
Nội dung do Claude viết (bổ sung, không phải trích xuất). Mỗi tệp `<môn>-*.txt`:

    @q os-bank-ontap:024
    ans=B                  (tuỳ chọn: đáp án Claude suy ra khi nguồn thiếu, hoặc khác nguồn → ghi mâu thuẫn)
    ref=os-lec-ch04:98     (nhiều trang: a:1;b:2-3 ; không có trang phù hợp: ref=none|lý do)
    why=vì sao đáp án đúng
    A=vì sao sai
    C=vì sao sai

Biên dịch: `python -X utf8 compile_explanations.py` → `<môn>/explanations.json` + báo cáo độ phủ. Câu trùng (cùng đề, cùng tập phương án) nhận chung giải thích theo nội dung phương án.
