from py_bracket_validator import bracket_validator


def run_tests() -> None:
    cases = [
        # Exemplos do enunciado
        ("()", True, "par simples"),
        ("()[]{}", True, "sequencia de pares"),
        # Aninhados brabos
        ("({[]})", True, "aninhado certinho"),
        ("{[()()]}", True, "aninhado com irmaos"),
        # Edge cases da Moulinette
        ("", True, "string vazia"),
        (")", False, "comeca fechando"),
        ("]()", False, "fechamento solto no comeco"),
        ("(", False, "so abre e nao fecha"),
        ("(((", False, "varios abertos sem fechar"),
        ("()[", False, "sobra aberto no final"),
        ("([)]", False, "cruzado (armadilha do contador)"),
        ("{[}", False, "fechou o par errado"),
        # Com texto aleatorio no meio
        ("a + (b * [c - {d}])", True, "com codigo/texto no meio"),
        ("hello(world]", False, "texto no meio com bracket errado"),
        ("sem nenhum bracket", True, "texto puro sem brackets"),
        # Stress test (mata solucao O(n^2) de replace)
        ("(" * 50000 + ")" * 50000, True, "stress test 100k chars"),
    ]

    failed = 0
    for s, expected, desc in cases:
        result = bracket_validator(s)
        if result == expected:
            print(f"[OK]   {desc}")
        else:
            preview = s if len(s) <= 30 else f"{s[:15]}...({len(s)} chars)"
            print(f"[FAIL] {desc} | input={preview!r} | esperado={expected} | veio={result}")
            failed += 1

    print("-" * 40)
    if failed == 0:
        print(f"TODOS OS {len(cases)} TESTES PASSARAM, PORRA! MOULINETTE CHORANDO NO BANHO!")
    else:
        print(f"DEU MERDA EM {failed}/{len(cases)} TESTES!")


if __name__ == "__main__":
    run_tests()
