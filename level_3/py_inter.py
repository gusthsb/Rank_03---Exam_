def inter(s1: str, s2: str) -> str:
    in_s2 = set(s2)
    seen = set()
    result = []

    for char in s1:
        if char in in_s2 and char not in seen:
            seen.add(char)
            result.append(char)

    return "".join(result)
