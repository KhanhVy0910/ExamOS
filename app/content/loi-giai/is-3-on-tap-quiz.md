## q-is-note-ontap-01

Đường cong $y^2=x^3+3x+5\pmod7$, $P=(1,3)$. Hệ số $a=3$.

**Công thức:** $x_3=s^2-x_1-x_2$, $y_3=s(x_1-x_3)-y_1$, với

$$s=\frac{3x_1^2+a}{2y_1}\text{ khi nhân đôi},\qquad s=\frac{y_2-y_1}{x_2-x_1}\text{ khi cộng hai điểm khác nhau}$$

### Tính 2P

1. $s=\dfrac{3\cdot1+3}{2\cdot3}=\dfrac66=1$.
2. $x=1-1-1=-1\equiv6$.
3. $y=1\cdot(1-6)-3=-8\equiv6$.

$$2P=(6,6)$$

### Tính 10P

Tính dần để tìm chu kỳ:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| $kP$ | (1,3) | (6,6) | (4,5) | (4,2) | (6,1) | (1,4) | $O$ |

Chi tiết $3P=2P+P$: $s=\dfrac{3-6}{1-6}=\dfrac{-3}{-5}=3\cdot5^{-1}=3\cdot3=9\equiv2$; $x=4-6-1=-3\equiv4$; $y=2(1-4)-3=-9\equiv5$.

Vì $7P=O$ nên $10P=3P=$ **(4,5)**.

> **Mẹo:** gặp hai điểm cùng $x$ và $y$ đối nhau, như $3P=(4,5)$ và $4P=(4,2)$ với $5+2=7$, là biết $3P+4P=O$, tức cấp là 7. Số 7 này là **cấp của điểm P**, trùng với modulo 7 chỉ do tình cờ.

## q-is-note-ontap-02

**Hướng làm:** với mỗi $x$ từ 0 đến 10, tính $x^3+x+6\bmod11$ rồi xem đó có phải bình phương không.

**Bảng bình phương modulo 11**

| $y$ | 0 | 1, 10 | 2, 9 | 3, 8 | 4, 7 | 5, 6 |
|---|---|---|---|---|---|---|
| $y^2$ | 0 | 1 | 4 | 9 | 5 | 3 |

**Thử từng x**

| $x$ | $x^3+x+6$ | Là bình phương? | Điểm |
|---|---|---|---|
| 0 | 6 | không | |
| 1 | 8 | không | |
| 2 | 5 | có | (2,4), (2,7) |
| 3 | 3 | có | (3,5), (3,6) |
| 4 | 8 | không | |
| 5 | 4 | có | (5,2), (5,9) |
| 6 | 8 | không | |
| 7 | 4 | có | (7,2), (7,9) |
| 8 | 9 | có | (8,3), (8,8) |
| 9 | 7 | không | |
| 10 | 4 | có | (10,2), (10,9) |

Có 12 điểm, cộng điểm vô cực $O$ là 13 phần tử.

**Kiểm tra nhanh:** hai điểm cùng $x$ có tổng hai $y$ bằng 11.

## q-is-note-ontap-04

1. Rút gọn trước: $39=3\cdot11+6$ nên $39\equiv6\pmod{11}$.
2. Tìm số nhân với 6 dư 1: $6\cdot2=12=11+1$.

Vậy $39^{-1}\equiv$ **2** $\pmod{11}$.

**Kiểm tra:** $39\cdot2=78=7\cdot11+1$.

> **Mẹo:** số lớn hơn modulo thì luôn rút gọn trước. Modulo nhỏ thì thử tay nhanh hơn Euclid.

## q-is-note-ontap-05

1. 101 là số nguyên tố, theo định lý Fermat nhỏ $3^{100}\equiv1\pmod{101}$.
2. $222=2\cdot100+22$ nên $3^{222}\equiv3^{22}$.
3. Tách $22=16+4+2$ và bình phương liên tiếp:

| $k$ | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|
| $3^k$ | 3 | **9** | **81** | 97 | **16** |

4. $9\cdot81=729\equiv22$; $22\cdot16=352\equiv49$.

Kết quả: **49**.

**Cách khác nhanh hơn:** $3^{11}\equiv94\equiv-7$, nên $3^{22}\equiv(-7)^2=49$.

## q-is-note-ontap-06

**Hướng làm:** biết $11413=101\cdot113$ thì tính riêng theo từng số nguyên tố, rồi ghép bằng định lý Trung Hoa về phần dư.

### Theo modulo 101

1. $9736=96\cdot101+40$, cơ số còn 40.
2. Số mũ rút gọn theo 100: $3533\equiv33$.
3. $33=32+1$: $40^2\equiv85$, $40^4\equiv54$, $40^8\equiv88$, $40^{16}\equiv68$, $40^{32}\equiv79$.
4. $79\cdot40=3160\equiv29$.

### Theo modulo 113

1. $9736=86\cdot113+18$, cơ số còn 18.
2. Số mũ rút gọn theo 112: $3533\equiv61$.
3. $18^2\equiv98$, $18^4\equiv112\equiv-1$, $18^8\equiv1$.
4. $61=7\cdot8+5$ nên $18^{61}\equiv18^5=18^4\cdot18\equiv-18\equiv95$.

### Ghép lại

Tìm $x\equiv29\pmod{101}$ và $x\equiv95\pmod{113}$.

1. Đặt $x=29+101t$. Khi đó $101t\equiv95-29=66\pmod{113}$.
2. $101^{-1}\equiv47\pmod{113}$, vì $101\cdot47=4747=42\cdot113+1$.
3. $t\equiv66\cdot47=3102\equiv51$.
4. $x=29+101\cdot51=$ **5180**.

**Kiểm tra:** $5180=51\cdot101+29$ và $5180=45\cdot113+95$.

## q-is-note-ontap-07

**Điều kiện hoàn hảo:** bản mã không cho biết gì về bản rõ, tức với mọi $c$:

$$P(C=c\mid M=0)=P(C=c\mid M=1)$$

Lập bảng $E(k,m)=(k+m)\bmod2$:

| | $k=0$ | $k=1$ | $k=2$ |
|---|---|---|---|
| $m=0$ | 0 | 1 | 0 |
| $m=1$ | 1 | 0 | 1 |

Mỗi khóa có xác suất $\frac13$. Xét $c=0$:

- $m=0$ ra 0 khi $k=0$ hoặc $k=2$: xác suất $\frac23$.
- $m=1$ ra 0 khi $k=1$: xác suất $\frac13$.

$\frac23\ne\frac13$ nên hệ **không hoàn hảo**.

**Ý nghĩa:** thấy bản mã 0, xác suất bản rõ là 0 tăng từ $\frac12$ lên $\frac23$. Kẻ nghe trộm đã biết thêm thông tin.

**Cách sửa:** chỉ dùng $k\in\{0,1\}$ với xác suất bằng nhau. Khi đó là one-time pad 1 bit.

## q-is-note-ontap-08

Lập bảng mã hóa:

| | $k_1$ (½) | $k_2$ (¼) | $k_3$ (¼) |
|---|---|---|---|
| a | 1 | 2 | 3 |
| b | 2 | 3 | 4 |

So $P(C=c\mid M)$ cho từng $c$:

| $c$ | Khi M = a | Khi M = b | Bằng nhau? |
|---|---|---|---|
| 1 | ½ | 0 | **không** |
| 2 | ¼ | ½ | không |
| 3 | ¼ | ¼ | có |
| 4 | 0 | ¼ | không |

Chỉ cần một dòng khác nhau là đủ kết luận: hệ **không hoàn hảo**.

**Ý nghĩa:** thấy bản mã 1 là biết **chắc chắn** bản rõ là a, thấy 4 là chắc chắn b.

**Kiểm tra bằng Shannon:** hệ hoàn hảo cần số khóa ít nhất bằng số bản mã có thể có. Ở đây 3 khóa mà có 4 bản mã, nên chắc chắn không hoàn hảo.

## q-is-note-ontap-09

**Hướng làm:** nhân tử với nghịch đảo của mẫu trong $GF(2^8)$.

### Bước 1: nghịch đảo của $B=x^7+x^6+x^3+x^2$

| Thương $q$ | Dư | Hệ số $t$ |
|---|---|---|
| | $B$ | $1$ |
| $x+1$ | $x^6+x^3+x^2+x+1$ | $x+1$ |
| $x+1$ | $x^4+x^3+x^2+1$ | $x^2$ |
| $x^2+x$ | $1$ | $x^4+x^3+x+1$ |

$B^{-1}=x^4+x^3+x+1$.

### Bước 2: nhân

$$(x^4+x+1)(x^4+x^3+x+1)=x^8+x^7+x^4+x^3+x^2+1$$

Khai triển từng dòng để kiểm tra:

- $x^4\cdot(\ldots)=x^8+x^7+x^5+x^4$
- $x\cdot(\ldots)=x^5+x^4+x^2+x$
- $1\cdot(\ldots)=x^4+x^3+x+1$

Hai số hạng $x^5$ triệt tiêu, hai số hạng $x$ triệt tiêu, $x^4$ xuất hiện ba lần nên còn một.

### Bước 3: rút gọn

Thay $x^8=x^4+x^3+x+1$: $x^4$, $x^3$ và $1$ triệt tiêu, còn

$$x^7+x^2+x$$

Dạng hexa là {86}.

## q-is-quiz-03-05

1. Biết chắc 2 bit khóa thì số khóa cần thử giảm $2^2=4$ lần.
2. Thời gian: $\dfrac{100}4=$ **25 năm**.

> **Quy tắc:** mỗi bit khóa bị lộ làm thời gian vét cạn giảm một nửa.

## q-is-quiz-03-06

Đề gốc bị lỗi chữ, điều kiện đúng là xác suất thành công nhỏ hơn $2^{-60}$.

1. Tốc độ: 16 GHz $=16\cdot10^9$ khóa mỗi giây $\approx2^{33{,}9}$.
2. Thời gian: 100 năm $\approx3{,}156\cdot10^9$ giây $\approx2^{31{,}55}$.
3. Số khóa thử được: $2^{33{,}9+31{,}55}=2^{65{,}45}$.
4. Xác suất thành công với khóa $n$ bit: $\dfrac{2^{65{,}45}}{2^n}<2^{-60}$.
5. $n>125{,}45$, vậy tối thiểu **126 bit**.

> **Mẹo:** đổi hết ra lũy thừa của 2 rồi cộng trừ số mũ.

## q-is-quiz-03-07

Giống bài trước nhưng máy nhanh hơn $10^6$ lần.

1. Tốc độ: $16\cdot10^{15}$ khóa mỗi giây $\approx2^{53{,}83}$.
2. 100 năm $\approx2^{31{,}55}$ giây.
3. Số khóa thử được: $2^{85{,}38}$.
4. $n>85{,}38+60=145{,}38$, vậy tối thiểu **146 bit**.

**Nhận xét:** máy nhanh gấp một triệu lần chỉ cần thêm $\log_210^6\approx20$ bit khóa. Tăng độ dài khóa rẻ hơn tăng sức máy rất nhiều.

## q-is-quiz-04-01

Dịch mỗi chữ đi 10 vị trí, quá Z thì vòng về A. Với A = 0:

| Rõ | S | E | C | U | R | I | T | Y |
|---|---|---|---|---|---|---|---|---|
| Số | 18 | 4 | 2 | 20 | 17 | 8 | 19 | 24 |
| +10 mod 26 | 2 | 14 | 12 | 4 | 1 | 18 | 3 | 8 |
| Mã | C | O | M | E | B | S | D | I |

Kết quả: **COMEBSDI**.

## q-is-quiz-04-02

So một cặp chữ: H = 7 thành B = 1.

$$k\equiv1-7=-6\equiv20\pmod{26}$$

**Kiểm tra với chữ khác:** E = 4, $4+20=24$ là Y, đúng với bản mã BYFFI.

Khóa là **20**.

## q-is-quiz-04-03

Có 26 cách dịch, từ 0 đến 25. Khóa 0 giữ nguyên bản rõ nên không dùng được. Còn **25** khóa.

Vì quá ít khóa nên thử tay cũng phá được, đây là mã yếu nhất.

## q-is-quiz-04-05

Giải mã OTP cũng là XOR với khóa: $m=c\oplus k$. Giống nhau ra 0, khác nhau ra 1.

| c | 0 | 1 | 0 | 1 | 0 | 0 | 1 | 1 |
|---|---|---|---|---|---|---|---|---|
| k | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 |
| m | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 |

Kết quả: **01100010**.

## q-is-quiz-04-06

Từ $c=m\oplus k$ suy ra $k=m\oplus c$.

| m | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |
|---|---|---|---|---|---|---|---|---|
| c | 0 | 1 | 0 | 1 | 0 | 0 | 1 | 1 |
| k | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |

Kết quả: **10111011**.

> **Hệ quả:** biết một cặp bản rõ – bản mã là lộ ngay khóa. Vì thế khóa OTP chỉ dùng một lần.

## q-is-quiz-04-07

Khóa DES dài **56 bit**. Khóa thường viết thành 64 bit, nhưng 8 bit dùng để kiểm tra chẵn lẻ nên không tính.

| | DES | 3DES | AES |
|---|---|---|---|
| Khóa | 56 | 112 hoặc 168 | 128, 192, 256 |
| Khối | 64 | 64 | 128 |

56 bit ngày nay vét cạn được trong vài ngày hoặc ít hơn, nên DES không còn an toàn.

## q-is-quiz-04-08

Khối dữ liệu của DES dài **64 bit**, tức 8 byte. Đừng nhầm với khóa 56 bit.

## q-is-quiz-04-11

Khối của AES luôn dài **128 bit**, tức 16 byte, dù khóa dài 128, 192 hay 256 bit. Chỉ số vòng thay đổi theo khóa: 10, 12, 14 vòng.

## q-is-quiz-05-04

1. 3DES có khối 64 bit, tức 8 byte.
2. $200=25\cdot8$, **chia hết**.
3. Chuẩn đệm yêu cầu **luôn** phải đệm. Khi đã chia hết thì đệm nguyên một khối: **8 byte**.

**Vì sao vẫn phải đệm:** bên nhận luôn đọc byte cuối để biết cần bỏ bao nhiêu. Nếu không đệm, bên nhận sẽ tưởng byte dữ liệu cuối là phần đệm và cắt nhầm.

## q-is-quiz-05-05

1. AES có khối 16 byte.
2. $201=12\cdot16+9$, khối cuối mới có 9 byte.
3. Thiếu $16-9=7$ byte.
4. PKCS#7 đệm 7 byte, mỗi byte có giá trị bằng **số byte đệm**: **07 07 07 07 07 07 07**.

## q-is-quiz-05-08

**Điều kiện:** với CBC, lợi thế của kẻ tấn công cỡ $\dfrac{q^2L^2}{2^n}$, trong đó $qL$ là tổng số khối đã mã hóa, $n$ là số bit mỗi khối. Bài giảng coi là không đáng kể khi không quá $2^{-80}$.

1. AES có $n=128$: $\dfrac{(qL)^2}{2^{128}}\le2^{-80}$.
2. $(qL)^2\le2^{48}$.
3. $qL\le2^{24}$, vậy $x=$ **24**.

Tương đương $2^{24}\cdot16$ byte $=256$ MB dữ liệu cho mỗi khóa.

**Vì sao có giới hạn:** theo nghịch lý ngày sinh, mã hóa càng nhiều khối thì càng dễ có hai khối mã trùng nhau, từ đó lộ thông tin bản rõ.

## q-is-quiz-06-02

1. Khóa công khai $\{37,77\}$: $e=37$, $n=77=7\cdot11$.
2. $\varphi(n)=6\cdot10=60$.
3. Tìm $d$ với $37d\equiv1\pmod{60}$. Euclid: $60=1\cdot37+23$; $37=1\cdot23+14$; $23=1\cdot14+9$; $14=1\cdot9+5$; $9=1\cdot5+4$; $5=1\cdot4+1$.
4. Hệ số của 37 lần lượt: $1,\ -1,\ 2,\ -3,\ 5,\ -8,\ 13$.

$$d=13$$

**Kiểm tra:** $37\cdot13=481=8\cdot60+1$.

## q-is-quiz-06-03

$C=M^e\bmod n=8^7\bmod55$.

1. $8^2=64\equiv9$.
2. $8^4\equiv9^2=81\equiv26$.
3. $8^7=8^4\cdot8^2\cdot8\equiv26\cdot9\cdot8$. $26\cdot9=234\equiv14$; $14\cdot8=112\equiv2$.

Kết quả: $C=$ **2**.

## q-is-quiz-08-06

1. Cho trước $x$, tìm $m$ có $H(m)=x$ là tấn công **tiền ảnh**. Phải thử cỡ $2^{60}$ lần.
2. Mỗi lần 1 ns: $2^{60}\cdot10^{-9}\approx1{,}153\cdot10^9$ giây.
3. Một năm có $365{,}25\cdot86400\approx3{,}156\cdot10^7$ giây.
4. $\dfrac{1{,}153\cdot10^9}{3{,}156\cdot10^7}\approx36{,}5$, lấy phần nguyên là **36 năm**.

> **So sánh:** nếu chỉ cần hai thông điệp **bất kỳ** trùng nhau thì chỉ tốn $2^{30}$ lần, khoảng 1 giây.

## q-is-quiz-09-01

Khóa nhóm $(17,6)$: $p=17$, $g=6$. $Y=g^X\bmod p=6^8\bmod17$.

1. $6^2=36\equiv2$.
2. $6^4\equiv2^2=4$.
3. $6^8\equiv4^2=16$.

Kết quả: $Y=$ **16**.

## q-is-quiz-09-02

Khóa chung: $K=Y_B^{X_A}\bmod p=12^{11}\bmod17$.

1. $12\equiv-5$, nên $12^2\equiv25\equiv8$.
2. $12^4\equiv64\equiv13$.
3. $12^8\equiv169\equiv16\equiv-1$.
4. $11=8+2+1$: $12^{11}\equiv-1\cdot8\cdot12=-96\equiv6$.

Kết quả: $K=$ **6**.

## q-is-quiz-10-01

Mỗi cặp người gặp nhau một phiên, nên đếm số cặp:

$$\frac{n(n-1)}2=\frac{5\cdot4}2=10$$

Cần **10 phiên**.

Nếu dùng một bên thứ ba tin cậy thì mỗi người chỉ cần 1 phiên với bên đó, tổng 5 phiên.

## q-is-quiz-10-02

$$\frac{50\cdot49}2=1225$$

Cần **1225 phiên**. Số người tăng 10 lần nhưng số phiên tăng hơn 120 lần. Vì vậy thực tế phải dùng mô hình tập trung với CA.

## q-is-quiz-12-08

**Bell-LaPadula bảo vệ tính mật**, gồm hai quy tắc:

- **Không đọc lên:** chỉ đọc dữ liệu có mức thấp hơn hoặc bằng mình.
- **Không ghi xuống:** chỉ ghi vào dữ liệu có mức cao hơn hoặc bằng mình.

File1 có mức TS. TS cao hơn S.

| Người | Mức | So với File1 | Đọc | Ghi | Quyền |
|---|---|---|---|---|---|
| An | TS | bằng | được | được | **rw** |
| Bình | TS | bằng | được | được | **rw** |
| Cường | S | thấp hơn | không | được | **w** |

Cường ghi lên được vì thông tin đi từ mức thấp lên mức cao thì không lộ bí mật.

> **Mẹo nhớ:** Bell-LaPadula là "đọc xuống, ghi lên".

## q-is-quiz-12-09

**Biba bảo vệ tính toàn vẹn**, ngược với Bell-LaPadula:

- **Không đọc xuống:** chỉ đọc dữ liệu có mức cao hơn hoặc bằng mình.
- **Không ghi lên:** chỉ ghi vào dữ liệu có mức thấp hơn hoặc bằng mình.

Thứ tự: Crucial > Very Important > Important. File3 có mức Very Important.

| Người | Mức | So với File3 | Đọc | Ghi | Quyền |
|---|---|---|---|---|---|
| An | Crucial | cao hơn | không | được | **w** |
| Bình | Important | thấp hơn | được | không | **r** |
| Cường | Very Important | bằng | được | được | **rw** |

> **Mẹo nhớ:** Biba là "đọc lên, ghi xuống". Người đáng tin không lấy thông tin từ nguồn kém tin cậy, người kém tin cậy không được sửa dữ liệu quan trọng.
