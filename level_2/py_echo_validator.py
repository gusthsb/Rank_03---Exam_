def echo_validator(text: str) -> bool:
    cleaned = [c.lower() for c in text if c.isalpha()]
    return cleaned == cleaned[::-1]
