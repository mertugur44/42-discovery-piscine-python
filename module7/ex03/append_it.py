#!/usr/bin/env python3

import sys

if len(sys.argv) == 1:
    print("none")
else:
    for kelime in sys.argv[1:]:
        if len(kelime) < 3 or kelime.find("ism", len(kelime) - 3) == -1:
            print(kelime + "ism")
