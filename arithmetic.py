def add(left: int, right: int) -> int:
    return left + right


def subtract(left: int, right: int) -> int:
    return left - right


def multiply(left: int, right: int) -> int:
    return left * right


def clamp(value: int, low: int, high: int) -> int:
    if low > high:
        raise ValueError("low must be <= high")
    return min(max(value, low), high)


def distance(left: int, right: int) -> int:
    return abs(left - right)
