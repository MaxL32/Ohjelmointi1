"""
COMP.CS.100 9.kierroksen projekti
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345

Tämä ohjelma hallitsee kurssien tietoja ja antaa käyttäjälle mahdollisuuden
suorittaa erilaisia operaatioita näihin tietoihin liittyen. Ohjelma lukee
kurssitiedot tiedostosta ja tallentaa ne sanakirjarakenteeseen, jossa avaimet
ovat laitoksia ja niiden arvot ovat sanakirjoja. Sanakirjan avain on kurssin
nimi ja arvo opintopisteiden määrä.

Käyttäjä voi tulostaa kaikki laitokset ja niiden kurssitiedot, tulostaa tietyn
laitoksen kurssitiedot, näyttää laitoksen kaikkien kurssien yhteenlasketut
opintopisteet, sekä lisätä ja poistaa kursseja tai laitoksen.

"""

OSIEN_EROTTAJA = ";"

def avaa_tiedosto():
    """
    Pyytää käyttäjältä tiedoston nimen ja palauttaa avatun tieooston

    :return: TextIO tai None jos tapahtuu virhe
    """

    try:
        tiedoston_nimi = input("Enter file name: ")
        tiedosto = open(tiedoston_nimi, mode="r")

    except OSError:
        print("Error opening file!")
        return
    #palautetetaan tiedosto, jos se löydetään
    return tiedosto

def lue_tiedostosta_kurssitiedot(tiedosto):
    """
    Tallennetaan tiedoston tiedot tietorakenteeseen, joka on sanakirja, minkä
    avaimet ovat laitosten nimiä. Avainten arvot ovat sanakirjoja, joiden
    avaimet ovat kurssin nimiä ja arvot opintopisteitä.
    esimerkiksi: {"Fysiikka": {"Laaja fysiikka 1": 1, "Laaja fysiikka 2": 2}}

    :param tiedosto: TextIO
    :return: dict[str: dict[str: int]] tai None, jos käy virhe
    """

    kurssitiedot = {}

    for rivi in tiedosto:
        rivin_tiedot = rivi.rstrip().split(OSIEN_EROTTAJA)

        # tarkistetaan että rivillä on tarvittavat kolme tietoa
        if len(rivin_tiedot) != 3:
            print("Error in file!")
            return

        laitos = rivin_tiedot[0]
        kurssi = rivin_tiedot[1]
        try:
            opintopisteet = int(rivin_tiedot[2])
        except ValueError:
            print("Error in file!")
            return

        if laitos not in kurssitiedot:
            kurssitiedot[laitos] = {}

        kurssitiedot[laitos][kurssi] = opintopisteet

    return kurssitiedot

def lue_kayttajan_komento(kurssitiedot):
    """
    Lukee käyttäjän komennon ja tekee tarvittavia operaatioita
    kurssitietoihin

    :param kurssitiedot: dict[str: dict[str: int]]:
    :return: None
    """
    while True:
        print()
        print("[A]dd / [C]redits / [D]elete / [P]rint all "
              "/ p[R]int department / [Q]uit")
        komento = input("Enter command: ").split()

        try:
            kirjain = komento[0]
        except IndexError:
            print("Invalid command!")
            continue

        if kirjain == "q":
            print("Ending program.")
            return

        print()
        if kirjain == "a" and len(komento) >= 4:
            lisaa_kurssi(kurssitiedot, komento)
        elif kirjain == "c" and len(komento) == 2:
            tulosta_opintopistemaara(kurssitiedot, komento)
        elif kirjain == "d" and len(komento) == 2:
            poista_laitos(kurssitiedot, komento)
        elif kirjain == "d" and len(komento) >= 3:
            poista_kurssi(kurssitiedot, komento)
        elif kirjain == "p":
            tulosta_kaikki(kurssitiedot)
        elif kirjain == "r" and len(komento) == 2:
            laitos = komento[1]
            tulosta_laitoksen_tiedot(kurssitiedot, laitos)
        else:
            print("Invalid command!")

def lisaa_kurssi(kurssitiedot, komento):
    """
    lisää annetun kurssin annetulle laitokselle

    :param kurssitiedot: dict[str: dict[str: int]]
    :param komento: list, lista käyttäjän syötteistä
    :return: None
    """

    laitos = komento[1]
    kurssi = " ".join(komento[2:-1])
    try:
        opintopisteet = int(komento[-1])
    except ValueError:
        print("Invalid command!")
        return

    if laitos not in kurssitiedot:
        kurssitiedot[laitos] = {}
        kurssitiedot[laitos][kurssi] = opintopisteet
        print(f"Added department {laitos} with course {kurssi}")
    else:
        kurssitiedot[laitos][kurssi] = opintopisteet
        print(f"Added course {kurssi} to department {laitos}")

def tulosta_opintopistemaara(kurssitiedot, komento):
    """
    Tulostaa etsityn laitoksen kaikkien kurssien yhteenlasketun
    opintopistemäärän

    :param kurssitiedot: dict[str: dict[str: int]]
    :param komento: list, lista käyttäjän syötteistä
    :return: None
    """
    laitos = komento[1]
    opintopisteet = 0
    if laitos not in kurssitiedot:
        print("Department not found!")
        return
    for kurssi in kurssitiedot[laitos]:
        opintopisteet += kurssitiedot[laitos][kurssi]

    print(f"Department {laitos} has to offer {opintopisteet} cr.")

def poista_laitos(kurssitiedot, komento):
    """
    Poistaa koko laitoksen ja sen kurssit

    :param kurssitiedot: dict[str: dict[str: int]]
    :param komento: list, lista käyttäjän syötteistä
    :return: None
    """

    laitos = komento[1]
    if laitos not in kurssitiedot:
        print(f"Department {laitos} not found!")
        return
    else:
        del kurssitiedot[laitos]
        print(f"Department {laitos} removed.")

def poista_kurssi(kurssitiedot, komento):
    """
    Poistaa yksittäisen kurssin

    :param kurssitiedot: dict[str: dict[str: int]]
    :param komento: list, lista käyttäjän syötteistä
    :return: None
    """
    laitos = komento[1]
    kurssi = " ".join(komento[2:])

    if laitos not in kurssitiedot:
        print(f"Department {laitos} not found!")
    elif kurssi not in kurssitiedot[laitos]:
        print(f"Course {kurssi} from {laitos} not found!")
    else:
        del kurssitiedot[laitos][kurssi]
        print(f"Department {laitos} course {kurssi} removed.")

def tulosta_kaikki(kurssitiedot):
    """
    Tulostaa laitokset ja niiden kurssit aakkosjärjestyksessä.

    :param kurssitiedot: dict[str: dict[str: int]]
    :return: None
    """

    for laitos in sorted(kurssitiedot):
        tulosta_laitoksen_tiedot(kurssitiedot, laitos)

def tulosta_laitoksen_tiedot(kurssitiedot, laitos):
    """
    Tulostaa annetun laitoksen kaikki kurssit aakkosjärjestyksessä.

    :param: kurssitiedot: dict[str: dict[str: int]]
    :param laitos: str
    """

    if laitos not in kurssitiedot:
        print("Department not found!")
        return
    print(f"*{laitos}*")
    for kurssi in sorted(kurssitiedot[laitos]):
        print(f"{kurssi} : {kurssitiedot[laitos][kurssi]} cr")

def main():

    tiedosto = avaa_tiedosto()
    # Jos tiedostoa ei löydy suljetaan ohjelma
    if tiedosto is None:
        return

    kurssitiedot = lue_tiedostosta_kurssitiedot(tiedosto)
    # Jatketaan ohjelman suorittamista, jos kurssitiedot on saatu luettua
    if kurssitiedot:
        lue_kayttajan_komento(kurssitiedot)

    tiedosto.close()

if __name__ == "__main__":
    main()
