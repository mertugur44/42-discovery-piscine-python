#!/usr/bin/env python3

def array_of_names(persons):
    names = []
    for name in persons:
        names.append(name.capitalize() + " " + persons[name].capitalize())
    return names

persons = {"jean": "valjean", "grace": "hopper", "xavier": "niel", "fifi": "brindacier"}
print(array_of_names(persons))
