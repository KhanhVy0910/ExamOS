"""Hiệu đính câu hỏi KTPM của Antigravity khi hợp nhất (không sửa antigravity-knowledge/). Mỗi sửa đổi đã đối chiếu PDF gốc."""
import re,unicodedata
SRC100='input-materials/ky-thuat-phan-mem/past-exam/Công-nghệ-phần-mềm-quiz-100-câu.pdf'
# phương án bị ngắt dòng thành nhiều phương án: chữ cái gộp vào phương án đứng trước
JOIN={'q100-p1-002':'CEG','q100-p1-007':'BDFH','q100-p1-008':'E','q100-p1-020':'D','q100-p1-039':'C','q100-p1-046':'B','q100-p1-055':'CE','q100-p1-060':'D','q100-p1-069':'C','q100-p1-070':'B','q100-p1-072':'BD','q100-p1-073':'BF','q100-p1-076':'BEG','q100-p1-083':'BE','q100-p1-097':'D',
'maianh-p1-001':'C','maianh-p1-002':'CF','maianh-p1-004':'E','maianh-p1-005':'B','maianh-p1-006':'C','maianh-p1-017':'CF','maianh-p1-024':'C','maianh-p1-027':'C'}
# LMS: đáp án theo dòng "The correct answer(s)" trong PDF
KEY={'lms-ch06-end-015':'D','q100-p1-100':'A','lms-0603-004':'ACD','lms-0606-003':'AB','lms-0608-005':'AD','lms-0609-003':'AC','lms-0801-005':'A','lms-0906-004':'ACD','lms-pr06-003':'ABD','lms-0907-001':'ACD','lms-ch09-end-003':'ABD','lms-ch09-end-005':'ABCD','lms-ch09-end-007':'ABCD','lms-ch09-end-015':'ABD','lms-0605-005':'C','lms-ch06-end-016':'C','lms-ch03-end-011':'A'}
TF=dict(zip('lms-ch03-end-020 lms-0606-005 lms-0607-003 lms-0607-004 lms-0607-005 lms-0609-005 lms-pr03-001 lms-pr03-002 lms-pr03-003 lms-pr06-005 lms-pr08-001 lms-pr08-002 lms-pr08-003 lms-pr08-004 lms-pr08-005'.split(),'SSSDSSSDDSDDSDD'))
_ck={'both2':'Tác nhân {abstract} both (bội số 2) liên kết với cook dinner; mother, daughter kế thừa both; cook dinner «include» mix cocktails',
'dir':'daughter và mother cùng liên kết với cook dinner, mother liên kết thêm với mix cocktails; cook dinner «include» mix cocktails',
'nom':'daughter và mother cùng liên kết với cook dinner, không ai liên kết với mix cocktails; cook dinner «include» mix cocktails',
'bothmix':'mother, daughter liên kết với cook dinner và kế thừa {abstract} both, both liên kết với mix cocktails; cook dinner «include» mix cocktails'}
_gr={'ext':'conduct interview có mũi tên nét đứt «extend» tới grade','arr':'conduct interview có mũi tên nét liền, không nhãn tới grade','inc':'conduct interview có mũi tên nét đứt «include» tới grade','gen':'grade kế thừa (tam giác rỗng) conduct interview'}
_ap={'sec':'director kế thừa secretary, cả hai liên kết với make appointment','staff':'secretary và director kế thừa staff (không trừu tượng); staff liên kết với make appointment','abs':'secretary và director kế thừa {abstract} staff; staff liên kết với make appointment','two':'secretary và director cùng liên kết trực tiếp với make appointment'}
IMGOPT={'lms-0608-003':([_ck[x] for x in('bothmix','dir','nom','both2')],'D'),'lms-ch06-end-010':([_ck[x] for x in('both2','nom','dir','bothmix')],'A'),
 'lms-0608-004':([_gr['gen'],_gr['ext'],_gr['arr'],_gr['arr']+' (nguồn in trùng với phương án trước)'],'C'),'lms-ch06-end-011':([_gr[x] for x in('ext','arr','inc','gen')],'C'),
 'lms-0605-004':([_ap[x] for x in('sec','staff','abs','two')],'C'),'lms-ch06-end-014':([_ap[x] for x in('abs','staff','two','sec')],'A'),
 'lms-ch07-end-007':(['Node trừu tượng; chỉ File kế thừa Node; Directory (0..1) kết tập nhiều File; Directory không kế thừa Node','Node trừu tượng; Directory và File cùng kế thừa Node; Directory (0..1) hợp thành từ nhiều Node','Không có Node; Directory (0..1) kết tập nhiều File','Node trừu tượng; Directory kế thừa Node; File kế thừa Directory'],'B')}
OPT={'q100-p1-100':['Package Diagram','Use-Case Diagram','Deployment Diagram','Object Diagram'],'exam20191-mcq-006':['Các đối tượng liên lạc với nhau thông qua các biến dùng chung.','Các đối tượng liên lạc với nhau thông qua trao đổi thông báo.','Các đối tượng độc lập với nhau và không liên lạc.','Các đối tượng chia sẻ với nhau thông qua trạng thái hệ thống tập trung.'],'lms-ch06-end-015':['X','Y','X ∨ (Y ∧ Y)','X ∧ Y'],'lms-0605-005':['X','Y','X ∧ Y','X ∨ (Y ∧ Y)'],'lms-ch06-end-016':['X ∨ Y','Y','X ∧ Y','X'],
'q100-p2-004':['Option 1: Restaurant (thoi đặc) 1..* – 1..* Kitchen','Option 2: Restaurant (thoi đặc) 1 – 1..* Kitchen','Option 3: Restaurant 1..* – 1 (thoi đặc) Kitchen','Option 4: Restaurant (thoi rỗng) 1 – * Kitchen'],
'q100-p2-005':['R','S','U','S ^ U','U ^ T','U ^ R ^ S','T','U ^ R','T ^ T'],
'q100-p2-009':['Khách hàng có thể phản hồi trên từng bản gia tăng phần mềm','Được sử dụng khi có nhu cầu muốn đưa sản phẩm ra thị trường một cách nhanh chóng','Các yêu cầu có thể được thay đổi ở bất kỳ giai đoạn phát triển nào','Dễ bảo trì hơn'],
'q100-p2-014':['Kiểm thử hệ thống → Kiểm thử đơn vị → Kiểm thử tích hợp','Kiểm thử đơn vị → Kiểm thử tích hợp → Kiểm thử hệ thống','Kiểm thử hệ thống → Kiểm thử tích hợp → Kiểm thử đơn vị','Kiểm thử đơn vị → Kiểm thử hệ thống → Kiểm thử tích hợp'],
'q100-p2-017':['Hình 1','Hình 2','Hình 3','Hình 4'],
'q100-p2-021':['25%','30%','35%','40%'],
'q100-p2-026':['Nếu một thể hiện của A bị xoá, thể hiện của B liên kết với A qua quan hệ này không bị ảnh hưởng','Một chuỗi các liên kết kết tập tạo thành một đồ thị có hướng không có chu trình','A là một phần của B','Nếu một thể hiện của A bị xoá, thể hiện của B liên kết với A qua quan hệ này cũng bị xoá theo','Cấu trúc các object tạo từ các quan hệ này tạo ra một cấu trúc cây','B là một phần của A'],
'q100-p2-029':['3','4','5','6'],'q100-p2-040':['1 – 3 – 5 – 6 – 2 – 4','1 – 3 – 2 – 4 – 6 – 5','1 – 3 – 5 – 2 – 4 – 6','1 – 2 – 3 – 4 – 5 – 6'],
'q100-p2-044':['X','Y ^ Y ^ Y','X ^ X ^ X','X ^ Y','Y ^ Y','X v (Y ^ Y)','(X v Y) ^ Y','X ^ X','X ^ (X v Y)','Y'],
'q100-p2-045':['Dữ liệu','Động','Xử lý','Cấu trúc'],'q100-p2-051':['association','realization','generalization','composition'],
'q100-p2-052':['thiết kế','phân tích','tài liệu','khơi gợi yêu cầu (elicitation)'],
'q100-p2-057':['1 và 5','1 và 3','1 và 7','2 và 3'],
'q100-p2-060':['Việc phát triển phần mềm được thực hiện tuần tự. Kết quả của giai đoạn trước được sử dụng làm đầu vào của giai đoạn tiếp theo và không thể quay lại các giai đoạn trước.','Vòng đời phát triển là một chuỗi các giai đoạn tuyến tính, trong đó đầu ra của giai đoạn trước được sử dụng làm đầu vào của giai đoạn hiện tại và có thể quay lại các giai đoạn trước để sửa đổi hoặc sửa lỗi (nếu có).','Vòng đời phát triển liên quan đến khách hàng để cải thiện năng suất và giảm rủi ro thay đổi.','Một ứng dụng được chia thành nhiều phần khác nhau, mỗi phần được phát triển độc lập với nhau. Các bản phát hành của sản phẩm được tạo ra bởi sự tích hợp dần dần của các bộ phận này'],
'q100-p2-063':['Khi độ kết dính tăng, độ liên kết cũng tăng','Không có mối liên quan cụ thể nào giữa độ kết dính và tính liên kết','Khi độ kết dính tăng, độ liên kết sẽ giảm'],
'q100-p2-064':['Một sản phẩm thực nghiệm được sinh ra, và việc kiểm tra các đặc tả yêu cầu và ước lượng được thực hiện trong giai đoạn sớm.','Ứng dụng được chia ra thành các đơn vị nhỏ. Sau đó từng đơn vị trong chúng được thiết kế và lập trình tuần tự cái nọ tiếp cái kia.','Thời gian phát triển được rút ngắn bởi sự tham gia của người dùng, bằng việc phát triển với ít kĩ sư hơn và bằng việc dùng có hiệu quả các công cụ phát triển.','Việc phát triển hệ thống sẽ được làm theo thứ tự các pha trong tiến trình phần mềm, không quay trở lại công việc ở pha trước của tiến trình.'],
'q100-p2-084':['Nếu có bản nguyên mẫu, thì phần mềm không cần phải bảo trì','Nếu khách hàng chấp nhận nguyên mẫu, thì khách hàng cũng chấp nhận phần mềm chính thức. Nên không mất chi phí sửa lỗi.','Tạo nguyên mẫu cho phép phát hiện sớm các lỗi, giúp cho việc sửa chữa diễn ra vào thời kỳ đầu của quá trình phát triển phần mềm. Vì vậy chi phí bảo trì giảm','Tạo nguyên mẫu dùng làm tài liệu cho người sử dụng, vì vậy không tốn kém tiền đào tạo.'],
'q100-p2-088':['Độ đo về tính khớp lại với nhau của các phần trong mô đun đó','Độ ghép nối với nhau giữa các đơn vị hay mô đun của hệ thống','Các phần tử trong mô đun được ghép lại trong một dãy điều khiển','Các thành phần cùng thực hiện các chức năng tương tự đặt vào một mô đun'],
'q100-p2-092':['Thiết kế cấu trúc tập trung vào việc phân rã các thủ tục','Ưu điểm là biểu diễn được luồng dữ liệu','Thiết kế cấu trúc tuân theo biểu đồ cấu trúc','Không có đáp án nào sai'],
'q100-p2-095':['Phạm vi (Scope of Software)','Tài liệu tham chiếu (References)','Thành phần cấu hình (Configuration Item)','Cấu hình cơ bản (Baseline)'],
'maianh-p2-017':['Option 1: Talk có thuộc tính lecturer: String','Option 2: Talk liên kết với Professor (1) và Assistant (1)','Option 3: Talk liên kết với 1 Staff trừu tượng; Professor, Assistant kế thừa Staff','Option 4: Talk liên kết với Professor (1) và Assistant (1), ràng buộc {xor}']}
DROP={'q100-p2-010':'E','q100-p2-053':'E','q100-p2-069':'A','q100-p2-082':'A','q100-p2-096':'EF'}
_st='Lựa chọn các kết hợp có thể có của các actor có thể thực hiện use case B. Lưu ý: ký hiệu ∨ thể hiện toán tử logic or và ký hiệu ∧ thể hiện toán tử logic and.'
STEM={'lms-0605-005':_st,'lms-ch06-end-015':_st,'lms-ch06-end-016':_st,'q100-p2-004':'Tình huống sau đây được mô hình hoá như thế nào bằng biểu đồ class diagram? Mỗi một nhà hàng có ít nhất 1 nhà bếp, một nhà bếp là một phần của chính xác một nhà hàng.',
'q100-p2-005':'Use case dưới đây được mô hình hóa theo Tiêu chuẩn UML 2. Tổ hợp tác nhân nào giao tiếp với Use case C?',
'q100-p2-017':'Làm thế nào để bạn mô hình hóa tình huống sau với sơ đồ use case UML 2: Giám đốc (director) hoặc thư ký (secretary) của ông ta được phép tạo cuộc hẹn nhưng không ai khác có thể làm điều đó?',
'q100-p2-023':'Trong quá trình bàn giao sản phẩm, yêu cầu về "đào tạo" nghĩa là:',
'q100-p2-040':'Trong 6 giai đoạn của thiết kế phần mềm:\n1/ Thiết kế kiến trúc\n2/ Thiết kế cấu trúc dữ liệu\n3/ Đặc tả trừu tượng\n4/ Thiết kế thuật toán\n5/ Thiết kế giao diện\n6/ Thiết kế các thành phần.\nQuá trình thiết kế chi tiết được thực hiện theo thứ tự:',
'q100-p2-044':'Use case dưới đây được mô hình hóa theo Tiêu chuẩn UML 2. Những tổ hợp tác nhân nào giao tiếp với Use case B?',
'q100-p2-046':'Đây là biểu đồ hoạt động với ước tính thời gian cho từng hoạt động trong tuần.\n(a) Đối với mỗi hoạt động trong biểu đồ, hãy tính toán độ chùng (slack).\n(b) Đường trọng yếu trên đồ thị là đường nào? (critical path)\n(c) Giả sử rằng có sẵn một nhân viên bổ sung có thể làm việc cho hoạt động BE hoặc hoạt động BC nhưng không phải cả hai một lúc:\ni. Nếu cô ấy thực hiện hoạt động BE, thời gian ước tính cho BE sẽ giảm từ 5 tuần xuống 3 tuần. Thời gian hoàn thành dự án sẽ giảm bao nhiêu?\nii. Nếu cô ấy làm việc theo hoạt động BC, thời gian ước tính cho BC sẽ giảm từ 9 tuần xuống còn 6 tuần. Thời gian hoàn thành dự án sẽ giảm bao nhiêu?',
'maianh-p2-017':'Tình huống sau đây có thể được biểu diễn như thế nào? Mỗi một Talk chỉ được phép thực hiện bởi 1 Professor hoặc 1 trợ giảng. Ghi chú: Toán tử xor thể hiện quan hệ hoặc là ... hoặc là.'}
EXPL={'q100-p2-010':'Phản hồi trong nguồn: State Transition Diagram dùng trong pha thiết kế và phát triển phần mềm.',
'q100-p2-029':'Phản hồi trong nguồn: Giai đoạn 1. Trước khi phân tích; 2. Phân tích yêu cầu phần mềm và thảo luận với khách hàng; 3. Mô hình hóa các yêu cầu phần mềm; 4. Đặc tả yêu cầu phần mềm; 5. Định dạng đặc tả yêu cầu.',
'q100-p2-088':'Phản hồi trong nguồn: Gắn kết đề cập đến mức độ mà các phần tử của một mô-đun thuộc về nhau; là thước đo mức độ liên quan hoặc tập trung của các trách nhiệm của một mô-đun đơn lẻ.',
'q100-p2-054':'Bài làm trong nguồn chọn A và bị chấm sai; nguồn không hiện đáp án đúng. Suy luận: tốc độ, bộ nhớ, độ tin cậy, tính di chuyển được là yêu cầu về sản phẩm.',
'q100-p2-058':'Bài làm trong nguồn chọn A và bị chấm sai; nguồn không hiện đáp án đúng. Suy luận: yêu cầu chức năng mô tả các dịch vụ hệ thống phải cung cấp; còn A là định nghĩa của yêu cầu phi chức năng.'}
# q100-p2: ô được chọn trong ảnh trang, các câu đều được chấm Đúng 1/1 trừ 046, 054, 058
A2=dict(zip(range(1,97),'D B B B U D A A B D B C C B D A B A D C C B A B D ABF D B C D A A A D A A D B B A B A D DEG A - A B B D A A D C A B C C B A B B C D D B B A A D C D B ABCD E A B B A B B D D C D A D A B D B D ABCD B D D'.split()));A2[5]='C'
INF={54,58}
ESSAY46='a. A B E (8): slack = 16 − 8 = 8; A B D E (12): slack = 16 − 12 = 4; A D E (14): slack = 16 − 14 = 2. b. Critical path: A B C E (16). ii. Thời gian không đổi do critical path không đổi (câu trả lời đúng hiện trong nguồn).'
NEW=[('097',50,3,'Trong quá trình phát triển phần mềm, giai đoạn thiết kế phần mềm có nghĩa là?',['Xây dựng một hệ thống thực thi được dựa vào thiết kế.','Thẩm định lại tính đúng đắn của giải pháp theo yêu cầu ban đầu đã đặt ra.','Xây dựng giải pháp cho vấn đề.','Nhận biết vấn đề, bài toán thực tế, các yêu cầu mà người dùng đặt ra.'],'C','ktpm-ch02'),
('098',70,40,'Mô hình vòng đời nào sau đây có thể được chọn nếu nhóm phát triển có ít kinh nghiệm hơn về các dự án tương tự?',['Xoắn ốc (Spiral)','Thác nước (Waterfall)','RAD','Mô hình tăng cường lặp đi lặp lại (Iterative Enhancement Model)'],'A','ktpm-ch02'),
('099',91,78,'Trong các mô hình phát triển phần mềm sau, mô hình nào chính là mô hình thác nước:',['Mô hình RAD','Mô hình tuần tự tuyến tính.','Mô hình xoáy ốc.'],'B','ktpm-ch02'),
('100',96,88,'Bên mời thầu yêu cầu bên dự thầu phải: "Liệt kê các thông tin mà người bán phải cung cấp để đảm bảo tính chắc chắn của hợp đồng". Là nội dung của:',['Yêu cầu về phần mềm.','Yêu cầu về hợp đồng.','Yêu cầu về thông tin của bên dự thầu.','Yêu cầu về thông tin của công ty mời thầu.'],'C','ktpm-ch04')]
OCR=[('chỉ phí','chi phí'),('chỉ tiết','chi tiết'),('thích nghỉ','thích nghi'),('rằng buộc','ràng buộc'),('trìu tượng','trừu tượng'),('Xác mình','Xác minh'),('tỉnh chỉnh','tinh chỉnh'),('ngoại lại','ngoại lai'),('sơ sở','cơ sở'),('SCls','SCIs')]
def clean(t):
    for a,b in OCR: t=t.replace(a,b)
    return re.sub(r'\s*(https?://\S+.*$|v⁄.*$)','',re.sub(r'^\*\s*','',t),flags=re.S).strip()
nz=lambda s:re.sub(r'[\W_]+',' ',unicodedata.normalize('NFC',s).lower()).strip()
# 5 câu tự luận cuối đề 20231 bị trích dính vào phương án D của câu 100 (số, trang, chương, đề, lời giải, trang giáo trình)
ESSAY=[(101,[45,46],'ktpm-ch01','Vấn đề được phát hiện càng muộn trong quá trình phát triển phần mềm thì càng khó khắc phục. Giải thích ngắn gọn lý do?','Lỗi ở giai đoạn đầu lan sang mọi sản phẩm làm sau nó. Phát hiện muộn thì:\n- Phải sửa lại cả yêu cầu, thiết kế, mã nguồn, tài liệu và ca kiểm thử liên quan, nên chi phí tăng nhiều lần.\n- Phải kiểm thử lại (hồi quy) vì mỗi chỗ sửa có thể sinh lỗi mới.\n- Khó tìm nguyên nhân gốc vì hệ thống đã lớn, người làm phần đó có thể đã chuyển việc.\n- Trễ tiến độ; nếu đã bàn giao thì còn ảnh hưởng tới người dùng và uy tín.\nVì vậy cần rà soát, kiểm chứng ngay ở từng giai đoạn.',[24,25,26]),
(102,[46],'ktpm-ch07','Xem xét hai thành phần phần mềm A và B. Hai kỹ sư phần mềm, Linh và Hùng, đo lường sự phụ thuộc giữa A và B. Linh sử dụng những sự phụ thuộc này khi tính toán mức độ gắn kết (cohesion) và Hùng sử dụng những sự phụ thuộc này khi tính toán mức độ liên kết (coupling). Điều này có khả thi không khi sử dụng cùng các phụ thuộc giữa A và B để tính toán cho cohesion và coupling, nếu cả hai kỹ sư đang thực hiện những phép tính hợp lý và hữu ích? Trong 1–2 câu, giải thích tại sao có hoặc tại sao không.','Có thể, nếu hai người xét ở hai mức khác nhau. Khi A và B là hai lớp nằm trong cùng một mô-đun M, phụ thuộc A–B là quan hệ bên trong M nên tính vào độ gắn kết của M (việc của Linh), đồng thời là quan hệ giữa hai lớp nên tính vào độ liên kết giữa A và B (việc của Hùng). Ngược lại, nếu cả hai cùng xét ở một mức, tức coi A và B là hai mô-đun riêng, thì phụ thuộc này chỉ thuộc về liên kết. Lưu ý: bài làm trong nguồn trả lời "không khả thi" và chưa được chấm; lập luận đó chỉ đúng cho trường hợp cùng một mức.',[205]),
(103,[46,47],'ktpm-ch09','Luật Hôn nhân và gia đình năm 2014 của Việt Nam quy định về điều kiện đăng ký kết hôn, theo đó: độ tuổi đăng ký kết hôn đối với nam là từ đủ 20 tuổi, còn đối với nữ là từ đủ 18 tuổi.\nMột lập trình viên xây dựng một phương thức như sau với hai tham số vào là tuổi người nam và tuổi người nữ, kết quả trả về là số năm phải chờ đợi để đủ tuổi kết hôn theo quy định của pháp luật.\nHãy giúp lập trình viên này xây dựng testcase để kiểm thử cho phương thức theo kỹ thuật kiểm thử luồng điều khiển của kiểm thử hộp trắng trong 2 tình huống:\na) Bao phủ lệnh\nb) Bao phủ nhánh\n(Tệp nguồn không in được đoạn mã của phương thức.)','Tệp nguồn không có đoạn mã, nên lời giải dùng một cài đặt giả định; khi làm bài phải theo đúng mã đề cho.\n\n    int soNamCho(int nam, int nu) {\n        int a = 0, b = 0;\n        if (nam < 20) a = 20 - nam;   // D1\n        if (nu < 18)  b = 18 - nu;    // D2\n        if (a > b) return a;          // D3\n        return b;\n    }\n\nTest case ghi dạng <nam, nữ, kết quả mong đợi>.\na) Bao phủ lệnh: <17, 16, 3> chạy qua hai lệnh gán và return a; <19, 15, 3> chạy qua return b. Hai test case là đủ.\nb) Bao phủ nhánh: mỗi điều kiện D1, D2, D3 phải có cả đúng và sai. <17, 16, 3> cho D1, D2, D3 đều đúng; <22, 20, 0> cho cả ba đều sai. Hai test case là đủ, và cũng thỏa luôn bao phủ lệnh.',[284,285,286,287,288]),
(104,[47],'ktpm-ch09','Vì sao nói kiểm nghiệm phần mềm không khẳng định được phần mềm không còn khiếm khuyết, chỉ khẳng định được phần mềm có lỗi và giảm thiểu lỗi?','Kiểm thử chỉ chạy chương trình với một số dữ liệu được chọn:\n- Số tổ hợp đầu vào, đường đi và môi trường quá lớn, không thể thử hết. Mọi ca đều đạt chỉ nói rằng bộ ca đó chưa phát hiện lỗi.\n- Ca kiểm thử do người thiết kế nên có thể bỏ sót tình huống, và thời gian, nguồn lực có hạn.\n- Phần mềm thay đổi liên tục, chỗ sửa có thể sinh lỗi mới.\nNgược lại, chỉ cần một ca không đạt là chứng minh được có lỗi; sửa lỗi đó thì số lỗi còn lại giảm đi.',[282,283]),
(105,[47,48],'ktpm-ch02','Có nhiều mô hình quy trình phần mềm, làm thế nào để biết được một mô hình có phù hợp với một dự án phần mềm cụ thể hay không?','Đối chiếu đặc điểm dự án với điều kiện áp dụng của từng mô hình:\n- Yêu cầu: rõ và ổn định thì hợp thác nước; mơ hồ thì dùng mẫu thử hoặc xoắn ốc; hay thay đổi thì dùng Agile.\n- Rủi ro, quy mô: rủi ro cao, hệ thống lớn thì hợp xoắn ốc.\n- Thời hạn: cần có sớm phần dùng được thì dùng tăng trưởng; chia được thành mô-đun, đủ người và cần rất nhanh thì dùng RAD.\n- Đội phát triển: kinh nghiệm, quy mô, khả năng tự tổ chức.\n- Khách hàng: có tham gia thường xuyên được không; Agile và mẫu thử đòi hỏi điều này.\n- Ràng buộc của tổ chức: tiêu chuẩn, mức tài liệu, hợp đồng.\nMô hình phù hợp là mô hình đáp ứng được các điểm trên với ít rủi ro nhất; có thể kết hợp nhiều mô hình.',[36,37,38,39,40,41,42])]
def _set(q,opts,ans):
    q['options']=[{'key':chr(65+i),'text':t,'is_correct':(chr(65+i) in ans) if ans is not None else None,'image_id':im} for i,(t,im) in enumerate(opts)]
    if ans is not None:
        q['correct_answer']=ans[0] if len(ans)==1 else list(ans);q['correct_answer_text']='; '.join(o['text'] for o in q['options'] if o['is_correct'])
def patch(Q):
    """Trả về (danh sách câu đã hiệu đính, nhật ký)."""
    log={};S=lambda k,m:log.setdefault(k,[]).append(m);I={q['id'][7:]:q for q in Q if q['id'].startswith('q-ktpm-')}
    for k,js in JOIN.items():
        q=I[k];o=[];c=''
        for x in q['options']:
            if x['key'] in js: o[-1][0]+=' '+x['text']
            else:
                o.append([x['text'],x['image_id']])
                if x['is_correct']: c+=chr(64+len(o))
        _set(q,o,c);S(k,'gộp phương án bị ngắt dòng')
    for k,t in STEM.items(): I[k]['question_text']=t;S(k,'sửa đề bài theo ảnh trang')
    for k,o in OPT.items(): _set(I[k],[(t,None) for t in o],None);S(k,'chép lại phương án theo ảnh trang')
    for k,d in DROP.items(): _set(I[k],[(x['text'],x['image_id']) for x in I[k]['options'] if x['key'] not in d],None);S(k,'bỏ dòng không phải phương án')
    for k,a in KEY.items():
        q=I[k];_set(q,[(x['text'],x['image_id']) for x in q['options']],a);q['answer_status']='verified_from_source';S(k,'đặt lại đáp án theo dòng "The correct answer(s)" trong PDF')
        if q['type']=='mcq' and len(a)>1: q['accept_any']=True
    for k,a in TF.items():
        q=I[k];q['type']='true_false';_set(q,[('Đúng',None),('Sai',None)],'A' if a=='D' else 'B');q['answer_status']='verified_from_source';S(k,'thêm phương án Đúng/Sai và đáp án theo PDF')
    for n,a in A2.items():
        k=f'q100-p2-{n:03d}';q=I[k]
        if k not in STEM: q['question_text']=clean(q['question_text'])
        q['explanation']=EXPL.get(k)
        if n==46: q.update(type='essay',options=[],correct_answer=None,correct_answer_text=ESSAY46,answer_status='verified_from_source')
        else:
            _set(q,[(clean(x['text']),x['image_id']) for x in q['options']],a);q['answer_status']='inferred' if n in INF else 'verified_from_source'
        q['provenance'].update(extraction_method='visual_read',confidence='high',notes='Ô được chọn và dấu Đúng/Sai đọc từ ảnh trang.');S(k,'đọc đáp án từ ảnh trang')
    nums=[n for n in range(1,101) if n not in(3,40,78,88)]
    pg={1:49,4:51,5:52,6:53,45:73,46:74,47:75,48:76}
    pg.update({n:50 for n in(2,3)});pg.update({n:54+(n-7)//2 for n in range(7,45)});pg.update({n:77+(n-49)//2 for n in range(49,101)})
    for i,n in enumerate(nums,1): I[f'q100-p2-{i:03d}']['provenance']['pages']=[pg[n]]
    for k in('q100-p2-004','q100-p2-005','q100-p2-017','q100-p2-044','q100-p2-046'): I[k]['extra_images']=[f'claude-knowledge/_pipeline/ktpm/assets/{k}.png']
    for k,(o,a) in IMGOPT.items():
        _set(I[k],[(t,None) for t in o],a);I[k]['answer_status']='verified_from_source'
        for x in I[k]['options']: x['image_file']=f"claude-knowledge/_pipeline/ktpm/assets/{k}-{x['key'].lower()}.png"
        S(k,'dựng lại 4 phương án hình và đáp án theo dòng "The correct answer is" trong PDF')
    t=I['q100-p2-003']
    for no,p,num,st,o,a,ch in NEW:
        import copy;q=copy.deepcopy(t);q.update(id='q-ktpm-q100-p2-'+no,question_text=st,question_number=int(no),chapter_id=ch,chapter_source='manual',chapter_confidence='medium',explanation=None);q['provenance'].update(pages=[p],notes=f'Câu {num} trong nguồn, bản trích trước bỏ sót; chép từ ảnh trang.')
        q['lesson_id']=next(x['lesson_id'] for x in Q if x['chapter_id']==ch);_set(q,[(z,None) for z in o],a);Q.append(q);S('q100-p2-'+no,'bổ sung câu bị sót')
    I['q100-p1-100']['source_images']=[];S('q100-p1-100','bỏ ảnh logo Microsoft 365 bị gán nhầm; tách 5 câu tự luận dính vào phương án D')
    for no,ps,ch,st,an,lp in ESSAY:
        import copy;q=copy.deepcopy(I['q100-p1-099']);q.update(id=f'q-ktpm-q100-p1-{no}',question_text=st,question_number=no,type='essay',options=[],correct_answer=None,correct_answer_text=an,answer_status='inferred',chapter_id=ch,chapter_source='manual',chapter_confidence='high',explanation='Lời giải do Claude soạn theo giáo trình; bài làm in trong nguồn chưa được chấm.',lecture_pages=lp)
        q['lesson_id']=next(x['lesson_id'] for x in Q if x['chapter_id']==ch);q['provenance']['pages']=ps;Q.append(q);S(f'q100-p1-{no}','bổ sung câu tự luận bị sót')
    # sơ đồ mạng AB 3, AD 8, BC 9, BD 3, BE 5, CE 4, DE 6
    pert='a) Độ chùng: AB 0, BC 0, CE 0, AD 2, DE 2, BD 4, BE 8 (tuần).\nb) Đường găng: A–B–C–E, dài 3 + 9 + 4 = 16 tuần. Các đường khác: A–D–E 14, A–B–D–E 12, A–B–E 8.\nc) i. Rút BE từ 5 còn 3 tuần: dự án không ngắn đi (giảm 0 tuần) vì BE không nằm trên đường găng.\nii. Rút BC từ 9 còn 6 tuần: A–B–C–E còn 13 tuần, đường găng chuyển sang A–D–E dài 14 tuần, nên dự án giảm 2 tuần.'
    q=I['maianh-p1-031'];q.update(question_text=re.sub(r'\s*3,3,4,3\s*$','',q['question_text']),type='essay',correct_answer=None,correct_answer_text=pert,answer_status='inferred',explanation='Lời giải do Claude tính từ sơ đồ mạng trong hình; nguồn không ghi đáp án.',lecture_pages=[94]);S('maianh-p1-031','bỏ số liệu sót cuối đề, thêm lời giải tính từ hình')
    q=I['q100-p2-046'];q['explanation']='Tính lại từ sơ đồ mạng đầy đủ:\n'+pert+'\nLưu ý: đáp án in trong nguồn ghi độ chùng theo từng đường đi, và nói thời gian không đổi, điều chỉ đúng với trường hợp rút BE.';q['extra_images'].append('antigravity-knowledge/ky-thuat-phan-mem/assets/img-ktpm-maianh-p013-01.png');S('q100-p2-046','thêm hình đầy đủ và lời giải tính lại')
    q=I['exam20232-tl-001'];q['correct_answer']='UC B cần đồng thời một tác nhân mang vai trò X và một tác nhân mang vai trò Y: X ∧ Y, hoặc Y ∧ Y vì Y kế thừa X nên Y đóng được vai trò X. Giải thích: UC B kế thừa UC A nên thừa hưởng cả quan hệ giữa A và X, ngoài quan hệ sẵn có với Y.'
    q['explanation']='Nguồn không ghi đáp án câu này. Suy luận theo đáp án đã chấm đúng của cùng biểu đồ tại q-ktpm-maianh-p1-029 và q-ktpm-q100-p2-044.';S('exam20232-tl-001','sửa lời giải suy luận cho khớp đáp án đã chấm của cùng biểu đồ')
    # mcq có nhiều đáp án đúng -> multi_select, trừ câu chỉ cần chọn một
    for q in Q:
        c=[o for o in q['options'] if o['is_correct']]
        if q['type']=='mcq' and len(c)>1 and not q.get('accept_any'): q['type']='multi_select'
    # câu chưa có đáp án trùng nguyên văn (đề + tập phương án) với câu đã có đáp án
    sig=lambda q:(q['subject_id'],nz(q['question_text']),tuple(sorted(nz(o['text']) for o in q['options'])))
    for q in Q:
        n=0
        for o in q['options']:
            t=re.sub(r'\s*(◄[^\n]*?)?\s*(Jump to\.\.\.|Copyright ©).*$','',o['text'],flags=re.S).strip()
            if t!=o['text']: o['text']=t;n=1
        if n:
            S(q['id'][7:],'bỏ chân trang LMS dính vào phương án')
            if q['correct_answer']: q['correct_answer_text']='; '.join(o['text'] for o in q['options'] if o['is_correct'])
    K={}
    for q in Q:
        if len(q['options'])>1 and q['answer_status']=='verified_from_source' and not (q['source_images'] or q['diagrams']): K.setdefault(sig(q),q)
    for q in Q:
        if q['answer_status']=='not_provided' and len(q['options'])>1 and not (q['source_images'] or q['diagrams']) and sig(q) in K:
            s=K[sig(q)];c={nz(o['text']) for o in s['options'] if o['is_correct']}
            _set(q,[(o['text'],o['image_id']) for o in q['options']],''.join(o['key'] for o in q['options'] if nz(o['text']) in c));q['answer_status']='inferred'
            if len(c)>1: q['type']='multi_select';
            if s.get('accept_any'): q['type']='mcq';q['accept_any']=True
            q['explanation']=((q['explanation'] or '')+f" Đáp án lấy từ câu trùng nguyên văn {s['id']}.").strip();S(q['id'][7:],'điền đáp án từ câu trùng '+s['id'])
    return Q,log
if __name__=='__main__':
    import json,collections as C
    Q=json.load(open('../../antigravity-knowledge/web-data/questions.json',encoding='utf8'));Q,l=patch(Q)
    print(len(Q),len(l),C.Counter(q['answer_status'] for q in Q),C.Counter(m.split(' q-')[0] for v in l.values() for m in v))
    for q in Q:
        c=[o for o in q['options'] if o['is_correct']]
        if q['answer_status']!='not_provided' and q['options'] and not c: print('KHÔNG CÓ ĐÚNG',q['id'])
        if q['id'][7:] in('q100-p1-083','q100-p2-005','q100-p2-080','q100-p2-033','lms-0608-005'): print(q['id'],q['type'],q['question_text'][:70],[(o['key'],o['text'][:45],o['is_correct']) for o in q['options']])
        if any('chỉ phí' in o['text'] or 'http' in o['text'] for o in q['options']): print('còn rác',q['id'])
