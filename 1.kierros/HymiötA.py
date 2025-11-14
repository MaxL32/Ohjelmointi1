def main():
    string = input("How do you feel? (1-10) ")
    feeling = int(string)
    if feeling < 1 or feeling > 10:
        print("Bad input!")
    elif feeling == 1:
        print("A suitable smiley would be :'(")
    elif feeling < 4:
        print("A suitable smiley would be :-(")
    elif feeling < 8:
        print("A suitable smiley would be :-|")
    elif feeling < 10:
        print("A suitable smiley would be :-)")
    else:
        print("A suitable smiley would be :-D")












if __name__ == "__main__":
    main()