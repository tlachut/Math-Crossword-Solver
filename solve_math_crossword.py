from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import permutations
from typing import Dict, Iterable, List, Sequence, Tuple


DIGITS = tuple(range(1, 10))
VAR_ORDER = ("a", "b", "c", "d", "e", "f", "g", "h", "i")


def evaluate_precedence(values: Sequence[int]) -> Fraction:
    a, b, c, d, e, f, g, h, i = values
    return (
        Fraction(a)
        + Fraction(13 * b, c)
        + Fraction(d)
        + Fraction(12 * e)
        - Fraction(f)
        - Fraction(11)
        + Fraction(g * h, i)
        - Fraction(10)
    )


def evaluate_left_to_right(values: Sequence[int]) -> Fraction:
    a, b, c, d, e, f, g, h, i = values
    result = Fraction(a)
    result += 13
    result *= b
    result /= c
    result += d
    result += 12
    result *= e
    result -= f
    result -= 11
    result += g
    result *= h
    result /= i
    result -= 10
    return result


def format_solution(values: Sequence[int]) -> str:
    return ", ".join(f"{var}={val}" for var, val in zip(VAR_ORDER, values))


def find_scenario_1() -> List[Tuple[int, ...]]:
    solutions: List[Tuple[int, ...]] = []
    for values in permutations(DIGITS):
        if evaluate_precedence(values) == 66:
            solutions.append(tuple(values))
    return solutions


def find_scenario_2() -> List[Tuple[int, ...]]:
    bc_map: Dict[Fraction, List[Tuple[int, int]]] = defaultdict(list)
    for b in DIGITS:
        for c in DIGITS:
            bc_map[Fraction(13 * b, c)].append((b, c))

    ghi_map: Dict[Fraction, List[Tuple[int, int, int]]] = defaultdict(list)
    for g in DIGITS:
        for h in DIGITS:
            for i in DIGITS:
                ghi_map[Fraction(g * h, i)].append((g, h, i))

    adf_map: Dict[int, List[Tuple[int, int, int]]] = defaultdict(list)
    for a in DIGITS:
        for d in DIGITS:
            for f in DIGITS:
                adf_map[a + d - f].append((a, d, f))

    solutions: List[Tuple[int, ...]] = []
    for e in DIGITS:
        base = 12 * e
        for adf_sum, triples in adf_map.items():
            partial = adf_sum + base
            target = Fraction(87 - partial)
            for bc_val, bc_list in bc_map.items():
                remainder = target - bc_val
                ghi_list = ghi_map.get(remainder)
                if not ghi_list:
                    continue
                for a, d, f in triples:
                    for b, c in bc_list:
                        for g, h, i in ghi_list:
                            combo = (a, b, c, d, e, f, g, h, i)
                            if evaluate_precedence(combo) == 66:
                                solutions.append(combo)

    solutions.sort()
    # Deduplicate in case of rare duplicates.
    deduped: List[Tuple[int, ...]] = []
    prev: Tuple[int, ...] | None = None
    for combo in solutions:
        if combo != prev:
            deduped.append(combo)
            prev = combo
    return deduped


def find_scenario_3() -> List[Tuple[int, ...]]:
    solutions: List[Tuple[int, ...]] = []
    for values in permutations(DIGITS):
        if evaluate_left_to_right(values) == 66:
            solutions.append(tuple(values))
    return solutions


def find_scenario_4() -> List[Tuple[int, ...]]:
    left_map: Dict[Fraction, List[Tuple[int, int, int]]] = defaultdict(list)
    for a in DIGITS:
        for b in DIGITS:
            for c in DIGITS:
                left_map[Fraction((a + 13) * b, c)].append((a, b, c))

    right_map: Dict[Fraction, List[Tuple[int, int, int, int, int, int]]] = defaultdict(list)
    for i in DIGITS:
        for h in DIGITS:
            base = Fraction(76 * i, h)
            for g in DIGITS:
                x = base - g
                for f in DIGITS:
                    y = x + 11 + f
                    for e in DIGITS:
                        z = y / e
                        for d in DIGITS:
                            value = z - 12 - d
                            right_map[value].append((d, e, f, g, h, i))

    solutions: List[Tuple[int, ...]] = []
    for value, left_combos in left_map.items():
        right_combos = right_map.get(value)
        if not right_combos:
            continue
        for a, b, c in left_combos:
            for d, e, f, g, h, i in right_combos:
                combo = (a, b, c, d, e, f, g, h, i)
                if evaluate_left_to_right(combo) == 66:
                    solutions.append(combo)

    solutions.sort()
    deduped: List[Tuple[int, ...]] = []
    prev: Tuple[int, ...] | None = None
    for combo in solutions:
        if combo != prev:
            deduped.append(combo)
            prev = combo
    return deduped


def print_solutions(
    header: str, solutions: Sequence[Sequence[int]], show_values: bool
) -> None:
    print(f"{header}: {len(solutions)} solution(s)")
    if show_values:
        for values in solutions:
            print("  " + format_solution(values))
    print()


def main(show_values: bool = True) -> None:
    scenario1 = find_scenario_1()
    print_solutions("Scenario 1", scenario1, show_values)

    scenario2 = find_scenario_2()
    print_solutions("Scenario 2", scenario2, show_values)

    scenario3 = find_scenario_3()
    print_solutions("Scenario 3", scenario3, show_values)

    scenario4 = find_scenario_4()
    print_solutions("Scenario 4", scenario4, show_values)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Solve the math crossword puzzle under multiple scenarios."
    )
    parser.add_argument(
        "--counts-only",
        action="store_true",
        help="Display only the number of solutions per scenario.",
    )
    args = parser.parse_args()
    main(show_values=not args.counts_only)

