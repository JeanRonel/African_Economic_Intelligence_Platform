import json
parametres =["donnees_chomage_brutes","donnees_dette_publique_brutes","donnees_inflation_brutes","donnees_pauvrete_brutes","donnees_pib_brutes","donnees_pib_par_habitant_brutes","donnees_population_brutes"]

for param in parametres :
    fichier =open(f"data/raw/{param}.json","r",encoding="utf_8")
    donnees=json.load(fichier)
    fichier.close()
    print(f"Analyse valeurs manquantes pour {param} :")
    for code in donnees:
        total=0
        cpt=0
        for value in donnees[code]:
            total=total+1
            if(value["value"] is None):
                cpt =cpt+1
        print( f" il y a {cpt} manquantes pour {code} sur :{total}  valeurs totales")

