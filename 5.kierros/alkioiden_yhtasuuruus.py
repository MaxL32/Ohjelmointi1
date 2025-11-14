"""
COMP.CS.100 Testataan, ovatko alkiot yhtäsuuria
Tekijä: Max Laitamäki
Opiskelijanumero: 152202345
"""


def are_all_members_same(ls):
    """Checks if all members are same

    :param ls: list,
    :return: bool,
    """
    if len(ls) > 1:
        for memb in ls:
            if memb != ls[1]:
                return False
    return True

def main():
    pass

if __name__ == "__main__":
    main()
