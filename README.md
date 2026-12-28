# Mini NPU Simulator

A menu-driven Python CLI program that works like a tiny NPU. It reads a 3×3 array of 0s and 1s
and uses MAC (Multiply–Accumulate) operations to decide whether the array forms an **X** or a **+** shape.

## How to run

Requirements: Python 3.10 or later. Only the standard library (`json`, `os`) is used.

```
python npu_sim.py
```

## Menu

```
=== Mini NPU Simulator ===
[Select Mode]
1. User input (3x3)
2. Analyze data.json
0. Exit
Select:
```

| Choice | What it does |
|---|---|
| 1 | Reads a 3×3 array row by row, prints the MAC scores and the result, and saves the array to `data.json` if you answer `y` |
| 2 | Classifies every array in `data.json`, prints the results, and saves them to `result.json` |
| 0 | Prints "Exiting the program." and ends |
| other | Prints "Please choose 0, 1, or 2." and shows the menu again |

## How it works (MAC)

The input is compared with two templates (1 = filled cell, 0 = empty cell):

```
X template      + template
1 0 1           0 1 0
0 1 0           1 1 1
1 0 1           0 1 0
```

For each template, the program multiplies the values at the same position and adds all
9 products together (nested `for` loops, no `sum()`):

```
score = Σ input[i][j] × template[i][j]   (i = 0..2, j = 0..2)
```

The template with the higher score is the result. If both scores are equal, the result is **UNKNOWN**.
Arrays in `data.json` that are not 3×3 or contain values other than 0 and 1 are reported as **INVALID**,
and the program keeps processing the rest.

## Sample runs

Mode 1 (an invalid row is asked for again):

```
Select: 1
Enter the 3x3 array, 3 values per row (0 or 1, separated by spaces)
Row 1: 1 0 1
Row 2: 0 1
  Invalid input: Enter exactly 3 numbers. Please try again.
Row 2: 0 1 0
Row 3: 1 0 1
[MAC score] X=5, +=1
[Result] X
Save to data.json? (y/n): y
Name to save (id): my_x
Saved to data.json. (7 total)
```

Mode 2:

```
Select: 2
[Analyze data.json] 8 arrays
p1: X (X=5, +=1)
p2: + (X=1, +=5)
p3: X (X=4, +=1)
p4: + (X=2, +=5)
p5: UNKNOWN (X=5, +=5)
p6: INVALID (Not a 3x3 array)
my_x: X (X=5, +=1)
my_plus: + (X=1, +=5)
Results saved to result.json.
```

## Why is the result UNKNOWN?

Both templates have exactly five filled cells. When all 9 cells of the input are 1, every filled cell of
the X template and every filled cell of the + template is matched, so both MAC scores are 5.
Because the scores are equal, the program cannot prefer one shape over the other and reports UNKNOWN.
The same happens for other inputs that overlap both templates equally, such as an all-0 array (0 and 0)
or an array with only the center cell filled (1 and 1).

## Files

- `npu_sim.py` – the program
- `data.json` – the 6 example arrays plus 2 arrays saved with Mode 1 (`my_x`, `my_plus`)
- `result.json` – the result of analyzing `data.json` with Mode 2
- `README.md` – this file
