import numpy as np


def apsolutna_greska(izmerena_vrednost, prava_vrednost):
    
    return np.abs(izmerena_vrednost - prava_vrednost)


def relativna_greska(izmerena_vrednost, prava_vrednost):
    
    if prava_vrednost == 0:
        raise ValueError("Relativna greška nije definisana za pravu vrednost 0.")
    return np.abs(izmerena_vrednost - prava_vrednost) / np.abs(prava_vrednost)

print(apsolutna_greska(250,50))
print(relativna_greska(250,50))
