# Math Crossword Solver

This project explores the infamous arithmetic puzzle featured in Wrath of Math's video [“Is this the WORST Math Homework Ever?”](https://www.youtube.com/watch?v=1aywN5eFOys). The repository documents a brute-force investigation of the equation discussed in the video and catalogs how many assignments of the digits 1–9 satisfy the expression under several rule sets.![Worksheet still](image/transcript/1761844358379.png)

## Equation

The puzzle asks us to place the digits 1–9 into the variables of the following expression:

```
a + 13 * b / c + d + 12 * e - f - 11 + g * h / i - 10 = 66
```

Depending on the interpretation of the puzzle, the arithmetic may respect the usual order of operations (PEMDAS/BODMAS) or may be performed strictly from left to right. Likewise, some readings require the digits to be unique, while others allow repetition. This project evaluates all four common interpretations.

## Repository Contents

- `solve_math_crossword.py` – Generates every valid assignment for the four scenarios, using exact rational arithmetic to avoid rounding errors. A `--counts-only` flag is available when you need only the number of solutions.
- `image/transcript/` – Image assets captured from the video.

## Running the Solver

Requirements: Python 3.9+ (tested with the system Python on macOS 14).

Run the solver with:

```
python3 solve_math_crossword.py
```

This prints every solution for each scenario alongside summary counts. Because some scenarios produce hundreds of thousands of solutions, you can suppress the detailed listings with:

```
python3 solve_math_crossword.py --counts-only
```

Redirect the output to a file if you want to archive all solutions for later analysis.

## Scenario Summary

All counts and examples below were generated directly by `solve_math_crossword.py`.

### Scenario 1 – Order of Operations, Unique Digits

- **Solutions:** 136
- **Example assignments:**
  - `a=1, b=2, c=6, d=4, e=7, f=8, g=3, h=5, i=9`
  - `a=1, b=3, c=2, d=4, e=5, f=8, g=7, h=9, i=6`
  - `a=9, b=6, c=3, d=8, e=4, f=7, g=1, h=2, i=5`

### Scenario 2 – Order of Operations, Digits May Repeat

- **Solutions:** 453,542
- **Example assignments:**
  - `a=1, b=1, c=1, d=1, e=1, f=3, g=7, h=9, i=1`
  - `a=1, b=1, c=1, d=1, e=1, f=4, g=8, h=8, i=1`
  - `a=5, b=2, c=1, d=5, e=5, f=9, g=9, h=9, i=9`

### Scenario 3 – Left-to-Right Evaluation, Unique Digits

- **Solutions:** 152
- **Example assignments:**
  - `a=1, b=2, c=4, d=7, e=5, f=8, g=3, h=6, i=9`
  - `a=1, b=2, c=7, d=5, e=3, f=4, g=9, h=8, i=6`
  - `a=2, b=1, c=3, d=8, e=7, f=9, g=4, h=5, i=6`

### Scenario 4 – Left-to-Right Evaluation, Digits May Repeat

- **Solutions:** 284,296
- **Example assignments:**
  - `a=1, b=1, c=1, d=1, e=1, f=1, g=4, h=4, i=1`
  - `a=1, b=1, c=1, d=1, e=1, f=1, g=4, h=8, i=2`
  - `a=1, b=1, c=1, d=1, e=1, f=2, g=5, h=4, i=1`

## Inspiration and Credits

- Inspired by Wrath of Math’s deep dive into the puzzle in _Is this the WORST Math Homework Ever?_
- All solution counts and examples were computed via the accompanying Python script.

If you extend the solver, find new constraints, or spot discrepancies with the video’s analysis, contributions and issues are welcome.
