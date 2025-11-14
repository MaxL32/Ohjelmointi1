"""
COMP.CS.100 Programming 1
Code template for the hottest hit song Yogi Bear
Max Laitamäki
152202345
"""
"""verse("I know someone you don't know", "Yogi")
   verse("Yogi has a best friend too", "Boo Boo")
   verse("Yogi has a sweet girlfriend", "Cindy")"""


def repeat_name(nimi, toistot):
    """Tulostaa eri nimien toistot riippuen millä parametreilla kutsutaan"""
    if nimi == "Yogi":
        for sakeisto in range(0, toistot):
            print(f"{nimi}, {nimi} Bear")

    if nimi == "Boo Boo":
        for sakeisto_2 in range(0, toistot):
            print(f"{nimi}, {nimi} Bear")

    if nimi == "Cindy":
        for sakeisto_3 in range(0, toistot):
            print(f"{nimi}, {nimi} Bear")

def verse(sae, nimi):
    """Tulostaa säkeistön riippuen paremetrien arvosta."""
    if sae == "I know someone you don't know" and nimi == "Yogi":
        print("I know someone you don't know")
        print("Yogi, Yogi")
        print("I know someone you don't know")
        repeat_name("Yogi", 3)
        print("I know someone you don't know")
        print("Yogi, Yogi Bear")

    if sae == "Yogi has a best friend too" and nimi == "Boo Boo":
        print("Yogi has a best friend too")
        print("Boo Boo, Boo Boo")
        print("Yogi has a best friend too")
        repeat_name("Boo Boo", 3)
        print("Yogi has a best friend too")
        print("Boo Boo, Boo Boo Bear")

    if sae == "Yogi has a sweet girlfriend" and nimi == "Cindy":
        print("Yogi has a sweet girlfriend")
        print("Cindy, Cindy")
        print("Yogi has a sweet girlfriend")
        repeat_name("Cindy", 3)
        print("Yogi has a sweet girlfriend")
        print("Cindy, Cindy Bear")




def main():
    """Tulostaa laulun kaikki säkeistöt"""
    verse("I know someone you don't know","Yogi")
    print()
    verse("Yogi has a best friend too","Boo Boo")
    print()
    verse("Yogi has a sweet girlfriend","Cindy")

if __name__ == "__main__":
    main()
