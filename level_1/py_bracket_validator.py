def bracket_validator(s: str) -> bool:
    stack = []
    pairs = {"(": ")", "[": "]", "{": "}"}

    for char in s:
        if char in pairs:
            stack.append(pairs[char])
        elif char in ")]}":
            if not stack or stack.pop() != char:
                return False

    return not stack

def ex_bracket_validator(s: str) -> bool:
    stack = []
    pairs = {"(": ")", "[": "]", "{": "}"}

    for char in s:
        if char in pairs:
            stack.append(pairs[char])
        elif char in ")]}":
            if not stack or stack.pop() != char:
                return False
    if stack:
        return False

    return True
