"""
COMP.CS.100 Alkioiden suuruusjärjestys
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

def is_the_list_in_order(lista):
    """
    Tuottaa True tai False riippuen onko suureneva

    :param lista: tarkasteltava lista
    :return: True tai False
    """
    if len(lista) > 1:
        for indeksi in range(0, len(lista) - 1):
            if lista[indeksi] > lista[indeksi + 1]:
                return False

    return True

def main():
    syote = input("Anna lista lukuja pilkuilla erotettuna: ")

    # Muutetaan syöte listaksi kokonaislukuja
    lista = list(map(int, syote.split(',')))

    # Kutsutaan funktiota ja tulostetaan tulos
    if is_the_list_in_order(lista):
        print("Lista on suurenevassa järjestyksessä.")
    else:
        print("Lista ei ole suurenevassa järjestyksessä.")

if __name__ == "__main__":
    main()
