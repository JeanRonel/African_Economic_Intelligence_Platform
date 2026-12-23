import json
import pandas as pd
from config.setting import INDICATORS

def tableauDePays(indicateur) :
    #ouverture du fichier avec le chemin d'accès
    fichier=open(f"data/raw/donnees_{indicateur}_brutes.json","r",encoding="utf-8")
    #convertion en dictionnaire
    donnees=json.load(fichier)
    #fermeture du flux
    fichier.close()
    #la liste des pays pour chaque indicateurs
    listePar_pays=[]
    for code in donnees : 
        tab_pays=pd.DataFrame(donnees[code]) #retourne un tableau
        tab_pays=tab_pays[["date","value"]]
        tab_pays["pays"]=code
        tab_pays.columns=["annee", indicateur, "pays"]#renomme les columns
        tab_pays["annee"]=tab_pays["annee"].astype(int) # convertion de l'annee qui était un string en integer
        listePar_pays.append(tab_pays)
    tableau=pd.concat(listePar_pays)
    return tableau

#code de fusion côte à côte des differents tableaux pour chaque indicateurs
liste=list(INDICATORS.keys())
tab_fusion=tableauDePays(liste[0])
for indicateur in liste[1:]:
    tableau=tableauDePays(indicateur)
    tab_fusion=pd.merge(tab_fusion,tableau,on=["annee","pays"])
    
print("Creation des tableaux!!!")
tab_fusion.to_csv("data/processed/donnees_economiques.csv",index=False,encoding="utf-8")
#print(tab_fusion.isna().sum())#nombre de case vides par colonnes
