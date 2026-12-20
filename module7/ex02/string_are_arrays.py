#!/usr/bin/env python3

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
