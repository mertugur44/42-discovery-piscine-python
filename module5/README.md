# Module 5 — Lists

## Introduction

Practice with lists.

## General instructions

Complete exercises in order, preserve required filenames and directories, and verify output and file permissions. All Python features are authorized for these exercises. Scripts must be executable on Unix-like systems (`chmod +x filename.py`). Peer evaluation is part of the bootcamp. Documentation here is for the portfolio, not the original submission workspace.

## Exercises

### Exercise 00 — create_list

**Requirements:** Create and print a numeric list.

**Solution:** [`create_list.py`](ex00/create_list.py)

```python
sayilar = [2, 8, 9, 48, 8, 22, -12, 2]
print(sayilar)
```

**Expected example:**

```text
$ python3 ex00/create_list.py
[2, 8, 9, 48, 8, 22, -12, 2]
```

### Exercise 01 — play_with_lists

**Requirements:** Build a second list by adding 2 to each number; print both lists with labels.

**Solution:** [`play_with_lists.py`](ex01/play_with_lists.py)

```python
sayilar = [2, 8, 9, 48, 8, 22, -12, 2]
yeni = []
for sayi in sayilar:
    yeni.append(sayi + 2)
print("Original list:", sayilar)
print("New list:", yeni)
```

**Expected example:**

```text
$ python3 ex01/play_with_lists.py
Original list: [2, 8, 9, 48, 8, 22, -12, 2]
New list: [4, 10, 11, 50, 10, 24, -10, 4]
```

### Exercise 02 — play_with_lists

**Requirements:** Add 2 only to original values greater than 5; print both lists.

**Solution:** [`play_with_lists.py`](ex02/play_with_lists.py)

```python
sayilar = [2, 8, 9, 48, 8, 22, -12, 2]
yeni = []
for sayi in sayilar:
    if sayi > 5:
        yeni.append(sayi + 2)
print(sayilar)
print(yeni)
```

**Expected example:**

```text
$ python3 ex02/play_with_lists.py
[2, 8, 9, 48, 8, 22, -12, 2]
[10, 11, 50, 10, 24]
```

### Exercise 03 — play_with_lists

**Requirements:** Repeat the previous exercise using a mandatory set to eliminate duplicates without explicitly deleting list elements.

**Solution:** [`play_with_lists.py`](ex03/play_with_lists.py)

```python
sayilar = [2, 8, 9, 48, 8, 22, -12, 2]
yeni = []
for sayi in sayilar:
    if sayi > 5:
        yeni.append(sayi + 2)
print(sayilar)
print(set(yeni))
```

**Expected example:**

```text
$ python3 ex03/play_with_lists.py
[2, 8, 9, 48, 8, 22, -12, 2]
{24, 10, 11, 50}
```

Set element order may vary.

### Exercise 04 — parameters

**Requirements:** Print the number of command-line arguments, excluding the script name.

**Solution:** [`parameters.py`](ex04/parameters.py)

```python
import sys

print(f"Number of parameters: {len(sys.argv) - 1}.")
```

**Expected example:**

```text
$ python3 ex04/parameters.py hello world
Number of parameters: 2.
```
