"""
COMP.CS.100 ...
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""
def main():
    flights = {"AY437": "Oulu", "BA6033": "London", "JL048": "Tokyo",
               "SK707": "Stockholm", "BT302": "Riga"}
    for flight_num in sorted(flights):
        print(f"{flight_num:10}{flights[flight_num]}")

    joku = flights.keys()
    print(joku)

if __name__ == "__main__":
    main()