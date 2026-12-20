#!/usr/bin/env python3

sayilar = [2, 8, 9, 48, 8, 22, -12, 2]
yeni = []
for sayi in sayilar:
    if sayi > 5:
        yeni.append(sayi + 2)
print(sayilar)
print(set(yeni))
