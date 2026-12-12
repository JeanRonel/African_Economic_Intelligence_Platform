import requests
import pandas as pd

# Adresse de l'API : pays (BEN = Bénin) + indicateur (PIB en dollars courants)
url = "https://api.worldbank.org/v2/country/BEN/indicator/NY.GDP.MKTP.CD"

# Paramètres : format JSON, 10 ans de données
parametres = {"format": "json", "date": "2014:2023", "per_page": 100}

reponse = requests.get(url, params=parametres, timeout=30)
reponse.raise_for_status()  # lève une erreur si la requête a échoué

# L'API renvoie une liste de 2 éléments : [infos de pagination, données]
donnees = reponse.json()[1]

tableau = pd.DataFrame(donnees)
print(donnees)