"""
COMP.CS.100 ...
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""
def main():

    month = 1
    day = 3
    day_repetition = 0

    for month in range(1,13):

        if month == 1:
            day_repetition = 31

        elif month in [3, 5, 7, 8, 10, 12]:
            day_repetition = 31

        elif month == 2:
            day_repetition = 28

        else:
            day_repetition = 30

        #muista määrittää toistorakenteen muuttuja aina ennen ehtolausetta
        while day <= day_repetition:
            print(day, ".", month, ".", sep="")
            day += 7

        day = day - day_repetition




if __name__ == "__main__":
    main()