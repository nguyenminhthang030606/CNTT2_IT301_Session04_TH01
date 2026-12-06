
# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lịch sử | list[int] | Lịch sử, tổng điểm và hạng | Chưa có hóa đơn nào. |
| Thêm hóa đơn | Số tiền (int) | Hóa đơn vừa thêm và điểm mới | Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000 |
| Đếm hóa đơn lớn | Ngưỡng (int) | Số hóa đơn >= ngưỡng | Lỗi: Ngưỡng phải là số nguyên dương |
| Hóa đơn lớn nhất | list[int] | Giá trị hóa đơn lớn nhất | Chưa có hóa đơn nào. |
| Thoát | 5 | Cảm ơn quý khách. Hẹn gặp lại! | Không có |
| Menu | Lựa chọn 1-5 | Chạy chức năng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

 Danh sách rỗng: tổng điểm và số lượng bằng 0, lớn nhất là None.
 Một hóa đơn: tính trực tiếp trên hóa đơn đó.
 Dưới 10.000đ được 0 điểm, đúng 10.000đ được 1 điểm.
 Dữ liệu sai không làm thay đổi danh sách.

## 2. Luồng chương trình

 Khởi tạo danh sách hóa đơn.
 Hiển thị menu và nhập lựa chọn.
 Kiểm tra dữ liệu nhập.
 Thực hiện chức năng tương ứng hoặc báo lỗi.
 Quay lại menu cho đến khi chọn 5.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | List rỗng trả về 0 | Điểm phần tử đầu cộng điểm phần còn lại | List giảm dần |
| count_big | List rỗng trả về 0 | Cộng 1 nếu phần tử đầu >= ngưỡng rồi gọi đệ quy | List giảm dần |
| largest | List rỗng trả về None | So sánh phần tử đầu với kết quả đệ quy, xử lý None | List giảm dần |
Chuỗi lời gọi của total_points([45000, 120000, 59000]):
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + 12 + total_points([59000])
= 4 + 12 + 5 + total_points([])
= 4 + 12 + 5 + 0
= 21 điểm.

## 4. Hội viên có 5.000 hóa đơn
Cần 5.001 lời gọi đệ quy. Python thường giới hạn độ sâu đệ quy khoảng 1.000 nên có thể xảy ra lỗi RecursionError.
Việc cắt list bằng bills[1:] cũng tốn thêm thời gian và bộ nhớ O(n²).
Trong thực tế nên dùng vòng lặp để tránh lỗi này, nhưng bài tập yêu cầu sử dụng đệ quy.
