"""
COMP.CS.100 ...
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""


def main():

    merkkijono = input("Enter a word: ")
    vokaalien_maara = 0
    konsonanttien_maara = 0
    vokaalit = ["a", "e", "i", "o", "u", "y"]
    for merkki in merkkijono:
        if merkki in vokaalit:
            vokaalien_maara += 1
        else:
            konsonanttien_maara += 1

    print(f"The word \"{merkkijono}\" contains {vokaalien_maara} vowels and "
          f"{konsonanttien_maara} consonants.")


if __name__ == "__main__":
    main()
