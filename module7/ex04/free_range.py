#!/usr/bin/env python3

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
