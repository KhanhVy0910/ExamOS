# 7-2 通信プロトコル — Giao thức truyền thông

## {通信:つうしん}プロトコルとは — Giao thức truyền thông là gì?

{離:はな}れた{場所:ばしょ}にあるコンピュータ{同士:どうし}が、ネットワークを{使:つか}って{通信:つうしん}をするには、あらかじめ、どのような{経路:けいろ}や{信号:しんごう}を{使:つか}うか、どのように{通信相手:つうしんあいて}を{見:み}つけ、どのような{手順:てじゅん}で{通信:つうしん}するかといった、{約束事:やくそくごと}が{必要:ひつよう}です。この{約束事:やくそくごと}を{通信:つうしん}プロトコル、または{単:たん}にプロトコルといいます。

> Để các máy tính ở xa nhau liên lạc qua mạng, cần thống nhất trước các quy tắc như dùng đường đi và tín hiệu nào, tìm bên liên lạc bằng cách nào và truyền thông theo trình tự nào. Các quy tắc này được gọi là giao thức truyền thông, hay gọi tắt là giao thức.

インターネットが{普及:ふきゅう}する{以前:いぜん}のコンピュータは、メーカごと、{機種:きしゅ}ごとにネットワーク{通信機能:つうしんきのう}の{仕組:しく}みが{異:こと}なっていました。そのため、コンピュータごとに{使:つか}えるプロトコルが{異:こと}なり、コンピュータ{同士:どうし}がネットワークを{使:つか}って{通信:つうしん}するには{多大:ただい}な{労力:ろうりょく}が{掛:か}かりました。

> Trước khi Internet phổ biến, cơ chế truyền thông mạng của máy tính khác nhau theo nhà sản xuất và kiểu máy. Vì vậy, giao thức sử dụng được cũng khác nhau tùy máy, khiến việc kết nối các máy tính để liên lạc qua mạng tốn nhiều công sức.

![{通信:つうしん}プロトコル — Hai máy dùng cùng giao thức thì liên lạc được](assets/tieng-nhat/7-2-1.png)

## OSI{基本参照:きほんさんしょう}モデル — Mô hình tham chiếu OSI

そこで、もっと{簡単:かんたん}に{通信:つうしん}が{行:おこな}えるようにコンピュータや{通信機器:つうしんきき}が{共通:きょうつう}して{備:そな}えるべき{通信機能:つうしんきのう}の{仕組:しく}みを{示:しめ}したモデルが、ISO（International Organization for Standardization：{国際標準化機構:こくさいひょうじゅんかきこう}）によって{定:さだ}められました。それがOSI{基本参照:きほんさんしょう}モデルです。

> Để việc liên lạc dễ dàng hơn, ISO (International Organization for Standardization, Tổ chức Tiêu chuẩn hóa Quốc tế) đã xây dựng một mô hình mô tả cách tổ chức các chức năng truyền thông chung mà máy tính và thiết bị truyền thông cần có. Đó là mô hình tham chiếu OSI.

このモデルに{従:したが}って、コンピュータや{通信機器:つうしんきき}、ソフトウェアを{開発:かいはつ}すれば、メーカや{機種:きしゅ}が{異:こと}なっても、スムーズに{通信:つうしん}ができます。

> Nếu máy tính, thiết bị truyền thông và phần mềm được phát triển theo mô hình này thì có thể liên lạc thông suốt ngay cả khi khác nhà sản xuất hoặc kiểu máy.

## {各層:かくそう}の{役割:やくわり} — Vai trò từng tầng

OSI{基本参照:きほんさんしょう}モデルでは、{通信機能:つうしんきのう}のプロトコルを7つの{階層:かいそう}に{分:わ}けて{定:さだ}めています。データ{通信:つうしん}を{行:おこな}う{際:さい}の{各層:かくそう}の{役割:やくわり}は{次:つぎ}のとおりです。

> Mô hình tham chiếu OSI quy định các giao thức truyền thông theo bảy tầng. Vai trò của từng tầng khi truyền dữ liệu như sau.

〈OSI{基本参照:きほんさんしょう}モデル〉

> Mô hình tham chiếu OSI

| {階層:かいそう} | {名称:めいしょう} | {役割:やくわり} |
| --- | --- | --- |
| 7 | アプリケーション{層:そう} | メールやファイル{転送:てんそう}、Webの{閲覧:えつらん}など、{具体的:ぐたいてき}な{通信:つうしん}サービスに{対応:たいおう}するプロトコルを{規定:きてい} |
| 6 | プレゼンテーション{層:そう} | {文字:もじ}コードや{暗号:あんごう}などデータの{表現形式:ひょうげんけいしき}に{関:かん}するプロトコルを{規定:きてい} |
| 5 | セション{層:そう} | {通信:つうしん}の{開始:かいし}・{終了:しゅうりょう}などの{手順:てじゅん}に{関:かん}するプロトコルを{規定:きてい} |
| 4 | トランスポート{層:そう} | {壊:こわ}れることなくすべてのデータが{相手:あいて}に{届:とど}いたかといった、{通信:つうしん}の{信頼性:しんらいせい}を{確保:かくほ}するためのプロトコルを{規定:きてい} |
| 3 | ネットワーク{層:そう} | {通信経路:つうしんけいろ}の{選択:せんたく}（ルーティング）や{中継:ちゅうけい}を{行:おこな}うプロトコルを{規定:きてい} |
| 2 | データリンク{層:そう} | {誤:あやま}り{制御:せいぎょ}（「7-9 {誤:あやま}り{制御:せいぎょ}」{参照:さんしょう}）や{再送要求:さいそうようきゅう}など、{伝送制御手順:でんそうせいぎょてじゅん}に{関:かん}するプロトコルを{規定:きてい}。{隣接機器間:りんせつききかん}で{誤:あやま}りのないデータ{通信:つうしん}を{行:おこな}う |
| 1 | {物理層:ぶつりそう} | コネクタやケーブル、{電気信号:でんきしんごう}など、{電気:でんき}・{物理的:ぶつりてき}なレベルのプロトコルを{規定:きてい} |

> | Tầng | Tên | Vai trò |
> | --- | --- | --- |
> | 7 | Ứng dụng | Quy định giao thức cho các dịch vụ cụ thể như thư điện tử, truyền tệp và duyệt web. |
> | 6 | Trình diễn | Quy định giao thức về cách biểu diễn dữ liệu, chẳng hạn mã ký tự và mã hóa. |
> | 5 | Phiên | Quy định giao thức về các thủ tục như bắt đầu và kết thúc liên lạc. |
> | 4 | Giao vận | Quy định giao thức bảo đảm độ tin cậy, chẳng hạn xác định toàn bộ dữ liệu đã đến bên nhận nguyên vẹn hay chưa. |
> | 3 | Mạng | Quy định giao thức chọn đường truyền (định tuyến) và chuyển tiếp. |
> | 2 | Liên kết dữ liệu | Quy định giao thức điều khiển truyền dẫn như kiểm soát lỗi (xem mục 7-9) và yêu cầu gửi lại. Truyền dữ liệu không lỗi giữa các thiết bị liền kề. |
> | 1 | Vật lý | Quy định giao thức ở mức điện và vật lý, như đầu nối, cáp và tín hiệu điện. |

### ココが{出:で}る！ スキル — Kỹ năng hay thi

→OSI{基本参照:きほんさんしょう}モデルの{各層:かくそう}の{名前:なまえ}と{順番:じゅんばん}、{役割:やくわり}を{覚:おぼ}えておこう。

> Hãy nhớ tên, thứ tự và vai trò của từng tầng trong mô hình tham chiếu OSI.

## Tóm tắt cần nhớ

- {通信:つうしん}プロトコル quy định đường đi, tín hiệu, cách tìm bên liên lạc và trình tự truyền thông.
- ISO ban hành OSI{基本参照:きほんさんしょう}モデル gồm 7 tầng để các hệ thống khác nhau có thể liên lạc.
- Tầng 7 アプリケーション{層:そう} phục vụ ứng dụng. Tầng 6 プレゼンテーション{層:そう} quy định biểu diễn dữ liệu.
- Tầng 5 セション{層:そう} quy định thủ tục mở và đóng phiên. Tầng 4 トランスポート{層:そう} đảm bảo độ tin cậy.
- Tầng 3 ネットワーク{層:そう} định tuyến và chuyển tiếp.
- Tầng 2 データリンク{層:そう} kiểm soát lỗi giữa thiết bị liền kề. Tầng 1 {物理層:ぶつりそう} quy định cáp, đầu nối và tín hiệu.
