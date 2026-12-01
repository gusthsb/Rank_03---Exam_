def anagram(s1: str, s2: str) -> bool:
    c1 = {}
    c2 = {}
    for c in s1.lower():
        if c != " ":
            c1[c] = c1.get(c, 0) + 1
    for c in s2.lower():
        if c != " ":
            c2[c] = c2.get(c, 0) + 1
    return c1 == c2
