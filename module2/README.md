# Module 2 — Conditions

## Introduction

Numeric conversion, comparisons, if/elif/else and executable scripts.

## General instructions

Complete exercises in order, preserve required filenames and directories, and verify exact output and file permissions. Original shell assignments use Bash. Peer evaluation is part of the bootcamp. Scripts must be executable; use `chmod +x filename.py` on Unix-like systems. Documentation here is for the portfolio, not the original submission workspace.

## Exercises

### Exercise 00 — Am I Null?

**Requirements:** Read a number and distinguish zero from nonzero.

**Solution:** [`iszero.py`](ex00/iszero.py)

```python
sayi = int(input())
if sayi == 0:
    print("This number is equal to zero.")
else:
    print("This number is different from zero.")
```

**Expected example:**

```text
Input 0: This number is equal to zero.
Input 42: This number is different from zero.
```

### Exercise 01 — Am I Negative?

**Requirements:** Read a number and classify its sign using the required exercise wording for zero.

**Solution:** [`isneg.py`](ex01/isneg.py)

```python
sayi = int(input())
if sayi < 0:
    print("This number is negative.")
elif sayi > 0:
    print("This number is positive.")
else:
    print("This number is both positive and negative.")
```

**Expected example:**

```text
Input -42: This number is negative.
Input 42: This number is positive.
Input 0: This number is both positive and negative.
```

### Exercise 02 — Passwords

**Requirements:** Compare input against the specified demonstration password, case sensitively.

**Solution:** [`password.py`](ex02/password.py)

```python
password = "Python is awesome"
cevap = input()
if cevap == password:
    print("ACCESS GRANTED")
else:
    print("ACCESS DENIED")
```

**Expected example:**

```text
Input 1234: ACCESS DENIED
Input Python is awesome: ACCESS GRANTED
```

### Exercise 03 — Multiplication

**Requirements:** Read two numbers, print their product and classify its sign.

**Solution:** [`mult.py`](ex03/mult.py)

```python
print("Enter the first number:")
sayi1 = int(input())
print("Enter the second number:")
sayi2 = int(input())
sonuc = sayi1 * sayi2
print(f"{sayi1} x {sayi2} = {sonuc}")
if sonuc > 0:
    print("The result is positive.")
elif sonuc < 0:
    print("The result is negative.")
else:
    print("The result is zero.")
```

**Expected example:**

```text
Enter the first number:
78
Enter the second number:
-1
78 x -1 = -78
The result is negative.
```

## Key takeaways

Numeric conversion, comparisons, if/elif/else and executable scripts.
