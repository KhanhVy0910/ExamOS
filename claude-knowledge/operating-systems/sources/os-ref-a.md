# a.docx

- doc_id: `os-ref-a`
- nguồn: `operating-systems/references/a.docx`
- loại: reference
- số trang: 20
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

TÀI LIỆU ÔN TẬP OS GIỮA KỲ — BẢN CHÉP A4
Tổng hợp từ slide Chương 1–2, OS Lecture Notes Chương 1–3 và đối chiếu các đề giữa kỳ đã giải.
Mình tổ chức theo chương → phần → kiến thức → công thức, thay cho cách liệt kê câu hỏi và mẹo đáp án trước đây.
Bản này có hai phần:
- Mặt 1: Chương 1 — Tổng quan HĐH; Chương 2 — Tiến trình, luồng, IPC, lập lịch
CPU.
- Mặt 2: Chương 3 — Tài nguyên găng, semaphore, deadlock, Banker; tiếp theo là kiến thức Chương 4–6 thực sự xuất hiện trong các đề cũ.
Mục tiêu là giữ được cơ sở lý thuyết để tự suy luận đáp án kể cả khi đề thay đổi số liệu hoặc cách hỏi. Do nội dung khá nhiều, đây là bản nội dung để dàn/chép, chưa phải bản đã kiểm chứng vừa khít 2 mặt A4 bằng chữ viết tay.
MẶT 1 — CHƯƠNG 1 VÀ CHƯƠNG 2
CHƯƠNG 1. TỔNG QUAN VỀ HỆ ĐIỀU HÀNH
1.1. Khái niệm và chức năng hệ điều hành
Hệ điều hành (Operating System — OS): Hệ thống chương trình quản lý, phân phối tài nguyên, giám sát và điều khiển hoạt động của các chương trình, tạo môi trường khai thác máy tính thuận tiện, an toàn, hiệu quả.
Cấu trúc phân lớp của hệ thống tính toán:
Phần cứng → Hệ điều hành → Chương trình ứng dụng → Người dùng
Hai chức năng chính:
Chức năng Nội dung
Máy tính mở rộng/máy logic
(Extended Machine)
Che giấu chi tiết phần cứng, cung cấp giao diện và dịch vụ thuận tiện cho chương trình
Quản lý tài nguyên (Resource
Manager)
Phân phối, thu hồi, điều phối, bảo vệ tài nguyên CPU,
RAM, I/O, file


## Trang 2
<a id="p2"></a>

Tài nguyên hệ thống: CPU (tài nguyên thời gian); bộ nhớ, lưu trữ (tài nguyên không gian);
thiết bị ngoại vi; file, dữ liệu dùng chung. Có tài nguyên chia sẻ được và tài nguyên phải sử dụng độc quyền.
Các chức năng thành phần: Quản lý tiến trình (tạo/hủy, lập lịch, đồng bộ, IPC, deadlock);
bộ nhớ (cấp phát/thu hồi); file (tạo, xóa, đọc, ghi, bảo vệ); I/O (driver, đệm, điều khiển); lưu trữ phụ; bảo vệ và giao diện.
Các quan điểm: Người dùng coi trọng thuận tiện và phản hồi nhanh; người quản lý coi trọng phân phối tài nguyên hiệu quả; người lập trình dùng giao diện/lời gọi hệ thống; góc độ kỹ thuật coi OS là lớp phần mềm tạo máy logic từ máy vật lý.
Kiến trúc Von Neumann: CPU, bộ nhớ chính và hệ thống I/O kết nối với nhau; lệnh và dữ liệu lưu trong bộ nhớ. CPU thực hiện chu trình nạp lệnh (fetch) → giải mã (decode) → thực hiện (execute).
1.2. Lịch sử phát triển và phân loại
Lịch sử: Điều khiển thủ công → xử lý theo lô (batch) → đa chương trình → chia sẻ thời gian → máy tính cá nhân, đa xử lý, phân tán. GM-NAA I/O (1956) là một hệ điều hành batch sơ khai.
Loại Đặc điểm cơ bản
Batch đơn chương
trình
Chạy từng job; CPU có thể phải chờ trong khi I/O
Batch đa chương
trình
Nhiều CT trong bộ nhớ; TT chờ I/O thì CPU chạy TT khác
Time-Sharing
Chia CPU thành lượng tử thời gian, phục vụ nhiều TT/người dùng, chú trọng thời gian phản hồi
Real-Time
Kết quả phải đúng cả nội dung và thời hạn; Hard RT không được lỡ deadline, Soft RT chấp nhận một số trễ
Multiprocessing Nhiều CPU thực hiện công việc
Distributed Nhiều máy độc lập, bộ nhớ riêng, trao đổi qua mạng
Cluster Nhiều máy hợp tác để tăng sẵn sàng và hiệu năng
Multiprogramming: Nhiều CT trong hệ thống nhằm tận dụng CPU. Multitasking: Nhiều công việc được điều phối xen kẽ. Multiprocessing: Nhiều CPU. Multithreading: Một tiến


## Trang 3
<a id="p3"></a>

trình có nhiều luồng. Concurrency: Tiến triển đồng thời theo thời gian, có thể xen kẽ.
Parallelism: Thực sự chạy cùng lúc trên nhiều đơn vị xử lý.
SMP (Symmetric Multiprocessing): Các CPU bình đẳng, chia sẻ RAM, có thể tự lập lịch, cần đồng bộ và cân bằng tải. ASMP: Một CPU master điều khiển hệ thống, các CPU slave thực hiện việc được giao.
1.3. Tính chất cơ bản của HĐH
Tính chất Nội dung
Tin cậy, chuẩn xác Hoạt động đúng; có kiểm tra, phát hiện và xử lý lỗi
An toàn, bảo vệ Hạn chế truy nhập trái phép, bảo vệ dữ liệu và tài nguyên
Hiệu quả Tận dụng tốt CPU, RAM, thiết bị, giảm lãng phí
Thuận tiện Dễ dùng, giao diện và phương tiện trợ giúp phù hợp
Tổng quát theo thời gian Kế thừa, tương thích, thích nghi và phát triển qua phiên bản
1.4. Các khái niệm và dịch vụ của HĐH
Kernel: Nhân HĐH, thực hiện chức năng quản lý đặc quyền. User mode: Chế độ hạn chế quyền. Kernel mode: Cho phép thực hiện lệnh đặc quyền và truy cập thiết bị. Sự phân biệt hai chế độ giúp bảo vệ hệ thống.
System Call: Giao diện chương trình ứng dụng yêu cầu dịch vụ từ kernel. Nhóm: quản lý tiến trình; bộ nhớ; file; thiết bị; thông tin hệ thống; IPC.
Interrupt: CPU lưu trạng thái, chuyển sang trình xử lý ngắt (ISR), sau đó tiếp tục/điều phối.
Ngắt phần cứng có thể do timer, thiết bị I/O; trap/exception xuất phát từ việc thực hiện lệnh, ví dụ chia 0 hoặc system call.
DMA: Bộ điều khiển truyền khối dữ liệu giữa thiết bị và RAM mà CPU không phải chuyển từng byte; giảm tải CPU, thường dùng ngắt khi hoàn tất.
Shell: Chương trình nhận và phân tích lệnh, khởi tạo tiến trình thực hiện yêu cầu. CLI: Dòng lệnh, nhập trực tiếp lệnh và tham số. GUI: Giao diện cửa sổ, biểu tượng, menu.
Compiler: Dịch mã nguồn → mã đối tượng. Linker: Liên kết các module/file đối tượng, thư viện. Loader: Nạp file thực thi và thiết lập trạng thái ban đầu. Dynamic Linking: Liên kết thư viện lúc chạy; nhiều tiến trình có thể chia sẻ mã thư viện.


## Trang 4
<a id="p4"></a>

Thiết bị I/O: CPU → Device Controller (phần cứng điều khiển) → Thiết bị ngoại vi; Device
Driver (phần mềm) giao tiếp với controller.
Buffer: Giữ dữ liệu tạm, cân bằng tốc độ đọc/ghi và cho phép chồng lấp I/O với xử lý.
Cache: Giữ bản sao dữ liệu để truy cập nhanh. SPOOL: Xếp hàng công việc trên đĩa cho thiết bị tuần tự, điển hình máy in.
1.5. Cấu trúc HĐH
Kiến trúc Nội dung
Monolithic
Nhiều dịch vụ trong kernel; nhanh nhưng lỗi thành phần có thể ảnh hưởng toàn hệ thống
Layered Chia lớp; lớp trên sử dụng dịch vụ lớp dưới; dễ kiểm thử, bảo trì
Microkernel
Giữ phần nhân tối thiểu; dịch vụ chạy user space, trao đổi thông điệp; dễ cách ly và mở rộng nhưng có IPC overhead
Modular Tổ chức các module có giao diện, cho phép bổ sung chức năng
Virtual
Machine
Trừu tượng hóa phần cứng thành nhiều máy ảo độc lập
Client–Server Client gửi yêu cầu đến server qua IPC, server thực hiện dịch vụ và phản hồi
1.6. Nguyên tắc xây dựng HĐH
Nguyên tắc Nội dung
Module Phân chia thành các thành phần chức năng, đầu vào/đầu ra rõ ràng
Tương đối trong định vị Không phụ thuộc địa chỉ vật lý cố định
Macroprocessor Sử dụng macro để trừu tượng hóa, tái sử dụng các thao tác
Khởi tạo trong cài đặt Cấu hình HĐH, driver và các tham số phù hợp với hệ thống
Lặp chức năng Cho phép cải tiến, duy trì và kế thừa các chức năng
Giá trị chuẩn Sử dụng giá trị, định dạng và tham số mặc định/chuẩn
Bảo vệ nhiều mức Bảo vệ tài nguyên bằng nhiều lớp cơ chế phần cứng và phần mềm
CHƯƠNG 2. QUẢN LÝ TIẾN TRÌNH


## Trang 5
<a id="p5"></a>

2.1. Tiến trình (Process)
Process: Chương trình đang thực thi, là thực thể chủ động. Program: Mã lệnh và dữ liệu thụ động, thường lưu trên đĩa. Một program có thể được thực thi bởi nhiều process.
Các thành phần tiến trình:
- Text/Code: Mã lệnh; Data: Biến toàn cục/tĩnh; Heap: Vùng cấp phát động (malloc, new); Stack: Biến cục bộ, tham số, địa chỉ trả về.
- PC (Program Counter): Địa chỉ lệnh tiếp theo; Registers: Trạng thái các thanh ghi;
PID: Định danh tiến trình; ngoài ra có file đang mở, tài nguyên, thông tin I/O.
PCB (Process Control Block): Cấu trúc HĐH dùng quản lý tiến trình, chứa trạng thái, PC, thanh ghi CPU, thông tin lập lịch, bộ nhớ, tài nguyên, file/I/O, thống kê.
5 trạng thái chuẩn:
Trạng thái Ý nghĩa
New Đang được khởi tạo
Ready Đủ điều kiện chạy, đang đợi CPU
Running Đang thực hiện trên CPU
Waiting/Blocked Đang chờ I/O hoặc một sự kiện
Terminated Đã kết thúc
Chuyển trạng thái:
New→Ready: được chấp nhận; Ready→Running: được cấp CPU; Running→Ready: bị trưng dụng/hết quantum; Running→Waiting: yêu cầu I/O/chờ sự kiện; Waiting→Ready: I/O/sự kiện hoàn thành; Running→Terminated: kết thúc.
Một CPU đơn nhân: Tối đa một TT Running tại một thời điểm; nhiều TT có thể Ready hoặc
Waiting. Mô hình rút gọn 3 trạng thái hoạt động: Running, Ready, Blocked.
2.2. Điều phối và thao tác trên tiến trình
Hàng đợi: Job Queue (tập công việc); Ready Queue (đợi CPU); Device Queue (đợi thiết bị/I/O).
Các bộ lập lịch:


## Trang 6
<a id="p6"></a>

Scheduler Vai trò
Long-term (Job) Chọn công việc từ đĩa vào bộ nhớ; quyết định mức đa chương trình
Short-term (CPU) Chọn tiến trình trong Ready Queue chạy CPU
Medium-term Swap out/in, tạm đưa tiến trình ra khỏi RAM và nạp lại
Context Switch: Lưu trạng thái CPU của TT cũ vào PCB, khôi phục trạng thái TT mới; tiêu tốn thời gian không tạo công việc hữu ích. Dispatcher: Bàn giao CPU và bắt đầu thực hiện
TT được chọn.
Tạo/hủy TT:
- UNIX: fork() tạo tiến trình con; trả 0 trong con, PID con trong cha, -1 nếu lỗi. exec() thay chương trình đang thực hiện không tạo tiến trình mới. wait() chờ con, exit() kết thúc.
- Windows: CreateProcess() tạo process và luồng chính; TerminateProcess() kết thúc;
WaitForSingleObject() đợi đối tượng.
- Cha và con có không gian địa chỉ logic riêng. Zombie: Con kết thúc nhưng cha chưa lấy trạng thái. Orphan: Cha kết thúc khi con còn sống.
Đếm chương trình có fork(): n lệnh fork() độc lập, đều thành công, tất cả TT đều thực hiện đủ n lệnh → tổng \(2^n\) TT (kể cả cha), \(2^n-1\) con được tạo. Với if/for/exit phải lần theo từng nhánh.
Đọc code C: Đếm chính xác lần thực hiện for, while, if, printf, fork và các thao tác I/O. Nếu đề giả thiết mỗi thao tác I/O khiến TT block: mỗi lượt I/O gây Running→Waiting→Ready; lần vào Ready gồm lần ban đầu và số lần từ Waiting trở lại. Trong hệ thống thực, printf() không nhất thiết block vì có buffering.
2.3. Hợp tác và truyền thông liên tiến trình (IPC)
Hợp tác TT: Chia sẻ dữ liệu, tăng tốc xử lý, phối hợp công việc. Cạnh tranh TT: Tranh giành tài nguyên dùng chung, có thể gây race condition/deadlock.
Hình thức Đặc điểm
Shared Memory Nhiều TT dùng vùng nhớ chung; nhanh, cần cơ chế đồng bộ
Message Passing send/receive qua HĐH; không cần dùng chung không gian địa chỉ


## Trang 7
<a id="p7"></a>

Direct Gửi/nhận bằng tên tiến trình cụ thể
Indirect Qua mailbox/port
Blocking Send Người gửi phải đợi theo điều kiện của cơ chế truyền thông
Blocking Receive Người nhận đợi đến khi có thông điệp
Non-blocking Trả quyền điều khiển ngay, không chờ theo kiểu blocking
Message buffer: Zero capacity = không lưu thông điệp, gửi/nhận phải gặp nhau; Bounded =
dung lượng hữu hạn; Unbounded = không giới hạn trong mô hình. RPC: Gọi thủ tục ở hệ thống khác qua mạng; Socket: Điểm cuối của kết nối truyền thông.
2.4. Luồng (Thread)
Thread: Đơn vị thực thi CPU cơ bản, gồm Thread ID, PC, registers, stack riêng. Một process chứa một hoặc nhiều thread.
Trong cùng process Thành phần
Chia sẻ giữa các
thread
Code, data/global, heap, không gian địa chỉ, file mở, tài nguyên process
Riêng từng thread PC, registers, stack, ID, trạng thái thực thi
Ưu điểm multithreading: Phản hồi nhanh, chia sẻ tài nguyên, tạo/chuyển ngữ cảnh rẻ hơn process, tận dụng nhiều CPU. Nhược: Dễ tranh chấp dữ liệu, phải đồng bộ.
ULT (User-Level Threads): Thư viện ở user mode quản lý, thao tác nhanh; với mô hình many-to-one, một blocking system call có thể chặn toàn process. KLT (Kernel-Level
Threads): Kernel quản lý/lập lịch; các luồng có thể chạy song song trên đa CPU, overhead lớn hơn.
Mô hình: Many-to-One (n ULT→1 KLT, không song song nhiều CPU); One-to-One (1 ULT→1
KLT, chạy song song); Many-to-Many (n ULT→m KLT); Two-Level (biến thể nhiều-nhiều, cho phép gắn một số ULT với KLT cụ thể).
API: Windows CreateThread(), WaitForSingleObject(), SuspendThread(), ResumeThread();
POSIX pthread_create(), pthread_join(); Java kế thừa Thread hoặc dùng Runnable, start() tạo thực thi luồng mới, gọi run() trực tiếp chỉ là lời gọi hàm.
2.5. Điều phối CPU (CPU Scheduling)


## Trang 8
<a id="p8"></a>

4 thời điểm cần xem xét lập lịch: Running→Waiting; Running→Ready; Waiting→Ready;
Running→Terminated.
Non-preemptive: Không cưỡng đoạt CPU khi TT vẫn có thể chạy; TT trả CPU khi kết thúc burst hoặc block. Preemptive: Có thể thu hồi CPU, cần đồng bộ thích hợp.
Tiêu chuẩn:
- CPU Utilization = thời gian CPU bận làm việc hữu ích / tổng thời gian ×100%.
- Throughput = số TT hoàn thành / đơn vị thời gian.
- Turnaround = từ lúc đến tới lúc hoàn thành.
- Waiting = tổng thời gian ở Ready Queue.
- Response = từ lúc đến tới lần đầu được phục vụ.
Gọi AT = Arrival, BT = Burst, ST = thời điểm chạy lần đầu, CT = Completion:
\[ \boxed{TAT=CT-AT,\quad RT=ST-AT} \]
\[ \boxed{WT=TAT-BT=CT-AT-BT} \]
Công thức WT trực tiếp dùng cho bài chỉ có CPU burst, không có thời gian blocked/I/O riêng.
\[ \overline{WT}=\frac{\sum WT_i}{n},\quad \overline{TAT}=\frac{\sum TAT_i}{n} \]
Thuật toán Nguyên lý
FCFS TT đến trước chạy trước; non-preemptive, có convoy effect
SJF/SJN
Chọn CPU burst ngắn nhất trong các TT đã đến; non-preemptive, có thể starvation
SRTF Chọn CPU time còn lại ngắn nhất; có trưng dụng
Priority
Chọn độ ưu tiên cao nhất; có thể preemptive/non-preemptive;
starvation → aging
Round Robin
FIFO, mỗi lần cấp CPU tối đa quantum q; chưa xong quay về cuối
Ready Queue
Multilevel Queue Nhiều hàng đợi cố định, mỗi hàng dùng thuật toán riêng


## Trang 9
<a id="p9"></a>

Multilevel
Feedback
TT có thể chuyển giữa các hàng đợi tùy hành vi/thời gian sử dụng CPU
Quantum RR: Quá lớn → gần FCFS; quá nhỏ → nhiều context switches. Cần quản lý thứ tự
Ready Queue và thời điểm TT mới đến.
Dự đoán CPU burst:
\[ \tau_{n+1}=\alpha t_n+(1-\alpha)\tau_n,\quad 0\le\alpha\le1 \]
Đa CPU: SMP cho các CPU cùng lập lịch; load balancing phân phối tải, processor affinity giữ TT trên CPU quen thuộc nhằm tận dụng cache.
Phương pháp tính bài lập lịch: Lập bảng AT/BT/remaining/priority → tại mỗi mốc chọn TT đã đến theo thuật toán → vẽ Gantt → xác định ST, CT → tính RT, TAT, WT → trung bình. Nếu thời gian đến trùng nhau, dùng quy tắc xử lý đồng thời của đề.
MẶT 2 — CHƯƠNG 3 VÀ CÁC KIẾN THỨC BỔ SUNG
CHƯƠNG 3. TÀI NGUYÊN GĂNG VÀ ĐIỀU ĐỘ TIẾN TRÌNH
3.1. Tài nguyên găng và đoạn găng
Tài nguyên găng (Critical Resource): Tài nguyên dùng chung, khả năng sử dụng đồng thời có giới hạn; ví dụ máy in, biến chung, dữ liệu dùng chung.
Đoạn găng (Critical Section): Phần chương trình truy nhập/thao tác dữ liệu hoặc tài nguyên găng. Cấu trúc: Entry → Critical Section → Exit → Remainder.
Race Condition: Kết quả phụ thuộc thứ tự các luồng/TT thực hiện xen kẽ khi cùng truy cập dữ liệu chung. x++ thường gồm đọc → tăng → ghi, không mặc nhiên là thao tác nguyên tử.
Ba điều kiện bắt buộc đối với lời giải đoạn găng:
Điều kiện Ý nghĩa
Mutual
Exclusion
Tối đa một TT trong đoạn găng cần độc quyền
Progress
Nếu đoạn găng trống, quyết định chọn TT được vào không thể trì hoãn vô hạn
Bounded
Waiting
Số lần TT khác vượt qua một TT đang yêu cầu vào là hữu hạn


## Trang 10
<a id="p10"></a>

Busy Waiting: Chờ bằng vòng lặp liên tục kiểm tra điều kiện, tốn CPU. Blocking: Tiến trình bị chặn, không tiêu tốn CPU cho việc chờ quay vòng. Atomic: Thao tác không thể bị xen ngang trong quá trình thực hiện.
3.2. Các công cụ đồng bộ
Công cụ Đặc điểm
Khóa bằng biến
cờ
Kiểm tra và đặt cờ không atomic có thể gây race
Dekker
Dùng flag[2], turn cho 2 TT; bảo đảm 3 điều kiện đoạn găng theo mô hình
TestAndSet Atomic: lấy giá trị khóa cũ đồng thời đặt khóa=true
Swap Hoán đổi hai giá trị nguyên tử
Semaphore Biến đếm + P/V; dùng đồng bộ, quản lý tài nguyên
Monitor Bao dữ liệu và thủ tục; chỉ 1 TT được hoạt động trong monitor mỗi lúc
TestAndSet/Swap: Có thể bảo đảm Mutual Exclusion, nhưng vẫn có busy waiting và không tự bảo đảm bounded waiting.
Monitor và condition variables: x.wait() làm TT nhường monitor và chờ trên x; x.signal() đánh thức một TT đợi trên x; không có ai đợi thì signal không có hiệu lực.
3.3. Semaphore (đèn báo)
Semaphore S: Biến nguyên được thay đổi qua hai thao tác atomic P(S)=wait(S) và
V(S)=signal(S).
Cài đặt có hàng đợi chờ của Lecture Notes:
P(S) { V(S) {
S.value--; S.value++;
if(S.value < 0) if(S.value <= 0)
block(); wakeup();
} }


## Trang 11
<a id="p11"></a>

Ý nghĩa theo cài đặt này: S>0: còn S đơn vị sẵn có; S=0: hết tài nguyên; S<0: \(|S|\) TT chờ.
P giảm S và có thể block; V tăng S và có thể wakeup. Trong cách cài đặt chờ quay vòng của slide, P phải đợi tới khi S dương rồi mới giảm, nên giá trị S không âm.
Binary Semaphore: Dùng cho tài nguyên một đơn vị, thường khởi tạo 1. Counting
Semaphore: Đếm nhiều đơn vị tài nguyên. Dùng S=0 để đồng bộ thứ tự các sự kiện.
Bảo vệ đoạn găng: P(mutex) → Critical Section → V(mutex), khởi tạo mutex=1.
Đồng bộ thứ tự: Để A luôn thực hiện trước B, dùng S=0; TT1: A; V(S); TT2: P(S); B.
Mô phỏng chương trình có P/V: Theo dõi lần lượt câu lệnh của mỗi TT; các lệnh trong cùng
TT giữ đúng thứ tự. Khi P khiến TT bị chặn, các lệnh phía sau chưa chạy. Khi V đánh thức TT,
TT trở về Ready và tiếp tục sau lệnh P đang chờ. Thứ tự xen kẽ giữa các TT có thể làm kết quả biến dùng chung thay đổi.
3.4. Bài toán Producer–Consumer
Buffer có N ô; Producer đưa sản phẩm vào, Consumer lấy ra. Không được ghi khi đầy, đọc khi rỗng; cần mutex để bảo vệ thao tác dùng chung.
\[ \boxed{mutex=1,\quad empty=N,\quad full=0} \]
Producer Consumer
P(empty) P(full)
P(mutex) P(mutex)
Ghi vào buffer Đọc khỏi buffer
V(mutex) V(mutex)
V(full) V(empty)
Ý nghĩa: empty đếm ô trống, full đếm ô chứa sản phẩm, mutex bảo vệ buffer. Vị trí bộ đệm vòng tròn: in=(in+1)%N, out=(out+1)%N.
Sau P lần sản xuất và C lần tiêu thụ đã hoàn tất, nếu buffer ban đầu rỗng:
\[ full=P-C,\qquad empty=N-P+C. \]
Thứ tự quan trọng: P(empty) trước P(mutex) ở producer; P(full) trước P(mutex) ở consumer. Nếu giữ mutex rồi đợi tài nguyên chưa có, có thể gây deadlock.
3.5. Bài toán Dining Philosophers


## Trang 12
<a id="p12"></a>

N triết gia và N đũa; mỗi triết gia cần hai đũa kề nhau để ăn.
P(chopstick[i]);
P(chopstick[(i+1)%N]);
// eat
V(chopstick[(i+1)%N]);
V(chopstick[i]);
Nếu mọi triết gia lấy đũa trái rồi cùng chờ đũa phải → mỗi người giữ một đũa, tạo vòng chờ → deadlock.
Giải pháp: Chỉ cho tối đa N−1 triết gia đồng thời tranh đũa; quy định thứ tự lấy đũa tăng dần; lấy bất đối xứng (người chẵn/lẻ khác thứ tự); monitor hoặc lấy đồng thời hai đũa.
Readers–Writers: Nhiều reader cùng đọc, writer phải độc quyền. Ưu tiên một phía có thể gây starvation phía còn lại. Sleeping Barber: Thợ ngủ nếu không có khách; khách chờ nếu còn ghế, rời đi nếu hết ghế. Barrier: Các TT phải chờ đủ nhóm tại một điểm đồng bộ trước khi tiếp tục.
3.6. Bế tắc (Deadlock)
Deadlock: Một nhóm TT không thể tiến triển vì đang đợi tài nguyên/sự kiện mà các TT trong nhóm đang giữ hoặc cần tạo ra. Starvation: Chờ vô hạn do không được phục vụ trong khi các TT khác vẫn tiến triển. Livelock: Các TT vẫn hoạt động nhưng không đạt tiến triển hữu ích.
Bốn điều kiện cần Coffman:
Điều kiện Nội dung
Mutual Exclusion Có tài nguyên không thể dùng chung đồng thời
Hold and Wait Đang giữ tài nguyên và chờ xin thêm
No Preemption Không thể cưỡng đoạt tài nguyên đang giữ
Circular Wait Tồn tại vòng chờ tài nguyên giữa các TT
Ba chiến lược xử lý:
- Prevention (phòng ngừa): Phá ít nhất một điều kiện cần.


## Trang 13
<a id="p13"></a>

- Avoidance (phòng tránh): Chỉ cấp tài nguyên khi trạng thái sau cấp vẫn an toàn;
Banker.
- Detection & Recovery: Cho phép deadlock xảy ra, phát hiện và khắc phục.
Phá điều kiện: Chia sẻ/SPOOL tài nguyên nếu có thể; xin toàn bộ tài nguyên trước hoặc trả
TN đang giữ trước khi xin thêm; cho phép trưng dụng TN phù hợp; áp đặt thứ tự yêu cầu TN tăng dần để phá vòng chờ.
Khắc phục: Kết thúc tất cả/một số TT bị deadlock, thu hồi tài nguyên, rollback về checkpoint; chọn nạn nhân theo chi phí, mức ưu tiên, số tài nguyên giữ.
3.7. Đồ thị cấp phát tài nguyên (RAG)
Đỉnh: Pi là tiến trình, Rj là loại tài nguyên (có thể nhiều đơn vị). Cung Pi→Rj: Pi đang yêu cầu
Rj; Rj→Pi: Rj đã cấp cho Pi.
Trường hợp Kết luận
Không có chu trình Không deadlock
Có chu trình, mỗi loại TN chỉ 1 đơn vị Chắc chắn deadlock
Có chu trình, có loại TN nhiều đơn vị Chưa đủ kết luận deadlock
Wait-for Graph: Chỉ gồm TT; Pi→Pj nghĩa là Pi chờ tài nguyên Pj giữ. Với tài nguyên một đơn vị/loại, đồ thị chờ có chu trình ⇔ deadlock.
Kiểm tra khi TN có nhiều đơn vị: Xét TN còn rỗi; tìm TT có thể đáp ứng yêu cầu hiện tại, giả sử hoàn thành và trả các tài nguyên đang giữ; lặp cho các TT khác.
3.8. Banker’s Algorithm
Với n TT và m loại tài nguyên:
Đại lượng Ý nghĩa
Available[m] TN còn rỗi
Max[n][m] TN tối đa mỗi TT có thể yêu cầu
Allocation[n][m] TN đã cấp
Need[n][m] TN còn cần


## Trang 14
<a id="p14"></a>

Request[i][m] Yêu cầu mới của Pi
\[ \boxed{Need=Max-Allocation} \]
\[ \boxed{Total_j=Available_j+\sum_i Allocation[i][j]} \]
Trạng thái an toàn: Tồn tại ít nhất một chuỗi TT mà tất cả có thể kết thúc. An toàn ⇒ không deadlock. Không an toàn ⇒ có nguy cơ deadlock nhưng chưa chắc đang deadlock.
Thuật toán kiểm tra an toàn:
1. Work=Available, tất cả Finish[i]=false.
2. Tìm Pi chưa Finish và Need[i]≤Work (so sánh từng loại TN).
3. Cho Pi hoàn thành giả định: Work+=Allocation[i], Finish[i]=true, ghi Pi vào chuỗi.
4. Lặp đến khi không tìm được TT mới.
5. Tất cả Finish=true ⇒ Safe; còn Finish=false ⇒ Unsafe.
Cấp phát yêu cầu mới Request[i]=R:
\[ R\le Need[i]\quad\text{và}\quad R\le Available \]
Nếu không đáp ứng điều kiện đầu: yêu cầu vượt mức khai báo; nếu thiếu Available: phải chờ. Nếu cả hai đúng, cấp thử:
\[ \begin{aligned} Available'&=Available-
R\\ Allocation'[i]&=Allocation[i]+R\\ Need'[i]&=Need[i]-R \end{aligned} \]
Chạy kiểm tra an toàn. Safe → chấp nhận; Unsafe → hoàn tác.
Thuật toán phát hiện deadlock: Dùng Request hiện tại thay vì Need. Work=Available;
Finish ban đầu true nếu Allocation của TT bằng 0; tìm Pi chưa Finish và Request[i]≤Work, sau đó Work+=Allocation[i], Finish=true. Các TT còn Finish=false khi dừng là TT bị deadlock theo thuật toán.
KIẾN THỨC BỔ SUNG — CÁC CHƯƠNG KHÁC XUẤT HIỆN TRONG ĐỀ CŨ
Những phần dưới đây thuộc Chương 4–6 Lecture Notes, ngoài phạm vi Chương 1–3 ban đầu, nhưng có câu trực tiếp trong đề thầy Huy và thầy Tuấn Anh.
CHƯƠNG 4. QUẢN LÝ BỘ NHỚ
4.1. Cấu trúc chương trình và cấp phát


## Trang 15
<a id="p15"></a>

Địa chỉ logic/ảo: Do CPU sinh ra, được MMU dịch sang địa chỉ vật lý trong RAM. Liên kết địa chỉ: Có thể thực hiện khi biên dịch, nạp hoặc chạy.
Cấu trúc Đặc điểm
Tuyến tính (Linear) Nạp toàn bộ CT, chạy nhanh, tốn RAM
Nạp động (Dynamic
Loading)
Module chỉ nạp khi cần
Liên kết động (DLL) Thư viện liên kết lúc chạy, có thể chia sẻ
Overlay
Chia CT thành nhiều mức; module cùng mức có thể dùng chung vùng nhớ, không cùng tồn tại
Bộ nhớ cần cho Overlay:
\[ \boxed{M=\sum_{\text{mỗi mức}}\max(\text{kích thước module ở mức})} \]
Phân chương cố định: Dễ quản lý, có thể phân mảnh trong. Phân chương động: Cấp vùng theo nhu cầu, có thể phân mảnh ngoài.
Cấp
phát
Quy tắc
First Fit Vùng trống đầu tiên đủ lớn
Best Fit Vùng trống nhỏ nhất nhưng đủ lớn
Worst Fit Vùng trống lớn nhất
Buddy
Cấp khối kích thước \(2^k\) nhỏ nhất đủ chứa yêu cầu, chia/ghép các khối buddy
Phân mảnh trong: Phần thừa nằm bên trong vùng đã cấp. Phân mảnh ngoài: Tổng bộ nhớ trống đủ nhưng nằm trong các vùng rời rạc, không có vùng liên tục đủ lớn. Compaction:
Dồn các vùng đang sử dụng để tạo khoảng trống liên tục.
4.2. Phân đoạn (Segmentation)
Chia CT thành các đoạn logic kích thước khác nhau (code, data, stack). Địa chỉ logic
(segment s, offset d). Bảng đoạn chứa Base, Limit; STBR lưu địa chỉ bảng đoạn, STLR lưu số lượng đoạn.
Kiểm tra \(s\) hợp lệ và \(0\le d<Limit[s]\). Nếu hợp lệ:


## Trang 16
<a id="p16"></a>

\[ \boxed{PA=Base[s]+d} \]
Không hợp lệ → lỗi truy nhập. Phân đoạn có thể gây phân mảnh ngoài.
4.3. Phân trang (Paging)
Chia không gian logic thành các page kích thước bằng nhau, RAM thành frame cùng kích thước. Bảng trang ánh xạ page→frame; PTBR lưu địa chỉ bảng trang. Phân trang loại bỏ phân mảnh ngoài, nhưng có thể phân mảnh trong ở trang cuối.
Với kích thước trang \(P\), địa chỉ logic \(LA\):
\[ p=\left\lfloor LA/P\right\rfloor,\qquad d=LA\bmod P \]
Tra bảng trang lấy frame \(f\):
\[ \boxed{PA=fP+d} \]
Số bit: Offset \(=\log_2 P\); số bit trang logic \(=\log_2(\text{số page})\); số bit frame
\(=\log_2(\text{số frame})\). Địa chỉ logic/vật lý = số bit page/frame + số bit offset.
TLB: Bộ đệm ánh xạ trang→khung để dịch địa chỉ nhanh. Page fault: Trang cần truy nhập chưa có trong RAM; HĐH phải xử lý và có thể nạp từ đĩa. Demand Paging: Nạp trang khi thực sự cần.
4.4. Thay trang
Thuật toán Chọn trang bị thay
FIFO Trang được nạp vào RAM sớm nhất
LRU Trang ít được sử dụng gần đây nhất
OPT/Optimal Trang có lần dùng tiếp theo xa nhất trong tương lai
LFU Trang có tần suất sử dụng thấp nhất
Page hit: Trang đang ở RAM. Page fault: Trang không có trong RAM. Belady's Anomaly:
Tăng số frame nhưng số lỗi trang tăng; có thể gặp ở FIFO, không xảy ra ở LRU/OPT với cùng chuỗi truy nhập theo tính chất stack.
Mảng C hai chiều: Lưu theo hàng (row-major); A[i][j] liên tiếp khi j tăng trong cùng hàng.
Duyệt theo hàng thường có tính cục bộ tốt hơn duyệt theo cột.
CHƯƠNG 5. HỆ THỐNG FILE VÀ ĐĨA
5.1. File và phân phối vùng lưu trữ


## Trang 17
<a id="p17"></a>

File: Đơn vị lưu trữ logic, có tên, định danh, loại, vị trí, kích thước, thời gian, quyền truy cập.
Thao tác: tạo, mở, đọc, ghi, đóng, xóa, đổi tên.
Phân phối liên tục: Các block nằm liền nhau; truy nhập nhanh, dễ phân mảnh ngoài. Liên kết: Mỗi block trỏ block kế tiếp; dễ mở rộng, truy cập ngẫu nhiên khó. Chỉ mục: Dùng bảng/khối chỉ mục chứa các con trỏ dữ liệu.
File dùng con trỏ direct/indirect: Block B byte, con trỏ k byte ⇒ mỗi block chỉ mục chứa
\(m=B/k\) con trỏ.
Nếu có d con trỏ trực tiếp, 1 gián tiếp đơn và 1 gián tiếp đôi:
\[ \boxed{Size_{\max}=(d+m+m^2)B} \]
Nếu có thêm gián tiếp ba: cộng \(m^3B\).
5.2. Cấu trúc đĩa
Track: Rãnh đồng tâm; Sector: Cung từ, thường 512B (cũng có 4KB); Cylinder: Tập các track cùng bán kính trên mọi mặt đĩa; Head: Đầu đọc; Cluster: Một hay nhiều sector, đơn vị cấp phát của hệ thống file.
\[ \text{Sectors/Cylinder}=\text{số mặt đĩa}\times\text{sectors/track} \]
CHS: Cylinder–Head–Sector; LBA: Đánh số sector tuyến tính từ 0.
MBR: Sector đầu đĩa, có bảng phân vùng gồm 4 phần tử, mỗi phần tử 16B; thông tin địa chỉ bắt đầu và số sector của phân vùng lưu theo little-endian. CHS truyền thống dùng 10 bit cylinder, 8 bit head, 6 bit sector.
5.3. FAT
FAT12/FAT16/FAT32: Phần tử FAT có kích thước tương ứng 12/16/32 bit (FAT32 sử dụng 28 bit cho số cluster). FAT dùng để liên kết các cluster của file.
FAT16: Boot Sector → FAT1 → FAT2 → ROOT → DATA. FAT32: ROOT là chuỗi cluster nằm trong
DATA, không có vùng ROOT kích thước cố định như FAT16. Boot Sector có chữ ký cuối
55AA.
Giá trị FAT16: 0000 = cluster tự do; FFF7 = cluster lỗi; FFF8–FFFF = kết thúc chuỗi; giá trị khác hợp lệ = số cluster tiếp theo.
Phần tử thư mục chuẩn: 32 byte, gồm tên 8B, phần mở rộng 3B, thuộc tính 1B, thời gian/ngày, số cluster bắt đầu và kích thước file 4B.
Các trường trong directory entry FAT chuẩn (byte offset, tính từ 0):


## Trang 18
<a id="p18"></a>

Offset Dữ liệu
0–7 Tên file
8–10 Phần mở rộng
11 Thuộc tính
18–19 Ngày truy nhập cuối
20–21 16 bit cao cluster (FAT32)
22–23 Giờ cập nhật cuối
24–25 Ngày cập nhật cuối
26–27 16 bit thấp cluster bắt đầu
28–31 Kích thước file (byte)
FAT Time (16 bit): Giờ = bit 15–11; phút = bit 10–5; giây = (bit 4–0)×2.
FAT Date: Năm = 1980 + (bit 15–9); tháng = bit 8–5; ngày = bit 4–0.
Little-endian: Byte thấp đứng trước; hai byte 40 2E tương ứng giá trị 0x2E40.
CHƯƠNG 6. QUẢN LÝ VÀO/RA
6.1. Điều khiển và phòng đệm
Phân cấp: CPU → Device Controller → Thiết bị ngoại vi. Driver là thành phần phần mềm quản lý thiết bị. Interrupt-driven I/O: Thiết bị báo ngắt khi cần CPU xử lý. DMA: Chuyển dữ liệu trực tiếp thiết bị–RAM.
Buffering: Dùng vùng đệm để cân bằng tốc độ, tăng tính song song xử lý–I/O, giảm số lần truy cập vật lý trong một số tình huống. Buffer không tự tăng tốc độ phần cứng của thiết bị.
Circular Buffer: Bộ đệm vòng tròn, dùng phổ biến trong truyền thông và Producer–
Consumer; các vị trí đọc/ghi quay về đầu sau khi tới cuối.
SPOOL: Lưu công việc I/O vào hàng đợi tạm trên đĩa; cho phép nhiều CT gửi yêu cầu tới thiết bị tuần tự, như máy in, rồi spooler thực hiện lần lượt.
6.2. Lập lịch truy nhập đĩa
Thời gian truy cập đĩa: Seek time (dịch đầu đọc) + rotational latency (chờ quay) + transfer time (truyền dữ liệu).


## Trang 19
<a id="p19"></a>

Thuật toán Nguyên tắc
FCFS Xử lý yêu cầu theo thứ tự đến
SSTF Chọn cylinder gần vị trí đầu đọc nhất; có thể starvation
SCAN Đi một hướng tới biên, phục vụ yêu cầu trên đường, rồi đảo chiều
C-SCAN Phục vụ một hướng, về biên đối diện rồi tiếp tục
LOOK Giống SCAN nhưng đảo tại yêu cầu xa nhất, không nhất thiết tới biên
C-LOOK Giống C-SCAN nhưng nhảy giữa các yêu cầu xa nhất của hai đầu
Tổng quãng đường đầu đọc:
\[ \boxed{D=\sum_{i=1}^{n}|c_i-c_{i-1}|} \]
Trong đó \(c_0\) là cylinder ban đầu, \(c_i\) là cylinder được phục vụ tiếp theo. Nếu đề cho sector số hiệu tuyến tính và số sector/cylinder là S, dùng \(\lfloor LBA/S\rfloor\) để suy ra cylinder trong mô hình đĩa đồng nhất của bài.
Phân bổ nội dung lên giấy
Mặt 1
Chương 1 — Tổng quan
Chương 2 — Process, Thread, IPC
Lập lịch CPU + công thức
Mặt 2
Chương 3 — Đồng bộ, Semaphore
Deadlock + Banker
Chương 4–6 — Bộ nhớ, File, I/O
Với giới hạn thực sự là hai mặt A4, bản trên sẽ cần chữ khá nhỏ nếu giữ toàn bộ nội dung.
Dàn 3 cột/mặt, lề khoảng 0,6 cm, font nhỏ và giảm giãn dòng; nên in thử để kiểm tra khả năng đọc. Nếu chép tay, lượng thông tin này khó vừa mà vẫn dễ nhìn.
Điểm quan trọng: Phần Chương 1–3 được tổng hợp đúng trọng tâm Lecture Notes và slide.
Phần Chương 4–6 là nội dung mở rộng từ cùng Lecture Notes để bao phủ thêm các dạng


## Trang 20
<a id="p20"></a>

trắc nghiệm trong những đề cũ, chứ không khẳng định tất cả sẽ nằm trong phạm vi thi lần này.
OS_LectureNotes_20251.pdf
tonghopcauhoitracnghiemhdh-130529183632-phpapp02.pdf
