"""
Calculateur de Rentabilité Immobilière - Interface Web
Application Flask avec interface responsive pour mobile.
"""

from flask import Flask, render_template, request, jsonify
from modules.loan_calculator import find_minimum_rent_for_durations, TAUX_MARCHE
from modules.charges_calculator import calculate_monthly_charges

app = Flask(__name__)


def analyze_property(data):
    """
    Analyse complète d'un bien immobilier.
    
    Args:
        data (dict): Données du bien
        
    Returns:
        dict: Résultats de l'analyse
    """
    # Calcul des charges
    charges_details = calculate_monthly_charges(
        data['surface'],
        data['prix_achat']
    )
    
    # Taxe foncière mensuelle
    taxe_fonciere_mensuelle = data['taxe_fonciere_annuelle'] / 12
    
    # Calcul des loyers minimums
    rent_results = find_minimum_rent_for_durations(
        data['prix_achat'],
        data['cout_renovation'],
        charges_details['total'],
        taxe_fonciere_mensuelle
    )
    
    # Analyse du prix par rapport au marché
    prix_m2_bien = data['prix_achat'] / data['surface']
    above_average = prix_m2_bien > data['prix_moyen_m2']
    diff_prix = prix_m2_bien - data['prix_moyen_m2']
    diff_pourcentage = (diff_prix / data['prix_moyen_m2']) * 100
    
    return {
        'charges': {
            'electricite': charges_details['electricite'],
            'eau': charges_details['eau'],
            'menage': charges_details['menage'],
            'travaux': charges_details['travaux'],
            'taxe_fonciere': taxe_fonciere_mensuelle,
            'total': charges_details['total'] + taxe_fonciere_mensuelle
        },
        'prix_analyse': {
            'prix_m2_bien': prix_m2_bien,
            'prix_m2_marche': data['prix_moyen_m2'],
            'above_average': above_average,
            'difference': abs(diff_prix),
            'pourcentage': abs(diff_pourcentage)
        },
        'scenarios': rent_results['scenarios'],
        'taux_marche': rent_results['taux_marche'],
        'capital_total': data['prix_achat'] + data['cout_renovation']
    }


@app.route('/')
def index():
    """Page principale avec le formulaire."""
    return render_template('index.html', taux_marche=TAUX_MARCHE)


@app.route('/calculate', methods=['POST'])
def calculate():
    """Endpoint pour calculer les résultats."""
    try:
        data = {
            'prix_achat': float(request.form['prix_achat']),
            'cout_renovation': float(request.form.get('cout_renovation', 0) or 0),
            'surface': float(request.form['surface']),
            'prix_moyen_m2': float(request.form['prix_moyen_m2']),
            'taxe_fonciere_annuelle': float(request.form['taxe_fonciere_annuelle'])
        }
        
        # Validation
        if data['prix_achat'] <= 0:
            return jsonify({'error': 'Le prix d\'achat doit être positif'}), 400
        if data['surface'] <= 0:
            return jsonify({'error': 'La surface doit être positive'}), 400
        if data['prix_moyen_m2'] <= 0:
            return jsonify({'error': 'Le prix moyen au m² doit être positif'}), 400
        if data['taxe_fonciere_annuelle'] <= 0:
            return jsonify({'error': 'La taxe foncière doit être positive'}), 400
        
        results = analyze_property(data)
        
        return render_template('results.html', 
                             data=data, 
                             results=results)
        
    except ValueError as e:
        return jsonify({'error': 'Veuillez entrer des valeurs numériques valides'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
