# Module 4 — Simple Objects

## Introduction

String methods, numeric conversions, arithmetic and rounding.

## General instructions

Complete exercises in order, preserve required filenames and directories, and verify output and file permissions. All Python features are authorized for these exercises. Scripts must be executable on Unix-like systems (`chmod +x filename.py`). Peer evaluation is part of the bootcamp. Documentation here is for the portfolio, not the original submission workspace.

## Exercises

### Exercise 00 — UPCASE_IT

**Requirements:** Read a word and display it in uppercase.

**Solution:** [`upcase_it.py`](ex00/upcase_it.py)

```python
metin = input("Give me a word: ")
print(metin.upper())
```

**Expected example:**

```text
Give me a word: banana
BANANA
```

### Exercise 01 — Age

**Requirements:** Read an integer age and display the current age and ages in 10, 20 and 30 years.

**Solution:** [`age.py`](ex01/age.py)

```python
yas = int(input("Please tell me your age: "))
print(f"You are currently {yas} years old.")
for yil in [10, 20, 30]:
    print(f"In {yil} years, you'll be {yas + yil} years old.")
```

**Expected example:**

```text
Please tell me your age: 15
You are currently 15 years old.
In 10 years, you'll be 25 years old.
In 20 years, you'll be 35 years old.
In 30 years, you'll be 45 years old.
```

### Exercise 02 — Calculator

**Requirements:** Read two numbers and show addition, subtraction, division and multiplication. Handle a zero divisor.

**Solution:** [`calculator.py`](ex02/calculator.py)

```python
sayi1 = int(input("Give me the first number: "))
sayi2 = int(input("Give me the second number: "))
print("Thank you!")
print(f"{sayi1} + {sayi2} = {sayi1 + sayi2}")
print(f"{sayi1} - {sayi2} = {sayi1 - sayi2}")
if sayi2 == 0:
    print("Cannot divide by zero.")
else:
    sonuc = sayi1 / sayi2
    if sonuc == int(sonuc):
        sonuc = int(sonuc)
    print(f"{sayi1} / {sayi2} = {sonuc}")
print(f"{sayi1} * {sayi2} = {sayi1 * sayi2}")
```

**Expected example:**

```text
Give me the first number: 10
Give me the second number: 2
Thank you!
10 + 2 = 12
10 - 2 = 8
10 / 2 = 5
10 * 2 = 20
```

### Exercise 03 — Decimal

**Requirements:** Determine whether the numeric value has a fractional part; 42.00 counts as an integer.

**Solution:** [`float.py`](ex03/float.py)

```python
sayi = float(input("Give me a number: "))
if sayi == int(sayi):
    print("This number is an integer.")
else:
    print("This number is a decimal.")
```

**Expected example:**

```text
Give me a number: 42.42
This number is a decimal.
```

### Exercise 04 — I Don’t Like Commas

**Requirements:** Round a number upward to the nearest integer (ceiling).

**Solution:** [`round_up.py`](ex04/round_up.py)

```python
import math

sayi = float(input("Give me a number: "))
print(math.ceil(sayi))
```

**Expected example:**

```text
Give me a number: 41.42
42
```

### Exercise 05 — Uppercase and Lowercase

**Requirements:** Swap uppercase and lowercase letters, preserving other characters.

**Solution:** [`up_low.py`](ex05/up_low.py)

```python
metin = input()
print(metin.swapcase())
```

**Expected example:**

```text
Hello World
hELLO wORLD
```
