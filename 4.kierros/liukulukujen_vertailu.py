"""
COMP.CS.100 Tehtävässä vertaillaan liukulukuja.
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

EPSILON = 0.00000001
def compare_floats(luku_1, luku_2, EPSILON):
    """compare_floats funktio vertailee kahta ensimmäistä parametria ja
    syöttää sen perusteella False tai True arvon, riippuen siitä ovatko ne
    yhtäsuuria tietyllä tarkkuudella.

    :param luku_1: 1. syötetty liukuluku, jota verrattaan
    :param luku_2: 2. toinen syötetty liukuluku, jota verrataan
    :param EPSILON: float, on vakio, joka määrittää millä desimaalin
    tarkkuudella mitataan.
    :return: bool, True jos parametrit yhtä suuria, False muulloin
    """

    if abs(luku_1 - luku_2) < EPSILON:
        return True

    else:
        return False


def main():
    pass

if __name__ == "__main__":
    main()
