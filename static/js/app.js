/**
 * Application JavaScript pour le calculateur de rentabilité immobilière
 * Gère les interactions utilisateur et les appels API
 */

// ============================================================
// CONFIGURATION
// ============================================================

const API_URL = '/api/calculate';

// ============================================================
// ÉLÉMENTS DOM
// ============================================================

const form = document.getElementById('calculatorForm');
const submitBtn = document.getElementById('submitBtn');
const newCalculationBtn = document.getElementById('newCalculationBtn');

const formSection = document.getElementById('formSection');
const resultsSection = document.getElementById('resultsSection');
const loading = document.getElementById('loading');
const errorAlert = document.getElementById('errorAlert');
const errorMessage = document.getElementById('errorMessage');
const opportunityAlert = document.getElementById('opportunityAlert');

// ============================================================
// FORMATAGE
// ============================================================

/**
 * Formate un nombre en euros
 */
function formatEuro(value) {
    return new Intl.NumberFormat('fr-FR', {
        style: 'currency',
        currency: 'EUR',
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    }).format(value);
}

/**
 * Formate un nombre avec séparateurs
 */
function formatNumber(value, decimals = 2) {
    return new Intl.NumberFormat('fr-FR', {
        minimumFractionDigits: decimals,
        maximumFractionDigits: decimals
    }).format(value);
}

// ============================================================
// AFFICHAGE DES RÉSULTATS
// ============================================================

/**
 * Affiche les résultats de l'analyse
 */
function displayResults(data) {
    // Bien immobilier
    document.getElementById('resultPrixAchat').textContent = formatEuro(data.property.prix_achat);
    document.getElementById('resultSurface').textContent = formatNumber(data.property.surface, 2) + ' m²';
    document.getElementById('resultPrixM2').textContent = formatEuro(data.property.prix_m2_bien) + '/m²';

    // Comparaison marché
    const comparisonRow = document.getElementById('comparisonRow');
    const diff = data.property.prix_m2_bien - data.property.prix_m2_marche;
    const diffPercent = (diff / data.property.prix_m2_marche * 100);

    if (data.analysis.above_average_price) {
        comparisonRow.style.color = '#ef4444';
        document.getElementById('resultComparison').innerHTML =
            `${formatEuro(data.property.prix_m2_marche)}/m² <span style="color: #ef4444;">(+${formatNumber(Math.abs(diffPercent), 1)}%)</span>`;
    } else {
        comparisonRow.style.color = '#10b981';
        document.getElementById('resultComparison').innerHTML =
            `${formatEuro(data.property.prix_m2_marche)}/m² <span style="color: #10b981;">(-${formatNumber(Math.abs(diffPercent), 1)}%)</span>`;
    }

    // Prêt
    document.getElementById('resultMensualite').textContent = formatEuro(data.loan.mensualite);
    document.getElementById('resultNbMensualites').textContent = data.loan.nombre_mensualites;
    document.getElementById('resultCoutCredit').textContent = formatEuro(data.loan.cout_credit);

    // Charges
    document.getElementById('resultElectricite').textContent = formatEuro(data.charges.electricite);
    document.getElementById('resultEau').textContent = formatEuro(data.charges.eau);
    document.getElementById('resultMenage').textContent = formatEuro(data.charges.menage);
    document.getElementById('resultTravaux').textContent = formatEuro(data.charges.travaux);
    document.getElementById('resultTaxe').textContent = formatEuro(data.charges.taxe_fonciere_mensuelle);
    document.getElementById('resultTotalCharges').textContent =
        formatEuro(data.charges.total + data.charges.taxe_fonciere_mensuelle);

    // Rentabilité
    document.getElementById('resultLoyer').textContent = formatEuro(data.property.loyer_mensuel);
    document.getElementById('resultDepenses').textContent = formatEuro(data.analysis.depenses_totales);

    const cashFlowElement = document.getElementById('resultCashFlow');
    cashFlowElement.textContent = formatEuro(data.analysis.cash_flow);
    cashFlowElement.style.color = data.analysis.cash_flow >= 0 ? '#10b981' : '#ef4444';

    document.getElementById('resultTauxCouverture').textContent = formatNumber(data.analysis.taux_couverture, 1) + '%';

    // Statut
    const statusBadge = document.getElementById('statusBadge');
    if (data.analysis.auto_finance) {
        statusBadge.textContent = '✅ Investissement auto-financé';
        statusBadge.className = 'status-badge success';
    } else {
        statusBadge.textContent = '❌ Non auto-financé';
        statusBadge.className = 'status-badge error';
    }

    // Alerte opportunité
    if (data.analysis.auto_finance && !data.analysis.above_average_price) {
        opportunityAlert.classList.remove('hidden');
    } else {
        opportunityAlert.classList.add('hidden');
    }

    // Afficher la section résultats
    formSection.classList.add('hidden');
    resultsSection.classList.remove('hidden');

    // Scroll vers le haut
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

/**
 * Affiche une erreur
 */
function displayError(message) {
    errorMessage.textContent = message;
    errorAlert.classList.remove('hidden');

    setTimeout(() => {
        errorAlert.classList.add('hidden');
    }, 5000);
}

// ============================================================
// GESTION DU FORMULAIRE
// ============================================================

/**
 * Soumet le formulaire et appelle l'API
 */
async function handleSubmit(event) {
    event.preventDefault();

    // Masquer les erreurs précédentes
    errorAlert.classList.add('hidden');

    // Récupérer les données du formulaire
    const formData = new FormData(form);
    const data = {
        prix_achat: parseFloat(formData.get('prix_achat')),
        surface: parseFloat(formData.get('surface')),
        prix_moyen_m2: parseFloat(formData.get('prix_moyen_m2')),
        taxe_fonciere_annuelle: parseFloat(formData.get('taxe_fonciere_annuelle')),
        loyer_mensuel: parseFloat(formData.get('loyer_mensuel')),
        duree_pret: parseInt(formData.get('duree_pret')),
        taux_interet: parseFloat(formData.get('taux_interet'))
    };

    // Afficher le loading
    loading.classList.remove('hidden');
    submitBtn.disabled = true;

    try {
        // Appel API
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || 'Erreur lors du calcul');
        }

        // Afficher les résultats
        displayResults(result);

    } catch (error) {
        console.error('Erreur:', error);
        displayError(error.message || 'Une erreur est survenue lors du calcul');
    } finally {
        // Masquer le loading
        loading.classList.add('hidden');
        submitBtn.disabled = false;
    }
}

/**
 * Réinitialise le formulaire pour une nouvelle analyse
 */
function handleNewCalculation() {
    resultsSection.classList.add('hidden');
    formSection.classList.remove('hidden');
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// ============================================================
// INITIALISATION
// ============================================================

/**
 * Initialise l'application
 */
function init() {
    // Event listeners
    form.addEventListener('submit', handleSubmit);
    newCalculationBtn.addEventListener('click', handleNewCalculation);

    // Enregistrer le service worker pour PWA
    if ('serviceWorker' in navigator) {
        navigator.serviceWorker.register('/service-worker.js')
            .then(() => console.log('Service Worker enregistré'))
            .catch(err => console.log('Erreur Service Worker:', err));
    }

    console.log('Application initialisée');
}

// Démarrer l'application quand le DOM est prêt
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}
