# Phân tích và thiết kế: bảng giá khuyến mãi Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng giá | Không | Các dòng stt. tên - giá đ, giá tăng dần, cùng giá theo tên | Không |
| 2. Thêm sản phẩm | tên (str), giá (str, đổi sang int) | Đã thêm <tên> | Lỗi: Tên sản phẩm không được để trống; Lỗi: Sản phẩm đã có: <tên>; Lỗi: Giá phải là số nguyên từ 1000 đến 5000000 |
| 3. Đổi giá | tên (str), giá mới (str, đổi sang int) | Đã đổi giá <tên>: <giá cũ> -> <giá mới>` | Lỗi: Không có sản phẩm <tên>; Lỗi: Giá phải là số nguyên từ 1000 đến 5000000 |
| 4. Xem k sản phẩm rẻ nhất | k (str, đổi sang int) | k dòng rẻ nhất | Lỗi: Số sản phẩm phải từ 1 đến <n> |
| 5. Thoát | Không | Đang có <n> sản phẩm. Tạm biệt! | Không |
| Chọn menu | lựa chọn (str) | Chạy chức năng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

- Tạo dữ liệu mẫu bằng make_items().
- In menu và đọc lựa chọn.
- Gọi hàm nghiệp vụ trong khuyen_mai.py; main.py lo việc nhập và in.
- Nếu hàm ném ValueError, in Lỗi: <thông báo> rồi quay lại menu.
- Chọn 5 thì in số sản phẩm và thoát vòng lặp.

## 3. Merge sort: giải thuật, lưu đồ, cây chia trên 6 sản phẩm

- Nếu danh sách có tối đa 1 phần tử, trả về bản sao của nó.
- Cắt tại len // 2.
- Gọi đệ quy để sắp xếp nửa trái và nửa phải.
- Trộn: so hai phần tử đầu, lấy phần tử đứng trước (giá nhỏ hơn, cùng giá thì tên nhỏ hơn).
- Nối phần còn lại vào kết quả.

## 4. Ba câu hỏi kiểm tra đệ quy

- Trường hợp cơ sở có đúng không?
- Mỗi lần gọi có tiến về trường hợp cơ sở không?
- Nếu lời gọi con đúng thì kết quả có đúng không?

## 5. Big-O và so sánh với Selection sort

| Tiêu chí | Merge sort | Selection sort |
|---|---|---|
| Thời gian (tốt nhất, trung bình, xấu nhất) | O(n log n) | O(n²) |
| Bộ nhớ phụ | O(n) | O(1) nếu sắp tại chỗ; O(n) nếu phải giữ list gốc |
| Ổn định | Có (cách cài đặt này) | Không (dạng đổi chỗ) |
 
- Merge sort có khoảng log₂n tầng, mỗi tầng tốn O(n).
- Selection sort luôn so sánh n(n-1)/2 lần: với 6 sản phẩm là 15 lần, với 50.000 sản phẩm là 1.249.975.000 lần. Merge sort với 50.000 sản phẩm cần chưa tới 800.000 lần.
- Đo thử trên 10.000 sản phẩm: Merge sort khoảng 0,03 giây, Selection sort khoảng 6 giây (thời gian tùy máy).
- cheapest sắp cả danh sách rồi lấy k phần tử nên là O(n log n).
- find_index duyệt tuần tự nên là O(n).
