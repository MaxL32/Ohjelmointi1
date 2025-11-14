"""
COMP.CS.100 Programming 1
Code template for geometric patterns.
"""

from math import pi

def menu():
    """
    Print a menu for user to select which geometric pattern to use in calculations.
    """
    while True:
        answer = input("Enter the pattern's first letter or (q)uit: ")

        if answer == "s":
            nelio()

        elif answer == "r":
            suorakulmio()

        elif answer == "c":
            ympyra()

        elif answer == "q":
            return

        else:
            print("Incorrect entry, try again!")

        # Empty row for the sake of readability.
        print()


def nelio():
    """
    Tulostaa neliön ympärysmitan ja pinta-alan
    käyttäjän syöttämän sivun arvon mukaan.
    """
    while True:
        sivu = float(input("Enter the length of the square's side: "))
        if positiivinen(sivu):
            break

    ymparysmitta(sivu * 4)
    pinta_ala(sivu * sivu)

def ympyra():
    """
    Tulostaa kolmion ympärysmitan ja pinta-alan
    käyttäjän syöttämän säteen arvon mukaan
    """
    while True:
        sade = float(input("Enter the circle's radius: "))
        if positiivinen(sade):
            break

    ymparysmitta(2*pi*sade)
    pinta_ala(pi*sade*sade)

def ymparysmitta(ymparys):
    """
    Syöttää ympärysmitan

    :param ymparys: float
    """
    print(f"The circumference is {ymparys:.2f}")

def pinta_ala(ala):
    """
    Syöttää pinta-alan

    :param ala: float
    """
    print(f"The surface area is {ala:.2f}")

def positiivinen(numero):
    """
    Katsoo onko parametri positiivinen vai negatiivinen

    :param numero: float
    :return: bool, True jos positiivinen
    """
    return numero > 0

def suorakulmio():
    """
    Tulostaa suorakulmion ympärysmitan ja pinta-alan
    käyttäjän syöttämien sivujen arvojen mukaan.
    """
    while True:
        sivu1 = float(input("Enter the length of the rectangle's side 1: "))
        if positiivinen(sivu1):
            break

    while True:
        sivu2 = float(input("Enter the length "
                            "of the rectangle's side 2: "))
        if positiivinen(sivu2):
            break

    ymparysmitta(sivu1 * 2 + sivu2 * 2)
    pinta_ala(sivu1 * sivu2)


def main():
    menu()
    print("Goodbye!")



if __name__ == "__main__":
    main()




