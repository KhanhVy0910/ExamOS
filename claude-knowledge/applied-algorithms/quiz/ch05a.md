# Chương 5a: câu trắc nghiệm

Claude soạn dựa trên slide. Bấm "Đáp án" để xem giải thích.

## DFS và phân loại cạnh

**Câu 1** (Dễ). Trong DFS trên đồ thị **vô hướng**, chỉ tồn tại những loại cạnh nào?

- A. Cả bốn loại
- B. Cạnh cây và cạnh vòng
- C. Chỉ cạnh cây
- D. Cạnh cây và cạnh ngược

<details><summary>Đáp án</summary>

**D**. Cạnh nối tới đỉnh đã thăm luôn nối với tổ tiên hoặc con cháu.

- A: Cạnh xuôi và cạnh vòng chỉ có ở đồ thị có hướng.
- B: Cạnh vòng cần hai đỉnh không có quan hệ tổ tiên; điều này không xảy ra ở đồ thị vô hướng.
- C: Đồ thị có chu trình sẽ có cạnh ngược.

Slide: W10 s5–6, 34–37

</details>

**Câu 2** (Trung bình). Đồ thị có hướng `1→2, 2→3, 1→3, 3→1`. DFS từ 1, xét đỉnh kề tăng dần. Cạnh `1→3` là loại gì?

- A. Cạnh ngược
- B. Cạnh xuôi
- C. Cạnh cây
- D. Cạnh vòng

<details><summary>Đáp án</summary>

**B**. 3 đã được thăm qua 2, và 3 là con cháu của 1.

- A: Cạnh ngược đi từ con cháu lên tổ tiên, ở đây là 3→1.
- C: 3 được thăm lần đầu từ 2, không phải từ 1.
- D: 1 là tổ tiên của 3 nên hai đỉnh có quan hệ.

Slide: W10 s5–6, 34–37

</details>

**Câu 3** (Trung bình). Dấu hiệu nào cho biết đồ thị có hướng chứa chu trình?

- A. Số cạnh lớn hơn số đỉnh
- B. DFS gặp cạnh xuôi
- C. DFS gặp cạnh vòng
- D. DFS gặp cạnh ngược

<details><summary>Đáp án</summary>

**D**. Cạnh ngược nối con cháu về tổ tiên còn đang mở, khép kín một chu trình.

- A: Đồ thị có hướng không chu trình vẫn có thể có tới n(n−1)/2 cạnh.
- B: Cạnh xuôi đi cùng chiều với đường trên cây, không tạo chu trình.
- C: Cạnh vòng nối tới nhánh đã đóng, không khép kín đường đi.

Slide: W10 s5–6, 34–37

</details>

**Câu 4** (Trung bình). Với danh sách kề, DFS toàn bộ đồ thị tốn bao nhiêu thời gian?

- A. O(|E| log |V|)
- B. O(|V| · |E|)
- C. O(|V| + |E|)
- D. O(|V|²)

<details><summary>Đáp án</summary>

**C**. Mỗi đỉnh thăm một lần, mỗi cạnh xét một hoặc hai lần.

- A: Hệ số log chỉ xuất hiện khi dùng hàng đợi ưu tiên hoặc sắp xếp.
- B: Không có lý do xét lại toàn bộ cạnh cho mỗi đỉnh.
- D: Là chi phí khi dùng ma trận kề.

Slide: W10 s5–6, 34–37

</details>

## Cạnh cầu

**Câu 5** (Dễ). Cạnh cây `(u, v)` với `u` là cha của `v` là cầu khi nào?

- A. `Low[v] > Num[u]`
- B. `Low[v] < Num[u]`
- C. `Low[u] > Num[v]`
- D. `Low[v] >= Num[u]`

<details><summary>Đáp án</summary>

**A**. Từ cây con của v không có đường nào khác quay về u hoặc cao hơn.

- B: Cây con của v còn đi lên được đỉnh cao hơn u nên cạnh này nằm trên một chu trình.
- C: Đảo vai trò của cha và con.
- D: Đây là điều kiện của đỉnh khớp; khi bằng nhau vẫn còn đường khác về u.

Slide: W10 s39–42

</details>

**Câu 6** (Trung bình). Đồ thị có hai cạnh song song nối 1 và 2. Bỏ qua cha bằng `if (v == parent) continue;` sẽ gây lỗi gì?

- A. Bỏ sót mọi cầu của đồ thị
- B. Không có lỗi
- C. Lặp vô hạn
- D. Báo nhầm (1, 2) là cầu

<details><summary>Đáp án</summary>

**D**. Cả hai cạnh đều bị bỏ qua; đúng ra chỉ được bỏ qua đúng cạnh vừa đi, theo mã cạnh.

- A: Các cầu khác vẫn được tìm đúng.
- B: Khi còn một cạnh song song, bỏ một cạnh thì đồ thị vẫn liên thông nên không phải cầu.
- C: Mảng Num ngăn việc thăm lại.

Slide: W10 s39–42

</details>

**Câu 7** (Trung bình). Đồ thị vô hướng: `1-2, 2-3, 3-1, 3-4, 4-5`. Có bao nhiêu cầu?

- A. 0
- B. 1
- C. 2
- D. 5

<details><summary>Đáp án</summary>

**C**. Các cạnh 3-4 và 4-5; ba cạnh còn lại nằm trên chu trình.

- A: Bỏ cạnh 4-5 làm đỉnh 5 bị tách ra.
- B: Còn thiếu một trong hai cạnh ở nhánh 3-4-5.
- D: Cạnh nằm trên chu trình 1-2-3 không phải cầu.

Slide: W10 s39–42

</details>

## Đỉnh khớp

**Câu 8** (Dễ). Gốc của cây DFS là đỉnh khớp khi nào?

- A. Khi có một con `v` với `Low[v] >= Num[gốc]`
- B. Khi có từ hai con trở lên trên cây DFS
- C. Không bao giờ
- D. Khi bậc của gốc từ hai trở lên

<details><summary>Đáp án</summary>

**B**. Hai cây con không có cạnh nối nhau nên bỏ gốc sẽ tách chúng.

- A: Điều kiện này luôn đúng với gốc nên không dùng được.
- C: Đỉnh giữa của đường đi 1-2-3 nếu chọn làm gốc vẫn là khớp.
- D: Trên một chu trình, gốc có bậc 2 nhưng chỉ có một con và không phải khớp.

Slide: W10 s43–45

</details>

**Câu 9** (Trung bình). Đồ thị `1-2, 2-3, 3-1, 3-4, 4-5, 5-3`. Đỉnh khớp và cầu của đồ thị là gì?

- A. Đỉnh khớp là 3, không có cầu
- B. Không có đỉnh khớp, không có cầu
- C. Đỉnh khớp là 3, cầu là 3-4
- D. Đỉnh khớp là 1 và 3, không có cầu

<details><summary>Đáp án</summary>

**A**. Hai tam giác chung đỉnh 3: bỏ 3 thì tách đôi, nhưng mọi cạnh đều nằm trên chu trình.

- B: Bỏ 3 thì {1, 2} và {4, 5} không còn liên thông.
- C: Bỏ 3-4 thì 4 vẫn nối với 3 qua 5.
- D: Bỏ 1 thì 2 vẫn nối với 3.

Slide: W10 s43–45

</details>

**Câu 10** (Trung bình). Khi tìm đỉnh khớp, gặp đỉnh `w` đã thăm (cạnh ngược từ `v`), phải cập nhật thế nào?

- A. `Low[w] = min(Low[w], Num[v])`
- B. `Low[v] = min(Low[v], Num[w])`
- C. `Num[v] = Num[w]`
- D. `Low[v] = min(Low[v], Low[w])`

<details><summary>Đáp án</summary>

**B**. Low chỉ cho phép đi qua một cạnh ngược.

- A: Cập nhật sai đỉnh.
- C: Num là thứ tự thăm, không được đổi.
- D: Đi quá một cạnh ngược, có thể vượt qua đỉnh khớp w và bỏ sót khớp.

Slide: W10 s43–45

</details>

## Thành phần liên thông mạnh (Tarjan)

**Câu 11** (Dễ). Trong thuật toán Tarjan, đỉnh `u` là gốc của một thành phần liên thông mạnh khi nào?

- A. `Num[u] == Low[u]`
- B. `Num[u] == 1`
- C. `Low[u] < Num[u]`
- D. `u` không có cạnh ra

<details><summary>Đáp án</summary>

**A**. Từ cây con của u không thể quay lên đỉnh cao hơn u.

- B: Chỉ là đỉnh thăm đầu tiên.
- C: u còn đi lên được tổ tiên nên thuộc thành phần của tổ tiên.
- D: Đỉnh có cạnh ra vẫn có thể là gốc.

Slide: W10 s46–49

</details>

**Câu 12** (Trung bình). Đồ thị `1→2, 1→3, 3→2`. Nếu quên kiểm tra `v` còn trong ngăn xếp thì kết quả là gì?

- A. Vẫn đúng: 3 thành phần
- B. Chương trình lặp vô hạn
- C. Gộp cả ba đỉnh thành một thành phần
- D. Gộp nhầm 1 và 3 vào một thành phần

<details><summary>Đáp án</summary>

**D**. Low[3] nhận Num[2] = 2 < Num[3] = 3 nên 3 không được nhận là gốc và bị lấy ra cùng 1.

- A: Đúng chỉ khi có kiểm tra inStack.
- B: Mỗi đỉnh vẫn chỉ được thăm một lần.
- C: Đỉnh 2 đã được tách riêng trước khi thăm 3.

Slide: W10 s46–49

</details>

**Câu 13** (Trung bình). Đồ thị có hướng `1→2, 2→3, 3→1, 3→4, 4→5, 5→4`. Có bao nhiêu thành phần liên thông mạnh?

- A. 5
- B. 1
- C. 2
- D. 3

<details><summary>Đáp án</summary>

**C**. {1, 2, 3} và {4, 5}.

- A: Có hai chu trình nên các đỉnh trên chu trình được gộp lại.
- B: Từ 4 không quay lại được 3.
- D: 4 và 5 đi tới nhau nên cùng một thành phần.

Slide: W10 s46–49

</details>

## Đường đi dài nhất trên cây

**Câu 14** (Dễ). Thuật toán tìm đường đi dài nhất trên cây (trọng số không âm) gồm những bước nào?

- A. DFS từ mỗi đỉnh rồi lấy lớn nhất
- B. Tìm hai lá có số thứ tự lớn nhất
- C. DFS từ đỉnh bất kỳ tìm đỉnh xa nhất `x`, rồi DFS từ `x` tìm đỉnh xa nhất `y`
- D. DFS một lần từ gốc rồi lấy khoảng cách lớn nhất

<details><summary>Đáp án</summary>

**C**. Đường x–y là đường dài nhất; tổng O(|V|).

- A: Đúng nhưng tốn O(|V|²).
- B: Số thứ tự không liên quan khoảng cách.
- D: Đường dài nhất có thể không đi qua gốc theo kiểu một nhánh.

Slide: W11 s5–7

</details>

**Câu 15** (Trung bình). Cây có cạnh `(1,2,3), (2,3,4), (2,4,5), (4,5,1)` dạng (u, v, trọng số). Độ dài đường đi dài nhất là bao nhiêu?

- A. 13
- B. 8
- C. 9
- D. 10

<details><summary>Đáp án</summary>

**D**. Đường 3–2–4–5: 4 + 5 + 1 = 10.

- A: Là tổng mọi cạnh, không nằm trên một đường.
- B: Là đường 1–2–4.
- C: Là đường 1–2–4–5 (3 + 5 + 1) hoặc 3–2–4 (4 + 5).

Slide: W11 s5–7

</details>

## Tổng đường đi trên cây (đổi gốc)

**Câu 16** (Dễ). `DFS1` tính `N(u)` và `d(u)`. Công thức cập nhật từ con `v` với cạnh trọng số `w` là gì?

- A. `d(u) = max(d(u), d(v) + w)`
- B. `d(u) += d(v) + N(v) × w`
- C. `d(u) += d(v) × w`
- D. `d(u) += d(v) + w`

<details><summary>Đáp án</summary>

**B**. Mỗi trong N(v) đỉnh của cây con v phải đi thêm cạnh w để tới u.

- A: Đây là tính độ sâu lớn nhất, không phải tổng.
- C: Không có ý nghĩa khoảng cách.
- D: Chỉ tính cạnh w một lần thay vì cho mọi đỉnh của cây con.

Slide: W11 s8–13

</details>

**Câu 17** (Trung bình). Khi chuyển gốc từ `u` sang con `v` qua cạnh `w`, với `n` đỉnh, tổng đường đi thay đổi thế nào?

- A. `f(v) = f(u) + (n − 2·N(v)) × w`
- B. `f(v) = f(u) − N(v) × w`
- C. `f(v) = f(u) + w`
- D. `f(v) = f(u) + n × w`

<details><summary>Đáp án</summary>

**A**. N(v) đỉnh gần thêm w, còn n − N(v) đỉnh xa thêm w.

- B: Bỏ qua các đỉnh bị xa hơn.
- C: Chỉ đúng khi chênh lệch số đỉnh hai phía bằng 1.
- D: Bỏ qua các đỉnh được lại gần hơn.

Slide: W11 s8–13

</details>

**Câu 18** (Trung bình). Cây hình sao gồm tâm 1 nối với 2, 3, 4, 5, mọi cạnh có trọng số 1. `f(1)` và `f(2)` là bao nhiêu?

- A. 5 và 7
- B. 4 và 7
- C. 4 và 8
- D. 4 và 4

<details><summary>Đáp án</summary>

**B**. f(1) = 4 × 1; f(2) = 1 + 3 × 2 = 7 (hoặc 4 + (5 − 2) × 1).

- A: Có 4 đỉnh khác tâm nên f(1) = 4.
- C: Đỉnh 2 cách tâm 1, chỉ ba lá còn lại cách 2.
- D: Đỉnh 2 phải đi qua tâm để đến các lá khác.

Slide: W11 s8–13

</details>

## BFS, DSU, Kruskal, Dijkstra (bổ trợ)

**Câu 19** (Dễ). Cần tìm đường đi ít cạnh nhất từ một đỉnh trên đồ thị không trọng số. Nên dùng gì?

- A. Kruskal
- B. DFS
- C. BFS
- D. Tarjan

<details><summary>Đáp án</summary>

**C**. Thăm theo từng mức khoảng cách nên lần đầu tới đỉnh là đường ít cạnh nhất.

- A: Dùng để tìm cây khung nhỏ nhất.
- B: Đường DFS tìm được không chắc ngắn nhất.
- D: Dùng để tìm thành phần liên thông mạnh.

Slide: W1 s6; W6 s5

</details>

**Câu 20** (Trung bình). Dijkstra có thể sai khi nào?

- A. Khi đồ thị có hướng
- B. Khi có cạnh trọng số 0
- C. Khi đồ thị có chu trình
- D. Khi có cạnh trọng số âm

<details><summary>Đáp án</summary>

**D**. Đỉnh đã chốt có thể còn được cải thiện qua cạnh âm, trái với giả thiết của thuật toán.

- A: Dùng được cho cả đồ thị có hướng.
- B: Trọng số 0 vẫn là không âm.
- C: Chu trình trọng số không âm không ảnh hưởng.

Slide: W1 s6; W6 s5

</details>

**Câu 21** (Trung bình). Kruskal xét các cạnh theo thứ tự nào và bỏ qua cạnh khi nào?

- A. Trọng số tăng dần; bỏ qua khi hai đầu đã cùng tập trong DSU
- B. Thứ tự bất kỳ; bỏ qua cạnh có trọng số lớn hơn trung bình
- C. Trọng số giảm dần; bỏ qua khi hai đầu đã cùng tập
- D. Trọng số tăng dần; bỏ qua khi hai đầu khác tập

<details><summary>Đáp án</summary>

**A**. Thêm cạnh như vậy sẽ tạo chu trình.

- B: Không có quy tắc như vậy.
- C: Cách này cho cây khung lớn nhất.
- D: Ngược lại: khác tập thì phải lấy.

Slide: W1 s6; W6 s5

</details>

**Câu 22** (Trung bình). Đoạn mã sau in ra gì?
```cpp
vector<int> p = {0, 1, 2, 3, 4, 5};
function<int(int)> find = [&](int x) { return p[x] == x ? x : p[x] = find(p[x]); };
auto unite = [&](int a, int b) { p[find(a)] = find(b); };
unite(1, 2); unite(3, 4); unite(2, 3);
int c = 0;
for (int i = 1; i <= 5; i++) if (find(i) == i) c++;
cout << c;
```

- A. 1
- B. 5
- C. 3
- D. 2

<details><summary>Đáp án</summary>

**D**. Hai tập: {1, 2, 3, 4} và {5}.

- A: Đỉnh 5 chưa được gộp với ai.
- B: Ban đầu có 5 tập, mỗi lần gộp hai tập khác nhau giảm 1.
- C: Sau unite(2, 3), hai tập {1, 2} và {3, 4} đã nhập làm một.

Slide: W1 s6; W6 s5

</details>
