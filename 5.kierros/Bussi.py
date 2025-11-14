"""
COMP.CS.100 Bussi
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""


#Tulostettavat kellonajat ovat 630, 1015, 1415, 1620, 1720, 2000
def listan_lapikaynti(kellonaika):
    """
    Tarkistaa kellonajan ja Tulostaa kellonajat jolloin seuraavat
    bussit lähtevät

    :param kellonaika: int, tarkistettava kellonaika
    """

    aikataulu = [630, 1015, 1415, 1620, 1720, 2000]
    aikataulu.append(kellonaika)
    aikataulu.sort()
    indeksi = aikataulu.index(kellonaika)

    print("The next buses leave:")
    for tulostusten_maara in range(3):
        seuraava_indeksi = (indeksi + 1) % len(aikataulu)
        print(aikataulu[seuraava_indeksi])
        indeksi = seuraava_indeksi
    """for tulostusten_maara in (1,2,3):
        if indeksi <= 5:
            print(aikataulu[indeksi + 1])
            indeksi += 1
        if indeksi == 6:
            indeksi = 0"""

def main():

    kellonaika = int(input("Enter the time (as an integer): "))
    listan_lapikaynti(kellonaika)

if __name__ == "__main__":
    main()
