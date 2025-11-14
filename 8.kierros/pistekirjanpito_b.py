"""
COMP.CS.100 Pistekirjanpito_b
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""


def main():

    error = False
    tiedoston_nimi = input("Enter the name of the score file: ")
    try:
        tietovirta = open(tiedoston_nimi, mode="r")

    except OSError:
        print("There was an error in reading the file.")
        return

    pelaajien_pisteet = {}
    for rivi in tietovirta:
        try:
            rivin_osat = rivi.split()
            nimi = rivin_osat[0]
            pisteet = rivin_osat[1]
            pisteet = int(pisteet)  # pitää muutta str int:iksi

        except IndexError:
            print("There was an erroneous line in the file:")
            print(rivi, end="")
            error = True
            break
        except ValueError:
            print("There was an erroneous score in the file:")
            print(pisteet, end="")
            error = True
            break

        if nimi not in pelaajien_pisteet:
            pelaajien_pisteet[nimi] = pisteet
        else:
            pelaajien_pisteet[nimi] += pisteet

    tietovirta.close()

    if error == True:
        return

    print("Contestant score:")
    for pelaaja in sorted(pelaajien_pisteet):
        print(f"{pelaaja} {pelaajien_pisteet[pelaaja]}", end="")


if __name__ == "__main__":
    main()
