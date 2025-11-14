"""
COMP.CS.100 Palauttaa kolmion kulman suuruuden, kun syötetään 2
muuta kulmaa
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

def calculate_angle(kulma1, kulma2=90):
    """
    Antaa kolmannen kulman suuruuden

    :param kulma1: float, annettu kulma
    :param kulma2: float, toinen annettu kulma, jos on tyhjä parametrin
    arvo on 90
    :return: antaa kolmannen kulman suuruuden
    """
    kulma3 = 180 - kulma1 - kulma2
    return kulma3

def main():

    pass

if __name__ == "__main__":
    main()
