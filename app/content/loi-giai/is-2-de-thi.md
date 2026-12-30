## q-is-bank-duc-7.1

**Ý tưởng:** không cần công thức cộng điểm, chỉ cần cộng hệ số.

1. Tra bảng: $P_1=(13,10)=11G$ và $P_2=(6,14)=17G$.
2. $Q=11G+17G=28G$.
3. $19G=O$ nên rút gọn theo 19: $28-19=9$.
4. Tra bảng: $9G=$ **(7,6)**.

> **Dễ nhầm:** cộng tọa độ $(13+6,\ 10+14)$. Phép cộng trên đường cong elliptic không phải cộng từng tọa độ.

## q-is-exam-ck20211-16

**Ý tưởng:** đổi các điểm về bội của $G=(5,1)$, tìm số bí mật của một bên.

1. Tra bảng: $P=(13,10)=11G$ và $bP=(16,13)=6G$.
2. **Đề có lỗi in:** điểm $aP=(16,3)$ không nằm trong bảng, nên không phải bội của $G$. Đáp án của hệ thống ứng với $aP=(16,\mathbf{13})=6G$.
3. Tìm $a$: $11a\equiv6\pmod{19}$. Nghịch đảo của 11 là 7 nên $a\equiv6\cdot7=42\equiv4$.
4. Khóa chung: $abP=4\cdot6G=24G$.
5. Rút gọn: $24-19=5$, tra bảng $5G=$ **(9,16)**.

**Vì sao biết đề in nhầm:** với $x=16$ thì $y^2\equiv16^3+2\cdot16+2\equiv16$, chỉ có $y=4$ hoặc $y=13$. Không có $y=3$.

## q-is-exam-ck20212-06

**Đề yêu cầu đúng 3 câu**, mỗi câu một ý: vấn đề → hướng xử lý → cách làm.

> **Bài làm mẫu:** (1) Ma trận ACM có số ô bằng số chủ thể nhân số đối tượng nên rất lớn, trong khi phần lớn các ô rỗng, gây lãng phí bộ nhớ. (2) Vì vậy không nên lưu cả ma trận mà phân rã ra để chỉ lưu các ô có quyền. (3) Phân rã theo cột được danh sách điều khiển truy nhập ACL gắn với từng đối tượng, phân rã theo hàng được danh sách năng lực C-List gắn với từng chủ thể.

**Ví dụ độ lớn:** 1000 người dùng và 1 triệu tệp cần 1 tỉ ô, nhưng mỗi người chỉ có quyền trên vài trăm tệp.

| | ACL | C-List |
|---|---|---|
| Phân theo | Cột | Hàng |
| Gắn với | Đối tượng | Chủ thể |
| Trả lời nhanh | Ai được dùng tệp này? | Người này dùng được gì? |

## q-is-exam-ck20212-07

**Kết luận:** hệ của **Cathy** tốt hơn, dù số $n$ của Cathy ngắn hơn.

| | p | q | n | Thừa số nhỏ nhất |
|---|---|---|---|---|
| Alice | 50 chữ số | 100 chữ số | khoảng 150 chữ số | **50 chữ số** |
| Cathy | 60 chữ số | 70 chữ số | khoảng 130 chữ số | **60 chữ số** |

**Phân tích**

1. Thoạt nhìn Alice an toàn hơn vì $n$ lớn hơn.
2. Nhưng kẻ tấn công chỉ cần tìm được **một** thừa số. Có những thuật toán mà thời gian chạy phụ thuộc vào thừa số **nhỏ nhất**, ví dụ phương pháp đường cong elliptic.
3. Thừa số nhỏ nhất của Alice ngắn hơn 10 chữ số nên bị tìm ra sớm hơn.

> **Quy tắc:** chọn $p$ và $q$ đều lớn và có độ dài gần bằng nhau, nhưng không được quá sát nhau. Hai số quá sát thì phân tích được bằng phương pháp Fermat.

## q-is-exam-ck20212-21

### Mục đích của PRT_AU

A **đăng nhập** vào S bằng mật khẩu. S chỉ cần lưu giá trị băm $H(PW_A)$, không lưu mật khẩu gốc. Nhãn thời gian T được thêm vào với ý định chống phát lại.

### PRT_AU hỏng ở đâu

Thông điệp cuối là $H(PW_A)\ \|\ T$. T nằm **ngoài** hàm băm nên tách rời được.

```mermaid
sequenceDiagram
    participant E as Kẻ tấn công
    participant S
    Note over E: đã nghe trộm được H(PW) từ phiên cũ
    E->>S: ID của A
    S->>E: yêu cầu mật khẩu
    E->>S: H(PW) kèm T mới tự ghi
    Note over S: H(PW) đúng, T còn mới, chấp nhận nhầm
```

### So sánh với PROT_0X

| | PRT_AU | PROT_00 (An) | PROT_01 (Chi) |
|---|---|---|---|
| Thông điệp chứng minh | $H(PW)\,\|\,T$ | $H(PW\,\|\,R)$ | $H(PW\,\|\,T)\,\|\,T$ |
| Cơ chế làm mới | T gửi rời | R do S chọn ngẫu nhiên | T nằm trong băm |
| Chống phát lại | **Không** | Có | Có, trong khung thời gian cho phép |
| Số thông điệp | 3 | 3 | **1** |
| Cần đồng bộ đồng hồ | Có | **Không** | Có |
| S phải lưu | $H(PW)$ | **Mật khẩu gốc** | **Mật khẩu gốc** |

### Kết luận

- **Ưu điểm của PROT_0X:** mỗi phiên có giá trị chứng minh khác nhau, không dùng lại được.
- **Nhược điểm:** S phải biết chính $PW_A$ để tự tính lại hàm băm. S bị đột nhập thì lộ hết mật khẩu.

Cả ba vẫn có thể bị **dò mật khẩu ngoại tuyến** nếu mật khẩu yếu: kẻ nghe trộm thử từng mật khẩu và so giá trị băm.

## q-is-exam-ck20212-22

### Điểm mới của PROT_1Y

Sau khi xác thực, S còn gửi về **khóa phiên** $k_s$ mã hóa bằng $p_A=H(PW_A)$. Hai bên dùng ngay khóa này để mã hóa dữ liệu tiếp theo. PRT_AU và PROT_0X chỉ xác thực rồi thôi.

### So sánh bốn giao thức

| | PRT_AU | PROT_0X | PROT_10 (Bình) | PROT_11 (Dũng) |
|---|---|---|---|---|
| Mục đích | Xác thực | Xác thực | Xác thực **và cấp khóa phiên** | Xác thực **và cấp khóa phiên** |
| Cách chứng minh | $H(PW)\,\|\,T$ | $H(PW\,\|\,R)$ hoặc $H(PW\,\|\,T)$ | $H(PW\,\|\,R)$ | $\{R+1\}p_A$ |
| Chống phát lại | Không | Có | Có | Có |
| S lưu | $H(PW)$ | Mật khẩu gốc | Mật khẩu gốc | **Chỉ $H(PW)$** |

### So sánh Bình và Dũng

- **Bình:** muốn kiểm tra $H(PW_A\|R)$ thì S phải có mật khẩu gốc.
- **Dũng:** A chứng minh mình biết $p_A$ bằng cách mã hóa $R+1$. S chỉ cần lưu $p_A$, không cần mật khẩu gốc. Đây là phương án tốt nhất trong bốn.

**Vì sao là $R+1$ chứ không phải $R$:** để câu trả lời khác hẳn câu hỏi, chứng tỏ A thật sự giải và xử lý chứ không chỉ gửi trả.

**Hạn chế còn lại của Dũng:** ai lấy được $p_A$ từ S là giả được A, vì $p_A$ chính là khóa.

## q-is-exam-ck20212-23

### Mục đích

A và B chưa có khóa chung. Nhờ máy chủ tin cậy S cấp **khóa phiên** $k_s$ và xác nhận bên kia. Bước 4 và 5 là thách thức – đáp ứng để B biết A đang có mặt.

```mermaid
sequenceDiagram
    participant A
    participant S
    participant B
    A->>S: ID_A, ID_B, r1
    S->>A: {ID_A, ID_B, r1, ks, vé cho B} khóa p_A
    A->>B: vé: {ID_A, ks, r1} khóa p_B
    B->>A: {r2} khóa ks
    A->>B: {r1 + r2} khóa ks
```

### Người thiết kế nghĩ gì

Giả sử kẻ tấn công E có được một khóa phiên **cũ** $k_s$ và phát lại vé cũ. E mở được $r_2$ ở bước 4, nhưng bước 5 cần cả $r_1$. Người thiết kế tin rằng E không biết $r_1$.

### Vấn đề Đạt tìm ra: $r_1$ tính được

E đã ghi lại **toàn bộ** phiên cũ và nay có $k_s$ cũ:

1. Giải mã bước 4 cũ, được $r_2$ cũ.
2. Giải mã bước 5 cũ, được $r_1+r_2$.
3. Trừ đi: $r_1=(r_1+r_2)-r_2$.

Sau đó E phát lại vé cũ cho B. Vé cũ chứa đúng $r_1$ này. B gửi $r_2'$ mới, E trả lời đúng $\{r_1+r_2'\}k_s$. **B tin rằng đang nói chuyện với A.**

### Cách sửa, chỉ đổi bước 5

$$A\to B:\ \{H(r_1\ \|\ r_2)\}k_s$$

Hàm băm là một chiều nên từ $H(r_1\|r_2)$ và $r_2$ không suy ra được $r_1$.

**Phân tích thêm:** ở bước 1, $r_1$ đã được gửi **rõ**. Nếu E ghi được cả bước 1 thì vẫn biết $r_1$. Muốn chặt chẽ phải mã hóa $r_1$ ở bước 1 bằng $p_A$, hoặc thêm nhãn thời gian vào vé để B loại vé cũ.

## q-is-exam-ck20221-01

### a) Điểm yếu

| Điểm yếu | Kẻ tấn công làm được gì |
|---|---|
| Vé $\{k_s\}k_{BC}$ **không ghi tên** ai | Bob không biết khóa này để nói chuyện với ai. Mallory có thể xưng là Alice |
| Không có yếu tố **làm mới** cho Bob | Eve phát lại vé cũ. Bob nhận lại khóa phiên cũ. Nếu khóa đó đã lộ, Eve đọc và giả được mọi tin |
| Trả lời của Cathy cũng không có yếu tố làm mới | Eve phát lại thông điệp 2 cũ, buộc Alice dùng lại khóa cũ |
| Không có bước **xác nhận khóa** | Alice và Bob không biết bên kia đã có $k_s$ chưa |

### b) Giao thức sửa lại

```mermaid
sequenceDiagram
    participant A as Alice
    participant C as Cathy
    participant B as Bob
    A->>C: A, B, r1
    C->>A: {A, B, r1, ks, vé} khóa k_AC
    Note over A,C: vé = {A, ks, T} khóa k_BC
    A->>B: vé
    B->>A: {r2} khóa ks
    A->>B: {r2 − 1} khóa ks
```

| Thành phần thêm vào | Khắc phục |
|---|---|
| Tên A trong vé, tên B trong trả lời cho Alice | Biết khóa dùng với ai |
| Số ngẫu nhiên $r_1$ | Alice biết trả lời của Cathy là **mới** |
| Nhãn thời gian T trong vé | Bob loại vé quá hạn |
| Bước 4 và 5 với $r_2$ | Hai bên xác nhận cùng có $k_s$ |

Đây là giao thức Needham–Schroeder có cải tiến nhãn thời gian của Denning. Phép mã hóa cần kèm kiểm tra toàn vẹn để không ai sửa được nội dung bên trong.

*Đề không kèm đáp án, đây là một phương án đúng. Phương án khác khắc phục đủ bốn điểm trên cũng được chấp nhận.*

## q-is-exam-ck20221-02

### a) Điểm yếu

**1. Tấn công người đứng giữa.** Khóa công khai gửi trần, không ai chứng nhận nó thuộc về ai.

```mermaid
sequenceDiagram
    participant A as Alice
    participant E as Eve
    participant B as Bob
    A->>E: e_A
    E->>B: e_A
    B->>E: e_B
    E->>A: e_E, thay bằng khóa của Eve
    A->>E: {ks} khóa e_E
    Note over E: giải mã được ks
    E->>B: {ks} khóa e_B
    Note over A,B: hai bên tưởng an toàn, Eve đọc hết
```

**2. Bob không biết ai gửi khóa.** Ai cũng có $e_B$ nên ai cũng tạo được $\{k_s\}e_B$.

**3. Không chống phát lại.** Eve gửi lại $\{k_s\}e_B$ của phiên cũ, Bob vẫn nhận.

### b) Giao thức sửa lại

Dùng **chứng thư số** do CA cấp để chứng minh khóa thuộc về ai, **số ngẫu nhiên** để chống phát lại, **chữ ký** để chứng minh người gửi.

1. A → B: $Cert_A,\ r_1$
2. B → A: $Cert_B,\ r_2,\ Sign_B(r_1\|r_2\|A)$
3. A → B: $X=\{A\,\|\,k_s\}e_B$, kèm $Sign_A(X\|r_1\|r_2\|B)$

| Kiểm tra | Chặn được |
|---|---|
| Chữ ký CA, thời hạn, thu hồi trên chứng thư | Eve thay khóa công khai |
| Chữ ký của A ở bước 3 | Người khác giả làm Alice |
| $r_1$, $r_2$ nằm trong phần được ký | Phát lại phiên cũ |
| Tên B trong phần được ký | Chuyển tiếp thông điệp cho người khác |

*Đề không kèm đáp án, đây là một phương án đúng.*

## q-is-exam-ck20221-03

*Bài giảng hiện có trong bộ tài liệu không dạy WEP. Lời giải dựa trên kiến thức chung về WEP, hãy đối chiếu thêm với tài liệu của lớp.*

### a) Mục tiêu và cách làm

WEP muốn mạng Wi-Fi an toàn ngang với mạng có dây.

| Mục tiêu | Cơ chế |
|---|---|
| **Tính mật** | Mã dòng **RC4**. Khóa mỗi khung = IV 24 bit ghép với khóa chung 40 hoặc 104 bit |
| **Tính toàn vẹn** | Giá trị kiểm tra ICV tính bằng **CRC-32**, mã hóa cùng dữ liệu |
| **Kiểm soát truy cập** | Thách thức – đáp ứng: điểm truy cập gửi chuỗi ngẫu nhiên, máy trạm mã hóa gửi lại |

```mermaid
flowchart LR
    IV["IV 24 bit"] --> R["RC4"]
    K["Khóa chung"] --> R
    R --> KS["Dòng khóa"]
    M["Dữ liệu"] --> CRC["CRC-32"] --> P["Dữ liệu + ICV"]
    M --> P
    KS --> X(("XOR"))
    P --> X
    X --> C["IV gửi rõ + bản mã"]
```

### b) Lỗ hổng

**Tính mật**

1. **IV quá ngắn.** Chỉ có $2^{24}\approx16{,}8$ triệu giá trị, mạng bận dùng hết trong vài giờ. Nếu chọn ngẫu nhiên, theo nghịch lý ngày sinh chỉ khoảng 5000 khung là đã có hơn 50% khả năng trùng.
2. **Trùng IV là trùng dòng khóa:** $c_1\oplus c_2=m_1\oplus m_2$, khóa biến mất. Biết một bản rõ là ra bản kia.
3. **Có các IV yếu** làm lộ dần từng byte của khóa. Thu đủ khung là khôi phục được cả khóa.
4. **Khóa chung dùng lâu dài** cho mọi máy, không có cơ chế thay.
5. **Bước xác thực tự làm lộ dòng khóa:** kẻ nghe trộm thấy cả chuỗi thách thức lẫn bản mã của nó.

**Tính toàn vẹn**

1. **CRC không có khóa** và có tính tuyến tính: $CRC(m\oplus\Delta)$ tính được từ $CRC(m)$ và $CRC(\Delta)$. Kẻ tấn công XOR $\Delta\|CRC(\Delta)$ vào bản mã, khung vẫn hợp lệ dù nội dung đã đổi.
2. **Không chống phát lại:** gửi lại khung cũ vẫn được chấp nhận.

**Bài học:** CRC phát hiện lỗi ngẫu nhiên, không chống sửa đổi có chủ ý. Phải dùng MAC. WPA2 thay bằng AES-CCMP.

## q-is-exam-ck20222-25

**Câu này không giải được vì đề trong tài liệu gốc bị cắt**, thiếu thông điệp thứ hai.

Cách làm cho dạng này: hai thông điệp dùng chung khóa OTP nên

$$c_2=c_1\oplus m_1\oplus m_2$$

Vị trí nào hai thông điệp giống nhau thì byte bản mã giữ nguyên. Vị trí khác thì XOR byte cũ với $m_1\oplus m_2$.

**Ví dụ tự đặt** với $c_1$ của đề là `5c73d5340a948c86981bc294` và thông điệp thứ hai là "gui duc 200d": chỉ ký tự thứ 9 khác, 31 ⊕ 32 = 03, nên byte 98 thành 9b. Kết quả `5c73d5340a948c869b1bc294`.

## q-is-exam-ck20241-07

1. Thêm $n$ bit thì số khóa tăng $2^n$ lần.
2. Trong cùng thời gian, số khóa thử được không đổi, nên xác suất thành công **giảm** $2^n$ lần.
3. Cần $2^n\ge1000$. Vì $2^9=512$ còn thiếu, $2^{10}=1024$ là đủ.

Vậy cần thêm **10 bit**.

> **Nên thuộc:** $2^{10}\approx10^3$, $2^{20}\approx10^6$, $2^{30}\approx10^9$.

## q-is-exam-ck20241-33

### a) Lỗi truy cập bộ nhớ

Hàm chỉ kiểm tra con trỏ khác 0, không hề biết mảng dài bao nhiêu. Khi $n$ lớn hơn hoặc bằng số phần tử, lệnh `dst[n] = item` **ghi ra ngoài mảng**.

### b) Điều kiện để thực thi đúng

1. `dst != NULL`.
2. `dst` trỏ tới mảng đã cấp phát và chưa bị giải phóng.
3. `n <` số phần tử của `dst`.

### c) Lỗ hổng trong main()

**Tràn bộ đệm trên ngăn xếp.** `n_items` do người dùng nhập và không được kiểm tra, trong khi `arr` chỉ có 16 phần tử. Nhập `n_items = 30` thì vòng lặp ghi tiếp `arr[16]`, `arr[17]`… đè lên các dữ liệu nằm sau mảng. Cả **số lượng** lẫn **giá trị** ghi vào đều do kẻ tấn công quyết định.

### d) Cách khai thác

Chèn mã độc vào mảng rồi ghi đè địa chỉ trả về:

```svg
<svg viewBox="0 0 640 260" width="640" height="260"><text x="0" y="26">địa chỉ cao</text><text x="0" y="240">địa chỉ thấp</text><rect class="on" x="130" y="8" width="230" height="38"/><rect class="on" x="130" y="46" width="230" height="38"/><rect class="on" x="130" y="84" width="230" height="38"/><rect class="ok" x="130" y="122" width="230" height="38"/><rect class="ok" x="130" y="160" width="230" height="38"/><rect class="ok" x="130" y="198" width="230" height="50"/><text x="245" y="32" text-anchor="middle">Địa chỉ trả về</text><text x="245" y="70" text-anchor="middle">EBP đã lưu</text><text x="245" y="108" text-anchor="middle">Các biến khác</text><text x="245" y="146" text-anchor="middle">arr[15]</text><text x="245" y="184" text-anchor="middle">…</text><text x="245" y="228" text-anchor="middle">arr[0]</text><path class="lr" d="M360 27H590V223H368M378 217L368 223L378 229"/><text x="376" y="20">bị ghi đè bằng địa chỉ của arr</text><text x="376" y="74">bị ghi đè</text><text x="376" y="112">bị ghi đè</text><text x="376" y="172">shellcode, nhập thành</text><text x="376" y="190">các số nguyên</text></svg>
```

1. Đổi shellcode thành các số nguyên 4 byte, nhập lần lượt vào `arr`.
2. Nhập tiếp để vượt qua các biến khác và EBP.
3. Tới ô chứa **địa chỉ trả về**, nhập địa chỉ của `arr`.
4. `main()` kết thúc, thay vì quay về hệ thống thì nhảy vào shellcode.

**Điều kiện thành công**

- Biết hoặc đoán được địa chỉ `arr`, tức không có ASLR hoặc địa chỉ bị lộ.
- Ngăn xếp cho phép thực thi mã.
- Không có giá trị canh giữ (canary), vì ghi liên tiếp sẽ làm hỏng nó.
- Biết đúng khoảng cách từ `arr` tới địa chỉ trả về, và shellcode vừa vùng ghi được.

Nếu ngăn xếp không cho thực thi, kẻ tấn công chuyển sang gọi hàm có sẵn: return-to-libc hoặc ROP.

### e) Mã đã vá

```c
#include <stdio.h>
#define MAX 16

int *appendArr(int *dst, unsigned int size, int item, unsigned int n)
{
    if (dst == 0 || n >= size)      /* biết kích thước để chặn */
        return 0;
    dst[n] = item;
    return dst;
}

int main(void)
{
    int arr[MAX], item, n_items;
    printf("Enter number of items: ");
    if (scanf("%d", &n_items) != 1 || n_items < 0 || n_items > MAX)
        return 1;                   /* kiểm tra dữ liệu nhập */
    for (int i = 0; i < n_items; i++) {
        printf("Enter value of arr[%i]: ", i);
        if (scanf("%d", &item) != 1 || appendArr(arr, MAX, item, i) == 0)
            return 1;
    }
    return 0;
}
```

Sửa ở **hai lớp**: kiểm tra đầu vào trong `main()` và kiểm tra chỉ số trong hàm. Cả số âm cũng phải chặn.

*Đề không kèm đáp án, lời giải dựa trên nội dung bài giảng về tràn bộ đệm.*

## q-is-exam-gk20192-02

Đề này không cho phân tích 11413, nên dùng thẳng thuật toán bình phương liên tiếp.

### Bước 1: tách số mũ

$3532=2048+1024+256+128+64+8+4$, dạng nhị phân 110111001100.

### Bước 2: bình phương liên tiếp

| Số mũ | 1 | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|
| $976^k$ | 976 | 5297 | **5055** | **10731** | 8604 | 4098 |

| Số mũ | 64 | 128 | 256 | 512 | 1024 | 2048 |
|---|---|---|---|---|---|---|
| $976^k$ | **5081** | **355** | **482** | 4064 | **1485** | **2516** |

Ví dụ ô thứ hai: $976^2=952576=83\cdot11413+5297$.

### Bước 3: nhân các ô in đậm

| Nhân thêm | Kết quả mod 11413 |
|---|---|
| 5055 | 5055 |
| 10731 | 10629 |
| 5081 | 11046 |
| 355 | 6671 |
| 482 | 8369 |
| 1485 | 10621 |
| 2516 | **4603** |

Vậy $976^{3532}\equiv$ **4603** $\pmod{11413}$.

**Số phép tính:** 11 lần bình phương và 6 lần nhân, thay cho 3531 lần nhân.

## q-is-exam-gk20192-03

### Logarit rời rạc

Nhân dần với 5, lấy dư cho 23, tới khi gặp 17:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| $5^k$ | 5 | 2 | 10 | 4 | 20 | 8 | **17** |

$$\mathrm{Dlog}_5(17)=7$$

### Giá trị Diffie-Hellman

$\mathrm{DH}_5(5^a,5^b)=(5^b)^a$. Ở đây $a=7$, $5^b=15$, nên chỉ cần tính $15^7\bmod23$, không cần tìm $b$.

1. $15^2=225\equiv18$.
2. $15^3\equiv18\cdot15=270\equiv17$.
3. $15^4\equiv18^2=324\equiv2$.
4. $15^7=15^4\cdot15^3\equiv2\cdot17=34\equiv11$.

$$\mathrm{DH}_5(17,15)=11$$

> **Mẹo:** chỉ cần biết số mũ của **một** bên là tính được. Đó cũng là cách Alice và Bob làm thật.

## q-is-exam-gk20192-04

**Hướng làm:** chia cho $B$ là nhân với $B^{-1}$. Mọi hệ số tính theo modulo 2, nên cộng và trừ đều là XOR, hai số hạng giống nhau thì triệt tiêu.

### Bước 1: nghịch đảo của $B=x^7+x^6+x^3+x^2+1$

Euclid mở rộng trên đa thức, giống hệt với số nguyên:

| Thương $q$ | Dư | Hệ số $t$ của $B$ |
|---|---|---|
| | $B$ | $1$ |
| $x+1$ | $x^6+x^3+x^2$ | $x+1$ |
| $x+1$ | $x^4+x^3+1$ | $x^2$ |
| $x^2+x+1$ | $x+1$ | $x^4+x^3+x^2+x+1$ |
| $x^3$ | $1$ | $x^7+x^6+x^5+x^4+x^3+x^2$ |

Mỗi dòng: $t_{mới}=t_{trước\ nữa}+q\cdot t_{trước}$, bắt đầu từ 0 và 1. Dư bằng 1 nên

$$B^{-1}=x^7+x^6+x^5+x^4+x^3+x^2$$

### Bước 2: nhân với tử

$$(x^6+x^4+x+1)\cdot B^{-1}=x^{13}+x^{12}+x^8+x^7+x^6+x^2$$

### Bước 3: rút gọn theo $P(x)$

Vì $x^8\equiv x^4+x^3+x+1$, thay các bậc từ 8 trở lên:

| Số hạng | Thay bằng |
|---|---|
| $x^{13}=x^5\cdot x^8$ | $x^9+x^8+x^6+x^5$ |
| $x^{12}=x^4\cdot x^8$ | $x^8+x^7+x^5+x^4$ |

Cộng với phần còn lại $x^8+x^7+x^6+x^2$ và triệt tiêu các cặp:

$$x^9+x^8+x^4+x^2$$

Thay tiếp $x^9=x^5+x^4+x^2+x$ và $x^8=x^4+x^3+x+1$:

$$x^5+x^4+x^3+1$$

Kết quả: **$x^5+x^4+x^3+1$**, dạng hexa là {39}.

## q-is-exam-gk20192-05

Đề này **không cho bảng**, nên dùng công thức nhân đôi điểm. Alice biết $a=4$ và nhận $bP=(16,13)$, cần tính $4\cdot(16,13)$, tức nhân đôi hai lần.

$$s=\frac{3x^2+2}{2y},\qquad x'=s^2-2x,\qquad y'=s(x-x')-y\pmod{17}$$

### Lần 1: $2\cdot(16,13)$

1. Tử: $3\cdot16^2+2=770\equiv5$. Mẹo: $16\equiv-1$ nên $16^2\equiv1$.
2. Mẫu: $2\cdot13=26\equiv9$. Nghịch đảo $9^{-1}=2$, vì $9\cdot2=18\equiv1$.
3. $s=5\cdot2=10$.
4. $x'=100-32=68\equiv0$.
5. $y'=10(16-0)-13=147\equiv11$.

Được $(0,11)$.

### Lần 2: $2\cdot(0,11)$

1. Tử: $2$. Mẫu: $22\equiv5$, nghịch đảo $5^{-1}=7$.
2. $s=2\cdot7=14$.
3. $x'=196-0\equiv9$.
4. $y'=14(0-9)-11=-137\equiv16$.

$$abP=(9,16)$$

**Kiểm tra bằng bảng bội của $G=(5,1)$:** $(16,13)=6G$, nên $4\cdot6G=24G=5G=(9,16)$, khớp.

## q-is-exam-gk20192-07

Lập bảng ngược $D_K$ từ bảng đã cho:

| c | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | a | b | c | d | e | f |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $D_K(c)$ | 5 | 7 | 2 | f | b | e | 6 | 3 | 1 | d | 8 | c | 0 | 4 | 9 | a |

### (a) ECB, bản mã c994f88

Tra từng khối:

| c | 9 | 9 | 4 | f | 8 | 8 |
|---|---|---|---|---|---|---|
| 0 | d | d | b | a | 1 | 1 |

Bản rõ: **0ddba11**.

### (b) CBC, bản mã b144f

Khối đầu `b` là IV. Công thức: $m_i=D_K(c_i)\oplus c_{i-1}$.

| $c_i$ | $D_K(c_i)$ | $c_{i-1}$ | XOR nhị phân | $m_i$ |
|---|---|---|---|---|
| 1 | 7 | b | 0111 ⊕ 1011 = 1100 | **c** |
| 4 | b | 1 | 1011 ⊕ 0001 = 1010 | **a** |
| 4 | b | 4 | 1011 ⊕ 0100 = 1111 | **f** |
| f | a | 4 | 1010 ⊕ 0100 = 1110 | **e** |

Bản rõ: **cafe**.

Hai khối `4` giống nhau nhưng giải ra `a` và `f` khác nhau, vì khối trước chúng khác nhau. Đó là ưu điểm của CBC so với ECB.

## q-is-exam-gk20192-08

**Cần chứng minh:** nếu $\mathcal I_1$ an toàn **hoặc** $\mathcal I_2$ an toàn thì $\mathcal I$ an toàn.

**Phát biểu tương đương, dễ chứng minh hơn:** nếu $\mathcal I$ bị phá thì **cả hai** $\mathcal I_1$ và $\mathcal I_2$ đều bị phá.

### Dựng kẻ phá $\mathcal I_1$ từ kẻ phá $\mathcal I$

Giả sử $\mathcal A$ giả mạo được $\mathcal I$ với xác suất $\varepsilon$ đáng kể. Dựng $\mathcal B_1$:

1. $\mathcal B_1$ **tự chọn** khóa $k_2$.
2. Khi $\mathcal A$ xin thẻ của $m$: $\mathcal B_1$ hỏi bên thách thức của $\mathcal I_1$ để lấy $t_1=S_1(k_1,m)$, tự tính $t_2=S_2(k_2,m)$, rồi trả $(t_1,t_2)$.
3. $\mathcal A$ đưa ra bản giả mạo $(m^*,(t_1^*,t_2^*))$ với $m^*$ chưa từng hỏi.
4. $\mathcal B_1$ nộp $(m^*,t_1^*)$.

### Vì sao $\mathcal B_1$ thắng

- Những gì $\mathcal A$ nhận được giống hệt khi tấn công $\mathcal I$ thật, nên $\mathcal A$ vẫn thắng với xác suất $\varepsilon$.
- $V$ chấp nhận nghĩa là $V_1(k_1,m^*,t_1^*)$ cũng chấp nhận.
- $\mathcal B_1$ chỉ hỏi những thông điệp $\mathcal A$ hỏi, nên $m^*$ cũng mới với $\mathcal I_1$.

Vậy $\mathcal B_1$ phá $\mathcal I_1$ với xác suất ít nhất $\varepsilon$.

### Kết luận

Làm **đối xứng**, tự chọn $k_1$, được $\mathcal B_2$ phá $\mathcal I_2$. Vậy $\mathcal I$ bị phá kéo theo cả hai đều bị phá. Trái lại, chỉ cần một hệ an toàn thì $\mathcal I$ an toàn. $\blacksquare$

**Lưu ý phạm vi:** chứng minh này xét giả mạo trên **thông điệp mới**.

## q-is-exam-gk20192-09

**Nhìn lại hệ mật:** người giải mã có khóa bí mật $\alpha$ nhận $v=g^\beta$, tính $v^\alpha=g^{\alpha\beta}=u^\beta$, băm ra khóa đối xứng $k$ rồi giải mã $c$. Muốn dịch bản mã thì chỉ cần sửa $v$ sao cho người kia tính ra **đúng giá trị nhóm đó**, còn $c$ giữ nguyên.

### (a) Từ Bob sang Alice

BK Mail đổi $(v,c)$ thành $(v^\tau,\ c)$ với $\tau=\alpha/\alpha'$.

**Kiểm tra:** Alice tính

$$(v^\tau)^{\alpha'}=g^{\beta\cdot\frac{\alpha}{\alpha'}\cdot\alpha'}=g^{\alpha\beta}$$

Đúng giá trị mà người gửi đã dùng, nên $k$ đúng và giải mã được.

### (b) Từ Alice sang Bob

Bản mã gửi cho Alice dùng $k=H(g^{\alpha'\beta})$. BK Mail đổi $(v,c)$ thành $(v^{1/\tau},\ c)$, với $1/\tau=\alpha'/\alpha$ tính theo modulo $q$.

$$(v^{1/\tau})^{\alpha}=g^{\beta\cdot\frac{\alpha'}{\alpha}\cdot\alpha}=g^{\alpha'\beta}$$

### (c) Khi Bob trở về

Bob phải **tạo cặp khóa mới** và công bố khóa công khai mới, thu hồi khóa cũ.

**Vì sao yêu cầu BK Mail ngừng dịch là chưa đủ:** nếu Alice có được $\tau$, hoặc thông đồng với máy chủ, thì tính được

$$\alpha=\tau\cdot\alpha'$$

tức là có luôn khóa bí mật của Bob.

**Còn BK Mail thì sao?** Chỉ có $\tau$ mà không có $\alpha$ hay $\alpha'$ thì BK Mail không đọc được thư. Đó là điểm hay của cách này.

## q-is-exam-gk20212-01a

**Phép thử Kasiski** tìm độ dài khóa Vigenère từ các cụm lặp lại.

### Ý tưởng

Nếu cùng một cụm chữ trong bản rõ rơi đúng vào **cùng vị trí của khóa** thì cho ra cùng cụm trong bản mã. Khoảng cách giữa hai lần đó phải là **bội của độ dài khóa**.

### Các bước

1. Tìm các cụm từ 3 chữ trở lên lặp lại trong bản mã.
2. Tính khoảng cách giữa các lần lặp, lấy ước chung lớn nhất để đoán độ dài khóa $d$.
3. Chia bản mã thành $d$ nhóm theo vị trí. Mỗi nhóm là một mã dịch vòng, phá bằng tần suất.

### Ví dụ

Khóa ABC, bản rõ THEXYZTHE:

| Vị trí | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Rõ | **T** | **H** | **E** | X | Y | Z | **T** | **H** | **E** |
| Khóa | A | B | C | A | B | C | A | B | C |
| Mã | **T** | **I** | **G** | X | Z | B | **T** | **I** | **G** |

Cụm TIG lặp lại cách nhau 6. Các ước của 6 là 2, 3, 6, trong đó có độ dài đúng là 3. Bản mã dài hơn có nhiều cụm lặp, ước chung sẽ lộ ra rõ hơn.

**Hạn chế:** cụm có thể lặp do tình cờ, nên cần nhiều cụm và loại các khoảng cách lạc.

## q-is-exam-gk20212-01b

### Công thức

$$IC=\frac{\sum_i f_i(f_i-1)}{n(n-1)}$$

$f_i$ là số lần xuất hiện của chữ thứ $i$, $n$ là số chữ cái.

### Mẹo chỉ duyệt một lần

Khi gặp một chữ đã xuất hiện $f$ lần, nó tạo thêm đúng $f$ **cặp trùng** mới. Cộng dồn $f$ trước khi tăng, cuối cùng được tổng số cặp trùng $\sum\frac{f_i(f_i-1)}2$.

```c
#include <ctype.h>

double IC(const char *S)
{
    long f[26] = {0}, n = 0, pairs = 0;
    for (; *S; S++) {
        int c = toupper((unsigned char)*S) - 'A';
        if (c < 0 || c >= 26) continue;   /* bỏ dấu cách, số */
        pairs += f[c];                    /* số cặp trùng mới */
        f[c]++;
        n++;
    }
    return n < 2 ? 0.0 : 2.0 * pairs / ((double)n * (n - 1));
}
```

### Chạy tay với S = "ABAA"

| Chữ | f trước đó | pairs |
|---|---|---|
| A | 0 | 0 |
| B | 0 | 0 |
| A | 1 | 1 |
| A | 2 | 3 |

$IC=\dfrac{2\cdot3}{4\cdot3}=0{,}5$. Đối chiếu công thức: $f_A=3$, $\dfrac{3\cdot2+1\cdot0}{12}=0{,}5$, khớp.

**Ý nghĩa:** tiếng Anh có IC khoảng 0,065, chuỗi ngẫu nhiên khoảng 0,038.

## q-is-exam-gk20212-02a

**Chìa khóa:** RSA bắt buộc $\gcd(e,\varphi(n))=1$. Với $e=111=3\cdot37$, số $p-1$ và $q-1$ không được chia hết cho 3 hay 37. Điều này loại gần hết ứng viên.

### Khoảng của p và q

Câu a dành cho ĐV lẻ, nên ĐV mod 4 bằng 1 hoặc 3.

| ĐV | ĐV mod 4 | Khoảng |
|---|---|---|
| 1, 5, 9 | 1 | $(30,\ 50)$ |
| 3, 7 | 3 | $(50,\ 70)$ |

### Khoảng (30, 50)

| Số nguyên tố | $p-1$ | Chia hết cho 3? | |
|---|---|---|---|
| 31 | 30 | có | loại |
| 37 | 36 | có | loại |
| **41** | 40 | không | giữ |
| 43 | 42 | có | loại |
| **47** | 46 | không | giữ |

Còn đúng một cặp: $p,q=41,47$. $\varphi(n)=40\cdot46=1840$, $d=111^{-1}\bmod1840=$ **431**.

Kiểm tra: $111\cdot431=47841=26\cdot1840+1$.

### Khoảng (50, 70)

53 và 59 giữ lại, 61 và 67 bị loại vì 60 và 66 chia hết cho 3. $\varphi(n)=52\cdot58=3016$, $d=$ **951**.

Kiểm tra: $111\cdot951=105561=35\cdot3016+1$.

### Kết luận

Mỗi trường hợp chỉ có một cặp nên Eve đoán đúng với **xác suất 1**.

> **Bài học:** không được tiết lộ gì về $p$ và $q$. Công khai $e$ là bình thường, nhưng kết hợp với khoảng hẹp thì lộ hết.

## q-is-exam-gk20212-02b

### Quy luật của bảng

- Mỗi hàng: $n_1=q\cdot n_2+r$.
- Hàng sau: $n_1'=n_2$, $n_2'=r$, $a_1'=a_2$, $b_1'=b_2$, $a_2'=a_1-q\,a_2$, $b_2'=b_1-q\,b_2$.
- Hàng đầu luôn khởi tạo $a_1=1$, $b_1=0$, $a_2=0$, $b_2=1$.

### Khôi phục

1. Hàng dưới có $n_1=11$, $n_2=4$. Suy ra hàng bị nhòe có $n_2=11$, $r=4$.
2. Hàng dưới có $b_2=-3$. Mà $b_2'=b_1-q\,b_2=0-q\cdot1$, nên $q=3$.
3. $n_1=3\cdot11+4=37$.

| n1 | n2 | r | q | a1 | b1 | a2 | b2 |
|---|---|---|---|---|---|---|---|
| **37** | **11** | **4** | **3** | **1** | **0** | **0** | **1** |
| 11 | 4 | 3 | 2 | 0 | 1 | 1 | −3 |
| 4 | 3 | 1 | 1 | 1 | −3 | −2 | 7 |
| 3 | 1 | 0 | 3 | −2 | 7 | 3 | −10 |

Hàng cuối trong đề ghi $n_1=2$. Theo quy luật phải là **3**, vì $n_1'=n_2=3$ và $3=3\cdot1+0$.

### Hai số trong phép tính

Là **11 và 37**, tính $11^{-1}\bmod37$. Hàng cuối cho $3\cdot37-10\cdot11=1$, nên

$$11^{-1}\equiv-10\equiv27\pmod{37}$$

**Kiểm tra:** $11\cdot27=297=8\cdot37+1$.

## q-is-exam-gk20212-03

| | Email của Alice | Đa phương tiện của Bob |
|---|---|---|
| Công cụ phù hợp | **Chữ ký số** kết hợp hàm băm | **MAC** hoặc HMAC với khóa phiên |
| Khóa chung có sẵn? | Không, người nhận có thể chưa từng liên lạc | Có, hai bên đang trong một phiên |
| Hai bên cùng trực tuyến? | Không | Có |
| Cần chống phủ nhận? | **Thường cần** | Hiếm khi |
| Số lượng thông điệp | Ít, chậm vài mili giây không sao | Hàng trăm gói mỗi giây |
| Số người nhận | Có thể nhiều | Thường là một |

### Vì sao chữ ký số hợp với email

Ai có khóa công khai cũng kiểm tra được, không cần hẹn khóa trước. Ký một lần gửi cho nhiều người. Người gửi không chối được.

### Vì sao MAC hợp với đa phương tiện

MAC nhanh hơn chữ ký số hàng trăm tới hàng nghìn lần và thẻ ngắn, đáp ứng thời gian thực. Khóa phiên thỏa thuận một lần đầu buổi. Nên thêm **số thứ tự** vào phần được tính MAC để chống phát lại và đảo gói.

> **Quy tắc chọn:** cần bên thứ ba kiểm chứng thì dùng chữ ký số. Chỉ hai bên tin nhau và cần nhanh thì dùng MAC.

## q-is-exam-gk20221-01

Kết quả phụ thuộc mã số của từng người. Dưới đây là các bước, kèm ví dụ với số nhỏ để theo dõi.

### a) Xây dựng RSA

1. Tìm $p$ là số nguyên tố lớn nhất nhỏ hơn $abcd$, $q$ là số nguyên tố lớn nhất nhỏ hơn $dcba$ và khác $p$.
2. $n=p\cdot q$, $\varphi(n)=(p-1)(q-1)$.
3. Chọn $e$ sao cho $\gcd(e,\varphi(n))=1$. Thử 3, 5, 7, 17, 65537.
4. $d=e^{-1}\bmod\varphi(n)$ bằng Euclid mở rộng.
5. Khóa công khai $(n,e)$, khóa bí mật $(n,d)$.

### b) Mã hóa tên T

1. Đổi từng ký tự sang ASCII 8 bit, nối lại.
2. Độ dài khối $k=\lfloor\log_2n\rfloor$ bit. Cắt chuỗi thành khối $k$ bit, khối cuối thiếu thì đệm và ghi lại số bit đệm. Mỗi khối là một số $m_i<n$.
3. $c_i=m_i^e\bmod n$.
4. Ghi mỗi $c_i$ bằng $k+1$ bit, vì $c_i$ có thể lớn hơn $2^k$.

### c) Giải mã C

1. Cắt C thành khối $k+1$ bit.
2. $m_i=c_i^d\bmod n$, ghi lại bằng $k$ bit.
3. Nối các khối, bỏ phần đệm, cứ 8 bit đổi thành một ký tự.

### Ví dụ nhỏ

$p=11,\ q=13$: $n=143$, $\varphi(n)=120$, $e=7$, $d=103$. $k=\lfloor\log_2143\rfloor=7$ bit.

Chữ "A" là 01000001. Khối 7 bit đầu là $0100000=32$: $c=32^7\bmod143=98$, ghi bằng 8 bit là 01100010. Giải mã: $98^{103}\bmod143=32$.

> **Vì sao khối phải nhỏ hơn n:** RSA chỉ phân biệt các số từ 0 đến $n-1$. Khối lớn hơn sẽ giải mã ra số khác.

Nếu mã số tận cùng bằng 0 thì $dcba$ rất nhỏ, có thể không có $q$, khi đó phải chọn lại.

## q-is-exam-gk20221-02

### a) Giao thức

Ký hiệu: $k_{UA},k_{UB}$ là khóa công khai, $k_{RA},k_{RB}$ là khóa riêng, $N$ là số dùng một lần, $k_S$ là khóa phiên.

**A gửi M cho B**

1. Tạo chữ ký: $sig=E(k_{RA},\ H(ID_A\|ID_B\|N\|M))$.
2. Sinh khóa phiên $k_S$ ngẫu nhiên.
3. Gửi: $E(k_{UB},k_S)\ \|\ E(k_S,\ ID_A\|N\|M\|sig)$.

**B nhận**

1. Dùng $k_{RB}$ lấy $k_S$.
2. Dùng $k_S$ giải mã được $ID_A,N,M,sig$.
3. Kiểm tra $N$ chưa từng gặp.
4. Tính lại $H(ID_A\|ID_B\|N\|M)$, so với giá trị mở từ $sig$ bằng $k_{UA}$.

```mermaid
flowchart LR
    M["M"] --> H["Băm và ký<br/>bằng khóa riêng của A"] --> G["Ghép M với chữ ký"]
    M --> G
    G --> E["Mã hóa bằng kS"]
    K["kS ngẫu nhiên"] --> E
    K --> P["Mã hóa kS bằng<br/>khóa công khai của B"]
    E --> S["Gửi cho B"]
    P --> S
```

### b) Lập luận

| Tính chất | Vì sao đạt |
|---|---|
| **Tính mật** | Chỉ B có $k_{RB}$ nên chỉ B lấy được $k_S$, từ đó đọc được M |
| **Toàn vẹn** | Đổi M thì giá trị băm đổi, không khớp chữ ký. Không có $k_{RA}$ thì không ký lại được |
| **Xác thực** | Chữ ký mở được bằng $k_{UA}$ thì phải do A tạo |

**Hai chi tiết nhỏ nhưng quan trọng**

- $ID_B$ nằm trong phần ký để B không thể chuyển thư A đã ký cho người khác rồi nói A gửi cho họ.
- $N$ để chống phát lại.

**Vì sao dùng khóa phiên thay vì mã hóa M thẳng bằng RSA:** RSA chậm và chỉ mã hóa được khối ngắn hơn $n$.

## q-is-exam-gk20221-03

*Đây là câu hỏi ý kiến cá nhân, không có đáp án đúng sai. Nên viết thật và cụ thể.*

**Gợi ý cách viết để được trọn điểm**

- **a) Điều tâm đắc:** chọn một nội dung cụ thể, nói rõ vì sao thú vị và đã dùng vào đâu. Ví dụ: "Em thích phần Diffie-Hellman vì hai người chưa từng gặp vẫn tạo được khóa chung trên kênh công khai. Học xong em hiểu biểu tượng ổ khóa trên trình duyệt nghĩa là gì."
- **b) Điều cần cải thiện:** nêu vấn đề kèm đề xuất. Ví dụ: "Phần tính toán trên đường cong elliptic đi khá nhanh, em mong có thêm bài tập giải mẫu trên lớp."

Tránh viết chung chung như "môn học rất hay và bổ ích".

## q-is-exam-gk20222-03

### Logarit rời rạc

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $5^k$ mod 23 | 5 | 2 | 10 | 4 | 20 | 8 | 17 | **16** |

$$\mathrm{Dlog}_5(16)=8$$

### Diffie-Hellman

$\mathrm{DH}_5(16,15)=15^8\bmod23$. Số mũ 8 nên chỉ cần bình phương ba lần:

1. $15^2=225\equiv18$.
2. $15^4\equiv18^2=324\equiv2$.
3. $15^8\equiv2^2=4$.

$$\mathrm{DH}_5(16,15)=4$$

**Kiểm tra:** $15=5^{17}$, $8\cdot17=136\equiv4\pmod{22}$, $5^4=4$, khớp.

## q-is-exam-gk20222-05

$\mathbb Z_n^*$ gồm các số từ 1 đến $n-1$ **nguyên tố cùng nhau** với $n$. Số phần tử là hàm Euler $\varphi(n)$.

1. Phân tích: $170=2\cdot5\cdot17$.
2. Các thừa số nguyên tố khác nhau: $\varphi(170)=(2-1)(5-1)(17-1)=1\cdot4\cdot16=$ **64**.

> **Công thức chung:** $\varphi(n)=n\prod\left(1-\dfrac1p\right)$. Nếu có thừa số lặp, ví dụ $p^k$, thì phần đó là $p^k-p^{k-1}$.

## q-is-exam-gk20222-08

**Hướng làm:** nhân tử với nghịch đảo của mẫu. Hệ số tính theo modulo 2.

### Bước 1: nghịch đảo của mẫu $B=x^7+x^6+x^3+x^2+1$

| Thương $q$ | Dư | Hệ số $t$ |
|---|---|---|
| | $B$ | $1$ |
| $x+1$ | $x^6+x^3+x^2$ | $x+1$ |
| $x+1$ | $x^4+x^3+1$ | $x^2$ |
| $x^2+x+1$ | $x+1$ | $x^4+x^3+x^2+x+1$ |
| $x^3$ | $1$ | $x^7+x^6+x^5+x^4+x^3+x^2$ |

$B^{-1}=x^7+x^6+x^5+x^4+x^3+x^2$.

### Bước 2: nhân

$$(x^7+x^4+x+1)\cdot B^{-1}=x^{14}+x^{13}+x^{12}+x^7+x^6+x^2$$

### Bước 3: rút gọn theo $x^8\equiv x^4+x^3+x+1$

| Số hạng | Thay bằng |
|---|---|
| $x^{14}$ | $x^{10}+x^9+x^7+x^6$ |
| $x^{13}$ | $x^9+x^8+x^6+x^5$ |
| $x^{12}$ | $x^8+x^7+x^5+x^4$ |

Cộng tất cả với $x^7+x^6+x^2$, triệt tiêu từng cặp, còn $x^{10}+x^7+x^6+x^4+x^2$.

Kiểm từng bậc: $x^9$ hai lần mất, $x^8$ hai lần mất, $x^7$ ba lần còn một, $x^6$ ba lần còn một, $x^5$ hai lần mất.

Thay $x^{10}=x^6+x^5+x^3+x^2$:

$$x^7+x^5+x^4+x^3$$

Kết quả: **$x^7+x^5+x^4+x^3$**, dạng hexa là {B8}.

## q-is-exam-gk20222-10

Alice biết $a=4$ và nhận $bP=(10,11)$. Khóa chung là $4\cdot(10,11)$.

### Cách 1: dùng bảng bội của $G=(5,1)$ ở câu trước

1. $(10,11)=16G$.
2. $4\cdot16G=64G$, rút gọn $64\bmod19=7$.
3. $7G=$ **(0,6)**.

### Cách 2: nhân đôi hai lần bằng công thức

| | $s=\frac{3x^2+2}{2y}$ | $x'=s^2-2x$ | $y'=s(x-x')-y$ |
|---|---|---|---|
| $2(10,11)$ | $13\cdot5^{-1}=13\cdot7\equiv6$ | $36-20=16$ | $6(10-16)-11=-47\equiv4$ |
| $2(16,4)$ | $5\cdot8^{-1}=5\cdot15\equiv7$ | $49-32=17\equiv0$ | $7(16-0)-4=108\equiv6$ |

Kết quả (0,6), khớp cách 1.

## q-is-exam-gk20222-13

### (a) ECB: tra bảng từng chữ

| Rõ | N | M | A | T | T | T |
|---|---|---|---|---|---|---|
| Mã | O | G | P | V | V | V |

Kết quả: **OGPVVV**.

### (b) CBC với IV = X

$c_i=E_K(m_i+c_{i-1}\bmod26)$.

| $m_i$ | $c_{i-1}$ | Tổng mod 26 | $c_i$ |
|---|---|---|---|
| N = 13 | X = 23 | 36 → 10 = K | **U** |
| M = 12 | U = 20 | 32 → 6 = G | **R** |
| A = 0 | R = 17 | 17 = R | **N** |
| T = 19 | N = 13 | 32 → 6 = G | **R** |
| T = 19 | R = 17 | 36 → 10 = K | **U** |
| T = 19 | U = 20 | 39 → 13 = N | **O** |

Kết quả: **URNRUO**. Nếu đề yêu cầu ghi cả IV thì là XURNRUO.

**So sánh:** ba chữ T liền nhau cho VVV ở ECB, nhưng cho R, U, O ở CBC. CBC giấu được sự lặp lại.

## q-is-exam-gk20222-15

**Cả hai đều không an toàn.** Muốn chỉ ra điều đó, cần tạo được thẻ hợp lệ cho một thông điệp **chưa từng hỏi**.

### (a) $t=F_k(m_1)\oplus\cdots\oplus F_k(m_\ell)$

XOR không quan tâm thứ tự, nên **đổi chỗ các khối** không làm đổi thẻ.

1. Hỏi thẻ của $m_1\|m_2$ với $m_1\ne m_2$, được $t$.
2. Nộp $(m_2\|m_1,\ t)$. Hợp lệ và là thông điệp mới.

Còn nhanh hơn, không cần hỏi: thông điệp $x\|x$ luôn có thẻ $F_k(x)\oplus F_k(x)=0$.

### (b) $t=F_k(\langle1\rangle\|m_1)\oplus\cdots\oplus F_k(\langle\ell\rangle\|m_\ell)$

Thêm số thứ tự thì hết đổi chỗ được, nhưng vẫn **ghép nối** được. Chọn $a\ne c$ và $b\ne d$, hỏi ba thẻ:

| Hỏi | Thẻ |
|---|---|
| $a\|b$ | $F_k(1a)\oplus F_k(2b)$ |
| $c\|b$ | $F_k(1c)\oplus F_k(2b)$ |
| $a\|d$ | $F_k(1a)\oplus F_k(2d)$ |

XOR cả ba, các cặp giống nhau triệt tiêu:

$$t_1\oplus t_2\oplus t_3=F_k(1c)\oplus F_k(2d)$$

Đó đúng là thẻ của $c\|d$, một thông điệp chưa từng hỏi.

> **Bài học:** thẻ là tổng XOR của các phần độc lập thì luôn cộng trừ ra thẻ mới được. Cách khắc phục là để các khối phụ thuộc nhau như CMAC, hoặc dùng HMAC.

## q-is-exam-gk20222-20

**Ý chính:** DSA là bản cải tiến của ElGamal, làm việc trong **nhóm con nhỏ cấp q** nên chữ ký ngắn và nhanh hơn.

| | ElGamal | DSA |
|---|---|---|
| Phần tử sinh $g$ | Sinh cả $\mathbb Z_p^*$, cấp $p-1$ | Sinh nhóm con cấp $q$, với $q$ là ước nguyên tố của $p-1$ |
| $r$ | $g^k\bmod p$ | $(g^k\bmod p)\bmod q$ |
| $s$ | $(m-xr)k^{-1}\bmod(p-1)$ | $(H(m)+xr)k^{-1}\bmod q$ |
| Kiểm tra | $y^r r^s\equiv g^m\pmod p$ | $(g^{u_1}y^{u_2}\bmod p)\bmod q=r$ |
| Số lần lũy thừa khi kiểm tra | 3, số mũ dài | 2, số mũ ngắn |
| Độ dài chữ ký, $p$ dài 2048 bit | $2\cdot2048=4096$ bit | $2\cdot256=512$ bit |
| Hàm băm | Không bắt buộc trong định nghĩa gốc | Quy định sẵn |

Với DSA: $w=s^{-1}\bmod q$, $u_1=H(m)w$, $u_2=rw$.

**Điểm chung:** cùng dựa trên bài toán logarit rời rạc, cùng cần số ngẫu nhiên $k$ **mới** cho mỗi chữ ký. Dùng lại $k$ là lộ khóa bí mật.

## q-is-exam-gk20231-1-1

**Ý tưởng:** kẻ tấn công dựa vào tần suất. Muốn khó phá nhất thì làm cho mọi ký hiệu trong bản mã xuất hiện **đều nhau**. Có 10 chữ số, chia cho mỗi chữ cái số lượng **tỉ lệ với tần suất**.

| Chữ | Tần suất | Số chữ số | Ví dụ gán | Xác suất mỗi chữ số |
|---|---|---|---|---|
| a | 40% | 4 | 0, 3, 5, 8 | $40\%/4=10\%$ |
| b | 20% | 2 | 1, 6 | $20\%/2=10\%$ |
| c | 10% | 1 | 4 | $10\%$ |
| d | 30% | 3 | 2, 7, 9 | $30\%/3=10\%$ |

**Mã hóa:** gặp chữ nào thì chọn **ngẫu nhiên** một chữ số trong nhóm của nó. Ví dụ "aab" có thể thành 081 hoặc 536.

**Giải mã:** các nhóm không chung chữ số nào nên luôn tìm lại được đúng chữ.

**Vì sao khó phá nhất:** mỗi chữ số đều có xác suất 10%, thống kê từng ký hiệu không cho thông tin gì. Cách này gọi là **mã thế đồng âm**.

**Vẫn còn sơ hở:** tần suất của các **cặp** ký tự, ví dụ sau chữ này hay gặp chữ kia, chưa được che.

## q-is-exam-gk20231-1-2

Đặt $Y=X\bmod4$ rồi làm theo hàng của mình. Kết quả phụ thuộc cặp $p,q$ bạn chọn, dưới đây là một lựa chọn cho mỗi trường hợp.

### Kết quả theo Y

| Y | Khoảng | p, q | n | φ(n) | e | d | M | C |
|---|---|---|---|---|---|---|---|---|
| 0 | (11, 21) | 13, 17 | 221 | 192 | 5 | 77 | 17 | **153** |
| 1 | (13, 23) | 17, 19 | 323 | 288 | 5 | 173 | 16 | **118** |
| 2 | (15, 25) | 17, 19 | 323 | 288 | 5 | 173 | 19 | **304** |
| 3 | (17, 27) | 19, 23 | 437 | 396 | 5 | 317 | 18 | **417** |

### Làm mẫu với Y = 0

1. $k=2\cdot0+1=1$, chọn $p=13$, $q=17$. $n=221$, $\varphi(n)=12\cdot16=192$.
2. $e$ nhỏ nhất: 2, 3, 4 đều có ước chung với $192=2^6\cdot3$, nên $e=5$.
3. $d=5^{-1}\bmod192$: $192=38\cdot5+2$, $5=2\cdot2+1$. Suy ra $1=5-2(192-38\cdot5)=77\cdot5-2\cdot192$, vậy $d=77$.
4. $M=00010001_2\oplus0=17$.
5. $C=17^5\bmod221$: $17^2=289\equiv68$, $17^4\equiv68^2=4624\equiv204$, $17^5\equiv204\cdot17=3468\equiv153$.

### Ý 4: gửi vừa mật vừa xác thực

**Ký trước, mã hóa sau:**

1. Ký M bằng **khóa riêng của người gửi**, để xác thực.
2. Mã hóa cả M và chữ ký bằng **khóa công khai của người nhận**, để giữ bí mật.

Người nhận mở bằng khóa riêng của mình, rồi kiểm tra chữ ký bằng khóa công khai của người gửi. Cần thêm nhãn thời gian hoặc số dùng một lần để chống phát lại.

## q-is-exam-gk20231-1-3

**Chuỗi suy luận:** cỡ MAC → dữ liệu mỗi gói → số gói mỗi tệp → số gói mỗi giây → tốc độ băm cần có → chip rẻ nhất.

### Bước 1: dữ liệu mỗi gói

MAC dài $(Y+2)\cdot16$ bit $=2(Y+2)$ byte. Gói 128 byte.

| Y | MAC | Dữ liệu mỗi gói | Gói cho tệp A, B, C |
|---|---|---|---|
| 0 | 4 byte | 124 byte | 10, 13, 15 |
| 1 | 6 byte | 122 byte | 10, 13, 15 |
| 2 | 8 byte | 120 byte | 10, 13, 15 |
| 3 | 10 byte | 118 byte | 11, 13, 16 |

Ví dụ tệp C với $Y=0$: $\lceil1800/124\rceil=15$ gói.

### Bước 2: trường hợp nhiều gói nhất

Tính số gói trên mỗi byte. Với $Y=0,1,2$: A là $10/1200=0{,}00833$, B là $13/1500=0{,}00867$, C là $15/1800=0{,}00833$. Nặng nhất là 50% C và 50% B:

$$\frac{0{,}00833+0{,}00867}2=0{,}0085\text{ gói/byte}$$

Với $Y=3$: nặng nhất là 50% C và 50% A, được $0{,}00903$ gói/byte.

### Bước 3: số lần băm mỗi giây

Mỗi gói một lần tính MAC. Dữ liệu mỗi giây là $\dfrac{(Y+1)\cdot10^{11}}{3600}$ byte.

| Y | Gói mỗi giây |
|---|---|
| 0 | 236.000 |
| 1 | 472.000 |
| 2 | 708.000 |
| 3 | 1.003.000 |

### Bước 4: chọn chip

| Chip | Tốc độ | Giá |
|---|---|---|
| Scorpion-1 | 10.000 mỗi giây | 1.000 USD |
| Scorpion-2 | 100.000 | 2.000 USD |
| Scorpion-3 | 1.000.000 | $3^{1{,}5}\cdot1000\approx5.196$ USD |

- $Y=0$: cần 3 chip Scorpion-2 giá 6.000, đắt hơn một Scorpion-3. Chọn **một Scorpion-3, khoảng 5.196 USD**.
- $Y=1,2$: cũng **một Scorpion-3**.
- $Y=3$: vượt 1 triệu một chút, thêm một Scorpion-1: khoảng **6.196 USD**.

**Giả thiết:** một lần băm cho mỗi MAC, 100 GB là $10^{11}$ byte, và tải phân bố đều theo thời gian. Nếu đề định nghĩa khác thì thay số vào đúng chuỗi trên.

## q-is-exam-gk20231-2-1

Khóa là cặp $(Z_1,Z_2)$. Đếm từng thành phần.

1. **$Z_2$ tùy ý:** phép cộng luôn đảo ngược được, có 30 giá trị.
2. **$Z_1$ phải có nghịch đảo** modulo 30, nếu không hai chữ khác nhau cho cùng bản mã. Điều kiện $\gcd(Z_1,30)=1$:

$$\varphi(30)=(2-1)(3-1)(5-1)=8$$

Đó là 1, 7, 11, 13, 17, 19, 23, 29.

3. Tổng: $8\cdot30=$ **240 khóa**.

**Ví dụ $Z_1$ hỏng:** $Z_1=2$ thì $X=0$ và $X=15$ đều cho $Y=Z_2$, không giải mã được.

Trong 240 khóa có một khóa vô dụng $Z_1=1,Z_2=0$, bản mã giống hệt bản rõ. Nếu không tính thì còn 239.

## q-is-exam-gk20231-2-2

Đặt $Y=X\bmod4$, $e=2Y+3$. Trong đề, $N$ chính là modulus $n=p\cdot q$ vừa tạo ở ý 1.

### Chọn p, q

Phải có $\gcd(e,(p-1)(q-1))=1$. Các số nguyên tố trong khoảng: 11, 13, 17, 19.

- $e=3$ hoặc 9: loại 13 và 19 vì 12 và 18 chia hết cho 3. Chỉ còn **11, 17**.
- $e=5$: loại 11 vì 10 chia hết cho 5.
- $e=7$: số nào cũng được.

| Y | e | p, q | n | φ(n) | d | M | C |
|---|---|---|---|---|---|---|---|
| 0 | 3 | 11, 17 | 187 | 160 | 107 | 25 | **104** |
| 1 | 5 | 13, 17 | 221 | 192 | 77 | 31 | **148** |
| 2 | 7 | 11, 13 | 143 | 120 | 103 | 29 | **94** |
| 3 | 9 | 11, 17 | 187 | 160 | 89 | 25 | **59** |

### Làm mẫu với Y = 0

1. $n=187$, $\varphi(n)=10\cdot16=160$.
2. $160=53\cdot3+1$ nên $3^{-1}\equiv-53\equiv107$. Kiểm tra $3\cdot107=321=2\cdot160+1$.
3. $n\bmod16=187-11\cdot16=11=1011_2$. $M=00010010\oplus00001011=00011001_2=25$.
4. $C=25^3\bmod187$: $25^2=625\equiv64$, $64\cdot25=1600\equiv104$, vậy $C=104$.

**Kiểm tra:** $104^{107}\bmod187=25$, đúng bằng M.

### Ý 4: vừa mật vừa xác thực

Ký M bằng khóa riêng của người gửi, rồi mã hóa cả M và chữ ký bằng khóa công khai của người nhận. Thêm số dùng một lần để chống phát lại.

## q-is-exam-gk20231-2-3

### Kịch bản tấn công

Mallory chuẩn bị hai văn bản: $D_1$ có lợi cho Alice, $D_2$ bất lợi. Từ mỗi văn bản tạo $n$ **biến thể** cùng nội dung, khác vài dấu cách. Tìm một cặp, mỗi bên một bản, có **cùng giá trị băm**. Đưa Alice ký bản có lợi, rồi dán chữ ký sang bản bất lợi.

### Bước 1: cần bao nhiêu biến thể

Có $n^2$ cặp, mỗi cặp trùng với xác suất $2^{-m}$:

$$P\approx1-e^{-n^2/2^m}=0{,}75\Rightarrow n=\sqrt{2^m\ln4}\approx1{,}177\cdot2^{m/2}$$

Phải băm cả hai nhóm, tổng $2n$ lần trong $24\cdot3600=86400$ giây.

### Bước 2: tốc độ và chip

| Y | m (bit) | n | Tốc độ cần | Mua rẻ nhất | Chi phí |
|---|---|---|---|---|---|
| 0 | 72 | $8{,}09\cdot10^{10}$ | $1{,}87\cdot10^6$/s | 2 Scorpion-3 | khoảng **10.392 USD** |
| 1 | 80 | $1{,}29\cdot10^{12}$ | $3{,}00\cdot10^7$/s | 3 Scorpion-4 | **48.000 USD** |
| 2 | 88 | $2{,}07\cdot10^{13}$ | $4{,}80\cdot10^8$/s | 1 Scorpion-6 | **216.000 USD** |
| 3 | 96 | $3{,}31\cdot10^{14}$ | $7{,}67\cdot10^9$/s | 1 Scorpion-7 | khoảng **907.500 USD** |

### Bước 3: kiểm tra phần mềm tạo văn bản

MultiplyText chỉ tạo $10^6$ bản mỗi giây, chậm hơn tốc độ băm cần thiết ở **mọi** trường hợp. Kết quả trên giả thiết Mallory chạy nhiều bản phần mềm song song, chi phí không đáng kể so với chip. Ví dụ $Y=0$ cần 2 bản chạy cùng lúc. Nên nêu rõ giả thiết này trong bài làm.

> **Bài học:** băm $m$ bit chỉ chống được tấn công ngày sinh ở mức $2^{m/2}$. Vì vậy ngày nay dùng ít nhất 256 bit.

## q-is-exam-gk20242-p1-37

### Tấn công mở rộng độ dài vào H(k ∥ m)

Các hàm băm như MD5, SHA-1, SHA-256 xử lý lần lượt từng khối. **Giá trị băm chính là trạng thái sau khối cuối**, nên ai có giá trị băm đều có thể băm tiếp.

```mermaid
flowchart LR
    IV["Giá trị đầu"] --> F1["Khối k, m1"] --> F2["Khối đệm"] --> H1["h1 = H(k ∥ m1)<br/>kẻ tấn công thấy"]
    H1 --> F3["Khối m2<br/>tự thêm"] --> H2["h2 hợp lệ<br/>không cần biết k"]
```

1. Biết $h_1=H(k\|m_1)$, $m_1$ và độ dài của $k$. Độ dài khóa có thể thử lần lượt.
2. Tính phần đệm mà hàm băm đã thêm vào sau $k\|m_1$.
3. Nạp $h_1$ làm trạng thái đầu, băm tiếp $m_2$, được $h_2$.
4. $h_2=H(k\|m_1\|\text{đệm}\|m_2)$ là mã hợp lệ cho thông điệp dài hơn.

**Ví dụ:** `chuyen=100` thành `chuyen=100…&chuyen=9999`.

### Vì sao HMAC chặn được

$$HMAC(k,m)=H\big((k\oplus opad)\ \|\ H((k\oplus ipad)\ \|\ m)\big)$$

- Kẻ tấn công chỉ thấy kết quả của lần băm **ngoài**. Trạng thái của lần băm **trong** không lộ ra, nên không có chỗ để băm tiếp.
- Nối thêm vào sau kết quả ngoài chỉ được giá trị vô nghĩa, vì đầu vào lần băm ngoài có độ dài cố định.

### Vì sao H kháng đụng độ yếu mà HMAC vẫn đứng vững

Muốn tìm đụng độ, kẻ tấn công phải **tự tính** giá trị băm rất nhiều lần. Trong HMAC, lần băm trong bắt đầu bằng khóa bí mật nên họ không tự tính được, phải hỏi từng cái một. Độ an toàn của HMAC dựa vào việc hàm nén có khóa trông như ngẫu nhiên, không dựa thẳng vào tính kháng đụng độ.

Bằng chứng thực tế: MD5 đã bị tìm ra đụng độ nhưng HMAC-MD5 chưa bị phá theo cách đó. Dù vậy hệ thống mới vẫn nên dùng SHA-256.

## q-is-exam-gk20242-p1-38

1. Tấn công ngày sinh vào băm $n$ bit tốn khoảng $2^{n/2}$ phép thử.
2. Thời gian phải tăng $\dfrac{81475}{47}\approx1733{,}5$ lần.
3. Thêm $\Delta$ bit thì công sức tăng $2^{\Delta/2}$ lần: $2^{\Delta/2}\ge1733{,}5$.
4. $\Delta\ge2\log_2(1733{,}5)=2\cdot10{,}76=21{,}52$.
5. Làm tròn lên: **22 bit**.

**Kiểm tra:** thêm 22 bit, công sức tăng $2^{11}=2048$ lần, đủ. Thêm 21 bit chỉ tăng $2^{10{,}5}\approx1448$ lần, thiếu.

> **Dễ nhầm:** quên chia 2 ở số mũ, ra 11 bit. Đó là đáp án cho vét cạn, không phải ngày sinh.
