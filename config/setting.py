# fichier setting.py 

# il s'agira de stocker les pays sous forme de dictionnaires
COUNTRIES = {
    "BEN": "Benin",
    "SEN": "Senegal",
    "CIV": "Cote d'Ivoire",
    "NGA": "Nigeria",
    "GHA": "Ghana",
}


# il s'agira ici de stocker nos indicateurs etudiés toujours sous forme de dictionnaires
# nom court -> code de la Banque mondiale
INDICATORS = {
    "pib": "NY.GDP.MKTP.CD",
    "inflation": "FP.CPI.TOTL.ZG",
    "chomage": "SL.UEM.TOTL.ZS",
    "population": "SP.POP.TOTL",
    "pib_par_habitant": "NY.GDP.PCAP.CD",
     "dette_exterieure": "DT.DOD.DECT.GN.ZS",
#   "pauvrete": "SI.POV.DDAY", Beaucoup de données manquantes
}


BEGIN_YEAR=2000
END_YEAR=2025