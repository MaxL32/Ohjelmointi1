"""
Ohjelmointi 1 / Programming 1
Trangle's Area when the Sides Are Known
"""



from math import sqrt
def area(a,b,c):
    """Palauttaa paluuarvon, joka on kolmion pinta-ala"""

    s = float((a + b + c) / 2)
    A = sqrt(s * (s - a) * (s - b) * (s - c))

    return A


def main():
    """tulostaa kolmion sivujen pituuksista a, b ja c kolmion pinta-alan"""
    line_a = input("Enter the length of the first side: ")
    line_b = input("Enter the length of the second side: ")
    line_c = input("Enter the length of the third side: ")
    line_a = float(line_a)
    line_b = float(line_b)
    line_c = float(line_c)

    kolmion_pintaala =  f"{area(line_a,line_b,line_c):.1f}"
    print("The triangle's area is", kolmion_pintaala)


if __name__ == "__main__":
    main()
