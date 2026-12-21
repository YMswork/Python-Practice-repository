# Python Practice

Python exercises ("sujets") solved as algorithm practice: number theory, string handling, arrays and a small cipher. Each file is a standalone console program (input via `input()`, output via `print()`). Variable and prompt names are in French.

## Setup

```bash
pip install -r requirements.txt
python sujets/sujet03.py
```

Python 3 and `numpy` are required (only for the exercises that use arrays).

## Index of sujets

| File | Topic | What it does |
|------|-------|--------------|
| [`sujet02.py`](sujets/sujet02.py) | Strings, vowels | Reads N strings (2 to 25 of them; capital letters and spaces only, 20 characters max each), counts the vowels (A, E, I, O, U, Y) in each, and prints the string with the most vowels (both if tied). |
| [`sujet03.py`](sujets/sujet03.py) | Harshad numbers | Reads `n` (at least 100) and `m` (greater than `n`), then prints every number from `n` up to `m - 1` that is divisible by the sum of its digits. |
| [`sujet05.py`](sujets/sujet05.py) | Oblong numbers | Reads N positive integers (2 to 10 of them) into an array and prints those that are oblong, meaning of the form `i * (i + 1)` (2, 6, 12, 20, ...). |
| [`sujet06.py`](sujets/sujet06.py) | Cipher | Encrypts a text of capital letters and spaces. The text is padded to an even length and cut into pairs; letters become numbers (A to Z = 0 to 25, space = 26) and each pair is transformed with a linear formula modulo 27 (coefficients 11, 3 and 7, 4), similar to a Hill cipher. |
| [`sujet08.py`](sujets/sujet08.py) | Digit powers | Reads a positive integer and checks whether it equals the sum of its digits each raised to the same power (tested for powers 3 to 6, like Armstrong numbers). Prints the number and the power, or says it does not qualify. |
| [`sujet08_fix.py`](sujets/sujet08_fix.py) | Digit powers (all 4-digit numbers) | Same check as `sujet08.py`, with no input: it scans every number from 1000 to 9999 and prints each one that qualifies, with its power. |
| [`sujet09.py`](sujets/sujet09.py) | Prime factors | Reads two natural numbers greater than 1 and decides whether they are "homogeneous", meaning they have exactly the same set of distinct prime factors (for example 12 and 18). |
| [`sujet10.py`](sujets/sujet10.py) | Arrays, missing numbers | Reads a strictly increasing array of N positive integers (2 to 10), then lists the integers missing between consecutive values and how many there are. |
| [`sujet11.py`](sujets/sujet11.py) | Number sequence, gcd | Starting from an integer `x` (2 to 10), builds a sequence where each term adds a gcd to the previous one, and records the gcd values in a second sequence. Stops after 30 terms or as soon as the gcd sequence is "balanced" (as many 1s as other values), then prints both sequences and whether it balanced. |
| [`sujet13.py`](sujets/sujet13.py) | Strings, "spiral" shuffle | Reads N product names (3 to 20 of them, exactly 10 capital letters each) and a position `P`. The first proposal is made of the P-th letter of every name; each following proposal rearranges the previous one by alternating letters taken from its end and its start. Prints the N proposals. |

## Notes

- The numbering follows the original exercise sheet, so some numbers (1, 4, 7, 12) are not in this repository.
- Skills practiced: loops, functions, input validation, arrays (`numpy`), string and digit manipulation, gcd and prime factorization, modular arithmetic.
