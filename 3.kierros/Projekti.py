"""
COMP.CS.100 3. kierroksen Projekti
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""


def main():

    print("Game of sticks")

    tikkuja_jaljella = 21

    while tikkuja_jaljella > 0: #Pelaaja 1:n vuoro

        tikut_1 = input("Player 1 enter how many sticks to remove: ")

        tikkujen_maara_1 = int(tikut_1)

        if tikkujen_maara_1 not in [1,2,3]:
            print("Must remove between 1-3 sticks!")

        else: #tikkujen_maara_1 on (1-3)
            tikkuja_jaljella -= tikkujen_maara_1

            if tikkuja_jaljella <= 0:
                print("Player 1 lost the game!")
                break
                #--> peli päättyy

            else:
                print("There are", tikkuja_jaljella, "sticks left")
                #-->Toistetaan jälkimmäinen while-silmukka


            while True: #Pelaaja 2:n vuoro

                tikut_2 = input("Player 2 enter how many sticks to remove: ")

                tikkujen_maara_2 = int(tikut_2)

                if tikkujen_maara_2 not in [1,2,3]:
                    print("Must remove between 1-3 sticks!")

                else: #tikkujen_maara_2 on (1-3)
                    tikkuja_jaljella -= tikkujen_maara_2

                    if tikkuja_jaljella <= 0:
                        print("Player 2 lost the game!")
                        break
                        # --> peli päättyy

                    else:
                        print("There are", tikkuja_jaljella, "sticks left")
                        break
                        #-->Toistetaan ensimmäinen while-silmukka





if __name__ == "__main__":
    main()
