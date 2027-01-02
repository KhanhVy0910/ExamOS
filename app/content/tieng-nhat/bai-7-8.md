# 7-8 ネットワークの伝送速度 — Tốc độ truyền của mạng

## データ{伝送:でんそう}{速度:そくど} — Tốc độ truyền dữ liệu

これまでにさまざまな{通信:つうしん}{方法:ほうほう}を{見:み}てきましたが、{通信:つうしん}{方法:ほうほう}を{評価:ひょうか}する{基準:きじゅん}の1つに、{通信:つうしん}{速度:そくど}があります。{通信:つうしん}{速度:そくど}とは、データの{伝送:でんそう}{速度:そくど}のことをいいます。{具体的:ぐたいてき}には1{秒間:びょうかん}に{何:なん}ビット{分:ぶん}のデータを{送:おく}ることができるかで{表:あらわ}し、{単位:たんい}はビット／{秒:びょう}（bps：bit per second）を{用:もち}います。つまり、{通信:つうしん}{速度:そくど}が{速:はや}いというのは、{短:みじか}い{時間:じかん}でより{多:おお}くのデータを{運:はこ}ぶことができるということです。{例:たと}えば、1{秒間:びょうかん}に100{万:まん}ビットを{伝送:でんそう}できる{伝送路:でんそうろ}の{伝送:でんそう}{速度:そくど}は、1Mビット／{秒:びょう}（1Mbps）となります。

> Ta đã xem qua nhiều phương thức truyền thông. Một tiêu chí để đánh giá chúng là tốc độ truyền thông, tức tốc độ truyền dữ liệu. Tốc độ được biểu thị bằng số bit có thể gửi trong một giây, với đơn vị bit/giây (bps). Tốc độ càng cao thì càng có thể truyền nhiều dữ liệu trong thời gian ngắn. Ví dụ, đường truyền có thể chuyển một triệu bit trong một giây có tốc độ 1 Mbit/s (1 Mbps).

![ネットワークの{伝送:でんそう}{速度:そくど} — Trong một giây, đường chậm truyền 1 Mbit và đường nhanh truyền 4 Mbit](assets/tieng-nhat/7-8-1.png)

## データ{伝送:でんそう}{時間:じかん}の{計算:けいさん}{方法:ほうほう} — Cách tính thời gian truyền dữ liệu

あるデータを{送:おく}るのに{掛:か}かる{時間:じかん}を、データ{伝送:でんそう}{時間:じかん}といいます。{例:たと}えば、10Mビット／{秒:びょう}の{回線:かいせん}{経由:けいゆ}で、5Mバイトの{画像:がぞう}ファイルを{送:おく}る{場合:ばあい}、{伝送:でんそう}{時間:じかん}は{次:つぎ}のように{計算:けいさん}できます。1バイトは8ビットですので、バイトをビットに{換算:かんさん}するときには8をかけます。

> Thời gian cần để gửi một lượng dữ liệu gọi là thời gian truyền dữ liệu. Ví dụ, khi gửi một tệp ảnh 5 MB qua đường truyền 10 Mbit/s, có thể tính như dưới đây. Một byte bằng tám bit, nên khi đổi từ byte sang bit phải nhân với 8.

5M × 8（ビット）÷ 10M（ビット／{秒:びょう}）＝ 4（{秒:びょう}）

> 5M × 8 (bit) ÷ 10M (bit/giây) = 4 giây.

しかし、{実際:じっさい}の{伝送:でんそう}{時間:じかん}はこの{計算:けいさん}どおりにはなりません。{送:おく}られるデータには、{宛先:あてさき}やエラーチェックのための{制御:せいぎょ}{情報:じょうほう}が{付:つ}けられていて、その{分:ぶん}だけデータ{量:りょう}が{多:おお}くなります。また、{相手:あいて}がデータを{受:う}け{取:と}った{際:さい}には{応答:おうとう}{確認:かくにん}のデータがやり{取:と}りされるなど、{純粋:じゅんすい}に{送:おく}りたいデータの{送信:そうしん}だけに100％{回線:かいせん}を{使:つか}うことができるわけではありません。{回線:かいせん}{容量:ようりょう}に{対:たい}して、{伝送:でんそう}{可能:かのう}なデータの{容量:ようりょう}の{割合:わりあい}のことを{回線:かいせん}{利用:りよう}{率:りつ}といい、{伝送:でんそう}{時間:じかん}を{求:もと}める{際:さい}には、この{回線:かいせん}{利用:りよう}{率:りつ}を{考慮:こうりょ}する{必要:ひつよう}があります。

> Tuy nhiên, thời gian truyền thực tế khác với kết quả trên. Dữ liệu gửi đi kèm thông tin điều khiển như địa chỉ đích và thông tin kiểm tra lỗi, làm tăng lượng dữ liệu truyền. Khi bên kia nhận dữ liệu, hai bên còn trao đổi dữ liệu xác nhận, nên chỉ một phần dung lượng đường truyền dành cho dữ liệu cần gửi. Tỷ lệ dung lượng có thể dùng để truyền dữ liệu trên tổng dung lượng đường truyền gọi là tỷ lệ sử dụng đường truyền. Khi tính thời gian truyền, cần tính đến tỷ lệ này.

### データ{伝送:でんそう}{時間:じかん}の{求:もと}め{方:かた} — Công thức tính thời gian truyền dữ liệu

データ{伝送:でんそう}{時間:じかん}＝データ{伝送:でんそう}{量:りょう}÷（{回線:かいせん}{速度:そくど}×{回線:かいせん}{利用:りよう}{率:りつ}）

> Thời gian truyền dữ liệu = lượng dữ liệu truyền ÷ (tốc độ đường truyền × tỷ lệ sử dụng đường truyền).

![{回線:かいせん}{利用:りよう}{率:りつ}70％の{場合:ばあい} — Trong 10 Mbit/s, 7 Mbit/s dành cho dữ liệu và 3 Mbit/s dành cho thông tin khác](assets/tieng-nhat/7-8-2.png)

### ココが{出:で}る！ スキル — Trọng tâm thi · Kỹ năng

→データ{伝送:でんそう}{時間:じかん}を{計算:けいさん}できるようにしておこう。

> Hãy luyện cách tính thời gian truyền dữ liệu.

## Tóm tắt cần nhớ

- Tốc độ truyền dữ liệu (データ{伝送:でんそう}{速度:そくど}) đo bằng bit/giây (ビット／{秒:びょう}). 1 Mbps bằng 1.000.000 bit/giây.
- Khi tốc độ tính bằng bit/giây, hãy nhân số byte với 8 trước khi tính thời gian.
- Tỷ lệ sử dụng đường truyền ({回線:かいせん}{利用:りよう}{率:りつ}) là phần dung lượng đường truyền có thể dùng để truyền dữ liệu. Đổi phần trăm sang số thập phân khi tính.
- Thời gian truyền dữ liệu (データ{伝送:でんそう}{時間:じかん}) bằng số bit cần truyền chia cho tích của tốc độ đường truyền và tỷ lệ sử dụng.
