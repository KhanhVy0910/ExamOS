@thay
@nhớ Tích có hướng dương là rẽ **trái**, âm là rẽ **phải**, bằng 0 là thẳng hàng.
@nhớ Diện tích tam giác bằng nửa trị tuyệt đối tích có hướng.
@nhớ Bao lồi Graham: lấy điểm thấp nhất, sắp theo góc, bỏ đỉnh nào không rẽ trái.
@nhớ Điểm trong đa giác lồi: tìm nhị phân ra tam giác chứa nó, $O(\log n)$.
@nhớ Tính bằng `long long`, tránh chia và tránh căn.
# Chương 6: Hình học

## Vectơ

Từ $A$ tới $B$: lấy tọa độ $B$ trừ tọa độ $A$. $A(1,2)$, $B(4,3)$ cho $\vec{AB}=(3,1)$.

## Tích có hướng: rẽ trái hay phải

$$\vec{u}\times\vec{v}=x_uy_v-y_ux_v$$

**Ví dụ.** $\vec{OA}=(4,1)$, $\vec{OB}=(2,3)$:

```dothi
cỡ | 330 250
x | 0 5 | x
y | 0 4 | y
vạch x | 1=1 2=2 3=3 4=4
vạch y | 1=1 2=2 3=3
lưới
vùng | 0,0 4,1 2,3
đường | 0,0 4,1
đỏ | 0,0 2,3
điểm | 4,1 A
điểm đỏ | 2,3 B
```

$4\cdot3-1\cdot2=10>0$ nên từ hướng OA sang hướng OB là rẽ **trái**.

| Dấu | Nghĩa |
|---|---|
| dương | rẽ trái, ngược chiều kim đồng hồ |
| 0 | thẳng hàng |
| âm | rẽ phải, cùng chiều kim đồng hồ |

**Diện tích tam giác** OAB là nửa trị tuyệt đối: $10/2=5$.

## Tích vô hướng: góc nhọn hay tù

$$\vec{u}\cdot\vec{v}=x_ux_v+y_uy_v$$

Dương là góc nhọn, 0 là vuông, âm là tù. Ở trên: $4\cdot2+1\cdot3=11$, góc nhọn.

## Bảng công thức

| Cần | Công thức |
|---|---|
| Ba điểm thẳng hàng | $\vec{AB}\times\vec{AC}=0$ |
| Đường thẳng qua $A,B$ | $a=y_A-y_B,\ b=x_B-x_A,\ c=x_Ay_B-y_Ax_B$ |
| Khoảng cách từ $P$ tới $AB$ | $\dfrac{\lvert\vec{AB}\times\vec{AP}\rvert}{\lvert AB\rvert}$ |
| Giao hai đường thẳng | $D=a_1b_2-a_2b_1$, $x=\dfrac{c_2b_1-c_1b_2}{D}$, $y=\dfrac{c_1a_2-c_2a_1}{D}$ |

$D=0$ là hai đường song song hoặc trùng nhau.

**Ví dụ khoảng cách.** $A(0,0)$, $B(4,3)$, $P(5,0)$: tích có hướng $4\cdot0-3\cdot5=-15$, độ dài $AB=5$. Khoảng cách $15/5=3$.

## Hai đoạn thẳng có cắt nhau không

**Ý tưởng:** $C$ và $D$ nằm hai phía của $AB$, **và** $A$, $B$ nằm hai phía của $CD$.

```dothi
cỡ | 330 260
x | 0 7 | x
y | 0 6 | y
vạch x | 1=1 6=6
vạch y | 1=1 5=5
đường | 1,1 6,5
đỏ | 1,5 6,1
điểm | 1,1 A; 6,5 B
điểm đỏ | 1,5 C; 6,1 D
```

| Tính | Kết quả |
|---|---|
| $\vec{AB}\times\vec{AC}$ và $\vec{AB}\times\vec{AD}$ | 20 và −20, khác dấu |
| $\vec{CD}\times\vec{CA}$ và $\vec{CD}\times\vec{CB}$ | −20 và 20, khác dấu |

Cả hai cặp đều khác dấu nên **cắt nhau**.

> **Dễ nhầm:** bốn điểm thẳng hàng thì mọi tích đều bằng 0. Phải kiểm tra thêm hai đoạn có đè lên nhau không.

@mã 3.1

## Diện tích đa giác

Đi vòng quanh các đỉnh, cộng tích có hướng từng cặp liền nhau, lấy nửa trị tuyệt đối:

$$S=\tfrac12\Big|\sum(x_iy_{i+1}-x_{i+1}y_i)\Big|$$

**Ví dụ.** Đa giác (5,3), (8,7), (3,7), (2,5):

| Cạnh | Tính | |
|---|---|---|
| (5,3) → (8,7) | 5·7 − 8·3 | 11 |
| (8,7) → (3,7) | 8·7 − 3·7 | 35 |
| (3,7) → (2,5) | 3·5 − 2·7 | 1 |
| (2,5) → (5,3) | 2·3 − 5·5 | −19 |

Tổng 28, diện tích **14**. Cách này đúng cả với đa giác lõm.

## Bao lồi

Căng sợi dây chun quanh mọi chiếc đinh: đường dây chính là bao lồi.

```dothi
cỡ | 380 280
x | 0 9.5 | x
y | 2 8 | y
vạch x | 2=2 3=3 4=4 5=5 8=8
vạch y | 3=3 5=5 6=6 7=7
vùng | 5,3 8,7 3,7 2,5
đường | 5,3 8,7 3,7 2,5 5,3
điểm | 5,3 P0; 8,7 P1; 3,7 P4; 2,5 P5
điểm đỏ | 5,6 P2; 4,5 P3
```

**Thuật toán Graham:**

1. Lấy điểm **thấp nhất** làm $P_0$.
2. Sắp các điểm khác theo góc quanh $P_0$, ngược chiều kim đồng hồ. Cùng góc thì gần trước.
3. Xét lần lượt. Nếu ba điểm cuối **không rẽ trái** thì bỏ điểm giữa, rồi kiểm tra lại.

**Chạy tay với hình trên:**

| Thêm | Kiểm tra | Bao tạm thời |
|---|---|---|
| P1 | | P0 P1 |
| P2 | P0 P1 P2 rẽ trái, +9 | P0 P1 P2 |
| P3 | P1 P2 P3 rẽ trái, +2 | P0 P1 P2 P3 |
| P4 | P2 P3 P4 rẽ phải, −3: **bỏ P3** | P0 P1 P2 |
| | P1 P2 P4 rẽ phải, −5: **bỏ P2** | P0 P1 |
| | P0 P1 P4 rẽ trái, +20 | P0 P1 P4 |
| P5 | P1 P4 P5 rẽ trái, +10 | P0 P1 P4 P5 |

Bao lồi: (5,3), (8,7), (3,7), (2,5).

@mã 3.2: convexHull

## Điểm nằm trong đa giác lồi

**Ý tưởng:** chia đa giác thành các tam giác chung đỉnh $P_0$. Tìm nhị phân xem điểm thuộc tam giác nào, rồi kiểm tra với cạnh ngoài.

```dothi
cỡ | 380 280
x | 0 9.5 | x
y | 2 8 | y
vạch x |
vạch y |
đường | 5,3 8,7 3,7 2,5 5,3
đứt | 5,3 3,7
điểm | 5,3 P0; 8,7 P1; 3,7 P2; 2,5 P3
điểm đỏ | 5.5,6 T; 1,3 U
```

- T nằm trong tam giác P0 P1 P2, và cùng phía với P0 so với cạnh P1P2: **trong**.
- U nằm ngoài góc P1 P0 P3: **ngoài**, loại ngay.

@mã 3.2: pointInConvex

## Dạng bài và cách nhận ra

| Dấu hiệu | Dùng |
|---|---|
| rẽ trái hay phải, cùng phía hay khác phía | dấu tích có hướng |
| hàng rào ngắn nhất bao mọi điểm | bao lồi |
| nhiều điểm hỏi trong hay ngoài | tìm nhị phân trên đa giác lồi |
| diện tích mảnh đất | công thức đa giác |

> **Dễ nhầm:** tọa độ tới $10^9$ thì tích tới $10^{18}$, phải dùng `long long`. Diện tích giữ dạng gấp đôi để không phải chia.

## Lỗi in trong slide

- Slide 16: thiếu trường hợp bốn điểm thẳng hàng.
- Slide 17: chưa kiểm tra $D=0$ trước khi chia.
- Slide 20: thứ tự lưu trong ngăn xếp là ngược chiều kim đồng hồ.
- Slide 32: biến `res` bị ghi đè, một điểm nằm ngoài làm mọi điểm sau đều ra 0. Cần biến riêng cho từng câu hỏi.

## Tra trong bài giảng

| Mục | Tuần 13, slide |
|---|---|
| Công thức cơ bản | 5–18 |
| Bao lồi | 19–25 |
| Điểm trong đa giác lồi | 26–32 |
