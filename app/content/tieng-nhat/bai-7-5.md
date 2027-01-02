# 7-5 Web — Web

## HTML — HTML

WebとはWorld Wide Webの{略称:りゃくしょう}で、リンクをクリックすることで{別:べつ}のページを{表示:ひょうじ}できるといった、インターネット{上:じょう}に{散:ち}らばっているドキュメント{同士:どうし}を{相互:そうご}に{参照:さんしょう}する{仕組:しく}みです。インターネットにつながっているコンピュータがあれば、{世界中:せかいじゅう}どこからでも{閲覧:えつらん}できるWebページは、HTML（Hypertext Markup Language）というマークアップ{言語:げんご}で{書:か}かれたテキストファイルです。マークアップ{言語:げんご}とは、テキストの{中:なか}にタグと{呼:よ}ばれるマークを{記入:きにゅう}して、テキストの{見:み}た{目:め}や{論理構造:ろんりこうぞう}を{定義:ていぎ}する{言語:げんご}です。{特:とく}に、{文字:もじ}の{大:おお}きさや{文字:もじ}の{色:いろ}、{行間:ぎょうかん}などの{表現:ひょうげん}を{指定:してい}する{場合:ばあい}には、CSSという{言語:げんご}を{使:つか}って、Webページのデザインやレイアウトを{定義:ていぎ}します。

> Web là tên viết tắt của World Wide Web, một hệ thống cho phép các tài liệu nằm rải rác trên Internet tham chiếu lẫn nhau, chẳng hạn bạn có thể nhấp vào liên kết để hiển thị trang khác. Trang Web có thể xem ở bất cứ đâu trên thế giới bằng máy tính có kết nối Internet và là một tệp văn bản viết bằng ngôn ngữ đánh dấu HTML (Hypertext Markup Language). Ngôn ngữ đánh dấu chèn các dấu gọi là thẻ vào văn bản để xác định hình thức trình bày và cấu trúc logic của văn bản. Để quy định các đặc điểm trình bày như cỡ chữ, màu chữ và khoảng cách giữa các dòng, người ta dùng CSS để định nghĩa thiết kế và bố cục của trang Web.

HTMLのタグには{用途:ようと}によってさまざまな{種類:しゅるい}があり、{画像:がぞう}を{表示:ひょうじ}させるタグや、{他:ほか}のHTML{文書:ぶんしょ}へのリンクを{張:は}るタグなどがあります。

> HTML có nhiều loại thẻ tùy theo mục đích sử dụng, như thẻ hiển thị hình ảnh và thẻ tạo liên kết đến tài liệu HTML khác.

HTMLで{書:か}かれたWebページは、ブラウザと{呼:よ}ばれる{専用:せんよう}のソフトで{閲覧:えつらん}します。Webページの{送受信:そうじゅしん}には、「7-4 インターネット」で{説明:せつめい}したHTTPというプロトコルが{使:つか}われています。Webサーバとブラウザの{間:あいだ}の{通信:つうしん}を{暗号化:あんごうか}するには、HTTPSというプロトコルが{使:つか}われます。

> Trang Web viết bằng HTML được xem bằng phần mềm chuyên dụng gọi là trình duyệt. Việc gửi và nhận trang Web sử dụng giao thức HTTP đã trình bày ở mục 7-4 Internet. Giao thức HTTPS được dùng để mã hóa liên lạc giữa máy chủ Web và trình duyệt.

### これも{知:し}っとこ：XML — Tìm hiểu thêm về XML

HTML{以外:いがい}のマークアップ{言語:げんご}としてXML（eXtensible Markup Language）があります。HTMLとは{異:こと}なり、{利用者:りようしゃ}が{独自:どくじ}にタグを{作:つく}って、{文書:ぶんしょ}の{属性情報:ぞくせいじょうほう}や{論理構造:ろんりこうぞう}を{定義:ていぎ}できるため、{異:こと}なるシステム{同士:どうし}でのデータ{交換:こうかん}などに{使:つか}われます。

> XML (eXtensible Markup Language) là một ngôn ngữ đánh dấu khác ngoài HTML. Khác với HTML, XML cho phép người dùng tự tạo thẻ để định nghĩa thông tin thuộc tính và cấu trúc logic của tài liệu, nên được dùng cho các mục đích như trao đổi dữ liệu giữa các hệ thống khác nhau.

### これも{知:し}っとこ：パンくずリスト — Tìm hiểu thêm về đường dẫn điều hướng

{利用者:りようしゃ}が{現在:げんざい}{見:み}ているWebページに{表示:ひょうじ}する、Webサイトのトップページからそのページまでの{階層情報:かいそうじょうほう}をパンくずリストと{呼:よ}びます。この{名前:なまえ}はグリム{童話:どうわ}のヘンゼルとグレーテルに{由来:ゆらい}しています。Webサイトのどの{階層:かいそう}にいるのかが{分:わ}かるようにするためのものです。

> Đường dẫn điều hướng (breadcrumb) là thông tin phân cấp hiển thị trên trang người dùng đang xem, cho biết đường đi từ trang chủ của website đến trang đó. Tên gọi bắt nguồn từ truyện cổ Grimm Hansel và Gretel. Đường dẫn này giúp người dùng biết mình đang ở cấp nào trong website.

### ココが{出:で}る！ {用語:ようご} — Thuật ngữ hay thi

- ［HTML］：Webページを{記述:きじゅつ}するための{言語:げんご}
- ［CSS］：Webページのデザインやレイアウトを{定義:ていぎ}する{言語:げんご}
- ［HTTPS］：Webサーバとブラウザ{間:かん}の{通信:つうしん}を{暗号化:あんごうか}するプロトコル
- ［XML］：{独自:どくじ}にタグを{定義:ていぎ}できる{言語:げんご}。データ{交換:こうかん}などに{用:もち}いられる
- ［パンくずリスト］：Webページに{表示:ひょうじ}する、トップページから{現在:げんざい}{見:み}ているページまでの{階層情報:かいそうじょうほう}

> - HTML là ngôn ngữ mô tả trang Web.
> - CSS là ngôn ngữ định nghĩa thiết kế và bố cục của trang Web.
> - HTTPS là giao thức mã hóa liên lạc giữa máy chủ Web và trình duyệt.
> - XML cho phép tự định nghĩa thẻ và được dùng, chẳng hạn, để trao đổi dữ liệu.
> - Breadcrumb hiển thị đường dẫn phân cấp từ trang chủ đến trang đang xem.

## Web{上:じょう}で{利用:りよう}されている{技術:ぎじゅつ} — Các công nghệ dùng trên Web

もともとのWebの{仕組:しく}みは、テキストや{画像:がぞう}のみを{表示:ひょうじ}するシンプルなものでしたが、{近年:きんねん}ではさまざまな{技術:ぎじゅつ}が{応用:おうよう}されて、Web{上:じょう}でも{動画:どうが}や{音声:おんせい}やソフトウェアが{使:つか}えるようになりました。Webを{便利:べんり}に{使:つか}えるようにしている{仕組:しく}みを{見:み}ていきましょう。

> Ban đầu Web có cơ chế đơn giản, chỉ hiển thị văn bản và hình ảnh. Những năm gần đây, việc áp dụng nhiều công nghệ đã cho phép sử dụng video, âm thanh và phần mềm ngay trên Web. Hãy cùng xem các cơ chế giúp Web thuận tiện hơn.

### Webアプリケーション — Ứng dụng Web

Webページは、あらかじめ1ページ1ページ{作:つく}っておき、それらをWebサーバ{上:じょう}に{置:お}いておく{必要:ひつよう}があります。{閲覧:えつらん}したいユーザはWebサーバにアクセスし、{目的:もくてき}のWebページをHTTPを{使:つか}ってダウンロードします。

> Các trang Web được tạo sẵn từng trang và đặt trên máy chủ Web. Người dùng muốn xem trang sẽ truy cập máy chủ Web và tải trang cần xem bằng HTTP.

それに{対:たい}して、あらかじめWebページを{作:つく}り{置:お}きせず、ユーザから{要求:ようきゅう}があるたびに、プログラムを{使:つか}って{自動:じどう}でWebページを{作成:さくせい}する{仕組:しく}みを、Webアプリケーションといいます。

> Ứng dụng Web là cơ chế dùng chương trình để tự động tạo trang Web mỗi khi có yêu cầu từ người dùng, thay vì tạo sẵn các trang.

### CGI — Giao diện CGI

Webアプリケーションを{作:つく}るのに{使:つか}われる{仕組:しく}みの1つがCGI（Common Gateway Interface）です。ユーザから{要求:ようきゅう}があると、Webサーバで{外部:がいぶ}プログラムを{実行:じっこう}してWebページを{作成:さくせい}し、ユーザに{送信:そうしん}します。

> CGI (Common Gateway Interface) là một trong các cơ chế dùng để xây dựng ứng dụng Web. Khi có yêu cầu từ người dùng, máy chủ Web chạy chương trình bên ngoài để tạo trang Web rồi gửi trang cho người dùng.

![CGIの{仕組:しく}み — Cơ chế CGI: máy khách gửi yêu cầu, máy chủ gọi chương trình ngoài và trả kết quả cho trình duyệt](assets/tieng-nhat/7-5-1.png)

### Javaサーブレット — Java Servlet

Javaというプログラム{言語:げんご}で{書:か}かれたプログラムを{使:つか}うWebアプリケーションを、Javaサーブレットといいます。CGI{同様:どうよう}、Webサーバ{側:がわ}で{動作:どうさ}し、{動的:どうてき}な{処理:しょり}を{実現:じつげん}します。CGIよりも{効率:こうりつ}よく{動:うご}くので、Webサーバに{負担:ふたん}を{掛:か}けずに{済:す}みます。

> Java Servlet là ứng dụng Web dùng chương trình viết bằng ngôn ngữ Java. Tương tự CGI, servlet chạy ở phía máy chủ Web để thực hiện xử lý động. Do hoạt động hiệu quả hơn CGI, servlet giảm tải cho máy chủ Web.

### Javaアプレット — Java Applet

Javaアプレットは、Javaサーブレットと{同:おな}じくJavaで{書:か}かれたプログラムですが、Webサーバ{上:じょう}ではなく、HTMLファイルと{一緒:いっしょ}にダウンロードされて、ユーザのブラウザ{上:じょう}で{動作:どうさ}するのが{特徴:とくちょう}です。

> Java Applet cũng được viết bằng Java như Java Servlet. Điểm đặc trưng của applet là được tải xuống cùng tệp HTML và chạy trong trình duyệt của người dùng thay vì trên máy chủ Web.

### これも{知:し}っとこ：アプレット — Tìm hiểu thêm về applet

コンパイル{済:ず}みの、コンピュータが{実行:じっこう}するのに{適:てき}した{形式:けいしき}に{変換:へんかん}された{目的:もくてき}プログラムの{状態:じょうたい}でサーバに{格納:かくのう}されていて、クライアントからの{要求:ようきゅう}によってクライアントへ{転送:てんそう}されて{実行:じっこう}されるプログラムをアプレットといいます。Javaアプレットは、Javaで{書:か}かれたアプレットです。

> Applet là chương trình đã được biên dịch sang dạng mã đích phù hợp để máy tính thực thi và được lưu trên máy chủ. Khi máy khách gửi yêu cầu, chương trình được chuyển đến máy khách và thực thi tại đó. Java Applet là applet viết bằng Java.

### JavaScript — JavaScript

JavaScriptは、ブラウザ{上:じょう}で{実行:じっこう}するプログラムを{記述:きじゅつ}する{言語:げんご}です。HTMLファイルに{書:か}き{込:こ}まれたプログラムは、ブラウザ{上:じょう}で{動作:どうさ}します。Webページにさまざまな{動:うご}きを{付:つ}けることが{可能:かのう}です。

> JavaScript là ngôn ngữ dùng để viết các chương trình chạy trong trình duyệt. Chương trình được ghi trong tệp HTML sẽ chạy trong trình duyệt, nhờ đó có thể thêm nhiều hành vi động cho trang Web.

### Ajax — Ajax

Ajaxは、ブラウザとWebサーバが{非同期:ひどうき}の{通信:つうしん}を{行:おこな}い、ブラウザがWebサーバからページを{読:よ}み{込:こ}み{直:なお}すことなく{画面:がめん}を{更新:こうしん}していく{技術:ぎじゅつ}です。Googleマップなどで{使:つか}われています。これまでは、サーバからの{結果:けっか}を{表示:ひょうじ}するには、ページ{全体:ぜんたい}を{読:よ}み{込:こ}み{直:なお}す{必要:ひつよう}がありました。Ajaxでは、JavaScriptのHTTP{通信機能:つうしんきのう}を{使:つか}ってブラウザとWebサーバが{非同期:ひどうき}に{通信:つうしん}し、{動的:どうてき}に{画面:がめん}を{更新:こうしん}します。

> Ajax là kỹ thuật cho phép trình duyệt giao tiếp bất đồng bộ với máy chủ Web và cập nhật giao diện mà không phải tải lại trang từ máy chủ. Google Maps là một ví dụ sử dụng Ajax. Trước đây, muốn hiển thị kết quả từ máy chủ, trình duyệt phải tải lại toàn bộ trang. Với Ajax, trình duyệt dùng chức năng giao tiếp HTTP của JavaScript để trao đổi bất đồng bộ với máy chủ Web và cập nhật giao diện một cách linh hoạt.

### ココが{出:で}る！ {用語:ようご} — Thuật ngữ hay thi

- ［CGI］：Webサーバと{外部:がいぶ}プログラムを{連携:れんけい}させる{仕組:しく}み
- ［Javaサーブレット］：Javaで{書:か}かれた、サーバ{上:じょう}で{動:うご}くWebアプリケーション
- ［Javaアプレット］：Javaで{書:か}かれた、ブラウザ{上:じょう}で{動:うご}くプログラム
- ［JavaScript］：ブラウザ{上:じょう}で{動:うご}くプログラムを{記述:きじゅつ}するスクリプト{言語:げんご}
- ［Ajax］：ブラウザとWebサーバが{非同期通信:ひどうきつうしん}を{行:おこな}い、{動的:どうてき}に{画面:がめん}を{更新:こうしん}する{仕組:しく}み

> - CGI kết nối máy chủ Web với chương trình bên ngoài.
> - Java Servlet là ứng dụng Web viết bằng Java và chạy trên máy chủ.
> - Java Applet là chương trình viết bằng Java và chạy trong trình duyệt.
> - JavaScript là ngôn ngữ kịch bản dùng để viết chương trình chạy trong trình duyệt.
> - Ajax cho phép trình duyệt và máy chủ Web giao tiếp bất đồng bộ để cập nhật giao diện một cách linh hoạt.

## Tóm tắt cần nhớ

- HTML mô tả nội dung và cấu trúc logic ({論理構造:ろんりこうぞう}), còn CSS quy định cách trình bày.
- HTTP gửi và nhận trang Web. HTTPS mã hóa liên lạc ({通信:つうしん}の{暗号化:あんごうか}) giữa trình duyệt và máy chủ Web.
- XML cho phép tự định nghĩa thẻ để trao đổi dữ liệu ({交換:こうかん}). Breadcrumb (パンくずリスト) cho biết đường dẫn phân cấp từ trang chủ.
- CGI kết nối máy chủ Web với chương trình bên ngoài ({外部:がいぶ}プログラム).
- Java Servlet chạy phía máy chủ (サーバ{側:がわ}). Java Applet tải cùng HTML và chạy trong trình duyệt (ブラウザ{上:じょう}).
- Ajax dùng JavaScript để giao tiếp bất đồng bộ ({非同期通信:ひどうきつうしん}) và cập nhật giao diện mà không tải lại cả trang.
