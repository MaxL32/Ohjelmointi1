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
    while True:
        radius = input("Enter radius (q to quit): ")

        if radius == "q":
            print("Farewell cruel world!")
            break

        print(
            f"Area of a circle with radius of {radius} is {circle_area(float(radius))}")

if __name__ == "__main__":
    main()
