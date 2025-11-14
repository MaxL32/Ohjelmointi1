"""
COMP.CS.100 Lukee syötetyt tiedostot ja palauttaa ne niin, että
jokainen rivi on numeroitu.
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

def main():
    tiedosto_stringi = input("Enter the name of the file: ")

    try:
        tiedosto = open(tiedosto_stringi, mode="r")

    except OSError:
        print("There was an error in reading the file.")
        return

    rivin_numero = 0

    for rivi in tiedosto:
        rivin_numero += 1
        rivi = rivi.rstrip()
        print(f"{rivin_numero} {rivi}")

    tiedosto.close()

if __name__ == "__main__":
    main()
