"""
COMP.CS.100 Listan_indeksointi_a
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

def positiiviset_numerot(a, b, c, d, e):
    """
    Funktio tulostaa arvot, jotka >0. Syötetyistä arvoista

    :param a: int, 1. syötetty arvo
    :param b: int, 2. syötetty arvo
    :param c: int, 3.
    :param d: int, 4. ..
    :param e: int, 5. ...
    """
    lista = [a, b, c, d, e]

    print("The numbers you entered that were greater than zero were:")
    for numero in lista:
        if numero > 0:
            print(numero)

def main():

    print("Give 5 numbers:")
    num1 = int(input("Next number: "))
    num2 = int(input("Next number: "))
    num3 = int(input("Next number: "))
    num4 = int(input("Next number: "))
    num5 = int(input("Next number: "))

    positiiviset_numerot(num1, num2, num3, num4, num5)


if __name__ == "__main__":
    main()
