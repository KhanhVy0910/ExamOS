## q-os-bank-300-287

**FCFS:** ai đến trước chạy trước, đã chạy là chạy tới khi xong.

### Bước 1: tìm thứ tự chạy

Thứ tự đến: P1 → P2 → P3 → P4 → P5.

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="168.4" height="36"/><text x="125.2" y="27" text-anchor="middle">P1</text><rect class="ok" x="209.4" y="4" width="168.4" height="36"/><text x="293.6" y="27" text-anchor="middle">P2</text><rect class="on" x="377.8" y="4" width="101.1" height="36"/><text x="428.4" y="27" text-anchor="middle">P3</text><rect class="c" x="478.9" y="4" width="134.7" height="36"/><text x="546.3" y="27" text-anchor="middle">P4</text><rect class="ok" x="613.6" y="4" width="67.4" height="36"/><text x="647.3" y="27" text-anchor="middle">P5</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="209.4" y="66" text-anchor="middle">5</text><text class="i" x="377.8" y="66" text-anchor="middle">10</text><text class="i" x="478.9" y="66" text-anchor="middle">13</text><text class="i" x="613.6" y="66" text-anchor="middle">17</text><text class="i" x="681.0" y="66" text-anchor="middle">19</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 5 | 0 | 5 | 5 − 0 − 5 = **0** |
| P2 | 10 | 3 | 5 | 10 − 3 − 5 = **2** |
| P3 | 13 | 4 | 3 | 13 − 4 − 3 = **6** |
| P4 | 17 | 5 | 4 | 17 − 5 − 4 = **8** |
| P5 | 19 | 6 | 2 | 19 − 6 − 2 = **11** |

$$\overline{T}_{chờ}=\frac{0+2+6+8+11}{5}=\frac{27}{5}=5{,}4$$

> **Dễ nhầm:** quên trừ thời điểm đến. Tính "chờ = lúc bắt đầu chạy" chỉ đúng khi mọi tiến trình đến lúc 0.

## q-os-bank-300-288

**FCFS:** ai đến trước chạy trước, đã chạy là chạy tới khi xong.

### Bước 1: tìm thứ tự chạy

Thứ tự đến: P1 → P2 → P3 → P4 → P5.

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="142.2" height="36"/><text x="112.1" y="27" text-anchor="middle">P1</text><rect class="ok" x="183.2" y="4" width="106.7" height="36"/><text x="236.6" y="27" text-anchor="middle">P2</text><rect class="on" x="289.9" y="4" width="142.2" height="36"/><text x="361.0" y="27" text-anchor="middle">P3</text><rect class="c" x="432.1" y="4" width="124.4" height="36"/><text x="494.3" y="27" text-anchor="middle">P4</text><rect class="ok" x="556.6" y="4" width="124.4" height="36"/><text x="618.8" y="27" text-anchor="middle">P5</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="183.2" y="66" text-anchor="middle">8</text><text class="i" x="289.9" y="66" text-anchor="middle">14</text><text class="i" x="432.1" y="66" text-anchor="middle">22</text><text class="i" x="556.6" y="66" text-anchor="middle">29</text><text class="i" x="681.0" y="66" text-anchor="middle">36</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 8 | 0 | 8 | 8 − 0 − 8 = **0** |
| P2 | 14 | 1 | 6 | 14 − 1 − 6 = **7** |
| P3 | 22 | 2 | 8 | 22 − 2 − 8 = **12** |
| P4 | 29 | 5 | 7 | 29 − 5 − 7 = **17** |
| P5 | 36 | 6 | 7 | 36 − 6 − 7 = **23** |

$$\overline{T}_{chờ}=\frac{0+7+12+17+23}{5}=\frac{59}{5}=11{,}8$$

> **Dễ nhầm:** quên trừ thời điểm đến. Tính "chờ = lúc bắt đầu chạy" chỉ đúng khi mọi tiến trình đến lúc 0.

## q-os-bank-300-289

**FCFS:** ai đến trước chạy trước, đã chạy là chạy tới khi xong.

### Bước 1: tìm thứ tự chạy

Thứ tự đến: P1 → P2 → P3 → P4 → P5.

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="25.6" height="36"/><text x="53.8" y="27" text-anchor="middle">P1</text><rect class="dim" x="66.6" y="4" width="76.8" height="36"/><text x="105.0" y="27" text-anchor="middle">rỗi</text><rect class="ok" x="143.4" y="4" width="179.2" height="36"/><text x="233.0" y="27" text-anchor="middle">P2</text><rect class="on" x="322.6" y="4" width="25.6" height="36"/><text x="335.4" y="27" text-anchor="middle">P3</text><rect class="c" x="348.2" y="4" width="153.6" height="36"/><text x="425.0" y="27" text-anchor="middle">P4</text><rect class="ok" x="501.8" y="4" width="179.2" height="36"/><text x="591.4" y="27" text-anchor="middle">P5</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="66.6" y="66" text-anchor="middle">1</text><text class="i" x="143.4" y="66" text-anchor="middle">4</text><text class="i" x="322.6" y="66" text-anchor="middle">11</text><text class="i" x="348.2" y="66" text-anchor="middle">12</text><text class="i" x="501.8" y="66" text-anchor="middle">18</text><text class="i" x="681.0" y="66" text-anchor="middle">25</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 1 | 0 | 1 | 1 − 0 − 1 = **0** |
| P2 | 11 | 4 | 7 | 11 − 4 − 7 = **0** |
| P3 | 12 | 4 | 1 | 12 − 4 − 1 = **7** |
| P4 | 18 | 5 | 6 | 18 − 5 − 6 = **7** |
| P5 | 25 | 6 | 7 | 25 − 6 − 7 = **12** |

$$\overline{T}_{chờ}=\frac{0+0+7+7+12}{5}=\frac{26}{5}=5{,}2$$

> **Dễ nhầm:** quên trừ thời điểm đến. Tính "chờ = lúc bắt đầu chạy" chỉ đúng khi mọi tiến trình đến lúc 0.

## q-os-bank-300-290

**FCFS:** ai đến trước chạy trước, đã chạy là chạy tới khi xong.

### Bước 1: tìm thứ tự chạy

Thứ tự đến: P1 → P2 → P3 → P4.

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="150.6" height="36"/><text x="116.3" y="27" text-anchor="middle">P1</text><rect class="ok" x="191.6" y="4" width="112.9" height="36"/><text x="248.1" y="27" text-anchor="middle">P2</text><rect class="on" x="304.5" y="4" width="188.2" height="36"/><text x="398.6" y="27" text-anchor="middle">P3</text><rect class="c" x="492.8" y="4" width="188.2" height="36"/><text x="586.9" y="27" text-anchor="middle">P4</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="191.6" y="66" text-anchor="middle">4</text><text class="i" x="304.5" y="66" text-anchor="middle">7</text><text class="i" x="492.8" y="66" text-anchor="middle">12</text><text class="i" x="681.0" y="66" text-anchor="middle">17</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 4 | 0 | 4 | 4 − 0 − 4 = **0** |
| P2 | 7 | 4 | 3 | 7 − 4 − 3 = **0** |
| P3 | 12 | 4 | 5 | 12 − 4 − 5 = **3** |
| P4 | 17 | 5 | 5 | 17 − 5 − 5 = **7** |

$$\overline{T}_{chờ}=\frac{0+0+3+7}{4}=\frac{10}{4}=2{,}5$$

> **Dễ nhầm:** quên trừ thời điểm đến. Tính "chờ = lúc bắt đầu chạy" chỉ đúng khi mọi tiến trình đến lúc 0.

## q-os-bank-300-291

**SJF không thu hồi CPU:** mỗi khi CPU rảnh, chọn tiến trình có thời gian CPU ngắn nhất trong số **đã đến**. Đang chạy thì không bị ngắt.

### Bước 1: tìm thứ tự chạy

| Lúc | Đã đến, thời gian CPU | Chọn |
|---|---|---|
| 0 | P1=5 | **P1** |
| 5 | P2=2, P3=2, P4=5, P5=3 | **P2** |
| 7 | P3=2, P4=5, P5=3 | **P3** |
| 9 | P4=5, P5=3 | **P5** |
| 12 | P4=5 | **P4** |

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="188.2" height="36"/><text x="135.1" y="27" text-anchor="middle">P1</text><rect class="ok" x="229.2" y="4" width="75.3" height="36"/><text x="266.9" y="27" text-anchor="middle">P2</text><rect class="on" x="304.5" y="4" width="75.3" height="36"/><text x="342.2" y="27" text-anchor="middle">P3</text><rect class="ok" x="379.8" y="4" width="112.9" height="36"/><text x="436.3" y="27" text-anchor="middle">P5</text><rect class="c" x="492.8" y="4" width="188.2" height="36"/><text x="586.9" y="27" text-anchor="middle">P4</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="229.2" y="66" text-anchor="middle">5</text><text class="i" x="304.5" y="66" text-anchor="middle">7</text><text class="i" x="379.8" y="66" text-anchor="middle">9</text><text class="i" x="492.8" y="66" text-anchor="middle">12</text><text class="i" x="681.0" y="66" text-anchor="middle">17</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 5 | 0 | 5 | 5 − 0 − 5 = **0** |
| P2 | 7 | 1 | 2 | 7 − 1 − 2 = **4** |
| P3 | 9 | 1 | 2 | 9 − 1 − 2 = **6** |
| P4 | 17 | 5 | 5 | 17 − 5 − 5 = **7** |
| P5 | 12 | 5 | 3 | 12 − 5 − 3 = **4** |

$$\overline{T}_{chờ}=\frac{0+4+6+7+4}{5}=\frac{21}{5}=4{,}2$$

> **Dễ nhầm:** chọn tiến trình ngắn nhất trong cả bảng. Chỉ được chọn trong số đã đến tại thời điểm đó.

## q-os-bank-300-292

**SJF không thu hồi CPU:** mỗi khi CPU rảnh, chọn tiến trình có thời gian CPU ngắn nhất trong số **đã đến**. Đang chạy thì không bị ngắt.

### Bước 1: tìm thứ tự chạy

| Lúc | Đã đến, thời gian CPU | Chọn |
|---|---|---|
| 0 | P1=5 | **P1** |
| 5 | P2=1, P3=6, P4=7 | **P2** |
| 6 | P3=6, P4=7, P5=8 | **P3** |
| 12 | P4=7, P5=8 | **P4** |
| 19 | P5=8 | **P5** |

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="118.5" height="36"/><text x="100.3" y="27" text-anchor="middle">P1</text><rect class="ok" x="159.5" y="4" width="23.7" height="36"/><text x="171.4" y="27" text-anchor="middle">P2</text><rect class="on" x="183.2" y="4" width="142.2" height="36"/><text x="254.3" y="27" text-anchor="middle">P3</text><rect class="c" x="325.4" y="4" width="165.9" height="36"/><text x="408.4" y="27" text-anchor="middle">P4</text><rect class="ok" x="491.4" y="4" width="189.6" height="36"/><text x="586.2" y="27" text-anchor="middle">P5</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="159.5" y="66" text-anchor="middle">5</text><text class="i" x="183.2" y="66" text-anchor="middle">6</text><text class="i" x="325.4" y="66" text-anchor="middle">12</text><text class="i" x="491.4" y="66" text-anchor="middle">19</text><text class="i" x="681.0" y="66" text-anchor="middle">27</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 5 | 0 | 5 | 5 − 0 − 5 = **0** |
| P2 | 6 | 4 | 1 | 6 − 4 − 1 = **1** |
| P3 | 12 | 4 | 6 | 12 − 4 − 6 = **2** |
| P4 | 19 | 5 | 7 | 19 − 5 − 7 = **7** |
| P5 | 27 | 6 | 8 | 27 − 6 − 8 = **13** |

$$\overline{T}_{chờ}=\frac{0+1+2+7+13}{5}=\frac{23}{5}=4{,}6$$

> **Dễ nhầm:** chọn tiến trình ngắn nhất trong cả bảng. Chỉ được chọn trong số đã đến tại thời điểm đó.

## q-os-bank-300-293

**SJF không thu hồi CPU:** mỗi khi CPU rảnh, chọn tiến trình có thời gian CPU ngắn nhất trong số **đã đến**. Đang chạy thì không bị ngắt.

### Bước 1: tìm thứ tự chạy

| Lúc | Đã đến, thời gian CPU | Chọn |
|---|---|---|
| 0 | P1=4 | **P1** |
| 4 | P2=4, P3=5, P4=1 | **P4** |
| 5 | P2=4, P3=5, P5=4 | **P2** |
| 9 | P3=5, P5=4 | **P5** |
| 13 | P3=5 | **P3** |

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="142.2" height="36"/><text x="112.1" y="27" text-anchor="middle">P1</text><rect class="c" x="183.2" y="4" width="35.6" height="36"/><text x="201.0" y="27" text-anchor="middle">P4</text><rect class="ok" x="218.8" y="4" width="142.2" height="36"/><text x="289.9" y="27" text-anchor="middle">P2</text><rect class="ok" x="361.0" y="4" width="142.2" height="36"/><text x="432.1" y="27" text-anchor="middle">P5</text><rect class="on" x="503.2" y="4" width="177.8" height="36"/><text x="592.1" y="27" text-anchor="middle">P3</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="183.2" y="66" text-anchor="middle">4</text><text class="i" x="218.8" y="66" text-anchor="middle">5</text><text class="i" x="361.0" y="66" text-anchor="middle">9</text><text class="i" x="503.2" y="66" text-anchor="middle">13</text><text class="i" x="681.0" y="66" text-anchor="middle">18</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 4 | 0 | 4 | 4 − 0 − 4 = **0** |
| P2 | 9 | 1 | 4 | 9 − 1 − 4 = **4** |
| P3 | 18 | 4 | 5 | 18 − 4 − 5 = **9** |
| P4 | 5 | 4 | 1 | 5 − 4 − 1 = **0** |
| P5 | 13 | 5 | 4 | 13 − 5 − 4 = **4** |

$$\overline{T}_{chờ}=\frac{0+4+9+0+4}{5}=\frac{17}{5}=3{,}4$$

> **Dễ nhầm:** chọn tiến trình ngắn nhất trong cả bảng. Chỉ được chọn trong số đã đến tại thời điểm đó.

## q-os-bank-300-294

**SJF không thu hồi CPU:** mỗi khi CPU rảnh, chọn tiến trình có thời gian CPU ngắn nhất trong số **đã đến**. Đang chạy thì không bị ngắt.

### Bước 1: tìm thứ tự chạy

| Lúc | Đã đến, thời gian CPU | Chọn |
|---|---|---|
| 0 | P1=1 | **P1** |
| 3 | P2=8, P3=8 | **P2** |
| 11 | P3=8, P4=3, P5=3 | **P4** |
| 14 | P3=8, P5=3 | **P5** |
| 17 | P3=8 | **P3** |

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="25.6" height="36"/><text x="53.8" y="27" text-anchor="middle">P1</text><rect class="dim" x="66.6" y="4" width="51.2" height="36"/><text x="92.2" y="27" text-anchor="middle">rỗi</text><rect class="ok" x="117.8" y="4" width="204.8" height="36"/><text x="220.2" y="27" text-anchor="middle">P2</text><rect class="c" x="322.6" y="4" width="76.8" height="36"/><text x="361.0" y="27" text-anchor="middle">P4</text><rect class="ok" x="399.4" y="4" width="76.8" height="36"/><text x="437.8" y="27" text-anchor="middle">P5</text><rect class="on" x="476.2" y="4" width="204.8" height="36"/><text x="578.6" y="27" text-anchor="middle">P3</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="66.6" y="66" text-anchor="middle">1</text><text class="i" x="117.8" y="66" text-anchor="middle">3</text><text class="i" x="322.6" y="66" text-anchor="middle">11</text><text class="i" x="399.4" y="66" text-anchor="middle">14</text><text class="i" x="476.2" y="66" text-anchor="middle">17</text><text class="i" x="681.0" y="66" text-anchor="middle">25</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 1 | 0 | 1 | 1 − 0 − 1 = **0** |
| P2 | 11 | 3 | 8 | 11 − 3 − 8 = **0** |
| P3 | 25 | 3 | 8 | 25 − 3 − 8 = **14** |
| P4 | 14 | 5 | 3 | 14 − 5 − 3 = **6** |
| P5 | 17 | 6 | 3 | 17 − 6 − 3 = **8** |

$$\overline{T}_{chờ}=\frac{0+0+14+6+8}{5}=\frac{28}{5}=5{,}6$$

> **Dễ nhầm:** chọn tiến trình ngắn nhất trong cả bảng. Chỉ được chọn trong số đã đến tại thời điểm đó.

## q-os-bank-300-295

**SJF không thu hồi CPU:** mỗi khi CPU rảnh, chọn tiến trình có thời gian CPU ngắn nhất trong số **đã đến**. Đang chạy thì không bị ngắt.

### Bước 1: tìm thứ tự chạy

| Lúc | Đã đến, thời gian CPU | Chọn |
|---|---|---|
| 0 | P1=5 | **P1** |
| 5 | P2=7 | **P2** |
| 12 | P3=4, P4=2 | **P4** |
| 14 | P3=4 | **P3** |

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="177.8" height="36"/><text x="129.9" y="27" text-anchor="middle">P1</text><rect class="ok" x="218.8" y="4" width="248.9" height="36"/><text x="343.2" y="27" text-anchor="middle">P2</text><rect class="c" x="467.7" y="4" width="71.1" height="36"/><text x="503.2" y="27" text-anchor="middle">P4</text><rect class="on" x="538.8" y="4" width="142.2" height="36"/><text x="609.9" y="27" text-anchor="middle">P3</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="218.8" y="66" text-anchor="middle">5</text><text class="i" x="467.7" y="66" text-anchor="middle">12</text><text class="i" x="538.8" y="66" text-anchor="middle">14</text><text class="i" x="681.0" y="66" text-anchor="middle">18</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 5 | 0 | 5 | 5 − 0 − 5 = **0** |
| P2 | 12 | 4 | 7 | 12 − 4 − 7 = **1** |
| P3 | 18 | 6 | 4 | 18 − 6 − 4 = **8** |
| P4 | 14 | 6 | 2 | 14 − 6 − 2 = **6** |

$$\overline{T}_{chờ}=\frac{0+1+8+6}{4}=\frac{15}{4}=3{,}75$$

> **Dễ nhầm:** chọn tiến trình ngắn nhất trong cả bảng. Chỉ được chọn trong số đã đến tại thời điểm đó.

## q-os-bank-300-296

**SRTF:** mỗi khi có tiến trình mới đến hoặc CPU rảnh, chọn tiến trình có thời gian **còn lại** ngắn nhất. Bằng nhau thì ưu tiên tiến trình đang chạy, rồi đến tiến trình đến trước.

### Bước 1: tìm thứ tự chạy

| Lúc | Đã đến, thời gian còn lại | Chọn |
|---|---|---|
| 0 | P1=7 | **P1** |
| 2 | P1=5, P2=6, P3=7 | **P1** |
| 4 | P1=3, P2=6, P3=7, P4=6 | **P1** |
| 6 | P1=1, P2=6, P3=7, P4=6, P5=3 | **P1** |
| 7 | P2=6, P3=7, P4=6, P5=3 | **P5** |
| 10 | P2=6, P3=7, P4=6 | **P2** |
| 16 | P3=7, P4=6 | **P4** |
| 22 | P3=7 | **P3** |

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="154.5" height="36"/><text x="118.2" y="27" text-anchor="middle">P1</text><rect class="ok" x="195.5" y="4" width="66.2" height="36"/><text x="228.6" y="27" text-anchor="middle">P5</text><rect class="ok" x="261.7" y="4" width="132.4" height="36"/><text x="327.9" y="27" text-anchor="middle">P2</text><rect class="c" x="394.1" y="4" width="132.4" height="36"/><text x="460.3" y="27" text-anchor="middle">P4</text><rect class="on" x="526.5" y="4" width="154.5" height="36"/><text x="603.8" y="27" text-anchor="middle">P3</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="195.5" y="66" text-anchor="middle">7</text><text class="i" x="261.7" y="66" text-anchor="middle">10</text><text class="i" x="394.1" y="66" text-anchor="middle">16</text><text class="i" x="526.5" y="66" text-anchor="middle">22</text><text class="i" x="681.0" y="66" text-anchor="middle">29</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 7 | 0 | 7 | 7 − 0 − 7 = **0** |
| P2 | 16 | 2 | 6 | 16 − 2 − 6 = **8** |
| P3 | 29 | 2 | 7 | 29 − 2 − 7 = **20** |
| P4 | 22 | 4 | 6 | 22 − 4 − 6 = **12** |
| P5 | 10 | 6 | 3 | 10 − 6 − 3 = **1** |

$$\overline{T}_{chờ}=\frac{0+8+20+12+1}{5}=\frac{41}{5}=8{,}2$$

> **Dễ nhầm:** so với thời gian CPU ban đầu. Phải so với thời gian **còn lại** của tiến trình đang chạy.

## q-os-bank-300-297

**SRTF:** mỗi khi có tiến trình mới đến hoặc CPU rảnh, chọn tiến trình có thời gian **còn lại** ngắn nhất. Bằng nhau thì ưu tiên tiến trình đang chạy, rồi đến tiến trình đến trước.

### Bước 1: tìm thứ tự chạy

| Lúc | Đã đến, thời gian còn lại | Chọn |
|---|---|---|
| 0 | P1=7 | **P1** |
| 1 | P1=6, P2=4, P3=1 | **P3** |
| 2 | P1=6, P2=4, P4=5 | **P2** |
| 6 | P1=6, P4=5 | **P4** |
| 11 | P1=6 | **P1** |

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="37.6" height="36"/><text x="59.8" y="27" text-anchor="middle">P1</text><rect class="on" x="78.6" y="4" width="37.6" height="36"/><text x="97.5" y="27" text-anchor="middle">P3</text><rect class="ok" x="116.3" y="4" width="150.6" height="36"/><text x="191.6" y="27" text-anchor="middle">P2</text><rect class="c" x="266.9" y="4" width="188.2" height="36"/><text x="361.0" y="27" text-anchor="middle">P4</text><rect class="c" x="455.1" y="4" width="225.9" height="36"/><text x="568.1" y="27" text-anchor="middle">P1</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="78.6" y="66" text-anchor="middle">1</text><text class="i" x="116.3" y="66" text-anchor="middle">2</text><text class="i" x="266.9" y="66" text-anchor="middle">6</text><text class="i" x="455.1" y="66" text-anchor="middle">11</text><text class="i" x="681.0" y="66" text-anchor="middle">17</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 17 | 0 | 7 | 17 − 0 − 7 = **10** |
| P2 | 6 | 1 | 4 | 6 − 1 − 4 = **1** |
| P3 | 2 | 1 | 1 | 2 − 1 − 1 = **0** |
| P4 | 11 | 2 | 5 | 11 − 2 − 5 = **4** |

$$\overline{T}_{chờ}=\frac{10+1+0+4}{4}=\frac{15}{4}=3{,}75$$

> **Dễ nhầm:** so với thời gian CPU ban đầu. Phải so với thời gian **còn lại** của tiến trình đang chạy.

## q-os-bank-300-298

**SRTF:** mỗi khi có tiến trình mới đến hoặc CPU rảnh, chọn tiến trình có thời gian **còn lại** ngắn nhất. Bằng nhau thì ưu tiên tiến trình đang chạy, rồi đến tiến trình đến trước.

### Bước 1: tìm thứ tự chạy

| Lúc | Đã đến, thời gian còn lại | Chọn |
|---|---|---|
| 0 | P1=6 | **P1** |
| 1 | P1=5, P2=4 | **P2** |
| 3 | P1=5, P2=2, P3=4 | **P2** |
| 5 | P1=5, P3=4, P4=2 | **P4** |
| 7 | P1=5, P3=4 | **P3** |
| 11 | P1=5 | **P1** |

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="40.0" height="36"/><text x="61.0" y="27" text-anchor="middle">P1</text><rect class="ok" x="81.0" y="4" width="160.0" height="36"/><text x="161.0" y="27" text-anchor="middle">P2</text><rect class="c" x="241.0" y="4" width="80.0" height="36"/><text x="281.0" y="27" text-anchor="middle">P4</text><rect class="on" x="321.0" y="4" width="160.0" height="36"/><text x="401.0" y="27" text-anchor="middle">P3</text><rect class="c" x="481.0" y="4" width="200.0" height="36"/><text x="581.0" y="27" text-anchor="middle">P1</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="81.0" y="66" text-anchor="middle">1</text><text class="i" x="241.0" y="66" text-anchor="middle">5</text><text class="i" x="321.0" y="66" text-anchor="middle">7</text><text class="i" x="481.0" y="66" text-anchor="middle">11</text><text class="i" x="681.0" y="66" text-anchor="middle">16</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 16 | 0 | 6 | 16 − 0 − 6 = **10** |
| P2 | 5 | 1 | 4 | 5 − 1 − 4 = **0** |
| P3 | 11 | 3 | 4 | 11 − 3 − 4 = **4** |
| P4 | 7 | 5 | 2 | 7 − 5 − 2 = **0** |

$$\overline{T}_{chờ}=\frac{10+0+4+0}{4}=\frac{14}{4}=3{,}5$$

> **Dễ nhầm:** so với thời gian CPU ban đầu. Phải so với thời gian **còn lại** của tiến trình đang chạy.

## q-os-bank-300-299

**SRTF:** mỗi khi có tiến trình mới đến hoặc CPU rảnh, chọn tiến trình có thời gian **còn lại** ngắn nhất. Bằng nhau thì ưu tiên tiến trình đang chạy, rồi đến tiến trình đến trước.

### Bước 1: tìm thứ tự chạy

| Lúc | Đã đến, thời gian còn lại | Chọn |
|---|---|---|
| 0 | P1=4 | **P1** |
| 4 | P2=8 | **P2** |
| 5 | P2=7, P3=2 | **P3** |
| 6 | P2=7, P3=1, P4=2 | **P3** |
| 7 | P2=7, P4=2 | **P4** |
| 9 | P2=7 | **P2** |

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="160.0" height="36"/><text x="121.0" y="27" text-anchor="middle">P1</text><rect class="ok" x="201.0" y="4" width="40.0" height="36"/><text x="221.0" y="27" text-anchor="middle">P2</text><rect class="on" x="241.0" y="4" width="80.0" height="36"/><text x="281.0" y="27" text-anchor="middle">P3</text><rect class="c" x="321.0" y="4" width="80.0" height="36"/><text x="361.0" y="27" text-anchor="middle">P4</text><rect class="ok" x="401.0" y="4" width="280.0" height="36"/><text x="541.0" y="27" text-anchor="middle">P2</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="201.0" y="66" text-anchor="middle">4</text><text class="i" x="241.0" y="66" text-anchor="middle">5</text><text class="i" x="321.0" y="66" text-anchor="middle">7</text><text class="i" x="401.0" y="66" text-anchor="middle">9</text><text class="i" x="681.0" y="66" text-anchor="middle">16</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 4 | 0 | 4 | 4 − 0 − 4 = **0** |
| P2 | 16 | 4 | 8 | 16 − 4 − 8 = **4** |
| P3 | 7 | 5 | 2 | 7 − 5 − 2 = **0** |
| P4 | 9 | 6 | 2 | 9 − 6 − 2 = **1** |

$$\overline{T}_{chờ}=\frac{0+4+0+1}{4}=\frac{5}{4}=1{,}25$$

> **Dễ nhầm:** so với thời gian CPU ban đầu. Phải so với thời gian **còn lại** của tiến trình đang chạy.

## q-os-bank-300-300

**SRTF:** mỗi khi có tiến trình mới đến hoặc CPU rảnh, chọn tiến trình có thời gian **còn lại** ngắn nhất. Bằng nhau thì ưu tiên tiến trình đang chạy, rồi đến tiến trình đến trước.

### Bước 1: tìm thứ tự chạy

| Lúc | Đã đến, thời gian còn lại | Chọn |
|---|---|---|
| 0 | P1=8 | **P1** |
| 3 | P1=5, P2=1 | **P2** |
| 4 | P1=5, P3=8 | **P1** |
| 5 | P1=4, P3=8, P4=2 | **P4** |
| 6 | P1=4, P3=8, P4=1, P5=3 | **P4** |
| 7 | P1=4, P3=8, P5=3 | **P5** |
| 10 | P1=4, P3=8 | **P1** |
| 14 | P3=8 | **P3** |

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="87.3" height="36"/><text x="84.6" y="27" text-anchor="middle">P1</text><rect class="ok" x="128.3" y="4" width="29.1" height="36"/><text x="142.8" y="27" text-anchor="middle">P2</text><rect class="c" x="157.4" y="4" width="29.1" height="36"/><text x="171.9" y="27" text-anchor="middle">P1</text><rect class="c" x="186.5" y="4" width="58.2" height="36"/><text x="215.5" y="27" text-anchor="middle">P4</text><rect class="ok" x="244.6" y="4" width="87.3" height="36"/><text x="288.3" y="27" text-anchor="middle">P5</text><rect class="c" x="331.9" y="4" width="116.4" height="36"/><text x="390.1" y="27" text-anchor="middle">P1</text><rect class="on" x="448.3" y="4" width="232.7" height="36"/><text x="564.6" y="27" text-anchor="middle">P3</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="128.3" y="66" text-anchor="middle">3</text><text class="i" x="157.4" y="66" text-anchor="middle">4</text><text class="i" x="186.5" y="66" text-anchor="middle">5</text><text class="i" x="244.6" y="66" text-anchor="middle">7</text><text class="i" x="331.9" y="66" text-anchor="middle">10</text><text class="i" x="448.3" y="66" text-anchor="middle">14</text><text class="i" x="681.0" y="66" text-anchor="middle">22</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 14 | 0 | 8 | 14 − 0 − 8 = **6** |
| P2 | 4 | 3 | 1 | 4 − 3 − 1 = **0** |
| P3 | 22 | 4 | 8 | 22 − 4 − 8 = **10** |
| P4 | 7 | 5 | 2 | 7 − 5 − 2 = **0** |
| P5 | 10 | 6 | 3 | 10 − 6 − 3 = **1** |

$$\overline{T}_{chờ}=\frac{6+0+10+0+1}{5}=\frac{17}{5}=3{,}4$$

> **Dễ nhầm:** so với thời gian CPU ban đầu. Phải so với thời gian **còn lại** của tiến trình đang chạy.

## q-os-bank-300-286

**FCFS:** ai đến trước chạy trước, đã chạy là chạy tới khi xong.

### Bước 1: tìm thứ tự chạy

Thứ tự đến: P1 → P2 → P3 → P4 → P5.

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="213.3" height="36"/><text x="147.7" y="27" text-anchor="middle">P1</text><rect class="ok" x="254.3" y="4" width="91.4" height="36"/><text x="300.0" y="27" text-anchor="middle">P2</text><rect class="on" x="345.8" y="4" width="121.9" height="36"/><text x="406.7" y="27" text-anchor="middle">P3</text><rect class="c" x="467.7" y="4" width="61.0" height="36"/><text x="498.1" y="27" text-anchor="middle">P4</text><rect class="ok" x="528.6" y="4" width="152.4" height="36"/><text x="604.8" y="27" text-anchor="middle">P5</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="254.3" y="66" text-anchor="middle">7</text><text class="i" x="345.8" y="66" text-anchor="middle">10</text><text class="i" x="467.7" y="66" text-anchor="middle">14</text><text class="i" x="528.6" y="66" text-anchor="middle">16</text><text class="i" x="681.0" y="66" text-anchor="middle">21</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 7 | 0 | 7 | 7 − 0 − 7 = **0** |
| P2 | 10 | 1 | 3 | 10 − 1 − 3 = **6** |
| P3 | 14 | 2 | 4 | 14 − 2 − 4 = **8** |
| P4 | 16 | 3 | 2 | 16 − 3 − 2 = **11** |
| P5 | 21 | 4 | 5 | 21 − 4 − 5 = **12** |

$$\overline{T}_{chờ}=\frac{0+6+8+11+12}{5}=\frac{37}{5}=7{,}4$$

> **Dễ nhầm:** quên trừ thời điểm đến. Tính "chờ = lúc bắt đầu chạy" chỉ đúng khi mọi tiến trình đến lúc 0.

## q-os-bank-300-267

**SJF không thu hồi CPU:** mỗi khi CPU rảnh, chọn tiến trình có thời gian CPU ngắn nhất trong số **đã đến**. Đang chạy thì không bị ngắt.

### Bước 1: tìm thứ tự chạy

| Lúc | Đã đến, thời gian CPU | Chọn |
|---|---|---|
| 0 | P1=6, P2=8, P3=7, P4=3 | **P4** |
| 3 | P1=6, P2=8, P3=7 | **P1** |
| 9 | P2=8, P3=7 | **P3** |
| 16 | P2=8 | **P2** |

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="80.0" height="36"/><text x="81.0" y="27" text-anchor="middle">P4</text><rect class="c" x="121.0" y="4" width="160.0" height="36"/><text x="201.0" y="27" text-anchor="middle">P1</text><rect class="on" x="281.0" y="4" width="186.7" height="36"/><text x="374.3" y="27" text-anchor="middle">P3</text><rect class="ok" x="467.7" y="4" width="213.3" height="36"/><text x="574.3" y="27" text-anchor="middle">P2</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="121.0" y="66" text-anchor="middle">3</text><text class="i" x="281.0" y="66" text-anchor="middle">9</text><text class="i" x="467.7" y="66" text-anchor="middle">16</text><text class="i" x="681.0" y="66" text-anchor="middle">24</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P1 | 9 | 0 | 6 | 9 − 0 − 6 = **3** |
| P2 | 24 | 0 | 8 | 24 − 0 − 8 = **16** |
| P3 | 16 | 0 | 7 | 16 − 0 − 7 = **9** |
| P4 | 3 | 0 | 3 | 3 − 0 − 3 = **0** |

$$\overline{T}_{chờ}=\frac{3+16+9+0}{4}=\frac{28}{4}=7$$

Mọi tiến trình đến cùng lúc nên chỉ cần xếp theo thời gian tăng dần.

## q-os-bank-300-269

**Round Robin:** chạy lần lượt theo hàng đợi, mỗi lượt không quá một lượng tử. Hết lượt mà chưa xong thì xuống cuối hàng đợi.

### Sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="85.3" height="36"/><text x="83.7" y="27" text-anchor="middle">P1</text><rect class="ok" x="126.3" y="4" width="64.0" height="36"/><text x="158.3" y="27" text-anchor="middle">P2</text><rect class="on" x="190.3" y="4" width="64.0" height="36"/><text x="222.3" y="27" text-anchor="middle">P3</text><rect class="c" x="254.3" y="4" width="85.3" height="36"/><text x="297.0" y="27" text-anchor="middle">P1</text><rect class="c" x="339.7" y="4" width="85.3" height="36"/><text x="382.3" y="27" text-anchor="middle">P1</text><rect class="c" x="425.0" y="4" width="85.3" height="36"/><text x="467.7" y="27" text-anchor="middle">P1</text><rect class="c" x="510.3" y="4" width="85.3" height="36"/><text x="553.0" y="27" text-anchor="middle">P1</text><rect class="c" x="595.7" y="4" width="85.3" height="36"/><text x="638.3" y="27" text-anchor="middle">P1</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="126.3" y="66" text-anchor="middle">4</text><text class="i" x="190.3" y="66" text-anchor="middle">7</text><text class="i" x="254.3" y="66" text-anchor="middle">10</text><text class="i" x="339.7" y="66" text-anchor="middle">14</text><text class="i" x="425.0" y="66" text-anchor="middle">18</text><text class="i" x="510.3" y="66" text-anchor="middle">22</text><text class="i" x="595.7" y="66" text-anchor="middle">26</text><text class="i" x="681.0" y="66" text-anchor="middle">30</text></svg>
```

1. P1 chạy 4, còn 20.
2. P2 chạy 3 rồi xong lúc 7, P3 chạy 3 rồi xong lúc 10. Hai tiến trình này không dùng hết lượng tử nên nhường CPU ngay.
3. Từ lúc 10 chỉ còn P1, chạy một mạch 20 nữa.

$$T_{hoàn\ thành}(P1)=\text{kết thúc}-\text{đến}=30-0=30$$

> **Phân biệt:** thời gian chờ của P1 là $30-24=6$. Đề hỏi turnaround, tức thời gian hoàn thành, nên là 30.

## q-os-bank-300-270

**SRTF:** mỗi khi có tiến trình mới đến hoặc CPU rảnh, chọn tiến trình có thời gian **còn lại** ngắn nhất. Bằng nhau thì ưu tiên tiến trình đang chạy, rồi đến tiến trình đến trước.

### Bước 1: tìm thứ tự chạy

| Lúc | Đã đến, thời gian còn lại | Chọn |
|---|---|---|
| 0 | P1=8 | **P1** |
| 1 | P1=7, P2=4 | **P2** |
| 2 | P1=7, P2=3, P3=2 | **P3** |
| 4 | P1=7, P2=3 | **P2** |
| 7 | P1=7 | **P1** |

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="45.7" height="36"/><text x="63.9" y="27" text-anchor="middle">P1</text><rect class="ok" x="86.7" y="4" width="45.7" height="36"/><text x="109.6" y="27" text-anchor="middle">P2</text><rect class="on" x="132.4" y="4" width="91.4" height="36"/><text x="178.1" y="27" text-anchor="middle">P3</text><rect class="ok" x="223.9" y="4" width="137.1" height="36"/><text x="292.4" y="27" text-anchor="middle">P2</text><rect class="c" x="361.0" y="4" width="320.0" height="36"/><text x="521.0" y="27" text-anchor="middle">P1</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="86.7" y="66" text-anchor="middle">1</text><text class="i" x="132.4" y="66" text-anchor="middle">2</text><text class="i" x="223.9" y="66" text-anchor="middle">4</text><text class="i" x="361.0" y="66" text-anchor="middle">7</text><text class="i" x="681.0" y="66" text-anchor="middle">14</text></svg>
```

P1 bị P2 giành CPU lúc 1, rồi phải đợi cả P3 và P2 xong. Phần còn lại 7 chạy từ 7 đến 14.

Vậy P1 hoàn thành tại **t = 14**.

> **Dễ nhầm:** so với thời gian CPU ban đầu. Phải so với thời gian **còn lại** của tiến trình đang chạy.

## q-os-bank-300-271

**Round Robin:** chạy lần lượt theo hàng đợi, mỗi lượt không quá một lượng tử. Hết lượt mà chưa xong thì xuống cuối hàng đợi.

### Bước 1: tìm thứ tự chạy

| Lúc | Chạy | Khoảng | Sau lượt | Đang chờ lúc cấp CPU |
|---|---|---|---|---|
| 0 | P0 | 0 đến 3 | còn 4 | trống |
| 3 | P1 | 3 đến 6 | còn 2 | P0 |
| 6 | P0 | 6 đến 9 | còn 1 | P2, P1 |
| 9 | P2 | 9 đến 12 | còn 3 | P1, P0 |
| 12 | P1 | 12 đến 14 | xong | P0, P2 |
| 14 | P0 | 14 đến 15 | xong | P2 |
| 15 | P2 | 15 đến 18 | xong | trống |

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 697 70" width="697" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="681" y1="40" y2="40"/><rect class="on" x="41.0" y="4" width="106.7" height="36"/><text x="94.3" y="27" text-anchor="middle">P0</text><rect class="c" x="147.7" y="4" width="106.7" height="36"/><text x="201.0" y="27" text-anchor="middle">P1</text><rect class="on" x="254.3" y="4" width="106.7" height="36"/><text x="307.7" y="27" text-anchor="middle">P0</text><rect class="ok" x="361.0" y="4" width="106.7" height="36"/><text x="414.3" y="27" text-anchor="middle">P2</text><rect class="c" x="467.7" y="4" width="71.1" height="36"/><text x="503.2" y="27" text-anchor="middle">P1</text><rect class="on" x="538.8" y="4" width="35.6" height="36"/><text x="556.6" y="27" text-anchor="middle">P0</text><rect class="ok" x="574.3" y="4" width="106.7" height="36"/><text x="627.7" y="27" text-anchor="middle">P2</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="147.7" y="66" text-anchor="middle">3</text><text class="i" x="254.3" y="66" text-anchor="middle">6</text><text class="i" x="361.0" y="66" text-anchor="middle">9</text><text class="i" x="467.7" y="66" text-anchor="middle">12</text><text class="i" x="538.8" y="66" text-anchor="middle">14</text><text class="i" x="574.3" y="66" text-anchor="middle">15</text><text class="i" x="681.0" y="66" text-anchor="middle">18</text></svg>
```

### Bước 3: tính thời gian chờ

$$\text{chờ}=\text{kết thúc}-\text{đến}-\text{thời gian CPU}$$

| Tiến trình | Kết thúc | Đến | CPU | Chờ |
|---|---|---|---|---|
| P0 | 15 | 0 | 7 | 15 − 0 − 7 = **8** |
| P1 | 14 | 2 | 5 | 14 − 2 − 5 = **7** |
| P2 | 18 | 5 | 6 | 18 − 5 − 6 = **7** |

$$\overline{T}_{chờ}=\frac{8+7+7}{3}=\frac{22}{3}\approx 7{,}33$$

> **Dễ nhầm:** lúc 6, P1 vừa hết lượt còn P2 đã đến từ lúc 5. P2 vào hàng đợi trước, P1 xếp sau. Đổi thứ tự này là sai toàn bộ sơ đồ.

## q-os-note-hai-TL-context

*Đề không nêu thuật toán. Đây là bài quen thuộc dùng SRTF.*

**SRTF:** mỗi khi có tiến trình mới đến hoặc CPU rảnh, chọn tiến trình có thời gian **còn lại** ngắn nhất. Bằng nhau thì ưu tiên tiến trình đang chạy, rồi đến tiến trình đến trước.

### Bước 1: tìm thứ tự chạy

| Lúc | Đã đến, thời gian còn lại | Chọn |
|---|---|---|
| 0 | P1=10 | **P1** |
| 2 | P1=8, P2=20 | **P1** |
| 6 | P1=4, P2=20, P3=30 | **P1** |
| 10 | P2=20, P3=30 | **P2** |
| 30 | P3=30 | **P3** |

### Bước 2: vẽ sơ đồ Gantt

```svg
<svg viewBox="0 0 1077 70" width="1077" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="1061" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="170.0" height="36"/><text x="126.0" y="27" text-anchor="middle">P1</text><rect class="ok" x="211.0" y="4" width="340.0" height="36"/><text x="381.0" y="27" text-anchor="middle">P2</text><rect class="on" x="551.0" y="4" width="510.0" height="36"/><text x="806.0" y="27" text-anchor="middle">P3</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="211.0" y="66" text-anchor="middle">10</text><text class="i" x="551.0" y="66" text-anchor="middle">30</text><text class="i" x="1061.0" y="66" text-anchor="middle">60</text></svg>
```

### Bước 3: đếm số lần chuyển

Tiến trình đến sau luôn dài hơn phần còn lại của tiến trình đang chạy, nên không ai bị ngắt giữa chừng.

1. Lúc 10: P1 → P2.
2. Lúc 30: P2 → P3.

Không đếm lúc 0 và lúc 60, vậy có **2 lần** chuyển ngữ cảnh.

> **Dễ nhầm:** tiến trình mới đến không phải lúc nào cũng gây chuyển ngữ cảnh. Chỉ tính khi CPU thật sự đổi sang tiến trình khác.

## q-os-bank-300-276

**Need** là lượng tài nguyên tiến trình còn có thể xin thêm:

$$Need=Max-Allocation$$

Lấy hàng P2 trong bảng, ba cột đầu là Allocation, ba cột sau là Max:

| | A | B | C |
|---|---|---|---|
| Max của P2 | 3 | 6 | 0 |
| Allocation của P2 | 1 | 2 | 0 |
| **Need** | 2 | **4** | 0 |

Với tài nguyên B: $6-2=4$.

> **Dễ nhầm:** Available không tham gia phép tính này. Nó chỉ dùng khi xét tiến trình nào chạy được trước.

## q-os-bank-300-277

**Need** là lượng tài nguyên tiến trình còn có thể xin thêm:

$$Need=Max-Allocation$$

Lấy hàng P2 trong bảng, ba cột đầu là Allocation, ba cột sau là Max:

| | A | B | C |
|---|---|---|---|
| Max của P2 | 2 | 0 | 3 |
| Allocation của P2 | 0 | 0 | 3 |
| **Need** | 2 | **0** | 0 |

Với tài nguyên B: $0-0=0$.

> **Dễ nhầm:** Available không tham gia phép tính này. Nó chỉ dùng khi xét tiến trình nào chạy được trước.

## q-os-bank-300-278

**Need** là lượng tài nguyên tiến trình còn có thể xin thêm:

$$Need=Max-Allocation$$

Lấy hàng P3 trong bảng, ba cột đầu là Allocation, ba cột sau là Max:

| | A | B | C |
|---|---|---|---|
| Max của P3 | 3 | 2 | 1 |
| Allocation của P3 | 2 | 1 | 1 |
| **Need** | **1** | 1 | 0 |

Với tài nguyên A: $3-2=1$.

> **Dễ nhầm:** Available không tham gia phép tính này. Nó chỉ dùng khi xét tiến trình nào chạy được trước.

## q-os-bank-300-279

**Need** là lượng tài nguyên tiến trình còn có thể xin thêm:

$$Need=Max-Allocation$$

Lấy hàng P4 trong bảng, ba cột đầu là Allocation, ba cột sau là Max:

| | A | B | C |
|---|---|---|---|
| Max của P4 | 1 | 6 | 5 |
| Allocation của P4 | 1 | 3 | 1 |
| **Need** | 0 | 3 | **4** |

Với tài nguyên C: $5-1=4$.

> **Dễ nhầm:** Available không tham gia phép tính này. Nó chỉ dùng khi xét tiến trình nào chạy được trước.

## q-os-bank-300-280

**Need** là lượng tài nguyên tiến trình còn có thể xin thêm:

$$Need=Max-Allocation$$

Lấy hàng P4 trong bảng, ba cột đầu là Allocation, ba cột sau là Max:

| | A | B | C |
|---|---|---|---|
| Max của P4 | 3 | 1 | 3 |
| Allocation của P4 | 0 | 0 | 2 |
| **Need** | **3** | 1 | 1 |

Với tài nguyên A: $3-0=3$.

> **Dễ nhầm:** Available không tham gia phép tính này. Nó chỉ dùng khi xét tiến trình nào chạy được trước.

## q-os-bank-300-281

**Need** là lượng tài nguyên tiến trình còn có thể xin thêm:

$$Need=Max-Allocation$$

Lấy hàng P2 trong bảng, ba cột đầu là Allocation, ba cột sau là Max:

| | A | B | C |
|---|---|---|---|
| Max của P2 | 4 | 4 | 2 |
| Allocation của P2 | 1 | 1 | 2 |
| **Need** | 3 | 3 | **0** |

Với tài nguyên C: $2-2=0$.

> **Dễ nhầm:** Available không tham gia phép tính này. Nó chỉ dùng khi xét tiến trình nào chạy được trước.

## q-os-bank-300-282

**Need** là lượng tài nguyên tiến trình còn có thể xin thêm:

$$Need=Max-Allocation$$

Lấy hàng P4 trong bảng, ba cột đầu là Allocation, ba cột sau là Max:

| | A | B | C |
|---|---|---|---|
| Max của P4 | 5 | 6 | 2 |
| Allocation của P4 | 2 | 2 | 2 |
| **Need** | 3 | **4** | 0 |

Với tài nguyên B: $6-2=4$.

> **Dễ nhầm:** Available không tham gia phép tính này. Nó chỉ dùng khi xét tiến trình nào chạy được trước.

## q-os-bank-300-283

**Need** là lượng tài nguyên tiến trình còn có thể xin thêm:

$$Need=Max-Allocation$$

Lấy hàng P2 trong bảng, ba cột đầu là Allocation, ba cột sau là Max:

| | A | B | C |
|---|---|---|---|
| Max của P2 | 7 | 5 | 3 |
| Allocation của P2 | 3 | 1 | 1 |
| **Need** | 4 | 4 | **2** |

Với tài nguyên C: $3-1=2$.

> **Dễ nhầm:** Available không tham gia phép tính này. Nó chỉ dùng khi xét tiến trình nào chạy được trước.

## q-os-bank-300-284

**Mỗi đơn vị tài nguyên hoặc đang được cấp, hoặc còn rảnh:**

$$\text{Tổng}=\sum Allocation+Available$$

| | B |
|---|---|
| P1 đang giữ | 2 |
| P2 đang giữ | 3 |
| P3 đang giữ | 1 |
| P4 đang giữ | 3 |
| Còn rảnh | 2 |
| **Tổng** | **11** |

$$2+3+1+3+2=11$$

> **Dễ nhầm:** cộng cột Max. Max là nhu cầu tối đa, không phải lượng đang có trong hệ thống.

## q-os-bank-300-285

**Mỗi đơn vị tài nguyên hoặc đang được cấp, hoặc còn rảnh:**

$$\text{Tổng}=\sum Allocation+Available$$

| | B |
|---|---|
| P1 đang giữ | 1 |
| P2 đang giữ | 2 |
| P3 đang giữ | 2 |
| P4 đang giữ | 2 |
| Còn rảnh | 3 |
| **Tổng** | **10** |

$$1+2+2+2+3=10$$

> **Dễ nhầm:** cộng cột Max. Max là nhu cầu tối đa, không phải lượng đang có trong hệ thống.

## q-os-bank-300-189

Trường hợp xấu nhất: P1 vừa dùng hết lượt, phải đợi **tất cả** 2 tiến trình còn lại, mỗi tiến trình dùng trọn 3 ms.

```svg
<svg viewBox="0 0 537 70" width="537" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="521" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="120.0" height="36"/><text x="101.0" y="27" text-anchor="middle">P1</text><rect class="ok" x="161.0" y="4" width="120.0" height="36"/><text x="221.0" y="27" text-anchor="middle">P2</text><rect class="on" x="281.0" y="4" width="120.0" height="36"/><text x="341.0" y="27" text-anchor="middle">P3</text><rect class="c" x="401.0" y="4" width="120.0" height="36"/><text x="461.0" y="27" text-anchor="middle">P1</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="161.0" y="66" text-anchor="middle">3</text><text class="i" x="281.0" y="66" text-anchor="middle">6</text><text class="i" x="401.0" y="66" text-anchor="middle">9</text><text class="i" x="521.0" y="66" text-anchor="middle">12</text></svg>
```

P1 hết lượt lúc 3 và được cấp lại lúc 9:

$$T_{chờ}\le(n-1)\cdot q=(3-1)\cdot3=6\text{ ms}$$

> **Dễ nhầm:** nhân với 3 thay vì 2. Tiến trình không phải chờ chính nó.

## q-os-bank-300-190

Trường hợp xấu nhất: P1 vừa dùng hết lượt, phải đợi **tất cả** 2 tiến trình còn lại, mỗi tiến trình dùng trọn 3 ms.

```svg
<svg viewBox="0 0 537 70" width="537" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="521" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="120.0" height="36"/><text x="101.0" y="27" text-anchor="middle">P1</text><rect class="ok" x="161.0" y="4" width="120.0" height="36"/><text x="221.0" y="27" text-anchor="middle">P2</text><rect class="on" x="281.0" y="4" width="120.0" height="36"/><text x="341.0" y="27" text-anchor="middle">P3</text><rect class="c" x="401.0" y="4" width="120.0" height="36"/><text x="461.0" y="27" text-anchor="middle">P1</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="161.0" y="66" text-anchor="middle">3</text><text class="i" x="281.0" y="66" text-anchor="middle">6</text><text class="i" x="401.0" y="66" text-anchor="middle">9</text><text class="i" x="521.0" y="66" text-anchor="middle">12</text></svg>
```

P1 hết lượt lúc 3 và được cấp lại lúc 9:

$$T_{chờ}\le(n-1)\cdot q=(3-1)\cdot3=6\text{ ms}$$

> **Dễ nhầm:** nhân với 3 thay vì 2. Tiến trình không phải chờ chính nó.

## q-os-bank-300-191

Trường hợp xấu nhất: P1 vừa dùng hết lượt, phải đợi **tất cả** 5 tiến trình còn lại, mỗi tiến trình dùng trọn 5 ms.

```svg
<svg viewBox="0 0 652 70" width="652" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="636" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="85.0" height="36"/><text x="83.5" y="27" text-anchor="middle">P1</text><rect class="ok" x="126.0" y="4" width="85.0" height="36"/><text x="168.5" y="27" text-anchor="middle">P2</text><rect class="on" x="211.0" y="4" width="85.0" height="36"/><text x="253.5" y="27" text-anchor="middle">P3</text><rect class="c" x="296.0" y="4" width="85.0" height="36"/><text x="338.5" y="27" text-anchor="middle">P4</text><rect class="ok" x="381.0" y="4" width="85.0" height="36"/><text x="423.5" y="27" text-anchor="middle">P5</text><rect class="on" x="466.0" y="4" width="85.0" height="36"/><text x="508.5" y="27" text-anchor="middle">P6</text><rect class="c" x="551.0" y="4" width="85.0" height="36"/><text x="593.5" y="27" text-anchor="middle">P1</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="126.0" y="66" text-anchor="middle">5</text><text class="i" x="211.0" y="66" text-anchor="middle">10</text><text class="i" x="296.0" y="66" text-anchor="middle">15</text><text class="i" x="381.0" y="66" text-anchor="middle">20</text><text class="i" x="466.0" y="66" text-anchor="middle">25</text><text class="i" x="551.0" y="66" text-anchor="middle">30</text><text class="i" x="636.0" y="66" text-anchor="middle">35</text></svg>
```

P1 hết lượt lúc 5 và được cấp lại lúc 30:

$$T_{chờ}\le(n-1)\cdot q=(6-1)\cdot5=25\text{ ms}$$

> **Dễ nhầm:** nhân với 6 thay vì 5. Tiến trình không phải chờ chính nó.

## q-os-bank-300-192

Trường hợp xấu nhất: P1 vừa dùng hết lượt, phải đợi **tất cả** 5 tiến trình còn lại, mỗi tiến trình dùng trọn 2 ms.

```svg
<svg viewBox="0 0 537 70" width="537" height="70" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="521" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="68.6" height="36"/><text x="75.3" y="27" text-anchor="middle">P1</text><rect class="ok" x="109.6" y="4" width="68.6" height="36"/><text x="143.9" y="27" text-anchor="middle">P2</text><rect class="on" x="178.1" y="4" width="68.6" height="36"/><text x="212.4" y="27" text-anchor="middle">P3</text><rect class="c" x="246.7" y="4" width="68.6" height="36"/><text x="281.0" y="27" text-anchor="middle">P4</text><rect class="ok" x="315.3" y="4" width="68.6" height="36"/><text x="349.6" y="27" text-anchor="middle">P5</text><rect class="on" x="383.9" y="4" width="68.6" height="36"/><text x="418.1" y="27" text-anchor="middle">P6</text><rect class="c" x="452.4" y="4" width="68.6" height="36"/><text x="486.7" y="27" text-anchor="middle">P1</text><text class="i" x="41.0" y="66" text-anchor="middle">0</text><text class="i" x="109.6" y="66" text-anchor="middle">2</text><text class="i" x="178.1" y="66" text-anchor="middle">4</text><text class="i" x="246.7" y="66" text-anchor="middle">6</text><text class="i" x="315.3" y="66" text-anchor="middle">8</text><text class="i" x="383.9" y="66" text-anchor="middle">10</text><text class="i" x="452.4" y="66" text-anchor="middle">12</text><text class="i" x="521.0" y="66" text-anchor="middle">14</text></svg>
```

P1 hết lượt lúc 2 và được cấp lại lúc 12:

$$T_{chờ}\le(n-1)\cdot q=(6-1)\cdot2=10\text{ ms}$$

> **Dễ nhầm:** nhân với 6 thay vì 5. Tiến trình không phải chờ chính nó.

## q-os-bank-300-193

**Công thức trung bình mũ:**

$$\tau_{n+1}=\alpha\,t_n+(1-\alpha)\,\tau_n$$

- $t_n=8$: đợt CPU thực tế vừa rồi.
- $\tau_n=10$: giá trị đã dự đoán cho chính đợt đó.
- $\alpha=\frac12$: thực tế và dự đoán cũ có trọng số ngang nhau.

$$\tau_{n+1}=\frac12\cdot8+\frac12\cdot10=4+5=9$$

> **Mẹo:** khi $\alpha=\frac12$, dự đoán mới chính là trung bình cộng của hai số. Khi $\alpha=1$ chỉ tin đợt vừa rồi, khi $\alpha=0$ thì dự đoán không bao giờ đổi.

## q-os-bank-300-198

**Công thức trung bình mũ:**

$$\tau_{n+1}=\alpha\,t_n+(1-\alpha)\,\tau_n$$

- $t_n=16$: đợt CPU thực tế vừa rồi.
- $\tau_n=4$: giá trị đã dự đoán cho chính đợt đó.
- $\alpha=\frac12$: thực tế và dự đoán cũ có trọng số ngang nhau.

$$\tau_{n+1}=\frac12\cdot16+\frac12\cdot4=8+2=10$$

> **Mẹo:** khi $\alpha=\frac12$, dự đoán mới chính là trung bình cộng của hai số. Khi $\alpha=1$ chỉ tin đợt vừa rồi, khi $\alpha=0$ thì dự đoán không bao giờ đổi.

## q-os-bank-300-199

**Công thức trung bình mũ:**

$$\tau_{n+1}=\alpha\,t_n+(1-\alpha)\,\tau_n$$

- $t_n=12$: đợt CPU thực tế vừa rồi.
- $\tau_n=16$: giá trị đã dự đoán cho chính đợt đó.
- $\alpha=\frac12$: thực tế và dự đoán cũ có trọng số ngang nhau.

$$\tau_{n+1}=\frac12\cdot12+\frac12\cdot16=6+8=14$$

> **Mẹo:** khi $\alpha=\frac12$, dự đoán mới chính là trung bình cộng của hai số. Khi $\alpha=1$ chỉ tin đợt vừa rồi, khi $\alpha=0$ thì dự đoán không bao giờ đổi.

## q-os-bank-300-200

**Công thức trung bình mũ:**

$$\tau_{n+1}=\alpha\,t_n+(1-\alpha)\,\tau_n$$

- $t_n=12$: đợt CPU thực tế vừa rồi.
- $\tau_n=6$: giá trị đã dự đoán cho chính đợt đó.
- $\alpha=\frac12$: thực tế và dự đoán cũ có trọng số ngang nhau.

$$\tau_{n+1}=\frac12\cdot12+\frac12\cdot6=6+3=9$$

> **Mẹo:** khi $\alpha=\frac12$, dự đoán mới chính là trung bình cộng của hai số. Khi $\alpha=1$ chỉ tin đợt vừa rồi, khi $\alpha=0$ thì dự đoán không bao giờ đổi.

## q-os-exam-ck20221-fifo4

**FIFO:** khi hết khung, bỏ trang **được nạp vào sớm nhất**, không quan tâm trang đó vừa dùng hay chưa.

```svg
<svg viewBox="0 0 630 228" width="630" height="228" role="img" aria-label="Bảng thay trang FIFO"><text x="0" y="21">Truy xuất</text><text x="0" y="53">Khung 1</text><text x="0" y="85">Khung 2</text><text x="0" y="117">Khung 3</text><text x="0" y="149">Khung 4</text><text x="0" y="181">Bỏ trang</text><text x="0" y="213">Lỗi</text><text class="b" x="104.0" y="21" text-anchor="middle">1</text><rect class="on" x="86" y="32" width="36" height="32"/><text class="v" x="104.0" y="53" text-anchor="middle">1</text><rect class="c" x="86" y="64" width="36" height="32"/><text class="v" x="104.0" y="85" text-anchor="middle"></text><rect class="c" x="86" y="96" width="36" height="32"/><text class="v" x="104.0" y="117" text-anchor="middle"></text><rect class="c" x="86" y="128" width="36" height="32"/><text class="v" x="104.0" y="149" text-anchor="middle"></text><text class="i" x="104.0" y="181" text-anchor="middle"></text><text x="104.0" y="213" text-anchor="middle">✕</text><text class="b" x="140.0" y="21" text-anchor="middle">2</text><rect class="c" x="122" y="32" width="36" height="32"/><text class="v" x="140.0" y="53" text-anchor="middle">1</text><rect class="on" x="122" y="64" width="36" height="32"/><text class="v" x="140.0" y="85" text-anchor="middle">2</text><rect class="c" x="122" y="96" width="36" height="32"/><text class="v" x="140.0" y="117" text-anchor="middle"></text><rect class="c" x="122" y="128" width="36" height="32"/><text class="v" x="140.0" y="149" text-anchor="middle"></text><text class="i" x="140.0" y="181" text-anchor="middle"></text><text x="140.0" y="213" text-anchor="middle">✕</text><text class="b" x="176.0" y="21" text-anchor="middle">3</text><rect class="c" x="158" y="32" width="36" height="32"/><text class="v" x="176.0" y="53" text-anchor="middle">1</text><rect class="c" x="158" y="64" width="36" height="32"/><text class="v" x="176.0" y="85" text-anchor="middle">2</text><rect class="on" x="158" y="96" width="36" height="32"/><text class="v" x="176.0" y="117" text-anchor="middle">3</text><rect class="c" x="158" y="128" width="36" height="32"/><text class="v" x="176.0" y="149" text-anchor="middle"></text><text class="i" x="176.0" y="181" text-anchor="middle"></text><text x="176.0" y="213" text-anchor="middle">✕</text><text class="b" x="212.0" y="21" text-anchor="middle">4</text><rect class="c" x="194" y="32" width="36" height="32"/><text class="v" x="212.0" y="53" text-anchor="middle">1</text><rect class="c" x="194" y="64" width="36" height="32"/><text class="v" x="212.0" y="85" text-anchor="middle">2</text><rect class="c" x="194" y="96" width="36" height="32"/><text class="v" x="212.0" y="117" text-anchor="middle">3</text><rect class="on" x="194" y="128" width="36" height="32"/><text class="v" x="212.0" y="149" text-anchor="middle">4</text><text class="i" x="212.0" y="181" text-anchor="middle"></text><text x="212.0" y="213" text-anchor="middle">✕</text><text class="b" x="248.0" y="21" text-anchor="middle">2</text><rect class="c" x="230" y="32" width="36" height="32"/><text class="v" x="248.0" y="53" text-anchor="middle">1</text><rect class="ok" x="230" y="64" width="36" height="32"/><text class="v" x="248.0" y="85" text-anchor="middle">2</text><rect class="c" x="230" y="96" width="36" height="32"/><text class="v" x="248.0" y="117" text-anchor="middle">3</text><rect class="c" x="230" y="128" width="36" height="32"/><text class="v" x="248.0" y="149" text-anchor="middle">4</text><text class="i" x="248.0" y="181" text-anchor="middle"></text><text x="248.0" y="213" text-anchor="middle"></text><text class="b" x="284.0" y="21" text-anchor="middle">6</text><rect class="on" x="266" y="32" width="36" height="32"/><text class="v" x="284.0" y="53" text-anchor="middle">6</text><rect class="c" x="266" y="64" width="36" height="32"/><text class="v" x="284.0" y="85" text-anchor="middle">2</text><rect class="c" x="266" y="96" width="36" height="32"/><text class="v" x="284.0" y="117" text-anchor="middle">3</text><rect class="c" x="266" y="128" width="36" height="32"/><text class="v" x="284.0" y="149" text-anchor="middle">4</text><text class="i" x="284.0" y="181" text-anchor="middle">1</text><text x="284.0" y="213" text-anchor="middle">✕</text><text class="b" x="320.0" y="21" text-anchor="middle">5</text><rect class="c" x="302" y="32" width="36" height="32"/><text class="v" x="320.0" y="53" text-anchor="middle">6</text><rect class="on" x="302" y="64" width="36" height="32"/><text class="v" x="320.0" y="85" text-anchor="middle">5</text><rect class="c" x="302" y="96" width="36" height="32"/><text class="v" x="320.0" y="117" text-anchor="middle">3</text><rect class="c" x="302" y="128" width="36" height="32"/><text class="v" x="320.0" y="149" text-anchor="middle">4</text><text class="i" x="320.0" y="181" text-anchor="middle">2</text><text x="320.0" y="213" text-anchor="middle">✕</text><text class="b" x="356.0" y="21" text-anchor="middle">7</text><rect class="c" x="338" y="32" width="36" height="32"/><text class="v" x="356.0" y="53" text-anchor="middle">6</text><rect class="c" x="338" y="64" width="36" height="32"/><text class="v" x="356.0" y="85" text-anchor="middle">5</text><rect class="on" x="338" y="96" width="36" height="32"/><text class="v" x="356.0" y="117" text-anchor="middle">7</text><rect class="c" x="338" y="128" width="36" height="32"/><text class="v" x="356.0" y="149" text-anchor="middle">4</text><text class="i" x="356.0" y="181" text-anchor="middle">3</text><text x="356.0" y="213" text-anchor="middle">✕</text><text class="b" x="392.0" y="21" text-anchor="middle">2</text><rect class="c" x="374" y="32" width="36" height="32"/><text class="v" x="392.0" y="53" text-anchor="middle">6</text><rect class="c" x="374" y="64" width="36" height="32"/><text class="v" x="392.0" y="85" text-anchor="middle">5</text><rect class="c" x="374" y="96" width="36" height="32"/><text class="v" x="392.0" y="117" text-anchor="middle">7</text><rect class="on" x="374" y="128" width="36" height="32"/><text class="v" x="392.0" y="149" text-anchor="middle">2</text><text class="i" x="392.0" y="181" text-anchor="middle">4</text><text x="392.0" y="213" text-anchor="middle">✕</text><text class="b" x="428.0" y="21" text-anchor="middle">1</text><rect class="on" x="410" y="32" width="36" height="32"/><text class="v" x="428.0" y="53" text-anchor="middle">1</text><rect class="c" x="410" y="64" width="36" height="32"/><text class="v" x="428.0" y="85" text-anchor="middle">5</text><rect class="c" x="410" y="96" width="36" height="32"/><text class="v" x="428.0" y="117" text-anchor="middle">7</text><rect class="c" x="410" y="128" width="36" height="32"/><text class="v" x="428.0" y="149" text-anchor="middle">2</text><text class="i" x="428.0" y="181" text-anchor="middle">6</text><text x="428.0" y="213" text-anchor="middle">✕</text><text class="b" x="464.0" y="21" text-anchor="middle">2</text><rect class="c" x="446" y="32" width="36" height="32"/><text class="v" x="464.0" y="53" text-anchor="middle">1</text><rect class="c" x="446" y="64" width="36" height="32"/><text class="v" x="464.0" y="85" text-anchor="middle">5</text><rect class="c" x="446" y="96" width="36" height="32"/><text class="v" x="464.0" y="117" text-anchor="middle">7</text><rect class="ok" x="446" y="128" width="36" height="32"/><text class="v" x="464.0" y="149" text-anchor="middle">2</text><text class="i" x="464.0" y="181" text-anchor="middle"></text><text x="464.0" y="213" text-anchor="middle"></text><text class="b" x="500.0" y="21" text-anchor="middle">3</text><rect class="c" x="482" y="32" width="36" height="32"/><text class="v" x="500.0" y="53" text-anchor="middle">1</text><rect class="on" x="482" y="64" width="36" height="32"/><text class="v" x="500.0" y="85" text-anchor="middle">3</text><rect class="c" x="482" y="96" width="36" height="32"/><text class="v" x="500.0" y="117" text-anchor="middle">7</text><rect class="c" x="482" y="128" width="36" height="32"/><text class="v" x="500.0" y="149" text-anchor="middle">2</text><text class="i" x="500.0" y="181" text-anchor="middle">5</text><text x="500.0" y="213" text-anchor="middle">✕</text><text class="b" x="536.0" y="21" text-anchor="middle">7</text><rect class="c" x="518" y="32" width="36" height="32"/><text class="v" x="536.0" y="53" text-anchor="middle">1</text><rect class="c" x="518" y="64" width="36" height="32"/><text class="v" x="536.0" y="85" text-anchor="middle">3</text><rect class="ok" x="518" y="96" width="36" height="32"/><text class="v" x="536.0" y="117" text-anchor="middle">7</text><rect class="c" x="518" y="128" width="36" height="32"/><text class="v" x="536.0" y="149" text-anchor="middle">2</text><text class="i" x="536.0" y="181" text-anchor="middle"></text><text x="536.0" y="213" text-anchor="middle"></text><text class="b" x="572.0" y="21" text-anchor="middle">6</text><rect class="c" x="554" y="32" width="36" height="32"/><text class="v" x="572.0" y="53" text-anchor="middle">1</text><rect class="c" x="554" y="64" width="36" height="32"/><text class="v" x="572.0" y="85" text-anchor="middle">3</text><rect class="on" x="554" y="96" width="36" height="32"/><text class="v" x="572.0" y="117" text-anchor="middle">6</text><rect class="c" x="554" y="128" width="36" height="32"/><text class="v" x="572.0" y="149" text-anchor="middle">2</text><text class="i" x="572.0" y="181" text-anchor="middle">7</text><text x="572.0" y="213" text-anchor="middle">✕</text><text class="b" x="608.0" y="21" text-anchor="middle">3</text><rect class="c" x="590" y="32" width="36" height="32"/><text class="v" x="608.0" y="53" text-anchor="middle">1</text><rect class="ok" x="590" y="64" width="36" height="32"/><text class="v" x="608.0" y="85" text-anchor="middle">3</text><rect class="c" x="590" y="96" width="36" height="32"/><text class="v" x="608.0" y="117" text-anchor="middle">6</text><rect class="c" x="590" y="128" width="36" height="32"/><text class="v" x="608.0" y="149" text-anchor="middle">2</text><text class="i" x="608.0" y="181" text-anchor="middle"></text><text x="608.0" y="213" text-anchor="middle"></text></svg>
```

Ô vàng là trang vừa nạp, ô xanh là trang đã có sẵn.

Đếm các cột có dấu ✕: **11 lỗi trang** trong 15 lần truy xuất. Bốn lần không lỗi là lần thứ 5, 11, 13 và 15.

> **Dễ nhầm:** ở lần thứ 5, trang 2 được dùng lại nhưng FIFO không "làm mới" tuổi của nó. Vì vậy trang 2 vẫn bị bỏ khi nạp trang 5.

## q-os-ol-tuluan-3

### LRU: bỏ trang lâu nhất chưa dùng

Khi cần chỗ, nhìn **về trước**, trang nào có lần dùng gần nhất xa nhất thì bỏ.

```svg
<svg viewBox="0 0 558 196" width="558" height="196" role="img" aria-label="Bảng thay trang LRU"><text x="0" y="21">Truy xuất</text><text x="0" y="53">Khung 1</text><text x="0" y="85">Khung 2</text><text x="0" y="117">Khung 3</text><text x="0" y="149">Bỏ trang</text><text x="0" y="181">Lỗi</text><text class="b" x="104.0" y="21" text-anchor="middle">2</text><rect class="on" x="86" y="32" width="36" height="32"/><text class="v" x="104.0" y="53" text-anchor="middle">2</text><rect class="c" x="86" y="64" width="36" height="32"/><text class="v" x="104.0" y="85" text-anchor="middle"></text><rect class="c" x="86" y="96" width="36" height="32"/><text class="v" x="104.0" y="117" text-anchor="middle"></text><text class="i" x="104.0" y="149" text-anchor="middle"></text><text x="104.0" y="181" text-anchor="middle">✕</text><text class="b" x="140.0" y="21" text-anchor="middle">5</text><rect class="c" x="122" y="32" width="36" height="32"/><text class="v" x="140.0" y="53" text-anchor="middle">2</text><rect class="on" x="122" y="64" width="36" height="32"/><text class="v" x="140.0" y="85" text-anchor="middle">5</text><rect class="c" x="122" y="96" width="36" height="32"/><text class="v" x="140.0" y="117" text-anchor="middle"></text><text class="i" x="140.0" y="149" text-anchor="middle"></text><text x="140.0" y="181" text-anchor="middle">✕</text><text class="b" x="176.0" y="21" text-anchor="middle">2</text><rect class="ok" x="158" y="32" width="36" height="32"/><text class="v" x="176.0" y="53" text-anchor="middle">2</text><rect class="c" x="158" y="64" width="36" height="32"/><text class="v" x="176.0" y="85" text-anchor="middle">5</text><rect class="c" x="158" y="96" width="36" height="32"/><text class="v" x="176.0" y="117" text-anchor="middle"></text><text class="i" x="176.0" y="149" text-anchor="middle"></text><text x="176.0" y="181" text-anchor="middle"></text><text class="b" x="212.0" y="21" text-anchor="middle">7</text><rect class="c" x="194" y="32" width="36" height="32"/><text class="v" x="212.0" y="53" text-anchor="middle">2</text><rect class="c" x="194" y="64" width="36" height="32"/><text class="v" x="212.0" y="85" text-anchor="middle">5</text><rect class="on" x="194" y="96" width="36" height="32"/><text class="v" x="212.0" y="117" text-anchor="middle">7</text><text class="i" x="212.0" y="149" text-anchor="middle"></text><text x="212.0" y="181" text-anchor="middle">✕</text><text class="b" x="248.0" y="21" text-anchor="middle">3</text><rect class="c" x="230" y="32" width="36" height="32"/><text class="v" x="248.0" y="53" text-anchor="middle">2</text><rect class="on" x="230" y="64" width="36" height="32"/><text class="v" x="248.0" y="85" text-anchor="middle">3</text><rect class="c" x="230" y="96" width="36" height="32"/><text class="v" x="248.0" y="117" text-anchor="middle">7</text><text class="i" x="248.0" y="149" text-anchor="middle">5</text><text x="248.0" y="181" text-anchor="middle">✕</text><text class="b" x="284.0" y="21" text-anchor="middle">6</text><rect class="on" x="266" y="32" width="36" height="32"/><text class="v" x="284.0" y="53" text-anchor="middle">6</text><rect class="c" x="266" y="64" width="36" height="32"/><text class="v" x="284.0" y="85" text-anchor="middle">3</text><rect class="c" x="266" y="96" width="36" height="32"/><text class="v" x="284.0" y="117" text-anchor="middle">7</text><text class="i" x="284.0" y="149" text-anchor="middle">2</text><text x="284.0" y="181" text-anchor="middle">✕</text><text class="b" x="320.0" y="21" text-anchor="middle">4</text><rect class="c" x="302" y="32" width="36" height="32"/><text class="v" x="320.0" y="53" text-anchor="middle">6</text><rect class="c" x="302" y="64" width="36" height="32"/><text class="v" x="320.0" y="85" text-anchor="middle">3</text><rect class="on" x="302" y="96" width="36" height="32"/><text class="v" x="320.0" y="117" text-anchor="middle">4</text><text class="i" x="320.0" y="149" text-anchor="middle">7</text><text x="320.0" y="181" text-anchor="middle">✕</text><text class="b" x="356.0" y="21" text-anchor="middle">6</text><rect class="ok" x="338" y="32" width="36" height="32"/><text class="v" x="356.0" y="53" text-anchor="middle">6</text><rect class="c" x="338" y="64" width="36" height="32"/><text class="v" x="356.0" y="85" text-anchor="middle">3</text><rect class="c" x="338" y="96" width="36" height="32"/><text class="v" x="356.0" y="117" text-anchor="middle">4</text><text class="i" x="356.0" y="149" text-anchor="middle"></text><text x="356.0" y="181" text-anchor="middle"></text><text class="b" x="392.0" y="21" text-anchor="middle">5</text><rect class="c" x="374" y="32" width="36" height="32"/><text class="v" x="392.0" y="53" text-anchor="middle">6</text><rect class="on" x="374" y="64" width="36" height="32"/><text class="v" x="392.0" y="85" text-anchor="middle">5</text><rect class="c" x="374" y="96" width="36" height="32"/><text class="v" x="392.0" y="117" text-anchor="middle">4</text><text class="i" x="392.0" y="149" text-anchor="middle">3</text><text x="392.0" y="181" text-anchor="middle">✕</text><text class="b" x="428.0" y="21" text-anchor="middle">4</text><rect class="c" x="410" y="32" width="36" height="32"/><text class="v" x="428.0" y="53" text-anchor="middle">6</text><rect class="c" x="410" y="64" width="36" height="32"/><text class="v" x="428.0" y="85" text-anchor="middle">5</text><rect class="ok" x="410" y="96" width="36" height="32"/><text class="v" x="428.0" y="117" text-anchor="middle">4</text><text class="i" x="428.0" y="149" text-anchor="middle"></text><text x="428.0" y="181" text-anchor="middle"></text><text class="b" x="464.0" y="21" text-anchor="middle">2</text><rect class="on" x="446" y="32" width="36" height="32"/><text class="v" x="464.0" y="53" text-anchor="middle">2</text><rect class="c" x="446" y="64" width="36" height="32"/><text class="v" x="464.0" y="85" text-anchor="middle">5</text><rect class="c" x="446" y="96" width="36" height="32"/><text class="v" x="464.0" y="117" text-anchor="middle">4</text><text class="i" x="464.0" y="149" text-anchor="middle">6</text><text x="464.0" y="181" text-anchor="middle">✕</text><text class="b" x="500.0" y="21" text-anchor="middle">3</text><rect class="c" x="482" y="32" width="36" height="32"/><text class="v" x="500.0" y="53" text-anchor="middle">2</text><rect class="on" x="482" y="64" width="36" height="32"/><text class="v" x="500.0" y="85" text-anchor="middle">3</text><rect class="c" x="482" y="96" width="36" height="32"/><text class="v" x="500.0" y="117" text-anchor="middle">4</text><text class="i" x="500.0" y="149" text-anchor="middle">5</text><text x="500.0" y="181" text-anchor="middle">✕</text><text class="b" x="536.0" y="21" text-anchor="middle">1</text><rect class="c" x="518" y="32" width="36" height="32"/><text class="v" x="536.0" y="53" text-anchor="middle">2</text><rect class="c" x="518" y="64" width="36" height="32"/><text class="v" x="536.0" y="85" text-anchor="middle">3</text><rect class="on" x="518" y="96" width="36" height="32"/><text class="v" x="536.0" y="117" text-anchor="middle">1</text><text class="i" x="536.0" y="149" text-anchor="middle">4</text><text x="536.0" y="181" text-anchor="middle">✕</text></svg>
```

LRU có **10 lỗi trang**.

### Tối ưu: bỏ trang lâu được dùng lại nhất

Khi cần chỗ, nhìn **về sau**, trang nào còn lâu mới dùng lại, hoặc không dùng nữa, thì bỏ.

```svg
<svg viewBox="0 0 558 196" width="558" height="196" role="img" aria-label="Bảng thay trang OPT"><text x="0" y="21">Truy xuất</text><text x="0" y="53">Khung 1</text><text x="0" y="85">Khung 2</text><text x="0" y="117">Khung 3</text><text x="0" y="149">Bỏ trang</text><text x="0" y="181">Lỗi</text><text class="b" x="104.0" y="21" text-anchor="middle">2</text><rect class="on" x="86" y="32" width="36" height="32"/><text class="v" x="104.0" y="53" text-anchor="middle">2</text><rect class="c" x="86" y="64" width="36" height="32"/><text class="v" x="104.0" y="85" text-anchor="middle"></text><rect class="c" x="86" y="96" width="36" height="32"/><text class="v" x="104.0" y="117" text-anchor="middle"></text><text class="i" x="104.0" y="149" text-anchor="middle"></text><text x="104.0" y="181" text-anchor="middle">✕</text><text class="b" x="140.0" y="21" text-anchor="middle">5</text><rect class="c" x="122" y="32" width="36" height="32"/><text class="v" x="140.0" y="53" text-anchor="middle">2</text><rect class="on" x="122" y="64" width="36" height="32"/><text class="v" x="140.0" y="85" text-anchor="middle">5</text><rect class="c" x="122" y="96" width="36" height="32"/><text class="v" x="140.0" y="117" text-anchor="middle"></text><text class="i" x="140.0" y="149" text-anchor="middle"></text><text x="140.0" y="181" text-anchor="middle">✕</text><text class="b" x="176.0" y="21" text-anchor="middle">2</text><rect class="ok" x="158" y="32" width="36" height="32"/><text class="v" x="176.0" y="53" text-anchor="middle">2</text><rect class="c" x="158" y="64" width="36" height="32"/><text class="v" x="176.0" y="85" text-anchor="middle">5</text><rect class="c" x="158" y="96" width="36" height="32"/><text class="v" x="176.0" y="117" text-anchor="middle"></text><text class="i" x="176.0" y="149" text-anchor="middle"></text><text x="176.0" y="181" text-anchor="middle"></text><text class="b" x="212.0" y="21" text-anchor="middle">7</text><rect class="c" x="194" y="32" width="36" height="32"/><text class="v" x="212.0" y="53" text-anchor="middle">2</text><rect class="c" x="194" y="64" width="36" height="32"/><text class="v" x="212.0" y="85" text-anchor="middle">5</text><rect class="on" x="194" y="96" width="36" height="32"/><text class="v" x="212.0" y="117" text-anchor="middle">7</text><text class="i" x="212.0" y="149" text-anchor="middle"></text><text x="212.0" y="181" text-anchor="middle">✕</text><text class="b" x="248.0" y="21" text-anchor="middle">3</text><rect class="c" x="230" y="32" width="36" height="32"/><text class="v" x="248.0" y="53" text-anchor="middle">2</text><rect class="c" x="230" y="64" width="36" height="32"/><text class="v" x="248.0" y="85" text-anchor="middle">5</text><rect class="on" x="230" y="96" width="36" height="32"/><text class="v" x="248.0" y="117" text-anchor="middle">3</text><text class="i" x="248.0" y="149" text-anchor="middle">7</text><text x="248.0" y="181" text-anchor="middle">✕</text><text class="b" x="284.0" y="21" text-anchor="middle">6</text><rect class="c" x="266" y="32" width="36" height="32"/><text class="v" x="284.0" y="53" text-anchor="middle">2</text><rect class="c" x="266" y="64" width="36" height="32"/><text class="v" x="284.0" y="85" text-anchor="middle">5</text><rect class="on" x="266" y="96" width="36" height="32"/><text class="v" x="284.0" y="117" text-anchor="middle">6</text><text class="i" x="284.0" y="149" text-anchor="middle">3</text><text x="284.0" y="181" text-anchor="middle">✕</text><text class="b" x="320.0" y="21" text-anchor="middle">4</text><rect class="on" x="302" y="32" width="36" height="32"/><text class="v" x="320.0" y="53" text-anchor="middle">4</text><rect class="c" x="302" y="64" width="36" height="32"/><text class="v" x="320.0" y="85" text-anchor="middle">5</text><rect class="c" x="302" y="96" width="36" height="32"/><text class="v" x="320.0" y="117" text-anchor="middle">6</text><text class="i" x="320.0" y="149" text-anchor="middle">2</text><text x="320.0" y="181" text-anchor="middle">✕</text><text class="b" x="356.0" y="21" text-anchor="middle">6</text><rect class="c" x="338" y="32" width="36" height="32"/><text class="v" x="356.0" y="53" text-anchor="middle">4</text><rect class="c" x="338" y="64" width="36" height="32"/><text class="v" x="356.0" y="85" text-anchor="middle">5</text><rect class="ok" x="338" y="96" width="36" height="32"/><text class="v" x="356.0" y="117" text-anchor="middle">6</text><text class="i" x="356.0" y="149" text-anchor="middle"></text><text x="356.0" y="181" text-anchor="middle"></text><text class="b" x="392.0" y="21" text-anchor="middle">5</text><rect class="c" x="374" y="32" width="36" height="32"/><text class="v" x="392.0" y="53" text-anchor="middle">4</text><rect class="ok" x="374" y="64" width="36" height="32"/><text class="v" x="392.0" y="85" text-anchor="middle">5</text><rect class="c" x="374" y="96" width="36" height="32"/><text class="v" x="392.0" y="117" text-anchor="middle">6</text><text class="i" x="392.0" y="149" text-anchor="middle"></text><text x="392.0" y="181" text-anchor="middle"></text><text class="b" x="428.0" y="21" text-anchor="middle">4</text><rect class="ok" x="410" y="32" width="36" height="32"/><text class="v" x="428.0" y="53" text-anchor="middle">4</text><rect class="c" x="410" y="64" width="36" height="32"/><text class="v" x="428.0" y="85" text-anchor="middle">5</text><rect class="c" x="410" y="96" width="36" height="32"/><text class="v" x="428.0" y="117" text-anchor="middle">6</text><text class="i" x="428.0" y="149" text-anchor="middle"></text><text x="428.0" y="181" text-anchor="middle"></text><text class="b" x="464.0" y="21" text-anchor="middle">2</text><rect class="on" x="446" y="32" width="36" height="32"/><text class="v" x="464.0" y="53" text-anchor="middle">2</text><rect class="c" x="446" y="64" width="36" height="32"/><text class="v" x="464.0" y="85" text-anchor="middle">5</text><rect class="c" x="446" y="96" width="36" height="32"/><text class="v" x="464.0" y="117" text-anchor="middle">6</text><text class="i" x="464.0" y="149" text-anchor="middle">4</text><text x="464.0" y="181" text-anchor="middle">✕</text><text class="b" x="500.0" y="21" text-anchor="middle">3</text><rect class="on" x="482" y="32" width="36" height="32"/><text class="v" x="500.0" y="53" text-anchor="middle">3</text><rect class="c" x="482" y="64" width="36" height="32"/><text class="v" x="500.0" y="85" text-anchor="middle">5</text><rect class="c" x="482" y="96" width="36" height="32"/><text class="v" x="500.0" y="117" text-anchor="middle">6</text><text class="i" x="500.0" y="149" text-anchor="middle">2</text><text x="500.0" y="181" text-anchor="middle">✕</text><text class="b" x="536.0" y="21" text-anchor="middle">1</text><rect class="on" x="518" y="32" width="36" height="32"/><text class="v" x="536.0" y="53" text-anchor="middle">1</text><rect class="c" x="518" y="64" width="36" height="32"/><text class="v" x="536.0" y="85" text-anchor="middle">5</text><rect class="c" x="518" y="96" width="36" height="32"/><text class="v" x="536.0" y="117" text-anchor="middle">6</text><text class="i" x="536.0" y="149" text-anchor="middle">3</text><text x="536.0" y="181" text-anchor="middle">✕</text></svg>
```

Tối ưu có **9 lỗi trang**.

### So sánh

Hai thuật toán khác nhau ở lần thứ 9: tối ưu còn giữ trang 5 nên không lỗi, LRU đã bỏ mất trang 5.

> **Nhớ:** tối ưu luôn cho ít lỗi nhất nhưng không cài đặt được trong thực tế vì cần biết trước tương lai. Nó dùng làm mốc để so sánh.

## q-os-exam-ck20221-fcfsdisk

**FCFS:** phục vụ đúng thứ tự trong hàng đợi, không sắp xếp lại.

```svg
<svg viewBox="0 0 580 235" width="580" height="235" role="img" aria-label="Đường đi của đầu từ"><line class="z" x1="30" x2="552" y1="30" y2="30"/><text class="i" x="30" y="20" text-anchor="middle">0</text><text class="i" x="138" y="20" text-anchor="middle">6</text><text class="i" x="192" y="20" text-anchor="middle">9</text><text class="i" x="264" y="20" text-anchor="middle">13</text><text class="i" x="300" y="20" text-anchor="middle">15</text><text class="i" x="354" y="20" text-anchor="middle">18</text><text class="i" x="372" y="20" text-anchor="middle">19</text><text class="i" x="480" y="20" text-anchor="middle">25</text><text class="i" x="552" y="20" text-anchor="middle">29</text><path class="lm" d="M300 44L192 74L372 104L264 134L480 164L138 194L354 224"/><circle class="ptr" cx="300" cy="44" r="5"/><circle class="pt" cx="192" cy="74" r="5"/><circle class="pt" cx="372" cy="104" r="5"/><circle class="pt" cx="264" cy="134" r="5"/><circle class="pt" cx="480" cy="164" r="5"/><circle class="pt" cx="138" cy="194" r="5"/><circle class="pt" cx="354" cy="224" r="5"/></svg>
```

| Từ | Đến | Quãng đường |
|---|---|---|
| 15 | 9 | 6 |
| 9 | 19 | 10 |
| 19 | 13 | 6 |
| 13 | 25 | 12 |
| 25 | 6 | 19 |
| 6 | 18 | 12 |

$$6+10+6+12+19+12=65$$

Vậy đầu từ dịch chuyển tổng cộng **65 cylinder**.

> **Dễ nhầm:** đề cho cylinder vừa phục vụ là 12 để biết đầu từ đang đi lên. Thông tin này chỉ dùng cho SCAN, C-SCAN, LOOK, không dùng cho FCFS. Không cộng đoạn từ 12 đến 15.

## q-os-exam-ck20241-buddy

**Buddy:** bộ nhớ chỉ được chia đôi liên tiếp, nên mỗi yêu cầu nhận khối $2^k$ **nhỏ nhất đủ chứa**. Phần thừa trong khối là phân đoạn trong.

### Cấp từng yêu cầu

1. **14K** cần khối 16K. Chia đôi 256 → 128 → 64 → 32 → 16, lấy khối 0 đến 16.
2. **26K** cần khối 32K. Khối 32 đến 64 đang rảnh sau lần chia trên, lấy luôn.
3. **9K** cần khối 16K. Khối 16 đến 32 đang rảnh, lấy luôn.
4. **44K** cần khối 64K. Lấy khối 64 đến 128.

### Trạng thái bộ nhớ

```svg
<svg viewBox="0 0 670 80" width="670" height="80" role="img" aria-label="Trạng thái bộ nhớ"><rect class="ok" x="10.0" y="10" width="40.0" height="46"/><text x="30.0" y="38" text-anchor="middle">14</text><text class="i" x="10.0" y="74" text-anchor="middle">0</text><rect class="ok" x="50.0" y="10" width="40.0" height="46"/><text x="70.0" y="38" text-anchor="middle">9</text><text class="i" x="50.0" y="74" text-anchor="middle">16</text><rect class="ok" x="90.0" y="10" width="80.0" height="46"/><text x="130.0" y="38" text-anchor="middle">26</text><text class="i" x="90.0" y="74" text-anchor="middle">32</text><rect class="ok" x="170.0" y="10" width="160.0" height="46"/><text x="250.0" y="38" text-anchor="middle">44</text><text class="i" x="170.0" y="74" text-anchor="middle">64</text><rect class="dim" x="330.0" y="10" width="320.0" height="46"/><text x="490.0" y="38" text-anchor="middle">trống</text><text class="i" x="330.0" y="74" text-anchor="middle">128</text><text class="i" x="650" y="74" text-anchor="middle">256</text></svg>
```

Đơn vị là K, số trong ô là lượng thật sự dùng.

### Tính phần lãng phí

| Yêu cầu | Khối cấp | Thừa |
|---|---|---|
| 14 | 16 | 2 |
| 26 | 32 | 6 |
| 9 | 16 | 7 |
| 44 | 64 | 20 |
| **Tổng** | 128 | **35** |

> **Mẹo kiểm tra:** tổng khối cấp trừ tổng yêu cầu là $128-93=35$.

Đề yêu cầu chỉ ghi giá trị, nên điền **35**.

## q-os-exam-gk-hai-D3-TL1

**Buddy:** bộ nhớ chỉ được chia đôi liên tiếp, nên mỗi yêu cầu nhận khối $2^k$ **nhỏ nhất đủ chứa**. Phần thừa trong khối là phân đoạn trong.

### Cấp từng yêu cầu

1. **14K** cần khối 16K. Chia đôi 256 → 128 → 64 → 32 → 16, lấy khối 0 đến 16.
2. **26K** cần khối 32K. Khối 32 đến 64 đang rảnh sau lần chia trên, lấy luôn.
3. **9K** cần khối 16K. Khối 16 đến 32 đang rảnh, lấy luôn.
4. **44K** cần khối 64K. Lấy khối 64 đến 128.

### Trạng thái bộ nhớ

```svg
<svg viewBox="0 0 670 80" width="670" height="80" role="img" aria-label="Trạng thái bộ nhớ"><rect class="ok" x="10.0" y="10" width="40.0" height="46"/><text x="30.0" y="38" text-anchor="middle">14</text><text class="i" x="10.0" y="74" text-anchor="middle">0</text><rect class="ok" x="50.0" y="10" width="40.0" height="46"/><text x="70.0" y="38" text-anchor="middle">9</text><text class="i" x="50.0" y="74" text-anchor="middle">16</text><rect class="ok" x="90.0" y="10" width="80.0" height="46"/><text x="130.0" y="38" text-anchor="middle">26</text><text class="i" x="90.0" y="74" text-anchor="middle">32</text><rect class="ok" x="170.0" y="10" width="160.0" height="46"/><text x="250.0" y="38" text-anchor="middle">44</text><text class="i" x="170.0" y="74" text-anchor="middle">64</text><rect class="dim" x="330.0" y="10" width="320.0" height="46"/><text x="490.0" y="38" text-anchor="middle">trống</text><text class="i" x="330.0" y="74" text-anchor="middle">128</text><text class="i" x="650" y="74" text-anchor="middle">256</text></svg>
```

Đơn vị là K, số trong ô là lượng thật sự dùng.

### Tính phần lãng phí

| Yêu cầu | Khối cấp | Thừa |
|---|---|---|
| 14 | 16 | 2 |
| 26 | 32 | 6 |
| 9 | 16 | 7 |
| 44 | 64 | 20 |
| **Tổng** | 128 | **35** |

> **Mẹo kiểm tra:** tổng khối cấp trừ tổng yêu cầu là $128-93=35$.

Tổng phí tổn do phân đoạn trong là **35K**.

## q-os-ol-tuluan-1

### a) Vùng nhớ vật lý

Đoạn bắt đầu tại Base và kết thúc tại $Base+Limit-1$.

```svg
<svg viewBox="0 0 650 100" width="650" height="100" role="img" aria-label="Vùng nhớ vật lý của bốn đoạn"><rect class="dim" x="10" y="10" width="630" height="46"/><rect class="ok" x="70" y="10" width="59" height="46"/><text x="100" y="38" text-anchor="middle">Đoạn 2</text><text class="i" x="70" y="74" text-anchor="middle">200</text><text class="i" x="129" y="92" text-anchor="middle">397</text><rect class="ok" x="190" y="10" width="77" height="46"/><text x="228" y="38" text-anchor="middle">Đoạn 0</text><text class="i" x="190" y="74" text-anchor="middle">600</text><text class="i" x="267" y="92" text-anchor="middle">855</text><rect class="ok" x="280" y="10" width="181" height="46"/><text x="371" y="38" text-anchor="middle">Đoạn 3</text><text class="i" x="280" y="74" text-anchor="middle">900</text><text class="i" x="461" y="92" text-anchor="middle">1503</text><rect class="ok" x="490" y="10" width="127" height="46"/><text x="553" y="38" text-anchor="middle">Đoạn 1</text><text class="i" x="490" y="74" text-anchor="middle">1600</text><text class="i" x="617" y="92" text-anchor="middle">2021</text></svg>
```

| Đoạn | Từ | Đến |
|---|---|---|
| 2 | 200 | 200+198−1 = 397 |
| 0 | 600 | 600+256−1 = 855 |
| 3 | 900 | 900+604−1 = 1503 |
| 1 | 1600 | 1600+422−1 = 2021 |

Phần xám nằm ngoài bốn đoạn.

### b) Đổi địa chỉ logic

Với địa chỉ $(s,d)$:

1. So $d$ với Limit của đoạn $s$. Nếu $d\ge Limit$ thì **lỗi bảo vệ**.
2. Nếu hợp lệ, địa chỉ vật lý bằng $Base+d$.

| Logic | Kiểm tra | Kết quả |
|---|---|---|
| (0, 198) | 198 < 256, hợp lệ | 600 + 198 = **798** |
| (2, 156) | 156 < 198, hợp lệ | 200 + 156 = **356** |
| (1, 530) | 530 ≥ 422, vượt giới hạn | **Lỗi** |
| (3, 444) | 444 < 604, hợp lệ | 900 + 444 = **1344** |
| (0, 222) | 222 < 256, hợp lệ | 600 + 222 = **822** |

> **Dễ nhầm:** với địa chỉ (1, 530), không được ghi 1600 + 530 = 2130. Phải kiểm tra giới hạn trước khi cộng.

## q-os-ol-tuluan-4.1

### Cách làm

- **CPU** dùng SJF có thu hồi: tiến trình mới vào hàng đợi mà ngắn hơn phần **còn lại** của tiến trình đang chạy thì giành CPU.
- **R1, R2** dùng FIFO: ai xin trước dùng trước, đã dùng thì dùng tới xong.
- Kẻ ba hàng CPU, R1, R2 trên cùng một trục thời gian, điền từ trái sang. Tiến trình xong CPU thì sang hàng tài nguyên, xong tài nguyên thì quay lại hàng CPU.

### Sơ đồ

```svg
<svg viewBox="0 0 677 162" width="677" height="162" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="661" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="44.3" height="36"/><text x="63.1" y="27" text-anchor="middle">P1</text><rect class="ok" x="85.3" y="4" width="22.1" height="36"/><text x="96.4" y="27" text-anchor="middle">P2</text><rect class="c" x="107.4" y="4" width="88.6" height="36"/><text x="151.7" y="27" text-anchor="middle">P1</text><rect class="on" x="218.1" y="4" width="88.6" height="36"/><text x="262.4" y="27" text-anchor="middle">P3</text><rect class="c" x="306.7" y="4" width="44.3" height="36"/><text x="328.9" y="27" text-anchor="middle">P4</text><rect class="c" x="351.0" y="4" width="44.3" height="36"/><text x="373.1" y="27" text-anchor="middle">P1</text><rect class="on" x="395.3" y="4" width="44.3" height="36"/><text x="417.4" y="27" text-anchor="middle">P3</text><rect class="ok" x="439.6" y="4" width="66.4" height="36"/><text x="472.8" y="27" text-anchor="middle">P2</text><rect class="c" x="506.0" y="4" width="22.1" height="36"/><text x="517.1" y="27" text-anchor="middle">P4</text><text x="0" y="73">R1</text><line class="z" x1="41" x2="661" y1="86" y2="86"/><rect class="c" x="196.0" y="50" width="110.7" height="36"/><text x="251.4" y="73" text-anchor="middle">P1</text><rect class="on" x="306.7" y="50" width="66.4" height="36"/><text x="339.9" y="73" text-anchor="middle">P3</text><rect class="c" x="395.3" y="50" width="44.3" height="36"/><text x="417.4" y="73" text-anchor="middle">P1</text><rect class="ok" x="506.0" y="50" width="88.6" height="36"/><text x="550.3" y="73" text-anchor="middle">P2</text><text x="0" y="119">R2</text><line class="z" x1="41" x2="661" y1="132" y2="132"/><rect class="ok" x="107.4" y="96" width="155.0" height="36"/><text x="184.9" y="119" text-anchor="middle">P2</text><rect class="c" x="351.0" y="96" width="155.0" height="36"/><text x="428.5" y="119" text-anchor="middle">P4</text><rect class="on" x="506.0" y="96" width="66.4" height="36"/><text x="539.2" y="119" text-anchor="middle">P3</text><rect class="c" x="572.4" y="96" width="88.6" height="36"/><text x="616.7" y="119" text-anchor="middle">P4</text><text class="i" x="41.0" y="158" text-anchor="middle">0</text><text class="i" x="85.3" y="158" text-anchor="middle">2</text><text class="i" x="107.4" y="158" text-anchor="middle">3</text><text class="i" x="196.0" y="158" text-anchor="middle">7</text><text class="i" x="218.1" y="158" text-anchor="middle">8</text><text class="i" x="262.4" y="158" text-anchor="middle">10</text><text class="i" x="306.7" y="158" text-anchor="middle">12</text><text class="i" x="351.0" y="158" text-anchor="middle">14</text><text class="i" x="373.1" y="158" text-anchor="middle">15</text><text class="i" x="395.3" y="158" text-anchor="middle">16</text><text class="i" x="439.6" y="158" text-anchor="middle">18</text><text class="i" x="506.0" y="158" text-anchor="middle">21</text><text class="i" x="528.1" y="158" text-anchor="middle">22</text><text class="i" x="572.4" y="158" text-anchor="middle">24</text><text class="i" x="594.6" y="158" text-anchor="middle">25</text><text class="i" x="661.0" y="158" text-anchor="middle">28</text></svg>
```

### Giải thích từng mốc

| Lúc | Sự kiện |
|---|---|
| 2 | P2 đến, cần 1 < 4 còn lại của P1, giành CPU |
| 3 | P2 sang R2, P1 chạy tiếp |
| 7 | P1 sang R1, CPU rỗi tới lúc P3 đến |
| 10 | P2 xong R2, quay lại CPU cần 3. P3 còn 2 nên chạy tiếp |
| 12 | P3 xong. P1 cần 2, P4 cần 2, P2 cần 3. P4 vào hàng đợi trước P1 nên chạy trước |
| 14 | P1 chạy. P4 sang R2 |
| 16 | P3 vừa xong R1 lúc 15, cần 2 < 3 của P2 nên chạy trước |
| 18 | P2 được chạy, sau đó dùng R1 từ 21 đến 25 |
| 21 | P3 dùng R2 trước, P4 chờ tới 24 |

### Kết quả

| Tiến trình | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| Kết thúc | 18 | 25 | 24 | 28 |

> **Dễ nhầm:** quên rằng khi tiến trình đang dùng R1 hoặc R2 thì CPU rảnh cho tiến trình khác. Ba hàng chạy song song.

## q-os-ol-tuluan-4.2

### Cách làm

- **CPU** dùng SJF có thu hồi: tiến trình mới vào hàng đợi mà ngắn hơn phần **còn lại** của tiến trình đang chạy thì giành CPU.
- **R1, R2** dùng FIFO: ai xin trước dùng trước, đã dùng thì dùng tới xong.
- Kẻ ba hàng CPU, R1, R2 trên cùng một trục thời gian, điền từ trái sang. Tiến trình xong CPU thì sang hàng tài nguyên, xong tài nguyên thì quay lại hàng CPU.

### Sơ đồ

```svg
<svg viewBox="0 0 677 162" width="677" height="162" role="img" aria-label="Sơ đồ thời gian"><text x="0" y="27">CPU</text><line class="z" x1="41" x2="661" y1="40" y2="40"/><rect class="c" x="41.0" y="4" width="40.0" height="36"/><text x="61.0" y="27" text-anchor="middle">P1</text><rect class="ok" x="81.0" y="4" width="20.0" height="36"/><text x="91.0" y="27" text-anchor="middle">P2</text><rect class="c" x="101.0" y="4" width="140.0" height="36"/><text x="171.0" y="27" text-anchor="middle">P1</text><rect class="on" x="241.0" y="4" width="20.0" height="36"/><text x="251.0" y="27" text-anchor="middle">P3</text><rect class="ok" x="261.0" y="4" width="60.0" height="36"/><text x="291.0" y="27" text-anchor="middle">P2</text><rect class="c" x="321.0" y="4" width="40.0" height="36"/><text x="341.0" y="27" text-anchor="middle">P4</text><rect class="c" x="361.0" y="4" width="40.0" height="36"/><text x="381.0" y="27" text-anchor="middle">P1</text><rect class="on" x="401.0" y="4" width="80.0" height="36"/><text x="441.0" y="27" text-anchor="middle">P3</text><rect class="c" x="501.0" y="4" width="20.0" height="36"/><text x="511.0" y="27" text-anchor="middle">P4</text><rect class="on" x="561.0" y="4" width="40.0" height="36"/><text x="581.0" y="27" text-anchor="middle">P3</text><text x="0" y="73">R1</text><line class="z" x1="41" x2="661" y1="86" y2="86"/><rect class="c" x="241.0" y="50" width="100.0" height="36"/><text x="291.0" y="73" text-anchor="middle">P1</text><rect class="c" x="401.0" y="50" width="40.0" height="36"/><text x="421.0" y="73" text-anchor="middle">P1</text><rect class="on" x="481.0" y="50" width="80.0" height="36"/><text x="521.0" y="73" text-anchor="middle">P3</text><rect class="on" x="601.0" y="50" width="60.0" height="36"/><text x="631.0" y="73" text-anchor="middle">P3</text><text x="0" y="119">R2</text><line class="z" x1="41" x2="661" y1="132" y2="132"/><rect class="ok" x="101.0" y="96" width="160.0" height="36"/><text x="181.0" y="119" text-anchor="middle">P2</text><rect class="c" x="361.0" y="96" width="140.0" height="36"/><text x="431.0" y="119" text-anchor="middle">P4</text><rect class="c" x="521.0" y="96" width="80.0" height="36"/><text x="561.0" y="119" text-anchor="middle">P4</text><text class="i" x="41.0" y="158" text-anchor="middle">0</text><text class="i" x="81.0" y="158" text-anchor="middle">2</text><text class="i" x="101.0" y="158" text-anchor="middle">3</text><text class="i" x="241.0" y="158" text-anchor="middle">10</text><text class="i" x="261.0" y="158" text-anchor="middle">11</text><text class="i" x="321.0" y="158" text-anchor="middle">14</text><text class="i" x="341.0" y="158" text-anchor="middle">15</text><text class="i" x="361.0" y="158" text-anchor="middle">16</text><text class="i" x="401.0" y="158" text-anchor="middle">18</text><text class="i" x="441.0" y="158" text-anchor="middle">20</text><text class="i" x="481.0" y="158" text-anchor="middle">22</text><text class="i" x="501.0" y="158" text-anchor="middle">23</text><text class="i" x="521.0" y="158" text-anchor="middle">24</text><text class="i" x="561.0" y="158" text-anchor="middle">26</text><text class="i" x="601.0" y="158" text-anchor="middle">28</text><text class="i" x="661.0" y="158" text-anchor="middle">31</text></svg>
```

### Giải thích từng mốc

| Lúc | Sự kiện |
|---|---|
| 2 | P2 đến, cần 1 < 7 còn lại của P1, giành CPU |
| 3 | P2 sang R2, P1 chạy tiếp |
| 6 | P3 đến, cần 5. P1 còn 4 nên vẫn chạy |
| 10 | P1 sang R1, P3 được chạy |
| 11 | P2 xong R2, cần 3 < 4 còn lại của P3, giành CPU |
| 12 | P4 đến, cần 2, bằng phần còn lại của P2. Bằng nhau nên giữ P2 |
| 14 | P2 xong hẳn. P4 cần 2 < 4 nên chạy trước P3 |
| 16 | P1 vừa xong R1 lúc 15, cần 2 < 4 nên chạy trước P3 |
| 18 | P3 chạy nốt 4, rồi dùng R1 từ 22 đến 26 |
| 23 | P4 xong R2, chạy 1 rồi dùng R2 từ 24 đến 28 |
| 26 | P3 chạy 2, dùng R1 từ 28 đến 31 |

### Kết quả

| Tiến trình | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| Kết thúc | 20 | 14 | 31 | 28 |

> **Dễ nhầm:** quên rằng khi tiến trình đang dùng R1 hoặc R2 thì CPU rảnh cho tiến trình khác. Ba hàng chạy song song.

## q-os-note-hai-68

**Ba bước của thuật toán Banker khi có yêu cầu:**

1. Yêu cầu phải ≤ Need của tiến trình và ≤ Available.
2. Cấp **thử**: Available giảm, Allocation tăng, Need giảm.
3. Tìm dãy an toàn. Tìm được thì cấp thật, không được thì phải đợi.

### Bước 1: kiểm tra yêu cầu

- Đã cấp tổng cộng (7, 2, 4), nên Available = (10, 5, 7) − (7, 2, 4) = (3, 3, 3).
- Need của P2 = (3, 2, 2) − (2, 0, 0) = (1, 2, 2).
- Yêu cầu (1, 0, 2) ≤ (1, 2, 2) và ≤ (3, 3, 3), hợp lệ.

### Bước 2: cấp thử

Available = (3, 3, 3) − (1, 0, 2) = **(2, 3, 1)**.

| | Allocation | Need |
|---|---|---|
| P1 | (0, 1, 0) | (7, 4, 3) |
| P2 | (3, 0, 2) | (0, 2, 0) |
| P3 | (3, 0, 2) | (6, 0, 0) |
| P4 | (2, 1, 1) | (0, 1, 1) |
| P5 | (0, 0, 1) | (4, 3, 2) |

### Bước 3: tìm dãy an toàn

| Tiến trình | Need ≤ Work? | Trả lại | Work mới |
|---|---|---|---|
| P2 | (0, 2, 0) ≤ (2, 3, 1) | + (3, 0, 2) | (5, 3, 3) |
| P4 | (0, 1, 1) ≤ (5, 3, 3) | + (2, 1, 1) | (7, 4, 4) |
| P5 | (4, 3, 2) ≤ (7, 4, 4) | + (0, 0, 1) | (7, 4, 5) |
| P1 | (7, 4, 3) ≤ (7, 4, 5) | + (0, 1, 0) | (7, 5, 5) |
| P3 | (6, 0, 0) ≤ (7, 5, 5) | + (3, 0, 2) | (10, 5, 7) |

Mọi tiến trình đều kết thúc được, Work cuối (10, 5, 7) đúng bằng tổng tài nguyên.

**Kết luận:** hệ thống **an toàn**, chuỗi an toàn P2 → P4 → P5 → P1 → P3. Yêu cầu được chấp nhận.

> **Mẹo:** Work cuối cùng phải bằng tổng tài nguyên. Không bằng là đã cộng sai ở đâu đó.

## q-os-ol-tuluan-5.1

**Ba bước của thuật toán Banker khi có yêu cầu:**

1. Yêu cầu phải ≤ Need của tiến trình và ≤ Available.
2. Cấp **thử**: Available giảm, Allocation tăng, Need giảm.
3. Tìm dãy an toàn. Tìm được thì cấp thật, không được thì phải đợi.

### Bước 1: kiểm tra yêu cầu

- Need của P2 = (8, 5, 3) − (3, 2, 1) = (5, 3, 2).
- Yêu cầu (1, 0, 1) ≤ (5, 3, 2) và ≤ Available (6, 2, 2), hợp lệ.

### Bước 2: cấp thử

Available = (6, 2, 2) − (1, 0, 1) = **(5, 2, 1)**.

| | Allocation | Need |
|---|---|---|
| P1 | (3, 0, 1) | (6, 7, 3) |
| P2 | (4, 2, 2) | (4, 3, 1) |
| P3 | (2, 1, 3) | (4, 2, 1) |
| P4 | (0, 3, 2) | (9, 3, 1) |
| P5 | (1, 1, 2) | (6, 3, 3) |

### Bước 3: tìm dãy an toàn

Với Work = (5, 2, 1), chỉ P3 có Need vừa đủ nên bắt đầu từ P3.

| Tiến trình | Need ≤ Work? | Trả lại | Work mới |
|---|---|---|---|
| P3 | (4, 2, 1) ≤ (5, 2, 1) | + (2, 1, 3) | (7, 3, 4) |
| P5 | (6, 3, 3) ≤ (7, 3, 4) | + (1, 1, 2) | (8, 4, 6) |
| P2 | (4, 3, 1) ≤ (8, 4, 6) | + (4, 2, 2) | (12, 6, 8) |
| P4 | (9, 3, 1) ≤ (12, 6, 8) | + (0, 3, 2) | (12, 9, 10) |
| P1 | (6, 7, 3) ≤ (12, 9, 10) | + (3, 0, 1) | (15, 9, 11) |

**Kết luận:** có dãy an toàn P3 → P5 → P2 → P4 → P1, nên **có thể cấp phát** cho P2.

## q-os-ol-tuluan-5.2

**Ba bước của thuật toán Banker khi có yêu cầu:**

1. Yêu cầu phải ≤ Need của tiến trình và ≤ Available.
2. Cấp **thử**: Available giảm, Allocation tăng, Need giảm.
3. Tìm dãy an toàn. Tìm được thì cấp thật, không được thì phải đợi.

### Bước 1: kiểm tra yêu cầu

- Need của P3 = (4, 3, 3) − (0, 0, 2) = (4, 3, 1).
- Yêu cầu (3, 1, 0) ≤ (4, 3, 1) và ≤ Available (3, 3, 2), hợp lệ.

### Bước 2: cấp thử

Available = (3, 3, 2) − (3, 1, 0) = **(0, 2, 2)**.

| | Allocation | Need |
|---|---|---|
| P1 | (2, 1, 0) | (5, 4, 3) |
| P2 | (3, 0, 2) | (6, 0, 0) |
| P3 | (3, 1, 2) | (1, 2, 1) |
| P4 | (1, 0, 0) | (2, 2, 2) |
| P5 | (1, 1, 1) | (1, 1, 1) |

### Bước 3: tìm dãy an toàn

Work = (0, 2, 2), không còn đơn vị A nào. Nhìn cột đầu của Need: mọi tiến trình đều cần ít nhất 1 đơn vị A. Không tiến trình nào chạy tiếp được.

**Kết luận:** trạng thái **không an toàn**, nên **không cấp phát**. P3 phải đợi dù tài nguyên đang có đủ.

> **Dễ nhầm:** dừng ở bước 1 và trả lời "được" vì Available đủ. Đủ tài nguyên chưa có nghĩa là an toàn.
>
> **Phân biệt:** không an toàn chưa phải là bế tắc. Nó chỉ có nghĩa là có thể dẫn tới bế tắc.

## q-os-exam-gk20242-TL2

### 1. Đồ thị phân phối tài nguyên

Quy ước: đang **giữ** thì mũi tên từ tài nguyên đến tiến trình, đang **xin** thì mũi tên từ tiến trình đến tài nguyên.

```svg
<svg viewBox="0 0 460 330" width="460" height="330" role="img" aria-label="Đồ thị cung cấp tài nguyên"><rect class="c" x="210" y="25" width="40" height="40"/><rect class="c" x="40" y="132" width="40" height="40"/><rect class="c" x="210" y="126" width="40" height="52"/><rect class="c" x="380" y="132" width="40" height="40"/><rect class="c" x="210" y="240" width="40" height="40"/><path class="lm" d="M230 45L82 45M91 50L82 45L91 40"/><path class="lm" d="M60 152L60 67M56 76L60 67L64 76"/><path class="lm" d="M230 137L79 55M85 64L79 55L89 56"/><path class="lm" d="M230 152L381 57M371 58L381 57L376 65"/><path class="lm" d="M230 167L79 249M89 249L79 249L85 241"/><path class="lm" d="M400 152L400 67M396 76L400 67L404 76"/><path class="lm" d="M230 260L378 260M369 256L378 260L369 264"/><path class="lr" d="M60 239L60 172M56 181L60 172L64 181"/><path class="lr" d="M81 260L210 260M201 256L210 260L201 264"/><path class="lr" d="M382 249L250 165M255 173L250 165L260 166"/><path class="lr" d="M400 239L400 172M396 181L400 172L404 181"/><path class="lr" d="M379 45L250 45M259 50L250 45L259 40"/><circle class="pt" cx="230" cy="45.0" r="4"/><text x="204" y="31" text-anchor="end">R1</text><circle class="pt" cx="60" cy="152.0" r="4"/><text x="34" y="138" text-anchor="end">R2</text><circle class="pt" cx="230" cy="137.0" r="4"/><circle class="pt" cx="230" cy="152.0" r="4"/><circle class="pt" cx="230" cy="167.0" r="4"/><text x="230" y="119" text-anchor="middle">R3</text><circle class="pt" cx="400" cy="152.0" r="4"/><text x="374" y="138" text-anchor="end">R4</text><circle class="pt" cx="230" cy="260.0" r="4"/><text x="204" y="246" text-anchor="end">R5</text><circle class="ok" cx="60" cy="45" r="21"/><text x="60" y="50" text-anchor="middle">P1</text><circle class="ok" cx="400" cy="45" r="21"/><text x="400" y="50" text-anchor="middle">P4</text><circle class="ok" cx="60" cy="260" r="21"/><text x="60" y="265" text-anchor="middle">P2</text><circle class="ok" cx="400" cy="260" r="21"/><text x="400" y="265" text-anchor="middle">P3</text><text class="cap" x="230.0" y="324" text-anchor="middle">Xanh: đang giữ. Đỏ: đang xin.</text></svg>
```

### 2. Hệ thống có bế tắc không

**Sai**, không bế tắc. Tìm tiến trình chạy xong được, cho nó trả tài nguyên, rồi lặp lại:

| Bước | Tiến trình | Vì sao chạy được | Trả lại |
|---|---|---|---|
| 1 | P1 | Không xin gì | R1, R2, R3 |
| 2 | P4 | Nhận R1 vừa trả | R1, R3, R4 |
| 3 | P3 | Nhận R3 và R4 | R3, R4, R5 |
| 4 | P2 | Nhận R2 và R5 | Tất cả |

Mọi tiến trình đều kết thúc.

### 3. P1 trả R3 và cấp ngay cho P3

**Đúng**, hệ thống an toàn. Lúc này P1 giữ R1, R2, còn P3 giữ R5, R3 và chỉ còn xin R4.

1. P1 không xin gì, kết thúc, trả R1 và R2.
2. P4 nhận R1, kết thúc, trả R1, R3, R4.
3. P3 nhận R4, kết thúc, trả R3, R4, R5.
4. P2 nhận R2 và R5, kết thúc.

Dãy an toàn: **P1 → P4 → P3 → P2**.

*Giả thiết các yêu cầu nêu trong đề là toàn bộ nhu cầu còn lại.*

> **Dễ nhầm:** đồ thị có chu trình P3 → R3 → P2 → R5 → P3 nên vội kết luận bế tắc. Có chu trình chỉ chắc chắn bế tắc khi mọi tài nguyên trong đó có 1 đơn vị. Ở đây R3 có 3 đơn vị, nên phải cho từng tiến trình chạy thử.

## q-os-note-hai-TL-dothi

### a) Đọc đồ thị

Mũi tên từ tài nguyên đến tiến trình là đang giữ, chiều ngược lại là đang xin. Số chấm trong ô là số đơn vị.

```svg
<svg viewBox="0 0 460 330" width="460" height="330" role="img" aria-label="Đồ thị cung cấp tài nguyên"><rect class="c" x="210" y="25" width="40" height="40"/><rect class="c" x="40" y="132" width="40" height="40"/><rect class="c" x="210" y="126" width="40" height="52"/><rect class="c" x="380" y="132" width="40" height="40"/><rect class="c" x="210" y="240" width="40" height="40"/><path class="lm" d="M230 45L82 45M91 50L82 45L91 40"/><path class="lm" d="M60 152L60 67M56 76L60 67L64 76"/><path class="lm" d="M230 137L79 55M85 64L79 55L89 56"/><path class="lm" d="M230 152L381 57M371 58L381 57L376 65"/><path class="lm" d="M230 167L79 249M89 249L79 249L85 241"/><path class="lm" d="M400 152L400 67M396 76L400 67L404 76"/><path class="lm" d="M230 260L378 260M369 256L378 260L369 264"/><path class="lr" d="M60 239L60 172M56 181L60 172L64 181"/><path class="lr" d="M81 260L210 260M201 256L210 260L201 264"/><path class="lr" d="M379 45L250 45M259 50L250 45L259 40"/><path class="lr" d="M382 249L250 165M255 173L250 165L260 166"/><path class="lr" d="M400 239L400 172M396 181L400 172L404 181"/><circle class="pt" cx="230" cy="45.0" r="4"/><text x="204" y="31" text-anchor="end">R1</text><circle class="pt" cx="60" cy="152.0" r="4"/><text x="34" y="138" text-anchor="end">R2</text><circle class="pt" cx="230" cy="137.0" r="4"/><circle class="pt" cx="230" cy="152.0" r="4"/><circle class="pt" cx="230" cy="167.0" r="4"/><text x="230" y="119" text-anchor="middle">R3</text><circle class="pt" cx="400" cy="152.0" r="4"/><text x="374" y="138" text-anchor="end">R4</text><circle class="pt" cx="230" cy="260.0" r="4"/><text x="204" y="246" text-anchor="end">R5</text><circle class="ok" cx="60" cy="45" r="21"/><text x="60" y="50" text-anchor="middle">P1</text><circle class="ok" cx="400" cy="45" r="21"/><text x="400" y="50" text-anchor="middle">P3</text><circle class="ok" cx="60" cy="260" r="21"/><text x="60" y="265" text-anchor="middle">P2</text><circle class="ok" cx="400" cy="260" r="21"/><text x="400" y="265" text-anchor="middle">P4</text><text class="cap" x="230.0" y="324" text-anchor="middle">Xanh: đang giữ. Đỏ: đang xin.</text></svg>
```

Hệ thống có 4 tiến trình và 5 kiểu tài nguyên. R3 có 3 đơn vị, các tài nguyên khác có 1 đơn vị.

| Tiến trình | Đang giữ | Đang xin |
|---|---|---|
| P1 | R1, R2, R3 | Không |
| P2 | R3 | R2, R5 |
| P3 | R3, R4 | R1 |
| P4 | R5 | R3, R4 |

### b) Có bế tắc không

**Không bế tắc.** Cho từng tiến trình chạy xong rồi trả tài nguyên:

1. P1 không xin gì, kết thúc, trả R1, R2, R3.
2. P3 nhận R1, kết thúc, trả R1, R3, R4.
3. P4 nhận R3 và R4, kết thúc, trả R3, R4, R5.
4. P2 nhận R2 và R5, kết thúc.

### c) P1 trả R3 và cấp cho P4

```svg
<svg viewBox="0 0 460 330" width="460" height="330" role="img" aria-label="Đồ thị cung cấp tài nguyên"><rect class="c" x="210" y="25" width="40" height="40"/><rect class="c" x="40" y="132" width="40" height="40"/><rect class="c" x="210" y="126" width="40" height="52"/><rect class="c" x="380" y="132" width="40" height="40"/><rect class="c" x="210" y="240" width="40" height="40"/><path class="lm" d="M230 45L82 45M91 50L82 45L91 40"/><path class="lm" d="M60 152L60 67M56 76L60 67L64 76"/><path class="lm" d="M230 137L381 55M371 56L381 55L375 64"/><path class="lm" d="M230 152L79 248M89 247L79 248L84 240"/><path class="lm" d="M230 167L381 249M375 241L381 249L371 249"/><path class="lm" d="M400 152L400 67M396 76L400 67L404 76"/><path class="lm" d="M230 260L378 260M369 256L378 260L369 264"/><path class="lr" d="M60 239L60 172M56 181L60 172L64 181"/><path class="lr" d="M81 260L210 260M201 256L210 260L201 264"/><path class="lr" d="M379 45L250 45M259 50L250 45L259 40"/><path class="lr" d="M400 239L400 172M396 181L400 172L404 181"/><circle class="pt" cx="230" cy="45.0" r="4"/><text x="204" y="31" text-anchor="end">R1</text><circle class="pt" cx="60" cy="152.0" r="4"/><text x="34" y="138" text-anchor="end">R2</text><circle class="pt" cx="230" cy="137.0" r="4"/><circle class="pt" cx="230" cy="152.0" r="4"/><circle class="pt" cx="230" cy="167.0" r="4"/><text x="230" y="119" text-anchor="middle">R3</text><circle class="pt" cx="400" cy="152.0" r="4"/><text x="374" y="138" text-anchor="end">R4</text><circle class="pt" cx="230" cy="260.0" r="4"/><text x="204" y="246" text-anchor="end">R5</text><circle class="ok" cx="60" cy="45" r="21"/><text x="60" y="50" text-anchor="middle">P1</text><circle class="ok" cx="400" cy="45" r="21"/><text x="400" y="50" text-anchor="middle">P3</text><circle class="ok" cx="60" cy="260" r="21"/><text x="60" y="265" text-anchor="middle">P2</text><circle class="ok" cx="400" cy="260" r="21"/><text x="400" y="265" text-anchor="middle">P4</text><text class="cap" x="230.0" y="324" text-anchor="middle">Xanh: đang giữ. Đỏ: đang xin.</text></svg>
```

**An toàn.** P1 vẫn không xin gì nên kết thúc trước, sau đó P3 nhận R1, P4 nhận R4, P2 nhận R2 và R5.

Dãy an toàn: **P1 → P3 → P4 → P2**.
