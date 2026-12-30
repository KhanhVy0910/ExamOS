@nhớ Phân tích giao thức theo bốn hướng: nghe lén, thay thế, giả mạo, phát lại.
@nhớ Ở mỗi bước tự hỏi: bên nhận có biết bản tin là **mới** và **do ai** tạo không?
@nhớ Diffie–Hellman nguyên bản không xác thực hai bên nên bị **tấn công người đứng giữa**.
@nhớ Chứng thư số là công khai, **không chứa khóa cá nhân**.

## Bài tập: công thức cần dùng

| Việc | Công thức |
|---|---|
| Gửi đi trong Diffie–Hellman | $Y_A=g^{X_A}\bmod p$ |
| Khóa chung | $K=Y_B^{X_A}=Y_A^{X_B}=g^{X_AX_B}\bmod p$ |
| Hàm $\mathrm{DH}_g(g^a,g^b)$ | $g^{ab}$ |
| Trên đường cong elliptic | $K=a(bG)=(ab)G$ |
| Khóa đôi một cho $n$ người | $\dfrac{n(n-1)}2$ |

## Dạng 1: tính khóa Diffie–Hellman

**Ví dụ.** $p=23$, $g=5$. Alice chọn 6, Bob chọn 15.

```mermaid
sequenceDiagram
  participant A as Alice, bí mật 6
  participant B as Bob, bí mật 15
  A->>B: 5^6 mod 23 = 8
  B->>A: 5^15 mod 23 = 19
  Note over A: 19^6 mod 23 = 2
  Note over B: 8^15 mod 23 = 2
```

Cả hai cùng có khóa **2**, dù chưa từng gửi nó đi.

## Dạng 2: tính DH(u, v) khi không cho số bí mật

**Nhận biết:** đề hỏi $\mathrm{DH}_g(u,v)$ với $u$, $v$ là **giá trị gửi đi**, không phải số mũ.

**Cách giải:**

1. Tìm $a$ để $g^a=u$ bằng cách nhân liên tiếp $g$.
2. Kết quả là $v^a\bmod p$.
3. Chỉ cần logarit của **một** trong hai số, chọn số có mũ nhỏ hơn.

**Ví dụ.** Tính $\mathrm{DH}_2(9,13)$ trong $\mathbb Z_{19}^*$.

```mang
mũ | 1 2 3 4 *5 6 7 *8
2^mũ | 2 4 8 16 *13 7 14 *9
```

- $13=2^5$, nên kết quả là $9^5\bmod19$
- $9^2=81\equiv5$, $9^4\equiv25\equiv6$, $9^5\equiv54\equiv$ **16**
- Kiểm tra bằng số kia: $9=2^8$, số mũ $8\cdot5=40\equiv4\pmod{18}$, $2^4=16$, khớp

> **Dễ nhầm:** lấy $g^{9\cdot13}$. Số 9 và 13 đã là kết quả lũy thừa rồi. Số mũ thì rút gọn theo $p-1$.

## Dạng 3: Diffie–Hellman trên đường cong elliptic

**Cách giải khi có bảng bội của G:**

1. Tra ngược để viết mỗi điểm thành $kG$.
2. Nhân hai hệ số, lấy dư theo **bậc của G**.
3. Tra xuôi ra điểm.

**Ví dụ.** Đường cong $y^2=x^3+x+1\bmod11$, $G=(1,5)$ có bậc 14, bảng ở chương 2. Alice gửi $(8,2)$, Bob gửi $(4,5)$.

- $(8,2)=3G$, $(4,5)=9G$
- $3\cdot9=27\equiv13\pmod{14}$
- Khóa chung $13G=(1,6)$

## Dạng 4: phân tích điểm yếu của giao thức

**Đọc từng bước và hỏi năm câu:**

| Câu hỏi | Nếu trả lời "không" thì bị |
|---|---|
| Khóa công khai có ai chứng nhận không? | người đứng giữa |
| Trong vé có ghi **tên** các bên không? | giả danh |
| Người nhận có biết tin này là **mới** không? | phát lại |
| Khóa phiên có được bọc kín không? | nghe lén |
| Có ai kiểm tra bên kia thật sự biết khóa không? | mạo nhận |

**Cách viết đáp án mỗi điểm yếu:** nêu chỗ thiếu, kể kịch bản tấn công từng bước, nêu hậu quả.

**Ví dụ kịch bản người đứng giữa với Diffie–Hellman:**

```mermaid
sequenceDiagram
  participant A as Alice
  participant M as Mallory
  participant B as Bob
  A->>M: Y của Alice
  M->>B: Y của Mallory
  B->>M: Y của Bob
  M->>A: Y của Mallory
  Note over A,M: khóa chung thứ nhất
  Note over M,B: khóa chung thứ hai
```

Alice và Bob mỗi người có một khóa chung **với Mallory** mà không hay biết.

## Dạng 5: sửa lại giao thức

| Điểm yếu | Cách sửa |
|---|---|
| người đứng giữa | gửi kèm **chứng thư số**, hoặc ký lên giá trị trao đổi |
| giả danh | ghi $ID_A$, $ID_B$ vào phần được mã hóa |
| phát lại | thêm số ngẫu nhiên do **người kiểm tra** tạo, hoặc nhãn thời gian |
| lộ khóa dài hạn làm lộ khóa cũ | dùng Diffie–Hellman tạm thời có ký |

**Ví dụ sửa giao thức nhờ bên thứ ba C:**

```mermaid
sequenceDiagram
  participant A
  participant B
  participant C
  A->>B: tên A, số Na
  B->>C: tên B, số Nb, {A, Na} khóa B–C
  C->>A: {B, ks, Na} khóa A–C và {A, ks, Nb} khóa B–C
  A->>B: {A, ks, Nb} khóa B–C
```

- A thấy $N_a$ của mình nên biết khóa là mới.
- B thấy $N_b$ của mình nên vé cũ phát lại sẽ bị từ chối.
- Trong vé có tên bên kia nên không tráo người được.

> **Dễ nhầm:** thêm nhãn thời gian nhưng để **ngoài** phần mã hóa. Kẻ tấn công chỉ việc ghi lại giờ mới.

## Dạng 6: đếm số khóa

| Mô hình, 20 người | Số khóa |
|---|---|
| Mỗi đôi một khóa đối xứng | $\dfrac{20\cdot19}2=190$ |
| Có trung tâm phân phối khóa | 20 khóa dài hạn |
| Khóa công khai | 20 cặp khóa |

## Dạng 7: kiểm tra chứng thư số

Trình tự khi trình duyệt nhận chứng thư, sai bước nào dừng ở bước đó:

1. Tên trong chứng thư khớp tên miền.
2. Còn trong hạn.
3. Chưa bị thu hồi, kiểm bằng CRL hoặc OCSP.
4. Chữ ký của CA đúng, kiểm bằng khóa công khai **của CA**.
5. Lặp lại với chứng thư của CA cho tới Root CA nằm trong danh sách tin cậy.
