"""
COMP.CS.100 ...
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""


def main():
    b = [1,2,3]
    a = b
    print(a)
    a[0] = 9
    print(a)
    print(b)

    p = 1
    d = 3
    p = d
    print(p)
    print(d)
    d = 2
    print(d)
    print(p)
if __name__ == "__main__":
    main()
