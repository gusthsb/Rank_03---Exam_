from py_hidenp import hidenp


def run_tests() -> None:
    cases = [
        ("abc", "a1b2c3", True, "exemplo 1"),
        ("ace", "abcde", True, "exemplo 2"),
        ("fgex.;", "tyf34gdgf;'ektufjhgdgex.;.;rtjynur6", True, "classico da 42"),
        ("abc", "2altrb53c.sse", True, "outro classico da 42"),
        ("abc", "btarc", False, "ordem errada"),
        ("Abc", "a1b2c3", False, "case-sensitive: A != a"),
        ("", "qualquer porra", True, "small vazia sempre eh True"),
        ("", "", True, "ambas vazias"),
        ("a", "", False, "big vazia e small nao vazia"),
        ("abcd", "abc", False, "small maior que big"),
        ("aaa", "aa", False, "repeticao insuficiente"),
        ("aaa", "abaca", True, "repeticao suficiente"),
        ("42", "42", True, "strings identicas"),
    ]

    failed = 0
    for small, big, expected, desc in cases:
        result = hidenp(small, big)
        if result == expected:
            print(f"[OK]   {desc}")
        else:
            print(
                f"[FAIL] {desc} | small={small!r}, big={big!r} "
                f"| esperado={expected} | veio={result}"
            )
            failed += 1

    # Stress test: 200k chars
    big = "x" * 100000 + "a" + "y" * 100000 + "b"
    assert hidenp("ab", big) is True
    assert hidenp("ba", big) is False
    print("[OK]   stress test 200k chars")

    print("-" * 40)
    if failed == 0:
        print(f"TODOS OS {len(cases) + 1} TESTES PASSARAM, DOG! LEVEL 3 JA ERA!")
    else:
        print(f"DEU MERDA EM {failed} TESTES!")


if __name__ == "__main__":
    run_tests()
