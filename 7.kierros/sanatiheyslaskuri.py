"""
COMP.CS.100 Sanatiheyslaskuri
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

def main():

    print("Enter rows of text for word counting. Empty row to quit.")
    totuusarvo = True
    sanat = {}

    while totuusarvo:
        teksti = input()
        teksti_a = teksti.lower().split()
        if teksti == "":
            totuusarvo = False

        for sana in teksti_a:
            if sana in sanat:
                sanat[sana] += 1

            else:
                sanat[sana] = 1

    for sana in sorted(sanat):
        print(f"{sana} : {sanat[sana]} times")

        """else:
            for index in range(len(teksti_a)):
                if teksti_a[index] not in sanat:
                    sanat[teksti_a[index]] = arvo
                else:
                    arvo += 1
                    sanat[teksti_a[index]] = arvo

                print(f"{teksti_a} : {teksti_a[index]}")
"""

if __name__ == "__main__":
    main()
