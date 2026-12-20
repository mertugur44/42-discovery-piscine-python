# Module 6 — Command-line arguments

## Introduction

Practice with command-line arguments.

## General instructions

Complete exercises in order, preserve required filenames and directories, and verify output and file permissions. All Python features are authorized for these exercises. Scripts must be executable on Unix-like systems (`chmod +x filename.py`). Peer evaluation is part of the bootcamp. Documentation here is for the portfolio, not the original submission workspace.

## Exercises

### Exercise 00 — aff_first_param

**Requirements:** Print the first argument or none if no arguments are supplied.

**Solution:** [`aff_first_param.py`](ex00/aff_first_param.py)

```python
import sys

if len(sys.argv) == 1:
    print("none")
else:
    print(sys.argv[1])
```

**Expected example:**

```text
$ python3 ex00/aff_first_param.py 'Code Ninja' 42
Code Ninja
```

### Exercise 01 — upcase_it

**Requirements:** Print a single argument in uppercase; otherwise print none.

**Solution:** [`upcase_it.py`](ex01/upcase_it.py)

```python
import sys

if len(sys.argv) != 2:
    print("none")
else:
    print(sys.argv[1].upper())
```

**Expected example:**

```text
$ python3 ex01/upcase_it.py initiation
INITIATION
```

### Exercise 02 — downcase_it

**Requirements:** Print a single argument in lowercase; otherwise print none.

**Solution:** [`downcase_it.py`](ex02/downcase_it.py)

```python
import sys

if len(sys.argv) != 2:
    print("none")
else:
    print(sys.argv[1].lower())
```

**Expected example:**

```text
$ python3 ex02/downcase_it.py FIREFLY
firefly
```

### Exercise 03 — aff_rev_params

**Requirements:** Print arguments in reverse order, one per line; print none if fewer than two.

**Solution:** [`aff_rev_params.py`](ex03/aff_rev_params.py)

```python
import sys

if len(sys.argv) < 3:
    print("none")
else:
    for i in range(len(sys.argv) - 1, 0, -1):
        print(sys.argv[i])
```

**Expected example:**

```text
$ python3 ex03/aff_rev_params.py Python piscine hello
hello
piscine
Python
```

### Exercise 04 — scan_it

**Requirements:** Count occurrences of the first argument in the second; print none for an incorrect argument count or no matches.

**Solution:** [`scan_it.py`](ex04/scan_it.py)

```python
import sys

if len(sys.argv) != 3:
    print("none")
else:
    adet = sys.argv[2].count(sys.argv[1])
    if adet == 0:
        print("none")
    else:
        print(adet)
```

**Expected example:**

```text
$ python3 ex04/scan_it.py the 'the quick brown fox jumps over the lazy dog'
2
```
