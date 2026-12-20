#!/usr/bin/env python3

import sys

if len(sys.argv) != 3:
    print("none")
else:
    adet = sys.argv[2].count(sys.argv[1])
    if adet == 0:
        print("none")
    else:
        print(adet)
