import math
from greske import apsolutna_greska, relativna_greska


def stirlingova_aproksimacija(n):
    
    return math.sqrt(2 * math.pi * n) * (n / math.e) ** n



for n in range(1, 16):
    tacna_vrednost = math.factorial(n)
    aproksimacija = stirlingova_aproksimacija(n)

    abs_greska = apsolutna_greska(aproksimacija, tacna_vrednost)
    rel_greska = relativna_greska(aproksimacija, tacna_vrednost)

    print(f"n = {n}")
    print(f"  n! = {tacna_vrednost}")
    print(f"  Stirling = {aproksimacija}")
    print(f"  Apsolutna greška = {abs_greska}")
    print(f"  Relativna greška = {rel_greska}")
    print()
