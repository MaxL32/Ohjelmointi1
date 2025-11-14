"""
COMP.CS.100 Kertotaulu_sata
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

def main():
    choice = int(input("Choose a number: "))
    flag = True
    factor = 1

    while flag:
        print(factor, "*", choice, "=", factor * choice)
        factor += 1

        if factor * choice > 100:
            print(factor, "*", choice, "=", factor * choice)
            flag = False








if __name__ == "__main__":
    main()