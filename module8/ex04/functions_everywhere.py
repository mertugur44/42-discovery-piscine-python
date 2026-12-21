#!/usr/bin/env python3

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
