# Module 8 — Functions and scope

## Introduction

Practice with functions and scope.

## General instructions

Complete exercises in order, preserve required filenames and directories, and verify output and file permissions. All Python features are authorized. On Unix-like systems, use `chmod +x filename.py` if needed. Documentation is for the learning archive, not the original submission workspace.

## Exercises

### Exercise 00 — hello_all

**Requirements:** Define and call hello() to print a greeting.

**Solution:** [`hello_all.py`](ex00/hello_all.py)

```python
def hello():
    print("Hello, everyone!")

hello()
```

**Expected example:**

```text
$ python3 ex00/hello_all.py
Hello, everyone!
```

### Exercise 01 — upcase_it

**Requirements:** Return the uppercase version of a string from upcase_it(); print a sample result.

**Solution:** [`upcase_it.py`](ex01/upcase_it.py)

```python
def upcase_it(text):
    return text.upper()

print(upcase_it("hello"))
```

**Expected example:**

```text
$ python3 ex01/upcase_it.py
HELLO
```

### Exercise 02 — downcase_all

**Requirements:** Return lowercase text from downcase_it(); print each command-line argument in lowercase, or none if absent.

**Solution:** [`downcase_all.py`](ex02/downcase_all.py)

```python
import sys

def downcase_it(text):
    return text.lower()

if len(sys.argv) == 1:
    print("none")
else:
    for text in sys.argv[1:]:
        print(downcase_it(text))
```

**Expected example:**

```text
$ python3 ex02/downcase_all.py 'HELLO WORLD' PYTHON
hello world
python
```

### Exercise 03 — greetings_for_all

**Requirements:** Define greetings() with a default name; reject non-string arguments and print the specified greeting.

**Solution:** [`greetings_for_all.py`](ex03/greetings_for_all.py)

```python
def greetings(name="noble stranger"):
    if isinstance(name, str):
        print(f"Hello, {name}.")
    else:
        print("Error! It was not a name.")

greetings("Alexandra")
greetings("Wil")
greetings()
greetings(42)
```

**Expected example:**

```text
$ python3 ex03/greetings_for_all.py
Hello, Alexandra.
Hello, Wil.
Hello, noble stranger.
Error! It was not a name.
```

### Exercise 04 — functions_everywhere

**Requirements:** Use shrink() for strings longer than eight characters and enlarge() to pad shorter strings with Z. Print eight-character strings unchanged, or none without arguments.

**Solution:** [`functions_everywhere.py`](ex04/functions_everywhere.py)

```python
import sys

def shrink(text):
    print(text[:8])

def enlarge(text):
    while len(text) < 8:
        text += "Z"
    print(text)

if len(sys.argv) == 1:
    print("none")
else:
    for text in sys.argv[1:]:
        if len(text) > 8:
            shrink(text)
        elif len(text) < 8:
            enlarge(text)
        else:
            print(text)
```

**Expected example:**

```text
$ python3 ex04/functions_everywhere.py lol physically backpack
lolZZZZZ
physical
backpack
```

### Exercise 05 — scope_that

**Requirements:** Define add_one() and demonstrate that incrementing its local integer parameter does not change the original variable.

**Solution:** [`scope_that.py`](ex05/scope_that.py)

```python
def add_one(number):
    number += 1

number = 42
print(number)
add_one(number)
print(number)
```

**Expected example:**

```text
$ python3 ex05/scope_that.py
42
42
```
