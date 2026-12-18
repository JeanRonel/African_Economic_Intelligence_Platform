import json
import pandas as pd

fichier=open("data/raw/donnees_pib_brutes.json","r",encoding="utf-8")
donnees=json.load(fichier)
fichier.close()


donnee=pd.DataFrame(donnees["BEN"])

print(donnees["BEN"])
print(donnee.head())
print(donnee.columns)
