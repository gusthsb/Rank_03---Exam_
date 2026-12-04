def twist_sequence(arr: list[int], k: int) -> list[int]:
    if not arr:
        return []

    k %= len(arr)
    split = len(arr) - k
    return arr[split:] + arr[:split]
