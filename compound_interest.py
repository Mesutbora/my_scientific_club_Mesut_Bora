"""
Standalone Python script - Compound Interest Calculator
Bedrijfseconomische context: berekent de toekomstige waarde van een investering.

Formule: A = P * (1 + r/100)^t
Inputs (>= 2):
    - P : hoofdsom / principal (EUR)
    - r : jaarlijkse rentevoet (%)
    - t : looptijd in jaren
Outputs (>= 2):
    - A : eindbedrag na t jaar
    - I : totale interest (A - P)
"""


def compound_interest(principal: float, rate: float, years: float):
    final_amount = principal * (1 + rate / 100) ** years
    total_interest = final_amount - principal
    return round(final_amount, 2), round(total_interest, 2)


if __name__ == "__main__":
    P = float(input("Hoofdsom (EUR): "))
    r = float(input("Rentevoet (% per jaar): "))
    t = float(input("Looptijd (jaren): "))

    final_amount, total_interest = compound_interest(P, r, t)

    print("\n--- Resultaat ---")
    print(f"Eindbedrag       : EUR {final_amount}")
    print(f"Totale interest  : EUR {total_interest}")
