"""
Module de saisie des données utilisateur.
Gère la collecte et la validation des informations sur le bien immobilier.
"""


def get_positive_float(prompt):
    """
    Demande à l'utilisateur de saisir un nombre décimal positif.
    
    Args:
        prompt (str): Message à afficher à l'utilisateur
        
    Returns:
        float: Valeur saisie par l'utilisateur
    """
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("❌ Erreur : La valeur doit être strictement positive.")
                continue
            return value
        except ValueError:
            print("❌ Erreur : Veuillez entrer un nombre valide.")


def get_non_negative_float(prompt):
    """
    Demande à l'utilisateur de saisir un nombre décimal positif ou nul.
    
    Args:
        prompt (str): Message à afficher à l'utilisateur
        
    Returns:
        float: Valeur saisie par l'utilisateur
    """
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("❌ Erreur : La valeur ne peut pas être négative.")
                continue
            return value
        except ValueError:
            print("❌ Erreur : Veuillez entrer un nombre valide.")


def get_positive_int(prompt):
    """
    Demande à l'utilisateur de saisir un nombre entier positif.
    
    Args:
        prompt (str): Message à afficher à l'utilisateur
        
    Returns:
        int: Valeur saisie par l'utilisateur
    """
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("❌ Erreur : La valeur doit être strictement positive.")
                continue
            return value
        except ValueError:
            print("❌ Erreur : Veuillez entrer un nombre entier valide.")


def get_loan_duration():
    """
    Demande à l'utilisateur de choisir la durée du prêt (15 ou 20 ans).
    
    Returns:
        int: Durée du prêt en années (15 ou 20)
    """
    while True:
        try:
            duration = int(input("Durée du prêt (15 ou 20 ans) : "))
            if duration not in [15, 20]:
                print("❌ Erreur : La durée doit être 15 ou 20 ans.")
                continue
            return duration
        except ValueError:
            print("❌ Erreur : Veuillez entrer 15 ou 20.")


def collect_property_data():
    """
    Collecte toutes les données nécessaires sur le bien immobilier.
    
    Returns:
        dict: Dictionnaire contenant toutes les informations saisies
    """
    print("\n" + "="*60)
    print("  CALCULATEUR DE RENTABILITÉ IMMOBILIÈRE")
    print("="*60 + "\n")
    
    print("📋 Veuillez saisir les informations suivantes :\n")
    
    data = {}
    
    # Informations sur le bien
    data['prix_achat'] = get_positive_float("Prix d'achat du bien (€) : ")
    data['cout_renovation'] = get_non_negative_float("Coût de rénovation estimé (€, 0 si aucun) : ")
    data['surface'] = get_positive_float("Surface du bien (m²) : ")
    data['prix_moyen_m2'] = get_positive_float("Prix moyen au m² dans la ville/quartier (€/m²) : ")
    
    # Charges et taxes
    data['taxe_fonciere_annuelle'] = get_positive_float("Taxe foncière annuelle (€) : ")
    
    # Revenus
    data['loyer_mensuel'] = get_positive_float("Loyer mensuel estimé (€) : ")
    
    # Financement
    data['duree_pret'] = get_loan_duration()
    data['taux_interet'] = get_positive_float("Taux d'intérêt annuel du prêt (%) : ")
    
    print("\n✅ Données collectées avec succès !\n")
    
    return data


def display_property_summary(data):
    """
    Affiche un résumé des données saisies.
    
    Args:
        data (dict): Dictionnaire contenant les informations du bien
    """
    cout_total = data['prix_achat'] + data['cout_renovation']
    print("\n" + "="*60)
    print("  RÉCAPITULATIF DES DONNÉES")
    print("="*60)
    print(f"Prix d'achat         : {data['prix_achat']:,.2f} €")
    print(f"Coût rénovation      : {data['cout_renovation']:,.2f} €")
    print(f"Coût total projet    : {cout_total:,.2f} €")
    print(f"Surface              : {data['surface']:.2f} m²")
    print(f"Prix au m²           : {data['prix_achat']/data['surface']:,.2f} €/m²")
    print(f"Prix moyen du marché : {data['prix_moyen_m2']:,.2f} €/m²")
    print(f"Taxe foncière        : {data['taxe_fonciere_annuelle']:,.2f} €/an")
    print(f"Loyer mensuel        : {data['loyer_mensuel']:,.2f} €")
    print(f"Durée du prêt        : {data['duree_pret']} ans")
    print(f"Taux d'intérêt       : {data['taux_interet']:.2f} %")
    print("="*60 + "\n")
