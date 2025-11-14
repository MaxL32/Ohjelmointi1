"""
Program reads and sums the real numbers
contained in a user specified file.
There must be exactly one number per line.
"""

def main():
    filename = input("Enter the filename containing the numbers: ")

    try:
        file = open(filename, mode="r")

    except OSError:
        print(f"Error: opening the file '{filename}' failed!")
        return

    sum_total = 0

    for file_line in file:

        file_line = file_line.rstrip()

        # Tiedostosta luettu tekstirivi on muutettava reaaliluvuksi,
        # jotta sillä voidaan suorittaa yhteenlasku rivillä 37.
        # Se tapahtuu periaatteessa suoraviivaisesti float-funktiolla.
        # On kuitenkin mahdollista, että luettu rivi ei olekaan
        # muodoltaan reaaliluku, jolloin float-funktio tuottaa
        # poikkeuksen ValueError.

        try:
            number = float(file_line)

        except ValueError:
            print(f"Error: the value '{file_line}' is not a float!")
            return

        sum_total += number

    file.close()

    print(f"The sum of all the numbers in {filename} is {sum_total}.")


if __name__ == "__main__":
    main()
