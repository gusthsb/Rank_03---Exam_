from py_shadow_merge import shadow_merge


def run_tests() -> None:
    cases = [
        ([1, 3, 5], [2, 4, 6], [1, 2, 3, 4, 5, 6], "exemplo 1: intercalado"),
        ([1, 2, 3], [4, 5, 6], [1, 2, 3, 4, 5, 6], "exemplo 2: blocos separados"),
        ([1], [2, 3, 4], [1, 2, 3, 4], "exemplo 3: tamanhos diferentes"),
        ([], [], [], "ambas vazias"),
        ([], [1, 2, 3], [1, 2, 3], "list1 vazia"),
        ([1, 2, 3], [], [1, 2, 3], "list2 vazia"),
        ([1, 2, 2, 5], [2, 3, 5], [1, 2, 2, 2, 3, 5, 5], "com valores repetidos"),
        ([-10, -5, 0], [-7, -5, 3], [-10, -7, -5, -5, 0, 3], "numeros negativos e zero"),
        ([5, 6, 7], [1, 2, 3], [1, 2, 3, 5, 6, 7], "list2 toda menor que list1"),
    ]

    failed = 0
    for l1, l2, expected, desc in cases:
        snap1, snap2 = list(l1), list(l2)
        result = shadow_merge(l1, l2)
        if result == expected and l1 == snap1 and l2 == snap2:
            print(f"[OK]   {desc}")
        else:
            print(
                f"[FAIL] {desc} | esperado={expected} | veio={result} "
                f"| mutou={l1 != snap1 or l2 != snap2}"
            )
            failed += 1

    # Stress test: 100k + 100k elementos
    big1 = list(range(0, 200000, 2))
    big2 = list(range(1, 200000, 2))
    res_big = shadow_merge(big1, big2)
    assert res_big == list(range(200000))
    print("[OK]   stress test 100k + 100k elementos")

    print("-" * 40)
    if failed == 0:
        print(f"TODOS OS {len(cases) + 1} TESTES PASSARAM, CARALHO! LEVEL 4 COMECOU NO MODO DEUS!")
    else:
        print(f"DEU MERDA EM {failed} TESTES!")


if __name__ == "__main__":
    run_tests()
