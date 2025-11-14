"""
COMP.CS.100 Programming 1
Template for task: box printing
"""
def print_box(leveys, korkeus, merkki):
    """Tulostaa suorakulmion/neliön syötetyllä merkillä tietyin mitoin"""
    for rivi in range(0, korkeus):
        print(leveys * merkki)

def main():
    """Käyttäjä syöttää leveyden, korkeuden ja haluamansa merkin"""
    width = input("Enter the width of a frame: ")
    hight = input("Enter the height of a frame: ")
    mark = input("Enter a print mark: ")
    width = int(width)
    hight = int(hight)


    print()
    print_box(width, hight, mark)


if __name__ == "__main__":
    main()
