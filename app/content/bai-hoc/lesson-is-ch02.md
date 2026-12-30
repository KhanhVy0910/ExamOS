@nhớ **RSA:** $d$ là nghịch đảo của $e$ theo modulo $\Phi(n)$, tìm bằng Euclid mở rộng.
@nhớ Tính $m^e\bmod n$ bằng bình phương liên tiếp, **lấy dư sau mỗi bước**.
@nhớ RSA nguyên bản không chống được CPA: ai cũng mã thử được bằng khóa công khai. Vì vậy phải thêm phần đệm OAEP.
@nhớ CTR và mã dòng mà **lặp IV với cùng khóa** thì lộ XOR của hai bản rõ, như one-time pad dùng lại khóa.

## Bài tập: công thức cần dùng

*Phần logarit rời rạc, đường cong elliptic và trường hữu hạn không có trong bài giảng nhưng có trong đề thi, nên được bổ sung ở đây.*

| Việc | Công thức |
|---|---|
| Nghịch đảo | $a\cdot a^{-1}\equiv1\pmod n$, chỉ có khi $\gcd(a,n)=1$ |
| Phi của số nguyên tố | $\Phi(p)=p-1$ |
| Phi của tích hai số nguyên tố | $\Phi(pq)=(p-1)(q-1)$ |
| Phi tổng quát | $\Phi(n)=n\prod\left(1-\dfrac1p\right)$ theo các ước nguyên tố |
| Euler | $a^{\Phi(n)}\equiv1\pmod n$ khi $\gcd(a,n)=1$ |
| RSA | $c=m^e\bmod n$, $m=c^d\bmod n$, $ed\equiv1\pmod{\Phi(n)}$ |
| CBC | $c_i=E(m_i\oplus c_{i-1})$, $m_i=D(c_i)\oplus c_{i-1}$ |
| Dùng lại khóa OTP | $c_1\oplus c_2=m_1\oplus m_2$ |
| Vét cạn | xác suất $=\dfrac{\text{tốc độ}\cdot\text{thời gian}}{2^n}$ |

## Dạng 1: nghịch đảo bằng Euclid mở rộng

**Cách giải:**

1. Hai dòng đầu là $n$ với hệ số 0 và $a$ với hệ số 1.
2. Mỗi dòng mới bằng dòng trên trừ $q$ lần dòng ngay trước, làm cho **cả hai** cột.
3. Khi phần dư là 1, hệ số cùng dòng chính là nghịch đảo. Âm thì cộng $n$.

**Ví dụ.** Tính $25^{-1}\bmod113$.

| Phần dư | $q$ | Hệ số | Tính hệ số |
|---|---|---|---|
| 113 | | 0 | |
| 25 | | 1 | |
| 13 | 4 | −4 | $0-4\cdot1$ |
| 12 | 1 | 5 | $1-1\cdot(-4)$ |
| **1** | 1 | **−9** | $-4-1\cdot5$ |

Vậy $25^{-1}=-9+113=$ **104**. Kiểm tra: $25\cdot104=2600=23\cdot113+1$, đúng.

> **Dễ nhầm:** quên cộng $n$ khi hệ số âm, hoặc không thử lại. Thử lại chỉ mất 10 giây.

## Dạng 2: lũy thừa nhanh

**Cách giải:**

1. Viết số mũ thành tổng các lũy thừa của 2.
2. Bình phương liên tiếp, lấy dư ngay sau mỗi bước.
3. Nhân các lũy thừa có mặt.

**Ví dụ 1.** Tính $7^{53}\bmod31$. Ta có $53=32+16+4+1$.

```mang
| 7^1 7^2 7^4 7^8 7^16 7^32
dư | *7 18 *14 10 *7 *18
```

$$18\cdot7=126\equiv2,\quad2\cdot14=28,\quad28\cdot7=196\equiv10$$

Kết quả **10**.

**Ví dụ 2, số mũ rất lớn.** Tính $5^{1000003}\bmod77$.

1. $77=7\cdot11$ nên $\Phi=6\cdot10=60$, và $\gcd(5,77)=1$.
2. Rút gọn số mũ theo **60**, không phải 77: $1000003\equiv43$.
3. Tính $5^{43}\bmod77=$ **26** như ví dụ 1.

> **Mẹo:** đề cho $n=p\cdot q$ là gợi ý phải dùng Euler. Số mũ rút gọn thường rất nhỏ. Số mũ còn lại sát $\Phi(n)$ thì viết thành số mũ âm, ví dụ $a^{59}\equiv a^{-1}\pmod{77}$.

**Đếm phần tử của $\mathbb Z_n^*$** chính là $\Phi(n)$: $180=2^2\cdot3^2\cdot5$ nên $\Phi=180\cdot\dfrac12\cdot\dfrac23\cdot\dfrac45=48$.

## Dạng 3: RSA

**Cách giải bài giải mã:**

1. $n=pq$, $\Phi=(p-1)(q-1)$.
2. Tìm $d$: thử $\dfrac{1+k\Phi}e$ với $k=1,2,\dots$ đến khi chia hết, hoặc dùng dạng 1.
3. $x=y^d\bmod n$ bằng lũy thừa nhanh.
4. Thử lại $x^e\bmod n$ có ra $y$ không.

**Ví dụ.** $p=5$, $q=17$, $e=3$, giải mã $y=9$.

- $n=85$, $\Phi=4\cdot16=64$
- $k=1$: $\dfrac{65}3$ không nguyên. $k=2$: $\dfrac{129}3=43$, vậy $d=43$
- $43=32+8+2+1$, các lũy thừa của 9: $9^2=81$, $9^4=16$, $9^8=1$, $9^{32}=1$
- $x=1\cdot1\cdot81\cdot9=729\equiv$ **49**
- Thử lại: $49^3\bmod85=9$, đúng

**Cách nhẹ hơn khi số to:** tính riêng theo $p$ và $q$.

- $9^{43}\bmod5=4$ và $9^{43}\bmod17=15$
- Tìm số dưới 85 chia 17 dư 15: 15, 32, **49**, … và chia 5 dư 4: chọn 49

> **Dễ nhầm:** tìm $d$ theo $n$ thay vì theo $\Phi(n)$.

## Dạng 4: one-time-pad

**Dạng hay ra:** cho bản mã của $m_1$, hỏi bản mã của $m_2$ với **cùng khóa**.

$$c_2=c_1\oplus m_1\oplus m_2$$

**Ví dụ.** "di 7" có bản mã `2b7e1516`. Tìm bản mã của "di 9".

```mang
| d i _ 7
m1 | 64 69 20 *37
m2 | 64 69 20 *39
c1 | 2b 7e 15 *16
c2 | 2b 7e 15 !18
```

1. Ba ký tự đầu giống nhau nên bản mã giữ nguyên.
2. Ký tự cuối: $37\oplus39=0e$, rồi $16\oplus0e=18$.
3. Kết quả `2b7e1518`.

> **Mẹo:** chỉ tính ở những chỗ hai thông điệp khác nhau. Mã ASCII: chữ số 0 là 30, chữ thường a là 61, dấu cách là 20, đều ở hệ 16.

## Dạng 5: chế độ mã khối với bảng cho sẵn

Ví dụ dùng bảng dưới, phép $\oplus$ thay bằng cộng theo modulo 26, A là 0.

```mang
m | A B C D E F G H I J K L M
E(m) | *F *I *L *O *R *U *X *A *D *G *J *M *P
m | N O P Q R S T U V W X Y Z
E(m) | *S *V *Y *B *E *H *K *N *Q *T *W *Z *C
```

**ECB:** tra từng chữ. MANG thành **PFSX**.

**CBC, IV là C:** cộng với khối mã ngay trước rồi mới tra bảng.

```mermaid
flowchart LR
  IV((IV)) --> X1((+))
  M1[m1] --> X1 --> E1[E] --> C1[c1]
  C1 --> X2((+))
  M2[m2] --> X2 --> E2[E] --> C2[c2]
```

| Chữ rõ | Cộng với | Được | Tra bảng |
|---|---|---|---|
| M = 12 | C = 2 | 14 = O | **V** |
| A = 0 | V = 21 | 21 = V | **Q** |
| N = 13 | Q = 16 | 29 → 3 = D | **O** |
| G = 6 | O = 14 | 20 = U | **N** |

Bản mã kèm IV: **CVQON**.

**Giải mã CBC:** tra **ngược** bảng, rồi **trừ** khối mã ngay trước. Chữ cuối: N tra ngược ra U = 20, trừ O = 14, còn 6 là G.

**CTR, IV là C, bộ đếm bắt đầu từ 0:** mã hóa bộ đếm rồi cộng vào bản rõ.

| Chữ rõ | Bộ đếm | E | Tổng |
|---|---|---|---|
| M = 12 | C | L = 11 | 23 = X |
| A = 0 | D | O = 14 | 14 = O |
| N = 13 | E | R = 17 | 30 → 4 = E |
| G = 6 | F | U = 20 | 26 → 0 = A |

Bản mã **CXOEA**. Giải mã CTR vẫn dùng $E$, không cần bảng ngược.

> **Dễ nhầm:** giải mã CBC mà quên bước trừ, hoặc quên viết IV vào đầu bản mã.

## Dạng 6: phần đệm PKCS#7

**Cách giải:** thiếu bao nhiêu byte thì thêm bấy nhiêu byte, mỗi byte mang giá trị đó.

| Bản tin, khối 16 byte | Thêm | Giá trị |
|---|---|---|
| 45 byte | 3 byte | `03 03 03` |
| 47 byte | 1 byte | `01` |
| 48 byte | **16 byte** | mười sáu byte `10` hệ 16 |

> **Dễ nhầm:** đã đủ khối vẫn phải thêm cả một khối, nếu không bên nhận không biết đâu là phần đệm. DES và 3DES có khối 8 byte.

## Dạng 7: độ dài khóa và vét cạn

**Quy tắc:** thêm 1 bit khóa thì công vét cạn gấp đôi. Biết trước 1 bit thì giảm một nửa.

**Ví dụ.** Máy thử $4\cdot10^9$ khóa mỗi giây trong 10 năm, muốn xác suất thành công dưới $2^{-40}$.

1. Tốc độ: $\log_2(4\cdot10^9)\approx31{,}9$
2. Thời gian: $10\cdot3{,}156\cdot10^7$ giây, $\log_2\approx28{,}2$
3. Cộng lại với 40: $n\ge100{,}13$, lấy **101 bit**

## Dạng 8: kiểm tra hệ mật hoàn hảo

**Cách giải:** lập bảng $E(k,m)$. Với từng bản mã $c$, xác suất ra $c$ phải **như nhau với mọi bản rõ**. Sai một chỗ là kết luận không hoàn hảo.

**Ví dụ.** $E(k,m)=(k+m)\bmod3$ với $m\in\{0,1,2\}$ và khóa 0, 1, 2 đều nhau.

| | k = 0 | k = 1 | k = 2 |
|---|---|---|---|
| m = 0 | 0 | 1 | 2 |
| m = 1 | 1 | 2 | 0 |
| m = 2 | 2 | 0 | 1 |

Mỗi hàng có đủ 0, 1, 2 đúng một lần, nên mọi xác suất đều là $\dfrac13$: **hoàn hảo**.

Nếu bỏ khóa 2 thì $m=0$ không bao giờ ra 2, nhìn thấy 2 là biết ngay bản rõ khác 0: **không** hoàn hảo.

## Dạng 9: mã cổ điển

**Mã affine** $y=5x+8\bmod26$, mã hóa MANG:

| Chữ | x | $5x+8$ | mod 26 | Mã |
|---|---|---|---|---|
| M | 12 | 68 | 16 | Q |
| A | 0 | 8 | 8 | I |
| N | 13 | 73 | 21 | V |
| G | 6 | 38 | 12 | M |

Giải mã: $x=5^{-1}(y-8)$ với $5^{-1}\bmod26=21$. Hệ số nhân phải nguyên tố cùng nhau với 26, nếu không sẽ có hai chữ cùng ra một mã.

**Chỉ số trùng hợp IC:** xác suất bốc hai chữ giống nhau.

$$IC=\frac{\sum f_i(f_i-1)}{N(N-1)}$$

BANANA có 3 chữ A, 2 chữ N, 1 chữ B: $\dfrac{3\cdot2+2\cdot1+0}{6\cdot5}\approx0{,}267$. Văn bản tiếng Anh dài có IC khoảng 0,067, chuỗi ngẫu nhiên khoảng 0,038.

## Dạng 10: logarit rời rạc

**Cách giải:** nhân liên tiếp cơ số cho đến khi gặp số cần tìm, đếm số mũ.

**Ví dụ.** $\log_26$ trong $\mathbb Z_{11}^*$.

```mang
mũ | 1 2 3 4 5 6 7 8 *9
2^mũ | 2 4 8 5 10 9 7 3 !6
```

Kết quả **9**. Mỗi ô bằng ô trước nhân 2 rồi lấy dư theo 11.

## Dạng 11: đường cong elliptic

$$s=\begin{cases}\dfrac{3x_1^2+a}{2y_1}&\text{khi nhân đôi}\\[2mm]\dfrac{y_2-y_1}{x_2-x_1}&\text{khi cộng hai điểm khác nhau}\end{cases}\qquad x_3=s^2-x_1-x_2,\quad y_3=s(x_1-x_3)-y_1$$

Phép chia là **nhân nghịch đảo** theo modulo $p$.

**Ví dụ.** $y^2=x^3+x+1\bmod11$, $G=(1,5)$. Tính $2G$.

1. $s=(3\cdot1+1)\cdot10^{-1}=4\cdot10=40\equiv7$
2. $x=49-1-1=47\equiv3$
3. $y=7(1-3)-5=-19\equiv3$
4. $2G=(3,3)$. Thử lại: $3^2=9$ và $27+3+1=31\equiv9$, đúng

**Khi đề cho bảng các bội của G:** chỉ cần cộng trừ **số đứng trước G** theo modulo bậc của nhóm.

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| kG | (1,5) | (3,3) | (8,2) | (6,5) | (4,6) | (0,10) | (2,0) |
| **k** | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| **kG** | (0,1) | (4,5) | (6,6) | (8,9) | (3,8) | (1,6) | O |

- $(8,2)+(4,5)=3G+9G=12G=(3,8)$
- $5\cdot(6,5)=5\cdot4G=20G=6G=(0,10)$, vì bậc là 14
- $-(3,3)=(3,-3)=(3,8)$, đổi dấu tung độ

**Tìm mọi điểm trên đường cong:** lập bảng $y^2\bmod p$, tính vế phải cho từng $x$, giá trị nào có trong bảng bình phương thì ra hai điểm.

## Dạng 12: chia đa thức trong trường AES

**Quy tắc:** cộng và trừ đều là XOR. Gặp $x^8$ thì thay bằng $x^4+x^3+x+1$. Chia là nhân nghịch đảo.

**Ví dụ.** Tính $(x^2+x)/(x^3+1)$.

**Bước 1: Euclid mở rộng tìm nghịch đảo của $x^3+1$.**

| Phần dư | $q$ | Hệ số |
|---|---|---|
| $x^8+x^4+x^3+x+1$ | | 0 |
| $x^3+1$ | | 1 |
| $x^2$ | $x^5+x^2+x+1$ | $x^5+x^2+x+1$ |
| **1** | $x$ | $x^6+x^3+x^2+x+1$ |

Dòng cuối: $1+x(x^5+x^2+x+1)=x^6+x^3+x^2+x+1$.

**Bước 2: nhân với tử.**

- Nhân $x^2$: $x^8+x^5+x^4+x^3+x^2$
- Nhân $x$: $x^7+x^4+x^3+x^2+x$
- XOR lại: $x^8+x^7+x^5+x$
- Thay $x^8$: $x^7+x^5+x^4+x^3+x+x+1=x^7+x^5+x^4+x^3+1$

Kết quả $x^7+x^5+x^4+x^3+1$, dạng hex là **b9**.
