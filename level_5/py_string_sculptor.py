def string_sculptor(text: str) -> str:
    result = []
    to_upper = False

    for char in text:
        if char.isalpha():
            result.append(char.upper() if to_upper else char.lower())
            to_upper = not to_upper
        else:
            result.append(char)

    return "".join(result)
