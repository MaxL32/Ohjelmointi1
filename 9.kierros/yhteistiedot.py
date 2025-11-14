"""
COMP.CS.100
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345

Lukee plah plah
"""


def read_file(tiedoston_nimi):
    """
    Palauttaa sanakirjan syötetystä tiedostosta. Sanakirjan arvoina on
    sanakirjoja

    :param tiedoston_nimi: str, syötetty tiedosto
    :return: dict, informaatiota sanakirjassa
    """
    try:
        tiedosto = open(tiedoston_nimi, mode="r")

    except OSError:
        print("Tiedoston lukeminen ei onnistunut")
        return None
        # Käsitellään tiedosto riveittäin ja tallennetaan tiedot tietorakenteeseen
    avaimet = {}

    try:
        x = 1
        for rivi in tiedosto:
            # Skipataan ensimmäinen rivi

            if x == 1:
                x = 0
                continue

            rivi_ls = rivi.rstrip().split(";")
            if len(rivi_ls) != 5:
                raise ValueError("Tiedoston rivin tietojen määrä ei ole 5")

            info = {"name": rivi_ls[1], "phone": rivi_ls[2],
                    "email": rivi_ls[3], "skype": rivi_ls[4]}

            # Talletetaan nämä tiedot key sanakirjaan
            avaimet[rivi_ls[0]] = info

        # Siirrytään seuraavaan riviin
    except ValueError as virheilmoitus:
        print("Virhe:", virheilmoitus)
        return None
    tiedosto.close()
    # Nyt kaikki tiedot on tallennettu sanakirjaan 'keys'
    # Palautetaan tämä sanakirja, jotta sitä voidaan käyttää konsolissa yms
    return avaimet