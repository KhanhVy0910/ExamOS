# 7-7 クラスとサブネット — Lớp địa chỉ và mạng con

## ネットワーク{部:ぶ}とホスト{部:ぶ} — Phần mạng và phần máy chủ

IPアドレスの{仕組:しく}みや{使:つか}われ{方:かた}について、もう{少:すこ}し{詳:くわ}しく{見:み}ていきましょう。

> Hãy tìm hiểu kỹ hơn về cấu trúc và cách sử dụng địa chỉ IP.

32ビットのIPアドレスは、2つの{部分:ぶぶん}に{分:わ}けられます。{前半:ぜんはん}をネットワーク{部:ぶ}、{後半:こうはん}をホスト{部:ぶ}といいます。ホストとは、ネットワークにつなげるコンピュータのことです。

> Địa chỉ IP 32 bit được chia làm hai phần. Phần đầu gọi là phần mạng, phần sau gọi là phần máy chủ (host). Host là máy tính kết nối vào mạng.

IPアドレスをTCP/IPネットワーク{上:じょう}の「{住所:じゅうしょ}{氏名:しめい}」に{例:たと}えるなら、ネットワーク{部:ぶ}が{個々:ここ}のホストの「{住所:じゅうしょ}」を{表:あらわ}し、ホスト{部:ぶ}が「{氏名:しめい}」を{表:あらわ}します。

> Nếu ví địa chỉ IP với địa chỉ và họ tên trên mạng TCP/IP thì phần mạng thể hiện địa chỉ của từng host, còn phần host thể hiện họ tên.

![ネットワーク{部:ぶ}とホスト{部:ぶ} — Phần mạng chỉ làng A, phần host chỉ máy Y trong làng A](assets/tieng-nhat/7-7-1.png)

## IPアドレスのクラス — Các lớp địa chỉ IP

IPアドレスは、AからEまでの5つのクラスに{分:わ}けられており、DとEは{特別:とくべつ}な{用途:ようと}で{使:つか}われるため、AからCまでをコンピュータ{識別:しきべつ}のために{用:もち}います。{大規模:だいきぼ}ネットワーク{用:よう}のクラスA、{中規模:ちゅうきぼ}ネットワーク{用:よう}のクラスB、{小規模:しょうきぼ}ネットワーク{用:よう}のクラスCです。それぞれのクラスごとに、IPアドレス32ビットのうち、{何:なん}ビット{目:め}までをネットワーク{部:ぶ}に{割:わ}り{当:あ}てるかが{決:き}められているため、ネットワーク{内:ない}で{使:つか}えるIPアドレスの{数:かず}が{異:こと}なります。

> Địa chỉ IP được chia thành năm lớp từ A đến E. Lớp D và E dành cho các mục đích đặc biệt, còn các lớp A đến C dùng để nhận diện máy tính. Lớp A dùng cho mạng lớn, lớp B cho mạng vừa, lớp C cho mạng nhỏ. Mỗi lớp quy định phần mạng chiếm đến bit thứ mấy trong 32 bit, vì vậy số địa chỉ IP có thể dùng trong một mạng khác nhau tùy lớp.

## クラスごとの{構成:こうせい}の{内訳:うちわけ} — Cấu trúc của từng lớp

クラスAは、{先頭:せんとう}1ビットが2{進数:しんすう}の「0」から{始:はじ}まるIPアドレスで、ネットワーク{部:ぶ}8ビット、ホスト{部:ぶ}24ビットで{構成:こうせい}されます。クラスBは、{先頭:せんとう}2ビットが2{進数:しんすう}の「10」から{始:はじ}まるIPアドレスで、ネットワーク{部:ぶ}16ビット、ホスト{部:ぶ}16ビットで{構成:こうせい}されます。クラスCは、{先頭:せんとう}3ビットが2{進数:しんすう}の「110」から{始:はじ}まるIPアドレスで、ネットワーク{部:ぶ}24ビット、ホスト{部:ぶ}8ビットで{構成:こうせい}されます。

> Địa chỉ lớp A bắt đầu bằng bit nhị phân 0, có 8 bit phần mạng và 24 bit phần host. Địa chỉ lớp B bắt đầu bằng hai bit 10, có 16 bit phần mạng và 16 bit phần host. Địa chỉ lớp C bắt đầu bằng ba bit 110, có 24 bit phần mạng và 8 bit phần host.

〈IPアドレスのクラス〉

> Các lớp địa chỉ IP

| クラス | IPアドレス{構成:こうせい}と{範囲:はんい} | {接続:せつぞく}{可能:かのう}なホスト{数:すう} | ネットワークの{規模:きぼ} |
| --- | --- | ---: | --- |
| A | ネットワーク{部:ぶ}：0から{始:はじ}まる8ビット／ホスト{部:ぶ}：24ビット | 2²⁴ − 2 = 16,777,214{台:だい} | {大規模:だいきぼ} |
| B | ネットワーク{部:ぶ}：10から{始:はじ}まる16ビット／ホスト{部:ぶ}：16ビット | 2¹⁶ − 2 = 65,534{台:だい} | {中規模:ちゅうきぼ} |
| C | ネットワーク{部:ぶ}：110から{始:はじ}まる24ビット／ホスト{部:ぶ}：8ビット | 2⁸ − 2 = 254{台:だい} | {小規模:しょうきぼ} |

> | Lớp | Cấu trúc và phạm vi địa chỉ IP | Số host có thể kết nối | Quy mô mạng |
> | --- | --- | ---: | --- |
> | A | Phần mạng 8 bit, bắt đầu bằng 0. Phần host 24 bit. | 2²⁴ − 2 = 16.777.214 | Lớn |
> | B | Phần mạng 16 bit, bắt đầu bằng 10. Phần host 16 bit. | 2¹⁶ − 2 = 65.534 | Vừa |
> | C | Phần mạng 24 bit, bắt đầu bằng 110. Phần host 8 bit. | 2⁸ − 2 = 254 | Nhỏ |

## サブネットマスクによる{分割:ぶんかつ} — Chia mạng bằng mặt nạ mạng con

IPアドレスをクラス{単位:たんい}のネットワークで{運用:うんよう}すると、1つのネットワークに{膨大:ぼうだい}な{数:かず}のホストを{接続:せつぞく}することになります。しかし、{同:おな}じネットワーク{内:ない}で{多:おお}くのホストが{一斉:いっせい}にデータをやり{取:と}りすると{通信:つうしん}{速度:そくど}が{遅:おそ}くなります。そこで、サブネットマスクという{仕組:しく}みを{使:つか}って、ネットワークをサブネットワークという{単位:たんい}に{分割:ぶんかつ}します。

> Khi tổ chức mạng theo lớp địa chỉ IP, một mạng có thể chứa rất nhiều host. Nếu nhiều host trong cùng mạng đồng loạt trao đổi dữ liệu, tốc độ truyền thông sẽ giảm. Vì vậy, người ta dùng mặt nạ mạng con để chia mạng thành các mạng con.

![サブネットワークへの{分割:ぶんかつ} — Các host từ một mạng được chia thành những nhóm nhỏ hơn](assets/tieng-nhat/7-7-2.png)

サブネットマスクは、ネットワーク{部:ぶ}とホスト{部:ぶ}の{境界:きょうかい}を{表:あらわ}す{数値:すうち}で、ネットワーク{部:ぶ}のビットをすべて1、ホスト{部:ぶ}のビットをすべて0で{表:あらわ}します。サブネットマスクを{使:つか}うことで、クラス{単位:たんい}で{固定:こてい}されていたネットワーク{部:ぶ}とホスト{部:ぶ}のビット{数:すう}の{割合:わりあい}を{自由:じゆう}に{変更:へんこう}することができます。

> Mặt nạ mạng con là giá trị thể hiện ranh giới giữa phần mạng và phần host. Các bit ứng với phần mạng đều là 1, các bit ứng với phần host đều là 0. Nhờ mặt nạ, có thể thay đổi cách phân chia số bit giữa hai phần vốn được cố định theo lớp.

![サブネットマスクの{仕組:しく}み — Ví dụ lớp C mở rộng phần mạng thêm 4 bit mạng con, còn lại 4 bit host](assets/tieng-nhat/7-7-3.png)

サブネットマスクは、IPアドレスと{同様:どうよう}に、「1」と「0」を{合計:ごうけい}32{個:こ}{並:なら}べた2{進数:しんすう}のままでは{桁数:けたすう}が{多:おお}く{分:わ}かりづらいため、8ビットずつドット（.）で{区切:くぎ}って10{進数:しんすう}で{表記:ひょうき}することが{一般的:いっぱんてき}です。{例:たと}えば、サブネットマスクが「11111111 11111111 11111111 11110000」の{場合:ばあい}、「255.255.255.240」というふうに{表記:ひょうき}します。

> Giống như địa chỉ IP, mặt nạ mạng con gồm 32 bit 1 và 0. Chuỗi nhị phân dài khó đọc, nên thông thường người ta chia thành từng nhóm 8 bit, viết mỗi nhóm ở hệ thập phân và ngăn cách bằng dấu chấm. Ví dụ, mặt nạ 11111111 11111111 11111111 11110000 được viết là 255.255.255.240.

また、10{進数:しんすう}での{表記:ひょうき}{以外:いがい}に、IPアドレスの{右側:みぎがわ}にスラッシュを{書:か}き、その{後:あと}にサブネットマスクの「1」の{個数:こすう}を{付:つ}け{加:くわ}える{方法:ほうほう}もあります。{先:さき}のサブネットマスクの{例:れい}では、1が28{個:こ}なので「/28」と{短縮:たんしゅく}し、IPアドレスの{右側:みぎがわ}にくっつけて、「202.218.13.138/28」というふうに{表記:ひょうき}します。

> Một cách viết khác là thêm dấu gạch chéo vào bên phải địa chỉ IP, rồi ghi số bit 1 của mặt nạ. Mặt nạ ở ví dụ trên có 28 bit 1 nên được viết gọn là /28 và gắn vào sau địa chỉ, chẳng hạn 202.218.13.138/28.

## ネットワークアドレスとブロードキャストアドレス — Địa chỉ mạng và địa chỉ quảng bá

ホスト{部:ぶ}のビットがすべて「0」のIPアドレス、およびすべて「1」のIPアドレスは、{特別:とくべつ}な{働:はたら}きをするために{予約:よやく}されたアドレスで、ホスト{用:よう}のIPアドレス（ホストアドレス）としては{使用:しよう}できません。

> Hai địa chỉ IP có phần host toàn bit 0 hoặc toàn bit 1 được dành riêng cho các chức năng đặc biệt và không thể cấp cho host.

ホスト{部:ぶ}がすべて「0」のアドレスを、ネットワークアドレスといいます。ネットワーク{自体:じたい}を{表:あらわ}すアドレスとして{使用:しよう}されます。{一方:いっぽう}、ホスト{部:ぶ}がすべて「1」のアドレスを、ブロードキャストアドレスといいます。{同:おな}じネットワーク{内:ない}のすべてのホストに{一斉:いっせい}{送信:そうしん}するために{使:つか}われます。

> Địa chỉ có phần host toàn bit 0 gọi là địa chỉ mạng và đại diện cho chính mạng đó. Địa chỉ có phần host toàn bit 1 gọi là địa chỉ quảng bá, dùng để gửi đồng loạt đến mọi host trong cùng mạng.

つまり、どんなネットワークでも、ホスト{部:ぶ}のアドレスのうち2つはあらかじめ{使用:しよう}することができないので、{各:かく}ネットワークの{使用:しよう}{可能:かのう}なホストアドレス{数:すう}は、「2^（ホスト{部:ぶ}のビット{数:すう}）− 2」となります。

> Vì có hai địa chỉ dành riêng, số địa chỉ có thể cấp cho host trong mỗi mạng theo cách tính này là 2^(số bit phần host) − 2.

### ホストアドレス{数:すう}の{計算:けいさん}{方法:ほうほう} — Cách tính số địa chỉ host

ホストアドレス{数:すう}＝2^（ホスト{部:ぶ}のビット{数:すう}）− 2

> Số địa chỉ host = 2^(số bit phần host) − 2

## ネットワークアドレスやブロードキャストアドレスの{求:もと}め{方:かた} — Cách tìm địa chỉ mạng và địa chỉ quảng bá

{例:たと}えば、IPアドレスが「202.218.13.138」で、サブネットマスクが「255.255.255.0」のホストが{所属:しょぞく}するネットワークの、ネットワークアドレスとブロードキャストアドレスを{求:もと}めてみましょう。

> Ví dụ, hãy tìm địa chỉ mạng và địa chỉ quảng bá của mạng chứa host có IP 202.218.13.138 và mặt nạ 255.255.255.0.

① 10{進数:しんすう}で{表:あらわ}された{数字:すうじ}を2{進数:しんすう}に{変換:へんかん}し、8{桁:けた}のビット{列:れつ}にします（8{桁:けた}に{満:み}たない{場合:ばあい}は、{上位:じょうい}ビットを0で{補:おぎな}い8{桁:けた}にします）。

> ① Đổi từng số thập phân sang nhị phân thành chuỗi 8 bit. Nếu thiếu, bổ sung các bit 0 ở bên trái cho đủ 8 bit.

![2{進数:しんすう}に{変換:へんかん} — Chuyển từng nhóm của địa chỉ IP và mặt nạ sang nhị phân](assets/tieng-nhat/7-7-4.png)

② サブネットマスクの「1」と「0」が{連続:れんぞく}する{部分:ぶぶん}によって、ビット{列:れつ}をネットワーク{部:ぶ}とホスト{部:ぶ}に{分:わ}けます。この{例:れい}では{上位:じょうい}24ビットがネットワーク{部:ぶ}になります。

> ② Dựa vào các dãy bit 1 và bit 0 liên tiếp trong mặt nạ để chia chuỗi bit thành phần mạng và phần host. Trong ví dụ này, 24 bit cao là phần mạng.

![ネットワーク{部:ぶ}とホスト{部:ぶ} — 24 bit đầu là phần mạng, 8 bit cuối là phần host](assets/tieng-nhat/7-7-5.png)

③ ネットワーク{部:ぶ}のビット{列:れつ}を、そのまま{取:と}り{出:だ}します。ホスト{部:ぶ}に、すべて「0」を{入:い}れるとネットワークアドレス、すべて「1」を{入:い}れるとブロードキャストアドレスとなります。

> ③ Giữ nguyên chuỗi bit của phần mạng. Đặt toàn bộ bit phần host thành 0 để được địa chỉ mạng, hoặc thành 1 để được địa chỉ quảng bá.

![10{進数:しんすう}に{変換:へんかん} — Đổi về thập phân, được địa chỉ mạng 202.218.13.0 và địa chỉ quảng bá 202.218.13.255](assets/tieng-nhat/7-7-6.png)

### ココが{出:で}る！ {用語:ようご} — Trọng tâm thi · Thuật ngữ

［サブネットマスク］：ホストアドレス{部:ぶ}を{分割:ぶんかつ}し、{複数:ふくすう}のサブネットワークに{細分化:さいぶんか}する{情報:じょうほう}

> [Mặt nạ mạng con] Thông tin dùng để chia phần địa chỉ host, từ đó chia mạng thành nhiều mạng con.

### ココが{出:で}る！ スキル — Trọng tâm thi · Kỹ năng

→IPアドレスとサブネットマスクからネットワーク{部:ぶ}とホスト{部:ぶ}を{区別:くべつ}し、ホストが{所属:しょぞく}するネットワークアドレスやブロードキャストアドレス、{接続:せつぞく}{可能:かのう}なホスト{数:すう}を{求:もと}められるようにしておこう。

> Hãy luyện cách phân biệt phần mạng và phần host từ địa chỉ IP và mặt nạ, rồi tìm địa chỉ mạng, địa chỉ quảng bá và số host có thể kết nối.

## Tóm tắt cần nhớ

- IPv4 có 32 bit, gồm phần mạng (ネットワーク{部:ぶ}) và phần host (ホスト{部:ぶ}).
- Lớp A, B, C lần lượt mở đầu bằng 0, 10, 110 và dành 8, 16, 24 bit cho phần mạng theo lớp.
- Mặt nạ mạng con (サブネットマスク) dùng dãy bit 1 cho phần mạng và dãy bit 0 cho phần host. /n nghĩa là có n bit 1.
- Giữ nguyên phần mạng, đặt phần host toàn 0 để tìm địa chỉ mạng (ネットワークアドレス), hoặc toàn 1 để tìm địa chỉ quảng bá (ブロードキャストアドレス).
- Với h bit phần host, cách tính trong bài cho 2^h − 2 địa chỉ có thể cấp cho host.
