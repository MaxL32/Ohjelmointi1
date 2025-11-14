"""
COMP.CS.100 Ohjelmointi 1 / Programming 1
Student Id: 152202345
Name: Max Laitamäki
Email: max.laitamaki@tuni.fi

Template for pricelist assignment.
"""

PRICES = {
    "milk": 1.09, "fish": 4.56, "bread": 2.10,
    "chocolate": 2.7, "grasshopper": 13.25,
    "sushi": 19.9, "noodles": 0.97, "beans": 0.87,
    "bananas": 1.05, "Pepsi": 3.15,  "pizza": 4.15,
}


def main():

    toisto = True
    while toisto:
        nimi = input("Enter product name: ")
        nimi = nimi.strip()
        if len(nimi) > 0:
            if nimi in PRICES:
                print(f"The price of {nimi} is {PRICES[nimi]:0.2f} e")
            else:
                print(f"Error: {nimi} is unknown.")
        else:
            print("Bye!")
            toisto = False


if __name__ == "__main__":
    main()
