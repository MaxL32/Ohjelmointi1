"""
COMP.CS.100 6. kierroksen projekti
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
Ohjelma lukee käyttäjän syötteitä eli meriveden korkeuksia niin
pitkään kunnes käyttäjä painaa 'ENTER'. Jos korkeuksia on vähintää 2,
ohjelma tulostaa korkeuksien minimiarvon, maksimiarvon, mediaanin,
keskihajonnan ja keskiarvon. Jos korkeuksia ei ole 2 tai enemmän,
ohjelma tulostaa virheilmoituksen ja näin päättyy.
"""


from math import sqrt

def laske_keskihajonta(veden_korkeudet):
    """
     Laskee keskihajonnan vesikorkeuksien listasta ja palauttaa sen

    :param veden_korkeudet: list
    :return: float
    """
    summa = 0
    #lasketaan varianssi
    for tulos in veden_korkeudet:
        #lasketaan varianssin summa-osa
        summa_osa = (tulos - laske_keskiarvo(veden_korkeudet))**2
        summa +=summa_osa
    listan_pituus = len(veden_korkeudet)
    # kerrotaan summa-osa osamäärällä
    varianssi = (1 / (listan_pituus - 1)) * summa
    #lasketaan keskihajonta
    keskihajonta = sqrt(varianssi)

    return keskihajonta

def laske_keskiarvo(veden_korkeudet):
    """
     Laskee keskiarvon vesikorkeuksien listasta ja palauttaa sen

    :param veden_korkeudet: list
    :return keskiarvo: float
    """
    #summaa veden_korkeudet -listan arvot yhteen
    summa = sum(veden_korkeudet)
    keskiarvo = summa / len(veden_korkeudet)

    return keskiarvo

def laske_mediaani(veden_korkeudet):
    """
     Laskee mediaanin vesikorkeuksien listasta ja palauttaa sen

    :param veden_korkeudet: list
    :return: float
    """
    # Järjestetään lista
    veden_korkeudet.sort()
    pituus = len(veden_korkeudet)

    # Tarkistetaan, onko pituus parillinen vai pariton
    if pituus % 2 == 1:
        # Pariton, palautetaan keskimmäinen alkio
        return veden_korkeudet[pituus // 2]
    else:
        # Parillinen, palautetaan kahden keskimmäisen keskiarvo
        keski_index = pituus // 2
        return (veden_korkeudet[keski_index - 1] + veden_korkeudet[
            keski_index]) / 2

def laske_maksimi(veden_korkeudet):
    """
    Laskee maksimiarvon vesikorkeuksien listasta ja palauttaa sen

    :param veden_korkeudet: list
    :return: float
    """
    maksimi = max(veden_korkeudet)
    return maksimi

def laske_minimi(veden_korkeudet):
    """
    Laskee minimiarvon vesikorkeuksien listasta ja palauttaa sen

    :param veden_korkeudet: list
    :return: float
    """
    minimi = min(veden_korkeudet)
    return minimi

def mittojen_tulostus(veden_korkeudet):
    """
    Kutsuu funktioita ja tulostaa niiden paluuarvot

    :param veden_korkeudet: list, Vesikorkeuksien lista
    """
    minimi = laske_minimi(veden_korkeudet)
    print(f"Minimum:   {minimi:0.2f} cm")
    maksimi = laske_maksimi(veden_korkeudet)
    print(f"Maximum:   {maksimi:0.2f} cm")
    mediaani = laske_mediaani(veden_korkeudet)
    print(f"Median:    {mediaani:0.2f} cm")
    keskiarvo = laske_keskiarvo(veden_korkeudet)
    print(f"Mean:      {keskiarvo:0.2f} cm")
    keskihajonta = laske_keskihajonta(veden_korkeudet)
    print(f"Deviation: {keskihajonta:0.2f} cm")

def main():

    print("Enter seawater levels in centimeters one per line.")
    print("End by entering an empty line.")
    #vesikorkeuksien lista
    mitat = []
    while True:
        vesikorkeus = input(" ")
        if vesikorkeus == "":
            break
        mitat.append(float(vesikorkeus))

    if len(mitat) < 2:
        print("Error: At least two measurements must be entered!")
        return
    mittojen_tulostus(mitat)

if __name__ == "__main__":
    main()
