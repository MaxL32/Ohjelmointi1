"""
COMP.CS.100 Ohjelmointi 1 / Programming 1

Code template for Mölkky.
"""

THROWS = 0
# TODO:
# a) Implement the class Player here.
class Player:

    def __init__(self, name, points=0):

        self.__name = name
        self.__points = points
        self.__throws = THROWS
        self.__missed = 0

    def get_name(self):
        """
        :return: str, Player's name
        """
        return self.__name

    def add_points(self, pts):
        """
        :param pts: int
        """
        if pts == 0:
            self.__missed += 1
        self.__points += pts
        self.__throws += 1
        if 49 >= self.__points >= 40:
            print(f"{self.__name} needs only {50 - self.__points} points."
                  f" It's better to avoid knocking down the pins with higher points.")

    def points_average(self):

        average = self.__points / self.__throws

        return average

    def has_won(self):

        if self.__points >= 50:

            if self.__points == 50:
                return True
            else:
                self.__points = 25
                print(f"{self.__name} gets penalty points!")
                return

        return

    def get_points(self):

        return self.__points

    def get_hit_percentage(self):

        if self.__throws != 0:
            percent = (self.__throws - self.__missed) / self.__throws * 100
        else:
            percent = 0

        return percent


def main():
    # Here we define two variables which are the objects initiated from the
    # class Player. This is how the constructor of the class Player
    # (the method that is named __init__) is called!

    player1 = Player("Matti")
    player2 = Player("Teppo")

    throw = 1
    while True:

        # if throw is an even number
        if throw % 2 == 0:
            in_turn = player1

        # else throw is an odd number
        else:
            in_turn = player2

        pts = int(input("Enter the score of player " + in_turn.get_name() +
                        " of throw " + str(throw) + ": "))

        in_turn.add_points(pts)

        # TODO:
        # c) Add a supporting feedback printout "Cheers NAME!" here.
        if pts > in_turn.points_average():
            print(f"Cheers {in_turn.get_name()}!")

        if in_turn.has_won():
            print("Game over! The winner is " + in_turn.get_name() + "!")
            return

        print("")
        print("Scoreboard after throw " + str(throw) + ":")
        print(f"{player1.get_name()}: {player1.get_points()} p, hit percentage"
              f" {player1.get_hit_percentage():.1f}")
        print(f"{player2.get_name()}: {player2.get_points()} p, hit percentage"
              f" {player2.get_hit_percentage():.1f}")
        print("")

        throw += 1


if __name__ == "__main__":
    main()
