from py_mirror_matrix import mirror_matrix


def run_tests() -> None:
    cases = [
        (
            [[1, 2, 3], [4, 5, 6]],
            [[3, 2, 1], [6, 5, 4]],
            "exemplo 1: matriz 2x3",
        ),
        (
            [[1, 2], [3, 4], [5, 6]],
            [[2, 1], [4, 3], [6, 5]],
            "exemplo 2: matriz 3x2",
        ),
        (
            [[7]],
            [[7]],
            "exemplo 3: matriz 1x1",
        ),
        (
            [],
            [],
            "matriz vazia",
        ),
        (
            [[], []],
            [[], []],
            "matriz com linhas vazias",
        ),
        (
            [[1, 2, 3, 4]],
            [[4, 3, 2, 1]],
            "uma unica linha",
        ),
        (
            [[1], [2], [3]],
            [[1], [2], [3]],
            "uma unica coluna",
        ),
        (
            [[1, 2], [3, 4, 5], []],
            [[2, 1], [5, 4, 3], []],
            "matriz irregular (linhas de tamanhos diferentes)",
        ),
        (
            [[-1, 0, 5], [99, -42]],
            [[5, 0, -1], [-42, 99]],
            "numeros negativos e zero",
        ),
    ]

    failed = 0
    for inp, expected, desc in cases:
        snapshot = [list(r) for r in inp]
        result = mirror_matrix(inp)
        mutated = inp != snapshot
        shared_ref = any(r_out is r_in for r_out, r_in in zip(result, inp))

        if result == expected and not mutated and not shared_ref:
            print(f"[OK]   {desc}")
        else:
            print(
                f"[FAIL] {desc} | esperado={expected} | veio={result} "
                f"| mutou={mutated} | compartilhou_ref={shared_ref}"
            )
            failed += 1

    print("-" * 40)
    if failed == 0:
        print(f"TODOS OS {len(cases)} TESTES PASSARAM, CARALHO! 1 LINHA E JA ERA!")
    else:
        print(f"DEU MERDA EM {failed} TESTES!")


if __name__ == "__main__":
    run_tests()
