import os
from dotenv import load_dotenv
from sqlalchemy import text
from sqlalchemy.engine import URL
from sqlalchemy import create_engine
import pandas as pd
from src.transform.traitement_structure_donnees import tab_fusion
load_dotenv() 
adresse = URL.create(
    "postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
)

moteur = create_engine(adresse)

#l'objectif est de charger les donnees dans la table mesure
# mais qui ne doit contenir que 
# les id_annee,id_pays,id_indicateur et valeur
#01 On commence par modofier la table qu'on avait cree en traitement_donnees.py
tab_transformer=pd.melt(tab_fusion, id_vars=["annee","pays"],var_name="nom_indicateur",value_name="valeur")

#02 apres fusion, importons les id des tables pays,annee et indicateurs
tab_idpays_et_codepays=pd.read_sql("select id_pays,code_pays from pays",moteur)
tab_id_annee_et_annee=pd.read_sql("select id_annee,annee from annee",moteur)
tab_id_ind_et_nom=pd.read_sql("select id_indicateur,nom_indicateur from indicateurs",moteur)

#03 la fusion avec le tableau tab_transformer mais cette fois ci en ne gardant que les id dans les colonnes
tab_transformer=pd.merge(tab_transformer,tab_id_annee_et_annee,on="annee")
tab_transformer=pd.merge(tab_transformer,tab_idpays_et_codepays,left_on="pays", right_on="code_pays")
tab_transformer=pd.merge(tab_transformer,tab_id_ind_et_nom,on="nom_indicateur")

#04 recupere e la table mesure qui ne contient que id_annee,id_pays,id_indicateur et valeur
tab_mesure=tab_transformer[["id_annee","id_pays","id_indicateur","valeur"]]
#print(tab_mesure.head())

with moteur.begin() as connexion :
    connexion.execute(text("delete from mesure"))
    tab_mesure.to_sql("mesure",connexion,if_exists='append',index=False)

print("Donnees envoyées dans la table mesure.")

