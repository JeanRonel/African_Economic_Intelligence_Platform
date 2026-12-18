import requests ,json
from config.setting import INDICATORS 
pays=["BEN", "SEN", "CIV", "NGA", "GHA"]
parametres ={"format":"json","date":"2000:2025","per_page":100} 
#indicator = [ "NY.GDP.MKTP.CD", "FP.CPI.TOTL.ZG", "SL.UEM.TOTL.ZS","SP.POP.TOTL", "NY.GDP.PCAP.CD", "DT.DOD.DECT.GN.ZS","SI.POV.DDAY"]
def recuperer():
    donnees={}
    #la boucle for pour parcourir chaque code et recuperer les données concernées
    for indicateur in INDICATORS.keys():
        donnees[indicateur] ={}
        for code in pays :
            url =f"https://api.worldbank.org/v2/country/{code}/indicator/{INDICATORS[indicateur]}"
            #recuperation des données avec les pages
            rec=requests.get(url,parametres)
            if not rec.text.startswith("["):
                    print("Problème avec :", indicateur, code)
                    print("Code HTTP :", rec.status_code)
                    print("Adresse :", rec.url)
                    print("Réponse :", rec.text[:300])
            #recuperation des donnees qui sont a l'indice 1 (les pages sont a l'indices 0)
            donnees_rec=rec.json()[1]
            donnees[indicateur][code]=donnees_rec
            #creation de fichier contenant les donnees des pays pour chaque indicateur
        fichier =open(f"data/raw/donnees_{indicateur}_brutes.json","w",encoding ="utf-8")
        json.dump(donnees[indicateur],fichier,indent=2)
        fichier.close
    print("Collecte et sauvegarde terminées avec succes !")
    return donnees


recuperer()
        



    
