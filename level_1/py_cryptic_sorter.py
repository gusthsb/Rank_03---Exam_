def _get_key(s: str) -> tuple[int, str, int]:
    lower_s = s.lower()
    vowels = sum(1 for c in lower_s if c in "aeiou")
    return (len(s), lower_s, vowels)


def _merge(left: list[tuple], right: list[tuple]) -> list[tuple]:
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i][0] <= right[j][0]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def _merge_sort(items: list[tuple]) -> list[tuple]:
    if len(items) <= 1:
        return items

    mid = len(items) // 2
    left = _merge_sort(items[:mid])
    right = _merge_sort(items[mid:])
    return _merge(left, right)


def cryptic_sorter(strings: list[str]) -> list[str]:
    decorated = [(_get_key(s), s) for s in strings]
    ordered = _merge_sort(decorated)
    return [s for _, s in ordered]
