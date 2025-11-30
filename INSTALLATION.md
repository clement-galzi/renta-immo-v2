# Installation et Lancement de l'Application Web

## Prérequis

- Python 3.7 ou supérieur
- pip (gestionnaire de paquets Python)

## Installation

### Étape 1 : Installer les dépendances

Ouvrez un terminal dans le dossier du projet et exécutez :

```bash
pip install flask flask-cors
```

Ou si vous utilisez `py` :

```bash
py -m pip install flask flask-cors
```

### Étape 2 : Lancer le serveur

```bash
python app.py
```

Ou :

```bash
py app.py
```

Le serveur démarrera sur `http://localhost:5000`

## Accès à l'Application

### Sur votre ordinateur

Ouvrez votre navigateur et accédez à :
```
http://localhost:5000
```

### Sur votre téléphone (même réseau WiFi)

1. Trouvez votre adresse IP locale :
   ```bash
   ipconfig
   ```
   Cherchez "Adresse IPv4" (ex: 192.168.1.100)

2. Sur votre téléphone, accédez à :
   ```
   http://VOTRE_IP:5000
   ```
   (ex: http://192.168.1.100:5000)

## Installation comme PWA sur téléphone

### Sur Android (Chrome)

1. Ouvrez l'application dans Chrome
2. Appuyez sur le menu (⋮)
3. Sélectionnez "Installer l'application" ou "Ajouter à l'écran d'accueil"

### Sur iPhone (Safari)

1. Ouvrez l'application dans Safari
2. Appuyez sur le bouton Partager
3. Sélectionnez "Sur l'écran d'accueil"

## Dépannage

### Erreur "No module named pip"

Réinstallez pip :
```bash
python -m ensurepip --upgrade
```

### Erreur "Port already in use"

Le port 5000 est déjà utilisé. Modifiez le port dans `app.py` :
```python
app.run(debug=True, host='0.0.0.0', port=8000)
```

### L'application ne se charge pas

1. Vérifiez que le serveur Flask est bien démarré
2. Vérifiez qu'il n'y a pas d'erreurs dans le terminal
3. Essayez d'accéder à http://127.0.0.1:5000
