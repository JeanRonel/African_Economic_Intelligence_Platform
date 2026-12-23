import os
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from config.setting import INDICATORS

load_dotenv()
adresse = URL.create(
    "postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
)
 
moteur=create_engine(adresse)
def graph(indicateur):
    requete=f"select  p.nom_pays,a.annee, m.valeur from mesure m join pays p on m.id_pays=p.id_pays join annee a on m.id_annee=a.id_annee join indicateurs i on m.id_indicateur=i.id_indicateur  where i.nom_indicateur='{indicateur}' order by a.annee "
    tableau=pd.read_sql(requete,moteur)

    for nom in tableau["nom_pays"].unique():
        un_pays = tableau[tableau["nom_pays"] == nom]
        plt.plot(un_pays["annee"], un_pays["valeur"], label=nom)

    plt.title(f"{indicateur} (2000-2025)")
    plt.xlabel("Année")
    plt.ylabel("Dollars US courants")
    plt.legend()
    plt.savefig(f"reports/figures/{indicateur}.png")
    #plt.show()

for indicateur in INDICATORS.keys():
    graph(indicateur)