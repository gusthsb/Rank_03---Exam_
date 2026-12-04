from py_twist_sequence import twist_sequence


def run_tests() -> None:
    cases = [
        ([1, 2, 3, 4, 5], 2, [4, 5, 1, 2, 3], "exemplo 1: rotacao simples"),
        ([1, 2, 3], 1, [3, 1, 2], "exemplo 2: rotacao de 1"),
        ([1, 2, 3, 4], 0, [1, 2, 3, 4], "exemplo 3: k == 0"),
        ([], 5, [], "lista vazia (nao pode dar ZeroDivisionError)"),
        ([42], 10, [42], "um unico elemento"),
        ([1, 2, 3, 4, 5], 5, [1, 2, 3, 4, 5], "k == len(arr): volta completa"),
        ([1, 2, 3], 10, [3, 1, 2], "k > len(arr): 10 % 3 == 1"),
        ([1, 2, 3, 4, 5], -1, [2, 3, 4, 5, 1], "k negativo: rotaciona pra esquerda"),
        ([1, 2, 3, 4, 5], 10**9 + 2, [4, 5, 1, 2, 3], "k gigantesco (1 bilhao)"),
    ]

    failed = 0
    for arr, k, expected, desc in cases:
        snapshot = list(arr)
        result = twist_sequence(arr, k)
        if result == expected and arr == snapshot and result is not arr:
            print(f"[OK]   {desc}")
        else:
            print(
                f"[FAIL] {desc} | esperado={expected} | veio={result} "
                f"| mutou={arr != snapshot}"
            )
            failed += 1

    # Stress test: 100k elementos
    big = list(range(100000))
    res_big = twist_sequence(big, 30000)
    assert res_big[0] == 70000 and res_big[-1] == 69999 and len(res_big) == 100000
    print("[OK]   stress test 100k elementos")

    print("-" * 40)
    if failed == 0:
        print(f"TODOS OS {len(cases) + 1} TESTES PASSARAM, CARALHO! LEVEL 5 AMASSADO!")
    else:
        print(f"DEU MERDA EM {failed} TESTES!")


if __name__ == "__main__":
    run_tests()
