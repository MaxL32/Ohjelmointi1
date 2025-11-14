"""
COMP.CS.100 Tiedostoon kirjoittaminen
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

def read_message():
    """ Lukee käyttäjän syötteen ueammalta riviltä ja palauttaa listan, jonka
    alkioita ovat eri riveillä oleva tekstit

    :return: list,
    """

    text_list = []
    while True:
        text = input()
        if text == "":
            break
        text_list.append(text)


    return text_list

def main():

    tiedoston_nimi = input("Enter the name of the file: ")
    try:
        tiedosto = open(tiedoston_nimi, mode="w")

    except OSError:
        print(f"Writing the file {tiedoston_nimi} was not successful.")
        return

    print("Enter rows of text. Quit by entering an empty row.")

    teksti = read_message()
    rivin_numero = 1
    for tekstirivi in teksti:
        print(f"{rivin_numero} {tekstirivi}", file=tiedosto)
        rivin_numero += 1
    print(f"File {tiedoston_nimi} has been written.")
    tiedosto.close()

if __name__ == "__main__":
    main()
