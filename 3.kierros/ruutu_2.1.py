"""
COMP.CS.100 ...
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""
def read_input(width, height):

    return
def print_box(leveys, korkeus, merkki):
    """Tulostaa suorakulmion/neliön syötetyllä merkillä tietyin mitoin"""
    for rivi in range(0, korkeus):
        print(leveys * merkki)

def main():
    width = read_input("Enter the width of a frame: ")
    height = read_input("Enter the height of a frame: ")
    mark = input("Enter a print mark: ")


    print_box(width, height, mark)

if __name__ == "__main__":
    main()
