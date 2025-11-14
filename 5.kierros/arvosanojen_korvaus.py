"""
COMP.CS.100 Programming 1
Code template for "replacing grades" program
"""

def convert_grades(arvosanat):
    """
    Palauttaa listan arvosanoista 1-5 arvosanan 6

    :param arvosanat: list, Arvosanojen lista
    """

    for arvosana in arvosanat:
        if arvosana != 0:
            arvosanat[arvosanat.index(arvosana)] = 6

def main():
    grades = [1,2,-5,0]
    convert_grades(grades)
    print(grades)  # Should print [0, 6, 0, 6, 0, 6, 0, 6, 0, 6, 0]


if __name__ == "__main__":
    main()
