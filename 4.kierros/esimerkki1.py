"""
COMP.CS.100 ...
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

PI = 3.141593


def circle_area(r):
    """Calculate and return the area of a circle whose radius is
    given as a parameter «r». The function uses the standard formula πr²
    to calculate the area.

    :param r: float, the radius of the circle.
    :return: float, the area of the circle.
    """
    return PI * r ** 2

def main():
    ala = circle_area(3)
    print(ala)

if __name__ == "__main__":
    main()
