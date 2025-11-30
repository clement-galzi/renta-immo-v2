"""
Script de test pour le calculateur de rentabilité immobilière.
Teste les différents modules avec des scénarios prédéfinis.
"""

import sys
sys.path.insert(0, 'c:\\Users\\cleme\\Documents\\projet-immo')

from modules.loan_calculator import calculate_loan_details, calculate_monthly_payment
from modules.charges_calculator import calculate_monthly_charges, get_monthly_property_tax
from modules.profitability_analyzer import is_above_average_price, calculate_profitability, analyze_investment


def test_loan_calculator():
    """Test du module de calcul de prêt."""
    print("\n" + "="*60)
    print("TEST 1 : Module de calcul de prêt")
    print("="*60)
    
    # Test 1 : Prêt de 200 000€ sur 20 ans à 3.5%
    mensualite = calculate_monthly_payment(200000, 3.5, 20)
    print(f"✓ Mensualité pour 200 000€ sur 20 ans à 3.5% : {mensualite:.2f} €")
    assert 1100 < mensualite < 1200, "Mensualité hors de la plage attendue"
    
    # Test 2 : Détails complets du prêt
    details = calculate_loan_details(200000, 3.5, 20)
    print(f"✓ Capital emprunté : {details['capital_emprunte']:,.2f} €")
    print(f"✓ Mensualité : {details['mensualite']:,.2f} €")
    print(f"✓ Coût du crédit : {details['cout_credit']:,.2f} €")
    assert details['nombre_mensualites'] == 240, "Nombre de mensualités incorrect"
    
    print("✅ Module loan_calculator : OK\n")


def test_charges_calculator():
    """Test du module de calcul des charges."""
    print("="*60)
    print("TEST 2 : Module de calcul des charges")
    print("="*60)
    
    # Test 1 : Charges pour 50m² à 200 000€
    charges = calculate_monthly_charges(50, 200000)
    print(f"✓ Charges totales pour 50m² : {charges['total']:.2f} €")
    print(f"  - Électricité : {charges['electricite']:.2f} €")
    print(f"  - Eau : {charges['eau']:.2f} €")
    print(f"  - Ménage : {charges['menage']:.2f} €")
    print(f"  - Travaux : {charges['travaux']:.2f} €")
    assert charges['total'] > 0, "Charges totales doivent être positives"
    
    # Test 2 : Taxe foncière mensuelle
    taxe_mensuelle = get_monthly_property_tax(1200)
    print(f"✓ Taxe foncière mensuelle (1200€/an) : {taxe_mensuelle:.2f} €")
    assert taxe_mensuelle == 100, "Conversion taxe foncière incorrecte"
    
    print("✅ Module charges_calculator : OK\n")


def test_profitability_analyzer():
    """Test du module d'analyse de rentabilité."""
    print("="*60)
    print("TEST 3 : Module d'analyse de rentabilité")
    print("="*60)
    
    # Test 1 : Comparaison au prix moyen
    above = is_above_average_price(200000, 50, 4500)
    print(f"✓ Bien à 4000€/m² vs marché à 4500€/m² : {'Au-dessus' if above else 'En-dessous'}")
    assert not above, "Comparaison de prix incorrecte"
    
    # Test 2 : Calcul de rentabilité (cas auto-financé)
    # Loyer 1400€, mensualité 1150€, charges 185€, taxe 100€ = total 1435€
    profit = calculate_profitability(1500, 1150, 185, 100)
    print(f"✓ Cash-flow mensuel : {profit['cash_flow']:.2f} €")
    print(f"✓ Auto-financé : {'Oui' if profit['auto_finance'] else 'Non'}")
    print(f"✓ Taux de couverture : {profit['taux_couverture']:.1f}%")
    assert profit['auto_finance'], "Devrait être auto-financé"
    assert profit['cash_flow'] >= 0, "Cash-flow devrait être positif ou nul"
    
    # Test 3 : Calcul de rentabilité (cas non auto-financé)
    profit2 = calculate_profitability(700, 1150, 185, 100)
    print(f"✓ Cash-flow mensuel (loyer faible) : {profit2['cash_flow']:.2f} €")
    print(f"✓ Auto-financé : {'Oui' if profit2['auto_finance'] else 'Non'}")
    assert not profit2['auto_finance'], "Ne devrait pas être auto-financé"
    assert profit2['cash_flow'] < 0, "Cash-flow devrait être négatif"
    
    print("✅ Module profitability_analyzer : OK\n")


def test_complete_workflow():
    """Test du workflow complet."""
    print("="*60)
    print("TEST 4 : Workflow complet")
    print("="*60)
    
    # Données de test - avec un loyer suffisant pour être auto-financé
    property_data = {
        'prix_achat': 200000,
        'surface': 50,
        'prix_moyen_m2': 4500,
        'taxe_fonciere_annuelle': 1200,
        'loyer_mensuel': 1500,  # Loyer augmenté pour couvrir les dépenses
        'duree_pret': 20,
        'taux_interet': 3.5
    }
    
    # Calcul du prêt
    loan_details = calculate_loan_details(
        property_data['prix_achat'],
        property_data['taux_interet'],
        property_data['duree_pret']
    )
    print(f"✓ Mensualité de prêt : {loan_details['mensualite']:.2f} €")
    
    # Calcul des charges
    charges_details = calculate_monthly_charges(
        property_data['surface'],
        property_data['prix_achat']
    )
    print(f"✓ Charges mensuelles : {charges_details['total']:.2f} €")
    
    # Analyse de rentabilité
    analysis = analyze_investment(
        property_data,
        loan_details,
        charges_details
    )
    print(f"✓ Prix au m² du bien : {analysis['prix_m2_bien']:.2f} €/m²")
    print(f"✓ Prix moyen marché : {analysis['prix_m2_marche']:.2f} €/m²")
    print(f"✓ Cash-flow mensuel : {analysis['cash_flow']:.2f} €")
    print(f"✓ Auto-financé : {'Oui' if analysis['auto_finance'] else 'Non'}")
    
    # Vérifications
    assert not analysis['above_average_price'], "Prix devrait être sous la moyenne"
    assert analysis['auto_finance'], "Investissement devrait être auto-financé"
    assert analysis['cash_flow'] >= 0, "Cash-flow devrait être positif ou nul"
    
    print("✅ Workflow complet : OK\n")


def run_all_tests():
    """Exécute tous les tests."""
    print("\n🧪 LANCEMENT DES TESTS AUTOMATISÉS")
    print("="*60)
    
    try:
        test_loan_calculator()
        test_charges_calculator()
        test_profitability_analyzer()
        test_complete_workflow()
        
        print("="*60)
        print("🎉 TOUS LES TESTS SONT PASSÉS AVEC SUCCÈS !")
        print("="*60 + "\n")
        return True
        
    except AssertionError as e:
        print(f"\n❌ ÉCHEC DU TEST : {e}\n")
        return False
    except Exception as e:
        print(f"\n❌ ERREUR INATTENDUE : {e}\n")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
