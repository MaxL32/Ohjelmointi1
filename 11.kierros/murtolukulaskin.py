"""
COMP.CS.100 ...
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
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

    fraction_dict = {}
    while True:
        command = input("> ")

        if command == "file":
            file_name = input("Enter the name of the file: ")
            try:
                file = open(file_name, mode="r")

            except OSError:
                print("Error: the file cannot be read.")
                continue

            try:
                for row in file:
                    row_parts = row.split("=")
                    frac_name = row_parts[0]
                    #tarkistetaan rivin "str=int/int" =-merkin jälkeinen osa

                    integers = row_parts[1].split("/")
                    numerator = int(integers[0])
                    denominator = int(integers[1])
                    fraction = Fraction(numerator, denominator)
                    #lisätään sanakirjaan
                    fraction_dict[frac_name] = fraction

            except ValueError:
                print("Data types need to be integers.")
                continue
            except IndexError:
                print("Error: the file cannot be read.")
                continue

        elif command == "quit":
            print("Bye bye!")
            return
        elif command == "add":
            fraction_list = input("Enter a fraction in the form integer/integer: ")
            name = input("Enter a name: ")
            frac_parts = fraction_list.split("/")
            frac = Fraction(int(frac_parts[0]), int(frac_parts[1]))
            fraction_dict[name] = frac
        elif command == "print":
            name = input("Enter a name: ")
            if name in fraction_dict:
                print(f"{name} = {fraction_dict[name]}")
            else:
                print(f"Name {name} was not found")
        elif command == "list":
            for fraction_name in sorted(fraction_dict):
                fraction = fraction_dict[fraction_name]
                print(f"{fraction_name} = {fraction}")

        elif command == "*":
            operand_1 = input("1st operand: ")

            if operand_1 not in fraction_dict:
                print(f"Name {operand_1} was not found")
                continue

            operand_2 = input("2nd operand: ")
            if operand_2 not in fraction_dict:
                print(f"Name {operand_2} was not found")
                continue

            else:
                fraction_1 = fraction_dict[operand_1]
                fraction_2 = fraction_dict[operand_2]
                new_fraction = fraction_1.multiply(fraction_2)
                print(f"{fraction_1} * {fraction_2} = {new_fraction}")
                #lets simplify the received fraction
                new_fraction.simplify()
                print(f"simplified {new_fraction}")

        else:
            print("Unknown command!")





if __name__ == "__main__":
    main()
