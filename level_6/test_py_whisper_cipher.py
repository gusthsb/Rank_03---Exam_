from py_whisper_cipher import whisper_cipher


def run_tests() -> None:
    cases = [
        ("hello", 3, "khoor", "exemplo 1: shift positivo simples"),
        ("Hello World!", 1, "Ifmmp Xpsme!", "exemplo 2: maiusculas, espaco e pontuacao"),
        ("xyz", 3, "abc", "wrap-around no final do alfabeto (minusculas)"),
        ("XYZ", 3, "ABC", "wrap-around no final do alfabeto (maiusculas)"),
        ("abc", -1, "zab", "shift negativo com wrap-around pra esquerda"),
        ("ABC", -3, "XYZ", "shift negativo maiusculas"),
        ("khoor", -3, "hello", "descriptografar voltando 3"),
        ("Hello, 42!", 0, "Hello, 42!", "shift == 0 nao muda nada"),
        ("Hello, 42!", 26, "Hello, 42!", "shift == 26 da volta completa"),
        ("hello", 29, "khoor", "shift > 26 (29 % 26 == 3)"),
        ("abc", -27, "zab", "shift negativo gigante (-27 % 26 == 25)"),
        ("", 5, "", "string vazia"),
        ("12345 !@#$%", 13, "12345 !@#$%", "so caracteres nao-alfabeticos"),
        ("NOPQRSTUVWXYZABCDEFGHIJKLM", 13, "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "ROT13 classico"),
    ]

    failed = 0
    for text, shift, expected, desc in cases:
        result = whisper_cipher(text, shift)
        if result == expected:
            print(f"[OK]   {desc}")
        else:
            print(
                f"[FAIL] {desc} | input=({text!r}, {shift}) "
                f"| esperado={expected!r} | veio={result!r}"
            )
            failed += 1

    # Stress test: 200k chars
    big = "AbCdEf! " * 25000
    res_big = whisper_cipher(big, 1)
    assert res_big[:8] == "BcDeFg! " and len(res_big) == len(big)
    print("[OK]   stress test 200k chars")

    print("-" * 40)
    if failed == 0:
        print(f"TODOS OS {len(cases) + 1} TESTES PASSARAM, CARALHO! LEVEL 6 NO BOLSO!")
    else:
        print(f"DEU MERDA EM {failed} TESTES!")


if __name__ == "__main__":
    run_tests()
