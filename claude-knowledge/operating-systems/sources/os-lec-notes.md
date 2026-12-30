# OS_LectureNotes_20251.pdf

- doc_id: `os-lec-notes`
- nguồn: `operating-systems/lectures/OS_LectureNotes_20251.pdf`
- loại: lecture-notes
- số trang: 173
- origin: extracted (tự động, nguyên văn)


## Trang 1
<a id="p1"></a>

ĐẠI HỌC BÁCH KHOA HÀ NỘI
TRƯỜNG CÔNG NGHỆ THÔNG TIN & TRUYỀN THÔNG
BÀI GIẢNG HỌC PHẦN
Nguyên Lý Hệ Điều Hành
Nhóm tác giả:
TS. Phạm Đăng Hải
TS. Đỗ Tuấn Anh
PGS. TS. Ban Hà Bằng
TS. Đỗ Quốc Huy


## Trang 2
<a id="p2"></a>


## Trang 3
<a id="p3"></a>

Lời nói đầu
Tài liệu này là tập hợp các bài giảng dành cho học phần IT3070: Nguyên lý
Hệ điều hành (Operating systems/Principles of Operating Systems), phiên bản
2019.1.0, được sử dụng trong chương trình đào tạo tại Trường Công nghệ Thông tin và Truyền thông, Đại học Bách Khoa Hà Nội. Mục tiêu chính của học phần là trang bị cho sinh viên một cái nhìn tổng quan về lịch sử phát triển của hệ điều hành và những kiến thức nền tảng về nguyên lý hoạt động của các hệ điều hành hiện đại.
Nội dung của tài liệu được xây dựng dựa trên đề cương học phần và tham khảo từ các giáo trình uy tín, đặc biệt là "Operating System Concepts, 10th Edition" của
A. Silberschatz, P. B. Galvin và G. Gagne (2018). Các chủ đề chính được trình bày bao gồm:
- Tổng quan về hệ điều hành: Cấu trúc phân lớp của hệ thống máy tính, lịch sử phát triển, các khái niệm cơ bản, định nghĩa và phân loại, tính chất cơ bản, cấu trúc và vấn đề xây dựng hệ điều hành.
- Quản lý tiến trình và luồng: Khái niệm tiến trình và luồng, điều phối tiến trình, các thao tác trên tiến trình, hợp tác và truyền thông liên tiến trình. Windows
Process Manager cung cấp các dịch vụ để tạo, xóa, truy vấn và quản lý các tiến trình, luồng và công việc.
- Lập lịch CPU: Các khái niệm cơ bản, tiêu chuẩn và các thuật toán lập lịch
CPU, cũng như điều phối đa xử lý.
- Đồng bộ tiến trình và bế tắc: Khái niệm tài nguyên găng, các phương pháp điều độ (khóa, kiểm tra và xác lập, đèn báo, Monitor), các bài toán kinh điển về đồng bộ tiến trình (ví dụ: Người sản xuất-người tiêu thụ, Triết gia ăn tối), và bế tắc cùng các phương pháp xử lý (phòng ngừa, phòng tránh, nhận biết và khắc phục).
- Quản lý bộ nhớ: Tổng quan, các chiến lược quản lý bộ nhớ (phân chương cố định, phân chương động, phân đoạn, phân trang, kết hợp phân đoạn-phân trang) và khái niệm bộ nhớ ảo cùng các chiến lược đổi trang.


## Trang 4
<a id="p4"></a>

4 Lời nói đầu
- Quản lý hệ thống file: Khái niệm file, cấu trúc thư mục, các phương pháp phân phối vùng lưu trữ (liên tục, liên kết, chỉ mục), quản lý vùng lưu trữ tự do, tổ chức thông tin trên đĩa từ (cấu trúc vật lý và logic như MBR, GPT) và các hệ thống tập tin thông dụng (FAT, NTFS, EXT).
- Quản lý thiết bị vào/ra: Nguyên tắc quản lý chung (giới thiệu thiết bị, điều khiển, trình điều khiển, ngắt và xử lý ngắt), dịch vụ vào/ra của hệ thống (vùng đệm, quản lý lỗi, kỹ thuật SPOOL) và hệ thống vào/ra đĩa (cấu trúc, điều phối truy cập đĩa).
Học phần này không chỉ cung cấp kiến thức lý thuyết mà còn rèn luyện các kỹ năng cần thiết cho sinh viên như nghiên cứu và tổng hợp tài liệu, viết báo cáo, làm việc nhóm và thuyết trình. Sinh viên sẽ có khả năng nhận diện và hiểu rõ các thành phần của hệ thống máy tính, nắm vững các giải thuật sử dụng trong hệ điều hành, và phát triển chương trình mức hệ thống trên các hệ điều hành cụ thể như
Windows/Ubuntu.
Tài liệu này được biên soạn nhằm hỗ trợ quá trình giảng dạy của giảng viên và học tập của sinh viên, hy vọng sẽ là một nguồn tài liệu hữu ích để nâng cao hiểu biết về nguyên lý hoạt động của hệ điều hành.
Trong biên soạn không thể tránh khỏi sai sót và nhầm lẫn, mong bạn đọc cho ý kiến. Mọi góp ý gửi về địa chỉ: [email đã ẩn]
Hà Nội, ngày 10 tháng 08 năm 2025
Nhóm tác giả


## Trang 5
<a id="p5"></a>

Danh mục các từ viết tắt
Trong cuốn sách này ta dùng những kí hiệu với các ý nghĩa xác định trong bảng dưới đây:
Từ viết tắt Giải thích đầy đủ
ACL Access Control List
API Application Programming Interface
ARPANet Advanced Research Projects Agency Network
ASMP Asymmetric Multiprocessing
bash Bourne-Again shell
BIOS Basic Input/Output System
BPB BIOS Parameter Block
CDFS Compact Disc File System
CFQ Complete Fair Queuing
C-H-S Cylinder-Head-Sector
CLI Command-Line Interface
C-LOOK Circular LOOK
CPU Central Processing Unit
CRC Cyclic Redundancy Check
C-SCAN Circular SCAN
CS Code Segment
DC Device Controller (Bộ điều khiển thiết bị)
DLL Dynamically Linked Library (Thư viện liên kết động)
DMA Direct Memory Access (Truy nhập Bộ nhớ Trực tiếp)
DOS Disk Operating System
DS Data Segment
ECC Error-Correcting Codes
EFS Encrypting File System
ENIAC Electronic Numerical Integrator and Computer
EOF End-Of-File
ES Extra Segment
EXT Extended File System


**Bảng (nhận dạng tự động):**

| Từ viết tắt | Giải thích đầy đủ |
|---|---|
| ACL API ARPANet ASMP bash BIOS BPB CDFS CFQ C-H-S CLI C-LOOK CPU CRC C-SCAN CS DC DLL DMA DOS DS ECC EFS ENIAC EOF ES EXT | Access Control List Application Programming Interface Advanced Research Projects Agency Network Asymmetric Multiprocessing Bourne-Again shell Basic Input/Output System BIOS Parameter Block Compact Disc File System Complete Fair Queuing Cylinder-Head-Sector Command-Line Interface Circular LOOK Central Processing Unit Cyclic Redundancy Check Circular SCAN Code Segment Device Controller (Bộ điều khiển thiết bị) Dynamically Linked Library (Thư viện liên kết động) Direct Memory Access (Truy nhập Bộ nhớ Trực tiếp) Disk Operating System Data Segment Error-Correcting Codes Encrypting File System Electronic Numerical Integrator and Computer End-Of-File Extra Segment Extended File System |


![os-lec-notes trang 5](../assets/os-lec-notes/p0005.webp)


## Trang 6
<a id="p6"></a>

6 Lời nói đầu
Từ viết tắt Giải thích đầy đủ
FAT File Allocation Table
FCB File Control Block (Khối điều khiển tập tin)
FCFS First-Come, First-Served
FFS Fast File System
FTP File Transfer Protocol
GDT Global Descriptor Table
GPS Global Positioning System
GPT GUID Partition Table (Global Unique Identifier
Partition Table)
GUI Graphical User Interface
HDD Hard Disk Drive (Ổ đĩa cứng)
HĐH Hệ điều hành
HTTP Hypertext Transfer Protocol
IC Integrated Circuit (Mạch tích hợp)
I/O Input/Output (Vào/Ra)
IOPS I/O Operations Per Second
IP Instruction Pointer (Con trỏ lệnh)
IPC Interprocess Communication (Truyền thông liên tiến trình)
IRQ Interrupt Request Line
ISAM Indexed Sequential Access Method
ISR Interrupt Service Routine (Chương trình xử lý ngắt)
IoT Internet of Things
JVM Java Virtual Machine (Máy ảo Java)
KLT Kernel-Level Threads (Luồng mức hệ thống)
LAN Local Area Network (Mạng cục bộ)
LBA Logical Block Addressing
LFN Long File Name (Tên file dài)
LOOK (Thuật toán lập lịch đĩa, biến thể của SCAN)
LSI Large-Scale Integration (Mạch tích hợp cỡ lớn)
LRU Least Recently Used
LWP Lightweight Process (Tiến trình đa luồng)
MBR Master Boot Record
MFD Master File Directory (Thư mục chính)
MFU Most Frequently Used
MM Memory Management (Quản lý bộ nhớ)
MMU Memory Management Unit (Đơn vị quản lý bộ nhớ)
MS-DOS Microsoft Disk Operating System
NMI Non-Maskable Interrupts (Ngắt không che được)
NTFS New Technology File System


**Bảng (nhận dạng tự động):**

| Từ viết tắt | Giải thích đầy đủ |
|---|---|
| FAT FCB FCFS FFS FTP GDT GPS GPT GUI HDD HĐH HTTP IC I/O IOPS IP IPC IRQ ISAM ISR IoT JVM KLT LAN LBA LFN LOOK LSI LRU LWP MBR MFD MFU MM MMU MS-DOS NMI NTFS | File Allocation Table File Control Block (Khối điều khiển tập tin) First-Come, First-Served Fast File System File Transfer Protocol Global Descriptor Table Global Positioning System GUID Partition Table (Global Unique Identifier Partition Table) Graphical User Interface Hard Disk Drive (Ổ đĩa cứng) Hệ điều hành Hypertext Transfer Protocol Integrated Circuit (Mạch tích hợp) Input/Output (Vào/Ra) I/O Operations Per Second Instruction Pointer (Con trỏ lệnh) Interprocess Communication (Truyền thông liên tiến trình) Interrupt Request Line Indexed Sequential Access Method Interrupt Service Routine (Chương trình xử lý ngắt) Internet of Things Java Virtual Machine (Máy ảo Java) Kernel-Level Threads (Luồng mức hệ thống) Local Area Network (Mạng cục bộ) Logical Block Addressing Long File Name (Tên file dài) (Thuật toán lập lịch đĩa, biến thể của SCAN) Large-Scale Integration (Mạch tích hợp cỡ lớn) Least Recently Used Lightweight Process (Tiến trình đa luồng) Master Boot Record Master File Directory (Thư mục chính) Most Frequently Used Memory Management (Quản lý bộ nhớ) Memory Management Unit (Đơn vị quản lý bộ nhớ) Microsoft Disk Operating System Non-Maskable Interrupts (Ngắt không che được) New Technology File System |


![os-lec-notes trang 6](../assets/os-lec-notes/p0006.webp)


## Trang 7
<a id="p7"></a>

Lời nói đầu (HieuNK) 7
Từ viết tắt Giải thích đầy đủ
NVM Non-Volatile Memory (Bộ nhớ tĩnh điện)
OPT/MIN Optimal Page Replacement (Thay thế trang tối ưu)
OS Operating System (Hệ điều hành)
OS/2 Operating System/2
OSMFT Multiprogramming with a Fixed number of Task
PC Program Counter (Bộ đếm chương trình) / Per- sonal Computer (Máy tính cá nhân)
PCB Process Control Block (Khối thông tin tiến trình)
PDA Personal Digital Assistant (Máy Trợ lý kỹ thuật số)
PID Process ID (Định danh tiến trình)
PML4 Page Map Level 4 (bảng trang cấp 4 trong kiến trúc 64-bit)
POSIX Portable Operating System Interface
PTBR Page-Table Base Register
PTE Page Table Entry
PTLR Page-Table Length Register
RAM Random-Access Memory
RMI Remote Method Invocation
ROM Read-Only Memory
RPC Remote Procedure Call (Gọi thủ tục từ xa)
RR Round Robin
SCB Segment Control Block (Bảng quản lý đoạn)
SCAN (Thuật toán lập lịch đĩa)
SJF Shortest Job First
SMP Symmetric Multiprocessing (Đa xử lý đối xứng)
SP Stack Pointer (Con trỏ ngăn xếp)
SPOOL Simultaneous Peripheral Operation On-Line
SSD Solid State Drive (Ổ đĩa thể rắn)
SSTF Shortest Seek Time First
STBR Segment-table Base Register
STLR Segment-table Length Register
TBNV Thiết bị ngoại vi
TCP/IP Transmission Control Protocol/Internet Protocol
TLB Translation Look-aside Buffer (Bộ đệm chuyển hóa địa chỉ)
UDF Universal Disk Format
UDP/IP User Datagram Protocol/Internet Protocol
UFD User File Directory (Thư mục của người dùng)
UEFI Unified Extensible Firmware Interface
ULT User-Level Threads (Luồng mức người dùng)


**Bảng (nhận dạng tự động):**

| Từ viết tắt | Giải thích đầy đủ |
|---|---|
| NVM OPT/MIN OS OS/2 OSMFT PC PCB PDA PID PML4 POSIX PTBR PTE PTLR RAM RMI ROM RPC RR SCB SCAN SJF SMP SP SPOOL SSD SSTF STBR STLR TBNV TCP/IP TLB UDF UDP/IP UFD UEFI ULT | Non-Volatile Memory (Bộ nhớ tĩnh điện) Optimal Page Replacement (Thay thế trang tối ưu) Operating System (Hệ điều hành) Operating System/2 Multiprogramming with a Fixed number of Task Program Counter (Bộ đếm chương trình) / Per- sonal Computer (Máy tính cá nhân) Process Control Block (Khối thông tin tiến trình) Personal Digital Assistant (Máy Trợ lý kỹ thuật số) Process ID (Định danh tiến trình) Page Map Level 4 (bảng trang cấp 4 trong kiến trúc 64-bit) Portable Operating System Interface Page-Table Base Register Page Table Entry Page-Table Length Register Random-Access Memory Remote Method Invocation Read-Only Memory Remote Procedure Call (Gọi thủ tục từ xa) Round Robin Segment Control Block (Bảng quản lý đoạn) (Thuật toán lập lịch đĩa) Shortest Job First Symmetric Multiprocessing (Đa xử lý đối xứng) Stack Pointer (Con trỏ ngăn xếp) Simultaneous Peripheral Operation On-Line Solid State Drive (Ổ đĩa thể rắn) Shortest Seek Time First Segment-table Base Register Segment-table Length Register Thiết bị ngoại vi Transmission Control Protocol/Internet Protocol Translation Look-aside Buffer (Bộđệm chuyển hóa địa chỉ) Universal Disk Format User Datagram Protocol/Internet Protocol User File Directory (Thư mục của người dùng) Unified Extensible Firmware Interface User-Level Threads (Luồng mức người dùng) |


![os-lec-notes trang 7](../assets/os-lec-notes/p0007.webp)


## Trang 8
<a id="p8"></a>

8 Lời nói đầu
Từ viết tắt Giải thích đầy đủ
UNIX (Một hệ điều hành)
V/I bit Valid/Invalid bit (Bit hợp lệ/không hợp lệ)
VLSI Very Large-Scale Integration (Mạch tích hợp cỡ rất lớn)
VXL Vi xử lý
WAN Wide Area Network (Mạng diện rộng)
Y2K Year 2000 (Sự cố năm 2000)


**Bảng (nhận dạng tự động):**

| Từ viết tắt | Giải thích đầy đủ |
|---|---|
| UNIX V/I bit VLSI VXL WAN Y2K | (Một hệ điều hành) Valid/Invalid bit (Bit hợp lệ/không hợp lệ) Very Large-Scale Integration (Mạch tích hợp cỡrất lớn) Vi xử lý Wide Area Network (Mạng diện rộng) Year 2000 (Sự cố năm 2000) |


## Trang 9
<a id="p9"></a>

Mục lục
Lời nói đầu . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
Danh mục các từ viết tắt . . . . . . . . . . . . . . . . . . . . . . . . . 5
Mục lục . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
1 Tổng quan về hệ điều hành 13
1.0.1 Cấu trúc phân lớp của hệ thống tính toán . . . . . . . . . . . 14
1.0.2 Chức năng Hệ điều hành . . . . . . . . . . . . . . . . . . . . 14
1.1 Lịch sử phát triển Hệ điều hành . . . . . . . . . . . . . . . . . . . . . 16
1.1.1 Lịch sử phát triển của máy tính điện tử . . . . . . . . . . . . 16
1.1.2 Lịch sử phát triển Hệ điều hành . . . . . . . . . . . . . . . . 17
1.2 Các khái niệm trong hệ điều hành . . . . . . . . . . . . . . . . . . . 19
1.2.1 Tiến trình (Process) . . . . . . . . . . . . . . . . . . . . . . . 19
1.2.2 Luồng (Thread) . . . . . . . . . . . . . . . . . . . . . . . . . 20
1.2.3 Tài nguyên hệ thống . . . . . . . . . . . . . . . . . . . . . . . 21
1.2.4 Bộ xử lý lệnh - Shell . . . . . . . . . . . . . . . . . . . . . . . 23
1.2.5 Lời gọi hệ thống (System calls) . . . . . . . . . . . . . . . . . 24
1.3 Định nghĩa và phân loại Hệ điều hành . . . . . . . . . . . . . . . . . 26
1.3.1 Định nghĩa . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
1.3.2 Phân loại Hệ điều hành . . . . . . . . . . . . . . . . . . . . . 27
1.4 Các tính chất cơ bản của Hệ điều hành . . . . . . . . . . . . . . . . 29
1.5 Cấu trúc hệ điều hành . . . . . . . . . . . . . . . . . . . . . . . . . . 30
1.5.1 Thành phần của hệ thống . . . . . . . . . . . . . . . . . . . . 30
1.5.2 Dịch vụ Hệ điều Hành . . . . . . . . . . . . . . . . . . . . . . 33
1.5.3 Lời gọi hệ thống . . . . . . . . . . . . . . . . . . . . . . . . . 34


## Trang 10
<a id="p10"></a>

10 MỤC LỤC
1.5.4 Các cấu trúc hệ thống . . . . . . . . . . . . . . . . . . . . . . 35
1.6 Vấn đề xây dựng Hệ điều hành . . . . . . . . . . . . . . . . . . . . . 36
Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
2 Quản lí tiến trình 41
2.1 Tiến trình (Processes) . . . . . . . . . . . . . . . . . . . . . . . . . . 41
2.1.1 Khái niệm tiến trình . . . . . . . . . . . . . . . . . . . . . . . 42
2.1.2 Điều phối tiến trình (Process Scheduling) . . . . . . . . . . . 43
2.1.3 Thao tác trên tiến trình . . . . . . . . . . . . . . . . . . . . . 45
2.1.4 Hợp tác tiến trình (Process Cooperation) . . . . . . . . . . . 47
2.1.5 Truyền thông liên tiến trình (Interprocess Communication -
IPC) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 49
2.2 Luồng thực thi . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 52
2.2.1 Giới thiệu về Luồng . . . . . . . . . . . . . . . . . . . . . . . 52
2.2.2 Mô hình đa luồng . . . . . . . . . . . . . . . . . . . . . . . . 54
2.2.3 Cài đặt luồng với Windows) . . . . . . . . . . . . . . . . . . . 56
2.2.4 Vấn đề đa luồng (Multithreading Issues) . . . . . . . . . . . . 57
2.3 Điều phối CPU (CPU Scheduling) . . . . . . . . . . . . . . . . . . . 58
2.3.1 Các tiêu chuẩn đánh giá) . . . . . . . . . . . . . . . . . . . . 58
2.3.2 Các thuật toán điều phối) . . . . . . . . . . . . . . . . . . . . 59
2.3.3 Điều phối đa vi xử lý) . . . . . . . . . . . . . . . . . . . . . . 60
Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 61
3 Tài nguyên găng và điều độ tiến trình 65
3.1 Khái niệm tài nguyên găng . . . . . . . . . . . . . . . . . . . . . . . 65
3.1.1 Định nghĩa . . . . . . . . . . . . . . . . . . . . . . . . . . . . 65
3.1.2 Điều kiện cạnh tranh (Race Condition) . . . . . . . . . . . . 66
3.1.3 Đoạn găng (Critical Section) . . . . . . . . . . . . . . . . . . 67
3.1.4 Yêu cầu của chương trình điều độ (Solution to Critical-Section
Problem) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 68
3.2 Các công cụ điều độ . . . . . . . . . . . . . . . . . . . . . . . . . . . 68
3.2.1 Phương pháp khóa trong (Software-based Solutions) . . . . . 69
3.2.2 Phương pháp kiểm tra và xác lập (Test and Set, Swap) . . . 70


## Trang 11
<a id="p11"></a>

MỤC LỤC 11
3.2.3 Kỹ thuật đèn báo (Semaphores) . . . . . . . . . . . . . . . . 72
3.2.4 Công cụ điều độ cấp cao (Monitors) . . . . . . . . . . . . . . 74
3.3 Ví dụ về điều độ tiến trình . . . . . . . . . . . . . . . . . . . . . . . 77
3.3.1 Bài toán Người sản xuất - Người tiêu thụ (Producer-Consumer) 77
3.3.2 Bài toán Triết gia ăn tối (Dining Philosophers Problem) . . . 79
3.3.3 Các bài toán khác . . . . . . . . . . . . . . . . . . . . . . . . 82
3.3.4 Ví dụ trong Windows . . . . . . . . . . . . . . . . . . . . . . 84
3.4 Bế tắc (Deadlocks) . . . . . . . . . . . . . . . . . . . . . . . . . . . . 85
3.4.1 Khái niệm bế tắc . . . . . . . . . . . . . . . . . . . . . . . . . 85
3.4.2 Điều kiện xảy ra bế tắc . . . . . . . . . . . . . . . . . . . . . 86
3.4.3 Mô hình hóa hệ thống . . . . . . . . . . . . . . . . . . . . . . 87
3.5 Xử lý bế tắc . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 88
3.5.1 Phòng ngừa bế tắc . . . . . . . . . . . . . . . . . . . . . . . . 88
3.5.2 Dự báo và phòng tránh bế tắc . . . . . . . . . . . . . . . . . 91
3.5.3 Nhận biết và khắc phục bế tắc . . . . . . . . . . . . . . . . . 93
Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 96
4 Quản lý bộ nhớ 101
4.1 Tổng quan . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 101
4.1.1 Các bước xử lý chương trình ứng dụng và liên kết địa chỉ . . 102
4.1.2 Các cấu trúc chương trình . . . . . . . . . . . . . . . . . . . . 105
4.2 Các chiến lược quản lý bộ nhớ . . . . . . . . . . . . . . . . . . . . . 107
4.2.1 Chiến lược phân chương cố định . . . . . . . . . . . . . . . . 108
4.2.2 Chiến lược phân chương động . . . . . . . . . . . . . . . . . . 109
4.2.3 Chiến lược phân đoạn . . . . . . . . . . . . . . . . . . . . . . 111
4.2.4 Chiến lược phân trang . . . . . . . . . . . . . . . . . . . . . . 113
4.2.5 Chiến lược kết hợp phân đoạn-phân trang . . . . . . . . . . . 117
4.3 Bộ nhớ ảo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 118
4.3.1 Giới thiệu về bộ nhớ ảo . . . . . . . . . . . . . . . . . . . . . 118
4.3.2 Các chiến lược đổi trang . . . . . . . . . . . . . . . . . . . . . 120
4.4 Quản lý bộ nhớ trong VXL họ Intel . . . . . . . . . . . . . . . . . . 122
Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 124


## Trang 12
<a id="p12"></a>

12 MỤC LỤC
5 Quản lý hệ thống file 125
5.1 Các khái niệm cơ bản . . . . . . . . . . . . . . . . . . . . . . . . . . 125
5.1.1 Khái niệm file . . . . . . . . . . . . . . . . . . . . . . . . . . . 126
5.1.2 Cấu trúc thư mục . . . . . . . . . . . . . . . . . . . . . . . . 131
5.2 Cài đặt hệ thống file . . . . . . . . . . . . . . . . . . . . . . . . . . . 134
5.2.1 Cài đặt thư mục . . . . . . . . . . . . . . . . . . . . . . . . . 134
5.2.2 Các phương pháp phân phối vùng lưu trữ . . . . . . . . . . . 135
5.2.3 Quản lý vùng lưu trữ tự do . . . . . . . . . . . . . . . . . . . 137
5.3 Tổ chức thông tin trên đĩa từ . . . . . . . . . . . . . . . . . . . . . . 138
5.3.1 Cấu trúc vật lý của đĩa . . . . . . . . . . . . . . . . . . . . . 139
5.3.2 Cấu trúc logic của đĩa . . . . . . . . . . . . . . . . . . . . . . 140
5.4 Một số hệ thống tập tin thông dụng . . . . . . . . . . . . . . . . . . 141
5.4.1 Hệ thống FAT (File Allocation Table) . . . . . . . . . . . . . 141
5.4.2 Hệ thống NTFS (New Technology File System) . . . . . . . . 144
5.4.3 Hệ thống EXT (Extended File System) . . . . . . . . . . . . 144
Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 145
6 Quản lý vào ra 150
6.1 Nguyên tắc phân cấp trong tổ chức quản lý vào ra . . . . . . . . . . 150
6.1.1 Giới thiệu thiết bị vào ra . . . . . . . . . . . . . . . . . . . . 150
6.1.2 Ngắt và xử lý ngắt . . . . . . . . . . . . . . . . . . . . . . . . 154
6.2 Dịch vụ vào ra của hệ thống . . . . . . . . . . . . . . . . . . . . . . . 157
6.2.1 Kỹ thuật vùng đệm (Buffering) . . . . . . . . . . . . . . . . . 157
6.2.2 Quản lý lỗi vào ra (I/O Error Management) . . . . . . . . . . 159
6.2.3 Kỹ thuật Spooling (Simultaneous Peripheral Operation On-
Line) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 161
6.3 Lập lịch vào ra đĩa (Disk Scheduling) . . . . . . . . . . . . . . . . . . 162
6.3.1 Cấu trúc đĩa từ . . . . . . . . . . . . . . . . . . . . . . . . . . 163
6.3.2 Điều phối truy nhập đĩa (Disk Scheduling) . . . . . . . . . . 165
Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 169


## Trang 13
<a id="p13"></a>

Chương 1
Tổng quan về hệ điều hành
1.1 Lịch sử phát triển Hệ điều hành . . . . . . . . . . . . . . 16
1.2 Các khái niệm trong hệ điều hành . . . . . . . . . . . . . 19
1.3 Định nghĩa và phân loại Hệ điều hành . . . . . . . . . . . 26
1.4 Các tính chất cơ bản của Hệ điều hành . . . . . . . . . . 29
1.5 Cấu trúc hệ điều hành . . . . . . . . . . . . . . . . . . . . 30
1.6 Vấn đề xây dựng Hệ điều hành . . . . . . . . . . . . . . . 36
Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
1. Khái niệm Hệ điều hành
Hệ điều hành (Operating System - OS) là phần mềm thiết yếu, đóng vai trò trung gian giữa người dùng máy tính và phần cứng máy tính. Nhiệm vụ chính của hệ điều hành là cung cấp một môi trường để người dùng có thể thực thi các chương trình một cách thuận tiện và hiệu quả. Hệ điều hành thực hiện quản lý và điều khiển phần cứng máy tính, đồng thời cung cấp nền tảng cơ sở cho các chương trình ứng dụng. Hệ điều hành được triển khai thực hiện nhiệm vụ trên rất nhiều môi trường máy tính đa dạng, từ các thiết bị nhúng trong ô tô và thiết bị thông minh kết nối mạng - Internet of Things (IoT), điện thoại thông minh, máy tính cá nhân, máy tính doanh nghiệp, cho đến các môi trường điện toán đám mây phức tạp.


## Trang 14
<a id="p14"></a>

14 Tổng quan về hệ điều hành
1.0.1 Cấu trúc phân lớp của hệ thống tính toán
Một hệ thống máy tính được cấu tạo từ nhiều thành phần phối hợp hoạt động, thường được tổ chức theo một cấu trúc phân lớp. Các thành phần chính bao gồm:
- Phần cứng: Đây là nền tảng vật lý của hệ thống, cung cấp các tài nguyên tính toán cơ bản. Bao gồm bộ xử lý trung tâm (CPU), bộ nhớ chính (main memory), và các thiết bị vào ra (I/O devices) như bàn phím, chuột, màn hình, ổ đĩa, card mạng. Các thành phần này được liên kết với nhau thông qua một hệ thống bus chung, cho phép CPU truy cập và điều khiển bộ nhớ cũng như các thiết bị I/O.
- Hệ điều hành: Là lớp phần mềm hệ thống kiểm soát và phối hợp việc sử dụng phần cứng giữa các chương trình ứng dụng khác nhau và nhiều người sử dụng khác nhau. Nó đảm bảo các tài nguyên được phân bổ công bằng và hiệu quả.
- Chương trình ứng dụng: Đây là các chương trình được thiết kế để giải quyết các yêu cầu cụ thể của người sử dụng. Ví dụ bao gồm các chương trình dịch, hệ cơ sở dữ liệu, các ứng dụng văn phòng, trình duyệt web, và trò chơi.
Các chương trình này sử dụng tài nguyên của máy tính thông qua các dịch vụ mà hệ điều hành cung cấp.
- Người dùng: Là những thực thể tương tác với hệ thống máy tính. Người dùng có thể là con người, các máy móc khác, hoặc các hệ thống máy tính khác. Người dùng giao tiếp với chương trình ứng dụng, và chương trình ứng dụng sau đó tương tác với hệ điều hành.
Mục tiêu cốt lõi của hệ điều hành là nằm ở vị trí trung tâm, giữa phần cứng và các chương trình ứng dụng. Nó tạo ra một môi trường thuận lợi, dễ sử dụng hơn và hiệu quả hơn để người dùng có thể chạy các ứng dụng. Đồng thời, hệ điều hành cũng có nhiệm vụ chuẩn hóa giao diện tương tác giữa người dùng và các hệ thống phần cứng đa dạng, tối ưu hóa việc sử dụng tài nguyên phần cứng, và khai thác tối đa hiệu suất của chúng.
1.0.2 Chức năng Hệ điều hành
Hệ điều hành thực hiện nhiều chức năng quan trọng có thể được phân loại thành hai nhóm chính: Giả lập một máy tính ảo và Quản lý tài nguyên của hệ thống.


## Trang 15
<a id="p15"></a>

15
- Giả lập một máy tính ảo: Một trong những chức năng chính của hệ điều hành là cung cấp một lớp trừu tượng, ẩn giấu sự phức tạp của phần cứng vật lý. Điều này giúp người lập trình dễ dàng hơn trong việc phát triển ứng dụng, vì họ không cần phải làm việc trực tiếp với các dãy nhị phân hay các chi tiết kỹ thuật cấp thấp của phần cứng. Hệ điều hành tạo ra ảo giác rằng mỗi tiến trình đang chạy trên một "máy ảo" độc lập, sở hữu toàn bộ bộ nhớ, thời gian
CPU và các thiết bị. Giao tiếp với các thiết bị I/O cũng trở nên đơn giản hơn rất nhiều so với việc tương tác trực tiếp với phần cứng thô (ví dụ, việc sử dụng cạc mạng chuẩn Ethernet để trao đổi dữ liệu một cách tin cậy và thông qua giao thức TCP/IP).
Hơn nữa, hệ điều hành có thể mở rộng các tính năng của hệ thống, cung cấp các đặc trưng mong muốn như bộ nhớ ảo (cho phép chương trình sử dụng nhiều bộ nhớ hơn lượng vật lý có sẵn) hoặc máy in ảo (trừu tượng hóa quá trình in ấn). Các tiến trình cũng được cách ly lẫn nhau, đảm bảo rằng một lỗi trong một chương trình không thể làm hỏng toàn bộ hệ thống. Khái niệm máy ảo này đặc biệt hữu ích cho việc phát triển và kiểm thử hệ điều hành, cho phép giới hạn các lỗi trong môi trường ảo mà không ảnh hưởng đến hệ thống chính.
- Quản lý tài nguyên của hệ thống:
Hệ điều hành đóng vai trò là một trình quản lý tài nguyên (resource allocator) trung tâm của hệ thống. Các tài nguyên hệ thống bao gồm vi xử lý (CPU), bộ nhớ, thiết bị vào ra (ổ đĩa, bàn phím, màn hình), và các file dữ liệu. Các chương trình ứng dụng cần những tài nguyên này để thực hiện công việc của mình. Các yêu cầu tài nguyên có thể là về mặt thời gian (ví dụ, thời gian sử dụng CPU) hoặc không gian (ví dụ, dung lượng bộ nhớ).
Hệ điều hành phải quản lý các tài nguyên này một cách hiệu quả nhất để tối ưu hóa hoạt động của máy tính. Điều này bao gồm việc phân phối tài nguyên cho các chương trình khi cần thiết, giải quyết các tranh chấp tài nguyên (khi nhiều chương trình cùng muốn sử dụng một tài nguyên), và quyết định thứ tự cấp phát tài nguyên cho các yêu cầu khác nhau. Ví dụ, trong một hệ thống đa chương trình, hệ điều hành sẽ phải quản lý bộ nhớ một cách cẩn thận để nhiều chương trình có thể chạy cùng lúc mà vẫn tránh được việc truy cập bộ nhớ bất hợp lệ, đồng thời đảm bảo tính toàn vẹn của dữ liệu khi chúng cùng chia sẻ một vùng nhớ hoặc một tập tin.


## Trang 16
<a id="p16"></a>

16 Tổng quan về hệ điều hành
1.1 Lịch sử phát triển Hệ điều hành
Lịch sử phát triển của hệ điều hành không thể tách rời khỏi sự tiến bộ vượt bậc của máy tính điện tử. Mỗi giai đoạn phát triển của phần cứng đều kéo theo những thay đổi và cải tiến đáng kể trong thiết kế và chức năng của hệ điều hành.
1.1.1 Lịch sử phát triển của máy tính điện tử
Sự ra đời và tiến hóa của hệ điều hành song hành với các cột mốc quan trọng trong lịch sử máy tính:
- 1936: Các nhà khoa học như Alan Turing và Alonzo Church đã đặt nền móng lý thuyết cho ngành khoa học máy tính với mô hình tính toán hình thức và chứng minh sự tồn tại của máy tính vạn năng (Máy Turing).
- 1941: Konrad Zuse tại Đức đã xây dựng máy tính Rơle, một máy tính nhị phân có thể lập trình được dựa trên công nghệ cơ điện.
- 1946: Máy ENIAC, dựa trên công nghệ đèn điện tử chân không, ra đời. Mặc dù có tốc độ nhanh hơn, nhưng độ tin cậy của nó thấp hơn máy Rơle. Trong giai đoạn này, sơ đồ kiến trúc Von Neumann, một mô hình thiết kế máy tính vẫn được sử dụng rộng rãi cho đến ngày nay, cũng được phát minh.
- 1950-1958: Thế hệ máy tính sử dụng đèn điện tử được thu nhỏ, đánh dấu bước đầu trong việc giảm kích thước và tăng hiệu suất.
- 1959-1963: Máy tính chuyển sang sử dụng công nghệ chất bán dẫn (transis- tor), mang lại sự tăng tốc độ xử lý và độ tin cậy đáng kể.
- 1964-1974: Mạch tích hợp (Integrated Circuit - IC) bắt đầu thay thế các chất bán dẫn riêng lẻ, cho phép tích hợp hàng nghìn transistor trên một con chip.
- 1974-1990: Sự xuất hiện của mạch tích hợp cỡ lớn (Large-Scale Integration -
LSI). Kỹ thuật này cho phép sản xuất toàn bộ CPU, bộ nhớ chính, hoặc các thiết bị tương tự trên một mạch tích hợp duy nhất. Điều này dẫn đến sự ra đời của các máy tính rẻ hơn và sự phát triển của các bộ xử lý song song với nhiều CPU.
- 1990-nay: Công nghệ mạch tích hợp cỡ rất lớn (Very Large-Scale Integration
- VLSI) và mạch tích hợp thông minh tiếp tục phát triển, cho phép tích hợp hàng tỷ transistor lên một con chip, tạo ra các bộ xử lý mạnh mẽ và phức tạp hơn, thúc đẩy sự ra đời của các hệ thống đa nhân và siêu máy tính.


## Trang 17
<a id="p17"></a>

1.1 Lịch sử phát triển Hệ điều hành 17
1.1.2 Lịch sử phát triển Hệ điều hành
Lịch sử phát triển của hệ điều hành phản ánh rõ nét sự thay đổi trong công nghệ phần cứng và nhu cầu sử dụng máy tính qua các thời kỳ:
- 1948-1970: Phần cứng đắt, nhân công rẻ Trong giai đoạn này, máy tính cực kỳ đắt đỏ, thường có giá lên tới hàng triệu USD, được coi là tài sản quốc gia và chủ yếu được sử dụng trong quân sự và nghiên cứu khoa học. Do đó, việc tối ưu hóa để sử dụng hiệu quả phần cứng là ưu tiên hàng đầu. Người dùng không có sự tương tác trực tiếp với máy tính; mỗi người dùng được cấp quyền sử dụng máy tại một thời điểm cố định. Việc lập trình và gỡ lỗi rất khó khăn, dẫn đến lãng phí đáng kể thời gian máy.
Giải pháp ban đầu: Kỹ thuật xử lý theo lô (batch processing) ra đời.
Người lập trình sẽ đưa chương trình dưới dạng thẻ đục lỗ hoặc băng từ cho một thao tác viên chuyên nghiệp. Thao tác viên này sẽ thu thập nhiều chương trình lại thành một "lô" (batch) và nạp chúng vào máy tính để thực hiện tuần tự. Phương pháp này giúp giảm thời gian chết giữa các công việc, nhưng vẫn tồn tại một số vấn đề. Khi máy tính trở nên nhanh hơn, thiết bị đọc bìa đục lỗ chậm đã tạo ra hiện tượng thắt nút cổ chai trong thao tác vào/ra, khiến
CPU phải chờ đợi I/O.
Để khắc phục, các thiết bị đọc bìa được thay thế bằng băng từ, và các thiết bị ngoại vi được thiết kế để có thể truy cập bộ nhớ trực tiếp (DMA -
Direct Memory Access) và sử dụng cơ chế ngắt (interrupt). Điều này cho phép CPU yêu cầu thiết bị I/O thực hiện công việc và sau đó tiếp tục thực hiện các tác vụ khác mà không cần chờ đợi. Khi thiết bị I/O hoàn thành, nó sẽ gửi một tín hiệu ngắt đến CPU. Cơ chế này cho phép các hoạt động tính toán và I/O có thể chồng lấp thời gian với nhau, nâng cao hiệu suất sử dụng CPU. Với bộ nhớ lớn hơn và rẻ hơn, các hệ điều hành bắt đầu hỗ trợ đa chương trình (multiprogramming), cho phép một vài chương trình được nạp vào bộ nhớ và thực hiện đồng thời, tận dụng tối đa thời gian CPU và các thiết bị I/O. Tuy nhiên, điều này đòi hỏi cơ chế bảo vệ bộ nhớ để ngăn chặn một chương trình gây lỗi ảnh hưởng đến toàn bộ hệ thống.
- 1970-1985: Phần cứng rẻ, nhân công đắt Trong giai đoạn này, giá máy tính giảm xuống đáng kể (khoảng 10.000 USD), mở rộng phạm vi sử dụng cho nhiều loại công việc. Công nghệ hệ điều hành bắt đầu ổn định. Sự xuất hiện của các thiết bị đầu cuối giá rẻ (khoảng 1.000 USD) cho phép nhiều người dùng cùng tương tác với hệ thống tại một thời điểm. Do tốc độ xử lý của


## Trang 18
<a id="p18"></a>

18 Tổng quan về hệ điều hành
máy tính nhanh hơn rất nhiều so với tốc độ gõ phím của con người, hệ điều hành phát triển theo hướng phân chia thời gian (time-sharing). Kỹ thuật này phân chia thời gian CPU thành các "lát" nhỏ và cấp phát cho từng người dùng, tạo cảm giác như mỗi người dùng đang có toàn bộ máy tính cho riêng mình, giúp khai thác hệ thống hiệu quả và cải thiện thời gian đáp ứng. Sự ra đời của mạng máy tính (như ARPANet năm 1968) cũng thúc đẩy nhu cầu về truyền thông giữa các máy tính và yêu cầu các cơ chế bảo vệ hệ thống chống lại các cuộc tấn công.
- 1981-nay: Phần cứng rất rẻ, nhân công rất đắt Với giá máy tính cá nhân
(PC) chỉ khoảng 1.000 USD, chúng trở thành thiết bị phổ biến và cần thiết cho mỗi cá nhân. Điều này dẫn đến sự ra đời của các hệ điều hành chuyên biệt cho máy tính cá nhân. Ban đầu, do tài nguyên phần cứng còn hạn chế (ví dụ, vào những năm 1980), các hệ điều hành này thường chỉ chạy một chương trình tại một thời điểm (như MS-DOS). Tuy nhiên, khi máy tính cá nhân ngày càng mạnh mẽ hơn, các hệ điều hành cũng phải đối mặt với những vấn đề phức tạp như đa nhiệm, bảo vệ bộ nhớ (ví dụ như Windows XP). Giao diện người dùng đồ họa (GUI) nhanh chóng trở thành tiêu chuẩn (như Mac OS và Windows), thay thế giao diện dòng lệnh truyền thống để mang lại trải nghiệm người dùng thân thiện hơn.
- 1981-nay: Các hệ thống phân tán Sự phát triển của mạng cục bộ (LAN) và sau đó là Internet đã thúc đẩy sự ra đời của hệ điều hành mạng và hệ điều hành phân tán. Các máy tính trong một mạng có thể chia sẻ tài nguyên như máy in, máy chủ file (file servers) theo mô hình Client/Server. Internet cung cấp các dịch vụ tính toán và lưu trữ toàn cầu. Một hệ thống phân tán bao gồm một tập hợp các hệ thống máy tính vật lý riêng biệt, có thể không đồng nhất (ví dụ, máy cá nhân, máy trạm, máy mini), được kết nối mạng. Mỗi bộ xử lý trong hệ thống này có bộ nhớ cục bộ riêng và trao đổi thông tin với nhau thông qua các đường truyền thông sử dụng các giao thức nhất định (ví dụ: FTP, HTTP). Hệ thống phân tán mang lại nhiều lợi ích như tăng tốc độ tính toán (bằng cách chia nhỏ công việc), tăng khả năng sẵn sàng của dữ liệu, và tăng độ tin cậy của hệ thống.
- 1995-nay: Các thiết bị di động Thế kỷ 21 chứng kiến sự bùng nổ của các thiết bị di động như điện thoại thông minh, máy tính xách tay (laptop), và trợ lý kỹ thuật số cá nhân (PDA). Các thiết bị này nhỏ gọn, tiện lợi và giá thành phải chăng, dẫn đến việc mỗi người có thể sở hữu nhiều thiết bị máy tính. Mặc dù bị giới hạn về khả năng (tốc độ, bộ nhớ), chúng đã thúc đẩy sự


## Trang 19
<a id="p19"></a>

1.2 Các khái niệm trong hệ điều hành 19 phát triển mạnh mẽ của mạng diện rộng (WAN) và mạng không dây.
Khái niệm hệ thống ngang hàng (peer-to-peer), nơi nhiều thiết bị có cùng vai trò làm việc cùng nhau, cũng trở nên phổ biến. Các thành phần của "hệ điều hành" có thể trải rộng toàn cầu, dẫn đến sự phát triển của khái niệm điện toán đám mây (Cloud operating system), nơi các dịch vụ và tài nguyên được cung cấp qua mạng. Các thiết bị di động cũng tích hợp các tính năng độc đáo như
GPS (Global Positioning System) để xác định vị trí, gia tốc kế (accelerometers) và con quay hồi chuyển (gyroscopes) để phát hiện chuyển động và hướng, mở ra nhiều ứng dụng sáng tạo như điều hướng hay trò chơi tương tác.
Tóm lại, lịch sử phát triển của hệ điều hành là một minh chứng cho mối quan hệ cộng sinh: sự ra đời và tiến hóa của hệ điều hành gắn liền chặt chẽ với sự phát triển của máy tính, và ngược lại, các cải tiến trong hệ điều hành cũng là động lực thúc đẩy sự phát triển tiếp theo của phần cứng máy tính.
1.2 Các khái niệm trong hệ điều hành
Để hiểu sâu hơn về cách hệ điều hành hoạt động, cần nắm vững một số khái niệm cơ bản.
1.2.1 Tiến trình (Process)
Tiến trình (process) là một chương trình đang thực thi. Không giống như chương trình chỉ là một tập tin thụ động chứa các lệnh (chỉ thị lệnh) lưu trữ trên thiết bị lưu trữ. Nói một cách khác, tiến trình là một thực thể chủ động có trạng thái thực hiện. Khi chương trình được kích hoạt, nó sẽ trở thành tiến trình và nó được nạp vào bộ nhớ và bắt đầu được CPU thực hiện.
Một tiến trình không chỉ chứa mã lệnh mà còn chứa toàn bộ môi trường cần thiết để chương trình chạy, bao gồm:
- Vùng mã lệnh (Text section): Chứa mã thực thi của chương trình.
- Vùng dữ liệu (Data section): Chứa các biến toàn cục (global variables) của chương trình, thường được chia thành dữ liệu đã khởi tạo và chưa khởi tạo.
- Ngăn xếp (Stack): Một vùng bộ nhớ động được sử dụng để lưu trữ các biến cục bộ, tham số hàm, địa chỉ trả về của các lời gọi hàm, và con trỏ ngăn xếp.
- Heap: Một vùng bộ nhớ động khác mà chương trình có thể yêu cầu cấp phát và giải phóng trong quá trình thực thi.


## Trang 20
<a id="p20"></a>

20 Tổng quan về hệ điều hành
- Các thanh ghi (Registers): Bao gồm thông tin con trỏ chương trình (pro- gram counter - PC), chỉ định địa chỉ của lệnh tiếp theo sẽ được thực thi, cùng với các thanh ghi CPU khác lưu trữ trạng thái hiện tại của tiến trình.
- Các thông tin cần thiết khác: Như danh sách các thiết bị I/O đã được cấp phát cho tiến trình, danh sách các file đang mở, và các thông tin trạng thái khác cần thiết cho việc quản lý tiến trình.
Trong một hệ thống đa chương trình (multiprogramming), hệ điều hành liên tục chuyển đổi phục vụ các tiến trình, cho phép nhiều chương trình cùng lúc có vẻ như đang chạy song song. Để quản lý việc chuyển đổi và khôi phục trạng thái của tiến trình, hệ điều hành lưu trữ thông tin về từng tiến trình trong một cấu trúc dữ liệu gọi là khối điều khiển tiến trình (Process Control Block - PCB) hoặc một bảng tiến trình (process table). Một tiến trình có thể tự khởi tạo các tiến trình con khác; ví dụ, một Shell của hệ điều hành sẽ kích hoạt một tiến trình mới để thực hiện một lệnh do người dùng nhập vào.
1.2.2 Luồng (Thread)
Trong khi tiến trình đại diện cho một chương trình đang thực thi, luồng
(thread) là một chuỗi lệnh được thực hiện bên trong tiến trình. Mô hình tiến trình truyền thống giả định mỗi tiến trình chỉ có một luồng điều khiển duy nhất.
Tuy nhiên, hầu hết các hệ điều hành hiện đại đã mở rộng khái niệm tiến trình để cho phép một tiến trình có nhiều luồng thực thi đồng thời. Điều này có nghĩa là một tiến trình có thể thực hiện nhiều tác vụ cùng một lúc.
Luồng chia sẻ các phần như mã thực thi (text section) và dữ liệu toàn cục (data section, heap) với các luồng khác trong cùng một tiến trình. Tuy nhiên, mỗi luồng có các thành phần riêng biệt, bao gồm:
- Con trỏ lệnh (program counter) riêng để theo dõi lệnh tiếp theo của luồng tương ứng.
- Ngăn xếp (stack) riêng để lưu trữ các biến cục bộ và lịch sử lời gọi hàm của nó.
- Tập thanh ghi (register set) riêng để lưu trữ trạng thái CPU.
Sự phân biệt giữa tiến trình và luồng còn được gọi là:


## Trang 21
<a id="p21"></a>

1.2 Các khái niệm trong hệ điều hành 21
- Tiến trình đơn luồng (Single-threaded process) thường được gọi là tiến trình nặng (Heavyweight Process), trong đó tất cả mã thực thi trên một luồng duy nhất.
- Tiến trình đa luồng (Multithreaded process) chứa nhiều luồng và thường được gọi là tiến trình nhẹ (Lightweight Process), các công việc của tiến trình được thực hiện trên nhiều luồng khác nhau.
Mô hình đa luồng (multi-threading) mang lại hiệu quả cao khi các luồng có thể hoạt động song song, chia sẻ biến toàn cục của tiến trình. Điều này đặc biệt có lợi trên các hệ thống đa nhân (multicore systems), nơi mỗi luồng có thể chạy trên một nhân CPU riêng biệt, nâng cao đáng kể hiệu suất thực thi của ứng dụng.
1.2.3 Tài nguyên hệ thống
Tài nguyên hệ thống là tất cả các thành phần vật lý và logic mà một tiến trình cần để thực hiện công việc. Chúng có thể được phân loại theo hai khía cạnh chính:
- Không gian (Space): Liên quan đến khả năng lưu trữ thông tin, ví dụ như dung lượng bộ nhớ hoặc không gian đĩa.
- Thời gian (Time): Liên quan đến khả năng thực hiện các hoạt động, ví dụ như thời gian sử dụng CPU hoặc thời gian truy xuất dữ liệu.
Các loại tài nguyên hệ thống cơ bản bao gồm:
- Bộ nhớ (Memory): Là vùng lưu trữ vật lý chứa dữ liệu và mã lệnh. CPU chỉ có thể tải lệnh và dữ liệu từ bộ nhớ để chạy chương trình. Bộ nhớ được đặc trưng bởi dung lượng và thời gian truy cập (truy cập trực tiếp, truy cập tuần tự). Các máy tính hiện đại sử dụng nhiều cấp bộ nhớ:
- Bộ nhớ chính (Main memory): Thường là RAM (Random-Access
Memory), là bộ nhớ tốc độ cao mà CPU có thể truy cập trực tiếp. RAM là bộ nhớ khả biến (volatile), nghĩa là dữ liệu sẽ bị mất khi mất điện.
- Bộ nhớ đệm (Cache): Là các vùng bộ nhớ nhỏ, tốc độ cực nhanh nằm gần CPU (như L1, L2, L3 cache) dùng để lưu trữ dữ liệu và lệnh thường xuyên được sử dụng, giúp giảm thời gian truy cập bộ nhớ chính.
- Bộ nhớ ngoài (Secondary storage): Các thiết bị lưu trữ không khả biến, như đĩa cứng, ổ đĩa thể rắn (SSD), dùng để lưu trữ dữ liệu và chương


## Trang 22
<a id="p22"></a>

22 Tổng quan về hệ điều hành
trình lâu dài. Các chương trình thường nằm trên bộ nhớ ngoài và được nạp vào bộ nhớ chính khi cần thực thi.
- Firmware (EEPROM/ROM): Bộ nhớ không khả biến, được sử dụng để lưu trữ các chương trình tĩnh, ít thay đổi như chương trình khởi động của máy tính.
Tất cả các dạng bộ nhớ cung cấp một mảng các byte, mỗi byte có một địa chỉ riêng. Các thao tác cơ bản là ‘load‘ (di chuyển byte/word từ bộ nhớ vào thanh ghi CPU) và ‘store‘ (di chuyển nội dung thanh ghi vào bộ nhớ).
- Bộ xử lý (Processor - VXL / CPU): Là thành phần quan trọng nhất của hệ thống, thực hiện các lệnh ở mức câu lệnh. Trong các hệ thống nhiều VXL
(multiprocessor systems), thời gian của từng VXL được quản lý và phân phối độc lập để tối ưu hóa hiệu suất.
- Thiết bị ngoại vi (Peripheral devices): Các thiết bị vào ra dùng để tiếp nhận thông tin từ người dùng hoặc môi trường (ví dụ: bàn phím, chuột, micro, camera, cảm biến) và xuất thông tin ra (ví dụ: màn hình, máy in, loa).
Phân loại khả năng sử dụng chung của tài nguyên: Tùy thuộc vào bản chất, tài nguyên có thể được chia sẻ hoặc không:
- Tài nguyên dùng chung được: Tại một thời điểm, tài nguyên này có thể được cấp phát và sử dụng bởi nhiều tiến trình khác nhau đồng thời. Ví dụ: Bộ nhớ chính.
- Tài nguyên không dùng chung được nhưng phân chia được: Tài nguyên này không thể dùng chung cùng lúc, nhưng có thể được thu hồi và cấp phát cho tiến trình khác theo nguyên tắc lần lượt. Ví dụ: Bộ xử lý (CPU) được chia sẻ thời gian giữa các tiến trình.
- Tài nguyên không dùng chung được và không phân chia được: Tại một thời điểm, tài nguyên này chỉ có thể cấp phát cho một tiến trình duy nhất và không thể bị thu hồi khi đang sử dụng. Ví dụ: Máy in.
Tài nguyên ảo (Virtual Resources): Đây là các tài nguyên được hệ điều hành cung cấp cho chương trình người sử dụng dưới dạng đã được biến đổi hoặc trừu tượng hóa. Chúng không phải là tài nguyên vật lý thực tế mà là sự biểu diễn logic được quản lý bởi hệ điều hành. Tài nguyên ảo chỉ xuất hiện khi hệ thống cần tới nó hoặc khi hệ thống tạo ra nó, và tự động mất đi khi tiến trình gắn với nó kết thúc. Ví dụ điển hình là bộ nhớ ảo (virtual memory) và máy in ảo (virtual printer).


## Trang 23
<a id="p23"></a>

1.2 Các khái niệm trong hệ điều hành 23
1.2.4 Bộ xử lý lệnh - Shell
Bộ xử lý lệnh (Command Interpreter), thường được gọi là Shell trên các hệ thống như UNIX và Linux, là một tiến trình đặc biệt đóng vai trò giao tiếp chính giữa người dùng và hệ điều hành. Nó là cầu nối để người dùng ra lệnh cho hệ thống.
Nhiệm vụ của Shell bao gồm:
- Nhận lệnh của người sử dụng: Thu thập các lệnh được nhập vào từ giao diện.
- Phân tích lệnh: Diễn giải cú pháp và ý nghĩa của các lệnh.
- Phát sinh tiến trình mới: Kích hoạt một hoặc nhiều tiến trình để thực hiện các yêu cầu của lệnh.
Shell có thể nhận lệnh thông qua các loại giao diện khác nhau:
- Giao diện dòng lệnh (Command-Line Interface - CLI): Người dùng nhập lệnh dưới dạng văn bản. Đây là một giao diện hiệu quả cho các quản trị viên hệ thống và người dùng có kinh nghiệm, cho phép truy cập nhanh hơn vào các chức năng hệ thống. Ví dụ, trên các hệ thống UNIX và Linux, người dùng có thể chọn giữa nhiều loại shell khác nhau như C shell, Bourne-Again shell (bash), Korn shell. CLI cũng hỗ trợ các tập lệnh shell (shell scripts) để tự động hóa các tác vụ lặp lại. Đối với các lệnh thực thi thông qua chương trình hệ thống (ví dụ: ‘rm file.txt‘ trong UNIX), Shell chỉ cần xác định tệp chương trình ‘rm‘, nạp vào bộ nhớ và thực thi với tham số ‘file.txt‘.
- Giao diện người dùng đồ họa (Graphical User Interface - GUI): Giao diện thân thiện hơn, sử dụng chuột và các biểu tượng, cửa sổ, menu. Người dùng tương tác bằng cách nhấp chuột, kéo thả trên màn hình. Ví dụ: Windows, macOS.
- Giao diện cảm ứng (Touch-Screen Interface): Phổ biến trên các thiết bị di động (smartphone, tablet), nơi người dùng tương tác bằng cách chạm, vuốt, cử chỉ trên màn hình cảm ứng (ví dụ: Apple iPhone với giao diện Springboard).
Trong môi trường đơn nhiệm (ví dụ: MS-DOS), Shell sẽ chờ cho đến khi tiến trình hiện tại kết thúc mới có thể nhận lệnh mới. Ngược lại, trong môi trường đa nhiệm
(ví dụ: UNIX, Windows XP), sau khi khởi tạo và đưa tiến trình mới vào hoạt động,
Shell có thể nhận lệnh mới và chạy các tiến trình khác một cách đồng thời, nâng cao năng suất làm việc.


## Trang 24
<a id="p24"></a>

24 Tổng quan về hệ điều hành
1.2.5 Lời gọi hệ thống (System calls)
Lời gọi hệ thống là một giao diện lập trình quan trọng, cung cấp cách thức để các chương trình của người sử dụng yêu cầu các dịch vụ trực tiếp từ hệ điều hành.
Các chương trình ứng dụng không thể truy cập trực tiếp phần cứng hoặc các tài nguyên hệ thống đặc quyền; thay vào đó, chúng phải thông qua lời gọi hệ thống để thực hiện các thao tác như tạo, xóa, và sử dụng các đối tượng phần mềm khác nhau mà hệ điều hành quản lý. Mỗi lời gọi hệ thống thường được ánh xạ tới một hoặc nhiều chương trình con trong thư viện chuẩn của hệ thống.
Lời gọi hệ thống có thể được thực hiện dưới nhiều dạng khác nhau:
- Các câu lệnh đặc biệt trong các ngôn ngữ lập trình cấp thấp (ví dụ: hợp ngữ).
- Lệnh gọi ngắt trong hợp ngữ (ví dụ: lệnh ‘Int‘ trên kiến trúc x86) để chuyển quyền điều khiển sang kernel của hệ điều hành.
- Thủ tục gọi hàm API (Application Programming Interface) trong các thư viện lập trình cấp cao (ví dụ: ‘CreateProcess()‘, ‘ExitWindowsEx()‘ trong Win- dows API, hoặc các hàm trong thư viện POSIX như ‘fork()‘, ‘exec()‘, ‘read()‘,
‘write()‘). Các hàm API này thường là lớp bao bọc (wrapper) cho các lời gọi hệ thống thực tế.
Khi một lời gọi hệ thống được thực hiện, các tham số cần thiết cho dịch vụ và kết quả trả về thường được truyền qua các vùng nhớ đặc biệt hoặc thông qua các thanh ghi của CPU. Để truyền nhiều tham số, phương pháp sử dụng một khối bộ nhớ hoặc ngăn xếp để lưu trữ các tham số là phổ biến, vì nó không giới hạn số lượng hoặc độ dài của các tham số.
Các loại lời gọi hệ thống phổ biến được phân loại theo chức năng chính mà chúng thực hiện:
- Quản lý tiến trình (Process Control): Bao gồm các thao tác cơ bản trên tiến trình như:
- ‘create process()‘: Khởi tạo một tiến trình mới.
- ‘terminate process()‘, ‘exit()‘: Hủy bỏ một tiến trình.
- ‘exec()‘: Tải một chương trình mới vào tiến trình hiện tại và thực thi.
- ‘wait()‘: Chờ một tiến trình con kết thúc.
- ‘get process attributes()‘, ‘set process attributes()‘: Lấy hoặc thiết lập các thuộc tính của tiến trình (ví dụ: độ ưu tiên, thời gian thực thi tối đa).


## Trang 25
<a id="p25"></a>

1.2 Các khái niệm trong hệ điều hành 25
- Quản lý bộ nhớ (Memory Management): Liên quan đến việc cấp phát và giải phóng các vùng bộ nhớ cho các tiến trình.
- Quản lý tập tin (File Management): Cung cấp các chức năng để thao tác với tệp và thư mục:
- ‘create()‘, ‘delete()‘: Tạo mới hoặc xóa tệp/thư mục.
- ‘open()‘, ‘close()‘: Mở hoặc đóng một tệp.
- ‘read()‘, ‘write()‘: Đọc hoặc ghi dữ liệu vào tệp.
- ‘reposition()‘: Thay đổi vị trí con trỏ đọc/ghi trong tệp.
- ‘truncate()‘: Xóa nội dung của tệp nhưng giữ lại các thuộc tính.
- Quản lý thiết bị vào ra (Device Management): Thực hiện các thao tác trao đổi dữ liệu với các thiết bị I/O, bao gồm yêu cầu, đọc/ghi/định vị lại và giải phóng các thiết bị. Đối với các thiết bị khối (block devices) như ổ đĩa, các lời gọi như ‘read()‘, ‘write()‘, ‘seek()‘ là phổ biến.
- Trao đổi thông tin với hệ thống (Information Maintenance): Các lời gọi này dùng để truyền thông tin giữa chương trình người dùng và hệ điều hành, ví dụ:
- ‘time()‘, ‘date()‘: Lấy hoặc đặt ngày giờ hệ thống.
- ‘get hostid()‘, ‘get processid()‘: Lấy thông tin định danh của hệ thống hoặc tiến trình.
- ‘dump()‘: Hỗ trợ gỡ lỗi bằng cách kết xuất nội dung bộ nhớ.
- Truyền thông liên tiến trình (Interprocess Communication - IPC):
Hỗ trợ giao tiếp giữa các tiến trình, có thể trên cùng một máy hoặc qua mạng:
- Truyền thông điệp (Message Passing): Các tiến trình trao đổi thông điệp với nhau. Có thể trực tiếp hoặc gián tiếp qua hộp thư (mailbox) hoặc cổng (port) như trong hệ điều hành Mach. Các hàm như ‘send()‘ và
‘receive()‘ được sử dụng.
- Chia sẻ bộ nhớ (Shared Memory): Các tiến trình ánh xạ một vùng bộ nhớ chung để trao đổi dữ liệu trực tiếp, nhanh hơn truyền thông điệp.
Các API như ‘shm_open()‘, ‘mmap()‘, ‘ftruncate()‘ trong POSIX hoặc
‘CreateFileMapping()‘, ‘MapViewOfFile()‘ trong Windows được sử dụng.
- Pipes: Kênh truyền thông một chiều hoặc hai chiều giữa các tiến trình, thường là cha-con. Có pipes thông thường (ordinary pipes) và pipes định danh (named pipes).


## Trang 26
<a id="p26"></a>

26 Tổng quan về hệ điều hành
- Gọi thủ tục từ xa (Remote Procedure Call - RPC): Cho phép một tiến trình gọi một thủ tục trên một máy chủ từ xa như thể nó là một thủ tục cục bộ, phổ biến trong các hệ thống phân tán và kiến trúc
Client-Server. Ví dụ: Android Binder framework.
1.3 Định nghĩa và phân loại Hệ điều hành
Hệ điều hành là một khái niệm phức tạp, do đó có thể được định nghĩa từ nhiều góc độ khác nhau để nắm bắt đầy đủ vai trò và chức năng của nó.
1.3.1 Định nghĩa
Các định nghĩa về hệ điều hành thường phụ thuộc vào đối tượng quan sát và mục tiêu của họ:
- Góc độ người sử dụng: Từ góc nhìn của người sử dụng thông thường, hệ điều hành là một hệ thống chương trình cung cấp môi trường thuận lợi để họ tương tác với máy tính và khai thác các ứng dụng một cách dễ dàng.
- Góc độ người quản lý: Đối với người quản lý hệ thống, hệ điều hành là một tập hợp các chương trình có nhiệm vụ quản lý chặt chẽ và sử dụng tối ưu các tài nguyên của hệ thống tính toán, đảm bảo hiệu quả và ổn định.
- Quan điểm kỹ thuật: Về mặt kỹ thuật, hệ điều hành là một hệ thống chương trình được trang bị cho một máy tính vật lý cụ thể, nhằm mục đích tạo ra một máy tính logic mới, với các tài nguyên và khả năng mở rộng vượt trội so với phần cứng trần.
- Quan điểm hệ thống: Đây là một định nghĩa tổng quát hơn, xem hệ điều hành như một hệ thống mô hình hóa và mô phỏng hoạt động của máy tính, của người sử dụng, và của các thao tác viên. Nó hoạt động trong chế độ đối thoại, tạo ra một môi trường khai thác thuận lợi cho hệ thống máy tính và thực hiện quản lý tối ưu các tài nguyên.
Theo quan điểm hệ thống, hoạt động của máy tính có thể được mô phỏng bởi ba thành phần chính, mỗi thành phần đòi hỏi một loại ngôn ngữ riêng:
- Ngôn ngữ máy (Machine Language): Là ngôn ngữ duy nhất mà phần cứng máy tính có thể trực tiếp thực thi. Mọi chương trình được viết bằng các ngôn ngữ khác đều phải được dịch sang ngôn ngữ máy trước khi CPU có thể hiểu và chạy.


## Trang 27
<a id="p27"></a>

1.3 Định nghĩa và phân loại Hệ điều hành 27
- Ngôn ngữ vận hành của hệ thống (Operating System Command
Language): Đây là tập hợp các câu lệnh mà người dùng nhập vào để tương tác với hệ điều hành (ví dụ: ‘Dir‘, ‘Del‘ trong MS-DOS; ‘ls‘, ‘rm‘ trong UNIX).
Các lệnh này được xử lý và dịch bởi bộ xử lý lệnh (Shell).
- Ngôn ngữ thuật toán (Algorithmic Language): Là các ngôn ngữ lập trình cấp cao (ví dụ: C, Java, Python) mà các lập trình viên sử dụng để viết chương trình. Các chương trình này sau đó được các chương trình dịch hoặc thông dịch viên xử lý để tạo ra mã máy hoặc mã trung gian có thể thực thi.
1.3.2 Phân loại Hệ điều hành
Hệ điều hành có thể được phân loại dựa trên cách chúng quản lý và điều phối các tài nguyên hệ thống, cũng như mục đích sử dụng:
- Hệ thống xử lý theo lô đơn chương trình: Trong các hệ thống ban đầu, các chương trình được thực hiện lần lượt theo một trình tự xác định trước.
Một "bộ giám sát" (monitor) thường trú trong bộ nhớ sẽ quản lý hàng đợi công việc. Khi một chương trình kết thúc, hệ thống tự động chuyển sang thực hiện chương trình tiếp theo mà không cần sự can thiệp của người vận hành.
Tuy nhiên, hạn chế lớn của hệ thống này là CPU thường rơi vào trạng thái chờ đợi trong khi các chương trình thực hiện các thao tác vào/ra chậm.
- Hệ thống xử lý theo lô đa chương trình: Nhằm khắc phục nhược điểm của hệ thống đơn chương trình, hệ điều hành đa chương trình cho phép nhiều chương trình được nạp một phần vào bộ nhớ chính và thực hiện đồng thời.
Khi một chương trình thực hiện thao tác I/O và phải chờ đợi, CPU sẽ được chuyển giao cho một chương trình khác đang sẵn sàng thực hiện. Điều này giúp tối ưu hóa việc sử dụng CPU và các thiết bị I/O, giảm thời gian rỗi của bộ xử lý và tiết kiệm bộ nhớ (vì không cần nạp toàn bộ chương trình vào bộ nhớ). Tuy nhiên, nó đặt ra chi phí cao hơn cho việc điều phối bộ xử lý và đòi hỏi cơ chế phức tạp để giải quyết vấn đề chia sẻ bộ nhớ và bảo vệ dữ liệu giữa các chương trình.
- Hệ thống phân chia thời gian (Time-Sharing Systems): Mô hình này là sự phát triển từ đa chương trình, tập trung vào việc cung cấp khả năng tương tác cho nhiều người dùng đồng thời. Hệ điều hành chia sẻ thời gian của bộ xử lý cho các chương trình/tiến trình đang sẵn sàng thực hiện, với thời gian hoán đổi giữa các tiến trình rất nhỏ (gọi là thời gian lượng tử - thời gian


## Trang 28
<a id="p28"></a>

28 Tổng quan về hệ điều hành
quantum). Điều này tạo ra ảo giác rằng mỗi người dùng đang có toàn bộ hệ thống cho riêng mình và các chương trình đang chạy song song. Các hệ điều hành đa nhiệm hiện đại như Windows là một ví dụ điển hình của hệ thống phân chia thời gian, chú trọng vào thời gian đáp ứng nhanh cho người dùng.
- Hệ thống song song: Được thiết kế cho các hệ thống máy tính có nhiều bộ vi xử lý (multiprocessor systems). Mục tiêu chính là tăng tốc độ tính toán (theo định luật Amdahl, bằng cách chia nhỏ công việc cho nhiều CPU) và tăng độ tin cậy của hệ thống (nếu một CPU hỏng, hệ thống vẫn có thể tiếp tục hoạt động). Các hệ thống này hiệu quả hơn nhiều máy tính riêng lẻ vì chúng chia sẻ bộ nhớ chính và các thiết bị ngoại vi.
- Đa xử lý đối xứng (Symmetric Multiprocessing - SMP): Mỗi bộ xử lý chạy một tiến trình/luồng riêng biệt và tất cả các CPU đều bình đẳng, giao tiếp với nhau thông qua một bộ nhớ dùng chung. SMP cung cấp cơ chế chịu lỗi và khả năng cân bằng tải tối ưu, nhưng đặt ra thách thức lớn về đồng bộ hóa giữa các CPU. Ví dụ: Windows NT.
- Đa xử lý không đối xứng (Asymmetric Multiprocessing -
ASMP): Một bộ xử lý chính (master processor) kiểm soát toàn bộ hệ thống, quản lý tài nguyên và phân phối công việc. Các bộ xử lý khác
(slave processors) thực hiện các tác vụ theo lệnh của bộ xử lý chính hoặc theo những chỉ thị đã được định nghĩa trước.
- Hệ thống phân tán (Distributed Systems): Bao gồm một tập hợp các hệ thống máy tính vật lý riêng biệt, có thể không đồng nhất (về phần cứng, hệ điều hành), được kết nối mạng để cung cấp cho người dùng quyền truy cập vào các tài nguyên khác nhau mà hệ thống duy trì. Mỗi bộ xử lý có bộ nhớ cục bộ riêng và trao đổi thông tin với nhau thông qua các đường truyền thông và các giao thức mạng (ví dụ: FTP, HTTP). Lợi ích chính của hệ thống phân tán là tăng tốc độ tính toán (bằng cách phân tán xử lý), tăng khả năng sẵn sàng của dữ liệu (thông qua sao chép), và tăng độ tin cậy của hệ thống (khả năng chống chịu lỗi cục bộ).
- Hệ thống xử lý thời gian thực (Real-Time Systems): Được sử dụng chủ yếu trong lĩnh vực điều khiển tự động và các ứng dụng yêu cầu phản hồi cực kỳ nhanh và chính xác. Mục tiêu là giải quyết bài toán trong một khoảng thời gian giới hạn nghiêm ngặt (deadline). Hệ thống phải cho kết quả chính xác không chỉ về giá trị mà còn về thời điểm, đảm bảo không bị chậm trễ quá mức. Có hai loại: thời gian thực cứng (hard real-time) yêu cầu tuân thủ


## Trang 29
<a id="p29"></a>

1.4 Các tính chất cơ bản của Hệ điều hành 29 deadline tuyệt đối, và thời gian thực mềm (soft real-time) cho phép một số sai lệch nhỏ. Loại hệ điều hành này đòi hỏi sự phối hợp cao giữa phần mềm và phần cứng để đảm bảo tính kịp thời.
1.4 Các tính chất cơ bản của Hệ điều hành
Khi thiết kế và phát triển một hệ điều hành, các nhà khoa học và kỹ sư luôn hướng tới việc đạt được một số tính chất cơ bản để đảm bảo hệ thống hoạt động hiệu quả, ổn định và đáp ứng nhu cầu của người dùng.
- Độ tin cậy cao (High Reliability): Đây là tính chất cốt lõi, đảm bảo rằng mọi hoạt động và thông báo của hệ điều hành phải chuẩn xác. Hệ thống chỉ được cung cấp thông tin khi chắc chắn là đúng. Khi gặp lỗi, hệ điều hành phải có khả năng phát hiện, thông báo lỗi rõ ràng và có cơ chế xử lý phù hợp (ví dụ: ngừng xử lý hoặc trao quyền quyết định cho người dùng). Để đạt được độ tin cậy cao, hệ điều hành cần có sự hỗ trợ từ phần cứng (ví dụ: các cơ chế kiểm tra lỗi bộ nhớ) và triển khai các thuật toán kiểm tra lỗi phức tạp trong phần mềm. Ngoài ra, độ tin cậy còn được nâng cao thông qua các bản sao dự phòng của tập tin (backup) và các quy trình sao lưu định kỳ.
- An toàn (Security): Tính an toàn đảm bảo rằng dữ liệu và chương trình được bảo vệ khỏi bị thay đổi ngoài ý muốn và khỏi các truy cập bất hợp pháp trong mọi chế độ làm việc. Hệ điều hành cần hạn chế quyền truy cập của người dùng và các tiến trình vào các tài nguyên mà họ không được phép. Điều này được thực hiện thông qua việc cung cấp nhiều mức bảo vệ với các công cụ khác nhau tùy thuộc vào yêu cầu của từng loại tài nguyên. An toàn đặc biệt quan trọng trong các hệ điều hành đa nhiệm và đa người dùng, nơi nhiều tiến trình cùng chia sẻ tài nguyên. An toàn là thước đo sự tin cậy vào tính toàn vẹn của hệ thống và dữ liệu.
- Hiệu quả (Efficiency): Một hệ điều hành hiệu quả phải đảm bảo rằng các tài nguyên hệ thống được khai thác một cách triệt để nhất. Điều này có nghĩa là hệ thống phải có khả năng giải quyết những yêu cầu phức tạp ngay cả khi tài nguyên bị hạn chế. Hệ điều hành cần duy trì tính đồng bộ trong hoạt động của các thành phần và đảm bảo rằng các thiết bị có tốc độ chậm không làm ảnh hưởng nghiêm trọng đến hiệu suất của toàn hệ thống. Một hệ điều hành hiệu quả giúp người dùng thực thi chương trình một cách thuận tiện và nhanh chóng.


## Trang 30
<a id="p30"></a>

30 Tổng quan về hệ điều hành
- Tổng quát theo thời gian (Generality over Time / Evolvability): Tính chất này đề cập đến khả năng thích nghi và tính kế thừa của hệ điều hành.
Hệ thống phải có khả năng tương thích ngược, nghĩa là các thao tác và thông báo không được thay đổi đột ngột giữa các phiên bản. Nếu có thay đổi, cần có thông báo và hướng dẫn cụ thể (ví dụ: các lệnh như ‘chkdsk‘ được thay thế bằng ‘scandisk‘). Tính kế thừa giúp duy trì và phát triển cộng đồng người dùng. Đồng thời, hệ thống cần có khả năng thích ứng với những thay đổi trong công nghệ (ví dụ: vấn đề Y2K, sự tiến hóa của các phiên bản hệ thống file như
FAT 12/16/32).
- Thuận tiện (Convenience): Hệ điều hành cần dễ sử dụng cho mọi đối tượng người dùng. Nó nên cung cấp nhiều mức độ tiện ích với hiệu quả khác nhau, từ các giao diện dòng lệnh mạnh mẽ cho người dùng thành thạo đến các giao diện đồ họa thân thiện cho người dùng phổ thông. Một hệ thống trợ giúp phong phú và dễ tiếp cận cũng là yếu tố quan trọng để đạt được tính chất này.
1.5 Cấu trúc hệ điều hành
Hệ điều hành là một phần mềm phức tạp, được xây dựng từ nhiều thành phần và tổ chức theo các cấu trúc khác nhau để quản lý hiệu quả các chức năng của hệ thống.
1.5.1 Thành phần của hệ thống
Các hệ điều hành hiện đại thường được thiết kế theo kiến trúc mô-đun hóa, với mỗi thành phần chịu trách nhiệm quản lý một khía cạnh cụ thể của hệ thống. Các thành phần chính bao gồm:
- Quản lý tiến trình (Process Management): Tiến trình là đơn vị cơ bản của công việc trong hệ điều hành, đại diện cho một chương trình đang thực hiện. Hệ điều hành phải quản lý cả các tiến trình hệ thống và tiến trình người dùng. Các nhiệm vụ chính bao gồm:
- Tạo và hủy các tiến trình của người dùng và của hệ thống.
- Tạm dừng (suspend) và tiếp tục (resume) một tiến trình.
- Cung cấp các cơ chế để đồng bộ hóa tiến trình (process synchronization), ngăn chặn xung đột khi nhiều tiến trình truy cập tài nguyên chung.
- Cung cấp các phương tiện truyền thông liên tiến trình (interprocess com- munication - IPC), cho phép các tiến trình trao đổi dữ liệu.


## Trang 31
<a id="p31"></a>

1.5 Cấu trúc hệ điều hành 31
- Thực hiện cơ chế kiểm soát bế tắc (deadlock control), ngăn chặn hoặc giải quyết tình trạng các tiến trình chờ đợi vô thời hạn.
- Quản lý bộ nhớ chính (Main Memory Management): Bộ nhớ chính
(main memory) là nơi lưu trữ mã lệnh và dữ liệu mà CPU truy xuất. Một chương trình phải được nạp vào bộ nhớ chính để có thể thi hành. Vai trò của hệ điều hành trong quản lý bộ nhớ chính bao gồm:
- Theo dõi và lưu giữ thông tin về các vị trí bộ nhớ đã được sử dụng, và tiến trình nào đang sử dụng chúng.
- Quyết định tiến trình nào sẽ được nạp vào bộ nhớ chính khi có không gian trống.
- Cấp phát và thu hồi bộ nhớ cho các tiến trình khi cần thiết.
- Quản lý hệ thống vào ra (I/O System Management): Mục tiêu chính là che giấu sự phức tạp và đặc thù của các thiết bị phần cứng đối với người dùng và các chương trình ứng dụng, giúp việc thao tác với thiết bị dễ dàng hơn. Quản lý I/O bao gồm:
- Các thành phần quản lý bộ nhớ đệm (buffering), bộ đệm nhanh (caching), và hàng đợi I/O (spooling) để tối ưu hóa hiệu suất.
- Cung cấp các giao diện điều khiển thiết bị (device drivers) tổng quát, trừu tượng hóa sự khác biệt giữa các loại thiết bị.
- Chứa các bộ điều khiển cho các thiết bị phần cứng đặc biệt, nơi các device driver hiểu rõ cấu trúc và hoạt động đặc thù của từng thiết bị.
- Quản lý file (File Management): Máy tính lưu trữ thông tin trên nhiều loại thiết bị lưu trữ khác nhau. File (tập tin) là đơn vị lưu trữ logic cơ bản nhất mà người dùng tương tác. Các chức năng của quản lý file bao gồm:
- Tạo/xóa một tập tin hoặc thư mục.
- Hỗ trợ các thao tác cơ bản trên file và thư mục (đọc, ghi, mở, đóng, đổi tên).
- Ánh xạ cấu trúc logic của file sang các vị trí vật lý trên hệ thống lưu trữ phụ.
- Thực hiện sao lưu (backup) hệ thống file trên các thiết bị lưu trữ khác nhau để đảm bảo an toàn dữ liệu.
- Quản lý các thuộc tính của file (tên, kiểu, kích thước, chủ sở hữu, quyền truy cập, thời gian tạo/sửa đổi).


## Trang 32
<a id="p32"></a>

32 Tổng quan về hệ điều hành
- Hỗ trợ các kiểu file khác nhau thông qua phần mở rộng tên file (ví dụ:
.txt, .exe, .jpg) để hệ điều hành và ứng dụng có thể xử lý đúng cách.
- Cung cấp các phương thức truy cập file (tuần tự, trực tiếp) và cấu trúc thư mục (một cấp, hai cấp, cây, đồ thị) để tổ chức file.
- Thực hiện bảo vệ file thông qua các danh sách kiểm soát truy cập (ACLs) hoặc cơ chế phân quyền (rwx cho owner, group, other).
- Quản lý bộ nhớ lưu trữ (Storage Management): Chương trình và dữ liệu thường được lưu trữ trên bộ nhớ phụ (secondary storage) như đĩa từ, đĩa cứng, hoặc ổ SSD. Chúng sẽ được nạp vào bộ nhớ chính khi cần thiết. Đĩa cũng được sử dụng làm nơi chứa dữ liệu tạm thời cho bộ nhớ ảo. Vai trò của hệ điều hành trong quản lý bộ nhớ lưu trữ bao gồm:
- Quản lý vùng trống trên đĩa.
- Cung cấp vùng lưu trữ cho các file và dữ liệu theo yêu cầu.
- Lập lịch cho các truy cập đĩa (HDD scheduling, NVM scheduling) để tối ưu hóa hiệu suất và giảm thời gian chờ.
- Ánh xạ địa chỉ logic của khối dữ liệu sang địa chỉ vật lý của sector/trang trên thiết bị.
- Xử lý lỗi đĩa thông qua cơ chế kiểm tra và sửa lỗi (ECC - Error-Correcting
Code) và quản lý khối lỗi (bad-block recovery).
- Hệ thống trao đổi dữ liệu / Hệ thống phân tán (Data Exchange
System / Distributed Systems): Khi nhiều bộ xử lý (có thể không đồng nhất) được kết nối mạng và không chia sẻ bộ nhớ chung, chúng tạo thành một hệ thống phân tán. Mỗi bộ xử lý có bộ nhớ cục bộ riêng và liên kết qua hệ thống mạng truyền thông sử dụng các giao thức nhất định. Hệ thống phân tán cho phép người dùng truy cập tới các tài nguyên khác nhau, mang lại các lợi ích như tăng tốc độ tính toán, tăng khả năng sẵn sàng của dữ liệu, và tăng độ tin cậy của hệ thống.
- Bảo vệ hệ thống (Protection System): Trong các hệ thống đa người dùng hoặc đa nhiệm, các tiến trình và dữ liệu phải được bảo vệ khỏi các hoạt động độc hại hoặc lỗi của các tiến trình khác. Bảo vệ là cơ chế kiểm soát quyền truy cập của các chương trình, tiến trình hay người dùng tới hệ thống và các tài nguyên của nó. Cơ chế bảo vệ đòi hỏi:
- Phân biệt giữa các hoạt động sử dụng hợp pháp và không hợp pháp.


## Trang 33
<a id="p33"></a>

1.5 Cấu trúc hệ điều hành 33
- Xác lập các kiểm soát được áp đặt (ví dụ: danh sách kiểm soát truy cập
- ACLs, phân quyền).
- Cung cấp phương tiện để thực thi và ép buộc các kiểm soát này.
- Giao diện người dùng (User Interface): Thành phần này chịu trách nhiệm thực hiện các câu lệnh do người dùng cung cấp. Các câu lệnh này dùng để quản lý tiến trình, bộ nhớ, hệ thống file, bảo vệ, hệ thống mạng, v.v. Giao diện người dùng có thể là:
- Giao diện dòng lệnh (Command-Line Interface - CLI): Như DOS,
UNIX, nơi người dùng nhập lệnh bằng văn bản.
- Giao diện đồ họa (Graphical User Interface - GUI): Thân thiện hơn, sử dụng cửa sổ, biểu tượng, chuột như Windows, MacOS.
- Giao diện cảm ứng (Touch-Screen Interface): Phổ biến trên thiết bị di động.
1.5.2 Dịch vụ Hệ điều Hành
Hệ điều hành cung cấp một loạt các dịch vụ để đảm bảo hoạt động hiệu quả và thuận tiện cho người dùng. Các dịch vụ này thường được phân loại thành dịch vụ chính yếu (essential services) và dịch vụ phụ trợ (auxiliary services).
- Dịch vụ chính yếu (Essential Services): Đây là những dịch vụ trực tiếp hỗ trợ người dùng và các chương trình của họ.
- Thực thi chương trình: Hệ điều hành có khả năng nạp chương trình vào bộ nhớ và bắt đầu thực thi. Nó cũng quản lý việc chấm dứt chương trình, dù là theo cách thông thường (hoàn thành) hay bất thường (do lỗi).
- Thao tác nhập xuất (I/O Operations): Để tăng tính hiệu quả và bảo vệ hệ thống, chương trình ứng dụng không truy cập trực tiếp các thiết bị I/O. Thay vào đó, hệ điều hành cung cấp các phương tiện để chương trình có thể thực hiện các thao tác vào/ra một cách an toàn và trừu tượng.
- Thao tác trên hệ thống tập tin (File System Operations): Hệ điều hành cung cấp các dịch vụ để chương trình có khả năng đọc, viết, tạo, xóa, mở, đóng và quản lý các tập tin và thư mục.


## Trang 34
<a id="p34"></a>

34 Tổng quan về hệ điều hành
- Truyền thông (Communication): Dịch vụ này cho phép trao đổi thông tin giữa các tiến trình đang thực thi, dù chúng chạy trên cùng một máy tính hay trên các máy tính khác nhau trong mạng. Truyền thông có thể được thực hiện thông qua các cơ chế như bộ nhớ phân chia
(shared memory) hoặc kỹ thuật chuyển thông điệp (message passing).
- Phát hiện lỗi (Error Detection): Hệ điều hành liên tục giám sát hoạt động của hệ thống để đảm bảo mọi việc diễn ra chính xác. Nó có thể phát hiện lỗi tại CPU, bộ nhớ, trong các thiết bị I/O, hay trong chính các chương trình. Với mỗi dạng lỗi, hệ điều hành sẽ có cách giải quyết tương ứng (ví dụ: báo cáo lỗi, ghi vào log, khởi động lại thành phần bị lỗi).
- Dịch vụ phụ trợ: Các dịch vụ này không trực tiếp hỗ trợ người dùng mà tập trung vào việc vận hành hệ thống một cách hiệu quả và an toàn.
- Cung cấp tài nguyên (Resource Allocation): Khi nhiều người dùng hoặc nhiều công việc thực hiện đồng thời, hệ điều hành chịu trách nhiệm phân phối các tài nguyên hệ thống (CPU, bộ nhớ, thiết bị I/O) một cách công bằng và hiệu quả để tránh tình trạng tài nguyên bị chiếm dụng hoàn toàn hoặc lãng phí.
- Thống kê báo cáo (Accounting/Reporting): Hệ điều hành duy trì thông tin chi tiết về loại và số lượng tài nguyên mà mỗi người dùng hoặc tiến trình đã sử dụng. Dữ liệu này có thể được dùng cho việc tính toán chi phí sử dụng hệ thống, hoặc cho mục đích nghiên cứu và cải tiến hiệu suất của hệ điều hành trong tương lai.
- Bảo vệ (Protection): Dịch vụ này đảm bảo rằng mọi truy cập tới các tài nguyên hệ thống (như file, bộ nhớ, thiết bị) đều được kiểm soát và tuân thủ các quy tắc bảo mật đã định. Nó ngăn chặn các truy cập trái phép và các hoạt động có thể gây hại đến tính toàn vẹn của hệ thống.
1.5.3 Lời gọi hệ thống
Lời gọi hệ thống (System calls) là cầu nối cơ bản giữa các chương trình ứng dụng và hệ điều hành, cho phép các chương trình yêu cầu và nhận các dịch vụ đặc quyền từ nhân hệ điều hành. Các lời gọi này được phân loại dựa trên chức năng mà chúng thực hiện:
- Quản lý tiến trình (Process Control): Cung cấp các chức năng để quản lý vòng đời của tiến trình, bao gồm tạo tiến trình (‘create process()‘), hủy tiến


## Trang 35
<a id="p35"></a>

1.5 Cấu trúc hệ điều hành 35
trình (‘terminate process()‘, ‘exit()‘), tải và thực thi chương trình (‘exec()‘), tạm dừng và tiếp tục tiến trình, và quản lý các thuộc tính của tiến trình
(‘get/set process attributes()‘).
- Quản lý bộ nhớ (Memory Management): Các lời gọi hệ thống liên quan đến việc cấp phát (‘allocate memory()‘) và giải phóng bộ nhớ (‘free memory()‘) cho các tiến trình, cũng như quản lý bộ nhớ ảo.
- Quản lý file (File Management): Cho phép chương trình tương tác với hệ thống file thông qua các thao tác như tạo mới (‘create()‘), xóa (‘delete()‘), mở (‘open()‘), đóng (‘close()‘), đọc (‘read()‘), ghi (‘write()‘), định vị lại vị trí
(‘reposition()‘), và cắt bớt nội dung file (‘truncate()‘).
- Quản lý thiết bị vào ra (Device Management): Các lời gọi này dùng để yêu cầu sử dụng thiết bị, thực hiện các thao tác đọc/ghi dữ liệu, định vị lại con trỏ trên thiết bị (ví dụ: ‘seek()‘ trên ổ đĩa), và giải phóng thiết bị I/O.
- Trao đổi thông tin với hệ thống (Information Maintenance): Bao gồm các lời gọi để truy xuất hoặc thiết lập thông tin hệ thống, ví dụ: lấy hoặc đặt ngày giờ hệ thống (‘time()‘, ‘date()‘), lấy thông tin phiên bản hệ điều hành, dung lượng bộ nhớ trống, hoặc các công cụ hỗ trợ gỡ lỗi như ‘dump()‘ bộ nhớ.
- Truyền thông liên tiến trình (Interprocess Communication - IPC):
Hỗ trợ giao tiếp giữa các tiến trình thông qua các cơ chế như truyền thông điệp
(‘send()‘, ‘receive()‘), chia sẻ bộ nhớ (shared memory), hoặc sử dụng pipes.
1.5.4 Các cấu trúc hệ thống
Các hệ điều hành có thể được tổ chức theo nhiều cấu trúc khác nhau, mỗi cấu trúc có những ưu và nhược điểm riêng về độ phức tạp, hiệu suất, bảo mật và khả năng mở rộng.
- Cấu trúc đơn giản (Simple Structure): Đây là cấu trúc hệ điều hành cơ bản nhất, nơi không có sự phân tách rõ ràng giữa các thành phần của hệ điều hành. Toàn bộ mã kernel được đặt trong một không gian địa chỉ duy nhất.
Ví dụ điển hình là MS-DOS, nơi các ứng dụng có thể truy cập trực tiếp các chương trình BIOS để thao tác với màn hình và đĩa cứng mà không cần thông qua lớp bảo vệ của hệ điều hành. Các phiên bản đầu tiên của UNIX cũng có cấu trúc tương đối đơn giản, với nhân (kernel) và các chương trình hệ thống nằm cùng nhau, mặc dù đã có một số module hóa. Ưu điểm là hiệu suất cao do ít overhead, nhưng nhược điểm là khó bảo trì, mở rộng và kém an toàn.


## Trang 36
<a id="p36"></a>

36 Tổng quan về hệ điều hành
- Cấu trúc theo lớp (Layered Structure): Trong cấu trúc này, hệ điều hành được chia thành các lớp (layers) riêng biệt, với mỗi lớp được xây dựng dựa trên các dịch vụ của các lớp bên dưới nó. Lớp thấp nhất là phần cứng, và lớp cao nhất là giao diện người dùng. Mỗi lớp chỉ có thể tương tác với lớp liền kề bên dưới nó. Cấu trúc này giúp đơn giản hóa đáng kể quá trình thiết kế, triển khai và gỡ lỗi hệ điều hành. Việc sửa đổi một lớp không ảnh hưởng đến các lớp khác nếu giao diện giữa chúng được giữ nguyên. Ví dụ, hệ điều hành OS/2 và một số phiên bản UNIX sử dụng cấu trúc này.
- Máy ảo (Virtual Machines): Khái niệm máy ảo là một sự trừu tượng hóa phần cứng của một máy tính vật lý (CPU, bộ nhớ, ổ đĩa, card mạng) thành nhiều môi trường thực thi độc lập. Mỗi máy ảo này tạo ra ảo giác rằng nó đang chạy trên một máy tính vật lý riêng của mình. Điều này cho phép nhiều hệ điều hành khách (guest operating systems) chạy đồng thời trên một máy chủ (host system). Công nghệ ảo hóa mang lại nhiều lợi ích như khả năng chạy các hệ điều hành khác nhau trên cùng một phần cứng, cách ly các môi trường thực thi (ví dụ: máy ảo có thể bị lỗi mà không ảnh hưởng đến máy chủ), và hỗ trợ phát triển/kiểm thử hệ điều hành mới. Ví dụ: MS-DOS có thể chạy trên nền Windows thông qua máy ảo, hoặc Java Virtual Machine (JVM) cho phép các chương trình Java chạy trên bất kỳ nền tảng nào có JVM. Các phần mềm ảo hóa phổ biến là VirtualBox, VMware.
- Mô hình Client-Server (Client-Server Model): Trong mô hình này, hầu hết các dịch vụ của hệ điều hành được triển khai dưới dạng các tiến trình máy chủ (server processes) riêng biệt, chạy trong không gian người dùng. Các tiến trình ứng dụng người dùng hoạt động như các tiến trình máy khách (client processes) và gửi yêu cầu đến các máy chủ thông qua giao tiếp liên tiến trình
(IPC), thường là thông điệp. Máy chủ sẽ thực hiện dịch vụ và gửi kết quả trở lại máy khách. Mô hình này giúp tăng tính module hóa của hệ điều hành, dễ dàng mở rộng các dịch vụ, và cải thiện độ tin cậy (một lỗi trong dịch vụ không làm sập toàn bộ kernel). Ví dụ điển hình là Windows NT và các hệ thống phân tán. Kiến trúc Microkernel cũng là một biến thể của mô hình Client-Server.
1.6 Vấn đề xây dựng Hệ điều hành
Việc xây dựng một hệ điều hành là một tác vụ vô cùng phức tạp và đòi hỏi phải tuân thủ nghiêm ngặt các nguyên tắc thiết kế để đảm bảo tính ổn định, hiệu quả, an toàn và khả năng mở rộng. Một số nguyên tắc xây dựng hệ điều hành quan trọng


## Trang 37
<a id="p37"></a>

1.6 Vấn đề xây dựng Hệ điều hành 37
bao gồm:
- Nguyên tắc module: Hệ điều hành nên được thiết kế và xây dựng thành các module nhỏ, độc lập, với chức năng rõ ràng và giao diện được định nghĩa cẩn thận. Điều này giúp quản lý sự phức tạp của hệ thống, đơn giản hóa quá trình phát triển, kiểm thử và bảo trì, cũng như cho phép các nhà phát triển tập trung vào từng phần mà không ảnh hưởng đến toàn bộ.
- Nguyên tắc tương đối trong định vị: Các thành phần của hệ điều hành phải được thiết kế để có thể định vị và hoạt động độc lập với vị trí vật lý cụ thể trong bộ nhớ. Điều này mang lại sự linh hoạt trong việc cấp phát bộ nhớ và quản lý không gian địa chỉ.
- Nguyên tắc macroprocessor: Sử dụng các macro để trừu tượng hóa các tác vụ phức tạp hoặc các đoạn mã thường dùng. Điều này giúp đơn giản hóa mã nguồn, tăng khả năng tái sử dụng và đôi khi cải thiện hiệu suất.
- Nguyên tắc khởi tạo trong cài đặt: Quá trình cài đặt và khởi tạo hệ điều hành cần được thiết kế cẩn thận để đảm bảo rằng tất cả các thành phần được cấu hình đúng đắn ngay từ ban đầu. Điều này bao gồm việc thiết lập các trình điều khiển thiết bị (device drivers) phù hợp với cấu hình phần cứng cụ thể.
- Nguyên tắc lặp chức năng: Cho phép một số chức năng có thể được thực hiện lặp lại hoặc được cải tiến qua các phiên bản mới của hệ điều hành, đồng thời vẫn duy trì tính tương thích ngược để không làm gián đoạn người dùng hiện có.
- Nguyên tắc giá trị chuẩn: Định nghĩa và sử dụng các giá trị, định dạng và giao diện chuẩn cho dữ liệu và thông tin. Điều này tạo ra sự nhất quán trong toàn hệ thống, giúp các thành phần khác nhau dễ dàng tương tác và làm việc cùng nhau.
- Nguyên tắc bảo vệ nhiều mức: Thực hiện các cơ chế bảo vệ ở nhiều cấp độ khác nhau, từ phần cứng (ví dụ: chế độ kernel/user, các vùng bộ nhớ được bảo vệ) đến phần mềm (ví dụ: hệ thống phân quyền file, danh sách kiểm soát truy cập). Điều này giúp kiểm soát chặt chẽ quyền truy cập vào tài nguyên và thông tin, tăng cường an toàn cho hệ thống.
Các nguyên tắc này là kim chỉ nam giúp các nhà phát triển giải quyết những thách thức cố hữu trong việc thiết kế và triển khai một hệ điều hành lớn và phức tạp, đảm bảo nó có thể hoạt động hiệu quả, ổn định, an toàn và có khả năng thích ứng với


## Trang 38
<a id="p38"></a>

38 Tổng quan về hệ điều hành
các yêu cầu và công nghệ thay đổi trong tương lai. Để hỗ trợ phát triển và gỡ lỗi, các hệ điều hành hiện đại cũng cung cấp nhiều công cụ như ‘strace‘ (Linux) hoặc
‘dtruss‘ (macOS) để theo dõi lời gọi hệ thống, và khả năng phát triển các module kernel tùy chỉnh.
Bài tập chương 1
Chương này giới thiệu về tổng quan hệ điều hành, các khái niệm quan trọng như đa chương (multiprogramming), chia sẻ thời gian (time sharing), hệ thống phân tán
(distributed system) và các khái niệm quan trọng như thiết kế phân lớp (layered design), máy ảo, thiết kế và cài đặt hệ thống, và sự khác biệt giữa chính sách/cơ chế.
Bài 1.1: Trong môi trường đa chương và chia sẻ thời gian, một số người dùng chia sẻ tài nguyên của hệ thống cùng một thời điểm. Tình huống này có thể dẫn đến các vấn đề bảo mật khác nhau.
(a) Nêu hai vấn đề phải giải quyết trong tình huống trên của hệ thống?
(b) Chúng ta có thể tổ chức đảm bảo mức độ bảo mật giống nhau trên hệ thống chia sẻ thời gian và hệ thống máy chuyên dụng không? Giải thích câu trả lời của bạn.
Bài 1.2: Các vấn đề trong quản lý tài nguyên xuất hiện trong các hệ điều hành là khác nhau. Liệt kê những tài nguyên nào cần được quản lý trong các hệ thống sau:
(a) Hệ thống máy tính lớn (Mainframe) hoặc máy tính mini (minicomputer);
(b) Máy trạm (Workstations) kết nối với máy chủ (servers);
(c) Máy tính cầm tay (Handheld computers).
Bài 1.3: Các chức năng nào dưới đây được hệ điều hành hỗ trợ phù hợp với thiết bị cầm tay, và hệ thống thời gian thực?
(a) Xử lý theo lô
(b) Bộ nhớ ảo
(c) Chia sẻ thời gian


## Trang 39
<a id="p39"></a>

1.6 Vấn đề xây dựng Hệ điều hành 39
Bài 1.4: Nêu sự khác biệt giữa mô hình đa xử lý đối xứng và bất đối xứng. Nêu các ưu điểm và nhược điểm của mô hình đa xử lý là gì?
Bài 1.5: Các hệ thống phân cụm (clustered systems) khác với hệ thống đa xử lý như thế nào? Điều gì cần thiết để hai máy thuộc một cụm có thể hợp tác và cung cấp dịch vụ có tính sẵn sàng cao?
Bài 1.6: Phân biệt giữa mô hình Khách-Chủ (Client-Server) và Ngang Hàng
(Peer-to-Peer) của các hệ thống phân tán?
Bài 1.7: Xét một cụm máy tính bao gồm hai máy chạy cơ sở dữ liệu. Mô tả hai cách mà phần mềm cụm có thể quản lý quyền truy cập vào dữ liệu trên thiết bị lưu trữ. Đưa ra các ưu và nhược điểm của mỗi cách.
Bài 1.8: Ngắt (interrupts) là gì? Vai trò của ngắt là gì? Sự khác biệt giữa bẫy
(trap) và ngắt là gì? Bẫy có thể được tạo ra bằng chương trình người dùng không?
Nếu có thì mục đích gì?
Bài 1.9: Truy cập bộ nhớ trực tiếp (Direct memory access - DMA) được sử dụng cho các thiết bị vào ra tốc độ cao để tránh tăng tải CPU.
(a) CPU giao tiếp với thiết bị như thế nào?
(b) Làm thế nào để CPU biết việc truy nhập bộ nhớ kết thúc?
(c) CPU được phép thực thi các chương trình trong khi bộ điều khiển DMA đang thực hiện truyền dữ liệu. Quá trình này có ảnh hưởng đến việc thực thi của các chương trình ứng dụng không? Nếu có hãy đưa ra ví dụ?
Bài 1.10: Một số hệ thống máy tính không cung cấp chế độ hoạt động đặc quyền (privileged mode) cho phần cứng. Có thể xây dựng một hệ điều hành an toàn cho các hệ thống máy tính này không? Đưa ra lập luận cho vấn đề trên.
Bài 1.11: Đưa ra hai ưu điểm khi sử dụng bộ nhớ đệm (caches). Chúng giải quyết vấn đề gì? Chúng gây ra vấn đề gì? Nếu bộ nhớ đệm có kích thước bằng bộ nhớ lưu trữ, có hợp lý không, tại sao?
Bài 1.12: Cần phải thực hiện cơ chThảo luận, với các ví dụ, cách vấn đề duy trì tính nhất quán của dữ liệu được lưu trữ đệm biểu hiện trong các môi trường xử lý sau: a. Hệ thống bộ xử lý đơn; b. Hệ thống đa xử lý; c. Hệ thống phân tán.
Bài 1.13: Mô tả cơ chế để thực hiện chế độ bảo vệ bộ nhớ (memory protection) nhằm ngăn chặn một chương trình sửa đổi bộ nhớ liên quan đến các chương trình khác.
Bài 1.14: Liệt kê 03 dịch vụ do hệ điều hành cung cấp giúp người dùng sử dụng


## Trang 40
<a id="p40"></a>

40 Tổng quan về hệ điều hành
hệ thống máy tính thuận tiện hơn. Trong trường hợp nào thì các chương trình ứng dụng của người dùng không thể cung cấp các dịch vụ này? Giải thích.
Bài 1.15: Mô tả cách tính thời gian thực thi một chương trình. Tại sao phải tính toán thời gian thực thi này, ý nghĩa của nó?
Bài 1.16: Ưu điểm và nhược điểm trong thiết kế giao diện lời gọi hệ thống để thao tác với tệp tin trên thiết bị lưu trữ là gì?
Bài 1.17: Hai mô hình truyền thông liên tiến trình (interprocess communication) là gì? Ưu điểm và nhược điểm của hai cách tiếp cận này là gì?
Bài 1.18: Ưu điểm chính của kiến trúc microkernel đối với thiết kế hệ thống là gì? Các chương trình người dùng và dịch vụ hệ thống tương tác như thế nào trong kiến trúc microkernel? Nhược điểm của kiến trúc microkernel là gì?
Bài 1.19: Nêu sự giống và khác nhau của hai kiến trúc kernel module và kiến trúc phân lớp?
Bài 1.20: Ưu điểm và nhược điểm của kiến trúc máy ảo là gì? Hãy phân tích và ví dụ.


## Trang 41
<a id="p41"></a>

Chương 2
Quản lí tiến trình
2.1 Tiến trình (Processes) . . . . . . . . . . . . . . . . . . . . 41
2.2 Luồng thực thi . . . . . . . . . . . . . . . . . . . . . . . . . 52
2.3 Điều phối CPU (CPU Scheduling) . . . . . . . . . . . . . 58
Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 61
Chương "Quản lý Tiến trình" là một trong những chủ đề cốt lõi của môn Nguyên lý Hệ điều hành, tập trung vào việc tìm hiểu các khái niệm cơ bản về tiến trình và luồng, cách Hệ điều hành quản lý chúng, và các chiến lược điều phối CPU hiệu quả.
Mục tiêu của chương này là cung cấp cái nhìn tổng quan về lịch sử phát triển của hệ điều hành và kiến thức cơ bản về nguyên lý hoạt động của các hệ điều hành hiện đại, đặc biệt là trong lĩnh vực quản lý tiến trình.
2.1 Tiến trình (Processes)
Khi một chương trình được kích hoạt thực hiện, nó trở thành một tiến trình. Hệ điều hành cung cấp cho tiến trình các tài nguyên cần thiết như CPU, bộ nhớ, và các thiết bị vào/ra để hoàn thành công việc. Tài nguyên có thể được cấp phát khi tiến trình bắt đầu hoặc trong suốt quá trình thực hiện của nó. Trong hệ thống máy tính thường chứa một tập các tiến trình đang thực hiện đồng thời, gồm cả các tiến trình hệ điều hành (thực hiện mã lệnh hệ thống) và tiến trình người dùng (thực hiện mã lệnh người dùng). Mỗi tiến trình có thể có một hoặc nhiều luồng điều khiển. Nhiệm vụ của hệ điều hành là đảm bảo hoạt động hiệu quả và an toàn của các tiến trình và luồng này, bao gồm việc tạo/xóa tiến trình, điều phối tài nguyên, cung cấp cơ


## Trang 42
<a id="p42"></a>

42 Quản lí tiến trình
chế đồng bộ, truyền thông và ngăn ngừa tình trạng bế tắc giữa các tiến trình.
2.1.1 Khái niệm tiến trình
Một tiến trình là một chương trình đang thực thi. Tiến trình là một thực thể chủ động, trái ngược với một chương trình chỉ là một thực thể thụ động (như nội dung của một tệp trên đĩa). Sự khác biệt cơ bản này rất quan trọng: một chương trình là một tập hợp các lệnh và dữ liệu, còn một tiến trình là một môi trường thực thi của chương trình đó.
Khi một chương trình được nạp vào bộ nhớ và bắt đầu thực hiện, nó trở thành một tiến trình. Tiến trình bao gồm nhiều thành phần để quản lý trạng thái thực thi hiện tại:
- Vùng mã lệnh (Text section): Chứa mã thực thi của chương trình.
- Vùng dữ liệu (Data section): Chứa các biến toàn cục (global variables) của chương trình, thường được chia thành dữ liệu đã khởi tạo (initialized data) và chưa khởi tạo (uninitialized data).
- Ngăn xếp (Stack): Một vùng bộ nhớ động được sử dụng để lưu trữ các biến cục bộ, tham số hàm, địa chỉ trả về của các lời gọi hàm, và con trỏ ngăn xếp.
- Heap: Một vùng bộ nhớ động mà chương trình có thể yêu cầu cấp phát và giải phóng trong quá trình thực thi (ví dụ: dùng ‘malloc‘ hoặc ‘new‘).
- Các thanh ghi (Registers): Bao gồm con trỏ chương trình (program counter
- PC), chỉ định địa chỉ của lệnh tiếp theo sẽ được thực thi, cùng với các thanh ghi CPU khác lưu trữ trạng thái hiện tại của tiến trình.
- Định danh tiến trình (Process ID - PID): Một số nguyên duy nhất được hệ điều hành gán để nhận diện tiến trình.
- Các tài nguyên hệ điều hành: Danh sách các file đang mở, các thiết bị
I/O được cấp phát, các tín hiệu (signals) đang chờ xử lý.
- Thư viện liên kết động (DLL - Dynamically Linked Libraries): Các thư viện này không được dịch và liên kết cùng với chương trình mà được nạp vào bộ nhớ và liên kết trong thời gian chạy khi cần thiết. Điều này giúp giảm kích thước tệp thực thi và cho phép nhiều tiến trình chia sẻ một bản sao của thư viện trong bộ nhớ, tiết kiệm tài nguyên.


## Trang 43
<a id="p43"></a>

2.1 Tiến trình (Processes) 43
Trong quá trình thực hiện, một tiến trình sẽ thay đổi trạng thái của nó. Các trạng thái phổ biến của một tiến trình bao gồm:
- Khởi tạo (New): Tiến trình đang được tạo.
- Sẵn sàng (Ready): Tiến trình đã được nạp vào bộ nhớ và đang đợi CPU để được thực thi.
- Thực hiện (Running): Các câu lệnh của tiến trình đang được CPU thực thi. Tại một thời điểm, chỉ có duy nhất một tiến trình có thể ở trạng thái
Running trên một CPU đơn nhân.
- Chờ đợi (Waiting): Tiến trình đang chờ đợi một sự kiện nào đó xảy ra (ví dụ: hoàn thành thao tác I/O, nhận một tín hiệu, chờ một tiến trình con kết thúc).
- Kết thúc (Terminated): Tiến trình đã hoàn thành việc thực thi và đang chờ hệ điều hành thu hồi tài nguyên của nó.
Trạng thái của tiến trình là một phần quan trọng trong hoạt động hiện tại của nó. Mỗi tiến trình được thể hiện trong hệ thống bởi một cấu trúc dữ liệu gọi là Khối điều khiển tiến trình (Process Control Block - PCB). PCB là một kho lưu trữ tất cả thông tin quan trọng về một tiến trình, cho phép hệ điều hành quản lý và điều phối nó một cách hiệu quả. Thông tin trong PCB bao gồm trạng thái tiến trình, bộ đếm lệnh, giá trị các thanh ghi CPU, thông tin điều phối (độ ưu tiên), thông tin quản lý bộ nhớ (bảng trang, bảng phân đoạn), thông tin về các tài nguyên đã cấp phát, thông tin thống kê (thời gian sử dụng CPU, I/O), v.v.
2.1.2 Điều phối tiến trình (Process Scheduling)
Mục đích chính của điều phối tiến trình là sử dụng tối đa thời gian của CPU, đảm bảo rằng CPU luôn bận rộn bằng cách luân chuyển việc thực thi giữa các tiến trình. Điều này đặc biệt quan trọng trong các hệ thống đa chương trình, nơi có nhiều tiến trình cạnh tranh để sử dụng CPU.
Để quản lý các tiến trình, hệ điều hành duy trì nhiều hàng đợi tiến trình:
- Hàng đợi công việc (Job queue): Tập hợp tất cả các tiến trình trong hệ thống, thường được lưu trữ trên bộ nhớ phụ (đĩa).
- Hàng đợi sẵn sàng (Ready queue): Tập hợp các tiến trình tồn tại trong bộ nhớ chính, đang sẵn sàng và chờ đợi để được CPU thực thi.


## Trang 44
<a id="p44"></a>

44 Quản lí tiến trình
- Hàng đợi thiết bị (Device queues): Tập hợp các tiến trình đang chờ đợi một thiết bị I/O cụ thể. Mỗi thiết bị I/O có thể có một hàng đợi riêng.
Các tiến trình di chuyển giữa các hàng đợi này trong suốt vòng đời của chúng.
Ví dụ, một tiến trình mới được tạo sẽ được đặt vào hàng đợi sẵn sàng. Khi được
CPU chọn để thực thi, nó có thể: (1) Đưa ra yêu cầu I/O và chuyển sang hàng đợi thiết bị; (2) Tạo một tiến trình con và đợi tiến trình con kết thúc; (3) Hết thời gian sử dụng CPU (time quantum) và quay lại hàng đợi sẵn sàng. Sau khi sự kiện chờ đợi hoàn thành (ví dụ: I/O xong), tiến trình sẽ chuyển từ trạng thái Waiting sang
Ready. Chu kỳ Ready, Running, Waiting tiếp tục cho đến khi tiến trình kết thúc và bị xóa khỏi tất cả các hàng đợi, giải phóng PCB và các tài nguyên đã cấp.
Hệ điều hành sử dụng các bộ điều phối (schedulers) để lựa chọn tiến trình từ các hàng đợi:
- Bộ điều phối công việc (Job scheduler / Long-term scheduler): Chọn các tiến trình từ hàng đợi công việc (trên đĩa) và nạp vào bộ nhớ chính để thực thi. Bộ điều phối này hoạt động không thường xuyên (đơn vị giây/phút) và kiểm soát mức độ đa chương trình (số lượng tiến trình trong bộ nhớ). Việc lựa chọn công việc cần cân nhắc giữa các tiến trình thiên về I/O (sử dụng ít
CPU, nhiều I/O) và thiên về tính toán (sử dụng nhiều CPU, ít I/O) để cân bằng tải và tối ưu hóa việc sử dụng cả CPU và thiết bị I/O.
- Bộ điều phối CPU (CPU scheduler / Short-term scheduler): Chọn một tiến trình từ hàng đợi sẵn sàng và phân phối CPU cho nó. Bộ điều phối này được thực hiện rất thường xuyên (ví dụ: 100ms/lần) và phải cực kỳ nhanh chóng để giảm thiểu thời gian lãng phí.
- Bộ điều phối trung hạn (Medium-term scheduler / Swapper): Có nhiệm vụ đưa tiến trình ra khỏi bộ nhớ chính (swapping out) để giảm mức độ đa chương trình, giải phóng vùng nhớ. Sau đó có thể đưa tiến trình quay trở lại bộ nhớ (swapping in), có thể ở một vị trí khác, để tiếp tục thực hiện. Đây là một phần quan trọng trong việc quản lý bộ nhớ ảo.
Khi CPU được chuyển từ tiến trình này sang tiến trình khác, một thao tác gọi là chuyển ngữ cảnh (context switch) xảy ra. Chuyển ngữ cảnh bao gồm: (1) Lưu trạng thái hiện tại của tiến trình cũ (lưu các thanh ghi CPU và con trỏ chương trình vào PCB của nó); (2) Tải trạng thái đã lưu của tiến trình mới từ PCB của nó vào các thanh ghi CPU. Thời gian dành cho chuyển ngữ cảnh là thời gian lãng phí, vì
CPU không thực hiện bất kỳ công việc hữu ích nào cho người dùng trong thời gian


## Trang 45
<a id="p45"></a>

2.1 Tiến trình (Processes) 45
đó. Do đó, chuyển ngữ cảnh cần phải được thực hiện nhanh chóng, và thường được hỗ trợ bởi phần cứng để tăng tốc. Chuyển ngữ cảnh xảy ra khi có tín hiệu ngắt (ví dụ: ngắt thời gian) hoặc khi tiến trình đưa ra lời gọi hệ thống (ví dụ: yêu cầu I/O).
2.1.3 Thao tác trên tiến trình
Hệ điều hành cung cấp các cơ chế để tạo và kết thúc các tiến trình.
Tạo tiến trình (Process Creation)
Một tiến trình đang thực thi có thể tạo ra các tiến trình mới. Tiến trình tạo ra các tiến trình khác được gọi là tiến trình cha, và các tiến trình được tạo ra là tiến trình con. Tiến trình con có thể tạo ra các tiến trình con khác nữa, dẫn đến một cấu trúc phân cấp các tiến trình, thường được gọi là cây tiến trình. Ví dụ, khi bạn mở một ứng dụng, shell (tiến trình cha) sẽ tạo một tiến trình mới (tiến trình con) để chạy ứng dụng đó.
Khi tạo một tiến trình con, có hai vấn đề chính cần xem xét:
- Vấn đề phân phối tài nguyên: Tiến trình con có thể lấy tài nguyên trực tiếp từ hệ điều hành, hoặc nó có thể lấy một phần tài nguyên từ tiến trình cha. Việc giới hạn tài nguyên từ tiến trình cha giúp ngăn ngừa việc tạo ra quá nhiều tiến trình con và chiếm dụng tài nguyên hệ thống.
- Vấn đề thực hiện: Tiến trình cha có thể tiếp tục thực hiện đồng thời với tiến trình con (song song), hoặc tiến trình cha có thể tạm dừng và đợi tiến trình con kết thúc trước khi tiếp tục. Các hệ thống UNIX-like thường sử dụng hàm
‘fork()‘ để tạo một tiến trình con (bản sao của cha) và ‘exec()‘ để nạp một chương trình mới vào tiến trình con đó. Trong Windows, hàm ‘CreateProcess()‘ thực hiện cả hai chức năng này trong một lời gọi.
Kết thúc tiến trình (Process Termination)
Một tiến trình kết thúc khi nó hoàn thành câu lệnh cuối cùng và yêu cầu hệ điều hành xóa nó, thường thông qua lời gọi hệ thống ‘exit()‘. Khi kết thúc, tiến trình có thể gửi trả dữ liệu về tiến trình cha và tất cả các tài nguyên đã cấp phát (bộ nhớ, file, thiết bị) sẽ được trả lại cho hệ thống để tái sử dụng.
Tiến trình cha cũng có thể chủ động kết thúc sự thực hiện của một tiến trình con thông qua lời gọi hệ thống (ví dụ: ‘TerminateProcess()‘ trong Windows hoặc


## Trang 46
<a id="p46"></a>

46 Quản lí tiến trình
‘abort()‘ trong UNIX-like). Các lý do mà tiến trình cha có thể kết thúc tiến trình con bao gồm:
- Tiến trình con sử dụng vượt quá mức tài nguyên đã được cấp phát.
- Nhiệm vụ được giao cho tiến trình con không còn cần thiết nữa.
- Tiến trình cha kết thúc, và hệ điều hành không cho phép tiến trình con tồn tại khi tiến trình cha không còn. Tình huống này được gọi là kết thúc tầng thác (cascading termination). Ví dụ, khi một người dùng đăng xuất khỏi hệ thống, tất cả các tiến trình mà người dùng đó tạo ra sẽ bị kết thúc.
Thao tác trên tiến trình trong Windows API)
Windows API cung cấp một tập hợp các hàm mạnh mẽ để quản lý tiến trình và luồng.
- CreateProcess(): Hàm này được sử dụng để tạo một tiến trình mới và luồng chính của nó. Nó có rất nhiều tham số, bao gồm:
- LPCTSTR lpApplicationName: Tên của module thực thi (chương trình).
- LPTSTR lpCommandLine: Tham số dòng lệnh để truyền cho chương trình.
- LPSECURITY_ATTRIBUTES lpProcessAttributes: Thuộc tính bảo mật cho tiến trình.
- LPSECURITY_ATTRIBUTES lpThreadAttributes: Thuộc tính bảo mật cho luồng chính của tiến trình.
- BOOL bInheritHandles: Cho phép tiến trình con kế thừa các thẻ (handle) từ tiến trình cha (ví dụ: các file đang mở, pipe).
- DWORD dwCreationFlags: Cờ tạo tiến trình (ví dụ: CREATE_NEW_CONSOLE để tạo một cửa sổ console mới).
- LPVOID lpEnvironment: Con trỏ tới khối môi trường cho tiến trình mới.
- LPCTSTR lpCurrentDirectory: Đường dẫn đầy đủ đến thư mục hiện tại của tiến trình.
- LPSTARTUPINFO lpStartupInfo: Một cấu trúc chứa thông tin chi tiết về giao diện khởi động cho tiến trình mới (ví dụ: kích thước cửa sổ, thuộc tính console).
- LPPROCESS_INFORMATION lpProcessInformation: Một cấu trúc nhận thông tin về tiến trình và luồng mới được tạo (ví dụ: PID, Thread ID, handle của tiến trình và luồng).


## Trang 47
<a id="p47"></a>

2.1 Tiến trình (Processes) 47
- TerminateProcess(HANDLE hProcess, UINT uExitCode): Hàm này dùng để kết thúc một tiến trình đã tồn tại. hProcess là thẻ (handle) của tiến trình cần kết thúc, và uExitCode là mã thoát.
- WaitForSingleObject(HANDLE hHandle, DWORD dwMilliseconds): Hàm này cho phép một tiến trình/luồng đợi cho đến khi một đối tượng được báo hiệu (signaled state) hoặc hết thời gian chờ. hHandle là thẻ của đối tượng cần đợi (ví dụ: tiến trình, luồng, sự kiện, semaphore), và dwMilliseconds là thời gian chờ (ví dụ: INFINITE để chờ vô hạn).
- WaitForMultipleObjects(DWORD nCount, const HANDLE *lpHandles,
BOOL bWaitAll, DWORD dwMilliseconds): Tương tự như
WaitForSingleObject(), nhưng cho phép đợi nhiều đối tượng cùng lúc. nCount là số lượng đối tượng cần đợi, lpHandles là mảng các thẻ đối tượng, và bWaitAll xác định có đợi tất cả các đối tượng (TRUE) hay chỉ một trong số chúng (FALSE) thay đổi trạng thái.
2.1.4 Hợp tác tiến trình (Process Cooperation)
Các tiến trình trong một hệ thống máy tính có thể được phân loại thành:
- Tiến trình tuần tự: Các tiến trình mà điểm bắt đầu của tiến trình này nằm sau điểm kết thúc của tiến trình kia. Chúng thực thi độc lập và theo thứ tự.
- Tiến trình song song (Concurrent Processes): Các tiến trình mà điểm bắt đầu của một tiến trình nằm giữa điểm bắt đầu và kết thúc của một tiến trình khác.
- Tiến trình độc lập: Không bị ảnh hưởng bởi hoặc không ảnh hưởng đến các tiến trình khác đang thực hiện trong hệ thống. Trạng thái của một tiến trình độc lập không bị chia sẻ với bất kỳ tiến trình nào khác.
- Tiến trình hợp tác: Ảnh hưởng đến hoặc chịu ảnh hưởng bởi các tiến trình khác đang thực hiện trong hệ thống. Các tiến trình hợp tác chia sẻ thông tin hoặc cùng làm việc để đạt được một mục tiêu chung.
Việc hợp tác tiến trình mang lại nhiều lợi ích:
- Chia sẻ thông tin: Cho phép nhiều người dùng cùng truy cập và sửa đổi dữ liệu (ví dụ: file dùng chung).


## Trang 48
<a id="p48"></a>

48 Quản lí tiến trình
- Tăng tốc độ tính toán: Bằng cách chia nhỏ một tác vụ lớn thành nhiều tác vụ con và thực hiện chúng song song (module hóa).
- Tiện dụng: Giúp người dùng dễ dàng thực hiện nhiều công việc cùng lúc (ví dụ: trình duyệt web tải trang trong khi vẫn cho phép cuộn).
Tuy nhiên, hợp tác tiến trình đòi hỏi một cơ chế cho phép truyền thông giữa các tiến trình (Interprocess Communication - IPC) để chúng có thể trao đổi dữ liệu và đồng bộ hóa các hoạt động của mình.
Bài toán người sản xuất - người tiêu thụ (Producer-Consumer)
Bài toán Producer-Consumer là một ví dụ kinh điển về hợp tác tiến trình. Hệ thống gồm hai tiến trình:
- Producer: Tạo ra các sản phẩm (dữ liệu).
- Consumer: Lấy và tiêu thụ các sản phẩm được producer sản xuất ra.
Ví dụ ứng dụng:
- Một chương trình in (producer) tạo ra các ký tự được bộ điều khiển máy in
(consumer) tiêu thụ.
- Trình dịch (compiler) (producer) tạo ra mã hợp ngữ, trình hợp ngữ (con- sumer/producer) tiêu thụ mã hợp ngữ rồi sản xuất ra mã máy.
Producer và Consumer hoạt động đồng thời, sử dụng một vùng đệm dùng chung
(Buffer) để chứa các sản phẩm. Producer điền sản phẩm vào vùng đệm, và consumer lấy sản phẩm ra.
- IN: Vị trí trống kế tiếp trong vùng đệm mà producer sẽ điền vào.
- OUT: Vị trí đầy đầu tiên trong vùng đệm mà consumer sẽ lấy ra.
- Counter: Số lượng sản phẩm hiện có trong vùng đệm.
Producer và Consumer phải được đồng bộ hóa để tránh các tình huống lỗi:
- Consumer không được cố gắng tiêu thụ một sản phẩm chưa được sản xuất
(khi buffer rỗng).


## Trang 49
<a id="p49"></a>

2.1 Tiến trình (Processes) 49
- Producer không được cố gắng đặt sản phẩm vào khi buffer đã đầy (nếu buffer có dung lượng hữu hạn).
Nếu vùng đệm có dung lượng vô hạn, consumer phải đợi khi buffer rỗng, nhưng producer không bao giờ phải đợi. Nếu vùng đệm có dung lượng hữu hạn (bounded buffer), consumer phải đợi khi buffer rỗng, và producer phải đợi khi buffer đầy. Việc quản lý biến ‘Counter‘ trong môi trường đa tiến trình mà không có đồng bộ hóa có thể dẫn đến điều kiện tranh chấp (race condition).
2.1.5 Truyền thông liên tiến trình (Interprocess Communication -
IPC)
IPC là tập hợp các cơ chế mà hệ điều hành cung cấp để cho phép các tiến trình trao đổi dữ liệu và đồng bộ hóa các hoạt động của chúng. Có hai mô hình cơ bản cho truyền thông liên tiến trình:
Mô hình bộ nhớ phân chia (Shared Memory)
Trong mô hình này, các tiến trình muốn truyền thông chia sẻ một vùng nhớ chính chung. Hệ điều hành thiết lập một vùng nhớ chung và các tiến trình có thể đọc và ghi trực tiếp vào vùng nhớ đó.
- Ưu điểm: Tốc độ truyền thông rất nhanh sau khi vùng nhớ chung được thiết lập, vì dữ liệu không cần phải sao chép qua kernel.
- Nhược điểm: Mã cài đặt để đảm bảo đồng bộ hóa (ví dụ: tránh race con- dition) trong vùng nhớ chung phải được viết tường minh bởi người lập trình ứng dụng. Đây là trách nhiệm của lập trình viên để đảm bảo tính toàn vẹn của dữ liệu.
- Ví dụ: Bài toán Producer-Consumer thường được cài đặt bằng mô hình bộ nhớ phân chia và một vùng đệm dùng chung. Các hàm ‘shm_open()‘, ‘mmap()‘ trong POSIX hoặc ‘CreateFileMapping()‘, ‘MapViewOfFile()‘ trong Windows được sử dụng để tạo và ánh xạ các đối tượng bộ nhớ dùng chung.
Mô hình truyền thông điệp (Message Passing)
Mô hình này cho phép các tiến trình trao đổi với nhau mà không cần thông qua việc sử dụng các biến phân chia trực tiếp. Thay vào đó, chúng gửi và nhận các thông điệp. Mô hình này thường được sử dụng trong các hệ thống phân tán, nơi các tiến


## Trang 50
<a id="p50"></a>

50 Quản lí tiến trình
trình truyền thông nằm trên các máy tính khác nhau (ví dụ: ứng dụng chat). Hệ điều hành đảm bảo việc truyền thông điệp một cách an toàn và hiệu quả.
Các thao tác cơ bản trong truyền thông điệp là:
- Send(message): Gửi một thông điệp. Thông điệp có thể có kích thước cố định hoặc thay đổi. Kích thước cố định dễ cài đặt ở mức hệ thống nhưng khó hơn cho lập trình ứng dụng; kích thước thay đổi ngược lại.
- Receive(message): Nhận một thông điệp.
Nếu hai tiến trình P và Q muốn trao đổi, chúng cần: (1) Thiết lập một liên kết truyền thông (vật lý/logic) giữa chúng; (2) Trao đổi các thông điệp nhờ các thao tác
‘send‘/‘receive‘.
Các vấn đề cài đặt liên kết truyền thông:
- Truyền thông trực tiếp: Các tiến trình phải gọi tên tiến trình nhận/gửi một cách tường minh. Ví dụ: ‘send(P, message)‘ (gửi thông báo tới P), ‘receive(Q, message)‘ (nhận thông báo từ Q).
- Các liên kết được thiết lập tự động.
- Một liên kết chỉ gắn với một cặp tiến trình truyền thông.
- Chỉ tồn tại một liên kết giữa mọi cặp tiến trình.
- Liên kết có thể là một chiều hoặc hai chiều (thường là hai chiều).
- Truyền thông gián tiếp: Các thông điệp được gửi/nhận tới/từ các hòm thư (mailboxes) hoặc cổng (ports). Mỗi hòm thư có một định danh duy nhất. Các tiến trình có thể trao đổi nếu chúng dùng chung một hòm thư.
- Các liên kết được thiết lập chỉ khi các tiến trình dùng chung hòm thư.
- Một liên kết (hòm thư) có thể được gắn với nhiều tiến trình.
- Mỗi cặp tiến trình có thể dùng chung nhiều liên kết truyền thông.
- Liên kết có thể một hay hai chiều.
- Các thao tác: Tạo hòm thư, hủy bỏ hòm thư, ‘send(A, msg)‘ (gửi một msg tới hòm thư A), ‘receive(A, msg)‘ (nhận một msg từ hòm thư A).
Vấn đề đồng bộ hóa trong truyền thông điệp: Truyền thông điệp có thể là chờ đợi (blocking) hoặc không chờ đợi (non-blocking).
- Truyền thông đồng bộ (Blocking):


## Trang 51
<a id="p51"></a>

2.1 Tiến trình (Processes) 51
- Blocking send: Tiến trình gửi thông báo và đợi cho tới khi thông điệp được nhận bởi tiến trình nhận hoặc được đặt vào hàng đợi (buffer) của hòm thư.
- Blocking receive: Tiến trình nhận phải đợi cho tới khi có thông báo để nhận.
- Truyền thông không đồng bộ (Non-blocking):
- Non-blocking send: Tiến trình gửi thông báo và tiếp tục làm việc ngay lập tức mà không chờ thông điệp được nhận.
- Non-blocking receive: Tiến trình nhận trả về ngay lập tức, có thể là một thông báo có giá trị (nếu có sẵn) hoặc một giá trị null (nếu không có thông báo).
Vùng đệm (Buffering) cho thông điệp: Các thông điệp trao đổi giữa các tiến trình thường được lưu trong một hàng đợi tạm thời.
- Khả năng chứa 0 (Zero capacity): Độ dài hàng đợi là 0. Không tồn tại thông điệp trong đường liên kết. Sender phải đợi cho tới khi thông điệp được nhận (blocking send).
- Khả năng chứa có giới hạn (Bound capacity): Hàng đợi có độ dài ‘n‘
(chứa nhiều nhất ‘n‘ thông điệp). Nếu hàng đợi không đầy, thông điệp sẽ được lưu vào trong vùng đệm và sender tiếp tục hoạt động bình thường. Nếu hàng đợi đầy, sender phải đợi cho tới khi có chỗ trống.
- Khả năng chứa không giới hạn (Unbound capacity): Sender không bao giờ phải đợi vì hàng đợi luôn có đủ chỗ.
Truyền thông trong hệ thống Client-Server)
Các cơ chế IPC này được áp dụng rộng rãi trong các hệ thống Client-Server:
- Socket: Được xem như một đầu mút (endpoint) cho truyền thông, qua đó các ứng dụng gửi/nhận dữ liệu qua mạng. Một socket bao gồm một cặp địa chỉ
IP và số cổng (port). Địa chỉ IP xác định máy chủ trong mạng, còn cổng xác định tiến trình tham gia trao đổi trên máy đó.
- Stream Socket: Dựa trên giao thức TCP/IP, cung cấp truyền dữ liệu đáng tin cậy, có thứ tự, và có kiểm soát luồng (flow control). Thích hợp cho truyền file.


## Trang 52
<a id="p52"></a>

52 Quản lí tiến trình
- Datagram Socket: Dựa trên giao thức UDP/IP, cung cấp truyền dữ liệu không đáng tin cậy, không có thứ tự và không có kiểm soát luồng.
Thích hợp cho các ứng dụng yêu cầu tốc độ cao và chấp nhận mất gói
(ví dụ: truyền video, game online).
- API như Winsock (Windows Sockets Application Programming
Interface) cung cấp các hàm như ‘socket()‘, ‘bind()‘, ‘listen()‘, ‘accept()‘,
‘connect()‘, ‘send()‘, ‘sendto()‘, ‘receive()‘, ‘recvfrom()‘, ‘closesocket()‘ để thiết lập và quản lý các kết nối socket.
- RPC (Remote Procedure Calls): Cho phép một tiến trình gọi một thủ tục (hàm) trên một máy chủ từ xa như thể nó là một thủ tục cục bộ. Hệ thống
RPC xử lý chi tiết về truyền thông mạng, đóng gói và giải gói tham số, ẩn giấu sự phân tán.
- RMI (Remote Method Invocation): Là cơ chế truyền thông tương tự RPC của Java, cho phép một đối tượng trong một máy ảo Java gọi các phương thức của một đối tượng trên một máy ảo Java khác, dù chúng ở trên cùng một máy hay các máy khác nhau.
2.2 Luồng thực thi
2.2.1 Giới thiệu về Luồng
Luồng có thể được hình dung là một chương trình đang thực hiện trong ngữ cảnh của một tiến trình. Trong khi tiến trình là một "thực thể nặng" (heavyweight process) với không gian địa chỉ riêng, luồng là một "thực thể nhẹ" (lightweight process) hoạt động bên trong không gian địa chỉ của tiến trình mẹ.
Động lực sử dụng đa luồng:
- Ví dụ Tính toán trên vector kích thước lớn: Thay vì tính toán tuần tự trên một vector ‘a[k] = b[k] * c[k]‘ cho ‘k‘ từ 0 đến ‘n-1‘, chúng ta có thể chia công việc thành nhiều phần nhỏ. Mỗi luồng sẽ xử lý một phần của vector, và trên các hệ thống đa vi xử lý, các luồng này có thể chạy song song, tăng tốc độ tính toán đáng kể.
- Ví dụ Ứng dụng Chat: Một ứng dụng chat cần đồng thời gửi và nhận tin nhắn. Nếu chỉ có một luồng, việc gửi tin nhắn có thể bị chặn trong khi chờ nhận tin hoặc ngược lại. Sử dụng đa luồng cho phép một luồng xử lý việc nhận


## Trang 53
<a id="p53"></a>

2.2 Luồng thực thi 53
tin (receive) và một luồng khác xử lý việc gửi tin (send) một cách song song, cải thiện tính tương tác.
- Ví dụ Trình xử lý văn bản (Word processor): Trong khi người dùng đang gõ văn bản (một luồng), các luồng khác có thể thực hiện các tác vụ nền như kiểm tra chính tả, tự động lưu, định dạng tài liệu, tải hình ảnh từ mạng mà không làm gián đoạn trải nghiệm của người dùng.
Khái niệm luồng: Một luồng là đơn vị sử dụng CPU cơ bản. Nó bao gồm:
- Định danh luồng (Thread ID): Một số duy nhất để xác định luồng.
- Bộ đếm chương trình (Program Counter): Lưu địa chỉ của lệnh tiếp theo sẽ được thực thi bởi luồng này.
- Tập các thanh ghi (Registers): Lưu trữ các giá trị của CPU mà luồng đang sử dụng.
- Không gian ngăn xếp (Stack Space): Một vùng ngăn xếp riêng biệt để lưu trữ các biến cục bộ và lịch sử lời gọi hàm của luồng.
Mặc dù mỗi luồng có các thành phần riêng, chúng lại chia sẻ các tài nguyên sau với các luồng khác trong cùng một tiến trình:
- Đoạn mã lệnh (Text section).
- Đoạn dữ liệu (Data section), bao gồm các đối tượng toàn cục và heap.
- Các tài nguyên hệ điều hành khác (ví dụ: các file đang mở, tín hiệu, ổ đĩa).
Như vậy, các luồng có thể thực hiện cùng một đoạn mã nhưng với các ngữ cảnh (tập thanh ghi, bộ đếm chương trình, stack) khác nhau. Đây là lý do luồng còn được gọi là tiến trình nhẹ (Lightweight Process - LWP). Một tiến trình luôn có ít nhất một luồng, thường là luồng chính sở hữu không gian stack ban đầu của tiến trình.
Tiến trình so với Luồng:
- Tiến trình: Có đoạn mã/dữ liệu/heap và không gian địa chỉ riêng. Phải có ít nhất một luồng. Thao tác khởi tạo và chuyển ngữ cảnh tốn kém. Bảo vệ tốt do có không gian địa chỉ riêng. Khi tiến trình kết thúc, tất cả tài nguyên (bao gồm các luồng của nó) sẽ được thu hồi.


## Trang 54
<a id="p54"></a>

54 Quản lí tiến trình
- Luồng: Không có đoạn dữ liệu hay heap riêng, mà chia sẻ với tiến trình mẹ.
Luồng không đứng riêng lẻ mà luôn nằm trong một tiến trình. Có thể tồn tại nhiều luồng trong mỗi tiến trình, các luồng này chia sẻ mã/dữ liệu/heap, I/O nhưng có ngăn xếp và tập thanh ghi riêng. Thao tác khởi tạo và chuyển ngữ cảnh luồng ít tốn kém hơn nhiều. Do chia sẻ không gian địa chỉ chung, cần có cơ chế đồng bộ hóa để bảo vệ dữ liệu. Khi một luồng kết thúc, chỉ stack của nó được thu hồi, các tài nguyên chia sẻ vẫn được giữ lại cho các luồng khác.
Lợi ích của lập trình đa luồng:
- Tăng tính đáp ứng với người dùng: Cho phép một chương trình vẫn tiếp tục thực hiện ngay cả khi một phần của nó đang chờ đợi (bị block) hoặc đang thực hiện tính toán tăng cường. Người dùng vẫn có thể tương tác với ứng dụng trong khi các tác vụ nền đang được xử lý.
- Chia sẻ tài nguyên: Các luồng trong cùng một tiến trình chia sẻ bộ nhớ và các tài nguyên khác của tiến trình đó. Điều này rất tốt cho các thuật toán song song sử dụng chung các cấu trúc dữ liệu. Trao đổi thông tin giữa các luồng thông qua bộ nhớ phân chia hiệu quả hơn nhiều so với truyền thông liên tiến trình (IPC) giữa các tiến trình riêng biệt.
- Tính kinh tế: Các thao tác khởi tạo, hủy bỏ và chuyển ngữ cảnh giữa các luồng thường ít tốn kém hơn nhiều so với các thao tác tương tự trên tiến trình.
Việc này cũng cho phép minh họa được tính song song trên bộ xử lý đơn nhân do thời gian chuyển đổi CPU nhanh (thực tế chỉ một luồng thực hiện tại một thời điểm nhưng cảm giác là song song).
- Sử dụng kiến trúc nhiều vi xử lý: Trên các hệ thống có nhiều nhân CPU
(multicore processors), lập trình đa luồng cho phép các luồng thực sự chạy song song trên các nhân khác nhau, khai thác tối đa sức mạnh tính toán của phần cứng.
2.2.2 Mô hình đa luồng
Hệ điều hành có thể hỗ trợ luồng ở mức người dùng (User-Level Threads - ULTs) hoặc mức nhân (Kernel-Level Threads - KLTs), hoặc kết hợp cả hai. Điều này dẫn đến các mô hình đa luồng khác nhau:


## Trang 55
<a id="p55"></a>

2.2 Luồng thực thi 55
Luồng mức người dùng (User-Level Threads - ULT)
Trong mô hình này, việc quản lý các luồng (tạo, hủy, điều phối, lưu/khôi phục ngữ cảnh) được thực hiện hoàn toàn bởi chương trình ứng dụng thông qua một thư viện luồng. Nhân hệ điều hành không biết gì về sự tồn tại của các luồng này; nó coi toàn bộ tiến trình là một đơn vị thực thi duy nhất.
- Ưu điểm: Nhanh chóng trong việc tạo và quản lý luồng vì không cần sự can thiệp của kernel.
- Nhược điểm: Khi một luồng trong tiến trình rơi vào trạng thái chờ đợi (ví dụ: chờ I/O), toàn bộ tiến trình đó sẽ bị chặn theo, khiến các luồng khác trong cùng tiến trình cũng không thể chạy, ngay cả khi CPU sẵn sàng. Điều này làm mất đi ưu điểm của đa luồng và không thể tận dụng được các hệ thống đa vi xử lý.
Luồng mức hệ thống (Kernel-Level Threads - KLT)
Trong mô hình này, nhân hệ điều hành duy trì thông tin về cả tiến trình và các luồng của nó. Việc quản lý luồng được thực hiện bởi kernel.
- Ưu điểm: Khi một luồng chờ đợi I/O, các luồng khác trong cùng tiến trình vẫn có thể tiếp tục thực thi. Trên các hệ thống đa vi xử lý, nhân có thể điều phối các luồng đến các CPU khác nhau để chạy song song thực sự.
- Nhược điểm: Chậm hơn trong việc tạo và quản lý luồng so với ULTs vì mỗi thao tác đều đòi hỏi lời gọi hệ thống (system call) và sự can thiệp của kernel.
- Ví dụ: Các hệ điều hành hiện đại như Windows NT/2000/XP, Linux, macOS đều sử dụng KLT.
Các mô hình ánh xạ đa luồng
Nhiều hệ thống hỗ trợ cả luồng mức người dùng và luồng mức hệ thống, dẫn đến các mô hình ánh xạ giữa chúng:
- Mô hình nhiều-một: Ánh xạ nhiều luồng mức người dùng tới một luồng mức hệ thống duy nhất. Việc quản lý luồng được thực hiện trong không gian người dùng.
- Ưu điểm: Hiệu quả, cho phép tạo số lượng lớn luồng mức người dùng.


## Trang 56
<a id="p56"></a>

56 Quản lí tiến trình
- Nhược điểm: Toàn bộ tiến trình sẽ bị khóa nếu một luồng bị khóa.
Không thể chạy song song trên các máy đa vi xử lý vì tại một thời điểm, chỉ một luồng nhân có thể truy cập kernel. Mô hình này thường được sử dụng trong các hệ điều hành không hỗ trợ luồng hệ thống.
- Mô hình một-một: Ánh xạ mỗi luồng mức người dùng tới một luồng mức hệ thống riêng biệt.
- Ưu điểm: Cho phép các luồng khác thực thi khi một luồng bị khóa. Cho phép thực hiện song song đa luồng thực sự trên các máy đa vi xử lý.
- Nhược điểm: Việc tạo một luồng mức người dùng đòi hỏi tạo một luồng mức hệ thống tương ứng, gây ra chi phí cao hơn. Điều này có thể ảnh hưởng đến hiệu năng của ứng dụng và giới hạn số lượng luồng mà hệ thống hỗ trợ. Windows NT/2000/XP là một ví dụ sử dụng mô hình này.
- Mô hình nhiều-nhiều: Ánh xạ nhiều luồng mức người dùng tới một số lượng nhỏ hơn hoặc bằng các luồng mức hệ thống. Số lượng luồng kernel có thể được xác định động tùy theo máy hoặc ứng dụng.
- Ưu điểm: Kết hợp ưu điểm của cả hai mô hình trên. Cho phép tạo nhiều luồng mức ứng dụng tùy ý. Các luồng kernel tương ứng có thể chạy song song trên hệ thống đa vi xử lý. Nếu một luồng bị khóa, kernel vẫn có thể cho phép các luồng khác thực thi.
- Ví dụ: Một số phiên bản UNIX sử dụng mô hình này.
2.2.3 Cài đặt luồng với Windows)
Windows API cung cấp các hàm mạnh mẽ để làm việc với luồng.
Một số hàm với luồng trong WIN32 API:
- CreateThread(): Hàm này tạo một luồng mới để thực thi trong không gian địa chỉ của tiến trình gọi.
- LPSECURITY_ATTRIBUTES lpThreadAttributes: Con trỏ tới cấu trúc an ninh, quyết định thẻ trả về có thể được kế thừa hay không.
- DWORD dwStackSize: Kích thước ban đầu của stack cho luồng mới.
- LPTHREAD_START_ROUTINE lpStartAddress: Con trỏ tới hàm mà luồng mới sẽ thực thi.


## Trang 57
<a id="p57"></a>

2.2 Luồng thực thi 57
- LPVOID lpParameter: Con trỏ tới các biến (tham số) được truyền cho hàm của luồng.
- DWORD dwCreationFlags: Cờ tạo luồng, ví dụ: CREATE_SUSPENDED (luồng ở trạng thái tạm ngừng) hoặc ‘0‘ (luồng được thực hiện ngay lập tức).
- LPDWORD lpThreadId: Biến nhận định danh (ID) của luồng mới được tạo.
Hàm trả về thẻ (handle) của luồng mới hoặc NULL nếu tạo luồng thất bại.
Java Threads: Trong Java, luồng được cài đặt bằng cách:
- Mở rộng lớp Thread (kế thừa ‘java.lang.Thread‘).
- Hoặc cài đặt giao diện Runnable (‘java.lang.Runnable‘).
Các luồng Java được quản lý bởi Máy ảo Java (Java Virtual Machine - JVM). Mỗi luồng Java có một phương thức ‘run()‘ chứa mã lệnh sẽ được thực thi. Để bắt đầu một luồng, người ta gọi phương thức ‘start()‘. Phương thức này sẽ cấp phát vùng nhớ và khởi tạo một luồng mới trong JVM, sau đó gọi phương thức ‘run()‘. Các trạng thái của luồng Java cũng tương tự như tiến trình: New, Runnable, Running,
Blocked, Terminated.
2.2.4 Vấn đề đa luồng (Multithreading Issues)
Mặc dù lập trình đa luồng mang lại nhiều lợi ích, nó cũng giới thiệu những thách thức đáng kể, đặc biệt là khi nhiều luồng truy cập và sửa đổi dữ liệu dùng chung.
Vấn đề chính là điều kiện tranh chấp (race condition).
Ví dụ minh họa điều kiện tranh chấp: Giả sử có hai biến toàn cục dùng chung ‘int x = 0, y = 1;‘ và hai luồng ‘T1‘, ‘T2‘ thực thi đồng thời các đoạn mã sau:
// Luồng T1
void T1() {
while(1) {
x = y + 1;
printf("%4d", x);
}
}
// Luồng T2
void T2() {


## Trang 58
<a id="p58"></a>

58 Quản lí tiến trình
while(1) {
y = 2;
y = y * 2;
}
}
Nếu các luồng này thực thi song song, kết quả của ‘x‘ và ‘y‘ sẽ phụ thuộc vào trật tự thực hiện xen kẽ của các lệnh.
- Nếu ‘T1‘ chạy trước ‘T2‘ hoàn toàn: ‘x‘ sẽ luôn là ‘y+1‘. Nếu ‘y‘ ban đầu là
‘1‘, ‘x‘ sẽ là ‘2‘. Sau đó ‘T2‘ chạy và ‘y‘ trở thành ‘4‘.
- Nếu ‘T2‘ chạy xong ‘y=2‘, sau đó ‘T1‘ chạy ‘x=y+1‘ (tức là ‘x=2+1=3‘). Sau đó ‘T2‘ chạy tiếp ‘y=y*2‘ (tức là ‘y=4‘).
- Hoặc ‘T2‘ chạy xong ‘y=y*2‘ (tức là ‘y=4‘), sau đó ‘T1‘ chạy ‘x=y+1‘ (tức là
‘x=4+1=5‘).
Kết quả thực hiện của các luồng song song (giá trị của ‘x‘) sẽ không xác định và phụ thuộc hoàn toàn vào trật tự truy nhập biến dùng chung (‘y‘) giữa chúng. Đây chính là điều kiện tranh chấp. Để tránh những lỗi khó đoán này, các lập trình viên phải sử dụng các cơ chế đồng bộ hóa để kiểm soát quyền truy cập vào dữ liệu dùng chung. Các cơ chế đồng bộ hóa sẽ được thảo luận chi tiết trong các chương sau.
2.3 Điều phối CPU (CPU Scheduling)
Điều phối CPU là một chức năng cốt lõi của hệ điều hành đa chương trình, quyết định tiến trình nào sẽ được cấp CPU tiếp theo và trong bao lâu. Mục tiêu là tối ưu hóa việc sử dụng CPU và cải thiện trải nghiệm người dùng.
2.3.1 Các tiêu chuẩn đánh giá)
Để đánh giá hiệu quả của các thuật toán điều phối CPU, chúng ta sử dụng các tiêu chuẩn sau:
- Sử dụng CPU (CPU Utilization): Tỷ lệ phần trăm thời gian CPU bận rộn. Mục tiêu là tối đa hóa giá trị này (thường từ 40%-90%).
- Thông lượng (Throughput): Số lượng tiến trình hoàn thành mỗi đơn vị thời gian. Mục tiêu là tối đa hóa thông lượng.


## Trang 59
<a id="p59"></a>

2.3 Điều phối CPU (CPU Scheduling) 59
- Thời gian quay vòng (Turnaround Time): Tổng thời gian từ khi một tiến trình được gửi đến hệ thống cho đến khi nó hoàn thành, bao gồm thời gian chờ đợi trong hàng đợi sẵn sàng, thời gian thực thi trên CPU, và thời gian thực hiện I/O. Mục tiêu là tối thiểu hóa giá trị này.
- Thời gian chờ (Waiting Time): Tổng thời gian mà một tiến trình dành để chờ đợi trong hàng đợi sẵn sàng. Mục tiêu là tối thiểu hóa thời gian chờ.
- Thời gian phản hồi (Response Time): Thời gian từ khi một yêu cầu được gửi đến cho đến khi phản hồi đầu tiên được tạo ra (ví dụ: bắt đầu hiển thị kết quả trên màn hình). Đối với các hệ thống tương tác, đây là một tiêu chuẩn quan trọng để đánh giá mức độ tương tác của hệ thống. Mục tiêu là tối thiểu hóa thời gian phản hồi.
2.3.2 Các thuật toán điều phối)
Có nhiều thuật toán điều phối CPU khác nhau, mỗi thuật toán có những ưu và nhược điểm riêng, phù hợp với các loại hệ thống và yêu cầu khác nhau. Các thuật toán này có thể là:
- First-Come, First-Served (FCFS): Tiến trình đến trước được phục vụ trước. Đơn giản nhưng có thể gây ra hiệu ứng "convoy effect" (tiến trình dài giữ CPU lâu, khiến các tiến trình ngắn phải chờ).
- Shortest-Job-First (SJF): Ưu tiên tiến trình có thời gian thực thi CPU ước tính ngắn nhất. Tối ưu hóa thời gian chờ trung bình, nhưng khó ước tính chính xác thời gian thực thi. Có thể là không chiếm quyền (non-preemptive) hoặc chiếm quyền (preemptive - còn gọi là Shortest-Remaining-Time-First).
- Priority Scheduling: Mỗi tiến trình được gán một độ ưu tiên, CPU được cấp cho tiến trình có độ ưu tiên cao nhất. Vấn đề là có thể xảy ra đói (starvation) cho các tiến trình có độ ưu tiên thấp.
- Round Robin (RR): Mỗi tiến trình được cấp một "quantum" (lát cắt thời gian) CPU cố định. Nếu tiến trình không hoàn thành trong quantum đó, nó bị chiếm quyền và chuyển về cuối hàng đợi sẵn sàng. Phù hợp cho hệ thống phân chia thời gian, đảm bảo phản hồi tương đối nhanh.
- Multilevel Queue Scheduling: Hàng đợi sẵn sàng được chia thành nhiều hàng đợi riêng biệt, mỗi hàng đợi cho một loại tiến trình (ví dụ: foreground và background). Mỗi hàng đợi có thuật toán điều phối riêng và độ ưu tiên riêng.


## Trang 60
<a id="p60"></a>

60 Quản lí tiến trình
- Multilevel Feedback Queue Scheduling: Tương tự như multilevel queue, nhưng cho phép tiến trình di chuyển giữa các hàng đợi khác nhau dựa trên hành vi của nó (ví dụ: tiến trình sử dụng CPU quá lâu có thể bị hạ độ ưu tiên).
2.3.3 Điều phối đa vi xử lý)
Với sự phát triển của các hệ thống đa vi xử lý (multiprocessor systems) và đa nhân (multicore processors), việc điều phối CPU trở nên phức tạp hơn.
- Hệ thống đa xử lý đối xứng: Mỗi bộ xử lý (CPU) tự điều phối công việc từ một hàng đợi sẵn sàng chung. Tất cả các CPU đều bình đẳng và có khả năng truy cập tất cả các tài nguyên hệ thống. SMP cung cấp khả năng cân bằng tải và chịu lỗi (nếu một CPU hỏng, hệ thống vẫn hoạt động), nhưng đặt ra thách thức về đồng bộ hóa khi nhiều CPU cùng truy cập và sửa đổi các cấu trúc dữ liệu chung (ví dụ: hàng đợi sẵn sàng).
- Hệ thống đa xử lý không đối xứng: Một bộ xử lý chính (master processor) chịu trách nhiệm xử lý tất cả các quyết định điều phối, quản lý tài nguyên và các hoạt động I/O. Các bộ xử lý khác (slave processors) chỉ thực hiện các tác vụ theo lệnh của master. Mô hình này đơn giản hơn trong việc cài đặt đồng bộ hóa nhưng có nhược điểm là master processor có thể trở thành điểm thắt cổ chai và là điểm lỗi đơn.
- Tính liên kết của bộ xử lý: Một tiến trình/luồng có xu hướng chạy trên cùng một CPU nơi nó đã chạy trước đó để tận dụng dữ liệu trong bộ đệm
(cache) của CPU đó.
- Soft Affinity: Hệ điều hành cố gắng giữ một tiến trình/luồng trên cùng một CPU nhưng không đảm bảo.
- Hard Affinity: Người dùng hoặc hệ điều hành có thể chỉ định rõ ràng một tiến trình/luồng chỉ được chạy trên một tập hợp CPU cụ thể.
- Cân bằng tải: Trong các hệ thống SMP, để đảm bảo không có CPU nào bị quá tải trong khi các CPU khác rảnh rỗi, các kỹ thuật cân bằng tải được sử dụng:
- Push Migration: Một tác vụ chạy định kỳ trên một CPU sẽ kiểm tra tải trên các CPU khác. Nếu tìm thấy một CPU bị quá tải, nó sẽ "đẩy" các tiến trình từ CPU quá tải sang các CPU ít tải hơn.


## Trang 61
<a id="p61"></a>

2.3 Điều phối CPU (CPU Scheduling) 61
- Pull Migration: Các CPU rảnh rỗi sẽ "kéo" các tiến trình từ các hàng đợi của các CPU bận rộn.
- Điều phối trên bộ xử lý đa nhân: Với CPU có nhiều nhân, việc điều phối cần xem xét cấu trúc cache của từng nhân. Các hệ thống siêu phân luồng
(hyper-threading) cho phép một nhân vật lý thực hiện nhiều luồng logic, cải thiện hiệu suất nhưng cũng tăng thêm độ phức tạp trong điều phối.
Bài tập
Bài 2.1: Mô tả sự khác biệt giữa các kiểu lập lịch short-term, medium-term và long-term.
Bài 2.2: Mô tả cơ chế chuyển đổi ngữ cảnh từ phục vụ tiến trình này sang tiến trình khác trong hệ thống hệ điều hành.
Bài 2.3: Tìm hiểu cơ chế RPC và đưa ra tính chất của cơ chế này cần đảm bảo là gì? Giải thích chi tiết.
Bài 2.4: Nêu các ưu và nhược điểm của các mô hình truyền thông trong hệ thống:
(a) Giao tiếp đối xứng và bất đối xứng.
(b) Sử dụng bộ đệm.
(c) Bản sao và tham chiếu.
(d) Gửi thông điệp với kích thước cố định và kích thước thay đổi.
Bài 2.5: Hãy cho biết kết quả in ra màn hình của đoạn chương trình sau:
#include <sys/types.h>
#include <stdio.h>
#include <unistd.h>
int value = 5;
int main()
{
pid t pid;
pid = fork();
if (pid == 0) { /* child process */
value += 15;


## Trang 62
<a id="p62"></a>

62 Quản lí tiến trình
return 0;
}
else if (pid > 0) { /* parent process */
wait(NULL);
printf("PARENT: value = %d",value); /* LINE A */
return 0;
}
}
Bài 2.6: Với chương trình trong Bài 2.5, hỏi có bao nhiêu tiến trình được tạo ra gồm cả tiến trình cha ban đầu.
Bài 2.7: Các phiên bản đầu tiên của hệ điều hành di động iOS của Apple không cung cấp cơ chế đa nhiệm. Nêu các nhược điểm của phiên bản hệ điều hành này.
Bài 2.8: Khi một tiến trình tạo một tiến trình mới sử dụng hàm fork(), những thành phần nào của chương trình được chia sẻ giữa tiến trình cha và tiến trình con?
Bài 2.9: Xây dựng chương trình tạo cây tiến trình trong hệ thống Linux, hoặc
Android. Hãy sử dụng lệnh ps − ael, và man ps để biết thêm cách dùng lệnh ps.
Bài 2.10: Mô hình đa luồng sử dụng nhiều luồng cấp người dùng có thể đạt được hiệu suất tốt hơn trên hệ thống đa xử lý so với hệ thống một bộ xử lý không?
Giải thích.
Bài 2.11: Nêu các đặc điểm phân biệt giữa user-level threads và kernel-level threads là gì? Trong những trường hợp nào thì loại kiến trúc này tốt hơn kiến trúc kia?
Bài 2.12: Mô tả quá trình nhân hệ điều hành thực hiện để chuyển đổi ngữ cảnh giữa luồng trong kiến trúc kernel-level threads.
Bài 2.13: Những tài nguyên nào được sử dụng khi một luồng được tạo? Chúng khác với những tài nguyên được sử dụng khi một tiến trình được tạo như thế nào?
Bài 2.14: Viết chương trình C đa luồng tính toán các giá trị trên một danh sách số nguyên. Dữ liệu số nguyên được đọc từ tập tin (hoặc nhập vào từ bàn phím), và chương trình sẽ tạo ra ba luồng. Luồng một xác định giá trị trung bình của các số,
Luồng hai xác định giá trị lớn nhất và luồng ba sẽ xác định giá trị nhỏ nhất.
Bài 2.15: Dãy Fibonacci là một chuỗi số 0, 1, 1, 2, 3, 5, 8, .... Viết một chương trình C đa luồng tạo ra dãy Fibonacci. Chương trình này tạo một luồng con tính toán số Fibonacci rồi đưa số vào vị trí chuỗi được chia sẻ với các luồng khác. Khi luồng con kết thúc, luồng cha sẽ xuất ra chuỗi được tạo bởi luồng con.
Bài 2.16: Thuật toán lập lịch CPU xác định thứ tự thực thi của các tiến trình


## Trang 63
<a id="p63"></a>

2.3 Điều phối CPU (CPU Scheduling) 63
đã được lập lịch. Cho n tiến trình cần được lập lịch trên một bộ xử lý, có bao nhiêu lịch trình khác nhau có thể có? Đưa ra công thức theo n.
Bài 2.17: Giải thích sự khác biệt giữa lập lịch ưu tiên (preemptive scheduling) và không ưu tiên (nonpreemptive scheduling).
Bài 2.18: Trong hệ thống xuất hiện các tiến trình được kích hoạt tại các thời điểm chỉ định, và mỗi tiến trình hoạt động trong khoảng thời gian như trong bảng.
Hãy sử dụng thuật toán lập lịch để đưa ra trình tự thực hiện của các tiến trình (đơn vị thời gian là ms):
Tiến trình Thời điểm kích hoạt Thời gian hoạt động
P1 0.0 8
P2 0.4 4
P3 1.0 1
Bảng 2.1: Danh sách thông tin các tiến trình
Bài 2.19: Trong hệt thống xuất hiện tập các tiến trình sau, tính thời gian
CPU hoạt động theo đơn vị ms. Các tiến trình được giả định đã đến theo thứ tự
Tiến trình Thời gian hoạt động Mức độ ưu tiên
P1 2 2
P2 1 1
P3 8 4
P4 4 2
P5 5 3
Bảng 2.2: Danh sách thông tin các tiến trình
P1, P2, P3, P4, P5, tất cả tại thời điểm 0.
(a) Vẽ biểu đồ Gantt minh họa việc thực thi các tiến trình này bằng cách sử dụng các thuật toán lập lịch sau: FCFS, SJF, ưu tiên(số ưu tiên lớn hơn tức là mức ưu tiên cao hơn) và RR (quantum = 2).
(b) Tính thời gian hoàn thành (turnaround time) của mỗi tiến trình cho mỗi thuật toán lập lịch?
Bài 2.20: Trong hệ thống xuất hiện các tiến trình theo trình tự bảng sau:
Đối với các thuật toán lập lịch sau, hãy tính thời gian hoàn thành trung bình và thời gian chờ trung bình. Đối với lập lịch Round-Robin, thời gian lượng tử (time quantum) là 10 đơn vị.


## Trang 64
<a id="p64"></a>

64 Quản lí tiến trình
Tiến trình Thời điểm kích hoạt Thời gian hoạt động Mức độ ưu tiên
P1 0 5 14
P2 1 6 2
P3 2 3 1
P4 3 1 3
P5 4 5 5
Bảng 2.3: Danh sách thông tin các tiến trình
(a) Vẽ biểu đồ Gantt biểu thị thứ tự lập lịch của các tiến trình?
(b) Tính thời gian hoàn thành của mỗi tiến trình?
(c) Tính thời gian chờ đợi của mỗi tiến trình?


## Trang 65
<a id="p65"></a>

Chương 3
Tài nguyên găng và điều độ tiến
trình
3.1 Khái niệm tài nguyên găng . . . . . . . . . . . . . . . . . 65
3.2 Các công cụ điều độ . . . . . . . . . . . . . . . . . . . . . . 68
3.3 Ví dụ về điều độ tiến trình . . . . . . . . . . . . . . . . . . 77
3.4 Bế tắc (Deadlocks) . . . . . . . . . . . . . . . . . . . . . . 85
3.5 Xử lý bế tắc . . . . . . . . . . . . . . . . . . . . . . . . . . 88
Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 96
3.1 Khái niệm tài nguyên găng
Trong một hệ điều hành đa nhiệm, nhiều tiến trình hoặc luồng có thể hoạt động đồng thời và chia sẻ các tài nguyên chung của hệ thống. Khi các tiến trình này cùng truy cập và sửa đổi một tài nguyên dùng chung, có thể phát sinh các vấn đề về tính toàn vẹn dữ liệu và trật tự thực thi. Để đảm bảo hoạt động đúng đắn của hệ thống, cần có các cơ chế để điều phối quyền truy cập vào các tài nguyên này.
3.1.1 Định nghĩa
Tài nguyên là tất cả những gì cần thiết cho việc thực hiện một tiến trình, bao gồm các thành phần vật lý (CPU, bộ nhớ, thiết bị I/O) và logic (file, cấu trúc dữ liệu dùng chung).
Tài nguyên găng (Critical Resource) là tài nguyên có khả năng sử dụng


## Trang 66
<a id="p66"></a>

66 Tài nguyên găng và điều độ tiến trình chung bị hạn chế. Điều này có nghĩa là tại một thời điểm, chỉ một số lượng giới hạn các tiến trình (hoặc thậm chí chỉ một) có thể truy cập tài nguyên đó. Tài nguyên găng có thể là một thiết bị vật lý (ví dụ: máy in) hoặc dữ liệu dùng chung (ví dụ:
một biến toàn cục, một tập tin).
Vấn đề phát sinh khi nhiều tiến trình hoặc luồng cùng muốn truy cập một tài nguyên găng. Nếu không có cơ chế điều độ phù hợp, việc dùng chung tài nguyên găng có thể dẫn đến việc không đảm bảo tính toàn vẹn dữ liệu, gây ra các lỗi không mong muốn và khó gỡ rối. Vì vậy, đòi hỏi phải có cơ chế đồng bộ hóa các tiến trình.
3.1.2 Điều kiện cạnh tranh (Race Condition)
Điều kiện cạnh tranh là một tình trạng trong đó kết quả của việc nhiều tiến trình (hoặc luồng) cùng truy nhập tới dữ liệu phân chia (tài nguyên găng) phụ thuộc vào trật tự thực hiện xen kẽ của các truy nhập đó. Tức là, kết quả cuối cùng là không xác định và có thể thay đổi mỗi khi chương trình được chạy lại. Điều này làm cho chương trình trở nên không xác định (nondeterministic) và cực kỳ khó kiểm soát.
Ví dụ minh họa: Giả sử có hai biến toàn cục dùng chung int x = 0, y = 1;
và hai luồng T1, T2 thực thi đồng thời các đoạn mã sau:
// Luồng T1
void T1() {
while(1) {
x = y + 1;
printf("%4d", x);
}
}
// Luồng T2
void T2() {
while(1) {
y = 2;
y = y * 2;
}
}
Nếu luồng T1 và T2 chạy song song, giá trị cuối cùng của x có thể là 2, 3 hoặc 5 tùy thuộc vào trật tự CPU chuyển đổi giữa hai luồng trong quá trình truy cập biến y.


## Trang 67
<a id="p67"></a>

3.1 Khái niệm tài nguyên găng 67
- Nếu T1 đọc ‘y‘ (giá trị 1), sau đó T2 chạy ‘y=2; y=y*2;‘ (y trở thành 4), rồi
T1 tính ‘x=1+1=2‘.
- Nếu T2 chạy ‘y=2;‘, sau đó T1 đọc ‘y‘ (giá trị 2) và tính ‘x=2+1=3‘, sau đó
T2 chạy tiếp ‘y=y*2;‘ (y trở thành 4).
- Nếu T2 chạy ‘y=2; y=y*2;‘ hoàn tất (y trở thành 4), sau đó T1 đọc ‘y‘ (giá trị 4) và tính ‘x=4+1=5‘.
Để ngăn ngừa điều kiện cạnh tranh, cần phải đồng bộ hóa các tiến trình thực hiện đồng thời, đảm bảo rằng chỉ một tiến trình được phép truy nhập tới dữ liệu phân chia tại một thời điểm. Đoạn lệnh truy nhập tới dữ liệu phân chia trong các tiến trình phải thực hiện theo một thứ tự được kiểm soát.
3.1.3 Đoạn găng (Critical Section)
Đoạn găng (Critical Section) là một đoạn chương trình trong đó các tiến trình truy cập và thao tác trên dữ liệu dùng chung (tài nguyên găng). Khi nhiều tiến trình sử dụng tài nguyên găng, việc điều độ là cần thiết. Mục tiêu chính là đảm bảo rằng tại một thời điểm bất kỳ, không có quá một tiến trình được phép thực hiện trong đoạn găng của nó. Điều này còn được gọi là loại trừ lẫn nhau (mutual exclusion).
Cấu trúc tổng quát của một tiến trình khi xử lý đoạn găng: Một tiến trình thường có cấu trúc vòng lặp như sau:
do {
// Phần vào (Entry Section): Yêu cầu quyền vào đoạn găng
// {Đoạn găng của tiến trình} (Critical Section)
// Phần ra (Exit Section): Giải phóng quyền truy cập đoạn găng
// {Phần còn lại của tiến trình} (Remainder Section)
} while(1);
- Phần vào (Entry Section): Đoạn mã mà tiến trình thực hiện để yêu cầu quyền vào đoạn găng. Nếu đoạn găng đang bị chiếm dụng, tiến trình sẽ phải đợi ở đây.
- Đoạn găng (Critical Section): Đoạn mã thực sự truy cập và thao tác trên tài nguyên găng.
- Phần ra (Exit Section): Đoạn mã mà tiến trình thực hiện để thông báo rằng nó đã thoát khỏi đoạn găng và giải phóng tài nguyên.


## Trang 68
<a id="p68"></a>

68 Tài nguyên găng và điều độ tiến trình
- Phần còn lại (Remainder Section): Các đoạn mã còn lại của tiến trình không liên quan đến việc truy cập tài nguyên găng.
3.1.4 Yêu cầu của chương trình điều độ (Solution to Critical-
Section Problem)
Để một giải pháp cho bài toán đoạn găng được coi là đúng, nó phải thỏa mãn ba yêu cầu sau:
- Loại trừ lẫn nhau (Mutual Exclusion): Tại bất kỳ thời điểm nào, nếu một tiến trình đang thực hiện trong đoạn găng của nó, thì không một tiến trình nào khác được phép vào đoạn găng của chúng. Đây là yêu cầu cơ bản nhất.
- Tiến triển (Progress): Nếu không có tiến trình nào đang thực hiện trong đoạn găng và có một số tiến trình đang chờ đợi để vào đoạn găng, thì chỉ những tiến trình không nằm trong phần còn lại của chúng mới có thể tham gia vào việc ra quyết định xem tiến trình nào sẽ được vào đoạn găng tiếp theo. Và việc ra quyết định này không được trì hoãn vô hạn. Nói cách khác, tài nguyên găng còn khả năng phục vụ và có tiến trình muốn vào đoạn găng, thì tiến trình đó phải được cấp quyền sử dụng tài nguyên găng trong một khoảng thời gian hữu hạn.
- Chờ đợi hữu hạn (Bounded Waiting): Sau khi một tiến trình đưa ra yêu cầu vào đoạn găng và trước khi yêu cầu đó được cấp, phải có một giới hạn về số lần mà các tiến trình khác được phép vào đoạn găng của chúng. Nghĩa là, nếu tài nguyên găng hết khả năng phục vụ và vẫn tồn tại tiến trình muốn vào đoạn găng, thì tiến trình đó phải được xếp hàng chờ và cuối cùng sẽ được vào đoạn găng. Tình trạng đói (starvation) cần được ngăn chặn.
3.2 Các công cụ điều độ
Các công cụ điều độ (synchronization tools) được sử dụng để giải quyết bài toán đoạn găng và đảm bảo tính toàn vẹn dữ liệu trong môi trường đa nhiệm. Chúng có thể được phân loại thành các công cụ cấp thấp (thường yêu cầu hỗ trợ phần cứng) và cấp cao (thường được xây dựng dựa trên các công cụ cấp thấp).


## Trang 69
<a id="p69"></a>

3.2 Các công cụ điều độ 69
3.2.1 Phương pháp khóa trong (Software-based Solutions)
Phương pháp khóa trong là các giải pháp chỉ sử dụng phần mềm để đồng bộ hóa. Các giải pháp này thường phức tạp và dễ mắc lỗi khi cố gắng đáp ứng đủ ba yêu cầu về loại trừ lẫn nhau, tiến triển và chờ đợi hữu hạn.
Nguyên tắc: Mỗi tiến trình sử dụng một biến boolean (cờ, flag) hoặc một byte trong vùng nhớ chung làm khóa. Khi một tiến trình muốn vào đoạn găng, nó sẽ kiểm tra trạng thái của khóa. Nếu khóa đang "mở" (tài nguyên tự do), tiến trình sẽ
"đóng" khóa (chiếm tài nguyên) và vào đoạn găng. Khi thoát khỏi đoạn găng, nó sẽ
"mở" khóa.
Thuật toán đơn giản (ví dụ): Với hai tiến trình P1 và P2, và biến chia sẻ boolean C1, C2; được khởi tạo là ‘false‘.
// Process P1
do {
while(C2 == true); // Đợi P2 mở khóa
C1 = true;
// Đoạn găng của P1
C1 = false;
// Phần còn lại của P1
} while(true);
// Process P2
do {
while(C1 == true); // Đợi P1 mở khóa
C2 = true;
// Đoạn găng của P2
C2 = false;
// Phần còn lại của P2
} while(true);
Nhận xét: Thuật toán này không đảm bảo tiến triển (Progress). Nếu cả P1 và
P2 đều muốn vào đoạn găng cùng một lúc (C1=false, C2=false), và P1 kiểm tra C2 trước khi P2 kiểm tra C1, sau đó P1 đặt C1=true, P2 kiểm tra C1, P2 đặt C2=true.
Cả hai tiến trình có thể đợi mãi lẫn nhau (deadlock) nếu logic kiểm tra và đặt cờ không được thiết kế cẩn thận.
Thuật toán Dekker: Là một trong những giải pháp phần mềm đầu tiên được chứng minh là đúng cho bài toán đoạn găng của hai tiến trình. Nó sử dụng hai biến


## Trang 70
<a id="p70"></a>

70 Tài nguyên găng và điều độ tiến trình boolean C1, C2 (cờ báo hiệu ý định vào đoạn găng) và một biến số nguyên turn
(để giải quyết tranh chấp khi cả hai cùng muốn vào).
// Process P1
do {
C1 = true; // P1 muốn vào đoạn găng
while(C2 == true) { // Nếu P2 cũng muốn vào if(turn == 2) { // Nếu P2 có quyền ưu tiên
C1 = false; // P1 nhường quyền
while(turn == 2); // P1 đợi cho đến khi P2 nhường lại
C1 = true; // P1 lại muốn vào
}
}
// Đoạn găng của P1
turn = 2; // P1 nhường quyền ưu tiên cho P2
C1 = false; // P1 đã thoát đoạn găng
// Phần còn lại của P1
} while(true);
// Process P2 (tương tự, với C2 và turn == 1)
Nhận xét: Thuật toán Dekker giải quyết được ba yêu cầu (loại trừ lẫn nhau, tiến triển, chờ đợi hữu hạn) cho hai tiến trình mà không cần hỗ trợ phần cứng đặc biệt.
Tuy nhiên, nó quá phức tạp khi số lượng tiến trình và tài nguyên tăng lên. Một nhược điểm lớn là chờ đợi tích cực (busy waiting), tức là tiến trình phải liên tục kiểm tra một điều kiện trong vòng lặp trong khi chờ đợi, làm lãng phí thời gian
CPU.
3.2.2 Phương pháp kiểm tra và xác lập (Test and Set, Swap)
Để khắc phục nhược điểm của các giải pháp phần mềm (đặc biệt là busy waiting và sự phức tạp), các hệ thống thường dựa vào sự hỗ trợ từ phần cứng. Phần cứng cung cấp các câu lệnh xử lý không tách rời (atomic operations) để kiểm tra và sửa đổi một giá trị trong một chu kỳ lệnh duy nhất, không thể bị ngắt.
Câu lệnh TestAndSet(): Hàm này hoạt động như sau:
boolean TestAndSet(VAR boolean target) {
boolean rv = target; // Lưu giá trị hiện tại của target target = true; // Đặt target thành true


## Trang 71
<a id="p71"></a>

3.2 Các công cụ điều độ 71
return rv; // Trả về giá trị ban đầu
}
Toàn bộ hàm này được thực hiện một cách không tách rời (atomically). Nếu nhiều CPU cùng gọi TestAndSet() trên cùng một biến target, chỉ một trong số chúng có thể thành công trong việc nhận giá trị ‘false‘ và đặt ‘target‘ thành ‘true‘.
Thuật toán với lệnh TestAndSet(): Sử dụng một biến chia sẻ boolean Lock
= false;.
do {
while(TestAndSet(Lock)); // Vòng lặp chờ đợi
// Đoạn găng của tiến trình
Lock = false; // Giải phóng khóa
// Phần còn lại của tiến trình
} while(true);
Nhận xét: Thuật toán này đảm bảo loại trừ lẫn nhau và đơn giản hơn nhiều. Tuy nhiên, nó vẫn mắc phải vấn đề chờ đợi tích cực (busy waiting) và không đảm bảo chờ đợi hữu hạn (bounded waiting). Một tiến trình giải phóng khóa không có nghĩa là tiến trình nào sẽ được vào đoạn găng tiếp theo, có thể một tiến trình nào đó liên tục bị các tiến trình khác vượt qua.
Câu lệnh Swap(): Một câu lệnh phần cứng khác là Swap(a, b), hoán đổi nội dung của hai biến một cách không tách rời.
void Swap(VAR boolean a, VAR boolean b) {
boolean temp = a;
a = b;
b = temp;
}
Thuật toán với lệnh Swap(): Sử dụng biến chia sẻ boolean Lock = false; và biến cục bộ cho mỗi tiến trình boolean Key = true;.
do {
Key = true;
while(Key == true) { // Vòng lặp chờ đợi
Swap(Lock, Key);
}
// Đoạn găng của tiến trình


## Trang 72
<a id="p72"></a>

72 Tài nguyên găng và điều độ tiến trình
Lock = false; // Giải phóng khóa
// Phần còn lại của tiến trình
} while(true);
Nhận xét: Cũng như TestAndSet(), thuật toán này đảm bảo loại trừ lẫn nhau nhưng vẫn có busy waiting và không đảm bảo bounded waiting theo mặc định.
Để đảm bảo chờ đợi hữu hạn cho TestAndSet() hoặc Swap(), có thể sử dụng các biến Waiting[i] cho mỗi tiến trình để theo dõi những tiến trình đang đợi, và khi một tiến trình ra khỏi đoạn găng, nó sẽ "đánh thức" một tiến trình đang đợi cụ thể. Tuy nhiên, điều này làm tăng độ phức tạp của thuật toán lên đáng kể.
3.2.3 Kỹ thuật đèn báo (Semaphores)
Đèn báo (Semaphore) là một công cụ đồng bộ hóa tổng quát hơn, được đề xuất bởi Dijkstra. Nó là một biến nguyên S (semaphore variable) chỉ có thể được truy cập thông qua hai thao tác nguyên tử (atomic operations): wait() (hoặc P()) và signal() (hoặc V()).
Cấu trúc của Semaphore: Một semaphore S bao gồm một giá trị nguyên và một hàng đợi các tiến trình đang chờ đợi.
typedef struct {
int value; // Giá trị nguyên của semaphore struct process * L; // Con trỏ tới danh sách các tiến trình bị block
} Semaphore;
Các thao tác:
- wait(S) (hay P(S)):
void wait(Semaphore S) {
S.value--;
if (S.value < 0) { // Nếu giá trị âm, có nghĩa là tài nguyên không c
// Thêm tiến trình hiện tại vào danh sách S.L
block(); // Tạm dừng tiến trình hiện tại
}
}
- signal(S) (hay V(S)):


## Trang 73
<a id="p73"></a>

3.2 Các công cụ điều độ 73
void signal(Semaphore S) {
S.value++;
if (S.value <= 0) { // Nếu giá trị không dương (<=0), có tiến trình đang đợi
// Lấy một tiến trình P từ danh sách S.L wakeup(P); // Kích hoạt tiến trình P
}
}
Các thao tác wait(S) và signal(S) phải được thực hiện một cách không tách rời (atomically) để tránh điều kiện cạnh tranh trên chính biến semaphore.
Phân loại Semaphores:
- Binary Semaphore (Mutex Lock): Giá trị của semaphore chỉ có thể là 0 hoặc 1. Thường được sử dụng để giải quyết bài toán loại trừ lẫn nhau (mutex), giống như một khóa đơn giản. Khởi tạo bằng 1.
- Counting Semaphore: Giá trị có thể là một số nguyên không âm bất kỳ.
Thường được sử dụng để kiểm soát quyền truy cập vào một tài nguyên có nhiều đơn vị. Giá trị khởi tạo là số lượng đơn vị tài nguyên có sẵn.
Ưu điểm của Semaphores:
- Loại bỏ Busy Waiting: Khi một tiến trình phải đợi, nó sẽ gọi block() và chuyển sang trạng thái chờ đợi, giải phóng CPU cho các tiến trình khác. Điều này giúp sử dụng CPU hiệu quả hơn.
- Dễ dàng áp dụng: Có thể dễ dàng áp dụng cho bài toán đoạn găng với nhiều tiến trình hoặc để điều độ thứ tự thực hiện giữa các tiến trình.
Nhược điểm của Semaphores:
- Phụ thuộc vào người lập trình: Người lập trình phải sử dụng wait() và signal() một cách chính xác. Nếu sử dụng sai (ví dụ: quên ‘wait()‘, quên
‘signal()‘, gọi sai thứ tự), có thể dẫn đến lỗi khó gỡ rối như deadlock hoặc vi phạm loại trừ lẫn nhau.
- Không đủ mạnh cho các vấn đề phức tạp: Đối với các bài toán đồng bộ hóa phức tạp hơn (ví dụ: Dining Philosophers), việc sử dụng semaphores trực tiếp có thể vẫn dẫn đến lỗi.


## Trang 74
<a id="p74"></a>

74 Tài nguyên găng và điều độ tiến trình
Cài đặt Semaphore trong Windows API (Ví dụ): Windows API cung cấp đối tượng Semaphore với các hàm:
- CreateSemaphore(lpSemaphoreAttributes, InitialCount,
MaximumCount, lpName): Tạo một đối tượng semaphore. * InitialCount:
Giá trị khởi tạo của semaphore. * MaximumCount: Giá trị lớn nhất mà semaphore có thể đạt được.
- WaitForSingleObject(HANDLE h, DWORD time): Giảm giá trị của semaphore. Nếu giá trị trở thành âm, tiến trình sẽ bị chặn (block).
- ReleaseSemaphore(HANDLE hSemaphore, LONG lReleaseCount, LPLONG lpPreviousCount): Tăng giá trị của semaphore lên lReleaseCount. Nếu có tiến trình đang đợi, một trong số chúng sẽ được kích hoạt (wakeup).
3.2.4 Công cụ điều độ cấp cao (Monitors)
Để đơn giản hóa việc lập trình đồng bộ hóa và giảm thiểu lỗi do sử dụng sai các công cụ cấp thấp như semaphores, các công cụ cấp cao hơn đã được phát triển, trong đó phổ biến nhất là Monitor. Monitor cung cấp một cách tiếp cận cấu trúc hơn cho đồng bộ hóa.
Khái niệm Monitor: Monitor là một kiểu dữ liệu trừu tượng (Abstract Data
Type) đặc biệt, được đề xuất bởi C.A.R. Hoare. Nó gói gọn các dữ liệu dùng chung và các thủ tục (hàm) để thao tác trên dữ liệu đó. Đặc điểm chính của monitor:
- Chỉ một tiến trình được phép hoạt động bên trong monitor tại một thời điểm.
Điều này đảm bảo loại trừ lẫn nhau tự động cho các dữ liệu bên trong monitor.
- Các biến dữ liệu bên trong monitor chỉ có thể được truy cập bởi các thủ tục của chính monitor đó.
- Nó cung cấp các biến điều kiện (condition variables) để cho phép các tiến trình chờ đợi bên trong monitor khi một điều kiện nào đó chưa được thỏa mãn, và được đánh thức khi điều kiện đó thay đổi.
Cú pháp của Monitor (Pseudocode):
monitor monitorName {
// Khai báo các biến dùng chung (chỉ có thể truy cập bởi các thủ tục của moni
// ...


## Trang 75
<a id="p75"></a>

3.2 Các công cụ điều độ 75
condition x, y; // Khai báo biến điều kiện
// Định nghĩa các thủ tục của monitor
procedure P1(...) {
// ...
}
procedure P2(...) {
// ...
}
// Đoạn mã khởi tạo (chạy một lần khi monitor được tạo)
initialization code() {
// ...
}
}
Biến điều kiện (Condition Variables): Các biến điều kiện không có giá trị dữ liệu mà thực chất là tên của các hàng đợi mà các tiến trình có thể đợi bên trong monitor. Chúng chỉ có thể được sử dụng với hai thao tác:
- x.wait(): Được gọi bởi một tiến trình bên trong monitor khi nó cần đợi một điều kiện nào đó (ví dụ: buffer đầy, buffer rỗng). Tiến trình gọi sẽ bị tạm dừng
(block) và rời khỏi monitor, cho phép một tiến trình khác vào monitor.
- x.signal(): Được gọi bởi một tiến trình bên trong monitor khi nó đã thay đổi trạng thái khiến một điều kiện nào đó có thể đã được thỏa mãn. Thao tác này sẽ kích hoạt chính xác một tiến trình đang đợi tại biến điều kiện x (nếu có). Nếu không có tiến trình nào đang đợi, thao tác này không có hiệu lực (bị bỏ qua).
Ví dụ: Monitor để phân bổ một tài nguyên đơn lẻ:
monitor ResourceAllocator {
boolean busy;
condition x;
void acquire(int time) {
if (busy)
x.wait(time); // Chờ nếu tài nguyên đang bận


## Trang 76
<a id="p76"></a>

76 Tài nguyên găng và điều độ tiến trình
busy = true;
}
void release() {
busy = false;
x.signal(); // Báo hiệu tài nguyên đã rảnh
}
initialization code() {
busy = false;
}
}
Ví dụ: Monitor cho bài toán Producer-Consumer:
monitor ProducerConsumer {
Condition Full, Empty;
int Counter;
Item Buffer[N]; // Vùng đệm dùng chung
int in = 0, out = 0;
void Put(Item nextProduced) {
if (Counter == N) // Nếu buffer đầy
Full.wait();
Buffer[in] = nextProduced;
in = (in + 1) % N;
Counter++;
if (Counter == 1) // Nếu buffer không còn rỗng
Empty.signal(); // Báo hiệu cho consumer
}
void Get(Item &nextConsumed) {
if (Counter == 0) // Nếu buffer rỗng
Empty.wait();
nextConsumed = Buffer[out];
out = (out + 1) % N;
Counter--;
if (Counter == N - 1) // Nếu buffer không còn đầy


## Trang 77
<a id="p77"></a>

3.3 Ví dụ về điều độ tiến trình 77
Full.signal(); // Báo hiệu cho producer
}
initialization code() {
Counter = 0;
in = 0;
out = 0;
}
}
Khi sử dụng monitor, các tiến trình Producer và Consumer chỉ cần gọi các phương thức Put() và Get() của monitor, hệ điều hành hoặc trình biên dịch sẽ đảm bảo các cơ chế loại trừ lẫn nhau và đồng bộ hóa thông qua các biến điều kiện, giảm thiểu lỗi của lập trình viên.
3.3 Ví dụ về điều độ tiến trình
Các bài toán kinh điển trong đồng bộ hóa tiến trình giúp minh họa những thách thức và giải pháp khi nhiều tiến trình hoặc luồng hợp tác và cạnh tranh tài nguyên.
3.3.1 Bài toán Người sản xuất - Người tiêu thụ (Producer-
Consumer)
Đây là một bài toán kinh điển về hợp tác tiến trình, trong đó một tiến trình
Producer tạo ra dữ liệu và đặt vào một vùng đệm dùng chung, trong khi một tiến trình Consumer lấy dữ liệu từ vùng đệm đó và tiêu thụ.
Mô hình cơ bản: Sử dụng một vùng đệm dùng chung (buffer) có kích thước hữu hạn (ví dụ: BUFFER_SIZE).
- in: Con trỏ chỉ vị trí tiếp theo mà Producer sẽ đặt sản phẩm vào.
- out: Con trỏ chỉ vị trí tiếp theo mà Consumer sẽ lấy sản phẩm ra.
- Counter: Biến đếm số lượng sản phẩm hiện có trong buffer.
Cài đặt ban đầu và vấn đề Race Condition:
// Producer
do {
// Tạo phần tử mới


## Trang 78
<a id="p78"></a>

78 Tài nguyên găng và điều độ tiến trình while(Counter == BUFFER_SIZE); // Chờ nếu buffer đầy
Buffer[IN] = nextProduced;
IN = (IN + 1) % BUFFER_SIZE;
Counter++;
} while (true);
// Consumer
do {
while(Counter == 0); // Chờ nếu buffer rỗng
nextConsumed = Buffer[OUT];
OUT = (OUT + 1) % BUFFER_SIZE;
Counter--;
// Xử lý phần tử vừa lấy ra
} while (true);
Vấn đề là biến Counter là tài nguyên dùng chung, và các thao tác ‘Counter++‘ và
‘Counter–‘ không phải là nguyên tử. Ví dụ: ‘Counter++‘ có thể được dịch thành 3 lệnh máy:
1. ‘Load R1, Counter‘
2. ‘Inc R1‘
3. ‘Store Counter, R1‘
Nếu Producer và Consumer thực hiện xen kẽ các lệnh này mà không có đồng bộ hóa, giá trị của Counter có thể bị sai lệch (ví dụ: nếu ‘Counter=5‘, Producer tăng lên 6, Consumer giảm xuống 4, nhưng do xen kẽ, kết quả cuối cùng có thể là 4 hoặc
6 thay vì 5). Đây chính là điều kiện cạnh tranh.
Giải pháp sử dụng Semaphores (Mutex và Counting Semaphores): Để giải quyết bài toán này một cách chính xác, chúng ta cần:
- Một binary semaphore (mutex) để bảo vệ quyền truy cập vào vùng đệm dùng chung và biến ‘Counter‘. Khởi tạo ‘mutex = 1‘.
- Hai counting semaphores: * ‘empty‘: Đếm số vị trí trống trong buffer. Khởi tạo ‘empty = BUFFER_SIZE‘. * ‘full‘: Đếm số vị trí đã đầy trong buffer.
Khởi tạo ‘full = 0‘.
// Producer


## Trang 79
<a id="p79"></a>

3.3 Ví dụ về điều độ tiến trình 79
do {
// Tạo phần tử mới (nextProduced)
wait(empty); // Giảm số vị trí trống. Chờ nếu empty = 0 (buffer đầy) wait(mutex); // Yêu cầu khóa để truy cập buffer
// Đặt phần tử mới vào Buffer[IN]
IN = (IN + 1) % BUFFER_SIZE;
signal(mutex); // Giải phóng khóa
signal(full); // Tăng số vị trí đã đầy. Đánh thức consumer nếu full = 0
} while (true);
// Consumer
do {
wait(full); // Giảm số vị trí đã đầy. Chờ nếu full = 0 (buffer rỗng) wait(mutex); // Yêu cầu khóa để truy cập buffer
// Lấy phần tử từ Buffer[OUT] (nextConsumed)
OUT = (OUT + 1) % BUFFER_SIZE;
signal(mutex); // Giải phóng khóa
signal(empty); // Tăng số vị trí trống. Đánh thức producer nếu empty = 0
// Xử lý phần tử vừa lấy ra (nextConsumed)
} while (true);
Với giải pháp này, Counter không còn là tài nguyên găng trực tiếp được truy cập bởi ‘++‘ hoặc ‘–‘ mà được điều độ bởi ‘mutex‘, và các thao tác ‘wait/signal‘ trên
‘empty/full‘ đảm bảo đồng bộ hóa về số lượng sản phẩm/vị trí trống.
3.3.2 Bài toán Triết gia ăn tối (Dining Philosophers Problem)
Bài toán Dining Philosophers là một bài toán kinh điển về đồng bộ hóa tiến trình, thể hiện tình trạng nhiều tiến trình cạnh tranh nhiều tài nguyên và có nguy cơ xảy ra bế tắc (deadlock) và nạn đói (starvation).
Mô tả bài toán: Có năm triết gia ngồi quanh một bàn tròn. Trước mỗi triết gia là một đĩa mì. Giữa hai đĩa kề nhau là một cái dĩa (chopstick). Các triết gia luân phiên thực hiện hai việc liên tục: ăn và nghĩ.
- Để ăn, mỗi triết gia cần hai cái dĩa: cái bên trái và cái bên phải.
- Một triết gia chỉ có thể lấy một dĩa tại một thời điểm.
- Khi ăn xong, triết gia để dĩa vào vị trí cũ.


## Trang 80
<a id="p80"></a>

80 Tài nguyên găng và điều độ tiến trình
Phương pháp đơn giản (và vấn đề Deadlock): Mỗi chiếc dĩa là một tài nguyên găng, được điều độ bởi một semaphore binary ‘fork[i]‘ (khởi tạo ‘fork = 1,
1, 1, 1, 1‘).
// Thuật toán cho Triết gia Pi
do {
wait(fork[i]); // Lấy dĩa bên trái
wait(fork[(i + 1) % 5]); // Lấy dĩa bên phải
// Ăn
signal(fork[(i + 1) % 5]); // Đặt dĩa bên phải xuống signal(fork[i]); // Đặt dĩa bên trái xuống
// Nghĩ
} while (true);
Vấn đề: Nếu tất cả năm triết gia cùng lúc muốn ăn, mỗi người đều lấy được chiếc dĩa bên trái của mình (thực hiện ‘wait(fork[i])‘). Lúc này, tất cả các ‘fork[i]‘ đều có giá trị 0. Sau đó, mỗi triết gia cố gắng lấy chiếc dĩa bên phải (‘wait(fork[(i+1)
Các giải pháp để tránh Deadlock và Starvation:
1. Chỉ cho phép tối đa N-1 triết gia cùng lúc muốn ăn: Sử dụng một semaphore chung ‘mutex‘ (khởi tạo bằng ‘N-1‘) bao bọc toàn bộ hành động lấy dĩa.
Semaphore mutex = 1; // Hoặc N-1 nếu N là tổng số triết gia
do {
wait(mutex); // Chỉ cho phép 4 triết gia (ví dụ N=5) vào khu vực
wait(fork[i]);
wait(fork[(i + 1) % 5]);
signal(mutex);
// Ăn
signal(fork[(i + 1) % 5]);
signal(fork[i]);
// Nghĩ
} while (true);
Giải pháp này ngăn ngừa bế tắc nhưng giảm tính song song.
2. Thứ tự lấy dĩa không đối xứng: Cho phép các triết gia có số hiệu chẵn lấy


## Trang 81
<a id="p81"></a>

3.3 Ví dụ về điều độ tiến trình 81
dĩa trái trước rồi đến dĩa phải, còn triết gia số hiệu lẻ lấy dĩa phải trước rồi đến dĩa trái.
// Thuật toán cho Triết gia Pi
do {
if (i % 2 == 0) { // Triết gia chẵn
wait(fork[i]);
wait(fork[(i + 1) % 5]);
} else { // Triết gia lẻ
wait(fork[(i + 1) % 5]);
wait(fork[i]);
}
// Ăn
signal(fork[(i + 1) % 5]);
signal(fork[i]);
// Nghĩ
} while (true);
Giải pháp này ngăn ngừa bế tắc bằng cách phá vỡ điều kiện chờ đợi vòng tròn.
3. Sử dụng Monitor: Sử dụng monitor là một cách tiếp cận cấu trúc hơn để giải quyết bài toán này. Monitor ‘DiningPhilosophers‘ có thể kiểm soát việc phân phối dĩa.
monitor DiningPhilosophers {
enum {THINKING, HUNGRY, EATING} state;
condition self; // Để triết gia đợi khi không đủ dĩa
void pickup(int i) {
state[i] = HUNGRY;
test(i); // Cố gắng lấy dĩa
if (state[i] != EATING)
self[i].wait(); // Nếu không được, đợi
}
void putdown(int i) {
state[i] = THINKING;
test((i + 4) % 5); // Kiểm tra hàng xóm bên trái


## Trang 82
<a id="p82"></a>

82 Tài nguyên găng và điều độ tiến trình test((i + 1) % 5); // Kiểm tra hàng xóm bên phải
}
void test(int i) { // Kiểm tra xem triết gia i có thể ăn không if ((state[(i + 4) % 5] != EATING) &&
(state[i] == HUNGRY) &&
(state[(i + 1) % 5] != EATING)) {
state[i] = EATING;
self[i].signal(); // Đánh thức triết gia i
}
}
initialization code() {
for (int i = 0; i < 5; i++)
state[i] = THINKING;
}
}
Triết gia ‘i‘ sẽ gọi ‘DiningPhilosophers.pickup(i)‘ trước khi ăn và ‘Dining-
Philosophers.putdown(i)‘ sau khi ăn.
3.3.3 Các bài toán khác
Ngoài Producer-Consumer và Dining Philosophers, còn có một số bài toán kinh điển khác thường được sử dụng để minh họa các thách thức và giải pháp đồng bộ hóa:
- Bài toán Người đọc và Biên tập viên (Readers-Writers Problem):
Nhiều tiến trình (Readers) có thể đọc một cơ sở dữ liệu dùng chung cùng lúc, nhưng chỉ một tiến trình (Writer) được phép ghi (cập nhật) cơ sở dữ liệu tại một thời điểm. Ngoài ra, không có Reader hoặc Writer nào được phép truy cập cơ sở dữ liệu khi một Writer đang ghi. Bài toán này có nhiều biến thể:
"ưu tiên Reader" (Reader mới đến không bao giờ phải đợi nếu có Reader khác đang đọc) và "ưu tiên Writer" (Writer mới đến sẽ được ưu tiên hơn các Reader đang chờ). Cả hai biến thể đều có thể dẫn đến nạn đói nếu không được giải quyết cẩn thận.
- Bài toán Người thợ cắt tóc ngủ gật (Sleeping Barber Problem): Có


## Trang 83
<a id="p83"></a>

3.3 Ví dụ về điều độ tiến trình 83
một tiệm cắt tóc với một người thợ cắt tóc, một ghế cắt tóc, và N ghế chờ cho khách hàng.
- Nếu không có khách hàng, thợ cắt tóc ngủ gật.
- Khi một khách hàng đến:
∗ Nếu thợ cắt tóc đang ngủ, khách hàng đánh thức anh ta dậy và được cắt tóc.
∗ Nếu thợ cắt tóc đang làm việc:
∗ Nếu còn ghế chờ trống, khách hàng ngồi đợi.
∗ Nếu không còn ghế chờ trống, khách hàng bỏ đi.
Bài toán này minh họa việc đồng bộ hóa giữa một server (thợ cắt tóc) và nhiều client (khách hàng) với vùng đệm hữu hạn (ghế chờ).
- Bathroom Problem: Một nhà vệ sinh công cộng được sử dụng bởi cả nam và nữ, nhưng không cùng lúc.
- Nếu nhà vệ sinh trống, bất kỳ ai cũng có thể vào.
- Nếu nhà vệ sinh đang có người, chỉ người cùng giới tính với người đang ở trong mới được phép vào.
- Số lượng người tối đa trong nhà vệ sinh tại một thời điểm là giới hạn.
Bài toán này là một ví dụ khác về quản lý truy cập vào tài nguyên dùng chung dựa trên các điều kiện phức tạp.
- Đồng bộ theo Barriers (Barriers Synchronization): Trong các ứng dụng tính toán song song, đôi khi một nhóm các tiến trình (hoặc luồng) phải đạt đến một điểm nhất định (barrier) trong mã lệnh của chúng trước khi bất kỳ tiến trình nào trong nhóm đó có thể tiếp tục. Tiến trình đến barrier sẽ bị chặn cho đến khi tất cả các tiến trình khác trong nhóm cũng đạt đến barrier. Sau đó, tất cả sẽ được giải phóng để tiếp tục thực thi.
- Bài toán tạo phân tử H2O (H2O Molecule Problem): Có hai loại tiến trình (luồng): oxygen và hydrogen. Để kết hợp thành một phân tử nước (H2O), cần hai luồng hydrogen và một luồng oxygen. Các tiến trình này phải đợi nhau tại một barrier cho đến khi một phân tử nước sẵn sàng được tạo ra. Khi tất cả các luồng cần thiết đã đến, chúng sẽ kích hoạt thủ tục liên kết (bond()).
Tất cả các tiến trình trong cùng một phân tử nước phải hoàn thành việc tạo liên kết trước khi một tiến trình của phân tử nước khác có thể gọi thủ tục tạo liên kết.


## Trang 84
<a id="p84"></a>

84 Tài nguyên găng và điều độ tiến trình
3.3.4 Ví dụ trong Windows
Windows API cung cấp nhiều đối tượng và hàm để đồng bộ hóa các tiến trình và luồng, bao gồm mutexes, semaphores, events, và critical sections. Ví dụ về sử dụng semaphore trong Windows API đã được đề cập ở mục 2.3.
Ví dụ minh họa sử dụng Semaphore để đồng bộ hai luồng T1 và T2 trong Windows: Đoạn mã dưới đây minh họa hai luồng tương tác thông qua hai semaphore S1 và S2 để đảm bảo một thứ tự thực thi nhất định.
#include <windows.h>
#include <stdio.h>
int x = 0, y = 1;
HANDLE S1, S2; // Hai semaphore
// Hàm của luồng T1
void T1() {
while(1) {
WaitForSingleObject(S1, INFINITE); // Chờ S1 được báo hiệu (giảm S1)
x = y + 1;
ReleaseSemaphore(S2, 1, NULL); // Báo hiệu S2 (tăng S2)
printf("%4d", x);
}
}
// Hàm của luồng T2
void T2() {
while(1) {
y = 2;
ReleaseSemaphore(S1, 1, NULL); // Báo hiệu S1 (tăng S1)
WaitForSingleObject(S2, INFINITE); // Chờ S2 được báo hiệu (giảm S2)
y = 2 * y;
}
}
int main() {
HANDLE h1, h2;
DWORD ThreadId;


## Trang 85
<a id="p85"></a>

3.4 Bế tắc (Deadlocks) 85
// Khởi tạo S1 với InitialCount = 0 (luồng T1 sẽ chờ ngay lập tức)
// Khởi tạo S2 với InitialCount = 0 (luồng T2 sẽ chờ ngay lập tức)
S1 = CreateSemaphore(NULL, 0, 1, NULL);
S2 = CreateSemaphore(NULL, 0, 1, NULL);
// Tạo luồng T1 và T2
h1 = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)T1, NULL, 0, &ThreadId);
h2 = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)T2, NULL, 0, &ThreadId);
// Chờ người dùng nhấn phím để kết thúc
// getch(); // Nếu dùng conio.h
Sleep(INFINITE); // Hoặc một khoảng thời gian dài để các luồng chạy
return 0;
}
Trong ví dụ này, luồng T1 chỉ có thể chạy sau khi S1 được báo hiệu, và T2 chỉ có thể chạy sau khi S2 được báo hiệu. Thứ tự ‘ReleaseSemaphore(S1)‘ của T2 và
‘WaitForSingleObject(S1)‘ của T1 sẽ kiểm soát luồng thực thi.
3.4 Bế tắc (Deadlocks)
Bế tắc là một tình trạng nghiêm trọng trong các hệ thống đa nhiệm, nơi một tập hợp các tiến trình bị chặn vô thời hạn, chờ đợi các tài nguyên mà các tiến trình khác trong chính tập hợp đó đang giữ.
3.4.1 Khái niệm bế tắc
Bế tắc là một tình trạng trong đó hai hoặc nhiều tiến trình cùng chờ đợi một sự kiện nào đó xảy ra, mà sự kiện đó chỉ có thể được tạo ra bởi một trong số các tiến trình đang chờ đợi. Nếu không có sự tác động gì từ bên ngoài, thì sự chờ đợi đó là vô hạn, và các tiến trình sẽ bị mắc kẹt mãi mãi.
Ví dụ minh họa: Xét một hệ thống có hai tiến trình P1 và P2, và hai tài nguyên R1 và R2, mỗi loại chỉ có một đơn vị. Cả R1 và R2 đều được điều độ bởi semaphore (S1=1, S2=1).
// Tiến trình P1 // Tiến trình P2
P(S1); P(S2);


## Trang 86
<a id="p86"></a>

86 Tài nguyên găng và điều độ tiến trình
P(S2); P(S1);
// Sử dụng R1 & R2 // Sử dụng R1 & R2
V(S1); V(S1);
V(S2); V(S2);
Nếu trình tự thực hiện xảy ra như sau:
1. P1 thực hiện ‘P(S1)‘: P1 chiếm giữ R1. (S1=0)
2. P2 thực hiện ‘P(S2)‘: P2 chiếm giữ R2. (S2=0)
3. P1 cố gắng thực hiện ‘P(S2)‘: P1 bị chặn vì S2=0 (R2 đang bị P2 giữ). P1 đợi
R2.
4. P2 cố gắng thực hiện ‘P(S1)‘: P2 bị chặn vì S1=0 (R1 đang bị P1 giữ). P2 đợi
R1.
Lúc này, P1 đang giữ R1 và đợi R2. P2 đang giữ R2 và đợi R1. Cả hai tiến trình đều chờ đợi vô hạn lẫn nhau. Đây là tình trạng bế tắc.
3.4.2 Điều kiện xảy ra bế tắc
Bế tắc có thể xảy ra nếu và chỉ nếu tất cả bốn điều kiện sau cùng tồn tại trong hệ thống:
- Loại trừ lẫn nhau (Mutual Exclusion): Ít nhất một tài nguyên phải được sử dụng ở chế độ không chia sẻ (non-shareable), nghĩa là tại một thời điểm, chỉ có duy nhất một tiến trình có thể sử dụng tài nguyên đó. Nếu một tiến trình khác yêu cầu tài nguyên này, nó phải đợi cho đến khi tài nguyên được giải phóng.
- Giữ và đợi (Hold and Wait): Một tiến trình đang giữ ít nhất một tài nguyên và đang chờ đợi để có được các tài nguyên bổ sung mà hiện đang bị các tiến trình khác giữ.
- Không chiếm quyền (No Preemption): Tài nguyên không thể bị chiếm quyền (tức là không thể bị thu hồi) từ một tiến trình đang giữ nó; tài nguyên chỉ có thể được giải phóng tự nguyện bởi tiến trình đang giữ nó sau khi đã hoàn thành nhiệm vụ.
- Chờ đợi vòng tròn (Circular Wait): Tồn tại một tập hợp các tiến trình
P0, P1, ..., Pn sao cho P0 đang đợi tài nguyên mà P1 đang giữ, P1 đang


## Trang 87
<a id="p87"></a>

3.4 Bế tắc (Deadlocks) 87
đợi tài nguyên mà P2 đang giữ, ..., Pn-1 đang đợi tài nguyên mà Pn đang giữ, và Pn đang đợi tài nguyên mà P0 đang giữ. Điều này tạo thành một chu trình chờ đợi tài nguyên.
Để phòng ngừa bế tắc, chúng ta cần đảm bảo phá vỡ ít nhất một trong bốn điều kiện này.
Ví dụ: Bài toán triết gia ăn tối Bài toán này minh họa tất cả bốn điều kiện:
- Loại trừ lẫn nhau: Mỗi chiếc dĩa là một tài nguyên không chia sẻ.
- Giữ và đợi: Mỗi triết gia giữ một dĩa (bên trái) và đợi một dĩa khác (bên phải).
- Không chiếm quyền: Triết gia không thể lấy dĩa từ tay người khác.
- Chờ đợi vòng tròn: Nếu tất cả cùng lấy dĩa trái, rồi đợi dĩa phải, sẽ hình thành một chu trình chờ đợi (P0 đợi dĩa của P1, P1 đợi dĩa của P2, ... P4 đợi dĩa của P0).
3.4.3 Mô hình hóa hệ thống
Đồ thị cung cấp tài nguyên là một công cụ mạnh mẽ để mô hình hóa trạng thái phân phối tài nguyên và phát hiện các tình huống bế tắc trong hệ thống. Đây là một đồ thị định hướng gồm một tập hợp các đỉnh và một tập hợp các cung.
Các thành phần của đồ thị:
- Tập đỉnh V: Được chia thành hai loại:
* Tiến trình (P): Tập hợp các tiến trình trong hệ thống, được biểu thị bằng hình tròn (P = {P1, P2, ..., Pn}).
* Tài nguyên (R): Tập hợp các kiểu tài nguyên trong hệ thống, được biểu thị bằng hình chữ nhật (R = {R1, R2, ..., Rm}). Mỗi đơn vị của một kiểu tài nguyên được biểu thị bằng một dấu chấm bên trong hình chữ nhật.
- Tập cung E: Gồm hai loại:
* Cung yêu cầu (Request Edge): Một cung từ tiến trình Pi đến tài nguyên
Rj (Pi → Rj). Điều này có nghĩa là tiến trình Pi đang yêu cầu một đơn vị của tài nguyên Rj.
* Cung sử dụng (Assignment Edge): Một cung từ tài nguyên Rj đến tiến trình Pi (Rj → Pi). Điều này có nghĩa là một đơn vị của tài nguyên Rj đã được cấp phát cho tiến trình Pi.


## Trang 88
<a id="p88"></a>

88 Tài nguyên găng và điều độ tiến trình
Hoạt động trên đồ thị:
- Khi một tiến trình Pi yêu cầu tài nguyên Rj, một cung yêu cầu Pi → Rj được chèn vào đồ thị.
- Nếu yêu cầu được thỏa mãn, cung yêu cầu chuyển thành cung sử dụng Rj →
Pi.
- Khi tiến trình Pi giải phóng tài nguyên Rj, cung sử dụng Rj → Pi bị xóa khỏi đồ thị.
Mối quan hệ giữa chu trình và bế tắc:
- Nếu đồ thị cung cấp tài nguyên không chứa bất kỳ chu trình nào, thì hệ thống không có bế tắc.
- Nếu đồ thị chứa đựng một chu trình: * Nếu mỗi kiểu tài nguyên chỉ có một đơn vị, thì chu trình chắc chắn chỉ ra bế tắc. * Nếu các kiểu tài nguyên có nhiều hơn một đơn vị, thì chu trình có khả năng xảy ra bế tắc, nhưng không đảm bảo (ví dụ: một tiến trình có thể giải phóng tài nguyên sớm để phá vỡ chu trình).
3.5 Xử lý bế tắc
Có ba chiến lược chính để xử lý bế tắc:
1. Phòng ngừa: Áp dụng các biện pháp để đảm bảo hệ thống không bao giờ rơi vào tình trạng bế tắc, bằng cách phá vỡ ít nhất một trong bốn điều kiện cần xảy ra bế tắc.
2. Dự báo và phòng tránh: Kiểm tra từng yêu cầu tài nguyên của tiến trình và không chấp nhận yêu cầu nếu việc cung cấp tài nguyên có khả năng dẫn đến tình trạng bế tắc. Yêu cầu các thông tin phụ trợ từ tiến trình.
3. Nhận biết và khắc phục: Cho phép hệ thống hoạt động bình thường (có thể rơi vào bế tắc). Định kỳ kiểm tra xem bế tắc có đang xảy ra không. Nếu có, tìm cách khắc phục.
3.5.1 Phòng ngừa bế tắc
Để phòng ngừa bế tắc, chúng ta sẽ tác động vào từng điều kiện cần để đảm bảo chúng không bao giờ đồng thời xảy ra.


## Trang 89
<a id="p89"></a>

3.5 Xử lý bế tắc 89
Điều kiện Loại trừ lẫn nhau)
Điều kiện này không thể phá vỡ đối với các tài nguyên không chia sẻ được (ví dụ: máy in). Tuy nhiên, có thể giảm bớt mức độ găng của hệ thống:
- Sử dụng tài nguyên phân chia được: Nếu một tài nguyên có thể được chia sẻ (ví dụ: tệp chỉ đọc), chúng ta có thể cho phép nhiều tiến trình truy cập đồng thời.
- Kỹ thuật Spooling (Simultaneous Peripheral Operations On-Line):
Với các thiết bị như máy in, thay vì cấp phát trực tiếp, hệ điều hành có thể tạo một vùng đệm (spool) trên đĩa. Các tiến trình sẽ "in" vào vùng đệm này, và một tiến trình riêng (printer daemon) sẽ lần lượt lấy các công việc từ vùng đệm để in ra máy in. Điều này biến tài nguyên máy in từ không chia sẻ được thành chia sẻ được một cách logic, vì các tiến trình không cần chờ máy in vật lý mà chỉ cần chờ vùng đệm trên đĩa. Tuy nhiên, không phải tài nguyên nào cũng áp dụng được kỹ thuật spooling.
Điều kiện giữ và đợi tài nguyên
Đảm bảo một tiến trình chỉ xin tài nguyên khi nó không sở hữu bất kỳ tài nguyên nào khác.
- Cung cấp tất cả tài nguyên trước (Request all at once): Một tiến trình phải yêu cầu tất cả các tài nguyên cần thiết cho toàn bộ quá trình thực thi của nó ngay từ đầu. Tiến trình chỉ được thực hiện khi đã có đầy đủ tất cả tài nguyên. * Ưu điểm: Loại trừ giữ và đợi. * Nhược điểm: * Sử dụng tài nguyên kém hiệu quả: Nhiều tài nguyên có thể bị chiếm giữ trong thời gian dài mà không được sử dụng (ví dụ: máy in được cấp phát từ đầu nhưng chỉ dùng ở cuối). * Khó ước tính trước: Tiến trình có thể không biết tất cả tài nguyên cần thiết cho tương lai. * Nạn đói: Một tiến trình yêu cầu một bộ tài nguyên lớn có thể phải chờ đợi vô hạn.
- Giải phóng tài nguyên trước khi yêu cầu mới (Release all then re- quest new): Một tiến trình phải giải phóng tất cả các tài nguyên mà nó đang giữ trước khi yêu cầu tài nguyên mới. * Ưu điểm: Loại trừ giữ và đợi. *
Nhược điểm: Tốc độ thực hiện tiến trình chậm. Phải đảm bảo tính toàn vẹn của dữ liệu trong các tài nguyên bị tạm giải phóng (ví dụ: ghi một phần vào file tạm).


## Trang 90
<a id="p90"></a>

90 Tài nguyên găng và điều độ tiến trình
Điều kiện Không chiếm quyền
Cho phép chiếm quyền tài nguyên khi cần thiết, đặc biệt là với các tài nguyên mà trạng thái có thể dễ dàng lưu trữ và khôi phục (ví dụ: CPU, bộ nhớ).
- Nếu một tiến trình Pi xin tài nguyên Rj và Rj không sẵn có (đang bị Pk giữ):
- Nếu Pk cũng đang đợi một tài nguyên khác, thì Rj sẽ bị trưng dụng từ
Pk và cấp cho Pi. Rj sẽ được thêm vào danh sách các tài nguyên đang thiếu của Pk, và Pk sẽ được tiếp tục thực hiện khi có được tài nguyên đang thiếu VÀ đòi lại được Rj.
- Nếu Pk không đợi tài nguyên nào, tức là Pk đang thực hiện, thì Pi phải đợi và không thể chiếm quyền Rj.
- Ưu điểm: Loại trừ không chiếm quyền.
- Nhược điểm: Chỉ áp dụng được cho các tài nguyên có thể dễ dàng lưu trữ và khôi phục trạng thái (ví dụ: CPU registers, bộ nhớ). Khó áp dụng cho các tài nguyên mà việc chiếm quyền có thể gây ra hậu quả nghiêm trọng (ví dụ:
máy in đang in, file đang cập nhật).
Điều kiện Chờ đợi vòng tròn
Đặt ra một thứ tự toàn cục cho tất cả các kiểu tài nguyên trong hệ thống.
- Gán một số nguyên duy nhất cho mỗi kiểu tài nguyên (ví dụ: f(Băng từ) =
1, f(Đĩa từ) = 5, f(Máy in) = 12).
- Yêu cầu các tiến trình chỉ được yêu cầu tài nguyên theo thứ tự tăng dần của các số thứ tự này. Nghĩa là, một tiến trình chiếm giữ tài nguyên kiểu Rk chỉ được xin tài nguyên kiểu Rj nếu f(Rj) > f(Rk).
- Nếu một tiến trình yêu cầu tài nguyên Rk và nó đang giữ tài nguyên Ri với f(Ri) ≥ f(Rk), nó phải giải phóng tất cả các tài nguyên Ri đó trước khi yêu cầu Rk.
Ưu điểm: Loại trừ chờ đợi vòng tròn.
Nhược điểm: Có thể làm giảm hiệu suất và sự tiện dụng do hạn chế thứ tự yêu cầu tài nguyên.


![os-lec-notes trang 90](../assets/os-lec-notes/p0090.webp)


## Trang 91
<a id="p91"></a>

3.5 Xử lý bế tắc 91
3.5.2 Dự báo và phòng tránh bế tắc
Phòng tránh bế tắc đòi hỏi hệ điều hành phải có một số thông tin trước về các yêu cầu tài nguyên của tiến trình. Nó sẽ kiểm tra mỗi yêu cầu tài nguyên và chỉ cấp phát nếu việc đó đảm bảo hệ thống vẫn ở trạng thái an toàn.
Nguyên tắc:
- Tiến trình phải khai báo trước lượng tài nguyên tối đa mỗi loại mà nó có thể yêu cầu trong suốt quá trình thực hiện.
- Hệ điều hành quyết định cấp phát tài nguyên dựa trên việc kiểm tra trạng thái cung cấp tài nguyên (Resource-Allocation State) hiện tại. Trạng thái này bao gồm số đơn vị tài nguyên có sẵn, đã cấp phát và tối đa mà mỗi tiến trình có thể yêu cầu.
- Hệ thống chỉ cấp phát tài nguyên nếu việc đó đảm bảo hệ thống vẫn chuyển từ một trạng thái an toàn này sang một trạng thái an toàn khác. Nếu việc cấp phát dẫn đến trạng thái không an toàn, tiến trình sẽ phải đợi.
Trạng thái an toàn và Chuỗi an toàn
- Trạng thái an toàn (Safe State): Hệ thống đang ở trạng thái an toàn nếu có thể tìm được một chuỗi an toàn của tất cả các tiến trình. Một hệ thống ở trạng thái an toàn sẽ không thể bị bế tắc.
- Chuỗi an toàn (Safe Sequence): Một chuỗi tiến trình <P1, P2, ..., Pn> là an toàn nếu với mỗi tiến trình Pi trong chuỗi, mọi yêu cầu tài nguyên trong tương lai của Pi đều có thể được đáp ứng bởi lượng tài nguyên hiện có trong hệ thống CỘNG VỚI tất cả tài nguyên đang được giữ bởi các tiến trình Pj
(với j < i) đã kết thúc và giải phóng tài nguyên.
* Trong chuỗi an toàn, khi Pi yêu cầu tài nguyên, nếu không thể đáp ứng ngay,
Pi đợi cho tới khi Pj (j < i) kết thúc và giải phóng tài nguyên.
* Khi Pj kết thúc, Pi sẽ nhận được tài nguyên cần thiết, thực hiện, giải phóng tài nguyên và kết thúc.
* Tất cả các tiến trình trong một chuỗi an toàn đều có thể kết thúc được.
Thuật toán Người quản lý nhà băng (Banker’s Algorithm)
Thuật toán này phù hợp cho các hệ thống có các kiểu tài nguyên gồm nhiều đơn vị.


## Trang 92
<a id="p92"></a>

92 Tài nguyên găng và điều độ tiến trình
Các cấu trúc dữ liệu:
- Available (Vector [m]): Số đơn vị tài nguyên sẵn có của mỗi kiểu.
- Max (Matrix [n][m]): Số lượng tối đa mỗi kiểu tài nguyên mà mỗi tiến trình có thể yêu cầu. Max[i][j] là số lượng tối đa tài nguyên Rj mà tiến trình Pi sẽ yêu cầu.
- Allocation (Matrix [n][m]): Số lượng mỗi kiểu tài nguyên đã cấp phát cho mỗi tiến trình. Allocation[i][j] là số lượng tài nguyên Rj hiện đang được tiến trình Pi giữ.
- Need (Matrix [n][m]): Số lượng tài nguyên còn cần của mỗi tiến trình để hoàn thành nhiệm vụ. Need[i][j] = Max[i][j] - Allocation[i][j].
Thuật toán kiểm tra an toàn (Safety Algorithm): Kiểm tra xem hệ thống có ở trạng thái an toàn hay không.
BOOL Safe(Current Resource-Allocation State) {
Work = Available;
for (i = 0; i < n; i++)
Finish[i] = false;
// Tìm tiến trình Pi mà Need[i] <= Work và Finish[i] == false
while (true) {
bool found = false;
for (i = 0; i < n; i++) {
if (Finish[i] == false && Need[i] <= Work) { // Nếu Pi có thể chạy
Work = Work + Allocation[i]; // Giả định Pi hoàn thành và giải ph
Finish[i] = true;
found = true;
break; // Tìm thấy một tiến trình, lặp lại tìm kiếm từ đầu
}
}
if (!found) break; // Không tìm thấy tiến trình nào có thể chạy
}
// Nếu tất cả Finish[i] đều là true, hệ thống an toàn
for (i = 0; i < n; i++) {
if (Finish[i] == false)


## Trang 93
<a id="p93"></a>

3.5 Xử lý bế tắc 93
return false;
}
return true;
}
Thuật toán yêu cầu tài nguyên (Resource-Request Algorithm): Khi tiến trình Pi yêu cầu tài nguyên Request[i]:
1. Nếu Request[i] > Need[i]: Báo lỗi, vì yêu cầu vượt quá khai báo tối đa.
2. Nếu Request[i] > Available: Pi phải đợi, vì không đủ tài nguyên hiện có.
3. Giả sử cấp phát tài nguyên cho Pi, cập nhật trạng thái mới tạm thời:
Available = Available - Request[i] Allocation[i] = Allocation[i]
+ Request[i] Need[i] = Need[i] - Request[i]
4. Thực hiện thuật toán an toàn trên trạng thái mới này: * Nếu hệ thống vẫn an toàn: Chấp nhận cấp phát tài nguyên cho Pi. * Nếu hệ thống không an toàn: Hoàn tác các thay đổi trạng thái (trả tài nguyên lại), và Pi phải đợi.
Thuật toán dựa trên đồ thị cung cấp tài nguyên (Resource-Allocation
Graph Algorithm)
Áp dụng khi mỗi kiểu tài nguyên chỉ có một đơn vị. Bằng cách thêm một loại cung mới là cung đòi hỏi (claim edge) (Pi —Rj, biểu thị Pi có thể yêu cầu Rj trong tương lai), thuật toán có thể phát hiện chu trình tiềm năng.
- Khi Pi yêu cầu Rj, cung đòi hỏi Pi –-Rj chuyển thành cung yêu cầu Pi →
Rj.
- Yêu cầu tài nguyên Rj của Pi được thỏa mãn chỉ khi việc chuyển cung yêu cầu Pi → Rj thành cung sử dụng Rj → Pi không tạo chu trình trên đồ thị.
Nếu tạo chu trình, tiến trình phải đợi.
3.5.3 Nhận biết và khắc phục bế tắc
Chiến lược này cho phép bế tắc xảy ra. Hệ thống sẽ định kỳ kiểm tra xem bế tắc có đang xảy ra hay không. Nếu có, nó sẽ cố gắng khắc phục bằng cách hủy bỏ tiến trình hoặc chiếm quyền tài nguyên.


## Trang 94
<a id="p94"></a>

94 Tài nguyên găng và điều độ tiến trình
Nhận biết bế tắc (Deadlock Detection)
a. Thuật toán dựa trên đồ thị tài nguyên (Wait-for Graph):
- Áp dụng khi mỗi tài nguyên trong hệ thống chỉ có một đơn vị.
- Đồ thị chờ đợi là một phiên bản rút gọn của đồ thị cung cấp tài nguyên, chỉ chứa các đỉnh dạng tiến trình.
- Một cung chờ đợi Pi → Pj tồn tại khi và chỉ khi tiến trình Pi đang đợi một tài nguyên mà tiến trình Pj đang giữ.
- Phát hiện bế tắc: Nếu trên đồ thị chờ đợi có một chu trình, thì hệ thống đang ở trạng thái bế tắc.
- Việc kiểm tra chu trình định kỳ có độ phức tạp O(n^2) (với n là số tiến trình).
b. Thuật toán nhận biết bế tắc tổng quát: Tương tự như thuật toán an toàn của Banker, nhưng sử dụng ma trận ‘Request‘ thay vì ‘Need‘.
- Available (Vector [m]): Tài nguyên sẵn có.
- Allocation (Matrix [n][m]): Tài nguyên đã cấp.
- Request (Matrix [n][m]): Tài nguyên mà tiến trình đang yêu cầu.
BOOL Deadlock(Current Resource-Allocation State) {
Work = Available;
for (i = 0; i < n; i++) {
if (Allocation[i] != 0) // Nếu tiến trình đang giữ tài nguyên
Finish[i] = false;
else
Finish[i] = true; // Tiến trình không giữ tài nguyên, có thể kết thúc
}
while (true) {
bool found = false;
for (i = 0; i < n; i++) {
if (Finish[i] == false && Request[i] <= Work) { // Nếu Pi có thể được
Work = Work + Allocation[i]; // Giả định Pi hoàn thành
Finish[i] = true;


## Trang 95
<a id="p95"></a>

3.5 Xử lý bế tắc 95
found = true;
break;
}
}
if (!found) break;
}
// Nếu có bất kỳ Finish[i] nào là false, thì tiến trình Pi đó đang bị bế tắc
for (i = 0; i < n; i++) {
if (Finish[i] == false)
return true; // Phát hiện bế tắc
}
return false; // Không có bế tắc
}
Khắc phục bế tắc
Khi bế tắc được nhận biết, cần có một chiến lược để giải quyết nó.
1. Kết thúc tiến trình (Process Termination):
- Hủy bỏ tất cả các tiến trình bị bế tắc: Cách nhanh chóng nhất để phá vỡ bế tắc nhưng có thể gây tốn kém vì các tiến trình có thể đã thực hiện một phần công việc đáng kể.
- Hủy bỏ từng tiến trình một cho đến khi bế tắc không còn: Sau mỗi lần hủy bỏ, thuật toán nhận biết bế tắc được chạy lại. Điều này đòi hỏi lựa chọn "nạn nhân" (victim) dựa trên một số tiêu chí để tối thiểu hóa chi phí (ví dụ: độ ưu tiên của tiến trình, thời gian tiến trình đã thực thi, số lượng tài nguyên tiến trình đang giữ, số lượng tài nguyên tiến trình cần để hoàn thành).
- Vấn đề: Việc hủy bỏ một tiến trình có thể dẫn đến mất dữ liệu (nếu tiến trình đang cập nhật file).
2. Trưng dụng tài nguyên (Resource Preemption):
- Chọn nạn nhân: Chọn một tiến trình để trưng dụng tài nguyên của nó. Các tiêu chí lựa chọn nạn nhân tương tự như trong việc kết thúc tiến trình.


## Trang 96
<a id="p96"></a>

96 Tài nguyên găng và điều độ tiến trình
- Quay lui (Rollback): Khi một tài nguyên bị trưng dụng từ một tiến trình, tiến trình đó phải được đưa về một trạng thái an toàn trước đó và bắt đầu lại từ trạng thái đó. Điều này yêu cầu hệ thống phải lưu giữ thông tin trạng thái của tiến trình (checkpoint).
- Đói tài nguyên (Starvation): Một tiến trình có thể liên tục bị chọn làm nạn nhân và bị trưng dụng tài nguyên, dẫn đến việc nó không bao giờ có thể hoàn thành công việc. Để tránh nạn đói, cần có một cơ chế đảm bảo rằng một tiến trình không bị chọn làm nạn nhân quá nhiều lần
(ví dụ: gán độ ưu tiên cao hơn cho các tiến trình đã bị rollback nhiều lần).
Bài tập
Bài 3.1: Phương pháp xử lý điều độ bằng thuật toán Dekker cho hai tiến trình
P0 và P1 hoạt động như sau:
boolean flag; /* initially false */
int turn;
while (true) {
flag[i] = true;
while (flag[j]) {
if (turn == j) {
flag[i] = false;
while (turn == j); /* do nothing */
flag[i] = true;
}
}
/* critical section */
turn = j;
flag[i] = false;
/* remainder section */
}
Với i = 0 hoặc 1. Chứng minh rằng thuật toán thỏa mãn ba yêu cầu để điều độ đoạn găng.
Bài 3.2: Minh họa cách sử dụng semaphore nhị phân để triển khai loại trừ lẫn nhau giữa n tiến trình.


## Trang 97
<a id="p97"></a>

3.5 Xử lý bế tắc 97
Bài 3.3: Xét một hệ thống ngân hàng sử dụng hai hàm: deposit(amount) và withdraw(amount) để thực hiện thao tác gửi tiền và rút tiền khỏi tài khoản. Giả sử có hai vợ chồng dùng chung tài khoản ngân hàng. Tại một thời điểm, cả hai cùng thực hiện lệnh người chồng gọi lệnh rút tiền, còn người vợ gửi tiền vào. Hãy mô tả điều kiện tranh chấp có thể xảy ra, và làm gì để ngăn chặn điều kiện tranh chấp này.
Bài 3.4: Mã giả phía dưới minh họa các thao tác thêm (push()) và lấy (pop()) của ngăn xếp. Giả sử thuật toán này có thể được sử dụng trong môi trường đa nhiệm, hãy trả lời các câu hỏi sau:
(a) Dữ liệu nào có điều kiện tranh chấp?
(b) Xử lý điều kiện tranh chấp như thế nào?
push(item) {
if (top < SIZE) {
stack[top] = item;
top++;
}
}
pop() {
if (!is_empty()) {
top--;
return stack[top];
}
}
is_empty() {
if (top == 0)
return true;
else
return false;
}
Bài 3.5: Cho một mảng gồm N thực hiện đoạn mã sau để cộng các phần tử trong mảng trong hệ thống chứa N bộ xử lý (mỗi bộ xử lý thao tác trên một phần tử của mảng).
for j = 1 to log 2(N) {


## Trang 98
<a id="p98"></a>

98 Tài nguyên găng và điều độ tiến trình
for k = 1 to N {
if ((k + 1) % pow(2,j) == 0) {
values[k] += values[k - pow(2,(j-1))]
}
}
}
Sau khi thực hiện thì tổng của các phần tử của mảng lưu trữ ở vị trí cuối cùng của mảng. Hỏi có điều kiện tranh chấp trong ví dụ trên không? Nếu có thì hãy nêu ví dụ minh họa, nếu không thì chứng minh thuật toán này không có điều kiện tranh chấp.
Bài 3.6: Thiết kế chống bế tắc cho các cấu trúc dữ liệu như ngăn xếp, hàng đợi và danh sách liên kết. Hãy xem xét chương trình thiết kế ngăn xếp sử dụng biểu diễn các phần tử dưới dạng danh sách liên kết có đáp ứng điều kiện tranh chấp không?
typedef struct node {
value_t data;
struct node *next;
} Node;
Node *top; // top of stack
void push(value_t item) {
Node *old_node;
Node *new_node;
new_node = malloc(sizeof(Node));
new_node->data = item;
do {
old_node = top;
new_node->next = old_node;
}while (compare_and_swap(top,old_node,new_node) != old_node);
}
value_t pop() {
Node *old_node;
Node *new_node;
do {
old_node = top;
if (old_node == NULL)


## Trang 99
<a id="p99"></a>

3.5 Xử lý bế tắc 99
return NULL;
new_node = old_node->next;
}while (compare_and_swap(top,old_node,new_node) != old_node);
return old_node->data;
}
Bài 3.7: Khi triển khai đèn báo semaphore thường cung cấp hàm getV alue() để trả về giá trị của đèn báo. Để chống bế tắc thì trước khi gọi hàm này sẽ gọi hàm wait() khi đèn báo semaphore > 0.
if (getValue(&sem) > 0)
wait(&sem);
Đưa ra vấn đề tiềm ẩn của phương pháp này, và giải thích tại sao?
Bài 3.8: Giải thích tại sao công cụ đồng bộ hóa bằng vô hiệu hóa ngắt không phù hợp với hệ thống đơn bộ xử lý?
Bài 3.9: Xét phương pháp cài đặt khóa loại trừ lẫn nhau (mutex lock) bằng cách dùng lệnh compare_and_swap() với cấu trúc dữ liệu sau:
typedef struct {
int available;
} lock;
Giá trị (available == 0) khóa mở, và giá trị (available == 1) là khóa đóng.
Hãy sử dụng cấu trúc này, minh họa cài đặt cho các hàm sau sử dụng hàm compare_and_swap():
- void acquire(lock ∗ mutex) hàm chờ đến khi khóa mở
- void release(lock ∗ mutex) hàm giải phóng khóa
Bài 3.10: Một máy chủ web hoạt động theo cơ chế đa luồng muốn theo dõi số lượng yêu cầu từ người dùng (được gọi là lượt truy cập). Hai chiến lược sau được cài đặt tránh tranh chấp trên biến hits. Chiến lược đầu tiên là sử dụng khóa loại trừ lẫn nhau (mutexlock) khi cập nhật hits như sau:
int hits;
mutex_lock hit_lock;


## Trang 100
<a id="p100"></a>

100 Tài nguyên găng và điều độ tiến trình
Allocation Max Available
T0 A B C D A B C D A B C D
T1 0 0 1 2 0 0 1 2 1 5 2 0
T2 1 0 0 0 1 7 5 0
T3 1 3 5 4 2 3 5 6
T4 0 6 3 2 0 6 5 2
T5 0 0 1 4 0 6 5 6
Bảng 3.1: Ma trận Allocation, Max và Available của hệ thống
hit_lock.acquire();
hits++;
hit_lock.release();
Chiến lược thứ hai thì sử dụng một biến nguyên có tính nguyên tử (atomic integer):
atomic_t hits;
atomic_inc(&hits);
Giải thích chiến lược nào trong hai chiến lược này hiệu quả hơn?
Bài 3.11: Thông tin về các tiến trình và tài nguyên tại một thời điểm như sau:
Hỏi:
(a) Tạo ma trận Need
(b) Thời điểm hiện tại hệ thống có an toàn không?
(c) Nếu tiến trình T1 cần thêm số lượng tài nguyên (0, 4, 2, 0) thì yêu cầu có được đáp ứng không?


## Trang 101
<a id="p101"></a>

Chương 4
Quản lý bộ nhớ
4.1 Tổng quan . . . . . . . . . . . . . . . . . . . . . . . . . . . . 101
4.2 Các chiến lược quản lý bộ nhớ . . . . . . . . . . . . . . . 107
4.3 Bộ nhớ ảo . . . . . . . . . . . . . . . . . . . . . . . . . . . . 118
4.4 Quản lý bộ nhớ trong VXL họ Intel . . . . . . . . . . . . 122
Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 124
4.1 Tổng quan
Quản lý bộ nhớ là một trong những chức năng cốt lõi và phức tạp nhất của hệ điều hành. Mục đích chính của một hệ thống máy tính là thực hiện các chương trình. Để một chương trình có thể thực thi, toàn bộ hoặc ít nhất một phần của nó phải nằm trong bộ nhớ chính. Các byte nội dung đang được thực thi hoặc truy cập tại thời điểm quan sát được gọi là "byte tích cực". Phần chương trình chưa được đưa vào bộ nhớ chính sẽ được lưu trữ trên bộ nhớ thứ cấp (ví dụ: đĩa cứng). Điều này đã dẫn đến khái niệm về Bộ nhớ ảo, cho phép lập trình viên không cần lo lắng về giới hạn của bộ nhớ vật lý.
Để sử dụng CPU hiệu quả và tăng tốc độ đáp ứng của hệ thống, hệ điều hành cần luân chuyển CPU thường xuyên giữa các tiến trình, một phần của quá trình điều phối CPU. Điều này đòi hỏi phải có nhiều tiến trình sẵn sàng nằm trong bộ nhớ cùng một lúc. Hệ số song song của hệ thống là số lượng tiến trình đồng thời tồn tại trong bộ nhớ. Sự tồn tại của nhiều sơ đồ quản lý bộ nhớ khác nhau thường đòi hỏi sự trợ giúp từ phần cứng, và thiết kế phần cứng có thể được tích hợp chặt


## Trang 102
<a id="p102"></a>

102 Quản lý bộ nhớ
chẽ với hệ điều hành để tối ưu hóa hiệu suất.
4.1.1 Các bước xử lý chương trình ứng dụng và liên kết địa chỉ
Một chương trình ứng dụng trải qua nhiều giai đoạn trước khi được thực thi, và tại mỗi giai đoạn, địa chỉ của các lệnh và dữ liệu có thể được xác định.
Phân cấp bộ nhớ và chương trình
Bộ nhớ là một tài nguyên quan trọng của hệ thống, được đặc trưng bởi kích thước và tốc độ truy cập. Bộ nhớ được phân cấp theo tốc độ truy cập, từ nhanh nhất đến chậm nhất:
- Thanh ghi (Registers): Là đơn vị lưu trữ cơ bản nhất trong CPU. Có kích thước nhỏ (bytes), tốc độ truy cập cực nhanh (tốc độ CPU, cỡ nano giây).
- Bộ nhớ đệm (Cache): Nằm gần CPU hơn so với bộ nhớ chính. Có thể có nhiều cấp (L1, L2, L3) trên vi xử lý. Kích thước từ Kilobytes đến Megabytes, tốc độ nhanh (chục đến trăm nano giây).
- Bộ nhớ chính (Main Memory/RAM): Là mảng các ô nhớ (bytes hoặc words), mỗi ô có một địa chỉ vật lý duy nhất, dùng để lưu trữ dữ liệu và chương trình. Kích thước từ Megabytes đến Gigabytes, tốc độ truy cập micro giây. CPU chỉ có thể tải lệnh và dữ liệu từ bộ nhớ chính để thực thi. Bộ nhớ chính thường là thiết bị lưu trữ dễ bay hơi (volatile storage), nghĩa là nó mất nội dung khi mất điện, do đó dữ liệu cần được ghi vào bộ nhớ không bay hơi để bảo vệ.
- Bộ nhớ điện tĩnh (Nonvolatile Memory - NVM): Các thiết bị như flash memory, thường dùng trong SSDs, USB drives, và trên bo mạch chủ của thiết bị di động. Chúng nhanh hơn ổ cứng truyền thống nhưng chậm hơn RAM.
Các thiết bị NVM nói chung nhanh hơn ổ đĩa cứng.
- Bộ nhớ lưu trữ thứ cấp (Secondary Storage/Disk): Kích thước từ Gi- gabytes đến Terabytes, tốc độ truy cập mili giây (ví dụ: đĩa cứng HDD, SSD).
Chương trình thường tồn tại trên thiết bị này dưới dạng các tệp nhị phân thực thi được. Ổ cứng là loại thiết bị lưu trữ không bay hơi phổ biến nhất, cung cấp khả năng lưu trữ lâu dài cho cả chương trình và dữ liệu.
- Băng từ, đĩa quang: Kích thước gần như không giới hạn, tốc độ truy cập chậm (vài giây).


## Trang 103
<a id="p103"></a>

4.1 Tổng quan 103
Các hệ thống lưu trữ này tạo thành một hệ thống cấp bậc lưu trữ (storage- device hierarchy) dựa trên tốc độ và chi phí, với bộ nhớ nhỏ hơn và nhanh hơn nằm gần CPU hơn.
Đơn vị lưu trữ:
- Bit: Đơn vị lưu trữ cơ bản nhất, chứa một trong hai giá trị 0 hoặc 1.
- Byte: Là 8 bit, và trên hầu hết các máy tính, nó là khối lưu trữ tiện lợi nhỏ nhất. Ví dụ, hầu hết các máy tính không có lệnh để di chuyển một bit mà có lệnh để di chuyển một byte.
- Word: Là đơn vị dữ liệu gốc của kiến trúc máy tính, được tạo thành từ một hoặc nhiều byte. Ví dụ, một máy tính có thanh ghi 64-bit và địa chỉ bộ nhớ
64-bit thường có các word 64-bit (8-byte). Máy tính thực hiện nhiều hoạt động với kích thước word gốc của nó thay vì từng byte một.
Để thực thi, một chương trình phải được đưa vào bộ nhớ chính và được đặt trong ngữ cảnh của một tiến trình. Các tiến trình chưa được nạp vào bộ nhớ chính sẽ nằm trong một hàng đợi vào (input queue) trên bộ nhớ ngoài (thường là đĩa), chờ đợi để được đưa vào bộ nhớ chính.
Quá trình thực hiện chương trình bao gồm:
1. Nạp chương trình vào bộ nhớ: Đọc và phân tích tệp thực thi (ví dụ: file
‘.com‘, file ‘.exe‘). Hệ điều hành sẽ xin vùng nhớ để nạp chương trình từ file trên đĩa và thiết lập các tham số, các thanh ghi tới các giá trị thích hợp.
2. Thực thi chương trình: CPU lấy các lệnh từ bộ nhớ tại vị trí được xác định bởi bộ đếm chương trình (Program Counter). Ví dụ, trên các bộ xử lý Intel
80x86, là cặp thanh ghi CS:IP. CPU giải mã lệnh, có thể lấy thêm toán hạng từ bộ nhớ, thực hiện lệnh, và lưu kết quả vào bộ nhớ tại một địa chỉ xác định nếu cần thiết.
3. Kết thúc: Sau khi thực hiện xong, hệ điều hành giải phóng vùng không gian nhớ dành cho chương trình.
Một vấn đề quan trọng là chương trình có thể được nạp vào vị trí bất kỳ trong bộ nhớ và khi thực hiện, chương trình sẽ sinh ra một chuỗi các địa chỉ bộ nhớ.
Các kiểu địa chỉ và thời điểm liên kết
Địa chỉ có thể được xác định tại các giai đoạn khác nhau trong quá trình xử lý chương trình ứng dụng:


## Trang 104
<a id="p104"></a>

104 Quản lý bộ nhớ
- Địa chỉ biểu tượng (Symbolic Address): Là tên của các đối tượng trong chương trình nguồn (ví dụ: ‘counter‘, ‘x‘, ‘y‘).
- Địa chỉ tương đối (Relative Address): Được sinh ra từ địa chỉ biểu tượng trong giai đoạn dịch (compiler). Là vị trí tương đối của đối tượng kể từ đầu một module (ví dụ: byte thứ 10 kể từ đầu module). Đối với các bộ xử lý PC, địa chỉ tương đối có dạng ‘<Seg:Ofs>‘ được chuyển đổi thành địa chỉ vật lý bằng công thức ‘Seg * 16 + Ofs‘. Ví dụ, lệnh ‘JMP +08‘ trong ngôn ngữ máy là một địa chỉ tương đối, nhảy tới vị trí cách vị trí hiện tại 8 ô.
- Địa chỉ tuyệt đối (Absolute Address): Được sinh ra từ địa chỉ tương đối trong giai đoạn nạp chương trình thực thi vào bộ nhớ. Là địa chỉ vật lý thực tế của đối tượng trong bộ nhớ, tức là địa chỉ của một phần tử (byte/word) của bộ nhớ. Ví dụ, lệnh ‘JMP 010A‘ nghĩa là nhảy tới ô nhớ có vị trí ‘010Ah‘ tại cùng đoạn mã lệnh (CS). Nếu ‘CS=1555h‘, địa chỉ vật lý sẽ là ‘1555h*10h+010Ah
= 1560Ah‘.
Việc xác định địa chỉ (hay còn gọi là liên kết địa chỉ - address binding) câu lệnh và dữ liệu trong bộ nhớ có thể thực hiện tại các giai đoạn khác nhau:
- Giai đoạn dịch (Compile Time): Nếu biết chính xác chương trình sẽ được nạp vào đâu trong bộ nhớ (địa chỉ bắt đầu cố định), trình biên dịch có thể sinh ra mã máy với các địa chỉ tuyệt đối. Tuy nhiên, nếu vị trí bắt đầu thay đổi, chương trình phải được dịch lại, gây bất tiện.
- Thời điểm nạp (Load Time): Nếu không biết trước chương trình sẽ nằm ở đâu trong bộ nhớ, trình biên dịch sẽ sinh ra mã với địa chỉ tương đối (relo- catable code). Việc xác định địa chỉ tuyệt đối sẽ được hoãn lại đến khi chương trình được nạp vào bộ nhớ bởi trình nạp (loader). Nếu vị trí bắt đầu của chương trình thay đổi, trình nạp chỉ cần tải lại chương trình với vị trí dịch chuyển mới.
- Đang thực thi (Execution Time): Đây là phương pháp phổ biến nhất được sử dụng trong nhiều hệ điều hành hiện đại. Nếu tiến trình có thể thay đổi vị trí trong bộ nhớ trong khi thực hiện (ví dụ: trong môi trường đa nhiệm có hoán đổi - swapping), việc xác định địa chỉ phải được hoãn lại cho đến thời điểm thực thi. Điều này thường đòi hỏi sự trợ giúp từ phần cứng, chẳng hạn như bộ quản lý bộ nhớ (MMU - Memory Management Unit), để chuyển đổi địa chỉ logic thành địa chỉ vật lý trong thời gian chạy.


## Trang 105
<a id="p105"></a>

4.1 Tổng quan 105
Sự phân biệt giữa Địa chỉ logic (Logical Address) hay Địa chỉ ảo (Virtual
Address) và Địa chỉ vật lý (Physical Address) là rất quan trọng:
- Địa chỉ logic: Được sinh ra bởi CPU trong một tiến trình. Đây là địa chỉ mà người lập trình nhìn thấy và thao tác.
- Địa chỉ vật lý: Địa chỉ thực tế của một ô nhớ (byte/word) trong bộ nhớ chính. Địa chỉ logic được bộ quản lý bộ nhớ (MMU) chuyển đổi sang địa chỉ vật lý khi tiến trình truy cập đối tượng trong chương trình.
4.1.2 Các cấu trúc chương trình
Các chương trình có thể được tổ chức theo nhiều cấu trúc khác nhau để tối ưu hóa việc sử dụng bộ nhớ và hiệu suất.
Cấu trúc tuyến tính (Linear Structure)
Trong cấu trúc tuyến tính, tất cả các module của chương trình (ví dụ: M0, M1,
M2, M3) được biên tập và liên kết thành một chương trình hoàn chỉnh duy nhất.
Chương trình này chứa đầy đủ thông tin để thực thi, với tất cả các tham chiếu địa chỉ ngoài đã được thay bằng giá trị cụ thể. Khi thực thi, chương trình chỉ cần được định vị một lần trong bộ nhớ.
- Ưu điểm: Đơn giản, dễ tổ chức biên tập và định vị chương trình. Thời gian thực hiện nhanh chóng. Tính lưu động cao, nghĩa là chương trình có thể chạy ở bất cứ đâu trong bộ nhớ vật lý miễn là có đủ không gian liên tục.
- Nhược điểm: Lãng phí bộ nhớ vì không phải toàn bộ chương trình đều cần thiết cho việc thực hiện. Các đoạn chương trình xử lý lỗi hoặc các nhánh ít khi được thực hiện không cần phải nằm trong bộ nhớ. Không thể thực hiện các chương trình có kích thước lớn hơn kích thước bộ nhớ vật lý sẵn có.
Cấu trúc nạp động (Dynamic Loading)
Trong cấu trúc này, mỗi module của chương trình được biên tập riêng biệt. Hệ điều hành sẽ định vị module gốc khi chương trình bắt đầu thực thi. Các module khác chỉ được nạp vào bộ nhớ khi chúng thực sự được gọi tới. Khi một module không còn cần thiết hoặc khi bộ nhớ thiếu, nó có thể được đưa ra khỏi bộ nhớ.
- Nguyên tắc hoạt động: Ban đầu, chỉ module gốc của chương trình được nạp vào bộ nhớ. Khi chương trình cần gọi một hàm hoặc truy cập dữ liệu từ


## Trang 106
<a id="p106"></a>

106 Quản lý bộ nhớ
một module khác, hệ điều hành sẽ kiểm tra xem module đó đã có trong bộ nhớ chưa. Nếu chưa, nó sẽ xin bộ nhớ và nạp module đó từ đĩa. Khi module không còn được sử dụng hoặc khi bộ nhớ trở nên khan hiếm, nó có thể được giải nạp (swap out) khỏi bộ nhớ để giải phóng không gian.
- Ưu điểm: Có thể thực thi các chương trình lớn hơn kích thước bộ nhớ vật lý.
Hiệu quả sử dụng bộ nhớ cao nếu được quản lý tốt, vì chỉ những phần thực sự cần thiết mới chiếm dụng RAM. Cho phép sử dụng vùng nhớ nhiều hơn phần dành cho chương trình.
- Nhược điểm: Tốc độ thực hiện có thể chậm do chi phí nạp/giải nạp module từ đĩa. Đòi hỏi người sử dụng hoặc lập trình viên phải chủ động quản lý việc nạp và xóa các module, làm giảm tính lưu động và tăng độ phức tạp của việc lập trình. Sai lầm trong quản lý có thể dẫn tới lãng phí bộ nhớ và tăng thời gian thực hiện.
Cấu trúc liên kết động (Dynamic Linking - DLL)
Thay vì liên kết tất cả các thư viện vào tệp thực thi tại thời điểm biên dịch, liên kết động hoãn việc liên kết các thư viện cho đến khi chương trình thực thi. Một phần mã nhỏ (gọi là stub) được đặt trong chương trình thực thi. Khi chương trình gọi một hàm trong thư viện liên kết động (DLL - Dynamic Link Library), stub sẽ tìm kiếm thủ tục tương ứng trong thư viện đã có trong bộ nhớ. Nếu tìm thấy, stub sẽ được thay thế bằng địa chỉ của thủ tục đó và thủ tục được thực thi. Nếu không tìm thấy trong bộ nhớ, hệ điều hành sẽ nạp thư viện từ đĩa vào.
- Ưu điểm: Giảm kích thước tệp thực thi vì không cần sao chép mã thư viện vào mỗi ứng dụng. Tiết kiệm bộ nhớ vật lý vì nhiều tiến trình có thể chia sẻ cùng một bản sao của thư viện trong bộ nhớ. Dễ dàng cập nhật thư viện mà không cần biên dịch lại tất cả các ứng dụng sử dụng nó. Hữu ích cho việc xây dựng các thư viện lớn được nhiều ứng dụng sử dụng.
- Nhược điểm: Tăng chi phí thời gian thực thi ban đầu do quá trình tìm kiếm và liên kết.
Cấu trúc Overlays
Cấu trúc Overlays được sử dụng để chạy các chương trình có kích thước lớn hơn bộ nhớ vật lý có sẵn. Chương trình được chia thành các phân đoạn logic gọi là overlays, được tổ chức theo các mức (levels).


## Trang 107
<a id="p107"></a>

4.2 Các chiến lược quản lý bộ nhớ 107
- Nguyên tắc hoạt động:
- Mức 0: Chứa module gốc (root), có nhiệm vụ nạp và định vị các module khác. Module này luôn nằm trong bộ nhớ.
- Mức 1: Chứa các module được gọi từ các module ở mức 0 và không đồng thời tồn tại. Nghĩa là, nếu module A và module B cùng thuộc mức 1 và không bao giờ được gọi cùng một lúc, chúng có thể chia sẻ cùng một vùng bộ nhớ vật lý.
- Các mức tiếp theo được tổ chức tương tự, mỗi mức chứa các module không đồng thời tồn tại.
- Quản lý bộ nhớ: Bộ nhớ cũng được chia thành các mức ứng với mức chương trình. Kích thước của mỗi mức bộ nhớ bằng kích thước của module lớn nhất trong cùng mức. Khi thực thi, hệ thống nạp module mức 0 như một chương trình tuyến tính. Khi cần một module khác, hệ thống sẽ nạp module đó vào mức bộ nhớ tương ứng. Nếu có module đồng cấp đang tồn tại trong bộ nhớ, module cũ sẽ bị đưa ra ngoài (overlayed).
- Thông tin bổ sung: Để có thể sử dụng cấu trúc Overlays, người lập trình phải cung cấp thông tin chi tiết về cấu trúc overlay (ví dụ: chương trình bao nhiêu mức, mỗi mức gồm những module nào, module nào không đồng thời tồn tại). Thông tin này thường được lưu trong một file (sơ đồ overlay).
- Ưu điểm: Cho phép chạy các chương trình lớn hơn kích thước bộ nhớ vật lý.
- Nhược điểm: Yêu cầu người lập trình phải cung cấp thông tin phụ trợ rất phức tạp và dễ mắc lỗi. Hiệu quả sử dụng bộ nhớ phụ thuộc vào cách tổ chức các module trong chương trình và các thông tin được cung cấp. Nếu tồn tại một module có kích thước lớn hơn các module khác cùng mức rất nhiều, hiệu quả sử dụng bộ nhớ sẽ giảm rõ rệt. Quá trình nạp các module là động, nhưng cấu trúc chương trình mang tính tĩnh, không thay đổi trong các lần thực hiện, do đó việc cung cấp thêm bộ nhớ tự do không làm thay đổi hiệu quả. Cấu trúc
Overlays ít được sử dụng trong các hệ điều hành hiện đại vì sự phức tạp của nó và sự xuất hiện của bộ nhớ ảo.
4.2 Các chiến lược quản lý bộ nhớ
Các hệ điều hành sử dụng nhiều chiến lược khác nhau để quản lý bộ nhớ chính, mục tiêu là tối ưu hóa việc sử dụng tài nguyên và hỗ trợ đa chương trình.


## Trang 108
<a id="p108"></a>

108 Quản lý bộ nhớ
4.2.1 Chiến lược phân chương cố định
Đây là một trong những chiến lược quản lý bộ nhớ đơn giản nhất và thường được sử dụng trong các hệ thống đơn chương trình hoặc đa chương trình ban đầu.
- Nguyên tắc: Bộ nhớ chính được chia thành n phần cố định, gọi là các chương
(partitions). Các chương này không nhất thiết phải có kích thước bằng nhau.
Mỗi chương được sử dụng như một vùng nhớ độc lập. Tại một thời điểm, chỉ một chương trình được phép tồn tại trong mỗi chương, và chương trình đó sẽ nằm trong vùng nhớ cho đến khi kết thúc. Hệ điều hành thường chiếm giữ một vùng nhớ cố định (ví dụ: ở vùng nhớ thấp hoặc trong ROM).
- Đơn chương trình: Trong trường hợp đơn giản nhất, chỉ có một chương trình ứng dụng được phép chạy cùng với hệ điều hành. Hệ điều hành có thể nằm ở vùng nhớ thấp, hoặc trong ROM (ví dụ: BIOS của IBM-PC), hoặc phần ROM chứa các trình điều khiển và phần RAM chứa hệ điều hành MS-DOS.
- Vấn đề hàng đợi: Khi có nhiều tiến trình yêu cầu bộ nhớ:
- Có thể có một hàng đợi chung cho tất cả các chương.
- Hoặc mỗi chương có một hàng đợi riêng, và các tiến trình chờ đợi được nạp vào chương phù hợp.
- Ưu điểm:
* Đơn giản, dễ tổ chức và bảo vệ: Việc quản lý bộ nhớ trở nên dễ dàng.
Chương trình và vùng nhớ có thể có một khóa bảo vệ. Khi nạp chương trình, hệ điều hành so sánh hai khóa để đảm bảo tính toàn vẹn và bảo mật.
* Giảm thời gian tìm kiếm vùng nhớ trống.
- Nhược điểm:
* Giới hạn mức độ đa chương trình: Hệ số song song không thể vượt quá n (số lượng chương), do đó không tận dụng tối đa được CPU.
* Phân mảnh trong (Internal Fragmentation): Nếu một chương trình nhỏ được nạp vào một chương lớn hơn nhu cầu của nó, phần bộ nhớ còn lại trong chương đó sẽ bị lãng phí và không thể sử dụng cho chương trình khác.
* Không hiệu quả cho chương trình lớn: Nếu kích thước chương trình lớn hơn kích thước chương lớn nhất, nó không thể được nạp vào bộ nhớ. Thậm chí khi tổng bộ nhớ tự do còn lớn, nhưng nếu không có chương nào đủ lớn,


## Trang 109
<a id="p109"></a>

4.2 Các chiến lược quản lý bộ nhớ 109
không thể nạp thêm chương trình. Để giải quyết, có thể phải sửa lại cấu trúc chương bằng cách kết hợp một số chương kề nhau.
* Chi phí sao lưu module điều khiển: Có thể phải sao các module điều khiển ra làm nhiều bản và lưu ở nhiều nơi.
- Ứng dụng: Thường dùng cho quản lý các đĩa dung lượng lớn. Một số hệ điều hành thời kỳ đầu như IBM OS/360 (Multiprogramming with a Fixed number of Task - OSMFT) đã sử dụng chiến lược này.
4.2.2 Chiến lược phân chương động
Để khắc phục nhược điểm của phân chương cố định, phân chương động cho phép các vùng nhớ được cấp phát linh hoạt theo kích thước chương trình.
- Nguyên tắc: Chỉ có một danh sách quản lý bộ nhớ tự do. Thời điểm ban đầu, toàn bộ bộ nhớ (ngoại trừ phần của hệ điều hành) là một vùng trống lớn duy nhất (hole).
* Khi một tiến trình yêu cầu bộ nhớ, hệ điều hành tìm trong danh sách vùng trống một phần tử đủ lớn cho yêu cầu.
* Nếu tìm thấy, vùng trống đó được chia thành hai phần: một phần cấp phát theo yêu cầu của tiến trình, và phần còn lại được trả lại danh sách vùng trống tự do.
* Nếu không tìm thấy vùng trống phù hợp, tiến trình phải chờ cho tới khi có được một vùng trống thỏa mãn. Trong thời gian chờ đợi, hệ thống có thể cho phép tiến trình khác trong hàng đợi thực hiện (nếu độ ưu tiên đảm bảo).
* Khi một tiến trình kết thúc, vùng nhớ chiếm được của nó được trả về danh sách quản lý vùng trống tự do. Hệ điều hành cố gắng kết hợp vùng nhớ vừa giải phóng với các vùng trống liền kề nếu có để tạo thành một vùng lớn hơn, tránh phân mảnh.
- Chiến lược lựa chọn vùng trống: Khi có nhiều vùng trống đủ lớn, hệ điều hành cần một chiến lược để lựa chọn vùng trống phù hợp nhất:
* First Fit (Vừa đủ đầu tiên): Cấp phát vùng trống đầu tiên trong danh sách đủ lớn. Ưu điểm là nhanh chóng, nhưng có thể dẫn đến phân mảnh ở đầu bộ nhớ và thường tạo ra các lỗ nhỏ ở giữa các vùng nhớ.
* Best Fit (Vừa vặn nhất): Cấp phát vùng trống nhỏ nhất đủ lớn. Thuật toán này quét toàn bộ danh sách vùng trống hoặc sử dụng một danh sách


## Trang 110
<a id="p110"></a>

110 Quản lý bộ nhớ
được sắp xếp theo kích thước. Ưu điểm là tạo ra các vùng trống còn lại rất nhỏ, nhưng có nhược điểm là tăng số lượng phân mảnh và tốn thời gian tìm kiếm.
* Worst Fit (Lớn nhất): Cấp phát vùng trống lớn nhất. Thuật toán này cũng quét toàn bộ danh sách vùng trống. Ưu điểm là giữ lại các vùng trống lớn hơn cho các yêu cầu lớn, nhưng có thể tạo ra các vùng trống trung bình không đủ lớn cho các yêu cầu khác.
- Cấp phát Buddy (Buddy Allocation): Là một phương pháp đặc biệt để quản lý vùng trống, sử dụng chiến lược chia đôi liên tiếp.
* Cấp phát nhớ: Với một yêu cầu K bytes, hệ thống duy trì các danh sách vùng trống có kích thước theo lũy thừa của 2 (ví dụ: 1K, 2K, 4K, ..., 2N bytes).
Nó tìm phần tử nhỏ nhất có kích thước lớn hơn hoặc bằng K. Nếu phần tử nhỏ nhất đó lớn hơn 2K, nó sẽ chia đôi liên tiếp vùng trống tìm được cho tới khi thu được vùng trống nhỏ nhất có kích thước lớn hơn K. Vùng trống này được cấp phát cho yêu cầu. Với bộ nhớ kích thước N, chỉ cần duyệt log2N danh sách, giúp cấp phát nhanh chóng.
* Thu hồi vùng nhớ: Khi một vùng nhớ được giải phóng, nó cố gắng kết hợp với "buddy" của nó (vùng kề nhau có cùng kích thước và được tạo ra từ cùng một lần chia đôi trước đó). Quá trình kết hợp này tiếp tục cho đến khi tạo ra vùng trống lớn nhất có thể. Thu hồi cũng rất nhanh.
- Vấn đề bố trí lại bộ nhớ (Compaction): Sau một thời gian hoạt động, các tiến trình được nạp và giải phóng tạo ra các vùng trống nằm rải rác khắp nơi, gây ra hiện tượng phân mảnh ngoài (external fragmentation). Mặc dù tổng dung lượng bộ nhớ tự do còn lớn, nhưng không có vùng trống nào đủ lớn để chứa một yêu cầu cụ thể. Để giải quyết, cần phải dồn dịch các tiến trình lại gần nhau để tạo ra một vùng trống lớn hơn. Điều này phức tạp vì địa chỉ các đối tượng trong tiến trình thay đổi. Để hỗ trợ, cần sử dụng thanh ghi dịch chuyển (relocation register) chứa giá trị bằng độ dịch chuyển của tiến trình. Vấn đề là lựa chọn phương pháp dồn dịch để chi phí nhỏ nhất
(ví dụ: dịch chuyển tất cả về một phía để tạo vùng trống lớn nhất, hoặc dịch chuyển để tạo ngay một vùng trống vừa vặn cho một tiến trình đang chờ).
- Phương pháp tráo đổi (Swapping): Là một kỹ thuật bổ trợ cho phép hệ điều hành đưa một tiến trình (hoặc một phần của tiến trình) ra khỏi bộ nhớ chính (swap out) sang bộ nhớ thứ cấp (thường là đĩa) để giải phóng vùng nhớ.
Sau đó, một tiến trình khác có thể được nạp vào bộ nhớ. Khi tiến trình cũ


## Trang 111
<a id="p111"></a>

4.2 Các chiến lược quản lý bộ nhớ 111
được đưa trở lại bộ nhớ (swap in), nó có thể được đặt vào một vị trí khác, đòi hỏi sự hỗ trợ của thanh ghi dịch chuyển. Việc lựa chọn tiến trình để swap out thường dựa trên độ ưu tiên, thời gian chờ đợi, hoặc kích thước.
- Nhận xét:
* Ưu điểm: Không phải sao lưu module điều khiển ra nhiều nơi. Tăng/giảm hệ số song song linh hoạt tùy theo số lượng và kích thước chương trình.
* Nhược điểm: Vẫn không thực hiện được chương trình có kích thước lớn hơn kích thước bộ nhớ vật lý. Gây ra hiện tượng "rác" (garbage) - bộ nhớ không được sử dụng nhưng cũng không nằm trong danh sách quản lý vùng trống tự do (do lỗi hệ điều hành hoặc phần mềm phá hoại). Gây ra phân mảnh ngoài (external fragmentation) (vùng nhớ tự do được quản lý đầy đủ, nhưng nằm rải rác nên không sử dụng được cho yêu cầu lớn) và phân mảnh trong (internal fragmentation) (vùng nhớ dành cho chương trình nhưng không được chương trình sử dụng tới hoàn toàn).
4.2.3 Chiến lược phân đoạn
Chiến lược phân đoạn nhìn nhận chương trình theo quan điểm của người lập trình, chia chương trình thành các đơn vị logic có ý nghĩa.
- Quan điểm người dùng và cấu trúc chương trình: Một chương trình thường gồm nhiều module khác nhau như chương trình chính, các chương trình con/hàm, các biến toàn cục, các cấu trúc dữ liệu, ngăn xếp (stack), mảng, v.v. Mỗi đơn vị logic này là một đoạn (segment). Mỗi đoạn chiếm một vùng nhớ liên tục, có vị trí bắt đầu và kích thước riêng, và có thể nằm tại bất kỳ đâu trong bộ nhớ vật lý. Các phần tử trong đoạn được xác định bởi vị trí tương đối so với đầu đoạn (độ lệch). Người lập trình không cần quan tâm đến địa chỉ vật lý mà chỉ cần địa chỉ logic ‘<segment-name, offset>‘.
- Cấu trúc phân đoạn: Hệ điều hành duy trì một Bảng quản lý đoạn
(Segment Control Block - SCB) cho mỗi tiến trình. Mỗi phần tử của SCB ứng với một đoạn của chương trình và chứa các thông tin:
* Mark (0/1): Dấu hiệu cho biết đoạn đã tồn tại trong bộ nhớ vật lý (1) hay chưa (0).
* Address (Base): Địa chỉ cơ sở (vị trí bắt đầu vật lý) của đoạn trong bộ nhớ chính.
* Length (Limit): Độ dài của đoạn.


## Trang 112
<a id="p112"></a>

112 Quản lý bộ nhớ
* Ngoài ra, các trường như quyền truy cập (read/write/execute), bit đã truy cập (accessed bit), và bit đã sửa đổi (dirty bit) cũng có thể được lưu trữ.
- Chuyển đổi địa chỉ: Địa chỉ logic được CPU sinh ra có dạng ‘<s, d>‘, trong đó ‘s‘ là số hiệu đoạn (segment number) và ‘d‘ là độ lệch (offset) trong đoạn.
Quá trình chuyển đổi sang địa chỉ vật lý được thực hiện bởi phần cứng (MMU) với sự trợ giúp của hệ điều hành:
1. Kiểm tra ‘s‘ có hợp lệ không (‘s‘ phải nhỏ hơn độ dài của bảng đoạn, lưu trong STLR - Segment-table Length Register). Nếu ‘s‘ không hợp lệ, xảy ra lỗi.
2. Sử dụng STBR (Segment-table Base Register) (trỏ tới vị trí của SCB trong bộ nhớ) và ‘s‘ để tìm phần tử thứ ‘s‘ của SCB.
3. Kiểm tra trường dấu hiệu ‘M‘ của phần tử SCB:
- Nếu ‘M = 0‘: Đoạn ‘s‘ chưa tồn tại trong bộ nhớ vật lý. Xảy ra lỗi truy nhập. Hệ điều hành phải nạp đoạn từ bộ nhớ ngoài: (1) Xin vùng nhớ có kích thước được ghi trong trường ‘L‘ của SCB. (2) Tìm module tương ứng ở bộ nhớ ngoài và nạp vào vùng nhớ vừa xin. (3)
Cập nhật lại trường địa chỉ ‘A‘ và dấu hiệu ‘M‘ (đặt ‘M = 1‘). (4)
Sau đó, truy nhập bộ nhớ tiếp tục như trường hợp không gặp lỗi.
- Nếu ‘M = 1‘: Đoạn ‘s‘ đã tồn tại trong bộ nhớ.
4. Kiểm tra độ lệch ‘d‘ có hợp lệ không (‘d‘ phải nhỏ hơn độ dài đoạn ‘Ls‘).
Nếu ‘d‘ vượt quá độ dài đoạn, xảy ra lỗi truy cập bộ nhớ.
5. Địa chỉ vật lý được tính là ‘As + d‘.
- Ưu điểm:
* Loại trừ phân mảnh trong: Kích thước đoạn chính xác bằng kích thước module, do đó không lãng phí bộ nhớ bên trong đoạn. * Bảo vệ hiệu quả: Dễ dàng kiểm tra lỗi truy cập bộ nhớ (ví dụ: độ lệch vượt quá kích thước đoạn), kiểm soát tính chất truy cập (chỉ đọc cho đoạn mã, đọc/ghi cho dữ liệu), và quyền truy cập (user/system) bằng cách thêm trường quyền truy nhập vào
SCB. Viết vào đoạn mã chỉ đọc sẽ gây lỗi truy cập. * Chia sẻ đoạn: Cho phép nhiều tiến trình chia sẻ cùng một đoạn mã không tự sửa đổi (reentrant code) hoặc dữ liệu đọc-chỉ-đọc (ví dụ: thư viện hàm ‘sqrt()‘, soạn thảo văn bản). Các đoạn chia sẻ có thể được đặt ở các vị trí khác nhau trong không gian địa chỉ logic của các tiến trình nhưng cùng trỏ tới một vùng nhớ vật lý.
Tuy nhiên, việc sử dụng chung đoạn đòi hỏi đoạn dùng chung phải cùng số


## Trang 113
<a id="p113"></a>

4.2 Các chiến lược quản lý bộ nhớ 113
hiệu trong SCB của các tiến trình hoặc sử dụng truy nhập gián tiếp để đảm bảo tính linh hoạt. * Nạp động: Người dùng không cần tham gia vào việc nạp module.
- Nhược điểm:
* Phân mảnh ngoài (External Fragmentation): Các đoạn có kích thước khác nhau được nạp và giải phóng tạo ra các vùng trống rải rác, gây ra phân mảnh ngoài. Cần các kỹ thuật bố trí lại bộ nhớ như dồn dịch (compaction) hoặc tráo đổi (swapping) để khắc phục. Việc lựa chọn module cần đưa ra khỏi bộ nhớ (khi cần hoán đổi) có thể dựa trên các chiến lược như tồn tại lâu nhất, sử dụng cuối cách xa nhất, hoặc tần suất sử dụng thấp nhất, đòi hỏi các phương tiện ghi lại số lần và thời điểm truy nhập đoạn.
* Độ phức tạp: Hiệu quả sử dụng bộ nhớ và hiệu suất của hệ thống phụ thuộc vào cấu trúc chương trình.
4.2.4 Chiến lược phân trang
Phân trang là một chiến lược quản lý bộ nhớ phổ biến, giải quyết vấn đề phân mảnh ngoài bằng cách chia bộ nhớ thành các khối có kích thước cố định.
- Nguyên tắc:
* Bộ nhớ vật lý được chia thành các khối có kích thước bằng nhau, gọi là khung trang (frames). Các khung trang được đánh số 0, 1, 2, ... và là đơn vị phân phối bộ nhớ.
* Bộ nhớ logic (không gian địa chỉ của chương trình) cũng được chia thành các khối có kích thước bằng khung trang vật lý, gọi là trang (pages).
* Khi thực thi chương trình, các trang logic được nạp vào các khung trang vật lý (có thể không liên tục).
* Hệ điều hành duy trì Bảng quản lý trang (Page Table) cho mỗi tiến trình, dùng để xác định mối quan hệ giữa trang logic và khung trang vật lý.
Mỗi phần tử của bảng trang ứng với một trang logic và chứa số hiệu khung trang vật lý tương ứng.
* Dung lượng trang thường là lũy thừa của 2 (ví dụ: 2^k bytes), điều này cho phép việc chuyển đổi địa chỉ hiệu quả bằng cách ghép các bit.
- Cấu trúc Bảng Trang (Page Table Entry - PTE): Mỗi mục trong bảng trang (PTE) chứa thông tin quan trọng về trang logic tương ứng:


## Trang 114
<a id="p114"></a>

114 Quản lý bộ nhớ
* Số hiệu khung trang vật lý (Frame Number): Số hiệu khung trang vật lý mà trang logic này được nạp vào. Đây là trường quan trọng nhất.
* Bit hợp lệ/không hợp lệ (Valid/Invalid bit - V/I bit): Một bit báo hiệu xem trang có đang nằm trong bộ nhớ vật lý hay không. Nếu V = 0
(invalid), trang không hợp lệ (ví dụ: không thuộc không gian địa chỉ logic của tiến trình) hoặc đang nằm trên bộ nhớ thứ cấp (đĩa). Nếu V = 1 (valid), trang hợp lệ và đang nằm trong bộ nhớ chính. Nếu truy cập vào một trang có V =
0, xảy ra lỗi trang.
* Bit bảo vệ (Protection bits): Xác định quyền truy cập vào trang (ví dụ:
chỉ đọc, chỉ ghi, chỉ thực thi, đọc/ghi, v.v.). Điều này giúp bảo vệ các vùng mã và dữ liệu khác nhau.
* Bit sửa đổi (Dirty bit/Modified bit): Một bit cho biết trang đã bị sửa đổi kể từ lần cuối nó được nạp vào bộ nhớ hay chưa. Nếu đã bị sửa đổi (dirty bit = 1), nó cần được ghi ra đĩa khi bị thay thế để đảm bảo tính nhất quán.
Nếu không, chỉ cần loại bỏ nó.
* Bit tham chiếu (Reference bit/Accessed bit): Một bit được phần cứng đặt thành 1 mỗi khi trang được truy cập (đọc hoặc ghi). Bit này được sử dụng bởi các thuật toán đổi trang để theo dõi tần suất hoặc thời gian sử dụng trang, giúp lựa chọn trang để thay thế.
- Chuyển đổi địa chỉ: Địa chỉ logic được CPU sinh ra được chia thành hai phần: số hiệu trang (page number - p) và độ lệch trong trang (offset
- d).
1. Hệ điều hành sử dụng thanh ghi PTBR (Page-Table Base Register) để trỏ tới bảng trang của tiến trình hiện tại và PTLR (Page-Table Length
Register) để lưu kích thước bảng trang.
2. Dùng ‘p‘ để tìm phần tử tương ứng trong bảng trang. Địa chỉ của phần tử ‘p‘ được tính bằng ‘PTBR + p * K‘, với ‘K‘ là kích thước một phần tử của bảng trang.
3. Kiểm tra bit hợp lệ/không hợp lệ (M) của phần tử bảng trang.
4. Nếu ‘M = 0‘, xảy ra lỗi trang (page fault). Hệ điều hành phải nạp trang logic từ bộ nhớ ngoài (đĩa) vào một khung trang vật lý trống. Nếu không có khung trang trống, một khung trang phải được chọn để thay thế (đổi trang - page replacement). Trang bị thay thế có thể cần được ghi ra đĩa nếu nó đã bị sửa đổi (dirty bit = 1). Sau đó, trang mới được


## Trang 115
<a id="p115"></a>

4.2 Các chiến lược quản lý bộ nhớ 115
nạp, bảng trang được cập nhật (đánh dấu trang là hợp lệ, đặt số khung trang), và tiến trình được khởi động lại từ lệnh đã gây ra lỗi trang.
5. Nếu ‘M = 1‘, địa chỉ vật lý được tạo bằng cách ghép ‘f‘ (số hiệu khung trang vật lý lấy từ bảng trang) với ‘d‘ (độ lệch trong trang). Ví dụ, ‘f‘ là các bit cao và ‘d‘ là các bit thấp của địa chỉ vật lý.
- Ưu điểm:
* Không có phân mảnh ngoài: Do các khối cấp phát có kích thước cố định
(khung trang), bất kỳ khung trang trống nào cũng có thể được sử dụng để nạp một trang bất kỳ. Điều này loại bỏ hoàn toàn vấn đề phân mảnh ngoài.
* Hỗ trợ bộ nhớ ảo: Cho phép chương trình lớn hơn bộ nhớ vật lý bằng cách chỉ nạp một phần chương trình vào bộ nhớ (nạp theo yêu cầu - demand paging).
* Tăng mức độ đa chương trình: Nhiều chương trình có thể cùng tồn tại một phần trong bộ nhớ chính, vì mỗi chương trình chỉ cần một vài trang để thực thi.
* Dễ dàng bảo vệ: Dễ dàng kiểm soát truy cập (hợp lệ/không hợp lệ), tính chất truy cập (đọc/ghi/thực thi), và quyền truy cập cho từng trang thông qua các bit bảo vệ trong PTE.
* Chia sẻ trang: Cho phép nhiều tiến trình chia sẻ cùng một bản sao của các đoạn mã không tự sửa đổi (reentrant code) hoặc các thư viện hệ thống (ví dụ: thư viện C chuẩn ‘libc‘). Chỉ cần giữ một bản sao của mã chia sẻ trong bộ nhớ vật lý và ánh xạ nó vào không gian địa chỉ logic của nhiều tiến trình.
Điều này giúp tiết kiệm đáng kể bộ nhớ vật lý.
- Nhược điểm:
* Phân mảnh trong (Internal Fragmentation): Trang cuối cùng của một tiến trình có thể không sử dụng hết toàn bộ khung trang, dẫn đến lãng phí bộ nhớ bên trong khung trang đó.
* Chi phí chuyển đổi địa chỉ: Mỗi lần truy cập bộ nhớ logic thường yêu cầu hai lần truy cập bộ nhớ vật lý (một lần vào bảng trang và một lần vào dữ liệu thực tế). Điều này làm chậm tốc độ truy cập hiệu quả.
* Bảng trang lớn: Với không gian địa chỉ ảo lớn (ví dụ: 32-bit hoặc 64-bit), bảng trang có thể trở nên rất lớn và chiếm dụng nhiều bộ nhớ. Ví dụ, một chương trình 2^30 byte với kích thước trang 212 byte sẽ có bảng trang gồm 218 phần tử.


## Trang 116
<a id="p116"></a>

116 Quản lý bộ nhớ
* Đòi hỏi hỗ trợ của phần cứng.
- Giải quyết bảng trang lớn (Multilevel Paging - Trang nhiều mức):
Để quản lý các bảng trang lớn một cách hiệu quả hơn (đặc biệt là để tránh việc nạp toàn bộ bảng trang vào bộ nhớ cùng lúc), hệ điều hành có thể phân trang chính bảng trang.
* Trang hai mức: Bảng trang được chia thành các trang con, và có một "thư mục trang" hoặc "bảng trang ngoài" (outer page table) trỏ đến các bảng trang con. Đối với hệ thống 32-bit với kích thước trang 4KB, địa chỉ 32-bit có thể được chia thành ‘p1‘ (10 bit cho thư mục trang), ‘p2‘ (10 bit cho độ lệch trong bảng trang con), và ‘d‘ (12 bit cho độ lệch trong trang dữ liệu). Điều này giúp giảm yêu cầu nạp toàn bộ bảng trang vào bộ nhớ cùng lúc. Chỉ cần nạp thư mục trang và các bảng trang con thực sự cần thiết.
* Trang nhiều mức hơn: Đối với hệ thống 64-bit, có thể cần đến ba, bốn, hoặc thậm chí nhiều mức phân trang hơn để quản lý không gian địa chỉ khổng lồ. Mỗi cấp bổ sung làm tăng số lần truy cập bộ nhớ (ví dụ: 3 lần truy cập bộ nhớ cho trang 2 mức, 4-5 lần cho trang 3-4 mức), dẫn đến hiệu suất chậm hơn. Ví dụ, Windows 10 trên AMD64 sử dụng 3 cấp bảng trang (PML4, thư mục trang, bảng trang con) để hỗ trợ không gian địa chỉ 256TB và các CPU tương lai có thể cần cấp thứ 4 (PML5) để hỗ trợ 128PB.
- Bộ đệm chuyển hóa địa chỉ (Translation Look-aside Buffer - TLB):
Để tăng tốc độ chuyển đổi địa chỉ và giảm số lần truy cập bộ nhớ chính, một bộ đệm đặc biệt, nhỏ, và truy cập nhanh được sử dụng.
* Nguyên tắc: TLB là một tập hợp các thanh ghi liên kết (associative regis- ters) truy cập song song. Mỗi phần tử của TLB chứa một cặp ‘(số hiệu trang logic, số hiệu khung trang vật lý)‘. TLB chứa địa chỉ của những trang mới được truy cập gần đây.
* Hoạt động: Khi CPU sinh ra một địa chỉ logic ‘<p, d>‘, MMU sẽ tìm kiếm
‘p‘ trong TLB một cách đồng thời trên tất cả các khóa.
* Nếu tìm thấy (‘TLB hit‘): Địa chỉ khung trang vật lý ‘f‘ được lấy ngay lập tức từ TLB (thường trong một chu kỳ xung nhịp CPU), và địa chỉ vật lý được tạo.
* Nếu không tìm thấy (‘TLB miss‘): MMU phải truy cập bảng trang trong bộ nhớ chính để lấy ‘f‘ (quá trình này có thể tốn hàng trăm chu kỳ). Sau đó, cặp
‘(p, f)‘ được thêm vào TLB để sử dụng cho các lần truy cập sau. Nếu TLB đầy, một cặp cũ sẽ bị loại bỏ theo một chính sách thay thế nào đó.


## Trang 117
<a id="p117"></a>

4.2 Các chiến lược quản lý bộ nhớ 117
* Hiệu suất: TLB đóng vai trò quan trọng trong hiệu suất của hệ thống phân trang, với tỷ lệ truy cập thành công (hit ratio) thường rất cao (ví dụ: 99%).
Một tỷ lệ hit 99% có thể chỉ làm giảm hiệu suất 1% so với truy cập bộ nhớ trực tiếp. Các CPU hiện đại như Intel Core i7 có thể có nhiều cấp độ TLB
(L1 instruction TLB, L1 data TLB, L2 TLB) để tăng cường hiệu suất.
4.2.5 Chiến lược kết hợp phân đoạn-phân trang
Chiến lược này kết hợp những ưu điểm của cả phân đoạn và phân trang, nhằm mang lại sự linh hoạt logic của phân đoạn cùng với hiệu quả quản lý bộ nhớ vật lý của phân trang.
- Nguyên tắc: Chương trình được biên tập theo chế độ phân đoạn, tạo ra một Bảng quản lý đoạn (SCB) với các trường như ‘Mark‘, ‘Address (Base)‘,
‘Length (Limit)‘. Tuy nhiên, mỗi đoạn trong SCB lại được tổ chức theo chế độ phân trang. Tức là, trường ‘Address‘ (địa chỉ cơ sở) trong SCB không trỏ trực tiếp đến địa chỉ vật lý của đoạn mà trỏ đến địa chỉ của một Bảng quản lý trang (Page Table) riêng cho đoạn đó.
- Địa chỉ truy cập: Địa chỉ logic được CPU sinh ra có dạng bộ ba ‘<s, p, d>‘, trong đó ‘s‘ là số hiệu đoạn (segment number), ‘p‘ là số hiệu trang (page number) trong đoạn đó, và ‘d‘ là độ lệch (offset) trong trang.
- Thực hiện truy cập địa chỉ:
1. Sử dụng ‘s‘ và STBR để tìm phần tử thứ ‘s‘ trong SCB. Kiểm tra trường dấu hiệu ‘Ms‘ và độ dài đoạn ‘L_s‘. Nếu đoạn chưa tồn tại, hệ điều hành phải nạp bảng trang của đoạn từ đĩa.
2. Địa chỉ ‘As‘ (trong SCB) trỏ đến bảng trang của đoạn ‘s‘.
3. Dùng ‘p‘ và địa chỉ của bảng trang của đoạn ‘s‘ để tìm phần tử ‘p‘ trong bảng trang đó. Kiểm tra trường dấu hiệu ‘Mp‘. Nếu trang chưa tồn tại, hệ điều hành phải nạp trang từ đĩa.
4. Nếu tất cả các kiểm tra đều hợp lệ, lấy số hiệu khung trang vật lý ‘Ap‘ từ bảng trang, rồi ghép với ‘d‘ để ra địa chỉ vật lý cần tìm.
- Ưu điểm: Kết hợp khả năng bảo vệ và chia sẻ logic của phân đoạn với lợi ích của phân trang (không phân mảnh ngoài, hỗ trợ bộ nhớ ảo). Điều này cung cấp một cấu trúc bộ nhớ linh hoạt và mạnh mẽ, phù hợp với các hệ thống phức tạp.


## Trang 118
<a id="p118"></a>

118 Quản lý bộ nhớ
- Nhược điểm: Độ phức tạp của việc chuyển đổi địa chỉ tăng lên (3 lần truy cập bảng nếu không có TLB), có thể ảnh hưởng đến hiệu suất nếu không có sự hỗ trợ phần cứng hiệu quả (ví dụ: TLB chuyên dụng).
- Ứng dụng: Được sử dụng trong các bộ xử lý như Intel 80386 và hệ điều hành
MULTICS, nơi yêu cầu cao về cả tổ chức logic và hiệu quả vật lý của bộ nhớ.
4.3 Bộ nhớ ảo
Bộ nhớ ảo là một kỹ thuật quản lý bộ nhớ cho phép một chương trình sử dụng không gian địa chỉ logic lớn hơn nhiều so với bộ nhớ vật lý thực tế có sẵn.
4.3.1 Giới thiệu về bộ nhớ ảo
Đặt vấn đề: Câu lệnh phải nằm trong bộ nhớ khi thực hiện. Tuy nhiên, liệu toàn bộ chương trình có cần phải nằm trong bộ nhớ cùng một lúc không?
- Các cấu trúc chương trình như nạp động hoặc overlays cho phép nạp từng phần, nhưng chúng đòi hỏi sự chú ý đặc biệt từ lập trình viên để quản lý thủ công.
- Trong thực tế, không phải tất cả các phần của một chương trình đều được sử dụng (ví dụ: đoạn mã xử lý lỗi ít khi được thực hiện, hoặc một ma trận lớn được khai báo nhưng chỉ sử dụng một phần nhỏ, hoặc các biến không được sử dụng).
Bộ nhớ ảo giải quyết vấn đề này bằng cách cho phép thực hiện chương trình ngay cả khi chỉ có một phần của nó nằm trong bộ nhớ chính.
- Khái niệm: Bộ nhớ ảo dùng bộ nhớ thứ cấp (thường là đĩa cứng) để lưu trữ phần chương trình chưa được đưa vào bộ nhớ vật lý. Nó tạo ra một sự phân tách giữa bộ nhớ logic (không gian địa chỉ mà người dùng nhìn thấy) và bộ nhớ vật lý (RAM thực tế). Điều này cho phép hệ thống ánh xạ một không gian địa chỉ logic rất lớn vào một bộ nhớ vật lý nhỏ hơn.
- Cài đặt: Bộ nhớ ảo thường được cài đặt dựa trên các chiến lược phân trang
(phổ biến nhất) hoặc phân đoạn. Phân trang theo yêu cầu (demand paging) là kỹ thuật phổ biến nhất để triển khai bộ nhớ ảo, trong đó chỉ một số trang của tiến trình nằm trong bộ nhớ vật lý, còn các trang khác nằm trên đĩa. Khi cần truy cập một trang chưa có trong bộ nhớ vật lý, hệ thống sẽ nạp trang đó từ đĩa.


## Trang 119
<a id="p119"></a>

4.3 Bộ nhớ ảo 119
- Lợi ích:
* Cho phép lập trình viên viết chương trình trong một không gian địa chỉ logic lớn tùy ý mà không bị giới hạn bởi bộ nhớ vật lý.
* Tăng mức độ đa chương trình và hiệu suất sử dụng CPU vì nhiều chương trình có thể cùng tồn tại một phần trong bộ nhớ.
* Giảm yêu cầu I/O cho việc nạp và hoán đổi chương trình, vì chỉ những phần cần thiết mới được nạp vào bộ nhớ.
* Kích thước phần hoán đổi (swap space) trên đĩa có thể nhỏ hơn tổng kích thước các chương trình, vì không phải tất cả các trang của tất cả các tiến trình đều cần lưu trữ trên đĩa.
* Hỗ trợ không gian địa chỉ thưa thớt (sparse address spaces), nơi có các "lỗ hổng" lớn giữa các vùng bộ nhớ (như giữa heap và stack), chỉ cần cấp phát trang vật lý khi chúng thực sự phát triển và cần thiết.
* Cho phép chia sẻ thư viện hệ thống và bộ nhớ giữa các tiến trình thông qua cơ chế chia sẻ trang (page sharing).
* Hỗ trợ copy-on-write (sao chép khi ghi): Khi tạo một tiến trình con (ví dụ: dùng fork()), tiến trình cha và con ban đầu chia sẻ các trang bộ nhớ. Nếu một trong hai tiến trình cố gắng sửa đổi một trang, hệ điều hành sẽ tạo một bản sao riêng của trang đó cho tiến trình đang sửa đổi, thay vì sao chép toàn bộ không gian địa chỉ của tiến trình. Điều này tiết kiệm bộ nhớ vật lý đáng kể và giảm thời gian tạo tiến trình. Chỉ những trang có thể bị sửa đổi mới cần được đánh dấu là copy-on-write. Các trang chứa mã thực thi thì không cần.
* Một biến thể của ‘fork()‘ là ‘vfork()‘ (virtual memory fork) được cung cấp trong một số phiên bản UNIX (bao gồm Linux, macOS, và BSD UNIX). Với
‘vfork()‘, tiến trình cha bị tạm dừng và tiến trình con sử dụng không gian địa chỉ của cha. Vì ‘vfork()‘ không sử dụng copy-on-write, nếu tiến trình con thay đổi bất kỳ trang nào của không gian địa chỉ cha, các trang bị thay đổi sẽ hiển thị cho cha khi nó tiếp tục. Do đó, ‘vfork()‘ phải được sử dụng cẩn thận để đảm bảo rằng tiến trình con không sửa đổi không gian địa chỉ của cha. ‘vfork()‘ được thiết kế để sử dụng khi tiến trình con gọi ‘exec()‘ ngay sau khi tạo, vì không có việc sao chép trang nào diễn ra, giúp việc tạo tiến trình nhanh hơn.
Xử lý lỗi trang (Page Fault): Khi một chương trình cố gắng truy cập một trang logic không có trong bộ nhớ vật lý (mà nằm trên đĩa), một lỗi trang sẽ xảy ra. Hệ điều hành phải xử lý lỗi này:


## Trang 120
<a id="p120"></a>

120 Quản lý bộ nhớ
1. Xác định vị trí của trang logic cần thiết trên đĩa.
2. Lựa chọn một khung trang vật lý trống để nạp trang đó vào. Nếu không có khung trang trống, một khung trang phải được chọn để thay thế (đổi trang - page replacement). Khung trang bị thay thế có thể cần được ghi ra đĩa nếu nó đã bị sửa đổi (kiểm tra dirty bit), và bit hợp lệ/không hợp lệ của nó trong bảng trang được cập nhật.
3. Nạp trang logic từ bộ nhớ thứ cấp vào khung trang vật lý được chọn.
4. Cập nhật bảng trang của tiến trình, đánh dấu trang là hợp lệ (valid).
5. Khởi động lại (restart) tiến trình từ lệnh đã gây ra lỗi trang.
4.3.2 Các chiến lược đổi trang
Khi xảy ra lỗi trang và tất cả các khung trang vật lý đã đầy, hệ điều hành phải chọn một trang trong bộ nhớ để loại bỏ (swap out) và thay thế bằng trang mới. Các chiến lược đổi trang khác nhau có ảnh hưởng lớn đến hiệu suất hệ thống.
FIFO (First-In, First-Out)
- Nguyên tắc: Trang được nạp vào bộ nhớ sớm nhất sẽ bị loại bỏ đầu tiên khi cần không gian.
- Cài đặt: Dùng một hàng đợi để lưu trữ các trang theo thứ tự nạp vào. Khi cần thay thế, trang ở đầu hàng đợi sẽ bị loại bỏ. Trang mới được thêm vào cuối hàng đợi.
- Ưu điểm: Đơn giản, dễ thực hiện. Hiệu quả khi chương trình có cấu trúc truy cập tuyến tính.
- Nhược điểm: Kém hiệu quả khi chương trình có cấu trúc truy cập lặp lại
(ví dụ: vòng lặp nhỏ). Có thể gặp Belady’s Anomaly, tức là tăng số lượng khung trang vật lý lại làm tăng số lần lỗi trang.
OPT/MIN (Optimal Page Replacement)
- Nguyên tắc: Loại bỏ trang sẽ không được sử dụng trong khoảng thời gian dài nhất trong tương lai.
- Ưu điểm: Cung cấp số lần lỗi trang ít nhất, là thuật toán tối ưu lý thuyết.


## Trang 121
<a id="p121"></a>

4.3 Bộ nhớ ảo 121
- Nhược điểm: Không thể thực hiện trong thực tế vì đòi hỏi phải biết trước diễn biến truy cập bộ nhớ của chương trình trong tương lai. Chỉ dùng làm chuẩn để so sánh các thuật toán khác.
LRU (Least Recently Used)
- Nguyên tắc: Loại bỏ trang có lần sử dụng cuối cùng cách lâu nhất. Thuật toán này dựa trên nguyên lý tập trung cục bộ (locality of reference), cho rằng trang được sử dụng gần đây có khả năng cao sẽ được sử dụng lại trong tương lai.
- Ưu điểm: Khá hiệu quả, thường cho kết quả tốt. Đảm bảo giảm số lỗi trang khi tăng số khung trang vật lý (không gặp Belady’s Anomaly). Tập các trang trong bộ nhớ có n frames luôn là tập con của các trang trong bộ nhớ có n + 1 frames.
- Cài đặt: Khó cài đặt chính xác vì cần theo dõi thời điểm sử dụng cuối cùng của mỗi trang.
* Bộ đếm (Counters): Mỗi phần tử trong bảng trang có thêm một trường để ghi thời điểm truy cập cuối cùng (timestamp). Khi truy cập trang, một bộ đếm hệ thống tăng, và giá trị bộ đếm hiện tại được ghi vào trường timestamp của trang. Khi đổi trang, tìm trang có timestamp nhỏ nhất. Tuy nhiên, phương pháp này có thể gặp vấn đề tràn số nếu bộ đếm không đủ lớn.
* Dãy số/Danh sách liên kết đôi (Stack/Doubly Linked List): Duy trì một danh sách các trang trong bộ nhớ. Khi một trang được truy cập, nó được di chuyển lên đầu danh sách. Trang ở cuối danh sách sẽ là trang LRU. Phương pháp này yêu cầu 4 phép gán con trỏ mỗi lần truy cập và tốn thời gian.
* Sử dụng bit tham chiếu (Reference Bit): Một phương pháp gần đúng
LRU. Mỗi trang có một bit tham chiếu được phần cứng đặt thành 1 khi trang được truy cập. Hệ điều hành định kỳ dịch các bit này vào một thanh ghi dịch chuyển (shift register) hoặc reset chúng để tạo ra lịch sử sử dụng. Ví dụ, một thanh ghi dịch chuyển 8-bit có thể lưu trữ lịch sử sử dụng của trang trong
8 khoảng thời gian gần đây nhất. Nếu giá trị của thanh ghi dịch chuyển là
‘00000000‘, trang chưa được sử dụng trong 8 khoảng thời gian đó. Trang có giá trị thanh ghi dịch chuyển thấp nhất được coi là LRU và có thể được thay thế.
- Nhược điểm: Chi phí cao cho việc cập nhật thông tin thời gian/vị trí mỗi khi truy cập bộ nhớ.


## Trang 122
<a id="p122"></a>

122 Quản lý bộ nhớ
LFU (Least Frequently Used) và MFU (Most Frequently Used)
Các thuật toán này sử dụng bộ đếm (một trường của PCB) để ghi nhận số lần truy nhập tới trang.
- LFU (Least Frequently Used):
* Nguyên tắc: Loại bỏ trang có tần suất sử dụng thấp nhất. Ý tưởng là các trang được truy cập nhiều (quan trọng) sẽ có xu hướng ở lại trong bộ nhớ.
* Nhược điểm: Trang được sử dụng nhiều ở giai đoạn đầu nhưng không còn cần thiết sau đó vẫn có thể tồn tại lâu. Để khắc phục, có thể định kỳ dịch bộ đếm một bit (chia đôi giá trị) để các truy cập cũ có trọng số giảm dần theo thời gian, giúp phản ánh tần suất sử dụng gần đây hơn.
- MFU (Most Frequently Used):
* Nguyên tắc: Loại bỏ trang có tần suất sử dụng cao nhất. Ý tưởng là trang có tần suất sử dụng cao nhất có thể vừa được nạp vào và vẫn chưa được sử dụng nhiều, hoặc nó đang trong một vòng lặp cục bộ ngắn hạn. Đây là thuật toán ít phổ biến hơn và thường không hiệu quả bằng LRU.
4.4 Quản lý bộ nhớ trong VXL họ Intel
Các bộ vi xử lý của Intel đã phát triển các chế độ quản lý bộ nhớ phức tạp để đáp ứng nhu cầu ngày càng cao của các hệ điều hành và ứng dụng.
- Intel 8086, 8088:
* Chỉ có một chế độ quản lý: Chế độ thực (Real Mode). Trong chế độ này, bộ vi xử lý hoạt động giống như một Intel 8086 ban đầu.
* Quản lý vùng nhớ lên đến 1MB (20 bit địa chỉ), bao gồm 640KB cho RAM và 384KB cho ROM/bộ nhớ thiết bị.
* Xác định địa chỉ ô nhớ bằng hai giá trị 16 bit: Segment và Offset. Địa chỉ vật lý được tính bằng công thức ‘(Segment « 4) + Offset‘ (Segment dịch trái
4 bit, sau đó cộng với Offset).
* Các thanh ghi đoạn (CS, SS, DS, ES) và thanh ghi độ lệch (IP, SP, BP,...) được sử dụng.
- Intel 80286:
* Hỗ trợ Chế độ thực, tương thích ngược với 8086.


## Trang 123
<a id="p123"></a>

4.4 Quản lý bộ nhớ trong VXL họ Intel 123
* Giới thiệu Chế độ bảo vệ (Protected Mode). Trong chế độ này, bộ vi xử lý có thể truy cập bộ nhớ ngoài 1MB và cung cấp các tính năng bảo vệ bộ nhớ.
* Sử dụng phương pháp phân đoạn (segmentation) để quản lý bộ nhớ, nhưng được cải tiến so với 8086. Địa chỉ logic được ánh xạ thông qua các bảng mô tả đoạn để tạo ra địa chỉ tuyến tính.
* Có khả năng khai thác được bộ nhớ vật lý lên đến 16MB (24 bit địa chỉ).
- Intel 80386, 80486, Pentium và các dòng sau này:
* Vẫn hỗ trợ Chế độ thực, tương thích ngược với 8086.
* Chế độ bảo vệ được nâng cấp đáng kể, cho phép kết hợp cả phân đoạn và phân trang.
* Trong chế độ này, địa chỉ logic được chuyển đổi qua hai bước: đầu tiên từ địa chỉ logic 2-thành phần (segment:offset) sang một địa chỉ tuyến tính (linear address) 32-bit (hoặc 64-bit trên các kiến trúc hiện đại) thông qua các bảng mô tả đoạn (segment descriptors) (được lưu trữ trong Local Descriptor
Table - LDT hoặc Global Descriptor Table - GDT). Sau đó, địa chỉ tuyến tính này được chuyển đổi thành địa chỉ vật lý thông qua các bảng trang (page tables).
* Hệ thống bảng trang có thể nhiều mức (ví dụ: 2, 3, 4 mức hoặc hơn cho các CPU 64-bit) để quản lý không gian địa chỉ ảo lớn hiệu quả hơn. Ví dụ,
Windows 10 trên AMD64 sử dụng multilevel page tables cho cả IA-32 (PAE mode) và AMD64, với 3 hoặc 4 cấp bảng trang để hỗ trợ không gian địa chỉ lên tới 256 TB (và các CPU tương lai có thể hỗ trợ 128 PB).
* Các cơ chế bảo vệ bộ nhớ và phân quyền truy cập được tích hợp chặt chẽ với phân đoạn và phân trang.
* Giới thiệu Chế độ ảo 8086 (Virtual Mode 8086), cho phép thực thi mã 8086 (ứng dụng DOS) trong môi trường chế độ bảo vệ, mang lại khả năng tương thích ngược mà vẫn duy trì tính bảo mật của hệ điều hành. Điều này cho phép một hệ điều hành đa nhiệm có thể chạy nhiều ứng dụng 8086 cùng lúc, mỗi ứng dụng trong một môi trường 1MB riêng biệt.
Sự phát triển của quản lý bộ nhớ trong các bộ vi xử lý Intel đã phản ánh sự tiến bộ của công nghệ máy tính, từ việc quản lý bộ nhớ đơn giản đến các kỹ thuật phức tạp hỗ trợ đa nhiệm, bộ nhớ ảo và bảo mật.


## Trang 124
<a id="p124"></a>

124 Quản lý bộ nhớ
1
5
3
6
Bảng 4.1: Bảng phân trang
Bài tập
Bài 4.1: Giải thích sự khác biệt giữa phân mảnh bộ nhớ bên trong và phân mảnh bên ngoài?
Bài 4.2: Hệ thống bộ nhớ chia thành năm phân vùng bộ nhớ có kích thước tương ứng là 100 KB, 500 KB, 200 KB, 300 KB và 600 KB (theo thứ tự), các thuật toán first-fit, best-fit và worst-fit sẽ cấp phát các tiến trình có kích thước 212 KB,
417 KB, 112 KB và 426 KB (theo thứ tự) như thế nào? Thuật toán nào sử dụng bộ nhớ hiệu quả nhất?
Bài 4.3: Trên một hệ thống sử dụng phân trang, một tiến trình không thể truy cập bộ nhớ mà nó không sở hữu; tại sao? Hệ điều hành có thể cho phép truy cập bộ nhớ khác như thế nào? Tại sao nó nên hoặc không nên làm như vậy?
Bài 4.4: Một tiến trình được nạp vào bộ nhớ theo mô hình phân trang với kích thước trang là 1024 byte. Bảng trang như sau:
Hãy chuyển các địa chỉ logic sau thành địa chỉ vật lý:
(a) 1251
(b) 3249
Bài 4.5: Xét chuỗi truy xuất bộ nhớ sau:
1, 2, 3, 4, 2, 1, 5, 6, 2, 1, 2, 3, 7, 6, 3
Giả sử bộ nhớ vật lí có 4 khung trang. Minh họa kết quả trình thay thế trang với các thuật toán thay thế sau:
(a) FIFO
(b) OPT
(c) LRU


## Trang 125
<a id="p125"></a>

Chương 5
Quản lý hệ thống file
Chương này nhằm cung cấp cho sinh viên kiến thức cơ bản về nguyên lý hoạt động của các hệ điều hành hiện đại, trong đó bao gồm các chủ đề chính về thư mục và hệ thống file. Sinh viên hoàn thành học phần này sẽ có khả năng nhận diện và hiểu rõ các thành phần của hệ thống máy tính, cũng như nắm vững các giải thuật được sử dụng trong hệ điều hành. Cụ thể hơn, sinh viên sẽ nắm được một số dịch vụ cơ bản liên quan tới thư mục và file mà một hệ điều hành cụ thể
(Windows/Ubuntu) cung cấp.
5.1 Các khái niệm cơ bản . . . . . . . . . . . . . . . . . . . . . 125
5.2 Cài đặt hệ thống file . . . . . . . . . . . . . . . . . . . . . 134
5.3 Tổ chức thông tin trên đĩa từ . . . . . . . . . . . . . . . . 138
5.4 Một số hệ thống tập tin thông dụng . . . . . . . . . . . . 141
Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 145
5.1 Các khái niệm cơ bản
Giới thiệu: Bộ nhớ ngoài (như đĩa từ, băng từ, đĩa quang, thiết bị NVM) cung cấp dung lượng lưu trữ lớn và khả năng lưu trữ lâu dài cho cả dữ liệu và chương trình. Để người dùng có thể dễ dàng quản lý và truy cập thông tin, hệ điều hành tổ chức các thông tin này dưới dạng các file (tập tin/tệp). Hệ thống file (File
System) chính là cơ chế mà hệ điều hành cung cấp để quản lý, lưu trữ và truy cập các file này. Một hệ thống file thường bao gồm hai phần chính:
- Các file: Là nơi chứa dữ liệu hoặc chương trình của hệ thống hoặc người dùng.


## Trang 126
<a id="p126"></a>

126 Quản lý hệ thống file
- Cấu trúc thư mục: Cung cấp các thông tin tổ chức và quản lý các file trong hệ thống.
Việc quản lý một hệ thống file lớn đặt ra nhiều vấn đề:
- Cần xác định các thuộc tính của file và các thao tác cần phải cung cấp cho người dùng.
- Làm thế nào để lưu trữ và truy xuất dữ liệu trên thiết bị lưu trữ vật lý một cách hiệu quả?
- Cần có phương pháp cung cấp không gian lưu trữ và quản lý vùng nhớ tự do trên đĩa.
- Việc quản lý bộ nhớ ngoài phải được thực hiện một cách trong suốt với người dùng, mang lại sự thuận tiện khi sử dụng.
- Nhiều file dữ liệu/chương trình có thể được sử dụng chung bởi nhiều người dùng hoặc tiến trình. Cần đảm bảo tính toàn vẹn dữ liệu và loại bỏ truy nhập bất hợp lệ.
- Với sự phát triển của mạng máy tính, dữ liệu không còn lưu trữ tập trung mà có thể nằm trên các hệ thống file phân tán.
Hệ thống file đóng vai trò là một giao diện logic đồng nhất cho thông tin được lưu trữ, trừu tượng hóa các chi tiết vật lý của thiết bị lưu trữ.
5.1.1 Khái niệm file
Định nghĩa: File là một bộ sưu tập thông tin có liên quan, được đặt tên và ghi lại trên bộ nhớ thứ cấp. Từ góc độ người dùng, file là đơn vị nhỏ nhất của bộ nhớ thứ cấp có ý nghĩa logic; nghĩa là dữ liệu không thể được ghi vào bộ nhớ thứ cấp trừ khi nó nằm trong một file. File có thể là một dãy các bit, byte, dòng hoặc bản ghi, ý nghĩa của chúng được định nghĩa bởi người tạo và người dùng file đó.
Cấu trúc của file: Cấu trúc của file thường được định nghĩa theo kiểu file:
- File văn bản: Là một chuỗi các ký tự, thường được tổ chức thành các dòng, mỗi dòng kết thúc bằng một ký tự xuống dòng.
- File đối tượng: Là một chuỗi các byte được tổ chức thành các khối mà trình liên kết (linker) có thể hiểu được.


## Trang 127
<a id="p127"></a>

5.1 Các khái niệm cơ bản 127
- File thực thi: Là một chuỗi các mã lệnh có thể được nạp vào bộ nhớ và thực thi.
- Các loại file khác: Có thể là file số liệu, file đồ họa, file âm thanh, v.v.
Thuộc tính file
Mỗi file có một tập hợp các thuộc tính (attributes) mô tả và kiểm soát nó. Các thuộc tính này thường bao gồm:
- Tên file (Name): Là chuỗi ký tự (ví dụ: ‘hello.c‘) mà người dùng sử dụng để tham chiếu đến file. Tên file phải dễ đọc và thường có thể phân biệt chữ hoa/chữ thường tùy hệ thống. Tên file đảm bảo tính độc lập của file với tiến trình hay người dùng đã tạo ra nó. Ví dụ, một người dùng có thể tạo file
‘hello.c‘ trên Windows, và một người dùng khác có thể chỉnh sửa nó trên
Linux chỉ bằng cách xác định tên file.
- Định danh (Identifier): Là một thẻ số duy nhất, thường không phải là định dạng người dùng đọc được, dùng để xác định file bên trong hệ thống file (ví dụ: inode number trong UNIX).
- Kiểu (Type): Dùng cho các hệ thống hỗ trợ nhiều kiểu file. Kiểu file có thể được xác định dựa trên một phần mở rộng của tên file (ví dụ: ‘.exe‘, ‘.com‘,
‘.doc‘, ‘.txt‘, ‘.c‘, ‘.java‘, ‘.pdf‘, ‘.jpg‘). Dựa trên kiểu file, hệ điều hành hoặc các ứng dụng có thể thao tác phù hợp:
- Nếu file nguồn được sửa, HĐH có thể yêu cầu dịch lại file thực thi.
- Nhấp đúp vào file ‘.doc‘ sẽ gọi chương trình xử lý văn bản tương ứng (ví dụ: Microsoft Word).
- Vị trí (Position): Một con trỏ tới thiết bị lưu trữ và vị trí cụ thể của file trên thiết bị đó (ví dụ: số block đĩa bắt đầu).
- Kích thước (Size): Kích thước hiện thời của file (tính bằng byte, từ, hoặc khối) và có thể là kích thước tối đa được phép.
- Bảo vệ (Protection): Thông tin kiểm soát truy cập, xác định ai có thể đọc, ghi, thực thi, hoặc xóa file.
- Thời gian (Timestamps) và Mã định danh người dùng (User Identi- fication): Các thông tin về thời điểm tạo, sửa đổi cuối cùng, và lần sử dụng


## Trang 128
<a id="p128"></a>

128 Quản lý hệ thống file
cuối cùng. Các dữ liệu này hữu ích cho việc bảo vệ, an ninh, và giám sát việc sử dụng.
Các thuộc tính file này thường được lưu trữ trong một cấu trúc dữ liệu gọi là bản ghi file (file record) hoặc khối điều khiển file (File Control Block - FCB).
Bản ghi file có thể chỉ chứa tên file và định danh file, với định danh file trỏ đến các thông tin còn lại. Các bản ghi file này được lưu giữ trong các cấu trúc thư mục trên bộ nhớ ngoài và được đưa từng phần vào bộ nhớ chính khi cần thiết.
Thao tác với file
Hệ điều hành cung cấp các lời gọi hệ thống (system calls) để thực hiện các thao tác trên file. Các thao tác cơ bản bao gồm:
1. Tạo file (Create):
- Hệ điều hành tìm kiếm một vùng trống trong không gian lưu trữ của hệ thống file.
- Tạo một phần tử mới trong cấu trúc thư mục.
- Lưu tên file, vị trí file và các thuộc tính khác vào phần tử này.
2. Ghi file (Write):
- Lời gọi hệ thống ‘Write()‘ yêu cầu tên file và dữ liệu cần ghi.
- Hệ điều hành dùng tên file để tìm file trong thư mục, sau đó dựa vào trường vị trí để tìm vị trí của file trên thiết bị lưu trữ.
- Hệ thống duy trì một con trỏ ghi (write pointer) để chỉ ra vị trí ghi dữ liệu tiếp theo. Con trỏ ghi tự động dịch chuyển sau mỗi thao tác ghi.
3. Đọc file (Read):
- Lời gọi hệ thống ‘Read()‘ yêu cầu tên file và vùng đệm để lưu kết quả.
- Tương tự thao tác ghi, HĐH tìm vị trí file trên thiết bị.
- Hệ thống duy trì một con trỏ đọc (read pointer) để chỉ ra vị trí được đọc. Con trỏ đọc tự động dịch chuyển sau mỗi thao tác đọc.
4. Thay đổi vị trí trong file (Seek):
- Duyệt thư mục để tìm phần tử file tương ứng.


## Trang 129
<a id="p129"></a>

5.1 Các khái niệm cơ bản 129
- Con trỏ file (con trỏ đọc/ghi) được thay bằng một giá trị thích hợp (độ lệch mới).
- Thao tác này không yêu cầu một hoạt động vào/ra (I/O), mà chỉ là thay đổi trạng thái trong bộ nhớ.
5. Xóa file (Delete):
- Dùng tên file, tìm kiếm file trong thư mục file.
- Vùng nhớ trên thiết bị lưu trữ được xác định bởi trường vị trí và kích thước được giải phóng để có thể sử dụng lại bởi các file khác.
- Xóa phần tử tương ứng trong cấu trúc thư mục. Việc xóa có thể là xóa logic (đánh dấu không dùng) hoặc xóa vật lý (ghi đè dữ liệu).
6. Thu gọn file (Truncate):
- Người dùng muốn xóa nội dung file nhưng vẫn giữ nguyên các thuộc tính.
- Hệ điều hành tìm kiếm file trong thư mục, đặt kích thước file về 0 và giải phóng vùng nhớ dành cho file.
Các thao tác khác: Ngoài các thao tác cơ bản, còn tồn tại nhiều thao tác khác như thêm dữ liệu vào cuối file (append), lấy/đặt thông tin thuộc tính file, đổi tên file. Các thao tác phức tạp hơn (ví dụ: sao chép file) có thể được xây dựng từ các thao tác cơ bản.
Mở và đóng file (Open/Close): Các thao tác file cơ bản thường phải duyệt thư mục file, điều này gây lãng phí thời gian. Để giải quyết, các tiến trình phải thực hiện thao tác mở file (open) trước khi thao tác với file:
- Thao tác ‘open()‘ tìm kiếm file trong cấu trúc thư mục.
- Chép phần tử tương ứng (FCB) vào một bảng file mở (open-file table) của hệ thống.
- Trả lại một con trỏ (file descriptor hoặc file handle) của phần tử file trong bảng file mở cho tiến trình.
- Khi có yêu cầu thao tác file, HĐH tìm kiếm trong bảng file mở bằng con trỏ trả về, thay vì duyệt thư mục lại từ đầu.
Khi không sử dụng file nữa, tiến trình cần phải đóng file (close). Hệ điều hành sẽ loại bỏ phần tử tương ứng trong bảng file mở.
Mở/đóng file trong môi trường đa người dùng:


## Trang 130
<a id="p130"></a>

130 Quản lý hệ thống file
- Hệ điều hành thường duy trì hai loại bảng file mở: một cho từng tiến trình
(per-process open-file table) và một cho hệ thống chung (system-wide open-file table).
- Bảng file mở hệ thống lưu trữ thông tin chung về file và một bộ đếm số tiến trình đang mở file (File Open Counter).
- Khi một tiến trình mở file, bộ đếm này tăng lên. Khi một tiến trình đóng file, bộ đếm giảm xuống.
- Khi bộ đếm về 0, nghĩa là không còn tiến trình nào đang sử dụng file, phần tử tương ứng trong bảng file mở hệ thống mới bị xóa.
Cơ chế khóa file (File Locking): Khi nhiều người dùng/tiến trình truy cập cùng một file, cần có cơ chế để kiểm soát quyền truy cập. Cơ chế khóa file có thể là:
- Khóa bắt buộc (Mandatory Locking): Hệ điều hành đảm bảo tính toàn vẹn của việc khóa. Nếu một tiến trình giữ khóa độc quyền trên một file, hệ điều hành sẽ ngăn chặn bất kỳ tiến trình nào khác truy cập file đó cho đến khi khóa được giải phóng. Windows thường áp dụng khóa bắt buộc.
- Khóa khuyến nghị (Advisory Locking): Hệ điều hành không ép buộc việc khóa. Các ứng dụng phải tự chủ động kiểm tra và tuân thủ các khóa trước khi truy cập file. Nếu một ứng dụng không kiểm tra khóa, nó vẫn có thể truy cập file đang bị khóa. Các hệ thống UNIX thường sử dụng khóa khuyến nghị.
Các phương pháp truy cập file
Các phương pháp truy cập file xác định cách các bản ghi của file được đọc và ghi.
- Truy cập tuần tự (Sequential Access):
- Dữ liệu được truy cập theo một trình tự tuyến tính, từ đầu đến cuối. Đây là mô hình truy cập phổ biến nhất, tương tự như việc đọc một băng từ.
- Các thao tác chính bao gồm ‘read next()‘ (đọc phần tiếp theo và tự động dịch con trỏ file), ‘write next()‘ (ghi vào cuối file và dịch con trỏ file), và
‘rewind‘ (đặt lại con trỏ file về đầu).
- Hiệu quả trên cả thiết bị truy cập tuần tự và truy cập ngẫu nhiên.
- Truy cập trực tiếp (Direct Access/Relative Access):


## Trang 131
<a id="p131"></a>

5.1 Các khái niệm cơ bản 131
- File được coi là một chuỗi các bản ghi logic có độ dài cố định, được đánh số (ví dụ: từ 0 hoặc 1).
- Cho phép chương trình đọc và ghi bản ghi một cách nhanh chóng theo bất kỳ thứ tự nào (ngẫu nhiên).
- Các thao tác bao gồm ‘read(n)‘ và ‘write(n)‘, trong đó ‘n‘ là số hiệu khối
(block number) hoặc bản ghi tương đối. Hoặc có thể dùng ‘position file(n)‘ sau đó ‘read next()‘/‘write next()‘.
- Số hiệu khối mà người dùng cung cấp thường là số hiệu khối tương đối (relative block number), là chỉ số so với đầu file, cho phép hệ điều hành quyết định vị trí vật lý của file và ngăn người dùng truy cập các phần không thuộc file của họ.
- Rất hữu ích cho các ứng dụng cơ sở dữ liệu.
- Các phương pháp truy cập khác:
- Có thể xây dựng các phương pháp phức tạp hơn trên nền tảng truy cập trực tiếp bằng cách sử dụng chỉ mục (index). Chỉ mục chứa các con trỏ đến các khối dữ liệu trong file.
- Chỉ mục đơn giản: Một file chỉ mục nhỏ được giữ trong bộ nhớ, trỏ đến các khối dữ liệu của file chính.
- Chỉ mục đa cấp: Đối với các file rất lớn, file chỉ mục cũng có thể trở nên quá lớn để nằm trong bộ nhớ. Khi đó, có thể tạo một chỉ mục cho file chỉ mục (ví dụ: chỉ mục chính trỏ đến các chỉ mục thứ cấp, các chỉ mục thứ cấp trỏ đến các khối dữ liệu). Ví dụ, phương pháp truy cập tuần tự có chỉ mục (ISAM) của IBM sử dụng một chỉ mục master nhỏ trỏ đến các block đĩa của chỉ mục thứ cấp.
5.1.2 Cấu trúc thư mục
Cấu trúc thư mục là một thành phần quan trọng của hệ thống file, cho phép tổ chức và quản lý các file một cách có hệ thống. Thư mục có thể được xem như một bảng ký hiệu ánh xạ tên file thành các thuộc tính của file (thông tin trong FCB).
Các phân vùng (Partitions/Volumes):
- Các thiết bị lưu trữ vật lý (như đĩa cứng) thường được chia thành nhiều phân vùng (partitions) hoặc volume logic.
- Mỗi phân vùng được xử lý như một vùng lưu trữ độc lập và có thể chứa một hệ điều hành riêng hoặc một hệ thống file khác.


## Trang 132
<a id="p132"></a>

132 Quản lý hệ thống file
- Người dùng thường chỉ quan tâm tới cấu trúc file và thư mục logic mà không cần quan tâm đến cách phân phối vật lý không gian đĩa.
Các thao tác với thư mục: Một cấu trúc thư mục cần hỗ trợ các thao tác sau:
- Tìm kiếm file: Tìm kiếm mục nhập cho một file cụ thể dựa trên tên.
- Tạo file: Thêm một mục nhập mới vào thư mục khi một file được tạo.
- Xóa file: Loại bỏ mục nhập của file khỏi thư mục khi file bị xóa.
- Liệt kê thư mục: Hiển thị danh sách các file và các thuộc tính của chúng trong thư mục.
- Đổi tên file: Thay đổi tên file và cập nhật trong cấu trúc thư mục.
- Duyệt hệ thống file: Truy cập tất cả các thư mục và nội dung file (ví dụ:
để sao lưu dữ liệu).
Các kiểu cấu trúc thư mục:
1. Thư mục một mức (Single-Level Directory):
- Nguyên tắc: Tất cả các file được chứa trong cùng một thư mục. Đơn giản, dễ hỗ trợ và dễ hiểu.
- Nhược điểm: Gặp hạn chế lớn khi số lượng file tăng hoặc có nhiều người dùng. Tất cả các file phải có tên duy nhất, dẫn đến khả năng trùng tên file cao (ví dụ: nhiều người dùng muốn đặt tên file là ‘test.txt‘).
2. Thư mục hai mức (Two-Level Directory):
- Nguyên tắc: Mỗi người dùng có một thư mục riêng của mình (User File
Directory - UFD). Các file của người dùng chỉ nằm trong UFD của họ.
Hệ thống duy trì một thư mục chính (Master File Directory - MFD) để trỏ đến UFD của từng người dùng.
- Hoạt động: Khi người dùng đăng nhập, hệ thống sẽ xác định UFD của họ. Khi làm việc với file, hệ thống chỉ duyệt UFD của người dùng đó.
- Ưu điểm: Giải quyết vấn đề trùng tên file giữa các người dùng khác nhau. Hiệu quả khi người dùng độc lập.
- Khi thêm người dùng mới: Hệ thống tạo một mục mới trong MFD và tạo một UFD riêng cho người dùng đó.


## Trang 133
<a id="p133"></a>

5.1 Các khái niệm cơ bản 133
- Nhược điểm: Hạn chế khả năng chia sẻ file giữa các người dùng.
3. Thư mục cấu trúc cây (Tree-Structured Directory):
- Nguyên tắc: Cấu trúc thư mục được tổ chức theo dạng cây, với một thư mục gốc (root directory) và các thư mục con. Mỗi file có một đường dẫn duy nhất từ thư mục gốc. Thư mục con được coi là một loại file đặc biệt
(có bit đánh dấu).
- Đường dẫn: Có thể là đường dẫn tuyệt đối (bắt đầu từ thư mục gốc) hoặc đường dẫn tương đối (bắt đầu từ thư mục hiện hành).
- Thư mục hiện hành (Current Directory): Mỗi tiến trình có một thư mục hiện hành. Khi tham chiếu đến một file, hệ thống tìm trong thư mục hiện hành. Nếu không tìm thấy, người dùng phải chỉ định đường dẫn đầy đủ hoặc thay đổi thư mục hiện hành.
- Ưu điểm: Cho phép tổ chức file một cách tự nhiên và có thứ bậc.
- Nhược điểm: Khó khăn trong việc chia sẻ file hoặc thư mục giữa các nhánh khác nhau của cây.
4. Thư mục đồ thị không chu trình (Acyclic-Graph Directory):
- Nguyên tắc: Là sự tổng quát hóa của cấu trúc cây, cho phép các thư mục con và file được chia sẻ bằng cách tạo liên kết (link) giữa các thư mục. Một file hoặc thư mục con có thể xuất hiện trong nhiều thư mục khác nhau.
- Chia sẻ file: Khi file được chia sẻ, chỉ có một bản sao vật lý tồn tại, do đó mọi thay đổi của một người dùng sẽ được nhìn thấy ngay lập tức bởi những người dùng khác.
- Vấn đề xóa: Việc xóa file chia sẻ phức tạp hơn vì cần đảm bảo file không bị xóa nếu vẫn còn các liên kết đến nó. Có hai cách tiếp cận:
- Liên kết tượng trưng (Symbolic Link/Soft Link): Chỉ là một con trỏ (tên file và đường dẫn) đến file gốc. Nếu file gốc bị xóa, liên kết tượng trưng sẽ trở thành "đứt" (dangling pointer).
- Liên kết cứng (Hard Link): Hệ thống duy trì một số đếm tham chiếu (reference count) cho mỗi file. Khi một liên kết mới được tạo, bộ đếm tăng; khi một liên kết bị xóa, bộ đếm giảm. File chỉ thực sự bị xóa khi bộ đếm tham chiếu về 0. UNIX sử dụng phương pháp này cho liên kết cứng.


## Trang 134
<a id="p134"></a>

134 Quản lý hệ thống file
- Nhược điểm: Phức tạp hơn trong quản lý và thực hiện.
5. Thư mục đồ thị tổng quát (General Graph Directory):
- Nguyên tắc: Cho phép bất kỳ thư mục nào trỏ đến bất kỳ thư mục nào khác, tạo thành một đồ thị có chu trình.
- Vấn đề: Việc duyệt hệ thống file để sao lưu hoặc kiểm tra có thể rơi vào vòng lặp vô hạn. Để giải quyết, cần có các thuật toán duyệt đồ thị để tránh lặp (ví dụ: đánh dấu các nút đã duyệt). Cũng khó khăn trong việc xác định khi nào một file có thể được xóa (cơ chế thu gom rác - garbage collection rất tốn thời gian cho hệ thống file).
5.2 Cài đặt hệ thống file
Cài đặt hệ thống file liên quan đến cách các cấu trúc dữ liệu của file và thư mục được lưu trữ trên đĩa, cách không gian đĩa được cấp phát và quản lý.
5.2.1 Cài đặt thư mục
Thư mục lưu trữ các thông tin về file, bao gồm tên file và các thuộc tính khác.
Cách cài đặt thư mục ảnh hưởng đến hiệu suất của các thao tác file.
1. Danh sách tuyến tính (Linear List):
- Nguyên tắc: Thư mục được cài đặt dưới dạng một danh sách các phần tử, mỗi phần tử chứa tên file và một con trỏ tới các khối dữ liệu của file
(hoặc định danh file).
- Ưu điểm: Đơn giản cho lập trình.
- Nhược điểm: Tốn thời gian khi thực hiện các thao tác với thư mục (tìm kiếm, xóa, thêm) vì phải duyệt toàn bộ danh sách. Đối với hệ thống có nhiều file, hiệu suất sẽ rất kém. Có thể sử dụng các cấu trúc dữ liệu hiệu quả hơn như cây nhị phân để tăng tốc độ tìm kiếm.
2. Bảng băm (Hash Table):
- Nguyên tắc: Sử dụng một hàm băm để ánh xạ tên file thành một chỉ mục trong bảng băm. Mỗi chỉ mục trong bảng băm có thể trỏ đến một danh sách tuyến tính các file (để giải quyết đụng độ).


## Trang 135
<a id="p135"></a>

5.2 Cài đặt hệ thống file 135
- Ưu điểm: Giảm đáng kể thời gian duyệt thư mục khi tìm kiếm file. Các thao tác thêm, xóa cũng nhanh hơn so với danh sách tuyến tính đơn thuần.
- Nhược điểm: Đòi hỏi một hàm băm hiệu quả để giảm thiểu đụng độ.
Vấn đề kích thước cố định của bảng băm: nếu bảng đầy hoặc cần tăng kích thước, phải tính toán lại (rehashing) toàn bộ các phần tử đã tồn tại, điều này tốn kém.
5.2.2 Các phương pháp phân phối vùng lưu trữ
Các phương pháp phân phối vùng lưu trữ (Allocation Methods) trên đĩa nhằm mục đích: tăng hiệu năng truy nhập tuần tự, dễ dàng truy nhập ngẫu nhiên tới file, và dễ dàng quản lý file. Có ba phương pháp chính:
Phân phối liên tục (Contiguous Allocation)
- Nguyên tắc: Mỗi file được phân phối một tập hợp các khối nhớ liên tiếp nhau trên đĩa. Directory entry cho mỗi file chỉ cần lưu địa chỉ của khối bắt đầu (start block) và độ dài (length) của file.
- Ưu điểm: * Truy nhập tuần tự nhanh: Hai khối ‘b‘ và ‘b+1‘ liên tiếp nhau trên đĩa, do đó không cần dịch chuyển đầu đọc/ghi khi đọc các khối liên tiếp. * Truy nhập trực tiếp hiệu quả: Để truy nhập khối thứ ‘i‘ của file, hệ thống chỉ cần truy nhập khối ‘b+i-1‘ trên thiết bị lưu trữ.
- Nhược điểm: * Phân mảnh ngoài (External Fragmentation): Khi các file được tạo và xóa với các kích thước khác nhau, bộ nhớ đĩa sẽ bị chia nhỏ thành các vùng trống rải rác. Mặc dù tổng không gian trống có thể đủ cho một file mới, nhưng không có vùng nào đủ lớn và liên tục. * Khó khăn khi tăng kích thước file: Nếu một file cần được mở rộng, nhưng các khối liền kề đã bị chiếm dụng, hệ thống phải tìm một vùng trống lớn hơn, sao chép toàn bộ nội dung file sang vị trí mới, và giải phóng vùng cũ. Điều này rất tốn thời gian. * Yêu cầu kích thước file biết trước: Khi tạo file, cần phải biết trước tổng dung lượng cần thiết để cấp phát. Điều này khó khăn vì kích thước file thường thay đổi trong quá trình sử dụng. Người dùng thường phải ước lượng quá mức, gây lãng phí bộ nhớ (phân mảnh trong - internal fragmentation).
- Cải tiến: Có thể sử dụng chiến lược "extent" (mở rộng): Cấp phát một khối liên tục ban đầu, nếu không đủ, thêm một "extent" (khối liên tục khác). Tuy nhiên, vẫn có thể gặp phân mảnh ngoài và trong.


## Trang 136
<a id="p136"></a>

136 Quản lý hệ thống file
Phân phối liên kết (Linked Allocation)
- Nguyên tắc: Mỗi file là một danh sách liên kết các khối nhớ trên đĩa. Các khối nhớ có thể nằm rải rác ở bất kỳ đâu. Cuối mỗi khối dữ liệu là một con trỏ trỏ tới khối tiếp theo của file. Directory entry chứa con trỏ tới khối đầu tiên (start block) và khối cuối cùng (end block) của file.
- Ưu điểm: * Không phân mảnh ngoài: Bất kỳ khối trống nào cũng có thể được sử dụng, loại bỏ vấn đề phân mảnh ngoài. * Dễ dàng mở rộng file:
File có thể phát triển kích thước dễ dàng bằng cách cấp phát thêm các khối trống và thêm chúng vào danh sách liên kết.
- Nhược điểm: * Chỉ hiệu quả cho truy nhập tuần tự: Để truy nhập khối thứ ‘n‘, hệ thống phải duyệt qua ‘n-1‘ khối trước đó. Điều này rất chậm đối với truy nhập trực tiếp vì các khối không liên tục. * Tốn bộ nhớ cho con trỏ: Mỗi khối phải dành một phần nhỏ để lưu con trỏ đến khối tiếp theo. *
Độ tin cậy thấp: Nếu một con trỏ bị lỗi, có thể mất dữ liệu do mất liên kết tới các khối còn lại của file, hoặc liên kết tới khối không có dữ liệu hoặc của file khác.
- Cải tiến - FAT (File Allocation Table): Một biến thể quan trọng được sử dụng trong hệ thống MS-DOS (FAT12/16/32). * Nguyên tắc: Một bảng đặc biệt (‘FAT‘) được đặt ở đầu mỗi volume. Bảng này có một mục nhập cho mỗi khối trên đĩa, được đánh chỉ mục bằng số hiệu khối. * Hoạt động: Directory entry chỉ chứa số hiệu khối đầu tiên của file. Mục nhập FAT tương ứng với khối đó chứa số hiệu khối tiếp theo. Chuỗi này tiếp tục cho đến khi gặp giá trị đặc biệt ‘End-Of-File‘ (‘EOF‘). Giá trị ‘0‘ trong FAT biểu thị khối trống,
‘FFF7‘ (hoặc tương tự) biểu thị khối bị hỏng. * Ưu điểm: FAT được giữ trong bộ nhớ chính, giúp việc duyệt chuỗi khối nhanh hơn so với việc đọc từng khối dữ liệu trên đĩa.
Phân phối chỉ mục (Indexed Allocation)
- Nguyên tắc: Mỗi file có một khối chỉ mục riêng (index block), chứa danh sách các con trỏ đến tất cả các khối dữ liệu của file đó. Directory entry chỉ cần trỏ tới địa chỉ của khối chỉ mục.
- Ưu điểm: * Truy nhập trực tiếp hiệu quả: Để truy nhập khối thứ ‘i‘ của file, hệ thống chỉ cần đọc khối chỉ mục, lấy con trỏ đến khối dữ liệu thứ ‘i‘, sau đó truy cập khối dữ liệu đó. Chỉ tốn 2 lần đọc đĩa (1 cho khối chỉ mục, 1


## Trang 137
<a id="p137"></a>

5.2 Cài đặt hệ thống file 137
cho khối dữ liệu). * Không phân mảnh ngoài: Các khối dữ liệu của file có thể nằm rải rác trên đĩa, giống như phân phối liên kết. * Dễ dàng mở rộng file: Chỉ cần cấp phát thêm khối dữ liệu và thêm con trỏ vào khối chỉ mục
(nếu khối chỉ mục còn chỗ).
- Nhược điểm: * Phí tổn bộ nhớ cho khối chỉ mục: Ngay cả file nhỏ cũng cần ít nhất hai khối (một cho dữ liệu, một cho khối chỉ mục), gây lãng phí nếu file rất nhỏ và khối chỉ mục lớn. * Kích thước file tối đa bị giới hạn: Kích thước của khối chỉ mục (và số con trỏ nó có thể chứa) giới hạn kích thước tối đa của file.
- Giải pháp cho file lớn (Multilevel Index - Chỉ mục nhiều mức): * Sơ đồ liên kết các khối chỉ mục: Nếu một khối chỉ mục không đủ, con trỏ cuối cùng trong khối chỉ mục có thể trỏ đến một khối chỉ mục khác. * Chỉ mục đa cấp: Một khối chỉ mục cấp 1 trỏ đến các khối chỉ mục cấp 2, các khối chỉ mục cấp 2 trỏ đến các khối dữ liệu. Có thể mở rộng thành 3, 4 mức hoặc hơn.
Tuy nhiên, mỗi mức tăng thêm sẽ làm tăng số lần truy cập đĩa. * Sơ đồ kết hợp (UNIX Inode): Một cách tiếp cận phổ biến (ví dụ trong hệ thống file
UNIX). Mỗi inode (khối thông tin file) chứa:
- Các con trỏ trực tiếp (Direct Blocks): Trỏ trực tiếp đến các khối dữ liệu đầu tiên của file (ví dụ: 12 con trỏ).
- Con trỏ gián tiếp đơn (Single Indirect Block): Trỏ đến một khối khác, mà khối này chứa các con trỏ đến các khối dữ liệu.
- Con trỏ gián tiếp đôi (Double Indirect Block): Trỏ đến một khối, mà khối này chứa các con trỏ đến các khối gián tiếp đơn.
- Con trỏ gián tiếp ba (Triple Indirect Block): Trỏ đến một khối, mà khối này chứa các con trỏ đến các khối gián tiếp đôi.
Cấu trúc này cho phép quản lý cả file nhỏ (sử dụng con trỏ trực tiếp) và file cực lớn (sử dụng nhiều cấp gián tiếp).
5.2.3 Quản lý vùng lưu trữ tự do
Để cấp phát không gian cho file mới, hệ thống file cần biết các khối nào trên đĩa đang trống. Có nhiều phương pháp để quản lý vùng lưu trữ tự do:
1. Bit vector (Bit map):


## Trang 138
<a id="p138"></a>

138 Quản lý hệ thống file
- Nguyên tắc: Mỗi khối trên đĩa được biểu diễn bằng một bit. Nếu bit là
‘1‘, khối đó tự do; nếu là ‘0‘, khối đó đã được cấp phát.
- Ưu điểm: Dễ dàng tìm ra ‘n‘ khối nhớ liên tục (để phân phối liên tục) hoặc bất kỳ khối trống nào. Việc thao tác với bit rất hiệu quả.
- Nhược điểm: Toàn bộ bit vector phải được giữ trong bộ nhớ chính để truy cập nhanh. Với đĩa dung lượng lớn (ví dụ: 1TB với khối 4KB), bit vector có thể rất lớn (32MB), gây tốn bộ nhớ. Nếu không giữ toàn bộ trong RAM, việc đọc/ghi bit vector từ đĩa sẽ làm chậm hiệu suất.
2. Danh sách liên kết (Linked List):
- Nguyên tắc: Lưu giữ một con trỏ tới khối đĩa trống đầu tiên. Khối đĩa trống này chứa một con trỏ tới khối đĩa trống tiếp theo, và cứ thế.
- Ưu điểm: Không tốn kém bộ nhớ chính để lưu trữ bản đồ toàn bộ đĩa.
- Nhược điểm: Không hiệu quả khi duyệt danh sách để tìm một số lượng lớn các khối liên tục. Tốc độ duyệt chậm vì mỗi khối phải đọc từ đĩa.
3. Nhóm (Grouping):
- Nguyên tắc: Thay vì lưu trữ từng địa chỉ khối trống, hệ thống lưu trữ địa chỉ của ‘n‘ khối tự do trong khối tự do đầu tiên. ‘n-1‘ khối đầu tiên là thực sự trống, còn khối thứ ‘n‘ chứa địa chỉ của ‘n‘ khối tự do tiếp theo.
- Ưu điểm: Tìm vùng nhớ tự do nhanh chóng hơn danh sách liên kết đơn thuần.
4. Bộ đếm (Counting):
- Nguyên tắc: Do các khối nhớ liên tục thường được cấp phát và giải phóng đồng thời. Hệ thống lưu địa chỉ khối nhớ tự do đầu tiên và kích thước của vùng nhớ liên tục đó trong cấu trúc dữ liệu quản lý vùng trống.
- Ưu điểm: Hiệu quả khi có nhiều khối liên tục được cấp phát/giải phóng.
5.3 Tổ chức thông tin trên đĩa từ
Để hệ thống file hoạt động, cần phải hiểu cấu trúc vật lý và logic của đĩa từ
(hoặc các thiết bị lưu trữ khác).


## Trang 139
<a id="p139"></a>

5.3 Tổ chức thông tin trên đĩa từ 139
5.3.1 Cấu trúc vật lý của đĩa
Đĩa từ là thiết bị lưu trữ thứ cấp phổ biến. Cấu trúc vật lý của đĩa bao gồm:
- Mặt đĩa (Platter Surface): Đĩa cứng thường có nhiều mặt đĩa, mỗi mặt được đọc/ghi bởi một đầu đọc/ghi riêng biệt. Các đầu đọc/ghi được đánh số từ 0, 1,...
- Rãnh đĩa (Track): Mỗi mặt đĩa được chia thành các vòng tròn đồng tâm gọi là rãnh. Các rãnh được đánh số từ 0, 1,... từ ngoài vào trong.
- Cung từ (Sector): Mỗi rãnh được chia thành các cung từ (sector). Sector là đơn vị nhỏ nhất mà hệ thống có thể đọc hoặc ghi. Kích thước sector phổ biến là 512 byte, mặc dù các ổ đĩa hiện đại có thể sử dụng sector 4KB.
- Cylinder (Trụ): Là tập hợp các rãnh cùng bán kính trên tất cả các mặt đĩa.
Các cylinder cũng được đánh số từ 0, 1,...
Định vị thông tin trên đĩa:
- Tọa độ 3 chiều (C-H-S): Một sector được xác định bằng bộ ba tọa độ:
Cylinder (rãnh), Head (đầu đọc), Sector. Ví dụ: Boot Sector của đĩa mềm thường là ‘<0, 0, 1>‘.
- Tọa độ 1 chiều (Số hiệu sector logic - LBA): Để đơn giản hóa việc truy cập, các sector được đánh số liên tục từ 0, bắt đầu từ sector đầu tiên của cylinder 0, head 0, sau đó là các sector trên cùng cylinder/head, rồi đến cylinder
0, head 1, v.v. Đây là số hiệu sector tuyến tính (Logical Block Addressing -
LBA). Ví dụ, sector ‘<0, 0, 1>‘ là #0, sector ‘<0, 0, 2>‘ là #1, v.v. và sector
‘<1, 0, 1>‘ (trên head 1, cylinder 0, sector 1) là #8 nếu có 8 sector/track.
Truy nhập sector trên đĩa: Sector là đơn vị thông tin cơ bản để làm việc với đĩa.
- Truy nhập bằng ngắt BIOS (ví dụ: ngắt 13h): Các hàm BIOS cung cấp khả năng đọc/ghi trực tiếp các sector bằng cách chỉ định tọa độ C-H-S hoặc
LBA. Phương pháp này độc lập với hệ điều hành.
- Truy nhập bằng lời gọi hệ thống (System Calls): Hệ điều hành cung cấp các API để truy cập đĩa. Ví dụ:
- MS-DOS: Cung cấp ngắt 25h/26h cho phép đọc/ghi các sector theo địa chỉ tuyến tính.


## Trang 140
<a id="p140"></a>

140 Quản lý hệ thống file
- Windows (WIN32 API): Sử dụng các hàm như ‘CreateFile()‘, ‘Read-
File()‘, ‘WriteFile()‘ để mở thiết bị đĩa và đọc/ghi dữ liệu.
5.3.2 Cấu trúc logic của đĩa
Mặc dù đĩa có cấu trúc vật lý, hệ điều hành thường sử dụng cấu trúc logic để tổ chức dữ liệu.
- Đĩa mềm: Thường có cấu trúc logic đơn giản hơn, mỗi hệ điều hành có một chiến lược quản lý riêng cho toàn bộ đĩa.
- Đĩa cứng (dung lượng lớn):
- Được chia thành nhiều phân vùng (Partitions/Volumes). Mỗi phân vùng là một tập hợp các Cylinder liên tiếp nhau. Người dùng có thể ấn định kích thước các phân vùng (ví dụ: dùng công cụ ‘fdisk‘).
- Mỗi phân vùng có thể được quản lý bởi một hệ điều hành riêng và được định dạng theo một hệ thống file cụ thể (FAT, NTFS, EXT3, v.v.).
- Master Boot Record (MBR): Là sector đầu tiên của đĩa (LBA 0).
∗ Cấu trúc gồm 3 phần: Chương trình nhận biết (Boot Loader), Bảng phân chương (Partition Table - 64 bytes), và chữ ký ‘55AA‘.
∗ Chương trình nhận biết: Đọc bảng phân chương để biết vị trí các phân vùng và phân vùng tích cực (chứa HĐH). Sau đó, nó đọc và thực thi sector đầu tiên của phân vùng tích cực.
∗ Bảng phân chương: Gồm 4 phần tử, mỗi phần tử 16 byte, mô tả một phân vùng. Mỗi phần tử chứa thông tin về vị trí đầu/cuối của phân vùng (C-H-S và LBA), kích thước, và mã nhận diện hệ thống file (ví dụ: ‘07‘ cho NTFS, ‘0B‘ cho FAT32).
- Bảng phân chương mở rộng (Extended Partition Table): Nếu một phần tử trong bảng MBR có mã nhận diện ‘05‘ hoặc ‘0F‘, nó là một phân vùng mở rộng. Phân vùng mở rộng có thể chứa nhiều ổ đĩa logic. Sector đầu tiên của phân vùng mở rộng cũng có cấu trúc tương tự MBR (chứa một bảng phân chương riêng cho các ổ đĩa logic bên trong nó).
- Global Unique Identifier Partition Table (GPT): Là một chuẩn mới hơn thay thế MBR, sử dụng trong các hệ thống UEFI.
∗ LBA 0 (Protective MBR): Tương thích ngược với MBR cũ.
∗ LBA 1 (Header GPT): Chứa thông tin về GPT.


## Trang 141
<a id="p141"></a>

5.4 Một số hệ thống tập tin thông dụng 141
∗ LBA 2-33 (Bảng phân chương GPT): Chiếm 32 sector, gồm 128 phần tử, mỗi phần tử 128 byte. Sử dụng 8 byte để ghi địa chỉ LBA đầu và cuối của phân vùng, cho phép hỗ trợ kích thước đĩa lớn hơn
2TB.
∗ Backup GPT: Các sector cuối cùng của đĩa chứa bản sao lưu của
Header GPT và bảng phân chương GPT để phục hồi khi có lỗi.
5.4 Một số hệ thống tập tin thông dụng
Có nhiều hệ thống file khác nhau được sử dụng trong các hệ điều hành hiện đại.
Mỗi hệ thống có cấu trúc và đặc điểm riêng.
5.4.1 Hệ thống FAT (File Allocation Table)
Hệ thống FAT là một trong những hệ thống file đầu tiên và phổ biến, được phát triển bởi Microsoft.
- Các phiên bản: FAT12 (cho đĩa mềm và ổ đĩa nhỏ), FAT16 (cho MS-DOS, hỗ trợ tới 2GB/4GB), FAT32 (từ Windows 98, hỗ trợ tới 2TB/16TB). Con số
12/16/32 bit dùng để định danh cluster (khối nhớ).
- Cấu trúc logic của hệ thống FAT (FAT16): Gồm ‘Boot Sector‘, hai bản sao của ‘Bảng FAT (FAT1, FAT2)‘, ‘Thư mục gốc (ROOT Directory)‘, và
‘Vùng dữ liệu (DATA Area)‘.
Boot Sector
Là sector đầu tiên của phân vùng, chứa các thông tin quan trọng để khởi động và cấu hình hệ thống file. Cấu trúc Boot Sector gồm 3 phần:
- Chương trình mồi (Bootstrap Loader): Đoạn mã nhỏ để khởi động hệ điều hành.
- Bảng tham số đĩa (BPB - BIOS Parameter Block): Chứa các thông tin chi tiết về cấu trúc của volume:
- Kích thước 1 sector (Bytes Per Sector, thường là 512).
- Số sector cho một cluster (Sectors Per Cluster, ví dụ 2 sector cho 1 cluster
1KB).


## Trang 142
<a id="p142"></a>

142 Quản lý hệ thống file
- Số sector đứng trước bảng FAT thứ nhất (Reserved Sectors).
- Số bảng FAT (thường là 2 bản sao để dự phòng).
- Số phần tử tối đa của thư mục gốc (áp dụng cho FAT12/16).
- Tổng số sector trên đĩa (Total Sectors).
- Số sector cho một bảng FAT (Sectors Per FAT).
- Các thông tin về cấu trúc đĩa vật lý (Sectors Per Track, Number of Heads).
- Số sector ẩn (Hidden Sectors).
- Các trường mở rộng khác (Volume Serial Number, Volume Label, File
System Type - FAT16/FAT32).
- Chữ ký 55AA: Đánh dấu kết thúc Boot Sector.
File System Information Sector (chỉ có trong FAT32): Thường là sector thứ
2 của Volume, ngay sau Boot Sector. Chứa thông tin về số cluster tự do và số hiệu của cluster vừa mới được cấp phát, giúp tăng tốc độ quản lý vùng trống.
Bảng FAT (File Allocation Table)
Bảng FAT là trái tim của hệ thống file FAT, dùng để quản lý các khối nhớ
(cluster) trong vùng dữ liệu.
- Cấu trúc: FAT gồm nhiều phần tử (entries), mỗi phần tử ứng với một cluster trong vùng dữ liệu. Mỗi phần tử có thể là 12 bit (FAT12), 16 bit (FAT16), hoặc 32 bit (FAT32).
- Ý nghĩa của các giá trị trong phần tử FAT:
- ‘0000h‘ (hoặc tương ứng): Cluster tương ứng đang tự do.
- ‘FFF7h‘ (hoặc tương ứng): Cluster tương ứng bị hỏng.
- ‘FFF8h‘ đến ‘FFFFh‘ (hoặc tương ứng, thường là ‘FFFFh‘): Cluster đang được sử dụng và là cluster cuối cùng của một file (End-Of-Cluster chain
- EOC).
- Các giá trị khác: Là số hiệu của cluster tiếp theo trong chuỗi file.
- Liên kết các cluster: Directory entry của một file/thư mục chứa số hiệu cluster bắt đầu của nó. Dựa vào số hiệu này, hệ thống sẽ truy cập bảng FAT để tìm số hiệu cluster tiếp theo, và cứ thế cho đến khi gặp EOC.


## Trang 143
<a id="p143"></a>

5.4 Một số hệ thống tập tin thông dụng 143
Thư mục gốc (ROOT Directory)
- Cấu trúc: Thư mục gốc là một bảng chứa các bản ghi file (directory entries), mỗi bản ghi có kích thước 32 byte. Mỗi bản ghi chứa thông tin liên quan tới một file, thư mục con, hoặc nhãn đĩa.
- Vị trí và kích thước:
- FAT12/FAT16: Thư mục gốc nằm ngay sau các bảng FAT và có kích thước cố định (ví dụ: tối đa 512 phần tử * 32 byte).
- FAT32: Vị trí được xác định dựa vào trường BPB (Số hiệu cluster bắt đầu của ROOT). Kích thước không cố định, có thể mở rộng.
- Cấu trúc một phần tử (32 byte):
- Tên file (8 byte) và Phần mở rộng (3 byte): Chuỗi ASCII chứa tên và phần mở rộng (ví dụ: ‘READMBR‘ và ‘C‘). Các ký tự thường là chữ in hoa, không chấp nhận khoảng trống. Có các ký tự đặc biệt ở byte đầu tiên (ví dụ: ‘00h‘ cho phần tử chưa dùng, ‘E5h‘ cho file đã bị xóa, ‘2Eh‘ cho thư mục con).
- Thuộc tính của file (1 byte): Các bit xác định thuộc tính (ví dụ:
Read-Only, Hidden, System, Volume Label, Directory, Archive). Giá trị
‘0Fh‘ được dùng để đánh dấu là phần tử Tên file dài (Long File Name -
LFN).
- Thời gian và Ngày tháng: Thời gian tạo, ngày tạo, ngày truy nhập cuối cùng, thời gian cập nhật cuối cùng, ngày cập nhật cuối cùng.
- Số hiệu cluster bắt đầu của file: FAT32 sử dụng 2 byte cao và 2 byte thấp để lưu trữ số hiệu cluster 32 bit.
- Kích thước file (4 byte): Lưu trữ kích thước file bằng byte.
- Thư mục con: Được quản lý tương tự như một file, nằm trong vùng dữ liệu.
Bản ghi thư mục con sẽ trỏ đến một cluster khởi đầu, và cluster đó (hoặc chuỗi cluster) chứa các bản ghi file con.
- Hệ thống Tên file dài (LFN - Long File Name): Được FAT32 hỗ trợ.
Một file có tên dài sẽ sử dụng nhiều hơn một phần tử thư mục. Các phần tử
LFN là các bản ghi 32 byte đặc biệt có thuộc tính ‘0Fh‘, chứa 13 ký tự Unicode mỗi phần tử. Các phần tử này được liên kết với nhau và kết thúc bằng một bản ghi file 8.3 truyền thống.


## Trang 144
<a id="p144"></a>

144 Quản lý hệ thống file
5.4.2 Hệ thống NTFS (New Technology File System)
NTFS là hệ thống file chính của Windows NT, Windows 2000, và các phiên bản
Windows sau này (bao gồm Windows 10). Nó cung cấp nhiều cải tiến so với FAT.
- Độ bền và phục hồi: NTFS sử dụng kỹ thuật ghi nhật ký (log-based recov- ery) cho các siêu dữ liệu (metadata) của hệ thống file. Mọi thay đổi đối với siêu dữ liệu đều được ghi tuần tự vào một nhật ký (log) trước khi được áp dụng vào cấu trúc hệ thống file thực tế. Nếu hệ thống gặp sự cố, các thay đổi chưa hoàn thành có thể được hoàn tác hoặc hoàn thành bằng cách "replay" nhật ký, đảm bảo tính nhất quán của hệ thống file.
- Bảo mật: Hỗ trợ danh sách kiểm soát truy cập (Access Control List - ACL) cho phép kiểm soát quyền truy cập rất chi tiết cho từng file và thư mục, bao gồm quyền đọc, ghi, thực thi, sửa đổi thuộc tính, v.v. Windows 10 sử dụng
ACL để kiểm soát quyền truy cập của người dùng và nhóm.
- Kích thước lớn: NTFS hỗ trợ kích thước volume và file rất lớn, lên đến exabyte, vượt xa giới hạn của FAT. Nó sử dụng số cluster 64 bit để xác định các cluster.
- Tính năng: Hỗ trợ nén file, mã hóa file (EFS), định mức đĩa (disk quotas), file thưa thớt (sparse files), và liên kết cứng (hard links).
- Cơ chế Copy-on-Write: Hệ thống quản lý bộ nhớ (MM) của Windows sử dụng cơ chế copy-on-write để sử dụng bộ nhớ vật lý hiệu quả hơn. Khi hai tiến trình muốn bản sao độc lập của dữ liệu từ cùng một đối tượng (ví dụ: một file được ánh xạ bộ nhớ), MM sẽ đặt một bản sao dùng chung vào bộ nhớ ảo và kích hoạt thuộc tính copy-on-write. Nếu một trong các tiến trình cố gắng sửa đổi dữ liệu trong trang copy-on-write, MM sẽ tạo một bản sao riêng của trang đó cho tiến trình đang sửa đổi.
5.4.3 Hệ thống EXT (Extended File System)
Hệ thống EXT (Extended File System) là dòng hệ thống file tiêu chuẩn cho
Linux. Các phiên bản phổ biến nhất là ext3 và ext4.
- Ext3: Có nhiều điểm chung với BSD Fast File System (FFS).
- Inodes: Sử dụng cơ chế inodes để mô tả file, lưu trữ các thuộc tính file và các con trỏ đến các khối dữ liệu. Inode chứa các con trỏ trực tiếp và gián tiếp (đơn, đôi, ba) để quản lý các khối dữ liệu của file.


## Trang 145
<a id="p145"></a>

5.4 Một số hệ thống tập tin thông dụng 145
- Cấu trúc thư mục: Các file thư mục được lưu trữ trên đĩa giống như các file thông thường, nhưng nội dung của chúng được hiểu khác. Mỗi khối trong file thư mục là một danh sách liên kết các mục nhập, mỗi mục nhập chứa độ dài, tên file và số inode của file mà nó tham chiếu.
- Ghi nhật ký (Journaling): Ext3 hỗ trợ ghi nhật ký cho siêu dữ liệu, đảm bảo tính nhất quán của hệ thống file sau sự cố mà không cần quét toàn bộ đĩa (như ‘fsck‘).
- Chính sách cấp phát: Khi một khối trống được xác định (ví dụ bằng bit map), ext3 cố gắng cấp phát các khối liền kề (ví dụ: lên đến 8 khối) cho file. Việc cấp phát trước này giúp giảm phân mảnh và chi phí CPU cho việc cấp phát đĩa, đặc biệt hữu ích khi ghi đồng thời vào nhiều file khác nhau. Các khối được cấp phát trước sẽ được trả lại cho bit map khi file đóng.
- Ext4: Là phiên bản kế nhiệm của ext3, mang lại nhiều cải tiến về hiệu suất, khả năng mở rộng và độ bền.
- Hỗ trợ kích thước volume và file lớn hơn ext3.
- Sử dụng extents để quản lý các khối dữ liệu, giúp tăng hiệu quả cấp phát cho các file lớn và giảm phân mảnh.
- Hỗ trợ ‘delay allocation‘ (cấp phát trì hoãn), tức là trì hoãn việc cấp phát khối vật lý cho đến khi dữ liệu được ghi lên đĩa, giúp tối ưu hóa việc phân phối khối.
Bài tập
1. Khái niệm File
- File là gì và vai trò của nó trong hệ điều hành?
- Mô tả các loại file phổ biến và cấu trúc của chúng (ví dụ: file văn bản, file đối tượng, file thực thi).
2. Các thuộc tính của File
- Liệt kê và giải thích các thuộc tính quan trọng của một file (Tên file,
Định danh, Kiểu, Vị trí, Kích thước, Bảo vệ). Các thuộc tính này được lưu trữ ở đâu?
- Giải thích cách hệ điều hành sử dụng thuộc tính “Kiểu” của file. Cho ví dụ.


## Trang 146
<a id="p146"></a>

146 Quản lý hệ thống file
3. Các thao tác cơ bản trên File
- Mô tả chi tiết các bước thực hiện thao tác Tạo file (Create).
- Giải thích quá trình Ghi file (Write), bao gồm vai trò của con trỏ ghi
(write pointer).
- Mô tả quá trình Đọc file (Read), bao gồm vai trò của con trỏ đọc (read pointer).
- Trình bày các bước thực hiện thao tác Xóa file (Delete). Phân biệt xóa logic và xóa vật lý.
- Nêu và giải thích các thao tác khác như Thay đổi vị trí trong file (Seek) và Thu gọn file (Truncate).
4. Đóng/Mở File
- Tại sao các thao tác file cần phải duyệt thư mục file và điều này gây lãng phí gì?
- Giải thích cơ chế mở file (open) và đóng file (close) để tối ưu hóa việc này.
- Trong môi trường đa người dùng, thao tác đóng/mở file được quản lý như thế nào để theo dõi số tiến trình đang mở file?
5. Phân vùng và Thư mục
- Khái niệm phân vùng (Partition) là gì? Mỗi phân vùng được xử lý như thế nào?
- Thư mục là gì và vai trò của nó trong việc quản lý file?
- Liệt kê và mô tả các thao tác cơ bản với thư mục.
6. Các cấu trúc thư mục
- Mô tả cấu trúc thư mục một mức. Nêu ưu và nhược điểm.
- Mô tả cấu trúc thư mục hai mức. Cấu trúc này giải quyết vấn đề gì của thư mục một mức?
- Giải thích cấu trúc thư mục dạng cây.
- Nêu khái niệm thư mục dùng chung (shared directory) và thách thức của nó.
7. Cài đặt thư mục


## Trang 147
<a id="p147"></a>

5.4 Một số hệ thống tập tin thông dụng 147
- Mô tả phương pháp cài đặt thư mục bằng danh sách tuyến tính. Nêu ưu và nhược điểm.
- Mô tả phương pháp cài đặt thư mục bằng bảng băm. Nêu ưu và nhược điểm (ví dụ: vấn đề đụng độ, kích thước cố định).
8. Các phương pháp phân phối vùng lưu trữ
- Nêu các mục đích chính của các phương pháp phân phối vùng lưu trữ.
9. Phân phối liên tục (Continuous Allocation)
- Giải thích nguyên tắc phân phối liên tục.
- Vẽ sơ đồ minh họa cách các file được lưu trữ bằng phương pháp này.
- Nêu ưu điểm (tốc độ truy nhập, truy nhập trực tiếp) và nhược điểm
(phân đoạn ngoài, khó tăng kích thước file).
10. Phân phối liên kết (Linked List Allocation)
- Giải thích nguyên tắc phân phối liên kết.
- Vẽ sơ đồ minh họa cách các khối của file được liên kết với nhau.
- Nêu ưu điểm và nhược điểm của phân phối liên kết (ví dụ: hiệu quả cho truy nhập tuần tự, tốc độ truy nhập chậm, vấn đề con trỏ lỗi).
- Giải thích cách FAT (File Allocation Table) được sử dụng để giải quyết vấn đề con trỏ lỗi trong phân phối liên kết.
11. Phân phối chỉ mục (Indexed Allocation)
- Giải thích nguyên tắc phân phối chỉ mục.
- Vẽ sơ đồ minh họa cách khối chỉ mục chính (index block) chứa danh sách các khối dữ liệu của file.
- Nêu ưu điểm (không gây phân đoạn ngoài, truy nhập trực tiếp) và nhược điểm (phí tổn khối chỉ mục cho file nhỏ).
- Giải thích sơ đồ liên kết (chained index blocks) và index nhiều mức để giải quyết các hạn chế.
- Mô tả sơ đồ kết hợp được sử dụng trong UNIX (direct blocks, single/- double/triple indirect blocks).
12. Các phương pháp quản lý vùng tự do


## Trang 148
<a id="p148"></a>

148 Quản lý hệ thống file
- Mô tả và so sánh các phương pháp quản lý vùng lưu trữ tự do:
- Bit vector (Bit map)
- Danh sách liên kết (Linked list)
- Nhóm (Grouping)
- Bộ đếm (Counting)
13. Cấu trúc vật lý của đĩa
- Mô tả cấu trúc vật lý của đĩa mềm và đĩa cứng (mặt đĩa, rãnh, cung từ/sector, cylinder, đầu đọc).
- Giải thích cách định vị thông tin trên đĩa thông qua tọa độ 3 chiều
(Header, Track, Sector) và số hiệu sector 1 chiều. Cho ví dụ.
- Trình bày các phương pháp truy nhập sector trên đĩa (ngắt BIOS 13h, lời gọi hệ thống của HĐH, hàm WIN32 API).
14. Cấu trúc logic của đĩa
- Mô tả cấu trúc logic của đĩa cứng, bao gồm khái niệm phân vùng và các định dạng hệ thống file khác nhau (FAT, NTFS, EXT3).
- Giải thích vai trò và cấu trúc của Master Boot Record (MBR).
- Mô tả cấu trúc một phần tử của bảng phân chương và ý nghĩa các trường của nó.
- Giải thích khái niệm bảng phân chương mở rộng.
- Nêu khái quát về GPT (GUID Partition Table) và ưu điểm của nó so với
MBR.
15. Các hệ thống File phổ biến
- Liệt kê và mô tả ngắn gọn các hệ thống file khác nhau (FAT, NTFS,
EXT3, CDFS, UDF).
16. Cấu trúc phân vùng cho FAT
- Nêu các phiên bản FAT (FAT12, FAT16, FAT32) và giới hạn về số cluster, kích thước tối đa của mỗi phiên bản.
- Vẽ sơ đồ cấu trúc logic của một phân vùng FAT16 và FAT32.
17. Boot Sector


## Trang 149
<a id="p149"></a>

5.4 Một số hệ thống tập tin thông dụng 149
- Mô tả cấu trúc của Boot Sector trong hệ thống FAT (chương trình mồi, bảng tham số đĩa BPB, 55AA).
- Giải thích ý nghĩa của các trường quan trọng trong BPB (kích thước sector, số sector/cluster, số bảng FAT, số phần tử thư mục gốc, số sector cho một bảng FAT, v.v.) cho FAT12/FAT16 và FAT32.
- Nêu vai trò và cấu trúc của File System Information Sector trong FAT32.
18. Bảng FAT (File Allocation Table)
- Nêu mục đích của bảng FAT.
- Mô tả cài đặt của bảng FAT (số bit cho mỗi phần tử, ý nghĩa 2 phần tử đầu).
- Giải thích ý nghĩa các giá trị đặc trưng của một phần tử trong bảng FAT
(tự do, đang sử dụng, hỏng, cuối file).
- Vẽ sơ đồ minh họa cách bảng FAT liên kết các cluster để tạo thành một file.
19. Thư mục gốc (Root Directory)
- Mô tả cấu trúc của thư mục gốc (số lượng bản ghi file, kích thước). Nêu sự khác biệt giữa FAT12/FAT16 và FAT32.
- Giải thích cấu trúc một phần tử trong thư mục gốc (tên file, phần mở rộng, thuộc tính, thời gian, ngày tháng, số hiệu cluster bắt đầu, kích thước file).
- Nêu ý nghĩa đặc biệt của ký tự đầu tiên trong tên file (00h, E5h, 2Eh).
- Giải thích cách hệ thống Long File Name (LFN) được hỗ trợ trong FAT, bao gồm cấu trúc phần tử LFN và trường thứ tự. Cho ví dụ về một tên file dài được mã hóa.


## Trang 150
<a id="p150"></a>

Chương 6
Quản lý vào ra
Chương này tập trung vào các nguyên tắc quản lý chung, các dịch vụ vào ra của hệ thống, và đặc biệt là hệ thống vào ra đĩa. Mục tiêu là giúp sinh viên nắm vững cách hệ điều hành tương tác và quản lý các thiết bị ngoại vi để đảm bảo hoạt động hiệu quả và tin cậy của hệ thống máy tính.
6.1 Nguyên tắc phân cấp trong tổ chức quản lý vào ra . . . 150
6.2 Dịch vụ vào ra của hệ thống . . . . . . . . . . . . . . . . . 157
6.3 Lập lịch vào ra đĩa (Disk Scheduling) . . . . . . . . . . . 162
Bài tập . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 169
6.1 Nguyên tắc phân cấp trong tổ chức quản lý vào ra
Quản lý hệ thống vào/ra (Input/Output - I/O) là một chức năng quan trọng và phức tạp của hệ điều hành. Các thiết bị I/O thể hiện sự đa dạng lớn về chức năng, tốc độ, và yêu cầu giao tiếp. Để trừu tượng hóa sự phức tạp này và cung cấp một giao diện đồng nhất cho các ứng dụng, hệ điều hành thường tổ chức quản lý I/O theo một kiến trúc phân lớp.
6.1.1 Giới thiệu thiết bị vào ra
Các thiết bị vào ra (Input/Output Devices) rất đa dạng về chủng loại, từ bàn phím, chuột, màn hình đến đĩa cứng, máy in, card mạng, và các thiết bị cảm biến.
- Quan điểm kỹ thuật: Các thiết bị ngoại vi (TBNV) là các hệ thống phức


## Trang 151
<a id="p151"></a>

6.1 Nguyên tắc phân cấp trong tổ chức quản lý vào ra 151 tạp bao gồm bộ vi xử lý riêng, motor, các mạch điện tử và các linh kiện cơ khí khác.
- Quan điểm lập trình: Chúng được xem như các giao diện phần mềm để nhận lệnh từ hệ điều hành, thực hiện các thao tác và trả kết quả về.
Các thiết bị ngoại vi có thể được phân loại theo nhiều tiêu chí:
Phân loại theo cấu trúc dữ liệu:
- Thiết bị khối (Block Devices): Lưu trữ thông tin dưới dạng các khối dữ liệu có kích thước cố định (ví dụ: 512 byte, 4KB) và có địa chỉ riêng biệt (ví dụ: đĩa từ, băng từ, các thiết bị NVM như SSD). Các thiết bị này có khả năng đọc/ghi một khối độc lập với các khối khác và hỗ trợ thao tác định vị thông tin (seek) để di chuyển đến một vị trí cụ thể trên thiết bị.
- Thiết bị ký tự (Character Devices): Chấp nhận hoặc tạo ra một luồng ký tự (stream of characters) mà không có cấu trúc khối cố định. Ví dụ điển hình là máy in, bàn phím, chuột, cổng nối tiếp (serial port). Các thiết bị này thường không có thao tác định vị thông tin.
- Các loại khác: Một số thiết bị như đồng hồ thời gian thực (timer) không thuộc hai loại trên, chúng cung cấp dịch vụ thời gian cho hệ thống.
Đặc điểm bổ sung của thiết bị I/O: Các thiết bị I/O còn có thể được phân loại và mô tả theo các đặc điểm khác:
- Truy cập tuần tự so với truy cập ngẫu nhiên: Một số thiết bị chỉ cho phép truy cập tuần tự (ví dụ: băng từ), trong khi những thiết bị khác cho phép truy cập ngẫu nhiên đến bất kỳ vị trí nào (ví dụ: đĩa cứng).
- Đọc/ghi so với chỉ đọc/chỉ ghi: Hầu hết các thiết bị đều là đọc/ghi, nhưng một số có thể chỉ là đọc (ví dụ: DVD-ROM) hoặc chỉ ghi (ví dụ: máy in một chiều).
- Độc quyền so với chia sẻ: Một số thiết bị có thể được chia sẻ bởi nhiều tiến trình (ví dụ: đĩa cứng), trong khi một số khác chỉ có thể được một tiến trình sử dụng tại một thời điểm (ví dụ: máy in).
- Tốc độ truyền dữ liệu: Thay đổi từ vài byte/giây (bàn phím) đến vài gigabyte/giây (SSD NVMe).


## Trang 152
<a id="p152"></a>

152 Quản lý vào ra
- Đơn vị truyền dữ liệu: Một số truyền một ký tự tại một thời điểm, số khác truyền một khối ký tự.
Thiết bị điều khiển (Device Controller): CPU không thể điều khiển trực tiếp mọi loại thiết bị ngoại vi vì sự đa dạng và phức tạp của chúng, cũng như không có đủ tín hiệu điều khiển riêng cho từng thiết bị. Thay vào đó, mỗi thiết bị ngoại vi được nối với hệ thống thông qua một Bộ điều khiển thiết bị (Device Controller
- DC).
- DC là các mạch điện tử được cắm trên các khe cắm (slot) của bo mạch chủ máy tính (mainboard).
- Một bộ điều khiển có thể điều khiển được một, hai, bốn hoặc nhiều thiết bị ngoại vi, tùy thuộc vào số giắc cắm hoặc tiêu chuẩn giao diện mà nó hỗ trợ
(ví dụ: chuẩn ANSI, IEEE, ISO).
- Mỗi DC có một tập hợp các thanh ghi riêng (device registers) để làm việc với CPU, thường được ánh xạ vào một không gian địa chỉ I/O đặc biệt (cổng vào ra - I/O ports) hoặc ánh xạ bộ nhớ (memory-mapped I/O). Các thanh ghi này bao gồm:
- Thanh ghi dữ liệu (Data-in Register / Data-out Register): Để truyền dữ liệu giữa CPU và thiết bị.
- Thanh ghi trạng thái (Status Register): Chứa thông tin về trạng thái hiện tại của thiết bị (ví dụ: sẵn sàng, bận, lỗi).
- Thanh ghi điều khiển (Control Register): CPU ghi lệnh vào đây để điều khiển hoạt động của thiết bị (ví dụ: đọc, ghi, khởi tạo).
- Giao diện giữa DC và TBNV thường ở mức rất thấp, ví dụ, bộ điều khiển đĩa phải đọc/ghi từng bit và nhóm chúng lại thành các sector.
Tương tác giữa CPU và Thiết bị điều khiển: Hệ điều hành chỉ làm việc với các bộ điều khiển thiết bị, không trực tiếp với thiết bị ngoại vi.
1. Hệ điều hành đưa các lệnh và tham số vào các thanh ghi điều khiển của DC.
2. Khi một lệnh được DC chấp nhận, CPU sẽ để DC hoạt động một mình và quay sang làm công việc khác (ví dụ: điều phối tiến trình khác). Điều này cho phép CPU và thiết bị I/O hoạt động song song.
3. Khi lệnh thực hiện xong, DC sẽ báo cho CPU biết bằng một tín hiệu ngắt
(interrupt).


## Trang 153
<a id="p153"></a>

6.1 Nguyên tắc phân cấp trong tổ chức quản lý vào ra 153
4. CPU sẽ lấy kết quả và trạng thái của thiết bị thông qua các thanh ghi trạng thái và dữ liệu của DC.
Trình điều khiển thiết bị (Device Driver): Để trừu tượng hóa sự phức tạp và đa dạng của các bộ điều khiển, hệ điều hành sử dụng các trình điều khiển thiết bị (device drivers).
- Device driver là các đoạn mã trong nhân (kernel) của hệ thống, cho phép tương tác trực tiếp với phần cứng thiết bị.
- Nó cung cấp một giao diện chuẩn và đồng nhất cho các thiết bị vào ra khác nhau, bất kể chi tiết triển khai phần cứng của chúng.
- Các trình điều khiển thiết bị thường được chia làm hai mức logic:
- Mức cao (High-Level): Được truy nhập thông qua các lời gọi hệ thống
(system calls) chuẩn như ‘open()‘, ‘close()‘, ‘read()‘, ‘write()‘, ‘ioctl()‘
(input/output control). Đây là giao diện mà nhân hệ điều hành sử dụng để giao tiếp với trình điều khiển. Luồng điều khiển ở mức cao sẽ khởi động thiết bị thực hiện I/O, sau đó có thể tạm nghỉ để chờ I/O hoàn tất.
- Mức thấp (Low-Level): Được thực hiện như một thủ tục xử lý ngắt
(interrupt service routine). Nó chịu trách nhiệm đọc dữ liệu đầu vào hoặc đưa khối dữ liệu tiếp theo ra thiết bị. Khi thao tác I/O kết thúc, nó sẽ đánh thức luồng ở mức trên đang tạm nghỉ.
- Device driver hoạt động như một "phiên dịch viên". Đầu vào của nó là các lệnh cấp cao (ví dụ: "lấy khối 123"), đầu ra là các lệnh cấp thấp, phần cứng cụ thể, được sử dụng bởi bộ điều khiển phần cứng. Ví dụ, trong UNIX và Linux, mỗi thiết bị có một số hiệu thiết bị chính (major device number) để xác định loại trình điều khiển và số hiệu thiết bị phụ (minor device number) để xác định phiên bản cụ thể của thiết bị.
Giao tiếp thiết bị ngoại vi với hệ điều hành: Sau khi hệ điều hành gửi yêu cầu I/O đến thiết bị ngoại vi, nó cần biết được:
- Thiết bị ngoại vi đã hoàn thành yêu cầu I/O hay chưa.
- Thiết bị ngoại vi có gặp lỗi trong quá trình thực hiện không.
Có hai phương pháp chính để hệ điều hành biết được trạng thái hoàn thành hoặc lỗi của một thao tác I/O:


## Trang 154
<a id="p154"></a>

154 Quản lý vào ra
1. Thăm dò (Polling):
- Hệ điều hành định kỳ (chu kỳ) kiểm tra thanh ghi trạng thái của thiết bị để xem I/O đã hoàn tất chưa.
- Ưu điểm: Đơn giản để cài đặt.
- Nhược điểm: Lãng phí chu kỳ CPU nếu thao tác I/O không thường xuyên hoặc mất nhiều thời gian. CPU phải liên tục kiểm tra trạng thái, không thể thực hiện công việc hữu ích khác. Nếu thiết bị chậm, polling là lãng phí.
2. Ngắt (I/O Interrupts):
- Khi thiết bị ngoại vi hoàn thành yêu cầu hoặc gặp lỗi, nó sẽ phát sinh một tín hiệu ngắt để báo cho CPU biết.
- Các tín hiệu ngắt này được chuyển qua các đường dẫn vật lý (Interrupt
Request Line - IRQ) đến bộ quản lý ngắt (Interrupt Controller).
- Bộ quản lý ngắt ánh xạ các tín hiệu IRQ thành các vector ngắt và gọi tới chương trình xử lý ngắt (Interrupt Handler) tương ứng.
- Ưu điểm: Hiệu quả hơn polling vì CPU không cần chờ đợi. Nó có thể thực hiện các công việc khác cho đến khi nhận được tín hiệu ngắt.
Các thiết bị hiện đại, đặc biệt là các thiết bị mạng băng thông cao, thường kết hợp cả hai phương pháp. Ví dụ, chúng có thể phát sinh ngắt khi gói tin đầu tiên đến, sau đó sử dụng polling cho các gói tin tiếp theo để tránh overhead của ngắt liên tục. Ngoài ra, đối với các thao tác I/O dữ liệu lớn, hệ thống có thể sử dụng Truy nhập Bộ nhớ Trực tiếp (Direct Memory Access - DMA). Thay vì CPU phải di chuyển từng từ dữ liệu giữa bộ điều khiển và bộ nhớ chính, bộ điều khiển DMA sẽ thực hiện việc này trực tiếp, giải phóng CPU cho các tác vụ khác. CPU chỉ cần thiết lập bộ điều khiển DMA và nhận ngắt khi toàn bộ khối dữ liệu đã được chuyển xong.
6.1.2 Ngắt và xử lý ngắt
Khái niệm ngắt
Ngắt (Interrupt) là phương tiện để các thiết bị khác trong hệ thống (như thiết bị ngoại vi, bộ nhớ, hoặc các thành phần CPU khác) báo cho bộ xử lý (processor) biết trạng thái của chúng, hoặc một sự kiện quan trọng nào đó đã xảy ra. Ngắt là hiện tượng dừng đột xuất chương trình đang chạy để chuyển sang thực hiện một


## Trang 155
<a id="p155"></a>

6.1 Nguyên tắc phân cấp trong tổ chức quản lý vào ra 155 chương trình khác (thủ tục xử lý ngắt) ứng với một sự kiện nào đó xảy ra. Nó khác với lời gọi chương trình con (subroutine call) ở chỗ:
- Lời gọi chương trình con là một lời gọi tường minh, dự kiến trước, và thường là một phần của luồng điều khiển bình thường của chương trình.
- Ngắt là một sự kiện không đồng bộ, không dự kiến trước, và thường xảy ra ngoài ý muốn của chương trình đang chạy.
Ngắt đóng vai trò nền tảng trong hoạt động của hệ điều hành, cho phép phản ứng nhanh với các sự kiện bên ngoài và thực hiện đa nhiệm một cách hiệu quả.
Phân loại ngắt
Ngắt có thể được phân loại theo nhiều cách khác nhau:
- Theo nguồn gốc:
- Ngắt bên trong (Internal Interrupts/Exceptions): Phát sinh từ bên trong CPU do các sự kiện như lỗi chia cho 0, tràn số, truy cập bộ nhớ không hợp lệ (ví dụ: page fault), hoặc các lệnh đặc biệt (ví dụ: lời gọi hệ thống - system calls). Chúng thường được gọi là exception hoặc trap.
- Ngắt bên ngoài (External Interrupts): Phát sinh từ các thiết bị ngoại vi (ví dụ: hoàn thành I/O, nhấn phím, tín hiệu đồng hồ) hoặc các bộ phận khác bên ngoài CPU.
- Theo thiết bị gây ngắt:
- Ngắt cứng (Hardware Interrupts): Do phần cứng phát sinh thông qua các đường tín hiệu vật lý trên bus hệ thống.
- Ngắt mềm (Software Interrupts): Do chương trình phát sinh thông qua các lệnh đặc biệt (ví dụ: lệnh ‘INT‘ trong kiến trúc x86 để gọi lời gọi hệ thống hoặc các dịch vụ BIOS).
- Theo khả năng quản lý (khả năng bỏ qua/che ngắt):
- Ngắt che được (Maskable Interrupts): Là các ngắt mà CPU có thể tạm thời bỏ qua hoặc trì hoãn việc xử lý (bằng cách thiết lập các bit trong thanh ghi trạng thái CPU, ví dụ: bit ‘IF‘ - Interrupt Flag). Chúng thường được sử dụng cho các thiết bị ngoại vi thông thường.


## Trang 156
<a id="p156"></a>

156 Quản lý vào ra
- Ngắt không che được (Non-Maskable Interrupts - NMI): Là các ngắt mà CPU không thể bỏ qua, chúng luôn được xử lý ngay lập tức.
Thường dành cho các lỗi phần cứng nghiêm trọng (ví dụ: lỗi bộ nhớ, lỗi nguồn điện) để hệ thống có thể phản ứng kịp thời và tránh hỏng hóc nặng hơn.
- Theo thời điểm ngắt:
- Ngắt yêu cầu (Request Interrupts): Ngắt do thiết bị yêu cầu dịch vụ (ví dụ: bàn phím nhấn một phím, bộ điều khiển đĩa báo dữ liệu sẵn sàng).
- Ngắt báo cáo (Report Interrupts): Ngắt do thiết bị báo cáo đã hoàn thành một công việc hoặc gặp lỗi.
Xử lý ngắt
Khi một ngắt xảy ra, CPU sẽ thực hiện một chuỗi các bước được định nghĩa trước để xử lý ngắt và sau đó khôi phục lại hoạt động bình thường của chương trình bị ngắt:
1. Phát hiện ngắt và ngừng thực thi: CPU dừng lệnh hiện tại và nhận biết có một ngắt đang chờ xử lý.
2. Ghi nhận đặc trưng sự kiện gây ngắt: CPU xác định nguồn gốc của ngắt
(ví dụ: thông qua số hiệu ngắt) và ghi nhận các thông tin liên quan vào các thanh ghi hoặc ô nhớ cố định. Điều này giúp hệ thống biết ngắt đến từ thiết bị nào và loại ngắt gì.
3. Lưu trạng thái của tiến trình bị ngắt: Để có thể khôi phục tiến trình sau này, CPU tự động hoặc thông qua phần mềm lưu trữ ngữ cảnh của tiến trình đang chạy (các giá trị của thanh ghi CPU, bộ đếm chương trình - Program
Counter, thanh ghi trạng thái, các thanh ghi đoạn) vào ngăn xếp (stack) hoặc một vùng nhớ được chỉ định. Đây là một phần của cơ chế chuyển đổi ngữ cảnh.
4. Xác định thủ tục xử lý ngắt (ISR): Dựa vào số hiệu ngắt (interrupt vector number) được thiết bị hoặc CPU cung cấp, CPU tra cứu trong bảng vector ngắt (Interrupt Vector Table) để tìm địa chỉ của chương trình xử lý ngắt
(Interrupt Service Routine - ISR) tương ứng. Bảng vector ngắt là một mảng các con trỏ (địa chỉ) đến các ISR.


## Trang 157
<a id="p157"></a>

6.2 Dịch vụ vào ra của hệ thống 157
5. Chuyển điều khiển đến ISR: CPU nạp địa chỉ của ISR vào thanh ghi con trỏ lệnh (Program Counter), khiến CPU bắt đầu thực thi ISR. Điều này cũng thường bao gồm việc chuyển CPU sang chế độ kernel (privileged mode) để ISR có thể truy cập các tài nguyên hệ thống.
6. Thực hiện chương trình xử lý ngắt (ISR): ISR thực hiện các thao tác cần thiết để xử lý sự kiện gây ngắt (ví dụ: đọc dữ liệu từ thanh ghi dữ liệu của thiết bị, xử lý lỗi, đánh thức tiến trình đang chờ). Trong quá trình này, các ngắt có độ ưu tiên thấp hơn có thể bị vô hiệu hóa để đảm bảo ISR hoàn thành nhanh chóng và không bị gián đoạn.
7. Khôi phục trạng thái tiến trình bị ngắt: Sau khi ISR hoàn thành, CPU khôi phục lại ngữ cảnh của tiến trình đã bị ngắt từ stack hoặc vùng nhớ đã lưu.
8. Tiếp tục thực thi tiến trình: CPU tiếp tục thực thi tiến trình đã bị ngắt từ đúng vị trí nó dừng lại.
6.2 Dịch vụ vào ra của hệ thống
Để quản lý hiệu quả các thiết bị vào ra, hệ điều hành cung cấp một số dịch vụ và kỹ thuật đặc biệt nhằm tối ưu hóa hiệu suất và giảm gánh nặng cho CPU.
6.2.1 Kỹ thuật vùng đệm (Buffering)
Khái niệm chung
Các thiết bị ngoại vi thường hoạt động chậm hơn đáng kể so với CPU và bộ nhớ chính. Ngoài ra, việc khởi tạo thiết bị và chờ đợi thiết bị đạt trạng thái hoạt động thích hợp cũng mất thời gian. Vùng đệm (Buffer) là một vùng nhớ trung gian được sử dụng làm nơi lưu trữ tạm thời thông tin trong các thao tác vào/ra. Kỹ thuật buffering được sử dụng để giải quyết sự khác biệt về tốc độ giữa các thiết bị và CPU, cũng như giữa các thiết bị I/O khác nhau. Các mục tiêu và lợi ích của việc sử dụng vùng đệm:
- Giảm số lượng thao tác vào/ra: Thay vì xử lý từng byte hoặc từng từ, vùng đệm cho phép hệ thống làm việc với các khối dữ liệu lớn hơn, giảm overhead của mỗi thao tác I/O.
- Thực hiện song song (Overlap) thao tác vào/ra với các thao tác khác:
CPU có thể ghi dữ liệu vào vùng đệm và tiếp tục xử lý các tác vụ khác trong


## Trang 158
<a id="p158"></a>

158 Quản lý vào ra
khi thiết bị I/O đọc dữ liệu từ vùng đệm. Điều này cải thiện hiệu suất tổng thể của hệ thống bằng cách ẩn đi độ trễ của I/O.
- Thực hiện trước các phép truy nhập (Prefetching): Hệ điều hành có thể đọc trước dữ liệu vào vùng đệm trước khi ứng dụng thực sự yêu cầu, giúp giảm độ trễ khi ứng dụng cần dữ liệu đó.
- Thích ứng với sự khác biệt về kích thước: Các thiết bị có thể có kích thước đơn vị truyền dữ liệu khác nhau (ví dụ: sector đĩa 512 byte, gói mạng
1500 byte). Vùng đệm giúp điều hòa sự khác biệt này.
- Hỗ trợ "copy-on-write": Các buffer cũng có thể được sử dụng trong các cơ chế như copy-on-write để tối ưu hóa bộ nhớ, nơi các bản sao dữ liệu chỉ được tạo khi có yêu cầu ghi thực tế.
Phân loại vùng đệm
Vùng đệm có thể được phân loại theo nhiều cách:
Theo hướng truyền dữ liệu:
- Vùng đệm vào (Input Buffer): Dữ liệu từ thiết bị vào được đọc vào vùng đệm này. Hệ thống có thể thực hiện ngay phép truy nhập dữ liệu từ vùng đệm mà không cần chờ thiết bị hoàn tất I/O. Ví dụ: khi đọc dữ liệu từ đĩa, dữ liệu được nạp vào bộ đệm RAM và ứng dụng đọc từ bộ đệm đó.
- Vùng đệm ra (Output Buffer): Thông tin cần ghi ra thiết bị được đưa vào vùng đệm. Khi vùng đệm đầy hoặc có yêu cầu, dữ liệu sẽ được ghi ra thiết bị.
Ví dụ: khi ghi dữ liệu ra máy in, dữ liệu được đưa vào bộ đệm trước khi gửi đến máy in.
Theo cách gắn kết:
- Vùng đệm gắn với thiết bị/file (Device-Specific/File-Specific
Buffer):
- Được xây dựng khi mở một thiết bị hoặc file cụ thể.
- Phục vụ riêng cho thiết bị/file đó và bị xóa khi thiết bị/file bị đóng.
- Thích hợp khi các thiết bị có cấu trúc bản ghi vật lý khác nhau hoặc khi cần quản lý riêng biệt cho từng luồng I/O.
- Vùng đệm gắn với hệ thống (System-Wide Buffer):


## Trang 159
<a id="p159"></a>

6.2 Dịch vụ vào ra của hệ thống 159
- Được xây dựng khi khởi tạo hệ thống và tồn tại trong suốt quá trình hoạt động của hệ điều hành.
- Không gắn với một thiết bị cụ thể nào mà được chia sẻ. Khi mở file/thiết bị, nó được gắn với một vùng đệm có sẵn từ pool của hệ thống. Khi đóng file/thiết bị, vùng đệm được trả về hệ thống.
- Thích hợp khi các thiết bị có cấu trúc bản ghi vật lý chung. Tránh việc tạo và xóa vùng đệm nhiều lần, giảm chi phí hệ thống.
- Tuy nhiên, các vùng đệm này trở thành tài nguyên găng (critical resources) và cần được điều độ (đồng bộ hóa) để tránh các tình trạng tranh chấp dữ liệu khi nhiều tiến trình cùng truy cập. Ví dụ điển hình là bài toán Producer-Consumer, nơi nhiều tiến trình có thể ghi vào hoặc đọc từ cùng một vùng đệm. Các cơ chế đồng bộ hóa như mutex, semaphore hoặc monitor là cần thiết để đảm bảo tính toàn vẹn của dữ liệu.
Theo cấu trúc quản lý:
- Vùng đệm đơn (Single Buffer): Dữ liệu được lưu trữ trong một vùng nhớ duy nhất. Đơn giản nhưng có thể chặn tiến trình nếu thiết bị bận.
- Vùng đệm đôi (Double Buffer): Sử dụng hai vùng đệm. Trong khi một vùng đệm đang được thiết bị I/O sử dụng, vùng đệm kia có thể được CPU nạp/xả dữ liệu. Điều này cho phép I/O và tính toán diễn ra song song hiệu quả hơn.
- Vùng đệm vòng tròn (Circular Buffer/Ring Buffer): Sử dụng một mảng cố định được quản lý theo kiểu hàng đợi vòng. Có các con trỏ ‘in‘ (vị trí tiếp theo để thêm dữ liệu) và ‘out‘ (vị trí đầu tiên để lấy dữ liệu). Khi ‘in == out‘, vùng đệm trống; khi ‘(in + 1)
6.2.2 Quản lý lỗi vào ra (I/O Error Management)
Đặt vấn đề
Trong bất kỳ hệ thống máy tính nào, lỗi luôn có thể xảy ra ở mọi bộ phận, từ phần cứng đến phần mềm và các thiết bị ngoại vi. Các lỗi này có thể làm hỏng dữ liệu, làm gián đoạn hoạt động của hệ thống, hoặc gây ra các vấn đề bảo mật.
- Lỗi phần cứng (Hardware errors): Ví dụ, lỗi CPU, lỗi RAM, lỗi đĩa cứng
(head crash), hỏng sector trên đĩa.


## Trang 160
<a id="p160"></a>

160 Quản lý vào ra
- Lỗi phần mềm (Software errors): Lỗi trong hệ điều hành (kernel bugs), trình điều khiển (device driver bugs), hoặc ứng dụng.
- Lỗi thiết bị ngoại vi (Peripheral device errors): Các thiết bị này đặc biệt hay gặp lỗi do tác động của môi trường (ví dụ: bụi bẩn, nhiệt độ, rung động) hoặc hao mòn cơ học.
Việc xử lý lỗi là trách nhiệm quan trọng của hệ thống và cần được quan tâm ngay từ giai đoạn thiết kế và chế tạo để đảm bảo tính tin cậy và sẵn sàng của hệ thống.
Xử lý lỗi
Các phương pháp xử lý lỗi I/O bao gồm:
1. Phát hiện lỗi (Error Detection): Hệ thống cần có cơ chế để phát hiện lỗi càng sớm càng tốt. Các kỹ thuật phổ biến bao gồm:
- Kiểm tra chẵn/lẻ (Parity check): Thêm một bit chẵn/lẻ vào dữ liệu để phát hiện lỗi 1 bit.
- Tổng kiểm tra (Checksum): Tính toán một giá trị tổng kiểm tra từ dữ liệu và so sánh nó khi đọc lại. Ví dụ, CRC (Cyclic Redundancy Check) được sử dụng rộng rãi để phát hiện lỗi trong truyền thông và lưu trữ.
- Mã sửa lỗi (Error-Correcting Codes - ECC): Có khả năng không chỉ phát hiện mà còn sửa chữa một số loại lỗi nhất định (ví dụ: trong bộ nhớ RAM ECC, hoặc các hệ thống RAID).
- Kiểm tra thời gian chờ (Timeout): Nếu một thao tác I/O không hoàn thành trong một khoảng thời gian nhất định, hệ thống sẽ coi đó là lỗi.
Các phép kiểm tra này có thể do phần cứng (ví dụ: bộ điều khiển đĩa, card mạng) hoặc phần mềm (ví dụ: trình điều khiển) đảm nhiệm.
2. Phục hồi lỗi (Error Recovery):
- Khi phát hiện lỗi, hệ thống thường cố gắng khắc phục bằng cách thực hiện lại thao tác nhiều lần (retry). Ví dụ, nếu đọc một sector đĩa bị lỗi, bộ điều khiển đĩa có thể tự động thử đọc lại vài lần.
- Nếu lỗi ổn định (ví dụ: một sector bị hỏng không thể đọc được), hệ thống cố gắng khôi phục lại thông tin ban đầu nếu có thể (ví dụ: từ bản sao dự phòng trong các cấu hình RAID hoặc từ mã sửa lỗi). Nếu không thể khôi phục, sector đó có thể được đánh dấu là "hỏng" và không sử dụng nữa.


## Trang 161
<a id="p161"></a>

6.2 Dịch vụ vào ra của hệ thống 161
- Đặc biệt trong các thao tác lưu trữ (ghi đĩa), để đảm bảo chất lượng thông tin, bộ điều khiển thiết bị có thể đọc lại kết quả vừa lưu trữ và so sánh nó với thông tin gốc hoặc so sánh hai tổng kiểm tra.
- Kết quả của quá trình xử lý lỗi (thành công hay thất bại) sẽ được báo cho hệ thống (thông qua mã trả về - return code) để có xử lý tương ứng
(ví dụ: lặp lại thao tác, thông báo lỗi cho ứng dụng, đánh dấu sector bị hỏng, tắt thiết bị).
Việc quản lý lỗi phải sử dụng linh hoạt các phép kiểm tra và chiến lược phục hồi để cân bằng giữa độ tin cậy và hiệu suất.
6.2.3 Kỹ thuật Spooling (Simultaneous Peripheral Operation On-
Line)
Khái niệm chung
Spooling là một kỹ thuật được sử dụng để quản lý các thiết bị ngoại vi có tốc độ chậm hoặc chỉ có thể xử lý một yêu cầu tại một thời điểm (ví dụ: máy in, thiết bị đọc băng từ). Kỹ thuật này sử dụng đĩa cứng như một vùng đệm lớn để giữ các yêu cầu I/O.
- Từ góc độ lập trình, một thiết bị vào/ra có thể được coi là một trạm nhận các yêu cầu từ chương trình và thực hiện chúng, sau đó trả về các mã trạng thái để hệ thống phân tích.
- Với quan điểm này, hệ điều hành có thể dùng phần mềm để mô phỏng các thiết bị vào/ra. Tức là, một thiết bị vào/ra có thể coi như một tiến trình (daemon) và được điều độ theo các quy tắc quản lý tiến trình.
Mục đích của Spooling
Kỹ thuật spooling được sử dụng với các mục đích chính sau:
- Mô phỏng quá trình điều khiển và quản lý thiết bị ngoại vi: Giúp trừu tượng hóa phần cứng và cung cấp một giao diện đồng nhất cho các ứng dụng.
- Kiểm tra hoạt động của các thiết bị đang chế tạo: Có thể mô phỏng thiết bị để kiểm thử phần mềm mà không cần thiết bị vật lý.


## Trang 162
<a id="p162"></a>

162 Quản lý vào ra
- Tạo hiệu ứng sử dụng song song cho các thiết bị chỉ tuần tự (sequen- tial devices): Đây là mục đích quan trọng nhất. Spooling cho phép nhiều ứng dụng gửi yêu cầu I/O đến một thiết bị tuần tự (ví dụ: in ấn) một cách đồng thời. Thay vì chờ thiết bị vật lý hoàn thành từng yêu cầu, các yêu cầu này được đưa vào một hàng đợi tạm thời trên đĩa (spool file), và một tiến trình đặc biệt (spooler daemon) sẽ lần lượt xử lý các yêu cầu đó và gửi chúng đến thiết bị vật lý. Điều này giúp các ứng dụng không bị chặn và cải thiện hiệu suất tổng thể của hệ thống, đồng thời giữ cho thiết bị vật lý luôn bận rộn một cách hiệu quả.
- Giải quyết sự khác biệt về tốc độ: Giúp cân bằng tốc độ giữa CPU/RAM nhanh và các thiết bị I/O chậm.
Ví dụ: Máy in ảo (Virtual Printer)
Một ví dụ điển hình của spooling là quản lý máy in. Khi nhiều tiến trình (P1,
P2) muốn in tài liệu, thay vì mỗi tiến trình trực tiếp truy cập máy in (dẫn đến xung đột và chậm trễ), chúng sẽ gửi dữ liệu cần in đến một "máy in ảo".
- Dữ liệu từ P1 và P2 được ghi vào các file tạm thời trên đĩa (spool files) trong một thư mục spooling.
- Một tiến trình nền đặc biệt (printer daemon hoặc spooler) liên tục kiểm tra hàng đợi các spool files trong thư mục đó.
- Tiến trình này sẽ lấy từng spool file một theo thứ tự (thường là FCFS) và gửi nội dung của nó đến máy in vật lý.
Bằng cách này, các tiến trình ứng dụng có thể "in" ngay lập tức mà không cần chờ máy in vật lý, và máy in vật lý luôn được giữ bận rộn một cách hiệu quả.
6.3 Lập lịch vào ra đĩa (Disk Scheduling)
Quản lý hệ thống vào/ra đĩa là một phần quan trọng trong quản lý bộ nhớ thứ cấp, ảnh hưởng trực tiếp đến hiệu suất của toàn bộ hệ thống. Mục tiêu chính là giảm thiểu thời gian truy cập đĩa và tối đa hóa băng thông.


## Trang 163
<a id="p163"></a>

6.3 Lập lịch vào ra đĩa (Disk Scheduling) 163
6.3.1 Cấu trúc đĩa từ
Cấu trúc vật lý của đĩa
Đĩa từ (Hard Disk Drive - HDD) là một thiết bị lưu trữ thứ cấp phổ biến, có cấu trúc vật lý phức tạp. Cấu trúc này bao gồm:
- Mâm đĩa (Platter): Đĩa cứng thường bao gồm nhiều mâm đĩa tròn, được làm từ vật liệu cứng (ví dụ: nhôm hoặc thủy tinh), xếp chồng lên nhau, và được phủ một lớp vật liệu từ tính.
- Mặt đĩa (Platter Surface): Mỗi mâm đĩa có hai mặt, mỗi mặt được đọc/ghi bởi một đầu đọc/ghi riêng biệt (Head). Các đầu đọc/ghi được đánh số từ 0,
1, ...
- Cần đọc/ghi (Disk Arm): Các đầu đọc/ghi được gắn vào một cần đọc/ghi chung (disk arm) di chuyển tất cả các đầu như một đơn vị.
- Rãnh đĩa (Track): Mỗi mặt đĩa được chia thành các vòng tròn đồng tâm, gọi là rãnh. Các rãnh được đánh số từ 0 (rãnh ngoài cùng) đến hàng nghìn rãnh (rãnh trong cùng).
- Cung từ (Sector): Mỗi rãnh được chia thành các cung từ (sector). Sector là đơn vị lưu trữ vật lý nhỏ nhất mà hệ thống có thể đọc hoặc ghi. Kích thước sector phổ biến là 512 byte, mặc dù các ổ đĩa hiện đại đã chuyển sang 4KB để tăng hiệu quả.
- Cylinder (Trụ): Là tập hợp các rãnh cùng bán kính trên tất cả các mặt đĩa.
Các cylinder cũng được đánh số từ 0, 1, ...
Một sector được xác định bằng bộ ba tọa độ vật lý: Cylinder (rãnh), Head (đầu đọc), Sector. Ví dụ: Boot Sector của đĩa mềm thường là ‘<0, 0, 1>‘. Sự cố đầu đọc chạm vào bề mặt đĩa được gọi là head crash và thường không thể sửa chữa; ổ đĩa cần được thay thế, và dữ liệu có thể bị mất nếu không có bản sao lưu.
Cấu trúc logic của đĩa
Mặc dù cấu trúc vật lý phức tạp, các ổ đĩa hiện đại thường trừu tượng hóa các chi tiết này và trình bày cho hệ điều hành như một mảng một chiều các khối logic (logical blocks).


## Trang 164
<a id="p164"></a>

164 Quản lý vào ra
- Mỗi khối logic là một đơn vị trao đổi thông tin nhỏ nhất giữa hệ điều hành và đĩa. Kích thước của một khối logic thường bằng kích thước một sector hoặc một cụm sector.
- Các khối logic được đánh số liên tục từ 0 (Logical Block Addressing - LBA).
- Hệ điều hành ánh xạ các khối logic này tới các sector vật lý của đĩa theo một trật tự cụ thể: bắt đầu từ sector đầu tiên của mặt 0, rãnh 0, sau đó là các sector còn lại trên cùng rãnh/mặt, rồi đến rãnh tiếp theo, hoặc mặt tiếp theo.
Việc sử dụng LBA giúp hệ điều hành không cần quan tâm đến chi tiết C-H-S của đĩa, đơn giản hóa việc quản lý.
Vấn đề truy nhập đĩa
Hệ điều hành có trách nhiệm sử dụng hiệu quả phần cứng, đặc biệt là đĩa, để đảm bảo thời gian truy nhập nhanh và băng thông cao.
- Thời gian truy nhập (Access Time): Thời gian từ khi một yêu cầu I/O đĩa được phát ra cho đến khi dữ liệu được chuyển hoàn toàn. Nó bao gồm ba thành phần chính:
- Thời gian định vị (Seek Time): Thời gian dịch chuyển cần đọc/ghi đến cylinder chứa sector cần truy nhập. Đây là thành phần lớn nhất và quan trọng nhất cần tối ưu hóa. Thời gian định vị gần như tỷ lệ thuận với khoảng cách dịch chuyển của đầu đọc.
- Độ trễ quay (Rotational Latency): Thời gian chờ đợi để đĩa quay đến sector cần truy nhập nằm dưới đầu đọc.
- Thời gian truyền dữ liệu (Transfer Time): Thời gian thực tế để đọc hoặc ghi dữ liệu từ sector sang bộ đệm hoặc ngược lại.
- Băng thông đĩa (Disk Bandwidth): Được tính bằng tổng số byte đã trao đổi chia cho khoảng thời gian từ khi yêu cầu dịch vụ đầu tiên đến khi hoàn thành yêu cầu cuối cùng.
Mục tiêu chính của các thuật toán lập lịch đĩa là cực tiểu hóa thời gian định vị và độ trễ quay, từ đó tối đa hóa băng thông đĩa và giảm thời gian đáp ứng trung bình cho các yêu cầu I/O.
Khi có nhiều yêu cầu truy nhập đĩa cùng lúc, chúng được đặt trong một hàng đợi. Hệ điều hành cần một chiến lược để lựa chọn yêu cầu nào sẽ được phục vụ tiếp theo. Việc lựa chọn này là trọng tâm của các thuật toán điều phối truy nhập đĩa.


## Trang 165
<a id="p165"></a>

6.3 Lập lịch vào ra đĩa (Disk Scheduling) 165
6.3.2 Điều phối truy nhập đĩa (Disk Scheduling)
Các thuật toán điều phối truy nhập đĩa nhằm mục đích tối ưu hóa thứ tự phục vụ các yêu cầu I/O để giảm tổng thời gian định vị và độ trễ quay, từ đó cải thiện hiệu suất chung của hệ thống. Chúng ta sẽ xem xét các thuật toán này với giả thiết đĩa có 200 cylinder (từ 0 đến 199) và đầu đọc đang ở cylinder 53. Các yêu cầu truy nhập cylinder trong hàng đợi là: ‘98, 183, 37, 122, 14, 124, 65, 67‘.
FCFS (First-Come, First-Served)
- Nguyên tắc: Phục vụ các yêu cầu theo đúng trình tự chúng đến trong hàng đợi. Đây là thuật toán đơn giản nhất.
- Thực hiện:
- Bắt đầu từ 53.
- Phục vụ 98: Dịch chuyển |98 − 53| = 45. (Đầu đọc ở 98)
- Phục vụ 183: Dịch chuyển |183 − 98| = 85. (Đầu đọc ở 183)
- Phục vụ 37: Dịch chuyển |37 − 183| = 146. (Đầu đọc ở 37)
- Phục vụ 122: Dịch chuyển |122 − 37| = 85. (Đầu đọc ở 122)
- Phục vụ 14: Dịch chuyển |14 − 122| = 108. (Đầu đọc ở 14)
- Phục vụ 124: Dịch chuyển |124 − 14| = 110. (Đầu đọc ở 124)
- Phục vụ 65: Dịch chuyển |65 − 124| = 59. (Đầu đọc ở 65)
- Phục vụ 67: Dịch chuyển |67 − 65| = 2. (Đầu đọc ở 67)
- Tổng dịch chuyển: 45 + 85 + 146 + 85 + 108 + 110 + 59 + 2 = 640.
- Ưu điểm: Đơn giản, công bằng với mọi yêu cầu, không bao giờ gây ra star- vation (đói tài nguyên).
- Nhược điểm: Không hiệu quả, đặc biệt là với các yêu cầu nằm rải rác trên đĩa, gây ra nhiều dịch chuyển đầu đọc không cần thiết. Có thể dẫn đến hiệu suất rất thấp trong các hệ thống có tải nặng.
SSTF (Shortest Seek Time First)
- Nguyên tắc: Lựa chọn yêu cầu có thời gian định vị (seek time) từ vị trí hiện tại của đầu đọc là nhỏ nhất. Tương tự như thuật toán SJF (Shortest Job First) trong lập lịch CPU.


## Trang 166
<a id="p166"></a>

166 Quản lý vào ra
- Thực hiện:
- Bắt đầu từ 53. Hàng đợi: ‘98, 183, 37, 122, 14, 124, 65, 67‘.
- Gần nhất là 65 (|65−53| = 12). Đến 65. Dịch chuyển 12. (Đầu đọc ở 65).
Hàng đợi còn: ‘98, 183, 37, 122, 14, 124, 67‘.
- Từ 65, gần nhất là 67 (|67 − 65| = 2). Đến 67. Dịch chuyển 2. (Đầu đọc ở 67). Hàng đợi còn: ‘98, 183, 37, 122, 14, 124‘.
- Từ 67, gần nhất là 37 (|37 − 67| = 30). Đến 37. Dịch chuyển 30. (Đầu đọc ở 37). Hàng đợi còn: ‘98, 183, 122, 14, 124‘.
- Từ 37, gần nhất là 14 (|14 − 37| = 23). Đến 14. Dịch chuyển 23. (Đầu đọc ở 14). Hàng đợi còn: ‘98, 183, 122, 124‘.
- Từ 14, gần nhất là 98 (|98 − 14| = 84). Đến 98. Dịch chuyển 84. (Đầu đọc ở 98). Hàng đợi còn: ‘183, 122, 124‘.
- Từ 98, gần nhất là 122 (|122 − 98| = 24). Đến 122. Dịch chuyển 24. (Đầu đọc ở 122). Hàng đợi còn: ‘183, 124‘.
- Từ 122, gần nhất là 124 (|124 − 122| = 2). Đến 124. Dịch chuyển 2. (Đầu đọc ở 124). Hàng đợi còn: ‘183‘.
- Từ 124, gần nhất là 183 (|183 − 124| = 59). Đến 183. Dịch chuyển 59.
- Tổng dịch chuyển: 12 + 2 + 30 + 23 + 84 + 24 + 2 + 59 = 236.
- Ưu điểm: Giảm đáng kể tổng thời gian định vị và tăng băng thông đĩa.
- Nhược điểm: Có thể tồn tại yêu cầu phải đợi vô hạn (starvation) nếu các yêu cầu mới xuất hiện liên tục gần đầu đọc hơn so với các yêu cầu cũ ở xa.
Điều này có thể khiến các yêu cầu ở xa không bao giờ được phục vụ.
SCAN (Elevator Algorithm)
- Nguyên tắc: Đầu đọc di chuyển theo một hướng (ví dụ: từ ngoài vào trong, tức từ cylinder 0 đến 199), phục vụ tất cả các yêu cầu gặp trên đường đi.
Khi đạt đến cuối đĩa (cylinder 0 hoặc 199), nó sẽ đảo chiều và di chuyển theo hướng ngược lại, tiếp tục phục vụ các yêu cầu. Tên gọi "Elevator" xuất phát từ cách thang máy hoạt động.
- Giả thiết: Đầu đọc đang dịch chuyển về phía cylinder 0.
- Thực hiện:


## Trang 167
<a id="p167"></a>

6.3 Lập lịch vào ra đĩa (Disk Scheduling) 167
- Bắt đầu từ 53, di chuyển về 0. Phục vụ các yêu cầu: ‘37, 14‘. Sau đó đến
‘0‘.
- Đến 37 (|37 − 53| = 16). Dịch chuyển 16. (Đầu đọc ở 37). Hàng đợi còn:
‘98, 183, 122, 14, 124, 65, 67‘.
- Đến 14 (|14 − 37| = 23). Dịch chuyển 23. (Đầu đọc ở 14). Hàng đợi còn:
‘98, 183, 122, 124, 65, 67‘.
- Đến 0 (cuối đĩa, |0 − 14| = 14). Dịch chuyển 14. (Đầu đọc ở 0). Hàng đợi còn: ‘98, 183, 122, 124, 65, 67‘.
- Từ 0, đảo chiều, di chuyển về 199. Phục vụ: ‘65, 67, 98, 122, 124, 183‘.
- Đến 65 (|65 − 0| = 65). Dịch chuyển 65. (Đầu đọc ở 65).
- Đến 67 (|67 − 65| = 2). Dịch chuyển 2. (Đầu đọc ở 67).
- Đến 98 (|98 − 67| = 31). Dịch chuyển 31. (Đầu đọc ở 98).
- Đến 122 (|122 − 98| = 24). Dịch chuyển 24. (Đầu đọc ở 122).
- Đến 124 (|124 − 122| = 2). Dịch chuyển 2. (Đầu đọc ở 124).
- Đến 183 (|183 − 124| = 59). Dịch chuyển 59. (Đầu đọc ở 183).
- Tổng dịch chuyển: 16 + 23 + 14 + 65 + 2 + 31 + 24 + 2 + 59 = 236.
- Ưu điểm: Ngăn chặn starvation, cung cấp thời gian đáp ứng hợp lý cho các yêu cầu ở giữa đĩa.
- Nhược điểm: Các yêu cầu đến gần cuối hướng đầu đọc vừa đi qua phải chờ đến khi đầu đọc đến cuối và quay lại. Điều này có thể khiến các yêu cầu đó có thời gian chờ lâu hơn. Ngoài ra, nó phục vụ các yêu cầu theo một thứ tự mà đôi khi không phải là thứ tự tối ưu.
C-SCAN (Circular SCAN)
- Nguyên tắc: C-SCAN xử lý các cylinder như một danh sách nối vòng. Đầu đọc chỉ dịch chuyển theo một hướng (ví dụ: từ cylinder ngoài cùng đến cylinder trong cùng), phục vụ tất cả các yêu cầu gặp trên đường đi. Khi đạt đến cylinder trong cùng (hoặc giới hạn của đĩa), nó sẽ quay ngược trở lại ngay lập tức về cylinder ngoài cùng mà không phục vụ bất kỳ yêu cầu nào trên đường quay về. Khi đã trở về đầu đĩa, nó sẽ bắt đầu lại quá trình dịch chuyển và phục vụ theo hướng ban đầu.
- Nhận xét: Thuật toán này thu được thời gian đợi đồng nhất hơn so với SCAN.
Lý do là khi đầu đọc đạt tới một phía của đĩa (ví dụ: cylinder trong cùng),


## Trang 168
<a id="p168"></a>

168 Quản lý vào ra
mật độ các yêu cầu xuất hiện ở phía bên kia (ngoài cùng) sẽ lớn hơn so với vị trí hiện tại (vì nó vừa đi qua các yêu cầu đó). Bằng cách quay ngay lập tức về phía bên kia, C-SCAN đảm bảo rằng các yêu cầu mới đến ở phía đối diện sẽ được phục vụ sớm hơn.
- Ưu điểm: Cung cấp thời gian đáp ứng đồng đều hơn cho các yêu cầu so với
SCAN, tránh được sự "thiên vị" đối với các yêu cầu vừa được đầu đọc đi qua.
Loại bỏ starvation. Đặc biệt phù hợp cho các hệ thống có tải I/O cao.
- Nhược điểm: Vẫn có chi phí dịch chuyển không phục vụ khi đầu đọc quay về từ cuối đĩa đến đầu đĩa.
LOOK và C-LOOK)
Các thuật toán LOOK và C-LOOK là các phiên bản cải tiến của SCAN và C-
SCAN, nhằm giảm chi phí dịch chuyển không cần thiết bằng cách không di chuyển đến các cực của đĩa nếu không có yêu cầu nào ở đó.
- LOOK (SCAN biến thể): Đầu đọc không di chuyển tới các cylinder ngoài cùng (0) hoặc trong cùng (199) nếu không có yêu cầu nào ở đó. Thay vào đó, nó chỉ di chuyển đến yêu cầu xa nhất trong hướng hiện tại, sau đó đảo chiều và phục vụ các yêu cầu theo hướng ngược lại. Điều này giúp giảm tổng dịch chuyển của đầu đọc so với SCAN.
- C-LOOK (C-SCAN biến thể): Tương tự như LOOK, nhưng chỉ di chuyển theo một hướng. Khi đạt đến yêu cầu xa nhất trong hướng đó, nó ngay lập tức "nhảy" về yêu cầu xa nhất ở phía đối diện mà không phục vụ bất kỳ yêu cầu nào trên đường nhảy về.
- Ưu điểm: Các thuật toán này giảm tổng dịch chuyển của đầu đọc so với
SCAN và C-SCAN vì chúng không đi hết đến các cực của đĩa nếu không cần thiết, dẫn đến hiệu suất cao hơn trong nhiều trường hợp thực tế.
Vấn đề lựa chọn thuật toán
Việc lựa chọn thuật toán điều phối đĩa phù hợp phụ thuộc vào nhiều yếu tố, bao gồm đặc điểm của workload I/O và kiến trúc hệ thống:
- SSTF: Thường là thuật toán phổ biến nhất và hiệu quả hơn FCFS trong việc giảm thời gian định vị trung bình. Tuy nhiên, nó có nhược điểm là tiềm ẩn nguy cơ starvation và không lý tưởng cho các hệ thống có độ ưu tiên.


## Trang 169
<a id="p169"></a>

6.3 Lập lịch vào ra đĩa (Disk Scheduling) 169
- SCAN/C-SCAN/LOOK/C-LOOK: Hoạt động tốt hơn cho các hệ thống có nhiều yêu cầu truy nhập đĩa và tải nặng. Chúng đảm bảo không gặp vấn đề starvation. Trong đó, C-SCAN và C-LOOK thường được ưa chuộng hơn
SCAN và LOOK vì chúng cung cấp thời gian đợi đồng nhất hơn, giúp tránh tình trạng một số yêu cầu bị trì hoãn quá lâu.
- Kiểu yêu cầu: Hiệu quả của các thuật toán phụ thuộc mạnh vào số lượng và kiểu các yêu cầu truy nhập đĩa.
- Phân phối liên tục (Contiguous Allocation): Thường tạo ra các yêu cầu truy xuất lân cận nhau trên đĩa, có thể tối ưu hóa bởi FCFS nếu các yêu cầu đến theo cụm, hoặc bởi SSTF.
- Phân phối liên kết (Linked Allocation) và Phân phối chỉ mục
(Indexed Allocation): Các khối của file có thể được phân bố rộng rãi trên đĩa, làm tăng sự dịch chuyển đầu đọc và làm giảm hiệu quả của các thuật toán tối ưu hóa seek time.
- Hỗ trợ hệ điều hành: Các thuật toán điều phối truy nhập đĩa có thể được viết như những module riêng biệt của hệ điều hành, cho phép thay thế linh hoạt bởi các thuật toán khác khi cần thiết. Ví dụ, các bản phân phối Linux (như
Red Hat) cung cấp nhiều thuật toán lập lịch đĩa khác nhau (như Deadline,
CFQ, NOOP) mà người dùng có thể lựa chọn tùy theo loại thiết bị lưu trữ
(HDD hay SSD) và đặc điểm workload. Các thuật toán này đôi khi cũng được tối ưu hóa cho các thiết bị NVM (SSD) để giảm độ trễ và tối đa hóa IOPS
(I/O Operations Per Second).
Trong thực tế, cả SSTF và LOOK đều có thể là những lựa chọn hợp lý, tùy thuộc vào đặc điểm workload của hệ thống. Hệ điều hành hiện đại thường sử dụng các thuật toán phức tạp hơn hoặc kết hợp nhiều chiến lược để đạt được hiệu suất tối ưu và đảm bảo công bằng.
Bài tập
1. Nguyên tắc quản lý chung
(a) Thiết bị vào/ra (I/O Devices):
i. Phân loại các thiết bị ngoại vi dựa trên đặc điểm kỹ thuật và cho ví dụ cụ thể cho mỗi loại.


## Trang 170
<a id="p170"></a>

170 Quản lý vào ra
ii. Giải thích sự khác biệt trong quan điểm về thiết bị ngoại vi giữa quan điểm kỹ thuật (phần cứng) và quan điểm lập trình (phần mềm).
iii. Một thiết bị khối có đặc điểm gì khác biệt so với một thiết bị ký tự?
Nêu một thao tác điển hình chỉ có ở thiết bị khối.
(b) Thiết bị điều khiển (Device Controller):
i. Nêu vai trò của thiết bị điều khiển trong việc kết nối thiết bị ngoại vi với hệ thống máy tính.
ii. Mô tả cách thức CPU tương tác với các thanh ghi của thiết bị điều khiển để gửi lệnh và nhận kết quả. Tại sao CPU không điều khiển trực tiếp thiết bị ngoại vi mà phải thông qua thiết bị điều khiển?
(c) Trình điều khiển thiết bị (Device Driver):
i. Trình điều khiển thiết bị là gì và vai trò của nó trong hệ điều hành?
ii. Giải thích hai mức của trình điều khiển thiết bị (mức cao và mức thấp) và chức năng chính của mỗi mức.
(d) Giao tiếp thiết bị ngoại vi với Hệ điều hành:
i. So sánh hai phương pháp giao tiếp chính giữa thiết bị ngoại vi và
HĐH: Ngắt (I/O Interrupts) và Thăm dò (Pooling). Nêu ưu và nhược điểm của mỗi phương pháp.
ii. Giải thích chi tiết quá trình xử lý một tín hiệu ngắt trong hệ điều hành, bao gồm các bước từ khi tín hiệu ngắt được phát sinh đến khi tiến trình bị ngắt được khôi phục.
iii. Phân loại ngắt dựa trên nguồn gốc, thiết bị, khả năng quản lý và thời điểm ngắt.
2. Dịch vụ vào ra của hệ thống
(a) Vùng đệm (Buffer):
i. Nêu khái niệm vùng đệm và mục đích chính của nó trong các thao tác vào/ra của hệ thống.
ii. Trình bày các cách phân loại vùng đệm (theo chiều dữ liệu, theo đối tượng gắn kết, theo cơ chế hoạt động) và mô tả đặc điểm của mỗi loại. Tại sao vùng đệm gắn với hệ thống có thể trở thành tài nguyên găng?
(b) Quản lý lỗi vào ra:
i. Giải thích tại sao lỗi luôn có thể xảy ra trong mọi bộ phận của hệ thống và việc xử lý lỗi là trách nhiệm của hệ thống.


## Trang 171
<a id="p171"></a>

6.3 Lập lịch vào ra đĩa (Disk Scheduling) 171 ii. Mô tả cách hệ điều hành xử lý lỗi vào/ra, từ phát hiện đến khắc phục
(ví dụ: lặp lại thao tác, khôi phục thông tin, sử dụng mã trả về).
(c) Kỹ thuật SPOOL (Simultaneous Peripheral Operation On-
Line):
i. Giải thích kỹ thuật SPOOL là gì và cách nó mô phỏng các thiết bị vào/ra để chúng có thể được coi như một tiến trình.
ii. Nêu các mục đích chính của việc sử dụng kỹ thuật SPOOL. Cho một ví dụ minh họa về cách SPOOL hoạt động trong thực tế.
3. Hệ thống vào ra đĩa
(a) Cấu trúc đĩa từ và vấn đề truy nhập:
i. Mô tả cách đĩa từ được mô hình hóa như một mảng một chiều các khối logic và cách các khối logic này được ánh xạ liên tiếp tới các sector vật lý của đĩa.
ii. Phân tích các thành phần của thời gian truy nhập đĩa (thời gian định vị và độ trễ quay) và giải thích mục tiêu của hệ điều hành trong việc tối thiểu hóa thời gian định vị.
iii. Tại sao hệ điều hành cần quản lý một hàng đợi các yêu cầu truy nhập đĩa? Khi đĩa hoặc bộ điều khiển không sẵn sàng, điều gì xảy ra với các yêu cầu truy nhập đĩa mới?
(b) Điều phối truy nhập đĩa:
i. Liệt kê các thuật toán điều phối truy nhập đĩa phổ biến.
ii. Giải thích chi tiết nguyên tắc hoạt động, ưu và nhược điểm của mỗi thuật toán sau:
A. FCFS (First Come First Served).
B. SSTF (Shortest Seek Time First).
C. SCAN (hay còn gọi là Elevator algorithm).
D. C-SCAN (Circular SCAN).
E. LOOK / C-LOOK.
iii. Bài tập ứng dụng:
A. Cho các yêu cầu truy nhập cylinder trên đĩa: 98, 183, 37, 122, 14,
124, 65, 67.
B. Đầu đọc hiện đang ở cylinder 53.
C. Tổng số cylinders của đĩa là từ 0 đến 199.


## Trang 172
<a id="p172"></a>

172 Quản lý vào ra
D. Hãy tính tổng quãng đường đầu đọc phải di chuyển (số cylinders) cho mỗi thuật toán sau và vẽ sơ đồ minh họa đường di chuyển của đầu đọc:
a. FCFS b. SSTF c. SCAN (Giả sử đầu đọc đang di chuyển về phía cylinder 0 khi bắt đầu) d. C-SCAN (Giả sử đầu đọc đang di chuyển về phía cylinder 0 khi bắt đầu) e. LOOK (Giả sử đầu đọc đang di chuyển về phía cylinder 0 khi bắt đầu) iv. Thảo luận các yếu tố mà HĐH cần xem xét khi lựa chọn một thuật toán điều phối truy nhập đĩa, bao gồm cả ảnh hưởng của phương pháp phân phối đĩa cho file.


## Trang 173
<a id="p173"></a>

Tài liệu tham khảo
[1]. A. Silberschatz, P. B. Galvin and G. Gagne (2018), Operating System con- cepts, 10th Edition. John Wiley & Sons, Inc.
[2]. A. S. Tanenbaum and A. S. Woodhull (2006), Operating Systems Design and
Implementation, 3rd Edition, Prentice Hall.
[3]. A. S. Tanenbaum and H. Bos (2014). Modern Operating Systems. 4th Edi- tion, Pearson.
[4]. William Stallings (2014), Operating Systems: Internals and Design Principles.
8th Edition, Prentice Hall.
[5]. D. M. Dhamdhere (2009), Operating Systems: A Concept-based Approach,
3th Edition, MC Graw Hill.
[6]. T. W. Doeppner, (2010), Operating Systems In Depth: Design and Program- ming, Wiley.
[7]. T. Anderson and M. Dahlin (2012). Operating Systems: Principles and Prac- tice. Recursive Books.
