#!/usr/bin/env python3

sayi1 = int(input("Give me the first number: "))
sayi2 = int(input("Give me the second number: "))
print("Thank you!")
print(f"{sayi1} + {sayi2} = {sayi1 + sayi2}")
print(f"{sayi1} - {sayi2} = {sayi1 - sayi2}")
if sayi2 == 0:
    print("Cannot divide by zero.")
else:
    sonuc = sayi1 / sayi2
    if sonuc == int(sonuc):
        sonuc = int(sonuc)
    print(f"{sayi1} / {sayi2} = {sonuc}")
print(f"{sayi1} * {sayi2} = {sayi1 * sayi2}")
