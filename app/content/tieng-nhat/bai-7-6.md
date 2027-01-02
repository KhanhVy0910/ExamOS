# 7-6 IPアドレス — Địa chỉ IP

## IPアドレスとは — Địa chỉ IP là gì?

インターネットでは、TCP/IPというプロトコルを{使:つか}って{通信:つうしん}が{行:おこな}われています。TCP/IPのネットワークでは、{通信相手:つうしんあいて}を{特定:とくてい}するために、コンピュータや{通信機器:つうしんきき}1つ1つにそれぞれ{世界中:せかいじゅう}で{一意:いちい}の{認識番号:にんしきばんごう}が{割:わ}り{振:ふ}られています。この{番号:ばんごう}をIPアドレスといいます。{言:い}わばTCP/IPネットワーク{世界:せかい}での{住所:じゅうしょ}です。

> Trên Internet, việc truyền thông sử dụng giao thức TCP/IP. Trong mạng TCP/IP, để xác định đối tác liên lạc, mỗi máy tính và thiết bị truyền thông được gán một số nhận dạng duy nhất trên toàn thế giới. Số này được gọi là địa chỉ IP, có thể hiểu là địa chỉ của thiết bị trong thế giới mạng TCP/IP.

コンピュータは「0」と「1」の2つの{数字:すうじ}しか{扱:あつか}うことができないため、IPアドレスも2{進数:しんすう}で{表現:ひょうげん}します。{世界中:せかいじゅう}のコンピュータすべてにIPアドレスを{割:わ}り{振:ふ}っても{充分:じゅうぶん}な{数:かず}になるよう、32{桁:けた}の2{進数:しんすう}を{使:つか}って、{約:やく}43{億:おく}{台:だい}のコンピュータを{識別:しきべつ}できるようにしたのが、{現在:げんざい}{広:ひろ}く{普及:ふきゅう}しているIPv4というプロトコルです。IPv4アドレスは、{通常:つうじょう}は{私:わたし}たち{人間:にんげん}に{分:わ}かりやすいよう、8ビットごとにドットで{区切:くぎ}った{上:うえ}で、2{進数:しんすう}を10{進数:しんすう}に{計算:けいさん}し{直:なお}した1〜3{桁:けた}ずつ4{組:くみ}の{数字:すうじ}で{書:か}き{表:あらわ}されます。

> Vì máy tính chỉ xử lý hai chữ số 0 và 1, địa chỉ IP cũng được biểu diễn dưới dạng nhị phân. IPv4, giao thức hiện được dùng rộng rãi, sử dụng 32 chữ số nhị phân để có thể phân biệt khoảng 4,3 tỷ máy tính. Mục đích ban đầu là có đủ địa chỉ cho mọi máy tính trên thế giới. Để con người dễ đọc, địa chỉ IPv4 thường được chia thành bốn nhóm 8 bit. Sau khi đổi sang hệ thập phân, mỗi nhóm có từ một đến ba chữ số và được ngăn cách bằng dấu chấm.

![IPアドレス — Địa chỉ IP: chia thành từng nhóm 8 bit rồi đổi sang hệ thập phân](assets/tieng-nhat/7-6-1.png)

### これも{知:し}っとこ：ping — Tìm hiểu thêm về ping

pingは、ネットワークに{接続:せつぞく}されたコンピュータに{対:たい}して{確認用:かくにんよう}のデータを{送:おく}り、{相手:あいて}からの{応答:おうとう}が{返:かえ}ってくることで、{相手:あいて}コンピュータと、そこに{至:いた}るまでのネットワークが{正常:せいじょう}に{動作:どうさ}していることを{確認:かくにん}するコマンドです。{到達不能:とうたつふのう}の{場合:ばあい}、{障害:しょうがい}が{発生:はっせい}していると{考:かんが}えられます。

> ping là lệnh gửi dữ liệu kiểm tra đến một máy tính nối mạng. Khi có phản hồi, lệnh giúp xác nhận máy đích và đường mạng đến đó hoạt động bình thường. Nếu không thể đến được đích, có thể đã xảy ra sự cố.

## ポート{番号:ばんごう} — Số cổng

ポート{番号:ばんごう}とは、トランスポート{層:そう}のTCP、UDPにおいて{識別:しきべつ}される{情報:じょうほう}です。IPアドレスが{個々:ここ}のコンピュータを{識別:しきべつ}するのに{対:たい}し、ポート{番号:ばんごう}は{個々:ここ}のアプリケーションを{識別:しきべつ}します。{例:たと}えば、1{台:だい}のコンピュータで{複数:ふくすう}のアプリケーションを{用:もち}いて{通信:つうしん}を{行:おこな}うときに、{分割:ぶんかつ}されたデータのかたまりであるパケットがどのアプリケーションのものであるかを{示:しめ}します。ポート{番号:ばんごう}のうち、0〜1023はウェルノウンポートと{呼:よ}ばれ、よく{使:つか}われるアプリケーション{用:よう}に{予約:よやく}されています。{例:たと}えば、HTTPは80{番:ばん}です。1024{以降:いこう}は、クライアント{側:がわ}の{送信元:そうしんもと}ポートとしても{割:わ}り{当:あ}てられます。

> Số cổng là thông tin định danh trong TCP và UDP ở tầng giao vận. Địa chỉ IP xác định máy tính, còn số cổng xác định từng ứng dụng. Chẳng hạn, khi nhiều ứng dụng cùng liên lạc trên một máy, số cổng cho biết gói tin, tức một phần dữ liệu đã được chia nhỏ, thuộc về ứng dụng nào. Các cổng từ 0 đến 1023 gọi là cổng thông dụng (well-known ports), được dành cho các ứng dụng thường dùng. Ví dụ, HTTP dùng cổng 80. Các cổng từ 1024 trở lên cũng có thể được cấp làm cổng nguồn phía máy khách.

パケットがやり{取:と}りされるときは、{送信時:そうしんじ}と{受信時:じゅしんじ}でパケットに{指定:してい}されたポート{番号:ばんごう}が{入:い}れ{替:か}わります。{例:たと}えば、PCからWebサーバあてのパケットで、{送信元:そうしんもと}ポート{番号:ばんごう}が50001、{宛先:あてさき}ポート{番号:ばんごう}が80のとき、WebサーバからPCへの{戻:もど}りパケットは、{送信元:そうしんもと}ポート{番号:ばんごう}が80、{宛先:あてさき}ポート{番号:ばんごう}が50001になります。

> Khi trao đổi gói tin theo hai chiều, cổng nguồn và cổng đích hoán đổi vị trí trên gói phản hồi. Ví dụ, nếu gói tin từ PC đến máy chủ Web có cổng nguồn 50001 và cổng đích 80, gói phản hồi từ máy chủ Web về PC có cổng nguồn 80 và cổng đích 50001.

### これも{知:し}っとこ：ポートスキャナ — Tìm hiểu thêm về công cụ quét cổng

ポートスキャナとは、ネットワークに{接続:せつぞく}されたコンピュータの{通信可能:つうしんかのう}なポート{番号:ばんごう}を{調:しら}べるソフトウェアです。{不要:ふよう}なポートが{有効:ゆうこう}でサービスが{稼働:かどう}していると、インターネットからの{攻撃対象:こうげきたいしょう}となる{可能性:かのうせい}があるため、セキュリティ{上:じょう}の{設定:せってい}を{検査:けんさ}する{目的:もくてき}で{利用:りよう}します。

> Công cụ quét cổng là phần mềm kiểm tra những cổng mà một máy tính nối mạng có thể dùng để liên lạc. Nếu một cổng không cần thiết vẫn mở và có dịch vụ đang chạy, dịch vụ đó có thể trở thành mục tiêu tấn công qua Internet. Vì thế, công cụ này được dùng để kiểm tra cấu hình bảo mật.

## DNS — Hệ thống tên miền DNS

{前:まえ}ページで{説明:せつめい}したように、IPアドレスは「203.216.247.249」のような{表記:ひょうき}になりますが、それでもやはりすぐには{覚:おぼ}えられません。

> Như đã giải thích ở trang trước, địa chỉ IP được viết dưới dạng như `203.216.247.249`. Dù vậy, dạng này vẫn khó nhớ ngay.

そこで、さらに{分:わ}かりやすく、{文字:もじ}や{数字:すうじ}を{使:つか}って「yahoo.co.jp」のような{別名:べつめい}を{付:つ}けることにしました。これがドメイン{名:めい}です。

> Để dễ nhận biết hơn, người ta dùng chữ và số để đặt tên thay thế, chẳng hạn `yahoo.co.jp`. Đó là tên miền.

IPアドレスとドメイン{名:めい}は、{対応:たいおう}していないと{混乱:こんらん}してしまいます。IPアドレスとドメイン{名:めい}の{対応付:たいおうづ}けを{管理:かんり}する{仕組:しく}みをDNS（Domain Name System）といいます。

> Địa chỉ IP và tên miền cần được ánh xạ với nhau để tránh nhầm lẫn. Cơ chế quản lý ánh xạ đó gọi là DNS (Domain Name System), tức hệ thống tên miền.

![IPアドレスとドメイン{名:めい} — Máy chủ DNS ánh xạ 202.218.13.138 với www.impress.co.jp](assets/tieng-nhat/7-6-2.png)

### ココが{出:で}る！ {用語:ようご} — Thuật ngữ hay thi

- ［ping］：IPネットワークで、{通信相手:つうしんあいて}との{接続性:せつぞくせい}を{確認:かくにん}するコマンド
- ［ポート{番号:ばんごう}］：TCP・UDPにおいて、{通信相手:つうしんあいて}のアプリケーションを{識別:しきべつ}するための{情報:じょうほう}
- ［DNS］：IPアドレスとドメイン{名:めい}の{対応付:たいおうづ}けを{管理:かんり}する{仕組:しく}み

> - ping là lệnh kiểm tra khả năng kết nối với máy đích trên mạng IP.
> - Số cổng là thông tin để xác định ứng dụng của đối tác liên lạc trong TCP và UDP.
> - DNS quản lý ánh xạ giữa địa chỉ IP và tên miền.

## グローバルIPアドレスとプライベートIPアドレス — Địa chỉ IP công cộng và địa chỉ IP riêng

32ビットの2{進数:しんすう}であるIPアドレスで{管理:かんり}できるコンピュータや{通信機器:つうしんきき}の{台数:だいすう}は、{最大:さいだい}{約:やく}43{億:おく}{台:だい}です。しかし、インターネットに{接続:せつぞく}するコンピュータの{数:かず}は、{今:いま}も{世界中:せかいじゅう}で{爆発的:ばくはつてき}に{増:ふ}え{続:つづ}けていて、1{台:だい}に1つずつIPアドレスを{割:わ}り{当:あ}てていくと、IPアドレスが{足:た}りません。

> Với địa chỉ IP biểu diễn bằng 32 bit nhị phân, số máy tính và thiết bị truyền thông có thể quản lý tối đa là khoảng 4,3 tỷ. Số máy tính kết nối Internet trên thế giới vẫn tăng rất nhanh, nên sẽ thiếu địa chỉ IP nếu cấp cho mỗi máy một địa chỉ.

そこで、IPアドレスを{節約:せつやく}するために、IPアドレスをグローバルIPアドレスとプライベートIPアドレスに{使:つか}い{分:わ}けることにしました。

> Để tiết kiệm địa chỉ IP, người ta phân biệt hai cách sử dụng: địa chỉ IP công cộng và địa chỉ IP riêng.

グローバルIPアドレスは、{直接:ちょくせつ}インターネットに{接続:せつぞく}するコンピュータだけに{割:わ}り{振:ふ}られるIPアドレスです。NIC（Network Information Center）という{機関:きかん}が、{世界中:せかいじゅう}で{重複:ちょうふく}しないようにアドレスを{発行:はっこう}しています。

> Địa chỉ IP công cộng chỉ được cấp cho máy tính kết nối trực tiếp với Internet. Tổ chức NIC (Network Information Center) cấp phát địa chỉ sao cho chúng không trùng lặp trên toàn thế giới.

これに{対:たい}して、プライベートIPアドレスは、インターネットに{直接:ちょくせつ}{接続:せつぞく}しないコンピュータが{使:つか}うIPアドレスです。{家庭:かてい}や{企業内:きぎょうない}LANなどの{私的:してき}なネットワーク{内:ない}のコンピュータは、ネットワーク{内:ない}ではプライベートIPアドレスを{使:つか}って{通信:つうしん}を{行:おこな}います。そして、インターネットに{接続:せつぞく}するときは、グローバルIPアドレスをもった{通信機器:つうしんきき}を{通:つう}じて{接続:せつぞく}します。このように{複数:ふくすう}のコンピュータで1つのグローバルIPアドレスを{共用:きょうよう}することで、IPアドレスを{節約:せつやく}しているのです。

> Địa chỉ IP riêng dùng cho máy tính không kết nối trực tiếp với Internet. Máy tính trong mạng riêng, chẳng hạn LAN gia đình hoặc doanh nghiệp, sử dụng địa chỉ IP riêng để liên lạc trong nội bộ mạng. Khi truy cập Internet, chúng kết nối thông qua thiết bị truyền thông có địa chỉ IP công cộng. Việc nhiều máy tính dùng chung một địa chỉ IP công cộng giúp tiết kiệm địa chỉ.

プライベートIPアドレスの{範囲:はんい}は{以下:いか}のとおり、あらかじめ{決:き}められています。

> Các dải địa chỉ IP riêng đã được quy định sẵn như dưới đây.

〈プライベートIPアドレスの{範囲:はんい}〉

> Dải địa chỉ IP riêng

| | |
| --- | --- |
| クラスA | 10.0.0.0 ～ 10.255.255.255 |
| クラスB | 172.16.0.0 ～ 172.31.255.255 |
| クラスC | 192.168.0.0 ～ 192.168.255.255 |

> | | |
> | --- | --- |
> | Lớp A | 10.0.0.0 – 10.255.255.255 |
> | Lớp B | 172.16.0.0 – 172.31.255.255 |
> | Lớp C | 192.168.0.0 – 192.168.255.255 |

### これも{知:し}っとこ：ループバックアドレス — Tìm hiểu thêm về địa chỉ loopback

{先頭:せんとう}の1バイトが127で{始:はじ}まるIPアドレスは、ループバックアドレスといい、{自分自身:じぶんじしん}を{指:さ}す{特別:とくべつ}なアドレスとして{決:き}められています。そのため、グローバルIPアドレスとして{使用:しよう}することはできません。

> Địa chỉ IP có byte đầu tiên bằng 127 được gọi là địa chỉ loopback, một địa chỉ đặc biệt trỏ về chính thiết bị đó. Vì vậy, địa chỉ này không thể dùng làm địa chỉ IP công cộng.

### ココが{出:で}る！ スキル — Kỹ năng hay thi

→IPアドレスから、グローバルIPアドレスなのか、プライベートIPアドレスなのかを{見分:みわ}けられるようにしておこう。

> Hãy luyện cách nhìn vào một địa chỉ IP để phân biệt địa chỉ IP công cộng với địa chỉ IP riêng.

## NATとNAPT（IPマスカレード） — NAT và NAPT (IP masquerade)

プライベートIPアドレスを{割:わ}り{振:ふ}られたコンピュータがインターネットに{接続:せつぞく}する{際:さい}に、プライベートIPアドレスとグローバルIPアドレスの{相互変換:そうごへんかん}を{行:おこな}う{技術:ぎじゅつ}が、NATとNAPT（IPマスカレード）です。アドレスの{相互変換:そうごへんかん}は、{通常:つうじょう}、ルータという{通信機器:つうしんきき}によって{行:おこな}われます。

> NAT và NAPT (IP masquerade) là hai kỹ thuật chuyển đổi qua lại giữa địa chỉ IP riêng và địa chỉ IP công cộng khi một máy được cấp địa chỉ riêng kết nối Internet. Việc chuyển đổi thường do thiết bị truyền thông gọi là bộ định tuyến thực hiện.

### NAT（Network Address Translation） — Chuyển đổi địa chỉ mạng

NATは、プライベートIPアドレスとグローバルIPアドレスを1{対:たい}1で{相互変換:そうごへんかん}します。そのため、ルータがもっているグローバルIPアドレスが{少:すく}ないと、インターネットに{接続:せつぞく}できないコンピュータが{出:で}てくる{可能性:かのうせい}があります。

> NAT chuyển đổi hai chiều giữa địa chỉ IP riêng và địa chỉ IP công cộng theo kiểu một-một. Vì vậy, nếu bộ định tuyến có quá ít địa chỉ IP công cộng, một số máy có thể không kết nối được Internet.

![NATの{仕組:しく}み — NAT: bộ định tuyến chuyển đổi một-một, mỗi máy dùng một IP công cộng](assets/tieng-nhat/7-6-3.png)

### NAPT（IPマスカレード） — NAPT (IP masquerade)

{一方:いっぽう}、NAPT（Network Address Port Translation）は、{複数:ふくすう}のプライベートIPアドレスを1つのグローバルIPアドレスに、{多:た}{対:たい}1で{変換:へんかん}します。そのため、グローバルIPアドレスが1つあれば、{複数:ふくすう}のコンピュータを{同時:どうじ}にインターネットに{接続:せつぞく}することができます。

> NAPT (Network Address Port Translation) chuyển nhiều địa chỉ IP riêng thành một địa chỉ IP công cộng theo kiểu nhiều-một. Nhờ đó, chỉ cần một địa chỉ IP công cộng là nhiều máy tính có thể kết nối Internet cùng lúc.

![NAPTの{仕組:しく}み — NAPT: bộ định tuyến chuyển đổi nhiều-một để các máy dùng chung một IP công cộng](assets/tieng-nhat/7-6-4.png)

## {動的:どうてき}にIPアドレスを{割:わ}り{当:あ}てるDHCP — DHCP cấp phát động địa chỉ IP

ネットワークに{接続:せつぞく}するときだけコンピュータにIPアドレスを{自動的:じどうてき}に{割:わ}り{当:あ}て、{終了時:しゅうりょうじ}には{同:おな}じく{自動的:じどうてき}に{回収:かいしゅう}するプロトコルをDHCP（Dynamic Host Configuration Protocol）といいます。DHCPを{使:つか}えば、コンピュータの{数:かず}が{多:おお}くなっても{手動:しゅどう}で{設定:せってい}する{必要:ひつよう}がないため、IPアドレスを{効率的:こうりつてき}に{管理:かんり}できます。

> DHCP (Dynamic Host Configuration Protocol) là giao thức tự động cấp địa chỉ IP cho máy tính khi máy kết nối mạng và tự động thu hồi địa chỉ khi kết nối kết thúc. Với DHCP, dù số lượng máy tăng lên, người quản trị vẫn có thể quản lý địa chỉ IP hiệu quả vì không cần cấu hình từng máy bằng tay.

![DHCPによるIPアドレスの{回収:かいしゅう}と{割当:わりあ}て — Máy A trả 192.168.1.5 khi ngắt kết nối, máy chủ DHCP thu hồi rồi cấp lại cho máy B](assets/tieng-nhat/7-6-5.png)

### これも{知:し}っとこ：IPv6 — Tìm hiểu thêm về IPv6

{世界中:せかいじゅう}でインターネットが{使:つか}われるようになり、IPアドレス{不足:ぶそく}を{解消:かいしょう}するため、{次世代:じせだい}のプロトコルが{考:かんが}え{出:だ}されました。これをIPv6といいます。IPv6では、IPアドレスは128ビットで{構成:こうせい}され、{約:やく}340{澗:かん}（340{兆:ちょう}の1{兆:ちょう}{倍:ばい}の1{兆:ちょう}{倍:ばい}）{個:こ}のIPアドレスが{使:つか}えるようになります。アドレス{表記法:ひょうきほう}として、アドレスの16{進数表記:しんすうひょうき}を4{文字:もじ}（16ビット）ずつコロン（：）で{区切:くぎ}る{方法:ほうほう}があります。

> Khi Internet được sử dụng trên khắp thế giới, người ta phát triển giao thức thế hệ mới để giải quyết tình trạng thiếu địa chỉ IP. Giao thức này gọi là IPv6. Địa chỉ IPv6 có 128 bit, cho phép biểu diễn khoảng 3,4 × 10³⁸ địa chỉ. Một cách viết là biểu diễn địa chỉ ở hệ thập lục phân, dùng dấu hai chấm để phân cách các nhóm 4 ký tự (16 bit).

### ココが{出:で}る！ {用語:ようご} — Thuật ngữ hay thi

- ［NAT］：プライベートIPアドレスとグローバルIPアドレスを1{対:たい}1で{変換:へんかん}
- ［NAPT（IPマスカレード）］：プライベートIPアドレスとグローバルIPアドレスを{多:た}{対:たい}1で{変換:へんかん}
- ［DHCP］：IPアドレスを{自動的:じどうてき}に{割:わ}り{当:あ}てるプロトコル
- ［IPv6］：{次世代:じせだい}のプロトコル。IPアドレスは128ビット

> - NAT chuyển đổi một-một giữa địa chỉ IP riêng và địa chỉ IP công cộng.
> - NAPT (IP masquerade) chuyển đổi nhiều-một giữa địa chỉ IP riêng và địa chỉ IP công cộng.
> - DHCP là giao thức tự động cấp địa chỉ IP.
> - IPv6 là giao thức thế hệ mới, sử dụng địa chỉ IP 128 bit.

## Tóm tắt cần nhớ

- IPv4 dài 32 bit và viết thành bốn nhóm thập phân (10{進数:しんすう}) từ 0 đến 255, ngăn cách bằng dấu chấm.
- Số cổng (ポート{番号:ばんごう}) xác định ứng dụng trong TCP hoặc UDP. Cổng 0–1023 là cổng thông dụng, HTTP dùng cổng 80.
- ping kiểm tra khả năng kết nối ({接続性:せつぞくせい}). DNS quản lý ánh xạ giữa tên miền (ドメイン{名:めい}) và địa chỉ IP.
- Ba dải IP riêng (プライベートIPアドレス) là 10.0.0.0/8, 172.16.0.0/12 và 192.168.0.0/16. Địa chỉ bắt đầu bằng 127 dành cho loopback (ループバックアドレス).
- NAT chuyển đổi một-một (1{対:たい}1). NAPT chuyển đổi nhiều-một ({多:た}{対:たい}1) để nhiều máy dùng chung một IP công cộng.
- DHCP tự động cấp ({割:わ}り{当:あ}て) và thu hồi ({回収:かいしゅう}) địa chỉ IP.
- IPv6 dài 128 bit và có thể viết dưới dạng các nhóm 4 chữ số thập lục phân (16{進数:しんすう}), ngăn cách bằng dấu hai chấm.
