"""
COMP.CS.100 ...
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

class Fraction:

    def __init__(self, numerator, denominator):

        self.__numerator = numerator
        self.__denominator = denominator

    def __lt__(self, object_fraction):

        numerator1 = self.__numerator * object_fraction.__denominator
        numerator2 = self.__denominator * object_fraction.__numerator

        return numerator1 > numerator2

    def return_string(self):
        """
        :returns: str, a string-presentation of the fraction in the format
                       numerator/denominator.
        """

        if self.__numerator * self.__denominator < 0:
            sign = "-"

        else:
            sign = ""

        return f"{sign}{abs(self.__numerator)}/{abs(self.__denominator)}"

    def simplify(self):
        """
        Simplifys the fraction
        :return:
        """
        syt = greatest_common_divisor(self.__numerator, self.__denominator)

        self.__numerator = int(self.__numerator / syt)

        self.__denominator = int(self.__denominator / syt)

def greatest_common_divisor(a, b):
    """
    Euclidean algorithm. Returns the greatest common
    divisor (suurin yhteinen tekijä).  When both the numerator
    and the denominator is divided by their greatest common divisor,
    the result will be the most reduced version of the fraction in question.
    """

    while b != 0:
        a, b = b, a % b

    return a
    #frac1 = Fraction(3,4)
    #frac2 = Fraction(3,5)
    #frac1 < frac2