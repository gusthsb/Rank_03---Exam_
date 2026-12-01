from py_number_base_converter import number_base_converter


def run_tests() -> None:
    cases = [
        # Exemplos do enunciado
        ("1010", 2, 10, "10", "exemplo 1: binario -> decimal"),
        ("FF", 16, 10, "255", "exemplo 2: hex -> decimal"),
        # Conversoes variadas
        ("255", 10, 16, "FF", "decimal -> hex"),
        ("ff", 16, 2, "11111111", "minuscula na entrada -> saida binaria"),
        ("Z", 36, 10, "35", "base 36 -> decimal"),
        ("35", 10, 36, "Z", "decimal -> base 36"),
        ("42", 10, 2, "101010", "42 em binario"),
        ("101010", 2, 16, "2A", "binario -> hex"),
        ("0", 10, 2, "0", "zero simples"),
        ("0000", 2, 16, "0", "varios zeros"),
        ("-0", 10, 16, "0", "zero negativo nao vira -0"),
        ("-FF", 16, 10, "-255", "numero negativo hex -> decimal"),
        ("-42", 10, 2, "-101010", "numero negativo decimal -> binario"),
        ("123", 10, 10, "123", "mesma base"),
        # Inputs invalidos -> ERROR
        ("", 10, 2, "ERROR", "string vazia"),
        ("-", 10, 2, "ERROR", "so sinal de menos"),
        ("--10", 10, 2, "ERROR", "dois sinais de menos"),
        ("102", 2, 10, "ERROR", "digito invalido pra base 2"),
        ("G", 16, 10, "ERROR", "digito G invalido pra base 16"),
        ("10", 1, 10, "ERROR", "from_base < 2"),
        ("10", 37, 10, "ERROR", "from_base > 36"),
        ("10", 10, 1, "ERROR", "to_base < 2"),
        ("10", 10, 37, "ERROR", "to_base > 36"),
        ("10", -2, 10, "ERROR", "base negativa"),
        ("1_010", 2, 10, "ERROR", "pegadinha do int(): underscore invalido"),
        (" 10 ", 2, 10, "ERROR", "pegadinha do int(): espacos invalidos"),
        ("12@3", 10, 16, "ERROR", "simbolo lixo"),
    ]

    failed = 0
    for number, fb, tb, expected, desc in cases:
        result = number_base_converter(number, fb, tb)
        if result == expected:
            print(f"[OK]   {desc}")
        else:
            print(
                f"[FAIL] {desc} | input=({number!r}, {fb}, {tb}) "
                f"| esperado={expected!r} | veio={result!r}"
            )
            failed += 1

    print("-" * 40)
    if failed == 0:
        print(f"TODOS OS {len(cases)} TESTES PASSARAM, PORRA! BASE CONVERTER ZERADO!")
    else:
        print(f"DEU MERDA EM {failed} TESTES!")


if __name__ == "__main__":
    run_tests()
