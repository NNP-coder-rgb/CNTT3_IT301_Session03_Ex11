"""Đọc số tiền người dùng nhập ở ô "Số tiền chuyển" trên ví MoMo."""


DIGITS = "0123456789"


def digits_value(digits):
    """Giá trị số nguyên của chuỗi chỉ gồm chữ số, ví dụ "2024" thành 2024; chuỗi rỗng hoặc có ký tự khác chữ số trả về None."""
    if digits == "":
        return None
    if len(digits) == 1:
        if digits in DIGITS:
            return DIGITS.index(digits)
        return None
    head_value = digits_value(digits[:-1])
    last_value = digits_value(digits[-1])
    if head_value is None or last_value is None:
        return None
    return head_value * 10 + last_value


def parse_amount(text):
    """Số tiền (số nguyên) từ chuỗi người dùng nhập, ví dụ " 1.234.567đ " thành 1234567; không hợp lệ trả về None."""
    text = text.strip()
    if text.endswith("đ"):
        text = text[:-1].rstrip()    
    if text == "":
        return None

    groups = text.split(".")
    if len(groups) == 1:               
        return digits_value(text)

    for position, group in enumerate(groups):
        if position == 0:
            right_length = 1 <= len(group) <= 3
        else:
            right_length = len(group) == 3
        if not right_length or digits_value(group) is None:
            return None
    return digits_value("".join(groups))


def total_amounts(texts):
    """Bộ (tổng các số tiền hợp lệ, số dòng không hợp lệ) của list chuỗi texts."""
    if not texts:
        return 0, 0
    total, invalid = total_amounts(texts[1:])
    value = parse_amount(texts[0])
    if value is None:
        return total, invalid + 1      
    return total + value, invalid


if __name__ == "__main__":
    for text in ("50000", "1.234.567đ", " 20.000 đ ", "0", "1.23.456", "12a", "", ".500", "1.000."):
        print(repr(text), "->", parse_amount(text))
    print("Tổng hóa đơn chia nhóm:", total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]))
