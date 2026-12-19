# Module 3 — Loops

## Introduction

While loops, counters, break, nested loops and output formatting.

## General instructions

Complete exercises in order, preserve required filenames and directories, and verify exact output and file permissions. Original shell assignments use Bash. Peer evaluation is part of the bootcamp. Scripts must be executable; use `chmod +x filename.py` on Unix-like systems. Documentation here is for the portfolio, not the original submission workspace.

## Exercises

### Exercise 00 — Up to 25

**Requirements:** Use while to count from the input through 25 inclusive; print Error above 25.

**Solution:** [`to25.py`](ex00/to25.py)

```python
print("Enter a number less than 25")
sayi = int(input())
if sayi > 25:
    print("Error")
else:
    while sayi <= 25:
        print(f"Inside the loop, my variable is {sayi}")
        sayi = sayi + 1
```

**Expected example:**

```text
Enter a number less than 25
24
Inside the loop, my variable is 24
Inside the loop, my variable is 25
```

### Exercise 01 — Multiplication table

**Requirements:** Print products for multipliers 0 through 9.

**Solution:** [`multiplication_table.py`](ex01/multiplication_table.py)

```python
print("Enter a number")
sayi = int(input())
i = 0
while i < 10:
    print(f"{i} x {sayi} = {i * sayi}")
    i = i + 1
```

**Expected example:**

```text
Enter a number
2
0 x 2 = 0
1 x 2 = 2
2 x 2 = 4
3 x 2 = 6
4 x 2 = 8
5 x 2 = 10
6 x 2 = 12
7 x 2 = 14
8 x 2 = 16
9 x 2 = 18
```

### Exercise 02 — I got that

**Requirements:** Keep asking for input using while and break only on exact STOP.

**Solution:** [`i_got_that.py`](ex02/i_got_that.py)

```python
cevap = input("What you gotta say? : ")
while True:
    if cevap == "STOP":
        break
    cevap = input("I got that! Anything else? : ")
```

**Expected example:**

```text
What you gotta say? : Hello
I got that! Anything else? : stop
I got that! Anything else? : STOP
```

### Exercise 03 — Advanced multiplication

**Requirements:** Print tables 0 through 10 using exactly two while loops, without trailing spaces.

**Solution:** [`advanced_mult.py`](ex03/advanced_mult.py)

```python
i = 0
while i <= 10:
    print(f"Table of {i}:", end="")
    j = 0
    while j <= 10:
        print(f" {i * j}", end="")
        j = j + 1
    print()
    i = i + 1
```

**Expected example:**

```text
Table of 0: 0 0 0 0 0 0 0 0 0 0 0
Table of 1: 0 1 2 3 4 5 6 7 8 9 10
Table of 2: 0 2 4 6 8 10 12 14 16 18 20
Table of 3: 0 3 6 9 12 15 18 21 24 27 30
Table of 4: 0 4 8 12 16 20 24 28 32 36 40
Table of 5: 0 5 10 15 20 25 30 35 40 45 50
Table of 6: 0 6 12 18 24 30 36 42 48 54 60
Table of 7: 0 7 14 21 28 35 42 49 56 63 70
Table of 8: 0 8 16 24 32 40 48 56 64 72 80
Table of 9: 0 9 18 27 36 45 54 63 72 81 90
Table of 10: 0 10 20 30 40 50 60 70 80 90 100
```

## Key takeaways

While loops, counters, break, nested loops and output formatting.
