
"""Nghiệp vụ thẻ thành viên Highlands Coffee."""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    return SAMPLE_BILLS[:]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    if not bills:
        return 0

    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    if not bills:
        return 0

    if bills[0] >= threshold:
        return 1 + count_big(bills[1:], threshold)

    return count_big(bills[1:], threshold)


def largest(bills):
    if not bills:
        return None

    rest = largest(bills[1:])

    if rest is None or bills[0] > rest:
        return bills[0]

    return rest


def add_bill(bills, amount_text):
    error = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"

    try:
        amount = int(amount_text)
    except (ValueError, TypeError):
        raise ValueError(error)

    if amount < 1000 or amount > 5000000:
        raise ValueError(error)

    bills.append(amount)
    return amount


def tier(points):
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
