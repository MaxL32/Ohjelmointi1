"""
COMP.CS.100 Ohjelmointi 1 / Programming 1
Template for the product assignment.
"""

class Product:
    """
    This class defines a simplified product for sale in a store.
    """

    # TODO: Define all the methods here.  You can see what they are,
    #       what parameters they take, and what their return value is
    #       by examining the main-function carefully.
    #
    #       You also need to consider which attributes the class needs.
    #
    #       You are allowed to modify the main function, but your
    #       methods have to stay compatible with the original
    #       since the automatic tests assume that.
    def __init__(self, product_name, price, discount_percantage=0.0):
        """
        param product_name: str
        param price: float
        discount_percantage: float, Default value is 0.0 and this must be
                             greater than 0 and lower than 100.
        """

        self.__product = product_name
        self.__price = price
        self.__discount = discount_percantage

    def printout(self):
        """
        Prints product's name, it's price and current discount percantage
        """
        print(self.__product)
        print(f"  price: {self.__price:0.2f}")
        print(f"  sale%: {self.__discount:0.2f}")
    def get_price(self):
        """

        :return: float, price
        """
        return self.__price - self.__price * self.__discount

    def set_sale_percentage(self, sale_percantage):
        """
        Defines new sale percantage to the product

        param sale_percantage: float
        """
        self.__discount = sale_percantage * 0.01

def main():
    ################################################################
    #                                                              #
    #  You can use the main-function to test your Product class.   #
    #  The automatic tests will not use the main you submitted.    #
    #                                                              #
    #  Voit käyttää main-funktiota Product-luokkasi testaamiseen.  #
    #  Automaattiset testit eivät käytä palauttamaasi mainia.      #
    #                                                              #
    ################################################################

    test_products = {
        "milk":   1.00,
        "sushi": 12.95,
    }

    for product_name in test_products:
        print("=" * 20)
        print(f"TESTING: {product_name}")
        print("=" * 20)

        prod = Product(product_name, test_products[product_name])

        prod.printout()

        print(f"Normal price: {prod.get_price():.2f}")

        print("-" * 20)

        prod.set_sale_percentage(10.0)
        prod.printout()
        print(f"Sale price: {prod.get_price():.2f}")

        print("-" * 20)

        prod.set_sale_percentage(25.0)
        prod.printout()
        print(f"Sale price: {prod.get_price():.2f}")

        print("-" * 20)

if __name__ == "__main__":
    main()
