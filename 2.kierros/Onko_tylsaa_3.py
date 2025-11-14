"""
COMP.CS.100 Onko_tylsaa_3
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

def main():


    second_flag = True

    while second_flag:
        answer = input("Bored? (y/n) ")

        if answer in ["y", "Y"]:
            print("Well, let's stop this, then.")
            second_flag = False

        elif answer in ["n","N"]:
            second_flag = True

        elif answer != ["y", "Y", "n", "N"]:
            print("Incorrect entry.")




if __name__ == "__main__":
    main()



