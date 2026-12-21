# Module 9 — Dictionaries

## Introduction

Practice with dictionaries.

## General instructions

Complete exercises in order, preserve required filenames and directories, and verify output and file permissions. All Python features are authorized. On Unix-like systems, use `chmod +x filename.py` if needed. Documentation is for the learning archive, not the original submission workspace.

## Exercises

### Exercise 00 — your_namebook

**Requirements:** Return a list of capitalized full names from a first-name-to-last-name dictionary using array_of_names().

**Solution:** [`your_namebook.py`](ex00/your_namebook.py)

```python
def array_of_names(persons):
    names = []
    for name in persons:
        names.append(name.capitalize() + " " + persons[name].capitalize())
    return names

persons = {"jean": "valjean", "grace": "hopper", "xavier": "niel", "fifi": "brindacier"}
print(array_of_names(persons))
```

**Expected example:**

```text
$ python3 ex00/your_namebook.py
['Jean Valjean', 'Grace Hopper', 'Xavier Niel', 'Fifi Brindacier']
```

### Exercise 01 — family_affairs

**Requirements:** Use filter() and list() in find_the_redheads() to return names whose hair color is red.

**Solution:** [`family_affairs.py`](ex01/family_affairs.py)

```python
def find_the_redheads(family):
    def is_red(name):
        return family[name] == "red"
    return list(filter(is_red, family.keys()))

family = {"florian": "red", "marie": "blond", "virginie": "brunette", "david": "red", "franck": "red"}
print(find_the_redheads(family))
```

**Expected example:**

```text
$ python3 ex01/family_affairs.py
['florian', 'david', 'franck']
```

### Exercise 02 — help_your_professor

**Requirements:** Calculate and return the arithmetic mean of scores in a dictionary using average().

**Solution:** [`help_your_professor.py`](ex02/help_your_professor.py)

```python
def average(scores):
    total = 0
    for score in scores.values():
        total += score
    return total / len(scores)

class_3B = {"marine": 18, "jean": 15, "coline": 8, "luc": 9}
class_3C = {"quentin": 17, "julie": 15, "marc": 8, "stephanie": 13}
print(f"Average for class 3B: {average(class_3B)}.")
print(f"Average for class 3C: {average(class_3C)}.")
```

**Expected example:**

```text
$ python3 ex02/help_your_professor.py
Average for class 3B: 12.5.
Average for class 3C: 13.25.
```

### Exercise 03 — persons_of_interest

**Requirements:** Sort nested dictionaries by birth year in famous_births() and print each scientist in chronological order.

**Solution:** [`persons_of_interest.py`](ex03/persons_of_interest.py)

```python
def famous_births(persons):
    def birth_year(person):
        return int(person["date_of_birth"])
    for person in sorted(persons.values(), key=birth_year):
        print(f'{person["name"]} is a great scientist born in {person["date_of_birth"]}.')

women_scientists = {
    "ada": {"name": "Ada Lovelace", "date_of_birth": "1815"},
    "cecilia": {"name": "Cecila Payne", "date_of_birth": "1900"},
    "lise": {"name": "Lise Meitner", "date_of_birth": "1878"},
    "grace": {"name": "Grace Hopper", "date_of_birth": "1906"}
}
famous_births(women_scientists)
```

**Expected example:**

```text
$ python3 ex03/persons_of_interest.py
Ada Lovelace is a great scientist born in 1815.
Lise Meitner is a great scientist born in 1878.
Cecila Payne is a great scientist born in 1900.
Grace Hopper is a great scientist born in 1906.
```
