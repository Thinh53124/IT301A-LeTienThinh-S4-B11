"""Đọc số tiền người dùng nhập ở ô \"Số tiền chuyển\" trên ví MoMo."""

DIGITS = "0123456789"

def digits_value(digits):
    if not digits:
        return None

    if len(digits) == 1:
        try:
            return DIGITS.index(digits)
        except ValueError:
            return None

    smaller_value = digits_value(digits[:-1])
    if smaller_value is None:
        return None

    try:
        last_digit = DIGITS.index(digits[-1])
    except ValueError:
        return None

    return smaller_value * 10 + last_digit

def parse_amount(text):
    if not isinstance(text, str):
        return None

    amount_text = text.strip()

    # Bỏ ký hiệu tiền ở cuối trước khi kiểm tra các nhóm chữ số.
    if amount_text.endswith("đ"):
        amount_text = amount_text[:-1].strip()

    if not amount_text:
        return None

    if "." not in amount_text:
        return digits_value(amount_text)

    groups = amount_text.split(".")
    if not groups or not (1 <= len(groups[0]) <= 3):
        return None

    for index, group in enumerate(groups):
        if index > 0 and len(group) != 3:
            return None
        if not group or digits_value(group) is None:
            return None

    return digits_value("".join(groups))

def total_amounts(texts):
    if not texts:
        return 0, 0

    amount = parse_amount(texts[0])
    remaining_total, remaining_invalid = total_amounts(texts[1:])

    if amount is None:
        return remaining_total, remaining_invalid + 1

    return amount + remaining_total, remaining_invalid

if __name__ == "__main__":
    for text in ("50000", "1.234.567đ", " 20.000 đ ", "0", "1.23.456", "12a", "", ".500", "1.000."):
        print(repr(text), "->", parse_amount(text))
    print("Tổng hóa đơn chia nhóm:", total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]))
