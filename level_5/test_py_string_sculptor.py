from py_string_sculptor import string_sculptor


def run_tests() -> None:
    cases = [
        ("hello", "hElLo", "exemplo 1: palavra simples"),
        ("Hello World", "hElLo WoRlD", "exemplo 2: espaco NAO conta no indice"),
        ("HELLO WORLD", "hElLo WoRlD", "tudo maiusculo na entrada"),
        ("123!@#abc", "123!@#aBc", "lixo no comeco nao muda a primeira letra"),
        ("a1b2c3d", "a1B2c3D", "numeros intercalados nao alternam o switch"),
        ("", "", "string vazia"),
        ("12345 !@#", "12345 !@#", "nenhuma letra"),
        ("A", "a", "uma unica letra maiuscula vira minuscula"),
        ("a", "a", "uma unica letra minuscula continua minuscula"),
        ("  a  b  c  ", "  a  B  c  ", "varios espacos"),
        ("42_Exam-Rank_03!", "42_eXaM-rAnK_03!", "mistureba com simbolos e numeros"),
    ]

    failed = 0
    for text, expected, desc in cases:
        result = string_sculptor(text)
        if result == expected:
            print(f"[OK]   {desc}")
        else:
            print(
                f"[FAIL] {desc} | input={text!r} "
                f"| esperado={expected!r} | veio={result!r}"
            )
            failed += 1

    # Stress test: 200k chars
    big = "a " * 100000
    res_big = string_sculptor(big)
    assert res_big[:8] == "a A a A "
    assert len(res_big) == len(big)
    print("[OK]   stress test 200k chars")

    print("-" * 40)
    if failed == 0:
        print(f"TODOS OS {len(cases) + 1} TESTES PASSARAM, NOIA! BOB ESPONJA ATIVADO!")
    else:
        print(f"DEU MERDA EM {failed} TESTES!")


if __name__ == "__main__":
    run_tests()
