# Right-Triangle CLI Calculator

A command-line Python application for calculating missing right-triangle sides, area, and perimeter using the Pythagorean theorem. Built collaboratively for introductory programming coursework with clear validation, docstrings, and doctests.

## Features
- Calculate a missing side (`base`, `height`, or `hypotenuse`) using `-1` as the placeholder for the unknown value.
- Calculate the area of a right triangle from its base and height.
- Calculate the perimeter of a right triangle from all three sides (automatically completing a single missing side when allowed).
- Validate positive side lengths, right-triangle side constraints, and menu choices with clear error messages.
- Continue across multiple calculations or exit cleanly from the interactive CLI.

## Prerequisites
- Python 3.x (tested with Python 3.10+)
- No external third-party libraries required (uses Python standard library `math`)

## How to Run
```bash
git clone https://github.com/Danndse/Whatever-Group-triangle-calculator.git
cd Whatever-Group-triangle-calculator
python main.py
```

## Usage Example
```text
=== Kalkulator Segitiga Siku-Siku ===

Pilih operasi yang diinginkan:
1. Hitung sisi (Pythagoras)
2. Hitung luas
3. Hitung keliling
Masukkan nomor operasi (1-3): 1

Format input: <alas> <tinggi> <sisi_miring> (isi -1 pada sisi yang dicari)
Contoh: 3 4 -1  atau  -1 4 5
Masukkan nilai a b c: 3 4 -1

Hasil:
Panjang sisi miring (c): 5.00000

Lanjut? Ketik 1 (Sisi), 2 (Luas), 3 (Keliling) untuk pilih operasi, atau 'n'/'exit' untuk selesai:
Pilihan Anda: n
Terima kasih! Program selesai.
```

## Project Structure
| File | Role |
| :--- | :--- |
| `main.py` | Contains geometry calculation functions, input validation, doctest examples, and the interactive CLI loop. |
| `README.md` | Provides project overview, setup instructions, usage examples, P-I-S-R-E reasoning, and team details. |

## Solution Reasoning
**Problem.** Given right-triangle side lengths (`a` for base, `b` for height, `c` for hypotenuse) with optional `-1` markers for an unknown side, compute the missing side, area, or perimeter while rejecting invalid or non-positive side values.

**Idea.** Decompose geometric formulas and validation into pure, testable functions separated from the interactive CLI prompt loop, using `-1` to represent a single unknown side and `math.sqrt` for right-triangle calculations.

**Steps.**
1. Prompt the user to choose an operation (`1` side, `2` area, `3` perimeter) and enter three space-separated values (`a b c`).
2. Validate non-unknown sides (`> 0`), enforce at most one `-1` (and exactly one `-1` for side calculation), and verify that the hypotenuse exceeds the legs when complete.
3. Compute the missing side if needed, then calculate and display the requested side, area, or perimeter.
4. Allow switching operations, repeating calculations, or exiting (`n` / `exit`).

**Reasoning.** Splitting calculations into small functions with type hints and docstrings makes each rule easy to inspect, reuse, and verify with `doctest`, while keeping `input()`/`print()` isolated in CLI helpers. Rejecting invalid inputs early prevents silent math errors such as `ValueError` inside `math.sqrt`.

**Evidence and limitations.**
| Input | Expected | Actual |
| :--- | :--- | :--- |
| `3 4 -1` (Op `1`) | `Panjang sisi miring (c): 5.00000` | `Panjang sisi miring (c): 5.00000` |
| `3 4 5` (Op `2`) | `Luas segitiga: 6.00000` | `Luas segitiga: 6.00000` |
| `3 4 5` (Op `3`) | `Keliling segitiga: 12.00000` | `Keliling segitiga: 12.00000` |
| `5 3 4` (Op `1`) | Error (hypotenuse not longest) | Error: Masukkan tepat satu nilai -1 untuk sisi yang dicari. |

Limitations: Only right triangles are supported; solving for two unknown sides at once is not supported; floating-point values are formatted to five decimal places in CLI output.

## Troubleshooting & Input Guide
| Error Message | Cause | How to Fix |
| :--- | :--- | :--- |
| `Error: Masukkan tepat 3 angka yang dipisahkan spasi.` | Fewer or more than 3 values were entered. | Enter three numbers separated by spaces (for example, `3 4 -1`). |
| `Error: Panjang sisi yang diketahui harus lebih besar dari 0.` | A known side was entered as `0` or a negative number other than `-1`. | Use positive numbers for known sides and `-1` only for the single unknown side. |
| `Error: Masukkan tepat satu nilai -1 untuk sisi yang dicari.` | Operation `1` was selected without exactly one `-1` placeholder. | Replace the single unknown side (`a`, `b`, or `c`) with `-1`. |
| `Error: Sisi miring harus lebih panjang dari sisi lainnya.` | The hypotenuse (`c`) is less than or equal to the base (`a`) or height (`b`). | Ensure the third number (`c`) is strictly larger than the other two sides. |

## Development Team
| Name | Student ID | Role | Contribution |
| :--- | :--- | :--- | :--- |
| Gabriela Jesika Rondonuwu | 260211060026 | Project Maintainer | Set up repository description/About, wrote initial unknown-side logic, and reviewed/merged Pull Requests. |
| Keane Arya Conary Rindengan | 260211060033 | Contributor | Added area and perimeter calculations and improved code formatting/presentation. |
| Ricardo T. Maturbongs | 260211060138 | Contributor | Cleaned up legacy/duplicate code and typos, and contributed to documentation via shared Maintainer device/account due to hardware issue. |
| Benjamin Russell David Tenda | 260211060139 | Contributor | Added area and perimeter calculations and improved code formatting/presentation. |
