"""
Calculateur de Rentabilité Immobilière
Application principale pour analyser la rentabilité d'investissements immobiliers.
Calcule les loyers minimums nécessaires pour chaque durée de prêt (15 et 20 ans).

Auteur: Assistant
Date: 2025-11-30
"""

from modules.user_input import collect_property_data, display_property_summary
from modules.loan_calculator import find_minimum_rent_for_durations
from modules.charges_calculator import calculate_monthly_charges
from modules.profitability_analyzer import analyze_investment
from modules.notifier import display_complete_analysis


def main():
    """
    Fonction principale de l'application.
    
    Workflow :
    1. Collecte des données utilisateur
    2. Affichage du récapitulatif
    3. Calcul des charges
    4. Analyse du prix par rapport au marché
    5. Calcul des loyers minimums pour chaque durée de prêt
    6. Affichage des résultats
    """
    try:
        # Étape 1 : Collecte des données
        property_data = collect_property_data()
        
        # Étape 2 : Affichage du récapitulatif
        display_property_summary(property_data)
        
        # Étape 3 : Calcul des charges
        charges_details = calculate_monthly_charges(
            property_data['surface'],
            property_data['prix_achat']
        )
        
        # Étape 4 : Analyse du prix par rapport au marché
        analysis = analyze_investment(
            property_data,
            charges_details
        )
        
        # Étape 5 : Calcul des loyers minimums pour chaque durée
        # avec les taux du marché (3.4% sur 15 ans, 3.6% sur 20 ans)
        taxe_fonciere_mensuelle = property_data['taxe_fonciere_annuelle'] / 12
        rent_results = find_minimum_rent_for_durations(
            property_data['prix_achat'],
            property_data['cout_renovation'],
            charges_details['total'],
            taxe_fonciere_mensuelle
        )
        
        # Étape 6 : Affichage des résultats
        display_complete_analysis(
            property_data,
            rent_results,
            charges_details,
            analysis
        )
        
        print("\n✅ Analyse terminée avec succès !\n")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Analyse interrompue par l'utilisateur.\n")
    except Exception as e:
        print(f"\n❌ Erreur inattendue : {e}\n")
        raise


if __name__ == "__main__":
    main()
