"""
COMP.CS.100 ...
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

def input_to_list(lukujen_maara):
    """
    Funktio kerää käyttäjän syöttämistä luvuista listan ja palauttaa
    lista pääohjelmalle.

    :param lukujen_maara: int, kertoo kuinka monta lukua listassa on
    :return: list, palaauttaa listan numeroita
    """
    print(f"Enter {lukujen_maara} numbers:")
    lista = []

    for _ in range(lukujen_maara):
        luku = int(input())
        lista.append(luku)
    return lista

def main():

    kuinka_paljon = int(input("How many numbers do you want to process: "))

    syotetyt_luvut = input_to_list(kuinka_paljon)

    etsittava_numero = int(input("Enter the number to be searched: "))

    maara = syotetyt_luvut.count(etsittava_numero)

    if maara > 0:
        print(f"{etsittava_numero} shows up {maara} times"
              f" among the numbers you have entered.")
    else:
        print(f"{etsittava_numero} is not among the numbers you have entered.")

if __name__ == "__main__":
    main()
