## q-is-bank-duc-2.1

**Ý tưởng:** dùng chung khóa thì khóa tự triệt tiêu.

$$c_1\oplus c_2=(m_1\oplus k)\oplus(m_2\oplus k)=m_1\oplus m_2\Rightarrow c_2=c_1\oplus m_1\oplus m_2$$

Hai thông điệp chỉ khác nhau ở vài ký tự. Vị trí nào giống nhau thì $m_1\oplus m_2=0$, byte bản mã **giữ nguyên**. Chỉ cần tính các vị trí khác:

| Ký tự thứ | Trong $m_1$ | Trong $m_2$ | XOR | Byte cũ | Byte mới |
|---|---|---|---|---|---|
| 11 | v = 76 | u = 75 | 03 | c2 | **c1** |
| 12 | n = 6e | s = 73 | 1d | 94 | **89** |

Mỗi ký tự ứng với 2 chữ số hexa. Thay vào bản mã cũ:

- Cũ: `6c73d5240a948c86981bc294`
- Mới: `6c73d5240a948c86981bc189`

> **Bài học:** khóa OTP chỉ được dùng **một lần**. Dùng lại là kẻ tấn công sửa được bản mã mà không cần biết khóa.

## q-is-bank-duc-3.1

**ECB:** mỗi khối  mã độc lập, ở đây mỗi khối là một chữ. Chỉ cần tra bảng từng chữ.

| Bản rõ | A | N | T | O | A | N |
|---|---|---|---|---|---|---|
| Bản mã | P | O | V | Z | P | O |

Kết quả: **POVZPO**.

> **Điểm yếu của ECB:** chữ giống nhau luôn cho kết quả giống nhau, nên quy luật của bản rõ vẫn lộ ra trong bản mã.

## q-is-bank-duc-3.2

**CBC:** cộng khối rõ với khối mã **ngay trước**, rồi mới mã hóa. Khối đầu tiên cộng với IV.

$$c_i=E_K(m_i+c_{i-1}\bmod26),\qquad c_0=IV$$

| Khối | $m_i$ | $c_{i-1}$ | Tổng mod 26 | $c_i$ tra bảng |
|---|---|---|---|---|
| 1 | T = 19 | C = 2 | 21 = V | **H** |
| 2 | T = 19 | H = 7 | 26 → 0 = A | **P** |

Viết IV lên đầu: **CHP**.

> **Dễ nhầm:** cộng với **bản mã** của khối trước, không phải bản rõ. Và A ứng với 0 chứ không phải 1.

## q-is-bank-duc-4.2

**Hướng làm:** chia liên tiếp tới khi dư bằng 1, đồng thời theo dõi hệ số của 15.

| Phép chia | $q$ | Dư | Hệ số $t$ của 15 |
|---|---|---|---|
| | | 15 | 1 |
| $799=53\cdot15+4$ | 53 | 4 | $0-53\cdot1=-53$ |
| $15=3\cdot4+3$ | 3 | 3 | $1-3\cdot(-53)=160$ |
| $4=1\cdot3+1$ | 1 | 1 | $-53-1\cdot160=-213$ |

Cột $t$ tính theo $t_{mới}=t_{trước\ nữa}-q\cdot t_{trước}$, bắt đầu từ 0 và 1. Ý nghĩa: dư ở mỗi dòng $\equiv t\cdot 15\pmod{799}$.

Dòng cuối có dư 1, hệ số là $-213$. Số âm thì cộng thêm 799: $-213+799=586$.

$$15^{-1}\equiv586\pmod{799}$$

**Kiểm tra:** $15\cdot586=8790=11\cdot799+1$, đúng.

## q-is-bank-duc-6.1

**Nhớ lại:** $\mathrm{DH}_g(g^a,g^b)=g^{ab}$. Cần tìm $a$ và $b$ trước.

Lập bảng lũy thừa của 3 theo modulo 19, mỗi ô bằng ô trước nhân 3 rồi lấy dư:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 3 | 9 | 8 | 5 | 15 | 7 | 2 | 6 | 18 |

| $k$ | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 16 | 10 | 11 | 14 | 4 | 12 | 17 | 13 | 1 |

1. Tra bảng: $7=3^{6}$ và $15=3^{5}$, nên $a=6$, $b=5$.
2. $ab=6\cdot5=30$.
3. Số mũ rút gọn theo $p-1=18$, không phải theo 19: $30\bmod18=12$.
4. $\mathrm{DH}=3^{12}=11$.

**Kiểm tra bằng cách khác:** $15^a=15^{6}\bmod19=11$, khớp.

> **Dễ nhầm:** nhân thẳng $7\cdot15$. Đó là $g^{a+b}$, không phải $g^{ab}$.

## q-is-exam-ck20211-06

1. $n=p\cdot q=11\cdot13=143$.
2. $\varphi(n)=(11-1)(13-1)=120$.
3. Khóa bí mật $d=7^{-1}\bmod120=103$, vì $7\cdot103=721=6\cdot120+1$.
4. Giải mã: $x=y^d\bmod n=2^{103}\bmod143$.

**Tính lũy thừa nhanh.** Tách số mũ: $103=64+32+4+2+1$. Bình phương liên tiếp, mỗi lần lấy dư cho 143:

| Số mũ | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| $2^k$ mod 143 | **2** | **4** | **16** | 113 | 42 | **48** | **16** |

Nhân các ô in đậm, từ trái sang phải:

$$2\cdot4\equiv 8,\quad 8\cdot16\equiv 128,\quad 128\cdot48\equiv 138,\quad 138\cdot16\equiv 63$$

Vậy $x=63$.

**Kiểm tra:** mã hóa lại $63^{7}\bmod143=2$, đúng bằng bản mã.

> **Mẹo khi có hai thừa số nhỏ:** tính riêng theo 11 và 13 với số mũ rút gọn. $x\equiv2^{3}\equiv8\pmod{11}$ và $x\equiv2^{7}\equiv11\pmod{13}$. Số duy nhất từ 0 đến 142 thỏa cả hai là 63.

## q-is-exam-ck20211-07

1. $n=p\cdot q=13\cdot11=143$.
2. $\varphi(n)=(13-1)(11-1)=120$.
3. Khóa bí mật $d=7^{-1}\bmod120=103$, vì $7\cdot103=721=6\cdot120+1$.
4. Giải mã: $x=y^d\bmod n=6^{103}\bmod143$.

**Tính lũy thừa nhanh.** Tách số mũ: $103=64+32+4+2+1$. Bình phương liên tiếp, mỗi lần lấy dư cho 143:

| Số mũ | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| $6^k$ mod 143 | **6** | **36** | **9** | 81 | 126 | **3** | **9** |

Nhân các ô in đậm, từ trái sang phải:

$$6\cdot36\equiv 73,\quad 73\cdot9\equiv 85,\quad 85\cdot3\equiv 112,\quad 112\cdot9\equiv 7$$

Vậy $x=7$.

**Kiểm tra:** mã hóa lại $7^{7}\bmod143=6$, đúng bằng bản mã.

> **Mẹo khi có hai thừa số nhỏ:** tính riêng theo 13 và 11 với số mũ rút gọn. $x\equiv6^{7}\equiv7\pmod{13}$ và $x\equiv6^{3}\equiv7\pmod{11}$. Số duy nhất từ 0 đến 142 thỏa cả hai là 7.

## q-is-exam-ck20211-08

1. $n=p\cdot q=13\cdot11=143$.
2. $\varphi(n)=(13-1)(11-1)=120$.
3. Khóa bí mật $d=7^{-1}\bmod120=103$, vì $7\cdot103=721=6\cdot120+1$.
4. Giải mã: $x=y^d\bmod n=7^{103}\bmod143$.

**Tính lũy thừa nhanh.** Tách số mũ: $103=64+32+4+2+1$. Bình phương liên tiếp, mỗi lần lấy dư cho 143:

| Số mũ | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| $7^k$ mod 143 | **7** | **49** | **113** | 42 | 48 | **16** | **113** |

Nhân các ô in đậm, từ trái sang phải:

$$7\cdot49\equiv 57,\quad 57\cdot113\equiv 6,\quad 6\cdot16\equiv 96,\quad 96\cdot113\equiv 123$$

Vậy $x=123$.

**Kiểm tra:** mã hóa lại $123^{7}\bmod143=7$, đúng bằng bản mã.

> **Mẹo khi có hai thừa số nhỏ:** tính riêng theo 13 và 11 với số mũ rút gọn. $x\equiv7^{7}\equiv6\pmod{13}$ và $x\equiv7^{3}\equiv2\pmod{11}$. Số duy nhất từ 0 đến 142 thỏa cả hai là 123.

## q-is-exam-ck20211-10

1. $n=p\cdot q=13\cdot11=143$.
2. $\varphi(n)=(13-1)(11-1)=120$.
3. Khóa bí mật $d=7^{-1}\bmod120=103$, vì $7\cdot103=721=6\cdot120+1$.
4. Giải mã: $x=y^d\bmod n=3^{103}\bmod143$.

**Tính lũy thừa nhanh.** Tách số mũ: $103=64+32+4+2+1$. Bình phương liên tiếp, mỗi lần lấy dư cho 143:

| Số mũ | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| $3^k$ mod 143 | **3** | **9** | **81** | 126 | 3 | **9** | **81** |

Nhân các ô in đậm, từ trái sang phải:

$$3\cdot9\equiv 27,\quad 27\cdot81\equiv 42,\quad 42\cdot9\equiv 92,\quad 92\cdot81\equiv 16$$

Vậy $x=16$.

**Kiểm tra:** mã hóa lại $16^{7}\bmod143=3$, đúng bằng bản mã.

> **Mẹo khi có hai thừa số nhỏ:** tính riêng theo 13 và 11 với số mũ rút gọn. $x\equiv3^{7}\equiv3\pmod{13}$ và $x\equiv3^{3}\equiv5\pmod{11}$. Số duy nhất từ 0 đến 142 thỏa cả hai là 16.

## q-is-exam-ck20211-11

**Nhớ lại:** $\mathrm{DH}_g(g^a,g^b)=g^{ab}$. Cần tìm $a$ và $b$ trước.

Lập bảng lũy thừa của 3 theo modulo 19, mỗi ô bằng ô trước nhân 3 rồi lấy dư:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 3 | 9 | 8 | 5 | 15 | 7 | 2 | 6 | 18 |

| $k$ | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 16 | 10 | 11 | 14 | 4 | 12 | 17 | 13 | 1 |

1. Tra bảng: $11=3^{12}$ và $14=3^{13}$, nên $a=12$, $b=13$.
2. $ab=12\cdot13=156$.
3. Số mũ rút gọn theo $p-1=18$, không phải theo 19: $156\bmod18=12$.
4. $\mathrm{DH}=3^{12}=11$.

**Kiểm tra bằng cách khác:** $14^a=14^{12}\bmod19=11$, khớp.

> **Dễ nhầm:** nhân thẳng $11\cdot14$. Đó là $g^{a+b}$, không phải $g^{ab}$.

## q-is-exam-ck20211-12

**Nhớ lại:** $\mathrm{DH}_g(g^a,g^b)=g^{ab}$. Cần tìm $a$ và $b$ trước.

Lập bảng lũy thừa của 3 theo modulo 19, mỗi ô bằng ô trước nhân 3 rồi lấy dư:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 3 | 9 | 8 | 5 | 15 | 7 | 2 | 6 | 18 |

| $k$ | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 16 | 10 | 11 | 14 | 4 | 12 | 17 | 13 | 1 |

1. Tra bảng: $8=3^{3}$ và $11=3^{12}$, nên $a=3$, $b=12$.
2. $ab=3\cdot12=36$.
3. Số mũ rút gọn theo $p-1=18$, không phải theo 19: $36\bmod18=0$.
4. $\mathrm{DH}=3^{0}=1$.

**Kiểm tra bằng cách khác:** $11^a=11^{3}\bmod19=1$, khớp.

> **Dễ nhầm:** nhân thẳng $8\cdot11$. Đó là $g^{a+b}$, không phải $g^{ab}$.

## q-is-exam-ck20211-14

**Nhớ lại:** $\mathrm{DH}_g(g^a,g^b)=g^{ab}$. Cần tìm $a$ và $b$ trước.

Lập bảng lũy thừa của 3 theo modulo 19, mỗi ô bằng ô trước nhân 3 rồi lấy dư:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 3 | 9 | 8 | 5 | 15 | 7 | 2 | 6 | 18 |

| $k$ | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 16 | 10 | 11 | 14 | 4 | 12 | 17 | 13 | 1 |

1. Tra bảng: $9=3^{2}$ và $12=3^{15}$, nên $a=2$, $b=15$.
2. $ab=2\cdot15=30$.
3. Số mũ rút gọn theo $p-1=18$, không phải theo 19: $30\bmod18=12$.
4. $\mathrm{DH}=3^{12}=11$.

**Kiểm tra bằng cách khác:** $12^a=12^{2}\bmod19=11$, khớp.

> **Dễ nhầm:** nhân thẳng $9\cdot12$. Đó là $g^{a+b}$, không phải $g^{ab}$.

## q-is-exam-ck20211-15

**Nhớ lại:** $\mathrm{DH}_g(g^a,g^b)=g^{ab}$. Cần tìm $a$ và $b$ trước.

Lập bảng lũy thừa của 3 theo modulo 19, mỗi ô bằng ô trước nhân 3 rồi lấy dư:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 3 | 9 | 8 | 5 | 15 | 7 | 2 | 6 | 18 |

| $k$ | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 16 | 10 | 11 | 14 | 4 | 12 | 17 | 13 | 1 |

1. Tra bảng: $10=3^{11}$ và $13=3^{17}$, nên $a=11$, $b=17$.
2. $ab=11\cdot17=187$.
3. Số mũ rút gọn theo $p-1=18$, không phải theo 19: $187\bmod18=7$.
4. $\mathrm{DH}=3^{7}=2$.

**Kiểm tra bằng cách khác:** $13^a=13^{11}\bmod19=2$, khớp.

> **Dễ nhầm:** nhân thẳng $10\cdot13$. Đó là $g^{a+b}$, không phải $g^{ab}$.

## q-is-exam-ck20211-17

**Ý tưởng:** đổi mọi điểm về dạng bội của $G=(5,1)$, khi đó phép nhân điểm chỉ còn là nhân số.

1. Tra bảng: $P=(13,10)=11G$.
2. $Q=91\cdot P=91\cdot11G=1001G$.
3. Vì $19G=O$ nên hệ số rút gọn theo 19: $1001=52\cdot19+13$, còn $13G$.
4. Tra bảng: $13G=(16,4)$.

Vậy $Q=(16,4)$.

> **Dễ nhầm:** rút gọn theo 17. Số 17 là modulo của **tọa độ**, còn hệ số nhân rút gọn theo **cấp của nhóm** là 19.

## q-is-exam-ck20211-18

**Ý tưởng:** đổi mọi điểm về dạng bội của $G=(5,1)$, khi đó phép nhân điểm chỉ còn là nhân số.

1. Tra bảng: $P=(13,10)=11G$.
2. $Q=70\cdot P=70\cdot11G=770G$.
3. Vì $19G=O$ nên hệ số rút gọn theo 19: $770=40\cdot19+10$, còn $10G$.
4. Tra bảng: $10G=(7,11)$.

Vậy $Q=(7,11)$.

> **Dễ nhầm:** rút gọn theo 17. Số 17 là modulo của **tọa độ**, còn hệ số nhân rút gọn theo **cấp của nhóm** là 19.

## q-is-exam-ck20211-19

**Ý tưởng:** đổi các điểm về bội của $G=(5,1)$ rồi tìm số $a$ của Alice.

1. Tra bảng: $P=(13,10)=11G$, $aP=(0,11)=12G$, $bP=(16,13)=6G$.
2. Tìm $a$ từ $11a\equiv12\pmod{19}$. Nghịch đảo của 11 là 7, vì $11\cdot7=77=4\cdot19+1$.
3. $a\equiv12\cdot7=84\equiv8\pmod{19}$.
4. Khóa chung: $abP=a\cdot(bP)=8\cdot6G=48G$.
5. Rút gọn: $48\bmod19=10$, tra bảng $10G=(7,11)$.

**Kiểm tra $a$:** $8\cdot11=88\equiv12\pmod{19}$, đúng bằng hệ số của $aP$.

> **Dễ nhầm:** lấy $12\cdot6$. Số 12 là hệ số theo $G$, còn $a$ là hệ số theo $P$.

## q-is-exam-ck20211-20

**Ý tưởng:** đổi các điểm về bội của $G=(5,1)$ rồi tìm số $a$ của Alice.

1. Tra bảng: $P=(13,10)=11G$, $aP=(16,4)=13G$, $bP=(16,13)=6G$.
2. Tìm $a$ từ $11a\equiv13\pmod{19}$. Nghịch đảo của 11 là 7, vì $11\cdot7=77=4\cdot19+1$.
3. $a\equiv13\cdot7=91\equiv15\pmod{19}$.
4. Khóa chung: $abP=a\cdot(bP)=15\cdot6G=90G$.
5. Rút gọn: $90\bmod19=14$, tra bảng $14G=(9,1)$.

**Kiểm tra $a$:** $15\cdot11=165\equiv13\pmod{19}$, đúng bằng hệ số của $aP$.

> **Dễ nhầm:** lấy $13\cdot6$. Số 13 là hệ số theo $G$, còn $a$ là hệ số theo $P$.

## q-is-exam-ck20211-21

**Công thức**

$$r=g^{k_E}\bmod p,\qquad s=(m-d\cdot r)\cdot k_E^{-1}\bmod(p-1)$$

### Bước 1: tính r

$r=23^{35}\bmod97$. Tách $35=32+2+1$:

| Số mũ | 1 | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|
| $23^k$ mod 97 | **23** | **44** | 93 | 16 | 62 | **61** |

Nhân các ô in đậm: $23\cdot44\equiv 42$, $42\cdot61\equiv 40$. Vậy $r=40$.

### Bước 2: nghịch đảo của khóa tạm thời

Lấy theo $p-1=96$: $k_E^{-1}=35^{-1}\bmod96=11$, vì $35\cdot11=385=4\cdot96+1$.

### Bước 3: tính s

1. $d\cdot r=67\cdot40=2680$.
2. $m-d\cdot r=18-2680=-2662\equiv26\pmod{96}$.
3. $s=26\cdot11=286\equiv94\pmod{96}$.

Chữ ký là **(40,94)**.

**Kiểm tra:** cần $y^r\cdot r^s\equiv g^m\pmod p$. Vế trái $15^{40}\cdot40^{94}\equiv12$, vế phải $23^{18}\equiv12$, khớp.

> **Dễ nhầm:** $r$ lấy dư theo $p=97$, còn $s$ và nghịch đảo lấy dư theo $p-1=96$.

## q-is-exam-ck20211-22

**Công thức**

$$r=g^{k_E}\bmod p,\qquad s=(m-d\cdot r)\cdot k_E^{-1}\bmod(p-1)$$

### Bước 1: tính r

$r=23^{35}\bmod97$. Tách $35=32+2+1$:

| Số mũ | 1 | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|
| $23^k$ mod 97 | **23** | **44** | 93 | 16 | 62 | **61** |

Nhân các ô in đậm: $23\cdot44\equiv 42$, $42\cdot61\equiv 40$. Vậy $r=40$.

### Bước 2: nghịch đảo của khóa tạm thời

Lấy theo $p-1=96$: $k_E^{-1}=35^{-1}\bmod96=11$, vì $35\cdot11=385=4\cdot96+1$.

### Bước 3: tính s

1. $d\cdot r=67\cdot40=2680$.
2. $m-d\cdot r=27-2680=-2653\equiv35\pmod{96}$.
3. $s=35\cdot11=385\equiv1\pmod{96}$.

Chữ ký là **(40,1)**.

**Kiểm tra:** cần $y^r\cdot r^s\equiv g^m\pmod p$. Vế trái $15^{40}\cdot40^{1}\equiv51$, vế phải $23^{27}\equiv51$, khớp.

> **Dễ nhầm:** $r$ lấy dư theo $p=97$, còn $s$ và nghịch đảo lấy dư theo $p-1=96$.

## q-is-exam-ck20211-25

**Công thức**

$$r=g^{k_E}\bmod p,\qquad s=(m-d\cdot r)\cdot k_E^{-1}\bmod(p-1)$$

### Bước 1: tính r

$r=23^{35}\bmod97$. Tách $35=32+2+1$:

| Số mũ | 1 | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|
| $23^k$ mod 97 | **23** | **44** | 93 | 16 | 62 | **61** |

Nhân các ô in đậm: $23\cdot44\equiv 42$, $42\cdot61\equiv 40$. Vậy $r=40$.

### Bước 2: nghịch đảo của khóa tạm thời

Lấy theo $p-1=96$: $k_E^{-1}=35^{-1}\bmod96=11$, vì $35\cdot11=385=4\cdot96+1$.

### Bước 3: tính s

1. $d\cdot r=67\cdot40=2680$.
2. $m-d\cdot r=20-2680=-2660\equiv28\pmod{96}$.
3. $s=28\cdot11=308\equiv20\pmod{96}$.

Chữ ký là **(40,20)**.

**Kiểm tra:** cần $y^r\cdot r^s\equiv g^m\pmod p$. Vế trái $15^{40}\cdot40^{20}\equiv43$, vế phải $23^{20}\equiv43$, khớp.

> **Dễ nhầm:** $r$ lấy dư theo $p=97$, còn $s$ và nghịch đảo lấy dư theo $p-1=96$.

## q-is-exam-ck20211-26

**Ý tưởng:** dùng chung khóa thì khóa tự triệt tiêu.

$$c_1\oplus c_2=(m_1\oplus k)\oplus(m_2\oplus k)=m_1\oplus m_2\Rightarrow c_2=c_1\oplus m_1\oplus m_2$$

Hai thông điệp chỉ khác nhau ở vài ký tự. Vị trí nào giống nhau thì $m_1\oplus m_2=0$, byte bản mã **giữ nguyên**. Chỉ cần tính các vị trí khác:

| Ký tự thứ | Trong $m_1$ | Trong $m_2$ | XOR | Byte cũ | Byte mới |
|---|---|---|---|---|---|
| 9 | 1 = 31 | 2 = 32 | 03 | 98 | **9b** |
| 10 | 0 = 30 | 2 = 32 | 02 | 1b | **19** |
| 11 | 0 = 30 | 1 = 31 | 01 | c2 | **c3** |

Mỗi ký tự ứng với 2 chữ số hexa. Thay vào bản mã cũ:

- Cũ: `6c73d5240a948c86981bc294`
- Mới: `6c73d5240a948c869b19c394`

> **Bài học:** khóa OTP chỉ được dùng **một lần**. Dùng lại là kẻ tấn công sửa được bản mã mà không cần biết khóa.

## q-is-exam-ck20211-28

**Ý tưởng:** dùng chung khóa thì khóa tự triệt tiêu.

$$c_1\oplus c_2=(m_1\oplus k)\oplus(m_2\oplus k)=m_1\oplus m_2\Rightarrow c_2=c_1\oplus m_1\oplus m_2$$

Hai thông điệp chỉ khác nhau ở vài ký tự. Vị trí nào giống nhau thì $m_1\oplus m_2=0$, byte bản mã **giữ nguyên**. Chỉ cần tính các vị trí khác:

| Ký tự thứ | Trong $m_1$ | Trong $m_2$ | XOR | Byte cũ | Byte mới |
|---|---|---|---|---|---|
| 9 | 1 = 31 | 3 = 33 | 02 | 98 | **9a** |
| 10 | 0 = 30 | 2 = 32 | 02 | 1b | **19** |
| 11 | 0 = 30 | 3 = 33 | 03 | c2 | **c1** |

Mỗi ký tự ứng với 2 chữ số hexa. Thay vào bản mã cũ:

- Cũ: `6c73d5240a948c86981bc294`
- Mới: `6c73d5240a948c869a19c194`

> **Bài học:** khóa OTP chỉ được dùng **một lần**. Dùng lại là kẻ tấn công sửa được bản mã mà không cần biết khóa.

## q-is-exam-ck20211-29

**Ý tưởng:** dùng chung khóa thì khóa tự triệt tiêu.

$$c_1\oplus c_2=(m_1\oplus k)\oplus(m_2\oplus k)=m_1\oplus m_2\Rightarrow c_2=c_1\oplus m_1\oplus m_2$$

Hai thông điệp chỉ khác nhau ở vài ký tự. Vị trí nào giống nhau thì $m_1\oplus m_2=0$, byte bản mã **giữ nguyên**. Chỉ cần tính các vị trí khác:

| Ký tự thứ | Trong $m_1$ | Trong $m_2$ | XOR | Byte cũ | Byte mới |
|---|---|---|---|---|---|
| 9 | 1 = 31 | 2 = 32 | 03 | 98 | **9b** |
| 10 | 0 = 30 | 1 = 31 | 01 | 1b | **1a** |
| 11 | 0 = 30 | 1 = 31 | 01 | c2 | **c3** |

Mỗi ký tự ứng với 2 chữ số hexa. Thay vào bản mã cũ:

- Cũ: `6c73d5240a948c86981bc294`
- Mới: `6c73d5240a948c869b1ac394`

> **Bài học:** khóa OTP chỉ được dùng **một lần**. Dùng lại là kẻ tấn công sửa được bản mã mà không cần biết khóa.

## q-is-exam-ck20211-30

**Ý tưởng:** dùng chung khóa thì khóa tự triệt tiêu.

$$c_1\oplus c_2=(m_1\oplus k)\oplus(m_2\oplus k)=m_1\oplus m_2\Rightarrow c_2=c_1\oplus m_1\oplus m_2$$

Hai thông điệp chỉ khác nhau ở vài ký tự. Vị trí nào giống nhau thì $m_1\oplus m_2=0$, byte bản mã **giữ nguyên**. Chỉ cần tính các vị trí khác:

| Ký tự thứ | Trong $m_1$ | Trong $m_2$ | XOR | Byte cũ | Byte mới |
|---|---|---|---|---|---|
| 9 | 1 = 31 | 3 = 33 | 02 | 98 | **9a** |
| 10 | 0 = 30 | 3 = 33 | 03 | 1b | **18** |
| 11 | 0 = 30 | 3 = 33 | 03 | c2 | **c1** |

Mỗi ký tự ứng với 2 chữ số hexa. Thay vào bản mã cũ:

- Cũ: `6c73d5240a948c86981bc294`
- Mới: `6c73d5240a948c869a18c194`

> **Bài học:** khóa OTP chỉ được dùng **một lần**. Dùng lại là kẻ tấn công sửa được bản mã mà không cần biết khóa.

## q-is-exam-ck20211-31

**CBC:** cộng khối rõ với khối mã **ngay trước**, rồi mới mã hóa. Khối đầu tiên cộng với IV.

$$c_i=E_K(m_i+c_{i-1}\bmod26),\qquad c_0=IV$$

| Khối | $m_i$ | $c_{i-1}$ | Tổng mod 26 | $c_i$ tra bảng |
|---|---|---|---|---|
| 1 | X = 23 | S = 18 | 41 → 15 = P | **A** |
| 2 | E = 4 | A = 0 | 4 = E | **Y** |

Viết IV lên đầu: **SAY**.

> **Dễ nhầm:** cộng với **bản mã** của khối trước, không phải bản rõ. Và A ứng với 0 chứ không phải 1.

## q-is-exam-ck20211-32

**ECB:** mỗi khối giải mã độc lập, ở đây mỗi khối là một chữ. Tra **ngược** bảng: tìm chữ ở hàng $E_K(m)$, đọc chữ ngay phía trên.

| Bản mã | V | Z | E |
|---|---|---|---|
| Bản rõ | T | O | I |

Kết quả: **TOI**.

> **Điểm yếu của ECB:** chữ giống nhau luôn cho kết quả giống nhau, nên quy luật của bản rõ vẫn lộ ra trong bản mã.

## q-is-exam-ck20211-33

**Giải mã CBC:** tra ngược bảng trước, rồi **trừ** khối mã ngay trước.

$$m_i=D_K(c_i)-c_{i-1}\bmod26$$

Chữ đầu tiên là IV, không giải mã ra chữ nào.

| Khối | $c_i$ | $D_K(c_i)$ | $c_{i-1}$ | Hiệu mod 26 |
|---|---|---|---|---|
| 1 | A | P = 15 | S = 18 | -3 → 23 = **X** |
| 2 | I | X = 23 | A = 0 | 23 = **X** |

Kết quả: **XX**.

> **Dễ nhầm:** làm ngược thứ tự. Mã hóa là *cộng rồi tra*, giải mã phải là *tra rồi trừ*.

## q-is-exam-ck20211-34

**ECB:** mỗi khối  mã độc lập, ở đây mỗi khối là một chữ. Chỉ cần tra bảng từng chữ.

| Bản rõ | D | V | K | D | Q | V | X | Q | N | X |
|---|---|---|---|---|---|---|---|---|---|---|
| Bản mã | C | H | U | C | T | H | I | T | O | I |

Kết quả: **CHUCTHITOI**.

> **Điểm yếu của ECB:** chữ giống nhau luôn cho kết quả giống nhau, nên quy luật của bản rõ vẫn lộ ra trong bản mã.

## q-is-exam-ck20211-36

**Hướng làm:** rút gọn số mũ bằng định lý Euler trước khi tính.

1. $\varphi(11413)=(101-1)(113-1)=100\cdot112=11200$.
2. 770 không chia hết cho 101 và 113, nên $770^{11200}\equiv1\pmod{11413}$.
3. Chia số mũ: $190401=17\cdot11200+1$.
4. Vậy $770^{190401}\equiv770^{1}\pmod{11413}$.

Kết quả là **770**.

> **Vì sao không bình phương liên tiếp luôn?** Vẫn được, nhưng phải làm hơn 17 lần bình phương với số 5 chữ số. Đề cho sẵn phân tích 101 × 113 chính là gợi ý dùng Euler.

## q-is-exam-ck20211-37

**Hướng làm:** rút gọn số mũ bằng định lý Euler trước khi tính.

1. $\varphi(11413)=(101-1)(113-1)=100\cdot112=11200$.
2. 779 không chia hết cho 101 và 113, nên $779^{11200}\equiv1\pmod{11413}$.
3. Chia số mũ: $168001=15\cdot11200+1$.
4. Vậy $779^{168001}\equiv779^{1}\pmod{11413}$.

Kết quả là **779**.

> **Vì sao không bình phương liên tiếp luôn?** Vẫn được, nhưng phải làm hơn 17 lần bình phương với số 5 chữ số. Đề cho sẵn phân tích 101 × 113 chính là gợi ý dùng Euler.

## q-is-exam-ck20211-38

**Hướng làm:** rút gọn số mũ bằng định lý Euler trước khi tính.

1. $\varphi(11413)=(101-1)(113-1)=100\cdot112=11200$.
2. 779 không chia hết cho 101 và 113, nên $779^{11200}\equiv1\pmod{11413}$.
3. Chia số mũ: $179201=16\cdot11200+1$.
4. Vậy $779^{179201}\equiv779^{1}\pmod{11413}$.

Kết quả là **779**.

> **Vì sao không bình phương liên tiếp luôn?** Vẫn được, nhưng phải làm hơn 17 lần bình phương với số 5 chữ số. Đề cho sẵn phân tích 101 × 113 chính là gợi ý dùng Euler.

## q-is-exam-ck20211-40

**Nhớ lại:** logarit rời rạc cơ số 2 của 7 là số $x$ thỏa $2^x\equiv7\pmod{13}$.

Với số nhỏ, cứ nhân dần với 2 và lấy dư cho 13 tới khi gặp 7:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $2^k$ | 2 | 4 | 8 | 3 | 6 | 12 | 11 | 9 | 5 |

| $k$ | 10 | 11 |
|---|---|---|
| $2^k$ | 10 | 7 |

Gặp 7 tại $k=11$, vậy $\log_27=$ **11**.

**Vì sao đây là bài toán khó:** không có cách nhanh hơn hẳn việc dò. Với $p$ dài 2048 bit thì không dò nổi, nhờ vậy Diffie-Hellman và ElGamal mới an toàn.

## q-is-exam-ck20211-41

**Hướng làm:** chia liên tiếp tới khi dư bằng 1, đồng thời theo dõi hệ số của 22.

| Phép chia | $q$ | Dư | Hệ số $t$ của 22 |
|---|---|---|---|
| | | 22 | 1 |
| $113=5\cdot22+3$ | 5 | 3 | $0-5\cdot1=-5$ |
| $22=7\cdot3+1$ | 7 | 1 | $1-7\cdot(-5)=36$ |

Cột $t$ tính theo $t_{mới}=t_{trước\ nữa}-q\cdot t_{trước}$, bắt đầu từ 0 và 1. Ý nghĩa: dư ở mỗi dòng $\equiv t\cdot 22\pmod{113}$.

Dòng cuối có dư 1, hệ số là $36$. Đó chính là nghịch đảo.

$$22^{-1}\equiv36\pmod{113}$$

**Kiểm tra:** $22\cdot36=792=7\cdot113+1$, đúng.

## q-is-exam-ck20222-12

**Công thức**

$$r=g^{k_E}\bmod p,\qquad s=(m-d\cdot r)\cdot k_E^{-1}\bmod(p-1)$$

### Bước 1: tính r

$r=2^{5}\bmod29$. Tách $5=4+1$:

| Số mũ | 1 | 2 | 4 |
|---|---|---|---|
| $2^k$ mod 29 | **2** | 4 | **16** |

Nhân các ô in đậm: $2\cdot16\equiv 3$. Vậy $r=3$.

### Bước 2: nghịch đảo của khóa tạm thời

Lấy theo $p-1=28$: $k_E^{-1}=5^{-1}\bmod28=17$, vì $5\cdot17=85=3\cdot28+1$.

### Bước 3: tính s

1. $d\cdot r=12\cdot3=36$.
2. $m-d\cdot r=20-36=-16\equiv12\pmod{28}$.
3. $s=12\cdot17=204\equiv8\pmod{28}$.

Chữ ký là **(3,8)**.

**Kiểm tra:** cần $y^r\cdot r^s\equiv g^m\pmod p$. Vế trái $7^{3}\cdot3^{8}\equiv23$, vế phải $2^{20}\equiv23$, khớp.

> **Dễ nhầm:** $r$ lấy dư theo $p=29$, còn $s$ và nghịch đảo lấy dư theo $p-1=28$.

## q-is-exam-ck20222-15

**Nhớ lại:** $\mathrm{DH}_g(g^a,g^b)=g^{ab}$. Cần tìm $a$ và $b$ trước.

Lập bảng lũy thừa của 3 theo modulo 19, mỗi ô bằng ô trước nhân 3 rồi lấy dư:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 3 | 9 | 8 | 5 | 15 | 7 | 2 | 6 | 18 |

| $k$ | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 16 | 10 | 11 | 14 | 4 | 12 | 17 | 13 | 1 |

1. Tra bảng: $15=3^{5}$ và $18=3^{9}$, nên $a=5$, $b=9$.
2. $ab=5\cdot9=45$.
3. Số mũ rút gọn theo $p-1=18$, không phải theo 19: $45\bmod18=9$.
4. $\mathrm{DH}=3^{9}=18$.

**Kiểm tra bằng cách khác:** $18^a=18^{5}\bmod19=18$, khớp.

> **Dễ nhầm:** nhân thẳng $15\cdot18$. Đó là $g^{a+b}$, không phải $g^{ab}$.

## q-is-exam-ck20222-17

**Hướng làm:** chia liên tiếp tới khi dư bằng 1, đồng thời theo dõi hệ số của 30.

| Phép chia | $q$ | Dư | Hệ số $t$ của 30 |
|---|---|---|---|
| | | 30 | 1 |
| $113=3\cdot30+23$ | 3 | 23 | $0-3\cdot1=-3$ |
| $30=1\cdot23+7$ | 1 | 7 | $1-1\cdot(-3)=4$ |
| $23=3\cdot7+2$ | 3 | 2 | $-3-3\cdot4=-15$ |
| $7=3\cdot2+1$ | 3 | 1 | $4-3\cdot(-15)=49$ |

Cột $t$ tính theo $t_{mới}=t_{trước\ nữa}-q\cdot t_{trước}$, bắt đầu từ 0 và 1. Ý nghĩa: dư ở mỗi dòng $\equiv t\cdot 30\pmod{113}$.

Dòng cuối có dư 1, hệ số là $49$. Đó chính là nghịch đảo.

$$30^{-1}\equiv49\pmod{113}$$

**Kiểm tra:** $30\cdot49=1470=13\cdot113+1$, đúng.

## q-is-exam-ck20222-18

1. $n=p\cdot q=13\cdot19=247$.
2. $\varphi(n)=(13-1)(19-1)=216$.
3. Khóa bí mật $d=17^{-1}\bmod216=89$, vì $17\cdot89=1513=7\cdot216+1$.
4. Giải mã: $x=y^d\bmod n=12^{89}\bmod247$.

**Tính lũy thừa nhanh.** Tách số mũ: $89=64+16+8+1$. Bình phương liên tiếp, mỗi lần lấy dư cho 247:

| Số mũ | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| $12^k$ mod 247 | **12** | 144 | 235 | **144** | **235** | 144 | **235** |

Nhân các ô in đậm, từ trái sang phải:

$$12\cdot144\equiv 246,\quad 246\cdot235\equiv 12,\quad 12\cdot235\equiv 103$$

Vậy $x=103$.

**Kiểm tra:** mã hóa lại $103^{17}\bmod247=12$, đúng bằng bản mã.

> **Mẹo khi có hai thừa số nhỏ:** tính riêng theo 13 và 19 với số mũ rút gọn. $x\equiv12^{5}\equiv12\pmod{13}$ và $x\equiv12^{17}\equiv8\pmod{19}$. Số duy nhất từ 0 đến 246 thỏa cả hai là 103.

## q-is-exam-ck20222-20

**Nhớ lại:** logarit rời rạc cơ số 3 của 4 là số $x$ thỏa $3^x\equiv4\pmod{17}$.

Với số nhỏ, cứ nhân dần với 3 và lấy dư cho 17 tới khi gặp 4:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 3 | 9 | 10 | 13 | 5 | 15 | 11 | 16 | 14 |

| $k$ | 10 | 11 | 12 |
|---|---|---|---|
| $3^k$ | 8 | 7 | 4 |

Gặp 4 tại $k=12$, vậy $\log_34=$ **12**.

**Vì sao đây là bài toán khó:** không có cách nhanh hơn hẳn việc dò. Với $p$ dài 2048 bit thì không dò nổi, nhờ vậy Diffie-Hellman và ElGamal mới an toàn.

## q-is-exam-ck20222-21

**Hướng làm:** rút gọn số mũ bằng định lý Euler trước khi tính.

1. $\varphi(11413)=(101-1)(113-1)=100\cdot112=11200$.
2. 779 không chia hết cho 101 và 113, nên $779^{11200}\equiv1\pmod{11413}$.
3. Chia số mũ: $201602=18\cdot11200+2$.
4. Vậy $779^{201602}\equiv779^{2}\pmod{11413}$.
5. $779^2=606841=53\cdot11413+1952$.

Kết quả là **1952**.

> **Vì sao không bình phương liên tiếp luôn?** Vẫn được, nhưng phải làm hơn 17 lần bình phương với số 5 chữ số. Đề cho sẵn phân tích 101 × 113 chính là gợi ý dùng Euler.

## q-is-exam-ck20222-24

**CBC:** cộng khối rõ với khối mã **ngay trước**, rồi mới mã hóa. Khối đầu tiên cộng với IV.

$$c_i=E_K(m_i+c_{i-1}\bmod26),\qquad c_0=IV$$

| Khối | $m_i$ | $c_{i-1}$ | Tổng mod 26 | $c_i$ tra bảng |
|---|---|---|---|---|
| 1 | T = 19 | H = 7 | 26 → 0 = A | **P** |
| 2 | E = 4 | P = 15 | 19 = T | **V** |
| 3 | T = 19 | V = 21 | 40 → 14 = O | **Z** |
| 4 | A = 0 | Z = 25 | 25 = Z | **Q** |

Viết IV lên đầu: **HPVZQ**.

> **Dễ nhầm:** cộng với **bản mã** của khối trước, không phải bản rõ. Và A ứng với 0 chứ không phải 1.

## q-is-exam-gk20192-01

**Hướng làm:** chia liên tiếp tới khi dư bằng 1, đồng thời theo dõi hệ số của 18.

| Phép chia | $q$ | Dư | Hệ số $t$ của 18 |
|---|---|---|---|
| | | 18 | 1 |
| $799=44\cdot18+7$ | 44 | 7 | $0-44\cdot1=-44$ |
| $18=2\cdot7+4$ | 2 | 4 | $1-2\cdot(-44)=89$ |
| $7=1\cdot4+3$ | 1 | 3 | $-44-1\cdot89=-133$ |
| $4=1\cdot3+1$ | 1 | 1 | $89-1\cdot(-133)=222$ |

Cột $t$ tính theo $t_{mới}=t_{trước\ nữa}-q\cdot t_{trước}$, bắt đầu từ 0 và 1. Ý nghĩa: dư ở mỗi dòng $\equiv t\cdot 18\pmod{799}$.

Dòng cuối có dư 1, hệ số là $222$. Đó chính là nghịch đảo.

$$18^{-1}\equiv222\pmod{799}$$

**Kiểm tra:** $18\cdot222=3996=5\cdot799+1$, đúng.

## q-is-exam-gk20222-01

**Hướng làm:** chia liên tiếp tới khi dư bằng 1, đồng thời theo dõi hệ số của 19.

| Phép chia | $q$ | Dư | Hệ số $t$ của 19 |
|---|---|---|---|
| | | 19 | 1 |
| $799=42\cdot19+1$ | 42 | 1 | $0-42\cdot1=-42$ |

Cột $t$ tính theo $t_{mới}=t_{trước\ nữa}-q\cdot t_{trước}$, bắt đầu từ 0 và 1. Ý nghĩa: dư ở mỗi dòng $\equiv t\cdot 19\pmod{799}$.

Dòng cuối có dư 1, hệ số là $-42$. Số âm thì cộng thêm 799: $-42+799=757$.

$$19^{-1}\equiv757\pmod{799}$$

**Kiểm tra:** $19\cdot757=14383=18\cdot799+1$, đúng.

## q-is-exam-gk20222-02

**Hướng làm:** rút gọn số mũ bằng định lý Euler trước khi tính.

1. $\varphi(11413)=(101-1)(113-1)=100\cdot112=11200$.
2. 977 không chia hết cho 101 và 113, nên $977^{11200}\equiv1\pmod{11413}$.
3. Chia số mũ: $280001=25\cdot11200+1$.
4. Vậy $977^{280001}\equiv977^{1}\pmod{11413}$.

Kết quả là **977**.

> **Vì sao không bình phương liên tiếp luôn?** Vẫn được, nhưng phải làm hơn 17 lần bình phương với số 5 chữ số. Đề cho sẵn phân tích 101 × 113 chính là gợi ý dùng Euler.

## q-is-exam-gk20222-06

**Nhớ lại:** logarit rời rạc cơ số 2 của 5 là số $x$ thỏa $2^x\equiv5\pmod{13}$.

Với số nhỏ, cứ nhân dần với 2 và lấy dư cho 13 tới khi gặp 5:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $2^k$ | 2 | 4 | 8 | 3 | 6 | 12 | 11 | 9 | 5 |

Gặp 5 tại $k=9$, vậy $\log_25=$ **9**.

**Vì sao đây là bài toán khó:** không có cách nhanh hơn hẳn việc dò. Với $p$ dài 2048 bit thì không dò nổi, nhờ vậy Diffie-Hellman và ElGamal mới an toàn.

## q-is-exam-gk20222-09

**Ý tưởng:** đổi mọi điểm về dạng bội của $G=(5,1)$, khi đó phép nhân điểm chỉ còn là nhân số.

1. Tra bảng: $P=(13,10)=11G$.
2. $Q=78\cdot P=78\cdot11G=858G$.
3. Vì $19G=O$ nên hệ số rút gọn theo 19: $858=45\cdot19+3$, còn $3G$.
4. Tra bảng: $3G=(10,6)$.

Vậy $Q=(10,6)$.

> **Dễ nhầm:** rút gọn theo 17. Số 17 là modulo của **tọa độ**, còn hệ số nhân rút gọn theo **cấp của nhóm** là 19.

## q-is-exam-gk20222-12

**Ý tưởng:** dùng chung khóa thì khóa tự triệt tiêu.

$$c_1\oplus c_2=(m_1\oplus k)\oplus(m_2\oplus k)=m_1\oplus m_2\Rightarrow c_2=c_1\oplus m_1\oplus m_2$$

Hai thông điệp chỉ khác nhau ở vài ký tự. Vị trí nào giống nhau thì $m_1\oplus m_2=0$, byte bản mã **giữ nguyên**. Chỉ cần tính các vị trí khác:

| Ký tự thứ | Trong $m_1$ | Trong $m_2$ | XOR | Byte cũ | Byte mới |
|---|---|---|---|---|---|
| 9 | 1 = 31 | 3 = 33 | 02 | 98 | **9a** |
| 10 | 0 = 30 | 2 = 32 | 02 | 1b | **19** |
| 11 | 0 = 30 | 1 = 31 | 01 | c2 | **c3** |

Mỗi ký tự ứng với 2 chữ số hexa. Thay vào bản mã cũ:

- Cũ: `6c73d5240a948c86981bc294`
- Mới: `6c73d5240a948c869a19c394`

> **Bài học:** khóa OTP chỉ được dùng **một lần**. Dùng lại là kẻ tấn công sửa được bản mã mà không cần biết khóa.

## q-is-exam-gk20222-14

1. $n=p\cdot q=31\cdot37=1147$.
2. $\varphi(n)=(31-1)(37-1)=1080$.
3. Khóa bí mật $d=17^{-1}\bmod1080=953$, vì $17\cdot953=16201=15\cdot1080+1$.
4. Giải mã: $x=y^d\bmod n=2^{953}\bmod1147$.

**Tính lũy thừa nhanh.** Tách số mũ: $953=512+256+128+32+16+8+1$. Bình phương liên tiếp, mỗi lần lấy dư cho 1147:

| Số mũ | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 |
|---|---|---|---|---|---|---|---|---|---|---|
| $2^k$ mod 1147 | **2** | 4 | 16 | **256** | **157** | **562** | 419 | **70** | **312** | **996** |

Nhân các ô in đậm, từ trái sang phải:

$$2\cdot256\equiv 512,\quad 512\cdot157\equiv 94,\quad 94\cdot562\equiv 66,\quad 66\cdot70\equiv 32,\quad 32\cdot312\equiv 808,\quad 808\cdot996\equiv 721$$

Vậy $x=721$.

**Kiểm tra:** mã hóa lại $721^{17}\bmod1147=2$, đúng bằng bản mã.

> **Mẹo khi có hai thừa số nhỏ:** tính riêng theo 31 và 37 với số mũ rút gọn. $x\equiv2^{23}\equiv8\pmod{31}$ và $x\equiv2^{17}\equiv18\pmod{37}$. Số duy nhất từ 0 đến 1146 thỏa cả hai là 721.

## q-is-exam-gk20222-19

**Công thức**

$$r=g^{k_E}\bmod p,\qquad s=(m-d\cdot r)\cdot k_E^{-1}\bmod(p-1)$$

### Bước 1: tính r

$r=23^{31}\bmod97$. Tách $31=16+8+4+2+1$:

| Số mũ | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|
| $23^k$ mod 97 | **23** | **44** | **93** | **16** | **62** |

Nhân các ô in đậm: $23\cdot44\equiv 42$, $42\cdot93\equiv 26$, $26\cdot16\equiv 28$, $28\cdot62\equiv 87$. Vậy $r=87$.

### Bước 2: nghịch đảo của khóa tạm thời

Lấy theo $p-1=96$: $k_E^{-1}=31^{-1}\bmod96=31$, vì $31\cdot31=961=10\cdot96+1$.

### Bước 3: tính s

1. $d\cdot r=67\cdot87=5829$.
2. $m-d\cdot r=17-5829=-5812\equiv44\pmod{96}$.
3. $s=44\cdot31=1364\equiv20\pmod{96}$.

Chữ ký là **(87,20)**.

**Kiểm tra:** cần $y^r\cdot r^s\equiv g^m\pmod p$. Vế trái $15^{87}\cdot87^{20}\equiv68$, vế phải $23^{17}\equiv68$, khớp.

> **Dễ nhầm:** $r$ lấy dư theo $p=97$, còn $s$ và nghịch đảo lấy dư theo $p-1=96$.

## q-is-exam-thu20211-01

**Hướng làm:** rút gọn số mũ bằng định lý Euler trước khi tính.

1. $\varphi(11413)=(101-1)(113-1)=100\cdot112=11200$.
2. 779 không chia hết cho 101 và 113, nên $779^{11200}\equiv1\pmod{11413}$.
3. Chia số mũ: $279998=25\cdot11200-2$.
4. Vậy $779^{279998}\equiv779^{-2}\pmod{11413}$.
5. Số mũ âm nghĩa là lấy nghịch đảo. Dùng Euclid mở rộng tìm $779^{-1}\bmod11413$:

| Phép chia | $q$ | Dư | Hệ số $t$ của 779 |
|---|---|---|---|
| | | 779 | 1 |
| $11413=14\cdot779+507$ | 14 | 507 | $0-14\cdot1=-14$ |
| $779=1\cdot507+272$ | 1 | 272 | $1-1\cdot(-14)=15$ |
| $507=1\cdot272+235$ | 1 | 235 | $-14-1\cdot15=-29$ |
| $272=1\cdot235+37$ | 1 | 37 | $15-1\cdot(-29)=44$ |
| $235=6\cdot37+13$ | 6 | 13 | $-29-6\cdot44=-293$ |
| $37=2\cdot13+11$ | 2 | 11 | $44-2\cdot(-293)=630$ |
| $13=1\cdot11+2$ | 1 | 2 | $-293-1\cdot630=-923$ |
| $11=5\cdot2+1$ | 5 | 1 | $630-5\cdot(-923)=5245$ |

Hệ số cuối là $5245$, nên $779^{-1}\equiv5245$. Kiểm tra: $779\cdot5245=4085855=358\cdot11413+1$.

$5245^2\equiv5245\cdot5245\equiv4695\pmod{11413}$.

Kết quả là **4695**.

> **Vì sao không bình phương liên tiếp luôn?** Vẫn được, nhưng phải làm hơn 17 lần bình phương với số 5 chữ số. Đề cho sẵn phân tích 101 × 113 chính là gợi ý dùng Euler.

## q-is-exam-thu20211-04

**Ý tưởng:** đổi mọi điểm về dạng bội của $G=(5,1)$, khi đó phép nhân điểm chỉ còn là nhân số.

1. Tra bảng: $P=(13,10)=11G$.
2. $Q=312\cdot P=312\cdot11G=3432G$.
3. Vì $19G=O$ nên hệ số rút gọn theo 19: $3432=180\cdot19+12$, còn $12G$.
4. Tra bảng: $12G=(0,11)$.

Vậy $Q=(0,11)$.

> **Dễ nhầm:** rút gọn theo 17. Số 17 là modulo của **tọa độ**, còn hệ số nhân rút gọn theo **cấp của nhóm** là 19.

## q-is-exam-thu20211-05

**Nhớ lại:** $\mathrm{DH}_g(g^a,g^b)=g^{ab}$. Cần tìm $a$ và $b$ trước.

Lập bảng lũy thừa của 3 theo modulo 19, mỗi ô bằng ô trước nhân 3 rồi lấy dư:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 3 | 9 | 8 | 5 | 15 | 7 | 2 | 6 | 18 |

| $k$ | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 16 | 10 | 11 | 14 | 4 | 12 | 17 | 13 | 1 |

1. Tra bảng: $11=3^{12}$ và $8=3^{3}$, nên $a=12$, $b=3$.
2. $ab=12\cdot3=36$.
3. Số mũ rút gọn theo $p-1=18$, không phải theo 19: $36\bmod18=0$.
4. $\mathrm{DH}=3^{0}=1$.

**Kiểm tra bằng cách khác:** $8^a=8^{12}\bmod19=1$, khớp.

> **Dễ nhầm:** nhân thẳng $11\cdot8$. Đó là $g^{a+b}$, không phải $g^{ab}$.

## q-is-exam-thu20211-06

**CBC:** cộng khối rõ với khối mã **ngay trước**, rồi mới mã hóa. Khối đầu tiên cộng với IV.

$$c_i=E_K(m_i+c_{i-1}\bmod26),\qquad c_0=IV$$

| Khối | $m_i$ | $c_{i-1}$ | Tổng mod 26 | $c_i$ tra bảng |
|---|---|---|---|---|
| 1 | X = 23 | S = 18 | 41 → 15 = P | **A** |
| 2 | X = 23 | A = 0 | 23 = X | **I** |

Viết IV lên đầu: **SAI**.

> **Dễ nhầm:** cộng với **bản mã** của khối trước, không phải bản rõ. Và A ứng với 0 chứ không phải 1.

## q-is-exam-thu20211-08

**ECB:** mỗi khối  mã độc lập, ở đây mỗi khối là một chữ. Chỉ cần tra bảng từng chữ.

| Bản rõ | D | V | K | D | Q | V | X | Q | N | Q |
|---|---|---|---|---|---|---|---|---|---|---|
| Bản mã | C | H | U | C | T | H | I | T | O | T |

Kết quả: **CHUCTHITOT**.

> **Điểm yếu của ECB:** chữ giống nhau luôn cho kết quả giống nhau, nên quy luật của bản rõ vẫn lộ ra trong bản mã.

## q-is-exam-thu20211-13

**Công thức**

$$r=g^{k_E}\bmod p,\qquad s=(m-d\cdot r)\cdot k_E^{-1}\bmod(p-1)$$

### Bước 1: tính r

$r=23^{35}\bmod97$. Tách $35=32+2+1$:

| Số mũ | 1 | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|
| $23^k$ mod 97 | **23** | **44** | 93 | 16 | 62 | **61** |

Nhân các ô in đậm: $23\cdot44\equiv 42$, $42\cdot61\equiv 40$. Vậy $r=40$.

### Bước 2: nghịch đảo của khóa tạm thời

Lấy theo $p-1=96$: $k_E^{-1}=35^{-1}\bmod96=11$, vì $35\cdot11=385=4\cdot96+1$.

### Bước 3: tính s

1. $d\cdot r=67\cdot40=2680$.
2. $m-d\cdot r=21-2680=-2659\equiv29\pmod{96}$.
3. $s=29\cdot11=319\equiv31\pmod{96}$.

Chữ ký là **(40,31)**.

**Kiểm tra:** cần $y^r\cdot r^s\equiv g^m\pmod p$. Vế trái $15^{40}\cdot40^{31}\equiv19$, vế phải $23^{21}\equiv19$, khớp.

> **Dễ nhầm:** $r$ lấy dư theo $p=97$, còn $s$ và nghịch đảo lấy dư theo $p-1=96$.

## q-is-exam-thu20211-14

1. $n=p\cdot q=13\cdot11=143$.
2. $\varphi(n)=(13-1)(11-1)=120$.
3. Khóa bí mật $d=7^{-1}\bmod120=103$, vì $7\cdot103=721=6\cdot120+1$.
4. Giải mã: $x=y^d\bmod n=10^{103}\bmod143$.

**Tính lũy thừa nhanh.** Tách số mũ: $103=64+32+4+2+1$. Bình phương liên tiếp, mỗi lần lấy dư cho 143:

| Số mũ | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| $10^k$ mod 143 | **10** | **100** | **133** | 100 | 133 | **100** | **133** |

Nhân các ô in đậm, từ trái sang phải:

$$10\cdot100\equiv 142,\quad 142\cdot133\equiv 10,\quad 10\cdot100\equiv 142,\quad 142\cdot133\equiv 10$$

Vậy $x=10$.

**Kiểm tra:** mã hóa lại $10^{7}\bmod143=10$, đúng bằng bản mã.

> **Mẹo khi có hai thừa số nhỏ:** tính riêng theo 13 và 11 với số mũ rút gọn. $x\equiv10^{7}\equiv10\pmod{13}$ và $x\equiv10^{3}\equiv10\pmod{11}$. Số duy nhất từ 0 đến 142 thỏa cả hai là 10.

## q-is-exam-thu20211-15

**Nhớ lại:** logarit rời rạc cơ số 2 của 10 là số $x$ thỏa $2^x\equiv10\pmod{13}$.

Với số nhỏ, cứ nhân dần với 2 và lấy dư cho 13 tới khi gặp 10:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $2^k$ | 2 | 4 | 8 | 3 | 6 | 12 | 11 | 9 | 5 |

| $k$ | 10 |
|---|---|
| $2^k$ | 10 |

Gặp 10 tại $k=10$, vậy $\log_210=$ **10**.

**Vì sao đây là bài toán khó:** không có cách nhanh hơn hẳn việc dò. Với $p$ dài 2048 bit thì không dò nổi, nhờ vậy Diffie-Hellman và ElGamal mới an toàn.

## q-is-exam-thu20211-18

**Nhớ lại:** $\mathrm{DH}_g(g^a,g^b)=g^{ab}$. Cần tìm $a$ và $b$ trước.

Lập bảng lũy thừa của 3 theo modulo 19, mỗi ô bằng ô trước nhân 3 rồi lấy dư:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 3 | 9 | 8 | 5 | 15 | 7 | 2 | 6 | 18 |

| $k$ | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 16 | 10 | 11 | 14 | 4 | 12 | 17 | 13 | 1 |

1. Tra bảng: $2=3^{7}$ và $4=3^{14}$, nên $a=7$, $b=14$.
2. $ab=7\cdot14=98$.
3. Số mũ rút gọn theo $p-1=18$, không phải theo 19: $98\bmod18=8$.
4. $\mathrm{DH}=3^{8}=6$.

**Kiểm tra bằng cách khác:** $4^a=4^{7}\bmod19=6$, khớp.

> **Dễ nhầm:** nhân thẳng $2\cdot4$. Đó là $g^{a+b}$, không phải $g^{ab}$.

## q-is-exam-thu20211-19

**Nhớ lại:** logarit rời rạc cơ số 2 của 9 là số $x$ thỏa $2^x\equiv9\pmod{13}$.

Với số nhỏ, cứ nhân dần với 2 và lấy dư cho 13 tới khi gặp 9:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $2^k$ | 2 | 4 | 8 | 3 | 6 | 12 | 11 | 9 |

Gặp 9 tại $k=8$, vậy $\log_29=$ **8**.

**Vì sao đây là bài toán khó:** không có cách nhanh hơn hẳn việc dò. Với $p$ dài 2048 bit thì không dò nổi, nhờ vậy Diffie-Hellman và ElGamal mới an toàn.

## q-is-exam-thu20211-22

**Ý tưởng:** dùng chung khóa thì khóa tự triệt tiêu.

$$c_1\oplus c_2=(m_1\oplus k)\oplus(m_2\oplus k)=m_1\oplus m_2\Rightarrow c_2=c_1\oplus m_1\oplus m_2$$

Hai thông điệp chỉ khác nhau ở vài ký tự. Vị trí nào giống nhau thì $m_1\oplus m_2=0$, byte bản mã **giữ nguyên**. Chỉ cần tính các vị trí khác:

| Ký tự thứ | Trong $m_1$ | Trong $m_2$ | XOR | Byte cũ | Byte mới |
|---|---|---|---|---|---|
| 9 | 1 = 31 | 0 = 30 | 01 | 98 | **99** |
| 10 | 0 = 30 | 1 = 31 | 01 | 1b | **1a** |

Mỗi ký tự ứng với 2 chữ số hexa. Thay vào bản mã cũ:

- Cũ: `6c73d5240a948c86981bc294`
- Mới: `6c73d5240a948c86991ac294`

> **Bài học:** khóa OTP chỉ được dùng **một lần**. Dùng lại là kẻ tấn công sửa được bản mã mà không cần biết khóa.

## q-is-exam-thu20211-23

**Hướng làm:** rút gọn số mũ bằng định lý Euler trước khi tính.

1. $\varphi(11413)=(101-1)(113-1)=100\cdot112=11200$.
2. 779 không chia hết cho 101 và 113, nên $779^{11200}\equiv1\pmod{11413}$.
3. Chia số mũ: $280001=25\cdot11200+1$.
4. Vậy $779^{280001}\equiv779^{1}\pmod{11413}$.

Kết quả là **779**.

> **Vì sao không bình phương liên tiếp luôn?** Vẫn được, nhưng phải làm hơn 17 lần bình phương với số 5 chữ số. Đề cho sẵn phân tích 101 × 113 chính là gợi ý dùng Euler.

## q-is-exam-thu20211-24

1. $n=p\cdot q=11\cdot13=143$.
2. $\varphi(n)=(11-1)(13-1)=120$.
3. Khóa bí mật $d=7^{-1}\bmod120=103$, vì $7\cdot103=721=6\cdot120+1$.
4. Giải mã: $x=y^d\bmod n=5^{103}\bmod143$.

**Tính lũy thừa nhanh.** Tách số mũ: $103=64+32+4+2+1$. Bình phương liên tiếp, mỗi lần lấy dư cho 143:

| Số mũ | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| $5^k$ mod 143 | **5** | **25** | **53** | 92 | 27 | **14** | **53** |

Nhân các ô in đậm, từ trái sang phải:

$$5\cdot25\equiv 125,\quad 125\cdot53\equiv 47,\quad 47\cdot14\equiv 86,\quad 86\cdot53\equiv 125$$

Vậy $x=125$.

**Kiểm tra:** mã hóa lại $125^{7}\bmod143=5$, đúng bằng bản mã.

> **Mẹo khi có hai thừa số nhỏ:** tính riêng theo 11 và 13 với số mũ rút gọn. $x\equiv5^{3}\equiv4\pmod{11}$ và $x\equiv5^{7}\equiv8\pmod{13}$. Số duy nhất từ 0 đến 142 thỏa cả hai là 125.

## q-is-exam-thu20211-25

**Nhớ lại:** logarit rời rạc cơ số 2 của 11 là số $x$ thỏa $2^x\equiv11\pmod{13}$.

Với số nhỏ, cứ nhân dần với 2 và lấy dư cho 13 tới khi gặp 11:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| $2^k$ | 2 | 4 | 8 | 3 | 6 | 12 | 11 |

Gặp 11 tại $k=7$, vậy $\log_211=$ **7**.

**Vì sao đây là bài toán khó:** không có cách nhanh hơn hẳn việc dò. Với $p$ dài 2048 bit thì không dò nổi, nhờ vậy Diffie-Hellman và ElGamal mới an toàn.

## q-is-exam-thu20211-30

**Ý tưởng:** đổi các điểm về bội của $G=(5,1)$ rồi tìm số $a$ của Alice.

1. Tra bảng: $P=(13,10)=11G$, $aP=(3,16)=15G$, $bP=(16,13)=6G$.
2. Tìm $a$ từ $11a\equiv15\pmod{19}$. Nghịch đảo của 11 là 7, vì $11\cdot7=77=4\cdot19+1$.
3. $a\equiv15\cdot7=105\equiv10\pmod{19}$.
4. Khóa chung: $abP=a\cdot(bP)=10\cdot6G=60G$.
5. Rút gọn: $60\bmod19=3$, tra bảng $3G=(10,6)$.

**Kiểm tra $a$:** $10\cdot11=110\equiv15\pmod{19}$, đúng bằng hệ số của $aP$.

> **Dễ nhầm:** lấy $15\cdot6$. Số 15 là hệ số theo $G$, còn $a$ là hệ số theo $P$.

## q-is-exam-thu20211-32

**Ý tưởng:** đổi các điểm về bội của $G=(5,1)$ rồi tìm số $a$ của Alice.

1. Tra bảng: $P=(13,10)=11G$, $aP=(7,6)=9G$, $bP=(16,13)=6G$.
2. Tìm $a$ từ $11a\equiv9\pmod{19}$. Nghịch đảo của 11 là 7, vì $11\cdot7=77=4\cdot19+1$.
3. $a\equiv9\cdot7=63\equiv6\pmod{19}$.
4. Khóa chung: $abP=a\cdot(bP)=6\cdot6G=36G$.
5. Rút gọn: $36\bmod19=17$, tra bảng $17G=(6,14)$.

**Kiểm tra $a$:** $6\cdot11=66\equiv9\pmod{19}$, đúng bằng hệ số của $aP$.

> **Dễ nhầm:** lấy $9\cdot6$. Số 9 là hệ số theo $G$, còn $a$ là hệ số theo $P$.

## q-is-exam-thu20211-34

**Hướng làm:** chia liên tiếp tới khi dư bằng 1, đồng thời theo dõi hệ số của 17.

| Phép chia | $q$ | Dư | Hệ số $t$ của 17 |
|---|---|---|---|
| | | 17 | 1 |
| $113=6\cdot17+11$ | 6 | 11 | $0-6\cdot1=-6$ |
| $17=1\cdot11+6$ | 1 | 6 | $1-1\cdot(-6)=7$ |
| $11=1\cdot6+5$ | 1 | 5 | $-6-1\cdot7=-13$ |
| $6=1\cdot5+1$ | 1 | 1 | $7-1\cdot(-13)=20$ |

Cột $t$ tính theo $t_{mới}=t_{trước\ nữa}-q\cdot t_{trước}$, bắt đầu từ 0 và 1. Ý nghĩa: dư ở mỗi dòng $\equiv t\cdot 17\pmod{113}$.

Dòng cuối có dư 1, hệ số là $20$. Đó chính là nghịch đảo.

$$17^{-1}\equiv20\pmod{113}$$

**Kiểm tra:** $17\cdot20=340=3\cdot113+1$, đúng.

## q-is-exam-thu20211-35

**Nhớ lại:** $\mathrm{DH}_g(g^a,g^b)=g^{ab}$. Cần tìm $a$ và $b$ trước.

Lập bảng lũy thừa của 3 theo modulo 19, mỗi ô bằng ô trước nhân 3 rồi lấy dư:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 3 | 9 | 8 | 5 | 15 | 7 | 2 | 6 | 18 |

| $k$ | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|
| $3^k$ | 16 | 10 | 11 | 14 | 4 | 12 | 17 | 13 | 1 |

1. Tra bảng: $7=3^{6}$ và $17=3^{16}$, nên $a=6$, $b=16$.
2. $ab=6\cdot16=96$.
3. Số mũ rút gọn theo $p-1=18$, không phải theo 19: $96\bmod18=6$.
4. $\mathrm{DH}=3^{6}=7$.

**Kiểm tra bằng cách khác:** $17^a=17^{6}\bmod19=7$, khớp.

> **Dễ nhầm:** nhân thẳng $7\cdot17$. Đó là $g^{a+b}$, không phải $g^{ab}$.

## q-is-exam-thu20211-37

**Hướng làm:** chia liên tiếp tới khi dư bằng 1, đồng thời theo dõi hệ số của 15.

| Phép chia | $q$ | Dư | Hệ số $t$ của 15 |
|---|---|---|---|
| | | 15 | 1 |
| $113=7\cdot15+8$ | 7 | 8 | $0-7\cdot1=-7$ |
| $15=1\cdot8+7$ | 1 | 7 | $1-1\cdot(-7)=8$ |
| $8=1\cdot7+1$ | 1 | 1 | $-7-1\cdot8=-15$ |

Cột $t$ tính theo $t_{mới}=t_{trước\ nữa}-q\cdot t_{trước}$, bắt đầu từ 0 và 1. Ý nghĩa: dư ở mỗi dòng $\equiv t\cdot 15\pmod{113}$.

Dòng cuối có dư 1, hệ số là $-15$. Số âm thì cộng thêm 113: $-15+113=98$.

$$15^{-1}\equiv98\pmod{113}$$

**Kiểm tra:** $15\cdot98=1470=13\cdot113+1$, đúng.

## q-is-exam-thu20211-39

**Công thức**

$$r=g^{k_E}\bmod p,\qquad s=(m-d\cdot r)\cdot k_E^{-1}\bmod(p-1)$$

### Bước 1: tính r

$r=23^{35}\bmod97$. Tách $35=32+2+1$:

| Số mũ | 1 | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|
| $23^k$ mod 97 | **23** | **44** | 93 | 16 | 62 | **61** |

Nhân các ô in đậm: $23\cdot44\equiv 42$, $42\cdot61\equiv 40$. Vậy $r=40$.

### Bước 2: nghịch đảo của khóa tạm thời

Lấy theo $p-1=96$: $k_E^{-1}=35^{-1}\bmod96=11$, vì $35\cdot11=385=4\cdot96+1$.

### Bước 3: tính s

1. $d\cdot r=67\cdot40=2680$.
2. $m-d\cdot r=19-2680=-2661\equiv27\pmod{96}$.
3. $s=27\cdot11=297\equiv9\pmod{96}$.

Chữ ký là **(40,9)**.

**Kiểm tra:** cần $y^r\cdot r^s\equiv g^m\pmod p$. Vế trái $15^{40}\cdot40^{9}\equiv82$, vế phải $23^{19}\equiv82$, khớp.

> **Dễ nhầm:** $r$ lấy dư theo $p=97$, còn $s$ và nghịch đảo lấy dư theo $p-1=96$.

## q-is-exam-thu20211-40

**Ý tưởng:** đổi các điểm về bội của $G=(5,1)$ rồi tìm số $a$ của Alice.

1. Tra bảng: $P=(13,10)=11G$, $aP=(6,14)=17G$, $bP=(16,13)=6G$.
2. Tìm $a$ từ $11a\equiv17\pmod{19}$. Nghịch đảo của 11 là 7, vì $11\cdot7=77=4\cdot19+1$.
3. $a\equiv17\cdot7=119\equiv5\pmod{19}$.
4. Khóa chung: $abP=a\cdot(bP)=5\cdot6G=30G$.
5. Rút gọn: $30\bmod19=11$, tra bảng $11G=(13,10)$.

**Kiểm tra $a$:** $5\cdot11=55\equiv17\pmod{19}$, đúng bằng hệ số của $aP$.

> **Dễ nhầm:** lấy $17\cdot6$. Số 17 là hệ số theo $G$, còn $a$ là hệ số theo $P$.

## q-is-exam-thu20211-41

**Ý tưởng:** dùng chung khóa thì khóa tự triệt tiêu.

$$c_1\oplus c_2=(m_1\oplus k)\oplus(m_2\oplus k)=m_1\oplus m_2\Rightarrow c_2=c_1\oplus m_1\oplus m_2$$

Hai thông điệp chỉ khác nhau ở vài ký tự. Vị trí nào giống nhau thì $m_1\oplus m_2=0$, byte bản mã **giữ nguyên**. Chỉ cần tính các vị trí khác:

| Ký tự thứ | Trong $m_1$ | Trong $m_2$ | XOR | Byte cũ | Byte mới |
|---|---|---|---|---|---|
| 10 | 0 = 30 | 1 = 31 | 01 | 1b | **1a** |
| 11 | 0 = 30 | 1 = 31 | 01 | c2 | **c3** |

Mỗi ký tự ứng với 2 chữ số hexa. Thay vào bản mã cũ:

- Cũ: `6c73d5240a948c86981bc294`
- Mới: `6c73d5240a948c86981ac394`

> **Bài học:** khóa OTP chỉ được dùng **một lần**. Dùng lại là kẻ tấn công sửa được bản mã mà không cần biết khóa.

## q-is-exam-thu20211-42

**Hướng làm:** chia liên tiếp tới khi dư bằng 1, đồng thời theo dõi hệ số của 16.

| Phép chia | $q$ | Dư | Hệ số $t$ của 16 |
|---|---|---|---|
| | | 16 | 1 |
| $113=7\cdot16+1$ | 7 | 1 | $0-7\cdot1=-7$ |

Cột $t$ tính theo $t_{mới}=t_{trước\ nữa}-q\cdot t_{trước}$, bắt đầu từ 0 và 1. Ý nghĩa: dư ở mỗi dòng $\equiv t\cdot 16\pmod{113}$.

Dòng cuối có dư 1, hệ số là $-7$. Số âm thì cộng thêm 113: $-7+113=106$.

$$16^{-1}\equiv106\pmod{113}$$

**Kiểm tra:** $16\cdot106=1696=15\cdot113+1$, đúng.

## q-is-exam-thu20211-45

**Hướng làm:** rút gọn số mũ bằng định lý Euler trước khi tính.

1. $\varphi(11413)=(101-1)(113-1)=100\cdot112=11200$.
2. 779 không chia hết cho 101 và 113, nên $779^{11200}\equiv1\pmod{11413}$.
3. Chia số mũ: $279997=25\cdot11200-3$.
4. Vậy $779^{279997}\equiv779^{-3}\pmod{11413}$.
5. Số mũ âm nghĩa là lấy nghịch đảo. Dùng Euclid mở rộng tìm $779^{-1}\bmod11413$:

| Phép chia | $q$ | Dư | Hệ số $t$ của 779 |
|---|---|---|---|
| | | 779 | 1 |
| $11413=14\cdot779+507$ | 14 | 507 | $0-14\cdot1=-14$ |
| $779=1\cdot507+272$ | 1 | 272 | $1-1\cdot(-14)=15$ |
| $507=1\cdot272+235$ | 1 | 235 | $-14-1\cdot15=-29$ |
| $272=1\cdot235+37$ | 1 | 37 | $15-1\cdot(-29)=44$ |
| $235=6\cdot37+13$ | 6 | 13 | $-29-6\cdot44=-293$ |
| $37=2\cdot13+11$ | 2 | 11 | $44-2\cdot(-293)=630$ |
| $13=1\cdot11+2$ | 1 | 2 | $-293-1\cdot630=-923$ |
| $11=5\cdot2+1$ | 5 | 1 | $630-5\cdot(-923)=5245$ |

Hệ số cuối là $5245$, nên $779^{-1}\equiv5245$. Kiểm tra: $779\cdot5245=4085855=358\cdot11413+1$.

$5245^2\equiv5245\cdot5245\equiv4695\pmod{11413}$.

$5245^3\equiv4695\cdot5245\equiv7434\pmod{11413}$.

Kết quả là **7434**.

> **Vì sao không bình phương liên tiếp luôn?** Vẫn được, nhưng phải làm hơn 17 lần bình phương với số 5 chữ số. Đề cho sẵn phân tích 101 × 113 chính là gợi ý dùng Euler.

## q-is-note-ontap-03

**Hướng làm:** chia liên tiếp tới khi dư bằng 1, đồng thời theo dõi hệ số của 35.

| Phép chia | $q$ | Dư | Hệ số $t$ của 35 |
|---|---|---|---|
| | | 35 | 1 |
| $96=2\cdot35+26$ | 2 | 26 | $0-2\cdot1=-2$ |
| $35=1\cdot26+9$ | 1 | 9 | $1-1\cdot(-2)=3$ |
| $26=2\cdot9+8$ | 2 | 8 | $-2-2\cdot3=-8$ |
| $9=1\cdot8+1$ | 1 | 1 | $3-1\cdot(-8)=11$ |

Cột $t$ tính theo $t_{mới}=t_{trước\ nữa}-q\cdot t_{trước}$, bắt đầu từ 0 và 1. Ý nghĩa: dư ở mỗi dòng $\equiv t\cdot 35\pmod{96}$.

Dòng cuối có dư 1, hệ số là $11$. Đó chính là nghịch đảo.

$$35^{-1}\equiv11\pmod{96}$$

**Kiểm tra:** $35\cdot11=385=4\cdot96+1$, đúng.
