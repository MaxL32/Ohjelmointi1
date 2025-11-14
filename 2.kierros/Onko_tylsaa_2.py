"""
COMP.CS.100 Onko_tylsaa_2
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""

def main():
    answer = True
    while answer:
        character = input("Answer Y or N: ")
        if character in ["Y", "y", "N", "n"]:
            answer = False
            print("You answered", character)
        else:
            print("Incorrect entry.")

if __name__ == "__main__":
    main()
