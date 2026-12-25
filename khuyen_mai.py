"""Bảng giá khuyến mãi cuối tuần của Co.opmart: xếp giá tăng dần bằng Merge sort tự viết trên list mới."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên sản phẩm, giá khuyến mãi đồng) theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 5000000; sai thì ValueError."""
    mes = "Giá phải là số nguyên từ 1000 đến 5000000"
    try:
        price = int(text)
    except (ValueError, TypeError):
        raise ValueError(mes)
    if not 1000 <= price <= 5000000:
        raise ValueError(mes)
    return price


def find_index(items, name):
    """Vị trí sản phẩm có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    find = name.strip().casefold()
    for i, (items_name, _) in enumerate(items):
        if items_name.casefold() == find:
            return i
    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối; trả tên đã bỏ khoảng trắng."""
    name = name.strip()
    if not name:
        raise ValueError("Tên sản phẩm không được để trống")
    if find_index(items, name) != -1:
        raise ValueError(f"Sản phẩm đã có: {name}")
    items.append((name, check_price(price_text)))
    return name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm đã có; trả (tên, giá cũ, giá mới)."""
    i = find_index(items, name)
    if i == -1:
        raise ValueError(f"Không có sản phẩm {name.strip()}")
    new_price = check_price(price_text)
    stored_name, old_price = items[i]
    items[i] = (stored_name, new_price)
    return stored_name, old_price, new_price


def comes_first(x, y):
    """True nếu x đứng trước hoặc ngang y: giá nhỏ hơn, cùng giá thì tên nhỏ hơn hoặc bằng."""
    return (x[1], x[0]) <= (y[1], y[0])


def merge_sort_items(items):
    """List MỚI xếp giá tăng dần, cùng giá theo tên; Merge sort tự viết (cắt tại len // 2); không sửa items."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort_items(items[:mid])
    right = merge_sort_items(items[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if comes_first(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def cheapest(items, k_text):
    """k sản phẩm rẻ nhất (k từ 1 đến số sản phẩm), theo thứ tự tăng dần."""
    message = f"Số sản phẩm phải từ 1 đến {len(items)}"
    try:
        k = int(k_text)
    except (ValueError, TypeError):
        raise ValueError(message)
    if not 1 <= k <= len(items):
        raise ValueError(message)
    return merge_sort_items(items)[:k]