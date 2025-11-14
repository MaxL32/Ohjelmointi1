def main():

    string1 = input("Purchase price: ")
    string2 = input("Paid amount of money: ")
    income = int(string1)
    money = int(string2)

    if income < money:
        print("Offer change: ")
        change = money - income
        if change // 10 >= 1:
            print(change // 10, "ten-euro notes ")
            change = (change % 10)
        if change // 5 == 1:
            print(change // 5, "five-euro notes")
            change = change % 5
        if change // 2 >= 1:
            print(change // 2, "two-euro coins")
        if change % 2 == 1:
            print("1 one-euro coins")
    else:
        print("No change")

if __name__ == "__main__":
    main()

