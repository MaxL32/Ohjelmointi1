def main():
    hakemisto = {}
    syotetiedoston_nimi = input("Syötetiedoston nimi: ")
    try:
        tiedosto_olio = open(syotetiedoston_nimi, "r")
        for rivi in tiedosto_olio:
            tiedot = rivi.split()
            hakusana = tiedot[0]
            sivunumero = int(tiedot[1])

            if hakusana not in hakemisto:
                hakemisto[hakusana] = []
            hakemisto[hakusana].append(sivunumero)

    except OSError:
        print("Tiedoston lukemisessa tapahtui virhe!")

    for sana in sorted(hakemisto):
        print(sana, "", end="")
        for sivu in sorted(hakemisto[sana]):
            print(sivu, "", end="")
        print()


if __name__ == "__main__":
    main()