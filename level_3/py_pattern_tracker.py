def pattern_tracker(text: str) -> int:
    count = 0
    for i in range(len(text) - 1):
        a = text[i]
        b = text[i + 1]
        if "0" <= a <= "9" and "0" <= b <= "9" and int(b) == int(a) + 1:
            count += 1
    return count
