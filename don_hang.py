"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục Giao Hàng Tiết Kiệm (GHTK).

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách đơn mẫu (sửa bản sao không làm đổi SAMPLE_ORDERS)."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Một dòng mô tả đơn: "GH1001 | Nguyễn Văn An | Cầu Giấy | 350.000đ"."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    # Đếm tổng số đơn và cộng dồn tiền thu hộ ở vị trí chỉ số 3
    order_count = len(orders)
    cod_sum = 0
    for order in orders:
        cod_sum += order[3]
    return order_count, cod_sum


def find_order(orders, code):
    """Tìm đơn theo mã (không phân biệt hoa thường, bỏ khoảng trắng hai đầu).
    Trả về bộ (đơn tìm thấy hoặc None, số lần so sánh mã)."""
    # Chuẩn hóa mã cần tìm: cắt khoảng trắng hai đầu và chuyển sang chữ in hoa
    target_code = code.strip().upper()
    comparison_count = 0

    # Tìm kiếm tuần tự từ đầu danh sách, dừng ngay khi gặp mã khớp
    for order in orders:
        comparison_count += 1
        if order[0].upper() == target_code:
            return order, comparison_count

    return None, comparison_count


def add_order(orders, code, name, district, cod_text):
    """Thêm đơn vào cuối danh sách và trả về đơn mới. Dữ liệu sai báo ValueError (danh sách giữ nguyên):
    "Mã đơn không được để trống", "Mã đơn <MÃ> đã tồn tại", "Người nhận không được để trống",
    "Quận không được để trống", "Tiền thu hộ phải là số nguyên không âm"."""
    # 1. Kiểm tra mã đơn hợp lệ và chưa trùng lặp
    clean_code = code.strip().upper()
    if not clean_code:
        raise ValueError("Mã đơn không được để trống")

    existing_order, _ = find_order(orders, clean_code)
    if existing_order is not None:
        raise ValueError(f"Mã đơn {clean_code} đã tồn tại")

    # 2. Kiểm tra tên người nhận và tên quận
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Người nhận không được để trống")

    clean_district = district.strip()
    if not clean_district:
        raise ValueError("Quận không được để trống")

    # 3. Kiểm tra tiền thu hộ phải là số nguyên không âm
    if isinstance(cod_text, bool):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    cod_str = str(cod_text).strip()
    if not cod_str or not cod_str.isascii() or not cod_str.isdigit():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    cod_amount = int(cod_str)

    # Tạo đơn mới và thêm vào cuối danh sách
    new_order = [clean_code, clean_name, clean_district, cod_amount]
    orders.append(new_order)
    return new_order


def count_by_district(orders, district):
    """Số đơn của một quận (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    # Chuẩn hóa tên quận về chữ thường để so sánh không phân biệt hoa thường
    target_district = district.strip().lower()
    matched_count = 0

    for order in orders:
        if order[2].strip().lower() == target_district:
            matched_count += 1

    return matched_count
