"""
COMP.CS.100 Ohjelmointi 1 / Programming 1
Student Id: 152202345
Name: Max Laitamäki
Email: max.laitamaki@tuni.fi

Template for sorting by price assignment.
"""

PRICES = {
    "milk": 1.09, "fish": 4.56, "bread": 2.10,
    "chocolate": 2.70, "grasshopper": 13.25,
    "sushi": 19.90, "noodles": 0.97, "beans": 0.87,
    "bananas": 1.05, "Pepsi": 3.15,  "pizza": 4.15,
}

def arvon_hakija(avain):
    """
    Palauttaa syötetyn avaimen mukaan sen arvon

    :param avain:
    :return: float, avaimen arvon
    """
    return PRICES[avain]

def main():

    for tuote in sorted(PRICES, key=arvon_hakija):
        print(f"{tuote} {PRICES[tuote]:0.2f}")

if __name__ == "__main__":
    main()
