from py_echo_validator import echo_validator


def run_tests() -> None:
    cases = [
        ("racecar", True, "exemplo 1: palindromo simples"),
        ("A man a plan a canal Panama", True, "exemplo 2: com espacos e maiusculas"),
        ("A man, a plan, a canal: Panama!", True, "com pontuacao no meio"),
        ("race a car", False, "nao eh palindromo"),
        ("", True, "string vazia"),
        ("   ", True, "so espacos"),
        ("12345!@#$%", True, "sem nenhuma letra (so lixo/numeros)"),
        ("a", True, "uma unica letra"),
        ("  Z!! ", True, "uma letra no meio de lixo"),
        ("a1b2a", True, "armadilha do isalnum: numeros devem ser ignorados"),
        ("1a2b3", False, "numeros ignorados, mas 'ab' nao eh palindromo"),
        ("Socorram-me, subi no onibus em Marrocos!", True, "classico BR"),
        ("AbBa", True, "tamanho par com case misturado"),
        ("ab", False, "duas letras diferentes"),
    ]

    failed = 0
    for text, expected, desc in cases:
        result = echo_validator(text)
        if result == expected:
            print(f"[OK]   {desc}")
        else:
            print(f"[FAIL] {desc} | input={text!r} | esperado={expected} | veio={result}")
            failed += 1

    # Stress test: 200k chars
    big = "a" * 100000 + "123!" + "a" * 100000
    assert echo_validator(big) is True
    print("[OK]   stress test 200k chars")

    print("-" * 40)
    if failed == 0:
        print(f"TODOS OS {len(cases) + 1} TESTES PASSARAM, PORRA! LEVEL 2 COMECOU AMASSANDO!")
    else:
        print(f"DEU MERDA EM {failed} TESTES!")


if __name__ == "__main__":
    run_tests()
