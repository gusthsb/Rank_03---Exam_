from py_string_permutation_checker import string_permutation_checker


def run_tests() -> None:
    cases = [
        ("abc", "bca", True, "exemplo 1: permutacao simples"),
        ("abc", "def", False, "exemplo 2: letras diferentes"),
        ("listen", "silent", True, "exemplo 3: anagrama classico"),
        ("hello", "bello", False, "exemplo 4: uma letra diferente"),
        ("", "", True, "exemplo 5: ambas vazias"),
        ("a", "", False, "tamanhos diferentes"),
        ("aab", "abb", False, "armadilha do set(): mesmas letras mas qtd diferente"),
        ("Abc", "abc", False, "case-sensitive: A != a"),
        ("a b", "b a", True, "espacos contam como caracteres"),
        ("a b", "ab", False, "espaco extra muda o tamanho"),
        ("112233", "321321", True, "numeros repetidos"),
        ("aabbcc", "abcabc", True, "repeticoes embaralhadas"),
        ("!@#", "#@!", True, "simbolos especiais"),
    ]

    failed = 0
    for s1, s2, expected, desc in cases:
        result = string_permutation_checker(s1, s2)
        if result == expected:
            print(f"[OK]   {desc}")
        else:
            print(
                f"[FAIL] {desc} | s1={s1!r}, s2={s2!r} "
                f"| esperado={expected} | veio={result}"
            )
            failed += 1

    # Stress test: 200k chars
    big1 = "abcd" * 50000
    big2 = "dcba" * 50000
    assert string_permutation_checker(big1, big2) is True
    assert string_permutation_checker(big1, big2[:-1] + "z") is False
    print("[OK]   stress test 200k chars")

    print("-" * 40)
    if failed == 0:
        print(f"TODOS OS {len(cases) + 1} TESTES PASSARAM, PORRA! PERMUTATION CHECKER ZERADO!")
    else:
        print(f"DEU MERDA EM {failed} TESTES!")


if __name__ == "__main__":
    run_tests()
