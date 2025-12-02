"""
Calculateur de Rentabilité Immobilière
Application principale pour analyser la rentabilité d'investissements immobiliers.

Auteur: Assistant
Date: 2025-11-30
"""

from modules.user_input import collect_property_data, display_property_summary
from modules.loan_calculator import calculate_loan_details
from modules.charges_calculator import calculate_monthly_charges
from modules.profitability_analyzer import analyze_investment
from modules.notifier import display_complete_analysis


def main():
    """
    Fonction principale de l'application.
    
    Workflow :
    1. Collecte des données utilisateur
    2. Affichage du récapitulatif
    3. Calcul du prêt
    4. Calcul des charges
    5. Analyse de rentabilité
    6. Affichage des résultats et notification
    """
    try:
        # Étape 1 : Collecte des données
        property_data = collect_property_data()
        
        # Étape 2 : Affichage du récapitulatif
        display_property_summary(property_data)
        
        # Étape 3 : Calcul du prêt (financement à 100% incluant rénovations)
        loan_details = calculate_loan_details(
            property_data['prix_achat'],
            property_data['cout_renovation'],
            property_data['taux_interet'],
            property_data['duree_pret']
        )
        
        # Étape 4 : Calcul des charges
        charges_details = calculate_monthly_charges(
            property_data['surface'],
            property_data['prix_achat']
        )
        
        # Étape 5 : Analyse de rentabilité
        analysis = analyze_investment(
            property_data,
            loan_details,
            charges_details
        )
        
        # Étape 6 : Affichage des résultats et notification
        display_complete_analysis(
            property_data,
            loan_details,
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
