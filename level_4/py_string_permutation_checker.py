def string_permutation_checker(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False

    counts: dict[str, int] = {}
    for char in s1:
        counts[char] = counts.get(char, 0) + 1

    for char in s2:
        if counts.get(char, 0) == 0:
            return False
        counts[char] -= 1

    return True
