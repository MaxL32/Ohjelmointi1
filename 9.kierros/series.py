"""
COMP.CS.100 Programming 1
Read genres and tv-series from a file into a dict.
Print a list of the genres in alphabetical order
and list tv-series by given genre on user's command.
"""



def read_file(filename):
    """
    Reads and saves the series and their genres from the file.

    :parameter: str, tiedoston nimi
    :return: palauttaa sanakirjan, jossa avainten arvoina on listat, jos
    syötetyt rivit eivät ole oikeassa muodossa palutuu None ja jos tiedostoa
    ei löydy palautuu myös None.
    """

    # TODO initialize a new data structure
    data = {}
    try:
        file = open(filename, mode="r")

        for row in file:

            # If the input row was correct, it contained two parts:
            # · the show name before semicolon (;) and
            # · comma separated list of genres after the semicolon.
            # If we know that a function (method split in this case)
            # returns a list containing two elements, we can assign
            # names for those elements as follows:
            name, genres = row.rstrip().split(";")

            genres = genres.split(",")

            # TODO add the name and genres data to the data structure
            #tallenetaan sanakirjaan avaimiksi nimet ja niiden arvoiksi listat
            #genreistä
            if name not in data:
                data[name] = []
            data[name] = genres

        file.close()
        return data # TODO return the data structure

    except ValueError:
        print("Error: rows were not in the format name;genres.")
        return None

    except IOError:
        print("Error: the file could not be read.")
        return None


def main():
    filename = input("Enter the name of the file: ")

    genre_data = read_file(filename)

    if genre_data == None:
        return
    else:
        # TODO print the genres
        print("Available genres are:", end=" ")
        genre_list = []
        #key on sarjan nimi
        for key in genre_data:
            genre_list.extend(genre_data[key])

        #laitetaan sarjoissa esiintyvät genret järjestykseen
        genret_aakkostettuna = (sorted(set(genre_list)))
        #tulostetaan genret
        print(", ".join(genret_aakkostettuna))

        while True:
            genre = input("> ")

            if genre == "exit":
                return

            # TODO print the series belonging to a genre.
            #tulostetaan syötetyn genren sarjat eli avainten arvojen avulla avaimet
            for key in sorted(genre_data):
                if genre in genre_data.get(key):
                    print(key)

if __name__ == "__main__":
    main()
