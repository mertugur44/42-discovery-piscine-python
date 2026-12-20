# Module 7 — Strings and arrays

## Introduction

Practice with strings and arrays.

## General instructions

Complete exercises in order, preserve required filenames and directories, and verify output and file permissions. All Python features are authorized for these exercises. Scripts must be executable on Unix-like systems (`chmod +x filename.py`). Peer evaluation is part of the bootcamp. Documentation here is for the portfolio, not the original submission workspace.

## Exercises

### Exercise 00 — parameter_matching

**Requirements:** Accept one argument and ask the user to repeat it. Print the matching or nonmatching message; otherwise print none.

**Solution:** [`parameter_matching.py`](ex00/parameter_matching.py)

```python
import sys

if len(sys.argv) != 2:
    print("none")
else:
    cevap = input("What was the parameter? ")
    if cevap == sys.argv[1]:
        print("Good job!")
    else:
        print("Nope, sorry...")
```

**Expected example:**

```text
$ python3 ex00/parameter_matching.py Hello
What was the parameter? Hello
Good job!
```

### Exercise 01 — count_it

**Requirements:** Use a for loop to print the argument count and each argument with its length; print none if there are no arguments.

**Solution:** [`count_it.py`](ex01/count_it.py)

```python
import sys

if len(sys.argv) == 1:
    print("none")
else:
    print("parameters:", len(sys.argv) - 1)
    for kelime in sys.argv[1:]:
        print(f"{kelime}: {len(kelime)}")
```

**Expected example:**

```text
$ python3 ex01/count_it.py Game of Thrones
parameters: 3
Game: 4
of: 2
Thrones: 7
```

### Exercise 02 — string_are_arrays

**Requirements:** Print one lowercase z per lowercase z in a single argument; print none for invalid argument count or no matches.

**Solution:** [`string_are_arrays.py`](ex02/string_are_arrays.py)

```python
import sys

if len(sys.argv) != 2:
    print("none")
else:
    sonuc = ""
    for harf in sys.argv[1]:
        if harf == "z":
            sonuc += harf
    if sonuc == "":
        print("none")
    else:
        print(sonuc)
```

**Expected example:**

```text
$ python3 ex02/string_are_arrays.py 'Zaz visits the zoo with Zazie'
zzz
```

### Exercise 03 — append_it

**Requirements:** Append ism to each argument unless it already ends in ism. Use find; print none when no arguments are supplied.

**Solution:** [`append_it.py`](ex03/append_it.py)

```python
import sys

if len(sys.argv) == 1:
    print("none")
else:
    for kelime in sys.argv[1:]:
        if len(kelime) < 3 or kelime.find("ism", len(kelime) - 3) == -1:
            print(kelime + "ism")
```

**Expected example:**

```text
$ python3 ex03/append_it.py parallel egoism human
parallelism
humanism
```

### Exercise 04 — free_range

**Requirements:** Accept two integers in increasing order and print an inclusive list using range. Print none for an incorrect argument count.

**Solution:** [`free_range.py`](ex04/free_range.py)

```python
import sys

if len(sys.argv) != 3:
    print("none")
else:
    baslangic = int(sys.argv[1])
    bitis = int(sys.argv[2])
    if baslangic < bitis:
        print(list(range(baslangic, bitis + 1)))
    else:
        print("none")
```

**Expected example:**

```text
$ python3 ex04/free_range.py 10 14
[10, 11, 12, 13, 14]
```
