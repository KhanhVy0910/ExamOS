# Chương 7: Thuật toán Xử lý xâu (String Matching)


---

## 1. Tổng quan & Mục tiêu học

Cho **văn bản** $T$ độ dài $N$ và **xâu mẫu** $P$ độ dài $M$ ($M \le N$) trên bảng chữ cái $\Sigma$. Bài toán **so khớp xâu (*string matching*)** yêu cầu tìm tất cả (hoặc đếm số lần) vị trí xuất hiện của $P$ trong $T$ (bao gồm cả các lần xuất hiện **chồng lấn**).

Chương 7 trình bày 3 thuật toán cải tiến từ cách duyệt ngây thơ $O(NM)$:

1. **Boyer–Moore** (quy tắc ký tự tồi — *bad-character rule*): đối sánh từ **phải sang trái** để nhảy cóc nhiều ký tự.
2. **Rabin–Karp** (*rolling hash*): quy xâu thành số nguyên theo lược đồ Horner + modulo $Q$.
3. **Knuth–Morris–Pratt (KMP)**: dùng mảng hàm tiền tố $\pi[q]$ để **luôn đạt $O(N + M)$** trong mọi trường hợp!

**Mục tiêu sau khi học xong:**
- So sánh được ưu/nhược điểm, hướng duyệt, độ phức tạp trung bình và xấu nhất của cả 3 thuật toán.
- Hiểu vì sao phải khởi tạo `last[c] = -1` trong Boyer–Moore, xử lý số âm khi trừ modulo trong Rabin–Karp, và gán `q = pi[q]` (thay vì `0`) khi khớp trong KMP.
- Tự tính tay mảng $\pi[1..M]$, chứng minh được KMP chạy $O(N + M)$ bằng phân tích khấu hao (*amortized*), và cài đặt C++ chuẩn không lỗi biên.

---

## 2. Lý thuyết cốt lõi & Giải thích trực quan

### 2.1. Bảng so sánh tổng quan 3 thuật toán

| Thuật toán | Hướng trượt mẫu | Hướng đối sánh | Tiền xử lý | Thời gian tìm kiếm | Bộ nhớ | Khi nào nên dùng? |
| --- | :---: | :---: | :---: | :---: | :---: | --- |
| **Brute Force** | Trái → phải | Trái → phải | Không | $O(NM)$ | $O(1)$ | Chỉ khi $N, M$ rất nhỏ |
| **Boyer–Moore** (bad-char) | Trái → phải | **Phải → trái** | `last[c]`: $O(M + |\Sigma|)$ | Thực tế nhanh dưới tuyến tính; xấu nhất **$O(NM)$** | $O(|\Sigma|)$ | Văn bản tự nhiên, bảng chữ cái lớn (`|Σ|` lớn) |
| **Rabin–Karp** | Trái → phải | Băm trượt (*rolling hash*) | Hash $P, T[0..M-1]$: $O(M)$ | TB **$O(N + M)$**; xấu nhất **$O(NM)$** | $O(1)$ | Tìm **nhiều mẫu** cùng độ dài, hoặc kiểm tra trùng lặp xâu con |
| **KMP** | Trái → phải | **Trái → phải** | Mảng $\pi$: $O(M)$ | **Luôn đảm bảo $O(N + M)$** | $O(M)$ | **An toàn nhất khi thi**, không bao giờ bị test anti-hash / xấu nhất! |

### 2.2. Thuật toán Boyer–Moore — Quy tắc ký tự tồi (*Bad-Character Rule*, W14 s5–s15)

- **Ý tưởng**: Đặt mẫu $P$ trùng với $T[s..s+M-1]$, so sánh từ **cuối mẫu về đầu mẫu** (`j = M - 1` giảm về `0`).
- **Tiền xử lý**: Tính mảng `last[x]` là **chỉ số bên phải nhất** của ký tự `x` trong $P$ (0-based: $0 \dots M-1$). Nếu `x` **không xuất hiện** trong $P$, đặt **`last[x] = -1`**.
- **Quy tắc dịch khi không khớp tại `j`** với ký tự tồi `x = T[s + j]` ($\ne P[j]$):
  $$s \leftarrow s + \max\{j - \text{last}[x],\ 1\}$$
  - *Trực giác*: Ta kéo lần xuất hiện phải nhất của `x` trong $P$ thẳng hàng với `T[s + j]`!
    - Nếu `x` không có trong $P$ (`last[x] = -1`), ta nhảy qua hẳn `T[s + j]` (`j - (-1) = j + 1` bước!).
    - Nếu `last[x] > j` (tức `x` nằm bên phải vị trí lỗi `j`), `j - last[x]` bị âm nên `max(..., 1)` buộc dịch tối thiểu **`1`** bước để thuật toán luôn tiến tới!
- **Khi khớp hoàn toàn (`j == -1`)**: tăng đếm `cnt++`, ghi nhận vị trí `s`, rồi dịch `s += 1` (để không bỏ sót các lần xuất hiện chồng lấn).

### 2.3. Thuật toán Rabin–Karp — Băm trượt (*Rolling Hash*, W14 s16–s18)

- **Ý tưởng**: Coi mỗi xâu độ dài $M$ như một số nguyên trong hệ cơ số $d$ (ví dụ $d = 256$ cho ASCII, hoặc $d = 31 / 131$ cho chữ cái thường), lấy dư modulo số nguyên tố lớn $Q$ (ví dụ $Q = 10^9 + 7$) để tránh tràn số:
  $$\text{hash}(P) = \Big(P[0]\cdot d^{M-1} + P[1]\cdot d^{M-2} + \dots + P[M-1]\cdot d^0\Big) \bmod Q$$
- **Rolling hash (lược đồ Horner) cập nhật trong $O(1)$**:
  Đặt $e = d^{M-1} \bmod Q$. Khi trượt cửa sổ từ `s` sang `s + 1` (với `s < N - M`):
  $$T_{s+1} = \Big(\big((T_s - T[s]\cdot e) \bmod Q + Q\big) \cdot d + T[s+M]\Big) \bmod Q$$
- **Xử lý va chạm (*spurious hit*)**:
  - `codeP != codeT` $\implies$ **chắc chắn** hai xâu khác nhau (bỏ qua ngay trong $O(1)$).
  - `codeP == codeT` $\implies$ **bắt buộc đối sánh từng ký tự** `P[0..M-1]` với `T[s..s+M-1]` để loại trừ va chạm giả (2 xâu khác nhau có cùng số dư modulo $Q$)!

### 2.4. Thuật toán Knuth–Morris–Pratt (KMP, W14 s19–s47)

- **Ý tưởng cốt lõi**: Khi so khớp từ trái sang phải, giả sử đã khớp được `q` ký tự (`P[1..q] == T[i-q..i-1]`) rồi bị lệch ở ký tự kế tiếp (`P[q+1] != T[i]`). Ta **không bao giờ lùi con trỏ `i` trên văn bản `T`**! Thay vào đó, ta hỏi: *"Đoạn tiền tố dài nhất của `P` vẫn khớp với hậu tố ngay trước `T[i]` là gì?"* — câu trả lời nằm sẵn trong mảng $\pi[q]$!
- **Định nghĩa hàm tiền tố (*Prefix function*) $\pi[q]$** (1-based, $q = 1 \dots M$):
  $$\pi[q] = \max\{ k \in [0, q-1] \mid P[1..k] = P[q-k+1..q] \}$$
  Tức là độ dài **tiền tố dài nhất cũng đồng thời là hậu tố ngặt** (*proper prefix = suffix*, không tính chính cả xâu $P[1..q]$) của $P[1..q]$.
- **Vì sao `k = pi[k]` liệt kê đủ mọi border ứng viên?**
  Nếu $P[1..k]$ là border của $P[1..q]$, thì mọi border ngắn hơn của $P[1..q]$ **bắt buộc** cũng là border của $P[1..k]$! Do đó nhảy lùi `k = pi[k]` quét **chính xác theo thứ tự giảm dần độ dài** toàn bộ các ứng viên hợp lệ.
- **Chứng minh độ phức tạp $O(N + M)$ bằng phân tích khấu hao (*Amortized*)**:
  - Trong `kmp(P, T)`: vòng `for i = 1..N` chạy đúng $N$ lần. Mỗi lần lặp, `q` **tăng tối đa 1** (ở lệnh `q = q + 1`). Do đó tổng lượng tăng của `q` trên toàn bộ thuật toán $\le N$.
  - Mỗi lần thực hiện thân vòng `while` (`q = pi[q]`), vì $\pi[q] < q$ nên `q` **giảm ít nhất 1**, nhưng `q` luôn $\ge 0$!
  - Vì vậy tổng số lần lặp của `while` (gộp qua cả $N$ bước!) **không thể vượt quá $N$**. Suy ra tổng thời gian tìm kiếm là $O(N)$.
  - Tương tự cho `computePI(P)` với biến `k` và $M$ bước $\implies O(M)$.
  - **Tổng cộng**: **$O(N + M)$** trong **mọi** trường hợp!

---

## 3. Các bước thực hiện & Mã giả / Code C++ mẫu sạch

### 3.1. Boyer–Moore (bad-character rule, bản sửa lỗi `last[c] = -1`)

```cpp
#include <bits/stdc++.h>
using namespace std;

vector<int> boyerMoore(const string& P, const string& T) {
    vector<int> pos;
    int M = (int)P.size(), N = (int)T.size();
    if (M == 0 || M > N) return pos;

    // 1. Khởi tạo last[c] = -1 (KHÔNG dùng 0!)
    int last[256];
    fill(last, last + 256, -1);
    for (int i = 0; i < M; i++) {
        last[(unsigned char)P[i]] = i; // ghi đè để lấy vị trí phải nhất
    }

    // 2. Trượt trái -> phải, đối sánh phải -> trái
    int s = 0;
    while (s <= N - M) {
        int j = M - 1;
        while (j >= 0 && T[s + j] == P[j]) j--;
        if (j == -1) {
            pos.push_back(s); // khớp tại vị trí 0-based s
            s += 1;           // dịch 1 để bắt cả các mẫu chồng lấn
        } else {
            int k = last[(unsigned char)T[s + j]];
            s += max(j - k, 1);
        }
    }
    return pos;
}
```

### 3.2. Rabin–Karp (an toàn tràn số, modulo âm và biên mảng)

```cpp
#include <bits/stdc++.h>
using namespace std;

vector<int> rabinKarp(const string& P, const string& T, long long d = 256, long long Q = 1000000007LL) {
    vector<int> pos;
    int M = (int)P.size(), N = (int)T.size();
    if (M == 0 || M > N) return pos;

    // 1. Tính e = d^(M-1) % Q (lấy dư ngay trong vòng lặp tránh tràn!)
    long long e = 1;
    for (int i = 0; i < M - 1; i++) e = (e * d) % Q;

    // 2. Tính hash ban đầu cho P và cửa sổ đầu T[0..M-1]
    long long codeP = 0, codeT = 0;
    for (int i = 0; i < M; i++) {
        codeP = (codeP * d + (unsigned char)P[i]) % Q;
        codeT = (codeT * d + (unsigned char)T[i]) % Q;
    }

    // 3. Trượt cửa sổ
    for (int s = 0; s <= N - M; s++) {
        if (codeP == codeT) {
            // Bắt buộc đối sánh từng ký tự để loại trừ va chạm giả (spurious hit)
            bool ok = true;
            for (int j = 0; j < M; j++) {
                if (P[j] != T[s + j]) { ok = false; break; }
            }
            if (ok) pos.push_back(s);
        }
        // Chỉ cập nhật rolling hash khi chưa ở cửa sổ cuối (tránh truy cập T[N]!)
        if (s < N - M) {
            long long lead = ((unsigned char)T[s] * e) % Q;
            codeT = (codeT - lead + Q) % Q; // +Q để tránh số âm trong C++
            codeT = (codeT * d + (unsigned char)T[s + M]) % Q;
        }
    }
    return pos;
}
```

### 3.3. Knuth–Morris–Pratt — KMP (1-based chuẩn slide, luôn $O(N + M)$)

```cpp
#include <bits/stdc++.h>
using namespace std;

vector<int> computePi(const string& P1) { // P1 có ký tự giả ở index 0, độ dài thực M = P1.size() - 1
    int M = (int)P1.size() - 1;
    vector<int> pi(M + 1, 0);
    int k = 0;
    for (int q = 2; q <= M; q++) {
        while (k > 0 && P1[k + 1] != P1[q]) k = pi[k];
        if (P1[k + 1] == P1[q]) k++;
        pi[q] = k;
    }
    return pi;
}

// Trả về danh sách vị trí bắt đầu 1-based của P trong T
vector<int> kmpSearch(const string& P, const string& T) {
    vector<int> pos;
    int M = (int)P.size(), N = (int)T.size();
    if (M == 0 || M > N) return pos;

    string P1 = "#" + P, T1 = "#" + T;
    vector<int> pi = computePi(P1);

    int q = 0;
    for (int i = 1; i <= N; i++) {
        while (q > 0 && P1[q + 1] != T1[i]) q = pi[q];
        if (P1[q + 1] == T1[i]) q++;
        if (q == M) {
            pos.push_back(i - M + 1);
            q = pi[q]; // QUAN TRỌNG: không gán q = 0 để không bỏ sót mẫu chồng lấn!
        }
    }
    return pos;
}
```

---

## 4. Ví dụ minh họa chạy tay từng bước

### Ví dụ A: Boyer–Moore trên xâu của slide W14 s5–s14

- Slide chỉ hiện 12 ký tự đầu `abacbacacbac` (hình bị cắt ở mép phải). Ví dụ này nối thêm `acba` để có đủ ba lần khớp; 6 vị trí trượt đầu (`s = 0, 2, 3, 5, 7, 8`) trùng với hình ở s14.
- `T = "abacbacacbacacba"` (`N = 16`, 0-based `0..15`), `P = "acba"` (`M = 4`, 0-based `0..3`).
- Tiền xử lý `last`: `last['a'] = 3`, `last['b'] = 2`, `last['c'] = 1`, mọi ký tự khác `= -1`.

| `s` | Cửa sổ `T[s..s+3]` | So khớp phải → trái (`j`) | Ký tự tồi `x = T[s+j]` | `last[x]` | Bước dịch `max(j - last[x], 1)` | Ghi chú |
| :---: | :---: | --- | :---: | :---: | :---: | --- |
| `0` | `abac` | `j=3`: `'c' != 'a'` | `'c'` | `1` | `max(3-1, 1) = 2` | → `s = 2` |
| **`2`** | **`acba`** | `j=3,2,1,0` khớp hết (`j=-1`) | — | — | `+1` | **KHỚP #1 tại `s = 2`** |
| `3` | `cbac` | `j=3`: `'c' != 'a'` | `'c'` | `1` | `max(3-1, 1) = 2` | → `s = 5` |
| `5` | `acac` | `j=3`: `'c' != 'a'` | `'c'` | `1` | `max(3-1, 1) = 2` | → `s = 7` |
| **`7`** | **`acba`** | `j=3,2,1,0` khớp hết (`j=-1`) | — | — | `+1` | **KHỚP #2 tại `s = 7`** |
| `8` | `cbac` | `j=3`: `'c' != 'a'` | `'c'` | `1` | `max(3-1, 1) = 2` | → `s = 10` |
| `10` | `acac` | `j=3`: `'c' != 'a'` | `'c'` | `1` | `max(3-1, 1) = 2` | → `s = 12` |
| **`12`** | **`acba`** | `j=3,2,1,0` khớp hết (`j=-1`) | — | — | `+1` | **KHỚP #3 tại `s = 12`**, dừng! |

- **Kết quả**: Tìm thấy **3 lần** tại `s = 2, 7, 12` (0-based).

### Ví dụ B: Rabin–Karp minh họa Rolling Hash & va chạm giả (*Spurious Hit*)

Dùng hệ cơ số chữ số **`d = 10`**, modulo **`Q = 13`**, `T = "31415926535"`, `P = "26"` (`M = 2`):
- `e = 10^(2-1) mod 13 = 10`.
- `codeP = 26 mod 13 = 0`.

| `s` | Cửa sổ `T[s..s+1]` | Cách tính rolling hash `codeT` | `codeT` | `codeT == codeP`? | Kiểm tra từng ký tự |
| :---: | :---: | --- | :---: | :---: | --- |
| `0` | `"31"` | `31 mod 13` | `5` | Không | — |
| `1` | `"14"` | `((5 - 3·10 + 130)·10 + 4) mod 13` (`= 14 mod 13`) | `1` | Không | — |
| `2` | `"41"` | `((1 - 1·10 + 130)·10 + 1) mod 13` | `2` | Không | — |
| `3` | `"15"` | `((2 - 4·10 + 130)·10 + 5) mod 13` | `2` | Không | — |
| `4` | `"59"` | `((2 - 1·10 + 130)·10 + 9) mod 13` | `7` | Không | — |
| `5` | `"92"` | `((7 - 5·10 + 130)·10 + 2) mod 13` | `1` | Không | — |
| **`6`** | **`"26"`** | `((1 - 9·10 + 130)·10 + 6) mod 13` | **`0`** | **Có!** | `"26" == "26"` → **KHỚP tại `s = 6`!** |
| `7` | `"65"` | `((0 - 2·10 + 130)·10 + 5) mod 13` | **`0`** | **Có!** | `"65" != "26"` → **Va chạm giả (bỏ qua!)** |
| `8` | `"53"` | `((0 - 6·10 + 130)·10 + 3) mod 13` | `1` | Không | — |
| `9` | `"35"` | `((1 - 5·10 + 130)·10 + 5) mod 13` | `9` | Không | — |

### Ví dụ C: KMP — Tính `pi[]` cho `P = "abababca"` (slide W14 s21–22) & chạy trên `T = "ababababca"`

**Bước 1: Tính `computePi("abababca")` (1-based):**

| `q` | `P[q]` | `k` đầu bước | Vòng `while (k>0 && P[k+1]!=P[q])` | `P[k+1] == P[q]`? | `k` sau (`= pi[q]`) | Giải thích tiền tố = hậu tố |
| :---: | :---: | :---: | --- | :---: | :---: | --- |
| 1 | `a` | — | — | — | **`0`** | Cơ sở |
| 2 | `b` | `0` | — | `P[1]='a' != 'b'` | **`0`** | `""` |
| 3 | `a` | `0` | — | `P[1]='a' == 'a'` | **`1`** | `"a"` |
| 4 | `b` | `1` | — | `P[2]='b' == 'b'` | **`2`** | `"ab"` |
| 5 | `a` | `2` | — | `P[3]='a' == 'a'` | **`3`** | `"aba"` |
| 6 | `b` | `3` | — | `P[4]='b' == 'b'` | **`4`** | `"abab"` |
| 7 | `c` | `4` | `P[5]='a'!='c' → k=pi[4]=2` · `P[3]='a'!='c' → k=pi[2]=0` | `P[1]='a' != 'c'` | **`0`** | `""` |
| 8 | `a` | `0` | — | `P[1]='a' == 'a'` | **`1`** | `"a"` |

Mảng kết quả: **`pi = [0, 0, 1, 2, 3, 4, 0, 1]`**.

**Bước 2: Chạy `kmpSearch` với `T = "ababababca"` (`N = 10`, `M = 8`):**

| `i` | `T[i]` | `q` trước | Nhảy `q = pi[q]` khi lệch | `P[q+1] == T[i]`? | `q` sau | Hành động |
| :---: | :---: | :---: | --- | :---: | :---: | --- |
| 1 | `a` | 0 | — | `'a'=='a'` | 1 | — |
| 2 | `b` | 1 | — | `'b'=='b'` | 2 | — |
| 3 | `a` | 2 | — | `'a'=='a'` | 3 | — |
| 4 | `b` | 3 | — | `'b'=='b'` | 4 | — |
| 5 | `a` | 4 | — | `'a'=='a'` | 5 | — |
| 6 | `b` | 5 | — | `'b'=='b'` | 6 | — |
| **7** | **`a`** | 6 | `P[7]='c'!='a' → q=pi[6]=4` | `P[5]='a'=='a'` | **5** | Không phải lùi `i`! |
| 8 | `b` | 5 | — | `P[6]='b'=='b'` | 6 | — |
| 9 | `c` | 6 | — | `P[7]='c'=='c'` | 7 | — |
| **10** | **`a`** | 7 | — | `P[8]='a'=='a'` | **8 == M** | **KHỚP tại `10-8+1 = 3`**, đặt `q = pi[8] = 1` |

*(Minh họa chồng lấn: tìm `P = "aa"` trong `T = "aaa"` → `pi = [0, 1]`. Tại `i = 2`, `q = 2` báo khớp ở vị trí `1`, gán **`q = pi[2] = 1`**. Sang `i = 3`, `P[2] = 'a' == T[3]` → `q = 2` báo khớp ở vị trí `2`! Nếu gán `q = 0` sẽ mất lần khớp thứ 2!)*

---

## 5. Độ phức tạp thời gian & bộ nhớ

| Thuật toán | Tiền xử lý | Tìm kiếm (TB) | Tìm kiếm (Xấu nhất) | Bộ nhớ |
| --- | :---: | :---: | :---: | :---: |
| **Boyer–Moore (bad-char)** | $O(M + |\Sigma|)$ | Thực tế nhanh ($\approx O(N/M)$) | $O(NM)$ (vd: `P="baaa"`, `T="aaa...a"`) | $O(|\Sigma|)$ |
| **Rabin–Karp** | $O(M)$ | $O(N + M)$ | $O(NM)$ (nếu mọi cửa sổ đều va chạm hash) | $O(1)$ |
| **KMP** | $O(M)$ | **$O(N + M)$** | **$O(N + M)$** | $O(M)$ |

---

## 6. Trường hợp đặc biệt & Lỗi thường gặp khi thi/code

1. **Quên ép kiểu `unsigned char`** khi dùng ký tự làm chỉ số mảng `last[P[i]]` trong C++: nếu xâu chứa ký tự có mã $\ge 128$, `char` có dấu sẽ âm gây **lỗi truy cập mảng ngoài biên (Segmentation Fault)**.
2. **Dịch `0` hoặc dịch âm trong Boyer–Moore**: Khi `last[T[s+j]] > j`, `j - last[...] < 0` → phải có `max(j - k, 1)` để không bị lặp vô hạn!
3. **Boyer–Moore khởi tạo `last[c] = 0`**: Không phân biệt được ký tự **không tồn tại** trong `P` với ký tự nằm ở **chỉ số `0`** → luôn khởi tạo **`-1`**.
4. **Rabin–Karp bị số âm khi trừ modulo**: Trong C++, `(-5) % 13 == -5` chứ KHÔNG phải `8`! Luôn viết `(codeT - lead + Q) % Q` (hoặc `((codeT - lead) % Q + Q) % Q`).
5. **Rabin–Karp tràn số `e = d^(M-1)` hoặc `lead = T[s] * e`**: Phải lấy `% Q` ngay trong từng bước nhân, và dùng `long long` (lưu ý nếu $Q > 3\cdot 10^9$ thì tích `a * b` có thể tràn `long long`!).
6. **Rabin–Karp đọc lố `T[s + M]` ở vòng cuối**: Chỉ cập nhật rolling hash khi `s < N - M`.
7. **KMP gán `q = 0` khi `q == M`**: Bỏ sót mọi lần xuất hiện chồng lấn (`"aa"` trong `"aaa"` ra 1 thay vì 2) → luôn gán **`q = pi[q]`**!
8. **Nhầm lẫn 0-based và 1-based trong KMP**: Code slide dùng 1-based (thêm ký tự giả `#` ở đầu xâu). Nếu dùng 0-based phải cẩn thận đổi toàn bộ `P[k+1]` thành `P[k]`.

---

## 7. ⚠️ Cảnh báo lỗi trong slide gốc

> [!WARNING]
> **Toàn bộ lỗi in ấn / giả mã phát hiện trong W14 (`week14-chap7-string-algorithms.pdf`)**:
> - **W14 s15 (`computeLast` của Boyer–Moore)**:
>   - s8–s9 đánh chỉ số từ **1** (`Last[a] = 4, Last[b] = 3, Last[c] = 2`, `j = 4`), nên dùng `0` cho "không xuất hiện" là hợp lệ. Nhưng mã ở s15 lại đánh chỉ số từ **0** mà vẫn khởi tạo `last[c] = 0` và kiểm tra `if last[p[i]] = 0` → **lỗi logic** vì không phân biệt được ký tự nằm tại **chỉ số `0`** với ký tự **không có trong mẫu `P`**! **Đúng**: khởi tạo **`last[c] = -1`** và kiểm tra `== -1`.
>   - Vòng lặp viết sai cú pháp `for i = k-1 downto i >= 0` (đúng là `for i = k-1 downto 0`).
> - **W14 s18 (`rabinKarp`)**:
>   - Viết `e = d^(M-1)` **không lấy `% Q` trong vòng lặp** → tràn số ngay khi $M \ge 9$ với $d = 256$!
>   - Viết `t = (codeT - t) % Q` → có thể cho **số âm** trong C++/Java (phải cộng `+ Q` trước `% Q`).
>   - Cập nhật `codeT` với `T[s + M]` ở cả vòng cuối `s == N - M` → **vượt biên mảng**!
>   - Hàm `hashCode` viết cứng `256` thay vì dùng biến `d`.
> - **W14 s22, s23, s47 (KMP)**: Giả mã dùng dấu gán đơn `=` trong điều kiện `if (q = M)` và `if (P[q+1] = T[i])` — khi chuyển sang C++ bắt buộc đổi thành **`==`**, nếu không sẽ bị bug cực khó tìm!

---

## 8. Tóm tắt nhanh trước khi thi (Cheat sheet)

| Thuật toán | Dòng code / Công thức "sống còn" |
| --- | --- |
| **Boyer–Moore** | `last[c] = -1` · Duyệt `j = M-1 → 0` · Lệch: `s += max(j - last[T[s+j]], 1)` · Khớp: `s += 1` |
| **Rabin–Karp** | `e = d^(M-1) % Q` · `codeT = (codeT - T[s]*e%Q + Q) % Q; codeT = (codeT*d + T[s+M]) % Q;` · Trùng hash **vẫn phải so ký tự**! |
| **KMP (`pi`)** | `pi[1]=0; k=0;` · `for q=2..M`: `while(k>0 && P[k+1]!=P[q]) k=pi[k]; if(P[k+1]==P[q]) k++; pi[q]=k;` |
| **KMP (search)** | `q=0;` · `for i=1..N`: `while(q>0 && P[q+1]!=T[i]) q=pi[q]; if(P[q+1]==T[i]) q++; if(q==M) { hit(i-M+1); q=pi[q]; }` |
| **Chứng minh KMP** | `q` tăng $\le N$ lần, mỗi bước `while` giảm $\ge 1$, luôn `q ≥ 0` ⇒ tổng `while` $\le N$ ⇒ **$O(N + M)$** |

---

## Ghi chú hiệu đính

Bản gốc do Antigravity soạn từ slide; Claude đối chiếu lại với slide, biên dịch và chạy thử mã C++.

- Ghi rõ xâu T trong ví dụ Boyer–Moore có 4 ký tự tự thêm, slide chỉ hiện 12 ký tự.
- Giải thích đúng nguồn gốc lỗi `last = 0`: slide trộn chỉ số từ 1 với mã chỉ số từ 0.
