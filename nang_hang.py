"""Danh sách chờ nâng hạng ghế của Vietnam Airlines."""

import re

TIERS = ("Bạch kim", "Vàng", "Titan", "Bạc", "Thường")
TIER_RANK = {name: k for k, name in enumerate(TIERS)}


def make_waitlist():
    """Dữ liệu mẫu theo thứ tự đăng ký chờ."""
    return [("VN1001", "An", "Bạc", 52000, "06:40"), ("VN1002", "Bình", "Vàng", 88000, "06:55"),
            ("VN1003", "Chi", "Bạch kim", 150000, "07:20"), ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
            ("VN1005", "Giang", "Titan", 61000, "06:10"), ("VN1006", "Hà", "Thường", 0, "06:05"),
            ("VN1007", "Khánh", "Vàng", 120000, "07:05")]


def check_tier(text):
    """Chuẩn hóa hạng thẻ, không phân biệt hoa thường và khoảng trắng."""
    normalized = " ".join(str(text).split()).casefold()
    for tier in TIERS:
        if " ".join(tier.split()).casefold() == normalized:
            return tier
    raise ValueError("Hạng thẻ phải là một trong: " + ", ".join(TIERS))


def add_passenger(waitlist, code, name, tier_text, points_text, time_text):
    """Kiểm tra theo thứ tự yêu cầu rồi thêm hành khách vào cuối danh sách."""
    code = str(code).strip().upper()
    if re.fullmatch(r"VN\d{4}", code) is None:
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")
    if any(row[0] == code for row in waitlist):
        raise ValueError("Hành khách đã trong danh sách chờ: " + code)

    name = str(name).strip()
    if not name:
        raise ValueError("Tên hành khách không được để trống")

    tier = check_tier(tier_text)

    points_value = str(points_text).strip()
    if re.fullmatch(r"\d+", points_value) is None:
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    points = int(points_value)
    if not 0 <= points <= 10000000:
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")

    checkin = str(time_text).strip()
    match = re.fullmatch(r"(\d{2}):(\d{2})", checkin)
    if match is None or int(match.group(1)) > 23 or int(match.group(2)) > 59:
        raise ValueError("Giờ check-in phải có dạng HH:MM")

    waitlist.append((code, name, tier, points, checkin))
    return code


def priority_list(waitlist):
    """Trả danh sách mới, sắp theo một khóa tuple và không sửa dữ liệu gốc."""
    return sorted(waitlist, key=lambda row: (
        TIER_RANK[row[2]], -row[3], row[4], row[0]
    ))


def upgrade(waitlist, seats_text):
    """Cấp ghế cho những người ưu tiên nhất và giữ nguyên thứ tự đăng ký của người còn lại."""
    if not waitlist:
        raise ValueError("Danh sách chờ đang trống")

    seats_value = str(seats_text).strip()
    if re.fullmatch(r"\d+", seats_value) is None:
        raise ValueError("Số ghế phải từ 1 đến " + str(len(waitlist)))
    seats = int(seats_value)
    if not 1 <= seats <= len(waitlist):
        raise ValueError("Số ghế phải từ 1 đến " + str(len(waitlist)))

    selected = priority_list(waitlist)[:seats]
    selected_codes = {row[0] for row in selected}
    waitlist[:] = [row for row in waitlist if row[0] not in selected_codes]
    return selected
