"""
COMP.CS.100 Pistekirjanpito_a
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""


def main():
    tiedoston_nimi = input("Enter the name of the score file: ")

    tiedosto = open(tiedoston_nimi, mode="r")

    pelaajien_pisteet = {}
    for rivi in tiedosto:
        rivi_lista = rivi.split()
        nimi = rivi_lista[0]
        pisteet = int(rivi_lista[1])    #pitää muutta str int:iksi

        if nimi not in pelaajien_pisteet:
            pelaajien_pisteet[nimi] = pisteet
        else:
            pelaajien_pisteet[nimi] += pisteet

    print("Contestant score:")
    for pelaaja in sorted(pelaajien_pisteet):
        print(f"{pelaaja} {pelaajien_pisteet[pelaaja]}")

if __name__ == "__main__":
    main()
