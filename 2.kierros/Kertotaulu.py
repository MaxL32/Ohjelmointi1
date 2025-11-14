"""
COMP.CS.100 Kertotaulu
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

def main():
    choice = int(input("Choose a number: "))
    repetition_counter = 0
    factor = 1

    while repetition_counter <= 9:
        print(factor, "*", choice, "=", factor * choice)

        factor += 1

        repetition_counter += 1



if __name__ == "__main__":
    main()