"""
COMP.CS.100 Programming 1
Print a box with input error checking
"""

def read_input(mitta):
    """
    Kysyy mitat ja tarkistaa, että ne ovat suurempia kuin 0"

    :param: str
    """
    while True:

        try:
            arvo = int(input(mitta))
            if arvo > 0:
                return arvo
        except ValueError:
            pass

def print_box(leveys, korkeus, merkki):
    """Tulostaa suorakulmion/neliön syötetyllä merkillä tietyin mitoin

    :param: int
    """

    for rivi in range(0, korkeus):
        print(leveys * merkki)


def main():
    width = read_input("Enter the width of a frame: ")
    height = read_input("Enter the height of a frame: ")
    mark = input("Enter a print mark: ")

    print()
    print_box(width, height, mark)


if __name__ == "__main__":
    main()
