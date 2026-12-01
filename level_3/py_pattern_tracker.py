def pattern_tracker(text: str) -> int:
    count = 0
    prev = ""
    for char in text:
        if prev != "" and (prev + char) in "0123456789":
            count += 1
        prev = char
    return count
