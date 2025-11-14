"""
COMP.CS.100 Rubikinkuutio
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

def tulosten_ka(aika_listaus):
    """
    Poistaa maksimi ja minimi arvon ja laskee keskiarvon listaan jääneistä
    ajoista

    :param aika_listaus: list, syötetyt arvot
    :return: float, keskiarvon 3 mitattavasta ajasta
    """

    #poistetaan listasta minimi ja maksimi arvot.
    aika_listaus.remove(max(aika_listaus))
    aika_listaus.remove(min(aika_listaus))

    aika_ka = (aika_listaus[0] + aika_listaus[1] + aika_listaus[2]) / 3

    return aika_ka

def main():

    ajat = []
    for tulos in range(1, 6):
        aika = float(input(f"Enter the time for performance {tulos}: "))
        ajat.append(aika)

    kysytty_aika = (tulosten_ka(ajat))
    print(f"The official competition score is {kysytty_aika:.2f} seconds.")

if __name__ == "__main__":
    main()
