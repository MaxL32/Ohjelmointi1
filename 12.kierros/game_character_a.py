"""
COMP.CS.100 Ohjelmointi 1 / Programming 1

This program models a character adventuring in a video game,
or more like, the stuff that the character carries around.
"""

class Character:
    """

    """
    # TODO: the class implementation goes here.
    def __init__(self, character):
        """
        Constructor

        :param character: str
        """

        self.__character = character
        self.__inventory = {}

    def give_item(self, given_item):
        """
        Takes character's given item as a parametre and adds it on
        dictionary

        :param given_item: str
        """

        if given_item not in self.__inventory:
            self.__inventory[given_item] = 1
        else:
            self.__inventory[given_item] += 1

    def remove_item(self, given_item):
        """

        :param given_item: str
        """

        if given_item in self.__inventory:
            #poistetaan koko sanakirjan avain
            if self.__inventory[given_item] == 1:
                del self.__inventory[given_item]
            #jos sanakirjan avaimen arvon on suurempin kuin 1 vähennetään
            #yhdellä sen arvoa
            else:
                self.__inventory[given_item] -= 1


    def printout(self):

        print(f"Name: {self.get_name()}")

        for item in sorted(self.__inventory):
            print(f"  {self.__inventory[item]} {item}")
        if len(self.__inventory) == 0:
            print("  --nothing--")

    def has_item(self, item):
        """
        :param item: str
        :returns: bool, returns True or False according if the item is in
        item dictionary
        """
        if item in self.__inventory:
            return True
        else:
            return False

    def how_many(self, item):

        return self.__inventory.get(item, 0) #kokeile myös None

    def get_name(self):
        """
        Returns character's name

        :returns self.__character: str
        """

        return self.__character

def main():

    character1 = Character("Conan the Barbarian")
    character2 = Character("Deadpool")

    for test_item in ["sword", "sausage", "plate armor", "sausage", "sausage"]:
        character1.give_item(test_item)

    for test_item in ["gun", "sword", "gun", "sword", "hero outfit"]:
        character2.give_item(test_item)

    character1.remove_item("sausage")
    character2.remove_item("hero outfit")

    character1.printout()
    character2.printout()

    for hero in [character1, character2]:
        print(f"{hero.get_name()}:")

        for test_item in ["sausage", "sword", "plate armor", "gun", "hero outfit"]:
            if hero.has_item(test_item):
                print(f"  {test_item}: {hero.how_many(test_item)} found.")
            else:
                print(f"  {test_item}: none found.")

if __name__ == "__main__":
    main()
