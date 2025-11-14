def main():
    kuu = int(input("Alkukuukausi: "))
    vuosi = 2024
    while kuu <= 12:
        if kuu in [1, 3, 5, 7, 8, 10, 12]:
            paivien_maara = 31
        elif kuu in [4, 6, 9, 11]:
            paivien_maara = 30
        elif kuu == 2 and vuosi % 4 == 0:
            paivien_maara = 29
        elif kuu == 2:
            paivien_maara = 28
        else:
            paivien_maara = -1
            print("Virheellinen kuun numero!")

        print(f"{kuu:2d} {paivien_maara}")   #("f{joo:2d}") voit käyttää myös <, >
        kuu += 1






if __name__ == "__main__":
        main()

