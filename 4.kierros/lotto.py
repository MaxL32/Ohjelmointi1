"""
COMP.CS.100 Lotto -peli
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

def positiivinen(arvo, arvo2):
    """
    Tarkistetaan onko syötetyt arvot positiivisia

    :param arvo: int, annettu arvo 1
    :param arvo2: int, annettu arvo 2
    :return: bool, palauttaa True, jos molemmat parametrit ovat suurempia kuin 0
    """
    return arvo > 0 and arvo2 > 0

def pallojen_maarat(arvo, arvo2):
    """
    Tarkistaa, ettei palloja yritetä ottaa liikaa

    :param arvo: int, annettu arvo 1
    :param arvo2: int, annettu arvo 2
    :return: bool, palauttaa True, jos annettu arvo 1 on suurempi
    """
    return arvo > arvo2

def lottorivien_maara(n, p):
    """
    Laskee mahdollisten lottorivien määrän.

    :param n: int, Kaikki pallot
    :param p: int, Otetut pallot
    :return: int, Palauttaa mahdollisten lottorivien määrän
    """
    #lasketaan kertomia

    k = n - p

    #n
    a = 1
    for index in range(1,n + 1):
        a = index * a

    #k
    b = 1
    for index in range(1, k + 1):
        b = index * b

    #p
    c = 1
    for index in range(1, p + 1):
        c = index * c

    lottorivit = a / (b * c)
    return int(lottorivit)

def main():


    kaikki_pallot = int(input("Enter the total number of lottery balls: "))
    otetut_pallot = int(input("Enter the number of the drawn balls: "))

    # tarkistetaan, että pallot ovat positiivisia ja niitä ei oteta liikaa
    if positiivinen(kaikki_pallot, otetut_pallot):
        if pallojen_maarat(kaikki_pallot, otetut_pallot):
            #lasketaan lottorivien määrä
            lottorivi = lottorivien_maara(kaikki_pallot, otetut_pallot)

            #tulostaa todennäköisyyden arvata kaikki valitut pallot oikein
            print(f"The probability of guessing "
                  f"all {otetut_pallot} balls correctly is 1/{lottorivi}")

        else:
            print("At most the total number of balls can be drawn.")

    else:
        print("The number of balls must be a positive number.")



if __name__ == "__main__":
    main()
