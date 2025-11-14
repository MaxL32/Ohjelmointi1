"""
COMP.CS.100 Vuoden_paivamaarat
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""


def main():
    month = 1
    day = 1
    day_repetition = 0


    for month in range(1,13):

        if month in [1, 3, 5, 7, 8, 10, 12]:
            day_repetition = 31

        elif month == 2:
            day_repetition = 28

        else:
            day_repetition = 30

        #muista määrittää toistorakenteen muuttuja aina ennen ehtolausetta
        for day in range(1,day_repetition + 1):

            print(day, ".", month, ".", sep="")




if __name__ == "__main__":
    main()
