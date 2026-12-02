# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách & tổng COD | Không nhập thêm (sử dụng danh sách `orders` kiểu `list[list]`) | Từng dòng `<STT>. <Mã> \| <Người nhận> \| <Quận> \| <Tiền COD>đ` và dòng cuối `Tổng: <số đơn> đơn, thu hộ <tổng tiền>` | Nếu danh sách rỗng: `Danh sách đơn đang trống.` |
| 2. Thêm đơn mới | `code` (`str`), `name` (`str`), `district` (`str`), `cod_text` (`str` biểu diễn số nguyên không âm) | Chuẩn hóa mã in hoa, cắt khoảng trắng hai đầu, thêm cuối danh sách và in: `Đã thêm đơn <MÃ>. Hiện có <n> đơn.` | Danh sách giữ nguyên, in: `Lỗi: Mã đơn không được để trống` / `Lỗi: Mã đơn <MÃ> đã tồn tại` (kể cả gõ thường như `gh1001`) / `Lỗi: Người nhận không được để trống` / `Lỗi: Quận không được để trống` / `Lỗi: Tiền thu hộ phải là số nguyên không âm` (`-5000`, `12.5`, `abc`, rỗng) |
| 3. Tra cứu đơn theo mã | `code` (`str` - có thể chứa khoảng trắng đầu/cuối hoặc chữ thường) | Nếu có: `Tìm thấy: <Mã> \| <Người nhận> \| <Quận> \| <Tiền COD>đ (đã so sánh <k> mã).` | Mã không tồn tại: `Không tìm thấy đơn <MÃ> (đã so sánh <n> mã).`; mã rỗng/toàn khoảng trắng: `Lỗi: Mã đơn không được để trống` |
| 4. Đếm đơn theo quận | `district` (`str` - không phân biệt hoa thường, có thể dư khoảng trắng hai đầu) | `Quận <tên> có <k> đơn.` (nếu quận chưa có đơn nào thì `<k> = 0`) | Tên quận rỗng/toàn khoảng trắng: `Lỗi: Quận không được để trống` |
| Menu chính (1–5) | `choice` (`str`) | Gọi đúng chức năng 1–4; nếu nhập `5` thì in `Đã lưu ca làm việc. Tạm biệt!` và kết thúc chương trình | Nhập `abc`, `7`, `2.5`, hoặc bấm Enter rỗng: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại menu |

## 2. Luồng chương trình

```plaintext
BƯỚC 1: Khởi tạo danh sách đơn ban đầu orders = make_orders() (bản sao từ SAMPLE_ORDERS).
BƯỚC 2: Bắt đầu vòng lặp vô hạn (while True):
    2.1. Hiển thị menu chính 1..5 và đọc lựa chọn choice (cắt khoảng trắng hai đầu).
    2.2. Rẽ nhánh theo choice:
        - Nếu choice == "1":
            + Nếu orders rỗng -> in "Danh sách đơn đang trống."
            + Ngược lại -> duyệt orders in từng đơn kèm số thứ tự 1..n;
              gọi total_cod(orders) tính tổng số đơn và tổng COD rồi in dòng tổng kết.
        - Nếu choice == "2":
            + Nhập lần lượt mã đơn, người nhận, quận, tiền thu hộ.
            + Gọi add_order(orders, ...):
                * Chuẩn hóa và kiểm tra mã rỗng, kiểm tra trùng mã bằng find_order.
                * Kiểm tra tên người nhận, tên quận không rỗng.
                * Kiểm tra chuỗi tiền thu hộ là số nguyên >= 0.
                * Nếu hợp lệ: append đơn mới vào cuối orders và in thông báo thành công.
                * Nếu vi phạm (ValueError): bắt ngoại lệ và in "Lỗi: <thông báo>", không sửa orders.
        - Nếu choice == "3":
            + Nhập mã đơn, chuẩn hóa strip().upper(). Nếu rỗng -> báo lỗi.
            + Gọi find_order(orders, code): duyệt tuần tự từ đầu, tăng biến đếm mỗi lần so sánh mã;
              nếu khớp trả về ngay (order, comparison_count), hết danh sách trả về (None, n).
            + In thông tin đơn tìm thấy hoặc thông báo không tìm thấy kèm số mã đã so sánh.
        - Nếu choice == "4":
            + Nhập tên quận và strip(). Nếu rỗng -> báo lỗi.
            + Gọi count_by_district(orders, district): duyệt hết danh sách, đếm số đơn khớp quận (lower()).
            + In số lượng đơn của quận.
        - Nếu choice == "5":
            + In "Đã lưu ca làm việc. Tạm biệt!" và thoát vòng lặp (break).
        - Trường hợp khác:
            + In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." và quay lại Bước 2.1.
```

## 3. Số lần so sánh của tra cứu

Với tìm kiếm tuần tự (linear search) dừng ngay khi tìm thấy trên danh sách 5 đơn mẫu (`GH1001` .. `GH1005`) và tổng quát trên `n` đơn (`n >= 1`):

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu (`GH1001`) | 1 lần so sánh | **Tốt nhất:** 1 bước so sánh |
| Mã ở cuối (`GH1005`) | 5 lần so sánh | **Xấu nhất (có mặt):** `n` bước so sánh |
| Mã không có (`GH9999`) | 5 lần so sánh | **Xấu nhất (không có):** `n` bước so sánh |

- **Tốt nhất với `n` đơn:** `1` bước (khi đơn cần tìm nằm ngay vị trí đầu tiên `orders[0]`).
- **Xấu nhất với `n` đơn:** `n` bước (khi đơn nằm ở vị trí cuối `orders[n - 1]` hoặc mã không tồn tại trong danh sách, phải duyệt hết cả `n` phần tử).

## 4. Big-O

Gọi `n` là số đơn hiện có trong danh sách `orders`:

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| Chức năng 1: Xem danh sách & tổng tiền thu hộ (`show_orders`, `total_cod`) | $O(n)$ | Phải duyệt qua toàn bộ `n` phần tử để in từng đơn và cộng dồn tiền thu hộ. |
| Chức năng 2: Thêm đơn mới (`add_order`) | $O(n)$ | Thao tác `append` vào cuối `list` tốn $O(1)$ khấu hao, nhưng bước kiểm tra trùng mã (`find_order`) phải quét tối đa toàn bộ `n` đơn hiện có nên tổng thời gian là $O(n)$. |
| Chức năng 3: Tra cứu đơn theo mã (`find_order`) | $O(n)$ | Tìm kiếm tuần tự từ đầu danh sách: tốt nhất tốn $\Omega(1)$ khi thấy ngay ở đầu, nhưng trường hợp xấu nhất (ở cuối hoặc không có) phải so sánh đủ `n` đơn nên độ phức tạp thời gian là $O(n)$. |
| Chức năng 4: Đếm đơn theo quận (`count_by_district`) | $O(n)$ | Không thể dừng sớm vì các đơn cùng quận nằm rải rác trong danh sách, bắt buộc duyệt qua tất cả `n` đơn để đếm. |
