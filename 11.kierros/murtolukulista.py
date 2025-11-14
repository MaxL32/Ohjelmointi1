"""
COMP.CS.100 Ohjelmointi 1
Tekijä: Max Laitamäki
opiskelijanumero: 152202345
Testing different kind of special methods.
"""

class Fraction:
    """
    This class represents one single fraction that consists of
    numerator (osoittaja) and denominator (nimittäjä).
    """

    def __init__(self, numerator, denominator):
        """
        Constructor. Checks trahat the numerator and denominator are of
        correct type and initializes them.

        :param numerator: int, fraction's numerator
        :param denominator: int, fraction's denominator
        """

        # isinstance is a standard function which can be used to check if
        # a value is an object of a certain class.  Remember, in Python
        # all the data types are implemented as classes.
        # ``isinstance(a, b´´) means more or less the same as ``type(a) is b´´
        # So, the following test checks that both parameters are ints as
        # they should be in a valid fraction.
        if not isinstance(numerator, int) or not isinstance(denominator, int):
            raise TypeError

        # Denominator can't be zero, not in mathematics, and not here either.
        elif denominator == 0:
            raise ValueError

        self.__numerator = numerator
        self.__denominator = denominator

    def __str__(self):

        if (self.__numerator * self.__denominator) < 0:
            sign = "-"
        else:
            sign = ""

        return f"{sign}{abs(round(self.__numerator))}/{abs(round(self.__denominator))}"

    def __le__(self, other):

        numerator1 = self.__numerator * other.__denominator
        numerator2 = self.__denominator * other.__numerator

        return numerator1 <= numerator2

    def complement(self):
        """
        :returns: obj
        """
        new_numerator = -1 * self.__numerator
        vastaluku = Fraction(new_numerator, self.__denominator)

        return vastaluku

    def reciprocal(self):

        kaanteisluku = Fraction(self.__denominator, self.__numerator)

        return kaanteisluku

    def multiply(self, frac2):

        osoittaja_kerronta = frac2.__numerator * self.__numerator
        nimittaja_kerronta = frac2.__denominator * self.__denominator
        uusi_murtoluku = Fraction(osoittaja_kerronta, nimittaja_kerronta)

        return uusi_murtoluku
    def divide(self, fraction_object):

        kaanteisosa = fraction_object.reciprocal()
        result_object = self.multiply(kaanteisosa)

        return result_object

    def add(self, fraction_object):

        numerator1 = self.__numerator * fraction_object.__denominator
        denominator = self.__denominator * fraction_object.__denominator
        numerator2 = self.__denominator * fraction_object.__numerator

        sum_fraction = Fraction(numerator1 + numerator2, denominator)

        return sum_fraction

    def deduct(self, fraction_object):

        numerator1 = self.__numerator * fraction_object.__denominator
        denominator = self.__denominator * fraction_object.__denominator
        numerator2 = self.__denominator * fraction_object.__numerator

        numerator_deduct = numerator1 - numerator2
        deduct_fraction = Fraction(numerator_deduct, denominator)

        return deduct_fraction

    def return_string(self):
        """
        :returns: str, a string-presentation of the fraction in the format
                       numerator/denominator.
        """

        if (self.__numerator * self.__denominator) < 0:
            sign = "-"

        else:
            sign = ""

        return f"{sign}{abs(round(self.__numerator))}/{abs(round(self.__denominator))}"

    def simplify(self):


        gcd = greatest_common_divisor(self.__numerator, self.__denominator)
        self.__numerator = self.__numerator / gcd
        self.__denominator = self.__denominator / gcd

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

def main():


    print("Enter fractions in the format integer/integer.")
    print("One fraction per line. Stop by entering an empty line.")
    fraction_list = []
    while True:
        input_string = input()
        if input_string == "":
            break
        try:

            osat = input_string.split("/")
            numerator = int(osat[0])
            denominator = int(osat[1])
            frac = Fraction(numerator, denominator)
            fraction_list.append(frac)

        except TypeError:
            print("Virheellinen tietotyyppi, pitää olla kokonaisluku")
        except ValueError:
            print("Virheellinen lukuarvo")

    print("The given fractions in their simplified form:")

    for frac in fraction_list:
        old_fraction = str(frac)
        frac.simplify()
        print(f"{(old_fraction)} = {str(frac)}")

if __name__ == "__main__":
    main()