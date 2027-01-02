# 7-4 インターネット — Internet

## TCP/IP — Bộ giao thức TCP/IP

OSI{基本参照:きほんさんしょう}モデルに{対応:たいおう}した{通信:つうしん}プロトコルのうち、インターネットで{使:つか}われているTCP/IPというプロトコル{群:ぐん}が、{世界中:せかいじゅう}の{多:おお}くのコンピュータやソフトウェアで、デファクトスタンダード（{事実上:じじつじょう}の{業界標準:ぎょうかいひょうじゅん}）として{使:つか}われています。

> Trong các giao thức truyền thông tương ứng với mô hình tham chiếu OSI, bộ giao thức TCP/IP dùng trên Internet được nhiều máy tính và phần mềm trên thế giới sử dụng như một chuẩn de facto, tức chuẩn thực tế của ngành.

TCP/IPは、{複数:ふくすう}のプロトコルの{集:あつ}まりです。{重要:じゅうよう}なプロトコルであるトランスポート{層:そう}のTCPとインターネット{層:そう}のIPを{中心:ちゅうしん}にして{構成:こうせい}されているので、TCP/IPと{呼:よ}ばれています。TCP/IPに{含:ふく}まれる{各:かく}プロトコルは、OSI{基本参照:きほんさんしょう}モデルに{以下:いか}のように{対応:たいおう}しています。

> TCP/IP là tập hợp nhiều giao thức. Tên TCP/IP bắt nguồn từ hai giao thức quan trọng làm nòng cốt cho bộ này là TCP ở tầng giao vận và IP ở tầng Internet. Các giao thức trong TCP/IP tương ứng với mô hình tham chiếu OSI như sau.

〈TCP/IPとOSI{基本参照:きほんさんしょう}モデルの{対応:たいおう}〉

> Đối chiếu TCP/IP với mô hình tham chiếu OSI

| {階層:かいそう} | OSI{基本参照:きほんさんしょう}モデルの{階層:かいそう} | TCP/IPの{階層:かいそう} | TCP/IPの{主:おも}なプロトコル |
| --- | --- | --- | --- |
| 7 ／ 6 ／ 5 | アプリケーション{層:そう} ／ プレゼンテーション{層:そう} ／ セション{層:そう} | アプリケーション{層:そう} | HTTP、FTP、TELNET、SMTP、POP3、NTP、SNMP |
| 4 | トランスポート{層:そう} | トランスポート{層:そう} | TCP、UDP |
| 3 | ネットワーク{層:そう} | インターネット{層:そう} | IP |
| 2 ／ 1 | データリンク{層:そう} ／ {物理層:ぶつりそう} | ネットワークインタフェース{層:そう} | PPP、イーサネット |

> | Tầng | Tầng trong mô hình OSI | Tầng TCP/IP | Giao thức TCP/IP chính |
> | --- | --- | --- | --- |
> | 7 ／ 6 ／ 5 | Ứng dụng ／ Trình diễn ／ Phiên | Ứng dụng | HTTP, FTP, TELNET, SMTP, POP3, NTP, SNMP |
> | 4 | Giao vận | Giao vận | TCP, UDP |
> | 3 | Mạng | Internet | IP |
> | 2 ／ 1 | Liên kết dữ liệu ／ Vật lý | Giao diện mạng | PPP, Ethernet |

## TCP/IPのプロトコル — Các giao thức trong TCP/IP

インターネットで{利用:りよう}できるサービスである{電子:でんし}メールやWebサイトなどは、TCP/IPのプロトコルによって{実現:じつげん}されています。それぞれのサービスを{支:ささ}えているプロトコルは{次:つぎ}のとおりです。

> Các dịch vụ trên Internet như thư điện tử và trang web hoạt động nhờ các giao thức TCP/IP. Sau đây là các giao thức hỗ trợ từng dịch vụ.

〈インターネットの{主:おも}なプロトコルとサービス〉

> Các giao thức và dịch vụ Internet chính

| プロトコル{名:めい} | サービスの{説明:せつめい} |
| --- | --- |
| HTTP（Hypertext Transfer Protocol） | Webページを{送受信:そうじゅしん}するプロトコル |
| FTP（File Transfer Protocol） | {各種:かくしゅ}ファイルの{転送:てんそう}を{行:おこな}うプロトコル。データ{転送用:てんそうよう}と{制御用:せいぎょよう}に{異:こと}なるポート{番号:ばんごう}を{使用:しよう} |
| TELNET | {離:はな}れたところにあるコンピュータにログインし、{遠隔操作:えんかくそうさ}をするプロトコル |
| SMTP（Simple Mail Transfer Protocol） | メールサーバ{間:かん}でメールの{転送:てんそう}を{行:おこな}うプロトコル |
| POP3（Post Office Protocol Version 3） | メールサーバ{上:じょう}のメールをメーラが{受信:じゅしん}するためのプロトコル |
| NTP（Network Time Protocol） | インターネット{上:じょう}で{複数:ふくすう}のコンピュータの{時刻:じこく}を{同期:どうき}させるプロトコル |
| SNMP（Simple Network Management Protocol） | ネットワークの{管理:かんり}を{行:おこな}うプロトコル |

> | Giao thức | Mô tả dịch vụ |
> | --- | --- |
> | HTTP (Hypertext Transfer Protocol) | Gửi và nhận trang web. |
> | FTP (File Transfer Protocol) | Truyền các loại tệp, dùng số cổng khác nhau cho truyền dữ liệu và điều khiển. |
> | TELNET | Đăng nhập vào máy tính ở xa và thao tác từ xa. |
> | SMTP (Simple Mail Transfer Protocol) | Chuyển thư giữa các máy chủ thư điện tử. |
> | POP3 (Post Office Protocol Version 3) | Cho phép ứng dụng thư nhận thư từ máy chủ. |
> | NTP (Network Time Protocol) | Đồng bộ thời gian giữa nhiều máy tính trên Internet. |
> | SNMP (Simple Network Management Protocol) | Quản lý mạng. |

### これも{知:し}っとこ：TCPとUDP — Cần biết thêm về TCP và UDP

{通信:つうしん}の{信頼性:しんらいせい}を{確保:かくほ}するトランスポート{層:そう}にはTCPとUDPの2{種類:しゅるい}のプロトコルがあります。{確実:かくじつ}に{届:とど}けるための{厳密:げんみつ}な{仕組:しく}みを{定:さだ}めたTCPに{対:たい}して、チェックを{省:はぶ}き{素早:すばや}く{届:とど}けるための{仕組:しく}みを{定:さだ}めたものがUDPです。アプリケーション{層:そう}のHTTPやFTPといった{多:おお}くのプロトコルがTCP{対応:たいおう}ですが、{時刻:じこく}を{同期:どうき}させるNTPでは、UDPを{使用:しよう}しています。

> Tầng giao vận phụ trách độ tin cậy của truyền thông và có hai giao thức TCP và UDP. TCP quy định cơ chế chặt chẽ để bảo đảm dữ liệu đến nơi. UDP lược bớt khâu kiểm tra để gửi nhanh. Nhiều giao thức tầng ứng dụng như HTTP và FTP hỗ trợ TCP, còn NTP dùng UDP để đồng bộ thời gian.

## {電子:でんし}メールの{仕組:しく}み — Cơ chế hoạt động của thư điện tử

{電子:でんし}メールの{送信:そうしん}と{受信:じゅしん}では、それぞれ{別:べつ}のプロトコルが{使:つか}われています。

> Gửi và nhận thư điện tử sử dụng các giao thức khác nhau.

{電子:でんし}メールの{送信:そうしん}には、SMTPが{使:つか}われています。SMTPによって、{宛先:あてさき}のメールサーバまで{電子:でんし}メールが{送:おく}り{届:とど}けられます。

> SMTP được dùng để gửi thư điện tử. Thư được chuyển đến máy chủ thư của bên nhận bằng SMTP.

{一方:いっぽう}、{届:とど}いた{電子:でんし}メールをメールサーバから{取:と}り{出:だ}すときに{使:つか}うのは、POP3というプロトコルです。{配信:はいしん}された{電子:でんし}メールに{対:たい}し、{全部:ぜんぶ}{取:と}り{出:だ}す、{未読:みどく}のものだけ{取:と}り{出:だ}す、サーバに{残:のこ}す、{削除:さくじょ}するといった{操作:そうさ}が{可能:かのう}です。

> Khi lấy thư đã đến từ máy chủ, ứng dụng thư dùng giao thức POP3. Có thể lấy toàn bộ thư đã chuyển đến, chỉ lấy thư chưa đọc, giữ thư trên máy chủ hoặc xóa thư.

![{電子:でんし}メールのプロトコル — SMTP gửi và chuyển thư, POP3 lấy thư, MIME hỗ trợ nội dung đa phương tiện](assets/tieng-nhat/7-4-1.png)

### これも{知:し}っとこ：SMTP-AUTH — Cần biết thêm về SMTP-AUTH

{迷惑:めいわく}メールの{送信:そうしん}などを{防止:ぼうし}するために、{電子:でんし}メール{送信時:そうしんじ}に、{送信者:そうしんしゃ}を{送信側:そうしんがわ}のメールサーバで{認証:にんしょう}するSMTP-AUTHという{仕組:しく}みがあります。

> Để ngăn các hành vi như gửi thư rác, SMTP-AUTH cho phép máy chủ thư phía gửi xác thực người gửi khi họ gửi thư.

### これも{知:し}っとこ：MIME — Cần biết thêm về MIME

{電子:でんし}メールには、{本文以外:ほんぶんいがい}に{宛先情報:あてさきじょうほう}などが{書:か}かれたヘッダと{呼:よ}ばれる{制御用:せいぎょよう}のデータが{付:つ}いています。このヘッダ{部分:ぶぶん}の{拡張:かくちょう}を{行:おこな}い、テキストだけでなく、{音声:おんせい}や{画像:がぞう}なども{扱:あつか}えるようにした{規格:きかく}をMIMEといいます。さらにセキュリティ{機能:きのう}を{強化:きょうか}し、{電子:でんし}メールの{暗号化:あんごうか}とディジタル{署名:しょめい}（「9-3 {暗号化:あんごうか}と{認証:にんしょう}」{参照:さんしょう}）を{行:おこな}えるようにしたS/MIMEという{規格:きかく}もあります。

> Ngoài phần nội dung, thư điện tử còn có dữ liệu điều khiển gọi là phần đầu thư, chứa thông tin như địa chỉ đích. MIME là chuẩn mở rộng phần đầu thư để xử lý được cả văn bản, âm thanh và hình ảnh. Chuẩn S/MIME tăng cường bảo mật bằng cách hỗ trợ mã hóa thư và chữ ký số (xem mục 9-3 về mã hóa và xác thực).

### ココが{出:で}る！ {用語:ようご} — Thuật ngữ hay thi

- ［TELNET］：リモートログインし、{遠隔操作:えんかくそうさ}を{行:おこな}うプロトコル
- ［SMTP］：メールサーバ{間:かん}で{電子:でんし}メールの{送信:そうしん}・{転送:てんそう}を{行:おこな}うプロトコル
- ［POP3］：メールサーバ{上:じょう}の{電子:でんし}メールをメーラが{受信:じゅしん}するためのプロトコル

> - TELNET dùng để đăng nhập và thao tác từ xa.
> - SMTP dùng để gửi và chuyển thư điện tử giữa các máy chủ thư.
> - POP3 cho phép ứng dụng thư nhận thư điện tử từ máy chủ.

### ココが{出:で}る！ {用語:ようご} — Thuật ngữ hay thi

- ［NTP］：ネットワーク{上:じょう}の{各:かく}コンピュータの{時刻:じこく}を{同期:どうき}するプロトコル
- ［UDP］：トランスポート{層:そう}のプロトコルで、{即時性:そくじせい}を{重視:じゅうし}
- ［SMTP-AUTH］：メール{送信時:そうしんじ}、{送信者:そうしんしゃ}をメールサーバで{認証:にんしょう}
- ［MIME］：{電子:でんし}メールで、テキストだけでなく{音声:おんせい}や{画像:がぞう}も{送:おく}れる{規格:きかく}
- ［S/MIME］：{電子:でんし}メールの{暗号化:あんごうか}と{署名:しょめい}が{行:おこな}える{規格:きかく}

> - NTP đồng bộ thời gian giữa các máy tính trên mạng.
> - UDP là giao thức tầng giao vận ưu tiên truyền nhanh.
> - Với SMTP-AUTH, máy chủ thư xác thực người gửi khi gửi thư.
> - MIME cho phép gửi cả văn bản, âm thanh và hình ảnh qua thư điện tử.
> - S/MIME hỗ trợ mã hóa và ký thư điện tử.

### ココが{出:で}る！ スキル — Kỹ năng hay thi

→TCP/IP{階層:かいそう}モデルの{各層:かくそう}の{名前:なまえ}と{対応:たいおう}するプロトコルを{覚:おぼ}えておこう。

> Hãy nhớ tên từng tầng của mô hình TCP/IP và các giao thức tương ứng.

## Tóm tắt cần nhớ

- TCP/IP có bốn tầng: アプリケーション{層:そう} (ứng dụng), トランスポート{層:そう} (giao vận), インターネット{層:そう} (Internet) và ネットワークインタフェース{層:そう} (giao diện mạng).
- TCP chú trọng {信頼性:しんらいせい}, UDP chú trọng {即時性:そくじせい}. Cả hai thuộc tầng giao vận.
- HTTP truyền trang web. FTP {転送:てんそう} tệp qua cổng dữ liệu và cổng điều khiển riêng. TELNET dùng để {遠隔操作:えんかくそうさ}.
- NTP đồng bộ {時刻:じこく} qua UDP. SNMP phục vụ {管理:かんり} mạng.
- SMTP dùng để {送信:そうしん} thư, POP3 dùng để {受信:じゅしん} thư, SMTP-AUTH xác thực người gửi.
- MIME hỗ trợ âm thanh và hình ảnh trong thư. S/MIME bổ sung {暗号化:あんごうか} và chữ ký số.
