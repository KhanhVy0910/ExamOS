@thay
@nhớ P: **giải** được nhanh. NP: **kiểm tra** lời giải được nhanh.
@nhớ NP-đầy đủ là thuộc NP **và** mọi bài trong NP quy về được. NP-khó chỉ cần vế sau.
@nhớ Muốn chứng tỏ B khó: quy bài đã biết là khó **về B**, không phải ngược lại.
@nhớ Phép quy dẫn phải chạy trong thời gian đa thức và đúng **cả hai chiều**.
# Chương 8: NP-đầy đủ

## Hai câu hỏi khác nhau

| | Câu hỏi | Ví dụ Sudoku |
|---|---|---|
| Giải | tìm ra lời giải có nhanh không? | điền từ đầu: khó |
| Kiểm tra | có lời giải rồi, xem đúng sai có nhanh không? | dò hàng, cột: dễ |

"Nhanh" nghĩa là thời gian **đa thức**, như $n^2$ hay $n^3$, không phải $2^n$.

## Bốn lớp bài toán

![Quan hệ giữa P, NP, NP-đầy đủ và NP-khó](/kb-assets/ttud/svg-ttud-p-np-npc.svg)

| Lớp | Nghĩa | Ví dụ |
|---|---|---|
| **P** | giải được nhanh | đường ngắn nhất, kiểm tra liên thông |
| **NP** | kiểm tra lời giải được nhanh | chu trình Hamilton |
| **NP-đầy đủ** | những bài khó nhất trong NP | SAT, CLIQUE, TSP dạng có hay không |
| **NP-khó** | khó từ mức đó trở lên, không cần thuộc NP | TSP dạng tìm đường ngắn nhất |

**Điều chắc chắn:** P nằm trong NP. Giải được nhanh thì đương nhiên kiểm tra được nhanh.

**Điều chưa ai biết:** P có bằng NP không. Tìm được cách giải nhanh cho **một** bài NP-đầy đủ là đủ để P = NP.

> **Dễ nhầm:** NP không phải là "không giải được nhanh". Mọi bài trong P đều thuộc NP.

## Bài tối ưu và bài quyết định

| Dạng | Hỏi |
|---|---|
| tối ưu | đường ngắn nhất dài **bao nhiêu**? |
| quyết định | **có** đường nào dài không quá $k$ không? |

NP-đầy đủ chỉ nói về bài **quyết định**.

**Giải được bài quyết định thì giải được bài tối ưu,** nhờ tìm nhị phân. Ví dụ tìm tập đỉnh không kề nhau lớn nhất trong đồ thị 8 đỉnh, đáp án thật là 3:

```mang
Hỏi "có tập 5 đỉnh không?" Không
chỉ số | 1 2 3 4 5 6 7 8
| 1 2 3 4 *5 ~6 ~7 ~8
Hỏi "có tập 3 đỉnh không?" Có
| ~1 ~2 *3 4 ~5 ~6 ~7 ~8
Hỏi "có tập 4 đỉnh không?" Không
| ~1 ~2 !3 ~4 ~5 ~6 ~7 ~8
```

Ba câu hỏi là đủ.

## Quy dẫn

**A quy về B** nghĩa là biến được mọi dữ liệu của A thành dữ liệu của B, nhanh, và câu trả lời có hay không **giữ nguyên**.

```mermaid
flowchart LR
  A[Dữ liệu của A] -->|biến đổi nhanh| B[Dữ liệu của B]
  B --> C[Máy giải B]
  C --> D[Có hoặc không]
```

Có máy giải B là giải được A. Vậy **B khó ít nhất bằng A**.

```mermaid
flowchart TD
  A[CIRCUIT-SAT] --> B[SAT]
  B --> C[3-CNF-SAT]
  C --> D[CLIQUE]
  C --> E[SUBSET-SUM]
  D --> F[VERTEX-COVER]
  F --> G[HAM-CYCLE]
  G --> H[TSP]
```

CIRCUIT-SAT là bài đầu tiên được chứng minh. Các bài sau chỉ cần quy từ một bài phía trên.

> **Dễ nhầm:** muốn chứng tỏ TSP khó thì quy HAM-CYCLE **về TSP**. Quy TSP về HAM-CYCLE không nói gì về độ khó của TSP.

## Dạng bài: chứng minh một bài là NP-đầy đủ

**Bốn bước, viết đủ cả bốn:**

1. Bài đang xét thuộc NP: chỉ ra lời giải là gì và kiểm tra nó mất bao lâu.
2. Chọn một bài đã biết là NP-đầy đủ.
3. Biến dữ liệu của bài đã biết thành dữ liệu của bài đang xét, nêu thời gian.
4. Chứng minh **hai chiều**: có thì có, và ngược lại.

### Ví dụ: TSP là NP-đầy đủ

**Đề.** Cho đồ thị đầy đủ có chi phí và số $k$. Có vòng đi qua mọi đỉnh đúng một lần với tổng không quá $k$ không?

**Bước 1.** Lời giải là một thứ tự đi. Kiểm tra đủ đỉnh, không lặp, cộng chi phí rồi so với $k$: thời gian đa thức. Vậy TSP thuộc NP.

**Bước 2.** Chọn HAM-CYCLE: đồ thị có vòng đi qua mọi đỉnh đúng một lần không?

**Bước 3.** Nối mọi cặp đỉnh. Cạnh **có sẵn** cho chi phí 0, cạnh **thêm vào** cho chi phí 1, đặt $k=0$. Có khoảng $n^2/2$ cặp nên mất $O(n^2)$.

**Bước 4.**

- *Chiều đi:* đồ thị gốc có vòng Hamilton thì vòng đó chỉ dùng cạnh chi phí 0, tổng bằng 0, không quá $k$.
- *Chiều về:* TSP có vòng tổng không quá 0. Chi phí không âm nên mọi cạnh phải bằng 0, tức đều là cạnh có sẵn. Đó là vòng Hamilton của đồ thị gốc.

Vậy TSP là NP-đầy đủ.

**Nhìn bằng hình.** Đồ thị có vòng, nét đứt là cạnh thêm vào:

```dothi
cỡ | 300 220
x | 0 6 |
y | 0 6 |
vạch x |
vạch y |
đường | 1,5 5,5 5,1 1,1 1,5 5,1
đứt | 5,5 1,1
điểm | 1,5 1; 5,5 2; 5,1 3; 1,1 4
chữ | 3,5.4 0; 5.4,3 0; 3,0.6 0; 0.6,3 0; 2.2,4.3 0; 4,4.4 1
```

Vòng 1–2–3–4–1 tốn 0: trả lời **có**.

Đồ thị hình sao không có vòng Hamilton:

```dothi
cỡ | 300 220
x | 0 6 |
y | 0 6 |
vạch x |
vạch y |
đường | 3,3 3,5.2
đường | 3,3 5.2,1
đường | 3,3 0.8,1
đứt | 3,5.2 5.2,1 0.8,1 3,5.2
điểm | 3,3 1; 3,5.2 2; 5.2,1 3; 0.8,1 4
chữ | 4.6,3.3 1; 3,0.6 1; 1.4,3.3 1; 2.75,4.2 0; 4.3,2.2 0; 1.7,2.2 0
```

Vòng nào cũng phải dùng ít nhất hai cạnh nét đứt, tốn từ 2: trả lời **không**.

## Gặp bài NP-khó thì làm gì

| Tình huống | Cách |
|---|---|
| $n$ nhỏ | quay lui, nhánh cận, quy hoạch động bitmask |
| cần nghiệm khá tốt, nhanh | tham lam, tìm kiếm cục bộ, thuật toán di truyền |
| cần bảo đảm không tệ quá mức | thuật toán xấp xỉ |
| dữ liệu có cấu trúc riêng | khai thác cấu trúc đó, ví dụ các số nhỏ |

## Câu đúng sai hay gặp

| Phát biểu | |
|---|---|
| Mọi bài trong P đều thuộc NP | đúng |
| Mọi bài NP-khó đều thuộc NP | sai |
| Đã chứng minh được P khác NP | sai, chưa ai chứng minh |
| Bài A quy về B, B thuộc P thì A thuộc P | đúng |
| Bài A quy về B, A thuộc P thì B thuộc P | sai |

## Lỗi in trong slide

- Slide 32: gán chi phí ngược, cạnh có sẵn ghi 1 và cạnh thêm vào ghi 0. Với $k=0$ phải là 0 và 1.
- Slide 11: dùng ký hiệu "thuộc" giữa các lớp, đúng là "tập con".
- Slide 25: tên A và B đổi vai giữa hai dòng, đọc kỹ chiều quy dẫn.

## Tra trong bài giảng

| Mục | Tuần 15, slide |
|---|---|
| P, NP, NP-đầy đủ, NP-khó | 5–12, 24–25 |
| Quyết định và tối ưu | 14–18 |
| Quy dẫn, chứng minh | 20–32 |
| Cách tiếp cận | 34–35 |
