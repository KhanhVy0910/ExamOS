# Chương 5: Quản lý cấu hình phần mềm & Git

- **ID bài học**: `les-ktpm-ch05`
- **Nguồn**: `input-materials/ky-thuat-phan-mem/lecture-note/03.-Tai-Lieu-Doc-IT3180.pdf` (tr. 105–141)
- **Phương pháp trích xuất**: `direct_text`

---

## 1. Khái niệm nền tảng SCM (tr. 105–116)

- **Cấu hình phần mềm** gồm 3 nhóm: (1) chương trình (mã nguồn + thực thi), (2) tài liệu mô tả, (3) dữ liệu/nội dung.
- **SCM (Software Configuration Management)** — *IEEE 828-2012*: nguyên tắc & kỹ thuật xác định, đánh giá, kiểm soát và báo cáo sự thay đổi xuyên suốt vòng đời phần mềm.
- **Các khái niệm cốt lõi**:
  - **SCI (Software Configuration Item — Mục cấu hình PM)**: thực thể được đặt dưới sự kiểm soát cấu hình (mã nguồn, kế hoạch, tài liệu phân tích/thiết kế, test driver, hướng dẫn vận hành...). Đặt tên chuẩn: `<ProjectId>_<ItemId>_<Version>`.
  - **Baseline (Đường cơ sở / mốc giới)**: tập hợp các SCI đã được **xét duyệt và thống nhất chính thức** tại một cột mốc; sau khi lập baseline, **chỉ được thay đổi qua thủ tục kiểm soát thay đổi chính thức**.
  - **3 loại thư mục SCM (IEEE 1042-2012)**:
    1. *Programmer's Directory* (`Dynamic Library`): không gian làm việc riêng của lập trình viên.
    2. *Master Directory* (`Controlled Library`): quản lý các baseline và thay đổi được phê duyệt.
    3. *Software Repository* (`Static Library`): lưu trữ các baseline đã phát hành chính thức.
  - **Phân biệt Version — Revision — Release**:
    - *Version*: thực thể mới sau thay đổi, phản ánh chức năng khác nhau.
    - *Revision*: bản sửa đổi chỉ sửa lỗi, không đổi chức năng, tương thích ngược.
    - *Release*: bản build được phê duyệt phân phối chính thức cho khách hàng.

---

## 2. Quy trình 5 lớp SCM (tr. 116–122)

1. **Nhận dạng (*Identification*)**: đối tượng cơ bản vs đối tượng tổng hợp, quan hệ `<part-of>`.
2. **Kiểm soát thay đổi (*Change control*)**: (1) Nghiên cứu & phân tích tác động → (2) Phê chuẩn / từ chối → (3) Thực hiện lệnh thay đổi → (4) Kiểm tra → (5) Xác lập baseline mới.
3. **Kiểm soát phiên bản (*Version control*)**: kho lưu trữ, quản lý khác biệt phiên bản, công cụ `make`/`build`, theo dõi lỗi/vấn đề.
4. **Kiểm toán cấu hình (*Configuration audit*)**: bổ sung cho *technical review* — kiểm tra tuân thủ quy trình, tiêu chuẩn, dấu vết thay đổi (tác giả, ngày sửa).
5. **Báo cáo trạng thái (*Status reporting*)**.

---

## 3. Quản lý phiên bản & Git (tr. 123–141)

- **Tập trung (CVCS, vd. SVN)** vs **Phân tán (DVCS, vd. Git)**: ở DVCS mỗi lập trình viên có bản sao đầy đủ kho lưu trữ cục bộ (*clone*).
- **Thao tác cơ bản**: *check-out*, *check-in / commit*, *branch* (phân nhánh), *merge* (hợp nhất), *clone*.
- **Git**: lưu dữ liệu dưới dạng **ảnh chụp nhanh (*snapshot*)** theo thời gian; 3 vùng chính (*Working Directory* → *Staging Area* → *Repository*); lệnh hay thi: `git --version`, `git init`, `git clone`, `git add`, `git commit`, `git push`, `git pull`.
