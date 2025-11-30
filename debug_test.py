"""Test simple pour déboguer les calculs."""
import sys
sys.path.insert(0, 'c:\\Users\\cleme\\Documents\\projet-immo')

from modules.loan_calculator import calculate_monthly_payment
from modules.charges_calculator import calculate_monthly_charges

# Test calcul mensualité
prix = 200000
taux = 3.5
duree = 20

mensualite = calculate_monthly_payment(prix, taux, duree)
print(f"Mensualité pour {prix}€ sur {duree} ans à {taux}% : {mensualite:.2f} €")

# Test calcul charges
surface = 50
charges = calculate_monthly_charges(surface, prix)
print(f"\nCharges pour {surface}m² à {prix}€:")
print(f"  Électricité: {charges['electricite']:.2f} €")
print(f"  Eau: {charges['eau']:.2f} €")
print(f"  Ménage: {charges['menage']:.2f} €")
print(f"  Travaux: {charges['travaux']:.2f} €")
print(f"  TOTAL: {charges['total']:.2f} €")

# Test rentabilité
taxe_mensuelle = 1200 / 12
total_depenses = mensualite + charges['total'] + taxe_mensuelle
print(f"\nDépenses totales: {total_depenses:.2f} €")
print(f"  Mensualité: {mensualite:.2f} €")
print(f"  Charges: {charges['total']:.2f} €")
print(f"  Taxe: {taxe_mensuelle:.2f} €")

print(f"\nPour être auto-financé, le loyer doit être >= {total_depenses:.2f} €")
