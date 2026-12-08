def cryptic_sorter(strings: list[str]) -> list[str]:
    def key(s: str) -> tuple[int, str, int]:
        low = s.lower()
        return (len(s), low, sum(1 for c in low if c in "aeiou"))

    res = list(strings)
    n = len(res)

    for i in range(n):
        for j in range(n - 1 - i):
            if key(res[j]) > key(res[j + 1]):
                res[j], res[j + 1] = res[j + 1], res[j]

    return res
