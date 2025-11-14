"""
COMP.CS.100 Str_dokumentaatio
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""
def  capitalize_initial_letters(merkkijono):
    """
    Palauttaa annatun merkkijonon, ensimmäiset kirjaimet isolla.
    :param merkkijono: str
    :return: str
    """
    return merkkijono.title()

def main():

    syote = capitalize_initial_letters(input())
    print(syote)

if __name__ == "__main__":
    main()
