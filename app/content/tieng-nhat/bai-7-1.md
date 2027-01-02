# 7-1 LANとWAN — LAN và WAN

## LANは{小規模:しょうきぼ}ネットワーク — LAN là mạng quy mô nhỏ

コンピュータとコンピュータを{接続:せつぞく}したものをネットワークといいます。{中:なか}でも、{家庭内:かていない}や{会社内:かいしゃない}など、{同:おな}じ{建物:たてもの}の{中:なか}のような{狭:せま}い{空間:くうかん}に{構成:こうせい}される{小:ちい}さな{規模:きぼ}のネットワークをLAN（Local Area Network）といいます。LANに{接続:せつぞく}したコンピュータ{間:かん}では、ネットワーク{経由:けいゆ}でデータをやり{取:と}りしたり、プリンタや{記憶装置:きおくそうち}を{共有:きょうゆう}したりすることができます。

> Hệ thống kết nối các máy tính với nhau được gọi là mạng. Mạng quy mô nhỏ được thiết lập trong một không gian hẹp như trong cùng một tòa nhà, trong gia đình hoặc trong công ty, được gọi là LAN (Local Area Network). Các máy tính kết nối với LAN có thể trao đổi dữ liệu qua mạng và dùng chung máy in hoặc thiết bị lưu trữ.

## LANのアクセス{制御方式:せいぎょほうしき} — Phương thức điều khiển truy cập LAN

LANには、{入出力:にゅうしゅつりょく}を{行:おこな}うコンピュータである{端末:たんまつ}が{多数:たすう}{接続:せつぞく}していますが、これらの{端末:たんまつ}が、てんでばらばらにデータを{送信:そうしん}すると、ネットワークが{混乱:こんらん}してしまいます。{共有:きょうゆう}している{伝送路:でんそうろ}を{使:つか}って{通信:つうしん}するためには、データを{送:おく}るルールが{必要:ひつよう}です。{特:とく}に、1{本:ほん}の{伝送路:でんそうろ}をすべての{機器:きき}や{端末:たんまつ}で{共有:きょうゆう}する{接続形態:せつぞくけいたい}では、{送信:そうしん}する{信号:しんごう}がぶつからないような{仕組:しく}みが{必要:ひつよう}です。どの{端末:たんまつ}に{優先:ゆうせん}してデータ{送信:そうしん}させるかを{決:き}めるルールを、アクセス{制御方式:せいぎょほうしき}といいます。{代表的:だいひょうてき}なアクセス{制御方式:せいぎょほうしき}は、{次:つぎ}のとおりです。

> LAN kết nối nhiều thiết bị đầu cuối, tức các máy tính thực hiện nhập và xuất dữ liệu. Nếu chúng tùy tiện gửi dữ liệu, mạng sẽ bị xáo trộn. Để liên lạc qua đường truyền dùng chung, cần có quy tắc gửi dữ liệu. Đặc biệt, khi mọi thiết bị dùng chung một đường truyền, cần có cơ chế tránh va chạm tín hiệu. Quy tắc quyết định thiết bị đầu cuối nào được ưu tiên gửi dữ liệu gọi là phương thức điều khiển truy cập. Sau đây là một phương thức tiêu biểu.

## CSMA/CD{方式:ほうしき} — Phương thức CSMA/CD

{回線:かいせん}が{使用中:しようちゅう}かを{調:しら}べ、{使用中:しようちゅう}でなければ{送信:そうしん}する{方式:ほうしき}がCSMA/CD{方式:ほうしき}です。もし{他:ほか}の{端末:たんまつ}とバッティングして{信号:しんごう}の{衝突:しょうとつ}を{検出:けんしゅつ}した{場合:ばあい}は、お{互:たが}いにしばらく{待:ま}ってタイミングをずらして{再送:さいそう}します。{端末:たんまつ}の{台数:だいすう}が{増:ふ}えると、{衝突回数:しょうとつかいすう}が{増:ふ}えて{待:ま}つ{時間:じかん}が{多:おお}くなるため、{処理速度:しょりそくど}が{低下:ていか}しやすくなります。

> Với CSMA/CD, thiết bị kiểm tra đường truyền và chỉ gửi khi đường truyền rảnh. Nếu phát hiện va chạm tín hiệu với thiết bị đầu cuối khác, các bên đợi một lúc rồi gửi lại ở những thời điểm lệch nhau. Khi số thiết bị đầu cuối tăng, số lần va chạm và thời gian chờ tăng, khiến tốc độ xử lý dễ giảm.

### ココが{出:で}る！ {用語:ようご} — Thuật ngữ hay thi

［CSMA/CD{方式:ほうしき}］：{衝突:しょうとつ}した{場合:ばあい}、しばらく{待:ま}ってから{再送:さいそう}

> [CSMA/CD] Khi xảy ra va chạm, đợi một lúc rồi gửi lại.

## WANは{広域:こういき}ネットワーク — WAN là mạng diện rộng

LANは{狭:せま}い{域内用:いきないよう}のネットワークでした。それに{対:たい}して、WAN（Wide Area Network）は、{地理的:ちりてき}に{離:はな}れた{場所:ばしょ}にあるLAN{同士:どうし}を{接続:せつぞく}した{広域:こういき}ネットワークのことです。WANを{構築:こうちく}する{場合:ばあい}には、{私有地:しゆうち}を{越:こ}えて{勝手:かって}にケーブルを{敷設:ふせつ}することはできないため、NTTやKDDIといった{電気通信事業者:でんきつうしんじぎょうしゃ}によって{提供:ていきょう}される{電気通信:でんきつうしん}サービスを{利用:りよう}します。インターネットは、{世界規模:せかいきぼ}で{実現:じつげん}されているWANであるともいえます。

> LAN phục vụ một khu vực hẹp. WAN (Wide Area Network) là mạng diện rộng kết nối các LAN ở những địa điểm cách xa nhau về địa lý. Khi xây dựng WAN, do không thể tùy ý đặt cáp qua đất tư nhân, người ta sử dụng dịch vụ viễn thông của các nhà cung cấp như NTT và KDDI. Có thể xem Internet là một WAN có quy mô toàn cầu.

## WANの{形態:けいたい} — Các hình thức WAN

WANサービスは、{接続:せつぞく}と{通信:つうしん}の{形態:けいたい}によって{分類:ぶんるい}できます。{代表的:だいひょうてき}なものを{説明:せつめい}します。

> Có thể phân loại dịch vụ WAN theo hình thức kết nối và truyền thông. Sau đây là các hình thức tiêu biểu.

## {専用線方式:せんようせんほうしき} — Phương thức đường truyền riêng

{専用線方式:せんようせんほうしき}では、{接続:せつぞく}したいLAN{同士:どうし}や{端末同士:たんまつどうし}を、{専用:せんよう}の{通信回線:つうしんかいせん}で{接続:せつぞく}します。{回線:かいせん}を{独:ひと}り{占:じ}めできるので、セキュリティが{高:たか}く、{通信速度:つうしんそくど}は{安定:あんてい}します。{決:き}まった{相手先:あいてさき}と{大量:たいりょう}のデータを{交換:こうかん}する{場合:ばあい}に{利用:りよう}され、{通信料金:つうしんりょうきん}は、{距離:きょり}や{通信速度:つうしんそくど}によって{決:き}まります。

> Phương thức này nối các LAN hoặc thiết bị đầu cuối cần liên lạc với nhau bằng đường truyền riêng. Do được sử dụng độc quyền đường truyền, tính bảo mật cao và tốc độ liên lạc ổn định. Phương thức này được dùng khi trao đổi lượng lớn dữ liệu với một đối tác cố định. Cước phụ thuộc vào khoảng cách và tốc độ truyền thông.

![{専用線方式:せんようせんほうしき} — Đường truyền riêng kết nối một đối một](assets/tieng-nhat/7-1-1.png)

## パケット{交換方式:こうかんほうしき} — Phương thức chuyển mạch gói

データをパケットと{呼:よ}ばれる{小:ちい}さな{単位:たんい}に{分割:ぶんかつ}し、{共有回線:きょうゆうかいせん}を{経由:けいゆ}して{相手:あいて}に{送:おく}る{方式:ほうしき}がパケット{交換方式:こうかんほうしき}です。パケット{交換方式:こうかんほうしき}では、{複数:ふくすう}の{端末:たんまつ}が{回線:かいせん}を{共有:きょうゆう}することができるため{効率的:こうりつてき}ですが、{通信速度:つうしんそくど}は{遅:おそ}くなります。{通信費用:つうしんひよう}は、パケット{単位:たんい}での{従量制:じゅうりょうせい}か、{固定料金制:こていりょうきんせい}です。

> Chuyển mạch gói chia dữ liệu thành các đơn vị nhỏ gọi là gói rồi gửi đến bên nhận qua đường truyền dùng chung. Nhiều thiết bị đầu cuối có thể chia sẻ đường truyền nên cách này sử dụng đường truyền hiệu quả, nhưng tốc độ truyền chậm hơn. Cước được tính theo số gói hoặc theo mức phí cố định.

![パケット{交換方式:こうかんほうしき} — Bộ chuyển mạch lưu gói và chuyển theo đích trên đường truyền dùng chung](assets/tieng-nhat/7-1-2.png)

## WANサービスの{種類:しゅるい} — Các loại dịch vụ WAN

{現在:げんざい}、{個人向:こじんむ}けや{会社向:かいしゃむ}けに、さまざまな{種類:しゅるい}のWANサービスが{提供:ていきょう}されています。よく{出題:しゅつだい}される{代表的:だいひょうてき}なWANサービスとしてFTTHがあります。

> Hiện có nhiều loại dịch vụ WAN dành cho cá nhân và doanh nghiệp. FTTH là một dịch vụ WAN tiêu biểu thường gặp trong đề thi.

## FTTH（Fiber To The Home） — Cáp quang đến tận nhà

FTTHは{光:ひかり}ファイバー{回線:かいせん}を{各家庭:かくかてい}まで{引:ひ}き{込:こ}み、{電話:でんわ}やケーブルテレビ、インターネットを{統合:とうごう}した{通信:つうしん}を{実現:じつげん}する、{高速:こうそく}データ{通信:つうしん}サービスです。

> FTTH là dịch vụ truyền dữ liệu tốc độ cao kéo đường cáp quang đến từng hộ gia đình để cung cấp dịch vụ liên lạc tích hợp điện thoại, truyền hình cáp và Internet.

## Tóm tắt cần nhớ

- LAN là mạng quy mô nhỏ, cho phép {共有:きょうゆう} máy in và thiết bị lưu trữ.
- CSMA/CD{方式:ほうしき} kiểm tra đường truyền trước khi gửi. Khi va chạm, các nút chờ rồi gửi lại lệch thời điểm.
- WAN là {広域:こういき}ネットワーク kết nối các LAN cách xa nhau.
- {専用線方式:せんようせんほうしき} dùng đường riêng với tốc độ ổn định, cước phụ thuộc khoảng cách và tốc độ.
- パケット{交換方式:こうかんほうしき} chia dữ liệu thành gói để dùng chung đường truyền.
- FTTH kéo {光:ひかり}ファイバー đến từng hộ gia đình.
