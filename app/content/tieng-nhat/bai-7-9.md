# 7-9 誤り制御 — Kiểm soát lỗi

## データ{誤:あやま}りの{検出:けんしゅつ} — Phát hiện lỗi dữ liệu

ネットワークの{伝送路:でんそうろ}を{流:なが}れるデータは、{電磁波:でんじは}などの{影響:えいきょう}で{変形:へんけい}してしまい、{途中:とちゅう}でデータの{値:あたい}が{変:か}わってしまうことがあります。これをビット{誤:あやま}りといいます。こうしたビット{誤:あやま}りの{検出:けんしゅつ}や{訂正:ていせい}を{行:おこな}うため、パリティチェック、ハミング{符号:ふごう}{方式:ほうしき}、CRCといったチェック{方法:ほうほう}があります。

> Dữ liệu đi qua đường truyền mạng có thể bị biến dạng do sóng điện từ và các tác động khác, khiến giá trị thay đổi giữa chừng. Hiện tượng này gọi là lỗi bit. Các phương pháp phát hiện hoặc sửa lỗi bit gồm kiểm tra chẵn lẻ, mã Hamming và CRC.

## {奇数:きすう}パリティ・{偶数:ぐうすう}パリティ — Parity lẻ và parity chẵn

{送信:そうしん}するデータのビット{列:れつ}に、パリティと{呼:よ}ばれる{検査:けんさ}{用:よう}のビットを{付:つ}けることで{誤:あやま}りを{検出:けんしゅつ}する{方法:ほうほう}を、パリティチェックといいます。パリティチェックには、{奇数:きすう}パリティと{偶数:ぐうすう}パリティがあります。

> Kiểm tra chẵn lẻ là phương pháp phát hiện lỗi bằng cách thêm một bit kiểm tra, gọi là bit parity, vào chuỗi bit dữ liệu gửi đi. Có hai dạng là parity lẻ và parity chẵn.

〈{奇数:きすう}パリティと{偶数:ぐうすう}パリティ〉

> Parity lẻ và parity chẵn

| {名称:めいしょう} | {方法:ほうほう} |
| --- | --- |
| {奇数:きすう}パリティ | ビット{列:れつ}の「1」の{数:かず}が{奇数:きすう}{個:こ}になるように、「0」か「1」を{付:つ}け{加:くわ}える |
| {偶数:ぐうすう}パリティ | ビット{列:れつ}の「1」の{数:かず}が{偶数:ぐうすう}{個:こ}になるように、「0」か「1」を{付:つ}け{加:くわ}える |

> | Tên | Cách làm |
> | --- | --- |
> | Parity lẻ | Thêm 0 hoặc 1 sao cho tổng số bit 1 trong chuỗi là số lẻ. |
> | Parity chẵn | Thêm 0 hoặc 1 sao cho tổng số bit 1 trong chuỗi là số chẵn. |

{例:たと}えば、{偶数:ぐうすう}パリティを{適用:てきよう}し、7ビットの「0110000」というビット{列:れつ}を{送信:そうしん}する{場合:ばあい}を{考:かんが}えてみます。「1」の{数:かず}が2{個:こ}あるのですでに{偶数:ぐうすう}です。よって、パリティビットは「0」を{付:つ}け{加:くわ}えます。

> Ví dụ, xét trường hợp gửi chuỗi 7 bit 0110000 với parity chẵn. Chuỗi đã có hai bit 1, là số chẵn, nên thêm bit parity 0.

データ{送信:そうしん}{中:ちゅう}にビット{誤:あやま}りが{発生:はっせい}して{値:あたい}が{変:か}わってしまい、「01110000」というデータを{受信:じゅしん}したとします。{偶数:ぐうすう}パリティを{適用:てきよう}しているにも{関:かか}わらず、{受信:じゅしん}したデータの「1」の{個数:こすう}が{奇数:きすう}のため、{受信:じゅしん}{側:がわ}はビット{誤:あやま}りであることを{発見:はっけん}し、{再送:さいそう}を{要求:ようきゅう}します。

> Giả sử một bit bị đổi trong khi truyền và dữ liệu nhận được là 01110000. Bên nhận đang dùng parity chẵn nhưng đếm được số bit 1 là số lẻ, nên phát hiện lỗi bit và yêu cầu gửi lại.

ただし、もし{同時:どうじ}に2ビット{以上:いじょう}の{誤:あやま}りが{発生:はっせい}した{場合:ばあい}には、{誤:あやま}りが{検出:けんしゅつ}できる{場合:ばあい}とできない{場合:ばあい}があります。パリティチェックで{確実:かくじつ}に{誤:あやま}りが{検出:けんしゅつ}できるのは、{誤:あやま}りが1ビットの{場合:ばあい}のみです。

> Nếu từ hai bit trở lên cùng bị lỗi, phép kiểm tra có thể phát hiện hoặc bỏ sót tùy trường hợp. Theo cách trình bày của sách, lỗi một bit là trường hợp duy nhất được bảo đảm phát hiện bằng phép kiểm tra parity.

## {垂直:すいちょく}パリティ・{水平:すいへい}パリティ — Parity dọc và parity ngang

パリティビットを{垂直:すいちょく}・{水平:すいへい}のどちらの{方向:ほうこう}に{付:つ}け{加:くわ}えるかで、{垂直:すいちょく}パリティと{水平:すいへい}パリティの2{種類:しゅるい}の{方式:ほうしき}に{分:わ}かれます。さらに、{両方:りょうほう}を{組:く}み{合:あ}わせた{水平:すいへい}{垂直:すいちょく}パリティという{方式:ほうしき}もあります。いずれも、{偶数:ぐうすう}パリティか{奇数:きすう}パリティと{組:く}み{合:あ}わせて{用:もち}いられます。

> Tùy theo hướng thêm bit kiểm tra, có hai phương pháp là parity dọc và parity ngang. Kết hợp cả hai cho ta parity hai chiều. Mỗi phương pháp có thể áp dụng quy tắc parity chẵn hoặc lẻ.

〈{垂直:すいちょく}パリティと{水平:すいへい}パリティ〉

> Parity dọc và parity ngang

| {名称:めいしょう} | {方法:ほうほう} |
| --- | --- |
| {垂直:すいちょく}パリティ | 1{文字:もじ}ごとにパリティを{付:つ}け{加:くわ}える |
| {水平:すいへい}パリティ | {各:かく}{文字:もじ}の{同:おな}じ{位置:いち}のビットをまとめたものを1つのブロックと{見:み}なし、そのブロックごとにパリティを{付:つ}け{加:くわ}える |
| {水平:すいへい}{垂直:すいちょく}パリティ | {垂直:すいちょく}パリティと{水平:すいへい}パリティを{組:く}み{合:あ}わせる |

> | Tên | Cách làm |
> | --- | --- |
> | Parity dọc | Thêm một bit parity cho mỗi ký tự. |
> | Parity ngang | Tập hợp các bit cùng vị trí của mọi ký tự thành một khối, rồi thêm bit parity cho từng khối như vậy. |
> | Parity hai chiều | Kết hợp parity dọc với parity ngang. |

![{水平:すいへい}{垂直:すいちょく}パリティ — Ví dụ STUDY, parity dọc nằm dưới từng cột ký tự và parity ngang nằm bên phải mỗi hàng](assets/tieng-nhat/7-9-1.png)

{水平:すいへい}{垂直:すいちょく}パリティでは、1ビットのビット{誤:あやま}りが{発生:はっせい}した{場合:ばあい}、{誤:あやま}り{位置:いち}を{特定:とくてい}し、{訂正:ていせい}できます。

> Với parity hai chiều, khi xảy ra lỗi một bit, có thể xác định vị trí bit lỗi và sửa nó.

![{偶数:ぐうすう}パリティを{併用:へいよう}するときの1ビットの{誤:あやま}り{検出:けんしゅつ}と{訂正:ていせい} — Hàng và cột có số bit 1 lẻ giao nhau tại bit lỗi, đổi bit đó từ 1 về 0](assets/tieng-nhat/7-9-2.png)

ただし、{水平:すいへい}{垂直:すいちょく}パリティでは、2ビット{以上:いじょう}のビット{誤:あやま}りが{発生:はっせい}した{場合:ばあい}には、{誤:あやま}りが{検出:けんしゅつ}できる{場合:ばあい}とできない{場合:ばあい}があり、{検出:けんしゅつ}できても{位置:いち}が{特定:とくてい}できるとは{限:かぎ}りません。

> Tuy nhiên, với parity hai chiều, lỗi từ hai bit trở lên có thể bị bỏ sót. Ngay cả khi phát hiện được lỗi, vẫn có thể không xác định được vị trí lỗi.

## ハミング{符号:ふごう}{方式:ほうしき} — Phương pháp mã Hamming

ハミング{符号:ふごう}{方式:ほうしき}は、{同一:どういつ}のデータに{対:たい}して、{複数:ふくすう}の{方法:ほうほう}でチェックコードを{付:つ}ける{方法:ほうほう}です。メモリの{誤:あやま}り{制御:せいぎょ}{方式:ほうしき}として{用:もち}いられ、2ビットの{誤:あやま}り{検出:けんしゅつ}と1ビットの{誤:あやま}り{訂正:ていせい}ができます。

> Phương pháp mã Hamming gắn nhiều mã kiểm tra, được tính theo các cách khác nhau, vào cùng một dữ liệu. Phương pháp này được dùng để kiểm soát lỗi bộ nhớ, có thể phát hiện lỗi hai bit và sửa lỗi một bit.

## CRC（{巡回:じゅんかい}{冗長:じょうちょう}{検査:けんさ}） — Kiểm tra dư vòng CRC

CRC（Cyclic Redundancy Check）は、データをある{生成:せいせい}{多項式:たこうしき}で{割:わ}った{余:あま}りをチェックコードとして{付:つ}け{加:くわ}える{方法:ほうほう}です。1ビットの{誤:あやま}りしか{訂正:ていせい}できないパリティ{方式:ほうしき}に{比:くら}べて、{連続:れんぞく}したビット{誤:あやま}りであるバースト{誤:あやま}りやランダム{誤:あやま}りを{検出:けんしゅつ}できるため{信頼性:しんらいせい}が{高:たか}い{方法:ほうほう}です。

> CRC (Cyclic Redundancy Check) là phương pháp lấy phần dư khi chia dữ liệu cho một đa thức sinh, rồi gắn phần dư đó làm mã kiểm tra. So với phương pháp parity có khả năng sửa tối đa một bit lỗi, CRC có độ tin cậy cao vì phát hiện được cả lỗi chùm (các bit lỗi liên tiếp) và lỗi ngẫu nhiên.

### ココが{出:で}る！ スキル — Trọng tâm thi · Kỹ năng

→ビット{列:れつ}から、{奇数:きすう}パリティ・{偶数:ぐうすう}パリティを{計算:けいさん}して、{正:ただ}しい{位置:いち}に{付加:ふか}できるようにしておこう。

> Hãy luyện cách tính bit parity lẻ hoặc chẵn từ chuỗi bit và thêm nó vào đúng vị trí.

### これも{知:し}っとこ：チェックディジット — Kiến thức bổ sung · Ký tự kiểm tra

{商品:しょうひん}コードやバーコードなど、{数字:すうじ}や{文字:もじ}が{並:なら}んだデータをコードといいます。このコードを{入力:にゅうりょく}したとき、{入力:にゅうりょく}{値:ち}が{間違:まちが}っていないかをチェックするために、{元:もと}のコードに{付加:ふか}される{数字:すうじ}や{文字:もじ}がチェックディジットです。{一定:いってい}の{計算式:けいさんしき}によって{求:もと}められた{値:あたい}がチェックディジットと{一致:いっち}するかをチェックし、{入力:にゅうりょく}ミスを{検出:けんしゅつ}できます。

> Mã là chuỗi chữ số hoặc ký tự, chẳng hạn mã sản phẩm và mã vạch. Ký tự kiểm tra là chữ số hoặc ký tự được thêm vào mã gốc để kiểm tra giá trị khi nhập. Có thể phát hiện lỗi nhập bằng cách tính giá trị theo công thức quy định rồi so với ký tự kiểm tra.

### ココが{出:で}る！ {用語:ようご} — Trọng tâm thi · Thuật ngữ

- ［{垂直:すいちょく}パリティ］：1{文字:もじ}ごとにパリティを{付:つ}け{加:くわ}え、1ビットの{誤:あやま}りを{検出:けんしゅつ}できる
- ［ハミング{符号:ふごう}{方式:ほうしき}］：{同一:どういつ}のデータに、{複数:ふくすう}の{方法:ほうほう}でチェックコードを{付:つ}ける
- ［CRC］：ビット{列:れつ}を{生成:せいせい}{多項式:たこうしき}で{割:わ}った{余:あま}りで{誤:あやま}りをチェックする
- ［チェックディジット］：{一定:いってい}の{計算式:けいさんしき}によって{元:もと}のコードに{数字:すうじ}を{付加:ふか}し、{入力:にゅうりょく}{値:ち}の{誤:あやま}りを{検出:けんしゅつ}できる

> - [Parity dọc] Thêm bit parity cho từng ký tự để phát hiện lỗi một bit.
> - [Mã Hamming] Gắn các mã kiểm tra được tính theo nhiều cách vào cùng một dữ liệu.
> - [CRC] Dùng phần dư khi chia chuỗi bit cho đa thức sinh để kiểm tra lỗi.
> - [Ký tự kiểm tra] Tính một chữ số theo công thức quy định rồi thêm vào mã gốc để phát hiện lỗi của giá trị nhập.

### {試験:しけん}を{知:し}ろう！ — Làm quen với đề thi

パリティの{問題:もんだい}では、{文字:もじ}コードが16{進数:しんすう}で{出題:しゅつだい}される{場合:ばあい}もあるので、16{進数:しんすう}から2{進数:しんすう}への{変換:へんかん}が{確実:かくじつ}にできるようにしておきましょう。

> Bài về parity đôi khi cho mã ký tự ở hệ thập lục phân. Hãy luyện chuyển từ hệ thập lục phân sang hệ nhị phân cho thành thạo.

## Tóm tắt cần nhớ

- Parity lẻ ({奇数:きすう}パリティ) làm tổng số bit 1 thành số lẻ, còn parity chẵn ({偶数:ぐうすう}パリティ) làm tổng thành số chẵn.
- Kiểm tra parity (パリティチェック) phát hiện lỗi một bit. Nếu số bit bị lật trong cùng chuỗi là số chẵn, tính chẵn lẻ không đổi.
- Parity dọc ({垂直:すいちょく}パリティ) kiểm tra theo ký tự, parity ngang ({水平:すいへい}パリティ) kiểm tra theo vị trí bit. Kết hợp cả hai để định vị và sửa lỗi một bit.
- Mã Hamming (ハミング{符号:ふごう}{方式:ほうしき}) dùng trong bộ nhớ có thể sửa lỗi một bit và phát hiện lỗi hai bit theo cấu hình mô tả trong bài.
- CRC ({巡回:じゅんかい}{冗長:じょうちょう}{検査:けんさ}) dùng phần dư của phép chia cho đa thức sinh để phát hiện lỗi truyền.
- Ký tự kiểm tra (チェックディジット) giúp phát hiện lỗi nhập mã bằng cách đối chiếu với giá trị tính theo công thức.
