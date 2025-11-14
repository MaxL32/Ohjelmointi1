"""
COMP.CS.100 Programming 1
Assignment "Improved Box Printing" code template
"""

def print_box(width, height, border_mark="#", inner_mark=" "):
    """
    Tulostaa ruudun parametrien mukaan

    :param width: int, käyttäjän syöttämä leveys
    :param height: int, käyttäjän syöttämä korkeus
    :param inner_mark: str, sisäiset merkit
    :param border_mark: str, reunamerkit
    """
    #ensimmäisen rivin tulostus
    print(width * border_mark)
    #kaikkien muiden paitsi 1. ja 2. rivien tulostus
    for rivit in range(height - 2):
        print(border_mark, inner_mark * (width - 2), border_mark, sep="")
    #toisen rivin tulostus
    print(width * border_mark)
    print()

def main():
    print_box(5, 4)
    print_box(3, 8, "*")
    print_box(5, 4, "O", "o")
    print_box(inner_mark=".", border_mark="O", height=4, width=6)

# TODO: the definition of print_box could also go here, it is up to you.


if __name__ == "__main__":
    main()
