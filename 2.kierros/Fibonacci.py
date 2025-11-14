"""
COMP.CS.100 Fibonaccin lukujono
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""


def main():
    amount_string = input("How many Fibonacci numbers do you want? ")
    amount = int(amount_string)
    repetition_count = 0
    count = 1

    old_number = 0
    previous_number = 0
    current_number = 1

    while repetition_count < amount:
        print(f"{count}. {current_number}")

        repetition_count += 1

        count += 1

        old_number = previous_number
        previous_number = current_number


        if repetition_count > 1:
            current_number = previous_number + old_number




if __name__ == "__main__":
    main()
