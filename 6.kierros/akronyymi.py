"""
COMP.CS.100 Akronyymi
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

def create_an_acronym(merkkijono):
    """
    Tulostaa akronyymin syötetystä merkkijonosta

    :param merkkijono: str
    """

    listaus = merkkijono.split()
    akronyymi = []
    for alkio in listaus:
        merkki_1 = alkio[0]
        akronyymi.append(merkki_1.upper())
    akronyymi = "".join(akronyymi)
    return akronyymi

def main():

    print(create_an_acronym(input()))

if __name__ == "__main__":
    main()
