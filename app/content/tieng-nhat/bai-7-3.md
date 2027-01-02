# 7-3 LAN間接続装置 — Thiết bị kết nối LAN

## LANで{利用:りよう}するネットワーク{機器:きき} — Thiết bị mạng dùng trong LAN

{端末:たんまつ}やプリンタをLANに{接続:せつぞく}したり、LAN{同士:どうし}を{接続:せつぞく}したりするためには、{接続:せつぞく}するためのネットワーク{機器:きき}が{必要:ひつよう}です。それぞれのネットワーク{機器:きき}は{役割:やくわり}によって、OSI{基本参照:きほんさんしょう}モデルのどの{階層:かいそう}で{動作:どうさ}するかが{異:こと}なります。

> Để nối thiết bị đầu cuối hoặc máy in vào LAN, hay nối các LAN với nhau, cần có thiết bị mạng. Tùy vai trò, mỗi thiết bị mạng hoạt động ở một tầng khác nhau của mô hình tham chiếu OSI.

## リピータ — Bộ lặp

{弱:よわ}くなった{信号波形:しんごうはけい}を{増幅:ぞうふく}することで、{伝送距離:でんそうきょり}を{延長:えんちょう}するネットワーク{機器:きき}です。OSI{基本参照:きほんさんしょう}モデル{第:だい}1{層:そう}である{物理層:ぶつりそう}で{動作:どうさ}します。

> Bộ lặp là thiết bị mạng khuếch đại dạng sóng của tín hiệu đã suy yếu để tăng khoảng cách truyền. Nó hoạt động ở tầng 1, tầng vật lý của mô hình tham chiếu OSI.

![リピータ — Bộ lặp khôi phục dạng sóng tín hiệu](assets/tieng-nhat/7-3-1.png)

## ブリッジ — Cầu nối

{宛先:あてさき}のMACアドレスを{見:み}て、{同一:どういつ}ネットワーク{内:ない}でデータを{中継:ちゅうけい}するネットワーク{機器:きき}です。{特:とく}に、LANケーブルの{接続:せつぞく}ポートを{複数:ふくすう}もち、{宛先:あてさき}MACアドレスが{存在:そんざい}するLANポートだけに{転送:てんそう}するものを、スイッチングハブ（レイヤ2スイッチ）といいます。OSI{基本参照:きほんさんしょう}モデル{第:だい}2{層:そう}であるデータリンク{層:そう}で{動作:どうさ}します。

> Cầu nối là thiết bị mạng xem địa chỉ MAC đích để chuyển tiếp dữ liệu trong cùng một mạng. Thiết bị có nhiều cổng cắm cáp LAN và chỉ chuyển tiếp đến cổng LAN tương ứng với địa chỉ MAC đích gọi là switching hub (bộ chuyển mạch tầng 2). Thiết bị hoạt động ở tầng 2, tầng liên kết dữ liệu của mô hình tham chiếu OSI.

![ブリッジ — Cầu nối chuyển tiếp theo địa chỉ MAC đích](assets/tieng-nhat/7-3-2.png)

### これも{知:し}っとこ：MACアドレス — Cần biết thêm về địa chỉ MAC

MACアドレスとは、{機器:きき}が{工場:こうじょう}から{出荷:しゅっか}されるときに、1{台:だい}1{台:だい}に{割:わ}り{振:ふ}られる48ビットの{識別番号:しきべつばんごう}です。{先頭:せんとう}の24ビットはOUIと{呼:よ}ばれるベンダ{固有:こゆう}のIDで、{後続:こうぞく}の24ビットは、ベンダが{割:わ}り{当:あ}てた{固有製造番号:こゆうせいぞうばんごう}です。

> Địa chỉ MAC là mã định danh 48 bit được gán cho từng thiết bị khi xuất xưởng. 24 bit đầu là mã riêng của nhà cung cấp, gọi là OUI. 24 bit sau là số sản xuất duy nhất do nhà cung cấp gán.

## ルータ — Bộ định tuyến

データの{宛先:あてさき}IPアドレス（「7-6 IPアドレス」{参照:さんしょう}）を{見:み}て、{異:こと}なるネットワークにデータを{中継:ちゅうけい}するネットワーク{機器:きき}です。{特:とく}に、{専用:せんよう}のハードウェアで{処理:しょり}するものはレイヤ3スイッチといい、ルータより{処理能力:しょりのうりょく}が{高:たか}いのが{特徴:とくちょう}です。OSI{基本参照:きほんさんしょう}モデル{第:だい}3{層:そう}であるネットワーク{層:そう}で{動作:どうさ}します。

> Bộ định tuyến là thiết bị mạng xem địa chỉ IP đích của dữ liệu (xem mục 7-6 về địa chỉ IP) để chuyển tiếp dữ liệu sang mạng khác. Thiết bị xử lý bằng phần cứng chuyên dụng gọi là bộ chuyển mạch tầng 3, có đặc điểm là năng lực xử lý cao hơn bộ định tuyến. Thiết bị hoạt động ở tầng 3, tầng mạng của mô hình tham chiếu OSI.

![ルータ — Bộ định tuyến chuyển tiếp theo địa chỉ IP đích](assets/tieng-nhat/7-3-3.png)

## ゲートウェイ — Cổng chuyển đổi

OSI{基本参照:きほんさんしょう}モデルの{第:だい}4{層:そう}から{第:だい}7{層:そう}のプロトコルが{異:こと}なるLAN{同士:どうし}を、{相互:そうご}に{通信:つうしん}できるように{変換:へんかん}するネットワーク{機器:きき}です。

> Cổng chuyển đổi là thiết bị mạng chuyển đổi giao thức để các LAN có giao thức khác nhau ở các tầng 4 đến 7 của mô hình tham chiếu OSI có thể liên lạc với nhau.

![ゲートウェイ — Cổng chuyển đổi giúp hai mạng dùng giao thức khác nhau liên lạc](assets/tieng-nhat/7-3-4.png)

### これも{知:し}っとこ：ARPとRARP — Cần biết thêm về ARP và RARP

{宛先:あてさき}までデータを{届:とど}けるためには、{相手:あいて}の{端末:たんまつ}のMACアドレスとIPアドレスの{両方:りょうほう}が{必要:ひつよう}です。そこで{片方:かたほう}のアドレスが{分:わ}かっている{場合:ばあい}に、もう{片方:かたほう}を{取得:しゅとく}するプロトコルが{用意:ようい}されています。IPアドレスからMACアドレスを{取得:しゅとく}するものをARP（Address Resolution Protocol）、MACアドレスからIPアドレスを{取得:しゅとく}するものをRARP（Reverse ARP）といいます。PCにはarpコマンドが{準備:じゅんび}されており、IPアドレスとMACアドレスの{対応表:たいおうひょう}を{参照:さんしょう}することができます。

> Để đưa dữ liệu đến đích, cần cả địa chỉ MAC và địa chỉ IP của thiết bị đầu cuối phía nhận. Khi đã biết một địa chỉ, có giao thức để lấy địa chỉ còn lại. ARP (Address Resolution Protocol) lấy địa chỉ MAC từ địa chỉ IP. RARP (Reverse ARP) lấy địa chỉ IP từ địa chỉ MAC. Trên PC có lệnh arp để xem bảng ánh xạ giữa địa chỉ IP và địa chỉ MAC.

### ココが{出:で}る！ {用語:ようご} — Thuật ngữ hay thi

- ［リピータ］：{信号:しんごう}を{増幅:ぞうふく}することによって{伝送距離:でんそうきょり}を{延長:えんちょう}する
- ［ブリッジ（レイヤ2スイッチ）］：{宛先:あてさき}MACアドレスを{基:もと}にして、データを{中継:ちゅうけい}
- ［MACアドレス］：ベンダIDと{固有製造番号:こゆうせいぞうばんごう}から{構成:こうせい}される48ビットの{物理:ぶつり}アドレス
- ［ルータ（レイヤ3スイッチ）］：{宛先:あてさき}IPアドレスを{基:もと}にして、データを{中継:ちゅうけい}
- ［ゲートウェイ］：{第:だい}4〜7{層:そう}のプロトコルが{異:こと}なるLAN{同士:どうし}を{接続:せつぞく}
- ［ARP］：IPアドレスからMACアドレスを{取得:しゅとく}
- ［RARP］：MACアドレスからIPアドレスを{取得:しゅとく}

> - Bộ lặp khuếch đại tín hiệu để tăng khoảng cách truyền.
> - Cầu nối (bộ chuyển mạch tầng 2) chuyển tiếp dữ liệu dựa trên địa chỉ MAC đích.
> - Địa chỉ MAC là địa chỉ vật lý 48 bit gồm mã nhà cung cấp và số sản xuất duy nhất.
> - Bộ định tuyến (bộ chuyển mạch tầng 3) chuyển tiếp dữ liệu dựa trên địa chỉ IP đích.
> - Cổng chuyển đổi kết nối các LAN có giao thức khác nhau ở các tầng 4 đến 7.
> - ARP lấy địa chỉ MAC từ IP.
> - RARP lấy địa chỉ IP từ MAC.

### ココが{出:で}る！ スキル — Kỹ năng hay thi

→{各:かく}LAN{間接続装置:かんせつぞくそうち}がOSI{基本参照:きほんさんしょう}モデルのどの{階層:かいそう}に{対応:たいおう}しているかを{覚:おぼ}えておこう。

> Hãy nhớ từng thiết bị kết nối LAN tương ứng với tầng nào của mô hình tham chiếu OSI.

## Tóm tắt cần nhớ

- リピータ khuếch đại tín hiệu ở tầng 1 {物理層:ぶつりそう}.
- ブリッジ và bộ chuyển mạch tầng 2 chuyển tiếp theo {宛先:あてさき}MACアドレス.
- MACアドレス dài 48 bit, gồm 24 bit OUI và 24 bit số sản xuất.
- ルータ và bộ chuyển mạch tầng 3 chuyển tiếp theo {宛先:あてさき}IPアドレス giữa các mạng.
- ゲートウェイ chuyển đổi giao thức ở các tầng 4 đến 7.
- ARP tìm MAC từ IP, RARP tìm IP từ MAC. Lệnh arp xem bảng {対応表:たいおうひょう}.
