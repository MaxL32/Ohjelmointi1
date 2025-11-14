"""
COMP.CS.100 Programming 1
Template Song: Old MacDonald
"""




def print_verse(elain, aani):
    """Tulostaa laulun Old MacDonald"""
    if elain == "cow" and aani == "moo":
        print("Old MACDONALD had a farm")
        print("E-I-E-I-O")
        print("And on his farm he had a cow")
        print("E-I-E-I-O")
        print("With a moo moo here")
        print("And a moo moo there")
        print("Here a moo, there a moo")
        print("Everywhere a moo moo")
        print("Old MacDonald had a farm")
        print("E-I-E-I-O")
        print("")

    if elain == "pig" and aani == "oink":
        print("Old MACDONALD had a farm")
        print("E-I-E-I-O")
        print("And on his farm he had a pig")
        print("E-I-E-I-O")
        print("With a oink oink here")
        print("And a oink oink there")
        print("Here a oink, there a oink")
        print("Everywhere a oink oink")
        print("Old MacDonald had a farm")
        print("E-I-E-I-O")
        print("")

    if elain == "duck" and aani == "quack":
        print("Old MACDONALD had a farm")
        print("E-I-E-I-O")
        print("And on his farm he had a duck")
        print("E-I-E-I-O")
        print("With a quack quack here")
        print("And a quack quack there")
        print("Here a quack, there a quack")
        print("Everywhere a quack quack")
        print("Old MacDonald had a farm")
        print("E-I-E-I-O")
        print("")

    if elain == "horse" and "neigh":
        print("Old MACDONALD had a farm")
        print("E-I-E-I-O")
        print("And on his farm he had a horse")
        print("E-I-E-I-O")
        print("With a neigh neigh here")
        print("And a neigh neigh there")
        print("Here a neigh, there a neigh")
        print("Everywhere a neigh neigh")
        print("Old MacDonald had a farm")
        print("E-I-E-I-O")
        print("")

    if elain == "lamb" and aani == "baa":
        print("Old MACDONALD had a farm")
        print("E-I-E-I-O")
        print("And on his farm he had a lamb")
        print("E-I-E-I-O")
        print("With a baa baa here")
        print("And a baa baa there")
        print("Here a baa, there a baa")
        print("Everywhere a baa baa")
        print("Old MacDonald had a farm")
        print("E-I-E-I-O")

def main():
    """Tekee laulun säkeet syötettyjen parametrien mukaisessa järjestyksessä"""
    print_verse("cow", "moo")
    print_verse("pig", "oink")
    print_verse("duck", "quack")
    print_verse("horse", "neigh")
    print_verse("lamb", "baa")


if __name__ == "__main__":
    main()
