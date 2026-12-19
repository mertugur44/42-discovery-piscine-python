# Module 1 — Variables

## Introduction

Assignment, string concatenation, arithmetic and interactive input.

## General instructions

Complete exercises in order, preserve required filenames and directories, and verify exact output and file permissions. Original shell assignments use Bash. Peer evaluation is part of the bootcamp. Documentation here is for the portfolio, not the original submission workspace.

## Exercises

### Exercise 00 — Displaying a name

**Requirements:** Define first_name and last_name and display both on one line.

**Solution:** [`name.py`](ex00/name.py)

```python
first_name = "Mert"
last_name = "Uğur"
print(first_name, last_name)
```

**Expected example:**

```text
Mert Uğur
```

### Exercise 01 — Displaying a name improved

**Requirements:** Copy the earlier script and concatenate the names into whole_name.

**Solution:** [`name.py`](ex01/name.py)

```python
first_name = "Mert"
last_name = "Uğur"
whole_name = first_name + " " + last_name
print(whole_name)
```

**Expected example:**

```text
Mert Uğur
```

### Exercise 02 — Displaying your age in 42 years

**Requirements:** Assign age plus 42 to my_age and print it.

**Solution:** [`age.py`](ex02/age.py)

```python
my_age = 24 + 42
print(my_age)
```

**Expected example:**

```text
66
```

### Exercise 03 — What is your name?

**Requirements:** Read first and last names and display a greeting.

**Solution:** [`whatsyourname.py`](ex03/whatsyourname.py)

```python
first_name = input("Hey, what's your first name? : ")
last_name = input("And your last name? : ")
print("Well, pleased to meet you, " + first_name + " " + last_name + ".")
```

**Expected example:**

```text
Hey, what's your first name? : Arthur
And your last name? : Dent
Well, pleased to meet you, Arthur Dent.
```

## Key takeaways

Assignment, string concatenation, arithmetic and interactive input.
