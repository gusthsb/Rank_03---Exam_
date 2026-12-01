from py_pattern_tracker import pattern_tracker


def run_tests() -> None:
    cases = [
        ("123", 2, "exemplo 1: pares sobrepostos 12 e 23"),
        ("12a34", 2, "exemplo 2: letra no meio quebra adjacencia"),
        ("0123456789", 9, "todos os 9 pares possiveis"),
        ("90", 0, "9 seguido de 0 NAO eh valido"),
        ("8901", 2, "89 e 01 valem, 90 no meio nao vale"),
        ("1a2b3", 0, "digitos separados por letras"),
        ("abcde", 0, "armadilha do ord(): letras consecutivas NAO valem"),
        ("321", 0, "ordem decrescente nao vale"),
        ("112233", 2, "12 e 23 no meio de repeticoes"),
        ("13579", 0, "pula de 2 em 2 nao vale"),
        ("", 0, "string vazia"),
        ("5", 0, "so um caractere"),
        ("12", 1, "um unico par valido"),
    ]

    failed = 0
    for text, expected, desc in cases:
        result = pattern_tracker(text)
        if result == expected:
            print(f"[OK]   {desc}")
        else:
            print(
                f"[FAIL] {desc} | input={text!r} "
                f"| esperado={expected} | veio={result}"
            )
            failed += 1

    # Stress test: 200k chars
    big = "12" * 100000
    assert pattern_tracker(big) == 100000
    print("[OK]   stress test 200k chars")

    print("-" * 40)
    if failed == 0:
        print(f"TODOS OS {len(cases) + 1} TESTES PASSARAM, CARALHO! PATTERN TRACKER NO BOLSO!")
    else:
        print(f"DEU MERDA EM {failed} TESTES!")


if __name__ == "__main__":
    run_tests()
