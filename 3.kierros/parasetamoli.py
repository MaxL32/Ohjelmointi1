"""
Ohjelmointi 1 / Programming 1
Paracetamol/Panadol/Tylenol Dosing Advisor
"""

def calculate_dose(paino, aika, edellinen_annos):
    """
    Paino -parametri kuvaa potilaan painoa, aika kuvaa
    edeltävästä annoksesta kulunutta aikaa ja edellinen_annos kertoo
    edellisen vuorokausiannoksen määrän.
    """

    annos_maara = 15 * paino

    kokonaisannos = edellinen_annos + annos_maara

    if aika <= 24 and kokonaisannos > 4000:
        annos_maara = 4000 - edellinen_annos

    if annos_maara < 0 or aika < 6:
        return 0

    return annos_maara

def main():
    patient_weight = int(input("Patient's weight (kg): "))
    from_previous_dose = int(input("How much time has passed from the"
                                   " previous dose (full hours): "))
    total_dose = int(input("The total dose for the last 24 hours (mg): "))

    print("The amount of Parasetamol to give to the patient: "
          f"{calculate_dose(patient_weight, from_previous_dose, total_dose)}")

if __name__ == "__main__":
  main()
