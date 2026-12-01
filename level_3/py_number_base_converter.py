def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    if not (2 <= from_base <= 36) or not (2 <= to_base <= 36):
        return "ERROR"
    if not isinstance(number, str) or not number:
        return "ERROR"

    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    valid_digits = digits[:from_base]

    negative = False
    if number[0] == "-":
        negative = True
        number = number[1:]
        if not number:
            return "ERROR"

    decimal = 0
    for char in number.upper():
        if char not in valid_digits:
            return "ERROR"
        decimal = decimal * from_base + valid_digits.index(char)

    if decimal == 0:
        return "0"

    result = []
    while decimal > 0:
        result.append(digits[decimal % to_base])
        decimal //= to_base

    converted = "".join(result[::-1])
    return "-" + converted if negative else converted
