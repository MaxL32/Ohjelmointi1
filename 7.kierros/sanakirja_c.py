"""
COMP.CS.100 Programming 1
Code template for  tourist dictionary.
"""

def main():
    english_spanish = {"hey": "hola", "thanks": "gracias", "home": "casa"}

    spanish_english = {"hola": "hey", "gracias": "thanks", "casa": "home"}

    print("Dictionary contents:")
    content = sorted(english_spanish)
    print(", ".join(content))

    while True:

        command = input("[W]ord/[A]dd/[R]emove/[P]rint/[T]ranslate/[Q]uit: ")

        if command == "W":

            word_t = input("Enter the word to be translated: ")
            if word_t in english_spanish:
                print(f"{word_t} in Spanish is {english_spanish[word_t]}")
            else:
                print("The word", word_t, "could not be found from the dictionary.")

        elif command == "A":
            word_e = input("Give the word to be added in English: ")
            word_s = input("Give the word to be added in Spanish: ")
            added_dic_e = {word_e: word_s}
            english_spanish.update(added_dic_e)
            added_dic_s = {word_s: word_e}
            spanish_english.update(added_dic_s)

            print("Dictionary contents:")
            content = sorted(english_spanish)
            print(", ".join(content))

        elif command == "R":

            word_r = input("Give the word to be removed: ")
            if word_r in english_spanish:
                del english_spanish[word_r]
            else:
                print("The word hey could not be found from the dictionary.")

        elif command == "P":

            print()
            print("English-Spanish")
            for word in sorted(english_spanish):
                print(f"{word} {english_spanish[word]}")

            print()
            print("Spanish-English")
            for word in sorted(spanish_english):
                print(f"{word} {spanish_english[word]}")
            print()

        elif command == "T":

            text = []
            text = input("Enter the text to be translated into Spanish: ")
            text = text.split()
            index = 0
            print("The text, translated by the dictionary:")
            for index in range(len(text)):
                if text[index] in english_spanish:
                    print(english_spanish[text[index]], end=" ")

                else:
                    print(text[index], end=" ")

            print()

        elif command == "Q":
            print("Adios!")
            return

        else:
            print("Unknown command, enter W, A, R, P, T or Q!")

if __name__ == "__main__":
    main()
