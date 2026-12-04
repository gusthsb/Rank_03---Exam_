def whisper_cipher(text: str, shift: int) -> str:
    shift %= 26
    result = []

    for char in text:
        if "a" <= char <= "z":
            offset = (ord(char) - ord("a") + shift) % 26
            result.append(chr(ord("a") + offset))
        elif "A" <= char <= "Z":
            offset = (ord(char) - ord("A") + shift) % 26
            result.append(chr(ord("A") + offset))
        else:
            result.append(char)

    return "".join(result)
