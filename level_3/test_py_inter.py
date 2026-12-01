from py_inter import inter


def run_tests() -> None:
    cases = [
        ("hello", "world", "lo", "exemplo 1"),
        ("banana", "band", "ban", "exemplo 2"),
        ("padinton", "paqefwtdjetyiytjneytjoeyjnejeyj", "padinto", "classico 42 #1"),
        ("ddf6vewg64f", "gtwthgdwthdwfteewhrtag6h4ffdhsd", "df6ewg4", "classico 42 #2"),
        ("rien", "cette phrase ne cache rien", "rien", "classico 42 #3"),
        ("", "abc", "", "s1 vazia"),
        ("abc", "", "", "s2 vazia"),
        ("", "", "", "ambas vazias"),
        ("abc", "def", "", "sem caracteres em comum"),
        ("AbC", "abc", "b", "case-sensitive"),
        ("aaaa", "aaaa", "a", "tudo repetido"),
        ("a b!a", "b !x", " b!", "espacos e simbolos"),
    ]

    failed = 0
    for s1, s2, expected, desc in cases:
        result = inter(s1, s2)
        if result == expected:
            print(f"[OK]   {desc}")
        else:
            print(
                f"[FAIL] {desc} | s1={s1!r}, s2={s2!r} "
                f"| esperado={expected!r} | veio={result!r}"
            )
            failed += 1

    # Stress test: 100k chars (mata solucao O(n*m))
    s1 = "x" * 100000 + "abc"
    s2 = "y" * 100000 + "cba"
    assert inter(s1, s2) == "abc"
    print("[OK]   stress test 100k x 100k chars")

    print("-" * 40)
    if failed == 0:
        print(f"TODOS OS {len(cases) + 1} TESTES PASSARAM, CARALHO! INTER AMASSADO!")
    else:
        print(f"DEU MERDA EM {failed} TESTES!")


if __name__ == "__main__":
    run_tests()
