"""
Serveur Flask pour l'application de rentabilité immobilière.
Fournit une API REST et sert l'interface web.
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

# Import des modules de calcul
from modules.loan_calculator import calculate_loan_details
from modules.charges_calculator import calculate_monthly_charges
from modules.profitability_analyzer import analyze_investment

app = Flask(__name__, static_folder='static')
CORS(app)  # Permet les requêtes cross-origin pour le développement


@app.route('/')
def index():
    """Sert la page principale."""
    return send_from_directory('static', 'index.html')


@app.route('/api/calculate', methods=['POST'])
def calculate():
    """
    Endpoint API pour calculer la rentabilité d'un investissement.
    
    Attend un JSON avec :
    - prix_achat (float)
    - surface (float)
    - prix_moyen_m2 (float)
    - taxe_fonciere_annuelle (float)
    - loyer_mensuel (float)
    - duree_pret (int)
    - taux_interet (float)
    
    Retourne un JSON avec tous les résultats de l'analyse.
    """
    try:
        # Récupération des données
        data = request.get_json()
        
        # Validation des données
        required_fields = [
            'prix_achat', 'surface', 'prix_moyen_m2',
            'taxe_fonciere_annuelle', 'loyer_mensuel',
            'duree_pret', 'taux_interet'
        ]
        
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'error': f'Champ manquant : {field}'
                }), 400
        
        # Conversion des types
        property_data = {
            'prix_achat': float(data['prix_achat']),
            'surface': float(data['surface']),
            'prix_moyen_m2': float(data['prix_moyen_m2']),
            'taxe_fonciere_annuelle': float(data['taxe_fonciere_annuelle']),
            'loyer_mensuel': float(data['loyer_mensuel']),
            'duree_pret': int(data['duree_pret']),
            'taux_interet': float(data['taux_interet'])
        }
        
        # Validation des valeurs
        for key, value in property_data.items():
            if value <= 0:
                return jsonify({
                    'error': f'La valeur de {key} doit être positive'
                }), 400
        
        if property_data['duree_pret'] not in [15, 20]:
            return jsonify({
                'error': 'La durée du prêt doit être 15 ou 20 ans'
            }), 400
        
        # Calculs
        loan_details = calculate_loan_details(
            property_data['prix_achat'],
            property_data['taux_interet'],
            property_data['duree_pret']
        )
        
        charges_details = calculate_monthly_charges(
            property_data['surface'],
            property_data['prix_achat']
        )
        
        analysis = analyze_investment(
            property_data,
            loan_details,
            charges_details
        )
        
        # Préparation de la réponse
        response = {
            'property': {
                'prix_achat': property_data['prix_achat'],
                'surface': property_data['surface'],
                'prix_m2_bien': property_data['prix_achat'] / property_data['surface'],
                'prix_m2_marche': property_data['prix_moyen_m2'],
                'loyer_mensuel': property_data['loyer_mensuel']
            },
            'loan': {
                'capital_emprunte': loan_details['capital_emprunte'],
                'mensualite': loan_details['mensualite'],
                'nombre_mensualites': loan_details['nombre_mensualites'],
                'cout_credit': loan_details['cout_credit'],
                'cout_total': loan_details['cout_total']
            },
            'charges': {
                'electricite': charges_details['electricite'],
                'eau': charges_details['eau'],
                'menage': charges_details['menage'],
                'travaux': charges_details['travaux'],
                'total': charges_details['total'],
                'taxe_fonciere_mensuelle': analysis['taxe_fonciere_mensuelle']
            },
            'analysis': {
                'above_average_price': analysis['above_average_price'],
                'depenses_totales': analysis['depenses_totales'],
                'cash_flow': analysis['cash_flow'],
                'auto_finance': analysis['auto_finance'],
                'loyer_minimum': analysis['loyer_minimum'],
                'taux_couverture': analysis['taux_couverture']
            }
        }
        
        return jsonify(response), 200
        
    except ValueError as e:
        return jsonify({
            'error': f'Erreur de validation : {str(e)}'
        }), 400
    except Exception as e:
        return jsonify({
            'error': f'Erreur serveur : {str(e)}'
        }), 500


@app.route('/manifest.json')
def manifest():
    """Sert le manifest PWA."""
    return send_from_directory('static', 'manifest.json')


@app.route('/service-worker.js')
def service_worker():
    """Sert le service worker."""
    return send_from_directory('static', 'service-worker.js')


if __name__ == '__main__':
    # Vérification que le dossier static existe
    if not os.path.exists('static'):
        os.makedirs('static')
        print("📁 Dossier 'static' créé")
    
    print("\n" + "="*60)
    print("🚀 Serveur Flask démarré !")
    print("="*60)
    print("📱 Accédez à l'application sur :")
    print("   http://localhost:5000")
    print("\n💡 Pour tester sur mobile :")
    print("   1. Trouvez votre IP locale (ipconfig)")
    print("   2. Accédez à http://VOTRE_IP:5000 depuis votre téléphone")
    print("\n⌨️  Appuyez sur Ctrl+C pour arrêter le serveur")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
