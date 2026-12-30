Sửa cách hiện đề bài, không đụng dữ liệu nguồn. Cách viết xem `readFixes` trong `scripts/solutions.mjs`.

## q-ktpm-exam20231gk-010

@ẩn img-ktpm-exam20231-gk-p006, img-ktpm-exam20231-gk-p007

**Tự luận, 45 phút.** In an e-commerce system of a small store, the order management process is described as follows:

- The order management process is performed by the store administrator. The administrator must log into the system to manage and process orders.
- When a customer successfully creates an order, it is added to the system. Once the order is recorded, it will have the status "RECEIVED". This status applies to orders that have been successfully paid or for which the customer has chosen the "CASH" payment method.
- Orders that have not been successfully paid, using the "MOMO" and "ZALO" payment methods, will have the status "PENDING". This status will be recorded within 24 hours. If the order is paid during this time, the payment provider (ZALO or MOMO) will send information to the system, which will automatically update the status to "RECEIVED". After 24 hours, if the status is still "PENDING", the system will automatically cancel the order and change its status to "CANCELED".
- Orders with the "RECEIVED" status will be updated by the administrator with the statuses "CONFIRMED", "PREPARED", "SHIPPED".
- When the order reaches the "SHIPPED" status, the system's delivery partner (VIETTELPOST) will take over and manage the delivery process. The final status will be "DELIVERED", confirmed by the system through the VIETTELPOST service. At this point, the order management process ends.
- Customers can cancel their orders that have just been recorded within an hour of a successful order. In this case, the order status will change to "CANCELLED", and the process will end.

Please provide the solution in the form of a UC (Use Case) diagram for the order management process.

## q-ktpm-exam20232-tl-001

@ẩn svg-ktpm-exam20232-q1-uc-inheritance

## q-ktpm-exam20232-tl-002a

@ẩn img-ktpm-exam20232-tl-01, img-ktpm-exam20232-tl-02, svg-ktpm-exam20232-q2a-uc

## q-ktpm-exam20232-tl-002b

@ẩn img-ktpm-exam20232-tl-03, svg-ktpm-exam20232-q2b-class-diagram

## q-ktpm-exam20211-023

**Câu 3 (2.0 điểm).** Dựa trên case study FastFood ở Phần 2.

Để phát triển module PlaceOrder, các class sau được xem xét trong hệ: OrderInfo, OrderItem, Pizza, Drink, User and PlaceOrderControl. Đề vẽ sẵn 6 lớp chưa có quan hệ:

| Lớp | Thuộc tính | Phương thức |
|---|---|---|
| OrderInfo | −totalBill, −date, −customerInfo, −items | |
| User | −userID, −email, −address | |
| PlaceOrderControl | −sessionInfo | +payOrder(), +updateOrder(Items) |
| OrderItem | −item : Item, −quantity : int, −price | |
| Pizza | −name : String, −description, −category : int | |
| Drink | −name : String, −description, −category : int | |

Hãy xây dựng chi tiết biểu đồ class cho module này bằng cách thêm các quan hệ giữa các class, các thuộc tính, các phương thức hoặc các class khác nếu cần thiết.

## q-ktpm-exam20191-tl-001

**Đề cuối kỳ 20191, phần tự luận của đề 1 và đề 2, 6 điểm mỗi đề.** Hai đề dùng chung mô tả sau.

Cửa hàng BKStore cần xây dựng một hệ thống bán hàng trên nền tảng Web.

- **Khách xem hàng:** truy cập xem thông tin và đặt mua trực tuyến 24/7. Mọi khách đều xem được sản phẩm, chỉ khi thanh toán mới phải đăng nhập hoặc đăng ký. Giao diện cần tương thích với nhiều kích thước màn hình, kể cả điện thoại.
- **Tìm và chọn hàng:** sản phẩm xếp theo danh mục, có hình ảnh và mô tả. Khách chọn hàng vào giỏ, tìm theo tên, chủng loại, giá thành. Có chuyển đổi hai ngôn ngữ Việt và Anh.
- **Thanh toán:** khách cung cấp họ tên, số điện thoại, địa chỉ, email để giao hàng. Có thể trả khi giao hàng hoặc trả trực tuyến. Trả trực tuyến thì cung cấp ngân hàng, số tài khoản hoặc số thẻ, tên chủ tài khoản; hệ thống kết nối với hệ thống thanh toán của ngân hàng để kiểm tra và thanh toán. Mọi thông tin khách cung cấp đều được mã hóa trước khi lưu trữ hoặc truyền tải.
- **Sau khi đặt:** nếu khách có email, hệ thống gửi thông tin đơn cùng ngày dự kiến giao. Hệ thống tích lũy điểm thưởng theo giá trị đơn hàng.
- **Bộ phận giao hàng:** xác nhận đơn; đơn được xử lý trong 1 đến 3 ngày. Kết xuất danh sách đơn theo ngày đặt, khu vực giao, loại mặt hàng, trạng thái để chia lực lượng giao. Đơn giao xong được cập nhật là hoàn tất.
- **Bộ phận bán hàng:** cuối ngày kiểm kê rồi cập nhật số lượng tồn, thêm sản phẩm mới, ẩn sản phẩm hết hàng. Cuối tháng thống kê doanh thu từng loại.
- **Quản trị:** nhân viên phải xác thực tài khoản. Bộ phận quản trị hệ thống quản lý tài khoản và cấu hình website.

### Đề 1

**a) (2 điểm)** Quản lý cửa hàng cần nhanh chóng quảng bá thông tin sản phẩm. Nhóm phát triển đề xuất một phiên bản tạm của hệ thống được cài đặt trên máy chủ thử nghiệm. Việc phát triển tiếp theo thông qua kinh nghiệm thu được từ quá trình hoạt động của phiên bản tạm và phản hồi của khách hàng, các bộ phận. Hãy phân tích ưu nhược điểm của chiến lược phát triển nói trên.

**b) (2 điểm)** Các quy tắc cơ bản trong thiết kế giao diện người dùng? Hãy thiết kế chi tiết giao diện màn hình hỗ trợ bộ phận giao hàng kết xuất danh sách đơn hàng theo các tiêu chí: trạng thái đơn hàng; loại mặt hàng; ngày đặt hàng trong một khoảng nào đó; khu vực giao hàng là các quận huyện trong thành phố.

**c) (2 điểm)** Chức năng quy đổi điểm thưởng:

- Đơn có ít hơn 3 loại sản phẩm: 1 điểm.
- Đơn có từ 3 loại sản phẩm trở lên:
  - Giá trị < 500.000đ: 2 điểm.
  - Giá trị từ 500.000đ đến dưới 1.600.000đ: 3 điểm.
  - Giá trị ≥ 1.600.000đ: 4 điểm.

Hãy áp dụng phương pháp phân lớp tương đương đưa ra các trường hợp kiểm thử tối thiểu. Phương pháp này có nhược điểm gì trong trường hợp này?

### Đề 2

**a) (2 điểm)** Phân biệt yêu cầu chức năng và phi chức năng. Xác định các tác nhân, các yêu cầu chức năng và phi chức năng của hệ thống này.

**b) (2 điểm)** Phân biệt hai giải pháp mô hình các yêu cầu: phân tích cấu trúc và phân tích hướng đối tượng. Xây dựng biểu đồ hoạt động cho chức năng thanh toán đơn hàng.

**c) (2 điểm)** Hãy áp dụng phương pháp Basis path testing đưa ra các trường hợp kiểm thử tối thiểu cho phương thức sau:

```java
int process(int n, int a) {
    int t = 0;
    if (n % 2 == 0) {
        switch (a) {
            case 4: t = 2; break;
            case 6: t = 3; break;
        }
    } else {
        for (int i = 1; i <= n; i++)
            t = t + (i % 2);
    }
    return t;
}
```

## q-ktpm-bbt-ch02-001

**Bộ bài tập chương 2: Vòng đời phần mềm.** Case study dùng chung: phần mềm **quản lý thu phí chung cư Blue Moon**.

**Bài 2.1.** Tổng hợp và phân tích dữ liệu của dự án.

**Bài 2.2.** Tổng hợp và chuẩn bị các tài liệu phân tích kỹ thuật của dự án.

**Bài 2.3.** Đề xuất quy trình, kế hoạch phát triển phần mềm phù hợp.

**Bài 2.4.** Nêu các tài liệu liên quan trong quá trình vận hành phát triển dự án.

## q-ktpm-bbt-ch03-001

**Bộ bài tập chương 3: Phương pháp Agile.** Case study dùng chung: phần mềm **quản lý thu phí chung cư Blue Moon**.

**Bài 3.1.** Lập danh sách công việc cho Product Backlog.

**Bài 3.2.** Lập danh sách công việc cho Sprint Backlog.

**Bài 3.3.** Thiết lập bảng quản lý công việc trên GitHub.

## q-ktpm-bbt-ch04-001

@ẩn img-ktpm-bbt-ch04-p023, img-ktpm-bbt-ch04-p024

**Bộ bài tập chương 4: Quản lý dự án phần mềm.** Case study dùng chung: phần mềm **quản lý thu phí chung cư Blue Moon**.

**Bài 4.1.** Khởi tạo dự án: viết tuyên ngôn dự án.

**Bài 4.2.** Lập kế hoạch dự án: cấu trúc phân cấp công việc WBS.

**Bài 4.3.** Lập kế hoạch quản lý rủi ro.

## q-ktpm-bbt-ch05-001

@ẩn img-ktpm-bbt-ch05-p030, img-ktpm-bbt-ch05-p031

**Bộ bài tập chương 5: Quản lý cấu hình phần mềm.** Case study dùng chung: phần mềm **quản lý thu phí chung cư Blue Moon**.

**Bài 5.1.** Xây dựng cấu trúc thư mục dự án.

**Bài 5.2.** Tạo lập kho lưu trữ dự án.

**Bài 5.3.** Thao tác với kho lưu trữ dự án.

## q-ktpm-bbt-ch06-001

@ẩn img-ktpm-bbt-ch06-p044, img-ktpm-bbt-ch06-p048

**Bộ bài tập chương 6: Kỹ nghệ yêu cầu phần mềm.** Case study dùng chung: phần mềm **quản lý thu phí chung cư Blue Moon**.

**Mô tả dự án:**

- Mỗi hộ gia đình có một sổ hộ khẩu với mã duy nhất, lưu họ tên chủ hộ, địa chỉ và thông tin các nhân khẩu.
- Có các hoạt động biến đổi nhân khẩu: thêm mới, thay đổi, đăng ký thường trú, tạm trú.
- Kế toán phụ trách thu phí và đóng góp. Phí vệ sinh là bắt buộc, mỗi năm thu một lần, 6.000 đồng một tháng một nhân khẩu.
- Kế toán lập danh sách hộ và số nhân khẩu, đến từng nhà thu và ghi nhận số tiền.
- Các khoản đóng góp không quy định số tiền, thu theo từng đợt vận động.
- Kế toán thống kê tổng tiền mỗi đợt, số hộ đã nộp, và xem chi tiết từng hộ.

**Bài 6.1.** Xác định các tác nhân chính và nghiệp vụ.

**Bài 6.2.** Phân rã chức năng của hệ thống cho nghiệp vụ thu phí.

**Bài 6.3.** Vẽ use case tổng quan và các use case phân rã cho nghiệp vụ quản lý thu phí và đóng góp.

**Bài 6.4.** Đặc tả chi tiết use case **Tạo khoản thu mới**.

**Bài 6.5.** Vẽ biểu đồ hoạt động cho use case Tạo khoản thu.

## q-ktpm-bbt-ch07-001

@ẩn img-ktpm-bbt-ch07-p051, img-ktpm-bbt-ch07-p052, img-ktpm-bbt-ch07-p054, img-ktpm-bbt-ch07-p058, img-ktpm-bbt-ch07-p061

**Bộ bài tập chương 7: Thiết kế phần mềm.** Case study dùng chung: phần mềm **quản lý thu phí chung cư Blue Moon**.

**Bài 7.1.** Xây dựng mô hình lớp phân tích cho ca sử dụng **Thêm khoản thu**.

**Bài 7.2.** Xây dựng mô hình lớp phân tích cho ca sử dụng **Quản lý thu phí**.

**Bài 7.3.** Thiết kế kiến trúc phần mềm.

**Bài 7.4.** Thiết kế dữ liệu.

**Bài 7.5.** Thiết kế chi tiết các lớp.

**Bài 7.6.** Thiết kế màn hình.

**Bài 7.7.** Thiết kế điều hướng.

**Bài 7.8.** Đánh giá mẫu thử.

## q-ktpm-bbt-ch08-001

**Bộ bài tập chương 8: Xây dựng phần mềm.** Case study dùng chung: phần mềm **quản lý thu phí chung cư Blue Moon**.

**Bài 8.1.** Thiết kế biểu đồ lớp chi tiết cho dự án.

**Bài 8.2.** Viết mã nguồn, xác định các code smell và tái cấu trúc.

**Bài 8.3.** Cài đặt mã nguồn tuân thủ nguyên tắc viết mã của Java.

**Bài 8.4.** Dùng Null Object thay cho đoạn mã sau:

```java
Customer c = findCustomer(...);
if (customer == null) {
    name = "occupant";
} else {
    name = customer.getName();
}
```

**Bài 8.5.** Tái cấu trúc đoạn mã sau, thay các kiểm tra điều kiện bằng đa hình:

```java
double getSpeed() {
    switch (_type) {
        case EUROPEAN:
            return getBaseSpeed();
        case AFRICAN:
            return getBaseSpeed() - getLoadFactor() * numberOfCoconuts;
        case NORWEGIAN_BLUE:
            return (_isNailed) ? 0 : getBaseSpeed(_voltage);
    }
    throw new RuntimeException("Should be unreachable");
}
```

**Bài 8.6.** Tìm hiểu công cụ hỗ trợ refactor của IDE đang dùng.

## q-ktpm-bbt-ch09-001

@ẩn img-ktpm-bbt-ch09-p095, img-ktpm-bbt-ch09-p097, img-ktpm-bbt-ch09-p102, img-ktpm-bbt-ch09-p104

**Bộ bài tập chương 9: Đảm bảo chất lượng phần mềm.** Case study dùng chung: phần mềm **quản lý thu phí chung cư Blue Moon**. Mỗi bài thiết kế ca kiểm thử bằng cả hộp trắng và hộp đen.

**Bài 9.1.** Kiểm thử chức năng **đăng nhập**. Chương trình lấy username và password từ giao diện, lấy danh sách tài khoản trong cơ sở dữ liệu rồi duyệt lần lượt. Trùng thì mở màn hình làm việc, ngược lại báo "Tài khoản hoặc mật khẩu không chính xác".

**Bài 9.2.** Kiểm thử chức năng **tạo khoản thu**. Mã khoản thu là dãy 1 đến 11 chữ số và không được trùng. Tên dài 1 đến 50 ký tự. Số tiền là số, dưới 11 chữ số. Loại khoản thu chọn từ danh sách.

**Bài 9.3.** Kiểm thử chức năng **thu phí**. Người dùng chọn khoản thu, người nộp, ngày nộp rồi nhấn thêm. Một người không nộp hai lần cho cùng một khoản. Không kiểm tra ngày.
