"""
COMP.CS.100 Lukusarjapeli
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""
def main():
    choice = int(input("How many numbers would you like to have? "))
    number = 1

    for number in range(1, choice + 1):

        if number % 3 != 0 and number % 7 != 0:
            print(number)

        #printataan zip
        elif number % 3 == 0 and number % 7 != 0:
            print("zip")

        #printataan boing
        elif number % 7 == 0 and number % 3 != 0:
            print("boing")

        #printataan zip boing
        elif number % 3 == 0 and number % 7 == 0:
            print("zip boing")

        number += 1







if __name__ == "__main__":
    main()