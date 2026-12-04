def whisper_cipher(text: str, shift: int) -> str:
    shift %= 26
    lower = "abcdefghijklmnopqrstuvwxyz"
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    shifted = lower[shift:] + lower[:shift] + upper[shift:] + upper[:shift]
    table = str.maketrans(lower + upper, shifted)
    return text.translate(table)
