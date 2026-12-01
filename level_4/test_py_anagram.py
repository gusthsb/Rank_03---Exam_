from py_anagram import anagram


def run_tests() -> None:
    cases = [
        ("listen", "silent", True, "exemplo 1: anagrama basico"),
        ("Triangle", "Integral", True, "exemplo 2: ignorar maiusculas/minusculas"),
        ("astronomer", "moon starer", True, "ignorar espacos no meio"),
        ("a  b", "b a", True, "multiplos espacos"),
        ("   Dormitory", "Dirty room   ", True, "espacos nas pontas + case"),
        ("aab", "abb", False, "armadilha do set(): mesmas letras, quantidades diferentes"),
        ("ab", "abc", False, "tamanhos diferentes"),
        ("hello", "world", False, "letras completamente diferentes"),
        ("", "", True, "duas strings vazias"),
        ("", "   ", True, "vazia vs so espacos"),
        ("a", "A", True, "um unico caractere com case diferente"),
        ("a", "b", False, "um unico caractere diferente"),
    ]

    failed = 0
    for s1, s2, expected, desc in cases:
        result = anagram(s1, s2)
        if result == expected:
            print(f"[OK]   {desc}")
        else:
            print(
                f"[FAIL] {desc} | s1={s1!r}, s2={s2!r} "
                f"| esperado={expected} | veio={result}"
            )
            failed += 1

    # Stress test: 200k chars
    big1 = "abcde " * 40000
    big2 = "EDCBA" * 40000
    assert anagram(big1, big2) is True
    print("[OK]   stress test 200k chars")

    print("-" * 40)
    if failed == 0:
        print(f"TODOS OS {len(cases) + 1} TESTES PASSARAM, CARALHO! ANAGRAM NO BOLSO!")
    else:
        print(f"DEU MERDA EM {failed} TESTES!")


if __name__ == "__main__":
    run_tests()
