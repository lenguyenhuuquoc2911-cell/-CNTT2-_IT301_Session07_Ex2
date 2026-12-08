# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sơ đồ ghế | `choice = "1"` (`str`) | Sơ đồ ghế từng hàng A..E và dòng `Còn trống <a>/<n> ghế` | Không có |
| 2. Đặt ghế | `choice = "2"`, tên ghế (`str`, ví dụ `"a5"`, `"C5"`) | `Đã đặt ghế <GHẾ>.` (ví dụ `Đã đặt ghế A5.`) | Sai định dạng: `Lỗi: Ghế không hợp lệ`<br>Ngoài phòng: `Lỗi: Ghế ngoài phòng chiếu`<br>Đã có người đặt: `Lỗi: Ghế <GHẾ> đã có người đặt` |
| 3. Hủy ghế | `choice = "3"`, tên ghế (`str`, ví dụ `"c6"`, `"C6"`) | `Đã hủy ghế <GHẾ>.` (ví dụ `Đã hủy ghế C6.`) | Sai định dạng: `Lỗi: Ghế không hợp lệ`<br>Ngoài phòng: `Lỗi: Ghế ngoài phòng chiếu`<br>Ghế đang trống: `Lỗi: Ghế <GHẾ> chưa được đặt` |
| 4. Tìm ghế ngồi cùng nhau | `choice = "4"`, số người `k` (`str` ép sang `int` từ 1 đến 10) | `Gợi ý: <ghế đầu> đến <ghế cuối>` hoặc `Không còn đủ ghế liền nhau.` | Ngoài khoảng 1–10 hoặc không phải số nguyên: `Lỗi: Số người phải là số nguyên từ 1 đến 10` |
| 5. Thoát | `choice = "5"` (`str`) | `Chúc quý khách xem phim vui vẻ!` và kết thúc chương trình | Nhập lựa chọn menu khác 1–5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
1. Khởi tạo sơ đồ phòng mẫu hall = make_sample_hall() (5 hàng x 10 ghế, đặt sẵn BOOKED).
2. Lặp vô hạn (while True):
   2.1. Gọi show_menu() hiển thị 5 chức năng.
   2.2. Đọc lựa chọn choice từ bàn phím và loại bỏ khoảng trắng đầu/cuối.
   2.3. Nếu choice == "1":
        - In chuỗi sơ đồ từ render(hall).
        - Gọi free_count(hall) và in số ghế trống / tổng ghế.
   2.4. Nếu choice == "2":
        - Nhập tên ghế; gọi book(hall, seat_input) trong khối try...except ValueError.
        - Hợp lệ: in "Đã đặt ghế <GHẾ>."
        - Bắt ValueError: in "Lỗi: <thông báo lỗi>".
   2.5. Nếu choice == "3":
        - Nhập tên ghế; gọi cancel(hall, seat_input) trong khối try...except ValueError.
        - Hợp lệ: in "Đã hủy ghế <GHẾ>."
        - Bắt ValueError: in "Lỗi: <thông báo lỗi>".
   2.6. Nếu choice == "4":
        - Nhập chuỗi số người; kiểm tra nguyên dương trong đoạn [1, 10].
        - Nếu sai định dạng hoặc ngoài [1, 10]: in "Lỗi: Số người phải là số nguyên từ 1 đến 10".
        - Nếu hợp lệ: gọi find_block(hall, k). Có khối thì in "Gợi ý: <đầu> đến <cuối>", trả None thì in "Không còn đủ ghế liền nhau.".
   2.7. Nếu choice == "5":
        - In lời chào tạm biệt và dùng break thoát vòng lặp.
   2.8. Trường hợp khác:
        - In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."