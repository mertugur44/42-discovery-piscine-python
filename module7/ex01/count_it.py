#!/usr/bin/env python3

import sys

if len(sys.argv) == 1:
    print("none")
else:
    print("parameters:", len(sys.argv) - 1)
    for kelime in sys.argv[1:]:
        print(f"{kelime}: {len(kelime)}")
