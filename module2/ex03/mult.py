#!/usr/bin/env python3

print("Enter the first number:")
sayi1 = int(input())
print("Enter the second number:")
sayi2 = int(input())
sonuc = sayi1 * sayi2
print(f"{sayi1} x {sayi2} = {sonuc}")
if sonuc > 0:
    print("The result is positive.")
elif sonuc < 0:
    print("The result is negative.")
else:
    print("The result is zero.")
