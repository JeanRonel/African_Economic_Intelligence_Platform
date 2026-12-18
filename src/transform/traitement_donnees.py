import json
import pandas as pd

fichier=open("data/raw/donnees_pib_brutes.json","r",encoding="utf-8")
donnees=json.load(fichier)
fichier.close()

#print(donnees["BEN"])
donnees=pd.DataFrame(donnees["BEN"])
donnees=donnees[["date","value"]]
print(donnees)

