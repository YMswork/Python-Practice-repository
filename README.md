# Python Problem Solving

A selection of my Python work on algorithmic problem solving. Each *sujet* (French for "problem statement") is a standalone console program: it reads its input, validates it, and solves one specific problem using core Python, plus NumPy arrays where a fixed-size table is needed.

## What this shows

- **Decomposition:** every program is split into small functions (input, validation, computation, display) with a clear main section.
- **Robust input:** values are re-requested until they meet the constraints of the problem (ranges, lengths, allowed characters).
- **Number theory:** gcd, prime factorization, digit manipulation, special families of numbers, modular arithmetic.
- **Strings and arrays:** character-level processing, searching, counting, and rearranging data.
- **Applied logic:** a small block cipher and a custom shuffle built from the problem's rules.

## Projects

| Program | Theme | What it does | Concepts |
|---------|-------|--------------|----------|
| [`sujet02.py`](sujets/sujet02.py) | Vowel count | Reads N strings (2 to 25; capital letters and spaces, 20 characters max each), counts the vowels (A, E, I, O, U, Y) in each, and prints the string with the most vowels (both if tied). | Strings, validation, maximum search |
| [`sujet03.py`](sujets/sujet03.py) | Harshad numbers | Reads `n` (at least 100) and `m` (greater than `n`), then prints every number from `n` to `m - 1` that is divisible by the sum of its digits. | Digit sums, divisibility, ranges |
| [`sujet05.py`](sujets/sujet05.py) | Oblong numbers | Reads N positive integers (2 to 10) into an array and prints those of the form `i * (i + 1)` (2, 6, 12, 20, ...). | Arrays, searching |
| [`sujet06.py`](sujets/sujet06.py) | Cipher | Encrypts a text of capital letters and spaces. The text is padded to an even length and cut into pairs; letters become numbers (A to Z = 0 to 25, space = 26), and each pair is transformed with a linear formula modulo 27 (coefficients 11, 3 and 7, 4), in the spirit of a Hill cipher. | Modular arithmetic, character codes, encryption |
| [`sujet08.py`](sujets/sujet08.py) | Digit powers | Reads a positive integer and checks whether it equals the sum of its digits each raised to the same power (powers 3 to 6 are tested, as with Armstrong numbers). Prints the number and the power, or says it does not qualify. | Digit extraction, exponentiation, loops |
| [`sujet08_fix.py`](sujets/sujet08_fix.py) | Digit powers, full scan | The same check with no input: it scans every number from 1000 to 9999 and prints each one that qualifies, with its power. | Exhaustive search |
| [`sujet09.py`](sujets/sujet09.py) | Prime factors | Reads two natural numbers greater than 1 and decides whether they are "homogeneous", meaning they share exactly the same set of distinct prime factors (for example 12 and 18). | Prime factorization, string building |
| [`sujet10.py`](sujets/sujet10.py) | Missing numbers | Reads a strictly increasing array of N positive integers (2 to 10), then lists the integers missing between consecutive values and counts them. | Arrays, ordering constraints |
| [`sujet11.py`](sujets/sujet11.py) | gcd sequence | Starting from an integer `x` (2 to 10), builds a sequence where each term adds a gcd to the previous one, and records the gcd values in a second sequence. Stops after 30 terms or as soon as that sequence is balanced (as many 1s as other values), then prints both sequences and the outcome. | gcd (Euclid), sequences, stop conditions |
| [`sujet13.py`](sujets/sujet13.py) | Spiral shuffle | Reads N product names (3 to 20, exactly 10 capital letters each) and a position `P`. The first proposal is made of the P-th letter of every name; each next proposal rearranges the previous one by alternating letters taken from its end and its start. Prints the N proposals. | Strings, indexing, custom algorithm |

## Run a program

```bash
pip install -r requirements.txt
python sujets/sujet03.py
```

Python 3 is required, plus `numpy` for the programs that use arrays.

## Notes

The sujets keep the numbering of the original problem set, so not every number is included. Prompts and variable names are in French.
