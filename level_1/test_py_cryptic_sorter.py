from py_cryptic_sorter import cryptic_sorter


def run_tests() -> None:
    cases = [
        (
            ["apple", "cat", "banana", "dog", "elephant"],
            ["cat", "dog", "apple", "banana", "elephant"],
            "exemplo do enunciado",
        ),
        (
            [],
            [],
            "lista vazia",
        ),
        (
            ["unico"],
            ["unico"],
            "apenas um elemento",
        ),
        (
            ["bbb", "aa", "c", ""],
            ["", "c", "aa", "bbb"],
            "ordenacao primaria por tamanho (com string vazia)",
        ),
        (
            ["Banana", "apple", "Cherry", "avocado"],
            ["apple", "Banana", "Cherry", "avocado"],
            "tamanho primeiro, depois ASCII case-insensitive",
        ),
        (
            ["Dog", "cat", "Bat", "ant"],
            ["ant", "Bat", "cat", "Dog"],
            "mesmo tamanho, case-insensitive",
        ),
        (
            ["Cat", "cat", "CAT", "cAt"],
            ["Cat", "cat", "CAT", "cAt"],
            "estabilidade com strings iguais (case-insensitive)",
        ),
        (
            ["b", "A", "a", "B"],
            ["A", "a", "b", "B"],
            "estabilidade misturada com ordenacao",
        ),
        (
            ["123", "abc", "!@#", "ABC"],
            ["!@#", "123", "abc", "ABC"],
            "caracteres ASCII nao-letras + estabilidade",
        ),
    ]

    failed = 0
    for inp, expected, desc in cases:
        original_copy = list(inp)
        result = cryptic_sorter(inp)
        if result == expected and inp == original_copy:
            print(f"[OK]   {desc}")
        else:
            print(
                f"[FAIL] {desc} | esperado={expected} | veio={result} "
                f"| mutou_input={inp != original_copy}"
            )
            failed += 1

    # Stress test: 20k strings (mata Bubble/Insertion Sort O(n^2))
    big = [f"word_{i % 100}" for i in range(20000, 0, -1)]
    res_big = cryptic_sorter(big)
    assert len(res_big) == len(big)
    print("[OK]   stress test 20k strings")

    print("-" * 40)
    if failed == 0:
        print(f"TODOS OS {len(cases) + 1} TESTES PASSARAM, CARALHO! MOULINETTE DE JOELHOS!")
    else:
        print(f"DEU MERDA EM {failed} TESTES!")


if __name__ == "__main__":
    run_tests()
