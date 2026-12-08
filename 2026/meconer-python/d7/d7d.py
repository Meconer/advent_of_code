from pathlib import Path

# Gör om en sträng som "10577,19828" till ett komplext tal: x + yj
to_complex = lambda coord_str: complex(*eval(coord_str))

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d7in.txt"
lines = input_file.read_text(encoding="utf-8").splitlines()


def parse_line(line: str) -> dict[str | int, complex]:
    """Tolkar en regel som en gles linjär ekvation (nyckel 0 = konstantterm)."""
    match line.split():
        # Exempel: "RMKS is at 10577,19828" -> punkt - konstant = 0
        case [point, _, _, coord]:
            return {0: to_complex(coord), point: 1}
        # Exempel: "KG is -19,-475 from QCRH" -> punkt - base_point - delta = 0
        case [point, _, delta, _, base_point]:
            return {0: to_complex(delta), point: 1, base_point: -1}
        # Exempel: "X is between RWGT and DTMV" -> 2 * mid - end_a - end_b = 0
        case [mid, _, _, end_a, _, end_b]:
            return {0: 0, mid: 2, end_a: -1, end_b: -1}
        case _:
            raise ValueError(f"Okänt radformat: {line!r}")


# Varje element i equations är en dict som mappar variabelnamn -> koefficient
equations = [parse_line(line) for line in lines if line.strip()]

# Gauss-eliminering över alla ekvationer samtidigt
for pivot_eq in equations:
    # Hitta första okända variabeln (ej konstantnyckeln 0) med koefficient != 0
    pivot_var = next(var for var, coeff in pivot_eq.items() if var != 0 and coeff != 0)
    pivot_coeff = pivot_eq[pivot_var]

    # Normera pivotraden så koefficienten framför pivot_var blir 1
    for var in pivot_eq:
        pivot_eq[var] /= pivot_coeff

    # Eliminera pivot_var ur alla övriga ekvationer
    for target_eq in equations:
        if target_eq is not pivot_eq and pivot_var in target_eq:
            factor = target_eq[pivot_var]
            for var, coeff in pivot_eq.items():
                target_eq[var] = target_eq.get(var, 0) - coeff * factor

# Skriv ut koordinaterna för sökta punkter
for target_point in ("SHOVEL", "X"):
    solved_eq = next(eq for eq in equations if eq.get(target_point))
    print(target_point, solved_eq[0])
